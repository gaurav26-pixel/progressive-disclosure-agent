import json
import time
from pathlib import Path
from agent import MODEL, client, run_baseline, run_progressive

EVAL_DATASET = [
    {
        "id": "Q1",
        "category": "Sales",
        "query": "What is our policy on offering a 15% discount to a client?",
        "ground_truth": "11%-20% tier requires Sales Manager approval in Salesforce. Applies only to annual or multi-year contracts, never monthly plans.",
    },
    {
        "id": "Q2",
        "category": "HR Handbook",
        "query": "How many weeks of paid parental leave do secondary caregivers get, and what is the ramp-back schedule?",
        "ground_truth": "Secondary caregivers get 6 weeks of fully paid parental leave within 12 months. Returning parents can take a 4-week gradual ramp-back schedule (4 days/week at 100% pay).",
    },
    {
        "id": "Q3",
        "category": "HR Handbook",
        "query": "What is the annual Learning & Development budget and when is manager sign-off required?",
        "ground_truth": "₹75,000 annual L&D budget. Expenses under ₹15,000 are auto-approved; above ₹15,000 requires manager sign-off in Workday. Unused budget does not carry over.",
    },
    {
        "id": "Q4",
        "category": "HR Handbook",
        "query": "What is our ESOP vesting schedule and post-termination exercise window?",
        "ground_truth": "4-year vesting schedule with a 1-year cliff (25% vested), then monthly vesting (1/48th per month) for 36 months. 90-day post-termination exercise window.",
    },
    {
        "id": "Q5",
        "category": "HR Handbook",
        "query": "When do employees qualify for a paid sabbatical and what are the cash tenure bonuses?",
        "ground_truth": "4-week fully paid sabbatical after 4 years of continuous service (scheduled 3 months in advance, cannot be split). Cash bonuses: ₹25,000 at 2 years, ₹50,000 at 3 years, ₹1,00,000 at 5 years.",
    },
    {
        "id": "Q6",
        "category": "HR Remote",
        "query": "What are our core collaboration hours and home office setup stipend?",
        "ground_truth": "Core collaboration hours are 10:30 AM to 4:00 PM IST. One-time ₹40,000 home office setup stipend reimbursed via Expensify.",
    },
    {
        "id": "Q7",
        "category": "Operations",
        "query": "What is the daily meal allowance cap during business travel and the flight class rule?",
        "ground_truth": "Meal allowance is capped at ₹2,500 per day (alcohol not reimbursed). Economy class is standard for flights under 6 hours; submit reports via Expensify within 30 days.",
    },
    {
        "id": "Q8",
        "category": "Security",
        "query": "Which password hashing algorithms are allowed and how often must production API keys rotate?",
        "ground_truth": "Use Argon2id or bcrypt (cost factor >= 12), never MD5 or SHA-1. Production service API keys must rotate every 90 days.",
    },
    {
        "id": "Q9",
        "category": "Security",
        "query": "Within how many minutes must a suspected security breach be reported, and should we shut down compromised servers?",
        "ground_truth": "Report within 15 minutes to #sec-incidents and security@company.com. Do NOT delete logs or shut down compromised servers; isolate them from the network instead.",
    },
    {
        "id": "Q10",
        "category": "Security",
        "query": "What encryption standards are required for PII at rest and in transit, and what is the deletion SLA?",
        "ground_truth": "AES-256 at rest and TLS 1.3 in transit. Honor user data deletion requests (GDPR/CCPA) within 30 days.",
    },
]


def run_with_retry(fn, *args, **kwargs):
    """Retry automatically with backoff if a 429 rate-limit error occurs."""
    for attempt in range(4):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            if ("429" in str(e) or "rate" in str(e).lower()) and attempt < 3:
                wait = 15 * (attempt + 1)
                print(f"  [Rate limit hit - waiting {wait}s before retry...]")
                time.sleep(wait)
            else:
                raise


def judge_pair(
    query: str, ground_truth: str, prog_ans: str, base_ans: str
) -> tuple[int, str, int, str]:
    """Evaluate both answers in one LLM-as-a-Judge call to save API quota."""
    prompt = (
        "You are a strict QA evaluator. Score both Candidate A and Candidate B against the Ground Truth.\n"
        "Scoring rubric (1 to 5):\n"
        "5 = All key facts present, zero hallucinations.\n"
        "4 = Most key facts present, minor omission, zero hallucinations.\n"
        "3 = Partially correct or missing important conditions.\n"
        "2 = Major omissions or minor factual error.\n"
        "1 = Wrong answer or contains hallucinated facts/dates not in Ground Truth.\n\n"
        f"Question: {query}\n"
        f"Ground Truth: {ground_truth}\n\n"
        f"Candidate A (Progressive): {prog_ans}\n\n"
        f"Candidate B (Baseline): {base_ans}\n\n"
        'Respond ONLY with valid JSON: {"a_score": <1-5>, "a_note": "<8-word reason>", '
        '"b_score": <1-5>, "b_note": "<8-word reason>"}'
    )
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
    )
    try:
        data = json.loads(resp.choices[0].message.content)
        return (
            int(data.get("a_score", 3)),
            str(data.get("a_note", "")),
            int(data.get("b_score", 3)),
            str(data.get("b_note", "")),
        )
    except Exception:
        return 3, "Parse fallback", 3, "Parse fallback"


def main() -> None:
    results = []
    print(f"\nRunning 10-Query Benchmark on {MODEL}...\n")
    print(f"{'ID':<3} {'Category':<11} {'Prog':>5} {'Base':>5} {'Save':>6} {'Acc(P/B)':>8}")
    print("-" * 44)

    for item in EVAL_DATASET:
        q = item["query"]
        gt = item["ground_truth"]

        t0 = time.perf_counter()
        prog_ans, prog_tok = run_with_retry(run_progressive, q, verbose=False)
        prog_lat = round(time.perf_counter() - t0, 2)

        t1 = time.perf_counter()
        base_ans, base_tok = run_with_retry(run_baseline, q)
        base_lat = round(time.perf_counter() - t1, 2)

        prog_score, prog_note, base_score, base_note = run_with_retry(
            judge_pair, q, gt, prog_ans, base_ans
        )

        saved_pct = round(((base_tok - prog_tok) / base_tok) * 100, 1)
        acc_str = f"{prog_score}/5|{base_score}/5"

        print(
            f"{item['id']:<3} {item['category']:<11} {prog_tok:>5} {base_tok:>5} "
            f"{saved_pct:>5.1f}% {acc_str:>8}"
        )

        results.append(
            {
                "id": item["id"],
                "category": item["category"],
                "query": q,
                "progressive": {
                    "tokens": prog_tok,
                    "latency_s": prog_lat,
                    "accuracy": prog_score,
                    "judge_note": prog_note,
                    "answer": prog_ans,
                },
                "baseline": {
                    "tokens": base_tok,
                    "latency_s": base_lat,
                    "accuracy": base_score,
                    "judge_note": base_note,
                    "answer": base_ans,
                },
                "token_savings_pct": saved_pct,
            }
        )
        time.sleep(6)  # Pace requests safely within free-tier RPM limits

    avg_prog_tok = round(sum(r["progressive"]["tokens"] for r in results) / len(results), 1)
    avg_base_tok = round(sum(r["baseline"]["tokens"] for r in results) / len(results), 1)
    total_saved_pct = round(((avg_base_tok - avg_prog_tok) / avg_base_tok) * 100, 1)
    avg_prog_acc = round(sum(r["progressive"]["accuracy"] for r in results) / len(results), 2)
    avg_base_acc = round(sum(r["baseline"]["accuracy"] for r in results) / len(results), 2)
    avg_prog_lat = round(sum(r["progressive"]["latency_s"] for r in results) / len(results), 2)
    avg_base_lat = round(sum(r["baseline"]["latency_s"] for r in results) / len(results), 2)

    print("-" * 44)
    print(
        f"{'AVG':<15} {avg_prog_tok:>5.0f} {avg_base_tok:>5.0f} "
        f"{total_saved_pct:>5.1f}% {avg_prog_acc:.1f}|{avg_base_acc:.1f}\n"
    )
    print(f"Avg Latency -> Prog: {avg_prog_lat}s | Base: {avg_base_lat}s")

    Path("benchmark_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

    md_lines = [
        "# Context Engineering Benchmark Report",
        "",
        f"**Model:** `{MODEL}` | **Knowledge Base:** 19 Policy Docs (6 Departments) | **Queries:** {len(results)}",
        "",
        "## Summary Metrics",
        "",
        "| Metric | Progressive Disclosure | Baseline (Full Context) | Delta |",
        "| :--- | :---: | :---: | :---: |",
        f"| **Avg Prompt Tokens / Query** | **{avg_prog_tok}** | {avg_base_tok} | **-{total_saved_pct}% tokens** |",
        f"| **Avg Accuracy Score (LLM Judge)** | **{avg_prog_acc} / 5.0** | {avg_base_acc} / 5.0 | **+{round(avg_prog_acc - avg_base_acc, 2)}** |",
        f"| **Avg Latency** | {avg_prog_lat}s | {avg_base_lat}s | +{round(avg_prog_lat - avg_base_lat, 2)}s (multi-turn) |",
        "",
        "## Per-Query Breakdown",
        "",
        "| ID | Category | Prog Tokens | Base Tokens | Savings | Prog Acc | Base Acc |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in results:
        md_lines.append(
            f"| {r['id']} | {r['category']} | {r['progressive']['tokens']} | "
            f"{r['baseline']['tokens']} | {r['token_savings_pct']}% | "
            f"{r['progressive']['accuracy']}/5 | {r['baseline']['accuracy']}/5 |"
        )

    Path("BENCHMARK_REPORT.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print("\nSaved benchmark_results.json and BENCHMARK_REPORT.md!")


if __name__ == "__main__":
    main()