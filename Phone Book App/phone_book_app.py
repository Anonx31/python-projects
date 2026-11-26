# ============================================================
# Contact Directory — Console App (Object-Oriented)
# Features:
#   - Add contacts
#   - Display all contacts
#   - Search for a contact by name
#   - Validate phone numbers
# ============================================================


class Contact:
    # Class-level list (shared by ALL Contact instances)
    # Every new Contact object automatically appends itself here.
    phone_directory = []

    # --------------------------------------------------------
    # Constructor: creates a Contact and auto-adds to directory
    # --------------------------------------------------------
    def __init__(self, name, phone_number):
        self.name = name                                # Instance attribute: name
        self.phone = phone_number                       # Instance attribute: phone
        Contact.phone_directory.append(self)            # Register in class list

    # --------------------------------------------------------
    # Instance method: return formatted info about this contact
    # --------------------------------------------------------
    def show_contact(self):
        return f"Name: {self.name}, Contact number: {self.phone}"

    # --------------------------------------------------------
    # Class method: display ALL contacts in the directory
    # Uses `cls` so it works via the class (not an instance)
    # --------------------------------------------------------
    @classmethod
    def show_all_contact(cls):
        if len(cls.phone_directory) == 0:
            print("No contacts found in the direcrory!")   # (typo: 'directory')
        else:
            print("All contacts found in the directory")
            for contact in cls.phone_directory:            # Iterate all saved contacts
                print(contact.show_contact())

    # --------------------------------------------------------
    # Class method: search a contact by name (case-insensitive)
    # Returns the phone number if found, else a not-found message
    # --------------------------------------------------------
    @classmethod
    def search_contact(cls, search_name):
        for contact in cls.phone_directory:
            if contact.name.lower() == search_name.lower():  # Case-insensitive match
                return contact.phone

        return f"No contact found for {search_name}"

    # --------------------------------------------------------
    # Static method: validate phone number
    # Rules: at least 8 characters, all digits
    # Does NOT need `self` or `cls` — pure utility function
    # --------------------------------------------------------
    @staticmethod
    def validate_phone_number(number):
        if len(number) >= 8 and number.isdigit():
            return True
        else:
            return False


# ============================================================
# Main program — collect contacts from user input
# ============================================================

# Ask user how many contacts to add
n_contacts = int(input("How many contacts do you want to add?: "))

# Loop to collect each contact
for i in range(n_contacts):
    name = input("Enter the name of the contact: ")
    phone_number = input("Enter the phone number: ")

    # Validate BEFORE creating a Contact object
    if Contact.validate_phone_number(phone_number):
        Contact(name, phone_number)                     # Auto-added to directory
    else:
        print(f"Invalid phone number for {name}, phone number should be atleast 8 digits and should only contain numbers")

# Display all contacts after collecting input
Contact.show_all_contact()