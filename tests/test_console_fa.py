from todo_manager.console_fa import fa


def test_fa_persian_text():
    result = fa("سلام")
    assert isinstance(result, str)
    assert len(result) >= 2


def test_fa_ascii_unchanged():
    assert fa("hello 123") == "hello 123"


def test_fa_disabled():
    text = "مدیریت کارها"
    assert fa(text, enabled=False) == text
