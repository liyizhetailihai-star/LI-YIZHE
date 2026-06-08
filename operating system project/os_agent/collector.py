from __future__ import annotations

from datetime import datetime, timezone

import psutil


_LAST_DISK_IO = None
_LAST_DISK_TS = None


def _top_processes(limit: int = 5) -> list[dict]:
    processes = []
    for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent", "status"]):
        try:
            info = proc.info
            processes.append(
                {
                    "pid": info.get("pid"),
                    "name": info.get("name") or "unknown",
                    "cpu_percent": round(float(info.get("cpu_percent") or 0.0), 2),
                    "memory_percent": round(float(info.get("memory_percent") or 0.0), 2),
                    "status": info.get("status") or "unknown",
                }
            )
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    processes.sort(key=lambda item: (item["cpu_percent"], item["memory_percent"]), reverse=True)
    return processes[:limit]


def _disk_rates(now_ts: float) -> dict:
    global _LAST_DISK_IO, _LAST_DISK_TS

    current = psutil.disk_io_counters()
    if _LAST_DISK_IO is None or _LAST_DISK_TS is None:
        _LAST_DISK_IO = current
        _LAST_DISK_TS = now_ts
        return {"read_mb_s": 0.0, "write_mb_s": 0.0}

    elapsed = max(now_ts - _LAST_DISK_TS, 0.001)
    read_mb_s = (current.read_bytes - _LAST_DISK_IO.read_bytes) / elapsed / (1024 * 1024)
    write_mb_s = (current.write_bytes - _LAST_DISK_IO.write_bytes) / elapsed / (1024 * 1024)

    _LAST_DISK_IO = current
    _LAST_DISK_TS = now_ts

    return {
        "read_mb_s": round(max(read_mb_s, 0.0), 2),
        "write_mb_s": round(max(write_mb_s, 0.0), 2),
    }


def collect_metrics() -> dict:
    now = datetime.now(timezone.utc)
    now_ts = now.timestamp()
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    disk_rates = _disk_rates(now_ts)

    return {
        "timestamp": now.isoformat(),
        "cpu_percent": round(psutil.cpu_percent(interval=1), 2),
        "memory_percent": round(memory.percent, 2),
        "memory_used_gb": round(memory.used / (1024**3), 2),
        "memory_total_gb": round(memory.total / (1024**3), 2),
        "disk_percent": round(disk.percent, 2),
        "disk_read_mb_s": disk_rates["read_mb_s"],
        "disk_write_mb_s": disk_rates["write_mb_s"],
        "top_processes": _top_processes(),
    }
