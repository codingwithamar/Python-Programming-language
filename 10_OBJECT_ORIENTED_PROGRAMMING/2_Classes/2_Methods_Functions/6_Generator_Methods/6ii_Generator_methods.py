# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 6ii_Generator_methods.py
# Path    : Python-Programming-Language/10_OBJECT_ORIENTED_PROGRAMMING/2_Classes/2_Methods_Functions/6_Generator_Methods/6ii_Generator_methods.py
# Subject : Object Oriented Proggramming / Classes / Methods / Generator Methods
# Description : Generator Methods - Advanced Examples
# =============================================================================

class Playlist:
    def __init__(self, *songs):
        self.songs = list(songs)

    def __iter__(self):                          # a generator method
        for song in self.songs:
            yield song

p = Playlist("A", "B", "C")
print(list(p), list(p))                          # ['A', 'B', 'C'] ['A', 'B', 'C']   (reusable)
print("B" in p)                                  # True     (in works through iteration)
print(sorted(p, reverse=True))                   # ['C', 'B', 'A']

try:
    next(p)                                      # the object is iterable, but not an iterator
except TypeError:
    print("Playlist is iterable, but not an iterator")

it = iter(p)                                     # iter() creates the generator
print(next(it))                                  # A


#%% 2.Several generator methods on one object
class Numbers:
    def __init__(self, *values):
        self.values = values

    def evens(self):
        for v in self.values:
            if v % 2 == 0:
                yield v

    def odds(self):
        for v in self.values:
            if v % 2:
                yield v

    def squares(self):
        for v in self.values:
            yield v * v

    def __iter__(self):
        yield from self.values                   # delegate to another iterable

n = Numbers(1, 2, 3, 4, 5)
print(list(n.evens()), list(n.odds()), list(n.squares()))
# [2, 4] [1, 3, 5] [1, 4, 9, 16, 25]
print(list(n))                                   # [1, 2, 3, 4, 5]

#%% 3. A recursive generator method with yield from (tree walk)
class Node:
    def __init__(self, value, children=()):
        self.value = value
        self.children = list(children)

    def walk(self):
        yield self.value
        for child in self.children:
            yield from child.walk()              # hand over to the child's generator

    def __iter__(self):
        return self.walk()                       # a method may also RETURN a generator

tree = Node(1, [Node(2, [Node(4)]), Node(3)])
print(list(tree.walk()))                         # [1, 2, 4, 3]
print(list(tree))                                # [1, 2, 4, 3]
print(sum(tree))                                 # 10

#%% 4. Read a big file lazily and chain generator methods
import pathlib
import tempfile

class LogFile:
    def __init__(self, path):
        self.path = path

    def lines(self):
        with open(self.path) as f:               # the file stays open while the generator is active
            for line in f:
                yield line.rstrip("\n")

    def errors(self):
        for line in self.lines():                # one generator method uses another
            if "ERROR" in line:
                yield line

path = pathlib.Path(tempfile.mkdtemp(), "app.log")
path.write_text("INFO start\nERROR disk full\nINFO ok\nERROR network down\n")

log = LogFile(path)
print(list(log.errors()))                        # ['ERROR disk full', 'ERROR network down']
print(next(log.lines()))                         # INFO start    (only the first line was read)

#%% 5. Pages of data as one stream
class Api:
    def _page(self, number):                     # pretend each call is a network request
        data = {1: ["a", "b"], 2: ["c", "d"], 3: ["e"]}
        return data.get(number, [])

    def items(self):
        page = 1
        while True:
            rows = self._page(page)
            if not rows:
                return                           # the generator ends
            yield from rows
            page += 1

print(list(Api().items()))                       # ['a', 'b', 'c', 'd', 'e']

#%% 6. Trap: state kept in self is shared between generators
class Shared:
    def __init__(self):
        self.pos = 0

    def gen(self):
        while self.pos < 3:
            yield self.pos
            self.pos += 1                        # changes the OBJECT, not the generator

s = Shared()
a = s.gen()
b = s.gen()
print(next(a), next(b), next(a), next(b))        # 0 0 1 2    <- they disturb each other

class Separate:
    def gen(self):
        pos = 0                                  # a LOCAL variable: private to each generator
        while pos < 3:
            yield pos
            pos += 1

s = Separate()
a, b = s.gen(), s.gen()
print(next(a), next(b), next(a), next(b))        # 0 0 1 1    <- independent

#%% 7. Two-way generator method with send()
class Stats:
    def running_average(self):
        total = 0
        count = 0
        average = None
        while True:
            value = yield average                # gives the average, receives the next value
            total += value
            count += 1
            average = total / count

avg = Stats().running_average()
next(avg)                                        # start the generator
print(avg.send(10), avg.send(20), avg.send(30))  # 10.0 15.0 20.0

#%% 8. Generator class methods and static methods
class Fib:
    @staticmethod
    def numbers(limit):
        a, b = 0, 1
        while a < limit:
            yield a
            a, b = b, a + b

    @classmethod
    def evens(cls, limit):
        for n in cls.numbers(limit):
            if n % 2 == 0:
                yield n

print(list(Fib.numbers(30)))                     # [0, 1, 1, 2, 3, 5, 8, 13, 21]
print(list(Fib.evens(30)))                       # [0, 2, 8]

#%% 9. A generator method returns a generator, a method may also return a generator expression
class Data:
    def __init__(self, numbers):
        self.numbers = numbers

    def squares_gen(self):                       # generator method
        for n in self.numbers:
            yield n * n

    def squares_expr(self):                      # normal method that returns a generator expression
        return (n * n for n in self.numbers)

d = Data([1, 2, 3])
print(list(d.squares_gen()), list(d.squares_expr()))      # [1, 4, 9] [1, 4, 9]

#%% 10. Cleanup with try/finally and close()
class Resource:
    def items(self):
        print("open")
        try:
            yield 1
            yield 2
        finally:
            print("close")                       # runs even if the loop stops early

g = Resource().items()
print(next(g))                                   # open, then 1
g.close()                                        # close

#%% 11. A property that is a generator
class Team:
    def __init__(self, *names):
        self._names = names

    @property
    def upper_names(self):                       # reading it returns a generator
        for n in self._names:
            yield n.upper()

print(list(Team("amar", "sara").upper_names))    # ['AMAR', 'SARA']

#%% 12. Async generator method (preview)
import asyncio

class Feed:
    async def ticks(self, n):
        for i in range(n):
            await asyncio.sleep(0)               # a wait that does not block
            yield i

async def main():
    print([t async for t in Feed().ticks(3)])    # [0, 1, 2]

asyncio.run(main())

#%% 13. Type hints
from collections.abc import Iterator, Generator

class Countdown2:
    def values(self) -> Iterator[int]:                       # simple: only yields values
        yield 3
        yield 2

    def averager(self) -> Generator[float, float, None]:    # yield type, send type, return type
        ...

#%% 14. Memory: list method versus generator method
import sys

class Source:
    def __init__(self, n):
        self.n = n

    def as_list(self):
        return [i * i for i in range(self.n)]     # builds everything now

    def as_gen(self):
        for i in range(self.n):                   # builds one value at a time
            yield i * i

s = Source(1_000_000)
print(sys.getsizeof(s.as_list()) > sys.getsizeof(s.as_gen()))   # True
print(sum(s.as_gen()))                                          # 333332833333500000








