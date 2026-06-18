"""Book model for the Library Management System."""


class Book:
    """Represents a single book in the library catalog."""

    def __init__(self, book_id, title, author, category, availability_status="Available"):
        self.book_id = str(book_id).strip()
        self.title = str(title).strip()
        self.author = str(author).strip()
        self.category = str(category).strip()
        self.availability_status = str(availability_status).strip() or "Available"

    @staticmethod
    def _shorten(value, width):
        """Keep table output aligned when text is too long."""
        value = str(value)
        if len(value) <= width:
            return value
        return value[: width - 3] + "..."

    def display_book(self):
        """Display book details in a formatted table row."""
        print(
            f"{self._shorten(self.book_id, 10):<10} "
            f"{self._shorten(self.title, 30):<30} "
            f"{self._shorten(self.author, 25):<25} "
            f"{self._shorten(self.category, 18):<18} "
            f"{self._shorten(self.availability_status, 12):<12}"
        )

    def to_dict(self):
        """Convert the book object into a dictionary for CSV storage."""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "availability_status": self.availability_status,
        }

