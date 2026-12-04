import json

import os

print("JSON file location:", os.path.abspath("Expenses.json"))
from datetime import datetime

def load_expenses_from_json():
    try:
        with open("Expenses.json", "r") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            else:
                return []
    except FileNotFoundError:
        return []

expenses = load_expenses_from_json()

# Current date and time
def get_current_datetime():
    return datetime.now().strftime("%d-%m-%Y %I:%M %p")


# Amount validation
def amount_valid():
    while True:
        try:
            amount = float(input("Enter your amount: "))

            if amount > 0:
                return amount
            else:
                print("Amount must be greater than zero. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Text validation
def category_valid(message):
    while True:
        value = input(message).strip()

        if value:
            return value
        else:
            print("Input cannot be empty. Please try again.")


# Integer and range validation
def valid_integer(message, min_value, max_value):
    while True:
        try:
            value = int(input(message))

            if min_value <= value <= max_value:
                return value
            else:
                print(f"Input must be between {min_value} and {max_value}. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid integer.")

#save Expemses to JSON file
def save_expenses_to_json():
    with open("Expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

# Add Expense
def add_expenses():
    print("\n--- Add Expense ---")

    amount = amount_valid()
    category = category_valid("Enter your category: ")
    description = category_valid("Enter your description: ")
    date = get_current_datetime()

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    save_expenses_to_json()
    print("Expense added successfully.")


# View Expenses
def view_expenses():
    print("\n--- View Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses):
        print(f"\nIndex: {index}")
        print(f"Amount: {expense['amount']}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")


# Calculate Totals
def calculator():
    print("\n--- Calculator ---")

    if not expenses:
        print("No expenses found.")
        return

    total = 0
    category_totals = {}

    for expense in expenses:
        amount = expense['amount']
        category = expense['category']

        total += amount

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\n--- Total Expenses ---")
    print(f"Total Expenses: {total}")

    print("\n--- Expenses by Category ---")

    for category, amount in category_totals.items():
        print(f"{category}: {amount}")


# Delete Expense
def delete_expenses():
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses to delete.")
        return

    for index, expense in enumerate(expenses):
        print(f"Index: {index}")
        print(f"Amount: {expense['amount']}")
        print(f"Category: {expense['category']}\n")

    delchoice = valid_integer(
        "Enter the index of the expense to delete: ",
        0,
        len(expenses) - 1
    )

    expenses.pop(delchoice)
    save_expenses_to_json()
print("Expense deleted successfully.")


# Update Expense
def update_expenses():
    print("\n--- Update Expenses ---")

    if not expenses:
        print("No expenses to update.")
        return

    print("--- Current Expenses ---")

    for index, expense in enumerate(expenses):
        print(f"\nIndex: {index}")
        print(f"Amount: {expense['amount']}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")

    print("\nWhich domain do you want to update?")
    print("1. Amount")
    print("2. Category")
    print("3. Description")

    domain = valid_integer("Enter your choice (1-3): ", 1, 3)

    choise = valid_integer("Enter the index of the expense you want to update: ",0,len(expenses) - 1
    )

    if domain == 1:
        new_amount = amount_valid()
        expenses[choise]['amount'] = new_amount

    elif domain == 2:
        new_category = category_valid("Enter your new category: ")
        expenses[choise]['category'] = new_category

    elif domain == 3:
        new_description = category_valid("Enter your new description: ")
        expenses[choise]['description'] = new_description

    save_expenses_to_json()
    print("Expense updated successfully.")


# Main Menu
while True:
    print("\n--- Expenses Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Totals")
    print("4. Delete Expense")
    print("5. Update Expense")
    print("6. Exit")

    choice = valid_integer("Enter your choice (1-6): ", 1, 6)

    if choice == 1:
        add_expenses()

    elif choice == 2:
        view_expenses()

    elif choice == 3:
        calculator()

    elif choice == 4:
        delete_expenses()

    elif choice == 5:
        update_expenses()

    elif choice == 6:
        print("Thank you for using Expense Tracker!")
        break
