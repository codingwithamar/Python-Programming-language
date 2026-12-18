# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_Protected_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Access_Conventions/2i_Protected_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Access Conventions in python - Protected Attributes (Single Underscore)
# =============================================================================

class Car:

    def __init__(self, brand, speed):
        self.brand = brand
        self._speed = speed

car1 = Car("Toyota", 100)

print(car1.brand)
print(car1._speed)

