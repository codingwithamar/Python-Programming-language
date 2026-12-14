# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 5ii_Abstract_method.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/5_Abstract_Methods/5ii_Abstract_method.py
# Subject : Object Oriented Proggramming / Classes / Methods / Abstract Methods
# Description : Abstract Methods - Advanced Examples
# =============================================================================

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):                              # the rule: no code, just the promise
        ...

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):                              # the subclass keeps the promise
        return self.side ** 2

print(Square(3).area())                          # 9

try:
    Shape()                                      # cannot create an abstract class
except TypeError:
    print("TypeError: cannot create Shape")


#%% 1. A subclass that forgets a method stays abstract
class Incomplete(Shape):
    pass                                         # area() is not written

try:
    Incomplete()
except TypeError:
    print("TypeError: Incomplete is still abstract")

print(Shape.__abstractmethods__)                 # frozenset({'area'})
print(Square.__abstractmethods__)                # frozenset()   (nothing missing)

import inspect
print(inspect.isabstract(Shape), inspect.isabstract(Square))     # True False


#%% 2. An abstract method may have a body (children can call it with super())
class Plugin(ABC):
    @abstractmethod
    def run(self):
        return "base setup"                      # shared code

class MyPlugin(Plugin):
    def run(self):
        return super().run() + " + my work"

print(MyPlugin().run())                          # base setup + my work


#%% 3. Template method: shared code that calls abstract steps

class Report(ABC):
    def generate(self):                          # a normal method with the fixed order of steps
        return f"{self.header()}\n{self.body()}\n{self.footer()}"

    @abstractmethod
    def header(self):
        ...

    @abstractmethod
    def body(self):
        ...

    def footer(self):                            # optional step, a default
        return "-- end --"

class Sales(Report):
    def header(self):
        return "SALES REPORT"
    def body(self):
        return "total: 100"

print(Sales().generate())
# SALES REPORT
# total: 100
# -- end --

#%% 4. Abstract property
class Vehicle(ABC):
    @property
    @abstractmethod                              # @property on the OUTSIDE, @abstractmethod INSIDE
    def wheels(self):
        ...

class Bike(Vehicle):
    @property
    def wheels(self):
        return 2

print(Bike().wheels)                             # 2


#%% 5. Abstract class method and static method
class Base(ABC):
    @classmethod
    @abstractmethod                              # @abstractmethod must be the INNERMOST decorator
    def create(cls):
        ...

    @staticmethod
    @abstractmethod
    def helper():
        ...

class Impl(Base):
    @classmethod
    def create(cls):
        return cls()

    @staticmethod
    def helper():
        return "helping"

print(type(Impl.create()).__name__, Impl.helper())   # Impl helping
