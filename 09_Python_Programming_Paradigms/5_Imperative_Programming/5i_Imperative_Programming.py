# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 5i_Imperative_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/5_Imperative_Programming/5i_Imperative_Programming.py
# Subject : Python Programming Paradigms
# Description : Imperative Programming - Advanced Example
# =============================================================================

# 1. The order of statements matters, because state changes
balance = 100
balance += 50
balance -= 30
print(balance)                             # 120

# 2. A state machine: the variable "state" moves step by step
state = "start"
trace = []
while state != "end":
    trace.append(state)
    if state == "start":
        state = "running"
    elif state == "running":
        state = "stopping"
    else:
        state = "end"
print(trace)                               # ['start', 'running', 'stopping']

# 3. Changing data in place
marks = [45, 82, 30, 67, 91]
marks.sort()                               # the SAME list is changed
print(marks)                               # [30, 45, 67, 82, 91]

# 4. The risk: shared state changed from anywhere
settings = {"debug": False}

def turn_on():
    settings["debug"] = True               # a hidden change

turn_on()
print(settings)                            # {'debug': True}

# 5. Running totals with a loop and an accumulator
running = []
total = 0
for m in [45, 82, 30]:
    total += m
    running.append(total)
print(running)                             # [45, 127, 157]
