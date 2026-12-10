# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2ii_Class_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/2_Class_Methods/2ii_Class_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Class Methods
# Description : Class Methods - Advanced Examples
# =============================================================================

import json

# 1. Many ways to build the same object
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["age"])

    @classmethod
    def from_string(cls, text):               # "Amar,25"
        name, age = text.split(",")
        return cls(name, int(age))

    @classmethod
    def from_json(cls, text):
        return cls.from_dict(json.loads(text))     # one class method calls another

    def __repr__(self):
        return f"User({self.name!r}, {self.age})"

print(User.from_dict({"name": "Amar", "age": 25}))     # User('Amar', 25)
print(User.from_string("Sara,22"))                     # User('Sara', 22)
print(User.from_json('{"name": "Ravi", "age": 30}'))   # User('Ravi', 30)

# 2. A subclass gets the subclass back (because the code uses cls, not the class name)
class Admin(User):
    pass

print(type(Admin.from_string("Neel,40")).__name__)     # Admin

# 3. The trap: a hard-coded class name ignores subclasses
class Base:
    @classmethod
    def make_bad(cls):
        return Base()                         # always Base

    @classmethod
    def make_good(cls):
        return cls()                          # the class that was used for the call

class Child(Base):
    pass

print(type(Child.make_bad()).__name__, type(Child.make_good()).__name__)    # Base Child

# 4. Change class-level data
class Config:
    debug = False

    @classmethod
    def enable_debug(cls):
        cls.debug = True

Config.enable_debug()
print(Config.debug)                           # True

# 5. A counter for all objects
class Employee:
    count = 0

    def __init__(self, name):
        self.name = name
        Employee.count += 1

    @classmethod
    def how_many(cls):
        return cls.count

Employee("Amar")
Employee("Sara")
print(Employee.how_many())                    # 2

# 6. A factory with a registry
class Shape:
    kinds = {}

    @classmethod
    def register(cls, name):
        def decorator(subclass):
            cls.kinds[name] = subclass
            return subclass
        return decorator

    @classmethod
    def create(cls, name, *args):
        return cls.kinds[name](*args)

@Shape.register("circle")
class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

@Shape.register("square")
class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s ** 2

print(Shape.create("circle", 2).area())       # 12.57
print(Shape.create("square", 3).area())       # 9

