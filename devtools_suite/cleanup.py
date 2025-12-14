from __future__ import annotations
import os
import subprocess
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple

from .config import get_logger
from .utils import header, ok, warn, err, human_bytes

logger = get_logger(__name__)

@dataclass
class CleanupResult:
    name: str
    freed_bytes: int
    details: str

def _dir_size(p: Path) -> int:
    total = 0
    try:
        for f in p.rglob("*"):
            if f.is_file():
                try:
                    total += f.stat().st_size
                except Exception:
                    pass
    except Exception:
        pass
    return total

def _clean_dir_contents(p: Path, dry_run: bool) -> int:
    if not p.exists():
        return 0

    before = _dir_size(p)
    if dry_run:
        return before

    try:
        for item in p.iterdir():
            try:
                if item.is_file():
                    item.unlink(missing_ok=True)
                else:
                    shutil.rmtree(item, ignore_errors=True)
            except PermissionError:
                logger.warning(f"No permission to delete: {item}")
            except Exception as e:
                logger.warning(f"Failed to delete {item}: {e}")
    except PermissionError:
        logger.warning(f"No permission to list directory: {p}")
        return 0
    except Exception as e:
        logger.warning(f"Failed to scan directory {p}: {e}")
        return 0

    after = _dir_size(p)
    return max(0, before - after)

def cleanup_temp(dry_run: bool) -> CleanupResult:
    header("Cleanup: temp")
    paths = []
    if os.name == "nt":
        for k in ("TEMP", "TMP"):
            v = os.getenv(k)
            if v:
                paths.append(Path(v))
        paths.append(Path("C:/Windows/Temp"))
    else:
        paths.append(Path("/tmp"))

    freed = 0
    for p in paths:
        freed += _clean_dir_contents(p, dry_run=dry_run)
    msg = f"freed ~{human_bytes(freed)} (dry-run={dry_run})"
    ok(msg) if freed else warn("nothing to clean or no access")
    logger.info(msg)
    return CleanupResult("temp", freed, msg)

def flush_dns(dry_run: bool) -> CleanupResult:
    header("Cleanup: DNS cache")
    if dry_run:
        msg = "dry-run: would flush dns"
        ok(msg)
        return CleanupResult("dns", 0, msg)

    try:
        if os.name == "nt":
            subprocess.run(["ipconfig", "/flushdns"], capture_output=True, text=True, check=False)
        msg = "dns flushed"
        ok(msg)
        return CleanupResult("dns", 0, msg)
    except Exception as e:
        msg = f"dns flush failed: {e}"
        err(msg)
        return CleanupResult("dns", 0, msg)

def pip_cache_purge(dry_run: bool) -> CleanupResult:
    header("Cleanup: pip cache")
    if dry_run:
        msg = "dry-run: would run 'pip cache purge'"
        ok(msg)
        return CleanupResult("pip", 0, msg)
    try:
        r = subprocess.run([os.sys.executable, "-m", "pip", "cache", "purge"], capture_output=True, text=True, check=False)
        msg = "pip cache purged" if r.returncode == 0 else f"pip cache purge returned {r.returncode}"
        ok(msg) if r.returncode == 0 else warn(msg)
        return CleanupResult("pip", 0, msg)
    except Exception as e:
        msg = f"pip cache purge failed: {e}"
        err(msg)
        return CleanupResult("pip", 0, msg)

def npm_cache_clean(dry_run: bool) -> CleanupResult:
    header("Cleanup: npm cache")
    if dry_run:
        msg = "dry-run: would run 'npm cache clean --force'"
        ok(msg)
        return CleanupResult("npm", 0, msg)
    try:
        r = subprocess.run(["npm", "cache", "clean", "--force"], capture_output=True, text=True, check=False)
        msg = "npm cache cleaned" if r.returncode == 0 else "npm not available or failed"
        ok(msg) if r.returncode == 0 else warn(msg)
        return CleanupResult("npm", 0, msg)
    except Exception as e:
        msg = f"npm cache clean failed: {e}"
        warn(msg)
        return CleanupResult("npm", 0, msg)

def run(selected: List[str], dry_run: bool) -> List[CleanupResult]:
    results: List[CleanupResult] = []
    if "temp" in selected:
        results.append(cleanup_temp(dry_run))
    if "dns" in selected:
        results.append(flush_dns(dry_run))
    if "pip" in selected:
        results.append(pip_cache_purge(dry_run))
    if "npm" in selected:
        results.append(npm_cache_clean(dry_run))
    return results
