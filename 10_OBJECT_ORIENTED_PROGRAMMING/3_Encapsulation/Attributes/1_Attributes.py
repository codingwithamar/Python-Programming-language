# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Attributes/1_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Attributes
# =============================================================================

class Car:
    def __init__(self, brand, color, model, speed):

        self.brand = brand
        self.color = color
        self.model = model
        self.speed = speed

# Creating object
car1 = Car("Toyota", "Red", "Fortuner", 100)

# Accessing attributes
print(car1.brand)
print(car1.color)
print(car1.model)
print(car1.speed)
