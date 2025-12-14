from __future__ import annotations

import argparse
import sys

from .config import get_logger
from .monitor import run as monitor_run
from .cleanup import run as cleanup_run
from .report import write_report
from .git_helper import status as git_status
from .project_manager import list_projects, add_project
from .ui import run_ui

logger = get_logger(__name__)


def _cmd_monitor(p: argparse.ArgumentParser) -> None:
    p.add_argument("--interval", type=int, default=2, help="Refresh interval in seconds")
    p.add_argument("--top", type=int, default=8, help="Top processes to show")


def _cmd_cleanup(p: argparse.ArgumentParser) -> None:
    p.add_argument("--temp", action="store_true", help="Clean temp directories")
    p.add_argument("--dns", action="store_true", help="Flush DNS cache")
    p.add_argument("--pip", action="store_true", help="Purge pip cache")
    p.add_argument("--npm", action="store_true", help="Clean npm cache")
    p.add_argument("--dry-run", action="store_true", help="Show what would be cleaned")
    p.add_argument("--yes", action="store_true", help="Skip confirmation")


def _cmd_report(p: argparse.ArgumentParser) -> None:
    p.add_argument("--out", type=str, default=None, help="Output JSON path (default: reports/report.json)")


def _cmd_git(p: argparse.ArgumentParser) -> None:
    p.add_argument("action", choices=["status"])


def _cmd_project(p: argparse.ArgumentParser) -> None:
    sub = p.add_subparsers(dest="action", required=True)

    sub.add_parser("list", help="List projects")

    ap = sub.add_parser("add", help="Add project")
    ap.add_argument("name")
    ap.add_argument("path")


def _cmd_ui(p: argparse.ArgumentParser) -> None:
    # Пока без аргументов, но оставлено место под будущее:
    # p.add_argument("--theme", choices=["dark", "light"], default="dark")
    return


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv

    parser = argparse.ArgumentParser(prog="devtools", description="DevTools Suite (CLI)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # monitor
    p_m = sub.add_parser("monitor", help="Real-time system monitor")
    _cmd_monitor(p_m)
    p_m.set_defaults(func=lambda a: monitor_run(interval=a.interval, top=a.top))

    # cleanup
    p_c = sub.add_parser("cleanup", help="Cleanup caches and temp files")
    _cmd_cleanup(p_c)

    def _run_cleanup(a):
        selected = []
        if a.temp:
            selected.append("temp")
        if a.dns:
            selected.append("dns")
        if a.pip:
            selected.append("pip")
        if a.npm:
            selected.append("npm")
        if not selected:
            selected = ["temp"]  # default

        if a.dry_run:
            return cleanup_run(selected, dry_run=True)

        if not a.yes:
            ans = input("Proceed with cleanup? (y/n): ").strip().lower()
            if ans not in ("y", "yes", "д", "да"):
                print("Canceled.")
                return []

        return cleanup_run(selected, dry_run=False)

    p_c.set_defaults(func=_run_cleanup)

    # ui
    p_ui = sub.add_parser("ui", help="Interactive terminal UI")
    _cmd_ui(p_ui)
    p_ui.set_defaults(func=lambda a: run_ui())

    # report
    p_r = sub.add_parser("report", help="Write system report (JSON)")
    _cmd_report(p_r)
    p_r.set_defaults(func=lambda a: write_report(out=a.out))

    # git
    p_g = sub.add_parser("git", help="Git helper")
    _cmd_git(p_g)
    p_g.set_defaults(func=lambda a: git_status())

    # project
    p_p = sub.add_parser("project", help="Projects registry")
    _cmd_project(p_p)

    def _run_project(a):
        if a.action == "list":
            return list_projects()
        if a.action == "add":
            return add_project(a.name, a.path)

    p_p.set_defaults(func=_run_project)

    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())