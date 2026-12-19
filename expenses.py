import csv
from pathlib import Path
from datetime import datetime

FILE_NAME = Path("expenses.csv")


def load_expenses():
    expenses = []

    if FILE_NAME.exists():
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    return expenses


def add_expense(expenses):
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid amount. Please try again.")

    category = input("Enter category: ")
    description = input("Enter description: ")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    file_exists = FILE_NAME.exists()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["amount", "category", "description", "date"]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(expense)

    expenses.append(expense)

    print("Expense added successfully!")

    return expenses


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
    else:
        for index, expense in enumerate(expenses, start=1):
            display_expense(expense, index)

def calculate_total(expenses):
    if not expenses:
        print("No expenses recorded yet.")

    else:
        total = sum(expense["amount"] for expense in expenses)
        print(f"Total Spending: ₹{total:.2f}")


def filter_by_category(expenses):
    user_category=input("enter the user categoty:").lower()
    found = False
    for expense in expenses:
        if expense["category"] == user_category:
            display_expense(expense)
            found=True

    if not found:
        print("No expenses found for this category.")
    

def display_expense(expense, index=None):
    if index is not None:
        print(f"\nExpense {index}")

    print(f"Amount: ₹{expense['amount']:.2f}")
    print(f"Category: {expense['category']}")
    print(f"Description: {expense['description']}")
    print(f"Date: {expense['date']}")
    print("-------------------------")