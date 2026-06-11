#!/usr/bin/env python3
"""Console menu-driven interface for the Personal Expense Tracker."""

import os
import sys

from expense_tracker.tracker import ExpenseTracker
from expense_tracker.validators import validate_amount, validate_date

DEFAULT_CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "expenses.csv")


def prompt_expense_details() -> dict:
    """Prompt user for expense details from the console."""
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        if validate_date(date):
            break
        print("Invalid date. Use YYYY-MM-DD format and do not enter a future date.")

    category = input("Enter category (e.g., Food, Travel): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category (e.g., Food, Travel): ").strip()

    while True:
        amount_input = input("Enter amount spent: ").strip()
        if validate_amount(amount_input):
            amount = float(amount_input)
            break
        print("Invalid amount. Please enter a positive number.")

    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    return {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description,
    }


def display_menu() -> None:
    """Display the interactive menu."""
    print("\n" + "=" * 40)
    print("   PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add expense")
    print("2. View expenses")
    print("3. Track budget")
    print("4. Save expenses")
    print("5. Exit")
    print("=" * 40)


def handle_add_expense(tracker: ExpenseTracker) -> None:
    """Add a new expense via console input."""
    print("\n--- Add Expense ---")
    try:
        details = prompt_expense_details()
        expense = tracker.add_expense(**details)
        print(f"\nExpense added successfully: {expense}")
    except ValueError as error:
        print(f"Error: {error}")


def handle_view_expenses(tracker: ExpenseTracker) -> None:
    """Display all stored expenses with validation."""
    print("\n--- View Expenses ---")
    valid_expenses, incomplete_indices = tracker.view_expenses()

    if incomplete_indices:
        for index in incomplete_indices:
            print(f"Warning: Expense #{index} is incomplete and will be skipped.")

    if not valid_expenses:
        print("No expenses recorded yet.")
        return

    print(f"\nTotal expenses: {len(valid_expenses)}\n")
    for index, expense in enumerate(valid_expenses, start=1):
        print(f"{index}. Date: {expense['date']}")
        print(f"   Category: {expense['category']}")
        print(f"   Amount: \u20b9{expense['amount']:.2f}")
        print(f"   Description: {expense['description']}")
        print("-" * 30)


def handle_track_budget(tracker: ExpenseTracker) -> None:
    """Set budget and display spending status."""
    print("\n--- Track Budget ---")

    if tracker.monthly_budget is None:
        while True:
            budget_input = input("Enter your monthly budget amount: ").strip()
            if validate_amount(budget_input):
                tracker.set_monthly_budget(float(budget_input))
                print(f"Monthly budget set to \u20b9{tracker.monthly_budget:.2f}")
                break
            print("Invalid amount. Please enter a positive number.")
    else:
        print(f"Current monthly budget: \u20b9{tracker.monthly_budget:.2f}")
        change = input("Change budget? (y/n): ").strip().lower()
        if change == "y":
            while True:
                budget_input = input("Enter new monthly budget: ").strip()
                if validate_amount(budget_input):
                    tracker.set_monthly_budget(float(budget_input))
                    print(f"Monthly budget updated to \u20b9{tracker.monthly_budget:.2f}")
                    break
                print("Invalid amount. Please enter a positive number.")

    status = tracker.track_budget()
    print(f"\nTotal expenses: \u20b9{status['total_expenses']:.2f}")
    print(f"Monthly budget: \u20b9{status['monthly_budget']:.2f}")
    print(status["message"])


def handle_save_expenses(tracker: ExpenseTracker) -> None:
    """Save expenses to CSV file."""
    count = tracker.save_expenses()
    print(f"\n{count} expense(s) saved to {tracker.csv_filepath}")


def run_console_app(csv_path: str = DEFAULT_CSV_PATH) -> None:
    """Main loop for the menu-driven console application."""
    tracker = ExpenseTracker(csv_path)

    if tracker.expenses:
        print(f"Loaded {len(tracker.expenses)} expense(s) from previous session.")

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            handle_add_expense(tracker)
        elif choice == "2":
            handle_view_expenses(tracker)
        elif choice == "3":
            handle_track_budget(tracker)
        elif choice == "4":
            handle_save_expenses(tracker)
        elif choice == "5":
            tracker.save_expenses()
            print("\nExpenses saved. Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CSV_PATH
    run_console_app(csv_file)
