from __future__ import annotations

import json
from pathlib import Path

import pytest

from todo_manager.storage import JsonStorage
from todo_manager.service import TaskService


@pytest.fixture
def tmp_project(tmp_path: Path):
    data_file = tmp_path / "data.json"
    import_file = tmp_path / "import.json"
    export_file = tmp_path / "export.json"
    storage = JsonStorage(data_file)
    service = TaskService(storage, import_file, export_file)
    return {
        "root": tmp_path,
        "data": data_file,
        "import": import_file,
        "export": export_file,
        "storage": storage,
        "service": service,
    }


@pytest.fixture
def sample_import_file(tmp_project):
    payload = {
        "tasks": [
            {
                "id": 50,
                "title": "تسک وارداتی",
                "description": "توضیح",
                "priority": "high",
                "status": "todo",
                "created_at": "2025-05-01",
                "tag": "import",
            }
        ]
    }
    tmp_project["import"].write_text(
        json.dumps(payload, ensure_ascii=False), encoding="utf-8"
    )
    return tmp_project
