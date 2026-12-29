# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_ABC_Abstract_Base_Class.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Abstract_Base_Classes/1_ABC_Abstract_Base_Class.py
# Subject : OOP Piller - Abstraction
# Description : Abstract Base Classes (ABC)
# =============================================================================

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


class Bike(Vehicle):

    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")


car = Car()
bike = Bike()

car.start()
car.stop()

bike.start()
bike.stop()
