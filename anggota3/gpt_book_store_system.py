books = {
    "Python Basics": 15,
    "Data Science": 22,
    "Machine Learning": 30
}

cart = ["Python Basics", "Machine Learning"]

total = 0

print("Book Store")
for title, price in books.items():
    print(f"{title}: ${price}")

for item in cart:
    total += books[item]

print(f"Total: ${total}")