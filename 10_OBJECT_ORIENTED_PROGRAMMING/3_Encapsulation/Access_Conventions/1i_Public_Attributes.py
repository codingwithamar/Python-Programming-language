# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Public_Attributes.py
# Subject : OOP Piller - Encapsulation
# Description : Access Conventions in python - Public Attributes
# =============================================================================

class Car:
    def __init__(self, brand):
        self.brand = brand

car1 = Car("Toyota")

# Access outside the class
print(car1.brand)

# Modify outside the class
car1.brand = "BMW"

print(car1.brand)

