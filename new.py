accounts = []

# Create Account
def create_account():

    name = input("Enter Name: ")
    balance = int(input("Enter Starting Balance: "))

    account = [name, balance]

    accounts.append(account)

    print("Account Created Successfully\n")


# Deposit Money
def deposit_money():

    name = input("Enter Name: ")

    for account in accounts:

        if account[0] == name:

            amount = int(input("Enter Deposit Amount: "))

            if amount <= 0:
                print("Deposit amount must be positive\n")
                return

            account[1] = account[1] + amount

            print("Money Deposited Successfully")
            print("Remaining Balance:", account[1], "\n")

            return

    print("Account Not Found\n")


# Withdraw Money
def withdraw_money():

    name = input("Enter Name: ")

    for account in accounts:

        if account[0] == name:

            amount = int(input("Enter Withdraw Amount: "))

            if amount <= 0:
                print("Withdraw amount must be positive\n")
                return

            if amount <= account[1]:

                account[1] = account[1] - amount

                print("Money Withdrawn Successfully")
                print("Remaining Balance:", account[1], "\n")

            else:

                print("Insufficient Balance")
                print("Current Balance:", account[1], "\n")

            return

    print("Account Not Found\n")


# Search Account
def search_account():

    name = input("Enter Name to Search: ")

    found = False

    for account in accounts:

        if account[0] == name:

            print("\nAccount Found")
            print("Name:", account[0])
            print("Balance:", account[1], "\n")

            found = True
            break

    if found == False:

        print("Account Not Found\n")


# Sort Accounts
def sort_accounts():

    n = len(accounts)

    for i in range(n):

        for j in range(0, n - i - 1):

            if accounts[j][1] > accounts[j + 1][1]:

                temp = accounts[j]
                accounts[j] = accounts[j + 1]
                accounts[j + 1] = temp

    print("Accounts Sorted By Balance\n")


# Display Accounts
def display_accounts():

    if len(accounts) == 0:

        print("No Accounts Available\n")

    else:

        print("\n----- Account Details -----")

        for account in accounts:

            print("Name:", account[0])
            print("Balance:", account[1])

            print("---------------------------")

        print()


# Main Program
while True:

    print("===== Bank Management System =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Search Account")
    print("5. Sort Accounts")
    print("6. Display Accounts")
    print("7. Exit")

    choice = input("Enter Choice: ")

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
        print("Program Ended")
        break

    else:
        print("Invalid Choice\n")
    
