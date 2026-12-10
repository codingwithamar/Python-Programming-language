# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 3ii_Static_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/3_Static_Methods/3ii_Static_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Static Methods
# Description : Static Methods - Advanced Examples
# =============================================================================

# 1. A helper used by the class itself
class FileName:
    ALLOWED = (".csv", ".json")

    def __init__(self, name):
        if not FileName.is_valid(name):
            raise ValueError("unsupported file type")
        self.name = name

    @staticmethod
    def is_valid(name):
        return name.lower().endswith(FileName.ALLOWED)

print(FileName.is_valid("data.CSV"))           # True
print(FileName("report.json").name)            # report.json
try:
    FileName("notes.txt")
except ValueError as error:
    print(error)                               # unsupported file type

# 2. What Python really stores
print(type(FileName.__dict__["is_valid"]).__name__)    # staticmethod
print(type(FileName.is_valid).__name__)                # function   (you get the plain function)

# 3. A static method can be overridden in a subclass
class Greeter:
    @staticmethod
    def hello():
        return "hello"

class Polite(Greeter):
    @staticmethod
    def hello():
        return "good day"

print(Greeter.hello(), Polite.hello())         # hello good day

# 4. A static method with several parameters
class Convert:
    @staticmethod
    def km_to_miles(km, factor=0.621371):
        return round(km * factor, 2)

print(Convert.km_to_miles(10))                 # 6.21

# 5. Static or a plain module function? If the helper has nothing to do with the class,
#    a normal function in the module is simpler. Use @staticmethod to keep a helper next to its class.



