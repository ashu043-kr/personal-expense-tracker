"""Pydantic models for FastAPI request/response validation."""

from typing import List, Optional

from pydantic import BaseModel, Field, field_validator

from expense_tracker.validators import validate_amount, validate_date


class ExpenseCreate(BaseModel):
    date: str = Field(..., examples=["2024-09-18"])
    category: str = Field(..., min_length=1, examples=["Food"])
    amount: float = Field(..., gt=0, examples=[15.50])
    description: str = Field(..., min_length=1, examples=["Lunch with friends"])

    @field_validator("date")
    @classmethod
    def check_date_format(cls, value: str) -> str:
        if not validate_date(value):
            raise ValueError("Date must be in YYYY-MM-DD format and cannot be a future date")
        return value

    @field_validator("amount")
    @classmethod
    def check_amount(cls, value: float) -> float:
        if not validate_amount(value):
            raise ValueError("Amount must be a positive number")
        return round(value, 2)


class ExpenseResponse(BaseModel):
    date: str
    category: str
    amount: float
    description: str


class BudgetSet(BaseModel):
    monthly_budget: float = Field(..., gt=0, examples=[500.0])


class BudgetStatus(BaseModel):
    monthly_budget: Optional[float]
    total_expenses: float
    remaining: Optional[float]
    exceeded: bool
    message: str


class MessageResponse(BaseModel):
    message: str


class ExpenseListResponse(BaseModel):
    count: int
    expenses: List[ExpenseResponse]
