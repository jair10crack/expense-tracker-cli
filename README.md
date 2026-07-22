# Expense Tracker CLI

A small command-line expense tracker written in pure Python (standard library only, no external dependencies).

## Features

- Add expenses with category, amount and an optional note
- List all recorded expenses
- Show totals grouped by category
- Data is stored locally in `expenses.csv` (created automatically on first run)

## Requirements

- Python 3.8+

## Usage

```bash
# Add an expense
python expense_tracker.py add Food 12.50 lunch

# List all expenses
python expense_tracker.py list

# Show totals by category
python expense_tracker.py totals
```

## Example output

```
$ python expense_tracker.py add Food 12.50 lunch
Added: Food - 12.50

$ python expense_tracker.py totals
Totals by category:
  Food            12.50
```

## Tech stack

- Python 3 (standard library: `csv`, `os`, `sys`, `datetime`)

## Author

Jair Andres Lagos Pereira - Systems Engineering student, Universidad Industrial de Santander.
