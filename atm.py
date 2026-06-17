# Simple ATM Program

balance = 10000
pin = "1234"

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == pin:
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Balance:", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            balance += amount
            print("Deposit successful.")
            print("New Balance:", balance)

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal successful.")
                print("Remaining Balance:", balance)
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid option.")
else:
    print("Incorrect PIN.")