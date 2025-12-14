from __future__ import annotations
import subprocess
from .utils import header
from .config import get_logger

logger = get_logger(__name__)

def status() -> int:
    header("git status")
    r = subprocess.run(["git", "status"], text=True, capture_output=True)
    print(r.stdout or r.stderr)
    return r.returncode
