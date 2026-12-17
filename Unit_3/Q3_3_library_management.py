# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 3 | Question: 3.3
"""OOP Library Management Capstone: Book, Member and Library."""

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def search(self, keyword):
        keyword = keyword.lower()
        return [book for book in self.catalog.values()
                if keyword in book.title.lower() or keyword in book.author.lower()]

    def issue(self, isbn, member):
        book = self.catalog.get(isbn)
        if book is None: raise ValueError("Book not found.")
        if not book.available: raise ValueError("Book is currently unavailable.")
        if len(member.borrowed_books) >= 3: raise ValueError("Borrowing limit reached (3 books).")
        book.available = False
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed_books.append((isbn, due))
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}; due {due}")

    def return_book(self, isbn, member, return_date=None):
        for index, (borrowed_isbn, due) in enumerate(member.borrowed_books):
            if borrowed_isbn == isbn:
                returned = return_date or date.today()
                late_days = max(0, (returned - due).days)
                fine = late_days * 2.0
                member.fine_balance += fine
                member.borrowed_books.pop(index)
                self.catalog[isbn].available = True
                self.transactions.append(f"{returned}: {member.name} returned {self.catalog[isbn].title}; fine Rs.{fine:.2f}")
                return fine
        raise ValueError("This member has not borrowed that book.")

library = Library()
member = Member("M101", "Student")
for book in [
    Book("1234567890", "Python Basics", "A. Kumar"),
    Book("1234567890123", "Object Oriented Python", "R. Sharma"),
    Book("9876543210", "Data Science Intro", "S. Verma"),
]:
    library.add_book(book)

while True:
    print("\n1 Search  2 Issue  3 Return  4 Show borrowed  5 Transactions  0 Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "0": break
        elif choice == "1":
            for book in library.search(input("Title/author keyword: ")):
                print(book.isbn, book.title, "-", "Available" if book.available else "Issued")
        elif choice == "2":
            isbn = input("ISBN: ").strip()
            library.issue(isbn, member)
            print("Book issued successfully.")
        elif choice == "3":
            isbn = input("ISBN: ").strip()
            print("Late fine: Rs.", library.return_book(isbn, member))
        elif choice == "4":
            print("Borrowed:", member.borrowed_books, "| Fine balance:", member.fine_balance)
        elif choice == "5":
            print("\n".join(library.transactions) or "No transactions yet.")
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
