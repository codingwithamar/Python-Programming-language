# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3i_Static_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/3_Static_Methods/3i_Static_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Static Methods
# Description : Static Methods - Basic Examples
# =============================================================================

class MathTools:
    @staticmethod
    def is_even(n):
        return n % 2 == 0

print(MathTools.is_even(4))   # True   (no object needed)
print(MathTools().is_even(3))   # False  (also works through an object)

