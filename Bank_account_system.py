# ------------------------------
# 1. Account class (model)
# ------------------------------

class Account:
    def __init__(self, account_number, owner_name, balance=0.0):
        """Initialize a new bank account."""
        self.account_number = account_number
        self.owner_name = owner_name
        self._balance = float(balance)

    def deposit(self, amount: float):
        """Deposit money into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float):
        """Withdraw money from the account."""
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive and greater than zero.")
        if amount > self._balance:
            raise ValueError("Insufficient funds for withdrawal.")
        self._balance -= amount

    @property
    def balance(self) -> float:
        """Return the current balance (read-only)."""
        return self._balance

    def __str__(self) -> str:
        return f"Account({self.account_number}, owner: {self.owner_name}, balance: {self._balance:.2f})"
                
 
# ------------------------------
# 2. Bank class (manager)
# ------------------------------

class Bank:
    def __init__(self):
        """Manage multiple bank accounts."""
        self.accounts: dict[str, Account] = {}

    def create_account(self, account_number, owner_name, initial_deposit=0.0):
        """Create and store a new bank account."""
        if account_number in self.accounts:
            raise ValueError("Account number already exists.")
        account = Account(account_number, owner_name, initial_deposit)
        self.accounts[account_number] = account
        return account

    def get_account(self, account_number):
        """Return the account if it exists, otherwise None."""
        return self.accounts.get(account_number)

    def deposit_to_account(self, account_number, amount):
        """Deposit money into a specific account."""
        account = self.get_account(account_number)
        if not account:
            raise ValueError("Account not found.")
        account.deposit(amount)
        return account

    def withdraw_from_account(self, account_number, amount):
        """Withdraw money from a specific account."""
        account = self.get_account(account_number)
        if not account:
            raise ValueError("Account not found.")
        account.withdraw(amount)
        return account

    def get_balance(self, account_number):
        """Return the balance of a specific account."""
        account = self.get_account(account_number)
        if not account:
            raise ValueError("Account not found.")
        return account.balance

    def list_accounts(self):
        """Return a list of all accounts in the bank."""
        return list(self.accounts.values())
    
# ------------------------------
# 3. Helper functions (input safely lene ke liye)
# ------------------------------

def prompt_float(message):
    """
    User se float number safely lene ke liye helper.
    Bar bar try/except likhne ki jagah ek hi jagah pe logic rakha.
    """
    
    while True:
        try:
            value = float(input(message))  # Prompt user for input and convert to float
            return value  # Return the float value if conversion is successful
        except ValueError:
            print("Invalid input. Please enter a valid number.")  # Print error message if conversion fails
            


def prompt_non_empty_string(message):
    """Prompt for a non-empty string."""

    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty.")
        
        
        
# ------------------------------
# 4. UI layer: menu handlers             #UI layer mean user interface layer
# ------------------------------

def handle_create_account(bank):
    print("\n --- Create new account ---")
    account_number = prompt_non_empty_string("Enter account number: ")
    owner_name = prompt_non_empty_string("Enter account holder name: ")
    opening_balance = prompt_float("Enter opening balance (can be 0): ")

    try:
        account = bank.create_account(account_number, owner_name, opening_balance)
        print(f"Account successfully created: {account}")
    except ValueError as e:
        print(f"Error: {e}")
        
        
def handle_deposit(bank):
    print("\n --- Deposit ---")
    account_number = prompt_non_empty_string("Account number: ")
    amount = prompt_float("Deposit amount: ")

    try:
        account = bank.deposit_to_account(account_number, amount)
        print(f"Deposit successful. New balance: {account.balance}")
    except ValueError as e:
        print(f"Error: {e}")
        
        
        
def handle_withdraw(bank):
    print("\n --- Withdraw ---")
    account_number = prompt_non_empty_string("Account number: ")
    amount = prompt_float("Withdraw amount: ")

    try:
        account = bank.withdraw_from_account(account_number, amount)
        print(f"Withdraw successful. New balance: {account.balance}")
    except ValueError as e:
        print(f"Error: {e}")
        
        
        
def handle_check_balance(bank):
    print("\n --- Check balance ---")
    account_number = prompt_non_empty_string("Account number: ")

    try:
        balance = bank.get_balance(account_number)
        print(f"Current balance: {balance}")
    except ValueError as e:
        print(f"Error: {e}")
        
        
def handle_list_accounts(bank):
    print("\n --- List all accounts ---")
    accounts = bank.list_accounts()
    if not accounts: 
        print ("No accounts found.")
    else:
        for acc in accounts:
            print(f" - {acc.account_number}, owner: {acc.owner_name}, balance: {acc.balance}")
            
            
            
# ------------------------------
# 5. Main loop
# ------------------------------



def main():
    bank = Bank()             # Create a Bank instance (manages multiple accounts)
    
    while True:              #main loop to display menu and handle user choices
        print("\n==============================")
        print("   BANK ACCOUNT SYSTEM")
        print("==============================")
        print("1. Naya account create karein")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check balance")
        print("5. List all accounts")
        print("6. Exit")
        choice = input("Apna choice enter karein (1-6): ").strip()
        
        
        if choice == "1":
            handle_create_account(bank)
        elif choice == "2":
            handle_deposit(bank)
        elif choice == "3":
            handle_withdraw(bank)
        elif choice == "4":
            handle_check_balance(bank)
        elif choice == "5":
            handle_list_accounts(bank)
        elif choice == "6":
            print("👋 Program se exit ho rahe hain.")
            break
        else:
            print("Invalid choice. choose option 1-6.")    
            
if __name__ == "__main__":
    main()
             
        
        
   