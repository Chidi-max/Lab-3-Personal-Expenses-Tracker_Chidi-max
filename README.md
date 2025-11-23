# Personal Expense Tracker – Python CLI Application

Welcome to the **Personal Expense Tracker**, a simple and practical command-line tool built in Python to help you manage your daily spending. This project was created for the **African Leadership University (ALU) Individual Coding Lab** as part of the course _Introduction to Python Programming and Databases_.

The goal of this project is to develop a real-world application that uses file handling, user input validation, basic data storage, and a companion shell script for organization and automation.

---

#What This Project Does
This Expense Tracker allows you to:

- Record a new expense with the **date**, **item name**, and **amount spent**
- View all previously saved expenses
- Search for expenses by **item name** or **amount**
- Export all expenses into a clean, readable `.txt` file
- Use a shell script to **archive** expense files and keep your workspace organized
- Store everything locally in simple text files — no database needed

It’s designed to be easy, lightweight, and beginner-friendly.

---

#Features Breakdown

#Python Script – `expense_tracker.py`

- Interactive menu system that’s simple to navigate
- Add new expenses with automatic input validation
- View all your expenses at any time
- Search your history by item name or amount
- Export your entire expense list into `expenses_export.txt`
- Data is saved in `expenses.txt` for long-term storage

#Shell Script – `archive_expenses.sh`

- Automatically creates an `archives/` folder if it doesn’t exist
- Moves expense files into the archive for organization
- Logs every archive action with a timestamp
- Allows you to search archived files by date format (`YYYY-MM-DD`)

This ensures your workspace stays clean, especially after weeks of recording expenses.

---

#Project Structure
.
├── expense_tracker.py
├── archive_expenses.sh
├── expenses.txt
├── balance.txt
├── README.md
└── archives/
├── expenses_YYYY-MM-DD.txt
└── archive_log.txt

---

#How to Run the Project

#Run the Python Expense Tracker
To start the main application, simply run:

```bash
python expense_tracker.py
```
