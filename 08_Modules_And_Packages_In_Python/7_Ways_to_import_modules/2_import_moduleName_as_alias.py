# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_import_moduleName_as_alias.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/2_import_moduleName_as_alias.py
# Subject : Modules and Packages in Python
# Description : import moduleName as alias - Simple Example
# =============================================================================

import math as m
print(m.sqrt(16))                 # 4.0
# print(math.sqrt(16))            # NameError: "math" was NOT bound

import calculator as tb
print(tb.add(1, 1))               # 2

