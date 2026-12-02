import sys
from agent import run_baseline, run_progressive

if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "Write a Python function to count lines in a file."

    print(f"Query: {query}\n")

    prog_answer, prog_tokens = run_progressive(query)
    print("=== PROGRESSIVE DISCLOSURE ===")
    print(prog_answer)
    print(f"\n[Prompt Tokens: {prog_tokens}]\n")

    base_answer, base_tokens = run_baseline(query)
    print("=== BASELINE (ALL FILES LOADED) ===")
    print(base_answer)
    print(f"\n[Prompt Tokens: {base_tokens}]") 