# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Way2_Getter_Setter_Deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Way2_Getter_Setter_Deleter.py
# Subject : OOP Piller - Encapsulation
# Description : Way 2: The property() function (the same thing, written out)
# =============================================================================

class Box2:
    def __init__(self):
        self._size = 1

    def _get_size(self):
        return self._size

    def _set_size(self, value):
        self._size = value

    def _del_size(self):
        print("deleting size")
        self._size = 0

    size = property(_get_size, _set_size, _del_size, "Size of the box")
    #                 fget       fset       fdel      doc

b = Box2()
b.size = 7
print(b.size)                                  # 7
del b.size                                     # deleting size
print(Box2.size.__doc__)                       # Size of the box
