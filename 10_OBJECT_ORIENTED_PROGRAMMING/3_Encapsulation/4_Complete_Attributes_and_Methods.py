# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4_Complete_Attributes_and_Methods
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/4_Complete_Attributes_and_Methods
# Subject : OOP - Encapsulation
# Description : Complete Example: Attributes and Methods Together
# =============================================================================

class Car:

    # Class attribute
    wheels = 4

    def __init__(self, brand, color):

        # Instance attributes
        self.brand = brand
        self.color = color
        self.speed = 0

    # Instance method
    def accelerate(self, increase):

        self.speed += increase

        print(
            self.brand,
            "current speed:",
            self.speed
        )

    # Instance method
    def display_info(self):

        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Wheels:", self.wheels)

    # Class method
    @classmethod
    def show_wheels(cls):

        print("All cars have", cls.wheels, "wheels")

    # Static method
    @staticmethod
    def calculate_distance(speed, time):

        return speed * time

# Creating objects
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Black")

# Instance methods
car1.display_info()
car1.accelerate(40)

print()

car2.display_info()
car2.accelerate(60)

# Class method
Car.show_wheels()

# Static method
print("Distance:", Car.calculate_distance(60, 2), "km")

