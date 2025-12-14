from __future__ import annotations
from dataclasses import asdict
from pathlib import Path
from typing import Dict, Any
from .monitor import take_snapshot
from .utils import dump_json, ok
from .config import REPORTS_DIR

def generate_report() -> Dict[str, Any]:
    snap = take_snapshot()
    return {"snapshot": asdict(snap)}

def write_report(out: str | None = None) -> Path:
    p = Path(out) if out else (REPORTS_DIR / "report.json")
    dump_json(p, generate_report())
    ok(f"report written to {p}")
    return p
