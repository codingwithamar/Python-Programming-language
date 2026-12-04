# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 9_Metaprogramming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/9_Metaprogramming/9_Metaprogramming.py
# Subject : Python Programming Paradigms
# Description : Metaprogramming - Basic Example
# =============================================================================

import functools

def log_calls(func):           # a decorator
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log_calls
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([45, 82, 67, 91]))   # calling average, then 71.25

