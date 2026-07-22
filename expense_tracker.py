"""
Expense Tracker CLI
--------------------
A small command-line tool to record and summarize personal expenses.
Stores data in a local expenses.csv file. No external dependencies.
"""

import csv
import os
import sys
from datetime import date

DATA_FILE = "expenses.csv"
FIELDNAMES = ["date", "category", "amount", "note"]


def ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def add_expense(category, amount, note=""):
    ensure_file()
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": date.today().isoformat(),
            "category": category,
            "amount": amount,
            "note": note,
        })
    print(f"Added: {category} - {amount}")


def list_expenses():
    ensure_file()
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    if not rows:
        print("No expenses recorded yet.")
        return
    for row in rows:
        print(f"{row['date']} | {row['category']:<15} | {row['amount']:>10} | {row['note']}")


def total_by_category():
    ensure_file()
    totals = {}
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            amount = float(row["amount"])
            totals[row["category"]] = totals.get(row["category"], 0) + amount
    if not totals:
        print("No expenses recorded yet.")
        return
    print("Totals by category:")
    for category, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {category:<15} {total:.2f}")


def print_help():
    print("Usage:")
    print("  python expense_tracker.py add <category> <amount> [note]")
    print("  python expense_tracker.py list")
    print("  python expense_tracker.py totals")


def main():
    args = sys.argv[1:]
    if not args:
        print_help()
        return

    command = args[0]

    if command == "add" and len(args) >= 3:
        category, amount = args[1], args[2]
        note = " ".join(args[3:]) if len(args) > 3 else ""
        add_expense(category, amount, note)
    elif command == "list":
        list_expenses()
    elif command == "totals":
        total_by_category()
    else:
        print_help()


if __name__ == "__main__":
    main()
