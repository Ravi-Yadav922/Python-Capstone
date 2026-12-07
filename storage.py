import csv
from models import Expense, Income


def load_transactions(filename="transactions.csv"):
    items = []
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header row
            for row in reader:
                if len(row) < 5:
                    continue
                name, amount, category, tx_type, month = row[0], row[1], row[2], row[3], row[4]
                if tx_type == "Income":
                    items.append(Income(name, amount, month))
                else:
                    items.append(Expense(name, amount, category, month))
    except FileNotFoundError:
        pass
    return items


def save_transactions(items, filename="transactions.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Amount", "Category", "Type", "Month"])
        for t in items:
            writer.writerow([t.name, t.amount, t.category, t.tx_type, t.month])


def load_budgets(filename="budgets.csv"):
    budgets = {}
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header row
            for row in reader:
                if len(row) >= 2:
                    budgets[row[0].strip().capitalize()] = float(row[1])
    except FileNotFoundError:
        budgets = {
            "Food": 3000.0,
            "Travel": 1500.0,
            "Study": 2000.0,
            "Shopping": 2500.0,
            "Bills": 1800.0,
        }
    return budgets


def save_budgets(budgets, filename="budgets.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Budget"])
        for category, limit in budgets.items():
            writer.writerow([category, limit])