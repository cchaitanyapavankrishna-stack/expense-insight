from datetime import date
import unittest

from expense_insight.analyzer import summarize_expenses
from expense_insight.models import Expense


class AnalyzerTests(unittest.TestCase):
    def test_summarize_expenses_groups_totals(self):
        summary = summarize_expenses(
            [
                Expense(date(2026, 7, 1), "Food", "Cafe", 12.0, "Lunch"),
                Expense(date(2026, 7, 2), "Food", "Cafe", 8.0, "Coffee"),
                Expense(date(2026, 7, 3), "Transport", "Metro", 25.0, "Pass"),
            ]
        )

        self.assertEqual(summary.total, 45.0)
        self.assertEqual(summary.category_totals, {"Transport": 25.0, "Food": 20.0})
        self.assertEqual(summary.merchant_totals, {"Metro": 25.0, "Cafe": 20.0})
        self.assertEqual(summary.largest_expenses[0].merchant, "Metro")

    def test_summarize_expenses_rejects_empty_list(self):
        with self.assertRaisesRegex(ValueError, "No expenses"):
            summarize_expenses([])


if __name__ == "__main__":
    unittest.main()

