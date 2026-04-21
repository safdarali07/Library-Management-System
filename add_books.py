from utils import books

def add():
    n = int(input("Enter number of books to add: "))
    for i in range(1, n+1):
        book_name = input("Enter the Book name to add: ").upper()
        books.append(book_name)
        print(f"Book Added: {book_name}")