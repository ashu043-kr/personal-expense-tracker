#!/usr/bin/env python3
"""FastAPI server for the Personal Expense Tracker."""

import os

from fastapi import FastAPI, HTTPException

from expense_tracker.models import (
    BudgetSet,
    BudgetStatus,
    ExpenseCreate,
    ExpenseListResponse,
    ExpenseResponse,
    MessageResponse,
)
from expense_tracker.tracker import ExpenseTracker

DEFAULT_CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "expenses.csv")

app = FastAPI(
    title="Personal Expense Tracker API",
    description="Track daily expenses, categorize them, and monitor monthly budget.",
    version="1.0.0",
)

tracker = ExpenseTracker(DEFAULT_CSV_PATH)


@app.get("/", tags=["Health"])
def root() -> dict:
    """API health check."""
    return {
        "message": "Personal Expense Tracker API is running",
        "docs": "/docs",
        "loaded_expenses": len(tracker.expenses),
    }


@app.post("/expenses", response_model=ExpenseResponse, tags=["Expenses"])
def add_expense(expense: ExpenseCreate) -> ExpenseResponse:
    """Add a new expense."""
    try:
        created = tracker.add_expense(
            date=expense.date,
            category=expense.category,
            amount=expense.amount,
            description=expense.description,
        )
        return ExpenseResponse(**created)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.get("/expenses", response_model=ExpenseListResponse, tags=["Expenses"])
def view_expenses() -> ExpenseListResponse:
    """View all valid expenses."""
    valid_expenses, incomplete_indices = tracker.view_expenses()
    warnings = [f"Expense #{index} is incomplete and was skipped." for index in incomplete_indices]

    return ExpenseListResponse(
        count=len(valid_expenses),
        expenses=[ExpenseResponse(**expense) for expense in valid_expenses],
    )


@app.post("/budget", response_model=BudgetStatus, tags=["Budget"])
def set_budget(budget: BudgetSet) -> BudgetStatus:
    """Set the monthly budget."""
    try:
        tracker.set_monthly_budget(budget.monthly_budget)
        status = tracker.track_budget()
        return BudgetStatus(**status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.get("/budget", response_model=BudgetStatus, tags=["Budget"])
def track_budget() -> BudgetStatus:
    """Track spending against the monthly budget."""
    status = tracker.track_budget()
    return BudgetStatus(**status)


@app.post("/save", response_model=MessageResponse, tags=["Persistence"])
def save_expenses() -> MessageResponse:
    """Save all expenses to the CSV file."""
    count = tracker.save_expenses()
    return MessageResponse(message=f"{count} expense(s) saved to {tracker.csv_filepath}")


@app.post("/load", response_model=MessageResponse, tags=["Persistence"])
def reload_expenses() -> MessageResponse:
    """Reload expenses from the CSV file."""
    tracker.load_expenses()
    return MessageResponse(message=f"Loaded {len(tracker.expenses)} expense(s) from file.")
