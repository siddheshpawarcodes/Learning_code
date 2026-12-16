# Python solutions: hand-off for the next session

Written 2026-12-16 when a session was stopped on purpose. Read this first if you are continuing the work (a person or an AI assistant).

## The goal

Every JavaScript practice problem (79 topics x 50 = 3,950) gets a **Python approach and solution**, so a learner can solve any problem in **JavaScript or Python**, then compare. The user's own words: "rather than separate problems we can just have the python approach and solution for the js problems after all concepts are the same" and "the user should have a free hand to solve the problem either in js or python". The site shows a Python stub under every JavaScript starter and a "solve in either language" banner; that part is done.

## Where things stand

| Track | Folder | JavaScript phase | Topics | Status |
|---|---|---|---|---|
| py7 | `python/07-solutions-data-structures` | 5 data structures | 11 of 11 | done (550 problems) |
| py8 | `python/08-solutions-searching-and-sorting` | 6 searching and sorting | 8 of 8 | done (400 problems) |
| py9 | `python/09-solutions-problem-solving-patterns` | 7 problem-solving patterns | 0 of 16 | **next** (topic 1 drafted, see below) |
| later | new tracks | 4 complexity (4 topics), 8 applied DSA (5), 2 logic building (9), 3 JavaScript for DSA (12) | 0 | not started |
| lowest priority | | 1 JavaScript fundamentals (14), parts of 3 | 0 | JavaScript-specific, may not translate |

Done so far: 19 topics = 950 problems. Remaining: 60 topics (46 of them outside Phase 1). Phase 7 topic order: hash map and set techniques, two pointers, sliding window, prefix sums, fast and slow pointers, binary search on answer space, recursion and backtracking, divide and conquer, greedy algorithms, breadth-first search, depth-first search, DP memoization, DP tabulation, intervals and merging, matrix traversal, monotonic stacks and queues.

**Phase 7 topic 1 draft:** `scripts/solutions/drafts/07-01-hash-map-and-set-techniques.part1.py.txt` has problems 1-25 written and passing, plus design decisions for problems 26-50 as comments at the end. Copy it into the new track folder as `01_hash_map_and_set_techniques.py`, write 26-50 over the PART TWO marker, and add `print("OK")` last.

## Git state (important)

- Branch `main`. **Pushed on 2026-12-16:** `origin/main` is at `13a8166` (all the work up to and including the first version of this hand-off). Anything committed after that is local until the owner pushes: check `git status -sb`. The remote is `https://github.com/siddheshpawarcodes/CommitAndCry`; the live site is `https://siddheshpawarcodes.github.io/CommitAndCry/`.
- **The owner pushes, not the assistant.** The owner enters their own GitHub user and token in their own Terminal (`git push` in the project folder). An assistant must not read, use, print or store the token and must not push. It only commits locally.
- Commit with the local git identity (the GitHub noreply address, never a work address). End the message with a `Co-Authored-By:` line for the assistant. One commit per topic: `Add Python solutions for the <Topic> problems`.
- After the owner says "Pushed": check `git ls-remote origin HEAD`, the Actions runs for that commit (`python-check` on Python 3.9 and 3.12, and `deploy`), and the live pages. (The earlier deploy of `e5b06e4` that failed once with a transient "No artifacts named github-pages" error was re-run and passed.)

## Verified, and not verified yet

Verified after the 2026-12-16 push (commit `13a8166`, public Actions API and the live site): `Python lessons` passed on Python 3.9 and 3.12; the deploy (validate and deploy jobs) passed; the live site serves `curriculum.json` with 9 tracks and 61 items, the new solution files, cache-bust string `20261222`, and no `javascript/README.md` guide entry; the **Run button works on the live site** for `07_counting_sort.py` (about 100 ms) and `08_sorting_based_problem_solving.py` (about 60 ms), both printing `OK`. The other new solution files were not each run in the browser, but CI runs all of them natively on 3.9 and 3.12.

Not verified (do not claim these): the capstone Dockerfile (Docker was not available), and a real Alembic migration (still open).

Paused: the "Real-world JavaScript" tracks. Their guide `javascript/README.md` does not exist, so its sidebar entry was removed from `JS_GUIDES` in `site/js/curriculum.js` (re-add it when the file exists).

## Per-topic workflow

Commands run from the project root. Use a temp folder (`$T`) for the recorded calls, which can be tens of megabytes: never commit them.

1. Read the digest: `python3 scripts/solutions/extract.py <phase>/<topic>/problems.md 1-25 | cut -c1-780`. It **cuts descriptions and Output lines**, so for any ambiguous problem read the full text and the JavaScript reference under `### Solution NN` in the same `problems.md`.
2. Write part one (problems 1-25) with the marker line `# >>> PART TWO (problems 26-50) is appended below; the file ends with print("OK") only when it is complete.`, run it with `python3 -I`.
3. Read 26-50, write part two to a separate file ending in `print("OK")`, splice it over the marker (assert the marker occurs once), run again.
4. Register: `python3 scripts/solutions/reg.py <track dir> <file> "<Topic>: 50 problems" <phase dir>/<topic dir> <n> "<Topic name>"`.
5. Check: `node --test tests/solutions.test.js` (every problem number has a header; every top-level name from the problem's Python stubs exists), `python3 python/run_all.py`.
6. Parity check against the JavaScript references: `node scripts/solutions/diff_run.js <phase>/<topic> $T/calls.json`, then `python3 -I scripts/solutions/replay.py <py file> $T/calls.json -v | grep -v "^  [0-9]*: {'checked': [0-9]*}$"`. `skipped_missing` names are JavaScript-only helpers (fine); problems that take function arguments are skipped as unserializable. Aim for 0 mismatches.
7. `find python -name __pycache__ | xargs rm -rf`, commit, update docs counts (below).

Cost: roughly 40-60k tokens per topic (about 3-4% of a 5-hour usage window on the team plan used so far). Commit after every topic so a stop loses nothing.

## Solutions file format (one file per course topic)

`python/<track>/NN_<topic key with underscores>.py`: a module docstring; per problem a header `# ---- NN Title` at column 0 (the coverage test regex is `^# ---- ((?:\d\d)(?:, \d\d)*)\b`), an `# Approach:` comment, the solution, then `assert` lines copied from the problem's examples plus edge cases; the file ends with `print("OK")`. A new track needs a `curriculum.json` entry in the `"tracks"` list (`id`, `dir`, `title`, `why`, `items`; each item has `file`, `title`, `for` = `<phase dir>/<topic dir>`) and a track `README.md` (copy the py8 one: title, how to use, a table with one row per topic). Do both in the same commit as its first topic, then update the counts in `python/README.md` (track table), the "nine Python tracks" sentence and the "950 problems" and "55 of 61" figures in `README.md`, and keep `python/STUDY-PLAN.md` saying the Solutions tracks are not scheduled.

## Translation rules and traps (all found the hard way)

- Names: camelCase becomes snake_case (`site/js/pystub.js` `snake()`); a Python keyword gets a trailing underscore (`from` is `from_`). Helper functions that appear in a starter (for example `makeNextBelow`) also need a top-level Python `def`, or the coverage test fails.
- `undefined` and `null` become `None`; `throw` becomes `raise ValueError` (`IndexError` for index errors); arrays become lists, objects dicts, `Map` a dict, `Set` a set; data keys such as `"found"` or `"winner"` stay as written. `===` is `==`, `Math.floor(a / b)` is `a // b`.
- A returned `Map` or class with a property and a method of the same name collides in Python: give attributes different names from methods (`counting_runs` not `counting`). A JavaScript property such as `sortsDone` becomes the attribute `sorts_done`.
- Python `round()` rounds half to even: use `math.floor(x * 100 + 0.5) / 100` for JavaScript-style rounding.
- Python 3.9 only: no `match`, no `X | Y` types, avoid the walrus. The site's Pyodide 0.27.7 has a small stack: no deep recursion on large inputs (use an iterative version, or `sys.setrecursionlimit(3000)` as in the Quicksort file when depth is bounded).
- Comparators: `functools.cmp_to_key`; a stable `sorted(..., reverse=True)` keeps ties in input order. JavaScript `localeCompare` is approximated by the key `(text.lower(), text.swapcase())`. A JavaScript comparator returning a boolean (`a > b`) needs a `sign()` written with comparisons (`(v > 0) - (v < 0)`).
- Closures made in a loop need `lambda x, p=position: ...` (default-argument binding).
- **Read the whole Output line.** Example: Quicksort #14 `partitionTrace` partitions its input in place; the cut-off digest hid it and only the parity replay caught it.
- **Never guess an assert value**: four wrong asserts this session were all my own wrong expectations (the solution was right). Compute from the JavaScript reference or by hand, then run.
- A tie rule in the statement ("the earlier one wins", "the smaller one") decides between `<` and `<=`: check it against the examples.

## Other open items

- Bump the cache-bust string (`?v=20261222` in `index.html` and `site/js/*.js`) if site JavaScript or CSS changes again.
- Optional: a Python version of the topic-level "lesson" pages (not requested); real Alembic migration; verify the capstone Dockerfile.
- Last full validation (2026-12-16, before this file was added): project validator 79 of 79 topics, 5,352 code blocks run with 0 failures; 59 of 59 Node tests; 53 of 53 Python checks. Re-run `node scripts/validate-project.js --run`, `node --test "tests/*.test.js"` and `python3 python/run_all.py` before the final hand-off of a batch.
