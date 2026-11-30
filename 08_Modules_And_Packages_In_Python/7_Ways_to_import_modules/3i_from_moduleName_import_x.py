# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3i_from_moduleName_import_x.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/3i_from_moduleName_import_x.py
# Subject : Modules and Packages in Python
# Description : from module name import x - Advanced Example
# =============================================================================

import calculator

# 1. Rename while importing
from calculator import subtract as minus
print(minus(5, 2))                # 3   (works even though subtract is not in __all__)

# 2. Many names in brackets, one per line (PEP 8 style for long lists)
from calculator import (
    add,
    multiply,
    PI,
)

# 3. A copied name does NOT follow later changes of the module
from calculator import PI
calculator.PI = 3                    # change the value inside the module
print(PI, calculator.PI)             # 3.14159 3   -> PI still points to the old value
calculator.PI = 3.14159              # put it back

# 4. A name that does not exist
try:
    from calculator import divide
except ImportError as error:
    print(error)                  # cannot import name 'divide' from 'calculator' (...)

# 5. Importing a submodule from a package
from os import path
from xml.etree import ElementTree
print(path.basename("/a/b.txt"))  # b.txt

# 6. The later import wins when names clash
from math import sqrt
from cmath import sqrt            # replaces the first sqrt
print(sqrt(-4))                   # 2j   (the cmath version)

# 7. Your own variable can replace an imported name by accident
from calculator import add
add = 5                           # the function is gone
# add(1, 2)                       # TypeError: 'int' object is not callable


