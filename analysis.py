import matplotlib.pyplot as plt


def category_spend(transactions, month=None):
    totals = {}
    for t in transactions:
        if t.tx_type == "Expense":
            if month is None or t.month == month:
                totals[t.category] = totals.get(t.category, 0.0) + t.amount
    return totals


def check_budget_alerts(transactions, budgets, month=None):
    spend = category_spend(transactions, month=month)
    alerts = []
    for category, limit in budgets.items():
        spent = spend.get(category, 0.0)
        if spent > limit:
            alerts.append(f"ALERT: {category} crossed limit ({spent:.0f} / {limit:.0f})")
        else:
            alerts.append(f"OK: {category} within limit ({spent:.0f} / {limit:.0f})")
    return alerts


def show_charts(transactions):
    # 1. Monthly spend by category (bar chart)
    cat_totals = category_spend(transactions)
    if cat_totals:
        plt.figure(figsize=(7, 4))
        plt.bar(list(cat_totals.keys()), list(cat_totals.values()))
        plt.title("Total Spend by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.show()

    # 2. Income vs Expense line chart by month
    income_by_month = {}
    expense_by_month = {}
    for t in transactions:
        if t.tx_type == "Income":
            income_by_month[t.month] = income_by_month.get(t.month, 0.0) + t.amount
        else:
            expense_by_month[t.month] = expense_by_month.get(t.month, 0.0) + t.amount

    months = sorted(set(income_by_month.keys()) | set(expense_by_month.keys()))
    if months:
        inc_vals = [income_by_month.get(m, 0.0) for m in months]
        exp_vals = [expense_by_month.get(m, 0.0) for m in months]
        plt.figure(figsize=(7, 4))
        plt.plot(months, inc_vals, marker="o", label="Income")
        plt.plot(months, exp_vals, marker="o", label="Expense")
        plt.title("Monthly Income vs Expenses")
        plt.xlabel("Month")
        plt.ylabel("Amount")
        plt.legend()
        plt.tight_layout()
        plt.show()

    # 3. Histogram of transaction sizes
    amounts = [t.amount for t in transactions]
    if amounts:
        plt.figure(figsize=(7, 4))
        plt.hist(amounts, bins=8)
        plt.title("Transaction Amounts Histogram")
        plt.xlabel("Amount")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.show()


def write_summary(transactions, budgets, filename="summary.txt"):
    total_income = sum(t.amount for t in transactions if t.tx_type == "Income")
    total_expense = sum(t.amount for t in transactions if t.tx_type == "Expense")
    cat_totals = category_spend(transactions)

    with open(filename, "w") as f:
        f.write("Expense Tracker Summary\n")
        f.write("-----------------------\n")
        f.write(f"Total Income  : {total_income:.2f}\n")
        f.write(f"Total Expense : {total_expense:.2f}\n")
        f.write(f"Balance       : {total_income - total_expense:.2f}\n\n")
        f.write("Category Spending:\n")
        for cat, amt in cat_totals.items():
            f.write(f"  {cat}: {amt:.2f}\n")
        f.write("\nBudget Status:\n")
        for line in check_budget_alerts(transactions, budgets):
            f.write(f"  {line}\n")