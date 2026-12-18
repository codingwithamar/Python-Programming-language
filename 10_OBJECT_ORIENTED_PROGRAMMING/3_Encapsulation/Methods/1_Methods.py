# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Methods/1_Methods.py
# Subject : Enter Subject
# Description : Description
# =============================================================================

class Car:
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def accelerate(self):
        print("Car is accelerating")

    def brake(self):
        print("Car is slowing down")

# Creating object
car1 = Car()

# Calling methods
car1.start()
car1.accelerate()
car1.brake()
car1.stop()

