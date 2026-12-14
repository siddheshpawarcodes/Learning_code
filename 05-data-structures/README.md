# Phase 5: Core Data Structures

Algorithms operate on data structures. Each structure here is built by hand so you understand its cost, then used. Linear structures come first, hash tables (which are built from arrays and lists) after them, then hierarchical and networked structures.

## What you will be able to do afterwards

- Build arrays, linked lists, stacks, queues, hash tables, trees, BSTs, heaps and graphs by hand.
- State the cost of each operation of each structure.
- Choose a structure from a description of the operations a program needs.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Arrays and Dynamic Arrays | 3 | 11 | `brute-force-vs-optimized` | [lesson](./01-arrays-and-dynamic-arrays/lesson.md) | [50 problems](./01-arrays-and-dynamic-arrays/problems.md) |
| 02 | Strings as Data Structures | 3 | 10 | `arrays-and-dynamic-arrays` | [lesson](./02-strings-as-data-structures/lesson.md) | [50 problems](./02-strings-as-data-structures/problems.md) |
| 03 | Linked Lists | 3 | 12 | `strings-as-data-structures` | [lesson](./03-linked-lists/lesson.md) | [50 problems](./03-linked-lists/problems.md) |
| 04 | Stacks | 3 | 10 | `linked-lists` | [lesson](./04-stacks/lesson.md) | [50 problems](./04-stacks/problems.md) |
| 05 | Queues and Deques | 3 | 10 | `stacks` | [lesson](./05-queues-and-deques/lesson.md) | [50 problems](./05-queues-and-deques/problems.md) |
| 06 | Hashing, Hash Tables and Sets | 3 | 12 | `queues-and-deques` | [lesson](./06-hash-tables-and-sets/lesson.md) | [50 problems](./06-hash-tables-and-sets/problems.md) |
| 07 | Trees and Binary Trees | 3 | 12 | `hash-tables-and-sets` | [lesson](./07-trees-and-binary-trees/lesson.md) | [50 problems](./07-trees-and-binary-trees/problems.md) |
| 08 | Binary Search Trees | 3 | 11 | `trees-and-binary-trees` | [lesson](./08-binary-search-trees/lesson.md) | [50 problems](./08-binary-search-trees/problems.md) |
| 09 | Heaps and Priority Queues | 3 | 12 | `binary-search-trees` | [lesson](./09-heaps-and-priority-queues/lesson.md) | [50 problems](./09-heaps-and-priority-queues/problems.md) |
| 10 | Graph Fundamentals | 3 | 12 | `heaps-and-priority-queues` | [lesson](./10-graph-fundamentals/lesson.md) | [50 problems](./10-graph-fundamentals/problems.md) |
| 11 | Choosing the Right Data Structure | 3 | 11 | `graph-fundamentals` | [lesson](./11-choosing-data-structures/lesson.md) | [50 problems](./11-choosing-data-structures/problems.md) |

Estimated study time for this phase: about **123 hours** (lessons plus all 550 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- Draw a diagram (boxes and arrows) before coding any structure, and redraw it after every operation in your dry runs.
- Test the empty structure, a one-item structure, and operations at both ends. Most bugs live there.
- Classes appear in this phase; the first topic includes a short class primer.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 5 checkpoint](../assessments/phase-5-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 6 when

- [ ] I can implement a stack, a queue and a linked list from scratch without looking.
- [ ] I can explain how a hash table finds a key and what a collision is.
- [ ] I can traverse a binary tree recursively and iteratively.
- [ ] I can say which structure suits 'undo', 'first come first served' and 'fast lookup'.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 4: Complexity Analysis](../04-complexity-analysis/README.md) · **Next:** [Phase 6: Searching and Sorting Algorithms](../06-searching-and-sorting/README.md)
