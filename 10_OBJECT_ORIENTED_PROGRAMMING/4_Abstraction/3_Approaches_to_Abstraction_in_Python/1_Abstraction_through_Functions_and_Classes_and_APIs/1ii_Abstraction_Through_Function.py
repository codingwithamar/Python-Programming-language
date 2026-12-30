# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Abstraction_Through_Function.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/1_Abstraction_Through_Function.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Function - Advanced
# =============================================================================
#%%
### 1. Layers of functions: the top one reads like a sentence
# Each function hides one job. most_common_word hides all three.

def clean(rows):
    return [r.strip().lower() for r in rows if r.strip()]

def count_words(rows):
    counts = {}
    for r in rows:
        counts[r] = counts.get(r, 0) + 1
    return counts

def top(counts, n=1):
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]

def most_common_word(raw_rows):                 # the high-level function
    return top(count_words(clean(raw_rows)))[0][0]

print(most_common_word(["  Python", "java", "python ", "", "PYTHON"]))     # python

#%%
### 2. The contract: name, parameters, type hints, docstring
# The name, arguments, result, and errors are the interface. The body is the hidden part.

def area(width: float, height: float) -> float:
    """Return the area of a rectangle. Raise ValueError if a side is negative."""
    if width < 0 or height < 0:
        raise ValueError("sides must not be negative")
    return width * height

help(area)      # the contract is visible without reading the code

#%%
### 3. Pass the behavior: hide the loop, let the caller choose the rule

def apply_rule(items, rule):
    return [rule(x) for x in items]

print(apply_rule([1, 2, 3], lambda x: x * 10))        # [10, 20, 30]
print(apply_rule(["a", "b"], str.upper))              # ['A', 'B']

#%%
### 4. Hide choices with defaults and keyword-only options
def connect(host, *, timeout=30, retries=3):
    return f"{host} timeout={timeout} retries={retries}"

print(connect("a.com"))                               # a.com timeout=30 retries=3
print(connect("a.com", timeout=5))                    # a.com timeout=5 retries=3

#%%
### 5. Fix some arguments with partial
from functools import partial

binary_to_int = partial(int, base=2)
print(binary_to_int("1010"))                          # 10

#%%
### 6. A decorator hides repeated work (logging, retry, timing)
import functools

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    return a + b

print(add(2, 3))         # calling add   then   5

#%% 
### 7. A leaky function versus a clean one
# LEAKY: returns an open file; the caller must know about closing it
def read_leaky(path):
    return open(path)

# CLEAN: hides the file handling and returns what the caller wanted
def read_clean(path):
    with open(path) as f:
        return f.read()

    