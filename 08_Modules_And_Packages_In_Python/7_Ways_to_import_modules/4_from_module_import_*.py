# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4_from_module_import_*.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/4_from_module_import_*.py
# Subject : Modules and Packages in Python
# Description : from module import * - Basic Example
# =============================================================================

from calculator import *             # calculator.py has  __all__ = ["add", "multiply", "PI"]

print(add(2, 3))                  # 5
print(multiply(2, 3))             # 6
print(PI)                         # 3.14159
# print(subtract(5, 2))           # NameError: not in __all__
# print(_secret)                  # NameError: starts with an underscore

