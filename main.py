import datetime

# --- Global Variables and Constants ---
user_pin = 4190
current_balance = 10000.00
transaction_history = []

# --- Functions ---

def pin_authentication():
    attempts = 0
    while attempts < 3:
        try:
            pin = int(input("Enter your pin>>>"))
            if pin == user_pin:
                print("Login Successful")
                return True
            else:
                print("Authentication Failed. Try again.")
                attempts += 1
        except ValueError:
            print("Invalid pin - Try again!")
            attempts += 1
    print("Too many failed attempts. Exiting.")
    return False

def print_receipt(transaction):
    print("\n" + "-"*30)
    print("ATM RECEIPT")
    print(f"Transaction: {transaction['type']}")
    print(f"Amount: GHS {transaction['amount']:.2f}")
    print(f"Balance: GHS {transaction['balance']:.2f}")
    print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-"*30)

def show_transaction_history():
    if not transaction_history:
        print("\nNo transactions yet.")
    else:
        print("\n" + "="*30)
        print("      Transaction History")
        print("="*30)
        for transaction in transaction_history:
            print(f"Type: {transaction['type']}, Amount: GHS {transaction['amount']:.2f}, "
                  f"Balance: GHS {transaction['balance']:.2f}, Date: {transaction['timestamp']}")
        print("="*30)

def withdrawal():
    global current_balance
    try:
        amount = float(input("Enter the amount>>>"))
        if amount <= 0:
            print("Invalid Entry. Amount must be positive.")
        elif amount > current_balance:
            print("Insufficient balance")
        else:
            current_balance -= amount
            # Log transaction
            transaction = {
                "type": "Withdrawal",
                "amount": amount,
                "balance": current_balance,
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            transaction_history.append(transaction)
            print_receipt(transaction)
            print("\nWithdrawal successful, please take your card")
    except ValueError:
        print("Invalid input. Please enter a numerical value.")

def deposit():
    global current_balance
    try:
        amount = float(input("Enter the amount to deposit>>>"))
        if amount <= 0:
            print("Invalid Entry. Amount must be positive.")
        else:
            current_balance += amount
            transaction = {
                "type": "Deposit",
                "amount": amount,
                "balance": current_balance,
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            transaction_history.append(transaction)
            print_receipt(transaction)
            print("\nDeposit successful.")
    except ValueError:
        print("Invalid input. Please enter a numerical value.")

def choices():
    while True:
        print("\n--- Main Menu ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Transaction History")
        print("5. Exit")

        options = input("choose an option >>>")
        if options == "1":
            print(f"\nYour balance is GHS {current_balance:.2f}")
        elif options == "2":
            deposit()
        elif options == "3":
            withdrawal()
        elif options == "4":
            show_transaction_history()
        elif options == "5":
            print("\nThank you for using the MEST ATM. Goodbye!")
            break
        else:
            print("\nChoose from the options")

print("---WELCOME TO MEST ATM---")
print("Please insert your atm card.")

user_name = input("Enter your name >>>\n")
try:
    user_card_number = int(input("Enter serial number>>>\n"))
except ValueError:
    print("Invalid card number. Exiting.")
else:
    if pin_authentication():
        choices()