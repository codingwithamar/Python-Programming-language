# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_Protected_and_Private_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/Protected_and_Private_Methods/3_Protected_and_Private_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods
# Description : Protected and Private Methods - Advanced Example
# =============================================================================

# Name mangling means a subclass does NOT override a private method by accident
class Sub(Report):
    def __body(self):                    # stored as _Sub__body, a different name
        return "OTHER"

print(Sub().build())                     # HEADER|BODY   (the parent's private method is still used)

# A protected method CAN be overridden
class Sub2(Report):
    def _header(self):
        return "NEW HEADER|"

print(Sub2().build())                    # NEW HEADER|BODY

# Look at the names stored in the class
print([n for n in vars(Report) if "body" in n])        # ['_Report__body']

