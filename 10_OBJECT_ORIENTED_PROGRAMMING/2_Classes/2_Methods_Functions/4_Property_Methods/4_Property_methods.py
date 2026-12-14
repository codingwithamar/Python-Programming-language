# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4_Property_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/4_Property_Methods/4_Property_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Property Methods
# Description : Property Methods - Concept Examples
# =============================================================================

class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self._price = price

    @property
    def price(self):
        return self._price

car = Car("BMW", 5000000)

print(car.price)
