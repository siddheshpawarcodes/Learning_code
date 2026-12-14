# Python tracks

Three tracks that sit beside the JavaScript course. Same teaching style: plain-English explanation first, then code you can run, then exercises.

| Track | Folder | Lessons | Needs `pip install`? |
|---|---|---|---|
| 1. Python fundamentals | [01-python-fundamentals](01-python-fundamentals/) | 3 | No |
| 2. DSA in Python | [02-dsa-in-python](02-dsa-in-python/) | 4 | No |
| 3. Python for backend | [03-python-for-backend](03-python-for-backend/) | 3 (one is a full FastAPI project) | Only lesson 3 |

## How every lesson works

Each lesson is **one runnable `.py` file**. The top of the file is the explanation, the body is small functions that prove their own claims with `assert`, and the bottom lists exercises.

```bash
python3 python/01-python-fundamentals/01_basics_types_and_flow.py     # prints "OK" when every claim holds
```

Read a function, predict what each `assert` checks, then change a value and watch the assert fail. Then do the exercises in your own file and check them with `assert` too.

## Suggested order

1. **Fundamentals** (all 3 lessons), then
2. **DSA in Python** and **Python for backend** in either order. DSA lesson 1 only needs fundamentals 1 and 2.

The DSA lessons are Python versions of ideas the JavaScript course teaches in depth. When a topic feels fast, read the matching JavaScript phase for the slow, from-zero explanation and the 50 practice problems: [complexity](../04-complexity-analysis/), [data structures](../05-data-structures/), [searching and sorting](../06-searching-and-sorting/), [problem-solving patterns](../07-problem-solving-patterns/).

## Setup

You need Python 3.9 or newer (`python3 --version`). Lessons 1 to 2 of backend and everything in the other tracks use only the standard library. For the FastAPI project, use a virtual environment so nothing touches your system Python:

```bash
cd python/03-python-for-backend/03_fastapi_todo_api
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

## Check everything at once

```bash
python3 python/run_all.py            # runs every lesson, plus the API tests if FastAPI is installed
```

The same script runs in GitHub Actions on every push that touches `python/` (see `.github/workflows/python-check.yml`).

## What this is, and what it is not

This is a compact, verified starting point, not a copy of the 79-topic JavaScript course. Every lesson here is tested, but there are far fewer lessons and no 50-problem sets with worked solutions yet. Exercises are prompts; you write the solutions. Good next steps are listed at the end of each track's README.
