from __future__ import annotations

import json
from collections import deque
from pathlib import Path
from threading import Lock


class AgentStore:
    def __init__(self, max_metrics: int = 120, max_alerts: int = 100) -> None:
        self.metrics = deque(maxlen=max_metrics)
        self.alerts = deque(maxlen=max_alerts)
        self._lock = Lock()
        self._alert_id = 0
        self.llm_seen = False
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)

    def next_alert_id(self) -> int:
        with self._lock:
            self._alert_id += 1
            return self._alert_id

    def add_metric(self, metric: dict) -> None:
        with self._lock:
            self.metrics.append(metric)
        self._write_json("latest_metrics.json", list(self.metrics))

    def add_alert(self, alert: dict) -> None:
        if alert.get("diagnosis", {}).get("source") == "llm":
            self.llm_seen = True
        with self._lock:
            self.alerts.appendleft(alert)
        self._write_json("alerts.json", list(self.alerts))

    def get_metrics(self, limit: int | None = None) -> list[dict]:
        with self._lock:
            items = list(self.metrics)
        return items[-limit:] if limit else items

    def latest_metric(self) -> dict | None:
        with self._lock:
            return self.metrics[-1] if self.metrics else None

    def get_alerts(self, limit: int | None = None) -> list[dict]:
        with self._lock:
            items = list(self.alerts)
        return items[:limit] if limit else items

    def _write_json(self, filename: str, payload: object) -> None:
        path = self.data_dir / filename
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
