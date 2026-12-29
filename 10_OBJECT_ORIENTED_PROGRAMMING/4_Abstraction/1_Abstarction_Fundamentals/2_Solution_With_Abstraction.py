# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Solution_With_Abstraction.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/1_Abstarction_Fundamentals/2_Solution_With_Abstraction.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Fundamentals - Solution With Abstraction
# =============================================================================

class Car:

    def _check_fuel(self):
        print("Checking fuel")

    def _check_battery(self):
        print("Checking battery")

    def _activate_ignition(self):
        print("Activating ignition")

    def _start_engine(self):
        print("Engine started")

    # Public interface
    def start(self):
        self._check_fuel()
        self._check_battery()
        self._activate_ignition()
        self._start_engine()

car = Car()

# Access through a simplified interface
car.start()
