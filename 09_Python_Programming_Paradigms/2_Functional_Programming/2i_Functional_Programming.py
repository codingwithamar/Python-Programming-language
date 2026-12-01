# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_Functional_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/2i_Functional_Programming.py
# Subject : Python Programming Paradigms
# Description : Functional Programming - Basic Example
# =============================================================================

# Pure: depends only on its inputs, changes nothing
def add_tax(price, rate):
    return price * (1 + rate)

print(add_tax(100, 0.18) == add_tax(100, 0.18))      # True  (same input, same output)

# Impure: depends on and changes outside state
total = 0
def add_to_total(x):
    global total
    total += x                                         # side effect
    return total

print(add_to_total(5), add_to_total(5))                # 5 10   (same input, different output)

# Map, filter, and a comprehension
nums = [1, 2, 3, 4]
print(list(map(lambda x: x * x, nums)))                # [1, 4, 9, 16]
print(list(filter(lambda x: x % 2 == 0, nums)))        # [2, 4]
print([x * x for x in nums if x % 2 == 0])             # [4, 16]

