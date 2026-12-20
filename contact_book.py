"""Task 03: Contact book.

A menu-driven contact book that keeps its contacts in a JSON file
between runs. Supports add, list, search, edit and delete.
Run from the terminal:  python contact_book.py
"""

import json
import os

JSON_FILE = "contacts.json"


def load_contacts(filename=JSON_FILE):
    """Load contacts from JSON. Start empty if the file is missing or broken."""
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        print("Contacts file could not be read. Starting with an empty book.")
        return []

    if not isinstance(data, list):
        print("Contacts file has the wrong format. Starting with an empty book.")
        return []

    contacts = []
    for item in data:
        if isinstance(item, dict) and str(item.get("name", "")).strip():
            contacts.append({
                "name": str(item.get("name", "")).strip(),
                "phone": str(item.get("phone", "")).strip(),
                "email": str(item.get("email", "")).strip(),
            })
    return contacts


def save_contacts(contacts, filename=JSON_FILE):
    """Write all contacts to the JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2, ensure_ascii=False)


def format_contact(number, contact):
    """Return one contact as a single readable line."""
    phone = contact["phone"] or "-"
    email = contact["email"] or "-"
    return f"{number:>3}. {contact['name']:<20} {phone:<16} {email}"


def print_contacts(contacts, numbers=None):
    """Print contacts. `numbers` lets search show their real list positions."""
    if numbers is None:
        numbers = range(1, len(contacts) + 1)
    for number, contact in zip(numbers, contacts):
        print(format_contact(number, contact))


def ask_required(prompt):
    """Ask until the user types something non-empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field can't be empty.")


def ask_number(prompt, maximum):
    """Ask for a contact number between 1 and maximum. Return index or None."""
    raw = input(prompt).strip()
    if not raw.isdigit() or not 1 <= int(raw) <= maximum:
        print(f"Please enter a number between 1 and {maximum}.")
        return None
    return int(raw) - 1


def add_contact(contacts):
    name = ask_required("Name: ")
    phone = input("Phone (optional): ").strip()
    email = input("Email (optional): ").strip()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print(f"Added {name}.")


def list_contacts(contacts):
    if not contacts:
        print("Your contact book is empty.")
        return
    print(f"\n--- All contacts ({len(contacts)}) ---")
    print_contacts(contacts)


def search_contacts(contacts):
    term = input("Search for (part of a name): ").strip().lower()
    if not term:
        print("Please type something to search for.")
        return
    numbers = []
    matches = []
    for index, contact in enumerate(contacts, start=1):
        if term in contact["name"].lower():
            numbers.append(index)
            matches.append(contact)
    if not matches:
        print("No contacts match that name.")
        return
    print(f"\n--- {len(matches)} match(es) ---")
    print_contacts(matches, numbers)


def edit_contact(contacts):
    if not contacts:
        print("Your contact book is empty.")
        return
    list_contacts(contacts)
    index = ask_number("Number of the contact to edit: ", len(contacts))
    if index is None:
        return
    contact = contacts[index]
    print("Press Enter to keep the current value.")
    name = input(f"Name [{contact['name']}]: ").strip()
    phone = input(f"Phone [{contact['phone']}]: ").strip()
    email = input(f"Email [{contact['email']}]: ").strip()
    if name:
        contact["name"] = name
    if phone:
        contact["phone"] = phone
    if email:
        contact["email"] = email
    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts):
    if not contacts:
        print("Your contact book is empty.")
        return
    list_contacts(contacts)
    index = ask_number("Number of the contact to delete: ", len(contacts))
    if index is None:
        return
    name = contacts[index]["name"]
    confirm = input(f"Delete {name}? (y/n): ").strip().lower()
    if confirm == "y":
        contacts.pop(index)
        save_contacts(contacts)
        print(f"Deleted {name}.")
    else:
        print("Cancelled.")


def show_menu():
    print("\n=== Contact book ===")
    print("1. Add a contact")
    print("2. List contacts")
    print("3. Search by name")
    print("4. Edit a contact")
    print("5. Delete a contact")
    print("6. Quit")


def main():
    contacts = load_contacts()
    if contacts:
        print(f"Loaded {len(contacts)} contact(s) from {JSON_FILE}.")

    while True:
        show_menu()
        choice = input("Choose 1-6: ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
