from __future__ import annotations

import re
from datetime import datetime

from todo_manager.models import VALID_PRIORITIES, VALID_STATUSES

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ValidationError(ValueError):
    """Raised when user input fails validation."""


def validate_title(title: str) -> str:
    cleaned = title.strip()
    if len(cleaned) < 3:
        raise ValidationError("عنوان باید حداقل ۳ کاراکتر باشد.")
    return cleaned


def validate_priority(priority: str) -> str:
    cleaned = priority.strip().lower()
    if cleaned not in VALID_PRIORITIES:
        raise ValidationError(
            f"اولویت نامعتبر است. مقادیر مجاز: {', '.join(sorted(VALID_PRIORITIES))}"
        )
    return cleaned


def validate_status(status: str) -> str:
    cleaned = status.strip().lower()
    if cleaned not in VALID_STATUSES:
        raise ValidationError(
            f"وضعیت نامعتبر است. مقادیر مجاز: {', '.join(sorted(VALID_STATUSES))}"
        )
    return cleaned


def validate_due_date(value: str | None) -> str | None:
    if value is None or not str(value).strip():
        return None
    cleaned = str(value).strip()
    if not DATE_PATTERN.match(cleaned):
        raise ValidationError("تاریخ سررسید باید به فرمت YYYY-MM-DD باشد.")
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValidationError("تاریخ سررسید معتبر نیست.") from exc
    return cleaned


def validate_tag(value: str | None) -> str | None:
    if value is None or not str(value).strip():
        return None
    return str(value).strip()


def validate_optional_filter_status(value: str) -> str | None:
    cleaned = value.strip()
    if not cleaned:
        return None
    return validate_status(cleaned)


def validate_optional_filter_priority(value: str) -> str | None:
    cleaned = value.strip()
    if not cleaned:
        return None
    return validate_priority(cleaned)


def validate_optional_filter_tag(value: str) -> str | None:
    cleaned = value.strip()
    return cleaned or None
