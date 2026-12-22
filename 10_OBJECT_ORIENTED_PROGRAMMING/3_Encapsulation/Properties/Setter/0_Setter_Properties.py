# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 0_Setter_Properties.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Setter/0_Setter_Properties.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Setter (@name.setter) - Concept
# =============================================================================

class Car:

    def __init__(self, speed):
        self.__speed = speed

    @property
    def speed(self):
        return self.__speed

    @speed.setter
    def speed(self, value):
        if value >= 0:
            self.__speed = value
        else:
            print("Invalid speed!")

car = Car(100)

car.speed = 150
print(car.speed)

car.speed = -50
print(car.speed)
