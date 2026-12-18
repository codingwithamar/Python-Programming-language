# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Way1_Getter_Setter_Deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Way1_Getter_Setter_Deleter.py
# Subject : OOP Piller - Encapsulation
# Description : Way 1: Decorators (the standard way)
# =============================================================================

class Box:
    def __init__(self):
        self._size = 1

    @property
    def size(self):
        """Size of the box."""
        return self._size

    @size.setter
    def size(self, value):
        self._size = value

    @size.deleter
    def size(self):
        self._size = 0

b = Box()
b.size = 5
print(b.size)                                  # 5
del b.size
print(b.size)                                  # 0
