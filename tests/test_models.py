from todo_manager.models import Task, TaskStore


def test_task_roundtrip_dict():
    task = Task(
        id=1,
        title="t",
        description="d",
        priority="low",
        status="todo",
        created_at="2025-05-23",
        due_date="2025-06-01",
        tag="x",
    )
    restored = Task.from_dict(task.to_dict())
    assert restored.id == task.id
    assert restored.tag == "x"


def test_store_allocate_id():
    store = TaskStore()
    assert store.allocate_id() == 1
    assert store.allocate_id() == 2
