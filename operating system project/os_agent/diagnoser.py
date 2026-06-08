from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


def diagnose_anomaly(anomaly: dict, metrics: dict) -> dict:
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return fallback_diagnosis(anomaly, metrics)

    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")
    if os.getenv("DEEPSEEK_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        base_url = base_url or "https://api.deepseek.com/chat/completions"
        model = model or "deepseek-chat"
    else:
        base_url = base_url or "https://api.openai.com/v1/chat/completions"
        model = model or "gpt-4o-mini"

    prompt = {
        "task": "Diagnose an operating-system resource anomaly.",
        "anomaly": anomaly,
        "metrics": {
            "cpu_percent": metrics["cpu_percent"],
            "memory_percent": metrics["memory_percent"],
            "disk_percent": metrics["disk_percent"],
            "disk_read_mb_s": metrics["disk_read_mb_s"],
            "disk_write_mb_s": metrics["disk_write_mb_s"],
            "top_processes": metrics["top_processes"],
        },
        "output_schema": {
            "root_cause": "string",
            "risk_level": "low|medium|high|critical",
            "suspicious_processes": ["string"],
            "recommendation": "string",
        },
    }

    body = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "Return compact JSON only. Do not include markdown.",
            },
            {"role": "user", "content": json.dumps(prompt)},
        ],
        "temperature": 0.2,
    }

    request = urllib.request.Request(
        base_url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = json.loads(response.read().decode("utf-8"))
        content = payload["choices"][0]["message"]["content"]
        diagnosis = json.loads(content)
        diagnosis["source"] = "llm"
        return diagnosis
    except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError):
        diagnosis = fallback_diagnosis(anomaly, metrics)
        diagnosis["source"] = "fallback_after_llm_error"
        return diagnosis


def fallback_diagnosis(anomaly: dict, metrics: dict) -> dict:
    top = metrics.get("top_processes", [])
    suspicious = [f"{p['name']} (pid {p['pid']})" for p in top[:3]]
    anomaly_type = anomaly["type"]

    if anomaly_type == "high_cpu":
        root_cause = "One or more processes appear to be consuming sustained CPU time."
        recommendation = "Check the top CPU processes, close unnecessary tasks, or restart the suspicious service."
    elif anomaly_type == "high_memory":
        root_cause = "Memory pressure is high, possibly due to a large application or memory leak."
        recommendation = "Inspect high-memory processes, close unused applications, and consider restarting long-running services."
    elif anomaly_type == "high_disk_write":
        root_cause = "A process is writing data to disk at an unusually high rate."
        recommendation = "Check for downloads, database writes, logging loops, or backup jobs."
    elif anomaly_type == "high_disk_usage":
        root_cause = "The filesystem is near capacity."
        recommendation = "Remove temporary files, old logs, package caches, or large unused downloads."
    else:
        root_cause = "The system crossed a configured resource threshold."
        recommendation = "Review recent workload changes and the top running processes."

    return {
        "root_cause": root_cause,
        "risk_level": anomaly.get("severity", "medium"),
        "suspicious_processes": suspicious,
        "recommendation": recommendation,
        "source": "rule_fallback",
    }
