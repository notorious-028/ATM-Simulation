from datetime import datetime


class TransactionHistory:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction_type, amount, details):
        transaction = {
            "date": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "type": transaction_type,
            "amount": amount,
            "details": details
        }

        self.transactions.append(transaction)

    def show_history(self):
        print("\n========== MINI STATEMENT ==========")

        if not self.transactions:
            print("No transactions available.")
            return

        for transaction in self.transactions:
            print("\nDate:", transaction["date"])
            print("Type:", transaction["type"])
            print("Amount: ₹{:,.2f}".format(transaction["amount"]))
            print("Details:", transaction["details"])
            print("------------------------------------")