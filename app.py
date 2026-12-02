import json
from pathlib import Path
import pandas as pd
import streamlit as st
from agent import MODEL, run_baseline_with_metrics, run_progressive_with_trace
from tools.file_tools import RULES_DIR, list_available_context, read_full_file

st.set_page_config(
    page_title="Context Engineering Studio | Progressive Disclosure",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 Progressive Disclosure vs. Full-Context Agent")
st.caption(
    f"Model: `{MODEL}` | Architecture: On-Demand Tool Retrieval vs. Upfront Context Dumping"
)

tab_arena, tab_bench, tab_kb = st.tabs(
    ["⚡ Live Comparison Arena", "📊 Benchmark Analytics", "📂 Knowledge Base Explorer"]
)

# ---------------------------------------------------------
# TAB 1: LIVE COMPARISON ARENA & AGENT TRACE INSPECTOR
# ---------------------------------------------------------
with tab_arena:
    presets = [
        "How many weeks of paid parental leave do secondary caregivers get, and is there a ramp-back schedule?",
        "What is our policy on offering a 15% discount to a client?",
        "Which password hashing algorithms are allowed and how often must production API keys rotate?",
        "What is the daily meal allowance cap during business travel and the flight class rule?",
        "Write a Python function to count lines in a file following our engineering rules.",
    ]

    selected_preset = st.selectbox("Choose a sample query (or type your own below):", presets)
    user_query = st.text_input("Query:", value=selected_preset)

    if st.button("🚀 Run Side-by-Side Comparison", type="primary"):
        if not user_query.strip():
            st.warning("Please enter a query first.")
        else:
            with st.spinner("Running Progressive Disclosure & Baseline agents..."):
                prog = run_progressive_with_trace(user_query)
                base = run_baseline_with_metrics(user_query)

            saved_tokens = base["tokens"] - prog["tokens"]
            saved_pct = round((saved_tokens / base["tokens"]) * 100, 1) if base["tokens"] else 0.0
            lat_diff = round(prog["latency_s"] - base["latency_s"], 2)

            # Top KPI Cards
            m1, m2, m3, m4 = st.columns(4)
            m1.metric(
                "Progressive Prompt Tokens",
                f"{prog['tokens']:,}",
                delta=f"-{saved_pct}% ({saved_tokens:,} saved)",
                delta_color="inverse",
            )
            m2.metric("Baseline Prompt Tokens", f"{base['tokens']:,}")
            m3.metric(
                "Progressive Latency",
                f"{prog['latency_s']}s",
                delta=f"{lat_diff:+}s vs Baseline",
                delta_color="inverse",
            )
            m4.metric("Tool Calls Executed", len(prog["trace"]))

            st.divider()

            # Side-by-Side Answers + Trace
            col_prog, col_base = st.columns(2)

            with col_prog:
                st.subheader("✅ Progressive Disclosure (On-Demand)")
                st.markdown(prog["answer"])

                st.markdown("#### 🔍 Live Agent Execution Trace")
                if not prog["trace"]:
                    st.info("No external context needed — answered directly from base knowledge.")
                else:
                    for step in prog["trace"]:
                        arg_str = ", ".join(f"{k}='{v}'" for k, v in step["args"].items())
                        label = f"Step {step['step']}: `{step['tool']}({arg_str})` — {step['turn_tokens']} prompt tokens"
                        with st.expander(label, expanded=(step["step"] == len(prog["trace"]))):
                            st.code(step["output"], language="json" if step["output"].startswith("[") else "markdown")

            with col_base:
                st.subheader("📦 Baseline (All 19 Files Loaded Upfront)")
                st.markdown(base["answer"])
                st.caption(
                    f"Loaded all {len(list(RULES_DIR.rglob('*.md')))} markdown files into system prompt ({base['tokens']:,} tokens)."
                )

# ---------------------------------------------------------
# TAB 2: BENCHMARK ANALYTICS
# ---------------------------------------------------------
with tab_bench:
    results_file = Path("benchmark_results.json")
    if not results_file.exists():
        st.warning("No `benchmark_results.json` found. Run `python benchmark.py` first.")
    else:
        data = json.loads(results_file.read_text(encoding="utf-8"))
        df = pd.DataFrame(
            [
                {
                    "ID": r["id"],
                    "Category": r["category"],
                    "Query": r["query"],
                    "Progressive Tokens": r["progressive"]["tokens"],
                    "Baseline Tokens": r["baseline"]["tokens"],
                    "Savings (%)": r["token_savings_pct"],
                    "Prog Accuracy": r["progressive"]["accuracy"],
                    "Base Accuracy": r["baseline"]["accuracy"],
                    "Prog Judge Note": r["progressive"]["judge_note"],
                    "Base Judge Note": r["baseline"]["judge_note"],
                }
                for r in data
            ]
        )

        avg_prog = round(df["Progressive Tokens"].mean(), 1)
        avg_base = round(df["Baseline Tokens"].mean(), 1)
        avg_save = round(((avg_base - avg_prog) / avg_base) * 100, 1)

        k1, k2, k3 = st.columns(3)
        k1.metric("Avg Token Reduction", f"{avg_save}%", f"{avg_prog:,.0f} vs {avg_base:,.0f} tokens")
        k2.metric(
            "Avg Progressive Accuracy",
            f"{df['Prog Accuracy'].mean():.2f} / 5.0",
            f"+{df['Prog Accuracy'].mean() - df['Base Accuracy'].mean():.2f} vs Baseline",
        )
        k3.metric("Avg Baseline Accuracy", f"{df['Base Accuracy'].mean():.2f} / 5.0")

        st.subheader("Prompt Tokens per Query: Progressive vs. Baseline")
        chart_df = df.set_index("ID")[["Progressive Tokens", "Baseline Tokens"]]
        st.bar_chart(chart_df)

        st.subheader("Per-Query Evaluation & LLM-as-a-Judge Notes")
        st.dataframe(df, width="stretch", hide_index=True)

# ---------------------------------------------------------
# TAB 3: KNOWLEDGE BASE EXPLORER
# ---------------------------------------------------------
with tab_kb:
    st.subheader("Lightweight Context Index (`list_available_context`)")
    index_items = json.loads(list_available_context())
    st.dataframe(pd.DataFrame(index_items), width="stretch", hide_index=True)

    st.subheader("Inspect Raw Policy Document")
    all_files = [item["file"] for item in index_items]
    chosen_file = st.selectbox("Select file to preview:", all_files)
    if chosen_file:
        st.code(read_full_file(chosen_file), language="markdown")