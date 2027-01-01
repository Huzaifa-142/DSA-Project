import os
import sys

accounts = []
line = "-" * 46
teal = green = red = reset = ""
if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
    if os.name != "nt" or "WT_SESSION" in os.environ or "ANSICON" in os.environ:
        teal, green, red, reset = "\033[96m", "\033[92m", "\033[91m", "\033[0m"


def heading(title):
    print(teal + "\n" + line)
    print(title.center(46))
    print(line + reset)


def find_account(name):
    for account in accounts:
        if account[0].lower() == name.lower():
            return account
    return None


def read_amount(prompt, minimum):
    try:
        amount = int(input(prompt))
    except ValueError:
        print(red + "Enter a whole number." + reset)
        return None
    if amount < minimum:
        print(red + f"Enter an amount of at least {minimum}." + reset)
        return None
    return amount


def create_account():
    name = input("Account name: ").strip()
    if not name:
        print(red + "Please enter a name." + reset)
        return
    if find_account(name) is not None:
        print(red + "That name is already in use." + reset)
        return
    balance = read_amount("Opening balance: ", 0)
    if balance is not None:
        accounts.append([name, balance])
        print(green + "Account created." + reset)


def select_account():
    account = find_account(input("Account name: ").strip())
    if account is None:
        print(red + "Account not found." + reset)
    return account


def deposit_money():
    account = select_account()
    if account is None:
        return
    amount = read_amount("Deposit amount: ", 1)
    if amount is not None:
        account[1] += amount
        print(green + f"Deposit complete. Balance: {account[1]:,}" + reset)


def withdraw_money():
    account = select_account()
    if account is None:
        return
    amount = read_amount("Withdrawal amount: ", 1)
    if amount is None:
        return
    if amount > account[1]:
        print(red + f"Insufficient funds. Balance: {account[1]:,}" + reset)
        return
    account[1] -= amount
    print(green + f"Withdrawal complete. Balance: {account[1]:,}" + reset)


def search_account():
    account = select_account()
    if account is not None:
        print(f"Name: {account[0]}\nBalance: {account[1]:,}")


def sort_accounts():
    # Bubble sort, from lowest to highest balance.
    for i in range(len(accounts)):
        for j in range(len(accounts) - i - 1):
            if accounts[j][1] > accounts[j + 1][1]:
                temp = accounts[j]
                accounts[j] = accounts[j + 1]
                accounts[j + 1] = temp
    display_accounts()


def display_accounts():
    if not accounts:
        print("No accounts yet.")
        return
    print(f"{'Account name':<28} {'Balance':>17}")
    print(line)
    for name, balance in accounts:
        print(f"{name:<28} {balance:>17,}")


def main():
    while True:
        heading("BANK MANAGEMENT SYSTEM")
        print("  1  Create account        4  Search account")
        print("  2  Deposit money         5  Sort by balance")
        print("  3  Withdraw money        6  All accounts")
        print(line)
        print(f"  Accounts: {len(accounts):<15} 7  Exit")
        choice = input("\nChoose an option: ").strip()
        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            search_account()
        elif choice == "5":
            sort_accounts()
        elif choice == "6":
            display_accounts()
        elif choice == "7":
            print("Session ended.")
            break
        else:
            print(red + "Choose a number from 1 to 7." + reset)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
