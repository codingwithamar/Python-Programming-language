# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Way4_Getter_Setter_Deleter.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Way4_Getter_Setter_Deleter.py
# Subject : OOP Piller - Encapsulation
# Description : Way 4: Look inside a property
# =============================================================================

print(Box.size)                                # <property object at 0x...>
print(Box.size.fget.__name__)                  # size
print(Box.size.fset.__name__)                  # size
print(Box.size.fdel.__name__)                  # size
print(Box.size.__doc__)                        # Size of the box.

class ReadOnly:
    @property
    def x(self):
        return 1

print(ReadOnly.x.fset, ReadOnly.x.fdel)        # None None
