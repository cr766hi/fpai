class ExpenseTracker:
    """A simple console application to track expenses."""
    def __init__(self):
        self.expenses = []

    def add_expense(self, description, amount, category):
        """Adds a new expense to the tracker."""
        expense = {
            'description': description,
            'amount': float(amount),
            'category': category
        }
        self.expenses.append(expense)
        print(f"Added expense: {description} for ${amount:.2f} ({category})")

    def get_total(self):
        """Calculates the total expenses."""
        return sum(item['amount'] for item in self.expenses)

    def display_report(self):
        """Prints a summary of all expenses."""
        print("\n--- Expense Report ---")
        if not self.expenses:
            print("No expenses recorded.")
        else:
            for i, expense in enumerate(self.expenses, 1):
                print(f"{i}. {expense['description']} | ${expense['amount']:.2f} | {expense['category']}")
            print(f"----------------------")
            print(f"Total Expenditure: ${self.get_total():.2f}")
        print("----------------------\n")


if __name__ == "__main__":
    tracker = ExpenseTracker()

    # Demonstration
    tracker.add_expense("Grocery Shopping", 150.50, "Food")
    tracker.add_expense("Internet Bill", 60.00, "Utilities")
    tracker.add_expense("Movie Tickets", 25.00, "Entertainment")

    tracker.display_report()