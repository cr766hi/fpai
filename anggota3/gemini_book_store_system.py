class Book:
    """Represents a book in the store inventory."""
    def __init__(self, book_id, title, price, stock):
        self.book_id = book_id
        self.title = title
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"ID: {self.book_id} | {self.title} | Price: ${self.price:.2f} | Stock: {self.stock}"


class Bookstore:
    """Manages bookstore inventory and sales."""
    def __init__(self):
        self.inventory = {}

    def add_book(self, book_id, title, price, stock):
        if book_id not in self.inventory:
            self.inventory[book_id] = Book(book_id, title, price, stock)
            print(f"Added: {title}")
        else:
            print("Error: Book ID already exists.")

    def sell_book(self, book_id, quantity):
        book = self.inventory.get(book_id)
        if not book:
            print("Error: Book not found.")
            return

        if book.stock >= quantity:
            book.stock -= quantity
            total_price = quantity * book.price
            print(f"Sold {quantity} copy(ies) of '{book.title}'. Total: ${total_price:.2f}")
        else:
            print(f"Error: Not enough stock. Available: {book.stock}")

    def show_inventory(self):
        print("\n--- Bookstore Inventory ---")
        for book in self.inventory.values():
            print(book)
        print("---------------------------\n")


if __name__ == "__main__":
    store = Bookstore()

    # Initializing data
    store.add_book("B001", "The Great Gatsby", 15.99, 10)
    store.add_book("B002", "Python Programming", 45.00, 5)

    # Showing inventory
    store.show_inventory()

    # Processing sales
    store.sell_book("B001", 2)
    store.sell_book("B002", 1)

    # Final inventory check
    store.show_inventory()