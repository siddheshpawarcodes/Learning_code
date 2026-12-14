# Phase 3: Strong JavaScript Foundations for DSA

DSA problems are solved with arrays, strings, objects, Map/Set, recursion and careful handling of references. This phase makes those tools reliable before any algorithm depends on them.

## What you will be able to do afterwards

- Change arrays in place and know when a copy is safer.
- Sort with `sort()` and a correct comparator, and search and filter by hand.
- Process text character by character and build results efficiently.
- Use objects, `Map` and `Set` as lookup tables and for frequency counting.
- Work with 2D arrays, avoid reference bugs, and trace recursive calls on the call stack.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Array Traversal and Mutation | 2 | 10 | `test-cases-and-edge-cases` | [lesson](./01-array-traversal-and-mutation/lesson.md) | [50 problems](./01-array-traversal-and-mutation/problems.md) |
| 02 | Searching and Filtering Arrays | 2 | 9 | `array-traversal-and-mutation` | [lesson](./02-searching-and-filtering/lesson.md) | [50 problems](./02-searching-and-filtering/problems.md) |
| 03 | Sorting Basics with sort() and Comparators | 2 | 9 | `searching-and-filtering` | [lesson](./03-sorting-basics/lesson.md) | [50 problems](./03-sorting-basics/problems.md) |
| 04 | Strings and Character Processing | 2 | 10 | `sorting-basics` | [lesson](./04-strings-and-character-processing/lesson.md) | [50 problems](./04-strings-and-character-processing/problems.md) |
| 05 | Objects as Lookup Tables | 2 | 9 | `strings-and-character-processing` | [lesson](./05-objects-as-lookup-tables/lesson.md) | [50 problems](./05-objects-as-lookup-tables/problems.md) |
| 06 | Map and Set | 2 | 9 | `objects-as-lookup-tables` | [lesson](./06-map-and-set/lesson.md) | [50 problems](./06-map-and-set/problems.md) |
| 07 | Frequency Counters | 2 | 9 | `map-and-set` | [lesson](./07-frequency-counters/lesson.md) | [50 problems](./07-frequency-counters/problems.md) |
| 08 | Matrices and Two-Dimensional Arrays | 2 | 10 | `frequency-counters` | [lesson](./08-matrices-and-2d-arrays/lesson.md) | [50 problems](./08-matrices-and-2d-arrays/problems.md) |
| 09 | References, Copying and Mutability | 2 | 9 | `matrices-and-2d-arrays` | [lesson](./09-references-copying-and-mutability/lesson.md) | [50 problems](./09-references-copying-and-mutability/problems.md) |
| 10 | Reusable Helpers and Function Composition | 2 | 10 | `references-copying-and-mutability` | [lesson](./10-helpers-and-function-composition/lesson.md) | [50 problems](./10-helpers-and-function-composition/problems.md) |
| 11 | Recursion, the Call Stack and Base Cases | 3 | 11 | `helpers-and-function-composition` | [lesson](./11-recursion-and-the-call-stack/lesson.md) | [50 problems](./11-recursion-and-the-call-stack/problems.md) |
| 12 | JavaScript Pitfalls That Affect Coding Challenges | 3 | 9 | `recursion-and-the-call-stack` | [lesson](./12-javascript-pitfalls/lesson.md) | [50 problems](./12-javascript-pitfalls/problems.md) |

Estimated study time for this phase: about **114 hours** (lessons plus all 600 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- This phase is the toolbox. Problems are small and there are many, so aim for fluency: you should reach for the right tool without long thought.
- Keep your own one-page cheat sheet of tools and the traps you met. Compare it with the [JavaScript reference](../cheatsheets/javascript-reference.md).
- When something behaves strangely (for example `[10, 9, 1].sort()`), stop and understand why before moving on. The pitfalls topic is there to make these surprises familiar.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 3 checkpoint](../assessments/phase-3-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 4 when

- [ ] I can pick between an object, a `Map` and a `Set` for a task and say why.
- [ ] I can write a correct comparator for numbers, strings and objects.
- [ ] I can explain what happens in memory when I assign an array to a second variable.
- [ ] I can trace a recursive function and draw its call stack.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 2: Logic Building and Computational Thinking](../02-logic-building/README.md) · **Next:** [Phase 4: Complexity Analysis](../04-complexity-analysis/README.md)
