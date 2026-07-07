"""Data models for expenses and summary results."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Expense:
    """One expense row from a CSV file."""

    day: date
    category: str
    merchant: str
    amount: float
    note: str


@dataclass(frozen=True)
class ExpenseSummary:
    """Aggregated expense data used by reports."""

    start: date
    end: date
    total: float
    category_totals: dict[str, float]
    merchant_totals: dict[str, float]
    largest_expenses: list[Expense]

