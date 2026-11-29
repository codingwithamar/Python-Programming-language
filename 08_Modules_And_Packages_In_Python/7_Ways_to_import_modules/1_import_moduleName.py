# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1_import_moduleName.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/1_import_moduleName.py
# Subject : Modules and Packages in Python
# Description : import moduleName (Import whole module) - Simple Example
# =============================================================================

import calculator                    # prints: calculator is loading

print("calculator is loading")
print(calculator.add(2, 3))          # 5
print(calculator.PI)                 # 3.14159
print(type(calculator).__name__)     # module

# print(add(2, 3))                # NameError: "add" is not defined. Write toolbox.add

