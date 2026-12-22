# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 0_Deleter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Deleter/0_Deleter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Deleter (@name.deleter) - Concept
# =============================================================================

class Car:

    def __init__(self, speed):
        self.__speed = speed

    @property
    def speed(self):
        return self.__speed

    @speed.deleter
    def speed(self):
        del self.__speed

car = Car(100)

print(car.speed)

del car.speed

print(car.speed)

