# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4ii_Property_methods_getter_setter_deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/4_Property_Methods/4ii_Property_methods_getter_setter_deleter.py
# Subject : Object Oriented Proggramming / Classes / Methods / Property Methods
# Description : Property Methods - Getter, Setter, Deleter Examples
# =============================================================================

class Circle:
    def __init__(self, radius):
        self.radius = radius    # goes through the setter below

    @property
    def radius(self):           # getter
        return self._radius

    @radius.setter
    def radius(self, value):    # setter with a check
        if value <= 0:
            raise ValueError("radius must be positive")
        self._radius = value

    @property
    def area(self):            # read-only, calculated
        return round(3.14159 * self._radius ** 2, 2)

c = Circle(2)
print(c.radius, c.area)        # 2 12.57   (no brackets)

c.radius = 3
print(c.area)                  # 28.27     (calculated again)

try:
    c.radius = -1
except ValueError as error:
    print(error)               # radius must be positive

try:
    c.area = 5
except AttributeError:
    print("area is read-only") # area is read-only

