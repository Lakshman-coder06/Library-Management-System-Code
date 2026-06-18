"""Member model for the Library Management System."""


class Member:
    """Represents a library member."""

    def __init__(self, member_id, member_name):
        self.member_id = str(member_id).strip()
        self.member_name = str(member_name).strip()

    @staticmethod
    def _shorten(value, width):
        """Keep table output aligned when text is too long."""
        value = str(value)
        if len(value) <= width:
            return value
        return value[: width - 3] + "..."

    def display_member(self):
        """Display member details in a formatted table row."""
        print(f"{self._shorten(self.member_id, 12):<12} {self._shorten(self.member_name, 30):<30}")

    def to_dict(self):
        """Convert the member object into a dictionary for CSV storage."""
        return {
            "member_id": self.member_id,
            "member_name": self.member_name,
        }

