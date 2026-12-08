# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Class.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Class.py
# Subject : Object Oriented Programming - Classes
# Description : Creating Class Object
# =============================================================================

class Car:
    brand = "Toyota"

    def start(self):
        print("Car is starting")

# Create an object
car1 = Car()

# Access attribute
print(car1.brand)

# Call method
car1.start()

'''
OUTPUT :
Toyota
Car is starting
'''


