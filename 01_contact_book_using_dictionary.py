contacts = {}


def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone number cannot be empty.")
    else:
        contacts[name] = phone
        print("Contact added successfully.")


def search_contact():
    name = input("Enter the name to search: ").strip()

    if name in contacts:
        print("Phone number:", contacts[name])
    else:
        print("Contact not found.")


def update_contact():
    name = input("Enter the name to update: ").strip()

    if name in contacts:
        phone = input("Enter the new phone number: ").strip()
        if phone:
            contacts[name] = phone
            print("Contact updated successfully.")
        else:
            print("Phone number cannot be empty.")
    else:
        print("Contact not found.")


def delete_contact():
    name = input("Enter the name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


def display_contacts():
    if not contacts:
        print("The contact book is empty.")
        return

    print("\\nCONTACT BOOK")
    for name, phone in contacts.items():
        print(name, ":", phone)


def main():
    while True:
        print("\\n----- CONTACT BOOK -----")
        print("1. Add contact")
        print("2. Search contact")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. Display all contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            display_contacts()
        elif choice == "6":
            print("Closing contact book.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
