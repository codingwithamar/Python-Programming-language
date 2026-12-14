# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Encapsulation_Property_NameMangling.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/3_Encapsulation_Property_NameMangling.py
# Subject : OOP Piller - Encapsulation
# Description : Encapsulation - Property and Name Mangling
# =============================================================================

class Account:
    def __init__(self, balance=0):
        self.__pin = "1234"              # name mangling → _Account__pin
        self._balance = 0
        self.balance = balance           # goes through the setter below

    @property
    def balance(self):                   # getter
        return self._balance

    @balance.setter
    def balance(self, value):            # setter with validation
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value

a = Account(500)
a.balance = 700                          # looks like a normal attribute
print(a.balance)                         # 700
# a.balance = -1                         # ValueError
print(a.__dict__)                        # {'_Account__pin': '1234', '_balance': 700}
print(a._Account__pin)                   # 1234  (mangling is not real security)
