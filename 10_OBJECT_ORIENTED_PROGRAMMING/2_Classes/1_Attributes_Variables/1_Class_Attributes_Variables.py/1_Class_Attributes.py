# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1_Basic_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Basic Example
# =============================================================================

class Dog:
    species = "Canis familiaris"          # class attribute

    def __init__(self, name):
        self.name = name                  # instance attribute

a = Dog("Tommy")
b = Dog("Rex")

print(Dog.species)                        # Canis familiaris   (read through the class)
print(a.species, b.species)               # Canis familiaris Canis familiaris   (read through objects)
print(a.name, b.name)                     # Tommy Rex          (each object has its own name)

Dog.species = "Wolf"                      # change it ONCE, through the class
print(a.species, b.species)               # Wolf Wolf          (everyone sees the change)