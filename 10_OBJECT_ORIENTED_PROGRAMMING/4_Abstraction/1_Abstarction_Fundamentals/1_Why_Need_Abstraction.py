# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Why_Need_Abstraction.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/1_Abstarction_Fundamentals/1_Why_Need_Abstraction.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Fundamentals - Why Do We Need Abstraction?
# =============================================================================

class Car:

    def check_fuel(self):
        print("Checking fuel")

    def check_battery(self):
        print("Checking battery")

    def activate_ignition(self):
        print("Activating ignition")

    def start_engine(self):
        print("Engine started")

car = Car()

# The user must perform every operation manually
car.check_fuel()
car.check_battery()
car.activate_ignition()
car.start_engine()
