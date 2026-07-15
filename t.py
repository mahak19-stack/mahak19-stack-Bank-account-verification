#password checker
password = 1234

user_password = int(input("Enter ATM Password: "))

if user_password == password:

    balance = 5000

    while True:
        print("\n1.Deposit")
        print("2.Withdraw")
        print("3.Balance")
        print("4.Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            balance += int(input("Deposit amount: "))
            print("Balance =", balance)

        elif choice == 2:
            amount = int(input("Withdraw amount: "))
            if amount <= balance:
                balance -= amount
                print("Balance =", balance)
            else:
                print("Insufficient Balance")

        elif choice == 3:
            print("Balance =", balance)

        elif choice == 4:
            print("Thank You")
            break

        else:
            print("Invalid Choice")

else:
    print("Incorrect Password. Access Denied.")
    