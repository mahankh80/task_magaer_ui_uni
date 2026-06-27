from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from todo_manager.models import Task, TaskStore


class StorageError(Exception):
    """Raised when persistence operations fail."""


class JsonStorage:
    def __init__(self, data_path: Path) -> None:
        self.data_path = data_path

    def exists(self) -> bool:
        return self.data_path.is_file()

    def load(self) -> TaskStore:
        if not self.exists():
            return TaskStore()
        try:
            raw = self.data_path.read_text(encoding="utf-8")
            payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise StorageError("فایل data.json دارای فرمت JSON نامعتبر است.") from exc
        except OSError as exc:
            raise StorageError("خطا در خواندن فایل data.json.") from exc

        if not isinstance(payload, dict):
            raise StorageError("ساختار فایل data.json نامعتبر است.")

        if "tasks" in payload:
            return TaskStore.from_dict(payload)

        # Legacy: bare list of tasks
        if isinstance(payload, list):
            return TaskStore.from_dict({"tasks": payload})

        raise StorageError("ساختار فایل data.json نامعتبر است.")

    def save(self, store: TaskStore) -> None:
        try:
            self.data_path.parent.mkdir(parents=True, exist_ok=True)
            content = json.dumps(store.to_dict(), ensure_ascii=False, indent=2)
            self.data_path.write_text(content + "\n", encoding="utf-8")
        except OSError as exc:
            raise StorageError("خطا در ذخیره فایل data.json.") from exc

    def export_to(self, store: TaskStore, export_path: Path) -> None:
        try:
            export_path.parent.mkdir(parents=True, exist_ok=True)
            payload = {"tasks": [t.to_dict() for t in store.tasks]}
            content = json.dumps(payload, ensure_ascii=False, indent=2)
            export_path.write_text(content + "\n", encoding="utf-8")
        except OSError as exc:
            raise StorageError("خطا در ذخیره فایل خروجی.") from exc

    def import_from(self, import_path: Path) -> list[Task]:
        if not import_path.is_file():
            raise StorageError("فایل import.json یافت نشد.")
        try:
            raw = import_path.read_text(encoding="utf-8")
            payload: Any = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise StorageError("فایل import.json دارای فرمت JSON نامعتبر است.") from exc
        except OSError as exc:
            raise StorageError("خطا در خواندن فایل import.json.") from exc

        items: list[Any]
        if isinstance(payload, dict) and "tasks" in payload:
            items = payload["tasks"]
        elif isinstance(payload, list):
            items = payload
        else:
            raise StorageError("ساختار فایل import.json نامعتبر است.")

        if not isinstance(items, list):
            raise StorageError("ساختار فایل import.json نامعتبر است.")

        tasks: list[Task] = []
        for index, item in enumerate(items):
            if not isinstance(item, dict):
                raise StorageError(f"تسک شماره {index + 1} در import.json نامعتبر است.")
            try:
                tasks.append(Task.from_dict(item))
            except (KeyError, TypeError, ValueError) as exc:
                raise StorageError(
                    f"تسک شماره {index + 1} در import.json دارای فیلدهای ناقص است."
                ) from exc
        return tasks
