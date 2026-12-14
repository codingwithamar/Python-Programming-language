# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Why_Encapsulation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/1_Why_Encapsulation.py
# Subject : OOP Piller - Encapsulation
# Description : Why do we need Encapsulation?
# =============================================================================

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

account = BankAccount(5000)

# Directly modifying the balance
account.balance = -10000

print(account.balance)

