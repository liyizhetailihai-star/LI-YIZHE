from __future__ import annotations

import argparse
import logging
import time
from datetime import datetime, timezone
from pathlib import Path

from os_agent.collector import collect_metrics
from os_agent.detector import AnomalyDetector
from os_agent.diagnoser import diagnose_anomaly
from os_agent.storage import AgentStore


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def print_metrics(metrics: dict) -> None:
    print(
        f"[{metrics['timestamp']}] "
        f"CPU={metrics['cpu_percent']}% "
        f"MEM={metrics['memory_percent']}% "
        f"DISK={metrics['disk_percent']}% "
        f"WRITE={metrics['disk_write_mb_s']} MB/s"
    )


def print_alert(alert: dict) -> None:
    anomaly = alert["anomaly"]
    diagnosis = alert["diagnosis"]
    print("\n=== ANOMALY ALERT ===")
    print(f"Type: {anomaly['type']}")
    print(f"Severity: {anomaly['severity']}")
    print(f"Observed: {anomaly['observed_value']} | Threshold: {anomaly['threshold']}")
    print(f"Root cause: {diagnosis['root_cause']}")
    print(f"Risk level: {diagnosis['risk_level']}")
    print(f"Suspicious processes: {', '.join(diagnosis.get('suspicious_processes', []))}")
    print(f"Recommendation: {diagnosis['recommendation']}")
    print(f"Diagnosis source: {diagnosis['source']}")
    print("=====================\n")


def configure_logging() -> None:
    Path("data").mkdir(exist_ok=True)
    logging.basicConfig(
        filename="data/agent.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )


def run_agent(
    interval: int,
    samples: int | None,
    cpu_threshold: float,
    memory_threshold: float,
    disk_write_threshold: float,
    disk_usage_threshold: float,
) -> None:
    configure_logging()
    store = AgentStore()
    detector = AnomalyDetector(
        cpu_threshold=cpu_threshold,
        memory_threshold=memory_threshold,
        disk_write_threshold_mb_s=disk_write_threshold,
        disk_usage_threshold=disk_usage_threshold,
    )
    count = 0

    print("System Resource Anomaly Diagnosis Agent started.")
    print("Press Ctrl+C to stop.\n")
    logging.info("Agent started with interval=%s seconds", interval)

    while samples is None or count < samples:
        metrics = collect_metrics()
        store.add_metric(metrics)
        print_metrics(metrics)
        logging.info(
            "Metric sample CPU=%s MEM=%s DISK=%s WRITE=%s",
            metrics["cpu_percent"],
            metrics["memory_percent"],
            metrics["disk_percent"],
            metrics["disk_write_mb_s"],
        )

        anomalies = detector.evaluate(metrics)
        for anomaly in anomalies:
            diagnosis = diagnose_anomaly(anomaly, metrics)
            alert = {
                "id": store.next_alert_id(),
                "timestamp": utc_now_iso(),
                "anomaly": anomaly,
                "diagnosis": diagnosis,
            }
            store.add_alert(alert)
            print_alert(alert)
            logging.warning("Alert generated: %s", alert)

        count += 1
        if samples is None or count < samples:
            time.sleep(interval)

    logging.info("Agent finished after %s samples", count)
    print("\nFinished. Output files are saved in the data/ directory.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the OS anomaly diagnosis agent in CLI mode.")
    parser.add_argument("--interval", type=int, default=30, help="seconds between samples")
    parser.add_argument("--samples", type=int, default=None, help="number of samples to collect")
    parser.add_argument("--cpu-threshold", type=float, default=85.0, help="CPU anomaly threshold")
    parser.add_argument("--memory-threshold", type=float, default=90.0, help="memory anomaly threshold")
    parser.add_argument("--disk-write-threshold", type=float, default=100.0, help="disk write MB/s anomaly threshold")
    parser.add_argument("--disk-usage-threshold", type=float, default=90.0, help="disk usage anomaly threshold")
    args = parser.parse_args()
    try:
        run_agent(
            interval=args.interval,
            samples=args.samples,
            cpu_threshold=args.cpu_threshold,
            memory_threshold=args.memory_threshold,
            disk_write_threshold=args.disk_write_threshold,
            disk_usage_threshold=args.disk_usage_threshold,
        )
    except KeyboardInterrupt:
        logging.info("Agent stopped by user")
        print("\nStopped. Output files are saved in the data/ directory.")


if __name__ == "__main__":
    main()
