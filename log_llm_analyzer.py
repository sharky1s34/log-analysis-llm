import sys
import ollama

def analyze_logs_with_llm(logs):
    # Send logs to local Ollama model
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": "You are a cybersecurity assistant. Summarize logs, detect anomalies, and flag suspicious incidents."},
            {"role": "user", "content": logs}
        ]
    )
    return response['message']['content']

def read_logs(filepath):
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python log_llm_analyzer.py <logfile>")
        sys.exit(1)

    logfile = sys.argv[1]
    logs = read_logs(logfile)

    print("🔍 Sending logs to LLM for analysis...\n")
    analysis = analyze_logs_with_llm(logs)
    print("📊 Analysis Result:\n")
    print(analysis)

if __name__ == "__main__":
    main()
