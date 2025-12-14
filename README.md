# DevTools Suite

Набор инструментов для мониторинга системы, очистки кешей и автоматизации DevOps-задач с красивым TUI-интерфейсом.

## Возможности

- **Monitor**: реал-тайм мониторинг CPU/RAM/Disk/Net + топ процессов
- **Cleanup**: очистка temp, DNS cache, pip/npm cache (с dry-run)
- **Report**: генерация JSON-отчётов о системе
- **Git Helper**: статус репозиториев
- **Projects**: реестр проектов
- **TUI**: интерактивный терминальный интерфейс

## Установка

git clone https://github.com/YOUR_USERNAME/DevTools-Suite.git
cd DevTools-Suite
pip install -e .


## Использование

### CLI
Мониторинг
devtools monitor --interval 2 --top 8

Cleanup (preview)
devtools cleanup --temp --dns --pip --dry-run

Cleanup (real)
devtools cleanup --temp --dns --pip --yes

Отчёт
devtools report --out reports/report.json

Git статус
devtools git status

Проекты
devtools project list
devtools project add MyBot D:\projects\mybot


### TUI (интерфейс)
devtools ui

text

Горячие клавиши:
- `r` — Report
- `d` — Cleanup dry-run
- `c` — Cleanup YES
- `f` — Refresh
- `q` — Quit

## Требования

- Python 3.8+
- psutil
- textual
- rich

## Структура проекта

DevTools-Suite/
├── devtools_suite/ # Основной пакет
│ ├── init.py
│ ├── main.py # CLI entry point
│ ├── ui.py # TUI interface
│ ├── monitor.py # System monitoring
│ ├── cleanup.py # Cache cleanup
│ ├── report.py # JSON reports
│ ├── git_helper.py # Git utilities
│ ├── project_manager.py
│ ├── config.py
│ └── utils.py
├── tests/ # Тесты
├── scripts/ # Вспомогательные скрипты
├── setup.py
├── requirements.txt
├── README.md
└── .gitignore

text

## Лицензия

MIT

## Контакты

@tamiklung - телеграмм