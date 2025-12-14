from __future__ import annotations
import os
import json
import shutil
from pathlib import Path
from typing import Any, Iterable
from colorama import Fore, Style, init

init(autoreset=True)

def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def human_bytes(n: float) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    v = float(n)
    for u in units:
        if v < 1024:
            return f"{v:.1f} {u}"
        v /= 1024
    return f"{v:.1f} PB"

def dump_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def safe_rmtree(p: Path) -> None:
    if p.exists():
        shutil.rmtree(p, ignore_errors=True)

def safe_unlink(p: Path) -> None:
    try:
        p.unlink(missing_ok=True)
    except Exception:
        pass

def ok(msg: str) -> None:
    print(f"{Fore.GREEN}✓ {msg}{Style.RESET_ALL}")

def warn(msg: str) -> None:
    print(f"{Fore.YELLOW}! {msg}{Style.RESET_ALL}")

def err(msg: str) -> None:
    print(f"{Fore.RED}✗ {msg}{Style.RESET_ALL}")

def header(msg: str) -> None:
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{msg}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
