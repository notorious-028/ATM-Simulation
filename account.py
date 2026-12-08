class Account:
    def __init__(self, name, account_number, pin, balance):
        self.name = name
        self.account_number = account_number
        self.pin = pin
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False, "Amount must be greater than zero."

        self.balance += amount
        return True, "Money deposited successfully!"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Amount must be greater than zero."

        if amount > self.balance:
            return False, "Insufficient balance."

        self.balance -= amount
        return True, "Money withdrawn successfully!"