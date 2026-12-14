# Authoring Guide

This guide is the contract for every lesson and problem file in this repository. The validator (`scripts/validate-project.js`) enforces the machine-checkable parts. Read it fully before writing or editing a topic.

**Audience:** an absolute beginner who has never programmed. Every idea is explained from first principles, in plain English, before any jargon appears.

---

## 1. What every practice topic contains

Each topic lives in a folder named in `curriculum.json` (phase folder / `NN-key`), for example `01-javascript-fundamentals/01-values-and-variables/`.

| File | Purpose |
|---|---|
| `lesson.md` | The full lesson (sections A–K, see section 2). |
| `examples.js` | Runnable demonstration of the lesson's ideas. Must run with `node examples.js`, finish in under 5 seconds, print readable output, and use `node:assert/strict` for the claims the lesson makes. |
| `problems.md` | Worked examples, exactly 50 problems, and 50 solutions at the end (see sections 3–5). |

Do not create other files in a topic folder. Do not edit files outside your topic folder. Do not edit `curriculum.json`.

---

## 2. `lesson.md` structure

Use these exact headings (the validator checks them):

```text
# <Topic title>

> **Phase N · Topic M of K · Level L · Estimated time: X hours**
> **Prerequisites:** links to prerequisite lessons (or "None, this is the first lesson")
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters
## B. Prerequisites
## C. Explanation from zero
## D. Syntax and rules
## E. Code examples
### Example 1: <title>
### Example 2: <title>
### Example 3: <title>        (at least three, simple to involved)
## F. Manual dry runs
## G. Common mistakes
## H. Guided exercises
### Guided exercise 1: <title>   (at least three)
## I. Practice problems
## J. Mastery checklist
## K. Revision
```

Section requirements:

- **A.** Where the idea shows up in real programs and in DSA. Concrete, not generic.
- **B.** A short list of what the student must already understand, each linking to the lesson that taught it.
- **C.** Plain-English explanation with at least one real-life analogy and small steps. Introduce a term only after the plain description. Show the mental model (what the computer is "doing") before syntax.
- **D.** Syntax explained piece by piece ("character by character" for brand-new syntax), the rules, and the rules' reasons.
- **E.** Each example has: the problem in words → the plan (short pseudocode or steps) → the code → the **verified output** (an `output` block directly after the `js` block, see section 6) → a **line-by-line explanation** (numbered list quoting each line).
- **F.** At least two dry runs, each under its own `### Dry run 1: <title>` heading, written as markdown **trace tables** (a row per step, a column per variable) or numbered step traces for topics without loops.
- **G.** At least five mistakes, each under its own `### Mistake 1: <title>` heading. For each: what you will see, why it happens, how to fix it.
- **H.** At least three short exercises that teach before the 50 problems begin. Each has its answer inside `<details><summary>Check your answer</summary> ... </details>`.
- **I.** One short paragraph and a link to `./problems.md`, plus suggested pacing (for example "attempt 1–10, then re-read section G").
- **J.** At least six measurable checklist items written as `- [ ] I can ...` (things the student can demonstrate, not "I understand").
- **K.** `### Recap` (a few sentences), `### Rules to remember` (bullet list), `### Self-test` (five numbered questions, **each** followed by its own `<details><summary>Answer</summary> ... </details>` block), and a footer line `**Previous:** ... · **Next:** ...` with working relative links. Run `node scripts/topic-info.js <topic key>`: it prints the exact footer line to use (the last topic of a phase links its next to that phase's checkpoint file in `assessments/`).

Length: a lesson is read in one sitting by a beginner, so keep it focused. **Target 3,000-4,500 words of prose** (code excluded). The validator requires at least 1,500 and warns above 7,000. Three to five well-chosen examples beat ten similar ones. Do not repeat the same explanation in several sections, and do not pad: add detail only where a beginner would otherwise be lost.

---

## 3. `problems.md` structure

```text
# <Topic title>: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase N** · **Level L**
> **Prerequisites:** ...
> **Run your code with:** `node your-file.js`

## Learning objectives
## The concept in brief
## Syntax and important rules
## Worked examples
### Worked Example 1: <title>
### Worked Example 2: <title>
## How to use this file
## Problem map
## Problems
### Problem 01: <title>
...
### Problem 50: <title>
## Self-assessment checklist
## Solutions and Explanations
### Solution 01: <title>
...
### Solution 50: <title>
```

- **Worked examples** (at least two) show the full thinking: restate the task, inputs/outputs, manual solution, pseudocode, code, test. They are **not** counted among the 50 and use the heading `Worked Example`, never `Problem`. Their code uses the verified-output convention where it prints anything.
- **Problem map** is a markdown table with one row per problem: `| # | Title | Difficulty | Skill practised |`. Titles must match the `### Problem NN:` headings exactly.
- **Self-assessment checklist** is before the solutions, so that the solutions section is the very end of the file.
- Nothing after `## Solutions and Explanations` except the 50 solutions.

### Length and economy of the problem file

Fifty problems and fifty solutions is a lot of text, so keep each piece tight:

- The header sections before `## Problem map` (objectives, concept, rules, worked examples, how to use) total at most about 1,500 words.
- A problem is about 80-170 words plus its starter code. A solution's prose (everything except the code) is about 80-180 words, with a compact dry-run table (at most about 8 rows) or a short numbered trace.
- Solution code is as short as clarity allows (usually under 40 lines including assertions). Data-structure topics may need more because each block must define its own classes.
- Never repeat the problem statement inside the solution. Do not restate the lesson.

### Difficulty bands (enforced)

| Problems | Label | What they should feel like |
|---|---|---|
| 01–20 | `Beginner` | 01–10 syntax and direct use of one idea; 11–20 variations and basic reasoning |
| 21–30 | `Basic` | combining ideas, handling edge cases |
| 31–40 | `Intermediate` | multi-step, less obvious approach, first optimization |
| 41–50 | `Medium` | challenging applications within the topic; introductory DSA-style when it fits the topic |

Raise difficulty through reasoning and combination of **this topic's** ideas, not by importing unrelated material. Never rely on a concept taught in a later topic. Read the `scope` and `avoid` fields in `curriculum.json` for your topic, and the `scope` of the topics before it, to know what the student has seen.

### Hard prerequisite rules

- Before `arrays-basics`: **no arrays, no objects, no classes** in problem signatures, starter code or solutions. Use numbers, strings and booleans. Tests are plain `assert.equal(...)` lines.
- Before `arrays-and-dynamic-arrays`: no `class` keyword (use functions and object literals). That topic includes a short class-syntax primer; classes are fine from there on.
- Built-in methods that would bypass the learning goal are not allowed in solutions. Sorting topics in Phase 6 (except `sorting-based-problem-solving`) never call `.sort()`. Search topics do not call `indexOf`/`includes`/`find` to do the searching being taught. A recursion problem is not solved with a loop.

### Distinctness

All 50 problems must teach different skills. Changing numbers or variable names is not a new problem. Mix problem kinds: implement, predict-then-implement, fix a described bug, compare two versions, count operations, optimize. Give every problem a function name that is unique within the topic. Do not copy problems that another topic's `scope` already covers. Check the neighbouring topics in `curriculum.json`.

---

## 4. The exact problem format

Use exactly this shape. Keep complete answers out of this section. Code fences are indented two spaces inside the bullets so they render under their bullet on GitHub.

````text
### Problem 01: Name the Box

- **Difficulty:** Beginner
- **Concepts:** `let`, assignment, `return`
- **Problem description:** Plain-language task. Say what the function should do and why it is useful.
- **Input:** What the function receives (names and meaning of each parameter).
- **Output:** What it must return (or what it must print, if printing is the point).
- **Constraints:** Limits and assumptions, e.g. `0 <= n <= 1000`; "the input is never empty".
- **Example:**

  ```text
  Input:  makeTotal(3, 4)
  Output: 12
  Input:  makeTotal(0, 9)
  Output: 0
  ```

- **Explanation:** Why the example gives that output, step by step.
- **Hints:**
  - **Hint 1:** A gentle nudge (what to think about).
  - **Hint 2:** A more specific direction (which tool or step).
  - **Hint 3:** The algorithmic idea or pseudocode, **without** the full implementation.
- **Starter code:**

  ```js
  function makeTotal(price, quantity) {
    // TODO: return price multiplied by quantity
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints
````

Rules:

- Provide at least **two** input/output pairs in `Example` where the topic allows it (one typical, one boundary), so a student can self-check without opening the solutions.
- The starter code must contain a `TODO`, must be syntactically valid JavaScript, and must use the same function names and parameters as the solution.
- Problems must be unambiguous. State what happens for invalid or empty input, or promise valid input in `Constraints`.

---

## 5. The exact solution format

````text
### Solution 01: Name the Box

```js
const assert = require('node:assert/strict');

function makeTotal(price, quantity) {
  const total = price * quantity;
  return total;
}

assert.equal(makeTotal(3, 4), 12);
assert.equal(makeTotal(0, 9), 0);
assert.equal(makeTotal(2.5, 2), 5); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** Plain-English explanation of the idea and why it works.

**Dry run:**

| Step | price | quantity | total |
|---|---|---|---|
| start | 3 | 4 | (not yet set) |
| after `price * quantity` | 3 | 4 | 12 |

**Time complexity:** O(1). One multiplication regardless of the numbers.

**Space complexity:** O(1) auxiliary. One extra variable.

**Edge cases:** Zero quantity returns 0; decimals work because JavaScript numbers are floating point.

**Additional test:** `makeTotal(2.5, 2)` returns `5` (also asserted in the code above).
````

Rules:

- Exactly one `### Solution NN: <same title as the problem>` for every problem, in order, `01` to `50`.
- The first `js` block is the primary solution. It must be a **complete, runnable, self-contained program**: it declares everything it uses (helper classes such as `ListNode` included), has at least three assertions (the problem's example(s), the additional test, and an edge case), runs in under 2 seconds, and exits with code 0. The validator runs **every** `js` block inside `## Solutions and Explanations` as a separate program, so each block must stand alone.
- When two approaches teach something, show the straightforward one first, then add `#### Improved approach: <name>` with its own complete tested `js` block and a **Trade-offs:** paragraph.
- The labelled lines `**Approach:**`, `**Dry run:**`, `**Time complexity:**`, `**Space complexity:**`, `**Edge cases:**`, `**Additional test:**` must all exist, spelled like that (a short parenthetical such as `**Dry run (call f(3)):**` is allowed). The dry run must trace a representative input through the actual code. Do not skip it, and make it match the code.
- State assumptions for space complexity (auxiliary space vs total space including input/output).
- Complexity lines are always present. For trivial code write the real answer (for example `O(1)`) and one sentence of reasoning.
- No placeholders anywhere (`TODO` inside a solution, `...`, `TBD`, "left as an exercise").
- Printing: keep output to one success line. When the problem's point is `console.log`, test it with the `captureLogs` helper below.

### Helpers you may paste into a solution block

```js
// Run fn and return the lines it passed to console.log, instead of printing them.
function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => lines.push(args.join(' '));
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}
```

`captureLogs` uses an array, an arrow function and `.join`, so **before the arrays and functions topics have been taught** use this array-free version, and label it in the solution as a "testing helper (treat it as a black box for now)":

```js
// Testing helper (treat it as a black box for now): runs fn and returns everything it printed.
function captureLogs(fn) {
  let captured = '';
  const originalLog = console.log;
  console.log = function (text) {
    captured = captured + text + '\n';
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return captured;
}
```

Even better in early topics: have the function **return** the string and avoid testing printed output at all, unless printing is the lesson.

Reading from standard input is never executed by the validator (stdin is closed). Write the logic as a function that takes the input text and returns the output text, and show the one-line stdin wiring only inside a non-executed `text` block.

---

## 6. Verified output (how expected outputs stay correct)

Wrong expected output teaches wrong things. So in `lesson.md` and in worked examples:

1. A `js` block that is **immediately followed** by an `output` block (only blank lines between) is a verified example. The validator runs the code and compares its printed output with the `output` block (trailing whitespace ignored).
2. Verified blocks must be self-contained, deterministic and quick. No input from stdin, no timing, no randomness, no dates.
3. A `js` block with no `output` block after it is only syntax-checked. Use this for fragments that do not print.
4. Anything that is intentionally broken (syntax errors), shows an error message or stack trace, shows pseudocode, flowcharts, shell commands or terminal sessions, uses a `text` fence (or `bash` for shell commands). Never label broken code `js`.
5. Run every example yourself before you write its expected output. Never guess an output.

Fence summary:

| Fence | Meaning | Checked how |
|---|---|---|
| `js` | valid JavaScript | syntax check; if followed by `output`, executed and compared |
| `output` | expected printed output of the `js` block above | compared |
| `text` | pseudocode, flowcharts, errors, input/output tables | not checked |
| `bash` | shell commands the student runs | not checked |

---

## 7. Safety rules for runnable code

Every `js` block that the validator may execute (examples, solutions, answer keys) must obey these rules. The validator scans for violations and refuses to run a block that breaks them.

- Standard JavaScript and Node.js only. No third-party packages.
- No `child_process`, `net`, `http`, `https`, `dgram`, `dns`, `tls`, `cluster`, `worker_threads`, `vm`, no `fetch`, no `eval`, no `new Function`.
- No file writes, deletes, renames or directory changes. (Reading a missing file to demonstrate an error is allowed.)
- No infinite loops by design; every program ends on its own.
- Deterministic: no `Date.now()`/`Math.random()` effects on results (a random pivot whose result does not depend on the randomness is allowed).
- No browser APIs (`window`, `document`, `alert`, `prompt`).

---

## 8. Teaching rules

1. **Zero knowledge.** Plain English first; terminology second. Define every term the first time it appears in that topic.
2. **Logic before code.** For each significant problem or example: what is asked → what is given → expected output → rules → how to do it by hand → algorithm steps → JavaScript → tests → can it be faster?
3. **Never** write "obviously", "this is easy", "trivial", "just do", or "simply do" without explaining the reasoning. The validator flags these phrases.
4. **Progressive hints.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode, never the finished code.
5. **Honest complexity.** Where relevant, give time and space, state assumptions, separate auxiliary space from total space, and mention that real engine performance can differ.
6. **Code style.** Modern JavaScript, semicolons, 2-space indent, `const` by default and `let` when reassigned (`var` only when the lesson is about it), strict equality, descriptive names, small functions, comments that explain *why*. No clever one-liners or unexplained tricks.
7. **Error handling.** Handle invalid input explicitly when the problem says so; otherwise state valid input in `Constraints`.
8. **Match the surrounding material.** The first completed topics are the style reference. Use similar tone, density and layout.

---

## 9. Suggested workflow for writing a topic

1. Read this guide, your topic's entry (and its neighbours) in `curriculum.json`, and one completed topic as a style reference.
2. Plan the 50 skills and the difficulty bands before writing. Make sure each problem is distinct and fits the `scope`.
3. Write `lesson.md` and `examples.js`. Run `examples.js` and verify every `output` block.
4. Write the `problems.md` header (objectives, concept, rules, worked examples, how to use, problem map), then the problems and solutions in rounds of about five. Write a chunk of problems and then the matching chunk of solutions, running the validator after each round (see below).
5. To append a chunk without rewriting the whole file, keep two temporary marker comments in the file, `<!-- INSERT-PROBLEMS -->` after the last problem and `<!-- INSERT-SOLUTIONS -->` after the last solution, and use Edit to replace a marker with the new chunk followed by the marker. Remove both markers when finished. The validator fails if a marker is left behind.
6. Run `node scripts/validate-project.js --topic <topic-folder> --run` until it reports no errors. While the file is partly written it will report missing problems; ignore only those until you reach 50.
7. Re-read your own work as a beginner would. Is every sentence clear? Does any problem need an idea that has not been taught yet? Does any solution's dry run disagree with its code?

## 10. Testing gotchas found while writing the first topics

- `assert.equal` (strict mode) compares with `Object.is`, so `-0` is **not** equal to `0`. Results such as `n * (n - 1) / 2` or negating a zero total can produce `-0`; return `0 - x` or `Math.abs(x)` where `0` is meant.
- `assert.deepEqual` ignores the insertion order of a `Map` or `Set`. Compare `[...map]` with an array when order matters.
- `'use strict'` only takes effect when it is the first statement of the block (needed to see an error from assigning to a frozen object).
- Node prints an array of more than six numbers across several lines. In a verified `output` block, print with `join` (for example `console.log(list.join(' '))`) so the output is one predictable line.
- `**Dry run (note):**` may carry a short parenthetical, including nested brackets such as `(call f(3))`.
- Early topics may not use arrays or classes: use the array-free `captureLogs` shown above.
