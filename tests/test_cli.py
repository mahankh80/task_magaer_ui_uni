from todo_manager.cli import ConsoleApp
from todo_manager.service import TaskService
from todo_manager.storage import JsonStorage


def make_app(tmp_path, inputs: list[str]) -> ConsoleApp:
    storage = JsonStorage(tmp_path / "data.json")
    service = TaskService(
        storage,
        tmp_path / "import.json",
        tmp_path / "export.json",
    )
    lines = iter(inputs)

    def fake_input(prompt: str = "") -> str:
        try:
            return next(lines)
        except StopIteration:
            return ""

    outputs: list[str] = []

    def fake_print(*args, **kwargs):
        outputs.append(" ".join(str(a) for a in args))

    app = ConsoleApp(service, input_fn=fake_input, print_fn=fake_print, rtl=False)
    app._outputs = outputs  # type: ignore[attr-defined]
    return app


def test_menu_exit(tmp_path):
    app = make_app(tmp_path, ["7"])
    app.run()
    assert any("خروج" in line for line in app._outputs)


def test_add_task_flow(tmp_path):
    app = make_app(
        tmp_path,
        ["1", "خرید میوه", "توضیح", "high", "2025-07-01", "خرید", "7"],
    )
    app.run()
    storage = JsonStorage(tmp_path / "data.json")
    assert len(storage.load().tasks) == 1


def test_list_empty(tmp_path):
    app = make_app(tmp_path, ["2", "7"])
    app.run()
    assert any("هیچ تسکی" in line for line in app._outputs)
