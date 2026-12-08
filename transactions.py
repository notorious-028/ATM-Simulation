def deposit(account, amount, history):
    success, message = account.deposit(amount)

    if success:
        history.add_transaction(
            "Deposit",
            amount,
            "Cash deposited"
        )

    return message


def withdraw(account, amount, history):
    success, message = account.withdraw(amount)

    if success:
        history.add_transaction(
            "Withdrawal",
            amount,
            "Cash withdrawn"
        )

    return message


def transfer(sender, receiver, amount, history):
    if amount <= 0:
        return "Amount must be greater than zero."

    if amount > sender.balance:
        return "Insufficient balance."

    sender.withdraw(amount)
    receiver.deposit(amount)

    history.add_transaction(
        "Transfer",
        amount,
        "Transferred to " + receiver.name
    )

    return "Money transferred successfully!"