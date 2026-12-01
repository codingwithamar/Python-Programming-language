# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Object_oriented_Programming copy.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/3_Object_oriented_Programming copy.py
# Subject : Python Programming Paradigms
# Description : Object Oriented Programming - Concept Example
# =============================================================================

class BankAccount:
    def __init__(self, balance):
        self.balance = balance


    def deposit(self, amount):
        self.balance += amount


    def display(self):
        print(self.balance)


acc = BankAccount(1000)
acc.deposit(500)
acc.display()
