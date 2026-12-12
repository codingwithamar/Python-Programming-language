# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Protected_and_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/Protected_and_Private_Methods/2_Protected_and_Private_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods
# Description : Protected and Private Methods - Basic Example
# =============================================================================

class Report:
    def build(self):
        return self._header() + self.__body()

    def _header(self):                   # protected helper
        return "HEADER|"

    def __body(self):                    # private helper
        return "BODY"

r = Report()
print(r.build())            # HEADER|BODY
print(r._header())          # HEADER|   (works, but you should not)
# r.__body()                # AttributeError
print(r._Report__body())    # BODY      (the mangled name still works)

