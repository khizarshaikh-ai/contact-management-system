class Contact:
    """Represents a single contact in the system."""

    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def update(self, name: str = None, phone: str = None, email: str = None) -> None:
        """Updates contact details if new values are provided."""
        if name and name.strip():
            self.name = name.strip()
        if phone and phone.strip():
            self.phone = phone.strip()
        if email and email.strip():
            self.email = email.strip()

    def __str__(self) -> str:
        return f"👤 Name: {self.name} | 📞 Phone: {self.phone} | ✉️ Email: {self.email}"