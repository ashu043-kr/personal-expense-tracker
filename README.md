# Personal Expense Tracker

A Python course-end project that lets you log daily expenses, categorize them, track spending against a monthly budget, and persist data to a CSV file.

## Features

- **Add expense** — date (YYYY-MM-DD), category, amount, description
- **View expenses** — list all entries with validation for incomplete records
- **Track budget** — set a monthly budget and see remaining balance or overrun warning
- **Save / load** — persist expenses to `data/expenses.csv`
- **Console menu** — interactive CLI (`main.py`)
- **FastAPI** — HTTP API with automatic docs (`api.py`)

## Python Concepts Used

| Concept | Where |
|---------|--------|
| Variables & data types | Throughout |
| Lists & dictionaries | Expense storage |
| Functions | `validators.py`, `main.py` |
| Classes (OOP) | `ExpenseTracker` |
| Loops & conditionals | Menu loop, expense display |
| File I/O (CSV) | `storage.py` |
| Exception handling | Validation, API errors |
| Modules & packages | `expense_tracker/` package |
| Type hints | All modules |
| Pydantic models | `models.py` (FastAPI) |

## Setup

```bash
cd personal-expense-tracker
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Console App

```bash
python main.py
```

### Menu Options

1. Add expense  
2. View expenses  
3. Track budget  
4. Save expenses  
5. Exit (auto-saves on exit)

## FastAPI Server

```bash
uvicorn api:app --reload
```

Open interactive docs at: http://127.0.0.1:8000/docs

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/expenses` | Add an expense |
| GET | `/expenses` | View all expenses |
| POST | `/budget` | Set monthly budget |
| GET | `/budget` | Track budget status |
| POST | `/save` | Save to CSV |
| POST | `/load` | Reload from CSV |

### Example API Calls

**Add expense:**
```bash
curl -X POST http://127.0.0.1:8000/expenses \
  -H "Content-Type: application/json" \
  -d '{"date":"2024-09-18","category":"Food","amount":15.50,"description":"Lunch with friends"}'
```

**Set budget:**
```bash
curl -X POST http://127.0.0.1:8000/budget \
  -H "Content-Type: application/json" \
  -d '{"monthly_budget": 500}'
```

**Track budget:**
```bash
curl http://127.0.0.1:8000/budget
```

**View expenses:**
```bash
curl http://127.0.0.1:8000/expenses
```

## Project Structure

```
personal-expense-tracker/
├── api.py                  # FastAPI server
├── main.py                 # Console menu app
├── requirements.txt
├── data/
│   └── expenses.csv        # Created on first save
└── expense_tracker/
    ├── __init__.py
    ├── models.py           # Pydantic schemas
    ├── storage.py          # CSV read/write
    ├── tracker.py          # Core business logic
    └── validators.py       # Input validation
```
