# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Object.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/0_Objects_BuiltIn/1_Object.py
# Subject : Objects Root of Class
# Description : Every class ultimately inherits from object
# =============================================================================

class Car:
    pass

class Bike:
    pass

# Check inheritance
print(issubclass(Car, object))      # True
print(issubclass(Bike, object))      # True

# Check built-in types
print(issubclass(int, object))      # True
print(issubclass(str, object))      # True
print(issubclass(list, object))      # True

# Check the inheritance hierarchy
print(Car.__bases__)        # (<class 'object'>,)
print(Car.__mro__)      #(<class '__main__.Car'>, <class 'object'>)

