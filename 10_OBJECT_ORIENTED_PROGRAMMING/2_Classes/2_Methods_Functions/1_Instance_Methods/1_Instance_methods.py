# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Instance_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/1_Instance_Methods/1_Instance_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Instance Methods
# Description : Instant Methods - Concept Example
# =============================================================================

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def display(self):
        print("Brand:", self.brand)
        print("Color:", self.color)

car1 = Car("BMW", "Black")
car2 = Car("Audi", "White")

car1.display()      #Equivalent - Car.display(car1)
car2.display()      #Equivalent - Car.display(car2)

