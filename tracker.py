# Project:      Expense Tracker (Installment 7: Every Job a Function)
# Author:       Daniel Ezra C. Galopo
# Description:  Modular expense tracker with CSV persistence, input cleaning, and error handling.


def print_banner():
    """Display the program title banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER\n\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu options."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit\n")


def print_footer(name):
    """Display the goodbye message and program footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Daniel Ezra C. Galopo | Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user enters a valid number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount from subtotal and tax percent."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size feedback message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                expenses.append({
                    "item": parts[0].strip(),
                    "amount": float(parts[1]),
                    "category": parts[2].strip()
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Write all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Prompt for a new expense, append it to expenses, print its size message, and save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Display all recorded expenses as a numbered list."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"{number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Display the expense count, totals, and budget verdict."""
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")
    if over_budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > (0.9 * budget):
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Run the Expense Tracker program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()