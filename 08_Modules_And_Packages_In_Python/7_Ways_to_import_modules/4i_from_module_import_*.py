# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4i_from_module_import_*.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/4i_from_module_import_*.py
# Subject : Modules and Packages in Python
# Description : from module import * - Advanced Example
# =============================================================================

# 1. With __all__: only the listed names
ns = {}
exec("from calculator import *", ns)
print(sorted(k for k in ns if not k.startswith("__")))
# ['PI', 'add', 'multiply']

# 2. Without __all__: all names that do not start with "_", including imports
ns2 = {}
exec("from plain_tools import *", ns2)
print(sorted(k for k in ns2 if not k.startswith("__")))
# ['PI', 'f', 'os']      -> "os" came too, but "_hidden" did not

# 3. A big standard module
ns3 = {}
exec("from math import *", ns3)
print("sqrt" in ns3, "pi" in ns3)       # True True

# 4. __all__ does not block an explicit import
from calculator import subtract            # works
print(subtract(5, 2))                   # 3

# 5. Star imports are allowed only at the top level of a file
#def bad():
#    from calculator import *               # SyntaxError: import * only allowed at module level

