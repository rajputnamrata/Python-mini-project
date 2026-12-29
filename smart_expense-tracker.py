
import json
import csv
import os
from datetime import datetime
from collections import defaultdict


class ExpenseTracker:

    FILE_NAME = "expense_data.json"

    def __init__(self):
        self.transactions = []
        self.budget = 0
        self.load_data()

    # Load saved data
    def load_data(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as file:
                    data = json.load(file)

                self.transactions = data.get("transactions", [])
                self.budget = data.get("budget", 0)

            except (json.JSONDecodeError, OSError):
                print("Could not load saved data.")

    # Save data
    def save_data(self):
        data = {
            "transactions": self.transactions,
            "budget": self.budget
        }

        with open(self.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    # Add transaction
    def add_transaction(self):
        print("\n--- Add Transaction ---")

        transaction_type = input(
            "Type (income/expense): "
        ).lower().strip()

        if transaction_type not in ["income", "expense"]:
            print("Invalid transaction type!")
            return

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be positive.")
                return

        except ValueError:
            print("Please enter a valid number.")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        description = input("Enter description: ").strip()

        transaction = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
            "type": transaction_type,
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        self.transactions.append(transaction)
        self.save_data()

        print("Transaction added successfully!")

    # Display transactions
    def view_transactions(self):
        print("\n--- Transaction History ---")

        if not self.transactions:
            print("No transactions available.")
            return

        for item in self.transactions:
            print("\nID:", item["id"])
            print("Type:", item["type"])
            print("Amount: Rs.", item["amount"])
            print("Category:", item["category"])
            print("Description:", item["description"])
            print("Date:", item["date"])

    # Calculate financial summary
    def financial_summary(self):
        income = sum(
            t["amount"] for t in self.transactions
            if t["type"] == "income"
        )

        expenses = sum(
            t["amount"] for t in self.transactions
            if t["type"] == "expense"
        )

        balance = income - expenses

        print("\n--- Financial Summary ---")
        print("Total Income: Rs.", round(income, 2))
        print("Total Expenses: Rs.", round(expenses, 2))
        print("Remaining Balance: Rs.", round(balance, 2))

    # Category-wise expense report
    def category_report(self):
        print("\n--- Category Report ---")

        categories = defaultdict(float)

        for item in self.transactions:
            if item["type"] == "expense":
                categories[item["category"]] += item["amount"]

        if not categories:
            print("No expenses found.")
            return

        for category, amount in categories.items():
            print(category, ":", round(amount, 2))

    # Search transactions
    def search_transaction(self):
        keyword = input(
            "Enter category or description to search: "
        ).lower().strip()

        results = [
            t for t in self.transactions
            if keyword in t["category"].lower()
            or keyword in t["description"].lower()
        ]

        if not results:
            print("No matching transactions found.")
            return

        for item in results:
            print(item)

    # Delete transaction
    def delete_transaction(self):
        transaction_id = input(
            "Enter transaction ID to delete: "
        ).strip()

        for item in self.transactions:
            if item["id"] == transaction_id:
                self.transactions.remove(item)
                self.save_data()
                print("Transaction deleted successfully!")
                return

        print("Transaction not found.")

    # Set monthly budget
    def set_budget(self):
        try:
            amount = float(input("Enter monthly budget: "))

            if amount <= 0:
                print("Budget must be positive.")
                return

            self.budget = amount
            self.save_data()

            print("Monthly budget updated!")

        except ValueError:
            print("Invalid budget amount.")

    # Monthly report
    def monthly_report(self):
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid format! Use YYYY-MM.")
            return

        monthly_expenses = [
            t for t in self.transactions
            if t["type"] == "expense"
            and t["date"].startswith(month)
        ]

        total = sum(t["amount"] for t in monthly_expenses)

        print("\n--- Monthly Report ---")
        print("Month:", month)
        print("Total Expenses: Rs.", round(total, 2))

        if self.budget > 0:
            remaining = self.budget - total
            print("Monthly Budget: Rs.", self.budget)
            print("Budget Remaining: Rs.", round(remaining, 2))

            if remaining < 0:
                print("WARNING: Monthly budget exceeded!")
            else:
                print("You are within your budget.")

    # Export to CSV
    def export_csv(self):
        if not self.transactions:
            print("No data available to export.")
            return

        filename = "expense_report.csv"

        fields = [
            "id", "type", "amount",
            "category", "description", "date"
        ]

        with open(filename, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()
            writer.writerows(self.transactions)

        print("Report exported successfully:", filename)

    # Main menu
    def run(self):

        while True:

            print("\n" + "=" * 40)
            print("       SMART EXPENSE TRACKER")
            print("=" * 40)

            print("1. Add Transaction")
            print("2. View Transactions")
            print("3. Financial Summary")
            print("4. Category-wise Report")
            print("5. Search Transaction")
            print("6. Delete Transaction")
            print("7. Set Monthly Budget")
            print("8. Monthly Report")
            print("9. Export CSV")
            print("0. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.add_transaction()

            elif choice == "2":
                self.view_transactions()

            elif choice == "3":
                self.financial_summary()

            elif choice == "4":
                self.category_report()

            elif choice == "5":
                self.search_transaction()

            elif choice == "6":
                self.delete_transaction()

            elif choice == "7":
                self.set_budget()

            elif choice == "8":
                self.monthly_report()

            elif choice == "9":
                self.export_csv()

            elif choice == "0":
                self.save_data()
                print("Thank you for using Smart Expense Tracker!")
                break

            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    app = ExpenseTracker()
    app.run()
