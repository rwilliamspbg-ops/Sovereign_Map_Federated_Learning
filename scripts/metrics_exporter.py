#!/usr/bin/env python3
"""Aggregate stack health metrics for the Sovereign Map Prometheus job.

Exposes a small /metrics endpoint on 9108. It polls the backend's /health and
/metrics endpoints and republishes the FL round/active-node gauges under
stack_* names so the metrics-exporter scrape target is always meaningful.
"""

from __future__ import annotations

import os
import threading
import time
import urllib.request
from prometheus_client import Gauge, start_http_server

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000").rstrip("/")
METRICS_PORT = int(os.getenv("METRICS_PORT", "9108"))
BUILD_VERSION = os.getenv("STACK_BUILD_VERSION", "full")

BACKEND_UP = Gauge("stack_backend_up", "1 when backend /health returns 200")
FL_ROUND = Gauge("stack_fl_round", "Backend current FL round")
ACTIVE_NODES = Gauge("stack_active_nodes", "Backend currently active nodes")
BUILD_INFO = Gauge("stack_build_info", "Stack build information", ["version"])


def _read_gauge(text: str, name: str) -> float:
    prefix = f"{name} "
    for line in text.splitlines():
        if line.startswith(prefix) and not line.startswith("#"):
            try:
                return float(line.split()[1])
            except (IndexError, ValueError):
                continue
    return 0.0


def refresh() -> None:
    try:
        with urllib.request.urlopen(f"{BACKEND_URL}/health", timeout=3) as resp:
            BACKEND_UP.set(1 if resp.status == 200 else 0)
    except Exception:
        BACKEND_UP.set(0)
        return

    try:
        with urllib.request.urlopen(f"{BACKEND_URL}/metrics", timeout=3) as resp:
            text = resp.read().decode("utf-8", errors="ignore")
        FL_ROUND.set(_read_gauge(text, "sovereignmap_fl_round"))
        ACTIVE_NODES.set(_read_gauge(text, "sovereignmap_active_nodes"))
    except Exception:
        # Backend /metrics is optional; /health is the liveness signal.
        pass


def refresh_loop() -> None:
    while True:
        refresh()
        time.sleep(15)


def main() -> None:
    BUILD_INFO.labels(version=BUILD_VERSION).set(1)
    start_http_server(METRICS_PORT)
    threading.Thread(target=refresh_loop, daemon=True).start()
    print(f"metrics exporter listening on :{METRICS_PORT}", flush=True)
    while True:
        time.sleep(15)


if __name__ == "__main__":
    main()
