# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4_Special_Dunder_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/4_Special_Dunder_Methods/4_Special_Dunder_methods.py
# Subject : Classes / Methods / Methods Naming Types / Special Dunder Method
# Description : Special dunder Methods - Concept Example
# =============================================================================

class Car:
    def __init__(self, brand):
        self.brand = brand

    def __str__(self):
        return f"Car brand: {self.brand}"

car = Car("BMW")

print(car)

