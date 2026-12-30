# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Abstraction_Through_Method.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/2_Abstraction_Through_Method.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Methods - Concept
# =============================================================================

class CoffeeMachine:

    def _heat_water(self):
        print("Heating water")

    def _grind_beans(self):
        print("Grinding coffee beans")

    def _brew_coffee(self):
        print("Brewing coffee")

    def make_coffee(self):
        self._heat_water()
        self._grind_beans()
        self._brew_coffee()


machine = CoffeeMachine()

machine.make_coffee()

