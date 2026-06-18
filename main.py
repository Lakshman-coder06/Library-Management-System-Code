"""Menu-driven console application for the Library Management System."""

from library import Library


def display_main_menu():
    """Display the main menu options."""
    print("\n===================================")
    print("LIBRARY MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Add Member")
    print("7. View Members")
    print("8. Issue Book")
    print("9. Return Book")
    print("10. Dashboard")
    print("11. Exit")
    print("===================================")


def display_search_menu():
    """Display search options for books."""
    print("\n------------ Search Book ------------")
    print("1. Search by Book ID")
    print("2. Search by Book Title")
    print("3. Back to Main Menu")
    print("-------------------------------------")


def handle_search_menu(library):
    """Handle search menu choices."""
    while True:
        display_search_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.search_book_by_id()
            return
        if choice == "2":
            library.search_book_by_title()
            return
        if choice == "3":
            return

        print("Invalid choice. Please enter 1, 2, or 3.")


def main():
    """Run the Library Management System application."""
    library = Library()

    while True:
        display_main_menu()
        choice = input("Enter your choice (1-11): ").strip()

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            handle_search_menu(library)
        elif choice == "4":
            library.update_book()
        elif choice == "5":
            library.delete_book()
        elif choice == "6":
            library.add_member()
        elif choice == "7":
            library.view_members()
        elif choice == "8":
            library.issue_book()
        elif choice == "9":
            library.return_book()
        elif choice == "10":
            library.dashboard()
        elif choice == "11":
            print("Thank you for using the Library Management System.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 11.")


if __name__ == "__main__":
    main()

