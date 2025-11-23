import os
import datetime

# Files
BALANCE_FILE = "balance.txt"

# Initialize balance if file does not exist
if not os.path.exists(BALANCE_FILE):
    with open(BALANCE_FILE, "w") as f:
        f.write("0.0")

# Helper functions


def read_balance():
    with open(BALANCE_FILE, "r") as f:
        return float(f.read().strip())


def update_balance(amount):
    with open(BALANCE_FILE, "w") as f:
        f.write(f"{amount:.2f}")


def add_money():
    try:
        amount = float(input("Enter amount to add: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
        balance = read_balance() + amount
        update_balance(balance)
        print(f"Balance updated successfully. New balance: ${balance:.2f}")
    except ValueError:
        print("Invalid amount! Please enter a number.")


def check_balance():
    balance = read_balance()
    total_expenses = 0.0
    for file in os.listdir():
        if file.startswith("expenses_") and file.endswith(".txt"):
            with open(file, "r") as f:
                for line in f:
                    try:
                        _, _, amount, _ = line.strip().split("|")
                        total_expenses += float(amount)
                    except:
                        continue
    print("\n--- Balance Report ---")
    print(f"Initial/Current Balance: ${balance + total_expenses:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Available Balance: ${balance:.2f}")
    choice = input("Do you want to add money to your balance? (y/n): ").lower()
    if choice == "y":
        add_money()
    else:
        return


def add_expense():
    balance = read_balance()
    print(f"\nAvailable Balance: ${balance:.2f}")

    date_str = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    item_name = input("Enter item name: ").strip()
    try:
        amount = float(input("Enter amount paid: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    print(f"\nItem: {item_name}, Amount: ${amount:.2f}, Date: {date_str}")
    confirm = input("Confirm? (y/n): ").lower()
    if confirm != "y":
        return

    if amount > balance:
        print("Insufficient balance! Cannot save expense.")
        return

    filename = f"expenses_{date_str}.txt"
    expense_id = 1
    if os.path.exists(filename):
        with open(filename, "r") as f:
            lines = f.readlines()
            if lines:
                last_id = int(lines[-1].split("|")[0])
                expense_id = last_id + 1

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a") as f:
        f.write(f"{expense_id}|{item_name}|{amount:.2f}|{timestamp}\n")

    update_balance(balance - amount)
    print(f"Expense saved! Remaining balance: ${read_balance():.2f}")


def view_expenses():
    while True:
        print("\n--- View Expenses ---")
        print("1. Search by item name")
        print("2. Search by amount")
        print("3. Back to main menu")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter item name to search: ").strip().lower()
            found = False
            for file in os.listdir():
                if file.startswith("expenses_") and file.endswith(".txt"):
                    with open(file, "r") as f:
                        for line in f:
                            _, item, amount, timestamp = line.strip().split("|")
                            if name in item.lower():
                                print(
                                    f"{file}: {item} - ${amount} - {timestamp}")
                                found = True
            if not found:
                print("No expenses found for that item.")
        elif choice == "2":
            try:
                amt = float(input("Enter amount to search: "))
            except ValueError:
                print("Invalid amount!")
                continue
            found = False
            for file in os.listdir():
                if file.startswith("expenses_") and file.endswith(".txt"):
                    with open(file, "r") as f:
                        for line in f:
                            _, item, amount, timestamp = line.strip().split("|")
                            if float(amount) == amt:
                                print(
                                    f"{file}: {item} - ${amount} - {timestamp}")
                                found = True
            if not found:
                print("No expenses found for that amount.")
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def export_expenses():
    export_file = "all_expenses.txt"
    with open(export_file, "w") as out:
        for file in os.listdir():
            if file.startswith("expenses_") and file.endswith(".txt"):
                with open(file, "r") as f:
                    out.write(f"--- {file} ---\n")
                    for line in f:
                        expense_id, item, amount, timestamp = line.strip().split("|")
                        out.write(
                            f"{expense_id}. {item} - ${amount} - {timestamp}\n")
                    out.write("\n")
    print(f"All expenses exported successfully to {export_file}")

# Main Menu


def main():
    while True:
        print("\n=== Personal Expenses Tracker ===")
        print("1. Check Remaining Balance")
        print("2. View Expenses")
        print("3. Add New Expense")
        print("4. Export All Expenses")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            check_balance()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            add_expense()
        elif choice == "4":
            export_expenses()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
