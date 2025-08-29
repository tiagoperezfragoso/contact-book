import json
from pathlib import Path

def menu():
    print("Welcome to your contact list!")
    print("1 - Add Contacts")
    print("2 - List Contacts")
    print("3 - Search Contacts")
    print("4 - Edit Contacts")
    print("5 - Delete Contacts")
    print("0 - Exit")

    option = int(input("Please, select an option:"))

    return option

contacts_file = Path(__file__).resolve().parent / "contacts.json"

def load_contacts():
    if contacts_file.exists():
        if contacts_file.stat().st_size == 0:
            # file exists but is empty
            return []
        with contacts_file.open("r", encoding="utf-8") as f:
            return json.load(f)   # safe to read because file has content
    else:
        return []  # no file yet

contacts = load_contacts()


def save_contacts(contacts):
    with open(contacts_file, "w") as file:
        json.dump(contacts, file, indent=4)

def repeat_menu():
    back = input("Do you want to go back to the Menu? (Yes/No)")
    if back.lower() == "yes":
        choice(menu())
    else:
        exit()

#create the function to add a new contact
def list_contact(list_contact):
    for item in contacts:
        print(f'Name: {item["name"]}, email: {item["email"]}, phone: {item["phone"]}')

    repeat_menu()


def add_contact(contact):

    new_contact_name = input("Insert the contact name: ")
    new_contact_email = input("Insert the contact email: ")
    new_contact_phone = input("Insert the contact phone: ")

    new_contact = {
        "name" : new_contact_name,
        "email": new_contact_email,
        "phone": new_contact_phone
    }

    contacts.append(new_contact)

    list_contact(contacts)
    save_contacts(contacts)

    repeat_menu()


def search_contacts(list_contact):
    contact = input("Insert the contact name to be searched: ")
    for item in contacts:
        if item["name"].lower() == contact.lower():
            print(f'Name: {item["name"]}, email: {item["email"]}, phone: {item["phone"]}')
        else:
            continue

    repeat_menu()

def update_contact(list_contacts):
    contact = input("Insert the contact name to be updated: ")
    change_option = input("Which will be updated?(name/email/phone)")
    new_data = input(f"Insert the new {change_option}: ")
    for item in contacts:
        if item["name"].lower() == contact.lower():
            item[change_option] = new_data
            print(f'The contact updated: ')
            print(f'Name: {item["name"]}, email: {item["email"]}, phone: {item["phone"]}')
        else:
            continue

    save_contacts(contacts)
    repeat_menu()

def delete_contact(list_contacts):
    contact = input("Insert the contact name to be deleted: ")
    new_contacts = []
    for item in contacts:
        if item["name"].lower() != contact.lower():
            new_contacts.append(item)
        else:
            confirmation = input(
                f'Are you sure that you want to delete this contact? "Name: {item["name"]}, email: {item["email"]}, phone: {item["phone"]}"(Yes/No)')
            if confirmation.lower() == "yes":
                print("Contato removido!")

    save_contacts(new_contacts)
    repeat_menu()


def choice(option):
    match option:
        case 1:
            add_contact(contacts)
        case 2:
            list_contact(contacts)
        case 3:
            search_contacts(contacts)
        case 4:
            update_contact(contacts)
        case 5:
            delete_contact(contacts)
        case 0:
            exit()

option = menu()
choice(option)