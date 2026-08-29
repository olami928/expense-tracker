# Expense Tracker CLI

A simple command-line tool to track your expenses. Add, list, delete, and summarize expenses — all stored locally in a JSON file.

## Features

- Add an expense with a description and amount
- List all recorded expenses
- Delete an expense by ID
- View a summary of total expenses, or filter by month

## Requirements

- Python 3.7+

## Installation

No external dependencies — just clone or download the script.

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

## Usage

### Add an expense

```bash
python3 expense_tracker.py add --description "Coffee" --amount 3.5
```

Output:
```
Expense added successfully (ID: 1)
```

### List all expenses

```bash
python3 expense_tracker.py list
```

Output:
```
Listing expenses
1 2026-08-29T07:47:52 Coffee 3.5
2 2026-08-29T07:47:52 Lunch 12.0
```

### Delete an expense

```bash
python3 expense_tracker.py delete --id 1
```

Output:
```
Deleted expense with ID: 1
```

### View a summary

Total summary:
```bash
python3 expense_tracker.py summary
```

Summary for a specific month:
```bash
python3 expense_tracker.py summary --month 8
```

## Data storage

Expenses are stored in `expense.json` in the same directory as the script. The file is created automatically the first time you add an expense.

## Commands reference

| Command   | Flags                          | Description                          |
|-----------|---------------------------------|---------------------------------------|
| `add`     | `--description`, `--amount`     | Add a new expense                     |
| `list`    | —                                | List all expenses                     |
| `delete`  | `--id`                          | Delete an expense by ID               |
| `summary` | `--month` (optional)            | Show total or monthly expense summary |

## License

https://roadmap.sh/projects/expense-tracker

MIT
