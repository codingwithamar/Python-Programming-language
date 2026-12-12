# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_Protected_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/2_Protected_Methods/2i_Protected_methods.py
# Subject : Classes / Methods / Methods Naming Types / Protected Method
# Description : Protected Methods - Basic Example
# =============================================================================

class Report:
    def build(self):
        return self._header() + "BODY"

    def _header(self):                     # protected helper
        return "HEADER|"

r = Report()
print(r.build())    # HEADER|BODY
print(r._header())  # HEADER|(it works, but you should not call it from outside)

