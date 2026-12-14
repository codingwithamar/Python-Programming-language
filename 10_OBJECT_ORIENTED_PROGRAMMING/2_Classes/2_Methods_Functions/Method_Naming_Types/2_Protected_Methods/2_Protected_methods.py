# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Protected_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/2_Protected_Methods/2_Protected_methods.py
# Subject : Classes / Methods / Methods Naming Types / Protected Method
# Description : Protected Methods - Concept Example
# =============================================================================

class Car:
    def _gear(self):    # Protected Style Methods
        print("Car in 3rd Gear")

car = Car()
car._gear()

