class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def show_balance(self):
        print(f"{self.owner} Balance: ${self.balance:.2f}")

account = BankAccount("John", 1000)

account.deposit(250)
account.withdraw(120)

account.show_balance()