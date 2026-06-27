import pytest

from todo_manager.validators import (
    ValidationError,
    validate_due_date,
    validate_optional_filter_priority,
    validate_optional_filter_status,
    validate_priority,
    validate_title,
)


def test_validate_title_success():
    assert validate_title("  abc  ") == "abc"


def test_validate_title_too_short():
    with pytest.raises(ValidationError):
        validate_title("ab")


def test_validate_priority_invalid():
    with pytest.raises(ValidationError):
        validate_priority("urgent")


def test_validate_due_date_valid():
    assert validate_due_date("2025-12-31") == "2025-12-31"


def test_validate_due_date_invalid_format():
    with pytest.raises(ValidationError):
        validate_due_date("31-12-2025")


def test_validate_due_date_empty():
    assert validate_due_date("") is None


def test_optional_filters_empty():
    assert validate_optional_filter_status("") is None
    assert validate_optional_filter_priority("") is None


def test_optional_filter_status_invalid():
    with pytest.raises(ValidationError):
        validate_optional_filter_status("pending")
