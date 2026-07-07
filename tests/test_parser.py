from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from expense_insight.parser import ExpenseParseError, load_expenses


class ParserTests(unittest.TestCase):
    def test_load_expenses_parses_csv(self):
        with self._csv_file(
            [
                "date,category,merchant,amount,note",
                "2026-07-01,Food,Cafe,12.50,Lunch",
            ]
        ) as csv_file:
            expenses = load_expenses(csv_file)

        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0].day, date(2026, 7, 1))
        self.assertEqual(expenses[0].amount, 12.50)

    def test_load_expenses_rejects_missing_columns(self):
        with self._csv_file(["date,category", "2026-07-01,Food"]) as csv_file:
            with self.assertRaisesRegex(ExpenseParseError, "Missing required column"):
                load_expenses(csv_file)

    def test_load_expenses_rejects_negative_amounts(self):
        with self._csv_file(
            [
                "date,category,merchant,amount,note",
                "2026-07-01,Food,Cafe,-5.00,Refund problem",
            ]
        ) as csv_file:
            with self.assertRaisesRegex(ExpenseParseError, "cannot be negative"):
                load_expenses(csv_file)

    def _csv_file(self, lines):
        class CsvFileContext:
            def __enter__(self_inner):
                self_inner.directory = TemporaryDirectory()
                path = Path(self_inner.directory.name) / "expenses.csv"
                path.write_text("\n".join(lines), encoding="utf-8")
                return path

            def __exit__(self_inner, exc_type, exc_value, traceback):
                self_inner.directory.cleanup()

        return CsvFileContext()


if __name__ == "__main__":
    unittest.main()

