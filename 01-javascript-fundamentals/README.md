# Phase 1: JavaScript Fundamentals

Every later skill is built from values, variables, decisions, repetition, functions, arrays and objects. Topics are ordered so that each one only uses ideas from earlier topics.

## What you will be able to do afterwards

- Write small programs that store values in variables and combine them with operators.
- Explain how JavaScript treats numbers, text and true/false values, and convert between them safely.
- Make decisions with `if`/`else`/`switch` and repeat work with `for`, `while` and nested loops.
- Write, call and reuse functions, and say where each variable is visible (scope).
- Work with arrays and objects, read input as text, and handle errors on purpose.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Values, Literals, Expressions and Variables | 0 | 8 |  | [lesson](./01-values-and-variables/lesson.md) | [50 problems](./01-values-and-variables/problems.md) |
| 02 | Primitive Data Types | 0 | 8 | `values-and-variables` | [lesson](./02-primitive-data-types/lesson.md) | [50 problems](./02-primitive-data-types/problems.md) |
| 03 | Type Conversion and Coercion | 0 | 8 | `primitive-data-types` | [lesson](./03-type-conversion-and-coercion/lesson.md) | [50 problems](./03-type-conversion-and-coercion/problems.md) |
| 04 | Operators | 0 | 8 | `type-conversion-and-coercion` | [lesson](./04-operators/lesson.md) | [50 problems](./04-operators/problems.md) |
| 05 | Strings and Template Literals | 0 | 9 | `operators` | [lesson](./05-strings-and-template-literals/lesson.md) | [50 problems](./05-strings-and-template-literals/problems.md) |
| 06 | Conditional Statements | 1 | 9 | `strings-and-template-literals` | [lesson](./06-conditionals/lesson.md) | [50 problems](./06-conditionals/problems.md) |
| 07 | Loops: for, while, do...while, break and continue | 1 | 10 | `conditionals` | [lesson](./07-loops/lesson.md) | [50 problems](./07-loops/problems.md) |
| 08 | Nested Loops | 1 | 9 | `loops` | [lesson](./08-nested-loops/lesson.md) | [50 problems](./08-nested-loops/problems.md) |
| 09 | Functions: Parameters, Arguments and Return Values | 1 | 10 | `nested-loops` | [lesson](./09-functions/lesson.md) | [50 problems](./09-functions/problems.md) |
| 10 | Scope and Arrow Functions | 1 | 8 | `functions` | [lesson](./10-scope-and-arrow-functions/lesson.md) | [50 problems](./10-scope-and-arrow-functions/problems.md) |
| 11 | Arrays and Array Operations | 1 | 11 | `scope-and-arrow-functions` | [lesson](./11-arrays-basics/lesson.md) | [50 problems](./11-arrays-basics/problems.md) |
| 12 | Objects and Object Properties | 1 | 10 | `arrays-basics` | [lesson](./12-objects-basics/lesson.md) | [50 problems](./12-objects-basics/problems.md) |
| 13 | Input and Output | 1 | 8 | `objects-basics` | [lesson](./13-input-and-output/lesson.md) | [50 problems](./13-input-and-output/problems.md) |
| 14 | Error Handling and Debugging | 1 | 9 | `input-and-output` | [lesson](./14-error-handling-and-debugging/lesson.md) | [50 problems](./14-error-handling-and-debugging/problems.md) |

Estimated study time for this phase: about **125 hours** (lessons plus all 700 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- Type every example yourself, and run `examples.js` after each lesson.
- From the very first topic the practice problems use a small template: a function with a `TODO` body that returns the answer. The first lesson explains how to read it; functions themselves are taught properly in topic 9. Until then, treat it as a fill-in-the-blank box.
- Before the arrays topic (11), problems use only numbers, text and true/false values. That is on purpose, so each idea is practised alone.
- Do not rush Levels 0 and 1. The habits you form here (small steps, running often, printing to check) carry through the whole course.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 1 checkpoint](../assessments/phase-1-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 2 when

- [ ] I can write a loop inside a loop and say how many times the inner body runs.
- [ ] I can write a function that takes parameters and returns a value, and test it with `assert`.
- [ ] I can use arrays and objects to store several values, and loop over them.
- [ ] I can read an error message and find the line responsible.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 0: Getting Started](../00-getting-started/README.md) · **Next:** [Phase 2: Logic Building and Computational Thinking](../02-logic-building/README.md)
