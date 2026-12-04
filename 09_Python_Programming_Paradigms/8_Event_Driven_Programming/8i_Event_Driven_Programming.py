# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 8i_Event_Driven_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/8_Event_Driven_Programming/8i_Event_Driven_Programming.py
# Subject : Python Programming Paradigms
# Description : Event Driven Programming - Advanced Example
# =============================================================================

import asyncio
import sched
import time

# 1. asyncio: three slow lookups at the same time on ONE thread
async def fetch_result(name, seconds):
    await asyncio.sleep(seconds)                # pretend this is a network call
    return f"{name} fetched"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_result("Amar", 1),
        fetch_result("Sara", 1),
        fetch_result("Ravi", 1),
    )
    print(results, f"{time.perf_counter() - start:.1f}s")
    # ['Amar fetched', 'Sara fetched', 'Ravi fetched'] 1.0s   (not 3.0s)

asyncio.run(main())

# 2. sched: events that fire at a time (your Module 4 topic)
scheduler = sched.scheduler(time.time, time.sleep)
scheduler.enter(0.1, 1, lambda: print("timer event fired"))
scheduler.run()                                 # timer event fired

# 3. Limit how many run at once with a Semaphore
async def limited(sem, name):
    async with sem:
        await asyncio.sleep(0.2)
        return name

async def main2():
    sem = asyncio.Semaphore(2)                  # at most 2 at a time
    start = time.perf_counter()
    await asyncio.gather(*(limited(sem, n) for n in "ABCD"))
    print(f"{time.perf_counter() - start:.1f}s")        # about 0.4s

asyncio.run(main2())

# 4. A GUI works the same way (shown, not run):
#    button = Button(window, text="Publish", command=on_publish_clicked)
#    window.mainloop()        # the loop waits, and calls on_publish_clicked on each click

