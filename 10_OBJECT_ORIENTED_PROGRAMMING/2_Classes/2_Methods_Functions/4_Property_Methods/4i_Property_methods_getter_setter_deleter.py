# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4i_Property_methods_getter_setter_deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/4_Property_Methods/4i_Property_methods_getter_setter_deleter.py
# Subject : Object Oriented Proggramming / Classes / Methods / Property Methods
# Description : Property Methods - Getter, Setter, Deleter Examples
# =============================================================================

class Car:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):                 # Getter
        return self._price

    @price.setter
    def price(self, value):          # Setter
        if value > 0:
            self._price = value

    @price.deleter
    def price(self):                 # Deleter
        del self._price

car = Car(5000000)

print(car.price)

car.price = 6000000
print(car.price)

del car.price

