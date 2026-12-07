# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_OOP_Car_Example.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/1_OOP_Fundamentals/1_OOP_Car_Example.py
# Subject : Object Oriented Programming
# Description : OOP Car Example For fundamentals Concept Understanding
# =============================================================================

# Variable
company = "Toyota"

# Class
class Car:

    # Class Attribute
    wheels = 4

    # Instance Attributes
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    # Instance Methods
    def start(self):
        print(self.brand, "Started")

    def show_details(self):
        print(self.brand, self.color)

    # Class Method
    @classmethod
    def show_wheels(cls):
        print("Wheels:", cls.wheels)

# Objects
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Blue")

# Accessing Attributes
print(car1.brand)
print(car2.color)

# Calling Instance Methods
car1.start()
car2.show_details()

# Calling Class Method
Car.show_wheels()
