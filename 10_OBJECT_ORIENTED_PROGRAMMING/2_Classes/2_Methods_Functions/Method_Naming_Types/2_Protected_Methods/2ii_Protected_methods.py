# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2ii_Protected_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/2_Protected_Methods/2ii_Protected_methods.py
# Subject : Classes / Methods / Methods Naming Types / Protected Method
# Description : Protected Methods - Advanced Example
# =============================================================================

# 1. Subclasses may override a protected method (template method pattern)
class Report:
    def build(self):
        return self._header() + self._body() + self._footer()

    def _header(self):
        return "== REPORT ==\n"

    def _body(self):
        raise NotImplementedError("subclass must write _body()")

    def _footer(self):
        return "\n== END =="

class SalesReport(Report):
    def _body(self):                       # a subclass fills in the step
        return "total sales: 100"

print(SalesReport().build())
# == REPORT ==
# total sales: 100
# == END ==

# 2. A subclass can call the parent's protected method
class FancyReport(SalesReport):
    def _header(self):
        return "*** " + super()._header().strip() + " ***\n"

print(FancyReport().build().splitlines()[0])        # *** == REPORT == ***

# 3. Nothing stops outside code. The underscore is only a message
print(SalesReport()._body())               # total sales: 100

# 4. dir() shows it, but help() hides it
print("_header" in dir(Report))            # True
# help(Report) lists build(), but not _header(), _body(), _footer()

# 5. Tools understand the signal: linters (pylint, flake8-bugbear) warn when code outside the class uses obj._method()

# 6. For module-level names, a single underscore is also a signal:
#    "from module import *" does NOT import names that start with an underscore.

