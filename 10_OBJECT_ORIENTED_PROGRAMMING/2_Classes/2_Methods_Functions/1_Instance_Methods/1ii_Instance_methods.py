# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1ii_Instance_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/1_Instance_Methods/1ii_Instance_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Instance Methods
# Description : Instant Methods - Advanced Example
# =============================================================================

# 1. One method calls another through self
class Calculator:
    def square(self, x):
        return x * x

    def sum_of_squares(self, a, b):
        return self.square(a) + self.square(b)

print(Calculator().sum_of_squares(3, 4))          # 25

# 2. Return self to allow method chaining
class Query:
    def __init__(self):
        self.parts = []

    def select(self, columns):
        self.parts.append(f"SELECT {columns}")
        return self

    def where(self, condition):
        self.parts.append(f"WHERE {condition}")
        return self

    def build(self):
        return " ".join(self.parts)

print(Query().select("*").where("age > 18").build())      # SELECT * WHERE age > 18

# 3. Return a NEW object instead of changing self (safe, "immutable" style)
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def moved(self, dx, dy):
        return Point(self.x + dx, self.y + dy)

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(1, 2)
q = p.moved(3, 4)
print(p, q)                                       # Point(1, 2) Point(4, 6)

# 4. A method that changes state step by step
class Light:
    ORDER = ["red", "green", "yellow"]

    def __init__(self):
        self.state = "red"

    def next(self):
        i = self.ORDER.index(self.state)
        self.state = self.ORDER[(i + 1) % len(self.ORDER)]
        return self.state

light = Light()
print(light.next(), light.next(), light.next(), light.next())   # green yellow red green

# 5. Parameters: defaults, *args, keyword-only, **kwargs
class Logger:
    def log(self, message, *tags, level="INFO", **extra):
        return f"[{level}] {message} {tags} {extra}"

print(Logger().log("started", "a", "b", level="DEBUG", user="amar"))
# [DEBUG] started ('a', 'b') {'user': 'amar'}

# 6. "self" is only a name (but always use self)
class Odd:
    def f(this):
        return "works"

print(Odd().f())                                  # works

# 7. Forgetting self
class Broken:
    def hello():
        return "hi"

try:
    Broken().hello()
except TypeError as error:
    print(error)                  # ... takes 0 positional arguments but 1 was given

print(Broken.hello())             # hi   (called on the CLASS, no object is passed)
