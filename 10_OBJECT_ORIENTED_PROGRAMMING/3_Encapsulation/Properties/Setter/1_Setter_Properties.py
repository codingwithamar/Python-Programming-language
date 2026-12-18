# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Setter_Properties.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Setter/1_Setter_Properties.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Setter (@name.setter)
# =============================================================================

class Person:
    def __init__(self, age):
        self.age = age                         # goes through the setter, so even the first value is checked

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise TypeError("age must be an integer")
        if not 0 <= value <= 150:
            raise ValueError("age must be between 0 and 150")
        self._age = value

p = Person(25)
p.age = 30
print(p.age)                                   # 30

for bad in (-5, "twenty", 200):
    try:
        p.age = bad
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)
# ValueError - age must be between 0 and 150
# TypeError - age must be an integer
# ValueError - age must be between 0 and 150
