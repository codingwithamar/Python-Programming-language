# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_Class_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/2_Class_Methods/1i_Class_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Class Methods
# Description : Class Methods - Basic Example
# =============================================================================

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):               # an alternative constructor
        return cls((f - 32) * 5 / 9)

    @classmethod
    def freezing(cls):
        return cls(0)

t = Temperature.from_fahrenheit(212)
print(t.celsius)                               # 100.0
print(Temperature.freezing().celsius)          # 0

