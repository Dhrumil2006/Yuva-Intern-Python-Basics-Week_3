phone_book = {}

def add_contact():
    name = input("Enter contact name: ").strip()
    number = input("Enter phone number: ").strip()
    if name:
        phone_book[name] = number
        print("Contact added successfully.")

def search_contact():
    name = input("Enter name to search: ").strip()
    if name in phone_book:
        print("Phone number:", phone_book[name])
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in phone_book:
        number = input("Enter new phone number: ").strip()
        phone_book[name] = number
        print("Contact updated successfully.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in phone_book:
        del phone_book[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")

while True:
    print("\n----- PHONE BOOK -----")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Number")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting Phone Book. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
