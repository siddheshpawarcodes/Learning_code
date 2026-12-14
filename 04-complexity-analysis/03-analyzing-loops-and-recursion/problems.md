# Analyzing Loops and Recursion: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 4** · **Level 3**
> **Prerequisites:** [Big O Notation: Time and Space](../02-big-o-notation/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Count the passes of single, stepped, nested and dependent loops, both with a counter and with a closed-form formula.
- Decide when loop counts add, multiply or must be summed, and use `n(n+1)/2`, `2^k - 1` and similar sums.
- Count the passes of halving, doubling, shrinking-by-a-fraction and growing-stride loops, and say why they are logarithmic or `O(sqrt(n))`.
- Notice when a loop is not what its header suggests: a step that scales with `n`, a bound that moves, nested loops that share an index.
- Count calls and peak stack depth of recursive functions with a tracker object, and draw the recursion tree.
- Write and solve the standard recurrences (`T(n-1) + c`, `T(n/2) + c`, `2T(n/2) + n`, `2T(n-1)` and a few unusual ones) by unrolling and tables, then check each formula against a counter.
- Separate time (all the calls) from stack space (the tallest chain of calls).

## The concept in brief

To analyze code, pick one basic operation and count how often it runs for an input of size `n`. Then reason a formula and check it with a counter. Nothing here is timed: a count is the same on every machine.

| Shape | Passes or calls | Class |
|---|---|---|
| `for (i = 0; i < n; i += s)` | `ceil(n / s)` | `O(n)` |
| Loops in a row | counts add | the bigger one |
| Nested, independent bounds | counts multiply | `n * m` |
| Nested, `j < i` | `0 + 1 + ... + (n-1) = n(n-1)/2` | `O(n^2)` |
| `size` halves or doubles | about `log2(n)` | `O(log n)` |
| `T(n) = T(n-1) + c` | `n + 1` calls | `O(n)` |
| `T(n) = 2T(n/2) + n` | `n log2 n + n` | `O(n log n)` |
| `T(n) = 2T(n-1) + c` | `2^(n+1) - 1` calls | `O(2^n)` |

## Syntax and important rules

There is no new syntax. Two templates cover almost every problem:

```text
Counter in a loop                    Tracker in a recursion
let passes = 0;                      const tracker = { calls: 0, depth: 0, peakDepth: 0 };
loop { passes += 1; }                every call: enter(tracker) ... leave(tracker)
return passes;                       calls = time, peakDepth = stack space
```

Rules that apply to every problem:

1. **Say what `n` means** before you state a complexity.
2. **Count by running.** The counting functions in these problems return numbers that are exact for the input. Where a problem asks for a formula, check it against a counter.
3. **Dependent bound: sum. Independent bounds: multiply. Blocks in a row: add.**
4. **A recursion has two costs:** the number of calls (time) and the peak depth (stack space).
5. **Do not use `Math.log` for exact counts.** Count halvings with a loop. Use `(n * n - n) / 2` instead of `n * (n - 1) / 2` when `n` can be 0, because `0 * -1` is `-0` and `assert.equal` treats `-0` and `0` as different.
6. The tracker helpers below are also in section D of the lesson. Copy them into any program that needs them.

```js
function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}
```

## Worked examples

### Worked Example 1: A Triangle With a Step of Two

**Restate the task.** The loops below make some number of passes for each `n`. Find a formula for the number of passes.

```text
for i from 0 to n - 1:
  for j = 0; j < i; j += 2:
    pass
```

**Inputs and outputs.** Input: `n >= 0`. Output: the number of passes.

**Count first, then guess.** Run the loops for small `n` and look at the numbers.

**Thinking.** Row `i` has `ceil(i / 2)` passes, about half of the `i` passes of the plain triangle. The plain triangle has about `n^2 / 2` passes, so this one should have about `n^2 / 4`. A guess is only a guess, so we compare the guess with the counter for many `n`.

**Pseudocode.**

```text
passes = 0
for i from 0 to n - 1:
    for j from 0 while j < i, step 2:
        passes = passes + 1
compare passes with floor(n * n / 4) for n = 0 to 200
```

**Code, with a test and its verified output.**

```js
function countSteppedTriangle(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 2) {
      passes += 1;
    }
  }
  return passes;
}

const counts = [];
for (let n = 0; n <= 8; n += 1) {
  counts.push(countSteppedTriangle(n));
}
console.log(counts.join(' '));

let allMatch = true;
for (let n = 0; n <= 200; n += 1) {
  if (countSteppedTriangle(n) !== Math.floor((n * n) / 4)) {
    allMatch = false;
  }
}
console.log('floor(n * n / 4) matches for n = 0 to 200:', allMatch);
```

```output
0 0 1 2 4 6 9 12 16
floor(n * n / 4) matches for n = 0 to 200: true
```

**Why it works, by trace.** For `n = 5` the rows have `0, 1, 1, 2, 2` passes, which add up to 6 and `floor(25 / 4) = 6`. The class is `O(n^2)`: halving the inner passes changes only the constant. Time is `O(n^2)`, auxiliary space `O(1)`.

### Worked Example 2: A Recursion That Skips by Two

**Restate the task.** `skipDown(n)` calls itself on `n - 2` while `n >= 2`. Count the calls and the peak depth.

**Inputs and outputs.** Input: `n >= 0`. Output: calls and peak depth, read from a tracker.

**Thinking.** The calls visit `n, n-2, n-4, ...` until the value is 0 or 1. That is a chain, so the calls and the depth should both be `floor(n / 2) + 1`. The recurrence is `T(n) = T(n-2) + c`, still linear: a step of 2 only halves a linear count.

**Pseudocode.**

```text
skipDown(n):
    enter
    if n >= 2: skipDown(n - 2)
    leave
```

**Code, with a test and its verified output.**

```js
function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function skipDown(n, tracker) {
  enter(tracker);
  if (n >= 2) {
    skipDown(n - 2, tracker);
  }
  leave(tracker);
}

for (const n of [0, 1, 9, 10, 1000]) {
  const tracker = makeTracker();
  skipDown(n, tracker);
  console.log(`skipDown(${n}): calls ${tracker.calls}, peak depth ${tracker.peakDepth}, floor(n / 2) + 1 = ${Math.floor(n / 2) + 1}`);
}
```

```output
skipDown(0): calls 1, peak depth 1, floor(n / 2) + 1 = 1
skipDown(1): calls 1, peak depth 1, floor(n / 2) + 1 = 1
skipDown(9): calls 5, peak depth 5, floor(n / 2) + 1 = 5
skipDown(10): calls 6, peak depth 6, floor(n / 2) + 1 = 6
skipDown(1000): calls 501, peak depth 501, floor(n / 2) + 1 = 501
```

**Why it works, by trace.** `skipDown(9)` calls 9, 7, 5, 3, 1 (five calls, all waiting at once). `skipDown(10)` calls 10, 8, 6, 4, 2, 0 (six calls). Time `O(n)`, stack space `O(n)`.

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice**, and say in your own words what goes in and what comes out.
3. **Predict before you code.** Work out the answer for a small input by hand with a table, then compare it with the `Example` block.
4. **Open the hints one at a time.** Hint 3 gives the idea, never the finished code.
5. **Write your code in a separate file**, such as `problem-07.js`, and run it on the examples. Tick the practice boxes.
6. **Only then read the solution.** Compare approaches, read the complexity notes and run the solution file.
7. From Problem 21 on, **write the formula on paper first** and let the counter check it.

Difficulty bands: problems 1 to 20 are **Beginner**, 21 to 30 are **Basic**, 31 to 40 are **Intermediate** and 41 to 50 are **Medium**. In every solution, `n` is named in the complexity lines.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Step That Scales | Beginner | Reading all three parts of a loop header |
| 2 | Passes Without Running | Beginner | Closed form for a stepped loop using ceiling division |
| 3 | Count Every Step | Beginner | Counting every step of a loop, then dropping constants |
| 4 | Bound That Moves | Beginner | A loop that changes its own limit |
| 5 | Pointers Closing In | Beginner | Two indexes closing in: the gap shrinks by both steps |
| 6 | Which Loop Goes Outside | Beginner | Counting loop tests in nested loops |
| 7 | Which n Gives This Count | Beginner | Working backwards from a triangular count |
| 8 | Spreading From the Middle | Beginner | Two indexes moving apart: the farther end decides |
| 9 | Capped Inner Bound | Beginner | A dependent bound that stops growing |
| 10 | Digits in Any Base | Beginner | Dividing by a base: the passes are the digits |
| 11 | Floor or Ceiling | Beginner | Halving gives floor(log2 n), doubling gives ceil(log2 n) |
| 12 | Shrink by a Third | Beginner | Any constant fraction gives a logarithm |
| 13 | Recurrence Table for Halving | Beginner | Building T(n) = T(n/2) + c as a table |
| 14 | Recurrence Table for Doubling | Beginner | Building T(n) = 2T(n-1) + c as a table |
| 15 | Recurrence Table for a Countdown | Beginner | Building T(n) = T(n-1) + c as a table |
| 16 | Fix the Missed Base Calls | Beginner | Counting the call that reaches the base case |
| 17 | Fix the Float Logarithm | Beginner | Exact digit counts without Math.log |
| 18 | Odd Rows Make a Square | Beginner | A dependent bound that grows by 2 |
| 19 | Two Ways to Stop | Beginner | A loop with two exit conditions |
| 20 | The Size Is the Gap | Beginner | What n means for a recursion with two parameters |
| 21 | Any Base, Same Class | Basic | Loops that multiply by a factor |
| 22 | Skip Every Other Column | Basic | A nested loop with a stepped inner loop |
| 23 | Halving Inside Linear | Basic | An inner count that does not depend on the outer variable |
| 24 | Doubling Outer, Growing Inner | Basic | A geometric sum is linear, not n log n |
| 25 | Digits of Every Number | Basic | A loop that calls a logarithmic loop |
| 26 | Calls in a Recursive Palindrome Check | Basic | Recursion with an early exit |
| 27 | Three Calls on Halves | Basic | T(n) = 3T(n/2) + c grows between n and n squared |
| 28 | Same Calls, Different Work | Basic | Work inside each call changes the total |
| 29 | Exponential With a Loop | Basic | T(n) = 2T(n-1) + n and its closed form |
| 30 | Three-Way Recursion Calls | Basic | Calls grow faster with every extra call |
| 31 | Harmonic Loop | Intermediate | An inner step that grows with the outer variable |
| 32 | Nested but Linear | Intermediate | A shared index keeps nested loops linear |
| 33 | Square Inner Bound | Intermediate | A sum of squares makes two loops cubic |
| 34 | Lopsided Split Costs | Intermediate | A split into 1 and n-1: quadratic work, linear stack |
| 35 | Odd Steps Cost Extra | Intermediate | Calls of a halve-or-subtract recursion |
| 36 | Log Work Per Call | Intermediate | T(n) = T(n/2) + log n is O(log^2 n) |
| 37 | Calls That Take Square Roots | Intermediate | T(n) = T(sqrt n) + c is O(log log n) |
| 38 | Subarray Sums From Scratch | Intermediate | Three nested dependent loops |
| 39 | Growing Strides | Intermediate | A loop whose step keeps growing |
| 40 | Halving Work Adds Up to 2n | Intermediate | T(n) = T(n/2) + n |
| 41 | Stack Limit Planner | Medium | Largest input that fits a stack limit |
| 42 | Merge-Shaped Work | Medium | Exact closed form for T(n) = T(floor(n/2)) + T(ceil(n/2)) + n |
| 43 | Uneven Split Work | Medium | An uneven split is still n log n |
| 44 | Factorial Blow-Up Count | Medium | A loop of calls inside each call |
| 45 | Pruned Subset Calls | Medium | Pruning shrinks the tree but not the worst case |
| 46 | Pascal Recursion Calls | Medium | Leaves equal the answer: calls = 2 * value - 1 |
| 47 | Work Grows With Depth | Medium | Work that grows with depth adds a log factor |
| 48 | Sieve Against Trial Division | Medium | Comparing the operation counts of two algorithms |
| 49 | Loops Inside Recursion | Medium | Analyzing a function that loops and recurses |
| 50 | Counting Up in Binary | Medium | A nested loop whose total cost stays under 2n |

## Problems

### Problem 01: Step That Scales

- **Difficulty:** Beginner
- **Concepts:** loop step, reading a loop header, constant number of passes
- **Problem description:** The loop below goes up to `n`, but its step depends on `n`: the step is `Math.floor(n / 10) + 1`. Write `countScaledStepPasses(n)` that runs the loop with a counter and returns the number of passes. Try `n = 10`, `100` and `1000000` and watch the count. A loop that runs "up to `n`" is not always linear: you have to look at the step as well.

  ```text
  step = Math.floor(n / 10) + 1
  for i = 0; i < n; i += step:
    pass
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countScaledStepPasses(10)
  Output: 5
  Input:  countScaledStepPasses(100)
  Output: 10
  Input:  countScaledStepPasses(0)
  Output: 0
  ```

- **Explanation:** For `n = 100` the step is 11, so `i` takes the values 0, 11, 22, ..., 99 (ten values; the next, 110, is not below 100). For `n = 10` the step is 2: 0, 2, 4, 6, 8, which is 5 passes. For `n` below 10 the step is 1 and every number is visited.
- **Hints:**
  - **Hint 1:** Work out the step for `n = 100` first.
  - **Hint 2:** The step is more than `n / 10`, so how many steps fit before `i` reaches `n`?
  - **Hint 3:** Compute `step` once. Then run `for (let i = 0; i < n; i += step)` with a counter that grows by 1 in the body. Return the counter.
- **Starter code:**

  ```js
  function countScaledStepPasses(n) {
    // TODO: compute the step, run the loop and count the passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Passes Without Running

- **Difficulty:** Beginner
- **Concepts:** closed form, ceiling division, counting by formula
- **Problem description:** Running a loop to count it takes as long as the loop. A formula gives the same number at once. Write `passesByFormula(start, stop, step)` that returns the number of passes of `for (let i = start; i < stop; i += step)` using arithmetic only, with no loop. Think about what happens when `stop` is not a whole number of steps away from `start`.
- **Input:** `start`, `stop` (whole numbers) and `step` (a whole number of at least 1).
- **Output:** The number of passes.
- **Constraints:** `-1000 <= start, stop <= 1000`, `1 <= step <= 100`. Use `Math.ceil`. Do not use a loop.
- **Example:**

  ```text
  Input:  passesByFormula(2, 10, 3)
  Output: 3
  Input:  passesByFormula(0, 9, 3)
  Output: 3
  Input:  passesByFormula(5, 5, 1)
  Output: 0
  ```

- **Explanation:** For `(2, 10, 3)` the distance is 8 and `8 / 3` is about 2.67. A third step is still needed to reach the last value (8), so we round up to 3. For `(0, 9, 3)` the distance divides exactly: `i = 0, 3, 6`, so 3.
- **Hints:**
  - **Hint 1:** How far is it from `start` to `stop`? How many steps of size `step` fit into that distance?
  - **Hint 2:** A partly used last step still counts as a pass, so round up instead of down.
  - **Hint 3:** If `stop <= start`, the answer is 0. Otherwise it is the distance `stop - start`, divided by `step`, rounded up.
- **Starter code:**

  ```js
  function passesByFormula(start, stop, step) {
    // TODO: return the number of passes with arithmetic only
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count Every Step

- **Difficulty:** Beginner
- **Concepts:** counting every step, constants, linear time
- **Problem description:** Count more than the passes: count every step the computer takes in `sumUpTo` below. The rule is **1 step for each simple statement, 1 step for the loop's starting assignment, 1 step for every test of the loop condition (including the final test that fails), and 1 step for every update**. Write `countStepsOfSumLoop(n)` that runs the same loop with a step counter and returns the total. You will see a formula of the form `3n + 4`, and Big O keeps only the `n`.

  ```text
  function sumUpTo(n) {
    let total = 0;                        // 1 step
    for (let i = 1; i <= n; i += 1) {     // 1 step to start, 1 per test, 1 per update
      total += i;                         // 1 step per pass
    }
    return total;                         // 1 step
  }
  ```

- **Input:** `n`, a whole number.
- **Output:** The total number of steps.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  countStepsOfSumLoop(0)
  Output: 4
  Input:  countStepsOfSumLoop(5)
  Output: 19
  ```

- **Explanation:** For `n = 0` the steps are `total = 0` (1), the starting assignment (1), one failing test (1) and `return` (1): 4 steps. For `n = 5`, each of the 5 passes costs a test, the body and an update (3 steps), so `5 * 3 + 4 = 19`.
- **Hints:**
  - **Hint 1:** Which lines run once, and which lines run once per pass?
  - **Hint 2:** The test runs one more time than the body, because the last test is the one that fails.
  - **Hint 3:** Add the steps that happen once (three of them, plus the failing test) before and after the loop, and add 3 inside the loop body for the passing test, the body and the update.
- **Starter code:**

  ```js
  function countStepsOfSumLoop(n) {
    // TODO: run the loop and count every step by the rule above
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Bound That Moves

- **Difficulty:** Beginner
- **Concepts:** loop bound changed inside the body, two variables meeting, passes
- **Problem description:** In the loop below, the body changes the very variable that the loop condition uses as its limit. `i` goes up by 1 on every pass, and `bound` goes down by 1. Write `countMovingBoundPasses(n)` that runs the loop with a counter and returns the number of passes. The count is not `n`: find out what it is, and why.

  ```text
  i = 0
  bound = n
  while i < bound:
    pass
    i = i + 1
    bound = bound - 1
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  countMovingBoundPasses(10)
  Output: 5
  Input:  countMovingBoundPasses(7)
  Output: 4
  Input:  countMovingBoundPasses(0)
  Output: 0
  ```

- **Explanation:** For `n = 7` the pairs (`i`, `bound`) are (0, 7), (1, 6), (2, 5) and (3, 4), all with `i < bound`: 4 passes. Then (4, 3) stops the loop. The two variables approach each other by 2 on every pass, so the loop makes about half as many passes as `n`.
- **Hints:**
  - **Hint 1:** Write the pairs (`i`, `bound`) for `n = 7`, one per pass.
  - **Hint 2:** How much closer do `i` and `bound` get on one pass?
  - **Hint 3:** `i = 0`, `bound = n`, `passes = 0`. While `i < bound`: add 1 to `passes`, add 1 to `i`, subtract 1 from `bound`. Return `passes`.
- **Starter code:**

  ```js
  function countMovingBoundPasses(n) {
    // TODO: run the loop in the description and count the passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Pointers Closing In

- **Difficulty:** Beginner
- **Concepts:** two indexes moving toward each other, unequal speeds, passes
- **Problem description:** Two indexes start at the two ends of a list of `n` items: `left` at position 0 and `right` at position `n - 1`. On every pass `left` moves right by `leftStep` and `right` moves left by `rightStep`. The loop runs while `left < right`. Write `countClosingInPasses(n, leftStep, rightStep)` that runs this loop with a counter and returns the number of passes. Moving two indexes at once does not change the class of the loop, but it changes the constant.

  ```text
  left = 0
  right = n - 1
  while left < right:
    pass
    left = left + leftStep
    right = right - rightStep
  ```

- **Input:** `n` (whole number), `leftStep` and `rightStep` (whole numbers of at least 1).
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 100000`, `1 <= leftStep, rightStep <= 10`.
- **Example:**

  ```text
  Input:  countClosingInPasses(10, 1, 1)
  Output: 5
  Input:  countClosingInPasses(10, 1, 2)
  Output: 3
  Input:  countClosingInPasses(1, 1, 1)
  Output: 0
  ```

- **Explanation:** With steps 1 and 2 on `n = 10`, the pairs (`left`, `right`) are (0, 9), (1, 7), (2, 5) and then (3, 3), which fails the test. So 3 passes. The gap between the indexes shrinks by `leftStep + rightStep` on every pass.
- **Hints:**
  - **Hint 1:** What is the gap `right - left` at the start? By how much does it shrink in one pass?
  - **Hint 2:** The loop stops when the gap is no longer positive.
  - **Hint 3:** `left = 0`, `right = n - 1`, `passes = 0`. While `left < right`: add 1 to `passes`, then move both indexes. Return `passes`.
- **Starter code:**

  ```js
  function countClosingInPasses(n, leftStep, rightStep) {
    // TODO: run the loop and return the number of passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Which Loop Goes Outside

- **Difficulty:** Beginner
- **Concepts:** counting loop tests, nested loops, loop order
- **Problem description:** Two nested loops can run over the same two lists in either order, and the body runs the same number of times: `outerSize * innerSize`. But the **tests** of the loop conditions also take steps. Use this rule: every test of a loop condition costs 1 step (including the final test that fails), and every run of the body costs 1 step. Starting assignments and updates are free. Write `countNestedLoopSteps(outerSize, innerSize)` that runs the two nested loops below with a step counter and returns the total number of steps. Then compare `(3, 1000)` with `(1000, 3)`.

  ```text
  for o = 0; o < outerSize; o += 1:       (each test is 1 step)
    for i = 0; i < innerSize; i += 1:     (each test is 1 step)
      body                                (1 step)
  ```

- **Input:** `outerSize` and `innerSize` (whole numbers).
- **Output:** The total number of steps.
- **Constraints:** `0 <= outerSize, innerSize <= 2000`.
- **Example:**

  ```text
  Input:  countNestedLoopSteps(3, 4)
  Output: 31
  Input:  countNestedLoopSteps(4, 3)
  Output: 33
  Input:  countNestedLoopSteps(0, 5)
  Output: 1
  ```

- **Explanation:** For `(3, 4)` the outer loop tests 4 times (3 successes and the failing test). Each of the 3 outer passes runs the inner loop: 5 tests and 4 body runs, 9 steps. Total: `4 + 3 * 9 = 31`. For `(4, 3)` it is `5 + 4 * 7 = 33`. The inner loop's failing test is paid once per outer pass, so the loop with the larger size should go inside.
- **Hints:**
  - **Hint 1:** Count the tests of the outer loop, and the steps of one complete run of the inner loop.
  - **Hint 2:** The inner loop starts again for every outer pass.
  - **Hint 3:** `steps = 0`. Outer loop: add 1 for every test that passes. Inside it add 1 for every inner test that passes, 1 for the body, and 1 for the inner loop's failing test. After the outer loop, add 1 for its failing test.
- **Starter code:**

  ```js
  function countNestedLoopSteps(outerSize, innerSize) {
    // TODO: run the loops and count every test and every body run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Which n Gives This Count

- **Difficulty:** Beginner
- **Concepts:** triangular sums, working backwards from a count, budgets
- **Problem description:** The loops below make `0 + 1 + ... + (n - 1)` passes, which is `n * (n - 1) / 2`. Sometimes you know the count and need the size: how big an input produces this many passes? Write `sizeFromTrianglePasses(passes)` that returns the value of `n` for which the loops make exactly `passes` passes, or `-1` if no `n` does. Do it without trying every `n` from scratch: add the rows `1, 2, 3, ...` one at a time until you reach or pass `passes`.

  ```text
  for i from 0 to n - 1:
    for j from 0 to i - 1:
      pass
  ```

- **Input:** `passes`, a whole number.
- **Output:** The size `n`, or `-1`.
- **Constraints:** `1 <= passes <= 10000000000`.
- **Example:**

  ```text
  Input:  sizeFromTrianglePasses(45)
  Output: 10
  Input:  sizeFromTrianglePasses(6)
  Output: 4
  Input:  sizeFromTrianglePasses(7)
  Output: -1
  ```

- **Explanation:** The rows of the loops are 0, 1, 2, 3, ...: for `n = 10` the nine rows 1 to 9 add up to 45. So 45 passes means `n = 10`. The totals 1, 3, 6, 10, ... jump over 7, so no size gives exactly 7 passes.
- **Hints:**
  - **Hint 1:** Write the total number of passes for `n = 2, 3, 4, 5`.
  - **Hint 2:** Each larger `n` adds one more row to the triangle, and that row has one pass more than the row before it.
  - **Hint 3:** `total = 0`, `n = 1`. While `total < passes`: add `n` to `total` and add 1 to `n`. Then if `total` equals `passes` return `n`, otherwise return `-1`.
- **Starter code:**

  ```js
  function sizeFromTrianglePasses(passes) {
    // TODO: return the n whose triangle has exactly this many passes, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Spreading From the Middle

- **Difficulty:** Beginner
- **Concepts:** two indexes moving apart, worst case depends on the start, passes
- **Problem description:** Two indexes start at the same position `center` in a list of `n` items. On every pass, `left` moves one step to the left unless it is already at 0, and `right` moves one step to the right unless it is already at `n - 1`. The loop runs while at least one of them can still move. Write `countSpreadPasses(n, center)` that runs the loop with a counter and returns the number of passes. Notice that the count depends on where the center is: the worst case is a center at one end.

  ```text
  left = center
  right = center
  while left > 0 or right < n - 1:
    pass
    if left > 0: left = left - 1
    if right < n - 1: right = right + 1
  ```

- **Input:** `n` (whole number of at least 1) and `center` (a position from 0 to `n - 1`).
- **Output:** The number of passes.
- **Constraints:** `1 <= n <= 100000`, `0 <= center < n`.
- **Example:**

  ```text
  Input:  countSpreadPasses(10, 4)
  Output: 5
  Input:  countSpreadPasses(10, 0)
  Output: 9
  Input:  countSpreadPasses(1, 0)
  Output: 0
  ```

- **Explanation:** For `(10, 4)`, `left` needs 4 passes to reach 0 and `right` needs 5 to reach 9. The loop runs until both are done: 5 passes. For a center at the end (`(10, 0)`), `right` needs 9 passes.
- **Hints:**
  - **Hint 1:** How many passes does `left` need to reach 0? How many does `right` need to reach `n - 1`?
  - **Hint 2:** The loop continues while either one can still move.
  - **Hint 3:** Run the loop exactly as written with a counter in the body. Return the counter.
- **Starter code:**

  ```js
  function countSpreadPasses(n, center) {
    // TODO: run the loop and return the number of passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Capped Inner Bound

- **Difficulty:** Beginner
- **Concepts:** dependent bound that saturates, closed form, linear after the cap
- **Problem description:** In the loops below, the inner bound grows with `i` as in a triangle, but it can never exceed `cap`: it is `Math.min(i, cap)`. Write `countCappedInnerPasses(n, cap)` that runs the loops and returns the number of inner passes. Compare a small `cap` with a huge one. With a huge `cap` the loops are a triangle (quadratic). With a fixed small `cap` the inner loop stops growing, and the total is only linear in `n`.

  ```text
  for i from 0 to n - 1:
    for j from 0 to Math.min(i, cap) - 1:
      pass
  ```

- **Input:** `n` and `cap` (whole numbers).
- **Output:** The number of inner passes.
- **Constraints:** `0 <= n <= 3000`, `0 <= cap <= 3000`.
- **Example:**

  ```text
  Input:  countCappedInnerPasses(10, 5)
  Output: 35
  Input:  countCappedInnerPasses(10, 100)
  Output: 45
  Input:  countCappedInnerPasses(10, 0)
  Output: 0
  ```

- **Explanation:** For `(10, 5)` the row lengths are 0, 1, 2, 3, 4, 5, 5, 5, 5, 5: the sum is `10 + 25 = 35`. For `cap = 100` the cap is never reached, so the rows are 0 to 9 and the total is 45, the triangle. Once `i` passes the cap, every row has the same length.
- **Hints:**
  - **Hint 1:** Write the row lengths for `(10, 5)`.
  - **Hint 2:** The rows are 0, 1, 2, ..., up to the cap, and then stay at the cap.
  - **Hint 3:** Run the two loops with the inner bound `Math.min(i, cap)` and a counter in the inner body. Return the counter.
- **Starter code:**

  ```js
  function countCappedInnerPasses(n, cap) {
    // TODO: count the inner passes of the loops in the description
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Digits in Any Base

- **Difficulty:** Beginner
- **Concepts:** loop dividing by a base, logarithm of a value, number of digits
- **Problem description:** The loop below removes the last digit of `n` written in base `base` on every pass: dividing by the base and rounding down. Write `countDigitPasses(n, base)` that runs it on a copy of `n` and returns the number of passes, which is the number of digits of `n` in that base. For base 10 these are the usual decimal digits, for base 2 they are the bits, and for base 16 the hexadecimal digits. The bigger the base, the fewer the passes.

  ```text
  remaining = n
  while remaining > 0:
    remaining = Math.floor(remaining / base)
  ```

- **Input:** `n` (whole number, the **value**) and `base` (whole number of at least 2).
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 9007199254740991`, `2 <= base <= 36`.
- **Example:**

  ```text
  Input:  countDigitPasses(255, 10)
  Output: 3
  Input:  countDigitPasses(255, 2)
  Output: 8
  Input:  countDigitPasses(255, 16)
  Output: 2
  ```

- **Explanation:** `255` has 3 decimal digits, 8 binary digits (`11111111`) and 2 hexadecimal digits (`ff`). In base 16 the loop goes 255, 15, 0: two passes. For `n = 0` the loop does not start, so the answer is 0 even though 0 is usually written with one digit.
- **Hints:**
  - **Hint 1:** Follow `remaining` by hand for `255` in base 16.
  - **Hint 2:** Work on a copy, so that `n` keeps its value.
  - **Hint 3:** `remaining = n`, `passes = 0`. While `remaining > 0`: divide by `base` rounding down, and add 1 to `passes`. Return `passes`.
- **Starter code:**

  ```js
  function countDigitPasses(n, base) {
    // TODO: count how many times n can be divided by base before nothing is left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Floor or Ceiling

- **Difficulty:** Beginner
- **Concepts:** halving loop, doubling loop, `floor(log2 n)` versus `ceil(log2 n)`
- **Problem description:** Two loops count the same thing from opposite ends. The **halving** loop starts with `size = n` and halves it (rounding down) while `size > 1`. The **doubling** loop starts with `size = 1` and doubles it while `size < n`. Write `halvingAndDoublingPasses(n)` that runs both with counters and returns `{ halving, doubling, isPowerOfTwo }`, where `isPowerOfTwo` is `true` when the two counts are equal. The halving count is `floor(log2(n))` and the doubling count is `ceil(log2(n))`, so they differ by exactly 1, unless `n` is a power of two.
- **Input:** `n`, a whole number of at least 1.
- **Output:** An object with the two counts and the boolean.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  halvingAndDoublingPasses(16)
  Output: { halving: 4, doubling: 4, isPowerOfTwo: true }
  Input:  halvingAndDoublingPasses(100)
  Output: { halving: 6, doubling: 7, isPowerOfTwo: false }
  Input:  halvingAndDoublingPasses(1)
  Output: { halving: 0, doubling: 0, isPowerOfTwo: true }
  ```

- **Explanation:** `100` halves to 50, 25, 12, 6, 3 and 1: six passes. The doubling loop uses `size = 1, 2, 4, 8, 16, 32, 64` (all below 100): seven passes, because 64 doubles to 128, which is the first value not below 100. For `n = 16` both loops make 4 passes.
- **Hints:**
  - **Hint 1:** Write the values of `size` in each loop for `n = 100`.
  - **Hint 2:** Use two separate counters, and copy `n` into the halving loop's variable.
  - **Hint 3:** Halving: `size = n`, while `size > 1` halve it and add 1. Doubling: `size = 1`, while `size < n` double it and add 1. Compare the two counts for `isPowerOfTwo`.
- **Starter code:**

  ```js
  function halvingAndDoublingPasses(n) {
    // TODO: return { halving, doubling, isPowerOfTwo }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Shrink by a Third

- **Difficulty:** Beginner
- **Concepts:** shrinking by a fraction, logarithm base 3/2, constant factors
- **Problem description:** A loop does not have to halve its variable to be logarithmic: it is enough to cut it by a constant fraction on every pass. This loop keeps two thirds of `size` on every pass (rounding down) until `size` reaches 1. Write `countShrinkPasses(n)` that runs it with a counter and returns the number of passes. Compare it with the halving loop for a large `n`: the count is bigger, but only by a constant factor.

  ```text
  size = n
  while size > 1:
    size = Math.floor(size * 2 / 3)
  ```

- **Input:** `n`, a whole number of at least 1.
- **Output:** The number of passes.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countShrinkPasses(100)
  Output: 10
  Input:  countShrinkPasses(3)
  Output: 2
  Input:  countShrinkPasses(1)
  Output: 0
  ```

- **Explanation:** For `n = 100` the sizes are 66, 44, 29, 19, 12, 8, 5, 3, 2 and 1: ten passes. For `n = 3` the sizes are 2 and then 1: two passes. For `n = 1` the loop does not start. Halving the same `n` takes 6 passes, so this loop needs about 1.7 times as many.
- **Hints:**
  - **Hint 1:** Write the values of `size` for `n = 100`.
  - **Hint 2:** Each pass multiplies `size` by about 2/3. How many such steps does it take to go from `n` down to 1?
  - **Hint 3:** `size = n`, `passes = 0`. While `size > 1`: set `size` to the rounded-down value of two thirds of it, and add 1 to `passes`. Return `passes`.
- **Starter code:**

  ```js
  function countShrinkPasses(n) {
    // TODO: count how many times size can be reduced to two thirds before it reaches 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Recurrence Table for Halving

- **Difficulty:** Beginner
- **Concepts:** recurrence `T(n) = T(n/2) + c`, table for powers of two, logarithmic growth
- **Problem description:** A recursion on `n` makes one call on `n / 2` and does a fixed amount `step` of its own work, so `T(n) = T(n / 2) + step`, and `T(1) = base`. Write `buildHalvingTable(lastExponent, base, step)` that returns an array of objects `{ n, cost }` for `n = 1, 2, 4, ..., 2^lastExponent`, each cost computed from the **previous** entry. Look at the numbers: every time `n` doubles, the cost goes up by the same amount. That is what a logarithm looks like in a table.
- **Input:** `lastExponent` (whole number), `base` and `step` (whole numbers).
- **Output:** An array of `lastExponent + 1` objects.
- **Constraints:** `0 <= lastExponent <= 30`, `0 <= base, step <= 1000`.
- **Example:**

  ```text
  Input:  buildHalvingTable(3, 5, 2)
  Output: [{ n: 1, cost: 5 }, { n: 2, cost: 7 }, { n: 4, cost: 9 }, { n: 8, cost: 11 }]
  Input:  buildHalvingTable(0, 4, 1)
  Output: [{ n: 1, cost: 4 }]
  ```

- **Explanation:** `T(1) = 5`. Then `T(2) = T(1) + 2 = 7`, `T(4) = T(2) + 2 = 9` and `T(8) = T(4) + 2 = 11`. After `k` doublings the cost is `base + step * k`, which is `base + step * log2(n)`.
- **Hints:**
  - **Hint 1:** The first entry is `n = 1` with the cost `base`.
  - **Hint 2:** Each later entry doubles `n` and adds `step` to the cost of the entry before it.
  - **Hint 3:** Start with `[{ n: 1, cost: base }]`. For `exponent` from 1 to `lastExponent`, add an entry with `n = 2 ** exponent` and `cost` equal to the previous cost plus `step`.
- **Starter code:**

  ```js
  function buildHalvingTable(lastExponent, base, step) {
    // TODO: return the table [{ n, cost }, ...] for n = 1, 2, 4, ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Recurrence Table for Doubling

- **Difficulty:** Beginner
- **Concepts:** recurrence `T(n) = 2T(n-1) + c`, table, exponential growth
- **Problem description:** A recursion on `n` makes **two** calls on `n - 1` and does a fixed amount `step` of its own work, so `T(n) = 2T(n - 1) + step`, and `T(0) = base`. Write `buildDoublingRecurrenceTable(lastN, base, step)` that returns an array holding `T(0), T(1), ..., T(lastN)`, each computed from the previous entry. Compare the numbers with the table of Problem 15: there the cost grew by a fixed amount at each row, and here it roughly doubles.
- **Input:** `lastN` (whole number), `base` and `step` (whole numbers).
- **Output:** An array of `lastN + 1` numbers.
- **Constraints:** `0 <= lastN <= 30`, `0 <= base, step <= 1000`.
- **Example:**

  ```text
  Input:  buildDoublingRecurrenceTable(4, 1, 1)
  Output: [1, 3, 7, 15, 31]
  Input:  buildDoublingRecurrenceTable(3, 0, 1)
  Output: [0, 1, 3, 7]
  Input:  buildDoublingRecurrenceTable(0, 5, 2)
  Output: [5]
  ```

- **Explanation:** For `(4, 1, 1)`: `T(0) = 1`, `T(1) = 2 * 1 + 1 = 3`, `T(2) = 2 * 3 + 1 = 7`, `T(3) = 15`, `T(4) = 31`. Each entry is one less than a power of two: `T(n) = 2^(n + 1) - 1`. With `base = 0` the numbers are `2^n - 1`.
- **Hints:**
  - **Hint 1:** The first entry is known without any calculation.
  - **Hint 2:** Every later entry needs only the entry just before it, doubled, plus `step`.
  - **Hint 3:** Start the table with `[base]`. For `k` from 1 to `lastN`, add `2 * table[k - 1] + step` to the end. Return the table.
- **Starter code:**

  ```js
  function buildDoublingRecurrenceTable(lastN, base, step) {
    // TODO: return [T(0), T(1), ..., T(lastN)] for T(n) = 2T(n-1) + step
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Recurrence Table for a Countdown

- **Difficulty:** Beginner
- **Concepts:** recurrence, unrolling, base case value, table
- **Problem description:** The cost of a linear recursion is described by `T(0) = base` (the cost of the base-case call) and `T(k) = T(k - 1) + step` (each extra level adds one more call's own work). Write `buildRecurrenceTable(lastN, base, step)` that returns an array holding `T(0), T(1), ..., T(lastN)`, each computed from the previous entry. Look at the numbers and find the pattern in them: that is what **unrolling** a recurrence finds.
- **Input:** `lastN` (the largest `n`), `base` and `step` (whole numbers).
- **Output:** An array of `lastN + 1` numbers.
- **Constraints:** `0 <= lastN <= 1000`, `0 <= base <= 1000`, `0 <= step <= 1000`.
- **Example:**

  ```text
  Input:  buildRecurrenceTable(4, 3, 2)
  Output: [3, 5, 7, 9, 11]
  Input:  buildRecurrenceTable(0, 7, 5)
  Output: [7]
  Input:  buildRecurrenceTable(3, 0, 1)
  Output: [0, 1, 2, 3]
  ```

- **Explanation:** For `(4, 3, 2)`, `T(0) = 3`, then `T(1) = 3 + 2 = 5`, `T(2) = 5 + 2 = 7`, and so on. Every entry is `base + step * k`, so the growth is linear.
- **Hints:**
  - **Hint 1:** The first entry is known without any calculation.
  - **Hint 2:** Every later entry needs only the entry just before it.
  - **Hint 3:** Start the table with `[base]`. For `k` from 1 to `lastN`, add `table[k - 1] + step` to the end. Return the table.
- **Starter code:**

  ```js
  function buildRecurrenceTable(lastN, base, step) {
    // TODO: return [T(0), T(1), ..., T(lastN)]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Missed Base Calls

- **Difficulty:** Beginner
- **Concepts:** counting calls, base case, off-by-one
- **Problem description:** A student wants to count the calls of a countdown recursion, but the counter is placed *after* the base-case check, so the call that reaches `n === 0` is never counted. The program reports `n` calls when the true number is `n + 1`. Fix `countdownCounting` so that every call is counted, and complete `countCountdownCalls(n)` so that it returns the total number of calls for `n`.
- **Input:** `n`, a whole number.
- **Output:** The number of calls the recursion makes, including the one that stops it.
- **Constraints:** `0 <= n <= 2000`. Use recursion.
- **Example:**

  ```text
  Input:  countCountdownCalls(3)
  Output: 4
  Input:  countCountdownCalls(0)
  Output: 1
  Input:  countCountdownCalls(10)
  Output: 11
  ```

- **Explanation:** For `n = 3` the calls are for 3, 2, 1 and 0: four calls. The buggy version returns early on `n === 0` before it reaches the counter line, so it counts only 3, 2 and 1.
- **Hints:**
  - **Hint 1:** Which call returns before the counter line runs?
  - **Hint 2:** The counter should change at the very top of the function, before any early return.
  - **Hint 3:** Move the `counter.calls += 1` line above the base-case `if`. In `countCountdownCalls`, create `{ calls: 0 }`, run the fixed function on `n`, and return the counter's `calls`.
- **Starter code:**

  ```js
  function countdownCounting(n, counter) {
    if (n === 0) {
      return;
    }
    counter.calls += 1; // BUG: the call that reaches n === 0 is never counted
    countdownCounting(n - 1, counter);
  }

  function countCountdownCalls(n) {
    // TODO: fix countdownCounting, then use it to return the total number of calls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Float Logarithm

- **Difficulty:** Beginner
- **Concepts:** floating-point error, exact counts, avoiding `Math.log`
- **Problem description:** The function below should return the number of digits of a positive whole number. It uses `Math.log(n) / Math.log(10)`, and it fails for `1000`: the division gives `2.9999999999999996`, which rounds down to 2, so the function says 3 digits instead of 4. Replace the body of `digitCountFixed(n)` with an exact loop that divides by 10, so that the answer is right for every `n`.
- **Input:** `n`, a whole number of at least 1.
- **Output:** The number of digits of `n`.
- **Constraints:** `1 <= n <= 9007199254740991`. Do not use `Math.log`, `Math.log10` or string conversion.
- **Example:**

  ```text
  Input:  digitCountFixed(1000)
  Output: 4
  Input:  digitCountFixed(999)
  Output: 3
  Input:  digitCountFixed(1)
  Output: 1
  ```

- **Explanation:** `1000` has four digits. The logarithm of 1000 base 10 is exactly 3 in mathematics, but a computer stores `Math.log(1000)` and `Math.log(10)` as rounded decimals, and dividing them lands just below 3.
- **Hints:**
  - **Hint 1:** Counting is exact, while dividing two rounded decimals is not.
  - **Hint 2:** Every number has at least one digit. Remove the last digit repeatedly, and count what is left.
  - **Hint 3:** `digits = 1`, `remaining = Math.floor(n / 10)`. While `remaining > 0`: add 1 to `digits` and divide `remaining` by 10, rounding down. Return `digits`.
- **Starter code:**

  ```js
  function digitCountFixed(n) {
    // TODO: replace this buggy line with an exact loop that divides by 10
    return Math.floor(Math.log(n) / Math.log(10)) + 1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Odd Rows Make a Square

- **Difficulty:** Beginner
- **Concepts:** dependent bound, sum of odd numbers, closed form
- **Problem description:** In the loops below, row `i` has `2 * i + 1` passes, so the rows have 1, 3, 5, 7, ... passes. Write `countOddRowPasses(n)` that runs the loops and returns the total number of passes. Try `n = 1, 2, 3, 4` and compare the totals with `n * n`. A loop whose inner bound grows by 2 on every row looks different from a triangle, but the total has a very clean form.

  ```text
  for i from 0 to n - 1:
    for j from 0 to 2 * i:
      pass
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  countOddRowPasses(4)
  Output: 16
  Input:  countOddRowPasses(1)
  Output: 1
  Input:  countOddRowPasses(10)
  Output: 100
  ```

- **Explanation:** For `n = 4` the rows have 1, 3, 5 and 7 passes: `1 + 3 + 5 + 7 = 16 = 4 * 4`. The sum of the first `n` odd numbers is always `n * n`. The inner loop is inclusive (`j <= 2 * i`), so row 0 has one pass.
- **Hints:**
  - **Hint 1:** How many passes does row `i` have when `j` goes from 0 up to and including `2 * i`?
  - **Hint 2:** Add the first four rows and compare the total with 4 times 4.
  - **Hint 3:** Run the two loops with the inner condition `j <= 2 * i` and a counter in the inner body. Return the counter.
- **Starter code:**

  ```js
  function countOddRowPasses(n) {
    // TODO: count the passes of the loops in the description
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Two Ways to Stop

- **Difficulty:** Beginner
- **Concepts:** loop with two exit conditions, the earlier exit decides, passes
- **Problem description:** The loop below stops for whichever reason comes first: `i` has run past `n`, or the running `total` has reached `limit`. Write `countTwoExitPasses(n, limit)` that runs it with a counter and returns the number of passes. When `limit` is small the total decides, and when `limit` is huge the bound `n` decides. The cost is the **smaller** of the two, so the worst case is `n` passes.

  ```text
  total = 0
  i = 1
  while i <= n and total < limit:
    pass
    total = total + i
    i = i + 1
  ```

- **Input:** `n` and `limit` (whole numbers).
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 100000`, `0 <= limit <= 10000000000`.
- **Example:**

  ```text
  Input:  countTwoExitPasses(100, 10)
  Output: 4
  Input:  countTwoExitPasses(3, 100)
  Output: 3
  Input:  countTwoExitPasses(10, 0)
  Output: 0
  ```

- **Explanation:** For `(100, 10)` the totals after each pass are 1, 3, 6 and 10. After 4 passes `total < 10` is false, so the loop stops there although `n` allows 100. For `(3, 100)` the totals reach only 6, so the bound `i <= n` stops it after 3 passes. For `limit = 0` the second condition fails at once.
- **Hints:**
  - **Hint 1:** Which of the two conditions becomes false first for `(100, 10)`? And for `(3, 100)`?
  - **Hint 2:** Count the pass before the total changes.
  - **Hint 3:** `total = 0`, `i = 1`, `passes = 0`. While `i <= n` and `total < limit`: add 1 to `passes`, add `i` to `total`, add 1 to `i`. Return `passes`.
- **Starter code:**

  ```js
  function countTwoExitPasses(n, limit) {
    // TODO: run the loop with two exit conditions and count the passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: The Size Is the Gap

- **Difficulty:** Beginner
- **Concepts:** what `n` means, recursion on two parameters, calls and depth
- **Problem description:** A recursive function `walk(low, high)` calls itself with `low + 1` and the same `high` while `low < high`. It stops when `low` has caught up with `high` (or started above it). It takes two numbers, so "the input size" is not obvious: it is neither `low` nor `high`, but the **gap** between them. Write `measureRangeRecursion(low, high)` that runs `walk` with a tracker (copy `makeTracker`, `enter` and `leave` from section D of the lesson) and returns `{ calls, peakDepth }`.
- **Input:** `low` and `high` (whole numbers).
- **Output:** An object `{ calls, peakDepth }`.
- **Constraints:** `-1000 <= low, high <= 1000`. Use recursion.
- **Example:**

  ```text
  Input:  measureRangeRecursion(3, 7)
  Output: { calls: 5, peakDepth: 5 }
  Input:  measureRangeRecursion(5, 5)
  Output: { calls: 1, peakDepth: 1 }
  Input:  measureRangeRecursion(9, 2)
  Output: { calls: 1, peakDepth: 1 }
  ```

- **Explanation:** For `(3, 7)` the calls are for `low` = 3, 4, 5, 6 and 7: five calls, all waiting at the same time. The number of calls is the gap plus one, `high - low + 1`, whatever the individual values are. For `(1003, 1007)` the answer would be the same. When `low` starts above `high`, the very first call stops.
- **Hints:**
  - **Hint 1:** Which values of `low` make a call?
  - **Hint 2:** The recursive call changes only `low`. How many steps does it take to reach `high`?
  - **Hint 3:** `walk(low, high, tracker)`: `enter`. If `low < high`, call `walk(low + 1, high, tracker)`. `leave`. The public function makes the tracker, runs `walk` and packs `calls` and `peakDepth`.
- **Starter code:**

  ```js
  // Paste makeTracker, enter and leave from section D of the lesson above this line.
  function measureRangeRecursion(low, high) {
    // TODO: return { calls, peakDepth } for walk(low, high)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Any Base, Same Class

- **Difficulty:** Basic
- **Concepts:** multiplying loops, logarithm base, constant factors
- **Problem description:** A loop starts with `size = 1` and multiplies `size` by `factor` on every pass, while `size < n`. Write `countFactorPasses(n, factor)` that runs it and returns the number of passes. Then compare `factor = 2` with `factor = 10` for a large `n`: the counts differ by a constant factor, so the class is the same, `O(log n)`, whatever the base.
- **Input:** `n` (whole number) and `factor` (whole number of at least 2).
- **Output:** The number of passes.
- **Constraints:** `1 <= n <= 1000000000`, `2 <= factor <= 100`.
- **Example:**

  ```text
  Input:  countFactorPasses(10, 2)
  Output: 4
  Input:  countFactorPasses(10, 3)
  Output: 3
  Input:  countFactorPasses(1000, 10)
  Output: 3
  ```

- **Explanation:** With `factor = 3` the values of `size` that pass the test for `n = 10` are 1, 3 and 9: three passes (the next value, 27, is not below 10). With `factor = 10` and `n = 1000` they are 1, 10 and 100.
- **Hints:**
  - **Hint 1:** Write the values of `size` for `(10, 3)` by hand.
  - **Hint 2:** This is the doubling loop of Problem 11 with `2` replaced by `factor`.
  - **Hint 3:** `size = 1`, `passes = 0`. While `size < n`: multiply `size` by `factor` and add 1 to `passes`. Return `passes`.
- **Starter code:**

  ```js
  function countFactorPasses(n, factor) {
    // TODO: count the passes of the loop that multiplies size by factor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Skip Every Other Column

- **Difficulty:** Basic
- **Concepts:** nested loop, stepped inner loop, constant factor
- **Problem description:** A program visits an `n` by `n` grid, but its inner loop skips every other column: `for (let column = 0; column < n; column += 2)`. Write `countSkipColumnPasses(n)` that runs the two nested loops and returns the number of passes of the inner body. Then decide whether skipping columns changes the growth class.
- **Input:** `n`, a whole number.
- **Output:** The number of passes of the inner body.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  countSkipColumnPasses(4)
  Output: 8
  Input:  countSkipColumnPasses(5)
  Output: 15
  Input:  countSkipColumnPasses(0)
  Output: 0
  ```

- **Explanation:** For `n = 5` each row visits columns 0, 2 and 4: three passes. Five rows give `5 * 3 = 15`. The count is `n * ceil(n / 2)`, about `n^2 / 2`, which is still quadratic.
- **Hints:**
  - **Hint 1:** How many columns does one row visit when the step is 2?
  - **Hint 2:** The inner bound does not depend on the row, so the counts multiply.
  - **Hint 3:** Loop `row` from 0 to `n - 1`. Inside, loop `column` from 0 to `n - 1` in steps of 2, adding 1 to a counter. Return the counter.
- **Starter code:**

  ```js
  function countSkipColumnPasses(n) {
    // TODO: count the inner passes when the inner loop steps by 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Halving Inside Linear

- **Difficulty:** Basic
- **Concepts:** inner count independent of the outer variable, `n log n`
- **Problem description:** A function loops `i` from 0 to `n - 1`. In every pass it runs the halving loop of Problem 11 on the same `n` (`size = n`, then `size = Math.floor(size / 2)` while `size > 1`). Write `countHalvingInsideLinear(n)` that returns the total number of halving passes made. Notice that the inner count is the same on every outer pass, so the counts are multiplied.
- **Input:** `n`, a whole number.
- **Output:** The total number of inner passes.
- **Constraints:** `1 <= n <= 5000`.
- **Example:**

  ```text
  Input:  countHalvingInsideLinear(8)
  Output: 24
  Input:  countHalvingInsideLinear(10)
  Output: 30
  Input:  countHalvingInsideLinear(1)
  Output: 0
  ```

- **Explanation:** For `n = 8` the halving loop makes 3 passes (8, 4, 2 become 4, 2, 1). It runs once for each of the 8 values of `i`: `8 * 3 = 24`. This is `O(n log n)`.
- **Hints:**
  - **Hint 1:** Does the number of inner passes change from one value of `i` to the next?
  - **Hint 2:** The inner loop restarts from `n` on every outer pass, so a fresh `size` is needed each time.
  - **Hint 3:** Loop `i` from 0 to `n - 1`. Inside, set `size = n` and run the halving loop, adding 1 to a counter on every pass. Return the counter.
- **Starter code:**

  ```js
  function countHalvingInsideLinear(n) {
    // TODO: count all the halving passes made across the n outer passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Doubling Outer, Growing Inner

- **Difficulty:** Basic
- **Concepts:** dependent inner bound, geometric sum, why it is not `n log n`
- **Problem description:** The outer loop doubles `size` from 1 while `size < n`. The inner loop runs `k` from 0 to `size - 1`. Write `countGrowingInnerPasses(n)` that runs both loops and returns the number of inner passes. A tempting guess is "outer passes times inner passes, so `n log n`". Check that guess against your counts.
- **Input:** `n`, a whole number.
- **Output:** The number of inner passes.
- **Constraints:** `1 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  countGrowingInnerPasses(8)
  Output: 7
  Input:  countGrowingInnerPasses(9)
  Output: 15
  Input:  countGrowingInnerPasses(1)
  Output: 0
  ```

- **Explanation:** For `n = 8` the sizes are 1, 2 and 4, so the inner passes are `1 + 2 + 4 = 7`. For `n = 9` the sizes are 1, 2, 4 and 8, which add up to 15. The total is `2^k - 1` for the last power of two `2^k` reached, so it is less than `2n`: linear.
- **Hints:**
  - **Hint 1:** Write out the inner count for each outer pass.
  - **Hint 2:** The inner count changes with the outer variable, so you add the counts, not multiply.
  - **Hint 3:** `size = 1`. While `size < n`: run an inner loop of `size` passes adding 1 to the counter, then double `size`. Return the counter.
- **Starter code:**

  ```js
  function countGrowingInnerPasses(n) {
    // TODO: count the inner passes of the doubling loop with a growing inner loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Digits of Every Number

- **Difficulty:** Basic
- **Concepts:** loop calling a logarithmic loop, `n log n`, closed form for a range
- **Problem description:** A program writes out every number from 1 to `n`, and to find each number's digits it runs the digit loop of Problem 10 with base 10 (divide by 10 until nothing is left). Write `countDigitPassesInRange(n)` that returns the total number of digit-loop passes made for all the numbers from 1 to `n`. The outer loop has `n` passes and each inner loop has about `log10(n)` passes, so the total should be about `n * log10(n)`.
- **Input:** `n`, a whole number.
- **Output:** The total number of digit-loop passes.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  countDigitPassesInRange(9)
  Output: 9
  Input:  countDigitPassesInRange(99)
  Output: 189
  Input:  countDigitPassesInRange(100)
  Output: 192
  ```

- **Explanation:** The numbers 1 to 9 have one digit each: 9 passes. The numbers 10 to 99 have two digits each: 90 numbers and 180 passes, so `99` gives `9 + 180 = 189`. The number 100 adds 3 more passes: 192.
- **Hints:**
  - **Hint 1:** The cost of one number is its number of digits.
  - **Hint 2:** The inner loop is the digit loop of Problem 10 with base 10, started again for each number.
  - **Hint 3:** Loop `value` from 1 to `n`. Copy it into `remaining` and while `remaining > 0` divide by 10 (rounding down) and add 1 to a counter. Return the counter.
- **Starter code:**

  ```js
  function countDigitPassesInRange(n) {
    // TODO: count the digit-loop passes for every number from 1 to n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Calls in a Recursive Palindrome Check

- **Difficulty:** Basic
- **Concepts:** recursion with an early exit, counting calls, worst and best case
- **Problem description:** A recursive palindrome check compares the characters at `left` and `right`. If `left >= right` there is nothing left to compare, so the answer is `true`. If the two characters differ, the answer is `false` at once. Otherwise it calls itself with `left + 1` and `right - 1`. Write `countPalindromeCalls(text)` that runs this recursion on the whole text (`left = 0`, `right = text.length - 1`) and returns the number of calls made, counting every call, including the one that stops the recursion.
- **Input:** `text`, a string.
- **Output:** The number of calls.
- **Constraints:** `0 <= text.length <= 2000`. Use recursion.
- **Example:**

  ```text
  Input:  countPalindromeCalls('abcba')
  Output: 3
  Input:  countPalindromeCalls('abca')
  Output: 2
  Input:  countPalindromeCalls('xbca')
  Output: 1
  ```

- **Explanation:** For `'abcba'` the calls compare positions (0, 4), then (1, 3), then reach (2, 2), where `left >= right`: 3 calls. For `'abca'` the pair (0, 3) matches, then the pair (1, 2) (`b` and `c`) differs: 2 calls. For `'xbca'` the first pair already differs: 1 call.
- **Hints:**
  - **Hint 1:** Count a call as the first thing that happens in the function.
  - **Hint 2:** A shared `counter` object lets all the calls add to one number.
  - **Hint 3:** Write a helper that takes `left`, `right` and the counter. It counts itself first. It stops when the two pointers have met or crossed, or when the two characters differ. Otherwise it calls itself on the next pair, one step in from each end. The public function starts it at the two ends of the text.
- **Starter code:**

  ```js
  function countPalindromeCalls(text) {
    // TODO: run the recursive check and return the number of calls it made
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Three Calls on Halves

- **Difficulty:** Basic
- **Concepts:** `T(n) = 3T(n/2) + c`, leaves of a recursion tree, growth between linear and quadratic
- **Problem description:** A recursive function on a size that is a power of two makes no further calls when `size` is 1. Otherwise it makes **three** calls on `size / 2`. Write `measureThreeCallsOnHalves(n)` that runs it with a tracker (copy `makeTracker`, `enter` and `leave` from section D of the lesson) and returns `{ calls, leaves, peakDepth }`: the total number of calls, the number of calls on size 1 (the leaves), and the deepest chain. With two calls on halves the leaves would number `n`. Find out what three calls do to them.
- **Input:** `n`, a power of two.
- **Output:** An object `{ calls, leaves, peakDepth }`.
- **Constraints:** `n` is one of 1, 2, 4, ..., 1024. Use recursion.
- **Example:**

  ```text
  Input:  measureThreeCallsOnHalves(1)
  Output: { calls: 1, leaves: 1, peakDepth: 1 }
  Input:  measureThreeCallsOnHalves(4)
  Output: { calls: 13, leaves: 9, peakDepth: 3 }
  Input:  measureThreeCallsOnHalves(8)
  Output: { calls: 40, leaves: 27, peakDepth: 4 }
  ```

- **Explanation:** For `n = 4` the first call (size 4) makes 3 calls of size 2, and each of those makes 3 calls of size 1: `1 + 3 + 9 = 13` calls, of which 9 are leaves. Each halving triples the number of boxes, so after `k` halvings there are `3^k` leaves. That is more than `n` and less than `n * n`.
- **Hints:**
  - **Hint 1:** Draw the tree for `n = 4`, level by level, and count the calls on each level.
  - **Hint 2:** Count a leaf when a call has `size === 1`. You can keep the leaf counter in the tracker object.
  - **Hint 3:** `three(size, tracker)`: `enter`. If `size === 1`, add 1 to `tracker.leaves`. Otherwise make three calls with `size / 2`. `leave`.
- **Starter code:**

  ```js
  // Paste makeTracker, enter and leave from section D of the lesson above this line.
  function measureThreeCallsOnHalves(n) {
    // TODO: return { calls, leaves, peakDepth } using a recursive helper and a tracker
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Same Calls, Different Work

- **Difficulty:** Basic
- **Concepts:** work inside each call, `T(n) = T(n-1) + c` versus `T(n-1) + n`
- **Problem description:** Two recursions have the same shape: each call on `n` makes one call on `n - 1`, and the call for `n = 0` stops. In the **cheap** recursion every call with `n > 0` does 1 pass of work before it recurses. In the **costly** recursion every call with `n > 0` runs a loop of `n` passes before it recurses. Write `compareWorkPerCall(n)` that runs both and returns `{ calls, cheapPasses, costlyPasses }`: the number of calls (the same for both) and the total passes of work for each.
- **Input:** `n`, a whole number.
- **Output:** An object with three numbers.
- **Constraints:** `0 <= n <= 1000`. Use recursion for both.
- **Example:**

  ```text
  Input:  compareWorkPerCall(4)
  Output: { calls: 5, cheapPasses: 4, costlyPasses: 10 }
  Input:  compareWorkPerCall(0)
  Output: { calls: 1, cheapPasses: 0, costlyPasses: 0 }
  Input:  compareWorkPerCall(100)
  Output: { calls: 101, cheapPasses: 100, costlyPasses: 5050 }
  ```

- **Explanation:** Both recursions make `n + 1` calls. The cheap one adds 1 pass per call, so `n` passes in total. The costly one adds `n, n - 1, ..., 1` passes, which sum to `n(n+1)/2`: for `n = 4` that is 10. The number of calls is not enough to describe the cost of a recursion.
- **Hints:**
  - **Hint 1:** Both recursions need the same base case, and both count their calls.
  - **Hint 2:** Use one counter object per recursion, with a field for calls and a field for passes.
  - **Hint 3:** In each function: add 1 to `calls`. If `n > 0`, do the work (1 pass, or a loop of `n` passes adding to `passes`), then call the function on `n - 1`.
- **Starter code:**

  ```js
  function compareWorkPerCall(n) {
    // TODO: return { calls, cheapPasses, costlyPasses }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Exponential With a Loop

- **Difficulty:** Basic
- **Concepts:** `T(n) = 2T(n-1) + n`, loop inside a branching recursion, closed form
- **Problem description:** The function `branchy(n)` counts as one call. If `n` is 0 it stops. Otherwise it runs a loop of `n` passes and then calls `branchy(n - 1)` **twice**. Write `countExponentialLoopWork(n)` that runs it with a counter and returns `{ calls, passes }`: the number of calls and the total number of loop passes. Compare the two numbers: a loop inside every call looks expensive, but in a tree that doubles at every level, it is the doubling that decides the class.
- **Input:** `n`, a whole number.
- **Output:** An object `{ calls, passes }`.
- **Constraints:** `0 <= n <= 18`. Use recursion.
- **Example:**

  ```text
  Input:  countExponentialLoopWork(3)
  Output: { calls: 15, passes: 11 }
  Input:  countExponentialLoopWork(1)
  Output: { calls: 3, passes: 1 }
  Input:  countExponentialLoopWork(0)
  Output: { calls: 1, passes: 0 }
  ```

- **Explanation:** For `n = 2`: the first call makes 2 passes and two calls on 1. Each of those makes 1 pass and two calls on 0. That is `1 + 2 + 4 = 7` calls and `2 + 1 + 1 = 4` passes. The passes follow `P(n) = 2P(n - 1) + n`, and the calls follow `C(n) = 2C(n - 1) + 1`.
- **Hints:**
  - **Hint 1:** How many calls are made on each level of the tree for `n = 2`? How many passes does each call on that level make?
  - **Hint 2:** The loop is inside the branch for `n > 0`, so the base-case calls make no passes.
  - **Hint 3:** The function counts itself first and stops when `n` is 0. Otherwise a loop of `n` passes adds to the pass counter, and then the function calls itself twice with `n - 1`.
- **Starter code:**

  ```js
  function countExponentialLoopWork(n) {
    // TODO: return { calls, passes } for the branching recursion with a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Three-Way Recursion Calls

- **Difficulty:** Basic
- **Concepts:** three recursive calls, growth of the tree, peak depth
- **Problem description:** The tribonacci numbers are defined by `trib(0) = 0`, `trib(1) = 0`, `trib(2) = 1`, and, for `n >= 3`, `trib(n) = trib(n - 1) + trib(n - 2) + trib(n - 3)`. A direct recursive function makes three recursive calls. Write `measureTribonacci(n)` that computes `trib(n)` this way and returns `{ value, calls, peakDepth }`. Compare the calls with the numbers in the lesson for naive Fibonacci (two calls): one more call per step makes the tree grow faster.
- **Input:** `n`, a whole number.
- **Output:** An object `{ value, calls, peakDepth }`.
- **Constraints:** `0 <= n <= 22`. Use recursion.
- **Example:**

  ```text
  Input:  measureTribonacci(5)
  Output: { value: 4, calls: 13, peakDepth: 4 }
  Input:  measureTribonacci(2)
  Output: { value: 1, calls: 1, peakDepth: 1 }
  Input:  measureTribonacci(10)
  Output: { value: 81, calls: 289, peakDepth: 9 }
  ```

- **Explanation:** `trib(5)` calls `trib(4)`, `trib(3)` and `trib(2)`. Counting every call in the whole tree gives 13. The deepest chain is 5, 4, 3, 2, which is 4 frames. Calls grow by a factor of about 1.84 per step, faster than the 1.6 of Fibonacci, but the peak depth still only grows by 1 per step.
- **Hints:**
  - **Hint 1:** Which values of `n` are answered without further calls?
  - **Hint 2:** The number of calls `C(n)` follows its own recurrence: one for the call itself plus the calls of its three children.
  - **Hint 3:** `trib(n, tracker)`: `enter`. If `n === 2`, the value is 1. If `n >= 3`, the value is the sum of the three recursive calls. Otherwise it is 0. `leave`. Return the value.
- **Starter code:**

  ```js
  // Paste makeTracker, enter and leave from section D of the lesson above this line.
  function measureTribonacci(n) {
    // TODO: return { value, calls, peakDepth } using a recursive helper and a tracker
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Harmonic Loop

- **Difficulty:** Intermediate
- **Concepts:** inner step that grows with the outer variable, harmonic sum, `n log n`
- **Problem description:** In the loops below, the inner loop visits every `i`-th number from `i` up to `n` (`j = i, 2i, 3i, ...`). Write `countHarmonicPasses(n)` that runs the loops and returns the number of inner passes. Compare it with `n * n / 2`: the inner loop gets shorter and shorter as `i` grows, so the total is much smaller than a quadratic loop. Sieve-style algorithms have this shape.

  ```text
  for i from 1 to n:
    for j = i; j <= n; j += i:
      pass
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of inner passes.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  countHarmonicPasses(10)
  Output: 27
  Input:  countHarmonicPasses(1)
  Output: 1
  Input:  countHarmonicPasses(100)
  Output: 482
  ```

- **Explanation:** For `n = 10` the row for `i = 1` has 10 passes, `i = 2` has 5 (2, 4, 6, 8, 10), `i = 3` has 3, `i = 4` and `i = 5` have 2 each, and `i = 6` to `10` have 1 each: `10 + 5 + 3 + 2 + 2 + 5 = 27`. For `n = 100` the plain triangle would make 5000 passes, but this loop makes 482.
- **Hints:**
  - **Hint 1:** How many multiples of `i` are there up to `n`?
  - **Hint 2:** That number is `floor(n / i)`, so the total is `n/1 + n/2 + n/3 + ...`, each term rounded down.
  - **Hint 3:** Run the two loops exactly as written, with a counter in the inner body, and return the counter. Compare it with `n * Math.log(n)` for a large `n`.
- **Starter code:**

  ```js
  function countHarmonicPasses(n) {
    // TODO: count the inner passes of the two loops in the description
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Nested but Linear

- **Difficulty:** Intermediate
- **Concepts:** nested syntax with shared index, total inner moves, `O(n)`
- **Problem description:** The function below groups a string into **runs** of equal letters, so `'aaabcc'` has the runs `aaa`, `b` and `cc`. It has a `while` loop inside a `while` loop, which looks quadratic. Write `countRunScanPasses(text)` that runs it and returns `{ runs, innerPasses }`: the number of runs found, and the number of passes of the inner loop. Check how `innerPasses` compares with `text.length`.

  ```text
  i = 0
  while i < text.length:
    j = i
    while j < text.length and text[j] === text[i]:
      j = j + 1                 (this is one inner pass)
    runs = runs + 1
    i = j
  ```

- **Input:** `text`, a string.
- **Output:** An object `{ runs, innerPasses }`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  countRunScanPasses('aaabccdd')
  Output: { runs: 4, innerPasses: 8 }
  Input:  countRunScanPasses('abc')
  Output: { runs: 3, innerPasses: 3 }
  Input:  countRunScanPasses('')
  Output: { runs: 0, innerPasses: 0 }
  ```

- **Explanation:** For `'aaabccdd'` the inner loop walks `aaa` (3 passes), `b` (1), `cc` (2) and `dd` (2). The outer loop makes one pass per run. Every inner pass moves `j` forward, and `i` jumps to where `j` stopped, so `j` never goes back: `innerPasses` is exactly the length of the text.
- **Hints:**
  - **Hint 1:** How many times can `j` move forward in total, over the whole function?
  - **Hint 2:** After the inner loop, where does `i` start next? Does the scan ever start over?
  - **Hint 3:** Follow the pseudocode in the description. Add 1 to `innerPasses` inside the inner loop and 1 to `runs` after it.
- **Starter code:**

  ```js
  function countRunScanPasses(text) {
    // TODO: run the scan and return { runs, innerPasses }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Square Inner Bound

- **Difficulty:** Intermediate
- **Concepts:** dependent bound `i * i`, sum of squares, cubic growth
- **Problem description:** In the loops below, the inner bound is the **square** of the outer variable, so row `i` has `i * i` passes. The starter code provides `countSquareBoundPasses(n)`, which counts the passes by running the loops. Write `squareBoundPassesFormula(n)` that returns the same number with arithmetic only. A triangle with bound `i` gives about `n^2 / 2` passes. What does bound `i * i` give?

  ```text
  for i from 0 to n - 1:
    for j from 0 to i * i - 1:
      pass
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of passes.
- **Constraints:** `0 <= n <= 1000`. Do not use a loop in `squareBoundPassesFormula`.
- **Example:**

  ```text
  Input:  squareBoundPassesFormula(4)
  Output: 14
  Input:  squareBoundPassesFormula(10)
  Output: 285
  Input:  squareBoundPassesFormula(0)
  Output: 0
  ```

- **Explanation:** For `n = 4` the rows have `0, 1, 4, 9` passes, which add up to 14. For `n = 10` the squares 0 to 81 add up to 285. The leading term is `n^3 / 3`: doubling `n` multiplies the passes by about 8.
- **Hints:**
  - **Hint 1:** Write the row lengths for `n = 5` and add them.
  - **Hint 2:** The sum of the first `m` squares, `1 + 4 + ... + m * m`, is `m * (m + 1) * (2 * m + 1) / 6`.
  - **Hint 3:** The rows are the squares of `0` to `n - 1`, so use `m = n - 1`. Check your formula against `countSquareBoundPasses` for many `n`.
- **Starter code:**

  ```js
  // Provided: counts the passes by running the loops.
  function countSquareBoundPasses(n) {
    let passes = 0;
    for (let i = 0; i < n; i += 1) {
      for (let j = 0; j < i * i; j += 1) {
        passes += 1;
      }
    }
    return passes;
  }

  function squareBoundPassesFormula(n) {
    // TODO: return the same number with arithmetic only
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Lopsided Split Costs

- **Difficulty:** Intermediate
- **Concepts:** unbalanced recursion, `T(n) = T(n-1) + n`, stack depth, why the split matters
- **Problem description:** A divide-and-conquer function on `size` items does `size` units of its own work, and then splits the items into two parts and recurses on each. Here the split is as lopsided as it can be: one part has 1 item and the other has `size - 1`. A size of 1 does no work and makes no calls. Write `measureLopsidedSplit(n)` that runs it with a tracker (copy `makeTracker`, `enter` and `leave` from section D of the lesson) and returns `{ passes, calls, peakDepth }`: the total units of work, the number of calls and the deepest chain. This is what happens when a sorting algorithm always picks the worst pivot. Compare with a balanced split (Problem 42).
- **Input:** `n`, a whole number of at least 1.
- **Output:** An object `{ passes, calls, peakDepth }`.
- **Constraints:** `1 <= n <= 2000`. Use recursion.
- **Example:**

  ```text
  Input:  measureLopsidedSplit(1)
  Output: { passes: 0, calls: 1, peakDepth: 1 }
  Input:  measureLopsidedSplit(4)
  Output: { passes: 9, calls: 7, peakDepth: 4 }
  Input:  measureLopsidedSplit(100)
  Output: { passes: 5049, calls: 199, peakDepth: 100 }
  ```

- **Explanation:** For `n = 4` the work is `4 + 3 + 2 = 9` (the chain of sizes 4, 3 and 2), the calls are 1 for each size on the chain plus 1 for each single-item part: 7. The chain 4, 3, 2, 1 is 4 frames deep. For `n = 100` the work is about `n^2 / 2` and the stack is `n` frames deep: a balanced split needs only about `log2(n)` frames and `n log n` work.
- **Hints:**
  - **Hint 1:** Draw the calls for `n = 4`. Each call on a size above 1 makes two calls, one of which is a leaf.
  - **Hint 2:** The work is `n + (n - 1) + ... + 2`. The calls grow by 2 for each size.
  - **Hint 3:** `split(size, tracker)`: `enter`. If `size > 1`: add `size` to `tracker.passes`, call `split(1, tracker)` and `split(size - 1, tracker)`. `leave`. Keep `passes` in the tracker object.
- **Starter code:**

  ```js
  // Paste makeTracker, enter and leave from section D of the lesson above this line.
  function measureLopsidedSplit(n) {
    // TODO: return { passes, calls, peakDepth } using a recursive helper and a tracker
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Odd Steps Cost Extra

- **Difficulty:** Intermediate
- **Concepts:** recursion that halves or subtracts, counting multiplications, `O(log n)`
- **Problem description:** This recursive power function is faster than multiplying `exponent` times. If `exponent` is 0 the answer is 1 (no multiplication). If `exponent` is even, it computes `half = power(base, exponent / 2)` and returns `half * half` (1 multiplication). If `exponent` is odd, it returns `base * power(base, exponent - 1)` (1 multiplication). Write `powerWithCount(base, exponent)` that runs it and returns `{ value, multiplications }`, counting every multiplication.
- **Input:** `base` (whole number) and `exponent` (whole number).
- **Output:** An object `{ value, multiplications }`.
- **Constraints:** `1 <= base <= 9`, `0 <= exponent <= 15`. Use recursion. Do not use `**` or `Math.pow` for the answer.
- **Example:**

  ```text
  Input:  powerWithCount(2, 10)
  Output: { value: 1024, multiplications: 5 }
  Input:  powerWithCount(3, 0)
  Output: { value: 1, multiplications: 0 }
  Input:  powerWithCount(5, 7)
  Output: { value: 78125, multiplications: 5 }
  ```

- **Explanation:** For exponent 10: 10 is even (halve to 5), 5 is odd (subtract to 4), 4 is even (2), 2 is even (1), 1 is odd (0): five multiplications. Every odd exponent makes the next one even, so at most two multiplications are needed for each halving.
- **Hints:**
  - **Hint 1:** Follow the exponent by hand for 10 and for 7. Write the operation used at each step.
  - **Hint 2:** The even case calls the function once and multiplies the result by itself. Do not call it twice.
  - **Hint 3:** The base case is exponent 0: the value is 1 and no multiplication is needed. For an even exponent, get the power for half the exponent, count one multiplication and square that answer. For an odd exponent, count one multiplication and multiply `base` by the power for the exponent minus 1.
- **Starter code:**

  ```js
  function powerWithCount(base, exponent) {
    // TODO: return { value, multiplications } using the halve-or-subtract recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Log Work Per Call

- **Difficulty:** Intermediate
- **Concepts:** `T(n) = T(n/2) + log n`, sum of a series of logarithms, `O(log^2 n)`
- **Problem description:** A recursive function on `n` returns at once if `n <= 1`. Otherwise it runs a **doubling loop** (`size = 1`, doubling while `size < n`, one pass each time) and then calls itself on `Math.floor(n / 2)`. Write `countLogWorkPerCall(n)` that runs it with a counter and returns the total number of doubling-loop passes over all the calls. Each call does a logarithmic amount of work and there are a logarithmic number of calls: guess the class before you run it.
- **Input:** `n`, a whole number of at least 1.
- **Output:** The total number of doubling-loop passes.
- **Constraints:** `1 <= n <= 1000000000`. Use recursion for the recursive call.
- **Example:**

  ```text
  Input:  countLogWorkPerCall(16)
  Output: 10
  Input:  countLogWorkPerCall(2)
  Output: 1
  Input:  countLogWorkPerCall(1)
  Output: 0
  ```

- **Explanation:** For `n = 16` the doubling loop makes 4 passes (sizes 1, 2, 4, 8). The call on 8 makes 3, the call on 4 makes 2, the call on 2 makes 1, and the call on 1 stops: `4 + 3 + 2 + 1 = 10`. For `n = 2^k` the total is `k + (k - 1) + ... + 1 = k(k + 1)/2`, so the class is `O(log^2 n)`.
- **Hints:**
  - **Hint 1:** How many passes does the doubling loop make for `n = 16`? For 8? For 4?
  - **Hint 2:** The sizes of the calls are 16, 8, 4, 2, 1. Add the passes of each.
  - **Hint 3:** `work(n, counter)`: if `n <= 1`, return. Run the doubling loop adding 1 to `counter.passes` per pass. Call `work(Math.floor(n / 2), counter)`.
- **Starter code:**

  ```js
  function countLogWorkPerCall(n) {
    // TODO: return the total doubling-loop passes over all the calls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Calls That Take Square Roots

- **Difficulty:** Intermediate
- **Concepts:** `T(n) = T(sqrt n) + c`, very slow growth, calls and depth
- **Problem description:** A recursive function counts as one call. If `n > 1`, it calls itself on `Math.floor(Math.sqrt(n))`, and otherwise it stops. Taking a square root shrinks a number much faster than halving it. Write `measureSquareRootCalls(n)` that runs it with a tracker (copy `makeTracker`, `enter` and `leave` from section D of the lesson) and returns `{ calls, peakDepth }`. Try `n = 65536` and `n = 1000000000`: how many calls does it take to reach 1?
- **Input:** `n`, a whole number of at least 1.
- **Output:** An object `{ calls, peakDepth }`.
- **Constraints:** `1 <= n <= 1000000000000`. Use recursion.
- **Example:**

  ```text
  Input:  measureSquareRootCalls(65536)
  Output: { calls: 6, peakDepth: 6 }
  Input:  measureSquareRootCalls(1)
  Output: { calls: 1, peakDepth: 1 }
  Input:  measureSquareRootCalls(1000000000)
  Output: { calls: 6, peakDepth: 6 }
  ```

- **Explanation:** `65536` becomes 256, then 16, 4, 2 and 1: six calls. A billion becomes 31622, 177, 13, 3 and 1: also six calls. Squaring `n` adds only one call, which is the signature of `T(n) = T(sqrt(n)) + c`: `O(log log n)`.
- **Hints:**
  - **Hint 1:** Follow `n = 65536` by hand: what is the square root of each value, rounded down?
  - **Hint 2:** The first call counts, and so does the call that has `n = 1`.
  - **Hint 3:** `reduce(n, tracker)`: `enter`. If `n > 1`, call `reduce(Math.floor(Math.sqrt(n)), tracker)`. `leave`. The public function makes the tracker and returns `calls` and `peakDepth`.
- **Starter code:**

  ```js
  // Paste makeTracker, enter and leave from section D of the lesson above this line.
  function measureSquareRootCalls(n) {
    // TODO: return { calls, peakDepth } using a recursive helper and a tracker
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Subarray Sums From Scratch

- **Difficulty:** Intermediate
- **Concepts:** three nested dependent loops, cubic growth, sum formula
- **Problem description:** To find the sum of every subarray (contiguous stretch) of an array of `length` numbers, a program picks a start `i`, an end `j >= i`, and adds the items from `i` to `j` with a third loop, starting from scratch every time. Write `countSubarrayAdditions(length)` that runs the three loops and returns the number of additions made (one for each item added). You do not need an actual array: count as if you were adding `items[k]`.

  ```text
  for i from 0 to length - 1:
    for j from i to length - 1:
      for k from i to j:
        add items[k]          (1 addition)
  ```

- **Input:** `length`, a whole number.
- **Output:** The number of additions.
- **Constraints:** `0 <= length <= 200`.
- **Example:**

  ```text
  Input:  countSubarrayAdditions(4)
  Output: 20
  Input:  countSubarrayAdditions(1)
  Output: 1
  Input:  countSubarrayAdditions(0)
  Output: 0
  ```

- **Explanation:** For `length = 3` the subarrays are three of length 1, two of length 2 and one of length 3, which cost `3 + 4 + 3 = 10` additions. For 4 items it is 20. The count is `length * (length + 1) * (length + 2) / 6`, which is `O(n^3)`.
- **Hints:**
  - **Hint 1:** How many additions does one subarray from `i` to `j` need?
  - **Hint 2:** Put the counter in the innermost loop.
  - **Hint 3:** Write the three loops exactly as in the description and add 1 to the counter in the body of the `k` loop. Return the counter.
- **Starter code:**

  ```js
  function countSubarrayAdditions(length) {
    // TODO: count the additions made by the three nested loops
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Growing Strides

- **Difficulty:** Intermediate
- **Concepts:** loop with a growing step, triangular numbers, `O(sqrt n)`
- **Problem description:** A hiker walks along a path of length `n`. The first stride is 1, the second is 2, the third is 3, and so on: every stride is one longer than the one before. The hiker stops when the position reaches or passes `n`. Write `countGrowingStrideSteps(n)` that runs this loop and returns the number of strides. Find a formula and say what class this loop belongs to.

  ```text
  position = 0, stride = 1
  while position < n:
    position = position + stride
    stride = stride + 1
  ```

- **Input:** `n`, a whole number.
- **Output:** The number of strides.
- **Constraints:** `0 <= n <= 10000000`.
- **Example:**

  ```text
  Input:  countGrowingStrideSteps(10)
  Output: 4
  Input:  countGrowingStrideSteps(11)
  Output: 5
  Input:  countGrowingStrideSteps(0)
  Output: 0
  ```

- **Explanation:** For `n = 10` the positions are 1, 3, 6 and 10: four strides. After `k` strides the position is `1 + 2 + ... + k = k(k+1)/2`, so the loop needs about `sqrt(2n)` strides: `O(sqrt(n))`. For `n = 11` the position 10 is not enough, so a fifth stride reaches 15.
- **Hints:**
  - **Hint 1:** Write the position after each stride for `n = 20`.
  - **Hint 2:** The positions are the triangular numbers `1, 3, 6, 10, 15, ...`.
  - **Hint 3:** Run the loop as described with a counter that grows by 1 on every pass, and return the counter.
- **Starter code:**

  ```js
  function countGrowingStrideSteps(n) {
    // TODO: count the strides until the position reaches n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Halving Work Adds Up to 2n

- **Difficulty:** Intermediate
- **Concepts:** `T(n) = T(n/2) + n`, geometric sum, work versus calls
- **Problem description:** A recursive function `work(n)` returns at once if `n === 0`. Otherwise it runs a loop of `n` passes, and then calls `work(Math.floor(n / 2))`. Write `countHalvingWork(n)` that runs it and returns `{ passes, calls }`: the total number of loop passes made by all the calls, and the number of calls. The number of calls is small, and the total work is the sum `n + n/2 + n/4 + ...`: decide what class it has.
- **Input:** `n`, a whole number.
- **Output:** An object `{ passes, calls }`.
- **Constraints:** `0 <= n <= 100000`. Use recursion.
- **Example:**

  ```text
  Input:  countHalvingWork(16)
  Output: { passes: 31, calls: 6 }
  Input:  countHalvingWork(5)
  Output: { passes: 8, calls: 4 }
  Input:  countHalvingWork(0)
  Output: { passes: 0, calls: 1 }
  ```

- **Explanation:** For `n = 16` the calls are for 16, 8, 4, 2, 1 and 0. The loops make `16 + 8 + 4 + 2 + 1 = 31` passes, which is less than `2 * 16`. The calls are only `floor(log2(n)) + 2`, but the first call alone does half of all the work.
- **Hints:**
  - **Hint 1:** How many passes does each call make? Write them for `n = 16`.
  - **Hint 2:** Each term is half of the term before it.
  - **Hint 3:** `work(n, counter)`: add 1 to `counter.calls`. If `n === 0`, return. Otherwise add `n` to `counter.passes` by running a loop of `n` passes, then call `work(Math.floor(n / 2), counter)`.
- **Starter code:**

  ```js
  function countHalvingWork(n) {
    // TODO: return { passes, calls } for the recursion that does a loop of n passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Stack Limit Planner

- **Difficulty:** Medium
- **Concepts:** peak depth, stack limits, why halving recursion never overflows
- **Problem description:** A program may only keep `limit` frames waiting at the same time. Write `largestInputWithinStack(shape, limit)` that returns the largest input `n` for which a recursion of the given `shape` never has more than `limit` frames alive at once. The four shapes are recursions from the lesson and the previous topic, with peak depths you can measure or derive: `'countdown'` (one call on `n - 1`, stopping at 0), `'halving'` (one call on `Math.floor(n / 2)`, stopping at 1), `'splitting'` (two calls on the two halves of `n` items, stopping at 1 item) and `'fibonacci'` (calls on `n - 1` and `n - 2`, stopping below 2). Throw a `RangeError` for any other shape. The real JavaScript limit is roughly ten thousand frames, which is why a countdown of 100,000 fails while a halving recursion can handle any input you can write down.
- **Input:** `shape` (one of the four strings) and `limit` (a whole number).
- **Output:** The largest `n`.
- **Constraints:** `1 <= limit <= 20`.
- **Example:**

  ```text
  Input:  largestInputWithinStack('countdown', 10)
  Output: 9
  Input:  largestInputWithinStack('halving', 10)
  Output: 1023
  Input:  largestInputWithinStack('splitting', 4)
  Output: 8
  Input:  largestInputWithinStack('fibonacci', 6)
  Output: 6
  ```

- **Explanation:** A countdown on `n` makes `n + 1` calls, all waiting at once, so `n + 1 <= 10` gives `n = 9`. The halving recursion needs `floor(log2(n)) + 1` frames, and 1023 needs 10 while 1024 needs 11.
- **Hints:**
  - **Hint 1:** Write the peak depth of each shape as a function of `n`. Example 3 and section C.10 of the lesson show how to measure it.
  - **Hint 2:** Solve "peak depth `<= limit`" for `n` in each case. For the halving and splitting shapes the answer is a power of two or one less.
  - **Hint 3:** After you have your four formulas, check each one by running the real recursion with a tracker for `n` and for `n + 1`: the first must fit, the second must not.
- **Starter code:**

  ```js
  function largestInputWithinStack(shape, limit) {
    // TODO: return the largest n whose peak depth fits within limit frames
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Merge-Shaped Work

- **Difficulty:** Medium
- **Concepts:** `T(n) = T(floor(n/2)) + T(ceil(n/2)) + n`, exact closed form, ceiling of a logarithm
- **Problem description:** A recursion splits `n` items into a half of `floor(n / 2)` and a half of `ceil(n / 2)`, does a loop of `n` passes (the merge step), and recurses on both halves. A single item (or none) does no work. For a power of two the total is `n * log2(n)`, but for other `n` the halves are uneven, and the exact count is different. The starter code provides `countMergeShapedWork(n)`, which counts the passes by running the recursion. Write `mergeShapedWorkFormula(n)` that returns the same number with arithmetic only, for every `n >= 1`.
- **Input:** `n`, a whole number of at least 1.
- **Output:** The total number of passes.
- **Constraints:** `1 <= n <= 1000000`. Do not use recursion in the formula.
- **Example:**

  ```text
  Input:  mergeShapedWorkFormula(8)
  Output: 24
  Input:  mergeShapedWorkFormula(5)
  Output: 12
  Input:  mergeShapedWorkFormula(1)
  Output: 0
  ```

- **Explanation:** For `n = 5` the first call does 5 passes and splits into 2 and 3. The 2 does 2 passes. The 3 does 3 and splits into 1 and 2, and that 2 does 2 more: `5 + 2 + 3 + 2 = 12`. For `n = 8`, three levels of 8 passes give 24.
- **Hints:**
  - **Hint 1:** Run `countMergeShapedWork` for `n` from 1 to 10 and compare each result with `n * c`, where `c` is the number of doublings that reach `n` (Problem 11).
  - **Hint 2:** The difference between `n * c` and the real count is always the gap between `n` and the next power of two, `2^c`.
  - **Hint 3:** Find `c` with a doubling loop (`size = 1`, double until `size >= n`). Then the answer is `n * c - (size - n)`. Check it against the counted version for many `n`.
- **Starter code:**

  ```js
  // Provided: counts the passes by running the recursion.
  function countMergeShapedWork(n) {
    let passes = 0;
    function work(size) {
      if (size <= 1) {
        return;
      }
      passes += size;
      work(Math.floor(size / 2));
      work(Math.ceil(size / 2));
    }
    work(n);
    return passes;
  }

  function mergeShapedWorkFormula(n) {
    // TODO: return the same number with arithmetic only
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Uneven Split Work

- **Difficulty:** Medium
- **Concepts:** unbalanced recursion tree, `n log n` with a larger constant, lopsided splits
- **Problem description:** A recursion on `n` items does a loop of `n` passes and then splits into two parts, but the split is uneven: the smaller part has `a = max(1, floor(n / 4))` items and the larger part has `n - a`. A size of 1 or less does no work and does not recurse. Write `countUnevenSplitWork(n)` that runs it and returns the total number of loop passes. Compare the result with `n * log2(n)`: an uneven split costs more than an even one, but how much more? Problem 34 studies the other extreme, a lopsided split into 1 and `n - 1`.
- **Input:** `n`, a whole number.
- **Output:** The total number of passes.
- **Constraints:** `1 <= n <= 5000`. Use recursion.
- **Example:**

  ```text
  Input:  countUnevenSplitWork(8)
  Output: 30
  Input:  countUnevenSplitWork(2)
  Output: 2
  Input:  countUnevenSplitWork(1)
  Output: 0
  ```

- **Explanation:** For `n = 8`, `a = 2` and the parts are 2 and 6. The 2 costs 2 passes and the 6 costs 20 (its own 6 plus the parts 1 and 5 below it), so the total is `8 + 2 + 20 = 30`. An even split of 8 would cost 24.
- **Hints:**
  - **Hint 1:** Write the work `W(n)` as a recurrence with two terms.
  - **Hint 2:** Each level of the tree still does at most `n` work. How many levels can there be when the larger part shrinks by a factor of 3/4?
  - **Hint 3:** `work(n, counter)`: if `n <= 1`, return. Add `n` to the passes. Let `a = max(1, floor(n / 4))`. Call `work(a)` and `work(n - a)`.
- **Starter code:**

  ```js
  function countUnevenSplitWork(n) {
    // TODO: return the total passes of the uneven-split recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Factorial Blow-Up Count

- **Difficulty:** Medium
- **Concepts:** a loop of calls inside each call, `O(n!)`, recursion tree with growing branching
- **Problem description:** A function `explore(remaining)` counts as one call, and then calls itself once for each of the `remaining` choices, each with `remaining - 1`. With `remaining = 0` it makes no further call. This is the shape of a recursion that tries every order of `n` items: first pick any of `n` items, then any of the `n - 1` left, and so on. Write `countArrangementCalls(n)` that runs `explore(n)` and returns the total number of calls. You will see the count grow far faster than `2^n`.
- **Input:** `n`, a whole number.
- **Output:** The number of calls.
- **Constraints:** `0 <= n <= 9`. Use recursion.
- **Example:**

  ```text
  Input:  countArrangementCalls(0)
  Output: 1
  Input:  countArrangementCalls(3)
  Output: 16
  Input:  countArrangementCalls(5)
  Output: 326
  ```

- **Explanation:** For `n = 3`: 1 root call, which makes 3 calls on 2; each makes 2 calls on 1; each of those makes 1 call on 0. That is `1 + 3 + 6 + 6 = 16` calls. The number of calls on the last level is `3 * 2 * 1 = 6 = 3!`, so the total grows like `n!`.
- **Hints:**
  - **Hint 1:** How many calls does `explore(0)` make in total? And `explore(1)`?
  - **Hint 2:** `explore(n)` is one call, plus `n` times the whole tree of `explore(n - 1)`.
  - **Hint 3:** The function counts itself first. Then a loop that runs `remaining` times calls the function with `remaining - 1` once on every pass.
- **Starter code:**

  ```js
  function countArrangementCalls(n) {
    // TODO: return the number of calls made by explore(n)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Pruned Subset Calls

- **Difficulty:** Medium
- **Concepts:** pruning, `T(n) = 2T(n-1)`, best and worst case of a recursion tree
- **Problem description:** A recursion decides, for each item in turn, whether to **skip** it or **take** it, and it only takes an item if the running total stays at most `limit`. Write `countPrunedSubsetCalls(items, limit)` that runs the recursion and returns the number of calls. The recursion is `decide(index, sum)`: it counts as one call; if `index` equals the number of items it stops; otherwise it calls `decide(index + 1, sum)` (skip) and, only when `sum + items[index] <= limit`, also calls `decide(index + 1, sum + items[index])` (take). Check how the count changes with `limit`, and find the worst case.
- **Input:** `items` (an array of positive whole numbers) and `limit` (a whole number).
- **Output:** The number of calls.
- **Constraints:** `0 <= items.length <= 16`, `0 <= limit <= 1000`. Use recursion.
- **Example:**

  ```text
  Input:  countPrunedSubsetCalls([3, 5, 7], 10)
  Output: 13
  Input:  countPrunedSubsetCalls([3, 5, 7], 0)
  Output: 4
  Input:  countPrunedSubsetCalls([3, 5, 7], 100)
  Output: 15
  ```

- **Explanation:** With `limit = 100` nothing is pruned, so every item has two branches: `1 + 2 + 4 + 8 = 15` calls, which is `2^(n + 1) - 1`. With `limit = 0` the take branch is never allowed, so the tree is a single chain of `n + 1 = 4` calls. With `limit = 10` the branches that would pass 10 are cut: 13 calls.
- **Hints:**
  - **Hint 1:** Draw the tree for `[3, 5, 7]` and limit 10. Which branches are cut?
  - **Hint 2:** The skip branch always exists. The take branch exists only when the new sum still fits.
  - **Hint 3:** The function counts itself first and stops when it has gone past the last item. It always makes the skip call. It makes the take call only when adding the item keeps the sum within the limit.
- **Starter code:**

  ```js
  function countPrunedSubsetCalls(items, limit) {
    // TODO: return the number of calls made by the skip-or-take recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Pascal Recursion Calls

- **Difficulty:** Medium
- **Concepts:** two calls with a shrinking pair of arguments, leaves equal the answer, exponential growth
- **Problem description:** The number of ways to choose `k` items from `n` can be computed by recursion on Pascal's rule: `choose(n, k)` is 1 when `k === 0` or `k === n`, and otherwise `choose(n - 1, k - 1) + choose(n - 1, k)`. Write `countPascalCalls(n, k)` that runs this recursion and returns `{ value, calls }`: the value of `choose(n, k)` and the total number of calls made, counting every call. Compare `calls` with `value`: the recursion reaches its answer by adding up a lot of 1s.
- **Input:** `n` and `k` (whole numbers with `0 <= k <= n`).
- **Output:** An object `{ value, calls }`.
- **Constraints:** `0 <= k <= n <= 22`. Use recursion.
- **Example:**

  ```text
  Input:  countPascalCalls(4, 2)
  Output: { value: 6, calls: 11 }
  Input:  countPascalCalls(5, 0)
  Output: { value: 1, calls: 1 }
  Input:  countPascalCalls(10, 5)
  Output: { value: 252, calls: 503 }
  ```

- **Explanation:** For `(4, 2)` the answer 6 is the sum of six leaves, each returning 1. Every call that is not a leaf has exactly two children, so there are 5 such calls and `6 + 5 = 11` calls in all. In general the calls are `2 * value - 1`.
- **Hints:**
  - **Hint 1:** Draw the tree for `(4, 2)`. Which calls return 1 directly?
  - **Hint 2:** The value is the sum of the leaves, and each leaf contributes 1. In a tree where every internal call has two children, how do leaves and internal calls compare?
  - **Hint 3:** The function counts itself first. If `k` is 0 or equals `n`, it returns 1. Otherwise it returns the sum of the answers for the two smaller pairs given by Pascal's rule.
- **Starter code:**

  ```js
  function countPascalCalls(n, k) {
    // TODO: return { value, calls } for the recursion on Pascal's rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Work Grows With Depth

- **Difficulty:** Medium
- **Concepts:** work per call that depends on depth, sum over levels, `O(N log N)` in the number of calls
- **Problem description:** A recursion starts at `depth = 0` and stops at `depth === levels`. A call at `depth` below `levels` runs a loop of `depth` passes (deeper calls do more work) and then makes **two** calls at `depth + 1`. Write `countDepthWeightedWork(levels)` that runs it and returns `{ calls, passes }`. At depth `d` there are `2^d` calls, each making `d` passes, so the passes are a sum over the levels. Find its closed form, and then express the cost in terms of the number of calls `N`.
- **Input:** `levels`, a whole number.
- **Output:** An object `{ calls, passes }`.
- **Constraints:** `0 <= levels <= 18`. Use recursion.
- **Example:**

  ```text
  Input:  countDepthWeightedWork(3)
  Output: { calls: 15, passes: 10 }
  Input:  countDepthWeightedWork(0)
  Output: { calls: 1, passes: 0 }
  Input:  countDepthWeightedWork(10)
  Output: { calls: 2047, passes: 8194 }
  ```

- **Explanation:** For `levels = 3`: depth 0 has 1 call with 0 passes; depth 1 has 2 calls with 1 pass each (2); depth 2 has 4 calls with 2 passes each (8); depth 3 has 8 base-case calls with no passes. The total is `0 + 2 + 8 = 10`. The sum `1 * 2 + 2 * 4 + ...` is `(levels - 2) * 2^levels + 2`.
- **Hints:**
  - **Hint 1:** How many calls are there at each depth, and how many passes does each make?
  - **Hint 2:** The deepest levels hold most of the calls, and also make the most passes each.
  - **Hint 3:** Count the call first and stop when `depth` equals `levels`. Otherwise run a loop of `depth` passes, adding to the pass counter, and then make two calls with `depth + 1`.
- **Starter code:**

  ```js
  function countDepthWeightedWork(levels) {
    // TODO: return { calls, passes } for the recursion in the description
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Sieve Against Trial Division

- **Difficulty:** Medium
- **Concepts:** comparing two algorithms by operation counts, `O(n log log n)` against `O(n sqrt(n))`
- **Problem description:** Two ways to find every prime up to `limit`. **Trial division** tests each `k` from 2 to `limit` by trying `d = 2, 3, ...` while `d * d <= k`, stopping at the first divisor, and counts every `d` tried. The **Sieve of Eratosthenes** keeps a list of flags, and for each `p` from 2 while `p * p <= limit`, if `p` is still marked prime, it marks `p * p, p * p + p, ...` up to `limit` as not prime, counting every mark it writes. Write `compareSieveAndTrial(limit)` that runs both and returns `{ primes, sieveMarks, trialPasses }`: how many primes were found (both methods must agree), the number of marks written by the sieve, and the total passes of trial division.
- **Input:** `limit`, a whole number.
- **Output:** An object with three numbers.
- **Constraints:** `0 <= limit <= 20000`.
- **Example:**

  ```text
  Input:  compareSieveAndTrial(30)
  Output: { primes: 10, sieveMarks: 24, trialPasses: 45 }
  Input:  compareSieveAndTrial(100)
  Output: { primes: 25, sieveMarks: 104, trialPasses: 236 }
  Input:  compareSieveAndTrial(1)
  Output: { primes: 0, sieveMarks: 0, trialPasses: 0 }
  ```

- **Explanation:** Up to 100 there are 25 primes. The sieve writes 104 marks in all, while trial division makes 236 passes. As `limit` grows the gap widens: for `limit = 10000` the counts are 16,981 and 117,527.
- **Hints:**
  - **Hint 1:** Do the two algorithms separately, each with its own counter.
  - **Hint 2:** Build the sieve's flag list with a loop that pushes `true` once for each number from 0 to `limit`.
  - **Hint 3:** Trial: for each `k >= 2`, run the trial loop, adding 1 per divisor tried, and count `k` as prime if no divisor was found. Sieve: for `p` while `p * p <= limit`, if `isPrime[p]` then loop `multiple` from `p * p` in steps of `p` marking `false` and adding 1 to `sieveMarks`.
- **Starter code:**

  ```js
  function compareSieveAndTrial(limit) {
    // TODO: return { primes, sieveMarks, trialPasses }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Loops Inside Recursion

- **Difficulty:** Medium
- **Concepts:** loops plus recursion, `T(n) = T(n/2) + n log n`, bounding a count
- **Problem description:** Analyze the function below, which has two nested loops in every call and then recurses on half the size. Write `countLoopsInsideRecursion(n)` that runs it with a counter and returns the total number of passes of the inner body (the line `pass`) over all the calls. Then decide its growth class and check your claim against the numbers.

  ```text
  mystery(n):
    if n <= 1: return
    for i from 1 to n:
      for j = 1; j < i; j = j * 2:
        pass
    mystery(Math.floor(n / 2))
  ```

- **Input:** `n`, a whole number.
- **Output:** The total number of inner passes.
- **Constraints:** `1 <= n <= 5000`. Use recursion for the recursive call.
- **Example:**

  ```text
  Input:  countLoopsInsideRecursion(8)
  Output: 23
  Input:  countLoopsInsideRecursion(2)
  Output: 1
  Input:  countLoopsInsideRecursion(1)
  Output: 0
  ```

- **Explanation:** For `n = 8` the first call's inner loop makes `ceil(log2(i))` passes for each `i`: `0 + 1 + 2 + 2 + 3 + 3 + 3 + 3 = 17`. The call on 4 adds 5, the call on 2 adds 1, and the call on 1 stops: `17 + 5 + 1 = 23`. One call costs about `n log n`, and the sizes halve, so the total is about `2 n log n`.
- **Hints:**
  - **Hint 1:** Find the cost of one call first, ignoring the recursion.
  - **Hint 2:** The inner loop doubles `j`, so for each `i` it makes about `log2(i)` passes.
  - **Hint 3:** `mystery(n, counter)`: if `n <= 1`, return. Run the two loops adding 1 to `counter.passes` in the inner body. Then call `mystery(Math.floor(n / 2), counter)`. Return `counter.passes`.
- **Starter code:**

  ```js
  function countLoopsInsideRecursion(n) {
    // TODO: return the total inner passes of mystery(n)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Counting Up in Binary

- **Difficulty:** Medium
- **Concepts:** nested loop with a small total, amortized cost, `O(n)` for `n` increments
- **Problem description:** A binary counter is stored as an array of bits, least significant bit first, and starts empty (value 0). To add 1, the program goes from bit 0 upward: while the bit is 1 it sets it to 0 (a **flip**) and moves to the next bit. Then it sets the first 0 bit to 1 (one more flip), or adds a new bit 1 at the end if it ran off the array. A single increment can flip many bits: going from 7 to 8 flips four. Write `countBinaryCounterFlips(increments)` that performs that many increments and returns `{ totalFlips, mostExpensive }`: the total number of flips and the largest number of flips made by one increment. Then compare `totalFlips` with `increments`.
- **Input:** `increments`, a whole number.
- **Output:** An object `{ totalFlips, mostExpensive }`.
- **Constraints:** `0 <= increments <= 100000`.
- **Example:**

  ```text
  Input:  countBinaryCounterFlips(8)
  Output: { totalFlips: 15, mostExpensive: 4 }
  Input:  countBinaryCounterFlips(1)
  Output: { totalFlips: 1, mostExpensive: 1 }
  Input:  countBinaryCounterFlips(0)
  Output: { totalFlips: 0, mostExpensive: 0 }
  ```

- **Explanation:** The eight increments flip 1, 2, 1, 3, 1, 2, 1 and 4 bits: 15 in total, and the last one is the most expensive. A single increment can cost about `log2(n)` flips, but most are cheap, and the total stays below `2 * increments`: the average cost per increment is constant.
- **Hints:**
  - **Hint 1:** Do the increments by hand for 1 to 8 and write the flips of each.
  - **Hint 2:** Each increment's cost is the number of trailing 1 bits plus one.
  - **Hint 3:** Keep `bits = []`. For each increment: `position = 0`, `cost = 0`. While `position < bits.length` and `bits[position] === 1`: set it to 0, add 1 to `cost`, move on. Then set `bits[position] = 1` (adding at the end if needed) and add 1 to `cost`. Update `totalFlips` and `mostExpensive`.
- **Starter code:**

  ```js
  function countBinaryCounterFlips(increments) {
    // TODO: simulate the counter and return { totalFlips, mostExpensive }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can count the passes of a loop with a counter and with a formula.
- [ ] I can say whether two loops should be added, multiplied or summed.
- [ ] I can derive and use `n(n+1)/2` and `2^k - 1`.
- [ ] I can explain why a halving or doubling loop makes about `log2(n)` passes, and why a doubling loop with a growing inner loop is linear.
- [ ] I can explain why nested loops that share an index can be linear, and why a step that grows with `n` changes the count.
- [ ] I can count the calls and the peak depth of a recursive function with a tracker.
- [ ] I can write a recurrence for a function, unroll it, and fill a tree table.
- [ ] I can explain why time and stack space differ for naive Fibonacci.
- [ ] I can classify a counting function by comparing `count(2n)` with `count(n)`.
- [ ] I can check any formula against a counter before I trust it.

## Solutions and Explanations

### Solution 01: Step That Scales

```js
const assert = require('node:assert/strict');

function countScaledStepPasses(n) {
  const step = Math.floor(n / 10) + 1;
  let passes = 0;
  for (let i = 0; i < n; i += step) {
    passes += 1;
  }
  return passes;
}

assert.equal(countScaledStepPasses(10), 5);
assert.equal(countScaledStepPasses(100), 10);
assert.equal(countScaledStepPasses(0), 0);
assert.equal(countScaledStepPasses(5), 5);
assert.equal(countScaledStepPasses(1000000), 10); // additional test
for (let n = 0; n <= 3000; n += 1) {
  assert.equal(countScaledStepPasses(n) <= 10, true); // never more than ten passes
}
console.log('Solution 01: all tests passed');
```

**Approach:** The step is always more than `n / 10`, so ten steps already carry `i` past `n`: the loop makes at most 10 passes, however large `n` is. The loop header says "up to `n`", but its cost does not grow with `n`: it is **constant**, `O(1)`. For `n` below 10 the step is 1 and the loop visits every number, which is still at most 9 passes. To analyze a loop, read all three parts of its header: start, stop **and** step.

**Dry run (call `countScaledStepPasses(19)`):**

| Step | Value |
|---|---|
| `step` | `Math.floor(19 / 10) + 1 = 2` |
| values of `i` that pass `i < 19` | 0, 2, 4, 6, 8, 10, 12, 14, 16, 18 |
| `passes` | 10 |
| next `i` | 20, not below 19, so the loop ends |

**Time complexity:** O(1): at most 10 passes, where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` makes no pass. `n` below 10 uses a step of 1 and makes `n` passes. The maximum, 10, is reached for example at `n = 19` and `n = 100`.

**Additional test:** `countScaledStepPasses(1000000)` is `10` (asserted above), and no `n` from 0 to 3000 needs more than 10 passes.

### Solution 02: Passes Without Running

```js
const assert = require('node:assert/strict');

function passesByFormula(start, stop, step) {
  if (stop <= start) {
    return 0;
  }
  return Math.ceil((stop - start) / step);
}

// The counted version, used only to check the formula.
function countLoopPasses(start, stop, step) {
  let passes = 0;
  for (let i = start; i < stop; i += step) {
    passes += 1;
  }
  return passes;
}

assert.equal(passesByFormula(2, 10, 3), 3);
assert.equal(passesByFormula(0, 9, 3), 3);
assert.equal(passesByFormula(5, 5, 1), 0);
assert.equal(passesByFormula(0, 7, 7), 1); // additional test: the step is as long as the distance
for (let start = -5; start <= 5; start += 1) {
  for (let stop = -5; stop <= 12; stop += 1) {
    for (let step = 1; step <= 5; step += 1) {
      assert.equal(passesByFormula(start, stop, step), countLoopPasses(start, stop, step));
    }
  }
}
console.log('Solution 02: all tests passed');
```

**Approach:** The loop moves from `start` toward `stop` in jumps of `step`. The distance is `stop - start`, and the number of jumps needed to reach or pass it is the distance divided by `step`, rounded **up**, because a partly used last step still makes one more pass. When `stop <= start` there is no distance to cover. The last block of the program checks the formula against the counted loop for 1,000+ combinations, which is how you trust a formula.

**Dry run (call `passesByFormula(2, 10, 3)`):**

| Step | Value |
|---|---|
| `stop <= start`? | `10 <= 2` is false |
| distance `stop - start` | 8 |
| `8 / 3` | 2.666... |
| `Math.ceil(2.666...)` | 3 |

**Time complexity:** O(1). One subtraction, one division and one rounding, whatever the sizes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `stop <= start` returns 0. An exactly divisible distance, such as `(0, 9, 3)`, needs no rounding. A step bigger than the distance still gives 1 pass, because `i = start` passes the test.

**Additional test:** `passesByFormula(0, 7, 7)` is `1` (also asserted above): only `i = 0` runs.

### Solution 03: Count Every Step

```js
const assert = require('node:assert/strict');

function countStepsOfSumLoop(n) {
  let steps = 0;
  steps += 1; // let total = 0
  steps += 1; // the loop's starting assignment, let i = 1
  for (let i = 1; i <= n; i += 1) {
    steps += 1; // the test i <= n that let this pass start
    steps += 1; // total += i
    steps += 1; // the update i += 1
  }
  steps += 1; // the final test that fails
  steps += 1; // return total
  return steps;
}

assert.equal(countStepsOfSumLoop(0), 4);
assert.equal(countStepsOfSumLoop(5), 19);
assert.equal(countStepsOfSumLoop(10), 34);
for (let n = 0; n <= 100; n += 1) {
  assert.equal(countStepsOfSumLoop(n), 3 * n + 4); // additional test: the formula holds
}
console.log('Solution 03: all tests passed');
```

**Approach:** Four steps happen once, whatever `n` is: the first assignment, the loop's start, the final failing test and the `return`. Every pass adds three steps: a test that succeeds, the body and the update. So the total is `3n + 4`. Big O drops the `3` (a constant factor) and the `4` (a smaller term), leaving `O(n)`. The exact count is still useful: it shows that the constants really are constants, because a bigger `n` only moves the `3n` part.

**Dry run (call `countStepsOfSumLoop(2)`):**

| Event | `steps` after |
|---|---|
| `let total = 0` | 1 |
| loop start `i = 1` | 2 |
| test `1 <= 2` passes, body, update | 5 |
| test `2 <= 2` passes, body, update | 8 |
| test `3 <= 2` fails | 9 |
| `return total` | 10 |

The total 10 equals `3 * 2 + 4`.

**Time complexity:** O(n), where `n` is the loop bound. The step count is `3n + 4`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` skips the body but still pays for the four fixed steps, so the answer is 4, not 0. Negative `n` behaves like 0.

**Additional test:** `countStepsOfSumLoop(n) === 3 * n + 4` for every `n` from 0 to 100 (asserted above).

### Solution 04: Bound That Moves

```js
const assert = require('node:assert/strict');

function countMovingBoundPasses(n) {
  let i = 0;
  let bound = n;
  let passes = 0;
  while (i < bound) {
    passes += 1;
    i += 1;
    bound -= 1;
  }
  return passes;
}

assert.equal(countMovingBoundPasses(10), 5);
assert.equal(countMovingBoundPasses(7), 4);
assert.equal(countMovingBoundPasses(0), 0);
assert.equal(countMovingBoundPasses(1), 1);
for (let n = 0; n <= 100; n += 1) {
  assert.equal(countMovingBoundPasses(n), Math.ceil(n / 2)); // additional test: the formula
}
console.log('Solution 04: all tests passed');
```

**Approach:** The gap `bound - i` starts at `n` and shrinks by 2 on every pass (one from each side). The loop continues while the gap is positive, so it makes `ceil(n / 2)` passes: a gap of 7 needs 4 passes to reach -1, and a gap of 10 needs 5 to reach 0. A loop that changes its own limit is analyzed by watching the **gap** between the variables, not by reading the original `n`. The count is half of `n`, so the loop is still `O(n)`: a constant factor does not change the class.

**Dry run (call `countMovingBoundPasses(7)`):**

| Check | `i` | `bound` | `i < bound`? | `passes` after |
|---|---|---|---|---|
| 1 | 0 | 7 | yes | 1 |
| 2 | 1 | 6 | yes | 2 |
| 3 | 2 | 5 | yes | 3 |
| 4 | 3 | 4 | yes | 4 |
| 5 | 4 | 3 | no, the loop ends | 4 |

**Time complexity:** O(n), where `n` is the argument: `ceil(n / 2)` passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` makes no pass. `n = 1` makes one pass (`0 < 1`). With an even `n` the variables meet exactly, and with an odd `n` they cross.

**Additional test:** For every `n` from 0 to 100 the passes equal `Math.ceil(n / 2)` (asserted above).

### Solution 05: Pointers Closing In

```js
const assert = require('node:assert/strict');

function countClosingInPasses(n, leftStep, rightStep) {
  let left = 0;
  let right = n - 1;
  let passes = 0;
  while (left < right) {
    passes += 1;
    left += leftStep;
    right -= rightStep;
  }
  return passes;
}

assert.equal(countClosingInPasses(10, 1, 1), 5);
assert.equal(countClosingInPasses(10, 1, 2), 3);
assert.equal(countClosingInPasses(1, 1, 1), 0);
assert.equal(countClosingInPasses(0, 1, 1), 0);
assert.equal(countClosingInPasses(100, 3, 5), 13); // additional test
// For n >= 2 the passes are ceil((n - 1) / (leftStep + rightStep)).
for (let n = 2; n <= 60; n += 1) {
  for (let a = 1; a <= 4; a += 1) {
    for (let b = 1; b <= 4; b += 1) {
      assert.equal(countClosingInPasses(n, a, b), Math.ceil((n - 1) / (a + b)));
    }
  }
}
console.log('Solution 05: all tests passed');
```

**Approach:** Look at the **gap** `right - left`. It starts at `n - 1` and shrinks by `leftStep + rightStep` on every pass. The loop continues while the gap is positive, so it makes `ceil((n - 1) / (leftStep + rightStep))` passes. With two steps of 1 that is about `n / 2` passes. Making the indexes move faster divides the passes by a constant, but the loop is still `O(n)`. This is the shape of the opposite-ends pointer loops that you will meet in later topics.

**Dry run (call `countClosingInPasses(10, 1, 2)`):**

| Check | `left` | `right` | `left < right`? | `passes` after | Then |
|---|---|---|---|---|---|
| 1 | 0 | 9 | yes | 1 | `left = 1`, `right = 7` |
| 2 | 1 | 7 | yes | 2 | `left = 2`, `right = 5` |
| 3 | 2 | 5 | yes | 3 | `left = 3`, `right = 3` |
| 4 | 3 | 3 | no, the loop ends | 3 | |

**Time complexity:** O(n), where `n` is the argument and the steps are constants.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` and `n = 1` make no pass (`right` is below or equal to `left` at once). The formula needs `n >= 2`. The indexes may cross instead of meeting, which also ends the loop.

**Additional test:** `countClosingInPasses(100, 3, 5)` is `13` (asserted above): `ceil(99 / 8) = 13`.

### Solution 06: Which Loop Goes Outside

```js
const assert = require('node:assert/strict');

function countNestedLoopSteps(outerSize, innerSize) {
  let steps = 0;
  for (let outer = 0; outer < outerSize; outer += 1) {
    steps += 1; // the outer test that let this pass start
    for (let inner = 0; inner < innerSize; inner += 1) {
      steps += 1; // the inner test that let this pass start
      steps += 1; // the body
    }
    steps += 1; // the inner test that failed and ended this run of the inner loop
  }
  steps += 1; // the outer test that failed
  return steps;
}

assert.equal(countNestedLoopSteps(3, 4), 31);
assert.equal(countNestedLoopSteps(4, 3), 33);
assert.equal(countNestedLoopSteps(0, 5), 1);
assert.equal(countNestedLoopSteps(5, 0), 11); // additional test: 6 outer tests + 5 failing inner tests
for (let outer = 0; outer <= 20; outer += 1) {
  for (let inner = 0; inner <= 20; inner += 1) {
    assert.equal(countNestedLoopSteps(outer, inner), 2 * outer * inner + 2 * outer + 1);
  }
}
// The larger loop belongs inside: the same body runs, but fewer inner loops are started.
assert.equal(countNestedLoopSteps(3, 1000) < countNestedLoopSteps(1000, 3), true);
console.log('Solution 06: all tests passed');
```

**Approach:** The body runs `outerSize * innerSize` times in either order, and each run also costs one passing test: `2 * outer * inner`. The inner loop is started `outerSize` times, and every start ends with one failing test, plus the outer loop's own `outerSize` tests and its failing test: `2 * outer + 1`. The total is `2 * outer * inner + 2 * outer + 1`. For `(3, 1000)` that is 6,007 steps, against 8,001 for `(1000, 3)`. The class does not change (it is `O(outer * inner)` either way), but the constant does: the loop with the **larger** size is better placed inside.

**Dry run (call `countNestedLoopSteps(2, 3)`):**

| Event | `steps` after |
|---|---|
| outer test 0 passes | 1 |
| inner loop run: 3 passing tests and 3 bodies, then the failing test | 8 |
| outer test 1 passes | 9 |
| inner loop run again: 7 steps | 16 |
| outer test 2 fails | 17 |

The total 17 equals `2 * 2 * 3 + 2 * 2 + 1`.

**Time complexity:** O(outer * inner) for the counted loops, where `outer` and `inner` are the two sizes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `outerSize = 0` costs one failing test. `innerSize = 0` still starts the inner loop once per outer pass, so each pass costs 2 steps (the outer test and the failing inner test), plus 1 at the end.

**Additional test:** `countNestedLoopSteps(5, 0)` is `11` (asserted above), and the formula holds for all sizes from 0 to 20.

### Solution 07: Which n Gives This Count

```js
const assert = require('node:assert/strict');

function sizeFromTrianglePasses(passes) {
  let total = 0; // passes of the loops for the current size minus one
  let n = 1;
  while (total < passes) {
    total += n; // the next row has n passes
    n += 1;
  }
  return total === passes ? n : -1;
}

assert.equal(sizeFromTrianglePasses(45), 10);
assert.equal(sizeFromTrianglePasses(6), 4);
assert.equal(sizeFromTrianglePasses(7), -1);
assert.equal(sizeFromTrianglePasses(1), 2);
assert.equal(sizeFromTrianglePasses(4950), 100); // additional test
for (let n = 2; n <= 200; n += 1) {
  assert.equal(sizeFromTrianglePasses((n * n - n) / 2), n); // every real count maps back to its size
}
console.log('Solution 07: all tests passed');
```

**Approach:** The triangle for size `n` has the rows 0, 1, ..., `n - 1`, so growing `n` by one adds a row of length `n - 1`. The loop starts with the row lengths 1, 2, 3, ... and adds them until the total reaches or passes `passes`. If it lands exactly on `passes`, the size is the value of `n` after the last row was added. If it jumps over, no size fits. A formula could solve `n * (n - 1) / 2 = passes` with a square root, but the loop stays in exact whole numbers, so a rounding error cannot give a wrong answer. The loop adds about `sqrt(2 * passes)` rows.

**Dry run (call `sizeFromTrianglePasses(10)`):**

| Pass | Row added | `total` | `n` after |
|---|---|---|---|
| 1 | 1 | 1 | 2 |
| 2 | 2 | 3 | 3 |
| 3 | 3 | 6 | 4 |
| 4 | 4 | 10 | 5 |

The loop ends (`10 < 10` is false), `total` equals `passes`, so the answer is 5.

**Time complexity:** O(sqrt(passes)), where `passes` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A count that is not triangular (such as 7) returns -1. `passes = 1` gives 2 (a triangle of two rows has the rows 0 and 1). The count 0 is excluded by the constraints, because both `n = 0` and `n = 1` would give it.

**Additional test:** `sizeFromTrianglePasses(4950)` is `100` (asserted above), and every size from 2 to 200 is recovered from its own pass count.

### Solution 08: Spreading From the Middle

```js
const assert = require('node:assert/strict');

function countSpreadPasses(n, center) {
  let left = center;
  let right = center;
  let passes = 0;
  while (left > 0 || right < n - 1) {
    passes += 1;
    if (left > 0) {
      left -= 1;
    }
    if (right < n - 1) {
      right += 1;
    }
  }
  return passes;
}

assert.equal(countSpreadPasses(10, 4), 5);
assert.equal(countSpreadPasses(10, 0), 9);
assert.equal(countSpreadPasses(1, 0), 0);
assert.equal(countSpreadPasses(7, 3), 3);
for (let n = 1; n <= 40; n += 1) {
  for (let center = 0; center < n; center += 1) {
    // additional test: the loop ends when the farther end has been reached
    assert.equal(countSpreadPasses(n, center), Math.max(center, n - 1 - center));
  }
}
console.log('Solution 08: all tests passed');
```

**Approach:** `left` needs `center` passes to reach 0, and `right` needs `n - 1 - center` passes to reach the last position. Both move at the same time, so the loop ends when the **farther** end has been reached: `max(center, n - 1 - center)` passes. This is why a spreading search is cheapest from the middle (about `n / 2` passes) and most expensive from an end (`n - 1` passes). In Big O terms we quote the worst case, `O(n)`.

**Dry run (call `countSpreadPasses(7, 3)`):**

| Check | `left` | `right` | `left > 0` or `right < 6`? | `passes` after | Then |
|---|---|---|---|---|---|
| 1 | 3 | 3 | yes | 1 | `left = 2`, `right = 4` |
| 2 | 2 | 4 | yes | 2 | `left = 1`, `right = 5` |
| 3 | 1 | 5 | yes | 3 | `left = 0`, `right = 6` |
| 4 | 0 | 6 | no, the loop ends | 3 | |

**Time complexity:** O(n) in the worst case, where `n` is the list length (the center at an end). About `n / 2` in the best case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single item needs no pass. A center at either end makes `n - 1` passes. An exact middle of an odd length makes `(n - 1) / 2` passes.

**Additional test:** For every `n` up to 40 and every center, the passes equal `max(center, n - 1 - center)` (asserted above).

### Solution 09: Capped Inner Bound

```js
const assert = require('node:assert/strict');

function countCappedInnerPasses(n, cap) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < Math.min(i, cap); j += 1) {
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countCappedInnerPasses(10, 5), 35);
assert.equal(countCappedInnerPasses(10, 100), 45);
assert.equal(countCappedInnerPasses(10, 0), 0);
assert.equal(countCappedInnerPasses(5, 2), 7);
// additional test: for n > cap the closed form is cap * n - cap * (cap + 1) / 2
for (let cap = 0; cap <= 20; cap += 1) {
  for (let n = cap + 1; n <= 60; n += 1) {
    assert.equal(countCappedInnerPasses(n, cap), cap * n - (cap * (cap + 1)) / 2);
  }
}
// With a fixed cap, doubling n doubles the count: linear, not quadratic.
const ratio = countCappedInnerPasses(2000, 50) / countCappedInnerPasses(1000, 50);
assert.equal(ratio > 2 && ratio < 2.05, true);
console.log('Solution 09: all tests passed');
```

**Approach:** The first `cap + 1` rows grow like a triangle (0, 1, ..., `cap`), and every later row stays at `cap`. The triangle part adds up to `cap * (cap + 1) / 2`, and each of the remaining `n - 1 - cap` rows adds `cap`, so for `n > cap` the total is `cap * n - cap * (cap + 1) / 2`. For a **fixed** cap this is a linear function of `n`: doubling `n` roughly doubles the passes. When the cap is not a constant but grows with `n` (as with `cap = n`), the loops are a triangle again. Always ask which bound is a constant and which grows with the input.

**Dry run (call `countCappedInnerPasses(5, 2)`):**

| `i` | `Math.min(i, 2)` | inner passes | `passes` after |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 |
| 3 | 2 | 2 | 5 |
| 4 | 2 | 2 | 7 |

**Time complexity:** O(n * cap) in general, where `n` and `cap` are the arguments. It is O(n) when `cap` is a constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `cap = 0` gives 0. A cap of at least `n - 1` is never reached, so the result is the triangle `n * (n - 1) / 2`. In the closed form, `n` must be larger than `cap`.

**Additional test:** For every `cap` up to 20 and every larger `n` up to 60, the count equals `cap * n - cap * (cap + 1) / 2` (asserted above).

### Solution 10: Digits in Any Base

```js
const assert = require('node:assert/strict');

function countDigitPasses(n, base) {
  let remaining = n;
  let passes = 0;
  while (remaining > 0) {
    remaining = Math.floor(remaining / base);
    passes += 1;
  }
  return passes;
}

assert.equal(countDigitPasses(255, 10), 3);
assert.equal(countDigitPasses(255, 2), 8);
assert.equal(countDigitPasses(255, 16), 2);
assert.equal(countDigitPasses(0, 2), 0);
assert.equal(countDigitPasses(9007199254740991, 10), 16); // additional test: the largest safe integer
// The passes are the length of the number written in that base.
for (let n = 1; n <= 2000; n += 1) {
  for (let base = 2; base <= 16; base += 1) {
    assert.equal(countDigitPasses(n, base), n.toString(base).length);
  }
}
console.log('Solution 10: all tests passed');
```

**Approach:** Dividing by the base and rounding down drops the last digit in that base, so the loop makes one pass per digit. A number with `d` digits in base `b` is at least `b^(d - 1)`, so the number of digits is `floor(log` base `b` of `n) + 1`. This is the halving loop in disguise: base 2 is the halving loop of the lesson, plus one pass for the last bit. A larger base cuts the passes by a constant factor (base 16 needs one quarter as many passes as base 2), so the class is `O(log n)` for every base. The check at the bottom compares the count with the length of `n.toString(base)` for 2,000 numbers in 15 bases.

**Dry run (call `countDigitPasses(255, 16)`):**

| Check | `remaining` before | `remaining > 0`? | `remaining` after | `passes` |
|---|---|---|---|---|
| 1 | 255 | yes | 15 | 1 |
| 2 | 15 | yes | 0 | 2 |
| 3 | 0 | no, the loop ends | 0 | 2 |

**Time complexity:** O(log n) where `n` is the value of the number (the base is a constant).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` makes no pass. A power of the base (such as 256 in base 16) gains a digit: 255 needs 2 passes and 256 needs 3.

**Additional test:** `countDigitPasses(9007199254740991, 10)` is `16` (asserted above).

### Solution 11: Floor or Ceiling

```js
const assert = require('node:assert/strict');

function halvingAndDoublingPasses(n) {
  let halving = 0;
  for (let size = n; size > 1; size = Math.floor(size / 2)) {
    halving += 1;
  }
  let doubling = 0;
  for (let size = 1; size < n; size *= 2) {
    doubling += 1;
  }
  return { halving, doubling, isPowerOfTwo: halving === doubling };
}

assert.deepEqual(halvingAndDoublingPasses(16), { halving: 4, doubling: 4, isPowerOfTwo: true });
assert.deepEqual(halvingAndDoublingPasses(100), { halving: 6, doubling: 7, isPowerOfTwo: false });
assert.deepEqual(halvingAndDoublingPasses(1), { halving: 0, doubling: 0, isPowerOfTwo: true });
assert.deepEqual(halvingAndDoublingPasses(3), { halving: 1, doubling: 2, isPowerOfTwo: false });
for (let n = 1; n <= 2000; n += 1) {
  // additional test: floor and ceiling differ by 1 unless n is a power of two
  let power = 1;
  while (power < n) {
    power *= 2;
  }
  const result = halvingAndDoublingPasses(n);
  assert.equal(result.isPowerOfTwo, power === n);
  assert.equal(result.doubling - result.halving, power === n ? 0 : 1);
}
console.log('Solution 11: all tests passed');
```

**Approach:** The halving loop stops as soon as `size` reaches 1, and the doubling loop stops as soon as `size` reaches `n` or goes past it. For a power of two, `n = 2^k`, both loops make `k` passes. For any other `n`, between two powers of two, halving rounds down and misses the partial last step, while doubling must take one more step to get past `n`: `floor(log2(n))` against `ceil(log2(n))`. Which one you quote hardly matters in Big O, because both are `O(log n)`, but an exact count must say which loop it is.

**Dry run (call `halvingAndDoublingPasses(100)`):**

| Loop | Values of `size` that pass the test | Passes |
|---|---|---|
| halving (`size > 1`) | 100, 50, 25, 12, 6, 3 (then 1 stops it) | 6 |
| doubling (`size < 100`) | 1, 2, 4, 8, 16, 32, 64 (then 128 stops it) | 7 |

`6 !== 7`, so `isPowerOfTwo` is `false`.

**Time complexity:** O(log n), where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` makes no pass in either loop. `n = 2` makes 1 pass in each (a power of two). A value just below a power of two (such as 1023) halves 9 times but doubles 10 times.

**Additional test:** For every `n` from 1 to 2000, `isPowerOfTwo` agrees with a direct check, and the difference between the two counts is 0 or 1 (asserted above).

### Solution 12: Shrink by a Third

```js
const assert = require('node:assert/strict');

function countShrinkPasses(n) {
  let size = n;
  let passes = 0;
  while (size > 1) {
    size = Math.floor((size * 2) / 3);
    passes += 1;
  }
  return passes;
}

function countHalvingPasses(n) {
  let size = n;
  let passes = 0;
  while (size > 1) {
    size = Math.floor(size / 2);
    passes += 1;
  }
  return passes;
}

assert.equal(countShrinkPasses(100), 10);
assert.equal(countShrinkPasses(3), 2);
assert.equal(countShrinkPasses(1), 0);
assert.equal(countShrinkPasses(2), 1);
assert.equal(countShrinkPasses(1000000), 32); // additional test
// Against halving: more passes, but only by a constant factor of about 1.7.
const ratio = countShrinkPasses(1000000) / countHalvingPasses(1000000);
assert.equal(ratio > 1.5 && ratio < 1.9, true);
console.log('Solution 12: all tests passed');
```

**Approach:** If every pass multiplies `size` by 2/3, then after `k` passes `size` is about `n * (2/3)^k`. The loop ends when that reaches 1, so `k` is about the logarithm of `n` to the base 3/2, which is `log2(n) / log2(1.5)`, about `1.7 * log2(n)`. The class is the same as for halving, `O(log n)`: **any** constant fraction gives a logarithm, and only the constant changes. Rounding down guarantees progress: from `size = 2` the next value is 1, so the loop always ends.

**Dry run (call `countShrinkPasses(20)`):**

| Check | `size` before | `size > 1`? | `Math.floor(size * 2 / 3)` | `passes` |
|---|---|---|---|---|
| 1 | 20 | yes | 13 | 1 |
| 2 | 13 | yes | 8 | 2 |
| 3 | 8 | yes | 5 | 3 |
| 4 | 5 | yes | 3 | 4 |
| 5 | 3 | yes | 2 | 5 |
| 6 | 2 | yes | 1 | 6 |
| 7 | 1 | no, the loop ends | | 6 |

**Time complexity:** O(log n), where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` makes no pass. `n = 2` makes one pass (`floor(4 / 3)` is 1). A shrink factor that does not guarantee a smaller value, such as `Math.ceil(size * 2 / 3)`, would be stuck at 2 forever, so the rounding direction matters.

**Additional test:** `countShrinkPasses(1000000)` is `32` against 19 halvings, a ratio of 1.68 (asserted above).

### Solution 13: Recurrence Table for Halving

```js
const assert = require('node:assert/strict');

function buildHalvingTable(lastExponent, base, step) {
  const table = [{ n: 1, cost: base }]; // T(1) is given
  for (let exponent = 1; exponent <= lastExponent; exponent += 1) {
    const previous = table[exponent - 1];
    table.push({ n: 2 ** exponent, cost: previous.cost + step }); // T(n) = T(n/2) + step
  }
  return table;
}

// The recursion the table describes, to check the table against.
function costByRecursion(n, base, step) {
  if (n === 1) {
    return base;
  }
  return costByRecursion(n / 2, base, step) + step;
}

assert.deepEqual(buildHalvingTable(3, 5, 2), [
  { n: 1, cost: 5 },
  { n: 2, cost: 7 },
  { n: 4, cost: 9 },
  { n: 8, cost: 11 },
]);
assert.deepEqual(buildHalvingTable(0, 4, 1), [{ n: 1, cost: 4 }]);
assert.equal(buildHalvingTable(30, 3, 7)[30].cost, 3 + 7 * 30); // additional test
for (const row of buildHalvingTable(20, 2, 5)) {
  assert.equal(row.cost, costByRecursion(row.n, 2, 5));
}
console.log('Solution 13: all tests passed');
```

**Approach:** The recurrence says that the cost for `n` is the cost for `n / 2` plus `step`. For powers of two, `n / 2` is the previous table row, so the table is built from left to right with one addition per row. After `k` doublings the cost is `base + step * k`, and `k = log2(n)`: logarithmic growth. A million-fold bigger input (`2^20` against 1) adds only 20 steps. The check at the bottom compares every row with the real recursion `costByRecursion`.

**Dry run (call `buildHalvingTable(3, 5, 2)`):**

| `exponent` | previous cost | new `n` | new `cost` |
|---|---|---|---|
| start | | 1 | 5 |
| 1 | 5 | 2 | 7 |
| 2 | 7 | 4 | 9 |
| 3 | 9 | 8 | 11 |

**Time complexity:** O(lastExponent), which is O(log n) for the largest `n` in the table.

**Space complexity:** O(lastExponent) for the returned table.

**Edge cases:** `lastExponent = 0` returns only the base row. `step = 0` repeats `base`. Powers of two up to `2^30` are exact in JavaScript.

**Additional test:** `buildHalvingTable(30, 3, 7)[30].cost` is `3 + 7 * 30` (asserted above), and every row agrees with the recursion for exponents up to 20.

### Solution 14: Recurrence Table for Doubling

```js
const assert = require('node:assert/strict');

function buildDoublingRecurrenceTable(lastN, base, step) {
  const table = [base]; // T(0) is given
  for (let k = 1; k <= lastN; k += 1) {
    table.push(2 * table[k - 1] + step); // T(k) = 2 * T(k - 1) + step
  }
  return table;
}

// The recursion the table describes: one call on k - 1, whose answer is doubled.
function costByRecursion(k, base, step) {
  if (k === 0) {
    return base;
  }
  return 2 * costByRecursion(k - 1, base, step) + step;
}

assert.deepEqual(buildDoublingRecurrenceTable(4, 1, 1), [1, 3, 7, 15, 31]);
assert.deepEqual(buildDoublingRecurrenceTable(3, 0, 1), [0, 1, 3, 7]);
assert.deepEqual(buildDoublingRecurrenceTable(0, 5, 2), [5]);
const table = buildDoublingRecurrenceTable(30, 3, 7); // additional test
for (let k = 0; k <= 30; k += 1) {
  assert.equal(table[k], (3 + 7) * 2 ** k - 7); // closed form (base + step) * 2^k - step
  assert.equal(table[k], costByRecursion(k, 3, 7));
}
console.log('Solution 14: all tests passed');
```

**Approach:** Each entry doubles the one before it and adds `step`, so the table is built from left to right with one multiplication and one addition per row. Unrolling shows the pattern: `T(k) = (base + step) * 2^k - step`. A cost that doubles with every extra level is **exponential**: by `k = 30` the numbers are already around ten billion. This is the cost of a recursion that calls itself twice on `n - 1`, such as the include-or-skip recursions of the later problems. The test compares every row with the closed form and with the real recursion `costByRecursion`.

**Dry run (call `buildDoublingRecurrenceTable(4, 1, 1)`):**

| `k` | `table[k - 1]` | `2 * previous + 1` | `table` after |
|---|---|---|---|
| start | | | [1] |
| 1 | 1 | 3 | [1, 3] |
| 2 | 3 | 7 | [1, 3, 7] |
| 3 | 7 | 15 | [1, 3, 7, 15] |
| 4 | 15 | 31 | [1, 3, 7, 15, 31] |

**Time complexity:** O(n), where `n = lastN`. One multiplication and one addition per entry.

**Space complexity:** O(n) for the returned table. The auxiliary space beyond the output is O(1).

**Edge cases:** `lastN = 0` returns `[base]`. `step = 0` doubles `base` at every row. The values stay below 2^53 for `lastN <= 30` and the given limits, so the arithmetic is exact.

**Additional test:** For `(30, 3, 7)` every entry equals `10 * 2^k - 7` and agrees with the recursion (asserted above).

### Solution 15: Recurrence Table for a Countdown

```js
const assert = require('node:assert/strict');

function buildRecurrenceTable(lastN, base, step) {
  const table = [base]; // T(0) is given
  for (let k = 1; k <= lastN; k += 1) {
    table.push(table[k - 1] + step); // T(k) = T(k - 1) + step
  }
  return table;
}

assert.deepEqual(buildRecurrenceTable(4, 3, 2), [3, 5, 7, 9, 11]);
assert.deepEqual(buildRecurrenceTable(0, 7, 5), [7]);
assert.deepEqual(buildRecurrenceTable(3, 0, 1), [0, 1, 2, 3]);
const long = buildRecurrenceTable(100, 4, 3); // additional test: the pattern base + step * k
for (let k = 0; k <= 100; k += 1) {
  assert.equal(long[k], 4 + 3 * k);
}
console.log('Solution 15: all tests passed');
```

**Approach:** The recurrence says each value is the previous one plus `step`, so the table is built from left to right, starting from `base`. Writing the first few entries shows the pattern `base, base + step, base + 2 * step, ...`, which is exactly the **unrolled** form `T(n) = base + step * n`. A linear formula means that the cost of a recursion that does a fixed amount of work per call grows in proportion to `n`. The last test checks the pattern against the table for 101 entries.

**Dry run (call `buildRecurrenceTable(4, 3, 2)`):**

| `k` | `table[k - 1]` | `+ step` | `table` after |
|---|---|---|---|
| start | | | [3] |
| 1 | 3 | 5 | [3, 5] |
| 2 | 5 | 7 | [3, 5, 7] |
| 3 | 7 | 9 | [3, 5, 7, 9] |
| 4 | 9 | 11 | [3, 5, 7, 9, 11] |

**Time complexity:** O(n), where `n = lastN`. One addition per entry.

**Space complexity:** O(n) for the returned table. The auxiliary space beyond the output is O(1).

**Edge cases:** `lastN = 0` returns `[base]`. `step = 0` repeats `base` (a constant cost per level that adds nothing).

**Additional test:** For `(100, 4, 3)` every entry `k` equals `4 + 3 * k` (asserted above).

### Solution 16: Fix the Missed Base Calls

```js
const assert = require('node:assert/strict');

function countdownCounting(n, counter) {
  counter.calls += 1; // counted first, so the call that stops the recursion is counted too
  if (n === 0) {
    return;
  }
  countdownCounting(n - 1, counter);
}

function countCountdownCalls(n) {
  const counter = { calls: 0 };
  countdownCounting(n, counter);
  return counter.calls;
}

assert.equal(countCountdownCalls(3), 4);
assert.equal(countCountdownCalls(0), 1);
assert.equal(countCountdownCalls(10), 11);
assert.equal(countCountdownCalls(1500), 1501); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** The counter line moves to the top of the function. Now every call adds 1 as its first action, whether it goes on to make another call or hits the base case and returns at once. A shared `counter` object holds the total, so all the calls update the same number. A rule worth remembering: **count at the top of the function, before any early return**, otherwise the base-case calls go missing, and they are usually the most numerous calls in a recursion tree.

**Dry run (call `countCountdownCalls(2)`):**

| Call | `n` | `calls` after the increment | Action |
|---|---|---|---|
| 1 | 2 | 1 | `n !== 0`, call `n - 1` |
| 2 | 1 | 2 | `n !== 0`, call `n - 1` |
| 3 | 0 | 3 | base case, return |

**Time complexity:** O(n) calls, where `n` is the argument.

**Space complexity:** O(n) stack space for the waiting calls. The counter is O(1).

**Edge cases:** `n = 0` is one call (the base case itself). In the buggy version it would give 0.

**Additional test:** `countCountdownCalls(1500)` is `1501` (asserted above).

### Solution 17: Fix the Float Logarithm

```js
const assert = require('node:assert/strict');

function digitCountFixed(n) {
  let digits = 1; // every positive number has at least one digit
  let remaining = Math.floor(n / 10);
  while (remaining > 0) {
    digits += 1;
    remaining = Math.floor(remaining / 10);
  }
  return digits;
}

assert.equal(digitCountFixed(1000), 4);
assert.equal(digitCountFixed(999), 3);
assert.equal(digitCountFixed(1), 1);
assert.equal(digitCountFixed(10), 2);
// additional test: the old formula really is wrong for 1000, and the loop is right for 1..100000
assert.equal(Math.floor(Math.log(1000) / Math.log(10)) + 1, 3);
for (let n = 1; n <= 100000; n += 1) {
  assert.equal(digitCountFixed(n), String(n).length);
}
console.log('Solution 17: all tests passed');
```

**Approach:** `Math.log(1000) / Math.log(10)` should be exactly 3, but both logarithms are rounded decimals, and the quotient is `2.9999999999999996`, so `Math.floor` drops it to 2. Counting avoids the problem, because integer division by 10 with `Math.floor` is exact for the numbers in the constraint. The loop starts with one digit, then adds one for every further digit that remains after removing the last one.

**Dry run (call `digitCountFixed(1000)`):**

| Step | `remaining` | `digits` |
|---|---|---|
| start | `floor(1000 / 10) = 100` | 1 |
| `100 > 0`: count and divide | 10 | 2 |
| `10 > 0`: count and divide | 1 | 3 |
| `1 > 0`: count and divide | 0 | 4 |
| `0 > 0` is false | 0 | 4 |

**Time complexity:** O(log n), where `n` is the value: one pass per digit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` gives 1 without entering the loop. Powers of 10 such as 1000 are the numbers where the logarithm version breaks.

**Additional test:** The loop agrees with `String(n).length` for every `n` from 1 to 100000, and the old formula still returns 3 for 1000 (both asserted above).

### Solution 18: Odd Rows Make a Square

```js
const assert = require('node:assert/strict');

function countOddRowPasses(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j <= 2 * i; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countOddRowPasses(4), 16);
assert.equal(countOddRowPasses(1), 1);
assert.equal(countOddRowPasses(10), 100);
assert.equal(countOddRowPasses(0), 0);
for (let n = 0; n <= 60; n += 1) {
  assert.equal(countOddRowPasses(n), n * n); // additional test: always a perfect square
}
console.log('Solution 18: all tests passed');
```

**Approach:** Row `i` has `2i + 1` passes, the odd numbers 1, 3, 5, .... Their sum is `n * n`: picture an `n` by `n` square of dots cut into L-shaped layers, where the layer around the `k`-th dot has `2k - 1` dots. So the loops make exactly `n^2` passes, twice the `n(n - 1)/2` of the plain triangle (because the inner bound grows twice as fast). The class is `O(n^2)`. The loop at the bottom checks the square for every `n` from 0 to 60.

**Dry run (call `countOddRowPasses(4)`):**

| `i` | inner `j` values | row passes | `passes` after |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 0, 1, 2 | 3 | 4 |
| 2 | 0, 1, 2, 3, 4 | 5 | 9 |
| 3 | 0 to 6 | 7 | 16 |

**Time complexity:** O(n^2), where `n` is the argument. The count is exactly `n * n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` skips the outer loop. `n = 1` has a single pass. The inclusive bound `j <= 2 * i` matters: with `j < 2 * i` the rows would be 0, 2, 4, ... and the total `n * (n - 1)`.

**Additional test:** `countOddRowPasses(n)` equals `n * n` for every `n` from 0 to 60 (asserted above).

### Solution 19: Two Ways to Stop

```js
const assert = require('node:assert/strict');

function countTwoExitPasses(n, limit) {
  let total = 0;
  let i = 1;
  let passes = 0;
  while (i <= n && total < limit) {
    passes += 1;
    total += i;
    i += 1;
  }
  return passes;
}

assert.equal(countTwoExitPasses(100, 10), 4);
assert.equal(countTwoExitPasses(3, 100), 3);
assert.equal(countTwoExitPasses(10, 0), 0);
assert.equal(countTwoExitPasses(10, 55), 10);
assert.equal(countTwoExitPasses(1000, 1000), 45); // additional test: 45 * 46 / 2 = 1035 >= 1000
// The loop stops at the smaller of n and the first k with k(k+1)/2 >= limit.
for (let limit = 0; limit <= 200; limit += 1) {
  let k = 0;
  while ((k * (k + 1)) / 2 < limit) {
    k += 1;
  }
  for (const n of [0, 1, 5, 20, 1000]) {
    assert.equal(countTwoExitPasses(n, limit), Math.min(n, k));
  }
}
console.log('Solution 19: all tests passed');
```

**Approach:** The total after `k` passes is `1 + 2 + ... + k = k(k + 1) / 2`. The second condition becomes false at the first `k` where this reaches `limit`, which is about `sqrt(2 * limit)`. The first condition becomes false after `n` passes. The loop leaves through whichever door opens first, so the passes are `min(n, k)`. Early exits can only make a loop cheaper, so the worst case is the bound of the first door: `n` passes. For the second door alone, the loop is the growing-stride shape, `O(sqrt(limit))`.

**Dry run (call `countTwoExitPasses(100, 10)`):**

| Check | `i` | `total` | both conditions true? | `passes` after | `total` after |
|---|---|---|---|---|---|
| 1 | 1 | 0 | yes | 1 | 1 |
| 2 | 2 | 1 | yes | 2 | 3 |
| 3 | 3 | 3 | yes | 3 | 6 |
| 4 | 4 | 6 | yes | 4 | 10 |
| 5 | 5 | 10 | no, `total < 10` is false | 4 | 10 |

**Time complexity:** O(min(n, sqrt(limit))) exactly, and O(n) in the worst case, where `n` is the first argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `limit = 0` or `n = 0` gives 0 passes. When both doors open on the same pass (such as `(10, 55)`) the answer is `n`. A huge `limit` makes `n` the deciding bound.

**Additional test:** `countTwoExitPasses(1000, 1000)` is `45` (asserted above), and the formula `min(n, k)` holds for all the limits up to 200.

### Solution 20: The Size Is the Gap

```js
const assert = require('node:assert/strict');

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function walk(low, high, tracker) {
  enter(tracker);
  if (low < high) {
    walk(low + 1, high, tracker);
  }
  leave(tracker);
}

function measureRangeRecursion(low, high) {
  const tracker = makeTracker();
  walk(low, high, tracker);
  return { calls: tracker.calls, peakDepth: tracker.peakDepth };
}

assert.deepEqual(measureRangeRecursion(3, 7), { calls: 5, peakDepth: 5 });
assert.deepEqual(measureRangeRecursion(5, 5), { calls: 1, peakDepth: 1 });
assert.deepEqual(measureRangeRecursion(9, 2), { calls: 1, peakDepth: 1 });
assert.deepEqual(measureRangeRecursion(-500, 499), { calls: 1000, peakDepth: 1000 }); // additional test
// Only the gap matters: shifting both numbers changes nothing.
assert.deepEqual(measureRangeRecursion(103, 107), measureRangeRecursion(3, 7));
console.log('Solution 20: all tests passed');
```

**Approach:** Each call moves `low` one step closer to `high`, and the recursion stops when they meet, so the calls are for `low`, `low + 1`, ..., `high`: `high - low + 1` of them when `low <= high`, and 1 otherwise. The cost depends on the **gap**, not on either number. This is a general habit for analysis: when a function has several parameters, say what `n` is in terms of them (here `n = high - low`). The recurrence is `T(n) = T(n - 1) + c`: `O(n)` time and `O(n)` stack, as in the countdown.

**Dry run (call `measureRangeRecursion(3, 5)`):**

| Call | `low` | `low < 5`? | `depth` | `calls` after |
|---|---|---|---|---|
| 1 | 3 | yes, call `low + 1` | 1 | 1 |
| 2 | 4 | yes | 2 | 2 |
| 3 | 5 | no, base case | 3 | 3 |

The three calls then leave in reverse order. The result is `{ calls: 3, peakDepth: 3 }`.

**Time complexity:** O(n) where `n = high - low`.

**Space complexity:** O(n) stack space (peak depth `n + 1`).

**Edge cases:** `low = high` is one call. `low > high` is also one call, because the first test fails. A negative `low` needs no special case.

**Additional test:** `measureRangeRecursion(-500, 499)` is `{ calls: 1000, peakDepth: 1000 }` (asserted above), and `(103, 107)` gives the same result as `(3, 7)`.

### Solution 21: Any Base, Same Class

```js
const assert = require('node:assert/strict');

function countFactorPasses(n, factor) {
  let size = 1;
  let passes = 0;
  while (size < n) {
    size = size * factor;
    passes += 1;
  }
  return passes;
}

assert.equal(countFactorPasses(10, 2), 4);
assert.equal(countFactorPasses(10, 3), 3);
assert.equal(countFactorPasses(1000, 10), 3);
assert.equal(countFactorPasses(1, 2), 0);
assert.equal(countFactorPasses(3 ** 12, 3), 12); // additional test: an exact power of the factor
// Base 2 and base 10 differ by a constant factor (about 3.3), not by a growth class.
const ratio = countFactorPasses(1000000, 2) / countFactorPasses(1000000, 10);
assert.equal(ratio > 3 && ratio < 4, true);
console.log('Solution 21: all tests passed');
```

**Approach:** `size` takes the values 1, `factor`, `factor^2`, ... and the loop stops when it reaches `n`. So the number of passes is the smallest `k` with `factor^k >= n`, which is the logarithm of `n` to that base, rounded up. A different factor changes the count by a constant multiple: for `n = 1,000,000` the factor 2 needs 20 passes and the factor 10 needs 6, a ratio of about 3.3. Big O ignores constant factors, so every such loop is `O(log n)`.

**Dry run (call `countFactorPasses(10, 3)`):**

| Check | `size` before | `size < 10`? | `size` after | `passes` |
|---|---|---|---|---|
| 1 | 1 | yes | 3 | 1 |
| 2 | 3 | yes | 9 | 2 |
| 3 | 9 | yes | 27 | 3 |
| 4 | 27 | no, the loop ends | 27 | 3 |

**Time complexity:** O(log n), where `n` is the argument and the factor is a constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` makes 0 passes. A factor larger than `n` makes 1 pass (for `n > 1`).

**Additional test:** `countFactorPasses(3 ** 12, 3)` is `12` (asserted above).

### Solution 22: Skip Every Other Column

```js
const assert = require('node:assert/strict');

function countSkipColumnPasses(n) {
  let passes = 0;
  for (let row = 0; row < n; row += 1) {
    for (let column = 0; column < n; column += 2) {
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countSkipColumnPasses(4), 8);
assert.equal(countSkipColumnPasses(5), 15);
assert.equal(countSkipColumnPasses(0), 0);
assert.equal(countSkipColumnPasses(1), 1);
for (let n = 0; n <= 40; n += 1) {
  assert.equal(countSkipColumnPasses(n), n * Math.ceil(n / 2)); // additional test: the formula
}
// Doubling n multiplies the count by 4: still quadratic.
assert.equal(countSkipColumnPasses(200) / countSkipColumnPasses(100), 4);
console.log('Solution 22: all tests passed');
```

**Approach:** Every row runs the same inner loop, which visits `ceil(n / 2)` columns. The inner bound does not depend on the row, so the counts multiply: `n * ceil(n / 2)`, about `n^2 / 2`. Skipping columns halves the work but does not change how it grows: doubling `n` still multiplies the count by 4. A constant factor never changes the class.

**Dry run (call `countSkipColumnPasses(3)`):**

| `row` | inner `column` values | passes in this row | `passes` after |
|---|---|---|---|
| 0 | 0, 2 | 2 | 2 |
| 1 | 0, 2 | 2 | 4 |
| 2 | 0, 2 | 2 | 6 |

**Time complexity:** O(n^2), where `n` is the argument. The exact count is `n * ceil(n / 2)`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` gives 0. `n = 1` gives 1 (one row, column 0). An odd `n` rounds the half up.

**Additional test:** The count equals `n * Math.ceil(n / 2)` for every `n` from 0 to 40 (asserted above).

### Solution 23: Halving Inside Linear

```js
const assert = require('node:assert/strict');

function countHalvingInsideLinear(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    // The inner loop starts again from n, so its count is the same on every outer pass.
    for (let size = n; size > 1; size = Math.floor(size / 2)) {
      passes += 1;
    }
  }
  return passes;
}

function halvingPasses(n) {
  let size = n;
  let passes = 0;
  while (size > 1) {
    size = Math.floor(size / 2);
    passes += 1;
  }
  return passes;
}

assert.equal(countHalvingInsideLinear(8), 24);
assert.equal(countHalvingInsideLinear(10), 30);
assert.equal(countHalvingInsideLinear(1), 0);
assert.equal(countHalvingInsideLinear(1000), 9000);
for (let n = 1; n <= 200; n += 1) {
  assert.equal(countHalvingInsideLinear(n), n * halvingPasses(n)); // additional test: multiply
}
console.log('Solution 23: all tests passed');
```

**Approach:** The inner halving loop makes `floor(log2(n))` passes, and that number does not depend on `i`, so the total is the product: `n * floor(log2(n))`. This is `O(n log n)`, the cost class of the best general sorting algorithms. The helper `halvingPasses` is the loop of Problem 11, used to check the product for every `n` from 1 to 200.

**Dry run (call `countHalvingInsideLinear(4)`):**

| Outer `i` | inner `size` values (before halving) | inner passes | `passes` after |
|---|---|---|---|
| 0 | 4, 2 | 2 | 2 |
| 1 | 4, 2 | 2 | 4 |
| 2 | 4, 2 | 2 | 6 |
| 3 | 4, 2 | 2 | 8 |

**Time complexity:** O(n log n), where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` gives 0, because `size > 1` is false at once. `n = 2` gives 2 (one inner pass for each of two outer passes).

**Additional test:** For every `n` from 1 to 200 the count equals `n` times the halving passes of `n` (asserted above).

### Solution 24: Doubling Outer, Growing Inner

```js
const assert = require('node:assert/strict');

function countGrowingInnerPasses(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    // The inner count is size, which grows with the outer variable, so the counts add up.
    for (let k = 0; k < size; k += 1) {
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countGrowingInnerPasses(8), 7);
assert.equal(countGrowingInnerPasses(9), 15);
assert.equal(countGrowingInnerPasses(1), 0);
assert.equal(countGrowingInnerPasses(1000), 1023);
// additional test: it is 2^k - 1, so below 2n, and far below the guess n * log2(n)
assert.equal(countGrowingInnerPasses(1024), 1023);
for (let n = 2; n <= 2000; n += 1) {
  assert.equal(countGrowingInnerPasses(n) < 2 * n, true);
}
console.log('Solution 24: all tests passed');
```

**Approach:** The outer loop makes about `log2(n)` passes, but the inner loop is short in the early passes and long only in the last ones. The sizes are 1, 2, 4, ..., so the inner passes add up to `1 + 2 + 4 + ... + 2^(k - 1) = 2^k - 1`, where `2^k` is the first power of two that reaches `n`. That is less than `2n`, so the function is linear. Multiplying "outer passes times the largest inner count" would give `n log2(n)` and overcount by a factor of `log2(n)`.

**Dry run (call `countGrowingInnerPasses(9)`):**

| Outer `size` | inner passes | `passes` after |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 4 | 4 | 7 |
| 8 | 8 | 15 |
| 16 | the outer loop stops (`16 < 9` is false) | 15 |

**Time complexity:** O(n), where `n` is the argument. The count is `2^ceil(log2 n) - 1`, below `2n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` makes no outer pass, so the answer is 0. For `n` just above a power of two, the count is nearly `2n`.

**Additional test:** `countGrowingInnerPasses(1024)` is `1023`, and the count is below `2 * n` for every `n` from 2 to 2000 (asserted above).

### Solution 25: Digits of Every Number

```js
const assert = require('node:assert/strict');

function countDigitPassesInRange(n) {
  let passes = 0;
  for (let value = 1; value <= n; value += 1) {
    let remaining = value;
    while (remaining > 0) {
      remaining = Math.floor(remaining / 10);
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countDigitPassesInRange(9), 9);
assert.equal(countDigitPassesInRange(99), 189);
assert.equal(countDigitPassesInRange(100), 192);
assert.equal(countDigitPassesInRange(0), 0);
assert.equal(countDigitPassesInRange(1000), 2893); // additional test
// For n = 10^d - 1 the total is 9*1 + 90*2 + 900*3 + ..., because 9 * 10^(k-1) numbers have k digits.
let expected = 0;
for (let digits = 1; digits <= 5; digits += 1) {
  expected += digits * 9 * 10 ** (digits - 1);
  assert.equal(countDigitPassesInRange(10 ** digits - 1), expected);
}
console.log('Solution 25: all tests passed');
```

**Approach:** The outer loop visits every number from 1 to `n`. For each number the inner loop makes one pass per digit, so the total is the sum of the digit counts. The inner count is small (`log10(n) + 1` at most) and changes only when the number gains a digit, so the total is about `n * log10(n)`, which is `O(n log n)`. The last block checks an exact formula: there are `9 * 10^(k - 1)` numbers with `k` digits, each costing `k` passes.

**Dry run (call `countDigitPassesInRange(12)`):**

| Numbers | Digits each | Passes | `passes` after |
|---|---|---|---|
| 1 to 9 | 1 | 9 | 9 |
| 10 | 2 | 2 | 11 |
| 11 | 2 | 2 | 13 |
| 12 | 2 | 2 | 15 |

**Time complexity:** O(n log n), where `n` is the largest number: `n` outer passes, each with at most `log10(n) + 1` inner passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` skips the loop and returns 0. A power of ten such as 100 adds a new digit: 99 gives 189 and 100 gives 192.

**Additional test:** `countDigitPassesInRange(1000)` is `2893` (asserted above), which is 2889 for 1 to 999 plus 4 for 1000.

### Solution 26: Calls in a Recursive Palindrome Check

```js
const assert = require('node:assert/strict');

function checkFromEnds(text, left, right, counter) {
  counter.calls += 1; // counted first, so the call that stops the recursion counts too
  if (left >= right) {
    return true;
  }
  if (text[left] !== text[right]) {
    return false;
  }
  return checkFromEnds(text, left + 1, right - 1, counter);
}

function countPalindromeCalls(text) {
  const counter = { calls: 0 };
  checkFromEnds(text, 0, text.length - 1, counter);
  return counter.calls;
}

assert.equal(countPalindromeCalls('abcba'), 3);
assert.equal(countPalindromeCalls('abca'), 2);
assert.equal(countPalindromeCalls('xbca'), 1);
assert.equal(countPalindromeCalls(''), 1);
assert.equal(countPalindromeCalls('racecar'), 4); // additional test: a palindrome of length 7
// A palindrome of length n needs floor(n / 2) + 1 calls.
const longPalindrome = 'a'.repeat(1000) + 'b' + 'a'.repeat(1000);
assert.equal(countPalindromeCalls(longPalindrome), 1001);
console.log('Solution 26: all tests passed');
```

**Approach:** Each call compares one pair and then makes at most one more call on the pair just inside it. The recursion is a chain, so the calls are counted one by one along it. A palindrome of length `n` has `floor(n / 2)` pairs to match, and one more call finds that nothing is left, so it makes `floor(n / 2) + 1` calls. A mismatch ends the chain early, so the best case is a single call. This is `T(n) = T(n - 2) + c`.

**Dry run (call `countPalindromeCalls('abca')`):**

| Call | `left` | `right` | Characters | Result |
|---|---|---|---|---|
| 1 | 0 | 3 | `a` and `a` | equal, call (1, 2) |
| 2 | 1 | 2 | `b` and `c` | different, return `false` |

`calls` ends at 2.

**Time complexity:** O(n) in the worst case, where `n` is `text.length` (about `n / 2` calls for a palindrome). O(1) in the best case.

**Space complexity:** O(n) stack space in the worst case, since all the calls wait on each other. The loop version of a palindrome check needs only O(1).

**Edge cases:** The empty string and a one-character string are answered by the first call (`left >= right`): 1 call. A mismatch between the outermost characters also costs 1 call.

**Additional test:** `countPalindromeCalls('racecar')` is `4` (asserted above): pairs (0, 6), (1, 5), (2, 4), then (3, 3).

### Solution 27: Three Calls on Halves

```js
const assert = require('node:assert/strict');

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function threeCalls(size, tracker) {
  enter(tracker);
  if (size === 1) {
    tracker.leaves += 1;
  } else {
    threeCalls(size / 2, tracker);
    threeCalls(size / 2, tracker);
    threeCalls(size / 2, tracker);
  }
  leave(tracker);
}

function measureThreeCallsOnHalves(n) {
  const tracker = makeTracker();
  tracker.leaves = 0;
  threeCalls(n, tracker);
  return { calls: tracker.calls, leaves: tracker.leaves, peakDepth: tracker.peakDepth };
}

assert.deepEqual(measureThreeCallsOnHalves(1), { calls: 1, leaves: 1, peakDepth: 1 });
assert.deepEqual(measureThreeCallsOnHalves(4), { calls: 13, leaves: 9, peakDepth: 3 });
assert.deepEqual(measureThreeCallsOnHalves(8), { calls: 40, leaves: 27, peakDepth: 4 });
assert.deepEqual(measureThreeCallsOnHalves(1024), { calls: 88573, leaves: 59049, peakDepth: 11 }); // additional test
for (let k = 0; k <= 8; k += 1) {
  // size 2^k: 3^k leaves, (3^(k+1) - 1) / 2 calls in all, k + 1 frames deep
  assert.deepEqual(measureThreeCallsOnHalves(2 ** k), {
    calls: (3 ** (k + 1) - 1) / 2,
    leaves: 3 ** k,
    peakDepth: k + 1,
  });
}
console.log('Solution 27: all tests passed');
```

**Approach:** The tree has `k + 1` levels for `n = 2^k`. Level `d` holds `3^d` calls, so the total is `1 + 3 + 9 + ... + 3^k = (3^(k+1) - 1) / 2`. The leaves are the last level: `3^k`. Since `n = 2^k`, `3^k = n^(log2 3)`, about `n^1.58`. So the recurrence `T(n) = 3T(n/2) + c` is neither linear nor quadratic: it grows **between** them. With two calls on halves the leaves would be `n` and the calls `2n - 1`. The stack depth is only `k + 1 = log2(n) + 1`, so time grows much faster than space.

**Dry run (call `measureThreeCallsOnHalves(4)`):**

| Level | Calls on this level | Size of each | Calls so far |
|---|---|---|---|
| 0 | 1 | 4 | 1 |
| 1 | 3 | 2 | 4 |
| 2 | 9 | 1 (leaves) | 13 |

The deepest chain is levels 0, 1 and 2: peak depth 3.

**Time complexity:** O(n^(log2 3)), about O(n^1.58), where `n` is the argument.

**Space complexity:** O(log n) stack space (peak depth `log2(n) + 1`).

**Edge cases:** `n = 1` is a single leaf call. Sizes that are not powers of two are not allowed, because `size / 2` would be a fraction.

**Additional test:** For `n = 1024` the result is `{ calls: 88573, leaves: 59049, peakDepth: 11 }` (asserted above), and the formulas hold for every power of two up to 256.

### Solution 28: Same Calls, Different Work

```js
const assert = require('node:assert/strict');

function cheapRecursion(n, counter) {
  counter.calls += 1;
  if (n > 0) {
    counter.passes += 1; // 1 pass of work in every call
    cheapRecursion(n - 1, counter);
  }
}

function costlyRecursion(n, counter) {
  counter.calls += 1;
  if (n > 0) {
    for (let i = 0; i < n; i += 1) {
      counter.passes += 1; // a loop of n passes in every call
    }
    costlyRecursion(n - 1, counter);
  }
}

function compareWorkPerCall(n) {
  const cheap = { calls: 0, passes: 0 };
  const costly = { calls: 0, passes: 0 };
  cheapRecursion(n, cheap);
  costlyRecursion(n, costly);
  assert.equal(cheap.calls, costly.calls); // the shapes are identical
  return { calls: cheap.calls, cheapPasses: cheap.passes, costlyPasses: costly.passes };
}

assert.deepEqual(compareWorkPerCall(4), { calls: 5, cheapPasses: 4, costlyPasses: 10 });
assert.deepEqual(compareWorkPerCall(0), { calls: 1, cheapPasses: 0, costlyPasses: 0 });
assert.deepEqual(compareWorkPerCall(100), { calls: 101, cheapPasses: 100, costlyPasses: 5050 });
for (let n = 0; n <= 60; n += 1) {
  // additional test: the costly recursion does n(n+1)/2 passes
  assert.equal(compareWorkPerCall(n).costlyPasses, (n * (n + 1)) / 2);
}
console.log('Solution 28: all tests passed');
```

**Approach:** The two functions have the same recursion tree, a chain of `n + 1` calls, so they make the same number of calls. What differs is the work inside each call. The cheap one adds 1 per call, so the total is `T(n) = T(n - 1) + 1`, which is `n`. The costly one adds `n` per call, so `T(n) = T(n - 1) + n`, which unrolls to `n + (n - 1) + ... + 1 = n(n + 1)/2`. The lesson to carry away: time is the **sum of the work in all the calls**, not just their number.

**Dry run (call `compareWorkPerCall(3)`):**

| Call (`n`) | cheap passes added | costly passes added | cheap total | costly total |
|---|---|---|---|---|
| 3 | 1 | 3 | 1 | 3 |
| 2 | 1 | 2 | 2 | 5 |
| 1 | 1 | 1 | 3 | 6 |
| 0 (base case) | 0 | 0 | 3 | 6 |

**Time complexity:** O(n) for the cheap recursion, O(n^2) for the costly one, where `n` is the argument.

**Space complexity:** O(n) stack space for both: the chain is `n + 1` calls deep.

**Edge cases:** `n = 0` is one call with no work. The base case adds no passes in either function.

**Additional test:** `costlyPasses` equals `n(n + 1)/2` for every `n` from 0 to 60 (asserted above).

### Solution 29: Exponential With a Loop

```js
const assert = require('node:assert/strict');

function branchy(n, counter) {
  counter.calls += 1;
  if (n === 0) {
    return;
  }
  for (let i = 0; i < n; i += 1) {
    counter.passes += 1; // a loop of n passes in this call
  }
  branchy(n - 1, counter);
  branchy(n - 1, counter);
}

function countExponentialLoopWork(n) {
  const counter = { calls: 0, passes: 0 };
  branchy(n, counter);
  return { calls: counter.calls, passes: counter.passes };
}

assert.deepEqual(countExponentialLoopWork(3), { calls: 15, passes: 11 });
assert.deepEqual(countExponentialLoopWork(1), { calls: 3, passes: 1 });
assert.deepEqual(countExponentialLoopWork(0), { calls: 1, passes: 0 });
assert.deepEqual(countExponentialLoopWork(10), { calls: 2047, passes: 2036 }); // additional test
for (let n = 0; n <= 14; n += 1) {
  // closed forms: 2^(n+1) - 1 calls and 2^(n+1) - n - 2 passes
  assert.deepEqual(countExponentialLoopWork(n), { calls: 2 ** (n + 1) - 1, passes: 2 ** (n + 1) - n - 2 });
}
console.log('Solution 29: all tests passed');
```

**Approach:** The calls follow `C(n) = 2C(n - 1) + 1`, so there are `2^(n + 1) - 1`. The passes follow `P(n) = 2P(n - 1) + n`. Unrolling: `P(n) = n + 2(n - 1) + 4(n - 2) + ... `, and the last terms dominate, because there are `2^d` calls at depth `d`, each doing `n - d` passes. The sum is `2^(n + 1) - n - 2`, which is about the number of calls itself. The loop in each call adds a lower-order term to the doubling: it does not change the class, `O(2^n)`. When a recursion branches, the **number of calls** is what matters, and work per call matters little; compare with Problem 28, where the loop decided between `n` and `n^2`.

**Dry run (call `countExponentialLoopWork(2)`):**

| Level | Calls | Passes per call | Passes on the level |
|---|---|---|---|
| 0 | 1 (`n = 2`) | 2 | 2 |
| 1 | 2 (`n = 1`) | 1 | 2 |
| 2 | 4 (`n = 0`) | 0 (base case) | 0 |

The totals are 7 calls and 4 passes.

**Time complexity:** O(2^n), where `n` is the argument.

**Space complexity:** O(n) stack space (peak depth `n + 1`).

**Edge cases:** `n = 0` is one call and no passes. The constraint stops at 18 (about 524,000 calls).

**Additional test:** `countExponentialLoopWork(10)` is `{ calls: 2047, passes: 2036 }`, and the closed forms hold for every `n` up to 14 (asserted above).

### Solution 30: Three-Way Recursion Calls

```js
const assert = require('node:assert/strict');

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function tribonacci(n, tracker) {
  enter(tracker);
  let value = 0;
  if (n === 2) {
    value = 1;
  } else if (n >= 3) {
    value = tribonacci(n - 1, tracker) + tribonacci(n - 2, tracker) + tribonacci(n - 3, tracker);
  }
  leave(tracker);
  return value;
}

function measureTribonacci(n) {
  const tracker = makeTracker();
  const value = tribonacci(n, tracker);
  return { value, calls: tracker.calls, peakDepth: tracker.peakDepth };
}

assert.deepEqual(measureTribonacci(5), { value: 4, calls: 13, peakDepth: 4 });
assert.deepEqual(measureTribonacci(2), { value: 1, calls: 1, peakDepth: 1 });
assert.deepEqual(measureTribonacci(10), { value: 81, calls: 289, peakDepth: 9 });
// additional test: C(n) = 1 + C(n-1) + C(n-2) + C(n-3), and the stack depth is n - 1 for n >= 2
for (let n = 3; n <= 18; n += 1) {
  const expected =
    1 + measureTribonacci(n - 1).calls + measureTribonacci(n - 2).calls + measureTribonacci(n - 3).calls;
  assert.equal(measureTribonacci(n).calls, expected);
  assert.equal(measureTribonacci(n).peakDepth, n - 1);
}
console.log('Solution 30: all tests passed');
```

**Approach:** Every call enters, makes zero or three further calls, and leaves. The number of calls follows its own recurrence, `C(n) = 1 + C(n - 1) + C(n - 2) + C(n - 3)`, with `C(0) = C(1) = C(2) = 1`: 1, 1, 1, 4, 7, 13, 25, ... Each extra recursive call makes the tree wider, so the growth is faster than for Fibonacci (about 1.84 per step, against about 1.62). The time is exponential, but the deepest chain follows the `n - 1` branch down to 2, so the stack depth is only `n - 1`.

**Dry run (call `measureTribonacci(4)`):**

| Call | `n` | Depth | Value returned |
|---|---|---|---|
| 1 | 4 | 1 | 2 |
| 2 | 3 | 2 | 1 |
| 3 | 2 | 3 | 1 |
| 4 | 1 | 3 | 0 |
| 5 | 0 | 3 | 0 |
| 6 | 2 | 2 | 1 |
| 7 | 1 | 2 | 0 |

Seven calls, a peak depth of 3, and the value `1 + 1 + 0 = 2`. Call 1 adds the answers of `trib(3)` = 1, `trib(2)` = 1 and `trib(1)` = 0.

**Time complexity:** O(c^n) with c about 1.84, which is exponential in `n`, the argument.

**Space complexity:** O(n) stack space (the peak depth is `n - 1`).

**Edge cases:** `n = 0`, `1` and `2` are base cases with one call each. A call such as `trib(3)` has three children, all base cases.

**Additional test:** For every `n` from 3 to 18 the calls follow `C(n) = 1 + C(n - 1) + C(n - 2) + C(n - 3)`, and the peak depth is `n - 1` (asserted above).

### Solution 31: Harmonic Loop

```js
const assert = require('node:assert/strict');

function countHarmonicPasses(n) {
  let passes = 0;
  for (let i = 1; i <= n; i += 1) {
    for (let j = i; j <= n; j += i) {
      passes += 1;
    }
  }
  return passes;
}

assert.equal(countHarmonicPasses(10), 27);
assert.equal(countHarmonicPasses(1), 1);
assert.equal(countHarmonicPasses(0), 0);
assert.equal(countHarmonicPasses(100), 482);
assert.equal(countHarmonicPasses(1000), 7069); // additional test
// The total is between n * ln(n) and n * (ln(n) + 1), far below the n * n / 2 of a triangle.
const n = 1000;
assert.equal(countHarmonicPasses(n) >= n * Math.log(n), true);
assert.equal(countHarmonicPasses(n) <= n * (Math.log(n) + 1), true);
assert.equal(countHarmonicPasses(n) < (n * n) / 2, true);
console.log('Solution 31: all tests passed');
```

**Approach:** For a given `i`, the inner loop visits `i, 2i, 3i, ...` up to `n`, which is `floor(n / i)` values. So the total is `floor(n/1) + floor(n/2) + ... + floor(n/n)`. This is `n` times the harmonic series `1 + 1/2 + 1/3 + ...`, which grows like `ln(n)`. So the total is about `n * ln(n)`, which is `O(n log n)`. It is nowhere near the `n^2 / 2` that two nested loops of length `n` would suggest, because the inner loop gets shorter as `i` grows. The same count shows up in the Sieve of Eratosthenes.

**Dry run (call `countHarmonicPasses(6)`):**

| `i` | inner `j` values | passes | `passes` after |
|---|---|---|---|
| 1 | 1, 2, 3, 4, 5, 6 | 6 | 6 |
| 2 | 2, 4, 6 | 3 | 9 |
| 3 | 3, 6 | 2 | 11 |
| 4 | 4 | 1 | 12 |
| 5 | 5 | 1 | 13 |
| 6 | 6 | 1 | 14 |

**Time complexity:** O(n log n), where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` skips both loops. `n = 1` has one pass. The inner step `i` is at least 1, so the inner loop always ends.

**Additional test:** `countHarmonicPasses(1000)` is `7069` (asserted above), between 6907 and 7907.

### Solution 32: Nested but Linear

```js
const assert = require('node:assert/strict');

function countRunScanPasses(text) {
  let runs = 0;
  let innerPasses = 0;
  let i = 0;
  while (i < text.length) {
    let j = i;
    while (j < text.length && text[j] === text[i]) {
      j += 1;
      innerPasses += 1;
    }
    runs += 1;
    i = j; // the next run starts where this one stopped, so j never goes back
  }
  return { runs, innerPasses };
}

assert.deepEqual(countRunScanPasses('aaabccdd'), { runs: 4, innerPasses: 8 });
assert.deepEqual(countRunScanPasses('abc'), { runs: 3, innerPasses: 3 });
assert.deepEqual(countRunScanPasses(''), { runs: 0, innerPasses: 0 });
assert.deepEqual(countRunScanPasses('a'.repeat(1000)), { runs: 1, innerPasses: 1000 }); // additional test
// The inner passes always equal the text length, whatever the runs look like.
for (const text of ['x', 'xx', 'xyx', 'zzzzyyxxz', 'abababab']) {
  assert.equal(countRunScanPasses(text).innerPasses, text.length);
}
console.log('Solution 32: all tests passed');
```

**Approach:** A loop inside a loop is quadratic only when the inner loop starts over. Here the inner loop begins at `i` and stops at `j`, and then `i` jumps to `j`. So the index `j` only ever moves forward, and each position of the text is visited by the inner loop exactly once. The total number of inner passes is `text.length`, and the outer loop adds one pass per run, at most `text.length` more. The function is `O(n)`. To judge nested loops, ask how many times the inner variable can move **in total**, not how many times it can move per outer pass.

**Dry run (call `countRunScanPasses('aab')`):**

| Outer `i` | inner `j` values that match | `innerPasses` after | `runs` after | next `i` |
|---|---|---|---|---|
| 0 | 0, 1 (`a`, `a`), stops at 2 (`b`) | 2 | 1 | 2 |
| 2 | 2 (`b`), stops at 3 (end) | 3 | 2 | 3 |
| 3 | the outer loop ends | 3 | 2 | |

**Time complexity:** O(n), where `n` is `text.length`: the inner passes total exactly `n`, and the outer passes are at most `n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string makes no passes. A string with no repeated neighbours (`'abc'`) has `n` outer passes and `n` inner passes. A string of one letter has 1 outer pass and `n` inner passes.

**Additional test:** `countRunScanPasses('a'.repeat(1000))` is `{ runs: 1, innerPasses: 1000 }` (asserted above).

### Solution 33: Square Inner Bound

```js
const assert = require('node:assert/strict');

// Provided: counts the passes by running the loops.
function countSquareBoundPasses(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i * i; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

function squareBoundPassesFormula(n) {
  const last = n - 1; // the rows are the squares of 0, 1, ..., n - 1
  return (last * (last + 1) * (2 * last + 1)) / 6;
}

assert.equal(squareBoundPassesFormula(4), 14);
assert.equal(squareBoundPassesFormula(10), 285);
assert.equal(squareBoundPassesFormula(0), 0);
assert.equal(squareBoundPassesFormula(1), 0);
assert.equal(squareBoundPassesFormula(30), 8555); // additional test
for (let n = 0; n <= 60; n += 1) {
  assert.equal(squareBoundPassesFormula(n), countSquareBoundPasses(n));
}
// Doubling n multiplies the count by about 8, the sign of cubic growth.
const ratio = squareBoundPassesFormula(2000) / squareBoundPassesFormula(1000);
assert.equal(ratio > 7.9 && ratio < 8.1, true);
console.log('Solution 33: all tests passed');
```

**Approach:** Row `i` has `i * i` passes, so the total is `0 + 1 + 4 + 9 + ... + (n - 1)^2`, the sum of the first `n - 1` squares. That sum has the closed form `m * (m + 1) * (2 * m + 1) / 6` with `m = n - 1`. Its leading term is `n^3 / 3`, so the loops are **cubic** even though there are only two of them: an inner bound that grows like `i^2` is as costly as a third loop. Compare: bound `i` gives `n^2 / 2` and bound `i * i` gives `n^3 / 3`. The ratio test at the end shows the factor of 8 for doubling `n`.

**Dry run (call `squareBoundPassesFormula(4)`):**

| Step | Value |
|---|---|
| rows by running the loops | 0, 1, 4, 9 |
| their sum | 14 |
| `last = n - 1` | 3 |
| `last * (last + 1) * (2 * last + 1)` | `3 * 4 * 7 = 84` |
| `84 / 6` | 14 |

**Time complexity:** O(1) for the formula. The counted version is O(n^3).

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n = 0`, `last` is -1 and the product is `0` (the intermediate `-1 * 0` is `-0`, and `-0 * -1` is `0`), so the result is a plain 0. `n = 1` gives 0 (only row 0).

**Additional test:** `squareBoundPassesFormula(30)` is `8555` (asserted above), and the formula agrees with the counted loops for every `n` up to 60.

### Solution 34: Lopsided Split Costs

```js
const assert = require('node:assert/strict');

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function split(size, tracker) {
  enter(tracker);
  if (size > 1) {
    tracker.passes += size; // the work of this call
    split(1, tracker); // the lopsided split: one item here ...
    split(size - 1, tracker); // ... and everything else here
  }
  leave(tracker);
}

function measureLopsidedSplit(n) {
  const tracker = makeTracker();
  tracker.passes = 0;
  split(n, tracker);
  return { passes: tracker.passes, calls: tracker.calls, peakDepth: tracker.peakDepth };
}

assert.deepEqual(measureLopsidedSplit(1), { passes: 0, calls: 1, peakDepth: 1 });
assert.deepEqual(measureLopsidedSplit(4), { passes: 9, calls: 7, peakDepth: 4 });
assert.deepEqual(measureLopsidedSplit(100), { passes: 5049, calls: 199, peakDepth: 100 });
assert.deepEqual(measureLopsidedSplit(2000), { passes: 2000999, calls: 3999, peakDepth: 2000 }); // additional test
for (let n = 1; n <= 60; n += 1) {
  // closed forms: n(n+1)/2 - 1 passes, 2n - 1 calls, n frames deep
  assert.deepEqual(measureLopsidedSplit(n), { passes: (n * (n + 1)) / 2 - 1, calls: 2 * n - 1, peakDepth: n });
}
console.log('Solution 34: all tests passed');
```

**Approach:** Only the big part keeps recursing: the sizes along the chain are `n, n - 1, ..., 2`, each doing its own work, so the total is `T(n) = T(n - 1) + n`, which is `n(n + 1)/2 - 1` (the size-1 part costs nothing). Each size on the chain makes one extra leaf call, so the calls are `2n - 1`. The chain of the big parts is `n` calls deep, so the stack is `n` frames: **quadratic time and linear stack**, where a balanced split gives `n log n` time and a `log n` stack. For large `n` this recursion would overflow the stack, which is why algorithms that split by a pivot must choose it with care.

**Dry run (call `measureLopsidedSplit(4)`):**

| Call | Size | Passes added | Makes calls on | `depth` |
|---|---|---|---|---|
| 1 | 4 | 4 | sizes 1 and 3 | 1 |
| 2 | 1 | 0 | leaf | 2 |
| 3 | 3 | 3 | sizes 1 and 2 | 2 |
| 4 | 1 | 0 | leaf | 3 |
| 5 | 2 | 2 | sizes 1 and 1 | 3 |
| 6, 7 | 1 | 0 | leaves | 4 |

The totals are 9 passes and 7 calls, and the deepest chain is calls 1, 3, 5 and 6.

**Time complexity:** O(n^2), where `n` is the argument (`n(n + 1)/2 - 1` passes).

**Space complexity:** O(n) stack space (peak depth `n`).

**Edge cases:** `n = 1` is a single leaf call. The limit 2000 keeps the stack well under the engine limit of about ten thousand frames.

**Additional test:** `measureLopsidedSplit(2000)` is `{ passes: 2000999, calls: 3999, peakDepth: 2000 }` (asserted above), and the closed forms hold for every `n` up to 60.

### Solution 35: Odd Steps Cost Extra

```js
const assert = require('node:assert/strict');

function power(base, exponent, counter) {
  if (exponent === 0) {
    return 1;
  }
  if (exponent % 2 === 0) {
    const half = power(base, exponent / 2, counter);
    counter.multiplications += 1; // half * half
    return half * half;
  }
  counter.multiplications += 1; // base * (the power for exponent - 1)
  return base * power(base, exponent - 1, counter);
}

function powerWithCount(base, exponent) {
  const counter = { multiplications: 0 };
  const value = power(base, exponent, counter);
  return { value, multiplications: counter.multiplications };
}

assert.deepEqual(powerWithCount(2, 10), { value: 1024, multiplications: 5 });
assert.deepEqual(powerWithCount(3, 0), { value: 1, multiplications: 0 });
assert.deepEqual(powerWithCount(5, 7), { value: 78125, multiplications: 5 });
assert.deepEqual(powerWithCount(2, 1), { value: 2, multiplications: 1 });
// additional test: multiplications = floor(log2 e) + (number of 1 bits of e), at most 2 * floor(log2 e) + 1
for (let exponent = 1; exponent <= 1000; exponent += 1) {
  let halvings = 0;
  let ones = 0;
  for (let remaining = exponent; remaining > 0; remaining = Math.floor(remaining / 2)) {
    ones += remaining % 2;
    halvings += 1;
  }
  const result = powerWithCount(1, exponent); // base 1 keeps the value small
  assert.equal(result.multiplications, halvings - 1 + ones);
  assert.equal(result.multiplications <= 2 * (halvings - 1) + 1, true);
}
console.log('Solution 35: all tests passed');
```

**Approach:** An even exponent is halved (one multiplication), and an odd exponent is reduced by 1 (one multiplication) and so becomes even. Each halving can therefore be preceded by at most one subtraction, so the multiplications are at most `2 * floor(log2(e)) + 1`. Exactly, the count is `floor(log2(e))` for the halvings plus one for each `1` in the binary form of `e` (the subtractions). The recursion is `T(e) = T(e / 2) + c` for even `e`, and the odd case adds one extra call, so the time is `O(log e)`. Multiplying `exponent` times would need `e` multiplications.

**Dry run (call `powerWithCount(2, 10)`):**

| Call | `exponent` | Case | Multiplications added | Returns |
|---|---|---|---|---|
| 1 | 10 | even, `half = power(2, 5)` | 1 | `32 * 32 = 1024` |
| 2 | 5 | odd, `2 * power(2, 4)` | 1 | `2 * 16 = 32` |
| 3 | 4 | even, `half = power(2, 2)` | 1 | `4 * 4 = 16` |
| 4 | 2 | even, `half = power(2, 1)` | 1 | `2 * 2 = 4` |
| 5 | 1 | odd, `2 * power(2, 0)` | 1 | `2 * 1 = 2` |
| 6 | 0 | base case | 0 | 1 |

**Time complexity:** O(log e), where `e` is the exponent: at most `2 * floor(log2(e)) + 2` calls.

**Space complexity:** O(log e) stack space, since the calls wait on each other.

**Edge cases:** Exponent 0 needs no multiplication. Exponent 1 needs one (`base * 1`). A power of two needs `log2(e) + 1` multiplications, the cheapest kind.

**Additional test:** For every exponent from 1 to 1000 the multiplications equal `floor(log2 e)` plus the number of 1 bits, and never exceed `2 * floor(log2 e) + 1` (asserted above, with base 1 so the values stay small).

### Solution 36: Log Work Per Call

```js
const assert = require('node:assert/strict');

function workLog(n, counter) {
  if (n <= 1) {
    return;
  }
  for (let size = 1; size < n; size *= 2) {
    counter.passes += 1; // about log2(n) passes in this call
  }
  workLog(Math.floor(n / 2), counter);
}

function countLogWorkPerCall(n) {
  const counter = { passes: 0 };
  workLog(n, counter);
  return counter.passes;
}

assert.equal(countLogWorkPerCall(16), 10);
assert.equal(countLogWorkPerCall(2), 1);
assert.equal(countLogWorkPerCall(1), 0);
assert.equal(countLogWorkPerCall(1000), 54);
// additional test: for n = 2^k the total is k(k+1)/2
for (let k = 0; k <= 30; k += 1) {
  assert.equal(countLogWorkPerCall(2 ** k), (k * (k + 1)) / 2);
}
console.log('Solution 36: all tests passed');
```

**Approach:** There are about `log2(n)` calls (the size halves each time), and the call on size `m` does `ceil(log2(m))` passes. For `n = 2^k` the passes are `k, k - 1, ..., 1`, which add up to `k(k + 1) / 2`, about `(log2 n)^2 / 2`. So the recurrence `T(n) = T(n/2) + log n` is `O(log^2 n)`: more than a single logarithm, far below linear. For `n = 2^30` (about a billion) the whole recursion makes only 465 passes. The test covers every power of two up to `2^30`.

**Dry run (call `countLogWorkPerCall(8)`):**

| Call | `n` | doubling sizes below `n` | passes | `passes` after |
|---|---|---|---|---|
| 1 | 8 | 1, 2, 4 | 3 | 3 |
| 2 | 4 | 1, 2 | 2 | 5 |
| 3 | 2 | 1 | 1 | 6 |
| 4 | 1 | returns at once | 0 | 6 |

`6 = 3 * 4 / 2`.

**Time complexity:** O(log^2 n), where `n` is the argument.

**Space complexity:** O(log n) stack space (about `log2(n) + 1` frames).

**Edge cases:** `n = 1` returns at once. `n = 2` makes one pass. A value that is not a power of two rounds each halving down, and each loop is counted with `ceil(log2(m))` passes.

**Additional test:** `countLogWorkPerCall(1000)` is `54`, and for `n = 2^k` the total is `k(k + 1)/2` for every `k` up to 30 (asserted above).

### Solution 37: Calls That Take Square Roots

```js
const assert = require('node:assert/strict');

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function reduce(n, tracker) {
  enter(tracker);
  if (n > 1) {
    reduce(Math.floor(Math.sqrt(n)), tracker);
  }
  leave(tracker);
}

function measureSquareRootCalls(n) {
  const tracker = makeTracker();
  reduce(n, tracker);
  return { calls: tracker.calls, peakDepth: tracker.peakDepth };
}

assert.deepEqual(measureSquareRootCalls(65536), { calls: 6, peakDepth: 6 });
assert.deepEqual(measureSquareRootCalls(1), { calls: 1, peakDepth: 1 });
assert.deepEqual(measureSquareRootCalls(1000000000), { calls: 6, peakDepth: 6 });
assert.deepEqual(measureSquareRootCalls(1000000000000), { calls: 7, peakDepth: 7 }); // additional test
// Squaring n adds one call: n = 2, 4, 16, 256, 65536 need 2, 3, 4, 5, 6 calls.
let n = 2;
for (let expectedCalls = 2; expectedCalls <= 6; expectedCalls += 1) {
  assert.equal(measureSquareRootCalls(n).calls, expectedCalls);
  n = n * n;
}
console.log('Solution 37: all tests passed');
```

**Approach:** Each call replaces `n` by its square root, and the square root of `n = 2^(2^k)` is `2^(2^(k-1))`. The exponent of the exponent drops by one with each call, so the number of calls is about `log2(log2(n))`. A number around a trillion reaches 1 in 7 calls. This is `O(log log n)` time and stack: slower growth than a logarithm, which in turn is slower than anything polynomial.

**Dry run (call `measureSquareRootCalls(65536)`):**

| Call | `n` | `n > 1`? | Next value `floor(sqrt(n))` | `depth` |
|---|---|---|---|---|
| 1 | 65536 | yes | 256 | 1 |
| 2 | 256 | yes | 16 | 2 |
| 3 | 16 | yes | 4 | 3 |
| 4 | 4 | yes | 2 | 4 |
| 5 | 2 | yes | 1 | 5 |
| 6 | 1 | no, base case | | 6 |

**Time complexity:** O(log log n) calls, where `n` is the argument.

**Space complexity:** O(log log n) stack space (the same depth).

**Edge cases:** `n = 1` is one call. `n = 2` and `n = 3` take the root 1 on the first call (`floor(sqrt(2))` is 1), so 2 calls. For values below about 2^53, `Math.sqrt` of a perfect square is exact, so the rounding is safe here.

**Additional test:** `measureSquareRootCalls(1000000000000)` is `{ calls: 7, peakDepth: 7 }`, and squaring `n` from 2 up to 65536 adds exactly one call each time (asserted above).

### Solution 38: Subarray Sums From Scratch

```js
const assert = require('node:assert/strict');

function countSubarrayAdditions(length) {
  let additions = 0;
  for (let i = 0; i < length; i += 1) {
    for (let j = i; j < length; j += 1) {
      for (let k = i; k <= j; k += 1) {
        additions += 1; // one addition of items[k]
      }
    }
  }
  return additions;
}

assert.equal(countSubarrayAdditions(4), 20);
assert.equal(countSubarrayAdditions(1), 1);
assert.equal(countSubarrayAdditions(0), 0);
assert.equal(countSubarrayAdditions(10), 220);
for (let n = 0; n <= 40; n += 1) {
  // additional test: the closed form n(n+1)(n+2)/6
  assert.equal(countSubarrayAdditions(n), (n * (n + 1) * (n + 2)) / 6);
}
console.log('Solution 38: all tests passed');
```

**Approach:** The innermost loop makes `j - i + 1` passes for the subarray from `i` to `j`. Summing over all `j >= i` and all `i` gives `n(n + 1)(n + 2) / 6`. A shortcut to remember it: there are `n` subarrays of length 1, `n - 1` of length 2, and so on, so the total is `1*n + 2*(n - 1) + 3*(n - 2) + ... + n*1`. The leading term is `n^3 / 6`, so the function is cubic: doubling the length multiplies the work by about 8. The bound of the innermost loop depends on both outer variables, so we sum rather than multiply.

**Dry run (call `countSubarrayAdditions(3)`):**

| `i` | `j` | `k` values | additions | total after |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0, 1 | 2 | 3 |
| 0 | 2 | 0, 1, 2 | 3 | 6 |
| 1 | 1 | 1 | 1 | 7 |
| 1 | 2 | 1, 2 | 2 | 9 |
| 2 | 2 | 2 | 1 | 10 |

**Time complexity:** O(n^3), where `n` is `length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Length 0 gives 0, length 1 gives 1. The formula uses `n(n + 1)(n + 2)`, which is 0 at `n = 0` (not `-0`).

**Additional test:** The count equals `n(n + 1)(n + 2) / 6` for every `n` from 0 to 40 (asserted above).

#### Improved approach: a running sum

```js
const assert = require('node:assert/strict');

function countRunningSumAdditions(length) {
  let additions = 0;
  for (let i = 0; i < length; i += 1) {
    // The sum of items[i..j] is the sum of items[i..j-1] plus items[j]: one addition each.
    for (let j = i; j < length; j += 1) {
      additions += 1;
    }
  }
  return additions;
}

assert.equal(countRunningSumAdditions(4), 10);
assert.equal(countRunningSumAdditions(0), 0);
for (let n = 0; n <= 40; n += 1) {
  assert.equal(countRunningSumAdditions(n), (n * (n + 1)) / 2);
}
// For 200 items: 1,353,400 additions from scratch against 20,100 with a running sum.
assert.equal((200 * 201 * 202) / 6, 1353400);
assert.equal(countRunningSumAdditions(200), 20100);
console.log('Solution 38 (improved): all tests passed');
```

**Trade-offs:** Keeping a running sum for each start `i` removes the innermost loop: one addition per subarray, `n(n + 1)/2` in total, `O(n^2)`. The code needs one extra variable and a little care when a new start `i` begins. Finding repeated work like this is the subject of the next topic.

### Solution 39: Growing Strides

```js
const assert = require('node:assert/strict');

function countGrowingStrideSteps(n) {
  let position = 0;
  let stride = 1;
  let steps = 0;
  while (position < n) {
    position += stride;
    stride += 1;
    steps += 1;
  }
  return steps;
}

assert.equal(countGrowingStrideSteps(10), 4);
assert.equal(countGrowingStrideSteps(11), 5);
assert.equal(countGrowingStrideSteps(0), 0);
assert.equal(countGrowingStrideSteps(1), 1);
assert.equal(countGrowingStrideSteps(1000), 45); // additional test
// The answer is the smallest k with k(k+1)/2 >= n.
for (let n = 1; n <= 5000; n += 1) {
  const k = countGrowingStrideSteps(n);
  assert.equal((k * (k + 1)) / 2 >= n && ((k - 1) * k) / 2 < n, true);
}
// Doubling n multiplies the count by about the square root of 2, which is 1.41.
const ratio = countGrowingStrideSteps(2000000) / countGrowingStrideSteps(1000000);
assert.equal(ratio > 1.4 && ratio < 1.43, true);
console.log('Solution 39: all tests passed');
```

**Approach:** After `k` strides the position is `1 + 2 + ... + k = k(k + 1)/2`, a triangular number. The loop stops at the first `k` for which this reaches `n`, so `k` is about `sqrt(2n)`. A loop whose step grows by a constant on each pass is `O(sqrt(n))`: much faster than a plain loop (`n` passes) and slower than a doubling loop (`log n` passes). The checks verify the "smallest `k`" property for 5,000 values, and that doubling `n` multiplies the count by about 1.41.

**Dry run (call `countGrowingStrideSteps(10)`):**

| Check | `position` before | `position < 10`? | `stride` used | `position` after | `steps` |
|---|---|---|---|---|---|
| 1 | 0 | yes | 1 | 1 | 1 |
| 2 | 1 | yes | 2 | 3 | 2 |
| 3 | 3 | yes | 3 | 6 | 3 |
| 4 | 6 | yes | 4 | 10 | 4 |
| 5 | 10 | no, the loop ends | | 10 | 4 |

**Time complexity:** O(sqrt(n)), where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` makes no stride. `n = 1` needs one. A target that is exactly a triangular number (10, 15, 21) stops there.

**Additional test:** `countGrowingStrideSteps(1000)` is `45` (asserted above), since `45 * 46 / 2 = 1035 >= 1000` and `44 * 45 / 2 = 990 < 1000`.

### Solution 40: Halving Work Adds Up to 2n

```js
const assert = require('node:assert/strict');

function workHalving(n, counter) {
  counter.calls += 1;
  if (n === 0) {
    return;
  }
  for (let i = 0; i < n; i += 1) {
    counter.passes += 1; // a loop of n passes in this call
  }
  workHalving(Math.floor(n / 2), counter);
}

function countHalvingWork(n) {
  const counter = { passes: 0, calls: 0 };
  workHalving(n, counter);
  return { passes: counter.passes, calls: counter.calls };
}

assert.deepEqual(countHalvingWork(16), { passes: 31, calls: 6 });
assert.deepEqual(countHalvingWork(5), { passes: 8, calls: 4 });
assert.deepEqual(countHalvingWork(0), { passes: 0, calls: 1 });
assert.deepEqual(countHalvingWork(1000), { passes: 1994, calls: 11 }); // additional test
// The total is below 2n, and equal to 2n minus the number of 1 bits of n.
for (let n = 1; n <= 500; n += 1) {
  let ones = 0;
  for (let remaining = n; remaining > 0; remaining = Math.floor(remaining / 2)) {
    ones += remaining % 2;
  }
  assert.equal(countHalvingWork(n).passes, 2 * n - ones);
  assert.equal(countHalvingWork(n).passes < 2 * n, true);
}
console.log('Solution 40: all tests passed');
```

**Approach:** The recurrence is `T(n) = T(n / 2) + n`. Unrolled, the work is `n + n/2 + n/4 + ... + 1`, a geometric series where each term is half the one before. Such a series is less than twice its first term: the total is below `2n`, so the time is `O(n)`, and most of it is the first call. Compare with Problem 28: when each call recurses on `n - 1` with a loop of `n` passes, the sum is `n(n + 1)/2`. Halving the problem each time is what keeps this one linear. The number of calls is only `floor(log2(n)) + 2`.

**Dry run (call `countHalvingWork(5)`):**

| Call | `n` | Loop passes | `passes` after | Next call |
|---|---|---|---|---|
| 1 | 5 | 5 | 5 | `floor(5 / 2) = 2` |
| 2 | 2 | 2 | 7 | `floor(2 / 2) = 1` |
| 3 | 1 | 1 | 8 | `floor(1 / 2) = 0` |
| 4 | 0 | base case | 8 | none |

**Time complexity:** O(n), where `n` is the argument. The loops total less than `2n` passes.

**Space complexity:** O(log n) stack space: the depth is `floor(log2(n)) + 2`.

**Edge cases:** `n = 0` is one call with no passes. `n = 1` is 2 calls and 1 pass.

**Additional test:** `countHalvingWork(1000)` is `{ passes: 1994, calls: 11 }`, and for `n` up to 500 the passes equal `2n` minus the number of 1 bits of `n` (asserted above).

### Solution 41: Stack Limit Planner

```js
const assert = require('node:assert/strict');

function largestInputWithinStack(shape, limit) {
  if (shape === 'countdown') {
    return limit - 1; // depth is n + 1
  }
  if (shape === 'halving') {
    return 2 ** limit - 1; // depth is floor(log2 n) + 1, so n < 2^limit
  }
  if (shape === 'splitting') {
    return 2 ** (limit - 1); // depth is ceil(log2 n) + 1, so n <= 2^(limit - 1)
  }
  if (shape === 'fibonacci') {
    return limit; // depth is n
  }
  throw new RangeError('unknown shape: ' + shape);
}

// ---- Real recursions, used to test the formulas ----
function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function countdown(n, tracker) {
  enter(tracker);
  if (n > 0) {
    countdown(n - 1, tracker);
  }
  leave(tracker);
}

function halving(n, tracker) {
  enter(tracker);
  if (n > 1) {
    halving(Math.floor(n / 2), tracker);
  }
  leave(tracker);
}

function splitting(low, high, tracker) {
  enter(tracker);
  if (low < high) {
    const mid = Math.floor((low + high) / 2);
    splitting(low, mid, tracker);
    splitting(mid + 1, high, tracker);
  }
  leave(tracker);
}

function fibonacci(n, tracker) {
  enter(tracker);
  if (n >= 2) {
    fibonacci(n - 1, tracker);
    fibonacci(n - 2, tracker);
  }
  leave(tracker);
}

function peakDepthOf(shape, n) {
  const tracker = makeTracker();
  if (shape === 'countdown') {
    countdown(n, tracker);
  } else if (shape === 'halving') {
    halving(n, tracker);
  } else if (shape === 'splitting') {
    splitting(0, n - 1, tracker);
  } else {
    fibonacci(n, tracker);
  }
  return tracker.peakDepth;
}

assert.equal(largestInputWithinStack('countdown', 10), 9);
assert.equal(largestInputWithinStack('halving', 10), 1023);
assert.equal(largestInputWithinStack('splitting', 4), 8);
assert.equal(largestInputWithinStack('fibonacci', 6), 6);
assert.throws(() => largestInputWithinStack('spiral', 5), RangeError); // additional test
for (const shape of ['countdown', 'halving', 'splitting', 'fibonacci']) {
  for (let limit = 1; limit <= 12; limit += 1) {
    const best = largestInputWithinStack(shape, limit);
    assert.equal(peakDepthOf(shape, best) <= limit, true); // the answer fits
    assert.equal(peakDepthOf(shape, best + 1) > limit, true); // one more does not
  }
}
console.log('Solution 41: all tests passed');
```

**Approach:** Each shape has a peak depth that you can write as a function of `n`: a countdown needs `n + 1` frames; halving needs `floor(log2 n) + 1`; splitting `n` items needs `ceil(log2 n) + 1`; Fibonacci needs `n` frames (the left-most chain). Solving "depth `<= limit`" for `n` gives the four formulas. The halving formula shows the power of logarithms: with only 10 frames the halving recursion handles an input more than a hundred times larger than the countdown (1023 against 9), and with the real limit of about 10,000 frames it handles numbers with thousands of digits. The final loops test every formula against the real recursion for limits 1 to 12: the answer must fit and the next input must not.

**Dry run (call `largestInputWithinStack('halving', 3)`):**

| Step | Value |
|---|---|
| depth for `n` | `floor(log2 n) + 1` |
| frames allowed | 3 |
| `n = 7` | `floor(log2 7) + 1 = 2 + 1 = 3`, fits |
| `n = 8` | `floor(log2 8) + 1 = 3 + 1 = 4`, too deep |
| answer | `2^3 - 1 = 7` |

**Time complexity:** O(1) for the function. The test loop runs real recursions, which are cheap for these sizes.

**Space complexity:** O(1) auxiliary for the function.

**Edge cases:** `limit = 1` gives 0 for a countdown (a single call) and 1 for the other shapes (a single call needs no deeper chain). An unknown shape throws a `RangeError`.

**Additional test:** `largestInputWithinStack('spiral', 5)` throws a `RangeError` (asserted above).

### Solution 42: Merge-Shaped Work

```js
const assert = require('node:assert/strict');

// Provided: counts the passes by running the recursion.
function countMergeShapedWork(n) {
  let passes = 0;
  function work(size) {
    if (size <= 1) {
      return;
    }
    passes += size;
    work(Math.floor(size / 2));
    work(Math.ceil(size / 2));
  }
  work(n);
  return passes;
}

function mergeShapedWorkFormula(n) {
  let size = 1; // the next power of two that reaches n
  let levels = 0; // ceil(log2 n)
  while (size < n) {
    size *= 2;
    levels += 1;
  }
  return n * levels - (size - n);
}

assert.equal(mergeShapedWorkFormula(8), 24);
assert.equal(mergeShapedWorkFormula(5), 12);
assert.equal(mergeShapedWorkFormula(1), 0);
assert.equal(mergeShapedWorkFormula(1000), 9976); // additional test: 1000 * 10 - (1024 - 1000)
for (let n = 1; n <= 300; n += 1) {
  assert.equal(mergeShapedWorkFormula(n), countMergeShapedWork(n));
}
console.log('Solution 42: all tests passed');
```

**Approach:** When `n` is a power of two, every level of the tree has `n` units of work and there are `log2(n)` levels with work (the leaves do none here), so the total is `n * log2(n)`. For other `n`, the tree is shallower on one side: some branches reach single items one level earlier. Those missing pieces make up exactly the gap between `n` and the next power of two, `2^c`, where `c = ceil(log2 n)`. So the exact count is `n * c - (2^c - n)`. The doubling loop finds `c` and `2^c` together. The formula is checked against the counted recursion for every `n` up to 300.

**Dry run (call `mergeShapedWorkFormula(5)`):**

| Step | `size` | `levels` |
|---|---|---|
| start | 1 | 0 |
| `1 < 5`, double | 2 | 1 |
| `2 < 5`, double | 4 | 2 |
| `4 < 5`, double | 8 | 3 |
| `8 < 5` is false, stop | 8 | 3 |

Result: `5 * 3 - (8 - 5) = 12`, the same as the counted recursion.

**Time complexity:** O(log n) for the formula (the doubling loop), where `n` is the argument. The counted version is O(n log n).

**Space complexity:** O(1) auxiliary for the formula. The counted version uses O(log n) stack.

**Edge cases:** `n = 1` gives `1 * 0 - (1 - 1) = 0`. A power of two gives exactly `n * log2(n)`. A number just above a power of two (such as 5 or 9) has the biggest correction.

**Additional test:** `mergeShapedWorkFormula(1000)` is `9976` (asserted above).

### Solution 43: Uneven Split Work

```js
const assert = require('node:assert/strict');

function workUneven(n, counter) {
  if (n <= 1) {
    return;
  }
  counter.passes += n; // the loop of n passes
  const smaller = Math.max(1, Math.floor(n / 4));
  workUneven(smaller, counter);
  workUneven(n - smaller, counter);
}

function countUnevenSplitWork(n) {
  const counter = { passes: 0 };
  workUneven(n, counter);
  return counter.passes;
}

assert.equal(countUnevenSplitWork(8), 30);
assert.equal(countUnevenSplitWork(2), 2);
assert.equal(countUnevenSplitWork(1), 0);
assert.equal(countUnevenSplitWork(1024), 12827); // additional test
// Between n * log2(n) (even splits) and 2 * n * log2(n), for powers of two.
for (let k = 1; k <= 12; k += 1) {
  const n = 2 ** k;
  const work = countUnevenSplitWork(n);
  assert.equal(work >= n * k && work <= 2 * n * k, true);
}
assert.equal(countUnevenSplitWork(4096) < 2 * 4096 * 12, true);
console.log('Solution 43: all tests passed');
```

**Approach:** Each call does `n` passes and then splits `n` into `a` and `n - a`. Every level of the tree still holds at most `n` units of work, because the parts of a level always add up to at most `n`. The tree is deeper on the large side: each step multiplies the size by at most 3/4, so there are about `log` base 4/3 of `n` levels, which is about `2.4 * log2(n)`. Hence the total is `O(n log n)`, with a larger constant than the even split: for `n = 1024` it is 12,827 against 10,240 (about 1.25 times). A lopsided split (1 and `n - 1`) is another story, studied in Problem 34: the depth becomes `n` and the work quadratic. This is why a bad choice of split ruins a divide-and-conquer algorithm.

**Dry run (call `countUnevenSplitWork(8)`):**

| Call on | Passes added | `smaller` and larger part | `passes` after |
|---|---|---|---|
| 8 | 8 | 2 and 6 | 8 |
| 2 | 2 | 1 and 1 | 10 |
| 6 | 6 | 1 and 5 | 16 |
| 5 | 5 | 1 and 4 | 21 |
| 4 | 4 | 1 and 3 | 25 |
| 3 | 3 | 1 and 2 | 28 |
| 2 | 2 | 1 and 1 | 30 |

The calls on a size of 1 do nothing, so they are left out of the table. The calls happen in this order: 8, then 2 (and its two size-1 calls), then 6 with its size-1 call, then the chain 5, 4, 3, 2.

**Time complexity:** O(n log n), where `n` is the argument.

**Space complexity:** O(log n) stack space, with a depth of about `log` base 4/3 of `n` (for example, 1024 gives a depth near 25).

**Edge cases:** `n = 1` does no work. `n = 2` to `3` split into 1 and the rest, because `floor(n / 4)` is 0 and the smaller part is forced to 1.

**Additional test:** `countUnevenSplitWork(1024)` is `12827` (asserted above), which lies between `1024 * 10` and `2 * 1024 * 10`.

### Solution 44: Factorial Blow-Up Count

```js
const assert = require('node:assert/strict');

function explore(remaining, counter) {
  counter.calls += 1;
  for (let choice = 0; choice < remaining; choice += 1) {
    explore(remaining - 1, counter); // one call for each remaining choice
  }
}

function countArrangementCalls(n) {
  const counter = { calls: 0 };
  explore(n, counter);
  return counter.calls;
}

assert.equal(countArrangementCalls(0), 1);
assert.equal(countArrangementCalls(3), 16);
assert.equal(countArrangementCalls(5), 326);
assert.equal(countArrangementCalls(8), 109601); // additional test
// The calls follow C(n) = 1 + n * C(n - 1), which is floor(e * n!) for n >= 1.
let factorial = 1;
for (let n = 1; n <= 9; n += 1) {
  factorial *= n;
  assert.equal(countArrangementCalls(n), Math.floor(Math.E * factorial));
}
console.log('Solution 44: all tests passed');
```

**Approach:** A call with `remaining` items makes `remaining` further calls, each on `remaining - 1`. So `C(n) = 1 + n * C(n - 1)` with `C(0) = 1`, which gives 1, 2, 5, 16, 65, 326, ... Level by level, the tree has 1 call, then `n`, then `n * (n - 1)`, then `n * (n - 1) * (n - 2)`, and so on: the last level alone has `n!` calls. The total is `1 + n + n(n - 1) + ... + n!`, which is `floor(e * n!)`, so the time is `O(n!)`. This beats `2^n` easily: 9 items already need 986,410 calls. The stack is shallow (depth `n + 1`), so again time explodes while space does not.

**Dry run (call `countArrangementCalls(2)`):**

| Call | `remaining` | Makes | `calls` after |
|---|---|---|---|
| 1 | 2 | two calls on 1 | 1 |
| 2 | 1 | one call on 0 | 2 |
| 3 | 0 | none | 3 |
| 4 | 1 | one call on 0 | 4 |
| 5 | 0 | none | 5 |

**Time complexity:** O(n!) calls, where `n` is the argument (exactly `floor(e * n!)` for `n >= 1`).

**Space complexity:** O(n) stack space: the deepest chain has `n + 1` calls.

**Edge cases:** `n = 0` makes the root call only, since the loop runs zero times. The constraint stops at 9 because 12 would already need about 1.3 billion calls.

**Additional test:** `countArrangementCalls(8)` is `109601` (asserted above).

### Solution 45: Pruned Subset Calls

```js
const assert = require('node:assert/strict');

function decide(items, limit, index, sum, counter) {
  counter.calls += 1;
  if (index === items.length) {
    return;
  }
  decide(items, limit, index + 1, sum, counter); // skip the item
  if (sum + items[index] <= limit) {
    decide(items, limit, index + 1, sum + items[index], counter); // take the item
  }
}

function countPrunedSubsetCalls(items, limit) {
  const counter = { calls: 0 };
  decide(items, limit, 0, 0, counter);
  return counter.calls;
}

assert.equal(countPrunedSubsetCalls([3, 5, 7], 10), 13);
assert.equal(countPrunedSubsetCalls([3, 5, 7], 0), 4);
assert.equal(countPrunedSubsetCalls([3, 5, 7], 100), 15);
assert.equal(countPrunedSubsetCalls([4, 4, 4, 4], 8), 25); // additional test
for (let n = 0; n <= 10; n += 1) {
  const items = [];
  for (let k = 0; k < n; k += 1) {
    items.push(1);
  }
  // With a huge limit nothing is pruned: 2^(n+1) - 1 calls. With limit 0: a chain of n + 1 calls.
  assert.equal(countPrunedSubsetCalls(items, 1000), 2 ** (n + 1) - 1);
  assert.equal(countPrunedSubsetCalls(items, 0), n + 1);
}
console.log('Solution 45: all tests passed');
```

**Approach:** Without pruning, every item has two branches, so the tree is complete: `T(n) = 2T(n - 1) + 1`, which is `2^(n + 1) - 1` calls. Pruning removes the take branch when the sum would pass `limit`, and cutting a branch removes its whole subtree. With `limit = 0` (and positive items) nothing can be taken, and the tree is a chain of `n + 1` calls. The cost is therefore **between `n + 1` and `2^(n + 1) - 1`** and depends on the data. Pruning helps in practice, but the worst case (a limit large enough that nothing is cut) is unchanged: `O(2^n)`. The stack depth is `n + 1` in all cases.

**Dry run (call `countPrunedSubsetCalls([3, 5, 7], 10)`):**

| Position (`index`, `sum`) | Skip branch | Take branch |
|---|---|---|
| root (0, 0) | (1, 0) | take 3: (1, 3) |
| (1, 0) | (2, 0) | take 5: (2, 5) |
| (1, 3) | (2, 3) | take 5: (2, 8) |
| (2, 0) | (3, 0) | take 7: (3, 7) |
| (2, 5) | (3, 5) | 12 > 10, cut |
| (2, 3) | (3, 3) | take 7: (3, 10) |
| (2, 8) | (3, 8) | 15 > 10, cut |

The calls are: root 1, index 1: 2, index 2: 4, index 3: 6 (the leaves (3, 0), (3, 7), (3, 5), (3, 3), (3, 10), (3, 8)). Total `1 + 2 + 4 + 6 = 13`.

**Time complexity:** O(2^n) in the worst case, where `n` is `items.length`. O(n) in the best case.

**Space complexity:** O(n) stack space (depth `n + 1`), plus the counter.

**Edge cases:** An empty array makes 1 call. A limit of 0 with positive items makes `n + 1` calls. A limit at least the sum of all items prunes nothing.

**Additional test:** `countPrunedSubsetCalls([4, 4, 4, 4], 8)` is `25` (asserted above): at most two items fit, so some of the 31 calls of the full tree are cut.

### Solution 46: Pascal Recursion Calls

```js
const assert = require('node:assert/strict');

function choose(n, k, counter) {
  counter.calls += 1;
  if (k === 0 || k === n) {
    return 1; // a leaf contributes exactly 1 to the answer
  }
  return choose(n - 1, k - 1, counter) + choose(n - 1, k, counter);
}

function countPascalCalls(n, k) {
  const counter = { calls: 0 };
  const value = choose(n, k, counter);
  return { value, calls: counter.calls };
}

assert.deepEqual(countPascalCalls(4, 2), { value: 6, calls: 11 });
assert.deepEqual(countPascalCalls(5, 0), { value: 1, calls: 1 });
assert.deepEqual(countPascalCalls(10, 5), { value: 252, calls: 503 });
assert.deepEqual(countPascalCalls(20, 10), { value: 184756, calls: 369511 }); // additional test
for (let n = 0; n <= 14; n += 1) {
  for (let k = 0; k <= n; k += 1) {
    const result = countPascalCalls(n, k);
    assert.equal(result.calls, 2 * result.value - 1); // leaves = value, internal calls = leaves - 1
  }
}
console.log('Solution 46: all tests passed');
```

**Approach:** The only calls that return a number are the leaves, and each returns 1, so the answer `choose(n, k)` equals the number of leaves. Every other call has exactly two children. In such a tree the internal calls are one fewer than the leaves, so the total is `2 * value - 1`. The recursion therefore takes time proportional to the **answer**. The central value `choose(n, n / 2)` is about `2^n / sqrt(n)`, so the recursion is exponential for middle values of `k`: for `(22, 11)` it makes more than a million calls to add up 705,432. The same value is recomputed again and again in different branches, which later topics fix with caching. The stack is only `n + 1` frames deep.

**Dry run (call `countPascalCalls(4, 2)`):**

| Level | Calls on this level | Leaves among them |
|---|---|---|
| 0 | `(4, 2)` | 0 |
| 1 | `(3, 1)`, `(3, 2)` | 0 |
| 2 | `(2, 0)`, `(2, 1)`, `(2, 1)`, `(2, 2)` | 2 (`(2, 0)` and `(2, 2)`) |
| 3 | `(1, 0)`, `(1, 1)` under each `(2, 1)` | 4 |

Calls: `1 + 2 + 4 + 4 = 11`. Leaves: `2 + 4 = 6`, which is the value.

**Time complexity:** O(choose(n, k)) calls, which is exponential in `n` for `k` near `n / 2`.

**Space complexity:** O(n) stack space (the depth is at most `n + 1`).

**Edge cases:** `k = 0` or `k = n` is one call. The values `(n, 1)` and `(n, n - 1)` make `2n - 1` calls, so the recursion is cheap at the two ends of each row.

**Additional test:** `countPascalCalls(20, 10)` is `{ value: 184756, calls: 369511 }`, and `calls = 2 * value - 1` for every `n` up to 14 (asserted above).

### Solution 47: Work Grows With Depth

```js
const assert = require('node:assert/strict');

function go(depth, levels, counter) {
  counter.calls += 1;
  if (depth === levels) {
    return;
  }
  for (let i = 0; i < depth; i += 1) {
    counter.passes += 1; // a loop of `depth` passes in this call
  }
  go(depth + 1, levels, counter);
  go(depth + 1, levels, counter);
}

function countDepthWeightedWork(levels) {
  const counter = { calls: 0, passes: 0 };
  go(0, levels, counter);
  return { calls: counter.calls, passes: counter.passes };
}

assert.deepEqual(countDepthWeightedWork(3), { calls: 15, passes: 10 });
assert.deepEqual(countDepthWeightedWork(0), { calls: 1, passes: 0 });
assert.deepEqual(countDepthWeightedWork(10), { calls: 2047, passes: 8194 });
assert.deepEqual(countDepthWeightedWork(1), { calls: 3, passes: 0 });
for (let levels = 1; levels <= 14; levels += 1) {
  // additional test: closed forms 2^(levels+1) - 1 calls and (levels - 2) * 2^levels + 2 passes
  assert.deepEqual(countDepthWeightedWork(levels), {
    calls: 2 ** (levels + 1) - 1,
    passes: (levels - 2) * 2 ** levels + 2,
  });
}
console.log('Solution 47: all tests passed');
```

**Approach:** Level `d` has `2^d` calls, each making `d` passes, so the passes are `0 * 1 + 1 * 2 + 2 * 4 + ... + (levels - 1) * 2^(levels - 1)`, which equals `(levels - 2) * 2^levels + 2`. The calls total `N = 2^(levels + 1) - 1`. Since `levels` is about `log2(N)`, the passes are about `(N / 2) * log2(N)`: the cost is `O(N log N)` in the **number of calls**, and `O(levels * 2^levels)` in the number of levels. Compare with Problem 29: there the work per call was `n - d` (about `n` for most of the tree), and the passes stayed proportional to the calls. When work per call grows with depth, an extra logarithmic factor appears. The stack is only `levels + 1` frames deep.

**Dry run (call `countDepthWeightedWork(3)`):**

| `depth` | Calls | Passes per call | Passes on the level |
|---|---|---|---|
| 0 | 1 | 0 | 0 |
| 1 | 2 | 1 | 2 |
| 2 | 4 | 2 | 8 |
| 3 | 8 (base case) | 0 | 0 |

The totals are 15 calls and 10 passes.

**Time complexity:** O(levels * 2^levels), which is O(N log N) for `N` calls.

**Space complexity:** O(levels) stack space (depth `levels + 1`).

**Edge cases:** `levels = 0` is one call and no passes. `levels = 1` makes 3 calls but no passes, because the calls at depth 0 loop 0 times and the calls at depth 1 are base cases. The closed form for passes needs `levels >= 1`.

**Additional test:** For every `levels` from 1 to 14 the result matches `{ calls: 2^(levels+1) - 1, passes: (levels - 2) * 2^levels + 2 }` (asserted above).

### Solution 48: Sieve Against Trial Division

```js
const assert = require('node:assert/strict');

function compareSieveAndTrial(limit) {
  // Trial division: try d = 2, 3, ... while d * d <= k, and stop at the first divisor.
  let trialPasses = 0;
  let trialPrimes = 0;
  for (let k = 2; k <= limit; k += 1) {
    let foundDivisor = false;
    for (let d = 2; d * d <= k && !foundDivisor; d += 1) {
      trialPasses += 1;
      if (k % d === 0) {
        foundDivisor = true;
      }
    }
    if (!foundDivisor) {
      trialPrimes += 1;
    }
  }

  // Sieve of Eratosthenes: cross out the multiples of every prime p up to sqrt(limit).
  const isPrime = [];
  for (let value = 0; value <= limit; value += 1) {
    isPrime.push(true);
  }
  let sieveMarks = 0;
  for (let p = 2; p * p <= limit; p += 1) {
    if (isPrime[p]) {
      for (let multiple = p * p; multiple <= limit; multiple += p) {
        isPrime[multiple] = false;
        sieveMarks += 1;
      }
    }
  }
  let sievePrimes = 0;
  for (let value = 2; value <= limit; value += 1) {
    if (isPrime[value]) {
      sievePrimes += 1;
    }
  }

  assert.equal(sievePrimes, trialPrimes); // both methods must find the same primes
  return { primes: sievePrimes, sieveMarks, trialPasses };
}

assert.deepEqual(compareSieveAndTrial(30), { primes: 10, sieveMarks: 24, trialPasses: 45 });
assert.deepEqual(compareSieveAndTrial(100), { primes: 25, sieveMarks: 104, trialPasses: 236 });
assert.deepEqual(compareSieveAndTrial(1), { primes: 0, sieveMarks: 0, trialPasses: 0 });
assert.deepEqual(compareSieveAndTrial(10000), { primes: 1229, sieveMarks: 16981, trialPasses: 117527 }); // additional test
// Growth: from 1000 to 10000 the sieve work grows about 12 times and trial division about 22 times.
const small = compareSieveAndTrial(1000);
const big = compareSieveAndTrial(10000);
assert.equal(big.sieveMarks / small.sieveMarks < 13, true);
assert.equal(big.trialPasses / small.trialPasses > 20, true);
console.log('Solution 48: all tests passed');
```

**Approach:** Both methods get their own counter, and the function checks that they find the same number of primes, so the comparison is fair. Trial division repeats a loop of up to `sqrt(k)` passes for every `k`, so its work is about `n * sqrt(n)` divided by a logarithmic factor (composites stop early). The sieve crosses out each multiple once per prime that divides it. The sum of `n / p` over the primes `p` is about `n log log n`, a function that grows so slowly that it barely differs from linear. Counting shows the gap clearly: for `limit = 10000` trial division makes 117,527 passes against the sieve's 16,981 marks.

**Dry run (call `compareSieveAndTrial(30)`, sieve part):**

| `p` | `isPrime[p]`? | Multiples marked (from `p * p`) | `sieveMarks` after |
|---|---|---|---|
| 2 | yes | 4, 6, 8, ..., 30 (14 marks) | 14 |
| 3 | yes | 9, 12, 15, 18, 21, 24, 27, 30 (8 marks) | 22 |
| 4 | no, already crossed out | none | 22 |
| 5 | yes | 25, 30 (2 marks) | 24 |
| 6 | the loop ends: `36 > 30` | | 24 |

The unmarked numbers from 2 to 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29: ten primes. The trial-division count for the same limit is 45.

**Time complexity:** O(n sqrt(n)) for the trial division part and O(n log log n) for the sieve part, where `n` is `limit`.

**Space complexity:** O(n) auxiliary for the sieve's flag list. Trial division uses O(1).

**Edge cases:** `limit` below 2 has no primes and no passes. The sieve marks a number several times if it has several prime factors, which is counted.

**Additional test:** `compareSieveAndTrial(10000)` is `{ primes: 1229, sieveMarks: 16981, trialPasses: 117527 }`, and the growth ratios from 1000 to 10000 are below 13 for the sieve and above 20 for trial division (asserted above).

### Solution 49: Loops Inside Recursion

```js
const assert = require('node:assert/strict');

function mystery(n, counter) {
  if (n <= 1) {
    return;
  }
  for (let i = 1; i <= n; i += 1) {
    for (let j = 1; j < i; j *= 2) {
      counter.passes += 1; // about log2(i) passes for each i
    }
  }
  mystery(Math.floor(n / 2), counter);
}

function countLoopsInsideRecursion(n) {
  const counter = { passes: 0 };
  mystery(n, counter);
  return counter.passes;
}

function ceilLog2(value) {
  let size = 1;
  let levels = 0;
  while (size < value) {
    size *= 2;
    levels += 1;
  }
  return levels;
}

assert.equal(countLoopsInsideRecursion(8), 23);
assert.equal(countLoopsInsideRecursion(2), 1);
assert.equal(countLoopsInsideRecursion(1), 0);
assert.equal(countLoopsInsideRecursion(1000), 15954); // additional test
// The class is O(n log n): the count stays below 2 * n * ceil(log2 n).
for (let n = 2; n <= 2000; n += 1) {
  assert.equal(countLoopsInsideRecursion(n) <= 2 * n * ceilLog2(n), true);
}
console.log('Solution 49: all tests passed');
```

**Approach:** First cost one call, ignoring the recursion. The inner loop doubles `j` from 1 while `j < i`, so it makes `ceil(log2(i))` passes for each `i`, and the outer loop adds these for `i = 1` to `n`: about `n log2(n)` passes (exactly `n * c - 2^c + 1`, where `c = ceil(log2(n))`). Then the recursion halves `n`, so the whole cost obeys `T(n) = T(n / 2) + n log n`. The terms are about `n log n`, `(n/2) log(n/2)`, `(n/4) log(n/4)`, ..., and they shrink geometrically, so their sum is less than twice the first one: `O(n log n)`. The check at the bottom confirms the bound `2 * n * ceil(log2 n)` for every `n` from 2 to 2000.

**Dry run (call `countLoopsInsideRecursion(4)`):**

| Call | `i` | inner `j` values | passes | `passes` after |
|---|---|---|---|---|
| `mystery(4)` | 1 | none (`1 < 1` is false) | 0 | 0 |
| | 2 | 1 | 1 | 1 |
| | 3 | 1, 2 | 2 | 3 |
| | 4 | 1, 2 | 2 | 5 |
| `mystery(2)` | 1 | none | 0 | 5 |
| | 2 | 1 | 1 | 6 |
| `mystery(1)` | | returns at once | 0 | 6 |

**Time complexity:** O(n log n), where `n` is the argument.

**Space complexity:** O(log n) stack space: the recursion halves `n`, so the depth is `floor(log2(n)) + 1`.

**Edge cases:** `n = 1` (and 0) returns at once. `n = 2` makes a single pass, from `i = 2`.

**Additional test:** `countLoopsInsideRecursion(1000)` is `15954`, and the count is at most `2 * n * ceil(log2 n)` for every `n` from 2 to 2000 (asserted above).

### Solution 50: Counting Up in Binary

```js
const assert = require('node:assert/strict');

function countBinaryCounterFlips(increments) {
  const bits = []; // bits[0] is the least significant bit
  let totalFlips = 0;
  let mostExpensive = 0;
  for (let step = 0; step < increments; step += 1) {
    let position = 0;
    let cost = 0;
    while (position < bits.length && bits[position] === 1) {
      bits[position] = 0; // a carry turns a 1 into a 0
      cost += 1;
      position += 1;
    }
    bits[position] = 1; // sets the first 0 bit, or adds a new bit at the end
    cost += 1;
    totalFlips += cost;
    if (cost > mostExpensive) {
      mostExpensive = cost;
    }
  }
  return { totalFlips, mostExpensive };
}

assert.deepEqual(countBinaryCounterFlips(8), { totalFlips: 15, mostExpensive: 4 });
assert.deepEqual(countBinaryCounterFlips(1), { totalFlips: 1, mostExpensive: 1 });
assert.deepEqual(countBinaryCounterFlips(0), { totalFlips: 0, mostExpensive: 0 });
assert.deepEqual(countBinaryCounterFlips(1000), { totalFlips: 1994, mostExpensive: 10 }); // additional test
// Total flips = 2n - (number of 1 bits of n), always below 2n.
for (let n = 1; n <= 1000; n += 1) {
  let ones = 0;
  for (let remaining = n; remaining > 0; remaining = Math.floor(remaining / 2)) {
    ones += remaining % 2;
  }
  assert.equal(countBinaryCounterFlips(n).totalFlips, 2 * n - ones);
}
console.log('Solution 50: all tests passed');
```

**Approach:** The `while` loop sits inside the `for` loop, and one increment can run it up to `log2(n)` times, so a quick reading says `O(n log n)`. But look at the whole run. Bit 0 changes on every increment, bit 1 on every second one, bit 2 on every fourth, and so on, so across `n` increments bit `k` flips about `n / 2^k` times. The sum is `n + n/2 + n/4 + ... `, less than `2n`. The exact total is `2n` minus the number of 1 bits of `n`. So `n` increments cost `O(n)` flips in all, which is constant on average per increment, even though a single one can cost `log2(n) + 1`. This is the **amortized** view: the expensive increments are rare, and they are paid for by the many cheap ones.

**Dry run (call `countBinaryCounterFlips(3)`):**

| Step | `bits` before | Flips this increment | `bits` after | `totalFlips` |
|---|---|---|---|---|
| 1 | [] | set bit 0 (1) | [1] | 1 |
| 2 | [1] | bit 0 to 0 (1), new bit 1 (1) | [0, 1] | 3 |
| 3 | [0, 1] | bit 0 to 1 (1) | [1, 1] | 4 |

`4 = 2 * 3 - 2`, since 3 has two 1 bits. `mostExpensive` is 2.

**Time complexity:** O(n) in total for `n = increments`, which is O(1) amortized per increment. A single increment is O(log n) in the worst case.

**Space complexity:** O(log n) auxiliary for the `bits` array (it holds about `log2(n) + 1` bits).

**Edge cases:** Zero increments return zeros. A power of two as the last count makes the last increment the most expensive one (for example 8 flips four bits).

**Additional test:** `countBinaryCounterFlips(1000)` is `{ totalFlips: 1994, mostExpensive: 10 }`, and for every `n` from 1 to 1000 the total is `2n` minus the number of 1 bits of `n` (asserted above).
