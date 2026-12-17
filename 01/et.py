class user:
    id = 0
    name = ""
    password = ""

class Expenses:
    id = 0
    title = ""
    category = ""
    description = ""
    amount = 0.0

users = []
expenses = []

no_of_attempts = 0   
logged_in = False

def ExpenseTracker(username):
    print(f"\nWelcome {username} to the Expense Tracker!")
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expenses")
    print("4. Filter Expenses by Category")
    print("5. Update Expense")
    print("6. Delete Expense")
    print("7. View Expense Summary")
    print("8. Exit")

    first_choice = True
    while True:
        if first_choice:
            choice = input("Enter your choice (1-8): ").strip()
            first_choice = False
        else:
            choice = input("What would you like to do next? (1-8): ").strip()

        if choice == "1":
            try:
                title, category, description, amount = [
                    value.strip()
                    for value in input(
                        "Enter title, category, description, amount: "
                    ).split(",", 3)
                ]
                new_expense = Expenses()
                new_expense.id = len(expenses) + 1
                new_expense.title = title
                new_expense.category = category
                new_expense.description = description
                new_expense.amount = float(amount)
                expenses.append(new_expense)
                print("Expense added successfully!")
            except (ValueError, IndexError):
                print("Invalid expense. Use: title, category, description, amount")

        elif choice == "2":
            print("Here are all your expenses:")
            for expense in expenses:
                print(
                    f"ID: {expense.id}, Title: {expense.title}, "
                    f"Category: {expense.category}, "
                    f"Description: {expense.description}, "
                    f"Amount: {expense.amount}"
                )
        elif choice == "3":
            print("This is your total expense")
            amountSum = sum(exp.amount for exp in expenses)
            print(f"Total Expense: {amountSum}")
        elif choice == "4":
            cate = input("Enter a category: ")
            for exp in expenses:
                if (exp.category == cate):
                    print(f"For {cate}: {exp}")
        elif choice == "8":
            print("Exiting Expense Tracker.")
            break

        else:
            print("Invalid choice.")

while not logged_in:
    print("Please Login to continue")
    login_name = input("Enter your name: ")
    login_password = input("Enter your password: ")

    # Check if the login credentials are valid
    for u in users:
        if u.name == login_name and u.password == login_password:
            print("Login successful!")
            ExpenseTracker(u.name)
            logged_in = True
            break
    else:
        print("Invalid login credentials. Please try again.")
        no_of_attempts += 1
        if no_of_attempts >= 1:
            signup_choice = input("Do you want to sign up? (yes/no): ")
            if signup_choice.lower() == "yes":
                new_user = user()
                new_user.name = input("Enter your name: ")
                new_user.password = input("Enter your password: ")
                users.append(new_user)
                print("Sign up successful! You can now log in.")
            if signup_choice.lower() == "no":
                no_of_attempts += 1
                if no_of_attempts >= 3:
                    print("Exiting the program.")
                    break
        continue


