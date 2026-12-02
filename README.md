# 🧠 Progressive Disclosure Context Engine

An AI agent architecture demonstrating **Context Engineering** via **Progressive Disclosure** (on-demand tool-based retrieval) compared against a traditional **Full-Context Baseline** (upfront document dumping).

Built with Python, Gemini API (`gemini-3.5-flash-lite`), automated LLM-as-a-Judge benchmarking, and an interactive Streamlit observability UI.

## 📊 Benchmark Results (10-Query Cross-Department Suite)

Evaluated across **19 corporate policy documents** spanning 6 departments (Sales, HR, Operations, Security, Engineering):

| Metric | Progressive Disclosure | Baseline (Full Context) | Impact |
| :--- | :---: | :---: | :---: |
| **Avg Prompt Tokens / Query** | **1,880** | 3,353 | **-43.9% tokens** (up to 62.0% saved) |
| **Avg Factual Accuracy (LLM Judge)** | **4.7 / 5.0** | 4.4 / 5.0 | **+0.3** (eliminates context rot) |
| **Avg End-to-End Latency** | **3.36s** | 4.62s | **-1.26s faster** |

## 🏗️ Architecture & Key Features

- **Surgical Context Retrieval (`tools/file_tools.py`):**
  - `list_available_context()`: Lightweight metadata index of all 19 policy files.
  - `search_in_files(keyword)`: Grep-style keyword search returning matching snippets with line numbers.
  - `read_section(filename, heading)`: Loads only the target Markdown section instead of the entire document.
  - `read_full_file(filename)`: Path-traversal-safe full document reader.
- **Automated Evaluation Pipeline (`benchmark.py`):** Runs both architectures across 10 ground-truth queries with automatic `429` rate-limit retry logic and single-call pairwise **LLM-as-a-Judge** scoring.
- **Interactive Web Studio (`app.py`):** Streamlit app featuring a live Side-by-Side Comparison Arena, expandable **Agent Execution Trace Inspector**, Benchmark Analytics dashboard, and Knowledge Base Explorer.

## 🚀 Quick Start

1. **Clone & install dependencies:**
   ```bash
   git clone <your-repo-url>
   cd progressive-assistant
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   pip install -r requirements.txt