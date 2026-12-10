# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Class_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/2_Class_Methods/1_Class_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Class Methods
# Description : Class Methods - Concept Example
# =============================================================================

class Car:
    wheels = 4

    @classmethod
    def display_wheels(cls):
        print("Number of wheels:", cls.wheels)  # Number of wheels: 4

Car.display_wheels()


