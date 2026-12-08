# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1iii_Instance_Variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1iii_Instance_Variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Variables
# Description : Instance Attributes/Variables - Creating location of Instance Variables
# =============================================================================

class Counter:
    def __init__(self):
        self.value = 0                # BEST: create all variables in __init__

    def start(self):
        self.started = True           # created only when start() runs

c = Counter()
print(hasattr(c, "started"))          # False
c.start()
print(hasattr(c, "started"))          # True

c.extra = "added outside"             # works, but avoid it: the class does not show this variable
print(c.extra)                        # added outside


