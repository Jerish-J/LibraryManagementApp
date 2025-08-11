import json
import os


def load_books():
    if os.path.exists("library_data.json"):
        with open("library_data.json", "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

def save_books(books):
    with open("library_data.json", "w") as file:
        json.dump(books, file, indent=4)


def add_book(books):
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    new_id = len(books) + 1
    books.append({"id": new_id, "title": title, "author": author, "available": True})
    print("Book added!")


def view_books(books):
    if not books:
        print("No books found.")
    else:
        for book in books:
            print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Available: {book['available']}")


def search_books(books, key):
    term = input(f"Enter {key} to search: ").lower()
    results = [book for book in books if term in book[key].lower()]
    if results:
        for book in results:
            print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Available: {book['available']}")
    else:
        print("No matching books found.")



def sort_books(books, key):
    books.sort(key=lambda x: x[key].lower())
    view_books(books)



def main():
    books = load_books()
    while True:
        print("\n==== Library Menu ====")
        print("1. Add a new book")
        print("2. View all books")
        print("3. Search book by title")
        print("4. Search book by author")
        print("5. Sort books by title")
        print("6. Sort books by author")
        print("7. Save & Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_books(books, "title")
        elif choice == "4":
            search_books(books, "author")
        elif choice == "5":
            sort_books(books, "title")
        elif choice == "6":
            sort_books(books, "author")
        elif choice == "7":
            save_books(books)
            print("Library saved. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
