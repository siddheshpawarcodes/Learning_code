# Phase 2: Logic Building and Computational Thinking

Knowing syntax is not the same as knowing how to solve a problem. This phase trains the habit of reading a problem, planning on paper, tracing by hand, and testing, using only the tools from Phase 1.

## What you will be able to do afterwards

- Turn a problem statement into: what is given, what is expected, and what rules apply.
- Solve a problem by hand, write pseudocode, and check the code with a trace table.
- Use counters, accumulators and flags to track information as a loop runs.
- Take numbers apart digit by digit, print patterns, and find primes, factors, GCD and LCM.
- Describe recursion in your own words, and design test cases that include the edge cases.

## Topics

<!-- BEGIN:topics -->
| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |
|---|---|---|---|---|---|---|
| 01 | Problem Statements, Pseudocode and Dry Runs | 1 | 9 | `error-handling-and-debugging` | [lesson](./01-pseudocode-and-dry-runs/lesson.md) | [50 problems](./01-pseudocode-and-dry-runs/problems.md) |
| 02 | Counters, Accumulators, Flags and State Variables | 1 | 9 | `pseudocode-and-dry-runs` | [lesson](./02-counters-accumulators-flags/lesson.md) | [50 problems](./02-counters-accumulators-flags/problems.md) |
| 03 | Number and Digit Manipulation | 1 | 9 | `counters-accumulators-flags` | [lesson](./03-digit-manipulation/lesson.md) | [50 problems](./03-digit-manipulation/problems.md) |
| 04 | Counting and Basic Frequency Problems | 1 | 9 | `digit-manipulation` | [lesson](./04-counting-problems/lesson.md) | [50 problems](./04-counting-problems/problems.md) |
| 05 | Pattern Printing | 2 | 9 | `counting-problems` | [lesson](./05-pattern-printing/lesson.md) | [50 problems](./05-pattern-printing/problems.md) |
| 06 | Arithmetic Patterns and Basic Mathematical Problem-Solving | 2 | 9 | `pattern-printing` | [lesson](./06-arithmetic-patterns-and-math/lesson.md) | [50 problems](./06-arithmetic-patterns-and-math/problems.md) |
| 07 | Divisibility, Factors, Primes, GCD and LCM | 2 | 10 | `arithmetic-patterns-and-math` | [lesson](./07-primes-factors-gcd-lcm/lesson.md) | [50 problems](./07-primes-factors-gcd-lcm/problems.md) |
| 08 | Basic Recursion Intuition | 2 | 10 | `primes-factors-gcd-lcm` | [lesson](./08-recursion-intuition/lesson.md) | [50 problems](./08-recursion-intuition/problems.md) |
| 09 | Test Cases, Edge Cases and Boundary Conditions | 2 | 9 | `recursion-intuition` | [lesson](./09-test-cases-and-edge-cases/lesson.md) | [50 problems](./09-test-cases-and-edge-cases/problems.md) |

Estimated study time for this phase: about **83 hours** (lessons plus all 450 problems), plus about 4 hours for the checkpoint.
<!-- END:topics -->

Every topic folder has a `lesson.md`, a runnable `examples.js` and a `problems.md` with exactly 50 problems and all 50 solutions at the end.

## How to study this phase

- Keep pen and paper next to you. Trace tables and hand-solved examples are the main skill of this phase.
- For every problem, write the plain-English steps as comments before writing code.
- Pattern printing looks like a game but it is the gym for nested loops. Do not skip it.
- When a solution fails, trace it by hand on the smallest failing input instead of changing things at random.
- Follow the [two-pass plan](../STUDY-PLAN.md#the-two-pass-strategy): problems 01-30 first, then 31-50 after a short gap.

## Checkpoint

Take the [Phase 2 checkpoint](../assessments/phase-2-checkpoint.md) when all topics are done. Pass it before starting the next phase. If it shows weak spots, revisit only those topics (problems 21-40 are a good place to start) and retake the related questions a few days later.

## You are ready for Phase 3 when

- [ ] Given a new problem, I can write down the input, output and rules before touching the keyboard.
- [ ] I can dry-run a loop with a trace table and predict its output.
- [ ] I can list at least five edge cases for a function I wrote.
- [ ] I can write a simple recursive function and name its base case.
- [ ] I passed the checkpoint.

**Previous phase:** [Phase 1: JavaScript Fundamentals](../01-javascript-fundamentals/README.md) · **Next:** [Phase 3: Strong JavaScript Foundations for DSA](../03-javascript-for-dsa/README.md)
