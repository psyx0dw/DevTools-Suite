from __future__ import annotations
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"
BACKUPS_DIR = BASE_DIR / "backups"

LOGS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
BACKUPS_DIR.mkdir(exist_ok=True)

def get_log_level() -> int:
    level = os.getenv("LOG_LEVEL", "INFO").upper()
    return getattr(logging, level, logging.INFO)

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(get_log_level())

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        "%Y-%m-%d %H:%M:%S",
    )

    # file
    fh = logging.FileHandler(LOGS_DIR / "devtools.log", encoding="utf-8")
    fh.setLevel(get_log_level())
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    # console
    ch = logging.StreamHandler()
    ch.setLevel(get_log_level())
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    return logger
