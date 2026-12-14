# Counting Sort and Other Non-Comparison Sorts: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Quicksort and Partitioning](../06-quicksort/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Tally whole-number keys in a counter array and rebuild a sorted array from it, ascending and descending.
- Use an offset (`value - low`) for negatives and for ranges that do not start at zero, and check the range size first.
- Write the stable version with prefix sums and a right-to-left walk, and use it to sort records, indexes and text by a small key.
- Write LSD radix sort for numbers, equal-length words, multi-part keys and other bases, and explain why passes start at the least significant digit.
- Write bucket sort for decimals and orders by frequency with buckets indexed by count.
- Estimate costs in `n` and `k`, and decide when counting, radix, bucket or a comparison sort fits.

## The concept in brief

Comparison sorts need about `n log n` comparisons, but **counting sort** sorts whole-number keys without comparing: it tallies every key in a counter array (slot `value - low`) and rebuilds the output in **O(n + k)** time, where `n` is the number of items and `k = high - low + 1` is the range size. Prefix sums of the counters give the end of each key's block, and a right-to-left walk then places records **stably**. **Radix sort** repeats that stable pass for one digit (or letter) at a time, least significant first. **Bucket sort** scatters decimals into range slices and finishes each small bucket by hand. A tally plus buckets indexed by count orders items by frequency. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
counters:    const counts = new Array(rangeSize).fill(0);   rangeSize = high - low + 1
tally:       counts[value - low] += 1
rebuild:     for slot in 0..rangeSize-1: write (slot + low) counts[slot] times
prefix sums: counts[key] += counts[key - 1]         (slot just after key's block)
stable:      for index = last down to 0: counts[key] -= 1; output[counts[key]] = item
digit:       Math.floor(number / place) % 10          (place = 1, 10, 100, ...)
```

- **Build every sort by hand.** Never call the built-in sorting method (`sort` or `toSorted`), not even to check an answer: write the expected array as a literal.
- **Keys are whole numbers** inside the range you allocated. A key outside the range does not crash; it silently disappears.
- **Return a new array** unless a problem says "in place". Counting sort builds its output separately, so the input stays unchanged.
- **Say what `n` and `k` are** in every cost, and say whether space is auxiliary or total.
- Tests: `assert.deepEqual` for arrays and objects, `assert.equal` for numbers, strings and booleans.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: Sort Dice Rolls

**Restate the task.** Write `sortDiceRolls(rolls)`, which returns a new array with the rolls of a six-sided die in ascending order, without comparing any two rolls. The input must not change.

**Inputs and output.** `rolls`: an array of whole numbers from 1 to 6 (maybe empty). Result: a new sorted array.

**Solve it by hand first.** For `[4, 6, 1, 4, 2, 6, 6]` tally the faces: one 1, one 2, no 3, two 4s, no 5, three 6s. Read the tally from face 1 to face 6: `1, 2, 4, 4, 6, 6, 6`. There are six faces, so six counters. Face 1 must go to slot 0 (the array starts at 0), so the slot of a roll is `roll - 1`.

**Plan in pseudocode.**

```text
counts = six zeros
for each roll: counts[roll - 1] += 1
for slot = 0 to 5: write (slot + 1) as many times as counts[slot] says
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sortDiceRolls(rolls) {
  const counts = new Array(6).fill(0);
  for (const roll of rolls) {
    counts[roll - 1] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < 6; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot + 1);
    }
  }
  return sorted;
}

const original = [4, 6, 1, 4, 2, 6, 6];
assert.deepEqual(sortDiceRolls(original), [1, 2, 4, 4, 6, 6, 6]);
assert.deepEqual(original, [4, 6, 1, 4, 2, 6, 6]);
assert.deepEqual(sortDiceRolls([]), []);
assert.deepEqual(sortDiceRolls([3, 3]), [3, 3]);
console.log('sortDiceRolls works');
```

```output
sortDiceRolls works
```

**Trace of the first call.**

| Roll read | Slot | `counts` afterwards |
|---|---|---|
| 4 | 3 | 0 0 0 1 0 0 |
| 6 | 5 | 0 0 0 1 0 1 |
| 1 | 0 | 1 0 0 1 0 1 |
| 4 | 3 | 1 0 0 2 0 1 |
| 2 | 1 | 1 1 0 2 0 1 |
| 6, 6 | 5 | 1 1 0 2 0 3 |

The rebuild then writes face 1 once, face 2 once, face 4 twice and face 6 three times.

**Why this shape?** The cost is `n + k` with `k = 6`: the tally reads each roll once and the rebuild writes each roll once. A comparison sort would need about `n log2 n` comparisons, and the counters stay tiny however many rolls there are.

### Worked Example 2: Orders by Item Count, Ties in Arrival Order

**Restate the task.** Write `sortOrdersByItems(orders)`. Each order is `{ id, items }` with `items` from 1 to 4. Return a new array ordered by `items`, fewest first, where orders with the same item count stay in the order they arrived.

**Inputs and output.** `orders`: an array of `{ id, items }` (maybe empty). Result: a new array of the same order objects.

**Solve it by hand first.** `[A1 (3), B2 (1), C3 (3), D4 (2), E5 (1)]`: the 1-item orders are `B2, E5`, then the 2-item order `D4`, then the 3-item orders `A1, C3`. Answer: `B2, E5, D4, A1, C3`. The rebuild trick cannot work, because the counters would forget the ids, so we need prefix sums and a stable placement.

**Plan in pseudocode.**

```text
counts = five zeros (items 0..4, slot 0 unused so that items is the slot)
tally items; prefix sums
walk the orders from the last to the first: counts[items] -= 1; output[counts[items]] = order
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sortOrdersByItems(orders) {
  const counts = new Array(5).fill(0);
  for (const order of orders) {
    counts[order.items] += 1;
  }
  for (let items = 1; items <= 4; items++) {
    counts[items] += counts[items - 1];
  }
  const output = new Array(orders.length);
  for (let index = orders.length - 1; index >= 0; index--) {
    const items = orders[index].items;
    counts[items] -= 1;
    output[counts[items]] = orders[index];
  }
  return output;
}

const orders = [
  { id: 'A1', items: 3 }, { id: 'B2', items: 1 }, { id: 'C3', items: 3 },
  { id: 'D4', items: 2 }, { id: 'E5', items: 1 },
];
const ids = sortOrdersByItems(orders).map((order) => order.id);
assert.deepEqual(ids, ['B2', 'E5', 'D4', 'A1', 'C3']);
assert.deepEqual(sortOrdersByItems([]), []);
assert.equal(sortOrdersByItems(orders)[0], orders[1]);
console.log('sortOrdersByItems works');
```

```output
sortOrdersByItems works
```

**Trace of the first call.** The tally is `[0, 2, 1, 2, 0]` and the prefix sums are `[0, 2, 3, 5, 5]`.

| Order read (last to first) | `items` | `counts[items]` after `-= 1` | Written to |
|---|---|---|---|
| E5 | 1 | 1 | slot 1 |
| D4 | 2 | 2 | slot 2 |
| C3 | 3 | 4 | slot 4 |
| B2 | 1 | 0 | slot 0 |
| A1 | 3 | 3 | slot 3 |

**Why this shape?** Slot 0 is unused so that `items` is its own slot number, a small waste for much simpler code. Walking from the last order makes the last 3-item order (`C3`) take the last seat of its block, so `A1` stays ahead of `C3`. The cost is O(n + k) time with `k = 5`, and O(n + k) extra space for the output and the counters.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples, then **trace one example by hand**: write the counter array on paper and fill it in.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top and write one check per example, including an empty array.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table and its complexity lines.
4. **Tick the Practice status boxes** as you go.
5. Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Tally the Scores | Beginner | filling a counter array, slot = value |
| 2 | Rebuild From Counts | Beginner | expanding counters into a sorted array |
| 3 | Counting Sort for Small Numbers | Beginner | the full tally and rebuild |
| 4 | Highest Score First | Beginner | walking the counters downwards for descending order |
| 5 | Fix the Short Counts Array | Beginner | repairing a counter array that is one slot too short |
| 6 | Size of the Range | Beginner | computing low, high and the number of counters |
| 7 | Sort With Negatives | Beginner | the offset `value - low` |
| 8 | Alphabet by Counting | Beginner | 26 counters and character codes |
| 9 | Snapshots of the Tally | Beginner | recording the counters after every item |
| 10 | Running Totals of Counts | Beginner | prefix sums |
| 11 | Where Each Block Starts | Beginner | start slots from the counters |
| 12 | Fix the Missing Shift Back | Beginner | repairing a rebuild that forgets `+ low` |
| 13 | Letter Grades in Order | Beginner | mapping labels to slots with a lookup |
| 14 | Pad With Leading Zeros | Beginner | writing numbers at equal width, as radix sort reads them |
| 15 | Passes for the Biggest | Beginner | counting radix passes from the largest value |
| 16 | Is Counting Worth It | Beginner | comparing `n + k` with `n log2 n` |
| 17 | Each Value Once, in Order | Beginner | listing distinct values in order from the counters |
| 18 | Missing From the Range | Beginner | finding the counters that stayed zero |
| 19 | Biggest Number From Digits | Beginner | digit counters read from 9 down to 0 |
| 20 | Ages by Decade | Beginner | a slot that covers a whole range of values |
| 21 | Stable Grades Sort | Basic | prefix sums and a right-to-left walk on records |
| 22 | Fix the Stale Counters | Basic | creating fresh counters on every call |
| 23 | Fix the Backward Walk | Basic | repairing a left-to-right placement that reverses ties |
| 24 | Descending but Stable | Basic | reversing the key while keeping ties in order |
| 25 | Sort Records by a Small Key | Basic | one sort for any record, with a key function |
| 26 | Sort Text by Character Code | Basic | 128 counters for any ASCII text |
| 27 | Kth Smallest From Tallies | Basic | walking the counters instead of rebuilding |
| 28 | Many Rank Queries | Basic | one prefix-sum table for many questions |
| 29 | Refuse a Huge Range | Basic | checking the range before allocating |
| 30 | One Digit Pass | Basic | a single stable radix pass |
| 31 | LSD Radix Sort | Intermediate | one stable pass per digit, least significant first |
| 32 | Radix Sort on Equal-Length Words | Intermediate | letters as digits, last position first |
| 33 | Fix the Wrong Starting Digit | Intermediate | repairing passes that start at the top digit |
| 34 | Radix in Any Base | Intermediate | passes against counters per pass |
| 35 | Negatives Before Radix | Intermediate | shifting by the smallest value |
| 36 | Group Letters by How Often | Intermediate | buckets indexed by count |
| 37 | Frequency Then Value | Intermediate | two stable passes for a two-level order |
| 38 | Bucket Sort for Fractions | Intermediate | scatter into buckets, finish each by hand |
| 39 | Fullest Bucket | Intermediate | bucket index arithmetic on a range |
| 40 | Relative Order Sort | Intermediate | following a template order with counters |
| 41 | Radix Sort for Words of Any Length | Medium | a "nothing" digit for short words |
| 42 | Linear Sort up to n Squared | Medium | two passes in base `n` |
| 43 | Sort a Permutation in Place | Medium | using each value as its own slot |
| 44 | Maximum Gap by Buckets | Medium | the pigeonhole argument |
| 45 | H-Index by Counting | Medium | capping values so the table stays small |
| 46 | Live Score Board | Medium | a class built on a counter array |
| 47 | Sort IPv4 Addresses | Medium | four stable passes in base 256 |
| 48 | Radix Exchange Sort | Medium | partitioning by bits, in place |
| 49 | Which Strategy Is Cheaper | Medium | comparing three cost estimates |
| 50 | Adaptive Number Sorter | Medium | a class that picks counting or radix |

## Problems

### Problem 01: Tally the Scores

- **Difficulty:** Beginner
- **Concepts:** counter array, `fill(0)`, slot equals value
- **Problem description:** A teacher marks quizzes out of `maxScore`. Write `tallyScores(scores, maxScore)` that returns an array of `maxScore + 1` counters, where slot `i` holds how many scores are equal to `i`. This is the **tally**, the first step of counting sort: no score is compared with another, each one only adds 1 to its own counter.
- **Input:** `scores`, an array of whole numbers, each between `0` and `maxScore`; `maxScore`, a non-negative whole number.
- **Output:** An array of length `maxScore + 1`.
- **Constraints:** `0 <= scores.length <= 1000`, `0 <= maxScore <= 100`. Every score is valid.
- **Example:**

  ```text
  Input:  tallyScores([2, 0, 2, 5], 5)
  Output: [1, 0, 2, 0, 0, 1]
  Input:  tallyScores([], 3)
  Output: [0, 0, 0, 0]
  ```

- **Explanation:** The scores contain one 0, two 2s and one 5, so slots 0, 2 and 5 hold 1, 2 and 1. The empty list leaves all four counters (for 0, 1, 2 and 3) at zero.
- **Hints:**
  - **Hint 1:** How many different scores are possible? You need one counter for each, including both `0` and `maxScore`.
  - **Hint 2:** `new Array(size).fill(0)` makes an array of zeros. A score can be used directly as the slot number.
  - **Hint 3:** `counts = maxScore + 1 zeros`. For each score: `counts[score] += 1`. Return `counts`.
- **Starter code:**

  ```js
  function tallyScores(scores, maxScore) {
    // TODO: make maxScore + 1 counters and add 1 to the counter of every score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Rebuild From Counts

- **Difficulty:** Beginner
- **Concepts:** nested loops, expanding counters, ascending order for free
- **Problem description:** The second half of counting sort needs no comparisons either. Write `rebuildFromCounts(counts)` that receives counters (slot `i` says how many times the value `i` occurs) and returns the sorted array of values: the value `i` written `counts[i]` times, walking from slot 0 upwards.
- **Input:** `counts`, an array of non-negative whole numbers.
- **Output:** A new array of whole numbers in ascending order.
- **Constraints:** `0 <= counts.length <= 101` and every counter is at most `1000`.
- **Example:**

  ```text
  Input:  rebuildFromCounts([1, 0, 2, 0, 0, 1])
  Output: [0, 2, 2, 5]
  Input:  rebuildFromCounts([0, 0, 0])
  Output: []
  Input:  rebuildFromCounts([3])
  Output: [0, 0, 0]
  ```

- **Explanation:** Slot 0 says one 0, slot 2 says two 2s, slot 5 says one 5. Reading the slots in order gives the values in order. The second input has no values at all. The third has slot 0 only, three times.
- **Hints:**
  - **Hint 1:** The slot number is the value. How do you write a value several times?
  - **Hint 2:** Use an outer loop over the slots and an inner loop that repeats `counts[slot]` times, pushing the slot number.
  - **Hint 3:** `result = []`. For `slot` from 0 to `counts.length - 1`: repeat `counts[slot]` times: push `slot`. Return `result`.
- **Starter code:**

  ```js
  function rebuildFromCounts(counts) {
    // TODO: walk the slots in order and push each slot number counts[slot] times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Counting Sort for Small Numbers

- **Difficulty:** Beginner
- **Concepts:** tally, rebuild, new output array
- **Problem description:** Put the two halves together. Write `countingSortSmall(numbers, maxValue)` that returns a **new** array with the numbers in ascending order, using one counter per possible value and no comparisons between numbers. The original array must stay as it was.
- **Input:** `numbers`, an array of whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** A new sorted array of the same length.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  countingSortSmall([3, 1, 3, 0], 3)
  Output: [0, 1, 3, 3]
  Input:  countingSortSmall([], 4)
  Output: []
  Input:  countingSortSmall([2, 2, 2], 2)
  Output: [2, 2, 2]
  ```

- **Explanation:** The tally is `[1, 1, 0, 2]`: one 0, one 1, no 2, two 3s. Reading it from slot 0 gives `0, 1, 3, 3`. Equal numbers are written one after another.
- **Hints:**
  - **Hint 1:** Problems 01 and 02 are the two halves of this one.
  - **Hint 2:** Build the counters first, then walk them to fill a fresh array. Do not change `numbers`.
  - **Hint 3:** `counts = maxValue + 1 zeros`; for each number add 1 to its counter. Then for `value` from 0 to `maxValue`: push `value` `counts[value]` times into a new array and return it.
- **Starter code:**

  ```js
  function countingSortSmall(numbers, maxValue) {
    // TODO: tally every number, then rebuild a new sorted array from the counters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Highest Score First

- **Difficulty:** Beginner
- **Concepts:** descending order, walking the counters backwards
- **Problem description:** A scoreboard shows the best score first. Write `countingSortDescending(numbers, maxValue)` that returns a new array with the numbers from biggest to smallest. Change only the direction of the rebuild: the tally stays the same.
- **Input:** `numbers`, an array of whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** A new array in descending order.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  countingSortDescending([3, 1, 3, 0], 3)
  Output: [3, 3, 1, 0]
  Input:  countingSortDescending([], 5)
  Output: []
  ```

- **Explanation:** The tally is `[1, 1, 0, 2]` again. Walking from slot 3 down to slot 0 writes `3, 3`, then nothing for slot 2, then `1`, then `0`.
- **Hints:**
  - **Hint 1:** Which slot holds the biggest value? Start there.
  - **Hint 2:** The outer loop of the rebuild can count down instead of up.
  - **Hint 3:** Tally as before. Then for `value` from `maxValue` down to `0`: push `value` `counts[value]` times.
- **Starter code:**

  ```js
  function countingSortDescending(numbers, maxValue) {
    // TODO: tally, then rebuild from the highest counter down to slot 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Fix the Short Counts Array

- **Difficulty:** Beginner
- **Concepts:** counter array size, off-by-one, debugging
- **Problem description:** This sorter loses the biggest values. `countingSortFixed([2, 5, 1, 5], 5)` returns `[1, 2]` instead of `[1, 2, 5, 5]`, and `countingSortFixed([0, 0], 0)` returns `[]`. Find the bug in the starter code and fix it, so the function returns the sorted array for every input.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** A new array of the numbers in ascending order.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  countingSortFixed([2, 5, 1, 5], 5)
  Output: [1, 2, 5, 5]
  Input:  countingSortFixed([0, 0], 0)
  Output: [0, 0]
  ```

- **Explanation:** With `maxValue = 5` the possible values are 0, 1, 2, 3, 4 and 5: six values, so six counters. The buggy code makes five, so the counter for 5 does not exist.
- **Hints:**
  - **Hint 1:** Count how many different values are possible when the biggest is `maxValue`, and compare it with the size of the array.
  - **Hint 2:** Writing `counts[5] += 1` on an array with slots 0 to 4 computes `undefined + 1`. What is that?
  - **Hint 3:** The array needs `maxValue + 1` slots, because both `0` and `maxValue` are values. Change only the line that creates it.
- **Starter code:**

  ```js
  function countingSortFixed(numbers, maxValue) {
    const counts = new Array(maxValue).fill(0); // TODO: this line is wrong
    for (const value of numbers) {
      counts[value] += 1;
    }
    const sorted = [];
    for (let value = 0; value < counts.length; value++) {
      for (let copy = 0; copy < counts[value]; copy++) {
        sorted.push(value);
      }
    }
    return sorted;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Size of the Range

- **Difficulty:** Beginner
- **Concepts:** smallest and largest value, range size, `+ 1`
- **Problem description:** Before counting sort allocates its counters, it must know how many it needs: the number of whole numbers from the smallest value `low` to the biggest value `high`, with both ends included. Write `rangeOf(numbers)` that returns an object `{ low, high, size }`, where `size = high - low + 1`. For an empty array return `null`, because there is no smallest value.
- **Input:** `numbers`, an array of whole numbers (negative numbers allowed).
- **Output:** `{ low, high, size }`, or `null` for an empty array.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  rangeOf([4, 9, 6])
  Output: { low: 4, high: 9, size: 6 }
  Input:  rangeOf([-3, -3])
  Output: { low: -3, high: -3, size: 1 }
  Input:  rangeOf([])
  Output: null
  ```

- **Explanation:** The numbers from 4 to 9 are 4, 5, 6, 7, 8 and 9: six of them, and `9 - 4 + 1` is 6. When every number is `-3`, one counter is enough: `-3 - (-3) + 1 = 1`.
- **Hints:**
  - **Hint 1:** You need the smallest and the largest number in one pass.
  - **Hint 2:** Start both `low` and `high` at the first number, then update them while reading the rest.
  - **Hint 3:** If the array is empty return `null`. `low = high = numbers[0]`. For each number: if it is less than `low`, update `low`; if it is more than `high`, update `high`. Return `{ low, high, size: high - low + 1 }`.
- **Starter code:**

  ```js
  function rangeOf(numbers) {
    // TODO: find the smallest and largest numbers and compute the range size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Sort With Negatives

- **Difficulty:** Beginner
- **Concepts:** offset, `value - low`, counters for a shifted range
- **Problem description:** A weather log holds temperatures that may be below zero, such as `-8`, and an array has no slot `-8`. Write `countingSortWithOffset(numbers)` that returns a new array of the numbers in ascending order, using counters where the slot of a value is `value - low`. Write each value back as `slot + low`.
- **Input:** `numbers`, an array of whole numbers of any sign.
- **Output:** A new sorted array.
- **Constraints:** `0 <= numbers.length <= 1000` and the biggest number minus the smallest number is at most `10000`.
- **Example:**

  ```text
  Input:  countingSortWithOffset([3, -2, 0, -2])
  Output: [-2, -2, 0, 3]
  Input:  countingSortWithOffset([])
  Output: []
  Input:  countingSortWithOffset([7])
  Output: [7]
  ```

- **Explanation:** The smallest value is `-2`, so `-2` goes to slot 0, `0` to slot 2 and `3` to slot 5. The range has six slots. Reading the slots in order and adding `-2` back gives `-2, -2, 0, 3`.
- **Hints:**
  - **Hint 1:** Which number should land in slot 0? Subtract it from every value.
  - **Hint 2:** Find `low` and `high` first (Problem 06). The number of counters is `high - low + 1`. An empty array has nothing to find, so return early.
  - **Hint 3:** Tally `counts[value - low] += 1`. Rebuild: for `slot` from 0 up to `size - 1`, push `slot + low` as many times as `counts[slot]` says.
- **Starter code:**

  ```js
  function countingSortWithOffset(numbers) {
    // TODO: find low and high, tally value - low, rebuild with slot + low
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Alphabet by Counting

- **Difficulty:** Beginner
- **Concepts:** 26 counters, character codes, building a string
- **Problem description:** Sort the letters of a word alphabetically without comparing letters. Write `sortLowercaseLetters(text)` that returns a string containing the letters of `text` in alphabetical order. Letters are turned into slots by their character code: `'a'` has code 97, so the slot of a letter is its code minus 97.
- **Input:** `text`, a string of lowercase letters `a` to `z` only.
- **Output:** A string of the same letters in alphabetical order.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  sortLowercaseLetters('banana')
  Output: 'aaabnn'
  Input:  sortLowercaseLetters('zyx')
  Output: 'xyz'
  Input:  sortLowercaseLetters('')
  Output: ''
  ```

- **Explanation:** `banana` has three `a`, one `b` and two `n`, so the sorted string is `aaa`, then `b`, then `nn`. Slot 0 is `a`, slot 1 is `b`, slot 13 is `n`.
- **Hints:**
  - **Hint 1:** There are exactly 26 possible letters, so 26 counters are enough, whatever the length of the text.
  - **Hint 2:** `letter.charCodeAt(0) - 97` is the slot of a letter. `String.fromCharCode(97 + slot)` turns a slot back into a letter, and `.repeat(count)` writes it several times.
  - **Hint 3:** Tally `counts[code of letter - 97] += 1` for every letter. Then for `slot` from 0 to 25 append the letter of that slot `counts[slot]` times to an initially empty string.
- **Starter code:**

  ```js
  function sortLowercaseLetters(text) {
    // TODO: tally the letters in 26 counters, then rebuild the string from 'a' to 'z'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Snapshots of the Tally

- **Difficulty:** Beginner
- **Concepts:** tracing, copying an array, references
- **Problem description:** To watch counting sort think, record the counters after **every** number has been tallied. Write `tallySnapshots(numbers, maxValue)` that returns an array of snapshots: snapshot `i` is a copy of the counters right after the `i`-th number was added. Each snapshot must be its own array that later tallies do not change.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** An array with one counter array per number (empty for an empty input).
- **Constraints:** `0 <= numbers.length <= 100`, `0 <= maxValue <= 20`.
- **Example:**

  ```text
  Input:  tallySnapshots([1, 0, 1], 2)
  Output: [[0, 1, 0], [1, 1, 0], [1, 2, 0]]
  Input:  tallySnapshots([], 1)
  Output: []
  ```

- **Explanation:** After reading 1 the counters are `[0, 1, 0]`. After reading 0 they are `[1, 1, 0]`. After the second 1 they are `[1, 2, 0]`. There are three numbers, so three snapshots.
- **Hints:**
  - **Hint 1:** What would go wrong if you pushed the counters array itself into the result each time?
  - **Hint 2:** An array is one object; every push of the same name adds the same object again. Copy it with `[...counts]`.
  - **Hint 3:** `counts = maxValue + 1 zeros`, `snapshots = []`. For each number: add 1 to its counter, then push a **copy** of `counts`. Return `snapshots`.
- **Starter code:**

  ```js
  function tallySnapshots(numbers, maxValue) {
    // TODO: tally one number at a time and push a copy of the counters after each
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Running Totals of Counts

- **Difficulty:** Beginner
- **Concepts:** prefix sums, running total, new array
- **Problem description:** A **prefix sum** array holds, in slot `i`, the sum of the counters from slot 0 up to slot `i`. For tallies this says how many items have a value **less than or equal to** `i`, which is the key to stable counting sort. Write `runningTotals(counts)` that returns the prefix sums as a new array and leaves `counts` unchanged.
- **Input:** `counts`, an array of non-negative whole numbers.
- **Output:** A new array of the same length.
- **Constraints:** `0 <= counts.length <= 1000`.
- **Example:**

  ```text
  Input:  runningTotals([2, 3, 1])
  Output: [2, 5, 6]
  Input:  runningTotals([0, 0])
  Output: [0, 0]
  Input:  runningTotals([])
  Output: []
  ```

- **Explanation:** `2`, then `2 + 3 = 5`, then `2 + 3 + 1 = 6`. The last total is the number of items altogether. Zero counters leave every total at zero.
- **Hints:**
  - **Hint 1:** Each total is the previous total plus the current counter.
  - **Hint 2:** Keep one variable that grows as you walk. Push its value after each addition.
  - **Hint 3:** `total = 0`, `totals = []`. For each counter: `total += counter`, push `total`. Return `totals`.
- **Starter code:**

  ```js
  function runningTotals(counts) {
    // TODO: build a new array whose slot i is counts[0] + ... + counts[i]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Where Each Block Starts

- **Difficulty:** Beginner
- **Concepts:** start positions, running total shifted by one, output blocks
- **Problem description:** In a sorted output, all items with key 0 come first, then all items with key 1, and so on: each key owns a **block** of slots. Given the counters of a tally, write `blockStarts(counts)` that returns where each block **starts**: slot `i` holds how many items have a key smaller than `i`. Block 0 always starts at 0.
- **Input:** `counts`, an array of non-negative whole numbers (slot `i` is how many items have the key `i`).
- **Output:** A new array of the same length. `counts` stays unchanged.
- **Constraints:** `0 <= counts.length <= 1000`.
- **Example:**

  ```text
  Input:  blockStarts([2, 3, 1])
  Output: [0, 2, 5]
  Input:  blockStarts([4])
  Output: [0]
  Input:  blockStarts([])
  Output: []
  ```

- **Explanation:** Two items have key 0, so block 1 starts at slot 2. Three items have key 1, so block 2 starts at `2 + 3 = 5`. Block 0 starts at 0 because nothing comes before it.
- **Hints:**
  - **Hint 1:** The first block starts at slot 0. When does the next block start?
  - **Hint 2:** A block starts right after the previous block ends: previous start plus previous counter.
  - **Hint 3:** `nextStart = 0`. For each counter: push `nextStart`, then `nextStart += counter`.
- **Starter code:**

  ```js
  function blockStarts(counts) {
    // TODO: push the start of each block, then move the start past that block
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Missing Shift Back

- **Difficulty:** Beginner
- **Concepts:** offset, `slot + low`, debugging
- **Problem description:** This sorter shifts the numbers up by `low` so they fit in the counters, but it returns the wrong numbers. `countingSortOffsetFixed([3, -2, 0, -2])` returns `[0, 0, 2, 5]` instead of `[-2, -2, 0, 3]`. The counting is right, the problem is in the rebuild. Fix the starter code.
- **Input:** `numbers`, an array of whole numbers of any sign.
- **Output:** A new array of the same numbers in ascending order.
- **Constraints:** `0 <= numbers.length <= 1000` and the biggest number minus the smallest number is at most `10000`.
- **Example:**

  ```text
  Input:  countingSortOffsetFixed([3, -2, 0, -2])
  Output: [-2, -2, 0, 3]
  Input:  countingSortOffsetFixed([10, 12, 10])
  Output: [10, 10, 12]
  ```

- **Explanation:** For `[10, 12, 10]` the smallest value is 10, so 10 lives in slot 0 and 12 in slot 2. The buggy code writes the slot numbers, `[0, 0, 2]`, instead of the values those slots stand for.
- **Hints:**
  - **Hint 1:** What does slot 0 mean when `low` is 10?
  - **Hint 2:** The tally subtracts `low` on the way in. What must the rebuild do on the way out?
  - **Hint 3:** Change only the line that pushes into `sorted`: push the slot number plus `low`.
- **Starter code:**

  ```js
  function countingSortOffsetFixed(numbers) {
    if (numbers.length === 0) {
      return [];
    }
    let low = numbers[0];
    let high = numbers[0];
    for (const number of numbers) {
      if (number < low) {
        low = number;
      }
      if (number > high) {
        high = number;
      }
    }
    const counts = new Array(high - low + 1).fill(0);
    for (const number of numbers) {
      counts[number - low] += 1;
    }
    const sorted = [];
    for (let slot = 0; slot < counts.length; slot++) {
      for (let copy = 0; copy < counts[slot]; copy++) {
        sorted.push(slot); // TODO: this line is wrong
      }
    }
    return sorted;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Letter Grades in Order

- **Difficulty:** Beginner
- **Concepts:** mapping labels to slots, lookup object, non-numeric keys
- **Problem description:** Report cards use the letter grades `A`, `B`, `C`, `D` and `F` (there is no `E`). A letter is not a number, but it can be **mapped** to one: `A` to slot 0, `B` to slot 1, and so on. Write `sortLetterGrades(grades)` that returns a new array of the grades from best to worst (`A` first, `F` last) using five counters and no comparisons.
- **Input:** `grades`, an array of strings, each one of `'A'`, `'B'`, `'C'`, `'D'`, `'F'`.
- **Output:** A new array in the order A, B, C, D, F.
- **Constraints:** `0 <= grades.length <= 1000`.
- **Example:**

  ```text
  Input:  sortLetterGrades(['C', 'A', 'F', 'B', 'A'])
  Output: ['A', 'A', 'B', 'C', 'F']
  Input:  sortLetterGrades([])
  Output: []
  ```

- **Explanation:** There are two `A`, one `B`, one `C`, no `D` and one `F`. Written in the order A to F: `A, A, B, C, F`. Alphabetical order would also work here, but only because `E` is missing: the lookup is what really defines the order.
- **Hints:**
  - **Hint 1:** Decide the slot of each grade first: write down which letter owns which counter.
  - **Hint 2:** An object such as `{ A: 0, B: 1 }` finds a slot from a letter, and an array such as `['A', 'B']` finds the letter from a slot.
  - **Hint 3:** `order = ['A', 'B', 'C', 'D', 'F']`, `slotOf = { A: 0, B: 1, C: 2, D: 3, F: 4 }`. Tally `counts[slotOf[grade]]`. Rebuild by pushing `order[slot]`, `counts[slot]` times.
- **Starter code:**

  ```js
  function sortLetterGrades(grades) {
    // TODO: map each grade to a slot, tally, then rebuild the grades in order A, B, C, D, F
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Pad With Leading Zeros

- **Difficulty:** Beginner
- **Concepts:** leading zeros, equal width, `String(...).length`, `padStart`
- **Problem description:** Radix sort treats every number as if it had the same number of digits: shorter numbers get **leading zeros**, so `45` is read as `045` next to `170`. Write `padToSameWidth(numbers)` that returns an array of strings: each number written in decimal and padded on the left with `'0'` until it is as long as the longest number. The input array must not change.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** A new array of strings in the same order.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  padToSameWidth([170, 45, 802])
  Output: ['170', '045', '802']
  Input:  padToSameWidth([7, 12, 100])
  Output: ['007', '012', '100']
  Input:  padToSameWidth([])
  Output: []
  ```

- **Explanation:** In the first example the longest number, 170 or 802, has 3 digits, so every text is 3 characters wide and `45` gets one zero. In the second, `100` makes the width 3, so `7` gets two zeros. An empty array has nothing to pad.
- **Hints:**
  - **Hint 1:** Which number decides the width? You need that width before you pad any text.
  - **Hint 2:** `String(number).length` is the number of digits. `text.padStart(width, '0')` adds zeros on the left until the text is `width` long.
  - **Hint 3:** `width = 0`. For each number: `width = max(width, digits of the number)`. Then build a new array holding each number as text, padded to `width`.
- **Starter code:**

  ```js
  function padToSameWidth(numbers) {
    // TODO: find the widest number, then pad every number to that width with zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Passes for the Biggest

- **Difficulty:** Beginner
- **Concepts:** number of digits, loop that divides by 10, radix cost
- **Problem description:** Radix sort needs one pass for every digit of the **biggest** number, since smaller numbers just have leading zeros. Write `radixPassCount(numbers)` that returns how many passes base-10 radix sort needs for these numbers: the number of digits of the largest value. The number 0 has one digit, so any non-empty array needs at least one pass. An empty array needs none.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** A whole number: the number of passes.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  radixPassCount([170, 45, 802])
  Output: 3
  Input:  radixPassCount([7, 9])
  Output: 1
  Input:  radixPassCount([])
  Output: 0
  ```

- **Explanation:** The largest number is 802, which has 3 digits. `7` and `9` have one digit each. An empty array has no digits to process.
- **Hints:**
  - **Hint 1:** Only the largest number matters. Why?
  - **Hint 2:** How many times can you cut off the last digit (divide by 10 and drop the fraction) before one digit remains?
  - **Hint 3:** Return 0 for an empty array. `biggest` = the maximum, `passes = 1`. While `biggest >= 10`: `biggest = Math.floor(biggest / 10)` and `passes += 1`.
- **Starter code:**

  ```js
  function radixPassCount(numbers) {
    // TODO: find the largest number and count its digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Is Counting Worth It

- **Difficulty:** Beginner
- **Concepts:** `n + k`, `Math.log2`, comparing two cost estimates
- **Problem description:** A teammate asks whether counting sort is worth using. As a rough guide, counting sort takes about `n + k` steps, where `n` is the number of items and `k` is the range size (the number of counters). A comparison sort such as merge sort takes about `n × log2(n)` steps. Write `countingIsCheaper(itemCount, rangeSize)` that returns `true` only when `n + k` is **strictly smaller** than `n × log2(n)`. With 0 or 1 items there is nothing to sort, so return `false`.
- **Input:** `itemCount`, the number of items `n`; `rangeSize`, the number of counters `k`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= itemCount <= 10000000`, `1 <= rangeSize <= 10000000000`.
- **Example:**

  ```text
  Input:  countingIsCheaper(1000000, 101)
  Output: true
  Input:  countingIsCheaper(1000, 1000000)
  Output: false
  Input:  countingIsCheaper(4, 4)
  Output: false
  Input:  countingIsCheaper(1, 3)
  Output: false
  ```

- **Explanation:** A million items with 101 counters cost about 1,000,101 steps, against about 19.9 million for a comparison sort. A thousand items with a million counters cost about 1,001,000 steps against about 9,966. For 4 items both costs are 8, and a tie is not strictly smaller. One item is already sorted.
- **Hints:**
  - **Hint 1:** Compute the two costs into two named variables first, then compare them.
  - **Hint 2:** `Math.log2(x)` is the logarithm base 2. What would `Math.log2(0)` give, and what is `0` times that? This is why the small cases return early.
  - **Hint 3:** If `itemCount <= 1` return `false`. `countingCost = itemCount + rangeSize`. `comparisonCost = itemCount * Math.log2(itemCount)`. Return whether `countingCost` is less than `comparisonCost`.
- **Starter code:**

  ```js
  function countingIsCheaper(itemCount, rangeSize) {
    // TODO: return true when itemCount + rangeSize < itemCount * Math.log2(itemCount)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Each Value Once, in Order

- **Difficulty:** Beginner
- **Concepts:** a counter above zero means "present", distinct values, walking the counters
- **Problem description:** Write `distinctInOrder(numbers, maxValue)` that returns every different value of `numbers` **once**, in ascending order. Use counters: after the tally, a value occurs in the input exactly when its counter is greater than 0. No two numbers are compared with each other.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** A new array of the distinct values, ascending.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  distinctInOrder([5, 3, 5, 1, 3], 5)
  Output: [1, 3, 5]
  Input:  distinctInOrder([2, 2, 2], 2)
  Output: [2]
  Input:  distinctInOrder([], 4)
  Output: []
  ```

- **Explanation:** The counters for `[5, 3, 5, 1, 3]` are `[0, 1, 0, 2, 0, 2]`. Slots 1, 3 and 5 are above zero, so the answer is `1, 3, 5`: each present value once, however many times it was counted.
- **Hints:**
  - **Hint 1:** What does a counter of 0 tell you about its value? What does a counter of 3 add that you do not need here?
  - **Hint 2:** The rebuild of Problem 02 repeats each slot `counts[slot]` times. Here you only need to know whether to write it at all.
  - **Hint 3:** Tally as before. Then for `slot` from 0 to `maxValue`: if `counts[slot] > 0`, push `slot` once.
- **Starter code:**

  ```js
  function distinctInOrder(numbers, maxValue) {
    // TODO: tally, then push every slot whose counter is above zero, once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Missing From the Range

- **Difficulty:** Beginner
- **Concepts:** counters that stay at zero, offset `value - low`, both ends of a range
- **Problem description:** A ticket booth numbers its tickets from `low` to `high`, and some numbers were never sold. Write `missingFromRange(sold, low, high)` that returns the numbers between `low` and `high` (both included) that do **not** appear in `sold`, in ascending order. Use one counter per ticket number, with the slot `value - low`.
- **Input:** `sold`, whole numbers between `low` and `high` (repeats allowed); `low` and `high`, whole numbers with `low <= high` (negatives allowed).
- **Output:** A new array of the missing numbers, ascending.
- **Constraints:** `0 <= sold.length <= 1000` and `1 <= high - low + 1 <= 10000`.
- **Example:**

  ```text
  Input:  missingFromRange([4, 6, 6, 9], 4, 9)
  Output: [5, 7, 8]
  Input:  missingFromRange([], 1, 3)
  Output: [1, 2, 3]
  Input:  missingFromRange([-2, -1, 0], -2, 0)
  Output: []
  ```

- **Explanation:** The range 4 to 9 has six slots, and the tally is `[1, 0, 2, 0, 0, 1]`. The counters of slots 1, 3 and 4 are zero, so the numbers `1 + 4`, `3 + 4` and `4 + 4`, that is `5, 7, 8`, are missing. When nothing was sold, every number is missing. In the last example every number was sold.
- **Hints:**
  - **Hint 1:** Which counters stay at zero after the tally?
  - **Hint 2:** The tally uses `value - low` as the slot. To report a slot as a ticket number, add `low` back.
  - **Hint 3:** `size = high - low + 1`, `counts = size zeros`. For each sold number: `counts[number - low] += 1`. For `slot` from 0 to `size - 1`: if `counts[slot] === 0`, push `slot + low`.
- **Starter code:**

  ```js
  function missingFromRange(sold, low, high) {
    // TODO: tally with the offset, then report the slots whose counter is still zero
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Biggest Number From Digits

- **Difficulty:** Beginner
- **Concepts:** ten counters, reading from 9 down to 0, building a string
- **Problem description:** Given digit tiles, arrange them into the biggest number possible. A bigger number starts with the biggest digits, so the tiles must be used in descending order. Write `biggestFromDigits(digits)` that tallies the digits in ten counters, reads them from 9 down to 0, and returns the number as a **string** (a long number loses precision as a JavaScript number, a string keeps every digit). If every tile is `0`, return `'0'`, not `'000'`. For no tiles return `''`.
- **Input:** `digits`, an array of whole numbers from 0 to 9.
- **Output:** A string.
- **Constraints:** `0 <= digits.length <= 1000`.
- **Example:**

  ```text
  Input:  biggestFromDigits([3, 0, 9, 3])
  Output: '9330'
  Input:  biggestFromDigits([0, 0, 0])
  Output: '0'
  Input:  biggestFromDigits([])
  Output: ''
  ```

- **Explanation:** The tiles hold one 0, two 3s and one 9. Reading from 9 down gives `9`, `3`, `3`, `0`. Three zeros would spell `000`, which is the number `0`, so a text that starts with `'0'` is shortened to `'0'`.
- **Hints:**
  - **Hint 1:** Which end of the counters holds the digit that should come first?
  - **Hint 2:** `String(digit).repeat(counts[digit])` writes a digit several times. When the biggest arrangement starts with `0`, what must all the digits be?
  - **Hint 3:** Tally into 10 counters. `text = ''`. For `digit` from 9 down to 0: `text += String(digit).repeat(counts[digit])`. If `text.charAt(0) === '0'`, return `'0'`; otherwise return `text`.
- **Starter code:**

  ```js
  function biggestFromDigits(digits) {
    // TODO: tally the digits, then write them from 9 down to 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Ages by Decade

- **Difficulty:** Beginner
- **Concepts:** a slot that covers a range of values, `Math.floor(age / 10)`, bucket width
- **Problem description:** A clinic groups patients by decade of life: slot 0 counts ages 0 to 9, slot 1 counts ages 10 to 19, and so on. A slot now stands for a **range of values** instead of a single value, an idea that returns in bucket sort. Write `countByDecade(ages)` that returns twelve counters (ages are at most 119): slot `d` holds how many ages lie from `10 × d` to `10 × d + 9`.
- **Input:** `ages`, an array of whole numbers from 0 to 119.
- **Output:** An array of exactly 12 counters.
- **Constraints:** `0 <= ages.length <= 1000`.
- **Example:**

  ```text
  Input:  countByDecade([3, 12, 19, 25, 29, 31, 119])
  Output: [1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1]
  Input:  countByDecade([9, 10])
  Output: [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  Input:  countByDecade([])
  Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ```

- **Explanation:** Age 3 is in decade 0, ages 12 and 19 in decade 1, ages 25 and 29 in decade 2, age 31 in decade 3 and age 119 in decade 11. The ages 9 and 10 lie on either side of a border, so they land in different slots.
- **Hints:**
  - **Hint 1:** Which arithmetic operation turns both 20 and 29 into the same number?
  - **Hint 2:** Divide by 10 and drop the fraction with `Math.floor`. The result is the slot.
  - **Hint 3:** `counts = 12 zeros`. For each age: `counts[Math.floor(age / 10)] += 1`. Return `counts`.
- **Starter code:**

  ```js
  function countByDecade(ages) {
    // TODO: use Math.floor(age / 10) as the slot of each age
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Stable Grades Sort

- **Difficulty:** Basic
- **Concepts:** prefix sums, right-to-left placement, stability, records
- **Problem description:** A class list must be ordered by exam mark, lowest first, but two students with the same mark must stay in the order of the original list. Write `sortStudentsByGrade(students)` that returns a **new** array of the same student objects. Use counting sort with prefix sums: tally the marks, turn the counters into prefix sums, then walk the students from last to first and place each one. Do not compare two marks.
- **Input:** `students`, an array of `{ name, grade }` objects with `grade` a whole number from 0 to 10.
- **Output:** A new array of the same objects, grade ascending, ties in the original order.
- **Constraints:** `0 <= students.length <= 1000`.
- **Example:**

  ```text
  Input:  sortStudentsByGrade([Ana 7, Ben 3, Cy 7, Dee 10, Eli 3])
  Output: Ben, Eli, Ana, Cy, Dee   (names, in that order)
  Input:  sortStudentsByGrade([])
  Output: []
  ```

- **Explanation:** Ben and Eli both scored 3 and Ben came first in the list, so Ben stays ahead of Eli. Ana and Cy both scored 7, with Ana first. Dee has the best mark and goes last.
- **Hints:**
  - **Hint 1:** After the prefix sums, `counts[grade]` says where the block of that grade **ends**. Which student should take the last seat of a block?
  - **Hint 2:** Walk from `students.length - 1` down to 0. Subtract 1 from the counter, then use it as the slot.
  - **Hint 3:** `counts = 11 zeros`; tally `counts[grade]`; for `grade` from 1 to 10: `counts[grade] += counts[grade - 1]`. `output = new Array(n)`. For `index` from `n - 1` down to 0: `counts[grade] -= 1`; `output[counts[grade]] = students[index]`.
- **Starter code:**

  ```js
  function sortStudentsByGrade(students) {
    // TODO: tally, prefix sums, then place the students from the last to the first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Fix the Stale Counters

- **Difficulty:** Basic
- **Concepts:** counters created per call, state that outlives a call, debugging
- **Problem description:** This digit sorter works the first time and then goes wrong. After `sortDigitsFixed([3, 1])` returns `[1, 3]`, the call `sortDigitsFixed([2])` returns `[1, 2, 3]` instead of `[2]`: the answer still contains the digits of the earlier call. The tally and the rebuild are correct. Find the bug in the starter code and fix it, so every call depends only on its own input.
- **Input:** `digits`, an array of whole numbers from 0 to 9.
- **Output:** A new array of the digits in ascending order.
- **Constraints:** `0 <= digits.length <= 1000`. The function is called many times in a row.
- **Example:**

  ```text
  Input:  sortDigitsFixed([3, 1])
  Output: [1, 3]
  Input:  sortDigitsFixed([2])      (called right after the one above)
  Output: [2]
  Input:  sortDigitsFixed([])
  Output: []
  ```

- **Explanation:** The counters are created **once**, when the file loads, and every call keeps adding to the same array. The second call starts with the counters of the first one still in them, so it rebuilds the 1 and the 3 as well.
- **Hints:**
  - **Hint 1:** Call the function twice and compare the second answer with its input. Which values come from nowhere?
  - **Hint 2:** Where is the counters array created: inside the function or outside it? How often does that line run?
  - **Hint 3:** The counters must start at zero for **each** call. Move the line that creates them into the function, before the tally.
- **Starter code:**

  ```js
  const counts = new Array(10).fill(0); // TODO: this line is in the wrong place

  function sortDigitsFixed(digits) {
    for (const digit of digits) {
      counts[digit] += 1;
    }
    const sorted = [];
    for (let digit = 0; digit < 10; digit++) {
      for (let copy = 0; copy < counts[digit]; copy++) {
        sorted.push(digit);
      }
    }
    return sorted;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Fix the Backward Walk

- **Difficulty:** Basic
- **Concepts:** stability, walking direction, prefix sums, debugging
- **Problem description:** This stable counting sort should keep equal keys in their original order, but it reverses them. For the items `a (key 1), b (key 0), c (key 1), d (key 1)` it returns the labels `b, d, c, a`, while `b, a, c, d` is correct. The tally and the prefix sums are right. Find the bug in the starter code and fix it.
- **Input:** `items`, an array of `{ label, key }` objects with `key` from `0` to `maxKey`; `maxKey`, a whole number.
- **Output:** A new array of the same objects ordered by `key`, equal keys in their original order.
- **Constraints:** `0 <= items.length <= 1000`, `0 <= maxKey <= 100`.
- **Example:**

  ```text
  Input:  stableSortByKeyFixed([a 1, b 0, c 1, d 1], 1)
  Output: labels b, a, c, d
  Input:  stableSortByKeyFixed([x 2, y 2], 2)
  Output: labels x, y
  ```

- **Explanation:** After the prefix sums, `counts[key]` points just after the block of that key, and every placement takes a seat from the **back** of the block. A loop that reads the items from the front gives the first `1` the last seat, and the last `1` the first seat of the block: the order of ties flips.
- **Hints:**
  - **Hint 1:** In which order do the items with key 1 receive their seats, and in which order should they?
  - **Hint 2:** Seats are handed out from the end of the block backwards. So the item that must have the last seat has to be read first.
  - **Hint 3:** Change only the loop header: `index` must start at `items.length - 1` and count down to 0.
- **Starter code:**

  ```js
  function stableSortByKeyFixed(items, maxKey) {
    const counts = new Array(maxKey + 1).fill(0);
    for (const item of items) {
      counts[item.key] += 1;
    }
    for (let key = 1; key <= maxKey; key++) {
      counts[key] += counts[key - 1];
    }
    const output = new Array(items.length);
    for (let index = 0; index < items.length; index++) { // TODO: this loop walks the wrong way
      const key = items[index].key;
      counts[key] -= 1;
      output[counts[key]] = items[index];
    }
    return output;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Descending but Stable

- **Difficulty:** Basic
- **Concepts:** flipping the key, stability, why reversing the result is wrong
- **Problem description:** A leaderboard shows the highest score first, and players with the same score stay in the order they joined. Write `sortPlayersByScoreDescending(players)` that returns a new array of the same player objects. Careful: sorting ascending and then reversing the array would also reverse every group of ties. Change the **key** instead, so that the highest score becomes the smallest key, and run the stable ascending placement.
- **Input:** `players`, an array of `{ name, score }` objects with `score` from 0 to 10.
- **Output:** A new array: score descending, ties in the original order.
- **Constraints:** `0 <= players.length <= 1000`.
- **Example:**

  ```text
  Input:  sortPlayersByScoreDescending([Ana 3, Ben 5, Cy 3, Dee 5])
  Output: Ben, Dee, Ana, Cy   (names, in that order)
  Input:  sortPlayersByScoreDescending([Zed 0, Amy 10])
  Output: Amy, Zed
  ```

- **Explanation:** Ben and Dee share the top score 5 and joined in the order Ben, Dee, so they stay in that order. Then Ana and Cy follow with 3. A reversed ascending result would have been `Dee, Ben, Cy, Ana`.
- **Hints:**
  - **Hint 1:** Which key should the best score have, if smaller keys come first?
  - **Hint 2:** The key `10 - score` is 0 for a score of 10 and 10 for a score of 0. Use it for counters, prefix sums and placement.
  - **Hint 3:** `key(player) = 10 - player.score`. Tally the keys, build the prefix sums, then walk from the last player to the first: subtract 1 from `counts[key]`, then write the player at that slot.
- **Starter code:**

  ```js
  function sortPlayersByScoreDescending(players) {
    // TODO: use the key 10 - score in a stable counting sort
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Sort Records by a Small Key

- **Difficulty:** Basic
- **Concepts:** key function, one reusable stable sort, validating keys
- **Problem description:** Write one reusable sorter: `countingSortBy(items, keyOf, maxKey)` returns a **new** array of the items ordered by the whole number `keyOf(item)`, smallest first, equal keys in their original order. The function `keyOf` tells the sorter what to sort by: for words it could be `(word) => word.length`. A key that is not a whole number from `0` to `maxKey` would silently disappear, so throw a `RangeError` for it instead.
- **Input:** `items`, an array of anything; `keyOf`, a function from an item to its key; `maxKey`, a whole number.
- **Output:** A new sorted array, or a thrown `RangeError`.
- **Constraints:** `0 <= items.length <= 1000`, `0 <= maxKey <= 1000`.
- **Example:**

  ```text
  Input:  countingSortBy(['pear', 'fig', 'plum', 'kiwi', 'apple'], (word) => word.length, 5)
  Output: ['fig', 'pear', 'plum', 'kiwi', 'apple']
  Input:  countingSortBy([], (value) => value, 3)
  Output: []
  Input:  countingSortBy([4], (value) => value, 3)
  Output: throws RangeError
  ```

- **Explanation:** The lengths are 4, 3, 4, 4 and 5. `fig` has the smallest key. The three words of length 4 keep their original order: `pear`, `plum`, `kiwi`. The last example has key 4 but `maxKey` is 3, so the sorter refuses.
- **Hints:**
  - **Hint 1:** Everywhere the stable sort of Problem 21 read `student.grade`, call `keyOf(item)` instead.
  - **Hint 2:** Check each key while tallying. `Number.isInteger(key)` tells whether it is a whole number.
  - **Hint 3:** Tally: `key = keyOf(item)`; if the key is not an integer, or below 0, or above `maxKey`, throw a `RangeError`; else `counts[key] += 1`. Then prefix sums, then the right-to-left placement with `keyOf` again.
- **Starter code:**

  ```js
  function countingSortBy(items, keyOf, maxKey) {
    // TODO: validate and tally the keys, build prefix sums, place the items from the last to the first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Sort Text by Character Code

- **Difficulty:** Basic
- **Concepts:** 128 counters, `charCodeAt`, `String.fromCharCode`, table size from the alphabet
- **Problem description:** Problem 08 sorted lowercase letters with 26 counters and a shift by 97. Real text also holds capitals, spaces and punctuation. Plain English text uses character codes from 0 to 127, so 128 counters cover **every** character, and the character code is the slot, with no shift at all. Write `sortByCharacterCode(text)` that returns the characters of `text` ordered by character code (capitals come before lowercase letters, the space comes before both).
- **Input:** `text`, a string in which every character has a code below 128.
- **Output:** A string with the same characters in code order.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  sortByCharacterCode('Hello, World')
  Output: ' ,HWdellloor'
  Input:  sortByCharacterCode('aB')
  Output: 'Ba'
  Input:  sortByCharacterCode('')
  Output: ''
  ```

- **Explanation:** The codes are: space 32, comma 44, `H` 72, `W` 87, `d` 100, `e` 101, `l` 108, `o` 111 and `r` 114. Sorted by code, the space comes first, then the comma, then the two capitals, then the lowercase letters (`l` three times, `o` twice). In `'aB'` the capital `B` (66) comes before `a` (97).
- **Hints:**
  - **Hint 1:** The table size depends on how many different characters are possible, not on how long the text is.
  - **Hint 2:** `text.charCodeAt(position)` gives the slot. `String.fromCharCode(code)` turns a slot back into a character, and `.repeat(count)` writes it several times.
  - **Hint 3:** `counts = 128 zeros`. For each `position` of the text: `counts[text.charCodeAt(position)] += 1`. `sorted = ''`. For `code` from 0 to 127: append `String.fromCharCode(code).repeat(counts[code])`.
- **Starter code:**

  ```js
  function sortByCharacterCode(text) {
    // TODO: 128 counters indexed by character code, then rebuild the string from code 0 up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Kth Smallest From Tallies

- **Difficulty:** Basic
- **Concepts:** running total over counters, stopping early, no output array
- **Problem description:** To find the `k`-th smallest number you do not need the sorted array, only to know which counter the `k`-th item falls into. Write `kthSmallestByCounting(numbers, maxValue, k)` that tallies the numbers, then walks the counters from slot 0 keeping a running total of how many numbers lie at or below the current slot, and returns the slot where that total first reaches `k`. Counting starts at 1: `k = 1` is the smallest. Return `undefined` when `k` is below 1 or above the number of items.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number; `k`, a whole number.
- **Output:** The `k`-th smallest number (repeats count), or `undefined`.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  kthSmallestByCounting([5, 1, 5, 3, 1], 5, 3)
  Output: 3
  Input:  kthSmallestByCounting([5, 1, 5, 3, 1], 5, 5)
  Output: 5
  Input:  kthSmallestByCounting([5, 1, 5, 3, 1], 5, 6)
  Output: undefined
  ```

- **Explanation:** Sorted, the numbers would be `1, 1, 3, 5, 5`, so the 3rd is `3`. On the counters `[0, 2, 0, 1, 0, 2]` the running total is 0, 2, 2, 3: it reaches 3 at slot 3. There are only five numbers, so `k = 6` has no answer.
- **Hints:**
  - **Hint 1:** If two numbers lie at or below slot 1 and one more at slot 3, which slot holds the 3rd smallest?
  - **Hint 2:** Check `k` against the number of items first. Then add `counts[slot]` to a running total and test it after each addition.
  - **Hint 3:** If `k < 1` or `k > numbers.length`, return `undefined`. Tally. `total = 0`. For `slot` from 0 to `maxValue`: `total += counts[slot]`; if `total >= k`, return `slot`.
- **Starter code:**

  ```js
  function kthSmallestByCounting(numbers, maxValue, k) {
    // TODO: tally, then walk the counters with a running total until it reaches k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Many Rank Queries

- **Difficulty:** Basic
- **Concepts:** one prefix-sum table, answering many questions, clamping queries
- **Problem description:** A test centre has marks from 0 to `maxValue` and gets many questions of the form "how many marks are at most `q`?". Recounting for every question is slow. Write `countsAtMost(numbers, maxValue, queries)` that builds the tally and its prefix sums **once**, then answers every query by one lookup. Queries can lie outside the range: a query below 0 has no marks at or below it, and a query above `maxValue` has all of them.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number; `queries`, an array of whole numbers (any sign).
- **Output:** An array with one answer per query, in the same order.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`, `0 <= queries.length <= 1000`.
- **Example:**

  ```text
  Input:  countsAtMost([4, 1, 4, 2, 0], 5, [0, 2, 3, 5, 9, -1])
  Output: [1, 3, 3, 5, 5, 0]
  Input:  countsAtMost([], 3, [1, 2])
  Output: [0, 0]
  ```

- **Explanation:** The tally is `[1, 1, 1, 0, 2, 0]` and the prefix sums are `[1, 2, 3, 3, 5, 5]`. The query `2` reads slot 2: three marks are at most 2. The query `9` is above `maxValue`, so all five marks count. The query `-1` is below every mark.
- **Hints:**
  - **Hint 1:** What does the prefix sum of Problem 10 say about slot `q`?
  - **Hint 2:** Build the prefix sums once, before the questions. Each question then needs no loop at all.
  - **Hint 3:** Tally, then prefix sums. For each query: if it is below 0, answer 0; else if it is above `maxValue`, answer `numbers.length`; else answer `counts[query]`.
- **Starter code:**

  ```js
  function countsAtMost(numbers, maxValue, queries) {
    // TODO: build prefix sums once, then answer every query with a lookup
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Refuse a Huge Range

- **Difficulty:** Basic
- **Concepts:** range size check, guard before allocating, `null` for "not suitable"
- **Problem description:** Counting sort on `[5, 1000000000]` would need a billion counters to sort two numbers. Write `sortIfRangeAllows(numbers, maxRangeSize)` that finds the smallest and biggest number **first**, computes the range size `high - low + 1`, and only then decides. If the range size is at most `maxRangeSize`, return a new sorted array made with counting sort (with an offset, so negatives work). Otherwise return `null` **without creating any counters**.
- **Input:** `numbers`, an array of whole numbers (any sign, at most `1000000000` in size); `maxRangeSize`, a whole number from 1 up.
- **Output:** A new sorted array, or `null` when the range is too wide. An empty array gives `[]`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  sortIfRangeAllows([3, -2, 0, -2], 100)
  Output: [-2, -2, 0, 3]
  Input:  sortIfRangeAllows([5, 1000000000], 1000)
  Output: null
  Input:  sortIfRangeAllows([4, 8], 5)
  Output: [4, 8]
  Input:  sortIfRangeAllows([4, 9], 5)
  Output: null
  ```

- **Explanation:** The first range runs from -2 to 3: six counters, within the limit of 100. The second needs 999,999,996 counters, far above 1000. The range of `[4, 8]` is exactly 5, which is allowed; `[4, 9]` needs 6, which is not.
- **Hints:**
  - **Hint 1:** What does `new Array(999999996).fill(0)` do to your memory and time?
  - **Hint 2:** The check needs only `low` and `high`, which one scan finds (Problem 06). Place it before the line that creates the counters.
  - **Hint 3:** If the array is empty return `[]`. Scan for `low` and `high`. `size = high - low + 1`. If `size > maxRangeSize` return `null`. Otherwise tally with `value - low` and rebuild with `slot + low`.
- **Starter code:**

  ```js
  function sortIfRangeAllows(numbers, maxRangeSize) {
    // TODO: find low and high, return null for a range that is too wide, otherwise counting sort
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: One Digit Pass

- **Difficulty:** Basic
- **Concepts:** a stable pass on one digit, `Math.floor(number / place) % 10`, building block of radix sort
- **Problem description:** One pass of radix sort orders numbers by **one digit only** and leaves numbers with equal digits in their original order. Write `sortByDigit(numbers, place)` that returns a new array: the numbers ordered by their digit at `place` (`1` for the ones, `10` for the tens, ...), equal digits in the original order. The digit of a number is `Math.floor(number / place) % 10`. Use ten counters, prefix sums and the right-to-left walk.
- **Input:** `numbers`, an array of non-negative whole numbers; `place`, a power of ten (`1`, `10`, `100`, ...).
- **Output:** A new array of the same numbers.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  sortByDigit([170, 45, 75, 90, 802, 24, 2, 66], 1)
  Output: [170, 90, 802, 2, 24, 45, 75, 66]
  Input:  sortByDigit([170, 45, 75, 90, 802, 24, 2, 66], 10)
  Output: [802, 2, 24, 45, 66, 170, 75, 90]
  ```

- **Explanation:** The ones digits are `0, 5, 5, 0, 2, 4, 2, 6`. Digit 0 comes first with `170` then `90` (in input order), then digit 2 with `802` then `2`, and so on. The result is **not** sorted as a whole: only the ones digits are in order. For the tens pass, `75` stays after `170` because it came later in the input.
- **Hints:**
  - **Hint 1:** This is Problem 25 with the key replaced by a digit, and `maxKey = 9`.
  - **Hint 2:** A key function that returns the digit of a number is enough for the stable walk.
  - **Hint 3:** `digit(x) = Math.floor(x / place) % 10`. Tally ten counters; prefix sums; for `index` from the last number down to 0: `counts[digit] -= 1`; `output[counts[digit]] = numbers[index]`.
- **Starter code:**

  ```js
  function sortByDigit(numbers, place) {
    // TODO: one stable counting pass keyed by the digit at place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: LSD Radix Sort

- **Difficulty:** Intermediate
- **Concepts:** LSD radix sort, one stable pass per digit, number of passes, invariant
- **Problem description:** Sort big whole numbers without comparing them and without a counter per number. Write `radixSortNumbers(numbers)` that returns a new array in ascending order by running one stable digit pass (Problem 30) for the ones, then the tens, then the hundreds, and so on, **least significant digit first**, until every digit of the largest number has had its pass. After the pass for place `p`, the list is sorted by the digits at place `p` and below. Do not change the input.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** A new sorted array.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  radixSortNumbers([31, 7, 22, 9, 40, 15])
  Output: [7, 9, 15, 22, 31, 40]
  Input:  radixSortNumbers([1000, 5, 999, 10])
  Output: [5, 10, 999, 1000]
  Input:  radixSortNumbers([])
  Output: []
  Input:  radixSortNumbers([0, 0])
  Output: [0, 0]
  ```

- **Explanation:** For the first example the ones pass gives `[40, 31, 22, 15, 7, 9]`. The stable tens pass then puts `7, 9` (tens digit 0) first, then `15`, `22`, `31` and `40`, each already in ones-digit order. The numbers `0, 0` have no digit above the ones place, so no pass is needed.
- **Hints:**
  - **Hint 1:** Why must the ones digit be handled **before** the tens digit? Think about which pass has the last word.
  - **Hint 2:** Write the stable pass as a helper (Problem 30). The number of passes is the number of digits of the biggest number.
  - **Hint 3:** `biggest` = the largest number; `current` = a copy of the input; `place = 1`. While `Math.floor(biggest / place) > 0`: `current` = one stable pass of `current` by the digit at `place`; `place *= 10`. Return `current`.
- **Starter code:**

  ```js
  function radixSortNumbers(numbers) {
    // TODO: stable pass by the ones digit, then the tens, ... until the biggest number's digits are done
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Radix Sort on Equal-Length Words

- **Difficulty:** Intermediate
- **Concepts:** letters as digits, last position first, 26 counters per pass
- **Problem description:** Words of the same length behave like numbers whose "digits" are letters: each position has 26 possible values. Write `radixSortEqualWords(words)` that returns a new array of the words in alphabetical order, using one stable counting pass per letter position, starting with the **last** position and moving to the first. The slot of a letter is its character code minus 97.
- **Input:** `words`, an array of lowercase words (letters `a` to `z`), all with the same length.
- **Output:** A new array in alphabetical order.
- **Constraints:** `0 <= words.length <= 1000`, `1 <= word length <= 20`.
- **Example:**

  ```text
  Input:  radixSortEqualWords(['tab', 'bat', 'cat', 'act', 'tac', 'abc'])
  Output: ['abc', 'act', 'bat', 'cat', 'tab', 'tac']
  Input:  radixSortEqualWords(['b', 'a'])
  Output: ['a', 'b']
  Input:  radixSortEqualWords([])
  Output: []
  ```

- **Explanation:** Sorting by the last letter gives `tab, tac, abc, bat, cat, act`. A stable pass by the middle letter gives `tab, tac, bat, cat, abc, act`. The final pass by the first letter gives `abc, act, bat, cat, tab, tac`. The first letter has the last word, and ties fall back on the passes before it.
- **Hints:**
  - **Hint 1:** Compare with Problem 31: the digit at a place becomes the letter at a position.
  - **Hint 2:** The loop over positions runs from `length - 1` down to `0`. `word.charCodeAt(position) - 97` is the key of a word.
  - **Hint 3:** If there are no words return `[]`. `current` = a copy. For `position` from `length - 1` down to 0: tally 26 counters by `charCodeAt(position) - 97`, build prefix sums, place from the last word to the first.
- **Starter code:**

  ```js
  function radixSortEqualWords(words) {
    // TODO: one stable pass per letter position, last position first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Fix the Wrong Starting Digit

- **Difficulty:** Intermediate
- **Concepts:** pass order, invariant of LSD radix sort, debugging
- **Problem description:** This radix sort uses a correct stable pass, but its answers are wrong: `radixSortFixed([21, 12, 22, 11])` returns `[11, 21, 12, 22]` instead of `[11, 12, 21, 22]`. The helper `digitPass` is correct and must stay as it is. Find the bug in `radixSortFixed` and fix it.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** A new array in ascending order.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  radixSortFixed([21, 12, 22, 11])
  Output: [11, 12, 21, 22]
  Input:  radixSortFixed([31, 7, 22, 9, 40, 15])
  Output: [7, 9, 15, 22, 31, 40]
  ```

- **Explanation:** The buggy loop starts with the tens digit and ends with the ones digit, so the **last** pass decides the order: the final list is sorted by the ones digit alone, and numbers with equal ones digits keep the tens order from the earlier pass. The correct order has the tens digit decide first, so the tens pass must be the last one.
- **Hints:**
  - **Hint 1:** Which pass has the last word on the order of two numbers?
  - **Hint 2:** The most important digit must be sorted **last**. In which direction should the loop over places run?
  - **Hint 3:** Keep the computation of `highestPlace`. Change the `for` loop so that `place` starts at 1 and is multiplied by 10 while it is at most `highestPlace`.
- **Starter code:**

  ```js
  function digitPass(numbers, place) {
    const counts = new Array(10).fill(0);
    for (const number of numbers) {
      counts[Math.floor(number / place) % 10] += 1;
    }
    for (let digit = 1; digit < 10; digit++) {
      counts[digit] += counts[digit - 1];
    }
    const output = new Array(numbers.length);
    for (let index = numbers.length - 1; index >= 0; index--) {
      const digit = Math.floor(numbers[index] / place) % 10;
      counts[digit] -= 1;
      output[counts[digit]] = numbers[index];
    }
    return output;
  }

  function radixSortFixed(numbers) {
    let biggest = 0;
    for (const number of numbers) {
      if (number > biggest) {
        biggest = number;
      }
    }
    let highestPlace = 1;
    while (highestPlace * 10 <= biggest) {
      highestPlace *= 10;
    }
    let current = numbers;
    for (let place = highestPlace; place >= 1; place /= 10) { // TODO: the passes run in the wrong order
      current = digitPass(current, place);
    }
    return current;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Radix in Any Base

- **Difficulty:** Intermediate
- **Concepts:** radix (base), passes against counters per pass, `Math.floor(x / place) % base`
- **Problem description:** Base 10 is a choice, not a rule. In base `b` a digit has `b` values, so a pass needs `b` counters, and a number below `b^d` has at most `d` digits. Write `radixSortInBase(numbers, base)` that returns an object `{ sorted, passes }`: the numbers in ascending order, and how many passes were run. The digit at `place` is `Math.floor(number / place) % base`, and `place` is multiplied by `base` after every pass. A non-empty array always makes at least one pass; an empty array makes none.
- **Input:** `numbers`, an array of non-negative whole numbers; `base`, a whole number from 2 to 1000.
- **Output:** `{ sorted, passes }` with `sorted` a new array.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  radixSortInBase([170, 45, 75, 90, 802, 24, 2, 66], 10)
  Output: { sorted: [2, 24, 45, 66, 75, 90, 170, 802], passes: 3 }
  Input:  radixSortInBase([170, 45, 75, 90, 802, 24, 2, 66], 256)
  Output: { sorted: [2, 24, 45, 66, 75, 90, 170, 802], passes: 2 }
  Input:  radixSortInBase([170, 45, 75, 90, 802, 24, 2, 66], 2)
  Output: { sorted: [2, 24, 45, 66, 75, 90, 170, 802], passes: 10 }
  Input:  radixSortInBase([], 10)
  Output: { sorted: [], passes: 0 }
  ```

- **Explanation:** The biggest number, 802, has 3 digits in base 10, 2 digits in base 256 (`3 × 256 + 34`) and 10 digits in base 2. A bigger base means fewer passes but more counters in each pass: the work per pass is about `n + base`.
- **Hints:**
  - **Hint 1:** Problem 31 is the case `base = 10`. Which numbers in it depend on the base?
  - **Hint 2:** Three things change: the number of counters, the digit formula and the factor that grows `place`.
  - **Hint 3:** Empty input: return `{ sorted: [], passes: 0 }`. `passes = 0`, `place = 1`. Repeat: one stable pass with `base` counters; `passes += 1`; `place *= base`; until `Math.floor(biggest / place)` is 0.
- **Starter code:**

  ```js
  function radixSortInBase(numbers, base) {
    // TODO: stable passes with base counters, counting how many passes were needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Negatives Before Radix

- **Difficulty:** Intermediate
- **Concepts:** shifting by the smallest value, radix on shifted numbers, undoing the shift
- **Problem description:** Radix sort reads digits, and the digits of a negative number are not what you want. Counting sort with an offset would work for `[-5, 3]` but not for `[-500000000, 500000000]`, whose range needs a billion counters. Write `radixSortWithNegatives(numbers)` that returns a new sorted array of whole numbers of any sign: subtract the smallest number from every number (all values become 0 or more), radix sort the shifted numbers, then add the smallest number back.
- **Input:** `numbers`, an array of whole numbers (negative, zero or positive).
- **Output:** A new array in ascending order.
- **Constraints:** `0 <= numbers.length <= 1000`, each number between `-1000000000` and `1000000000`.
- **Example:**

  ```text
  Input:  radixSortWithNegatives([4, -7, 12, -3])
  Output: [-7, -3, 4, 12]
  Input:  radixSortWithNegatives([-500000000, 500000000, 3])
  Output: [-500000000, 3, 500000000]
  Input:  radixSortWithNegatives([])
  Output: []
  ```

- **Explanation:** In the first example the smallest number is `-7`, so the shifted numbers are `[11, 0, 19, 4]`. Radix sort puts them in the order `0, 4, 11, 19`, and adding `-7` back gives `-7, -3, 4, 12`. Shifting does not change the order of any two numbers.
- **Hints:**
  - **Hint 1:** What do you subtract from every number so that the smallest becomes 0?
  - **Hint 2:** A shift by the same amount keeps the order, so you can sort the shifted numbers and shift back afterwards.
  - **Hint 3:** Empty input returns `[]`. `low` = the smallest number. `shifted` = each number minus `low`. Radix sort `shifted` (passes per digit, ones first). Return each sorted value plus `low`.
- **Starter code:**

  ```js
  function radixSortWithNegatives(numbers) {
    // TODO: shift by the smallest number, radix sort, shift back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Group Letters by How Often

- **Difficulty:** Intermediate
- **Concepts:** tally of letters, buckets indexed by count, alphabet order inside a bucket
- **Problem description:** Counting sort can be applied to the **counts** themselves. After tallying the letters of a text, every count is a whole number from 1 to the text length, so it can be used as a bucket number. Write `lettersByCount(text)` that returns an array of `text.length + 1` buckets: bucket `c` is an array of the letters that occur **exactly `c` times**, in alphabetical order. Bucket 0 is always empty. Fill the buckets while walking the alphabet from `a` to `z`, so no comparison is needed for the order.
- **Input:** `text`, a string of lowercase letters `a` to `z`.
- **Output:** An array of `text.length + 1` arrays of single-letter strings.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  lettersByCount('banana')
  Output: [[], ['b'], ['n'], ['a'], [], [], []]
  Input:  lettersByCount('aab')
  Output: [[], ['b'], ['a'], []]
  Input:  lettersByCount('')
  Output: [[]]
  ```

- **Explanation:** In `banana`, `a` occurs 3 times, `n` twice and `b` once, so `a` goes into bucket 3, `n` into bucket 2 and `b` into bucket 1. The text has 6 characters, so there are 7 buckets (0 to 6), and the buckets 4, 5 and 6 stay empty.
- **Hints:**
  - **Hint 1:** First tally the 26 letters, as in Problem 08. What is the biggest count a letter can have?
  - **Hint 2:** Make one empty array per possible count, then visit the letters in alphabet order and put each letter into the bucket of its own count.
  - **Hint 3:** `letterCounts = 26 zeros`; tally by `charCodeAt - 97`. `groups = text.length + 1` empty arrays. For `slot` from 0 to 25: if `letterCounts[slot] > 0`, push `String.fromCharCode(97 + slot)` into `groups[letterCounts[slot]]`.
- **Starter code:**

  ```js
  function lettersByCount(text) {
    // TODO: tally the letters, then put each letter into the bucket of its count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Frequency Then Value

- **Difficulty:** Intermediate
- **Concepts:** two-level order, two stable passes, least important key first
- **Problem description:** Sort numbers so that the number that occurs **most often** comes first, with all its copies together. If two numbers occur equally often, the **smaller** number comes first. Write `sortByFrequencyThenValue(numbers, maxValue)` using two stable counting passes: first a pass keyed by the number itself (the secondary key), then a pass keyed by `total - frequency` (the primary key; the most frequent number gets the smallest key). Radix sort relies on the same trick: the most important key goes last.
- **Input:** `numbers`, whole numbers between `0` and `maxValue`; `maxValue`, a whole number.
- **Output:** A new array of the same numbers.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= maxValue <= 1000`.
- **Example:**

  ```text
  Input:  sortByFrequencyThenValue([4, 6, 2, 6, 4, 4, 1], 6)
  Output: [4, 4, 4, 6, 6, 1, 2]
  Input:  sortByFrequencyThenValue([3, 1, 2], 3)
  Output: [1, 2, 3]
  Input:  sortByFrequencyThenValue([], 5)
  Output: []
  ```

- **Explanation:** `4` occurs three times, `6` twice, and `1` and `2` once each. The most frequent come first. The numbers 1 and 2 are tied, so the smaller, 1, comes first. In the second example every number occurs once, so only the value matters.
- **Hints:**
  - **Hint 1:** Which key has the last word in the final order? Sort by it last.
  - **Hint 2:** After the first pass the numbers are sorted by value. A **stable** pass by frequency then keeps equal frequencies in value order.
  - **Hint 3:** `frequency[value]` from a tally. Pass 1: stable sort by `value` (counters `0..maxValue`). Pass 2: stable sort of that result by `total - frequency[value]` (counters `0..total`), where `total = numbers.length`.
- **Starter code:**

  ```js
  function sortByFrequencyThenValue(numbers, maxValue) {
    // TODO: stable pass by value, then stable pass by (total - frequency)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Bucket Sort for Fractions

- **Difficulty:** Intermediate
- **Concepts:** scatter into buckets, insertion sort inside a bucket, joining buckets
- **Problem description:** Fractions such as `0.42` have no counter slot, but they can be spread over equal slices of the range. Write `bucketSortFractions(values, bucketCount)` that returns a new sorted array of numbers in `[0, 1)`. **Scatter** each value into the bucket `Math.floor(value * bucketCount)`, sort each (short) bucket by hand with insertion sort, and join the buckets from the first to the last. No value is compared with a value of another bucket.
- **Input:** `values`, an array of numbers with `0 <= value < 1`; `bucketCount`, a whole number from 1 up.
- **Output:** A new array in ascending order.
- **Constraints:** `0 <= values.length <= 1000`, `1 <= bucketCount <= 1000`.
- **Example:**

  ```text
  Input:  bucketSortFractions([0.42, 0.07, 0.99, 0.5, 0.45, 0.01], 4)
  Output: [0.01, 0.07, 0.42, 0.45, 0.5, 0.99]
  Input:  bucketSortFractions([0.3, 0.3, 0.1], 1)
  Output: [0.1, 0.3, 0.3]
  Input:  bucketSortFractions([], 5)
  Output: []
  ```

- **Explanation:** With 4 buckets, `0.07` and `0.01` fall in bucket 0, `0.42` and `0.45` in bucket 1, `0.5` in bucket 2 and `0.99` in bucket 3. Each bucket is sorted by hand (bucket 0 becomes `0.01, 0.07`), then the buckets are joined. With one bucket the whole job is left to insertion sort.
- **Hints:**
  - **Hint 1:** Which bucket does `0.99` belong to when there are 4 buckets? It must never go past the last one.
  - **Hint 2:** Everything in bucket 1 is smaller than everything in bucket 2, so sorting inside buckets and joining them in order is enough.
  - **Hint 3:** `buckets = bucketCount empty arrays`. Scatter: `buckets[Math.floor(value * bucketCount)].push(value)`. For each bucket in order: insertion sort it (shift larger items right, drop the value into its place), then push its values onto the result.
- **Starter code:**

  ```js
  function bucketSortFractions(values, bucketCount) {
    // TODO: scatter into buckets, insertion sort each bucket, join the buckets in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Fullest Bucket

- **Difficulty:** Intermediate
- **Concepts:** bucket index for any range, the top boundary, tie rule, spread of data
- **Problem description:** Bucket sort is fast only when the values are spread evenly. To see the spread, write `fullestBucket(values, low, high, bucketCount)`. The range from `low` to `high` is cut into `bucketCount` slices of equal width, and the bucket of a value is `Math.floor((value - low) * bucketCount / (high - low))`. The value `high` itself would give `bucketCount`, which does not exist, so it belongs to the **last** bucket. Return the index of the bucket holding the most values (the smallest index if several are tied), or `-1` when there are no values.
- **Input:** `values`, numbers between `low` and `high` (both included); `low` and `high`, numbers with `low < high`; `bucketCount`, a whole number from 1 up.
- **Output:** A bucket index from `0` to `bucketCount - 1`, or `-1`.
- **Constraints:** `0 <= values.length <= 1000`, `1 <= bucketCount <= 1000`.
- **Example:**

  ```text
  Input:  fullestBucket([12, 18, 15, 3, 14, 19], 0, 20, 4)
  Output: 3
  Input:  fullestBucket([1, 2, 3, 9, 10], 0, 10, 5)
  Output: 1
  Input:  fullestBucket([10, 10], 0, 10, 5)
  Output: 4
  Input:  fullestBucket([], 0, 10, 5)
  Output: -1
  ```

- **Explanation:** In the first example the buckets are 5 wide: `12` and `14` are in bucket 2, `18`, `15` and `19` in bucket 3, `3` in bucket 0. In the second, buckets 1 (`2`, `3`) and 4 (`9`, `10`) both hold two values, and the smaller index wins. The value `10` equals `high`, so it goes to bucket 4.
- **Hints:**
  - **Hint 1:** First write down the bucket of each value by hand, then count per bucket.
  - **Hint 2:** Multiply before dividing, so that `15 * 4 / 20` is exactly 3. Use a counter array with one slot per bucket.
  - **Hint 3:** Empty input: return `-1`. For each value: `index = Math.floor((value - low) * bucketCount / (high - low))`; if `index === bucketCount`, make it `bucketCount - 1`; add 1 to that counter. Then find the biggest counter, keeping the first one that reaches it.
- **Starter code:**

  ```js
  function fullestBucket(values, low, high, bucketCount) {
    // TODO: count the values per bucket (the top value goes in the last bucket), return the fullest index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Relative Order Sort

- **Difficulty:** Intermediate
- **Concepts:** a given order as the key, counters reused and cleared, leftovers in ascending order
- **Problem description:** A shop shows its best sellers in a fixed order and all other products afterwards in ascending order. Write `relativeOrderSort(numbers, template)` that returns a new array in which the numbers that appear in `template` come first, **in the order of the template** (each one repeated as often as it occurs in `numbers`), followed by every remaining number in ascending order. Use counters indexed by value. A template value that does not occur in `numbers` adds nothing.
- **Input:** `numbers`, whole numbers from 0 to 1000; `template`, an array of **distinct** whole numbers from 0 to 1000.
- **Output:** A new array with the same numbers as `numbers`.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= template.length <= 1001`.
- **Example:**

  ```text
  Input:  relativeOrderSort([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6])
  Output: [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
  Input:  relativeOrderSort([5, 1, 5], [])
  Output: [1, 5, 5]
  Input:  relativeOrderSort([4, 4], [9, 4])
  Output: [4, 4]
  ```

- **Explanation:** The template says `2` first: all three 2s. Then `1`, `4`, then both 3s, then `9` and `6`. The numbers `7` and `19` are not in the template, so they follow in ascending order. With an empty template the result is simply ascending. The template value `9` does not occur in the third example.
- **Hints:**
  - **Hint 1:** Tally the numbers first. The template tells you in which order to read some of the counters.
  - **Hint 2:** After you have written a template value, set its counter to 0, so that the final ascending walk does not write it again.
  - **Hint 3:** `counts = 1001 zeros`; tally. For each `value` of `template`: push `value` `counts[value]` times, then set `counts[value] = 0`. Then for `value` from 0 to 1000: push `value` `counts[value]` times.
- **Starter code:**

  ```js
  function relativeOrderSort(numbers, template) {
    // TODO: write the template values first (clearing their counters), then the rest ascending
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Radix Sort for Words of Any Length

- **Difficulty:** Medium
- **Concepts:** radix sort on text, a "nothing" digit, last position first, 27 counters
- **Problem description:** Problem 32 sorted words of equal length. Real word lists mix short and long words, and in dictionary order `'ba'` comes before `'bat'`: a word that ends early comes before any longer word that starts the same way. Write `radixSortWords(words)` that returns a new array in dictionary order using one stable pass per letter position, **starting at the last position of the longest word** and moving left. In a pass, a word too short to have a letter at that position gets the digit 0 ("nothing"), and the letters `a` to `z` get 1 to 26, so 27 counters are enough. Do not change the input.
- **Input:** `words`, an array of strings of lowercase letters `a` to `z` (an empty string is allowed).
- **Output:** A new array in dictionary order.
- **Constraints:** `0 <= words.length <= 1000`, each word has at most 20 letters.
- **Example:**

  ```text
  Input:  radixSortWords(['bat', 'ba', 'apple', 'a', 'b'])
  Output: ['a', 'apple', 'b', 'ba', 'bat']
  Input:  radixSortWords(['dog', 'do', 'door', 'd'])
  Output: ['d', 'do', 'dog', 'door']
  Input:  radixSortWords([])
  Output: []
  ```

- **Explanation:** At position 1, `'a'` has "nothing" (digit 0) and `'apple'` has `p` (digit 16), so `'a'` ends up ahead of `'apple'`. In the same way `'b'` comes before `'ba'`, and `'ba'` before `'bat'`. The last pass, for position 0, groups the words by first letter and keeps the earlier order inside each group.
- **Hints:**
  - **Hint 1:** In Problem 32 every word had a letter at every position. What goes wrong when you read position 3 of the word `'ba'`?
  - **Hint 2:** Give "no letter" its own digit, smaller than the digit of `a`, so a short word sorts before every longer word that shares its start.
  - **Hint 3:** `longest` = the length of the longest word. For `position` from `longest - 1` down to 0: the digit of a word is 0 when `position >= word.length`, otherwise `word.charCodeAt(position) - 96`. Run one stable pass (tally, prefix sums, walk right to left) on those digits with 27 counters.
- **Starter code:**

  ```js
  function radixSortWords(words) {
    // TODO: one stable pass per position, last position of the longest word first, digit 0 for "no letter"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Linear Sort up to n Squared

- **Difficulty:** Medium
- **Concepts:** choosing the base, two passes in base `n`, `% n` and `Math.floor(x / n)`
- **Problem description:** Problem 34 showed that a bigger base means fewer passes. Choose the base cleverly: with `n` numbers, each from `0` to `n * n - 1`, base `n` turns every number into **exactly two digits**: `low = number % n` and `high = Math.floor(number / n)`, both from 0 to `n - 1`. Write `sortUpToNSquared(numbers)` that returns a new sorted array using exactly two stable counting passes with `n` counters each: first by `low`, then by `high`. The cost is O(n), although the numbers can be as large as a million when `n` is 1000.
- **Input:** `numbers`, an array of `n` whole numbers, each with `0 <= number < n * n`.
- **Output:** A new array in ascending order.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  sortUpToNSquared([15, 3, 8, 0, 12, 7])
  Output: [0, 3, 7, 8, 12, 15]
  Input:  sortUpToNSquared([8, 0, 3, 8])
  Output: [0, 3, 8, 8]
  Input:  sortUpToNSquared([0])
  Output: [0]
  Input:  sortUpToNSquared([])
  Output: []
  ```

- **Explanation:** Six numbers means base 6 and numbers below 36. `15` is `2 × 6 + 3`: high digit 2, low digit 3. The low digits of the list are `3, 3, 2, 0, 0, 1`, and a stable pass by them gives `[0, 12, 7, 8, 15, 3]`. The high digits of that list are `0, 2, 1, 1, 2, 0`, and a second stable pass gives the sorted list.
- **Hints:**
  - **Hint 1:** In base 6, what are the two digits of 15? What is the biggest value each digit can have?
  - **Hint 2:** It is the same stable pass twice. Only the way of reading the digit changes, and both digits fit in `n` counters.
  - **Hint 3:** `base = numbers.length`; if it is 0, return `[]`. Pass 1: stable pass keyed by `number % base`. Pass 2: stable pass of the result keyed by `Math.floor(number / base)`. Each pass has `base` counters.
- **Starter code:**

  ```js
  function sortUpToNSquared(numbers) {
    // TODO: two stable passes in base numbers.length: the low digit first, then the high digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Sort a Permutation in Place

- **Difficulty:** Medium
- **Concepts:** a value as its own index, swapping into place, no counter array, counting swaps
- **Problem description:** When an array holds exactly the numbers `1, 2, ..., n` in some order (a **permutation**), the sorted array is known in advance: the value `v` belongs at index `v - 1`. The array can then be its own table, with no counters. Write `sortPermutationInPlace(numbers)` that sorts the array **in place** (the same array object, no second array) and returns how many swaps it made. For each index, while the value there is not `index + 1`, swap it into its own slot `value - 1`. Every swap puts one value in its final place for good.
- **Input:** `numbers`, an array that holds each of `1` to `n` exactly once. Valid input is promised: a repeated or missing value would make the loop run forever.
- **Output:** The number of swaps. The array itself is changed.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  list = [3, 1, 4, 2]; sortPermutationInPlace(list)
  Output: 3   (list is now [1, 2, 3, 4])
  Input:  list = [5, 4, 3, 2, 1]; sortPermutationInPlace(list)
  Output: 2   (list is now [1, 2, 3, 4, 5])
  Input:  list = [1, 2, 3]; sortPermutationInPlace(list)
  Output: 0   (list is unchanged)
  ```

- **Explanation:** In `[3, 1, 4, 2]` the 3 at index 0 belongs at index 2, so swap them: `[4, 1, 3, 2]`. Now the 4 sits at index 0 and belongs at index 3: `[2, 1, 3, 4]`. The 2 belongs at index 1: `[1, 2, 3, 4]`. That is three swaps, and the other indexes were right already.
- **Hints:**
  - **Hint 1:** In a sorted list of `1` to `n`, at which index must the value 3 end up?
  - **Hint 2:** After a swap, a different value sits at the index you were working on. Stay on that index until it holds the correct value.
  - **Hint 3:** `swaps = 0`. For each `index`: while `numbers[index] !== index + 1`: `target = numbers[index] - 1`; swap `numbers[index]` with `numbers[target]`; `swaps += 1`. Return `swaps`.
- **Starter code:**

  ```js
  function sortPermutationInPlace(numbers) {
    // TODO: swap each value into slot value - 1 until the index holds index + 1; return the swap count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Maximum Gap by Buckets

- **Difficulty:** Medium
- **Concepts:** pigeonhole argument, smallest and largest per bucket, comparing neighbouring non-empty buckets
- **Problem description:** The **maximum gap** of an array is the biggest difference between two neighbours of the sorted array. Sorting finds it in `n log n`; buckets find it in O(n). With `n` numbers from `low` to `high` there are `n - 1` gaps that add up to `high - low`, so the biggest gap is at least `bucketSize = Math.max(1, Math.floor((high - low) / (n - 1)))`. Cut the range into buckets of that width (bucket of a number: `Math.floor((number - low) / bucketSize)`) and remember only the smallest and largest number of each bucket. Write `maximumGap(numbers)` that returns the maximum gap, or 0 when there are fewer than two numbers. Do not sort.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** The maximum gap.
- **Constraints:** `0 <= numbers.length <= 1000`, each number at most `1000000000`.
- **Example:**

  ```text
  Input:  maximumGap([3, 6, 9, 1])
  Output: 3
  Input:  maximumGap([100, 3, 2, 3, 40, 50])
  Output: 50
  Input:  maximumGap([5, 5, 5])
  Output: 0
  Input:  maximumGap([10])
  Output: 0
  ```

- **Explanation:** Sorted, the first array is `1, 3, 6, 9` with gaps 2, 3, 3. Here `n = 4`, `low = 1`, `high = 9`, so `bucketSize = Math.floor(8 / 3) = 2`. The numbers land in buckets 1 (`3`), 2 (`6`), 4 (`9`) and 0 (`1`); bucket 3 is empty. Two numbers inside one bucket differ by less than `bucketSize`, so the biggest gap is never inside a bucket: it is the distance from the largest number of one non-empty bucket to the smallest number of the next.
- **Hints:**
  - **Hint 1:** Why can two numbers in the same bucket never form the biggest gap?
  - **Hint 2:** Keep two arrays, `bucketMin` and `bucketMax`, with `null` for an empty bucket. Then scan the buckets from left to right, remembering the largest number of the last non-empty bucket.
  - **Hint 3:** If there are fewer than 2 numbers, return 0. Find `low` and `high`; `bucketSize` as above; `bucketCount = Math.floor((high - low) / bucketSize) + 1`. Scatter: update the min and max of each number's bucket. Then `previousMax = low`; for each non-empty bucket: `biggestGap = max(biggestGap, bucketMin - previousMax)`, then `previousMax = bucketMax`.
- **Starter code:**

  ```js
  function maximumGap(numbers) {
    // TODO: scatter into buckets keeping each bucket's min and max, then compare neighbouring non-empty buckets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: H-Index by Counting

- **Difficulty:** Medium
- **Concepts:** capping values, counters sized by the number of items, walking down with a running total
- **Problem description:** A researcher's **h-index** is the largest `h` such that at least `h` of her papers have at least `h` citations each. The binary search topic computed it on a sorted list; here the list is unsorted and counting does the job in O(n). No paper can help an `h` larger than the number of papers `n`, so first **cap** every citation count at `n`: a paper with a billion citations then needs no billion counters. Write `hIndexByCounting(citations)` that tallies the capped counts in `n + 1` counters, then walks `h` from `n` down to 1 keeping a running total of the papers with at least `h` citations, and returns the first `h` whose total is at least `h` (or 0).
- **Input:** `citations`, an array of non-negative whole numbers (unsorted).
- **Output:** The h-index, from `0` to `citations.length`.
- **Constraints:** `0 <= citations.length <= 100000`, each count at most `1000000000`.
- **Example:**

  ```text
  Input:  hIndexByCounting([3, 0, 6, 1, 5])
  Output: 3
  Input:  hIndexByCounting([1, 3, 1])
  Output: 1
  Input:  hIndexByCounting([100])
  Output: 1
  Input:  hIndexByCounting([0, 0])
  Output: 0
  ```

- **Explanation:** There are 5 papers, so the counts are capped at 5: `3, 0, 5, 1, 5`. The counters are `[1, 1, 0, 1, 0, 2]`. From the top: `h = 5` has 2 papers (not enough), `h = 4` still 2, `h = 3` has 3 papers, which is at least 3, so the answer is 3. Capping the 6 to 5 changes nothing, because only "at least `h`" for `h <= 5` matters.
- **Hints:**
  - **Hint 1:** Why can the answer never be larger than the number of papers? What does that say about a paper with a million citations?
  - **Hint 2:** Problem 27 walked the counters upwards. Here walk downwards, so that the running total means "papers with at least this many citations".
  - **Hint 3:** `n = citations.length`; `counts` = `n + 1` zeros. For each count `c`: `counts[Math.min(c, n)] += 1`. `total = 0`. For `h` from `n` down to 1: `total += counts[h]`; if `total >= h`, return `h`. After the loop return 0.
- **Starter code:**

  ```js
  function hIndexByCounting(citations) {
    // TODO: cap each count at the number of papers, tally, then walk h from n down to 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Live Score Board

- **Difficulty:** Medium
- **Concepts:** a class that keeps a counter array, O(1) updates, walking down for the k-th best, `RangeError`
- **Problem description:** A game records finished scores from `0` to `maxScore` while players keep arriving, and the board must answer questions at any moment. Keep the tally in a counter array inside a class, so no list of scores and no sorting is needed. Write `class ScoreBoard` with `constructor(maxScore)`; `add(score)`, which records one finished game and throws a `RangeError` when the score is not a whole number from 0 to `maxScore` (a bad slot would otherwise give `NaN` or a stray property); `kthBest(rank)`, the score at position `rank` when all scores are listed best first (repeats count, rank 1 is the best), or `-1` when `rank` is below 1 or above the number of scores added; and `countAtLeast(score)`, how many recorded scores are at least `score`.
- **Input:** `maxScore`, a whole number; then the calls above.
- **Output:** `add` returns nothing; the other two return whole numbers.
- **Constraints:** `0 <= maxScore <= 100000`.
- **Example:**

  ```text
  board = new ScoreBoard(100); board.add(70); board.add(95); board.add(70); board.add(88)
  Input:  board.kthBest(3)       Output: 70
  Input:  board.kthBest(5)       Output: -1
  Input:  board.countAtLeast(80) Output: 2
  Input:  board.add(101)         Output: throws RangeError
  ```

- **Explanation:** Listed best first, the scores are `95, 88, 70, 70`, so the 3rd best is 70 and a 5th does not exist. Two scores (95 and 88) are at least 80. A score of 101 has no counter, so it is refused.
- **Hints:**
  - **Hint 1:** What must the object remember between calls? A counter array, and how many scores were added.
  - **Hint 2:** `kthBest` is Problem 27 upside down: start at the highest slot and add counters to a running total until it reaches `rank`.
  - **Hint 3:** Constructor: `counts` = `maxScore + 1` zeros, `total = 0`. `add`: if the score is not a whole number or is outside the range, throw a `RangeError`; else `counts[score] += 1`, `total += 1`. `kthBest`: return `-1` for a bad rank; `seen = 0`; for `score` from `maxScore` down to 0: `seen += counts[score]`; return `score` once `seen >= rank`. `countAtLeast`: add `counts[slot]` for `slot` from `Math.max(score, 0)` to `maxScore`.
- **Starter code:**

  ```js
  class ScoreBoard {
    constructor(maxScore) {
      // TODO: create the counters and remember the total
    }

    add(score) {
      // TODO: refuse scores outside 0..maxScore with a RangeError, otherwise count the score
    }

    kthBest(rank) {
      // TODO: walk the counters from the top score down until the running total reaches rank
    }

    countAtLeast(score) {
      // TODO: add up the counters from score up to maxScore
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Sort IPv4 Addresses

- **Difficulty:** Medium
- **Concepts:** numeric keys cut out of text, four stable passes, base 256, last part first
- **Problem description:** An IPv4 address such as `'192.168.1.10'` is four whole numbers from 0 to 255 joined by dots. Sorted as plain text, `'192.168.1.10'` comes before `'192.168.1.2'`, because the character `'1'` is smaller than `'2'`; as addresses, it must come after. Think of an address as a four-digit number whose digits are in base 256. Write `sortIpAddresses(addresses)` that returns a new array of the same strings, ordered by the first part, then the second, the third and the fourth, using four stable passes with 256 counters each: last part first, first part last. Equal addresses stay together. Cut a string into parts with `split('.')` and turn each part into a number with `Number`.
- **Input:** `addresses`, an array of valid IPv4 strings (four parts from 0 to 255, no leading zeros).
- **Output:** A new array in numeric address order.
- **Constraints:** `0 <= addresses.length <= 1000`.
- **Example:**

  ```text
  Input:  sortIpAddresses(['10.0.0.9', '10.0.0.10', '9.255.0.1', '10.0.0.2'])
  Output: ['9.255.0.1', '10.0.0.2', '10.0.0.9', '10.0.0.10']
  Input:  sortIpAddresses(['192.168.1.20', '192.168.1.3', '192.168.1.20'])
  Output: ['192.168.1.3', '192.168.1.20', '192.168.1.20']
  Input:  sortIpAddresses([])
  Output: []
  ```

- **Explanation:** `9.255.0.1` comes first because its first part, 9, is below 10, even though the text `'9'` sorts after `'1'`. The three `10.0.0.x` addresses differ only in the last part, and 2, 9, 10 is the numeric order.
- **Hints:**
  - **Hint 1:** Which part of an address matters most when two addresses are compared, and which part should therefore get the last pass?
  - **Hint 2:** Cut every address into its four numbers once, keep each address together with its numbers, and run one stable pass per part with counters `0` to `255`.
  - **Hint 3:** For each address keep `{ text, parts }`, where `parts` are the four numbers. For `position` from 3 down to 0: stable pass of the list keyed by `parts[position]` (tally, prefix sums, walk right to left). At the end return the `text` of each entry in order.
- **Starter code:**

  ```js
  function sortIpAddresses(addresses) {
    // TODO: split each address into numbers, then four stable passes (last part first) with 256 counters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Radix Exchange Sort

- **Difficulty:** Medium
- **Concepts:** most significant bit first, partition by one bit, sorting in place, recursion on both halves
- **Problem description:** LSD radix sort needs an output array in every pass. The binary **most-significant-bit-first** version, called **radix exchange sort**, works in place. It looks at one bit at a time from the top: partition the range so that numbers whose current bit is 0 come first and those with bit 1 after, then sort each part by the next lower bit. Write `radixExchangeSort(numbers, bits)` that sorts the array in place and returns the same array. All numbers are below `2 ** bits`. The bit with value `place` of a number is `Math.floor(number / place) % 2`; start with `place = 2 ** (bits - 1)` and halve it at each deeper level. Partition with two pointers; no two numbers are ever compared. Stop when a range has fewer than two numbers or `place` is below 1.
- **Input:** `numbers`, whole numbers with `0 <= number < 2 ** bits`; `bits`, a whole number from 1 to 30.
- **Output:** The same array, now ascending.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  radixExchangeSort([5, 3, 7, 0, 6, 1], 3)
  Output: [0, 1, 3, 5, 6, 7]
  Input:  radixExchangeSort([1, 0, 1, 0], 1)
  Output: [0, 0, 1, 1]
  Input:  radixExchangeSort([], 4)
  Output: []
  ```

- **Explanation:** With 3 bits the top bit has place 4. The numbers 5, 7 and 6 have it set; 3, 0 and 1 do not. After the first partition the array is `[1, 3, 0, 7, 6, 5]`: every number of the left part is below every number of the right part. Each part is then sorted by place 2, then place 1, which gives `[0, 1, 3, 5, 6, 7]`.
- **Hints:**
  - **Hint 1:** Write 5, 3 and 7 in three bits. Which bit decides whether a number is in the lower or the upper half of `0` to `7`?
  - **Hint 2:** Let `left` skip numbers whose bit is 0 and `right` skip numbers whose bit is 1. When `left` stands on a 1 and `right` on a 0, swap them.
  - **Hint 3:** `sortRange(low, high, place)`: return if `low >= high` or `place < 1`. `left = low`, `right = high`. While `left <= right`: if the bit of `numbers[left]` is 0, `left++`; else if the bit of `numbers[right]` is 1, `right--`; else swap them, `left++`, `right--`. Then `sortRange(low, left - 1, place / 2)` and `sortRange(left, high, place / 2)`. Start with `sortRange(0, numbers.length - 1, 2 ** (bits - 1))`.
- **Starter code:**

  ```js
  function radixExchangeSort(numbers, bits) {
    // TODO: partition the range by the top bit (0s left, 1s right), then recurse on both parts with the next bit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Which Strategy Is Cheaper

- **Difficulty:** Medium
- **Concepts:** three cost estimates, digits of the range, tie rule, a decision from numbers
- **Problem description:** Before sorting a big batch, a good engineer estimates the cost of each option. Write `cheapestSort(itemCount, low, high)` for `n = itemCount` whole numbers between `low` and `high`, and return the name of the cheapest of three estimates. **Counting** costs `n + k`, where `k = high - low + 1`. **Radix** (base 10, after shifting by `low`) costs `d × (n + 10)`, where `d` is the number of decimal digits of `high - low` (at least 1). **Comparison** costs `n × L`, where `L` is the smallest whole number with `2 ** L >= n` (0 when `n` is 1). Return `'counting'`, `'radix'` or `'comparison'`; on a tie prefer counting, then radix. Find `d` and `L` with small loops.
- **Input:** `itemCount`, a whole number from 1 up; `low` and `high`, whole numbers with `low <= high`.
- **Output:** One of the three strings.
- **Constraints:** `1 <= itemCount <= 10000000`, `0 <= high - low <= 1000000000`.
- **Example:**

  ```text
  Input:  cheapestSort(1000, 0, 100)
  Output: 'counting'
  Input:  cheapestSort(100000, 0, 1000000)
  Output: 'radix'
  Input:  cheapestSort(1000, 0, 1000000000)
  Output: 'comparison'
  Input:  cheapestSort(10, 0, 9)
  Output: 'counting'
  ```

- **Explanation:** First: counting `1000 + 101 = 1101`, radix `3 × 1010 = 3030`, comparison `1000 × 10 = 10000`. Second: counting costs `1100001`, radix `7 × 100010 = 700070`, comparison `100000 × 17 = 1700000`. Third: radix needs 10 passes, `10 × 1010 = 10100`, slightly **more** than comparison's `10000`, so radix does not always win. Fourth: counting and radix both cost 20, a tie, and counting is preferred.
- **Hints:**
  - **Hint 1:** Put each of the three costs into its own named variable before you compare anything.
  - **Hint 2:** To count the digits of a whole number, divide by 10 (rounding down) until nothing is left and count the divisions; zero still has one digit. For `L`, start at 1 and double until you reach `n`, counting the doublings.
  - **Hint 3:** `rangeSize = high - low + 1`. Compute `d` and `L` with the two loops. `counting = n + rangeSize`, `radix = d * (n + 10)`, `comparison = n * L`. If `counting` is at most both others, return `'counting'`; else if `radix <= comparison`, return `'radix'`; else `'comparison'`.
- **Starter code:**

  ```js
  function cheapestSort(itemCount, low, high) {
    // TODO: compute the digits d and the doublings L, the three costs, and return the cheapest name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Adaptive Number Sorter

- **Difficulty:** Medium
- **Concepts:** a class with state, choosing counting or radix from the range, offset and shift, usage statistics
- **Problem description:** Put the whole topic into one tool. Write `class AdaptiveSorter` with `sortNumbers(numbers)` and `stats()`. `sortNumbers` finds `low` and `high` and the range size `high - low + 1`, then picks the method **before** allocating anything: `'counting'` (counters with the offset `number - low`, then rebuild) when the range size is at most `2 * numbers.length`, otherwise `'radix'` (subtract `low` from every number, LSD passes in base 10, add `low` back). It returns `{ sorted, method }` with `sorted` a new array. An empty array returns `{ sorted: [], method: 'none' }` and is not counted. `stats()` returns `{ counting, radix }`: how many sorts used each method so far.
- **Input:** `numbers`, whole numbers of any sign with absolute value at most `1000000000`.
- **Output:** `sortNumbers` returns `{ sorted, method }`; `stats` returns `{ counting, radix }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  sorter = new AdaptiveSorter()
  Input:  sorter.sortNumbers([5, -2, 3, 5, 0])
  Output: { sorted: [-2, 0, 3, 5, 5], method: 'counting' }
  Input:  sorter.sortNumbers([1000000, -5, 42])
  Output: { sorted: [-5, 42, 1000000], method: 'radix' }
  Input:  sorter.sortNumbers([])
  Output: { sorted: [], method: 'none' }
  Input:  sorter.stats()
  Output: { counting: 1, radix: 1 }
  ```

- **Explanation:** The first call has 5 numbers and the range `-2` to `5`, size 8, which is at most 10: counting. The second has 3 numbers and a range of size 1000006: radix. The empty call is not counted, so `stats` shows one of each. On the border, `[0, 3]` has range size 4 (counting) and `[0, 4]` has size 5 (radix).
- **Hints:**
  - **Hint 1:** What must the object remember between calls? Two counters, one per method.
  - **Hint 2:** Write the two sorts as methods. Problem 7 gives the offset for counting and Problem 35 the shift for radix. Decide the method first, then call one of them.
  - **Hint 3:** `sortNumbers`: for an empty array return the `'none'` result. Find `low`, `high`; `rangeSize`; `method` is `'counting'` when `rangeSize <= 2 * numbers.length`, else `'radix'`; add 1 to that method's counter. Counting: `rangeSize` zeros, tally `number - low`, write `slot + low` that many times. Radix: shift by `low`, one stable digit pass per place (1, 10, ...) while `Math.floor(biggestShifted / place) > 0`, shift back.
- **Starter code:**

  ```js
  class AdaptiveSorter {
    constructor() {
      // TODO: remember how many times each method was used
    }

    sortNumbers(numbers) {
      // TODO: handle empty input, pick counting or radix from the range size, return { sorted, method }
    }

    stats() {
      // TODO: return { counting, radix }
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write counting sort for whole numbers from memory, with `maxValue + 1` counters, and trace it on a six-item array.
- [ ] I can sort negatives and shifted ranges with `value - low`, and compute the range size.
- [ ] I can write the stable version with prefix sums and a right-to-left walk, and repair the left-to-right bug.
- [ ] I can write LSD radix sort for numbers and words, and say why passes start at the least significant digit.
- [ ] I can write bucket sort for decimals and say when it becomes `O(n²)`.
- [ ] I can order items by frequency with buckets indexed by count.
- [ ] I can estimate `n + k` against `n log2 n` and choose a sort for given constraints.
- [ ] I solved at least 40 of the 50 problems without opening the hints.

## Solutions and Explanations

### Solution 01: Tally the Scores

```js
const assert = require('node:assert/strict');

function tallyScores(scores, maxScore) {
  const counts = new Array(maxScore + 1).fill(0);
  for (const score of scores) {
    counts[score] += 1;
  }
  return counts;
}

assert.deepEqual(tallyScores([2, 0, 2, 5], 5), [1, 0, 2, 0, 0, 1]);
assert.deepEqual(tallyScores([], 3), [0, 0, 0, 0]);
assert.deepEqual(tallyScores([4, 4, 4], 4), [0, 0, 0, 0, 3]); // additional test: the top score has its own counter
assert.deepEqual(tallyScores([0], 0), [1]);
console.log('Solution 01: all tests passed');
```

**Approach:** Every possible score gets its own counter, and a score is used as the slot number, so finding the counter needs no search and no comparison. `maxScore + 1` counters are needed because both `0` and `maxScore` are scores. `fill(0)` matters: an empty slot holds `undefined`, and `undefined + 1` is `NaN`.

**Dry run:** `scores = [2, 0, 2, 5]`, `maxScore = 5`.

| Step | score | `counts` afterwards |
|---|---|---|
| start | | 0 0 0 0 0 0 |
| 1 | 2 | 0 0 1 0 0 0 |
| 2 | 0 | 1 0 1 0 0 0 |
| 3 | 2 | 1 0 2 0 0 0 |
| 4 | 5 | 1 0 2 0 0 1 |

**Time complexity:** O(n + k), where `n` is `scores.length` and `k = maxScore + 1` (creating the counters costs `k`, the loop costs `n`).

**Space complexity:** O(k) auxiliary for the counters, which are also the returned result.

**Edge cases:** An empty `scores` leaves all counters at zero. `maxScore = 0` gives exactly one counter. A score equal to `maxScore` lands in the last slot.

**Additional test:** `tallyScores([4, 4, 4], 4)` is `[0, 0, 0, 0, 3]` (also asserted above).

### Solution 02: Rebuild From Counts

```js
const assert = require('node:assert/strict');

function rebuildFromCounts(counts) {
  const sorted = [];
  for (let value = 0; value < counts.length; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return sorted;
}

assert.deepEqual(rebuildFromCounts([1, 0, 2, 0, 0, 1]), [0, 2, 2, 5]);
assert.deepEqual(rebuildFromCounts([0, 0, 0]), []);
assert.deepEqual(rebuildFromCounts([3]), [0, 0, 0]);
assert.deepEqual(rebuildFromCounts([]), []);
assert.deepEqual(rebuildFromCounts([0, 2, 1]), [1, 1, 2]); // additional test: slot 0 can be empty
console.log('Solution 02: all tests passed');
```

**Approach:** The slots are visited from the smallest value to the largest, so whatever we write is automatically in ascending order. The outer loop picks a value, and the inner loop writes it as many times as its counter says. A counter of 0 makes the inner loop do nothing, so absent values leave no trace.

**Dry run:** `counts = [1, 0, 2, 0, 0, 1]`.

| `value` | `counts[value]` | Pushed | `sorted` afterwards |
|---|---|---|---|
| 0 | 1 | 0 | 0 |
| 1 | 0 | nothing | 0 |
| 2 | 2 | 2, 2 | 0 2 2 |
| 3, 4 | 0 | nothing | 0 2 2 |
| 5 | 1 | 5 | 0 2 2 5 |

**Time complexity:** O(k + m), where `k` is `counts.length` and `m` is the number of values written (the sum of the counters).

**Space complexity:** O(m) for the output; no other auxiliary memory.

**Edge cases:** All-zero counters or an empty array give `[]`. A single counter `[3]` writes the value 0 three times.

**Additional test:** `rebuildFromCounts([0, 2, 1])` is `[1, 1, 2]` (also asserted above).

### Solution 03: Counting Sort for Small Numbers

```js
const assert = require('node:assert/strict');

function countingSortSmall(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  const sorted = [];
  for (let value = 0; value <= maxValue; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return sorted;
}

const original = [3, 1, 3, 0];
assert.deepEqual(countingSortSmall(original, 3), [0, 1, 3, 3]);
assert.deepEqual(original, [3, 1, 3, 0]);
assert.deepEqual(countingSortSmall([], 4), []);
assert.deepEqual(countingSortSmall([2, 2, 2], 2), [2, 2, 2]);
assert.deepEqual(countingSortSmall([9, 0, 5, 5, 1], 9), [0, 1, 5, 5, 9]); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The tally records how many times each value occurs, and the rebuild writes the values out in slot order. No two numbers are ever compared, so the `n log n` limit of comparison sorts does not apply. The output is a fresh array, so the input stays untouched.

**Dry run:** `numbers = [3, 1, 3, 0]`, `maxValue = 3`.

| Phase | Step | `counts` | `sorted` |
|---|---|---|---|
| tally | start | 0 0 0 0 | |
| tally | 3, 1, 3, 0 read | 1 1 0 2 | |
| rebuild | value 0 | 1 1 0 2 | 0 |
| rebuild | value 1 | 1 1 0 2 | 0 1 |
| rebuild | value 2 | 1 1 0 2 | 0 1 |
| rebuild | value 3 | 1 1 0 2 | 0 1 3 3 |

**Time complexity:** O(n + k), where `n` is the number of items and `k = maxValue + 1`.

**Space complexity:** O(k) auxiliary for the counters, plus O(n) for the returned array.

**Edge cases:** An empty array returns `[]`. All-equal inputs fill one counter. The values `0` and `maxValue` both have counters.

**Additional test:** `countingSortSmall([9, 0, 5, 5, 1], 9)` is `[0, 1, 5, 5, 9]` (also asserted above).

### Solution 04: Highest Score First

```js
const assert = require('node:assert/strict');

function countingSortDescending(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  const sorted = [];
  for (let value = maxValue; value >= 0; value--) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return sorted;
}

assert.deepEqual(countingSortDescending([3, 1, 3, 0], 3), [3, 3, 1, 0]);
assert.deepEqual(countingSortDescending([], 5), []);
assert.deepEqual(countingSortDescending([4], 4), [4]);
assert.deepEqual(countingSortDescending([1, 8, 1, 5], 9), [8, 5, 1, 1]); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The tally is identical to the ascending version. Only the order of visiting the slots changes: starting at `maxValue` and going down puts the biggest values first. This is the benefit of a table indexed by value: either direction costs the same, and no comparison function is needed.

**Dry run:** `numbers = [3, 1, 3, 0]`, `maxValue = 3`, so `counts = [1, 1, 0, 2]`.

| `value` | `counts[value]` | Pushed | `sorted` afterwards |
|---|---|---|---|
| 3 | 2 | 3, 3 | 3 3 |
| 2 | 0 | nothing | 3 3 |
| 1 | 1 | 1 | 3 3 1 |
| 0 | 1 | 0 | 3 3 1 0 |

**Time complexity:** O(n + k), where `n` is the number of items and `k = maxValue + 1`.

**Space complexity:** O(k) auxiliary counters plus the O(n) output.

**Edge cases:** An empty array returns `[]`. A single value returns that value. When `maxValue` is 0 the loop runs once.

**Additional test:** `countingSortDescending([1, 8, 1, 5], 9)` is `[8, 5, 1, 1]` (also asserted above).

### Solution 05: Fix the Short Counts Array

```js
const assert = require('node:assert/strict');

function countingSortFixed(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0); // fixed: one counter for each of 0 .. maxValue
  for (const value of numbers) {
    counts[value] += 1;
  }
  const sorted = [];
  for (let value = 0; value < counts.length; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return sorted;
}

assert.deepEqual(countingSortFixed([2, 5, 1, 5], 5), [1, 2, 5, 5]);
assert.deepEqual(countingSortFixed([0, 0], 0), [0, 0]);
assert.deepEqual(countingSortFixed([], 7), []);
assert.deepEqual(countingSortFixed([3, 3, 0], 3), [0, 3, 3]); // additional test: the top value is kept
console.log('Solution 05: all tests passed');
```

**Approach:** The values `0, 1, ..., maxValue` are `maxValue + 1` different values, so `new Array(maxValue)` is one counter short. The missing slot makes `counts[maxValue] += 1` compute `undefined + 1`, which is `NaN`. The rebuild's `copy < NaN` is never true, so every `maxValue` vanishes without any error message. The only change is `maxValue + 1`.

**Dry run (buggy version, `[2, 5, 1, 5]`, `maxValue = 5`):**

| Step | Action | `counts` |
|---|---|---|
| start | five slots | 0 0 0 0 0 |
| tally 2, 1 | normal | 0 1 1 0 0 |
| tally 5 | no slot 5: `undefined + 1` | 0 1 1 0 0 NaN |
| rebuild | slot 5 has `NaN`, `copy < NaN` is false | `[1, 2]` |

With `maxValue + 1` counters the slot exists and the result is `[1, 2, 5, 5]`.

**Time complexity:** O(n + k), where `n` is `numbers.length` and `k = maxValue + 1`.

**Space complexity:** O(k) auxiliary counters plus the O(n) output.

**Edge cases:** `maxValue = 0` needs exactly one counter. An empty input returns `[]`.

**Additional test:** `countingSortFixed([3, 3, 0], 3)` is `[0, 3, 3]` (also asserted above).

### Solution 06: Size of the Range

```js
const assert = require('node:assert/strict');

function rangeOf(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
    if (number > high) {
      high = number;
    }
  }
  return { low, high, size: high - low + 1 };
}

assert.deepEqual(rangeOf([4, 9, 6]), { low: 4, high: 9, size: 6 });
assert.deepEqual(rangeOf([-3, -3]), { low: -3, high: -3, size: 1 });
assert.equal(rangeOf([]), null);
assert.deepEqual(rangeOf([-5, 2, -1]), { low: -5, high: 2, size: 8 }); // additional test: negatives
console.log('Solution 06: all tests passed');
```

**Approach:** One pass keeps the smallest and the largest value seen so far, starting from the first number. The range size is `high - low + 1`: the `+ 1` counts both ends, as a row of fence posts has one more post than gaps. These few comparisons are only for finding the range; the sorting itself will not compare numbers.

**Dry run:** `numbers = [4, 9, 6]`.

| Step | number | `low` | `high` |
|---|---|---|---|
| start | | 4 | 4 |
| 1 | 4 | 4 | 4 |
| 2 | 9 | 4 | 9 |
| 3 | 6 | 4 | 9 |

The size is `9 - 4 + 1 = 6`.

**Time complexity:** O(n), where `n` is the number of items.

**Space complexity:** O(1) auxiliary: two variables and the returned object.

**Edge cases:** An empty array returns `null`, because `numbers[0]` does not exist. One number gives a size of 1.

**Additional test:** `rangeOf([-5, 2, -1])` is `{ low: -5, high: 2, size: 8 }` (also asserted above).

### Solution 07: Sort With Negatives

```js
const assert = require('node:assert/strict');

function countingSortWithOffset(numbers) {
  if (numbers.length === 0) {
    return [];
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
    if (number > high) {
      high = number;
    }
  }
  const counts = new Array(high - low + 1).fill(0);
  for (const number of numbers) {
    counts[number - low] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < counts.length; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot + low);
    }
  }
  return sorted;
}

assert.deepEqual(countingSortWithOffset([3, -2, 0, -2]), [-2, -2, 0, 3]);
assert.deepEqual(countingSortWithOffset([]), []);
assert.deepEqual(countingSortWithOffset([7]), [7]);
assert.deepEqual(countingSortWithOffset([1995, 2001, 1995, 1999]), [1995, 1995, 1999, 2001]); // additional test: a high, shifted range
console.log('Solution 07: all tests passed');
```

**Approach:** Subtracting `low` moves the smallest value to slot 0, so no value ever needs a negative slot. On the way out we add `low` back. The counters depend on the **range size**, not on how large the numbers are: the years in the additional test need only 7 counters.

**Dry run:** `numbers = [3, -2, 0, -2]`, so `low = -2`, `high = 3`, 6 counters.

| Step | Action | `counts` |
|---|---|---|
| tally 3 | slot `3 - (-2) = 5` | 0 0 0 0 0 1 |
| tally -2 | slot 0 | 1 0 0 0 0 1 |
| tally 0 | slot 2 | 1 0 1 0 0 1 |
| tally -2 | slot 0 | 2 0 1 0 0 1 |
| rebuild | slots 0, 2, 5 give -2, -2, 0, 3 | |

**Time complexity:** O(n + k), where `n` is the number of items and `k = high - low + 1`.

**Space complexity:** O(k) auxiliary counters plus the O(n) output.

**Edge cases:** An empty array returns early (there is no `low`). A single value gives one counter. All-equal values use one counter.

**Additional test:** `countingSortWithOffset([1995, 2001, 1995, 1999])` is `[1995, 1995, 1999, 2001]` (also asserted above).

### Solution 08: Alphabet by Counting

```js
const assert = require('node:assert/strict');

function sortLowercaseLetters(text) {
  const codeOfA = 'a'.charCodeAt(0);
  const counts = new Array(26).fill(0);
  for (const letter of text) {
    counts[letter.charCodeAt(0) - codeOfA] += 1;
  }
  let sorted = '';
  for (let slot = 0; slot < 26; slot++) {
    sorted += String.fromCharCode(codeOfA + slot).repeat(counts[slot]);
  }
  return sorted;
}

assert.equal(sortLowercaseLetters('banana'), 'aaabnn');
assert.equal(sortLowercaseLetters('zyx'), 'xyz');
assert.equal(sortLowercaseLetters(''), '');
assert.equal(sortLowercaseLetters('mississippi'), 'iiiimppssss'); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** A letter is a key from a tiny range: the 26 codes from 97 to 122. Subtracting the code of `'a'` gives slots 0 to 25. After the tally, walking the slots in order writes the letters in alphabetical order. `String.fromCharCode` converts the slot back to a letter, and `repeat(0)` is the empty string, so unused letters add nothing.

**Dry run:** `text = 'banana'`.

| Phase | Step | Counters used |
|---|---|---|
| tally | b, a, n, a, n, a | slot 0 (a) = 3, slot 1 (b) = 1, slot 13 (n) = 2 |
| rebuild | slots 0, 1 | `'aaa'`, then `'b'` |
| rebuild | slots 2 to 12 | nothing (`repeat(0)`) |
| rebuild | slot 13 | `'nn'` |

The result is `'aaabnn'`.

**Time complexity:** O(n + 26), which is O(n), where `n` is `text.length`.

**Space complexity:** O(1) auxiliary counters (always 26), plus the O(n) output string.

**Edge cases:** An empty string returns `''`. Text of one letter returns it. Only lowercase `a` to `z` are allowed, as promised.

**Additional test:** `sortLowercaseLetters('mississippi')` is `'iiiimppssss'` (also asserted above).

### Solution 09: Snapshots of the Tally

```js
const assert = require('node:assert/strict');

function tallySnapshots(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  const snapshots = [];
  for (const number of numbers) {
    counts[number] += 1;
    snapshots.push([...counts]);
  }
  return snapshots;
}

const snapshots = tallySnapshots([1, 0, 1], 2);
assert.deepEqual(snapshots, [[0, 1, 0], [1, 1, 0], [1, 2, 0]]);
assert.deepEqual(tallySnapshots([], 1), []);
assert.equal(snapshots[0] === snapshots[1], false); // each snapshot is its own array
assert.deepEqual(tallySnapshots([2, 2], 2), [[0, 0, 1], [0, 0, 2]]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** After each tally step the counters are copied. `[...counts]` creates a new array holding the same numbers. Without the copy, every snapshot would be the same array object, and all of them would show the final counters. This is the same lesson as in the references topic: two names for one array change together.

**Dry run:** `numbers = [1, 0, 1]`, `maxValue = 2`.

| Step | number | `counts` after tally | Snapshot pushed |
|---|---|---|---|
| start | | 0 0 0 | |
| 1 | 1 | 0 1 0 | `[0, 1, 0]` |
| 2 | 0 | 1 1 0 | `[1, 1, 0]` |
| 3 | 1 | 1 2 0 | `[1, 2, 0]` |

**Time complexity:** O(n × k), where `n` is the number of items and `k = maxValue + 1`: each of the `n` copies costs `k` steps.

**Space complexity:** O(n × k) for the snapshots (the result), plus O(k) for the working counters.

**Edge cases:** An empty input returns `[]`. Equal numbers produce snapshots that differ only in one slot.

**Additional test:** `tallySnapshots([2, 2], 2)` is `[[0, 0, 1], [0, 0, 2]]` (also asserted above).

### Solution 10: Running Totals of Counts

```js
const assert = require('node:assert/strict');

function runningTotals(counts) {
  const totals = [];
  let total = 0;
  for (const count of counts) {
    total += count;
    totals.push(total);
  }
  return totals;
}

const original = [2, 3, 1];
assert.deepEqual(runningTotals(original), [2, 5, 6]);
assert.deepEqual(original, [2, 3, 1]);
assert.deepEqual(runningTotals([0, 0]), [0, 0]);
assert.deepEqual(runningTotals([]), []);
assert.deepEqual(runningTotals([1, 0, 0, 4]), [1, 1, 1, 5]); // additional test: zero counters repeat the total
console.log('Solution 10: all tests passed');
```

**Approach:** A running total remembers everything added so far. Each slot's prefix sum is the previous prefix sum plus its own counter, so one variable and one pass are enough. For tallies of keys, `totals[key]` is the number of items whose key is at most `key`. That is where the block of that key **ends**, which stable counting sort will use.

**Dry run:** `counts = [2, 3, 1]`.

| Step | counter | `total` | `totals` |
|---|---|---|---|
| start | | 0 | |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 5 | 2 5 |
| 3 | 1 | 6 | 2 5 6 |

**Time complexity:** O(k), where `k` is `counts.length`.

**Space complexity:** O(k) for the returned array; O(1) auxiliary beyond it.

**Edge cases:** An empty array returns `[]`. Zeros repeat the previous total. The last total is the sum of all counters.

**Additional test:** `runningTotals([1, 0, 0, 4])` is `[1, 1, 1, 5]` (also asserted above).

### Solution 11: Where Each Block Starts

```js
const assert = require('node:assert/strict');

function blockStarts(counts) {
  const starts = [];
  let nextStart = 0;
  for (const count of counts) {
    starts.push(nextStart);
    nextStart += count;
  }
  return starts;
}

const original = [2, 3, 1];
assert.deepEqual(blockStarts(original), [0, 2, 5]);
assert.deepEqual(original, [2, 3, 1]);
assert.deepEqual(blockStarts([4]), [0]);
assert.deepEqual(blockStarts([]), []);
assert.deepEqual(blockStarts([0, 0, 3]), [0, 0, 0]); // additional test: empty blocks start where the next block starts
console.log('Solution 11: all tests passed');
```

**Approach:** The blocks are laid end to end. The first begins at slot 0, and each next block begins where the previous one ended: previous start plus previous counter. The only difference from Problem 10 is the order of two lines: push first, add afterwards, so each slot shows the total **before** its own counter. (The prefix sum of Problem 10 minus the counter gives the same numbers.)

**Dry run:** `counts = [2, 3, 1]`.

| Step | counter | pushed (`nextStart`) | `nextStart` afterwards |
|---|---|---|---|
| start | | | 0 |
| 1 | 2 | 0 | 2 |
| 2 | 3 | 2 | 5 |
| 3 | 1 | 5 | 6 |

**Time complexity:** O(k), where `k` is `counts.length`.

**Space complexity:** O(k) for the returned array; O(1) auxiliary beyond it.

**Edge cases:** An empty array returns `[]`. A zero counter makes two blocks start at the same slot (the empty block takes no room).

**Additional test:** `blockStarts([0, 0, 3])` is `[0, 0, 0]` (also asserted above).

### Solution 12: Fix the Missing Shift Back

```js
const assert = require('node:assert/strict');

function countingSortOffsetFixed(numbers) {
  if (numbers.length === 0) {
    return [];
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
    if (number > high) {
      high = number;
    }
  }
  const counts = new Array(high - low + 1).fill(0);
  for (const number of numbers) {
    counts[number - low] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < counts.length; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot + low); // fixed: undo the shift that the tally applied
    }
  }
  return sorted;
}

assert.deepEqual(countingSortOffsetFixed([3, -2, 0, -2]), [-2, -2, 0, 3]);
assert.deepEqual(countingSortOffsetFixed([10, 12, 10]), [10, 10, 12]);
assert.deepEqual(countingSortOffsetFixed([]), []);
assert.deepEqual(countingSortOffsetFixed([-1, -1]), [-1, -1]); // additional test: all equal and negative
console.log('Solution 12: all tests passed');
```

**Approach:** The tally and the rebuild are two halves of one translation. On the way in, `value - low` turns a value into a slot. On the way out, `slot + low` must turn the slot back into a value. The buggy code stored the right counts but wrote the slot numbers themselves, so every output number was `low` too small. The tally is not wrong, so only the pushed expression changes.

**Dry run (buggy output, then the fix, for `[10, 12, 10]`, `low = 10`):**

| `slot` | `counts[slot]` | Buggy push (`slot`) | Fixed push (`slot + low`) |
|---|---|---|---|
| 0 | 2 | 0, 0 | 10, 10 |
| 1 | 0 | nothing | nothing |
| 2 | 1 | 2 | 12 |

The fixed function returns `[10, 10, 12]`.

**Time complexity:** O(n + k), where `n` is `numbers.length` and `k = high - low + 1`.

**Space complexity:** O(k) auxiliary counters plus the O(n) output.

**Edge cases:** An empty array returns early. For `low = 0` the bug would have been invisible, which is why tests need negative or shifted values.

**Additional test:** `countingSortOffsetFixed([-1, -1])` is `[-1, -1]` (also asserted above).

### Solution 13: Letter Grades in Order

```js
const assert = require('node:assert/strict');

function sortLetterGrades(grades) {
  const order = ['A', 'B', 'C', 'D', 'F'];
  const slotOf = { A: 0, B: 1, C: 2, D: 3, F: 4 };
  const counts = new Array(order.length).fill(0);
  for (const grade of grades) {
    counts[slotOf[grade]] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < order.length; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(order[slot]);
    }
  }
  return sorted;
}

assert.deepEqual(sortLetterGrades(['C', 'A', 'F', 'B', 'A']), ['A', 'A', 'B', 'C', 'F']);
assert.deepEqual(sortLetterGrades([]), []);
assert.deepEqual(sortLetterGrades(['F', 'D', 'D']), ['D', 'D', 'F']);
assert.deepEqual(sortLetterGrades(['B']), ['B']); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Counting sort needs whole-number keys, and a lookup turns labels into numbers. The object `slotOf` converts grade to slot, and the array `order` converts slot back to grade. The order of the letters in `order` defines the sort order, so this approach also works for labels that are not in alphabetical order (for example `'low'`, `'medium'`, `'high'`).

**Dry run:** `grades = ['C', 'A', 'F', 'B', 'A']`.

| Step | grade | slot | `counts` (A to F) |
|---|---|---|---|
| start | | | 0 0 0 0 0 |
| 1 | C | 2 | 0 0 1 0 0 |
| 2 | A | 0 | 1 0 1 0 0 |
| 3 | F | 4 | 1 0 1 0 1 |
| 4 | B | 1 | 1 1 1 0 1 |
| 5 | A | 0 | 2 1 1 0 1 |

The rebuild writes `A, A, B, C, F`.

**Time complexity:** O(n + 5), which is O(n), where `n` is the number of grades.

**Space complexity:** O(1) auxiliary (five counters and two small tables), plus the O(n) output.

**Edge cases:** An empty array returns `[]`. A missing letter (`D` in the first test) gets a counter of 0 and is skipped.

**Additional test:** `sortLetterGrades(['B'])` is `['B']` (also asserted above).

### Solution 14: Pad With Leading Zeros

```js
const assert = require('node:assert/strict');

function padToSameWidth(numbers) {
  let width = 0;
  for (const number of numbers) {
    const digits = String(number).length;
    if (digits > width) {
      width = digits;
    }
  }
  const padded = [];
  for (const number of numbers) {
    padded.push(String(number).padStart(width, '0'));
  }
  return padded;
}

const original = [170, 45, 802];
assert.deepEqual(padToSameWidth(original), ['170', '045', '802']);
assert.deepEqual(original, [170, 45, 802]);
assert.deepEqual(padToSameWidth([7, 12, 100]), ['007', '012', '100']);
assert.deepEqual(padToSameWidth([]), []);
assert.deepEqual(padToSameWidth([0, 5]), ['0', '5']); // additional test: 0 is one digit, so nothing is padded
console.log('Solution 14: all tests passed');
```

**Approach:** Two passes. The first pass finds the width: the number of characters of the longest number. The second pass writes every number as text and adds zeros on the left with `padStart` until the text reaches that width. This is exactly the picture in the radix lesson: every number has `d` digit places, and the places a short number does not use hold the digit `0`, so the **number of radix passes equals the width**.

**Dry run:** `numbers = [170, 45, 802]`.

| Step | number | `digits` | `width` afterwards | text pushed |
|---|---|---|---|---|
| scan 1 | 170 | 3 | 3 | |
| scan 2 | 45 | 2 | 3 | |
| scan 3 | 802 | 3 | 3 | |
| pad 1 | 170 | | 3 | `'170'` |
| pad 2 | 45 | | 3 | `'045'` |
| pad 3 | 802 | | 3 | `'802'` |

**Time complexity:** O(n × d), where `n` is `numbers.length` and `d` is the width (the digits of the longest number).

**Space complexity:** O(n × d) for the returned strings; O(1) auxiliary beyond them.

**Edge cases:** An empty array gives `[]` (the width stays 0). The number 0 is written as `'0'`, one digit, so `[0, 5]` is unchanged.

**Additional test:** `padToSameWidth([0, 5])` is `['0', '5']` (also asserted above).

### Solution 15: Passes for the Biggest

```js
const assert = require('node:assert/strict');

function radixPassCount(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let biggest = 0;
  for (const number of numbers) {
    if (number > biggest) {
      biggest = number;
    }
  }
  let passes = 1;
  while (biggest >= 10) {
    biggest = Math.floor(biggest / 10);
    passes += 1;
  }
  return passes;
}

assert.equal(radixPassCount([170, 45, 802]), 3);
assert.equal(radixPassCount([7, 9]), 1);
assert.equal(radixPassCount([]), 0);
assert.equal(radixPassCount([0]), 1);
assert.equal(radixPassCount([99, 100]), 3); // additional test: 100 has three digits
console.log('Solution 15: all tests passed');
```

**Approach:** Every number is processed digit by digit, from the ones place up to the highest digit of the largest number. Shorter numbers act as if they had leading zeros, so only the largest number decides the number of passes. Counting digits means counting how often a number can be cut down by one digit (dividing by 10) before a single digit remains.

**Dry run:** `numbers = [170, 45, 802]`.

| Step | `biggest` | `passes` |
|---|---|---|
| after the scan | 802 | 1 |
| `802 >= 10`: divide | 80 | 2 |
| `80 >= 10`: divide | 8 | 3 |
| `8 >= 10` is false | stop | 3 |

**Time complexity:** O(n + d), where `n` is the number of items and `d` is the number of digits of the largest number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array needs 0 passes. `[0]` needs 1. A power of ten such as 100 has one more digit than the number before it (99).

**Additional test:** `radixPassCount([99, 100])` is `3` (also asserted above).

### Solution 16: Is Counting Worth It

```js
const assert = require('node:assert/strict');

function countingIsCheaper(itemCount, rangeSize) {
  if (itemCount <= 1) {
    return false;
  }
  const countingCost = itemCount + rangeSize;
  const comparisonCost = itemCount * Math.log2(itemCount);
  return countingCost < comparisonCost;
}

assert.equal(countingIsCheaper(1000000, 101), true);
assert.equal(countingIsCheaper(1000, 1000000), false);
assert.equal(countingIsCheaper(4, 4), false);
assert.equal(countingIsCheaper(1, 3), false);
assert.equal(countingIsCheaper(0, 1), false);
assert.equal(countingIsCheaper(8, 10), true); // additional test: 18 is less than 24
console.log('Solution 16: all tests passed');
```

**Approach:** Turn each strategy into one number and compare the numbers. Counting sort reads every item once and visits every counter once, so its cost is `n + k`. A comparison sort needs about `log2(n)` comparisons per item, so its cost is `n × log2(n)`. The answer is `true` only when the first number is strictly smaller. These are estimates: real programs also pay for memory access, so a close result means "measure it".

**Dry run:**

| Call | `n` | `k` | `n + k` | `n × log2(n)` | Result |
|---|---|---|---|---|---|
| `(1000000, 101)` | 1000000 | 101 | 1000101 | about 19931569 | `true` |
| `(1000, 1000000)` | 1000 | 1000000 | 1001000 | about 9966 | `false` |
| `(4, 4)` | 4 | 4 | 8 | 8 | `false` (tie) |
| `(1, 3)` | 1 | 3 | not computed | not computed | `false` (early return) |

**Time complexity:** O(1): a few arithmetic operations.

**Space complexity:** O(1): two variables.

**Edge cases:** With `n = 0`, `Math.log2(0)` is `-Infinity` and `0 × -Infinity` is `NaN`, so the early return for `n <= 1` avoids a meaningless comparison. A tie returns `false`.

**Additional test:** `countingIsCheaper(8, 10)` is `true` (also asserted above): 18 steps against 24.

### Solution 17: Each Value Once, in Order

```js
const assert = require('node:assert/strict');

function distinctInOrder(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  const distinct = [];
  for (let slot = 0; slot <= maxValue; slot++) {
    if (counts[slot] > 0) {
      distinct.push(slot);
    }
  }
  return distinct;
}

assert.deepEqual(distinctInOrder([5, 3, 5, 1, 3], 5), [1, 3, 5]);
assert.deepEqual(distinctInOrder([2, 2, 2], 2), [2]);
assert.deepEqual(distinctInOrder([], 4), []);
assert.deepEqual(distinctInOrder([0, 4], 4), [0, 4]); // additional test: both ends of the range
console.log('Solution 17: all tests passed');
```

**Approach:** The tally records, for every value, how many times it occurred. For this question the exact count does not matter, only whether it is above zero. Walking the slots from 0 upwards visits the values in ascending order, so the distinct values come out sorted without any comparison. The only change from the rebuild of Problem 02 is that the inner repeat loop becomes an `if`.

**Dry run:** `numbers = [5, 3, 5, 1, 3]`, `maxValue = 5`. The tally gives `counts = [0, 1, 0, 2, 0, 2]`.

| `slot` | `counts[slot]` | Pushed |
|---|---|---|
| 0 | 0 | nothing |
| 1 | 1 | 1 |
| 2 | 0 | nothing |
| 3 | 2 | 3 (once) |
| 4 | 0 | nothing |
| 5 | 2 | 5 (once) |

**Time complexity:** O(n + k), where `n` is `numbers.length` and `k = maxValue + 1`.

**Space complexity:** O(k) auxiliary counters, plus the output (at most `k` values).

**Edge cases:** An empty array returns `[]`. A value repeated many times still appears once. Both `0` and `maxValue` have counters.

**Additional test:** `distinctInOrder([0, 4], 4)` is `[0, 4]` (also asserted above).

### Solution 18: Missing From the Range

```js
const assert = require('node:assert/strict');

function missingFromRange(sold, low, high) {
  const size = high - low + 1;
  const counts = new Array(size).fill(0);
  for (const number of sold) {
    counts[number - low] += 1;
  }
  const missing = [];
  for (let slot = 0; slot < size; slot++) {
    if (counts[slot] === 0) {
      missing.push(slot + low);
    }
  }
  return missing;
}

assert.deepEqual(missingFromRange([4, 6, 6, 9], 4, 9), [5, 7, 8]);
assert.deepEqual(missingFromRange([], 1, 3), [1, 2, 3]);
assert.deepEqual(missingFromRange([-2, -1, 0], -2, 0), []);
assert.deepEqual(missingFromRange([7], 7, 7), []); // additional test: a range of one number
console.log('Solution 18: all tests passed');
```

**Approach:** Use one counter for every number from `low` to `high`. The slot of a ticket number is `number - low`, so `low` lands in slot 0. After the tally, a counter that is still zero means "never sold". Reporting a slot as a ticket number needs the shift back, `slot + low` (the mistake of Problem 12 in a new place).

**Dry run:** `sold = [4, 6, 6, 9]`, `low = 4`, `high = 9`, `size = 6`.

| Step | Number or slot | `counts` afterwards | Missing so far |
|---|---|---|---|
| tally 4 | slot 0 | 1 0 0 0 0 0 | |
| tally 6 | slot 2 | 1 0 1 0 0 0 | |
| tally 6 | slot 2 | 1 0 2 0 0 0 | |
| tally 9 | slot 5 | 1 0 2 0 0 1 | |
| scan slot 1 | zero | | 5 |
| scan slot 3 | zero | | 5, 7 |
| scan slot 4 | zero | | 5, 7, 8 |

Slots 0, 2 and 5 are not zero, so they add nothing.

**Time complexity:** O(n + k), where `n` is `sold.length` and `k = high - low + 1`.

**Space complexity:** O(k) auxiliary counters, plus the output.

**Edge cases:** An empty `sold` makes every number missing. A one-number range has one counter. Negative `low` works because the slot is `number - low`, which is never negative for valid input.

**Additional test:** `missingFromRange([7], 7, 7)` is `[]` (also asserted above).

### Solution 19: Biggest Number From Digits

```js
const assert = require('node:assert/strict');

function biggestFromDigits(digits) {
  const counts = new Array(10).fill(0);
  for (const digit of digits) {
    counts[digit] += 1;
  }
  let text = '';
  for (let digit = 9; digit >= 0; digit--) {
    text += String(digit).repeat(counts[digit]);
  }
  if (text.charAt(0) === '0') {
    return '0';
  }
  return text;
}

assert.equal(biggestFromDigits([3, 0, 9, 3]), '9330');
assert.equal(biggestFromDigits([0, 0, 0]), '0');
assert.equal(biggestFromDigits([]), '');
assert.equal(biggestFromDigits([7]), '7');
assert.equal(biggestFromDigits([1, 0, 1, 0, 2]), '21100'); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** The biggest number puts the biggest digit first, then the next biggest, so the digits must appear in descending order. Counting sort gives that order in one walk over ten counters from 9 down to 0. A string is the right output because 1000 digits cannot be stored exactly in a JavaScript number. Because the digits are descending, a text that starts with `'0'` can only be all zeros, and that is written as `'0'`.

**Dry run:** `digits = [3, 0, 9, 3]`. The tally gives `counts = [1, 0, 0, 2, 0, 0, 0, 0, 0, 1]` (slots 0 to 9).

| `digit` | `counts[digit]` | `text` afterwards |
|---|---|---|
| 9 | 1 | `'9'` |
| 8 down to 4 | 0 | `'9'` |
| 3 | 2 | `'933'` |
| 2, 1 | 0 | `'933'` |
| 0 | 1 | `'9330'` |

The text starts with `'9'`, so it is returned as it is.

**Time complexity:** O(n + 10), which is O(n), where `n` is `digits.length`. Building the string costs O(n).

**Space complexity:** O(1) auxiliary (ten counters), plus the O(n) output text.

**Edge cases:** No digits returns `''` (`charAt(0)` of an empty string is `''`, not `'0'`). All zeros returns `'0'`. One digit returns itself.

**Additional test:** `biggestFromDigits([1, 0, 1, 0, 2])` is `'21100'` (also asserted above).

### Solution 20: Ages by Decade

```js
const assert = require('node:assert/strict');

function countByDecade(ages) {
  const counts = new Array(12).fill(0);
  for (const age of ages) {
    counts[Math.floor(age / 10)] += 1;
  }
  return counts;
}

assert.deepEqual(countByDecade([3, 12, 19, 25, 29, 31, 119]), [1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1]);
assert.deepEqual(countByDecade([9, 10]), [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(countByDecade([]), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(countByDecade([99, 90]), [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0]); // additional test: same decade
console.log('Solution 20: all tests passed');
```

**Approach:** Dividing by the bucket width (10) and dropping the fraction maps a whole range of ages to one slot: 20 to 29 all give 2. This is counting sort with a **wider slot**: the counter no longer says "how many of this exact value", but "how many values in this range". Sorting by decade this way is only a coarse sort; bucket sort adds a second step that sorts inside each slot.

**Dry run:** `ages = [3, 12, 19, 25, 29, 31, 119]`.

| Age | `Math.floor(age / 10)` | `counts` afterwards (slots 0 to 11) |
|---|---|---|
| 3 | 0 | 1 0 0 0 0 0 0 0 0 0 0 0 |
| 12 | 1 | 1 1 0 0 0 0 0 0 0 0 0 0 |
| 19 | 1 | 1 2 0 0 0 0 0 0 0 0 0 0 |
| 25 | 2 | 1 2 1 0 0 0 0 0 0 0 0 0 |
| 29 | 2 | 1 2 2 0 0 0 0 0 0 0 0 0 |
| 31 | 3 | 1 2 2 1 0 0 0 0 0 0 0 0 |
| 119 | 11 | 1 2 2 1 0 0 0 0 0 0 0 1 |

**Time complexity:** O(n + 12), which is O(n), where `n` is `ages.length`.

**Space complexity:** O(1) auxiliary: twelve counters, whatever `n` is. The returned array is that same fixed-size array.

**Edge cases:** An empty array returns twelve zeros. Ages on a border (9 and 10, or 119) land in the correct decade because the division drops the fraction first.

**Additional test:** `countByDecade([99, 90])` has `2` in slot 9 (also asserted above).

### Solution 21: Stable Grades Sort

```js
const assert = require('node:assert/strict');

function sortStudentsByGrade(students) {
  const counts = new Array(11).fill(0);
  for (const student of students) {
    counts[student.grade] += 1;
  }
  for (let grade = 1; grade <= 10; grade++) {
    counts[grade] += counts[grade - 1];
  }
  const output = new Array(students.length);
  for (let index = students.length - 1; index >= 0; index--) {
    const grade = students[index].grade;
    counts[grade] -= 1;
    output[counts[grade]] = students[index];
  }
  return output;
}

const students = [
  { name: 'Ana', grade: 7 }, { name: 'Ben', grade: 3 }, { name: 'Cy', grade: 7 },
  { name: 'Dee', grade: 10 }, { name: 'Eli', grade: 3 },
];
const names = sortStudentsByGrade(students).map((student) => student.name);
assert.deepEqual(names, ['Ben', 'Eli', 'Ana', 'Cy', 'Dee']);
assert.deepEqual(sortStudentsByGrade([]), []);
assert.equal(sortStudentsByGrade(students)[0], students[1]); // additional test: the same objects, not copies
assert.equal(students[0].name, 'Ana'); // the input order is unchanged
console.log('Solution 21: all tests passed');
```

**Approach:** The tally says how many students have each grade, and the prefix sums turn those counts into block ends: `counts[grade]` is the first seat **after** the block of that grade. Walking the students from the last to the first, each one subtracts 1 from its counter and takes that seat. The last student of a grade takes the last seat of the block, the one before it the seat before, so students with the same grade keep their order.

**Dry run:** the tally is `[0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1]` and the prefix sums are `[0, 0, 0, 2, 2, 2, 2, 4, 4, 4, 5]`.

| Student read (last to first) | grade | `counts[grade]` after `-= 1` | Written to slot |
|---|---|---|---|
| Eli | 3 | 1 | 1 |
| Dee | 10 | 4 | 4 |
| Cy | 7 | 3 | 3 |
| Ben | 3 | 0 | 0 |
| Ana | 7 | 2 | 2 |

Reading the slots 0 to 4 gives `Ben, Eli, Ana, Cy, Dee`.

**Time complexity:** O(n + k), where `n` is the number of students and `k = 11` is the number of counters.

**Space complexity:** O(n + k) auxiliary: the output array of `n` places and 11 counters (the student objects themselves are shared, not copied).

**Edge cases:** An empty list returns `[]`. Equal grades keep their order. The result holds the very same objects as the input.

**Additional test:** `sortStudentsByGrade(students)[0]` is the object `students[1]` (also asserted above).

### Solution 22: Fix the Stale Counters

```js
const assert = require('node:assert/strict');

function sortDigitsFixed(digits) {
  const counts = new Array(10).fill(0); // fixed: fresh counters on every call
  for (const digit of digits) {
    counts[digit] += 1;
  }
  const sorted = [];
  for (let digit = 0; digit < 10; digit++) {
    for (let copy = 0; copy < counts[digit]; copy++) {
      sorted.push(digit);
    }
  }
  return sorted;
}

assert.deepEqual(sortDigitsFixed([3, 1]), [1, 3]);
assert.deepEqual(sortDigitsFixed([2]), [2]);
assert.deepEqual(sortDigitsFixed([]), []);
assert.deepEqual(sortDigitsFixed([3, 1]), [1, 3]); // additional test: the same call twice gives the same answer
console.log('Solution 22: all tests passed');
```

**Approach:** A variable declared **outside** a function is created once and lives as long as the program, so changes made in one call are still there in the next. Counters are working memory for one sort, so they belong inside the function: a new array, all zeros, on every call. The bug hides on the first call, which is why a test that calls the function twice is the way to catch it. Moving one line is the whole fix.

**Dry run (buggy and fixed, same two calls):**

| Call | `counts` before the tally (buggy) | `counts` before the tally (fixed) | Result (buggy) | Result (fixed) |
|---|---|---|---|---|
| `sortDigitsFixed([3, 1])` | all zeros | all zeros | `[1, 3]` | `[1, 3]` |
| `sortDigitsFixed([2])` | 1 at slots 1 and 3 | all zeros | `[1, 2, 3]` | `[2]` |

**Time complexity:** O(n + 10), which is O(n), where `n` is `digits.length`.

**Space complexity:** O(1) auxiliary: ten counters per call, thrown away afterwards, plus the O(n) output.

**Edge cases:** An empty array returns `[]`. The same call repeated gives the same answer. Many calls in a row never influence each other.

**Additional test:** calling `sortDigitsFixed([3, 1])` again still gives `[1, 3]` (also asserted above).

### Solution 23: Fix the Backward Walk

```js
const assert = require('node:assert/strict');

function stableSortByKeyFixed(items, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[item.key] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) { // fixed: walk from the last item to the first
    const key = items[index].key;
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

function labelsOf(list) {
  return list.map((item) => item.label);
}

const items = [{ label: 'a', key: 1 }, { label: 'b', key: 0 }, { label: 'c', key: 1 }, { label: 'd', key: 1 }];
assert.deepEqual(labelsOf(stableSortByKeyFixed(items, 1)), ['b', 'a', 'c', 'd']);
assert.deepEqual(labelsOf(stableSortByKeyFixed([{ label: 'x', key: 2 }, { label: 'y', key: 2 }], 2)), ['x', 'y']);
assert.deepEqual(stableSortByKeyFixed([], 3), []);
assert.deepEqual(labelsOf(stableSortByKeyFixed([{ label: 'p', key: 0 }], 0)), ['p']); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** After the prefix sums, a block is filled from its **last** seat backwards, so the item that should sit last in the block must be handled first. Reading the input from the end makes that happen: the last `1` takes the last seat of block 1, the one before it takes the seat before, and the original order is kept. The buggy loop read from the front, so the first `1` took the last seat, and ties came out reversed. Only the loop header changes.

**Dry run:** the tally is `[1, 3]` and the prefix sums are `[1, 4]`.

| Item read (last to first) | key | `counts[key]` after `-= 1` | Slot |
|---|---|---|---|
| d | 1 | 3 | 3 |
| c | 1 | 2 | 2 |
| b | 0 | 0 | 0 |
| a | 1 | 1 | 1 |

Slots 0 to 3 hold `b, a, c, d`. (The buggy loop reads `a, b, c, d` and gives `a` slot 3 and `d` slot 1, so it returns `b, d, c, a`.)

**Time complexity:** O(n + k), where `n` is `items.length` and `k = maxKey + 1`.

**Space complexity:** O(n + k) auxiliary: the output and the counters.

**Edge cases:** An empty array returns `[]`. With a single key every item keeps its place. Only ties expose the bug, so tests need equal keys.

**Additional test:** one item with key `0` and `maxKey = 0` returns that item (also asserted above).

### Solution 24: Descending but Stable

```js
const assert = require('node:assert/strict');

function sortPlayersByScoreDescending(players) {
  const MAX_SCORE = 10;
  const counts = new Array(MAX_SCORE + 1).fill(0);
  for (const player of players) {
    counts[MAX_SCORE - player.score] += 1;
  }
  for (let key = 1; key <= MAX_SCORE; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(players.length);
  for (let index = players.length - 1; index >= 0; index--) {
    const key = MAX_SCORE - players[index].score;
    counts[key] -= 1;
    output[counts[key]] = players[index];
  }
  return output;
}

const players = [
  { name: 'Ana', score: 3 }, { name: 'Ben', score: 5 }, { name: 'Cy', score: 3 }, { name: 'Dee', score: 5 },
];
assert.deepEqual(sortPlayersByScoreDescending(players).map((player) => player.name), ['Ben', 'Dee', 'Ana', 'Cy']);
assert.deepEqual(sortPlayersByScoreDescending([{ name: 'Zed', score: 0 }, { name: 'Amy', score: 10 }]).map((player) => player.name), ['Amy', 'Zed']);
assert.deepEqual(sortPlayersByScoreDescending([]), []);
assert.deepEqual(sortPlayersByScoreDescending([{ name: 'A', score: 4 }, { name: 'B', score: 4 }]).map((player) => player.name), ['A', 'B']); // additional test: all tied
console.log('Solution 24: all tests passed');
```

**Approach:** The stable ascending placement already keeps ties in order. To get **descending** scores, only the key changes: `10 - score` is 0 for the best score and 10 for the worst, so "smallest key first" means "best score first". Reversing a finished ascending array would be wrong, because it also reverses each group of ties (`Cy` would come before `Ana`). The key flip changes the sort order but not the walk direction.

**Dry run:** keys `10 - score` are Ana 7, Ben 5, Cy 7, Dee 5. The tally is 2 at slot 5 and 2 at slot 7, and the prefix sums make `counts[5] = 2` and `counts[7] = 4`.

| Player read (last to first) | key | `counts[key]` after `-= 1` | Slot |
|---|---|---|---|
| Dee | 5 | 1 | 1 |
| Cy | 7 | 3 | 3 |
| Ben | 5 | 0 | 0 |
| Ana | 7 | 2 | 2 |

The slots 0 to 3 hold `Ben, Dee, Ana, Cy`.

**Time complexity:** O(n + k), where `n` is `players.length` and `k = 11`.

**Space complexity:** O(n + k) auxiliary: the output and 11 counters.

**Edge cases:** An empty list returns `[]`. When all scores are equal the order is unchanged. Score 0 gets key 10 and score 10 gets key 0, so both ends fit the counters.

**Additional test:** two players with the same score `4` stay in the order `A, B` (also asserted above).

### Solution 25: Sort Records by a Small Key

```js
const assert = require('node:assert/strict');

function countingSortBy(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    const key = keyOf(item);
    if (!Number.isInteger(key) || key < 0 || key > maxKey) {
      throw new RangeError('key ' + key + ' is not a whole number from 0 to ' + maxKey);
    }
    counts[key] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

const words = ['pear', 'fig', 'plum', 'kiwi', 'apple'];
assert.deepEqual(countingSortBy(words, (word) => word.length, 5), ['fig', 'pear', 'plum', 'kiwi', 'apple']);
assert.deepEqual(countingSortBy([], (value) => value, 3), []);
assert.throws(() => countingSortBy([4], (value) => value, 3), RangeError);
assert.throws(() => countingSortBy([1.5], (value) => value, 3), RangeError); // additional test: not a whole number
assert.deepEqual(words, ['pear', 'fig', 'plum', 'kiwi', 'apple']);
console.log('Solution 25: all tests passed');
```

**Approach:** The stable sort needs only one thing from each item: its key. Passing that as a function `keyOf` makes the same code sort words by length, students by grade or orders by item count. Every key is checked while tallying, because a key outside `0` to `maxKey` would write to a slot that does not exist and the item would quietly vanish. The checks run before any placement, so a bad key stops the sort early.

**Dry run:** keys of `['pear', 'fig', 'plum', 'kiwi', 'apple']` are `4, 3, 4, 4, 5`. The tally is `[0, 0, 0, 1, 3, 1]` and the prefix sums are `[0, 0, 0, 1, 4, 5]`.

| Item read (last to first) | key | `counts[key]` after `-= 1` | Slot |
|---|---|---|---|
| apple | 5 | 4 | 4 |
| kiwi | 4 | 3 | 3 |
| plum | 4 | 2 | 2 |
| fig | 3 | 0 | 0 |
| pear | 4 | 1 | 1 |

**Time complexity:** O(n + k), where `n` is `items.length` and `k = maxKey + 1` (each key is computed twice, which is still O(n) calls).

**Space complexity:** O(n + k) auxiliary: the output and the counters.

**Edge cases:** An empty array returns `[]`. A key above `maxKey`, below 0, or a fraction such as `1.5` throws `RangeError`. The input array is never changed.

**Additional test:** `countingSortBy([1.5], (value) => value, 3)` throws a `RangeError` (also asserted above).

### Solution 26: Sort Text by Character Code

```js
const assert = require('node:assert/strict');

function sortByCharacterCode(text) {
  const counts = new Array(128).fill(0);
  for (let position = 0; position < text.length; position++) {
    counts[text.charCodeAt(position)] += 1;
  }
  let sorted = '';
  for (let code = 0; code < 128; code++) {
    sorted += String.fromCharCode(code).repeat(counts[code]);
  }
  return sorted;
}

assert.equal(sortByCharacterCode('Hello, World'), ' ,HWdellloor');
assert.equal(sortByCharacterCode('aB'), 'Ba');
assert.equal(sortByCharacterCode(''), '');
assert.equal(sortByCharacterCode('zz a'), ' azz'); // additional test: the space has the smallest code here
console.log('Solution 26: all tests passed');
```

**Approach:** A character is already a small whole number: its character code. For plain English text the codes run from 0 to 127, so 128 counters cover every possible character and the code is the slot, with no offset. Reading the counters from code 0 upwards gives the characters in code order. The table has 128 slots whether the text has 5 characters or 1000, so the cost depends on the alphabet, not on the text.

**Dry run:** `text = 'Hello, World'`. Only these codes have a counter above 0; all other slots stay 0.

| `code` | Character | `counts[code]` | `sorted` afterwards |
|---|---|---|---|
| 32 | space | 1 | `' '` |
| 44 | `,` | 1 | `' ,'` |
| 72 | `H` | 1 | `' ,H'` |
| 87 | `W` | 1 | `' ,HW'` |
| 100 | `d` | 1 | `' ,HWd'` |
| 101 | `e` | 1 | `' ,HWde'` |
| 108 | `l` | 3 | `' ,HWdelll'` |
| 111 | `o` | 2 | `' ,HWdellloo'` |
| 114 | `r` | 1 | `' ,HWdellloor'` |

**Time complexity:** O(n + 128), which is O(n), where `n` is `text.length`.

**Space complexity:** O(1) auxiliary (128 counters, however long the text is), plus the O(n) output string.

**Edge cases:** An empty string returns `''`. Capitals sort before lowercase letters because their codes are smaller. A character with a code of 128 or more (such as `é`) would write to a missing slot and be lost, which is why the constraint rules it out.

**Additional test:** `sortByCharacterCode('zz a')` is `' azz'` (also asserted above).

### Solution 27: Kth Smallest From Tallies

```js
const assert = require('node:assert/strict');

function kthSmallestByCounting(numbers, maxValue, k) {
  if (k < 1 || k > numbers.length) {
    return undefined;
  }
  const counts = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  let total = 0;
  for (let slot = 0; slot <= maxValue; slot++) {
    total += counts[slot];
    if (total >= k) {
      return slot;
    }
  }
  return undefined;
}

assert.equal(kthSmallestByCounting([5, 1, 5, 3, 1], 5, 3), 3);
assert.equal(kthSmallestByCounting([5, 1, 5, 3, 1], 5, 5), 5);
assert.equal(kthSmallestByCounting([5, 1, 5, 3, 1], 5, 6), undefined);
assert.equal(kthSmallestByCounting([5, 1, 5, 3, 1], 5, 0), undefined);
assert.equal(kthSmallestByCounting([9], 9, 1), 9); // additional test: one number
assert.equal(kthSmallestByCounting([5, 1, 5, 3, 1], 5, 2), 1); // a repeated number counts twice
console.log('Solution 27: all tests passed');
```

**Approach:** The running total after slot `s` is exactly how many numbers are less than or equal to `s`. The `k`-th smallest number is the first slot where that total reaches `k`: before that slot fewer than `k` numbers are at or below it, from that slot on at least `k`. So the sorted array is never built, and the walk stops as soon as the answer is known. A request with `k` outside `1` to `n` has no answer, which the first line handles.

**Dry run:** `numbers = [5, 1, 5, 3, 1]`, `k = 3`. The tally gives `counts = [0, 2, 0, 1, 0, 2]`.

| `slot` | `counts[slot]` | `total` | `total >= 3`? |
|---|---|---|---|
| 0 | 0 | 0 | no |
| 1 | 2 | 2 | no |
| 2 | 0 | 2 | no |
| 3 | 1 | 3 | yes: return 3 |

**Time complexity:** O(n + k) in the worst case, where `n` is `numbers.length` and `k = maxValue + 1` is the number of counters (the walk may stop early).

**Space complexity:** O(k) auxiliary counters. Unlike a rebuild, there is no O(n) output array.

**Edge cases:** `k = 0` and `k > n` return `undefined`. Repeats count separately: the 2nd smallest of `[5, 1, 5, 3, 1]` is `1`. A single number is its own 1st smallest.

**Additional test:** `kthSmallestByCounting([9], 9, 1)` is `9` (also asserted above).

### Solution 28: Many Rank Queries

```js
const assert = require('node:assert/strict');

function countsAtMost(numbers, maxValue, queries) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  for (let slot = 1; slot <= maxValue; slot++) {
    counts[slot] += counts[slot - 1];
  }
  const answers = [];
  for (const query of queries) {
    if (query < 0) {
      answers.push(0);
    } else if (query > maxValue) {
      answers.push(numbers.length);
    } else {
      answers.push(counts[query]);
    }
  }
  return answers;
}

assert.deepEqual(countsAtMost([4, 1, 4, 2, 0], 5, [0, 2, 3, 5, 9, -1]), [1, 3, 3, 5, 5, 0]);
assert.deepEqual(countsAtMost([], 3, [1, 2]), [0, 0]);
assert.deepEqual(countsAtMost([2, 2], 2, []), []);
assert.deepEqual(countsAtMost([7, 7, 3], 7, [3, 6, 7]), [1, 1, 3]); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** After the prefix sums, `counts[q]` is the number of marks that are at most `q`, so every question is one array lookup. The setup costs `n + k` once and each query then costs O(1). Looping over all the numbers for every query would cost `n` each time. Queries outside the range are answered directly: nothing lies below 0, and everything lies at or below a query above `maxValue`.

**Dry run:** `numbers = [4, 1, 4, 2, 0]`, `maxValue = 5`. The tally is `[1, 1, 1, 0, 2, 0]`; the prefix sums are `[1, 2, 3, 3, 5, 5]`.

| Query | Which branch | Answer |
|---|---|---|
| 0 | `counts[0]` | 1 |
| 2 | `counts[2]` | 3 |
| 3 | `counts[3]` | 3 |
| 5 | `counts[5]` | 5 |
| 9 | above `maxValue` | 5 |
| -1 | below 0 | 0 |

**Time complexity:** O(n + k + q), where `n` is `numbers.length`, `k = maxValue + 1` and `q` is `queries.length`. The loop-per-query version is O(n × q).

**Space complexity:** O(k) for the counters, plus the O(q) answers.

**Edge cases:** No numbers gives all zeros. No queries gives `[]`. A query that equals a value counts that value too (at most, not less than).

**Additional test:** `countsAtMost([7, 7, 3], 7, [3, 6, 7])` is `[1, 1, 3]` (also asserted above).

### Solution 29: Refuse a Huge Range

```js
const assert = require('node:assert/strict');

function sortIfRangeAllows(numbers, maxRangeSize) {
  if (numbers.length === 0) {
    return [];
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
    if (number > high) {
      high = number;
    }
  }
  const size = high - low + 1;
  if (size > maxRangeSize) {
    return null;
  }
  const counts = new Array(size).fill(0);
  for (const number of numbers) {
    counts[number - low] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < size; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot + low);
    }
  }
  return sorted;
}

assert.deepEqual(sortIfRangeAllows([3, -2, 0, -2], 100), [-2, -2, 0, 3]);
assert.equal(sortIfRangeAllows([5, 1000000000], 1000), null);
assert.deepEqual(sortIfRangeAllows([4, 8], 5), [4, 8]);
assert.equal(sortIfRangeAllows([4, 9], 5), null);
assert.deepEqual(sortIfRangeAllows([], 10), []);
assert.deepEqual(sortIfRangeAllows([7], 1), [7]); // additional test: one counter is enough for one value
console.log('Solution 29: all tests passed');
```

**Approach:** Counting sort pays for every counter, so the range size is the number to check before anything big is created. One scan finds `low` and `high`, and `high - low + 1` is the number of counters needed. If that is above the limit the function answers `null` at once, and the caller can fall back to a comparison sort. Only a range that passes the check is allocated. A size equal to the limit is allowed.

**Dry run:** `sortIfRangeAllows([3, -2, 0, -2], 100)`.

| Step | State |
|---|---|
| scan | `low = -2`, `high = 3` |
| size | `3 - (-2) + 1 = 6`, and `6 > 100` is false, so go on |
| tally | 3 goes to slot 5, -2 to slot 0, 0 to slot 2, -2 to slot 0, so `counts = [2, 0, 1, 0, 0, 1]` |
| rebuild | slot 0 twice gives `-2, -2`; slot 2 gives `0`; slot 5 gives `3` |

For `[5, 1000000000]` the size is `999999996`, which is above 1000, so the function returns `null` before any `new Array`.

**Time complexity:** O(n) when it refuses; O(n + k) when it sorts, where `n` is `numbers.length` and `k` is the range size (at most `maxRangeSize`).

**Space complexity:** O(1) when it refuses; O(k) counters plus the O(n) output when it sorts.

**Edge cases:** An empty array returns `[]` (it has no range). A single number has a range of size 1. A size equal to `maxRangeSize` sorts; one more refuses.

**Additional test:** `sortIfRangeAllows([7], 1)` is `[7]` (also asserted above).

### Solution 30: One Digit Pass

```js
const assert = require('node:assert/strict');

function sortByDigit(numbers, place) {
  const counts = new Array(10).fill(0);
  for (const number of numbers) {
    counts[Math.floor(number / place) % 10] += 1;
  }
  for (let digit = 1; digit < 10; digit++) {
    counts[digit] += counts[digit - 1];
  }
  const output = new Array(numbers.length);
  for (let index = numbers.length - 1; index >= 0; index--) {
    const digit = Math.floor(numbers[index] / place) % 10;
    counts[digit] -= 1;
    output[counts[digit]] = numbers[index];
  }
  return output;
}

const input = [170, 45, 75, 90, 802, 24, 2, 66];
assert.deepEqual(sortByDigit(input, 1), [170, 90, 802, 2, 24, 45, 75, 66]);
assert.deepEqual(sortByDigit(input, 10), [802, 2, 24, 45, 66, 170, 75, 90]);
assert.deepEqual(sortByDigit([], 1), []);
assert.deepEqual(sortByDigit([5, 15, 25], 100), [5, 15, 25]); // additional test: every digit is 0, nothing moves
assert.deepEqual(input, [170, 45, 75, 90, 802, 24, 2, 66]);
console.log('Solution 30: all tests passed');
```

**Approach:** This is the stable counting sort with the key `Math.floor(number / place) % 10`, so the key range is always 0 to 9 and ten counters are enough. The pass puts the numbers in order of that one digit and keeps the original order inside each digit. A number is **not** fully sorted after one pass (`170` comes before `802`, and `2` after both): sorting happens only once every digit has had its pass, in the right order (Problem 31).

**Dry run:** `place = 1`. The ones digits are `0, 5, 5, 0, 2, 4, 2, 6`, the tally is `[2, 0, 2, 0, 1, 2, 1, 0, 0, 0]` and the prefix sums are `[2, 2, 4, 4, 5, 7, 8, 8, 8, 8]`.

| Number read (last to first) | digit | `counts[digit]` after `-= 1` | Slot |
|---|---|---|---|
| 66 | 6 | 7 | 7 |
| 2 | 2 | 3 | 3 |
| 24 | 4 | 4 | 4 |
| 802 | 2 | 2 | 2 |
| 90 | 0 | 1 | 1 |
| 75 | 5 | 6 | 6 |
| 45 | 5 | 5 | 5 |
| 170 | 0 | 0 | 0 |

Slots 0 to 7 hold `170, 90, 802, 2, 24, 45, 75, 66`.

**Time complexity:** O(n + 10), which is O(n), where `n` is `numbers.length`.

**Space complexity:** O(n + 10) auxiliary: the output and ten counters.

**Edge cases:** An empty array returns `[]`. A place beyond every number makes every digit 0, so the order is unchanged. The input array is not modified.

**Additional test:** `sortByDigit([5, 15, 25], 100)` is `[5, 15, 25]` (also asserted above).

### Solution 31: LSD Radix Sort

```js
const assert = require('node:assert/strict');

function stablePassByDigit(numbers, place) {
  const counts = new Array(10).fill(0);
  for (const number of numbers) {
    counts[Math.floor(number / place) % 10] += 1;
  }
  for (let digit = 1; digit < 10; digit++) {
    counts[digit] += counts[digit - 1];
  }
  const output = new Array(numbers.length);
  for (let index = numbers.length - 1; index >= 0; index--) {
    const digit = Math.floor(numbers[index] / place) % 10;
    counts[digit] -= 1;
    output[counts[digit]] = numbers[index];
  }
  return output;
}

function radixSortNumbers(numbers) {
  let biggest = 0;
  for (const number of numbers) {
    if (number > biggest) {
      biggest = number;
    }
  }
  let current = [...numbers];
  for (let place = 1; Math.floor(biggest / place) > 0; place *= 10) {
    current = stablePassByDigit(current, place);
  }
  return current;
}

const original = [31, 7, 22, 9, 40, 15];
assert.deepEqual(radixSortNumbers(original), [7, 9, 15, 22, 31, 40]);
assert.deepEqual(original, [31, 7, 22, 9, 40, 15]);
assert.deepEqual(radixSortNumbers([1000, 5, 999, 10]), [5, 10, 999, 1000]);
assert.deepEqual(radixSortNumbers([]), []);
assert.deepEqual(radixSortNumbers([0, 0]), [0, 0]);
assert.deepEqual(radixSortNumbers([100, 100, 1, 1]), [1, 1, 100, 100]); // additional test: duplicates
console.log('Solution 31: all tests passed');
```

**Approach:** Each pass is the stable pass of Problem 30. Going from the ones digit up, the list after the pass for place `p` is sorted by the number formed by the digits at place `p` and below. Stability is what carries the earlier work forward: numbers with the same digit at the new place stay in the order the earlier passes gave them. After the last pass, which handles the highest digit of the biggest number, the whole number has been considered, so the list is sorted. The loop condition `Math.floor(biggest / place) > 0` keeps going while the biggest number still has a digit at `place`.

**Dry run:** `[1000, 5, 999, 10]`, `biggest = 1000`, so there are 4 passes.

| Pass (`place`) | Digits read, in list order | List after the pass |
|---|---|---|
| 1 | 0, 5, 9, 0 | `[1000, 10, 5, 999]` |
| 10 | 0, 1, 0, 9 | `[1000, 5, 10, 999]` |
| 100 | 0, 0, 0, 9 | `[1000, 5, 10, 999]` |
| 1000 | 1, 0, 0, 0 | `[5, 10, 999, 1000]` |

The hundreds pass changes nothing, because the stable pass keeps equal digits in place; the thousands pass moves `1000` to the end.

**Time complexity:** O(d × (n + 10)), where `n` is `numbers.length` and `d` is the number of digits of the largest number.

**Space complexity:** O(n + 10) auxiliary: each pass builds an output array and ten counters.

**Edge cases:** An empty array and `[0, 0]` make no passes and return a copy. Duplicates stay together. A copy is made first, so the input stays unchanged.

**Additional test:** `radixSortNumbers([100, 100, 1, 1])` is `[1, 1, 100, 100]` (also asserted above).

### Solution 32: Radix Sort on Equal-Length Words

```js
const assert = require('node:assert/strict');

function radixSortEqualWords(words) {
  let current = [...words];
  if (current.length === 0) {
    return current;
  }
  const length = current[0].length;
  for (let position = length - 1; position >= 0; position--) {
    const counts = new Array(26).fill(0);
    for (const word of current) {
      counts[word.charCodeAt(position) - 97] += 1;
    }
    for (let letter = 1; letter < 26; letter++) {
      counts[letter] += counts[letter - 1];
    }
    const output = new Array(current.length);
    for (let index = current.length - 1; index >= 0; index--) {
      const letter = current[index].charCodeAt(position) - 97;
      counts[letter] -= 1;
      output[counts[letter]] = current[index];
    }
    current = output;
  }
  return current;
}

assert.deepEqual(
  radixSortEqualWords(['tab', 'bat', 'cat', 'act', 'tac', 'abc']),
  ['abc', 'act', 'bat', 'cat', 'tab', 'tac'],
);
assert.deepEqual(radixSortEqualWords(['b', 'a']), ['a', 'b']);
assert.deepEqual(radixSortEqualWords([]), []);
assert.deepEqual(radixSortEqualWords(['zz', 'za', 'az', 'aa']), ['aa', 'az', 'za', 'zz']); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** A position in the words plays the role of a digit place, and its 26 possible letters play the role of the digits 0 to 9. The passes go from the last position to the first, for the same reason as in number radix sort: the most important position (the first letter) must have the last word. Every pass is stable, so words that share a letter at the current position keep the order the earlier passes gave them.

**Dry run:** `['tab', 'bat', 'cat', 'act', 'tac', 'abc']`.

| Pass | Position | Letters read, in list order | List after the pass |
|---|---|---|---|
| 1 | 2 (last) | b, t, t, t, c, c | `tab, tac, abc, bat, cat, act` |
| 2 | 1 (middle) | a, a, b, a, a, c | `tab, tac, bat, cat, abc, act` |
| 3 | 0 (first) | t, t, b, c, a, a | `abc, act, bat, cat, tab, tac` |

**Time complexity:** O(L × (n + 26)), where `n` is `words.length` and `L` is the word length.

**Space complexity:** O(n + 26) auxiliary: one output array and 26 counters per pass.

**Edge cases:** An empty array returns `[]`. Words of length 1 need one pass. Equal words stay together in their original order. All words must have the same length; a shorter word would read a missing letter (Problem 41 removes that limit).

**Additional test:** `['zz', 'za', 'az', 'aa']` gives `['aa', 'az', 'za', 'zz']` (also asserted above).

### Solution 33: Fix the Wrong Starting Digit

```js
const assert = require('node:assert/strict');

function digitPass(numbers, place) {
  const counts = new Array(10).fill(0);
  for (const number of numbers) {
    counts[Math.floor(number / place) % 10] += 1;
  }
  for (let digit = 1; digit < 10; digit++) {
    counts[digit] += counts[digit - 1];
  }
  const output = new Array(numbers.length);
  for (let index = numbers.length - 1; index >= 0; index--) {
    const digit = Math.floor(numbers[index] / place) % 10;
    counts[digit] -= 1;
    output[counts[digit]] = numbers[index];
  }
  return output;
}

function radixSortFixed(numbers) {
  let biggest = 0;
  for (const number of numbers) {
    if (number > biggest) {
      biggest = number;
    }
  }
  let highestPlace = 1;
  while (highestPlace * 10 <= biggest) {
    highestPlace *= 10;
  }
  let current = numbers;
  for (let place = 1; place <= highestPlace; place *= 10) { // fixed: least significant digit first
    current = digitPass(current, place);
  }
  return current;
}

assert.deepEqual(radixSortFixed([21, 12, 22, 11]), [11, 12, 21, 22]);
assert.deepEqual(radixSortFixed([31, 7, 22, 9, 40, 15]), [7, 9, 15, 22, 31, 40]);
assert.deepEqual(radixSortFixed([]), []);
assert.deepEqual(radixSortFixed([802, 2, 170, 24]), [2, 24, 170, 802]); // additional test: three digits
console.log('Solution 33: all tests passed');
```

**Approach:** After a stable pass for place `p`, the list is sorted by the digits at `p` and below, and **only** the passes that come later can override that. So the digit that matters most has to be sorted last. The buggy loop ran from the highest place down to the ones place, so the ones digit had the last word: numbers ended up in the order of their last digit, with the tens digit only breaking ties. Running the places upward fixes it: only the loop header changes, and `digitPass` stays as it was.

**Dry run:** `[21, 12, 22, 11]`, with the buggy order and the fixed order.

| Pass | Buggy order (tens, then ones) | Fixed order (ones, then tens) |
|---|---|---|
| first | tens pass: `[12, 11, 21, 22]` | ones pass: `[21, 11, 12, 22]` |
| second | ones pass: `[11, 21, 12, 22]` | tens pass: `[11, 12, 21, 22]` |

The buggy result is sorted by the ones digit (1, 1, 2, 2) and no more.

**Time complexity:** O(d × (n + 10)), where `n` is `numbers.length` and `d` is the number of digits of the largest number.

**Space complexity:** O(n + 10) auxiliary per pass.

**Edge cases:** An empty array makes one pass over nothing and returns `[]`. A single-digit list needs one pass. A bug in the order only shows with two or more digit places, so tests need numbers of at least two digits.

**Additional test:** `radixSortFixed([802, 2, 170, 24])` is `[2, 24, 170, 802]` (also asserted above).

### Solution 34: Radix in Any Base

```js
const assert = require('node:assert/strict');

function radixSortInBase(numbers, base) {
  if (numbers.length === 0) {
    return { sorted: [], passes: 0 };
  }
  let biggest = 0;
  for (const number of numbers) {
    if (number > biggest) {
      biggest = number;
    }
  }
  let current = [...numbers];
  let passes = 0;
  let place = 1;
  do {
    const counts = new Array(base).fill(0);
    for (const number of current) {
      counts[Math.floor(number / place) % base] += 1;
    }
    for (let digit = 1; digit < base; digit++) {
      counts[digit] += counts[digit - 1];
    }
    const output = new Array(current.length);
    for (let index = current.length - 1; index >= 0; index--) {
      const digit = Math.floor(current[index] / place) % base;
      counts[digit] -= 1;
      output[counts[digit]] = current[index];
    }
    current = output;
    passes += 1;
    place *= base;
  } while (Math.floor(biggest / place) > 0);
  return { sorted: current, passes };
}

const input = [170, 45, 75, 90, 802, 24, 2, 66];
const expected = [2, 24, 45, 66, 75, 90, 170, 802];
assert.deepEqual(radixSortInBase(input, 10), { sorted: expected, passes: 3 });
assert.deepEqual(radixSortInBase(input, 256), { sorted: expected, passes: 2 });
assert.deepEqual(radixSortInBase(input, 2), { sorted: expected, passes: 10 });
assert.deepEqual(radixSortInBase([], 10), { sorted: [], passes: 0 });
assert.deepEqual(radixSortInBase([13, 2, 9, 6], 4), { sorted: [2, 6, 9, 13], passes: 2 }); // additional test
assert.deepEqual(radixSortInBase([0, 0], 10), { sorted: [0, 0], passes: 1 });
console.log('Solution 34: all tests passed');
```

**Approach:** The program of Problem 31 uses the number 10 in three places: the size of the counters, the divisor of the digit formula and the factor that grows `place`. Replacing all three by `base` gives radix sort in any base. A `do ... while` loop makes at least one pass, as the problem asks, and stops once `place` has moved past the biggest number. The base is a trade-off: base 2 needs 10 passes of 2 counters for 802, base 256 needs 2 passes of 256 counters. The work is about `passes × (n + base)`.

**Dry run:** `[13, 2, 9, 6]` in base 4 (`13 = 31`, `2 = 02`, `9 = 21`, `6 = 12` in base 4).

| Pass | `place` | Digits `Math.floor(x / place) % 4`, in list order | List after the pass | `place` after `*= 4` |
|---|---|---|---|---|
| 1 | 1 | 1, 2, 1, 2 | `[13, 9, 2, 6]` | 4 |
| 2 | 4 | 3, 2, 0, 1 | `[2, 6, 9, 13]` | 16 |

After the second pass `Math.floor(13 / 16)` is 0, so the loop stops with `passes = 2`.

**Time complexity:** O(p × (n + base)), where `n` is `numbers.length` and `p` is the number of passes (the digits of the largest number in that base).

**Space complexity:** O(n + base) auxiliary per pass.

**Edge cases:** An empty array returns no passes. `[0, 0]` makes exactly one pass. The base must be at least 2: a base of 1 would never move `place` past the biggest number.

**Additional test:** `radixSortInBase([13, 2, 9, 6], 4)` gives `{ sorted: [2, 6, 9, 13], passes: 2 }` (also asserted above).

### Solution 35: Negatives Before Radix

```js
const assert = require('node:assert/strict');

function radixSortWithNegatives(numbers) {
  if (numbers.length === 0) {
    return [];
  }
  let low = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
  }
  let current = [];
  let biggest = 0;
  for (const number of numbers) {
    const shifted = number - low;
    current.push(shifted);
    if (shifted > biggest) {
      biggest = shifted;
    }
  }
  for (let place = 1; Math.floor(biggest / place) > 0; place *= 10) {
    const counts = new Array(10).fill(0);
    for (const value of current) {
      counts[Math.floor(value / place) % 10] += 1;
    }
    for (let digit = 1; digit < 10; digit++) {
      counts[digit] += counts[digit - 1];
    }
    const output = new Array(current.length);
    for (let index = current.length - 1; index >= 0; index--) {
      const digit = Math.floor(current[index] / place) % 10;
      counts[digit] -= 1;
      output[counts[digit]] = current[index];
    }
    current = output;
  }
  const sorted = [];
  for (const value of current) {
    sorted.push(value + low);
  }
  return sorted;
}

assert.deepEqual(radixSortWithNegatives([4, -7, 12, -3]), [-7, -3, 4, 12]);
assert.deepEqual(radixSortWithNegatives([-500000000, 500000000, 3]), [-500000000, 3, 500000000]);
assert.deepEqual(radixSortWithNegatives([]), []);
assert.deepEqual(radixSortWithNegatives([-5, -5]), [-5, -5]);
assert.deepEqual(radixSortWithNegatives([9, 1, 5]), [1, 5, 9]); // additional test: nothing negative
console.log('Solution 35: all tests passed');
```

**Approach:** The digits of a negative number are not usable, but a shift fixes that: subtracting the smallest number `low` from every number makes the smallest value 0 and every other value positive, and it keeps the order of every pair. So the shifted numbers can be sorted with the ordinary radix passes, and adding `low` back restores the original values. Counting sort with the same offset would need `high - low + 1` counters, about a billion for the second test, whereas radix sort needs 10 passes of 10 counters.

**Dry run:** `[4, -7, 12, -3]`, `low = -7`.

| Step | List |
|---|---|
| shifted (`number - low`) | `[11, 0, 19, 4]`, `biggest = 19`, so 2 passes |
| ones pass (digits 1, 0, 9, 4) | `[0, 11, 4, 19]` |
| tens pass (digits 0, 1, 0, 1) | `[0, 4, 11, 19]` |
| shifted back (`value + low`) | `[-7, -3, 4, 12]` |

**Time complexity:** O(n + d × (n + 10)), where `n` is `numbers.length` and `d` is the number of digits of the largest shifted number (at most 10 here).

**Space complexity:** O(n + 10) auxiliary: the shifted copy, each pass's output and ten counters.

**Edge cases:** An empty array returns `[]`. When every number is equal, every shifted value is 0 and no pass is needed. When nothing is negative, the shift is by the smallest value, which keeps the numbers small and is still correct.

**Additional test:** `radixSortWithNegatives([9, 1, 5])` is `[1, 5, 9]` (also asserted above).

### Solution 36: Group Letters by How Often

```js
const assert = require('node:assert/strict');

function lettersByCount(text) {
  const letterCounts = new Array(26).fill(0);
  for (let position = 0; position < text.length; position++) {
    letterCounts[text.charCodeAt(position) - 97] += 1;
  }
  const groups = [];
  for (let count = 0; count <= text.length; count++) {
    groups.push([]);
  }
  for (let slot = 0; slot < 26; slot++) {
    if (letterCounts[slot] > 0) {
      groups[letterCounts[slot]].push(String.fromCharCode(97 + slot));
    }
  }
  return groups;
}

assert.deepEqual(lettersByCount('banana'), [[], ['b'], ['n'], ['a'], [], [], []]);
assert.deepEqual(lettersByCount('aab'), [[], ['b'], ['a'], []]);
assert.deepEqual(lettersByCount(''), [[]]);
const groups = lettersByCount('mississippi');
assert.equal(groups.length, 12);
assert.deepEqual(groups[4], ['i', 's']); // additional test: equal counts stay in alphabet order
assert.deepEqual(groups[1], ['m']);
console.log('Solution 36: all tests passed');
```

**Approach:** Counting sort works twice here. The first tally turns the text into 26 letter counts. Those counts are whole numbers between 1 and `text.length`, so a second table indexed by **count** can sort the letters: bucket `c` collects the letters that occur `c` times. The letters are added while walking the alphabet from `a` to `z`, so inside a bucket they are already in alphabetical order, with no comparison. Walking the buckets from the last to the first would list letters from the most frequent to the least.

**Dry run:** `text = 'banana'`. The letter counts are 3 for `a`, 1 for `b` and 2 for `n`; there are 7 empty buckets (0 to 6) at the start.

| `slot` | Letter | `letterCounts[slot]` | Bucket that receives it |
|---|---|---|---|
| 0 | a | 3 | `groups[3]` gets `'a'` |
| 1 | b | 1 | `groups[1]` gets `'b'` |
| 2 to 12 | c to m | 0 | nothing |
| 13 | n | 2 | `groups[2]` gets `'n'` |
| 14 to 25 | o to z | 0 | nothing |

**Time complexity:** O(n + 26 + n), which is O(n), where `n` is `text.length` (the tally, the `n + 1` empty buckets and the walk over 26 letters).

**Space complexity:** O(n) for the buckets, because there is one per possible count; O(1) for the 26 counters.

**Edge cases:** An empty text gives `[[]]`: one bucket for count 0. A letter that does not occur appears in no bucket. Bucket 0 is always empty.

**Additional test:** For `'mississippi'`, bucket 4 is `['i', 's']` and bucket 1 is `['m']` (also asserted above).

### Solution 37: Frequency Then Value

```js
const assert = require('node:assert/strict');

function stableSortBy(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

function sortByFrequencyThenValue(numbers, maxValue) {
  const total = numbers.length;
  const frequency = new Array(maxValue + 1).fill(0);
  for (const number of numbers) {
    frequency[number] += 1;
  }
  const byValue = stableSortBy(numbers, (number) => number, maxValue);
  return stableSortBy(byValue, (number) => total - frequency[number], total);
}

assert.deepEqual(sortByFrequencyThenValue([4, 6, 2, 6, 4, 4, 1], 6), [4, 4, 4, 6, 6, 1, 2]);
assert.deepEqual(sortByFrequencyThenValue([3, 1, 2], 3), [1, 2, 3]);
assert.deepEqual(sortByFrequencyThenValue([], 5), []);
assert.deepEqual(sortByFrequencyThenValue([5, 5, 2, 2, 9], 9), [2, 2, 5, 5, 9]); // additional test: tie on 2 and 5
console.log('Solution 37: all tests passed');
```

**Approach:** The final order has two levels: frequency first, value second. With stable passes the least important key goes first. Pass 1 sorts by value. Pass 2 sorts by `total - frequency`, so the most frequent number gets the smallest key, and because the pass is stable, numbers with the same frequency stay in the value order from pass 1. This is the idea behind radix sort: the key that matters most is applied last. Every frequency is between 1 and `total`, so the keys fit in `total + 1` counters.

**Dry run:** `numbers = [4, 6, 2, 6, 4, 4, 1]`, `total = 7`. Frequencies: 4 occurs 3 times, 6 twice, 1 and 2 once.

| Step | Keys, in list order | List afterwards |
|---|---|---|
| pass 1, key = value | 4, 6, 2, 6, 4, 4, 1 | `[1, 2, 4, 4, 4, 6, 6]` |
| pass 2, key = `7 - frequency` | 6, 6, 4, 4, 4, 5, 5 | `[4, 4, 4, 6, 6, 1, 2]` |

In pass 2 the key 4 (for number 4) is the smallest, then 5 (for 6), then the two 6s (for 1 and 2) in the value order that pass 1 gave them.

**Time complexity:** O(n + k), where `n` is `numbers.length` and `k = maxValue + 1` (the second pass uses `n + 1` counters).

**Space complexity:** O(n + k) auxiliary: the outputs of the two passes and the counters.

**Edge cases:** An empty array returns `[]` (both passes are harmless on nothing). When every number occurs once, the order is simply ascending. Equal numbers always end up next to each other.

**Additional test:** `sortByFrequencyThenValue([5, 5, 2, 2, 9], 9)` is `[2, 2, 5, 5, 9]` (also asserted above): the tied numbers 2 and 5 follow value order, and the rarer 9 comes last.

### Solution 38: Bucket Sort for Fractions

```js
const assert = require('node:assert/strict');

function insertionSort(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
}

function bucketSortFractions(values, bucketCount) {
  const buckets = [];
  for (let index = 0; index < bucketCount; index++) {
    buckets.push([]);
  }
  for (const value of values) {
    buckets[Math.floor(value * bucketCount)].push(value);
  }
  const result = [];
  for (const bucket of buckets) {
    insertionSort(bucket);
    for (const value of bucket) {
      result.push(value);
    }
  }
  return result;
}

assert.deepEqual(bucketSortFractions([0.42, 0.07, 0.99, 0.5, 0.45, 0.01], 4), [0.01, 0.07, 0.42, 0.45, 0.5, 0.99]);
assert.deepEqual(bucketSortFractions([0.3, 0.3, 0.1], 1), [0.1, 0.3, 0.3]);
assert.deepEqual(bucketSortFractions([], 5), []);
assert.deepEqual(bucketSortFractions([0, 0.999], 3), [0, 0.999]); // additional test: both ends of [0, 1)
console.log('Solution 38: all tests passed');
```

**Approach:** The range `[0, 1)` is cut into `bucketCount` equal slices. `Math.floor(value * bucketCount)` names the slice, and because `value < 1` the index never reaches `bucketCount`. Every value of bucket 0 is smaller than every value of bucket 1, and so on, so nothing needs comparing **between** buckets. Within a bucket, a handful of values are ordered by insertion sort, and joining the buckets gives the sorted list. The scatter is O(n); the finishing cost depends on how evenly the values spread.

**Dry run:** `[0.42, 0.07, 0.99, 0.5, 0.45, 0.01]`, 4 buckets.

| Value read | `Math.floor(value * 4)` | Buckets after scattering it (0, 1, 2, 3) |
|---|---|---|
| 0.42 | 1 | `[]`, `[0.42]`, `[]`, `[]` |
| 0.07 | 0 | `[0.07]`, `[0.42]`, `[]`, `[]` |
| 0.99 | 3 | `[0.07]`, `[0.42]`, `[]`, `[0.99]` |
| 0.5 | 2 | `[0.07]`, `[0.42]`, `[0.5]`, `[0.99]` |
| 0.45 | 1 | `[0.07]`, `[0.42, 0.45]`, `[0.5]`, `[0.99]` |
| 0.01 | 0 | `[0.07, 0.01]`, `[0.42, 0.45]`, `[0.5]`, `[0.99]` |

Insertion sort turns bucket 0 into `[0.01, 0.07]`; the others are already in order. Joining gives `0.01, 0.07, 0.42, 0.45, 0.5, 0.99`.

**Time complexity:** O(n + m) on evenly spread data, where `n` is `values.length` and `m` is `bucketCount`. If all values land in one bucket, insertion sort makes it O(n²).

**Space complexity:** O(n + m) auxiliary: the buckets and the result.

**Edge cases:** An empty array returns `[]` (with `m` empty buckets). One bucket reduces the algorithm to insertion sort. The value 0 goes to bucket 0, and `0.999` goes to the last bucket.

**Additional test:** `bucketSortFractions([0, 0.999], 3)` is `[0, 0.999]` (also asserted above).

### Solution 39: Fullest Bucket

```js
const assert = require('node:assert/strict');

function fullestBucket(values, low, high, bucketCount) {
  if (values.length === 0) {
    return -1;
  }
  const counts = new Array(bucketCount).fill(0);
  for (const value of values) {
    let index = Math.floor(((value - low) * bucketCount) / (high - low));
    if (index === bucketCount) {
      index = bucketCount - 1;
    }
    counts[index] += 1;
  }
  let fullest = 0;
  for (let index = 1; index < bucketCount; index++) {
    if (counts[index] > counts[fullest]) {
      fullest = index;
    }
  }
  return fullest;
}

assert.equal(fullestBucket([12, 18, 15, 3, 14, 19], 0, 20, 4), 3);
assert.equal(fullestBucket([1, 2, 3, 9, 10], 0, 10, 5), 1);
assert.equal(fullestBucket([10, 10], 0, 10, 5), 4);
assert.equal(fullestBucket([], 0, 10, 5), -1);
assert.equal(fullestBucket([105, 150, 190, 199], 100, 200, 4), 3); // additional test: range not starting at 0
console.log('Solution 39: all tests passed');
```

**Approach:** Shift the value by `low` and scale it by `bucketCount / (high - low)`, then drop the fraction: that is the bucket index. The product is computed first and the division last, to avoid rounding errors such as `0.75 * 4`. Only `high` itself would reach `bucketCount`, so it is moved into the last bucket. Then one scan of the counters finds the largest, and comparing with a strict `>` keeps the **first** bucket among equals, which is the smaller index.

**Dry run:** `values = [1, 2, 3, 9, 10]`, `low = 0`, `high = 10`, `bucketCount = 5`.

| Value | `(value - low) * 5 / 10` | `Math.floor` | Index used | `counts` afterwards |
|---|---|---|---|---|
| 1 | 0.5 | 0 | 0 | 1 0 0 0 0 |
| 2 | 1 | 1 | 1 | 1 1 0 0 0 |
| 3 | 1.5 | 1 | 1 | 1 2 0 0 0 |
| 9 | 4.5 | 4 | 4 | 1 2 0 0 1 |
| 10 | 5 | 5 | 4 (clamped) | 1 2 0 0 2 |

Scanning: `fullest` starts at 0, moves to 1 (2 is more than 1), and stays at 1 for bucket 4 (2 is not more than 2). The answer is 1.

**Time complexity:** O(n + m), where `n` is `values.length` and `m` is `bucketCount`.

**Space complexity:** O(m) auxiliary counters.

**Edge cases:** No values returns `-1`. The value `high` is clamped into the last bucket. A range that does not start at 0 works through `value - low`.

**Additional test:** `fullestBucket([105, 150, 190, 199], 100, 200, 4)` is `3` (also asserted above): 190 and 199 share bucket 3.

### Solution 40: Relative Order Sort

```js
const assert = require('node:assert/strict');

function relativeOrderSort(numbers, template) {
  const counts = new Array(1001).fill(0);
  for (const number of numbers) {
    counts[number] += 1;
  }
  const result = [];
  for (const value of template) {
    for (let copy = 0; copy < counts[value]; copy++) {
      result.push(value);
    }
    counts[value] = 0;
  }
  for (let value = 0; value <= 1000; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      result.push(value);
    }
  }
  return result;
}

assert.deepEqual(
  relativeOrderSort([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]),
  [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19],
);
assert.deepEqual(relativeOrderSort([5, 1, 5], []), [1, 5, 5]);
assert.deepEqual(relativeOrderSort([4, 4], [9, 4]), [4, 4]);
assert.deepEqual(relativeOrderSort([], [3, 1]), []);
assert.deepEqual(relativeOrderSort([0, 1000, 7], [1000]), [1000, 0, 7]); // additional test: the largest allowed value
console.log('Solution 40: all tests passed');
```

**Approach:** The tally records how many times each value occurs. The template is a list of slots to read **first**, in the template's own order, and each time a slot is read its counter is set to 0 so that the later ascending walk does not write that value again. The second walk, over slots 0 to 1000, writes whatever is left, in ascending order. The template never has to be compared with the numbers: it is only used to choose which counter to read next.

**Dry run:** `numbers = [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19]`. The tally has `counts[2] = 3`, `counts[3] = 2`, and 1 for each of `1, 4, 6, 7, 9, 19`.

| Step | Value read | Pushed | `result` afterwards |
|---|---|---|---|
| template | 2 | 2, 2, 2 | `2 2 2` |
| template | 1 | 1 | `2 2 2 1` |
| template | 4 | 4 | `2 2 2 1 4` |
| template | 3 | 3, 3 | `2 2 2 1 4 3 3` |
| template | 9 | 9 | `2 2 2 1 4 3 3 9` |
| template | 6 | 6 | `2 2 2 1 4 3 3 9 6` |
| walk 0..1000 | 7 | 7 | `... 6 7` |
| walk 0..1000 | 19 | 19 | `2 2 2 1 4 3 3 9 6 7 19` |

**Time complexity:** O(n + t + k), where `n` is `numbers.length`, `t` is `template.length` and `k = 1001` is the number of counters.

**Space complexity:** O(k) auxiliary counters, plus the O(n) output.

**Edge cases:** An empty template gives plain ascending order. A template value that never occurs writes nothing. Empty `numbers` gives `[]`. The value 1000 has a counter (slot 1000).

**Additional test:** `relativeOrderSort([0, 1000, 7], [1000])` is `[1000, 0, 7]` (also asserted above).

### Solution 41: Radix Sort for Words of Any Length

```js
const assert = require('node:assert/strict');

// Digit 0 means "no letter here"; 'a' is 1 and 'z' is 26.
function digitAt(word, position) {
  if (position >= word.length) {
    return 0;
  }
  return word.charCodeAt(position) - 96;
}

function radixSortWords(words) {
  let longest = 0;
  for (const word of words) {
    if (word.length > longest) {
      longest = word.length;
    }
  }
  let current = [...words];
  for (let position = longest - 1; position >= 0; position--) {
    const counts = new Array(27).fill(0);
    for (const word of current) {
      counts[digitAt(word, position)] += 1;
    }
    for (let digit = 1; digit < 27; digit++) {
      counts[digit] += counts[digit - 1];
    }
    const output = new Array(current.length);
    for (let index = current.length - 1; index >= 0; index--) {
      const digit = digitAt(current[index], position);
      counts[digit] -= 1;
      output[counts[digit]] = current[index];
    }
    current = output;
  }
  return current;
}

const original = ['bat', 'ba', 'apple', 'a', 'b'];
assert.deepEqual(radixSortWords(original), ['a', 'apple', 'b', 'ba', 'bat']);
assert.deepEqual(original, ['bat', 'ba', 'apple', 'a', 'b']);
assert.deepEqual(radixSortWords(['dog', 'do', 'door', 'd']), ['d', 'do', 'dog', 'door']);
assert.deepEqual(radixSortWords([]), []);
assert.deepEqual(radixSortWords(['', 'a', '']), ['', '', 'a']);
assert.deepEqual(radixSortWords(['zz', 'z', 'zz']), ['z', 'zz', 'zz']); // additional test: a prefix and a duplicate
console.log('Solution 41: all tests passed');
```

**Approach:** This is the stable pass of Problem 32, run once per letter position. The new part is `digitAt`: a word that has no letter at the position gets digit 0, which is smaller than the digit of `a`, so a word that ends early is placed ahead of longer words that share its start (`'b'` before `'ba'`). The passes run from the last position of the longest word down to position 0. Each pass is stable, so the first letter, which has the last pass, decides the main order, and the earlier passes decide ties, exactly as the ones digit does in number radix sort.

**Dry run:** `['bat', 'ba', 'apple', 'a', 'b']`, `longest = 5`, so positions 4 down to 0.

| Position | Digits, in list order | List after the pass |
|---|---|---|
| 4 | 0, 0, 5, 0, 0 | `bat, ba, a, b, apple` |
| 3 | 0, 0, 0, 0, 12 | `bat, ba, a, b, apple` |
| 2 | 20, 0, 0, 0, 16 | `ba, a, b, apple, bat` |
| 1 | 1, 0, 0, 16, 1 | `a, b, ba, bat, apple` |
| 0 | 1, 2, 2, 2, 1 | `a, apple, b, ba, bat` |

**Time complexity:** O(L × (n + 27)), where `n` is `words.length` and `L` is the length of the longest word.

**Space complexity:** O(n + 27) auxiliary: the output array and the 27 counters of one pass (each pass replaces the previous list).

**Edge cases:** An empty array has `longest = 0`, so no pass runs and a copy is returned. Empty strings get digit 0 everywhere, so they come first. A word that is a prefix of another comes before it.

**Additional test:** `radixSortWords(['zz', 'z', 'zz'])` is `['z', 'zz', 'zz']` (also asserted above).

### Solution 42: Linear Sort up to n Squared

```js
const assert = require('node:assert/strict');

function stablePassByKey(items, keyOf, counterCount) {
  const counts = new Array(counterCount).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  for (let key = 1; key < counterCount; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

function sortUpToNSquared(numbers) {
  const base = numbers.length;
  if (base === 0) {
    return [];
  }
  const byLowDigit = stablePassByKey(numbers, (number) => number % base, base);
  return stablePassByKey(byLowDigit, (number) => Math.floor(number / base), base);
}

assert.deepEqual(sortUpToNSquared([15, 3, 8, 0, 12, 7]), [0, 3, 7, 8, 12, 15]);
assert.deepEqual(sortUpToNSquared([8, 0, 3, 8]), [0, 3, 8, 8]);
assert.deepEqual(sortUpToNSquared([0]), [0]);
assert.deepEqual(sortUpToNSquared([]), []);
assert.deepEqual(sortUpToNSquared([24, 0, 13, 7, 24]), [0, 7, 13, 24, 24]); // additional test: n = 5, numbers below 25
console.log('Solution 42: all tests passed');
```

**Approach:** A number below `n * n` has exactly two digits in base `n`: `number % n` (the low digit) and `Math.floor(number / n)` (the high digit), both between 0 and `n - 1`. So each pass needs only `n` counters. Sorting by the low digit first and then, with a stable pass, by the high digit is LSD radix sort with base `n`. The base is chosen to match the data: base 10 would need up to 6 passes for numbers below a million, while base `n = 1000` needs 2, and each pass costs about `n` for the items plus `n` for the counters. In general, numbers below `n^c` need `c` passes in base `n`.

**Dry run:** `numbers = [15, 3, 8, 0, 12, 7]`, `base = 6`.

| Pass | Keys, in list order | List after the pass |
|---|---|---|
| 1, low digit (`% 6`) | 3, 3, 2, 0, 0, 1 | `[0, 12, 7, 8, 15, 3]` |
| 2, high digit (`/ 6`) | 0, 2, 1, 1, 2, 0 | `[0, 3, 7, 8, 12, 15]` |

**Time complexity:** O(n), where `n` is `numbers.length`: two passes, each about `n + n` steps for the tally, the prefix sums and the placement.

**Space complexity:** O(n) auxiliary: `n` counters plus an output array per pass.

**Edge cases:** An empty array returns early, because base 0 would make `% 0` give `NaN`. With one number the base is 1 and that number must be 0. Duplicates stay together because the passes are stable.

**Additional test:** `sortUpToNSquared([24, 0, 13, 7, 24])` is `[0, 7, 13, 24, 24]` (also asserted above).

### Solution 43: Sort a Permutation in Place

```js
const assert = require('node:assert/strict');

function sortPermutationInPlace(numbers) {
  let swaps = 0;
  for (let index = 0; index < numbers.length; index++) {
    while (numbers[index] !== index + 1) {
      const target = numbers[index] - 1;
      const displaced = numbers[target];
      numbers[target] = numbers[index];
      numbers[index] = displaced;
      swaps += 1;
    }
  }
  return swaps;
}

const first = [3, 1, 4, 2];
assert.equal(sortPermutationInPlace(first), 3);
assert.deepEqual(first, [1, 2, 3, 4]);
const reversed = [5, 4, 3, 2, 1];
assert.equal(sortPermutationInPlace(reversed), 2);
assert.deepEqual(reversed, [1, 2, 3, 4, 5]);
const sorted = [1, 2, 3];
assert.equal(sortPermutationInPlace(sorted), 0);
assert.deepEqual(sorted, [1, 2, 3]);
assert.equal(sortPermutationInPlace([]), 0);
const pairs = [2, 1, 4, 3]; // additional test: two separate swaps
assert.equal(sortPermutationInPlace(pairs), 2);
assert.deepEqual(pairs, [1, 2, 3, 4]);
console.log('Solution 43: all tests passed');
```

**Approach:** In a permutation of `1` to `n` the value tells exactly where it belongs: slot `value - 1`. So the array is its own table and no counters are needed. At each index, as long as the value there is not `index + 1`, swap it into its own slot. A `while` is needed rather than an `if`, because the swap brings a different value to this index, and that one may also be misplaced. Every swap puts one value in its final slot for good, so there are at most `n - 1` swaps in total, even though a loop sits inside a loop.

**Dry run:** `[3, 1, 4, 2]`.

| Index | Value there | Target slot | Array after the swap | `swaps` |
|---|---|---|---|---|
| 0 | 3 | 2 | `[4, 1, 3, 2]` | 1 |
| 0 | 4 | 3 | `[2, 1, 3, 4]` | 2 |
| 0 | 2 | 1 | `[1, 2, 3, 4]` | 3 |
| 0 | 1 | none (1 is `0 + 1`) | unchanged | 3 |
| 1, 2, 3 | 2, 3, 4 | none | unchanged | 3 |

**Time complexity:** O(n), where `n` is `numbers.length`: `n` checks plus at most `n - 1` swaps.

**Space complexity:** O(1) auxiliary: one temporary variable for the swap, and no counters.

**Edge cases:** An empty or already sorted array makes 0 swaps. A value repeated or missing would make a `while` loop swap two equal values forever, which is why the problem promises a permutation.

**Additional test:** `[2, 1, 4, 3]` needs 2 swaps and becomes `[1, 2, 3, 4]` (also asserted above).

### Solution 44: Maximum Gap by Buckets

```js
const assert = require('node:assert/strict');

function maximumGap(numbers) {
  const count = numbers.length;
  if (count < 2) {
    return 0;
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const number of numbers) {
    if (number < low) {
      low = number;
    }
    if (number > high) {
      high = number;
    }
  }
  const bucketSize = Math.max(1, Math.floor((high - low) / (count - 1)));
  const bucketCount = Math.floor((high - low) / bucketSize) + 1;
  const bucketMin = new Array(bucketCount).fill(null);
  const bucketMax = new Array(bucketCount).fill(null);
  for (const number of numbers) {
    const slot = Math.floor((number - low) / bucketSize);
    if (bucketMin[slot] === null || number < bucketMin[slot]) {
      bucketMin[slot] = number;
    }
    if (bucketMax[slot] === null || number > bucketMax[slot]) {
      bucketMax[slot] = number;
    }
  }
  let biggestGap = 0;
  let previousMax = low;
  for (let slot = 0; slot < bucketCount; slot++) {
    if (bucketMin[slot] === null) {
      continue;
    }
    if (bucketMin[slot] - previousMax > biggestGap) {
      biggestGap = bucketMin[slot] - previousMax;
    }
    previousMax = bucketMax[slot];
  }
  return biggestGap;
}

assert.equal(maximumGap([3, 6, 9, 1]), 3);
assert.equal(maximumGap([100, 3, 2, 3, 40, 50]), 50);
assert.equal(maximumGap([5, 5, 5]), 0);
assert.equal(maximumGap([10]), 0);
assert.equal(maximumGap([]), 0);
assert.equal(maximumGap([1, 10000000]), 9999999); // additional test: two far-apart numbers
console.log('Solution 44: all tests passed');
```

**Approach:** The `n - 1` gaps of the sorted array add up to `high - low`, so the biggest gap is at least their average, and therefore at least `bucketSize`. Two numbers in the same bucket differ by less than `bucketSize`, so they can never form the biggest gap (pigeonhole). That means only the **largest number of one non-empty bucket and the smallest number of the next non-empty bucket** need comparing, and empty buckets are skipped. Each bucket therefore stores just a minimum and a maximum, and nothing is sorted.

**Dry run:** `[3, 6, 9, 1]`: `low = 1`, `high = 9`, `bucketSize = 2`, `bucketCount = 5`. The buckets are `Math.floor((number - 1) / 2)`: 3 goes to 1, 6 to 2, 9 to 4 and 1 to 0.

| Bucket | Holds (min, max) | `min - previousMax` | `biggestGap` | `previousMax` |
|---|---|---|---|---|
| 0 | 1, 1 | 1 - 1 = 0 | 0 | 1 |
| 1 | 3, 3 | 3 - 1 = 2 | 2 | 3 |
| 2 | 6, 6 | 6 - 3 = 3 | 3 | 6 |
| 3 | empty | skipped | 3 | 6 |
| 4 | 9, 9 | 9 - 6 = 3 | 3 | 9 |

**Time complexity:** O(n), where `n` is `numbers.length`: one scan for `low` and `high`, one scatter, and a walk over at most about `2n` buckets.

**Space complexity:** O(n) auxiliary: the two bucket arrays.

**Edge cases:** Fewer than two numbers gives 0. When all numbers are equal, `bucketSize` is 1, one bucket holds everything and the gap is 0. The largest number lands in the last bucket, never past it.

**Additional test:** `maximumGap([1, 10000000])` is `9999999` (also asserted above): only two buckets are used, however far apart the numbers are.

### Solution 45: H-Index by Counting

```js
const assert = require('node:assert/strict');

function hIndexByCounting(citations) {
  const paperCount = citations.length;
  const counts = new Array(paperCount + 1).fill(0);
  for (const citation of citations) {
    counts[Math.min(citation, paperCount)] += 1;
  }
  let papersAtLeast = 0;
  for (let hValue = paperCount; hValue >= 1; hValue--) {
    papersAtLeast += counts[hValue];
    if (papersAtLeast >= hValue) {
      return hValue;
    }
  }
  return 0;
}

assert.equal(hIndexByCounting([3, 0, 6, 1, 5]), 3);
assert.equal(hIndexByCounting([1, 3, 1]), 1);
assert.equal(hIndexByCounting([100]), 1);
assert.equal(hIndexByCounting([0, 0]), 0);
assert.equal(hIndexByCounting([]), 0);
assert.equal(hIndexByCounting([9, 9, 9, 9]), 4); // additional test: every paper is cited a lot
console.log('Solution 45: all tests passed');
```

**Approach:** For any `h` up to `n`, a paper has "at least `h` citations" exactly when its **capped** count is at least `h`, so capping at `n` loses nothing and keeps the table at `n + 1` counters whatever the citation numbers are. Walking from `n` downwards, `papersAtLeast` is the number of papers with at least `h` citations (a suffix sum of the counters). The first `h` for which that number reaches `h` is the largest valid one, because every larger `h` has already failed.

**Dry run:** `citations = [3, 0, 6, 1, 5]`, `paperCount = 5`. Capped: `3, 0, 5, 1, 5`, so `counts = [1, 1, 0, 1, 0, 2]`.

| `hValue` | `counts[hValue]` | `papersAtLeast` | `papersAtLeast >= hValue`? |
|---|---|---|---|
| 5 | 2 | 2 | no |
| 4 | 0 | 2 | no |
| 3 | 1 | 3 | yes, return 3 |

**Time complexity:** O(n), where `n` is `citations.length`: one tally and one walk over `n + 1` counters.

**Space complexity:** O(n) auxiliary: the `n + 1` counters.

**Edge cases:** An empty array skips the loop and returns 0. When no paper has a citation, no `h >= 1` passes and the answer is 0. One paper with a million citations is capped to 1, so the answer is 1.

**Additional test:** `hIndexByCounting([9, 9, 9, 9])` is `4` (also asserted above).

### Solution 46: Live Score Board

```js
const assert = require('node:assert/strict');

class ScoreBoard {
  constructor(maxScore) {
    this.maxScore = maxScore;
    this.counts = new Array(maxScore + 1).fill(0);
    this.total = 0;
  }

  add(score) {
    if (!Number.isInteger(score) || score < 0 || score > this.maxScore) {
      throw new RangeError('score must be a whole number from 0 to ' + this.maxScore);
    }
    this.counts[score] += 1;
    this.total += 1;
  }

  kthBest(rank) {
    if (rank < 1 || rank > this.total) {
      return -1;
    }
    let seen = 0;
    for (let score = this.maxScore; score >= 0; score--) {
      seen += this.counts[score];
      if (seen >= rank) {
        return score;
      }
    }
    return -1;
  }

  countAtLeast(score) {
    let result = 0;
    for (let slot = Math.max(score, 0); slot <= this.maxScore; slot++) {
      result += this.counts[slot];
    }
    return result;
  }
}

const board = new ScoreBoard(100);
board.add(70);
board.add(95);
board.add(70);
board.add(88);
assert.equal(board.kthBest(1), 95);
assert.equal(board.kthBest(3), 70);
assert.equal(board.kthBest(4), 70);
assert.equal(board.kthBest(5), -1);
assert.equal(board.kthBest(0), -1);
assert.equal(board.countAtLeast(80), 2);
assert.equal(board.countAtLeast(0), 4);
assert.equal(board.countAtLeast(101), 0);
assert.throws(() => board.add(101), RangeError);
assert.throws(() => board.add(7.5), RangeError); // additional test: a fraction is refused too
assert.equal(board.kthBest(4), 70); // the refused scores were not counted
assert.equal(new ScoreBoard(10).kthBest(1), -1);
console.log('Solution 46: all tests passed');
```

**Approach:** The object keeps the counter array and the number of scores between calls, so `add` is one increment. `kthBest` is Problem 27 turned upside down: start at the top slot and add counters to a running total until it reaches `rank`; the slot where that happens is the answer, and no sorted list ever exists. The check in `add` happens **before** any counting: a score outside the range would otherwise write to a slot that is not there, which gives `NaN` or a stray property instead of an error, and the board would silently become wrong.

**Dry run:** after `add(70)`, `add(95)`, `add(70)`, `add(88)` the counters are `counts[70] = 2`, `counts[88] = 1`, `counts[95] = 1`, and `total = 4`. Call `kthBest(3)`:

| `score` | `counts[score]` | `seen` | `seen >= 3`? |
|---|---|---|---|
| 100 down to 96 | 0 | 0 | no |
| 95 | 1 | 1 | no |
| 94 down to 89 | 0 | 1 | no |
| 88 | 1 | 2 | no |
| 87 down to 71 | 0 | 2 | no |
| 70 | 2 | 4 | yes, return 70 |

**Time complexity:** `add` is O(1). `kthBest` and `countAtLeast` are O(k), where `k = maxScore + 1` is the number of counters. The constructor is O(k).

**Space complexity:** O(k) for the counters the object keeps; O(1) auxiliary for each call.

**Edge cases:** A rank of 0 or above the number of scores gives `-1`. An empty board gives `-1` and `0`. A refused score changes nothing. `maxScore = 0` works with one counter.

**Additional test:** `add(7.5)` throws a `RangeError`, and `kthBest(4)` is still 70 afterwards (also asserted above).

### Solution 47: Sort IPv4 Addresses

```js
const assert = require('node:assert/strict');

function sortIpAddresses(addresses) {
  let current = addresses.map((address) => ({
    text: address,
    parts: address.split('.').map(Number),
  }));
  for (let position = 3; position >= 0; position--) {
    const counts = new Array(256).fill(0);
    for (const entry of current) {
      counts[entry.parts[position]] += 1;
    }
    for (let value = 1; value < 256; value++) {
      counts[value] += counts[value - 1];
    }
    const output = new Array(current.length);
    for (let index = current.length - 1; index >= 0; index--) {
      const value = current[index].parts[position];
      counts[value] -= 1;
      output[counts[value]] = current[index];
    }
    current = output;
  }
  return current.map((entry) => entry.text);
}

const original = ['10.0.0.9', '10.0.0.10', '9.255.0.1', '10.0.0.2'];
assert.deepEqual(sortIpAddresses(original), ['9.255.0.1', '10.0.0.2', '10.0.0.9', '10.0.0.10']);
assert.deepEqual(original, ['10.0.0.9', '10.0.0.10', '9.255.0.1', '10.0.0.2']);
assert.deepEqual(
  sortIpAddresses(['192.168.1.20', '192.168.1.3', '192.168.1.20']),
  ['192.168.1.3', '192.168.1.20', '192.168.1.20'],
);
assert.deepEqual(sortIpAddresses([]), []);
assert.deepEqual(
  sortIpAddresses(['0.0.0.0', '255.255.255.255', '1.0.0.0']),
  ['0.0.0.0', '1.0.0.0', '255.255.255.255'],
); // additional test: the smallest and the largest address
console.log('Solution 47: all tests passed');
```

**Approach:** An address is a four-digit number in base 256: each part is one digit from 0 to 255. LSD radix sort handles it with four stable passes, **last part first**, so the first part, which matters most, has the last word. Each address is cut into numbers once and kept together with its original text in an entry, so the passes move whole entries and the original strings come out at the end. Comparing the text instead would put `'10.0.0.10'` before `'10.0.0.2'`, because the character `'1'` is below `'2'`.

**Dry run:** `['10.0.0.9', '10.0.0.10', '9.255.0.1', '10.0.0.2']`.

| Position | Parts, in list order | List after the pass |
|---|---|---|
| 3 (last part) | 9, 10, 1, 2 | `9.255.0.1, 10.0.0.2, 10.0.0.9, 10.0.0.10` |
| 2 | 0, 0, 0, 0 | unchanged |
| 1 | 255, 0, 0, 0 | `10.0.0.2, 10.0.0.9, 10.0.0.10, 9.255.0.1` |
| 0 (first part) | 10, 10, 10, 9 | `9.255.0.1, 10.0.0.2, 10.0.0.9, 10.0.0.10` |

**Time complexity:** O(4 × (n + 256)), which is O(n), where `n` is `addresses.length`: four passes of tally, prefix sums and placement, plus the parsing.

**Space complexity:** O(n + 256) auxiliary: the parsed entries, one output array per pass and 256 counters.

**Edge cases:** An empty array gives `[]` (the passes do nothing). Equal addresses stay together because every pass is stable. The input array is not changed, because `map` builds a new list.

**Additional test:** `['0.0.0.0', '255.255.255.255', '1.0.0.0']` becomes `['0.0.0.0', '1.0.0.0', '255.255.255.255']` (also asserted above).

### Solution 48: Radix Exchange Sort

```js
const assert = require('node:assert/strict');

function radixExchangeSort(numbers, bits) {
  function sortRange(low, high, place) {
    if (low >= high || place < 1) {
      return;
    }
    let left = low;
    let right = high;
    while (left <= right) {
      if (Math.floor(numbers[left] / place) % 2 === 0) {
        left += 1;
      } else if (Math.floor(numbers[right] / place) % 2 === 1) {
        right -= 1;
      } else {
        const keep = numbers[left];
        numbers[left] = numbers[right];
        numbers[right] = keep;
        left += 1;
        right -= 1;
      }
    }
    sortRange(low, left - 1, place / 2);
    sortRange(left, high, place / 2);
  }

  sortRange(0, numbers.length - 1, 2 ** (bits - 1));
  return numbers;
}

const list = [5, 3, 7, 0, 6, 1];
assert.equal(radixExchangeSort(list, 3), list);
assert.deepEqual(list, [0, 1, 3, 5, 6, 7]);
assert.deepEqual(radixExchangeSort([1, 0, 1, 0], 1), [0, 0, 1, 1]);
assert.deepEqual(radixExchangeSort([], 4), []);
assert.deepEqual(radixExchangeSort([2], 2), [2]);
assert.deepEqual(radixExchangeSort([9, 1, 9, 0, 15, 1], 4), [0, 1, 1, 9, 9, 15]); // additional test: duplicates
console.log('Solution 48: all tests passed');
```

**Approach:** Within one range all numbers agree on the bits above `place`, so the bit at `place` decides which half a number belongs to: bit 0 means the lower half, bit 1 the upper half. The two pointers partition the range by that bit: `left` skips numbers that are already on the correct side, `right` does the same from the other end, and a pair that is on the wrong side is swapped. `left` then marks the border, and each part is sorted by the next lower bit. No two numbers are ever compared with each other, only a bit with 0 or 1. The sort is in place but not stable, and the recursion is at most `bits` levels deep.

**Dry run:** `[5, 3, 7, 0, 6, 1]`, `bits = 3`, so the first `place` is 4. Ranges of one number stop at once and are left out.

| Call (range, `place`) | Array afterwards | Border (`left`) |
|---|---|---|
| 0 to 5, place 4 | `1 3 0 7 6 5` | 3 |
| 0 to 2, place 2 | `1 0 3 7 6 5` | 2 |
| 0 to 1, place 1 | `0 1 3 7 6 5` | 1 |
| 3 to 5, place 2 | `0 1 3 5 6 7` | 4 |
| 4 to 5, place 1 | `0 1 3 5 6 7` | 5 |

The first call swaps 5 with 1 and then 7 with 0; the others swap one pair or none.

**Time complexity:** O(n × bits), where `n` is `numbers.length`: each level of the recursion looks at every number at most once, and there are at most `bits` levels.

**Space complexity:** O(bits) auxiliary for the recursion; there is no output array and no counters.

**Edge cases:** An empty array makes the call `sortRange(0, -1, ...)`, which returns at once. One number needs nothing. Equal numbers always travel together to the same side.

**Additional test:** `radixExchangeSort([9, 1, 9, 0, 15, 1], 4)` is `[0, 1, 1, 9, 9, 15]` (also asserted above).

### Solution 49: Which Strategy Is Cheaper

```js
const assert = require('node:assert/strict');

function cheapestSort(itemCount, low, high) {
  const rangeSize = high - low + 1;

  let digits = 0;
  let rest = high - low;
  while (rest > 0) {
    digits += 1;
    rest = Math.floor(rest / 10);
  }
  if (digits === 0) {
    digits = 1;
  }

  let levels = 0;
  let size = 1;
  while (size < itemCount) {
    size *= 2;
    levels += 1;
  }

  const countingCost = itemCount + rangeSize;
  const radixCost = digits * (itemCount + 10);
  const comparisonCost = itemCount * levels;
  if (countingCost <= radixCost && countingCost <= comparisonCost) {
    return 'counting';
  }
  if (radixCost <= comparisonCost) {
    return 'radix';
  }
  return 'comparison';
}

assert.equal(cheapestSort(1000, 0, 100), 'counting');
assert.equal(cheapestSort(100000, 0, 1000000), 'radix');
assert.equal(cheapestSort(1000, 0, 1000000000), 'comparison');
assert.equal(cheapestSort(10, 0, 9), 'counting'); // additional test: counting and radix tie at 20
assert.equal(cheapestSort(1, 0, 1000000000), 'comparison');
assert.equal(cheapestSort(8, 5, 5), 'counting');
console.log('Solution 49: all tests passed');
```

**Approach:** Each estimate goes into its own named variable, so the decision at the end reads like the rule. The digit count is a loop that divides by 10 until nothing is left; zero keeps one digit. `levels` doubles `size` from 1 until it reaches `itemCount`, which gives the smallest `L` with `2 ** L >= itemCount` without any floating-point logarithm. The comparisons use `<=` in the preferred order, so ties go to counting first and radix second. These are rough step counts: real speed also depends on the engine and on memory use.

**Dry run:** `cheapestSort(100000, 0, 1000000)`.

| Quantity | How it is found | Value |
|---|---|---|
| `rangeSize` | `1000000 - 0 + 1` | 1000001 |
| `digits` | `1000000` has 7 digits | 7 |
| `levels` | `2 ** 17 = 131072 >= 100000` | 17 |
| `countingCost` | `100000 + 1000001` | 1100001 |
| `radixCost` | `7 * (100000 + 10)` | 700070 |
| `comparisonCost` | `100000 * 17` | 1700000 |

The smallest cost is `radixCost`, so the answer is `'radix'`.

**Time complexity:** O(log10(high - low) + log2(n)), which is a few dozen loop steps, where `n` is `itemCount`.

**Space complexity:** O(1) auxiliary: a handful of numbers.

**Edge cases:** With one item, `levels` is 0 and the comparison cost is 0, so `'comparison'` wins: there is nothing to sort. When `low === high`, the range size is 1 and `digits` is set to 1. Ties go to counting, then radix.

**Additional test:** `cheapestSort(10, 0, 9)` is `'counting'` (also asserted above): counting costs `10 + 10 = 20`, radix `1 * 20 = 20`, comparison `10 * 4 = 40`.

### Solution 50: Adaptive Number Sorter

```js
const assert = require('node:assert/strict');

class AdaptiveSorter {
  constructor() {
    this.uses = { counting: 0, radix: 0 };
  }

  sortNumbers(numbers) {
    if (numbers.length === 0) {
      return { sorted: [], method: 'none' };
    }
    let low = numbers[0];
    let high = numbers[0];
    for (const number of numbers) {
      if (number < low) {
        low = number;
      }
      if (number > high) {
        high = number;
      }
    }
    const rangeSize = high - low + 1;
    const method = rangeSize <= 2 * numbers.length ? 'counting' : 'radix';
    this.uses[method] += 1;
    const sorted = method === 'counting'
      ? this.sortByCounting(numbers, low, rangeSize)
      : this.sortByRadix(numbers, low, high - low);
    return { sorted, method };
  }

  stats() {
    return { counting: this.uses.counting, radix: this.uses.radix };
  }

  sortByCounting(numbers, low, rangeSize) {
    const counts = new Array(rangeSize).fill(0);
    for (const number of numbers) {
      counts[number - low] += 1;
    }
    const sorted = [];
    for (let slot = 0; slot < rangeSize; slot++) {
      for (let copy = 0; copy < counts[slot]; copy++) {
        sorted.push(slot + low);
      }
    }
    return sorted;
  }

  sortByRadix(numbers, low, biggestShifted) {
    let current = numbers.map((number) => number - low);
    for (let place = 1; Math.floor(biggestShifted / place) > 0; place *= 10) {
      const counts = new Array(10).fill(0);
      for (const number of current) {
        counts[Math.floor(number / place) % 10] += 1;
      }
      for (let digit = 1; digit < 10; digit++) {
        counts[digit] += counts[digit - 1];
      }
      const output = new Array(current.length);
      for (let index = current.length - 1; index >= 0; index--) {
        const digit = Math.floor(current[index] / place) % 10;
        counts[digit] -= 1;
        output[counts[digit]] = current[index];
      }
      current = output;
    }
    return current.map((number) => number + low);
  }
}

const sorter = new AdaptiveSorter();
assert.deepEqual(sorter.sortNumbers([5, -2, 3, 5, 0]), { sorted: [-2, 0, 3, 5, 5], method: 'counting' });
assert.deepEqual(sorter.sortNumbers([1000000, -5, 42]), { sorted: [-5, 42, 1000000], method: 'radix' });
assert.deepEqual(sorter.sortNumbers([]), { sorted: [], method: 'none' });
assert.deepEqual(sorter.stats(), { counting: 1, radix: 1 });
const original = [9, 100, 9, 4];
assert.deepEqual(sorter.sortNumbers(original), { sorted: [4, 9, 9, 100], method: 'radix' });
assert.deepEqual(original, [9, 100, 9, 4]);
assert.equal(new AdaptiveSorter().sortNumbers([0, 3]).method, 'counting'); // additional test: the border, range 4 = 2 * 2
assert.equal(new AdaptiveSorter().sortNumbers([0, 4]).method, 'radix');
console.log('Solution 50: all tests passed');
```

**Approach:** `sortNumbers` first measures the range and decides, and only then builds anything, so a range of a billion never allocates a billion counters (as in Problem 29). When the range size is at most `2n`, counting costs about `n + 2n` steps and wins. Otherwise radix needs only ten counters per pass and a few passes. Both methods first subtract `low`, so negative numbers work and every value is 0 or more. Both build new arrays, so the input is unchanged. `stats` returns a fresh object so the caller cannot change the internal counters.

**Dry run:** `sortNumbers([9, 100, 9, 4])`.

| Step | Result |
|---|---|
| `n`, `low`, `high` | 4, 4, 100 |
| `rangeSize` | 97, which is more than `2 * 4 = 8`, so `'radix'` |
| shifted numbers (minus 4) | `[5, 96, 5, 0]`, `biggestShifted = 96` |
| pass `place = 1` (digits 5, 6, 5, 0) | `[0, 5, 5, 96]` |
| pass `place = 10` (digits 0, 0, 0, 9) | `[0, 5, 5, 96]` |
| `place = 100`: `Math.floor(96 / 100)` is 0 | loop ends; add 4 back: `[4, 9, 9, 100]` |

**Time complexity:** O(n + k) for counting, which is O(n) because `k <= 2n`; O(d × (n + 10)) for radix, where `n` is `numbers.length` and `d` is the number of digits of `high - low`.

**Space complexity:** O(n + k) auxiliary for counting, O(n + 10) for radix; `stats` uses O(1).

**Edge cases:** An empty array returns `'none'` and is not counted. One number has range size 1, so counting is used. Duplicates and negatives work through the shift.

**Additional test:** `[0, 3]` has range size 4, which is `2 * 2`, so counting; `[0, 4]` has size 5, so radix (also asserted above).
