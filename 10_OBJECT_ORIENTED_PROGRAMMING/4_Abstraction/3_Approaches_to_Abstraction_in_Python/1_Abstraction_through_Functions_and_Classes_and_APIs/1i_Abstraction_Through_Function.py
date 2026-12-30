# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Abstraction_Through_Function.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/1_Abstraction_Through_Function.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Function -Basic
# =============================================================================

def total_with_tax(price, rate=0.18):
    return price + price * rate

print(total_with_tax(100))              # 118.0
print(total_with_tax(250, 0.05))        # 262.5
