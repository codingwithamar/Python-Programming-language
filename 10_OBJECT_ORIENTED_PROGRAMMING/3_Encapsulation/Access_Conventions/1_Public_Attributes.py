# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Public_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Access_Conventions/1_Public_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Access Conventions in python - Public Attributes
# =============================================================================

#Public attributes can be accessed and modified normally.

class Student:
    def __init__(self):
        self.name = "Amar"

student = Student()

print(student.name)

student.name = "Rahul"

print(student.name)
