"""HTML dashboard rendering."""

from __future__ import annotations

from html import escape

from .models import ExpenseSummary


def render_dashboard(summary: ExpenseSummary) -> str:
    """Render an expense summary as a standalone HTML page."""

    largest_category = next(iter(summary.category_totals), "None")
    rows = "\n".join(_category_row(name, amount, summary.total) for name, amount in summary.category_totals.items())
    merchant_rows = "\n".join(
        f"<tr><td>{escape(name)}</td><td>${amount:,.2f}</td></tr>"
        for name, amount in list(summary.merchant_totals.items())[:5]
    )
    expense_cards = "\n".join(
        f"""
        <article class="expense-card">
          <strong>{escape(expense.merchant)}</strong>
          <span>${expense.amount:,.2f}</span>
          <small>{expense.day.isoformat()} · {escape(expense.category)}</small>
          <p>{escape(expense.note)}</p>
        </article>
        """
        for expense in summary.largest_expenses
    )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Expense Insight Dashboard</title>
  <style>
    :root {{
      color-scheme: light;
      --ink: #172026;
      --muted: #66717a;
      --line: #d9e1e7;
      --panel: #ffffff;
      --page: #f5f7f9;
      --accent: #0f766e;
      --accent-soft: #d9f2ee;
      --warn: #b45309;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Arial, Helvetica, sans-serif;
      color: var(--ink);
      background: var(--page);
    }}
    header {{
      background: #102a2d;
      color: white;
      padding: 32px clamp(20px, 4vw, 56px);
    }}
    header p {{ color: #c8dcda; margin: 8px 0 0; }}
    main {{
      width: min(1120px, calc(100% - 32px));
      margin: 24px auto 48px;
      display: grid;
      gap: 20px;
    }}
    .metrics {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 16px;
    }}
    .metric, section, .expense-card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: 0 8px 24px rgba(23, 32, 38, 0.06);
    }}
    .metric {{ padding: 18px; }}
    .metric span {{ display: block; color: var(--muted); font-size: 14px; }}
    .metric strong {{ display: block; margin-top: 8px; font-size: 28px; }}
    section {{ padding: 20px; }}
    h1, h2 {{ margin: 0; }}
    h2 {{ font-size: 20px; margin-bottom: 16px; }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1.5fr) minmax(260px, 0.8fr);
      gap: 20px;
    }}
    .bar-row {{
      display: grid;
      grid-template-columns: 140px minmax(120px, 1fr) 90px;
      gap: 12px;
      align-items: center;
      margin: 12px 0;
    }}
    .bar-track {{
      height: 12px;
      background: #e8edf0;
      border-radius: 999px;
      overflow: hidden;
    }}
    .bar-fill {{
      height: 100%;
      background: var(--accent);
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
    }}
    td {{
      border-bottom: 1px solid var(--line);
      padding: 10px 0;
    }}
    td:last-child {{ text-align: right; font-weight: 700; }}
    .expense-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
    }}
    .expense-card {{ padding: 16px; box-shadow: none; }}
    .expense-card span {{
      float: right;
      color: var(--warn);
      font-weight: 700;
    }}
    .expense-card small {{
      display: block;
      clear: both;
      color: var(--muted);
      margin-top: 8px;
    }}
    .expense-card p {{ margin: 10px 0 0; line-height: 1.45; }}
    @media (max-width: 760px) {{
      .layout {{ grid-template-columns: 1fr; }}
      .bar-row {{ grid-template-columns: 1fr; }}
      .bar-row strong {{ text-align: left; }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>Expense Insight Dashboard</h1>
    <p>{summary.start.isoformat()} to {summary.end.isoformat()}</p>
  </header>
  <main>
    <div class="metrics">
      <div class="metric"><span>Total spending</span><strong>${summary.total:,.2f}</strong></div>
      <div class="metric"><span>Categories</span><strong>{len(summary.category_totals)}</strong></div>
      <div class="metric"><span>Top category</span><strong>{escape(largest_category)}</strong></div>
    </div>
    <div class="layout">
      <section>
        <h2>Spending by Category</h2>
        {rows}
      </section>
      <section>
        <h2>Top Merchants</h2>
        <table>{merchant_rows}</table>
      </section>
    </div>
    <section>
      <h2>Largest Expenses</h2>
      <div class="expense-grid">{expense_cards}</div>
    </section>
  </main>
</body>
</html>
"""


def _category_row(name: str, amount: float, total: float) -> str:
    percent = 0 if total == 0 else (amount / total) * 100
    return f"""
    <div class="bar-row">
      <span>{escape(name)}</span>
      <div class="bar-track"><div class="bar-fill" style="width: {percent:.1f}%"></div></div>
      <strong>${amount:,.2f}</strong>
    </div>
    """

