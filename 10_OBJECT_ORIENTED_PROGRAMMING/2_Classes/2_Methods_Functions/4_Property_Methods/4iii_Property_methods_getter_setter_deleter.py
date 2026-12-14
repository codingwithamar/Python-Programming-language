# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4iii_Property_methods_getter_setter_deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/4_Property_Methods/4iii_Property_methods_getter_setter_deleter.py
# Subject : Object Oriented Proggramming / Classes / Methods / Property Methods
# Description : Property Methods - Getter, Setter, Deleter Advanced Examples
# =============================================================================

#%% 1. Computed property: always up to date
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h

    @property
    def area(self):
        return self.w * self.h

r = Rectangle(3, 4)
print(r.area)                                    # 12
r.w = 5
print(r.area)                                    # 20   (nothing is stored, it is calculated each time)

#%% 2. Two properties linked to one value
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, f):
        self.celsius = (f - 32) * 5 / 9          # reuses the celsius setter and its check

t = Temperature(25)
print(t.fahrenheit)                              # 77.0
t.fahrenheit = 212
print(t.celsius)                                 # 100.0

#%% 3. A setter that cleans the value
class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = str(value).strip().title()

p = Person("  amar patil ")
print(p.name)                                    # Amar Patil

#%% 4. A deleter
class Session:
    def __init__(self):
        self._token = "abc123"

    @property
    def token(self):
        return self._token

    @token.deleter
    def token(self):
        print("token removed")
        self._token = None

s = Session()
del s.token                                      # token removed
print(s.token)                                   # None

#%% 5. cached_property: calculate once, then reuse (Python 3.8+)
from functools import cached_property

class Report:
    @cached_property
    def data(self):
        print("loading...")
        return [1, 2, 3]

r = Report()
print(r.data)                                    # loading...  then  [1, 2, 3]
print(r.data)                                    # [1, 2, 3]   (no loading the second time)
print("data" in r.__dict__)                      # True        (the result is stored in the object)
del r.data                                       # forget the stored value
print(r.data)                                    # loading...  then  [1, 2, 3]

#%% 6. Inheritance

class Base:
    def __init__(self):
        self._v = 0

    @property
    def name(self):
        return "base"

    @property
    def v(self):
        return self._v

    @v.setter
    def v(self, x):
        self._v = x

class Child(Base):
    @property
    def name(self):                              # override a property
        return super().name + "+child"           # super().name works for properties

    @Base.v.setter                               # change ONLY the setter, keep the parent's getter
    def v(self, x):
        self._v = x * 2

c = Child()
print(c.name)                                    # base+child
c.v = 5
print(c.v)                                       # 10

#%% 7. A property is a class attribute: look inside

print(type(Rectangle.area).__name__)             # property
print(Rectangle.area.fget.__name__)              # area      (the getter function)
print(Rectangle.area.fset)                       # None      (no setter)
print("area" in Rectangle.__dict__)              # True      (stored in the CLASS)
print(vars(Rectangle(1, 2)))                     # {'w': 1, 'h': 2}   (the object has no "area")

#%% 8. The property() function form (the same thing without decorators)

class Box:
    def __init__(self):
        self._size = 1

    def get_size(self):
        return self._size

    def set_size(self, value):
        self._size = value

    size = property(get_size, set_size, doc="Size of the box")

b = Box()
b.size = 5
print(b.size)                                    # 5
print(Box.size.__doc__)                          # Size of the box
