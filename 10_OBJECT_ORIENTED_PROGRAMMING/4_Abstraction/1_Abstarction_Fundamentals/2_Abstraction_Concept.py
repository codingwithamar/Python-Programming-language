# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Abstraction_Concept.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/1_Abstarction_Fundamentals/2_Abstraction_Concept.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Fundamentals - General Concept
# =============================================================================

class Car:
    def _check_fuel(self):
        print("Checking fuel")

    def _start_engine(self):
        print("Starting engine")

    def _activate_system(self):
        print("Activating system")

    def start(self):
        self._check_fuel()
        self._start_engine()
        self._activate_system()

        print("Car started successfully")

car = Car()
car.start()
