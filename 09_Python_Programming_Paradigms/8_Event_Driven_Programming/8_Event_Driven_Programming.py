# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 8_Event_Driven_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/8_Event_Driven_Programming/8_Event_Driven_Programming.py
# Subject : Python Programming Paradigms
# Description : Event Driven Programming - Basic Example
# =============================================================================

handlers = {}

def on(event):        # decorator: register a handler for an event
    def register(func):
        handlers.setdefault(event, []).append(func)
        return func
    return register

def emit(event, *args):
    for handler in handlers.get(event, []):
        handler(*args)

@on("result_published")
def send_email(name, mark):
    print(f"email to {name}: you scored {mark}")

@on("result_published")
def update_dashboard(name, mark):
    print(f"dashboard: {name} = {mark}")

emit("result_published", "Amar", 45)
# email to Amar: you scored 45
# dashboard: Amar = 45
