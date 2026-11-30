# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2i_import_moduleName_as_alias.py
# Path    : Python-Programming-Language/08_Modules_And_Packages_In_Python/7_Ways_to_import_modules/2i_import_moduleName_as_alias.py
# Subject : Modules and Packages in Python
# Description : import moduleName as alias - Advanced Example
# =============================================================================

import calculator

# 1. An alias is only another name for the SAME module object
import calculator as tb
print(tb is calculator)                          # True

# 2. A long dotted name becomes short. With "as", the alias points to the LAST part
import os.path as osp
print(osp is os.path)                         # True    (osp is os.path, not os)

import xml.etree.ElementTree as ET
print(ET.__name__)                            # xml.etree.ElementTree

# 3. A fallback import: use a faster library if it exists
try:
    import ujson as fastjson                  # a faster JSON library (third-party)
except ImportError:
    import json as fastjson                   # fall back to the standard one
print(fastjson.__name__)                      # json   (when ujson is not installed)

# 4. Avoid a clash with your own name
import json as stdlib_json
json = {"my": "variable"}
print(stdlib_json.dumps(json))                # {"my": "variable"}

# 5. The original name is NOT bound when you use an alias
ns = {}
exec("import calculator as tb2", ns)
print("tb2" in ns, "calculator" in ns)           # True False

# 6. The same idea works with "from ... import ... as ..."
from calculator import add as plus
print(plus(1, 2))                             # 3

