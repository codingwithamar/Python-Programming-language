# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 4i_Special_Dunder_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/4_Special_Dunder_Methods/4i_Special_Dunder_methods.py
# Subject : Classes / Methods / Methods Naming Types / Special Dunder Method
# Description : Special dunder Methods - Basic Example
# =============================================================================

class Playlist:
    def __init__(self, *songs):            # called by Playlist("A", "B")
        self._songs = list(songs)

    def __len__(self):                     # called by len(p)
        return len(self._songs)

    def __repr__(self):                    # called by repr(p) and print(p)
        return f"Playlist({self._songs})"

p = Playlist("A", "B", "C")

# Normal Method
print(len(p))           # 3	    internally p.__len__()
print(p)                # Playlist(['A', 'B', 'C'])		Internally p.__str__()

# Special Dunder Methods
print(p.__len__())      # 3
print(p.__str__())      # Playlist(['A', 'B', 'C'])

