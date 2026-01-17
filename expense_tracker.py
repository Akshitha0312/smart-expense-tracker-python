# Smart Expense Tracker - Core Python

FILE_NAME = "expenses.txt"

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Travel/etc): ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a") as f:
        f.write(date + "," + category + "," + str(amount) + "\n")

    print("Expense added successfully\n")

def view_expenses():
    try:
        with open(FILE_NAME, "r") as f:
            data = f.readlines()
            if not data:
                print("No expenses found\n")
                return

            for line in data:
                date, category, amount = line.strip().split(",")
                print("Date:", date, "| Category:", category, "| Amount:", amount)
            print()
    except FileNotFoundError:
        print("No expense file found\n")

def total_expense():
    total = 0
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                total += float(line.strip().split(",")[2])
        print("Total Expense:", total, "\n")
    except FileNotFoundError:
        print("No expense file found\n")

def category_expense():
    cat = input("Enter category to calculate: ")
    total = 0
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                date, category, amount = line.strip().split(",")
                if category.lower() == cat.lower():
                    total += float(amount)
        print("Total expense for", cat, ":", total, "\n")
    except FileNotFoundError:
        print("No expense file found\n")

def main():
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category-wise Expense")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_expense()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice\n")

main()
