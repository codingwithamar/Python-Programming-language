# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 0_Cocktail_Code.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/0_Cocktail_Code.py
# Subject : Python Programming Paradigms
# Description : Real Python programs use several styles together.
# =============================================================================

import asyncio
from dataclasses import dataclass

# OBJECT-ORIENTED: a clear data type (immutable, a bit functional too)
@dataclass(frozen=True)
class Student:
    name: str
    mark: int

# FUNCTIONAL: small pure functions with no side effects
def has_passed(student, pass_mark=40):
    return student.mark >= pass_mark

def average(numbers):
    return sum(numbers) / len(numbers)

# DECLARATIVE: a comprehension says WHAT we want
def passed_marks(students):
    return [s.mark for s in students if has_passed(s)]

# ASYNC / EVENT-DRIVEN: waiting work (a pretend network call)
async def load_students():
    await asyncio.sleep(0.1)
    return [Student("Amar", 45), Student("Sara", 82), Student("Ravi", 30),
            Student("Priya", 67), Student("Neel", 91)]

# PROCEDURAL: main() is the list of steps, and the only place with side effects (printing)
async def main():
    students = await load_students()
    print(f"Average of passed: {average(passed_marks(students))}")     # Average of passed: 71.25

if __name__ == "__main__":
    asyncio.run(main())
