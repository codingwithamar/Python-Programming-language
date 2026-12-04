# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4ii_Scripting_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/4_Scripting_Programming/4ii_Scripting_Programming.py
# Subject : Python Programming Paradigms
# Description : Scripting Programming - Advanced Example
# =============================================================================


import os

folder = "images"

for count, filename in enumerate(os.listdir(folder), start=1):
    old_path = os.path.join(folder, filename)

    if os.path.isfile(old_path):
        extension = os.path.splitext(filename)[1]
        new_name = f"image_{count}{extension}"
        new_path = os.path.join(folder, new_name)

        os.rename(old_path, new_path)

print("All files renamed successfully!")


