# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Protected_and_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/Protected_and_Private_Methods/Protected_and_Private_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods
# Description : Protected and Private Methods - Concept Example
# =============================================================================

class Demo:
    def _protected_method(self):
        print("Protected method")

    def __private_method(self):
        print("Private method")

obj = Demo()

obj._protected_method()   # Works
# obj.__private_method()  # AttributeError

