# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1iv_Instance_Variables.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/2_Instance_Attributes_Variables/1iv_Instance_Variables.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Instance Variables
# Description : Instance Attributes/Variables - Default values and checks
# =============================================================================

class User:
    def __init__(self, name, role="guest", active=True):
        if not name:
            raise ValueError("name is required")
        self.name = name
        self.role = role
        self.active = active

print(vars(User("Amar")))                         # {'name': 'Amar', 'role': 'guest', 'active': True}
print(vars(User("Sara", role="admin")))           # {'name': 'Sara', 'role': 'admin', 'active': True}

try:
    User("")
except ValueError as error:
    print(error)                                   # name is required
    
