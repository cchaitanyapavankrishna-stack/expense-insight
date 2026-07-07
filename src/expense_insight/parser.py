"""CSV loading and validation for Expense Insight."""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

from .models import Expense

REQUIRED_COLUMNS = {"date", "category", "merchant", "amount", "note"}


class ExpenseParseError(ValueError):
    """Raised when an expenses CSV file has invalid data."""


def load_expenses(path: str | Path) -> list[Expense]:
    """Load expenses from a CSV file."""

    file_path = Path(path)
    with file_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None:
            raise ExpenseParseError("CSV file is empty.")

        missing = REQUIRED_COLUMNS.difference(reader.fieldnames)
        if missing:
            missing_list = ", ".join(sorted(missing))
            raise ExpenseParseError(f"Missing required column(s): {missing_list}.")

        return [_parse_row(row, index) for index, row in enumerate(reader, start=2)]


def parse_date(value: str, field_name: str = "date") -> date:
    """Parse a date in YYYY-MM-DD format."""

    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ExpenseParseError(f"Invalid {field_name}: {value!r}. Use YYYY-MM-DD.") from exc


def _parse_row(row: dict[str, str], row_number: int) -> Expense:
    try:
        amount = float(row["amount"])
    except ValueError as exc:
        raise ExpenseParseError(
            f"Invalid amount on row {row_number}: {row['amount']!r}. Use a number."
        ) from exc

    if amount < 0:
        raise ExpenseParseError(f"Invalid amount on row {row_number}: value cannot be negative.")

    return Expense(
        day=parse_date(row["date"].strip()),
        category=row["category"].strip(),
        merchant=row["merchant"].strip(),
        amount=amount,
        note=row["note"].strip(),
    )

