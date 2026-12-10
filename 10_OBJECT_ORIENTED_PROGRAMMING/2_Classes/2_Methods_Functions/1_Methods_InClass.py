# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Methods_InClass.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/1_Methods_InClass.py
# Subject : Object Oriented Proggramming / Classes / Behaviours(Methods)
# Description : Methods in Classes - Concept Example
# =============================================================================

class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says Woof!"

d = Dog("Tommy")
print(d.bark())                  # Tommy says Woof!
print(Dog.bark(d))               # Tommy says Woof!   (the same call, written out)
print(type(Dog.bark).__name__)   # function
print(type(d.bark).__name__)     # method

