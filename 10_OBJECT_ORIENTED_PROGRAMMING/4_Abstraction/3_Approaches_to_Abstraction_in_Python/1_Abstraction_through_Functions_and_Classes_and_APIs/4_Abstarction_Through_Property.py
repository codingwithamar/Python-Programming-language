# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4_Abstarction_Through_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/4_Abstarction_Through_Property.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Property
# =============================================================================

class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


rectangle = Rectangle(10, 5)

print(rectangle.area)
