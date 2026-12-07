import json
from dataclasses import dataclass, asdict

@dataclass
class Expense:
    amount: float
    category: str
    note: str = ""

    def is_large(self, limit: float = 100) -> bool:
        return self.amount > limit
    def with_tax(self, rate: float = 0.08) -> float:
        return round(self.amount * (1 + rate), 2)

def make_expense(amount: float, category: str, note: str = "") -> "Expense":
    if amount < 0:
        raise ValueError(f"Amount cannot be negative: got {amount}")
    return Expense(amount, category, note)


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add(self, amount: float, category: str, note: str = ""):
        expense = make_expense(amount, category, note)
        self.expenses.append(expense)

    def total(self) -> float:
        return sum(expense.amount for expense in self.expenses)

    def total_by_category(self) -> dict:
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def save(self, path: str):
        data = [asdict(e) for e in self.expenses]
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    def load(self, path: str):
        with open(path, "r") as f:
            data = json.load(f)
        self.expenses = [Expense(**e) for e in data]

