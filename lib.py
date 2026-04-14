books = ["Harry Potter", "Atomic Habits", "Rich Dad Poor Dad"]

def show_books():
    print("Available Books:")
    for book in books:
        print("-", book)

def add_book(book):
    books.append(book)
    print(book, "added successfully!")

show_books()
add_book("The Alchemist")
show_books()