# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1ii_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1ii_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Changing: through the class or through an object
# =============================================================================

class Dog:
    species = "Canis"
    legs = 4

d = Dog()
e = Dog()

# An object can HIDE (shadow) a class attribute with its own attribute
d.species = "Cat"
print(d.species, e.species, Dog.species)   # Cat Canis Canis
print(d.__dict__)                          # {'species': 'Cat'}

# Deleting the object's own attribute brings the class one back
del d.species
print(d.species)                           # Canis

# Changing through the class affects every object that has not shadowed it
Dog.legs = 3
print(d.legs, e.legs)                      # 3 3

d.legs = 5                                 # d now has its OWN legs
Dog.legs = 6
print(d.legs, e.legs)                      # 5 6

