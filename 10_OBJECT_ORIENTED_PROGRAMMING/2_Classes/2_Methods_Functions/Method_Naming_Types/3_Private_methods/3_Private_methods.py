# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/3_Private_methods/3_Private_methods.py
# Subject : Classes / Methods / Methods Naming Types / Private Method
# Description : Private Methods - Concept Example
# =============================================================================

class Car:
    def __start(self):  #Private style method
        print("Engine started")

    def start(self):
        self.__start()

car = Car()
car.start()


