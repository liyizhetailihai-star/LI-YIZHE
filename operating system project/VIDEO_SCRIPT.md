# Demo Video Script

## Commands to Show

```bash
cd ~/os-project
source .venv/bin/activate
python cli_agent.py --interval 5 --samples 3 --memory-threshold 1
cat data/latest_metrics.json
cat data/alerts.json
cat data/agent.log
```

## Short Narration

Hello, my project is System Resource Anomaly Diagnosis Agent, an OS-interactive agentic AI monitoring system.

The real-world problem is that student laptops and personal workstations can become slow, frozen, or unstable because of high CPU usage, memory pressure, disk overload, or abnormal background processes. Traditional system monitors show raw metrics, but they do not automatically explain the possible root cause or recommend actions.

This project follows a complete agentic AI loop: perception, detection, reasoning, action, and output. First, it collects operating-system metrics such as CPU usage, memory usage, disk usage, disk I/O speed, and top process data. Then it detects abnormal states using threshold rules. After that, it performs diagnosis using either optional LLM API inference or local fallback logic. Finally, it prints terminal alerts and saves structured JSON reports and log files.

For demo safety, I lower the memory threshold to trigger an anomaly quickly without stressing the computer. In a real environment, the default memory threshold is 90 percent.

This demo uses local fallback diagnosis for privacy and reliability. The project supports OpenAI or DeepSeek API diagnosis when an API key is configured, but I am not showing an API key in the video.

The generated output files are `latest_metrics.json`, `alerts.json`, and `agent.log`. These files show the agent's monitoring output, alert result, diagnosis source, and historical record.

I used ChatGPT as a GenAI tool to help with project planning, documentation, demo preparation, and debugging guidance.
