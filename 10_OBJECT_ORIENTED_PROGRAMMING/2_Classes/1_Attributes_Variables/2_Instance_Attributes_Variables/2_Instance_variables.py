# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Instance_variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1_Instance_variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Attributes/Variables
# Description : Instance Attributes/Variables - Basic Example
# =============================================================================

class Car:

    def __init__(self, brand, color, speed):

        # Instance variables
        self.brand = brand
        self.color = color
        self.speed = speed

# Create two objects
car1 = Car("Toyota", "Red", 100)
car2 = Car("BMW", "Blue", 150)

# Access instance variables
print(car1.brand)
print(car2.brand)

print(car1.color)
print(car2.color)

print(car1.speed)
print(car2.speed)

