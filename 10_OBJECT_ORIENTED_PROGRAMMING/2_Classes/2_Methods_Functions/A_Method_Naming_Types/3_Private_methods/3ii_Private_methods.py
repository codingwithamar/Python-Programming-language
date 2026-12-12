# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3ii_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/3_Private_methods/3ii_Private_methods.py
# Subject : Classes / Methods / Methods Naming Types / Private Method
# Description : Private Methods - Advanced Example
# =============================================================================

# 1. A subclass does NOT override a private method of the parent
class Order:
    def __init__(self, price, qty):
        self.price = price
        self.qty = qty
        self.__validate()                  # becomes self._Order__validate()

    def __validate(self):
        if self.price <= 0 or self.qty <= 0:
            raise ValueError("price and qty must be positive")

class SaleOrder(Order):
    def __validate(self):                  # stored as _SaleOrder__validate: a DIFFERENT name
        print("never called by the parent")

SaleOrder(100, 2)                          # the parent's check ran; nothing was printed
try:
    SaleOrder(-1, 2)
except ValueError as error:
    print(error)                           # price and qty must be positive

# 2. A subclass cannot call the parent's private method by its short name
class Parent:
    def __secret(self):
        return "secret"

class Child(Parent):
    def reveal(self):
        return self.__secret()             # becomes self._Child__secret(), which does not exist

try:
    Child().reveal()
except AttributeError:
    print("AttributeError: the child cannot see the parent's private method")
print(Child()._Parent__secret())           # secret   (the full mangled name works)

# 3. See the mangled names
print([n for n in vars(Order) if "validate" in n])       # ['_Order__validate']
print([n for n in vars(SaleOrder) if "validate" in n])   # ['_SaleOrder__validate']

# 4. Mangling is a text change made when the class is compiled. It does NOT apply to strings
class A:
    def __f(self):
        return "A.f"

a = A()
print(hasattr(a, "__f"))                   # False  (the string "__f" is not mangled)
print(getattr(a, "_A__f")())               # A.f

# 5. Outside a class, a name like __x is NOT mangled
class Empty:
    pass

e = Empty()
e.__x = 5                                  # no mangling here: we are outside the class body
print(e.__dict__)                          # {'__x': 5}

# 6. Names inside the class body are mangled, even on other objects of the same class
class Point:
    def __init__(self, x):
        self.__x = x                       # _Point__x

    def same_as(self, other):
        return self.__x == other.__x       # other._Point__x

print(Point(1).same_as(Point(1)))          # True

# 7. Names that END with two underscores are not mangled (they are special names)
class B:
    def __f__(self):
        return "not mangled"

print(B().__f__())                         # not mangled

# 8. A single trailing underscore is still mangled
class C:
    def __f_(self):
        return "mangled"

print(hasattr(C, "_C__f_"))                # True

# 9. Why it exists: two classes in a chain each keep their own helper
class Base:
    def __init__(self):
        self.__id = "base"                 # _Base__id

class Derived(Base):
    def __init__(self):
        super().__init__()
        self.__id = "derived"              # _Derived__id (no clash)

print(vars(Derived()))                     # {'_Base__id': 'base', '_Derived__id': 'derived'}

