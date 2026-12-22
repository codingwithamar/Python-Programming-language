# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_getter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Getter/3_getter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Getter (@property) - Concept
# =============================================================================

class Car:

    def __init__(self, speed):
        self.__speed = speed

    @property
    def speed(self):
        return self.__speed

car = Car(100)

print(car.speed)
