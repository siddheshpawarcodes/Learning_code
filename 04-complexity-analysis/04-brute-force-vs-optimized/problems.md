# Brute Force vs Optimized Solutions: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 4** · **Level 3**
> **Prerequisites:** [Analyzing Loops and Recursion](../03-analyzing-loops-and-recursion/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write the direct brute-force solution first and use it as the trusted reference.
- Find the wasted work in a solution: work after the answer is known, work repeated, work that order rules out, or a loop hidden in a built-in call.
- Apply the seven levers: early exit, precomputation, sorting, hashing, prefix sums, two indexes and caching.
- Count operations with a step counter, say what one step is, and compare two versions by their counts instead of a stopwatch.
- State the time and the auxiliary space of both versions, and name the price of each optimization (memory, setup time, a precondition).
- Verify an optimized function against the brute force on every small input, and report the smallest failing input.
- Decide from input limits and the number of questions whether an optimization is worth writing at all.

## The concept in brief

A **brute-force** solution does the direct thing and tries everything. An **optimized** solution removes work that did not need to happen. The lesson's seven levers cover most cases:

| Lever | Removes | Price |
|---|---|---|
| Early exit | work after the answer is known | none (worst case unchanged) |
| Precomputation | work repeated for every question | setup time and memory |
| Sorting | comparisons that order rules out | O(n log n), a copy |
| Hashing (`Set`, `Map`) | scanning to find an item | O(n) memory |
| Prefix sums | re-adding the same numbers | O(n) memory |
| Two indexes | a loop inside a loop, on sorted data | needs sorted data |
| Caching | the same call computed again | one entry per distinct input |

The workflow for every problem: write the brute force, test it, count its steps, find the wasted work, pick a lever, write the faster version, **verify it against the brute force**, and count again.

## Syntax and important rules

There is no new syntax. These conventions apply everywhere.

```text
let steps = 0;                       a counter that every instrumented function adds to
steps += 1;                          placed next to the operation you decided to count
measure(() => someFunction(input))   resets steps, runs, returns { answer, steps }
```

1. **Say what one step is.** Each solution has a comment next to every `steps += 1`. Your own starter code needs a counter only when the problem asks for one.
2. **Solutions show the brute force first.** Then `#### Improved approach` gives the optimized function as a separate complete program. That program keeps the brute force under the name `...Brute` so that the two can be compared on the same inputs.
3. **Both versions must agree.** Every improved approach checks that the answers are identical, then compares the step counts.
4. **Count honestly.** Include the cost of building a set, a table or a sorted copy.
5. **Do not change the caller's data** unless the problem says so. Sort a copy: `numbers.slice().sort((a, b) => a - b)`.
6. **Complexity statements say what `n` is** (and `q`, `m` when there are several sizes) and separate auxiliary space from total space.
7. **Classes are not used yet.** Use functions, arrays, objects, `Set` and `Map`.
8. **Planning budget:** about 100 million simple steps per second is a rough rule for deciding whether a plan is fast enough.

## Worked examples

### Worked Example 1: Count the Record Highs

**Restate the task.** A weather station records one temperature per day. A day is a **record high** if it is strictly warmer than *every* earlier day. The first day always counts. Return how many record highs there are.

**Inputs and outputs.** Input: `temperatures`, an array of numbers (possibly empty). Output: a number.

**Example by hand.** `[5, 3, 6, 6, 8, 2, 9]`: 5 (first day), 6 (warmer than 5 and 3), the second 6 is not strictly warmer than the first 6, 8 and 9 are records. The answer is 4.

**Brute force.** For each day, compare it with every earlier day. Stop as soon as one earlier day is at least as warm (early exit).

**Wasted work.** For a rising week every day compares with all earlier days, re-reading the same numbers. But one number summarizes everything that came before: the **highest so far**. A day is a record exactly when it beats that number.

**Pseudocode.**

```text
records = 0, highest = minus infinity
for each temperature:
    if temperature > highest: records = records + 1, highest = temperature
return records
```

**Code, with a test and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countRecordHighsBrute(temperatures) {
  let records = 0;
  for (let day = 0; day < temperatures.length; day += 1) {
    let isRecord = true;
    for (let earlier = 0; earlier < day; earlier += 1) {
      steps += 1; // one comparison with an earlier day
      if (temperatures[earlier] >= temperatures[day]) {
        isRecord = false;
        break; // one earlier day that is at least as warm settles it
      }
    }
    if (isRecord) {
      records += 1;
    }
  }
  return records;
}

function countRecordHighsFast(temperatures) {
  let records = 0;
  let highest = -Infinity;
  for (const temperature of temperatures) {
    steps += 1; // one comparison with the highest so far
    if (temperature > highest) {
      records += 1;
      highest = temperature;
    }
  }
  return records;
}

const week = [5, 3, 6, 6, 8, 2, 9];
const rising = [];
for (let day = 1; day <= 1000; day += 1) {
  rising.push(day);
}
console.log('week:', measure(() => countRecordHighsBrute(week)).answer, measure(() => countRecordHighsFast(week)).answer);
console.log('rising brute steps:', measure(() => countRecordHighsBrute(rising)).steps);
console.log('rising fast steps:', measure(() => countRecordHighsFast(rising)).steps);
console.log('empty and all-equal:', countRecordHighsFast([]), countRecordHighsFast([4, 4, 4]));
```

```output
week: 4 4
rising brute steps: 499500
rising fast steps: 1000
empty and all-equal: 0 1
```

**Why it works, by trace.** For `[5, 3, 6, 6, 8, 2, 9]` the fast version keeps `highest`: 5 (record), 3 no, 6 (record), 6 no (not strictly more), 8 (record), 2 no, 9 (record): 4 records in 7 steps. The brute force needed 17 comparisons on the same list. Time falls from O(n²) to O(n) for `n` days, and auxiliary space stays O(1).

### Worked Example 2: Does the Warehouse Have Everything?

**Restate the task.** An order lists item names. The warehouse stock also lists item names. Return `true` if every ordered item appears in the stock (quantities do not matter), otherwise `false`. An empty order is always `true`.

**Inputs and outputs.** Input: `stock` and `order`, arrays of strings. Output: a boolean.

**Example by hand.** Stock `['bolt', 'nut', 'screw', 'washer', 'nail']`. Order `['nut', 'nail']` gives `true`. Order `['nut', 'hammer']` gives `false`, because there is no hammer.

**Brute force.** For each ordered item, scan the stock until it is found (early exit); if the scan ends without it, return `false`.

**Wasted work.** Every ordered item rescans the stock from the start. The stock never changes, so the question "is this name in stock?" can be answered from a **precomputed** `Set`, built once.

**Pseudocode.**

```text
inStock = a set holding every stock item
for each wanted item in order: if inStock does not have it, return false
return true
```

**Code, with a test and its verified output.**

```js
let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function canFillOrderBrute(stock, order) {
  for (const wanted of order) {
    let found = false;
    for (const item of stock) {
      steps += 1; // one comparison
      if (item === wanted) {
        found = true;
        break;
      }
    }
    if (!found) {
      return false;
    }
  }
  return true;
}

function canFillOrderFast(stock, order) {
  const inStock = new Set();
  for (const item of stock) {
    steps += 1; // one add
    inStock.add(item);
  }
  for (const wanted of order) {
    steps += 1; // one look-up
    if (!inStock.has(wanted)) {
      return false;
    }
  }
  return true;
}

const shelf = ['bolt', 'nut', 'screw', 'washer', 'nail'];
const orders = [['nut', 'nail'], ['nut', 'hammer'], []];
for (const order of orders) {
  const slow = measure(() => canFillOrderBrute(shelf, order));
  const fast = measure(() => canFillOrderFast(shelf, order));
  console.log(order.length + ' items: ' + slow.answer + '/' + fast.answer + ', steps ' + slow.steps + ' against ' + fast.steps);
}
```

```output
2 items: true/true, steps 7 against 7
2 items: false/false, steps 7 against 7
0 items: true/true, steps 0 against 5
```

**Why it works, by trace.** On this tiny shelf the two versions cost the same, and for an empty order the brute force does no work at all while the set version still pays to build the set. The set wins when stock and order are large: for 1,000 stock items and 500 ordered items (the last 500 items) the brute force takes 375,250 steps and the set version 1,500. Time: brute O(s × o), fast O(s + o) for `s` stock items and `o` ordered items. Auxiliary space: O(1) against O(s).

## How to use this file

1. **Pick the next problem in order.** Each adds a small idea to the ones before it.
2. **Read the statement twice.** Check the `Example` block and say what goes in and what must come out.
3. **Try before you peek.** Open the hints one at a time. Hint 3 gives the idea, never the finished code.
4. **Write the brute force first** in your own file, run it on the examples, and only then improve it.
5. **Dry run on paper** with a small input and a table. It catches off-by-one mistakes before you run anything.
6. **Compare your versions.** Run both on several inputs and check that the answers match. Count steps when the problem asks.
7. **Only then read the solution.** Compare approaches, then run the solution file to watch the assertions and step counts.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 use one lever in its simplest form, 11 to 20 add reasoning and variations), 21 to 30 are **Basic** (combining ideas and edge cases), 31 to 40 are **Intermediate** (less obvious ideas), and 41 to 50 are **Medium** (design and trade-off problems).

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Biggest Spread | Beginner | Brute force over every pair, then one pass for the extremes |
| 2 | First Overdraft Day | Beginner | Early exit from a loop |
| 3 | Instrument the Duplicate Check | Beginner | Adding a step counter, pairs against a Set |
| 4 | Percent of the Best | Beginner | Moving repeated work out of a loop |
| 5 | Spell-Check Queries | Beginner | Building a Set once for many look-ups |
| 6 | Sum Every Range | Beginner | Prefix sums for repeated range totals |
| 7 | Stop Once You Pass It | Beginner | Early exit using sorted order |
| 8 | Who Gets Called Twice | Beginner | Counting repeated recursive calls |
| 9 | Too Early to Give Up | Beginner | Fixing an early exit that exits too soon |
| 10 | Runner-Up Score | Beginner | Sorting a copy against a single pass |
| 11 | Birthday Clash | Beginner | A yes/no table instead of pair comparisons |
| 12 | Cumulative Scores Table | Beginner | Precomputing counts for a small range of values |
| 13 | One Pass or Two | Beginner | Same growth, different step counts |
| 14 | Can Brute Force Do It | Beginner | Checking a step budget against the input size |
| 15 | Which Version Wins | Beginner | Comparing two instrumented functions |
| 16 | Off by One in the Prefix | Beginner | Fixing a prefix-sum bug with the brute force as referee |
| 17 | Stairs With a Memory | Beginner | Writing a cache for a recursive function |
| 18 | First Pair That Fits | Beginner | Early exit out of a nested loop |
| 19 | Cheap Check First | Beginner | Ordering conditions so the cheap test runs first |
| 20 | Bit Count Table | Beginner | A table built once from earlier entries |
| 21 | Spend It on Two Gifts | Basic | Complement look-up with a Set |
| 22 | Count the Smaller Scores | Basic | Sorting a copy and a Map of first positions |
| 23 | Smallest Free Ticket | Basic | Bounding the answer, then a Set |
| 24 | Busiest Week | Basic | Window totals from prefix sums |
| 25 | Break-Even Point | Basic | When precomputation pays for itself |
| 26 | Largest Input That Fits | Basic | Reading a budget: simulation against a formula |
| 27 | Sorted Gift Cards | Basic | Two indexes on sorted data |
| 28 | Best Score So Far | Basic | A prefix table of running maxima |
| 29 | How Many Small Arrays | Basic | Sizing an exhaustive test before running it |
| 30 | How Many Calls Were Wasted | Basic | Measuring what a cache would save |
| 31 | Divisor Counts for Everyone | Intermediate | Flipping the loops to mark multiples |
| 32 | Grid Paths With a Cache | Intermediate | A cache keyed by two numbers |
| 33 | Nearby Repeat | Intermediate | A Map of last positions |
| 34 | Do the Bookings Clash | Intermediate | Sort by start, compare neighbours |
| 35 | Count Elements With a Successor | Intermediate | A Set replaces a scan |
| 36 | Vowel Queries | Intermediate | Prefix counts for repeated range counts |
| 37 | Sort Once, Ask Many | Intermediate | Sorting once for many order questions |
| 38 | Closest Pair of Words | Intermediate | One pass that remembers the last position of each word |
| 39 | Find the Celebrity | Intermediate | Eliminating candidates in one pass, then verifying |
| 40 | Hidden Loops in Spread | Intermediate | Copies hidden inside `[...list, item]` |
| 41 | Catch the Bad Optimization | Medium | Smallest counterexample from an exhaustive search |
| 42 | Keep Only What You Need | Medium | Replacing a table of answers with two rolling variables |
| 43 | Shortest Jobs First | Medium | Factorial brute force against sorting |
| 44 | Sum of All Pair Gaps | Medium | Sorting plus prefix sums |
| 45 | Can We Hit the Total | Medium | Exponential recursion tamed by a cache |
| 46 | Count the Negatives | Medium | Two indexes walking a sorted grid |
| 47 | Add Up Every Stretch | Medium | Counting how often each item is used |
| 48 | Where to Optimize First | Medium | Choosing the optimization that saves the most |
| 49 | When Precomputing Backfires | Medium | Updates between queries change the best plan |
| 50 | Three Slow Spots | Medium | Combining several levers, then verifying |

## Problems

### Problem 01: Biggest Spread

- **Difficulty:** Beginner
- **Concepts:** brute force, nested loops over pairs, absolute difference, `Math.abs`
- **Problem description:** A thermometer logs readings during the day. The **spread** is the biggest difference `|a - b|` between any two readings. Write `biggestSpread(readings)` so that it checks every pair of readings (each pair once) and returns the largest absolute difference. With fewer than two readings there is no pair, so the spread is 0. This is the brute-force version: slow but certain. Afterwards ask yourself whether the winning pair could ever be anything other than the highest and the lowest reading.
- **Input:** `readings`, an array of numbers.
- **Output:** A number, the largest `|a - b|` over all pairs of different positions.
- **Constraints:** `0 <= readings.length <= 1000`; readings are whole numbers between -1000 and 1000.
- **Example:**

  ```text
  Input:  biggestSpread([4, 9, 1, 7])
  Output: 8
  Input:  biggestSpread([5, 5, 5])
  Output: 0
  Input:  biggestSpread([3])
  Output: 0
  ```

- **Explanation:** The six pairs of `[4, 9, 1, 7]` have gaps 5, 3, 3, 8, 2 and 6. The largest is 8, from the pair 9 and 1.
- **Hints:**
  - **Hint 1:** A pair is two different positions. How many pairs does a list of four readings have?
  - **Hint 2:** Use an outer index `first` and an inner index `second` that starts at `first + 1`, so each pair appears once. Keep a variable `best` that starts at 0.
  - **Hint 3:** For every pair compute `gap = Math.abs(readings[first] - readings[second])`. If `gap` is larger than `best`, store it. Return `best` after both loops.
- **Starter code:**

  ```js
  function biggestSpread(readings) {
    // TODO: try every pair of readings and keep the largest absolute difference
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: First Overdraft Day

- **Difficulty:** Beginner
- **Concepts:** early exit, `return` inside a loop, index search
- **Problem description:** A banking app stores the account balance at the end of each day. Write `firstOverdraftDay(balances)` so that it returns the position (counting from 0) of the first day whose balance is below zero, or `-1` if no day is. A first draft would look at **every** day and remember the first negative one. Your job is to return the right answer, and to think about the moment at which you already know it.
- **Input:** `balances`, an array of numbers (money at the end of each day).
- **Output:** The index of the first negative balance, or `-1`.
- **Constraints:** `0 <= balances.length <= 100000`.
- **Example:**

  ```text
  Input:  firstOverdraftDay([100, 40, -20, 15, -60])
  Output: 2
  Input:  firstOverdraftDay([5, 6, 7])
  Output: -1
  Input:  firstOverdraftDay([])
  Output: -1
  ```

- **Explanation:** In the first list the balances at positions 2 and 4 are negative. The first of them is at position 2. In the second list nothing is negative, so the answer is `-1`.
- **Hints:**
  - **Hint 1:** After you meet the first negative balance, does anything later change the answer?
  - **Hint 2:** A `return` inside a loop ends the whole function at once.
  - **Hint 3:** Walk the days in order. If the balance is below zero, return the current index. After the loop ends without a return, return `-1`.
- **Starter code:**

  ```js
  function firstOverdraftDay(balances) {
    // TODO: return the index of the first negative balance, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Instrument the Duplicate Check

- **Difficulty:** Beginner
- **Concepts:** step counter, nested loops, early exit, returning an object
- **Problem description:** Write `repeatCheckWithSteps(names)`, which checks every pair of positions `first < second` (in the order of the loops) and compares `names[first] === names[second]`. It stops at the first equal pair. Return an object `{ hasRepeat, steps }` where `steps` is the number of comparisons made. Counting steps lets you compare this version with faster ones later, without a stopwatch.
- **Input:** `names`, an array of strings.
- **Output:** `{ hasRepeat: boolean, steps: number }`.
- **Constraints:** `0 <= names.length <= 1000`. Use the loop order: `first` from 0, `second` from `first + 1`.
- **Example:**

  ```text
  Input:  repeatCheckWithSteps(['ann', 'bo', 'ann'])
  Output: { hasRepeat: true, steps: 2 }
  Input:  repeatCheckWithSteps(['ann', 'bo', 'cy'])
  Output: { hasRepeat: false, steps: 3 }
  Input:  repeatCheckWithSteps([])
  Output: { hasRepeat: false, steps: 0 }
  ```

- **Explanation:** In the first list the comparisons are `ann/bo` (different) and `ann/ann` (equal), so 2 steps. The second list has three pairs and no match, so 3 steps. An empty list has no pair at all.
- **Hints:**
  - **Hint 1:** What exactly counts as one step? Decide it before you write the counter.
  - **Hint 2:** Create `let steps = 0;` inside the function and add 1 right before each comparison.
  - **Hint 3:** On a match return `{ hasRepeat: true, steps: steps }` at once. After both loops return `{ hasRepeat: false, steps: steps }`.
- **Starter code:**

  ```js
  function repeatCheckWithSteps(names) {
    // TODO: check pairs, count comparisons, return { hasRepeat, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Percent of the Best

- **Difficulty:** Beginner
- **Concepts:** repeated work inside a loop, hoisting a calculation, precomputation
- **Problem description:** A teacher wants to show each student's score as a percentage of the **best** score in the class. Write `percentOfBest(scores)` that returns an array in which each item is `Math.round(100 * score / best)`, where `best` is the highest score in the list. A first draft finds the best score **inside** the loop, once for every student, by scanning the whole list again. That works, but it recomputes a value that never changes. Write a version that finds the best score only once. An empty list gives an empty array.
- **Input:** `scores`, an array of positive whole numbers.
- **Output:** An array of whole numbers (the percentages), in the same order.
- **Constraints:** `0 <= scores.length <= 1000`; every score is at least 1.
- **Example:**

  ```text
  Input:  percentOfBest([50, 80, 100])
  Output: [50, 80, 100]
  Input:  percentOfBest([1, 2, 4])
  Output: [25, 50, 100]
  Input:  percentOfBest([])
  Output: []
  ```

- **Explanation:** The best score of `[1, 2, 4]` is 4. The score 1 is 25 percent of 4, the score 2 is 50 percent and the score 4 is 100 percent.
- **Hints:**
  - **Hint 1:** Does the best score change from one student to the next?
  - **Hint 2:** Find the best score before the loop that builds the percentages.
  - **Hint 3:** Pass 1: keep the highest score seen in a variable `best`. Pass 2: for each score, add `Math.round(100 * score / best)` to the result. Return the result (an empty list never enters either loop).
- **Starter code:**

  ```js
  function percentOfBest(scores) {
    // TODO: find the best score once, then turn every score into a percentage of it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Spell-Check Queries

- **Difficulty:** Beginner
- **Concepts:** repeated search, `Set`, precomputing a look-up structure
- **Problem description:** A spell checker has a dictionary (an array of valid words) and receives a list of typed words. Write `countUnknownWords(dictionary, words)` that returns how many typed words are **not** in the dictionary. A repeated unknown word counts each time it appears. The direct way scans the dictionary for every typed word. Think about what could be built once so that each question takes about one step.
- **Input:** `dictionary` and `words`, arrays of lowercase strings. The dictionary has no repeats.
- **Output:** A count.
- **Constraints:** `0 <= dictionary.length, words.length <= 1000`.
- **Example:**

  ```text
  Input:  countUnknownWords(['apple', 'pear', 'plum'], ['apple', 'pea', 'plum', 'pea'])
  Output: 2
  Input:  countUnknownWords([], ['a', 'b'])
  Output: 2
  Input:  countUnknownWords(['a'], [])
  Output: 0
  ```

- **Explanation:** In the first call, `pea` is not in the dictionary, and it is typed twice, so the answer is 2. With an empty dictionary every typed word is unknown.
- **Hints:**
  - **Hint 1:** What is repeated for every typed word?
  - **Hint 2:** A `Set` answers "is this value inside?" with `has`, in about one step.
  - **Hint 3:** Build a set from the dictionary once. Then loop over `words` and add 1 to a counter whenever `known.has(word)` is `false`.
- **Starter code:**

  ```js
  function countUnknownWords(dictionary, words) {
    // TODO: build a set of dictionary words once, then count the unknown typed words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Sum Every Range

- **Difficulty:** Beginner
- **Concepts:** repeated range totals, prefix sums, precomputation
- **Problem description:** A shop stores its sales per day in an array. A manager asks many questions of the form "what is the total from day `from` to day `to`, both days included?". Write `sumEachRange(numbers, ranges)` that returns an array holding the answer to each question, in order. Each question is a two-item array `[from, to]`. Start with the direct way (add up the days of each range). Then ask: when 1,000 questions cover the same 1,000 days, which additions are repeated?
- **Input:** `numbers`, an array of whole numbers; `ranges`, an array of `[from, to]` pairs with `0 <= from <= to < numbers.length`.
- **Output:** An array of totals, one per range.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= ranges.length <= 1000`.
- **Example:**

  ```text
  Input:  sumEachRange([3, 1, 4, 1, 5], [[1, 3], [0, 0], [0, 4]])
  Output: [6, 3, 14]
  Input:  sumEachRange([], [])
  Output: []
  ```

- **Explanation:** Days 1 to 3 hold `1 + 4 + 1 = 6`. The range `[0, 0]` is one day, 3. The whole list adds up to 14.
- **Hints:**
  - **Hint 1:** Two ranges that overlap add up some of the same numbers twice.
  - **Hint 2:** Build once a helper array where entry `i` is the total of the first `i` numbers (entry 0 is 0).
  - **Hint 3:** `prefix[i + 1] = prefix[i] + numbers[i]`. The total of positions `from` to `to` is `prefix[to + 1] - prefix[from]`.
- **Starter code:**

  ```js
  function sumEachRange(numbers, ranges) {
    // TODO: return the total of each [from, to] range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Stop Once You Pass It

- **Difficulty:** Beginner
- **Concepts:** early exit, sorted order, searching
- **Problem description:** A list of whole numbers is sorted from smallest to largest. Write `isOnSortedList(sortedNumbers, target)` that returns `true` if `target` is in the list and `false` otherwise. Scan from the left. A plain scan only stops when it finds the target, so for a missing target it reads the whole list. Use the **order** to stop sooner: once you meet a number larger than `target`, nothing further right can be equal to it.
- **Input:** `sortedNumbers`, an array of whole numbers in non-decreasing order; `target`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Do not use `includes` or `indexOf`.
- **Example:**

  ```text
  Input:  isOnSortedList([2, 4, 6, 8], 6)
  Output: true
  Input:  isOnSortedList([2, 4, 6, 8], 5)
  Output: false
  Input:  isOnSortedList([], 1)
  Output: false
  ```

- **Explanation:** For target 5 the scan sees 2 (too small), 4 (too small), then 6. Since 6 is already larger than 5 and the list is sorted, 5 cannot appear later, so the answer is `false` after three numbers.
- **Hints:**
  - **Hint 1:** What does sorted order promise about the numbers to the right of a number that is already too big?
  - **Hint 2:** Inside the loop there are two reasons to stop: `number === target` and `number > target`.
  - **Hint 3:** For each number: equal to the target, return `true`; greater than the target, return `false`. If the loop ends, return `false`.
- **Starter code:**

  ```js
  function isOnSortedList(sortedNumbers, target) {
    // TODO: scan from the left and stop as soon as the answer is known
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Who Gets Called Twice

- **Difficulty:** Beginner
- **Concepts:** repeated work, recursion, counting calls with an object
- **Problem description:** A child climbs a staircase taking 1 or 2 stairs at a time. The number of ways to reach stair `n` is `ways(n) = ways(n - 1) + ways(n - 2)`, with `ways(0) = 1` and `ways(1) = 1`. Computed directly by recursion, the same small calls are made again and again. Write `countCallsPerStair(stairs)` that runs this plain recursion for `stairs` and returns an object that says, for every argument value, how many times `ways` was called with it.
- **Input:** `stairs`, a whole number.
- **Output:** An object whose keys are argument values and whose values are call counts.
- **Constraints:** `0 <= stairs <= 20`.
- **Example:**

  ```text
  Input:  countCallsPerStair(4)
  Output: { 0: 2, 1: 3, 2: 2, 3: 1, 4: 1 }
  Input:  countCallsPerStair(2)
  Output: { 0: 1, 1: 1, 2: 1 }
  Input:  countCallsPerStair(0)
  Output: { 0: 1 }
  ```

- **Explanation:** `ways(4)` calls `ways(3)` and `ways(2)`. `ways(3)` calls `ways(2)` and `ways(1)`, and so on. Nine calls happen in total: argument 1 is used three times and argument 2 twice. Those repeats are the wasted work that a cache removes.
- **Hints:**
  - **Hint 1:** Draw the tree of calls for `ways(4)` and mark every box with its argument.
  - **Hint 2:** Keep an object `counts` outside the recursive function. At the start of every call add 1 to `counts[n]`.
  - **Hint 3:** `counts[n] = (counts[n] || 0) + 1;` then recurse exactly like the definition (base case for `n <= 1`). Start the recursion once and return `counts`.
- **Starter code:**

  ```js
  function countCallsPerStair(stairs) {
    // TODO: run the plain recursion and count the calls per argument
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Too Early to Give Up

- **Difficulty:** Beginner
- **Concepts:** early exit, fixing a bug, `return` placement
- **Problem description:** A student tried to speed up a search with an early exit, but the function is wrong. Write a correct `arrayHasTarget(numbers, target)` that returns `true` if `target` appears anywhere in the list. Here is the buggy attempt:

  ```text
  function arrayHasTargetBuggy(numbers, target) {
    for (const number of numbers) {
      if (number === target) {
        return true;
      }
      return false;
    }
    return false;
  }
  ```

  Find out why it fails (try `[4, 7, 9]` with target `7`) and write the repaired version.
- **Input:** `numbers`, an array of whole numbers; `target`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 100000`. Do not use `includes` or `indexOf`.
- **Example:**

  ```text
  Input:  arrayHasTarget([4, 7, 9], 7)
  Output: true
  Input:  arrayHasTarget([4, 7, 9], 5)
  Output: false
  Input:  arrayHasTarget([], 1)
  Output: false
  ```

- **Explanation:** The buggy version returns `false` after looking at the first number only, since `4` is not `7`. The right idea: returning `true` is allowed as soon as a match is found, but `false` is allowed only after **every** number has been checked.
- **Hints:**
  - **Hint 1:** What single observation proves the answer is `true`? What would prove `false`?
  - **Hint 2:** A match settles the question at once. A non-match settles nothing.
  - **Hint 3:** Loop over all numbers. On a match return `true`. Put `return false` after the loop, outside it.
- **Starter code:**

  ```js
  function arrayHasTarget(numbers, target) {
    // TODO: return true as soon as a match is found, false only after checking everything
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Runner-Up Score

- **Difficulty:** Beginner
- **Concepts:** sorting a copy, single pass, tracking two values
- **Problem description:** A game stores the scores of its players. The **runner-up** score is the second item when the scores are put in order from highest to lowest, so equal scores count separately: for `[95, 95, 70]` the runner-up is 95. Write `runnerUpScore(scores)`. A direct way is to sort a **copy** from highest to lowest and read position 1. Then ask whether one pass can do it with two variables, without sorting at all.
- **Input:** `scores`, an array of at least two whole numbers.
- **Output:** The runner-up score.
- **Constraints:** `2 <= scores.length <= 100000`. Do not change the input array.
- **Example:**

  ```text
  Input:  runnerUpScore([70, 95, 88, 95])
  Output: 95
  Input:  runnerUpScore([10, 20])
  Output: 10
  Input:  runnerUpScore([5, 5])
  Output: 5
  ```

- **Explanation:** Sorted from highest to lowest the first list is `95, 95, 88, 70`, so the item at position 1 is 95. In `[5, 5]` both scores are tied, and the runner-up is the second 5.
- **Hints:**
  - **Hint 1:** Why must you sort a copy and not the original array?
  - **Hint 2:** For the one-pass idea you need to remember the best score so far and the second best so far.
  - **Hint 3:** Start both at `-Infinity`. For each score: if it beats `best`, then `second = best` and `best = score`; otherwise if it beats `second`, then `second = score`.
- **Starter code:**

  ```js
  function runnerUpScore(scores) {
    // TODO: return the second item of the scores in highest-to-lowest order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Birthday Clash

- **Difficulty:** Beginner
- **Concepts:** pair comparison, a table indexed by value, time-space trade-off
- **Problem description:** Each person in a room tells you the day of the year they were born, a number from 1 to 366. Write `hasSharedBirthday(birthdays)` that returns `true` if at least two people share a day. The direct way compares every pair of people. But the days can only be numbers from 1 to 366, so you can keep a yes/no table with one slot per possible day, mark each day as you meet it, and notice a day that is already marked.
- **Input:** `birthdays`, an array of whole numbers from 1 to 366.
- **Output:** A boolean.
- **Constraints:** `0 <= birthdays.length <= 1000`.
- **Example:**

  ```text
  Input:  hasSharedBirthday([100, 200, 100])
  Output: true
  Input:  hasSharedBirthday([1, 2, 3])
  Output: false
  Input:  hasSharedBirthday([])
  Output: false
  ```

- **Explanation:** In the first list, two people were born on day 100. In the second list all days differ. With 367 people there must always be a shared day, because there are only 366 days to choose from.
- **Hints:**
  - **Hint 1:** What property of the numbers lets you use the number itself as a position in an array?
  - **Hint 2:** Create `new Array(367).fill(false)` so that index 366 exists. `taken[day]` says whether the day was already met.
  - **Hint 3:** For each birthday: if `taken[birthday]` is `true`, return `true`; otherwise set it to `true`. After the loop return `false`.
- **Starter code:**

  ```js
  function hasSharedBirthday(birthdays) {
    // TODO: return true when two people share a day of the year
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Cumulative Scores Table

- **Difficulty:** Beginner
- **Concepts:** precomputation, counting table, cumulative totals
- **Problem description:** A class has test scores, all whole numbers from 0 to 100. A teacher asks many questions of the form "how many students scored at most `limit`?". Write `countScoresAtMost(scores, limits)` that returns an array with the answer for each limit, in order. Scanning all scores for every question repeats work. Since scores are only 0 to 100, you can build a table once: one slot per possible score, then running totals.
- **Input:** `scores`, an array of whole numbers 0 to 100; `limits`, an array of whole numbers 0 to 100.
- **Output:** An array of counts, one per limit.
- **Constraints:** `0 <= scores.length, limits.length <= 1000`.
- **Example:**

  ```text
  Input:  countScoresAtMost([50, 70, 70, 100], [49, 50, 70, 100])
  Output: [0, 1, 3, 4]
  Input:  countScoresAtMost([], [5])
  Output: [0]
  ```

- **Explanation:** Nobody scored 49 or less. One score (50) is at most 50. Three scores (50, 70, 70) are at most 70. All four are at most 100.
- **Hints:**
  - **Hint 1:** How many different answers can a question have? How many different limits are possible?
  - **Hint 2:** First count how many students got each score (a tally with 101 slots). Then walk from score 0 to 100 keeping a running total.
  - **Hint 3:** `atMost[value]` is `atMost[value - 1]` plus the tally of `value`. Answer each limit with `atMost[limit]`.
- **Starter code:**

  ```js
  function countScoresAtMost(scores, limits) {
    // TODO: return how many scores are <= each limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: One Pass or Two

- **Difficulty:** Beginner
- **Concepts:** step counting, constant factors, same growth with different counts
- **Problem description:** Write two functions that find the lowest and the highest number of a list. `lowestAndHighestTwoPasses(numbers)` loops once to find the lowest and a second time to find the highest. `lowestAndHighestOnePass(numbers)` finds both in a single loop. Each returns `{ lowest, highest, reads }`, where `reads` counts how many times a number was read from the array by a loop. For an empty list return `{ lowest: null, highest: null, reads: 0 }`. Both are O(n), but the counts differ.
- **Input:** `numbers`, an array of numbers.
- **Output:** An object `{ lowest, highest, reads }`.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  lowestAndHighestTwoPasses([4, 9, 1, 7])
  Output: { lowest: 1, highest: 9, reads: 8 }
  Input:  lowestAndHighestOnePass([4, 9, 1, 7])
  Output: { lowest: 1, highest: 9, reads: 4 }
  Input:  lowestAndHighestOnePass([])
  Output: { lowest: null, highest: null, reads: 0 }
  ```

- **Explanation:** The two-pass version reads four numbers for the lowest and four more for the highest. The one-pass version reads each number once and updates both variables.
- **Hints:**
  - **Hint 1:** What is the starting value of `lowest` and `highest` when there is at least one number?
  - **Hint 2:** Add 1 to `reads` at the top of every loop body, once per number the loop visits.
  - **Hint 3:** One pass: start both variables at `numbers[0]`; for each number update `lowest` if it is smaller and `highest` if it is larger. Two passes: the same, but in two separate loops.
- **Starter code:**

  ```js
  function lowestAndHighestTwoPasses(numbers) {
    // TODO: two loops, return { lowest, highest, reads }
  }

  function lowestAndHighestOnePass(numbers) {
    // TODO: one loop, return { lowest, highest, reads }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Can Brute Force Do It

- **Difficulty:** Beginner
- **Concepts:** step budget, simulation against arithmetic, reading constraints
- **Problem description:** A brute-force duplicate check compares every pair of `n` items, which is `n * (n - 1) / 2` comparisons. Before writing it, you want to know whether it fits a step budget. Write `bruteForceFits(n, budget)` that returns `true` if the number of pair comparisons is at most `budget`. Do not run the loops: `n` can be a million, and running a million-million pairs would never finish. Use arithmetic.
- **Input:** `n`, the number of items, and `budget`, the number of steps allowed. Both are whole numbers.
- **Output:** A boolean.
- **Constraints:** `0 <= n <= 1000000`, `0 <= budget <= 1000000000000`.
- **Example:**

  ```text
  Input:  bruteForceFits(1000, 1000000)
  Output: true
  Input:  bruteForceFits(100000, 100000000)
  Output: false
  Input:  bruteForceFits(1, 0)
  Output: true
  ```

- **Explanation:** 1,000 items need 499,500 comparisons, which is within a million. 100,000 items need 4,999,950,000, far above 100 million. One item has no pair, so it needs 0 comparisons and fits any budget.
- **Hints:**
  - **Hint 1:** How many pairs does a list of `n` items have? Count for 2, 3 and 4 items first.
  - **Hint 2:** The first item pairs with `n - 1` others, the second with `n - 2` others, and so on, so the total is `n * (n - 1) / 2`.
  - **Hint 3:** Compute `pairs = n * (n - 1) / 2` and return `pairs <= budget`. For `n` of 0 or 1 the formula gives 0.
- **Starter code:**

  ```js
  function bruteForceFits(n, budget) {
    // TODO: return true if n * (n - 1) / 2 comparisons fit within the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Which Version Wins

- **Difficulty:** Beginner
- **Concepts:** comparing two versions, functions as arguments, throwing an error
- **Problem description:** You have two versions of the same function. Each takes an input and returns `{ answer, steps }`. Write `fewerSteps(versionA, versionB, input)` that runs both on the same input and returns `'A'` if version A used fewer steps, `'B'` if version B used fewer, and `'tie'` if the counts are equal. A faster function that gives a different answer is wrong, not faster, so if the two answers are not strictly equal, throw `new Error('answers differ')`.
- **Input:** `versionA` and `versionB`, functions; `input`, any value passed to both.
- **Output:** `'A'`, `'B'` or `'tie'`.
- **Constraints:** Each version returns an object with an `answer` that can be compared with `===` and a number `steps`.
- **Example:**

  ```text
  Input:  fewerSteps(() => ({ answer: 5, steps: 10 }), () => ({ answer: 5, steps: 7 }), 'x')
  Output: 'B'
  Input:  fewerSteps(() => ({ answer: 1, steps: 4 }), () => ({ answer: 1, steps: 4 }), 'x')
  Output: 'tie'
  Input:  fewerSteps(() => ({ answer: 1, steps: 4 }), () => ({ answer: 2, steps: 1 }), 'x')
  Output: throws Error('answers differ')
  ```

- **Explanation:** In the first call version B needs 7 steps against 10 for A and both answer 5. In the third call the answers (1 and 2) differ, so no winner can be named.
- **Hints:**
  - **Hint 1:** Call each version once and keep both results.
  - **Hint 2:** Check the answers first. Only then compare the step counts.
  - **Hint 3:** `if (a.answer !== b.answer) throw new Error('answers differ');` then compare `a.steps` and `b.steps`.
- **Starter code:**

  ```js
  function fewerSteps(versionA, versionB, input) {
    // TODO: run both versions, check the answers agree, then name the winner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Off by One in the Prefix

- **Difficulty:** Beginner
- **Concepts:** prefix sums, off-by-one bug, closure, using the brute force as referee
- **Problem description:** A colleague wrote a prefix-sum range total but it gives wrong answers. Write the correct `makeRangeTotal(numbers)`, which builds the prefix table **once** and returns a function `(from, to) => total` that returns the total of the numbers at positions `from` to `to`, both included. Here is the buggy attempt (find the mistake by testing `(1, 3)` on `[3, 1, 4, 1, 5]` by hand):

  ```text
  function makeRangeTotalBuggy(numbers) {
    const prefix = [0];
    for (let index = 0; index < numbers.length; index += 1) {
      prefix.push(prefix[index] + numbers[index]);
    }
    return function (from, to) {
      return prefix[to] - prefix[from];
    };
  }
  ```

- **Input:** `numbers`, an array of whole numbers. The returned function receives `from` and `to` with `0 <= from <= to < numbers.length`.
- **Output:** A function that returns the range total.
- **Constraints:** `1 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  makeRangeTotal([3, 1, 4, 1, 5])(1, 3)
  Output: 6
  Input:  makeRangeTotal([3, 1, 4, 1, 5])(0, 0)
  Output: 3
  Input:  makeRangeTotal([3, 1, 4, 1, 5])(0, 4)
  Output: 14
  ```

- **Explanation:** Positions 1 to 3 hold `1 + 4 + 1 = 6`. The buggy attempt gives `prefix[3] - prefix[1] = 8 - 3 = 5`, one item short, and it returns 0 for any single position.
- **Hints:**
  - **Hint 1:** `prefix[i]` is the total of how many numbers? Is the number at position `to` among them?
  - **Hint 2:** To include position `to`, you need the total of the first `to + 1` numbers.
  - **Hint 3:** Return `prefix[to + 1] - prefix[from]`. Build `prefix` before the function is returned, so that it is built only once.
- **Starter code:**

  ```js
  function makeRangeTotal(numbers) {
    // TODO: build the prefix table once, return a function (from, to) => total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Stairs With a Memory

- **Difficulty:** Beginner
- **Concepts:** caching, recursion, `Map`
- **Problem description:** The function `waysPlain` below counts the ways to climb `stairs` stairs taking 1 or 2 at a time. It is correct, but for 50 stairs it would make about 40 billion calls. Write `waysWithMemory(stairs)`, which returns the same answers but remembers each answer in a `Map` so that every stair is worked out only once. The cache must be shared by all the recursive calls of one top-level call.
- **Input:** `stairs`, a whole number.
- **Output:** The number of ways.
- **Constraints:** `0 <= stairs <= 60`. The answer for 60 stairs is below 2^53, so ordinary numbers are exact.
- **Example:**

  ```text
  Input:  waysWithMemory(4)
  Output: 5
  Input:  waysWithMemory(1)
  Output: 1
  Input:  waysWithMemory(50)
  Output: 20365011074
  ```

- **Explanation:** For 4 stairs the sequences are 1+1+1+1, 1+1+2, 1+2+1, 2+1+1 and 2+2. For 50 stairs only the cache makes the answer possible in a blink.
- **Hints:**
  - **Hint 1:** Which calls does the plain version repeat? Draw the calls for 4.
  - **Hint 2:** Create the `Map` once, inside `waysWithMemory`, and use an inner function that can read it.
  - **Hint 3:** In the inner function: base case for `stair <= 1`; if the cache has `stair`, return its stored answer; otherwise compute it from the two smaller calls, store it, and return it.
- **Starter code:**

  ```js
  function waysPlain(stairs) {
    if (stairs <= 1) {
      return 1;
    }
    return waysPlain(stairs - 1) + waysPlain(stairs - 2);
  }

  function waysWithMemory(stairs) {
    // TODO: same answers as waysPlain, but each stair is worked out only once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: First Pair That Fits

- **Difficulty:** Beginner
- **Concepts:** early exit from nested loops, `return` in a function, best and worst case
- **Problem description:** Write `firstPairInList(numbers, target)` that tries the pairs in loop order (`first` from 0, `second` from `first + 1`) and returns `[first, second]` for the first pair whose numbers add up to `target`, or `null` if there is none. A first draft keeps looking at all the pairs and remembers the first match. Your version should leave both loops the moment the answer is known.
- **Input:** `numbers`, an array of whole numbers; `target`, a whole number.
- **Output:** `[first, second]` (positions) or `null`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  firstPairInList([2, 7, 4, 5, 6], 9)
  Output: [0, 1]
  Input:  firstPairInList([4, 5, 4], 8)
  Output: [0, 2]
  Input:  firstPairInList([1, 2, 3], 10)
  Output: null
  ```

- **Explanation:** In the first list the very first pair, `2 + 7`, already equals 9, so the other nine pairs never need to be looked at. In the second list the pair at positions 0 and 1 adds to 9, but the pair at positions 0 and 2 (`4 + 4`) adds to 8, which is the target.
- **Hints:**
  - **Hint 1:** In which order are the pairs visited? Is the first match you meet the one you want?
  - **Hint 2:** `break` leaves only the inner loop. A `return` leaves the whole function.
  - **Hint 3:** Inside the inner loop: if the sum equals `target`, `return [first, second]`. After both loops, `return null`.
- **Starter code:**

  ```js
  function firstPairInList(numbers, target) {
    // TODO: return the first matching pair of positions, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Cheap Check First

- **Difficulty:** Beginner
- **Concepts:** short-circuit `&&`, ordering conditions, counting expensive work
- **Problem description:** A code is **valid** when it has exactly 6 characters **and** its digits add up to a multiple of 7. The function `checksumIsValid(code)` (given below) tests the second rule by reading every digit, so it costs as many steps as the code is long. Checking the length costs almost nothing. Write `countValidCodes(codes)` that returns how many codes are valid. Order the two tests so that the expensive one runs as rarely as possible. The answer is the same in either order.
- **Input:** `codes`, an array of strings made of digits.
- **Output:** A count.
- **Constraints:** `0 <= codes.length <= 1000`; each code has at most 12 digits.
- **Example:**

  ```text
  Input:  countValidCodes(['123456', '12345', '111111', '7000000', '700000'])
  Output: 2
  Input:  countValidCodes([])
  Output: 0
  ```

- **Explanation:** `123456` has 6 digits adding to 21, valid. `12345` is too short. `111111` adds to 6, not a multiple of 7. `7000000` has 7 characters, so it is invalid although its digits add to 7. `700000` is valid.
- **Hints:**
  - **Hint 1:** In `a && b`, when is `b` not evaluated at all?
  - **Hint 2:** Put the test that is cheap and fails often on the left.
  - **Hint 3:** For each code: `if (code.length === 6 && checksumIsValid(code))`, then add 1 to a counter.
- **Starter code:**

  ```js
  function checksumIsValid(code) {
    let total = 0;
    for (const character of code) {
      total += Number(character); // reads one digit: one unit of work
    }
    return total % 7 === 0;
  }

  function countValidCodes(codes) {
    // TODO: count the codes that have 6 characters and a valid checksum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Bit Count Table

- **Difficulty:** Beginner
- **Concepts:** precomputation, lookup table, reusing earlier answers
- **Problem description:** Every whole number from 0 to 255 is written in binary with some number of 1 digits (called set bits): 5 is `101`, so 2 bits; 255 is `11111111`, so 8. Write `totalOnes(bytes)` that returns the total number of set bits over all the numbers in the array. Counting the bits of each number with a loop (divide by 2 until nothing is left, add the remainders) repeats the same small calculations for numbers that occur again and again. Since only 256 different values exist, build a table once, in which each entry is worked out from an earlier entry, and then answer each number with one look-up.
- **Input:** `bytes`, an array of whole numbers from 0 to 255.
- **Output:** The total number of set bits.
- **Constraints:** `0 <= bytes.length <= 100000`.
- **Example:**

  ```text
  Input:  totalOnes([5, 255, 0])
  Output: 10
  Input:  totalOnes([1, 2, 4])
  Output: 3
  Input:  totalOnes([])
  Output: 0
  ```

- **Explanation:** 5 has 2 set bits, 255 has 8, and 0 has none: 2 + 8 + 0 = 10. The numbers 1, 2 and 4 are `1`, `10` and `100`, one set bit each.
- **Hints:**
  - **Hint 1:** The binary form of `v` is the binary form of `v / 2` (rounded down) followed by one more digit. What is that last digit?
  - **Hint 2:** The last digit is `v % 2`. So the number of set bits of `v` is the number of set bits of `Math.floor(v / 2)` plus `v % 2`.
  - **Hint 3:** Start with `table = [0]`. For `v` from 1 to 255 push `table[Math.floor(v / 2)] + (v % 2)`. Then add `table[byte]` for each byte.
- **Starter code:**

  ```js
  function totalOnes(bytes) {
    // TODO: return the total number of 1 bits of all the numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Spend It on Two Gifts

- **Difficulty:** Basic
- **Concepts:** pair search, `Set`, complement look-up, duplicates and the "same item twice" trap
- **Problem description:** A gift card holds exactly `budget` money. Write `canSpendExactly(prices, budget)` that returns `true` if two **different items** (two different positions in the list) have prices that add up to exactly the budget. Two items with the same price are different items, but one item cannot be bought twice. The direct way tries every pair. For each price you can instead ask a single question: has the partner `budget - price` appeared before?
- **Input:** `prices`, an array of whole numbers; `budget`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= prices.length <= 1000`.
- **Example:**

  ```text
  Input:  canSpendExactly([3, 9, 4, 12], 13)
  Output: true
  Input:  canSpendExactly([5], 10)
  Output: false
  Input:  canSpendExactly([5, 5], 10)
  Output: true
  ```

- **Explanation:** `9 + 4` is 13. A single 5 cannot be used twice, so `[5]` fails; two items that both cost 5 can.
- **Hints:**
  - **Hint 1:** For a price `p`, which other price would complete the budget?
  - **Hint 2:** Keep a `Set` of the prices seen so far. Check it **before** adding the current price.
  - **Hint 3:** For each price: if the set has `budget - price`, return `true`. Otherwise add the price to the set. Return `false` at the end.
- **Starter code:**

  ```js
  function canSpendExactly(prices, budget) {
    // TODO: return true if two different items add up to exactly the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Count the Smaller Scores

- **Difficulty:** Basic
- **Concepts:** sorting a copy, `Map`, rank as a position, duplicates
- **Problem description:** For every number in a list, count how many numbers in the whole list are **strictly smaller** than it. Write `countSmallerThanEach(numbers)` that returns an array of these counts in the original order. The direct way scans the whole list for every number. A sorted copy puts the answer in plain sight: in sorted order, the number of items before the first occurrence of a value is exactly the number of smaller items.
- **Input:** `numbers`, an array of whole numbers (repeats allowed).
- **Output:** An array of the same length with the counts.
- **Constraints:** `0 <= numbers.length <= 1000`. Do not change the input array.
- **Example:**

  ```text
  Input:  countSmallerThanEach([8, 1, 2, 2, 3])
  Output: [4, 0, 1, 1, 3]
  Input:  countSmallerThanEach([5, 5, 5])
  Output: [0, 0, 0]
  Input:  countSmallerThanEach([])
  Output: []
  ```

- **Explanation:** Four numbers are smaller than 8. Nothing is smaller than 1. Only 1 is smaller than each 2 (equal numbers do not count). Three numbers (1, 2, 2) are smaller than 3.
- **Hints:**
  - **Hint 1:** If the list were sorted, where would the answer for a value sit?
  - **Hint 2:** With repeats, you want the position of the **first** occurrence of each value in the sorted copy. A `Map` from value to that position makes each answer one look-up.
  - **Hint 3:** Sort a copy with `(a, b) => a - b`. Loop over it and, when `map` does not yet have the value, set `map.set(value, index)`. Then build the result by reading `map.get(number)` for each original number.
- **Starter code:**

  ```js
  function countSmallerThanEach(numbers) {
    // TODO: return, for each number, how many numbers are strictly smaller
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Smallest Free Ticket

- **Difficulty:** Basic
- **Concepts:** bounding the answer, `Set`, repeated membership tests
- **Problem description:** A club hands out numbered tickets 1, 2, 3, and so on. Some numbers are already taken. Write `smallestFreeTicket(taken)` that returns the smallest positive whole number that is **not** in the list `taken`. The list is unsorted and may contain repeats. Trying 1, then 2, then 3 and scanning the list each time works, but think first: how large can the answer be, at most, for a list of `n` tickets? Then think about what to build once so that each test is fast.
- **Input:** `taken`, an array of positive whole numbers.
- **Output:** The smallest positive whole number not in `taken`.
- **Constraints:** `0 <= taken.length <= 1000`.
- **Example:**

  ```text
  Input:  smallestFreeTicket([3, 1, 2, 7])
  Output: 4
  Input:  smallestFreeTicket([2, 3])
  Output: 1
  Input:  smallestFreeTicket([])
  Output: 1
  ```

- **Explanation:** In the first list 1, 2 and 3 are taken but 4 is free. In the second list 1 is free. With no tickets taken, 1 is free.
- **Hints:**
  - **Hint 1:** With `n` tickets taken, at least one of the numbers 1 to `n + 1` must be free. Why?
  - **Hint 2:** So the search for a free number can stop by `n + 1`. A `Set` of the taken tickets answers each test in about one step.
  - **Hint 3:** Add every ticket to a set. Then start `candidate` at 1 and increase it while `used.has(candidate)` is true. Return the first candidate that is not in the set.
- **Starter code:**

  ```js
  function smallestFreeTicket(taken) {
    // TODO: return the smallest positive whole number that is not in taken
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Busiest Week

- **Difficulty:** Basic
- **Concepts:** window totals, prefix sums, repeated additions
- **Problem description:** A shop records its sales for each day. Write `busiestWeekTotal(dailySales, days)` that returns the largest total sales of any run of `days` **consecutive** days (a "week" of the requested length). If there are fewer than `days` days of data, return `null`. The direct way re-adds the numbers of every run. Two neighbouring runs share almost all their days: find a way to answer each run with a single subtraction instead.
- **Input:** `dailySales`, an array of whole numbers; `days`, a whole number of at least 1.
- **Output:** The largest total, or `null`.
- **Constraints:** `0 <= dailySales.length <= 1000`, `1 <= days <= 1000`.
- **Example:**

  ```text
  Input:  busiestWeekTotal([5, 1, 3, 8, 2, 9, 4], 3)
  Output: 19
  Input:  busiestWeekTotal([4], 1)
  Output: 4
  Input:  busiestWeekTotal([1, 2], 3)
  Output: null
  ```

- **Explanation:** The runs of 3 days add to 9, 12, 13, 19 and 15. The largest is 19 (8, 2 and 9).
- **Hints:**
  - **Hint 1:** How many runs of `days` days does a list of `n` days have?
  - **Hint 2:** Build the prefix table: `prefix[i]` is the total of the first `i` days.
  - **Hint 3:** The run that starts at `start` has the total `prefix[start + days] - prefix[start]`. Keep the best total, starting from `-Infinity`.
- **Starter code:**

  ```js
  function busiestWeekTotal(dailySales, days) {
    // TODO: return the largest total of any run of consecutive days, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Break-Even Point

- **Difficulty:** Basic
- **Concepts:** cost model, precomputation, when an optimization is worth it
- **Problem description:** You must answer many questions about the same list of `n` items. **Plan A** scans the list for each question: `n` steps per question. **Plan B** first builds a lookup table at a cost of `setupPerItem * n` steps, and then answers each question in 1 step. Write `breakEvenQueries(n, setupPerItem)` that returns the smallest number of questions `q` (at least 1) for which plan B costs **strictly fewer** total steps than plan A. If plan B never wins, return `-1`. First find the answer by trying `q = 1, 2, 3, ...`, then find a formula.
- **Input:** `n`, the list size, and `setupPerItem`, the build cost per item. Both are whole numbers.
- **Output:** A whole number: the smallest winning `q`, or `-1`.
- **Constraints:** `0 <= n <= 1000000`, `0 <= setupPerItem <= 1000`.
- **Example:**

  ```text
  Input:  breakEvenQueries(1000, 3)
  Output: 4
  Input:  breakEvenQueries(10, 1)
  Output: 2
  Input:  breakEvenQueries(1, 5)
  Output: -1
  ```

- **Explanation:** For `n = 1000` and a setup of 3 per item: plan B costs `3000 + q`, plan A costs `1000 * q`. At `q = 3`, B costs 3,003 and A costs 3,000, so A still wins. At `q = 4`, B costs 3,004 and A costs 4,000. With one item the scan costs `q` and the table costs more, so B never wins.
- **Hints:**
  - **Hint 1:** Write the two total costs as expressions in `q`. When is `tableCost < scanCost`?
  - **Hint 2:** Rearrange the inequality to `q * (n - 1) > setupPerItem * n`. For `n` of 1 or less it can never be true.
  - **Hint 3:** The smallest whole `q` above `setupPerItem * n / (n - 1)` is the whole-number part of that division, plus 1. Use `top - (top % bottom)` divided by `bottom` for the whole-number part.
- **Starter code:**

  ```js
  function breakEvenQueries(n, setupPerItem) {
    // TODO: return the smallest q for which building the table is cheaper, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Largest Input That Fits

- **Difficulty:** Basic
- **Concepts:** step budget, growth rates, simulation against formula
- **Problem description:** An algorithm uses `n` steps (`'linear'`), `n * n` steps (`'quadratic'`), `n * n * n` steps (`'cubic'`) or `2` to the power `n` steps (`'exponential'`) for an input of size `n`. Given the growth name and a step `budget`, write `largestInputThatFits(growth, budget)` that returns the largest whole `n` (starting from 0) whose step count is at most the budget. If even `n = 0` does not fit (an exponential algorithm uses `2 ** 0 = 1` step at `n = 0`, so a budget of 0 does not fit), return `-1`. First find the answer by trying `n = 0, 1, 2, ...`. Then find it by arithmetic.
- **Input:** `growth`, one of the four strings above; `budget`, a whole number.
- **Output:** The largest whole `n` that fits, or `-1`.
- **Constraints:** `0 <= budget <= 1000000000000`. The arithmetic version must not try every `n`.
- **Example:**

  ```text
  Input:  largestInputThatFits('quadratic', 100000000)
  Output: 10000
  Input:  largestInputThatFits('cubic', 1000000)
  Output: 100
  Input:  largestInputThatFits('exponential', 0)
  Output: -1
  ```

- **Explanation:** `10000 * 10000` is exactly 100 million, and 10,001 squared is more. `100 * 100 * 100` is a million. This is why quadratic code is fine for 10,000 items but not for 100,000.
- **Hints:**
  - **Hint 1:** Write a small helper that returns the step count for a growth name and `n`.
  - **Hint 2:** Square root, cube root and logarithm base 2 (`Math.sqrt`, `Math.cbrt`, `Math.log2`) give the answer for three of the growth names. Decimal arithmetic can be off by one, so check the neighbours.
  - **Hint 3:** Start from the rounded-down estimate `n`. While `n + 1` still fits, increase `n`. While `n` does not fit and `n` is at least 0, decrease it.
- **Starter code:**

  ```js
  function largestInputThatFits(growth, budget) {
    // TODO: return the largest n whose step count is at most the budget, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Sorted Gift Cards

- **Difficulty:** Basic
- **Concepts:** two indexes, sorted input, safe discarding
- **Problem description:** Gift-card prices are listed from cheapest to dearest. Write `hasPairInSortedPrices(sortedPrices, target)` that returns `true` if two **different** cards add up to exactly `target`. The brute force tries every pair. The sorted order lets one pass do it with two indexes: `left` at the cheapest card and `right` at the dearest. If the sum is too small, the left card is too cheap even with the dearest partner left, so discard it. If the sum is too big, discard the right card.
- **Input:** `sortedPrices`, an array of whole numbers in non-decreasing order; `target`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= sortedPrices.length <= 1000`. The input is sorted (do not sort it again).
- **Example:**

  ```text
  Input:  hasPairInSortedPrices([2, 5, 8, 11, 15, 20], 19)
  Output: true
  Input:  hasPairInSortedPrices([2, 5, 8, 11, 15, 20], 100)
  Output: false
  Input:  hasPairInSortedPrices([4], 8)
  Output: false
  ```

- **Explanation:** `8 + 11` is 19. For 100 even the two dearest cards (35) are far too small. One card of 4 cannot be used twice.
- **Hints:**
  - **Hint 1:** What does the sum of the cheapest and the dearest card tell you about both of them?
  - **Hint 2:** Too small means the cheapest card cannot work with anyone. Too big means the dearest card cannot work with anyone.
  - **Hint 3:** `left = 0`, `right = length - 1`. While `left < right`: compute the sum; equal to the target, return `true`; below it, `left += 1`; above it, `right -= 1`. Return `false` at the end.
- **Starter code:**

  ```js
  function hasPairInSortedPrices(sortedPrices, target) {
    // TODO: use two indexes to look for two different cards that add up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Best Score So Far

- **Difficulty:** Basic
- **Concepts:** precomputation, prefix maximum, repeated questions about prefixes
- **Problem description:** A game records the score of each day, in order. Players ask many questions of the form "what was the best (highest) score during the first `k` days?". Write `bestScoreAfterDays(scores, days)` that returns an array with one answer for each `k` in `days`, in the same order. The direct way scans the first `k` scores for every question. But the answer for `k` is the larger of the answer for `k - 1` and the score of day `k`, so one pass can prepare every answer at once.
- **Input:** `scores`, an array of whole numbers; `days`, an array of whole numbers `k` with `1 <= k <= scores.length`.
- **Output:** An array of best scores, one per question.
- **Constraints:** `0 <= scores.length <= 1000`, `0 <= days.length <= 1000`.
- **Example:**

  ```text
  Input:  bestScoreAfterDays([3, 1, 4, 1, 5], [1, 3, 5])
  Output: [3, 4, 5]
  Input:  bestScoreAfterDays([7], [1, 1])
  Output: [7, 7]
  Input:  bestScoreAfterDays([], [])
  Output: []
  ```

- **Explanation:** The best score of the first day is 3. Of the first three days (3, 1, 4) it is 4, and of all five days it is 5.
- **Hints:**
  - **Hint 1:** What does the best score of the first 3 days tell you about the best score of the first 4?
  - **Hint 2:** Build once a table where `best[i]` is the highest score among the first `i + 1` days.
  - **Hint 3:** `best[0]` is `scores[0]`. For later positions, `best[i]` is the larger of `best[i - 1]` and `scores[i]`. Answer a question `k` with `best[k - 1]`.
- **Starter code:**

  ```js
  function bestScoreAfterDays(scores, days) {
    // TODO: return the best score among the first k days, for every k in days
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: How Many Small Arrays

- **Difficulty:** Basic
- **Concepts:** sizing an exhaustive test, counting by enumeration against a formula, geometric sum
- **Problem description:** An exhaustive check tries **every** array with length `0` to `maxLength` whose items are whole numbers from `0` to `maxValue`. Before running such a check you should know how many arrays it will try. Write `countSmallArrays(maxLength, maxValue)` that returns that number. For `maxLength = 2` and `maxValue = 1` the arrays are `[]`, `[0]`, `[1]`, `[0,0]`, `[0,1]`, `[1,0]`, `[1,1]`: seven of them. Enumerating them one by one works for small sizes and takes forever for large ones. Find the pattern and compute the count directly.
- **Input:** `maxLength` and `maxValue`, whole numbers.
- **Output:** The number of arrays.
- **Constraints:** `0 <= maxLength <= 15`, `0 <= maxValue <= 9`. The answer fits exactly in an ordinary number.
- **Example:**

  ```text
  Input:  countSmallArrays(2, 1)
  Output: 7
  Input:  countSmallArrays(4, 3)
  Output: 341
  Input:  countSmallArrays(3, 0)
  Output: 4
  ```

- **Explanation:** For `maxValue = 3` each item has 4 choices. Length 0 has 1 array, length 1 has 4, length 2 has 16, length 3 has 64 and length 4 has 256: 1 + 4 + 16 + 64 + 256 = 341. With `maxValue = 0` every item must be 0, so there is one array of each length.
- **Hints:**
  - **Hint 1:** How many arrays of exactly `L` items are there if each item has `c` choices?
  - **Hint 2:** Each extra item multiplies the count by `c`. So there are `c` to the power `L` arrays of length `L`, and the empty array counts as 1.
  - **Hint 3:** Let `choices = maxValue + 1`. Add up `choices ** length` for every length from 0 to `maxLength`. Keep a running `power` that you multiply by `choices` each time.
- **Starter code:**

  ```js
  function countSmallArrays(maxLength, maxValue) {
    // TODO: return how many arrays have length 0..maxLength and items 0..maxValue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: How Many Calls Were Wasted

- **Difficulty:** Basic
- **Concepts:** measuring repeated work, caching value, `Set`
- **Problem description:** A program calls an expensive function many times. The log lists the argument of each call, in order, as strings. A cache would answer any call whose argument was already seen earlier without doing the work again. Write `wastedCalls(callLog)` that returns how many calls such a cache would have saved: the number of calls whose argument appeared in an earlier call. The answer tells you whether adding a cache is worth the trouble.
- **Input:** `callLog`, an array of strings.
- **Output:** A count.
- **Constraints:** `0 <= callLog.length <= 1000`.
- **Example:**

  ```text
  Input:  wastedCalls(['a', 'b', 'a', 'c', 'b', 'a'])
  Output: 3
  Input:  wastedCalls(['x', 'x', 'x'])
  Output: 2
  Input:  wastedCalls([])
  Output: 0
  ```

- **Explanation:** In the first log the second `a`, the second `b` and the third `a` repeat an earlier argument: 3 wasted calls. In the second log only the first call is needed.
- **Hints:**
  - **Hint 1:** Which calls were really needed? Which were repeats?
  - **Hint 2:** For each call, you need to know whether its argument was seen before. A `Set` answers that quickly.
  - **Hint 3:** Loop over the log with a set `seen`. If `seen.has(call)`, add 1 to `wasted`; otherwise add the call to the set. Return `wasted`.
- **Starter code:**

  ```js
  function wastedCalls(callLog) {
    // TODO: count the calls whose argument appeared in an earlier call
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Divisor Counts for Everyone

- **Difficulty:** Intermediate
- **Concepts:** flipping the loops, marking multiples, precomputing for a whole range
- **Problem description:** A **divisor** of `k` is a whole number that divides `k` exactly (6 has divisors 1, 2, 3 and 6). Write `divisorCountsUpTo(limit)` that returns an array `counts` where `counts[k]` is the number of divisors of `k`, for every `k` from 1 to `limit` (`counts[0]` is 0). The direct way tests every candidate divisor for every number. Think about the loops the other way round: a divisor `d` divides exactly the numbers `d, 2d, 3d, ...`, so instead of asking "which `d` divide `k`?" you can walk through the multiples of each `d` and add 1 to each.
- **Input:** `limit`, a whole number.
- **Output:** An array of `limit + 1` counts.
- **Constraints:** `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  divisorCountsUpTo(6)
  Output: [0, 1, 2, 2, 3, 2, 4]
  Input:  divisorCountsUpTo(1)
  Output: [0, 1]
  Input:  divisorCountsUpTo(0)
  Output: [0]
  ```

- **Explanation:** 4 has divisors 1, 2, 4 (three). 5 has 1 and 5 (two). 6 has 1, 2, 3, 6 (four).
- **Hints:**
  - **Hint 1:** Which numbers does the divisor 3 divide, up to 12?
  - **Hint 2:** Start with an array of `limit + 1` zeros. Loop over each possible divisor `d` and over its multiples.
  - **Hint 3:** For `d` from 1 to `limit`: for `multiple = d; multiple <= limit; multiple += d`: add 1 to `counts[multiple]`.
- **Starter code:**

  ```js
  function divisorCountsUpTo(limit) {
    // TODO: return the number of divisors of every number from 0 to limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Grid Paths With a Cache

- **Difficulty:** Intermediate
- **Concepts:** caching, recursion with two arguments, composite cache keys
- **Problem description:** A robot stands in the top-left cell of a grid with `rows` rows and `cols` columns. It can move one cell right or one cell down, and must reach the bottom-right cell. How many different routes are there? The plain recursion below is correct: a grid with one row or one column has exactly one route, and otherwise the routes are those that start by going down plus those that start by going right. It repeats the same sub-grids again and again. Write `gridPathsWithCache(rows, cols)` with the same answers, but with a `Map` so that each sub-grid is worked out once. The key must identify **both** numbers.
- **Input:** `rows` and `cols`, whole numbers of at least 1.
- **Output:** The number of routes.
- **Constraints:** `1 <= rows, cols <= 18`. The answer fits exactly in an ordinary number.
- **Example:**

  ```text
  Input:  gridPathsWithCache(3, 3)
  Output: 6
  Input:  gridPathsWithCache(1, 5)
  Output: 1
  Input:  gridPathsWithCache(10, 10)
  Output: 48620
  ```

- **Explanation:** In a 3 by 3 grid the robot makes two moves right and two moves down in some order: 6 orders. In a single row there is only one way to go. A 10 by 10 grid already has 48,620 routes, found by the plain recursion in about 97,000 calls.
- **Hints:**
  - **Hint 1:** Which sub-grids does the plain recursion visit more than once?
  - **Hint 2:** The answer depends on two numbers, so the cache key must combine them. What goes wrong if you glue `1` and `23` into `"123"`?
  - **Hint 3:** Use a key such as `row + ',' + col`. In the inner function: base case; if the cache has the key, return its value; otherwise compute from the two smaller grids, store, return.
- **Starter code:**

  ```js
  function gridPathsPlain(rows, cols) {
    if (rows === 1 || cols === 1) {
      return 1;
    }
    return gridPathsPlain(rows - 1, cols) + gridPathsPlain(rows, cols - 1);
  }

  function gridPathsWithCache(rows, cols) {
    // TODO: same answers as gridPathsPlain, but each sub-grid is worked out once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Nearby Repeat

- **Difficulty:** Intermediate
- **Concepts:** `Map` of last positions, bounded distance, brute force over a limited range
- **Problem description:** A sensor reports a value each second. A **nearby repeat** is two equal values whose positions are at most `distance` seconds apart. Write `hasNearbyRepeat(items, distance)` that returns `true` if one exists. The direct way compares each item with the next `distance` items. A single pass can do better: remember, for each value, the **last position** where you saw it, and when the value appears again compare the two positions.
- **Input:** `items`, an array of values comparable with `===`; `distance`, a whole number of at least 1.
- **Output:** A boolean.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  hasNearbyRepeat([1, 2, 3, 1], 3)
  Output: true
  Input:  hasNearbyRepeat([1, 2, 3, 1], 2)
  Output: false
  Input:  hasNearbyRepeat([4, 4], 1)
  Output: true
  ```

- **Explanation:** The two 1s are at positions 0 and 3, which are 3 apart. That is within a distance of 3 but not within 2.
- **Hints:**
  - **Hint 1:** For an item that you have seen before, which earlier position is the closest one?
  - **Hint 2:** The closest earlier position of a value is the last one where you saw it. A `Map` from value to position can hold it, updated at every step.
  - **Hint 3:** For each index: if the map has the item and `index - map.get(item) <= distance`, return `true`. Then `map.set(item, index)`. Return `false` after the loop.
- **Starter code:**

  ```js
  function hasNearbyRepeat(items, distance) {
    // TODO: return true if two equal items are at most distance positions apart
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Do the Bookings Clash

- **Difficulty:** Intermediate
- **Concepts:** sorting a copy, neighbours after sorting, overlap test
- **Problem description:** A meeting room has bookings, each a pair `[start, end]` with `start < end`. A booking holds the room from `start` up to, but not including, `end`, so `[1, 3]` and `[3, 5]` do **not** clash. Write `bookingsClash(bookings)` that returns `true` if any two bookings overlap. The direct way tests every pair. If the bookings are sorted by start time, only neighbours need to be compared: think about why.
- **Input:** `bookings`, an array of `[start, end]` pairs of whole numbers (in any order).
- **Output:** A boolean.
- **Constraints:** `0 <= bookings.length <= 1000`. Do not change the input array.
- **Example:**

  ```text
  Input:  bookingsClash([[1, 3], [3, 5], [6, 8]])
  Output: false
  Input:  bookingsClash([[1, 4], [3, 5]])
  Output: true
  Input:  bookingsClash([])
  Output: false
  ```

- **Explanation:** In the first list each booking ends when the next begins, which is allowed. In the second list the room is needed by both between times 3 and 4.
- **Hints:**
  - **Hint 1:** Two bookings `a` and `b` overlap when each starts before the other ends.
  - **Hint 2:** After sorting by start, if a booking overlaps some earlier booking, it also overlaps the one right before it. Why?
  - **Hint 3:** Sort a copy with `(a, b) => a[0] - b[0]`. For each position from 1, if `ordered[i][0] < ordered[i - 1][1]`, return `true`. Return `false` at the end.
- **Starter code:**

  ```js
  function bookingsClash(bookings) {
    // TODO: return true if any two bookings overlap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Count Elements With a Successor

- **Difficulty:** Intermediate
- **Concepts:** `Set` membership instead of a scan, counting with repeats
- **Problem description:** Write `countWithSuccessor(numbers)` that returns how many numbers `x` in the list have `x + 1` somewhere in the same list. Every occurrence of `x` counts separately. A direct way scans the list for `x + 1` for every `x`. Since the list does not change, build the answer to "is this value in the list?" once.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A count.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countWithSuccessor([1, 2, 3])
  Output: 2
  Input:  countWithSuccessor([1, 1, 3, 3, 5, 5, 7, 7])
  Output: 0
  Input:  countWithSuccessor([1, 1, 2])
  Output: 2
  ```

- **Explanation:** In `[1, 2, 3]`, 1 has the successor 2 and 2 has 3, but 3 has no 4. In `[1, 1, 2]` both 1s have the successor 2, while 2 has no 3.
- **Hints:**
  - **Hint 1:** For one number, which question must you answer about the rest of the list?
  - **Hint 2:** Put all the numbers in a `Set` first. Repeats do not matter to the set.
  - **Hint 3:** Loop over the original list (so repeats count) and add 1 whenever `present.has(number + 1)`.
- **Starter code:**

  ```js
  function countWithSuccessor(numbers) {
    // TODO: count the numbers x for which x + 1 is also in the list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Vowel Queries

- **Difficulty:** Intermediate
- **Concepts:** prefix counts, repeated range questions, strings
- **Problem description:** A text editor wants to answer many questions of the form "how many vowels (`a`, `e`, `i`, `o`, `u`) are there from position `from` to position `to`, both included?". Write `countVowelsInRanges(text, ranges)` that returns an array with one count per question. Checking the characters of every range works. The idea of prefix sums is not limited to adding numbers: a table of "vowels among the first `i` characters" answers any range with a subtraction.
- **Input:** `text`, a string of lowercase letters; `ranges`, an array of `[from, to]` pairs with `0 <= from <= to < text.length`.
- **Output:** An array of counts.
- **Constraints:** `0 <= text.length <= 1000`, `0 <= ranges.length <= 1000`.
- **Example:**

  ```text
  Input:  countVowelsInRanges('education', [[0, 2], [3, 8], [0, 8]])
  Output: [2, 3, 5]
  Input:  countVowelsInRanges('xyz', [[0, 2]])
  Output: [0]
  Input:  countVowelsInRanges('', [])
  Output: []
  ```

- **Explanation:** In `education` the vowels are at positions 0 (e), 2 (u), 4 (a), 6 (i) and 7 (o). Positions 0 to 2 hold `e`, `d`, `u`: two vowels. Positions 3 to 8 hold `c`, `a`, `t`, `i`, `o`, `n`: three.
- **Hints:**
  - **Hint 1:** What did the prefix table store for numbers? What could it store for "vowel or not"?
  - **Hint 2:** Let `prefix[i]` be the number of vowels among the first `i` characters, with `prefix[0] = 0`.
  - **Hint 3:** `prefix[i + 1] = prefix[i] + (text[i] is a vowel ? 1 : 0)`. The answer for a range is `prefix[to + 1] - prefix[from]`.
- **Starter code:**

  ```js
  function countVowelsInRanges(text, ranges) {
    // TODO: return the number of vowels in each [from, to] range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Sort Once, Ask Many

- **Difficulty:** Intermediate
- **Concepts:** sorting once, repeated order questions, hoisting work out of a loop
- **Problem description:** Write `kthSmallestAnswers(numbers, positions)` that answers several questions of the form "what is the `k`-th smallest number in the list?" (counting from 1, equal numbers counted separately). It returns an array with one answer per position. A first draft sorts a fresh copy of the numbers for every question. The sorted order never changes between questions, so ask yourself what could be done once.
- **Input:** `numbers`, an array of whole numbers; `positions`, an array of whole numbers `k` with `1 <= k <= numbers.length`.
- **Output:** An array of answers in the order of `positions`.
- **Constraints:** `1 <= numbers.length <= 1000`, `0 <= positions.length <= 1000`. Do not change `numbers`.
- **Example:**

  ```text
  Input:  kthSmallestAnswers([9, 2, 7, 2, 5], [1, 2, 5])
  Output: [2, 2, 9]
  Input:  kthSmallestAnswers([4], [1, 1])
  Output: [4, 4]
  Input:  kthSmallestAnswers([3, 1, 2], [])
  Output: []
  ```

- **Explanation:** Sorted, the first list is `2, 2, 5, 7, 9`. The 1st and 2nd smallest are both 2 (the repeat counts twice), and the 5th is 9.
- **Hints:**
  - **Hint 1:** Does the answer to the second question need a new sort?
  - **Hint 2:** Sort a copy once, outside the loop over the questions.
  - **Hint 3:** `ordered = numbers.slice().sort((a, b) => a - b)`. For each position `k` push `ordered[k - 1]`.
- **Starter code:**

  ```js
  function kthSmallestAnswers(numbers, positions) {
    // TODO: return the k-th smallest number for each k in positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Closest Pair of Words

- **Difficulty:** Intermediate
- **Concepts:** single pass, remembering last positions, pair distances
- **Problem description:** A text is an array of words. Given two different words `first` and `second`, find the smallest distance between a position holding `first` and a position holding `second` (positions `3` and `5` are 2 apart). Write `closestWordDistance(words, first, second)`. Return `-1` if either word does not appear. The direct way tries every pair of positions. Notice that when you reach an occurrence of one word, only the **latest** occurrence of the other word before it can be the closest one.
- **Input:** `words`, an array of strings; `first` and `second`, two different strings.
- **Output:** The smallest distance, or `-1`.
- **Constraints:** `0 <= words.length <= 1000`.
- **Example:**

  ```text
  Input:  closestWordDistance(['a', 'b', 'c', 'a', 'd', 'b'], 'a', 'b')
  Output: 1
  Input:  closestWordDistance(['x', 'y'], 'x', 'z')
  Output: -1
  Input:  closestWordDistance(['a', 'c', 'c', 'b'], 'b', 'a')
  Output: 3
  ```

- **Explanation:** In the first list `a` is at positions 0 and 3, `b` at 1 and 5. The pair 0 and 1 is 1 apart, the closest possible. In the third list the only `a` and `b` are 3 apart, whichever word is called first.
- **Hints:**
  - **Hint 1:** At a position holding `second`, which earlier position holding `first` is the nearest?
  - **Hint 2:** Keep two variables, the last position of `first` and the last position of `second`, both starting at `-1`.
  - **Hint 3:** At each position: if the word is `first`, update `lastFirst` and, if `lastSecond` is known, test `index - lastSecond`. If the word is `second`, do the mirror image. Keep the smallest distance, starting from `-1`.
- **Starter code:**

  ```js
  function closestWordDistance(words, first, second) {
    // TODO: return the smallest distance between the two words, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Find the Celebrity

- **Difficulty:** Intermediate
- **Concepts:** elimination, reducing candidates, counting look-ups in a matrix
- **Problem description:** At a party, a **celebrity** is a person whom everybody else knows and who knows nobody else. The party is given as a square table `knows` where `knows[a][b]` is `true` if person `a` knows person `b` (the diagonal is never used). Write `findCelebrity(knows)` that returns the number of the celebrity, or `-1` if there is none. At most one celebrity can exist. Checking every person against everybody is the brute force. A faster idea: if `a` knows `b`, then `a` cannot be the celebrity; if `a` does not know `b`, then `b` cannot be the celebrity. Each question therefore removes one person.
- **Input:** `knows`, an `n` by `n` array of booleans.
- **Output:** The index of the celebrity, or `-1`.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  findCelebrity([[false, true, true], [false, false, true], [false, false, false]])
  Output: 2
  Input:  findCelebrity([[false, true], [true, false]])
  Output: -1
  Input:  findCelebrity([[false]])
  Output: 0
  ```

- **Explanation:** In the first table everybody knows person 2, and person 2 knows nobody. In the second table the two people know each other, so neither is a celebrity. A single person is a celebrity because there is nobody else to know.
- **Hints:**
  - **Hint 1:** What does `knows[a][b]` being `true` tell you about `a`? And `false` about `b`?
  - **Hint 2:** Keep one candidate. Walk through the other people and, whenever the candidate knows someone, replace the candidate by that person.
  - **Hint 3:** After one pass only one candidate remains. Verify it: for every other person `p`, `knows[candidate][p]` must be `false` and `knows[p][candidate]` must be `true`. Return the candidate or `-1`.
- **Starter code:**

  ```js
  function findCelebrity(knows) {
    // TODO: return the celebrity's number, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Hidden Loops in Spread

- **Difficulty:** Intermediate
- **Concepts:** hidden cost of copying, spread syntax, `push`, counting element writes
- **Problem description:** A first draft of `keepEvenNumbers` builds its answer like this: `result = [...result, number];`. The spread syntax `...result` copies **every** item of `result` into a brand-new array each time, so adding the `k`-th item costs `k` writes, and the whole function costs about `m * m / 2` writes for `m` even numbers. That is a loop hidden inside a single line. Write `keepEvenNumbers(numbers)` that returns an array of the even numbers in their original order, without building a new array each time.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A new array holding the even numbers, in order.
- **Constraints:** `0 <= numbers.length <= 100000`. Do not change `numbers`.
- **Example:**

  ```text
  Input:  keepEvenNumbers([1, 2, 3, 4, 6])
  Output: [2, 4, 6]
  Input:  keepEvenNumbers([1, 3])
  Output: []
  Input:  keepEvenNumbers([])
  Output: []
  ```

- **Explanation:** The even numbers of the first list are 2, 4 and 6. With spreading, the writes are 1 + 2 + 3 = 6; with `push`, each even number is written once: 3 writes.
- **Hints:**
  - **Hint 1:** Which array method adds one item to the end of an existing array without copying the rest?
  - **Hint 2:** Create `result` once with `const result = [];` and keep adding to the same array.
  - **Hint 3:** Loop over `numbers`; when `number % 2 === 0`, call `result.push(number)`. Return `result`.
- **Starter code:**

  ```js
  function keepEvenNumbers(numbers) {
    // TODO: return the even numbers in order, adding each one to the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Catch the Bad Optimization

- **Difficulty:** Medium
- **Concepts:** exhaustive testing, smallest counterexample, generating inputs without storing them
- **Problem description:** An optimization is only trustworthy if it agrees with the brute force on **every** small input. Write `smallestFailingList(slowFn, fastFn, maxLength, maxValue)` that tries every list with `0` to `maxLength` items, each a whole number from `0` to `maxValue`, and returns the first one on which `slowFn` and `fastFn` give different results (compared with `JSON.stringify`), or `null` if they always agree. Try shorter lists first and, within one length, go in dictionary order (`[0, 0]`, `[0, 1]`, `[1, 0]`, ...: the last item changes fastest). Then the list you return is the **smallest** counterexample, the easiest one to debug.
- **Input:** `slowFn` and `fastFn`, functions that take a list; `maxLength` and `maxValue`, whole numbers.
- **Output:** The first failing list, or `null`.
- **Constraints:** `0 <= maxLength <= 7`, `0 <= maxValue <= 5`. Both functions are pure.
- **Example:**

  ```text
  Input:  smallestFailingList(hasRepeatSlow, hasRepeatNeighbours, 4, 3)
  Output: [0, 1, 0]
  Input:  smallestFailingList(hasRepeatSlow, hasRepeatSlow, 4, 3)
  Output: null
  Input:  smallestFailingList(hasRepeatSlow, () => true, 3, 1)
  Output: []
  ```

- **Explanation:** `hasRepeatSlow` compares every pair; `hasRepeatNeighbours` (a flawed "fast" version) compares only adjacent items. The first list on which they differ is `[0, 1, 0]`: the two 0s are not adjacent. The third call fails on the empty list at once: `hasRepeatSlow([])` is `false` but the second function says `true`.
- **Hints:**
  - **Hint 1:** How many lists are there for `maxLength` 4 and `maxValue` 3? Do you need to keep them all in memory?
  - **Hint 2:** For each length and for each number `code` from 0 to `(maxValue + 1) ** length - 1`, read `code` as a number in base `maxValue + 1` and write its digits into a list, last slot first.
  - **Hint 3:** Test each list as soon as it is built, and `return` the first one that fails. After all the loops, return `null`.
- **Starter code:**

  ```js
  function smallestFailingList(slowFn, fastFn, maxLength, maxValue) {
    // TODO: return the smallest list where the two functions disagree, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Keep Only What You Need

- **Difficulty:** Medium
- **Concepts:** time-space trade-off in the other direction, rolling variables, auxiliary space
- **Problem description:** Counting the ways to climb `stairs` stairs (1 or 2 at a time) can be done from the bottom up: ways for stair 2 come from stairs 0 and 1, ways for stair 3 from stairs 1 and 2, and so on. The function `waysWithTable` below stores every answer in an array of `stairs + 1` slots. But to compute the next answer you only ever read the **last two**. Write `waysWithTwoVariables(stairs)` that returns the same answer with a constant amount of memory: two variables and no array.
- **Input:** `stairs`, a whole number.
- **Output:** The number of ways.
- **Constraints:** `0 <= stairs <= 60`. The answer is exact in an ordinary number.
- **Example:**

  ```text
  Input:  waysWithTwoVariables(4)
  Output: 5
  Input:  waysWithTwoVariables(1)
  Output: 1
  Input:  waysWithTwoVariables(60)
  Output: 2504730781961
  ```

- **Explanation:** The ways follow 1, 1, 2, 3, 5, ...: each is the sum of the previous two. After computing the answer for stair 4 you can forget the answer for stair 2.
- **Hints:**
  - **Hint 1:** Which stored answers does the next step read? Which ones will never be read again?
  - **Hint 2:** Keep `previous` (the answer for the stair before the last) and `current` (the answer for the last stair).
  - **Hint 3:** Start with `previous = 1`, `current = 1`. For each stair from 2 to `stairs`: `next = previous + current`, then `previous = current`, then `current = next`. Return `current`.
- **Starter code:**

  ```js
  function waysWithTable(stairs) {
    const table = [1, 1];
    for (let stair = 2; stair <= stairs; stair += 1) {
      table.push(table[stair - 1] + table[stair - 2]);
    }
    return table[stairs];
  }

  function waysWithTwoVariables(stairs) {
    // TODO: same answers as waysWithTable, using two variables instead of an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Shortest Jobs First

- **Difficulty:** Medium
- **Concepts:** factorial brute force, sorting as the optimization, exchange argument
- **Problem description:** A single worker runs `n` tasks one after another. Task `i` takes `durations[i]` time. A task's **waiting time** is how long it waits before it starts (the sum of the durations of the tasks that ran before it). Write `minTotalWaiting(durations)` that returns the smallest possible **sum of waiting times** over all orders. The brute force tries every order (n! of them, only feasible for about 8 tasks). Look for the rule that gives the best order directly: if a long task runs just before a short one, what happens to the total when you swap them?
- **Input:** `durations`, an array of positive whole numbers.
- **Output:** The minimum total waiting time.
- **Constraints:** `0 <= durations.length <= 1000`. Do not change the input.
- **Example:**

  ```text
  Input:  minTotalWaiting([3, 1, 2])
  Output: 4
  Input:  minTotalWaiting([5])
  Output: 0
  Input:  minTotalWaiting([])
  Output: 0
  ```

- **Explanation:** In the order 1, 2, 3 the waiting times are 0, 1 and 3, a total of 4. Every other order is worse, for example 3, 2, 1 gives 0 + 3 + 5 = 8. A single task waits 0.
- **Hints:**
  - **Hint 1:** Take two neighbouring tasks, `a` then `b`. What does swapping them change for tasks outside the pair? For the pair itself?
  - **Hint 2:** Swapping so that the shorter task goes first never increases the total. So the best order is sorted by duration.
  - **Hint 3:** Sort a copy in ascending order. Keep `elapsed` (time used so far) and `waiting` (total). For each task: add `elapsed` to `waiting`, then add the task's duration to `elapsed`.
- **Starter code:**

  ```js
  function minTotalWaiting(durations) {
    // TODO: return the smallest possible sum of waiting times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Sum of All Pair Gaps

- **Difficulty:** Medium
- **Concepts:** sorting plus a running total, counting each item's contribution
- **Problem description:** Houses stand along a road at the given positions. Write `sumOfPairGaps(positions)` that returns the sum of `|a - b|` over **all pairs** of different houses (each pair once). The brute force adds every pair. If the positions are sorted, the gap between a house and each earlier house is simply `position - earlierPosition`, and the sum over all the earlier houses can be computed from a running total instead of one by one.
- **Input:** `positions`, an array of whole numbers (in any order, repeats allowed).
- **Output:** The sum of all pair gaps.
- **Constraints:** `0 <= positions.length <= 1000`, `0 <= positions[i] <= 1000000`. Do not change the input.
- **Example:**

  ```text
  Input:  sumOfPairGaps([1, 5, 2])
  Output: 8
  Input:  sumOfPairGaps([7])
  Output: 0
  Input:  sumOfPairGaps([10, 0, 4, 7])
  Output: 33
  ```

- **Explanation:** The pairs of `[1, 5, 2]` have gaps 4, 1 and 3: 8 in total. For a single house there is no pair.
- **Hints:**
  - **Hint 1:** In sorted order, how far is the house at index `i` from each of the `i` houses before it?
  - **Hint 2:** The sum of those `i` gaps is `i * position - (sum of the earlier positions)`.
  - **Hint 3:** Sort a copy ascending. Keep `before`, the sum of the positions already visited. For each index `i`: add `ordered[i] * i - before` to `total`, then add `ordered[i]` to `before`.
- **Starter code:**

  ```js
  function sumOfPairGaps(positions) {
    // TODO: return the sum of |a - b| over all pairs of houses
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Can We Hit the Total

- **Difficulty:** Medium
- **Concepts:** exponential recursion, caching with a composite key, bounding the state space
- **Problem description:** Given positive whole numbers and a `target`, can you pick some of the numbers (each at most once, possibly none) that add up to exactly `target`? Write `canMakeTotal(numbers, target)`. The direct recursion looks at each number in turn and tries two branches: take it or leave it. That makes up to `2 ** n` calls. But a call is described by only two values: the index of the next number and the amount still to be made. Many branches reach the same pair, so a cache can remove the repeats.
- **Input:** `numbers`, an array of positive whole numbers; `target`, a whole number of at least 0.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 40`, `0 <= target <= 200`.
- **Example:**

  ```text
  Input:  canMakeTotal([3, 34, 4, 12, 5, 2], 9)
  Output: true
  Input:  canMakeTotal([3, 34, 4, 12, 5, 2], 30)
  Output: false
  Input:  canMakeTotal([3, 34, 4], 0)
  Output: true
  ```

- **Explanation:** `4 + 5` makes 9. The list can give at most `3 + 4 + 12 + 5 + 2 = 26` without the 34, and 34 alone is already too big for 30, so 30 is impossible. A target of 0 is made by choosing nothing.
- **Hints:**
  - **Hint 1:** What two things describe the situation after some choices have been made?
  - **Hint 2:** Write a recursive helper `explore(index, remaining)`. The answers `true` for `remaining === 0` and `false` for `remaining < 0` or no numbers left are the base cases.
  - **Hint 3:** `explore(index, remaining)` is `explore(index + 1, remaining - numbers[index])` (take it) or `explore(index + 1, remaining)` (leave it). Store the result in a `Map` under the key `index + ',' + remaining`.
- **Starter code:**

  ```js
  function canMakeTotal(numbers, target) {
    // TODO: return true if some of the numbers add up to exactly the target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Count the Negatives

- **Difficulty:** Medium
- **Concepts:** two indexes on a sorted grid, discarding a row or a column at each step
- **Problem description:** A grid of whole numbers has rows sorted from largest to smallest (left to right) and columns sorted from largest to smallest (top to bottom). Write `countNegatives(grid)` that returns how many cells hold a negative number. The brute force looks at every cell. The sorted order gives you a staircase: start at the bottom-left cell. If it is negative, then every cell to its right in that row is negative as well, so count them all and move **up**. If it is not negative, then every cell above it in that column is not negative either (columns are sorted too), so that column is finished: move **right**. Each step discards a whole row or column.
- **Input:** `grid`, an array of rows (arrays of whole numbers); all rows have the same length; each row and each column is in non-increasing order.
- **Output:** The number of negative cells.
- **Constraints:** `0 <= number of rows, columns <= 1000`.
- **Example:**

  ```text
  Input:  countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]])
  Output: 8
  Input:  countNegatives([[3, 2], [1, 0]])
  Output: 0
  Input:  countNegatives([])
  Output: 0
  ```

- **Explanation:** The four rows hold 1, 1, 2 and 4 negative numbers: 8 in total. In the second grid 0 is not negative.
- **Hints:**
  - **Hint 1:** If a cell is negative, what do you know about the cells to its right? If it is not negative, what do you know about the cells above it?
  - **Hint 2:** Use two indexes, `row` and `col`, starting at the bottom-left corner. Each step changes exactly one of them.
  - **Hint 3:** While `row >= 0` and `col < columns`: if `grid[row][col] < 0`, add `columns - col` to the count and do `row -= 1`; otherwise do `col += 1`.
- **Starter code:**

  ```js
  function countNegatives(grid) {
    // TODO: return the number of negative cells using the sorted rows and columns
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Add Up Every Stretch

- **Difficulty:** Medium
- **Concepts:** triple loop, counting how often each item is used, contribution
- **Problem description:** A **stretch** is a run of one or more consecutive items of a list. The list `[1, 2, 3]` has six stretches: `[1]`, `[2]`, `[3]`, `[1, 2]`, `[2, 3]` and `[1, 2, 3]`, with totals 1, 2, 3, 3, 5 and 6. Write `sumOfAllStretches(numbers)` that returns the sum of the totals of **all** stretches (here 20). The direct way builds each stretch and adds its items, which is cubic. Instead of asking "what does each stretch add up to?", ask "in how many stretches does each item appear?".
- **Input:** `numbers`, an array of whole numbers (negatives allowed).
- **Output:** The sum of all stretch totals.
- **Constraints:** `0 <= numbers.length <= 200`. The answer fits in an ordinary number.
- **Example:**

  ```text
  Input:  sumOfAllStretches([1, 2, 3])
  Output: 20
  Input:  sumOfAllStretches([-1, 2])
  Output: 2
  Input:  sumOfAllStretches([])
  Output: 0
  ```

- **Explanation:** For `[-1, 2]` the stretches are `[-1]`, `[2]` and `[-1, 2]`, with totals -1, 2 and 1, which add up to 2.
- **Hints:**
  - **Hint 1:** Take the item at index 1 of `[1, 2, 3]`. List the stretches that contain it.
  - **Hint 2:** A stretch containing the item at index `i` starts at one of the `i + 1` positions up to `i`, and ends at one of the `n - i` positions from `i` on.
  - **Hint 3:** The item at index `i` appears in `(i + 1) * (n - i)` stretches, so add `numbers[i] * (i + 1) * (n - i)` for every index.
- **Starter code:**

  ```js
  function sumOfAllStretches(numbers) {
    // TODO: return the sum of the totals of every stretch of consecutive items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Where to Optimize First

- **Difficulty:** Medium
- **Concepts:** profiling by step counts, choosing the best optimization, repeated totals
- **Problem description:** A program runs in stages, and each stage uses a measured number of steps: `{ name, steps }`. You have proposals to speed up one stage each: `{ stage, newSteps }` says that stage `stage` could be made to use `newSteps` steps. Write `bestStageToSpeedUp(stages, proposals)` that returns the name of the stage whose proposal makes the **total** number of steps smallest (the first one in the list if several tie), or `null` if there are no proposals. A tenfold speedup of a small stage can save less than a halving of a big one, so compare total savings, not percentages. Recomputing the whole total for every proposal repeats work.
- **Input:** `stages`, an array of `{ name, steps }`; `proposals`, an array of `{ stage, newSteps }`. Every proposal names a stage that exists, and stage names are distinct.
- **Output:** The name of the best stage to speed up, or `null`.
- **Constraints:** `0 <= stages.length, proposals.length <= 1000`.
- **Example:**

  ```text
  Input:  bestStageToSpeedUp(
            [{ name: 'load', steps: 900 }, { name: 'parse', steps: 80 }, { name: 'save', steps: 20 }],
            [{ stage: 'parse', newSteps: 8 }, { stage: 'load', newSteps: 450 }, { stage: 'save', newSteps: 2 }])
  Output: 'load'
  Input:  bestStageToSpeedUp([{ name: 'a', steps: 5 }], [])
  Output: null
  ```

- **Explanation:** Speeding up `parse` tenfold saves 72 steps, `save` tenfold saves 18, but merely halving `load` saves 450.
- **Hints:**
  - **Hint 1:** The total after a proposal is the old total minus what that stage saves. Does the old total depend on the proposal?
  - **Hint 2:** Build a `Map` from stage name to its steps once. The saving of a proposal is `oldSteps - newSteps`.
  - **Hint 3:** Loop over the proposals and keep the one with the largest saving (start from `-Infinity`, and replace only when strictly larger so that the first one wins ties).
- **Starter code:**

  ```js
  function bestStageToSpeedUp(stages, proposals) {
    // TODO: return the name of the stage whose proposal saves the most steps, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: When Precomputing Backfires

- **Difficulty:** Medium
- **Concepts:** cost model, updates between queries, simulation against arithmetic
- **Problem description:** A list of `n` numbers receives a sequence of operations. An operation is either `['sum', from, to]` (return the total of positions `from` to `to`, both included) or `['set', index, value]` (replace one number). Two plans: **scan** adds up the range of each `sum` (one step per number) and a `set` costs 1 step. **prefix** builds a prefix-sum table at the start (`n` steps), answers each `sum` in 1 step, and, because a `set` changes the data, **rebuilds the whole table** after every `set` (`n` steps). Write `cheaperPlan(n, operations)` that returns `{ winner, scanSteps, prefixSteps }` where `winner` is `'prefix'` if it needs strictly fewer steps and `'scan'` otherwise. Counting by simulating every step is the brute force; counting the operations and using arithmetic is the quick way.
- **Input:** `n`, a whole number; `operations`, an array of `['sum', from, to]` and `['set', index, value]` entries.
- **Output:** `{ winner, scanSteps, prefixSteps }`.
- **Constraints:** `0 <= n <= 1000`, `0 <= operations.length <= 1000`; every `sum` has `0 <= from <= to < n`.
- **Example:**

  ```text
  Input:  cheaperPlan(1000, [['sum', 0, 999], ['sum', 0, 999], ['sum', 0, 999]])
  Output: { winner: 'prefix', scanSteps: 3000, prefixSteps: 1003 }
  Input:  cheaperPlan(1000, [['sum', 0, 999], ['set', 5, 42], ['set', 6, 1], ['set', 7, 2], ['set', 8, 3], ['set', 9, 4]])
  Output: { winner: 'scan', scanSteps: 1005, prefixSteps: 6001 }
  ```

- **Explanation:** With three whole-list sums the table pays for itself (1,003 steps against 3,000). With one sum and five updates, the table is rebuilt five times (5,000 steps) and the plain scan wins.
- **Hints:**
  - **Hint 1:** Count the `sum` operations, the `set` operations, and how many numbers the `sum` ranges cover in total.
  - **Hint 2:** `scanSteps` = (total range lengths) + (number of sets). `prefixSteps` = `n` + (number of sums) + `n` × (number of sets).
  - **Hint 3:** A range from `from` to `to` has `to - from + 1` numbers. Loop over the operations once, accumulate the three counts, then compute both totals and compare.
- **Starter code:**

  ```js
  function cheaperPlan(n, operations) {
    // TODO: return { winner, scanSteps, prefixSteps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Three Slow Spots

- **Difficulty:** Medium
- **Concepts:** combining levers, hoisting work out of a loop, hashing, verifying against a brute force
- **Problem description:** An online shop has a list of orders, `{ customer, amount }`, and a list of VIP customer names. An order is **big** if its amount is strictly greater than the average amount of all the orders. Write `loyalVipCount(orders, vipIds)` that returns how many **different** VIP customers placed at least one big order. A first draft has three slow spots: it recomputes the average for every order, it scans the VIP list for every big order, and it scans the list of customers already counted before adding a new one. Fix all three, and check your version against the slow one.
- **Input:** `orders`, an array of `{ customer, amount }` (amounts are whole numbers); `vipIds`, an array of customer names.
- **Output:** A count.
- **Constraints:** `0 <= orders.length <= 1000`, `0 <= vipIds.length <= 1000`.
- **Example:**

  ```text
  Input:  loyalVipCount([{ customer: 'ann', amount: 10 }, { customer: 'bo', amount: 30 }, { customer: 'ann', amount: 50 }, { customer: 'cy', amount: 5 }, { customer: 'cy', amount: 40 }, { customer: 'bo', amount: 60 }], ['ann', 'cy'])
  Output: 2
  Input:  loyalVipCount([], [])
  Output: 0
  ```

- **Explanation:** The six amounts add up to 195, so the average is 32.5. The big orders are ann's 50, cy's 40 and bo's 60. Ann and Cy are VIPs, so the answer is 2 (bo is not a VIP).
- **Hints:**
  - **Hint 1:** Which of the three values or lists could be prepared once, before the loop over the orders?
  - **Hint 2:** Compute the total (and the average) in a separate loop. Put the VIP names in a `Set`. Keep a second `Set` of the customers you have counted.
  - **Hint 3:** For each order: if `order.amount > average` and the VIP set has the customer, add the customer to the counted set. Return the size of the counted set.
- **Starter code:**

  ```js
  function loyalVipCount(orders, vipIds) {
    // TODO: count the different VIP customers who placed an order above the average
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write a brute-force solution first and keep it as the reference.
- [ ] I can add a step counter, say what one step is, and compare two versions by their counts.
- [ ] I can find the wasted work in a loop: repeated work, work after the answer is known, or a hidden loop.
- [ ] I can apply early exit, a Set or Map, a prefix-sum table, a sorted copy, two indexes and a cache.
- [ ] I can state the time and the auxiliary space of both versions and name the price of the optimization.
- [ ] I can check an optimized function against the brute force on every small input and print the smallest failing input.
- [ ] I can read input limits and the number of questions and decide whether an optimization is worth it.
- [ ] I can explain a case where the brute force wins.

## Solutions and Explanations

### Solution 01: Biggest Spread

The brute-force idea comes first: look at every pair.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of readings compared

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function biggestSpread(readings) {
  let best = 0;
  for (let first = 0; first < readings.length; first += 1) {
    for (let second = first + 1; second < readings.length; second += 1) {
      steps += 1;
      const gap = Math.abs(readings[first] - readings[second]);
      if (gap > best) {
        best = gap;
      }
    }
  }
  return best;
}

assert.deepEqual(measure(() => biggestSpread([4, 9, 1, 7])), { answer: 8, steps: 6 });
assert.equal(biggestSpread([5, 5, 5]), 0);
assert.equal(biggestSpread([3]), 0);
assert.equal(biggestSpread([]), 0); // edge case: no pair at all
assert.equal(biggestSpread([-5, 5]), 10); // additional test: negative readings
console.log('Solution 01: all tests passed (brute force)');
```

**Approach:** Two nested loops visit each pair of positions once (the inner index starts after the outer one). For every pair compute the absolute difference and keep the largest. It cannot miss the best pair, because it looks at all of them.

**Dry run:** `readings = [4, 9, 1, 7]`.

| first | second | gap | best after |
|---|---|---|---|
| 0 | 1 | 5 | 5 |
| 0 | 2 | 3 | 5 |
| 0 | 3 | 3 | 5 |
| 1 | 2 | 8 | 8 |
| 1 | 3 | 2 | 8 |
| 2 | 3 | 6 | 8 |

**Time complexity:** O(n²) for `n` readings: exactly n × (n - 1) / 2 pair checks (6 for four readings).

**Space complexity:** O(1) auxiliary: `best` and two indexes.

**Edge cases:** Zero or one reading has no pair, so the loops do nothing and the result stays 0. All-equal readings give 0.

**Additional test:** `biggestSpread([-5, 5])` is `10` (also asserted above).

#### Improved approach: only the extremes matter

For any two readings `a` and `b`, `|a - b|` can never be larger than `highest - lowest`, and the highest and lowest readings are themselves a pair. So the answer is simply `highest - lowest`, found in one pass.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair compared; fast: one reading compared

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function biggestSpreadBrute(readings) {
  let best = 0;
  for (let first = 0; first < readings.length; first += 1) {
    for (let second = first + 1; second < readings.length; second += 1) {
      steps += 1;
      const gap = Math.abs(readings[first] - readings[second]);
      if (gap > best) {
        best = gap;
      }
    }
  }
  return best;
}

function biggestSpreadFast(readings) {
  if (readings.length < 2) {
    return 0;
  }
  let lowest = readings[0];
  let highest = readings[0];
  for (let index = 1; index < readings.length; index += 1) {
    steps += 1;
    if (readings[index] < lowest) {
      lowest = readings[index];
    }
    if (readings[index] > highest) {
      highest = readings[index];
    }
  }
  return highest - lowest;
}

// Verification: both versions must agree on 200 repeatable small inputs.
const cases = [];
for (let seed = 0; seed < 200; seed += 1) {
  const list = [];
  for (let index = 0; index < seed % 6; index += 1) {
    list.push((seed * (index + 3) * 7) % 11 - 5); // small repeatable numbers from -5 to 5
  }
  cases.push(list);
}
for (const readings of cases) {
  assert.equal(biggestSpreadFast(readings), biggestSpreadBrute(readings));
}

const day = [];
for (let index = 0; index < 1000; index += 1) {
  day.push((index * 37) % 101);
}
assert.deepEqual(measure(() => biggestSpreadBrute(day)), { answer: 100, steps: 499500 });
assert.deepEqual(measure(() => biggestSpreadFast(day)), { answer: 100, steps: 999 });
assert.deepEqual(measure(() => biggestSpreadFast([4, 9, 1, 7])), { answer: 8, steps: 3 });
console.log('Solution 01: all tests passed (one pass)');
```

**Dry run of the improved approach:** `readings = [4, 9, 1, 7]`.

| index | reading | lowest | highest |
|---|---|---|---|
| start | | 4 | 4 |
| 1 | 9 | 4 | 9 |
| 2 | 1 | 1 | 9 |
| 3 | 7 | 1 | 9 |

The function returns `9 - 1 = 8` after 3 steps.

**Time complexity of the improved approach:** O(n): one pass, `n - 1` steps.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The fast version costs no extra memory, but it needs the insight above, and a wrong insight would be a silent bug, which is why the brute force stays in the file as the referee. For 1,000 readings the brute force takes 499,500 steps and the fast version 999. For 30 readings the brute force is still instant and perfectly acceptable.

### Solution 02: First Overdraft Day

The straightforward idea comes first: look at every day and remember the first negative one.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one balance examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function firstOverdraftDay(balances) {
  let firstFound = -1;
  for (let day = 0; day < balances.length; day += 1) {
    steps += 1;
    if (balances[day] < 0 && firstFound === -1) {
      firstFound = day;
    }
  }
  return firstFound;
}

assert.deepEqual(measure(() => firstOverdraftDay([100, 40, -20, 15, -60])), { answer: 2, steps: 5 });
assert.equal(firstOverdraftDay([5, 6, 7]), -1);
assert.equal(firstOverdraftDay([]), -1); // edge case
assert.equal(firstOverdraftDay([-1]), 0); // additional test: the very first day
console.log('Solution 02: all tests passed (full scan)');
```

**Approach:** Walk through all days. The variable `firstFound` stays `-1` until the first negative balance, then it keeps that day and ignores later negatives (the `firstFound === -1` check). The loop always reads every day.

**Dry run:** `balances = [100, 40, -20, 15, -60]`.

| day | balance | negative? | firstFound after |
|---|---|---|---|
| 0 | 100 | no | -1 |
| 1 | 40 | no | -1 |
| 2 | -20 | yes, and nothing found yet | 2 |
| 3 | 15 | no | 2 |
| 4 | -60 | yes, but already found | 2 |

**Time complexity:** O(n) for `n` days: always exactly `n` steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1` without a step. A negative balance on day 0 returns 0.

**Additional test:** `firstOverdraftDay([-1])` is `0` (also asserted above).

#### Improved approach: early exit

Once the first negative balance is found, nothing later can change the answer, so `return` immediately.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one balance examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function firstOverdraftDayBrute(balances) {
  let firstFound = -1;
  for (let day = 0; day < balances.length; day += 1) {
    steps += 1;
    if (balances[day] < 0 && firstFound === -1) {
      firstFound = day;
    }
  }
  return firstFound;
}

function firstOverdraftDayFast(balances) {
  for (let day = 0; day < balances.length; day += 1) {
    steps += 1;
    if (balances[day] < 0) {
      return day; // early exit: the answer is known
    }
  }
  return -1;
}

const cases = [];
for (let seed = 0; seed < 200; seed += 1) {
  const list = [];
  for (let index = 0; index < seed % 6; index += 1) {
    list.push((seed * (index + 3) * 7) % 11 - 5);
  }
  cases.push(list);
}
for (const balances of cases) {
  assert.equal(firstOverdraftDayFast(balances), firstOverdraftDayBrute(balances));
}

const early = [];
const never = [];
for (let day = 0; day < 1000; day += 1) {
  early.push(day === 3 ? -1 : 5);
  never.push(5);
}
assert.deepEqual(measure(() => firstOverdraftDayBrute(early)), { answer: 3, steps: 1000 });
assert.deepEqual(measure(() => firstOverdraftDayFast(early)), { answer: 3, steps: 4 });
assert.deepEqual(measure(() => firstOverdraftDayBrute(never)), { answer: -1, steps: 1000 });
assert.deepEqual(measure(() => firstOverdraftDayFast(never)), { answer: -1, steps: 1000 }); // worst case unchanged
console.log('Solution 02: all tests passed (early exit)');
```

**Dry run of the improved approach:** `balances = [100, 40, -20, 15, -60]`: day 0 (100, keep going), day 1 (40, keep going), day 2 (-20, return 2). Three steps instead of five.

**Time complexity of the improved approach:** O(n) in the worst case (no negative balance), but only `index + 1` steps when the first negative day is at `index`.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** Early exit costs nothing and makes the code shorter. It improves the best and the typical case (4 steps against 1,000 above) but not the worst case: when no balance is negative, both versions read all 1,000 days.

### Solution 03: Instrument the Duplicate Check

```js
const assert = require('node:assert/strict');

function repeatCheckWithSteps(names) {
  let steps = 0; // one step = one comparison of two names
  for (let first = 0; first < names.length; first += 1) {
    for (let second = first + 1; second < names.length; second += 1) {
      steps += 1;
      if (names[first] === names[second]) {
        return { hasRepeat: true, steps: steps };
      }
    }
  }
  return { hasRepeat: false, steps: steps };
}

assert.deepEqual(repeatCheckWithSteps(['ann', 'bo', 'ann']), { hasRepeat: true, steps: 2 });
assert.deepEqual(repeatCheckWithSteps(['ann', 'bo', 'cy']), { hasRepeat: false, steps: 3 });
assert.deepEqual(repeatCheckWithSteps([]), { hasRepeat: false, steps: 0 });
assert.deepEqual(repeatCheckWithSteps(['x']), { hasRepeat: false, steps: 0 }); // edge case: one name, no pair
assert.deepEqual(repeatCheckWithSteps(['a', 'a']), { hasRepeat: true, steps: 1 }); // additional test
console.log('Solution 03: all tests passed (pairs)');
```

**Approach:** The counter lives inside the function, starts at 0 and grows by one for every comparison, so it can be returned together with the answer. `return` inside the loops is the early exit; if both loops finish, there was no repeat and `steps` holds the full number of pairs.

**Dry run:** `names = ['ann', 'bo', 'ann']`.

| first | second | compared | equal? | steps after |
|---|---|---|---|---|
| 0 | 1 | ann, bo | no | 1 |
| 0 | 2 | ann, ann | yes, return | 2 |

**Time complexity:** O(n²) in the worst case (no repeat): n × (n - 1) / 2 comparisons for `n` names. The best case is 1 step.

**Space complexity:** O(1) auxiliary: one counter and two indexes.

**Edge cases:** An empty list or a single name has no pair, so the answer is `false` with 0 steps.

**Additional test:** `['a', 'a']` returns `{ hasRepeat: true, steps: 1 }` (also asserted above).

#### Improved approach: remember the names seen so far

A `Set` answers "have I seen this name before?" in about one step, so one loop is enough.

```js
const assert = require('node:assert/strict');

function repeatCheckBrute(names) {
  let steps = 0; // one comparison
  for (let first = 0; first < names.length; first += 1) {
    for (let second = first + 1; second < names.length; second += 1) {
      steps += 1;
      if (names[first] === names[second]) {
        return { hasRepeat: true, steps: steps };
      }
    }
  }
  return { hasRepeat: false, steps: steps };
}

function repeatCheckSet(names) {
  let steps = 0; // one look-up in the set
  const seen = new Set();
  for (const name of names) {
    steps += 1;
    if (seen.has(name)) {
      return { hasRepeat: true, steps: steps };
    }
    seen.add(name);
  }
  return { hasRepeat: false, steps: steps };
}

const cases = [];
for (let seed = 0; seed < 200; seed += 1) {
  const list = [];
  for (let index = 0; index < seed % 7; index += 1) {
    list.push('n' + ((seed * (index + 3) * 7) % 5));
  }
  cases.push(list);
}
for (const names of cases) {
  assert.equal(repeatCheckSet(names).hasRepeat, repeatCheckBrute(names).hasRepeat);
}

const distinct = [];
for (let index = 0; index < 1000; index += 1) {
  distinct.push('n' + index);
}
assert.deepEqual(repeatCheckBrute(distinct), { hasRepeat: false, steps: 499500 });
assert.deepEqual(repeatCheckSet(distinct), { hasRepeat: false, steps: 1000 });
assert.deepEqual(repeatCheckBrute(['ann', 'bo', 'ann']), { hasRepeat: true, steps: 2 });
assert.deepEqual(repeatCheckSet(['ann', 'bo', 'ann']), { hasRepeat: true, steps: 3 }); // brute wins here
console.log('Solution 03: all tests passed (set)');
```

**Dry run of the improved approach:** `names = ['ann', 'bo', 'ann']`: `ann` is not in the empty set, add it (1). `bo` is not in `{ann}`, add it (2). `ann` is in `{ann, bo}`, return true (3).

**Time complexity of the improved approach:** O(n) for `n` names on average (one set look-up and insert per name).

**Space complexity of the improved approach:** O(n) auxiliary for the set.

**Trade-offs:** The set version pays O(n) memory to turn about n² / 2 comparisons into n look-ups (499,500 against 1,000 above). On a short list with an early repeat the brute force does less work (2 steps against 3), so the set wins only when `n` is large or repeats are late or absent. Because the counter is returned with the answer, you can show both numbers for any input.

### Solution 04: Percent of the Best

The first draft: find the best score inside the loop.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison while looking for the best, or one division

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function percentOfBest(scores) {
  const percentages = [];
  for (const score of scores) {
    let best = scores[0];
    for (const other of scores) {
      steps += 1; // one comparison
      if (other > best) {
        best = other;
      }
    }
    steps += 1; // one division
    percentages.push(Math.round((100 * score) / best));
  }
  return percentages;
}

assert.deepEqual(measure(() => percentOfBest([50, 80, 100])), { answer: [50, 80, 100], steps: 12 });
assert.deepEqual(percentOfBest([1, 2, 4]), [25, 50, 100]);
assert.deepEqual(percentOfBest([]), []); // edge case
assert.deepEqual(percentOfBest([1, 3]), [33, 100]); // additional test: 33.33 rounds to 33
console.log('Solution 04: all tests passed (best inside the loop)');
```

**Approach:** For each student, scan the whole list for the highest score, then divide. The highest score is the same on every trip, so the same `n` comparisons are repeated `n` times.

**Dry run:** `scores = [50, 80, 100]`; the best is 100 on every trip.

| score | scan comparisons | best | percentage | steps so far |
|---|---|---|---|---|
| 50 | 3 | 100 | 50 | 4 |
| 80 | 3 | 100 | 80 | 8 |
| 100 | 3 | 100 | 100 | 12 |

**Time complexity:** O(n²) for `n` scores: n × (n + 1) steps.

**Space complexity:** O(1) auxiliary besides the output array.

**Edge cases:** An empty list never enters the loops, so `scores[0]` is never read and the result is `[]`. Rounding: 33.33 becomes 33.

**Additional test:** `percentOfBest([1, 3])` is `[33, 100]` (also asserted above).

#### Improved approach: find the best once

The best score does not depend on which student you are looking at, so find it before the loop that builds the answer. This is the simplest form of precomputation.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison while looking for the best, or one division

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function percentOfBestBrute(scores) {
  const percentages = [];
  for (const score of scores) {
    let best = scores[0];
    for (const other of scores) {
      steps += 1;
      if (other > best) {
        best = other;
      }
    }
    steps += 1;
    percentages.push(Math.round((100 * score) / best));
  }
  return percentages;
}

function percentOfBestFast(scores) {
  let best = scores[0];
  for (const score of scores) {
    steps += 1;
    if (score > best) {
      best = score;
    }
  }
  const percentages = [];
  for (const score of scores) {
    steps += 1;
    percentages.push(Math.round((100 * score) / best));
  }
  return percentages;
}

const cases = [[], [7], [1, 3], [50, 80, 100], [1, 2, 4], [3, 3, 3], [9, 1, 5, 9, 2]];
for (const scores of cases) {
  assert.deepEqual(percentOfBestFast(scores), percentOfBestBrute(scores));
}

const many = [];
for (let index = 0; index < 1000; index += 1) {
  many.push(1 + ((index * 37) % 100));
}
assert.equal(measure(() => percentOfBestBrute(many)).steps, 1001000);
assert.equal(measure(() => percentOfBestFast(many)).steps, 2000);
assert.deepEqual(measure(() => percentOfBestFast([50, 80, 100])), { answer: [50, 80, 100], steps: 6 });
console.log('Solution 04: all tests passed (best once)');
```

**Dry run of the improved approach:** `[50, 80, 100]`: pass 1 reads 50 (best 50), 80 (best 80), 100 (best 100): 3 steps. Pass 2 divides each score by 100: 3 steps. Total 6 steps against 12.

**Time complexity of the improved approach:** O(n): two passes, 2n steps.

**Space complexity of the improved approach:** O(1) auxiliary besides the output array.

**Trade-offs:** Almost free: one variable buys a drop from 1,001,000 to 2,000 steps for 1,000 scores. Moving a calculation out of a loop is valid only when it does not change from pass to pass. Here the best score depends only on the whole list, never on the current student.

### Solution 05: Spell-Check Queries

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison of a typed word with a dictionary word

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countUnknownWords(dictionary, words) {
  let unknown = 0;
  for (const word of words) {
    let found = false;
    for (const entry of dictionary) {
      steps += 1;
      if (entry === word) {
        found = true;
        break; // early exit: this word is known
      }
    }
    if (!found) {
      unknown += 1;
    }
  }
  return unknown;
}

const dictionary = ['apple', 'pear', 'plum'];
assert.deepEqual(measure(() => countUnknownWords(dictionary, ['apple', 'pea', 'plum', 'pea'])), { answer: 2, steps: 10 });
assert.equal(countUnknownWords([], ['a', 'b']), 2); // edge case: empty dictionary
assert.equal(countUnknownWords(['a'], []), 0); // edge case: nothing typed
assert.equal(countUnknownWords(['a', 'b'], ['b', 'b']), 0); // additional test: a known word repeated
console.log('Solution 05: all tests passed (scan)');
```

**Approach:** For each typed word, scan the dictionary from the start. A match stops the scan (early exit). If the scan ends without a match, the word is unknown.

**Dry run:** the example, `words = ['apple', 'pea', 'plum', 'pea']`.

| word | dictionary entries compared | found? | unknown after | steps so far |
|---|---|---|---|---|
| apple | apple | yes | 0 | 1 |
| pea | apple, pear, plum | no | 1 | 4 |
| plum | apple, pear, plum | yes | 1 | 7 |
| pea | apple, pear, plum | no | 2 | 10 |

**Time complexity:** O(d × w) for a dictionary of `d` words and `w` typed words (an unknown word costs `d` steps).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty dictionary: every word is unknown and costs 0 steps. No typed words: 0.

**Additional test:** `countUnknownWords(['a', 'b'], ['b', 'b'])` is `0` (also asserted above).

#### Improved approach: build a Set once

The dictionary never changes between questions, so build a set of its words once. Each question then costs about one step.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one set insert or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countUnknownWordsBrute(dictionary, words) {
  let unknown = 0;
  for (const word of words) {
    let found = false;
    for (const entry of dictionary) {
      steps += 1;
      if (entry === word) {
        found = true;
        break;
      }
    }
    if (!found) {
      unknown += 1;
    }
  }
  return unknown;
}

function countUnknownWordsFast(dictionary, words) {
  const known = new Set();
  for (const entry of dictionary) {
    steps += 1;
    known.add(entry);
  }
  let unknown = 0;
  for (const word of words) {
    steps += 1;
    if (!known.has(word)) {
      unknown += 1;
    }
  }
  return unknown;
}

const small = ['apple', 'pear', 'plum'];
const typed = [['apple', 'pea', 'plum', 'pea'], [], ['pear'], ['kiwi', 'kiwi'], ['plum', 'plum', 'apple']];
for (const words of typed) {
  assert.equal(countUnknownWordsFast(small, words), countUnknownWordsBrute(small, words));
}
assert.equal(countUnknownWordsFast([], ['a', 'b']), countUnknownWordsBrute([], ['a', 'b']));

const bigDictionary = [];
const unknownQueries = [];
for (let index = 0; index < 1000; index += 1) {
  bigDictionary.push('w' + index);
  unknownQueries.push('x' + index);
}
assert.deepEqual(measure(() => countUnknownWordsBrute(bigDictionary, unknownQueries)), { answer: 1000, steps: 1000000 });
assert.deepEqual(measure(() => countUnknownWordsFast(bigDictionary, unknownQueries)), { answer: 1000, steps: 2000 });
assert.deepEqual(measure(() => countUnknownWordsBrute(bigDictionary, ['w0'])), { answer: 0, steps: 1 });
assert.deepEqual(measure(() => countUnknownWordsFast(bigDictionary, ['w0'])), { answer: 0, steps: 1001 }); // one question: brute wins
console.log('Solution 05: all tests passed (set)');
```

**Dry run of the improved approach:** the set `{apple, pear, plum}` is built in 3 steps. Then `apple` (in the set), `pea` (not, unknown 1), `plum` (in), `pea` (not, unknown 2): 4 look-ups. Total 7 steps against 10.

**Time complexity of the improved approach:** O(d + w): `d` steps to build the set, then one look-up per typed word.

**Space complexity of the improved approach:** O(d) auxiliary for the set.

**Trade-offs:** The set costs memory proportional to the dictionary and a setup pass, and in return every question is about one step: 2,000 steps against 1,000,000 above. With a single question the setup is not repaid: finding `w0` takes 1 step by scanning and 1,001 steps with the set. Precomputation pays when many questions share the same data.

### Solution 06: Sum Every Range

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number added into a range total

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumEachRange(numbers, ranges) {
  const totals = [];
  for (const range of ranges) {
    let total = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1;
      total += numbers[index];
    }
    totals.push(total);
  }
  return totals;
}

assert.deepEqual(measure(() => sumEachRange([3, 1, 4, 1, 5], [[1, 3], [0, 0], [0, 4]])), { answer: [6, 3, 14], steps: 9 });
assert.deepEqual(sumEachRange([], []), []); // edge case: nothing to ask
assert.deepEqual(sumEachRange([7], [[0, 0]]), [7]);
assert.deepEqual(sumEachRange([5, 5], [[0, 1], [1, 1]]), [10, 5]); // additional test
console.log('Solution 06: all tests passed (re-adding)');
```

**Approach:** For each question add up its days with a loop. Every question starts from zero, even when it overlaps the previous one.

**Dry run:** `numbers = [3, 1, 4, 1, 5]`.

| range | numbers added | total | steps so far |
|---|---|---|---|
| [1, 3] | 1, 4, 1 | 6 | 3 |
| [0, 0] | 3 | 3 | 4 |
| [0, 4] | 3, 1, 4, 1, 5 | 14 | 9 |

**Time complexity:** O(n × q) in the worst case for `n` numbers and `q` questions (each question may cover all `n` numbers).

**Space complexity:** O(1) auxiliary (the answers array is output, `q` items).

**Edge cases:** No questions gives `[]`. A one-day range adds one number.

**Additional test:** `sumEachRange([5, 5], [[0, 1], [1, 1]])` is `[10, 5]` (also asserted above).

#### Improved approach: a prefix-sum table

Build once a table where `prefix[i]` is the total of the first `i` numbers. The total of a range is then one subtraction.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one addition, or one subtraction answering a question

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumEachRangeBrute(numbers, ranges) {
  const totals = [];
  for (const range of ranges) {
    let total = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1;
      total += numbers[index];
    }
    totals.push(total);
  }
  return totals;
}

function sumEachRangeFast(numbers, ranges) {
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1;
    prefix.push(prefix[index] + numbers[index]);
  }
  const totals = [];
  for (const range of ranges) {
    steps += 1;
    totals.push(prefix[range[1] + 1] - prefix[range[0]]);
  }
  return totals;
}

// Verification: every possible range of several small lists.
const lists = [[], [4], [3, 1, 4, 1, 5], [-2, 0, 7, -3], [9, 9, 9]];
for (const numbers of lists) {
  const everyRange = [];
  for (let from = 0; from < numbers.length; from += 1) {
    for (let to = from; to < numbers.length; to += 1) {
      everyRange.push([from, to]);
    }
  }
  assert.deepEqual(sumEachRangeFast(numbers, everyRange), sumEachRangeBrute(numbers, everyRange));
}

const days = [];
const questions = [];
for (let index = 0; index < 1000; index += 1) {
  days.push(index % 10);
  questions.push([0, 999]);
}
assert.deepEqual(measure(() => sumEachRangeBrute(days, questions)).steps, 1000000);
assert.deepEqual(measure(() => sumEachRangeFast(days, questions)).steps, 2000);
assert.deepEqual(measure(() => sumEachRangeFast([3, 1, 4, 1, 5], [[1, 3], [0, 0], [0, 4]])), { answer: [6, 3, 14], steps: 8 });
console.log('Solution 06: all tests passed (prefix sums)');
```

**Dry run of the improved approach:** building `prefix` for `[3, 1, 4, 1, 5]` gives `[0, 3, 4, 8, 9, 14]` (5 steps). Range `[1, 3]`: `prefix[4] - prefix[1] = 9 - 3 = 6`. Range `[0, 0]`: `prefix[1] - prefix[0] = 3`. Range `[0, 4]`: `prefix[5] - prefix[0] = 14`. Three more steps, 8 in total.

**Time complexity of the improved approach:** O(n + q): `n` additions to build the table, one subtraction per question.

**Space complexity of the improved approach:** O(n) auxiliary for the table of `n + 1` numbers.

**Trade-offs:** The table costs O(n) memory and a pass over the data, and it pays off when the questions are many (1,000,000 steps against 2,000 above). With a single question that covers the whole list the two versions cost about the same, and with data that changes between questions the table must be rebuilt (see Problem 49).

### Solution 07: Stop Once You Pass It

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function isOnSortedList(sortedNumbers, target) {
  for (const number of sortedNumbers) {
    steps += 1;
    if (number === target) {
      return true;
    }
  }
  return false;
}

assert.deepEqual(measure(() => isOnSortedList([2, 4, 6, 8], 6)), { answer: true, steps: 3 });
assert.deepEqual(measure(() => isOnSortedList([2, 4, 6, 8], 5)), { answer: false, steps: 4 });
assert.equal(isOnSortedList([], 1), false); // edge case
assert.equal(isOnSortedList([3, 3, 3], 3), true); // additional test: repeated values
console.log('Solution 07: all tests passed (full scan)');
```

**Approach:** The plain scan stops only on a match. For a missing target it reads every number, because it does not use the fact that the list is sorted.

**Dry run:** `isOnSortedList([2, 4, 6, 8], 5)`.

| number | equals 5? | steps so far |
|---|---|---|
| 2 | no | 1 |
| 4 | no | 2 |
| 6 | no | 3 |
| 8 | no | 4 |

The loop ends and the function returns `false` after reading everything.

**Time complexity:** O(n) for `n` numbers in the worst case (target missing or last).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `false`. A target equal to the first number takes 1 step.

**Additional test:** `isOnSortedList([3, 3, 3], 3)` is `true` (also asserted above).

#### Improved approach: also stop when a number is too big

In a sorted list, the first number larger than the target proves that every number after it is larger too.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function isOnSortedListBrute(sortedNumbers, target) {
  for (const number of sortedNumbers) {
    steps += 1;
    if (number === target) {
      return true;
    }
  }
  return false;
}

function isOnSortedListFast(sortedNumbers, target) {
  for (const number of sortedNumbers) {
    steps += 1;
    if (number === target) {
      return true;
    }
    if (number > target) {
      return false; // sorted order: nothing to the right can equal the target
    }
  }
  return false;
}

const evens = [];
for (let index = 1; index <= 1000; index += 1) {
  evens.push(index * 2);
}
for (const target of [-5, 2, 3, 1000, 1001, 2000, 2001, 3000]) {
  assert.equal(isOnSortedListFast(evens, target), isOnSortedListBrute(evens, target));
}
assert.deepEqual(measure(() => isOnSortedListBrute(evens, 3)), { answer: false, steps: 1000 });
assert.deepEqual(measure(() => isOnSortedListFast(evens, 3)), { answer: false, steps: 2 });
assert.deepEqual(measure(() => isOnSortedListBrute(evens, 3000)), { answer: false, steps: 1000 });
assert.deepEqual(measure(() => isOnSortedListFast(evens, 3000)), { answer: false, steps: 1000 }); // worst case unchanged
assert.deepEqual(measure(() => isOnSortedListFast([2, 4, 6, 8], 5)), { answer: false, steps: 3 });
console.log('Solution 07: all tests passed (stop when too big)');
```

**Dry run of the improved approach:** `isOnSortedList([2, 4, 6, 8], 5)`: 2 is not 5 and not above it; 4 likewise; 6 is above 5, so return `false`. Three steps instead of four.

**Time complexity of the improved approach:** O(n) worst case (the target is larger than every number), but only about as many steps as there are numbers smaller than the target.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The extra comparison per step costs nothing in memory and makes missing small targets cheap (2 steps against 1,000). The saving depends on where the target would sit: a target beyond the last number still reads everything. It also needs the precondition that the list is sorted. Phase 6 shows a much faster search for sorted data, binary search, which halves the range at each step.

### Solution 08: Who Gets Called Twice

```js
const assert = require('node:assert/strict');

function countCallsPerStair(stairs) {
  const counts = {};

  function ways(stair) {
    counts[stair] = (counts[stair] || 0) + 1; // one call with this argument
    if (stair <= 1) {
      return 1;
    }
    return ways(stair - 1) + ways(stair - 2);
  }

  ways(stairs);
  return counts;
}

assert.deepEqual(countCallsPerStair(4), { 0: 2, 1: 3, 2: 2, 3: 1, 4: 1 });
assert.deepEqual(countCallsPerStair(2), { 0: 1, 1: 1, 2: 1 });
assert.deepEqual(countCallsPerStair(0), { 0: 1 }); // edge case: base case only
assert.deepEqual(countCallsPerStair(3), { 0: 1, 1: 2, 2: 1, 3: 1 }); // additional test
console.log('Solution 08: all tests passed (plain recursion)');
```

**Approach:** The inner function `ways` is the plain recursion from the problem. Its first line adds 1 to a counter for the current argument, in an object `counts` that all calls share. `counts[stair] || 0` gives 0 the first time a key is seen (a missing key is `undefined`, which is falsy).

**Dry run:** `countCallsPerStair(4)`; calls happen in this order.

| call # | argument | counts after the call starts |
|---|---|---|
| 1 | 4 | 4:1 |
| 2 | 3 | 3:1 |
| 3 | 2 | 2:1 |
| 4 | 1 | 1:1 |
| 5 | 0 | 0:1 |
| 6 | 1 | 1:2 |
| 7 | 2 | 2:2 |
| 8 | 1 | 1:3 |
| 9 | 0 | 0:2 |

**Time complexity:** The number of calls grows by about 1.6 times per extra stair, which is exponential growth in `stairs` (21,891 calls for 20 stairs).

**Space complexity:** O(stairs) auxiliary for the recursion stack, plus an object with `stairs + 1` keys.

**Edge cases:** `stairs` 0 or 1 is just the base case: one call.

**Additional test:** `countCallsPerStair(3)` is `{ 0: 1, 1: 2, 2: 1, 3: 1 }` (also asserted above).

#### Improved approach: remember answers in a cache

If `ways(2)` was already computed, a second call for 2 can reuse the stored answer and make no further calls. Each argument from 2 up is then worked out once.

```js
const assert = require('node:assert/strict');

function waysPlain(stair) {
  if (stair <= 1) {
    return 1;
  }
  return waysPlain(stair - 1) + waysPlain(stair - 2);
}

function countCallsPerStairBrute(stairs) {
  const counts = {};

  function ways(stair) {
    counts[stair] = (counts[stair] || 0) + 1;
    if (stair <= 1) {
      return 1;
    }
    return ways(stair - 1) + ways(stair - 2);
  }

  ways(stairs);
  return counts;
}

// Returns the answer, how many calls were made, and how often each stair was really computed.
function waysCachedReport(stairs) {
  const cache = new Map();
  const computed = {};
  let calls = 0;

  function ways(stair) {
    calls += 1; // one call, including calls answered from the cache
    if (stair <= 1) {
      return 1;
    }
    if (cache.has(stair)) {
      return cache.get(stair);
    }
    computed[stair] = (computed[stair] || 0) + 1; // real work happens here
    const answer = ways(stair - 1) + ways(stair - 2);
    cache.set(stair, answer);
    return answer;
  }

  const answer = ways(stairs);
  return { answer: answer, calls: calls, computed: computed };
}

function totalOf(counts) {
  let total = 0;
  for (const stair in counts) {
    total += counts[stair];
  }
  return total;
}

for (let stairs = 0; stairs <= 15; stairs += 1) {
  const report = waysCachedReport(stairs);
  assert.equal(report.answer, waysPlain(stairs)); // same answer as the plain recursion
  for (const stair in report.computed) {
    assert.equal(report.computed[stair], 1); // every stair is computed at most once
  }
}
assert.equal(totalOf(countCallsPerStairBrute(4)), 9);
assert.equal(waysCachedReport(4).calls, 7);
assert.equal(totalOf(countCallsPerStairBrute(20)), 21891);
assert.equal(waysCachedReport(20).calls, 39);
assert.equal(countCallsPerStairBrute(20)[1], 6765);
console.log('Solution 08: all tests passed (cache)');
```

**Dry run of the improved approach:** `waysCachedReport(4)`: calls for 4, 3, 2 (which calls 1 and 0, then stores 2 → 2), then 1 for stair 3 (stores 3 → 3), then 2 again for stair 4: the cache answers, no recursion. Seven calls in total, and the calls with argument 2 beyond the first make no further calls.

**Time complexity of the improved approach:** O(n) for `n` stairs: about 2n - 1 calls (39 for 20 stairs).

**Space complexity of the improved approach:** O(n) auxiliary: the cache holds one entry per stair, and the recursion is up to `n` deep.

**Trade-offs:** The cache turns exponential growth into linear growth (39 calls against 21,891) and costs one stored answer per stair. The cache must be shared by all calls (here it is created once outside `ways`), and every stair's answer must depend only on the stair number, otherwise the stored answer could be wrong.

### Solution 09: Too Early to Give Up

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function arrayHasTarget(numbers, target) {
  let found = false;
  for (const number of numbers) {
    steps += 1;
    if (number === target) {
      found = true;
    }
  }
  return found;
}

assert.deepEqual(measure(() => arrayHasTarget([4, 7, 9], 7)), { answer: true, steps: 3 });
assert.equal(arrayHasTarget([4, 7, 9], 5), false);
assert.equal(arrayHasTarget([], 1), false); // edge case
assert.equal(arrayHasTarget([7, 7], 7), true); // additional test: found more than once
console.log('Solution 09: all tests passed (check everything)');
```

**Approach:** The straightforward version looks at every number and remembers in `found` whether it has seen the target. It is correct because it never decides anything before it has seen all the data. It just does not stop.

**Dry run:** `arrayHasTarget([4, 7, 9], 7)`.

| number | equals 7? | found after | steps so far |
|---|---|---|---|
| 4 | no | false | 1 |
| 7 | yes | true | 2 |
| 9 | no | true | 3 |

**Time complexity:** O(n) for `n` numbers: always exactly `n` steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `false`. The target in the first or last position is found either way.

**Additional test:** `arrayHasTarget([7, 7], 7)` is `true` (also asserted above).

#### Improved approach: stop at the first match

The buggy attempt returned `false` inside the loop. A non-match settles nothing, so only a **match** may end the loop early.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function arrayHasTargetBuggy(numbers, target) {
  for (const number of numbers) {
    if (number === target) {
      return true;
    }
    return false; // BUG: gives up after the first number
  }
  return false;
}

function arrayHasTargetBrute(numbers, target) {
  let found = false;
  for (const number of numbers) {
    steps += 1;
    if (number === target) {
      found = true;
    }
  }
  return found;
}

function arrayHasTargetFast(numbers, target) {
  for (const number of numbers) {
    steps += 1;
    if (number === target) {
      return true; // a match settles the question
    }
  }
  return false; // only after every number has been checked
}

// Verification: comparing with the brute force exposes the bug at once.
assert.equal(arrayHasTargetBuggy([4, 7, 9], 7), false);
assert.equal(arrayHasTargetBrute([4, 7, 9], 7), true);

const lists = [[], [1], [4, 7, 9], [7, 7], [5, 3, 5, 1]];
for (const numbers of lists) {
  for (let target = 0; target <= 9; target += 1) {
    assert.equal(arrayHasTargetFast(numbers, target), arrayHasTargetBrute(numbers, target));
  }
}
assert.deepEqual(measure(() => arrayHasTargetBrute([4, 7, 9], 7)), { answer: true, steps: 3 });
assert.deepEqual(measure(() => arrayHasTargetFast([4, 7, 9], 7)), { answer: true, steps: 2 });
assert.deepEqual(measure(() => arrayHasTargetFast([4, 7, 9], 5)), { answer: false, steps: 3 });
console.log('Solution 09: all tests passed (early exit)');
```

**Dry run of the improved approach:** `arrayHasTargetFast([4, 7, 9], 7)`: 4 is not 7, continue (step 1). 7 equals 7, return `true` (step 2). The 9 is never looked at.

**Time complexity of the improved approach:** O(n) in the worst case (target missing), and `position + 1` steps when the target is found at `position`.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** An early exit is free in memory and saves steps when the target is found early. It is also a classic source of bugs: it is only safe when the observation that triggers the exit settles the answer by itself. That is why you compare an optimized version with the brute force on several targets, including ones that are not in the first position, before trusting it.

### Solution 10: Runner-Up Score

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison made by the sort

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function runnerUpScore(scores) {
  const ordered = scores.slice().sort((a, b) => {
    steps += 1; // one comparison of two scores
    return b - a; // highest first
  });
  return ordered[1];
}

assert.equal(runnerUpScore([70, 95, 88, 95]), 95);
assert.equal(runnerUpScore([10, 20]), 10);
assert.equal(runnerUpScore([5, 5]), 5);
const original = [3, 9, 4];
assert.equal(runnerUpScore(original), 4); // additional test
assert.deepEqual(original, [3, 9, 4]); // the input was not changed
console.log('Solution 10: all tests passed (sort a copy)');
```

**Approach:** Sort a copy from highest to lowest, using the comparator `(a, b) => b - a` (a negative result means "`a` first"). Position 1 of the result is the runner-up. Copying with `slice()` leaves the caller's array alone.

**Dry run:** `scores = [70, 95, 88, 95]`.

| step | array |
|---|---|
| copy | 70, 95, 88, 95 |
| after sorting highest first | 95, 95, 88, 70 |
| read position 1 | 95 |

**Time complexity:** O(n log n) for `n` scores (the sort). The exact number of comparisons depends on the engine, so the test only compares sizes.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** Two scores: the runner-up is the smaller (or equal) one. Ties are separate items, so `[5, 5]` gives 5.

**Additional test:** `runnerUpScore([3, 9, 4])` is `4`, and the input stays `[3, 9, 4]` (also asserted above).

#### Improved approach: one pass, two variables

Only the best and the second best matter, so remember just those while reading the scores once.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison by the sort; fast: one score examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function runnerUpScoreBrute(scores) {
  const ordered = scores.slice().sort((a, b) => {
    steps += 1;
    return b - a;
  });
  return ordered[1];
}

function runnerUpScoreFast(scores) {
  let best = -Infinity;
  let second = -Infinity;
  for (const score of scores) {
    steps += 1;
    if (score > best) {
      second = best; // the old best becomes the runner-up
      best = score;
    } else if (score > second) {
      second = score;
    }
  }
  return second;
}

const cases = [[10, 20], [5, 5], [95, 95, 70], [70, 95, 88, 95], [-3, -1, -2], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 9, 2, 9, 2]];
for (const scores of cases) {
  assert.equal(runnerUpScoreFast(scores), runnerUpScoreBrute(scores));
}

const many = [];
for (let index = 0; index < 1000; index += 1) {
  many.push((index * 7919) % 1000);
}
const slow = measure(() => runnerUpScoreBrute(many));
const fast = measure(() => runnerUpScoreFast(many));
assert.equal(slow.answer, fast.answer);
assert.equal(fast.steps, 1000);
assert.ok(slow.steps > fast.steps); // sorting needs several comparisons per score
console.log('Solution 10: all tests passed (one pass)');
```

**Dry run of the improved approach:** `[70, 95, 88, 95]`.

| score | best | second |
|---|---|---|
| start | -Infinity | -Infinity |
| 70 | 70 | -Infinity |
| 95 | 95 | 70 |
| 88 | 95 | 88 |
| 95 | 95 | 95 |

The last 95 does not beat `best`, but it beats `second` (88), so it becomes the runner-up.

**Time complexity of the improved approach:** O(n): one step per score (1,000 above, against several thousand comparisons for the sort).

**Space complexity of the improved approach:** O(1) auxiliary: two variables, no copy.

**Trade-offs:** The one-pass version is faster and uses no extra memory, but it is specific to "the second best". Asking for the 10th best would need more variables and the sorted copy becomes the simpler answer. Keep the sorting version as the referee and when `n` is small.

### Solution 11: Birthday Clash

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of birthdays compared

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasSharedBirthday(birthdays) {
  for (let first = 0; first < birthdays.length; first += 1) {
    for (let second = first + 1; second < birthdays.length; second += 1) {
      steps += 1;
      if (birthdays[first] === birthdays[second]) {
        return true;
      }
    }
  }
  return false;
}

assert.deepEqual(measure(() => hasSharedBirthday([100, 200, 100])), { answer: true, steps: 2 });
assert.equal(hasSharedBirthday([1, 2, 3]), false);
assert.equal(hasSharedBirthday([]), false); // edge case
assert.equal(hasSharedBirthday([366, 366]), true); // additional test: the leap day
console.log('Solution 11: all tests passed (pairs)');
```

**Approach:** Compare every person with every person after them and stop at the first equal pair.

**Dry run:** `birthdays = [100, 200, 100]`.

| first | second | compared | equal? | steps so far |
|---|---|---|---|---|
| 0 | 1 | 100, 200 | no | 1 |
| 0 | 2 | 100, 100 | yes, return | 2 |

**Time complexity:** O(n²) for `n` people in the worst case (no shared day): n × (n - 1) / 2 comparisons, but at most 366 people can all differ.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or one person returns `false`. Day 366 is a valid day.

**Additional test:** `hasSharedBirthday([366, 366])` is `true` (also asserted above).

#### Improved approach: one yes/no slot per day

Days are numbers from 1 to 366, so the day itself can be the index into a table of 367 slots (slot 0 is unused). A slot says whether that day was already met.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair compared; fast: one table slot created or looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasSharedBirthdayBrute(birthdays) {
  for (let first = 0; first < birthdays.length; first += 1) {
    for (let second = first + 1; second < birthdays.length; second += 1) {
      steps += 1;
      if (birthdays[first] === birthdays[second]) {
        return true;
      }
    }
  }
  return false;
}

function hasSharedBirthdayFast(birthdays) {
  const taken = new Array(367).fill(false);
  steps += 367; // creating the table costs one step per slot
  for (const birthday of birthdays) {
    steps += 1;
    if (taken[birthday]) {
      return true;
    }
    taken[birthday] = true;
  }
  return false;
}

const cases = [[], [1], [1, 1], [100, 200, 100], [1, 2, 3], [366, 365, 366], [5, 4, 3, 2, 1], [7, 8, 9, 8]];
for (const birthdays of cases) {
  assert.equal(hasSharedBirthdayFast(birthdays), hasSharedBirthdayBrute(birthdays));
}

const allDays = [];
for (let day = 1; day <= 366; day += 1) {
  allDays.push(day);
}
assert.deepEqual(measure(() => hasSharedBirthdayBrute(allDays)), { answer: false, steps: 66795 });
assert.deepEqual(measure(() => hasSharedBirthdayFast(allDays)), { answer: false, steps: 733 });
assert.deepEqual(measure(() => hasSharedBirthdayBrute([100, 200, 100])), { answer: true, steps: 2 });
assert.deepEqual(measure(() => hasSharedBirthdayFast([100, 200, 100])), { answer: true, steps: 370 }); // brute wins on tiny input
console.log('Solution 11: all tests passed (table)');
```

**Dry run of the improved approach:** `[100, 200, 100]`: `taken` is all `false`. Day 100: not taken, mark `taken[100]`. Day 200: not taken, mark `taken[200]`. Day 100: `taken[100]` is `true`, return `true`.

**Time complexity of the improved approach:** O(n + 367), which is O(n) with a fixed setup: 367 steps to create the table, then one step per person (at most 367 persons are ever needed to find a repeat).

**Space complexity of the improved approach:** O(1) with respect to `n`: the table always has 367 slots, whatever the number of people.

**Trade-offs:** When the possible values are few and known (days of the year), a plain array indexed by the value is the cheapest "set": no hashing, always 367 slots. The setup cost is paid even for tiny inputs (370 steps against 2 above), and the trick fails if values can be arbitrary numbers. A `Set` has no such limit but uses memory proportional to the number of distinct values.

### Solution 12: Cumulative Scores Table

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one score compared with one limit

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countScoresAtMost(scores, limits) {
  const results = [];
  for (const limit of limits) {
    let count = 0;
    for (const score of scores) {
      steps += 1;
      if (score <= limit) {
        count += 1;
      }
    }
    results.push(count);
  }
  return results;
}

assert.deepEqual(measure(() => countScoresAtMost([50, 70, 70, 100], [49, 50, 70, 100])), { answer: [0, 1, 3, 4], steps: 16 });
assert.deepEqual(countScoresAtMost([], [5]), [0]); // edge case: no scores
assert.deepEqual(countScoresAtMost([10], []), []); // edge case: no questions
assert.deepEqual(countScoresAtMost([0, 100], [0, 99, 100]), [1, 1, 2]); // additional test: both ends
console.log('Solution 12: all tests passed (scan per limit)');
```

**Approach:** For each limit, scan all scores and count those that are at most the limit. Every question repeats a full scan of the same scores.

**Dry run:** `scores = [50, 70, 70, 100]`.

| limit | scores at most the limit | count | steps so far |
|---|---|---|---|
| 49 | none | 0 | 4 |
| 50 | 50 | 1 | 8 |
| 70 | 50, 70, 70 | 3 | 12 |
| 100 | all four | 4 | 16 |

**Time complexity:** O(n × q) for `n` scores and `q` limits.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No scores gives a zero for every limit. No limits gives `[]`. A limit of 100 counts everything.

**Additional test:** `countScoresAtMost([0, 100], [0, 99, 100])` is `[1, 1, 2]` (also asserted above).

#### Improved approach: a table of counts and running totals

There are only 101 possible scores. Tally how many students got each score, turn the tally into running totals, and answer every limit with one look-up.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one table slot created, tallied, accumulated or looked up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countScoresAtMostBrute(scores, limits) {
  const results = [];
  for (const limit of limits) {
    let count = 0;
    for (const score of scores) {
      steps += 1;
      if (score <= limit) {
        count += 1;
      }
    }
    results.push(count);
  }
  return results;
}

function countScoresAtMostFast(scores, limits) {
  const tally = new Array(101).fill(0);
  steps += 101; // creating the tally table
  for (const score of scores) {
    steps += 1;
    tally[score] += 1;
  }
  const atMost = []; // atMost[value] = how many scores are <= value
  let running = 0;
  for (let value = 0; value <= 100; value += 1) {
    steps += 1;
    running += tally[value];
    atMost.push(running);
  }
  const results = [];
  for (const limit of limits) {
    steps += 1;
    results.push(atMost[limit]);
  }
  return results;
}

const smallScores = [[], [0], [100], [50, 70, 70, 100], [0, 0, 100, 100, 50]];
const everyLimit = [];
for (let limit = 0; limit <= 100; limit += 1) {
  everyLimit.push(limit);
}
for (const scores of smallScores) {
  assert.deepEqual(countScoresAtMostFast(scores, everyLimit), countScoresAtMostBrute(scores, everyLimit));
}

const scores = [];
const limits = [];
for (let index = 0; index < 1000; index += 1) {
  scores.push((index * 37) % 101);
  limits.push((index * 11) % 101);
}
assert.equal(measure(() => countScoresAtMostBrute(scores, limits)).steps, 1000000);
assert.equal(measure(() => countScoresAtMostFast(scores, limits)).steps, 2202);
assert.deepEqual(measure(() => countScoresAtMostFast([50, 70, 70, 100], [49, 50, 70, 100])), { answer: [0, 1, 3, 4], steps: 210 });
console.log('Solution 12: all tests passed (cumulative table)');
```

**Dry run of the improved approach:** the tally for `[50, 70, 70, 100]` has 1 at slot 50, 2 at slot 70 and 1 at slot 100. Running totals: `atMost[49] = 0`, `atMost[50] = 1`, `atMost[70] = 3`, `atMost[100] = 4`. The four questions read exactly these slots: `[0, 1, 3, 4]`.

**Time complexity of the improved approach:** O(n + q + 101): creating the table, one tally per score, one accumulation per possible score, one look-up per question. The 101 is a constant.

**Space complexity of the improved approach:** O(1) with respect to `n` and `q`: two tables of 101 slots (the running table `atMost` grows to 101 items).

**Trade-offs:** The table works because the scores come from a small known range. For 1,000 scores and 1,000 questions it needs 2,202 steps against 1,000,000. With only a few questions the 202 steps of table building are not repaid (the example above takes 210 steps against 16). If the scores could be any number, the table would need a different shape (sorting, for example).

### Solution 13: One Pass or Two

```js
const assert = require('node:assert/strict');

function lowestAndHighestTwoPasses(numbers) {
  if (numbers.length === 0) {
    return { lowest: null, highest: null, reads: 0 };
  }
  let reads = 0; // one read = one number taken from the array by a loop
  let lowest = numbers[0];
  for (const number of numbers) {
    reads += 1;
    if (number < lowest) {
      lowest = number;
    }
  }
  let highest = numbers[0];
  for (const number of numbers) {
    reads += 1;
    if (number > highest) {
      highest = number;
    }
  }
  return { lowest: lowest, highest: highest, reads: reads };
}

assert.deepEqual(lowestAndHighestTwoPasses([4, 9, 1, 7]), { lowest: 1, highest: 9, reads: 8 });
assert.deepEqual(lowestAndHighestTwoPasses([]), { lowest: null, highest: null, reads: 0 });
assert.deepEqual(lowestAndHighestTwoPasses([6]), { lowest: 6, highest: 6, reads: 2 }); // edge case
assert.deepEqual(lowestAndHighestTwoPasses([-2, -8]), { lowest: -8, highest: -2, reads: 4 }); // additional test
console.log('Solution 13: all tests passed (two passes)');
```

**Approach:** The first loop finds the lowest number, the second loop finds the highest. Each loop reads every number.

**Dry run:** `numbers = [4, 9, 1, 7]`.

| pass | number read | lowest / highest after | reads so far |
|---|---|---|---|
| 1 | 4, 9, 1, 7 | lowest 4, 4, 1, 1 | 4 |
| 2 | 4, 9, 1, 7 | highest 4, 9, 9, 9 | 8 |

**Time complexity:** O(n) for `n` numbers: exactly 2n reads.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `null` values with 0 reads. One number is both the lowest and the highest.

**Additional test:** `lowestAndHighestTwoPasses([-2, -8])` is `{ lowest: -8, highest: -2, reads: 4 }` (also asserted above).

#### Improved approach: both in one loop

Both answers depend only on the numbers read so far, so one loop can update both variables.

```js
const assert = require('node:assert/strict');

function lowestAndHighestTwoPasses(numbers) {
  if (numbers.length === 0) {
    return { lowest: null, highest: null, reads: 0 };
  }
  let reads = 0;
  let lowest = numbers[0];
  for (const number of numbers) {
    reads += 1;
    if (number < lowest) {
      lowest = number;
    }
  }
  let highest = numbers[0];
  for (const number of numbers) {
    reads += 1;
    if (number > highest) {
      highest = number;
    }
  }
  return { lowest: lowest, highest: highest, reads: reads };
}

function lowestAndHighestOnePass(numbers) {
  if (numbers.length === 0) {
    return { lowest: null, highest: null, reads: 0 };
  }
  let reads = 0;
  let lowest = numbers[0];
  let highest = numbers[0];
  for (const number of numbers) {
    reads += 1;
    if (number < lowest) {
      lowest = number;
    }
    if (number > highest) {
      highest = number;
    }
  }
  return { lowest: lowest, highest: highest, reads: reads };
}

const cases = [[], [6], [4, 9, 1, 7], [-2, -8], [3, 3, 3], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]];
for (const numbers of cases) {
  const slow = lowestAndHighestTwoPasses(numbers);
  const fast = lowestAndHighestOnePass(numbers);
  assert.equal(fast.lowest, slow.lowest);
  assert.equal(fast.highest, slow.highest);
  assert.equal(fast.reads * 2, slow.reads); // exactly half the reads
}
assert.deepEqual(lowestAndHighestOnePass([4, 9, 1, 7]), { lowest: 1, highest: 9, reads: 4 });
assert.deepEqual(lowestAndHighestOnePass([]), { lowest: null, highest: null, reads: 0 });
console.log('Solution 13: all tests passed (one pass)');
```

**Dry run of the improved approach:** `[4, 9, 1, 7]`: read 4 (lowest 4, highest 4), read 9 (highest 9), read 1 (lowest 1), read 7 (no change). Four reads in total.

**Time complexity of the improved approach:** O(n): exactly n reads.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** Both versions are O(n), so Big O does not tell them apart, yet one does half the reads. Whether that matters depends on the situation: for 1,000 numbers nobody can feel the difference, and for hundreds of millions of numbers (or numbers read from a slow disk) halving the passes is worth it. Counting steps shows constant factors that Big O deliberately hides.

### Solution 14: Can Brute Force Do It

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison simulated

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

// Slow reference: simulate the pair loops, but stop as soon as the budget is exceeded.
function bruteForceFits(n, budget) {
  let checks = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      steps += 1;
      checks += 1;
      if (checks > budget) {
        return false;
      }
    }
  }
  return true;
}

assert.deepEqual(measure(() => bruteForceFits(1000, 1000000)), { answer: true, steps: 499500 });
assert.deepEqual(measure(() => bruteForceFits(2000, 1000000)), { answer: false, steps: 1000001 });
assert.equal(bruteForceFits(1, 0), true); // edge case: one item has no pair
assert.equal(bruteForceFits(2, 0), false); // edge case: one pair does not fit a budget of 0
assert.equal(bruteForceFits(1414, 1000000), true); // additional test: just inside the budget
assert.equal(bruteForceFits(1415, 1000000), false); // just outside
console.log('Solution 14: all tests passed (simulation)');
```

**Approach:** Run the nested loops of the duplicate check, counting each comparison in `checks`, and answer `false` the moment the count goes past the budget. It works, but it spends up to `budget` steps just to find out whether the real algorithm would be too slow.

**Dry run:** `bruteForceFits(4, 5)`.

| first | second | checks | over budget 5? |
|---|---|---|---|
| 0 | 1 | 1 | no |
| 0 | 2 | 2 | no |
| 0 | 3 | 3 | no |
| 1 | 2 | 4 | no |
| 1 | 3 | 5 | no |
| 2 | 3 | 6 | yes, return `false` |

**Time complexity:** O(min(n², budget)) steps, which can be a billion for a large budget.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n` of 0 or 1 has no pair, so the loops never run and the answer is `true`. A budget of 0 with two items is `false`.

**Additional test:** `bruteForceFits(1414, 1000000)` is `true` and `bruteForceFits(1415, 1000000)` is `false` (also asserted above).

#### Improved approach: count the pairs with arithmetic

The first item pairs with `n - 1` others, the second with `n - 2` others, and so on. The total is `n * (n - 1) / 2`, and one comparison with the budget finishes the job.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison simulated (brute) or one formula evaluation (fast)

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bruteForceFitsBrute(n, budget) {
  let checks = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      steps += 1;
      checks += 1;
      if (checks > budget) {
        return false;
      }
    }
  }
  return true;
}

function bruteForceFitsFast(n, budget) {
  steps += 1; // the whole decision is one formula
  return (n * (n - 1)) / 2 <= budget;
}

// Verification: every n up to 60 against budgets around the boundary (60 items need 1770 checks).
const budgets = [0, 1, 5, 6, 100, 1000, 1769, 1770, 1771];
for (let n = 0; n <= 60; n += 1) {
  for (const budget of budgets) {
    assert.equal(bruteForceFitsFast(n, budget), bruteForceFitsBrute(n, budget));
  }
}

assert.deepEqual(measure(() => bruteForceFitsBrute(1000, 1000000)), { answer: true, steps: 499500 });
assert.deepEqual(measure(() => bruteForceFitsFast(1000, 1000000)), { answer: true, steps: 1 });
assert.deepEqual(measure(() => bruteForceFitsFast(100000, 100000000)), { answer: false, steps: 1 });
assert.equal(bruteForceFitsFast(1000000, 1000000000000), true); // about 5e11 pairs, within a trillion
console.log('Solution 14: all tests passed (arithmetic)');
```

**Dry run of the improved approach:** `bruteForceFits(100000, 100000000)`: `100000 * 99999 / 2 = 4,999,950,000`, which is more than `100,000,000`, so the answer is `false` after one step.

**Time complexity of the improved approach:** O(1): a multiplication, a division and a comparison.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The formula answers instantly for any `n`, even when running the real algorithm would take hours. It is exact here because `n * (n - 1)` is below 2^53 for `n` up to a million. It only counts comparisons, so it says nothing about the real running time: a step costs different amounts on different machines, and the "100 million steps per second" figure used in this topic is only a rough planning budget.

### Solution 15: Which Version Wins

```js
const assert = require('node:assert/strict');

function fewerSteps(versionA, versionB, input) {
  const resultA = versionA(input);
  const resultB = versionB(input);
  if (resultA.answer !== resultB.answer) {
    throw new Error('answers differ');
  }
  if (resultA.steps < resultB.steps) {
    return 'A';
  }
  if (resultB.steps < resultA.steps) {
    return 'B';
  }
  return 'tie';
}

const tenSteps = () => ({ answer: 5, steps: 10 });
const sevenSteps = () => ({ answer: 5, steps: 7 });
assert.equal(fewerSteps(tenSteps, sevenSteps, 'x'), 'B');
assert.equal(fewerSteps(sevenSteps, tenSteps, 'x'), 'A');
assert.equal(fewerSteps(sevenSteps, sevenSteps, 'x'), 'tie');
const wrongButFast = () => ({ answer: 2, steps: 1 });
assert.throws(() => fewerSteps(sevenSteps, wrongButFast, 'x'), /answers differ/); // additional test
console.log('Solution 15: all tests passed (one input)');
```

**Approach:** Run both versions on the same input. If their answers differ, one of them is wrong, so throw an error instead of naming a winner. Otherwise the smaller `steps` wins.

**Dry run:** `fewerSteps(tenSteps, sevenSteps, 'x')`.

| action | value |
|---|---|
| resultA | `{ answer: 5, steps: 10 }` |
| resultB | `{ answer: 5, steps: 7 }` |
| answers equal? | yes, 5 and 5 |
| `10 < 7`? | no |
| `7 < 10`? | yes, return `'B'` |

**Time complexity:** The cost of running each version once, plus O(1) for the comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal steps give `'tie'`. Differing answers throw, even if one version is much faster.

**Additional test:** `fewerSteps(sevenSteps, wrongButFast, 'x')` throws `answers differ` (also asserted above).

#### Improved approach: compare over many inputs

One input can mislead: a version may win on some inputs and lose on others. Compare the totals over a mix of inputs and also report the per-input wins.

```js
const assert = require('node:assert/strict');

let steps = 0;

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasRepeatBrute(names) {
  for (let first = 0; first < names.length; first += 1) {
    for (let second = first + 1; second < names.length; second += 1) {
      steps += 1; // one comparison
      if (names[first] === names[second]) {
        return true;
      }
    }
  }
  return false;
}

function hasRepeatSet(names) {
  const seen = new Set();
  for (const name of names) {
    steps += 1; // one look-up
    if (seen.has(name)) {
      return true;
    }
    seen.add(name);
  }
  return false;
}

function fewerSteps(versionA, versionB, input) {
  const resultA = versionA(input);
  const resultB = versionB(input);
  if (resultA.answer !== resultB.answer) {
    throw new Error('answers differ');
  }
  if (resultA.steps < resultB.steps) {
    return 'A';
  }
  if (resultB.steps < resultA.steps) {
    return 'B';
  }
  return 'tie';
}

function fewerTotalSteps(versionA, versionB, inputs) {
  let totalA = 0;
  let totalB = 0;
  let winsA = 0;
  let winsB = 0;
  for (const input of inputs) {
    const verdict = fewerSteps(versionA, versionB, input); // also checks the answers agree
    if (verdict === 'A') {
      winsA += 1;
    } else if (verdict === 'B') {
      winsB += 1;
    }
    totalA += versionA(input).steps;
    totalB += versionB(input).steps;
  }
  let winner = 'tie';
  if (totalA < totalB) {
    winner = 'A';
  } else if (totalB < totalA) {
    winner = 'B';
  }
  return { winner: winner, totalA: totalA, totalB: totalB, winsA: winsA, winsB: winsB };
}

const brute = (names) => measure(() => hasRepeatBrute(names));
const hashed = (names) => measure(() => hasRepeatSet(names));

const distinct = [];
for (let index = 0; index < 200; index += 1) {
  distinct.push('n' + index);
}
assert.equal(fewerSteps(brute, hashed, ['a', 'a', 'b']), 'A'); // one input says: brute force wins
assert.equal(fewerSteps(brute, hashed, distinct), 'B'); // another says: the set wins

const mix = [['a', 'a', 'b'], ['a', 'b', 'c', 'a'], distinct];
assert.deepEqual(fewerTotalSteps(brute, hashed, mix), { winner: 'B', totalA: 19904, totalB: 206, winsA: 2, winsB: 1 });
assert.throws(() => fewerTotalSteps(brute, () => ({ answer: false, steps: 1 }), mix), /answers differ/);
console.log('Solution 15: all tests passed (many inputs)');
```

**Dry run of the improved approach:** for the first input `['a', 'a', 'b']` the brute force needs 1 step and the set 2, so A wins. For `['a', 'b', 'c', 'a']` it needs 3 against 4, so A wins again. For 200 distinct names the brute force needs 19,900 and the set 200, so B wins. Totals: 1 + 3 + 19,900 = 19,904 against 2 + 4 + 200 = 206.

**Time complexity of the improved approach:** The sum of the costs of running both versions on each of the `k` inputs (each version is run twice per input here, once for the verdict and once for the total).

**Space complexity of the improved approach:** O(1) auxiliary besides the report.

**Trade-offs:** Brute force wins two of three inputs but loses the total by a wide margin, so the winner depends on which inputs you try. Choose inputs that resemble real use, and look at best, typical and worst cases separately. The answer check matters more than the step counts: a version that is fast and wrong must never be declared the winner.

### Solution 16: Off by One in the Prefix

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number added while answering a question

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

// The straightforward version: no table, every question adds its numbers again.
function makeRangeTotal(numbers) {
  return function (from, to) {
    let total = 0;
    for (let index = from; index <= to; index += 1) {
      steps += 1;
      total += numbers[index];
    }
    return total;
  };
}

const rangeTotal = makeRangeTotal([3, 1, 4, 1, 5]);
assert.equal(rangeTotal(1, 3), 6);
assert.equal(rangeTotal(0, 0), 3);
assert.equal(rangeTotal(0, 4), 14);
assert.equal(makeRangeTotal([9])(0, 0), 9); // edge case: one number
assert.equal(measure(() => rangeTotal(1, 3)).steps, 3); // additional test: three numbers added
console.log('Solution 16: all tests passed (loop)');
```

**Approach:** Return a function that closes over `numbers` and adds up positions `from` to `to` with a loop. It is slow for many questions but easy to trust, which makes it the referee for the prefix version.

**Dry run:** `rangeTotal(1, 3)` with `numbers = [3, 1, 4, 1, 5]`.

| index | numbers[index] | total after |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 4 | 5 |
| 3 | 1 | 6 |

**Time complexity:** O(to - from + 1) per question, so O(n) in the worst case for `n` numbers.

**Space complexity:** O(1) auxiliary per question.

**Edge cases:** `from` equal to `to` adds a single number.

**Additional test:** `rangeTotal(1, 3)` takes 3 steps (also asserted above).

#### Improved approach: the prefix table with the right formula

`prefix[i]` is the total of the first `i` numbers. The numbers at `from` to `to` are the first `to + 1` numbers without the first `from` numbers.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one addition per question; fast: one addition building the table or one subtraction

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function makeRangeTotalBrute(numbers) {
  return function (from, to) {
    let total = 0;
    for (let index = from; index <= to; index += 1) {
      steps += 1;
      total += numbers[index];
    }
    return total;
  };
}

function makeRangeTotalFast(numbers) {
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1;
    prefix.push(prefix[index] + numbers[index]);
  }
  return function (from, to) {
    steps += 1;
    return prefix[to + 1] - prefix[from];
  };
}

function makeRangeTotalBuggy(numbers) {
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  return function (from, to) {
    return prefix[to] - prefix[from]; // BUG: leaves out numbers[to]
  };
}

// Verification: every range of several small lists.
const lists = [[7], [3, 1, 4, 1, 5], [-2, 0, 7, -3], [2, 2, 2, 2]];
for (const numbers of lists) {
  const slow = makeRangeTotalBrute(numbers);
  const fast = makeRangeTotalFast(numbers);
  const bugged = makeRangeTotalBuggy(numbers);
  for (let from = 0; from < numbers.length; from += 1) {
    for (let to = from; to < numbers.length; to += 1) {
      assert.equal(fast(from, to), slow(from, to));
      if (numbers[to] !== 0) {
        assert.notEqual(bugged(from, to), slow(from, to)); // the bug shows on every range that ends on a non-zero number
      }
    }
  }
}

const days = [];
for (let index = 0; index < 1000; index += 1) {
  days.push(index % 10);
}
const slowSteps = measure(() => {
  const rangeTotal = makeRangeTotalBrute(days);
  for (let question = 0; question < 1000; question += 1) {
    rangeTotal(0, 999);
  }
}).steps;
const fastSteps = measure(() => {
  const rangeTotal = makeRangeTotalFast(days);
  for (let question = 0; question < 1000; question += 1) {
    rangeTotal(0, 999);
  }
}).steps;
assert.equal(slowSteps, 1000000);
assert.equal(fastSteps, 2000);
console.log('Solution 16: all tests passed (prefix table)');
```

**Dry run of the improved approach:** `makeRangeTotalFast([3, 1, 4, 1, 5])` builds `prefix = [0, 3, 4, 8, 9, 14]`. Then `rangeTotal(1, 3)` is `prefix[4] - prefix[1] = 9 - 3 = 6`. The buggy version computes `prefix[3] - prefix[1] = 8 - 3 = 5`.

**Time complexity of the improved approach:** O(n) to build the table, then O(1) per question.

**Space complexity of the improved approach:** O(n) auxiliary for the table.

**Trade-offs:** 1,000 questions over 1,000 numbers cost 1,000,000 steps with the loop and 2,000 with the table. The price is O(n) memory and the chance of an off-by-one error, which is why the loop version stays in the file as the referee: comparing the two on every range of a few small lists exposes the buggy formula at once.

### Solution 17: Stairs With a Memory

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of the function

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function waysPlain(stairs) {
  steps += 1;
  if (stairs <= 1) {
    return 1;
  }
  return waysPlain(stairs - 1) + waysPlain(stairs - 2);
}

assert.deepEqual(measure(() => waysPlain(4)), { answer: 5, steps: 9 });
assert.deepEqual(measure(() => waysPlain(1)), { answer: 1, steps: 1 });
assert.deepEqual(measure(() => waysPlain(0)), { answer: 1, steps: 1 }); // edge case: one way, doing nothing
assert.deepEqual(measure(() => waysPlain(20)), { answer: 10946, steps: 21891 }); // additional test
console.log('Solution 17: all tests passed (plain recursion)');
```

**Approach:** The given recursion follows the definition. It is correct, and the call counter shows its cost: 9 calls for 4 stairs, 21,891 for 20, and about 40 billion for 50.

**Dry run:** `waysPlain(4)`; the calls happen in this order.

| call # | argument | result |
|---|---|---|
| 1 | 4 | needs 3 and 2 |
| 2 | 3 | needs 2 and 1 |
| 3 | 2 | needs 1 and 0 |
| 4 | 1 | 1 |
| 5 | 0 | 1 |
| 6 | 1 | 1 |
| 7 | 2 | needs 1 and 0 again |
| 8 | 1 | 1 |
| 9 | 0 | 1 |

**Time complexity:** Exponential in `stairs`: the number of calls grows by about 1.6 times per extra stair.

**Space complexity:** O(stairs) auxiliary for the recursion stack.

**Edge cases:** 0 and 1 stairs are base cases with 1 way each.

**Additional test:** 20 stairs make 21,891 calls and return 10,946 (also asserted above).

#### Improved approach: a cache shared by all the calls

Before computing a stair, look in the cache. After computing it, store it. A `Map` created once per top-level call is shared by the recursion through an inner function.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of the function

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function waysPlain(stairs) {
  steps += 1;
  if (stairs <= 1) {
    return 1;
  }
  return waysPlain(stairs - 1) + waysPlain(stairs - 2);
}

function waysWithMemory(stairs) {
  const cache = new Map();

  function ways(stair) {
    steps += 1; // one call, including the calls the cache answers
    if (stair <= 1) {
      return 1;
    }
    if (cache.has(stair)) {
      return cache.get(stair);
    }
    const answer = ways(stair - 1) + ways(stair - 2);
    cache.set(stair, answer);
    return answer;
  }

  return ways(stairs);
}

for (let stairs = 0; stairs <= 20; stairs += 1) {
  assert.equal(waysWithMemory(stairs), waysPlain(stairs));
}
assert.deepEqual(measure(() => waysPlain(20)), { answer: 10946, steps: 21891 });
assert.deepEqual(measure(() => waysWithMemory(20)), { answer: 10946, steps: 39 });
assert.deepEqual(measure(() => waysWithMemory(4)), { answer: 5, steps: 7 });
assert.deepEqual(measure(() => waysWithMemory(50)), { answer: 20365011074, steps: 99 });
assert.equal(waysWithMemory(60), 2504730781961);
console.log('Solution 17: all tests passed (cache)');
```

**Dry run of the improved approach:** `waysWithMemory(4)`: calls for 4, 3, 2, 1, 0 (the cache stores 2 → 2 on the way back), then 1 for stair 3 (stores 3 → 3), then 2 for stair 4, which the cache answers at once (stores 4 → 5). Seven calls, not nine.

**Time complexity of the improved approach:** O(n) for `n` stairs: each stair from 2 up is worked out once, about 2n - 1 calls (99 for 50 stairs).

**Space complexity of the improved approach:** O(n) auxiliary: the cache has up to `n - 1` entries and the recursion is `n` deep.

**Trade-offs:** The cache turns 40 billion calls into 99, and costs one stored number per stair. It is only valid because `ways(stair)` depends on nothing but `stair`, and because the cache is created once and shared. A new `Map` inside each recursive call would help nothing.

### Solution 18: First Pair That Fits

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function firstPairInList(numbers, target) {
  let found = null;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      steps += 1;
      if (found === null && numbers[first] + numbers[second] === target) {
        found = [first, second];
      }
    }
  }
  return found;
}

assert.deepEqual(measure(() => firstPairInList([2, 7, 4, 5, 6], 9)), { answer: [0, 1], steps: 10 });
assert.deepEqual(firstPairInList([4, 5, 4], 8), [0, 2]);
assert.equal(firstPairInList([1, 2, 3], 10), null);
assert.equal(firstPairInList([], 0), null); // edge case: no pair at all
assert.deepEqual(firstPairInList([3, 3, 3], 6), [0, 1]); // additional test: the first of several matches
console.log('Solution 18: all tests passed (all pairs)');
```

**Approach:** Visit every pair in order and store the first match in `found`; later matches are ignored because `found` is no longer `null`. The loops always run to the end.

**Dry run:** `numbers = [4, 5, 4]`, `target = 8`.

| first | second | sum | action | steps so far |
|---|---|---|---|---|
| 0 | 1 | 9 | no match | 1 |
| 0 | 2 | 8 | match, `found = [0, 2]` | 2 |
| 1 | 2 | 9 | ignored | 3 |

**Time complexity:** O(n²) for `n` numbers: always n × (n - 1) / 2 steps.

**Space complexity:** O(1) auxiliary besides the returned pair.

**Edge cases:** Fewer than two numbers gives `null` with no steps. Several matches: the first in loop order is returned.

**Additional test:** `firstPairInList([3, 3, 3], 6)` is `[0, 1]` (also asserted above).

#### Improved approach: return from inside the loops

A `return` ends the function, however deep in the loops it is. No later pair can change the answer.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function firstPairBrute(numbers, target) {
  let found = null;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      steps += 1;
      if (found === null && numbers[first] + numbers[second] === target) {
        found = [first, second];
      }
    }
  }
  return found;
}

function firstPairFast(numbers, target) {
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      steps += 1;
      if (numbers[first] + numbers[second] === target) {
        return [first, second]; // leaves both loops at once
      }
    }
  }
  return null;
}

const lists = [[], [5], [2, 7, 4, 5, 6], [4, 5, 4], [1, 2, 3], [3, 3, 3], [0, 0, 0, 0]];
for (const numbers of lists) {
  for (let target = 0; target <= 12; target += 1) {
    assert.deepEqual(firstPairFast(numbers, target), firstPairBrute(numbers, target));
  }
}

const ascending = [];
for (let value = 1; value <= 1000; value += 1) {
  ascending.push(value);
}
assert.deepEqual(measure(() => firstPairBrute(ascending, 3)), { answer: [0, 1], steps: 499500 });
assert.deepEqual(measure(() => firstPairFast(ascending, 3)), { answer: [0, 1], steps: 1 });
assert.deepEqual(measure(() => firstPairFast(ascending, 1999)), { answer: [998, 999], steps: 499500 }); // worst case
assert.deepEqual(measure(() => firstPairFast(ascending, 5000)), { answer: null, steps: 499500 });
console.log('Solution 18: all tests passed (early return)');
```

**Dry run of the improved approach:** `firstPairFast([4, 5, 4], 8)`: pair (0, 1) sums to 9, no. Pair (0, 2) sums to 8, return `[0, 2]`. Two steps instead of three; the pair (1, 2) is never looked at.

**Time complexity of the improved approach:** O(n²) in the worst case (no match, or a match at the very end), but only as many steps as the pairs before the first match.

**Space complexity of the improved approach:** O(1) auxiliary besides the returned pair.

**Trade-offs:** No memory cost, and a match near the start is found in one step instead of 499,500. When no match exists both versions need all pairs, so the worst case is unchanged. To improve the worst case you need a different idea (a `Set` of complements, Problem 21).

### Solution 19: Cheap Check First

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one digit read by the checksum

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function checksumIsValid(code) {
  let total = 0;
  for (const character of code) {
    steps += 1;
    total += Number(character);
  }
  return total % 7 === 0;
}

// The expensive checksum runs for every code, even for codes of the wrong length.
function countValidCodes(codes) {
  let count = 0;
  for (const code of codes) {
    if (checksumIsValid(code) && code.length === 6) {
      count += 1;
    }
  }
  return count;
}

const sample = ['123456', '12345', '111111', '7000000', '700000'];
assert.deepEqual(measure(() => countValidCodes(sample)), { answer: 2, steps: 30 });
assert.equal(countValidCodes([]), 0); // edge case
assert.equal(countValidCodes(['7000000']), 0); // the checksum passes, the length does not
assert.equal(countValidCodes(['700000', '700000']), 2); // additional test: repeated codes count each time
console.log('Solution 19: all tests passed (expensive test first)');
```

**Approach:** Test the checksum first and the length second. The answer is right, but a 7-character code still pays for its whole checksum before the length check throws it out.

**Dry run:** the sample list.

| code | checksum digits read | checksum ok? | length 6? | count after | steps so far |
|---|---|---|---|---|---|
| 123456 | 6 | yes (21) | yes | 1 | 6 |
| 12345 | 5 | no (15) | no | 1 | 11 |
| 111111 | 6 | no (6) | yes | 1 | 17 |
| 7000000 | 7 | yes (7) | no | 1 | 24 |
| 700000 | 6 | yes (7) | yes | 2 | 30 |

**Time complexity:** O(total number of digits in all codes): every digit of every code is read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No codes gives 0. A code with a valid checksum but the wrong length is invalid.

**Additional test:** `countValidCodes(['700000', '700000'])` is `2` (also asserted above).

#### Improved approach: test the cheap rule first

`a && b` does not evaluate `b` when `a` is false. Put the cheap test that fails often on the left, and the expensive checksum runs only for codes that already have 6 characters.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one digit read by the checksum

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function checksumIsValid(code) {
  let total = 0;
  for (const character of code) {
    steps += 1;
    total += Number(character);
  }
  return total % 7 === 0;
}

function countValidCodesBrute(codes) {
  let count = 0;
  for (const code of codes) {
    if (checksumIsValid(code) && code.length === 6) {
      count += 1;
    }
  }
  return count;
}

function countValidCodesFast(codes) {
  let count = 0;
  for (const code of codes) {
    if (code.length === 6 && checksumIsValid(code)) {
      count += 1;
    }
  }
  return count;
}

const generated = [];
for (let seed = 0; seed < 500; seed += 1) {
  generated.push(String(seed * 7919)); // codes of many different lengths
}
assert.equal(countValidCodesFast(generated), countValidCodesBrute(generated));

const sample = ['123456', '12345', '111111', '7000000', '700000'];
assert.deepEqual(measure(() => countValidCodesBrute(sample)), { answer: 2, steps: 30 });
assert.deepEqual(measure(() => countValidCodesFast(sample)), { answer: 2, steps: 18 });

const wrongLength = [];
for (let index = 0; index < 1000; index += 1) {
  wrongLength.push('12345678');
}
assert.deepEqual(measure(() => countValidCodesBrute(wrongLength)), { answer: 0, steps: 8000 });
assert.deepEqual(measure(() => countValidCodesFast(wrongLength)), { answer: 0, steps: 0 });
assert.deepEqual(measure(() => countValidCodesFast(['700000'])), { answer: 1, steps: 6 }); // all codes valid: no saving
console.log('Solution 19: all tests passed (cheap test first)');
```

**Dry run of the improved approach:** the sample list. `123456` has length 6, so the checksum runs (6 reads). `12345` and `7000000` fail the length test and cost nothing. `111111` and `700000` have length 6, so their checksums run (6 reads each). Total 18 reads against 30.

**Time complexity of the improved approach:** O(digits of the codes that pass the length test), at most the same as before.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** Reordering is free and cannot change the answer, as long as both tests are pure (they change nothing and print nothing). It saves a lot when the cheap test rejects many inputs (8,000 reads down to 0 above) and nothing when it rejects none (a list of valid codes costs the same in both orders). Order tests by cost, and when costs are equal, put the one most likely to fail first.

### Solution 20: Bit Count Table

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one halving of a number

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function totalOnes(bytes) {
  let ones = 0;
  for (const byte of bytes) {
    let value = byte;
    while (value > 0) {
      steps += 1;
      ones += value % 2; // the last binary digit
      value = Math.floor(value / 2); // drop the last binary digit
    }
  }
  return ones;
}

assert.deepEqual(measure(() => totalOnes([5, 255, 0])), { answer: 10, steps: 11 });
assert.equal(totalOnes([1, 2, 4]), 3);
assert.equal(totalOnes([]), 0); // edge case
assert.equal(totalOnes([254]), 7); // additional test: 11111110
console.log('Solution 20: all tests passed (loop per number)');
```

**Approach:** For each number, repeatedly read the last binary digit (`value % 2`) and drop it (`Math.floor(value / 2)`) until nothing is left. It repeats the same small computation for every occurrence of a number.

**Dry run:** `bytes = [5, 255, 0]`.

| byte | binary | halvings (steps) | bits added | ones so far |
|---|---|---|---|---|
| 5 | 101 | 3 | 2 | 2 |
| 255 | 11111111 | 8 | 8 | 10 |
| 0 | 0 | 0 | 0 | 10 |

**Time complexity:** O(n × b) for `n` numbers of at most `b` bits (here `b` is 8), so at most 8n steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero adds nothing and takes no step. An empty array returns 0.

**Additional test:** `totalOnes([254])` is `7` (also asserted above).

#### Improved approach: a table built from earlier entries

The bits of `v` are the bits of `Math.floor(v / 2)` plus the last digit `v % 2`. Build the table for 0 to 255 once, in increasing order, so that every entry uses an entry that already exists.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one halving; fast: one table entry built or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function totalOnesBrute(bytes) {
  let ones = 0;
  for (const byte of bytes) {
    let value = byte;
    while (value > 0) {
      steps += 1;
      ones += value % 2;
      value = Math.floor(value / 2);
    }
  }
  return ones;
}

function totalOnesFast(bytes) {
  const table = [0]; // table[v] = number of 1 bits of v
  for (let value = 1; value <= 255; value += 1) {
    steps += 1;
    table.push(table[Math.floor(value / 2)] + (value % 2));
  }
  let ones = 0;
  for (const byte of bytes) {
    steps += 1;
    ones += table[byte];
  }
  return ones;
}

// Verification: every possible single number, then some mixed lists.
for (let value = 0; value <= 255; value += 1) {
  assert.equal(totalOnesFast([value]), totalOnesBrute([value]));
}
assert.equal(totalOnesFast([1, 2, 4, 255, 0, 7]), totalOnesBrute([1, 2, 4, 255, 0, 7]));

const manyBytes = [];
for (let index = 0; index < 1000; index += 1) {
  manyBytes.push(255);
}
assert.deepEqual(measure(() => totalOnesBrute(manyBytes)), { answer: 8000, steps: 8000 });
assert.deepEqual(measure(() => totalOnesFast(manyBytes)), { answer: 8000, steps: 1255 });
assert.deepEqual(measure(() => totalOnesBrute([5, 255, 0])), { answer: 10, steps: 11 });
assert.deepEqual(measure(() => totalOnesFast([5, 255, 0])), { answer: 10, steps: 258 }); // table not repaid on 3 numbers
console.log('Solution 20: all tests passed (table)');
```

**Dry run of the improved approach:** `table[1] = table[0] + 1 = 1`, `table[2] = table[1] + 0 = 1`, `table[3] = table[1] + 1 = 2`, `table[4] = table[2] + 0 = 1`, `table[5] = table[2] + 1 = 2`. Then `5` reads `table[5] = 2`, `255` reads `table[255] = 8` and `0` reads `table[0] = 0`: 10.

**Time complexity of the improved approach:** O(256 + n), which is O(n) with a constant setup of 255 steps.

**Space complexity of the improved approach:** O(1) with respect to `n`: a table of 256 numbers.

**Trade-offs:** A fixed table costs 255 steps up front and removes the per-number loop (8,000 steps down to 1,255 for 1,000 numbers). For three numbers it loses (258 steps against 11). The gain here is a modest factor of about 8, because the brute force was only O(8n) to begin with. Tables pay off best when the domain is small and the per-item work is large.

### Solution 21: Spend It on Two Gifts

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of prices added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function canSpendExactly(prices, budget) {
  for (let first = 0; first < prices.length; first += 1) {
    for (let second = first + 1; second < prices.length; second += 1) {
      steps += 1;
      if (prices[first] + prices[second] === budget) {
        return true;
      }
    }
  }
  return false;
}

assert.deepEqual(measure(() => canSpendExactly([3, 9, 4, 12], 13)), { answer: true, steps: 4 });
assert.equal(canSpendExactly([5], 10), false); // one item cannot be bought twice
assert.equal(canSpendExactly([5, 5], 10), true); // two items with the same price are two items
assert.equal(canSpendExactly([], 0), false); // edge case
assert.equal(canSpendExactly([3, 9, 4], 20), false); // additional test: no pair
console.log('Solution 21: all tests passed (pairs)');
```

**Approach:** Try every pair of positions (the inner index starts after the outer one, so no item pairs with itself) and stop at the first pair that adds up to the budget.

**Dry run:** `prices = [3, 9, 4, 12]`, `budget = 13`.

| first | second | sum | steps so far |
|---|---|---|---|
| 0 | 1 | 12 | 1 |
| 0 | 2 | 7 | 2 |
| 0 | 3 | 15 | 3 |
| 1 | 2 | 13, return `true` | 4 |

**Time complexity:** O(n²) for `n` prices in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one price: no pair. A price equal to the budget cannot pair with itself.

**Additional test:** `canSpendExactly([3, 9, 4], 20)` is `false` (also asserted above).

#### Improved approach: look up the partner in a Set

If a price `p` and an earlier price `budget - p` exist, the pair works. A set of the earlier prices answers that question in about one step. Checking before adding means a price can never pair with itself.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair added; fast: one price looked up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function canSpendExactlyBrute(prices, budget) {
  for (let first = 0; first < prices.length; first += 1) {
    for (let second = first + 1; second < prices.length; second += 1) {
      steps += 1;
      if (prices[first] + prices[second] === budget) {
        return true;
      }
    }
  }
  return false;
}

function canSpendExactlyFast(prices, budget) {
  const seen = new Set();
  for (const price of prices) {
    steps += 1;
    if (seen.has(budget - price)) {
      return true;
    }
    seen.add(price); // added after the check, so an item cannot pair with itself
  }
  return false;
}

// Verification: 200 repeatable small lists against every budget from -1 to 13.
for (let seed = 0; seed < 200; seed += 1) {
  const prices = [];
  for (let index = 0; index < seed % 7; index += 1) {
    prices.push((seed * (index + 3) * 7) % 7);
  }
  for (let budget = -1; budget <= 13; budget += 1) {
    assert.equal(canSpendExactlyFast(prices, budget), canSpendExactlyBrute(prices, budget));
  }
}

const evens = [];
for (let index = 1; index <= 1000; index += 1) {
  evens.push(index * 2);
}
assert.deepEqual(measure(() => canSpendExactlyBrute(evens, 3)), { answer: false, steps: 499500 });
assert.deepEqual(measure(() => canSpendExactlyFast(evens, 3)), { answer: false, steps: 1000 });
assert.deepEqual(measure(() => canSpendExactlyFast([3, 9, 4, 12], 13)), { answer: true, steps: 3 });
assert.equal(canSpendExactlyFast([5], 10), false);
assert.equal(canSpendExactlyFast([5, 5], 10), true);
console.log('Solution 21: all tests passed (set)');
```

**Dry run of the improved approach:** budget 13 on `[3, 9, 4, 12]`: price 3 needs 10, the set is empty, add 3. Price 9 needs 4, not in `{3}`, add 9. Price 4 needs 9, which is in `{3, 9}`: return `true` after 3 steps.

**Time complexity of the improved approach:** O(n) on average: one set look-up and insert per price.

**Space complexity of the improved approach:** O(n) auxiliary for the set.

**Trade-offs:** 1,000 prices cost 499,500 pair checks in the worst case and 1,000 look-ups with the set, for O(n) extra memory. The check-before-add order is what handles `[5]` (false) and `[5, 5]` (true) correctly; adding first would let a lone 5 pair with itself. The brute force is the right referee for exactly these edge cases.

### Solution 22: Count the Smaller Scores

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison of two numbers

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countSmallerThanEach(numbers) {
  const counts = [];
  for (const number of numbers) {
    let smaller = 0;
    for (const other of numbers) {
      steps += 1;
      if (other < number) {
        smaller += 1;
      }
    }
    counts.push(smaller);
  }
  return counts;
}

assert.deepEqual(measure(() => countSmallerThanEach([8, 1, 2, 2, 3])), { answer: [4, 0, 1, 1, 3], steps: 25 });
assert.deepEqual(countSmallerThanEach([5, 5, 5]), [0, 0, 0]);
assert.deepEqual(countSmallerThanEach([]), []); // edge case
assert.deepEqual(countSmallerThanEach([-1, 0, -1]), [0, 2, 0]); // additional test: negative numbers and a repeat
console.log('Solution 22: all tests passed (compare with all)');
```

**Approach:** For every number, loop over the whole list and count the numbers strictly smaller. Comparing a number with itself is harmless because it is not smaller than itself.

**Dry run:** `numbers = [8, 1, 2, 2, 3]`.

| number | numbers smaller than it | count |
|---|---|---|
| 8 | 1, 2, 2, 3 | 4 |
| 1 | none | 0 |
| 2 | 1 | 1 |
| 2 | 1 | 1 |
| 3 | 1, 2, 2 | 3 |

**Time complexity:** O(n²): exactly n × n comparisons for `n` numbers.

**Space complexity:** O(1) auxiliary besides the output.

**Edge cases:** An empty list gives `[]`. Equal numbers are not smaller than each other.

**Additional test:** `countSmallerThanEach([-1, 0, -1])` is `[0, 2, 0]` (also asserted above).

#### Improved approach: sort a copy and remember first positions

In the sorted copy, everything before the first occurrence of a value is smaller than it, so that position is the answer. A `Map` turns each question into one look-up.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one sort comparison, one map insert or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countSmallerThanEachBrute(numbers) {
  const counts = [];
  for (const number of numbers) {
    let smaller = 0;
    for (const other of numbers) {
      steps += 1;
      if (other < number) {
        smaller += 1;
      }
    }
    counts.push(smaller);
  }
  return counts;
}

function countSmallerThanEachFast(numbers) {
  const ordered = numbers.slice().sort((a, b) => {
    steps += 1; // one comparison made by the sort
    return a - b;
  });
  const firstPosition = new Map();
  for (let index = 0; index < ordered.length; index += 1) {
    steps += 1;
    if (!firstPosition.has(ordered[index])) {
      firstPosition.set(ordered[index], index);
    }
  }
  const counts = [];
  for (const number of numbers) {
    steps += 1;
    counts.push(firstPosition.get(number));
  }
  return counts;
}

// Verification: 200 repeatable small lists with many repeated values.
for (let seed = 0; seed < 200; seed += 1) {
  const numbers = [];
  for (let index = 0; index < seed % 8; index += 1) {
    numbers.push((seed * (index + 3) * 7) % 6 - 2);
  }
  const copy = numbers.slice();
  assert.deepEqual(countSmallerThanEachFast(numbers), countSmallerThanEachBrute(numbers));
  assert.deepEqual(numbers, copy); // the input was not changed
}

const many = [];
for (let index = 0; index < 1000; index += 1) {
  many.push((index * 7919) % 1000);
}
const slow = measure(() => countSmallerThanEachBrute(many));
const fast = measure(() => countSmallerThanEachFast(many));
assert.deepEqual(fast.answer, slow.answer);
assert.equal(slow.steps, 1000000);
assert.ok(fast.steps < slow.steps / 50); // the exact count depends on the engine's sort
assert.deepEqual(countSmallerThanEachFast([8, 1, 2, 2, 3]), [4, 0, 1, 1, 3]);
console.log('Solution 22: all tests passed (sorted copy and map)');
```

**Dry run of the improved approach:** `[8, 1, 2, 2, 3]` sorted is `[1, 2, 2, 3, 8]`. The first positions are 1 → 0, 2 → 1, 3 → 3 and 8 → 4 (the second 2 at position 2 is skipped because the map already has 2). Reading the map for the original numbers gives `[4, 0, 1, 1, 3]`.

**Time complexity of the improved approach:** O(n log n) for the sort plus O(n) for the map, so O(n log n).

**Space complexity of the improved approach:** O(n) auxiliary: the sorted copy and the map.

**Trade-offs:** For 1,000 numbers the brute force makes 1,000,000 comparisons and the sorted version about ten thousand (the exact count depends on the engine's sort). It needs O(n) extra memory and a copy, so the caller's array stays untouched. The brute force remains the simplest reference, and for a few dozen numbers it is perfectly fine. The map keeps only the first position of each value, which is what makes repeated values give the right answer.

### Solution 23: Smallest Free Ticket

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one taken ticket compared with the candidate

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function smallestFreeTicket(taken) {
  let candidate = 1;
  while (true) {
    let isTaken = false;
    for (const ticket of taken) {
      steps += 1;
      if (ticket === candidate) {
        isTaken = true;
        break;
      }
    }
    if (!isTaken) {
      return candidate; // reached at the latest when candidate is taken.length + 1
    }
    candidate += 1;
  }
}

assert.deepEqual(measure(() => smallestFreeTicket([3, 1, 2, 7])), { answer: 4, steps: 10 });
assert.equal(smallestFreeTicket([2, 3]), 1);
assert.equal(smallestFreeTicket([]), 1); // edge case
assert.equal(smallestFreeTicket([1, 1, 1]), 2); // additional test: repeats do not use extra numbers
console.log('Solution 23: all tests passed (scan per candidate)');
```

**Approach:** Try the candidates 1, 2, 3, ... and for each one scan the list. The first candidate that is not found is the answer. The loop always ends: `n` taken tickets cannot cover all of `1, 2, ..., n + 1`.

**Dry run:** `taken = [3, 1, 2, 7]`.

| candidate | tickets compared | found? | steps so far |
|---|---|---|---|
| 1 | 3, 1 | yes | 2 |
| 2 | 3, 1, 2 | yes | 5 |
| 3 | 3 | yes | 6 |
| 4 | 3, 1, 2, 7 | no, return 4 | 10 |

**Time complexity:** O(n²) for `n` tickets in the worst case: up to `n + 1` candidates, each scanning up to `n` tickets.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 1 with no step. Repeated tickets (`[1, 1, 1]`) leave 2 free.

**Additional test:** `smallestFreeTicket([1, 1, 1])` is `2` (also asserted above).

#### Improved approach: a Set of the taken tickets

Build a set once, then each candidate test is one look-up. The answer is still at most `n + 1`.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one set insert or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function smallestFreeTicketBrute(taken) {
  let candidate = 1;
  while (true) {
    let isTaken = false;
    for (const ticket of taken) {
      steps += 1;
      if (ticket === candidate) {
        isTaken = true;
        break;
      }
    }
    if (!isTaken) {
      return candidate;
    }
    candidate += 1;
  }
}

function smallestFreeTicketFast(taken) {
  const used = new Set();
  for (const ticket of taken) {
    steps += 1;
    used.add(ticket);
  }
  let candidate = 1;
  while (used.has(candidate)) {
    steps += 1;
    candidate += 1;
  }
  steps += 1; // the final look-up that found a free number
  return candidate;
}

// Verification: 300 repeatable small lists.
for (let seed = 0; seed < 300; seed += 1) {
  const taken = [];
  for (let index = 0; index < seed % 9; index += 1) {
    taken.push(((seed * (index + 3) * 7) % 9) + 1);
  }
  assert.equal(smallestFreeTicketFast(taken), smallestFreeTicketBrute(taken));
}

const everyTicket = [];
for (let ticket = 1; ticket <= 1000; ticket += 1) {
  everyTicket.push(ticket);
}
assert.deepEqual(measure(() => smallestFreeTicketBrute(everyTicket)), { answer: 1001, steps: 501500 });
assert.deepEqual(measure(() => smallestFreeTicketFast(everyTicket)), { answer: 1001, steps: 2001 });
assert.deepEqual(measure(() => smallestFreeTicketFast([3, 1, 2, 7])), { answer: 4, steps: 8 });
assert.equal(smallestFreeTicketFast([]), 1);
console.log('Solution 23: all tests passed (set)');
```

**Dry run of the improved approach:** `[3, 1, 2, 7]`: four steps build the set `{3, 1, 2, 7}`. Candidate 1 is in the set (step 5), 2 is (6), 3 is (7), then 4 is not in the set (step 8): return 4.

**Time complexity of the improved approach:** O(n): `n` inserts and at most `n + 1` look-ups.

**Space complexity of the improved approach:** O(n) auxiliary for the set.

**Trade-offs:** The bound "at most `n + 1`" is what keeps both versions finite, and the set removes the inner scan (501,500 steps down to 2,001 for tickets 1 to 1,000). On a tiny list with a small free number the brute force is as cheap or cheaper (`[2, 3]` takes 2 steps by scanning and 3 with the set).

### Solution 24: Busiest Week

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one daily figure added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function busiestWeekTotal(dailySales, days) {
  if (days > dailySales.length) {
    return null;
  }
  let best = -Infinity;
  for (let start = 0; start + days <= dailySales.length; start += 1) {
    let total = 0;
    for (let offset = 0; offset < days; offset += 1) {
      steps += 1;
      total += dailySales[start + offset];
    }
    if (total > best) {
      best = total;
    }
  }
  return best;
}

assert.deepEqual(measure(() => busiestWeekTotal([5, 1, 3, 8, 2, 9, 4], 3)), { answer: 19, steps: 15 });
assert.equal(busiestWeekTotal([4], 1), 4);
assert.equal(busiestWeekTotal([1, 2], 3), null); // edge case: not enough days
assert.equal(busiestWeekTotal([-3, -1, -2], 2), -3); // additional test: negative sales
console.log('Solution 24: all tests passed (add every run)');
```

**Approach:** For every starting day, add up `days` numbers, and keep the largest total. Neighbouring runs repeat almost all of their additions.

**Dry run:** `dailySales = [5, 1, 3, 8, 2, 9, 4]`, `days = 3`.

| start | numbers added | total | best after |
|---|---|---|---|
| 0 | 5, 1, 3 | 9 | 9 |
| 1 | 1, 3, 8 | 12 | 12 |
| 2 | 3, 8, 2 | 13 | 13 |
| 3 | 8, 2, 9 | 19 | 19 |
| 4 | 2, 9, 4 | 15 | 19 |

**Time complexity:** O(n × k) for `n` days and runs of `k` days: (n - k + 1) × k additions.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than `days` days returns `null`. A run of 1 day is the largest single day. Negative totals: `best` starts at `-Infinity`, not 0.

**Additional test:** `busiestWeekTotal([-3, -1, -2], 2)` is `-3` (also asserted above).

#### Improved approach: totals from a prefix table

With `prefix[i]` the total of the first `i` days, the run starting at `start` is `prefix[start + days] - prefix[start]`, one subtraction.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one addition; fast: one addition building the table or one subtraction

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function busiestWeekTotalBrute(dailySales, days) {
  if (days > dailySales.length) {
    return null;
  }
  let best = -Infinity;
  for (let start = 0; start + days <= dailySales.length; start += 1) {
    let total = 0;
    for (let offset = 0; offset < days; offset += 1) {
      steps += 1;
      total += dailySales[start + offset];
    }
    if (total > best) {
      best = total;
    }
  }
  return best;
}

function busiestWeekTotalFast(dailySales, days) {
  if (days > dailySales.length) {
    return null;
  }
  const prefix = [0];
  for (let index = 0; index < dailySales.length; index += 1) {
    steps += 1;
    prefix.push(prefix[index] + dailySales[index]);
  }
  let best = -Infinity;
  for (let start = 0; start + days <= dailySales.length; start += 1) {
    steps += 1;
    const total = prefix[start + days] - prefix[start];
    if (total > best) {
      best = total;
    }
  }
  return best;
}

// Verification: 200 repeatable small lists, every window size from 1 to length + 1.
for (let seed = 0; seed < 200; seed += 1) {
  const sales = [];
  for (let index = 0; index < seed % 8; index += 1) {
    sales.push(((seed * (index + 3) * 7) % 11) - 5);
  }
  for (let days = 1; days <= sales.length + 1; days += 1) {
    assert.equal(busiestWeekTotalFast(sales, days), busiestWeekTotalBrute(sales, days));
  }
}

const sales = [];
for (let index = 0; index < 1000; index += 1) {
  sales.push((index * 37) % 100);
}
assert.deepEqual(measure(() => busiestWeekTotalBrute(sales, 500)), { answer: 24750, steps: 250500 });
assert.deepEqual(measure(() => busiestWeekTotalFast(sales, 500)), { answer: 24750, steps: 1501 });
assert.deepEqual(measure(() => busiestWeekTotalFast([5, 1, 3, 8, 2, 9, 4], 3)), { answer: 19, steps: 12 });
console.log('Solution 24: all tests passed (prefix table)');
```

**Dry run of the improved approach:** the table for `[5, 1, 3, 8, 2, 9, 4]` is `[0, 5, 6, 9, 17, 19, 28, 32]`. The runs of 3 days: `prefix[3] - prefix[0] = 9`, `prefix[4] - prefix[1] = 12`, `prefix[5] - prefix[2] = 13`, `prefix[6] - prefix[3] = 19`, `prefix[7] - prefix[4] = 15`. Best 19, after 7 + 5 = 12 steps.

**Time complexity of the improved approach:** O(n): `n` additions to build the table and `n - k + 1` subtractions.

**Space complexity of the improved approach:** O(n) auxiliary for the table.

**Trade-offs:** The saving grows with the window size `k`: with 1,000 days and `k = 500` the steps fall from 250,500 to 1,501, and with `k = 1` there is nothing to save. The table costs O(n) memory. (Phase 7 shows a way to reuse the previous run's total that needs no table at all; the prefix idea is the one to learn here.)

### Solution 25: Break-Even Point

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one value of q tried

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function breakEvenQueries(n, setupPerItem) {
  if (n <= 1) {
    return -1;
  }
  let questions = 1;
  while (true) {
    steps += 1;
    const scanCost = questions * n;
    const tableCost = setupPerItem * n + questions;
    if (tableCost < scanCost) {
      return questions;
    }
    questions += 1;
  }
}

assert.equal(breakEvenQueries(1000, 3), 4);
assert.equal(breakEvenQueries(10, 1), 2);
assert.equal(breakEvenQueries(1, 5), -1); // edge case: one item
assert.deepEqual(measure(() => breakEvenQueries(2, 3)), { answer: 7, steps: 7 }); // additional test: small lists need many questions
console.log('Solution 25: all tests passed (try each q)');
```

**Approach:** Compute both total costs for `q = 1, 2, 3, ...` and stop at the first `q` where the table is strictly cheaper. For `n` of 1 or less the scan costs `q` or nothing, and the table can never win, so the function answers `-1` at once. For larger `n` the loop always ends, because `q * (n - 1)` grows without bound.

**Dry run:** `breakEvenQueries(10, 1)`.

| q | scan cost `q * 10` | table cost `1 * 10 + q` | table cheaper? |
|---|---|---|---|
| 1 | 10 | 11 | no |
| 2 | 20 | 12 | yes, return 2 |

**Time complexity:** O(q) for the answer `q`, which can be about `2 * setupPerItem` iterations when `n` is 2.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n` of 0 or 1 returns -1. A setup of 0 makes the table cheaper at once (`q = 1`).

**Additional test:** `breakEvenQueries(2, 3)` is `7` and takes 7 iterations (also asserted above).

#### Improved approach: solve the inequality

The table is cheaper when `setupPerItem * n + q < q * n`, which means `q * (n - 1) > setupPerItem * n`. The smallest whole `q` above `setupPerItem * n / (n - 1)` is the whole-number part of that division, plus one.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one value of q tried; fast: one formula evaluation

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function breakEvenQueriesBrute(n, setupPerItem) {
  if (n <= 1) {
    return -1;
  }
  let questions = 1;
  while (true) {
    steps += 1;
    if (setupPerItem * n + questions < questions * n) {
      return questions;
    }
    questions += 1;
  }
}

function breakEvenQueriesFast(n, setupPerItem) {
  steps += 1;
  if (n <= 1) {
    return -1;
  }
  const top = setupPerItem * n;
  const bottom = n - 1;
  return (top - (top % bottom)) / bottom + 1; // whole-number part of top / bottom, plus one
}

// Verification: every n from 0 to 40 with every setup cost from 0 to 10.
for (let n = 0; n <= 40; n += 1) {
  for (let setupPerItem = 0; setupPerItem <= 10; setupPerItem += 1) {
    assert.equal(breakEvenQueriesFast(n, setupPerItem), breakEvenQueriesBrute(n, setupPerItem));
  }
}

assert.deepEqual(measure(() => breakEvenQueriesBrute(2, 1000)), { answer: 2001, steps: 2001 });
assert.deepEqual(measure(() => breakEvenQueriesFast(2, 1000)), { answer: 2001, steps: 1 });
assert.equal(breakEvenQueriesFast(1000000, 1000), 1001);
assert.equal(breakEvenQueriesBrute(1000000, 1000), 1001);
assert.equal(breakEvenQueriesFast(1000, 3), 4);
console.log('Solution 25: all tests passed (formula)');
```

**Dry run of the improved approach:** `breakEvenQueries(1000, 3)`: `top = 3000`, `bottom = 999`. `3000 % 999 = 3`, so the whole-number part is `(3000 - 3) / 999 = 3`, and the answer is `3 + 1 = 4`.

**Time complexity of the improved approach:** O(1): a few arithmetic operations.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The formula gives the answer without searching, and the verification over 451 combinations shows it agrees with the loop (it is easy to be off by one when an exact division is involved, which the loop catches). The result is the useful lesson of the problem: with a cheap table, building it pays off after only a handful of questions (4 for a million-item list with a setup of 3 per item), because the scan is so expensive. When questions are few, or the data changes between them, the scan wins.

### Solution 26: Largest Input That Fits

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one value of n found to fit the budget

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function stepsFor(growth, n) {
  if (growth === 'linear') {
    return n;
  }
  if (growth === 'quadratic') {
    return n * n;
  }
  if (growth === 'cubic') {
    return n * n * n;
  }
  return 2 ** n; // 'exponential'
}

function largestInputThatFits(growth, budget) {
  let n = -1; // -1 means "nothing fits yet"
  while (stepsFor(growth, n + 1) <= budget) {
    steps += 1;
    n += 1;
  }
  return n;
}

assert.deepEqual(measure(() => largestInputThatFits('quadratic', 1000000)), { answer: 1000, steps: 1001 });
assert.equal(largestInputThatFits('cubic', 1000000), 100);
assert.equal(largestInputThatFits('exponential', 1000000), 19);
assert.equal(largestInputThatFits('exponential', 0), -1); // edge case: even n = 0 costs one step
assert.equal(largestInputThatFits('quadratic', 99), 9); // additional test: just below a perfect square
console.log('Solution 26: all tests passed (try each n)');
```

**Approach:** Start below zero and keep raising `n` while the next size still fits the budget. The last size that fit is the answer. It is easy to trust, but it takes as many iterations as the answer is large (a million for a linear algorithm and a budget of a million).

**Dry run:** `largestInputThatFits('quadratic', 99)`.

| candidate `n + 1` | its cost | fits 99? | n after |
|---|---|---|---|
| 0 | 0 | yes | 0 |
| 1 | 1 | yes | 1 |
| ... | ... | yes | ... |
| 9 | 81 | yes | 9 |
| 10 | 100 | no, stop | 9 |

**Time complexity:** O(answer) iterations, up to `budget` for linear growth.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An exponential algorithm with budget 0 returns -1 because `2 ** 0 = 1` does not fit. A linear or quadratic algorithm with budget 0 returns 0.

**Additional test:** `largestInputThatFits('quadratic', 99)` is `9` (also asserted above).

#### Improved approach: arithmetic, then a check of the neighbours

Square root, cube root and logarithm base 2 give an estimate; decimal rounding can be off by one, so two small loops correct it.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one fitting value found; fast: one formula evaluation

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function stepsFor(growth, n) {
  if (growth === 'linear') {
    return n;
  }
  if (growth === 'quadratic') {
    return n * n;
  }
  if (growth === 'cubic') {
    return n * n * n;
  }
  return 2 ** n;
}

function largestInputThatFitsBrute(growth, budget) {
  let n = -1;
  while (stepsFor(growth, n + 1) <= budget) {
    steps += 1;
    n += 1;
  }
  return n;
}

function largestInputThatFitsFast(growth, budget) {
  steps += 1;
  let n;
  if (growth === 'linear') {
    n = budget;
  } else if (growth === 'quadratic') {
    n = Math.floor(Math.sqrt(budget));
  } else if (growth === 'cubic') {
    n = Math.floor(Math.cbrt(budget));
  } else {
    n = budget < 1 ? -1 : Math.floor(Math.log2(budget));
  }
  while (stepsFor(growth, n + 1) <= budget) {
    n += 1; // the estimate was one too small
  }
  while (n >= 0 && stepsFor(growth, n) > budget) {
    n -= 1; // the estimate was one too big
  }
  return n;
}

// Verification: every budget from 0 to 3000 for every growth name.
for (const growth of ['linear', 'quadratic', 'cubic', 'exponential']) {
  for (let budget = 0; budget <= 3000; budget += 1) {
    assert.equal(largestInputThatFitsFast(growth, budget), largestInputThatFitsBrute(growth, budget));
  }
}

assert.deepEqual(measure(() => largestInputThatFitsBrute('linear', 1000000)), { answer: 1000000, steps: 1000001 });
assert.deepEqual(measure(() => largestInputThatFitsFast('linear', 1000000)), { answer: 1000000, steps: 1 });
// What a budget of 100 million steps allows:
assert.equal(largestInputThatFitsFast('linear', 100000000), 100000000);
assert.equal(largestInputThatFitsFast('quadratic', 100000000), 10000);
assert.equal(largestInputThatFitsFast('cubic', 100000000), 464);
assert.equal(largestInputThatFitsFast('exponential', 100000000), 26);
console.log('Solution 26: all tests passed (arithmetic)');
```

**Dry run of the improved approach:** `('cubic', 1000000)`: the cube root is 100 (the estimate). The first check, `stepsFor('cubic', 101) = 1,030,301 <= 1,000,000`, is false, so `n` does not grow. The second check, `stepsFor('cubic', 100) = 1,000,000 > 1,000,000`, is false, so `n` does not shrink. The answer is 100.

**Time complexity of the improved approach:** O(1): one estimate and at most a couple of correction steps.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The loop gives certainty and the formula gives speed (a million iterations against one). The correction loops are the price of decimal arithmetic, and the verification over 12,004 cases is what proves they are right. The results answer the question the lesson asked: with a budget of 100 million steps a linear algorithm handles 100 million items, a quadratic one 10,000, a cubic one 464 and an exponential one only 26.

### Solution 27: Sorted Gift Cards

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of cards added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasPairInSortedPrices(sortedPrices, target) {
  for (let first = 0; first < sortedPrices.length; first += 1) {
    for (let second = first + 1; second < sortedPrices.length; second += 1) {
      steps += 1;
      if (sortedPrices[first] + sortedPrices[second] === target) {
        return true;
      }
    }
  }
  return false;
}

const cards = [2, 5, 8, 11, 15, 20];
assert.deepEqual(measure(() => hasPairInSortedPrices(cards, 19)), { answer: true, steps: 10 });
assert.deepEqual(measure(() => hasPairInSortedPrices(cards, 100)), { answer: false, steps: 15 });
assert.equal(hasPairInSortedPrices([4], 8), false); // edge case: one card cannot be used twice
assert.equal(hasPairInSortedPrices([4, 4], 8), true); // additional test: two cards with the same price
console.log('Solution 27: all tests passed (pairs)');
```

**Approach:** Try every pair of different cards, stopping at the first pair that adds up to the target. The sorted order is not used at all.

**Dry run:** `cards = [2, 5, 8, 11, 15, 20]`, `target = 19`; the pairs in order are (2,5) 7, (2,8) 10, (2,11) 13, (2,15) 17, (2,20) 22, (5,8) 13, (5,11) 16, (5,15) 20, (5,20) 25, (8,11) 19 on step 10: return `true`.

**Time complexity:** O(n²) for `n` cards in the worst case: n × (n - 1) / 2 pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one card: `false`. Two cards with equal prices can pair.

**Additional test:** `hasPairInSortedPrices([4, 4], 8)` is `true` (also asserted above).

#### Improved approach: two indexes closing in

Start with the cheapest and the dearest card. A sum that is too small proves the cheapest card is useless (every remaining partner is at most as dear as the right card); a sum that is too big proves the dearest card is useless. Either way one card is discarded for good.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of cards added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasPairBrute(sortedPrices, target) {
  for (let first = 0; first < sortedPrices.length; first += 1) {
    for (let second = first + 1; second < sortedPrices.length; second += 1) {
      steps += 1;
      if (sortedPrices[first] + sortedPrices[second] === target) {
        return true;
      }
    }
  }
  return false;
}

function hasPairFast(sortedPrices, target) {
  let left = 0;
  let right = sortedPrices.length - 1;
  while (left < right) {
    steps += 1;
    const sum = sortedPrices[left] + sortedPrices[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1; // the left card is too cheap for every remaining partner
    } else {
      right -= 1; // the right card is too dear for every remaining partner
    }
  }
  return false;
}

// Verification: 200 repeatable small lists, sorted, against every target from -1 to 12.
for (let seed = 0; seed < 200; seed += 1) {
  const prices = [];
  for (let index = 0; index < seed % 7; index += 1) {
    prices.push((seed * (index + 3) * 7) % 7);
  }
  prices.sort((a, b) => a - b);
  for (let target = -1; target <= 12; target += 1) {
    assert.equal(hasPairFast(prices, target), hasPairBrute(prices, target));
  }
}

const fives = [];
for (let index = 1; index <= 1000; index += 1) {
  fives.push(index * 5);
}
assert.deepEqual(measure(() => hasPairBrute(fives, 5001)), { answer: false, steps: 499500 });
assert.deepEqual(measure(() => hasPairFast(fives, 5001)), { answer: false, steps: 999 });
assert.deepEqual(measure(() => hasPairBrute(fives, 15)), { answer: true, steps: 1 }); // brute force wins when the pair is first
assert.deepEqual(measure(() => hasPairFast(fives, 15)), { answer: true, steps: 999 });
assert.deepEqual(measure(() => hasPairFast([2, 5, 8, 11, 15, 20], 19)), { answer: true, steps: 5 });
console.log('Solution 27: all tests passed (two indexes)');
```

**Dry run of the improved approach:** target 19.

| step | left | right | sum | decision |
|---|---|---|---|---|
| 1 | 0 (2) | 5 (20) | 22 | too big, right becomes 4 |
| 2 | 0 (2) | 4 (15) | 17 | too small, left becomes 1 |
| 3 | 1 (5) | 4 (15) | 20 | too big, right becomes 3 |
| 4 | 1 (5) | 3 (11) | 16 | too small, left becomes 2 |
| 5 | 2 (8) | 3 (11) | 19 | equal, return `true` |

**Time complexity of the improved approach:** O(n): every step discards one card, so there are at most `n - 1` steps.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** No extra memory and 999 steps against 499,500 when no pair exists. The method needs sorted input; on unsorted data it gives wrong answers (see lesson Mistake 1), and sorting a copy would add O(n log n) time and O(n) memory. It is also not always the cheapest: when the winning pair sits at the very start the brute force needs 1 step and this version 999. A `Set` (Problem 21) needs no sorting but uses O(n) memory.

### Solution 28: Best Score So Far

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one score compared while answering a question

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bestScoreAfterDays(scores, days) {
  const answers = [];
  for (const k of days) {
    let best = -Infinity;
    for (let index = 0; index < k; index += 1) {
      steps += 1;
      if (scores[index] > best) {
        best = scores[index];
      }
    }
    answers.push(best);
  }
  return answers;
}

assert.deepEqual(measure(() => bestScoreAfterDays([3, 1, 4, 1, 5], [1, 3, 5])), { answer: [3, 4, 5], steps: 9 });
assert.deepEqual(bestScoreAfterDays([7], [1, 1]), [7, 7]);
assert.deepEqual(bestScoreAfterDays([], []), []); // edge case
assert.deepEqual(bestScoreAfterDays([-5, -2, -9], [1, 2, 3]), [-5, -2, -2]); // additional test: negative scores
console.log('Solution 28: all tests passed (scan each prefix)');
```

**Approach:** For every question `k`, scan the first `k` scores and keep the highest. Questions about long prefixes repeat the work of questions about short ones.

**Dry run:** `scores = [3, 1, 4, 1, 5]`.

| question k | scores scanned | best | steps so far |
|---|---|---|---|
| 1 | 3 | 3 | 1 |
| 3 | 3, 1, 4 | 4 | 4 |
| 5 | 3, 1, 4, 1, 5 | 5 | 9 |

**Time complexity:** O(n × q) for `n` scores and `q` questions in the worst case.

**Space complexity:** O(1) auxiliary besides the output.

**Edge cases:** No questions gives `[]`. Starting `best` at `-Infinity` makes negative scores work.

**Additional test:** `bestScoreAfterDays([-5, -2, -9], [1, 2, 3])` is `[-5, -2, -2]` (also asserted above).

#### Improved approach: a table of running maxima

Build once, for each day, the best score so far. Each question is then one look-up. This is a prefix table like the one for sums, but it records a running maximum instead of a running total.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one score compared; fast: one table entry built or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bestScoreBrute(scores, days) {
  const answers = [];
  for (const k of days) {
    let best = -Infinity;
    for (let index = 0; index < k; index += 1) {
      steps += 1;
      if (scores[index] > best) {
        best = scores[index];
      }
    }
    answers.push(best);
  }
  return answers;
}

function bestScoreFast(scores, days) {
  const bestSoFar = []; // bestSoFar[i] = the highest score among days 0..i
  for (let index = 0; index < scores.length; index += 1) {
    steps += 1;
    bestSoFar.push(index === 0 ? scores[0] : Math.max(bestSoFar[index - 1], scores[index]));
  }
  const answers = [];
  for (const k of days) {
    steps += 1;
    answers.push(bestSoFar[k - 1]);
  }
  return answers;
}

// Verification: 200 repeatable small score lists, every question from 1 to the length.
for (let seed = 0; seed < 200; seed += 1) {
  const scores = [];
  for (let index = 0; index < seed % 9; index += 1) {
    scores.push(((seed * (index + 3) * 7) % 11) - 5);
  }
  const everyQuestion = [];
  for (let k = 1; k <= scores.length; k += 1) {
    everyQuestion.push(k);
  }
  assert.deepEqual(bestScoreFast(scores, everyQuestion), bestScoreBrute(scores, everyQuestion));
}

const scores = [];
const questions = [];
for (let index = 0; index < 1000; index += 1) {
  scores.push(1 + ((index * 37) % 100));
  questions.push(1000);
}
assert.equal(measure(() => bestScoreBrute(scores, questions)).steps, 1000000);
assert.equal(measure(() => bestScoreFast(scores, questions)).steps, 2000);
assert.deepEqual(measure(() => bestScoreFast([3, 1, 4, 1, 5], [1, 3, 5])), { answer: [3, 4, 5], steps: 8 });
console.log('Solution 28: all tests passed (running maxima)');
```

**Dry run of the improved approach:** the table for `[3, 1, 4, 1, 5]` is `[3, 3, 4, 4, 5]`: day 0 gives 3, day 1 keeps 3 (1 is smaller), day 2 gives 4, day 3 keeps 4, day 4 gives 5. The questions 1, 3 and 5 read positions 0, 2 and 4: `[3, 4, 5]`. Five table steps plus three look-ups: 8.

**Time complexity of the improved approach:** O(n + q).

**Space complexity of the improved approach:** O(n) auxiliary for the table.

**Trade-offs:** 1,000,000 steps fall to 2,000 for 1,000 questions over 1,000 scores, for O(n) memory. The idea is not limited to sums: any quantity that can be updated one day at a time (a total, a maximum, a minimum, a count) can be tabulated this way. With a handful of questions the table is not repaid (the example above takes 8 steps against 9, a tie in practice), and with data that changes the table must be rebuilt.

### Solution 29: How Many Small Arrays

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one array counted

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countSmallArrays(maxLength, maxValue) {
  const choices = maxValue + 1; // each item can be 0..maxValue
  let count = 0;
  for (let length = 0; length <= maxLength; length += 1) {
    for (let code = 0; code < choices ** length; code += 1) {
      steps += 1;
      count += 1; // each code from 0 to choices ** length - 1 stands for one array of this length
    }
  }
  return count;
}

assert.deepEqual(measure(() => countSmallArrays(2, 1)), { answer: 7, steps: 7 });
assert.equal(countSmallArrays(4, 3), 341);
assert.equal(countSmallArrays(3, 0), 4); // edge case: only [], [0], [0, 0], [0, 0, 0]
assert.equal(countSmallArrays(0, 5), 1); // additional test: only the empty array
console.log('Solution 29: all tests passed (enumerate)');
```

**Approach:** For each length, a counter `code` from 0 up to `choices ** length - 1` visits each array of that length once (reading `code` as a number written in base `choices`, as in the lesson's `allLists`). Counting the visits counts the arrays. It works but visits every array.

**Dry run:** `countSmallArrays(2, 1)`, so `choices = 2`.

| length | codes visited | arrays of this length | count after |
|---|---|---|---|
| 0 | 0 | 1 (the empty array) | 1 |
| 1 | 0, 1 | 2 | 3 |
| 2 | 0, 1, 2, 3 | 4 | 7 |

**Time complexity:** O(total number of arrays), which is `(choices ** (maxLength + 1) - 1) / (choices - 1)` when `choices` is at least 2 (and `maxLength + 1` when it is 1): huge for large sizes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `maxValue` 0 there is one array per length. With `maxLength` 0 there is only the empty array.

**Additional test:** `countSmallArrays(0, 5)` is `1` (also asserted above).

#### Improved approach: add up the powers

Arrays of length `L` number `choices ** L`: each extra item multiplies the count by `choices`. So the total is a sum of powers, which a running `power` variable builds in one pass over the lengths.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one array counted; fast: one length added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countSmallArraysBrute(maxLength, maxValue) {
  const choices = maxValue + 1;
  let count = 0;
  for (let length = 0; length <= maxLength; length += 1) {
    for (let code = 0; code < choices ** length; code += 1) {
      steps += 1;
      count += 1;
    }
  }
  return count;
}

function countSmallArraysFast(maxLength, maxValue) {
  const choices = maxValue + 1;
  let total = 0;
  let power = 1; // choices ** length, starting with length 0
  for (let length = 0; length <= maxLength; length += 1) {
    steps += 1;
    total += power;
    power *= choices;
  }
  return total;
}

// Verification: every size from 0 to 6 and every value range from 0 to 4.
for (let maxLength = 0; maxLength <= 6; maxLength += 1) {
  for (let maxValue = 0; maxValue <= 4; maxValue += 1) {
    assert.equal(countSmallArraysFast(maxLength, maxValue), countSmallArraysBrute(maxLength, maxValue));
  }
}

assert.deepEqual(measure(() => countSmallArraysBrute(6, 2)), { answer: 1093, steps: 1093 });
assert.deepEqual(measure(() => countSmallArraysFast(6, 2)), { answer: 1093, steps: 7 });
assert.equal(countSmallArraysFast(8, 9), 111111111); // too many to try one by one
assert.equal(countSmallArraysFast(15, 9), 1111111111111111);
console.log('Solution 29: all tests passed (sum of powers)');
```

**Dry run of the improved approach:** `(2, 1)`: `power` starts at 1. Length 0: `total = 1`, `power = 2`. Length 1: `total = 3`, `power = 4`. Length 2: `total = 7`, `power = 8`. The answer is 7 after 3 steps.

**Time complexity of the improved approach:** O(maxLength): one step per length.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The formula is instant even for sizes that could never be enumerated, and it tells you whether an exhaustive check is affordable: lengths up to 8 over the digits 0 to 9 means 111 million arrays, too many to run casually, while 4 and 3 give only 341. The sum stays exact as long as it is below 2^53, which the constraint (`maxLength` at most 15) guarantees.

### Solution 30: How Many Calls Were Wasted

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one earlier call compared with the current one

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function wastedCalls(callLog) {
  let wasted = 0;
  for (let index = 0; index < callLog.length; index += 1) {
    for (let earlier = 0; earlier < index; earlier += 1) {
      steps += 1;
      if (callLog[earlier] === callLog[index]) {
        wasted += 1; // this argument was already used by an earlier call
        break;
      }
    }
  }
  return wasted;
}

assert.deepEqual(measure(() => wastedCalls(['a', 'b', 'a', 'c', 'b', 'a'])), { answer: 3, steps: 8 });
assert.equal(wastedCalls(['x', 'x', 'x']), 2);
assert.equal(wastedCalls([]), 0); // edge case
assert.equal(wastedCalls(['a']), 0); // one call is never a repeat
assert.equal(wastedCalls(['a', 'a']), 1); // additional test
console.log('Solution 30: all tests passed (compare with earlier calls)');
```

**Approach:** For every call, look back through the earlier calls. If one has the same argument, this call repeats it and would have been saved by a cache, so add 1 and stop looking back for this call.

**Dry run:** `callLog = ['a', 'b', 'a', 'c', 'b', 'a']`.

| index | argument | earlier compared | repeat? | wasted after | steps so far |
|---|---|---|---|---|---|
| 0 | a | none | no | 0 | 0 |
| 1 | b | a | no | 0 | 1 |
| 2 | a | a | yes | 1 | 2 |
| 3 | c | a, b, a | no | 1 | 5 |
| 4 | b | a, b | yes | 2 | 7 |
| 5 | a | a | yes | 3 | 8 |

**Time complexity:** O(n²) for `n` calls in the worst case (no repeat at all).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty log or a single call: 0.

**Additional test:** `wastedCalls(['a', 'a'])` is `1` (also asserted above).

#### Improved approach: remember the arguments seen so far

A `Set` of the earlier arguments answers "seen before?" in one step.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one set look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function wastedCallsBrute(callLog) {
  let wasted = 0;
  for (let index = 0; index < callLog.length; index += 1) {
    for (let earlier = 0; earlier < index; earlier += 1) {
      steps += 1;
      if (callLog[earlier] === callLog[index]) {
        wasted += 1;
        break;
      }
    }
  }
  return wasted;
}

function wastedCallsFast(callLog) {
  const seen = new Set();
  let wasted = 0;
  for (const call of callLog) {
    steps += 1;
    if (seen.has(call)) {
      wasted += 1;
    } else {
      seen.add(call);
    }
  }
  return wasted;
}

// Verification: 200 repeatable small logs.
for (let seed = 0; seed < 200; seed += 1) {
  const log = [];
  for (let index = 0; index < seed % 9; index += 1) {
    log.push('arg' + ((seed * (index + 3) * 7) % 4));
  }
  assert.equal(wastedCallsFast(log), wastedCallsBrute(log));
}

const mostlyRepeats = [];
const allDifferent = [];
for (let index = 0; index < 1000; index += 1) {
  mostlyRepeats.push('k' + (index % 10));
  allDifferent.push('k' + index);
}
assert.deepEqual(measure(() => wastedCallsBrute(mostlyRepeats)), { answer: 990, steps: 5490 });
assert.deepEqual(measure(() => wastedCallsFast(mostlyRepeats)), { answer: 990, steps: 1000 });
assert.deepEqual(measure(() => wastedCallsBrute(allDifferent)), { answer: 0, steps: 499500 });
assert.deepEqual(measure(() => wastedCallsFast(allDifferent)), { answer: 0, steps: 1000 });
assert.equal(wastedCallsFast(['a', 'b', 'a', 'c', 'b', 'a']), 3);
console.log('Solution 30: all tests passed (set)');
```

**Dry run of the improved approach:** `['a', 'b', 'a', 'c', 'b', 'a']`: `a` is new, add. `b` is new, add. `a` is in the set, wasted 1. `c` is new, add. `b` is in the set, wasted 2. `a` is in the set, wasted 3. Six steps.

**Time complexity of the improved approach:** O(n) on average for `n` calls.

**Space complexity of the improved approach:** O(d) auxiliary, where `d` is the number of distinct arguments.

**Trade-offs:** The set version is the same idea as a cache's bookkeeping, so it costs memory proportional to the distinct arguments. The result guides a decision: a log with 990 wasted calls out of 1,000 says a cache would save nearly everything, and a log with 0 wasted calls says a cache would only cost memory. Measure the repeats first, then decide whether to add the cache.

### Solution 31: Divisor Counts for Everyone

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one divisibility test

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function divisorCountsUpTo(limit) {
  const counts = [0];
  for (let number = 1; number <= limit; number += 1) {
    let count = 0;
    for (let candidate = 1; candidate <= number; candidate += 1) {
      steps += 1;
      if (number % candidate === 0) {
        count += 1;
      }
    }
    counts.push(count);
  }
  return counts;
}

assert.deepEqual(measure(() => divisorCountsUpTo(6)), { answer: [0, 1, 2, 2, 3, 2, 4], steps: 21 });
assert.deepEqual(divisorCountsUpTo(1), [0, 1]);
assert.deepEqual(divisorCountsUpTo(0), [0]); // edge case
assert.deepEqual(divisorCountsUpTo(12), [0, 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6]); // additional test
console.log('Solution 31: all tests passed (test every candidate)');
```

**Approach:** For every number from 1 to `limit`, test every candidate divisor from 1 up to the number itself, and count the exact divisions.

**Dry run:** `limit = 6`.

| number | candidates tested | candidates that divide | count |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 1, 2 | 1, 2 | 2 |
| 3 | 1, 2, 3 | 1, 3 | 2 |
| 4 | 1 to 4 | 1, 2, 4 | 3 |
| 5 | 1 to 5 | 1, 5 | 2 |
| 6 | 1 to 6 | 1, 2, 3, 6 | 4 |

Steps: 1 + 2 + 3 + 4 + 5 + 6 = 21.

**Time complexity:** O(n²) for `limit = n`: 1 + 2 + ... + n = n × (n + 1) / 2 tests.

**Space complexity:** O(n) for the output; O(1) auxiliary besides it.

**Edge cases:** `limit` of 0 gives `[0]`. The number 1 has one divisor.

**Additional test:** `divisorCountsUpTo(12)` ends with `6` for the number 12 (1, 2, 3, 4, 6, 12), also asserted above.

#### Improved approach: walk the multiples of each divisor

A divisor `d` divides exactly `d, 2d, 3d, ...`. So loop over `d`, and for each multiple of `d` up to `limit` add one to its count. There are `limit / d` multiples of `d`, so the total work is `limit * (1 + 1/2 + 1/3 + ...)`.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one divisibility test; fast: one increment of a count

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function divisorCountsBrute(limit) {
  const counts = [0];
  for (let number = 1; number <= limit; number += 1) {
    let count = 0;
    for (let candidate = 1; candidate <= number; candidate += 1) {
      steps += 1;
      if (number % candidate === 0) {
        count += 1;
      }
    }
    counts.push(count);
  }
  return counts;
}

function divisorCountsFast(limit) {
  const counts = new Array(limit + 1).fill(0);
  for (let divisor = 1; divisor <= limit; divisor += 1) {
    for (let multiple = divisor; multiple <= limit; multiple += divisor) {
      steps += 1;
      counts[multiple] += 1;
    }
  }
  return counts;
}

for (let limit = 0; limit <= 60; limit += 1) {
  assert.deepEqual(divisorCountsFast(limit), divisorCountsBrute(limit));
}

assert.deepEqual(measure(() => divisorCountsBrute(6)), { answer: [0, 1, 2, 2, 3, 2, 4], steps: 21 });
assert.deepEqual(measure(() => divisorCountsFast(6)), { answer: [0, 1, 2, 2, 3, 2, 4], steps: 14 });
assert.equal(measure(() => divisorCountsBrute(1000)).steps, 500500);
assert.equal(measure(() => divisorCountsFast(1000)).steps, 7069);
assert.equal(divisorCountsFast(10000)[7560], 64); // 7560 = 2^3 * 3^3 * 5 * 7 has 4 * 4 * 2 * 2 = 64 divisors
console.log('Solution 31: all tests passed (multiples)');
```

**Dry run of the improved approach:** `limit = 6`, counts start as `[0, 0, 0, 0, 0, 0, 0]`. `d = 1` adds 1 to positions 1 to 6 (6 steps). `d = 2` adds to 2, 4, 6 (3 steps). `d = 3` adds to 3, 6 (2 steps). `d = 4`, `5`, `6` add to 4, 5, 6 (1 step each). The counts are `[0, 1, 2, 2, 3, 2, 4]` after 14 steps.

**Time complexity of the improved approach:** O(n log n) for `limit = n`: the number of steps is `n/1 + n/2 + n/3 + ...` (about `n` times the natural logarithm of `n`, so 7,069 for 1,000).

**Space complexity of the improved approach:** O(n) for the output; O(1) auxiliary besides it.

**Trade-offs:** Flipping the loops removes all the failed divisibility tests: 500,500 steps down to 7,069 for 1,000, and for 100,000 numbers about five billion down to about 1.2 million. The price is that it computes the counts for the **whole range**. If you need the divisors of one number only, trial division of that number is the right tool.

### Solution 32: Grid Paths With a Cache

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of the function

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function gridPathsPlain(rows, cols) {
  steps += 1;
  if (rows === 1 || cols === 1) {
    return 1;
  }
  return gridPathsPlain(rows - 1, cols) + gridPathsPlain(rows, cols - 1);
}

assert.deepEqual(measure(() => gridPathsPlain(3, 3)), { answer: 6, steps: 11 });
assert.deepEqual(measure(() => gridPathsPlain(1, 5)), { answer: 1, steps: 1 });
assert.equal(gridPathsPlain(2, 2), 2);
assert.equal(gridPathsPlain(1, 1), 1); // edge case: a single cell
assert.deepEqual(measure(() => gridPathsPlain(10, 10)), { answer: 48620, steps: 97239 }); // additional test
console.log('Solution 32: all tests passed (plain recursion)');
```

**Approach:** The given recursion: the routes from a grid are the routes that start by going down plus the routes that start by going right, and a one-row or one-column grid has one route. Many sub-grids are visited several times.

**Dry run:** `gridPathsPlain(3, 3)`.

| call | grid | what it needs |
|---|---|---|
| 1 | 3 x 3 | 2 x 3 and 3 x 2 |
| 2 | 2 x 3 | 1 x 3 (base, 1) and 2 x 2 |
| 3 | 1 x 3 | base case, 1 |
| 4 | 2 x 2 | 1 x 2 and 2 x 1 |
| 5, 6 | 1 x 2, 2 x 1 | base cases, 1 each (so 2 x 2 is 2) |
| 7 | 3 x 2 | 2 x 2 (again) and 3 x 1 |
| 8 | 2 x 2 | repeats calls 4 to 6, so 3 more calls (8 to 10) |
| 11 | 3 x 1 | base case, 1 |

Eleven calls in total, and the 2 x 2 grid was worked out twice.

**Time complexity:** Exponential: the number of calls is about twice the number of routes (97,239 calls for 10 x 10).

**Space complexity:** O(rows + cols) auxiliary for the recursion stack.

**Edge cases:** A single cell, row or column has exactly one route.

**Additional test:** `gridPathsPlain(10, 10)` is `48620` and takes 97,239 calls (also asserted above).

#### Improved approach: a cache keyed by the two numbers

The answer depends on the pair `(rows, cols)`. Store it under a key that names both numbers, with a separator between them.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of the function

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function gridPathsPlain(rows, cols) {
  steps += 1;
  if (rows === 1 || cols === 1) {
    return 1;
  }
  return gridPathsPlain(rows - 1, cols) + gridPathsPlain(rows, cols - 1);
}

function gridPathsWithCache(rows, cols) {
  const cache = new Map();

  function paths(currentRows, currentCols) {
    steps += 1; // one call, including the calls the cache answers
    if (currentRows === 1 || currentCols === 1) {
      return 1;
    }
    const key = currentRows + ',' + currentCols; // the comma keeps (1, 23) apart from (12, 3)
    if (cache.has(key)) {
      return cache.get(key);
    }
    const answer = paths(currentRows - 1, currentCols) + paths(currentRows, currentCols - 1);
    cache.set(key, answer);
    return answer;
  }

  return paths(rows, cols);
}

for (let rows = 1; rows <= 9; rows += 1) {
  for (let cols = 1; cols <= 9; cols += 1) {
    assert.equal(gridPathsWithCache(rows, cols), gridPathsPlain(rows, cols));
  }
}

assert.deepEqual(measure(() => gridPathsPlain(10, 10)), { answer: 48620, steps: 97239 });
assert.deepEqual(measure(() => gridPathsWithCache(10, 10)), { answer: 48620, steps: 163 });
assert.deepEqual(measure(() => gridPathsWithCache(3, 3)), { answer: 6, steps: 9 });
assert.deepEqual(measure(() => gridPathsWithCache(18, 18)), { answer: 2333606220, steps: 579 });
assert.equal('' + 1 + 23, '' + 12 + 3); // gluing without a separator would make two different grids share a key
console.log('Solution 32: all tests passed (cache)');
```

**Dry run of the improved approach:** `gridPathsWithCache(3, 3)`: the call for 2 x 3 computes 1 x 3 (base) and 2 x 2, which stores `"2,2" -> 2` and then `"2,3" -> 3`. The call for 3 x 2 then asks for 2 x 2: the cache answers (call 8) with no further calls, and the answer 6 is stored. 9 calls instead of 11.

**Time complexity of the improved approach:** O(rows × cols): each sub-grid is computed once, with at most 2 calls each (579 calls for 18 x 18).

**Space complexity of the improved approach:** O(rows × cols) auxiliary: one cache entry per sub-grid, and a recursion depth of at most `rows + cols`.

**Trade-offs:** 97,239 calls fall to 163, and for 18 x 18 the plain version would need about 4.7 billion calls while the cached one needs 579. The cost is memory for the cache and the care needed with the key: `currentRows + currentCols` (a sum) or a key without a separator would make different grids collide and silently return wrong answers.

### Solution 33: Nearby Repeat

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of items compared

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasNearbyRepeat(items, distance) {
  for (let index = 0; index < items.length; index += 1) {
    for (let other = index + 1; other < items.length && other - index <= distance; other += 1) {
      steps += 1;
      if (items[index] === items[other]) {
        return true;
      }
    }
  }
  return false;
}

assert.deepEqual(measure(() => hasNearbyRepeat([1, 2, 3, 1], 3)), { answer: true, steps: 3 });
assert.deepEqual(measure(() => hasNearbyRepeat([1, 2, 3, 1], 2)), { answer: false, steps: 5 });
assert.equal(hasNearbyRepeat([4, 4], 1), true);
assert.equal(hasNearbyRepeat([], 5), false); // edge case
assert.equal(hasNearbyRepeat([1, 0, 1, 1], 1), true); // additional test: the repeat is at the end
console.log('Solution 33: all tests passed (compare with the next few)');
```

**Approach:** For each item, compare it only with the next `distance` items (the inner loop stops when the gap exceeds `distance` or the list ends).

**Dry run:** `items = [1, 2, 3, 1]`, `distance = 2`.

| index | positions compared | equal pair? | steps so far |
|---|---|---|---|
| 0 | 1 (value 2), 2 (value 3) | no | 2 |
| 1 | 2 (value 3), 3 (value 1) | no | 4 |
| 2 | 3 (value 1) | no | 5 |
| 3 | none | no | 5 |

The loops end and the function returns `false`.

**Time complexity:** O(n × k) for `n` items and distance `k`, at most n × k comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or one item gives `false`. A repeat exactly `distance` apart counts.

**Additional test:** `hasNearbyRepeat([1, 0, 1, 1], 1)` is `true`, because the last two items are equal and adjacent (also asserted above).

#### Improved approach: remember the last position of each value

The closest earlier equal item is the **last** occurrence of the same value, so a map from value to its last position answers the question in one look-up.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair compared; fast: one item processed

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasNearbyRepeatBrute(items, distance) {
  for (let index = 0; index < items.length; index += 1) {
    for (let other = index + 1; other < items.length && other - index <= distance; other += 1) {
      steps += 1;
      if (items[index] === items[other]) {
        return true;
      }
    }
  }
  return false;
}

function hasNearbyRepeatFast(items, distance) {
  const lastSeen = new Map(); // value -> the last position where it appeared
  for (let index = 0; index < items.length; index += 1) {
    steps += 1;
    const item = items[index];
    if (lastSeen.has(item) && index - lastSeen.get(item) <= distance) {
      return true;
    }
    lastSeen.set(item, index); // always the most recent position
  }
  return false;
}

// Verification: 300 repeatable small lists against every distance from 1 to 6.
for (let seed = 0; seed < 300; seed += 1) {
  const items = [];
  for (let index = 0; index < seed % 9; index += 1) {
    items.push((seed * (index + 3) * 7) % 5);
  }
  for (let distance = 1; distance <= 6; distance += 1) {
    assert.equal(hasNearbyRepeatFast(items, distance), hasNearbyRepeatBrute(items, distance));
  }
}

const distinct = [];
for (let index = 0; index < 1000; index += 1) {
  distinct.push(index);
}
assert.deepEqual(measure(() => hasNearbyRepeatBrute(distinct, 500)), { answer: false, steps: 374750 });
assert.deepEqual(measure(() => hasNearbyRepeatFast(distinct, 500)), { answer: false, steps: 1000 });
assert.deepEqual(measure(() => hasNearbyRepeatBrute([4, 4], 1)), { answer: true, steps: 1 });
assert.deepEqual(measure(() => hasNearbyRepeatFast([4, 4], 1)), { answer: true, steps: 2 }); // tiny input: brute wins
console.log('Solution 33: all tests passed (last positions)');
```

**Dry run of the improved approach:** `[1, 2, 3, 1]`, `distance = 3`: index 0: `1` is new, store `1 -> 0`. Index 1: store `2 -> 1`. Index 2: store `3 -> 2`. Index 3: `1` was last seen at 0, and `3 - 0 = 3 <= 3`: return `true`.

**Time complexity of the improved approach:** O(n) on average, independent of the distance.

**Space complexity of the improved approach:** O(d) auxiliary for `d` distinct values.

**Trade-offs:** With 1,000 items and a distance of 500 the brute force makes 374,750 comparisons against 1,000 steps, and the gap widens with the distance. For a small distance (say 2 or 3) the brute force costs only a few comparisons per item and needs no memory, so it can be the better choice. Updating the map at every step, not only for the first occurrence, is the detail that makes it correct: an old position could be too far away while a newer one is near.

### Solution 34: Do the Bookings Clash

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of bookings tested

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bookingsClash(bookings) {
  for (let first = 0; first < bookings.length; first += 1) {
    for (let second = first + 1; second < bookings.length; second += 1) {
      steps += 1;
      const startsBeforeOtherEnds = bookings[first][0] < bookings[second][1];
      const otherStartsBeforeEnds = bookings[second][0] < bookings[first][1];
      if (startsBeforeOtherEnds && otherStartsBeforeEnds) {
        return true;
      }
    }
  }
  return false;
}

assert.deepEqual(measure(() => bookingsClash([[1, 3], [3, 5], [6, 8]])), { answer: false, steps: 3 });
assert.deepEqual(measure(() => bookingsClash([[1, 4], [3, 5]])), { answer: true, steps: 1 });
assert.equal(bookingsClash([]), false); // edge case
assert.equal(bookingsClash([[1, 10], [2, 3]]), true); // additional test: one booking inside another
assert.equal(bookingsClash([[6, 8], [1, 3], [3, 5]]), false); // order does not matter
console.log('Solution 34: all tests passed (all pairs)');
```

**Approach:** Two bookings overlap when each one starts before the other one ends. Test every pair; touching bookings (`end` equal to the next `start`) pass the test, because `3 < 3` is false.

**Dry run:** `[[1, 4], [3, 5]]`: first = 0, second = 1: `1 < 5` is true and `3 < 4` is true, so they overlap: return `true` after 1 step.

**Time complexity:** O(n²) for `n` bookings in the worst case (no clash).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No bookings or one booking: no clash. Touching bookings: no clash.

**Additional test:** `bookingsClash([[1, 10], [2, 3]])` is `true` (also asserted above).

#### Improved approach: sort by start, compare neighbours

After sorting by start time, if some booking overlaps an earlier one, it also overlaps the booking right before it (that one starts no earlier than the earlier booking, which still ends after this booking starts). So it is enough to compare each booking with its predecessor.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair tested; fast: one comparison made by the sort or one neighbour test

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bookingsClashBrute(bookings) {
  for (let first = 0; first < bookings.length; first += 1) {
    for (let second = first + 1; second < bookings.length; second += 1) {
      steps += 1;
      if (bookings[first][0] < bookings[second][1] && bookings[second][0] < bookings[first][1]) {
        return true;
      }
    }
  }
  return false;
}

function bookingsClashFast(bookings) {
  const ordered = bookings.slice().sort((a, b) => {
    steps += 1; // one comparison made by the sort
    return a[0] - b[0];
  });
  for (let index = 1; index < ordered.length; index += 1) {
    steps += 1;
    if (ordered[index][0] < ordered[index - 1][1]) {
      return true;
    }
  }
  return false;
}

// Verification: 400 repeatable small sets of bookings.
for (let seed = 0; seed < 400; seed += 1) {
  const bookings = [];
  for (let index = 0; index < seed % 6; index += 1) {
    const start = (seed * (index + 3) * 7) % 9;
    const length = 1 + ((seed + index * 5) % 3);
    bookings.push([start, start + length]);
  }
  const copy = JSON.stringify(bookings);
  assert.equal(bookingsClashFast(bookings), bookingsClashBrute(bookings));
  assert.equal(JSON.stringify(bookings), copy); // the input order was not changed
}

const slots = [];
for (let index = 0; index < 1000; index += 1) {
  slots.push([index * 2, index * 2 + 1]);
}
const slow = measure(() => bookingsClashBrute(slots));
const fast = measure(() => bookingsClashFast(slots));
assert.deepEqual(slow, { answer: false, steps: 499500 });
assert.equal(fast.answer, false);
assert.ok(fast.steps < slow.steps / 100); // the exact count depends on the engine's sort
assert.equal(bookingsClashFast([[6, 8], [1, 3], [3, 5]]), false);
console.log('Solution 34: all tests passed (sorted neighbours)');
```

**Dry run of the improved approach:** `[[6, 8], [1, 3], [3, 5]]` sorted by start is `[[1, 3], [3, 5], [6, 8]]`. Neighbour 1: `3 < 3`? No. Neighbour 2: `6 < 5`? No. No clash: `false`.

**Time complexity of the improved approach:** O(n log n) for the sort plus O(n) for the neighbour pass.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy (the input stays untouched).

**Trade-offs:** For 1,000 bookings the brute force makes 499,500 tests and the sorted version a few thousand comparisons, at the cost of a copy. Sorting is a precondition for the neighbour argument, so the cost of the sort must be counted. The brute force wins when a clash exists among the first pairs (1 step against the sort's full cost). Phase 7 returns to this idea as a whole pattern for intervals.

### Solution 35: Count Elements With a Successor

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one number compared while looking for a successor

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countWithSuccessor(numbers) {
  let count = 0;
  for (const number of numbers) {
    for (const other of numbers) {
      steps += 1;
      if (other === number + 1) {
        count += 1;
        break; // one successor is enough
      }
    }
  }
  return count;
}

assert.deepEqual(measure(() => countWithSuccessor([1, 2, 3])), { answer: 2, steps: 8 });
assert.equal(countWithSuccessor([1, 1, 3, 3, 5, 5, 7, 7]), 0);
assert.equal(countWithSuccessor([1, 1, 2]), 2); // both 1s count
assert.equal(countWithSuccessor([]), 0); // edge case
assert.equal(countWithSuccessor([1, 3, 2, 3, 5, 0]), 3); // additional test: 0, 1 and 2 have successors
console.log('Solution 35: all tests passed (scan for each)');
```

**Approach:** For every number, scan the list for a number equal to `number + 1`. The first one found is enough (`break`), and the number counts once.

**Dry run:** `numbers = [1, 2, 3]`.

| number | compared with | successor found? | count after | steps so far |
|---|---|---|---|---|
| 1 | 1, 2 | yes (2) | 1 | 2 |
| 2 | 1, 2, 3 | yes (3) | 2 | 5 |
| 3 | 1, 2, 3 | no (no 4) | 2 | 8 |

**Time complexity:** O(n²) for `n` numbers in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives 0. Repeats count once per occurrence.

**Additional test:** `countWithSuccessor([1, 3, 2, 3, 5, 0])` is `3` (also asserted above).

#### Improved approach: a Set of the numbers present

Put every number into a set first. Then "does `number + 1` exist?" is one look-up, and looping over the original list keeps the repeats.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one comparison; fast: one set insert or one look-up

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countWithSuccessorBrute(numbers) {
  let count = 0;
  for (const number of numbers) {
    for (const other of numbers) {
      steps += 1;
      if (other === number + 1) {
        count += 1;
        break;
      }
    }
  }
  return count;
}

function countWithSuccessorFast(numbers) {
  const present = new Set();
  for (const number of numbers) {
    steps += 1;
    present.add(number);
  }
  let count = 0;
  for (const number of numbers) {
    steps += 1;
    if (present.has(number + 1)) {
      count += 1;
    }
  }
  return count;
}

// Verification: 300 repeatable small lists with repeats and negative numbers.
for (let seed = 0; seed < 300; seed += 1) {
  const numbers = [];
  for (let index = 0; index < seed % 9; index += 1) {
    numbers.push(((seed * (index + 3) * 7) % 7) - 3);
  }
  assert.equal(countWithSuccessorFast(numbers), countWithSuccessorBrute(numbers));
}

const ascending = [];
const evens = [];
for (let index = 0; index < 1000; index += 1) {
  ascending.push(index);
  evens.push(index * 2);
}
assert.deepEqual(measure(() => countWithSuccessorBrute(ascending)), { answer: 999, steps: 501499 });
assert.deepEqual(measure(() => countWithSuccessorFast(ascending)), { answer: 999, steps: 2000 });
assert.deepEqual(measure(() => countWithSuccessorBrute(evens)), { answer: 0, steps: 1000000 }); // worst case for the scan
assert.deepEqual(measure(() => countWithSuccessorFast(evens)), { answer: 0, steps: 2000 });
assert.deepEqual(measure(() => countWithSuccessorFast([1, 2, 3])), { answer: 2, steps: 6 });
console.log('Solution 35: all tests passed (set)');
```

**Dry run of the improved approach:** `[1, 2, 3]`: three steps build `{1, 2, 3}`. Then `1`: `2` is present (count 1). `2`: `3` is present (count 2). `3`: `4` is absent. Six steps in total, answer 2.

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(d) auxiliary for `d` distinct numbers.

**Trade-offs:** For numbers with no successors the scan needs the full n × n comparisons (1,000,000 for 1,000 numbers) while the set version needs 2,000, for O(n) extra memory. The scan's early exit makes it cheaper on tiny or favourable lists (8 steps against 6 for `[1, 2, 3]`). Looping over the original list, not over the set, is what keeps repeated numbers counted separately.

### Solution 36: Vowel Queries

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one character looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function isVowel(character) {
  return 'aeiou'.includes(character);
}

function countVowelsInRanges(text, ranges) {
  const counts = [];
  for (const range of ranges) {
    let count = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1;
      if (isVowel(text[index])) {
        count += 1;
      }
    }
    counts.push(count);
  }
  return counts;
}

const ranges = [[0, 2], [3, 8], [0, 8]];
assert.deepEqual(measure(() => countVowelsInRanges('education', ranges)), { answer: [2, 3, 5], steps: 18 });
assert.deepEqual(countVowelsInRanges('xyz', [[0, 2]]), [0]);
assert.deepEqual(countVowelsInRanges('', []), []); // edge case
assert.deepEqual(countVowelsInRanges('aeiou', [[0, 4], [2, 2]]), [5, 1]); // additional test: only vowels
console.log('Solution 36: all tests passed (check each range)');
```

**Approach:** For each question, look at every character of its range and count the vowels. Overlapping questions look at the same characters again.

**Dry run:** `text = 'education'`.

| range | characters | vowels | count | steps so far |
|---|---|---|---|---|
| [0, 2] | e, d, u | e, u | 2 | 3 |
| [3, 8] | c, a, t, i, o, n | a, i, o | 3 | 9 |
| [0, 8] | all nine | e, u, a, i, o | 5 | 18 |

**Time complexity:** O(n × q) for a text of `n` characters and `q` questions in the worst case.

**Space complexity:** O(1) auxiliary besides the output.

**Edge cases:** No questions gives `[]`. A text without vowels gives zeros.

**Additional test:** `countVowelsInRanges('aeiou', [[0, 4], [2, 2]])` is `[5, 1]` (also asserted above).

#### Improved approach: a prefix table of vowel counts

`prefix[i]` is the number of vowels among the first `i` characters. A range then costs one subtraction.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one character checked; fast: one character tallied or one subtraction

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function isVowel(character) {
  return 'aeiou'.includes(character);
}

function countVowelsBrute(text, ranges) {
  const counts = [];
  for (const range of ranges) {
    let count = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1;
      if (isVowel(text[index])) {
        count += 1;
      }
    }
    counts.push(count);
  }
  return counts;
}

function countVowelsFast(text, ranges) {
  const prefix = [0];
  for (let index = 0; index < text.length; index += 1) {
    steps += 1;
    prefix.push(prefix[index] + (isVowel(text[index]) ? 1 : 0));
  }
  const counts = [];
  for (const range of ranges) {
    steps += 1;
    counts.push(prefix[range[1] + 1] - prefix[range[0]]);
  }
  return counts;
}

// Verification: every range of several small texts.
for (const text of ['', 'a', 'xyz', 'education', 'banana', 'rhythm', 'queueing']) {
  const everyRange = [];
  for (let from = 0; from < text.length; from += 1) {
    for (let to = from; to < text.length; to += 1) {
      everyRange.push([from, to]);
    }
  }
  assert.deepEqual(countVowelsFast(text, everyRange), countVowelsBrute(text, everyRange));
}

let longText = '';
const questions = [];
for (let index = 0; index < 1000; index += 1) {
  longText += 'abcde'[index % 5];
  questions.push([0, 999]);
}
assert.equal(measure(() => countVowelsBrute(longText, questions)).steps, 1000000);
assert.equal(measure(() => countVowelsFast(longText, questions)).steps, 2000);
assert.deepEqual(measure(() => countVowelsFast('education', [[0, 2], [3, 8], [0, 8]])), { answer: [2, 3, 5], steps: 12 });
console.log('Solution 36: all tests passed (prefix counts)');
```

**Dry run of the improved approach:** for `education` the prefix table is `[0, 1, 1, 2, 2, 3, 3, 4, 5, 5]` (a vowel at positions 0, 2, 4, 6 and 7 adds 1). Range `[3, 8]`: `prefix[9] - prefix[3] = 5 - 2 = 3`. Range `[0, 2]`: `prefix[3] - prefix[0] = 2`. Range `[0, 8]`: `5 - 0 = 5`. Nine table steps plus three questions: 12.

**Time complexity of the improved approach:** O(n + q).

**Space complexity of the improved approach:** O(n) auxiliary for the table of `n + 1` counts.

**Trade-offs:** The same table idea that sums numbers also counts characters of a kind: 1,000,000 steps fall to 2,000 for 1,000 questions over 1,000 characters. The table costs O(n) memory and pays only for many questions over a text that does not change. For one question the loop is cheaper by a small margin.

### Solution 37: Sort Once, Ask Many

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison made by the sort

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function kthSmallestAnswers(numbers, positions) {
  const answers = [];
  for (const position of positions) {
    const ordered = numbers.slice().sort((a, b) => {
      steps += 1;
      return a - b;
    });
    answers.push(ordered[position - 1]);
  }
  return answers;
}

const numbers = [9, 2, 7, 2, 5];
assert.deepEqual(kthSmallestAnswers(numbers, [1, 2, 5]), [2, 2, 9]);
assert.deepEqual(numbers, [9, 2, 7, 2, 5]); // the input was not changed
assert.deepEqual(kthSmallestAnswers([4], [1, 1]), [4, 4]);
assert.deepEqual(kthSmallestAnswers([3, 1, 2], []), []); // edge case: no questions
assert.deepEqual(kthSmallestAnswers([5, 1, 4], [3, 1]), [5, 1]); // additional test: the order of questions is kept
console.log('Solution 37: all tests passed (sort per question)');
```

**Approach:** For every question, sort a fresh copy of the numbers and read position `k - 1`. It is correct, but it repeats the same sort for every question.

**Dry run:** `numbers = [9, 2, 7, 2, 5]`, `positions = [1, 2, 5]`.

| question k | sorted copy | answer at position k - 1 |
|---|---|---|
| 1 | 2, 2, 5, 7, 9 | 2 |
| 2 | 2, 2, 5, 7, 9 | 2 |
| 5 | 2, 2, 5, 7, 9 | 9 |

The sort is identical each time.

**Time complexity:** O(q × n log n) for `q` questions over `n` numbers.

**Space complexity:** O(n) auxiliary for one sorted copy at a time.

**Edge cases:** No questions gives `[]` (no sort at all). `k` equal to the length reads the largest number.

**Additional test:** `kthSmallestAnswers([5, 1, 4], [3, 1])` is `[5, 1]` (also asserted above).

#### Improved approach: sort once

Sorting does not depend on the question. Do it once before the loop, then each question is a position look-up.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one comparison made by the sort, or one position read

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function kthSmallestBrute(numbers, positions) {
  const answers = [];
  for (const position of positions) {
    const ordered = numbers.slice().sort((a, b) => {
      steps += 1;
      return a - b;
    });
    answers.push(ordered[position - 1]);
  }
  return answers;
}

function kthSmallestFast(numbers, positions) {
  const ordered = numbers.slice().sort((a, b) => {
    steps += 1;
    return a - b;
  });
  const answers = [];
  for (const position of positions) {
    steps += 1;
    answers.push(ordered[position - 1]);
  }
  return answers;
}

// Verification: 200 repeatable small lists, every position from 1 to the length.
for (let seed = 0; seed < 200; seed += 1) {
  const list = [];
  for (let index = 0; index < 1 + (seed % 8); index += 1) {
    list.push(((seed * (index + 3) * 7) % 9) - 4);
  }
  const everyPosition = [];
  for (let position = 1; position <= list.length; position += 1) {
    everyPosition.push(position);
  }
  assert.deepEqual(kthSmallestFast(list, everyPosition), kthSmallestBrute(list, everyPosition));
}

const many = [];
const questions = [];
for (let index = 0; index < 1000; index += 1) {
  many.push((index * 7919) % 1000);
}
for (let position = 1; position <= 100; position += 1) {
  questions.push(position * 10);
}
const oneSort = measure(() => kthSmallestFast(many, [])).steps; // the cost of a single sort
const slow = measure(() => kthSmallestBrute(many, questions));
const fast = measure(() => kthSmallestFast(many, questions));
assert.deepEqual(fast.answer, slow.answer);
assert.equal(slow.steps, questions.length * oneSort); // one identical sort per question
assert.equal(fast.steps, oneSort + questions.length); // one sort plus one read per question
console.log('Solution 37: all tests passed (sort once)');
```

**Dry run of the improved approach:** `[9, 2, 7, 2, 5]` is sorted once into `[2, 2, 5, 7, 9]`. The questions 1, 2 and 5 read positions 0, 1 and 4: `2`, `2`, `9`.

**Time complexity of the improved approach:** O(n log n + q): one sort, then one read per question.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** With 100 questions the brute force repeats the same sort 100 times (about 850,000 comparisons for 1,000 numbers) and the improved version sorts once (about 8,600 steps in total). The test is written so that it does not depend on the engine: the brute force costs exactly `q` sorts and the fast version exactly one sort plus `q` reads. With a single question the two versions cost the same.

### Solution 38: Closest Pair of Words

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair of positions examined

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function closestWordDistance(words, first, second) {
  let best = -1;
  for (let firstIndex = 0; firstIndex < words.length; firstIndex += 1) {
    for (let secondIndex = 0; secondIndex < words.length; secondIndex += 1) {
      steps += 1;
      if (words[firstIndex] === first && words[secondIndex] === second) {
        const gap = Math.abs(firstIndex - secondIndex);
        if (best === -1 || gap < best) {
          best = gap;
        }
      }
    }
  }
  return best;
}

const sample = ['a', 'b', 'c', 'a', 'd', 'b'];
assert.deepEqual(measure(() => closestWordDistance(sample, 'a', 'b')), { answer: 1, steps: 36 });
assert.equal(closestWordDistance(['x', 'y'], 'x', 'z'), -1);
assert.equal(closestWordDistance([], 'a', 'b'), -1); // edge case
assert.equal(closestWordDistance(['a', 'c', 'c', 'b'], 'b', 'a'), 3); // additional test: the order of the two words does not matter
console.log('Solution 38: all tests passed (all pairs of positions)');
```

**Approach:** Try every pair of positions. Whenever one holds `first` and the other holds `second`, measure their distance and keep the smallest.

**Dry run:** `['a', 'b', 'c', 'a', 'd', 'b']`, `first = 'a'`, `second = 'b'`. Of the 36 pairs visited, only four hold an `a` and a `b`:

| position of a | position of b | distance | best after |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 0 | 5 | 5 | 1 |
| 3 | 1 | 2 | 1 |
| 3 | 5 | 2 | 1 |

**Time complexity:** O(n²) for `n` words: n × n pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A word that does not appear leaves `best` at `-1`. An empty list gives `-1`.

**Additional test:** `closestWordDistance(['a', 'c', 'c', 'b'], 'b', 'a')` is `3` (also asserted above).

#### Improved approach: one pass, remembering the last position of each word

At any position holding `second`, the nearest earlier `first` is the most recent one, so remember only the last position of each word.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair of positions; fast: one word looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function closestWordDistanceBrute(words, first, second) {
  let best = -1;
  for (let firstIndex = 0; firstIndex < words.length; firstIndex += 1) {
    for (let secondIndex = 0; secondIndex < words.length; secondIndex += 1) {
      steps += 1;
      if (words[firstIndex] === first && words[secondIndex] === second) {
        const gap = Math.abs(firstIndex - secondIndex);
        if (best === -1 || gap < best) {
          best = gap;
        }
      }
    }
  }
  return best;
}

function closestWordDistanceFast(words, first, second) {
  let lastFirst = -1;
  let lastSecond = -1;
  let best = -1;
  for (let index = 0; index < words.length; index += 1) {
    steps += 1;
    if (words[index] === first) {
      lastFirst = index;
      if (lastSecond !== -1 && (best === -1 || index - lastSecond < best)) {
        best = index - lastSecond;
      }
    } else if (words[index] === second) {
      lastSecond = index;
      if (lastFirst !== -1 && (best === -1 || index - lastFirst < best)) {
        best = index - lastFirst;
      }
    }
  }
  return best;
}

// Verification: 300 repeatable word lists against five word pairs, including a missing word.
const wordPairs = [['a', 'b'], ['b', 'a'], ['a', 'c'], ['c', 'b'], ['a', 'z']];
for (let seed = 0; seed < 300; seed += 1) {
  const words = [];
  for (let index = 0; index < seed % 9; index += 1) {
    words.push('abc'[(seed * (index + 3) * 7) % 3]);
  }
  for (const pair of wordPairs) {
    assert.equal(closestWordDistanceFast(words, pair[0], pair[1]), closestWordDistanceBrute(words, pair[0], pair[1]));
  }
}

const text = [];
for (let index = 0; index < 1000; index += 1) {
  text.push(index === 0 ? 'a' : index === 999 ? 'b' : 'w');
}
assert.deepEqual(measure(() => closestWordDistanceBrute(text, 'a', 'b')), { answer: 999, steps: 1000000 });
assert.deepEqual(measure(() => closestWordDistanceFast(text, 'a', 'b')), { answer: 999, steps: 1000 });
assert.deepEqual(measure(() => closestWordDistanceFast(['a', 'b', 'c', 'a', 'd', 'b'], 'a', 'b')), { answer: 1, steps: 6 });
console.log('Solution 38: all tests passed (last positions)');
```

**Dry run of the improved approach:** `['a', 'b', 'c', 'a', 'd', 'b']`.

| index | word | lastFirst | lastSecond | best |
|---|---|---|---|---|
| 0 | a | 0 | -1 | -1 |
| 1 | b | 0 | 1 | 1 (1 - 0) |
| 2 | c | 0 | 1 | 1 |
| 3 | a | 3 | 1 | 1 (3 - 1 = 2, not smaller) |
| 4 | d | 3 | 1 | 1 |
| 5 | b | 3 | 5 | 1 (5 - 3 = 2, not smaller) |

**Time complexity of the improved approach:** O(n): one step per word.

**Space complexity of the improved approach:** O(1) auxiliary: two positions and a best.

**Trade-offs:** 1,000,000 steps fall to 1,000, with no extra memory. The price is the insight that only the most recent position of the other word can matter, which is easy to get wrong (for example, by forgetting to test in both directions), and the verification over 1,500 combinations guards against that. For ten words the brute force is just as good.

### Solution 39: Find the Celebrity

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one look-up in the table knows

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function findCelebrity(knows) {
  const n = knows.length;
  for (let candidate = 0; candidate < n; candidate += 1) {
    let isCelebrity = true;
    for (let other = 0; other < n && isCelebrity; other += 1) {
      if (other !== candidate) {
        steps += 2; // knows[candidate][other] and knows[other][candidate]
        if (knows[candidate][other] || !knows[other][candidate]) {
          isCelebrity = false;
        }
      }
    }
    if (isCelebrity) {
      return candidate;
    }
  }
  return -1;
}

const party = [[false, true, true], [false, false, true], [false, false, false]];
assert.deepEqual(measure(() => findCelebrity(party)), { answer: 2, steps: 10 });
assert.equal(findCelebrity([[false, true], [true, false]]), -1);
assert.equal(findCelebrity([[false]]), 0); // edge case: a single person
const fourPeople = [
  [false, true, true, false],
  [false, false, true, true],
  [false, false, false, false],
  [true, false, true, false],
];
assert.equal(findCelebrity(fourPeople), 2); // additional test: the celebrity is in the middle
console.log('Solution 39: all tests passed (check everyone)');
```

**Approach:** For each candidate, check every other person: the candidate must not know them, and they must know the candidate. A single failure disqualifies the candidate (the inner loop stops). The first candidate who survives is the celebrity.

**Dry run:** `party` above (person 0 knows 1 and 2; person 1 knows 2; person 2 knows nobody).

| candidate | other | candidate knows other? | other knows candidate? | result | steps so far |
|---|---|---|---|---|---|
| 0 | 1 | yes | (not needed) | fails | 2 |
| 1 | 0 | no | yes | passes | 4 |
| 1 | 2 | yes | (not needed) | fails | 6 |
| 2 | 0 | no | yes | passes | 8 |
| 2 | 1 | no | yes | passes: celebrity | 10 |

Each pair costs 2 steps, because the code counts both look-ups before it tests either.

**Time complexity:** O(n²) for `n` people in the worst case (each non-celebrity survives many checks before failing).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Everyone knows everyone: no celebrity (-1). One person: the celebrity.

**Additional test:** the four-person table has person 2 as the celebrity (also asserted above).

#### Improved approach: eliminate candidates in one pass, then verify

Ask "does the candidate know this person?" The answer eliminates one of the two: if yes, the candidate is not a celebrity; if no, the other person is not. After one pass of `n - 1` questions a single candidate is left, and one verification pass confirms or rejects it.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one look-up in the table knows

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function findCelebrityBrute(knows) {
  const n = knows.length;
  for (let candidate = 0; candidate < n; candidate += 1) {
    let isCelebrity = true;
    for (let other = 0; other < n && isCelebrity; other += 1) {
      if (other !== candidate) {
        steps += 2;
        if (knows[candidate][other] || !knows[other][candidate]) {
          isCelebrity = false;
        }
      }
    }
    if (isCelebrity) {
      return candidate;
    }
  }
  return -1;
}

function findCelebrityFast(knows) {
  const n = knows.length;
  if (n === 0) {
    return -1;
  }
  let candidate = 0;
  for (let other = 1; other < n; other += 1) {
    steps += 1;
    if (knows[candidate][other]) {
      candidate = other; // the old candidate knows someone, so it cannot be the celebrity
    }
  }
  for (let other = 0; other < n; other += 1) {
    if (other !== candidate) {
      steps += 2;
      if (knows[candidate][other] || !knows[other][candidate]) {
        return -1;
      }
    }
  }
  return candidate;
}

// Verification: 500 repeatable tables for 1 to 5 people; some have a celebrity, most do not.
let withCelebrity = 0;
for (let seed = 0; seed < 500; seed += 1) {
  const n = 1 + (seed % 5);
  const knows = [];
  for (let a = 0; a < n; a += 1) {
    const row = [];
    for (let b = 0; b < n; b += 1) {
      row.push(a !== b && ((seed >> ((a * n + b) % 14)) & 1) === 1); // pseudo-random bits from the seed
    }
    knows.push(row);
  }
  const expected = findCelebrityBrute(knows);
  assert.equal(findCelebrityFast(knows), expected);
  if (expected !== -1) {
    withCelebrity += 1;
  }
}
assert.ok(withCelebrity > 50); // the check really included tables that have a celebrity

// A chain: everybody knows only the people with a higher number, so the last person is the celebrity.
const chain = [];
for (let a = 0; a < 1000; a += 1) {
  const row = [];
  for (let b = 0; b < 1000; b += 1) {
    row.push(a < b);
  }
  chain.push(row);
}
assert.deepEqual(measure(() => findCelebrityBrute(chain)), { answer: 999, steps: 1000998 });
assert.deepEqual(measure(() => findCelebrityFast(chain)), { answer: 999, steps: 2997 });
assert.deepEqual(measure(() => findCelebrityFast([[false, true, true], [false, false, true], [false, false, false]])), { answer: 2, steps: 6 });
console.log('Solution 39: all tests passed (elimination)');
```

**Dry run of the improved approach:** `party` above. Candidate 0. Other 1: person 0 knows person 1, so the candidate becomes 1. Other 2: person 1 knows person 2, so the candidate becomes 2 (2 steps). Verify candidate 2: with person 0, `knows[2][0]` is false and `knows[0][2]` is true; with person 1, `knows[2][1]` is false and `knows[1][2]` is true (4 steps). Total 6; the celebrity is 2.

**Time complexity of the improved approach:** O(n): `n - 1` elimination steps and at most `2(n - 1)` verification look-ups, so about 3n.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** In the chain table above the brute force needs about a million look-ups and the improved version 2,997. The brute force's early exit makes it fast on many tables (the first checked pair often disqualifies a candidate), but it has no guarantee: some tables defeat it. The elimination method always does about 3n look-ups, and its correctness rests on the argument that each question removes exactly one person, which the exhaustive comparison with the brute force on small tables supports.

### Solution 40: Hidden Loops in Spread

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one item written into an array (counting the items a spread copies)

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function keepEvenNumbers(numbers) {
  let result = [];
  for (const number of numbers) {
    if (number % 2 === 0) {
      steps += result.length + 1; // the spread copies every old item, then the new one is added
      result = [...result, number];
    }
  }
  return result;
}

const numbers = [1, 2, 3, 4, 6];
assert.deepEqual(measure(() => keepEvenNumbers(numbers)), { answer: [2, 4, 6], steps: 6 });
assert.deepEqual(numbers, [1, 2, 3, 4, 6]); // the input was not changed
assert.deepEqual(keepEvenNumbers([1, 3]), []);
assert.deepEqual(keepEvenNumbers([]), []); // edge case
assert.deepEqual(measure(() => keepEvenNumbers([2, 2, 2])), { answer: [2, 2, 2], steps: 6 }); // additional test: 1 + 2 + 3 writes
console.log('Solution 40: all tests passed (spread)');
```

**Approach:** The straightforward draft makes a new array on every even number: `[...result, number]` copies all of `result` and then adds the new item. It is correct, but the `k`-th even number costs `k` writes.

**Dry run:** `numbers = [1, 2, 3, 4, 6]`.

| number | even? | writes in this step | result after | steps so far |
|---|---|---|---|---|
| 1 | no | 0 | [] | 0 |
| 2 | yes | 0 copied + 1 new = 1 | [2] | 1 |
| 3 | no | 0 | [2] | 1 |
| 4 | yes | 1 copied + 1 new = 2 | [2, 4] | 3 |
| 6 | yes | 2 copied + 1 new = 3 | [2, 4, 6] | 6 |

**Time complexity:** O(n + m²) for `n` numbers of which `m` are even: the scan is `n` steps, but the copies sum to m × (m + 1) / 2 writes.

**Space complexity:** O(m) for the result, plus a temporary copy of up to `m` items at each step.

**Edge cases:** No even numbers gives `[]` and no writes. All numbers even is the worst case for the spread.

**Additional test:** `keepEvenNumbers([2, 2, 2])` takes 1 + 2 + 3 = 6 writes (also asserted above).

#### Improved approach: add to the same array with `push`

`push` adds one item to the end of the existing array and copies nothing.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one item written into an array

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function keepEvenNumbersSpread(numbers) {
  let result = [];
  for (const number of numbers) {
    if (number % 2 === 0) {
      steps += result.length + 1;
      result = [...result, number];
    }
  }
  return result;
}

function keepEvenNumbersPush(numbers) {
  const result = [];
  for (const number of numbers) {
    if (number % 2 === 0) {
      steps += 1; // one write
      result.push(number);
    }
  }
  return result;
}

// Verification: 200 repeatable small lists, with negative numbers and zero.
for (let seed = 0; seed < 200; seed += 1) {
  const numbers = [];
  for (let index = 0; index < seed % 9; index += 1) {
    numbers.push(((seed * (index + 3) * 7) % 11) - 5);
  }
  const copy = numbers.slice();
  assert.deepEqual(keepEvenNumbersPush(numbers), keepEvenNumbersSpread(numbers));
  assert.deepEqual(numbers, copy);
}

const upToThousand = [];
for (let index = 0; index < 1000; index += 1) {
  upToThousand.push(index);
}
assert.equal(measure(() => keepEvenNumbersSpread(upToThousand)).steps, 125250); // 500 evens: 500 * 501 / 2
assert.equal(measure(() => keepEvenNumbersPush(upToThousand)).steps, 500);
assert.deepEqual(measure(() => keepEvenNumbersPush([1, 2, 3, 4, 6])), { answer: [2, 4, 6], steps: 3 });
console.log('Solution 40: all tests passed (push)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4, 6]`: 1 is odd, skip. 2 is even, `push` writes it (1). 3 is odd. 4 is even, `push` (2). 6 is even, `push` (3). The array is `[2, 4, 6]` after 3 writes, against 6 with the spread.

**Time complexity of the improved approach:** O(n): one write per even number (`push` is amortized O(1)).

**Space complexity of the improved approach:** O(m) for the result array, with no extra temporary copies.

**Trade-offs:** For 500 even numbers the spread version makes 125,250 writes and `push` makes 500. The step counts here are a model (one write per copied item), but the cost is real: the engine does copy those items, and for 100,000 items the difference is the gap between a blink and many seconds. The spread syntax is fine for a one-off copy; inside a loop it is a hidden loop. The same applies to `concat`, `slice` and `indexOf` called inside loops.

### Solution 41: Catch the Bad Optimization

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one list built or one list tested

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasRepeatSlow(list) {
  for (let first = 0; first < list.length; first += 1) {
    for (let second = first + 1; second < list.length; second += 1) {
      if (list[first] === list[second]) {
        return true;
      }
    }
  }
  return false;
}

// A flawed "optimization": it only compares neighbours.
function hasRepeatNeighbours(list) {
  for (let index = 1; index < list.length; index += 1) {
    if (list[index] === list[index - 1]) {
      return true;
    }
  }
  return false;
}

// Builds every list in memory: shorter lists first, dictionary order within one length.
function everyList(maxLength, maxValue) {
  const lists = [];
  const choices = maxValue + 1;
  for (let length = 0; length <= maxLength; length += 1) {
    for (let code = 0; code < choices ** length; code += 1) {
      const list = new Array(length).fill(0);
      let rest = code;
      for (let slot = length - 1; slot >= 0; slot -= 1) {
        list[slot] = rest % choices; // the last slot changes fastest
        rest = Math.floor(rest / choices);
      }
      steps += 1;
      lists.push(list);
    }
  }
  return lists;
}

function smallestFailingList(slowFn, fastFn, maxLength, maxValue) {
  const lists = everyList(maxLength, maxValue);
  for (const list of lists) {
    steps += 1;
    if (JSON.stringify(slowFn(list)) !== JSON.stringify(fastFn(list))) {
      return list;
    }
  }
  return null;
}

assert.deepEqual(measure(() => smallestFailingList(hasRepeatSlow, hasRepeatNeighbours, 4, 3)), { answer: [0, 1, 0], steps: 367 });
assert.deepEqual(measure(() => smallestFailingList(hasRepeatSlow, hasRepeatSlow, 4, 3)), { answer: null, steps: 682 });
assert.deepEqual(smallestFailingList(hasRepeatSlow, () => true, 3, 1), []); // edge case: the empty list fails first
const shortLength = (list) => (list.length > 2 ? 2 : list.length); // wrong for lists of three or more
assert.deepEqual(smallestFailingList((list) => list.length, shortLength, 3, 1), [0, 0, 0]); // additional test
console.log('Solution 41: all tests passed (build everything first)');
```

**Approach:** Build every list, then test them in order and return the first failure. Because the lists are in order of length and then dictionary order, the first failure is the smallest. The price: all the lists exist in memory at once, and all of them are built even when the failure is found early.

**Dry run:** `smallestFailingList(hasRepeatSlow, hasRepeatNeighbours, 4, 3)`; the lists in order start `[]`, `[0]`, `[1]`, `[2]`, `[3]`, `[0, 0]`, ... The functions agree on all lists of length 0 to 2 (a repeat in two items is always adjacent). In length 3 the order is `[0, 0, 0]` (both true), `[0, 0, 1]`, `[0, 0, 2]`, `[0, 0, 3]` (all true), then `[0, 1, 0]`: slow says `true` (two 0s), neighbours says `false`. That is the 26th list. 341 lists are built and 26 tested: 367 steps.

**Time complexity:** O(total lists × list length) to build and test, where the total is `(choices ** (maxLength + 1) - 1) / (choices - 1)` for `choices = maxValue + 1` of at least 2.

**Space complexity:** O(total lists × list length): all lists are stored.

**Edge cases:** Agreeing functions return `null`. Functions that disagree on the empty list return `[]`.

**Additional test:** with `shortLength`, the smallest failing list is `[0, 0, 0]` (also asserted above).

#### Improved approach: build one list at a time and stop at the first failure

Generate each list, test it, and drop it. Nothing is stored, and the search ends at the first counterexample.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one list built or tested; fast: one list built and tested counts as 2

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function hasRepeatSlow(list) {
  for (let first = 0; first < list.length; first += 1) {
    for (let second = first + 1; second < list.length; second += 1) {
      if (list[first] === list[second]) {
        return true;
      }
    }
  }
  return false;
}

function hasRepeatNeighbours(list) {
  for (let index = 1; index < list.length; index += 1) {
    if (list[index] === list[index - 1]) {
      return true;
    }
  }
  return false;
}

function everyList(maxLength, maxValue) {
  const lists = [];
  const choices = maxValue + 1;
  for (let length = 0; length <= maxLength; length += 1) {
    for (let code = 0; code < choices ** length; code += 1) {
      const list = new Array(length).fill(0);
      let rest = code;
      for (let slot = length - 1; slot >= 0; slot -= 1) {
        list[slot] = rest % choices;
        rest = Math.floor(rest / choices);
      }
      steps += 1;
      lists.push(list);
    }
  }
  return lists;
}

function smallestFailingListBrute(slowFn, fastFn, maxLength, maxValue) {
  const lists = everyList(maxLength, maxValue);
  for (const list of lists) {
    steps += 1;
    if (JSON.stringify(slowFn(list)) !== JSON.stringify(fastFn(list))) {
      return list;
    }
  }
  return null;
}

function smallestFailingListFast(slowFn, fastFn, maxLength, maxValue) {
  const choices = maxValue + 1;
  for (let length = 0; length <= maxLength; length += 1) {
    for (let code = 0; code < choices ** length; code += 1) {
      const list = new Array(length).fill(0);
      let rest = code;
      for (let slot = length - 1; slot >= 0; slot -= 1) {
        list[slot] = rest % choices;
        rest = Math.floor(rest / choices);
      }
      steps += 2; // one list built and one list tested
      if (JSON.stringify(slowFn(list)) !== JSON.stringify(fastFn(list))) {
        return list;
      }
    }
  }
  return null;
}

// Verification: both versions must return the same list for several pairs of functions and sizes.
const pairs = [
  [hasRepeatSlow, hasRepeatNeighbours],
  [hasRepeatSlow, hasRepeatSlow],
  [(list) => list.length, (list) => (list.length > 2 ? 2 : list.length)],
  [(list) => list.length, () => 0],
];
for (const pair of pairs) {
  for (let maxLength = 0; maxLength <= 5; maxLength += 1) {
    for (let maxValue = 0; maxValue <= 3; maxValue += 1) {
      assert.deepEqual(
        smallestFailingListFast(pair[0], pair[1], maxLength, maxValue),
        smallestFailingListBrute(pair[0], pair[1], maxLength, maxValue)
      );
    }
  }
}

assert.deepEqual(measure(() => smallestFailingListBrute(hasRepeatSlow, hasRepeatNeighbours, 4, 3)), { answer: [0, 1, 0], steps: 367 });
assert.deepEqual(measure(() => smallestFailingListFast(hasRepeatSlow, hasRepeatNeighbours, 4, 3)), { answer: [0, 1, 0], steps: 52 });
assert.equal(measure(() => smallestFailingListBrute(hasRepeatSlow, hasRepeatNeighbours, 7, 5)).steps, 335973);
assert.equal(measure(() => smallestFailingListFast(hasRepeatSlow, hasRepeatNeighbours, 7, 5)).steps, 100);
assert.deepEqual(measure(() => smallestFailingListFast(hasRepeatSlow, hasRepeatSlow, 4, 3)), { answer: null, steps: 682 }); // no failure: nothing is saved
console.log('Solution 41: all tests passed (lazy generation)');
```

**Dry run of the improved approach:** the same sequence of lists as before, but each list is tested the moment it is built. After 26 lists it reaches `[0, 1, 0]` and returns it: 52 steps (26 lists, each counted as built plus tested), and no other list was ever created.

**Time complexity of the improved approach:** O(lists up to the first failure × list length): the same as the brute force when the functions agree, much less when they differ.

**Space complexity of the improved approach:** O(maxLength) auxiliary: one list at a time.

**Trade-offs:** For `maxLength` 7 and `maxValue` 5 the brute force builds 335,923 lists before testing the first, while the lazy version builds 50 and stops (100 steps against 335,973). When the functions agree, both must try everything, so the lazy version saves memory but not time. The brute force version is simpler, and the lazy one is what you want when the number of inputs is large.

### Solution 42: Keep Only What You Need

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one addition
let slots = 0; // how many stored answers the last call kept at the end

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function waysWithTable(stairs) {
  const table = [1, 1];
  for (let stair = 2; stair <= stairs; stair += 1) {
    steps += 1;
    table.push(table[stair - 1] + table[stair - 2]);
  }
  slots = table.length;
  return table[stairs];
}

assert.deepEqual(measure(() => waysWithTable(4)), { answer: 5, steps: 3 });
assert.equal(slots, 5); // answers for stairs 0 to 4
assert.equal(waysWithTable(1), 1);
assert.equal(waysWithTable(0), 1); // edge case
assert.equal(waysWithTable(10), 89); // additional test
assert.equal(slots, 11);
console.log('Solution 42: all tests passed (table)');
```

**Approach:** The bottom-up loop stores the answer for every stair in `table`. Each new answer is the sum of the two before it.

**Dry run:** `waysWithTable(4)`.

| stair | computation | table after | additions so far |
|---|---|---|---|
| start | | [1, 1] | 0 |
| 2 | 1 + 1 | [1, 1, 2] | 1 |
| 3 | 1 + 2 | [1, 1, 2, 3] | 2 |
| 4 | 2 + 3 | [1, 1, 2, 3, 5] | 3 |

**Time complexity:** O(n) for `n` stairs: `n - 1` additions.

**Space complexity:** O(n) auxiliary: the table holds `n + 1` answers.

**Edge cases:** 0 or 1 stairs never enters the loop and returns 1 (the table still holds its two starting values).

**Additional test:** `waysWithTable(10)` is `89` with 11 stored answers (also asserted above).

#### Improved approach: two rolling variables

The loop reads only the last two answers, so the older ones can be thrown away. Two variables replace the array.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one addition
let slots = 0; // how many stored answers the last call kept at the end

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function waysWithTable(stairs) {
  const table = [1, 1];
  for (let stair = 2; stair <= stairs; stair += 1) {
    steps += 1;
    table.push(table[stair - 1] + table[stair - 2]);
  }
  slots = table.length;
  return table[stairs];
}

function waysWithTwoVariables(stairs) {
  let previous = 1; // the answer for the stair before the last one
  let current = 1; // the answer for the last stair
  for (let stair = 2; stair <= stairs; stair += 1) {
    steps += 1;
    const next = previous + current;
    previous = current;
    current = next;
  }
  slots = 2;
  return current;
}

for (let stairs = 0; stairs <= 60; stairs += 1) {
  assert.equal(waysWithTwoVariables(stairs), waysWithTable(stairs));
}

assert.deepEqual(measure(() => waysWithTable(50)), { answer: 20365011074, steps: 49 });
assert.equal(slots, 51);
assert.deepEqual(measure(() => waysWithTwoVariables(50)), { answer: 20365011074, steps: 49 }); // the same number of additions
assert.equal(slots, 2); // but only two stored answers
assert.equal(waysWithTwoVariables(60), 2504730781961);
assert.equal(waysWithTwoVariables(0), 1);
console.log('Solution 42: all tests passed (two variables)');
```

**Dry run of the improved approach:** `waysWithTwoVariables(4)`.

| stair | next | previous after | current after |
|---|---|---|---|
| start | | 1 | 1 |
| 2 | 1 + 1 = 2 | 1 | 2 |
| 3 | 1 + 2 = 3 | 2 | 3 |
| 4 | 2 + 3 = 5 | 3 | 5 |

The function returns `current`, 5.

**Time complexity of the improved approach:** O(n): the same `n - 1` additions.

**Space complexity of the improved approach:** O(1) auxiliary: three variables whatever `n` is.

**Trade-offs:** The time is identical and the memory falls from `n + 1` stored answers to 2 (51 against 2 for 50 stairs). The price is that earlier answers are gone: if you must answer "how many ways for stair 17?" for many different stairs later, keep the table (precomputation again). Memory is a resource too: keeping only the state the next step needs is the usual way to cut it.

### Solution 43: Shortest Jobs First

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one complete order evaluated

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function minTotalWaiting(durations) {
  const count = durations.length;
  const used = new Array(count).fill(false);
  let best = Infinity;

  function place(placed, elapsed, waiting) {
    if (placed === count) {
      steps += 1; // one complete order
      if (waiting < best) {
        best = waiting;
      }
      return;
    }
    for (let index = 0; index < count; index += 1) {
      if (!used[index]) {
        used[index] = true;
        place(placed + 1, elapsed + durations[index], waiting + elapsed);
        used[index] = false;
      }
    }
  }

  place(0, 0, 0);
  return count === 0 ? 0 : best;
}

assert.deepEqual(measure(() => minTotalWaiting([3, 1, 2])), { answer: 4, steps: 6 });
assert.deepEqual(measure(() => minTotalWaiting([4, 1, 3, 2])), { answer: 10, steps: 24 });
assert.equal(minTotalWaiting([5]), 0);
assert.equal(minTotalWaiting([]), 0); // edge case
assert.equal(minTotalWaiting([2, 2]), 2); // additional test
console.log('Solution 43: all tests passed (every order)');
```

**Approach:** Place the tasks one by one, in every possible order, using a `used` marker. Each task placed waits for `elapsed` (the time of the tasks before it), so the running `waiting` total grows by `elapsed`. At the end of an order, keep the smallest total.

**Dry run:** `[3, 1, 2]` has six orders.

| order | waiting times | total |
|---|---|---|
| 3, 1, 2 | 0, 3, 4 | 7 |
| 3, 2, 1 | 0, 3, 5 | 8 |
| 1, 3, 2 | 0, 1, 4 | 5 |
| 1, 2, 3 | 0, 1, 3 | 4 |
| 2, 3, 1 | 0, 2, 5 | 7 |
| 2, 1, 3 | 0, 2, 3 | 5 |

The smallest is 4.

**Time complexity:** O(n × n!) for `n` tasks: n! orders, each built by n placements (the code does a bit less because the placements are shared along the recursion tree). It is unusable beyond about 9 or 10 tasks.

**Space complexity:** O(n) auxiliary: the `used` markers and the recursion depth.

**Edge cases:** No tasks gives 0 (the loop finds no order, so the code returns 0 directly). One task waits 0.

**Additional test:** `minTotalWaiting([2, 2])` is `2` (also asserted above).

#### Improved approach: shortest first

Suppose a longer task `L` runs right before a shorter task `S`. Swapping them makes `S` wait `L` less time and makes `L` wait `S` more time. Since `S` is shorter than `L`, the total drops by `L - S`, and every other task waits exactly as before. So any order with a long task directly before a shorter one can be improved: the best order is sorted by duration.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one complete order; fast: one sort comparison or one task scheduled

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function minTotalWaitingBrute(durations) {
  const count = durations.length;
  const used = new Array(count).fill(false);
  let best = Infinity;

  function place(placed, elapsed, waiting) {
    if (placed === count) {
      steps += 1;
      if (waiting < best) {
        best = waiting;
      }
      return;
    }
    for (let index = 0; index < count; index += 1) {
      if (!used[index]) {
        used[index] = true;
        place(placed + 1, elapsed + durations[index], waiting + elapsed);
        used[index] = false;
      }
    }
  }

  place(0, 0, 0);
  return count === 0 ? 0 : best;
}

function minTotalWaitingFast(durations) {
  const ordered = durations.slice().sort((a, b) => {
    steps += 1; // one comparison made by the sort
    return a - b;
  });
  let elapsed = 0;
  let waiting = 0;
  for (const duration of ordered) {
    steps += 1;
    waiting += elapsed; // this task waited for everything before it
    elapsed += duration;
  }
  return waiting;
}

// Verification: 200 repeatable lists of up to 6 tasks (6! = 720 orders at most).
for (let seed = 0; seed < 200; seed += 1) {
  const durations = [];
  for (let index = 0; index < seed % 7; index += 1) {
    durations.push(1 + ((seed * (index + 3) * 7) % 9));
  }
  const copy = durations.slice();
  assert.equal(minTotalWaitingFast(durations), minTotalWaitingBrute(durations));
  assert.deepEqual(durations, copy); // the input was not changed
}

const eight = [8, 3, 5, 1, 9, 2, 7, 4];
const slow = measure(() => minTotalWaitingBrute(eight));
const fast = measure(() => minTotalWaitingFast(eight));
assert.equal(slow.answer, 87);
assert.equal(fast.answer, 87);
assert.equal(slow.steps, 40320); // 8! orders
assert.ok(fast.steps < 100); // a sort of eight numbers and a loop of eight
const thousandOnes = new Array(1000).fill(1);
assert.equal(minTotalWaitingFast(thousandOnes), 499500); // 0 + 1 + ... + 999
console.log('Solution 43: all tests passed (sorted order)');
```

**Dry run of the improved approach:** `[3, 1, 2]` sorted is `[1, 2, 3]`. Task 1: waits 0 (`waiting = 0`), `elapsed = 1`. Task 2: waits 1 (`waiting = 1`), `elapsed = 3`. Task 3: waits 3 (`waiting = 4`), `elapsed = 6`. The answer is 4, matching the best row of the brute-force table.

**Time complexity of the improved approach:** O(n log n) for the sort plus O(n) for the pass.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** For eight tasks the brute force evaluates 40,320 orders and the sorted version about 25 steps; for twelve tasks the brute force would need 479 million. The speed comes entirely from a proof (the swap argument), not from a data structure, and the exhaustive comparison on small inputs is the evidence that the proof was applied correctly. The brute force stays valuable as the referee precisely because it cannot be wrong about small cases.

### Solution 44: Sum of All Pair Gaps

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one pair added

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumOfPairGaps(positions) {
  let total = 0;
  for (let first = 0; first < positions.length; first += 1) {
    for (let second = first + 1; second < positions.length; second += 1) {
      steps += 1;
      total += Math.abs(positions[first] - positions[second]);
    }
  }
  return total;
}

assert.deepEqual(measure(() => sumOfPairGaps([1, 5, 2])), { answer: 8, steps: 3 });
assert.equal(sumOfPairGaps([7]), 0);
assert.equal(sumOfPairGaps([]), 0); // edge case
assert.equal(sumOfPairGaps([3, 3]), 0); // equal positions have a gap of 0
assert.equal(sumOfPairGaps([10, 0, 4, 7]), 33); // additional test
console.log('Solution 44: all tests passed (all pairs)');
```

**Approach:** Add `|a - b|` for every pair of houses, each pair once.

**Dry run:** `positions = [1, 5, 2]`.

| first | second | gap | total after |
|---|---|---|---|
| 0 | 1 | 4 | 4 |
| 0 | 2 | 1 | 5 |
| 1 | 2 | 3 | 8 |

**Time complexity:** O(n²) for `n` houses: n × (n - 1) / 2 pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two houses: 0. Equal positions add 0.

**Additional test:** `sumOfPairGaps([10, 0, 4, 7])` is `33` (also asserted above).

#### Improved approach: sort, then add each house's total gap to the earlier ones at once

In sorted order the gap between the house at index `i` and each earlier house is `ordered[i] - ordered[earlier]`. Summed over the `i` earlier houses it is `ordered[i] * i - before`, where `before` is the sum of the earlier positions.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one pair added; fast: one sort comparison or one house processed

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumOfPairGapsBrute(positions) {
  let total = 0;
  for (let first = 0; first < positions.length; first += 1) {
    for (let second = first + 1; second < positions.length; second += 1) {
      steps += 1;
      total += Math.abs(positions[first] - positions[second]);
    }
  }
  return total;
}

function sumOfPairGapsFast(positions) {
  const ordered = positions.slice().sort((a, b) => {
    steps += 1; // one comparison made by the sort
    return a - b;
  });
  let total = 0;
  let before = 0; // sum of the positions already visited
  for (let index = 0; index < ordered.length; index += 1) {
    steps += 1;
    total += ordered[index] * index - before; // the gaps to all `index` earlier houses
    before += ordered[index];
  }
  return total;
}

// Verification: 300 repeatable small lists with repeats.
for (let seed = 0; seed < 300; seed += 1) {
  const positions = [];
  for (let index = 0; index < seed % 9; index += 1) {
    positions.push((seed * (index + 3) * 7) % 13);
  }
  const copy = positions.slice();
  assert.equal(sumOfPairGapsFast(positions), sumOfPairGapsBrute(positions));
  assert.deepEqual(positions, copy);
}

const spread = [];
const consecutive = [];
for (let index = 0; index < 1000; index += 1) {
  spread.push((index * 7919) % 100000);
  consecutive.push(index);
}
const slow = measure(() => sumOfPairGapsBrute(spread));
const fast = measure(() => sumOfPairGapsFast(spread));
assert.equal(fast.answer, slow.answer);
assert.equal(slow.steps, 499500);
assert.ok(fast.steps < slow.steps / 20); // the exact count depends on the engine's sort
assert.equal(sumOfPairGapsFast(consecutive), 166666500); // 1001 * 1000 * 999 / 6, the known total for 0..999
console.log('Solution 44: all tests passed (sorted running total)');
```

**Dry run of the improved approach:** `[1, 5, 2]` sorted is `[1, 2, 5]`. Index 0 (value 1): `1 * 0 - 0 = 0`; `before = 1`. Index 1 (value 2): `2 * 1 - 1 = 1`; `before = 3`. Index 2 (value 5): `5 * 2 - 3 = 7`; `before = 8`. The total is `0 + 1 + 7 = 8`.

**Time complexity of the improved approach:** O(n log n) for the sort plus O(n) for the pass.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** For 1,000 houses the brute force does 499,500 additions and the sorted version about 10,000 steps. It combines two levers: sorting makes "earlier" mean "smaller", and a running total (the same idea as a prefix sum) replaces the inner loop. The sums can get big, so the problem limits the positions to keep every total within the range where ordinary numbers are exact.

### Solution 45: Can We Hit the Total

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of explore

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function canMakeTotal(numbers, target) {
  function explore(index, remaining) {
    steps += 1;
    if (remaining === 0) {
      return true;
    }
    if (remaining < 0 || index === numbers.length) {
      return false;
    }
    return explore(index + 1, remaining - numbers[index]) || explore(index + 1, remaining);
  }

  return explore(0, target);
}

const sample = [3, 34, 4, 12, 5, 2];
assert.deepEqual(measure(() => canMakeTotal(sample, 9)), { answer: true, steps: 10 });
assert.deepEqual(measure(() => canMakeTotal(sample, 30)), { answer: false, steps: 67 });
assert.equal(canMakeTotal([3, 34, 4], 0), true); // edge case: choose nothing
assert.equal(canMakeTotal([], 3), false); // edge case: nothing to choose from
assert.deepEqual(measure(() => canMakeTotal([2, 2, 2], 5)), { answer: false, steps: 15 }); // additional test
console.log('Solution 45: all tests passed (take or leave)');
```

**Approach:** For the number at `index`, either take it (the remaining amount shrinks) or leave it, and ask the same question about the next numbers. The answer is `true` if either branch can reach 0 remaining. A negative remainder or an exhausted list is a dead end. `||` skips the second branch when the first one already succeeded.

**Dry run:** `canMakeTotal([2, 2, 2], 5)` has no solution (all the numbers are even), so the whole tree of calls is explored: 15 calls, written `(index, remaining)`: (0,5) branches to (1,3) and (1,5); (1,3) to (2,1) and (2,3); (1,5) to (2,3) and (2,5); each of those branches to two calls at index 3, and every call at index 3 or with a negative remaining ends at once. Notice that `(2, 3)` appears twice.

**Time complexity:** O(2^n) for `n` numbers in the worst case (a target that cannot be made).

**Space complexity:** O(n) auxiliary for the recursion depth.

**Edge cases:** Target 0 is made by choosing nothing. An empty list can only make 0.

**Additional test:** `canMakeTotal([2, 2, 2], 5)` is `false` after 15 calls (also asserted above).

#### Improved approach: cache the answer for each (index, remaining)

A call depends only on `index` and `remaining`. Two different paths of choices that arrive at the same pair get the same answer, so store it under a key that holds both numbers.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one call of explore

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function canMakeTotalBrute(numbers, target) {
  function explore(index, remaining) {
    steps += 1;
    if (remaining === 0) {
      return true;
    }
    if (remaining < 0 || index === numbers.length) {
      return false;
    }
    return explore(index + 1, remaining - numbers[index]) || explore(index + 1, remaining);
  }

  return explore(0, target);
}

function canMakeTotalFast(numbers, target) {
  const cache = new Map();

  function explore(index, remaining) {
    steps += 1;
    if (remaining === 0) {
      return true;
    }
    if (remaining < 0 || index === numbers.length) {
      return false;
    }
    const key = index + ',' + remaining; // the comma keeps (1, 23) apart from (12, 3)
    if (cache.has(key)) {
      return cache.get(key);
    }
    const answer = explore(index + 1, remaining - numbers[index]) || explore(index + 1, remaining);
    cache.set(key, answer);
    return answer;
  }

  return explore(0, target);
}

// Verification: 300 repeatable small lists against every target from 0 to 20.
for (let seed = 0; seed < 300; seed += 1) {
  const numbers = [];
  for (let index = 0; index < seed % 9; index += 1) {
    numbers.push(1 + ((seed * (index + 3) * 7) % 8));
  }
  for (let target = 0; target <= 20; target += 1) {
    assert.equal(canMakeTotalFast(numbers, target), canMakeTotalBrute(numbers, target));
  }
}

const evens = [];
const fives = [];
for (let index = 0; index < 20; index += 1) {
  evens.push(2 * (index + 1));
  fives.push(5);
}
assert.deepEqual(measure(() => canMakeTotalBrute([2, 2, 2], 5)), { answer: false, steps: 15 });
assert.deepEqual(measure(() => canMakeTotalFast([2, 2, 2], 5)), { answer: false, steps: 13 });
assert.deepEqual(measure(() => canMakeTotalBrute(evens, 1001)), { answer: false, steps: 2097151 }); // 2 ** 21 - 1 calls
assert.deepEqual(measure(() => canMakeTotalFast(evens, 1001)), { answer: false, steps: 2701 });
assert.deepEqual(measure(() => canMakeTotalFast(fives, 99)), { answer: false, steps: 421 });
const sixtyFives = fives.concat(fives, fives); // 2 ** 60 branches for the brute force
assert.equal(canMakeTotalFast(sixtyFives, 297), false);
assert.equal(canMakeTotalFast(sixtyFives, 295), true);
console.log('Solution 45: all tests passed (cache)');
```

**Dry run of the improved approach:** `([2, 2, 2], 5)`: the calls are the same as before until `(2, 3)` is asked for a second time (from `(1, 5)`). The first time, `(2, 3)` was computed and stored (`"2,3" -> false`); the second time, the cache answers it with no further calls. 13 calls instead of 15.

**Time complexity of the improved approach:** O(n × target): there are at most `n * (target + 1)` distinct pairs `(index, remaining)`, each computed once with two calls.

**Space complexity of the improved approach:** O(n × target) auxiliary for the cache, plus the recursion depth `n`.

**Trade-offs:** For 20 numbers with an impossible target the brute force makes about two million calls and the cache 2,701 or 421, depending on how many different remainders arise. For 60 numbers the brute force would need more calls than could ever finish, while the cached version answers instantly. The saving depends on the target being modest: with a huge target and huge numbers few paths would meet, and the cache would only cost memory. This idea is the heart of dynamic programming, which Phase 7 studies in depth.

### Solution 46: Count the Negatives

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one cell looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countNegatives(grid) {
  let count = 0;
  for (const row of grid) {
    for (const value of row) {
      steps += 1;
      if (value < 0) {
        count += 1;
      }
    }
  }
  return count;
}

const grid = [[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]];
assert.deepEqual(measure(() => countNegatives(grid)), { answer: 8, steps: 16 });
assert.equal(countNegatives([[3, 2], [1, 0]]), 0);
assert.equal(countNegatives([]), 0); // edge case: no rows
assert.equal(countNegatives([[-1]]), 1); // additional test
console.log('Solution 46: all tests passed (every cell)');
```

**Approach:** Look at every cell and count the negative ones. It ignores the sorted order completely.

**Dry run:** the 4 by 4 grid above: the rows hold 1, 1, 2 and 4 negative cells (the last two cells of the third row, and so on). Reading all 16 cells gives 8.

**Time complexity:** O(r × c) for `r` rows and `c` columns.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No rows gives 0. Zero is not negative.

**Additional test:** `countNegatives([[-1]])` is `1` (also asserted above).

#### Improved approach: walk a staircase from the bottom-left corner

In a grid sorted like this, a negative cell has only negative cells to its right, and a non-negative cell has only non-negative cells above it. Two indexes, `row` and `col`, start at the bottom-left corner and each step finishes a whole row or a whole column.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one cell looked at; fast: one cell looked at

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function countNegativesBrute(grid) {
  let count = 0;
  for (const row of grid) {
    for (const value of row) {
      steps += 1;
      if (value < 0) {
        count += 1;
      }
    }
  }
  return count;
}

function countNegativesFast(grid) {
  if (grid.length === 0) {
    return 0;
  }
  const columns = grid[0].length;
  let row = grid.length - 1;
  let col = 0;
  let count = 0;
  while (row >= 0 && col < columns) {
    steps += 1;
    if (grid[row][col] < 0) {
      count += columns - col; // this cell and every cell to its right are negative
      row -= 1; // the rest of this row is finished
    } else {
      col += 1; // this cell and everything above it in the column are not negative
    }
  }
  return count;
}

// Verification: 300 repeatable sorted grids (each value is the corner value minus steps down and to the right).
for (let seed = 0; seed < 300; seed += 1) {
  const rows = 1 + (seed % 5);
  const columns = 1 + ((seed >> 2) % 5);
  const top = (seed % 9) - 2;
  const rowStep = seed % 3;
  const colStep = (seed >> 1) % 3;
  const grid = [];
  for (let r = 0; r < rows; r += 1) {
    const row = [];
    for (let c = 0; c < columns; c += 1) {
      row.push(top - r * rowStep - c * colStep);
    }
    grid.push(row);
  }
  assert.equal(countNegativesFast(grid), countNegativesBrute(grid));
}

const big = [];
for (let r = 0; r < 1000; r += 1) {
  const row = [];
  for (let c = 0; c < 1000; c += 1) {
    row.push(1000 - (r + c)); // negative when r + c is above 1000
  }
  big.push(row);
}
assert.deepEqual(measure(() => countNegativesBrute(big)), { answer: 498501, steps: 1000000 });
assert.deepEqual(measure(() => countNegativesFast(big)), { answer: 498501, steps: 1998 });
assert.deepEqual(measure(() => countNegativesFast([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]])), { answer: 8, steps: 7 });
assert.equal(countNegativesFast([[]]), 0);
console.log('Solution 46: all tests passed (staircase)');
```

**Dry run of the improved approach:** the 4 by 4 grid, starting at row 3, column 0.

| step | row | col | cell | action | count after |
|---|---|---|---|---|---|
| 1 | 3 | 0 | -1 | negative: add `4 - 0 = 4`, move up | 4 |
| 2 | 2 | 0 | 1 | not negative, move right | 4 |
| 3 | 2 | 1 | 1 | not negative, move right | 4 |
| 4 | 2 | 2 | -1 | negative: add `4 - 2 = 2`, move up | 6 |
| 5 | 1 | 2 | 1 | not negative, move right | 6 |
| 6 | 1 | 3 | -1 | negative: add `4 - 3 = 1`, move up | 7 |
| 7 | 0 | 3 | -1 | negative: add 1, move up | 8 |

The row index becomes -1, the loop ends, and the answer is 8 after 7 steps (the brute force used 16).

**Time complexity of the improved approach:** O(r + c): every step moves one index, and `row` only decreases while `col` only increases.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** For a 1,000 by 1,000 grid the brute force looks at a million cells and the staircase at 1,998 at most. It needs both the rows and the columns to be sorted: with only the rows sorted, the "everything above is non-negative" argument is false and the walk would give wrong answers, which is why the exhaustive comparison uses grids that really are sorted both ways. This is the two-indexes lever in two dimensions.

### Solution 47: Add Up Every Stretch

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one item added into a stretch's total

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumOfAllStretches(numbers) {
  let total = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    for (let end = start; end < numbers.length; end += 1) {
      for (let index = start; index <= end; index += 1) {
        steps += 1;
        total += numbers[index];
      }
    }
  }
  return total;
}

assert.deepEqual(measure(() => sumOfAllStretches([1, 2, 3])), { answer: 20, steps: 10 });
assert.equal(sumOfAllStretches([5]), 5);
assert.equal(sumOfAllStretches([]), 0); // edge case
assert.equal(sumOfAllStretches([-1, 2]), 2); // negative numbers
assert.equal(sumOfAllStretches([2, 2]), 8); // additional test: 2 + 2 + 4
console.log('Solution 47: all tests passed (every stretch)');
```

**Approach:** Three nested loops: choose the start, choose the end, and add the items from start to end. Every stretch is built and added from scratch.

**Dry run:** `numbers = [1, 2, 3]`.

| start | end | stretch | total | additions | running answer |
|---|---|---|---|---|---|
| 0 | 0 | [1] | 1 | 1 | 1 |
| 0 | 1 | [1, 2] | 3 | 2 | 4 |
| 0 | 2 | [1, 2, 3] | 6 | 3 | 10 |
| 1 | 1 | [2] | 2 | 1 | 12 |
| 1 | 2 | [2, 3] | 5 | 2 | 17 |
| 2 | 2 | [3] | 3 | 1 | 20 |

**Time complexity:** O(n³) for `n` items: `n * (n + 1) * (n + 2) / 6` additions (1,353,400 for 200 items).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives 0. Negative items lower the total.

**Additional test:** `sumOfAllStretches([2, 2])` is `8` (also asserted above).

#### Improved approach: count how many stretches contain each item

The item at index `i` is in every stretch that starts at one of `i + 1` positions (0 to `i`) and ends at one of `n - i` positions (`i` to `n - 1`), so it is in `(i + 1) * (n - i)` stretches and adds `numbers[i]` to each of their totals.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one item added; fast: one item processed

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function sumOfAllStretchesBrute(numbers) {
  let total = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    for (let end = start; end < numbers.length; end += 1) {
      for (let index = start; index <= end; index += 1) {
        steps += 1;
        total += numbers[index];
      }
    }
  }
  return total;
}

function sumOfAllStretchesFast(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1;
    const startChoices = index + 1; // the stretch may start at 0, 1, ..., index
    const endChoices = numbers.length - index; // and end at index, ..., n - 1
    total += numbers[index] * startChoices * endChoices;
  }
  return total;
}

// Verification: 200 repeatable small lists with negative numbers.
for (let seed = 0; seed < 200; seed += 1) {
  const numbers = [];
  for (let index = 0; index < seed % 9; index += 1) {
    numbers.push(((seed * (index + 3) * 7) % 11) - 5);
  }
  assert.equal(sumOfAllStretchesFast(numbers), sumOfAllStretchesBrute(numbers));
}

const mixed = [];
for (let index = 0; index < 200; index += 1) {
  mixed.push(((index * 37) % 11) - 5);
}
assert.deepEqual(measure(() => sumOfAllStretchesBrute(mixed)), { answer: 582, steps: 1353400 });
assert.deepEqual(measure(() => sumOfAllStretchesFast(mixed)), { answer: 582, steps: 200 });
assert.equal(sumOfAllStretchesFast(new Array(100).fill(1)), 171700); // 100 * 101 * 102 / 6: the number of additions of the cubic version
assert.equal(sumOfAllStretchesFast([1, 2, 3]), 20);
console.log('Solution 47: all tests passed (contributions)');
```

**Dry run of the improved approach:** `[1, 2, 3]`, `n = 3`. Index 0: the item 1 is in `1 * 3 = 3` stretches, adding 3. Index 1: the item 2 is in `2 * 2 = 4` stretches, adding 8. Index 2: the item 3 is in `3 * 1 = 3` stretches, adding 9. The total is `3 + 8 + 9 = 20`, the same as the brute force, in 3 steps.

**Time complexity of the improved approach:** O(n): one step per item.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** 1,353,400 additions fall to 200 steps. An intermediate version (keep a running total as the end moves, instead of re-adding) would be O(n²). The linear version needs the insight about counting, not a data structure or extra memory, and it is easy to get one factor wrong, which is why the comparison with the brute force on small lists with negative numbers matters. Note the sign trick: because each item contributes separately, negative items need no special treatment.

### Solution 48: Where to Optimize First

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one stage read

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bestStageToSpeedUp(stages, proposals) {
  let bestStage = null;
  let bestTotal = Infinity;
  for (const proposal of proposals) {
    let total = 0; // the whole program's steps if this proposal were applied
    for (const stage of stages) {
      steps += 1;
      total += stage.name === proposal.stage ? proposal.newSteps : stage.steps;
    }
    if (total < bestTotal) {
      bestTotal = total;
      bestStage = proposal.stage;
    }
  }
  return bestStage;
}

const stages = [{ name: 'load', steps: 900 }, { name: 'parse', steps: 80 }, { name: 'save', steps: 20 }];
const proposals = [{ stage: 'parse', newSteps: 8 }, { stage: 'load', newSteps: 450 }, { stage: 'save', newSteps: 2 }];
assert.deepEqual(measure(() => bestStageToSpeedUp(stages, proposals)), { answer: 'load', steps: 9 });
assert.equal(bestStageToSpeedUp(stages, []), null); // edge case: no proposals
assert.equal(bestStageToSpeedUp([{ name: 'a', steps: 5 }], [{ stage: 'a', newSteps: 5 }]), 'a');
assert.equal(bestStageToSpeedUp(stages, [{ stage: 'parse', newSteps: 80 }, { stage: 'save', newSteps: 19 }]), 'save'); // additional test: a no-op proposal loses
console.log('Solution 48: all tests passed (recompute each total)');
```

**Approach:** For each proposal, add up the steps of all the stages, using the proposed number for the stage it names, and keep the proposal with the smallest total. Strict `<` keeps the first of equal totals.

**Dry run:** the stages above (total 1,000 steps).

| proposal | total after the proposal | best so far |
|---|---|---|
| parse: 80 to 8 | 900 + 8 + 20 = 928 | parse |
| load: 900 to 450 | 450 + 80 + 20 = 550 | load |
| save: 20 to 2 | 900 + 80 + 2 = 982 | load |

**Time complexity:** O(p × s) for `p` proposals and `s` stages.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No proposals gives `null`. A proposal that changes nothing never beats a real saving.

**Additional test:** the `save` proposal (saving 1) beats a no-op for `parse` (also asserted above).

#### Improved approach: compute the total once, compare savings

The total of all stages is the same for every proposal. What differs is the saving, `oldSteps - newSteps`, of the stage the proposal names. A `Map` from stage name to its steps gives the old value in one look-up.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one stage read; fast: one stage or one proposal processed

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function bestStageBrute(stages, proposals) {
  let bestStage = null;
  let bestTotal = Infinity;
  for (const proposal of proposals) {
    let total = 0;
    for (const stage of stages) {
      steps += 1;
      total += stage.name === proposal.stage ? proposal.newSteps : stage.steps;
    }
    if (total < bestTotal) {
      bestTotal = total;
      bestStage = proposal.stage;
    }
  }
  return bestStage;
}

function bestStageFast(stages, proposals) {
  const stepsOf = new Map();
  for (const stage of stages) {
    steps += 1;
    stepsOf.set(stage.name, stage.steps);
  }
  let bestStage = null;
  let bestSaving = -Infinity;
  for (const proposal of proposals) {
    steps += 1;
    const saving = stepsOf.get(proposal.stage) - proposal.newSteps;
    if (saving > bestSaving) {
      bestSaving = saving;
      bestStage = proposal.stage;
    }
  }
  return bestStage;
}

// Verification: 200 repeatable small programs, including proposals that save nothing or make things worse.
for (let seed = 0; seed < 200; seed += 1) {
  const stages = [];
  const proposals = [];
  const stageCount = 1 + (seed % 5);
  for (let index = 0; index < stageCount; index += 1) {
    stages.push({ name: 's' + index, steps: 10 + ((seed * (index + 3) * 7) % 40) });
  }
  for (let index = 0; index < seed % 6; index += 1) {
    proposals.push({ stage: 's' + ((seed + index) % stageCount), newSteps: (seed * (index + 5)) % 50 });
  }
  assert.equal(bestStageFast(stages, proposals), bestStageBrute(stages, proposals));
}

const manyStages = [];
const manyProposals = [];
for (let index = 0; index < 1000; index += 1) {
  manyStages.push({ name: 's' + index, steps: 10 + (index % 7) });
  manyProposals.push({ stage: 's' + index, newSteps: 1 + (index % 5) });
}
assert.deepEqual(measure(() => bestStageBrute(manyStages, manyProposals)), { answer: 's20', steps: 1000000 });
assert.deepEqual(measure(() => bestStageFast(manyStages, manyProposals)), { answer: 's20', steps: 2000 });
const stages = [{ name: 'load', steps: 900 }, { name: 'parse', steps: 80 }, { name: 'save', steps: 20 }];
const proposals = [{ stage: 'parse', newSteps: 8 }, { stage: 'load', newSteps: 450 }, { stage: 'save', newSteps: 2 }];
assert.deepEqual(measure(() => bestStageFast(stages, proposals)), { answer: 'load', steps: 6 });
console.log('Solution 48: all tests passed (savings)');
```

**Dry run of the improved approach:** the map is `load -> 900`, `parse -> 80`, `save -> 20`. The savings are `parse: 80 - 8 = 72`, `load: 900 - 450 = 450`, `save: 20 - 2 = 18`. The largest is 450, so the answer is `load`, after 3 + 3 = 6 steps.

**Time complexity of the improved approach:** O(s + p).

**Space complexity of the improved approach:** O(s) auxiliary for the map.

**Trade-offs:** The brute force recomputes the same total for each proposal (1,000,000 steps for 1,000 by 1,000), and the improved version reads each stage and proposal once. The more important lesson is in the answer: the stage that is **largest** gave the best result even with the smallest speedup (2 times), while a 10 times speedup of a tiny stage saved little. Measure where the steps go before optimizing, and compare absolute savings. The stage that is 2% of the total can never save more than 2%.

### Solution 49: When Precomputing Backfires

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one simulated step of either plan

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

// Slow reference: run both plans operation by operation, counting every step.
function cheaperPlan(n, operations) {
  let scanSteps = 0;
  let prefixSteps = 0;
  for (let index = 0; index < n; index += 1) {
    steps += 1;
    prefixSteps += 1; // building the table at the start
  }
  for (const operation of operations) {
    if (operation[0] === 'sum') {
      for (let index = operation[1]; index <= operation[2]; index += 1) {
        steps += 1;
        scanSteps += 1; // adding one number of the range
      }
      prefixSteps += 1; // one subtraction
    } else {
      scanSteps += 1; // changing one number
      for (let index = 0; index < n; index += 1) {
        steps += 1;
        prefixSteps += 1; // rebuilding the whole table
      }
    }
  }
  const winner = prefixSteps < scanSteps ? 'prefix' : 'scan';
  return { winner: winner, scanSteps: scanSteps, prefixSteps: prefixSteps };
}

const wholeSums = [['sum', 0, 999], ['sum', 0, 999], ['sum', 0, 999]];
const mixed = [['sum', 0, 999], ['set', 5, 42], ['set', 6, 1], ['set', 7, 2], ['set', 8, 3], ['set', 9, 4]];
assert.deepEqual(cheaperPlan(1000, wholeSums), { winner: 'prefix', scanSteps: 3000, prefixSteps: 1003 });
assert.deepEqual(cheaperPlan(1000, mixed), { winner: 'scan', scanSteps: 1005, prefixSteps: 6001 });
assert.deepEqual(cheaperPlan(1000, []), { winner: 'scan', scanSteps: 0, prefixSteps: 1000 }); // edge case: nothing to answer
assert.deepEqual(cheaperPlan(0, []), { winner: 'scan', scanSteps: 0, prefixSteps: 0 }); // additional test: a tie goes to scan
assert.equal(measure(() => cheaperPlan(1000, mixed)).steps, 7000);
console.log('Solution 49: all tests passed (simulation)');
```

**Approach:** Simulate both plans. The scan plan pays one step per number in each range and one step per `set`. The prefix plan pays `n` to build, 1 per `sum`, and `n` again after every `set`. Add up the steps as they happen and compare. On ties, `'scan'` wins because the prefix table adds complexity for no gain.

**Dry run:** `n = 1000`, with `mixed` above.

| operation | scanSteps added | prefixSteps added | scan total | prefix total |
|---|---|---|---|---|
| start (build the table) | 0 | 1000 | 0 | 1000 |
| sum 0 to 999 | 1000 | 1 | 1000 | 1001 |
| set 5 | 1 | 1000 | 1001 | 2001 |
| set 6 | 1 | 1000 | 1002 | 3001 |
| set 7 | 1 | 1000 | 1003 | 4001 |
| set 8 | 1 | 1000 | 1004 | 5001 |
| set 9 | 1 | 1000 | 1005 | 6001 |

The scan plan costs 1,005 and the prefix plan 6,001, so `scan` wins.

**Time complexity:** O(n + total range lengths + n × sets) to simulate: it does all the work it is measuring.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No operations: the scan plan costs 0 and the prefix plan `n`, so `scan` wins. With `n = 0` and no operations both cost 0 and `scan` wins the tie.

**Additional test:** `cheaperPlan(0, [])` is `{ winner: 'scan', scanSteps: 0, prefixSteps: 0 }` (also asserted above).

#### Improved approach: count the operations and use arithmetic

The costs follow from three counts: how many numbers the `sum` ranges cover in total, how many `sum` operations there are, and how many `set` operations there are.

```js
const assert = require('node:assert/strict');

let steps = 0; // brute: one simulated step; fast: one operation read

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function cheaperPlanBrute(n, operations) {
  let scanSteps = 0;
  let prefixSteps = 0;
  for (let index = 0; index < n; index += 1) {
    steps += 1;
    prefixSteps += 1;
  }
  for (const operation of operations) {
    if (operation[0] === 'sum') {
      for (let index = operation[1]; index <= operation[2]; index += 1) {
        steps += 1;
        scanSteps += 1;
      }
      prefixSteps += 1;
    } else {
      scanSteps += 1;
      for (let index = 0; index < n; index += 1) {
        steps += 1;
        prefixSteps += 1;
      }
    }
  }
  const winner = prefixSteps < scanSteps ? 'prefix' : 'scan';
  return { winner: winner, scanSteps: scanSteps, prefixSteps: prefixSteps };
}

function cheaperPlanFast(n, operations) {
  let sums = 0;
  let sets = 0;
  let numbersCovered = 0;
  for (const operation of operations) {
    steps += 1;
    if (operation[0] === 'sum') {
      sums += 1;
      numbersCovered += operation[2] - operation[1] + 1;
    } else {
      sets += 1;
    }
  }
  const scanSteps = numbersCovered + sets;
  const prefixSteps = n + sums + n * sets;
  const winner = prefixSteps < scanSteps ? 'prefix' : 'scan';
  return { winner: winner, scanSteps: scanSteps, prefixSteps: prefixSteps };
}

// Verification: 300 repeatable operation lists for lists of 1 to 12 numbers.
for (let seed = 0; seed < 300; seed += 1) {
  const n = 1 + (seed % 12);
  const operations = [];
  for (let index = 0; index < seed % 8; index += 1) {
    if ((seed + index) % 3 === 0) {
      operations.push(['set', index % n, seed]);
    } else {
      const from = (seed + index) % n;
      operations.push(['sum', from, from + ((seed * (index + 1)) % (n - from))]);
    }
  }
  assert.deepEqual(cheaperPlanFast(n, operations), cheaperPlanBrute(n, operations));
}

const wholeSums = [['sum', 0, 999], ['sum', 0, 999], ['sum', 0, 999]];
const mixed = [['sum', 0, 999], ['set', 5, 42], ['set', 6, 1], ['set', 7, 2], ['set', 8, 3], ['set', 9, 4]];
assert.deepEqual(measure(() => cheaperPlanBrute(1000, wholeSums)), { answer: { winner: 'prefix', scanSteps: 3000, prefixSteps: 1003 }, steps: 4000 });
assert.deepEqual(measure(() => cheaperPlanFast(1000, wholeSums)), { answer: { winner: 'prefix', scanSteps: 3000, prefixSteps: 1003 }, steps: 3 });
assert.deepEqual(measure(() => cheaperPlanFast(1000, mixed)), { answer: { winner: 'scan', scanSteps: 1005, prefixSteps: 6001 }, steps: 6 });
assert.deepEqual(cheaperPlanFast(0, []), { winner: 'scan', scanSteps: 0, prefixSteps: 0 });
console.log('Solution 49: all tests passed (arithmetic)');
```

**Dry run of the improved approach:** `mixed` has 1 sum covering 1,000 numbers and 5 sets. `scanSteps = 1000 + 5 = 1005`. `prefixSteps = 1000 + 1 + 1000 * 5 = 6001`. The prefix plan is not strictly cheaper, so the winner is `scan`.

**Time complexity of the improved approach:** O(k) for `k` operations: one look at each.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The formulas answer in a few steps what the simulation needs thousands of steps for, and the comparison over 300 random operation lists shows they agree. The real lesson is the answer itself: the prefix table wins when sums are many and the data is stable, and loses as soon as updates are frequent, because every update throws the table away. Before precomputing, ask how often the data changes. (Phase 7 shows smarter structures that update a table without rebuilding it.)

### Solution 50: Three Slow Spots

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one addition or one comparison

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function loyalVipCount(orders, vipIds) {
  const counted = []; // the VIP customers already counted
  for (const order of orders) {
    let total = 0; // slow spot 1: the same total is added up again for every order
    for (const other of orders) {
      steps += 1;
      total += other.amount;
    }
    if (order.amount > total / orders.length) {
      let isVip = false; // slow spot 2: scanning the VIP list
      for (const vip of vipIds) {
        steps += 1;
        if (vip === order.customer) {
          isVip = true;
          break;
        }
      }
      if (isVip) {
        let alreadyCounted = false; // slow spot 3: scanning the customers counted so far
        for (const name of counted) {
          steps += 1;
          if (name === order.customer) {
            alreadyCounted = true;
            break;
          }
        }
        if (!alreadyCounted) {
          counted.push(order.customer);
        }
      }
    }
  }
  return counted.length;
}

const orders = [
  { customer: 'ann', amount: 10 }, { customer: 'bo', amount: 30 }, { customer: 'ann', amount: 50 },
  { customer: 'cy', amount: 5 }, { customer: 'cy', amount: 40 }, { customer: 'bo', amount: 60 },
];
assert.deepEqual(measure(() => loyalVipCount(orders, ['ann', 'cy'])), { answer: 2, steps: 42 });
assert.equal(loyalVipCount([], []), 0); // edge case
assert.equal(loyalVipCount(orders, []), 0); // no VIPs
assert.equal(loyalVipCount([{ customer: 'a', amount: 5 }, { customer: 'a', amount: 5 }], ['a']), 0); // additional test: nothing is above the average
console.log('Solution 50: all tests passed (three slow spots)');
```

**Approach:** The first draft with all three slow spots: the total of all orders is recomputed inside the loop, the VIP list is scanned for every big order, and the list of counted customers is scanned before adding a new one.

**Dry run:** the example, average 32.5, `vipIds = ['ann', 'cy']`.

| order | additions | big? | VIP scan | counted scan | counted after | steps so far |
|---|---|---|---|---|---|---|
| ann 10 | 6 | no | | | [] | 6 |
| bo 30 | 6 | no | | | [] | 12 |
| ann 50 | 6 | yes | 1 (found) | 0 | [ann] | 19 |
| cy 5 | 6 | no | | | [ann] | 25 |
| cy 40 | 6 | yes | 2 (found) | 1 (not found) | [ann, cy] | 34 |
| bo 60 | 6 | yes | 2 (not found) | | [ann, cy] | 42 |

**Time complexity:** O(n² + n × v + n × c) for `n` orders, `v` VIP names and `c` counted customers: the total is re-added `n` times (the dominant cost), and each big order scans both lists.

**Space complexity:** O(c) auxiliary for the list of counted customers.

**Edge cases:** No orders gives 0 (the loops never run, so there is no division by zero). No VIPs gives 0. When every order equals the average, none is big.

**Additional test:** two orders of 5 for the same customer give 0 (also asserted above).

#### Improved approach: the average once, two Sets

The average is the same for all orders, so compute it once. A `Set` of the VIP names answers "is this customer a VIP?" in about one step, and a second `Set` of the counted customers both avoids duplicates and gives the answer through its size.

```js
const assert = require('node:assert/strict');

let steps = 0; // one step = one addition, one comparison or one set operation

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function loyalVipCountBrute(orders, vipIds) {
  const counted = [];
  for (const order of orders) {
    let total = 0;
    for (const other of orders) {
      steps += 1;
      total += other.amount;
    }
    if (order.amount > total / orders.length) {
      let isVip = false;
      for (const vip of vipIds) {
        steps += 1;
        if (vip === order.customer) {
          isVip = true;
          break;
        }
      }
      if (isVip) {
        let alreadyCounted = false;
        for (const name of counted) {
          steps += 1;
          if (name === order.customer) {
            alreadyCounted = true;
            break;
          }
        }
        if (!alreadyCounted) {
          counted.push(order.customer);
        }
      }
    }
  }
  return counted.length;
}

function loyalVipCountFast(orders, vipIds) {
  let total = 0; // fix 1: the average is computed once
  for (const order of orders) {
    steps += 1;
    total += order.amount;
  }
  const average = total / orders.length;

  const vips = new Set(); // fix 2: a set of VIP names
  for (const vip of vipIds) {
    steps += 1;
    vips.add(vip);
  }

  const counted = new Set(); // fix 3: a set of counted customers
  for (const order of orders) {
    steps += 1;
    if (order.amount > average && vips.has(order.customer)) {
      counted.add(order.customer);
    }
  }
  return counted.size;
}

// Verification: 300 repeatable small shops with repeated customers and amounts.
for (let seed = 0; seed < 300; seed += 1) {
  const orders = [];
  const vipIds = [];
  for (let index = 0; index < seed % 9; index += 1) {
    orders.push({ customer: 'c' + ((seed + index * 3) % 5), amount: (seed * (index + 3) * 7) % 20 });
  }
  for (let index = 0; index < seed % 4; index += 1) {
    vipIds.push('c' + ((seed + index) % 6));
  }
  assert.equal(loyalVipCountFast(orders, vipIds), loyalVipCountBrute(orders, vipIds));
}

const manyOrders = [];
const manyVips = [];
for (let index = 0; index < 1000; index += 1) {
  manyOrders.push({ customer: 'c' + (index % 20), amount: (index * 37) % 100 });
}
for (let index = 0; index < 10; index += 1) {
  manyVips.push('c' + index);
}
assert.deepEqual(measure(() => loyalVipCountBrute(manyOrders, manyVips)), { answer: 10, steps: 1005230 });
assert.deepEqual(measure(() => loyalVipCountFast(manyOrders, manyVips)), { answer: 10, steps: 2010 });
const shop = [
  { customer: 'ann', amount: 10 }, { customer: 'bo', amount: 30 }, { customer: 'ann', amount: 50 },
  { customer: 'cy', amount: 5 }, { customer: 'cy', amount: 40 }, { customer: 'bo', amount: 60 },
];
assert.deepEqual(measure(() => loyalVipCountFast(shop, ['ann', 'cy'])), { answer: 2, steps: 14 });
assert.equal(loyalVipCountFast([], []), 0);
console.log('Solution 50: all tests passed (average once, two sets)');
```

**Dry run of the improved approach:** the example. Pass 1 adds the six amounts: 195 (6 steps), so the average is 32.5. The VIP set is `{ann, cy}` (2 steps). Pass 2 (6 steps): ann 10 no, bo 30 no, ann 50 big and VIP, add ann; cy 5 no; cy 40 big and VIP, add cy; bo 60 big but not VIP. The counted set is `{ann, cy}`, size 2. Total 14 steps against 42.

**Time complexity of the improved approach:** O(n + v) on average for `n` orders and `v` VIP names.

**Space complexity of the improved approach:** O(v + c) auxiliary for the two sets.

**Trade-offs:** Three small fixes turn 1,005,230 steps into 2,010 for 1,000 orders, and the largest gain comes from the one that is easiest to miss: the average hidden inside the loop (a million of those steps). The two sets cost memory for the VIP names and the counted customers. The verification over 300 small shops, including repeated customers, repeated amounts and empty VIP lists, is what makes it safe to change three things at once. Fix one spot at a time, compare with the brute force after each change, and stop when the counts no longer matter for your input sizes.
