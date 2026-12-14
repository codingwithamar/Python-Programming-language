# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Solution_with_Encapsulation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/2_Solution_with_Encapsulation.py
# Subject : OOP Piller - Encapsulation
# Description : With encapsulation, we can control how the balance is modified.
# =============================================================================

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")

    def get_balance(self):
        return self._balance

account = BankAccount(5000)
account.deposit(2000)
print("Balance:", account.get_balance())

