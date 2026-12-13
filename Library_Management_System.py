class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "removed successfully")
        else:
            print("Book not found")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully")
        else:
            print("Book not available")

    def return_book(self, book):
        self.books.append(book)
        print(book, "returned successfully")

    def display_books(self):
        print("Available Books:", self.books)


library = Library()

library.add_book("Python")
library.add_book("Java")
library.add_book("C++")

library.display_books()

library.issue_book("Python")
library.return_book("Python")
library.remove_book("Java")

library.display_books()