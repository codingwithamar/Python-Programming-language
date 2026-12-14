# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Protected_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Access_Conventions/2_Protected_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Access Conventions in python - Protected Attributes (Single Underscore)
# =============================================================================

# _marks is accessible from outside the class, but the underscore communicates that it is intended as a non-public implementation detail.

class Student:
    def __init__(self):
        self._marks = 85

student = Student()
print(student._marks)

