# Expense Tracker

**Task 2 — DecodeLabs Industrial Training Kit**

A command-line expense tracker with category-based summaries and persistent JSON storage.

## Features

- Add, view, and delete expenses
- 6 built-in categories (Food, Transport, Shopping, Bills, Entertainment, Other)
- Category-wise summary with percentage breakdown and visual bar chart
- Persistent storage using JSON file
- Automatic date/time stamping

## Requirements

- Python 3.6+
- No external dependencies

## Usage

```bash
python expense_tracker.py
```

### Example

```
==================================================
 DecodeLabs — Expense Tracker
==================================================
  1. Add Expense
  2. View All Expenses
  3. View Summary by Category
  4. Delete Expense
  5. Exit

Choose an option (1-5): 1
Enter expense description: Coffee
Enter amount (₹): 150
Categories:
  1. Food
  2. Transport
  3. Shopping
  4. Bills
  5. Entertainment
  6. Other
Choose category (1-6): 1
✅ Expense added: Coffee — ₹150.00 [Food]
```
