# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Abstraction_Through_Function.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/1_Abstraction_Through_Function.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Function - Concept
# =============================================================================

def calculate_average(numbers):

    if not numbers:
        raise ValueError("Numbers cannot be empty")

    total = sum(numbers)
    count = len(numbers)

    return total / count

print(calculate_average([10, 20, 30]))      #20.0