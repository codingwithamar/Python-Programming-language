# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 5_Imperative_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/5_Imperative_Programming/5_Imperative_Programming.py
# Subject : Python Programming Paradigms
# Description : Imperative Programming - Basic Example
# =============================================================================

marks = [45, 82, 30, 67, 91]

total = 0
count = 0
for m in marks:
    if m >= 40:
        total += m          # change the state
        count += 1          # change the state

print(total / count)        # 71.25

