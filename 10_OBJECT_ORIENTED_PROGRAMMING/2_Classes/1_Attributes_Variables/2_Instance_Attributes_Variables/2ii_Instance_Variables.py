# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1ii_Instance_Variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1ii_Instance_Variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Variables
# Description : Instance Attributes/Variables - Modification on Instance Variables
# =============================================================================

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

a = Dog("Tommy", 3)
b = Dog("Rex", 5)

print(a.__dict__)                     # {'name': 'Tommy', 'age': 3}
print(vars(a) is a.__dict__)          # True
print(a.__dict__ is b.__dict__)       # False   (separate dictionaries)

a.__dict__["age"] = 10                # changing the dictionary changes the object
print(a.age)                          # 10

a.color = "brown"                     # a new instance variable, added at run time
print(a.__dict__)                     # {'name': 'Tommy', 'age': 10, 'color': 'brown'}
print(hasattr(b, "color"))            # False   (b was not changed)

