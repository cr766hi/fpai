class Contact:
    """Represents a single contact entry."""
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"Name: {self.name} | Phone: {self.phone} | Email: {self.email}"


class ContactManager:
    """Manages a collection of contacts."""
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, phone, email):
        new_contact = Contact(name, phone, email)
        self.contacts.append(new_contact)
        print(f"Contact '{name}' added successfully.")

    def delete_contact(self, name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                self.contacts.remove(contact)
                print(f"Contact '{name}' deleted.")
                return
        print(f"Error: Contact '{name}' not found.")

    def list_contacts(self):
        print("\n--- Contact List ---")
        if not self.contacts:
            print("No contacts available.")
        for contact in self.contacts:
            print(contact)
        print("--------------------\n")


if __name__ == "__main__":
    manager = ContactManager()

    # Demonstration
    manager.add_contact("Alice Johnson", "123-456-7890", "alice@example.com")
    manager.add_contact("Bob Smith", "987-654-3210", "bob@example.com")
    
    manager.list_contacts()
    
    manager.delete_contact("Alice Johnson")
    
    manager.list_contacts()