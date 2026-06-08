# System Diagram

```mermaid
flowchart LR
    A["Operating System\nCPU, Memory, Disk I/O, Processes"] --> B["Perception Layer\ncollector.py / psutil"]
    B --> C["Detection Layer\ndetector.py / threshold rules"]
    C --> D["Reasoning Layer\ndiagnoser.py\nLLM API or fallback logic"]
    D --> E["Action Layer\nstorage.py\nalerts and reports"]
    E --> F["Output Layer\nCLI alert, JSON report, log file"]

    F --> G["latest_metrics.json"]
    F --> H["alerts.json"]
    F --> I["agent.log"]
```

## Layer Summary

- Perception: collects CPU, memory, disk usage, disk I/O, and top process data.
- Detection: identifies abnormal resource states using threshold rules.
- Reasoning: diagnoses possible root causes with optional LLM API inference or local fallback logic.
- Action: creates alert records and structured diagnostic reports.
- Output: displays terminal alerts and saves JSON/log files.
