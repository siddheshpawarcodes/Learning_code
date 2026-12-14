# Track 1: Python fundamentals

| # | Lesson | You learn |
|---|---|---|
| 1 | [01_basics_types_and_flow.py](01_basics_types_and_flow.py) | Values, variables, numbers, strings, truthiness, `==` vs `is`, `if`/loops, functions (defaults, `*args`, `**kwargs`) |
| 2 | [02_collections_and_comprehensions.py](02_collections_and_comprehensions.py) | `list`, `tuple`, `dict`, `set`, comprehensions, `sorted(key=)`, `Counter`, `defaultdict`, copy vs deepcopy, generators |
| 3 | [03_classes_errors_and_files.py](03_classes_errors_and_files.py) | Classes, `@property`, `@dataclass`, inheritance, exceptions, `with`, files, JSON, type hints |

Run a lesson: `python3 01_basics_types_and_flow.py`. It prints `OK` when every claim in it is true.

## The Python mistakes this track is built to prevent

- Mutable default arguments (`def f(x, bucket=[])`) share one list between calls.
- `[[0] * 3] * 2` makes two references to the same row.
- `==` compares values; `is` compares identity. Use `is` only for `None`.
- `list.sort()` returns `None`; `sorted()` returns a new list.
- `{}` is an empty dict, not an empty set.
- `0.1 + 0.2 != 0.3`: compare floats with a tolerance.

## Done when you can

Write a small command-line program that reads a JSON file, groups and counts what is in it, handles a missing or broken file without crashing, and prints a summary, using only what these three lessons taught.

**Next:** [DSA in Python](../02-dsa-in-python/) or [Python for backend](../03-python-for-backend/).
