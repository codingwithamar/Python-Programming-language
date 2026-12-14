# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Private_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Access_Conventions/3_Private_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Access Conventions in python - Private-like Attributes (Double Underscore)
# =============================================================================

class Student:
    def __init__(self):
        self.__marks = 85

student = Student()

# This causes AttributeError
print(student.__marks)
