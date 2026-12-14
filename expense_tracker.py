import csv
from datetime import datetime
expenses = []

def is_valid_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    if not is_valid_date(date):
        print("Invalid date! Use YYYY-MM-DD format.")
        return

    category = input("Enter category (Food / Travel / Shopping / etc): ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Enter a number.")
        return

    if amount <= 0:
        print("Amount must be positive!")
        return

    expense = {"date": date, "category": category, "amount": amount}
    expenses.append(expense)
    print("Expense added:", expense)

def show_total_by_category():
    totals = {}
    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0) + e["amount"]

    print("\n--- Total by Category ---")
    for cat, total in totals.items():
        print(f"{cat}: {total}")

def save_to_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)
    print("Saved to expenses.csv")

# Main
while True:
    print("\n1. Add Expense")
    print("2. Show Total by Category")
    print("3. Save & Exit")
    choice = input("Choose (1/2/3): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_total_by_category()
    elif choice == "3":
        save_to_csv()
        show_total_by_category()
        break
    else:
        print("Invalid choice!")
