# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 6i_Generator_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/6_Generator_Methods/6i_Generator_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Generator Methods
# Description : Generator Methods - Basic Examples
# =============================================================================

class Countdown:
    def __init__(self, start):
        self.start = start

    def values(self):                            # a generator method
        n = self.start
        while n > 0:
            yield n
            n -= 1

c = Countdown(3)
print(list(c.values()))                          # [3, 2, 1]

for v in c.values():                             # every call gives a NEW generator
    print(v)                                     # 3  2  1

g = c.values()
print(type(g).__name__)                          # generator
print(next(g), next(g))                          # 3 2

