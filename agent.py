import json
import os
import time
from dotenv import load_dotenv
from openai import OpenAI
from tools.file_tools import (
    RULES_DIR,
    TOOL_SCHEMAS,
    list_available_context,
    read_full_file,
    read_section,
    search_in_files,
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = (
    "You are a precise assistant. Before answering domain-specific requests, "
    "use search_in_files (for specific keywords) or list_available_context to find "
    "the right file. For large files, prefer read_section over read_full_file to "
    "minimize token usage. Follow the retrieved rules strictly."
)


def run_progressive_with_trace(user_query: str, verbose: bool = False) -> dict:
    """Run progressive disclosure and return answer, token metrics, and tool trace."""
    t0 = time.perf_counter()
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query},
    ]

    total_tokens = 0
    trace = []

    while True:
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOL_SCHEMAS
        )
        turn_tokens = response.usage.prompt_tokens
        total_tokens += turn_tokens
        msg = response.choices[0].message
        messages.append(msg)

        if not msg.tool_calls:
            return {
                "answer": msg.content,
                "tokens": total_tokens,
                "latency_s": round(time.perf_counter() - t0, 2),
                "trace": trace,
            }

        for call in msg.tool_calls:
            args = json.loads(call.function.arguments) if call.function.arguments else {}

            if call.function.name == "list_available_context":
                if verbose:
                    print("  -> [Tool Call] list_available_context()")
                result = list_available_context()
            elif call.function.name == "search_in_files":
                if verbose:
                    print(f"  -> [Tool Call] search_in_files('{args['keyword']}')")
                result = search_in_files(args["keyword"])
            elif call.function.name == "read_section":
                if verbose:
                    print(f"  -> [Tool Call] read_section('{args['filename']}', '{args['heading']}')")
                result = read_section(args["filename"], args["heading"])
            elif call.function.name == "read_full_file":
                if verbose:
                    print(f"  -> [Tool Call] read_full_file('{args['filename']}')")
                result = read_full_file(args["filename"])
            else:
                result = "Error: Unknown tool."

            trace.append(
                {
                    "step": len(trace) + 1,
                    "tool": call.function.name,
                    "args": args,
                    "turn_tokens": turn_tokens,
                    "output": result,
                }
            )
            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": result}
            )


def run_progressive(user_query: str, verbose: bool = True) -> tuple[str, int]:
    """CLI-compatible wrapper returning (answer, total_tokens)."""
    res = run_progressive_with_trace(user_query, verbose=verbose)
    return res["answer"], res["tokens"]


def run_baseline(user_query: str) -> tuple[str, int]:
    """Dump all rule files into the system prompt upfront for comparison."""
    all_rules = "\n\n".join(
        f"--- {p.relative_to(RULES_DIR).as_posix()} ---\n{p.read_text(encoding='utf-8')}"
        for p in sorted(RULES_DIR.rglob("*.md"))
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": f"Follow all applicable rules:\n\n{all_rules}"},
            {"role": "user", "content": user_query},
        ],
    )
    return response.choices[0].message.content, response.usage.prompt_tokens


def run_baseline_with_metrics(user_query: str) -> dict:
    """Run full-context baseline and return answer, token count, and latency."""
    t0 = time.perf_counter()
    answer, tokens = run_baseline(user_query)
    return {
        "answer": answer,
        "tokens": tokens,
        "latency_s": round(time.perf_counter() - t0, 2),
    }