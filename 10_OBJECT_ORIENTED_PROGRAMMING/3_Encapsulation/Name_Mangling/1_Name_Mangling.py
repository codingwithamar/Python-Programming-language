# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Name_Mangling.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Name_Mangling/1_Name_Mangling.py
# Subject : OOP Piller - Encapsulation
# Description : Name Mangling
# =============================================================================

class Student:
    def __init__(self):
        self.__marks = 85

student = Student()
print(student._Student__marks)

