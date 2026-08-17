"""
Expense Tracker
---------------
A simple command-line expense tracker. Users create categories with a
monthly budget limit, log expenses under each category, and get an
alert as soon as they hit their limit. Data is stored locally in a
JSON file so it persists between runs.
"""

import json

DATA_FILE = "data.json"


def load_data():
    """Read and return all saved data from the JSON file as a dict."""
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_data(data):
    """Write the given dict back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def get_valid_int(prompt):
    """Keep asking until the user enters a valid whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


def show_categories(data):
    """Print every category with its monthly limit, numbered for readability."""
    for i, category in enumerate(data):
        limit = data[category]["limit"]
        print(f"{i + 1}. {category} - {limit}")


def add_category():
    """Create one or more categories, each with its own monthly budget limit."""
    data = load_data()
    while True:
        name = input("Enter the category name (or 0 to finish): ")
        name = name.lower()
        if name == "0":
            break

        if name in data:
            confirm = input(f"'{name}' already exists and has expenses saved. Overwrite and lose them? (yes/no): ")
            if confirm.lower() != "yes":
                continue

        limit = get_valid_int(f"Enter the monthly limit for {name}: ")
        data[name] = {"limit": limit, "Expense": []}

    save_data(data)


def add_expense():
    """Log a new expense under an existing category."""
    data = load_data()
    show_categories(data)

    categories = list(data.keys())
    choice = get_valid_int("Enter the number of the category this expense is for (or 0 to cancel): ")
    if choice == 0:
        return
    if not (1 <= choice <= len(categories)):
        print("That number isn't in the list.")
        return
    cat = categories[choice - 1]

    while True:
        name = input("Enter the expense name (or 0 to finish): ")
        name = name.lower()
        if name == "0":
            break

        price = get_valid_int(f"Enter the price for {name}: ")
        expense_entry = {"Expense": name, "Price": price}
        data[cat]["Expense"].append(expense_entry)

        # Real-time budget check right after every new expense
        total = 0
        for expense in data[cat]["Expense"]:
            total += expense["Price"]

        limit = data[cat]["limit"]
        print(f"Total spent on {cat}: {total} / Limit: {limit}")
        if total >= limit:
            print(f"⚠️ Warning: You've reached or exceeded your budget for {cat}!")

    save_data(data)


def check_budget():
    """Show how much of a category's budget has been used so far."""
    data = load_data()

    while True:
        show_categories(data)
        categories = list(data.keys())
        choice = get_valid_int("Enter the number of the category to check the budget (or 0 to finish): ")
        if choice == 0:
            break
        if not (1 <= choice <= len(categories)):
            print("That number isn't in the list.")
            continue
        cat = categories[choice - 1]

        total = 0
        for expense in data[cat]["Expense"]:
            total += expense["Price"]

        limit = data[cat]["limit"]
        print(f"Total spent on {cat} : {total} / Limit : {limit}")
        if total >= limit:
            print(f"⚠️ Warning: You've reached or exceeded your budget for {cat}!")
        else:
            print(f"You have {limit - total} left for {cat}.")

    save_data(data)


def monthly_summary():
    """Print total spending per category, plus a grand total across all categories."""
    data = load_data()
    grand_total = 0

    for category in data:
        total = 0
        for expense in data[category]["Expense"]:
            total += expense["Price"]

        limit = data[category]["limit"]
        print(f"{category}: spent {total} / limit {limit}")
        grand_total += total

    print(f"\nTotal spent this month across all categories: {grand_total}")


def edit_expense():
    """Edit the name and/or price of a single existing expense entry."""
    data = load_data()
    show_categories(data)

    categories = list(data.keys())
    cat_choice = get_valid_int("Enter the number of the category which you want to edit (or 0 to cancel): ")
    if cat_choice == 0:
        return
    if not (1 <= cat_choice <= len(categories)):
        print("That number isn't in the list.")
        return
    cat = categories[cat_choice - 1]

    expenses = data[cat]["Expense"]
    if not expenses:
        print(f"No expenses yet in '{cat}'.")
        return

    for i, expense in enumerate(expenses):
        print(f"{i + 1}. {expense['Expense']} - {expense['Price']}")

    choice = get_valid_int("Enter the number of the expense you want to edit (or 0 to cancel): ")
    if choice == 0:
        return
    if not (1 <= choice <= len(expenses)):
        print("That number isn't in the list.")
        return
    real_index = choice - 1

    new_name = input("Enter the new expense name (or press Enter to keep it the same): ")
    new_name = new_name.lower()
    if new_name != "":
        data[cat]["Expense"][real_index]["Expense"] = new_name

    new_price_input = input("Enter the new price (or press Enter to keep it the same): ")
    if new_price_input != "":
        try:
            data[cat]["Expense"][real_index]["Price"] = int(new_price_input)
        except ValueError:
            print("Invalid number - price left unchanged.")

    save_data(data)
    print("Expense updated successfully!")


def main_menu():
    """Show the main menu in a loop until the user chooses to exit."""
    while True:
        a = get_valid_int(
            "The following is the menu: \n1: Add category\n2: Add expense\n3: Check budget\n"
            "4: Monthly summary\n5: Edit the expense\nChoose the number (or '0' to finish): "
        )
        if a == 0:
            break
        if a == 1:
            add_category()
        elif a == 2:
            add_expense()
        elif a == 3:
            check_budget()
        elif a == 4:
            monthly_summary()
        elif a == 5:
            edit_expense()
        else:
            print("Enter from the above menu!")


if __name__ == "__main__":
    main_menu()