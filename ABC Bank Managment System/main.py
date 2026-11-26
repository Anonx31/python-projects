# ============================================================
# ABC Bank — Simple Banking System (Console App)
# Features:
#   1. Check balance
#   2. Deposit money
#   3. Withdraw money
#   4. Check KYC documents
#   5. Update KYC documents
#   6. Quit
# ============================================================

# Global variable: stores the account balance (starts at 0)
balance = 0.0

# Global dictionary: stores KYC documents as {document_type: document_number}
kyc_documents = {}


# ------------------------------------------------------------
# Function: check_balance()
# Displays the current balance formatted to 2 decimal places.
# ------------------------------------------------------------
def check_balance():
    print(f"Your current balance is ₹{balance:.2f}")
    print("********************************")


# ------------------------------------------------------------
# Function: deposit(amount)
# Adds money to the balance if the amount is positive.
# Uses `global balance` so the change persists outside this function.
# ------------------------------------------------------------
def deposit(amount):
    global balance                      # Declare we're modifying the global variable
    if amount > 0:
        balance += amount               # Add amount to balance
        print(f"Amount ₹{amount:.2f} deposited successfully.")
    else:
        print("You can't deposit a negative or zero amount.")
    print("********************************")


# ------------------------------------------------------------
# Function: withdraw(amount)
# Removes money from the balance if:
#   - amount is positive
#   - balance is sufficient
# ------------------------------------------------------------
def withdraw(amount):
    global balance                      # Modify the global balance
    if amount <= 0:
        print("You can't withdraw a negative or zero amount.")
    elif amount > balance:
        print("Cannot withdraw. Insufficient balance.")
    else:
        balance -= amount               # Deduct amount from balance
        print(f"Amount ₹{amount:.2f} withdrawn successfully.")
    print("********************************")


# ------------------------------------------------------------
# Function: update_kyc(docs)
# Merges new documents (dict) into the global kyc_documents dict.
# Uses .update() so existing documents are preserved / overwritten.
# ------------------------------------------------------------
def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)          # Add/overwrite entries from `docs`


# ------------------------------------------------------------
# Function: check_kyc()
# Displays all KYC documents currently on file.
# If none, shows "KYC not done."
# ------------------------------------------------------------
def check_kyc():
    if len(kyc_documents) == 0:
        print("KYC not done.")
    else:
        print("KYC Documents:")
        for doc in kyc_documents:       # Iterate through dict keys
            print(f"{doc}: {kyc_documents[doc]}")
    print("********************************")


# ------------------------------------------------------------
# Main program — runs only when this file is executed directly
# (not when imported as a module)
# ------------------------------------------------------------
if __name__ == "__main__":
    # Welcome banner
    print("********************************")
    print("Welcome to ABC Bank")
    print("********************************")

    # Infinite loop — shows menu until user chooses Quit (6)
    while True:
        # ---- Display menu ----
        print("\n1. Check your balance")
        print("2. Deposit an amount")
        print("3. Withdraw an amount")
        print("4. Check KYC")
        print("5. Update KYC")
        print("6. Quit")

        # ---- Get user's choice ----
        choice = input("Enter your choice (1-6): ")
        print("********************************")

        # ---- Route to the correct action ----
        if choice == '1':
            check_balance()

        elif choice == '2':
            amt = float(input("Enter the amount to deposit: "))
            deposit(amt)

        elif choice == '3':
            amt = float(input("Enter the amount to withdraw: "))
            withdraw(amt)

        elif choice == '4':
            check_kyc()

        elif choice == '5':
            # Temporary dict to collect new KYC documents
            kyc_docs = {}
            n_documents = int(input("Enter the number of documents you want to add: "))

            # Loop to collect each document type + number
            for i in range(n_documents):
                key = input("Enter the document type: ")
                value = input("Enter the document number: ")
                kyc_docs[key] = value

            # Merge into global KYC dict
            update_kyc(kyc_docs)
            print("KYC updated successfully!")
            print("********************************")

        elif choice == '6':
            # Exit the loop
            print("Quitting. Have a nice day!")
            break

        else:
            # Invalid input fallback
            print("Invalid choice! Please try again.")
            print("********************************")

    # Runs after loop ends (user chose Quit)
    print("Thank you for banking with us.")