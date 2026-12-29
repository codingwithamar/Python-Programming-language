# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Abstraction_Through_Function.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/3_Abstraction_Through_Function.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Class
# =============================================================================

class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)


rectangle = Rectangle(10, 5)

print(rectangle.calculate_area())
print(rectangle.calculate_perimeter())

