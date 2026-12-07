# Personal Expense Tracker & Budget Advisor

A modular, beginner-friendly command-line Python application for tracking daily income and expenses, managing category-wise monthly budgets, visualizing spending trends, and exporting summary reports.

---

## Features

- **Add Income & Expenses:** Log financial entries with name, amount, category, transaction type (`Income` / `Expense`), and month (`YYYY-MM`).
- **Persistent CSV Storage:** Automatically reads and saves records in `transactions.csv` and category limits in `budgets.csv`.
- **Real-Time Budget Alerts:** Checks category spending against configured limits whenever an expense is added or alerts are viewed, warning immediately when a limit is crossed.
- **Custom Category Budgets:** Set or update monthly spending limits for categories like `Food`, `Travel`, `Study`, `Shopping`, and `Bills`.
- **Visual Analytics (Matplotlib):**
  - **Bar Chart:** Total spending breakdown by category.
  - **Line Chart:** Monthly Income vs. Expenses comparison over time.
  - **Histogram:** Frequency distribution of transaction amounts.
- **Automated Text Summary:** Exports total income, total expenses, net balance, category spending, and budget status to `summary.txt`.
- **Sample Dataset Generator:** Includes a script to generate realistic multi-month sample transactions for immediate testing and demonstration.

---

## Project Structure

```text
personal-expense-tracker/
│
├── main.py              # Entry point: interactive 6-option CLI menu & user input validation
├── models.py            # OOP data models: Transaction base class, Expense & Income subclasses
├── storage.py           # CSV file handling for transactions.csv and budgets.csv
├── analysis.py          # Category aggregations, budget alerts, Matplotlib charts & summary export
├── generate_data.py     # Generates sample multi-month transactions into transactions.csv
├── transactions.csv     # Saved transaction records (auto-created on first save/data generation)
├── budgets.csv          # Category budget limits (auto-created with defaults if missing)
├── summary.txt          # Generated text report (created via Menu Option 5)
└── README.md            # Project documentation
```

---

## Prerequisites & Installation

1. **Python 3.8+** installed on your system.
2. Install **Matplotlib** (required for generating charts):
   ```bash
   pip install matplotlib
   ```

---

## How to Run

1. **Clone or download this repository** and open a terminal inside the project folder:
   ```bash
   cd personal-expense-tracker
   ```

2. **(Optional) Generate sample data** to populate `transactions.csv` for testing and charts:
   ```bash
   python generate_data.py
   ```

3. **Start the application:**
   ```bash
   python main.py
   ```

---

## Menu Options

When `main.py` runs, choose from the following 6 options:

| Option | Action | Description |
| :---: | :--- | :--- |
| **1** | **Add Transaction** | Record a new `Expense` or `Income`, save to `transactions.csv`, and trigger a live budget alert check. |
| **2** | **View Budget Alerts** | Compare spending per category against limits in `budgets.csv` and display `OK` or `ALERT` statuses. |
| **3** | **Set Category Budget** | Create or update a category's budget limit and persist it to `budgets.csv`. |
| **4** | **Show Charts** | Display the Category Spend Bar Chart, Monthly Income vs. Expense Line Chart, and Amount Histogram. |
| **5** | **Save Summary** | Export overall totals, category spending, and budget statuses to `summary.txt`. |
| **6** | **Exit** | Close the application safely. |

---

## Python Concepts Demonstrated

- **Control Flow & Validation:** `while True` menu loop, `if/elif/else` routing, `try/except ValueError` numeric input validation, and string normalization (`.strip().capitalize()`).
- **Data Structures:** Lists of transaction objects and dictionaries for category totals and budget limits.
- **Object-Oriented Programming (OOP):** Base `Transaction` class with `Expense` and `Income` child classes using `super().__init__()`.
- **File Handling:** Safe context-managed file I/O (`with open(...)`), `csv.reader` / `csv.writer`, `FileNotFoundError` handling, and `.txt` report generation.
- **Data Visualization:** Bar plots, multi-series line charts, and histograms using `matplotlib.pyplot`.

---

## Author

- **Name:** [Your Name]
- **Roll No. / Batch:** [Your Roll Number / Section]