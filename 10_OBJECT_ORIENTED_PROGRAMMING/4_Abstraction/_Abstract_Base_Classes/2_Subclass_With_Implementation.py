# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Subclass_With_Implementation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Abstract_Base_Classes/2_Subclass_With_Implementation.py
# Subject : OOP Piller - Abstraction
# Description : Characteristics of Abstract Base Classes
# =============================================================================

'''
-------------------------------------------------------------------------------
Case 1: Abstract class instantiation
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


vehicle = Vehicle()

####TypeError: Can't instantiate abstract class Vehicle ...
------------------------------------------------------------------------------
Case 2: Subclass without implementation
class Car(Vehicle):
    pass


car = Car()

####TypeError: Can't instantiate abstract class Car ...
----------------------------------------------------------------------------------
'''

# Case 3: Subclass with implementation
class Car(Vehicle):

    def start(self):
        print("Car started")

car = Car()
car.start()
#----------------------------------------------------------------------------------

# Case 4: ABC without abstract methods
from abc import ABC

class Vehicle(ABC):
    pass


vehicle = Vehicle()  # Valid