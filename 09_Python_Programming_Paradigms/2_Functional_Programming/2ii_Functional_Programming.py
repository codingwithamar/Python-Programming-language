# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2ii_Functional_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/2ii_Functional_Programming.py
# Subject : Python Programming Paradigms
# Description : Functional Programming - Advanced Example
# =============================================================================

from functools import reduce, partial, lru_cache

# 1. Immutability: make new data, keep the old
prices = (10, 20, 30)
discounted = tuple(p * 0.9 for p in prices)
print(prices, discounted)                    # (10, 20, 30) (9.0, 18.0, 27.0)

# 2. Compose small pure functions into a pipeline
def compose(*funcs):
    def run(value):
        for f in funcs:
            value = f(value)
        return value
    return run

clean = compose(str.strip, str.lower, str.title)
print(clean("   hELLO wORLD  "))             # Hello World

# 3. Partial application and currying
square_all = partial(map, lambda x: x * x)
print(list(square_all([1, 2, 3])))           # [1, 4, 9]
add = lambda a: lambda b: a + b
print(add(2)(3))                             # 5

# 4. Combine many values into one with reduce
print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))   # 24

# 5. Lazy pipelines with generators (nothing runs until you ask)
numbers = range(1, 1_000_000)
evens = (n for n in numbers if n % 2 == 0)
squares = (n * n for n in evens)
print(next(squares), next(squares))          # 4 16

# 6. Pure functions can be cached safely (memoization)
@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))                               # 12586269025

# 7. Recursion instead of a loop (watch the 1000 depth limit)
def total_of(items):
    if not items:
        return 0
    return items[0] + total_of(items[1:])

print(total_of([1, 2, 3, 4]))                # 10

# 8. Return a new value instead of changing the argument
def with_item(items, item):
    return [*items, item]                    # a new list

original = [1, 2]
new = with_item(original, 3)
print(original, new)                         # [1, 2] [1, 2, 3]


