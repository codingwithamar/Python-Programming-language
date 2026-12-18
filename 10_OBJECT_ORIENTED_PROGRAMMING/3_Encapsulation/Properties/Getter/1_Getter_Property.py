# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Getter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Getter/1_Getter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Getter (@property)
# =============================================================================

class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    @property
    def area(self):                            # no stored "area": it is calculated
        return self.w * self.h

r = Rectangle(3, 4)
print(r.area)                                  # 12
r.w = 5
print(r.area)                                  # 20   (always up to date)

