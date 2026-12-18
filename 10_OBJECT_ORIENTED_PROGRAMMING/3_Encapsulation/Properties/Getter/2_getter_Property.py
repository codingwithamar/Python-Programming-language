# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_getter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Getter/2_getter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Getter (@property) - Advanced
# =============================================================================

# 1. Build a value from several parts
class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

print(Person("Amar", "Patil").full_name)       # Amar Patil

# 2. Lazy loading: do slow work only on the first read
class Report:
    def __init__(self):
        self._rows = None

    @property
    def rows(self):
        if self._rows is None:
            print("loading...")
            self._rows = [1, 2, 3]
        return self._rows

r = Report()
print(r.rows)                                  # loading...  then  [1, 2, 3]
print(r.rows)                                  # [1, 2, 3]   (no second loading)

# 3. Protect inner data: return a copy, not the real list
class Team:
    def __init__(self):
        self._names = ["Amar", "Sara"]

    @property
    def names(self):
        return tuple(self._names)

try:
    Team().names.append("Ravi")
except AttributeError:
    print("the inner list is safe")

# 4. The getter's docstring becomes the property's documentation
class A:
    @property
    def x(self):
        """The x value."""
        return 1

print(A.x.__doc__)                             # The x value.

# 5. Type hints
class B:
    def __init__(self):
        self._age = 25

    @property
    def age(self) -> int:
        return self._age

# 6. A getter may run on EVERY access, so keep it fast
#    A slow getter (network, big file) should be a normal method or a cached_property.

# 7. TRAP: an AttributeError inside a getter looks like a missing attribute
class C:
    @property
    def x(self):
        raise AttributeError("hidden")

    def __getattr__(self, name):               # called when normal lookup fails
        return f"fallback for {name}"

print(C().x)                                   # fallback for x    (the real error is hidden!)
print(hasattr(C(), "x"))                       # True

class D:
    @property
    def x(self):
        raise AttributeError
print(hasattr(D(), "x"))                       # False   (hasattr calls the getter and catches AttributeError)

# 8. TRAP: the same name inside the getter
class E:
    @property
    def x(self):
        return self.x                          # calls the getter again, forever

try:
    E().x
except RecursionError:
    print("RecursionError: read _x, not x")

# 9. The getter runs for every read, including inside the class
class F:
    def __init__(self):
        self._n = 0
    @property
    def n(self):
        print("read n")
        return self._n
    def double(self):
        return self.n * 2                      # uses the getter

print(F().double())                            # read n  then  0
