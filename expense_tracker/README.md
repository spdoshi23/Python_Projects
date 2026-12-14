# Personal Expense Tracker

A menu-driven Python command-line application for logging and analyzing daily expenses, featuring pre-loaded sample data, total and category-wise spending summaries, highest-expense detection, and unique category tracking.

Built with pure Python using no external dependencies.

## Features

1. **Add an Expense**
   - Prompts for an expense name, integer amount, and category, then appends the entry to the expense list.
2. **View All Expenses**
   - Displays every recorded expense in a numbered `Name | Amount | Category` format.
3. **View Total Spending**
   - Calculates and prints the cumulative total spent across all recorded expenses.
4. **View Category-wise Spending**
   - Breaks down total spending across five core categories: `Food`, `Transport`, `Education`, `Entertainment`, and `Shopping`.
5. **Find Highest Expense**
   - Scans all entries and displays the single largest expense along with its name, amount, and category.
6. **View All Categories**
   - Uses a Python `set` to extract and display all unique categories currently in the tracker.
7. **Pre-loaded Sample Data**
   - Starts with 15 sample student expenses so you can test all reporting options immediately.

## Requirements

- Python 3.x (Standard Library only — no third-party packages required)

## Setup & Usage

1. **Clone the repository and navigate to the project folder:**
   ```bash
   git clone [https://github.com/spdoshi23/python_projects.git](https://github.com/spdoshi23/python_projects.git)
   cd python_projects/Expense_Tracker
   ```
   *(Adjust the folder name if your directory is named differently.)*

2. **Run the script:**
   ```bash
   python expense_tracker.py
   ```
   *(Replace `expense_tracker.py` with your actual filename if different.)*

## Sample Menu

```text
====================================
PERSONAL EXPENSE TRACKER
====================================

1. Add an Expense
2. View All Expenses
3. View Total Spending
4. View Category-wise Spending
5. Find Highest Expense
6. View All Categories
7. Exit

Choose option:
```

## Notes

- Expenses are stored in memory as a list of dictionaries, so newly added entries persist only for the current session and reset when the program restarts.
- Option 4 tracks totals for the five predefined categories (`Food`, `Transport`, `Education`, `Entertainment`, and `Shopping`), while Option 6 dynamically lists any new custom categories you add.

## Author

**Shubham Doshi** — [@spdoshi23](https://github.com/spdoshi23)