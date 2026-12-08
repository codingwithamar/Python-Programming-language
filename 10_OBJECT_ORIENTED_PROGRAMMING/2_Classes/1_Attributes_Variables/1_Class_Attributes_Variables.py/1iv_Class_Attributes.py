# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1iv_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1iv_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Private class attributes (name mangling)
# =============================================================================

class Account:
    __rate = 0.05                          # stored as _Account__rate

    def interest(self, amount):
        return amount * Account.__rate     # inside the class, the name is mangled the same way

print(Account().interest(100))             # 5.0
print(hasattr(Account, "__rate"))          # False
print(Account._Account__rate)              # 0.05   (still reachable, so it is only a guard against accidents)

