# Expenses Tracker

expensesList = []

print("Welcome to Expenses Tracker")

while True:
    print("\n===== MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Please enter your choice: "))

    # 1. Add Expense
    if choice == "1":

        date = input("Enter date: ")
        category = input("Enter category:(food,Travel,Makeup,Books) ")
        description = input("Enter more details: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)

        print("Done! Expense added successfully.")

    # 2. View All Expenses
    elif choice == "2":

        if len(expensesList) == 0:
            print("No expenses added.")
        else:
            print("\n=== All Expenses ===")

            count = 1

            for eachKharcha in expensesList:
                print(
                    f"Expense {count} -> "
                    f"{eachKharcha['date']}, "
                    f"{eachKharcha['category']}, "
                    f"{eachKharcha['description']}, "
                    f"₹{eachKharcha['amount']}"
                )

                count = count + 1

    # 3. View Total Expense
    elif choice == "3":

        total = 0

        for eachKharcha in expensesList:
            total = total + eachKharcha["amount"]

        print("\nTotal Expenses =", total)

    # 4. Exit
    elif choice == "4":

        print("Thank You!")
        break

    else:
        print("Invalid Choice. Please try again.")