# Python tracks

Nine tracks that sit beside the JavaScript course. Same teaching style: plain-English explanation first, then code you can run, then exercises. Tracks 0 to 6 are the Python course itself; tracks 7 and up hold a **Python approach and solution for every practice problem** of a JavaScript topic, so you can solve any problem in JavaScript or in Python.

| Track | Folder | Lessons | Needs `pip install`? |
|---|---|---|---|
| 0. Getting started (never coded before) | [00-getting-started](00-getting-started/) | 2 | No |
| 1. Python fundamentals | [01-python-fundamentals](01-python-fundamentals/) | 3 | No |
| 2. DSA in Python | [02-dsa-in-python](02-dsa-in-python/) | 7 | No |
| 3. Python for backend | [03-python-for-backend](03-python-for-backend/) | 7 (including two FastAPI projects and a capstone API) | Lessons 3, 6 and 7 |
| 4. Industry skills (testing, typing, logging, CLI, Git) | [04-industry-skills](04-industry-skills/) | 4 | pytest for lesson 1 |
| 5. Python in depth (decorators, generators, the object model, profiling, packages) | [05-python-in-depth](05-python-in-depth/) | 5 | No |
| 6. Build it yourself (seven projects with checks, and solutions) | [06-build-it-yourself](06-build-it-yourself/) | 7 | No |
| 7. Solutions: data structures (Phase 5 of the JavaScript course, 550 problems) | [07-solutions-data-structures](07-solutions-data-structures/) | 11 | No |
| 8. Solutions: searching and sorting (Phase 6 of the JavaScript course, 400 problems) | [08-solutions-searching-and-sorting](08-solutions-searching-and-sorting/) | 8 | No |

## How every lesson works

Each lesson is **one runnable `.py` file** (or a small project). The top of the file is the explanation, the body is small functions that prove their own claims with `assert`, and the bottom lists exercises.

```bash
python3 python/01-python-fundamentals/01_basics_types_and_flow.py     # prints "OK" when every claim holds
```

Read a function, predict what each `assert` checks, then change a value and watch the assert fail. Then do the exercises in your own file and check them with `assert` too.

## Suggested order

Want a schedule? The [Python study plan](STUDY-PLAN.md) lays the tracks out week by week (1-2 hours a day), with a checkpoint for each phase and shorter routes for a backend job or interview preparation. The list below is the same order in short.

1. **Never coded before?** Start with **Track 0**. Already comfortable reading code? Skip to Track 1.
2. **Fundamentals** (all 3 lessons).
2b. **Python in depth** (lessons 1 and 2 make everything after them easier to read).
3. **Industry skills, lessons 1 and 2** (testing and typing). Start testing your own code early, so the habit is already there when the code gets bigger.
3b. **Build it yourself** as soon as fundamentals feel comfortable: writing code beats reading it.
4. **DSA in Python** and **Python for backend**, in either order. DSA lesson 1 only needs fundamentals 1 and 2.
5. **Industry skills, lessons 3 and 4** (logging/CLI and Git) any time. Git is worth learning on day one.
6. **Solutions tracks** (7 and up) whenever you reach the matching JavaScript topic: try the problem yourself in either language first, then open the Python file to compare approaches.

The DSA lessons are Python versions of ideas the JavaScript course teaches in depth. When a topic feels fast, read the matching JavaScript phase for the slow, from-zero explanation and the 50 practice problems: [complexity](../04-complexity-analysis/), [data structures](../05-data-structures/), [searching and sorting](../06-searching-and-sorting/), [problem-solving patterns](../07-problem-solving-patterns/).

## On the website

Pick **Python** with the language switch at the top of the sidebar (or on the home page) and the site shows the Python tracks instead of the JavaScript phases: the sidebar, the home page, your progress counts and the guides all follow your choice. Opening a Python link switches to Python by itself. Lessons marked as runnable open in an editor: change anything, press **Run** (or Ctrl+Enter / Cmd+Enter) and the output appears underneath, with errors shown as a real Python traceback and the failing line highlighted. Nothing is installed and nothing leaves your browser; the first run downloads the Python runtime (about 10 MB, then cached). Lessons that need threads, password hashing, installed libraries or a terminal are shown read-only, with the exact command to run them on your computer.

## On your computer

You need Python 3.9 or newer (`python3 --version`); Track 0 explains installing it. Everything runs on the standard library except the testing lesson (pytest), the SQLAlchemy lesson and the two FastAPI projects. Use a virtual environment so nothing touches your system Python:

```bash
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r python/03-python-for-backend/03_fastapi_todo_api/requirements.txt \
            -r python/03-python-for-backend/07_capstone_reading_list_api/requirements-dev.txt
python3 python/run_all.py            # runs every lesson and all three pytest projects
```

## Check everything at once

```bash
python3 python/run_all.py            # runs every lesson, plus the pytest projects if their libraries are installed
```

The same script runs in GitHub Actions on every push that touches `python/` (see `.github/workflows/python-check.yml`).

## What this is, and what it is not

This is a compact, verified starting point, not a copy of the 79-topic JavaScript course. Every lesson here is tested, but there are far fewer lessons and no 50-problem sets with worked solutions yet. Exercises are prompts; you write the solutions. Good next steps are listed at the end of each track's README.
