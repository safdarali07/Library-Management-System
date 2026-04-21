from utils import issue_books, books

def return_book():
    n = int(input("Enter number of books to return: "))
    for i in range(1, n+1):
        book_name = input("Enter book name: ").upper()
        if book_name in issue_books:
            issue_books.remove(book_name)
            books.append(book_name)
            print("Book returned")
        else:
            print("Book not issued from this library.")