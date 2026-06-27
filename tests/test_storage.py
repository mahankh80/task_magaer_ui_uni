import json

import pytest

from todo_manager.models import Task, TaskStore
from todo_manager.storage import JsonStorage, StorageError


def test_load_empty_when_missing(tmp_path):
    storage = JsonStorage(tmp_path / "data.json")
    store = storage.load()
    assert store.tasks == []
    assert store._next_id == 1


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "data.json"
    storage = JsonStorage(path)
    store = TaskStore()
    store.tasks.append(
        Task(
            id=1,
            title="تست",
            description="",
            priority="low",
            status="todo",
            created_at="2025-05-23",
        )
    )
    store._next_id = 2
    storage.save(store)
    loaded = storage.load()
    assert len(loaded.tasks) == 1
    assert loaded.tasks[0].title == "تست"
    assert loaded._next_id == 2


def test_load_invalid_json(tmp_path):
    path = tmp_path / "data.json"
    path.write_text("{invalid", encoding="utf-8")
    with pytest.raises(StorageError):
        JsonStorage(path).load()


def test_import_missing_file(tmp_path):
    storage = JsonStorage(tmp_path / "data.json")
    with pytest.raises(StorageError, match="یافت نشد"):
        storage.import_from(tmp_path / "import.json")


def test_import_list_format(tmp_path):
    import_path = tmp_path / "import.json"
    import_path.write_text(
        json.dumps(
            [
                {
                    "id": 9,
                    "title": "آیتم",
                    "priority": "medium",
                    "status": "todo",
                    "created_at": "2025-01-01",
                }
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    tasks = JsonStorage(tmp_path / "data.json").import_from(import_path)
    assert len(tasks) == 1
    assert tasks[0].title == "آیتم"


def test_export_writes_file(tmp_path):
    storage = JsonStorage(tmp_path / "data.json")
    store = TaskStore()
    store.tasks.append(
        Task(1, "x", "", "low", "todo", "2025-05-23")
    )
    export_path = tmp_path / "export.json"
    storage.export_to(store, export_path)
    data = json.loads(export_path.read_text(encoding="utf-8"))
    assert len(data["tasks"]) == 1
