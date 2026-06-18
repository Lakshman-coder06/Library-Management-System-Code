"""Core library operations and CSV storage handling."""

import csv
from datetime import datetime
from pathlib import Path

from book import Book
from member import Member


class Library:
    """Manages books, members, issuing, returning, and dashboard statistics."""

    BOOK_HEADERS = ["book_id", "title", "author", "category", "availability_status"]
    MEMBER_HEADERS = ["member_id", "member_name"]
    HISTORY_HEADERS = ["member_id", "member_name", "book_id", "book_title", "issue_date", "return_date"]

    AVAILABLE = "Available"
    ISSUED = "Issued"

    def __init__(self, data_folder=None):
        self.base_path = Path(data_folder) if data_folder else Path(__file__).resolve().parent
        self.books_file = self.base_path / "books.csv"
        self.members_file = self.base_path / "members.csv"
        self.issue_history_file = self.base_path / "issue_history.csv"
        self._initialize_files()

    def _initialize_files(self):
        """Create required CSV files with headers if they do not already exist."""
        self.base_path.mkdir(parents=True, exist_ok=True)
        self._create_file_if_missing(self.books_file, self.BOOK_HEADERS)
        self._create_file_if_missing(self.members_file, self.MEMBER_HEADERS)
        self._create_file_if_missing(self.issue_history_file, self.HISTORY_HEADERS)

    def _create_file_if_missing(self, file_path, headers):
        if not file_path.exists() or file_path.stat().st_size == 0:
            with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()

    def _read_csv(self, file_path):
        """Read rows from a CSV file and return them as dictionaries."""
        try:
            with open(file_path, mode="r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            self._initialize_files()
            return []
        except Exception as error:
            print(f"Error reading {file_path.name}: {error}")
            return []

    def _write_csv(self, file_path, headers, rows):
        """Write rows to a CSV file using the provided headers."""
        try:
            with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
        except Exception as error:
            print(f"Error writing {file_path.name}: {error}")

    def _append_csv(self, file_path, headers, row):
        """Append one row to a CSV file."""
        try:
            with open(file_path, mode="a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writerow(row)
        except Exception as error:
            print(f"Error updating {file_path.name}: {error}")

    def _get_books(self):
        return self._read_csv(self.books_file)

    def _get_members(self):
        return self._read_csv(self.members_file)

    def _get_issue_history(self):
        return self._read_csv(self.issue_history_file)

    def _save_books(self, books):
        self._write_csv(self.books_file, self.BOOK_HEADERS, books)

    def _save_issue_history(self, history):
        self._write_csv(self.issue_history_file, self.HISTORY_HEADERS, history)

    def _input_required(self, prompt):
        """Keep asking until the user enters a non-empty value."""
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Input cannot be empty. Please try again.")

    def _book_index_by_id(self, books):
        """Build a dictionary index for fast book lookup by ID."""
        return {book["book_id"].lower(): position for position, book in enumerate(books)}

    def _member_index_by_id(self, members):
        """Build a dictionary index for fast member lookup by ID."""
        return {member["member_id"].lower(): position for position, member in enumerate(members)}

    def _print_book_table_header(self):
        print("-" * 101)
        print(f"{'Book ID':<10} {'Title':<30} {'Author':<25} {'Category':<18} {'Status':<12}")
        print("-" * 101)

    def _print_member_table_header(self):
        print("-" * 44)
        print(f"{'Member ID':<12} {'Member Name':<30}")
        print("-" * 44)

    def _display_books(self, books):
        if not books:
            print("No books found.")
            return

        self._print_book_table_header()
        for row in books:
            Book(
                row["book_id"],
                row["title"],
                row["author"],
                row["category"],
                row["availability_status"],
            ).display_book()
        print("-" * 101)

    def add_book(self):
        """Add a new book after checking duplicate book IDs."""
        try:
            books = self._get_books()
            book_index = self._book_index_by_id(books)

            book_id = self._input_required("Enter Book ID: ")
            if book_id.lower() in book_index:
                print("A book with this ID already exists.")
                return

            title = self._input_required("Enter Book Title: ")
            author = self._input_required("Enter Author Name: ")
            category = self._input_required("Enter Category: ")

            book = Book(book_id, title, author, category, self.AVAILABLE)
            self._append_csv(self.books_file, self.BOOK_HEADERS, book.to_dict())
            print("Book added successfully.")
        except Exception as error:
            print(f"Unable to add book: {error}")

    def view_books(self):
        """Display all books stored in the CSV file."""
        books = self._get_books()
        self._display_books(books)

    def search_book_by_id(self):
        """Search and display a book using its unique book ID."""
        books = self._get_books()
        if not books:
            print("No books available to search.")
            return

        book_id = self._input_required("Enter Book ID to search: ")
        book_index = self._book_index_by_id(books)
        position = book_index.get(book_id.lower())

        if position is None:
            print("Book not found.")
            return

        self._display_books([books[position]])

    def search_book_by_title(self):
        """Search books by title using case-insensitive partial matching."""
        books = self._get_books()
        if not books:
            print("No books available to search.")
            return

        title = self._input_required("Enter Book Title to search: ").lower()
        matched_books = [book for book in books if title in book["title"].lower()]
        self._display_books(matched_books)

    def update_book(self):
        """Update title, author, category, or availability status of an existing book."""
        try:
            books = self._get_books()
            if not books:
                print("No books available to update.")
                return

            book_id = self._input_required("Enter Book ID to update: ")
            book_index = self._book_index_by_id(books)
            position = book_index.get(book_id.lower())

            if position is None:
                print("Book not found.")
                return

            book = books[position]
            print("Press Enter to keep the existing value.")
            new_title = input(f"Enter New Title [{book['title']}]: ").strip()
            new_author = input(f"Enter New Author [{book['author']}]: ").strip()
            new_category = input(f"Enter New Category [{book['category']}]: ").strip()
            new_status = input(f"Enter Status ({self.AVAILABLE}/{self.ISSUED}) [{book['availability_status']}]: ").strip()

            if new_status and new_status.lower() not in [self.AVAILABLE.lower(), self.ISSUED.lower()]:
                print("Invalid status. Please use Available or Issued.")
                return

            book["title"] = new_title or book["title"]
            book["author"] = new_author or book["author"]
            book["category"] = new_category or book["category"]
            if new_status:
                book["availability_status"] = self.AVAILABLE if new_status.lower() == "available" else self.ISSUED

            self._save_books(books)
            print("Book details updated successfully.")
        except Exception as error:
            print(f"Unable to update book: {error}")

    def delete_book(self):
        """Delete a book record if it is not currently issued."""
        try:
            books = self._get_books()
            if not books:
                print("No books available to delete.")
                return

            book_id = self._input_required("Enter Book ID to delete: ")
            book_index = self._book_index_by_id(books)
            position = book_index.get(book_id.lower())

            if position is None:
                print("Book not found.")
                return

            if books[position]["availability_status"].lower() == self.ISSUED.lower():
                print("This book is currently issued and cannot be deleted.")
                return

            confirm = input("Are you sure you want to delete this book? (yes/no): ").strip().lower()
            if confirm != "yes":
                print("Delete operation cancelled.")
                return

            deleted_book = books.pop(position)
            self._save_books(books)
            print(f"Book '{deleted_book['title']}' deleted successfully.")
        except Exception as error:
            print(f"Unable to delete book: {error}")

    def issue_book(self):
        """Issue an available book to a registered member."""
        try:
            books = self._get_books()
            members = self._get_members()

            if not books:
                print("No books available in the library.")
                return
            if not members:
                print("No members found. Please add a member first.")
                return

            book_id = self._input_required("Enter Book ID to issue: ")
            member_id = self._input_required("Enter Member ID: ")

            book_index = self._book_index_by_id(books)
            member_index = self._member_index_by_id(members)
            book_position = book_index.get(book_id.lower())
            member_position = member_index.get(member_id.lower())

            if book_position is None:
                print("Book not found.")
                return
            if member_position is None:
                print("Member not found. Please add the member before issuing a book.")
                return

            book = books[book_position]
            member = members[member_position]

            if book["availability_status"].lower() == self.ISSUED.lower():
                print("This book is already issued and is not available right now.")
                return

            book["availability_status"] = self.ISSUED
            self._save_books(books)

            issue_record = {
                "member_id": member["member_id"],
                "member_name": member["member_name"],
                "book_id": book["book_id"],
                "book_title": book["title"],
                "issue_date": datetime.now().strftime("%Y-%m-%d"),
                "return_date": "",
            }
            self._append_csv(self.issue_history_file, self.HISTORY_HEADERS, issue_record)
            print(f"Book '{book['title']}' issued to {member['member_name']} successfully.")
        except Exception as error:
            print(f"Unable to issue book: {error}")

    def return_book(self):
        """Return an issued book and update the matching issue history record."""
        try:
            books = self._get_books()
            if not books:
                print("No books available in the library.")
                return

            book_id = self._input_required("Enter Book ID to return: ")
            book_index = self._book_index_by_id(books)
            book_position = book_index.get(book_id.lower())

            if book_position is None:
                print("Book not found.")
                return

            book = books[book_position]
            if book["availability_status"].lower() == self.AVAILABLE.lower():
                print("This book is already marked as available.")
                return

            history = self._get_issue_history()
            active_record_position = None

            for position in range(len(history) - 1, -1, -1):
                record = history[position]
                if record["book_id"].lower() == book_id.lower() and not record["return_date"].strip():
                    active_record_position = position
                    break

            book["availability_status"] = self.AVAILABLE
            self._save_books(books)

            if active_record_position is not None:
                history[active_record_position]["return_date"] = datetime.now().strftime("%Y-%m-%d")
                self._save_issue_history(history)
                member_name = history[active_record_position]["member_name"]
                print(f"Book '{book['title']}' returned successfully by {member_name}.")
            else:
                print("Book returned successfully. No active issue history record was found to update.")
        except Exception as error:
            print(f"Unable to return book: {error}")

    def add_member(self):
        """Add a new library member after checking duplicate member IDs."""
        try:
            members = self._get_members()
            member_index = self._member_index_by_id(members)

            member_id = self._input_required("Enter Member ID: ")
            if member_id.lower() in member_index:
                print("A member with this ID already exists.")
                return

            member_name = self._input_required("Enter Member Name: ")
            member = Member(member_id, member_name)
            self._append_csv(self.members_file, self.MEMBER_HEADERS, member.to_dict())
            print("Member added successfully.")
        except Exception as error:
            print(f"Unable to add member: {error}")

    def view_members(self):
        """Display all registered library members."""
        members = self._get_members()
        if not members:
            print("No members found.")
            return

        self._print_member_table_header()
        for row in members:
            Member(row["member_id"], row["member_name"]).display_member()
        print("-" * 44)

    def total_books(self):
        """Return the total number of books."""
        return len(self._get_books())

    def available_books(self):
        """Return the number of books currently available."""
        return sum(1 for book in self._get_books() if book["availability_status"].lower() == self.AVAILABLE.lower())

    def issued_books(self):
        """Return the number of books currently issued."""
        return sum(1 for book in self._get_books() if book["availability_status"].lower() == self.ISSUED.lower())

    def _category_statistics(self):
        """Return a category-wise count of books for the dashboard."""
        categories = {}
        for book in self._get_books():
            category = book["category"] or "Uncategorized"
            categories[category] = categories.get(category, 0) + 1
        return categories

    def dashboard(self):
        """Display summary statistics for books, members, and categories."""
        books = self._get_books()
        members = self._get_members()
        available_count = sum(1 for book in books if book["availability_status"].lower() == self.AVAILABLE.lower())
        issued_count = sum(1 for book in books if book["availability_status"].lower() == self.ISSUED.lower())

        print("\n===================================")
        print("LIBRARY DASHBOARD")
        print("===================================")
        print(f"Total Books     : {len(books)}")
        print(f"Available Books : {available_count}")
        print(f"Issued Books    : {issued_count}")
        print(f"Total Members   : {len(members)}")

        categories = self._category_statistics()
        if categories:
            print("-----------------------------------")
            print("Books by Category")
            for category, count in sorted(categories.items()):
                print(f"{category:<16}: {count}")
        print("===================================\n")

