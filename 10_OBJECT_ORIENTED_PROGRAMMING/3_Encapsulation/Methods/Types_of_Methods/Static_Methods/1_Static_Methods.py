# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Static_Methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Methods/Types_of_Methods/Static_Methods/1_Static_Methods.py
# Subject : OOP Piller - Encapsulation - Types of Methods
# Description : Methods - Static_Methods
# =============================================================================

class Car:
    @staticmethod
    def calculate_distance(speed, time):
        return speed * time

distance = Car.calculate_distance(60, 2)

print("Distance:", distance, "km")

