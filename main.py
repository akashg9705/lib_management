library = []

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    library.append({
        "title": title,
        "author": author,
        "available": True
    })

    print("Book added successfully!\n")


def view_books():
    if not library:
        print("No books in library.\n")
        return

    print("\nLibrary Books:")

    for i, book in enumerate(library):
        status = "Available" if book["available"] else "Borrowed"
        print(f"{i+1}. {book['title']} by {book['author']} - {status}")

    print()


def borrow_book():
    view_books()

    try:
        choice = int(input("Enter book number to borrow: ")) - 1

        if library[choice]["available"]:
            library[choice]["available"] = False
            print("Book borrowed successfully!\n")
        else:
            print("Book already borrowed.\n")

    except:
        print("Invalid choice.\n")


def return_book():
    view_books()

    try:
        choice = int(input("Enter book number to return: ")) - 1

        if not library[choice]["available"]:
            library[choice]["available"] = True
            print("Book returned successfully!\n")
        else:
            print("Book was not borrowed.\n")

    except:
        print("Invalid choice.\n")


def main():

    while True:

        print("=== Library Management ===")
        print("1. Add Book")
        print("2. View Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            borrow_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            print("Goodbye librarian.")
            break

        else:
            print("Invalid option\n")


main()