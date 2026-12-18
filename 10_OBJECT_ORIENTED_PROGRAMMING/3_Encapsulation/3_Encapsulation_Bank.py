# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Encapsulation_Bank.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/3_Encapsulation_Bank.py
# Subject : OOP Piller - Encapsulation
# Description : Complete Encapsulation Example – Bank Account
# =============================================================================

class BankAccount:

    def __init__(self, holder, account_number, balance):

        # Public attribute
        self.holder = holder

        # Protected-style attribute
        self._balance = balance

        # Private-style attribute
        self.__account_number = account_number

    # Getter
    @property
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = amount

    # Deposit method
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount")
            return

        self._balance += amount

        print("Deposit successful")

    # Withdraw method
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount")

        elif amount > self._balance:
            print("Insufficient balance")

        else:
            self._balance -= amount
            print("Withdrawal successful")

    # Display account information
    def display_account(self):

        print("Holder:", self.holder)
        print("Account Number:", self.__account_number)
        print("Balance:", self._balance)


# Create account
account = BankAccount("Amar", "123456789", 10000)

# Public attribute
print(account.holder)

# Property getter
print(account.balance)

# Deposit
account.deposit(5000)

# Withdraw
account.withdraw(2000)

# Property setter
account.balance = 20000

# Display final details
account.display_account()

