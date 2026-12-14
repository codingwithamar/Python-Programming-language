# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : Combine_All_Naming_Methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/Combine_All_Naming_Methods.py
# Subject : Classes / Methods / Methods Naming Types
# Description : Combine All Naming Methods
# =============================================================================

class Order:
    def __init__(self, price, qty):          # special: called by Order(...)
        self.price = price
        self.qty = qty
        self.__validate()                    # private helper

    def total(self):                         # public: the interface
        return self._apply_discount(self.price * self.qty)

    def _apply_discount(self, amount):       # protected: hook for subclasses
        return amount

    def __validate(self):                    # private: only this class
        if self.price <= 0 or self.qty <= 0:
            raise ValueError("price and qty must be positive")

    def __repr__(self):                      # special: called by repr() and print()
        return f"{type(self).__name__}({self.price}, {self.qty})"

    def __len__(self):                       # special: called by len()
        return self.qty

class SaleOrder(Order):
    def _apply_discount(self, amount):       # overrides the protected method: works
        return amount * 0.9

    def __validate(self):                    # NOT an override: a different mangled name
        print("never called by the parent")

print(Order(100, 2).total())                 # 200
print(SaleOrder(100, 2).total())             # 180.0      (the subclass changed the protected step)
print(SaleOrder(100, 2), len(SaleOrder(100, 2)))    # SaleOrder(100, 2) 2

# Classify the names of a class
def kind(cls, name):
    if name.startswith("__") and name.endswith("__"):
        return "special"
    if name.startswith(f"_{cls.__name__}__"):
        return "private (mangled)"
    if name.startswith("_"):
        return "protected"
    return "public"

for name in dir(Order):
    if not (name.startswith("__") and name.endswith("__")):
        print(f"{name:<20} {kind(Order, name)}")
# _Order__validate     private (mangled)
# _apply_discount      protected
# total                public

