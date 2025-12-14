from __future__ import annotations

from datetime import datetime

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Button, DataTable

from .monitor import take_snapshot, top_processes
from .report import write_report
from .cleanup import run as cleanup_run


HELP_TEXT = """\
DevTools Suite UI

Кнопки:
- Report         → сохранить JSON отчёт (reports/)
- Dry-run        → показать, что будет очищено (ничего не удаляет)
- Cleanup YES    → реальная очистка (может требовать админ-права)
- Refresh        → обновить метрики/процессы
- Quit           → выход

Горячие клавиши:
  r  Report
  d  Dry-run
  c  Cleanup YES
  f  Refresh
  q  Quit

Совет:
Сначала запускай dry-run. Ошибки доступа к системным папкам Windows — это нормально.
"""


class DevToolsUI(App):
    CSS = """
    Screen { layout: vertical; }
    #toprow { height: 3; padding: 0 1; }
    #buttons { height: 3; padding: 0 1; }
    #content { height: 1fr; padding: 0 1; }
    #left { width: 44; border: round $accent; padding: 1; }
    #right { width: 1fr; border: round $accent; padding: 1; }
    #logbox { height: 10; border: round $accent; padding: 1; }
    Button { margin-right: 1; }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "do_report", "Report"),
        ("d", "do_dry", "Dry-run"),
        ("c", "do_clean", "Cleanup"),
        ("f", "do_refresh", "Refresh"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)

        self.stats = Static("Loading...", id="toprow")
        yield self.stats

        with Horizontal(id="buttons"):
            yield Button("Report (r)", id="report")
            yield Button("Cleanup dry-run (d)", id="clean_dry")
            yield Button("Cleanup YES (c)", id="clean_yes")
            yield Button("Refresh (f)", id="refresh")
            yield Button("Quit (q)", id="quit")

        with Horizontal(id="content"):
            with Vertical(id="left"):
                yield Static(HELP_TEXT, id="help")

            with Vertical(id="right"):
                self.table = DataTable(id="procs")
                self.table.add_columns("Name", "PID", "CPU %", "RAM")
                yield self.table

        self.logbox = Static("", id="logbox")
        yield self.logbox

        yield Footer()

    def on_mount(self) -> None:
        self._log_lines: list[str] = []   # <-- важно: буфер лога
        self._log("UI started.")
        self.set_interval(1.0, self.refresh_view)
        self.refresh_view()

    # ---- actions ----
    def action_do_refresh(self) -> None:
        self.refresh_view()

    def action_do_report(self) -> None:
        self._log("Report: generating...")
        try:
            p = write_report()
            self._log(f"Report saved: {p}")
        except Exception as e:
            self._log(f"ERROR: Report failed: {e}")

    def action_do_dry(self) -> None:
        self._log("Cleanup dry-run: starting...")
        try:
            res = cleanup_run(["temp", "dns", "pip", "npm"], dry_run=True)
            self._log(f"Dry-run done: steps={len(res)}")
        except Exception as e:
            self._log(f"ERROR: Dry-run failed: {e}")

    def action_do_clean(self) -> None:
        self._log("Cleanup YES: starting...")
        try:
            res = cleanup_run(["temp", "dns", "pip", "npm"], dry_run=False)
            self._log(f"Cleanup done: steps={len(res)}")
        except Exception as e:
            self._log(f"ERROR: Cleanup failed: {e}")

    # ---- buttons ----
    def on_button_pressed(self, event: Button.Pressed) -> None:
        bid = event.button.id
        if bid == "report":
            self.action_do_report()
        elif bid == "clean_dry":
            self.action_do_dry()
        elif bid == "clean_yes":
            self.action_do_clean()
        elif bid == "refresh":
            self.action_do_refresh()
        elif bid == "quit":
            self.action_quit()

    # ---- view updates ----
    def refresh_view(self) -> None:
        try:
            snap = take_snapshot()
            self.stats.update(
                f"CPU {snap.cpu_percent:5.1f}% | RAM {snap.ram_percent:5.1f}% | "
                f"Disk {snap.disk_percent:5.1f}% | Net ↑{snap.net_sent} ↓{snap.net_recv}"
            )
        except Exception as e:
            self.stats.update(f"Snapshot error: {e}")
            self._log(f"ERROR: snapshot failed: {e}")
            return

        try:
            self.table.clear()
            for p in top_processes(10):
                name = p.get("name", "")
                pid = p.get("pid", 0)
                cpu = p.get("cpu_percent", 0)

                mem = 0
                if "mem_rss" in p:
                    mem = p.get("mem_rss", 0) or 0
                else:
                    mi = p.get("memory_info")
                    mem = getattr(mi, "rss", 0) if mi else 0

                self.table.add_row(str(name), str(pid), f"{float(cpu):.1f}", str(mem))
        except Exception as e:
            self._log(f"ERROR: process table update failed: {e}")

    # ---- log ----
    def _log(self, message: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")
        self._log_lines.append(f"[{ts}] {message}")

        # ограничим историю
        if len(self._log_lines) > 80:
            self._log_lines = self._log_lines[-80:]

        self.logbox.update("\n".join(self._log_lines))


def run_ui() -> None:
    DevToolsUI().run()
