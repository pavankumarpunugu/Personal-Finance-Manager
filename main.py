import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


# ------------ Utility Functions ------------
def load_expenses():
    """Load expenses from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    """Save expenses into JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)


# ------------ Core Features ------------
def add_expense():
    """Add a new expense entry."""
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, Bills, Other): ")
    date = datetime.now().strftime("%Y-%m-%d")

    expenses = load_expenses()
    expenses.append({
        "description": description,
        "amount": amount,
        "category": category,
        "date": date
    })

    save_expenses(expenses)
    print("\nExpense added successfully!")


def list_expenses():
    """List all stored expenses."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n------ All Expenses ------")
    for idx, e in enumerate(expenses, start=1):
        print(f"{idx}. {e['description']} - ₹{e['amount']} ({e['category']} on {e['date']})")


def delete_expense():
    """Delete an expense by index."""
    expenses = load_expenses()
    list_expenses()

    try:
        idx = int(input("\nEnter expense number to delete: ")) - 1
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"Deleted: {removed['description']} - ₹{removed['amount']}")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")


def search_expenses():
    """Search expenses by keyword."""
    keyword = input("Enter keyword to search: ").lower()
    expenses = load_expenses()

    results = [e for e in expenses if keyword in e['description'].lower()]

    print("\n------ Search Results ------")
    for e in results:
        print(f"{e['description']} - ₹{e['amount']} ({e['category']})")
    if not results:
        print("No matching expenses found.")


def monthly_total():
    """Calculate total spending for the current month."""
    month = datetime.now().strftime("%Y-%m")
    expenses = load_expenses()

    total = sum(e["amount"] for e in expenses if e["date"].startswith(month))

    print(f"\nTotal expenses for {month}: ₹{total}")


# ------------ Menu System ------------
def menu():
    while True:
        print("\n====== Personal Finance Manager ======")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Search Expenses")
        print("4. Delete Expense")
        print("5. Monthly Total")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            monthly_total()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    menu()
