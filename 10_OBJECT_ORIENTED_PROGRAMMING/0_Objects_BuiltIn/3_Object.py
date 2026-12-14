# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Object.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/0_Objects_BuiltIn/3_Object.py
# Subject : Objects Root of Class
# Description : Objects Advanced Facts
# =============================================================================

# 1. Unique "missing" marker, also called a sentinel
MISSING = object()

def get_setting(settings, key, default=MISSING):
    if key in settings:
        return settings[key]
    if default is MISSING:
        raise KeyError(f"'{key}' is required")
    return default

config = {"debug": None}
print(get_setting(config, "debug"))          
# None -> the key exists, and None is its real value

print(get_setting(config, "port", 8080))     # 8080
# get_setting(config, "port") raises KeyError

# 2. See what object gives to every class
print([n for n in dir(object) if not n.startswith("__")])   
# []  -> only special (dunder) names
print([n for n in dir(object) 
    if n in ("__init__", "__new__", "__repr__", "__str__","__eq__", "__hash__", "__setattr__", "__getattribute__")])

# 3. Default behavior that comes from object
class Plain:
    pass

a = Plain()
b = Plain()
print(a == b)                 # False -> default __eq__ compares identity
print(a == a)                 # True
print(hash(a) == hash(a))     # True -> default __hash__ is based on identity
print(repr(a))                # <__main__.Plain object at 0x...> -> default __repr__


# 4. Change a default by overriding it
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

print(Point(1, 2))                      # Point(1, 2)
print(Point(1, 2) == Point(1, 2))       # True
print(len({Point(1, 2), Point(1, 2)}))  #

