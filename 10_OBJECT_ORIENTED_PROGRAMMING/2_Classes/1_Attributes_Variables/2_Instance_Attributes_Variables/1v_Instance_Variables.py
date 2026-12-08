# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1v_Instance_Variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1v_Instance_Variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Variables
# Description :Instance variable, class variable, and local variable
# =============================================================================

class A:
    kind = "class variable"           # shared by all objects

    def __init__(self):
        self.own = "instance variable"      # one per object

    def f(self):
        temp = "local variable"       # exists only while f() runs
        self.saved = temp             # copy it into an instance variable to keep it
        return temp

a = A()
a.f()
print(hasattr(a, "temp"))             # False
print(hasattr(a, "saved"))            # True
print("kind" in vars(a), "kind" in vars(A))      # False True
print("own" in vars(a), "own" in vars(A))        # True False

# Writing through an object hides the class variable and creates an instance variable
b = A()
b.kind = "my own"
print(b.kind, A.kind, "kind" in vars(b))         # my own class variable True
