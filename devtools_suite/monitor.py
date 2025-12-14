from __future__ import annotations
import os
import time
from dataclasses import dataclass, asdict
from typing import Optional
import psutil

from .config import get_logger
from .utils import clear_screen, human_bytes

logger = get_logger(__name__)

@dataclass
class Snapshot:
    ts: float
    cpu_percent: float
    ram_percent: float
    ram_used: int
    ram_total: int
    disk_percent: float
    disk_used: int
    disk_total: int
    net_sent: int
    net_recv: int

def take_snapshot() -> Snapshot:
    cpu = psutil.cpu_percent(interval=0.6)
    mem = psutil.virtual_memory()
    root = "C:\\"
    if os.name != "nt":
        root = "/"
    disk = psutil.disk_usage(root)
    net = psutil.net_io_counters()

    return Snapshot(
        ts=time.time(),
        cpu_percent=cpu,
        ram_percent=mem.percent,
        ram_used=mem.used,
        ram_total=mem.total,
        disk_percent=disk.percent,
        disk_used=disk.used,
        disk_total=disk.total,
        net_sent=net.bytes_sent,
        net_recv=net.bytes_recv,
    )

def top_processes(limit: int = 8):
    items = []
    for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_info"]):
        try:
            items.append(p.info)
        except Exception:
            pass
    items.sort(key=lambda x: (x.get("cpu_percent") or 0), reverse=True)
    return items[:limit]

def render(snapshot: Snapshot, top: int = 8) -> None:
    clear_screen()
    print("DevTools Suite | monitor")
    print("-" * 70)
    print(f"CPU:  {snapshot.cpu_percent:5.1f}%")
    print(f"RAM:  {snapshot.ram_percent:5.1f}%  ({human_bytes(snapshot.ram_used)} / {human_bytes(snapshot.ram_total)})")
    print(f"Disk: {snapshot.disk_percent:5.1f}%  ({human_bytes(snapshot.disk_used)} / {human_bytes(snapshot.disk_total)})")
    print(f"Net:  ↑ {human_bytes(snapshot.net_sent)}  ↓ {human_bytes(snapshot.net_recv)}")
    print("-" * 70)
    print("Top processes by CPU:")
    for p in top_processes(top):
        mem = p.get("memory_info").rss if p.get("memory_info") else 0
        print(f"  {p.get('name','')[:30]:30} pid={p.get('pid',0):>6} cpu={p.get('cpu_percent',0):>5.1f}% ram={human_bytes(mem):>10}")

def run(interval: int = 2, top: int = 8) -> None:
    logger.info("monitor started")
    try:
        while True:
            snap = take_snapshot()
            render(snap, top=top)
            time.sleep(interval)
    except KeyboardInterrupt:
        logger.info("monitor stopped by user")
