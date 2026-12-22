import csv
from pathlib import Path
from decimal import Decimal, InvalidOperation

FILE_NAME = Path(__file__).with_name("transactions.csv")

transactions = []

def get_amount(message, allow_zero=False):
    while True:
        try:
            amount = Decimal(input(message))

            if not amount.is_finite():
                print("Enter a valid number.")
                continue

            if amount < 0 or (amount == 0 and not allow_zero):
                print("Enter a valid positive amount.")
                continue

            return amount.quantize(Decimal("0.01"))

        except InvalidOperation:
            print("Please enter a valid number.")

def save_transactions():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["type", "description", "amount"]
        )

        writer.writeheader()
        writer.writerows(transactions)

def load_transactions():
    if FILE_NAME.exists():
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = Decimal(row["amount"])
                transactions.append(row)

def calculate_balance():
    balance = Decimal("0.00")

    for transaction in transactions:
        if transaction["type"] in ("Opening", "Income"):
            balance += transaction["amount"]

        elif transaction["type"] == "Expense":
            balance -= transaction["amount"]

    return balance

def show_menu():
    print("\n===== MAIN MENU =====")
    print("1. Add income")
    print("2. Add expense")
    print("3. View balance")
    print("4. View transactions")
    print("5. Exit")

def add_income():
    description = input("Enter income description: ")
    income = get_amount("Enter income amount: ")

    transactions.append({
        "type": "Income",
        "description": description,
        "amount": income
    })

    save_transactions()
    print("Income added and saved successfully.")

def add_expense():
    description = input("Enter expense description: ")
    expense = get_amount("Enter expense amount: ")

    transactions.append({
        "type": "Expense",
        "description": description,
        "amount": expense
    })

    save_transactions()
    print("Expense recorded and saved successfully.")

def view_balance():
    balance = calculate_balance()
    print(f"Current balance: ${balance:.2f}")

def view_transactions():
    print("\n===== TRANSACTION HISTORY =====")

    for transaction in transactions:
        print(
            transaction["type"],
            "|",
            transaction["description"],
            "|",
            f"${transaction['amount']:.2f}"
        )

print("================================")
print("   PERSONAL FINANCE TRACKER")
print("================================")

load_transactions()

name = input("Enter your name: ")
print("Welcome,", name)

if len(transactions) == 0:
    balance = get_amount(
        "Enter your starting balance: ",
        allow_zero=True
    )

    transactions.append({
        "type": "Opening",
        "description": "Starting balance",
        "amount": balance
    })

    save_transactions()

else:
    print("Previous transactions loaded successfully.")

view_balance()

while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_balance()

    elif choice == "4":
        view_transactions()

    elif choice == "5":
        print("Thank you for using Finance Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")

