# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Properties.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/2_Properties.py
# Subject : OOP Piller - Encapsulation - Property
# Description : Properties - Getter-Setter-Deleter
# =============================================================================

class Person:
    def __init__(self, name):
        self._name = name                      # the hidden data

    @property
    def name(self):                            # GETTER
        print("getter called")
        return self._name

    @name.setter
    def name(self, value):                     # SETTER
        print("setter called")
        self._name = value

    @name.deleter
    def name(self):                            # DELETER
        print("deleter called")
        del self._name

p = Person("Amar")
print(p.name)                                  # getter called  then  Amar
p.name = "Sara"                                # setter called
print(p.name)                                  # getter called  then  Sara
del p.name                                     # deleter called
print(vars(p))                                 # {}   (the hidden data was removed)

try:
    p.name
except AttributeError:
    print("name is gone")                      # getter called  then  name is gone
