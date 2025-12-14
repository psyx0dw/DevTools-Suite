from __future__ import annotations
import json
from pathlib import Path
from .config import BASE_DIR
from .utils import header, ok

PROJECTS_FILE = BASE_DIR / "projects.json"

def list_projects() -> None:
    header("projects")
    if not PROJECTS_FILE.exists():
        print("no projects yet")
        return
    data = json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
    for name, meta in data.items():
        print(f"- {name}: {meta}")

def add_project(name: str, path: str) -> None:
    data = {}
    if PROJECTS_FILE.exists():
        data = json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
    data[name] = {"path": path}
    PROJECTS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    ok(f"saved project {name}")
