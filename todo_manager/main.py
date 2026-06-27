from __future__ import annotations

import sys
from pathlib import Path

from todo_manager.cli import ConsoleApp
from todo_manager.console_fa import setup_console
from todo_manager.service import TaskService
from todo_manager.storage import JsonStorage


def get_project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def main() -> int:
    setup_console()
    root = get_project_root()
    storage = JsonStorage(root / "data.json")
    service = TaskService(
        storage=storage,
        import_path=root / "import.json",
        export_path=root / "export.json",
    )
    app = ConsoleApp(service)
    try:
        app.run()
    except KeyboardInterrupt:
        from todo_manager.console_fa import fa

        print(fa("\nExit (خروج از برنامه)."))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
