import json

import pytest

from todo_manager.storage import StorageError
from todo_manager.validators import ValidationError


def test_add_task_persists(tmp_project):
    service = tmp_project["service"]
    task = service.add_task("خرید نان", "از نانوایی", "high", "2025-06-01", "خرید")
    assert task.id == 1
    assert task.status == "todo"
    assert tmp_project["data"].exists()

    service.reload()
    assert len(service.store.tasks) == 1


def test_add_task_validation(tmp_project):
    with pytest.raises(ValidationError):
        tmp_project["service"].add_task("ab", "", "low")


def test_list_with_filters(tmp_project):
    service = tmp_project["service"]
    service.add_task("کار اول", "", "high", tag="کار")
    service.add_task("کار دوم", "", "low", tag="شخصی")
    service.edit_task(2, status="done")

    assert len(service.list_tasks()) == 2
    assert len(service.list_tasks(status="done")) == 1
    assert len(service.list_tasks(priority="high")) == 1
    assert len(service.list_tasks(tag="کار")) == 1


def test_edit_task_not_found(tmp_project):
    with pytest.raises(LookupError):
        tmp_project["service"].edit_task(99, title="جدید")


def test_edit_keeps_unchanged_fields(tmp_project):
    service = tmp_project["service"]
    service.add_task("عنوان اول", "توضیح", "medium")
    updated = service.edit_task(1, title="عنوان دوم")
    assert updated.title == "عنوان دوم"
    assert updated.description == "توضیح"
    assert updated.priority == "medium"


def test_delete_task(tmp_project):
    service = tmp_project["service"]
    service.add_task("حذف شونده", "", "low")
    deleted = service.delete_task(1)
    assert deleted.title == "حذف شونده"
    assert service.has_tasks() is False


def test_import_reassigns_ids(sample_import_file):
    service = sample_import_file["service"]
    service.add_task("موجود", "", "low")
    count = service.import_tasks()
    assert count == 1
    imported = [t for t in service.store.tasks if t.title == "تسک وارداتی"]
    assert len(imported) == 1
    assert imported[0].id == 2


def test_export_empty_raises(tmp_project):
    with pytest.raises(StorageError):
        tmp_project["service"].export_tasks()


def test_export_success(tmp_project):
    service = tmp_project["service"]
    service.add_task("خروجی", "", "low")
    count = service.export_tasks()
    assert count == 1
    data = json.loads(tmp_project["export"].read_text(encoding="utf-8"))
    assert data["tasks"][0]["title"] == "خروجی"
