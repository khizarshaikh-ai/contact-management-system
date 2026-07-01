import json
import os
from typing import List
from src.contact import Contact


class ContactManager:
    """Manages CRUD operations for the contact list with local JSON persistence."""

    def __init__(self, data_file: str = "contacts.json"):
        self.data_file = data_file
        self._contacts: List[Contact] = []
        self.load_from_disk()  # Automatically load existing contacts on startup

    def load_from_disk(self) -> None:
        """Loads contacts from a local JSON file if it exists."""
        if not os.path.exists(self.data_file):
            return

        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._contacts = [
                    Contact(item["name"], item["phone"], item["email"])
                    for item in data
                ]
        except (json.JSONDecodeError, KeyError, IOError) as e:
            print(f"⚠️ Warning: Could not load data file ({e}). Starting fresh.")

    def save_to_disk(self) -> None:
        """Saves the current contact list to the local JSON file."""
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                # Convert contact objects to dicts for JSON serialization
                data_to_save = [
                    {"name": c.name, "phone": c.phone, "email": c.email}
                    for c in self._contacts
                ]
                json.dump(data_to_save, f, indent=4, ensure_ascii=False)
        except IOError as e:
            print(f"❌ Error: Failed to save data to disk ({e}).")

    def add_contact(self, name: str, phone: str, email: str) -> None:
        """Creates, appends, and saves a new contact."""
        new_contact = Contact(name, phone, email)
        self._contacts.append(new_contact)
        self.save_to_disk()  # Persist changes
        print(f"\n✅ Success: Contact for '{name}' added successfully!")

    def get_all_contacts(self) -> List[Contact]:
        """Returns the current list of contacts."""
        return self._contacts

    def update_contact(self, index: int, name: str, phone: str, email: str) -> bool:
        """Updates a contact at a specific 0-based index and saves changes."""
        if 0 <= index < len(self._contacts):
            self._contacts[index].update(name, phone, email)
            self.save_to_disk()  # Persist changes
            return True
        return False

    def delete_contact(self, index: int) -> bool:
        """Removes a contact at a specific 0-based index and saves changes."""
        if 0 <= index < len(self._contacts):
            removed = self._contacts.pop(index)
            self.save_to_disk()  # Persist changes
            print(f"\n🗑️ Success: Removed contact '{removed.name}'")
            return True
        return False