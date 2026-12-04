# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3i_Object_oriented_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/3i_Object_oriented_Programming.py
# Subject : Python Programming Paradigms
# Description : Object Oriented Programming - Basic Example
# =============================================================================

class Arithematic:
    def Addition(self, No1, No2):
        Ans = No1 + No2
        return Ans

    def Substraction(self, No1, No2):
        Ans = No1 - No2
        return Ans

aobj = Arithematic()
    
print("Enter first number : ")
Value1 = int(input())

print("Enter second number : ")
Value2 = int(input())

# Ret = Addition(Aobj, Value1, Value2)
Ret = aobj.Addition(Value1, Value2)
print("Addition is : ", Ret)

Ret = aobj.Substraction(Value1, Value2)
print("Substraction is : ", Ret)






