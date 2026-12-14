# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/1_Property.py
# Subject : OOP Piller - Encapsulation
# Description : Property - Getter, Setter
# =============================================================================

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    # Getter
    @property
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, amount):

        if amount >= 0:
            self._balance = amount

        else:
            print("Balance cannot be negative")

account = BankAccount(5000)

# Getter
print(account.balance)

# Setter
account.balance = 8000
print(account.balance)

# Invalid update
account.balance = -1000
print(account.balance)
