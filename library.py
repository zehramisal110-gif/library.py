def _init_(self, title, author, genre, status="unread"):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status

class Library:
    def _init_(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added '{book.title}' by {book.author} to the library.")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print(f"Removed '{book.title}' from the library.")
                return
        print(f"Book with title '{title}' not found in the library.")

    def search_books(self, keyword):
        found_books = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower()]
        if found_books:
            print(f"Books found matching '{keyword}':")
            for book in found_books:
                print(f"{book.title} by {book.author}")
        else:
            print(f"No books found matching '{keyword}'.")

    def display_books(self):
        if self.books:
            print("Books in the library:")
            for book in self.books:
                print(f"{book.title} by {book.author} - {book.genre} ({book.status})")
        else:
            print("The library is empty.")

# Sample usage
library = Library()

book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "Classic")
book2 = Book("To Kill a Mockingbird", "Harper Lee", "Fiction")
book3 = Book("1984", "George Orwell", "Dystopian")
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

library.display_books()

library.search_books("Orwell")
library.search_books("Mockingbird")

library.remove_book("To Kill a Mockingbird")

library.display_books()
