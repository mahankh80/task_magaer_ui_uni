from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date
from typing import Any

VALID_PRIORITIES = frozenset({"low", "medium", "high"})
VALID_STATUSES = frozenset({"todo", "done"})


@dataclass
class Task:
    id: int
    title: str
    description: str
    priority: str
    status: str
    created_at: str
    due_date: str | None = None
    tag: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if data["due_date"] is None:
            data.pop("due_date", None)
        if data["tag"] is None:
            data.pop("tag", None)
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Task:
        return cls(
            id=int(data["id"]),
            title=str(data["title"]),
            description=str(data.get("description", "")),
            priority=str(data["priority"]),
            status=str(data.get("status", "todo")),
            created_at=str(data["created_at"]),
            due_date=data.get("due_date") or None,
            tag=data.get("tag") or None,
        )


@dataclass
class TaskStore:
    tasks: list[Task] = field(default_factory=list)
    _next_id: int = 1

    def to_dict(self) -> dict[str, Any]:
        return {
            "tasks": [t.to_dict() for t in self.tasks],
            "next_id": self._next_id,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskStore:
        tasks = [Task.from_dict(item) for item in data.get("tasks", [])]
        next_id = int(data.get("next_id", 1))
        if tasks:
            next_id = max(next_id, max(t.id for t in tasks) + 1)
        return cls(tasks=tasks, _next_id=next_id)

    def allocate_id(self) -> int:
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def find_by_id(self, task_id: int) -> Task | None:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None


def today_iso() -> str:
    return date.today().isoformat()
