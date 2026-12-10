# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Instance_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/1_Instance_Methods/1i_Instance_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Instance Methods
# Description : Instant Methods - Basic Example
# =============================================================================

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("not enough balance")
        self.balance -= amount
        return self.balance

    def summary(self):
        return f"{self.owner}: {self.balance}"

acc = Account("Amar", 100)
print(acc.deposit(50))           # 150
print(acc.withdraw(30))          # 120
print(acc.summary())             # Amar: 120

