# Expense Insight

Expense Insight is a small Python command-line app that reads a CSV expense file and creates a clean HTML dashboard. It is designed as a beginner-friendly portfolio project that shows file parsing, validation, data aggregation, tests, and a visual output.

## Features

- Reads expenses from a simple CSV file.
- Validates required columns, dates, and amounts.
- Calculates total spending, category totals, merchant totals, and largest purchases.
- Generates a responsive HTML dashboard.
- Includes sample data and unit tests.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
expense-insight examples\expenses.csv -o dashboard.html
```

You can also run it without installing:

```powershell
python -m expense_insight.cli examples\expenses.csv -o dashboard.html
```

Open `dashboard.html` in your browser to view the dashboard.

## CSV Format

```csv
date,category,merchant,amount,note
2026-07-01,Food,Green Bowl Cafe,14.75,Lunch between classes
```

Required columns:

- `date`
- `category`
- `merchant`
- `amount`
- `note`

## Run Tests

```powershell
python -m unittest discover -s tests
```

## Project Structure

```text
expense-insight/
  src/expense_insight/
    analyzer.py
    cli.py
    dashboard.py
    models.py
    parser.py
  examples/
    expenses.csv
  tests/
  README.md
  pyproject.toml
```

## What This Project Demonstrates

- Python package structure
- Command-line app development
- CSV parsing
- Error handling
- HTML generation
- Automated tests

## License

MIT

