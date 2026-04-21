from utils import issue_books

def show_issued_books():
    if len(issue_books)==0:   print("No book issued")
    else:
        for _ in issue_books:
            print(_)
