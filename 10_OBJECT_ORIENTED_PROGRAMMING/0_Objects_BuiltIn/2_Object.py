# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Object.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/0_Objects_BuiltIn/2_Object.py
# Subject : Objects Root of Class
# Description : Objects Facts
# =============================================================================

def main():
    o = object()

    print(type(o))                      # <class 'object'>
    print(isinstance(5, object))        # True
    print(isinstance("hi", object))     # True
    print(isinstance(len, object))      # True -> even functions are objects
    print(issubclass(o, object))  # True -> User inherits from object automatically
    print(o.__mro__)         # (<class '__main__.User'>, <class 'object'>)

# A plain object() cannot hold new attributes
    try:
        o.name = "Amar"
    except AttributeError as error:
        print(error)                    # 'object' object has no attribute 'name'

