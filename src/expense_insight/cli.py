"""Command line interface for Expense Insight."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .analyzer import summarize_expenses
from .dashboard import render_dashboard
from .parser import ExpenseParseError, load_expenses


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="expense-insight",
        description="Generate an HTML expense dashboard from a CSV file.",
    )
    parser.add_argument("csv_file", help="Path to the expenses CSV file.")
    parser.add_argument(
        "-o",
        "--output",
        default="expense-dashboard.html",
        help="Output HTML file path. Defaults to expense-dashboard.html.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        summary = summarize_expenses(load_expenses(args.csv_file))
        html = render_dashboard(summary)
        Path(args.output).write_text(html, encoding="utf-8")
    except (ExpenseParseError, ValueError, OSError) as exc:
        print(f"expense-insight: {exc}", file=sys.stderr)
        return 1

    print(f"Dashboard written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

