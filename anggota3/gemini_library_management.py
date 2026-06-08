class Book:
    """Represents a book in the library."""
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_checked_out = False

    def __str__(self):
        status = "Checked Out" if self.is_checked_out else "Available"
        return f"[{self.book_id}] {self.title} by {self.author} - {status}"


class Library:
    """Manages a collection of books."""
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, title, author):
        """Adds a new book to the library system."""
        if book_id not in self.books:
            self.books[book_id] = Book(book_id, title, author)
            print(f"Book '{title}' added successfully.")
        else:
            print(f"Error: Book ID {book_id} already exists.")

    def check_out_book(self, book_id):
        """Marks a book as checked out if it exists and is available."""
        book = self.books.get(book_id)
        if book:
            if not book.is_checked_out:
                book.is_checked_out = True
                print(f"You have checked out '{book.title}'.")
            else:
                print(f"'{book.title}' is already checked out.")
        else:
            print("Book not found.")

    def return_book(self, book_id):
        """Marks a book as available."""
        book = self.books.get(book_id)
        if book:
            if book.is_checked_out:
                book.is_checked_out = False
                print(f"You have returned '{book.title}'.")
            else:
                print(f"'{book.title}' was not checked out.")
        else:
            print("Book not found.")

    def display_inventory(self):
        """Prints all books currently in the library."""
        print("\n--- Current Library Inventory ---")
        if not self.books:
            print("The library is empty.")
        for book in self.books.values():
            print(book)
        print("---------------------------------\n")


# Execution example
if __name__ == "__main__":
    my_library = Library()

    # Adding books
    my_library.add_book("101", "The Great Gatsby", "F. Scott Fitzgerald")
    my_library.add_book("102", "1984", "George Orwell")

    # Showing inventory
    my_library.display_inventory()

    # Checking out and returning
    my_library.check_out_book("101")
    my_library.return_book("101")
    
    # Final display
    my_library.display_inventory()