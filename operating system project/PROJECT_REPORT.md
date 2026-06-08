# System Resource Anomaly Diagnosis Agent

## 1. Project Overview

This project implements an OS-interactive agentic AI system for real-time resource anomaly diagnosis. It monitors CPU usage, memory usage, disk usage, disk I/O speed, and top running processes. When abnormal resource usage is detected, it generates an alert and creates a structured diagnosis report with a likely root cause, risk level, suspicious processes, and troubleshooting recommendation.

## 2. Real-World Problem

Student workstations and personal laptops often lag, freeze, or crash because of rogue background processes, high CPU or memory usage, disk I/O overload, or low disk space. Traditional operating-system monitors show raw numbers, but they usually do not provide intelligent anomaly detection, root-cause analysis, automatic alerts, or decision support.

This system reduces manual troubleshooting time by sensing OS state, detecting abnormal patterns, and producing readable diagnostic output.

## 3. Agentic AI Loop

The project follows this complete agent loop:

```text
Perception -> Detection -> Reasoning -> Action -> Output
```

- Perception: collects real-time OS metrics with `psutil`.
- Detection: applies threshold rules for CPU, memory, disk write speed, and disk usage.
- Reasoning: uses an LLM API for diagnosis when configured, or a local fallback diagnosis when no API key is available.
- Action: creates alert records, warning logs, and JSON diagnosis reports.
- Output: displays live command-line monitoring output and stores structured files for later review.

## 4. System Architecture

- Perception Layer: `collector.py` collects CPU, memory, disk, and process data.
- Detection Layer: `detector.py` applies threshold rules and consecutive abnormal sample filtering.
- Reasoning Layer: `diagnoser.py` calls an optional OpenAI or DeepSeek API, or uses fallback logic.
- Action Layer: `storage.py` saves metrics and alerts.
- Output Layer: `cli_agent.py` prints live monitoring status and alert diagnosis.

## 5. Implementation Details

The system is implemented in Python. The command-line runner collects metrics at a configurable interval, evaluates anomaly rules, prints monitoring status, and writes structured output files.

The main output files are:

- `data/latest_metrics.json`
- `data/alerts.json`
- `data/agent.log`

## 6. Anomaly Rules

- CPU usage above 85% for two consecutive checks.
- Memory usage above 90% for two consecutive checks.
- Disk write speed above 100 MB/s for two consecutive checks.
- Disk usage above 90%.

Consecutive checks reduce false positives caused by short temporary spikes.

## 7. AI Diagnosis

If an API key is configured, the system sends compact anomaly data to an LLM API and requests structured JSON diagnosis. If no API key is available, the project still works through fallback diagnosis. This keeps the demo reliable without internet access or API credits.

The LLM is used for API inference only. The project does not train a custom model.

For the recorded demonstration, fallback mode is recommended for privacy and reliability. The agent still performs the reasoning-layer task by generating root cause analysis, risk level, suspicious processes, and troubleshooting recommendations locally.

## 8. Testing and Evaluation

The project includes unit tests for anomaly detection and fallback diagnosis. During the demo, the monitoring loop can be run with a lower memory threshold to trigger an alert quickly and safely:

```bash
python cli_agent.py --interval 5 --samples 3 --memory-threshold 1
```

This demonstrates the full workflow without intentionally stressing the computer.

## 9. Limitations and Future Work

The current system uses fixed rule-based thresholds, so it may not adapt automatically to every workload. Future improvements could add user-configurable threshold profiles, longer historical trend analysis, email notifications, and deeper process inspection.

## 10. Conclusion

This project demonstrates a complete OS-interactive agentic AI workflow. It combines system sensing, anomaly detection, AI-assisted reasoning, automated alerts, JSON diagnostic reports, and historical log recording.

## 11. GenAI Tool Usage

ChatGPT was used as a GenAI assistant for project planning, documentation refinement, demo script preparation, and debugging guidance. The system design also includes optional OpenAI or DeepSeek API inference for anomaly diagnosis when an API key is configured.
