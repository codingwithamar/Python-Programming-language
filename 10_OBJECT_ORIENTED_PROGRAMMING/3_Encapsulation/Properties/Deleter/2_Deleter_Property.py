# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Deleter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Deleter/2_Deleter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Deleter (@name.deleter) - Advanced
# =============================================================================

# 1. Remove the hidden data completely
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.deleter
    def name(self):
        del self._name                         # the stored data is gone

p = Person("Amar")
del p.name
print(vars(p))                                 # {}
print(getattr(p, "name", "no name"))           # no name   (the getter raised AttributeError, so the default is used)

# 2. Reset to a default value
class Settings:
    DEFAULT_PORT = 8080

    def __init__(self):
        self._port = 9000

    @property
    def port(self):
        return self._port

    @port.deleter
    def port(self):
        self._port = self.DEFAULT_PORT

s = Settings()
del s.port
print(s.port)                                  # 8080

# 3. Release a resource
class Connection:
    def __init__(self):
        self._handle = "open"

    @property
    def handle(self):
        return self._handle

    @handle.deleter
    def handle(self):
        print("closing the connection")
        self._handle = None

c = Connection()
del c.handle                                   # closing the connection

# 4. Clear a cache so the next read calculates again
class Data:
    def __init__(self):
        self._cache = None

    @property
    def rows(self):
        if self._cache is None:
            print("loading...")
            self._cache = [1, 2, 3]
        return self._cache

    @rows.deleter
    def rows(self):
        self._cache = None

d = Data()
print(d.rows)                                  # loading...  then  [1, 2, 3]
print(d.rows)                                  # [1, 2, 3]
del d.rows
print(d.rows)                                  # loading...  then  [1, 2, 3]

# 5. cached_property works with del too: it removes the stored value
from functools import cached_property

class Report:
    @cached_property
    def data(self):
        print("calculating")
        return 42

r = Report()
r.data
del r.data
r.data                                         # calculating  (twice in total)

# 6. No deleter means no delete
class A:
    @property
    def x(self):
        return 1

try:
    del A().x
except AttributeError:
    print("this property has no deleter")

# 7. del removes the data, not the property
print(hasattr(Person, "name"))                 # True    (the property is still in the class)

# 8. Deleter and setter together: "unset" and "set"
class Profile:
    def __init__(self):
        self._nickname = None

    @property
    def nickname(self):
        return self._nickname or "(none)"

    @nickname.setter
    def nickname(self, value):
        self._nickname = value

    @nickname.deleter
    def nickname(self):
        self._nickname = None

pr = Profile()
pr.nickname = "Ammu"
print(pr.nickname)                             # Ammu
del pr.nickname
print(pr.nickname)                             # (none)

# 9. Deleting the PROPERTY from the class removes it for everyone
class B:
    @property
    def x(self):
        return 1

del B.x                                        # deletes the class attribute
print(hasattr(B(), "x"))                       # False

