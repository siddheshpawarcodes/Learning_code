# Coding Conventions

These conventions apply to every piece of code in this repository (lessons, examples, solutions) and are the style the course encourages you to adopt. They exist to make code **easy to read**, because you will read your code far more often than you write it.

## Language and runtime

- Modern JavaScript (ES2022 and newer), running on **Node.js 22 or newer**.
- CommonJS modules for standalone files: `const assert = require('node:assert/strict');`.
- No third-party packages. No browser APIs (`window`, `document`, `alert`, `prompt`).
- Every runnable example states how to run it, for example `node examples.js`.

## Formatting

- Two-space indentation. No tabs.
- **Always end statements with a semicolon.**
- Single quotes for ordinary strings; template literals when you insert values or span lines.
- One statement per line. Opening brace on the same line as the statement.
- A blank line between logical groups. Lines under about 100 characters.

## Naming

| Kind | Style | Examples |
|---|---|---|
| Variables and functions | `camelCase`, descriptive | `totalPrice`, `isPrime`, `countVowels` |
| Constants that never change | `UPPER_SNAKE_CASE` for true fixed values, otherwise `camelCase` with `const` | `MAX_SIZE`, `taxRate` |
| Classes | `PascalCase` | `LinkedList`, `MinHeap` |
| Booleans | start with `is`, `has`, `can` or `should` | `isEmpty`, `hasNext` |
| Functions | start with a verb | `findIndex`, `mergeSorted` |

Prefer a longer, clear name over a short, cryptic one: `numberOfStudents` beats `n`. Single letters (`i`, `j`) are acceptable only as loop counters and in short mathematical formulas.

## Variables

- Use `const` by default. Use `let` only when the variable must be reassigned.
- Use `var` only in lessons that explain it, and never in solutions.
- Use `===` and `!==`. Use `==` only when a lesson is explaining the difference.

## Functions

- One job per function. If you cannot name it with one verb phrase, it probably does too much.
- Prefer returning a value over printing it, so the function can be tested.
- Validate inputs explicitly when the problem says invalid input is possible, and fail clearly (`throw new TypeError('...')` or return the documented result).
- Avoid changing the arguments you were given unless the problem asks you to; say so in a comment when you do.

## Comments

- Explain **why**, not what. `// stop at the square root, because larger factors pair with smaller ones` is useful; `// add one to i` is not.
- Use a comment to state the invariant of a tricky loop.
- Delete commented-out code.

## Tests and assertions

- Use `node:assert/strict` (`assert.equal`, `assert.deepEqual`, `assert.throws`).
- Test normal cases, boundary cases (empty, one item, zero, negative, largest allowed) and one case you expect to be tricky.
- Make tests deterministic: no dates, no randomness, no waiting on timers.

## No tricks

Code in this course avoids:

- clever one-liners that need a puzzle to decode;
- relying on side effects hidden inside expressions;
- unexplained built-in methods when the exercise teaches the idea behind the method (for example, a problem about sorting never solves itself with `.sort()`).

If a built-in is the right tool, the lesson says so and explains what it does.

## Complexity

When a solution has a time or space complexity worth stating:

- Say what `n` means (the length of the array, the number of nodes, the value of the number).
- Give **time** and **auxiliary space** (extra memory the algorithm allocates), and mention total space when the output size matters.
- Remember that the JavaScript engine, memory caches and constant factors affect real running time. Big O describes how the work *grows*, not the stopwatch time.
