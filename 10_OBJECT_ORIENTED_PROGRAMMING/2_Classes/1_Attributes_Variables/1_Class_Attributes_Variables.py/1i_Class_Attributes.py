# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1i_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Where they live (__dict__) and how Python finds them
# =============================================================================

class Animal:
    kingdom = "Animalia"

class Cat(Animal):
    sound = "meow"

c = Cat()
print(c.sound, c.kingdom)                  # meow Animalia
print("kingdom" in Cat.__dict__)           # False   (it is found in the parent)
print("kingdom" in Animal.__dict__)        # True
