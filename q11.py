#Simple ATM

balance = 10000
history = []

while True:

    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        amount = float(input("Enter deposit amount: "))

        balance = balance + amount

        history.append(("Deposit", amount))

        print("Amount deposited successfully")
        print("New Balance:", balance)

    elif choice == "2":

        amount = float(input("Enter withdrawal amount: "))

        if amount > balance:
            print("Insufficient balance")

        else:
            balance = balance - amount

            history.append(("Withdraw", amount))

            print("Amount withdrawn successfully")
            print("New Balance:", balance)

    elif choice == "3":

        print("Current Balance:", balance)

    elif choice == "4":

        print("Transaction History:")

        for transaction in history:
            print(transaction)

        print("Thank you!")
        break

    else:
        print("Invalid choice")
