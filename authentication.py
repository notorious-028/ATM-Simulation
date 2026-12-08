def authenticate(account):
    print("\n========== ATM LOGIN ==========")

    for attempt in range(3):
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == account.pin:
            print("\nLogin successful!")
            print("Welcome,", account.name)
            return True

        print("Incorrect PIN!")

        remaining = 2 - attempt
        if remaining > 0:
            print("Attempts remaining:", remaining)

    print("\nToo many incorrect attempts. Account access denied.")
    return False


def change_pin(account):
    current_pin = input("Enter your current PIN: ")

    if current_pin != account.pin:
        return "Incorrect current PIN."

    new_pin = input("Enter your new 4-digit PIN: ")

    if len(new_pin) != 4 or not new_pin.isdigit():
        return "PIN must contain exactly 4 digits."

    confirm_pin = input("Confirm your new PIN: ")

    if new_pin != confirm_pin:
        return "PIN confirmation does not match."

    account.pin = new_pin

    return "PIN changed successfully!"