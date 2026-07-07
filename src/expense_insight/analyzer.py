"""Expense aggregation logic."""

from __future__ import annotations

from collections import defaultdict
from typing import Iterable

from .models import Expense, ExpenseSummary


def summarize_expenses(expenses: Iterable[Expense], largest_count: int = 5) -> ExpenseSummary:
    """Summarize expenses by category, merchant, and largest items."""

    ordered = sorted(expenses, key=lambda item: (item.day, item.category, item.merchant))
    if not ordered:
        raise ValueError("No expenses found.")

    category_totals: defaultdict[str, float] = defaultdict(float)
    merchant_totals: defaultdict[str, float] = defaultdict(float)

    for expense in ordered:
        category_totals[expense.category] += expense.amount
        merchant_totals[expense.merchant] += expense.amount

    largest_expenses = sorted(ordered, key=lambda item: item.amount, reverse=True)[:largest_count]

    return ExpenseSummary(
        start=ordered[0].day,
        end=ordered[-1].day,
        total=sum(expense.amount for expense in ordered),
        category_totals=dict(sorted(category_totals.items(), key=lambda item: item[1], reverse=True)),
        merchant_totals=dict(sorted(merchant_totals.items(), key=lambda item: item[1], reverse=True)),
        largest_expenses=largest_expenses,
    )

