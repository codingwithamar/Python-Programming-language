# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 7i_Declarative_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/7_Declarative_Programming/7i_Declarative_Programming.py
# Subject : Python Programming Paradigms
# Description : DDeclarative Style - Advanced Example
# =============================================================================

import argparse
import sqlite3

# 1. SQL: say the result, the database finds the way
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE students (name TEXT, mark INTEGER)")
con.executemany("INSERT INTO students VALUES (?, ?)",
                [("Amar", 45), ("Sara", 82), ("Ravi", 30), ("Priya", 67), ("Neel", 91)])

print(con.execute("SELECT AVG(mark) FROM students WHERE mark >= 40").fetchone()[0])   # 71.25
print(con.execute("SELECT name FROM students WHERE mark >= 60 ORDER BY mark DESC").fetchall())
# [('Neel',), ('Sara',), ('Priya',)]

# 2. argparse: declare the arguments, the library does the parsing
parser = argparse.ArgumentParser()
parser.add_argument("--pass-mark", type=int, default=40)
args = parser.parse_args(["--pass-mark", "60"])
print(args.pass_mark)                         # 60

# 3. match-case (Python 3.10+): describe the shapes you expect
def describe(command):
    match command.split():
        case ["show", name]:
            return f"showing {name}"
        case ["list"]:
            return "listing all"
        case _:
            return "unknown"

print(describe("show Amar"), "|", describe("list"), "|", describe("quit"))
# showing Amar | listing all | unknown

# 4. Dictionary and set comprehensions
students = [("Amar", 45), ("Sara", 82), ("Ravi", 30)]
print({name: mark >= 40 for name, mark in students})     # {'Amar': True, 'Sara': True, 'Ravi': False}
print({name[0] for name, _ in students})                 # a set of first letters

# 5. A dataclass declares the fields, Python writes __init__, __repr__, and __eq__
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    mark: int = 0

print(Student("Amar", 45))                    # Student(name='Amar', mark=45)

