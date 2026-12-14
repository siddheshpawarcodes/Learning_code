# Track 5: Python in depth

The language features that separate "I can write Python" from "I can read any Python codebase". Each one is behind syntax you already use without knowing how it works: `@decorator`, `for x in y`, `with open()`, `import`, `print(obj)`.

All five lessons run in your browser on this site (standard library only), and each one checks its own claims with `assert` and prints `OK` last.

| # | Lesson | You learn |
|---|---|---|
| 1 | [01_functions_closures_decorators.py](01_functions_closures_decorators.py) | Functions as values, closures, `nonlocal`, decorators (plain, with arguments, stacked), `functools.wraps`, `lru_cache`, `partial`. Builds `@retry`, `@require_role` and `@memoize`. |
| 2 | [02_iterators_generators_itertools.py](02_iterators_generators_itertools.py) | What a `for` loop really does, the iterator protocol, `yield`, lazy pipelines, `yield from`, `send()`, `itertools`, and why generators handle huge data in tiny memory. |
| 3 | [03_objects_dunder_methods_context_managers.py](03_objects_dunder_methods_context_managers.py) | Dunder methods (`__add__`, `__eq__`, `__hash__`, `__len__`, `__getitem__`, `__call__`), properties, abstract classes, `__slots__`, context managers (a transaction, two ways), frozen dataclasses. |
| 4 | [04_performance_profiling_and_memory.py](04_performance_profiling_and_memory.py) | Measure first: counting work, `timeit`, `cProfile`, `tracemalloc`, choosing the right data structure, caching. Why a better algorithm beats a faster line. |
| 5 | [05_modules_packages_and_project_layout.py](05_modules_packages_and_project_layout.py) | Builds a real package in a temporary folder and imports it: `__init__.py`, relative imports, `__name__ == "__main__"`, `sys.modules`, circular imports, the `src/` layout and `pyproject.toml`. |

## How to use it

Read a lesson top to bottom, then read `test_all()` first as a list of promises. Change a value so an `assert` fails and read the message. Then do the **EXERCISES** at the bottom in your own file.

## Where it fits

After [Python fundamentals](../01-python-fundamentals/README.md). Lessons 1 and 2 make the [backend track](../03-python-for-backend/README.md) (FastAPI uses decorators and dependency injection everywhere) and the [DSA track](../02-dsa-in-python/README.md) much easier to read. Lesson 4 pairs with the Big-O lesson in DSA, and lesson 5 is the practical start of every real project.

**Next:** [industry skills](../04-industry-skills/README.md) or the [backend track](../03-python-for-backend/README.md).
