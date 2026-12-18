# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Way3_Getter_Setter_Deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Way3_Getter_Setter_Deleter.py
# Subject : OOP Piller - Encapsulation
# Description : Way 3: .getter, .setter, .deleter step by step
# =============================================================================

class Step:
    def __init__(self):
        self._v = 0

    def _get(self):
        return self._v

    def _set(self, value):
        self._v = value

    v = property()                             # an empty property
    v = v.getter(_get)
    v = v.setter(_set)

s = Step()
s.v = 4
print(s.v)                                     # 4

