# Simple Phone Book Using Dictionary and Functions

contacts = {}

# Function to add contact
def add_contact():
    name = input("Enter contact name: ")
    number = input("Enter phone number: ")

    contacts[name] = number

    print("Contact added successfully!")


# Function to search contact
def search_contact():
    name = input("Enter name to search: ")

    if name in contacts:
        print("Name:", name)
        print("Phone Number:", contacts[name])
    else:
        print("Contact not found!")


# Function to update contact
def update_contact():
    name = input("Enter name to update: ")

    if name in contacts:
        number = input("Enter new phone number: ")
        contacts[name] = number
        print("Contact updated successfully!")
    else:
        print("Contact not found!")


# Function to delete contact
def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


# Main menu
while True:

    print("\n===== PHONE BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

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
        print("Thank you for using Phone Book!")
        break

    else:
        print("Invalid choice! Try again.")
