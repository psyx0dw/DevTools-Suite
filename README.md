
# DevTools Suite

> Lightweight system monitoring, cache cleanup, and dev utilities with a beautiful terminal UI.

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**English** | [**Русский**](#русский)

---

## Overview

DevTools Suite is a minimal CLI + TUI (Terminal UI) toolkit for developers on Windows/Linux/macOS. Monitor your system in real-time, safely clean caches with dry-run preview, generate reports, and manage projects—all from a single command.

### Key Features

✅ **Monitor** — Real-time CPU, RAM, Disk, Network + top processes  
✅ **Cleanup** — Temp files, DNS cache, pip/npm cache (with `--dry-run` safety)  
✅ **Report** — System snapshot in JSON format  
✅ **Git Helper** — Quick git commands (e.g., `status`)  
✅ **Projects** — Simple project registry (add/list)  
✅ **TUI** — Gorgeous interactive terminal interface with hotkeys  

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip

### Quick Install

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/DevTools-Suite.git
cd DevTools-Suite

# Install in development mode
pip install -e .
```

### From PyPI (future)
```bash
pip install devtools-suite
```

---

## Usage

### CLI Examples

**Get help:**
```bash
devtools --help
```

**Monitor system (live)**
```bash
devtools monitor --interval 2 --top 8
```

**Preview cleanup (safe, nothing deleted)**
```bash
devtools cleanup --temp --dns --pip --npm --dry-run
```

**Run cleanup (actually delete)**
```bash
devtools cleanup --temp --dns --pip --npm --yes
```

**Generate system report**
```bash
devtools report --out reports/system_report.json
```

**Git helper**
```bash
devtools git status
```

**Project management**
```bash
devtools project list
devtools project add MyBot /path/to/mybot
```

### TUI / Interactive Interface

Launch the beautiful terminal UI:
```bash
devtools ui
```

**Buttons:**
- 📊 **Report** — Generate JSON report
- 🧹 **Cleanup dry-run** — Preview what will be cleaned
- ⚡ **Cleanup YES** — Execute cleanup
- 🔄 **Refresh** — Update metrics
- ❌ **Quit** — Exit

**Hotkeys:**
| Key | Action |
|-----|--------|
| `r` | Report |
| `d` | Cleanup dry-run |
| `c` | Cleanup YES |
| `f` | Refresh |
| `q` | Quit |

---

## Project Structure

```
DevTools-Suite/
├── devtools_suite/              # Main package
│   ├── __main__.py              # CLI entry point (argparse dispatcher)
│   ├── ui.py                    # TUI interface (Textual framework)
│   ├── monitor.py               # System monitoring logic
│   ├── cleanup.py               # Cache/temp cleanup functions
│   ├── report.py                # JSON report generation
│   ├── git_helper.py            # Git command wrappers
│   ├── project_manager.py       # Project registry
│   ├── config.py                # Logger configuration
│   └── utils.py                 # Helper functions
├── tests/                       # Unit tests (future)
├── scripts/                     # Utility scripts
├── reports/                     # Generated reports (local)
├── logs/                        # Application logs (local)
├── setup.py                     # Package metadata
├── requirements.txt             # Dependencies
└── README.md
```

---

## Architecture

### Console Scripts (Entry Point)

When you run `pip install -e .`, setuptools creates a `devtools` command that:
1. Invokes `devtools_suite.__main__:main()`
2. Dispatches to subcommands (monitor, cleanup, ui, etc.)
3. Each subcommand maps to its module (`monitor.py`, `ui.py`, etc.)

This is why `devtools ui` works like a real CLI tool.

### TUI Framework

The UI is built with **Textual** — a Python framework for building beautiful terminal applications. It provides:
- Reactive layout system (similar to HTML/CSS)
- Event-driven architecture
- DataTable widget for process list
- Real-time updates without blocking

---

## Safety & Best Practices

⚠️ **Always test with `--dry-run` first:**
```bash
devtools cleanup --temp --dns --dry-run
# Review output, then:
devtools cleanup --temp --dns --yes
```

✅ **Cleanup respects Windows system directories** — Permission errors on system folders are expected and handled gracefully.

✅ **All operations are logged** — Check logs for troubleshooting.

---

## Requirements

```
psutil>=5.9.0        # System monitoring
textual>=0.40.0      # Terminal UI
rich>=13.0.0         # Beautiful output
```

Install via:
```bash
pip install -r requirements.txt
```

---

## Roadmap

- [ ] Normalize CPU% (0–100 scale, filter `System Idle Process`)
- [ ] Human-readable memory/traffic (KB/MB/GB)
- [ ] Confirmation dialog for "Cleanup YES"
- [ ] Export UI logs to file
- [ ] Build `.exe` for Windows (PyInstaller)
- [ ] Scheduled cleanup (Windows Task Scheduler integration)
- [ ] Web dashboard (optional, future)

---

## Contributing

Pull requests welcome! Please:
1. Fork the repo
2. Create a feature branch (`git checkout -b feature/your-idea`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/your-idea`)
5. Open a Pull Request

---

## License

MIT License — see [LICENSE](LICENSE) file for details.

---

## Support

- 🐛 **Bug reports:** [GitHub Issues](https://github.com/psyx0dw/DevTools-Suite/issues)
- 💬 **Questions:** @tamiklung - telegram
