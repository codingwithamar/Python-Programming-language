# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_Deleter_Property.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/3_Encapsulation/Properties/Deleter/1_Deleter_Property.py
# Subject : OOP Piller - Encapsulation - Properties
# Description : The Deleter (@name.deleter) - Basic
# =============================================================================

class Session:
    def __init__(self):
        self._token = "abc123"

    @property
    def token(self):
        return self._token

    @token.deleter
    def token(self):
        print("token removed")
        self._token = None                     # reset (instead of removing the name)

s = Session()
print(s.token)                                 # abc123
del s.token                                    # token removed
print(s.token)                                 # None

