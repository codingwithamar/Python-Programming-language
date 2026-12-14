# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4ii_Special_Dunder_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/4_Special_Dunder_Methods/4ii_Special_Dunder_methods.py
# Subject : Classes / Methods / Methods Naming Types / Special Dunder Method
# Description : Special dunder Methods - Advanced Example
# =============================================================================

class Money:
    def __init__(self, amount):
        self.amount = amount

    def __repr__(self):
        return f"Money({self.amount})"

    def __add__(self, other):              # a + b
        return Money(self.amount + other.amount)

    def __eq__(self, other):               # a == b
        return isinstance(other, Money) and self.amount == other.amount

    def __lt__(self, other):               # a < b
        return self.amount < other.amount

    def __hash__(self):                    # needed because __eq__ is defined
        return hash(self.amount)

    def __bool__(self):                    # if a:
        return self.amount != 0

print(Money(5) + Money(3))                 # Money(8)
print(Money(5) == Money(5))                # True
print(sorted([Money(9), Money(1)]))        # [Money(1), Money(9)]
print(bool(Money(0)))                      # False

# 1. Calling a dunder directly works, but use the built-in or operator instead
#print(len(Playlist("A")), Playlist("A").__len__())     # 1 1

# 2. Python looks up dunders on the CLASS, not on the object
class A:
    pass

a = A()
a.__len__ = lambda: 5                      # put it on the object
try:
    len(a)
except TypeError as error:
    print(error)                           # object of type 'A' has no len()

A.__len__ = lambda self: 5                 # put it on the class
print(len(a))                              # 5

# 3. Never invent your own dunder names
class Bad:
    def __my_method__(self):               # allowed by Python, but "reserved for Python": do not do this
        return "x"
# Use  my_method  or  _my_method  instead.

# 4. A container made from dunders
class Matrix:
    def __init__(self, rows):
        self.rows = rows

    def __getitem__(self, position):       # m[1, 0]
        r, c = position
        return self.rows[r][c]

    def __iter__(self):                    # for row in m
        return iter(self.rows)

    def __contains__(self, value):         # 4 in m
        return any(value in row for row in self.rows)

m = Matrix([[1, 2], [3, 4]])
print(m[1, 0], list(m), 4 in m)            # 3 [[1, 2], [3, 4]] True

# 5. A callable object and a context manager
class Multiplier:
    def __init__(self, factor):
        self.factor = factor
    def __call__(self, x):
        return x * self.factor

print(Multiplier(3)(10))                   # 30

class Opened:
    def __enter__(self):
        print("open")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("close")
        return False

with Opened():
    print("inside")
# open
# inside
# close

