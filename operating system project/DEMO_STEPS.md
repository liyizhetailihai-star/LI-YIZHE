# Demo Steps

Use these steps to demonstrate the project workflow from the project plan:

```text
Perception -> Detection -> Reasoning -> Action -> Output
```

## 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 2. Run a Short Monitoring Demo

```bash
python cli_agent.py --interval 5 --samples 3
```

This shows normal OS metric collection: CPU, memory, disk usage, disk I/O speed, and top process data.

## 3. Trigger a Safe Anomaly Demo

```bash
python cli_agent.py --interval 5 --samples 3 --memory-threshold 1
```

This lowers the memory threshold for demo purposes, so the system can trigger an alert quickly without creating heavy CPU or disk load.

## 4. Show Generated Output Files

```bash
type data\latest_metrics.json
type data\alerts.json
type data\agent.log
```

On Linux or WSL, use:

```bash
cat data/latest_metrics.json
cat data/alerts.json
cat data/agent.log
```

## Suggested Demo Explanation

This project is an OS-interactive agentic AI monitoring system. It senses system resource usage, detects abnormal states through threshold rules, reasons about possible root causes using either LLM API inference or local fallback logic, creates terminal alerts, and writes structured JSON diagnostic reports.

For demo safety, the memory threshold is lowered to trigger an alert quickly without stressing the computer. The project supports LLM API diagnosis when an API key is configured, but this demo uses local fallback diagnosis for privacy and reliability.
