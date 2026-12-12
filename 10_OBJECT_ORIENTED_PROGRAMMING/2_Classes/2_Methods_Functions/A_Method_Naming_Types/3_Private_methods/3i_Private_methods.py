# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3i_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/3_Private_methods/3i_Private_methods.py
# Subject : Classes / Methods / Methods Naming Types / Private Method
# Description : Private Methods - Basic Example
# =============================================================================

class Report:
    def build(self):
        return "HEADER|" + self.__body()

    def __body(self):                      # private
        return "BODY"

r = Report()
print(r.build())                           # HEADER|BODY

try:
    r.__body()
except AttributeError:
    print("AttributeError: there is no name __body")

print(r._Report__body())                   # BODY   (the real, mangled name still works)
print(hasattr(Report, "__body"))           # False
print(hasattr(Report, "_Report__body"))    # True

