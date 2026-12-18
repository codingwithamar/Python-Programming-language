# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Class_Methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Methods/Types_of_Methods/Class_Methods/1_Class_Methods.py
# Subject : OOP Piller - Encapsulation - Types of Methods
# Description : Methods - Class_Methods
# =============================================================================

class Car:

    wheels = 4

    @classmethod
    def show_wheels(cls):
        print("Number of wheels:", cls.wheels)

Car.show_wheels()
