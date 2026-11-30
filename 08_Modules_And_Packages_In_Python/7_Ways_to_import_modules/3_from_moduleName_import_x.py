# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3_from_moduleName_import_x.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/3_from_moduleName_import_x.py
# Subject : Modules and Packages in Python
# Description : from module name import x - Basic Example
# =============================================================================

from calculator import add, multiply          # no second "loading" message

print(add(2, 3))                  # 5
print(multiply(2, 3))             # 6
# print(calculator.PI)            # NameError: the name "calculator" was NOT bound

