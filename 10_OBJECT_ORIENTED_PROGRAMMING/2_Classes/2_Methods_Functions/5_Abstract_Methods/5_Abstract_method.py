# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 5_Abstract_method.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/5_Abstract_Methods/5_Abstract_method.py
# Subject : Object Oriented Proggramming / Classes / Methods / Abstract Methods
# Description : Abstract Methods - Concept Examples
# =============================================================================

from abc import ABC, abstractmethod

class Car(ABC):

    @abstractmethod
    def start(self):
        pass

class BMW(Car):

    def start(self):
        print("BMW Started")

car = BMW()
car.start()

