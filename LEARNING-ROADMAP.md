# Learning Roadmap

This page explains the whole path: what comes in which order, **why** it comes in that order, and what each phase must give you before the next one can work.

## The path at a glance

```text
Phase 0   Getting Started             run a file, read an error, first program
   |
Phase 1   JavaScript Fundamentals     values, variables, decisions, loops, functions, arrays, objects
   |
Phase 2   Logic Building              plan, trace, count, patterns, numbers, primes, recursion intuition, tests
   |
Phase 3   JavaScript for DSA          arrays/strings in depth, Map/Set, 2D arrays, references, recursion, pitfalls
   |
Phase 4   Complexity Analysis         measure work, Big O, analyse loops and recursion, brute force vs optimized
   |
Phase 5   Core Data Structures        dynamic arrays, strings, linked lists, stacks, queues, hash tables,
   |                                   trees, BSTs, heaps, graphs, choosing between them
   |
Phase 6   Searching and Sorting       linear/binary search, bubble/selection/insertion/merge/quick/counting sort
   |
Phase 7   Problem-Solving Patterns    hashing, two pointers, windows, prefix sums, BFS/DFS, DP, greedy, ...
   |
Phase 8   Applied DSA                 debugging, interview-style practice, clean code, explaining solutions
```

Each arrow is a **gate**: a checkpoint in [assessments/](assessments/phase-assessments.md) tells you whether you are ready to cross it.

## Why this order?

The order is not alphabetical or by popularity. It follows one rule: **a topic may only rely on ideas that earlier topics have already taught.** That rule has consequences you can see in the structure:

| Dependency | Why it matters |
|---|---|
| Variables before loops | A loop needs a counter, and a counter is a variable. |
| Conditions and loops before nested loops | A nested loop is a loop whose body is a loop. You must be fluent with one level first. |
| Functions before reusable algorithms | Every algorithm in Phases 5-8 is a function you call with different inputs. |
| Arrays and strings before array and string algorithms | Almost every DSA pattern runs over an array or a string. |
| Recursion intuition (Phase 2) before the call stack (Phase 3) before backtracking (Phase 7) | Recursion is learned in three passes: first the idea, then the machinery, then the applications. |
| Complexity analysis before optimisation | You need a language for "faster" before you can decide what to improve. |
| Linked lists and arrays before hash tables | A hash table is an array of lists (or of probed slots). |
| Stacks and queues before the patterns that use them | DFS and monotonic stacks use stacks; BFS and sliding-window maximum use queues. |
| Trees and graphs before BFS/DFS | You cannot traverse a structure you have not met. |
| Binary search (Phase 6) before binary search on answers (Phase 7) | The second is the first idea applied to a range of possible answers instead of an array. |
| Sorting before sorting-based problem solving | You must know what sorting costs before using it as a tool. |

## Phase by phase

### Phase 0: Getting Started ([open](00-getting-started/README.md))

- **Learn:** what programming is, how a computer runs instructions, what JavaScript and Node.js are, how to use the terminal and an editor, how to run a file, how to read output and error messages, and how to approach a problem.
- **Why here:** nothing else is possible until you can run code and read its feedback.
- **You need first:** nothing.
- **Gate:** [Phase 0 checkpoint](assessments/phase-0-checkpoint.md).
- **Format note:** Phase 0 is setup and habits, so it has guided exercises and a checkpoint but not a 50-problem set (there is nothing meaningful to drill 50 times about installing a tool).

### Phase 1: JavaScript Fundamentals ([open](01-javascript-fundamentals/README.md))

- **Learn:** values and variables; primitive types; conversion; operators; strings; conditions; loops; nested loops; functions; scope and arrow functions; arrays; objects; input and output; errors and debugging.
- **Why here:** these are the raw materials. Phase 2 trains thinking with them, so they come first.
- **You need first:** Phase 0.
- **Gate:** [Phase 1 checkpoint](assessments/phase-1-checkpoint.md).

### Phase 2: Logic Building ([open](02-logic-building/README.md))

- **Learn:** reading problem statements, pseudocode, dry runs and trace tables; counters, accumulators and flags; digit manipulation; counting; pattern printing; arithmetic patterns; primes, GCD and LCM; basic recursion; writing test cases and edge cases.
- **Why here:** knowing syntax is not the same as knowing how to solve a problem. This phase trains the planning-and-testing habit using only Phase 1 tools, so that when the problems get harder the habit is already automatic.
- **You need first:** Phase 1 (especially loops, functions, arrays).
- **Gate:** [Phase 2 checkpoint](assessments/phase-2-checkpoint.md).

### Phase 3: JavaScript for DSA ([open](03-javascript-for-dsa/README.md))

- **Learn:** array traversal and mutation, searching and filtering, `sort()` and comparators, strings and characters, objects as lookup tables, `Map` and `Set`, frequency counters, 2D arrays, references and copying, reusable helpers and composition, recursion and the call stack, JavaScript pitfalls.
- **Why here:** DSA code leans on these tools constantly, and the language's quirks (default sort order, shared references, `0.1 + 0.2`) cause bugs that look like algorithm mistakes. Make the tools reliable first.
- **You need first:** Phase 2.
- **Gate:** [Phase 3 checkpoint](assessments/phase-3-checkpoint.md).

### Phase 4: Complexity Analysis ([open](04-complexity-analysis/README.md))

- **Learn:** what an algorithm is, counting steps, Big O for time and space, analysing loops and recursion, brute force versus optimised solutions.
- **Why here:** by now you can write enough code to have something to measure. Every later phase compares solutions by their cost, so the vocabulary must exist before it is needed.
- **You need first:** Phase 3.
- **Gate:** [Phase 4 checkpoint](assessments/phase-4-checkpoint.md).

### Phase 5: Core Data Structures ([open](05-data-structures/README.md))

- **Learn:** how arrays really work, strings as structures, linked lists, stacks, queues and deques, hash tables and sets, trees, binary search trees, heaps, graphs, and how to choose between them.
- **Why here:** algorithms operate on structures. Each structure is built by hand so you know its cost. Order inside the phase: linear structures first (arrays, strings, lists, stacks, queues), then hash tables (made from arrays and lists), then hierarchical structures (trees, BSTs, heaps), then networks (graphs).
- **You need first:** Phase 4.
- **Gate:** [Phase 5 checkpoint](assessments/phase-5-checkpoint.md).

### Phase 6: Searching and Sorting ([open](06-searching-and-sorting/README.md))

- **Learn:** linear and binary search (and their boundary variations); bubble, selection and insertion sort; merge sort; quicksort; counting sort; using sorting to solve problems.
- **Why here:** these are the first complete algorithms, and the ideas they introduce (halving, merging, partitioning) are reused by almost every pattern in Phase 7.
- **You need first:** Phase 5 (arrays, recursion and complexity especially).
- **Gate:** [Phase 6 checkpoint](assessments/phase-6-checkpoint.md).

### Phase 7: Essential Problem-Solving Patterns ([open](07-problem-solving-patterns/README.md))

- **Learn:** hash techniques, two pointers, sliding window, prefix sums, fast and slow pointers, binary search on answers, backtracking, divide and conquer, greedy, BFS, DFS, dynamic programming (memoization and tabulation), intervals, matrix traversal and monotonic stacks.
- **Why here:** a pattern is a reusable way of thinking, and each one depends on a data structure or algorithm taught earlier. Every lesson teaches what the pattern solves, the intuition, when to use it, when not to, and how to recognise it.
- **You need first:** Phases 5 and 6.
- **Gate:** [Phase 7 checkpoint](assessments/phase-7-checkpoint.md).

### Phase 8: Applied DSA and Interview Readiness ([open](08-applied-dsa/README.md))

- **Learn:** debugging unfamiliar code, mixed array/string problems, mixed data-structure problems, mixed algorithm problems, refactoring and explaining your solutions aloud.
- **Why here:** real problems do not announce their pattern. This phase removes the labels and asks you to choose.
- **You need first:** Phase 7.
- **Gate:** [Phase 8 checkpoint](assessments/phase-8-checkpoint.md), then [mixed practice](assessments/mixed-practice.md).

## Difficulty levels

Every topic has a level (shown in its lesson header and in the tables below).

| Level | Meaning |
|---|---|
| 0 | Absolute beginner and syntax practice. |
| 1 | Basic logic and direct implementations. |
| 2 | Basic problem solving and combining concepts. |
| 3 | Intermediate logic and common DSA patterns. |
| 4 | Challenging extensions, introduced only after the foundations are strong. |

Inside every topic the 50 problems follow the same ramp: 1-20 Beginner, 21-30 Basic, 31-40 Intermediate, 41-50 Medium. Medium problems are the hardest the main path asks of you; harder ideas appear only as optional notes.

## Where this order differs from the master outline, and why

The original outline lists topics in a sensible but loose order. These deliberate changes make the dependencies hold:

| Change | Reason |
|---|---|
| **Input and output** comes after arrays and objects (topic 13 of Phase 1), not before strings. | `console.log` is taught in lesson 1 and used constantly, but *reading* input means splitting text into arrays and building objects, so the full topic needs those first. |
| **Hashing fundamentals** is taught after linked lists, stacks and queues in Phase 5 (one topic, "Hashing, Hash Tables and Sets"). | A hash table is built from arrays and lists. Objects, `Map` and `Set` are already *used* from Phase 3; Phase 5 explains how they work inside. |
| **Brute force and optimisation** is first taught in Phase 4 and revisited in each Phase 7 lesson (which compares brute force with the pattern), instead of being a separate topic in Phase 7. | The ability to compare and justify an optimisation needs complexity analysis, which is Phase 4. |
| **Strings** appear three times with different goals: Phase 1 (string operations), Phase 3 (character processing) and Phase 5 (strings as data structures). | Each time the student has stronger tools and the problems change from "use the method" to "process characters" to "reason about cost". |
| **Counting and frequency** appears twice: Phase 2 (counters, with no objects) and Phase 3 (frequency tables with objects and `Map`). | The idea comes first; the lookup-table tool comes second. |
| **Comparing sorting algorithms** has no topic of its own. | Each sorting lesson ends with a comparison, [the complexity reference](cheatsheets/complexity-reference.md) tabulates them, and [Sorting as a Problem-Solving Tool](06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) practises choosing. |
| **Phase 0 has no 50-problem set.** | It is setup and habits. It has guided exercises and a checkpoint instead. |
| **Memoization and tabulation** are two separate topics with different problem families. | They share an idea but need different thinking (recursion with a cache versus filling a table in order). |

## Every topic in order

<!-- BEGIN:roadmap-table -->
| Order | Phase | Topic | Level | Needs first | Est. hours |
|---|---|---|---|---|---|
| 01 | 1 | [Values, Literals, Expressions and Variables](01-javascript-fundamentals/01-values-and-variables/lesson.md) | 0 | Phase 0 | 8 |
| 02 | 1 | [Primitive Data Types](01-javascript-fundamentals/02-primitive-data-types/lesson.md) | 0 | `values-and-variables` | 8 |
| 03 | 1 | [Type Conversion and Coercion](01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md) | 0 | `primitive-data-types` | 8 |
| 04 | 1 | [Operators](01-javascript-fundamentals/04-operators/lesson.md) | 0 | `type-conversion-and-coercion` | 8 |
| 05 | 1 | [Strings and Template Literals](01-javascript-fundamentals/05-strings-and-template-literals/lesson.md) | 0 | `operators` | 9 |
| 06 | 1 | [Conditional Statements](01-javascript-fundamentals/06-conditionals/lesson.md) | 1 | `strings-and-template-literals` | 9 |
| 07 | 1 | [Loops: for, while, do...while, break and continue](01-javascript-fundamentals/07-loops/lesson.md) | 1 | `conditionals` | 10 |
| 08 | 1 | [Nested Loops](01-javascript-fundamentals/08-nested-loops/lesson.md) | 1 | `loops` | 9 |
| 09 | 1 | [Functions: Parameters, Arguments and Return Values](01-javascript-fundamentals/09-functions/lesson.md) | 1 | `nested-loops` | 10 |
| 10 | 1 | [Scope and Arrow Functions](01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md) | 1 | `functions` | 8 |
| 11 | 1 | [Arrays and Array Operations](01-javascript-fundamentals/11-arrays-basics/lesson.md) | 1 | `scope-and-arrow-functions` | 11 |
| 12 | 1 | [Objects and Object Properties](01-javascript-fundamentals/12-objects-basics/lesson.md) | 1 | `arrays-basics` | 10 |
| 13 | 1 | [Input and Output](01-javascript-fundamentals/13-input-and-output/lesson.md) | 1 | `objects-basics` | 8 |
| 14 | 1 | [Error Handling and Debugging](01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) | 1 | `input-and-output` | 9 |
| 15 | 2 | [Problem Statements, Pseudocode and Dry Runs](02-logic-building/01-pseudocode-and-dry-runs/lesson.md) | 1 | `error-handling-and-debugging` | 9 |
| 16 | 2 | [Counters, Accumulators, Flags and State Variables](02-logic-building/02-counters-accumulators-flags/lesson.md) | 1 | `pseudocode-and-dry-runs` | 9 |
| 17 | 2 | [Number and Digit Manipulation](02-logic-building/03-digit-manipulation/lesson.md) | 1 | `counters-accumulators-flags` | 9 |
| 18 | 2 | [Counting and Basic Frequency Problems](02-logic-building/04-counting-problems/lesson.md) | 1 | `digit-manipulation` | 9 |
| 19 | 2 | [Pattern Printing](02-logic-building/05-pattern-printing/lesson.md) | 2 | `counting-problems` | 9 |
| 20 | 2 | [Arithmetic Patterns and Basic Mathematical Problem-Solving](02-logic-building/06-arithmetic-patterns-and-math/lesson.md) | 2 | `pattern-printing` | 9 |
| 21 | 2 | [Divisibility, Factors, Primes, GCD and LCM](02-logic-building/07-primes-factors-gcd-lcm/lesson.md) | 2 | `arithmetic-patterns-and-math` | 10 |
| 22 | 2 | [Basic Recursion Intuition](02-logic-building/08-recursion-intuition/lesson.md) | 2 | `primes-factors-gcd-lcm` | 10 |
| 23 | 2 | [Test Cases, Edge Cases and Boundary Conditions](02-logic-building/09-test-cases-and-edge-cases/lesson.md) | 2 | `recursion-intuition` | 9 |
| 24 | 3 | [Array Traversal and Mutation](03-javascript-for-dsa/01-array-traversal-and-mutation/lesson.md) | 2 | `test-cases-and-edge-cases` | 10 |
| 25 | 3 | [Searching and Filtering Arrays](03-javascript-for-dsa/02-searching-and-filtering/lesson.md) | 2 | `array-traversal-and-mutation` | 9 |
| 26 | 3 | [Sorting Basics with sort() and Comparators](03-javascript-for-dsa/03-sorting-basics/lesson.md) | 2 | `searching-and-filtering` | 9 |
| 27 | 3 | [Strings and Character Processing](03-javascript-for-dsa/04-strings-and-character-processing/lesson.md) | 2 | `sorting-basics` | 10 |
| 28 | 3 | [Objects as Lookup Tables](03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md) | 2 | `strings-and-character-processing` | 9 |
| 29 | 3 | [Map and Set](03-javascript-for-dsa/06-map-and-set/lesson.md) | 2 | `objects-as-lookup-tables` | 9 |
| 30 | 3 | [Frequency Counters](03-javascript-for-dsa/07-frequency-counters/lesson.md) | 2 | `map-and-set` | 9 |
| 31 | 3 | [Matrices and Two-Dimensional Arrays](03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md) | 2 | `frequency-counters` | 10 |
| 32 | 3 | [References, Copying and Mutability](03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md) | 2 | `matrices-and-2d-arrays` | 9 |
| 33 | 3 | [Reusable Helpers and Function Composition](03-javascript-for-dsa/10-helpers-and-function-composition/lesson.md) | 2 | `references-copying-and-mutability` | 10 |
| 34 | 3 | [Recursion, the Call Stack and Base Cases](03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md) | 3 | `helpers-and-function-composition` | 11 |
| 35 | 3 | [JavaScript Pitfalls That Affect Coding Challenges](03-javascript-for-dsa/12-javascript-pitfalls/lesson.md) | 3 | `recursion-and-the-call-stack` | 9 |
| 36 | 4 | [What an Algorithm Is and How to Measure Efficiency](04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md) | 2 | `javascript-pitfalls` | 9 |
| 37 | 4 | [Big O Notation: Time and Space](04-complexity-analysis/02-big-o-notation/lesson.md) | 2 | `measuring-algorithm-efficiency` | 10 |
| 38 | 4 | [Analyzing Loops and Recursion](04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) | 3 | `big-o-notation` | 10 |
| 39 | 4 | [Brute Force vs Optimized Solutions](04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) | 3 | `analyzing-loops-and-recursion` | 10 |
| 40 | 5 | [Arrays and Dynamic Arrays](05-data-structures/01-arrays-and-dynamic-arrays/lesson.md) | 3 | `brute-force-vs-optimized` | 11 |
| 41 | 5 | [Strings as Data Structures](05-data-structures/02-strings-as-data-structures/lesson.md) | 3 | `arrays-and-dynamic-arrays` | 10 |
| 42 | 5 | [Linked Lists](05-data-structures/03-linked-lists/lesson.md) | 3 | `strings-as-data-structures` | 12 |
| 43 | 5 | [Stacks](05-data-structures/04-stacks/lesson.md) | 3 | `linked-lists` | 10 |
| 44 | 5 | [Queues and Deques](05-data-structures/05-queues-and-deques/lesson.md) | 3 | `stacks` | 10 |
| 45 | 5 | [Hashing, Hash Tables and Sets](05-data-structures/06-hash-tables-and-sets/lesson.md) | 3 | `queues-and-deques` | 12 |
| 46 | 5 | [Trees and Binary Trees](05-data-structures/07-trees-and-binary-trees/lesson.md) | 3 | `hash-tables-and-sets` | 12 |
| 47 | 5 | [Binary Search Trees](05-data-structures/08-binary-search-trees/lesson.md) | 3 | `trees-and-binary-trees` | 11 |
| 48 | 5 | [Heaps and Priority Queues](05-data-structures/09-heaps-and-priority-queues/lesson.md) | 3 | `binary-search-trees` | 12 |
| 49 | 5 | [Graph Fundamentals](05-data-structures/10-graph-fundamentals/lesson.md) | 3 | `heaps-and-priority-queues` | 12 |
| 50 | 5 | [Choosing the Right Data Structure](05-data-structures/11-choosing-data-structures/lesson.md) | 3 | `graph-fundamentals` | 11 |
| 51 | 6 | [Linear Search](06-searching-and-sorting/01-linear-search/lesson.md) | 2 | `choosing-data-structures` | 9 |
| 52 | 6 | [Binary Search](06-searching-and-sorting/02-binary-search/lesson.md) | 3 | `linear-search` | 11 |
| 53 | 6 | [Binary Search Variations and Boundary Handling](06-searching-and-sorting/03-binary-search-variations/lesson.md) | 3 | `binary-search` | 11 |
| 54 | 6 | [Bubble, Selection and Insertion Sort](06-searching-and-sorting/04-elementary-sorts/lesson.md) | 3 | `binary-search-variations` | 11 |
| 55 | 6 | [Merge Sort](06-searching-and-sorting/05-merge-sort/lesson.md) | 3 | `elementary-sorts` | 11 |
| 56 | 6 | [Quicksort and Partitioning](06-searching-and-sorting/06-quicksort/lesson.md) | 3 | `merge-sort` | 11 |
| 57 | 6 | [Counting Sort and Other Non-Comparison Sorts](06-searching-and-sorting/07-counting-sort/lesson.md) | 3 | `quicksort` | 10 |
| 58 | 6 | [Sorting as a Problem-Solving Tool](06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) | 3 | `counting-sort` | 11 |
| 59 | 7 | [Hash Map and Hash Set Techniques](07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md) | 3 | `sorting-based-problem-solving` | 11 |
| 60 | 7 | [Two Pointers](07-problem-solving-patterns/02-two-pointers/lesson.md) | 3 | `hash-map-and-set-techniques` | 11 |
| 61 | 7 | [Sliding Window](07-problem-solving-patterns/03-sliding-window/lesson.md) | 3 | `two-pointers` | 11 |
| 62 | 7 | [Prefix Sums](07-problem-solving-patterns/04-prefix-sums/lesson.md) | 3 | `sliding-window` | 10 |
| 63 | 7 | [Fast and Slow Pointers](07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md) | 3 | `prefix-sums` | 10 |
| 64 | 7 | [Binary Search on the Answer Space](07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md) | 3 | `fast-and-slow-pointers` | 11 |
| 65 | 7 | [Recursion and Backtracking](07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md) | 3 | `binary-search-on-answer-space` | 12 |
| 66 | 7 | [Divide and Conquer](07-problem-solving-patterns/08-divide-and-conquer/lesson.md) | 3 | `recursion-and-backtracking` | 11 |
| 67 | 7 | [Greedy Algorithms](07-problem-solving-patterns/09-greedy-algorithms/lesson.md) | 3 | `divide-and-conquer` | 11 |
| 68 | 7 | [Breadth-First Search (BFS)](07-problem-solving-patterns/10-breadth-first-search/lesson.md) | 3 | `greedy-algorithms` | 12 |
| 69 | 7 | [Depth-First Search (DFS)](07-problem-solving-patterns/11-depth-first-search/lesson.md) | 3 | `breadth-first-search` | 12 |
| 70 | 7 | [Dynamic Programming: Memoization (Top-Down)](07-problem-solving-patterns/12-dp-memoization/lesson.md) | 4 | `depth-first-search` | 12 |
| 71 | 7 | [Dynamic Programming: Tabulation (Bottom-Up)](07-problem-solving-patterns/13-dp-tabulation/lesson.md) | 4 | `dp-memoization` | 12 |
| 72 | 7 | [Intervals and Merging](07-problem-solving-patterns/14-intervals-and-merging/lesson.md) | 3 | `dp-tabulation` | 10 |
| 73 | 7 | [Matrix Traversal](07-problem-solving-patterns/15-matrix-traversal/lesson.md) | 3 | `intervals-and-merging` | 10 |
| 74 | 7 | [Monotonic Stacks and Queues (Introduction)](07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) | 4 | `matrix-traversal` | 11 |
| 75 | 8 | [Debugging and Reading Unfamiliar Code](08-applied-dsa/01-debugging-and-code-reading/lesson.md) | 3 | `monotonic-stacks-and-queues` | 10 |
| 76 | 8 | [Mixed Array and String Interview Problems](08-applied-dsa/02-array-and-string-interview-problems/lesson.md) | 3 | `debugging-and-code-reading` | 11 |
| 77 | 8 | [Mixed Data Structure Interview Problems](08-applied-dsa/03-data-structure-interview-problems/lesson.md) | 3 | `array-and-string-interview-problems` | 11 |
| 78 | 8 | [Mixed Algorithm and Pattern Interview Problems](08-applied-dsa/04-algorithm-and-pattern-interview-problems/lesson.md) | 4 | `data-structure-interview-problems` | 12 |
| 79 | 8 | [Clean Code, Refactoring and Explaining Solutions](08-applied-dsa/05-refactoring-and-clean-code/lesson.md) | 3 | `algorithm-and-pattern-interview-problems` | 10 |
<!-- END:roadmap-table -->
