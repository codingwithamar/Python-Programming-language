# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Attributes/Types_Of_Attributes/Class_Attributes/1_Class_Attributes.py
# Subject : OOP Piller - Encapsulation - Types of Attributes
# Description : Attributes - Class Attributes
# =============================================================================

class Car:

    # Class attribute
    wheels = 4

    def __init__(self, brand, color):

        # Instance attributes
        self.brand = brand
        self.color = color

car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Black")

print(car1.wheels)
print(car2.wheels)

print(Car.wheels)
