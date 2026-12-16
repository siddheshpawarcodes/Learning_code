# Python study plan

A week-by-week order through the seven learning tracks (0 to 6), built around **1-2 hours a day**. It is meant to be followed, so it is honest about time: the full plan is about **31 weeks (7 months)**, and there are shorter routes below if you only need part of it. The Solutions tracks (7 and up) are not scheduled here: open one beside the matching JavaScript topic when you want to compare your answer with a Python approach.

The hours are estimates. A lesson is a 120-360 line file with exercises at the bottom, and reading it is the easy part: the learning happens when you change a value, break an `assert` on purpose, and write the exercises yourself. If a week takes you two weeks, that is normal. Repeat the week, do not skip it.

## Pick your route

| You are... | Do these weeks | About |
|---|---|---|
| New to coding, want the whole thing | 1 to 31, in order | 31 weeks |
| Aiming for a **backend job** | Weeks 1-12, then 17-24, then 13-16 | 20 weeks, then DSA |
| Preparing for **coding interviews** | Weeks 1-8, then 13-16, then 28-30 | 15 weeks |
| Already code in another language | Skim weeks 1-4 in one week (read the [cheat sheet](../cheatsheets/python-reference.md), run each lesson once), then follow your goal above from week 5 | 3 weeks less |

If you are unsure, take the full plan. Each phase ends with a checkpoint that tells you whether you are ready to move on.

## The weekly rhythm

This is the same rhythm as the [JavaScript study plan](../STUDY-PLAN.md), so you can run both courses side by side.

| Day | What | Time |
|---|---|---|
| Monday | Read the week's first lesson (or first half) with the file open. Predict what each `assert` checks. | 1-2 hours |
| Tuesday | Run it, then change values and break `assert`s on purpose. Watch what fails and why. | 1-2 hours |
| Wednesday | Do the exercises at the bottom of the lesson, in your own file. | 1-2 hours |
| Thursday | Finish the exercises, or read the second lesson of the week. | 1-2 hours |
| Friday | **Build:** a small program or a project step that uses the week's ideas. | 1-2 hours |
| Saturday | **Revision:** re-do one exercise from an earlier week without looking, then compare. Re-read the parts of this week's lesson that confused you. | 1 hour |
| Sunday | **Rest.** No coding. Understanding settles while you rest. | none |

Inside a session: 5 minutes to re-read yesterday's notes, 60-70 minutes of new work, 10 minutes to write three lines (what I learned, what confused me, what I do first tomorrow). Stop when you are tired.

**When you are stuck:** 15 minutes on your own, then read the hint, then 15 more minutes, then ask someone or open the solution. Understand it, close it, and write your own from memory. That last step is what makes it learning.

## Phase 1: Foundations (weeks 1-4)

Goal: you can run Python on your own computer, read an error message without panic, and write a short program with decisions and loops.

| Week | Work | Done when |
|---|---|---|
| 1 | [Your first programs](00-getting-started/01_your_first_programs.py). Install Python and run the file on your computer. Read the first half of [Git and team workflow](04-industry-skills/04_git_and_team_workflow.md) and make your first repository. | You ran a `.py` file in a terminal, changed a value and saw the output change, and made three Git commits. |
| 2 | [Reading errors and debugging](00-getting-started/02_reading_errors_and_debugging.py). Skim the [Python reference](../cheatsheets/python-reference.md). | You can look at a traceback and name the file, the line and the kind of error before reading the message. |
| 3 | [Basics, types and flow](01-python-fundamentals/01_basics_types_and_flow.py) | You can write a function with an `if` and a loop that returns a value, without copying. |
| 4 | [Collections and comprehensions](01-python-fundamentals/02_collections_and_comprehensions.py) | You can choose between a list, a dict and a set for a task, and say why. |

**Checkpoint 1:** write, from a blank file, a function that counts how often each word appears in a sentence. If you can, move on. If you cannot, redo week 4.

## Phase 2: Real programs and professional habits (weeks 5-12)

Goal: stop reading code and start writing it, then add the habits (tests, types, logging, Git) that make code trustworthy.

| Week | Work | Done when |
|---|---|---|
| 5 | [Classes, errors and files](01-python-fundamentals/03_classes_errors_and_files.py) | You can write a small class, raise and catch an error on purpose, and read and write a file. |
| 6 | [Hangman engine](06-build-it-yourself/01_hangman.py) and [Expense tracker](06-build-it-yourself/02_expense_tracker.py). Each file lists its checks; make them all pass. | Both files print `OK`. You wrote the code before opening `solutions/`. |
| 7 | [Bank accounts](06-build-it-yourself/03_bank_accounts.py) and [Log analyzer](06-build-it-yourself/04_log_analyzer.py) | Both print `OK`. You can explain what `@property` and a custom exception are for. |
| 8 | [Functions, closures and decorators](05-python-in-depth/01_functions_closures_decorators.py) | You can write a decorator that times a function, and say what a closure remembers. |
| 9 | [Iterators, generators and itertools](05-python-in-depth/02_iterators_generators_itertools.py) | You can write a generator function and say why it uses less memory than a list. |
| 10 | [Testing with pytest](04-industry-skills/01_testing_with_pytest/README.md) (needs `pip install`). Write tests for your Bank accounts solution. | You have at least eight passing tests, including two that check an error is raised. |
| 11 | [Typing and dataclasses](04-industry-skills/02_typing_and_dataclasses.py) | You can add type hints to a file, turn a plain class into a dataclass, and explain what a hint does and does not do at run time. |
| 12 | [Logging, config and CLI](04-industry-skills/03_logging_config_and_cli.py), then finish the Git guide. **Portfolio piece 1:** turn your Expense tracker into a command-line program that reads a CSV path from `argparse`. | The program is in a Git repository with a README, a test file and at least five commits. |

**Extra practice, any time:** the last three [Build it yourself](06-build-it-yourself/README.md) projects (Todo manager, Text adventure engine, URL shortener) are not scheduled above. Do one whenever a week feels light, or a month after Phase 2 as a revision test: write it from a blank file first and only then compare with the starter's checks.

**Checkpoint 2:** open your Expense tracker repository on a different computer (or a fresh folder), follow only your own README, and run it. If something is missing from the README, that is the lesson. Fix it.

## Phase 3: Data structures and algorithms (weeks 13-16)

Goal: judge whether code is fast enough, and use the standard structures (stack, queue, tree, heap, graph) and techniques (recursion, dynamic programming) on common problems. These lessons are Python versions of the JavaScript course's ideas: when a topic feels too fast, read the matching JavaScript phase for the slow explanation and the 50 problems per topic.

| Week | Work | Done when |
|---|---|---|
| 13 | [Complexity, lists and hashing](02-dsa-in-python/01_complexity_lists_hashing.py) | You can say the cost of `in` on a list and on a set, and why they differ. |
| 14 | [Stacks, queues and linked lists](02-dsa-in-python/02_stacks_queues_linked_lists.py) | You can use a stack to check balanced brackets, without looking. |
| 15 | [Trees, heaps and graphs](02-dsa-in-python/03_trees_heaps_graphs.py) | You can traverse a tree two ways and a graph with BFS, and say when you would pick each. |
| 16 | [Sorting, search, recursion and DP](02-dsa-in-python/04_sorting_search_recursion_dp.py) | You can write binary search with no off-by-one bug, and solve a small DP by memoising a recursive version. |

**Checkpoint 3:** solve five problems from the [JavaScript course's problem sets](../README.md) in Python, in a notebook, without hints. Write the complexity of each next to it.

## Phase 4: Python for backend (weeks 17-24)

Goal: build and secure a real HTTP API with a database, the kind of thing a junior backend engineer works on. From here on, **Python must be installed on your computer** and you should use a virtual environment (see the [Python README](README.md)), because the HTTP server, the FastAPI projects, security and async lessons cannot run in the browser editor (SQL and SQLAlchemy can).

| Week | Work | Done when |
|---|---|---|
| 17 | [HTTP and REST](03-python-for-backend/01_http_and_rest_stdlib.py) | You can explain a request and a response (method, path, status, headers, body) and what makes an endpoint RESTful. |
| 18 | [SQL with sqlite3](03-python-for-backend/02_sql_with_sqlite3.py) | You can create a table, insert, select with a `WHERE`, and join two tables. |
| 19 | [FastAPI Todo API](03-python-for-backend/03_fastapi_todo_api/README.md) (project). Run it and follow the curl steps. | You created, listed, changed and deleted a todo with `curl`, and saw a 401 without the key. |
| 20 | [Passwords, tokens and API security](03-python-for-backend/04_passwords_tokens_and_api_security.py) | You can say why passwords are hashed with a salt, and what a signed token proves. |
| 21 | [Async and concurrency](03-python-for-backend/05_async_and_concurrency.py) | You can say when `async` helps (waiting on the network) and when it does not (heavy computing). |
| 22 | [SQLAlchemy ORM](03-python-for-backend/06_sqlalchemy_orm.py) | You can map a table to a class and run a query without writing SQL by hand. |
| 23 | [Capstone: Reading List API](03-python-for-backend/07_capstone_reading_list_api/README.md), first half: read the code and run its tests. | All its tests pass on your machine, and you can describe each file's job. |
| 24 | Capstone, second half. **Portfolio piece 2:** add one feature of your own (for example, tags on books) with its tests. | Your feature is in a Git branch with passing tests and a clear commit message. |

**Checkpoint 4:** without opening the capstone, sketch the routes of a small API (a library, a blog) on paper: the paths, the methods, what each returns, and which need a login. Then compare with the Todo API's design.

## Phase 5: Depth and interview polish (weeks 25-30)

Goal: understand Python deeply enough to read other people's code, and meet the harder data-structure questions.

| Week | Work | Done when |
|---|---|---|
| 25 | [Objects, dunder methods and context managers](05-python-in-depth/03_objects_dunder_methods_context_managers.py) | You can write a class that works with `with`, `len()` and `==`. |
| 26 | [Performance, profiling and memory](05-python-in-depth/04_performance_profiling_and_memory.py) | You profiled one slow function of your own, found the hot spot and made it faster. |
| 27 | [Modules, packages and project layout](05-python-in-depth/05_modules_packages_and_project_layout.py) | You turned one of your projects into a package with a sensible folder layout. |
| 28 | [Tries, union-find, trees and bits](02-dsa-in-python/05_tries_union_find_prefix_trees_bits.py) | You can say what problem each of the five structures solves. |
| 29 | [Weighted graphs and graph algorithms](02-dsa-in-python/06_weighted_graphs_and_graph_algorithms.py) | You can run Dijkstra by hand on a small graph and write it. |
| 30 | [Dynamic programming and array patterns](02-dsa-in-python/07_dynamic_programming_and_array_patterns.py) | You can solve a knapsack-style problem from a blank file. |

## Week 31: the finish line

No new lesson. Re-run everything you built, tidy the READMEs of your repositories, and pick the three pieces you are proudest of for your profile. Write one paragraph for each: what it does, what you learned, what you would change. Then choose what is next (see below).

## What to show at the end

Three or four repositories beat a hundred finished lessons.

1. **Expense tracker CLI** (week 12): a small tool with tests.
2. **Your tests for Bank accounts** (week 10): shows you can test.
3. **Reading List API with your own feature** (week 24): shows you can build a backend.
4. **A DSA notebook** (from week 13): problems you solved, each with its complexity written next to it.

Each should have a README that says what it is, how to install it, and how to run it, and a Git history of small, clearly named commits.

## If you fall behind

- **Missed a few days:** do not try to catch up. Restart the week's Monday.
- **A week is too hard:** go back one week and repeat its Build step, then try again. Most "I do not understand this" is really "I did not write enough code last week".
- **A week is too easy:** do the Saturday revision on Friday and start the next week early.
- **Stuck on a lesson for two weeks:** read the matching topic in the JavaScript course (for DSA) or the [Python reference](../cheatsheets/python-reference.md), or ask someone. Moving on is allowed once you can explain the main idea and run the lesson file.

## What next

The tracks give you a base, not a finished career. Good next steps: pick one of your repositories and extend it for a month (authentication, a front end, deployment), contribute a small fix to an open-source project, or work through a topic here more deeply (the [JavaScript course](../README.md) has 79 practice topics with 50 problems each, and its data-structure phases apply to Python too).

The [Python tracks README](README.md) lists every lesson and how the tracks fit together.
