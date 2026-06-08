class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title):
        self.books[title] = True
        print("Book added.")

    def borrow_book(self, title):
        if title not in self.books:
            print("Book not found.")
            return

        if not self.books[title]:
            print("Book already borrowed.")
            return

        self.books[title] = False
        print("Book borrowed.")

    def return_book(self, title):
        if title not in self.books:
            print("Book not found.")
            return

        self.books[title] = True
        print("Book returned.")

    def view_available_books(self):
        available = [title for title, status in self.books.items() if status]

        if not available:
            print("No books available.")
            return

        print("\nAvailable Books:")
        for book in available:
            print("-", book)


def main():
    library = Library()

    while True:
        print("\n1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. View Available Books")
        print("5. Exit")

        choice = input("Choice: ")

        if choice == "1":
            library.add_book(input("Title: "))

        elif choice == "2":
            library.borrow_book(input("Title: "))

        elif choice == "3":
            library.return_book(input("Title: "))

        elif choice == "4":
            library.view_available_books()

        elif choice == "5":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()