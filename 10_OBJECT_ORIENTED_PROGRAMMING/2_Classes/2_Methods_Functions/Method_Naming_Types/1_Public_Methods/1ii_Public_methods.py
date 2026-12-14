# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1ii_Public_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/A_Method_Naming_Types/1_Public_Methods/1ii_Public_methods.py
# Subject : Classes / Methods / Methods Naming Types / Public Method
# Description : Public Methods - Advanced Example
# =============================================================================

# 1. A public method is the "front door": it checks input, then uses internal helpers
class Order:
    def __init__(self, price, qty):
        self.price = price
        self.qty = qty

    def total(self):                       # public API
        if self.qty <= 0:
            raise ValueError("qty must be positive")
        return self._with_tax(self.price * self.qty)

    def _with_tax(self, amount):           # internal helper (protected)
        return round(amount * 1.18, 2)

print(Order(100, 2).total())               # 236.0

# 2. Public methods are what subclasses and other code depend on, so keep them stable
class SaleOrder(Order):
    def total(self):                       # same name, same meaning: safe to override
        return round(super().total() * 0.9, 2)

print(SaleOrder(100, 2).total())           # 212.4

# 3. Duck typing uses public method names
class Duck:
    def speak(self):
        return "Quack"

class Robot:
    def speak(self):
        return "Beep"

for thing in (Duck(), Robot()):
    print(thing.speak())                   # Quack   Beep

# 4. Naming: snake_case, and a verb for an action (get_total, send_email, is_valid)
