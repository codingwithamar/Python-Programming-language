# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Functional_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/2_Functional_Programming.py
# Subject : Python Programming Paradigms
# Description : Functional Programming - Concept Example
# =============================================================================

numbers = [1,2,3,4,5,6]

result = list(map(lambda x: x*x, filter(lambda x: x%2==0, numbers)))

print(result)
