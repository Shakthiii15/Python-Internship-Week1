import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

# Load expenses from CSV file
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append(row)

    return expenses


# Save expenses to CSV file
def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:

        fields = ["date", "category", "amount"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(expenses)


# Add new expense
def add_expense(expenses):

    date = input("Enter date (YYYY-MM-DD): ")
    
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter category: ")

        expense = {
            "date": date,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        save_expenses(expenses)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# View all expenses
def view_expenses(expenses):

    print("\n===== ALL EXPENSES =====")

    if not expenses:
        print("No expenses found!")
        return

    for expense in expenses:
        print(
            expense["date"],
            expense["category"],
            "Rs.", expense["amount"]
        )


# Category-wise spending
def category_summary(expenses):

    category_total = defaultdict(float)

    for expense in expenses:
        category_total[expense["category"]] += float(
            expense["amount"]
        )

    print("\n===== CATEGORY SUMMARY =====")

    for category, total in category_total.items():
        print(category, ": Rs.", total)


# Monthly summary
def monthly_summary(expenses):

    if not expenses:
        print("No expenses available!")
        return

    total = sum(float(e["amount"]) for e in expenses)

    highest_category = defaultdict(float)

    for expense in expenses:
        highest_category[expense["category"]] += float(
            expense["amount"]
        )

    highest = max(highest_category, key=highest_category.get)

    unique_days = len(set(e["date"] for e in expenses))

    average = total / unique_days

    print("\n===== MONTHLY SUMMARY =====")
    print("Total Spent: Rs.", total)
    print("Highest Spending Category:", highest)
    print("Average Spending Per Day: Rs.", round(average, 2))


# Main program
expenses = load_expenses()

# Add sample expenses if file is empty
if not expenses:

    sample_data = [
        ("2026-12-01", "Food", 150),
        ("2026-12-02", "Travel", 100),
        ("2026-12-03", "Shopping", 500),
        ("2026-12-04", "Food", 200),
        ("2026-12-05", "Education", 300),
        ("2026-12-06", "Travel", 80),
        ("2026-12-07", "Food", 120),
        ("2026-12-08", "Shopping", 400),
        ("2026-12-09", "Education", 250),
        ("2026-12-10", "Food", 180),
        ("2026-12-11", "Travel", 90),
        ("2026-12-12", "Shopping", 350),
        ("2026-12-13", "Food", 220),
        ("2026-12-14", "Education", 150),
        ("2026-12-15", "Travel", 110)
    ]

    for date, category, amount in sample_data:
        expenses.append({
            "date": date,
            "category": category,
            "amount": amount
        })

    save_expenses(expenses)


while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        category_summary(expenses)

    elif choice == "4":
        monthly_summary(expenses)

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
