import math

from account import Account
from authentication import authenticate, change_pin
from transactions import deposit, withdraw, transfer
from history import TransactionHistory


# Create demo accounts
account = Account(
    "Vijay",
    "100001",
    "1234",
    10000
)

beneficiary = Account(
    "Demo Beneficiary",
    "100002",
    "5678",
    0
)

history = TransactionHistory()


def get_amount():
    try:
        amount = float(input("Enter amount: ₹"))

        if not math.isfinite(amount) or amount <= 0:
            print("Please enter a valid positive amount.")
            return None

        return amount

    except ValueError:
        print("Please enter a valid number.")
        return None


def display_menu():
    print("\n========== ATM MENU ==========")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Change PIN")
    print("6. Mini Statement")
    print("7. Exit")
    print("==============================")


def main():

    print("********************************")
    print("       WELCOME TO PYTHON ATM")
    print("********************************")

    if not authenticate(account):
        return

    while True:

        display_menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":

            print("\nAvailable Balance: ₹{:,.2f}".format(account.balance))

        elif choice == "2":

            amount = get_amount()

            if amount is not None:
                print(deposit(account, amount, history))

        elif choice == "3":

            amount = get_amount()

            if amount is not None:
                print(withdraw(account, amount, history))

        elif choice == "4":

            recipient = input("Enter recipient account number: ").strip()

            if recipient != beneficiary.account_number:
                print("Recipient account not found.")
                continue

            amount = get_amount()

            if amount is not None:
                print(transfer(account, beneficiary, amount, history))

        elif choice == "5":

            print(change_pin(account))

        elif choice == "6":

            history.show_history()

        elif choice == "7":

            print("\nThank you for using Python ATM!")
            print("Please collect your card.")
            break

        else:

            print("Invalid choice. Please select 1 to 7.")


if __name__ == "__main__":
    main()