"""Core expense tracker logic shared by console and FastAPI interfaces."""

from typing import List, Optional, Tuple

from expense_tracker.storage import (
    load_expenses_from_csv,
    load_monthly_budget,
    save_expenses_to_csv,
    save_monthly_budget,
)
from expense_tracker.validators import is_complete_expense, normalize_expense


class ExpenseTracker:
    """Manages expenses, monthly budget, and CSV persistence."""

    def __init__(self, csv_filepath: str):
        self.csv_filepath = csv_filepath
        self.expenses: List[dict] = []
        self.monthly_budget: Optional[float] = None
        self.load_expenses()

    def load_expenses(self) -> None:
        """Load expenses and monthly budget from disk."""
        self.expenses = load_expenses_from_csv(self.csv_filepath)
        self.monthly_budget = load_monthly_budget(self.csv_filepath)

    def add_expense(self, date: str, category: str, amount: float, description: str) -> dict:
        """Add a new expense to the list after validation."""
        expense = {
            "date": date,
            "category": category,
            "amount": amount,
            "description": description,
        }

        if not is_complete_expense(expense):
            raise ValueError("Invalid expense data. Check date (YYYY-MM-DD), amount, and all fields.")

        normalized = normalize_expense(expense)
        self.expenses.append(normalized)
        return normalized

    def view_expenses(self) -> Tuple[List[dict], List[int]]:
        """
        Return valid expenses and indices of incomplete entries (1-based for display).
        """
        valid_expenses: List[dict] = []
        incomplete_indices: List[int] = []

        for index, expense in enumerate(self.expenses, start=1):
            if is_complete_expense(expense):
                valid_expenses.append(expense)
            else:
                incomplete_indices.append(index)

        return valid_expenses, incomplete_indices

    def set_monthly_budget(self, amount: float) -> float:
        """Set the monthly budget."""
        if amount <= 0:
            raise ValueError("Monthly budget must be a positive number.")
        self.monthly_budget = round(float(amount), 2)
        save_monthly_budget(self.csv_filepath, self.monthly_budget)
        return self.monthly_budget

    def get_total_expenses(self) -> float:
        """Calculate total of all valid expenses."""
        total = 0.0
        for expense in self.expenses:
            if is_complete_expense(expense):
                total += float(expense["amount"])
        return round(total, 2)

    def track_budget(self) -> dict:
        """Compare total expenses against monthly budget."""
        total = self.get_total_expenses()

        if self.monthly_budget is None:
            return {
                "monthly_budget": None,
                "total_expenses": total,
                "remaining": None,
                "exceeded": False,
                "message": "No monthly budget set. Please set a budget first.",
            }

        remaining = round(self.monthly_budget - total, 2)

        if total > self.monthly_budget:
            message = "You have exceeded your budget!"
            exceeded = True
        else:
            message = f"You have \u20b9{remaining:.2f} left for the month."
            exceeded = False

        return {
            "monthly_budget": self.monthly_budget,
            "total_expenses": total,
            "remaining": remaining,
            "exceeded": exceeded,
            "message": message,
        }

    def save_expenses(self) -> int:
        """Save all expenses to CSV. Returns number of expenses saved."""
        save_expenses_to_csv(self.expenses, self.csv_filepath)
        return len(self.expenses)
