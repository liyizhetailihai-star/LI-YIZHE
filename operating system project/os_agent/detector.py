from __future__ import annotations


class AnomalyDetector:
    def __init__(
        self,
        cpu_threshold: float = 85.0,
        memory_threshold: float = 90.0,
        disk_write_threshold_mb_s: float = 100.0,
        disk_usage_threshold: float = 90.0,
    ) -> None:
        self.cpu_threshold = cpu_threshold
        self.memory_threshold = memory_threshold
        self.disk_write_threshold_mb_s = disk_write_threshold_mb_s
        self.disk_usage_threshold = disk_usage_threshold
        self._cpu_high_count = 0
        self._memory_high_count = 0
        self._disk_write_high_count = 0

    def evaluate(self, metrics: dict) -> list[dict]:
        anomalies = []

        cpu = metrics["cpu_percent"]
        self._cpu_high_count = self._cpu_high_count + 1 if cpu > self.cpu_threshold else 0
        if self._cpu_high_count >= 2:
            anomalies.append(
                {
                    "type": "high_cpu",
                    "severity": "high" if cpu < 95 else "critical",
                    "message": f"CPU usage stayed above {self.cpu_threshold}% for consecutive checks.",
                    "observed_value": cpu,
                    "threshold": self.cpu_threshold,
                }
            )

        memory = metrics["memory_percent"]
        self._memory_high_count = self._memory_high_count + 1 if memory > self.memory_threshold else 0
        if self._memory_high_count >= 2:
            anomalies.append(
                {
                    "type": "high_memory",
                    "severity": "high" if memory < 97 else "critical",
                    "message": f"Memory usage stayed above {self.memory_threshold}% for consecutive checks.",
                    "observed_value": memory,
                    "threshold": self.memory_threshold,
                }
            )

        disk_write = metrics["disk_write_mb_s"]
        self._disk_write_high_count = (
            self._disk_write_high_count + 1 if disk_write > self.disk_write_threshold_mb_s else 0
        )
        if self._disk_write_high_count >= 2:
            anomalies.append(
                {
                    "type": "high_disk_write",
                    "severity": "medium" if disk_write < 200 else "high",
                    "message": "Disk write speed stayed unusually high.",
                    "observed_value": disk_write,
                    "threshold": self.disk_write_threshold_mb_s,
                }
            )

        disk_percent = metrics["disk_percent"]
        if disk_percent > self.disk_usage_threshold:
            anomalies.append(
                {
                    "type": "high_disk_usage",
                    "severity": "medium" if disk_percent < 97 else "high",
                    "message": "Disk storage usage is above the warning threshold.",
                    "observed_value": disk_percent,
                    "threshold": self.disk_usage_threshold,
                }
            )

        return anomalies
