# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Methods_InClass.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/1i_Methods_InClass.py
# Subject : Object Oriented Proggramming / Classes / Behaviours(Methods)
# Description : Methods in Classes -  Advanced Example
# =============================================================================

import inspect

class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says Woof!"

a, b = Dog("Tommy"), Dog("Rex")

# 1. A function in the class, a bound method on the object
print(type(Dog.__dict__["bark"]).__name__)        # function
print(inspect.isfunction(Dog.bark), inspect.ismethod(a.bark))   # True True

# 2. A bound method remembers its object and its function
m = a.bark
print(m.__self__ is a)                            # True
print(m.__func__ is Dog.bark)                     # True
print(m())                                        # Tommy says Woof!
print(m.__name__, m.__qualname__)                 # bark Dog.bark

# 3. One function is shared by all objects (methods are not copied per object)
print(a.bark.__func__ is b.bark.__func__)         # True

# 4. A NEW bound method object is created at every access
print(a.bark is a.bark)                           # False
print(a.bark == a.bark)                           # True

# 5. How binding works: functions have a __get__ method (they are descriptors)
bound = Dog.__dict__["bark"].__get__(a, Dog)
print(bound())                                    # Tommy says Woof!

# 6. A method can be called through the class, with the object passed by hand
print(Dog.bark(b))                                # Rex says Woof!

