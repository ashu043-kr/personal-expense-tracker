"""CSV file handling for persisting expenses and monthly budget."""

import csv
import os
from typing import List, Optional

from expense_tracker.validators import is_complete_expense, normalize_expense

CSV_HEADERS = ["date", "category", "amount", "description"]
BUDGET_FILENAME = "monthly_budget.txt"


def budget_filepath_for(expenses_filepath: str) -> str:
    """Return the budget file path alongside the expenses CSV."""
    return os.path.join(os.path.dirname(expenses_filepath), BUDGET_FILENAME)


def save_expenses_to_csv(expenses: List[dict], filepath: str) -> None:
    """Save all expenses to a CSV file."""
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADERS)
        writer.writeheader()
        for expense in expenses:
            if is_complete_expense(expense):
                writer.writerow(normalize_expense(expense))


def load_expenses_from_csv(filepath: str) -> List[dict]:
    """Load expenses from a CSV file. Returns an empty list if file is missing."""
    if not os.path.exists(filepath):
        return []

    expenses: List[dict] = []
    with open(filepath, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                row["amount"] = float(row["amount"])
            except (ValueError, KeyError, TypeError):
                continue

            if is_complete_expense(row):
                expenses.append(normalize_expense(row))

    return expenses


def load_monthly_budget(expenses_filepath: str) -> Optional[float]:
    """Load monthly budget from file. Returns None if unset or invalid."""
    filepath = budget_filepath_for(expenses_filepath)
    if not os.path.exists(filepath):
        return None

    with open(filepath, encoding="utf-8") as budget_file:
        value = budget_file.read().strip()

    try:
        amount = round(float(value), 2)
    except ValueError:
        return None

    return amount if amount > 0 else None


def save_monthly_budget(expenses_filepath: str, amount: float) -> None:
    """Persist monthly budget to file."""
    filepath = budget_filepath_for(expenses_filepath)
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as budget_file:
        budget_file.write(f"{round(float(amount), 2):.2f}\n")
