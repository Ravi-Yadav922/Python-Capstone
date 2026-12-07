class Transaction:
    def __init__(self, name, amount, category, tx_type, month):
        self.name = name
        self.amount = float(amount)
        self.category = category.strip().capitalize()
        self.tx_type = tx_type.strip().capitalize()
        self.month = month.strip()


class Expense(Transaction):
    def __init__(self, name, amount, category, month):
        super().__init__(name, amount, category, "Expense", month)


class Income(Transaction):
    def __init__(self, name, amount, month):
        super().__init__(name, amount, "Income", "Income", month)