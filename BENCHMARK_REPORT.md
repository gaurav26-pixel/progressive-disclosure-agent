# Context Engineering Benchmark Report

**Model:** `gemini-3.5-flash-lite` | **Knowledge Base:** 19 Policy Docs (6 Departments) | **Queries:** 10

## Summary Metrics

| Metric | Progressive Disclosure | Baseline (Full Context) | Delta |
| :--- | :---: | :---: | :---: |
| **Avg Prompt Tokens / Query** | **1879.6** | 3352.8 | **-43.9% tokens** |
| **Avg Accuracy Score (LLM Judge)** | **4.7 / 5.0** | 4.4 / 5.0 | **+0.3** |
| **Avg Latency** | 3.36s | 4.62s | +-1.26s (multi-turn) |

## Per-Query Breakdown

| ID | Category | Prog Tokens | Base Tokens | Savings | Prog Acc | Base Acc |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Q1 | Sales | 1983 | 3352 | 40.8% | 5/5 | 3/5 |
| Q2 | HR Handbook | 1924 | 3357 | 42.7% | 5/5 | 4/5 |
| Q3 | HR Handbook | 2365 | 3353 | 29.5% | 4/5 | 4/5 |
| Q4 | HR Handbook | 1542 | 3350 | 54.0% | 4/5 | 5/5 |
| Q5 | HR Handbook | 1703 | 3352 | 49.2% | 5/5 | 5/5 |
| Q6 | HR Remote | 1510 | 3348 | 54.9% | 5/5 | 4/5 |
| Q7 | Operations | 2320 | 3352 | 30.8% | 5/5 | 5/5 |
| Q8 | Security | 1275 | 3351 | 62.0% | 5/5 | 5/5 |
| Q9 | Security | 1629 | 3356 | 51.5% | 5/5 | 4/5 |
| Q10 | Security | 2545 | 3357 | 24.2% | 4/5 | 5/5 |
