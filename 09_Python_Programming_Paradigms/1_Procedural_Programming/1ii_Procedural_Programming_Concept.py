# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 1ii_Procedural_Programming_Concept.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/1_Procedural_Programming/1ii_Procedural_Programming_Concept.py
# Subject : Python Programming Paradigms
# Description : Procedural Programming - Advanced Example
# =============================================================================

# A small report program: each function does ONE job

def read_orders():
    return [("pen", 10, 3), ("book", 200, 1), ("bag", 500, 0)]

def keep_valid(rows):
    result = []
    for item, price, qty in rows:
        if qty > 0:
            result.append((item, price, qty))
    return result

def make_report(rows):
    lines = []
    for item, price, qty in rows:
        lines.append(f"{item:<6}{price * qty:>6}")
    return "\n".join(lines)

def main():                          # the top of the program
    rows = read_orders()
    valid = keep_valid(rows)
    print(make_report(valid))

if __name__ == "__main__":           # run only when the file is started directly
    main()

    