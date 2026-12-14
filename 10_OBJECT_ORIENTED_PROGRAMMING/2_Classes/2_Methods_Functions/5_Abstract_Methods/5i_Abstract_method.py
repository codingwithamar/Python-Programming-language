# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 5i_Abstract_method.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/5_Abstract_Methods/5i_Abstract_method.py
# Subject : Object Oriented Proggramming / Classes / Methods / Abstract Methods
# Description : Abstract Methods - Basic Examples
# =============================================================================

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):        # the rule: no code, just the promise
        ...

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):        # the subclass keeps the promise
        return self.side ** 2

print(Square(3).area())    # 9

try:
    Shape()                # cannot create an abstract class
except TypeError:
    print("TypeError: cannot create Shape")

