# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Setter_Properties.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Setter/2_Setter_Properties.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Setter (@name.setter) - Advanced
# =============================================================================

# 1. Clean the value before storing it
class User:
    def __init__(self, email):
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        value = value.strip().lower()
        if "@" not in value:
            raise ValueError("invalid email")
        self._email = value

print(User("  AMAR@Example.COM ").email)       # amar@example.com

# 2. A setter that updates other values
class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @full_name.setter
    def full_name(self, value):
        self.first, self.last = value.split(" ", 1)

p = Person("Amar", "Patil")
p.full_name = "Sara Khan"
print(p.first, p.last)                         # Sara Khan

# 3. A setter with a side effect: keep a history
class Tracked:
    def __init__(self):
        self._value = None
        self.history = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, v):
        self.history.append(v)
        self._value = v

t = Tracked()
t.value = 1
t.value = 2
print(t.history)                               # [1, 2]

# 4. Write once: the value can be set only one time
class Order:
    def __init__(self):
        self._id = None

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if self._id is not None:
            raise AttributeError("id can be set only once")
        self._id = value

o = Order()
o.id = 101
try:
    o.id = 202
except AttributeError as error:
    print(error)                               # id can be set only once

# 5. Two linked values, one stored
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
        self.celsius = (f - 32) * 5 / 9        # reuses the celsius rules

t = Temperature(0)
t.fahrenheit = 212
print(t.celsius)                               # 100.0

# 6. The setter runs for += too: first the getter, then the setter
class Counter:
    def __init__(self):
        self._n = 0

    @property
    def n(self):
        print("get")
        return self._n

    @n.setter
    def n(self, v):
        print("set", v)
        self._n = v

c = Counter()
c.n += 1                                       # get   then   set 1

# 7. setattr() calls the setter. Writing to the hidden name skips it
setattr(c, "n", 5)                             # set 5
c._n = 99                                      # no output: the rule is bypassed
print(vars(c))                                 # {'_n': 99}

# 8. The return value of a setter is ignored
class R:
    @property
    def x(self):
        return 1
    @x.setter
    def x(self, v):
        return "ignored"

r = R()
r.x = 5                                        # no value comes back from an assignment

# 9. TRAP: the same name inside the setter
class Bad:
    @property
    def x(self):
        return self._x
    @x.setter
    def x(self, value):
        self.x = value                         # calls the setter again, forever

try:
    Bad().x = 1
except RecursionError:
    print("RecursionError: write _x, not x")

# 10. Type hints
class H:
    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        self._age = value

# 11. A rule for TWO values: change both together, with rollback
class Booking:
    def __init__(self, start, end):
        self._start, self._end = start, end
        self._check()

    def _check(self):
        if self._start >= self._end:
            raise ValueError("start must be before end")

    @property
    def start(self):
        return self._start

    @start.setter
    def start(self, value):
        old = self._start
        self._start = value
        try:
            self._check()
        except ValueError:
            self._start = old                  # roll back, so the object never stays broken
            raise

b = Booking(9, 17)
try:
    b.start = 20
except ValueError:
    print("rolled back, start is still", b.start)    # rolled back, start is still 9
