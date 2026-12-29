# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Abstraction_Interface_and_Implementation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/2_Interface_and_Implementation/2_Abstraction_Interface_and_Implementation.py
# Subject : OOP Piller - Abstraction
# Description : Make the interface formal Concept Example
# =============================================================================

from abc import ABC, abstractmethod

class Vehicle(ABC):                         # INTERFACE
    @abstractmethod
    def start(self):                        # contract: every vehicle can start
        pass

class Car(Vehicle):                         # IMPLEMENTATION
    def _check_fuel(self):
        print("Checking fuel")

    def _start_engine(self):
        print("Starting engine")

    def _activate_system(self):
        print("Activating system")

    def start(self):                        # fulfills the contract
        self._check_fuel()
        self._start_engine()
        self._activate_system()
        print("Car started successfully")

car = Car()
car.start()

