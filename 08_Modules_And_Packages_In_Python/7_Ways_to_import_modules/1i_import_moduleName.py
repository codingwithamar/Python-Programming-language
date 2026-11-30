# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1i_import_moduleName.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/1i_import_moduleName.py
# Subject : Modules and Packages in Python
# Description : import moduleName (Import whole module) - Advanced Example
# =============================================================================

import os.path                    # a submodule: binds the name "os" (the top package)
print(os.path.join("a", "b"))     # a/b   (a\b on Windows)

import math, json                 # several modules in one line (works, but PEP 8 prefers one per line)
print(math.sqrt(16), json.dumps([1]))      # 4.0 [1]

# The module is cached, so a second import does not run it again
import sys
import calculator                    # prints nothing this time
print("calculator" in sys.modules)   # True

# An import inside a function: the name is local to that function
def read_json(text):
    import json
    return json.loads(text)

print(read_json("[1, 2]"))        # [1, 2]

# Import by a name stored in a string
import importlib
print(importlib.import_module("calculator") is calculator)    # True

# Names never clash, because each module keeps its own namespace
def add(a, b):                    # your own function
    return "mine"

print(add(1, 1), calculator.add(1, 1))        # mine 2

