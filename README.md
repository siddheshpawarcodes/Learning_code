# CommitAndCry

A complete, self-contained course that takes you from **never having written a line of code** to confident JavaScript, strong logical thinking, and intermediate data structures and algorithms (DSA).

You do not need any prior experience. Every idea is explained in plain English first, with a real-life picture, before the technical word appears. Nothing is skipped because it "looks obvious".

<!-- BEGIN:status -->
> **Status: this course is partly written.** 79 of 79 practice topics are finished and validated (3950 of 3950 planned problems), plus Phase 0, the three cheatsheets and the study documents. The rest are planned and listed below as "planned". Details and how to continue: [docs/BUILD-STATUS.md](docs/BUILD-STATUS.md).
>
> | Phase | Topics written | Status |
> |---|---|---|
> | Phase 1: JavaScript Fundamentals | 14 of 14 | complete |
> | Phase 2: Logic Building and Computational Thinking | 9 of 9 | complete |
> | Phase 3: Strong JavaScript Foundations for DSA | 12 of 12 | complete |
> | Phase 4: Complexity Analysis | 4 of 4 | complete |
> | Phase 5: Core Data Structures | 11 of 11 | complete |
> | Phase 6: Searching and Sorting Algorithms | 8 of 8 | complete |
> | Phase 7: Essential Problem-Solving Patterns | 16 of 16 | complete |
> | Phase 8: Applied DSA and Interview Readiness | 5 of 5 | complete |
<!-- END:status -->

## What you will learn

1. **How to run and read code** (Phase 0): what programming is, how to set up Node.js and an editor, how to run a file and read an error message.
2. **JavaScript fundamentals** (Phase 1): values, variables, types, operators, strings, decisions, loops, functions, arrays, objects, input and output, errors.
3. **Logic building** (Phase 2): how to read a problem, plan on paper, trace by hand, count, pattern-print, work with digits and primes, think recursively, and design test cases.
4. **JavaScript for DSA** (Phase 3): arrays and strings in depth, sorting with `sort()`, objects, `Map` and `Set`, frequency counting, 2D arrays, references, helper functions, recursion and the call stack, and the traps that break coding challenges.
5. **Complexity analysis** (Phase 4): how to measure and compare the work an algorithm does (Big O), and why a faster idea beats a faster computer.
6. **Core data structures** (Phase 5): dynamic arrays, strings, linked lists, stacks, queues, hash tables, trees, binary search trees, heaps and graphs, each built by hand.
7. **Searching and sorting** (Phase 6): linear and binary search, bubble, selection, insertion, merge and quick sort, counting sort, and using sorting to solve problems.
8. **Problem-solving patterns** (Phase 7): hashing, two pointers, sliding window, prefix sums, fast/slow pointers, binary search on answers, backtracking, divide and conquer, greedy, BFS, DFS, dynamic programming, intervals, matrices and monotonic stacks.
9. **Applied DSA** (Phase 8): debugging unfamiliar code, mixed interview-style problems, clean code, and explaining your solution out loud.

## How the course is organised

Every practice topic has its own folder with exactly three files:

| File | What it is |
|---|---|
| `lesson.md` | The lesson: why it matters, explanation from zero, syntax, examples with line-by-line explanations and verified output, dry runs, common mistakes, guided exercises, a mastery checklist and a revision section. |
| `examples.js` | Runnable code for the lesson's ideas. Run it with `node examples.js` and watch it work. |
| `problems.md` | Worked examples, **exactly 50 practice problems** (each with a description, examples, three progressive hints and starter code), and **all 50 solutions at the end** with explanations, dry runs, tests and complexity analysis. |

The 50 problems in every topic climb gently: problems 1-20 are beginner (direct use of the idea, then variations), 21-30 are basic (combining ideas, edge cases), 31-40 are intermediate, and 41-50 are medium. Try them in order, use the hints before the solutions, and treat the solutions as a way to check and learn, not a place to start.

## Start here

1. Read [START-HERE.md](START-HERE.md): how to study, how to attempt a problem, and what to do when you are stuck.
2. Work through [Phase 0: Getting Started](00-getting-started/README.md) to install Node.js and run your first program.
3. Open [Topic 1: Values, Literals, Expressions and Variables](01-javascript-fundamentals/01-values-and-variables/lesson.md) and begin.

Planning documents:

- [LEARNING-ROADMAP.md](LEARNING-ROADMAP.md): the full path, why the phases are in this order, and what depends on what.
- [STUDY-PLAN.md](STUDY-PLAN.md): a realistic schedule for 1-2 hours a day, with practice, revision and rest.
- [PROGRESS-TRACKER.md](PROGRESS-TRACKER.md): tick off lessons, problem groups and checkpoints.
- [assessments/](assessments/phase-assessments.md): a checkpoint at the end of every phase, plus [mixed practice](assessments/mixed-practice.md).
- [cheatsheets/](cheatsheets/javascript-reference.md): a [JavaScript reference](cheatsheets/javascript-reference.md), a [Python reference](cheatsheets/python-reference.md), a [complexity reference](cheatsheets/complexity-reference.md) and a [DSA patterns guide](cheatsheets/dsa-patterns.md).

## Python tracks

Beside the JavaScript course there are nine Python tracks in [python/](python/README.md): **Getting started** (for people who have never coded), **Python fundamentals**, **DSA in Python**, **Python for backend** (HTTP and REST, SQL, FastAPI, password hashing and JWT security, async, SQLAlchemy and a tested capstone API) and **Industry skills** (testing with pytest, type hints, logging, command-line tools, Git and team workflow) **Python in depth** (decorators, generators, the object model, profiling, packages) **Build it yourself** (seven projects: you write the code, tests tell you when it is right) and **Solutions** (tracks 7 and 8: a Python approach and solution for every practice problem of the data structures, searching and sorting phases, 950 problems, so each can be solved in JavaScript or in Python). Each lesson is one runnable file that checks its own claims. On the website, 55 of the 61 Python files can be edited and run right in the browser (real CPython, loaded on first use through Pyodide); a lesson that needs a terminal, threads or installed libraries says so and shows how to run it. Check everything on your own machine with `python3 python/run_all.py`. A [Python study plan](python/STUDY-PLAN.md) schedules them week by week. On the website, a **JavaScript / Python** switch at the top of the sidebar changes which course you see; the sidebar can be folded to icons with its arrow button, the menu button at the top left, or the `[` key.

## The curriculum

<!-- BEGIN:inventory -->
**Planned: 79 practice topics, 3950 practice problems (50 per topic), each with a full solution. Written so far: 79 topics, 3950 problems.** See [docs/BUILD-STATUS.md](docs/BUILD-STATUS.md).

### Phase 0: Getting Started (orientation, no problem set)

- [What is programming](00-getting-started/01-what-is-programming.md)
- [Setup and first program](00-getting-started/02-setup-and-first-program.md)
- [Debugging and problem solving habits](00-getting-started/03-debugging-and-problem-solving-habits.md)

### Phase 1: JavaScript Fundamentals (14 topics, 700 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Values, Literals, Expressions and Variables | 0 | [lesson](01-javascript-fundamentals/01-values-and-variables/lesson.md) | [50 problems](01-javascript-fundamentals/01-values-and-variables/problems.md) |
| 02 | Primitive Data Types | 0 | [lesson](01-javascript-fundamentals/02-primitive-data-types/lesson.md) | [50 problems](01-javascript-fundamentals/02-primitive-data-types/problems.md) |
| 03 | Type Conversion and Coercion | 0 | [lesson](01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md) | [50 problems](01-javascript-fundamentals/03-type-conversion-and-coercion/problems.md) |
| 04 | Operators | 0 | [lesson](01-javascript-fundamentals/04-operators/lesson.md) | [50 problems](01-javascript-fundamentals/04-operators/problems.md) |
| 05 | Strings and Template Literals | 0 | [lesson](01-javascript-fundamentals/05-strings-and-template-literals/lesson.md) | [50 problems](01-javascript-fundamentals/05-strings-and-template-literals/problems.md) |
| 06 | Conditional Statements | 1 | [lesson](01-javascript-fundamentals/06-conditionals/lesson.md) | [50 problems](01-javascript-fundamentals/06-conditionals/problems.md) |
| 07 | Loops: for, while, do...while, break and continue | 1 | [lesson](01-javascript-fundamentals/07-loops/lesson.md) | [50 problems](01-javascript-fundamentals/07-loops/problems.md) |
| 08 | Nested Loops | 1 | [lesson](01-javascript-fundamentals/08-nested-loops/lesson.md) | [50 problems](01-javascript-fundamentals/08-nested-loops/problems.md) |
| 09 | Functions: Parameters, Arguments and Return Values | 1 | [lesson](01-javascript-fundamentals/09-functions/lesson.md) | [50 problems](01-javascript-fundamentals/09-functions/problems.md) |
| 10 | Scope and Arrow Functions | 1 | [lesson](01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md) | [50 problems](01-javascript-fundamentals/10-scope-and-arrow-functions/problems.md) |
| 11 | Arrays and Array Operations | 1 | [lesson](01-javascript-fundamentals/11-arrays-basics/lesson.md) | [50 problems](01-javascript-fundamentals/11-arrays-basics/problems.md) |
| 12 | Objects and Object Properties | 1 | [lesson](01-javascript-fundamentals/12-objects-basics/lesson.md) | [50 problems](01-javascript-fundamentals/12-objects-basics/problems.md) |
| 13 | Input and Output | 1 | [lesson](01-javascript-fundamentals/13-input-and-output/lesson.md) | [50 problems](01-javascript-fundamentals/13-input-and-output/problems.md) |
| 14 | Error Handling and Debugging | 1 | [lesson](01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) | [50 problems](01-javascript-fundamentals/14-error-handling-and-debugging/problems.md) |

### Phase 2: Logic Building and Computational Thinking (9 topics, 450 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Problem Statements, Pseudocode and Dry Runs | 1 | [lesson](02-logic-building/01-pseudocode-and-dry-runs/lesson.md) | [50 problems](02-logic-building/01-pseudocode-and-dry-runs/problems.md) |
| 02 | Counters, Accumulators, Flags and State Variables | 1 | [lesson](02-logic-building/02-counters-accumulators-flags/lesson.md) | [50 problems](02-logic-building/02-counters-accumulators-flags/problems.md) |
| 03 | Number and Digit Manipulation | 1 | [lesson](02-logic-building/03-digit-manipulation/lesson.md) | [50 problems](02-logic-building/03-digit-manipulation/problems.md) |
| 04 | Counting and Basic Frequency Problems | 1 | [lesson](02-logic-building/04-counting-problems/lesson.md) | [50 problems](02-logic-building/04-counting-problems/problems.md) |
| 05 | Pattern Printing | 2 | [lesson](02-logic-building/05-pattern-printing/lesson.md) | [50 problems](02-logic-building/05-pattern-printing/problems.md) |
| 06 | Arithmetic Patterns and Basic Mathematical Problem-Solving | 2 | [lesson](02-logic-building/06-arithmetic-patterns-and-math/lesson.md) | [50 problems](02-logic-building/06-arithmetic-patterns-and-math/problems.md) |
| 07 | Divisibility, Factors, Primes, GCD and LCM | 2 | [lesson](02-logic-building/07-primes-factors-gcd-lcm/lesson.md) | [50 problems](02-logic-building/07-primes-factors-gcd-lcm/problems.md) |
| 08 | Basic Recursion Intuition | 2 | [lesson](02-logic-building/08-recursion-intuition/lesson.md) | [50 problems](02-logic-building/08-recursion-intuition/problems.md) |
| 09 | Test Cases, Edge Cases and Boundary Conditions | 2 | [lesson](02-logic-building/09-test-cases-and-edge-cases/lesson.md) | [50 problems](02-logic-building/09-test-cases-and-edge-cases/problems.md) |

### Phase 3: Strong JavaScript Foundations for DSA (12 topics, 600 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Array Traversal and Mutation | 2 | [lesson](03-javascript-for-dsa/01-array-traversal-and-mutation/lesson.md) | [50 problems](03-javascript-for-dsa/01-array-traversal-and-mutation/problems.md) |
| 02 | Searching and Filtering Arrays | 2 | [lesson](03-javascript-for-dsa/02-searching-and-filtering/lesson.md) | [50 problems](03-javascript-for-dsa/02-searching-and-filtering/problems.md) |
| 03 | Sorting Basics with sort() and Comparators | 2 | [lesson](03-javascript-for-dsa/03-sorting-basics/lesson.md) | [50 problems](03-javascript-for-dsa/03-sorting-basics/problems.md) |
| 04 | Strings and Character Processing | 2 | [lesson](03-javascript-for-dsa/04-strings-and-character-processing/lesson.md) | [50 problems](03-javascript-for-dsa/04-strings-and-character-processing/problems.md) |
| 05 | Objects as Lookup Tables | 2 | [lesson](03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md) | [50 problems](03-javascript-for-dsa/05-objects-as-lookup-tables/problems.md) |
| 06 | Map and Set | 2 | [lesson](03-javascript-for-dsa/06-map-and-set/lesson.md) | [50 problems](03-javascript-for-dsa/06-map-and-set/problems.md) |
| 07 | Frequency Counters | 2 | [lesson](03-javascript-for-dsa/07-frequency-counters/lesson.md) | [50 problems](03-javascript-for-dsa/07-frequency-counters/problems.md) |
| 08 | Matrices and Two-Dimensional Arrays | 2 | [lesson](03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md) | [50 problems](03-javascript-for-dsa/08-matrices-and-2d-arrays/problems.md) |
| 09 | References, Copying and Mutability | 2 | [lesson](03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md) | [50 problems](03-javascript-for-dsa/09-references-copying-and-mutability/problems.md) |
| 10 | Reusable Helpers and Function Composition | 2 | [lesson](03-javascript-for-dsa/10-helpers-and-function-composition/lesson.md) | [50 problems](03-javascript-for-dsa/10-helpers-and-function-composition/problems.md) |
| 11 | Recursion, the Call Stack and Base Cases | 3 | [lesson](03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md) | [50 problems](03-javascript-for-dsa/11-recursion-and-the-call-stack/problems.md) |
| 12 | JavaScript Pitfalls That Affect Coding Challenges | 3 | [lesson](03-javascript-for-dsa/12-javascript-pitfalls/lesson.md) | [50 problems](03-javascript-for-dsa/12-javascript-pitfalls/problems.md) |

### Phase 4: Complexity Analysis (4 topics, 200 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | What an Algorithm Is and How to Measure Efficiency | 2 | [lesson](04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md) | [50 problems](04-complexity-analysis/01-measuring-algorithm-efficiency/problems.md) |
| 02 | Big O Notation: Time and Space | 2 | [lesson](04-complexity-analysis/02-big-o-notation/lesson.md) | [50 problems](04-complexity-analysis/02-big-o-notation/problems.md) |
| 03 | Analyzing Loops and Recursion | 3 | [lesson](04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) | [50 problems](04-complexity-analysis/03-analyzing-loops-and-recursion/problems.md) |
| 04 | Brute Force vs Optimized Solutions | 3 | [lesson](04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) | [50 problems](04-complexity-analysis/04-brute-force-vs-optimized/problems.md) |

### Phase 5: Core Data Structures (11 topics, 550 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Arrays and Dynamic Arrays | 3 | [lesson](05-data-structures/01-arrays-and-dynamic-arrays/lesson.md) | [50 problems](05-data-structures/01-arrays-and-dynamic-arrays/problems.md) |
| 02 | Strings as Data Structures | 3 | [lesson](05-data-structures/02-strings-as-data-structures/lesson.md) | [50 problems](05-data-structures/02-strings-as-data-structures/problems.md) |
| 03 | Linked Lists | 3 | [lesson](05-data-structures/03-linked-lists/lesson.md) | [50 problems](05-data-structures/03-linked-lists/problems.md) |
| 04 | Stacks | 3 | [lesson](05-data-structures/04-stacks/lesson.md) | [50 problems](05-data-structures/04-stacks/problems.md) |
| 05 | Queues and Deques | 3 | [lesson](05-data-structures/05-queues-and-deques/lesson.md) | [50 problems](05-data-structures/05-queues-and-deques/problems.md) |
| 06 | Hashing, Hash Tables and Sets | 3 | [lesson](05-data-structures/06-hash-tables-and-sets/lesson.md) | [50 problems](05-data-structures/06-hash-tables-and-sets/problems.md) |
| 07 | Trees and Binary Trees | 3 | [lesson](05-data-structures/07-trees-and-binary-trees/lesson.md) | [50 problems](05-data-structures/07-trees-and-binary-trees/problems.md) |
| 08 | Binary Search Trees | 3 | [lesson](05-data-structures/08-binary-search-trees/lesson.md) | [50 problems](05-data-structures/08-binary-search-trees/problems.md) |
| 09 | Heaps and Priority Queues | 3 | [lesson](05-data-structures/09-heaps-and-priority-queues/lesson.md) | [50 problems](05-data-structures/09-heaps-and-priority-queues/problems.md) |
| 10 | Graph Fundamentals | 3 | [lesson](05-data-structures/10-graph-fundamentals/lesson.md) | [50 problems](05-data-structures/10-graph-fundamentals/problems.md) |
| 11 | Choosing the Right Data Structure | 3 | [lesson](05-data-structures/11-choosing-data-structures/lesson.md) | [50 problems](05-data-structures/11-choosing-data-structures/problems.md) |

### Phase 6: Searching and Sorting Algorithms (8 topics, 400 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Linear Search | 2 | [lesson](06-searching-and-sorting/01-linear-search/lesson.md) | [50 problems](06-searching-and-sorting/01-linear-search/problems.md) |
| 02 | Binary Search | 3 | [lesson](06-searching-and-sorting/02-binary-search/lesson.md) | [50 problems](06-searching-and-sorting/02-binary-search/problems.md) |
| 03 | Binary Search Variations and Boundary Handling | 3 | [lesson](06-searching-and-sorting/03-binary-search-variations/lesson.md) | [50 problems](06-searching-and-sorting/03-binary-search-variations/problems.md) |
| 04 | Bubble, Selection and Insertion Sort | 3 | [lesson](06-searching-and-sorting/04-elementary-sorts/lesson.md) | [50 problems](06-searching-and-sorting/04-elementary-sorts/problems.md) |
| 05 | Merge Sort | 3 | [lesson](06-searching-and-sorting/05-merge-sort/lesson.md) | [50 problems](06-searching-and-sorting/05-merge-sort/problems.md) |
| 06 | Quicksort and Partitioning | 3 | [lesson](06-searching-and-sorting/06-quicksort/lesson.md) | [50 problems](06-searching-and-sorting/06-quicksort/problems.md) |
| 07 | Counting Sort and Other Non-Comparison Sorts | 3 | [lesson](06-searching-and-sorting/07-counting-sort/lesson.md) | [50 problems](06-searching-and-sorting/07-counting-sort/problems.md) |
| 08 | Sorting as a Problem-Solving Tool | 3 | [lesson](06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) | [50 problems](06-searching-and-sorting/08-sorting-based-problem-solving/problems.md) |

### Phase 7: Essential Problem-Solving Patterns (16 topics, 800 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Hash Map and Hash Set Techniques | 3 | [lesson](07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md) | [50 problems](07-problem-solving-patterns/01-hash-map-and-set-techniques/problems.md) |
| 02 | Two Pointers | 3 | [lesson](07-problem-solving-patterns/02-two-pointers/lesson.md) | [50 problems](07-problem-solving-patterns/02-two-pointers/problems.md) |
| 03 | Sliding Window | 3 | [lesson](07-problem-solving-patterns/03-sliding-window/lesson.md) | [50 problems](07-problem-solving-patterns/03-sliding-window/problems.md) |
| 04 | Prefix Sums | 3 | [lesson](07-problem-solving-patterns/04-prefix-sums/lesson.md) | [50 problems](07-problem-solving-patterns/04-prefix-sums/problems.md) |
| 05 | Fast and Slow Pointers | 3 | [lesson](07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md) | [50 problems](07-problem-solving-patterns/05-fast-and-slow-pointers/problems.md) |
| 06 | Binary Search on the Answer Space | 3 | [lesson](07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md) | [50 problems](07-problem-solving-patterns/06-binary-search-on-answer-space/problems.md) |
| 07 | Recursion and Backtracking | 3 | [lesson](07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md) | [50 problems](07-problem-solving-patterns/07-recursion-and-backtracking/problems.md) |
| 08 | Divide and Conquer | 3 | [lesson](07-problem-solving-patterns/08-divide-and-conquer/lesson.md) | [50 problems](07-problem-solving-patterns/08-divide-and-conquer/problems.md) |
| 09 | Greedy Algorithms | 3 | [lesson](07-problem-solving-patterns/09-greedy-algorithms/lesson.md) | [50 problems](07-problem-solving-patterns/09-greedy-algorithms/problems.md) |
| 10 | Breadth-First Search (BFS) | 3 | [lesson](07-problem-solving-patterns/10-breadth-first-search/lesson.md) | [50 problems](07-problem-solving-patterns/10-breadth-first-search/problems.md) |
| 11 | Depth-First Search (DFS) | 3 | [lesson](07-problem-solving-patterns/11-depth-first-search/lesson.md) | [50 problems](07-problem-solving-patterns/11-depth-first-search/problems.md) |
| 12 | Dynamic Programming: Memoization (Top-Down) | 4 | [lesson](07-problem-solving-patterns/12-dp-memoization/lesson.md) | [50 problems](07-problem-solving-patterns/12-dp-memoization/problems.md) |
| 13 | Dynamic Programming: Tabulation (Bottom-Up) | 4 | [lesson](07-problem-solving-patterns/13-dp-tabulation/lesson.md) | [50 problems](07-problem-solving-patterns/13-dp-tabulation/problems.md) |
| 14 | Intervals and Merging | 3 | [lesson](07-problem-solving-patterns/14-intervals-and-merging/lesson.md) | [50 problems](07-problem-solving-patterns/14-intervals-and-merging/problems.md) |
| 15 | Matrix Traversal | 3 | [lesson](07-problem-solving-patterns/15-matrix-traversal/lesson.md) | [50 problems](07-problem-solving-patterns/15-matrix-traversal/problems.md) |
| 16 | Monotonic Stacks and Queues (Introduction) | 4 | [lesson](07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) | [50 problems](07-problem-solving-patterns/16-monotonic-stacks-and-queues/problems.md) |

### Phase 8: Applied DSA and Interview Readiness (5 topics, 250 problems)

| # | Topic | Level | Lesson | Problems |
|---|---|---|---|---|
| 01 | Debugging and Reading Unfamiliar Code | 3 | [lesson](08-applied-dsa/01-debugging-and-code-reading/lesson.md) | [50 problems](08-applied-dsa/01-debugging-and-code-reading/problems.md) |
| 02 | Mixed Array and String Interview Problems | 3 | [lesson](08-applied-dsa/02-array-and-string-interview-problems/lesson.md) | [50 problems](08-applied-dsa/02-array-and-string-interview-problems/problems.md) |
| 03 | Mixed Data Structure Interview Problems | 3 | [lesson](08-applied-dsa/03-data-structure-interview-problems/lesson.md) | [50 problems](08-applied-dsa/03-data-structure-interview-problems/problems.md) |
| 04 | Mixed Algorithm and Pattern Interview Problems | 4 | [lesson](08-applied-dsa/04-algorithm-and-pattern-interview-problems/lesson.md) | [50 problems](08-applied-dsa/04-algorithm-and-pattern-interview-problems/problems.md) |
| 05 | Clean Code, Refactoring and Explaining Solutions | 3 | [lesson](08-applied-dsa/05-refactoring-and-clean-code/lesson.md) | [50 problems](08-applied-dsa/05-refactoring-and-clean-code/problems.md) |
<!-- END:inventory -->

## Requirements

- A computer running macOS, Windows or Linux.
- [Node.js](https://nodejs.org/) version 22 or newer (the long-term-support version). Phase 0 shows you how to install it.
- A code editor. [Visual Studio Code](https://code.visualstudio.com/) is recommended and Phase 0 uses it.
- About 1-2 hours a day. See the [study plan](STUDY-PLAN.md) for honest time estimates.

There are no third-party packages to install. Everything runs on plain Node.js.

## Working with the files

From the project folder in a terminal:

```bash
node scripts/topic-info.js --list
```

prints every topic in learning order. To create a practice file for a problem (it is pre-filled with the starter code and never overwrites your work):

```bash
node scripts/new-practice.js values-and-variables 1
```

Your files appear in `my-practice/`, which is ignored by git. Run one with `node my-practice/<path shown>`.

## How the quality of this course is checked

The course checks itself, so you can trust what you read:

- `scripts/validate-project.js` confirms that every topic has a lesson, runnable examples and **exactly 50 numbered problems with 50 matching solutions**; that every problem has its description, difficulty, example, three hints and starter code; that difficulty follows the required bands; that links point to real files; and that code blocks have valid syntax.
- With `--run` it also **executes** every `examples.js`, every solution (each contains assertions that must pass) and every lesson example that shows its expected output, and compares the printed result with what the lesson claims.
- `tests/` contains automated tests for the validator itself and for the curriculum structure.

Run the checks yourself:

```bash
node scripts/validate-project.js --run
node --test "tests/*.test.js"
```

If you installed npm with Node, the same commands are available as `npm run validate:full` and `npm test`.

## Contributing or extending

The format every lesson and problem file must follow is in [docs/authoring-guide.md](docs/authoring-guide.md), and the code style is in [docs/coding-conventions.md](docs/coding-conventions.md). The list of topics, their order and their prerequisites live in [curriculum.json](curriculum.json).
