# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Instance_Methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Methods/Types_of_Methods/Instance_Methods/1_Instance_Methods.py
# Subject : OOP Piller - Encapsulation - Types of Methods
# Description : Methods - Instance_Methods
# =============================================================================

class Car:
    def __init__(self, brand):
        self.brand = brand

    # Instance method
    def start(self):
        print(self.brand, "is starting")

car1 = Car("Toyota")
car2 = Car("BMW")

car1.start()
car2.start()
