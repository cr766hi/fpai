expenses = []

def add_expense(category, amount):
    expenses.append({"category": category, "amount": amount})

def total_expenses():
    return sum(item["amount"] for item in expenses)

add_expense("Food", 50)
add_expense("Transport", 20)
add_expense("Internet", 35)

for item in expenses:
    print(f"{item['category']}: ${item['amount']}")

print("Total:", total_expenses())