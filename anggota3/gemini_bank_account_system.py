class BankAccount:
    """Manages individual bank account transactions."""
    def __init__(self, account_holder, initial_balance=0.0):
        self.account_holder = account_holder
        self.balance = float(initial_balance)
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: +${amount:.2f}")
            print(f"Successfully deposited ${amount:.2f}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrew: -${amount:.2f}")
            print(f"Successfully withdrew ${amount:.2f}.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def get_statement(self):
        print(f"\n--- Statement for {self.account_holder} ---")
        for entry in self.transactions:
            print(entry)
        print(f"Current Balance: ${self.balance:.2f}")
        print("------------------------------------------\n")


class BankSystem:
    """Manages a collection of bank accounts."""
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, account_holder, initial_deposit=0.0):
        if account_number not in self.accounts:
            self.accounts[account_number] = BankAccount(account_holder, initial_deposit)
            print(f"Account created for {account_holder} (Acc: {account_number}).")
        else:
            print("Error: Account number already exists.")

    def get_account(self, account_number):
        return self.accounts.get(account_number)


# Execution example
if __name__ == "__main__":
    bank = BankSystem()

    # Setup
    bank.create_account("1001", "Alice Smith", 500.0)
    
    # Operations
    my_account = bank.get_account("1001")
    if my_account:
        my_account.deposit(200.0)
        my_account.withdraw(150.0)
        my_account.get_statement()