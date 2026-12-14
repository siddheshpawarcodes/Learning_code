# Phase 6: Searching and Sorting Algorithms

Searching and sorting are the first full algorithms. They use arrays and loops from earlier phases, are measured with complexity analysis, and their ideas (halving, merging, partitioning) reappear in later patterns.

## What you will be able to do afterwards

- Search with linear and binary search, including the boundary variations.
- Write bubble, selection, insertion, merge and quick sort and counting sort without the built-in `sort()`.
- Choose a sorting algorithm by its time, space and stability.
- Use sorting as a step in solving other problems.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Linear Search | 2 | 9 | `choosing-data-structures` | [lesson](./01-linear-search/lesson.md) | [50 problems](./01-linear-search/problems.md) |
| 02 | Binary Search | 3 | 11 | `linear-search` | [lesson](./02-binary-search/lesson.md) | [50 problems](./02-binary-search/problems.md) |
| 03 | Binary Search Variations and Boundary Handling | 3 | 11 | `binary-search` | [lesson](./03-binary-search-variations/lesson.md) | [50 problems](./03-binary-search-variations/problems.md) |
| 04 | Bubble, Selection and Insertion Sort | 3 | 11 | `binary-search-variations` | [lesson](./04-elementary-sorts/lesson.md) | [50 problems](./04-elementary-sorts/problems.md) |
| 05 | Merge Sort | 3 | 11 | `elementary-sorts` | [lesson](./05-merge-sort/lesson.md) | [50 problems](./05-merge-sort/problems.md) |
| 06 | Quicksort and Partitioning | 3 | 11 | `merge-sort` | [lesson](./06-quicksort/lesson.md) | [50 problems](./06-quicksort/problems.md) |
| 07 | Counting Sort and Other Non-Comparison Sorts | 3 | 10 | `quicksort` | [lesson](./07-counting-sort/lesson.md) | [50 problems](./07-counting-sort/problems.md) |
| 08 | Sorting as a Problem-Solving Tool | 3 | 11 | `counting-sort` | [lesson](./08-sorting-based-problem-solving/lesson.md) | [50 problems](./08-sorting-based-problem-solving/problems.md) |

Estimated study time for this phase: about **85 hours** (lessons plus all 400 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- Dry-run each algorithm on paper with five or six numbers before coding. The picture is what you will remember.
- Topics in this phase (except the last) never use the built-in `sort()` on purpose, so you learn the idea behind it.
- Binary search is short but unforgiving; test it on empty, one-item and not-found cases every time.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 6 checkpoint](../assessments/phase-6-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 7 when

- [ ] I can write binary search from memory and explain why each boundary choice is correct.
- [ ] I can explain how merge sort and quicksort divide the problem.
- [ ] I can say which sorts are stable and why that can matter.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 5: Core Data Structures](../05-data-structures/README.md) · **Next:** [Phase 7: Essential Problem-Solving Patterns](../07-problem-solving-patterns/README.md)
