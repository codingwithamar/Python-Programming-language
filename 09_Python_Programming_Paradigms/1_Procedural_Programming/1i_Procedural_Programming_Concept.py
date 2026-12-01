# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_Procedural_Programming_Concept.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/1i_Procedural_Programming_Concept.py
# Subject : Python Programming Paradigms
# Description : Procedural Programming - Basic Example
# =============================================================================

def Addition(No1, No2):
    Ans = No1 + No2
    return Ans

def Substraction(No1, No2):
    Ans = No1 - No2
    return Ans

print("Enter first number : ")
Value1 = int(input())

print("Enter second number : ")
Value2 = int(input())

Ret = Addition(Value1, Value2)
print("Addition is : ", Ret)

Ret = Substraction(Value1, Value2)
print("Substraction is : ", Ret)

