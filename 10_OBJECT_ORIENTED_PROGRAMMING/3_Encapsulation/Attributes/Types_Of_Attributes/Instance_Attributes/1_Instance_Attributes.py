# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Instance_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Attributes/Types_Of_Attributes/Instance_Attributes/1_Instance_Attributes.py
# Subject : OOP Piller - Encapsulation - Types of Attributes
# Description : Attributes - Instance Attributes
# =============================================================================

class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Black")

print(car1.brand)
print(car1.color)

print(car2.brand)
print(car2.color)
