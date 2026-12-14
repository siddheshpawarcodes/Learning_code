# Sliding Window: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Two Pointers](../02-two-pointers/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Recognise a contiguous-stretch question (subarray or substring) and decide whether it needs a fixed-size or a variable-size window.
- Slide a fixed window with "add the entering item, drop the leaving item", including the first window and the index of the leaving item.
- Grow and shrink a variable window, and say where to record the answer for the longest and for the shortest flavour.
- Keep the right **state**: a running total, a count of rule-breakers, a frequency `Map`, a product, or a counter of what is still missing.
- Count windows with `right - left + 1`, and count "exactly `k`" as "at most `k`" minus "at most `k - 1`".
- Reframe a question (the cards at both ends, the ones to gather, removals from the ends) as a window over the middle.
- Explain why a window is O(n) although a loop sits inside a loop, and when it does not apply (negative numbers, maximum inside the window).
- Write the brute-force idea first, measure it, and then show what the window saved.

## The concept in brief

A **sliding window** is a frame over a contiguous part of the data, described by two edges `left` and `right` (both inclusive) and a **state** that summarises what is inside. When an edge moves, the state is updated for the one item that entered or left, so no stretch is ever added up again from scratch.

| Shape | Edges | State | Typical tasks |
|---|---|---|---|
| Fixed size `k` | `right` moves, the item at `right - k` leaves | a total, a count, a `Map` | best total of `k` neighbours, distinct values per block |
| Variable, longest | expand `right`, shrink `left` **while invalid** | whatever the rule needs | longest run within a budget, no repeats, at most `k` kinds |
| Variable, shortest | expand `right`, shrink `left` **while valid** | whatever the goal needs | shortest run reaching a quota, minimum window substring |
| Counting windows | same as variable | same | add `right - left + 1` for each `right` |

The skill that matters most is **recognition**. Words such as "consecutive", "contiguous", "subarray", "substring" and "stretch" point to a window. A sum rule over numbers that may be negative, a question that needs the maximum inside the window, or items that need not be neighbours point away from it.

## Syntax and important rules

There is no new syntax: `for` and `while` loops, indexing, and sometimes a `Map`.

```text
Fixed size k                         Variable size
build window [0 .. k-1] once         left = 0
for right = k .. n-1:                for right = 0 .. n-1:
  add items[right]                     add items[right]
  drop items[right - k]                while (window breaks the rule): drop items[left]; left += 1
  record                               record (longest: here; shortest: inside the while)
```

1. **Say what `left`, `right` and the state mean** in a comment, before the loop.
2. The size of an inclusive window is `right - left + 1`. There are `n - k + 1` windows of size `k`.
3. **Entering and leaving mirror each other.** Whatever the "enter" lines do to the state, the "leave" lines undo.
4. **Shrink with `while`, not `if`.** One new item can push several old items out.
5. **Longest:** record after the shrinking loop. **Shortest:** record inside the loop that runs while the goal holds.
6. Guard a fixed window: when `k` is 0, negative or larger than the data, return what the problem says before any loop.
7. A `Map` key whose count reaches 0 must be deleted if you read `map.size` as "different items".
8. Before shrinking, finish this sentence: "`left` can be dropped because every window that starts here and ends at `right` or later is also invalid, since ...". Sum rules need non-negative numbers for that sentence to be true.
9. Complexity: say what `n` and `k` mean. Each index enters once and leaves at most once, so the pointer moves are at most `2n`. Auxiliary space is O(1) for a number state and O(d) for a `Map` with `d` different keys.
10. From Problem 21 on, most solutions show the brute-force idea first and then an `#### Improved approach` with the window.

## Worked examples

### Worked Example 1: Smallest Total of k Neighbours

**Restate the task.** Given `numbers` and a window size `windowSize`, return the smallest total of any block of that many neighbours, or `null` if no such block exists.

**Example by hand.** `[4, 2, 7, 1, 3, 8, 2, 6, 5, 9]` with size 3: the totals are 13, 10, 11, 12, 13, 16, 13, 20, so the answer is 10.

**Thinking.** The first window is added from scratch once. Each step to the right adds the entering item and subtracts the leaving item, which sits at `right - windowSize`. We keep the smallest total seen.

**Pseudocode.**

```text
if windowSize <= 0 or windowSize > length: return null
windowSum = total of the first windowSize numbers; smallest = windowSum
for right from windowSize to the last index:
    windowSum = windowSum + numbers[right] - numbers[right - windowSize]
    smallest = min(smallest, windowSum)
return smallest
```

**Code, with a test and its verified output.**

```js
function smallestWindowTotal(numbers, windowSize) {
  if (windowSize <= 0 || windowSize > numbers.length) {
    return null;
  }
  let windowSum = 0;
  for (let index = 0; index < windowSize; index += 1) {
    windowSum += numbers[index];
  }
  let smallest = windowSum;
  for (let right = windowSize; right < numbers.length; right += 1) {
    windowSum += numbers[right];
    windowSum -= numbers[right - windowSize];
    if (windowSum < smallest) {
      smallest = windowSum;
    }
  }
  return smallest;
}

console.log(smallestWindowTotal([4, 2, 7, 1, 3, 8, 2, 6, 5, 9], 3));
console.log(smallestWindowTotal([5], 1));
console.log(smallestWindowTotal([1, 2], 3));
```

```output
10
5
null
```

**Why it works, by trace.** The first window `4, 2, 7` totals 13. Next: `13 + 1 - 4 = 10`, then `10 + 3 - 2 = 11`, then `11 + 8 - 7 = 12`, and so on. The smallest is 10. Time O(n), auxiliary space O(1).

### Worked Example 2: Shortest Stretch With Both Colours

**Restate the task.** A row of lamps is a string of `'R'` (red), `'B'` (blue) and `'G'` (green). Return the length of the shortest stretch of neighbouring lamps that contains at least one red and at least one blue, or `0` if no stretch does.

**Example by hand.** `'GRGGBRG'`: the stretch `'BR'` (positions 4 and 5) has both colours, and no single lamp can, so the answer is 2.

**Thinking.** This is the **shortest** flavour. The state is two counters: reds and blues inside the window. After each expansion, while the window holds both colours, record its size and let the leftmost lamp leave to see whether a smaller window still works.

**Pseudocode.**

```text
redCount = 0, blueCount = 0, left = 0, shortest = infinity
for right from 0 to the last index:
    count lamps[right] if it is red or blue
    while redCount > 0 and blueCount > 0:
        shortest = min(shortest, right - left + 1)
        uncount lamps[left] if it is red or blue; left = left + 1
return 0 if shortest is still infinity, otherwise shortest
```

**Code, with a test and its verified output.**

```js
function shortestRedAndBlue(lamps) {
  let redCount = 0;
  let blueCount = 0;
  let left = 0;
  let shortest = Infinity;

  for (let right = 0; right < lamps.length; right += 1) {
    if (lamps[right] === 'R') {
      redCount += 1;
    } else if (lamps[right] === 'B') {
      blueCount += 1;
    }
    while (redCount > 0 && blueCount > 0) {
      shortest = Math.min(shortest, right - left + 1);
      if (lamps[left] === 'R') {
        redCount -= 1;
      } else if (lamps[left] === 'B') {
        blueCount -= 1;
      }
      left += 1;
    }
  }
  return shortest === Infinity ? 0 : shortest;
}

console.log(shortestRedAndBlue('GRGGBRG'));
console.log(shortestRedAndBlue('RRRR'));
console.log(shortestRedAndBlue('BR'));
```

```output
2
0
2
```

**Why it works, by trace.** For `'GRGGBRG'`: at `right = 4` the window `R, G, G, B` (positions 1 to 4) has both colours, so record 4 and drop the red. At `right = 5` the window `G, G, B, R` is valid: record 4, drop a green, record 3, drop a green, record 2, drop the blue, and the loop stops. Time O(n), auxiliary space O(1).

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice.** Say in your own words what goes in and what must come out, and check the `Example` block.
3. **Name the shape first:** fixed or variable, longest or shortest, which state. Only then write code.
4. **Open the hints one at a time.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
5. **Dry run on paper** with a table: one row per move of `right`, columns for `left`, the state and the best so far.
6. **Write your code in a separate file** (for example `problem-07.js`), call it on the examples, and tick the practice boxes.
7. **Then read the solution.** From Problem 21 on, try the brute-force idea first and compare it with the window version.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 direct uses of one idea, 11 to 20 variations), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium** (interview-style). Arrays are written like `[1, 2, 3]`, and `null` means "nothing found" when a problem says so.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Every Window of Size k | Beginner | Window start indexes and the `n - k + 1` count |
| 2 | Opening and Closing Windows | Beginner | The first window and the index of the last window |
| 3 | Rolling Totals | Beginner | Add one, drop one, collecting every total |
| 4 | Best Window Start | Beginner | Remembering where the best window begins |
| 5 | Highest Average Stretch | Beginner | Comparing totals and dividing once at the end |
| 6 | Count Busy Windows | Beginner | Counting windows that meet a threshold |
| 7 | Vowels in Every Block | Beginner | A fixed window over a string |
| 8 | Dry Windows | Beginner | State is a count of rule-breakers |
| 9 | Rising Windows | Beginner | Comparing each window with the one before |
| 10 | Fix the Missing Window | Beginner | Debugging a loop bound that skips the last window |
| 11 | Distinct Values in Every Window | Beginner | A frequency `Map` in a fixed window |
| 12 | Count the Shrinks | Beginner | Counting pointer moves to see the O(n) bound |
| 13 | Fix the Wrong Leaver | Beginner | Debugging a shrink that updates the state wrongly |
| 14 | Shortest Stretch Reaching a Quota | Beginner | Shortest flavour, returning the positions |
| 15 | Where the Longest Stretch Starts | Beginner | Longest flavour, returning start and length |
| 16 | Score the Meal Plan | Beginner | Judging each window against two thresholds |
| 17 | Fewest Repaints | Beginner | Fixed window, minimising a count of bad items |
| 18 | Measure Both Ways | Beginner | Counting the operations of brute force and window |
| 19 | Two Kinds of Fruit | Beginner | At most two kinds, deleting zero-count keys |
| 20 | Trailing Totals With a Warm-Up | Beginner | A window that is still filling up |
| 21 | Count Windows Within Budget | Basic | Counting valid windows with `right - left + 1` |
| 22 | Repeated DNA Pieces | Basic | Fixed window over a string with a count `Map` |
| 23 | Burst Alarm | Basic | A window defined by a time span, not a size |
| 24 | Longest Run With K Rest Days | Basic | Longest window on a binary array |
| 25 | Jump Past the Repeat | Basic | A last-seen `Map` that moves `left` in one jump |
| 26 | Gather the Ones | Basic | A window size taken from the data |
| 27 | Longest Line of Words | Basic | A window cost that includes the spaces |
| 28 | Spot the Failing Input | Basic | Finding where the window breaks with negative numbers |
| 29 | Count Stretches With At Most K Kinds | Basic | Counting windows with a `Map` state |
| 30 | Edit Within Budget | Basic | A window over costs computed from two strings |
| 31 | Calm the Cashier | Intermediate | A fixed window that adds a gain to a base |
| 32 | Cards From Either End | Intermediate | Reframing as a window over the middle |
| 33 | Product Under a Limit | Intermediate | A product as the state, undone by division |
| 34 | Longest Run With Exact Total | Intermediate | Matching an exact total with non-negative numbers |
| 35 | Best Block With No Repeats | Intermediate | A set and a total in one window |
| 36 | Count Substrings With All Three Letters | Intermediate | Counting the valid starts when validity grows |
| 37 | Find All Anagram Starts | Intermediate | A fixed window with a counter of what is missing |
| 38 | Best Window Around the Ring | Intermediate | A fixed window that wraps with `%` |
| 39 | Last K Distinct Tracker | Intermediate | A streaming window in a class with a circular buffer |
| 40 | Best Distinct Block of Size k | Intermediate | A fixed window that must hold only different values |
| 41 | Minimum Window Substring | Medium | Shortest window covering letters with repeats |
| 42 | Longest Run After K Changes | Medium | Validity from size minus the most common letter |
| 43 | Most Equal Items After k Increments | Medium | Sort first, then a window with a cost formula |
| 44 | Exactly K Kinds | Medium | At most `k` minus at most `k - 1` |
| 45 | Binary Stretches With a Given Total | Medium | The "exactly" trick on a binary array |
| 46 | Score Below the Limit | Medium | A state that multiplies sum and length |
| 47 | Shrink the Ends to Zero | Medium | Removing from the ends as a middle window |
| 48 | Smallest Window With Every Letter | Medium | A required set taken from the text itself |
| 49 | Two Windows That Do Not Touch | Medium | Two fixed windows combined with best-so-far arrays |
| 50 | Allow One Duplicate | Medium | A counter of extra copies as the window state |

## Problems

### Problem 01: Every Window of Size k

- **Difficulty:** Beginner
- **Concepts:** window start index, `n - k + 1` windows, an inner loop for the items of one window
- **Problem description:** A **window** of size `k` is `k` neighbouring items. Write `listWindows(items, k)` that returns every window of size `k`, from left to right, each as its own small array. If `k` is 0 or negative, or larger than the array, there are no windows and the result is an empty array. Build each window with a loop instead of `slice`, so you see exactly which indexes belong to it.
- **Input:** `items`, an array of any values; `k`, a whole number.
- **Output:** An array of arrays.
- **Constraints:** `0 <= items.length <= 200`; `k` may be any whole number from `-5` to `300`.
- **Example:**

  ```text
  Input:  listWindows([1, 2, 3, 4], 2)
  Output: [[1, 2], [2, 3], [3, 4]]
  Input:  listWindows([5, 6, 7], 3)
  Output: [[5, 6, 7]]
  Input:  listWindows([1, 2], 3)
  Output: []
  ```

- **Explanation:** Four items and `k = 2` give `4 - 2 + 1 = 3` windows, starting at indexes 0, 1 and 2. Three items and `k = 3` give one window. Two items cannot hold a window of 3.
- **Hints:**
  - **Hint 1:** How many windows of size 2 fit in four items? At which index does the last one start?
  - **Hint 2:** Loop over the **start** index. For each start, a second loop copies the items from `start` up to `start + k - 1`.
  - **Hint 3:** If `k <= 0` or `k > items.length`, return an empty array. Otherwise, for `start` from 0 while `start <= items.length - k`: begin an empty piece, add `items[start + offset]` for `offset` from 0 to `k - 1`, then add the piece to the result.
- **Starter code:**

  ```js
  function listWindows(items, k) {
    // TODO: for every start index, collect the k items that begin there
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Opening and Closing Windows

- **Difficulty:** Beginner
- **Concepts:** the first window, the last window, a guard clause
- **Problem description:** A shop records its sales for each day. Write `firstAndLastTotals(sales, k)` that returns a two-item array: the total of the **first** `k` days and the total of the **last** `k` days. If no window of `k` days exists (`k` is 0 or negative, or larger than the list), return `null`. The two windows may be the same window.
- **Input:** `sales`, an array of numbers (negative numbers are allowed); `k`, a whole number.
- **Output:** `[firstTotal, lastTotal]`, or `null`.
- **Constraints:** `0 <= sales.length <= 1000`.
- **Example:**

  ```text
  Input:  firstAndLastTotals([4, 1, 3, 6, 2, 5], 3)
  Output: [8, 13]
  Input:  firstAndLastTotals([7, 2], 2)
  Output: [9, 9]
  Input:  firstAndLastTotals([1, 2], 3)
  Output: null
  ```

- **Explanation:** The first window is `4, 1, 3` and totals 8. With 6 items, the last window starts at index `6 - 3 = 3` and holds `6, 2, 5`, which totals 13. With two items and `k = 2`, the single window is both first and last.
- **Hints:**
  - **Hint 1:** The first window starts at index 0. Where must the last window end?
  - **Hint 2:** The last window ends at index `n - 1` and holds `k` items, so it starts at `n - k`.
  - **Hint 3:** Return `null` for a bad `k`. Add `sales[index]` for `index` from 0 to `k - 1` into `firstTotal`, and add `sales[index]` for `index` from `n - k` to `n - 1` into `lastTotal`. Return both.
- **Starter code:**

  ```js
  function firstAndLastTotals(sales, k) {
    // TODO: guard against a bad k, then add up the first and the last k items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Rolling Totals

- **Difficulty:** Beginner
- **Concepts:** add the entering item, drop the leaving item, collecting results
- **Problem description:** A weather app shows a "7-day total" for every day. Write `rollingTotals(items, k)` that returns the total of every window of size `k`, from left to right. Do **not** add each window from scratch: add the first window once, then for each step add the item that enters and subtract the item that leaves. If no window of that size exists, return an empty array.
- **Input:** `items`, an array of numbers (negative numbers are allowed); `k`, a whole number.
- **Output:** An array of window totals (`items.length - k + 1` of them).
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  rollingTotals([4, 1, 3, 6, 2, 5], 3)
  Output: [8, 10, 11, 13]
  Input:  rollingTotals([2, 2, 2], 1)
  Output: [2, 2, 2]
  Input:  rollingTotals([1], 2)
  Output: []
  ```

- **Explanation:** The first window `4, 1, 3` totals 8. Then `8 + 6 - 4 = 10`, then `10 + 2 - 1 = 11`, then `11 + 5 - 3 = 13`.
- **Hints:**
  - **Hint 1:** Between two neighbouring windows, how many items change?
  - **Hint 2:** When `right` is the new last index, the item that fell off the left side is at `right - k`.
  - **Hint 3:** Guard the bad `k`. Add the first `k` items into `windowSum` and push it to the result. Then for `right` from `k` to the last index: `windowSum += items[right]`, `windowSum -= items[right - k]`, push `windowSum`.
- **Starter code:**

  ```js
  function rollingTotals(items, k) {
    // TODO: build the first window once, then add one and drop one per step
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Best Window Start

- **Difficulty:** Beginner
- **Concepts:** remembering where the best window begins, ties, negative totals
- **Problem description:** A farm records daily rainfall adjustments (some negative). Write `bestWindowStart(items, k)` that returns the **start index** of the window of `k` neighbours with the largest total. If several windows tie, return the earliest start. If no window of size `k` exists, return `-1`. Start your best total from the first window, not from 0, because every total may be negative.
- **Input:** `items`, an array of numbers; `k`, a whole number.
- **Output:** A start index, or `-1`.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  bestWindowStart([2, 1, 5, 1, 3, 2], 3)
  Output: 2
  Input:  bestWindowStart([-3, -1, -2, -5], 2)
  Output: 1
  Input:  bestWindowStart([1], 2)
  Output: -1
  ```

- **Explanation:** The totals of the windows of size 3 are 8, 7, 9 and 6, so the best one (9) starts at index 2. In the second example the totals are -4, -3 and -7, and the best (-3) starts at 1.
- **Hints:**
  - **Hint 1:** Keep two variables: the best total so far and the index where it started.
  - **Hint 2:** The window that ends at `right` starts at `right - k + 1`.
  - **Hint 3:** Set `bestTotal` to the first window's total and `bestStart` to 0. After each slide, if `windowSum > bestTotal` (strictly bigger, so ties keep the earlier start), store the new total and `right - k + 1`.
- **Starter code:**

  ```js
  function bestWindowStart(items, k) {
    // TODO: slide the window and remember the start of the largest total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Highest Average Stretch

- **Difficulty:** Beginner
- **Concepts:** fixed window, comparing totals instead of averages, one division at the end
- **Problem description:** A sensor logs a reading every minute. Write `highestAverage(readings, k)` that returns the largest **average** of any `k` consecutive readings, or `null` if there is no such block. All windows have the same size, so the window with the largest total also has the largest average: compare totals while sliding, and divide only once at the end.
- **Input:** `readings`, an array of numbers (negative values are allowed); `k`, a whole number.
- **Output:** A number (it may have decimals), or `null`.
- **Constraints:** `0 <= readings.length <= 10000`.
- **Example:**

  ```text
  Input:  highestAverage([1, 12, -5, -6, 50, 3], 4)
  Output: 12.75
  Input:  highestAverage([5], 1)
  Output: 5
  Input:  highestAverage([1, 2], 3)
  Output: null
  ```

- **Explanation:** The windows of size 4 total 2, 51 and 42. The best total is 51, and `51 / 4 = 12.75`.
- **Hints:**
  - **Hint 1:** Does the window with the largest total also have the largest average when all windows have the same size?
  - **Hint 2:** Slide with add-one-drop-one and keep the largest total.
  - **Hint 3:** Return `null` for a bad `k`. Track `bestTotal` exactly as in a best-total search, and after the loop return `bestTotal / k`.
- **Starter code:**

  ```js
  function highestAverage(readings, k) {
    // TODO: find the largest window total, then divide by k once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Count Busy Windows

- **Difficulty:** Beginner
- **Concepts:** fixed window, counting windows, testing the first window too
- **Problem description:** A museum records its visitors for each day. A window of `k` days is **busy** when its total is at least `threshold`. Write `countBusyWindows(visitors, k, threshold)` that returns how many busy windows there are. Slide with add-one-drop-one, and remember that the very first window must be tested as well, not only the windows after a slide. If no window of size `k` exists, return 0.
- **Input:** `visitors`, an array of whole numbers; `k`, a whole number; `threshold`, a number.
- **Output:** A whole number: how many windows have a total `>= threshold`.
- **Constraints:** `0 <= visitors.length <= 10000`.
- **Example:**

  ```text
  Input:  countBusyWindows([2, 3, 1, 4, 2], 2, 5)
  Output: 3
  Input:  countBusyWindows([1, 1, 1], 3, 4)
  Output: 0
  Input:  countBusyWindows([4], 1, 4)
  Output: 1
  ```

- **Explanation:** The windows of size 2 total 5, 4, 5 and 6. Three of them reach 5. The only window of `[1, 1, 1]` totals 3, which is below 4. A single day with 4 visitors meets a threshold of 4, because the rule says "at least".
- **Hints:**
  - **Hint 1:** The loop that slides starts at index `k`. Which window does it not test?
  - **Hint 2:** Build the first window, test it, and only then slide and test after every step.
  - **Hint 3:** Guard the bad `k`. Set `busyCount` to 1 if the first total is `>= threshold`, else 0. For `right` from `k` to the end: update `windowSum` (add `visitors[right]`, subtract `visitors[right - k]`) and add 1 to `busyCount` when `windowSum >= threshold`.
- **Starter code:**

  ```js
  function countBusyWindows(visitors, k, threshold) {
    // TODO: slide the window and count the totals that reach the threshold
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Vowels in Every Block

- **Difficulty:** Beginner
- **Concepts:** fixed window over a string, a counter as the state
- **Problem description:** A window works on text as well as on numbers. Write `mostVowelsInBlock(text, k)` that returns the largest number of vowels (`a`, `e`, `i`, `o`, `u`, lower case) found in any block of `k` consecutive letters. The state is one counter: when a letter enters and it is a vowel, add 1; when a letter leaves and it is a vowel, subtract 1.
- **Input:** `text`, a string of lower-case letters; `k`, a whole number.
- **Output:** A whole number.
- **Constraints:** `1 <= k <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  mostVowelsInBlock('abciiidef', 3)
  Output: 3
  Input:  mostVowelsInBlock('rhythms', 4)
  Output: 0
  Input:  mostVowelsInBlock('leetcode', 3)
  Output: 2
  ```

- **Explanation:** The block `iii` has three vowels. `rhythms` has no vowels at all. In `leetcode` the blocks `lee`, `eet` and `ode` hold two vowels each, and no block holds three.
- **Hints:**
  - **Hint 1:** What number would you keep for a block of numbers? What is the matching number for letters?
  - **Hint 2:** Write a small helper `isVowel(letter)`. Use it for the letter that enters and for the letter that leaves.
  - **Hint 3:** Count the vowels in the first `k` letters into `vowels` and set `most = vowels`. For `right` from `k` to the end: add 1 if `text[right]` is a vowel, subtract 1 if `text[right - k]` is a vowel, update `most`.
- **Starter code:**

  ```js
  function mostVowelsInBlock(text, k) {
    // TODO: keep a vowel count for the current block of k letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Dry Windows

- **Difficulty:** Beginner
- **Concepts:** the state is a count of rule-breakers, a window is valid when the count is 0
- **Problem description:** A farmer records rainfall per day in millimetres. A window of `k` days is **dry** when none of its days has any rain (every value is 0). Write `countDryWindows(rainfall, k)` that counts the dry windows. Do not re-check every day of every window: keep the number of **rainy days** inside the window, and add or subtract 1 when a rainy day enters or leaves.
- **Input:** `rainfall`, an array of numbers that are 0 or more; `k`, a whole number.
- **Output:** A whole number. If no window of size `k` exists, return 0.
- **Constraints:** `0 <= rainfall.length <= 10000`.
- **Example:**

  ```text
  Input:  countDryWindows([0, 0, 3, 0, 0, 0], 2)
  Output: 3
  Input:  countDryWindows([1, 2], 1)
  Output: 0
  Input:  countDryWindows([0, 0, 0], 3)
  Output: 1
  ```

- **Explanation:** The windows of size 2 are `[0,0]` (dry), `[0,3]`, `[3,0]` (both rainy), `[0,0]` (dry) and `[0,0]` (dry), so 3 are dry. In `[1, 2]` every single day has rain.
- **Hints:**
  - **Hint 1:** A window is dry exactly when the number of rainy days inside it is 0.
  - **Hint 2:** A day is rainy when its value is greater than 0. The leaving day must be checked with the same test as the entering day.
  - **Hint 3:** Count the rainy days of the first window. Count that window as dry if the count is 0. For each later `right`: add 1 if `rainfall[right] > 0`, subtract 1 if `rainfall[right - k] > 0`, and count the window if `rainyDays === 0`.
- **Starter code:**

  ```js
  function countDryWindows(rainfall, k) {
    // TODO: keep rainyDays for the current window and count the windows where it is 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Rising Windows

- **Difficulty:** Beginner
- **Concepts:** comparing a window with the previous one, previous total
- **Problem description:** A shop wants to know how often its recent sales are growing. Write `countRisingWindows(sales, k)` that counts the windows of `k` days whose total is **strictly greater** than the total of the window just before it. The first window has no window before it, so it is never counted. Keep the previous total in a variable before you update the running total. Notice what makes a total grow, because it leads to a shortcut.
- **Input:** `sales`, an array of numbers; `k`, a whole number.
- **Output:** A whole number. If fewer than two windows exist, the answer is 0.
- **Constraints:** `0 <= sales.length <= 10000`.
- **Example:**

  ```text
  Input:  countRisingWindows([1, 3, 2, 5, 4], 2)
  Output: 3
  Input:  countRisingWindows([5, 4, 3, 2], 2)
  Output: 0
  Input:  countRisingWindows([1, 2], 2)
  Output: 0
  ```

- **Explanation:** The totals of the windows of size 2 are 4, 5, 7 and 9, which rise three times. The second list gives 9, 7, 5, which never rises. The last list has one window only, so nothing can be compared.
- **Hints:**
  - **Hint 1:** Each step changes the total by `entering - leaving`. When does that make the total grow?
  - **Hint 2:** Save the old total in `previousSum` before you add and subtract.
  - **Hint 3:** After the first window, loop `right` from `k`. Store `previousSum = windowSum`, update `windowSum`, and add 1 to the count when `windowSum > previousSum`.
- **Starter code:**

  ```js
  function countRisingWindows(sales, k) {
    // TODO: compare each new window total with the previous one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Fix the Missing Window

- **Difficulty:** Beginner
- **Concepts:** debugging a loop bound, the last window, off-by-one
- **Problem description:** Dana wrote `bestWindowTotal(items, k)` to return the largest total of `k` neighbouring numbers. It passes many of her tests, but it returns a wrong answer when the best window is the **last** one. Run the starter code on the first example, find out why, and fix it. Change as little as possible.
- **Input:** `items`, an array of numbers; `k`, a whole number.
- **Output:** The largest window total, or `null` when no window of size `k` exists.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  bestWindowTotal([1, 2, 3, 10], 2)
  Output: 13
  Input:  bestWindowTotal([9, 1, 1, 1], 2)
  Output: 10
  Input:  bestWindowTotal([4], 1)
  Output: 4
  ```

- **Explanation:** The window totals of the first list are 3, 5 and 13, so the answer is 13. The starter code returns 5 because it never looks at the last window `3, 10`.
- **Hints:**
  - **Hint 1:** Which values does `right` take in the loop? Write them down for the first example.
  - **Hint 2:** The last window is the one where `right` equals the index of the last item.
  - **Hint 3:** Compare the loop condition with the largest valid index, which is `items.length - 1`. The loop must run for that index too, so make the condition allow it.
- **Starter code:**

  ```js
  function bestWindowTotal(items, k) {
    if (k <= 0 || k > items.length) {
      return null;
    }
    let windowSum = 0;
    for (let index = 0; index < k; index += 1) {
      windowSum += items[index];
    }
    let best = windowSum;
    // TODO: this loop has a bug. Find it and fix it.
    for (let right = k; right < items.length - 1; right += 1) {
      windowSum += items[right];
      windowSum -= items[right - k];
      best = Math.max(best, windowSum);
    }
    return best;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Distinct Values in Every Window

- **Difficulty:** Beginner
- **Concepts:** fixed window, frequency `Map` as the state, deleting a key when its count reaches 0
- **Problem description:** A streaming service logs the id of the show watched in every session. Write `distinctPerWindow(items, k)` that returns, for each window of `k` neighbouring items, how many **different** values it contains. Keep a `Map` from value to how many times it appears in the window. When a value leaves and its count reaches 0, delete its key, so that `counts.size` is always the number of different values. If no window of size `k` exists, return an empty array.
- **Input:** `items`, an array of numbers or strings; `k`, a whole number.
- **Output:** An array with one count per window, left to right.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  distinctPerWindow([1, 2, 1, 3, 3], 3)
  Output: [2, 3, 2]
  Input:  distinctPerWindow([7, 7, 7], 2)
  Output: [1, 1]
  Input:  distinctPerWindow([4], 2)
  Output: []
  ```

- **Explanation:** The windows are `[1,2,1]` (values 1 and 2), `[2,1,3]` (three values) and `[1,3,3]` (values 1 and 3). In `[7,7,7]` each window holds only the value 7.
- **Hints:**
  - **Hint 1:** What do you need to remember about each value so that you can tell when it has left the window completely?
  - **Hint 2:** Entering: `counts.set(value, (counts.get(value) || 0) + 1)`. Leaving: subtract 1, and call `counts.delete(value)` when the result is 0.
  - **Hint 3:** Fill the `Map` with the first `k` items and push `counts.size`. For each later `right`: add `items[right]`, remove `items[right - k]`, push `counts.size`.
- **Starter code:**

  ```js
  function distinctPerWindow(items, k) {
    // TODO: keep a Map of counts for the window and report its size for every window
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Count the Shrinks

- **Difficulty:** Beginner
- **Concepts:** counting pointer moves, why a loop inside a loop is still O(n), predict then implement
- **Problem description:** In the "longest run within a budget" window, `right` expands one step per pass and `left` shrinks **while the total is over the budget**. First **predict**: for `[1, 2, 3, 4]` with budget 100, how many times does `left` move? And for `[9, 9, 9, 9]` with budget 5? Then write `countLeftMoves(dailyCosts, budget)` that runs that window and returns how many times `left` moved forward in total. This shows that `left` never moves more than `n` times in a whole run.
- **Input:** `dailyCosts`, an array of numbers that are 0 or more; `budget`, a number that is 0 or more.
- **Output:** The total number of times `left` moved.
- **Constraints:** `0 <= dailyCosts.length <= 10000`.
- **Example:**

  ```text
  Input:  countLeftMoves([3, 1, 2, 7, 4, 2, 1, 1, 5], 8)
  Output: 6
  Input:  countLeftMoves([1, 2, 3, 4], 100)
  Output: 0
  Input:  countLeftMoves([9, 9, 9, 9], 5)
  Output: 4
  ```

- **Explanation:** In the first list, the `7` forces out `3, 1, 2` (3 moves) and then `7` itself leaves when `4` arrives (1 move). The final `5` forces out `4` and `2` (2 moves): 6 in total. In the second list nothing is ever over budget. In the third, each `9` is over budget on its own and leaves at once.
- **Hints:**
  - **Hint 1:** Where in the usual window loop does `left` change?
  - **Hint 2:** Keep `leftMoves` next to `left`, and add 1 to it each time `left` moves.
  - **Hint 3:** For each `right`: add `dailyCosts[right]` to `total`; while `total > budget`: subtract `dailyCosts[left]`, move `left` forward and add 1 to `leftMoves`. Return `leftMoves` after the loop.
- **Starter code:**

  ```js
  function countLeftMoves(dailyCosts, budget) {
    // TODO: run the expand-and-shrink window and count how often left moves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Wrong Leaver

- **Difficulty:** Beginner
- **Concepts:** debugging, the leaving item is read before `left` moves, mirroring enter and leave
- **Problem description:** `longestStretchUnder(costs, limit)` should return the length of the longest run of neighbouring costs (all zero or more) whose total is at most `limit`. Its author moved `left` first and then subtracted `costs[left]`. The code runs without errors but returns wrong lengths. Explain which item the starter code subtracts, and fix the two lines so that the item that **leaves** is the one that is subtracted.
- **Input:** `costs`, an array of numbers that are 0 or more; `limit`, a number that is 0 or more.
- **Output:** The length of the longest run whose total is at most `limit` (0 if none).
- **Constraints:** `0 <= costs.length <= 10000`.
- **Example:**

  ```text
  Input:  longestStretchUnder([5, 1, 1], 5)
  Output: 2
  Input:  longestStretchUnder([6, 1, 1, 1], 3)
  Output: 3
  Input:  longestStretchUnder([1, 2, 3, 4], 100)
  Output: 4
  ```

- **Explanation:** In the first list the run `1, 1` totals 2, and `5, 1` totals 6 (too much), so the answer is 2. The starter code gives 1 here. In the second list the `6` is over the limit alone, and the run `1, 1, 1` totals 3.
- **Hints:**
  - **Hint 1:** Run the starter code on `[5, 1, 1]` with limit 5 by hand. After `left += 1`, which index does `costs[left]` read?
  - **Hint 2:** The item that leaves the window is the one at the **old** value of `left`, before `left` moves.
  - **Hint 3:** Swap the order of the two lines: first subtract the item at `left`, then move `left` forward.
- **Starter code:**

  ```js
  function longestStretchUnder(costs, limit) {
    let left = 0;
    let stretchTotal = 0;
    let longest = 0;
    for (let right = 0; right < costs.length; right += 1) {
      stretchTotal += costs[right];
      while (stretchTotal > limit) {
        // TODO: the wrong item is subtracted. Fix the two lines below.
        left += 1;
        stretchTotal -= costs[left];
      }
      longest = Math.max(longest, right - left + 1);
    }
    return longest;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Shortest Stretch Reaching a Quota

- **Difficulty:** Beginner
- **Concepts:** variable window, shortest flavour, recording inside the shrinking loop, returning positions
- **Problem description:** A warehouse worker packs orders in the order they arrive and wants to reach a `quota` of items with the fewest consecutive orders. Write `shortestQuotaRun(orders, quota)` that returns `[start, end]` (both inclusive) of the **shortest** run of neighbouring orders whose total is at least `quota`. If two runs are equally short, return the earlier one. If no run reaches the quota, return `null`. All order sizes are positive.
- **Input:** `orders`, an array of positive numbers; `quota`, a positive number.
- **Output:** `[start, end]` or `null`.
- **Constraints:** `0 <= orders.length <= 10000`.
- **Example:**

  ```text
  Input:  shortestQuotaRun([2, 3, 1, 2, 4, 3], 7)
  Output: [4, 5]
  Input:  shortestQuotaRun([1, 1, 1], 10)
  Output: null
  Input:  shortestQuotaRun([5, 2, 5, 2], 7)
  Output: [0, 1]
  ```

- **Explanation:** In the first list `4 + 3 = 7` at positions 4 and 5, and no single order reaches 7. In the third list the runs at `[0, 1]`, `[1, 2]` and `[2, 3]` all total 7 and are equally short, so the earliest wins.
- **Hints:**
  - **Hint 1:** After adding a new order, while the total is at least the quota the window is valid, so look for a smaller valid one.
  - **Hint 2:** Record the window **inside** the `while`, together with `left`, because the window is valid only while the loop runs.
  - **Hint 3:** For each `right`: add `orders[right]`. While `total >= quota`: if `right - left + 1` is strictly smaller than the best length, store the length and `left`; then subtract `orders[left]` and move `left`. Build `[start, start + length - 1]` at the end, or return `null`.
- **Starter code:**

  ```js
  function shortestQuotaRun(orders, quota) {
    // TODO: expand right, and shrink left while the quota is still reached
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Where the Longest Stretch Starts

- **Difficulty:** Beginner
- **Concepts:** variable window, longest flavour, returning an object with the start and the length
- **Problem description:** A traveller spends a different amount each day and has a total `budget`. Write `longestAffordableStretch(dailyCosts, budget)` that returns an object `{ start, length }` for the **longest** run of consecutive days whose total cost is at most the budget. If two runs have the same length, return the earlier one. If not even a single day fits, return `{ start: -1, length: 0 }`. The window gives you the length easily; the new part is remembering where the best window began.
- **Input:** `dailyCosts`, an array of numbers that are 0 or more; `budget`, a number that is 0 or more.
- **Output:** An object with two whole-number fields, `start` and `length`.
- **Constraints:** `0 <= dailyCosts.length <= 10000`.
- **Example:**

  ```text
  Input:  longestAffordableStretch([3, 1, 2, 7, 4, 2, 1, 1, 5], 8)
  Output: { start: 4, length: 4 }
  Input:  longestAffordableStretch([9, 9], 5)
  Output: { start: -1, length: 0 }
  Input:  longestAffordableStretch([0, 0, 0], 0)
  Output: { start: 0, length: 3 }
  ```

- **Explanation:** The days at positions 4 to 7 cost `4 + 2 + 1 + 1 = 8`, which is the longest run that fits. No two-day run of `[9, 9]` fits a budget of 5, and each day costs more than the budget alone.
- **Hints:**
  - **Hint 1:** When the window is valid after shrinking, its start is exactly `left`.
  - **Hint 2:** Update the best only when the new size is **strictly bigger**, so ties keep the earlier window.
  - **Hint 3:** Keep `bestStart = -1` and `bestLength = 0`. After the shrinking loop, let `size = right - left + 1`. If `size > bestLength`, set `bestLength = size` and `bestStart = left`. Return both as an object.
- **Starter code:**

  ```js
  function longestAffordableStretch(dailyCosts, budget) {
    // TODO: expand and shrink the window, remembering where the longest one started
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Score the Meal Plan

- **Difficulty:** Beginner
- **Concepts:** fixed window, judging each window total against two thresholds, a score counter
- **Problem description:** A dietitian checks a meal plan in blocks of `k` consecutive days and adds up the calories of each block. A block total **below** `lower` costs the plan 1 point (too little energy), a total **above** `upper` earns 1 point, and a total from `lower` to `upper` (both included) changes nothing. Write `scorePlan(calories, k, lower, upper)` that returns the final score, which can be negative. Slide the window instead of adding every block again from scratch.
- **Input:** `calories`, an array of numbers that are 0 or more; `k`, the block size; `lower` and `upper`, numbers with `lower <= upper`.
- **Output:** The final score, a whole number.
- **Constraints:** `1 <= k <= calories.length <= 10000`.
- **Example:**

  ```text
  Input:  scorePlan([3, 1, 4, 1, 5, 9, 2, 6], 3, 7, 12)
  Output: 2
  Input:  scorePlan([5, 5], 1, 5, 5)
  Output: 0
  Input:  scorePlan([1, 1, 1], 3, 5, 9)
  Output: -1
  ```

- **Explanation:** The block totals of the first example are 8, 6, 10, 15, 16, 17. The 6 is below 7 (minus 1), and 15, 16 and 17 are above 12 (plus 3), so the score is 2. In the last example the only block totals 3, which is below 5.
- **Hints:**
  - **Hint 1:** First list the block totals by hand. Which are below, inside and above the range?
  - **Hint 2:** Build the first total once, then move one step at a time: add the entering item, drop the leaving item. Judge the total after every move.
  - **Hint 3:** `total` = sum of the first `k` items; `score` = points for `total`. For each `right` from `k` to the last index: `total = total + calories[right] - calories[right - k]`, then add the points for `total` (minus 1 if below `lower`, plus 1 if above `upper`, else 0). Return `score`.
- **Starter code:**

  ```js
  function scorePlan(calories, k, lower, upper) {
    // TODO: slide a window of size k, judging every block total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fewest Repaints

- **Difficulty:** Beginner
- **Concepts:** fixed window, the state is a count of bad items, minimising over the windows
- **Problem description:** A fence is a string of `'B'` (a black board) and `'W'` (a white board). You want `k` black boards in a row. Painting one white board black is one repaint. Write `fewestRepaints(fence, k)` that returns the smallest number of repaints needed. Any block of `k` neighbouring boards could become the black row, and a block needs exactly as many repaints as it holds white boards. So keep the number of whites in the window as the state.
- **Input:** `fence`, a string of `'B'` and `'W'`; `k`, the length of the black row wanted.
- **Output:** The smallest number of repaints, a whole number.
- **Constraints:** `1 <= k <= fence.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestRepaints('WBWBBWWB', 4)
  Output: 1
  Input:  fewestRepaints('BBBB', 2)
  Output: 0
  Input:  fewestRepaints('WWW', 3)
  Output: 3
  ```

- **Explanation:** In `'WBWBBWWB'` the block at positions 1 to 4 is `'BWBB'`, which holds one white board. No block of four holds none, so the answer is 1. `'BBBB'` already has a black row of two.
- **Hints:**
  - **Hint 1:** What does a block need, in repaints, in terms of what is inside it?
  - **Hint 2:** Count the `'W'` characters in the first `k` boards. When the window moves, one board enters and one leaves, and each changes the count only if it is white.
  - **Hint 3:** `whites` = whites among the first `k` boards; `fewest = whites`. For each `right` from `k`: if `fence[right]` is `'W'`, add 1; if `fence[right - k]` is `'W'`, subtract 1; update `fewest` with the smaller value.
- **Starter code:**

  ```js
  function fewestRepaints(fence, k) {
    // TODO: slide a window of size k and track how many 'W' boards it holds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Measure Both Ways

- **Difficulty:** Beginner
- **Concepts:** counting operations, brute force versus window, predict then implement
- **Problem description:** To total every block of `k` neighbours, brute force adds all `k` items of each block again. The window adds the `k` items of the first block once, and then for every later block it does two things: one addition (the entering item) and one subtraction (the leaving item). Call each addition or subtraction of one item a **touch**. First **predict** the touches for 10 items with `k = 3`. Then write `countTouches(items, k)` that **runs both loops**, counting each touch, and returns `{ bruteForce, window }`.
- **Input:** `items`, an array of numbers; `k`, the block size.
- **Output:** An object with the touch count of each method.
- **Constraints:** `1 <= k <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  countTouches([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3)
  Output: { bruteForce: 24, window: 17 }
  Input:  countTouches([4, 4, 4, 4, 4], 1)
  Output: { bruteForce: 5, window: 9 }
  Input:  countTouches([7, 7, 7], 3)
  Output: { bruteForce: 3, window: 3 }
  ```

- **Explanation:** Ten items and `k = 3` make 8 blocks. Brute force touches 3 items per block: 24. The window touches 3 for the first block and 2 for each of the 7 other blocks: 17. With `k = 1` the window does **more** work, because every step is two touches while brute force needs only one. The window pays off when `k` is large.
- **Hints:**
  - **Hint 1:** How many blocks are there, and how many touches does each need in each method?
  - **Hint 2:** Do not use a formula. Write both loops as you would for the real totals and add 1 to a counter at each place where an item is added or subtracted.
  - **Hint 3:** Brute force: for each `start` from 0 to `n - k`, for each `offset` from 0 to `k - 1`, add 1 to `bruteForce`. Window: add `k` to `window` for the first block, then add 2 for each `right` from `k` to `n - 1`.
- **Starter code:**

  ```js
  function countTouches(items, k) {
    // TODO: run the brute-force loops and the window loops, counting each touch
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Two Kinds of Fruit

- **Difficulty:** Beginner
- **Concepts:** variable window, longest flavour, at most two kinds, deleting keys whose count reaches 0
- **Problem description:** You walk along a row of fruit trees with two baskets. Each basket holds one kind of fruit, as much of it as you like. You choose a starting tree, then pick exactly one fruit from every tree to the right, in order, and you must stop at the first tree whose fruit fits neither basket. Write `mostFruit(trees)` that returns the largest number of fruits you can pick. A frequency `Map` tells you how many **kinds** the window holds through `map.size`, so a key whose count reaches 0 must be deleted.
- **Input:** `trees`, an array of strings, each the kind of fruit on one tree.
- **Output:** The largest number of fruits, a whole number.
- **Constraints:** `0 <= trees.length <= 10000`.
- **Example:**

  ```text
  Input:  mostFruit(['apple', 'pear', 'apple', 'apple', 'plum'])
  Output: 4
  Input:  mostFruit(['a', 'b', 'c', 'b', 'b', 'c'])
  Output: 5
  Input:  mostFruit([])
  Output: 0
  ```

- **Explanation:** In the first row, `apple, pear, apple, apple` uses two kinds and gives 4; adding `plum` would need a third basket. In the second row, starting at position 1 gives `b, c, b, b, c`: two kinds, 5 trees.
- **Hints:**
  - **Hint 1:** The window is valid while it holds at most two different kinds. How can you read that number from a `Map`?
  - **Hint 2:** After adding the new tree, shrink with `while` when `counts.size > 2`. When a count drops to 0, delete the key.
  - **Hint 3:** For each `right`: add 1 to the count of `trees[right]`. While `counts.size > 2`: reduce the count of `trees[left]`, delete the key if it reached 0, and move `left`. Then `best = max(best, right - left + 1)`.
- **Starter code:**

  ```js
  function mostFruit(trees) {
    // TODO: longest window that holds at most two kinds of fruit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Trailing Totals With a Warm-Up

- **Difficulty:** Beginner
- **Concepts:** a window that is still filling up, guarding the leaving item, returning an array
- **Problem description:** A dashboard shows, for every day, the total of the **last `k` days** counting that day. During the first `k - 1` days fewer than `k` days exist, so the total uses all the days so far (this is the **warm-up**). Write `trailingTotals(numbers, k)` that returns an array with one total per day. Use a running total: add the entering number, and subtract a leaving number only when there is one to remove.
- **Input:** `numbers`, an array of numbers; `k`, the number of days to include.
- **Output:** An array of the same length as `numbers`.
- **Constraints:** `0 <= numbers.length <= 10000`, `k >= 1` (it may be larger than the array).
- **Example:**

  ```text
  Input:  trailingTotals([1, 2, 3, 4, 5], 3)
  Output: [1, 3, 6, 9, 12]
  Input:  trailingTotals([5, 5], 1)
  Output: [5, 5]
  Input:  trailingTotals([2, 4], 5)
  Output: [2, 6]
  ```

- **Explanation:** For `[1, 2, 3, 4, 5]` and `k = 3`, day 4 shows `2 + 3 + 4 = 9` and day 5 shows `3 + 4 + 5 = 12`. When `k` is bigger than the array, no number ever leaves, so the result is just the running totals.
- **Hints:**
  - **Hint 1:** On which days does a number leave the window? Check day index 0, 1 and 2 when `k = 3`.
  - **Hint 2:** The leaving number sits at index `right - k`. It exists only when that index is 0 or more.
  - **Hint 3:** For each `right`: add `numbers[right]` to `total`; if `right - k >= 0`, subtract `numbers[right - k]`; push `total` to the result.
- **Starter code:**

  ```js
  function trailingTotals(numbers, k) {
    // TODO: running total that adds one number and removes one only when the window is full
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Count Windows Within Budget

- **Difficulty:** Basic
- **Concepts:** counting valid windows, `right - left + 1`, brute force versus window
- **Problem description:** A traveller has a `budget` and a list of daily costs. Write `countAffordableRuns(costs, budget)` that counts **all** runs of one or more consecutive days whose total cost is at most the budget. Two runs are different when their start or end day differs, so a single day counts as a run. Try the brute-force idea first (every start and end), then the window: when `right` is fixed and the window `[left, right]` is valid, every run that ends at `right` and starts between `left` and `right` is valid too.
- **Input:** `costs`, an array of numbers that are 0 or more; `budget`, a number that is 0 or more.
- **Output:** The number of affordable runs.
- **Constraints:** `0 <= costs.length <= 10000`.
- **Example:**

  ```text
  Input:  countAffordableRuns([1, 2, 3], 3)
  Output: 4
  Input:  countAffordableRuns([2, 2, 2], 4)
  Output: 5
  Input:  countAffordableRuns([0, 0], 0)
  Output: 3
  ```

- **Explanation:** For `[1, 2, 3]` and budget 3 the affordable runs are `[1]`, `[2]`, `[3]` and `[1, 2]`. In `[2, 2, 2]` there are three single days and two runs of two days.
- **Hints:**
  - **Hint 1:** If `[left, right]` fits the budget, does `[left + 1, right]` fit too? Why?
  - **Hint 2:** For each `right`, after shrinking, count the runs that **end** at `right`: how many valid starts are there?
  - **Hint 3:** For each `right`: add `costs[right]` to `total`; while `total > budget`, subtract `costs[left]` and move `left`; then add `right - left + 1` to `count`.
- **Starter code:**

  ```js
  function countAffordableRuns(costs, budget) {
    // TODO: count every affordable run, by brute force first and then with a window
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Repeated DNA Pieces

- **Difficulty:** Basic
- **Concepts:** fixed window over a string, `slice`, a count `Map`, reporting at the second copy
- **Problem description:** A lab studies DNA written as a string of the letters `A`, `C`, `G` and `T`. A **piece** is `k` letters in a row. Write `repeatedPieces(dna, k)` that returns every piece that occurs **at least twice** (copies may overlap), each listed once, in the order in which its **second** copy is found while sliding from left to right.
- **Input:** `dna`, a string; `k`, the piece length.
- **Output:** An array of strings.
- **Constraints:** `1 <= k`; `dna.length` may be smaller than `k`, which gives `[]`.
- **Example:**

  ```text
  Input:  repeatedPieces('ACGTACGTAC', 4)
  Output: ['ACGT', 'CGTA', 'GTAC']
  Input:  repeatedPieces('AAAAAA', 2)
  Output: ['AA']
  Input:  repeatedPieces('ACGT', 5)
  Output: []
  ```

- **Explanation:** In `'ACGTACGTAC'` the pieces `ACGT`, `CGTA` and `GTAC` each appear at two positions. In `'AAAAAA'` the piece `AA` appears five times, but is reported once, when its count first reaches 2.
- **Hints:**
  - **Hint 1:** The window has a fixed size `k`, and the thing you look at is the text inside it.
  - **Hint 2:** `dna.slice(start, start + k)` gives the piece. Count pieces in a `Map`.
  - **Hint 3:** For each `start` from 0 while `start + k <= dna.length`: `piece = dna.slice(start, start + k)`; add 1 to its count; if the count is now exactly 2, push `piece` to the result.
- **Starter code:**

  ```js
  function repeatedPieces(dna, k) {
    // TODO: slide a window of size k and count how often each piece appears
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Burst Alarm

- **Difficulty:** Basic
- **Concepts:** a window defined by a time span instead of a size, shrinking by comparing values
- **Problem description:** A server logs the second at which each request arrives, in increasing order. An alarm should ring at the first request that completes a **burst**: `limit` or more requests inside a stretch of `span` seconds, meaning the last request time minus the first request time in the stretch is at most `span`. Write `firstAlarmTime(times, span, limit)` that returns the time of that request, or `-1` if no burst ever happens. The window has no fixed size: it holds the requests that are not older than `span` seconds.
- **Input:** `times`, an array of whole numbers in non-decreasing order; `span`, a number 0 or more; `limit`, a whole number 1 or more.
- **Output:** A time from `times`, or `-1`.
- **Constraints:** `0 <= times.length <= 10000`.
- **Example:**

  ```text
  Input:  firstAlarmTime([1, 5, 6, 7], 2, 3)
  Output: 7
  Input:  firstAlarmTime([1, 10, 20], 5, 2)
  Output: -1
  Input:  firstAlarmTime([5, 5, 5], 0, 3)
  Output: 5
  ```

- **Explanation:** In the first list, the requests at 5, 6 and 7 fit in a stretch of 2 seconds (`7 - 5 = 2`), and the alarm rings at 7. In the third list three requests share the same second, so the stretch is 0 seconds long.
- **Hints:**
  - **Hint 1:** The window is valid while its newest time minus its oldest time is at most `span`.
  - **Hint 2:** For each new request, drop the oldest ones while the gap is larger than `span`. The window size is `right - left + 1`.
  - **Hint 3:** For each `right`: `while times[right] - times[left] > span`, move `left`. If `right - left + 1 >= limit`, return `times[right]`. After the loop return `-1`.
- **Starter code:**

  ```js
  function firstAlarmTime(times, span, limit) {
    // TODO: keep a window of the requests that are at most span seconds old
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Longest Run With K Rest Days

- **Difficulty:** Basic
- **Concepts:** variable window on a binary array, longest flavour, the state is a count of zeros
- **Problem description:** A training log has a `1` for each day you trained and a `0` for each rest day. A streak may include **at most `k` rest days** and still be called a streak. Write `longestStreak(days, k)` that returns the length of the longest stretch of consecutive days containing at most `k` zeros. Show the brute-force idea (extend from every start) and then the window that keeps `zeros` as its state.
- **Input:** `days`, an array of `0` and `1`; `k`, a whole number 0 or more.
- **Output:** The length of the longest stretch.
- **Constraints:** `0 <= days.length <= 10000`.
- **Example:**

  ```text
  Input:  longestStreak([1, 1, 0, 0, 1, 1, 1, 0, 1], 2)
  Output: 7
  Input:  longestStreak([0, 0, 0], 0)
  Output: 0
  Input:  longestStreak([1, 0, 1, 0, 1], 1)
  Output: 3
  ```

- **Explanation:** In the first log, days 0 to 6 hold two zeros and have length 7; adding day 7 would make a third zero. With `k = 0` and only rest days, no day counts.
- **Hints:**
  - **Hint 1:** Which kind of day changes the state when it enters or leaves?
  - **Hint 2:** Shrink with `while zeros > k`. Subtract 1 from `zeros` only when the leaving day is a `0`.
  - **Hint 3:** For each `right`: if `days[right] === 0`, add 1 to `zeros`. While `zeros > k`: if `days[left] === 0`, subtract 1; move `left`. Then `best = max(best, right - left + 1)`.
- **Starter code:**

  ```js
  function longestStreak(days, k) {
    // TODO: longest window that holds at most k zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Jump Past the Repeat

- **Difficulty:** Basic
- **Concepts:** longest flavour, a last-seen `Map`, moving `left` in one jump, `Math.max` to avoid moving back
- **Problem description:** Write `longestNoRepeat(text)` that returns the length of the longest stretch of `text` in which no character appears twice. In the lesson the window dropped characters one at a time. Here, remember in a `Map` the index where each character was **last seen**. When `text[right]` was seen before, move `left` straight to one position after that earlier copy. Beware of a trap: the earlier copy may lie **before** `left`, and then `left` must not move backwards (try `'abba'`).
- **Input:** `text`, a string.
- **Output:** The length of the longest stretch with all different characters.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  longestNoRepeat('abcabcbb')
  Output: 3
  Input:  longestNoRepeat('abba')
  Output: 2
  Input:  longestNoRepeat('')
  Output: 0
  ```

- **Explanation:** In `'abcabcbb'` the longest stretches are `abc`, `bca` and `cab`, each of length 3. In `'abba'` the stretch `ab` has length 2, and so does `ba`, but `abba` has repeats.
- **Hints:**
  - **Hint 1:** If `text[right]` was last seen at index `p`, which starts of the window are no longer allowed?
  - **Hint 2:** The new `left` must be at least `p + 1`, and never smaller than the old `left`.
  - **Hint 3:** For each `right`: if the character is in `lastSeen`, set `left = max(left, lastSeen.get(character) + 1)`. Then set `lastSeen` for the character to `right`, and update the best with `right - left + 1`.
- **Starter code:**

  ```js
  function longestNoRepeat(text) {
    // TODO: use a Map of last-seen positions to move left in one jump
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Gather the Ones

- **Difficulty:** Basic
- **Concepts:** a window size taken from the data, fixed window after a first pass, counting zeros
- **Problem description:** A row of lamps is an array of `1` (on) and `0` (off). One **swap** exchanges any two lamps. You want all the lit lamps to sit side by side. Write `fewestSwapsToGroup(lamps)` that returns the fewest swaps. The window size is not given: it equals the number of lit lamps. Each swap can bring one lit lamp from outside the final block into a gap inside it, so the answer is the smallest number of **off** lamps in any window of that size. Show the brute-force idea and then the window.
- **Input:** `lamps`, an array of `0` and `1`.
- **Output:** The fewest swaps, a whole number.
- **Constraints:** `0 <= lamps.length <= 10000`. With no lit lamps the answer is 0.
- **Example:**

  ```text
  Input:  fewestSwapsToGroup([1, 0, 1, 0, 1])
  Output: 1
  Input:  fewestSwapsToGroup([1, 0, 0, 0, 1, 0, 0, 1, 1])
  Output: 2
  Input:  fewestSwapsToGroup([0, 0, 0])
  Output: 0
  ```

- **Explanation:** The first row has 3 lit lamps. The window `[1, 0, 1]` at the start holds one off lamp, so one swap (the last lamp with the gap) groups them. In the second row there are 4 lit lamps, and the window `[1, 0, 0, 1]` holds only 2 off lamps.
- **Hints:**
  - **Hint 1:** First count the lit lamps. That number is the window size.
  - **Hint 2:** For each window of that size, count the off lamps inside. You want the smallest count.
  - **Hint 3:** `size` = number of ones. If 0, return 0. `offCount` = zeros in the first `size` lamps. For each `right` from `size`: add 1 if `lamps[right]` is 0, subtract 1 if `lamps[right - size]` is 0, and keep the smallest `offCount`.
- **Starter code:**

  ```js
  function fewestSwapsToGroup(lamps) {
    // TODO: window size = number of ones; find the window with the fewest zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Longest Line of Words

- **Difficulty:** Basic
- **Concepts:** variable window, longest flavour, a window cost that includes the gaps between items
- **Problem description:** A text editor places words on a line with exactly one space between neighbours. Write `mostWordsOnLine(words, width)` that returns the largest number of **consecutive** words that fit on one line of `width` characters. A line with `m` words needs the total letters plus `m - 1` spaces. A word longer than `width` cannot sit on any line, so it counts as 0. Keep the number of letters in the window as the state and add the spaces from the window size.
- **Input:** `words`, an array of non-empty strings; `width`, a whole number 0 or more.
- **Output:** The largest number of consecutive words that fit.
- **Constraints:** `0 <= words.length <= 10000`.
- **Example:**

  ```text
  Input:  mostWordsOnLine(['the', 'quick', 'brown', 'fox'], 9)
  Output: 2
  Input:  mostWordsOnLine(['a', 'b', 'c'], 5)
  Output: 3
  Input:  mostWordsOnLine(['abcdef'], 3)
  Output: 0
  ```

- **Explanation:** `the quick` needs `3 + 5 + 1 = 9` characters and fits; `quick brown` needs 11 and does not. In the second row, `a b c` needs `3 + 2 = 5`.
- **Hints:**
  - **Hint 1:** With `right - left + 1` words in the window, how many spaces are there between them?
  - **Hint 2:** The line length is `letters + (right - left)`. Shrink while it is larger than `width`.
  - **Hint 3:** For each `right`: add the length of `words[right]` to `letters`. While `letters + (right - left) > width`: subtract the length of `words[left]` and move `left`. Then `best = max(best, right - left + 1)`.
- **Starter code:**

  ```js
  function mostWordsOnLine(words, width) {
    // TODO: longest window whose letters plus spaces fit in width
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Spot the Failing Input

- **Difficulty:** Basic
- **Concepts:** when a variable window does not apply, negative numbers, brute-force check, testing an idea
- **Problem description:** The function `windowLongest(numbers, limit)` in the starter code uses the "expand, then shrink while the total is over the limit" window to find the longest run with a total of at most `limit`. It is correct only when every number is 0 or more. Write `bruteLongest(numbers, limit)` that tries every start and end (no early `break`, because a negative number can bring the total back down). Then write `findFailingInput(candidates, limit)` that returns the **first** array in `candidates` on which the two functions disagree, or `null` if they always agree.
- **Input:** `candidates`, an array of arrays of numbers; `limit`, a number.
- **Output:** One of the candidate arrays, or `null`.
- **Constraints:** each candidate has at most 100 numbers.
- **Example:**

  ```text
  Input:  findFailingInput([[1, 2, 3], [2, 2, 2], [5, -4, -4]], 3)
  Output: [5, -4, -4]
  Input:  findFailingInput([[1, 2], [3, 0]], 3)
  Output: null
  ```

- **Explanation:** For `[5, -4, -4]` and limit 3, the whole array totals `-3`, so the true answer is 3. The window drops the `5` as soon as it enters (5 is above 3) and can never get it back, so it reports 2.
- **Hints:**
  - **Hint 1:** What does the window assume when it drops the leftmost number? What if later numbers are negative?
  - **Hint 2:** The brute force keeps a running total for each start and records every end where `total <= limit`.
  - **Hint 3:** `bruteLongest`: for each `start`, `total = 0`; for each `end` from `start`: add `numbers[end]`, and if `total <= limit`, update the best with `end - start + 1`. `findFailingInput`: loop over the candidates and return the first one where the results differ.
- **Starter code:**

  ```js
  // Correct only for numbers that are 0 or more.
  function windowLongest(numbers, limit) {
    let left = 0;
    let total = 0;
    let longest = 0;
    for (let right = 0; right < numbers.length; right += 1) {
      total += numbers[right];
      while (total > limit && left <= right) {
        total -= numbers[left];
        left += 1;
      }
      longest = Math.max(longest, right - left + 1);
    }
    return longest;
  }

  function bruteLongest(numbers, limit) {
    // TODO: check every start and end; do not stop early
  }

  function findFailingInput(candidates, limit) {
    // TODO: first candidate where windowLongest and bruteLongest differ, else null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Count Stretches With At Most K Kinds

- **Difficulty:** Basic
- **Concepts:** counting valid windows, a frequency `Map` as the state, deleting zero-count keys
- **Problem description:** Write `countAtMostKinds(text, k)` that counts the stretches (non-empty runs of neighbouring characters) of `text` that contain **at most `k` different characters**. Stretches at different positions are different even when they read the same. For each `right`, after shrinking, all stretches that end at `right` and start between `left` and `right` are valid, which is the same counting idea as Problem 21 with a `Map` instead of a total. This helper returns in Problem 44.
- **Input:** `text`, a string; `k`, a whole number 0 or more.
- **Output:** The number of stretches.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countAtMostKinds('aab', 1)
  Output: 4
  Input:  countAtMostKinds('abc', 2)
  Output: 5
  Input:  countAtMostKinds('abc', 0)
  Output: 0
  ```

- **Explanation:** In `'aab'` with `k = 1` the stretches are `a`, `a`, `b` and `aa`. In `'abc'` with `k = 2` all 6 stretches qualify except `abc` itself, which has 3 kinds.
- **Hints:**
  - **Hint 1:** The window is valid while `counts.size <= k`. What happens when `k` is 0?
  - **Hint 2:** After the `while` loop that shrinks, add the number of valid starts, `right - left + 1`.
  - **Hint 3:** For each `right`: add 1 to the count of `text[right]`. While `counts.size > k`: reduce the count of `text[left]`, delete the key at 0, move `left`. Then `total = total + (right - left + 1)`.
- **Starter code:**

  ```js
  function countAtMostKinds(text, k) {
    // TODO: count the stretches that hold at most k different characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Edit Within Budget

- **Difficulty:** Basic
- **Concepts:** a window over costs computed from two strings, charCode differences
- **Problem description:** To turn the string `source` into `target` you change letters at the same position. Changing one letter costs the absolute difference between the two letters' codes (`'a'` to `'c'` costs 2). You have a `budget`. Write `longestWithinEditBudget(source, target, budget)` that returns the length of the **longest stretch of positions** that you can change completely without spending more than the budget in total. The costs come from comparing the strings position by position, so the window slides over those costs without building a separate array.
- **Input:** `source` and `target`, two strings of lowercase letters with the same length; `budget`, a number 0 or more.
- **Output:** The length of the longest affordable stretch.
- **Constraints:** `0 <= source.length <= 10000`.
- **Example:**

  ```text
  Input:  longestWithinEditBudget('abcd', 'bcdf', 3)
  Output: 3
  Input:  longestWithinEditBudget('abcd', 'cdef', 3)
  Output: 1
  Input:  longestWithinEditBudget('abcd', 'acde', 0)
  Output: 1
  ```

- **Explanation:** The costs of the first pair are `1, 1, 1, 2`. The first three positions cost 3, within the budget. In the second pair the costs are `2, 2, 2, 2`, and two together cost 4. In the third pair the costs are `0, 1, 1, 1`, and only the first position is free.
- **Hints:**
  - **Hint 1:** The cost at position `i` is the difference of `source.charCodeAt(i)` and `target.charCodeAt(i)`, made positive with `Math.abs`.
  - **Hint 2:** This is the "longest run within a budget" window of Problem 15 where the daily cost is computed.
  - **Hint 3:** For each `right`: add the cost at `right` to `spent`. While `spent > budget`: subtract the cost at `left` and move `left`. Then `best = max(best, right - left + 1)`.
- **Starter code:**

  ```js
  function longestWithinEditBudget(source, target, budget) {
    // TODO: window over the position-by-position letter costs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Calm the Cashier

- **Difficulty:** Intermediate
- **Concepts:** fixed window, a gain added to a base, separating the fixed part from the part the window changes
- **Problem description:** A cashier serves `customers[i]` people in minute `i`. In minutes where `flustered[i]` is `1` the cashier is flustered and those customers leave unhappy; where it is `0` they leave happy. A breathing technique can be used **once**: it keeps the cashier calm for `minutes` consecutive minutes, so everyone in those minutes is happy. Write `mostSatisfied(customers, flustered, minutes)` that returns the largest possible number of happy customers. Split the answer into a **base** (those already happy) and a **gain** (flustered customers inside the window), and slide the window over the gain.
- **Input:** `customers`, an array of numbers 0 or more; `flustered`, an array of `0` and `1` of the same length; `minutes`, the window size.
- **Output:** The largest number of happy customers.
- **Constraints:** `1 <= minutes <= customers.length <= 10000`.
- **Example:**

  ```text
  Input:  mostSatisfied([4, 2, 3, 5, 1], [1, 0, 1, 1, 0], 2)
  Output: 11
  Input:  mostSatisfied([2, 6, 6, 9], [0, 0, 0, 0], 2)
  Output: 23
  Input:  mostSatisfied([5, 5], [1, 1], 2)
  Output: 10
  ```

- **Explanation:** In the first case the happy base is `2 + 1 = 3`. The best two minutes to calm are positions 2 and 3, which hold `3 + 5 = 8` flustered customers, so `3 + 8 = 11`. In the second case nobody is ever flustered, so the gain is 0.
- **Hints:**
  - **Hint 1:** Which customers are happy whatever you do? Add them up once.
  - **Hint 2:** For a window, the gain is the sum of `customers[i]` over the minutes where `flustered[i]` is 1.
  - **Hint 3:** `base` = sum of customers where `flustered` is 0. `gain` = flustered customers in the first `minutes`; `bestGain = gain`. For each `right`: add `customers[right]` if flustered; subtract `customers[right - minutes]` if flustered; update `bestGain`. Return `base + bestGain`.
- **Starter code:**

  ```js
  function mostSatisfied(customers, flustered, minutes) {
    // TODO: base of always-happy customers plus the best window of flustered ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Cards From Either End

- **Difficulty:** Intermediate
- **Concepts:** reframing a problem as a window over the middle, complement thinking
- **Problem description:** Cards lie in a row, each with a point value. You must take **exactly `k` cards**, and each card is taken from the left end or from the right end of what remains. Write `bestCardTotal(cards, k)` that returns the largest total you can collect. The cards you take form a prefix and a suffix; the cards you **leave** form one block of neighbours in the middle of size `n - k`. So maximising what you take means minimising what you leave. Show the brute force over the number of cards taken from the left, then the window over the middle.
- **Input:** `cards`, an array of numbers 0 or more; `k`, the number of cards to take.
- **Output:** The largest total.
- **Constraints:** `0 <= k <= cards.length <= 10000`.
- **Example:**

  ```text
  Input:  bestCardTotal([1, 2, 3, 4, 5, 6, 1], 3)
  Output: 12
  Input:  bestCardTotal([2, 2, 2], 2)
  Output: 4
  Input:  bestCardTotal([9, 7, 7, 9, 7, 7, 9], 7)
  Output: 55
  ```

- **Explanation:** In the first row the best is the three cards `5, 6, 1` from the right end: 12. Taking all seven cards in the last example leaves an empty middle, and 55 is the whole total.
- **Hints:**
  - **Hint 1:** If you take `i` cards from the left, how many do you take from the right, and which ones are they?
  - **Hint 2:** The cards left on the table are `n - k` neighbours. How do you get the total of everything you took from that block's total?
  - **Hint 3:** `all` = total of all cards. Find the smallest total of any window of size `n - k` (the first window once, then add the entering card and drop the leaving one). Return `all - smallest`. If `k = n`, return `all`.
- **Starter code:**

  ```js
  function bestCardTotal(cards, k) {
    // TODO: take the complement: all cards minus the smallest middle window of size n - k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Product Under a Limit

- **Difficulty:** Intermediate
- **Concepts:** a product as the window state, undoing multiplication by division, counting windows
- **Problem description:** Write `countProductsBelow(numbers, limit)` that counts the runs of one or more neighbouring numbers whose **product** is strictly less than `limit`. All numbers are positive whole numbers, so adding a number to a run never makes the product smaller and removing one never makes it bigger. That is what makes shrinking safe. The state is the product; to remove the leaving number, **divide** by it. Look out for a `limit` of 1 or less, which no run can satisfy.
- **Input:** `numbers`, an array of positive whole numbers; `limit`, a whole number.
- **Output:** The number of runs with a product below `limit`.
- **Constraints:** `0 <= numbers.length <= 10000`, each number at most 1000, `limit <= 1000000`.
- **Example:**

  ```text
  Input:  countProductsBelow([10, 5, 2, 6], 100)
  Output: 8
  Input:  countProductsBelow([1, 2, 3], 0)
  Output: 0
  Input:  countProductsBelow([1, 1, 1], 2)
  Output: 6
  ```

- **Explanation:** In the first list the valid runs are `[10]`, `[5]`, `[2]`, `[6]`, `[10, 5]` (50), `[5, 2]` (10), `[2, 6]` (12) and `[5, 2, 6]` (60); `[10, 5, 2]` is exactly 100 and does not count.
- **Hints:**
  - **Hint 1:** Start `product` at 1, the product of an empty run, not at 0.
  - **Hint 2:** Shrink with `while product >= limit`, and divide by the number at `left` before moving `left`.
  - **Hint 3:** If `limit <= 1`, return 0. For each `right`: multiply `product` by `numbers[right]`; while `product >= limit`: divide by `numbers[left]`, move `left`. Add `right - left + 1` to `count`.
- **Starter code:**

  ```js
  function countProductsBelow(numbers, limit) {
    // TODO: window whose state is a product; count the valid runs ending at each right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Longest Run With Exact Total

- **Difficulty:** Intermediate
- **Concepts:** variable window with an exact target, recording only on equality, zeros in the data
- **Problem description:** Write `longestRunWithTotal(numbers, target)` that returns the length of the longest run of neighbouring numbers whose total is **exactly** `target`, or 0 if there is none. Numbers are 0 or more. Shrinking while the total is above the target is still safe, but after shrinking the total may be **below** the target, so only record the length when `total === target`. Zeros make several windows with the same total, and the longest must win.
- **Input:** `numbers`, an array of numbers 0 or more; `target`, a number 0 or more.
- **Output:** The length of the longest run with that exact total.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  longestRunWithTotal([1, 2, 1, 0, 1, 1, 0], 4)
  Output: 4
  Input:  longestRunWithTotal([1, 1], 5)
  Output: 0
  Input:  longestRunWithTotal([0, 0, 5], 0)
  Output: 2
  ```

- **Explanation:** In the first list, `[1, 2, 1, 0]` totals 4 with length 4, and so does `[2, 1, 0, 1]`. No longer run totals 4. In the third list only the two zeros make 0.
- **Hints:**
  - **Hint 1:** After the shrinking loop, what can you say about the total: is it above, equal to or below the target?
  - **Hint 2:** For a fixed `right`, the smallest `left` that keeps the total at most `target` gives the longest candidate. Check it against the target.
  - **Hint 3:** For each `right`: add `numbers[right]`; while `total > target`: subtract `numbers[left]`, move `left`. If `total === target`, update the best with `right - left + 1`.
- **Starter code:**

  ```js
  function longestRunWithTotal(numbers, target) {
    // TODO: shrink while above the target, but record only when the total equals it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Best Block With No Repeats

- **Difficulty:** Intermediate
- **Concepts:** a `Set` and a running total in one window, shrinking before adding
- **Problem description:** An editor trims a list of positive scores to one block of neighbours in which **no score value appears twice**. Write `bestUniqueTotal(scores)` that returns the largest total of such a block. This window keeps two pieces of state: a `Set` of the values inside, and their total. The new value is added **after** the window has been made free of that value, so shrink while the set already holds `scores[right]`. Show the brute force and then the window.
- **Input:** `scores`, an array of positive whole numbers.
- **Output:** The largest total of a block with all different values (0 for an empty list).
- **Constraints:** `0 <= scores.length <= 10000`.
- **Example:**

  ```text
  Input:  bestUniqueTotal([4, 2, 4, 5, 6])
  Output: 17
  Input:  bestUniqueTotal([5, 2, 1, 2, 5, 2, 1, 2, 5])
  Output: 8
  Input:  bestUniqueTotal([3, 3, 3])
  Output: 3
  ```

- **Explanation:** In the first list, `2, 4, 5, 6` has all different values and totals 17; adding the first `4` would repeat it. In the second list, `5, 2, 1` and `1, 2, 5` both total 8.
- **Hints:**
  - **Hint 1:** When the next score is already in the window, what must leave first?
  - **Hint 2:** Remove from the left (from the set and from the total) **while** the set contains the new value. Then add it.
  - **Hint 3:** For each `right`: `while inWindow.has(scores[right])`: delete `scores[left]` from the set, subtract it from `total`, move `left`. Then add `scores[right]` to the set and to `total`, and update the best total.
- **Starter code:**

  ```js
  function bestUniqueTotal(scores) {
    // TODO: window with a Set of values and a running total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Count Substrings With All Three Letters

- **Difficulty:** Intermediate
- **Concepts:** counting windows when validity grows with size, shrinking while still valid, counting the starts that are left behind
- **Problem description:** A string uses only the letters `a`, `b` and `c`. Write `countWithAllThree(text)` that counts the substrings (runs of neighbouring characters) that contain **at least one of each letter**. This is the opposite of Problem 29: here a longer window stays valid, so once `[left, right]` is valid, every start to its left is valid too. Shrink `while` the window still has all three letters; when it stops, the `left` starts `0` to `left - 1` all make valid substrings ending at `right`. Show the brute force and then the window.
- **Input:** `text`, a string of `a`, `b` and `c`.
- **Output:** The number of substrings with all three letters.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countWithAllThree('abcabc')
  Output: 10
  Input:  countWithAllThree('aaacb')
  Output: 3
  Input:  countWithAllThree('ab')
  Output: 0
  ```

- **Explanation:** In `'abcabc'` there are 4 valid substrings starting at 0, 3 at 1, 2 at 2 and 1 at 3: 10 in all. In `'aaacb'` only `aaacb`, `aacb` and `acb` contain all three letters.
- **Hints:**
  - **Hint 1:** If `text[0..right]` has all three letters, which other starts also work for this `right`?
  - **Hint 2:** Move `left` forward while the window still has all three. Just after the loop the window is one step too small, so the starts before `left` are the valid ones.
  - **Hint 3:** For each `right`: add 1 to the count of `text[right]`. While all three counts are above 0: subtract 1 from the count of `text[left]` and move `left`. Add `left` to the total.
- **Starter code:**

  ```js
  function countWithAllThree(text) {
    // TODO: shrink while the window still holds a, b and c, then add left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Find All Anagram Starts

- **Difficulty:** Intermediate
- **Concepts:** fixed window, a `need` counter and a `missing` counter, an array of start positions
- **Problem description:** An **anagram** of a word uses the same letters the same number of times in any order. Write `anagramStarts(text, pattern)` that returns every start position `i` (in increasing order) where the `pattern.length` characters of `text` beginning at `i` are an anagram of `pattern`. Show a brute force that sorts each window and then the window that keeps a `Map` of how many of each letter are still **needed** plus one number `missing`, the count of letters that are still lacking in total. The window is an anagram when `missing` is 0.
- **Input:** `text` and `pattern`, strings of lowercase letters; `pattern` is not empty.
- **Output:** An array of start positions.
- **Constraints:** `0 <= text.length <= 10000`, `1 <= pattern.length <= 100`.
- **Example:**

  ```text
  Input:  anagramStarts('cbaebabacd', 'abc')
  Output: [0, 6]
  Input:  anagramStarts('abab', 'ab')
  Output: [0, 1, 2]
  Input:  anagramStarts('a', 'ab')
  Output: []
  ```

- **Explanation:** In the first text, `cba` (at 0) and `bac` (at 6) use one each of `a`, `b` and `c`. In the second text, `ab`, `ba` and `ab` all qualify.
- **Hints:**
  - **Hint 1:** Count the letters of the pattern into `need`. Entering a letter that is still needed lowers `missing`.
  - **Hint 2:** Entering always lowers `need` for that letter; leaving always raises it. `missing` changes only when a letter crosses from "not needed" to "needed" or back.
  - **Hint 3:** `missing = pattern.length`. For each `right`: if `need` of `text[right]` is above 0, `missing = missing - 1`; lower its `need` by 1. If `right >= k`: raise `need` of `text[right - k]` by 1, and if it is now above 0, `missing = missing + 1`. When `right >= k - 1` and `missing === 0`, push `right - k + 1`.
- **Starter code:**

  ```js
  function anagramStarts(text, pattern) {
    // TODO: slide a window of pattern.length and watch how many letters are still missing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Best Window Around the Ring

- **Difficulty:** Intermediate
- **Concepts:** a fixed window that wraps around with `%`, indexes modulo `n`
- **Problem description:** Lamps are fixed on a circular track, so after the last lamp comes the first. Each has a brightness. Write `bestRingTotal(brightness, k)` that returns the largest total brightness of `k` lamps that sit next to each other **on the circle**, where a block may start near the end and continue at the beginning. Sliding over the array and wrapping the index with `%` avoids copying the array.
- **Input:** `brightness`, an array of numbers (may be negative); `k`, the block size.
- **Output:** The largest block total.
- **Constraints:** `1 <= k <= brightness.length <= 10000`.
- **Example:**

  ```text
  Input:  bestRingTotal([5, 1, 1, 1, 5], 3)
  Output: 11
  Input:  bestRingTotal([1, 2, 3], 3)
  Output: 6
  Input:  bestRingTotal([-1, -2, -3], 2)
  Output: -3
  ```

- **Explanation:** In the first ring the blocks `1, 5, 5` and `5, 5, 1` wrap around the end of the array and total 11, while the blocks that stay inside the array total at most 7. In the last ring, the best pair is `-1, -2` with total -3.
- **Hints:**
  - **Hint 1:** There are `n` different blocks, one for each start position, not `n - k + 1`.
  - **Hint 2:** The block that starts at `start` enters the lamp at index `(start + k - 1) % n` and drops the lamp at `start - 1`.
  - **Hint 3:** `total` = sum of the first `k` lamps; `best = total`. For each `start` from 1 to `n - 1`: `total = total + brightness[(start + k - 1) % n] - brightness[start - 1]`; update `best`.
- **Starter code:**

  ```js
  function bestRingTotal(brightness, k) {
    // TODO: fixed window over a circle: n starts, indexes wrapped with %
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Last K Distinct Tracker

- **Difficulty:** Intermediate
- **Concepts:** a streaming window inside a class, a circular buffer, a `Map` and a total kept in sync
- **Problem description:** A monitor receives numbers one at a time and wants to answer, at any moment, two questions about the **last `k` numbers received**: how many different values they contain, and what they add up to. Write a class `LastKTracker` with `constructor(k)`, `add(value)`, `distinctCount()` and `total()`. Store the last `k` values in a fixed array that is used as a circle (the slot to overwrite next is also the oldest value), and keep a `Map` of counts and a running sum up to date whenever a value arrives or is overwritten. Fewer than `k` values received means the window holds all of them.
- **Input:** `k`, a whole number 1 or more; then calls to `add` with numbers.
- **Output:** `distinctCount()` and `total()` return whole numbers.
- **Constraints:** At most 10000 calls. All methods must be O(1) per call.
- **Example:**

  ```text
  const tracker = new LastKTracker(3);
  tracker.add(5); tracker.add(5); tracker.add(7);
  tracker.distinctCount() -> 2    tracker.total() -> 17
  tracker.add(8);
  tracker.distinctCount() -> 3    tracker.total() -> 20
  tracker.add(8);
  tracker.distinctCount() -> 2    tracker.total() -> 23
  ```

- **Explanation:** After three adds the window is `5, 5, 7`. Adding 8 overwrites the oldest `5`, giving `5, 7, 8`. Adding another 8 overwrites the other `5`, whose key must be deleted from the `Map` when its count reaches 0, giving `7, 8, 8`.
- **Hints:**
  - **Hint 1:** Where is the oldest value once the array is full?
  - **Hint 2:** Before overwriting a slot in a full buffer, undo that old value in the `Map` and in the sum.
  - **Hint 3:** `add(value)`: if `size === k`, take `old = slots[next]`, subtract it from `sum`, lower its count and delete the key at 0; else `size = size + 1`. Then `slots[next] = value`, `next = (next + 1) % k`, add `value` to `sum` and raise its count.
- **Starter code:**

  ```js
  class LastKTracker {
    constructor(k) {
      this.slots = new Array(k).fill(0);
      this.size = 0; // how many slots hold real values
      this.next = 0; // the slot to write next
      this.counts = new Map();
      this.sum = 0;
    }

    add(value) {
      // TODO: remove the overwritten value from the state when the buffer is full, then store value
    }

    distinctCount() {
      // TODO
    }

    total() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Best Distinct Block of Size k

- **Difficulty:** Intermediate
- **Concepts:** fixed window with a validity rule, a `Map` of counts, `size === k` means all different
- **Problem description:** Write `bestDistinctBlock(numbers, k)` that looks at every block of `k` neighbouring numbers, keeps only the blocks in which **all `k` values are different**, and returns the largest total among them. If no block qualifies, return 0. The window has a fixed size, but not every window is valid, so maintain a `Map` of counts and a running sum. The block has all different values exactly when `counts.size === k`. Show the brute force (a fresh `Set` for every block) and then the sliding version.
- **Input:** `numbers`, an array of positive whole numbers; `k`, the block size.
- **Output:** The largest total of a block with all different values, or 0.
- **Constraints:** `1 <= k <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  bestDistinctBlock([3, 3, 5, 2, 6, 6, 1, 4], 3)
  Output: 13
  Input:  bestDistinctBlock([4, 4, 4], 2)
  Output: 0
  Input:  bestDistinctBlock([1, 2, 3], 3)
  Output: 6
  ```

- **Explanation:** In the first list the blocks with all different values are `3, 5, 2` (10), `5, 2, 6` (13) and `6, 1, 4` (11). The best is 13.
- **Hints:**
  - **Hint 1:** After sliding, how can you tell from the `Map` whether the block has any repeated value?
  - **Hint 2:** Delete a key when its count reaches 0, so that `counts.size` equals the number of different values.
  - **Hint 3:** Build the first block's `Map` and `sum`. For each `right` from `k`: add `numbers[right]` to the `Map` and `sum`; remove `numbers[right - k]` from both. After building and after each slide, if `counts.size === k`, update the best with `sum`.
- **Starter code:**

  ```js
  function bestDistinctBlock(numbers, k) {
    // TODO: fixed window with a Map; a block counts only when counts.size === k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Minimum Window Substring

- **Difficulty:** Medium
- **Concepts:** shortest flavour, a window that must cover letters **with repeats**, a `need` map with a `missing` counter
- **Problem description:** Write `minWindow(text, letters)` that returns the shortest substring of `text` that contains every character of `letters`, **counting repeats**: if `letters` is `'ABB'` the substring needs one `A` and two `B`s. If several substrings are equally short, return the leftmost. If none exists, or `letters` is empty, return `''`. Expand `right` until nothing is missing, then shrink from the left while nothing is missing, recording each valid window **inside** the shrinking loop. Show the brute force first.
- **Input:** `text` and `letters`, strings (letters are case-sensitive).
- **Output:** The shortest covering substring, or `''`.
- **Constraints:** `0 <= text.length <= 10000`, `0 <= letters.length <= 100`.
- **Example:**

  ```text
  Input:  minWindow('ADOBECODEBANC', 'ABC')
  Output: 'BANC'
  Input:  minWindow('a', 'aa')
  Output: ''
  Input:  minWindow('XABCAB', 'ABB')
  Output: 'BCAB'
  ```

- **Explanation:** In the first text, `ADOBEC` (length 6) and `CODEBA` also cover `A`, `B` and `C`, but `BANC` (length 4) is shorter. In the last text, two `B`s are needed, so `ABCAB` (length 5) is too long and `BCAB` (length 4) wins.
- **Hints:**
  - **Hint 1:** Count the letters of `letters` into `need`. How do you know when the window covers all of them?
  - **Hint 2:** `missing` starts at `letters.length`. Entering a letter that is still needed lowers it; leaving a letter that the window then lacks raises it. Cover means `missing === 0`.
  - **Hint 3:** For each `right`: update `need` and `missing` for `text[right]`. `while missing === 0`: if the window is shorter than the best, store its start and length; then let `text[left]` leave (raise its `need`, and if `need` is above 0, `missing = missing + 1`) and move `left`.
- **Starter code:**

  ```js
  function minWindow(text, letters) {
    // TODO: shortest window that covers every letter of `letters`, repeats included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Longest Run After K Changes

- **Difficulty:** Medium
- **Concepts:** window validity defined by a formula, size minus the most common letter, a frequency `Map`
- **Problem description:** You may change at most `k` characters of a string of capital letters to any letters you like. Write `longestAfterChanges(text, k)` that returns the length of the longest stretch you can make from one repeated letter. For a stretch to become all the same letter, the best plan keeps the letter that occurs **most** in it and changes the others, so a stretch is valid when `size - largestCount <= k`. Use a frequency `Map` for the window, and read the largest count from it for each step. Show the brute force first.
- **Input:** `text`, a string of capital letters; `k`, a whole number 0 or more.
- **Output:** The length of the longest stretch that can be made of one letter.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  longestAfterChanges('AABABBA', 1)
  Output: 4
  Input:  longestAfterChanges('ABAB', 2)
  Output: 4
  Input:  longestAfterChanges('ABC', 0)
  Output: 1
  ```

- **Explanation:** In `'AABABBA'`, the stretch `AABA` has three `A`s and one `B`: changing the `B` costs 1 change. Five letters would need two changes. In `'ABAB'` two changes turn the whole text into one letter.
- **Hints:**
  - **Hint 1:** For a given stretch, how many letters must change to make all letters equal, and which letter should you keep?
  - **Hint 2:** After adding the new letter, shrink with `while` the stretch needs more than `k` changes. Each shrink lowers one count.
  - **Hint 3:** For each `right`: add 1 to the count of `text[right]`. While `(right - left + 1) - largest > k` (where `largest` is the biggest value in the `Map`): lower the count of `text[left]` and move `left`. Update the best with `right - left + 1`.
- **Starter code:**

  ```js
  function longestAfterChanges(text, k) {
    // TODO: longest window where size minus its largest letter count is at most k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Most Equal Items After k Increments

- **Difficulty:** Medium
- **Concepts:** sort first, then a window with a cost formula, a window whose validity depends on its largest item
- **Problem description:** You have a list of positive whole numbers and `k` increments in total; one increment adds 1 to any one number. Write `mostEqualAfterIncrements(numbers, k)` that returns the largest number of items that can be made **equal** to each other. In a sorted copy, the best group is always a block of neighbours that you raise to the block's largest value. Raising a block of `size` items to the value `target` at its right end costs `target * size - blockSum`. Show the brute force first, then the window that shrinks while that cost exceeds `k`.
- **Input:** `numbers`, an array of positive whole numbers; `k`, a whole number 0 or more.
- **Output:** The largest number of equal items.
- **Constraints:** `0 <= numbers.length <= 10000`. The original array must not be changed.
- **Example:**

  ```text
  Input:  mostEqualAfterIncrements([1, 2, 4], 5)
  Output: 3
  Input:  mostEqualAfterIncrements([1, 4, 8, 13], 5)
  Output: 2
  Input:  mostEqualAfterIncrements([3, 9, 6], 2)
  Output: 1
  ```

- **Explanation:** For `[1, 2, 4]` raising `1` and `2` to 4 costs `3 + 2 = 5`, exactly `k`. For `[1, 4, 8, 13]`, raising `4` to 8 costs 4, but adding the `1` would cost 7 more.
- **Hints:**
  - **Hint 1:** Why is it enough to look at blocks of neighbours in the **sorted** order, raised to the largest of the block?
  - **Hint 2:** Sort a copy (`[...numbers].sort(...)` with a numeric comparator). The window state is `windowSum`; the cost uses `sorted[right]` and the size.
  - **Hint 3:** For each `right`: add `sorted[right]` to `windowSum`. While `sorted[right] * (right - left + 1) - windowSum > k`: subtract `sorted[left]` and move `left`. Update the best size.
- **Starter code:**

  ```js
  function mostEqualAfterIncrements(numbers, k) {
    // TODO: sort a copy, then slide a window whose cost is target * size - sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Exactly K Kinds

- **Difficulty:** Medium
- **Concepts:** the "exactly k" trick, at most `k` minus at most `k - 1`, reusing a helper
- **Problem description:** Write `countExactlyKKinds(items, k)` that counts the stretches (non-empty runs of neighbours) of `items` that contain **exactly `k` different values**. A window that grows or shrinks cannot test "exactly" directly, because adding an item can move a window from "too few kinds" to "enough" and then to "too many". Instead, count the stretches with **at most** `k` kinds, and subtract the stretches with at most `k - 1` kinds; what is left has exactly `k`. The starter code gives you the helper `countAtMost` (the idea of Problem 29, now for numbers). Show the brute force first.
- **Input:** `items`, an array of numbers; `k`, a whole number 1 or more.
- **Output:** The number of stretches with exactly `k` different values.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  countExactlyKKinds([1, 2, 1, 2, 3], 2)
  Output: 7
  Input:  countExactlyKKinds([1, 2, 1, 3, 4], 3)
  Output: 3
  Input:  countExactlyKKinds([5, 5], 2)
  Output: 0
  ```

- **Explanation:** For `[1, 2, 1, 2, 3]` and `k = 2` there are 12 stretches with at most 2 kinds and 5 with at most 1 kind (the single items), so 7 have exactly 2: `[1,2]`, `[2,1]`, `[1,2]`, `[2,3]`, `[1,2,1]`, `[2,1,2]` and `[1,2,1,2]`.
- **Hints:**
  - **Hint 1:** Every stretch with exactly `k` kinds also has at most `k`. Which stretches have at most `k` but not exactly `k`?
  - **Hint 2:** Those are the stretches with at most `k - 1` kinds. Call `countAtMost` twice.
  - **Hint 3:** The answer is the number of stretches with at most `k` kinds minus the number with at most `k - 1` kinds. Check what the helper returns for 0 kinds, which matters when `k` is 1.
- **Starter code:**

  ```js
  // Counts the stretches that hold at most k different values.
  function countAtMost(items, k) {
    const counts = new Map();
    let left = 0;
    let total = 0;
    for (let right = 0; right < items.length; right += 1) {
      counts.set(items[right], (counts.get(items[right]) || 0) + 1);
      while (counts.size > k) {
        counts.set(items[left], counts.get(items[left]) - 1);
        if (counts.get(items[left]) === 0) {
          counts.delete(items[left]);
        }
        left += 1;
      }
      total += right - left + 1;
    }
    return total;
  }

  function countExactlyKKinds(items, k) {
    // TODO: use countAtMost twice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Binary Stretches With a Given Total

- **Difficulty:** Medium
- **Concepts:** the "exactly" trick on a binary array, a window whose state is a sum, the goal `0` edge case
- **Problem description:** A sensor writes `1` when it detects something and `0` when it does not. Write `countBinaryStretches(bits, goal)` that counts the stretches of neighbouring readings that contain **exactly `goal` ones**. With the numbers 0 and 1, every window with the total `goal` can start with a different number of leading zeros, so a direct window is awkward. Count the stretches with a total of **at most** `goal` and subtract those with at most `goal - 1`. When `goal` is 0, `goal - 1` is `-1` and no stretch qualifies, so the helper must return 0 for a negative limit. Show the brute force first.
- **Input:** `bits`, an array of `0` and `1`; `goal`, a whole number 0 or more.
- **Output:** The number of stretches with exactly `goal` ones.
- **Constraints:** `0 <= bits.length <= 10000`.
- **Example:**

  ```text
  Input:  countBinaryStretches([1, 0, 1, 0, 1], 2)
  Output: 4
  Input:  countBinaryStretches([0, 0, 0, 0, 0], 0)
  Output: 15
  Input:  countBinaryStretches([1, 1], 3)
  Output: 0
  ```

- **Explanation:** In the first list the stretches `[1,0,1]`, `[1,0,1,0]`, `[0,1,0,1]` and `[1,0,1]` (positions 2 to 4) each hold two ones. In five zeros every stretch has total 0, and there are `5 * 6 / 2 = 15` stretches.
- **Hints:**
  - **Hint 1:** Write a helper that counts the stretches with a total of at most `limit`. The array has only 0 and 1, so shrinking on a total above `limit` is safe.
  - **Hint 2:** For a negative `limit` the helper must return 0 immediately; otherwise `left` would run past `right`.
  - **Hint 3:** `atMost(limit)`: if `limit < 0` return 0. For each `right`: add `bits[right]`; while `total > limit` subtract `bits[left]` and move `left`; add `right - left + 1` to the count. Answer: `atMost(goal) - atMost(goal - 1)`.
- **Starter code:**

  ```js
  function countBinaryStretches(bits, goal) {
    // TODO: count stretches with total at most goal, minus those with at most goal - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Score Below the Limit

- **Difficulty:** Medium
- **Concepts:** a window state made of two numbers, score = sum times length, counting valid windows, a guard for a tiny limit
- **Problem description:** The **score** of a run of positive whole numbers is the **total of the run multiplied by its length**. For `[1, 2, 3]` the score is `6 * 3 = 18`. Write `countScoresBelow(numbers, limit)` that counts the runs (one or more neighbours) whose score is **strictly below** `limit`. Adding a number raises both the total and the length, so the score only grows when the run grows; that makes shrinking from the left safe. Keep `windowSum` as the state, and compute the score as `windowSum * size` when testing. Show the brute force first.
- **Input:** `numbers`, an array of positive whole numbers; `limit`, a whole number.
- **Output:** The number of runs with a score below `limit`.
- **Constraints:** `0 <= numbers.length <= 10000`; the values are small enough that `sum * length` stays below 2^53.
- **Example:**

  ```text
  Input:  countScoresBelow([2, 1, 4, 3, 5], 10)
  Output: 6
  Input:  countScoresBelow([1, 1, 1], 5)
  Output: 5
  Input:  countScoresBelow([7], 7)
  Output: 0
  ```

- **Explanation:** In the first list the runs `[2]`, `[1]`, `[4]`, `[3]`, `[5]` and `[2, 1]` (score `3 * 2 = 6`) qualify; `[1, 4]` has score `5 * 2 = 10`, which is not below 10. In the second list every single item (score 1) and the two pairs (score 4) qualify, but the whole list (score 9) does not.
- **Hints:**
  - **Hint 1:** Why does removing the leftmost number always lower the score of the run?
  - **Hint 2:** Shrink with `while windowSum * (right - left + 1) >= limit`. With `limit <= 1` no run qualifies, because the smallest score is 1.
  - **Hint 3:** If `limit <= 1`, return 0. For each `right`: add `numbers[right]` to `windowSum`; while `windowSum * (right - left + 1) >= limit`: subtract `numbers[left]`, move `left`. Add `right - left + 1` to the count.
- **Starter code:**

  ```js
  function countScoresBelow(numbers, limit) {
    // TODO: count the runs whose total times length is below limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Shrink the Ends to Zero

- **Difficulty:** Medium
- **Concepts:** removing from the ends as a window over the middle, variable window with an exact total, a result that is not the window length
- **Problem description:** A pile of positive numbers must be reduced from the value `x` down to exactly 0. In each move you remove either the **first** or the **last** number of the pile and subtract it from `x`. Write `fewestRemovals(numbers, x)` that returns the fewest moves needed to make `x` exactly 0, or `-1` if it cannot be done. The numbers you do **not** remove form one block of neighbours in the middle, whose total is `sum(numbers) - x`. Fewest removals means the **longest** middle block with that exact total. Use the exact-total window of Problem 34, and answer `numbers.length` minus its length.
- **Input:** `numbers`, an array of positive whole numbers; `x`, a whole number 1 or more.
- **Output:** The fewest removals, or `-1`.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestRemovals([1, 1, 4, 2, 3], 5)
  Output: 2
  Input:  fewestRemovals([5, 6, 7, 8, 9], 4)
  Output: -1
  Input:  fewestRemovals([3, 2, 20, 1, 1, 3], 10)
  Output: 5
  ```

- **Explanation:** In the first pile the total is 11, so the middle must total 6: `[1, 1, 4]` (length 3). Removing the other two, `2` and `3`, from the right takes 2 moves and subtracts 5. In the last pile the middle must total 20, which is the single number `20`, so the other 5 numbers are removed.
- **Hints:**
  - **Hint 1:** What do the numbers that are never removed have in common, and what is their total?
  - **Hint 2:** If the target total is negative, answer `-1`. A target of 0 means removing everything, which is a middle of length 0.
  - **Hint 3:** `target = total - x`. Run the exact-total window: for each `right`, shrink while `windowSum > target`, and when `windowSum === target` keep the longest length (start with `-1` for "none"). Return `-1` if none, else `numbers.length - longest`.
- **Starter code:**

  ```js
  function fewestRemovals(numbers, x) {
    // TODO: longest middle block with total (sum of numbers) - x; answer is n minus its length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Smallest Window With Every Letter

- **Difficulty:** Medium
- **Concepts:** shortest flavour, the set of required letters taken from the text itself, `counts.size` against the number of kinds
- **Problem description:** Write `shortestWithAllLetters(text)` that returns the **length** of the shortest substring that contains **every different letter that appears anywhere in `text`**. For `'aabcbcdbca'` the different letters are `a`, `b`, `c` and `d`, and the shortest substring holding all four is `'dbca'`, length 4. Unlike Problem 41, nothing is given: first count how many different letters the text has, then run the shortest-window loop with a `Map` of counts, treating the window as valid when `counts.size` equals that number. Empty text gives 0. Show the brute force first.
- **Input:** `text`, a string.
- **Output:** The length of the shortest substring with all the text's letters.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  shortestWithAllLetters('aabcbcdbca')
  Output: 4
  Input:  shortestWithAllLetters('aaaa')
  Output: 1
  Input:  shortestWithAllLetters('abbcab')
  Output: 3
  ```

- **Explanation:** In `'abbcab'` the letters are `a`, `b` and `c`. The substrings `bca` and `cab` (length 3) hold all three, and nothing of length 2 does. For `'aaaa'` there is one letter, and a single character suffices.
- **Hints:**
  - **Hint 1:** Use a `Set` to find out how many different letters the text has, before the loop.
  - **Hint 2:** The window is valid while `counts.size === kinds`; delete a key when its count reaches 0.
  - **Hint 3:** For each `right`: add its count. While `counts.size === kinds`: record `right - left + 1` if it is smaller than the best, then lower the count of `text[left]` (delete at 0) and move `left`. Return 0 for empty text.
- **Starter code:**

  ```js
  function shortestWithAllLetters(text) {
    // TODO: count the kinds first, then find the shortest window that holds all of them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Two Windows That Do Not Touch

- **Difficulty:** Medium
- **Concepts:** two fixed windows combined, a best-so-far array, an O(n) answer from O(n²) pairs
- **Problem description:** Write `bestTwoBlocks(numbers, k)` that picks **two blocks of `k` neighbouring numbers that do not overlap** (they may touch end to start) and returns the largest possible sum of their two totals, or `null` if two such blocks do not fit. Numbers may be negative. First compute the total of every block with a sliding window. Then, instead of trying every pair of blocks, build `bestBefore`, where `bestBefore[i]` is the largest block total among blocks starting at index `i` or earlier. A second block that starts at `j` can pair with any first block that starts at `j - k` or earlier, so the best partner is `bestBefore[j - k]`. Show the brute force over pairs first.
- **Input:** `numbers`, an array of numbers; `k`, the block size.
- **Output:** The largest combined total, or `null`.
- **Constraints:** `1 <= k`, `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  bestTwoBlocks([1, 2, 1, 2, 6, 7, 5, 1], 2)
  Output: 20
  Input:  bestTwoBlocks([5, 5, 5], 2)
  Output: null
  Input:  bestTwoBlocks([-1, -2, -3, -4], 2)
  Output: -10
  ```

- **Explanation:** In the first list the block totals are `3, 3, 3, 8, 13, 12, 6`. The best non-overlapping pair is the block at 3 (`2, 6`, total 8) and the block at 5 (`7, 5`, total 12): 20. A block at 4 (total 13) can only pair with blocks starting at 2 or earlier (total 3). Three numbers cannot hold two blocks of 2.
- **Hints:**
  - **Hint 1:** Two blocks starting at `first` and `second` do not overlap when `second >= first + k`.
  - **Hint 2:** For each `second`, which `first` blocks are allowed, and can you keep the best of them as you move right?
  - **Hint 3:** Build `totals` with a window. `bestBefore[i] = max(bestBefore[i - 1], totals[i])`. For each `second` from `k` to the last block: candidate = `totals[second] + bestBefore[second - k]`. Return the largest, or `null` if `2 * k > n`.
- **Starter code:**

  ```js
  function bestTwoBlocks(numbers, k) {
    // TODO: slide to get every block total, then combine with a best-so-far array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Allow One Duplicate

- **Difficulty:** Medium
- **Concepts:** a window state that is a counter of **extra copies**, undoing it exactly when an item leaves, longest flavour
- **Problem description:** A stretch of a string is **nearly unique** when it has at most **one extra copy**: at most one letter appears twice and every other letter appears once, so no letter appears three or more times and two different letters cannot both repeat. Write `longestWithOneRepeat(text)` that returns the length of the longest nearly unique stretch. The window state is a `Map` of counts together with `extra`, the number of characters beyond the first copy of each letter. When a letter enters and was already present, `extra` goes up by 1. When a letter leaves and is **still** present afterwards, `extra` goes down by 1. The window is valid while `extra <= 1`.
- **Input:** `text`, a string.
- **Output:** The length of the longest nearly unique stretch.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  longestWithOneRepeat('abcabc')
  Output: 4
  Input:  longestWithOneRepeat('aaaa')
  Output: 2
  Input:  longestWithOneRepeat('aabb')
  Output: 3
  ```

- **Explanation:** In `'abcabc'` the stretch `abca` has one extra `a`, so it is allowed; any stretch of five letters has two extra copies. In `'aabb'` the stretch `aab` has one extra `a`, but `aabb` has two extra copies (one `a`, one `b`).
- **Hints:**
  - **Hint 1:** For `abca`, count how many characters are "extra". Which letters make it larger than the number of different letters?
  - **Hint 2:** Entering: if the letter's count was already 1 or more, `extra` grows. Leaving: after lowering the count, if it is still 1 or more, `extra` shrinks.
  - **Hint 3:** For each `right`: update `counts` and `extra` for `text[right]`. While `extra > 1`: lower the count of `text[left]`, subtract 1 from `extra` if the count is still at least 1, and move `left`. Update the best with `right - left + 1`.
- **Starter code:**

  ```js
  function longestWithOneRepeat(text) {
    // TODO: longest window in which the number of extra copies is at most 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the fixed-size window loop, including the first window and the index of the item that leaves.
- [ ] I can write the longest-window and the shortest-window loops and say where each records its answer.
- [ ] I can explain why `while` (not `if`) shrinks the window and why the whole run is still O(n).
- [ ] I can keep a total, a count of bad items, a frequency `Map` or a "still missing" counter as the window state, and undo each exactly.
- [ ] I can count windows with `right - left + 1` and count "exactly `k`" by subtraction.
- [ ] I can reframe a question about both ends, a circle or a derived size as a window problem.
- [ ] I can name when a window does not apply (negative numbers with a sum rule, a maximum inside the window, items that need not be neighbours).
- [ ] I can write the brute-force solution first and then explain what the window saved, with time and auxiliary space.
- [ ] I can dry-run a window solution on paper with a table and match it to the code.

## Solutions and Explanations

### Solution 01: Every Window of Size k

```js
const assert = require('node:assert/strict');

function listWindows(items, k) {
  const allWindows = [];
  if (k <= 0 || k > items.length) {
    return allWindows;
  }
  for (let start = 0; start <= items.length - k; start += 1) {
    const piece = [];
    for (let offset = 0; offset < k; offset += 1) {
      piece.push(items[start + offset]);
    }
    allWindows.push(piece);
  }
  return allWindows;
}

assert.deepEqual(listWindows([1, 2, 3, 4], 2), [[1, 2], [2, 3], [3, 4]]);
assert.deepEqual(listWindows([5, 6, 7], 3), [[5, 6, 7]]);
assert.deepEqual(listWindows([1, 2], 3), []);
assert.deepEqual(listWindows([], 1), []);
assert.deepEqual(listWindows(['a', 'b', 'c'], 1), [['a'], ['b'], ['c']]); // additional test
assert.equal(listWindows([1, 2, 3, 4, 5, 6, 7], 3).length, 5); // n - k + 1 windows
console.log('Solution 01: all tests passed');
```

**Approach:** A window is fully described by its start index. The last window must still fit, so its start is at most `items.length - k`. For each start, the inner loop copies the `k` items from `start` to `start + k - 1`. The guard handles a `k` that makes windows impossible before any loop runs.

**Dry run:** `items = [1, 2, 3, 4]`, `k = 2`, so the last allowed start is `4 - 2 = 2`.

| start | `start <= 2`? | items copied | window added |
|---|---|---|---|
| 0 | yes | `items[0]`, `items[1]` | `[1, 2]` |
| 1 | yes | `items[1]`, `items[2]` | `[2, 3]` |
| 2 | yes | `items[2]`, `items[3]` | `[3, 4]` |
| 3 | no | | loop ends |

**Time complexity:** O((n - k + 1) · k). Here `n` is the number of items. Every window is copied item by item, so this is the cost of producing the output.

**Space complexity:** O((n - k + 1) · k) for the output. Auxiliary space beyond the output is O(k) for the window being built.

**Edge cases:** `k` larger than the array, `k = 0` and negative `k` return `[]`. An empty array returns `[]`. `k = 1` gives one window per item.

**Additional test:** `listWindows(['a', 'b', 'c'], 1)` is `[['a'], ['b'], ['c']]` (also asserted above), and 7 items with `k = 3` give 5 windows.

### Solution 02: Opening and Closing Windows

```js
const assert = require('node:assert/strict');

function firstAndLastTotals(sales, k) {
  if (k <= 0 || k > sales.length) {
    return null;
  }
  let firstTotal = 0;
  for (let index = 0; index < k; index += 1) {
    firstTotal += sales[index];
  }
  let lastTotal = 0;
  for (let index = sales.length - k; index < sales.length; index += 1) {
    lastTotal += sales[index];
  }
  return [firstTotal, lastTotal];
}

assert.deepEqual(firstAndLastTotals([4, 1, 3, 6, 2, 5], 3), [8, 13]);
assert.deepEqual(firstAndLastTotals([7, 2], 2), [9, 9]);
assert.equal(firstAndLastTotals([1, 2], 3), null);
assert.equal(firstAndLastTotals([], 1), null);
assert.equal(firstAndLastTotals([1, 2, 3], 0), null);
assert.deepEqual(firstAndLastTotals([-1, 5, -2, 4], 1), [-1, 4]); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The first window covers indexes `0` to `k - 1`. The last window must end at index `n - 1`, so it covers `n - k` to `n - 1`. Two small loops add them up. Keeping the guard first means the loops never read outside the array.

**Dry run:** `sales = [4, 1, 3, 6, 2, 5]`, `k = 3`.

| Step | firstTotal | lastTotal |
|---|---|---|
| guard: `3 <= 6`, so continue | 0 | 0 |
| first loop adds `4`, `1`, `3` (indexes 0 to 2) | 8 | 0 |
| last loop starts at `6 - 3 = 3`, adds `6`, `2`, `5` | 8 | 13 |

**Time complexity:** O(k). Here `k` is the window size, and only two windows are added.

**Space complexity:** O(1) auxiliary. Two totals; the returned pair is output.

**Edge cases:** A `k` of 0 or less, or larger than the list, returns `null`. When `k` equals the length, both windows cover everything, so both totals match. An empty list returns `null`.

**Additional test:** `firstAndLastTotals([-1, 5, -2, 4], 1)` is `[-1, 4]` (also asserted above): the first and last single items.

### Solution 03: Rolling Totals

```js
const assert = require('node:assert/strict');

function rollingTotals(items, k) {
  const totals = [];
  if (k <= 0 || k > items.length) {
    return totals;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += items[index];
  }
  totals.push(windowSum);

  for (let right = k; right < items.length; right += 1) {
    windowSum += items[right]; // the item entering on the right
    windowSum -= items[right - k]; // the item leaving on the left
    totals.push(windowSum);
  }
  return totals;
}

assert.deepEqual(rollingTotals([4, 1, 3, 6, 2, 5], 3), [8, 10, 11, 13]);
assert.deepEqual(rollingTotals([2, 2, 2], 1), [2, 2, 2]);
assert.deepEqual(rollingTotals([1], 2), []);
assert.deepEqual(rollingTotals([], 1), []);
assert.deepEqual(rollingTotals([5, -5, 5, -5], 2), [0, 0, 0]); // additional test
assert.deepEqual(rollingTotals([3, 4], 2), [7]);
console.log('Solution 03: all tests passed');
```

**Approach:** Between two neighbouring windows exactly one item enters (at `right`) and one leaves (at `right - k`), so the new total is the old total plus the entering item minus the leaving item. Only the first window is added item by item. Every later total costs two operations, however large `k` is.

**Dry run:** `items = [4, 1, 3, 6, 2, 5]`, `k = 3`.

| Step | right | enters | leaves | windowSum | totals so far |
|---|---|---|---|---|---|
| first window | | | | 8 | 8 |
| 1 | 3 | 6 | 4 | 10 | 8, 10 |
| 2 | 4 | 2 | 1 | 11 | 8, 10, 11 |
| 3 | 5 | 5 | 3 | 13 | 8, 10, 11, 13 |

**Time complexity:** O(n). Here `n` is the number of items: `k` additions for the first window and two operations for each of the other `n - k` windows.

**Space complexity:** O(n - k + 1) for the output. Auxiliary space is O(1): one running total.

**Edge cases:** A bad `k` returns `[]`. `k = 1` returns the items themselves. `k` equal to the length returns one total.

**Additional test:** `rollingTotals([5, -5, 5, -5], 2)` is `[0, 0, 0]` (also asserted above), which shows negative numbers are fine in a fixed window.

### Solution 04: Best Window Start

```js
const assert = require('node:assert/strict');

function bestWindowStart(items, k) {
  if (k <= 0 || k > items.length) {
    return -1;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += items[index];
  }
  let bestTotal = windowSum;
  let bestStart = 0;

  for (let right = k; right < items.length; right += 1) {
    windowSum += items[right];
    windowSum -= items[right - k];
    if (windowSum > bestTotal) {
      bestTotal = windowSum;
      bestStart = right - k + 1;
    }
  }
  return bestStart;
}

assert.equal(bestWindowStart([2, 1, 5, 1, 3, 2], 3), 2);
assert.equal(bestWindowStart([-3, -1, -2, -5], 2), 1);
assert.equal(bestWindowStart([1], 2), -1);
assert.equal(bestWindowStart([5, 5, 5], 2), 0); // a tie keeps the earliest start
assert.equal(bestWindowStart([9], 1), 0);
assert.equal(bestWindowStart([1, 2, 3, 10], 2), 2); // additional test: the last window wins
console.log('Solution 04: all tests passed');
```

**Approach:** Slide as in Rolling Totals, but keep the best total and where it began. When `right` is the last index of the window, the window starts at `right - k + 1`. Starting `bestTotal` from the first window's total (not 0) keeps negative data correct. The comparison is strict (`>`), so on a tie the earlier start stays.

**Dry run:** `items = [2, 1, 5, 1, 3, 2]`, `k = 3`.

| Step | right | windowSum | window start | bestTotal | bestStart |
|---|---|---|---|---|---|
| first window | | 8 | 0 | 8 | 0 |
| 1 | 3 | 7 | 1 | 8 | 0 |
| 2 | 4 | 9 | 2 | 9 | 2 |
| 3 | 5 | 6 | 3 | 9 | 2 |

**Time complexity:** O(n), with `n` the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No valid window returns `-1`. All-negative data still works because `bestTotal` starts at the first window. Ties return the earliest start.

**Additional test:** `bestWindowStart([1, 2, 3, 10], 2)` is `2` (also asserted above): the best window is the very last one, so the loop must reach the last index.

### Solution 05: Highest Average Stretch

```js
const assert = require('node:assert/strict');

function highestAverage(readings, k) {
  if (k <= 0 || k > readings.length) {
    return null;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += readings[index];
  }
  let bestTotal = windowSum;

  for (let right = k; right < readings.length; right += 1) {
    windowSum += readings[right];
    windowSum -= readings[right - k];
    if (windowSum > bestTotal) {
      bestTotal = windowSum;
    }
  }
  return bestTotal / k;
}

assert.equal(highestAverage([1, 12, -5, -6, 50, 3], 4), 12.75);
assert.equal(highestAverage([5], 1), 5);
assert.equal(highestAverage([1, 2], 3), null);
assert.equal(highestAverage([], 1), null);
assert.equal(highestAverage([1, 2, 3], 2), 2.5); // additional test
assert.equal(highestAverage([-4, -2, -6], 2), -3);
console.log('Solution 05: all tests passed');
```

**Approach:** Every window has `k` items, so the window with the largest total has the largest average. We therefore slide with whole-number-friendly additions and subtractions, and divide only once at the end. This also avoids adding up many small rounding errors from repeated division.

**Dry run:** `readings = [1, 12, -5, -6, 50, 3]`, `k = 4`.

| Step | right | enters | leaves | windowSum | bestTotal |
|---|---|---|---|---|---|
| first window | | | | 2 | 2 |
| 1 | 4 | 50 | 1 | 51 | 51 |
| 2 | 5 | 3 | 12 | 42 | 51 |

The function returns `51 / 4 = 12.75`.

**Time complexity:** O(n), with `n` the number of readings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A bad `k` or an empty list returns `null`. `k = 1` returns the largest reading. All-negative data gives a negative average, because `bestTotal` starts at the first window.

**Additional test:** `highestAverage([1, 2, 3], 2)` is `2.5` (also asserted above): the best window `2, 3` totals 5, and `5 / 2 = 2.5`.

### Solution 06: Count Busy Windows

```js
const assert = require('node:assert/strict');

function countBusyWindows(visitors, k, threshold) {
  if (k <= 0 || k > visitors.length) {
    return 0;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += visitors[index];
  }
  let busyCount = windowSum >= threshold ? 1 : 0; // the first window counts too

  for (let right = k; right < visitors.length; right += 1) {
    windowSum += visitors[right];
    windowSum -= visitors[right - k];
    if (windowSum >= threshold) {
      busyCount += 1;
    }
  }
  return busyCount;
}

assert.equal(countBusyWindows([2, 3, 1, 4, 2], 2, 5), 3);
assert.equal(countBusyWindows([1, 1, 1], 3, 4), 0);
assert.equal(countBusyWindows([4], 1, 4), 1);
assert.equal(countBusyWindows([], 1, 0), 0);
assert.equal(countBusyWindows([5, 5, 5], 2, 10), 2); // additional test: every window is busy
console.log('Solution 06: all tests passed');
```

**Approach:** Slide with add-one-drop-one and compare each total with the threshold. The first window is built before the loop, so it is tested before the loop as well. Forgetting that test is the usual mistake here: the answer comes out one too small whenever the first window is busy.

**Dry run:** `visitors = [2, 3, 1, 4, 2]`, `k = 2`, `threshold = 5`.

| Step | right | enters | leaves | windowSum | busy? | busyCount |
|---|---|---|---|---|---|---|
| first window | | | | 5 | yes | 1 |
| 1 | 2 | 1 | 2 | 4 | no | 1 |
| 2 | 3 | 4 | 3 | 5 | yes | 2 |
| 3 | 4 | 2 | 1 | 6 | yes | 3 |

**Time complexity:** O(n), with `n` the number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A bad `k` returns 0. A single window is tested once. A total exactly equal to the threshold counts, because the rule is "at least".

**Additional test:** `countBusyWindows([5, 5, 5], 2, 10)` is `2` (also asserted above): both windows total exactly 10.

### Solution 07: Vowels in Every Block

```js
const assert = require('node:assert/strict');

function isVowel(letter) {
  return letter === 'a' || letter === 'e' || letter === 'i' || letter === 'o' || letter === 'u';
}

function mostVowelsInBlock(text, k) {
  let vowels = 0;
  for (let index = 0; index < k; index += 1) {
    if (isVowel(text[index])) {
      vowels += 1;
    }
  }
  let most = vowels;

  for (let right = k; right < text.length; right += 1) {
    if (isVowel(text[right])) {
      vowels += 1; // a vowel enters
    }
    if (isVowel(text[right - k])) {
      vowels -= 1; // a vowel leaves
    }
    if (vowels > most) {
      most = vowels;
    }
  }
  return most;
}

assert.equal(mostVowelsInBlock('abciiidef', 3), 3);
assert.equal(mostVowelsInBlock('rhythms', 4), 0);
assert.equal(mostVowelsInBlock('leetcode', 3), 2);
assert.equal(mostVowelsInBlock('a', 1), 1);
assert.equal(mostVowelsInBlock('xyzae', 2), 2); // additional test: the best block is the last one
console.log('Solution 07: all tests passed');
```

**Approach:** The state is the number of vowels in the block. A letter that is not a vowel changes nothing when it enters or leaves, so both updates are guarded by the same `isVowel` test. That symmetry is the rule "leaving mirrors entering". The best block is the largest count seen.

**Dry run:** `text = 'leetcode'`, `k = 3`.

| Step | right | enters | leaves | vowels | block | most |
|---|---|---|---|---|---|---|
| first block | | | | 2 | lee | 2 |
| 1 | 3 | t | l | 2 | eet | 2 |
| 2 | 4 | c | e | 1 | etc | 2 |
| 3 | 5 | o | e | 1 | tco | 2 |
| 4 | 6 | d | t | 1 | cod | 2 |
| 5 | 7 | e | c | 2 | ode | 2 |

**Time complexity:** O(n), with `n` the length of the text.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k` equal to the text length gives one block. A text without vowels returns 0. A text of one letter and `k = 1` returns 0 or 1.

**Additional test:** `mostVowelsInBlock('xyzae', 2)` is `2` (also asserted above): the best block `ae` is the last one.

### Solution 08: Dry Windows

```js
const assert = require('node:assert/strict');

function countDryWindows(rainfall, k) {
  if (k <= 0 || k > rainfall.length) {
    return 0;
  }
  let rainyDays = 0;
  for (let index = 0; index < k; index += 1) {
    if (rainfall[index] > 0) {
      rainyDays += 1;
    }
  }
  let dryWindows = rainyDays === 0 ? 1 : 0;

  for (let right = k; right < rainfall.length; right += 1) {
    if (rainfall[right] > 0) {
      rainyDays += 1;
    }
    if (rainfall[right - k] > 0) {
      rainyDays -= 1;
    }
    if (rainyDays === 0) {
      dryWindows += 1;
    }
  }
  return dryWindows;
}

assert.equal(countDryWindows([0, 0, 3, 0, 0, 0], 2), 3);
assert.equal(countDryWindows([1, 2], 1), 0);
assert.equal(countDryWindows([0, 0, 0], 3), 1);
assert.equal(countDryWindows([], 2), 0);
assert.equal(countDryWindows([0, 5, 0, 0], 1), 3); // additional test: windows of one day
console.log('Solution 08: all tests passed');
```

**Approach:** The window is dry exactly when it holds zero rainy days, so the state is the count of rainy days. The entering day adds 1 if it is rainy, and the leaving day subtracts 1 if it was rainy. This "count of rule-breakers" state is the same idea as the zeros counter in longer-window problems later.

**Dry run:** `rainfall = [0, 0, 3, 0, 0, 0]`, `k = 2`.

| Step | right | enters | leaves | rainyDays | dry? | dryWindows |
|---|---|---|---|---|---|---|
| first window | | | | 0 | yes | 1 |
| 1 | 2 | 3 | 0 | 1 | no | 1 |
| 2 | 3 | 0 | 0 | 1 | no | 1 |
| 3 | 4 | 0 | 3 | 0 | yes | 2 |
| 4 | 5 | 0 | 0 | 0 | yes | 3 |

**Time complexity:** O(n), with `n` the number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A bad `k` or an empty list returns 0. When every day is dry, every window counts. When `k` equals the length there is one window to judge.

**Additional test:** `countDryWindows([0, 5, 0, 0], 1)` is `3` (also asserted above): with `k = 1` each dry day is its own window.

### Solution 09: Rising Windows

```js
const assert = require('node:assert/strict');

function countRisingWindows(sales, k) {
  if (k <= 0 || k > sales.length) {
    return 0;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += sales[index];
  }
  let risingCount = 0;

  for (let right = k; right < sales.length; right += 1) {
    const previousSum = windowSum;
    windowSum += sales[right];
    windowSum -= sales[right - k];
    if (windowSum > previousSum) {
      risingCount += 1;
    }
  }
  return risingCount;
}

assert.equal(countRisingWindows([1, 3, 2, 5, 4], 2), 3);
assert.equal(countRisingWindows([5, 4, 3, 2], 2), 0);
assert.equal(countRisingWindows([1, 2], 2), 0);
assert.equal(countRisingWindows([], 1), 0);
assert.equal(countRisingWindows([3, 3, 3, 3], 2), 0); // additional test: equal totals do not rise
console.log('Solution 09: all tests passed');
```

**Approach:** Each step changes the total by `entering - leaving`. So the new window is greater than the previous one exactly when `sales[right] > sales[right - k]`. The code keeps the old total in `previousSum` and compares, which is easy to read. The comparison needs the old value, so it is saved before the update.

**Dry run:** `sales = [1, 3, 2, 5, 4]`, `k = 2`.

| Step | right | previousSum | enters | leaves | windowSum | rising? | risingCount |
|---|---|---|---|---|---|---|---|
| first window | | | | | 4 | | 0 |
| 1 | 2 | 4 | 2 | 1 | 5 | yes | 1 |
| 2 | 3 | 5 | 5 | 3 | 7 | yes | 2 |
| 3 | 4 | 7 | 4 | 2 | 9 | yes | 3 |

**Time complexity:** O(n), with `n` the number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With fewer than two windows nothing is compared, so the result is 0. Equal totals are not "strictly greater". A bad `k` returns 0.

**Additional test:** `countRisingWindows([3, 3, 3, 3], 2)` is `0` (also asserted above): every total is 6, so none rises.

### Solution 10: Fix the Missing Window

```js
const assert = require('node:assert/strict');

function bestWindowTotal(items, k) {
  if (k <= 0 || k > items.length) {
    return null;
  }
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += items[index];
  }
  let best = windowSum;
  // The fix: `right` must reach items.length - 1, so the condition is `< items.length`.
  for (let right = k; right < items.length; right += 1) {
    windowSum += items[right];
    windowSum -= items[right - k];
    best = Math.max(best, windowSum);
  }
  return best;
}

assert.equal(bestWindowTotal([1, 2, 3, 10], 2), 13);
assert.equal(bestWindowTotal([9, 1, 1, 1], 2), 10);
assert.equal(bestWindowTotal([4], 1), 4);
assert.equal(bestWindowTotal([1, 1, 1], 4), null);
assert.equal(bestWindowTotal([3, 1, 9], 2), 10); // additional test: the last window wins again
console.log('Solution 10: all tests passed');
```

**Approach:** The window that ends at `right` is only examined when the loop runs for that `right`. The last window ends at `items.length - 1`, but the starter loop stopped one step earlier (`right < items.length - 1`), so that window was never examined. Whenever the best window was the last one, the answer was wrong; otherwise the bug stayed hidden. The fix is to loop while `right < items.length`.

**Dry run (the fixed code):** `items = [1, 2, 3, 10]`, `k = 2`.

| Step | right | `right < 4`? | enters | leaves | windowSum | best |
|---|---|---|---|---|---|---|
| first window | | | | | 3 | 3 |
| 1 | 2 | yes | 3 | 1 | 5 | 5 |
| 2 | 3 | yes (the buggy bound `< 3` stopped before this row) | 10 | 2 | 13 | 13 |

**Time complexity:** O(n), with `n` the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k` equal to the length has no sliding steps, and the loop does not run. An empty list returns `null`. A single-item list with `k = 1` returns that item.

**Additional test:** `bestWindowTotal([3, 1, 9], 2)` is `10` (also asserted above). To test a sliding window, always include a case where the best window is the first one and a case where it is the last one.

### Solution 11: Distinct Values in Every Window

```js
const assert = require('node:assert/strict');

function distinctPerWindow(items, k) {
  const result = [];
  if (k <= 0 || k > items.length) {
    return result;
  }
  const counts = new Map();
  for (let index = 0; index < k; index += 1) {
    counts.set(items[index], (counts.get(items[index]) || 0) + 1);
  }
  result.push(counts.size);

  for (let right = k; right < items.length; right += 1) {
    const entering = items[right];
    counts.set(entering, (counts.get(entering) || 0) + 1);

    const leaving = items[right - k];
    const remaining = counts.get(leaving) - 1;
    if (remaining === 0) {
      counts.delete(leaving); // keep counts.size equal to the number of different values
    } else {
      counts.set(leaving, remaining);
    }
    result.push(counts.size);
  }
  return result;
}

assert.deepEqual(distinctPerWindow([1, 2, 1, 3, 3], 3), [2, 3, 2]);
assert.deepEqual(distinctPerWindow([7, 7, 7], 2), [1, 1]);
assert.deepEqual(distinctPerWindow([4], 2), []);
assert.deepEqual(distinctPerWindow([], 1), []);
assert.deepEqual(distinctPerWindow(['a', 'b', 'a', 'b'], 2), [2, 2, 2]); // additional test: strings
console.log('Solution 11: all tests passed');
```

**Approach:** The `Map` is the window state: value to count. Entering adds 1. Leaving subtracts 1 and deletes the key at 0, so `counts.size` is the number of different values. The entering item is added before the leaving item is removed, so a value that appears at both ends never drops to 0 by mistake.

**Dry run:** `items = [1, 2, 1, 3, 3]`, `k = 3`.

| Step | enters | leaves | counts after | size | result |
|---|---|---|---|---|---|
| first window | | | 1:2, 2:1 | 2 | 2 |
| right = 3 | 3 | 1 (index 0) | 1:1, 2:1, 3:1 | 3 | 2, 3 |
| right = 4 | 3 | 2 (index 1) | 1:1, 3:2 (key 2 deleted) | 2 | 2, 3, 2 |

**Time complexity:** O(n), with `n` the number of items. Each `Map` operation is O(1) on average.

**Space complexity:** O(k) auxiliary, because the window holds at most `k` different keys; the result array is output.

**Edge cases:** A bad `k` returns `[]`. All-equal items give 1 everywhere. All-different items give `k` everywhere.

**Additional test:** `distinctPerWindow(['a', 'b', 'a', 'b'], 2)` is `[2, 2, 2]` (also asserted above): a `Map` works for strings as well as numbers.

### Solution 12: Count the Shrinks

```js
const assert = require('node:assert/strict');

function countLeftMoves(dailyCosts, budget) {
  let left = 0;
  let total = 0;
  let leftMoves = 0;

  for (let right = 0; right < dailyCosts.length; right += 1) {
    total += dailyCosts[right];
    while (total > budget) {
      total -= dailyCosts[left];
      left += 1;
      leftMoves += 1;
    }
  }
  return leftMoves;
}

assert.equal(countLeftMoves([3, 1, 2, 7, 4, 2, 1, 1, 5], 8), 6);
assert.equal(countLeftMoves([1, 2, 3, 4], 100), 0);
assert.equal(countLeftMoves([9, 9, 9, 9], 5), 4);
assert.equal(countLeftMoves([], 5), 0);
assert.equal(countLeftMoves([8, 8, 1, 1, 9, 2], 7), 5); // additional test: the count stays below n = 6
console.log('Solution 12: all tests passed');
```

**Approach:** This is the usual window with one extra counter next to `left`. The prediction: `left` can only move forward and never passes the end of the data, so across the **whole run** it moves at most `n` times (here `n` is the number of days). Together with the `n` moves of `right`, the total is at most `2n`, which is why a `while` inside a `for` is still O(n). The first list needs 6 moves and the last needs 4.

**Dry run:** `dailyCosts = [3, 1, 2, 7, 4, 2, 1, 1, 5]`, `budget = 8`.

| right | total after entering | left moves in this pass | left after | leftMoves so far |
|---|---|---|---|---|
| 0 to 2 | 3, 4, 6 | none | 0 | 0 |
| 3 | 13 | 3 (removes 3, 1, 2) | 3 | 3 |
| 4 | 11 | 1 (removes 7) | 4 | 4 |
| 5 to 7 | 6, 7, 8 | none | 4 | 4 |
| 8 | 13 | 2 (removes 4, 2) | 6 | 6 |

**Time complexity:** O(n). The `while` loop runs at most `n` times in total over the whole function, not per pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives 0. A budget that is never exceeded gives 0. When every item is over budget on its own, each one leaves at once, giving exactly `n` moves.

**Additional test:** For `[8, 8, 1, 1, 9, 2]` with budget 7 the result is `5` (also asserted above), below `n = 6`: the bound `leftMoves <= n` holds for every input.

### Solution 13: Fix the Wrong Leaver

```js
const assert = require('node:assert/strict');

function longestStretchUnder(costs, limit) {
  let left = 0;
  let stretchTotal = 0;
  let longest = 0;
  for (let right = 0; right < costs.length; right += 1) {
    stretchTotal += costs[right];
    while (stretchTotal > limit) {
      stretchTotal -= costs[left]; // the item that leaves is the one at the OLD left
      left += 1;
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

assert.equal(longestStretchUnder([5, 1, 1], 5), 2);
assert.equal(longestStretchUnder([6, 1, 1, 1], 3), 3);
assert.equal(longestStretchUnder([1, 2, 3, 4], 100), 4);
assert.equal(longestStretchUnder([], 3), 0);
assert.equal(longestStretchUnder([4, 4], 3), 0); // additional test: every item is too big
console.log('Solution 13: all tests passed');
```

**Approach:** The starter code ran `left += 1` first and then `stretchTotal -= costs[left]`. That subtracts the item **after** the one that left, an item that is still inside the window, so the running total no longer matches the window. The rule "leaving mirrors entering" means: subtract `costs[left]` while `left` still points at the leaving item, and only then move `left`.

**Dry run (fixed code):** `costs = [5, 1, 1]`, `limit = 5`.

| right | total after entering | shrinking | total after | left | size | longest |
|---|---|---|---|---|---|---|
| 0 | 5 | none | 5 | 0 | 1 | 1 |
| 1 | 6 | subtract `costs[0]` = 5, then left becomes 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | none | 2 | 1 | 2 | 2 |

The starter code, at `right = 1`, moved `left` to 1 and subtracted `costs[1]` (a 1 that is still inside), leaving a total of 5 and the wrong window.

**Time complexity:** O(n), with `n` the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0. When every item is over the limit alone, each leaves at once and the answer is 0. Reading `costs[left]` is always safe because `left` never passes `right + 1`.

**Additional test:** `longestStretchUnder([4, 4], 3)` is `0` (also asserted above).

### Solution 14: Shortest Stretch Reaching a Quota

```js
const assert = require('node:assert/strict');

function shortestQuotaRun(orders, quota) {
  let left = 0;
  let runTotal = 0;
  let shortestLength = Infinity;
  let bestStart = -1;

  for (let right = 0; right < orders.length; right += 1) {
    runTotal += orders[right];
    while (runTotal >= quota) {
      const length = right - left + 1;
      if (length < shortestLength) {
        shortestLength = length;
        bestStart = left;
      }
      runTotal -= orders[left];
      left += 1;
    }
  }
  if (bestStart === -1) {
    return null;
  }
  return [bestStart, bestStart + shortestLength - 1];
}

assert.deepEqual(shortestQuotaRun([2, 3, 1, 2, 4, 3], 7), [4, 5]);
assert.equal(shortestQuotaRun([1, 1, 1], 10), null);
assert.deepEqual(shortestQuotaRun([5, 2, 5, 2], 7), [0, 1]);
assert.deepEqual(shortestQuotaRun([8], 7), [0, 0]);
assert.equal(shortestQuotaRun([], 3), null);
assert.deepEqual(shortestQuotaRun([1, 1, 9, 1], 9), [2, 2]); // additional test: one big order
console.log('Solution 14: all tests passed');
```

**Approach:** The window is valid while `runTotal >= quota`. That is why the answer is recorded **inside** the `while`: right after the loop ends, the window is no longer valid. After recording, the oldest order leaves to see whether a shorter valid window exists. The strict `<` keeps the earliest of equally short runs. Order sizes are positive, so removing an order always lowers the total and shrinking is safe.

**Dry run:** `orders = [2, 3, 1, 2, 4, 3]`, `quota = 7`.

| right | total after entering | windows recorded (length) | best so far | left after |
|---|---|---|---|---|
| 0 to 2 | 2, 5, 6 | none | none | 0 |
| 3 | 8 | positions 0 to 3 (4) | 4 at start 0 | 1 |
| 4 | 10 | 1 to 4 (4), then 2 to 4 (3) | 3 at start 2 | 3 |
| 5 | 9 | 3 to 5 (3), then 4 to 5 (2) | 2 at start 4 | 5 |

The result is `[4, 5]`.

**Time complexity:** O(n), with `n` the number of orders: each index enters once and leaves at most once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or an unreachable quota returns `null`. A single order that reaches the quota gives `[i, i]`. Ties keep the earliest run.

**Additional test:** `shortestQuotaRun([1, 1, 9, 1], 9)` is `[2, 2]` (also asserted above).

### Solution 15: Where the Longest Stretch Starts

```js
const assert = require('node:assert/strict');

function longestAffordableStretch(dailyCosts, budget) {
  let left = 0;
  let total = 0;
  let bestStart = -1;
  let bestLength = 0;

  for (let right = 0; right < dailyCosts.length; right += 1) {
    total += dailyCosts[right];
    while (total > budget) {
      total -= dailyCosts[left];
      left += 1;
    }
    const size = right - left + 1;
    if (size > bestLength) {
      bestLength = size;
      bestStart = left;
    }
  }
  return { start: bestStart, length: bestLength };
}

assert.deepEqual(longestAffordableStretch([3, 1, 2, 7, 4, 2, 1, 1, 5], 8), { start: 4, length: 4 });
assert.deepEqual(longestAffordableStretch([9, 9], 5), { start: -1, length: 0 });
assert.deepEqual(longestAffordableStretch([0, 0, 0], 0), { start: 0, length: 3 });
assert.deepEqual(longestAffordableStretch([], 5), { start: -1, length: 0 });
assert.deepEqual(longestAffordableStretch([1, 1, 1, 1], 2), { start: 0, length: 2 }); // additional test: tie
console.log('Solution 15: all tests passed');
```

**Approach:** After the shrinking loop the window `[left, right]` is valid, so its start is `left` and its size is `right - left + 1`. A strictly bigger size replaces the best, which keeps the earliest window on ties. An over-budget day leaves a window of size 0, and 0 never beats `bestLength`, so `bestStart` stays `-1` when nothing fits.

**Dry run:** `dailyCosts = [3, 1, 2, 7, 4, 2, 1, 1, 5]`, `budget = 8`.

| right | left after shrinking | total | size | bestStart | bestLength |
|---|---|---|---|---|---|
| 0 to 2 | 0 | 3, 4, 6 | 1, 2, 3 | 0 | 3 |
| 3 | 3 | 7 | 1 | 0 | 3 |
| 4 | 4 | 4 | 1 | 0 | 3 |
| 5 to 6 | 4 | 6, 7 | 2, 3 | 0 | 3 |
| 7 | 4 | 8 | 4 | 4 | 4 |
| 8 | 6 | 7 | 3 | 4 | 4 |

**Time complexity:** O(n), with `n` the number of days.

**Space complexity:** O(1) auxiliary (the returned object is output).

**Edge cases:** No day fits: `{ start: -1, length: 0 }`. An empty list: the same. Zero costs with budget 0 fit entirely. Ties keep the earliest start.

**Additional test:** `longestAffordableStretch([1, 1, 1, 1], 2)` is `{ start: 0, length: 2 }` (also asserted above): every run of length 2 ties, and the earliest wins.

### Solution 16: Score the Meal Plan

```js
const assert = require('node:assert/strict');

function pointsFor(total, lower, upper) {
  if (total < lower) {
    return -1;
  }
  if (total > upper) {
    return 1;
  }
  return 0;
}

function scorePlan(calories, k, lower, upper) {
  let windowTotal = 0;
  for (let index = 0; index < k; index += 1) {
    windowTotal += calories[index];
  }
  let score = pointsFor(windowTotal, lower, upper);

  for (let right = k; right < calories.length; right += 1) {
    windowTotal += calories[right]; // the entering day
    windowTotal -= calories[right - k]; // the leaving day
    score += pointsFor(windowTotal, lower, upper);
  }
  return score;
}

assert.equal(scorePlan([3, 1, 4, 1, 5, 9, 2, 6], 3, 7, 12), 2);
assert.equal(scorePlan([5, 5], 1, 5, 5), 0);
assert.equal(scorePlan([1, 1, 1], 3, 5, 9), -1);
assert.equal(scorePlan([9], 1, 1, 5), 1); // additional test: a single block above the range
console.log('Solution 16: all tests passed');
```

**Approach:** Only the number we judge is new: every block total is produced by the usual "add the entering item, drop the leaving item" move, and a small helper `pointsFor` turns a total into -1, 0 or +1. The first block is built once by a loop, and its total is judged before the window moves. Keeping the judging in a helper means the same three-way test is not copied into two places.

**Dry run:** `calories = [3, 1, 4, 1, 5, 9, 2, 6]`, `k = 3`, `lower = 7`, `upper = 12`.

| right | entering | leaving | windowTotal | points | score |
|---|---|---|---|---|---|
| first block | | | 8 | 0 | 0 |
| 3 | 1 | 3 | 6 | -1 | -1 |
| 4 | 5 | 1 | 10 | 0 | -1 |
| 5 | 9 | 4 | 15 | +1 | 0 |
| 6 | 2 | 1 | 16 | +1 | 1 |
| 7 | 6 | 5 | 17 | +1 | 2 |

**Time complexity:** O(n), with `n` the number of days: `k` additions for the first block and one add plus one subtract per later block.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k` equal to the length gives exactly one block. A total equal to `lower` or `upper` earns nothing, because both ends of the range are included. The score can go below 0.

**Additional test:** `scorePlan([9], 1, 1, 5)` is `1` (also asserted above).

### Solution 17: Fewest Repaints

```js
const assert = require('node:assert/strict');

function fewestRepaints(fence, k) {
  let whites = 0; // state: how many white boards are inside the window
  for (let index = 0; index < k; index += 1) {
    if (fence[index] === 'W') {
      whites += 1;
    }
  }
  let fewest = whites;

  for (let right = k; right < fence.length; right += 1) {
    if (fence[right] === 'W') {
      whites += 1; // a white board enters
    }
    if (fence[right - k] === 'W') {
      whites -= 1; // a white board leaves
    }
    if (whites < fewest) {
      fewest = whites;
    }
  }
  return fewest;
}

assert.equal(fewestRepaints('WBWBBWWB', 4), 1);
assert.equal(fewestRepaints('BBBB', 2), 0);
assert.equal(fewestRepaints('WWW', 3), 3);
assert.equal(fewestRepaints('W', 1), 1);
assert.equal(fewestRepaints('WWBBW', 2), 0); // additional test: the black pair is in the middle
console.log('Solution 17: all tests passed');
```

**Approach:** A block of `k` boards turns into a black row after as many repaints as it has white boards, so the answer is the **smallest white count over all blocks**. The state is that count. A board changes it only when it is white, both when it enters and when it leaves. Black boards never need an update.

**Dry run:** `fence = 'WBWBBWWB'`, `k = 4`.

| right | entering | leaving (`right - 4`) | whites | fewest |
|---|---|---|---|---|
| first block `WBWB` | | | 2 | 2 |
| 4 | B | W (index 0) | 1 | 1 |
| 5 | W | B (index 1) | 2 | 1 |
| 6 | W | W (index 2) | 2 | 1 |
| 7 | B | B (index 3) | 2 | 1 |

**Time complexity:** O(n), with `n` the length of the fence.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A fence that is all white needs `k` repaints. A fence that is all black needs 0. With `k` equal to the length there is one block.

**Additional test:** `fewestRepaints('WWBBW', 2)` is `0` (also asserted above): the black pair sits in the middle, so the best block is not the first one.

### Solution 18: Measure Both Ways

```js
const assert = require('node:assert/strict');

function countTouches(items, k) {
  const n = items.length;

  let bruteForce = 0;
  for (let start = 0; start <= n - k; start += 1) {
    for (let offset = 0; offset < k; offset += 1) {
      bruteForce += 1; // one item is added into this block's total
    }
  }

  let window = k; // the first block is built once, one touch per item
  for (let right = k; right < n; right += 1) {
    window += 2; // one item enters (addition) and one leaves (subtraction)
  }
  return { bruteForce, window };
}

assert.deepEqual(countTouches([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3), { bruteForce: 24, window: 17 });
assert.deepEqual(countTouches([4, 4, 4, 4, 4], 1), { bruteForce: 5, window: 9 });
assert.deepEqual(countTouches([7, 7, 7], 3), { bruteForce: 3, window: 3 });
const long = new Array(1000).fill(0);
assert.deepEqual(countTouches(long, 500), { bruteForce: 250500, window: 1500 }); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** The loops have the same shape as the two real algorithms, but instead of adding numbers they add 1 to a counter at every place where an item would be added or subtracted. Brute force has `n - k + 1` blocks and touches `k` items in each. The window touches `k` items once, then two per remaining block. The prediction for 10 items and `k = 3`: `8 * 3 = 24` against `3 + 2 * 7 = 17`. Setting `k = 1` shows that the window is not always cheaper: two touches per step against one.

**Dry run:** `n = 10`, `k = 3`.

| Part | What happens | Touches |
|---|---|---|
| brute force | 8 blocks (`start` 0 to 7), 3 touches each | 24 |
| window, first block | 3 items added once | 3 |
| window, `right` 3 to 9 | 7 steps, 2 touches each | 14 |
| window total | | 17 |

**Time complexity:** The function loops O(n * k) times because it replays the brute-force loops. The window counted inside it costs O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k` equal to `n` gives one block and the same count for both methods. `k = 1` makes the window worse (`2n - 1` against `n`). For large `k` the window wins by a large factor: 1,500 against 250,500 in the last test.

**Additional test:** 1000 items with `k = 500`: `{ bruteForce: 250500, window: 1500 }` (also asserted above).

### Solution 19: Two Kinds of Fruit

```js
const assert = require('node:assert/strict');

function mostFruit(trees) {
  const counts = new Map(); // state: how many trees of each kind are in the window
  let left = 0;
  let best = 0;

  for (let right = 0; right < trees.length; right += 1) {
    const kind = trees[right];
    counts.set(kind, (counts.get(kind) || 0) + 1);

    while (counts.size > 2) {
      const leaving = trees[left];
      counts.set(leaving, counts.get(leaving) - 1);
      if (counts.get(leaving) === 0) {
        counts.delete(leaving); // otherwise size would still count this kind
      }
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(mostFruit(['apple', 'pear', 'apple', 'apple', 'plum']), 4);
assert.equal(mostFruit(['a', 'b', 'c', 'b', 'b', 'c']), 5);
assert.equal(mostFruit([]), 0);
assert.equal(mostFruit(['x']), 1);
assert.equal(mostFruit(['a', 'b', 'c', 'd']), 2); // additional test: every neighbour pair is new
console.log('Solution 19: all tests passed');
```

**Approach:** This is the longest-window pattern with a frequency `Map` as the state. The window is **valid** while it holds at most two kinds, and `counts.size` is the number of kinds only if each key with count 0 is deleted. When a third kind enters, the `while` removes trees from the left until one kind is gone completely. Only then is the window recorded.

**Dry run:** `trees = ['a', 'b', 'c', 'b', 'b', 'c']`.

| right | counts after entering | shrink | counts after | left | size | best |
|---|---|---|---|---|---|---|
| 0 | a:1 | none | a:1 | 0 | 1 | 1 |
| 1 | a:1, b:1 | none | a:1, b:1 | 0 | 2 | 2 |
| 2 | a:1, b:1, c:1 | remove `a`, delete key | b:1, c:1 | 1 | 2 | 2 |
| 3 | b:2, c:1 | none | b:2, c:1 | 1 | 3 | 3 |
| 4 | b:3, c:1 | none | b:3, c:1 | 1 | 4 | 4 |
| 5 | b:3, c:2 | none | b:3, c:2 | 1 | 5 | 5 |

**Time complexity:** O(n), with `n` the number of trees. Each tree enters once and leaves at most once.

**Space complexity:** O(1) auxiliary: the `Map` never holds more than three keys.

**Edge cases:** An empty row gives 0. One kind of fruit means the whole row. When all kinds differ, the best is 2.

**Additional test:** `mostFruit(['a', 'b', 'c', 'd'])` is `2` (also asserted above).

### Solution 20: Trailing Totals With a Warm-Up

```js
const assert = require('node:assert/strict');

function trailingTotals(numbers, k) {
  const totals = [];
  let windowTotal = 0;

  for (let right = 0; right < numbers.length; right += 1) {
    windowTotal += numbers[right];
    if (right - k >= 0) {
      windowTotal -= numbers[right - k]; // only once the window is full
    }
    totals.push(windowTotal);
  }
  return totals;
}

assert.deepEqual(trailingTotals([1, 2, 3, 4, 5], 3), [1, 3, 6, 9, 12]);
assert.deepEqual(trailingTotals([5, 5], 1), [5, 5]);
assert.deepEqual(trailingTotals([2, 4], 5), [2, 6]);
assert.deepEqual(trailingTotals([], 3), []);
assert.deepEqual(trailingTotals([4, -1, 2, 6], 2), [4, 3, 1, 8]); // additional test: negatives are fine
console.log('Solution 20: all tests passed');
```

**Approach:** The window has no separate first block here. During the warm-up (`right < k`), nothing leaves, so the running total simply grows. From index `k` on, the number at `right - k` has slid out of the last `k` days and must be subtracted. The guard `right - k >= 0` is the only difference from the usual fixed window. Negative numbers are no problem: this window has a fixed size, so no shrink rule depends on the sign.

**Dry run:** `numbers = [1, 2, 3, 4, 5]`, `k = 3`.

| right | add | leaving index (`right - 3`) | windowTotal | pushed |
|---|---|---|---|---|
| 0 | 1 | -3 (none) | 1 | 1 |
| 1 | 2 | -2 (none) | 3 | 3 |
| 2 | 3 | -1 (none) | 6 | 6 |
| 3 | 4 | 0, subtract 1 | 9 | 9 |
| 4 | 5 | 1, subtract 2 | 12 | 12 |

**Time complexity:** O(n), with `n` the number of numbers.

**Space complexity:** O(n) for the returned array; O(1) auxiliary besides it.

**Edge cases:** An empty array returns `[]`. `k = 1` copies the array. A `k` larger than the array gives the plain running totals.

**Additional test:** `trailingTotals([4, -1, 2, 6], 2)` is `[4, 3, 1, 8]` (also asserted above).

### Solution 21: Count Windows Within Budget

The slow idea first: try every start and extend the end while the run still fits.

```js
const assert = require('node:assert/strict');

function countAffordableRuns(costs, budget) {
  let count = 0;
  for (let start = 0; start < costs.length; start += 1) {
    let total = 0;
    for (let end = start; end < costs.length; end += 1) {
      total += costs[end];
      if (total > budget) {
        break; // costs are 0 or more, so a longer run only costs more
      }
      count += 1;
    }
  }
  return count;
}

assert.equal(countAffordableRuns([1, 2, 3], 3), 4);
assert.equal(countAffordableRuns([2, 2, 2], 4), 5);
assert.equal(countAffordableRuns([0, 0], 0), 3);
assert.equal(countAffordableRuns([], 5), 0);
assert.equal(countAffordableRuns([6, 1], 5), 1); // additional test: the first day is too expensive alone
console.log('Solution 21: all tests passed (brute force)');
```

**Approach:** Every run has a start and an end. For each start we extend the end one day at a time, add the day to a total, and count the run while the total fits. The `break` is safe because costs are never negative.

**Dry run:** `[2, 2, 2]`, budget 4.

| start | end | total | action | count |
|---|---|---|---|---|
| 0 | 0, 1 | 2, 4 | count both | 2 |
| 0 | 2 | 6 | too much, break | 2 |
| 1 | 1, 2 | 2, 4 | count both | 4 |
| 2 | 2 | 2 | count | 5 |

**Time complexity:** O(n²) in the worst case, with `n` the number of days (when every run fits).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives 0. A day more expensive than the budget adds nothing for the runs that start on it.

**Additional test:** `countAffordableRuns([6, 1], 5)` is `1` (also asserted above).

#### Improved approach: count the starts for each end

For a fixed `right`, shrink until `[left, right]` fits. The starts `left`, `left + 1`, ..., `right` all give valid runs, because removing days from the left only lowers the total. That is `right - left + 1` runs, added in one step.

```js
const assert = require('node:assert/strict');

function countAffordableRuns(costs, budget) {
  let left = 0;
  let total = 0;
  let count = 0;
  for (let right = 0; right < costs.length; right += 1) {
    total += costs[right];
    while (total > budget) {
      total -= costs[left];
      left += 1;
    }
    count += right - left + 1; // all valid runs that end at right
  }
  return count;
}

assert.equal(countAffordableRuns([1, 2, 3], 3), 4);
assert.equal(countAffordableRuns([2, 2, 2], 4), 5);
assert.equal(countAffordableRuns([0, 0], 0), 3);
assert.equal(countAffordableRuns([], 5), 0);
assert.equal(countAffordableRuns([6, 1], 5), 1);
console.log('Solution 21: all tests passed (window)');
```

| right | total after shrinking | left | runs ending here | count |
|---|---|---|---|---|
| 0 | 2 | 0 | 1 | 1 |
| 1 | 4 | 0 | 2 | 3 |
| 2 | 4 (6 minus `costs[0]`) | 1 | 2 | 5 |

**Trade-offs:** The window runs in O(n) time and O(1) auxiliary space, against O(n²) for brute force. It needs costs that are 0 or more: with negative costs, removing a day could raise the total and the "all starts between `left` and `right`" claim would fail.

### Solution 22: Repeated DNA Pieces

```js
const assert = require('node:assert/strict');

function repeatedPieces(dna, k) {
  const counts = new Map(); // how many times each piece has been seen so far
  const repeated = [];

  for (let start = 0; start + k <= dna.length; start += 1) {
    const piece = dna.slice(start, start + k);
    const seenTimes = (counts.get(piece) || 0) + 1;
    counts.set(piece, seenTimes);
    if (seenTimes === 2) {
      repeated.push(piece); // report once, when the second copy appears
    }
  }
  return repeated;
}

assert.deepEqual(repeatedPieces('ACGTACGTAC', 4), ['ACGT', 'CGTA', 'GTAC']);
assert.deepEqual(repeatedPieces('AAAAAA', 2), ['AA']);
assert.deepEqual(repeatedPieces('ACGT', 5), []);
assert.deepEqual(
  repeatedPieces('AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT', 10),
  ['AAAAACCCCC', 'CCCCCAAAAA']
); // additional test: overlapping long pieces
console.log('Solution 22: all tests passed');
```

**Approach:** This is a fixed window whose content is the piece itself. There are `dna.length - k + 1` windows, so the loop runs while `start + k <= dna.length`; a text shorter than `k` runs zero times. A piece is pushed when its count becomes exactly 2: later copies make the count 3, 4, ... and are not pushed again, which gives the "each listed once" rule and the required order.

**Dry run:** `dna = 'ACGTACGTAC'`, `k = 4`.

| start | piece | count after | pushed |
|---|---|---|---|
| 0 | ACGT | 1 | |
| 1 | CGTA | 1 | |
| 2 | GTAC | 1 | |
| 3 | TACG | 1 | |
| 4 | ACGT | 2 | ACGT |
| 5 | CGTA | 2 | CGTA |
| 6 | GTAC | 2 | GTAC |

**Time complexity:** O(n * k), with `n` the length of the text: there are about `n` windows, and each `slice` and each `Map` lookup reads `k` characters. A rolling hash, taught later, brings this to O(n).

**Space complexity:** O(n * k) auxiliary in the worst case for the `Map` keys.

**Edge cases:** `dna` shorter than `k` gives `[]`. A piece that appears many times is reported once. Overlapping copies count (`'AAAAAA'`).

**Additional test:** the 32-letter text with `k = 10` gives `['AAAAACCCCC', 'CCCCCAAAAA']` (also asserted above).

### Solution 23: Burst Alarm

```js
const assert = require('node:assert/strict');

function firstAlarmTime(times, span, limit) {
  let left = 0; // oldest request still inside the window
  for (let right = 0; right < times.length; right += 1) {
    while (times[right] - times[left] > span) {
      left += 1; // too old: the gap to the newest request is above span
    }
    if (right - left + 1 >= limit) {
      return times[right];
    }
  }
  return -1;
}

assert.equal(firstAlarmTime([1, 5, 6, 7], 2, 3), 7);
assert.equal(firstAlarmTime([1, 10, 20], 5, 2), -1);
assert.equal(firstAlarmTime([5, 5, 5], 0, 3), 5);
assert.equal(firstAlarmTime([], 3, 1), -1);
assert.equal(firstAlarmTime([4], 0, 1), 4); // additional test: limit 1 rings at the first request
console.log('Solution 23: all tests passed');
```

**Approach:** The window is the set of requests whose time is within `span` seconds of the newest one. Its size is not chosen in advance: it is whatever the times allow. The `while` shrinks it from the left by comparing **values** (`times[right] - times[left]`), not by counting items. The times are sorted, so once a request is too old for `right`, it is too old for every later request too, and dropping it is safe. The first window that reaches `limit` requests gives the answer.

**Dry run:** `times = [1, 5, 6, 7]`, `span = 2`, `limit = 3`.

| right | times[right] | shrink (gap above 2) | left | size | alarm? |
|---|---|---|---|---|---|
| 0 | 1 | none | 0 | 1 | no |
| 1 | 5 | gap `5 - 1 = 4`, move | 1 | 1 | no |
| 2 | 6 | gap `6 - 5 = 1`, none | 1 | 2 | no |
| 3 | 7 | gap `7 - 5 = 2`, none | 1 | 3 | yes, return 7 |

**Time complexity:** O(n), with `n` the number of requests: `left` and `right` only move forward.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No requests gives `-1`. A span of 0 groups requests with the same second. A `limit` of 1 rings at the first request.

**Additional test:** `firstAlarmTime([4], 0, 1)` is `4` (also asserted above).

### Solution 24: Longest Run With K Rest Days

The slow idea first: start at every day and walk right until a rest day goes over the allowance.

```js
const assert = require('node:assert/strict');

function longestStreak(days, k) {
  let best = 0;
  for (let start = 0; start < days.length; start += 1) {
    let zeros = 0;
    for (let end = start; end < days.length; end += 1) {
      if (days[end] === 0) {
        zeros += 1;
      }
      if (zeros > k) {
        break;
      }
      best = Math.max(best, end - start + 1);
    }
  }
  return best;
}

assert.equal(longestStreak([1, 1, 0, 0, 1, 1, 1, 0, 1], 2), 7);
assert.equal(longestStreak([0, 0, 0], 0), 0);
assert.equal(longestStreak([1, 0, 1, 0, 1], 1), 3);
assert.equal(longestStreak([], 2), 0);
assert.equal(longestStreak([0, 0, 0], 2), 2); // additional test: all rest days, two allowed
console.log('Solution 24: all tests passed (brute force)');
```

**Approach:** For each start we walk right, counting zeros. The walk stops when the count passes `k`, and every stretch walked before that is a candidate. This is correct but starts counting from scratch at every start.

**Dry run:** `[1, 0, 1, 0, 1]`, `k = 1`.

| start | end | zeros | valid? | best |
|---|---|---|---|---|
| 0 | 0, 1, 2 | 0, 1, 1 | yes, lengths 1, 2, 3 | 3 |
| 0 | 3 | 2 | no, break | 3 |
| 1 | 1, 2 | 1, 1 | yes, lengths 1, 2 | 3 |
| 1 | 3 | 2 | no, break | 3 |
| 2 to 4 | | at most 1 | lengths up to 3 | 3 |

**Time complexity:** O(n²) in the worst case, with `n` the number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty log gives 0. With `k = 0` the answer is the longest run of ones.

**Additional test:** `longestStreak([0, 0, 0], 2)` is `2` (also asserted above).

#### Improved approach: one window with a zero counter

The state is `zeros`, the number of rest days inside the window. A zero entering adds 1 and a zero leaving subtracts 1. While `zeros > k`, drop days from the left. Then the window is valid and its size can be recorded.

```js
const assert = require('node:assert/strict');

function longestStreak(days, k) {
  let left = 0;
  let zeros = 0;
  let best = 0;
  for (let right = 0; right < days.length; right += 1) {
    if (days[right] === 0) {
      zeros += 1;
    }
    while (zeros > k) {
      if (days[left] === 0) {
        zeros -= 1;
      }
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(longestStreak([1, 1, 0, 0, 1, 1, 1, 0, 1], 2), 7);
assert.equal(longestStreak([0, 0, 0], 0), 0);
assert.equal(longestStreak([1, 0, 1, 0, 1], 1), 3);
assert.equal(longestStreak([], 2), 0);
assert.equal(longestStreak([0, 0, 0], 2), 2);
console.log('Solution 24: all tests passed (window)');
```

| right | days[right] | zeros after shrinking | left | size | best |
|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 2 | 2 |
| 2 | 1 | 1 | 0 | 3 | 3 |
| 3 | 0 | 2, shrink: drop `1` (left 1), drop `0` (zeros 1, left 2) | 2 | 2 | 3 |
| 4 | 1 | 1 | 2 | 3 | 3 |

**Trade-offs:** O(n) time and O(1) space against O(n²). Both are correct for any `k`. The window only needs the count of zeros, never their positions.

### Solution 25: Jump Past the Repeat

The slow idea first: from each start, grow while no character repeats, using a `Set`.

```js
const assert = require('node:assert/strict');

function longestNoRepeat(text) {
  let longest = 0;
  for (let start = 0; start < text.length; start += 1) {
    const seen = new Set();
    let end = start;
    while (end < text.length && !seen.has(text[end])) {
      seen.add(text[end]);
      end += 1;
    }
    longest = Math.max(longest, end - start);
  }
  return longest;
}

assert.equal(longestNoRepeat('abcabcbb'), 3);
assert.equal(longestNoRepeat('abba'), 2);
assert.equal(longestNoRepeat(''), 0);
assert.equal(longestNoRepeat('pwwkew'), 3);
assert.equal(longestNoRepeat('abcdef'), 6); // additional test: no repeat at all
console.log('Solution 25: all tests passed (brute force)');
```

**Approach:** From every start, add characters to a fresh `Set` until the next character is already inside. The stretch `[start, end)` has no repeats, and its length is `end - start`.

**Dry run:** `'abba'`.

| start | characters added | stops at | length | longest |
|---|---|---|---|---|
| 0 | a, b | `b` (index 2, already in the set) | 2 | 2 |
| 1 | b | `b` (index 2) | 1 | 2 |
| 2 | b, a | end of text | 2 | 2 |
| 3 | a | end of text | 1 | 2 |

**Time complexity:** O(n * m), with `n` the text length and `m` the number of different characters (each walk is at most `m` long). For text with few kinds of characters this is O(n), but for large alphabets it can approach O(n²).

**Space complexity:** O(m) auxiliary for the `Set`.

**Edge cases:** An empty string gives 0. A string of one repeated character gives 1.

**Additional test:** `longestNoRepeat('abcdef')` is `6` (also asserted above).

#### Improved approach: remember where each character was last seen

A `Map` from character to its latest index lets `left` jump past the earlier copy in one move. The window never restarts.

```js
const assert = require('node:assert/strict');

function longestNoRepeat(text) {
  const lastSeen = new Map(); // character -> index where it was seen last
  let left = 0;
  let longest = 0;
  for (let right = 0; right < text.length; right += 1) {
    const character = text[right];
    if (lastSeen.has(character)) {
      // never move left backwards: the earlier copy may be outside the window
      left = Math.max(left, lastSeen.get(character) + 1);
    }
    lastSeen.set(character, right);
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

assert.equal(longestNoRepeat('abcabcbb'), 3);
assert.equal(longestNoRepeat('abba'), 2);
assert.equal(longestNoRepeat(''), 0);
assert.equal(longestNoRepeat('pwwkew'), 3);
assert.equal(longestNoRepeat('abcdef'), 6);
console.log('Solution 25: all tests passed (last-seen jump)');
```

| right | character | lastSeen before | left after | size | longest |
|---|---|---|---|---|---|
| 0 | a | none | 0 | 1 | 1 |
| 1 | b | none | 0 | 2 | 2 |
| 2 | b | b at 1 | 2 | 1 | 2 |
| 3 | a | a at 0, so `max(2, 1)` | 2 | 2 | 2 |

**Trade-offs:** O(n) time, O(m) space, and `left` moves in one jump instead of one step at a time. The `Math.max` is essential: without it, the last row would set `left` to 1 and report the invalid stretch `bba` of size 3.

### Solution 26: Gather the Ones

The slow idea first: count the zeros inside every block from scratch.

```js
const assert = require('node:assert/strict');

function fewestSwapsToGroup(lamps) {
  let onCount = 0;
  for (let index = 0; index < lamps.length; index += 1) {
    onCount += lamps[index];
  }
  if (onCount === 0) {
    return 0;
  }

  let fewest = onCount; // a block can never hold more zeros than its size
  for (let start = 0; start + onCount <= lamps.length; start += 1) {
    let offCount = 0;
    for (let index = start; index < start + onCount; index += 1) {
      if (lamps[index] === 0) {
        offCount += 1;
      }
    }
    fewest = Math.min(fewest, offCount);
  }
  return fewest;
}

assert.equal(fewestSwapsToGroup([1, 0, 1, 0, 1]), 1);
assert.equal(fewestSwapsToGroup([1, 0, 0, 0, 1, 0, 0, 1, 1]), 2);
assert.equal(fewestSwapsToGroup([0, 0, 0]), 0);
assert.equal(fewestSwapsToGroup([]), 0);
assert.equal(fewestSwapsToGroup([1, 1, 1]), 0); // additional test: already grouped
console.log('Solution 26: all tests passed (brute force)');
```

**Approach:** The final block of lit lamps has exactly `onCount` lamps. Whatever block we choose, each off lamp inside it needs one swap with a lit lamp outside it, and there are enough lit lamps outside for that. So the cost of a block is its number of zeros, and we want the block with the fewest. The size comes from the data, which is why the first pass counts the ones.

**Dry run:** `[1, 0, 1, 0, 1]`, `onCount = 3`.

| start | block | offCount | fewest |
|---|---|---|---|
| 0 | `[1, 0, 1]` | 1 | 1 |
| 1 | `[0, 1, 0]` | 2 | 1 |
| 2 | `[1, 0, 1]` | 1 | 1 |

**Time complexity:** O(n * c), with `n` the number of lamps and `c` the number of lit lamps (up to O(n²)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No lit lamps gives 0. All lamps lit gives 0. Empty input gives 0.

**Additional test:** `fewestSwapsToGroup([1, 1, 1])` is `0` (also asserted above).

#### Improved approach: slide the window of size `onCount`

```js
const assert = require('node:assert/strict');

function fewestSwapsToGroup(lamps) {
  let onCount = 0;
  for (let index = 0; index < lamps.length; index += 1) {
    onCount += lamps[index];
  }
  if (onCount === 0) {
    return 0;
  }

  let offCount = 0; // zeros inside the window
  for (let index = 0; index < onCount; index += 1) {
    if (lamps[index] === 0) {
      offCount += 1;
    }
  }
  let fewest = offCount;
  for (let right = onCount; right < lamps.length; right += 1) {
    if (lamps[right] === 0) {
      offCount += 1;
    }
    if (lamps[right - onCount] === 0) {
      offCount -= 1;
    }
    fewest = Math.min(fewest, offCount);
  }
  return fewest;
}

assert.equal(fewestSwapsToGroup([1, 0, 1, 0, 1]), 1);
assert.equal(fewestSwapsToGroup([1, 0, 0, 0, 1, 0, 0, 1, 1]), 2);
assert.equal(fewestSwapsToGroup([0, 0, 0]), 0);
assert.equal(fewestSwapsToGroup([]), 0);
assert.equal(fewestSwapsToGroup([1, 1, 1]), 0);
console.log('Solution 26: all tests passed (window)');
```

| right | enters | leaves (`right - 3`) | offCount | fewest |
|---|---|---|---|---|
| first block | | | 1 | 1 |
| 3 | 0 | 1 | 2 | 1 |
| 4 | 1 | 0 | 1 | 1 |

**Trade-offs:** O(n) time (one pass to count, one to slide) and O(1) space, against O(n * c). Brute force is fine for tiny rows; the window is needed when `c` is large.

### Solution 27: Longest Line of Words

```js
const assert = require('node:assert/strict');

function mostWordsOnLine(words, width) {
  let left = 0;
  let letters = 0; // state: letters in the window, spaces are added when we measure
  let best = 0;

  for (let right = 0; right < words.length; right += 1) {
    letters += words[right].length;
    // a window with right - left + 1 words has right - left spaces
    while (letters + (right - left) > width) {
      letters -= words[left].length;
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(mostWordsOnLine(['the', 'quick', 'brown', 'fox'], 9), 2);
assert.equal(mostWordsOnLine(['a', 'b', 'c'], 5), 3);
assert.equal(mostWordsOnLine(['abcdef'], 3), 0);
assert.equal(mostWordsOnLine([], 5), 0);
assert.equal(mostWordsOnLine(['aa', 'bb', 'cc'], 4), 1); // additional test: two words need 5 characters
console.log('Solution 27: all tests passed');
```

**Approach:** The cost of a window is not just a sum: it is the letters plus one space between each pair of neighbours, `right - left` spaces for `right - left + 1` words. The state stores only the letters, and the spaces are added when the rule is tested. A word wider than `width` empties the window: `left` ends at `right + 1`, the letters are 0, `right - left` is `-1` and the test `-1 > width` is false, so the loop stops with size 0.

**Dry run:** `words = ['the', 'quick', 'brown', 'fox']`, `width = 9`.

| right | letters after adding | line length | shrinking | left | size | best |
|---|---|---|---|---|---|---|
| 0 | 3 | `3 + 0 = 3` | none | 0 | 1 | 1 |
| 1 | 8 | `8 + 1 = 9` | none | 0 | 2 | 2 |
| 2 | 13 | `13 + 2 = 15` | drop `the` (letters 10, length 11), drop `quick` (letters 5, length 5) | 2 | 1 | 2 |
| 3 | 8 | `8 + 1 = 9` | none | 2 | 2 | 2 |

**Time complexity:** O(n), with `n` the number of words.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A word wider than the line counts as 0. A single word that fits gives 1. No words gives 0. Exactly full lines are allowed (`<=`).

**Additional test:** `mostWordsOnLine(['aa', 'bb', 'cc'], 4)` is `1` (also asserted above).

### Solution 28: Spot the Failing Input

```js
const assert = require('node:assert/strict');

// Correct only for numbers that are 0 or more.
function windowLongest(numbers, limit) {
  let left = 0;
  let total = 0;
  let longest = 0;
  for (let right = 0; right < numbers.length; right += 1) {
    total += numbers[right];
    while (total > limit && left <= right) {
      total -= numbers[left];
      left += 1;
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

function bruteLongest(numbers, limit) {
  let longest = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let total = 0;
    for (let end = start; end < numbers.length; end += 1) {
      total += numbers[end];
      if (total <= limit) {
        longest = Math.max(longest, end - start + 1); // no break: later negatives can lower the total
      }
    }
  }
  return longest;
}

function findFailingInput(candidates, limit) {
  for (let index = 0; index < candidates.length; index += 1) {
    if (windowLongest(candidates[index], limit) !== bruteLongest(candidates[index], limit)) {
      return candidates[index];
    }
  }
  return null;
}

assert.deepEqual(findFailingInput([[1, 2, 3], [2, 2, 2], [5, -4, -4]], 3), [5, -4, -4]);
assert.equal(findFailingInput([[1, 2], [3, 0]], 3), null);
assert.equal(bruteLongest([5, -4, -4], 3), 3);
assert.equal(windowLongest([5, -4, -4], 3), 2);
assert.equal(findFailingInput([], 3), null); // additional test: no candidates
console.log('Solution 28: all tests passed');
```

**Approach:** The window shrinks because "dropping the left item can only lower the total". That sentence is true only for numbers that are 0 or more. With a negative number later in the data, a stretch that is too big now may fit again after the negatives arrive, but the window has already thrown away its left end. The brute force does not make that assumption: it checks every stretch and never stops early. `findFailingInput` compares the two on each candidate and returns the first disagreement. This is also how you test a fast idea in practice: compare it with a slow version that is simple enough to trust on many small inputs.

**Dry run:** `numbers = [5, -4, -4]`, `limit = 3`.

| Step | window version | brute force |
|---|---|---|
| `right = 0` | total 5 is above 3: drop `5`, window empty, `left = 1` | start 0: totals 5 (no), 1 (yes, length 2), -3 (yes, length 3) |
| `right = 1` | total -4, size 1 | start 1: totals -4, -8, lengths 1, 2 |
| `right = 2` | total -8, size 2 | start 2: total -4, length 1 |
| result | 2 | 3 |

**Time complexity:** `windowLongest` is O(n); `bruteLongest` is O(n²); `findFailingInput` is the sum over the `c` candidates, O(c * n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No candidates gives `null`. Candidates with only non-negative numbers never fail.

**Additional test:** `findFailingInput([], 3)` is `null` (also asserted above).

### Solution 29: Count Stretches With At Most K Kinds

The slow idea first: from each start, grow the stretch while the kinds stay within `k`.

```js
const assert = require('node:assert/strict');

function countAtMostKinds(text, k) {
  let total = 0;
  for (let start = 0; start < text.length; start += 1) {
    const kinds = new Set();
    for (let end = start; end < text.length; end += 1) {
      kinds.add(text[end]);
      if (kinds.size > k) {
        break; // a longer stretch can only have more kinds
      }
      total += 1;
    }
  }
  return total;
}

assert.equal(countAtMostKinds('aab', 1), 4);
assert.equal(countAtMostKinds('abc', 2), 5);
assert.equal(countAtMostKinds('abc', 0), 0);
assert.equal(countAtMostKinds('', 3), 0);
assert.equal(countAtMostKinds('abab', 1), 4); // additional test: no neighbours are equal
console.log('Solution 29: all tests passed (brute force)');
```

**Approach:** For every start, add characters to a `Set` and count each stretch whose set still has at most `k` members. Once it has more, longer stretches from the same start only add kinds, so we stop.

**Dry run:** `'abc'`, `k = 2`.

| start | end | kinds | counted | total |
|---|---|---|---|---|
| 0 | 0, 1 | a; a, b | yes, yes | 2 |
| 0 | 2 | a, b, c (3) | no, break | 2 |
| 1 | 1, 2 | b; b, c | yes, yes | 4 |
| 2 | 2 | c | yes | 5 |

**Time complexity:** O(n * m), with `n` the length and `m` the number of different characters.

**Space complexity:** O(m) auxiliary.

**Edge cases:** `k = 0` gives 0. Empty text gives 0.

**Additional test:** `countAtMostKinds('abab', 1)` is `4` (also asserted above).

#### Improved approach: a window with a frequency `Map`

```js
const assert = require('node:assert/strict');

function countAtMostKinds(text, k) {
  const counts = new Map();
  let left = 0;
  let total = 0;
  for (let right = 0; right < text.length; right += 1) {
    counts.set(text[right], (counts.get(text[right]) || 0) + 1);
    while (counts.size > k) {
      const leaving = text[left];
      counts.set(leaving, counts.get(leaving) - 1);
      if (counts.get(leaving) === 0) {
        counts.delete(leaving);
      }
      left += 1;
    }
    total += right - left + 1; // every start from left to right is valid
  }
  return total;
}

assert.equal(countAtMostKinds('aab', 1), 4);
assert.equal(countAtMostKinds('abc', 2), 5);
assert.equal(countAtMostKinds('abc', 0), 0);
assert.equal(countAtMostKinds('', 3), 0);
assert.equal(countAtMostKinds('abab', 1), 4);
console.log('Solution 29: all tests passed (window)');
```

| right | counts after shrinking | left | added | total |
|---|---|---|---|---|
| 0 (`a`) | a:1 | 0 | 1 | 1 |
| 1 (`b`) | a:1, b:1 | 0 | 2 | 3 |
| 2 (`c`) | after dropping `a`: b:1, c:1 | 1 | 2 | 5 |

**Trade-offs:** O(n) time and O(m) space (the `Map` holds at most `k + 1` keys), against O(n * m). With `k = 0`, every character is added and removed again, so `left` follows `right + 1` and nothing is counted.

### Solution 30: Edit Within Budget

```js
const assert = require('node:assert/strict');

function longestWithinEditBudget(source, target, budget) {
  // cost of changing the letter at one position
  function costAt(index) {
    return Math.abs(source.charCodeAt(index) - target.charCodeAt(index));
  }

  let left = 0;
  let spent = 0; // state: total cost of the positions in the window
  let best = 0;
  for (let right = 0; right < source.length; right += 1) {
    spent += costAt(right);
    while (spent > budget) {
      spent -= costAt(left);
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(longestWithinEditBudget('abcd', 'bcdf', 3), 3);
assert.equal(longestWithinEditBudget('abcd', 'cdef', 3), 1);
assert.equal(longestWithinEditBudget('abcd', 'acde', 0), 1);
assert.equal(longestWithinEditBudget('', '', 5), 0);
assert.equal(longestWithinEditBudget('kitten', 'kitten', 0), 6); // additional test: identical strings
console.log('Solution 30: all tests passed');
```

**Approach:** The costs are never negative, so this is the budget window of Problem 15 again. The only new part is where the numbers come from: `costAt(index)` compares the two letters at one position, and the same helper is used for the entering and for the leaving position, so they always agree. No array of costs is built.

**Dry run:** `source = 'abcd'`, `target = 'bcdf'`, `budget = 3` (costs 1, 1, 1, 2).

| right | cost added | spent after adding | shrinking | left | size | best |
|---|---|---|---|---|---|---|
| 0 | 1 | 1 | none | 0 | 1 | 1 |
| 1 | 1 | 2 | none | 0 | 2 | 2 |
| 2 | 1 | 3 | none | 0 | 3 | 3 |
| 3 | 2 | 5 | subtract 1 (4), subtract 1 (3) | 2 | 2 | 3 |

**Time complexity:** O(n), with `n` the string length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty strings give 0. A budget of 0 allows only positions where the letters already match. Identical strings give their full length.

**Additional test:** `longestWithinEditBudget('kitten', 'kitten', 0)` is `6` (also asserted above).

### Solution 31: Calm the Cashier

The slow idea first: for every start of the calm period, add up the flustered customers again.

```js
const assert = require('node:assert/strict');

function mostSatisfied(customers, flustered, minutes) {
  let base = 0;
  for (let minute = 0; minute < customers.length; minute += 1) {
    if (flustered[minute] === 0) {
      base += customers[minute];
    }
  }

  let bestGain = 0;
  for (let start = 0; start + minutes <= customers.length; start += 1) {
    let gain = 0;
    for (let minute = start; minute < start + minutes; minute += 1) {
      if (flustered[minute] === 1) {
        gain += customers[minute];
      }
    }
    bestGain = Math.max(bestGain, gain);
  }
  return base + bestGain;
}

assert.equal(mostSatisfied([4, 2, 3, 5, 1], [1, 0, 1, 1, 0], 2), 11);
assert.equal(mostSatisfied([2, 6, 6, 9], [0, 0, 0, 0], 2), 23);
assert.equal(mostSatisfied([5, 5], [1, 1], 2), 10);
assert.equal(mostSatisfied([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3), 16); // additional test
console.log('Solution 31: all tests passed (brute force)');
```

**Approach:** Customers in calm minutes are happy whatever we do: that is the **base**. The technique only changes the minutes where the cashier is flustered, so for each possible window the **gain** is the flustered customers inside it. The answer is `base + bestGain`. Brute force recomputes each gain by walking the window.

**Dry run:** `customers = [4, 2, 3, 5, 1]`, `flustered = [1, 0, 1, 1, 0]`, `minutes = 2`. The base is `2 + 1 = 3`.

| start | minutes covered | flustered customers | gain | bestGain |
|---|---|---|---|---|
| 0 | 0, 1 | 4 | 4 | 4 |
| 1 | 1, 2 | 3 | 3 | 4 |
| 2 | 2, 3 | 3 + 5 | 8 | 8 |
| 3 | 3, 4 | 5 | 5 | 8 |

The result is `3 + 8 = 11`.

**Time complexity:** O(n * minutes), with `n` the number of minutes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Nobody flustered gives gain 0. A window covering everything gives the whole total.

**Additional test:** the first sample of the classic version of this puzzle gives `16` (also asserted above).

#### Improved approach: slide the gain

```js
const assert = require('node:assert/strict');

function mostSatisfied(customers, flustered, minutes) {
  let base = 0;
  let gain = 0; // flustered customers inside the window
  for (let minute = 0; minute < customers.length; minute += 1) {
    if (flustered[minute] === 0) {
      base += customers[minute];
    } else if (minute < minutes) {
      gain += customers[minute];
    }
  }

  let bestGain = gain;
  for (let right = minutes; right < customers.length; right += 1) {
    if (flustered[right] === 1) {
      gain += customers[right];
    }
    if (flustered[right - minutes] === 1) {
      gain -= customers[right - minutes];
    }
    bestGain = Math.max(bestGain, gain);
  }
  return base + bestGain;
}

assert.equal(mostSatisfied([4, 2, 3, 5, 1], [1, 0, 1, 1, 0], 2), 11);
assert.equal(mostSatisfied([2, 6, 6, 9], [0, 0, 0, 0], 2), 23);
assert.equal(mostSatisfied([5, 5], [1, 1], 2), 10);
assert.equal(mostSatisfied([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3), 16);
console.log('Solution 31: all tests passed (window)');
```

| right | enters | leaves | gain | bestGain |
|---|---|---|---|---|
| first window (minutes 0, 1) | | | 4 | 4 |
| 2 | +3 | -4 | 3 | 4 |
| 3 | +5 | -0 (minute 1 is calm) | 8 | 8 |
| 4 | +0 (calm) | -3 | 5 | 8 |

**Trade-offs:** O(n) time and O(1) space against O(n * minutes). The first loop builds the base and the first window together, so the data is read only once before sliding.

### Solution 32: Cards From Either End

The slow idea first: try every split between the left and the right end.

```js
const assert = require('node:assert/strict');

function bestCardTotal(cards, k) {
  let best = 0;
  for (let fromLeft = 0; fromLeft <= k; fromLeft += 1) {
    const fromRight = k - fromLeft;
    let total = 0;
    for (let index = 0; index < fromLeft; index += 1) {
      total += cards[index];
    }
    for (let index = 0; index < fromRight; index += 1) {
      total += cards[cards.length - 1 - index];
    }
    best = Math.max(best, total);
  }
  return best;
}

assert.equal(bestCardTotal([1, 2, 3, 4, 5, 6, 1], 3), 12);
assert.equal(bestCardTotal([2, 2, 2], 2), 4);
assert.equal(bestCardTotal([9, 7, 7, 9, 7, 7, 9], 7), 55);
assert.equal(bestCardTotal([4, 8], 0), 0);
assert.equal(bestCardTotal([1, 9, 1], 1), 1); // additional test: the middle card cannot be taken
console.log('Solution 32: all tests passed (brute force)');
```

**Approach:** Taking `fromLeft` cards from the left and `k - fromLeft` from the right covers every way to take `k` cards from the ends, because the order in which you take them does not change which cards you end up with. For each split we add up the cards from scratch.

**Dry run:** `[1, 2, 3, 4, 5, 6, 1]`, `k = 3`.

| fromLeft | fromRight | cards taken | total | best |
|---|---|---|---|---|
| 0 | 3 | 1, 6, 5 | 12 | 12 |
| 1 | 2 | 1, then 1, 6 | 8 | 12 |
| 2 | 1 | 1, 2, then 1 | 4 | 12 |
| 3 | 0 | 1, 2, 3 | 6 | 12 |

**Time complexity:** O(k²), with `k` the number of cards taken.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k = 0` gives 0. `k` equal to the number of cards takes everything.

**Additional test:** `bestCardTotal([1, 9, 1], 1)` is `1` (also asserted above): the 9 is in the middle and cannot be taken first.

#### Improved approach: look at the cards you leave behind

The untouched cards are one block of `n - k` neighbours. What you collect is `all - leftBehind`, so the best collection leaves the **smallest** middle block: a fixed window.

```js
const assert = require('node:assert/strict');

function bestCardTotal(cards, k) {
  let all = 0;
  for (let index = 0; index < cards.length; index += 1) {
    all += cards[index];
  }
  const middleSize = cards.length - k;
  if (middleSize === 0) {
    return all;
  }

  let middleTotal = 0;
  for (let index = 0; index < middleSize; index += 1) {
    middleTotal += cards[index];
  }
  let smallestMiddle = middleTotal;
  for (let right = middleSize; right < cards.length; right += 1) {
    middleTotal += cards[right];
    middleTotal -= cards[right - middleSize];
    smallestMiddle = Math.min(smallestMiddle, middleTotal);
  }
  return all - smallestMiddle;
}

assert.equal(bestCardTotal([1, 2, 3, 4, 5, 6, 1], 3), 12);
assert.equal(bestCardTotal([2, 2, 2], 2), 4);
assert.equal(bestCardTotal([9, 7, 7, 9, 7, 7, 9], 7), 55);
assert.equal(bestCardTotal([4, 8], 0), 0);
assert.equal(bestCardTotal([1, 9, 1], 1), 1);
console.log('Solution 32: all tests passed (middle window)');
```

| right | middleTotal (size 4) | smallestMiddle |
|---|---|---|
| first window `1, 2, 3, 4` | 10 | 10 |
| 4 | 14 | 10 |
| 5 | 18 | 10 |
| 6 | 16 | 10 |

The total of all cards is 22, so the answer is `22 - 10 = 12`.

**Trade-offs:** O(n) time and O(1) space. It is faster than O(k²) when `k` is large, and it shows the habit of asking "what stays behind?" when the cards taken are split in two places.

### Solution 33: Product Under a Limit

The slow idea first: from each start, multiply on until the product reaches the limit.

```js
const assert = require('node:assert/strict');

function countProductsBelow(numbers, limit) {
  let count = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let product = 1;
    for (let end = start; end < numbers.length; end += 1) {
      product *= numbers[end];
      if (product >= limit) {
        break; // the numbers are 1 or more, so the product cannot shrink again
      }
      count += 1;
    }
  }
  return count;
}

assert.equal(countProductsBelow([10, 5, 2, 6], 100), 8);
assert.equal(countProductsBelow([1, 2, 3], 0), 0);
assert.equal(countProductsBelow([1, 1, 1], 2), 6);
assert.equal(countProductsBelow([], 10), 0);
assert.equal(countProductsBelow([3, 4], 2), 0); // additional test: every single number is too big
console.log('Solution 33: all tests passed (brute force)');
```

**Approach:** For each start, keep multiplying and count each run whose product is still below the limit. Because every number is at least 1, once the product reaches the limit it stays there, so the `break` is safe.

**Dry run:** `[10, 5, 2, 6]`, `limit = 100`.

| start | products as end grows | counted |
|---|---|---|
| 0 | 10, 50, 100 (stop) | 2 |
| 1 | 5, 10, 60 | 3 |
| 2 | 2, 12 | 2 |
| 3 | 6 | 1 |

The total is 8.

**Time complexity:** O(n²) in the worst case (many ones).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit of 0 or 1 gives 0 (the smallest product is at least 1). Empty input gives 0.

**Additional test:** `countProductsBelow([3, 4], 2)` is `0` (also asserted above).

#### Improved approach: a product as the window state

```js
const assert = require('node:assert/strict');

function countProductsBelow(numbers, limit) {
  if (limit <= 1) {
    return 0; // no run can have a product below 1
  }
  let left = 0;
  let product = 1; // the product of an empty window
  let count = 0;
  for (let right = 0; right < numbers.length; right += 1) {
    product *= numbers[right];
    while (product >= limit) {
      product /= numbers[left]; // exact, because product is a multiple of numbers[left]
      left += 1;
    }
    count += right - left + 1;
  }
  return count;
}

assert.equal(countProductsBelow([10, 5, 2, 6], 100), 8);
assert.equal(countProductsBelow([1, 2, 3], 0), 0);
assert.equal(countProductsBelow([1, 1, 1], 2), 6);
assert.equal(countProductsBelow([], 10), 0);
assert.equal(countProductsBelow([3, 4], 2), 0);
console.log('Solution 33: all tests passed (window)');
```

| right | product after shrinking | left | added | count |
|---|---|---|---|---|
| 0 | 10 | 0 | 1 | 1 |
| 1 | 50 | 0 | 2 | 3 |
| 2 | 100, divide by 10, gives 10 | 1 | 2 | 5 |
| 3 | 60 | 1 | 3 | 8 |

**Trade-offs:** O(n) time and O(1) space. The guard `limit <= 1` is needed: with `limit = 1` the product 1 of an empty window would still be `>= limit` and `left` would run past the end. The division is exact for whole numbers; with decimals it would drift, which is why the numbers are whole.

### Solution 34: Longest Run With Exact Total

```js
const assert = require('node:assert/strict');

function longestRunWithTotal(numbers, target) {
  let left = 0;
  let total = 0;
  let best = 0;

  for (let right = 0; right < numbers.length; right += 1) {
    total += numbers[right];
    while (total > target) {
      total -= numbers[left];
      left += 1;
    }
    // here total <= target; the window is only an answer when it is exactly target
    if (total === target) {
      best = Math.max(best, right - left + 1);
    }
  }
  return best;
}

assert.equal(longestRunWithTotal([1, 2, 1, 0, 1, 1, 0], 4), 4);
assert.equal(longestRunWithTotal([1, 1], 5), 0);
assert.equal(longestRunWithTotal([0, 0, 5], 0), 2);
assert.equal(longestRunWithTotal([], 0), 0);
assert.equal(longestRunWithTotal([2, 0, 0, 2], 2), 3); // additional test: zeros stretch the run
console.log('Solution 34: all tests passed');
```

**Approach:** For a fixed `right`, the smallest `left` with `total <= target` gives the longest run ending at `right` that can reach the target: moving `left` right only lowers the total, so a smaller `left` is the only place a total equal to the target can be longest. If the total there is below the target, no start works for this `right` (they would all be lower), so nothing is recorded. This relies on numbers that are 0 or more; with negatives the argument fails (Problem 28).

**Dry run:** `numbers = [1, 2, 1, 0, 1, 1, 0]`, `target = 4`.

| right | total after shrinking | left | equals 4? | size | best |
|---|---|---|---|---|---|
| 0 | 1 | 0 | no | | 0 |
| 1 | 3 | 0 | no | | 0 |
| 2 | 4 | 0 | yes | 3 | 3 |
| 3 | 4 | 0 | yes | 4 | 4 |
| 4 | 5, then 4 after dropping `1` | 1 | yes | 4 | 4 |
| 5 | 5, then 3 after dropping `2` | 2 | no | | 4 |
| 6 | 3 | 2 | no | | 4 |

**Time complexity:** O(n), with `n` the number of numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No run with the exact total gives 0. A target of 0 finds runs of zeros. Several equal windows: the longest wins.

**Additional test:** `longestRunWithTotal([2, 0, 0, 2], 2)` is `3` (also asserted above): `[2, 0, 0]` and `[0, 0, 2]`.

### Solution 35: Best Block With No Repeats

The slow idea first: from each start, grow the block until a value repeats.

```js
const assert = require('node:assert/strict');

function bestUniqueTotal(scores) {
  let best = 0;
  for (let start = 0; start < scores.length; start += 1) {
    const seen = new Set();
    let total = 0;
    for (let end = start; end < scores.length; end += 1) {
      if (seen.has(scores[end])) {
        break;
      }
      seen.add(scores[end]);
      total += scores[end];
      best = Math.max(best, total);
    }
  }
  return best;
}

assert.equal(bestUniqueTotal([4, 2, 4, 5, 6]), 17);
assert.equal(bestUniqueTotal([5, 2, 1, 2, 5, 2, 1, 2, 5]), 8);
assert.equal(bestUniqueTotal([3, 3, 3]), 3);
assert.equal(bestUniqueTotal([]), 0);
assert.equal(bestUniqueTotal([7]), 7); // additional test: one score
console.log('Solution 35: all tests passed (brute force)');
```

**Approach:** From each start, keep adding scores to a fresh `Set` and a running total until the next score is already in the set. Every prefix of that walk is a valid block, so the total is a candidate each time.

**Dry run:** `[4, 2, 4, 5, 6]`.

| start | scores added | stops at | best |
|---|---|---|---|
| 0 | 4, 2 (total 6) | `4` at index 2 | 6 |
| 1 | 2, 4, 5, 6 (total 17) | end | 17 |
| 2 | 4, 5, 6 (15) | end | 17 |
| 3, 4 | 5, 6 (11); 6 | end | 17 |

**Time complexity:** O(n * m), with `m` the number of different values (each walk ends at the first repeat).

**Space complexity:** O(m) auxiliary.

**Edge cases:** Empty input gives 0. All values equal gives the largest single value.

**Additional test:** `bestUniqueTotal([7])` is `7` (also asserted above).

#### Improved approach: a `Set` and a total that slide

```js
const assert = require('node:assert/strict');

function bestUniqueTotal(scores) {
  const inWindow = new Set(); // values inside the window
  let left = 0;
  let total = 0;
  let best = 0;
  for (let right = 0; right < scores.length; right += 1) {
    while (inWindow.has(scores[right])) {
      inWindow.delete(scores[left]);
      total -= scores[left];
      left += 1;
    }
    inWindow.add(scores[right]);
    total += scores[right];
    best = Math.max(best, total);
  }
  return best;
}

assert.equal(bestUniqueTotal([4, 2, 4, 5, 6]), 17);
assert.equal(bestUniqueTotal([5, 2, 1, 2, 5, 2, 1, 2, 5]), 8);
assert.equal(bestUniqueTotal([3, 3, 3]), 3);
assert.equal(bestUniqueTotal([]), 0);
assert.equal(bestUniqueTotal([7]), 7);
console.log('Solution 35: all tests passed (window)');
```

| right | value | shrinking | set after | total | best |
|---|---|---|---|---|---|
| 0 | 4 | none | {4} | 4 | 4 |
| 1 | 2 | none | {4, 2} | 6 | 6 |
| 2 | 4 | drop 4 (left 1) | {2, 4} | 6 | 6 |
| 3 | 5 | none | {2, 4, 5} | 11 | 11 |
| 4 | 6 | none | {2, 4, 5, 6} | 17 | 17 |

**Trade-offs:** O(n) time, O(m) space. Here the shrinking comes **before** adding the new value (the rule is "the set must not hold it yet"), unlike the windows where you add first and shrink when the rule breaks. The `Set` removal is correct because the window never holds the same value twice.

### Solution 36: Count Substrings With All Three Letters

The slow idea first: from each start, find the first end where all three letters have appeared.

```js
const assert = require('node:assert/strict');

function countWithAllThree(text) {
  let total = 0;
  for (let start = 0; start < text.length; start += 1) {
    const seen = new Set();
    for (let end = start; end < text.length; end += 1) {
      seen.add(text[end]);
      if (seen.size === 3) {
        total += text.length - end; // this end and every later end are valid
        break;
      }
    }
  }
  return total;
}

assert.equal(countWithAllThree('abcabc'), 10);
assert.equal(countWithAllThree('aaacb'), 3);
assert.equal(countWithAllThree('ab'), 0);
assert.equal(countWithAllThree(''), 0);
assert.equal(countWithAllThree('cabc'), 3); // additional test
console.log('Solution 36: all tests passed (brute force)');
```

**Approach:** A substring that has all three letters keeps them when it grows to the right. So for each start we only need the **first** end where the three letters have appeared; that end and all `text.length - end - 1` later ends are valid, which is `text.length - end` substrings.

**Dry run:** `'abcabc'`.

| start | first end with a, b and c | substrings added | total |
|---|---|---|---|
| 0 | 2 | `6 - 2 = 4` | 4 |
| 1 | 3 | 3 | 7 |
| 2 | 4 | 2 | 9 |
| 3 | 5 | 1 | 10 |
| 4, 5 | none | 0 | 10 |

**Time complexity:** O(n²) in the worst case, with `n` the text length.

**Space complexity:** O(1) auxiliary (the set has at most 3 members).

**Edge cases:** Text with fewer than three kinds gives 0. Empty text gives 0.

**Additional test:** `countWithAllThree('cabc')` is `3` (also asserted above): `cab`, `cabc` and `abc`.

#### Improved approach: shrink while the window is still valid

```js
const assert = require('node:assert/strict');

function countWithAllThree(text) {
  const counts = { a: 0, b: 0, c: 0 };
  let left = 0;
  let total = 0;
  for (let right = 0; right < text.length; right += 1) {
    counts[text[right]] += 1;
    while (counts.a > 0 && counts.b > 0 && counts.c > 0) {
      counts[text[left]] -= 1; // keep shrinking while all three letters remain
      left += 1;
    }
    total += left; // starts 0 .. left - 1 were valid for this right
  }
  return total;
}

assert.equal(countWithAllThree('abcabc'), 10);
assert.equal(countWithAllThree('aaacb'), 3);
assert.equal(countWithAllThree('ab'), 0);
assert.equal(countWithAllThree(''), 0);
assert.equal(countWithAllThree('cabc'), 3);
console.log('Solution 36: all tests passed (window)');
```

| right | window had all three? | shrinking | left after | added | total |
|---|---|---|---|---|---|
| 0, 1 | no | none | 0 | 0 | 0 |
| 2 | yes | drop `a` | 1 | 1 | 1 |
| 3 | yes | drop `b` | 2 | 2 | 3 |
| 4 | yes | drop `c` | 3 | 3 | 6 |
| 5 | yes | drop `a` | 4 | 4 | 10 |

**Trade-offs:** O(n) time and O(1) space. This is the "shortest flavour" turned into a count: the loop shrinks while the window is **valid**, and the number of starts left behind is `left`. The brute force is simpler to read but repeats the scan from every start.

### Solution 37: Find All Anagram Starts

The slow idea first: sort the letters of every block and compare with the sorted pattern.

```js
const assert = require('node:assert/strict');

function anagramStarts(text, pattern) {
  const sortedPattern = pattern.split('').sort().join('');
  const starts = [];
  for (let start = 0; start + pattern.length <= text.length; start += 1) {
    const block = text.slice(start, start + pattern.length);
    if (block.split('').sort().join('') === sortedPattern) {
      starts.push(start);
    }
  }
  return starts;
}

assert.deepEqual(anagramStarts('cbaebabacd', 'abc'), [0, 6]);
assert.deepEqual(anagramStarts('abab', 'ab'), [0, 1, 2]);
assert.deepEqual(anagramStarts('a', 'ab'), []);
assert.deepEqual(anagramStarts('', 'a'), []);
assert.deepEqual(anagramStarts('aaaa', 'aa'), [0, 1, 2]); // additional test: overlapping matches
console.log('Solution 37: all tests passed (sorting)');
```

**Approach:** Two strings are anagrams exactly when their sorted letters are equal. Every block of `pattern.length` characters is sorted and compared with the sorted pattern, which is simple and correct but sorts `k` letters again for every start.

**Dry run:** `text = 'abab'`, `pattern = 'ab'` (sorted `'ab'`).

| start | block | sorted | equals `'ab'`? | starts |
|---|---|---|---|---|
| 0 | ab | ab | yes | [0] |
| 1 | ba | ab | yes | [0, 1] |
| 2 | ab | ab | yes | [0, 1, 2] |

**Time complexity:** O(n * k log k), with `n` the text length and `k` the pattern length.

**Space complexity:** O(k) auxiliary.

**Edge cases:** A pattern longer than the text runs the loop zero times. Overlapping matches are all reported.

**Additional test:** `anagramStarts('aaaa', 'aa')` is `[0, 1, 2]` (also asserted above).

#### Improved approach: a `need` map and a `missing` counter

`need` holds, for each letter, how many more are needed in the window (negative means too many). `missing` is the number of letters still lacking in total; the window is an anagram when it is 0.

```js
const assert = require('node:assert/strict');

function anagramStarts(text, pattern) {
  const k = pattern.length;
  const need = new Map();
  for (let index = 0; index < k; index += 1) {
    need.set(pattern[index], (need.get(pattern[index]) || 0) + 1);
  }
  let missing = k;
  const starts = [];

  for (let right = 0; right < text.length; right += 1) {
    const entering = text[right];
    if ((need.get(entering) || 0) > 0) {
      missing -= 1; // this letter was still needed
    }
    need.set(entering, (need.get(entering) || 0) - 1);

    if (right >= k) {
      const leaving = text[right - k];
      need.set(leaving, need.get(leaving) + 1);
      if (need.get(leaving) > 0) {
        missing += 1; // the window now lacks this letter again
      }
    }
    if (right >= k - 1 && missing === 0) {
      starts.push(right - k + 1);
    }
  }
  return starts;
}

assert.deepEqual(anagramStarts('cbaebabacd', 'abc'), [0, 6]);
assert.deepEqual(anagramStarts('abab', 'ab'), [0, 1, 2]);
assert.deepEqual(anagramStarts('a', 'ab'), []);
assert.deepEqual(anagramStarts('', 'a'), []);
assert.deepEqual(anagramStarts('aaaa', 'aa'), [0, 1, 2]);
console.log('Solution 37: all tests passed (missing counter)');
```

Dry run on `'cbaebabacd'` with `'abc'` (`need` starts as a:1, b:1, c:1 and `missing` as 3):

| right | enters | leaves | missing after | anagram at |
|---|---|---|---|---|
| 0 to 2 | c, b, a | none | 0 | 0 |
| 3 | e | c | 1 | |
| 4 | b | b | 1 | |
| 5 | a | a | 1 | |
| 6 | b | e | 1 | |
| 7 | a | b | 1 | |
| 8 | c | a | 0 | 6 |
| 9 | d | b | 1 | |

**Trade-offs:** O(n) time and O(m) space, with `m` the number of different letters, against O(n * k log k) for sorting. Only a letter that crosses between "needed" and "not needed" changes `missing`, which is why a comparison of whole maps is never needed.

### Solution 38: Best Window Around the Ring

```js
const assert = require('node:assert/strict');

function bestRingTotal(brightness, k) {
  const n = brightness.length;
  let total = 0;
  for (let index = 0; index < k; index += 1) {
    total += brightness[index];
  }
  let best = total;

  // a ring has n different blocks: one for each start position
  for (let start = 1; start < n; start += 1) {
    total += brightness[(start + k - 1) % n]; // new last lamp, wrapped
    total -= brightness[start - 1]; // the lamp the block just left behind
    best = Math.max(best, total);
  }
  return best;
}

assert.equal(bestRingTotal([5, 1, 1, 1, 5], 3), 11);
assert.equal(bestRingTotal([1, 2, 3], 3), 6);
assert.equal(bestRingTotal([-1, -2, -3], 2), -3);
assert.equal(bestRingTotal([7], 1), 7);
assert.equal(bestRingTotal([2, 9, 1, 1], 2), 11); // additional test: the best block needs no wrap
console.log('Solution 38: all tests passed');
```

**Approach:** On a ring every start position gives a block, so there are `n` blocks, not `n - k + 1`. Block 0 is built once. Moving the start from `start - 1` to `start` drops the lamp at `start - 1` and takes in the lamp at `start + k - 1`, whose index wraps with `% n` when it passes the end. When `k = n` every block holds all lamps, so every total is the same and the wrap shows up in the arithmetic only.

**Dry run:** `brightness = [5, 1, 1, 1, 5]`, `k = 3`.

| start | enters `[(start + 2) % 5]` | leaves `[start - 1]` | total | best |
|---|---|---|---|---|
| 0 (first block) | | | 7 | 7 |
| 1 | index 3 (1) | index 0 (5) | 3 | 7 |
| 2 | index 4 (5) | index 1 (1) | 7 | 7 |
| 3 | index 0 (5) | index 2 (1) | 11 | 11 |
| 4 | index 1 (1) | index 3 (1) | 11 | 11 |

**Time complexity:** O(n), with `n` the number of lamps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A ring of one lamp with `k = 1` gives that lamp. Negative brightness is allowed because the window never shrinks by a rule. With `k = n` all blocks tie.

**Additional test:** `bestRingTotal([2, 9, 1, 1], 2)` is `11` (also asserted above), the block `2, 9` without wrapping.

### Solution 39: Last K Distinct Tracker

```js
const assert = require('node:assert/strict');

class LastKTracker {
  constructor(k) {
    this.slots = new Array(k).fill(0); // a fixed array used as a circle
    this.size = 0; // how many slots hold real values
    this.next = 0; // the slot to write next (the oldest value once full)
    this.counts = new Map(); // value -> how many times it is in the window
    this.sum = 0;
  }

  add(value) {
    if (this.size === this.slots.length) {
      const old = this.slots[this.next]; // the value about to be overwritten leaves
      this.sum -= old;
      const remaining = this.counts.get(old) - 1;
      if (remaining === 0) {
        this.counts.delete(old); // keep size equal to the number of different values
      } else {
        this.counts.set(old, remaining);
      }
    } else {
      this.size += 1;
    }
    this.slots[this.next] = value;
    this.next = (this.next + 1) % this.slots.length;
    this.sum += value;
    this.counts.set(value, (this.counts.get(value) || 0) + 1);
  }

  distinctCount() {
    return this.counts.size;
  }

  total() {
    return this.sum;
  }
}

const tracker = new LastKTracker(3);
tracker.add(5);
tracker.add(5);
tracker.add(7);
assert.equal(tracker.distinctCount(), 2);
assert.equal(tracker.total(), 17);
tracker.add(8);
assert.equal(tracker.distinctCount(), 3);
assert.equal(tracker.total(), 20);
tracker.add(8);
assert.equal(tracker.distinctCount(), 2);
assert.equal(tracker.total(), 23);

const empty = new LastKTracker(2);
assert.equal(empty.distinctCount(), 0);
assert.equal(empty.total(), 0);

const single = new LastKTracker(1); // additional test: window of one value
single.add(4);
single.add(4);
assert.equal(single.distinctCount(), 1);
assert.equal(single.total(), 4);
console.log('Solution 39: all tests passed');
```

**Approach:** The class is a sliding window that never looks at the whole data: values arrive one by one, so the window must remember its own contents. The array `slots` is a circle: `next` is where the newest value goes, and once the array is full that same slot holds the oldest value, which is exactly the one that must leave. Leaving is handled **before** overwriting, by undoing it in the sum and in the `Map` (deleting the key at 0). Entering then adds the new value to both.

**Dry run:** `k = 3`, adding 5, 5, 7, 8, 8.

| add | slots after | next | counts | sum | distinct |
|---|---|---|---|---|---|
| 5 | 5, 0, 0 | 1 | 5:1 | 5 | 1 |
| 5 | 5, 5, 0 | 2 | 5:2 | 10 | 1 |
| 7 | 5, 5, 7 | 0 | 5:2, 7:1 | 17 | 2 |
| 8 (5 leaves) | 8, 5, 7 | 1 | 5:1, 7:1, 8:1 | 20 | 3 |
| 8 (5 leaves) | 8, 8, 7 | 2 | 7:1, 8:2 | 23 | 2 |

**Time complexity:** O(1) per `add`, `distinctCount` and `total`.

**Space complexity:** O(k) for the slots and the `Map`.

**Edge cases:** Before any `add`, both answers are 0. With fewer than `k` values, nothing leaves. With `k = 1` each new value replaces the previous one.

**Additional test:** a tracker with `k = 1` that receives 4 twice reports 1 distinct value and total 4 (also asserted above).

### Solution 40: Best Distinct Block of Size k

The slow idea first: put every block in a fresh `Set`.

```js
const assert = require('node:assert/strict');

function bestDistinctBlock(numbers, k) {
  let best = 0;
  for (let start = 0; start + k <= numbers.length; start += 1) {
    const kinds = new Set();
    let blockTotal = 0;
    for (let index = start; index < start + k; index += 1) {
      kinds.add(numbers[index]);
      blockTotal += numbers[index];
    }
    if (kinds.size === k) {
      best = Math.max(best, blockTotal);
    }
  }
  return best;
}

assert.equal(bestDistinctBlock([3, 3, 5, 2, 6, 6, 1, 4], 3), 13);
assert.equal(bestDistinctBlock([4, 4, 4], 2), 0);
assert.equal(bestDistinctBlock([1, 2, 3], 3), 6);
assert.equal(bestDistinctBlock([5], 1), 5);
assert.equal(bestDistinctBlock([1, 1, 2, 2], 2), 3); // additional test: only the middle block qualifies
console.log('Solution 40: all tests passed (brute force)');
```

**Approach:** A block has `k` different values exactly when its `Set` has `k` members. For every block we build the set and the total from scratch and keep the best total among the blocks that qualify.

**Dry run:** `[3, 3, 5, 2, 6, 6, 1, 4]`, `k = 3`.

| start | block | set size | total | best |
|---|---|---|---|---|
| 0 | 3, 3, 5 | 2 | not valid | 0 |
| 1 | 3, 5, 2 | 3 | 10 | 10 |
| 2 | 5, 2, 6 | 3 | 13 | 13 |
| 3 | 2, 6, 6 | 2 | not valid | 13 |
| 4 | 6, 6, 1 | 2 | not valid | 13 |
| 5 | 6, 1, 4 | 3 | 11 | 13 |

**Time complexity:** O(n * k), with `n` the number of numbers.

**Space complexity:** O(k) auxiliary.

**Edge cases:** No qualifying block gives 0. `k = 1` always qualifies.

**Additional test:** `bestDistinctBlock([1, 1, 2, 2], 2)` is `3` (also asserted above).

#### Improved approach: slide a `Map` and a sum

```js
const assert = require('node:assert/strict');

function bestDistinctBlock(numbers, k) {
  const counts = new Map();
  let sum = 0;
  let best = 0;

  for (let right = 0; right < numbers.length; right += 1) {
    counts.set(numbers[right], (counts.get(numbers[right]) || 0) + 1);
    sum += numbers[right];

    if (right >= k) {
      const leaving = numbers[right - k];
      sum -= leaving;
      if (counts.get(leaving) === 1) {
        counts.delete(leaving); // size must keep meaning "different values"
      } else {
        counts.set(leaving, counts.get(leaving) - 1);
      }
    }
    if (right >= k - 1 && counts.size === k) {
      best = Math.max(best, sum);
    }
  }
  return best;
}

assert.equal(bestDistinctBlock([3, 3, 5, 2, 6, 6, 1, 4], 3), 13);
assert.equal(bestDistinctBlock([4, 4, 4], 2), 0);
assert.equal(bestDistinctBlock([1, 2, 3], 3), 6);
assert.equal(bestDistinctBlock([5], 1), 5);
assert.equal(bestDistinctBlock([1, 1, 2, 2], 2), 3);
console.log('Solution 40: all tests passed (window)');
```

| right | enters | leaves | counts after (size) | sum | best |
|---|---|---|---|---|---|
| 2 | 5 | none | 3:2, 5:1 (2) | 11 | 0 |
| 3 | 2 | 3 | 3:1, 5:1, 2:1 (3) | 10 | 10 |
| 4 | 6 | 3 | 5:1, 2:1, 6:1 (3) | 13 | 13 |
| 5 | 6 | 5 | 2:1, 6:2 (2) | 14 | 13 |
| 6 | 1 | 2 | 6:2, 1:1 (2) | 13 | 13 |
| 7 | 4 | 6 | 6:1, 1:1, 4:1 (3) | 11 | 13 |

**Trade-offs:** O(n) time, O(k) space. The test `counts.size === k` replaces building a set per block, and works only because zero-count keys are deleted.

### Solution 41: Minimum Window Substring

The slow idea first: from each start, extend until every needed letter is covered.

```js
const assert = require('node:assert/strict');

function makeNeed(letters) {
  const need = new Map();
  for (let index = 0; index < letters.length; index += 1) {
    need.set(letters[index], (need.get(letters[index]) || 0) + 1);
  }
  return need;
}

function minWindow(text, letters) {
  if (letters.length === 0) {
    return '';
  }
  let best = '';
  for (let start = 0; start < text.length; start += 1) {
    const need = makeNeed(letters);
    let missing = letters.length;
    for (let end = start; end < text.length; end += 1) {
      if ((need.get(text[end]) || 0) > 0) {
        missing -= 1;
      }
      need.set(text[end], (need.get(text[end]) || 0) - 1);
      if (missing === 0) {
        if (best === '' || end - start + 1 < best.length) {
          best = text.slice(start, end + 1);
        }
        break; // a longer window from this start cannot be shorter
      }
    }
  }
  return best;
}

assert.equal(minWindow('ADOBECODEBANC', 'ABC'), 'BANC');
assert.equal(minWindow('a', 'aa'), '');
assert.equal(minWindow('XABCAB', 'ABB'), 'BCAB');
assert.equal(minWindow('abc', ''), '');
assert.equal(minWindow('aa', 'aa'), 'aa'); // additional test: the whole text is needed
console.log('Solution 41: all tests passed (brute force)');
```

**Approach:** `need` says how many more of each letter a window still requires (below 0 means a surplus), and `missing` counts the letters still lacking in total. For each start we extend `end` until `missing` is 0, which is the shortest covering window for that start, and keep the shortest over all starts. Counting letters with repeats means `'ABB'` has length 3 and needs two `B`s.

**Dry run:** `text = 'XABCAB'`, `letters = 'ABB'` (the brute force only looks at starts 0 to 2 before the best is 4).

| start | end where `missing` reaches 0 | window | best |
|---|---|---|---|
| 0 | 5 | `XABCAB` (6) | `XABCAB` |
| 1 | 5 | `ABCAB` (5) | `ABCAB` |
| 2 | 5 | `BCAB` (4) | `BCAB` |
| 3 to 5 | none (not enough letters) | | `BCAB` |

**Time complexity:** O(n² + m), with `n` the text length and `m` the length of `letters`.

**Space complexity:** O(d) auxiliary, `d` the number of different letters in `letters`.

**Edge cases:** Empty `letters` gives `''`. A letter missing from the text gives `''`. A tie keeps the leftmost window because of the strict `<`.

**Additional test:** `minWindow('aa', 'aa')` is `'aa'` (also asserted above).

#### Improved approach: one window, expand then shrink

```js
const assert = require('node:assert/strict');

function makeNeed(letters) {
  const need = new Map();
  for (let index = 0; index < letters.length; index += 1) {
    need.set(letters[index], (need.get(letters[index]) || 0) + 1);
  }
  return need;
}

function minWindow(text, letters) {
  if (letters.length === 0) {
    return '';
  }
  const need = makeNeed(letters);
  let missing = letters.length;
  let left = 0;
  let bestStart = -1;
  let bestLength = Infinity;

  for (let right = 0; right < text.length; right += 1) {
    const entering = text[right];
    if ((need.get(entering) || 0) > 0) {
      missing -= 1;
    }
    need.set(entering, (need.get(entering) || 0) - 1);

    while (missing === 0) { // the window covers everything: record it, then shrink
      if (right - left + 1 < bestLength) {
        bestLength = right - left + 1;
        bestStart = left;
      }
      const leaving = text[left];
      need.set(leaving, need.get(leaving) + 1);
      if (need.get(leaving) > 0) {
        missing += 1;
      }
      left += 1;
    }
  }
  return bestStart === -1 ? '' : text.slice(bestStart, bestStart + bestLength);
}

assert.equal(minWindow('ADOBECODEBANC', 'ABC'), 'BANC');
assert.equal(minWindow('a', 'aa'), '');
assert.equal(minWindow('XABCAB', 'ABB'), 'BCAB');
assert.equal(minWindow('abc', ''), '');
assert.equal(minWindow('aa', 'aa'), 'aa');
console.log('Solution 41: all tests passed (window)');
```

Dry run on `'ADOBECODEBANC'` with `'ABC'`:

| right | what happens | missing after | best |
|---|---|---|---|
| 0 to 4 | `A`, `D`, `O`, `B`, `E` enter; `A` and `B` were needed | 1 | none |
| 5 (`C`) | covers everything: record `ADOBEC` (6); drop `A`, so `A` is lacking again | 1 | 6 |
| 6 to 9 | `O`, `D`, `E`, `B` enter, none needed | 1 | 6 |
| 10 (`A`) | covers again: record 10, 9, 8, 7, 6 as `D`, `O`, `B`, `E`, `C` drop; dropping `C` makes it lacking | 1 | 6 |
| 11 (`N`) | not needed | 1 | 6 |
| 12 (`C`) | covers: windows of 7, 6, 5, 4 as `O`, `D`, `E`, `B` drop; `BANC` is the best, then dropping `B` makes it lacking | 1 | 4 (`BANC`) |

**Trade-offs:** O(n + m) time and O(d) space against O(n²). Each character enters once and leaves at most once. Recording happens **inside** the `while`, because the window is valid only while `missing` is 0.

### Solution 42: Longest Run After K Changes

The slow idea first: from each start, grow the stretch and track the most common letter.

```js
const assert = require('node:assert/strict');

function longestAfterChanges(text, k) {
  let best = 0;
  for (let start = 0; start < text.length; start += 1) {
    const counts = new Map();
    let largest = 0;
    for (let end = start; end < text.length; end += 1) {
      const letterCount = (counts.get(text[end]) || 0) + 1;
      counts.set(text[end], letterCount);
      largest = Math.max(largest, letterCount);
      if (end - start + 1 - largest > k) {
        break; // more changes than allowed, and a longer stretch only needs more
      }
      best = Math.max(best, end - start + 1);
    }
  }
  return best;
}

assert.equal(longestAfterChanges('AABABBA', 1), 4);
assert.equal(longestAfterChanges('ABAB', 2), 4);
assert.equal(longestAfterChanges('ABC', 0), 1);
assert.equal(longestAfterChanges('', 3), 0);
assert.equal(longestAfterChanges('AAAA', 0), 4); // additional test: nothing to change
console.log('Solution 42: all tests passed (brute force)');
```

**Approach:** A stretch becomes one repeated letter with the fewest changes by keeping its **most common** letter, so it needs `size - largest` changes. For each start we extend while that number stays within `k`. The number never decreases when a letter is added (size grows by 1, `largest` by at most 1), so the `break` is safe.

**Dry run:** `'AABABBA'`, `k = 1`, start 0.

| end | letter | counts | size | largest | changes | best |
|---|---|---|---|---|---|---|
| 0 | A | A:1 | 1 | 1 | 0 | 1 |
| 1 | A | A:2 | 2 | 2 | 0 | 2 |
| 2 | B | A:2, B:1 | 3 | 2 | 1 | 3 |
| 3 | A | A:3, B:1 | 4 | 3 | 1 | 4 |
| 4 | B | A:3, B:2 | 5 | 3 | 2, break | 4 |

**Time complexity:** O(n²) in the worst case, with `n` the text length.

**Space complexity:** O(m) auxiliary, `m` the number of letters.

**Edge cases:** Empty text gives 0. `k = 0` gives the longest existing run of one letter.

**Additional test:** `longestAfterChanges('AAAA', 0)` is `4` (also asserted above).

#### Improved approach: a window with a frequency map

```js
const assert = require('node:assert/strict');

function largestCount(counts) {
  let largest = 0;
  for (const count of counts.values()) {
    if (count > largest) {
      largest = count;
    }
  }
  return largest;
}

function longestAfterChanges(text, k) {
  const counts = new Map();
  let left = 0;
  let best = 0;
  for (let right = 0; right < text.length; right += 1) {
    counts.set(text[right], (counts.get(text[right]) || 0) + 1);
    // the window is valid while the letters that are not the most common fit in k changes
    while (right - left + 1 - largestCount(counts) > k) {
      counts.set(text[left], counts.get(text[left]) - 1);
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(longestAfterChanges('AABABBA', 1), 4);
assert.equal(longestAfterChanges('ABAB', 2), 4);
assert.equal(longestAfterChanges('ABC', 0), 1);
assert.equal(longestAfterChanges('', 3), 0);
assert.equal(longestAfterChanges('AAAA', 0), 4);
console.log('Solution 42: all tests passed (window)');
```

| right | letter | counts after shrinking | left | size | largest | best |
|---|---|---|---|---|---|---|
| 0 | A | A:1 | 0 | 1 | 1 | 1 |
| 1 | A | A:2 | 0 | 2 | 2 | 2 |
| 2 | B | A:2, B:1 | 0 | 3 | 2 | 3 |
| 3 | A | A:3, B:1 | 0 | 4 | 3 | 4 |
| 4 | B | A:1, B:2 (two drops) | 2 | 3 | 2 | 4 |
| 5 | B | A:1, B:3 | 2 | 4 | 3 | 4 |
| 6 | A | A:1, B:2 (two drops: `B`, then `A`) | 4 | 3 | 2 | 4 |

**Trade-offs:** O(n * m) time (the largest count scans at most `m` letters, 26 for capitals) and O(m) space, against O(n²). Counts that reach 0 stay in the `Map`, which is harmless here because only the largest value is read, never `size`.

### Solution 43: Most Equal Items After k Increments

The slow idea first: pick each sorted item as the target and walk down while the budget lasts.

```js
const assert = require('node:assert/strict');

function mostEqualAfterIncrements(numbers, k) {
  const sorted = [...numbers].sort((a, b) => a - b); // a copy: the input stays unchanged
  let best = 0;
  for (let target = 0; target < sorted.length; target += 1) {
    let spent = 0;
    let count = 1; // the target item itself
    for (let index = target - 1; index >= 0; index -= 1) {
      spent += sorted[target] - sorted[index];
      if (spent > k) {
        break;
      }
      count += 1;
    }
    best = Math.max(best, count);
  }
  return best;
}

assert.equal(mostEqualAfterIncrements([1, 2, 4], 5), 3);
assert.equal(mostEqualAfterIncrements([1, 4, 8, 13], 5), 2);
assert.equal(mostEqualAfterIncrements([3, 9, 6], 2), 1);
assert.equal(mostEqualAfterIncrements([], 5), 0);
assert.equal(mostEqualAfterIncrements([7, 7, 7], 0), 3); // additional test: already equal
const original = [9, 1];
mostEqualAfterIncrements(original, 100);
assert.deepEqual(original, [9, 1]);
console.log('Solution 43: all tests passed (brute force)');
```

**Approach:** The items that end up equal should be as close in value as possible, so after sorting they form a block of neighbours, and the cheapest common value is the block's **largest** item (you only ever raise). For each possible largest item (`target`) we walk to smaller items and add `sorted[target] - sorted[index]` to the cost until the budget `k` runs out.

**Dry run:** `[1, 4, 8, 13]`, `k = 5`.

| target (value) | items added while spent is at most 5 | spent | count |
|---|---|---|---|
| 0 (1) | none | 0 | 1 |
| 1 (4) | 1 costs 3 | 3 | 2 |
| 2 (8) | 4 costs 4, then 1 costs 7 more: 11, stop | 4 | 2 |
| 3 (13) | 8 costs 5, then 4 costs 9 more: 14, stop | 5 | 2 |

The best is 2.

**Time complexity:** O(n log n + n²) in the worst case, with `n` the number of items.

**Space complexity:** O(n) for the sorted copy.

**Edge cases:** An empty list gives 0. `k = 0` gives the largest number of equal values already in the list.

**Additional test:** `mostEqualAfterIncrements([7, 7, 7], 0)` is `3` (also asserted above).

#### Improved approach: a window with a cost formula

```js
const assert = require('node:assert/strict');

function mostEqualAfterIncrements(numbers, k) {
  const sorted = [...numbers].sort((a, b) => a - b);
  let left = 0;
  let windowSum = 0;
  let best = 0;
  for (let right = 0; right < sorted.length; right += 1) {
    windowSum += sorted[right];
    // cost to raise every item in the window to sorted[right]
    while (sorted[right] * (right - left + 1) - windowSum > k) {
      windowSum -= sorted[left];
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(mostEqualAfterIncrements([1, 2, 4], 5), 3);
assert.equal(mostEqualAfterIncrements([1, 4, 8, 13], 5), 2);
assert.equal(mostEqualAfterIncrements([3, 9, 6], 2), 1);
assert.equal(mostEqualAfterIncrements([], 5), 0);
assert.equal(mostEqualAfterIncrements([7, 7, 7], 0), 3);
console.log('Solution 43: all tests passed (window)');
```

| right | value | windowSum | size | cost `value * size - sum` | left after | best |
|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| 1 | 4 | 5 | 2 | 3 | 0 | 2 |
| 2 | 8 | 13, then 12 after dropping 1 | 3, then 2 | 11, then 4 | 1 | 2 |
| 3 | 13 | 25, then 21 after dropping 4 | 3, then 2 | 14, then 5 | 2 | 2 |

**Trade-offs:** O(n log n) time (the sort dominates; the window is O(n)) and O(n) space. The window is valid here because the cost grows when `right` moves (a larger target, more items) and shrinks when `left` moves, so the shrinking rule is safe. Sorting is allowed because the original order does not matter for this question.

### Solution 44: Exactly K Kinds

The slow idea first: check every stretch with a `Set`.

```js
const assert = require('node:assert/strict');

function countExactlyKKinds(items, k) {
  let count = 0;
  for (let start = 0; start < items.length; start += 1) {
    const kinds = new Set();
    for (let end = start; end < items.length; end += 1) {
      kinds.add(items[end]);
      if (kinds.size === k) {
        count += 1;
      } else if (kinds.size > k) {
        break; // more kinds only appear as the stretch grows
      }
    }
  }
  return count;
}

assert.equal(countExactlyKKinds([1, 2, 1, 2, 3], 2), 7);
assert.equal(countExactlyKKinds([1, 2, 1, 3, 4], 3), 3);
assert.equal(countExactlyKKinds([5, 5], 2), 0);
assert.equal(countExactlyKKinds([], 1), 0);
assert.equal(countExactlyKKinds([5, 5, 5], 1), 6); // additional test: one kind everywhere
console.log('Solution 44: all tests passed (brute force)');
```

**Approach:** For each start, grow the stretch and add each item to a `Set`. A stretch counts when the set has exactly `k` members, and growth stops when it has more.

**Dry run:** `[1, 2, 1, 2, 3]`, `k = 2`.

| start | stretches counted | reason | total |
|---|---|---|---|
| 0 | `[1,2]`, `[1,2,1]`, `[1,2,1,2]` | set size 2 each time; `[1,2,1,2,3]` has 3, break | 3 |
| 1 | `[2,1]`, `[2,1,2]` | then 3 kinds, break | 5 |
| 2 | `[1,2]` | then 3 kinds, break | 6 |
| 3 | `[2,3]` | | 7 |
| 4 | none | `[3]` has 1 kind | 7 |

**Time complexity:** O(n²) in the worst case, with `n` the number of items.

**Space complexity:** O(k) auxiliary.

**Edge cases:** Empty input gives 0. Fewer than `k` different values gives 0.

**Additional test:** `countExactlyKKinds([5, 5, 5], 1)` is `6` (also asserted above).

#### Improved approach: at most `k` minus at most `k - 1`

```js
const assert = require('node:assert/strict');

function countAtMost(items, k) {
  const counts = new Map();
  let left = 0;
  let total = 0;
  for (let right = 0; right < items.length; right += 1) {
    counts.set(items[right], (counts.get(items[right]) || 0) + 1);
    while (counts.size > k) {
      counts.set(items[left], counts.get(items[left]) - 1);
      if (counts.get(items[left]) === 0) {
        counts.delete(items[left]);
      }
      left += 1;
    }
    total += right - left + 1;
  }
  return total;
}

function countExactlyKKinds(items, k) {
  // stretches with at most k kinds, without those that have at most k - 1
  return countAtMost(items, k) - countAtMost(items, k - 1);
}

assert.equal(countExactlyKKinds([1, 2, 1, 2, 3], 2), 7);
assert.equal(countExactlyKKinds([1, 2, 1, 3, 4], 3), 3);
assert.equal(countExactlyKKinds([5, 5], 2), 0);
assert.equal(countExactlyKKinds([], 1), 0);
assert.equal(countExactlyKKinds([5, 5, 5], 1), 6);
console.log('Solution 44: all tests passed (at most minus at most)');
```

| call | window results by `right` (stretches added) | total |
|---|---|---|
| `countAtMost(items, 2)` | 1, 2, 3, 4, 2 (the window shrinks to `[2, 3]` at the end) | 12 |
| `countAtMost(items, 1)` | 1, 1, 1, 1, 1 (neighbours always differ, so only single items) | 5 |
| difference | `12 - 5` | 7 |

**Trade-offs:** O(n) time and O(k) space, against O(n²). A window cannot be shrunk to "exactly `k`" because that condition is not monotone: a window with too few kinds becomes valid after growing and invalid after growing more. "At most" is monotone, and the difference of two monotone counts gives the exact one. With `k = 1`, `countAtMost(items, 0)` is 0, so the difference is `countAtMost(items, 1)`.

### Solution 45: Binary Stretches With a Given Total

The slow idea first: run a sum from every start.

```js
const assert = require('node:assert/strict');

function countBinaryStretches(bits, goal) {
  let count = 0;
  for (let start = 0; start < bits.length; start += 1) {
    let total = 0;
    for (let end = start; end < bits.length; end += 1) {
      total += bits[end];
      if (total === goal) {
        count += 1;
      } else if (total > goal) {
        break; // ones only get added, so the total never comes back down
      }
    }
  }
  return count;
}

assert.equal(countBinaryStretches([1, 0, 1, 0, 1], 2), 4);
assert.equal(countBinaryStretches([0, 0, 0, 0, 0], 0), 15);
assert.equal(countBinaryStretches([1, 1], 3), 0);
assert.equal(countBinaryStretches([], 0), 0);
assert.equal(countBinaryStretches([0, 1, 0], 1), 4); // additional test: zeros on both sides
console.log('Solution 45: all tests passed (brute force)');
```

**Approach:** For each start, walk right keeping a running total; count each end where the total equals `goal`, and stop when the total passes `goal`.

**Dry run:** `[1, 0, 1, 0, 1]`, `goal = 2`.

| start | totals as end grows | counted | total |
|---|---|---|---|
| 0 | 1, 1, 2, 2, 3 | ends 2 and 3 | 2 |
| 1 | 0, 1, 1, 2 | end 4 | 3 |
| 2 | 1, 1, 2 | end 4 | 4 |
| 3 | 0, 1 | none | 4 |
| 4 | 1 | none | 4 |

**Time complexity:** O(n²) in the worst case, with `n` the number of readings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty input gives 0. A goal above the number of ones gives 0.

**Additional test:** `countBinaryStretches([0, 1, 0], 1)` is `4` (also asserted above): `[1]`, `[0,1]`, `[1,0]` and `[0,1,0]`.

#### Improved approach: at most `goal` minus at most `goal - 1`

```js
const assert = require('node:assert/strict');

function countAtMostOnes(bits, limit) {
  if (limit < 0) {
    return 0; // no stretch has a negative number of ones
  }
  let left = 0;
  let total = 0;
  let count = 0;
  for (let right = 0; right < bits.length; right += 1) {
    total += bits[right];
    while (total > limit) {
      total -= bits[left];
      left += 1;
    }
    count += right - left + 1;
  }
  return count;
}

function countBinaryStretches(bits, goal) {
  return countAtMostOnes(bits, goal) - countAtMostOnes(bits, goal - 1);
}

assert.equal(countBinaryStretches([1, 0, 1, 0, 1], 2), 4);
assert.equal(countBinaryStretches([0, 0, 0, 0, 0], 0), 15);
assert.equal(countBinaryStretches([1, 1], 3), 0);
assert.equal(countBinaryStretches([], 0), 0);
assert.equal(countBinaryStretches([0, 1, 0], 1), 4);
console.log('Solution 45: all tests passed (at most minus at most)');
```

| `right` | at most 2: window `[left, right]` | added | at most 1: window | added |
|---|---|---|---|---|
| 0 | 0..0 | 1 | 0..0 | 1 |
| 1 | 0..1 | 2 | 0..1 | 2 |
| 2 | 0..2 | 3 | 1..2 (drop the first `1`) | 2 |
| 3 | 0..3 | 4 | 1..3 | 3 |
| 4 | 1..4 (drop the first `1`) | 4 | 3..4 (drop `0` and `1`) | 2 |
| total | | 14 | | 10 |

The answer is `14 - 10 = 4`.

**Trade-offs:** O(n) time and O(1) space. The guard `limit < 0` matters for `goal = 0`: without it the `while` would remove every item and then read past the end of the array. The same trick as Problem 44, but the state is a number, not a `Map`.

### Solution 46: Score Below the Limit

The slow idea first: from every start, extend the run while its score stays below the limit.

```js
const assert = require('node:assert/strict');

function countScoresBelow(numbers, limit) {
  let count = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      sum += numbers[end];
      if (sum * (end - start + 1) >= limit) {
        break; // a longer run has a larger sum and a larger length
      }
      count += 1;
    }
  }
  return count;
}

assert.equal(countScoresBelow([2, 1, 4, 3, 5], 10), 6);
assert.equal(countScoresBelow([1, 1, 1], 5), 5);
assert.equal(countScoresBelow([7], 7), 0);
assert.equal(countScoresBelow([], 10), 0);
assert.equal(countScoresBelow([1, 1, 1, 1], 100), 10); // additional test: every run qualifies
console.log('Solution 46: all tests passed (brute force)');
```

**Approach:** For each start we grow the run, keeping its sum, and count it while `sum * length` is below the limit. Both the sum and the length rise when a positive number is added, so the first run that reaches the limit ends the walk for this start.

**Dry run:** `[2, 1, 4, 3, 5]`, `limit = 10`.

| start | scores as end grows | counted | total |
|---|---|---|---|
| 0 | 2, 6, 21 (stop) | 2 | 2 |
| 1 | 1, 10 (stop) | 1 | 3 |
| 2 | 4, 14 (stop) | 1 | 4 |
| 3 | 3, 16 (stop) | 1 | 5 |
| 4 | 5 | 1 | 6 |

**Time complexity:** O(n²) in the worst case, with `n` the number of numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit of 1 or less gives 0 (the smallest score is 1). Empty input gives 0.

**Additional test:** `countScoresBelow([1, 1, 1, 1], 100)` is `10` (also asserted above): all `4 * 5 / 2` runs qualify.

#### Improved approach: shrink while the score is too high

```js
const assert = require('node:assert/strict');

function countScoresBelow(numbers, limit) {
  if (limit <= 1) {
    return 0; // the smallest possible score is 1 * 1, which is not below 1
  }
  let left = 0;
  let windowSum = 0; // state: the total of the window; the length comes from the indexes
  let count = 0;
  for (let right = 0; right < numbers.length; right += 1) {
    windowSum += numbers[right];
    while (windowSum * (right - left + 1) >= limit) {
      windowSum -= numbers[left];
      left += 1;
    }
    count += right - left + 1; // every start from left to right gives a lower score
  }
  return count;
}

assert.equal(countScoresBelow([2, 1, 4, 3, 5], 10), 6);
assert.equal(countScoresBelow([1, 1, 1], 5), 5);
assert.equal(countScoresBelow([7], 7), 0);
assert.equal(countScoresBelow([], 10), 0);
assert.equal(countScoresBelow([1, 1, 1, 1], 100), 10);
console.log('Solution 46: all tests passed (window)');
```

| right | windowSum before shrinking | score | shrinking | left | added | count |
|---|---|---|---|---|---|---|
| 0 | 2 | 2 | none | 0 | 1 | 1 |
| 1 | 3 | 6 | none | 0 | 2 | 3 |
| 2 | 7 | 21 | drop 2 (sum 5, score 10), drop 1 (sum 4, score 4) | 2 | 1 | 4 |
| 3 | 7 | 14 | drop 4 (sum 3, score 3) | 3 | 1 | 5 |
| 4 | 8 | 16 | drop 3 (sum 5, score 5) | 4 | 1 | 6 |

**Trade-offs:** O(n) time and O(1) space. The score is not stored: only the sum is, and the length comes from `right - left + 1`, so there is nothing extra to undo. The guard `limit <= 1` stops the `while` from running past the end when even an empty window (score 0) would be `>= limit`.

### Solution 47: Shrink the Ends to Zero

```js
const assert = require('node:assert/strict');

function fewestRemovals(numbers, x) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    total += numbers[index];
  }
  const target = total - x; // what the untouched middle block must add up to
  if (target < 0) {
    return -1;
  }

  let left = 0;
  let windowSum = 0;
  let longestMiddle = -1; // -1 means no middle block works
  for (let right = 0; right < numbers.length; right += 1) {
    windowSum += numbers[right];
    while (windowSum > target) {
      windowSum -= numbers[left];
      left += 1;
    }
    if (windowSum === target) {
      longestMiddle = Math.max(longestMiddle, right - left + 1);
    }
  }
  if (longestMiddle === -1) {
    return -1;
  }
  return numbers.length - longestMiddle;
}

assert.equal(fewestRemovals([1, 1, 4, 2, 3], 5), 2);
assert.equal(fewestRemovals([5, 6, 7, 8, 9], 4), -1);
assert.equal(fewestRemovals([3, 2, 20, 1, 1, 3], 10), 5);
assert.equal(fewestRemovals([], 3), -1);
assert.equal(fewestRemovals([2, 3], 5), 2); // additional test: remove everything, an empty middle
console.log('Solution 47: all tests passed');
```

**Approach:** Removing from the ends leaves a block of neighbours in the middle. The removed numbers total `x`, so the kept block totals `sum - x`. Fewer removals means a longer kept block, so the task is the exact-total window of Problem 34, followed by `n - longestMiddle`. A target below 0 means `x` is more than everything. A target of exactly 0 means everything is removed: the window shrinks to empty with total 0, giving a middle of length 0 and `n` removals. The numbers are positive, so shrinking while the sum is above the target is safe.

**Dry run:** `numbers = [1, 1, 4, 2, 3]`, `x = 5`, so `target = 11 - 5 = 6`.

| right | windowSum after shrinking | left | equals 6? | longestMiddle |
|---|---|---|---|---|
| 0 | 1 | 0 | no | -1 |
| 1 | 2 | 0 | no | -1 |
| 2 | 6 | 0 | yes, length 3 | 3 |
| 3 | 8, drop 1 (7), drop 1 (6) | 2 | yes, length 2 | 3 |
| 4 | 9, drop 4 (5) | 3 | no | 3 |

The answer is `5 - 3 = 2`.

**Time complexity:** O(n), with `n` the number of numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `x` larger than the total gives `-1`. `x` equal to the total removes everything. No matching middle gives `-1`. An empty pile gives `-1` because `x` is at least 1.

**Additional test:** `fewestRemovals([2, 3], 5)` is `2` (also asserted above).

### Solution 48: Smallest Window With Every Letter

The slow idea first: from each start, grow until every kind has appeared.

```js
const assert = require('node:assert/strict');

function shortestWithAllLetters(text) {
  const kinds = new Set(text).size; // how many different letters the whole text has
  let shortest = 0;
  for (let start = 0; start < text.length; start += 1) {
    const seen = new Set();
    for (let end = start; end < text.length; end += 1) {
      seen.add(text[end]);
      if (seen.size === kinds) {
        const length = end - start + 1;
        if (shortest === 0 || length < shortest) {
          shortest = length;
        }
        break;
      }
    }
  }
  return shortest;
}

assert.equal(shortestWithAllLetters('aabcbcdbca'), 4);
assert.equal(shortestWithAllLetters('aaaa'), 1);
assert.equal(shortestWithAllLetters('abbcab'), 3);
assert.equal(shortestWithAllLetters(''), 0);
assert.equal(shortestWithAllLetters('abcd'), 4); // additional test: the whole text is needed
console.log('Solution 48: all tests passed (brute force)');
```

**Approach:** `new Set(text).size` counts the different letters. For each start we add letters to a fresh `Set` until it has as many members as the text has kinds, and the walk length is the shortest window for that start.

**Dry run:** `'abbcab'`, `kinds = 3`.

| start | letters added | window when `seen.size` reaches 3 | shortest |
|---|---|---|---|
| 0 | a, b, b, c | `abbc` (4) | 4 |
| 1 | b, b, c, a | `bbca` (4) | 4 |
| 2 | b, c, a | `bca` (3) | 3 |
| 3 | c, a, b | `cab` (3) | 3 |
| 4, 5 | | not enough letters | 3 |

**Time complexity:** O(n²) in the worst case, with `n` the text length.

**Space complexity:** O(m) auxiliary, `m` the number of different letters.

**Edge cases:** Empty text gives 0. One letter gives 1.

**Additional test:** `shortestWithAllLetters('abcd')` is `4` (also asserted above).

#### Improved approach: expand, then shrink while the window is complete

```js
const assert = require('node:assert/strict');

function shortestWithAllLetters(text) {
  const kinds = new Set(text).size;
  const counts = new Map();
  let left = 0;
  let shortest = 0;

  for (let right = 0; right < text.length; right += 1) {
    counts.set(text[right], (counts.get(text[right]) || 0) + 1);
    while (counts.size === kinds) { // the window holds every kind: record, then shrink
      const length = right - left + 1;
      if (shortest === 0 || length < shortest) {
        shortest = length;
      }
      counts.set(text[left], counts.get(text[left]) - 1);
      if (counts.get(text[left]) === 0) {
        counts.delete(text[left]);
      }
      left += 1;
    }
  }
  return shortest;
}

assert.equal(shortestWithAllLetters('aabcbcdbca'), 4);
assert.equal(shortestWithAllLetters('aaaa'), 1);
assert.equal(shortestWithAllLetters('abbcab'), 3);
assert.equal(shortestWithAllLetters(''), 0);
assert.equal(shortestWithAllLetters('abcd'), 4);
console.log('Solution 48: all tests passed (window)');
```

| right | letter | recorded while complete (window length, then the letter that leaves) | left after | shortest |
|---|---|---|---|---|
| 0 to 2 | a, b, b | none | 0 | 0 |
| 3 | c | 4 (`abbc`, `a` leaves, now incomplete) | 1 | 4 |
| 4 | a | 4 (`bbca`, `b` leaves), 3 (`bca`, `b` leaves, incomplete) | 3 | 3 |
| 5 | b | 3 (`cab`, `c` leaves, incomplete) | 4 | 3 |

**Trade-offs:** O(n) time and O(m) space against O(n²). Unlike Problem 41, there is no `letters` argument: the required set comes from the text itself, and `counts.size === kinds` stands in for "nothing missing". It works only because zero-count keys are deleted.

### Solution 49: Two Windows That Do Not Touch

The slow idea first: compute every block total, then try every pair of blocks.

```js
const assert = require('node:assert/strict');

function bestTwoBlocks(numbers, k) {
  if (2 * k > numbers.length) {
    return null;
  }
  const totals = [];
  for (let start = 0; start + k <= numbers.length; start += 1) {
    let total = 0;
    for (let index = start; index < start + k; index += 1) {
      total += numbers[index];
    }
    totals.push(total);
  }

  let best = -Infinity;
  for (let first = 0; first < totals.length; first += 1) {
    for (let second = first + k; second < totals.length; second += 1) {
      best = Math.max(best, totals[first] + totals[second]);
    }
  }
  return best;
}

assert.equal(bestTwoBlocks([1, 2, 1, 2, 6, 7, 5, 1], 2), 20);
assert.equal(bestTwoBlocks([5, 5, 5], 2), null);
assert.equal(bestTwoBlocks([-1, -2, -3, -4], 2), -10);
assert.equal(bestTwoBlocks([], 1), null);
assert.equal(bestTwoBlocks([4, 4], 1), 8); // additional test: two blocks of one
console.log('Solution 49: all tests passed (brute force)');
```

**Approach:** There are `n - k + 1` blocks. Blocks starting at `first` and `second` do not overlap when `second >= first + k`, so every such pair is tried. When `2 * k > n` no two blocks fit.

**Dry run:** `[1, 2, 1, 2, 6, 7, 5, 1]`, `k = 2`, with block totals `[3, 3, 3, 8, 13, 12, 6]` (start 0 to 6).

| first | best partner `second >= first + 2` | pair total | best so far |
|---|---|---|---|
| 0 | start 4 (13) | 3 + 13 = 16 | 16 |
| 1 | start 4 (13) | 16 | 16 |
| 2 | start 4 (13) | 16 | 16 |
| 3 | start 5 (12) | 8 + 12 = 20 | 20 |
| 4 | start 6 (6) | 13 + 6 = 19 | 20 |

**Time complexity:** O(n * k + n²), with `n` the number of numbers.

**Space complexity:** O(n) for the block totals.

**Edge cases:** Too few numbers gives `null`. Negative numbers work because the blocks have fixed size.

**Additional test:** `bestTwoBlocks([4, 4], 1)` is `8` (also asserted above).

#### Improved approach: a best-so-far array

```js
const assert = require('node:assert/strict');

function bestTwoBlocks(numbers, k) {
  if (2 * k > numbers.length) {
    return null;
  }
  // totals[i] is the total of the block that starts at i, built by sliding
  const totals = [];
  let windowTotal = 0;
  for (let index = 0; index < k; index += 1) {
    windowTotal += numbers[index];
  }
  totals.push(windowTotal);
  for (let right = k; right < numbers.length; right += 1) {
    windowTotal += numbers[right];
    windowTotal -= numbers[right - k];
    totals.push(windowTotal);
  }

  // bestBefore[i] is the largest block total among blocks that start at i or earlier
  const bestBefore = [];
  let bestSoFar = -Infinity;
  for (let start = 0; start < totals.length; start += 1) {
    bestSoFar = Math.max(bestSoFar, totals[start]);
    bestBefore.push(bestSoFar);
  }

  let best = -Infinity;
  for (let second = k; second < totals.length; second += 1) {
    // the first block must start at second - k or earlier, so it cannot overlap
    best = Math.max(best, totals[second] + bestBefore[second - k]);
  }
  return best;
}

assert.equal(bestTwoBlocks([1, 2, 1, 2, 6, 7, 5, 1], 2), 20);
assert.equal(bestTwoBlocks([5, 5, 5], 2), null);
assert.equal(bestTwoBlocks([-1, -2, -3, -4], 2), -10);
assert.equal(bestTwoBlocks([], 1), null);
assert.equal(bestTwoBlocks([4, 4], 1), 8);
console.log('Solution 49: all tests passed (best-so-far array)');
```

| start `i` | `totals[i]` | `bestBefore[i]` | second block at `i` pairs with `bestBefore[i - 2]` | candidate |
|---|---|---|---|---|
| 0 | 3 | 3 | | |
| 1 | 3 | 3 | | |
| 2 | 3 | 3 | 3 | 6 |
| 3 | 8 | 8 | 3 | 11 |
| 4 | 13 | 13 | 3 | 16 |
| 5 | 12 | 13 | 8 | 20 |
| 6 | 6 | 13 | 13 | 19 |

The best candidate is 20.

**Trade-offs:** O(n) time and O(n) extra space (two arrays of block totals) against O(n²) time. This is the "prefix best" idea: a running maximum answers "the best choice among everything allowed so far" in O(1) per position.

### Solution 50: Allow One Duplicate

```js
const assert = require('node:assert/strict');

function longestWithOneRepeat(text) {
  const counts = new Map(); // letter -> copies inside the window
  let extra = 0; // state: characters beyond the first copy of each letter
  let left = 0;
  let best = 0;

  for (let right = 0; right < text.length; right += 1) {
    const entering = text[right];
    const before = counts.get(entering) || 0;
    if (before >= 1) {
      extra += 1; // this copy is an extra one
    }
    counts.set(entering, before + 1);

    while (extra > 1) {
      const leaving = text[left];
      counts.set(leaving, counts.get(leaving) - 1);
      if (counts.get(leaving) >= 1) {
        extra -= 1; // a copy is still inside, so an extra copy has left
      }
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}

assert.equal(longestWithOneRepeat('abcabc'), 4);
assert.equal(longestWithOneRepeat('aaaa'), 2);
assert.equal(longestWithOneRepeat('aabb'), 3);
assert.equal(longestWithOneRepeat(''), 0);
assert.equal(longestWithOneRepeat('abcd'), 4); // additional test: no repeats at all
console.log('Solution 50: all tests passed');
```

**Approach:** The state is a count of "extra" copies. A letter entering for the second, third, ... time adds 1. A letter leaving **while another copy of it remains** removes an extra copy, so it lowers `extra` by 1; a letter leaving for the last time was never extra, so `extra` stays. Entering and leaving mirror each other: both look at whether the count is at least 1 on the side where a copy remains. The window is valid while `extra <= 1`, which allows exactly the nearly unique stretches. Counts that reach 0 may stay in the `Map`, because the rule never reads `size`.

**Dry run:** `'abcabc'`.

| right | letter | extra after entering | shrinking | extra after | left | size | best |
|---|---|---|---|---|---|---|---|
| 0 | a | 0 | none | 0 | 0 | 1 | 1 |
| 1 | b | 0 | none | 0 | 0 | 2 | 2 |
| 2 | c | 0 | none | 0 | 0 | 3 | 3 |
| 3 | a | 1 | none | 1 | 0 | 4 | 4 |
| 4 | b | 2 | `a` leaves, another `a` remains: extra 1 | 1 | 1 | 4 | 4 |
| 5 | c | 2 | `b` leaves, another `b` remains: extra 1 | 1 | 2 | 4 | 4 |

**Time complexity:** O(n), with `n` the text length.

**Space complexity:** O(m) auxiliary, `m` the number of different characters.

**Edge cases:** Empty text gives 0. All letters different gives the whole length. One repeated letter allows two copies (`'aaaa'` gives 2).

**Additional test:** `longestWithOneRepeat('abcd')` is `4` (also asserted above).
