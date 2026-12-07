import random
from models import Expense, Income
from storage import save_transactions

random.seed(10)
months = ["2026-08", "2026-09", "2026-10", "2026-11"]
categories = {
    "Food": ["Lunch", "Snacks", "Groceries"],
    "Travel": ["Bus", "Auto", "Metro"],
    "Study": ["Books", "Notes", "Printouts"],
    "Shopping": ["Clothes", "Bag", "Stationery"],
    "Bills": ["Mobile", "Internet", "Electricity"],
}

data = []
for m in months:
    data.append(Income("Monthly Allowance", 5000, m))

while len(data) < 80:
    cat = random.choice(list(categories.keys()))
    name = random.choice(categories[cat])
    amt = random.randint(50, 750)
    m = random.choice(months)
    data.append(Expense(name, amt, cat, m))

save_transactions(data)
print("Saved", len(data), "transactions to transactions.csv")