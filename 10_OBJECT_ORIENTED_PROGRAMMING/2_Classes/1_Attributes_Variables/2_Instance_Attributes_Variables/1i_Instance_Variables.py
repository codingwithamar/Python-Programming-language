# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Instance_Variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1i_Instance_Variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Variables
# Description : Instance Attributes/Variables - Basic Example
# =============================================================================

class Dog:
    def __init__(self, name, age):
        self.name = name              # instance variable
        self.age = age                # instance variable

    def birthday(self):
        self.age += 1                 # change the object's own data

a = Dog("Tommy", 3)
b = Dog("Rex", 5)

print(a.name, a.age)                  # Tommy 3
print(b.name, b.age)                  # Rex 5

a.birthday()
print(a.age, b.age)                   # 4 5     (only a changed)

a.name = "Tom"                        # change from outside
print(a.name, b.name)                 # Tom Rex
