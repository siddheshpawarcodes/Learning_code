# Phase 4: Complexity Analysis

Before choosing between algorithms you need a language for how work grows with input size. Complexity comes after solid coding skills (so there is something to measure) and before data structures and algorithms (so every later choice can be justified).

## What you will be able to do afterwards

- Explain what an algorithm is and measure its work by counting steps.
- Classify code as constant, logarithmic, linear, linearithmic, quadratic or exponential time.
- State time and space complexity, including auxiliary space.
- Analyse loops and recursion, and compare brute-force with optimized solutions.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | What an Algorithm Is and How to Measure Efficiency | 2 | 9 | `javascript-pitfalls` | [lesson](./01-measuring-algorithm-efficiency/lesson.md) | [50 problems](./01-measuring-algorithm-efficiency/problems.md) |
| 02 | Big O Notation: Time and Space | 2 | 10 | `measuring-algorithm-efficiency` | [lesson](./02-big-o-notation/lesson.md) | [50 problems](./02-big-o-notation/problems.md) |
| 03 | Analyzing Loops and Recursion | 3 | 10 | `big-o-notation` | [lesson](./03-analyzing-loops-and-recursion/lesson.md) | [50 problems](./03-analyzing-loops-and-recursion/problems.md) |
| 04 | Brute Force vs Optimized Solutions | 3 | 10 | `analyzing-loops-and-recursion` | [lesson](./04-brute-force-vs-optimized/lesson.md) | [50 problems](./04-brute-force-vs-optimized/problems.md) |

Estimated study time for this phase: about **39 hours** (lessons plus all 200 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- There is less code here and more reasoning. Use counters in your code to count operations instead of guessing.
- Always say what `n` means before writing a complexity.
- Draw a table of how the number of steps grows when n doubles. Patterns appear quickly.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 4 checkpoint](../assessments/phase-4-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 5 when

- [ ] Given a short function I can state its time and space complexity and justify it.
- [ ] I can explain why O(n log n) is much faster than O(n squared) for large n.
- [ ] I can find repeated work in a brute-force solution.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 3: Strong JavaScript Foundations for DSA](../03-javascript-for-dsa/README.md) · **Next:** [Phase 5: Core Data Structures](../05-data-structures/README.md)
