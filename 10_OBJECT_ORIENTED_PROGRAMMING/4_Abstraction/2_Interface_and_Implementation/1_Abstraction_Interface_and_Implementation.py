# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Abstraction_Interface_and_Implementation.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/2_Interface_and_Implementation/1_Abstraction_Interface_and_Implementation.py
# Subject : OOP Piller - Abstraction
# Description : Interface and Implementation - General Concept
# =============================================================================

class Car:
    def _check_fuel(self):          # ┐
        print("Checking fuel")      # │
                                    # │
    def _start_engine(self):        # │  IMPLEMENTATION (hidden steps)
        print("Starting engine")    # │  the "how"
                                    # │
    def _activate_system(self):     # │
        print("Activating system")  # ┘

    def start(self):                # ← INTERFACE (public method)
        self._check_fuel()          #   the "what" the user calls
        self._start_engine()
        self._activate_system()
        print("Car started successfully")

car = Car()
car.start()                         # user calls only start()
