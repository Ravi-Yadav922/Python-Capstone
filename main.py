from analysis import check_budget_alerts, show_charts, write_summary
from models import Expense, Income
from storage import load_budgets, load_transactions, save_budgets, save_transactions


def main():
    transactions = load_transactions()
    budgets = load_budgets()

    while True:
        print("\n1. Add Transaction")
        print("2. View Budget Alerts")
        print("3. Set Category Budget")
        print("4. Show Charts")
        print("5. Save Summary to summary.txt")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            tx_type = input("Type (Income/Expense): ").strip().capitalize()
            try:
                amount = float(input("Amount: ").strip())
            except ValueError:
                print("Invalid amount.")
                continue
            month = input("Month (YYYY-MM): ").strip()

            if tx_type == "Income":
                tx = Income(name, amount, month)
            elif tx_type == "Expense":
                category = input("Category: ").strip()
                tx = Expense(name, amount, category, month)
            else:
                print("Type must be Income or Expense.")
                continue

            transactions.append(tx)
            save_transactions(transactions)
            print("Saved!")

            if tx.tx_type == "Expense":
                for alert in check_budget_alerts(transactions, budgets, month=month):
                    if alert.startswith("ALERT:") and tx.category in alert:
                        print(alert)

        elif choice == "2":
            m = input("Month (YYYY-MM) or leave blank for all: ").strip() or None
            for line in check_budget_alerts(transactions, budgets, month=m):
                print(line)

        elif choice == "3":
            cat = input("Category: ").strip().capitalize()
            try:
                limit = float(input("Budget limit: ").strip())
            except ValueError:
                print("Invalid number.")
                continue
            budgets[cat] = limit
            save_budgets(budgets)
            print("Budget updated.")

        elif choice == "4":
            show_charts(transactions)

        elif choice == "5":
            write_summary(transactions, budgets)
            print("Summary saved to summary.txt")

        elif choice == "6":
            print("Bye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()