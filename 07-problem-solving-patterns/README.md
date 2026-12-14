# Phase 7: Essential Problem-Solving Patterns

Patterns are reusable ways of thinking about a problem. They are taught after data structures and basic algorithms because each one depends on them (hash maps, stacks, queues, trees, graphs, recursion, binary search, sorting).

## What you will be able to do afterwards

- Recognise which pattern a problem needs from its wording.
- Apply hashing, two pointers, sliding windows, prefix sums, fast and slow pointers and binary search on answers.
- Write backtracking, divide-and-conquer, greedy, BFS, DFS and dynamic-programming solutions.
- Merge intervals, traverse matrices and use monotonic stacks and queues.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Hash Map and Hash Set Techniques | 3 | 11 | `sorting-based-problem-solving` | [lesson](./01-hash-map-and-set-techniques/lesson.md) | [50 problems](./01-hash-map-and-set-techniques/problems.md) |
| 02 | Two Pointers | 3 | 11 | `hash-map-and-set-techniques` | [lesson](./02-two-pointers/lesson.md) | [50 problems](./02-two-pointers/problems.md) |
| 03 | Sliding Window | 3 | 11 | `two-pointers` | [lesson](./03-sliding-window/lesson.md) | [50 problems](./03-sliding-window/problems.md) |
| 04 | Prefix Sums | 3 | 10 | `sliding-window` | [lesson](./04-prefix-sums/lesson.md) | [50 problems](./04-prefix-sums/problems.md) |
| 05 | Fast and Slow Pointers | 3 | 10 | `prefix-sums` | [lesson](./05-fast-and-slow-pointers/lesson.md) | [50 problems](./05-fast-and-slow-pointers/problems.md) |
| 06 | Binary Search on the Answer Space | 3 | 11 | `fast-and-slow-pointers` | [lesson](./06-binary-search-on-answer-space/lesson.md) | [50 problems](./06-binary-search-on-answer-space/problems.md) |
| 07 | Recursion and Backtracking | 3 | 12 | `binary-search-on-answer-space` | [lesson](./07-recursion-and-backtracking/lesson.md) | [50 problems](./07-recursion-and-backtracking/problems.md) |
| 08 | Divide and Conquer | 3 | 11 | `recursion-and-backtracking` | [lesson](./08-divide-and-conquer/lesson.md) | [50 problems](./08-divide-and-conquer/problems.md) |
| 09 | Greedy Algorithms | 3 | 11 | `divide-and-conquer` | [lesson](./09-greedy-algorithms/lesson.md) | [50 problems](./09-greedy-algorithms/problems.md) |
| 10 | Breadth-First Search (BFS) | 3 | 12 | `greedy-algorithms` | [lesson](./10-breadth-first-search/lesson.md) | [50 problems](./10-breadth-first-search/problems.md) |
| 11 | Depth-First Search (DFS) | 3 | 12 | `breadth-first-search` | [lesson](./11-depth-first-search/lesson.md) | [50 problems](./11-depth-first-search/problems.md) |
| 12 | Dynamic Programming: Memoization (Top-Down) | 4 | 12 | `depth-first-search` | [lesson](./12-dp-memoization/lesson.md) | [50 problems](./12-dp-memoization/problems.md) |
| 13 | Dynamic Programming: Tabulation (Bottom-Up) | 4 | 12 | `dp-memoization` | [lesson](./13-dp-tabulation/lesson.md) | [50 problems](./13-dp-tabulation/problems.md) |
| 14 | Intervals and Merging | 3 | 10 | `dp-tabulation` | [lesson](./14-intervals-and-merging/lesson.md) | [50 problems](./14-intervals-and-merging/problems.md) |
| 15 | Matrix Traversal | 3 | 10 | `intervals-and-merging` | [lesson](./15-matrix-traversal/lesson.md) | [50 problems](./15-matrix-traversal/problems.md) |
| 16 | Monotonic Stacks and Queues (Introduction) | 4 | 11 | `matrix-traversal` | [lesson](./16-monotonic-stacks-and-queues/lesson.md) | [50 problems](./16-monotonic-stacks-and-queues/problems.md) |

Estimated study time for this phase: about **177 hours** (lessons plus all 800 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- After every problem, write one line: which pattern, and which words in the statement pointed to it.
- Always write the brute-force idea first, state its cost, and only then improve it.
- Keep a pattern notebook. The [DSA patterns guide](../cheatsheets/dsa-patterns.md) is a good model.
- Dynamic programming is the hardest group here. Go slowly, and write the state and the recurrence in words before any code.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 7 checkpoint](../assessments/phase-7-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 8 when

- [ ] Given an unfamiliar problem I can list two or three patterns that might apply and explain how to decide.
- [ ] I can write a BFS and a DFS from memory, on a graph and on a grid.
- [ ] I can write the state and recurrence of a simple DP problem in words.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 6: Searching and Sorting Algorithms](../06-searching-and-sorting/README.md) · **Next:** [Phase 8: Applied DSA and Interview Readiness](../08-applied-dsa/README.md)
