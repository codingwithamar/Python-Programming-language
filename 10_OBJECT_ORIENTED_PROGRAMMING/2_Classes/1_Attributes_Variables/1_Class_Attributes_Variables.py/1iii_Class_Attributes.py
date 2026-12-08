# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1iii_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1iii_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Special class attributes
# =============================================================================

class Dog:
    """A dog."""
    species = "Canis"

d = Dog()
print(Dog.__name__, Dog.__qualname__, Dog.__module__)    # Dog Dog __main__
print(Dog.__doc__)                         # A dog.
print(Dog.__bases__)                       # (<class 'object'>,)
print(Dog.__mro__)                         # (<class '__main__.Dog'>, <class 'object'>)
print(d.__class__ is Dog, type(d) is Dog)  # True True
print(d.__class__.species)                 # Canis   (the class attribute through the object's class)

