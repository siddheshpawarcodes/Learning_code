# Problem Statements, Pseudocode and Dry Runs: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 1**
> **Prerequisites:** [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- **Restate** a problem as given, expected, rules and constraints, and let the examples settle unclear wording.
- **Translate** pseudocode into JavaScript line by line, and spot translation slips (order, `<` versus `<=`).
- **Return a trace table** as an array of rows for loops with `if`, `break`, `continue`, nested loops and `REPEAT ... UNTIL`.
- **Predict** what a procedure prints or returns by following its steps exactly.
- Read and follow **text flowcharts**, including loop-back arrows and exits in the middle of a loop.
- **Decompose** a problem into small named functions and test each piece alone.
- Follow a described procedure (a game, a bank, a robot, a tiny machine) and **find the first step where it goes wrong**.
- Compare two tables or two versions to find the first difference, and spot repeated work.

## The concept in brief

Solving a problem is a routine: restate it (given, expected, rules, constraints), solve a small example by hand, write the steps as **pseudocode** or a **text flowchart**, translate one line at a time, then check with a **trace table** (one column per variable, one row per step). The [lesson](./lesson.md) explains each part from the beginning. In this file the trace tables are not only things you draw: many functions **return** one as an array of rows, so a test can compare it with the table you drew by hand.

## Syntax and important rules

The pseudocode in the problems uses these keywords (full table in lesson section D1):

```text
SET x TO value          x = value;                 SHOW value     console.log(value);
RETURN value            return value;              RECORD [a, b]  rows.push([a, b]);
IF / ELSE IF / ELSE     the first true test wins; indentation shows what is inside
FOR i FROM a TO b       i is a, a+1, ..., b (b included): i <= b
REPEAT n TIMES          n trips                    FOR EACH item IN list    for (const item of list)
WHILE test              check first, then run      REPEAT ... UNTIL test    run first, stop when test is TRUE
STOP THE LOOP           break;                     SKIP TO THE NEXT TRIP    continue;
```

Flowcharts use `( START )`, `[ step ]` and `< test? >` with `yes` and `no` arrows; an arrow that goes back up is a loop. A **row** is an array such as `[2, 7, 12]`, and a **trace table** is an array of rows. Each problem says exactly which columns a row has and **when** the row is recorded. Compare tables with `assert.deepEqual(actual, expected)`: `assert.equal` would compare two different arrays by identity and fail.

**Starter code and tests.** Every problem gives a function to fill in. Put `const assert = require('node:assert/strict');` at the top of your file and one `assert` line for each example. Where a problem gives you helper functions or a buggy version, the starter code is safe to run.

## Worked examples

### Worked Example 1: Postage Stamps

**Restate the task.** A letter costs 1.50 dollars for up to 20 grams, and 0.50 dollars more for every further **started** 10 grams. Write `postageCost(grams)`.

```text
Given:        grams, a whole number
Expected:     the cost in dollars, a number
Rules:        up to 20 g costs 1.50; each further started 10 g adds 0.50
Constraints:  1 <= grams <= 100
```

**Solve it by hand first.** 20 g is 1.50. 21 g has started a new 10 g, so 2.00. 30 g is still 2.00 (that block is finished, not started). 31 g starts another block: 2.50. So the cost grows by 0.50 each time the weight goes past 20, 30, 40 and so on. "Started" means a partial block counts in full.

**Plan in pseudocode.**

```text
SET cost TO 1.50
SET covered TO 20
WHILE covered < grams
    SET cost TO cost + 0.50
    SET covered TO covered + 10
RETURN cost
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function postageCost(grams) {
  let cost = 1.5;
  let covered = 20;
  while (covered < grams) {
    cost = cost + 0.5;
    covered = covered + 10;
  }
  return cost;
}

assert.equal(postageCost(20), 1.5);
assert.equal(postageCost(21), 2);
assert.equal(postageCost(31), 2.5);
assert.equal(postageCost(100), 5.5);
console.log('postageCost(31) is', postageCost(31));
```

```output
postageCost(31) is 2.5
```

**Trace of `postageCost(31)`.**

| Check | `covered` | `covered < 31`? | `cost` after | `covered` after |
|---|---|---|---|---|
| 1 | 20 | true | 2 | 30 |
| 2 | 30 | true | 2.5 | 40 |
| 3 | 40 | false | 2.5 | 40 |

**Why this shape?** The word "started" is the whole problem. The loop keeps adding blocks while the weight **covered so far** is still below the real weight, so exactly 30 g stops (30 < 30 is false) and 31 g continues. The tests sit on both sides of that boundary.

### Worked Example 2: Bouncing Ball Trace

**Restate the task.** A ball is dropped from `startHeight` centimetres. Each bounce reaches half of the previous height. The ball keeps bouncing while its height is at least 5. Write `bounceRows(startHeight)` returning the trace table with one row `[bounce, height]` per bounce, recorded **after** the bounce.

**Solve it by hand first.** From 80: bounce 1 reaches 40, bounce 2 reaches 20, bounce 3 reaches 10, bounce 4 reaches 5, bounce 5 reaches 2.5. After that the height 2.5 is under 5, so it stops. Note that a height of exactly 5 still bounces (the rule says "at least 5"). From 4 there are no bounces and no rows.

**Plan in pseudocode.**

```text
SET height TO startHeight
SET bounce TO 0
WHILE height >= 5
    SET height TO height / 2
    SET bounce TO bounce + 1
    RECORD [bounce, height]
RETURN the rows
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function bounceRows(startHeight) {
  const rows = [];
  let height = startHeight;
  let bounce = 0;
  while (height >= 5) {
    height = height / 2;
    bounce = bounce + 1;
    rows.push([bounce, height]);
  }
  return rows;
}

assert.deepEqual(bounceRows(80), [[1, 40], [2, 20], [3, 10], [4, 5], [5, 2.5]]);
assert.deepEqual(bounceRows(4), []);
assert.deepEqual(bounceRows(5), [[1, 2.5]]);
console.log(bounceRows(20).length, 'rows for a start of 20');
```

```output
3 rows for a start of 20
```

**Trace of `bounceRows(80)`.**

| Check | `height` before | `height >= 5`? | Row recorded |
|---|---|---|---|
| 1 | 80 | true | `[1, 40]` |
| 2 | 40 | true | `[2, 20]` |
| 3 | 20 | true | `[3, 10]` |
| 4 | 10 | true | `[4, 5]` |
| 5 | 5 | true | `[5, 2.5]` |
| 6 | 2.5 | false | (none) |

**Why this shape?** `RECORD` is the **last** line in the loop, so each row holds the values after that trip's changes. The failing check (row 6) records nothing: it is the reason the loop ended, not a trip.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea. Later problems combine them.
3. **For every problem:**
   - Write the four boxes (given, expected, rules, constraints) as comments before any code.
   - Work the example out **by hand**, with a trace table where a loop is involved, before you touch the keyboard.
   - Copy the starter code into a new file, add the `assert` line at the top, and write one `assert` per example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution and compare its trace table with yours.
4. **Buggy code is shown on purpose** in a few problems (19 and 31, for instance). Read it, trace it, then fix or compare it. It is safe to run.
5. **When a test fails**, do not edit at random. Print your rows in the same columns as your hand table and find the **first row that differs**.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Tip Total | Beginner | translating a sequence of `SET` lines |
| 2 | Follow the Reassignments | Beginner | tracing straight-line code as data |
| 3 | Is It a Valid Percentage | Beginner | turning a constraint into a condition |
| 4 | Read the Rule Words | Beginner | "at least", "more than" and friends as operators |
| 5 | Trace Table of a Sum Loop | Beginner | one row per trip of a `for` loop |
| 6 | Trace the Lamp Oil | Beginner | one row per check, including the failing one |
| 7 | Indentation Is Meaning | Beginner | predicting output: inside or after a loop |
| 8 | Which Branch Ran | Beginner | predicting output: first true test wins |
| 9 | Shipping Flowchart | Beginner | a flowchart with two decisions to code |
| 10 | Days to Finish the Book | Beginner | a flowchart with a loop-back arrow to code |
| 11 | Arrow Join | Beginner | `FOR EACH` with a first-item exception |
| 12 | Trace Until the First Multiple | Beginner | `STOP THE LOOP` in a trace |
| 13 | Trace With Skipping | Beginner | `SKIP TO THE NEXT TRIP` and where `RECORD` sits |
| 14 | Trace Two Boxes in Order | Beginner | two variables whose update order matters |
| 15 | Trace Over an Array | Beginner | positions, items and a first item with no neighbour |
| 16 | Trace Building a Text | Beginner | an accumulator of text across a trace |
| 17 | Helpers in Order | Beginner | pseudocode that calls helper functions |
| 18 | Let the Examples Decide | Beginner | settling ambiguous wording with examples |
| 19 | Fix the Translation Order | Beginner | a translation that uses a box too early |
| 20 | Which Rules Are Broken | Beginner | constraints as a checked list |
| 21 | Trace a Nested Loop | Basic | one row per run of the inner body |
| 22 | Audit a Trace Table | Basic | finding the first wrong row of a claimed table |
| 23 | Repeat Until | Basic | a check made after the body |
| 24 | Receipt From Small Functions | Basic | decomposition into rule helpers |
| 25 | Overlapping Ticket Rules | Basic | rules that overlap and need a precedence |
| 26 | Trace a Branch in a Loop | Basic | recording which branch ran each trip |
| 27 | Pack Into Boxes | Basic | choosing the shape of the expected output |
| 28 | Read a Trace Table Aloud | Basic | turning rows back into sentences |
| 29 | Work Backwards | Basic | undoing the steps of a procedure in reverse |
| 30 | Minutes Until Full | Basic | a rule that finds an impossible case |
| 31 | Where Do Two Versions Differ | Intermediate | comparing two translations of one plan |
| 32 | Is It a Valid Clock Time | Intermediate | refining a plan into ordered checks |
| 33 | Count the Inner Runs | Intermediate | counting the work of nested loops |
| 34 | Slow and Fast Running Totals | Intermediate | removing repeated work found in a trace |
| 35 | Trace a Robot | Intermediate | a multi-column trace from commands |
| 36 | First Step Off the Grid | Intermediate | finding the step where a procedure goes wrong |
| 37 | Bank Statement Simulation | Intermediate | simulating rules that can refuse a step |
| 38 | Walk a Flowchart | Intermediate | following a flowchart stored as data |
| 39 | First to Reach the Target | Intermediate | a turn-by-turn simulation with a winner |
| 40 | Temperature Report Pipeline | Intermediate | decomposing into parse, compute and format |
| 41 | Run a Mini Program | Medium | simulating a tiny machine with a loop |
| 42 | Does the Mini Program Halt | Medium | a step budget that detects an endless loop |
| 43 | Evolve the Cells | Medium | updating every item from the old values |
| 44 | Round-Robin Finish Order | Medium | a simulation with several changing lists |
| 45 | Reproduce the Trace | Medium | inferring a procedure from its trace table |
| 46 | Arrival Time | Medium | carrying minutes into hours and days |
| 47 | Guessing Game Flowchart | Medium | a flowchart with a loop, nested decisions and an early exit |
| 48 | Halve or Subtract Trace | Medium | a loop with a branch and an unknown length |
| 49 | Bus Route Simulation | Medium | a capacity rule and a multi-column trace |
| 50 | To-Do Session | Medium | simulating a command session with state |

## Problems

### Problem 01: Tip Total

- **Difficulty:** Beginner
- **Concepts:** pseudocode to JavaScript, `SET`, `RETURN`, order of lines
- **Problem description:** A restaurant app plans its bill in pseudocode. Translate it into the JavaScript function `tipTotal`, one line for each pseudocode line. Each `SET` line stores a value in a box, and `RETURN` hands the answer back. Keep the lines in the same order: the second `SET` uses the box created by the first.

  ```text
  FUNCTION tipTotal(bill, tipPercent)
      SET tip TO bill * tipPercent / 100
      SET total TO bill + tip
      RETURN total
  ```

- **Input:** `bill`, the price in dollars; `tipPercent`, a percentage such as `15`.
- **Output:** the bill plus the tip.
- **Constraints:** `0 <= bill <= 1000` and `0 <= tipPercent <= 100`. The examples give exact results.
- **Example:**

  ```text
  Input:  tipTotal(80, 15)
  Output: 92
  Input:  tipTotal(0, 20)
  Output: 0
  ```

- **Explanation:** For `tipTotal(80, 15)` the first line gives `tip = 80 * 15 / 100 = 12`, and the second gives `total = 80 + 12 = 92`. With a bill of 0 the tip is 0 as well.
- **Hints:**
  - **Hint 1:** Each pseudocode line becomes one JavaScript line. Which lines create a new box?
  - **Hint 2:** No box is changed after it is set, so `const` is fine for both.
  - **Hint 3:** `tip` first, then `total` from `bill` and `tip`, then `return total`.
- **Starter code:**

  ```js
  function tipTotal(bill, tipPercent) {
    // TODO: translate the three pseudocode lines, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Follow the Reassignments

- **Difficulty:** Beginner
- **Concepts:** trace table as data, reassignment, right side first
- **Problem description:** The pseudocode below changes one box, `x`, four times. Write `traceReassign` so that it returns an array of four numbers: the value `x` holds after each of the four `SET` lines, in order. This is the smallest kind of trace table, one value per line of code.

  ```text
  SET x TO start
  SET x TO x * 2
  SET x TO x + 3
  SET x TO x * 2
  ```

- **Input:** `start`, a whole number.
- **Output:** an array of four numbers.
- **Constraints:** `-100 <= start <= 100`.
- **Example:**

  ```text
  Input:  traceReassign(4)
  Output: [4, 8, 11, 22]
  Input:  traceReassign(0)
  Output: [0, 0, 3, 6]
  ```

- **Explanation:** For `start = 4`: `x` is 4, then `4 * 2 = 8`, then `8 + 3 = 11`, then `11 * 2 = 22`. The last line doubles the whole 11, so the answer is not `4 * 2 + 3 * 2`. Each line works out its right side using what `x` holds **right now**.
- **Hints:**
  - **Hint 1:** Make an empty array first. After every line, write down what `x` holds.
  - **Hint 2:** `x` changes, so it needs `let`. Add it to the array with `push` after each of the four lines.
  - **Hint 3:** Start `x` at `start` and push it. For each of the three remaining lines, apply it to `x` and push `x` again. Return the array.
- **Starter code:**

  ```js
  function traceReassign(start) {
    // TODO: record x after each of the four SET lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Is It a Valid Percentage

- **Difficulty:** Beginner
- **Concepts:** constraints as code, boundaries, `&&`, remainder
- **Problem description:** A discount form accepts a percentage only if it is a **whole number from 0 to 100, both ends included**. Write `isValidPercentage` so that it returns `true` when `value` meets that constraint and `false` otherwise. Turning a constraint into code is restating in reverse: each phrase becomes one small test. "Whole number" means the number has no decimal part, and `value % 1 === 0` checks exactly that.
- **Input:** `value`, a number (never `NaN`).
- **Output:** `true` or `false`.
- **Constraints:** `value` may be negative or have decimals.
- **Example:**

  ```text
  Input:  isValidPercentage(50)
  Output: true
  Input:  isValidPercentage(100)
  Output: true
  Input:  isValidPercentage(12.5)
  Output: false
  Input:  isValidPercentage(101)
  Output: false
  ```

- **Explanation:** 50 is whole and inside the range. 100 is the upper end, and "both ends included" lets it pass. 12.5 is inside the range but has a decimal part (`12.5 % 1` is `0.5`). 101 is whole but too big.
- **Hints:**
  - **Hint 1:** Split the sentence into three small tests: whole, at least 0, at most 100.
  - **Hint 2:** "At least 0" is `value >= 0`. "At most 100" is `value <= 100`.
  - **Hint 3:** All three tests must be true at once, so join them with `&&`.
- **Starter code:**

  ```js
  function isValidPercentage(value) {
    // TODO: return true only for whole numbers from 0 to 100 (both included)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Read the Rule Words

- **Difficulty:** Beginner
- **Concepts:** comparison words, `>=`, `>`, `<=`, `<`, `===`
- **Problem description:** Rules arrive as English. Write `phraseHolds(value, phrase, limit)`, which says whether "`value` is `phrase` `limit`" is true. There are five phrases: `'at least'` (`>=`), `'more than'` (`>`), `'at most'` (`<=`), `'fewer than'` (`<`) and `'exactly'` (`===`). The skill is reading the boundary correctly: some phrases include the limit itself and some do not.
- **Input:** `value`, a number; `phrase`, one of the five strings above; `limit`, a number.
- **Output:** `true` or `false`.
- **Constraints:** `phrase` is always one of the five, spelled as shown.
- **Example:**

  ```text
  Input:  phraseHolds(18, 'at least', 18)
  Output: true
  Input:  phraseHolds(18, 'more than', 18)
  Output: false
  Input:  phraseHolds(5, 'fewer than', 5)
  Output: false
  Input:  phraseHolds(5, 'at most', 5)
  Output: true
  ```

- **Explanation:** When the two numbers are equal, only the phrases that include the limit hold: "at least 18" and "at most 5" are true, while "more than 18" and "fewer than 5" are false.
- **Hints:**
  - **Hint 1:** Decide for each phrase whether the limit itself counts.
  - **Hint 2:** Compare the `phrase` text with `===` to choose which comparison to make.
  - **Hint 3:** One `if` per phrase, each returning its own comparison; the last remaining phrase is `'exactly'`.
- **Starter code:**

  ```js
  function phraseHolds(value, phrase, limit) {
    // TODO: return the comparison that the phrase describes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Trace Table of a Sum Loop

- **Difficulty:** Beginner
- **Concepts:** trace table as data, `for` loop, `RECORD`
- **Problem description:** Write `traceSumRows(n)`, which returns the trace table of the loop below as an array of rows. One row `[i, total]` is recorded at the end of each trip, after `total` has changed. A loop that makes no trips gives an empty table.

  ```text
  SET total TO 0
  FOR i FROM 1 TO n
      SET total TO total + i
      RECORD [i, total]
  ```

- **Input:** `n`, a whole number.
- **Output:** an array with one `[i, total]` row for each trip (empty if there are none).
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  traceSumRows(4)
  Output: [[1, 1], [2, 3], [3, 6], [4, 10]]
  Input:  traceSumRows(0)
  Output: []
  ```

- **Explanation:** Trip 1 adds 1, so `total` is 1 and the row is `[1, 1]`. Trip 2 adds 2: `[2, 3]`. Trip 3: `[3, 6]`. Trip 4: `[4, 10]`. For `n = 0` the first check `1 <= 0` fails, so nothing is recorded.
- **Hints:**
  - **Hint 1:** Create the empty table and `total` before the loop.
  - **Hint 2:** "FROM 1 TO n" includes `n`, so the loop condition is `i <= n`.
  - **Hint 3:** In the loop body: add `i` to `total`, then `rows.push([i, total])`. Return `rows` after the loop.
- **Starter code:**

  ```js
  function traceSumRows(n) {
    // TODO: return the trace table as an array of [i, total] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Trace the Lamp Oil

- **Difficulty:** Beginner
- **Concepts:** trace table as data, `while`, the failing check
- **Problem description:** An oil lamp starts with `start` units of oil. The pseudocode below burns 15 units each hour, and the lamp goes out when the oil level is 0 or less. Write `traceLampChecks(start)`, which returns one row `[check, level, keepGoing]` for **every check of the `WHILE` test**, including the last one that fails. `check` counts from 1, `level` is the oil level at the moment of the check, and `keepGoing` is `true` or `false`, the answer to the test.

  ```text
  SET level TO start
  WHILE level > 0
      SET level TO level - 15
  ```

- **Input:** `start`, a whole number.
- **Output:** an array of `[check, level, keepGoing]` rows.
- **Constraints:** `0 <= start <= 500`.
- **Example:**

  ```text
  Input:  traceLampChecks(40)
  Output: [[1, 40, true], [2, 25, true], [3, 10, true], [4, -5, false]]
  Input:  traceLampChecks(0)
  Output: [[1, 0, false]]
  ```

- **Explanation:** Check 1: `40 > 0` is true, so the body runs and the level becomes 25. Check 2: `25 > 0`, level 10. Check 3: `10 > 0`, level -5. Check 4: `-5 > 0` is false, so the loop ends. The oil level can end below zero because the test is made only **before** each hour. For `start = 0` the very first check fails.
- **Hints:**
  - **Hint 1:** There is always one more check than there are trips. Which row has no trip after it?
  - **Hint 2:** Inside the loop, record the row **before** the body changes `level`, with `true`.
  - **Hint 3:** After the loop ends, record one last row with `false` and the check number the loop reached.
- **Starter code:**

  ```js
  function traceLampChecks(start) {
    // TODO: one [check, level, keepGoing] row per check, including the failing one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Indentation Is Meaning

- **Difficulty:** Beginner
- **Concepts:** predicting output, indentation, inside versus after a loop, `SHOW`
- **Problem description:** In pseudocode, indentation says which lines repeat. Write `printedByLoop(n)`, which returns an array of everything this procedure would `SHOW`, in order. Numbers stay numbers and text stays text. Collect the values in an array instead of printing, so that the result can be tested.

  ```text
  SHOW "Counting"
  FOR i FROM 1 TO n
      SHOW i
      SHOW "tick"
  SHOW "Done"
  ```

- **Input:** `n`, a whole number.
- **Output:** an array of the shown values.
- **Constraints:** `0 <= n <= 50`.
- **Example:**

  ```text
  Input:  printedByLoop(2)
  Output: ['Counting', 1, 'tick', 2, 'tick', 'Done']
  Input:  printedByLoop(0)
  Output: ['Counting', 'Done']
  ```

- **Explanation:** `SHOW "Counting"` and `SHOW "Done"` are not indented, so each happens once. The two indented lines belong to the loop and run once per trip: `1, tick` then `2, tick`. For `n = 0` the loop makes no trips, but the two unindented lines still run.
- **Hints:**
  - **Hint 1:** Which lines are indented under the `FOR`? Only those repeat.
  - **Hint 2:** Add `'Counting'` to the array before the loop and `'Done'` after it.
  - **Hint 3:** Loop `i` from 1 to `n`; push `i`, then push `'tick'`.
- **Starter code:**

  ```js
  function printedByLoop(n) {
    // TODO: return the list of values the pseudocode would SHOW
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Which Branch Ran

- **Difficulty:** Beginner
- **Concepts:** predicting output, `IF` / `ELSE IF` / `ELSE`, first true test wins
- **Problem description:** Write `printedByBranch(score)`, which returns an array of the texts this procedure would `SHOW`, in order. An `IF` chain runs **only the first branch whose test is true**, even when later tests would also be true. The unindented line after the chain always runs.

  ```text
  SHOW "Result:"
  IF score >= 90
      SHOW "excellent"
  ELSE IF score >= 60
      SHOW "pass"
  ELSE
      SHOW "retry"
  SHOW "Thanks"
  ```

- **Input:** `score`, a whole number.
- **Output:** an array of strings.
- **Constraints:** `0 <= score <= 100`.
- **Example:**

  ```text
  Input:  printedByBranch(95)
  Output: ['Result:', 'excellent', 'Thanks']
  Input:  printedByBranch(60)
  Output: ['Result:', 'pass', 'Thanks']
  Input:  printedByBranch(59)
  Output: ['Result:', 'retry', 'Thanks']
  ```

- **Explanation:** A score of 95 satisfies both `>= 90` and `>= 60`, but the chain stops at the first true test, so only `excellent` is shown. A score of exactly 60 fails the first test and meets the second. A score of 59 fails both and reaches `ELSE`. All three print `Result:` first and `Thanks` last.
- **Hints:**
  - **Hint 1:** Which lines run every time, whatever the score?
  - **Hint 2:** Push `'Result:'`, then one `if` / `else if` / `else` chain that pushes exactly one word, then push `'Thanks'`.
  - **Hint 3:** The order of the tests matters: check the highest score first.
- **Starter code:**

  ```js
  function printedByBranch(score) {
    // TODO: return the list of texts the pseudocode would SHOW
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Shipping Flowchart

- **Difficulty:** Beginner
- **Concepts:** text flowchart, decision diamonds, `if` / `else`
- **Problem description:** A shop draws its shipping fee as a flowchart. Translate it into `shippingFee(weight)`. Put a finger on `( START )` and follow the arrows: each `< test? >` diamond is an `if`, the `yes` arrow leads to the box that runs when the test is true, and the `no` arrow goes on to the next question. All three paths meet at `[ RETURN fee ]`.

  ```text
         ( START )
             |
             v
     < weight <= 1 ? >--yes--> [ fee = 5 ]--+
             | no                           |
             v                              |
     < weight <= 5 ? >--yes--> [ fee = 8 ]--+
             | no                           |
             v                              |
          [ fee = 12 ]----------------------+
                                            |
                                            v
                                     [ RETURN fee ] --> ( END )
  ```

- **Input:** `weight`, the parcel weight in kilograms.
- **Output:** the fee, a number.
- **Constraints:** `weight > 0`; decimals are allowed.
- **Example:**

  ```text
  Input:  shippingFee(0.5)
  Output: 5
  Input:  shippingFee(5)
  Output: 8
  Input:  shippingFee(5.5)
  Output: 12
  ```

- **Explanation:** For 0.5 the first question `weight <= 1` is yes, so the fee is 5 and the path jumps to the return. For 5, the first answer is no and the second `5 <= 5` is yes (the boundary counts), so 8. For 5.5 both answers are no and the path falls to `fee = 12`.
- **Hints:**
  - **Hint 1:** How many diamonds are there, and which `if` does each one become?
  - **Hint 2:** The box on a `yes` arrow is the body of that `if`. The path that follows `no` twice is the final `else`.
  - **Hint 3:** Make the box `fee` first, then one `if` / `else if` / `else` chain in which each branch sets `fee`, then return `fee`.
- **Starter code:**

  ```js
  function shippingFee(weight) {
    // TODO: follow the flowchart and return the fee
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Days to Finish the Book

- **Difficulty:** Beginner
- **Concepts:** text flowchart, loop-back arrow, `while`
- **Problem description:** A reader reads `pagesPerDay` pages every day. Translate the flowchart into `daysToFinishBook(totalPages, pagesPerDay)`, which returns how many days it takes to read at least `totalPages` pages. The arrow that returns to the question is the loop: the question is asked first, and again after every day.

  ```text
                   ( START )
                       |
                       v
          [ pagesRead = 0, days = 0 ]
                       |
                       v
     +-->< pagesRead < totalPages ? >--no--> [ RETURN days ] --> ( END )
     |                 | yes
     |                 v
     |  [ pagesRead = pagesRead + pagesPerDay ]
     |                 |
     |                 v
     |  [ days = days + 1 ]
     |                 |
     +-----------------+
  ```

- **Input:** `totalPages`, the length of the book; `pagesPerDay`, the pages read each day.
- **Output:** the number of days, a whole number.
- **Constraints:** `0 <= totalPages <= 10000` and `1 <= pagesPerDay <= 500`.
- **Example:**

  ```text
  Input:  daysToFinishBook(100, 30)
  Output: 4
  Input:  daysToFinishBook(90, 30)
  Output: 3
  Input:  daysToFinishBook(0, 10)
  Output: 0
  ```

- **Explanation:** For 100 pages at 30 a day: after 3 days 90 pages are read, which is still below 100, so a fourth day is needed. For 90 pages the question `90 < 90` is no after 3 days, so the loop stops. For an empty book the first question already fails: 0 days.
- **Hints:**
  - **Hint 1:** Which box is the question that the back arrow returns to?
  - **Hint 2:** The two boxes between the `yes` arrow and the back arrow are the body, in that order.
  - **Hint 3:** Set `pagesRead` and `days` to 0, then `while (pagesRead < totalPages)` with the two updates inside, then `return days`.
- **Starter code:**

  ```js
  function daysToFinishBook(totalPages, pagesPerDay) {
    // TODO: follow the flowchart, with the question as the loop condition
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Arrow Join

- **Difficulty:** Beginner
- **Concepts:** translating `FOR`, a first-item exception, building text
- **Problem description:** Translate the pseudocode into `arrowJoin(words)`, which joins the words with `' -> '` **between** them. Do not use the `join` method: the point is the `IF`. The arrow is added before every word except the first, which stops a stray arrow at the start or the end. In JavaScript, `FROM 0 TO (number of words) - 1` is the loop `position < words.length`.

  ```text
  SET result TO ""
  FOR position FROM 0 TO (number of words) - 1
      IF position is not 0
          SET result TO result + " -> "
      SET result TO result + words[position]
  RETURN result
  ```

- **Input:** `words`, an array of strings.
- **Output:** one string.
- **Constraints:** `0 <= words.length <= 100`.
- **Example:**

  ```text
  Input:  arrowJoin(['a', 'b', 'c'])
  Output: 'a -> b -> c'
  Input:  arrowJoin(['solo'])
  Output: 'solo'
  Input:  arrowJoin([])
  Output: ''
  ```

- **Explanation:** The first word is added with no arrow. Every later word is added after `' -> '`. With one word the `IF` never fires, and with no words the loop never runs, so `result` stays `''`.
- **Hints:**
  - **Hint 1:** What does `position` tell you that a `for...of` loop would hide?
  - **Hint 2:** The loop runs while `position < words.length`. The text starts as `''`.
  - **Hint 3:** In each trip, if `position !== 0` add the arrow; then add `words[position]`.
- **Starter code:**

  ```js
  function arrowJoin(words) {
    // TODO: translate the pseudocode (do not use the join method)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Trace Until the First Multiple

- **Difficulty:** Beginner
- **Concepts:** trace table as data, `STOP THE LOOP`, early exit
- **Problem description:** Write `traceToFirstMultiple(start, divisor)`, which returns the trace table of the loop below, one row `[i, isMultiple]` per trip. The row is recorded **before** the `IF`, so the trip that finds the multiple still leaves its row, and then the loop stops. A number `i` is a multiple of `divisor` when `i % divisor === 0`.

  ```text
  FOR i FROM start TO 1000
      SET isMultiple TO (i is a multiple of divisor)
      RECORD [i, isMultiple]
      IF isMultiple
          STOP THE LOOP
  ```

- **Input:** `start` and `divisor`, whole numbers.
- **Output:** an array of `[i, isMultiple]` rows, the last row having `true`.
- **Constraints:** `1 <= start <= 900` and `1 <= divisor <= 100`, so a multiple always appears before the loop reaches 1000.
- **Example:**

  ```text
  Input:  traceToFirstMultiple(7, 5)
  Output: [[7, false], [8, false], [9, false], [10, true]]
  Input:  traceToFirstMultiple(10, 5)
  Output: [[10, true]]
  ```

- **Explanation:** 7, 8 and 9 are not multiples of 5, so each leaves a row with `false`. 10 is, so its row has `true` and the loop stops. Starting on a multiple (10) gives one row.
- **Hints:**
  - **Hint 1:** In which order do `RECORD` and the `IF` appear? That decides whether the last row exists.
  - **Hint 2:** `STOP THE LOOP` is `break;`.
  - **Hint 3:** Compute `isMultiple`, push the row, then `if (isMultiple) { break; }`.
- **Starter code:**

  ```js
  function traceToFirstMultiple(start, divisor) {
    // TODO: return the rows, stopping after the first multiple
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Trace With Skipping

- **Difficulty:** Beginner
- **Concepts:** `SKIP TO THE NEXT TRIP`, `continue`, where `RECORD` sits
- **Problem description:** Write `traceSkipThrees(limit)`, which returns the trace table `[i, total]` of the loop below. When a trip reaches `SKIP TO THE NEXT TRIP`, it jumps straight to the next number, so the lines after it, including `RECORD`, do not run for that trip. A skipped number leaves no row.

  ```text
  SET total TO 0
  FOR i FROM 1 TO limit
      IF i is a multiple of 3
          SKIP TO THE NEXT TRIP
      SET total TO total + i
      RECORD [i, total]
  ```

- **Input:** `limit`, a whole number.
- **Output:** an array of `[i, total]` rows, one for each number that was not skipped.
- **Constraints:** `0 <= limit <= 100`.
- **Example:**

  ```text
  Input:  traceSkipThrees(7)
  Output: [[1, 1], [2, 3], [4, 7], [5, 12], [7, 19]]
  Input:  traceSkipThrees(2)
  Output: [[1, 1], [2, 3]]
  ```

- **Explanation:** Numbers 3 and 6 are multiples of 3, so those trips are skipped: no addition and no row. The total stays 3 through trip 3 and jumps to 7 at trip 4, then 12, then (6 skipped) 19 at trip 7.
- **Hints:**
  - **Hint 1:** Which lines come after the `SKIP` line? They are the ones a skipped trip does not run.
  - **Hint 2:** `SKIP TO THE NEXT TRIP` is `continue;`. A `for` loop still counts up after a `continue`.
  - **Hint 3:** `if (i % 3 === 0) { continue; }` first, then add to `total`, then push the row.
- **Starter code:**

  ```js
  function traceSkipThrees(limit) {
    // TODO: return the rows; skipped numbers leave no row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Trace Two Boxes in Order

- **Difficulty:** Beginner
- **Concepts:** two variables, order of updates, trace table
- **Problem description:** A cyclist rolls to a stop. Write `traceMotion(steps)`, which returns the trace table `[step, position, speed]` of the loop below, recorded after both changes in a step. The order of the two `SET` lines matters: the position moves by the speed the cyclist had at the **start** of the step, and only then does the speed drop.

  ```text
  SET position TO 0
  SET speed TO 5
  FOR step FROM 1 TO steps
      SET position TO position + speed
      SET speed TO speed - 1
      RECORD [step, position, speed]
  ```

- **Input:** `steps`, a whole number.
- **Output:** an array of `[step, position, speed]` rows.
- **Constraints:** `0 <= steps <= 50`.
- **Example:**

  ```text
  Input:  traceMotion(4)
  Output: [[1, 5, 4], [2, 9, 3], [3, 12, 2], [4, 14, 1]]
  Input:  traceMotion(0)
  Output: []
  ```

- **Explanation:** Step 1: position `0 + 5 = 5`, then speed `5 - 1 = 4`. Step 2 uses the speed 4: position `5 + 4 = 9`, speed 3. If the two `SET` lines were swapped, step 1 would add 4 instead of 5 and every row would be off.
- **Hints:**
  - **Hint 1:** Write the two starting values first. Which line runs first inside the loop?
  - **Hint 2:** Do not create a row until both lines have run.
  - **Hint 3:** Update `position`, then `speed`, then `rows.push([step, position, speed])`.
- **Starter code:**

  ```js
  function traceMotion(steps) {
    // TODO: return the [step, position, speed] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Trace Over an Array

- **Difficulty:** Beginner
- **Concepts:** loop over positions, array items, a first item with no neighbour
- **Problem description:** Write `traceRises(numbers)`, which returns one row `[position, item, isHigher]` per item, following the pseudocode. `isHigher` says whether the item is bigger than the item just before it. The first item has nothing before it, so its answer is `false`. Two equal neighbours are not "higher".

  ```text
  FOR position FROM 0 TO (number of items) - 1
      SET item TO numbers[position]
      IF position is 0
          SET isHigher TO false
      ELSE
          SET isHigher TO item > numbers[position - 1]
      RECORD [position, item, isHigher]
  ```

- **Input:** `numbers`, an array of numbers.
- **Output:** an array of `[position, item, isHigher]` rows.
- **Constraints:** `0 <= numbers.length <= 100`.
- **Example:**

  ```text
  Input:  traceRises([3, 5, 4, 8])
  Output: [[0, 3, false], [1, 5, true], [2, 4, false], [3, 8, true]]
  Input:  traceRises([2, 2])
  Output: [[0, 2, false], [1, 2, false]]
  Input:  traceRises([])
  Output: []
  ```

- **Explanation:** Position 0 is always `false`. Position 1: `5 > 3` true. Position 2: `4 > 5` false. Position 3: `8 > 4` true. For `[2, 2]` the second item is equal to the first, not bigger.
- **Hints:**
  - **Hint 1:** Why would `numbers[position - 1]` fail at position 0? What does `numbers[-1]` give?
  - **Hint 2:** Handle position 0 separately, like the `IF` in the pseudocode.
  - **Hint 3:** Loop with an index; set `isHigher` by an `if` / `else`; push the three-value row.
- **Starter code:**

  ```js
  function traceRises(numbers) {
    // TODO: return one [position, item, isHigher] row per item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Trace Building a Text

- **Difficulty:** Beginner
- **Concepts:** trace table with a text box, strings, building at the front
- **Problem description:** Write `traceBuildReversed(text)`, which returns the trace table of the loop below, one row `[index, character, built]` per trip. Each trip puts the new character at the **front** of `built`, not at the end, so the text grows backwards. The row shows the value of `built` after that trip.

  ```text
  SET built TO ""
  FOR index FROM 0 TO (length of text) - 1
      SET character TO text[index]
      SET built TO character + built
      RECORD [index, character, built]
  ```

- **Input:** `text`, a string.
- **Output:** an array of `[index, character, built]` rows. `built` in the last row is `text` reversed.
- **Constraints:** `0 <= text.length <= 50`.
- **Example:**

  ```text
  Input:  traceBuildReversed('abc')
  Output: [[0, 'a', 'a'], [1, 'b', 'ba'], [2, 'c', 'cba']]
  Input:  traceBuildReversed('x')
  Output: [[0, 'x', 'x']]
  Input:  traceBuildReversed('')
  Output: []
  ```

- **Explanation:** Trip 0 puts `'a'` in front of the empty text: `'a'`. Trip 1 puts `'b'` in front of `'a'`: `'ba'`. Trip 2 puts `'c'` in front of `'ba'`: `'cba'`. An empty text makes no trips.
- **Hints:**
  - **Hint 1:** Which side of `built` does the new character go on?
  - **Hint 2:** `character + built` joins the new character first.
  - **Hint 3:** In each trip: read the character, update `built`, then push the three values.
- **Starter code:**

  ```js
  function traceBuildReversed(text) {
    // TODO: return the [index, character, built] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Helpers in Order

- **Difficulty:** Beginner
- **Concepts:** pseudocode that calls helper functions, order of calls
- **Problem description:** An online shop applies a coupon first and adds delivery second. The two helper functions are already written in the starter code: `applyCoupon(price)` takes 10 dollars off but never goes below 0, and `addDelivery(price)` adds 4 dollars. Write `finalCharge(price)` by following the pseudocode. The order matters: because the coupon cannot take the price below zero, swapping the two steps changes the answer for small prices.

  ```text
  FUNCTION finalCharge(price)
      SET afterCoupon TO applyCoupon(price)
      SET withDelivery TO addDelivery(afterCoupon)
      RETURN withDelivery
  ```

- **Input:** `price`, a whole number of dollars.
- **Output:** the amount to pay, after the coupon and the delivery.
- **Constraints:** `0 <= price <= 1000`.
- **Example:**

  ```text
  Input:  finalCharge(30)
  Output: 24
  Input:  finalCharge(6)
  Output: 4
  ```

- **Explanation:** 30 becomes 20 after the coupon and 24 after delivery. For 6, the coupon would take off 10, but the price stops at 0; then delivery adds 4, so the customer pays 4. In the other order, 6 + 4 = 10, and the coupon would then make it 0.
- **Hints:**
  - **Hint 1:** Each `SET` line calls one helper. What does each helper receive?
  - **Hint 2:** The second call uses the **result** of the first, not the original `price`.
  - **Hint 3:** Call `applyCoupon` with `price` and keep the result. Call `addDelivery` with that result, keep it, and return it.
- **Starter code:**

  ```js
  function applyCoupon(price) {
    if (price < 10) {
      return 0;
    }
    return price - 10;
  }

  function addDelivery(price) {
    return price + 4;
  }

  function finalCharge(price) {
    // TODO: call the two helpers in the order the pseudocode shows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Let the Examples Decide

- **Difficulty:** Beginner
- **Concepts:** ambiguous wording, examples as part of the problem, boundaries
- **Problem description:** A shop's notice says: "Orders **between** 100 and 200 dollars get a discount." Does an order of exactly 100 qualify? What about exactly 200? The wording does not say, but the shop's own list of examples (below) does. Work out which end of the range is included and which is not, then write `qualifiesForDiscount(orderTotal)`. When wording and examples agree, you are done; when the wording is unclear, the examples are the rule.
- **Input:** `orderTotal`, the order total in dollars (it may have cents).
- **Output:** `true` if the order gets the discount, otherwise `false`.
- **Constraints:** `0 <= orderTotal <= 1000`.
- **Example:**

  ```text
  Input:  qualifiesForDiscount(99.99)
  Output: false
  Input:  qualifiesForDiscount(100)
  Output: true
  Input:  qualifiesForDiscount(199.99)
  Output: true
  Input:  qualifiesForDiscount(200)
  Output: false
  ```

- **Explanation:** The example for 100 is `true`, so the lower end counts. The example for 200 is `false`, so the upper end does not. The rule is `100 <= orderTotal < 200`. A reading of "between" that includes both ends would contradict the last example.
- **Hints:**
  - **Hint 1:** Look at the two boundary examples, 100 and 200. What does each one say?
  - **Hint 2:** Included means `>=` or `<=`; excluded means `>` or `<`.
  - **Hint 3:** Lower end included: `>= 100`. Upper end excluded: `< 200`. Both must hold, so use `&&`.
- **Starter code:**

  ```js
  function qualifiesForDiscount(orderTotal) {
    // TODO: return true when the examples say the order qualifies
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Translation Order

- **Difficulty:** Beginner
- **Concepts:** translating lines in order, reading an error message
- **Problem description:** The pseudocode below works out a price after a 10 percent discount. A student translated it, but calling `discountedPrice(20, 3)` stops with `ReferenceError: Cannot access 'subtotal' before initialization`. The starter code is the student's version, and it is safe to run (it only fails when the function is called). Read the error from the top, compare the order of the lines with the pseudocode, and fix the function.

  ```text
  SET subtotal TO price * quantity
  SET discount TO subtotal * 10 / 100
  RETURN subtotal - discount
  ```

- **Input:** `price`, the price of one item; `quantity`, how many items.
- **Output:** the subtotal minus 10 percent of the subtotal.
- **Constraints:** `0 <= price <= 1000` and `0 <= quantity <= 100`; the examples give exact results.
- **Example:**

  ```text
  Input:  discountedPrice(20, 3)
  Output: 54
  Input:  discountedPrice(5, 0)
  Output: 0
  Input:  discountedPrice(100, 1)
  Output: 90
  ```

- **Explanation:** The subtotal is `20 * 3 = 60`, the discount is `60 * 10 / 100 = 6`, and the result is `60 - 6 = 54`. In the student's code the first line reads `subtotal` before the line that creates it, which is exactly what the error message says.
- **Hints:**
  - **Hint 1:** Which box does the error name, and which line creates it?
  - **Hint 2:** A box must be set before any line reads it. What order does the pseudocode use?
  - **Hint 3:** Swap the two `const` lines. The `return` line stays where it is.
- **Starter code:**

  ```js
  function discountedPrice(price, quantity) {
    // TODO: fix the order of the lines so that it matches the pseudocode
    const discount = subtotal * 10 / 100;
    const subtotal = price * quantity;
    return subtotal - discount;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Which Rules Are Broken

- **Difficulty:** Beginner
- **Concepts:** constraints as a checked list, independent tests
- **Problem description:** A signup form has four numbered rules: (1) the username must not be empty; (2) the username must have at most 12 characters; (3) the age must be a whole number; (4) the age must be from 13 to 120, both ends included. Write `brokenSignupRules(username, age)`, which returns an array with the **numbers** of the broken rules in increasing order, or an empty array when every rule holds. The rules are checked independently, because one input can break several at once.
- **Input:** `username`, a string; `age`, a number (never `NaN`).
- **Output:** an array of rule numbers.
- **Constraints:** none beyond the types above; the age may be negative or have decimals.
- **Example:**

  ```text
  Input:  brokenSignupRules('maya', 25)
  Output: []
  Input:  brokenSignupRules('', 10)
  Output: [1, 4]
  Input:  brokenSignupRules('abcdefghijklm', 12.5)
  Output: [2, 3, 4]
  ```

- **Explanation:** `'maya'` and 25 break nothing. The empty username breaks rule 1, and age 10 is under 13, so rule 4: `[1, 4]`. The username `'abcdefghijklm'` has 13 characters (rule 2), and the age 12.5 is not whole (rule 3) and is under 13 (rule 4).
- **Hints:**
  - **Hint 1:** Write each rule as a test that is `true` when the rule is **broken**.
  - **Hint 2:** Use four separate `if` statements, not `else if`: several rules may fail together.
  - **Hint 3:** Check the rules in order 1, 2, 3, 4 and push each broken number onto the array.
- **Starter code:**

  ```js
  function brokenSignupRules(username, age) {
    // TODO: return the numbers of the broken rules, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Trace a Nested Loop

- **Difficulty:** Basic
- **Concepts:** nested loops in a trace, the inner counter restarting
- **Problem description:** Write `traceNestedRows(rowCount, columnCount)`, which returns the trace table of the nested loop below: one row `[row, column, product]` for every run of the **inner** body. For each trip of the outer loop the inner loop starts again from column 1, so the rows come out in reading order, row 1 first.

  ```text
  FOR row FROM 1 TO rowCount
      FOR column FROM 1 TO columnCount
          RECORD [row, column, row * column]
  ```

- **Input:** `rowCount` and `columnCount`, whole numbers.
- **Output:** an array of `[row, column, product]` rows (`rowCount * columnCount` of them).
- **Constraints:** `0 <= rowCount <= 20` and `0 <= columnCount <= 20`.
- **Example:**

  ```text
  Input:  traceNestedRows(2, 3)
  Output: [[1, 1, 1], [1, 2, 2], [1, 3, 3], [2, 1, 2], [2, 2, 4], [2, 3, 6]]
  Input:  traceNestedRows(0, 5)
  Output: []
  Input:  traceNestedRows(3, 0)
  Output: []
  ```

- **Explanation:** For row 1 the inner loop visits columns 1, 2, 3 and records three rows. Then row 2 starts the inner loop again at column 1. With 0 rows there is nothing to do; with 3 rows and 0 columns the inner loop never runs, so there are no rows either.
- **Hints:**
  - **Hint 1:** How many times does the inner body run in total?
  - **Hint 2:** The inner loop header runs again for each outer trip, so `column` starts at 1 each time.
  - **Hint 3:** Put one `for` inside the other, and push `[row, column, row * column]` in the inner body.
- **Starter code:**

  ```js
  function traceNestedRows(rowCount, columnCount) {
    // TODO: one row for every run of the inner body
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Audit a Trace Table

- **Difficulty:** Basic
- **Concepts:** finding the first wrong row, checking a table against the real loop
- **Problem description:** A friend traced the loop below by hand for some `n` and gave you their table, `claimedRows`, an array of `[i, total]` rows. Write `firstWrongRow(claimedRows)`, which returns the **1-based number** of the first wrong row, or `0` if every row is right. Row `k` is right only if it equals what the loop really records on trip `k`: `[k, 1 + 2 + ... + k]`. Judge each row against the real loop, **not** against the row before it, because a wrong row can be followed by a row that looks consistent with it.

  ```text
  SET total TO 0
  FOR i FROM 1 TO n
      SET total TO total + i
      RECORD [i, total]
  ```

- **Input:** `claimedRows`, an array of two-number rows; the friend used `n = claimedRows.length`.
- **Output:** the number of the first wrong row, or `0`.
- **Constraints:** `0 <= claimedRows.length <= 100`.
- **Example:**

  ```text
  Input:  firstWrongRow([[1, 1], [2, 3], [3, 5], [4, 9]])
  Output: 3
  Input:  firstWrongRow([[1, 1], [2, 3], [3, 6]])
  Output: 0
  Input:  firstWrongRow([[1, 1], [3, 4]])
  Output: 2
  ```

- **Explanation:** In the first table, row 3 should be `[3, 6]`, but the friend wrote `[3, 5]`. Row 4, `[4, 9]`, looks right next to the wrong 5 (`5 + 4`), yet the real total is 10, so it is wrong too. The answer is the **first** wrong row, 3. In the third table the first number of row 2 should be 2, not 3.
- **Hints:**
  - **Hint 1:** Can you rebuild the true table without looking at the claimed one?
  - **Hint 2:** Run the loop yourself, keeping the true `total`, and compare each of your rows with the claimed row.
  - **Hint 3:** Stop and return `k` at the first row where the counter or the total differs. Return `0` after the loop.
- **Starter code:**

  ```js
  function firstWrongRow(claimedRows) {
    // TODO: replay the loop and return the number of the first wrong row, or 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Repeat Until

- **Difficulty:** Basic
- **Concepts:** `REPEAT ... UNTIL`, a check made after the body, `do...while`
- **Problem description:** `REPEAT ... UNTIL` runs its lines first and checks afterwards, and it stops when the test is **true**. Write `traceRepeatUntil(start)`, which returns the trace table of the loop below, one row `[trip, n, finished]` per trip, where `finished` is the value of the `UNTIL` test for that trip. Because the test comes after the body, the body always runs at least once, even when `start` is already 0 or less.

  ```text
  SET n TO start
  SET trip TO 0
  REPEAT
      SET n TO n - 4
      SET trip TO trip + 1
      RECORD [trip, n, n <= 0]
  UNTIL n <= 0
  ```

- **Input:** `start`, a whole number.
- **Output:** an array of `[trip, n, finished]` rows; only the last has `finished` equal to `true`.
- **Constraints:** `-100 <= start <= 100`.
- **Example:**

  ```text
  Input:  traceRepeatUntil(10)
  Output: [[1, 6, false], [2, 2, false], [3, -2, true]]
  Input:  traceRepeatUntil(0)
  Output: [[1, -4, true]]
  ```

- **Explanation:** Trip 1: `10 - 4 = 6`, the test `6 <= 0` is false, so repeat. Trip 2: 2, false. Trip 3: -2, true, so stop. For `start = 0` the body runs once anyway: -4 is already 0 or less, so there is one row.
- **Hints:**
  - **Hint 1:** Which JavaScript loop checks after its body?
  - **Hint 2:** `UNTIL n <= 0` stops when the test is true, while `do...while` continues when its test is true. Flip the test.
  - **Hint 3:** `do { change n; count the trip; compute finished; push the row } while (!finished);`
- **Starter code:**

  ```js
  function traceRepeatUntil(start) {
    // TODO: run the body first, then check; return the rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Receipt From Small Functions

- **Difficulty:** Basic
- **Concepts:** decomposition, one job per function, testing pieces alone
- **Problem description:** A receipt is easier to build from four small problems than from one big one. Write all four functions. `subtotalOf(unitPrice, quantity)` returns the price times the quantity. `bulkDiscount(subtotal)` returns 10 percent of the subtotal when the subtotal is **at least** 100, otherwise 0. `taxOn(amount)` returns 10 percent of the amount. `receiptSummary(unitPrice, quantity)` calls the other three and returns an object with `subtotal`, `discount`, `tax` and `total`, where the tax is charged on the amount **after** the discount, and `total = subtotal - discount + tax`.
- **Input:** `unitPrice` and `quantity` for `subtotalOf` and `receiptSummary`; a `subtotal` for `bulkDiscount`; an `amount` for `taxOn`.
- **Output:** a number from the first three functions; an object `{ subtotal, discount, tax, total }` from the last.
- **Constraints:** all inputs are whole numbers from 0 to 1000.
- **Example:**

  ```text
  Input:  subtotalOf(25, 4)
  Output: 100
  Input:  bulkDiscount(100)   then   bulkDiscount(99)
  Output: 10   then   0
  Input:  taxOn(90)
  Output: 9
  Input:  receiptSummary(25, 4)
  Output: { subtotal: 100, discount: 10, tax: 9, total: 99 }
  Input:  receiptSummary(10, 3)
  Output: { subtotal: 30, discount: 0, tax: 3, total: 33 }
  ```

- **Explanation:** For `receiptSummary(25, 4)` the subtotal is 100, which is at least 100, so the discount is 10. The tax is on 90, so 9. The total is `100 - 10 + 9 = 99`. For `(10, 3)` the subtotal 30 earns no discount, and the tax is on all of it.
- **Hints:**
  - **Hint 1:** Write and test the three small functions first, each from its own rule.
  - **Hint 2:** What does `taxOn` receive: the subtotal, or the amount after the discount?
  - **Hint 3:** `receiptSummary`: subtotal, then discount from the subtotal, then tax on `subtotal - discount`, then the total.
- **Starter code:**

  ```js
  function subtotalOf(unitPrice, quantity) {
    // TODO: unit price times quantity
  }

  function bulkDiscount(subtotal) {
    // TODO: 10 percent when the subtotal is at least 100, otherwise 0
  }

  function taxOn(amount) {
    // TODO: 10 percent of the amount
  }

  function receiptSummary(unitPrice, quantity) {
    // TODO: call the three functions above and return { subtotal, discount, tax, total }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Overlapping Ticket Rules

- **Difficulty:** Basic
- **Concepts:** rules that overlap, precedence, restating before coding
- **Problem description:** A cinema ticket costs 12 dollars. The rules: children **under 5** get in free; people aged **65 or older** pay half price; **students** pay half price; and discounts never stack, so a person pays the **lowest** price that any single rule gives. Write `ticketPrice(age, isStudent)`. Before you code, list the price each rule would give on its own for a few people, and notice which rule wins when two apply.
- **Input:** `age`, a whole number; `isStudent`, `true` or `false`.
- **Output:** the price in dollars (12, 6 or 0).
- **Constraints:** `0 <= age <= 110`.
- **Example:**

  ```text
  Input:  ticketPrice(30, false)
  Output: 12
  Input:  ticketPrice(70, true)
  Output: 6
  Input:  ticketPrice(4, true)
  Output: 0
  Input:  ticketPrice(65, false)
  Output: 6
  Input:  ticketPrice(5, false)
  Output: 12
  ```

- **Explanation:** A 70-year-old student matches two half-price rules, but discounts do not stack: 6, not 3. A 4-year-old student matches "free" and "student"; the lowest price is 0. Age 65 is "65 or older", so it counts for half price. Age 5 is not "under 5", so full price.
- **Hints:**
  - **Hint 1:** For each rule, what price does it give? Which of the possible prices is the lowest?
  - **Hint 2:** Start from 12 and lower the price. The cheapest rule must be applied in a way that it cannot be overwritten by a dearer one.
  - **Hint 3:** First set 6 if `age >= 65 || isStudent`; then set 0 if `age < 5`.
- **Starter code:**

  ```js
  function ticketPrice(age, isStudent) {
    // TODO: return 12, 6 or 0 using the overlapping rules
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Trace a Branch in a Loop

- **Difficulty:** Basic
- **Concepts:** `IF` / `ELSE` inside a loop, recording which branch ran
- **Problem description:** Write `traceBranchRows(limit)`, which returns the trace table of the loop below, one row `[i, branch, total]` per trip. `branch` is the text `'even'` or `'odd'`, whichever branch ran on that trip, and `total` is its value after the branch. Exactly one of the two branches runs on every trip, and `RECORD` is after the `IF`, so it runs every time.

  ```text
  SET total TO 0
  FOR i FROM 1 TO limit
      IF i is even
          SET total TO total + i
          SET branch TO "even"
      ELSE
          SET total TO total - 1
          SET branch TO "odd"
      RECORD [i, branch, total]
  ```

- **Input:** `limit`, a whole number.
- **Output:** an array of `[i, branch, total]` rows.
- **Constraints:** `0 <= limit <= 100`.
- **Example:**

  ```text
  Input:  traceBranchRows(4)
  Output: [[1, 'odd', -1], [2, 'even', 1], [3, 'odd', 0], [4, 'even', 4]]
  Input:  traceBranchRows(0)
  Output: []
  ```

- **Explanation:** Trip 1: 1 is odd, so the total drops to -1. Trip 2: 2 is even, so the total rises by 2, to 1. Trip 3: odd, total 0. Trip 4: even, total 4. A number is even when `i % 2 === 0`.
- **Hints:**
  - **Hint 1:** Which lines run on every trip, and which run on only one of the branches?
  - **Hint 2:** Use `if (i % 2 === 0) { ... } else { ... }` and keep `branch` in a box so that `RECORD` can read it.
  - **Hint 3:** Set `total` and `branch` in each branch, then push `[i, branch, total]` after the `if`.
- **Starter code:**

  ```js
  function traceBranchRows(limit) {
    // TODO: return the [i, branch, total] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Pack Into Boxes

- **Difficulty:** Basic
- **Concepts:** solving by hand first, the shape of the expected output, a leftover group
- **Problem description:** A warehouse packs items, in order, into boxes of `boxSize` items. Write `packIntoBoxes(items, boxSize)`, which returns an **array of boxes**, each box an array of items. Every box is full except possibly the last, which holds the leftovers. Think about the expected form first: two boxes of two and one box of one is `[[1, 2], [3, 4], [5]]`. An exact fit must leave no empty box at the end, and no items means no boxes: `[]`, not `[[]]`.
- **Input:** `items`, an array of any values; `boxSize`, a whole number.
- **Output:** an array of arrays.
- **Constraints:** `0 <= items.length <= 100` and `boxSize >= 1`.
- **Example:**

  ```text
  Input:  packIntoBoxes([1, 2, 3, 4, 5], 2)
  Output: [[1, 2], [3, 4], [5]]
  Input:  packIntoBoxes([1, 2, 3, 4], 2)
  Output: [[1, 2], [3, 4]]
  Input:  packIntoBoxes([], 3)
  Output: []
  ```

- **Explanation:** By hand: put 1 and 2 in a box and seal it, start a new box with 3 and 4 and seal it, start another with 5. The loop ends with 5 alone in an unsealed box, which must be added too. In the second example every box is sealed exactly when it fills, so nothing is left over.
- **Hints:**
  - **Hint 1:** Two boxes of state are needed: the list of sealed boxes and the box being filled now.
  - **Hint 2:** After adding an item, ask: is the current box full? If so, seal it and start a fresh one.
  - **Hint 3:** After the loop, if the current box is not empty, add it to the sealed boxes as well.
- **Starter code:**

  ```js
  function packIntoBoxes(items, boxSize) {
    // TODO: return an array of boxes, each an array of at most boxSize items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Read a Trace Table Aloud

- **Difficulty:** Basic
- **Concepts:** reading a trace table, one row to one sentence
- **Problem description:** A trace table is only useful if you can read it. Write `narrateChecks(rows)`, which turns every row `[check, level, keepGoing]` (the format of Problem 06) into a sentence and returns the array of sentences. For a row whose `keepGoing` is `true` the sentence is `Check N: level is L, keep going.` and for `false` it is `Check N: level is L, stop.`, with `N` and `L` replaced by the row's numbers.
- **Input:** `rows`, an array of `[check, level, keepGoing]` rows.
- **Output:** an array of strings, one per row, in the same order.
- **Constraints:** `0 <= rows.length <= 100`.
- **Example:**

  ```text
  Input:  narrateChecks([[1, 40, true], [2, -5, false]])
  Output: ['Check 1: level is 40, keep going.', 'Check 2: level is -5, stop.']
  Input:  narrateChecks([])
  Output: []
  ```

- **Explanation:** The first row has `true`, so it ends with `keep going.`; the second has `false`, so it ends with `stop.`. The numbers are copied from the row as they are, including a negative level.
- **Hints:**
  - **Hint 1:** Which position in each row holds the check number, the level and the answer?
  - **Hint 2:** The wording changes only at the end of the sentence, so choose the ending first.
  - **Hint 3:** Build the sentence with a template literal such as `` `Check ${check}: level is ${level}, ${ending}` ``.
- **Starter code:**

  ```js
  function narrateChecks(rows) {
    // TODO: return one sentence per row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Work Backwards

- **Difficulty:** Basic
- **Concepts:** solving by hand, working backwards, undoing steps in reverse order
- **Problem description:** A machine takes a number and runs `rounds` rounds. Each round **doubles** the number and then **adds 3**. You are shown only the final number, and you need the number it started with. Write `startBeforeRounds(result, rounds)`. When the forward steps are known but the start is not, undo the steps in **reverse order**: the last thing done is the first thing undone, subtracting 3 undoes "add 3", and halving undoes "double". After zero rounds the number is unchanged.
- **Input:** `result`, the final number; `rounds`, how many rounds were run.
- **Output:** the starting number.
- **Constraints:** `0 <= rounds <= 20`; `result` really was produced from a whole starting number from 0 to 1000.
- **Example:**

  ```text
  Input:  startBeforeRounds(25, 1)
  Output: 11
  Input:  startBeforeRounds(61, 3)
  Output: 5
  Input:  startBeforeRounds(7, 0)
  Output: 7
  ```

- **Explanation:** One round from 11 gives `11 * 2 + 3 = 25`. Going back: `25 - 3 = 22`, then `22 / 2 = 11`. Three rounds from 5 give 13, then 29, then 61; going back, 61 becomes 29, then 13, then 5. With no rounds nothing was done, so nothing is undone.
- **Hints:**
  - **Hint 1:** Write the forward steps of one round, then write their undo steps in the opposite order.
  - **Hint 2:** One round backwards is: subtract 3, then divide by 2.
  - **Hint 3:** Repeat that backwards round `rounds` times; return the number you end with.
- **Starter code:**

  ```js
  function startBeforeRounds(result, rounds) {
    // TODO: undo each round (subtract 3, then halve) and return the start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Minutes Until Full

- **Difficulty:** Basic
- **Concepts:** restating the rules, finding the impossible case, guarding a loop
- **Problem description:** A bucket holds `capacity` litres and starts empty. Every minute you pour in `pour` litres, and `leak` litres drain out through a hole, so the level changes by `pour - leak` each minute. Write `minutesUntilFull(capacity, pour, leak)`, which returns after how many minutes the level is **at least** `capacity`, or `-1` if the bucket can never fill. Restate the rules first: when does the level never rise? A bucket with `capacity` 0 is already full at minute 0.
- **Input:** `capacity`, `pour` and `leak`, whole numbers.
- **Output:** the number of minutes, or `-1`.
- **Constraints:** `0 <= capacity <= 1000`, `1 <= pour <= 100`, `0 <= leak <= 100`.
- **Example:**

  ```text
  Input:  minutesUntilFull(10, 4, 1)
  Output: 4
  Input:  minutesUntilFull(10, 3, 3)
  Output: -1
  Input:  minutesUntilFull(0, 1, 5)
  Output: 0
  ```

- **Explanation:** With a net gain of 3 a minute the level is 3, 6, 9 and then 12, which is at least 10 after 4 minutes. With `pour` equal to `leak` the level never rises, so a loop would never end: the answer is -1. A capacity of 0 needs no minutes, even though this bucket leaks faster than it fills.
- **Hints:**
  - **Hint 1:** Do the first example by hand. What is the level after each minute?
  - **Hint 2:** When can the loop condition never become false? Check that case before the loop starts.
  - **Hint 3:** Return `-1` when `capacity > 0` and `pour <= leak`. Otherwise loop while `level < capacity`, adding `pour - leak` and counting a minute.
- **Starter code:**

  ```js
  function minutesUntilFull(capacity, pour, leak) {
    // TODO: return the minutes until the level reaches capacity, or -1 if it never will
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Where Do Two Versions Differ

- **Difficulty:** Intermediate
- **Concepts:** comparing two translations of one plan, the smallest input that tells them apart
- **Problem description:** Two programmers translated the same pseudocode, "count the multiples of 3 from 1 to `n`", and their versions disagree on some inputs. The first input where they differ usually points at the mistake. Write `firstDisagreement(versionA, versionB, limit)`, which calls both functions with `n = 0, 1, 2, ..., limit` in that order and returns the first `n` where the results differ, or `-1` if they agree on every `n`. Each version takes a whole number and returns a number; here are two:

  ```js
  function countMultiplesA(n) {
    let count = 0;
    for (let i = 1; i <= n; i++) {
      if (i % 3 === 0) {
        count = count + 1;
      }
    }
    return count;
  }

  function countMultiplesB(n) {
    let count = 0;
    for (let i = 1; i < n; i++) {
      if (i % 3 === 0) {
        count = count + 1;
      }
    }
    return count;
  }
  ```

- **Input:** `versionA` and `versionB`, two functions that each take one whole number; `limit`, a whole number.
- **Output:** the smallest `n` from 0 to `limit` where `versionA(n) !== versionB(n)`, or `-1`.
- **Constraints:** `0 <= limit <= 100`.
- **Example:**

  ```text
  Input:  firstDisagreement(countMultiplesA, countMultiplesB, 10)
  Output: 3
  Input:  firstDisagreement(countMultiplesA, countMultiplesB, 2)
  Output: -1
  Input:  firstDisagreement(countMultiplesA, countMultiplesA, 10)
  Output: -1
  ```

- **Explanation:** For `n` of 0, 1 and 2 both count nothing. At `n = 3` version A counts the multiple 3 and version B, whose loop stops at `i < n`, does not. So the first disagreement is 3, which points at the loop condition: `<` versus `<=`. With a limit of 2 the versions never get the chance to differ.
- **Hints:**
  - **Hint 1:** Which values of `n` should be tried, and in what order?
  - **Hint 2:** A function can be passed as an argument and called like any other: `versionA(n)`.
  - **Hint 3:** Loop `n` from 0 to `limit`; return `n` at the first difference; after the loop return `-1`.
- **Starter code:**

  ```js
  function firstDisagreement(versionA, versionB, limit) {
    // TODO: return the first n from 0 to limit where the two versions differ, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Is It a Valid Clock Time

- **Difficulty:** Intermediate
- **Concepts:** refining a plan into ordered checks, guarding before indexing
- **Problem description:** Write `isValidClockTime(text)`, which returns `true` only for a 24-hour time written as `HH:MM`: exactly 5 characters, digits at positions 0, 1, 3 and 4, a colon at position 2, an hour from 00 to 23 and a minute from 00 to 59. Here is the plan, one level above the code; refine each step. **The order of the checks is part of the plan:** `text[4]` of a shorter text is `undefined`, so the length check comes first, and the ranges can only be checked once the characters are known to be digits. Complete the helper `isDigit(character)` too.

  ```text
  IF text does not have exactly 5 characters: RETURN false
  IF text[2] is not ":": RETURN false
  IF any of text[0], text[1], text[3], text[4] is not a digit: RETURN false
  SET hour TO the number made by text[0] and text[1]
  SET minute TO the number made by text[3] and text[4]
  RETURN hour <= 23 AND minute <= 59
  ```

- **Input:** `text`, a string; `character` for the helper, a string of length 1.
- **Output:** `true` or `false`.
- **Constraints:** `text` is any string of at most 20 characters.
- **Example:**

  ```text
  Input:  isValidClockTime('07:45')
  Output: true
  Input:  isValidClockTime('24:00')
  Output: false
  Input:  isValidClockTime('12:60')
  Output: false
  Input:  isValidClockTime('7:45')
  Output: false
  Input:  isValidClockTime('ab:cd')
  Output: false
  ```

- **Explanation:** `'07:45'` passes every step. `'24:00'` has the right shape, but hour 24 is above 23. `'12:60'` has minute 60. `'7:45'` has 4 characters, so the first check fails before any position is read. `'ab:cd'` has the right length and colon, but the letters fail the digit check.
- **Hints:**
  - **Hint 1:** Which check protects the later checks from reading a position that does not exist?
  - **Hint 2:** A character is a digit when it is at least `'0'` and at most `'9'` (comparing single characters works like comparing letters).
  - **Hint 3:** `Number(text[0] + text[1])` joins two characters into text and then turns it into a number.
- **Starter code:**

  ```js
  function isDigit(character) {
    // TODO: true only when character is one of '0' to '9'
  }

  function isValidClockTime(text) {
    // TODO: follow the plan above, in the same order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Count the Inner Runs

- **Difficulty:** Intermediate
- **Concepts:** counting the work of nested loops, an inner loop whose start depends on the outer counter
- **Problem description:** In the pseudocode below the inner loop begins at the **current** `i`, so it becomes shorter on every outer trip. Counting how often the inner body runs is how you predict how slow a loop is. Write `innerRunsPerTrip(n)`, which returns an array with one number per outer trip: how many times the inner body ran during that trip.

  ```text
  FOR i FROM 1 TO n
      FOR j FROM i TO n
          (the inner body runs)
  ```

- **Input:** `n`, a whole number.
- **Output:** an array of `n` numbers, one per trip of the outer loop.
- **Constraints:** `0 <= n <= 100`.
- **Example:**

  ```text
  Input:  innerRunsPerTrip(4)
  Output: [4, 3, 2, 1]
  Input:  innerRunsPerTrip(1)
  Output: [1]
  Input:  innerRunsPerTrip(0)
  Output: []
  ```

- **Explanation:** For `n = 4`: when `i` is 1, `j` goes 1, 2, 3, 4 (4 runs). When `i` is 2, `j` goes 2, 3, 4 (3 runs). Then 2 runs, then 1. In total 10 runs, which is much fewer than the 16 of two loops that both start at 1. With `n = 0` the outer loop never runs.
- **Hints:**
  - **Hint 1:** Do the case `n = 3` by hand. How many values does `j` take for each `i`?
  - **Hint 2:** You need a counter that is reset at the start of every outer trip, not before the loops.
  - **Hint 3:** Outer loop: make `runs = 0`, run the inner loop adding 1 per run, push `runs`.
- **Starter code:**

  ```js
  function innerRunsPerTrip(n) {
    // TODO: return how many times the inner body ran on each outer trip
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Slow and Fast Running Totals

- **Difficulty:** Intermediate
- **Concepts:** repeated work found in a trace, carrying a value forward, counting operations
- **Problem description:** The slow plan below builds the totals 1, 1+2, 1+2+3, ... up to `n` by starting from 0 and adding again on every outer trip. A trace shows the waste: the total for `i` is just the total for `i - 1` plus `i`. Write **two** functions, both returning `{ totals, additions }`, where `totals` is the array of running totals and `additions` is how many additions your code performed. `slowRunningTotals(n)` follows the pseudocode exactly; `fastRunningTotals(n)` gives the same totals by carrying the previous total forward.

  ```text
  FOR i FROM 1 TO n
      SET total TO 0
      FOR j FROM 1 TO i
          SET total TO total + j
          (count one addition)
      RECORD total in the list of totals
  ```

- **Input:** `n`, a whole number.
- **Output:** `{ totals, additions }`; both functions give the same `totals`.
- **Constraints:** `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  slowRunningTotals(4)
  Output: { totals: [1, 3, 6, 10], additions: 10 }
  Input:  fastRunningTotals(4)
  Output: { totals: [1, 3, 6, 10], additions: 4 }
  Input:  fastRunningTotals(0)
  Output: { totals: [], additions: 0 }
  ```

- **Explanation:** The slow plan does 1, then 2, then 3 and 4 additions: 10 for `n = 4`. The fast version keeps one running total and adds only the new `i` each trip: 4 additions. The totals are identical. For `n = 200` the slow plan does 20,100 additions and the fast plan 200.
- **Hints:**
  - **Hint 1:** Write the totals for `n = 4` and look at how each one relates to the one before.
  - **Hint 2:** The fast version needs a total that is **not** reset inside the loop.
  - **Hint 3:** Slow: reset `total` to 0 on each outer trip and run the inner loop. Fast: one loop, `total = total + i`, one addition per trip.
- **Starter code:**

  ```js
  function slowRunningTotals(n) {
    // TODO: follow the pseudocode; return { totals, additions }
  }

  function fastRunningTotals(n) {
    // TODO: carry the previous total forward; return { totals, additions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Trace a Robot

- **Difficulty:** Intermediate
- **Concepts:** a multi-column trace, a chain of `IF` / `ELSE IF`, two position variables
- **Problem description:** A robot starts at `x = 0`, `y = 0`. The command `'U'` moves it up (`y` grows by 1), `'D'` down (`y` shrinks by 1), `'L'` left (`x` shrinks by 1) and `'R'` right (`x` grows by 1). Write `walkRobot(commands)`, which takes a string of commands and returns the trace table with one row `[step, command, x, y]` per command, recorded **after** the command is carried out. Steps are numbered from 1.

  ```text
  SET x TO 0
  SET y TO 0
  FOR each command, in order (step counts from 1)
      IF command is "U": SET y TO y + 1
      ELSE IF command is "D": SET y TO y - 1
      ELSE IF command is "L": SET x TO x - 1
      ELSE: SET x TO x + 1
      RECORD [step, command, x, y]
  ```

- **Input:** `commands`, a string made only of the letters `U`, `D`, `L` and `R`.
- **Output:** an array of `[step, command, x, y]` rows.
- **Constraints:** `0 <= commands.length <= 100`.
- **Example:**

  ```text
  Input:  walkRobot('RRU')
  Output: [[1, 'R', 1, 0], [2, 'R', 2, 0], [3, 'U', 2, 1]]
  Input:  walkRobot('LD')
  Output: [[1, 'L', -1, 0], [2, 'D', -1, -1]]
  Input:  walkRobot('')
  Output: []
  ```

- **Explanation:** For `'RRU'`: the first `R` makes `x` 1, the second makes it 2, then `U` makes `y` 1, so the rows show (1, 0), (2, 0), (2, 1). Moving left or down goes below zero, and the coordinates may be negative. An empty string means no commands and no rows.
- **Hints:**
  - **Hint 1:** Which two variables change, and which changes for each letter?
  - **Hint 2:** Visit the string by position; the step number is `position + 1`.
  - **Hint 3:** One `if` / `else if` chain changes `x` or `y`; the `push` goes after the chain.
- **Starter code:**

  ```js
  function walkRobot(commands) {
    // TODO: return the [step, command, x, y] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: First Step Off the Grid

- **Difficulty:** Intermediate
- **Concepts:** following a described procedure, finding the step where it goes wrong
- **Problem description:** A robot starts at `x = 0`, `y = 0` on a square grid where both coordinates must stay from `0` to `size - 1`. Commands move it as in Problem 35: `'U'` adds 1 to `y`, `'D'` subtracts 1 from `y`, `'L'` subtracts 1 from `x` and `'R'` adds 1 to `x`. Write `firstOffGrid(commands, size)`, which returns the **1-based number of the first command** after which the robot is outside the grid, or `0` if it never leaves. Follow the procedure step by step and stop at the first step that goes wrong.
- **Input:** `commands`, a string of the letters `U`, `D`, `L`, `R`; `size`, the side length of the grid.
- **Output:** the step number of the first command that leaves the grid, or `0`.
- **Constraints:** `0 <= commands.length <= 100` and `1 <= size <= 50`.
- **Example:**

  ```text
  Input:  firstOffGrid('RRU', 3)
  Output: 0
  Input:  firstOffGrid('RRRU', 3)
  Output: 3
  Input:  firstOffGrid('LR', 5)
  Output: 1
  ```

- **Explanation:** On a 3 by 3 grid the valid coordinates are 0, 1 and 2. `'RRU'` visits (1, 0), (2, 0) and (2, 1), all inside. In `'RRRU'` the third `R` makes `x` equal 3, which is outside, so the answer is 3. `'LR'` leaves at once: the first `L` gives `x = -1`.
- **Hints:**
  - **Hint 1:** After every command, ask: are both coordinates still from 0 to `size - 1`?
  - **Hint 2:** Update the position first, then test it. The step number is the position in the string plus 1.
  - **Hint 3:** Return as soon as a test fails, and return `0` only after the whole loop.
- **Starter code:**

  ```js
  function firstOffGrid(commands, size) {
    // TODO: return the first step that leaves the grid, or 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Bank Statement Simulation

- **Difficulty:** Intermediate
- **Concepts:** simulating rules that can refuse a step, parsing a command string
- **Problem description:** Write `bankStatement(startBalance, transactions)`. Each transaction is a text such as `'deposit 50'` or `'withdraw 30'`. A **deposit** adds the amount. A **withdrawal** subtracts it only if the balance is **at least** the amount; otherwise it is *declined* and the balance stays as it is. Return one row `[step, transaction, balance, result]` per transaction: `balance` is the balance after that step, `result` is `'ok'` or `'declined'`, and steps count from 1. `'deposit 50'.split(' ')` gives `['deposit', '50']`, and `Number('50')` gives 50.
- **Input:** `startBalance`, a whole number; `transactions`, an array of strings.
- **Output:** an array of `[step, transaction, balance, result]` rows.
- **Constraints:** `0 <= startBalance <= 10000`, up to 100 transactions, every amount a whole number from 1 to 10000, and every transaction starting with `deposit` or `withdraw`.
- **Example:**

  ```text
  Input:  bankStatement(100, ['deposit 50', 'withdraw 200', 'withdraw 30'])
  Output: [[1, 'deposit 50', 150, 'ok'], [2, 'withdraw 200', 150, 'declined'], [3, 'withdraw 30', 120, 'ok']]
  Input:  bankStatement(20, ['withdraw 20'])
  Output: [[1, 'withdraw 20', 0, 'ok']]
  Input:  bankStatement(0, [])
  Output: []
  ```

- **Explanation:** The deposit raises 100 to 150. The withdrawal of 200 needs more than the balance, so it is declined and the balance stays 150. The withdrawal of 30 is allowed and leaves 120. In the second example the withdrawal equals the balance exactly, and "at least" lets it through.
- **Hints:**
  - **Hint 1:** What are the two words a transaction can start with, and what does each do to the balance?
  - **Hint 2:** Split the text, and turn the second part into a number with `Number`.
  - **Hint 3:** For a withdrawal, test `balance >= amount` first; set `result` to `'ok'` or `'declined'` accordingly, then push the row.
- **Starter code:**

  ```js
  function bankStatement(startBalance, transactions) {
    // TODO: return one [step, transaction, balance, result] row per transaction
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Walk a Flowchart

- **Difficulty:** Intermediate
- **Concepts:** a flowchart stored as data, following arrows, a loop that returns to a question
- **Problem description:** A flowchart can be stored as an object: each key is a box name, and each box says where to go next. A `type: 'start'` or `type: 'step'` box has `next` (the name of the next box); a `type: 'decision'` box has `yes` and `no` (names of boxes); a `type: 'end'` box has no arrows. Every box has a `label`. Write `walkFlowchart(chart, answers)`, which begins at the box named `'start'`, follows the arrows, and returns the labels of the boxes visited, in order. At each decision box use the **next unused answer** from `answers` (`'yes'` or `'no'`). Stop after adding the `end` box.

  ```js
  const readingChart = {
    start: { type: 'start', label: 'START', next: 'ask' },
    ask: { type: 'decision', label: 'More to read?', yes: 'read', no: 'finish' },
    read: { type: 'step', label: 'Read a page', next: 'ask' },
    finish: { type: 'end', label: 'END' },
  };
  ```

- **Input:** `chart`, an object like the one above; `answers`, an array of `'yes'` / `'no'` strings.
- **Output:** an array of labels.
- **Constraints:** the chart has a box named `'start'`; every arrow names a box that exists; `answers` has enough answers for the walk to reach an `end` box.
- **Example:**

  ```text
  Input:  walkFlowchart(readingChart, ['yes', 'yes', 'no'])
  Output: ['START', 'More to read?', 'Read a page', 'More to read?', 'Read a page', 'More to read?', 'END']
  Input:  walkFlowchart(readingChart, ['no'])
  Output: ['START', 'More to read?', 'END']
  ```

- **Explanation:** After START the walk reaches the question. `'yes'` goes to `read`, whose `next` leads back to the question: that is the loop. The second `'yes'` loops again, and `'no'` leaves to `finish`. With only `['no']` the loop is never entered.
- **Hints:**
  - **Hint 1:** What do you need to remember between steps? The name of the current box, and how many answers are used.
  - **Hint 2:** Add the label of every box you stand on. What stops the walk?
  - **Hint 3:** A decision box reads `answers[answerIndex]`, picks `yes` or `no`, and moves `answerIndex` along. Any other non-end box follows `next`.
- **Starter code:**

  ```js
  function walkFlowchart(chart, answers) {
    // TODO: return the labels of the boxes visited, from 'start' to the end box
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: First to Reach the Target

- **Difficulty:** Intermediate
- **Concepts:** a turn-by-turn simulation, two running totals, stopping at the winner
- **Problem description:** Ana and Ben play a points game, taking turns, **Ana first**. On her k-th turn Ana scores `anaPoints[k]`, and on his k-th turn Ben scores `benPoints[k]`. The first player whose total is **at least** `target` wins at that moment, before the other plays again. Write `firstToReach(anaPoints, benPoints, target)`, which returns `[winner, turn]`, with `winner` being `'Ana'` or `'Ben'` and `turn` counting **every** turn from 1 (Ana's first is turn 1, Ben's first is turn 2). If both lists run out with no winner, return `['nobody', 0]`.
- **Input:** `anaPoints` and `benPoints`, arrays of the same length; `target`, a whole number.
- **Output:** a two-item array `[winner, turn]`.
- **Constraints:** `anaPoints.length === benPoints.length`, at most 50; all points and `target` are whole numbers from 1 to 100.
- **Example:**

  ```text
  Input:  firstToReach([3, 4, 5], [2, 6, 1], 10)
  Output: ['Ana', 5]
  Input:  firstToReach([1, 1], [5, 6], 10)
  Output: ['Ben', 4]
  Input:  firstToReach([1, 1], [1, 1], 10)
  Output: ['nobody', 0]
  ```

- **Explanation:** In the first game the totals go Ana 3 (turn 1), Ben 2 (turn 2), Ana 7 (3), Ben 8 (4), Ana 12 (5): at least 10, so Ana wins on turn 5 and Ben's last turn is never played. In the second game Ben reaches 11 on turn 4. In the third nobody gets near 10.
- **Hints:**
  - **Hint 1:** Draw a table with the columns turn, player, points, Ana's total, Ben's total.
  - **Hint 2:** One trip of the loop is one round: Ana plays, test; then Ben plays, test.
  - **Hint 3:** Keep `turn` counting every single turn, and return as soon as a total reaches `target`.
- **Starter code:**

  ```js
  function firstToReach(anaPoints, benPoints, target) {
    // TODO: return [winner, turn], or ['nobody', 0]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Temperature Report Pipeline

- **Difficulty:** Intermediate
- **Concepts:** decomposition into stages (parse, compute, format), testing each stage alone
- **Problem description:** A weather station sends readings as text such as `'21,25,19,23'` and wants a line such as `'min 19, max 25, average 22.0'`. Split the job into three stages and a main function. `parseNumbers(text)` turns the text into an array of numbers (empty text gives `[]`; careful, `''.split(',')` gives `['']` and `Number('')` is 0). `summaryOf(numbers)` returns `{ min, max, average }` for a non-empty array. `formatSummary(summary)` returns the report line with the average to **one decimal place**. `temperatureReport(text)` runs the stages in order and returns `'no data'` for empty text.
- **Input:** `text`, a string of whole numbers separated by commas, with no spaces (it may be empty); the helpers take the types named above.
- **Output:** arrays, an object and strings as described.
- **Constraints:** at most 100 readings, each a whole number from -50 to 60.
- **Example:**

  ```text
  Input:  parseNumbers('21,25,19')   then   parseNumbers('')
  Output: [21, 25, 19]   then   []
  Input:  summaryOf([21, 25, 19, 23])
  Output: { min: 19, max: 25, average: 22 }
  Input:  formatSummary({ min: 19, max: 25, average: 22 })
  Output: 'min 19, max 25, average 22.0'
  Input:  temperatureReport('21,25,19')   then   temperatureReport('')
  Output: 'min 19, max 25, average 21.7'   then   'no data'
  ```

- **Explanation:** For `'21,25,19'` the stages give `[21, 25, 19]`, then min 19, max 25 and average `65 / 3` (about 21.667), then the line with `21.7`. Each stage can be tested without the others, so a wrong report points at one stage. The empty text is handled once, in the main function.
- **Hints:**
  - **Hint 1:** What is the input and output of each stage? Write that down before any code.
  - **Hint 2:** `parseNumbers`: if the text is empty return `[]`; otherwise split on `','` and convert each piece with `Number`.
  - **Hint 3:** `summaryOf` needs one loop that tracks smallest, largest and total together. `toFixed(1)` gives one decimal place.
- **Starter code:**

  ```js
  function parseNumbers(text) {
    // TODO: '21,25,19' -> [21, 25, 19]; '' -> []
  }

  function summaryOf(numbers) {
    // TODO: return { min, max, average } for a non-empty array
  }

  function formatSummary(summary) {
    // TODO: return text like 'min 19, max 25, average 22.0'
  }

  function temperatureReport(text) {
    // TODO: run the three stages; return 'no data' for empty text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Run a Mini Program

- **Difficulty:** Medium
- **Concepts:** simulating a machine one instruction at a time, a "current line" variable, a jump that makes a loop
- **Problem description:** A tiny machine keeps named numbers in memory and runs a **program**, an array of instructions. Each instruction is an array whose first item names the operation:
  - `['SET', name, number]` stores the number in the box `name`.
  - `['ADD', name, number]` adds the number (it may be negative) to that box.
  - `['SHOW', name]` adds the box's current value to the output list.
  - `['JUMP_IF_POSITIVE', name, line]` continues at instruction number `line` (counted from 0) instead of the next one, but only if the box holds a number above 0.

  The machine starts at instruction 0 and stops when it moves past the last instruction. Write `runMiniProgram(program)`, which returns the output list. A jump back to an earlier line is how this machine repeats things.

  ```js
  const countdown = [
    ['SET', 'n', 3],
    ['SHOW', 'n'],
    ['ADD', 'n', -1],
    ['JUMP_IF_POSITIVE', 'n', 1],
  ];
  ```

- **Input:** `program`, an array of instructions as described.
- **Output:** an array of the shown numbers, in order.
- **Constraints:** at most 50 instructions; a box is always `SET` before it is used; the program stops within 1000 instructions.
- **Example:**

  ```text
  Input:  runMiniProgram(countdown)
  Output: [3, 2, 1]
  Input:  runMiniProgram([['SET', 'a', 5], ['ADD', 'a', 2], ['SHOW', 'a']])
  Output: [7]
  Input:  runMiniProgram([])
  Output: []
  ```

- **Explanation:** In `countdown`, `n` starts at 3. Line 1 shows 3, line 2 makes `n` 2, and line 3 jumps back to line 1 because 2 is positive. The same lines then show 2 and then 1. When `n` becomes 0 the jump is not taken, the machine moves past line 3 and stops.
- **Hints:**
  - **Hint 1:** What does the machine need to remember between instructions? A memory, an output list, and the number of the line to run.
  - **Hint 2:** Every instruction decides the next line. Normally it is `line + 1`; only a taken jump changes that.
  - **Hint 3:** `while (line < program.length)`, read `program[line]`, choose by its first item, then store the next line into `line`. Use an object as the memory: `memory[name]`.
- **Starter code:**

  ```js
  function runMiniProgram(program) {
    // TODO: run the instructions; return the list of shown numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Does the Mini Program Halt

- **Difficulty:** Medium
- **Concepts:** a step budget, detecting an endless loop by running it, counting executed steps
- **Problem description:** Some programs for the machine of Problem 41 never stop, for example one whose jump always goes back. You cannot wait forever, so give the machine a **step budget**. Write `stepsToHalt(program, maxSteps)`, which runs the program (same four instructions; `SHOW` has no effect here but still counts as a step) and returns how many instructions were executed before the machine stopped, or `-1` if it would need **more than** `maxSteps`. Stopping after exactly `maxSteps` instructions is still a success.

  ```js
  const countdown = [
    ['SET', 'n', 3],
    ['SHOW', 'n'],
    ['ADD', 'n', -1],
    ['JUMP_IF_POSITIVE', 'n', 1],
  ];
  const endless = [
    ['SET', 'a', 1],
    ['JUMP_IF_POSITIVE', 'a', 0],
  ];
  ```

- **Input:** `program`, an array of instructions; `maxSteps`, a whole number.
- **Output:** the number of instructions executed, or `-1`.
- **Constraints:** at most 50 instructions; `0 <= maxSteps <= 1000`; a box is always `SET` before it is used.
- **Example:**

  ```text
  Input:  stepsToHalt(countdown, 100)
  Output: 10
  Input:  stepsToHalt(countdown, 9)
  Output: -1
  Input:  stepsToHalt(endless, 50)
  Output: -1
  Input:  stepsToHalt([], 5)
  Output: 0
  ```

- **Explanation:** `countdown` runs line 0 once and lines 1, 2, 3 three times: 1 + 9 = 10 instructions. With a budget of 9 the machine has a 10th instruction due and no budget left: -1. In `endless`, `a` stays 1, so the jump back is always taken and no budget is enough. An empty program needs 0 steps.
- **Hints:**
  - **Hint 1:** Count each instruction as the machine executes it.
  - **Hint 2:** The check "is the budget spent?" belongs just before running another instruction.
  - **Hint 3:** Inside the `while (line < program.length)` loop, first `if (steps >= maxSteps) return -1;`, then execute, then `steps = steps + 1`.
- **Starter code:**

  ```js
  function stepsToHalt(program, maxSteps) {
    // TODO: return how many instructions ran, or -1 if more than maxSteps are needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Evolve the Cells

- **Difficulty:** Medium
- **Concepts:** changing every item at the same time, using the old values, copying arrays
- **Problem description:** A row of cells holds 0s and 1s. In each **generation** every cell gets a new value from the **old** values of its two neighbours: the new cell is `1` if **exactly one** neighbour is `1`, otherwise `0`. Beyond either end of the row counts as `0`. All cells change at the same moment, so work every new value out from the row as it was before the generation, never from cells already updated. Write `evolveCells(cells, generations)`, which returns the starting row followed by the row after each generation (`generations + 1` rows). Do not change the input array.
- **Input:** `cells`, an array of 0s and 1s; `generations`, a whole number.
- **Output:** an array of rows (each an array of 0s and 1s).
- **Constraints:** `0 <= cells.length <= 50` and `0 <= generations <= 50`.
- **Example:**

  ```text
  Input:  evolveCells([0, 0, 1, 0, 0], 2)
  Output: [[0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1]]
  Input:  evolveCells([1], 1)
  Output: [[1], [0]]
  Input:  evolveCells([0, 1], 0)
  Output: [[0, 1]]
  ```

- **Explanation:** In the first generation of `[0, 0, 1, 0, 0]`, cell 1 has neighbours 0 and 1, exactly one, so it becomes 1; cell 2 has neighbours 0 and 0, so 0; cell 3 has 1 and 0, so 1; the end cells see only zeros. A lone cell has no neighbours and turns 0. Updating in place would let cell 2 see the new cell 1, and the result would be wrong.
- **Hints:**
  - **Hint 1:** Draw one generation as a table with the columns position, left, right, new value.
  - **Hint 2:** Build a **new** array for each generation, and read neighbours only from the old one.
  - **Hint 3:** For the edges, use 0 when `position - 1` or `position + 1` is outside the row. "Exactly one neighbour is 1" means `left + right === 1`.
- **Starter code:**

  ```js
  function evolveCells(cells, generations) {
    // TODO: return the starting row followed by the row after each generation
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Round-Robin Finish Order

- **Difficulty:** Medium
- **Concepts:** a simulation with several changing values, skipping finished items, a loop around a loop
- **Problem description:** A printer shares its time between jobs. `jobTimes[i]` is the time job `i` still needs. The printer visits the jobs in order 0, 1, 2, ... and gives each **unfinished** job a turn of at most `slice` time units, then goes on to the next, starting again at job 0 after the last. A job whose remaining time reaches 0 is **finished** and is skipped from then on. Write `finishOrder(jobTimes, slice)`, which returns the job numbers in the order in which they finish. Trace a small case by hand with one column per job.
- **Input:** `jobTimes`, an array of whole numbers; `slice`, a whole number.
- **Output:** an array of job indexes, in finishing order.
- **Constraints:** `0 <= jobTimes.length <= 20`; every job time and `slice` is a whole number of at least 1; the total time is at most 1000.
- **Example:**

  ```text
  Input:  finishOrder([5, 3, 8], 3)
  Output: [1, 0, 2]
  Input:  finishOrder([2, 2, 2], 1)
  Output: [0, 1, 2]
  Input:  finishOrder([], 3)
  Output: []
  ```

- **Explanation:** Round 1: job 0 uses 3 (2 left), job 1 uses 3 (0 left: **finished first**), job 2 uses 3 (5 left). Round 2: job 0 uses its last 2 (finished second), job 1 is skipped, job 2 uses 3 (2 left). Round 3: job 2 finishes. The order is `[1, 0, 2]`.
- **Hints:**
  - **Hint 1:** What must be remembered for every job between turns?
  - **Hint 2:** Count how many jobs are unfinished and repeat rounds while that number is above 0.
  - **Hint 3:** In a round, for each job with time left: use `Math.min(slice, remaining)`, subtract it, and if the job reaches 0, record its index.
- **Starter code:**

  ```js
  function finishOrder(jobTimes, slice) {
    // TODO: return the job numbers in the order the jobs finish
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Reproduce the Trace

- **Difficulty:** Medium
- **Concepts:** inferring a procedure from its trace table, order of updates
- **Problem description:** An engineer lost the code of a loop but kept the trace table of its first four steps, with one row `[step, a, b]` recorded after each step. Write `reproduceTrace(steps)`, which returns the same kind of table for **any** number of steps (the pattern continues). The starting values of `a` and `b` are not given: work them out from the table, together with the order in which the loop changes the two boxes.

  ```text
  step | a | b
  -----+---+----
    1  | 3 | 1
    2  | 5 | 4
    3  | 7 | 9
    4  | 9 | 16
  ```

- **Input:** `steps`, a whole number.
- **Output:** an array of `[step, a, b]` rows, one for each step.
- **Constraints:** `0 <= steps <= 50`.
- **Example:**

  ```text
  Input:  reproduceTrace(4)
  Output: [[1, 3, 1], [2, 5, 4], [3, 7, 9], [4, 9, 16]]
  Input:  reproduceTrace(0)
  Output: []
  ```

- **Explanation:** Column `a` grows by 2 each step, so before step 1 it held 1. Column `b` grows by 3, 5, 7: each time by the value `a` held in the **row above**, so `b` is updated **first**, using the old `a`, and `a` afterwards. Before step 1, `b` held 0, since the first row has `b = 0 + 1`.
- **Hints:**
  - **Hint 1:** Look at how each column changes from one row to the next. What is the difference each time?
  - **Hint 2:** When `b` changes by 3, which `a` value is 3: the one in the same row, or the one in the row above?
  - **Hint 3:** Start with `a = 1` and `b = 0`. Each step: `b = b + a`, then `a = a + 2`, then record the row.
- **Starter code:**

  ```js
  function reproduceTrace(steps) {
    // TODO: return the [step, a, b] rows that continue the pattern of the table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Arrival Time

- **Difficulty:** Medium
- **Concepts:** restating the rules, carrying minutes into hours and hours into days, the exact output form
- **Problem description:** A train leaves at `departHour:departMinute` on a 24-hour clock and travels `durationMinutes`. Write `arrivalTime(departHour, departMinute, durationMinutes)`, which returns the arrival time as `HH:MM` with **two digits** for hour and minute. If the train arrives on a later day, add a space and `(+1 day)` or `(+2 days)` (and so on) after the time. Do it by hand first: change the departure to minutes since midnight, add the trip, then carry. 60 minutes make an hour and 24 hours make a day.
- **Input:** `departHour` (0 to 23), `departMinute` (0 to 59) and `durationMinutes`, whole numbers.
- **Output:** a string such as `'08:50'` or `'00:00 (+1 day)'`.
- **Constraints:** `0 <= durationMinutes <= 10000`.
- **Example:**

  ```text
  Input:  arrivalTime(8, 5, 45)
  Output: '08:50'
  Input:  arrivalTime(22, 30, 90)
  Output: '00:00 (+1 day)'
  Input:  arrivalTime(10, 0, 3000)
  Output: '12:00 (+2 days)'
  Input:  arrivalTime(23, 59, 0)
  Output: '23:59'
  ```

- **Explanation:** 8:05 plus 45 minutes is 8:50, written `08:50`. 22:30 plus 90 minutes is 24:00, which is `00:00` on the next day. 3000 minutes is 50 hours, which is 2 whole days plus 2 hours, so 10:00 becomes 12:00 two days later. A trip of 0 minutes gives the departure time and no day text.
- **Hints:**
  - **Hint 1:** Total minutes since midnight at departure is `departHour * 60 + departMinute`. Add the duration.
  - **Hint 2:** A day is 1440 minutes. How many whole days fit in the total, and what is left over?
  - **Hint 3:** Leftover `/ 60`, rounded down, is the hour; leftover `% 60` is the minute. `String(number).padStart(2, '0')` writes `5` as `'05'`. Add the day text only when the day count is above 0, and use `day` for 1 and `days` for more.
- **Starter code:**

  ```js
  function arrivalTime(departHour, departMinute, durationMinutes) {
    // TODO: return the arrival time as 'HH:MM', with a (+N day) text when needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Guessing Game Flowchart

- **Difficulty:** Medium
- **Concepts:** a flowchart with a loop, nested decisions and an early exit
- **Problem description:** In a guessing game the player has **at most 3 tries** to guess a secret number. After each guess the game says `'too low'`, `'too high'` or `'correct'`, and a correct guess ends the game at once. Translate the flowchart into `guessMessages(secret, guesses)`, where `guesses` lists the guesses the player makes, in order, and the function returns the messages the game says. Both `RETURN` boxes hand back `messages` and end the plan.

  ```text
                 ( START )
                     |
                     v
       [ tries = 0, messages = empty list ]
                     |
                     v
     +-->< tries < 3 ? >--no--> [ RETURN messages ]
     |         | yes
     |         v
     |  [ guess = guesses[tries] ]
     |         |
     |         v
     |  [ tries = tries + 1 ]
     |         |
     |         v
     |  < guess === secret ? >--yes--> [ ADD "correct" ] --> [ RETURN messages ]
     |         | no
     |         v
     |  < guess < secret ? >--yes--> [ ADD "too low" ]--+
     |         | no                                     |
     |         v                                        |
     |  [ ADD "too high" ]------------------------------+
     |                                                  |
     +--------------------------------------------------+
  ```

- **Input:** `secret`, a whole number; `guesses`, an array of whole numbers.
- **Output:** an array of messages (`'too low'`, `'too high'`, `'correct'`).
- **Constraints:** `guesses.length >= 3`; extra guesses beyond the third are never used.
- **Example:**

  ```text
  Input:  guessMessages(7, [3, 9, 7])
  Output: ['too low', 'too high', 'correct']
  Input:  guessMessages(7, [7, 1, 2])
  Output: ['correct']
  Input:  guessMessages(7, [1, 2, 3, 7])
  Output: ['too low', 'too low', 'too low']
  ```

- **Explanation:** In the first game 3 is below 7 (`too low`), 9 is above (`too high`), and the third try, 7, is correct. In the second game the first guess is right, so the plan leaves at once. In the third, three wrong tries use up the budget, so the top question answers no and the fourth guess is never made.
- **Hints:**
  - **Hint 1:** Which diamond is the loop's question, and which arrow goes back to it?
  - **Hint 2:** The middle diamond leaves the loop with `return`. The last diamond is an `if` / `else` that does not leave.
  - **Hint 3:** `while (tries < 3)`: read `guesses[tries]`, add 1 to `tries`, test for correct (push and return), otherwise push `'too low'` or `'too high'`. Return `messages` after the loop.
- **Starter code:**

  ```js
  function guessMessages(secret, guesses) {
    // TODO: follow the flowchart and return the list of messages
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Halve or Subtract Trace

- **Difficulty:** Medium
- **Concepts:** a loop with a branch, an unknown number of trips, a multi-column trace
- **Problem description:** The pseudocode below shrinks a number to zero. If the value is even it is halved; if it is odd, 1 is subtracted (which makes it even). Write `reduceToZeroRows(start)`, which returns the trace table with one row `[step, before, action, after]` per trip: the step number from 1, the value before the change, the text `'halve'` or `'subtract'`, and the value after. You do not know in advance how many trips there will be: the loop stops when the value reaches 0.

  ```text
  SET value TO start
  SET step TO 0
  WHILE value > 0
      SET before TO value
      IF value is even
          SET value TO value / 2
          SET action TO "halve"
      ELSE
          SET value TO value - 1
          SET action TO "subtract"
      SET step TO step + 1
      RECORD [step, before, action, value]
  ```

- **Input:** `start`, a whole number.
- **Output:** an array of `[step, before, action, after]` rows.
- **Constraints:** `0 <= start <= 100000`.
- **Example:**

  ```text
  Input:  reduceToZeroRows(6)
  Output: [[1, 6, 'halve', 3], [2, 3, 'subtract', 2], [3, 2, 'halve', 1], [4, 1, 'subtract', 0]]
  Input:  reduceToZeroRows(1)
  Output: [[1, 1, 'subtract', 0]]
  Input:  reduceToZeroRows(0)
  Output: []
  ```

- **Explanation:** 6 is even, so it is halved to 3. 3 is odd: subtract 1 to get 2. 2 is halved to 1, and 1 minus 1 is 0, which stops the loop. A start of 0 fails the first check, so there are no rows. Notice that `before` must be saved **before** the value changes; afterwards it is gone.
- **Hints:**
  - **Hint 1:** Which values must be remembered between trips, and which only for one row?
  - **Hint 2:** Save `before = value` as the first line of the body.
  - **Hint 3:** One `if` / `else` changes `value` and sets `action`; then count the step and push the row.
- **Starter code:**

  ```js
  function reduceToZeroRows(start) {
    // TODO: return the [step, before, action, after] rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Bus Route Simulation

- **Difficulty:** Medium
- **Concepts:** a capacity rule, order of events within one stop, a multi-column trace
- **Problem description:** A bus holds at most `capacity` passengers and starts empty. At each stop, first `getOff` passengers leave; then up to the number of free seats of the `wantOn` waiting passengers board, and the rest are **refused** and stay behind. Write `busRoute(capacity, stops)`, where `stops` is an array of `[getOff, wantOn]` pairs. Return one row `[stop, off, boarded, refused, onBoard]` per stop, with `stop` counting from 1 and `onBoard` the number of passengers **after** that stop. Free seats are counted **after** the passengers have got off.
- **Input:** `capacity`, a whole number; `stops`, an array of `[getOff, wantOn]` pairs.
- **Output:** an array of `[stop, off, boarded, refused, onBoard]` rows.
- **Constraints:** `1 <= capacity <= 100`; at most 50 stops; `getOff` is never more than the number on board; all numbers are whole numbers from 0 to 100.
- **Example:**

  ```text
  Input:  busRoute(10, [[0, 6], [2, 7], [5, 3]])
  Output: [[1, 0, 6, 0, 6], [2, 2, 6, 1, 10], [3, 5, 3, 0, 8]]
  Input:  busRoute(3, [[0, 5]])
  Output: [[1, 0, 3, 2, 3]]
  Input:  busRoute(5, [])
  Output: []
  ```

- **Explanation:** Stop 1: nobody leaves and 6 board, so 6 are on. Stop 2: 2 leave (4 left), so 6 seats are free; 7 want on, 6 fit and 1 is refused, so the bus is full with 10. Stop 3: 5 leave (5 left), 5 seats are free, 3 board: 8. In the second example the bus has only 3 seats, so 3 board and 2 are refused.
- **Hints:**
  - **Hint 1:** Make a table with the columns stop, off, free seats, boarded, refused, on board and fill it for the first example.
  - **Hint 2:** The number of free seats is `capacity` minus the passengers **after** the others have got off.
  - **Hint 3:** `boarded` is the smaller of the free seats and `wantOn` (`Math.min`); `refused` is what is left of `wantOn`.
- **Starter code:**

  ```js
  function busRoute(capacity, stops) {
    // TODO: return one [stop, off, boarded, refused, onBoard] row per stop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: To-Do Session

- **Difficulty:** Medium
- **Concepts:** simulating a command session, state that lasts between commands, parsing text commands
- **Problem description:** A tiny to-do program keeps a list of items, each with a text and a done mark. Write `todoSession(commands)`, which runs the command texts and returns the lines the program prints, in order:
  - `'add <text>'` adds an item with the text after the first space, not done. It prints nothing.
  - `'done <number>'` marks item `<number>` (counted from 1) as done and prints nothing. If there is no such item it prints `error: no item <number>`.
  - `'show'` prints one line per item, `1. [ ] buy milk` (not done) or `2. [x] call Ana` (done), or `(empty)` if there are no items.

  State matters: each command depends on all the commands before it.
- **Input:** `commands`, an array of strings.
- **Output:** an array of the printed lines.
- **Constraints:** every command is `'add ...'` (with non-empty text), `'done ...'` (followed by a whole number from 1 to 100) or exactly `'show'`; at most 100 commands.
- **Example:**

  ```text
  Input:  todoSession(['add buy milk', 'add call Ana', 'done 2', 'show'])
  Output: ['1. [ ] buy milk', '2. [x] call Ana']
  Input:  todoSession(['show'])
  Output: ['(empty)']
  Input:  todoSession(['add a', 'done 5'])
  Output: ['error: no item 5']
  Input:  todoSession(['add a', 'show', 'done 1', 'show'])
  Output: ['1. [ ] a', '1. [x] a']
  ```

- **Explanation:** In the first session two items are added, item 2 is marked done, and `show` prints both. In the last, the same item is shown before and after it is marked done, so the commands before a `show` change what it prints. Item 5 does not exist when only one item has been added, so that command prints an error line and changes nothing.
- **Hints:**
  - **Hint 1:** What must the program remember between commands? A list of items, and the lines to print.
  - **Hint 2:** Each item can be an object such as `{ text: 'buy milk', done: false }`. The text of `'add buy milk'` is `command.slice(4)`.
  - **Hint 3:** Test each command with `startsWith('add ')`, `startsWith('done ')` and `=== 'show'`. A valid item number is from 1 to `items.length`.
- **Starter code:**

  ```js
  function todoSession(commands) {
    // TODO: run the commands; return the printed lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can restate a problem as given, expected, rules and constraints, and let the examples settle unclear wording.
- [ ] I can translate pseudocode into JavaScript line by line, and say why `FOR i FROM a TO b` needs `<=`.
- [ ] I can return a trace table as an array of rows for a `for`, a `while` and a `REPEAT ... UNTIL` loop, and say when each row is recorded.
- [ ] I can trace `break`, `continue` and an `if` / `else` inside a loop and record which branch ran.
- [ ] I can predict what a procedure prints by following it, including what indentation puts inside a loop.
- [ ] I can read a text flowchart, find the loop-back arrow and the exits, and turn it into code.
- [ ] I can split a problem into small named functions and test each one alone.
- [ ] I can find the first row where two tables differ and explain what the code did wrong there.
- [ ] I can simulate a described procedure (a bank, a robot, a tiny machine) and stop at the step where it goes wrong.
- [ ] I can notice repeated work in a trace table and remove it.

## Solutions and Explanations

### Solution 01: Tip Total

```js
const assert = require('node:assert/strict');

function tipTotal(bill, tipPercent) {
  const tip = bill * tipPercent / 100;
  const total = bill + tip;
  return total;
}

assert.equal(tipTotal(80, 15), 92);
assert.equal(tipTotal(0, 20), 0); // edge case: nothing to tip on
assert.equal(tipTotal(50, 0), 50); // edge case: a 0 percent tip changes nothing
assert.equal(tipTotal(200, 10), 220); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** Each pseudocode line becomes one JavaScript line. Both boxes are `const` because neither is changed after it is set. The order matters: `total` reads `tip`, so `tip` must be set first. `bill * tipPercent / 100` is worked out from left to right.

**Dry run:** the call `tipTotal(80, 15)`.

| Step | Line that runs | `bill` | `tipPercent` | `tip` | `total` |
|---|---|---|---|---|---|
| start | the call | 80 | 15 | (none) | (none) |
| 1 | `SET tip TO bill * tipPercent / 100` | 80 | 15 | 12 | (none) |
| 2 | `SET total TO bill + tip` | 80 | 15 | 12 | 92 |
| 3 | `RETURN total` | 80 | 15 | 12 | 92 handed back |

**Time complexity:** O(1). Three arithmetic steps, whatever the numbers are.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A bill of 0 gives a tip of 0 and a total of 0. A tip percentage of 0 returns the bill unchanged.

**Additional test:** `tipTotal(200, 10)` returns `220` (also asserted in the code above).

### Solution 02: Follow the Reassignments

```js
const assert = require('node:assert/strict');

function traceReassign(start) {
  const values = [];
  let x = start;
  values.push(x);
  x = x * 2;
  values.push(x);
  x = x + 3;
  values.push(x);
  x = x * 2;
  values.push(x);
  return values;
}

assert.deepEqual(traceReassign(4), [4, 8, 11, 22]);
assert.deepEqual(traceReassign(0), [0, 0, 3, 6]); // edge case: zero
assert.deepEqual(traceReassign(-2), [-2, -4, -1, -2]); // additional test: a negative start
console.log('Solution 02: all tests passed');
```

**Approach:** One box `x` is changed four times, so it is a `let`. After each of the four pseudocode lines the code records `x` with `push`. Every line reads the **current** value of `x`, which the line above has just left behind. That is why the last line doubles `11`, not `3`.

**Dry run:** the call `traceReassign(4)`.

| Line that runs | `x` after | `values` after |
|---|---|---|
| `let x = start;` then `push` | 4 | `[4]` |
| `x = x * 2;` then `push` | 8 | `[4, 8]` |
| `x = x + 3;` then `push` | 11 | `[4, 8, 11]` |
| `x = x * 2;` then `push` | 22 | `[4, 8, 11, 22]` |

**Time complexity:** O(1). Always exactly four lines of work.

**Space complexity:** O(1) auxiliary (the returned array always holds four numbers).

**Edge cases:** `start = 0` stays 0 until the `+ 3`. Negative starts work the same way: `-2` gives `-4`, then `-1`, then `-2`.

**Additional test:** `traceReassign(-2)` returns `[-2, -4, -1, -2]` (also asserted in the code above).

### Solution 03: Is It a Valid Percentage

```js
const assert = require('node:assert/strict');

function isValidPercentage(value) {
  const isWhole = value % 1 === 0;
  const isInRange = value >= 0 && value <= 100;
  return isWhole && isInRange;
}

assert.equal(isValidPercentage(50), true);
assert.equal(isValidPercentage(100), true); // the upper end counts
assert.equal(isValidPercentage(0), true); // the lower end counts
assert.equal(isValidPercentage(12.5), false);
assert.equal(isValidPercentage(101), false);
assert.equal(isValidPercentage(-1), false); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The constraint sentence is split into its words, and each word becomes a test: "whole" is `value % 1 === 0`, "from 0" is `value >= 0` (zero counts, so `>=`), "to 100" is `value <= 100`. Giving the two parts names, `isWhole` and `isInRange`, makes the final line read like the sentence.

**Dry run:** several calls, one row each.

| Call | `isWhole` | `isInRange` | Returned |
|---|---|---|---|
| `isValidPercentage(50)` | `50 % 1 === 0`: true | true | true |
| `isValidPercentage(100)` | true | `100 <= 100`: true | true |
| `isValidPercentage(12.5)` | `0.5 === 0`: false | true | false |
| `isValidPercentage(101)` | true | `101 <= 100`: false | false |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The two ends, 0 and 100, are valid. `-1 % 1` is `-0`, and `-0 === 0` is true, so `-1` counts as whole, but it fails the range test.

**Additional test:** `isValidPercentage(-1)` returns `false` (also asserted in the code above).

### Solution 04: Read the Rule Words

```js
const assert = require('node:assert/strict');

function phraseHolds(value, phrase, limit) {
  if (phrase === 'at least') {
    return value >= limit;
  }
  if (phrase === 'more than') {
    return value > limit;
  }
  if (phrase === 'at most') {
    return value <= limit;
  }
  if (phrase === 'fewer than') {
    return value < limit;
  }
  return value === limit; // the only phrase left is 'exactly'
}

assert.equal(phraseHolds(18, 'at least', 18), true);
assert.equal(phraseHolds(18, 'more than', 18), false);
assert.equal(phraseHolds(5, 'fewer than', 5), false);
assert.equal(phraseHolds(5, 'at most', 5), true);
assert.equal(phraseHolds(7, 'exactly', 7), true);
assert.equal(phraseHolds(8, 'exactly', 7), false); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Each phrase maps to one comparison. "At least" and "at most" include the limit, so they use `>=` and `<=`; "more than" and "fewer than" leave the limit out, so they use `>` and `<`. The chain checks the phrase first and returns as soon as it finds the match.

**Dry run:** the call `phraseHolds(18, 'more than', 18)`.

| Step | Check | Result |
|---|---|---|
| 1 | `phrase === 'at least'` | false, keep going |
| 2 | `phrase === 'more than'` | true, so return `18 > 18` |
| 3 | `18 > 18` | false, handed back |

**Time complexity:** O(1). At most five checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers are the interesting case, since that is where "at least" and "more than" disagree. Negative values and decimals use the same comparisons.

**Additional test:** `phraseHolds(8, 'exactly', 7)` returns `false` (also asserted in the code above).

### Solution 05: Trace Table of a Sum Loop

```js
const assert = require('node:assert/strict');

function traceSumRows(n) {
  const rows = [];
  let total = 0;
  for (let i = 1; i <= n; i++) {
    total = total + i;
    rows.push([i, total]);
  }
  return rows;
}

assert.deepEqual(traceSumRows(4), [[1, 1], [2, 3], [3, 6], [4, 10]]);
assert.deepEqual(traceSumRows(0), []); // edge case: no trips, no rows
assert.deepEqual(traceSumRows(1), [[1, 1]]);
assert.deepEqual(traceSumRows(5)[4], [5, 15]); // additional test: the last row
console.log('Solution 05: all tests passed');
```

**Approach:** `FOR i FROM 1 TO n` includes `n`, so the loop uses `i <= n`. The row is pushed **after** `total` changes, as the pseudocode says, so each row shows the total including that trip. The empty table and `total` are created before the loop.

**Dry run:** the call `traceSumRows(3)`.

| Check | `i` | `i <= 3`? | `total` after the body | Row pushed |
|---|---|---|---|---|
| 1 | 1 | true | 1 | `[1, 1]` |
| 2 | 2 | true | 3 | `[2, 3]` |
| 3 | 3 | true | 6 | `[3, 6]` |
| 4 | 4 | false | 6 | (none) |

It returns `[[1, 1], [2, 3], [3, 6]]`.

**Time complexity:** O(n), where n is the input. One trip and one row per number.

**Space complexity:** O(n) for the returned table (n rows). Auxiliary space beyond the result is O(1).

**Edge cases:** `n = 0` gives `[]` because the first check already fails. `n = 1` gives exactly one row.

**Additional test:** `traceSumRows(5)[4]` is `[5, 15]` (also asserted in the code above).

### Solution 06: Trace the Lamp Oil

```js
const assert = require('node:assert/strict');

function traceLampChecks(start) {
  const rows = [];
  let level = start;
  let check = 1;
  while (level > 0) {
    rows.push([check, level, true]);
    level = level - 15;
    check = check + 1;
  }
  rows.push([check, level, false]); // the failing check that ends the loop
  return rows;
}

assert.deepEqual(traceLampChecks(40), [[1, 40, true], [2, 25, true], [3, 10, true], [4, -5, false]]);
assert.deepEqual(traceLampChecks(0), [[1, 0, false]]); // edge case: the first check fails
assert.deepEqual(traceLampChecks(15), [[1, 15, true], [2, 0, false]]); // additional test: lands exactly on 0
console.log('Solution 06: all tests passed');
```

**Approach:** Every check of the `WHILE` test gets a row. Inside the loop the test has just been true, so the row is pushed with `true` **before** the body changes `level`, and `check` counts up once per trip. When the loop ends, one more check has happened, the one that failed, and it is recorded after the loop with the final `level`.

**Dry run:** the call `traceLampChecks(40)`.

| `check` | `level` at the check | `level > 0`? | Row pushed | `level` after the body |
|---|---|---|---|---|
| 1 | 40 | true | `[1, 40, true]` | 25 |
| 2 | 25 | true | `[2, 25, true]` | 10 |
| 3 | 10 | true | `[3, 10, true]` | -5 |
| 4 | -5 | false | `[4, -5, false]` (after the loop) | -5 |

**Time complexity:** O(n), where n is `start`: about `start / 15` trips, so the work grows in step with the input.

**Space complexity:** O(n) for the returned rows (auxiliary space beyond the result is O(1)).

**Edge cases:** `start = 0` returns one row, the failing check. A level that lands exactly on 0 (`start = 15`) also stops, because the test is `> 0`.

**Additional test:** `traceLampChecks(15)` returns `[[1, 15, true], [2, 0, false]]` (also asserted in the code above).

### Solution 07: Indentation Is Meaning

```js
const assert = require('node:assert/strict');

function printedByLoop(n) {
  const shown = [];
  shown.push('Counting');
  for (let i = 1; i <= n; i++) {
    shown.push(i);
    shown.push('tick');
  }
  shown.push('Done');
  return shown;
}

assert.deepEqual(printedByLoop(2), ['Counting', 1, 'tick', 2, 'tick', 'Done']);
assert.deepEqual(printedByLoop(0), ['Counting', 'Done']); // edge case: the loop never runs
assert.deepEqual(printedByLoop(1), ['Counting', 1, 'tick', 'Done']); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Each `SHOW` becomes a `push` onto an array, so the "printed" output can be returned and tested. The two lines indented under `FOR` go inside the loop body; the unindented `Counting` goes before the loop and `Done` after it. Moving `Done` one level in would put it inside the loop and repeat it.

**Dry run:** the call `printedByLoop(2)`.

| Step | Line that runs | `i` | `shown` after |
|---|---|---|---|
| 1 | `SHOW "Counting"` | | `['Counting']` |
| 2 | trip 1: `SHOW i`, `SHOW "tick"` | 1 | `['Counting', 1, 'tick']` |
| 3 | trip 2: `SHOW i`, `SHOW "tick"` | 2 | `['Counting', 1, 'tick', 2, 'tick']` |
| 4 | check `3 <= 2` fails | 3 | (unchanged) |
| 5 | `SHOW "Done"` | | `['Counting', 1, 'tick', 2, 'tick', 'Done']` |

**Time complexity:** O(n), where n is the input: two pushes per trip.

**Space complexity:** O(n) for the returned array, which holds 2n + 2 values. Auxiliary space beyond the result is O(1).

**Edge cases:** `n = 0` still shows the two unindented lines.

**Additional test:** `printedByLoop(1)` returns `['Counting', 1, 'tick', 'Done']` (also asserted in the code above).

### Solution 08: Which Branch Ran

```js
const assert = require('node:assert/strict');

function printedByBranch(score) {
  const shown = [];
  shown.push('Result:');
  if (score >= 90) {
    shown.push('excellent');
  } else if (score >= 60) {
    shown.push('pass');
  } else {
    shown.push('retry');
  }
  shown.push('Thanks');
  return shown;
}

assert.deepEqual(printedByBranch(95), ['Result:', 'excellent', 'Thanks']);
assert.deepEqual(printedByBranch(60), ['Result:', 'pass', 'Thanks']); // boundary of the second test
assert.deepEqual(printedByBranch(59), ['Result:', 'retry', 'Thanks']);
assert.deepEqual(printedByBranch(90), ['Result:', 'excellent', 'Thanks']); // additional test: boundary of the first
console.log('Solution 08: all tests passed');
```

**Approach:** The `if` / `else if` / `else` chain runs exactly one branch: JavaScript checks the tests from the top and stops at the first true one. That is why 95, which also satisfies `>= 60`, shows only `excellent`. The two `push` lines outside the chain run for every score.

**Dry run:** the call `printedByBranch(95)`.

| Step | Line that runs | Test asked | `shown` after |
|---|---|---|---|
| 1 | `SHOW "Result:"` | | `['Result:']` |
| 2 | `IF score >= 90` | `95 >= 90`: yes | `['Result:']` |
| 3 | `SHOW "excellent"` | the other branches are skipped | `['Result:', 'excellent']` |
| 4 | `SHOW "Thanks"` | | `['Result:', 'excellent', 'Thanks']` |

**Time complexity:** O(1). At most two comparisons and three pushes.

**Space complexity:** O(1) auxiliary (the result always has three items).

**Edge cases:** The boundaries 90 and 60 belong to the **upper** branch because the tests use `>=`. If the tests were written lowest-first (`>= 60` before `>= 90`), every score of 60 or more would show `pass`.

**Additional test:** `printedByBranch(90)` returns `['Result:', 'excellent', 'Thanks']` (also asserted in the code above).

### Solution 09: Shipping Flowchart

```js
const assert = require('node:assert/strict');

function shippingFee(weight) {
  let fee;
  if (weight <= 1) {
    fee = 5;
  } else if (weight <= 5) {
    fee = 8;
  } else {
    fee = 12;
  }
  return fee;
}

assert.equal(shippingFee(0.5), 5);
assert.equal(shippingFee(1), 5); // boundary: the first question is "at most 1"
assert.equal(shippingFee(5), 8); // boundary of the second question
assert.equal(shippingFee(5.5), 12);
assert.equal(shippingFee(100), 12); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** The two diamonds become `if` and `else if`; the `no` arrow of the first leads to the second question, which is exactly what `else if` means. The path that answers no twice is the final `else`. `let fee;` creates the box before the choice, and the single `return fee;` is the shared `[ RETURN fee ]` box where all three paths meet.

**Dry run:** the call `shippingFee(5)`.

| Step | Flowchart box | Answer | `fee` |
|---|---|---|---|
| 1 | `( START )` | | (not set) |
| 2 | `< weight <= 1 ? >` | `5 <= 1`: no | (not set) |
| 3 | `< weight <= 5 ? >` | `5 <= 5`: yes | (not set) |
| 4 | `[ fee = 8 ]` | | 8 |
| 5 | `[ RETURN fee ]` | | 8 handed back |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exactly 1 and exactly 5 land on the cheaper side because the diamonds use `<=`. Very heavy parcels fall to 12.

**Additional test:** `shippingFee(100)` returns `12` (also asserted in the code above).

### Solution 10: Days to Finish the Book

```js
const assert = require('node:assert/strict');

function daysToFinishBook(totalPages, pagesPerDay) {
  let pagesRead = 0;
  let days = 0;
  while (pagesRead < totalPages) {
    pagesRead = pagesRead + pagesPerDay;
    days = days + 1;
  }
  return days;
}

assert.equal(daysToFinishBook(100, 30), 4);
assert.equal(daysToFinishBook(90, 30), 3); // exactly finished: no extra day
assert.equal(daysToFinishBook(0, 10), 0); // edge case: nothing to read
assert.equal(daysToFinishBook(1, 500), 1); // additional test: one short day
console.log('Solution 10: all tests passed');
```

**Approach:** The flowchart's `[ pagesRead = 0, days = 0 ]` box is the two starting lines. The diamond is the `while` condition, because an arrow comes back to it: the question is asked before the first trip and again after each one. The two boxes on the `yes` path, in order, are the body. The `no` arrow leaves the loop to `return days`.

**Dry run:** the call `daysToFinishBook(100, 30)`.

| Check | `pagesRead` | `pagesRead < 100`? | `pagesRead` after | `days` after |
|---|---|---|---|---|
| 1 | 0 | yes | 30 | 1 |
| 2 | 30 | yes | 60 | 2 |
| 3 | 60 | yes | 90 | 3 |
| 4 | 90 | yes | 120 | 4 |
| 5 | 120 | no | 120 | 4 |

**Time complexity:** O(totalPages / pagesPerDay): one trip per day, and the number of days is the quotient rounded up.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `totalPages = 0` makes the first question fail, so the answer is 0 without any trip. When the pages divide exactly (90 and 30), the loop stops at once and no extra day is counted.

**Additional test:** `daysToFinishBook(1, 500)` returns `1` (also asserted in the code above).

### Solution 11: Arrow Join

```js
const assert = require('node:assert/strict');

function arrowJoin(words) {
  let result = '';
  for (let position = 0; position < words.length; position++) {
    if (position !== 0) {
      result = result + ' -> ';
    }
    result = result + words[position];
  }
  return result;
}

assert.equal(arrowJoin(['a', 'b', 'c']), 'a -> b -> c');
assert.equal(arrowJoin(['solo']), 'solo');
assert.equal(arrowJoin([]), ''); // edge case: nothing to join
assert.equal(arrowJoin(['x', 'y']), 'x -> y'); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** `FROM 0 TO (number of words) - 1` and `position < words.length` visit the same positions, so the pseudocode translates line for line. The `IF` is what makes the arrow a **separator**: it is added before every word except the one at position 0. The text is built on the same box `result`, which starts empty.

**Dry run:** the call `arrowJoin(['a', 'b', 'c'])`.

| Trip | `position` | `position !== 0`? | `result` after |
|---|---|---|---|
| 1 | 0 | no | `'a'` |
| 2 | 1 | yes: add `' -> '` first | `'a -> b'` |
| 3 | 2 | yes | `'a -> b -> c'` |
| check | 3 | `3 < 3` is false, so the loop ends | `'a -> b -> c'` |

**Time complexity:** O(n), where n is the number of words (counting each string join as one step; the text itself grows with the total length of the words).

**Space complexity:** O(n) for the result, which holds every word. Auxiliary space beyond the result is O(1).

**Edge cases:** An empty array returns `''`. One word returns the word alone, because the `IF` never fires.

**Additional test:** `arrowJoin(['x', 'y'])` returns `'x -> y'` (also asserted in the code above).

### Solution 12: Trace Until the First Multiple

```js
const assert = require('node:assert/strict');

function traceToFirstMultiple(start, divisor) {
  const rows = [];
  for (let i = start; i <= 1000; i++) {
    const isMultiple = i % divisor === 0;
    rows.push([i, isMultiple]); // recorded before the test, so the last row exists
    if (isMultiple) {
      break;
    }
  }
  return rows;
}

assert.deepEqual(traceToFirstMultiple(7, 5), [[7, false], [8, false], [9, false], [10, true]]);
assert.deepEqual(traceToFirstMultiple(10, 5), [[10, true]]); // edge case: start on a multiple
assert.deepEqual(traceToFirstMultiple(1, 1), [[1, true]]); // every number is a multiple of 1
assert.deepEqual(traceToFirstMultiple(3, 4), [[3, false], [4, true]]); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The loop header is the pseudocode's `FOR i FROM start TO 1000`. The row is pushed first and the `IF` comes after, exactly as in the pseudocode, so the trip that finds a multiple still records itself. `break` is `STOP THE LOOP`: it leaves the whole loop, not just this trip. With the constraints a multiple always appears long before 1000.

**Dry run:** the call `traceToFirstMultiple(7, 5)`.

| Trip | `i` | `isMultiple` | Row pushed | Action |
|---|---|---|---|---|
| 1 | 7 | false | `[7, false]` | continue |
| 2 | 8 | false | `[8, false]` | continue |
| 3 | 9 | false | `[9, false]` | continue |
| 4 | 10 | true | `[10, true]` | `break` |

**Time complexity:** O(d), where d is the distance from `start` to the first multiple (at most `divisor` trips). Each trip does constant work.

**Space complexity:** O(d) for the returned rows.

**Edge cases:** Starting on a multiple gives a single row. A `divisor` of 1 stops at once, because every number is a multiple of 1.

**Additional test:** `traceToFirstMultiple(3, 4)` returns `[[3, false], [4, true]]` (also asserted in the code above).

### Solution 13: Trace With Skipping

```js
const assert = require('node:assert/strict');

function traceSkipThrees(limit) {
  const rows = [];
  let total = 0;
  for (let i = 1; i <= limit; i++) {
    if (i % 3 === 0) {
      continue; // the two lines below do not run for this trip
    }
    total = total + i;
    rows.push([i, total]);
  }
  return rows;
}

assert.deepEqual(traceSkipThrees(7), [[1, 1], [2, 3], [4, 7], [5, 12], [7, 19]]);
assert.deepEqual(traceSkipThrees(2), [[1, 1], [2, 3]]);
assert.deepEqual(traceSkipThrees(0), []); // edge case: no trips
assert.deepEqual(traceSkipThrees(3), [[1, 1], [2, 3]]); // additional test: the last trip is skipped
console.log('Solution 13: all tests passed');
```

**Approach:** `SKIP TO THE NEXT TRIP` is `continue`: the rest of the body is skipped, and the `for` loop still moves on to the next `i`. Because `RECORD` is **after** the skip, a skipped trip adds nothing to `total` and leaves no row. If `RECORD` were placed before the `IF`, there would be a row for every number.

**Dry run:** the call `traceSkipThrees(7)`.

| Trip | `i` | multiple of 3? | `total` after | Row pushed |
|---|---|---|---|---|
| 1 | 1 | no | 1 | `[1, 1]` |
| 2 | 2 | no | 3 | `[2, 3]` |
| 3 | 3 | yes: skip | 3 | (none) |
| 4 | 4 | no | 7 | `[4, 7]` |
| 5 | 5 | no | 12 | `[5, 12]` |
| 6 | 6 | yes: skip | 12 | (none) |
| 7 | 7 | no | 19 | `[7, 19]` |

**Time complexity:** O(n), where n is `limit`: one trip per number.

**Space complexity:** O(n) for the rows (about two thirds of n rows).

**Edge cases:** `limit = 0` has no trips and no rows. When the last number is a multiple of 3, the final trip leaves no row.

**Additional test:** `traceSkipThrees(3)` returns `[[1, 1], [2, 3]]` (also asserted in the code above).

### Solution 14: Trace Two Boxes in Order

```js
const assert = require('node:assert/strict');

function traceMotion(steps) {
  const rows = [];
  let position = 0;
  let speed = 5;
  for (let step = 1; step <= steps; step++) {
    position = position + speed; // uses the speed from the start of this step
    speed = speed - 1;
    rows.push([step, position, speed]);
  }
  return rows;
}

assert.deepEqual(traceMotion(4), [[1, 5, 4], [2, 9, 3], [3, 12, 2], [4, 14, 1]]);
assert.deepEqual(traceMotion(0), []); // edge case: no steps
assert.deepEqual(traceMotion(7)[6], [7, 14, -2]); // additional test: the cyclist rolls backwards
console.log('Solution 14: all tests passed');
```

**Approach:** The two `SET` lines depend on each other, so their order is part of the meaning. `position` is updated first, with the speed the cyclist had at the start of the step, and only then does `speed` drop. The row is pushed after both, so it shows the values at the **end** of the step. Past step 5 the speed becomes negative, and the position starts to decrease.

**Dry run:** the call `traceMotion(4)`.

| Step | `position` before | `speed` before | `position` after | `speed` after | Row pushed |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 5 | 4 | `[1, 5, 4]` |
| 2 | 5 | 4 | 9 | 3 | `[2, 9, 3]` |
| 3 | 9 | 3 | 12 | 2 | `[3, 12, 2]` |
| 4 | 12 | 2 | 14 | 1 | `[4, 14, 1]` |

**Time complexity:** O(n), where n is `steps`.

**Space complexity:** O(n) for the rows.

**Edge cases:** `steps = 0` returns `[]`. Swapping the two `SET` lines would make step 1 give `[1, 4, 4]`, which is wrong.

**Additional test:** `traceMotion(7)[6]` is `[7, 14, -2]` (also asserted in the code above).

### Solution 15: Trace Over an Array

```js
const assert = require('node:assert/strict');

function traceRises(numbers) {
  const rows = [];
  for (let position = 0; position < numbers.length; position++) {
    const item = numbers[position];
    let isHigher;
    if (position === 0) {
      isHigher = false; // nothing comes before the first item
    } else {
      isHigher = item > numbers[position - 1];
    }
    rows.push([position, item, isHigher]);
  }
  return rows;
}

assert.deepEqual(traceRises([3, 5, 4, 8]), [[0, 3, false], [1, 5, true], [2, 4, false], [3, 8, true]]);
assert.deepEqual(traceRises([2, 2]), [[0, 2, false], [1, 2, false]]); // equal is not higher
assert.deepEqual(traceRises([]), []); // edge case
assert.deepEqual(traceRises([7]), [[0, 7, false]]); // additional test: one item
console.log('Solution 15: all tests passed');
```

**Approach:** The loop walks the **positions** (not the items directly), because the comparison needs the item at `position - 1`. The first position has no neighbour to its left, so the `IF` decides its answer without looking at `numbers[-1]`, which would be `undefined`. Everything else is a plain comparison with the item before.

**Dry run:** the call `traceRises([3, 5, 4, 8])`.

| `position` | `item` | Item before | `isHigher` | Row pushed |
|---|---|---|---|---|
| 0 | 3 | (none) | false | `[0, 3, false]` |
| 1 | 5 | 3 | true | `[1, 5, true]` |
| 2 | 4 | 5 | false | `[2, 4, false]` |
| 3 | 8 | 4 | true | `[3, 8, true]` |

**Time complexity:** O(n), where n is the number of items: one comparison each.

**Space complexity:** O(n) for the rows.

**Edge cases:** An empty array returns `[]`. A single item returns one row with `false`. Equal neighbours give `false`.

**Additional test:** `traceRises([7])` returns `[[0, 7, false]]` (also asserted in the code above).

### Solution 16: Trace Building a Text

```js
const assert = require('node:assert/strict');

function traceBuildReversed(text) {
  const rows = [];
  let built = '';
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    built = character + built; // the new character goes in FRONT
    rows.push([index, character, built]);
  }
  return rows;
}

assert.deepEqual(traceBuildReversed('abc'), [[0, 'a', 'a'], [1, 'b', 'ba'], [2, 'c', 'cba']]);
assert.deepEqual(traceBuildReversed('x'), [[0, 'x', 'x']]);
assert.deepEqual(traceBuildReversed(''), []); // edge case: no trips
assert.equal(traceBuildReversed('stop')[3][2], 'pots'); // additional test: the last row holds the reversal
console.log('Solution 16: all tests passed');
```

**Approach:** The text box `built` starts as `''` and is rebuilt on every trip as `character + built`: because the new character is on the **left** of the `+`, it lands in front of everything collected so far. The row is pushed after `built` changes, so it records the new value. The last row's `built` is the whole text backwards.

**Dry run:** the call `traceBuildReversed('abc')`.

| Trip | `index` | `character` | `built` before | `built` after | Row pushed |
|---|---|---|---|---|---|
| 1 | 0 | `'a'` | `''` | `'a'` | `[0, 'a', 'a']` |
| 2 | 1 | `'b'` | `'a'` | `'ba'` | `[1, 'b', 'ba']` |
| 3 | 2 | `'c'` | `'ba'` | `'cba'` | `[2, 'c', 'cba']` |

**Time complexity:** O(n²) in the worst case, where n is `text.length`: each join may copy the text built so far. For n up to 50 this is instant, and engines often optimise string joins, so real time is usually better.

**Space complexity:** O(n²) for the returned rows, because each row stores a text of up to n characters. Auxiliary space beyond the result is O(1).

**Edge cases:** An empty text returns `[]`. One character returns one row.

**Additional test:** `traceBuildReversed('stop')[3][2]` is `'pots'` (also asserted in the code above).

### Solution 17: Helpers in Order

```js
const assert = require('node:assert/strict');

function applyCoupon(price) {
  if (price < 10) {
    return 0;
  }
  return price - 10;
}

function addDelivery(price) {
  return price + 4;
}

function finalCharge(price) {
  const afterCoupon = applyCoupon(price);
  const withDelivery = addDelivery(afterCoupon);
  return withDelivery;
}

assert.equal(finalCharge(30), 24);
assert.equal(finalCharge(6), 4);
assert.equal(finalCharge(0), 4); // edge case: free item, delivery still charged
assert.equal(finalCharge(10), 4); // additional test: the coupon takes the price to exactly 0
console.log('Solution 17: all tests passed');
```

**Approach:** Each `SET` line becomes one call, and the **result** of the first call is the **argument** of the second: `addDelivery(afterCoupon)`, not `addDelivery(price)`. The order is part of the rules. Because `applyCoupon` stops at 0, coupon-then-delivery gives 4 for a price of 6, while delivery-then-coupon would give 0.

**Dry run:** the call `finalCharge(6)`.

| Step | Line that runs | `price` | `afterCoupon` | `withDelivery` |
|---|---|---|---|---|
| start | the call | 6 | (none) | (none) |
| 1 | `applyCoupon(6)`: `6 < 10`, so it returns 0 | 6 | 0 | (none) |
| 2 | `addDelivery(0)` returns `0 + 4` | 6 | 0 | 4 |
| 3 | `RETURN withDelivery` | 6 | 0 | 4 handed back |

**Time complexity:** O(1). Two calls, each with a constant number of steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A price of 0 or under 10 is held at 0 by the coupon before the delivery is added. A price of exactly 10 reaches 0 through the subtraction branch.

**Additional test:** `finalCharge(10)` returns `4` (also asserted in the code above).

### Solution 18: Let the Examples Decide

```js
const assert = require('node:assert/strict');

function qualifiesForDiscount(orderTotal) {
  const aboveLowEnd = orderTotal >= 100; // 100 itself qualifies
  const belowHighEnd = orderTotal < 200; // 200 itself does not
  return aboveLowEnd && belowHighEnd;
}

assert.equal(qualifiesForDiscount(99.99), false);
assert.equal(qualifiesForDiscount(100), true);
assert.equal(qualifiesForDiscount(199.99), true);
assert.equal(qualifiesForDiscount(200), false);
assert.equal(qualifiesForDiscount(150), true); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** First read what the examples say at the two boundaries. `100 -> true` means the lower end is included, so the test is `>=`. `200 -> false` means the upper end is excluded, so the test is `<`. A range that includes its start but not its end is called **half-open**, and it is common in programming. The two named parts make the final line read like the rule.

**Dry run:** the four example calls, one row each.

| Call | `orderTotal >= 100` | `orderTotal < 200` | Returned |
|---|---|---|---|
| `99.99` | false | true | false |
| `100` | true | true | true |
| `199.99` | true | true | true |
| `200` | true | false | false |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The two boundary values, 100 and 200, are exactly where wrong readings of "between" go wrong. Amounts with cents just below each boundary (99.99 and 199.99) check that the right side of each boundary is used.

**Additional test:** `qualifiesForDiscount(150)` returns `true` (also asserted in the code above).

### Solution 19: Fix the Translation Order

```js
const assert = require('node:assert/strict');

function discountedPrice(price, quantity) {
  const subtotal = price * quantity;
  const discount = subtotal * 10 / 100;
  return subtotal - discount;
}

assert.equal(discountedPrice(20, 3), 54);
assert.equal(discountedPrice(5, 0), 0); // edge case: no items
assert.equal(discountedPrice(100, 1), 90);
assert.equal(discountedPrice(50, 4), 180); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** The error says the box `subtotal` was **read before it was set**. In the buggy version the discount line comes first and needs `subtotal`, but the line that creates `subtotal` is below it. The pseudocode already had the right order, so the fix is to follow it: the box is set first, then used. Always translate in the order of the plan, because each `SET` may depend on the ones above it.

**Dry run:** the call `discountedPrice(20, 3)` with the fixed order.

| Step | Line that runs | `subtotal` | `discount` | Result |
|---|---|---|---|---|
| start | the call (`price` 20, `quantity` 3) | (none) | (none) | |
| 1 | `const subtotal = price * quantity;` | 60 | (none) | |
| 2 | `const discount = subtotal * 10 / 100;` | 60 | 6 | |
| 3 | `return subtotal - discount;` | 60 | 6 | 54 |

In the buggy order, step 1 would be the discount line, which asks for `subtotal` while it still has no value, and that stops the program with the error.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** With no items the subtotal and discount are both 0, so the answer is 0.

**Additional test:** `discountedPrice(50, 4)` returns `180` (also asserted in the code above).

### Solution 20: Which Rules Are Broken

```js
const assert = require('node:assert/strict');

function brokenSignupRules(username, age) {
  const broken = [];
  if (username.length === 0) {
    broken.push(1);
  }
  if (username.length > 12) {
    broken.push(2);
  }
  if (age % 1 !== 0) {
    broken.push(3);
  }
  if (age < 13 || age > 120) {
    broken.push(4);
  }
  return broken;
}

assert.deepEqual(brokenSignupRules('maya', 25), []);
assert.deepEqual(brokenSignupRules('', 10), [1, 4]);
assert.deepEqual(brokenSignupRules('abcdefghijklm', 12.5), [2, 3, 4]);
assert.deepEqual(brokenSignupRules('abcdefghijkl', 120), []); // edge case: both upper limits exactly
assert.deepEqual(brokenSignupRules('maya', 121), [4]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Each rule is written as a test that is true when the rule is **broken**: "must not be empty" breaks when the length is 0, "at most 12" breaks above 12, "whole" breaks when the remainder is not 0, and "13 to 120" breaks when the age is below 13 **or** above 120. Four separate `if` statements (not `else if`) let one input break several rules.

**Dry run:** the call `brokenSignupRules('', 10)`.

| Rule | Test for "broken" | Broken? | `broken` after |
|---|---|---|---|
| 1 | `''.length === 0`: yes | yes | `[1]` |
| 2 | `0 > 12`: no | no | `[1]` |
| 3 | `10 % 1 !== 0`: `0 !== 0` is false | no | `[1]` |
| 4 | `10 < 13`: yes | yes | `[1, 4]` |

**Time complexity:** O(1). Four tests (reading a string's length is one step).

**Space complexity:** O(1) auxiliary (the result holds at most four numbers).

**Edge cases:** A 12-character username and an age of exactly 13 or 120 break nothing. An age of 121 breaks only rule 4.

**Additional test:** `brokenSignupRules('maya', 121)` returns `[4]` (also asserted in the code above).

### Solution 21: Trace a Nested Loop

```js
const assert = require('node:assert/strict');

function traceNestedRows(rowCount, columnCount) {
  const rows = [];
  for (let row = 1; row <= rowCount; row++) {
    for (let column = 1; column <= columnCount; column++) {
      rows.push([row, column, row * column]);
    }
  }
  return rows;
}

assert.deepEqual(traceNestedRows(2, 3), [[1, 1, 1], [1, 2, 2], [1, 3, 3], [2, 1, 2], [2, 2, 4], [2, 3, 6]]);
assert.deepEqual(traceNestedRows(0, 5), []); // edge case: the outer loop never runs
assert.deepEqual(traceNestedRows(3, 0), []); // edge case: the inner loop never runs
assert.equal(traceNestedRows(4, 5).length, 20); // additional test: rows times columns
console.log('Solution 21: all tests passed');
```

**Approach:** The outer loop picks a row, and for that row the whole inner loop runs from column 1 to `columnCount`. A new inner loop starts at every outer trip, which resets `column` to 1. The row is pushed in the **inner** body, so the table has one entry per inner run, and the order of the rows is the order in which the pairs are visited.

**Dry run:** the call `traceNestedRows(2, 3)`.

| Inner run | `row` | `column` | Row pushed |
|---|---|---|---|
| 1 | 1 | 1 | `[1, 1, 1]` |
| 2 | 1 | 2 | `[1, 2, 2]` |
| 3 | 1 | 3 | `[1, 3, 3]` |
| 4 | 2 | 1 | `[2, 1, 2]` |
| 5 | 2 | 2 | `[2, 2, 4]` |
| 6 | 2 | 3 | `[2, 3, 6]` |

Between runs 3 and 4 the inner check `4 <= 3` fails, so the outer loop moves to row 2 and the inner loop restarts at column 1. After run 6 the outer check `3 <= 2` fails, so the function returns the six rows.

**Time complexity:** O(r * c), where r is `rowCount` and c is `columnCount`: one push per pair.

**Space complexity:** O(r * c) for the returned table. Auxiliary space beyond the result is O(1).

**Edge cases:** If either count is 0, the inner body never runs and the result is `[]`.

**Additional test:** `traceNestedRows(4, 5).length` is `20` (also asserted in the code above).

### Solution 22: Audit a Trace Table

```js
const assert = require('node:assert/strict');

function firstWrongRow(claimedRows) {
  let total = 0;
  for (let k = 1; k <= claimedRows.length; k++) {
    total = total + k; // the true total after trip k
    const claimed = claimedRows[k - 1];
    if (claimed[0] !== k || claimed[1] !== total) {
      return k;
    }
  }
  return 0;
}

assert.equal(firstWrongRow([[1, 1], [2, 3], [3, 5], [4, 9]]), 3);
assert.equal(firstWrongRow([[1, 1], [2, 3], [3, 6]]), 0);
assert.equal(firstWrongRow([[1, 1], [3, 4]]), 2);
assert.equal(firstWrongRow([]), 0); // edge case: an empty table has no wrong row
assert.equal(firstWrongRow([[1, 2]]), 1); // additional test: wrong from the very first row
console.log('Solution 22: all tests passed');
```

**Approach:** The function replays the real loop and keeps the **true** `total` in its own box. For trip `k` the true row is `[k, total]`. The claimed table is read from the side: `claimedRows[k - 1]` is row number `k`. The first mismatch in either column is returned at once. Comparing with the true loop, not with the previous claimed row, is what catches a table whose later rows are consistent with an earlier mistake.

**Dry run:** the call `firstWrongRow([[1, 1], [2, 3], [3, 5], [4, 9]])`.

| `k` | True `total` | True row | Claimed row | Match? |
|---|---|---|---|---|
| 1 | 1 | `[1, 1]` | `[1, 1]` | yes |
| 2 | 3 | `[2, 3]` | `[2, 3]` | yes |
| 3 | 6 | `[3, 6]` | `[3, 5]` | **no**, return 3 |

**Time complexity:** O(n), where n is the number of claimed rows: one comparison per row, and it may stop earlier.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty table returns 0. A wrong **counter** column (the `[3, 4]` row in the third example) is caught as well as a wrong total.

**Additional test:** `firstWrongRow([[1, 2]])` returns `1` (also asserted in the code above).

### Solution 23: Repeat Until

```js
const assert = require('node:assert/strict');

function traceRepeatUntil(start) {
  const rows = [];
  let n = start;
  let trip = 0;
  let finished;
  do {
    n = n - 4;
    trip = trip + 1;
    finished = n <= 0;
    rows.push([trip, n, finished]);
  } while (!finished); // UNTIL stops when the test is true; do...while continues when it is true
  return rows;
}

assert.deepEqual(traceRepeatUntil(10), [[1, 6, false], [2, 2, false], [3, -2, true]]);
assert.deepEqual(traceRepeatUntil(0), [[1, -4, true]]); // edge case: the body still runs once
assert.deepEqual(traceRepeatUntil(4), [[1, 0, true]]); // additional test: lands exactly on 0
console.log('Solution 23: all tests passed');
```

**Approach:** `REPEAT ... UNTIL` is a `do...while` whose test is turned upside down. The pseudocode **stops** when `n <= 0` is true; `do...while` **continues** while its test is true, so the code continues while `!finished`. The test is computed inside the body, because the row needs it, and the loop condition just reads it. The body runs once before the first check, which is why `start = 0` still gives a row.

**Dry run:** the call `traceRepeatUntil(10)`.

| Trip | `n` before | `n` after | `finished` | Row pushed | Continue? |
|---|---|---|---|---|---|
| 1 | 10 | 6 | false | `[1, 6, false]` | yes |
| 2 | 6 | 2 | false | `[2, 2, false]` | yes |
| 3 | 2 | -2 | true | `[3, -2, true]` | no |

**Time complexity:** O(n), where n is the largest of `start / 4` and 1: one trip per subtraction.

**Space complexity:** O(n) for the rows.

**Edge cases:** Any `start` at or below 4 gives exactly one row, because the first subtraction already satisfies the test. A `while` loop would give none for `start = 0`.

**Additional test:** `traceRepeatUntil(4)` returns `[[1, 0, true]]` (also asserted in the code above).

### Solution 24: Receipt From Small Functions

```js
const assert = require('node:assert/strict');

function subtotalOf(unitPrice, quantity) {
  return unitPrice * quantity;
}

function bulkDiscount(subtotal) {
  if (subtotal >= 100) {
    return subtotal * 10 / 100;
  }
  return 0;
}

function taxOn(amount) {
  return amount * 10 / 100;
}

function receiptSummary(unitPrice, quantity) {
  const subtotal = subtotalOf(unitPrice, quantity);
  const discount = bulkDiscount(subtotal);
  const tax = taxOn(subtotal - discount); // tax is charged after the discount
  const total = subtotal - discount + tax;
  return { subtotal, discount, tax, total };
}

assert.equal(subtotalOf(25, 4), 100);
assert.equal(bulkDiscount(100), 10);
assert.equal(bulkDiscount(99), 0); // boundary: just below the limit
assert.equal(taxOn(90), 9);
assert.deepEqual(receiptSummary(25, 4), { subtotal: 100, discount: 10, tax: 9, total: 99 });
assert.deepEqual(receiptSummary(10, 3), { subtotal: 30, discount: 0, tax: 3, total: 33 });
assert.deepEqual(receiptSummary(50, 3), { subtotal: 150, discount: 15, tax: 13.5, total: 148.5 }); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Each rule lives in its own small function, so each can be tested alone, and `receiptSummary` only decides the **order**: subtotal, then discount, then tax on the discounted amount, then total. The tax function receives `subtotal - discount`, not the subtotal, which is the rule that is easiest to get wrong. The returned object uses shorthand names: `{ subtotal }` means `{ subtotal: subtotal }`.

**Dry run:** the call `receiptSummary(25, 4)`.

| Step | Line that runs | Value |
|---|---|---|
| 1 | `subtotalOf(25, 4)` | `subtotal` = 100 |
| 2 | `bulkDiscount(100)`: `100 >= 100`, so `100 * 10 / 100` | `discount` = 10 |
| 3 | `taxOn(100 - 10)`: `90 * 10 / 100` | `tax` = 9 |
| 4 | `100 - 10 + 9` | `total` = 99 |
| 5 | return the object | `{ subtotal: 100, discount: 10, tax: 9, total: 99 }` |

**Time complexity:** O(1). A fixed number of arithmetic steps.

**Space complexity:** O(1) auxiliary (the returned object always has four fields).

**Edge cases:** A subtotal of exactly 100 earns the discount (`>=`), 99 does not. Quantity 0 gives all zeros.

**Additional test:** `receiptSummary(50, 3)` returns `{ subtotal: 150, discount: 15, tax: 13.5, total: 148.5 }` (also asserted in the code above).

### Solution 25: Overlapping Ticket Rules

```js
const assert = require('node:assert/strict');

function ticketPrice(age, isStudent) {
  let price = 12;
  if (age >= 65 || isStudent) {
    price = 6; // two half-price reasons still give 6: discounts do not stack
  }
  if (age < 5) {
    price = 0; // free beats half price, so it is applied last
  }
  return price;
}

assert.equal(ticketPrice(30, false), 12);
assert.equal(ticketPrice(70, true), 6);
assert.equal(ticketPrice(4, true), 0);
assert.equal(ticketPrice(65, false), 6); // boundary: 65 counts as "65 or older"
assert.equal(ticketPrice(5, false), 12); // boundary: 5 is not "under 5"
assert.equal(ticketPrice(0, false), 0); // additional test: a newborn is free
console.log('Solution 25: all tests passed');
```

**Approach:** First list what each rule gives on its own: base 12, senior 6, student 6, child 0. "Lowest price wins" means the order of the checks must let the cheapest rule have the last word. Half price is applied first (one test for both reasons, joined with `||`, so they cannot stack), and the free rule is applied last because it beats everything. Multiplying the discounts, `12 / 2 / 2`, would be the classic mistake.

**Dry run:** two calls, tracing `price` line by line.

| Call | `price = 12` | `age >= 65 \|\| isStudent` | `age < 5` | Returned |
|---|---|---|---|---|
| `ticketPrice(70, true)` | 12 | true, so 6 | false, stays 6 | 6 |
| `ticketPrice(4, true)` | 12 | true (student), so 6 | true, so 0 | 0 |
| `ticketPrice(30, false)` | 12 | false, stays 12 | false | 12 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The boundaries 65 and 5 decide between "or older" and "under". A child who is also a student is free, not half price.

**Additional test:** `ticketPrice(0, false)` returns `0` (also asserted in the code above).

### Solution 26: Trace a Branch in a Loop

```js
const assert = require('node:assert/strict');

function traceBranchRows(limit) {
  const rows = [];
  let total = 0;
  for (let i = 1; i <= limit; i++) {
    let branch;
    if (i % 2 === 0) {
      total = total + i;
      branch = 'even';
    } else {
      total = total - 1;
      branch = 'odd';
    }
    rows.push([i, branch, total]); // after the if, so it runs on every trip
  }
  return rows;
}

assert.deepEqual(traceBranchRows(4), [[1, 'odd', -1], [2, 'even', 1], [3, 'odd', 0], [4, 'even', 4]]);
assert.deepEqual(traceBranchRows(0), []); // edge case: no trips
assert.deepEqual(traceBranchRows(1), [[1, 'odd', -1]]);
assert.deepEqual(traceBranchRows(6)[5], [6, 'even', 9]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** The `if` / `else` picks exactly one branch per trip, and each branch changes `total` and sets `branch`. `RECORD` is **after** the `if` / `else` in the pseudocode, so the `push` goes after the closing brace and runs on every trip. `branch` is declared inside the loop body with `let` so that a fresh box is made each trip and both branches can fill it.

**Dry run:** the call `traceBranchRows(4)`.

| Trip | `i` | `i % 2 === 0`? | Branch | `total` after | Row pushed |
|---|---|---|---|---|---|
| 1 | 1 | no | `'odd'` | -1 | `[1, 'odd', -1]` |
| 2 | 2 | yes | `'even'` | 1 | `[2, 'even', 1]` |
| 3 | 3 | no | `'odd'` | 0 | `[3, 'odd', 0]` |
| 4 | 4 | yes | `'even'` | 4 | `[4, 'even', 4]` |

**Time complexity:** O(n), where n is `limit`.

**Space complexity:** O(n) for the rows.

**Edge cases:** `limit = 0` returns `[]`. The total can go negative (the first trip), and the code does not need a special case for it.

**Additional test:** `traceBranchRows(6)[5]` is `[6, 'even', 9]` (also asserted in the code above).

### Solution 27: Pack Into Boxes

```js
const assert = require('node:assert/strict');

function packIntoBoxes(items, boxSize) {
  const boxes = [];
  let currentBox = [];
  for (const item of items) {
    currentBox.push(item);
    if (currentBox.length === boxSize) {
      boxes.push(currentBox); // seal the full box
      currentBox = []; // start a fresh one
    }
  }
  if (currentBox.length > 0) {
    boxes.push(currentBox); // the leftover items
  }
  return boxes;
}

assert.deepEqual(packIntoBoxes([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
assert.deepEqual(packIntoBoxes([1, 2, 3, 4], 2), [[1, 2], [3, 4]]); // no empty box at the end
assert.deepEqual(packIntoBoxes([], 3), []); // edge case: nothing to pack
assert.deepEqual(packIntoBoxes(['a', 'b'], 5), [['a', 'b']]); // additional test: one part-full box
console.log('Solution 27: all tests passed');
```

**Approach:** The by-hand solution has two pieces of state: the sealed boxes and the box being filled. Each item goes into the current box; the moment the box reaches `boxSize` it is sealed (pushed) and replaced by a new empty array. The loop never sees "the end", so the leftover box must be added **after** the loop, but only if it holds something, which avoids an empty box when everything fitted exactly. A new `[]` is made each time, because pushing the same array again would put one box in the list many times.

**Dry run:** the call `packIntoBoxes([1, 2, 3, 4, 5], 2)`.

| Item | `currentBox` after adding | Full (length 2)? | `boxes` after |
|---|---|---|---|
| 1 | `[1]` | no | `[]` |
| 2 | `[1, 2]` | yes: seal, start new | `[[1, 2]]` |
| 3 | `[3]` | no | `[[1, 2]]` |
| 4 | `[3, 4]` | yes: seal, start new | `[[1, 2], [3, 4]]` |
| 5 | `[5]` | no | `[[1, 2], [3, 4]]` |
| after the loop | `[5]` is not empty: add it | | `[[1, 2], [3, 4], [5]]` |

**Time complexity:** O(n), where n is the number of items: each item is handled once.

**Space complexity:** O(n) for the returned boxes (they hold every item). Auxiliary space beyond the result is O(1).

**Edge cases:** No items gives `[]`, and an exact fit gives no empty last box. A `boxSize` bigger than the item count gives one part-full box.

**Additional test:** `packIntoBoxes(['a', 'b'], 5)` returns `[['a', 'b']]` (also asserted in the code above).

### Solution 28: Read a Trace Table Aloud

```js
const assert = require('node:assert/strict');

function narrateChecks(rows) {
  const sentences = [];
  for (const row of rows) {
    const check = row[0];
    const level = row[1];
    const keepGoing = row[2];
    let ending = 'stop';
    if (keepGoing) {
      ending = 'keep going';
    }
    sentences.push(`Check ${check}: level is ${level}, ${ending}.`);
  }
  return sentences;
}

assert.deepEqual(narrateChecks([[1, 40, true], [2, -5, false]]), ['Check 1: level is 40, keep going.', 'Check 2: level is -5, stop.']);
assert.deepEqual(narrateChecks([]), []); // edge case
assert.deepEqual(narrateChecks([[1, 0, false]]), ['Check 1: level is 0, stop.']); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Each row is `[check, level, keepGoing]`, so positions 0, 1 and 2 hold the three columns. Naming them (`check`, `level`, `keepGoing`) makes the sentence line read like the column headings. Only the ending depends on the data, so it is decided first and then placed into one template literal, where `${...}` inserts a value into the text.

**Dry run:** the call `narrateChecks([[1, 40, true], [2, -5, false]])`.

| Row | `check` | `level` | `keepGoing` | `ending` | Sentence pushed |
|---|---|---|---|---|---|
| 1 | 1 | 40 | true | `'keep going'` | `Check 1: level is 40, keep going.` |
| 2 | 2 | -5 | false | `'stop'` | `Check 2: level is -5, stop.` |

**Time complexity:** O(n), where n is the number of rows.

**Space complexity:** O(n) for the sentences.

**Edge cases:** No rows gives `[]`. A negative level prints with its minus sign, and `0` prints as `0`.

**Additional test:** `narrateChecks([[1, 0, false]])` returns `['Check 1: level is 0, stop.']` (also asserted in the code above).

### Solution 29: Work Backwards

```js
const assert = require('node:assert/strict');

function startBeforeRounds(result, rounds) {
  let number = result;
  for (let round = 1; round <= rounds; round++) {
    number = (number - 3) / 2; // undo "add 3" first, then undo "double"
  }
  return number;
}

// Testing helper: runs the machine forward, so that every answer can be checked by the real steps.
function runForward(start, rounds) {
  let number = start;
  for (let round = 1; round <= rounds; round++) {
    number = number * 2 + 3;
  }
  return number;
}

assert.equal(startBeforeRounds(25, 1), 11);
assert.equal(startBeforeRounds(61, 3), 5);
assert.equal(startBeforeRounds(7, 0), 7); // edge case: no rounds, nothing to undo
assert.equal(startBeforeRounds(21, 3), 0); // additional test: the start was 0
assert.equal(runForward(startBeforeRounds(61, 3), 3), 61); // the forward run reproduces the result
console.log('Solution 29: all tests passed');
```

**Approach:** The forward round is "double, then add 3". To undo it, reverse the **order** and invert each step: first take 3 away, then halve. `number = (number - 3) / 2` is one backward round, and repeating it `rounds` times undoes the rounds from last to first, which is the right order because each round's undo is applied to the output of the one after it. Running the machine forward from the answer, as `runForward` does, is how to check it.

**Dry run:** the call `startBeforeRounds(61, 3)`.

| Round undone | `number` before | `number - 3` | After halving |
|---|---|---|---|
| 3rd round | 61 | 58 | 29 |
| 2nd round | 29 | 26 | 13 |
| 1st round | 13 | 10 | 5 |

The function returns 5. Forward from 5: 13, 29, 61.

**Time complexity:** O(r), where r is `rounds`: one step per round.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With 0 rounds the loop does not run and the input comes back unchanged. A start of 0 is allowed (`21` after three rounds).

**Additional test:** `startBeforeRounds(21, 3)` returns `0`, and `runForward(startBeforeRounds(61, 3), 3)` returns `61` (both asserted in the code above).

### Solution 30: Minutes Until Full

```js
const assert = require('node:assert/strict');

function minutesUntilFull(capacity, pour, leak) {
  if (capacity > 0 && pour <= leak) {
    return -1; // the level never rises, so the loop below would never end
  }
  let level = 0;
  let minutes = 0;
  while (level < capacity) {
    level = level + pour - leak;
    minutes = minutes + 1;
  }
  return minutes;
}

assert.equal(minutesUntilFull(10, 4, 1), 4);
assert.equal(minutesUntilFull(10, 3, 3), -1);
assert.equal(minutesUntilFull(0, 1, 5), 0); // edge case: already full, even though it leaks
assert.equal(minutesUntilFull(9, 3, 0), 3); // additional test: exact fit, no leak
console.log('Solution 30: all tests passed');
```

**Approach:** First restate the rules. The level rises by `pour - leak` a minute, so it can only reach a positive capacity if that number is positive. If `pour <= leak` (and the bucket is not already full) the loop condition `level < capacity` would stay true forever, so that case is answered **before** the loop with `-1`. Otherwise it is a normal counting loop. Checking `capacity > 0` in the guard keeps the "already full" answer 0 for a capacity of 0.

**Dry run:** the call `minutesUntilFull(10, 4, 1)`.

| Check | `level` | `level < 10`? | `level` after | `minutes` after |
|---|---|---|---|---|
| 1 | 0 | yes | 3 | 1 |
| 2 | 3 | yes | 6 | 2 |
| 3 | 6 | yes | 9 | 3 |
| 4 | 9 | yes | 12 | 4 |
| 5 | 12 | no | 12 | 4 |

**Time complexity:** O(c / (p - l)), where c is `capacity`, p is `pour` and l is `leak`: one trip per minute, and the guard makes sure `p - l` is positive.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `capacity = 0` returns 0 even when `leak` is larger than `pour`. `pour` equal to `leak` returns -1, because the level never rises. An exact fit (`9, 3, 0`) stops at 3 minutes because the test is `<`.

**Additional test:** `minutesUntilFull(9, 3, 0)` returns `3` (also asserted in the code above).

### Solution 31: Where Do Two Versions Differ

```js
const assert = require('node:assert/strict');

function firstDisagreement(versionA, versionB, limit) {
  for (let n = 0; n <= limit; n++) {
    if (versionA(n) !== versionB(n)) {
      return n; // the smallest input that tells the versions apart
    }
  }
  return -1;
}

function countMultiplesA(n) {
  let count = 0;
  for (let i = 1; i <= n; i++) {
    if (i % 3 === 0) {
      count = count + 1;
    }
  }
  return count;
}

function countMultiplesB(n) {
  let count = 0;
  for (let i = 1; i < n; i++) {
    if (i % 3 === 0) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(firstDisagreement(countMultiplesA, countMultiplesB, 10), 3);
assert.equal(firstDisagreement(countMultiplesA, countMultiplesB, 2), -1);
assert.equal(firstDisagreement(countMultiplesA, countMultiplesA, 10), -1);
assert.equal(firstDisagreement(countMultiplesA, countMultiplesB, 0), -1); // edge case: only n = 0 is tried
assert.equal(firstDisagreement((n) => n * 2, (n) => n + n, 50), -1); // additional test: two spellings, one meaning
console.log('Solution 31: all tests passed');
```

**Approach:** Try the inputs from smallest to largest and stop at the first difference. A small `n` is better than a large one for finding the cause, because a hand trace of `n = 3` is short. The functions are passed in as arguments and called like any other. A returned `n` is not the bug itself: it is a place to start a trace. Here `n = 3` shows that the multiple 3 is the item that one loop leaves out.

**Dry run:** the call `firstDisagreement(countMultiplesA, countMultiplesB, 10)`.

| `n` | `versionA(n)` | `versionB(n)` | Same? |
|---|---|---|---|
| 0 | 0 | 0 | yes |
| 1 | 0 | 0 | yes |
| 2 | 0 | 0 | yes |
| 3 | 1 | 0 | **no**, return 3 |

**Time complexity:** O(L * T), where L is `limit` and T is the cost of one call of a version; here each call is O(n), so O(L²) in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `limit = 0` tries only `n = 0`. Equal functions never disagree and give `-1`.

**Additional test:** two different spellings of "double", `n * 2` and `n + n`, never disagree, so the result is `-1` (also asserted in the code above).

### Solution 32: Is It a Valid Clock Time

```js
const assert = require('node:assert/strict');

function isDigit(character) {
  return character >= '0' && character <= '9';
}

function isValidClockTime(text) {
  if (text.length !== 5) {
    return false; // first, so that the checks below never read a missing position
  }
  if (text[2] !== ':') {
    return false;
  }
  const digitPositions = [0, 1, 3, 4];
  for (const position of digitPositions) {
    if (!isDigit(text[position])) {
      return false;
    }
  }
  const hour = Number(text[0] + text[1]);
  const minute = Number(text[3] + text[4]);
  return hour <= 23 && minute <= 59;
}

assert.equal(isValidClockTime('07:45'), true);
assert.equal(isValidClockTime('24:00'), false);
assert.equal(isValidClockTime('12:60'), false);
assert.equal(isValidClockTime('7:45'), false);
assert.equal(isValidClockTime('ab:cd'), false);
assert.equal(isValidClockTime(''), false); // edge case
assert.equal(isValidClockTime('23:59'), true); // additional test: the latest valid time
assert.equal(isValidClockTime('00:00'), true);
assert.equal(isDigit('/'), false); // the characters just outside '0' and '9'
assert.equal(isDigit(':'), false);
console.log('Solution 32: all tests passed');
```

**Approach:** The plan's steps become `return false` guards, in the plan's order. **Length first**, because `text[4]` of a short text is `undefined`, which would make the later checks misleading. **Shape next** (the colon, then the four digit positions), because `Number('ab')` is `NaN` and the range checks need real digits. Only then are the hour and minute computed and compared. `isDigit` compares single characters, so `'/'` and `':'`, which sit next to `'0'` and `'9'` in the character table, are correctly rejected.

**Dry run:** three calls, stopping at the first failed check.

| Call | Length 5? | `text[2]` is `':'`? | All four digits? | `hour`, `minute` | Returned |
|---|---|---|---|---|---|
| `'07:45'` | yes | yes | yes | 7, 45 | true |
| `'12:60'` | yes | yes | yes | 12, 60 | `60 <= 59` false, so false |
| `'7:45'` | no, stop | | | | false |

**Time complexity:** O(1). Text longer than 5 characters stops at once, and at most five positions are examined.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string fails the length check. `'23:59'` and `'00:00'` are the limits of the valid range and pass.

**Additional test:** `isValidClockTime('23:59')` returns `true` (also asserted in the code above).

### Solution 33: Count the Inner Runs

```js
const assert = require('node:assert/strict');

function innerRunsPerTrip(n) {
  const runsPerTrip = [];
  for (let i = 1; i <= n; i++) {
    let runs = 0; // reset on every outer trip
    for (let j = i; j <= n; j++) {
      runs = runs + 1;
    }
    runsPerTrip.push(runs);
  }
  return runsPerTrip;
}

assert.deepEqual(innerRunsPerTrip(4), [4, 3, 2, 1]);
assert.deepEqual(innerRunsPerTrip(1), [1]);
assert.deepEqual(innerRunsPerTrip(0), []); // edge case: the outer loop never runs
assert.deepEqual(innerRunsPerTrip(5), [5, 4, 3, 2, 1]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** The counter `runs` is declared **inside** the outer loop, so each outer trip starts it at 0 again. The inner loop is the pseudocode's `FOR j FROM i TO n`, so it starts at `i` and runs `n - i + 1` times; counting honestly (instead of using that formula) is the point of the exercise, and the two agree. Adding up the array gives the total work: for `n = 4` it is `4 + 3 + 2 + 1 = 10`.

**Dry run:** the call `innerRunsPerTrip(3)`.

| Outer trip `i` | `j` takes the values | `runs` after the inner loop | `runsPerTrip` after |
|---|---|---|---|
| 1 | 1, 2, 3 | 3 | `[3]` |
| 2 | 2, 3 | 2 | `[3, 2]` |
| 3 | 3 | 1 | `[3, 2, 1]` |

**Time complexity:** O(n²), where n is the input: the inner body runs `n + (n - 1) + ... + 1 = n(n + 1) / 2` times in total, which grows like n². Doubling `n` roughly quadruples the work.

**Space complexity:** O(n) for the returned array. Auxiliary space beyond the result is O(1).

**Edge cases:** `n = 0` returns `[]`. `n = 1` returns `[1]`.

**Additional test:** `innerRunsPerTrip(5)` returns `[5, 4, 3, 2, 1]` (also asserted in the code above).

### Solution 34: Slow and Fast Running Totals

```js
const assert = require('node:assert/strict');

function slowRunningTotals(n) {
  const totals = [];
  let additions = 0;
  for (let i = 1; i <= n; i++) {
    let total = 0; // starting over on every trip is the repeated work
    for (let j = 1; j <= i; j++) {
      total = total + j;
      additions = additions + 1;
    }
    totals.push(total);
  }
  return { totals, additions };
}

function fastRunningTotals(n) {
  const totals = [];
  let additions = 0;
  let total = 0; // carried from one trip to the next
  for (let i = 1; i <= n; i++) {
    total = total + i;
    additions = additions + 1;
    totals.push(total);
  }
  return { totals, additions };
}

assert.deepEqual(slowRunningTotals(4), { totals: [1, 3, 6, 10], additions: 10 });
assert.deepEqual(fastRunningTotals(4), { totals: [1, 3, 6, 10], additions: 4 });
assert.deepEqual(fastRunningTotals(0), { totals: [], additions: 0 });
assert.deepEqual(slowRunningTotals(0), { totals: [], additions: 0 });
assert.deepEqual(slowRunningTotals(50).totals, fastRunningTotals(50).totals); // additional test: same answers
assert.equal(slowRunningTotals(200).additions, 20100);
assert.equal(fastRunningTotals(200).additions, 200);
console.log('Solution 34: all tests passed');
```

**Approach:** The trace of the slow plan shows the same additions being done again: `1`, then `1 + 2`, then `1 + 2 + 3`. The total for trip `i` is the total for trip `i - 1` plus `i`. So the fast version moves `total` **out of the loop** and never resets it, which turns the inner loop into a single addition. Both return the same totals; the `additions` counter proves how much work each did.

**Dry run:** the call with `n = 3`, counting additions.

| `i` | Slow: additions this trip | Slow: `total` | Fast: additions this trip | Fast: `total` |
|---|---|---|---|---|
| 1 | 1 (`0 + 1`) | 1 | 1 | 1 |
| 2 | 2 (`0 + 1`, `1 + 2`) | 3 | 1 | 3 |
| 3 | 3 | 6 | 1 | 6 |
| all | 6 additions | `[1, 3, 6]` | 3 additions | `[1, 3, 6]` |

**Time complexity:** slow O(n²), because the additions total `n(n + 1) / 2`. Fast O(n), one addition per trip, where n is the input number.

**Space complexity:** O(n) for the returned `totals` in both; auxiliary space beyond that is O(1).

**Edge cases:** `n = 0` gives no totals and 0 additions for both. The fast version is a good idea whenever each result builds on the previous one.

**Additional test:** the two versions give identical `totals` for `n = 50`, and for `n = 200` they use 20100 and 200 additions (all asserted in the code above).

### Solution 35: Trace a Robot

```js
const assert = require('node:assert/strict');

function walkRobot(commands) {
  const rows = [];
  let x = 0;
  let y = 0;
  for (let position = 0; position < commands.length; position++) {
    const command = commands[position];
    if (command === 'U') {
      y = y + 1;
    } else if (command === 'D') {
      y = y - 1;
    } else if (command === 'L') {
      x = x - 1;
    } else {
      x = x + 1; // the only letter left is 'R'
    }
    rows.push([position + 1, command, x, y]); // steps are numbered from 1
  }
  return rows;
}

assert.deepEqual(walkRobot('RRU'), [[1, 'R', 1, 0], [2, 'R', 2, 0], [3, 'U', 2, 1]]);
assert.deepEqual(walkRobot('LD'), [[1, 'L', -1, 0], [2, 'D', -1, -1]]);
assert.deepEqual(walkRobot(''), []); // edge case
assert.deepEqual(walkRobot('UD')[1], [2, 'D', 0, 0]); // additional test: back to the start
console.log('Solution 35: all tests passed');
```

**Approach:** Two boxes, `x` and `y`, change; each command changes exactly one of them, so one `if` / `else if` chain is enough. The row is recorded **after** the chain, so it shows the position the command led to. The loop walks the string by position, and the step number is `position + 1`, since positions start at 0 and steps start at 1.

**Dry run:** the call `walkRobot('RRU')`.

| Step | Command | Change | `x` | `y` | Row pushed |
|---|---|---|---|---|---|
| start | | | 0 | 0 | |
| 1 | `'R'` | `x + 1` | 1 | 0 | `[1, 'R', 1, 0]` |
| 2 | `'R'` | `x + 1` | 2 | 0 | `[2, 'R', 2, 0]` |
| 3 | `'U'` | `y + 1` | 2 | 1 | `[3, 'U', 2, 1]` |

**Time complexity:** O(n), where n is the number of commands.

**Space complexity:** O(n) for the rows.

**Edge cases:** An empty string returns `[]`. Positions can be negative. Opposite commands cancel out (`'UD'` ends at 0, 0).

**Additional test:** `walkRobot('UD')[1]` is `[2, 'D', 0, 0]` (also asserted in the code above).

### Solution 36: First Step Off the Grid

```js
const assert = require('node:assert/strict');

function firstOffGrid(commands, size) {
  let x = 0;
  let y = 0;
  for (let position = 0; position < commands.length; position++) {
    const command = commands[position];
    if (command === 'U') {
      y = y + 1;
    } else if (command === 'D') {
      y = y - 1;
    } else if (command === 'L') {
      x = x - 1;
    } else {
      x = x + 1;
    }
    if (x < 0 || x > size - 1 || y < 0 || y > size - 1) {
      return position + 1; // the first step that goes wrong
    }
  }
  return 0;
}

assert.equal(firstOffGrid('RRU', 3), 0);
assert.equal(firstOffGrid('RRRU', 3), 3);
assert.equal(firstOffGrid('LR', 5), 1);
assert.equal(firstOffGrid('', 4), 0); // edge case: no commands
assert.equal(firstOffGrid('U', 1), 1); // additional test: a 1 by 1 grid has no room to move
console.log('Solution 36: all tests passed');
```

**Approach:** This is Problem 35's walk, but instead of recording rows it **checks after each step** and stops at the first failure. The position is updated first and tested second: the question is where the robot is *after* the command. The step number is `position + 1`. Returning from inside the loop gives the earliest step, and `0` after the loop means none went wrong.

**Dry run:** the call `firstOffGrid('RRRU', 3)`.

| Step | Command | `x` | `y` | Inside (0 to 2)? |
|---|---|---|---|---|
| 1 | `'R'` | 1 | 0 | yes |
| 2 | `'R'` | 2 | 0 | yes |
| 3 | `'R'` | 3 | 0 | **no** (`3 > 2`), return 3 |

The last command `'U'` is never reached.

**Time complexity:** O(n), where n is the number of commands (it may stop earlier).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No commands returns 0. On a 1 by 1 grid the only valid cell is (0, 0), so every move leaves it. A robot that leaves and comes back is still reported at its first exit.

**Additional test:** `firstOffGrid('U', 1)` returns `1` (also asserted in the code above).

### Solution 37: Bank Statement Simulation

```js
const assert = require('node:assert/strict');

function bankStatement(startBalance, transactions) {
  const rows = [];
  let balance = startBalance;
  for (let position = 0; position < transactions.length; position++) {
    const transaction = transactions[position];
    const parts = transaction.split(' ');
    const kind = parts[0];
    const amount = Number(parts[1]);
    let result = 'ok';
    if (kind === 'deposit') {
      balance = balance + amount;
    } else if (balance >= amount) {
      balance = balance - amount;
    } else {
      result = 'declined'; // the balance is left alone
    }
    rows.push([position + 1, transaction, balance, result]);
  }
  return rows;
}

assert.deepEqual(bankStatement(100, ['deposit 50', 'withdraw 200', 'withdraw 30']), [
  [1, 'deposit 50', 150, 'ok'],
  [2, 'withdraw 200', 150, 'declined'],
  [3, 'withdraw 30', 120, 'ok'],
]);
assert.deepEqual(bankStatement(20, ['withdraw 20']), [[1, 'withdraw 20', 0, 'ok']]); // exactly the balance
assert.deepEqual(bankStatement(0, []), []); // edge case
assert.deepEqual(bankStatement(0, ['withdraw 1'])[0], [1, 'withdraw 1', 0, 'declined']); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Each transaction is split into its two words. The deposit branch always succeeds. A withdrawal first asks whether the balance covers it (`balance >= amount`, "at least"); if so it subtracts, otherwise it leaves the balance alone and changes only the `result` text. `result` starts as `'ok'` and is changed only in the declined case. The row is pushed after the branch, so it shows the balance **after** the step.

**Dry run:** the call `bankStatement(100, ['deposit 50', 'withdraw 200', 'withdraw 30'])`.

| Step | Transaction | Test | `balance` after | `result` |
|---|---|---|---|---|
| 1 | `'deposit 50'` | (always allowed) | 150 | `'ok'` |
| 2 | `'withdraw 200'` | `150 >= 200`: no | 150 | `'declined'` |
| 3 | `'withdraw 30'` | `150 >= 30`: yes | 120 | `'ok'` |

**Time complexity:** O(n), where n is the number of transactions (each split is on a short text, so it is treated as constant work).

**Space complexity:** O(n) for the rows.

**Edge cases:** A withdrawal equal to the balance is allowed and leaves 0. A declined step still produces a row. An empty list gives `[]`.

**Additional test:** `bankStatement(0, ['withdraw 1'])[0]` is `[1, 'withdraw 1', 0, 'declined']` (also asserted in the code above).

### Solution 38: Walk a Flowchart

```js
const assert = require('node:assert/strict');

function walkFlowchart(chart, answers) {
  const path = [];
  let name = 'start';
  let answerIndex = 0;
  let finished = false;
  while (!finished) {
    const box = chart[name];
    path.push(box.label);
    if (box.type === 'end') {
      finished = true;
    } else if (box.type === 'decision') {
      if (answers[answerIndex] === 'yes') {
        name = box.yes;
      } else {
        name = box.no;
      }
      answerIndex = answerIndex + 1; // that answer is now used
    } else {
      name = box.next;
    }
  }
  return path;
}

const readingChart = {
  start: { type: 'start', label: 'START', next: 'ask' },
  ask: { type: 'decision', label: 'More to read?', yes: 'read', no: 'finish' },
  read: { type: 'step', label: 'Read a page', next: 'ask' },
  finish: { type: 'end', label: 'END' },
};

assert.deepEqual(walkFlowchart(readingChart, ['yes', 'yes', 'no']), [
  'START', 'More to read?', 'Read a page', 'More to read?', 'Read a page', 'More to read?', 'END',
]);
assert.deepEqual(walkFlowchart(readingChart, ['no']), ['START', 'More to read?', 'END']);
assert.deepEqual(walkFlowchart({ start: { type: 'end', label: 'DONE' } }, []), ['DONE']); // edge case: starts at an end
assert.equal(walkFlowchart(readingChart, ['yes', 'yes', 'yes', 'yes', 'no']).length, 11); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** The walk needs only three things in memory: the **name of the current box**, how many answers are used, and a flag saying whether the end has been reached. Each trip stands on a box, records its label, and decides where to go: an `end` box stops the walk, a `decision` box consumes one answer, and every other box follows its `next`. The loop-back arrow in the flowchart is just a `next` that names an earlier box, so no special code is needed for loops.

**Dry run:** the call `walkFlowchart(readingChart, ['yes', 'no'])`.

| Trip | `name` | Label added | Move | `answerIndex` after |
|---|---|---|---|---|
| 1 | `'start'` | `'START'` | `next`: `'ask'` | 0 |
| 2 | `'ask'` | `'More to read?'` | answer `'yes'`: `'read'` | 1 |
| 3 | `'read'` | `'Read a page'` | `next`: `'ask'` | 1 |
| 4 | `'ask'` | `'More to read?'` | answer `'no'`: `'finish'` | 2 |
| 5 | `'finish'` | `'END'` | end: `finished = true` | 2 |

**Time complexity:** O(s), where s is the number of boxes visited (the length of the returned path), because each trip does constant work.

**Space complexity:** O(s) for the path.

**Edge cases:** A chart whose `start` box is already an `end` returns one label. A walk that goes round a loop many times produces a longer path, 11 labels for four `'yes'` answers.

**Additional test:** four `'yes'` answers followed by `'no'` give a path of 11 labels (also asserted in the code above).

### Solution 39: First to Reach the Target

```js
const assert = require('node:assert/strict');

function firstToReach(anaPoints, benPoints, target) {
  let anaTotal = 0;
  let benTotal = 0;
  let turn = 0;
  for (let round = 0; round < anaPoints.length; round++) {
    anaTotal = anaTotal + anaPoints[round];
    turn = turn + 1;
    if (anaTotal >= target) {
      return ['Ana', turn];
    }
    benTotal = benTotal + benPoints[round];
    turn = turn + 1;
    if (benTotal >= target) {
      return ['Ben', turn];
    }
  }
  return ['nobody', 0];
}

assert.deepEqual(firstToReach([3, 4, 5], [2, 6, 1], 10), ['Ana', 5]);
assert.deepEqual(firstToReach([1, 1], [5, 6], 10), ['Ben', 4]);
assert.deepEqual(firstToReach([1, 1], [1, 1], 10), ['nobody', 0]);
assert.deepEqual(firstToReach([], [], 5), ['nobody', 0]); // edge case: no turns at all
assert.deepEqual(firstToReach([5], [5], 5), ['Ana', 1]); // additional test: Ana plays first and wins a tie
console.log('Solution 39: all tests passed');
```

**Approach:** One trip of the loop is a **round**: Ana plays, then Ben. Each player has their own running total, and `turn` counts every single turn. The test comes right after each player's points are added, so a win is noticed on the turn it happens and the other player never gets a turn after it. That ordering also explains the tie in the last test: Ana reaches 5 on turn 1, before Ben even plays.

**Dry run:** the call `firstToReach([3, 4, 5], [2, 6, 1], 10)`.

| `turn` | Player | Points | Player's total | `>= 10`? |
|---|---|---|---|---|
| 1 | Ana | 3 | 3 | no |
| 2 | Ben | 2 | 2 | no |
| 3 | Ana | 4 | 7 | no |
| 4 | Ben | 6 | 8 | no |
| 5 | Ana | 5 | 12 | **yes**, return `['Ana', 5]` |

**Time complexity:** O(n), where n is the number of rounds (the list length).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty lists give `['nobody', 0]`. When both could reach the target in the same round, the player who moves first (Ana) wins.

**Additional test:** `firstToReach([5], [5], 5)` returns `['Ana', 1]` (also asserted in the code above).

### Solution 40: Temperature Report Pipeline

```js
const assert = require('node:assert/strict');

function parseNumbers(text) {
  if (text === '') {
    return []; // ''.split(',') would give [''], which becomes [0]
  }
  const pieces = text.split(',');
  const numbers = [];
  for (const piece of pieces) {
    numbers.push(Number(piece));
  }
  return numbers;
}

function summaryOf(numbers) {
  let min = numbers[0];
  let max = numbers[0];
  let total = 0;
  for (const number of numbers) {
    if (number < min) {
      min = number;
    }
    if (number > max) {
      max = number;
    }
    total = total + number;
  }
  return { min, max, average: total / numbers.length };
}

function formatSummary(summary) {
  return `min ${summary.min}, max ${summary.max}, average ${summary.average.toFixed(1)}`;
}

function temperatureReport(text) {
  const numbers = parseNumbers(text);
  if (numbers.length === 0) {
    return 'no data';
  }
  return formatSummary(summaryOf(numbers));
}

assert.deepEqual(parseNumbers('21,25,19'), [21, 25, 19]);
assert.deepEqual(parseNumbers(''), []);
assert.deepEqual(summaryOf([21, 25, 19, 23]), { min: 19, max: 25, average: 22 });
assert.equal(formatSummary({ min: 19, max: 25, average: 22 }), 'min 19, max 25, average 22.0');
assert.equal(temperatureReport('21,25,19'), 'min 19, max 25, average 21.7');
assert.equal(temperatureReport(''), 'no data');
assert.equal(temperatureReport('-5'), 'min -5, max -5, average -5.0'); // additional test: one negative reading
console.log('Solution 40: all tests passed');
```

**Approach:** Three stages, each with one job: **parse** (text to numbers), **compute** (numbers to a summary object) and **format** (summary object to text). The main function only wires them in order, so a wrong report can be traced to one stage by testing the stages one by one. The empty text is dealt with where it belongs: `parseNumbers` returns `[]`, and the main function turns an empty list into `'no data'`. `summaryOf` is only called with at least one number, so reading `numbers[0]` is safe.

**Dry run:** the call `temperatureReport('21,25,19')`.

| Stage | Input | Output |
|---|---|---|
| `parseNumbers` | `'21,25,19'` | `[21, 25, 19]` |
| `summaryOf`, after 21, 25, 19 | `[21, 25, 19]` | `min` 21 then 19, `max` 21 then 25, `total` 65, `average` 21.666... |
| `formatSummary` | `{ min: 19, max: 25, average: 21.666... }` | `'min 19, max 25, average 21.7'` |
| `temperatureReport` | `'21,25,19'` | the same text |

**Time complexity:** O(n), where n is the number of readings: each stage makes one pass.

**Space complexity:** O(n) for the parsed array. Auxiliary space of the other stages is O(1).

**Edge cases:** Empty text gives `'no data'`. A single reading has equal `min`, `max` and `average`. Negative readings print with their minus sign.

**Additional test:** `temperatureReport('-5')` returns `'min -5, max -5, average -5.0'` (also asserted in the code above).

### Solution 41: Run a Mini Program

```js
const assert = require('node:assert/strict');

function runMiniProgram(program) {
  const memory = {};
  const shown = [];
  let line = 0;
  while (line < program.length) {
    const instruction = program[line];
    const operation = instruction[0];
    let nextLine = line + 1; // the normal case: continue with the next instruction
    if (operation === 'SET') {
      memory[instruction[1]] = instruction[2];
    } else if (operation === 'ADD') {
      memory[instruction[1]] = memory[instruction[1]] + instruction[2];
    } else if (operation === 'SHOW') {
      shown.push(memory[instruction[1]]);
    } else if (operation === 'JUMP_IF_POSITIVE') {
      if (memory[instruction[1]] > 0) {
        nextLine = instruction[2];
      }
    }
    line = nextLine;
  }
  return shown;
}

const countdown = [
  ['SET', 'n', 3],
  ['SHOW', 'n'],
  ['ADD', 'n', -1],
  ['JUMP_IF_POSITIVE', 'n', 1],
];

assert.deepEqual(runMiniProgram(countdown), [3, 2, 1]);
assert.deepEqual(runMiniProgram([['SET', 'a', 5], ['ADD', 'a', 2], ['SHOW', 'a']]), [7]);
assert.deepEqual(runMiniProgram([]), []); // edge case: nothing to run
assert.deepEqual(runMiniProgram([['SET', 'a', 1], ['JUMP_IF_POSITIVE', 'a', 3], ['SHOW', 'a'], ['SET', 'b', 9], ['SHOW', 'b']]), [9]); // additional test: a jump forward skips line 2
console.log('Solution 41: all tests passed');
```

**Approach:** The machine's whole state is three boxes: `memory` (an object that maps names to numbers), `shown` (the output) and `line` (which instruction runs next). Each trip of the loop runs the instruction at `line`. By default the next line is `line + 1`; only a taken jump replaces that with its target. Because a jump can go **back**, the same lines can run many times: that is the loop. The machine stops when `line` moves past the last instruction.

**Dry run:** the call `runMiniProgram(countdown)`, one row per phase.

| Phase | Lines that run | `n` afterwards | `shown` afterwards |
|---|---|---|---|
| start | line 0: `SET n 3` | 3 | `[]` |
| pass 1 | line 1 shows 3; line 2 makes `n` 2; line 3: `2 > 0`, jump to 1 | 2 | `[3]` |
| pass 2 | line 1 shows 2; line 2 makes `n` 1; line 3: `1 > 0`, jump to 1 | 1 | `[3, 2]` |
| pass 3 | line 1 shows 1; line 2 makes `n` 0; line 3: `0 > 0` is false, so `line` becomes 4 | 0 | `[3, 2, 1]` |

Then `4 < program.length` (4) is false, so the loop ends and `[3, 2, 1]` is returned.

**Time complexity:** O(s), where s is the number of instructions executed (at most 1000 by the constraints); each one is constant work.

**Space complexity:** O(v + o), where v is the number of named boxes and o the number of shown values.

**Edge cases:** An empty program returns `[]`. A forward jump skips lines, as in the last test: line 2 is never run, so only `b` is shown.

**Additional test:** the program with a forward jump returns `[9]` (also asserted in the code above).

### Solution 42: Does the Mini Program Halt

```js
const assert = require('node:assert/strict');

function stepsToHalt(program, maxSteps) {
  const memory = {};
  let line = 0;
  let steps = 0;
  while (line < program.length) {
    if (steps >= maxSteps) {
      return -1; // another instruction is due, but the budget is already spent
    }
    const instruction = program[line];
    const operation = instruction[0];
    let nextLine = line + 1;
    if (operation === 'SET') {
      memory[instruction[1]] = instruction[2];
    } else if (operation === 'ADD') {
      memory[instruction[1]] = memory[instruction[1]] + instruction[2];
    } else if (operation === 'JUMP_IF_POSITIVE') {
      if (memory[instruction[1]] > 0) {
        nextLine = instruction[2];
      }
    } // 'SHOW' changes nothing here: it only counts as a step
    steps = steps + 1;
    line = nextLine;
  }
  return steps;
}

const countdown = [
  ['SET', 'n', 3],
  ['SHOW', 'n'],
  ['ADD', 'n', -1],
  ['JUMP_IF_POSITIVE', 'n', 1],
];
const endless = [
  ['SET', 'a', 1],
  ['JUMP_IF_POSITIVE', 'a', 0],
];

assert.equal(stepsToHalt(countdown, 100), 10);
assert.equal(stepsToHalt(countdown, 10), 10); // stops exactly on the budget: still a success
assert.equal(stepsToHalt(countdown, 9), -1);
assert.equal(stepsToHalt(endless, 50), -1);
assert.equal(stepsToHalt([], 5), 0); // edge case: an empty program
assert.equal(stepsToHalt(countdown, 0), -1); // additional test: no budget at all
console.log('Solution 42: all tests passed');
```

**Approach:** It is the machine of Problem 41 with a counter added. The counter `steps` goes up by one for every instruction run. The budget is checked **before** running an instruction, because the question is "is there another instruction to run, and may I afford it?". If the machine runs out of instructions first, `steps` is the answer; if the budget is spent while an instruction is still due, the answer is `-1`. A program that finishes on exactly `maxSteps` never reaches the check with work left, so it succeeds.

**Dry run:** `stepsToHalt(countdown, 9)` and `stepsToHalt(countdown, 10)`.

| Phase | Lines that run | `steps` used |
|---|---|---|
| start | line 0 | 1 |
| pass 1 | lines 1, 2, 3 (jump taken) | 4 |
| pass 2 | lines 1, 2, 3 (jump taken) | 7 |
| pass 3, budget 10 | lines 1, 2, 3 (no jump: `line` becomes 4) | 10, the loop ends, return 10 |
| pass 3, budget 9 | lines 1, 2 run (`steps` is 9); the machine is at line 3 and `9 >= 9` | return -1 |

**Time complexity:** O(m), where m is `maxSteps`: the loop never runs more than `maxSteps` instructions.

**Space complexity:** O(v), where v is the number of named boxes.

**Edge cases:** An empty program returns 0 whatever the budget. A budget of 0 returns -1 for any program with at least one instruction. An endless program always returns -1, which is how this function notices it.

**Additional test:** `stepsToHalt(countdown, 0)` returns `-1` (also asserted in the code above).

### Solution 43: Evolve the Cells

```js
const assert = require('node:assert/strict');

function evolveCells(cells, generations) {
  const history = [cells.slice()]; // a copy, so the caller's array is never shared
  let current = cells.slice();
  for (let generation = 1; generation <= generations; generation++) {
    const next = [];
    for (let position = 0; position < current.length; position++) {
      let left = 0; // beyond the end of the row counts as 0
      let right = 0;
      if (position > 0) {
        left = current[position - 1];
      }
      if (position < current.length - 1) {
        right = current[position + 1];
      }
      if (left + right === 1) {
        next.push(1); // exactly one neighbour is 1
      } else {
        next.push(0);
      }
    }
    history.push(next);
    current = next;
  }
  return history;
}

const start = [0, 0, 1, 0, 0];
assert.deepEqual(evolveCells(start, 2), [[0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1]]);
assert.deepEqual(start, [0, 0, 1, 0, 0]); // the input is unchanged
assert.deepEqual(evolveCells([1], 1), [[1], [0]]);
assert.deepEqual(evolveCells([0, 1], 0), [[0, 1]]);
assert.deepEqual(evolveCells([], 2), [[], [], []]); // edge case: an empty row stays empty
assert.deepEqual(evolveCells([0, 1, 1, 0], 1)[1], [1, 1, 1, 1]); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** Each generation builds a **new** array `next`, reading every neighbour from `current`, which is not touched until the whole generation is done. That is what "all cells change at the same time" means in code. Updating `current` in place would be wrong, because by the time position 2 is worked out, position 1 already holds a new value. The ends use 0 for the missing neighbour, and "exactly one neighbour is 1" is `left + right === 1` (two 1s give 2, none give 0).

**Dry run:** generation 1 of `[0, 0, 1, 0, 0]`.

| `position` | `left` | `right` | `left + right` | New cell |
|---|---|---|---|---|
| 0 | 0 (outside) | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 1 | 1 |
| 4 | 0 | 0 (outside) | 0 | 0 |

The new row is `[0, 1, 0, 1, 0]`. Generation 2 gives `[1, 0, 0, 0, 1]` the same way.

**Time complexity:** O(g * c), where g is `generations` and c is the number of cells: one pass over the row per generation.

**Space complexity:** O(g * c) for the returned history. Auxiliary space beyond the result is O(c) for the row being built.

**Edge cases:** A single cell has no neighbours and becomes 0. Zero generations return just the starting row. An empty row stays empty.

**Additional test:** `evolveCells([0, 1, 1, 0], 1)[1]` is `[1, 1, 1, 1]` (also asserted in the code above).

### Solution 44: Round-Robin Finish Order

```js
const assert = require('node:assert/strict');

function finishOrder(jobTimes, slice) {
  const remaining = jobTimes.slice(); // time left for each job; the input stays unchanged
  const order = [];
  let unfinished = remaining.length;
  while (unfinished > 0) {
    for (let job = 0; job < remaining.length; job++) {
      if (remaining[job] > 0) {
        const used = Math.min(slice, remaining[job]);
        remaining[job] = remaining[job] - used;
        if (remaining[job] === 0) {
          order.push(job);
          unfinished = unfinished - 1;
        }
      }
    }
  }
  return order;
}

assert.deepEqual(finishOrder([5, 3, 8], 3), [1, 0, 2]);
assert.deepEqual(finishOrder([2, 2, 2], 1), [0, 1, 2]);
assert.deepEqual(finishOrder([], 3), []); // edge case: no jobs
assert.deepEqual(finishOrder([3, 1, 2], 5), [0, 1, 2]); // additional test: one round finishes everything
assert.deepEqual(finishOrder([1, 10], 2), [0, 1]);
console.log('Solution 44: all tests passed');
```

**Approach:** The outer `while` repeats rounds while some job is unfinished, and the inner `for` is one round. The state is one number per job: its remaining time. A job gets `Math.min(slice, remaining)` units, so a job with less than a full slice left uses only what it needs. A job is recorded at the moment its remaining time **becomes** 0, which is what makes the order the order of finishing, and finished jobs are skipped by the test `remaining[job] > 0`. Every job time is at least 1 and every turn removes at least 1, so the loop always ends.

**Dry run:** the call `finishOrder([5, 3, 8], 3)`.

| Round | Job 0 | Job 1 | Job 2 | `order` after the round |
|---|---|---|---|---|
| start | 5 left | 3 left | 8 left | `[]` |
| 1 | uses 3, 2 left | uses 3, 0 left: finished | uses 3, 5 left | `[1]` |
| 2 | uses 2, 0 left: finished | (skipped) | uses 3, 2 left | `[1, 0]` |
| 3 | (skipped) | (skipped) | uses 2, 0 left: finished | `[1, 0, 2]` |

**Time complexity:** O(r * j), where j is the number of jobs and r the number of rounds, which is at most the largest job time divided by `slice` (rounded up). Each round visits every job once.

**Space complexity:** O(j) auxiliary, for the `remaining` copy, plus O(j) for the result.

**Edge cases:** No jobs returns `[]`. A slice larger than every job finishes all jobs in the first round, in index order. Two jobs that finish in the same round are listed in index order.

**Additional test:** `finishOrder([3, 1, 2], 5)` returns `[0, 1, 2]` (also asserted in the code above).

### Solution 45: Reproduce the Trace

```js
const assert = require('node:assert/strict');

function reproduceTrace(steps) {
  const rows = [];
  let a = 1;
  let b = 0;
  for (let step = 1; step <= steps; step++) {
    b = b + a; // b changes first, so it adds the OLD a
    a = a + 2;
    rows.push([step, a, b]);
  }
  return rows;
}

assert.deepEqual(reproduceTrace(4), [[1, 3, 1], [2, 5, 4], [3, 7, 9], [4, 9, 16]]);
assert.deepEqual(reproduceTrace(0), []); // edge case: no steps
assert.deepEqual(reproduceTrace(1), [[1, 3, 1]]);
assert.deepEqual(reproduceTrace(6)[5], [6, 13, 36]); // additional test: the pattern continues
console.log('Solution 45: all tests passed');
```

**Approach:** Read the columns one at a time. `a` goes 3, 5, 7, 9: it rises by 2, so before step 1 it held 1. `b` goes 1, 4, 9, 16, rising by 3, 5, 7: those are the values `a` held in the row **above** (the old `a`), so `b` must change before `a` does. The first row confirms it: `b = 0 + 1`, where 1 is the starting `a`. Swapping the two update lines would make `b` add the new `a` and produce `[1, 3, 3]`, which does not match the table. (The same table also comes from step-number formulas, `a = 2 * step + 1` and `b = step * step`, but the loop is the dry-run view.)

**Dry run:** the call `reproduceTrace(4)`.

| Step | `b` before | `a` before | `b` after (`b + a`) | `a` after (`a + 2`) | Row pushed |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 3 | `[1, 3, 1]` |
| 2 | 1 | 3 | 4 | 5 | `[2, 5, 4]` |
| 3 | 4 | 5 | 9 | 7 | `[3, 7, 9]` |
| 4 | 9 | 7 | 16 | 9 | `[4, 9, 16]` |

**Time complexity:** O(n), where n is `steps`.

**Space complexity:** O(n) for the rows.

**Edge cases:** `steps = 0` returns `[]`. One step returns the first row of the table.

**Additional test:** `reproduceTrace(6)[5]` is `[6, 13, 36]` (also asserted in the code above).

### Solution 46: Arrival Time

```js
const assert = require('node:assert/strict');

function arrivalTime(departHour, departMinute, durationMinutes) {
  const totalMinutes = departHour * 60 + departMinute + durationMinutes;
  const days = Math.floor(totalMinutes / 1440); // 24 * 60 minutes in a day
  const minutesIntoDay = totalMinutes % 1440;
  const hour = Math.floor(minutesIntoDay / 60);
  const minute = minutesIntoDay % 60;
  let text = String(hour).padStart(2, '0') + ':' + String(minute).padStart(2, '0');
  if (days === 1) {
    text = text + ' (+1 day)';
  } else if (days > 1) {
    text = text + ' (+' + days + ' days)';
  }
  return text;
}

assert.equal(arrivalTime(8, 5, 45), '08:50');
assert.equal(arrivalTime(22, 30, 90), '00:00 (+1 day)');
assert.equal(arrivalTime(10, 0, 3000), '12:00 (+2 days)');
assert.equal(arrivalTime(23, 59, 0), '23:59'); // edge case: no travel
assert.equal(arrivalTime(0, 0, 1440), '00:00 (+1 day)'); // exactly one day later
assert.equal(arrivalTime(9, 5, 0), '09:05'); // additional test: two-digit padding
console.log('Solution 46: all tests passed');
```

**Approach:** Doing the carrying by hand in three places (minutes into hours, hours into days) is error-prone, so first turn the departure into **minutes since midnight**, add the duration, and carry once. Whole days are `Math.floor(total / 1440)`, the minutes left in the arrival day are `total % 1440`, and that leftover splits into an hour (`/ 60`, rounded down) and a minute (`% 60`). `padStart(2, '0')` writes `5` as `'05'`. The day text depends on the day count: nothing for 0, `day` for 1 and `days` for more.

**Dry run:** the call `arrivalTime(22, 30, 90)`.

| Step | Calculation | Value |
|---|---|---|
| 1 | `totalMinutes = 22 * 60 + 30 + 90` | 1440 |
| 2 | `days = Math.floor(1440 / 1440)` | 1 |
| 3 | `minutesIntoDay = 1440 % 1440` | 0 |
| 4 | `hour = Math.floor(0 / 60)`, `minute = 0 % 60` | 0 and 0 |
| 5 | text before the day part | `'00:00'` |
| 6 | `days === 1`, so add `' (+1 day)'` | `'00:00 (+1 day)'` |

**Time complexity:** O(1). A fixed number of arithmetic steps.

**Space complexity:** O(1) auxiliary (the result is a short string).

**Edge cases:** A duration of 0 gives the departure time with no day text. Exactly 1440 minutes gives the same clock time, one day later. A single-digit hour or minute is padded with a zero.

**Additional test:** `arrivalTime(9, 5, 0)` returns `'09:05'` (also asserted in the code above).

### Solution 47: Guessing Game Flowchart

```js
const assert = require('node:assert/strict');

function guessMessages(secret, guesses) {
  const messages = [];
  let tries = 0;
  while (tries < 3) {
    const guess = guesses[tries];
    tries = tries + 1;
    if (guess === secret) {
      messages.push('correct');
      return messages; // the early exit in the middle of the loop
    }
    if (guess < secret) {
      messages.push('too low');
    } else {
      messages.push('too high');
    }
  }
  return messages;
}

assert.deepEqual(guessMessages(7, [3, 9, 7]), ['too low', 'too high', 'correct']);
assert.deepEqual(guessMessages(7, [7, 1, 2]), ['correct']);
assert.deepEqual(guessMessages(7, [1, 2, 3, 7]), ['too low', 'too low', 'too low']); // the 4th guess is never made
assert.deepEqual(guessMessages(7, [9, 8, 7, 6]), ['too high', 'too high', 'correct']); // the third try is allowed
assert.deepEqual(guessMessages(5, [9, 9, 9]), ['too high', 'too high', 'too high']); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** Each box of the flowchart becomes one line, in the order the arrows lead through them. The top diamond is the loop condition, because the back arrow returns to it. The middle diamond has an arrow that **leaves** the loop, so it becomes `return` inside the loop. The last diamond has two arrows that both return to the top, so it is a plain `if` / `else` that does not leave. Reading `guesses[tries]` **before** adding 1 uses the right guess for this try. The `RETURN messages` after the loop is the `no` arrow of the top diamond.

**Dry run:** the call `guessMessages(7, [3, 9, 7])`.

| Check | `tries` | `tries < 3`? | `guess` | `guess === 7`? | `guess < 7`? | Pushed |
|---|---|---|---|---|---|---|
| 1 | 0 | yes | 3 | no | yes | `'too low'` |
| 2 | 1 | yes | 9 | no | no | `'too high'` |
| 3 | 2 | yes | 7 | **yes** | | `'correct'`, return |

**Time complexity:** O(1). The loop runs at most 3 times.

**Space complexity:** O(1) auxiliary (at most three messages).

**Edge cases:** A right first guess returns one message. Three wrong guesses end with no `'correct'`, and any later guess is ignored. A right guess on the third try still counts.

**Additional test:** `guessMessages(5, [9, 9, 9])` returns three `'too high'` messages (also asserted in the code above).

### Solution 48: Halve or Subtract Trace

```js
const assert = require('node:assert/strict');

function reduceToZeroRows(start) {
  const rows = [];
  let value = start;
  let step = 0;
  while (value > 0) {
    const before = value; // saved now, because the next lines change value
    let action;
    if (value % 2 === 0) {
      value = value / 2;
      action = 'halve';
    } else {
      value = value - 1;
      action = 'subtract';
    }
    step = step + 1;
    rows.push([step, before, action, value]);
  }
  return rows;
}

assert.deepEqual(reduceToZeroRows(6), [[1, 6, 'halve', 3], [2, 3, 'subtract', 2], [3, 2, 'halve', 1], [4, 1, 'subtract', 0]]);
assert.deepEqual(reduceToZeroRows(1), [[1, 1, 'subtract', 0]]);
assert.deepEqual(reduceToZeroRows(0), []); // edge case: the first check fails
assert.equal(reduceToZeroRows(14).length, 6); // additional test
assert.deepEqual(reduceToZeroRows(14)[0], [1, 14, 'halve', 7]);
console.log('Solution 48: all tests passed');
```

**Approach:** The loop runs while `value > 0`, so its length is not known in advance. `before` has to be copied at the top of the body: after the `if` / `else` the old value no longer exists. Exactly one branch runs per trip, and both set `action`, so the row can be pushed once, after the `if`. An odd number can never be halved to a whole number, which is why it loses 1 first, and the next trip then halves it.

**Dry run:** the call `reduceToZeroRows(6)`.

| Check | `value` | `value > 0`? | Branch | `value` after | Row pushed |
|---|---|---|---|---|---|
| 1 | 6 | yes | `halve` | 3 | `[1, 6, 'halve', 3]` |
| 2 | 3 | yes | `subtract` | 2 | `[2, 3, 'subtract', 2]` |
| 3 | 2 | yes | `halve` | 1 | `[3, 2, 'halve', 1]` |
| 4 | 1 | yes | `subtract` | 0 | `[4, 1, 'subtract', 0]` |
| 5 | 0 | no | | 0 | (none) |

**Time complexity:** O(log n), where n is `start`: at least every second trip halves the value, so there are at most about 2 * log2(n) + 1 trips.

**Space complexity:** O(log n) for the rows.

**Edge cases:** `start = 0` returns `[]`. `start = 1` needs one subtraction. A power of two (such as 8) only halves until 1, and then subtracts once.

**Additional test:** `reduceToZeroRows(14)` has 6 rows, the first being `[1, 14, 'halve', 7]` (also asserted in the code above).

### Solution 49: Bus Route Simulation

```js
const assert = require('node:assert/strict');

function busRoute(capacity, stops) {
  const rows = [];
  let onBoard = 0;
  for (let position = 0; position < stops.length; position++) {
    const off = stops[position][0];
    const wantOn = stops[position][1];
    onBoard = onBoard - off; // passengers leave first
    const freeSeats = capacity - onBoard; // counted after they have left
    const boarded = Math.min(freeSeats, wantOn);
    const refused = wantOn - boarded;
    onBoard = onBoard + boarded;
    rows.push([position + 1, off, boarded, refused, onBoard]);
  }
  return rows;
}

assert.deepEqual(busRoute(10, [[0, 6], [2, 7], [5, 3]]), [[1, 0, 6, 0, 6], [2, 2, 6, 1, 10], [3, 5, 3, 0, 8]]);
assert.deepEqual(busRoute(3, [[0, 5]]), [[1, 0, 3, 2, 3]]);
assert.deepEqual(busRoute(5, []), []); // edge case: no stops
assert.deepEqual(busRoute(4, [[0, 4], [4, 4], [4, 0]]), [[1, 0, 4, 0, 4], [2, 4, 4, 0, 4], [3, 4, 0, 0, 0]]); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** The order of events inside a stop is the rule, so the code follows it exactly: subtract those getting off, **then** count the free seats, then board. Counting the seats before the others left would refuse people who in fact have room. `Math.min(freeSeats, wantOn)` boards as many as fit but no more than want to, and what remains of `wantOn` is `refused`. `onBoard` is the one box that lasts from stop to stop.

**Dry run:** the call `busRoute(10, [[0, 6], [2, 7], [5, 3]])`.

| Stop | `off` | `onBoard` after leaving | `freeSeats` | `wantOn` | `boarded` | `refused` | `onBoard` after |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 10 | 6 | 6 | 0 | 6 |
| 2 | 2 | 4 | 6 | 7 | 6 | 1 | 10 |
| 3 | 5 | 5 | 5 | 3 | 3 | 0 | 8 |

**Time complexity:** O(n), where n is the number of stops.

**Space complexity:** O(n) for the rows.

**Edge cases:** No stops returns `[]`. A full bus with nobody leaving refuses everyone. A bus that empties and refills (the last test) shows that the free seats are counted after the exits.

**Additional test:** `busRoute(4, [[0, 4], [4, 4], [4, 0]])` returns three rows ending with `[3, 4, 0, 0, 0]` (also asserted in the code above).

### Solution 50: To-Do Session

```js
const assert = require('node:assert/strict');

function todoSession(commands) {
  const items = [];
  const output = [];
  for (const command of commands) {
    if (command.startsWith('add ')) {
      items.push({ text: command.slice(4), done: false });
    } else if (command.startsWith('done ')) {
      const number = Number(command.slice(5));
      if (number >= 1 && number <= items.length) {
        items[number - 1].done = true; // item numbers count from 1, array positions from 0
      } else {
        output.push('error: no item ' + number);
      }
    } else if (command === 'show') {
      if (items.length === 0) {
        output.push('(empty)');
      }
      for (let index = 0; index < items.length; index++) {
        let mark = ' ';
        if (items[index].done) {
          mark = 'x';
        }
        output.push(`${index + 1}. [${mark}] ${items[index].text}`);
      }
    }
  }
  return output;
}

assert.deepEqual(todoSession(['add buy milk', 'add call Ana', 'done 2', 'show']), ['1. [ ] buy milk', '2. [x] call Ana']);
assert.deepEqual(todoSession(['show']), ['(empty)']);
assert.deepEqual(todoSession(['add a', 'done 5']), ['error: no item 5']);
assert.deepEqual(todoSession(['add a', 'show', 'done 1', 'show']), ['1. [ ] a', '1. [x] a']);
assert.deepEqual(todoSession([]), []); // edge case: no commands
assert.deepEqual(todoSession(['add a', 'done 1', 'done 1', 'show']), ['1. [x] a']); // additional test: marking twice is harmless
console.log('Solution 50: all tests passed');
```

**Approach:** The state that lasts between commands is `items`, a list of small objects with a `text` and a `done` mark; `output` collects what the program prints. Each command is recognised by how it starts, and only `show` prints a listing. Item numbers count from 1, so item `n` is at position `n - 1`, which is why a valid number is from 1 to `items.length`. `show` loops over all items, writing each line with a template literal, and prints `(empty)` instead when there is nothing to list.

**Dry run:** the call `todoSession(['add buy milk', 'add call Ana', 'done 2', 'show'])`.

| Command | `items` afterwards | `output` afterwards |
|---|---|---|
| `'add buy milk'` | `[buy milk, not done]` | `[]` |
| `'add call Ana'` | `[buy milk, call Ana]`, both not done | `[]` |
| `'done 2'` | item 2 (`call Ana`) is now done | `[]` |
| `'show'` | unchanged | `['1. [ ] buy milk', '2. [x] call Ana']` |

**Time complexity:** O(c * k), where c is the number of commands and k the number of items: each `show` visits every item.

**Space complexity:** O(k + o), where k is the number of items and o the number of printed lines.

**Edge cases:** `show` on an empty list prints `(empty)`. A number past the end of the list prints the error line and changes nothing. Marking an item twice has the same effect as once.

**Additional test:** `['add a', 'done 1', 'done 1', 'show']` prints `['1. [x] a']` (also asserted in the code above).

