# Reusable Helpers and Function Composition: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write small **helpers** (`swap`, `range`, `sum`, `clamp`, `isPrime`, `chunk` and friends) that do one job, take their input through parameters, and do not change their input unless the name says so.
- Treat a function as a **value**: store it, pass it as a **callback**, put it in an array or an object, and return it from another function.
- Tell **passing** a function from **calling** it, and fix the bugs caused by mixing them up.
- Write `map`, `filter`, `reduce` and `forEach` **by hand**, and use reduce to sum, count, group, find the best item and build arrays and objects.
- Build **pipelines** by composing functions, and say how the order of the steps changes the answer.
- Write **closures**: counters, factories, a call limiter, a cache, an undo history and a listener list, each with its own private state.
- Use **default**, **rest** and **spread** to make helpers flexible.

## The concept in brief

A **helper** is a small function with one job. A function is a **value**, so one function can receive another (a **callback**) or return one. `map` transforms every item, `filter` keeps some, and `reduce` combines a list into one value using an **accumulator** that starts at a **start value**. **Composition** feeds the output of one function into the next. A **closure** lets a function remember the boxes around where it was created, which is how a **factory** gives every function it builds private state. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const double = (n) => n * 2;     a function stored in a box (a function value)
double                           the function itself: pass it, store it, return it
double(4)                        run it now with the input 4
numbers.map(double)              pass the function; map calls it
numbers.map(double())            BUG: runs double now, passes its result

function apply(callback, x) { return callback(x); }    a higher-order function
const makeAdder = (n) => (x) => x + n;                 a function that returns a function

function total(...numbers) { }   rest: gather the extra arguments into one array
Math.max(...list)   [...a, ...b] spread: scatter an array into arguments or into a new array
function f(a, b = 10) { }        default: used when the argument is missing or undefined

reduce(items, combine, start):   accumulator = start
                                 for each item: accumulator = combine(accumulator, item)
                                 return accumulator
```

Use `assert.deepEqual(actual, expected)` to compare arrays and objects by their contents (`assert.equal` compares by identity, so two separate `[1, 2]` arrays would fail it). Use `assert.equal` for numbers, strings and booleans.

## Worked examples

### Worked Example 1: Total of the Even Numbers

**Restate the task.** Given a list of whole numbers, return the sum of the even ones.

**Inputs and output.** Input: `numbers`, an array of whole numbers (possibly empty). Output: one number, the total of the even ones, `0` when there are none.

**Solve it by hand first.** Take `[3, 4, 7, 10, 5]`. The even numbers are 4 and 10, and `4 + 10 = 14`. For `[3, 5]` there is nothing to add, so the answer is `0`.

**Plan in pseudocode.** Two jobs, so two steps: keep the evens, then reduce them to a sum starting at 0.

```text
evens = items of numbers where (number % 2 === 0)
return reduce(evens, (total, number) => total + number, start 0)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function reduceItems(items, combine, start) {
  let accumulator = start;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

function totalOfEvens(numbers) {
  const evens = numbers.filter((number) => number % 2 === 0);
  return reduceItems(evens, (total, number) => total + number, 0);
}

assert.equal(totalOfEvens([3, 4, 7, 10, 5]), 14);
assert.equal(totalOfEvens([3, 5]), 0);
assert.equal(totalOfEvens([]), 0);
console.log('totalOfEvens([3, 4, 7, 10, 5]) is', totalOfEvens([3, 4, 7, 10, 5]));
```

```output
totalOfEvens([3, 4, 7, 10, 5]) is 14
```

**Trace of the reduce.** After `filter`, `evens` is `[4, 10]`.

| Step | `item` | `total` before | `combine` returns | `total` after |
|---|---|---|---|---|
| start | | | | 0 |
| pass 1 | 4 | 0 | 0 + 4 | 4 |
| pass 2 | 10 | 4 | 4 + 10 | 14 |

**Why this shape?** The callback `(number) => number % 2 === 0` is the part that changes between problems; the loop around it never does. The start value `0` is what the function returns for an empty list.

### Worked Example 2: A Volume Knob

**Restate the task.** Build a factory `makeVolumeKnob(maxVolume)`. Each knob starts at level 0, has `up()` and `down()` that move the level by 1, and `getLevel()`. The level never goes below 0 or above `maxVolume`.

**Inputs and output.** Input: `maxVolume`, a whole number of at least 1. Output: an object with three functions that share one private level.

**Solve it by hand first.** Take `maxVolume` 2. Start at 0. `up()` makes 1, `up()` makes 2, a third `up()` would make 3, which is too high, so it stays 2. `down()` then makes 1. A second knob built by the same factory must have its own level.

**Plan in pseudocode.** The level lives in the factory (one box per knob). Each move computes the new level and forces it into the allowed range with the `clamp` helper.

```text
function makeVolumeKnob(maxVolume):
  level = 0                       (private, one per knob)
  return object with
    up():       level = clamp(level + 1, 0, maxVolume)
    down():     level = clamp(level - 1, 0, maxVolume)
    getLevel(): return level
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function clamp(value, low, high) {
  if (value < low) return low;
  if (value > high) return high;
  return value;
}

function makeVolumeKnob(maxVolume) {
  let level = 0;
  return {
    up() {
      level = clamp(level + 1, 0, maxVolume);
    },
    down() {
      level = clamp(level - 1, 0, maxVolume);
    },
    getLevel() {
      return level;
    },
  };
}

const knob = makeVolumeKnob(2);
knob.up();
knob.up();
knob.up();
assert.equal(knob.getLevel(), 2);
knob.down();
assert.equal(knob.getLevel(), 1);
const otherKnob = makeVolumeKnob(5);
assert.equal(otherKnob.getLevel(), 0);
console.log('knob level:', knob.getLevel());
```

```output
knob level: 1
```

**Trace of `knob`** (`maxVolume` is 2).

| Step | Call | `level` before | `clamp(...)` | `level` after |
|---|---|---|---|---|
| 1 | `up()` | 0 | `clamp(1, 0, 2)` is 1 | 1 |
| 2 | `up()` | 1 | `clamp(2, 0, 2)` is 2 | 2 |
| 3 | `up()` | 2 | `clamp(3, 0, 2)` is 2 | 2 |
| 4 | `down()` | 2 | `clamp(1, 0, 2)` is 1 | 1 |

**Why this shape?** `level` is declared in the factory and outside the returned object, so it lives as long as the knob does and is invisible to everyone else. `clamp` is a separate helper so that the two moves do not each repeat the range check.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C4, C6 and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each, and later problems reuse them.
3. **For every problem:**
   - Read the description and work the example **by hand** first.
   - Copy the starter code into a new file (for example `problem-01.js`), put `const assert = require('node:assert/strict');` at the top, and write one assertion per example. Use `assert.deepEqual` for arrays and objects.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Open the solution after a passing version or an honest attempt, compare it with yours, and read the trace table.
4. **Tick the Practice status boxes** as you go.
5. **Built-in `map`, `filter`, `reduce` and `forEach`.** Problems 07, 08, 09, 17 and 47 ask you to write these by hand, so use plain loops there. After that the built-ins are allowed unless a problem says otherwise. `sort` is allowed where a problem needs sorting.
6. **Helpers inside starter code.** Some problems give two or three functions in the starter. Complete each one; the solutions show the same layout.
7. **Nothing here prints.** Every function returns its answer, so a test is one `assert` line.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Call the Function You Are Given | Beginner | calling a function that arrives as an argument |
| 2 | Apply It Several Times | Beginner | a callback inside a loop, passing results forward |
| 3 | Clamp a Number | Beginner | a small helper with boundaries |
| 4 | Average Using a Sum Helper | Beginner | one helper calling another |
| 5 | Swap Two Slots | Beginner | a helper that changes its input and returns nothing |
| 6 | Inclusive Range | Beginner | a range helper that includes both ends |
| 7 | Map by Hand | Beginner | hand-written map with an item and index callback |
| 8 | Filter by Hand | Beginner | hand-written filter with a keep-or-drop callback |
| 9 | Reduce by Hand | Beginner | accumulator and start value |
| 10 | Count the Arguments | Beginner | a rest parameter gathers arguments |
| 11 | Spread Into a Call | Beginner | spread arguments with `Math.max` |
| 12 | Join Three Lists | Beginner | spread in an array literal, inputs untouched |
| 13 | Pipe Two Functions | Beginner | a function that returns a function |
| 14 | Countdown Counter | Beginner | a closure that remembers and stops at a floor |
| 15 | Build a Range Checker | Beginner | a factory that builds a predicate |
| 16 | Count the Matches | Beginner | a predicate callback |
| 17 | Do Something for Each | Beginner | hand-written forEach and a collecting callback |
| 18 | Defaults for Repeat | Beginner | default parameters and `undefined` |
| 19 | Fix the Empty Result | Beginner | a callback that forgot to return |
| 20 | Fix the Early Call | Beginner | calling instead of passing |
| 21 | Chunk With Padding | Basic | the chunk helper with a default filler |
| 22 | Sum of Small Primes | Basic | composing small helpers |
| 23 | Count Word Lengths | Basic | reduce into an object to count |
| 24 | Longest Word with Reduce | Basic | reduce that keeps the best so far |
| 25 | Look Up the Operation | Basic | a table of functions and an error for unknown names |
| 26 | Apply Every Function | Basic | an array of functions |
| 27 | Run Only Once | Basic | a closure with a flag, rest and spread |
| 28 | Counter With Settings | Basic | a factory with defaults and shared state |
| 29 | Split by a Rule | Basic | partitioning with a predicate |
| 30 | Fresh Default Each Call | Basic | a default value is rebuilt on every call |
| 31 | Fix the Shared Counter | Intermediate | the remembered box in the wrong place |
| 32 | Two Counters, One Script | Intermediate | independent state per factory call |
| 33 | Totals Per Category | Intermediate | group and sum with reduce |
| 34 | Min and Max in One Pass | Intermediate | reduce with an object accumulator |
| 35 | Running Totals | Intermediate | reduce that builds an array |
| 36 | Flatten One Level | Intermediate | comparing two ways to build in reduce |
| 37 | Sort by a Key Function | Intermediate | a comparator built from a callback, no mutation |
| 38 | Compose Right to Left | Intermediate | rest parameters and order of composition |
| 39 | Limit the Calls | Intermediate | a closure that counts calls |
| 40 | All Rules Must Pass | Intermediate | combining predicates with early exit |
| 41 | Average of the Passing Scores | Medium | a pipeline of helpers |
| 42 | Remember Answers | Medium | a closure cache and counting calls |
| 43 | Fuse Two Passes Into One | Medium | one reduce instead of filter then map |
| 44 | Combine Two Lists | Medium | a zip with a combining callback |
| 45 | Undo History | Medium | a stack hidden inside a closure |
| 46 | Notify the Listeners | Medium | stored callbacks and a returned function |
| 47 | Reduce From the Right | Medium | order of combining |
| 48 | Slug From a Title | Medium | a pipeline of small text helpers |
| 49 | Apply Until Done | Medium | a loop with two callbacks and a guard |
| 50 | Rank the Passing Students | Medium | map, filter, reduce and sort together |

## Problems

### Problem 01: Call the Function You Are Given

- **Difficulty:** Beginner
- **Concepts:** a function as an argument, callback, calling with parentheses
- **Problem description:** Sometimes a function does not know what work to do, and the caller tells it by handing over another function. Write `applyOnce` so that it receives a function called `operation` and a `value`, calls the operation with the value, and hands back whatever the operation returned.
- **Input:** `operation`, a function that takes one value; `value`, any value.
- **Output:** whatever `operation(value)` returns.
- **Constraints:** `operation` is always a function that accepts one argument.
- **Example:**

  ```text
  Input:  applyOnce((n) => n + 1, 5)
  Output: 6
  Input:  applyOnce((text) => text.toUpperCase(), 'hi')
  Output: 'HI'
  ```

- **Explanation:** In the first call the box `operation` holds the arrow function `(n) => n + 1`. Writing `operation(5)` follows that recipe with `n` set to 5, which gives 6, and `applyOnce` hands that back.
- **Hints:**
  - **Hint 1:** The name `operation` is a box that holds a function. What do you write after a function's name to make it run?
  - **Hint 2:** Put the input between the parentheses, and remember that a call is an expression that has a value.
  - **Hint 3:** Pseudocode: `answer = operation called with value`, then `return answer`.
- **Starter code:**

  ```js
  function applyOnce(operation, value) {
    // TODO: call operation with value and return what it gives back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Apply It Several Times

- **Difficulty:** Beginner
- **Concepts:** a callback inside a loop, feeding each result into the next call
- **Problem description:** Write `applyManyTimes(operation, times, value)`. It applies `operation` to `value`, then applies it again to that result, and so on, `times` times in total, and returns the final result. When `times` is 0 the value comes back unchanged.
- **Input:** `operation`, a function that takes one value and returns one value; `times`, a whole number; `value`, the starting value.
- **Output:** the value after `times` applications.
- **Constraints:** `0 <= times <= 1000`.
- **Example:**

  ```text
  Input:  applyManyTimes((n) => n * 2, 3, 1)
  Output: 8
  Input:  applyManyTimes((n) => n + 1, 0, 9)
  Output: 9
  ```

- **Explanation:** Doubling three times turns 1 into 2, then 4, then 8. With `times` equal to 0 the loop never runs, so the starting value 9 is the answer.
- **Hints:**
  - **Hint 1:** You need a box that holds the current value, and something that repeats `times` times.
  - **Hint 2:** Each pass replaces the box with the operation applied to what it holds now.
  - **Hint 3:** Pseudocode: `current = value`, then repeat `times` times: `current = operation(current)`, then `return current`.
- **Starter code:**

  ```js
  function applyManyTimes(operation, times, value) {
    // TODO: apply operation to value, times times, and return the result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Clamp a Number

- **Difficulty:** Beginner
- **Concepts:** a small helper, comparison, boundaries
- **Problem description:** A volume slider must stay between a lowest and a highest allowed value. Write the helper `clampNumber(value, low, high)`: if `value` is below `low` it returns `low`, if it is above `high` it returns `high`, and otherwise it returns `value` itself.
- **Input:** `value`, `low` and `high`, all numbers.
- **Output:** the number closest to `value` that lies inside the range from `low` to `high`.
- **Constraints:** `low <= high`.
- **Example:**

  ```text
  Input:  clampNumber(15, 1, 10)
  Output: 10
  Input:  clampNumber(-3, 0, 5)
  Output: 0
  Input:  clampNumber(4, 0, 5)
  Output: 4
  ```

- **Explanation:** 15 is above the top of the range, so the top (10) is returned. -3 is below the bottom, so 0 is returned. 4 is already inside the range and comes back unchanged.
- **Hints:**
  - **Hint 1:** There are three situations: too low, too high, and fine.
  - **Hint 2:** Check one of the two bad situations first and `return` straight away if it applies.
  - **Hint 3:** Pseudocode: `if value < low, return low`; `if value > high, return high`; `return value`.
- **Starter code:**

  ```js
  function clampNumber(value, low, high) {
    // TODO: return value limited to the range from low to high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Average Using a Sum Helper

- **Difficulty:** Beginner
- **Concepts:** helper functions, one helper calling another, an empty list
- **Problem description:** An average needs a total, so first write the helper `sumOfList(numbers)`, which adds up a list. Then write `averageOfList(numbers)`, which **calls** `sumOfList` and divides by how many numbers there are. The average of an empty list is defined as 0, so that the program never divides by zero.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `sumOfList` returns the total (0 for an empty list); `averageOfList` returns the average (0 for an empty list).
- **Constraints:** do not change the array.
- **Example:**

  ```text
  Input:  averageOfList([2, 4, 6])
  Output: 4
  Input:  averageOfList([])
  Output: 0
  ```

- **Explanation:** `sumOfList([2, 4, 6])` is 12 and there are 3 numbers, so the average is 12 / 3 = 4. For an empty list, the function returns 0 before any division happens.
- **Hints:**
  - **Hint 1:** The average is the total divided by the count. What goes wrong when the count is 0?
  - **Hint 2:** Inside `averageOfList`, call `sumOfList(numbers)` just as the tests call it.
  - **Hint 3:** Pseudocode: `sumOfList`: `total = 0`, add every number, return it. `averageOfList`: if the list is empty, return 0; otherwise return `sumOfList(numbers) / numbers.length`.
- **Starter code:**

  ```js
  function sumOfList(numbers) {
    // TODO: return the total of all the numbers (0 for an empty list)
  }

  function averageOfList(numbers) {
    // TODO: use sumOfList to return the average (0 for an empty list)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Swap Two Slots

- **Difficulty:** Beginner
- **Concepts:** a helper that changes its input, a spare box, no return value
- **Problem description:** Sorting algorithms swap two items again and again, so write `swapSlots(items, i, j)`. It exchanges the values in slots `i` and `j` of the array **in place**. This helper is allowed to change its input (the name `swap` promises it), and it hands back nothing.
- **Input:** `items`, an array; `i` and `j`, valid indexes of that array (they may be equal).
- **Output:** nothing (`undefined`). The array itself is changed.
- **Constraints:** `0 <= i, j < items.length`.
- **Example:**

  ```text
  Input:  items = [10, 20, 30, 40]; swapSlots(items, 1, 3)
  Output: items is now [10, 40, 30, 20]
  Input:  items = [10, 20, 30, 40]; swapSlots(items, 2, 2)
  Output: items is still [10, 20, 30, 40]
  ```

- **Explanation:** Slot 1 held 20 and slot 3 held 40, so they trade places. When `i` and `j` name the same slot, swapping a slot with itself changes nothing.
- **Hints:**
  - **Hint 1:** Remember the two cups from the first lesson: copying one value over the other loses a value.
  - **Hint 2:** Save one slot's value in a `const` before you overwrite it.
  - **Hint 3:** Pseudocode: `spare = items[i]`; `items[i] = items[j]`; `items[j] = spare`. No `return`.
- **Starter code:**

  ```js
  function swapSlots(items, i, j) {
    // TODO: exchange items[i] and items[j] inside the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Inclusive Range

- **Difficulty:** Beginner
- **Concepts:** a `range` helper, building an array in a loop, `<=` versus `<`
- **Problem description:** The lesson's `range` stops **before** its end. Many problems read better when both ends are included ("pages 3 to 7"), so write `inclusiveRange(first, last)`, which returns an array of every whole number from `first` up to and including `last`, counting up by 1. When `first` is larger than `last` there is nothing to list, so return an empty array.
- **Input:** `first` and `last`, whole numbers.
- **Output:** a new array of whole numbers in increasing order.
- **Constraints:** `-1000 <= first, last <= 1000`.
- **Example:**

  ```text
  Input:  inclusiveRange(3, 7)
  Output: [3, 4, 5, 6, 7]
  Input:  inclusiveRange(5, 5)
  Output: [5]
  Input:  inclusiveRange(7, 3)
  Output: []
  ```

- **Explanation:** Counting from 3 and stopping after 7 gives five numbers. When both ends are the same, one number qualifies. Starting at 7 and wanting to stop at 3 means the loop condition is false straight away, so nothing is collected.
- **Hints:**
  - **Hint 1:** Start with an empty array and a counter that begins at `first`.
  - **Hint 2:** Which comparison keeps `last` itself in the list: `<` or `<=`?
  - **Hint 3:** Pseudocode: `numbers = []`; for `value` from `first` while `value <= last`, push `value`; return `numbers`.
- **Starter code:**

  ```js
  function inclusiveRange(first, last) {
    // TODO: return every whole number from first to last, both included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Map by Hand

- **Difficulty:** Beginner
- **Concepts:** hand-written `map`, a callback that receives the item and its index
- **Problem description:** Write your own `map` called `mapByHand(items, transform)`. It builds and returns a **new** array with one entry per item: the entry for item number `index` is `transform(item, index)`. The original array must not change. Use a loop, not the built-in `map`.
- **Input:** `items`, an array; `transform`, a function taking an item and its index and returning the new value.
- **Output:** a new array of the same length as `items`.
- **Constraints:** the original array is not changed.
- **Example:**

  ```text
  Input:  mapByHand([1, 2, 3], (n) => n * 10)
  Output: [10, 20, 30]
  Input:  mapByHand(['a', 'b', 'c'], (letter, index) => letter + index)
  Output: ['a0', 'b1', 'c2']
  Input:  mapByHand([], (n) => n)
  Output: []
  ```

- **Explanation:** The first callback ignores the index and multiplies. The second uses both inputs: item `'b'` sits at index 1, so its entry is `'b1'`. An empty list has no items to transform.
- **Hints:**
  - **Hint 1:** Start with an empty results array and fill it.
  - **Hint 2:** You must hand the callback two things, the item and its index, so loop with an index.
  - **Hint 3:** Pseudocode: `results = []`; for `index` from 0 to `items.length - 1`: push `transform(items[index], index)`; return `results`.
- **Starter code:**

  ```js
  function mapByHand(items, transform) {
    // TODO: return a new array whose entries are transform(item, index)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Filter by Hand

- **Difficulty:** Beginner
- **Concepts:** hand-written `filter`, a callback that answers keep or drop
- **Problem description:** Write `filterByHand(items, keepItem)`. For each item it calls `keepItem(item, index)`. When the answer is `true` the item goes into a **new** array; otherwise it is dropped. The kept items stay in their original order. Use a loop, not the built-in `filter`.
- **Input:** `items`, an array; `keepItem`, a function taking an item and its index and returning `true` or `false`.
- **Output:** a new array holding the kept items, in order.
- **Constraints:** the original array is not changed.
- **Example:**

  ```text
  Input:  filterByHand([5, 12, 8, 130], (n) => n >= 10)
  Output: [12, 130]
  Input:  filterByHand(['a', 'b', 'c', 'd'], (letter, index) => index % 2 === 0)
  Output: ['a', 'c']
  ```

- **Explanation:** Only 12 and 130 are at least 10. In the second call the callback ignores the letter and keeps even positions, so the items at indexes 0 and 2 survive.
- **Hints:**
  - **Hint 1:** The result can be shorter than the input, so you cannot fill it slot by slot. Start empty.
  - **Hint 2:** Ask the callback about each item and only `push` when it says `true`.
  - **Hint 3:** Pseudocode: `kept = []`; for each index: if `keepItem(items[index], index)` then push `items[index]`; return `kept`.
- **Starter code:**

  ```js
  function filterByHand(items, keepItem) {
    // TODO: return a new array of the items for which keepItem(item, index) is true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Reduce by Hand

- **Difficulty:** Beginner
- **Concepts:** hand-written `reduce`, accumulator, start value
- **Problem description:** Write `reduceByHand(items, combine, startValue)`. It keeps a box called the accumulator, which begins as `startValue`. For each item, in order, it replaces the accumulator with `combine(accumulator, item)`. After the last item it returns the accumulator. For an empty array, the start value is the answer. Use a loop, not the built-in `reduce`.
- **Input:** `items`, an array; `combine`, a function taking the accumulator and an item and returning the new accumulator; `startValue`, the first accumulator.
- **Output:** the final accumulator.
- **Constraints:** the original array is not changed.
- **Example:**

  ```text
  Input:  reduceByHand([1, 2, 3, 4], (total, n) => total + n, 0)
  Output: 10
  Input:  reduceByHand(['a', 'b'], (text, letter) => text + letter, '')
  Output: 'ab'
  Input:  reduceByHand([], (total, n) => total + n, 7)
  Output: 7
  ```

- **Explanation:** The total grows 0, 1, 3, 6, 10. The text grows `''`, `'a'`, `'ab'`. With no items the loop never runs and the start value 7 comes back unchanged.
- **Hints:**
  - **Hint 1:** You need exactly one `let` box that remembers the answer so far.
  - **Hint 2:** Each pass overwrites that box with the return value of `combine`.
  - **Hint 3:** Pseudocode: `accumulator = startValue`; for each item: `accumulator = combine(accumulator, item)`; return `accumulator`.
- **Starter code:**

  ```js
  function reduceByHand(items, combine, startValue) {
    // TODO: combine the items one by one into a single value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count the Arguments

- **Difficulty:** Beginner
- **Concepts:** rest parameter, spread in a call
- **Problem description:** A **rest parameter** (`...values`) gathers every argument given to a function into one real array. Write `countArguments(...values)` so that it returns how many arguments the caller supplied. Notice the difference between passing one array (one argument) and **spreading** an array (many arguments).
- **Input:** any number of arguments of any kind.
- **Output:** the number of arguments.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  countArguments()
  Output: 0
  Input:  countArguments('a', 'b')
  Output: 2
  Input:  countArguments([1, 2, 3])
  Output: 1
  Input:  countArguments(...[1, 2, 3])
  Output: 3
  ```

- **Explanation:** With no arguments the rest array is empty. `[1, 2, 3]` is a single array argument, so the count is 1. In the last call, the three dots scatter the array into the three separate arguments `1, 2, 3` before the function starts.
- **Hints:**
  - **Hint 1:** Write the function header so that `values` is a rest parameter: three dots before the name.
  - **Hint 2:** A rest parameter is a real array, so it has a `length`.
  - **Hint 3:** Pseudocode: `return the length of values`.
- **Starter code:**

  ```js
  function countArguments(...values) {
    // TODO: return how many arguments were given
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Spread Into a Call

- **Difficulty:** Beginner
- **Concepts:** spread arguments, `Math.max`
- **Problem description:** `Math.max(3, 9, 4)` returns 9, because `Math.max` wants its numbers as **separate arguments**. Hand it a whole array, as in `Math.max([7, -2, 15, 8])`, and the answer is `NaN`, because an array is not a number. Write `biggestNumber(numbers)` that finds the largest number in an array by using **spread** (`...numbers`) to scatter the array into separate arguments.
- **Input:** `numbers`, an array of numbers.
- **Output:** the largest number in the array.
- **Constraints:** the array has at least one number and fewer than 10000 numbers.
- **Example:**

  ```text
  Input:  biggestNumber([7, -2, 15, 8])
  Output: 15
  Input:  biggestNumber([-5, -9])
  Output: -5
  Input:  biggestNumber([4])
  Output: 4
  ```

- **Explanation:** The call becomes `Math.max(7, -2, 15, 8)`, and the largest of those four is 15. With only negative numbers the answer is the one closest to zero, -5. One number is its own maximum.
- **Hints:**
  - **Hint 1:** `Math.max` takes separate numbers. How can an array be turned into separate numbers inside a call?
  - **Hint 2:** Three dots in front of an array, written inside the parentheses of a call, scatter its items.
  - **Hint 3:** Pseudocode: `return Math.max` called with the scattered `numbers`.
- **Starter code:**

  ```js
  function biggestNumber(numbers) {
    // TODO: return the largest number, using spread to call Math.max
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Join Three Lists

- **Difficulty:** Beginner
- **Concepts:** spread in an array literal, building a new array, leaving inputs alone
- **Problem description:** Write `joinLists(first, second, third)` that returns **one new array** holding every item of `first`, then every item of `second`, then every item of `third`. Use spread inside an array literal, as in `[...first, ...second]`. None of the three input arrays may change.
- **Input:** `first`, `second` and `third`, arrays (possibly empty).
- **Output:** a new array with all the items, in that order.
- **Constraints:** do not change the inputs.
- **Example:**

  ```text
  Input:  joinLists([1], [2, 3], [4])
  Output: [1, 2, 3, 4]
  Input:  joinLists([], [], [])
  Output: []
  ```

- **Explanation:** Spread pours each array's items into the new square brackets, one after another. Empty arrays pour nothing, so three empty arrays give an empty array.
- **Hints:**
  - **Hint 1:** Think of the new array as a box you fill by emptying three other boxes into it.
  - **Hint 2:** Inside square brackets, `...first` means "put every item of `first` here".
  - **Hint 3:** Pseudocode: `return` a new array literal containing the spread of `first`, then of `second`, then of `third`.
- **Starter code:**

  ```js
  function joinLists(first, second, third) {
    // TODO: return a new array with the items of all three lists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Pipe Two Functions

- **Difficulty:** Beginner
- **Concepts:** a function that returns a function, running order
- **Problem description:** Write `pipeTwo(first, second)`, which receives two functions and **returns a new function**. When that new function is called with a value, it runs `first` on the value and then runs `second` on that answer. Nothing may run until the returned function is called.
- **Input:** `first` and `second`, functions that each take one value and return one value.
- **Output:** a function that takes one value and returns `second(first(value))`.
- **Constraints:** `pipeTwo` itself must not call `first` or `second`.
- **Example:**

  ```text
  Input:  pipeTwo((n) => n + 1, (n) => n * 2)(5)
  Output: 12
  Input:  pipeTwo((n) => n * 2, (n) => n + 1)(5)
  Output: 11
  ```

- **Explanation:** In the first call, 5 plus 1 is 6, then 6 doubled is 12. Swapping the two functions makes 5 doubled first (10), then plus 1 (11). The order of the steps changes the answer.
- **Hints:**
  - **Hint 1:** The answer to `pipeTwo(...)` is itself a function, so what does your `return` hand back?
  - **Hint 2:** Return an arrow function that takes `value`. Inside it, call `first` before `second`.
  - **Hint 3:** Pseudocode: `return (value) => second(first(value))`, read from the inside out.
- **Starter code:**

  ```js
  function pipeTwo(first, second) {
    // TODO: return a function that runs first, then second, on a value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Countdown Counter

- **Difficulty:** Beginner
- **Concepts:** closure, a remembered box, a floor that stops the counting
- **Problem description:** Write the factory `makeCountdown(start)`. It returns a function. Each call of that function returns the current number and then moves the count down by 1, but the count never goes below 0: once it reaches 0 every further call returns 0. Every countdown you build has its own private count.
- **Input:** `start`, a whole number, at least 0.
- **Output:** a function that takes no input and returns a whole number.
- **Constraints:** `0 <= start <= 1000`.
- **Example:**

  ```text
  Input:  const next = makeCountdown(3); then call next() five times
  Output: 3, 2, 1, 0, 0
  Input:  makeCountdown(0)()
  Output: 0
  ```

- **Explanation:** The first call returns 3 and lowers the count to 2, and so on. After the call that returns 0 the count would go to -1, so the floor keeps it at 0 and later calls return 0 again.
- **Hints:**
  - **Hint 1:** The count must survive between calls. Where in the factory should its box live?
  - **Hint 2:** Declare it with `let` inside `makeCountdown`, above the `return`. The returned function reads and changes it.
  - **Hint 3:** Pseudocode: `current = start`; return a function that does `value = current`, lowers `current` only if it is above 0, and returns `value`.
- **Starter code:**

  ```js
  function makeCountdown(start) {
    // TODO: keep a private count and return a function that counts down from it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Build a Range Checker

- **Difficulty:** Beginner
- **Concepts:** a factory that builds a callback, predicate, closure over settings
- **Problem description:** Write `makeRangeChecker(low, high)`. It returns a **predicate**, a function that takes a value and answers `true` or `false`. The predicate answers `true` when the value is at least `low` and at most `high` (both ends included). The returned function is ready to be handed to `filter` or to your own `countMatches`-style helpers.
- **Input:** `low` and `high`, numbers with `low <= high`.
- **Output:** a function that takes a number and returns a boolean.
- **Constraints:** each checker remembers its own `low` and `high`.
- **Example:**

  ```text
  Input:  const isTeen = makeRangeChecker(13, 19); isTeen(15)
  Output: true
  Input:  isTeen(20)
  Output: false
  Input:  [5, 13, 19, 25].filter(isTeen)
  Output: [13, 19]
  ```

- **Explanation:** 15 lies between 13 and 19. 20 is above the top. In the third example `filter` calls the checker once per item, and the ends 13 and 19 are inside the range.
- **Hints:**
  - **Hint 1:** The settings `low` and `high` are parameters of the factory. A function created inside it can still read them later.
  - **Hint 2:** Return an arrow function of one parameter and combine two comparisons with `&&`.
  - **Hint 3:** Pseudocode: `return (value) => (value is at least low) AND (value is at most high)`.
- **Starter code:**

  ```js
  function makeRangeChecker(low, high) {
    // TODO: return a function that says whether a value is between low and high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Count the Matches

- **Difficulty:** Beginner
- **Concepts:** predicate callback, counter
- **Problem description:** Write `countMatches(items, isMatch)`, which returns how many items make the callback `isMatch` answer `true`. The callback is a **predicate**: it takes one item and answers a yes-or-no question about it. The helper does the walking and counting, and the caller chooses the question.
- **Input:** `items`, an array; `isMatch`, a function that takes one item and returns `true` or `false`.
- **Output:** a whole number from 0 up to `items.length`.
- **Constraints:** do not change the array.
- **Example:**

  ```text
  Input:  countMatches([1, 2, 3, 4, 5, 6], (n) => n % 2 === 0)
  Output: 3
  Input:  countMatches(['apple', 'kiwi', 'banana'], (word) => word.length > 4)
  Output: 2
  Input:  countMatches([], (n) => true)
  Output: 0
  ```

- **Explanation:** The even numbers are 2, 4 and 6. The words longer than 4 letters are `'apple'` and `'banana'`. An empty list has nothing to count.
- **Hints:**
  - **Hint 1:** You need one number that starts at 0 and goes up for every match.
  - **Hint 2:** Ask the predicate about each item inside an `if`.
  - **Hint 3:** Pseudocode: `count = 0`; for each item: if `isMatch(item)` then `count = count + 1`; return `count`.
- **Starter code:**

  ```js
  function countMatches(items, isMatch) {
    // TODO: return how many items make isMatch return true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Do Something for Each

- **Difficulty:** Beginner
- **Concepts:** hand-written `forEach`, a callback used for its effect rather than its answer
- **Problem description:** Write `forEachByHand(items, action)`. For each item, in order, it calls `action(item, index)`. Unlike `map`, it collects nothing and returns nothing (`undefined`): the callback is used for what it **does** (for example adding to some other list) rather than for what it returns. Do not use the built-in `forEach`.
- **Input:** `items`, an array; `action`, a function taking an item and its index.
- **Output:** nothing (`undefined`).
- **Constraints:** call `action` once per item, in order, from the first item to the last; ignore whatever `action` returns.
- **Example:**

  ```text
  Input:  const seen = [];
          forEachByHand(['x', 'y'], (item, index) => seen.push(index + ':' + item));
  Output: seen is ['0:x', '1:y'] and the call returned undefined
  Input:  forEachByHand([], action)
  Output: action is never called
  ```

- **Explanation:** The callback pushes a label into the outside array `seen` each time it is called, so after the call `seen` records the order and the arguments. With an empty array the loop never runs.
- **Hints:**
  - **Hint 1:** The loop is the same as in `mapByHand`, but you keep nothing.
  - **Hint 2:** Call `action(items[index], index)` and do not store or return the answer.
  - **Hint 3:** Pseudocode: for `index` from 0 to `items.length - 1`: call `action(items[index], index)`. No `return`.
- **Starter code:**

  ```js
  function forEachByHand(items, action) {
    // TODO: call action(item, index) for each item, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Defaults for Repeat

- **Difficulty:** Beginner
- **Concepts:** default parameters, `undefined` triggers a default
- **Problem description:** Write `repeatText(text, times = 2, separator = '')`. It returns `text` repeated `times` times, with `separator` placed **between** neighbouring copies (not after the last one). If the caller leaves out `times` it is 2; if they leave out `separator` it is the empty string. Passing `undefined` for a parameter counts as leaving it out, which is how a caller skips `times` while still giving a `separator`. Build the result with a loop.
- **Input:** `text`, a string; `times`, a whole number, at least 0 (default 2); `separator`, a string (default `''`).
- **Output:** the repeated string.
- **Constraints:** `0 <= times <= 100`.
- **Example:**

  ```text
  Input:  repeatText('ab')
  Output: 'abab'
  Input:  repeatText('ab', 3, '-')
  Output: 'ab-ab-ab'
  Input:  repeatText('ab', undefined, '-')
  Output: 'ab-ab'
  Input:  repeatText('ab', 0)
  Output: ''
  ```

- **Explanation:** With defaults, `times` is 2 and the separator is empty. In the third call the middle argument is `undefined`, so `times` falls back to 2 while `'-'` is still the separator. Zero copies give an empty string.
- **Hints:**
  - **Hint 1:** A default is written in the parameter list with `=`: `times = 2`.
  - **Hint 2:** Add the separator **before** every copy except the first, so that none is left at the end.
  - **Hint 3:** Pseudocode: `result = ''`; for `count` from 0 to `times - 1`: if `count > 0` then add `separator`; add `text`; return `result`.
- **Starter code:**

  ```js
  function repeatText(text, times = 2, separator = '') {
    // TODO: return text repeated times times, with separator between the copies
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Empty Result

- **Difficulty:** Beginner
- **Concepts:** a callback that forgot to `return`, `filter`
- **Problem description:** `keepLongWords(words)` should return the words that have **more than 4 letters**. Right now it always returns an empty array, even for `['apple', 'banana']`. The callback is written with curly braces, and no error message points at the mistake. Find the cause and fix the function.
- **Input:** `words`, an array of strings.
- **Output:** a new array of the words longer than 4 letters, in the original order.
- **Constraints:** use `filter` as the starter does; do not change the input.
- **Example:**

  ```text
  Input:  keepLongWords(['apple', 'kiwi', 'banana'])
  Output: ['apple', 'banana']
  Input:  keepLongWords(['tree', 'sun'])
  Output: []
  ```

- **Explanation:** `'apple'` has 5 letters and `'banana'` has 6, so both stay. `'kiwi'` has exactly 4, which is not more than 4. The buggy version also returns `[]` for the first input.
- **Hints:**
  - **Hint 1:** `filter` keeps an item when the callback returns a truthy value. What does this callback return?
  - **Hint 2:** An arrow function with `{ }` needs the word `return` for its value to come out. The line `word.length > 4;` computes an answer and throws it away.
  - **Hint 3:** Either put `return` in front of the condition, or remove the braces so that the arrow returns its expression automatically.
- **Starter code:**

  ```js
  function keepLongWords(words) {
    // TODO: fix the bug in the callback below
    return words.filter((word) => {
      word.length > 4;
    });
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Early Call

- **Difficulty:** Beginner
- **Concepts:** passing versus calling a function
- **Problem description:** `shoutAll(words)` should turn every word into capital letters followed by an exclamation mark, using the helper `toShout`. Instead it crashes with `TypeError: Cannot read properties of undefined (reading 'toUpperCase')`, even for an empty list. One pair of parentheses is wrong. Find it and fix `shoutAll`.
- **Input:** `words`, an array of strings.
- **Output:** a new array with each word in capitals and an exclamation mark added.
- **Constraints:** keep using `map` and `toShout`.
- **Example:**

  ```text
  Input:  shoutAll(['hi', 'yo'])
  Output: ['HI!', 'YO!']
  Input:  shoutAll([])
  Output: []
  ```

- **Explanation:** Each word goes through `toShout` once. In the buggy version `toShout()` runs **immediately**, before `map` even starts, with no word to work on, so `text` is `undefined` and `undefined.toUpperCase()` fails. That happens even for `[]`, which is why the empty list crashes too.
- **Hints:**
  - **Hint 1:** Look at what is written inside `map( ... )`. Does `map` receive a function, or the result of running one?
  - **Hint 2:** Parentheses after a function's name mean "run it now".
  - **Hint 3:** `map` needs the function itself. Remove the parentheses (or wrap the call in a small arrow function that takes `word`).
- **Starter code:**

  ```js
  function toShout(text) {
    return text.toUpperCase() + '!';
  }

  function shoutAll(words) {
    // TODO: fix the bug on the next line
    return words.map(toShout());
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Chunk With Padding

- **Difficulty:** Basic
- **Concepts:** the `chunk` helper, `slice`, a default parameter, padding
- **Problem description:** A printer wants rows that are all exactly the same width. Write `chunkWithFill(items, size, filler = null)`. It cuts `items` into consecutive pieces of length `size`. If the last piece is shorter than `size`, it is filled up with `filler` until it is full. The input array must not change.
- **Input:** `items`, an array (possibly empty); `size`, a whole number of at least 1; `filler`, any value (default `null`).
- **Output:** an array of arrays, each of length exactly `size`.
- **Constraints:** `1 <= size <= 100`; do not change `items`.
- **Example:**

  ```text
  Input:  chunkWithFill([1, 2, 3, 4, 5], 2, 0)
  Output: [[1, 2], [3, 4], [5, 0]]
  Input:  chunkWithFill([1, 2, 3, 4], 2)
  Output: [[1, 2], [3, 4]]
  Input:  chunkWithFill(['a'], 3)
  Output: [['a', null, null]]
  Input:  chunkWithFill([], 3)
  Output: []
  ```

- **Explanation:** In the first call the last piece is `[5]`, one short, so one `0` is added. In the second call everything fits exactly and nothing is added. An empty list produces no pieces at all.
- **Hints:**
  - **Hint 1:** Walk through the array in jumps of `size` (0, `size`, 2 × `size`, ...) and cut one piece at each jump.
  - **Hint 2:** `slice(start, start + size)` returns a **new** array and may be shorter near the end. Fill that new array, never `items`.
  - **Hint 3:** Pseudocode: for `start` from 0 while `start < items.length`, stepping by `size`: `piece = slice(start, start + size)`; while `piece` is shorter than `size`, push `filler`; push `piece` onto the answer.
- **Starter code:**

  ```js
  function chunkWithFill(items, size, filler = null) {
    // TODO: cut items into pieces of exactly size, padding the last piece with filler
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Sum of Small Primes

- **Difficulty:** Basic
- **Concepts:** composing small helpers, `isPrime`, divisor loop
- **Problem description:** Build the answer from two helpers that each do one job. `isPrimeNumber(n)` says whether `n` is prime (greater than 1 and divisible only by 1 and itself). `sumOfPrimesBelow(limit)` adds up every prime that is **less than** `limit`, and it must call `isPrimeNumber` rather than repeat the divisor logic.
- **Input:** `n`, a whole number (can be 0, 1 or negative); `limit`, a whole number of at least 0.
- **Output:** `isPrimeNumber` returns a boolean; `sumOfPrimesBelow` returns a number.
- **Constraints:** `limit <= 10000`.
- **Example:**

  ```text
  Input:  sumOfPrimesBelow(10)
  Output: 17
  Input:  sumOfPrimesBelow(2)
  Output: 0
  Input:  sumOfPrimesBelow(30)
  Output: 129
  Input:  isPrimeNumber(1)
  Output: false
  ```

- **Explanation:** The primes below 10 are 2, 3, 5 and 7, which add up to 17. Below 2 there are no primes, so the sum is 0. The primes below 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29. And 1 is not prime by definition.
- **Hints:**
  - **Hint 1:** Write and test `isPrimeNumber` first, including the numbers 0, 1 and 2.
  - **Hint 2:** For `isPrimeNumber`, try divisors from 2 upwards while `divisor * divisor <= n`. For the sum, count from 2 up to `limit - 1` with a running total.
  - **Hint 3:** Pseudocode: `isPrimeNumber`: if `n < 2` return false; for each divisor, if it divides `n` return false; return true. `sumOfPrimesBelow`: `total = 0`; for each number from 2 to `limit - 1`, if `isPrimeNumber(number)` add it; return `total`.
- **Starter code:**

  ```js
  function isPrimeNumber(n) {
    // TODO: return true when n is prime, false otherwise
  }

  function sumOfPrimesBelow(limit) {
    // TODO: use isPrimeNumber to add up every prime below limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count Word Lengths

- **Difficulty:** Basic
- **Concepts:** `reduce` with an object accumulator, counting
- **Problem description:** Write `countWordLengths(words)` using `reduce`. It returns an object whose keys are word lengths and whose values say how many words have that length. The accumulator starts as an empty object `{}`, and your callback must **return** it after raising one count.
- **Input:** `words`, an array of strings (possibly empty, and words may be empty strings).
- **Output:** an object such as `{ 3: 2, 5: 1 }`. Object keys are always strings, so the key for length 3 is `'3'`.
- **Constraints:** do not change `words`.
- **Example:**

  ```text
  Input:  countWordLengths(['cat', 'dog', 'horse'])
  Output: { 3: 2, 5: 1 }
  Input:  countWordLengths(['', 'a', ''])
  Output: { 0: 2, 1: 1 }
  Input:  countWordLengths([])
  Output: {}
  ```

- **Explanation:** `'cat'` and `'dog'` both have 3 letters, so the count for 3 is 2, and `'horse'` makes the count for 5 equal 1. Empty strings have length 0 and are counted under key `0`. An empty list leaves the start value untouched.
- **Hints:**
  - **Hint 1:** What should the answer be for an empty list? That is the start value.
  - **Hint 2:** A key that has not been seen yet reads as `undefined`. Treat it as 0 before adding 1.
  - **Hint 3:** Pseudocode: `reduce` over `words` with start `{}`: `length = word.length`; `counts[length] = (counts[length] or 0) + 1`; `return counts`.
- **Starter code:**

  ```js
  function countWordLengths(words) {
    // TODO: use reduce to build an object that counts words by length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Longest Word with Reduce

- **Difficulty:** Basic
- **Concepts:** `reduce` that keeps the best item so far, tie-breaking
- **Problem description:** Write `longestWord(words)` using `reduce`. The accumulator is "the longest word seen so far". Each step compares the next word with it and keeps the longer one. When two words are equally long, the **earlier** one wins. An empty list returns the empty string `''`.
- **Input:** `words`, an array of strings.
- **Output:** the longest word, or `''` if there are no words.
- **Constraints:** do not change `words`.
- **Example:**

  ```text
  Input:  longestWord(['kiwi', 'banana', 'apple', 'cherry'])
  Output: 'banana'
  Input:  longestWord(['pear'])
  Output: 'pear'
  Input:  longestWord([])
  Output: ''
  ```

- **Explanation:** `'banana'` and `'cherry'` both have 6 letters. `'banana'` appears first, and a later word of equal length must not replace it. For an empty list, the start value `''` is returned.
- **Hints:**
  - **Hint 1:** What is the shortest possible word to start from, so that any real word can beat it?
  - **Hint 2:** Replace the accumulator only when the new word is **strictly** longer.
  - **Hint 3:** Pseudocode: `reduce` with start `''`: if `word.length > best.length` return `word`, otherwise return `best`.
- **Starter code:**

  ```js
  function longestWord(words) {
    // TODO: use reduce to find the longest word (the earliest wins a tie)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Look Up the Operation

- **Difficulty:** Basic
- **Concepts:** functions stored in an object, lookup by name, `Object.hasOwn`, throwing an error
- **Problem description:** Write `calculate(operationName, a, b)`. Keep four functions in an object, one under each name: `'add'`, `'subtract'`, `'multiply'` and `'divide'`. Look the name up and call the function with `a` and `b`. An unknown name must throw `new Error('Unknown operation: ' + operationName)`. Names such as `'toString'` exist on every object but are **not** operations, so they must throw too.
- **Input:** `operationName`, a string; `a` and `b`, numbers.
- **Output:** the result of the chosen operation, or a thrown `Error`.
- **Constraints:** no special handling is needed for dividing by zero (JavaScript gives `Infinity`).
- **Example:**

  ```text
  Input:  calculate('add', 2, 3)
  Output: 5
  Input:  calculate('divide', 8, 2)
  Output: 4
  Input:  calculate('power', 2, 3)
  Output: throws Error: Unknown operation: power
  ```

- **Explanation:** `'add'` finds the addition function and calls it with 2 and 3. `'power'` has no entry in the table, so the guard throws before anything is called.
- **Hints:**
  - **Hint 1:** An object can hold functions as property values, just as it holds numbers.
  - **Hint 2:** `operations[operationName]` fetches the function, and parentheses after it call it. First check the name belongs to the object itself with `Object.hasOwn(operations, operationName)`.
  - **Hint 3:** Pseudocode: build the table; if the name is not an own key, throw the error; return the looked-up function called with `a` and `b`.
- **Starter code:**

  ```js
  function calculate(operationName, a, b) {
    // TODO: look the operation up in a table of functions and call it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Apply Every Function

- **Difficulty:** Basic
- **Concepts:** an array of functions, calling each item of an array
- **Problem description:** Functions are values, so an array can hold them. Write `applyAll(functions, value)`, which calls **every** function in the array with the same `value` and returns an array of the answers, in the same order as the functions. This is the opposite of a pipeline: each function receives the original value, not the previous answer.
- **Input:** `functions`, an array of functions that each take one value; `value`, any value.
- **Output:** a new array with one answer per function.
- **Constraints:** do not change the `functions` array.
- **Example:**

  ```text
  Input:  applyAll([(n) => n + 1, (n) => n * 2, (n) => n * n], 5)
  Output: [6, 10, 25]
  Input:  applyAll([(text) => text.length, (text) => text.toUpperCase()], 'hey')
  Output: [3, 'HEY']
  Input:  applyAll([], 7)
  Output: []
  ```

- **Explanation:** All three functions in the first call receive 5: 5 + 1, 5 × 2 and 5 × 5. The answers may have different types, as in the second call. With no functions there are no answers.
- **Hints:**
  - **Hint 1:** An item of the array is a function, so you can call it with parentheses right where you read it.
  - **Hint 2:** Build a results array and push each answer as you go.
  - **Hint 3:** Pseudocode: `results = []`; for each `fn` in `functions`: push `fn(value)`; return `results`.
- **Starter code:**

  ```js
  function applyAll(functions, value) {
    // TODO: return the answers of calling every function with value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Run Only Once

- **Difficulty:** Basic
- **Concepts:** closure with a flag, rest parameter, spread arguments
- **Problem description:** Write `runOnce(action)`. It returns a new function. The **first** time the new function is called it runs `action`, passing along every argument it received, and remembers the answer. Every later call skips `action`, ignores its own arguments, and returns the remembered answer. Setting something up exactly once (opening a connection, loading settings) is a typical use.
- **Input:** `action`, a function that takes any number of arguments.
- **Output:** a function that accepts any arguments.
- **Constraints:** each call of `runOnce` makes an independent wrapper with its own memory.
- **Example:**

  ```text
  Input:  let calls = 0;
          const setup = runOnce((name) => { calls = calls + 1; return 'hello ' + name; });
          setup('Maya')
  Output: 'hello Maya'
  Input:  setup('Sam')
  Output: 'hello Maya'   (and calls is still 1)
  ```

- **Explanation:** The first call runs the action with `'Maya'` and stores `'hello Maya'`. The second call finds that the action has already run, so it does not run it again (`calls` stays 1) and returns the stored answer, ignoring `'Sam'`.
- **Hints:**
  - **Hint 1:** The wrapper needs two remembered boxes: has the action run yet, and what did it return?
  - **Hint 2:** Put both boxes in `runOnce`, outside the returned function. Use `(...args)` on the returned function and `action(...args)` to forward the arguments.
  - **Hint 3:** Pseudocode: `hasRun = false`, `result = undefined`; return a function of `...args`: if not `hasRun`, set `hasRun = true` and `result = action(...args)`; return `result`.
- **Starter code:**

  ```js
  function runOnce(action) {
    // TODO: return a function that runs action only on its first call
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Counter With Settings

- **Difficulty:** Basic
- **Concepts:** a factory with default parameters, several functions sharing one private box
- **Problem description:** Write `makeStepCounter(start = 0, step = 1)`. It returns an object with two functions. `next()` returns the current number and then moves the counter forward by `step`. `reset()` puts the counter back to `start` and returns nothing. Each counter has its own private current value, and the caller cannot read or change it except through these two functions.
- **Input:** `start` (default 0) and `step` (default 1), numbers; `step` may be negative.
- **Output:** an object `{ next, reset }`.
- **Constraints:** two counters never affect each other.
- **Example:**

  ```text
  Input:  const counter = makeStepCounter(10, 5);
          counter.next(), counter.next(), then counter.reset(), then counter.next()
  Output: 10, 15, then 10
  Input:  const plain = makeStepCounter(); plain.next(), plain.next()
  Output: 0, 1
  ```

- **Explanation:** The first call returns the current value 10 and advances to 15; the second returns 15 and advances to 20. `reset()` returns the counter to 10, so the next call returns 10 again. With no arguments the counter starts at 0 and counts by 1.
- **Hints:**
  - **Hint 1:** One box holds the current value. Both functions must see the **same** box.
  - **Hint 2:** Declare it with `let` in the factory, above the `return`, and return an object that holds two functions.
  - **Hint 3:** Pseudocode: `current = start`; `next()`: save `current` as `value`, add `step` to `current`, return `value`; `reset()`: set `current = start`.
- **Starter code:**

  ```js
  function makeStepCounter(start = 0, step = 1) {
    // TODO: return an object with next() and reset() sharing one private count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Split by a Rule

- **Difficulty:** Basic
- **Concepts:** partitioning with a predicate, one pass, two result arrays
- **Problem description:** Write `partitionBy(items, isMatch)`, which splits an array into two arrays in a **single pass**: the first holds the items for which `isMatch(item)` is `true`, the second holds all the others. Both keep the original order, and every item lands in exactly one of them. The predicate must be called exactly once per item.
- **Input:** `items`, an array; `isMatch`, a predicate taking one item.
- **Output:** an array of two arrays: `[matching, others]`.
- **Constraints:** do not change `items`.
- **Example:**

  ```text
  Input:  partitionBy([1, 2, 3, 4, 5], (n) => n % 2 === 0)
  Output: [[2, 4], [1, 3, 5]]
  Input:  partitionBy([7, 9], (n) => n > 0)
  Output: [[7, 9], []]
  Input:  partitionBy([], (n) => true)
  Output: [[], []]
  ```

- **Explanation:** The even numbers go to the first array and the rest to the second. When everything matches, the second array is empty. An empty input gives two empty arrays, never `[]` alone.
- **Hints:**
  - **Hint 1:** Start with two empty arrays and ask the predicate once per item.
  - **Hint 2:** Each answer decides which of the two arrays receives the item.
  - **Hint 3:** Pseudocode: `matching = []`, `others = []`; for each item: if `isMatch(item)` push to `matching`, else push to `others`; return `[matching, others]`.
- **Starter code:**

  ```js
  function partitionBy(items, isMatch) {
    // TODO: return [itemsThatMatch, itemsThatDoNot] using one pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Fresh Default Each Call

- **Difficulty:** Basic
- **Concepts:** default parameters are evaluated on every call, building a new array instead of changing one
- **Problem description:** Write `addTag(tag, tags = [])`. It returns a **new** array holding all the items of `tags` followed by `tag`. The array passed in must not change. A default value such as `[]` is built **fresh on every call that needs it**, so two calls that leave out `tags` never share an array. After solving it, use the example to convince yourself that the results are independent.
- **Input:** `tag`, a string; `tags`, an array of strings (default: a new empty array).
- **Output:** a new array ending with `tag`.
- **Constraints:** do not change `tags`.
- **Example:**

  ```text
  Input:  addTag('js')
  Output: ['js']
  Input:  addTag('css')   (called after the call above)
  Output: ['css']
  Input:  const base = ['js'];  addTag('css', base)
  Output: ['js', 'css']   and base is still ['js']
  ```

- **Explanation:** Each call without a second argument gets its own empty array, so the second call yields `['css']`, not `['js', 'css']`. In the third call the caller supplied `base`, which is copied into a new array and left alone.
- **Hints:**
  - **Hint 1:** The default belongs in the parameter list: `tags = []`.
  - **Hint 2:** Do not `push` onto `tags`; that would change the caller's array. Build a new one.
  - **Hint 3:** Pseudocode: `return` a new array literal containing the spread of `tags`, then `tag`.
- **Starter code:**

  ```js
  function addTag(tag, tags = []) {
    // TODO: return a new array with tag added at the end, without changing tags
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Fix the Shared Counter

- **Difficulty:** Intermediate
- **Concepts:** where a closure's remembered box belongs, shared state bug
- **Problem description:** `makeSeparateCounter()` should build counters that each count 1, 2, 3, ... on their own. But the starter keeps its count in a box at the top of the file, so **every** counter reads and changes the same box. After one counter has been called twice, a brand-new counter starts at 3. Fix the function so that each counter has a private count.
- **Input:** none for the factory; each counter takes no input.
- **Output:** `makeSeparateCounter()` returns a function that returns 1 on its first call, 2 on its second, and so on.
- **Constraints:** two counters from separate calls of the factory must never affect each other. There must be no variable outside the factory.
- **Example:**

  ```text
  Input:  const a = makeSeparateCounter(); const b = makeSeparateCounter();
          a(), a(), b()
  Output: 1, 2, 1       (the buggy starter gives 1, 2, 3)
  ```

- **Explanation:** `b` is a different counter, so its first call returns 1 no matter how often `a` was used. In the starter all counters add to the same top-level `count`, so the third call continues from 2.
- **Hints:**
  - **Hint 1:** Count the boxes in the starter. How many `count` boxes exist when there are two counters?
  - **Hint 2:** You need one box per counter. Which function runs once for each counter you build?
  - **Hint 3:** Move the declaration of `count` from the top of the file into the factory, above the `return`. The returned function then keeps its own box alive.
- **Starter code:**

  ```js
  let count = 0;

  function makeSeparateCounter() {
    // TODO: fix the bug so that every counter has its own private count
    return () => {
      count += 1;
      return count;
    };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Two Counters, One Script

- **Difficulty:** Intermediate
- **Concepts:** independent state per factory call, predict then implement
- **Problem description:** Two counters, A and B, each count 1, 2, 3, ... independently. A script is a string of the letters `'a'` and `'b'`. Reading it from left to right, each letter means "call that counter once", and its answer is recorded. Write `runCounterScript(script)` that returns the array of recorded answers. **Before you code, predict the result for `'baabba'` on paper.** Then build the two counters with a small factory of your own inside the file.
- **Input:** `script`, a string containing only `'a'` and `'b'` (possibly empty).
- **Output:** an array of whole numbers, one per letter.
- **Constraints:** `script.length <= 1000`; every call of `runCounterScript` starts with two fresh counters.
- **Example:**

  ```text
  Input:  runCounterScript('aab')
  Output: [1, 2, 1]
  Input:  runCounterScript('baabba')
  Output: [1, 1, 2, 2, 3, 3]
  Input:  runCounterScript('')
  Output: []
  ```

- **Explanation:** In `'aab'`, counter A answers 1 and then 2, and counter B, called for the first time, answers 1. In `'baabba'` the answers are B1, A1, A2, B2, B3, A3, so the list is 1, 1, 2, 2, 3, 3.
- **Hints:**
  - **Hint 1:** Each counter needs a private count. Which kind of function gives every function it builds its own box?
  - **Hint 2:** Write a counter factory, create two counters at the start of `runCounterScript`, then walk through the string.
  - **Hint 3:** Pseudocode: `counterA = new counter`, `counterB = new counter`, `answers = []`; for each letter: if it is `'a'` push `counterA()`, otherwise push `counterB()`; return `answers`.
- **Starter code:**

  ```js
  function runCounterScript(script) {
    // TODO: build two independent counters and call them as the script says
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Totals Per Category

- **Difficulty:** Intermediate
- **Concepts:** `reduce` into an object, grouping and summing
- **Problem description:** A budget app stores purchases as objects such as `{ category: 'food', amount: 5 }`. Write `totalsByCategory(purchases)` using `reduce`. It returns an object that has one key per category, holding the **sum** of the amounts of that category. The accumulator is an object that starts empty.
- **Input:** `purchases`, an array of objects with a string `category` and a number `amount`.
- **Output:** an object mapping each category to its total.
- **Constraints:** amounts are whole numbers; do not change the input array or its objects.
- **Example:**

  ```text
  Input:  totalsByCategory([
            { category: 'food', amount: 5 },
            { category: 'books', amount: 12 },
            { category: 'food', amount: 3 },
          ])
  Output: { food: 8, books: 12 }
  Input:  totalsByCategory([])
  Output: {}
  ```

- **Explanation:** The two food purchases give 5 + 3 = 8, and books appear once. For an empty list nothing is added, so the start value `{}` is the answer.
- **Hints:**
  - **Hint 1:** The answer is an object, so the start value is `{}`. What does a category that has not appeared yet contain?
  - **Hint 2:** Read the current total (treat a missing one as 0), add the amount, and store it back under the category.
  - **Hint 3:** Pseudocode: `reduce` with start `{}`: `totals[category] = (totals[category] or 0) + amount`; `return totals`.
- **Starter code:**

  ```js
  function totalsByCategory(purchases) {
    // TODO: use reduce to sum the amounts for each category
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Min and Max in One Pass

- **Difficulty:** Intermediate
- **Concepts:** `reduce` with an object accumulator carrying two facts
- **Problem description:** Write `minAndMax(numbers)` that returns an object `{ min, max }` holding the smallest and the largest number. Do it with **one** `reduce` pass over the array, so the accumulator must carry both answers at once. An empty array has no smallest or largest number, so return `null` for it.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `{ min, max }`, or `null` for an empty array.
- **Constraints:** do not change the input; use a single pass (no separate loop for min and for max).
- **Example:**

  ```text
  Input:  minAndMax([4, -2, 9, 0])
  Output: { min: -2, max: 9 }
  Input:  minAndMax([5])
  Output: { min: 5, max: 5 }
  Input:  minAndMax([])
  Output: null
  ```

- **Explanation:** The smallest of 4, -2, 9 and 0 is -2 and the largest is 9. A single number is both the minimum and the maximum. There is nothing to report for an empty list.
- **Hints:**
  - **Hint 1:** The accumulator needs two fields. What should they hold before the first comparison?
  - **Hint 2:** Start both fields at the first number (after handling the empty list), then compare each number with each field.
  - **Hint 3:** Pseudocode: if empty return `null`; reduce with start `{ min: first, max: first }`; each pass returns a new object `{ min: smaller of (min, n), max: larger of (max, n) }`.
- **Starter code:**

  ```js
  function minAndMax(numbers) {
    // TODO: return { min, max } using one reduce pass, or null for an empty array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Running Totals

- **Difficulty:** Intermediate
- **Concepts:** `reduce` that builds an array, the last item as "the answer so far"
- **Problem description:** A bank statement shows a running balance after each transaction. Write `runningTotals(numbers)` that returns an array of the same length where each entry is the sum of all the numbers up to and including that position. Build it with `reduce`, with an array as the accumulator: the last entry of the accumulator is the total so far.
- **Input:** `numbers`, an array of numbers (possibly empty, and numbers may be negative).
- **Output:** a new array of the running sums.
- **Constraints:** do not change the input.
- **Example:**

  ```text
  Input:  runningTotals([1, 2, 3, 4])
  Output: [1, 3, 6, 10]
  Input:  runningTotals([5, -2, 4])
  Output: [5, 3, 7]
  Input:  runningTotals([])
  Output: []
  ```

- **Explanation:** 1, then 1 + 2 = 3, then 3 + 3 = 6, then 6 + 4 = 10. A negative number lowers the balance, so 5 followed by -2 gives 3. An empty list gives an empty list.
- **Hints:**
  - **Hint 1:** The accumulator is the list built so far. Which entry of it tells you the total so far?
  - **Hint 2:** For the very first number there is no previous entry, so the total so far is 0.
  - **Hint 3:** Pseudocode: `reduce` with start `[]`: `previous = last entry of the list, or 0 if the list is empty`; push `previous + number`; return the list.
- **Starter code:**

  ```js
  function runningTotals(numbers) {
    // TODO: use reduce to build the array of running sums
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Flatten One Level

- **Difficulty:** Intermediate
- **Concepts:** `reduce` that builds an array, comparing two ways of building, counting copies
- **Problem description:** Write `flattenOnce(listOfLists)` that joins an array of arrays into one flat array, using `reduce`. Only **one** level is removed: an array nested deeper stays as it is. Do not use the built-in `flat`. There are two natural ways to write the callback: return a brand-new array `[...flat, ...list]` on every pass, or `push` the items of each list onto one accumulator. Write the first, then think about which one copies more items, and try the second.
- **Input:** `listOfLists`, an array whose items are arrays.
- **Output:** a new flat array.
- **Constraints:** do not change the input or the inner arrays.
- **Example:**

  ```text
  Input:  flattenOnce([[1, 2], [3], [4, 5]])
  Output: [1, 2, 3, 4, 5]
  Input:  flattenOnce([[1, [2]], [3]])
  Output: [1, [2], 3]
  Input:  flattenOnce([])
  Output: []
  ```

- **Explanation:** Each inner list is poured into the result in order. In the second call `[2]` is inside the first inner list, so it is one item of that list and stays nested. An empty input has nothing to pour.
- **Hints:**
  - **Hint 1:** The answer is an array, so the start value is `[]`.
  - **Hint 2:** Each pass receives the flat list so far and the next inner list. How can you put the items of the inner list after the existing ones?
  - **Hint 3:** Version A: return a new array made from the spread of the accumulator followed by the spread of the list. Version B: loop over the list, push each item onto the accumulator, and return the accumulator.
- **Starter code:**

  ```js
  function flattenOnce(listOfLists) {
    // TODO: use reduce to join the inner arrays into one flat array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Sort by a Key Function

- **Difficulty:** Intermediate
- **Concepts:** a comparator built from a callback, copying before sorting, stability
- **Problem description:** Write `sortedByKey(items, getKey)`. It returns a **new** array of the same items sorted from smallest to largest key, where the key of an item is `getKey(item)`. Keys are numbers or strings and are compared with `<` and `>`. Items with equal keys keep their original relative order. The input array must stay in its original order. `sort` is allowed here.
- **Input:** `items`, an array; `getKey`, a function that takes an item and returns its sort key.
- **Output:** a new sorted array.
- **Constraints:** do not change `items`; every key in one call has the same kind (all numbers or all strings).
- **Example:**

  ```text
  Input:  sortedByKey(['pear', 'fig', 'apple'], (word) => word.length)
  Output: ['fig', 'pear', 'apple']
  Input:  sortedByKey(['bb', 'aa', 'c'], (word) => word.length)
  Output: ['c', 'bb', 'aa']
  Input:  sortedByKey([{ name: 'Bo', age: 30 }, { name: 'Al', age: 25 }], (person) => person.age)
  Output: [{ name: 'Al', age: 25 }, { name: 'Bo', age: 30 }]
  ```

- **Explanation:** In the first call the keys are 4, 3 and 5. In the second, `'bb'` and `'aa'` have the same key 2, so they stay in their original order (`'bb'` before `'aa'`). In the third call the key is the `age` field of each object.
- **Hints:**
  - **Hint 1:** `sort` changes the array it is called on. Make a copy first.
  - **Hint 2:** The comparator receives two items. Turn each into a key with `getKey`, then answer negative, positive or zero.
  - **Hint 3:** Pseudocode: `copy = [...items]`; `copy.sort(compare)` where `compare(a, b)`: `ka = getKey(a)`, `kb = getKey(b)`; if `ka < kb` return -1; if `ka > kb` return 1; else return 0; then return `copy`.
- **Starter code:**

  ```js
  function sortedByKey(items, getKey) {
    // TODO: return a sorted copy, ordered by getKey(item), keeping ties in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Compose Right to Left

- **Difficulty:** Intermediate
- **Concepts:** rest parameters, composition order, a function that returns a function
- **Problem description:** In maths, `f(g(x))` runs `g` first. Write `composeAll(...steps)` that builds the same kind of chain for any number of functions: it returns a function that applies the **last** step first and the **first** step last. With no steps, the returned function hands its input back unchanged. Use a loop that walks the steps from the end; do not use `reduceRight` or `reverse`.
- **Input:** any number of functions, each taking one value and returning one value.
- **Output:** a function taking one value and returning the final result.
- **Constraints:** `composeAll` must not call any step itself, only the function it returns does.
- **Example:**

  ```text
  Input:  composeAll((n) => n + 1, (n) => n * 2)(5)
  Output: 11
  Input:  composeAll((n) => n * 2, (n) => n + 1)(5)
  Output: 12
  Input:  composeAll()(7)
  Output: 7
  ```

- **Explanation:** In the first call the last step, doubling, runs first (5 becomes 10), and then the first step adds 1 (11). Listing the steps the other way round gives 12. With no steps the value passes straight through.
- **Hints:**
  - **Hint 1:** A rest parameter gathers the steps into an array. In which order must you visit it?
  - **Hint 2:** The returned function keeps a `current` value that starts as the input. Visit the steps from the last index down to 0, replacing `current` each time.
  - **Hint 3:** Pseudocode: `return (value) =>`: `current = value`; for `index` from `steps.length - 1` down to 0: `current = steps[index](current)`; return `current`.
- **Starter code:**

  ```js
  function composeAll(...steps) {
    // TODO: return a function that applies the steps from last to first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Limit the Calls

- **Difficulty:** Intermediate
- **Concepts:** a closure that counts calls, forwarding arguments
- **Problem description:** Write `limitCalls(action, maxCalls)`. It returns a function that passes its arguments on to `action` for the first `maxCalls` calls and returns the action's answer. After that, `action` is **not called again**, and the returned function keeps returning the answer of the last call that was allowed. If `maxCalls` is 0 the action never runs and the answer is `undefined`.
- **Input:** `action`, a function taking any arguments; `maxCalls`, a whole number of at least 0.
- **Output:** a function that accepts any arguments.
- **Constraints:** every `limitCalls` result has its own call count.
- **Example:**

  ```text
  Input:  let runs = 0;
          const limited = limitCalls((n) => { runs = runs + 1; return n * 2; }, 2);
          limited(1), limited(2), limited(3)
  Output: 2, 4, 4     (and runs is 2)
  Input:  limitCalls(() => 'x', 0)()
  Output: undefined
  ```

- **Explanation:** The first two calls reach the action (answers 2 and 4). The third call is over the limit, so the action is skipped and the last answer, 4, is returned again. With a limit of 0 nothing is ever called.
- **Hints:**
  - **Hint 1:** You need two remembered boxes: how many times the action has run, and the last answer.
  - **Hint 2:** Declare both in `limitCalls`, outside the returned function. The returned function gathers `...args` and forwards them.
  - **Hint 3:** Pseudocode: `used = 0`, `lastAnswer = undefined`; returned function: if `used < maxCalls` then `used = used + 1` and `lastAnswer = action(...args)`; return `lastAnswer`.
- **Starter code:**

  ```js
  function limitCalls(action, maxCalls) {
    // TODO: return a function that calls action at most maxCalls times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: All Rules Must Pass

- **Difficulty:** Intermediate
- **Concepts:** combining predicates, rest parameters, early exit
- **Problem description:** Form checks are lists of small rules. Write `combinePredicates(...predicates)`, which returns a new predicate. The new predicate answers `true` for a value only when **every** given predicate answers `true` for it. It must stop asking as soon as one predicate answers `false` (later rules may be slow or may crash on bad input). With no predicates at all it answers `true`.
- **Input:** any number of predicates, each taking one value and returning a boolean.
- **Output:** a predicate taking one value and returning a boolean.
- **Constraints:** call each predicate at most once per value, in the order given.
- **Example:**

  ```text
  Input:  const isGoodPassword = combinePredicates((text) => text.length >= 8, (text) => text !== 'password');
          isGoodPassword('longenough')
  Output: true
  Input:  isGoodPassword('short')
  Output: false
  Input:  combinePredicates()(5)
  Output: true
  ```

- **Explanation:** `'longenough'` has 10 characters and is not `'password'`, so both rules pass. `'short'` fails the first rule, so the second rule is never asked. With no rules, nothing can fail.
- **Hints:**
  - **Hint 1:** The rest parameter gathers the rules into an array. The returned function loops over it.
  - **Hint 2:** The moment one rule says `false`, the answer is known, so `return false` inside the loop.
  - **Hint 3:** Pseudocode: `return (value) =>`: for each `rule`: if `rule(value)` is false, return false; after the loop return true.
- **Starter code:**

  ```js
  function combinePredicates(...predicates) {
    // TODO: return a predicate that is true only when all predicates are true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Average of the Passing Scores

- **Difficulty:** Medium
- **Concepts:** a pipeline of small helpers: `map`, `filter` and a sum helper working together
- **Problem description:** A teacher records raw scores that may contain typing mistakes: some are above 100 and some are below 0. Write three helpers and combine them into a pipeline. `clampScore(score)` limits a score to the range 0 to 100. `isPassing(score)` is `true` for scores of 50 or more. `averagePassingScore(rawScores)` clamps every score, keeps only the passing ones, and returns their average. When nobody passes (or the list is empty) it returns 0.
- **Input:** `rawScores`, an array of numbers (possibly empty); `score`, a number.
- **Output:** `clampScore` returns a number from 0 to 100; `isPassing` returns a boolean; `averagePassingScore` returns a number.
- **Constraints:** do not change the input array; build `averagePassingScore` by calling the other two helpers.
- **Example:**

  ```text
  Input:  averagePassingScore([120, 40, 80, -5, 60])
  Output: 80
  Input:  averagePassingScore([10, 20])
  Output: 0
  Input:  averagePassingScore([49, 50])
  Output: 50
  ```

- **Explanation:** In the first call the clamped scores are 100, 40, 80, 0 and 60. The passing ones are 100, 80 and 60, and their average is 240 / 3 = 80. In the third call 49 fails and 50 passes, so only 50 counts.
- **Hints:**
  - **Hint 1:** Break the task into stages: fix the values, drop the failures, average what is left. Each stage is one helper or one callback step.
  - **Hint 2:** `map` with `clampScore`, then `filter` with `isPassing`. Remember that the average of an empty list must not divide by zero.
  - **Hint 3:** Pseudocode: `clamped = map rawScores with clampScore`; `passing = filter clamped with isPassing`; if `passing` is empty return 0; return the sum of `passing` divided by its length.
- **Starter code:**

  ```js
  function clampScore(score) {
    // TODO: return score limited to the range 0 to 100
  }

  function isPassing(score) {
    // TODO: return true when the score is 50 or more
  }

  function averagePassingScore(rawScores) {
    // TODO: clamp, keep the passing scores, and return their average (0 if none)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Remember Answers

- **Difficulty:** Medium
- **Concepts:** a closure that holds a cache, `Map`, counting calls to measure the saving
- **Problem description:** Some functions are slow, and asking the same question twice wastes time. Write `cacheResults(fn)`, which returns a function that takes one argument. The first time it sees an argument it calls `fn` and **remembers** the answer in a private `Map`. When it sees the same argument again it returns the remembered answer without calling `fn`. Remembering answers like this is called **caching** (later topics use the same idea for harder problems).
- **Input:** `fn`, a function taking one primitive argument (a number or a string).
- **Output:** a function taking one argument and returning `fn`'s answer for it.
- **Constraints:** each `cacheResults` call has its own cache; an answer of `undefined` must be remembered too.
- **Example:**

  ```text
  Input:  let calls = 0;
          const slowSquare = (n) => { calls = calls + 1; return n * n; };
          const fastSquare = cacheResults(slowSquare);
          fastSquare(4), fastSquare(4), fastSquare(5)
  Output: 16, 16, 25   (and calls is 2, not 3)
  ```

- **Explanation:** The first `fastSquare(4)` runs `slowSquare` and stores 16. The second finds 4 in the cache and returns 16 without a call. `fastSquare(5)` is new, so it calls `slowSquare` again. That makes 2 real calls for 3 questions.
- **Hints:**
  - **Hint 1:** The cache must outlive each call but belong to one cached function. Where does that box live?
  - **Hint 2:** Use a `Map` created in `cacheResults`. `has(argument)` tells you whether an answer is stored, which also works when the stored answer is `undefined`.
  - **Hint 3:** Pseudocode: `cache = new Map()`; returned function of `argument`: if the cache does not have it, `cache.set(argument, fn(argument))`; return `cache.get(argument)`.
- **Starter code:**

  ```js
  function cacheResults(fn) {
    // TODO: return a function that remembers fn's answers per argument
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Fuse Two Passes Into One

- **Difficulty:** Medium
- **Concepts:** replacing a `filter` then `map` chain with one `reduce`, counting callback calls
- **Problem description:** The chain `numbers.filter(isEven).map(square)` works, but it walks the data twice and builds a temporary array in between. Write `evensSquaredOnePass(numbers)` that returns the squares of the even numbers, in their original order, with **one** `reduce` pass and no temporary array. The accumulator is the result list. Afterwards compare the two versions by counting how many times each callback is called.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** a new array of the squares of the even numbers.
- **Constraints:** one `reduce`, no `filter` or `map` in your answer; do not change the input.
- **Example:**

  ```text
  Input:  evensSquaredOnePass([1, 2, 3, 4, 5, 6])
  Output: [4, 16, 36]
  Input:  evensSquaredOnePass([1, 3])
  Output: []
  Input:  evensSquaredOnePass([])
  Output: []
  ```

- **Explanation:** The even numbers are 2, 4 and 6, and their squares are 4, 16 and 36. Odd numbers are skipped. In the chain version `filter` runs 6 times and `map` runs 3 times (9 callback calls); the one-pass version makes 6.
- **Hints:**
  - **Hint 1:** What is the answer for an empty list? That is your start value.
  - **Hint 2:** For each number, decide whether to add something to the accumulator. Whatever you decide, the callback must still return the accumulator.
  - **Hint 3:** Pseudocode: `reduce` with start `[]`: if `number` is even, push `number * number`; return the accumulator.
- **Starter code:**

  ```js
  function evensSquaredOnePass(numbers) {
    // TODO: use one reduce to collect the squares of the even numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Combine Two Lists

- **Difficulty:** Medium
- **Concepts:** a `zip` helper with a combining callback, stopping at the shorter list
- **Problem description:** Write `zipWith(first, second, combine)`. It pairs the items of the two arrays that sit at the same index, and replaces each pair with `combine(firstItem, secondItem)`. The result has one entry for each index that exists in **both** arrays, so it stops when the shorter array ends. Prices and quantities, or names and scores, are typical pairs.
- **Input:** `first` and `second`, arrays; `combine`, a function taking one item of each.
- **Output:** a new array whose entry at index `i` is `combine(first[i], second[i])`.
- **Constraints:** do not change either input array.
- **Example:**

  ```text
  Input:  zipWith([1, 2, 3], [10, 20, 30], (a, b) => a + b)
  Output: [11, 22, 33]
  Input:  zipWith(['a', 'b'], [1, 2, 3], (letter, number) => letter + number)
  Output: ['a1', 'b2']
  Input:  zipWith([], [1], (a, b) => a + b)
  Output: []
  ```

- **Explanation:** The first call combines 1 with 10, 2 with 20, 3 with 30. In the second call `second` has an extra item, 3, which has no partner and is ignored. When one list is empty there are no pairs.
- **Hints:**
  - **Hint 1:** How many pairs can there be at most? Think about the two lengths.
  - **Hint 2:** Loop with an index from 0 up to that smaller length, and read the same index from both arrays.
  - **Hint 3:** Pseudocode: `count = the smaller of the two lengths`; `results = []`; for `index` from 0 to `count - 1`: push `combine(first[index], second[index])`; return `results`.
- **Starter code:**

  ```js
  function zipWith(first, second, combine) {
    // TODO: combine the items at the same index, stopping at the shorter array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Undo History

- **Difficulty:** Medium
- **Concepts:** a stack hidden inside a closure, several functions sharing private state
- **Problem description:** A text editor remembers earlier versions so that you can undo. Write the factory `makeHistory(initial)`. It returns an object with three functions: `current()` returns the current value; `set(value)` makes `value` the current one and remembers the value it replaces; `undo()` goes back to the most recently remembered value and returns the value that is current afterwards. If there is nothing to undo, `undo()` changes nothing and returns the current value. The remembered values are a **stack** (last in, first out) that nobody outside can touch.
- **Input:** `initial`, any value (the starting value).
- **Output:** an object `{ current, set, undo }`.
- **Constraints:** every history has its own private stack.
- **Example:**

  ```text
  Input:  const history = makeHistory('a'); history.set('b'); history.set('c');
          history.current(), history.undo(), history.undo(), history.undo()
  Output: 'c', 'b', 'a', 'a'
  ```

- **Explanation:** After two `set` calls the stack remembers `'a'` and `'b'` and the current value is `'c'`. The first `undo()` pops `'b'` and makes it current. The second pops `'a'`. The third finds the stack empty, so the value stays `'a'`.
- **Hints:**
  - **Hint 1:** You need two private things: the current value, and a list of earlier values.
  - **Hint 2:** `push` the old current value onto the list in `set`; `pop` from the list in `undo`. Check that the list is not empty before popping.
  - **Hint 3:** Pseudocode: `present = initial`, `past = []`; `set(v)`: push `present` on `past`, `present = v`; `undo()`: if `past` is not empty, `present = past.pop()`; return `present`; `current()`: return `present`.
- **Starter code:**

  ```js
  function makeHistory(initial) {
    // TODO: return { current, set, undo } sharing a private value and a private stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Notify the Listeners

- **Difficulty:** Medium
- **Concepts:** storing callbacks, a function that returns a function, private state
- **Problem description:** Many programs let one part announce news and other parts listen. Write the factory `makeNotifier()` that returns an object with two functions. `subscribe(listener)` adds a callback to the list of listeners and **returns a function** that, when called, removes that subscription again. `notify(value)` calls every current listener with `value`, in the order they subscribed, and returns how many listeners it called. Subscribing the same function twice counts as two listeners.
- **Input:** `listener`, a function taking one value; `value`, any value.
- **Output:** `subscribe` returns an unsubscribe function; `notify` returns a whole number.
- **Constraints:** each notifier has its own private list; calling an unsubscribe function twice is harmless.
- **Example:**

  ```text
  Input:  const notifier = makeNotifier();
          const heard = [];
          const stopA = notifier.subscribe((v) => heard.push('A' + v));
          notifier.subscribe((v) => heard.push('B' + v));
          notifier.notify(1)
  Output: 2     (heard is ['A1', 'B1'])
  Input:  stopA(); notifier.notify(2)
  Output: 1     (heard is ['A1', 'B1', 'B2'])
  ```

- **Explanation:** The first announcement reaches both listeners in the order they subscribed. After `stopA()` the first listener is gone, so the second announcement reaches only the second one.
- **Hints:**
  - **Hint 1:** Keep the listeners in a private array inside the factory. What must `subscribe` hand back?
  - **Hint 2:** To tell two subscriptions of the same function apart, store each one as its own small object. The unsubscribe function removes that object.
  - **Hint 3:** Pseudocode: `entries = []`; `subscribe(listener)`: `entry = { listener }`, add it, return a function that sets `entries` to the entries that are not `entry`; `notify(value)`: call each entry's listener with `value`, return the number of entries called.
- **Starter code:**

  ```js
  function makeNotifier() {
    // TODO: return { subscribe, notify } sharing a private list of listeners
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Reduce From the Right

- **Difficulty:** Medium
- **Concepts:** the order in which a reduce combines items, walking an array backwards
- **Problem description:** `reduce` normally combines from the first item to the last. Write `reduceRightByHand(items, combine, startValue)` that goes from the **last** item to the first: the accumulator starts as `startValue`, and for each item, starting with the last one, it becomes `combine(accumulator, item)`. For an empty array the start value is the answer. Use a loop that counts down; do not use `reduceRight` or `reverse`.
- **Input:** `items`, an array; `combine`, a function taking the accumulator and an item; `startValue`, the first accumulator.
- **Output:** the final accumulator.
- **Constraints:** do not change `items`.
- **Example:**

  ```text
  Input:  reduceRightByHand(['a', 'b', 'c'], (text, letter) => text + letter, '')
  Output: 'cba'
  Input:  reduceRightByHand([1, 2, 3], (list, n) => [...list, n], [])
  Output: [3, 2, 1]
  Input:  reduceRightByHand([], (total, n) => total + n, 7)
  Output: 7
  ```

- **Explanation:** The text grows `''`, `'c'`, `'cb'`, `'cba'`, because the last letter is combined first. Collecting into a list from the right reverses the order. With no items, the loop never runs.
- **Hints:**
  - **Hint 1:** The only difference from `reduceByHand` is the order of the items.
  - **Hint 2:** Use an index that starts at the last position and counts down to 0.
  - **Hint 3:** Pseudocode: `accumulator = startValue`; for `index` from `items.length - 1` down to 0: `accumulator = combine(accumulator, items[index])`; return `accumulator`.
- **Starter code:**

  ```js
  function reduceRightByHand(items, combine, startValue) {
    // TODO: combine the items from the last one to the first one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Slug From a Title

- **Difficulty:** Medium
- **Concepts:** composition and pipelines of small text helpers
- **Problem description:** A web address is easier to read when a title such as `'  Hello,   Big World! '` becomes `'hello-big-world'`. Write `slugifyTitle(title)` as a **pipeline of small steps**, each its own function: (1) turn everything into lower case; (2) keep only the letters `a` to `z`, the digits `0` to `9` and spaces, dropping punctuation; (3) split into words, ignoring empty words caused by repeated, leading or trailing spaces; (4) join the words with `-`. Chain the steps with a `pipe` helper that you write.
- **Input:** `title`, a string that uses only ASCII characters, with spaces as the only whitespace.
- **Output:** the slug: lower-case words separated by single dashes, or `''` if no letter or digit is left.
- **Constraints:** `title.length <= 200`.
- **Example:**

  ```text
  Input:  slugifyTitle('  Hello,   Big World! ')
  Output: 'hello-big-world'
  Input:  slugifyTitle('JavaScript 101')
  Output: 'javascript-101'
  Input:  slugifyTitle('!!!')
  Output: ''
  ```

- **Explanation:** In the first title the commas and the exclamation mark are removed, the lower-casing is applied, and splitting on spaces with empty words dropped leaves `hello`, `big`, `world`. The third title has no letters or digits, so no words remain.
- **Hints:**
  - **Hint 1:** Write each step as a function that takes one value and returns one value, so that the output of one step fits the input of the next. (Step 3 turns a string into an array, and step 4 turns the array back into a string.)
  - **Hint 2:** For step 2, look at each character and keep it when it is a space, a digit, or between `'a'` and `'z'` (strings can be compared with `>=` and `<=`). For step 3, split on `' '` and keep the words that are not empty.
  - **Hint 3:** Pseudocode: `pipe(...steps)` returns a function that feeds a value through the steps in order; `slugifyTitle = pipe(toLowerText, keepLettersDigitsSpaces, splitWords, joinWithDashes)`.
- **Starter code:**

  ```js
  function slugifyTitle(title) {
    // TODO: build the slug as a pipeline of small steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Apply Until Done

- **Difficulty:** Medium
- **Concepts:** a loop controlled by two callbacks, a safety limit, returning two facts
- **Problem description:** Write `applyUntil(step, isDone, start, maxSteps)`. Starting from `start`, it checks `isDone(value)`. If that is `true` it stops; otherwise it replaces the value with `step(value)` and checks again. It also stops after `maxSteps` applications of `step`, so that a rule which is never satisfied cannot run forever. It returns an object `{ value, steps }` with the final value and the number of times `step` was applied.
- **Input:** `step`, a function taking one value and returning one value; `isDone`, a predicate on a value; `start`, the starting value; `maxSteps`, a whole number of at least 0.
- **Output:** `{ value, steps }`.
- **Constraints:** `isDone` is checked **before** every application of `step`, including before the first, and `step` is never applied more than `maxSteps` times.
- **Example:**

  ```text
  Input:  applyUntil((n) => n * 2, (n) => n >= 100, 1, 50)
  Output: { value: 128, steps: 7 }
  Input:  applyUntil((n) => n + 1, (n) => n >= 5, 9, 10)
  Output: { value: 9, steps: 0 }
  Input:  applyUntil((n) => n + 1, () => false, 0, 3)
  Output: { value: 3, steps: 3 }
  ```

- **Explanation:** Doubling from 1 reaches 128 after 7 doublings (2, 4, 8, 16, 32, 64, 128), and 128 is at least 100. In the second call 9 already satisfies the rule, so `step` is never applied. In the third call the rule is never satisfied, so the safety limit of 3 stops the loop.
- **Hints:**
  - **Hint 1:** You need a current value and a step counter, and the loop has two reasons to stop.
  - **Hint 2:** A `while` loop whose condition says "not done yet **and** steps left" expresses both reasons.
  - **Hint 3:** Pseudocode: `value = start`, `steps = 0`; while `isDone(value)` is false and `steps < maxSteps`: `value = step(value)`, `steps = steps + 1`; return `{ value, steps }`.
- **Starter code:**

  ```js
  function applyUntil(step, isDone, start, maxSteps) {
    // TODO: apply step until isDone is true or maxSteps steps were taken
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Rank the Passing Students

- **Difficulty:** Medium
- **Concepts:** `map`, `filter`, `reduce` and `sort` working together as one pipeline
- **Problem description:** Write `rankPassingStudents(students, passMark)`. Each student is an object `{ name, scores }`, where `scores` is an array of numbers. A student's **average** is the sum of their scores divided by how many they have (0 if they have none). Return the **names** of the students whose average is at least `passMark`, ordered from the highest average to the lowest. When two averages are equal, the name that comes first alphabetically goes first. Do not change the input.
- **Input:** `students`, an array of `{ name, scores }` objects (names are unique); `passMark`, a number.
- **Output:** an array of names.
- **Constraints:** averages in the tests are exact in floating point (whole numbers or halves); do not change `students` or any `scores` array.
- **Example:**

  ```text
  Input:  rankPassingStudents([
            { name: 'Zed', scores: [90, 70] },
            { name: 'Amy', scores: [80, 80] },
            { name: 'Bo', scores: [40, 50] },
            { name: 'Cy', scores: [100] },
          ], 50)
  Output: ['Cy', 'Amy', 'Zed']
  Input:  (same students) with a pass mark of 90
  Output: ['Cy']
  Input:  rankPassingStudents([], 50)
  Output: []
  ```

- **Explanation:** The averages are Zed 80, Amy 80, Bo 45 and Cy 100. Bo is below 50 and is dropped. Cy is highest. Amy and Zed tie on 80, so alphabetical order puts Amy first.
- **Hints:**
  - **Hint 1:** Split the work into stages: compute each student's average, drop the failing students, sort, take the names.
  - **Hint 2:** Compute the average once per student and keep it next to the name (a small object), so the sort does not recompute it. Sorting changes an array, so sort a new one (the result of `map` or `filter` is already new).
  - **Hint 3:** Pseudocode: `rows` = for each student `{ name, average }`; `passing` = rows with `average >= passMark`; sort `passing` by `average` descending and then `name` ascending; return the names.
- **Starter code:**

  ```js
  function rankPassingStudents(students, passMark) {
    // TODO: return the names of the passing students, best average first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write `swap`, `range`, `sum`, `clamp`, `isPrime` and `chunk`, and test each at its boundaries.
- [ ] I can say whether code passes or calls a function, and fix `map(double())`.
- [ ] I can write a function that takes a callback and one that returns a function.
- [ ] I can write `map`, `filter`, `reduce` and `forEach` by hand.
- [ ] I can choose the start value of a reduce and say why it is also the answer for an empty list.
- [ ] I can use reduce to sum, count, group and find the best item.
- [ ] I can compose and pipe functions, and explain why the order matters.
- [ ] I can write a factory whose functions share one private box, and explain why two factory calls never share it.
- [ ] I can use default, rest and spread parameters, and say which one gathers and which one scatters.
- [ ] I can write a helper that leaves its input alone, and name helpers so that the name tells the truth.

## Solutions and Explanations

### Solution 01: Call the Function You Are Given

```js
const assert = require('node:assert/strict');

function applyOnce(operation, value) {
  return operation(value);
}

assert.equal(applyOnce((n) => n + 1, 5), 6);
assert.equal(applyOnce((text) => text.toUpperCase(), 'hi'), 'HI');
assert.equal(applyOnce((n) => n * n, -4), 16); // additional test: a negative input
assert.equal(applyOnce(() => undefined, 3), undefined); // edge case: the operation hands back nothing
console.log('Solution 01: all tests passed');
```

**Approach:** `operation` is an ordinary parameter, so it is a box holding a function. Writing parentheses after it runs that function, and the call `operation(value)` is an expression whose value is whatever the function returned. `applyOnce` has no idea what the operation does, which is why one function serves for adding, shouting and squaring alike.

**Dry run:** the call `applyOnce((n) => n + 1, 5)`.

| Step | What happens | `operation` | `value` | Handed back |
|---|---|---|---|---|
| 1 | The call starts; both boxes are filled. | `(n) => n + 1` | 5 | |
| 2 | `operation(value)` runs the arrow function with `n` set to 5. | `(n) => n + 1` | 5 | |
| 3 | `return` hands back the result of that call. | `(n) => n + 1` | 5 | 6 |

**Time complexity:** O(1) for `applyOnce` itself: it makes one call. The total cost is the cost of that one call of `operation`.

**Space complexity:** O(1) auxiliary. No extra boxes are created.

**Edge cases:** An operation that returns nothing makes `applyOnce` return `undefined`. A negative input is only a value for the operation to handle.

**Additional test:** `applyOnce((n) => n * n, -4)` returns `16` (also asserted in the code above).

### Solution 02: Apply It Several Times

```js
const assert = require('node:assert/strict');

function applyManyTimes(operation, times, value) {
  let current = value;
  for (let count = 0; count < times; count += 1) {
    current = operation(current);
  }
  return current;
}

assert.equal(applyManyTimes((n) => n * 2, 3, 1), 8);
assert.equal(applyManyTimes((n) => n + 1, 0, 9), 9);
assert.equal(applyManyTimes((text) => text + '!', 2, 'hi'), 'hi!!'); // additional test: strings work too
assert.equal(applyManyTimes((n) => n * 2, 1, 21), 42); // edge case: exactly one application
console.log('Solution 02: all tests passed');
```

**Approach:** A `let` box named `current` holds the value on its journey. Each pass of the loop replaces it with `operation(current)`, so the output of one call becomes the input of the next. The counter `count` only decides how many passes there are. The parameter `value` is never changed.

**Dry run:** the call `applyManyTimes((n) => n * 2, 3, 1)`.

| Step | `count` | `current` before | `operation(current)` | `current` after |
|---|---|---|---|---|
| start | | | | 1 |
| pass 1 | 0 | 1 | 2 | 2 |
| pass 2 | 1 | 2 | 4 | 4 |
| pass 3 | 2 | 4 | 8 | 8 |
| loop ends | 3 | | | 8 returned |

**Time complexity:** O(t) calls of `operation`, where t is `times`. The loop runs exactly t passes.

**Space complexity:** O(1) auxiliary. Only `current` and `count`.

**Edge cases:** `times` of 0 skips the loop and returns the original value. A result that is a string, as in the additional test, works the same way.

**Additional test:** `applyManyTimes((text) => text + '!', 2, 'hi')` returns `'hi!!'` (also asserted in the code above).

### Solution 03: Clamp a Number

```js
const assert = require('node:assert/strict');

function clampNumber(value, low, high) {
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}

assert.equal(clampNumber(15, 1, 10), 10);
assert.equal(clampNumber(-3, 0, 5), 0);
assert.equal(clampNumber(4, 0, 5), 4);
assert.equal(clampNumber(10, 1, 10), 10); // edge case: exactly on the upper edge
assert.equal(clampNumber(1, 1, 10), 1); // edge case: exactly on the lower edge
assert.equal(clampNumber(7, 7, 7), 7); // additional test: a range with one allowed value
console.log('Solution 03: all tests passed');
```

**Approach:** Check the two ways of being outside the range, one after the other, and `return` at once when one applies. A `return` ends the function, so the second check only runs when the first did not apply, and reaching the last line means the value is inside. Values exactly on an edge are inside, because the checks use `<` and `>`, not `<=` and `>=`.

**Dry run:** the call `clampNumber(15, 1, 10)`.

| Step | Line | Question | Answer |
|---|---|---|---|
| 1 | `if (value < low)` | 15 < 1 ? | false, skip the block |
| 2 | `if (value > high)` | 15 > 10 ? | true, enter the block |
| 3 | `return high;` | | hands back 10 |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A value equal to `low` or `high` comes back unchanged. When `low` equals `high` the only possible answer is that number.

**Additional test:** `clampNumber(7, 7, 7)` returns `7` (also asserted in the code above).

### Solution 04: Average Using a Sum Helper

```js
const assert = require('node:assert/strict');

function sumOfList(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function averageOfList(numbers) {
  if (numbers.length === 0) {
    return 0; // avoid dividing by zero
  }
  return sumOfList(numbers) / numbers.length;
}

assert.equal(sumOfList([1, 2, 3]), 6);
assert.equal(averageOfList([2, 4, 6]), 4);
assert.equal(averageOfList([]), 0);
assert.equal(averageOfList([5]), 5); // edge case: one number
assert.equal(averageOfList([1, 2]), 1.5); // additional test: a decimal average (1.5 is stored exactly)
console.log('Solution 04: all tests passed');
```

**Approach:** Each function has one job. `sumOfList` is an accumulator loop that starts the total at 0, so an empty list gives 0. `averageOfList` guards the empty case first, then calls `sumOfList` like any other function and divides by the length. Calling a helper from a helper keeps each piece short and separately testable.

**Dry run:** the call `averageOfList([2, 4, 6])`.

| Step | What happens | `total` (inside `sumOfList`) | Result |
|---|---|---|---|
| 1 | `numbers.length === 0`? No (length is 3), so continue. | | |
| 2 | `sumOfList([2, 4, 6])` starts; `total` is 0. | 0 | |
| 3 | The loop adds 2, then 4, then 6. | 2, 6, 12 | |
| 4 | `sumOfList` returns 12; the division is `12 / 3`. | | 4 |

**Time complexity:** O(n), where n is `numbers.length`. The sum visits each number once.

**Space complexity:** O(1) auxiliary. One accumulator.

**Edge cases:** The empty list returns 0 (not `NaN`, which is what `0 / 0` would give). A single number is its own average.

**Additional test:** `averageOfList([1, 2])` returns `1.5` (also asserted in the code above).

### Solution 05: Swap Two Slots

```js
const assert = require('node:assert/strict');

function swapSlots(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

const numbers = [10, 20, 30, 40];
swapSlots(numbers, 1, 3);
assert.deepEqual(numbers, [10, 40, 30, 20]);
swapSlots(numbers, 2, 2); // edge case: the same slot twice
assert.deepEqual(numbers, [10, 40, 30, 20]);
const letters = ['a', 'b', 'c'];
assert.equal(swapSlots(letters, 2, 0), undefined); // the helper hands back nothing
assert.deepEqual(letters, ['c', 'b', 'a']); // additional test: the first index may be the larger one
console.log('Solution 05: all tests passed');
```

**Approach:** Copying one slot over the other loses a value, so the first slot's value is parked in a spare `const` before it is overwritten. Then slot `i` takes slot `j`'s value, and slot `j` takes the spare. Because arrays are shared by reference (the previous topic), the changes are visible to the caller, so no `return` is needed.

**Dry run:** the call `swapSlots([10, 20, 30, 40], 1, 3)`.

| Step | Line | `items` | `spare` |
|---|---|---|---|
| start | | `[10, 20, 30, 40]` | (none) |
| 1 | `const spare = items[i];` | `[10, 20, 30, 40]` | 20 |
| 2 | `items[i] = items[j];` | `[10, 40, 30, 40]` | 20 |
| 3 | `items[j] = spare;` | `[10, 40, 30, 20]` | 20 |

**Time complexity:** O(1). Three assignments, whatever the length of the array.

**Space complexity:** O(1) auxiliary. One spare box; the array is changed in place and nothing is copied.

**Edge cases:** When `i` equals `j`, step 2 writes the slot onto itself and step 3 writes the same value back, so nothing changes. The order of `i` and `j` does not matter.

**Additional test:** `swapSlots(['a', 'b', 'c'], 2, 0)` leaves `['c', 'b', 'a']` (also asserted in the code above).

### Solution 06: Inclusive Range

```js
const assert = require('node:assert/strict');

function inclusiveRange(first, last) {
  const numbers = [];
  for (let value = first; value <= last; value += 1) {
    numbers.push(value);
  }
  return numbers;
}

assert.deepEqual(inclusiveRange(3, 7), [3, 4, 5, 6, 7]);
assert.deepEqual(inclusiveRange(5, 5), [5]);
assert.deepEqual(inclusiveRange(7, 3), []);
assert.deepEqual(inclusiveRange(-2, 1), [-2, -1, 0, 1]); // additional test: negative numbers
console.log('Solution 06: all tests passed');
```

**Approach:** Start with an empty array and count from `first`. The only difference from the lesson's `range` is the loop condition: `value <= last` instead of `value < end`, which keeps the last number in the list. If `first` is already greater than `last`, the condition is false on the first check and the loop body never runs, so the empty array is returned without any special case.

**Dry run:** the call `inclusiveRange(3, 5)`.

| Step | `value` | `value <= last`? | `numbers` afterwards |
|---|---|---|---|
| 1 | 3 | yes | `[3]` |
| 2 | 4 | yes | `[3, 4]` |
| 3 | 5 | yes | `[3, 4, 5]` |
| 4 | 6 | no, the loop ends | `[3, 4, 5]` is returned |

**Time complexity:** O(k), where k is the number of values produced (`last - first + 1`, or 0).

**Space complexity:** O(k) for the returned array; O(1) auxiliary beyond it.

**Edge cases:** `first` equal to `last` gives a one-item list. `first` greater than `last` gives `[]`. Negative numbers count upwards normally.

**Additional test:** `inclusiveRange(-2, 1)` returns `[-2, -1, 0, 1]` (also asserted in the code above).

### Solution 07: Map by Hand

```js
const assert = require('node:assert/strict');

function mapByHand(items, transform) {
  const results = [];
  for (let index = 0; index < items.length; index += 1) {
    results.push(transform(items[index], index));
  }
  return results;
}

assert.deepEqual(mapByHand([1, 2, 3], (n) => n * 10), [10, 20, 30]);
assert.deepEqual(mapByHand(['a', 'b', 'c'], (letter, index) => letter + index), ['a0', 'b1', 'c2']);
assert.deepEqual(mapByHand([], (n) => n), []); // edge case: nothing to transform
const original = [1, 2, 3];
mapByHand(original, (n) => n + 1);
assert.deepEqual(original, [1, 2, 3]); // additional test: the input is untouched
console.log('Solution 07: all tests passed');
```

**Approach:** `results` is a brand-new array, so the input can never be changed by accident. An index loop is used (instead of `for...of`) because the callback must receive the index too. For each position the helper asks the callback for the new value and pushes it, so the output has exactly one entry per input item, in the same order.

**Dry run:** the call `mapByHand(['a', 'b', 'c'], (letter, index) => letter + index)`.

| Step | `index` | `items[index]` | `transform(...)` returns | `results` afterwards |
|---|---|---|---|---|
| 1 | 0 | `'a'` | `'a0'` | `['a0']` |
| 2 | 1 | `'b'` | `'b1'` | `['a0', 'b1']` |
| 3 | 2 | `'c'` | `'c2'` | `['a0', 'b1', 'c2']` |

**Time complexity:** O(n) calls of `transform`, where n is `items.length`.

**Space complexity:** O(n) for the new array; O(1) auxiliary beyond it.

**Edge cases:** An empty array gives an empty array. The result has the same length as the input even if the callback returns `undefined`.

**Additional test:** After `mapByHand(original, (n) => n + 1)`, `original` is still `[1, 2, 3]` (also asserted in the code above).

### Solution 08: Filter by Hand

```js
const assert = require('node:assert/strict');

function filterByHand(items, keepItem) {
  const kept = [];
  for (let index = 0; index < items.length; index += 1) {
    if (keepItem(items[index], index)) {
      kept.push(items[index]);
    }
  }
  return kept;
}

assert.deepEqual(filterByHand([5, 12, 8, 130], (n) => n >= 10), [12, 130]);
assert.deepEqual(filterByHand(['a', 'b', 'c', 'd'], (letter, index) => index % 2 === 0), ['a', 'c']);
assert.deepEqual(filterByHand([1, 2, 3], () => false), []); // edge case: nothing is kept
assert.deepEqual(filterByHand([1, 2, 3], () => true), [1, 2, 3]); // additional test: everything is kept
console.log('Solution 08: all tests passed');
```

**Approach:** Like `map`, the helper builds a new array, but a `push` happens only when the callback says `true`. It pushes the **original item**, not the callback's answer, so the kept items are unchanged and keep their order. The callback's job is only to answer a yes-or-no question about an item (programmers call such a function a **predicate**).

**Dry run:** the call `filterByHand([5, 12, 8, 130], (n) => n >= 10)`.

| Step | `index` | `items[index]` | `keepItem(...)` | `kept` afterwards |
|---|---|---|---|---|
| 1 | 0 | 5 | false | `[]` |
| 2 | 1 | 12 | true | `[12]` |
| 3 | 2 | 8 | false | `[12]` |
| 4 | 3 | 130 | true | `[12, 130]` |

**Time complexity:** O(n) calls of `keepItem`, where n is `items.length`.

**Space complexity:** O(k) for the result, where k is how many items are kept (up to n); O(1) auxiliary beyond it.

**Edge cases:** A callback that is always false gives `[]`; always true gives a copy of the input (a new array, not the same one).

**Additional test:** `filterByHand([1, 2, 3], () => true)` returns `[1, 2, 3]` (also asserted in the code above).

### Solution 09: Reduce by Hand

```js
const assert = require('node:assert/strict');

function reduceByHand(items, combine, startValue) {
  let accumulator = startValue;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

assert.equal(reduceByHand([1, 2, 3, 4], (total, n) => total + n, 0), 10);
assert.equal(reduceByHand(['a', 'b'], (text, letter) => text + letter, ''), 'ab');
assert.equal(reduceByHand([], (total, n) => total + n, 7), 7); // edge case: the start value is the answer
assert.equal(reduceByHand([2, 3, 4], (product, n) => product * n, 1), 24); // additional test: a product starts at 1
console.log('Solution 09: all tests passed');
```

**Approach:** The accumulator is a single `let` box holding "the answer so far". Each pass hands the box and the next item to `combine` and stores what comes back, so `combine` decides what the answer means: a sum, a text, a product, or later an object or an array. No index is needed, so `for...of` reads best.

**Dry run:** the call `reduceByHand([1, 2, 3, 4], (total, n) => total + n, 0)`.

| Step | `item` | `accumulator` before | `combine(...)` returns | `accumulator` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 2 | 2 | 1 | 3 | 3 |
| 3 | 3 | 3 | 6 | 6 |
| 4 | 4 | 6 | 10 | 10 |

**Time complexity:** O(n) calls of `combine`, where n is `items.length`.

**Space complexity:** O(1) auxiliary. One accumulator box (the accumulator's own value may grow if `combine` builds a big object).

**Edge cases:** An empty array returns `startValue`. A start value of the wrong kind spoils the result (a product that starts at 0 stays 0).

**Additional test:** `reduceByHand([2, 3, 4], (product, n) => product * n, 1)` returns `24` (also asserted in the code above).

### Solution 10: Count the Arguments

```js
const assert = require('node:assert/strict');

function countArguments(...values) {
  return values.length;
}

assert.equal(countArguments(), 0);
assert.equal(countArguments('a', 'b'), 2);
assert.equal(countArguments([1, 2, 3]), 1);
assert.equal(countArguments(...[1, 2, 3]), 3);
assert.equal(countArguments(undefined), 1); // edge case: an argument that is undefined still counts
console.log('Solution 10: all tests passed');
```

**Approach:** The three dots in the parameter list make `values` a rest parameter, so JavaScript gathers all the arguments into a real array. Its `length` is the number of arguments. In the call `countArguments(...[1, 2, 3])` the dots mean the opposite: spread scatters the array into three separate arguments, and the rest parameter gathers them again.

**Dry run:** three calls.

| Call | What is gathered into `values` | `values.length` |
|---|---|---|
| `countArguments()` | `[]` | 0 |
| `countArguments([1, 2, 3])` | `[[1, 2, 3]]`, one array inside the rest array | 1 |
| `countArguments(...[1, 2, 3])` | `[1, 2, 3]` | 3 |

**Time complexity:** O(n) in the number of arguments n, to gather them into the array.

**Space complexity:** O(n) for the rest array.

**Edge cases:** No arguments gives 0. `undefined` is a value, so passing it counts as one argument.

**Additional test:** `countArguments(undefined)` returns `1` (also asserted in the code above).

### Solution 11: Spread Into a Call

```js
const assert = require('node:assert/strict');

function biggestNumber(numbers) {
  return Math.max(...numbers);
}

assert.equal(biggestNumber([7, -2, 15, 8]), 15);
assert.equal(biggestNumber([-5, -9]), -5);
assert.equal(biggestNumber([4]), 4); // edge case: one number
assert.ok(Number.isNaN(Math.max([7, -2, 15, 8]))); // additional test: without spread the answer is NaN
console.log('Solution 11: all tests passed');
```

**Approach:** `Math.max` compares separate arguments, so the array has to be scattered first. Writing `...numbers` inside the call turns `Math.max(...[7, -2, 15, 8])` into `Math.max(7, -2, 15, 8)`. The last test shows what happens without the three dots: the whole array is converted to text and then to a number, which fails and gives `NaN`.

**Dry run:** the call `biggestNumber([7, -2, 15, 8])`.

| Step | What happens | Value |
|---|---|---|
| 1 | `numbers` holds the array. | `[7, -2, 15, 8]` |
| 2 | Spread scatters it into four arguments. | `Math.max(7, -2, 15, 8)` |
| 3 | `Math.max` picks the largest and `return` hands it back. | 15 |

**Time complexity:** O(n), where n is `numbers.length`: one pass to scatter and compare.

**Space complexity:** O(n) auxiliary, because the scattered arguments are held temporarily while the call runs.

**Edge cases:** One number returns itself. Engines limit how many arguments one call can take (often around a hundred thousand), so for enormous arrays a loop with a best-so-far box is the safe choice.

**Additional test:** `Math.max([7, -2, 15, 8])` is `NaN` (also asserted in the code above).

### Solution 12: Join Three Lists

```js
const assert = require('node:assert/strict');

function joinLists(first, second, third) {
  return [...first, ...second, ...third];
}

assert.deepEqual(joinLists([1], [2, 3], [4]), [1, 2, 3, 4]);
assert.deepEqual(joinLists([], [], []), []);
const left = [1, 2];
const joined = joinLists(left, [3], []);
assert.deepEqual(left, [1, 2]); // edge case: the input is untouched
assert.notEqual(joined, left); // additional test: a brand-new array, not an alias
const inner = [9];
assert.equal(joinLists([inner], [], [])[0], inner); // spread is shallow: the inner array is shared
console.log('Solution 12: all tests passed');
```

**Approach:** An array literal builds a new array, and each `...list` pours that list's items into it in order. Because the literal is new, the inputs are never changed. This is the shallow copy from the previous topic: the items themselves are copied by value or by reference, so an array stored inside an input is the same inner array in the result.

**Dry run:** the call `joinLists([1], [2, 3], [4])`.

| Step | What is poured in | The new array |
|---|---|---|
| start | | `[]` |
| 1 | `...first` | `[1]` |
| 2 | `...second` | `[1, 2, 3]` |
| 3 | `...third` | `[1, 2, 3, 4]` |

**Time complexity:** O(n), where n is the total number of items in the three lists.

**Space complexity:** O(n) for the new array.

**Edge cases:** Empty inputs pour nothing. Nested arrays are shared, not copied.

**Additional test:** `joinLists(left, [3], [])` is a different array from `left` (also asserted in the code above).

### Solution 13: Pipe Two Functions

```js
const assert = require('node:assert/strict');

function pipeTwo(first, second) {
  return (value) => second(first(value));
}

const addOneThenDouble = pipeTwo((n) => n + 1, (n) => n * 2);
const doubleThenAddOne = pipeTwo((n) => n * 2, (n) => n + 1);
assert.equal(addOneThenDouble(5), 12);
assert.equal(doubleThenAddOne(5), 11);

const log = [];
const logged = pipeTwo(
  (n) => {
    log.push('first');
    return n;
  },
  (n) => {
    log.push('second');
    return n;
  },
);
assert.deepEqual(log, []); // edge case: building the pipe runs nothing
logged(0);
assert.deepEqual(log, ['first', 'second']); // additional test: first runs before second
console.log('Solution 13: all tests passed');
```

**Approach:** `pipeTwo` returns an arrow function, and that arrow function is the one that waits for a `value`. Inside it, `first(value)` is worked out before `second(...)`, because an expression's inner call runs first. The two functions are remembered by closure, so the returned function can use them later, long after `pipeTwo` has finished.

**Dry run:** the call `pipeTwo((n) => n + 1, (n) => n * 2)(5)`, in two stages.

| Step | What happens | Result |
|---|---|---|
| 1 | `pipeTwo(...)` runs: it stores nothing yet, and returns the arrow function. | a function |
| 2 | That function is called with `value` = 5. | |
| 3 | `first(5)` runs: `5 + 1`. | 6 |
| 4 | `second(6)` runs: `6 * 2`. | 12 |

**Time complexity:** O(1) to build the pipe. Each call of the result costs one call of `first` plus one of `second`.

**Space complexity:** O(1) auxiliary. The closure keeps two references.

**Edge cases:** Building the pipe must not call either function (the `log` stays empty until the pipe is used). Swapping the two functions changes the answer.

**Additional test:** After `logged(0)`, the log is `['first', 'second']` (also asserted in the code above).

### Solution 14: Countdown Counter

```js
const assert = require('node:assert/strict');

function makeCountdown(start) {
  let current = start; // one box per countdown, remembered between calls
  return () => {
    const value = current;
    if (current > 0) {
      current -= 1;
    }
    return value;
  };
}

const next = makeCountdown(3);
assert.deepEqual([next(), next(), next(), next(), next()], [3, 2, 1, 0, 0]);
assert.equal(makeCountdown(0)(), 0); // edge case: starting at the floor
const first = makeCountdown(2);
const second = makeCountdown(2);
first();
assert.equal(second(), 2); // additional test: separate countdowns do not share a box
console.log('Solution 14: all tests passed');
```

**Approach:** `current` is declared in the factory and outside the returned function, so it is created once per countdown and survives between calls. Each call first saves the number to hand back (`value`), then lowers `current` unless it is already 0. Saving before lowering is what makes the first call return `start` instead of `start - 1`.

**Dry run:** `const next = makeCountdown(2);` then four calls to `next()`.

| Call | `value` saved | `current` before | `current > 0`? | `current` after | Returned |
|---|---|---|---|---|---|
| 1 | 2 | 2 | yes | 1 | 2 |
| 2 | 1 | 1 | yes | 0 | 1 |
| 3 | 0 | 0 | no | 0 | 0 |
| 4 | 0 | 0 | no | 0 | 0 |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per countdown. One remembered box.

**Edge cases:** `start` of 0 returns 0 forever. Two countdowns made by separate factory calls have separate boxes.

**Additional test:** After `first()`, the other countdown `second()` still returns `2` (also asserted in the code above).

### Solution 15: Build a Range Checker

```js
const assert = require('node:assert/strict');

function makeRangeChecker(low, high) {
  return (value) => value >= low && value <= high;
}

const isTeen = makeRangeChecker(13, 19);
assert.equal(isTeen(15), true);
assert.equal(isTeen(20), false);
assert.deepEqual([5, 13, 19, 25].filter(isTeen), [13, 19]);
assert.equal(isTeen(13) && isTeen(19), true); // edge case: both ends are included
const isSingleDigit = makeRangeChecker(0, 9);
assert.equal(isSingleDigit(15), false); // additional test: two checkers keep their own settings
assert.equal(isTeen(5), false);
console.log('Solution 15: all tests passed');
```

**Approach:** The factory's parameters `low` and `high` are boxes that the returned arrow function remembers. The arrow function takes one `value` and combines two questions with `&&`, which is `true` only when both are true. Because the result is a one-parameter function that returns a boolean, it can be passed straight to `filter`.

**Dry run:** `isTeen(20)` after `const isTeen = makeRangeChecker(13, 19);`.

| Step | Question | Answer |
|---|---|---|
| 1 | The call starts with `value` = 20; `low` (13) and `high` (19) are remembered. | |
| 2 | `value >= low`: 20 >= 13 | true |
| 3 | `value <= high`: 20 <= 19 | false |
| 4 | `true && false` | false is returned |

**Time complexity:** O(1) per check.

**Space complexity:** O(1) auxiliary. The closure keeps two numbers.

**Edge cases:** Values exactly equal to `low` or `high` are accepted. Each checker keeps its own settings.

**Additional test:** `makeRangeChecker(0, 9)(15)` is `false`, and the teen checker still rejects 5 (also asserted in the code above).

### Solution 16: Count the Matches

```js
const assert = require('node:assert/strict');

function countMatches(items, isMatch) {
  let count = 0;
  for (const item of items) {
    if (isMatch(item)) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countMatches([1, 2, 3, 4, 5, 6], (n) => n % 2 === 0), 3);
assert.equal(countMatches(['apple', 'kiwi', 'banana'], (word) => word.length > 4), 2);
assert.equal(countMatches([], () => true), 0); // edge case: nothing to count
assert.equal(countMatches([1, 2, 3], () => true), 3); // additional test: every item matches
console.log('Solution 16: all tests passed');
```

**Approach:** This is a counter from the counting topic with the yes-or-no question moved out into a callback. The helper owns the loop and the counter; the caller supplies `isMatch`. Counting directly needs only one number, whereas `filterByHand(items, isMatch).length` would build a whole array just to measure its length.

**Dry run:** the call `countMatches([1, 2, 3, 4], (n) => n % 2 === 0)`.

| Step | `item` | `isMatch(item)` | `count` afterwards |
|---|---|---|---|
| start | | | 0 |
| 1 | 1 | false | 0 |
| 2 | 2 | true | 1 |
| 3 | 3 | false | 1 |
| 4 | 4 | true | 2 |

**Time complexity:** O(n) calls of `isMatch`, where n is `items.length`.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** An empty list gives 0. A predicate that is always true gives `items.length`.

**Additional test:** `countMatches([1, 2, 3], () => true)` returns `3` (also asserted in the code above).

### Solution 17: Do Something for Each

```js
const assert = require('node:assert/strict');

function forEachByHand(items, action) {
  for (let index = 0; index < items.length; index += 1) {
    action(items[index], index);
  }
}

const seen = [];
const returned = forEachByHand(['x', 'y'], (item, index) => seen.push(index + ':' + item));
assert.deepEqual(seen, ['0:x', '1:y']);
assert.equal(returned, undefined); // the helper hands back nothing, even though push returned a number
let calls = 0;
forEachByHand([], () => {
  calls += 1;
});
assert.equal(calls, 0); // edge case: no items, no calls
const letters = [];
forEachByHand(['a', 'b', 'c'], (letter) => letters.push(letter));
assert.deepEqual(letters, ['a', 'b', 'c']); // additional test: order is first to last
console.log('Solution 17: all tests passed');
```

**Approach:** It is the loop of `mapByHand` without the results array. For each position the helper calls `action(item, index)` and simply drops whatever comes back, so a callback such as `seen.push(...)`, which returns a number, does not leak that number out. The callback's value is in what it **does** (a side effect on something outside), which is why `forEach` has no useful return value.

**Dry run:** the call `forEachByHand(['x', 'y'], (item, index) => seen.push(index + ':' + item))`.

| Step | `index` | `items[index]` | What the callback does | `seen` afterwards |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | 0 | `'x'` | pushes `'0:x'` | `['0:x']` |
| 2 | 1 | `'y'` | pushes `'1:y'` | `['0:x', '1:y']` |
| end | | | the function ends with no `return` | `undefined` is handed back |

**Time complexity:** O(n) calls of `action`, where n is `items.length`.

**Space complexity:** O(1) auxiliary. Nothing is collected.

**Edge cases:** An empty array never calls `action`. The order of calls is strictly first item to last.

**Additional test:** Pushing each letter gives `['a', 'b', 'c']`, in order (also asserted in the code above).

### Solution 18: Defaults for Repeat

```js
const assert = require('node:assert/strict');

function repeatText(text, times = 2, separator = '') {
  let result = '';
  for (let count = 0; count < times; count += 1) {
    if (count > 0) {
      result += separator;
    }
    result += text;
  }
  return result;
}

assert.equal(repeatText('ab'), 'abab');
assert.equal(repeatText('ab', 3, '-'), 'ab-ab-ab');
assert.equal(repeatText('ab', undefined, '-'), 'ab-ab');
assert.equal(repeatText('ab', 0), ''); // edge case: zero copies
assert.equal(repeatText('ab', 1, '-'), 'ab'); // additional test: one copy has no separator
console.log('Solution 18: all tests passed');
```

**Approach:** The defaults live in the parameter list, so the body can treat `times` and `separator` as ordinary values. A default is used when the argument is missing **or is `undefined`**, which lets a caller skip `times` and still supply a separator. The `if (count > 0)` check puts the separator between copies, never in front of the first or after the last.

**Dry run:** the call `repeatText('ab', 3, '-')`.

| Step | `count` | `count > 0`? | `result` afterwards |
|---|---|---|---|
| start | | | `''` |
| 1 | 0 | no | `'ab'` |
| 2 | 1 | yes, add `'-'` first | `'ab-ab'` |
| 3 | 2 | yes, add `'-'` first | `'ab-ab-ab'` |

**Time complexity:** O(t × (len(text) + len(separator))), where t is `times`: each copy appends a piece of text.

**Space complexity:** O(L) for the result string of length L; O(1) auxiliary beyond it.

**Edge cases:** `times` of 0 skips the loop and returns `''`. With one copy there is no separator. An omitted `times` means 2.

**Additional test:** `repeatText('ab', 1, '-')` returns `'ab'` (also asserted in the code above).

### Solution 19: Fix the Empty Result

```js
const assert = require('node:assert/strict');

function buggyKeepLongWords(words) {
  return words.filter((word) => {
    word.length > 4;
  });
}

function keepLongWords(words) {
  return words.filter((word) => {
    return word.length > 4;
  });
}

assert.deepEqual(keepLongWords(['apple', 'kiwi', 'banana']), ['apple', 'banana']);
assert.deepEqual(keepLongWords(['tree', 'sun']), []);
assert.deepEqual(keepLongWords([]), []); // edge case: no words
assert.deepEqual(buggyKeepLongWords(['apple', 'banana']), []); // additional test: the bug really returned nothing
console.log('Solution 19: all tests passed');
```

**Approach:** The cause is that an arrow function written with braces is a normal function body: it only hands a value back when it contains `return`. The buggy callback works out `word.length > 4` and throws the answer away, so it returns `undefined` for every word. `filter` treats `undefined` as "drop", and the result is always empty. Adding `return` hands the boolean back.

**Dry run:** the buggy callback on `['apple', 'kiwi']`, then the fixed one.

| Step | `word` | Buggy callback returns | Kept by buggy? | Fixed callback returns | Kept by fixed? |
|---|---|---|---|---|---|
| 1 | `'apple'` | `undefined` | no | true | yes |
| 2 | `'kiwi'` | `undefined` | no | false | no |

**Time complexity:** O(n) callback calls, where n is `words.length`.

**Space complexity:** O(k) for the new array of kept words (k up to n); O(1) auxiliary beyond it.

**Edge cases:** Words of exactly 4 letters are dropped, because the test is `> 4`. An empty list gives an empty list.

**Additional test:** The buggy version returns `[]` for `['apple', 'banana']` (also asserted in the code above).

#### Improved approach: drop the braces

```js
const assert = require('node:assert/strict');

function keepLongWords(words) {
  return words.filter((word) => word.length > 4);
}

assert.deepEqual(keepLongWords(['apple', 'kiwi', 'banana']), ['apple', 'banana']);
assert.deepEqual(keepLongWords(['tree', 'sun']), []);
assert.deepEqual(keepLongWords([]), []);
console.log('Solution 19 (improved): all tests passed');
```

**Trade-offs:** Without braces the arrow function returns its single expression automatically, so there is nothing to forget. Use braces only when the callback needs several statements, and then write `return` explicitly.

### Solution 20: Fix the Early Call

```js
const assert = require('node:assert/strict');

function toShout(text) {
  return text.toUpperCase() + '!';
}

function shoutAll(words) {
  return words.map(toShout);
}

assert.deepEqual(shoutAll(['hi', 'yo']), ['HI!', 'YO!']);
assert.deepEqual(shoutAll([]), []); // edge case: the buggy version crashed even here
assert.deepEqual(shoutAll(['a']), ['A!']);
assert.throws(() => toShout(), TypeError); // additional test: calling it with nothing is what crashed
console.log('Solution 20: all tests passed');
```

**Approach:** `map` needs a function to call once per word. `toShout()` with parentheses runs the helper right now, with no input, so `text` is `undefined` and `text.toUpperCase()` throws before `map` has started. Removing the parentheses passes the function itself, and `map` calls it with each word.

**Dry run:** the buggy line against the fixed line, for `shoutAll(['hi'])`.

| Step | Buggy `words.map(toShout())` | Fixed `words.map(toShout)` |
|---|---|---|
| 1 | JavaScript evaluates the argument first: `toShout()` runs with `text` equal to `undefined`. | `toShout` is just looked up; nothing runs. |
| 2 | `undefined.toUpperCase()` throws a `TypeError`. `map` never starts. | `map` starts and calls `toShout('hi')`. |
| 3 | (the program has stopped) | `'HI!'` is collected; `['HI!']` is returned. |

**Time complexity:** O(n) calls of `toShout`, where n is `words.length`.

**Space complexity:** O(n) for the new array.

**Edge cases:** The empty list also crashed in the buggy version, because the early call happens before `map` looks at the array.

**Additional test:** `toShout()` with no argument throws a `TypeError` (also asserted in the code above).

#### Improved approach: an explicit arrow function

```js
const assert = require('node:assert/strict');

function addSuffix(text, suffix = '!') {
  return text + suffix;
}

// map also passes the index as a second argument, so the helper's `suffix` receives 0, 1, ...
assert.deepEqual(['a', 'b'].map(addSuffix), ['a0', 'b1']);
assert.deepEqual(['a', 'b'].map((word) => addSuffix(word)), ['a!', 'b!']);
console.log('Solution 20 (improved): all tests passed');
```

**Trade-offs:** `map(toShout)` is shortest and fine when the helper takes exactly one input. The built-in `map` passes three arguments (item, index, array), so a helper with a second optional parameter silently receives the index. Wrapping the call, `(word) => addSuffix(word)`, passes only what you intend.

### Solution 21: Chunk With Padding

```js
const assert = require('node:assert/strict');

function chunkWithFill(items, size, filler = null) {
  const pieces = [];
  for (let start = 0; start < items.length; start += size) {
    const piece = items.slice(start, start + size); // a new array, so items is never changed
    while (piece.length < size) {
      piece.push(filler);
    }
    pieces.push(piece);
  }
  return pieces;
}

assert.deepEqual(chunkWithFill([1, 2, 3, 4, 5], 2, 0), [[1, 2], [3, 4], [5, 0]]);
assert.deepEqual(chunkWithFill([1, 2, 3, 4], 2), [[1, 2], [3, 4]]);
assert.deepEqual(chunkWithFill(['a'], 3), [['a', null, null]]);
assert.deepEqual(chunkWithFill([], 3), []); // edge case: no pieces at all
const original = [1, 2, 3];
chunkWithFill(original, 2, 9);
assert.deepEqual(original, [1, 2, 3]); // additional test: the input is untouched
console.log('Solution 21: all tests passed');
```

**Approach:** `start` jumps through the array in steps of `size`. At each jump `slice` cuts a piece, which is a **copy**, so padding it cannot damage `items`. Only the last piece can be short, and the `while` loop pushes `filler` until it reaches `size`. The default `filler = null` means the caller may leave it out.

**Dry run:** the call `chunkWithFill([1, 2, 3, 4, 5], 2, 0)`.

| Step | `start` | `piece` from `slice` | After padding | `pieces` afterwards |
|---|---|---|---|---|
| 1 | 0 | `[1, 2]` | `[1, 2]` | `[[1, 2]]` |
| 2 | 2 | `[3, 4]` | `[3, 4]` | `[[1, 2], [3, 4]]` |
| 3 | 4 | `[5]` | `[5, 0]` | `[[1, 2], [3, 4], [5, 0]]` |
| 4 | 6 | (loop ends: 6 is not below 5) | | returned |

**Time complexity:** O(n + size), where n is `items.length`: every item is copied once and at most `size - 1` fillers are pushed.

**Space complexity:** O(n + size) for the result; O(1) auxiliary beyond it.

**Edge cases:** An empty list never enters the loop. A `size` larger than the list gives a single, fully padded piece. `size` must be at least 1, or `start` would never move.

**Additional test:** `chunkWithFill(original, 2, 9)` leaves `original` as `[1, 2, 3]` (also asserted in the code above).

### Solution 22: Sum of Small Primes

```js
const assert = require('node:assert/strict');

function isPrimeNumber(n) {
  if (n < 2) {
    return false;
  }
  // Stop at the square root: a larger divisor would pair with a smaller one already tried.
  for (let divisor = 2; divisor * divisor <= n; divisor += 1) {
    if (n % divisor === 0) {
      return false;
    }
  }
  return true;
}

function sumOfPrimesBelow(limit) {
  let total = 0;
  for (let number = 2; number < limit; number += 1) {
    if (isPrimeNumber(number)) {
      total += number;
    }
  }
  return total;
}

assert.equal(sumOfPrimesBelow(10), 17);
assert.equal(sumOfPrimesBelow(2), 0);
assert.equal(sumOfPrimesBelow(30), 129);
assert.equal(isPrimeNumber(1), false);
assert.equal(isPrimeNumber(2), true); // edge case: the smallest prime
assert.equal(isPrimeNumber(49), false); // additional test: a square of a prime
assert.equal(sumOfPrimesBelow(0), 0);
console.log('Solution 22: all tests passed');
```

**Approach:** Each helper has one job and can be tested alone. `isPrimeNumber` rejects numbers below 2, then tries divisors while `divisor * divisor <= n`; if none divides `n`, it is prime. `sumOfPrimesBelow` is a plain accumulator loop that asks the helper about each number from 2 up to `limit - 1`, so none of the divisor logic is repeated.

**Dry run:** the call `sumOfPrimesBelow(10)`.

| Step | `number` | `isPrimeNumber(number)` | `total` afterwards |
|---|---|---|---|
| start | | | 0 |
| 1 | 2 | true | 2 |
| 2 | 3 | true | 5 |
| 3 | 4 | false (2 divides it) | 5 |
| 4 | 5 | true | 10 |
| 5 | 6 | false | 10 |
| 6 | 7 | true | 17 |
| 7 | 8 | false | 17 |
| 8 | 9 | false (3 divides it) | 17 |

**Time complexity:** O(L × √L), where L is `limit`: up to L numbers, each tested with at most about √L divisions.

**Space complexity:** O(1) auxiliary. Two integer boxes.

**Edge cases:** `limit` of 0, 1 or 2 gives 0, because no number from 2 up to `limit - 1` exists. The number `limit` itself is excluded.

**Additional test:** `isPrimeNumber(49)` is `false` because 7 × 7 = 49 (also asserted in the code above).

### Solution 23: Count Word Lengths

```js
const assert = require('node:assert/strict');

function countWordLengths(words) {
  return words.reduce((counts, word) => {
    const length = word.length;
    counts[length] = (counts[length] || 0) + 1; // an unseen length reads undefined, so start at 0
    return counts;
  }, {});
}

assert.deepEqual(countWordLengths(['cat', 'dog', 'horse']), { 3: 2, 5: 1 });
assert.deepEqual(countWordLengths(['', 'a', '']), { 0: 2, 1: 1 });
assert.deepEqual(countWordLengths([]), {}); // edge case: the start value is the answer
const original = ['cat', 'dog'];
countWordLengths(original);
assert.deepEqual(original, ['cat', 'dog']); // additional test: the input is untouched
console.log('Solution 23: all tests passed');
```

**Approach:** The accumulator is an object that starts empty. Each word's length picks the bucket, and the callback raises that bucket by one. The object was created by the `reduce` call itself, so changing it inside the callback is safe: nobody else holds it. The last line of the callback, `return counts;`, hands the same object to the next pass.

**Dry run:** the call `countWordLengths(['cat', 'dog', 'horse'])`.

| Step | `word` | `length` | `counts` before | `counts` after |
|---|---|---|---|---|
| start | | | | `{}` |
| 1 | `'cat'` | 3 | `{}` | `{ 3: 1 }` |
| 2 | `'dog'` | 3 | `{ 3: 1 }` | `{ 3: 2 }` |
| 3 | `'horse'` | 5 | `{ 3: 2 }` | `{ 3: 2, 5: 1 }` |

**Time complexity:** O(n), where n is `words.length`. Each step reads and writes one key.

**Space complexity:** O(d) for the result, where d is the number of different lengths (at most n).

**Edge cases:** The empty string has length 0, and a first sighting reads `undefined || 0`, which is 0, so the count correctly becomes 1. Without a start value, `reduce` would use the first **word** as the accumulator and break.

**Additional test:** The input array is unchanged after the call (also asserted in the code above).

### Solution 24: Longest Word with Reduce

```js
const assert = require('node:assert/strict');

function longestWord(words) {
  return words.reduce((best, word) => {
    if (word.length > best.length) {
      return word;
    }
    return best;
  }, '');
}

assert.equal(longestWord(['kiwi', 'banana', 'apple', 'cherry']), 'banana');
assert.equal(longestWord(['pear']), 'pear');
assert.equal(longestWord([]), ''); // edge case: nothing to choose from
assert.equal(longestWord(['aa', 'bb']), 'aa'); // additional test: a tie keeps the earlier word
console.log('Solution 24: all tests passed');
```

**Approach:** This reduce does not add anything up. The accumulator is "the best word so far", and the callback returns either the new word or the old best. The start value `''` has length 0, so any non-empty word can beat it, and it is also the required answer for an empty list. Using `>` (not `>=`) means an equal-length later word never replaces the earlier one.

**Dry run:** the call `longestWord(['kiwi', 'banana', 'apple', 'cherry'])`.

| Step | `word` | `best` before | `word.length > best.length` | `best` after |
|---|---|---|---|---|
| start | | | | `''` |
| 1 | `'kiwi'` | `''` | 4 > 0, yes | `'kiwi'` |
| 2 | `'banana'` | `'kiwi'` | 6 > 4, yes | `'banana'` |
| 3 | `'apple'` | `'banana'` | 5 > 6, no | `'banana'` |
| 4 | `'cherry'` | `'banana'` | 6 > 6, no | `'banana'` |

**Time complexity:** O(n), where n is `words.length`. One comparison per word.

**Space complexity:** O(1) auxiliary. The accumulator is a reference to a word that already exists.

**Edge cases:** Empty list gives `''`. A list of only empty strings also gives `''`. Ties go to the earlier word.

**Additional test:** `longestWord(['aa', 'bb'])` returns `'aa'` (also asserted in the code above).

### Solution 25: Look Up the Operation

```js
const assert = require('node:assert/strict');

function calculate(operationName, a, b) {
  const operations = {
    add: (x, y) => x + y,
    subtract: (x, y) => x - y,
    multiply: (x, y) => x * y,
    divide: (x, y) => x / y,
  };
  if (!Object.hasOwn(operations, operationName)) {
    throw new Error('Unknown operation: ' + operationName);
  }
  return operations[operationName](a, b);
}

assert.equal(calculate('add', 2, 3), 5);
assert.equal(calculate('divide', 8, 2), 4);
assert.equal(calculate('subtract', 2, 5), -3);
assert.throws(() => calculate('power', 2, 3), { message: 'Unknown operation: power' });
assert.throws(() => calculate('toString', 2, 3), Error); // edge case: an inherited name is not an operation
assert.equal(calculate('divide', 1, 0), Infinity); // additional test: no special handling for zero
console.log('Solution 25: all tests passed');
```

**Approach:** Functions are values, so an object can store them under names. `operations[operationName]` fetches the right function and `(a, b)` calls it. A table of functions replaces a long chain of `if` statements, and adding an operation means adding one line. Every object also inherits keys such as `toString` from `Object.prototype`, so `Object.hasOwn` checks that the name is one of the four keys written in the table.

**Dry run:** the call `calculate('divide', 8, 2)`, then `calculate('toString', 2, 3)`.

| Step | Call | Check | What happens |
|---|---|---|---|
| 1 | `calculate('divide', 8, 2)` | `Object.hasOwn(operations, 'divide')` is true | the guard is skipped |
| 2 | | `operations['divide']` | fetches `(x, y) => x / y` |
| 3 | | `(8, 2)` | calls it: 4 is returned |
| 4 | `calculate('toString', 2, 3)` | `Object.hasOwn(operations, 'toString')` is false | the guard throws `Unknown operation: toString` |

**Time complexity:** O(1) per call: one property lookup and one function call.

**Space complexity:** O(1) auxiliary. The table has a fixed four entries.

**Edge cases:** Unknown names throw, including inherited ones such as `'toString'` and `'constructor'`. Dividing by zero returns `Infinity`, as the problem allows.

**Additional test:** `calculate('divide', 1, 0)` returns `Infinity` (also asserted in the code above).

### Solution 26: Apply Every Function

```js
const assert = require('node:assert/strict');

function applyAll(functions, value) {
  const results = [];
  for (const fn of functions) {
    results.push(fn(value));
  }
  return results;
}

assert.deepEqual(applyAll([(n) => n + 1, (n) => n * 2, (n) => n * n], 5), [6, 10, 25]);
assert.deepEqual(applyAll([(text) => text.length, (text) => text.toUpperCase()], 'hey'), [3, 'HEY']);
assert.deepEqual(applyAll([], 7), []); // edge case: no functions, no answers
assert.deepEqual(applyAll([Math.abs, Math.sign], -4), [4, -1]); // additional test: built-in functions are values too
console.log('Solution 26: all tests passed');
```

**Approach:** The loop variable `fn` is a box that holds one function from the array in each pass, and `fn(value)` calls it. Every function receives the **original** `value`, which is what separates this helper from a pipeline, where each answer feeds the next function. The answers are collected in the same order as the functions.

**Dry run:** the call `applyAll([(n) => n + 1, (n) => n * 2, (n) => n * n], 5)`.

| Step | `fn` | `fn(5)` | `results` afterwards |
|---|---|---|---|
| start | | | `[]` |
| 1 | `(n) => n + 1` | 6 | `[6]` |
| 2 | `(n) => n * 2` | 10 | `[6, 10]` |
| 3 | `(n) => n * n` | 25 | `[6, 10, 25]` |

**Time complexity:** O(f) calls, where f is `functions.length`, plus the cost of each function.

**Space complexity:** O(f) for the results array.

**Edge cases:** An empty array of functions gives `[]`. Built-in functions such as `Math.abs` work like any other function value.

**Additional test:** `applyAll([Math.abs, Math.sign], -4)` returns `[4, -1]` (also asserted in the code above).

### Solution 27: Run Only Once

```js
const assert = require('node:assert/strict');

function runOnce(action) {
  let hasRun = false; // remembered between calls
  let result;
  return (...args) => {
    if (!hasRun) {
      hasRun = true;
      result = action(...args);
    }
    return result;
  };
}

let calls = 0;
const setup = runOnce((name) => {
  calls += 1;
  return 'hello ' + name;
});
assert.equal(setup('Maya'), 'hello Maya');
assert.equal(setup('Sam'), 'hello Maya'); // later arguments are ignored
assert.equal(calls, 1);
assert.equal(runOnce((a, b) => a + b)(2, 3), 5); // additional test: every argument is forwarded
const other = runOnce(() => undefined);
assert.equal(other(), undefined); // edge case: an action that returns nothing still counts as having run
assert.equal(other(), undefined);
console.log('Solution 27: all tests passed');
```

**Approach:** The two boxes `hasRun` and `result` sit in `runOnce`, outside the returned function, so there is one pair per wrapper and they survive between calls. The returned function gathers its arguments with a rest parameter (`...args`) and forwards them with spread (`action(...args)`), so it works for an action of any number of inputs. The flag is set to `true` before the action runs, and later calls skip straight to `return result`.

**Dry run:** the calls `setup('Maya')` and `setup('Sam')`.

| Call | `hasRun` before | Action runs? | `result` after | `calls` | Returned |
|---|---|---|---|---|---|
| `setup('Maya')` | false | yes, with `args` = `['Maya']` | `'hello Maya'` | 1 | `'hello Maya'` |
| `setup('Sam')` | true | no | `'hello Maya'` | 1 | `'hello Maya'` |

**Time complexity:** O(1) per call, plus the one time the action runs.

**Space complexity:** O(1) auxiliary: one flag and one remembered result per wrapper (plus the rest array for the arguments).

**Edge cases:** An action that returns `undefined` is still remembered as run, because the flag, not the result, records it. Two wrappers made by separate `runOnce` calls do not share their memory.

**Additional test:** `runOnce((a, b) => a + b)(2, 3)` returns `5` (also asserted in the code above).

### Solution 28: Counter With Settings

```js
const assert = require('node:assert/strict');

function makeStepCounter(start = 0, step = 1) {
  let current = start; // one box per counter, shared by next and reset
  return {
    next() {
      const value = current;
      current += step;
      return value;
    },
    reset() {
      current = start;
    },
  };
}

const counter = makeStepCounter(10, 5);
assert.deepEqual([counter.next(), counter.next()], [10, 15]);
assert.equal(counter.reset(), undefined);
assert.equal(counter.next(), 10);
const plain = makeStepCounter();
assert.deepEqual([plain.next(), plain.next()], [0, 1]);
const down = makeStepCounter(5, -2); // edge case: a negative step counts down
assert.deepEqual([down.next(), down.next(), down.next()], [5, 3, 1]);
assert.equal(plain.next(), 2); // additional test: other counters did not disturb this one
console.log('Solution 28: all tests passed');
```

**Approach:** `current` is declared in the factory and outside the returned object, so each factory call creates its own box and both methods see the same one. `next` saves the value to hand back before advancing, so the first call returns `start`. The defaults `start = 0` and `step = 1` apply when an argument is missing. `reset` only assigns, so it returns `undefined`.

**Dry run:** `const counter = makeStepCounter(10, 5);` then `next()`, `next()`, `reset()`, `next()`.

| Call | `current` before | `value` saved | `current` after | Returned |
|---|---|---|---|---|
| `next()` | 10 | 10 | 15 | 10 |
| `next()` | 15 | 15 | 20 | 15 |
| `reset()` | 20 | | 10 | `undefined` |
| `next()` | 10 | 10 | 15 | 10 |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per counter.

**Edge cases:** A negative `step` counts down. Counters from separate factory calls are independent. Calling `reset()` before `next()` changes nothing.

**Additional test:** `plain.next()` still returns `2` after the other counters were used (also asserted in the code above).

### Solution 29: Split by a Rule

```js
const assert = require('node:assert/strict');

function partitionBy(items, isMatch) {
  const matching = [];
  const others = [];
  for (const item of items) {
    if (isMatch(item)) {
      matching.push(item);
    } else {
      others.push(item);
    }
  }
  return [matching, others];
}

assert.deepEqual(partitionBy([1, 2, 3, 4, 5], (n) => n % 2 === 0), [[2, 4], [1, 3, 5]]);
assert.deepEqual(partitionBy([7, 9], (n) => n > 0), [[7, 9], []]);
assert.deepEqual(partitionBy([], () => true), [[], []]); // edge case: two empty arrays
let questions = 0;
partitionBy([1, 2, 3], () => {
  questions += 1;
  return true;
});
assert.equal(questions, 3); // additional test: the predicate is called once per item
console.log('Solution 29: all tests passed');
```

**Approach:** Two arrays are filled in one loop, and the predicate's answer decides which one receives the item. Every item goes into exactly one array, and the order is preserved. Calling `filter` twice, once with the predicate and once with its opposite, gives the same arrays but asks the predicate `2n` times, which matters if the predicate is slow.

**Dry run:** the call `partitionBy([1, 2, 3, 4, 5], (n) => n % 2 === 0)`.

| Step | `item` | `isMatch(item)` | `matching` | `others` |
|---|---|---|---|---|
| start | | | `[]` | `[]` |
| 1 | 1 | false | `[]` | `[1]` |
| 2 | 2 | true | `[2]` | `[1]` |
| 3 | 3 | false | `[2]` | `[1, 3]` |
| 4 | 4 | true | `[2, 4]` | `[1, 3]` |
| 5 | 5 | false | `[2, 4]` | `[1, 3, 5]` |

**Time complexity:** O(n) predicate calls, where n is `items.length`.

**Space complexity:** O(n) for the two result arrays together.

**Edge cases:** An empty input gives `[[], []]`. If every item matches, the second array is empty, and the other way round.

**Additional test:** For three items the predicate is called exactly 3 times (also asserted in the code above).

### Solution 30: Fresh Default Each Call

```js
const assert = require('node:assert/strict');

function addTag(tag, tags = []) {
  return [...tags, tag];
}

const first = addTag('js');
const second = addTag('css');
assert.deepEqual(first, ['js']);
assert.deepEqual(second, ['css']); // not ['js', 'css']: nothing is shared between calls
const base = ['js'];
assert.deepEqual(addTag('css', base), ['js', 'css']);
assert.deepEqual(base, ['js']); // edge case: the caller's array is untouched
let builds = 0;
function makeDefault() {
  builds += 1;
  return [];
}
function withDefault(list = makeDefault()) {
  return list;
}
withDefault();
withDefault();
withDefault([1]);
assert.equal(builds, 2); // additional test: the default runs per call, and only when it is needed
console.log('Solution 30: all tests passed');
```

**Approach:** The default expression `[]` is evaluated each time the function runs without a second argument, so every such call gets its own empty array. The body then builds a **new** array with spread, which copies the items of `tags` and adds `tag`, instead of `push`ing onto `tags` and changing the caller's data. The `builds` counter proves the point: the default expression ran for the two calls that needed it and not for the call that supplied `[1]`.

**Dry run:** `addTag('js')`, `addTag('css')`, then `addTag('css', ['js'])`.

| Call | `tags` inside | New array returned | Anything shared? |
|---|---|---|---|
| `addTag('js')` | a fresh `[]` | `['js']` | no |
| `addTag('css')` | another fresh `[]` | `['css']` | no |
| `addTag('css', base)` | the caller's `base` (`['js']`) | `['js', 'css']` (a copy) | `base` is only read |

**Time complexity:** O(n), where n is `tags.length`: spread copies each item once.

**Space complexity:** O(n) for the returned array.

**Edge cases:** An explicitly passed `undefined` also triggers the default. An empty `tags` array gives a one-item array.

**Additional test:** The default expression runs once per call that needs it (the `builds` counter, also asserted in the code above).

### Solution 31: Fix the Shared Counter

```js
const assert = require('node:assert/strict');

// The buggy version from the problem, kept here to show the difference.
let sharedCount = 0;
function makeSharedCounter() {
  return () => {
    sharedCount += 1;
    return sharedCount;
  };
}

function makeSeparateCounter() {
  let count = 0; // created once per counter, remembered between its calls
  return () => {
    count += 1;
    return count;
  };
}

const a = makeSeparateCounter();
const b = makeSeparateCounter();
assert.deepEqual([a(), a(), b()], [1, 2, 1]);
assert.equal(a(), 3); // edge case: a keeps counting from its own box
assert.equal(b(), 2);
const x = makeSharedCounter();
const y = makeSharedCounter();
assert.deepEqual([x(), x(), y()], [1, 2, 3]); // additional test: the buggy version shares one box
console.log('Solution 31: all tests passed');
```

**Approach:** The bug is the **place** of the box. A top-level `count` exists once for the whole file, so every counter updates it. Moving `let count = 0;` into the factory, above the `return`, makes JavaScript create a new box each time the factory is called, and the returned arrow function keeps that particular box alive (a closure). The box is outside the arrow function, so it is not rebuilt on each use.

**Dry run:** `a()`, `a()`, `b()` with the fixed factory.

| Step | Call | Box used | Box value after | Returned |
|---|---|---|---|---|
| 1 | `a()` | a's `count` | 1 | 1 |
| 2 | `a()` | a's `count` | 2 | 2 |
| 3 | `b()` | b's `count` (a different box, still 0 before) | 1 | 1 |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per counter.

**Edge cases:** Putting the box **inside** the returned arrow function would also be wrong: it would be rebuilt on every call and always return 1. The box belongs between the two: in the factory, outside the arrow.

**Additional test:** The shared-box version returns `1, 2, 3` for `x(), x(), y()` (also asserted in the code above).

### Solution 32: Two Counters, One Script

```js
const assert = require('node:assert/strict');

function makeTally() {
  let count = 0;
  return () => {
    count += 1;
    return count;
  };
}

function runCounterScript(script) {
  const counterA = makeTally();
  const counterB = makeTally();
  const answers = [];
  for (const letter of script) {
    if (letter === 'a') {
      answers.push(counterA());
    } else {
      answers.push(counterB());
    }
  }
  return answers;
}

assert.deepEqual(runCounterScript('aab'), [1, 2, 1]);
assert.deepEqual(runCounterScript('baabba'), [1, 1, 2, 2, 3, 3]);
assert.deepEqual(runCounterScript(''), []); // edge case: no letters
assert.deepEqual(runCounterScript('aab'), [1, 2, 1]); // additional test: a second run starts from fresh counters
console.log('Solution 32: all tests passed');
```

**Approach:** `makeTally` is a counter factory, so each call produces a function with its own `count`. `runCounterScript` makes two of them at the start of every run, which is why a second run begins at 1 again. A `for...of` loop over a string visits one character at a time, and the letter decides which counter is called.

**Dry run:** the call `runCounterScript('baabba')`.

| Step | `letter` | Counter called | That counter's `count` after | `answers` afterwards |
|---|---|---|---|---|
| 1 | `'b'` | B | 1 | `[1]` |
| 2 | `'a'` | A | 1 | `[1, 1]` |
| 3 | `'a'` | A | 2 | `[1, 1, 2]` |
| 4 | `'b'` | B | 2 | `[1, 1, 2, 2]` |
| 5 | `'b'` | B | 3 | `[1, 1, 2, 2, 3]` |
| 6 | `'a'` | A | 3 | `[1, 1, 2, 2, 3, 3]` |

**Time complexity:** O(n), where n is `script.length`.

**Space complexity:** O(n) for the answers; O(1) auxiliary beyond that (two counters).

**Edge cases:** An empty script gives `[]`. Because the counters are created inside `runCounterScript`, no state survives from one run to the next.

**Additional test:** Running `'aab'` a second time gives `[1, 2, 1]` again (also asserted in the code above).

### Solution 33: Totals Per Category

```js
const assert = require('node:assert/strict');

function totalsByCategory(purchases) {
  return purchases.reduce((totals, purchase) => {
    totals[purchase.category] = (totals[purchase.category] || 0) + purchase.amount;
    return totals;
  }, {});
}

const purchases = [
  { category: 'food', amount: 5 },
  { category: 'books', amount: 12 },
  { category: 'food', amount: 3 },
];
assert.deepEqual(totalsByCategory(purchases), { food: 8, books: 12 });
assert.deepEqual(totalsByCategory([]), {}); // edge case: no purchases
assert.deepEqual(totalsByCategory([{ category: 'gifts', amount: 0 }]), { gifts: 0 }); // additional test: a zero amount still creates the key
assert.equal(purchases.length, 3); // the input array is untouched
console.log('Solution 33: all tests passed');
```

**Approach:** This is the counting reduce with one change: instead of adding 1, it adds the purchase's amount. The accumulator is an empty object created by the `reduce` call, so writing into it is safe. A category seen for the first time reads `undefined`, and `|| 0` turns that into a starting total of 0. The callback returns `totals` so that the next pass receives it.

**Dry run:** the call `totalsByCategory(purchases)` with the three purchases above.

| Step | `purchase` | `totals` before | `totals` after |
|---|---|---|---|
| start | | | `{}` |
| 1 | food, 5 | `{}` | `{ food: 5 }` |
| 2 | books, 12 | `{ food: 5 }` | `{ food: 5, books: 12 }` |
| 3 | food, 3 | `{ food: 5, books: 12 }` | `{ food: 8, books: 12 }` |

**Time complexity:** O(n), where n is `purchases.length`.

**Space complexity:** O(c) for the result, where c is the number of different categories.

**Edge cases:** An empty list gives `{}`. An amount of 0 still creates the key, because the assignment happens anyway (`(undefined || 0) + 0` is 0).

**Additional test:** `totalsByCategory([{ category: 'gifts', amount: 0 }])` returns `{ gifts: 0 }` (also asserted in the code above).

### Solution 34: Min and Max in One Pass

```js
const assert = require('node:assert/strict');

function minAndMax(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  const start = { min: numbers[0], max: numbers[0] };
  return numbers.reduce((best, number) => {
    return {
      min: number < best.min ? number : best.min,
      max: number > best.max ? number : best.max,
    };
  }, start);
}

assert.deepEqual(minAndMax([4, -2, 9, 0]), { min: -2, max: 9 });
assert.deepEqual(minAndMax([5]), { min: 5, max: 5 });
assert.equal(minAndMax([]), null); // edge case: no numbers
assert.deepEqual(minAndMax([3, 3, 3]), { min: 3, max: 3 }); // additional test: all equal
console.log('Solution 34: all tests passed');
```

**Approach:** The accumulator carries two facts at once: the smallest and the largest number seen so far. It starts with both set to the first number, which is the right answer for a one-item list and a safe start for longer ones (no made-up `Infinity` is needed). Each pass returns a **new** object, so the starting object is never mutated and the callback has no side effects. One loop therefore does the work of two.

**Dry run:** the call `minAndMax([4, -2, 9, 0])`.

| Step | `number` | `best` before | `best` after |
|---|---|---|---|
| start | | | `{ min: 4, max: 4 }` |
| 1 | 4 | `{ min: 4, max: 4 }` | `{ min: 4, max: 4 }` |
| 2 | -2 | `{ min: 4, max: 4 }` | `{ min: -2, max: 4 }` |
| 3 | 9 | `{ min: -2, max: 4 }` | `{ min: -2, max: 9 }` |
| 4 | 0 | `{ min: -2, max: 9 }` | `{ min: -2, max: 9 }` |

**Time complexity:** O(n), where n is `numbers.length`: one pass, two comparisons per number.

**Space complexity:** O(1) auxiliary per step (a small object is created each pass and discarded).

**Edge cases:** The empty list returns `null` before `reduce` runs. The first number is compared with itself, which does no harm.

**Additional test:** `minAndMax([3, 3, 3])` returns `{ min: 3, max: 3 }` (also asserted in the code above).

### Solution 35: Running Totals

```js
const assert = require('node:assert/strict');

function runningTotals(numbers) {
  return numbers.reduce((totals, number) => {
    const previous = totals.length === 0 ? 0 : totals[totals.length - 1];
    totals.push(previous + number);
    return totals;
  }, []);
}

assert.deepEqual(runningTotals([1, 2, 3, 4]), [1, 3, 6, 10]);
assert.deepEqual(runningTotals([5, -2, 4]), [5, 3, 7]);
assert.deepEqual(runningTotals([]), []); // edge case: nothing to add
const original = [2, 2];
runningTotals(original);
assert.deepEqual(original, [2, 2]); // additional test: the input is untouched
console.log('Solution 35: all tests passed');
```

**Approach:** The accumulator is the list of totals built so far. The last entry is the total up to the previous number, so the new entry is that value plus the current number. For the first number the list is empty and the total so far is 0. The `[]` start value is created by the `reduce` call, so pushing onto it is safe, and the callback returns it for the next pass.

**Dry run:** the call `runningTotals([5, -2, 4])`.

| Step | `number` | `previous` | `totals` after |
|---|---|---|---|
| start | | | `[]` |
| 1 | 5 | 0 (the list is empty) | `[5]` |
| 2 | -2 | 5 | `[5, 3]` |
| 3 | 4 | 3 | `[5, 3, 7]` |

**Time complexity:** O(n), where n is `numbers.length`. Each pass does one `push`.

**Space complexity:** O(n) for the result.

**Edge cases:** An empty list gives `[]`. Negative numbers lower the total. The input array is only read.

**Additional test:** After `runningTotals(original)`, `original` is still `[2, 2]` (also asserted in the code above).

### Solution 36: Flatten One Level

```js
const assert = require('node:assert/strict');

function flattenOnce(listOfLists) {
  return listOfLists.reduce((flat, list) => [...flat, ...list], []);
}

assert.deepEqual(flattenOnce([[1, 2], [3], [4, 5]]), [1, 2, 3, 4, 5]);
assert.deepEqual(flattenOnce([[1, [2]], [3]]), [1, [2], 3]);
assert.deepEqual(flattenOnce([]), []); // edge case: no lists
assert.deepEqual(flattenOnce([[], [1], []]), [1]); // additional test: empty inner lists add nothing
console.log('Solution 36: all tests passed');
```

**Approach:** The accumulator is the flat list so far. On every pass the callback returns a **new** array: the spread of the accumulator followed by the spread of the next list. That is clear and never changes anything, but each pass **copies everything collected so far** again, which is the cost explored below. Spread removes exactly one level, so an inner array such as `[2]` stays an item.

**Dry run:** the call `flattenOnce([[1, 2], [3], [4, 5]])`, counting how many items each pass copies.

| Step | `list` | `flat` before | New array returned | Items copied this pass |
|---|---|---|---|---|
| start | | | | `[]` is the start value |
| 1 | `[1, 2]` | `[]` | `[1, 2]` | 0 + 2 = 2 |
| 2 | `[3]` | `[1, 2]` | `[1, 2, 3]` | 2 + 1 = 3 |
| 3 | `[4, 5]` | `[1, 2, 3]` | `[1, 2, 3, 4, 5]` | 3 + 2 = 5 |

**Time complexity:** O(n × m) in the worst case, where m is the number of inner lists and n is the total number of items: pass i copies all the items gathered so far. With m lists of one item each that is about n²/2 copies.

**Space complexity:** O(n) for the result, plus a discarded intermediate array on every pass (the garbage collector reclaims them).

**Edge cases:** An empty outer list gives `[]`. Empty inner lists contribute nothing. Items nested deeper are not flattened.

**Additional test:** `flattenOnce([[], [1], []])` returns `[1]` (also asserted in the code above).

#### Improved approach: push onto one accumulator

```js
const assert = require('node:assert/strict');

function flattenOnce(listOfLists) {
  return listOfLists.reduce((flat, list) => {
    for (const item of list) {
      flat.push(item);
    }
    return flat;
  }, []);
}

assert.deepEqual(flattenOnce([[1, 2], [3], [4, 5]]), [1, 2, 3, 4, 5]);
assert.deepEqual(flattenOnce([[1, [2]], [3]]), [1, [2], 3]);
assert.deepEqual(flattenOnce([]), []);
const manyTinyLists = [];
for (let number = 0; number < 2000; number += 1) {
  manyTinyLists.push([number]);
}
assert.equal(flattenOnce(manyTinyLists).length, 2000);
assert.deepEqual(manyTinyLists[0], [0]); // the inner arrays were only read
console.log('Solution 36 (improved): all tests passed');
```

**Trade-offs:** The `[]` start value was created by this `reduce` call, so pushing onto it changes nobody else's data. Every item is now pushed exactly once, so the time is O(n + m) instead of O(n × m), and no intermediate arrays are created. The price is a callback with a side effect (it changes its accumulator), which is easy to get wrong if the accumulator belongs to someone else.

### Solution 37: Sort by a Key Function

```js
const assert = require('node:assert/strict');

function sortedByKey(items, getKey) {
  const copy = [...items]; // sort changes its array, so sort a copy
  copy.sort((a, b) => {
    const keyA = getKey(a);
    const keyB = getKey(b);
    if (keyA < keyB) {
      return -1;
    }
    if (keyA > keyB) {
      return 1;
    }
    return 0;
  });
  return copy;
}

assert.deepEqual(sortedByKey(['pear', 'fig', 'apple'], (word) => word.length), ['fig', 'pear', 'apple']);
assert.deepEqual(sortedByKey(['bb', 'aa', 'c'], (word) => word.length), ['c', 'bb', 'aa']);
const people = [{ name: 'Bo', age: 30 }, { name: 'Al', age: 25 }];
assert.deepEqual(sortedByKey(people, (person) => person.age), [{ name: 'Al', age: 25 }, { name: 'Bo', age: 30 }]);
assert.equal(people[0].name, 'Bo'); // edge case: the input order is unchanged
assert.deepEqual(sortedByKey(['b', 'c', 'a'], (letter) => letter), ['a', 'b', 'c']); // additional test: string keys
console.log('Solution 37: all tests passed');
```

**Approach:** `sort` needs a comparator, and a comparator is just "turn both items into keys, then compare the keys". Writing that once, around a `getKey` callback, gives a reusable sorter: the caller chooses the key (length, age, first letter) and the helper never changes. The copy `[...items]` protects the caller's array, and `sort` has been stable since 2019, so equal keys keep their original order.

**Dry run:** the call `sortedByKey(['bb', 'aa', 'c'], (word) => word.length)`.

| Step | What happens | Result |
|---|---|---|
| 1 | `copy` is a new array with the same three items. | `['bb', 'aa', 'c']` |
| 2 | The keys are `getKey('bb')` = 2, `getKey('aa')` = 2, `getKey('c')` = 1. | |
| 3 | `sort` compares keys: 1 is below 2, so `'c'` goes first; the two keys that tie (2 and 2) return 0 and keep their order. | `['c', 'bb', 'aa']` |

**Time complexity:** O(n log n) comparisons, where n is `items.length`, and each comparison calls `getKey` twice.

**Space complexity:** O(n) for the copy.

**Edge cases:** Ties keep the original order. An empty array gives a new empty array. Keys of mixed kinds (numbers with strings) would compare unpredictably, so the problem rules them out.

**Additional test:** `sortedByKey(['b', 'c', 'a'], (letter) => letter)` returns `['a', 'b', 'c']` (also asserted in the code above).

### Solution 38: Compose Right to Left

```js
const assert = require('node:assert/strict');

function composeAll(...steps) {
  return (value) => {
    let current = value;
    for (let index = steps.length - 1; index >= 0; index -= 1) {
      current = steps[index](current);
    }
    return current;
  };
}

const addOne = (n) => n + 1;
const double = (n) => n * 2;
assert.equal(composeAll(addOne, double)(5), 11);
assert.equal(composeAll(double, addOne)(5), 12);
assert.equal(composeAll()(7), 7); // edge case: no steps, the value passes through
const addLetter = (letter) => (text) => text + letter;
assert.equal(composeAll(addLetter('1'), addLetter('2'), addLetter('3'))('x'), 'x321'); // additional test: three steps
console.log('Solution 38: all tests passed');
```

**Approach:** The rest parameter gathers the steps into an array, in the order they were written. Maths-style composition runs the **last** one first, so the loop counts down from the last index to 0, each time replacing `current` with the step applied to it. `composeAll` itself calls nothing: all the work happens inside the returned function, so building the chain is cheap and the chain can be reused.

**Dry run:** the call `composeAll(addOne, double)(5)`; `steps` is `[addOne, double]`.

| Step | `index` | `steps[index]` | `current` before | `current` after |
|---|---|---|---|---|
| start | | | | 5 |
| 1 | 1 | `double` | 5 | 10 |
| 2 | 0 | `addOne` | 10 | 11 |
| end | -1 | the loop stops | | 11 returned |

**Time complexity:** O(s) calls per use of the returned function, where s is the number of steps.

**Space complexity:** O(s) for the rest array held by the closure; O(1) auxiliary per call.

**Edge cases:** With no steps, the loop never runs and the input is returned. The caller's own arrays are never involved, because the rest array is new.

**Additional test:** `composeAll(addLetter('1'), addLetter('2'), addLetter('3'))('x')` returns `'x321'` (also asserted in the code above).

### Solution 39: Limit the Calls

```js
const assert = require('node:assert/strict');

function limitCalls(action, maxCalls) {
  let used = 0; // how many times the action has run
  let lastAnswer; // the answer of the last allowed call
  return (...args) => {
    if (used < maxCalls) {
      used += 1;
      lastAnswer = action(...args);
    }
    return lastAnswer;
  };
}

let runs = 0;
const limited = limitCalls((n) => {
  runs += 1;
  return n * 2;
}, 2);
assert.deepEqual([limited(1), limited(2), limited(3)], [2, 4, 4]);
assert.equal(runs, 2);
assert.equal(limitCalls(() => 'x', 0)(), undefined); // edge case: a limit of zero
let sum = 0;
const adder = limitCalls((a, b) => {
  sum += a + b;
  return sum;
}, 1);
adder(2, 3);
adder(10, 10);
assert.equal(sum, 5); // additional test: arguments are forwarded, and the second call was blocked
console.log('Solution 39: all tests passed');
```

**Approach:** The two remembered boxes live in `limitCalls`, outside the returned function, so each limited function counts for itself. While `used` is below the limit, the call is forwarded with `action(...args)` (rest gathers, spread scatters) and its answer is remembered. Once the limit is reached the `if` is skipped, and the function just returns the remembered answer.

**Dry run:** `limitCalls(double, 2)` where `double` is `(n) => n * 2`, then three calls.

| Call | `used` before | `used < 2`? | Action runs? | `lastAnswer` after | Returned |
|---|---|---|---|---|---|
| `limited(1)` | 0 | yes | yes | 2 | 2 |
| `limited(2)` | 1 | yes | yes | 4 | 4 |
| `limited(3)` | 2 | no | no | 4 | 4 |

**Time complexity:** O(1) per call, plus the cost of the action for the allowed calls.

**Space complexity:** O(1) auxiliary per limited function.

**Edge cases:** `maxCalls` of 0 never runs the action, so the answer stays `undefined`. Each limited function has its own counter.

**Additional test:** After `adder(2, 3)` and a blocked `adder(10, 10)`, `sum` is `5` (also asserted in the code above).

### Solution 40: All Rules Must Pass

```js
const assert = require('node:assert/strict');

function combinePredicates(...predicates) {
  return (value) => {
    for (const rule of predicates) {
      if (!rule(value)) {
        return false; // one failure settles it, so later rules are never asked
      }
    }
    return true;
  };
}

const isGoodPassword = combinePredicates((text) => text.length >= 8, (text) => text !== 'password');
assert.equal(isGoodPassword('longenough'), true);
assert.equal(isGoodPassword('short'), false);
assert.equal(isGoodPassword('password'), false);
assert.equal(combinePredicates()(5), true); // edge case: no rules
let asked = 0;
const strict = combinePredicates(() => false, () => {
  asked += 1;
  return true;
});
strict(1);
assert.equal(asked, 0); // additional test: the second rule is skipped after the first fails
console.log('Solution 40: all tests passed');
```

**Approach:** The rest parameter collects the rules into an array, and the returned predicate walks through it. A `return false` inside the loop ends the whole predicate at the first failing rule, which gives early exit for free. Only when the loop finishes without a failure is `true` returned, and with an empty rules array that happens immediately, which is the sensible answer for "all of nothing".

**Dry run:** `isGoodPassword('short')`, with the two rules from above.

| Step | `rule` | `rule('short')` | What happens |
|---|---|---|---|
| 1 | length at least 8 | false (length is 5) | `return false` ends the predicate |
| 2 | not equal to `'password'` | (never asked) | |

**Time complexity:** O(r) rule calls in the worst case, where r is the number of rules; often fewer because of early exit.

**Space complexity:** O(r) for the rest array held by the closure; O(1) auxiliary per call.

**Edge cases:** With no rules the answer is `true`. Rules run in the order they were given, and each at most once per value.

**Additional test:** The second rule of `strict` is never asked once the first fails, so `asked` stays `0` (also asserted in the code above).

### Solution 41: Average of the Passing Scores

```js
const assert = require('node:assert/strict');

function clampScore(score) {
  if (score < 0) {
    return 0;
  }
  if (score > 100) {
    return 100;
  }
  return score;
}

function isPassing(score) {
  return score >= 50;
}

function averagePassingScore(rawScores) {
  const passing = rawScores.map(clampScore).filter(isPassing);
  if (passing.length === 0) {
    return 0; // nobody passed: avoid dividing by zero
  }
  const total = passing.reduce((sum, score) => sum + score, 0);
  return total / passing.length;
}

assert.equal(averagePassingScore([120, 40, 80, -5, 60]), 80);
assert.equal(averagePassingScore([10, 20]), 0);
assert.equal(averagePassingScore([49, 50]), 50);
assert.equal(averagePassingScore([]), 0); // edge case: no scores
assert.equal(clampScore(-5), 0);
assert.equal(clampScore(120), 100);
assert.equal(isPassing(50), true); // additional test: 50 itself passes
console.log('Solution 41: all tests passed');
```

**Approach:** Each stage is a small function with one job, and the pipeline reads in the order things happen: `map(clampScore)` repairs the values, `filter(isPassing)` drops failures, and a `reduce` adds up what remains. Because the helpers are separate, each can be tested alone (the last three assertions). The empty case is handled before the division. Both `map` and `filter` build new arrays, so `rawScores` is never touched.

**Dry run:** the call `averagePassingScore([120, 40, 80, -5, 60])`.

| Step | Stage | Values |
|---|---|---|
| 1 | `map(clampScore)` | 120 becomes 100, 40 stays, 80 stays, -5 becomes 0, 60 stays: `[100, 40, 80, 0, 60]` |
| 2 | `filter(isPassing)` | keeps 100, 80, 60: `[100, 80, 60]` |
| 3 | `reduce` to the total | 0 + 100 + 80 + 60 = 240 |
| 4 | divide by the length | 240 / 3 = 80 |

**Time complexity:** O(n), where n is `rawScores.length`: three passes, each linear.

**Space complexity:** O(n) auxiliary for the two intermediate arrays.

**Edge cases:** An empty list or a list where nobody passes returns 0. A clamped value is compared, so -5 becomes 0 and fails, and 120 becomes 100 and passes.

**Additional test:** `isPassing(50)` is `true` and `averagePassingScore([49, 50])` is `50` (also asserted in the code above).

### Solution 42: Remember Answers

```js
const assert = require('node:assert/strict');

function cacheResults(fn) {
  const cache = new Map(); // one private cache per cached function
  return (argument) => {
    if (!cache.has(argument)) {
      cache.set(argument, fn(argument));
    }
    return cache.get(argument);
  };
}

let calls = 0;
const slowSquare = (n) => {
  calls += 1;
  return n * n;
};
const fastSquare = cacheResults(slowSquare);
assert.deepEqual([fastSquare(4), fastSquare(4), fastSquare(5)], [16, 16, 25]);
assert.equal(calls, 2); // three questions, two real calls

let silentCalls = 0;
const silent = cacheResults(() => {
  silentCalls += 1;
  return undefined;
});
silent('x');
silent('x');
assert.equal(silentCalls, 1); // edge case: an undefined answer is remembered too

const other = cacheResults(slowSquare);
other(4);
assert.equal(calls, 3); // additional test: a second cache starts empty
console.log('Solution 42: all tests passed');
```

**Approach:** The `Map` lives in `cacheResults`, outside the returned function, so it survives between calls and belongs to this one cached function. On each call the function asks `cache.has(argument)`. If the answer is missing it calls `fn` once and stores the result. `has` is used instead of testing the stored value because a legitimate answer might itself be `undefined` or `0`.

**Dry run:** `fastSquare(4)`, `fastSquare(4)`, `fastSquare(5)`.

| Call | `cache.has(argument)` | `fn` called? | Cache afterwards | Returned |
|---|---|---|---|---|
| `fastSquare(4)` | false | yes (`calls` becomes 1) | `{4 → 16}` | 16 |
| `fastSquare(4)` | true | no | `{4 → 16}` | 16 |
| `fastSquare(5)` | false | yes (`calls` becomes 2) | `{4 → 16, 5 → 25}` | 25 |

**Time complexity:** O(1) per call for the cache lookup (average), plus one call of `fn` per new argument.

**Space complexity:** O(d) for the cache, where d is the number of different arguments seen.

**Edge cases:** `Map` compares keys by value for numbers and strings, so `4` and `'4'` are different keys. Caching only makes sense when `fn` always gives the same answer for the same argument. Each `cacheResults` call creates its own cache.

**Additional test:** A second cache over the same function starts empty, so its first `4` calls `slowSquare` again (also asserted in the code above).

### Solution 43: Fuse Two Passes Into One

```js
const assert = require('node:assert/strict');

function evensSquaredOnePass(numbers) {
  return numbers.reduce((squares, number) => {
    if (number % 2 === 0) {
      squares.push(number * number);
    }
    return squares; // the callback must return the accumulator on every pass
  }, []);
}

assert.deepEqual(evensSquaredOnePass([1, 2, 3, 4, 5, 6]), [4, 16, 36]);
assert.deepEqual(evensSquaredOnePass([1, 3]), []);
assert.deepEqual(evensSquaredOnePass([]), []); // edge case: empty input
assert.deepEqual(evensSquaredOnePass([-2, 0]), [4, 0]); // additional test: negative and zero are even

// Counting callback calls for the same six numbers.
const six = [1, 2, 3, 4, 5, 6];
let chainCalls = 0;
six
  .filter((n) => {
    chainCalls += 1;
    return n % 2 === 0;
  })
  .map((n) => {
    chainCalls += 1;
    return n * n;
  });
let fusedCalls = 0;
six.reduce((squares, n) => {
  fusedCalls += 1;
  if (n % 2 === 0) {
    squares.push(n * n);
  }
  return squares;
}, []);
assert.equal(chainCalls, 9); // 6 filter calls + 3 map calls
assert.equal(fusedCalls, 6); // one call per number
console.log('Solution 43: all tests passed');
```

**Approach:** The accumulator is the result list. For every number the callback decides whether to add its square and then returns the accumulator. Filtering and transforming happen in the same visit, so there is no temporary array of the even numbers and no second walk. The `[]` start value is created by this `reduce` call, so pushing onto it is safe. The counting at the end confirms the saving: 9 callback calls for the chain against 6 for the fused version.

**Dry run:** the call `evensSquaredOnePass([1, 2, 3, 4, 5, 6])`.

| Step | `number` | Even? | `squares` after |
|---|---|---|---|
| start | | | `[]` |
| 1 | 1 | no | `[]` |
| 2 | 2 | yes | `[4]` |
| 3 | 3 | no | `[4]` |
| 4 | 4 | yes | `[4, 16]` |
| 5 | 5 | no | `[4, 16]` |
| 6 | 6 | yes | `[4, 16, 36]` |

**Time complexity:** O(n), where n is `numbers.length`. The chain version is also O(n); the saving is a smaller constant factor (n calls instead of n + k, where k is the number of evens).

**Space complexity:** O(k) for the result. The chain version also needs O(k) for the temporary filtered array.

**Edge cases:** `-2 % 2` is `-0`, which equals 0, so negative even numbers count as even. Zero is even, and its square is 0. An input with no even numbers returns `[]`.

**Additional test:** `evensSquaredOnePass([-2, 0])` returns `[4, 0]` (also asserted in the code above).

### Solution 44: Combine Two Lists

```js
const assert = require('node:assert/strict');

function zipWith(first, second, combine) {
  const count = Math.min(first.length, second.length);
  const results = [];
  for (let index = 0; index < count; index += 1) {
    results.push(combine(first[index], second[index]));
  }
  return results;
}

assert.deepEqual(zipWith([1, 2, 3], [10, 20, 30], (a, b) => a + b), [11, 22, 33]);
assert.deepEqual(zipWith(['a', 'b'], [1, 2, 3], (letter, number) => letter + number), ['a1', 'b2']);
assert.deepEqual(zipWith([], [1], (a, b) => a + b), []); // edge case: one list is empty
assert.deepEqual(zipWith([2, 3], [4, 5], (price, quantity) => price * quantity), [8, 15]); // additional test: prices times quantities
console.log('Solution 44: all tests passed');
```

**Approach:** An index can only be used if **both** arrays have an item there, so the number of pairs is the smaller of the two lengths. The loop visits each index below that count and lets the callback decide how to merge the two items. Extra items in the longer array have no partner and are ignored.

**Dry run:** the call `zipWith(['a', 'b'], [1, 2, 3], (letter, number) => letter + number)`.

| Step | `count` | `index` | `first[index]` | `second[index]` | `results` afterwards |
|---|---|---|---|---|---|
| start | 2 (the smaller length) | | | | `[]` |
| 1 | 2 | 0 | `'a'` | 1 | `['a1']` |
| 2 | 2 | 1 | `'b'` | 2 | `['a1', 'b2']` |
| end | 2 | 2 | (the loop stops: 2 is not below 2) | | returned |

**Time complexity:** O(m) calls of `combine`, where m is the length of the shorter array.

**Space complexity:** O(m) for the result.

**Edge cases:** If either array is empty the count is 0 and the result is `[]`. Arrays of equal length use every item.

**Additional test:** `zipWith([2, 3], [4, 5], (price, quantity) => price * quantity)` returns `[8, 15]` (also asserted in the code above).

### Solution 45: Undo History

```js
const assert = require('node:assert/strict');

function makeHistory(initial) {
  let present = initial; // the current value
  const past = []; // earlier values: a stack, last in first out
  return {
    current() {
      return present;
    },
    set(value) {
      past.push(present);
      present = value;
    },
    undo() {
      if (past.length > 0) {
        present = past.pop();
      }
      return present;
    },
  };
}

const history = makeHistory('a');
history.set('b');
history.set('c');
assert.equal(history.current(), 'c');
assert.equal(history.undo(), 'b');
assert.equal(history.undo(), 'a');
assert.equal(history.undo(), 'a'); // edge case: nothing left to undo
assert.equal(makeHistory('x').undo(), 'x'); // additional test: undo on a fresh history
const second = makeHistory('p');
second.set('q');
assert.equal(history.current(), 'a'); // two histories keep separate stacks
assert.equal(second.undo(), 'p');
console.log('Solution 45: all tests passed');
```

**Approach:** Two boxes live in the factory: `present` and the array `past`, used as a stack. `set` pushes the value it is about to replace, then stores the new one. `undo` pops the most recent value back into `present`, but only when the stack is not empty, so popping an empty stack never happens. All three methods share the same two boxes, and no outside code can read `past`, which keeps the history safe from accidental changes.

**Dry run:** `makeHistory('a')`, then `set('b')`, `set('c')`, `undo()`, `undo()`, `undo()`.

| Call | `past` afterwards | `present` afterwards | Returned |
|---|---|---|---|
| `makeHistory('a')` | `[]` | `'a'` | the object |
| `set('b')` | `['a']` | `'b'` | |
| `set('c')` | `['a', 'b']` | `'c'` | |
| `undo()` | `['a']` | `'b'` | `'b'` |
| `undo()` | `[]` | `'a'` | `'a'` |
| `undo()` | `[]` (empty, nothing popped) | `'a'` | `'a'` |

**Time complexity:** O(1) per call: `push` and `pop` work at the end of the array.

**Space complexity:** O(h) for the stack, where h is the number of `set` calls not yet undone.

**Edge cases:** Undoing with an empty stack returns the current value unchanged. Each history has its own `past`, so two histories never interfere.

**Additional test:** `makeHistory('x').undo()` returns `'x'` (also asserted in the code above).

### Solution 46: Notify the Listeners

```js
const assert = require('node:assert/strict');

function makeNotifier() {
  let entries = []; // private; each subscription is its own small object
  return {
    subscribe(listener) {
      const entry = { listener };
      entries.push(entry);
      return () => {
        entries = entries.filter((candidate) => candidate !== entry);
      };
    },
    notify(value) {
      const snapshot = [...entries]; // a copy, so changes made by listeners cannot disturb this round
      for (const entry of snapshot) {
        entry.listener(value);
      }
      return snapshot.length;
    },
  };
}

const notifier = makeNotifier();
const heard = [];
const stopA = notifier.subscribe((v) => heard.push('A' + v));
notifier.subscribe((v) => heard.push('B' + v));
assert.equal(notifier.notify(1), 2);
assert.deepEqual(heard, ['A1', 'B1']);
stopA();
stopA(); // calling it twice is harmless
assert.equal(notifier.notify(2), 1);
assert.deepEqual(heard, ['A1', 'B1', 'B2']);
assert.equal(makeNotifier().notify(0), 0); // edge case: nobody is listening

let hits = 0;
const echo = () => {
  hits += 1;
};
const doubled = makeNotifier();
doubled.subscribe(echo);
doubled.subscribe(echo);
assert.equal(doubled.notify('x'), 2); // additional test: the same function twice counts twice
assert.equal(hits, 2);
console.log('Solution 46: all tests passed');
```

**Approach:** The factory keeps a private array `entries`. Wrapping each listener in its own object `{ listener }` lets `===` tell two subscriptions of the same function apart. `subscribe` returns an arrow function that remembers `entry` (a closure) and rebuilds `entries` without it. `notify` loops over a copy of the list, so a listener that subscribes or unsubscribes while being notified cannot skip or repeat anyone in the current round.

**Dry run:** the calls in the first assertions.

| Step | Call | `entries` afterwards | `heard` afterwards | Returned |
|---|---|---|---|---|
| 1 | `subscribe(A)` | `[entryA]` | `[]` | an unsubscribe function `stopA` |
| 2 | `subscribe(B)` | `[entryA, entryB]` | `[]` | an unsubscribe function |
| 3 | `notify(1)` | `[entryA, entryB]` | `['A1', 'B1']` | 2 |
| 4 | `stopA()` | `[entryB]` | `['A1', 'B1']` | |
| 5 | `notify(2)` | `[entryB]` | `['A1', 'B1', 'B2']` | 1 |

**Time complexity:** `subscribe` is O(1), `notify` is O(L) calls where L is the number of listeners, and unsubscribing is O(L) because it rebuilds the list.

**Space complexity:** O(L) for the stored entries (and O(L) for the temporary copy during `notify`).

**Edge cases:** No listeners gives `notify` a result of 0. Unsubscribing twice does nothing the second time. The same function subscribed twice is called twice.

**Additional test:** `doubled.notify('x')` returns `2` and runs the function twice (also asserted in the code above).

### Solution 47: Reduce From the Right

```js
const assert = require('node:assert/strict');

function reduceRightByHand(items, combine, startValue) {
  let accumulator = startValue;
  for (let index = items.length - 1; index >= 0; index -= 1) {
    accumulator = combine(accumulator, items[index]);
  }
  return accumulator;
}

assert.equal(reduceRightByHand(['a', 'b', 'c'], (text, letter) => text + letter, ''), 'cba');
assert.deepEqual(reduceRightByHand([1, 2, 3], (list, n) => [...list, n], []), [3, 2, 1]);
assert.equal(reduceRightByHand([], (total, n) => total + n, 7), 7); // edge case: the start value is the answer
assert.equal(reduceRightByHand([1, 2, 3], (total, n) => total + n, 0), 6); // additional test: a sum does not care about order
const original = ['x', 'y'];
reduceRightByHand(original, (text, letter) => text + letter, '');
assert.deepEqual(original, ['x', 'y']); // the input is untouched, and no reverse() was needed
console.log('Solution 47: all tests passed');
```

**Approach:** It is `reduceByHand` with the loop turned around: `index` starts at the last position and counts down to 0, so the last item is combined first. Because the array is only read by index, nothing is reversed or copied. For a sum the direction makes no difference, but for text or lists, where the order of combining shows in the answer, it does.

**Dry run:** the call `reduceRightByHand(['a', 'b', 'c'], (text, letter) => text + letter, '')`.

| Step | `index` | `items[index]` | `accumulator` before | `accumulator` after |
|---|---|---|---|---|
| start | | | | `''` |
| 1 | 2 | `'c'` | `''` | `'c'` |
| 2 | 1 | `'b'` | `'c'` | `'cb'` |
| 3 | 0 | `'a'` | `'cb'` | `'cba'` |
| end | -1 | (the loop stops) | | `'cba'` returned |

**Time complexity:** O(n) calls of `combine`, where n is `items.length` (more if `combine` itself copies, as the list example does).

**Space complexity:** O(1) auxiliary for the loop; the accumulator's own size depends on `combine`.

**Edge cases:** An empty array returns `startValue`. Combining from the right gives a different answer than from the left whenever order shows in the result.

**Additional test:** The sum `reduceRightByHand([1, 2, 3], ..., 0)` is `6`, the same as from the left (also asserted in the code above).

### Solution 48: Slug From a Title

```js
const assert = require('node:assert/strict');

// Feeds a value through the steps in the order they are listed.
function pipe(...steps) {
  return (value) => {
    let current = value;
    for (const step of steps) {
      current = step(current);
    }
    return current;
  };
}

const toLowerText = (text) => text.toLowerCase();
const isKept = (character) => {
  return character === ' ' || (character >= '0' && character <= '9') || (character >= 'a' && character <= 'z');
};
const keepLettersDigitsSpaces = (text) => text.split('').filter(isKept).join('');
const splitWords = (text) => text.split(' ').filter((word) => word !== '');
const joinWithDashes = (words) => words.join('-');

const slugPipeline = pipe(toLowerText, keepLettersDigitsSpaces, splitWords, joinWithDashes);

function slugifyTitle(title) {
  return slugPipeline(title);
}

assert.equal(slugifyTitle('  Hello,   Big World! '), 'hello-big-world');
assert.equal(slugifyTitle('JavaScript 101'), 'javascript-101');
assert.equal(slugifyTitle('!!!'), ''); // edge case: nothing is left
assert.equal(slugifyTitle(''), '');
assert.equal(keepLettersDigitsSpaces('a-b, c!'), 'ab c'); // additional test: each step works alone
assert.deepEqual(splitWords('  a   b '), ['a', 'b']);
console.log('Solution 48: all tests passed');
```

**Approach:** Four tiny functions each do one job, and `pipe` connects them so that the output of one is the input of the next. Two steps change the type: `splitWords` turns a string into an array, and `joinWithDashes` turns it back into a string. Splitting on single spaces and dropping the empty words handles leading, trailing and repeated spaces in one move. Because every step is a function value, each can be tested on its own, as the last two assertions do.

**Dry run:** the call `slugifyTitle('  Hello,   Big World! ')`.

| Step | Function | Value after the step |
|---|---|---|
| start | | `'  Hello,   Big World! '` |
| 1 | `toLowerText` | `'  hello,   big world! '` |
| 2 | `keepLettersDigitsSpaces` | `'  hello   big world '` |
| 3 | `splitWords` | `['hello', 'big', 'world']` (the split gives empty words as well, and they are filtered out) |
| 4 | `joinWithDashes` | `'hello-big-world'` |

**Time complexity:** O(L), where L is `title.length`: each step walks the text or the words once.

**Space complexity:** O(L) for the intermediate strings and arrays.

**Edge cases:** A title made only of punctuation or spaces gives `''`. The order of the steps matters: removing punctuation before splitting is what keeps `'big!'` from becoming a word with a stray mark.

**Additional test:** `keepLettersDigitsSpaces('a-b, c!')` returns `'ab c'` and `splitWords('  a   b ')` returns `['a', 'b']` (also asserted in the code above).

### Solution 49: Apply Until Done

```js
const assert = require('node:assert/strict');

function applyUntil(step, isDone, start, maxSteps) {
  let value = start;
  let steps = 0;
  while (!isDone(value) && steps < maxSteps) {
    value = step(value);
    steps += 1;
  }
  return { value, steps };
}

assert.deepEqual(applyUntil((n) => n * 2, (n) => n >= 100, 1, 50), { value: 128, steps: 7 });
assert.deepEqual(applyUntil((n) => n + 1, (n) => n >= 5, 9, 10), { value: 9, steps: 0 });
assert.deepEqual(applyUntil((n) => n + 1, () => false, 0, 3), { value: 3, steps: 3 });
const halveOrTriple = (n) => (n % 2 === 0 ? n / 2 : 3 * n + 1);
assert.deepEqual(applyUntil(halveOrTriple, (n) => n === 1, 6, 100), { value: 1, steps: 8 }); // additional test: 6, 3, 10, 5, 16, 8, 4, 2, 1
assert.deepEqual(applyUntil((n) => n + 1, () => false, 0, 0), { value: 0, steps: 0 }); // edge case: no steps allowed
console.log('Solution 49: all tests passed');
```

**Approach:** The `while` condition has two parts joined by `&&`, one for each reason to stop: the rule is satisfied (`isDone`) or the safety limit is reached (`steps < maxSteps`). Inside, the value is replaced by `step(value)` and the counter rises. Checking `isDone` first means a start value that already satisfies the rule takes zero steps. Returning an object lets the function report both the result and how long it took.

**Dry run:** the call `applyUntil((n) => n * 2, (n) => n >= 10, 1, 50)`.

| Step | `value` | `isDone(value)` | `steps < maxSteps` | Action | `steps` after |
|---|---|---|---|---|---|
| 1 | 1 | false | yes | `value = 2` | 1 |
| 2 | 2 | false | yes | `value = 4` | 2 |
| 3 | 4 | false | yes | `value = 8` | 3 |
| 4 | 8 | false | yes | `value = 16` | 4 |
| 5 | 16 | true | | the loop stops | 4 |

The result is `{ value: 16, steps: 4 }`.

**Time complexity:** O(s) calls of `step` and `isDone`, where s is the number of steps taken (at most `maxSteps`).

**Space complexity:** O(1) auxiliary. Two boxes and the returned object.

**Edge cases:** A start that already satisfies the rule gives `steps` 0. A `maxSteps` of 0 stops at once. A rule that is never satisfied ends at the limit.

**Additional test:** The "halve if even, otherwise triple and add one" rule takes 8 steps from 6 to reach 1 (also asserted in the code above).

### Solution 50: Rank the Passing Students

```js
const assert = require('node:assert/strict');

function rankPassingStudents(students, passMark) {
  const rows = students.map((student) => {
    const total = student.scores.reduce((sum, score) => sum + score, 0);
    const average = student.scores.length === 0 ? 0 : total / student.scores.length;
    return { name: student.name, average };
  });
  const passing = rows.filter((row) => row.average >= passMark);
  passing.sort((a, b) => {
    if (a.average !== b.average) {
      return b.average - a.average; // higher average first
    }
    if (a.name < b.name) {
      return -1; // ties: alphabetical order
    }
    if (a.name > b.name) {
      return 1;
    }
    return 0;
  });
  return passing.map((row) => row.name);
}

const students = [
  { name: 'Zed', scores: [90, 70] },
  { name: 'Amy', scores: [80, 80] },
  { name: 'Bo', scores: [40, 50] },
  { name: 'Cy', scores: [100] },
];
assert.deepEqual(rankPassingStudents(students, 50), ['Cy', 'Amy', 'Zed']);
assert.deepEqual(rankPassingStudents(students, 90), ['Cy']);
assert.deepEqual(rankPassingStudents([], 50), []); // edge case: no students
assert.deepEqual(rankPassingStudents([{ name: 'Di', scores: [] }], 0), ['Di']); // additional test: no scores means average 0
assert.deepEqual(students.map((student) => student.name), ['Zed', 'Amy', 'Bo', 'Cy']); // the input order is untouched
console.log('Solution 50: all tests passed');
```

**Approach:** Four stages, each a callback-driven helper. `map` turns every student into a small row holding the name and the average (computed once with `reduce`, with a guard for no scores). `filter` keeps the rows at or above the pass mark. `sort` orders them with a comparator that checks the average first and the name second. A final `map` extracts the names. `map` and `filter` produce new arrays, so `sort` changes only the `passing` array and never the caller's data.

**Dry run:** the call `rankPassingStudents(students, 50)`.

| Step | Stage | Result |
|---|---|---|
| 1 | `map` to rows | Zed 80, Amy 80, Bo 45, Cy 100 |
| 2 | `filter` average >= 50 | Zed 80, Amy 80, Cy 100 (Bo is dropped) |
| 3 | `sort`: higher average first | Cy 100, then the 80s |
| 4 | tie on 80: names compared, `'Amy' < 'Zed'` | Cy, Amy, Zed |
| 5 | `map` to names | `['Cy', 'Amy', 'Zed']` |

**Time complexity:** O(S + T + p log p), where S is the number of students, T the total number of scores and p the number of passing students.

**Space complexity:** O(S) for the rows and the filtered list.

**Edge cases:** A student with no scores has an average of 0 (so they pass only a pass mark of 0 or below). An empty class gives `[]`. Equal averages are ordered by name.

**Additional test:** A student with no scores and a pass mark of 0 is included, and the input order is unchanged (both asserted in the code above).
