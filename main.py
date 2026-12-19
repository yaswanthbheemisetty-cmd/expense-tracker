from expenses import (
    load_expenses,
    add_expense,
    view_expenses,
    calculate_total,
    filter_by_category
)

def main():
    expenses = load_expenses()

    while True:
        choice = input("""
        ===== EXPENSE TRACKER =====

        1. Add Expense
        2. View Expenses
        3. View Total Spending
        4.filter category
        5. Exit

        Enter your choice: """)

        if choice == "1":
            expenses = add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            calculate_total(expenses)

        elif choice == "4":
            filter_by_category(expenses)


        elif choice == "5":
            print("Exiting Expense Tracker...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
