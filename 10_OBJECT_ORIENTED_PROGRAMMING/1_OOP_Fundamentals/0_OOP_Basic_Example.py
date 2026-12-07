# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : OOP_Basic_Example.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/10_Classes_in_Python/1_Introduction_of_Classes/OOP_Basic_Example.py
# Subject : OBJECT ORIENTED PROGRAMMING
# Description : Basic Example of Class and Object Conceptual Example
# =============================================================================

# Define a class
class Car:
    # Constructor
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    # Method
    def start(self):
        print(self.brand, "car is starting")

    def display_info(self):
        print("Brand:", self.brand)
        print("Color:", self.color)

# Create objects
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Black")

# Access object methods
car1.display_info()
car1.start()

print()

car2.display_info()
car2.start()




class Car:

    country = "Japan"

    @classmethod
    def show_country(cls):
        print(cls.country)


Car.show_country()