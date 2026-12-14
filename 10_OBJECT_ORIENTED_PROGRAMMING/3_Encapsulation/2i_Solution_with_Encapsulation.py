# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_Solution_with_Encapsulation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/2i_Solution_with_Encapsulation.py
# Subject : OOP Piller - Encapsulation
# Description : With encapsulation, we can control how the balance is modified.
# =============================================================================

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance          # _ means "internal, please don't touch"

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount

    def get_balance(self):
        return self._balance

a = Account("Amar", 500)
a.deposit(200)
print(a.get_balance())    # 700