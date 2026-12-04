# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 7_Declarative_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/7_Declarative_Programming/7_Declarative_Programming.py
# Subject : Python Programming Paradigms
# Description : DDeclarative Style - Basic Example
# =============================================================================

marks = [45, 82, 30, 67, 91]

# Imperative: how
passed = []
for m in marks:
    if m >= 40:
        passed.append(m)

# Declarative: what
passed2 = [m for m in marks if m >= 40]

print(passed == passed2)                      # True
print(sum(passed2) / len(passed2))            # 71.25
