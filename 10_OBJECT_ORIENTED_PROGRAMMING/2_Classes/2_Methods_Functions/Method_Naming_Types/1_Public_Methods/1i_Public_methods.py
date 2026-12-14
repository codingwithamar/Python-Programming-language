# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Public_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/1_Public_Methods/1i_Public_methods.py
# Subject : Classes / Methods / Methods Naming Types / Public Method
# Description : Public Methods - Basic Example
# =============================================================================

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):             # public
        self.balance += amount
        return self.balance

    def summary(self):                     # public
        return f"{self.owner}: {self.balance}"

acc = Account("Amar", 100)
print(acc.deposit(50))                     # 150
print(acc.summary())                       # Amar: 150

