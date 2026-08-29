import argparse
import sys
import json
import os
from datetime import datetime

filename = "expense.json"


def load_expenses():
    """Load expenses from the JSON file, or return an empty list if
    the file doesn't exist / can't be read."""
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if data else []
    except (json.JSONDecodeError, OSError):
        print("Could not read expense file, starting fresh")
        return []


def save_expenses(data):
    """Write the full expense list back to the JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def add_expense(args):
    try:
        data = load_expenses()

        expense_id = (max(e["id"] for e in data) + 1) if data else 1

        expense = {
            "id": expense_id,
            "description": args.description,
            "amount": args.amount,
            "date": datetime.now().isoformat(timespec="seconds"),
        }

        data.append(expense)
        save_expenses(data)
        print(f"Expense added successfully (ID: {expense_id})")
    except OSError:
        print("Could not save expense")
        sys.exit(1)


def list_expenses(args):
    data = load_expenses()

    if not data:
        print("No expenses found")
        return

    print("Listing expenses")
    for expense in data:
        print(
            expense["id"],
            expense["date"],
            expense["description"],
            expense["amount"],
        )


def delete_expenses(args):
    data = load_expenses()

    remaining = [e for e in data if e["id"] != args.id]

    if len(remaining) == len(data):
        print(f"No expense found with ID: {args.id}")
        return

    save_expenses(remaining)
    print(f"Deleted expense with ID: {args.id}")


def summary(args):
    data = load_expenses()

    if args.month:
        filtered = [
            e for e in data
            if datetime.fromisoformat(e["date"]).month == args.month
        ]
        total = sum(e["amount"] for e in filtered)
        print(f"Showing summary for month {args.month}")
        print(f"Total expenses: ${total:.2f}")
    else:
        total = sum(e["amount"] for e in data)
        print("Showing total summary")
        print(f"Total expenses: ${total:.2f}")


parser = argparse.ArgumentParser(
    prog="expense-tracker", description="A simple CLI expense tracker"
)

subparser = parser.add_subparsers(dest="command", required=True)

add_parser = subparser.add_parser("add", help="Add a new expense")
add_parser.add_argument("--description", required=True, help="Description of expense")
add_parser.add_argument("--amount", required=True, help="Amount of expense", type=float)
add_parser.set_defaults(func=add_expense)

list_parser = subparser.add_parser("list", help="List all expenses")
list_parser.set_defaults(func=list_expenses)

delete_parser = subparser.add_parser("delete", help="delete an expense")
delete_parser.add_argument("--id", required=True, type=int, help="ID of the expense to be deleted")
delete_parser.set_defaults(func=delete_expenses)

summary_parser = subparser.add_parser("summary", help="Show summary of all expenses")
summary_parser.add_argument("--month", required=False, type=int, help="Show the summary of a specific month")
summary_parser.set_defaults(func=summary)

args = parser.parse_args()
args.func(args)