"""Input validation helpers for expense data."""

from datetime import datetime


REQUIRED_FIELDS = ("date", "category", "amount", "description")


def validate_date(date_str: str) -> bool:
    """Return True if date_str is in YYYY-MM-DD format and is not a future date."""
    try:
        expense_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        return expense_date <= datetime.today().date()
    except (ValueError, TypeError):
        return False


def validate_amount(amount) -> bool:
    """Return True if amount is a positive number."""
    try:
        return float(amount) > 0
    except (ValueError, TypeError):
        return False


def is_complete_expense(expense: dict) -> bool:
    """Return True if expense dict has all required fields with valid values."""
    if not isinstance(expense, dict):
        return False

    for field in REQUIRED_FIELDS:
        value = expense.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            return False

    if not validate_date(expense["date"]):
        return False

    if not validate_amount(expense["amount"]):
        return False

    return True


def normalize_expense(expense: dict) -> dict:
    """Return a cleaned expense dictionary with consistent types."""
    return {
        "date": str(expense["date"]).strip(),
        "category": str(expense["category"]).strip(),
        "amount": round(float(expense["amount"]), 2),
        "description": str(expense["description"]).strip(),
    }
