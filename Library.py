import os

# ------------------ FUNCTIONS ------------------

def add_book(books_list):
    while True:
        try:
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            year = int(input("Enter Year Published: "))

            book = {
                "id": book_id,
                "title": title,
                "author": author,
                "year": year,
                "status": True
            }

            books_list.append(book)
            print("Book added successfully.")

            choice = input("Add another book? (y/n): ")
            if choice.lower() != 'y':
                break

        except ValueError:
            print("Invalid input. Please try again.")


def find_book(books_list, book_id):
    for book in books_list:
        if book["id"] == book_id:
            return book
    return None


def borrow_book(books_list):
    try:
        book_id = int(input("Enter Book ID to borrow: "))
        book = find_book(books_list, book_id)

        if book:
            if book["status"]:
                book["status"] = False
                print("Book borrowed successfully.")
            else:
                print("Book is already borrowed.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input.")


def return_book(books_list):
    try:
        book_id = int(input("Enter Book ID to return: "))
        book = find_book(books_list, book_id)

        if book:
            if not book["status"]:
                book["status"] = True
                print("Book returned successfully.")
            else:
                print("Book was not borrowed.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input.")


def display_all_books(books_list):
    if not books_list:
        print("No books available.")
        return

    print("\nLibrary Books:")
    for book in books_list:
        status = "Available" if book["status"] else "Borrowed"
        print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Year: {book["year"]}, Status: {status}')


def get_available_books(books_list):
    return [book for book in books_list if book["status"]]


def save_to_file(books_list, filename):
    with open(filename, "w") as file:
        for book in books_list:
            line = f'{book["id"]},{book["title"]},{book["author"]},{book["year"]},{book["status"]}\n'
            file.write(line)
    print("Data saved successfully.")


def load_from_file(filename):
    books_list = []

    if not os.path.exists(filename):
        return books_list

    with open(filename, "r") as file:
        for line in file:
            data = line.strip().split(",")

            book = {
                "id": int(data[0]),
                "title": data[1],
                "author": data[2],
                "year": int(data[3]),
                "status": data[4] == "True"
            }

            books_list.append(book)

    print("Data loaded successfully.")
    return books_list


# ------------------ MAIN MENU ------------------

def main():
    filename = "library.txt"
    books_list = load_from_file(filename)

    while True:
        print("\nLibrary Menu")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Display All Books")
        print("5. Show Available Books")
        print("6. Save and Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(books_list)

        elif choice == "2":
            borrow_book(books_list)

        elif choice == "3":
            return_book(books_list)

        elif choice == "4":
            display_all_books(books_list)

        elif choice == "5":
            available = get_available_books(books_list)
            print("\nAvailable Books:")
            for book in available:
                print(f'{book["title"]} by {book["author"]}')

        elif choice == "6":
            save_to_file(books_list, filename)
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")


# Run program
main()