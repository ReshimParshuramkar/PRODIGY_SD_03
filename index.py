import json
import os

FILE_NAME = "contacts.json"

# Load contacts from file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add new contact
def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("✅ Contact added successfully!\n")

# View all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.\n")
        return

    print("\n📒 Contact List:")
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}\n")

# Edit contact
def edit_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    try:
        choice = int(input("Enter contact number to edit: "))
        if 1 <= choice <= len(contacts):
            contact = contacts[choice - 1]

            print("Leave blank to keep old value.")
            new_name = input(f"Enter new name ({contact['name']}): ")
            new_phone = input(f"Enter new phone ({contact['phone']}): ")
            new_email = input(f"Enter new email ({contact['email']}): ")

            if new_name:
                contact['name'] = new_name
            if new_phone:
                contact['phone'] = new_phone
            if new_email:
                contact['email'] = new_email

            save_contacts(contacts)
            print("✅ Contact updated successfully!\n")
        else:
            print("Invalid choice.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Delete contact
def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    try:
        choice = int(input("Enter contact number to delete: "))
        if 1 <= choice <= len(contacts):
            contacts.pop(choice - 1)
            save_contacts(contacts)
            print("🗑️ Contact deleted successfully!\n")
        else:
            print("Invalid choice.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("====== Contact Management System ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
