# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 2_Abstraction_Through_Method.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/4_Abstraction/3_Approaches_to_Abstraction_in_Python/1_Abstraction_through_Functions_and_Classes_and_APIs/2_Abstraction_Through_Method.py
# Subject : OOP Piller - Abstraction
# Description : Abstraction Through Methods - Basic
# =============================================================================

class Printer:
    def print_document(self, text):     # the public "button"
        data = self._format(text)
        self._send(data)
        return "printed"

    def _format(self, text):            # hidden step (protected by convention)
        return text.upper()

    def _send(self, data):              # hidden step
        print("sending:", data)

p = Printer()
print(p.print_document("hello"))
# sending: HELLO
# printed
