# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3ii_Object_oriented_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/3ii_Object_oriented_Programming.py
# Subject : Python Programming Paradigms
# Description : Object Oriented Programming - Advanced Example
# =============================================================================

from abc import ABC, abstractmethod

class Payment(ABC):                              # abstraction
    @abstractmethod
    def pay(self, amount):
        ...

class Card(Payment):                             # inheritance
    def pay(self, amount):
        return f"Card paid {amount}"

class Upi(Payment):
    def pay(self, amount):
        return f"UPI paid {amount}"

class Checkout:                                  # composition: Checkout HAS a payment method
    def __init__(self, method):
        self._method = method                    # encapsulation

    def run(self, amount):
        return self._method.pay(amount)          # polymorphism: any Payment works

for method in (Card(), Upi()):
    print(Checkout(method).run(100))
# Card paid 100
# UPI paid 100
