import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    description = input("Enter expense description: ").strip()
    if not description:
        print("❌ Description cannot be empty.\n")
        return

    raw_amount = input("Enter amount (₹): ").strip()
    try:
        amount = float(raw_amount)
        if amount <= 0:
            print("❌ Amount must be positive.\n")
            return
    except ValueError:
        print("❌ Please enter a valid number.\n")
        return

    categories = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"]
    print("\nCategories:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")

    cat_choice = input("Choose category (1-6): ").strip()
    if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
        category = categories[int(cat_choice) - 1]
    else:
        category = "Other"

    expense = {
        "description": description,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Expense added: {description} — ₹{amount:.2f} [{category}]\n")


def view_expenses(expenses):
    if not expenses:
        print("\n📊 No expenses recorded yet.\n")
        return

    print("\n" + "=" * 60)
    print(" 📊  EXPENSE LOG")
    print("=" * 60)
    print(f"  {'#':<4} {'Date':<18} {'Category':<15} {'Amount':>10}  Description")
    print("-" * 60)

    total = 0
    for i, exp in enumerate(expenses, 1):
        print(f"  {i:<4} {exp['date']:<18} {exp['category']:<15} ₹{exp['amount']:>9.2f}  {exp['description']}")
        total += exp["amount"]

    print("-" * 60)
    print(f"  {'TOTAL':<37} ₹{total:>9.2f}")
    print("=" * 60 + "\n")


def view_summary(expenses):
    if not expenses:
        print("\n📊 No expenses to summarize.\n")
        return

    print("\n" + "=" * 40)
    print(" 📊  EXPENSE SUMMARY BY CATEGORY")
    print("=" * 40)

    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    grand_total = sum(category_totals.values())

    for cat, total in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (total / grand_total) * 100
        bar = "█" * int(percentage // 5)
        print(f"  {cat:<15} ₹{total:>9.2f}  ({percentage:>5.1f}%)  {bar}")

    print("-" * 40)
    print(f"  {'TOTAL':<15} ₹{grand_total:>9.2f}")
    print("=" * 40 + "\n")


def delete_expense(expenses):
    if not expenses:
        print("❌ No expenses to delete.\n")
        return

    view_expenses(expenses)
    raw = input("Enter expense number to delete: ").strip()

    if not raw.isdigit():
        print("❌ Please enter a valid number.\n")
        return

    index = int(raw) - 1
    if index < 0 or index >= len(expenses):
        print("❌ Invalid expense number.\n")
        return

    removed = expenses.pop(index)
    save_expenses(expenses)
    print(f"🗑️  Deleted: {removed['description']} — ₹{removed['amount']:.2f}\n")


def main():
    print("=" * 50)
    print(" DecodeLabs — Expense Tracker")
    print("=" * 50)

    expenses = load_expenses()

    while True:
        print("  1. Add Expense")
        print("  2. View All Expenses")
        print("  3. View Summary by Category")
        print("  4. Delete Expense")
        print("  5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("\n👋 Goodbye!\n")
            break
        else:
            print("❌ Invalid option. Try again.\n")


if __name__ == "__main__":
    main()
