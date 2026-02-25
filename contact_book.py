import json
import os

class ContactBook:
    def __init__(self):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.filename = os.path.join(script_dir, "contact.json")
        try:
            with open(self.filename, "r") as file:
                self.contacts = json.load(file)
        except FileNotFoundError:
            self.contacts = {}
        except json.JSONDecodeError:
            self.contacts = {}
        
            
    
    def _save_contacts(self, contacts):
        with open(self.filename, "w") as file:
            json.dump(contacts, file, indent=4)

    def add_contact(self, name, phone, email):
        self.contacts[name] = {"phone": phone, "email": email}
        self._save_contacts(self.contacts)
        print(f"{name} added successfully.")

    def view_contacts(self):
        for key,inner_value in self.contacts.items():
            print(f"Name:{key}")
            for inner_key,value in inner_value.items():
                print(f"{inner_key}:{value}")  

    def search_contact(self,name):
        if name in self.contacts:
            print(f"\nName: {name}")
            for key, value in self.contacts[name].items():
                print(f"{key}: {value}")
        else:
            print("Contact not found")

    def delete_contact(self,name):
        if name in self.contacts:
            del self.contacts[name]
            self._save_contacts(self.contacts) 
            print(f"{name} deleted.")
    
        else:
            print("Contact not found") 

    def __str__(self):
        return f"ContactBook with {len(self.contacts)} contacts"

    

def main():
        book = ContactBook()
        print(book)   # ContactBook with 3 contacts
        # rest of menu...
        while True:
            print("\n===== CONTACT BOOK =====")
            print("1. Add Contact")
            print("2. View All Contacts")
            print("3. Search Contact")
            print("4. Delete Contact")
            print("5. Exit")
            
            choice = input("Choose option: ")
            
            if choice == "1":
                name = input("Enter name: ")
                phone_no = input("Enter phone no.: ")
                email = input("Enter email: ")
                book.add_contact(name,phone_no,email)
            elif choice == "2":
                book.view_contacts()
            elif choice == "3":
                name = input("Enter name: ")
                book.search_contact(name)
            elif choice == "4":
                name = input("Enter name: ")
                book.delete_contact(name)
            elif choice == "5":
                break

        
            
main()
