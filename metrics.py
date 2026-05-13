from collections import defaultdict
from datetime import datetime
import time

class Metrics:
    def __init__(self):
        self.requests_total: dict[str,int] = defaultdict(int)
        self.errors_total:   dict[str,int] = defaultdict(int)
        self.latencies:      list[float]   = []
        self.started_at = datetime.utcnow()

    def record(self, route: str, status: int, latency_ms: float):
        self.requests_total[route] += 1
        if status >= 400: self.errors_total[route] += 1
        self.latencies.append(latency_ms)

    def summary(self) -> dict:
        lats = self.latencies or [0]
        return {
            "uptime_seconds": (datetime.utcnow()-self.started_at).total_seconds(),
            "requests_total": dict(self.requests_total),
            "errors_total":   dict(self.errors_total),
            "latency_p50_ms": sorted(lats)[len(lats)//2],
            "latency_p95_ms": sorted(lats)[int(len(lats)*0.95)],
            "latency_max_ms": max(lats),
        }

metrics = Metrics()
