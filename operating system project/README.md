# System Resource Anomaly Diagnosis Agent

An OS-interactive agentic AI monitoring system for real-time resource anomaly diagnosis.

## Real-World Problem

Student laptops and workstations can become slow, frozen, or unstable because of high CPU usage, memory pressure, disk I/O overload, or abnormal background processes. Traditional OS monitors show raw metrics, but they do not automatically detect anomalies, explain likely causes, or generate structured reports.

This project helps users understand system problems faster by combining OS sensing, rule-based anomaly detection, optional LLM reasoning, terminal alerts, and JSON diagnostic reports.

## Agentic AI Workflow

```text
Perception -> Detection -> Reasoning -> Action -> Output
```

- Perception: collect CPU, memory, disk I/O, disk usage, and top process data.
- Detection: apply threshold rules to identify abnormal resource states.
- Reasoning: diagnose possible root causes through an LLM API when configured, or through a local fallback rule system.
- Action: generate alerts, warning records, and structured reports.
- Output: print live CLI status and save JSON/log files.

## Core Architecture

- `cli_agent.py`: command-line runner and monitoring loop.
- `os_agent/collector.py`: collects OS metrics with `psutil`.
- `os_agent/detector.py`: applies anomaly threshold rules.
- `os_agent/diagnoser.py`: performs LLM-based or fallback diagnosis.
- `os_agent/storage.py`: writes JSON reports and alert history.
- `tests/`: unit tests for detection and fallback diagnosis.

## System Diagram

The project system diagram is available in:

- `SYSTEM_DIAGRAM.md`
- `system_diagram.svg`

## Anomaly Rules

- CPU usage above 85% for two consecutive checks.
- Memory usage above 90% for two consecutive checks.
- Disk write speed above 100 MB/s for two consecutive checks.
- Disk usage above 90%.

## Run the Project

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run a normal monitoring session:

```bash
python cli_agent.py --interval 30
```

Run a short demo:

```bash
python cli_agent.py --interval 5 --samples 3
```

Run a quick anomaly demo by lowering the memory threshold:

```bash
python cli_agent.py --interval 5 --samples 3 --memory-threshold 1
```

This is the recommended demo command because it safely triggers an alert without intentionally stressing the machine.

## Output Files

Runtime output is saved under `data/`:

- `data/latest_metrics.json`
- `data/alerts.json`
- `data/agent.log`

The project works without an API key by using local fallback diagnosis. If `OPENAI_API_KEY` or `DEEPSEEK_API_KEY` is configured, the system can use API inference for diagnosis. For a recorded demo, fallback mode is recommended for privacy and reliability because no process information is sent to an external API.

Optional OpenAI API setup:

```bash
export OPENAI_API_KEY="your_api_key_here"
export LLM_MODEL="gpt-4o-mini"
```

Optional DeepSeek API setup:

```bash
export DEEPSEEK_API_KEY="your_api_key_here"
export LLM_MODEL="deepseek-chat"
```

## Run Tests

```bash
python -m unittest tests.test_detector tests.test_diagnoser
```

## Course Scope

This project does not train a custom model, use robotics, implement a multi-agent system, or build complex RAG. It focuses on OS interaction, automation, decision-making, and agentic workflow design.

## GenAI Tool Usage

ChatGPT was used as a GenAI assistant for project planning, documentation refinement, demo script preparation, and debugging guidance. The implemented system also supports optional OpenAI or DeepSeek API inference for anomaly diagnosis when an API key is configured.
