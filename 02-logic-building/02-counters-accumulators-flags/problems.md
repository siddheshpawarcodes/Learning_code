# Counters, Accumulators, Flags and State Variables: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 1**
> **Prerequisites:** [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Name the **kind** of each state variable (counter, accumulator, flag, best so far, previous, streak, state) and give it a correct **start value**.
- Count, add up and multiply with accumulators, and say what each returns for an **empty** input.
- Use **"any"** and **"all"** flags, and switches that flip, without overwriting the evidence.
- Track the **highest, lowest and closest** value, together with its position, without a wrong start value.
- Compare each item with the **previous** one, and keep a **current streak** and a **best streak**.
- Compute **running averages** from a total and a count, with the empty case guarded.
- Write small **state machines** with a few named modes and a rules table.
- **Reset** group state when a group ends and handle the last open group.
- Draw a **trace table with one column per state variable**, and use it to find bugs.
- Solve classic one-pass problems (best stretch, majority vote) by choosing the right state variables.

## The concept in brief

A loop sees one item per trip, so to answer a question about the whole list it must **remember** something between trips. A variable that carries a remembered fact from trip to trip is a **state variable**: it is created **before** the loop with a start value that means "nothing seen yet", updated **inside** the loop, and read **after** it. The common kinds are the counter, the accumulator, the flag, the best-so-far, the previous value, the streak and the named state. The [lesson](./lesson.md) explains each one from the beginning.

## Syntax and important rules

```text
let count = 0;          count = count + 1;          counter
let total = 0;          total = total + item;       accumulator (product starts at 1, text at '')
let found = false;      found = true;               "any" flag (an "all" flag starts true)
let highest = items[0]; if (item > highest) {...}   best so far (start from the first item)
let previous = items[0];  ...  previous = item;     previous (update it LAST, loop from position 1)
streak++ while it continues, streak = 0 when broken, then compare with best after EVERY trip
let state = 'locked';   if (state === 'locked') { if (event === 'coin') {...} }
```

**Start values** decide the answer for an empty input: sum `0`, product `1`, "any" `false`, "all" `true`. **Resets:** use a group's value first, then reset it, and handle the last open group after the loop.

**Trace tables.** In the solutions there is **one column per state variable**, one row for the start and one row per trip, showing the values **after** the body ran. Draw the same table on paper before you code.

**The practice template.** Every problem gives a function with a `TODO` body. Put `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example. For arrays and objects use `assert.deepEqual(call, expected);`, because `equal` compares identity, not contents. Use plain loops with `if`: the point is to practise the state variable, so avoid `reduce`, `filter` and `Math.max(...list)`.

## Worked examples

### Worked Example 1: Days Above Average

**Restate the task.** Write `daysAboveAverage(temperatures)` so that it returns how many days were **strictly warmer** than the average of all the days. For no days at all it returns 0.

**Inputs and output.** Input: an array of numbers (0 or more). Output: a count.

**Solve it by hand first.** For `[20, 25, 30, 25]` the total is 100 over 4 days, so the average is 25. Only 30 is above 25, so the answer is 1. Notice that we cannot decide whether a day is above average **until the average is known**, and the average needs every day. So one loop is not enough: a first loop builds `total`, and a second loop counts.

**Plan in pseudocode.**

```text
if there are no days: return 0
total = 0
for each temperature: total = total + temperature
average = total / number of days
warmerDays = 0
for each temperature: if temperature > average: warmerDays = warmerDays + 1
return warmerDays
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function daysAboveAverage(temperatures) {
  if (temperatures.length === 0) {
    return 0;
  }
  let total = 0;
  for (const temperature of temperatures) {
    total = total + temperature;
  }
  const average = total / temperatures.length;
  let warmerDays = 0;
  for (const temperature of temperatures) {
    if (temperature > average) {
      warmerDays = warmerDays + 1;
    }
  }
  return warmerDays;
}

assert.equal(daysAboveAverage([20, 25, 30, 25]), 1);
assert.equal(daysAboveAverage([]), 0);
assert.equal(daysAboveAverage([10, 10]), 0);
assert.equal(daysAboveAverage([2, 4, 9]), 1);
console.log('daysAboveAverage([20, 25, 30, 25]) is', daysAboveAverage([20, 25, 30, 25]));
```

```output
daysAboveAverage([20, 25, 30, 25]) is 1
```

**Trace of `daysAboveAverage([20, 25, 30, 25])`.** First loop (`total`), then `average = 100 / 4 = 25`, then second loop (`warmerDays`):

| Pass | Trip | `temperature` | `total` | `temperature > 25`? | `warmerDays` |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 20 | | |
| 1 | 2 | 25 | 45 | | |
| 1 | 3 | 30 | 75 | | |
| 1 | 4 | 25 | 100 | | |
| 2 | 1 | 20 | | no | 0 |
| 2 | 2 | 25 | | no | 0 |
| 2 | 3 | 30 | | yes | 1 |
| 2 | 4 | 25 | | no | 1 |

**Why this shape?** A state variable can only use what has been seen so far. When the question needs a fact about the **whole** list (the average), build it in one loop and use it in the next.

### Worked Example 2: Elevator Range

**Restate the task.** A lift starts at floor 0. Each number in `moves` changes the floor: positive goes up, negative goes down. Write `floorRange(moves)` so that it returns `{ lowest, highest }`, the lowest and highest floors the lift has stood on, including floor 0 at the start.

**Inputs and output.** Input: an array of whole numbers. Output: an object with two numbers.

**Solve it by hand first.** For `[3, -5, 4]` the lift visits 0, 3, -2, 2. The lowest is -2 and the highest is 3. Three things change: the current `floor` (an accumulator), `lowest` and `highest` (two best-so-far boxes). **Start values:** the lift really stands on floor 0 before any move, so 0 is a genuine candidate, and all three boxes start at 0. That is why, unlike the winter temperatures in the lesson, a start of 0 is correct here. For no moves the answer is `{ lowest: 0, highest: 0 }`.

**Plan in pseudocode.**

```text
floor = 0, lowest = 0, highest = 0
for each move:
    floor = floor + move
    if floor < lowest: lowest = floor
    if floor > highest: highest = floor
return the two numbers
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function floorRange(moves) {
  let floor = 0;
  let lowest = 0;
  let highest = 0;
  for (const move of moves) {
    floor = floor + move;
    if (floor < lowest) {
      lowest = floor;
    }
    if (floor > highest) {
      highest = floor;
    }
  }
  return { lowest: lowest, highest: highest };
}

assert.deepEqual(floorRange([3, -5, 4]), { lowest: -2, highest: 3 });
assert.deepEqual(floorRange([]), { lowest: 0, highest: 0 });
assert.deepEqual(floorRange([-1, -1]), { lowest: -2, highest: 0 });
console.log('floorRange([3, -5, 4]) is', floorRange([3, -5, 4]));
```

```output
floorRange([3, -5, 4]) is { lowest: -2, highest: 3 }
```

**Trace of `floorRange([3, -5, 4])`.**

| Trip | `move` | `floor` | `lowest` | `highest` |
|---|---|---|---|---|
| start | | 0 | 0 | 0 |
| 1 | 3 | 3 | 0 | 3 |
| 2 | -5 | -2 | -2 | 3 |
| 3 | 4 | 2 | -2 | 3 |

**Testing habit to copy.** The tests include the empty list (the start values are the answer) and a list that only goes down (`highest` must stay at its start value 0, which the lift really visited).

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D5 and G.
2. **Do the problems in order.** Problems 01 to 10 each practise one state variable. Later problems combine them.
3. **For every problem:**
   - Before any code, answer the five questions in section D5 of the lesson: what must I remember, what kind is it, what does it start as, when does it reset, what does an empty input give?
   - Work the example by hand with a trace table that has one column per state variable.
   - Copy the starter code into a new file, add the `assert` line at the top and one assertion per example, then write the code and run `node problem-01.js`.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution and compare the trace tables.
4. **Problems 15 and 16 start with faulty code.** It is safe to run (no endless loops). Find the bug before you fix it.
5. **Tests.** Include the empty input and the one-item input whenever the constraints allow them, because start values are decided there.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Count Above the Limit | Beginner | a counter that goes up only when a condition holds |
| 2 | Bill Total | Beginner | a sum accumulator starting at 0 |
| 3 | Multiply Them All | Beginner | a product accumulator starting at 1 |
| 4 | Any Negative Number | Beginner | an "any" flag starting `false` |
| 5 | Everyone Passing | Beginner | an "all" flag starting `true` |
| 6 | Highest Score | Beginner | best so far, started from the first item |
| 7 | Average Mark | Beginner | a total and a count together, empty case guarded |
| 8 | Running Totals | Beginner | an accumulator saved after every trip |
| 9 | Make Initials | Beginner | a text accumulator |
| 10 | League Points | Beginner | adding different amounts by case |
| 11 | Count the Rises | Beginner | comparing with the previous item |
| 12 | Is It Sorted | Beginner | an "all" flag combined with a previous value |
| 13 | Smallest and Largest Together | Beginner | two best-so-far boxes in one pass |
| 14 | Position of the Highest | Beginner | a best value and its position in step |
| 15 | Fix the Starting Value | Beginner | a start value that wins by itself |
| 16 | Fix the Early Verdict | Beginner | answering before every item is seen |
| 17 | Correct Before the First Mistake | Beginner | a counter that stops at the first failure |
| 18 | Average of the Valid Readings | Beginner | skipping bad items while counting and adding |
| 19 | Neighbour Differences | Beginner | previous and current building a list |
| 20 | Traffic Light After N Ticks | Beginner | a state that moves through a cycle |
| 21 | Join With Commas | Basic | a first-item flag that removes a leading separator |
| 22 | Closest to the Target | Basic | best so far measured by a distance |
| 23 | Smallest Positive | Basic | `null` as "no answer yet" |
| 24 | Running Averages | Basic | a total and a count divided on every trip |
| 25 | Longest Streak of Goal Days | Basic | current streak, best streak and reset |
| 26 | Streak Ending Today | Basic | reporting the current streak, not the best |
| 27 | Purchases Within Budget | Basic | an accumulator and a counter with an early stop |
| 28 | Alternating Sum | Basic | a switch that flips the sign |
| 29 | Peak Occupancy | Basic | a current count and its best so far |
| 30 | Volume Control | Basic | a counter held between a minimum and a maximum |
| 31 | Heat Then Cold | Intermediate | a flag that switches on a later check |
| 32 | Squeeze the Repeats | Intermediate | the previous character and a text accumulator |
| 33 | Second Largest | Intermediate | two best-so-far boxes and the order of updates |
| 34 | Count the Records | Intermediate | a counter driven by a best so far |
| 35 | Busiest Day | Intermediate | resetting when a group changes, and the last group |
| 36 | Boxes Needed | Intermediate | a load that resets when a new box starts |
| 37 | Debounce the Button | Intermediate | remembering the last accepted event |
| 38 | Login Lock | Intermediate | a mode, a failure counter and a reset |
| 39 | Inside the Quotes | Intermediate | a two-state machine as a switch |
| 40 | Trimmed Average | Intermediate | four state variables in one pass |
| 41 | Alert Cooldown | Medium | a countdown timer as state |
| 42 | Direction Changes | Medium | remembering the last direction, ignoring flat steps |
| 43 | Compress Runs | Medium | a run character, a run length and the final run |
| 44 | Maximum Ascending Sum | Medium | a running sum that resets when the order breaks |
| 45 | Minimum Start Value | Medium | the lowest point of a running total |
| 46 | Mountain Array | Medium | a three-state machine |
| 47 | Longest Ones After One Flip | Medium | two run lengths either side of a zero |
| 48 | Best Stretch | Medium | an accumulator that resets when it hurts |
| 49 | Majority Vote | Medium | a candidate and a counter that cancels |
| 50 | Account Summary | Medium | four state variables working together |

## Problems

### Problem 01: Count Above the Limit

- **Difficulty:** Beginner
- **Concepts:** counter, `if` inside a loop, `for...of`
- **Problem description:** A speed camera records the speed of every car that passes. Write `countAboveLimit` so that it returns how many readings are **strictly above** the speed limit. This is the plainest state variable there is: a counter called `count` that is created at `0` **before** the loop and goes up by 1 only on the trips where the reading is too high.
- **Input:** `readings`, an array of numbers; `limit`, a number.
- **Output:** the number of readings greater than `limit`, as a whole number.
- **Constraints:** `0 <= readings.length <= 1000`. A reading equal to the limit is not above it.
- **Example:**

  ```text
  Input:  countAboveLimit([3, 8, 5, 9], 5)
  Output: 2
  Input:  countAboveLimit([5, 5], 5)
  Output: 0
  Input:  countAboveLimit([], 5)
  Output: 0
  ```

- **Explanation:** In `[3, 8, 5, 9]` only 8 and 9 are above 5. The 3 is below, and the 5 is equal to the limit, which does not count. With no readings the loop never runs and the counter keeps its start value 0.
- **Hints:**
  - **Hint 1:** What should the counter hold before any reading has been looked at?
  - **Hint 2:** Add 1 only **inside** an `if` that asks whether this reading is above the limit.
  - **Hint 3:** `count = 0`; for each reading: if `reading > limit` then `count = count + 1`; return `count` after the loop.
- **Starter code:**

  ```js
  function countAboveLimit(readings, limit) {
    // TODO: count the readings that are strictly above limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Bill Total

- **Difficulty:** Beginner
- **Concepts:** accumulator, start value 0, `for...of`
- **Problem description:** A cafe prints the bill by adding up the prices of everything ordered. Write `billTotal` so that it returns the sum of all the prices. The accumulator `total` must be created **before** the loop and start at 0, the value that changes nothing when you add to it. An order with no items has a total of 0.
- **Input:** `prices`, an array of numbers.
- **Output:** the sum of the prices.
- **Constraints:** `0 <= prices.length <= 1000`. Prices are numbers, possibly with decimals such as `4.5`.
- **Example:**

  ```text
  Input:  billTotal([4.5, 2, 3.5])
  Output: 10
  Input:  billTotal([])
  Output: 0
  ```

- **Explanation:** The total grows 4.5, then 6.5, then 10. For an empty order the start value is the answer.
- **Hints:**
  - **Hint 1:** What is the total of an order with nothing on it?
  - **Hint 2:** Each trip reads the old total, adds the price, and stores the result back in the same box.
  - **Hint 3:** `total = 0`; for each price: `total = total + price`; return `total`.
- **Starter code:**

  ```js
  function billTotal(prices) {
    // TODO: add up all the prices and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Multiply Them All

- **Difficulty:** Beginner
- **Concepts:** accumulator, start value 1
- **Problem description:** A recipe scales every ingredient by a list of factors, and the total scaling is all the factors multiplied together. Write `multiplyAll` so that it returns the product of every number in the list. Think carefully about the start value: a product that starts at `0` stays `0` for ever. The product of an empty list is `1`, because multiplying by nothing changes nothing.
- **Input:** `factors`, an array of numbers.
- **Output:** the product of all the numbers.
- **Constraints:** `0 <= factors.length <= 10`, and every factor is a whole number from `-10` to `10`.
- **Example:**

  ```text
  Input:  multiplyAll([2, 3, 4])
  Output: 24
  Input:  multiplyAll([])
  Output: 1
  Input:  multiplyAll([5, 0, 7])
  Output: 0
  ```

- **Explanation:** `2 * 3 * 4` is 24. For `[5, 0, 7]` the 0 makes the whole product 0, which is correct. The empty list returns the start value 1.
- **Hints:**
  - **Hint 1:** Which number can you multiply by and leave any value unchanged?
  - **Hint 2:** Start the accumulator at that number and multiply it by each factor in turn.
  - **Hint 3:** `product = 1`; for each factor: `product = product * factor`; return `product`.
- **Starter code:**

  ```js
  function multiplyAll(factors) {
    // TODO: return the product of all the numbers (1 for an empty list)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Any Negative Number

- **Difficulty:** Beginner
- **Concepts:** "any" flag, start value `false`
- **Problem description:** A bank checks a list of account changes for a withdrawal. Write `hasNegative` so that it returns `true` when **at least one** number is below zero, and `false` otherwise. Use an "any" flag: a box called `foundNegative` that starts `false` ("no evidence yet"), becomes `true` when a negative number appears, and is **never** set back. Zero is not negative.
- **Input:** `numbers`, an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  hasNegative([4, -1, 7])
  Output: true
  Input:  hasNegative([4, 0, 7])
  Output: false
  Input:  hasNegative([])
  Output: false
  ```

- **Explanation:** In `[4, -1, 7]` the `-1` flips the flag. `[4, 0, 7]` has no number below zero. An empty list has no evidence, so the start value `false` is the answer.
- **Hints:**
  - **Hint 1:** What should the flag say before you have looked at anything?
  - **Hint 2:** Switch the flag **inside** an `if` that tests for a negative number, and do not write an `else` that switches it back.
  - **Hint 3:** `foundNegative = false`; for each number: if `number < 0` then `foundNegative = true`; return `foundNegative`.
- **Starter code:**

  ```js
  function hasNegative(numbers) {
    // TODO: use a flag that starts false and becomes true when a negative number appears
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Everyone Passing

- **Difficulty:** Beginner
- **Concepts:** "all" flag, start value `true`
- **Problem description:** A teacher wants to know whether the **whole class** passed. Write `allPassing` so that it returns `true` only when **every** score is at least `passMark`. This is the mirror image of Problem 04: an "all" flag starts `true` ("no failure seen yet"), becomes `false` when a failing score appears, and is **never** set back to `true`. An empty class has no failures, so the answer for an empty list is `true`.
- **Input:** `scores`, an array of numbers; `passMark`, the lowest passing score.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= scores.length <= 1000`. A score equal to `passMark` passes.
- **Example:**

  ```text
  Input:  allPassing([60, 75, 90], 50)
  Output: true
  Input:  allPassing([60, 40, 90], 50)
  Output: false
  Input:  allPassing([], 50)
  Output: true
  ```

- **Explanation:** In the second call the 40 is below 50, so one failure is enough to make the answer `false`. The empty list has nothing that can fail, so `true` stays.
- **Hints:**
  - **Hint 1:** What does the flag say before any score has been checked?
  - **Hint 2:** Which kind of score changes the flag, a passing one or a failing one?
  - **Hint 3:** `allPass = true`; for each score: if `score < passMark` then `allPass = false`; return `allPass`.
- **Starter code:**

  ```js
  function allPassing(scores, passMark) {
    // TODO: use a flag that starts true and becomes false when a score is below passMark
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Highest Score

- **Difficulty:** Beginner
- **Concepts:** best so far, start from the first item, index loop
- **Problem description:** Write `highestScore` so that it returns the highest score in a list. Keep a box `highest` and replace it whenever a score beats it. The important decision is the **start value**: do not start at `0`, because a list of negative scores would then wrongly return `0`. Start from the **first** score, which is a real candidate, and visit the rest.
- **Input:** `scores`, an array of numbers.
- **Output:** the largest number in the array.
- **Constraints:** `1 <= scores.length <= 1000`, so there is always a first score. Scores may be negative.
- **Example:**

  ```text
  Input:  highestScore([12, 40, 7])
  Output: 40
  Input:  highestScore([-5, -2, -9])
  Output: -2
  Input:  highestScore([7])
  Output: 7
  ```

- **Explanation:** For `[12, 40, 7]` the box starts as 12, becomes 40 when 40 beats it, and 7 does not beat 40. For `[-5, -2, -9]` the answer is -2, which a start value of `0` could never produce.
- **Hints:**
  - **Hint 1:** Which score is certain to be a good first candidate?
  - **Hint 2:** Because the first score is already the candidate, the loop can begin at position 1.
  - **Hint 3:** `highest = scores[0]`; for `index` from 1 to the end: if `scores[index] > highest` then `highest = scores[index]`; return `highest`.
- **Starter code:**

  ```js
  function highestScore(scores) {
    // TODO: return the highest score, starting from the first one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Average Mark

- **Difficulty:** Beginner
- **Concepts:** total and counter used together, guarding division by zero
- **Problem description:** Write `averageMark` so that it returns the average of a list of marks. Keep **two** state variables, a `total` and a `count`, and divide once after the loop. An empty list has no average: `0 / 0` would give `NaN`, so check for it and return `0` instead.
- **Input:** `marks`, an array of numbers.
- **Output:** the total divided by the number of marks, or `0` when there are no marks.
- **Constraints:** `0 <= marks.length <= 1000`.
- **Example:**

  ```text
  Input:  averageMark([60, 70, 80, 90])
  Output: 75
  Input:  averageMark([])
  Output: 0
  Input:  averageMark([1, 2])
  Output: 1.5
  ```

- **Explanation:** The four marks total 300 and there are 4 of them, so the average is 75. With no marks the guard returns 0 before any division happens.
- **Hints:**
  - **Hint 1:** Which two facts do you need before you can compute an average?
  - **Hint 2:** Add each mark to `total` and add 1 to `count` on every trip. Divide after the loop.
  - **Hint 3:** After the loop: if `count === 0` return `0`; otherwise return `total / count`.
- **Starter code:**

  ```js
  function averageMark(marks) {
    // TODO: keep a total and a count, then return total / count (0 for no marks)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Running Totals

- **Difficulty:** Beginner
- **Concepts:** accumulator saved after every trip, building an array
- **Problem description:** A savings app shows the balance after each deposit. Write `runningTotals` so that it returns a **new array** in which the item at each position is the sum of all the deposits up to and including that position. Keep one accumulator `total` and, on every trip, add to it and then `push` its current value onto the result.
- **Input:** `amounts`, an array of numbers.
- **Output:** a new array of the same length holding the running totals.
- **Constraints:** `0 <= amounts.length <= 1000`. Do not change the input array.
- **Example:**

  ```text
  Input:  runningTotals([5, 3, 2, 10])
  Output: [5, 8, 10, 20]
  Input:  runningTotals([])
  Output: []
  Input:  runningTotals([4])
  Output: [4]
  ```

- **Explanation:** The totals are 5, then 5 + 3 = 8, then 8 + 2 = 10, then 10 + 10 = 20. An empty input produces an empty result.
- **Hints:**
  - **Hint 1:** You need two boxes: the total so far and the list you are building.
  - **Hint 2:** Update the total **first**, then push it, so each saved value includes the current amount.
  - **Hint 3:** `totals = []`, `total = 0`; for each amount: `total = total + amount`, then `totals.push(total)`; return `totals`.
- **Starter code:**

  ```js
  function runningTotals(amounts) {
    // TODO: return a new array where each item is the total of the amounts so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Make Initials

- **Difficulty:** Beginner
- **Concepts:** text accumulator, start value `''`, indexing a string
- **Problem description:** Write `makeInitials` so that it takes a list of names and returns a single string made of the first letter of each name, in order. This is an accumulator whose start value is the empty string `''`. Do not use `join`; build the text with `+`.
- **Input:** `names`, an array of non-empty strings that each start with a capital letter.
- **Output:** a string with one character per name.
- **Constraints:** `0 <= names.length <= 100`. Every name has at least one character.
- **Example:**

  ```text
  Input:  makeInitials(['Ada', 'Grace', 'Alan'])
  Output: 'AGA'
  Input:  makeInitials([])
  Output: ''
  Input:  makeInitials(['Zed'])
  Output: 'Z'
  ```

- **Explanation:** The first letters of the three names are A, G and A. With no names the accumulator keeps its start value, the empty string.
- **Hints:**
  - **Hint 1:** What is "nothing yet" for a piece of text?
  - **Hint 2:** The first letter of a string `name` is `name[0]`.
  - **Hint 3:** `initials = ''`; for each name: `initials = initials + name[0]`; return `initials`.
- **Starter code:**

  ```js
  function makeInitials(names) {
    // TODO: build a string from the first letter of each name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: League Points

- **Difficulty:** Beginner
- **Concepts:** accumulator that adds different amounts, `if / else if`
- **Problem description:** In a football league a win gives 3 points, a draw gives 1 point and a loss gives 0. Write `leaguePoints` so that it returns a team's total points from a list of results written as the letters `'W'`, `'D'` and `'L'`. The accumulator does not always add the same amount: the `if` decides **how much** to add on each trip.
- **Input:** `results`, an array of the strings `'W'`, `'D'` and `'L'`.
- **Output:** the total number of points.
- **Constraints:** `0 <= results.length <= 100`. Every item is exactly one of the three letters.
- **Example:**

  ```text
  Input:  leaguePoints(['W', 'D', 'L', 'W'])
  Output: 7
  Input:  leaguePoints([])
  Output: 0
  Input:  leaguePoints(['L', 'L'])
  Output: 0
  ```

- **Explanation:** Two wins give 6, one draw gives 1 and one loss gives 0, so the total is 7. Two losses add nothing, so the start value 0 is returned.
- **Hints:**
  - **Hint 1:** How many points does each letter add?
  - **Hint 2:** Use `if (result === 'W')`, then `else if (result === 'D')`. A loss needs no branch because it adds 0.
  - **Hint 3:** `points = 0`; for each result: if `'W'` add 3, else if `'D'` add 1; return `points`.
- **Starter code:**

  ```js
  function leaguePoints(results) {
    // TODO: add 3 for a win, 1 for a draw and 0 for a loss
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Count the Rises

- **Difficulty:** Beginner
- **Concepts:** previous value, index loop starting at 1, counter
- **Problem description:** A fitness app wants to know on how many days your step count was **higher than the day before**. Write `countRises` so that it returns that number. Each day must be compared with its neighbour, but a loop only sees the current item, so keep the earlier one in a box called `previous`. The first day has no day before it, so start the loop at position 1 and set `previous` to the first item beforehand. Update `previous` as the **last** line of the body.
- **Input:** `values`, an array of numbers, one per day.
- **Output:** the number of positions where the value is strictly greater than the one before it.
- **Constraints:** `0 <= values.length <= 1000`. An equal value is not a rise.
- **Example:**

  ```text
  Input:  countRises([3, 5, 4, 8])
  Output: 2
  Input:  countRises([5, 5, 5])
  Output: 0
  Input:  countRises([7])
  Output: 0
  ```

- **Explanation:** In `[3, 5, 4, 8]` the rises are 3 to 5 and 4 to 8, while 5 to 4 is a fall. In `[5, 5, 5]` nothing is higher than its neighbour. A single day has no day before it.
- **Hints:**
  - **Hint 1:** Which item has no neighbour before it? That tells you where the loop should begin.
  - **Hint 2:** Inside the loop, compare the current item with `previous`, then store the current item in `previous`.
  - **Hint 3:** `previous = values[0]`, `rises = 0`; for `index` from 1: `current = values[index]`; if `current > previous` then `rises = rises + 1`; then `previous = current`.
- **Starter code:**

  ```js
  function countRises(values) {
    // TODO: count the positions where the value is higher than the one before it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Is It Sorted

- **Difficulty:** Beginner
- **Concepts:** "all" flag, previous value
- **Problem description:** Write `isSortedAscending` so that it returns `true` when every number is **at least as big** as the number before it, so equal neighbours are allowed. Combine two state variables: an "all" flag `inOrder` that starts `true` and becomes `false` the first time a number is smaller than its predecessor, and a `previous` box holding the item before. An empty list and a one-item list are sorted, because no neighbours can be out of order.
- **Input:** `values`, an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  isSortedAscending([1, 2, 2, 5])
  Output: true
  Input:  isSortedAscending([1, 3, 2])
  Output: false
  Input:  isSortedAscending([])
  Output: true
  ```

- **Explanation:** In `[1, 3, 2]` the 2 comes after the 3 and is smaller, so the list is not sorted. In `[1, 2, 2, 5]` the pair 2, 2 is equal, which is allowed.
- **Hints:**
  - **Hint 1:** What does the flag say before you have compared any pair?
  - **Hint 2:** Only a pair that is **out of order** changes the flag, and it never changes back.
  - **Hint 3:** `inOrder = true`, `previous = values[0]`; for `index` from 1: if `values[index] < previous` then `inOrder = false`; then `previous = values[index]`.
- **Starter code:**

  ```js
  function isSortedAscending(values) {
    // TODO: return true when no number is smaller than the one before it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Smallest and Largest Together

- **Difficulty:** Beginner
- **Concepts:** two best-so-far boxes, returning an object
- **Problem description:** A weather station wants the coldest and the hottest reading of the day from **one** pass over the data. Write `smallestAndLargest` so that it returns an object with two properties, `smallest` and `largest`. Keep two boxes, both starting from the first reading, and update each one independently on every trip.
- **Input:** `values`, an array of numbers.
- **Output:** an object `{ smallest: ..., largest: ... }`.
- **Constraints:** `1 <= values.length <= 1000`. Values may be negative. Do not use `Math.min` or `Math.max` on the whole array.
- **Example:**

  ```text
  Input:  smallestAndLargest([4, -2, 9, 3])
  Output: { smallest: -2, largest: 9 }
  Input:  smallestAndLargest([5])
  Output: { smallest: 5, largest: 5 }
  ```

- **Explanation:** Both boxes start as 4. The `-2` beats the smallest, the `9` beats the largest, and the `3` beats neither. With one value both boxes keep that value.
- **Hints:**
  - **Hint 1:** What is a safe first candidate for both the smallest and the largest?
  - **Hint 2:** Use two separate `if` statements, one that tests "smaller than the smallest" and one that tests "larger than the largest".
  - **Hint 3:** `smallest = values[0]`, `largest = values[0]`; for `index` from 1: update either box when beaten; return `{ smallest: smallest, largest: largest }`.
- **Starter code:**

  ```js
  function smallestAndLargest(values) {
    // TODO: return { smallest, largest } using one loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Position of the Highest

- **Difficulty:** Beginner
- **Concepts:** best value and its position, updated together
- **Problem description:** Write `positionOfHighest` so that it returns the **position** (index) of the highest number, not the number itself. Keep two boxes, the best value so far and the position where it lives, and update them **together** inside the same `if`. If the highest value appears more than once, return the position of the **first** one.
- **Input:** `values`, an array of numbers.
- **Output:** a whole number from `0` to `values.length - 1`.
- **Constraints:** `1 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  positionOfHighest([3, 9, 2, 9])
  Output: 1
  Input:  positionOfHighest([5])
  Output: 0
  Input:  positionOfHighest([-4, -1, -8])
  Output: 1
  ```

- **Explanation:** In `[3, 9, 2, 9]` the highest value 9 first appears at position 1. The later 9 does not beat it, because the test is strict. In `[-4, -1, -8]` the highest is -1, at position 1.
- **Hints:**
  - **Hint 1:** The two boxes should never disagree. When one changes, the other must change in the same step.
  - **Hint 2:** Which comparison, `>` or `>=`, keeps the first of two equal values?
  - **Hint 3:** `highest = values[0]`, `highestPosition = 0`; for `index` from 1: if `values[index] > highest` then set both boxes; return `highestPosition`.
- **Starter code:**

  ```js
  function positionOfHighest(values) {
    // TODO: return the index of the first highest value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Starting Value

- **Difficulty:** Beginner
- **Concepts:** wrong start value, best so far
- **Problem description:** A shop wants the **lowest price** in a list. A colleague wrote the function below. It is safe to run, but `lowestPrice([4.5, 2, 7])` returns `0` instead of `2`. Find the bug and fix it. Describe in a comment why the old start value could win by itself. There is more than one valid fix; the hints name two.
- **Input:** `prices`, an array of positive numbers.
- **Output:** the smallest number in the array.
- **Constraints:** `1 <= prices.length <= 1000`, and every price is greater than 0.
- **Example:**

  ```text
  Input:  lowestPrice([4.5, 2, 7])
  Output: 2
  Input:  lowestPrice([10])
  Output: 10
  Input:  lowestPrice([8, 3, 3, 9])
  Output: 3
  ```

- **Explanation:** The buggy version starts the box at `0`. Every price is above 0, so no price is ever "lower than the box" and the function returns `0`, a price that is not in the list.
- **Hints:**
  - **Hint 1:** Is `0` a price that could really be in the list? Then why is it allowed to take part?
  - **Hint 2:** One fix starts the box from the first price. Another starts it from `Infinity`, which every real number is lower than.
  - **Hint 3:** Change only the start value: `let lowest = prices[0];`. Visiting the first price again is harmless, because it is not lower than itself.
- **Starter code:**

  ```js
  function lowestPrice(prices) {
    // TODO: fix the start value so the function returns the lowest price
    let lowest = 0;
    for (const price of prices) {
      if (price < lowest) {
        lowest = price;
      }
    }
    return lowest;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Early Verdict

- **Difficulty:** Beginner
- **Concepts:** answering too early, `return` inside a loop, "any" search
- **Problem description:** A colleague wrote `containsSeven` to find out whether a list contains the number 7. It is safe to run, but `containsSeven([3, 7, 1])` returns `false` instead of `true`. Find the bug and fix it. The rule to learn: you may answer `true` the moment you see a 7, but you may only answer `false` **after every item has been checked**.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** `true` if at least one number equals 7, otherwise `false`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  containsSeven([3, 7, 1])
  Output: true
  Input:  containsSeven([1, 2])
  Output: false
  Input:  containsSeven([])
  Output: false
  ```

- **Explanation:** The buggy version has an `else` that returns `false`. On the first trip the number 3 is not 7, so the function answers `false` and ends, and the 7 in position 1 is never seen.
- **Hints:**
  - **Hint 1:** Follow the buggy code by hand for `[3, 7, 1]`. On which trip does the function end?
  - **Hint 2:** A "no" is only certain after the whole list has been checked, so where should `return false` go?
  - **Hint 3:** Delete the `else` branch. Keep `return true` inside the `if`, and keep `return false` after the loop.
- **Starter code:**

  ```js
  function containsSeven(numbers) {
    // TODO: this version gives its verdict after the first item. Fix it.
    for (const number of numbers) {
      if (number === 7) {
        return true;
      } else {
        return false;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Correct Before the First Mistake

- **Difficulty:** Beginner
- **Concepts:** counter that stops, `break`
- **Problem description:** In a quiz game the round ends at the **first wrong answer**. Write `correctBeforeFirstMistake` so that it returns how many answers were correct before that first mistake. The answers are `true` (correct) and `false` (wrong). Add 1 to a counter for each correct answer, and leave the loop with `break` (or `return`) at the first wrong one. Answers after the first mistake must not be counted, even if they are correct.
- **Input:** `answers`, an array of booleans.
- **Output:** the number of `true` values before the first `false`, or the full length if there is no `false`.
- **Constraints:** `0 <= answers.length <= 1000`.
- **Example:**

  ```text
  Input:  correctBeforeFirstMistake([true, true, false, true])
  Output: 2
  Input:  correctBeforeFirstMistake([true, true])
  Output: 2
  Input:  correctBeforeFirstMistake([false, true])
  Output: 0
  ```

- **Explanation:** In the first call the third answer is wrong, so the round ends with a count of 2. The final `true` comes too late to count. With no wrong answer every item counts.
- **Hints:**
  - **Hint 1:** What must happen the moment a `false` appears?
  - **Hint 2:** On each trip, either add 1 (correct) or leave the loop (wrong).
  - **Hint 3:** `correct = 0`; for each answer: if `answer` is `false` then `break`; otherwise `correct = correct + 1`; return `correct`.
- **Starter code:**

  ```js
  function correctBeforeFirstMistake(answers) {
    // TODO: count the true answers that come before the first false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Average of the Valid Readings

- **Difficulty:** Beginner
- **Concepts:** total and counter updated only for good items
- **Problem description:** A sensor reports `-1` whenever it fails to take a measurement. Write `averageOfValid` so that it returns the average of the readings that are **not** `-1`. The error readings must be left out of both the total and the count, otherwise the average is pulled down. If there is no valid reading at all, return `0`. A reading of `0` is a valid reading.
- **Input:** `readings`, an array of numbers. A valid reading is `0` or more; `-1` is the only error code.
- **Output:** the average of the valid readings, or `0` if there are none.
- **Constraints:** `0 <= readings.length <= 1000`.
- **Example:**

  ```text
  Input:  averageOfValid([10, -1, 20, 30])
  Output: 20
  Input:  averageOfValid([-1, -1])
  Output: 0
  Input:  averageOfValid([0, 0])
  Output: 0
  ```

- **Explanation:** In the first call the valid readings are 10, 20 and 30: total 60, count 3, average 20. Including the `-1` would give `59 / 4`. The last call has two valid zeros (the average is 0 because `0 / 2` is 0), while the second call has no valid readings (so the guard returns 0).
- **Hints:**
  - **Hint 1:** Which two state variables does an average need?
  - **Hint 2:** Update both of them only inside an `if` that skips `-1`.
  - **Hint 3:** After the loop: if `count === 0` return `0`, otherwise return `total / count`.
- **Starter code:**

  ```js
  function averageOfValid(readings) {
    // TODO: average the readings that are not -1 (0 if there are none)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Neighbour Differences

- **Difficulty:** Beginner
- **Concepts:** previous and current, building an array
- **Problem description:** Write `neighbourDifferences` so that it returns a new array containing, for each position after the first, the current value **minus** the previous value. A positive difference means a rise and a negative one means a fall. Use a `previous` box that you update as the last line of the body. The result is one item shorter than the input (and empty if the input has fewer than two items).
- **Input:** `values`, an array of numbers.
- **Output:** a new array of differences, in order.
- **Constraints:** `0 <= values.length <= 1000`. Do not change the input array.
- **Example:**

  ```text
  Input:  neighbourDifferences([3, 8, 5, 5])
  Output: [5, -3, 0]
  Input:  neighbourDifferences([10, 4])
  Output: [-6]
  Input:  neighbourDifferences([4])
  Output: []
  ```

- **Explanation:** For `[3, 8, 5, 5]` the differences are `8 - 3 = 5`, `5 - 8 = -3` and `5 - 5 = 0`. One value alone has no neighbour, so there is nothing to push.
- **Hints:**
  - **Hint 1:** The first item has no previous item, so where should the loop start?
  - **Hint 2:** Push `current - previous` before you move `previous` forward.
  - **Hint 3:** `differences = []`, `previous = values[0]`; for `index` from 1: `differences.push(values[index] - previous)`, then `previous = values[index]`.
- **Starter code:**

  ```js
  function neighbourDifferences(values) {
    // TODO: return an array of each value minus the value before it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Traffic Light After N Ticks

- **Difficulty:** Beginner
- **Concepts:** a state variable holding a mode, a cycle of states
- **Problem description:** A traffic light cycles `'green'`, then `'yellow'`, then `'red'`, then back to `'green'`, moving one step on every tick. Write `lightAfterTicks` so that it returns the colour after a given number of ticks. The state variable is a **string** that always holds one of the three names, and each tick replaces it by the next one in the cycle. Write the rules as a table first: green goes to yellow, yellow goes to red, red goes to green.
- **Input:** `startColour`, one of `'green'`, `'yellow'`, `'red'`; `ticks`, a whole number.
- **Output:** the colour (a string) after `ticks` ticks.
- **Constraints:** `0 <= ticks <= 1000`.
- **Example:**

  ```text
  Input:  lightAfterTicks('green', 4)
  Output: 'yellow'
  Input:  lightAfterTicks('red', 1)
  Output: 'green'
  Input:  lightAfterTicks('yellow', 0)
  Output: 'yellow'
  ```

- **Explanation:** From green, four ticks give yellow, red, green, yellow. With zero ticks the loop never runs and the start colour is returned.
- **Hints:**
  - **Hint 1:** What is the state variable, and what does it start as?
  - **Hint 2:** Repeat `ticks` times, and on each trip use an `if / else if` on the current colour to pick the next one.
  - **Hint 3:** `colour = startColour`; each tick: if green then yellow, else if yellow then red, else if red then green; return `colour`.
- **Starter code:**

  ```js
  function lightAfterTicks(startColour, ticks) {
    // TODO: move the colour one step along the cycle on every tick
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Join With Commas

- **Difficulty:** Basic
- **Concepts:** first-item flag, text accumulator, separators
- **Problem description:** Write `joinWithCommas` so that it returns all the words as one string, separated by a comma and a space, with **no** separator before the first word or after the last. Do not use the `join` method; the point is to build the text yourself. The tricky part is that the separator belongs *between* words, so the first word is special. A flag `isFirst` that starts `true` and is switched off after the first word tells the loop which case it is in.
- **Input:** `words`, an array of non-empty strings.
- **Output:** the words joined with `', '`, or `''` for an empty array.
- **Constraints:** `0 <= words.length <= 100`.
- **Example:**

  ```text
  Input:  joinWithCommas(['red', 'green', 'blue'])
  Output: 'red, green, blue'
  Input:  joinWithCommas(['solo'])
  Output: 'solo'
  Input:  joinWithCommas([])
  Output: ''
  ```

- **Explanation:** The first word is added alone. Every later word is added with `', '` in front of it. A single word never gets a separator, and an empty list returns the start value `''`.
- **Hints:**
  - **Hint 1:** If you add `', '` after every word, what is wrong with the end of the string? And if you add it before every word?
  - **Hint 2:** Use a flag that says "this is the first word". On the first trip add the word alone, then switch the flag off.
  - **Hint 3:** `text = ''`, `isFirst = true`; for each word: if `isFirst` then `text = text + word` and `isFirst = false`; otherwise `text = text + ', ' + word`.
- **Starter code:**

  ```js
  function joinWithCommas(words) {
    // TODO: build the text yourself with a first-item flag (do not use join)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Closest to the Target

- **Difficulty:** Basic
- **Concepts:** best so far measured by a distance, `Math.abs`
- **Problem description:** Write `closestToTarget` so that it returns the number in the list that is **closest** to `target`. "Closest" means the smallest distance, where the distance between two numbers is `Math.abs(a - b)`. Keep two state variables: the closest value so far and its distance. A later number replaces them only if its distance is **strictly smaller**, so when two numbers are equally close the **first** one wins.
- **Input:** `values`, an array of numbers; `target`, a number.
- **Output:** the value from `values` that is closest to `target`.
- **Constraints:** `1 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  closestToTarget([10, 4, 7, 12], 8)
  Output: 7
  Input:  closestToTarget([5, 11], 8)
  Output: 5
  Input:  closestToTarget([6], 100)
  Output: 6
  ```

- **Explanation:** The distances from 8 are 2, 4, 1 and 4, so 7 is the closest. In `[5, 11]` both are 3 away, and the first one, 5, is kept. A single value is the answer whatever the target is.
- **Hints:**
  - **Hint 1:** What are the two facts about the best candidate that you must remember?
  - **Hint 2:** Start both from the first item. For every later item, compute its distance and compare it with the best distance.
  - **Hint 3:** `closest = values[0]`, `bestDistance = Math.abs(values[0] - target)`; for `index` from 1: if the new distance `<` `bestDistance`, update both.
- **Starter code:**

  ```js
  function closestToTarget(values, target) {
    // TODO: return the value with the smallest distance to target (first one on ties)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Smallest Positive

- **Difficulty:** Basic
- **Concepts:** `null` as "nothing yet", best so far with a condition
- **Problem description:** Write `smallestPositive` so that it returns the smallest number in the list that is **greater than zero**. Some lists have no such number, and then the function must return `null` ("no answer"). That makes the first item a poor starting candidate (it might be negative), so start the best-so-far box as `null` and treat `null` as "nothing found yet". A number replaces the box if it is positive and either the box is still `null` or the number is smaller.
- **Input:** `values`, an array of numbers.
- **Output:** the smallest positive number, or `null` if there is none.
- **Constraints:** `0 <= values.length <= 1000`. Zero is not positive.
- **Example:**

  ```text
  Input:  smallestPositive([4, -2, 9, 3])
  Output: 3
  Input:  smallestPositive([-1, 0])
  Output: null
  Input:  smallestPositive([])
  Output: null
  ```

- **Explanation:** The positive numbers are 4, 9 and 3, and the smallest is 3. The `-2` is ignored. In `[-1, 0]` nothing is positive, so the box is never filled and keeps its start value `null`.
- **Hints:**
  - **Hint 1:** Why would starting from `values[0]` be wrong for `[-1, 0]`?
  - **Hint 2:** Combine two conditions with `&&`: "this number is positive" and "the box is empty or this number is smaller than it".
  - **Hint 3:** `smallest = null`; for each value: if `value > 0 && (smallest === null || value < smallest)` then `smallest = value`; return `smallest`.
- **Starter code:**

  ```js
  function smallestPositive(values) {
    // TODO: return the smallest value above zero, or null if there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Running Averages

- **Difficulty:** Basic
- **Concepts:** total and counter together, dividing on every trip
- **Problem description:** A teacher wants to see how the class average changes as each new test score arrives. Write `runningAverages` so that it returns a new array in which the item at each position is the average of all scores **up to and including** that position. Keep a `total` and a `count`, update both on every trip, then push `total / count`. You never divide by zero here, because the division happens inside the loop, after `count` has become at least 1.
- **Input:** `scores`, an array of numbers.
- **Output:** a new array of the same length holding the averages so far.
- **Constraints:** `0 <= scores.length <= 1000`. The tests use values whose averages are exact.
- **Example:**

  ```text
  Input:  runningAverages([2, 4, 6, 8])
  Output: [2, 3, 4, 5]
  Input:  runningAverages([5])
  Output: [5]
  Input:  runningAverages([])
  Output: []
  ```

- **Explanation:** After the first score the average is 2. After two scores it is `(2 + 4) / 2 = 3`, after three `(2 + 4 + 6) / 3 = 4`, after four `20 / 4 = 5`.
- **Hints:**
  - **Hint 1:** Which two facts do you keep, and which one is the answer on each trip?
  - **Hint 2:** Update `total` and `count` first, then divide, then push.
  - **Hint 3:** `averages = []`, `total = 0`, `count = 0`; for each score: `total = total + score`, `count = count + 1`, `averages.push(total / count)`.
- **Starter code:**

  ```js
  function runningAverages(scores) {
    // TODO: return the average after each score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Longest Streak of Goal Days

- **Difficulty:** Basic
- **Concepts:** current streak, best streak, reset
- **Problem description:** A walker has a daily step goal. Write `longestGoalStreak` so that it returns the length of the **longest run of consecutive days** on which the steps reached the goal (at least `goal`). Keep two counters: `current`, the run that is lasting right now, and `best`, the longest seen. When the goal is met, add 1 to `current`; when it is missed, **reset** `current` to 0. Compare `current` with `best` after **every** trip so that a run that lasts to the last day is still counted.
- **Input:** `steps`, an array of numbers (one per day); `goal`, the daily target.
- **Output:** the length of the longest run, or `0` if no day met the goal.
- **Constraints:** `0 <= steps.length <= 1000`. A day with exactly `goal` steps meets the goal.
- **Example:**

  ```text
  Input:  longestGoalStreak([8000, 12000, 15000, 4000, 11000], 10000)
  Output: 2
  Input:  longestGoalStreak([10, 10, 10], 10)
  Output: 3
  Input:  longestGoalStreak([1, 2], 10)
  Output: 0
  ```

- **Explanation:** In the first call the runs of goal days are `12000, 15000` (length 2) and `11000` (length 1). The second call is one run that reaches the last day, so it only counts if `best` is updated on every trip.
- **Hints:**
  - **Hint 1:** What are the two things you must remember, and which one resets?
  - **Hint 2:** Use an `if / else`: meeting the goal adds 1, missing it sets `current` to 0.
  - **Hint 3:** After the `if / else`, outside both branches, compare `current` with `best` and keep the larger.
- **Starter code:**

  ```js
  function longestGoalStreak(steps, goal) {
    // TODO: return the longest run of consecutive days with steps >= goal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Streak Ending Today

- **Difficulty:** Basic
- **Concepts:** current streak (not the best), reset
- **Problem description:** A language app records each day as `true` (you practised) or `false` (you missed it). The **current streak** is how many days in a row you have practised, counting back from the **last** day in the list. Write `streakEndingToday` so that it returns that number. Unlike Problem 25 you do not need the best streak: you only need the run that is still going when the list ends. A missed day resets it to 0.
- **Input:** `practised`, an array of booleans, oldest day first.
- **Output:** the number of consecutive `true` values at the end of the array.
- **Constraints:** `0 <= practised.length <= 1000`.
- **Example:**

  ```text
  Input:  streakEndingToday([true, false, true, true])
  Output: 2
  Input:  streakEndingToday([true, false])
  Output: 0
  Input:  streakEndingToday([])
  Output: 0
  ```

- **Explanation:** In the first call the last two days are `true` and the day before them was a miss, so the streak is 2. In the second call the **last** day was missed, so the current streak is 0 even though an earlier day was practised.
- **Hints:**
  - **Hint 1:** Which of the two streak boxes from Problem 25 do you still need?
  - **Hint 2:** Add 1 on a `true`, reset to 0 on a `false`, and return the box after the loop.
  - **Hint 3:** Another way: scan from the **end** backwards and stop at the first `false`, counting as you go.
- **Starter code:**

  ```js
  function streakEndingToday(practised) {
    // TODO: return how many true values end the array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Purchases Within Budget

- **Difficulty:** Basic
- **Concepts:** accumulator and counter, early stop with `break`
- **Problem description:** A shopper buys items **in the order listed** and stops buying at the first item that would push the total spent **above** the budget. Write `purchasesWithinBudget` so that it returns how many items were bought. Keep two state variables: `spent` (an accumulator) and `bought` (a counter). Check whether the next item fits **before** adding it. Once an item does not fit the shopper stops for good, even if a later, cheaper item would fit.
- **Input:** `prices`, an array of positive numbers in shopping order; `budget`, the money available.
- **Output:** the number of items bought.
- **Constraints:** `0 <= prices.length <= 1000`. A total exactly equal to the budget is allowed.
- **Example:**

  ```text
  Input:  purchasesWithinBudget([20, 30, 10, 50], 70)
  Output: 3
  Input:  purchasesWithinBudget([20, 60, 5], 70)
  Output: 1
  Input:  purchasesWithinBudget([80], 70)
  Output: 0
  ```

- **Explanation:** In the first call the shopper spends 20, 50, 60, and the fourth item would bring the total to 110, so the answer is 3. In the second call 20 + 60 is 80, which is over, so the shopper stops after one item and never gets to the 5.
- **Hints:**
  - **Hint 1:** What question must you ask about the next item **before** you buy it?
  - **Hint 2:** If `spent + price > budget`, leave the loop. Otherwise update both state variables.
  - **Hint 3:** `spent = 0`, `bought = 0`; for each price: if `spent + price > budget` then `break`; `spent = spent + price`; `bought = bought + 1`.
- **Starter code:**

  ```js
  function purchasesWithinBudget(prices, budget) {
    // TODO: buy in order until the next item would exceed the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Alternating Sum

- **Difficulty:** Basic
- **Concepts:** a switch flag that flips on every trip
- **Problem description:** Write `alternatingSum` so that it adds the first number, subtracts the second, adds the third, subtracts the fourth, and so on: `v0 - v1 + v2 - v3 ...`. Use a switch flag `addNext` that starts `true` and flips on **every** trip with `addNext = !addNext;`. The flag decides whether this trip adds or subtracts. An empty list has an alternating sum of 0.
- **Input:** `values`, an array of numbers.
- **Output:** the alternating sum.
- **Constraints:** `0 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  alternatingSum([10, 4, 3, 1])
  Output: 8
  Input:  alternatingSum([5])
  Output: 5
  Input:  alternatingSum([])
  Output: 0
  ```

- **Explanation:** `10 - 4 + 3 - 1` is 8. A single value is added, so the sum is that value. For an empty list the start value 0 is returned.
- **Hints:**
  - **Hint 1:** What does the first trip do, and what does the second do?
  - **Hint 2:** A boolean can remember which of the two it is, if you flip it at the end of every trip.
  - **Hint 3:** `total = 0`, `addNext = true`; each trip: if `addNext` then `total = total + value`, else `total = total - value`; then `addNext = !addNext`.
- **Starter code:**

  ```js
  function alternatingSum(values) {
    // TODO: add, subtract, add, subtract ... using a flag that flips every trip
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Peak Occupancy

- **Difficulty:** Basic
- **Concepts:** a current count that goes up and down, best so far
- **Problem description:** A car park starts empty. Each event is `'in'` (a car enters) or `'out'` (a car leaves). Write `peakOccupancy` so that it returns the **largest number of cars that were in the car park at the same time**. Two state variables work together: `inside` goes up and down with the events, and `peak` remembers the highest value `inside` ever reached. Update `peak` after every change of `inside`.
- **Input:** `events`, an array of the strings `'in'` and `'out'`.
- **Output:** the highest number of cars present at any moment (0 if there are no events).
- **Constraints:** `0 <= events.length <= 1000`. A car never leaves an empty car park, so `inside` never goes below 0.
- **Example:**

  ```text
  Input:  peakOccupancy(['in', 'in', 'out', 'in', 'in', 'out'])
  Output: 3
  Input:  peakOccupancy(['in', 'out'])
  Output: 1
  Input:  peakOccupancy([])
  Output: 0
  ```

- **Explanation:** The number of cars after each event is 1, 2, 1, 2, 3, 2, and the highest of those is 3. The last call has no events, so the start value 0 is returned.
- **Hints:**
  - **Hint 1:** The number of cars **now** is not the same as the largest number **ever**. Which box holds each?
  - **Hint 2:** Update `inside` first, then compare it with `peak`.
  - **Hint 3:** `inside = 0`, `peak = 0`; for each event: `'in'` adds 1, `'out'` subtracts 1; then `if (inside > peak) { peak = inside; }`.
- **Starter code:**

  ```js
  function peakOccupancy(events) {
    // TODO: track the cars inside now and the highest number reached
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Volume Control

- **Difficulty:** Basic
- **Concepts:** a counter held between a minimum and a maximum
- **Problem description:** A speaker's volume goes from 0 to 10. Pressing `'up'` raises it by 1 and pressing `'down'` lowers it by 1, but it **never goes above 10 or below 0**: a press that would leave the range changes nothing. Write `finalVolume` so that it returns the volume after a list of button presses. The volume is a counter with limits, so test the limit **before** you change it.
- **Input:** `startVolume`, a whole number from 0 to 10; `presses`, an array of the strings `'up'` and `'down'`.
- **Output:** the final volume.
- **Constraints:** `0 <= presses.length <= 1000`.
- **Example:**

  ```text
  Input:  finalVolume(5, ['up', 'up', 'down'])
  Output: 6
  Input:  finalVolume(9, ['up', 'up', 'up'])
  Output: 10
  Input:  finalVolume(1, ['down', 'down'])
  Output: 0
  ```

- **Explanation:** From 5 the presses give 6, 7, 6. From 9 the first `up` reaches 10 and the other two do nothing. From 1 the first `down` reaches 0 and the second does nothing.
- **Hints:**
  - **Hint 1:** What must be true before an `'up'` press is allowed to change the volume?
  - **Hint 2:** Use `press === 'up' && volume < 10` and `press === 'down' && volume > 0`.
  - **Hint 3:** `volume = startVolume`; for each press: if up and below 10 then add 1; else if down and above 0 then subtract 1; return `volume`.
- **Starter code:**

  ```js
  function finalVolume(startVolume, presses) {
    // TODO: apply the presses, keeping the volume between 0 and 10
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Heat Then Cold

- **Difficulty:** Intermediate
- **Concepts:** a flag that enables a later check, order of events
- **Problem description:** A greenhouse alarm must ring when a hot day (30 degrees or more) is followed **later** by a frost day (10 degrees or less). Write `heatThenCold` so that it returns `true` when some hot day comes strictly **before** some frost day. The order matters: a frost day that comes first does not count. A flag `sawHeat` starts `false` and is switched on by the first hot day. A frost day only triggers the answer if the flag is already on.
- **Input:** `temperatures`, an array of numbers, one per day in order.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= temperatures.length <= 1000`. A single day cannot be both hot and cold.
- **Example:**

  ```text
  Input:  heatThenCold([25, 31, 20, 9])
  Output: true
  Input:  heatThenCold([8, 32, 20])
  Output: false
  Input:  heatThenCold([30])
  Output: false
  ```

- **Explanation:** In the first call day 1 is hot and day 3 is frosty, in that order. In the second call the frost (8) came **before** the heat (32), and nothing cold follows. One day alone can never be hot-then-cold.
- **Hints:**
  - **Hint 1:** What must have happened already, before a cold day is worth reporting?
  - **Hint 2:** Check the cold day against the flag **first**, then switch the flag on for a hot day.
  - **Hint 3:** `sawHeat = false`; for each temperature: if `sawHeat && temperature <= 10` then return `true`; if `temperature >= 30` then `sawHeat = true`; after the loop return `false`.
- **Starter code:**

  ```js
  function heatThenCold(temperatures) {
    // TODO: return true if a hot day (>= 30) is followed later by a frost day (<= 10)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Squeeze the Repeats

- **Difficulty:** Intermediate
- **Concepts:** previous character, text accumulator
- **Problem description:** Write `squeezeRepeats` so that it returns the text with every run of the **same letter** squeezed down to one copy. For example `'aaabccdd'` becomes `'abcd'`. Letters that repeat later, but not next to each other, are kept: `'abab'` stays `'abab'`. Keep a `previous` character and a text accumulator `result`. A letter is added only if it differs from `previous`. Think about what `previous` should hold before the first letter, so that the first letter is always added.
- **Input:** `text`, a string.
- **Output:** a new string with no two equal letters side by side.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  squeezeRepeats('aaabccdd')
  Output: 'abcd'
  Input:  squeezeRepeats('abab')
  Output: 'abab'
  Input:  squeezeRepeats('')
  Output: ''
  ```

- **Explanation:** In `'aaabccdd'` the three `a` letters become one, the `b` stays, the `cc` becomes `c` and the `dd` becomes `d`. In `'abab'` no letter equals the one before it, so nothing is removed.
- **Hints:**
  - **Hint 1:** What does each letter have to be compared with?
  - **Hint 2:** Start `previous` as the empty string `''`. No real letter equals `''`, so the first letter is always added.
  - **Hint 3:** For each position: `letter = text[index]`; if `letter !== previous` then `result = result + letter`; then `previous = letter`.
- **Starter code:**

  ```js
  function squeezeRepeats(text) {
    // TODO: keep one letter from each run of equal letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Second Largest

- **Difficulty:** Intermediate
- **Concepts:** two best-so-far boxes, order of updates, `null`
- **Problem description:** Write `secondLargest` so that it returns the **second largest distinct value** in the list, in a single pass. Equal values count once: in `[5, 9, 9, 3]` the largest is 9 and the second largest is 5. If there is no second distinct value (a list of one value, or all values equal, or an empty list) return `null`. Keep two boxes, `largest` and `second`, both starting as `null`. When a new largest arrives, move the old largest into `second` **before** storing the new one.
- **Input:** `values`, an array of numbers.
- **Output:** the second largest distinct value, or `null`.
- **Constraints:** `0 <= values.length <= 1000`. Values may be negative. Do not sort.
- **Example:**

  ```text
  Input:  secondLargest([5, 9, 9, 3])
  Output: 5
  Input:  secondLargest([4, 4])
  Output: null
  Input:  secondLargest([-3, -1, -7])
  Output: -3
  ```

- **Explanation:** In `[5, 9, 9, 3]` the 5 becomes `second` when the 9 arrives, the second 9 changes nothing, and the 3 is not above 5. In `[4, 4]` the second 4 equals the largest, so `second` never gets a value.
- **Hints:**
  - **Hint 1:** For each value there are three cases: it beats the largest, it falls between the two boxes, or it changes nothing.
  - **Hint 2:** When the largest is replaced, the old largest becomes the second. Do that move first.
  - **Hint 3:** If `largest === null || value > largest`: `second = largest; largest = value`. Else if `value < largest` and (`second === null` or `value > second`): `second = value`.
- **Starter code:**

  ```js
  function secondLargest(values) {
    // TODO: return the second largest distinct value, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count the Records

- **Difficulty:** Intermediate
- **Concepts:** a counter driven by a best so far, starting from `-Infinity`
- **Problem description:** In a sports season a **record** is a score that is strictly higher than every score before it, and the first score is always a record. Write `countRecords` so that it returns how many records there are. Keep the highest score so far, and add 1 to a counter each time a new score beats it. Start the highest at `-Infinity`, a value that every real number beats, so that the first score is automatically a record and the code needs no special case for it.
- **Input:** `scores`, an array of numbers.
- **Output:** the number of record-breaking scores.
- **Constraints:** `0 <= scores.length <= 1000`. Scores may be negative.
- **Example:**

  ```text
  Input:  countRecords([3, 1, 4, 1, 5, 9, 2, 6])
  Output: 4
  Input:  countRecords([5, 5, 5])
  Output: 1
  Input:  countRecords([])
  Output: 0
  ```

- **Explanation:** In the first call the records are 3, 4, 5 and 9. The later 6 is not a record because 9 came before it. In `[5, 5, 5]` only the first 5 is a record, because equal is not higher.
- **Hints:**
  - **Hint 1:** Which state variable decides whether a score is a record, and which one counts them?
  - **Hint 2:** When a score beats the best so far, do two things: count it and make it the new best.
  - **Hint 3:** `highest = -Infinity`, `records = 0`; for each score: if `score > highest` then `records = records + 1` and `highest = score`.
- **Starter code:**

  ```js
  function countRecords(scores) {
    // TODO: count the scores that are higher than every score before them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Busiest Day

- **Difficulty:** Intermediate
- **Concepts:** reset when a group changes, the last open group, best so far
- **Problem description:** A shop's sales are stored as records `{ day, amount }`, in **day order**, so all the sales of one day sit next to each other. Write `busiestDay` so that it returns the day number with the **highest total sales**. If two days have the same total, return the earlier one. An empty list returns `null`. Keep the current day, the total for that day, and the best day and total so far. When a record has a **different day** from the current one, the previous day has ended: compare its total, **then reset** the total. The last day has no record after it to end it, so remember to handle it after the loop.
- **Input:** `sales`, an array of objects with a whole-number `day` and a non-negative `amount`, grouped by day.
- **Output:** the day number with the highest total, or `null` for an empty list.
- **Constraints:** `0 <= sales.length <= 1000`. Amounts are never negative.
- **Example:**

  ```text
  Input:  busiestDay([{ day: 1, amount: 5 }, { day: 1, amount: 3 }, { day: 2, amount: 10 }, { day: 3, amount: 2 }, { day: 3, amount: 1 }])
  Output: 2
  Input:  busiestDay([{ day: 1, amount: 4 }, { day: 2, amount: 4 }])
  Output: 1
  Input:  busiestDay([])
  Output: null
  ```

- **Explanation:** The totals are day 1: 8, day 2: 10 and day 3: 3, so day 2 wins. In the second call both days total 4, and the earlier day wins because a later day must be strictly higher to replace it.
- **Hints:**
  - **Hint 1:** What tells you that one day has ended and the next has begun?
  - **Hint 2:** At that moment, compare the finished day with the best, then set the total back to 0 and switch `currentDay`.
  - **Hint 3:** After the loop, compare the last, still-open day in the same way. Start `bestTotal` at `-1` so that the first day always becomes the best.
- **Starter code:**

  ```js
  function busiestDay(sales) {
    // TODO: return the day with the highest total (earliest on a tie, null if empty)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Boxes Needed

- **Difficulty:** Intermediate
- **Concepts:** a load that resets when a new group starts, counter
- **Problem description:** A warehouse packs items into boxes **in the order they arrive**. An item goes into the current box if it still fits, meaning the box's load plus the item's weight is at most `capacity`. If it does not fit, a **new box** is started and the item goes into it. The earlier box is never reopened. Write `boxesNeeded` so that it returns how many boxes are used. Two state variables work together: `boxes` (a counter) and `load` (the weight in the current box, which resets when a new box starts).
- **Input:** `weights`, an array of positive numbers; `capacity`, the most one box can hold.
- **Output:** the number of boxes used (0 if there are no items).
- **Constraints:** `0 <= weights.length <= 1000`, and every weight is at most `capacity`.
- **Example:**

  ```text
  Input:  boxesNeeded([4, 3, 5, 2, 6], 10)
  Output: 3
  Input:  boxesNeeded([5, 5, 5, 5], 10)
  Output: 2
  Input:  boxesNeeded([], 10)
  Output: 0
  ```

- **Explanation:** In the first call the first box holds 4 + 3 = 7, and the 5 does not fit (12), so box 2 starts with 5 and takes the 2 (7), the 6 does not fit (13), so box 3 starts with 6. For an empty list no box is opened.
- **Hints:**
  - **Hint 1:** When do you open a new box? Think of the very first item as a special case.
  - **Hint 2:** Start a new box when no box exists yet **or** when `load + weight > capacity`. Starting one adds 1 to `boxes` and sets `load` to this weight.
  - **Hint 3:** Otherwise `load = load + weight`. Return `boxes` after the loop.
- **Starter code:**

  ```js
  function boxesNeeded(weights, capacity) {
    // TODO: pack the items in order and count the boxes used
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Debounce the Button

- **Difficulty:** Intermediate
- **Concepts:** remembering the last accepted event, `null` start
- **Problem description:** A mechanical button can "bounce" and register several presses for one touch. A debouncer ignores any press that comes too soon after the **last accepted press**. Write `acceptedPresses` so that it returns how many presses are accepted. The first press is always accepted. A later press is accepted only if at least `minGap` time units have passed since the last **accepted** press (not since the last press of any kind). Keep `lastAccepted`, starting as `null`, and a counter.
- **Input:** `times`, an array of press times in increasing order; `minGap`, the smallest allowed gap.
- **Output:** the number of accepted presses.
- **Constraints:** `0 <= times.length <= 1000`. A gap exactly equal to `minGap` is accepted.
- **Example:**

  ```text
  Input:  acceptedPresses([0, 100, 250, 300, 600], 200)
  Output: 3
  Input:  acceptedPresses([0, 150, 300], 200)
  Output: 2
  Input:  acceptedPresses([], 200)
  Output: 0
  ```

- **Explanation:** In the first call 0 is accepted, 100 is rejected (only 100 after 0), 250 is accepted (250 after 0), 300 is rejected (50 after 250) and 600 is accepted (350 after 250). In the second call 300 is measured from the last **accepted** press at 0, not from the rejected press at 150.
- **Hints:**
  - **Hint 1:** Which earlier press do you compare with: the one just before, or the last one you accepted?
  - **Hint 2:** Update `lastAccepted` only when a press is accepted.
  - **Hint 3:** If `lastAccepted === null || time - lastAccepted >= minGap` then add 1 to the counter and set `lastAccepted = time`.
- **Starter code:**

  ```js
  function acceptedPresses(times, minGap) {
    // TODO: count the presses that are at least minGap after the last accepted press
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Login Lock

- **Difficulty:** Intermediate
- **Concepts:** a mode (state machine), a counter that resets, handling events by state
- **Problem description:** An account starts `'open'`. Each login attempt is `true` (right password) or `false` (wrong). While the account is open, a right password counts as a successful login and **resets the failure counter to 0**, and a wrong password adds 1 to the failure counter. After **3 wrong attempts in a row** the account becomes `'locked'`. Once locked, every later attempt is ignored, even a correct one. Write `loginOutcome` so that it returns an object `{ status, logins }` with the final status and the number of successful logins. Write the rules as a table first: the state decides what each event does.
- **Input:** `attempts`, an array of booleans.
- **Output:** `{ status: 'open' or 'locked', logins: number }`.
- **Constraints:** `0 <= attempts.length <= 1000`.
- **Example:**

  ```text
  Input:  loginOutcome([false, false, true, false, false, true])
  Output: { status: 'open', logins: 2 }
  Input:  loginOutcome([false, false, false, true])
  Output: { status: 'locked', logins: 0 }
  Input:  loginOutcome([])
  Output: { status: 'open', logins: 0 }
  ```

- **Explanation:** In the first call each pair of failures is cleared by a success before a third failure arrives. In the second call the third failure locks the account, so the final `true` is ignored and `logins` stays 0.
- **Hints:**
  - **Hint 1:** Which three things must you remember between attempts?
  - **Hint 2:** Put one outer `if` on the state: do something only when `status === 'open'`.
  - **Hint 3:** Inside it: `true` means `logins + 1` and `failures = 0`; `false` means `failures + 1`, and if `failures === 3` then `status = 'locked'`.
- **Starter code:**

  ```js
  function loginOutcome(attempts) {
    // TODO: track status, failures and logins; return { status, logins }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Inside the Quotes

- **Difficulty:** Intermediate
- **Concepts:** a two-state machine used as a switch
- **Problem description:** Write `charactersInsideQuotes` so that it counts the characters that sit **between** double quotes. A double quote `"` flips a switch: outside becomes inside, and inside becomes outside. The quote characters themselves are not counted, and every other character is counted only while the switch is on. If a quote is never closed, everything after it still counts. Keep two state variables: a flag `inside` and a counter.
- **Input:** `text`, a string that may contain double quote characters.
- **Output:** how many characters are inside quotes.
- **Constraints:** `0 <= text.length <= 1000`. Treat every `"` as a quote, with no escapes.
- **Example:**

  ```text
  Input:  charactersInsideQuotes('say "hello" and "bye"')
  Output: 8
  Input:  charactersInsideQuotes('"open')
  Output: 4
  Input:  charactersInsideQuotes('no quotes')
  Output: 0
  ```

- **Explanation:** In the first call `hello` has 5 characters and `bye` has 3, so the answer is 8. In `'"open'` the quote opens a section that never closes, so `o`, `p`, `e`, `n` all count. Text without quotes never turns the switch on.
- **Hints:**
  - **Hint 1:** What does the program need to remember as it moves along the text?
  - **Hint 2:** On a quote, flip the flag (`inside = !inside`) and count nothing. On any other character, count it only if `inside` is `true`.
  - **Hint 3:** `inside = false`, `count = 0`; for each character: if it is `'"'` then flip; else if `inside` then `count = count + 1`.
- **Starter code:**

  ```js
  function charactersInsideQuotes(text) {
    // TODO: count the characters that are between pairs of double quotes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Trimmed Average

- **Difficulty:** Intermediate
- **Concepts:** four state variables in one pass
- **Problem description:** In a diving contest the judges' scores are averaged **after throwing away the single highest and the single lowest score**. Write `trimmedAverage` so that it returns that average using only **one loop**. Keep four state variables: `total`, `count`, `smallest` and `largest`. After the loop the average of the remaining scores is `(total - smallest - largest) / (count - 2)`. If the highest or lowest value occurs more than once, only **one copy** of each is removed.
- **Input:** `scores`, an array of numbers.
- **Output:** the average of the scores after removing one highest and one lowest.
- **Constraints:** `3 <= scores.length <= 1000`. The tests use values whose averages are exact.
- **Example:**

  ```text
  Input:  trimmedAverage([9, 5, 7, 10, 2])
  Output: 7
  Input:  trimmedAverage([4, 4, 4])
  Output: 4
  Input:  trimmedAverage([6, 6, 10, 2])
  Output: 6
  ```

- **Explanation:** For `[9, 5, 7, 10, 2]` the total is 33, the smallest is 2 and the largest is 10, so the remaining three scores total 21 and the average is `21 / 3 = 7`. For `[4, 4, 4]` one 4 is removed from each end and the single 4 left is the answer.
- **Hints:**
  - **Hint 1:** Which four facts do you need after the loop, and what does each start as?
  - **Hint 2:** The smallest and the largest both start from the first score, as in Problem 13.
  - **Hint 3:** Each trip: `total = total + score`, `count = count + 1`, and update `smallest` and `largest` with two separate `if` statements.
- **Starter code:**

  ```js
  function trimmedAverage(scores) {
    // TODO: one pass keeping total, count, smallest and largest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Alert Cooldown

- **Difficulty:** Medium
- **Concepts:** a countdown timer as state, counter
- **Problem description:** A monitor raises an **alert** whenever a reading is above `limit`, but to avoid a flood of alerts it then stays quiet: after an alert, the next `cooldown` readings are **ignored**, even if they are above the limit. Write `countAlerts` so that it returns how many alerts are raised. Keep a counter `alerts` and a countdown `quietLeft` that starts at 0. While `quietLeft` is above 0 the reading is skipped and the countdown goes down by 1. Otherwise an over-limit reading raises an alert and sets the countdown to `cooldown`.
- **Input:** `readings`, an array of numbers; `limit`, the alert threshold; `cooldown`, a whole number of readings to ignore after an alert.
- **Output:** the number of alerts raised.
- **Constraints:** `0 <= readings.length <= 1000`, `0 <= cooldown <= 100`. A reading equal to `limit` does not raise an alert.
- **Example:**

  ```text
  Input:  countAlerts([5, 9, 9, 3, 9, 9, 9], 8, 2)
  Output: 2
  Input:  countAlerts([9, 9, 9, 9, 9], 8, 1)
  Output: 3
  Input:  countAlerts([9, 9, 9, 9], 8, 0)
  Output: 4
  ```

- **Explanation:** In the first call the first 9 (position 1) raises an alert and silences the next two readings (9 and 3). The 9 at position 4 raises the second alert and silences the last two. With a cooldown of 0 nothing is ever silenced, so all four readings raise alerts.
- **Hints:**
  - **Hint 1:** Which fact do you need to remember between readings besides the number of alerts?
  - **Hint 2:** Decide first whether you are in the quiet period. Only if you are not do you look at the reading.
  - **Hint 3:** For each reading: if `quietLeft` is above 0, subtract 1 from it. Otherwise, if the reading is above `limit`, add 1 to `alerts` and set `quietLeft` to `cooldown`.
- **Starter code:**

  ```js
  function countAlerts(readings, limit, cooldown) {
    // TODO: count alerts, ignoring `cooldown` readings after each one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Direction Changes

- **Difficulty:** Medium
- **Concepts:** remembering the last direction, ignoring flat steps
- **Problem description:** A hiker's path is a list of heights. Between neighbours the path goes **up**, **down** or stays **flat**. Write `directionChanges` so that it returns how many times the path **switches** between going up and going down. Flat steps are ignored: they neither count as a switch nor reset anything. So `[1, 3, 2, 2, 5]` goes up, down, (flat), up, which is two switches. Keep a state variable `lastDirection` that starts as `'none'` and holds the most recent non-flat direction.
- **Input:** `heights`, an array of numbers.
- **Output:** the number of direction switches.
- **Constraints:** `0 <= heights.length <= 1000`.
- **Example:**

  ```text
  Input:  directionChanges([1, 3, 2, 2, 5])
  Output: 2
  Input:  directionChanges([1, 3, 2, 4, 1])
  Output: 3
  Input:  directionChanges([4, 4, 4])
  Output: 0
  ```

- **Explanation:** In the first call the steps are up, down, flat, up. Going from up to down is one switch, and down to up (the flat step in between changes nothing) is another. In `[4, 4, 4]` every step is flat, so no direction is ever set.
- **Hints:**
  - **Hint 1:** For each neighbour pair, which three words can describe the step?
  - **Hint 2:** A step that is not flat is a switch only if a direction has already been set **and** the new direction is different.
  - **Hint 3:** Whenever the step is not flat, after the check, store it: `lastDirection = direction`.
- **Starter code:**

  ```js
  function directionChanges(heights) {
    // TODO: count the switches between going up and going down (ignore flat steps)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Compress Runs

- **Difficulty:** Medium
- **Concepts:** a current run (character and length), flushing the final run
- **Problem description:** Write `compressRuns` so that it replaces each run of the same character with that character followed by the length of the run, so `'aaabcc'` becomes `'a3b1c2'`. Keep three state variables: `result` (the text so far), `runCharacter` (the character of the run being counted) and `runLength`. When a **different** character appears, the run has ended: append `runCharacter` and `runLength` to `result`, then start a new run. The last run has no different character after it, so append it **after the loop**.
- **Input:** `text`, a string.
- **Output:** the compressed string, or `''` for an empty string.
- **Constraints:** `0 <= text.length <= 1000`. The text contains no digits.
- **Example:**

  ```text
  Input:  compressRuns('aaabcc')
  Output: 'a3b1c2'
  Input:  compressRuns('z')
  Output: 'z1'
  Input:  compressRuns('')
  Output: ''
  ```

- **Explanation:** In `'aaabcc'` there are three `a`, one `b` and two `c`. A single character such as `'z'` is a run of length 1, so it is written `z1`. An empty string has no runs.
- **Hints:**
  - **Hint 1:** What do you know when a run ends, and what must you do at that moment?
  - **Hint 2:** Start `runCharacter` as the first character with `runLength` 0, then treat every character, including the first, in the same loop.
  - **Hint 3:** If `character === runCharacter` then `runLength = runLength + 1`; otherwise append the old run, set `runCharacter = character` and `runLength = 1`. After the loop append the last run.
- **Starter code:**

  ```js
  function compressRuns(text) {
    // TODO: write each run as its character followed by its length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Maximum Ascending Sum

- **Difficulty:** Medium
- **Concepts:** a running sum that resets when the order breaks, best so far
- **Problem description:** An **ascending run** is a stretch of neighbouring numbers where each is **strictly greater** than the one before it. Write `maxAscendingSum` so that it returns the largest **sum** of any ascending run. A single number is a run of length 1. Keep three state variables: `runSum` (the sum of the run that is open), `previous` and `best`. If the current value is bigger than `previous`, add it to `runSum`; otherwise the run is broken, and a new run starts with this value alone. An empty list returns 0.
- **Input:** `values`, an array of positive whole numbers.
- **Output:** the greatest sum of an ascending run.
- **Constraints:** `0 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  maxAscendingSum([10, 20, 30, 5, 10, 50])
  Output: 65
  Input:  maxAscendingSum([12, 17, 15, 13, 10, 11, 12])
  Output: 33
  Input:  maxAscendingSum([3, 3, 3])
  Output: 3
  ```

- **Explanation:** In the first call the runs are `10, 20, 30` (sum 60) and `5, 10, 50` (sum 65). In the second call the best run is `10, 11, 12` with sum 33. Equal neighbours do not ascend, so each 3 is its own run.
- **Hints:**
  - **Hint 1:** What is the difference between "the run still open" and "the best run seen"?
  - **Hint 2:** When the order breaks, `runSum` becomes the current value, not 0, because the new run already contains it.
  - **Hint 3:** After updating `runSum` on each trip, compare it with `best`, then set `previous = value`.
- **Starter code:**

  ```js
  function maxAscendingSum(values) {
    // TODO: return the largest sum of a strictly ascending run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Minimum Start Value

- **Difficulty:** Medium
- **Concepts:** the lowest point of a running total
- **Problem description:** A game character starts with some health, a whole number of at least 1. A list of events then changes the health: a positive number heals and a negative number hurts. The health must **stay at least 1 after every event**. Write `minimumStartValue` so that it returns the **smallest** starting health that makes this true. Do not try start values one by one. Instead track `total`, the change in health so far, and `lowest`, the lowest value `total` ever reaches. Before any event `total` is 0, so `lowest` starts at 0.
- **Input:** `changes`, an array of whole numbers (events in order).
- **Output:** the smallest valid starting health (at least 1).
- **Constraints:** `0 <= changes.length <= 1000`.
- **Example:**

  ```text
  Input:  minimumStartValue([-3, 2, -3, 4, 2])
  Output: 5
  Input:  minimumStartValue([1, 2])
  Output: 1
  Input:  minimumStartValue([-5])
  Output: 6
  ```

- **Explanation:** In the first call the running totals are -3, -1, -4, 0, 2, and the lowest is -4. A start of 5 gives health 2, 4, 1, 5, 7, which never drops below 1, and 4 would reach 0. In `[1, 2]` the totals never go below the starting 0, so a start of 1 is enough.
- **Hints:**
  - **Hint 1:** Where is the danger? Which single moment decides the minimum start?
  - **Hint 2:** If the lowest total is `lowest`, the health at that moment is `start + lowest`, and it must be at least 1.
  - **Hint 3:** Track `total` and `lowest` in one loop. The answer is `1 - lowest`, which is at least 1 because `lowest` is never above 0.
- **Starter code:**

  ```js
  function minimumStartValue(changes) {
    // TODO: return the smallest starting health that never falls below 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Mountain Array

- **Difficulty:** Medium
- **Concepts:** a three-state machine, early `return false`
- **Problem description:** A list of heights is a **mountain** if it **strictly rises** for at least one step and then **strictly falls** for at least one step, with nothing else: no flat steps, no starting by falling, no rising again after falling. Write `isMountain` so that it returns `true` for a mountain and `false` otherwise. Use a state variable with three modes: `'start'` (no step seen yet), `'rising'` and `'falling'`. The rules are: in `'start'` a rise moves to `'rising'` and a fall is a failure; in `'rising'` a rise stays and a fall moves to `'falling'`; in `'falling'` a fall stays and a rise is a failure. Any flat step is a failure. The list is a mountain only if it **ends** in `'falling'`.
- **Input:** `heights`, an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= heights.length <= 1000`.
- **Example:**

  ```text
  Input:  isMountain([1, 3, 5, 4, 2])
  Output: true
  Input:  isMountain([1, 2, 3])
  Output: false
  Input:  isMountain([1, 3, 3, 2])
  Output: false
  ```

- **Explanation:** `[1, 3, 5, 4, 2]` rises twice, then falls twice, and ends in `'falling'`. `[1, 2, 3]` never falls, so it ends in `'rising'`. `[1, 3, 3, 2]` has a flat step, which is always a failure.
- **Hints:**
  - **Hint 1:** Draw the three states as boxes and write the allowed moves between them before you code.
  - **Hint 2:** Compare each height with the one before it. Handle the flat case first, then use an `if / else if` on the state.
  - **Hint 3:** After the loop, return `state === 'falling'`. This also rejects lists with fewer than two heights.
- **Starter code:**

  ```js
  function isMountain(heights) {
    // TODO: use a state that is 'start', 'rising' or 'falling'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Longest Ones After One Flip

- **Difficulty:** Medium
- **Concepts:** two run lengths either side of a zero, a flag
- **Problem description:** A list contains only `0` and `1`. You may change **at most one** `0` into a `1`. Write `longestOnesWithOneFlip` so that it returns the length of the longest run of consecutive `1` values you can get that way. Do it in one pass with these state variables: `currentRun` (the number of `1` values since the last `0`), `beforeZero` (the length of the run of `1` values that came **before** the most recent `0`), a flag `seenZero`, and `best`. Flipping the most recent `0` joins the two runs, so the possible length at any moment is `beforeZero + 1 + currentRun` (and just `currentRun` if no `0` has appeared).
- **Input:** `bits`, an array of `0` and `1`.
- **Output:** the longest run of `1` values possible after at most one flip.
- **Constraints:** `0 <= bits.length <= 1000`. The answer cannot be longer than the list.
- **Example:**

  ```text
  Input:  longestOnesWithOneFlip([1, 1, 0, 1, 1, 1])
  Output: 6
  Input:  longestOnesWithOneFlip([0, 0, 1])
  Output: 2
  Input:  longestOnesWithOneFlip([1, 1])
  Output: 2
  ```

- **Explanation:** In the first call flipping the `0` joins a run of 2 and a run of 3 into one run of 6. In `[0, 0, 1]` flipping the second `0` gives `[0, 1, 1]`, a run of 2. In `[1, 1]` there is no `0`, so the answer is 2.
- **Hints:**
  - **Hint 1:** A `1` extends the current run. What must happen to the two run lengths when a `0` arrives?
  - **Hint 2:** On a `0`, `beforeZero` takes the old `currentRun`, `currentRun` resets to 0, and `seenZero` becomes `true`.
  - **Hint 3:** After each bit compute `possible`: `currentRun` if no zero has been seen, otherwise `beforeZero + 1 + currentRun`. Keep the largest in `best`.
- **Starter code:**

  ```js
  function longestOnesWithOneFlip(bits) {
    // TODO: one pass with currentRun, beforeZero, seenZero and best
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Best Stretch

- **Difficulty:** Medium
- **Concepts:** an accumulator that resets when it hurts, best so far (a famous one-pass idea)
- **Problem description:** A shop records its profit or loss each day. Write `bestStretch` so that it returns the **largest total** that any run of **consecutive days** adds up to. The run must contain at least one day. Use two state variables: `stretchSum`, the best total of a stretch that **ends at today**, and `best`, the best total seen so far. The key idea: if `stretchSum` is negative, carrying it forward can only make things worse, so drop it and start a new stretch at today. Otherwise add today to it.
- **Input:** `changes`, an array of whole numbers (profit positive, loss negative).
- **Output:** the largest sum of a non-empty run of consecutive items.
- **Constraints:** `1 <= changes.length <= 1000`. The answer may be negative.
- **Example:**

  ```text
  Input:  bestStretch([-2, 1, -3, 4, -1, 2, 1, -5, 4])
  Output: 6
  Input:  bestStretch([-3, -1, -2])
  Output: -1
  Input:  bestStretch([5])
  Output: 5
  ```

- **Explanation:** In the first call the best run is `4, -1, 2, 1`, which adds up to 6. When every number is negative the best run is the single least-bad day, here -1, so the box must not start at 0.
- **Hints:**
  - **Hint 1:** For each day, what are the only two choices for the stretch that ends there?
  - **Hint 2:** Start a new stretch at today if the stretch so far is below 0. Otherwise extend it.
  - **Hint 3:** Start both `stretchSum` and `best` from the first item, loop from position 1, and update `best` after every trip.
- **Starter code:**

  ```js
  function bestStretch(changes) {
    // TODO: return the largest sum of consecutive items (at least one item)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Majority Vote

- **Difficulty:** Medium
- **Concepts:** a candidate and a counter that cancels, one pass
- **Problem description:** In an election the winner has **more than half** of all the votes, and you are guaranteed that such a winner exists. Write `majorityElement` so that it returns that value using **one pass and two state variables**, with no counting table. Keep a `candidate` and a `count`. Each vote for the candidate adds 1 to `count`. A vote for anyone else cancels one: subtract 1. When `count` is 0 the next vote becomes the new candidate. Because the winner has more than half the votes, the others can cancel at most as many votes as they have, and the winner is left standing.
- **Input:** `votes`, an array of values (numbers or strings) in which one value appears more than `votes.length / 2` times.
- **Output:** the majority value.
- **Constraints:** `1 <= votes.length <= 1000`, and a majority value always exists.
- **Example:**

  ```text
  Input:  majorityElement([3, 3, 4, 2, 3, 3, 1])
  Output: 3
  Input:  majorityElement([2, 2, 1, 1, 2])
  Output: 2
  Input:  majorityElement([7])
  Output: 7
  ```

- **Explanation:** In `[2, 2, 1, 1, 2]` the candidate is 2 with count 2, the two 1 values cancel it down to 0, and the last 2 becomes the candidate again. The 2 appears 3 times out of 5, which is more than half.
- **Hints:**
  - **Hint 1:** Think of each vote for someone else as cancelling one vote for the candidate.
  - **Hint 2:** Check `count === 0` first: that is when a new candidate is chosen.
  - **Hint 3:** If `count === 0` then `candidate = vote` and `count = 1`; else if `vote === candidate` then `count + 1`; else `count - 1`. Return `candidate`.
- **Starter code:**

  ```js
  function majorityElement(votes) {
    // TODO: keep a candidate and a count; the value left standing is the majority
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Account Summary

- **Difficulty:** Medium
- **Concepts:** four state variables working together, a rule that depends on state
- **Problem description:** Write `summariseAccount` so that it replays a list of bank transactions and returns a summary object. A positive amount is a deposit and a negative amount is a withdrawal. A withdrawal that would take the balance **below 0** is **declined**: it is counted but changes nothing. Return `{ balance, declined, highest, lowest }`: the final balance, the number of declined transactions, and the highest and lowest balance the account ever had, **including the starting balance**. The decision to decline depends on the current state, and the best-so-far boxes must only react to transactions that were actually applied.
- **Input:** `startingBalance`, a number of 0 or more; `transactions`, an array of numbers.
- **Output:** an object with the four properties `balance`, `declined`, `highest`, `lowest`.
- **Constraints:** `0 <= transactions.length <= 1000`. A balance of exactly 0 is allowed.
- **Example:**

  ```text
  Input:  summariseAccount(100, [50, -200, -30, 20, -150])
  Output: { balance: 140, declined: 2, highest: 150, lowest: 100 }
  Input:  summariseAccount(10, [-10, 5, -5])
  Output: { balance: 0, declined: 0, highest: 10, lowest: 0 }
  Input:  summariseAccount(0, [])
  Output: { balance: 0, declined: 0, highest: 0, lowest: 0 }
  ```

- **Explanation:** In the first call the balances go 100, 150, then the -200 would give -50 and is declined, then 120, 140, then the -150 would give -10 and is declined again. The highest balance is 150 and the lowest is the starting 100.
- **Hints:**
  - **Hint 1:** Which values do the highest and lowest start from, and why is the starting balance the right choice?
  - **Hint 2:** First test whether `balance + amount < 0`. If it is, count a decline and do nothing else on this trip.
  - **Hint 3:** Otherwise apply the amount, then update `highest` and `lowest` with two separate `if` statements.
- **Starter code:**

  ```js
  function summariseAccount(startingBalance, transactions) {
    // TODO: return { balance, declined, highest, lowest }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can name the kind of a state variable and give it a start value that is also correct for an empty input.
- [ ] I can write counters, sums, products and text accumulators, and say why a product starts at 1.
- [ ] I can write "any" and "all" flags and a switch, and explain why a flag must never be set back by an `else`.
- [ ] I can track a highest, lowest or closest value with its position, starting from the first item or from `null`.
- [ ] I can compare each item with the previous one and update `previous` last.
- [ ] I can keep a current streak and a best streak, and still count a streak that runs to the end.
- [ ] I can compute running averages and guard against dividing by a count of zero.
- [ ] I can write a state machine from a rules table, including a counter that lives beside it.
- [ ] I can reset group state at the right moment and handle the last open group.
- [ ] I can draw a trace table with one column per state variable and find the first row where a column goes wrong.

## Solutions and Explanations

### Solution 01: Count Above the Limit

```js
const assert = require('node:assert/strict');

function countAboveLimit(readings, limit) {
  let count = 0;
  for (const reading of readings) {
    if (reading > limit) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countAboveLimit([3, 8, 5, 9], 5), 2);
assert.equal(countAboveLimit([5, 5], 5), 0); // equal to the limit is not above it
assert.equal(countAboveLimit([], 5), 0); // edge case: no readings
assert.equal(countAboveLimit([60, 70, 80], 50), 3); // additional test: every reading qualifies
console.log('Solution 01: all tests passed');
```

**Approach:** The counter `count` is the only state variable. It starts at 0 because no reading has been checked, lives outside the loop so it survives every trip, and is increased only inside the `if`. The comparison is `>`, not `>=`, because a reading equal to the limit is allowed.

**Dry run:** the call `countAboveLimit([3, 8, 5, 9], 5)`.

| Trip | `reading` | `reading > 5`? | `count` |
|---|---|---|---|
| start | | | 0 |
| 1 | 3 | no | 0 |
| 2 | 8 | yes | 1 |
| 3 | 5 | no | 1 |
| 4 | 9 | yes | 2 |

The function returns 2.

**Time complexity:** O(n), where n is the number of readings: each is examined once.

**Space complexity:** O(1) auxiliary. One counter, whatever the size of the input.

**Edge cases:** An empty array returns the start value 0. Writing `>=` would wrongly count the reading that equals the limit.

**Additional test:** `countAboveLimit([60, 70, 80], 50)` returns `3` (also asserted in the code above).

### Solution 02: Bill Total

```js
const assert = require('node:assert/strict');

function billTotal(prices) {
  let total = 0;
  for (const price of prices) {
    total = total + price;
  }
  return total;
}

assert.equal(billTotal([4.5, 2, 3.5]), 10);
assert.equal(billTotal([]), 0); // edge case: the start value is the answer
assert.equal(billTotal([7]), 7);
assert.equal(billTotal([0.5, 0.25, 0.25]), 1); // additional test: decimals that add exactly
console.log('Solution 02: all tests passed');
```

**Approach:** `total` is an accumulator. Zero is its start value because adding 0 changes nothing, so the first real price becomes the total. Every trip reads the old total, adds the price and stores the result in the same box.

**Dry run:** the call `billTotal([4.5, 2, 3.5])`.

| Trip | `price` | `total` |
|---|---|---|
| start | | 0 |
| 1 | 4.5 | 4.5 |
| 2 | 2 | 6.5 |
| 3 | 3.5 | 10 |

The function returns 10.

**Time complexity:** O(n), where n is the number of prices: one addition each.

**Space complexity:** O(1) auxiliary. One accumulator.

**Edge cases:** An empty order returns 0. Many decimals, such as 0.1 and 0.2, are stored with tiny errors, so real programs often work in whole pence; the prices in the tests add exactly.

**Additional test:** `billTotal([0.5, 0.25, 0.25])` returns `1` (also asserted in the code above).

### Solution 03: Multiply Them All

```js
const assert = require('node:assert/strict');

function multiplyAll(factors) {
  let product = 1;
  for (const factor of factors) {
    product = product * factor;
  }
  return product;
}

assert.equal(multiplyAll([2, 3, 4]), 24);
assert.equal(multiplyAll([]), 1); // edge case: the start value is the answer
assert.equal(multiplyAll([5, 0, 7]), 0);
assert.equal(multiplyAll([-2, 3]), -6); // additional test: a negative factor
console.log('Solution 03: all tests passed');
```

**Approach:** A product accumulator must start at `1`, the value that changes nothing when you multiply. If it started at `0`, every trip would compute `0 * factor` and the answer would always be 0. The loop has the same shape as a sum; only the start value and the operator change.

**Dry run:** the call `multiplyAll([2, 3, 4])`.

| Trip | `factor` | `product` |
|---|---|---|
| start | | 1 |
| 1 | 2 | 2 |
| 2 | 3 | 6 |
| 3 | 4 | 24 |

The function returns 24.

**Time complexity:** O(n), where n is the number of factors.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 1. A factor of 0 makes the result 0 for good, which is mathematically right.

**Additional test:** `multiplyAll([-2, 3])` returns `-6` (also asserted in the code above).

### Solution 04: Any Negative Number

```js
const assert = require('node:assert/strict');

function hasNegative(numbers) {
  let foundNegative = false;
  for (const number of numbers) {
    if (number < 0) {
      foundNegative = true;
    }
  }
  return foundNegative;
}

assert.equal(hasNegative([4, -1, 7]), true);
assert.equal(hasNegative([4, 0, 7]), false); // zero is not negative
assert.equal(hasNegative([]), false); // edge case: no evidence
assert.equal(hasNegative([-3, 5, 6]), true); // additional test: evidence on the first item
console.log('Solution 04: all tests passed');
```

**Approach:** An "any" flag starts `false` because nothing has been found. The `if` switches it to `true` when a number is below zero. There is deliberately no `else`: once a negative number has been seen, later trips must not undo that.

**Dry run:** the call `hasNegative([4, -1, 7])`.

| Trip | `number` | `number < 0`? | `foundNegative` |
|---|---|---|---|
| start | | | false |
| 1 | 4 | no | false |
| 2 | -1 | yes | true |
| 3 | 7 | no | true |

The function returns `true`.

**Time complexity:** O(n), where n is the length of the array: every item is examined.

**Space complexity:** O(1) auxiliary. One boolean.

**Edge cases:** An empty array returns `false`. The flag version looks at every item even after finding a negative one; the improved version stops early.

**Additional test:** `hasNegative([-3, 5, 6])` returns `true` (also asserted in the code above).

#### Improved approach: return as soon as one is found

```js
const assert = require('node:assert/strict');

function hasNegative(numbers) {
  for (const number of numbers) {
    if (number < 0) {
      return true;
    }
  }
  return false;
}

assert.equal(hasNegative([4, -1, 7]), true);
assert.equal(hasNegative([4, 0, 7]), false);
assert.equal(hasNegative([]), false);
console.log('Improved Solution 04: all tests passed');
```

**Trade-offs:** `return true` leaves the loop and the function at the first negative number, so the work can stop after one item, and no flag is needed. The worst case is still O(n) (no negative number at all). Keep the flag version when the answer must wait until the loop ends or is one piece of a bigger result.

### Solution 05: Everyone Passing

```js
const assert = require('node:assert/strict');

function allPassing(scores, passMark) {
  let allPass = true;
  for (const score of scores) {
    if (score < passMark) {
      allPass = false;
    }
  }
  return allPass;
}

assert.equal(allPassing([60, 75, 90], 50), true);
assert.equal(allPassing([60, 40, 90], 50), false);
assert.equal(allPassing([], 50), true); // edge case: nobody can fail
assert.equal(allPassing([50], 50), true); // additional test: equal to the pass mark passes
console.log('Solution 05: all tests passed');
```

**Approach:** An "all" flag starts `true` because no failure has been seen. The `if` looks only for **failures** and switches the flag to `false`. There is no `else` that would switch it back: a 90 after a 40 must not repair the verdict.

**Dry run:** the call `allPassing([60, 40, 90], 50)`.

| Trip | `score` | `score < 50`? | `allPass` |
|---|---|---|---|
| start | | | true |
| 1 | 60 | no | true |
| 2 | 40 | yes | false |
| 3 | 90 | no | false |

The function returns `false`.

**Time complexity:** O(n), where n is the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty class returns `true` because there is no failing score. Test `score < passMark`, not `score <= passMark`, so a score equal to the pass mark passes.

**Additional test:** `allPassing([50], 50)` returns `true` (also asserted in the code above).

### Solution 06: Highest Score

```js
const assert = require('node:assert/strict');

function highestScore(scores) {
  let highest = scores[0];
  for (let index = 1; index < scores.length; index++) {
    if (scores[index] > highest) {
      highest = scores[index];
    }
  }
  return highest;
}

assert.equal(highestScore([12, 40, 7]), 40);
assert.equal(highestScore([-5, -2, -9]), -2); // a start value of 0 would give 0 here
assert.equal(highestScore([7]), 7); // edge case: the first item is the only item
assert.equal(highestScore([3, 3, 3]), 3); // additional test: all equal
console.log('Solution 06: all tests passed');
```

**Approach:** `highest` is a best-so-far box. Its start value is the first score, a real candidate that cannot win by accident. The loop begins at position 1 because position 0 is already in the box. A later score replaces it only when it is strictly bigger.

**Dry run:** the call `highestScore([12, 40, 7])`.

| Trip (`index`) | `scores[index]` | beats `highest`? | `highest` |
|---|---|---|---|
| start | | | 12 |
| 1 | 40 | yes | 40 |
| 2 | 7 | no | 40 |

The function returns 40.

**Time complexity:** O(n), where n is the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list never enters the loop and returns that item. An empty list is excluded by the constraints (the function would return `undefined`).

**Additional test:** `highestScore([3, 3, 3])` returns `3` (also asserted in the code above).

### Solution 07: Average Mark

```js
const assert = require('node:assert/strict');

function averageMark(marks) {
  let total = 0;
  let count = 0;
  for (const mark of marks) {
    total = total + mark;
    count = count + 1;
  }
  if (count === 0) {
    return 0;
  }
  return total / count;
}

assert.equal(averageMark([60, 70, 80, 90]), 75);
assert.equal(averageMark([]), 0); // edge case: no marks, no division
assert.equal(averageMark([5]), 5);
assert.equal(averageMark([1, 2]), 1.5); // additional test: the average need not be whole
console.log('Solution 07: all tests passed');
```

**Approach:** An average needs two facts, so there are two state variables: `total` (an accumulator) and `count` (a counter). They are updated together on every trip and combined **once**, after the loop. The guard `count === 0` stops the division `0 / 0`, which would give `NaN`.

**Dry run:** the call `averageMark([60, 70, 80, 90])`.

| Trip | `mark` | `total` | `count` |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | 60 | 60 | 1 |
| 2 | 70 | 130 | 2 |
| 3 | 80 | 210 | 3 |
| 4 | 90 | 300 | 4 |

After the loop the function returns `300 / 4`, which is 75.

**Time complexity:** O(n), where n is the number of marks.

**Space complexity:** O(1) auxiliary. Two variables.

**Edge cases:** With no marks the guard returns 0 (a value the problem chose). Without the guard the function would return `NaN`.

**Additional test:** `averageMark([1, 2])` returns `1.5` (also asserted in the code above).

### Solution 08: Running Totals

```js
const assert = require('node:assert/strict');

function runningTotals(amounts) {
  const totals = [];
  let total = 0;
  for (const amount of amounts) {
    total = total + amount;
    totals.push(total);
  }
  return totals;
}

assert.deepEqual(runningTotals([5, 3, 2, 10]), [5, 8, 10, 20]);
assert.deepEqual(runningTotals([]), []); // edge case: nothing to add
assert.deepEqual(runningTotals([4]), [4]);
assert.deepEqual(runningTotals([2, -2, 2]), [2, 0, 2]); // additional test: a negative amount
console.log('Solution 08: all tests passed');
```

**Approach:** The accumulator `total` carries the sum from trip to trip, and the array `totals` collects a snapshot of it after each update. The order matters: add first, push second, so each snapshot includes the current amount. The input array is only read, never changed.

**Dry run:** the call `runningTotals([5, 3, 2, 10])`.

| Trip | `amount` | `total` | `totals` after the trip |
|---|---|---|---|
| start | | 0 | `[]` |
| 1 | 5 | 5 | `[5]` |
| 2 | 3 | 8 | `[5, 8]` |
| 3 | 2 | 10 | `[5, 8, 10]` |
| 4 | 10 | 20 | `[5, 8, 10, 20]` |

**Time complexity:** O(n), where n is the number of amounts: one addition and one push each.

**Space complexity:** O(n) total, because the returned array has n items. The auxiliary space beyond that result is O(1).

**Edge cases:** An empty input returns an empty array. Pushing before adding would save the previous total and shift every answer by one.

**Additional test:** `runningTotals([2, -2, 2])` returns `[2, 0, 2]` (also asserted in the code above).

### Solution 09: Make Initials

```js
const assert = require('node:assert/strict');

function makeInitials(names) {
  let initials = '';
  for (const name of names) {
    initials = initials + name[0];
  }
  return initials;
}

assert.equal(makeInitials(['Ada', 'Grace', 'Alan']), 'AGA');
assert.equal(makeInitials([]), ''); // edge case: the start value is the answer
assert.equal(makeInitials(['Zed']), 'Z');
assert.equal(makeInitials(['Q', 'R']), 'QR'); // additional test: one-letter names
console.log('Solution 09: all tests passed');
```

**Approach:** The text accumulator starts as `''`, the "nothing yet" value for text, so the first initial becomes the whole text. Each trip reads the first character of the name with `name[0]` and joins it onto the end. Because the left side of `+` is already text, JavaScript joins instead of adding.

**Dry run:** the call `makeInitials(['Ada', 'Grace', 'Alan'])`.

| Trip | `name` | `name[0]` | `initials` |
|---|---|---|---|
| start | | | `''` |
| 1 | `'Ada'` | `'A'` | `'A'` |
| 2 | `'Grace'` | `'G'` | `'AG'` |
| 3 | `'Alan'` | `'A'` | `'AGA'` |

**Time complexity:** O(n), where n is the number of names. Engines make appending to a string efficient.

**Space complexity:** O(n) for the returned string. Auxiliary space beyond the result is O(1).

**Edge cases:** An empty list returns `''`. A name of one letter works because `name[0]` is that letter. An empty name would give `undefined`, which the constraints rule out.

**Additional test:** `makeInitials(['Q', 'R'])` returns `'QR'` (also asserted in the code above).

### Solution 10: League Points

```js
const assert = require('node:assert/strict');

function leaguePoints(results) {
  let points = 0;
  for (const result of results) {
    if (result === 'W') {
      points = points + 3;
    } else if (result === 'D') {
      points = points + 1;
    }
  }
  return points;
}

assert.equal(leaguePoints(['W', 'D', 'L', 'W']), 7);
assert.equal(leaguePoints([]), 0); // edge case: no matches played
assert.equal(leaguePoints(['L', 'L']), 0);
assert.equal(leaguePoints(['D', 'D', 'D']), 3); // additional test: draws only
console.log('Solution 10: all tests passed');
```

**Approach:** One accumulator, `points`, but the amount added depends on the item. A win adds 3, a draw adds 1, and a loss adds nothing, so it needs no branch. The `else if` makes sure a result is counted at most once.

**Dry run:** the call `leaguePoints(['W', 'D', 'L', 'W'])`.

| Trip | `result` | Added | `points` |
|---|---|---|---|
| start | | | 0 |
| 1 | `'W'` | 3 | 3 |
| 2 | `'D'` | 1 | 4 |
| 3 | `'L'` | 0 | 4 |
| 4 | `'W'` | 3 | 7 |

**Time complexity:** O(n), where n is the number of results.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0. A misspelt letter such as `'w'` is silently worth 0, which is why the constraints promise valid letters.

**Additional test:** `leaguePoints(['D', 'D', 'D'])` returns `3` (also asserted in the code above).

### Solution 11: Count the Rises

```js
const assert = require('node:assert/strict');

function countRises(values) {
  let rises = 0;
  let previous = values[0];
  for (let index = 1; index < values.length; index++) {
    const current = values[index];
    if (current > previous) {
      rises = rises + 1;
    }
    previous = current;
  }
  return rises;
}

assert.equal(countRises([3, 5, 4, 8]), 2);
assert.equal(countRises([5, 5, 5]), 0); // equal is not a rise
assert.equal(countRises([7]), 0); // edge case: no neighbour
assert.equal(countRises([]), 0); // edge case: empty input
assert.equal(countRises([1, 2, 3, 4]), 3); // additional test: always rising
console.log('Solution 11: all tests passed');
```

**Approach:** Two state variables: the counter `rises` and the box `previous`. Position 0 has no neighbour before it, so `previous` starts as that item and the loop begins at position 1. After the comparison the last line moves `previous` forward, so on the next trip it holds "the item before".

**Dry run:** the call `countRises([3, 5, 4, 8])`.

| Trip (`index`) | `current` | `current > previous`? | `rises` | `previous` |
|---|---|---|---|---|
| start | | | 0 | 3 |
| 1 | 5 | yes | 1 | 5 |
| 2 | 4 | no | 1 | 4 |
| 3 | 8 | yes | 2 | 8 |

The function returns 2.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For an empty array `values[0]` is `undefined`, but the loop never runs, so the result is still 0. Storing `previous` before the comparison would compare each item with itself.

**Additional test:** `countRises([1, 2, 3, 4])` returns `3` (also asserted in the code above).

### Solution 12: Is It Sorted

```js
const assert = require('node:assert/strict');

function isSortedAscending(values) {
  let inOrder = true;
  let previous = values[0];
  for (let index = 1; index < values.length; index++) {
    if (values[index] < previous) {
      inOrder = false;
    }
    previous = values[index];
  }
  return inOrder;
}

assert.equal(isSortedAscending([1, 2, 2, 5]), true);
assert.equal(isSortedAscending([1, 3, 2]), false);
assert.equal(isSortedAscending([]), true); // edge case: no neighbours to compare
assert.equal(isSortedAscending([9]), true);
assert.equal(isSortedAscending([5, 4]), false); // additional test: a single descending pair
console.log('Solution 12: all tests passed');
```

**Approach:** The flag `inOrder` is an "all" flag: it starts `true` and only ever moves to `false`, when a number is smaller than its predecessor. `previous` follows along as the last line of the body. The comparison is `<` (not `<=`), so equal neighbours stay in order.

**Dry run:** the call `isSortedAscending([1, 3, 2, 4])`.

| Trip (`index`) | `values[index]` | smaller than `previous`? | `inOrder` | `previous` |
|---|---|---|---|---|
| start | | | true | 1 |
| 1 | 3 | no | true | 3 |
| 2 | 2 | yes | false | 2 |
| 3 | 4 | no | false | 4 |

The 4 in the last row does not repair the flag, because nothing ever sets it back to `true`. The function returns `false`.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays return `true`, because no pair exists. An early `return false` at the first bad pair would also work and stops sooner.

**Additional test:** `isSortedAscending([5, 4])` returns `false` (also asserted in the code above).

### Solution 13: Smallest and Largest Together

```js
const assert = require('node:assert/strict');

function smallestAndLargest(values) {
  let smallest = values[0];
  let largest = values[0];
  for (let index = 1; index < values.length; index++) {
    if (values[index] < smallest) {
      smallest = values[index];
    }
    if (values[index] > largest) {
      largest = values[index];
    }
  }
  return { smallest: smallest, largest: largest };
}

assert.deepEqual(smallestAndLargest([4, -2, 9, 3]), { smallest: -2, largest: 9 });
assert.deepEqual(smallestAndLargest([5]), { smallest: 5, largest: 5 }); // edge case: one value
assert.deepEqual(smallestAndLargest([2, 2]), { smallest: 2, largest: 2 });
assert.deepEqual(smallestAndLargest([-3, -8, -1]), { smallest: -8, largest: -1 }); // additional test: all negative
console.log('Solution 13: all tests passed');
```

**Approach:** Two independent best-so-far boxes, both started from the first value so that neither can win by accident. Each trip asks two separate questions, "is it smaller than my smallest?" and "is it larger than my largest?", with two `if` statements. The function hands back both answers in one object.

**Dry run:** the call `smallestAndLargest([4, -2, 9, 3])`.

| Trip (`index`) | `values[index]` | `smallest` | `largest` |
|---|---|---|---|
| start | | 4 | 4 |
| 1 | -2 | -2 | 4 |
| 2 | 9 | -2 | 9 |
| 3 | 3 | -2 | 9 |

**Time complexity:** O(n), where n is the number of values: one pass, two comparisons per item.

**Space complexity:** O(1) auxiliary (the returned object has a fixed size).

**Edge cases:** A single value is both the smallest and the largest. Starting the boxes at `0` would break all-positive or all-negative data.

**Additional test:** `smallestAndLargest([-3, -8, -1])` returns `{ smallest: -8, largest: -1 }` (also asserted in the code above).

### Solution 14: Position of the Highest

```js
const assert = require('node:assert/strict');

function positionOfHighest(values) {
  let highest = values[0];
  let highestPosition = 0;
  for (let index = 1; index < values.length; index++) {
    if (values[index] > highest) {
      highest = values[index];
      highestPosition = index;
    }
  }
  return highestPosition;
}

assert.equal(positionOfHighest([3, 9, 2, 9]), 1); // the first 9 wins
assert.equal(positionOfHighest([5]), 0); // edge case: one value
assert.equal(positionOfHighest([-4, -1, -8]), 1);
assert.equal(positionOfHighest([1, 2, 3, 4]), 3); // additional test: the highest is last
console.log('Solution 14: all tests passed');
```

**Approach:** Two state variables that describe one fact: the best value and where it lives. They are updated together inside the same `if`, so they can never disagree. The strict `>` means an equal later value does not replace the box, so the first highest wins.

**Dry run:** the call `positionOfHighest([3, 9, 2, 9])`.

| Trip (`index`) | `values[index]` | beats `highest`? | `highest` | `highestPosition` |
|---|---|---|---|---|
| start | | | 3 | 0 |
| 1 | 9 | yes | 9 | 1 |
| 2 | 2 | no | 9 | 1 |
| 3 | 9 | no (equal) | 9 | 1 |

The function returns 1.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One value gives position 0. Using `>=` would return the **last** highest position, 3, in the first test.

**Additional test:** `positionOfHighest([1, 2, 3, 4])` returns `3` (also asserted in the code above).

### Solution 15: Fix the Starting Value

```js
const assert = require('node:assert/strict');

function lowestPrice(prices) {
  // The old start value 0 is lower than every price, so it could never be replaced.
  let lowest = prices[0];
  for (const price of prices) {
    if (price < lowest) {
      lowest = price;
    }
  }
  return lowest;
}

assert.equal(lowestPrice([4.5, 2, 7]), 2);
assert.equal(lowestPrice([10]), 10);
assert.equal(lowestPrice([8, 3, 3, 9]), 3);
assert.equal(lowestPrice([6, 5, 4]), 4); // additional test: the lowest is last
console.log('Solution 15: all tests passed');
```

**Approach:** The bug is the start value. A "lowest" box must start as something that is a real candidate. `0` was never a price, but it was lower than every price, so it won every comparison by default. Starting from `prices[0]` fixes it. The loop still visits the first price again, which is harmless because `price < lowest` is false when they are the same number.

**Dry run:** the call `lowestPrice([4.5, 2, 7])`, buggy start (`0`) beside fixed start (`4.5`).

| Trip | `price` | buggy `lowest` | fixed `lowest` |
|---|---|---|---|
| start | | 0 | 4.5 |
| 1 | 4.5 | 0 | 4.5 |
| 2 | 2 | 0 | 2 |
| 3 | 7 | 0 | 2 |

The buggy column never changes, which is the symptom to look for: a state variable that no trip ever touches.

**Time complexity:** O(n), where n is the number of prices.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-price list returns that price. An empty list is excluded by the constraints (`prices[0]` would be `undefined`).

**Additional test:** `lowestPrice([6, 5, 4])` returns `4` (also asserted in the code above).

#### Improved approach: start from Infinity

```js
const assert = require('node:assert/strict');

function lowestPrice(prices) {
  let lowest = Infinity;
  for (const price of prices) {
    if (price < lowest) {
      lowest = price;
    }
  }
  return lowest;
}

assert.equal(lowestPrice([4.5, 2, 7]), 2);
assert.equal(lowestPrice([10]), 10);
assert.equal(lowestPrice([8, 3, 3, 9]), 3);
console.log('Improved Solution 15: all tests passed');
```

**Trade-offs:** `Infinity` is bigger than every real number, so the first price always replaces it, and the code works without looking at `prices[0]`. For an empty list it returns `Infinity`, which is a clear signal that no price was found, but a caller must remember to check for it. Starting from the first item returns `undefined` for an empty list. Neither is better in general: choose the one whose "no data" answer you want.

### Solution 16: Fix the Early Verdict

```js
const assert = require('node:assert/strict');

function containsSeven(numbers) {
  for (const number of numbers) {
    if (number === 7) {
      return true; // one 7 is enough, so answering now is safe
    }
  }
  return false; // only now have all the items been checked
}

assert.equal(containsSeven([3, 7, 1]), true);
assert.equal(containsSeven([1, 2]), false);
assert.equal(containsSeven([]), false); // edge case: nothing to find
assert.equal(containsSeven([7]), true);
assert.equal(containsSeven([1, 2, 7]), true); // additional test: the 7 is last
console.log('Solution 16: all tests passed');
```

**Approach:** The bug is the `else { return false; }`. A "yes" can be given as soon as the evidence appears, but a "no" needs every item to have been checked. In the buggy version the first item that is not 7 triggers the `else`, so the function ends after one trip. Deleting the `else` lets the loop carry on, and `return false` moves to after the loop, where it means "looked at everything, found nothing".

**Dry run:** the call `containsSeven([3, 7, 1])`, buggy beside fixed.

| Trip | `number` | `number === 7`? | Buggy version | Fixed version |
|---|---|---|---|---|
| 1 | 3 | no | `else` returns `false`: **ends** | continues |
| 2 | 7 | yes | (never reached) | returns `true` |

**Time complexity:** O(n), where n is the length of the array. The best case is O(1) when the first item is a 7.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array skips the loop and returns `false`. The buggy version also returned `false` here, which is why its mistakes only show on lists where the first item is not 7.

**Additional test:** `containsSeven([1, 2, 7])` returns `true` (also asserted in the code above).

### Solution 17: Correct Before the First Mistake

```js
const assert = require('node:assert/strict');

function correctBeforeFirstMistake(answers) {
  let correct = 0;
  for (const answer of answers) {
    if (!answer) {
      break;
    }
    correct = correct + 1;
  }
  return correct;
}

assert.equal(correctBeforeFirstMistake([true, true, false, true]), 2);
assert.equal(correctBeforeFirstMistake([true, true]), 2);
assert.equal(correctBeforeFirstMistake([false, true]), 0);
assert.equal(correctBeforeFirstMistake([]), 0); // edge case: no answers
assert.equal(correctBeforeFirstMistake([true, false, false]), 1); // additional test: later mistakes are never reached
console.log('Solution 17: all tests passed');
```

**Approach:** The counter `correct` counts forward until the first wrong answer. `!answer` means "the opposite of answer", so the `if` is true for a wrong answer, and `break` ends the loop. Because the loop ends there, nothing after the first mistake can change the counter.

**Dry run:** the call `correctBeforeFirstMistake([true, true, false, true])`.

| Trip | `answer` | What happens | `correct` |
|---|---|---|---|
| start | | | 0 |
| 1 | `true` | add 1 | 1 |
| 2 | `true` | add 1 | 2 |
| 3 | `false` | `break` | 2 |
| 4 | | never reached | 2 |

The function returns 2.

**Time complexity:** O(n) in the worst case, where n is the number of answers (no mistake at all); it stops sooner when a mistake comes early.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. An array with no `false` returns its full length. Without the `break`, the counter would also count correct answers after the first mistake (3 for the first example).

**Additional test:** `correctBeforeFirstMistake([true, false, false])` returns `1` (also asserted in the code above).

### Solution 18: Average of the Valid Readings

```js
const assert = require('node:assert/strict');

function averageOfValid(readings) {
  let total = 0;
  let count = 0;
  for (const reading of readings) {
    if (reading !== -1) {
      total = total + reading;
      count = count + 1;
    }
  }
  if (count === 0) {
    return 0;
  }
  return total / count;
}

assert.equal(averageOfValid([10, -1, 20, 30]), 20);
assert.equal(averageOfValid([-1, -1]), 0); // edge case: no valid reading, the guard answers
assert.equal(averageOfValid([]), 0);
assert.equal(averageOfValid([0, 0]), 0); // additional test: zeros are valid and counted
assert.equal(averageOfValid([5, -1]), 5);
console.log('Solution 18: all tests passed');
```

**Approach:** The same two state variables as Problem 07, but both are updated only for items that pass the test `reading !== -1`. The bad readings are skipped in the total **and** in the count, so they cannot drag the average down. The guard handles the case where everything was skipped.

**Dry run:** the call `averageOfValid([10, -1, 20, 30])`.

| Trip | `reading` | valid? | `total` | `count` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | 10 | yes | 10 | 1 |
| 2 | -1 | no | 10 | 1 |
| 3 | 20 | yes | 30 | 2 |
| 4 | 30 | yes | 60 | 3 |

After the loop the function returns `60 / 3`, which is 20.

**Time complexity:** O(n), where n is the number of readings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If every reading is `-1` the count stays 0 and the guard returns 0. Do not use `if (reading)` to skip errors: it would also skip valid readings of 0.

**Additional test:** `averageOfValid([0, 0])` returns `0` through the normal path, with a count of 2 (also asserted in the code above).

### Solution 19: Neighbour Differences

```js
const assert = require('node:assert/strict');

function neighbourDifferences(values) {
  const differences = [];
  let previous = values[0];
  for (let index = 1; index < values.length; index++) {
    differences.push(values[index] - previous);
    previous = values[index];
  }
  return differences;
}

assert.deepEqual(neighbourDifferences([3, 8, 5, 5]), [5, -3, 0]);
assert.deepEqual(neighbourDifferences([10, 4]), [-6]);
assert.deepEqual(neighbourDifferences([4]), []); // edge case: no neighbour pair
assert.deepEqual(neighbourDifferences([]), []);
assert.deepEqual(neighbourDifferences([1, 2, 4, 8]), [1, 2, 4]); // additional test: growing gaps
console.log('Solution 19: all tests passed');
```

**Approach:** `previous` remembers the item before, so each trip can subtract it from the current item and push the result. `previous` is moved forward on the last line, after its old value has been used. The loop starts at position 1 because position 0 has no item before it.

**Dry run:** the call `neighbourDifferences([3, 8, 5, 5])`.

| Trip (`index`) | `values[index]` | pushed | `previous` after |
|---|---|---|---|
| start | | | 3 |
| 1 | 8 | `8 - 3 = 5` | 8 |
| 2 | 5 | `5 - 8 = -3` | 5 |
| 3 | 5 | `5 - 5 = 0` | 5 |

The result is `[5, -3, 0]`.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(n) total for the result (n - 1 items). Auxiliary space beyond the result is O(1).

**Edge cases:** Zero or one value gives an empty array, because the loop body never runs. Subtracting in the other order (`previous - current`) would flip every sign.

**Additional test:** `neighbourDifferences([1, 2, 4, 8])` returns `[1, 2, 4]` (also asserted in the code above).

### Solution 20: Traffic Light After N Ticks

```js
const assert = require('node:assert/strict');

function lightAfterTicks(startColour, ticks) {
  let colour = startColour;
  for (let tick = 1; tick <= ticks; tick++) {
    if (colour === 'green') {
      colour = 'yellow';
    } else if (colour === 'yellow') {
      colour = 'red';
    } else if (colour === 'red') {
      colour = 'green';
    }
  }
  return colour;
}

assert.equal(lightAfterTicks('green', 4), 'yellow');
assert.equal(lightAfterTicks('red', 1), 'green');
assert.equal(lightAfterTicks('yellow', 0), 'yellow'); // edge case: no ticks
assert.equal(lightAfterTicks('yellow', 3), 'yellow'); // additional test: a full cycle returns to the start
console.log('Solution 20: all tests passed');
```

**Approach:** The state variable `colour` holds one of three names. Each tick looks at the **current** state and replaces it by the next one in the cycle, exactly as the rules table says. The `if / else if` chain is evaluated once per tick: because each branch changes `colour`, the later branches are skipped for that tick, so a colour never moves two steps.

**Dry run:** the call `lightAfterTicks('green', 4)`.

| Tick | `colour` before | Rule used | `colour` after |
|---|---|---|---|
| start | | | `'green'` |
| 1 | `'green'` | green to yellow | `'yellow'` |
| 2 | `'yellow'` | yellow to red | `'red'` |
| 3 | `'red'` | red to green | `'green'` |
| 4 | `'green'` | green to yellow | `'yellow'` |

**Time complexity:** O(ticks): one trip per tick. (A remainder trick could do it in O(1), but it hides the state machine this problem wants you to write.)

**Space complexity:** O(1) auxiliary. One string variable.

**Edge cases:** Zero ticks returns the start colour. A misspelt colour matches no branch and would be returned unchanged, which is why the constraints promise a valid name.

**Additional test:** `lightAfterTicks('yellow', 3)` returns `'yellow'` (also asserted in the code above).

### Solution 21: Join With Commas

```js
const assert = require('node:assert/strict');

function joinWithCommas(words) {
  let text = '';
  let isFirst = true;
  for (const word of words) {
    if (isFirst) {
      text = text + word;
      isFirst = false;
    } else {
      text = text + ', ' + word;
    }
  }
  return text;
}

assert.equal(joinWithCommas(['red', 'green', 'blue']), 'red, green, blue');
assert.equal(joinWithCommas(['solo']), 'solo');
assert.equal(joinWithCommas([]), ''); // edge case: nothing to join
assert.equal(joinWithCommas(['a', 'b']), 'a, b'); // additional test: the smallest list with a separator
console.log('Solution 21: all tests passed');
```

**Approach:** Two state variables: the accumulator `text` and the switch `isFirst`. On the first trip the word goes in alone and the switch is turned off. Every later trip puts the separator **before** the word, so no separator is left dangling at the end. The flag is the "state" that tells the loop which case it is in.

**Dry run:** the call `joinWithCommas(['red', 'green', 'blue'])`.

| Trip | `word` | `isFirst` before | `text` | `isFirst` after |
|---|---|---|---|---|
| start | | | `''` | true |
| 1 | `'red'` | true | `'red'` | false |
| 2 | `'green'` | false | `'red, green'` | false |
| 3 | `'blue'` | false | `'red, green, blue'` | false |

**Time complexity:** O(n), where n is the total number of characters in the words (each is copied into the text once; engines make appending efficient).

**Space complexity:** O(n) for the returned string. Auxiliary space beyond the result is O(1).

**Edge cases:** An empty list returns `''`. One word returns that word with no separator. Adding the separator **after** each word would leave `'red, green, blue, '`.

**Additional test:** `joinWithCommas(['a', 'b'])` returns `'a, b'` (also asserted in the code above).

### Solution 22: Closest to the Target

```js
const assert = require('node:assert/strict');

function closestToTarget(values, target) {
  let closest = values[0];
  let bestDistance = Math.abs(values[0] - target);
  for (let index = 1; index < values.length; index++) {
    const distance = Math.abs(values[index] - target);
    if (distance < bestDistance) {
      closest = values[index];
      bestDistance = distance;
    }
  }
  return closest;
}

assert.equal(closestToTarget([10, 4, 7, 12], 8), 7);
assert.equal(closestToTarget([5, 11], 8), 5); // tie: the first one wins
assert.equal(closestToTarget([6], 100), 6); // edge case: one value
assert.equal(closestToTarget([-3, -9, 2], -8), -9); // additional test: negatives
console.log('Solution 22: all tests passed');
```

**Approach:** The best candidate is described by **two** facts, the value and its distance from the target. Both start from the first item and both change together inside the same `if`. The comparison is on the distances, not on the values, and it is strict (`<`), so an equally close later value never replaces the earlier one.

**Dry run:** the call `closestToTarget([10, 4, 7, 12], 8)`.

| Trip (`index`) | `values[index]` | `distance` | beats `bestDistance`? | `closest` | `bestDistance` |
|---|---|---|---|---|---|
| start | | | | 10 | 2 |
| 1 | 4 | 4 | no | 10 | 2 |
| 2 | 7 | 1 | yes | 7 | 1 |
| 3 | 12 | 4 | no | 7 | 1 |

The function returns 7.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list returns that item. Comparing the values themselves (`values[index] < closest`) instead of the distances would return the smallest number, not the closest.

**Additional test:** `closestToTarget([-3, -9, 2], -8)` returns `-9` (also asserted in the code above).

### Solution 23: Smallest Positive

```js
const assert = require('node:assert/strict');

function smallestPositive(values) {
  let smallest = null;
  for (const value of values) {
    if (value > 0 && (smallest === null || value < smallest)) {
      smallest = value;
    }
  }
  return smallest;
}

assert.equal(smallestPositive([4, -2, 9, 3]), 3);
assert.equal(smallestPositive([-1, 0]), null); // nothing positive: stays null
assert.equal(smallestPositive([]), null); // edge case: empty list
assert.equal(smallestPositive([0, 5]), 5); // additional test: zero is not positive
console.log('Solution 23: all tests passed');
```

**Approach:** The first item cannot be the start candidate, because it might be negative or zero. Instead the box starts as `null`, meaning "nothing found yet", which doubles as the answer when nothing qualifies. A value may take the box only if it is positive **and** either the box is empty or the value beats it. With `&&`, the second part is checked only for positive values, and `smallest === null` is tested before `value < smallest`, so the code never compares with `null`.

**Dry run:** the call `smallestPositive([4, -2, 9, 3])`.

| Trip | `value` | positive and better? | `smallest` |
|---|---|---|---|
| start | | | `null` |
| 1 | 4 | yes (box empty) | 4 |
| 2 | -2 | no (not positive) | 4 |
| 3 | 9 | no (9 is not below 4) | 4 |
| 4 | 3 | yes (3 is below 4) | 3 |

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or a list with no positive number returns `null`. Zero is excluded because the test is `> 0`.

**Additional test:** `smallestPositive([0, 5])` returns `5` (also asserted in the code above).

### Solution 24: Running Averages

```js
const assert = require('node:assert/strict');

function runningAverages(scores) {
  const averages = [];
  let total = 0;
  let count = 0;
  for (const score of scores) {
    total = total + score;
    count = count + 1;
    averages.push(total / count);
  }
  return averages;
}

assert.deepEqual(runningAverages([2, 4, 6, 8]), [2, 3, 4, 5]);
assert.deepEqual(runningAverages([5]), [5]);
assert.deepEqual(runningAverages([]), []); // edge case: no scores
assert.deepEqual(runningAverages([10, 0]), [10, 5]); // additional test: the average can fall
console.log('Solution 24: all tests passed');
```

**Approach:** The same pair as an ordinary average, a `total` and a `count`, but the division happens **inside** the loop so that every trip contributes one answer. Because `count` is raised before the division, it is at least 1 each time, and no guard against `0 / 0` is needed.

**Dry run:** the call `runningAverages([2, 4, 6, 8])`.

| Trip | `score` | `total` | `count` | pushed (`total / count`) |
|---|---|---|---|---|
| start | | 0 | 0 | |
| 1 | 2 | 2 | 1 | 2 |
| 2 | 4 | 6 | 2 | 3 |
| 3 | 6 | 12 | 3 | 4 |
| 4 | 8 | 20 | 4 | 5 |

**Time complexity:** O(n), where n is the number of scores.

**Space complexity:** O(n) total for the result. Auxiliary space beyond the result is O(1).

**Edge cases:** An empty input returns an empty array and never divides. For averages such as `1 / 3` the stored values have tiny rounding errors, so compare decimals with a small tolerance.

**Additional test:** `runningAverages([10, 0])` returns `[10, 5]` (also asserted in the code above).

### Solution 25: Longest Streak of Goal Days

```js
const assert = require('node:assert/strict');

function longestGoalStreak(steps, goal) {
  let current = 0;
  let best = 0;
  for (const stepsToday of steps) {
    if (stepsToday >= goal) {
      current = current + 1;
    } else {
      current = 0;
    }
    if (current > best) {
      best = current;
    }
  }
  return best;
}

assert.equal(longestGoalStreak([8000, 12000, 15000, 4000, 11000], 10000), 2);
assert.equal(longestGoalStreak([10, 10, 10], 10), 3); // a run that lasts to the end is still counted
assert.equal(longestGoalStreak([1, 2], 10), 0);
assert.equal(longestGoalStreak([], 10), 0); // edge case: no days
console.log('Solution 25: all tests passed');
```

**Approach:** `current` is the run lasting right now: it grows while the goal is met and is **reset** to 0 when a day misses. `best` is the longest run so far and only ever grows. The comparison with `best` sits after the `if / else`, so it happens on every trip; a run that never breaks (like `[10, 10, 10]`) is therefore recorded as it grows.

**Dry run:** the call `longestGoalStreak([8000, 12000, 15000, 4000, 11000], 10000)`.

| Trip | `stepsToday` | goal met? | `current` | `best` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | 8000 | no | 0 | 0 |
| 2 | 12000 | yes | 1 | 1 |
| 3 | 15000 | yes | 2 | 2 |
| 4 | 4000 | no | 0 | 2 |
| 5 | 11000 | yes | 1 | 2 |

The function returns 2.

**Time complexity:** O(n), where n is the number of days.

**Space complexity:** O(1) auxiliary. Two counters.

**Edge cases:** No days, or no day meeting the goal, returns 0. If you updated `best` only at the reset (inside the `else`), the all-goal list `[10, 10, 10]` would wrongly return 0.

**Additional test:** `longestGoalStreak([10, 10, 10], 10)` returns `3` (also asserted in the code above).

### Solution 26: Streak Ending Today

```js
const assert = require('node:assert/strict');

function streakEndingToday(practised) {
  let current = 0;
  for (const didPractise of practised) {
    if (didPractise) {
      current = current + 1;
    } else {
      current = 0;
    }
  }
  return current;
}

assert.equal(streakEndingToday([true, false, true, true]), 2);
assert.equal(streakEndingToday([true, false]), 0); // the last day was missed
assert.equal(streakEndingToday([]), 0); // edge case: no days
assert.equal(streakEndingToday([true, true, true]), 3); // additional test: no miss at all
console.log('Solution 26: all tests passed');
```

**Approach:** Only the **current** streak matters, so there is no `best` box. Each `true` extends the run and each `false` resets it. After the last item `current` holds the run that was still going, which is exactly the streak that ends today.

**Dry run:** the call `streakEndingToday([true, false, true, true])`.

| Trip | `didPractise` | `current` |
|---|---|---|
| start | | 0 |
| 1 | `true` | 1 |
| 2 | `false` | 0 |
| 3 | `true` | 1 |
| 4 | `true` | 2 |

The function returns 2.

**Time complexity:** O(n), where n is the number of days: every day is visited.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0. A list whose last item is `false` returns 0, because the reset happens on the final trip.

**Additional test:** `streakEndingToday([true, true, true])` returns `3` (also asserted in the code above).

#### Improved approach: scan backwards

```js
const assert = require('node:assert/strict');

function streakEndingToday(practised) {
  let streak = 0;
  for (let index = practised.length - 1; index >= 0; index--) {
    if (!practised[index]) {
      break;
    }
    streak = streak + 1;
  }
  return streak;
}

assert.equal(streakEndingToday([true, false, true, true]), 2);
assert.equal(streakEndingToday([true, false]), 0);
assert.equal(streakEndingToday([]), 0);
console.log('Improved Solution 26: all tests passed');
```

**Trade-offs:** Starting at the end and stopping at the first `false` looks only at the days in the streak itself, so a long history with a short streak costs almost nothing. The forward version always reads the whole list. Both are O(n) in the worst case (when every day was practised); the backward version is usually faster.

### Solution 27: Purchases Within Budget

```js
const assert = require('node:assert/strict');

function purchasesWithinBudget(prices, budget) {
  let spent = 0;
  let bought = 0;
  for (const price of prices) {
    if (spent + price > budget) {
      break;
    }
    spent = spent + price;
    bought = bought + 1;
  }
  return bought;
}

assert.equal(purchasesWithinBudget([20, 30, 10, 50], 70), 3);
assert.equal(purchasesWithinBudget([20, 60, 5], 70), 1); // stops for good: the 5 is never reached
assert.equal(purchasesWithinBudget([80], 70), 0);
assert.equal(purchasesWithinBudget([], 70), 0); // edge case: nothing to buy
assert.equal(purchasesWithinBudget([30, 40], 70), 2); // additional test: spends exactly the budget
console.log('Solution 27: all tests passed');
```

**Approach:** `spent` is an accumulator and `bought` a counter, and they change together. The question "does it fit?" is asked about `spent + price` **before** either box is updated, because after the update it would be too late to refuse the item. `break` ends the whole loop at the first item that does not fit.

**Dry run:** the call `purchasesWithinBudget([20, 30, 10, 50], 70)`.

| Trip | `price` | `spent + price` | fits (`<= 70`)? | `spent` | `bought` |
|---|---|---|---|---|---|
| start | | | | 0 | 0 |
| 1 | 20 | 20 | yes | 20 | 1 |
| 2 | 30 | 50 | yes | 50 | 2 |
| 3 | 10 | 60 | yes | 60 | 3 |
| 4 | 50 | 110 | no, `break` | 60 | 3 |

The function returns 3.

**Time complexity:** O(n) in the worst case, where n is the number of prices; it often stops sooner.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The test is `>`, so a total exactly equal to the budget still fits. If you used `continue` instead of `break`, the shopper would skip the item and carry on, which is a different problem.

**Additional test:** `purchasesWithinBudget([30, 40], 70)` returns `2` (also asserted in the code above).

### Solution 28: Alternating Sum

```js
const assert = require('node:assert/strict');

function alternatingSum(values) {
  let total = 0;
  let addNext = true;
  for (const value of values) {
    if (addNext) {
      total = total + value;
    } else {
      total = total - value;
    }
    addNext = !addNext;
  }
  return total;
}

assert.equal(alternatingSum([10, 4, 3, 1]), 8);
assert.equal(alternatingSum([5]), 5);
assert.equal(alternatingSum([]), 0); // edge case: nothing to add
assert.equal(alternatingSum([1, 2, 3]), 2); // additional test: odd length ends with an addition
console.log('Solution 28: all tests passed');
```

**Approach:** Two state variables: the accumulator `total` and the switch `addNext`. The switch is read at the start of the trip to decide the operation and flipped at the end with `!`, so it alternates `true`, `false`, `true`, and so on. The sign pattern comes from the state, not from the position.

**Dry run:** the call `alternatingSum([10, 4, 3, 1])`.

| Trip | `value` | `addNext` before | `total` | `addNext` after |
|---|---|---|---|---|
| start | | | 0 | true |
| 1 | 10 | true | 10 | false |
| 2 | 4 | false | 6 | true |
| 3 | 3 | true | 9 | false |
| 4 | 1 | false | 8 | true |

The function returns 8.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. Forgetting the flip line adds every value (the flag never changes).

**Additional test:** `alternatingSum([1, 2, 3])` returns `2` (also asserted in the code above).

### Solution 29: Peak Occupancy

```js
const assert = require('node:assert/strict');

function peakOccupancy(events) {
  let inside = 0;
  let peak = 0;
  for (const event of events) {
    if (event === 'in') {
      inside = inside + 1;
    } else if (event === 'out') {
      inside = inside - 1;
    }
    if (inside > peak) {
      peak = inside;
    }
  }
  return peak;
}

assert.equal(peakOccupancy(['in', 'in', 'out', 'in', 'in', 'out']), 3);
assert.equal(peakOccupancy(['in', 'out']), 1);
assert.equal(peakOccupancy([]), 0); // edge case: no events
assert.equal(peakOccupancy(['in', 'in', 'in']), 3); // additional test: nobody leaves
console.log('Solution 29: all tests passed');
```

**Approach:** `inside` is the number of cars **now**, which rises and falls. `peak` is a best-so-far box that remembers the highest value `inside` ever had. The comparison runs after the update on every trip, so the highest moment is never missed. Zero is a safe start for both, because the car park really is empty at the start.

**Dry run:** the call `peakOccupancy(['in', 'in', 'out', 'in', 'in', 'out'])`.

| Trip | `event` | `inside` | `peak` |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | `'in'` | 1 | 1 |
| 2 | `'in'` | 2 | 2 |
| 3 | `'out'` | 1 | 2 |
| 4 | `'in'` | 2 | 2 |
| 5 | `'in'` | 3 | 3 |
| 6 | `'out'` | 2 | 3 |

The function returns 3.

**Time complexity:** O(n), where n is the number of events.

**Space complexity:** O(1) auxiliary. Two counters.

**Edge cases:** No events returns 0. Returning `inside` instead of `peak` would give the number of cars at the **end** (2), not the busiest moment.

**Additional test:** `peakOccupancy(['in', 'in', 'in'])` returns `3` (also asserted in the code above).

### Solution 30: Volume Control

```js
const assert = require('node:assert/strict');

function finalVolume(startVolume, presses) {
  let volume = startVolume;
  for (const press of presses) {
    if (press === 'up' && volume < 10) {
      volume = volume + 1;
    } else if (press === 'down' && volume > 0) {
      volume = volume - 1;
    }
  }
  return volume;
}

assert.equal(finalVolume(5, ['up', 'up', 'down']), 6);
assert.equal(finalVolume(9, ['up', 'up', 'up']), 10);
assert.equal(finalVolume(1, ['down', 'down']), 0);
assert.equal(finalVolume(3, []), 3); // edge case: no presses
assert.equal(finalVolume(10, ['up', 'down']), 9); // additional test: an ignored press, then a normal one
console.log('Solution 30: all tests passed');
```

**Approach:** The counter `volume` has a floor of 0 and a ceiling of 10. Each press is allowed to change it only when the limit has not been reached, so the condition combines the **press** and the **current value** with `&&`. A press that fails its test falls through both branches and changes nothing.

**Dry run:** the call `finalVolume(9, ['up', 'up', 'up'])`.

| Trip | `press` | `volume < 10`? | `volume` |
|---|---|---|---|
| start | | | 9 |
| 1 | `'up'` | yes (9) | 10 |
| 2 | `'up'` | no (10) | 10 |
| 3 | `'up'` | no (10) | 10 |

The function returns 10.

**Time complexity:** O(n), where n is the number of presses.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No presses returns the start volume. Changing the volume first and clamping afterwards also works, but testing the limit **before** the change is the pattern that scales to bigger rules.

**Additional test:** `finalVolume(10, ['up', 'down'])` returns `9` (also asserted in the code above).

### Solution 31: Heat Then Cold

```js
const assert = require('node:assert/strict');

function heatThenCold(temperatures) {
  let sawHeat = false;
  for (const temperature of temperatures) {
    if (sawHeat && temperature <= 10) {
      return true;
    }
    if (temperature >= 30) {
      sawHeat = true;
    }
  }
  return false;
}

assert.equal(heatThenCold([25, 31, 20, 9]), true);
assert.equal(heatThenCold([8, 32, 20]), false); // the frost came first
assert.equal(heatThenCold([30]), false); // edge case: one day cannot be both
assert.equal(heatThenCold([]), false);
assert.equal(heatThenCold([30, 10]), true); // additional test: the shortest true case
console.log('Solution 31: all tests passed');
```

**Approach:** The flag `sawHeat` remembers an event from the **past**. It is an "any" flag: it starts `false` and only ever turns `true`. The cold test uses the flag, so a frost day counts only if heat came earlier. The cold check is written **before** the flag update, so a day is never compared with itself. When the cold test succeeds the function returns at once.

**Dry run:** the call `heatThenCold([25, 31, 20, 9])`.

| Trip | `temperature` | `sawHeat` before | cold and heat seen? | `sawHeat` after |
|---|---|---|---|---|
| start | | | | false |
| 1 | 25 | false | no | false |
| 2 | 31 | false | no | true |
| 3 | 20 | true | no (20 is above 10) | true |
| 4 | 9 | true | yes: return `true` | true |

**Time complexity:** O(n), where n is the number of days; it may stop sooner.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or a list that never gets hot returns `false`. Putting the flag update **above** the cold test would still work here, but the order shown is the safe habit when the two conditions could overlap.

**Additional test:** `heatThenCold([30, 10])` returns `true` (also asserted in the code above).

### Solution 32: Squeeze the Repeats

```js
const assert = require('node:assert/strict');

function squeezeRepeats(text) {
  let result = '';
  let previous = '';
  for (let index = 0; index < text.length; index++) {
    const letter = text[index];
    if (letter !== previous) {
      result = result + letter;
    }
    previous = letter;
  }
  return result;
}

assert.equal(squeezeRepeats('aaabccdd'), 'abcd');
assert.equal(squeezeRepeats('abab'), 'abab'); // repeats that are not neighbours are kept
assert.equal(squeezeRepeats(''), ''); // edge case: empty text
assert.equal(squeezeRepeats('x'), 'x');
assert.equal(squeezeRepeats('zzzz'), 'z'); // additional test: one long run
console.log('Solution 32: all tests passed');
```

**Approach:** Two state variables: the accumulator `result` and the box `previous`. The trick for the first letter is the start value `''`: no real letter equals the empty string, so the first letter always looks "different" and is added, and no special case is needed. `previous` is updated on the last line of the body, whether or not the letter was added.

**Dry run:** the call `squeezeRepeats('aaabcc')`.

| Trip (`index`) | `letter` | differs from `previous`? | `result` | `previous` |
|---|---|---|---|---|
| start | | | `''` | `''` |
| 0 | `'a'` | yes | `'a'` | `'a'` |
| 1 | `'a'` | no | `'a'` | `'a'` |
| 2 | `'a'` | no | `'a'` | `'a'` |
| 3 | `'b'` | yes | `'ab'` | `'b'` |
| 4 | `'c'` | yes | `'abc'` | `'c'` |
| 5 | `'c'` | no | `'abc'` | `'c'` |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) for the returned string. Auxiliary space beyond the result is O(1).

**Edge cases:** Empty text returns `''`. Storing `previous` only when a letter is added (inside the `if`) would work for this problem too, but updating it on every trip is the safer habit.

**Additional test:** `squeezeRepeats('zzzz')` returns `'z'` (also asserted in the code above).

### Solution 33: Second Largest

```js
const assert = require('node:assert/strict');

function secondLargest(values) {
  let largest = null;
  let second = null;
  for (const value of values) {
    if (largest === null || value > largest) {
      second = largest; // the old largest moves down first
      largest = value;
    } else if (value < largest && (second === null || value > second)) {
      second = value;
    }
  }
  return second;
}

assert.equal(secondLargest([5, 9, 9, 3]), 5);
assert.equal(secondLargest([4, 4]), null); // equal values count once
assert.equal(secondLargest([-3, -1, -7]), -3);
assert.equal(secondLargest([7]), null); // edge case: one value
assert.equal(secondLargest([]), null);
assert.equal(secondLargest([1, 2, 3, 4]), 3); // additional test: the largest keeps changing
console.log('Solution 33: all tests passed');
```

**Approach:** Two best-so-far boxes, both `null` ("nothing yet"). A new value falls into one of three cases. It may beat `largest`, and then the old largest drops into `second` **before** `largest` is overwritten; if the order were reversed the old largest would be lost. It may be smaller than `largest` but bigger than `second`, and then it replaces `second`. Or it is equal to `largest` or too small, and nothing changes.

**Dry run:** the call `secondLargest([5, 9, 9, 3])`.

| Trip | `value` | What happens | `largest` | `second` |
|---|---|---|---|---|
| start | | | `null` | `null` |
| 1 | 5 | box empty: `second = null`, `largest = 5` | 5 | `null` |
| 2 | 9 | beats 5: `second = 5`, `largest = 9` | 9 | 5 |
| 3 | 9 | equal to `largest`: nothing | 9 | 5 |
| 4 | 3 | below 9 but not above 5: nothing | 9 | 5 |

The function returns 5.

**Time complexity:** O(n), where n is the number of values: one pass.

**Space complexity:** O(1) auxiliary. (Sorting would cost O(n log n) time and does not handle repeats by itself.)

**Edge cases:** Empty, one-value and all-equal lists return `null`. The `second === null ||` part must come **before** `value > second`, so the code never compares a number with `null`.

**Additional test:** `secondLargest([1, 2, 3, 4])` returns `3` (also asserted in the code above).

### Solution 34: Count the Records

```js
const assert = require('node:assert/strict');

function countRecords(scores) {
  let highest = -Infinity;
  let records = 0;
  for (const score of scores) {
    if (score > highest) {
      records = records + 1;
      highest = score;
    }
  }
  return records;
}

assert.equal(countRecords([3, 1, 4, 1, 5, 9, 2, 6]), 4);
assert.equal(countRecords([5, 5, 5]), 1); // equal is not a new record
assert.equal(countRecords([]), 0); // edge case: no scores
assert.equal(countRecords([1, 2, 3]), 3);
assert.equal(countRecords([-5, -7, -2]), 2); // additional test: all negative, no wrong start value
console.log('Solution 34: all tests passed');
```

**Approach:** `highest` is the best so far and `records` is a counter that it drives. `-Infinity` is lower than every real number, so the first score always beats it and is counted as a record with no special case. When a score beats `highest`, two things happen together: the counter goes up and the best is replaced.

**Dry run:** the call `countRecords([3, 1, 4, 1, 5, 9, 2, 6])`.

| Trip | `score` | beats `highest`? | `records` | `highest` |
|---|---|---|---|---|
| start | | | 0 | `-Infinity` |
| 1 | 3 | yes | 1 | 3 |
| 2 | 1 | no | 1 | 3 |
| 3 | 4 | yes | 2 | 4 |
| 4 | 1 | no | 2 | 4 |
| 5 | 5 | yes | 3 | 5 |
| 6 | 9 | yes | 4 | 9 |
| 7 | 2 | no | 4 | 9 |
| 8 | 6 | no | 4 | 9 |

**Time complexity:** O(n), where n is the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No scores returns 0. Starting `highest` at `0` would miss the first record of an all-negative list such as `[-5, -7, -2]`.

**Additional test:** `countRecords([-5, -7, -2])` returns `2` (also asserted in the code above).

### Solution 35: Busiest Day

```js
const assert = require('node:assert/strict');

function busiestDay(sales) {
  if (sales.length === 0) {
    return null;
  }
  let currentDay = sales[0].day;
  let dayTotal = 0;
  let bestDay = null;
  let bestTotal = -1; // amounts are never negative, so any real total beats this
  for (const sale of sales) {
    if (sale.day !== currentDay) {
      // the previous day has ended: use its total, then reset
      if (dayTotal > bestTotal) {
        bestDay = currentDay;
        bestTotal = dayTotal;
      }
      currentDay = sale.day;
      dayTotal = 0;
    }
    dayTotal = dayTotal + sale.amount;
  }
  // the last day has no later record to end it
  if (dayTotal > bestTotal) {
    bestDay = currentDay;
    bestTotal = dayTotal;
  }
  return bestDay;
}

const week = [
  { day: 1, amount: 5 },
  { day: 1, amount: 3 },
  { day: 2, amount: 10 },
  { day: 3, amount: 2 },
  { day: 3, amount: 1 },
];
assert.equal(busiestDay(week), 2);
assert.equal(busiestDay([{ day: 1, amount: 4 }, { day: 2, amount: 4 }]), 1); // tie: the earlier day wins
assert.equal(busiestDay([]), null); // edge case: no sales
assert.equal(busiestDay([{ day: 1, amount: 1 }, { day: 2, amount: 9 }]), 2); // additional test: the last day wins
console.log('Solution 35: all tests passed');
```

**Approach:** Four state variables. `currentDay` and `dayTotal` describe the group that is open. `bestDay` and `bestTotal` describe the best finished group. A record with a different `day` is the signal that the open group has ended: compare, then reset (`dayTotal = 0`) and switch `currentDay`. The final day is never followed by a different day, so it is compared once more **after the loop**. The strict `>` keeps the earlier day on a tie.

**Dry run:** the call `busiestDay(week)`.

| Trip | `sale` | day changed? | `currentDay` | `dayTotal` | `bestDay` | `bestTotal` |
|---|---|---|---|---|---|---|
| start | | | 1 | 0 | `null` | -1 |
| 1 | day 1, 5 | no | 1 | 5 | `null` | -1 |
| 2 | day 1, 3 | no | 1 | 8 | `null` | -1 |
| 3 | day 2, 10 | yes: day 1 (8) beats -1 | 2 | 10 | 1 | 8 |
| 4 | day 3, 2 | yes: day 2 (10) beats 8 | 3 | 2 | 2 | 10 |
| 5 | day 3, 1 | no | 3 | 3 | 2 | 10 |
| after loop | | open day 3 (3) does not beat 10 | 3 | 3 | 2 | 10 |

The function returns 2.

**Time complexity:** O(n), where n is the number of records.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `null` before `sales[0]` is touched. Without the final comparison, a list whose **last** day is the busiest (the additional test) would return the wrong day.

**Additional test:** `busiestDay([{ day: 1, amount: 1 }, { day: 2, amount: 9 }])` returns `2` (also asserted in the code above).

#### Improved approach: compare on every trip

```js
const assert = require('node:assert/strict');

function busiestDay(sales) {
  let currentDay = null;
  let dayTotal = 0;
  let bestDay = null;
  let bestTotal = -1;
  for (const sale of sales) {
    if (sale.day !== currentDay) {
      currentDay = sale.day;
      dayTotal = 0;
    }
    dayTotal = dayTotal + sale.amount;
    if (dayTotal > bestTotal) {
      bestDay = currentDay;
      bestTotal = dayTotal;
    }
  }
  return bestDay;
}

assert.equal(busiestDay([{ day: 1, amount: 5 }, { day: 1, amount: 3 }, { day: 2, amount: 10 }, { day: 3, amount: 3 }]), 2);
assert.equal(busiestDay([{ day: 1, amount: 4 }, { day: 2, amount: 4 }]), 1);
assert.equal(busiestDay([]), null);
console.log('Improved Solution 35: all tests passed');
```

**Trade-offs:** Comparing after **every** record needs no "last group" step and no `sales.length === 0` check, so it is shorter. It is correct only because amounts are never negative: a day's total can only grow, so its final total is the largest value it ever has. If amounts could be negative, a total could shrink, and the end-of-group comparison from the first version would be the safe one.

### Solution 36: Boxes Needed

```js
const assert = require('node:assert/strict');

function boxesNeeded(weights, capacity) {
  let boxes = 0;
  let load = 0;
  for (const weight of weights) {
    if (boxes === 0 || load + weight > capacity) {
      boxes = boxes + 1; // open a new box
      load = weight; // the load resets to just this item
    } else {
      load = load + weight;
    }
  }
  return boxes;
}

assert.equal(boxesNeeded([4, 3, 5, 2, 6], 10), 3);
assert.equal(boxesNeeded([5, 5, 5, 5], 10), 2);
assert.equal(boxesNeeded([], 10), 0); // edge case: no items, no box
assert.equal(boxesNeeded([10, 10], 10), 2); // additional test: each item fills a box
console.log('Solution 36: all tests passed');
```

**Approach:** The counter `boxes` and the accumulator `load` describe the **current** box. The question is asked before the item is added: does `load + weight` still fit? If not, a new box starts, which means `boxes` goes up and `load` resets to this item's weight (not to 0, because the item goes into the new box). The check `boxes === 0` makes the very first item open the first box.

**Dry run:** the call `boxesNeeded([4, 3, 5, 2, 6], 10)`.

| Trip | `weight` | opens a new box? | `boxes` | `load` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | 4 | yes (no box yet) | 1 | 4 |
| 2 | 3 | no (7 fits) | 1 | 7 |
| 3 | 5 | yes (12 is over) | 2 | 5 |
| 4 | 2 | no (7 fits) | 2 | 7 |
| 5 | 6 | yes (13 is over) | 3 | 6 |

The function returns 3.

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No items returns 0. A load that exactly reaches the capacity fits, because the test is `>`, not `>=`. Setting `load = 0` on a new box would lose the weight of the item that started it.

**Additional test:** `boxesNeeded([10, 10], 10)` returns `2` (also asserted in the code above).

### Solution 37: Debounce the Button

```js
const assert = require('node:assert/strict');

function acceptedPresses(times, minGap) {
  let accepted = 0;
  let lastAccepted = null;
  for (const time of times) {
    if (lastAccepted === null || time - lastAccepted >= minGap) {
      accepted = accepted + 1;
      lastAccepted = time;
    }
  }
  return accepted;
}

assert.equal(acceptedPresses([0, 100, 250, 300, 600], 200), 3);
assert.equal(acceptedPresses([0, 150, 300], 200), 2); // measured from the last ACCEPTED press
assert.equal(acceptedPresses([], 200), 0); // edge case: no presses
assert.equal(acceptedPresses([0, 200], 200), 2); // additional test: a gap equal to minGap is accepted
console.log('Solution 37: all tests passed');
```

**Approach:** `lastAccepted` is a "previous" box with a twist: it moves forward **only when a press is accepted**, not on every trip. It starts as `null`, meaning "no press accepted yet", so the first press is accepted without any subtraction. Later presses are compared with it.

**Dry run:** the call `acceptedPresses([0, 100, 250, 300, 600], 200)`.

| Trip | `time` | gap since `lastAccepted` | accepted? | `accepted` | `lastAccepted` |
|---|---|---|---|---|---|
| start | | | | 0 | `null` |
| 1 | 0 | none yet | yes | 1 | 0 |
| 2 | 100 | 100 | no | 1 | 0 |
| 3 | 250 | 250 | yes | 2 | 250 |
| 4 | 300 | 50 | no | 2 | 250 |
| 5 | 600 | 350 | yes | 3 | 600 |

The function returns 3.

**Time complexity:** O(n), where n is the number of presses.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0. If `lastAccepted` were updated on every press, `[0, 150, 300]` would give 1 instead of 2.

**Additional test:** `acceptedPresses([0, 200], 200)` returns `2` (also asserted in the code above).

### Solution 38: Login Lock

```js
const assert = require('node:assert/strict');

function loginOutcome(attempts) {
  let status = 'open';
  let failures = 0;
  let logins = 0;
  for (const correct of attempts) {
    if (status === 'open') {
      if (correct) {
        logins = logins + 1;
        failures = 0; // a success clears the streak of failures
      } else {
        failures = failures + 1;
        if (failures === 3) {
          status = 'locked';
        }
      }
    }
  }
  return { status: status, logins: logins };
}

assert.deepEqual(loginOutcome([false, false, true, false, false, true]), { status: 'open', logins: 2 });
assert.deepEqual(loginOutcome([false, false, false, true]), { status: 'locked', logins: 0 });
assert.deepEqual(loginOutcome([]), { status: 'open', logins: 0 }); // edge case: no attempts
assert.deepEqual(loginOutcome([true, true]), { status: 'open', logins: 2 }); // additional test: no failures
console.log('Solution 38: all tests passed');
```

**Approach:** The state machine has two modes, `'open'` and `'locked'`, plus two numbers that only matter while open. The outer `if` on `status` means "locked" simply does nothing, so the code never has to undo anything. A success resets `failures` to 0, which is why the lock needs three failures **in a row**.

**Dry run:** the call `loginOutcome([false, false, false, true])`.

| Trip | `correct` | `status` before | What happens | `failures` | `status` after | `logins` |
|---|---|---|---|---|---|---|
| start | | | | 0 | `'open'` | 0 |
| 1 | `false` | `'open'` | one failure | 1 | `'open'` | 0 |
| 2 | `false` | `'open'` | two failures | 2 | `'open'` | 0 |
| 3 | `false` | `'open'` | third failure: lock | 3 | `'locked'` | 0 |
| 4 | `true` | `'locked'` | ignored | 3 | `'locked'` | 0 |

**Time complexity:** O(n), where n is the number of attempts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No attempts leaves the account open with 0 logins. Forgetting `failures = 0` on success would lock an account after any three wrong attempts, even if they were far apart.

**Additional test:** `loginOutcome([true, true])` returns `{ status: 'open', logins: 2 }` (also asserted in the code above).

### Solution 39: Inside the Quotes

```js
const assert = require('node:assert/strict');

function charactersInsideQuotes(text) {
  let inside = false;
  let count = 0;
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (character === '"') {
      inside = !inside;
    } else if (inside) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(charactersInsideQuotes('say "hello" and "bye"'), 8);
assert.equal(charactersInsideQuotes('"open'), 4); // a quote that never closes
assert.equal(charactersInsideQuotes('no quotes'), 0);
assert.equal(charactersInsideQuotes(''), 0); // edge case: empty text
assert.equal(charactersInsideQuotes('a"b"c"d'), 2); // additional test: three quotes, the last stays open
console.log('Solution 39: all tests passed');
```

**Approach:** The text is always in one of two states, outside or inside, and the flag `inside` records which. A quote flips the flag and counts for nothing. Any other character is counted only when the flag is `true`. Because `else if` follows the quote test, a quote is never counted as a character.

**Dry run:** the call `charactersInsideQuotes('x "ab" y')`.

| Trip (`index`) | `character` | `inside` before | What happens | `inside` after | `count` |
|---|---|---|---|---|---|
| start | | | | false | 0 |
| 0 | `x` | false | outside: not counted | false | 0 |
| 1 | space | false | outside: not counted | false | 0 |
| 2 | `"` | false | flips the switch on | true | 0 |
| 3 | `a` | true | counted | true | 1 |
| 4 | `b` | true | counted | true | 2 |
| 5 | `"` | true | flips the switch off | false | 2 |
| 6 | space | false | outside: not counted | false | 2 |
| 7 | `y` | false | outside: not counted | false | 2 |

The function returns 2.

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty text returns 0. An unclosed quote keeps the flag on until the end of the text, so the remaining characters count.

**Additional test:** `charactersInsideQuotes('a"b"c"d')` returns `2` (also asserted in the code above).

### Solution 40: Trimmed Average

```js
const assert = require('node:assert/strict');

function trimmedAverage(scores) {
  let total = 0;
  let count = 0;
  let smallest = scores[0];
  let largest = scores[0];
  for (const score of scores) {
    total = total + score;
    count = count + 1;
    if (score < smallest) {
      smallest = score;
    }
    if (score > largest) {
      largest = score;
    }
  }
  return (total - smallest - largest) / (count - 2);
}

assert.equal(trimmedAverage([9, 5, 7, 10, 2]), 7);
assert.equal(trimmedAverage([4, 4, 4]), 4);
assert.equal(trimmedAverage([6, 6, 10, 2]), 6);
assert.equal(trimmedAverage([1, 2, 3, 10, 100]), 5); // additional test: a large outlier is removed
console.log('Solution 40: all tests passed');
```

**Approach:** Four state variables, all updated in one pass: an accumulator (`total`), a counter (`count`) and two best-so-far boxes (`smallest`, `largest`) that start from the first score. Subtracting `smallest` and `largest` once each removes exactly one copy of each extreme, even when the extremes repeat. The first score is visited twice (once for the start value, once in the loop), which is harmless for these tests.

**Dry run:** the call `trimmedAverage([9, 5, 7, 10, 2])`.

| Trip | `score` | `total` | `count` | `smallest` | `largest` |
|---|---|---|---|---|---|
| start | | 0 | 0 | 9 | 9 |
| 1 | 9 | 9 | 1 | 9 | 9 |
| 2 | 5 | 14 | 2 | 5 | 9 |
| 3 | 7 | 21 | 3 | 5 | 9 |
| 4 | 10 | 31 | 4 | 5 | 10 |
| 5 | 2 | 33 | 5 | 2 | 10 |

After the loop the function returns `(33 - 2 - 10) / (5 - 2)`, which is `21 / 3 = 7`.

**Time complexity:** O(n), where n is the number of scores. Sorting a copy and dropping both ends would cost O(n log n).

**Space complexity:** O(1) auxiliary. Sorting a copy would need O(n) extra space.

**Edge cases:** Exactly three scores leave one value, and `count - 2` is 1, so there is no division by zero. Fewer than three scores is excluded by the constraints: with two scores `count - 2` would be 0.

**Additional test:** `trimmedAverage([1, 2, 3, 10, 100])` returns `5` (also asserted in the code above).

### Solution 41: Alert Cooldown

```js
const assert = require('node:assert/strict');

function countAlerts(readings, limit, cooldown) {
  let alerts = 0;
  let quietLeft = 0;
  for (const reading of readings) {
    if (quietLeft > 0) {
      quietLeft = quietLeft - 1;
    } else if (reading > limit) {
      alerts = alerts + 1;
      quietLeft = cooldown;
    }
  }
  return alerts;
}

assert.equal(countAlerts([5, 9, 9, 3, 9, 9, 9], 8, 2), 2);
assert.equal(countAlerts([9, 9, 9, 9, 9], 8, 1), 3);
assert.equal(countAlerts([9, 9, 9, 9], 8, 0), 4); // no cooldown: every reading can alert
assert.equal(countAlerts([], 8, 2), 0); // edge case: no readings
assert.equal(countAlerts([8, 8], 8, 2), 0); // additional test: equal to the limit is not an alert
console.log('Solution 41: all tests passed');
```

**Approach:** `quietLeft` is a timer stored in a variable. The state of the monitor is either "quiet" (`quietLeft > 0`) or "listening" (`quietLeft === 0`). The `if / else if` asks about the state **first**: while quiet, the reading is skipped and the timer ticks down. While listening, an over-limit reading raises an alert and restarts the timer at `cooldown`.

**Dry run:** the call `countAlerts([5, 9, 9, 3, 9, 9, 9], 8, 2)`.

| Trip | `reading` | What happens | `alerts` | `quietLeft` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | 5 | listening, not above 8 | 0 | 0 |
| 2 | 9 | listening, above 8: alert | 1 | 2 |
| 3 | 9 | quiet: tick down | 1 | 1 |
| 4 | 3 | quiet: tick down | 1 | 0 |
| 5 | 9 | listening, above 8: alert | 2 | 2 |
| 6 | 9 | quiet: tick down | 2 | 1 |
| 7 | 9 | quiet: tick down | 2 | 0 |

The function returns 2.

**Time complexity:** O(n), where n is the number of readings.

**Space complexity:** O(1) auxiliary. Two numbers.

**Edge cases:** A cooldown of 0 sets `quietLeft` to 0, so the next reading is checked normally. No readings returns 0. Counting the timer down **after** an alert on the same trip would silence one reading too many.

**Additional test:** `countAlerts([8, 8], 8, 2)` returns `0` (also asserted in the code above).

### Solution 42: Direction Changes

```js
const assert = require('node:assert/strict');

function directionChanges(heights) {
  let changes = 0;
  let lastDirection = 'none';
  for (let index = 1; index < heights.length; index++) {
    let direction = 'flat';
    if (heights[index] > heights[index - 1]) {
      direction = 'up';
    } else if (heights[index] < heights[index - 1]) {
      direction = 'down';
    }
    if (direction !== 'flat') {
      if (lastDirection !== 'none' && direction !== lastDirection) {
        changes = changes + 1;
      }
      lastDirection = direction;
    }
  }
  return changes;
}

assert.equal(directionChanges([1, 3, 2, 2, 5]), 2);
assert.equal(directionChanges([1, 3, 2, 4, 1]), 3);
assert.equal(directionChanges([4, 4, 4]), 0); // edge case: all flat
assert.equal(directionChanges([]), 0);
assert.equal(directionChanges([1, 2, 3, 4]), 0); // additional test: one direction only
console.log('Solution 42: all tests passed');
```

**Approach:** There are two layers of state. Each neighbour pair is classified as `'up'`, `'down'` or `'flat'` (this is the **previous/current** comparison, using `heights[index - 1]`). The box `lastDirection` remembers the latest **non-flat** direction. A flat step leaves everything alone, so it can sit between two ups without creating a switch. A switch is counted only when a direction already exists (`!== 'none'`) and the new one differs from it.

**Dry run:** the call `directionChanges([1, 3, 2, 2, 5])`.

| Trip (`index`) | step | `direction` | `lastDirection` | `changes` |
|---|---|---|---|---|
| start | | | `'none'` | 0 |
| 1 | 1 to 3 | `'up'` | `'up'` | 0 |
| 2 | 3 to 2 | `'down'` | `'down'` | 1 |
| 3 | 2 to 2 | `'flat'` | `'down'` | 1 |
| 4 | 2 to 5 | `'up'` | `'up'` | 2 |

**Time complexity:** O(n), where n is the number of heights.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero, one or all-equal heights return 0. The very first non-flat step only sets `lastDirection`; counting it as a switch would add 1 to every answer.

**Additional test:** `directionChanges([1, 2, 3, 4])` returns `0` (also asserted in the code above).

### Solution 43: Compress Runs

```js
const assert = require('node:assert/strict');

function compressRuns(text) {
  if (text.length === 0) {
    return '';
  }
  let result = '';
  let runCharacter = text[0];
  let runLength = 0;
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (character === runCharacter) {
      runLength = runLength + 1;
    } else {
      result = result + runCharacter + runLength; // the run has ended: save it
      runCharacter = character;
      runLength = 1;
    }
  }
  result = result + runCharacter + runLength; // the last run has no character after it
  return result;
}

assert.equal(compressRuns('aaabcc'), 'a3b1c2');
assert.equal(compressRuns('z'), 'z1');
assert.equal(compressRuns(''), ''); // edge case: no runs
assert.equal(compressRuns('abc'), 'a1b1c1');
assert.equal(compressRuns('aaaaaaaaaab'), 'a10b1'); // additional test: a run of ten
console.log('Solution 43: all tests passed');
```

**Approach:** The open run is described by two state variables, its character and its length, and `result` collects the finished runs. The first character is handled by the same code as the others: `runCharacter` starts as `text[0]` with length 0, so the first trip simply raises the length to 1. A different character ends the run (save it, then start the new run at length 1). The last run is saved **after** the loop, because no different character comes along to end it.

**Dry run:** the call `compressRuns('aaabcc')`.

| Trip (`index`) | `character` | What happens | `result` | `runCharacter` | `runLength` |
|---|---|---|---|---|---|
| start | | | `''` | `'a'` | 0 |
| 0 | `'a'` | same run | `''` | `'a'` | 1 |
| 1 | `'a'` | same run | `''` | `'a'` | 2 |
| 2 | `'a'` | same run | `''` | `'a'` | 3 |
| 3 | `'b'` | run ended: save `a3` | `'a3'` | `'b'` | 1 |
| 4 | `'c'` | run ended: save `b1` | `'a3b1'` | `'c'` | 1 |
| 5 | `'c'` | same run | `'a3b1'` | `'c'` | 2 |
| after loop | | save the last run `c2` | `'a3b1c2'` | `'c'` | 2 |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) for the returned string in the worst case (`'abc'` becomes six characters). Auxiliary space beyond the result is O(1).

**Edge cases:** The early `return ''` protects against `text[0]` being `undefined`. Forgetting the final line returns `'a3b1'`, dropping the last run.

**Additional test:** `compressRuns('aaaaaaaaaab')` returns `'a10b1'` (also asserted in the code above).

### Solution 44: Maximum Ascending Sum

```js
const assert = require('node:assert/strict');

function maxAscendingSum(values) {
  let best = 0;
  let runSum = 0;
  let previous = null;
  for (const value of values) {
    if (previous !== null && value > previous) {
      runSum = runSum + value;
    } else {
      runSum = value; // the order broke: a new run starts with this value
    }
    if (runSum > best) {
      best = runSum;
    }
    previous = value;
  }
  return best;
}

assert.equal(maxAscendingSum([10, 20, 30, 5, 10, 50]), 65);
assert.equal(maxAscendingSum([12, 17, 15, 13, 10, 11, 12]), 33);
assert.equal(maxAscendingSum([3, 3, 3]), 3);
assert.equal(maxAscendingSum([]), 0); // edge case: no values
assert.equal(maxAscendingSum([5]), 5); // additional test: one value is a run of length 1
console.log('Solution 44: all tests passed');
```

**Approach:** `runSum` is the accumulator of the open run. It **resets to the current value** (not to 0, because the new run already contains it) whenever the order breaks. `best` is compared on every trip, so a run that lasts to the end is counted. `previous` starts as `null` so the first value always starts a run, and moves forward on the last line.

**Dry run:** the call `maxAscendingSum([10, 20, 30, 5, 10, 50])`.

| Trip | `value` | ascends from `previous`? | `runSum` | `best` | `previous` |
|---|---|---|---|---|---|
| start | | | 0 | 0 | `null` |
| 1 | 10 | no (first) | 10 | 10 | 10 |
| 2 | 20 | yes | 30 | 30 | 20 |
| 3 | 30 | yes | 60 | 60 | 30 |
| 4 | 5 | no | 5 | 60 | 5 |
| 5 | 10 | yes | 15 | 60 | 10 |
| 6 | 50 | yes | 65 | 65 | 50 |

The function returns 65.

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0. Equal neighbours break a run because the test is `>`. The positivity of the values matters: with negative numbers a longer run could have a smaller sum than part of it, and the problem would need a different rule.

**Additional test:** `maxAscendingSum([5])` returns `5` (also asserted in the code above).

### Solution 45: Minimum Start Value

```js
const assert = require('node:assert/strict');

function minimumStartValue(changes) {
  let total = 0;
  let lowest = 0; // before any event the total is 0
  for (const change of changes) {
    total = total + change;
    if (total < lowest) {
      lowest = total;
    }
  }
  return 1 - lowest;
}

assert.equal(minimumStartValue([-3, 2, -3, 4, 2]), 5);
assert.equal(minimumStartValue([1, 2]), 1);
assert.equal(minimumStartValue([-5]), 6);
assert.equal(minimumStartValue([]), 1); // edge case: no events
assert.equal(minimumStartValue([-1, -1]), 3); // additional test: the lowest point is the last
console.log('Solution 45: all tests passed');
```

**Approach:** After each event, the health is `start + total`. It must be at least 1 at the **lowest** point of the journey, so only the lowest value of `total` matters: `start + lowest >= 1`, which gives the smallest start `1 - lowest`. Because `lowest` begins at 0 (the moment before any event), the answer is never below 1. The two state variables are an accumulator (`total`) and a best-so-far (`lowest`).

**Dry run:** the call `minimumStartValue([-3, 2, -3, 4, 2])`.

| Trip | `change` | `total` | `lowest` |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | -3 | -3 | -3 |
| 2 | 2 | -1 | -3 |
| 3 | -3 | -4 | -4 |
| 4 | 4 | 0 | -4 |
| 5 | 2 | 2 | -4 |

The function returns `1 - (-4)`, which is 5.

**Time complexity:** O(n), where n is the number of events. Trying start values 1, 2, 3 and so on, and re-simulating each, would cost far more.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No events returns 1. If `lowest` started at the first total instead of 0, the all-positive list `[1, 2]` would give `1 - 1 = 0`, an invalid start.

**Additional test:** `minimumStartValue([-1, -1])` returns `3` (also asserted in the code above).

### Solution 46: Mountain Array

```js
const assert = require('node:assert/strict');

function isMountain(heights) {
  let state = 'start';
  for (let index = 1; index < heights.length; index++) {
    const previous = heights[index - 1];
    const current = heights[index];
    if (current === previous) {
      return false; // a flat step is never allowed
    }
    if (state === 'start') {
      if (current > previous) {
        state = 'rising';
      } else {
        return false; // cannot begin by falling
      }
    } else if (state === 'rising') {
      if (current < previous) {
        state = 'falling';
      }
    } else if (state === 'falling') {
      if (current > previous) {
        return false; // cannot rise again after falling
      }
    }
  }
  return state === 'falling';
}

assert.equal(isMountain([1, 3, 5, 4, 2]), true);
assert.equal(isMountain([1, 2, 3]), false);
assert.equal(isMountain([1, 3, 3, 2]), false);
assert.equal(isMountain([]), false); // edge case: no steps, never reached 'falling'
assert.equal(isMountain([2, 1, 2]), false); // starts by falling
assert.equal(isMountain([1, 2, 3, 2, 3]), false); // rises again after falling
assert.equal(isMountain([1, 2, 1]), true); // additional test: the smallest mountain
console.log('Solution 46: all tests passed');
```

**Approach:** A state machine with three modes. Each step compares the current height with the previous one, and the **current mode** decides what that step means: a fall in `'start'` is a failure, but a fall in `'rising'` is the allowed turn into `'falling'`. Failures `return false` immediately. A valid mountain must finish in `'falling'`, which guarantees at least one rise and one fall.

**Dry run:** the call `isMountain([1, 3, 5, 4, 2])`.

| Trip (`index`) | step | `state` before | `state` after |
|---|---|---|---|
| start | | | `'start'` |
| 1 | 1 to 3 (rise) | `'start'` | `'rising'` |
| 2 | 3 to 5 (rise) | `'rising'` | `'rising'` |
| 3 | 5 to 4 (fall) | `'rising'` | `'falling'` |
| 4 | 4 to 2 (fall) | `'falling'` | `'falling'` |

After the loop, `state === 'falling'` is true, so the function returns `true`.

**Time complexity:** O(n), where n is the number of heights.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Lists with fewer than two heights never leave `'start'` and return `false`. A list that only rises ends in `'rising'` and returns `false`. Testing the flat step before the state keeps the three-way `if` simple.

**Additional test:** `isMountain([1, 2, 1])` returns `true` (also asserted in the code above).

### Solution 47: Longest Ones After One Flip

```js
const assert = require('node:assert/strict');

function longestOnesWithOneFlip(bits) {
  let best = 0;
  let currentRun = 0;
  let beforeZero = 0;
  let seenZero = false;
  for (const bit of bits) {
    if (bit === 1) {
      currentRun = currentRun + 1;
    } else {
      beforeZero = currentRun; // the finished run becomes the run before the zero
      currentRun = 0;
      seenZero = true;
    }
    let possible = currentRun;
    if (seenZero) {
      possible = beforeZero + 1 + currentRun; // flip the most recent zero
    }
    if (possible > best) {
      best = possible;
    }
  }
  return best;
}

assert.equal(longestOnesWithOneFlip([1, 1, 0, 1, 1, 1]), 6);
assert.equal(longestOnesWithOneFlip([0, 0, 1]), 2);
assert.equal(longestOnesWithOneFlip([1, 1]), 2);
assert.equal(longestOnesWithOneFlip([0, 0, 0]), 1);
assert.equal(longestOnesWithOneFlip([]), 0); // edge case: no bits
assert.equal(longestOnesWithOneFlip([1, 0, 1, 0, 1]), 3); // additional test: several zeros
console.log('Solution 47: all tests passed');
```

**Approach:** At any moment the best plan is to flip the **most recent** zero, joining the run before it with the run after it. So two run lengths are enough: `beforeZero` (frozen when a zero arrives) and `currentRun` (growing). A zero turns the current run into the "before" run and starts a fresh one. The flag `seenZero` matters because with no zero there is nothing to flip, and the plain `currentRun` is the answer.

**Dry run:** the call `longestOnesWithOneFlip([1, 1, 0, 1, 1, 1])`.

| Trip | `bit` | `currentRun` | `beforeZero` | `seenZero` | `possible` | `best` |
|---|---|---|---|---|---|---|
| start | | 0 | 0 | false | | 0 |
| 1 | 1 | 1 | 0 | false | 1 | 1 |
| 2 | 1 | 2 | 0 | false | 2 | 2 |
| 3 | 0 | 0 | 2 | true | 3 | 3 |
| 4 | 1 | 1 | 2 | true | 4 | 4 |
| 5 | 1 | 2 | 2 | true | 5 | 5 |
| 6 | 1 | 3 | 2 | true | 6 | 6 |

**Time complexity:** O(n), where n is the number of bits.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A list of only zeros returns 1, because one zero can be flipped. An empty list returns 0. The result never exceeds the list length because the zero that is flipped is part of the list.

**Additional test:** `longestOnesWithOneFlip([1, 0, 1, 0, 1])` returns `3` (also asserted in the code above).

### Solution 48: Best Stretch

```js
const assert = require('node:assert/strict');

function bestStretch(changes) {
  let stretchSum = changes[0];
  let best = changes[0];
  for (let index = 1; index < changes.length; index++) {
    if (stretchSum < 0) {
      stretchSum = changes[index]; // a negative start only hurts: begin again here
    } else {
      stretchSum = stretchSum + changes[index];
    }
    if (best < stretchSum) {
      best = stretchSum;
    }
  }
  return best;
}

assert.equal(bestStretch([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6);
assert.equal(bestStretch([-3, -1, -2]), -1); // all negative: the least bad single day
assert.equal(bestStretch([5]), 5); // edge case: one item
assert.equal(bestStretch([3, -1, 2]), 4); // additional test: a dip that is worth carrying through
console.log('Solution 48: all tests passed');
```

**Approach:** `stretchSum` is the best total of a stretch that **ends at the current day**. For each new day there are two choices: extend the stretch so far, or start fresh at today. Extending is better exactly when the stretch so far is not negative, so a negative `stretchSum` is thrown away (the reset). `best` remembers the highest `stretchSum` ever reached and is updated after every trip. Both start from the first item, never from 0, so all-negative data works.

**Dry run:** the call `bestStretch([2, -5, 3, 4, -1])`.

| Trip (`index`) | `changes[index]` | Choice | `stretchSum` | `best` |
|---|---|---|---|---|
| start | | | 2 | 2 |
| 1 | -5 | extend (2 is not negative) | -3 | 2 |
| 2 | 3 | restart (-3 is negative) | 3 | 3 |
| 3 | 4 | extend | 7 | 7 |
| 4 | -1 | extend | 6 | 7 |

The function returns 7 (the stretch `3, 4`).

**Time complexity:** O(n), where n is the number of changes. Checking every start and end position would be O(n squared) or worse.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item returns that item. An all-negative list returns its largest single value because both boxes start from the first item and a restart is allowed on every negative total.

**Additional test:** `bestStretch([3, -1, 2])` returns `4` (also asserted in the code above).

### Solution 49: Majority Vote

```js
const assert = require('node:assert/strict');

function majorityElement(votes) {
  let candidate = null;
  let count = 0;
  for (const vote of votes) {
    if (count === 0) {
      candidate = vote;
      count = 1;
    } else if (vote === candidate) {
      count = count + 1;
    } else {
      count = count - 1;
    }
  }
  return candidate;
}

assert.equal(majorityElement([3, 3, 4, 2, 3, 3, 1]), 3);
assert.equal(majorityElement([2, 2, 1, 1, 2]), 2);
assert.equal(majorityElement([7]), 7); // edge case: one vote
assert.equal(majorityElement([1, 2, 2, 1, 1]), 1); // additional test: the candidate changes midway
assert.equal(majorityElement(['b', 'a', 'b']), 'b'); // strings work too
console.log('Solution 49: all tests passed');
```

**Approach:** Think of every vote against the candidate as cancelling one vote for it. If the count falls to 0, all the votes so far have cancelled in pairs, and the remaining votes still contain the same majority, so the next vote starts a fresh candidate. A value with more than half of all the votes cannot be cancelled completely: it has more votes than all the others combined, so it is the candidate that is left at the end. The guarantee that a majority exists is what makes the last candidate correct. For a list with no majority the returned value would just be some candidate.

**Dry run:** the call `majorityElement([1, 2, 2, 1, 1])`.

| Trip | `vote` | What happens | `candidate` | `count` |
|---|---|---|---|---|
| start | | | `null` | 0 |
| 1 | 1 | count 0: new candidate | 1 | 1 |
| 2 | 2 | different: cancel one | 1 | 0 |
| 3 | 2 | count 0: new candidate | 2 | 1 |
| 4 | 1 | different: cancel one | 2 | 0 |
| 5 | 1 | count 0: new candidate | 1 | 1 |

The function returns 1, which appears 3 times out of 5.

**Time complexity:** O(n), where n is the number of votes.

**Space complexity:** O(1) auxiliary. A counting table would need space for every distinct value; this keeps just two variables.

**Edge cases:** One vote returns it. The candidate flipping several times (as in the dry run) is normal: only the final candidate matters.

**Additional test:** `majorityElement([1, 2, 2, 1, 1])` returns `1` (also asserted in the code above).

### Solution 50: Account Summary

```js
const assert = require('node:assert/strict');

function summariseAccount(startingBalance, transactions) {
  let balance = startingBalance;
  let declined = 0;
  let highest = startingBalance;
  let lowest = startingBalance;
  for (const amount of transactions) {
    if (balance + amount < 0) {
      declined = declined + 1; // refused: nothing else changes
    } else {
      balance = balance + amount;
      if (balance > highest) {
        highest = balance;
      }
      if (balance < lowest) {
        lowest = balance;
      }
    }
  }
  return { balance: balance, declined: declined, highest: highest, lowest: lowest };
}

assert.deepEqual(summariseAccount(100, [50, -200, -30, 20, -150]), { balance: 140, declined: 2, highest: 150, lowest: 100 });
assert.deepEqual(summariseAccount(10, [-10, 5, -5]), { balance: 0, declined: 0, highest: 10, lowest: 0 });
assert.deepEqual(summariseAccount(0, []), { balance: 0, declined: 0, highest: 0, lowest: 0 }); // edge case: no transactions
assert.deepEqual(summariseAccount(5, [-6]), { balance: 5, declined: 1, highest: 5, lowest: 5 }); // additional test: a lone declined withdrawal
console.log('Solution 50: all tests passed');
```

**Approach:** Four state variables with different jobs: `balance` (an accumulator), `declined` (a counter), and `highest` and `lowest` (two best-so-far boxes). The rule "decline if the balance would go below 0" is tested **first**, against the current state. A declined transaction changes only the counter, so `highest` and `lowest` update only inside the `else`, when the balance really changed. Both extremes start from the starting balance, because the account really had that balance.

**Dry run:** the call `summariseAccount(100, [50, -200, -30, 20, -150])`.

| Trip | `amount` | Decision | `balance` | `declined` | `highest` | `lowest` |
|---|---|---|---|---|---|---|
| start | | | 100 | 0 | 100 | 100 |
| 1 | 50 | apply | 150 | 0 | 150 | 100 |
| 2 | -200 | would be -50: decline | 150 | 1 | 150 | 100 |
| 3 | -30 | apply | 120 | 1 | 150 | 100 |
| 4 | 20 | apply | 140 | 1 | 150 | 100 |
| 5 | -150 | would be -10: decline | 140 | 2 | 150 | 100 |

**Time complexity:** O(n), where n is the number of transactions.

**Space complexity:** O(1) auxiliary (the returned object has four fixed properties).

**Edge cases:** A withdrawal that leaves exactly 0 is allowed because the test is `< 0`. Updating `lowest` for a declined amount (for example to `-50`) would report a balance the account never had.

**Additional test:** `summariseAccount(5, [-6])` returns `{ balance: 5, declined: 1, highest: 5, lowest: 5 }` (also asserted in the code above).
