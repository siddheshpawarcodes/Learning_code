# Python reference

A one-page memory aid for the syntax you use every day. Every Python block below runs on its own, so you can paste any of them into a Python lesson editor on this site and press Run. For the explanations, see the [Python tracks](../python/README.md).

## Values, strings and numbers

```python
age = 17                      # int
price = 4.5                   # float
name = "Asha"                 # str (single or double quotes)
ok = age >= 18 and not name.isdigit()   # bool: and, or, not
print(f"{name} is {age}, next year {age + 1}, price {price:.2f}")   # f-string
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)    # 3.5 3 1 1024  (true, floor, remainder, power)
print("  Hello ".strip().lower(), "a,b,c".split(","), "-".join(["a", "b"]), "hello"[1:3])
```

## Lists, tuples, sets, dictionaries

```python
nums = [3, 1, 2]
nums.append(4); nums.sort(); print(nums, nums[-1], nums[1:3], len(nums))
point = (3, 4)                          # tuple: fixed, can be a dict key
x, y = point                            # unpacking
unique = {1, 2, 2, 3}                   # set: no duplicates, fast `in`
ages = {"asha": 17, "ben": 20}          # dict: key -> value
ages["cy"] = 31
print(ages.get("zed", "unknown"), "ben" in ages, list(ages.items())[:2])
```

## Loops and comprehensions

```python
for i, letter in enumerate("abc", start=1):
    print(i, letter)
squares = [n * n for n in range(5) if n % 2 == 0]       # [0, 4, 16]
lookup = {word: len(word) for word in ["a", "bb"]}      # {'a': 1, 'bb': 2}
total = sum(n for n in range(1, 101))                   # generator expression: no list built
for a, b in zip([1, 2], ["x", "y"]):
    print(a, b)
count = 0
while count < 3:
    count += 1
print(count)
```

## Functions

```python
def greet(name, greeting="Hello", *extras, **options):
    """Say hello. `*extras` collects extra positional arguments, `**options` extra keywords."""
    return f"{greeting}, {name}!"

print(greet("Asha"), greet("Ben", greeting="Hi"))
double = lambda x: x * 2                                # a tiny anonymous function
print(sorted(["bb", "a", "ccc"], key=len, reverse=True), list(map(double, [1, 2])))
```

## Classes and dataclasses

```python
from dataclasses import dataclass

class Counter:
    def __init__(self):
        self.value = 0
    def tick(self):
        self.value += 1
        return self.value

@dataclass
class Point:
    x: float
    y: float = 0.0

c = Counter(); c.tick()
print(c.value, Point(1, 2), Point(1, 2) == Point(1, 2))
```

## Errors

```python
def parse(text):
    try:
        return int(text)
    except ValueError as error:
        print("bad number:", error)
        return None
    finally:
        print("always runs")

parse("12"); parse("twelve")
try:
    raise KeyError("missing")
except (KeyError, IndexError) as error:
    print(type(error).__name__)
```

## Files and text data

```python
import json, tempfile, os
path = os.path.join(tempfile.mkdtemp(), "data.json")
with open(path, "w", encoding="utf-8") as handle:       # `with` closes the file for you
    json.dump({"name": "Asha", "scores": [90, 85]}, handle)
with open(path, encoding="utf-8") as handle:
    data = json.load(handle)
print(data["scores"], json.dumps(data))
```

## Handy standard library

```python
from collections import Counter, defaultdict, deque
import heapq, itertools, re
from pathlib import Path

print(Counter("banana").most_common(2))                 # [('a', 3), ('n', 2)]
groups = defaultdict(list); groups["x"].append(1); print(dict(groups))
queue = deque([1, 2, 3]); queue.popleft(); print(queue) # O(1) at both ends
heap = [5, 1, 3]; heapq.heapify(heap); print(heapq.heappop(heap))   # smallest first
print(list(itertools.combinations("abc", 2)))
print(re.findall(r"\d+", "a1b22c333"), Path("a/b.txt").suffix)
```

## Sorting, searching and slicing patterns

```python
people = [("asha", 30), ("ben", 25), ("cy", 30)]
print(sorted(people, key=lambda p: (-p[1], p[0])))      # oldest first, ties by name
print(max(people, key=lambda p: p[1]), min(len(p[0]) for p in people))
data = [1, 2, 3, 4, 5]
print(data[::-1], data[::2], data[1:-1], any(n > 4 for n in data), all(n > 0 for n in data))
```

## Terminal commands you will type daily

```bash
python3 --version                       # check your Python
python3 -m venv .venv                   # make a private environment
source .venv/bin/activate               # Windows: .venv\Scripts\activate
pip install requests pytest             # install packages into it
pip freeze > requirements.txt           # record exact versions
python3 script.py                       # run a file
python3 -m pytest -q                    # run tests
python3 -m http.server 8000             # serve the current folder
```

## Common errors, translated

| Error | Usually means |
|---|---|
| `NameError: name 'x' is not defined` | A typo, or you use the name before creating it |
| `TypeError: unsupported operand type(s)` | Mixing types, such as `"5" + 3` |
| `IndexError: list index out of range` | An index larger than `len(list) - 1` |
| `KeyError: 'name'` | A missing dictionary key (use `.get()` when it may be missing) |
| `ValueError: invalid literal for int()` | `int("abc")`: the text is not a number |
| `IndentationError` | Mixed tabs and spaces, or a block that is not indented |
| `ModuleNotFoundError` | The package is not installed in this environment (`pip install ...`) |
