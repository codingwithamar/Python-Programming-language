# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1v_Class_Attributes.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/1_Attributes_Variables/1_Class_Attributes_Variables.py/1v_Class_Attributes.py
# Subject : Object Oriented Proggramming / Classes / Attributes / Class Attributes/Variables
# Description : Class Attributes/Variables - Dataclasses and ClassVar
# =============================================================================

from dataclasses import dataclass
from typing import ClassVar

@dataclass
class Item:
    name: str
    price: float
    tax_rate: ClassVar[float] = 0.18       # a CLASS attribute: not a field

    def total(self):
        return self.price * (1 + self.tax_rate)

print(Item("pen", 10))                     # Item(name='pen', price=10)    (tax_rate is not shown)
print(round(Item("pen", 10).total(), 2))   # 11.8
print(Item.tax_rate)                       # 0.18

# Without ClassVar, an annotated name with a default becomes an INSTANCE field
@dataclass
class Item2:
    name: str
    tax_rate: float = 0.18

print(Item2("pen"))                        # Item2(name='pen', tax_rate=0.18)

