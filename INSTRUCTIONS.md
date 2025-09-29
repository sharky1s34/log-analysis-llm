# Log Analyzer with Ollama – Instructions & Guide

## 📦 Requirements
- macOS (tested on MacBook Pro, Apple Silicon M3 Pro)
- [Ollama](https://ollama.ai/) installed
- Python 3.10+ with `venv`
- Installed dependencies:
  ```bash
  pip install ollama

  
🚀 Setup

Clone or download this project folder.

Create and activate a Python virtual environment:

python3 -m venv venv
source venv/bin/activate


Install requirements:

pip install ollama


Pull a model with Ollama (LLaMA 3 recommended):

ollama pull llama3

▶️ Usage

Run the analyzer with any log file:

python log_llm_analyzer.py auth.log

⚙️ How It Works

Read Logs: The script loads a system log file (auth.log, syslog, or any text-based log).

Send to LLM: Logs are sent to the Ollama LLaMA 3 model via the Python API.

LLM Analysis: The model summarizes events, flags anomalies, and explains findings in plain language.

Output: Results are printed to the console.

🧠 Notes

Logs are sent in plain text to the local LLM — no external servers are used.

For large logs, consider batching into smaller chunks (future improvement).

Different models can be tested by changing the model="llama3" line in the script.

✅ Example Use Cases

Detecting brute force SSH attempts.

Summarizing system logins and authentication events.

Identifying anomalies in system operations.