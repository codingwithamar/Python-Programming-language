# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Static_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/3_Static_Methods/3_Static_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Static Methods
# Description : Static Methods - Concept Examples
# =============================================================================

class Car:

    @staticmethod
    def calculate_speed(distance, time):
        speed = distance / time
        print("Speed:", speed, "km/h")

Car.calculate_speed(200, 4) # Speed: 50.0 km/h

