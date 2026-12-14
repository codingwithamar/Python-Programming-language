# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 6_Generator_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/6_Generator_Methods/6_Generator_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Generator Methods
# Description : Generator Methods - Concept Examples
# =============================================================================

class Numbers:
    def generate(self):
        yield 10
        yield 20
        yield 30

obj = Numbers()

for num in obj.generate():
    print(num)

