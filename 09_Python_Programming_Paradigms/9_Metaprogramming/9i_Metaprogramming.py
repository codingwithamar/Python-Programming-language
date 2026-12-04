# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 9_Metaprogramming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/9_Metaprogramming/9_Metaprogramming.py
# Subject : Python Programming Paradigms
# Description : Metaprogramming - Advanced Example
# =============================================================================

# 1. A class that registers every subclass automatically
class Policy:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Policy.registry[cls.__name__.lower()] = cls

class Normal(Policy):
    pass

class Strict(Policy):
    pass

print(sorted(Policy.registry))                  # ['normal', 'strict']
print(Policy.registry["strict"])                # <class '__main__.Strict'>

# 2. Choose a method by a name stored in a string
class Reports:
    def daily(self):
        return "daily report"
    def weekly(self):
        return "weekly report"

name = "weekly"
print(getattr(Reports(), name)())               # weekly report

# 3. Create a class at run time
Point = type("Point", (), {"x": 0, "show": lambda self: f"x={self.x}"})
print(Point().show())                           # x=0

# 4. A decorator with arguments: retry
def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

calls = {"n": 0}

@retry(times=3)
def unstable():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("busy")
    return "connected"

print(unstable())                               # connected

