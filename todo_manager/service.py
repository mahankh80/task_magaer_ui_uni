from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from todo_manager.models import Task, TaskStore, today_iso
from todo_manager.storage import JsonStorage, StorageError
from todo_manager.validators import (
    validate_due_date,
    validate_priority,
    validate_status,
    validate_tag,
    validate_title,
)


class TaskService:
    def __init__(self, storage: JsonStorage, import_path: Path, export_path: Path) -> None:
        self.storage = storage
        self.import_path = import_path
        self.export_path = export_path
        self._store: TaskStore | None = None

    @property
    def store(self) -> TaskStore:
        if self._store is None:
            self._store = self.storage.load()
        return self._store

    def reload(self) -> TaskStore:
        self._store = self.storage.load()
        return self._store

    def persist(self) -> None:
        self.storage.save(self.store)

    def has_tasks(self) -> bool:
        return len(self.store.tasks) > 0

    def add_task(
        self,
        title: str,
        description: str,
        priority: str,
        due_date: str | None = None,
        tag: str | None = None,
    ) -> Task:
        task = Task(
            id=self.store.allocate_id(),
            title=validate_title(title),
            description=description.strip(),
            priority=validate_priority(priority),
            status="todo",
            created_at=today_iso(),
            due_date=validate_due_date(due_date),
            tag=validate_tag(tag),
        )
        self.store.tasks.append(task)
        self.persist()
        return task

    def list_tasks(
        self,
        status: str | None = None,
        priority: str | None = None,
        tag: str | None = None,
    ) -> list[Task]:
        result = self.store.tasks
        if status is not None:
            result = [t for t in result if t.status == status]
        if priority is not None:
            result = [t for t in result if t.priority == priority]
        if tag is not None:
            tag_lower = tag.lower()
            result = [
                t
                for t in result
                if t.tag and t.tag.lower() == tag_lower
            ]
        return result

    def get_task(self, task_id: int) -> Task | None:
        return self.store.find_by_id(task_id)

    def edit_task(
        self,
        task_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        priority: str | None = None,
        status: str | None = None,
        due_date: str | None = None,
        tag: str | None = None,
        clear_due_date: bool = False,
        clear_tag: bool = False,
    ) -> Task:
        task = self.store.find_by_id(task_id)
        if task is None:
            raise LookupError("تسکی با این شناسه یافت نشد.")

        updates: dict[str, object] = {}
        if title is not None:
            updates["title"] = validate_title(title)
        if description is not None:
            updates["description"] = description.strip()
        if priority is not None:
            updates["priority"] = validate_priority(priority)
        if status is not None:
            updates["status"] = validate_status(status)
        if clear_due_date:
            updates["due_date"] = None
        elif due_date is not None:
            updates["due_date"] = validate_due_date(due_date)
        if clear_tag:
            updates["tag"] = None
        elif tag is not None:
            updates["tag"] = validate_tag(tag)

        updated = replace(task, **updates)
        index = self.store.tasks.index(task)
        self.store.tasks[index] = updated
        self.persist()
        return updated

    def delete_task(self, task_id: int) -> Task:
        task = self.store.find_by_id(task_id)
        if task is None:
            raise LookupError("تسکی با این شناسه یافت نشد.")
        self.store.tasks.remove(task)
        self.persist()
        return task

    def import_tasks(self) -> int:
        imported = self.storage.import_from(self.import_path)
        count = 0
        for source in imported:
            new_task = Task(
                id=self.store.allocate_id(),
                title=validate_title(source.title),
                description=source.description,
                priority=validate_priority(source.priority),
                status=validate_status(source.status),
                created_at=source.created_at or today_iso(),
                due_date=validate_due_date(source.due_date),
                tag=validate_tag(source.tag),
            )
            self.store.tasks.append(new_task)
            count += 1
        if count:
            self.persist()
        return count

    def export_tasks(self) -> int:
        if not self.has_tasks():
            raise StorageError("هیچ تسکی برای خروجی گرفتن وجود ندارد.")
        self.storage.export_to(self.store, self.export_path)
        return len(self.store.tasks)
