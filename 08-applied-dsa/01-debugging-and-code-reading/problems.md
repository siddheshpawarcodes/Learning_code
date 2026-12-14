# Debugging and Reading Unfamiliar Code: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 8** · **Level 3**
> **Prerequisites:** [Monotonic Stacks and Queues (Introduction)](../../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Reproduce a bug, shrink the input to the smallest failing case and trace it in a table.
- Name the family of a bug from its symptom: off-by-one, wrong loop bound, wrong initial value, mutation of input, missing base case, wrong comparator, shadowed variable, coercion, early return, missed edge case, stale state.
- Find and fix bugs in code for arrays, stacks, queues, linked lists, trees, heaps, graphs, binary search, two pointers, sliding window, prefix sums, intervals, backtracking, memoization and monotonic stacks.
- Predict what unfamiliar code prints or returns by tracing, then rewrite it clearly.
- Locate the faulty stage of a multi-step pipeline.

## The concept in brief

Every problem gives a **specification** and **starter code** that is wrong, or hard to read. Your job is the debugging loop from the lesson: reproduce, shrink, trace, find the first wrong row, fix one cause, re-test. The examples show the correct answer and, usually, what the buggy starter returns, so you can reproduce the symptom without guessing.

## Syntax and important rules

There is no new syntax. Rules for this file:

1. **Predict first.** Work out the example by hand, then run the starter code and compare.
2. **Keep the function name and parameters** of the starter code. Fix the cause, not the symptom: no special cases for the example inputs.
3. Some starters have **one bug, some have two**. If the problem says "two bugs", find both.
4. Some problems ask you to *predict* output or *find an input*. They have the same function name pattern: read the statement carefully.
5. After fixing, test the empty input, one item, duplicates and negatives.
6. Never edit the expected answer to match the code. The specification decides.

In the examples, a line such as `f(x)  ->  y   (starter returns z)` means: the correct result is `y`, the buggy starter gives `z`. `(starter throws)` means the starter crashes.

## Worked examples

### Worked Example 1: The Last Position of a Value

**Restate the task.** `lastPositionOf(items, target)` returns the highest index where `target` appears, or `-1`. For `[5, 7]` and `5` the answer is `0`; the starter says `-1`.

**Trace.** Starter loop: `index` starts at `items.length` (2), where `items[2]` is `undefined`, then goes to 1 and **stops before 0** because the test is `index > 0`. Two slips on the same loop: the start is one too high and the end excludes index 0.

**Plan.** Start at `length - 1`, continue while `index >= 0`.

```js
function lastPositionOfBuggy(items, target) {
  for (let index = items.length; index > 0; index -= 1) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

function lastPositionOf(items, target) {
  for (let index = items.length - 1; index >= 0; index -= 1) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

console.log(lastPositionOfBuggy([5, 7], 5), lastPositionOf([5, 7], 5));
console.log(lastPositionOf([5, 7, 5], 5), lastPositionOf([], 5));
```

```output
-1 0
2 -1
```

### Worked Example 2: Unique Sorted Values

**Restate the task.** `uniqueSorted(numbers)` returns the distinct numbers in ascending order and must leave `numbers` unchanged. For `[10, 9, 10, 1]` the answer is `[1, 9, 10]`.

**Trace.** The starter calls `numbers.sort()`. Two bugs: with no comparator, `sort` compares as text, so `'10'` comes before `'9'`; and `sort` rearranges the caller's array.

**Plan.** Copy with `slice()`, sort with `(a, b) => a - b`, then keep a value only when it differs from the last kept one.

```js
function uniqueSortedBuggy(numbers) {
  numbers.sort();
  const result = [];
  for (const value of numbers) {
    if (result.length === 0 || result[result.length - 1] !== value) {
      result.push(value);
    }
  }
  return result;
}

function uniqueSorted(numbers) {
  const ordered = numbers.slice().sort((a, b) => a - b);
  const result = [];
  for (const value of ordered) {
    if (result.length === 0 || result[result.length - 1] !== value) {
      result.push(value);
    }
  }
  return result;
}

const first = [10, 9, 10, 1];
console.log(uniqueSortedBuggy(first).join(' '), '| caller now:', first.join(' '));
const second = [10, 9, 10, 1];
console.log(uniqueSorted(second).join(' '), '| caller now:', second.join(' '));
```

```output
1 10 9 | caller now: 1 10 10 9
1 9 10 | caller now: 10 9 10 1
```

## How to use this file

Problems 01-10 contain one small bug each. Problems 11-30 put bugs inside the structures and patterns you know. Problems 31-40 hide subtler bugs. Problems 41-50 have two bugs, ask you to read and predict, or chain several steps. Use the practice-status boxes. Open hints one at a time. The solutions explain the **diagnosis** (symptom, how it was found, cause), then the fix.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | The Skipped Last Seat | Beginner | loop bound off by one |
| 02 | Largest of Negatives | Beginner | wrong initial value |
| 03 | Sorted Copy Spoils the Original | Beginner | mutation of input |
| 04 | Default Sort Puts 10 Before 9 | Beginner | missing comparator |
| 05 | Quantities That Glue Together | Beginner | coercion with `+` |
| 06 | Shadowed Even Total | Beginner | shadowed variable |
| 07 | Allowed After the First Check | Beginner | early return |
| 08 | Average of Nothing | Beginner | missed empty-input edge case |
| 09 | The List That Never Empties | Beginner | stale state outside a function |
| 10 | Countdown Total Forever | Beginner | missing base case |
| 11 | Equal Neighbours Slip Through | Beginner | wrong comparison operator |
| 12 | Binary Search Misses the Last Item | Beginner | binary search bound |
| 13 | Right Pointer Starts Past the End | Beginner | two-pointer start index |
| 14 | One Element Used Twice | Beginner | `<=` instead of `<` on pointers |
| 15 | Window of the Wrong Size | Beginner | sliding window setup |
| 16 | Range Sum Off by One Index | Beginner | prefix-sum indexing |
| 17 | Find the Input That Breaks the Brackets | Beginner | stack, final check, test design |
| 18 | Queue Skips Its First Customer | Beginner | queue head index |
| 19 | List Length Crashes on Empty | Beginner | linked-list null handling |
| 20 | Reverse List Loses the Rest | Beginner | stale pointer in a list |
| 21 | Keys Turn Into Strings | Basic | object keys and coercion |
| 22 | NaN in the Tally | Basic | uninitialised counter |
| 23 | Every Bucket Is the Same Array | Basic | shared reference from `fill` |
| 24 | Grid Copy Shares Its Rows | Basic | shallow copy of a matrix |
| 25 | Transpose Only Works on Squares | Basic | row and column bounds |
| 26 | Merge Drops the Leftovers | Basic | two-pointer merge tail |
| 27 | Compacting an Empty Array | Basic | writer pointer start |
| 28 | Touching Intervals Stay Apart | Basic | interval overlap test |
| 29 | Unanswered Items Show Zero | Basic | monotonic stack default |
| 30 | Distance Counts Nodes Not Levels | Basic | BFS level counting |
| 31 | Cycle Sends DFS Round and Round | Intermediate | visited set, missing base case |
| 32 | Lower Bound Stops at the First Hit | Intermediate | binary search early return |
| 33 | Parent Index Formula Is One-Based | Intermediate | heap index arithmetic |
| 34 | Insert Forgets to Return the Node | Intermediate | recursive BST insert |
| 35 | Valid Only Against the Parent | Intermediate | BST bounds |
| 36 | Find the Input That Fools the Window | Intermediate | `if` versus `while`, test design |
| 37 | Memo Key Ignores a Parameter | Intermediate | memoization cache key |
| 38 | Subsets That Change Afterwards | Intermediate | backtracking, copy on record |
| 39 | Forgot to Undo the Choice | Intermediate | backtracking, state restore |
| 40 | Comparator Returns a Boolean | Intermediate | comparator contract |
| 41 | Rotation Larger Than the Array | Medium | modulo plus mutation |
| 42 | Trace the Printing Order | Medium | predict nested loops |
| 43 | Trace the Recursive Calls | Medium | predict recursion order |
| 44 | Second Largest That Counts Twins | Medium | reading cryptic code, duplicates |
| 45 | Expired Index Stays in the Deque | Medium | monotonic queue window |
| 46 | Island Counter Crashes at the Border | Medium | grid bounds and input mutation |
| 47 | Zero Fill Makes Coins Free | Medium | DP initial values |
| 48 | Version 1.10 Is Older Than 1.9? | Medium | string versus number compare |
| 49 | Negative Keys Pick Bucket Minus Two | Medium | hash index with `%` |
| 50 | Hunt the Bug Through the Pipeline | Medium | bisecting a pipeline |

## Problems

### Problem 01: The Skipped Last Seat

- **Difficulty:** Beginner
- **Concepts:** off-by-one, loop bound, counting
- **Problem description:** `countAbove(numbers, limit)` should count how many numbers are strictly greater than `limit`. It gives answers that are too small. Find why and fix it.
- **Input:** `numbers`, an array of numbers; `limit`, a number.
- **Output:** How many items of `numbers` are greater than `limit`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  countAbove([5, 9, 2, 7], 4)  ->  3   (starter returns 2)
  countAbove([8], 3)           ->  1   (starter returns 0)
  ```

- **Explanation:** The items above 4 are 5, 9 and 7. The starter never looks at the last item, so it misses the 7.
- **Hints:**
  - **Hint 1:** Write down which indexes the loop visits for `[8]`.
  - **Hint 2:** The last valid index is `length - 1`. Which comparison visits it?
  - **Hint 3:** The loop must run while `index` is less than `numbers.length`.
- **Starter code:**

  ```js
  function countAbove(numbers, limit) {
    let count = 0;
    for (let index = 0; index < numbers.length - 1; index += 1) {
      if (numbers[index] > limit) {
        count += 1;
      }
    }
    // TODO: find and fix the bug
    return count;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Largest of Negatives

- **Difficulty:** Beginner
- **Concepts:** wrong initial value, running maximum
- **Problem description:** `largestValue(numbers)` should return the biggest number in a list. For a list of debts (all negative) it wrongly returns `0`. Fix it.
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** The largest number in the array.
- **Constraints:** `1 <= numbers.length <= 1000`; numbers may be negative.
- **Example:**

  ```text
  largestValue([-4, -2, -9])  ->  -2   (starter returns 0)
  largestValue([3, 8, 1])     ->  8    (starter returns 8, correct)
  ```

- **Explanation:** No item beats the starting `0`, so `best` never changes. `0` is not in the list at all.
- **Hints:**
  - **Hint 1:** What should `best` be before you have looked at anything useful?
  - **Hint 2:** The first item is a real candidate. Use it as the start.
  - **Hint 3:** Set `best` to `numbers[0]`, then compare the remaining items against it.
- **Starter code:**

  ```js
  function largestValue(numbers) {
    let best = 0;
    for (const value of numbers) {
      if (value > best) {
        best = value;
      }
    }
    // TODO: find and fix the bug
    return best;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Sorted Copy Spoils the Original

- **Difficulty:** Beginner
- **Concepts:** mutation of input, `slice`, `sort`
- **Problem description:** `sortedAscending(numbers)` should return a new array in ascending order and **leave the caller's array as it was**. The starter returns the right order but reorders the original. Fix it.
- **Input:** `numbers`, an array of numbers.
- **Output:** A new array of the same numbers, smallest first.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  sortedAscending([3, 1, 2])  ->  [1, 2, 3]   (starter returns [1, 2, 3], correct)
  (() => { const list = [3, 1, 2]; sortedAscending(list); return list; })()  ->  [3, 1, 2]   (starter returns [1, 2, 3])
  ```

- **Explanation:** The second line checks the caller's list afterwards. The starter changed it, because `sort` works on the array it is called on.
- **Hints:**
  - **Hint 1:** Arrays are passed by reference. Who else can see the array you sort?
  - **Hint 2:** Make a copy first. `slice()` with no arguments copies an array.
  - **Hint 3:** Copy, then sort the copy with a numeric comparator, then return the copy.
- **Starter code:**

  ```js
  function sortedAscending(numbers) {
    // TODO: find and fix the bug
    return numbers.sort((a, b) => a - b);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Default Sort Puts 10 Before 9

- **Difficulty:** Beginner
- **Concepts:** wrong comparator, default `sort`
- **Problem description:** `sortNumbersAscending(numbers)` returns a sorted copy, but for some inputs the order is wrong. Find the cause and fix it.
- **Input:** `numbers`, an array of integers (may be negative).
- **Output:** A new array in ascending numeric order.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  sortNumbersAscending([10, 9, 1])  ->  [1, 9, 10]   (starter returns [1, 10, 9])
  sortNumbersAscending([5, 3])      ->  [3, 5]       (starter returns [3, 5], correct)
  ```

- **Explanation:** With no comparator, `sort` converts items to text and compares them letter by letter, so `'10'` is smaller than `'9'`.
- **Hints:**
  - **Hint 1:** Why does the bug not show for `[5, 3]`?
  - **Hint 2:** A comparator receives two items and returns a number.
  - **Hint 3:** Return `a - b`: negative means `a` first, positive means `b` first.
- **Starter code:**

  ```js
  function sortNumbersAscending(numbers) {
    const copy = numbers.slice();
    // TODO: find and fix the bug
    return copy.sort();
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Quantities That Glue Together

- **Difficulty:** Beginner
- **Concepts:** coercion, `+` on strings, `Number`
- **Problem description:** A web form gives quantities as text. `totalQuantity(quantities)` should add them as numbers; an empty text counts as 0. The starter returns long text instead of a total. Fix it.
- **Input:** `quantities`, an array of strings, each either empty or made of digits.
- **Output:** A number: the sum.
- **Constraints:** `0 <= quantities.length <= 100`; each value at most `'1000'`.
- **Example:**

  ```text
  totalQuantity(['2', '3', '4'])  ->  9   (starter returns '0234')
  totalQuantity(['', '5'])        ->  5   (starter returns '05')
  ```

- **Explanation:** `0 + '2'` is the text `'02'`, not 2, so every later `+` joins text.
- **Hints:**
  - **Hint 1:** What type does `total` have after the first pass?
  - **Hint 2:** Convert once, at the door, before adding.
  - **Hint 3:** Add `Number(quantity)` instead of `quantity`; `Number('')` is 0.
- **Starter code:**

  ```js
  function totalQuantity(quantities) {
    let total = 0;
    for (const quantity of quantities) {
      total += quantity; // TODO: find and fix the bug
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Shadowed Even Total

- **Difficulty:** Beginner
- **Concepts:** shadowed variable, block scope
- **Problem description:** `sumEvenNumbers(numbers)` should add up only the even numbers. It always returns `0`. Find out why and fix it without adding new variables.
- **Input:** `numbers`, an array of integers.
- **Output:** The sum of the even items, `0` if there are none.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  sumEvenNumbers([1, 2, 3, 4])  ->  6   (starter returns 0)
  sumEvenNumbers([1, 3])        ->  0   (starter returns 0, correct)
  ```

- **Explanation:** 2 + 4 is 6. The starter adds to a different `total` than the one it returns.
- **Hints:**
  - **Hint 1:** How many times does the word `total` get declared?
  - **Hint 2:** A `let` inside `{ }` makes a new variable that hides the outer one until the block ends.
  - **Hint 3:** Remove the inner declaration so the loop updates the outer `total`.
- **Starter code:**

  ```js
  function sumEvenNumbers(numbers) {
    let total = 0;
    for (const value of numbers) {
      if (value % 2 === 0) {
        let total = 0; // TODO: find and fix the bug
        total += value;
      }
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Allowed After the First Check

- **Difficulty:** Beginner
- **Concepts:** early return, "all items" test
- **Problem description:** `allPositive(numbers)` should return `true` only when **every** number is greater than 0 (an empty list counts as `true`). The starter decides after looking at one item. Fix it.
- **Input:** `numbers`, an array of numbers.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  allPositive([3, -1, 5])  ->  false   (starter returns true)
  allPositive([])          ->  true    (starter returns false)
  ```

- **Explanation:** `-1` is not positive, so not every item is. The starter returns `true` at the first positive item (3). For an empty list the loop never runs and it falls through to `false`.
- **Hints:**
  - **Hint 1:** What one item is enough to prove "not all"?
  - **Hint 2:** Return early only for the case that settles the answer.
  - **Hint 3:** Return `false` at the first item that is not positive; return `true` after the loop.
- **Starter code:**

  ```js
  function allPositive(numbers) {
    for (const value of numbers) {
      if (value > 0) {
        return true; // TODO: find and fix the bug
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Average of Nothing

- **Difficulty:** Beginner
- **Concepts:** missed edge case, empty input, `NaN`
- **Problem description:** `averageOf(numbers)` should return the mean of a list, and `0` for an empty list. For an empty list the starter returns `NaN`. Fix it.
- **Input:** `numbers`, an array of numbers.
- **Output:** The average, or `0` when the array is empty.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  averageOf([2, 4, 9])  ->  5   (starter returns 5, correct)
  averageOf([])         ->  0   (starter returns NaN)
  ```

- **Explanation:** `0 / 0` is not a number in JavaScript, it is `NaN`. The specification wants `0`.
- **Hints:**
  - **Hint 1:** What are `total` and `numbers.length` for an empty array?
  - **Hint 2:** Guard the division.
  - **Hint 3:** Before dividing, if the length is 0, return 0 straight away.
- **Starter code:**

  ```js
  function averageOf(numbers) {
    let total = 0;
    for (const value of numbers) {
      total += value;
    }
    // TODO: find and fix the bug
    return total / numbers.length;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: The List That Never Empties

- **Difficulty:** Beginner
- **Concepts:** stale state, variable declared outside a function
- **Problem description:** `evensOf(numbers)` should return a new array of the even numbers it was given. After the first call, later calls return old results too. Fix it.
- **Input:** `numbers`, an array of integers.
- **Output:** A new array containing only the even items, in order.
- **Constraints:** `0 <= numbers.length <= 1000`. Each call must depend only on its own input.
- **Example:**

  ```text
  evensOf([1, 2, 3, 4])  ->  [2, 4]   (starter returns [2, 4], correct)
  (() => { evensOf([2, 3]); return evensOf([4, 6]); })()  ->  [4, 6]   (starter returns [2, 4, 6])
  ```

- **Explanation:** The second line makes two calls in a row. The starter keeps one shared array, so the second call still contains the 2 from the first.
- **Hints:**
  - **Hint 1:** Call the function twice and print the result each time.
  - **Hint 2:** Where is `found` created, and how often does that line run?
  - **Hint 3:** Move the array inside the function so every call starts fresh.
- **Starter code:**

  ```js
  const found = []; // TODO: find and fix the bug

  function evensOf(numbers) {
    for (const value of numbers) {
      if (value % 2 === 0) {
        found.push(value);
      }
    }
    return found;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Countdown Total Forever

- **Difficulty:** Beginner
- **Concepts:** missing base case, recursion, stack overflow
- **Problem description:** `countdownTotal(n)` returns `n + (n - 1) + ... + 1`, and `0` when `n` is 0. Calling the starter with `0` crashes with a stack overflow. Fix the stopping rule.
- **Input:** `n`, an integer.
- **Output:** The sum of the whole numbers from 1 to `n`.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  countdownTotal(4)  ->  10   (starter returns 10, correct)
  countdownTotal(0)  ->  0    (starter throws)
  ```

- **Explanation:** For 0 the starter checks `n === 1`, never true, and keeps calling with -1, -2, ... until the call stack is full (`RangeError`).
- **Hints:**
  - **Hint 1:** Which values of `n` stop the recursion in the starter, and which input skips past them?
  - **Hint 2:** The smallest valid input is 0. Make that the stopping case.
  - **Hint 3:** If `n` is 0 (or below), return 0; otherwise return `n` plus the answer for `n - 1`.
- **Starter code:**

  ```js
  function countdownTotal(n) {
    if (n === 1) { // TODO: find and fix the bug
      return 1;
    }
    return n + countdownTotal(n - 1);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Equal Neighbours Slip Through

- **Difficulty:** Beginner
- **Concepts:** wrong comparison operator, strict versus non-strict order
- **Problem description:** `isStrictlyIncreasing(numbers)` should return `true` only when every item is **greater than** the one before it. Lists with repeated neighbours must give `false`, but the starter accepts them. Fix it.
- **Input:** `numbers`, an array of numbers.
- **Output:** A boolean. Lists of 0 or 1 items are `true`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  isStrictlyIncreasing([1, 2, 2, 3])  ->  false   (starter returns true)
  isStrictlyIncreasing([1, 2, 3])     ->  true    (starter returns true, correct)
  ```

- **Explanation:** The pair `2, 2` is equal, not increasing. The starter only rejects a pair that goes down.
- **Hints:**
  - **Hint 1:** Which pairs must be rejected: only decreasing ones, or equal ones as well?
  - **Hint 2:** Look at the comparison inside the `if`.
  - **Hint 3:** Reject the pair when the current item is less than **or equal to** the previous one.
- **Starter code:**

  ```js
  function isStrictlyIncreasing(numbers) {
    for (let index = 1; index < numbers.length; index += 1) {
      if (numbers[index] < numbers[index - 1]) { // TODO: find and fix the bug
        return false;
      }
    }
    return true;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Binary Search Misses the Last Item

- **Difficulty:** Beginner
- **Concepts:** binary search, loop condition, search range
- **Problem description:** `indexInSorted(sorted, target)` should return the index of `target` in an ascending array, or `-1`. For some inputs it says `-1` although the value is there. Fix it.
- **Input:** `sorted`, an ascending array of distinct integers; `target`, an integer.
- **Output:** The index of `target`, or `-1`.
- **Constraints:** `0 <= sorted.length <= 100000`.
- **Example:**

  ```text
  indexInSorted([1, 3, 5], 5)  ->  2    (starter returns -1)
  indexInSorted([1, 3, 5], 3)  ->  1    (starter returns 1, correct)
  indexInSorted([7], 7)        ->  0    (starter returns -1)
  ```

- **Explanation:** For `[7]`, `left` and `right` are both 0, so the range holds one item, but the loop test `left < right` says "empty".
- **Hints:**
  - **Hint 1:** When `left === right`, how many items are still in play?
  - **Hint 2:** The range `left..right` is inclusive on both sides.
  - **Hint 3:** Keep looping while `left <= right`.
- **Starter code:**

  ```js
  function indexInSorted(sorted, target) {
    let left = 0;
    let right = sorted.length - 1;
    while (left < right) { // TODO: find and fix the bug
      const middle = Math.floor((left + right) / 2);
      if (sorted[middle] === target) {
        return middle;
      }
      if (sorted[middle] < target) {
        left = middle + 1;
      } else {
        right = middle - 1;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Right Pointer Starts Past the End

- **Difficulty:** Beginner
- **Concepts:** two pointers, starting index, `undefined`
- **Problem description:** `isPalindromeWord(word)` should say whether a word reads the same backwards. The starter says `false` for real palindromes. Fix it.
- **Input:** `word`, a string of lowercase letters (may be empty).
- **Output:** A boolean.
- **Constraints:** `0 <= word.length <= 1000`.
- **Example:**

  ```text
  isPalindromeWord('noon')  ->  true    (starter returns false)
  isPalindromeWord('abc')   ->  false   (starter returns false, correct)
  isPalindromeWord('')      ->  true    (starter returns true, correct)
  ```

- **Explanation:** The first comparison in the starter is `'n'` against `word[4]`, which does not exist (`undefined`).
- **Hints:**
  - **Hint 1:** What is the last valid index of `'noon'`?
  - **Hint 2:** `length` is one more than the last index.
  - **Hint 3:** Start `right` at `word.length - 1`.
- **Starter code:**

  ```js
  function isPalindromeWord(word) {
    let left = 0;
    let right = word.length; // TODO: find and fix the bug
    while (left < right) {
      if (word[left] !== word[right]) {
        return false;
      }
      left += 1;
      right -= 1;
    }
    return true;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: One Element Used Twice

- **Difficulty:** Beginner
- **Concepts:** two pointers, loop bound, pair of different items
- **Problem description:** `hasPairWithSum(sortedNumbers, target)` should return `true` if two **different positions** add up to `target`. The starter sometimes pairs an item with itself. Fix it.
- **Input:** `sortedNumbers`, ascending array of integers; `target`, an integer.
- **Output:** A boolean.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  hasPairWithSum([1, 4, 6], 8)  ->  false   (starter returns true)
  hasPairWithSum([1, 4, 7], 8)  ->  true    (starter returns true, correct)
  ```

- **Explanation:** In `[1, 4, 6]` the only way to reach 8 is `4 + 4`, which uses one position twice. The starter lets `left` equal `right`.
- **Hints:**
  - **Hint 1:** What do `left` and `right` point at when they are equal?
  - **Hint 2:** A pair needs two different positions.
  - **Hint 3:** Loop only while `left < right`.
- **Starter code:**

  ```js
  function hasPairWithSum(sortedNumbers, target) {
    let left = 0;
    let right = sortedNumbers.length - 1;
    while (left <= right) { // TODO: find and fix the bug
      const sum = sortedNumbers[left] + sortedNumbers[right];
      if (sum === target) {
        return true;
      }
      if (sum < target) {
        left += 1;
      } else {
        right -= 1;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Window of the Wrong Size

- **Difficulty:** Beginner
- **Concepts:** sliding window, initial window, off-by-one
- **Problem description:** `maxWindowSum(numbers, k)` should return the largest total of any `k` neighbouring items. The starter builds its first window one item too big. Fix it.
- **Input:** `numbers`, an array of numbers; `k`, an integer.
- **Output:** The largest sum of `k` consecutive items.
- **Constraints:** `1 <= k <= numbers.length <= 100000`.
- **Example:**

  ```text
  maxWindowSum([1, 2, 3, 4], 2)  ->  7   (starter returns 10)
  maxWindowSum([5], 1)           ->  5   (starter returns NaN)
  ```

- **Explanation:** The best pair is 3 + 4 = 7. For `[5]` the starter adds `numbers[1]`, which is `undefined`, so the total becomes `NaN`.
- **Hints:**
  - **Hint 1:** How many items does the first loop add for `k = 2`?
  - **Hint 2:** Indexes `0` up to `k - 1` make `k` items.
  - **Hint 3:** Change the loop that builds the first window so it stops before index `k`.
- **Starter code:**

  ```js
  function maxWindowSum(numbers, k) {
    let windowSum = 0;
    for (let index = 0; index <= k; index += 1) { // TODO: find and fix the bug
      windowSum += numbers[index];
    }
    let best = windowSum;
    for (let right = k; right < numbers.length; right += 1) {
      windowSum += numbers[right] - numbers[right - k];
      best = Math.max(best, windowSum);
    }
    return best;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Range Sum Off by One Index

- **Difficulty:** Beginner
- **Concepts:** prefix sums, inclusive range, index arithmetic
- **Problem description:** `prefix[i]` holds the sum of the first `i` items of a list, so `prefix[0]` is `0`. `rangeSum(prefix, left, right)` should return the sum of the original items from index `left` to index `right`, **both included**. The starter is wrong. Fix it.
- **Input:** `prefix`, a correctly built prefix array (length is list length plus 1); `left <= right`, valid indexes of the original list.
- **Output:** The sum of items `left` to `right` inclusive.
- **Constraints:** `0 <= left <= right < prefix.length - 1`.
- **Example:** (for the list `[2, 4, 6, 8]` the prefix array is `[0, 2, 6, 12, 20]`)

  ```text
  rangeSum([0, 2, 6, 12, 20], 1, 2)  ->  10   (starter returns 4)
  rangeSum([0, 2, 6, 12, 20], 0, 0)  ->  2    (starter returns 0)
  ```

- **Explanation:** Items 1 and 2 are 4 and 6, so 10. The starter returns `6 - 2`, which is just the 4 at index 1.
- **Hints:**
  - **Hint 1:** What does `prefix[right]` include, and does it include the item at index `right`?
  - **Hint 2:** The sum of items up to and including `right` is stored one place later.
  - **Hint 3:** Use `prefix[right + 1]` minus `prefix[left]`.
- **Starter code:**

  ```js
  function rangeSum(prefix, left, right) {
    // TODO: find and fix the bug
    return prefix[right] - prefix[left];
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Find the Input That Breaks the Brackets

- **Difficulty:** Beginner
- **Concepts:** stack, missed final check, designing a test
- **Problem description:** `isBalancedBuggy(text)` should say whether every `(` in `text` has a matching `)` after it and nothing is left open. Other characters are ignored. It is wrong for one kind of input. Write `bracketCounterexample()` that returns the **shortest** string for which `isBalancedBuggy` gives the wrong answer.
- **Input:** none.
- **Output:** One string (the shortest failing input; it is unique).
- **Constraints:** The string may contain any characters.
- **Example:**

  ```text
  isBalancedBuggy('(())')  ->  true    (starter returns true, correct)
  isBalancedBuggy('())')   ->  false   (starter returns false, correct)
  ```

- **Explanation:** These two work. Find a short input of the third kind: one the starter judges wrongly. Then ask which check is missing at the end.
- **Hints:**
  - **Hint 1:** Try the strings of length 0, then 1, then 2, and compare with what you know is right.
  - **Hint 2:** What is in `stack` when the loop ends, and does the function look?
  - **Hint 3:** Any text that opens a bracket and never closes it fools the function; find the shortest.
- **Starter code:**

  ```js
  function isBalancedBuggy(text) {
    const stack = [];
    for (const character of text) {
      if (character === '(') {
        stack.push(character);
      } else if (character === ')') {
        if (stack.length === 0) {
          return false;
        }
        stack.pop();
      }
    }
    return true;
  }

  function bracketCounterexample() {
    // TODO: return the shortest string on which isBalancedBuggy is wrong
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Queue Skips Its First Customer

- **Difficulty:** Beginner
- **Concepts:** queue, head index, order of read and move
- **Problem description:** `TicketQueue` stores customers in `items` and uses a `head` index so that `dequeue` does not shift the array. `dequeue()` must return the customer at the front and then move the front forward; it returns `undefined` when the queue is empty. The starter returns the wrong customer. Fix it.
- **Input:** Calls to `enqueue(item)` and `dequeue()`.
- **Output:** `dequeue()` returns the oldest customer still waiting, or `undefined`.
- **Constraints:** At most 1000 operations.
- **Example:**

  ```text
  (() => { const q = new TicketQueue(); q.enqueue('Ana'); q.enqueue('Bo'); return q.dequeue(); })()  ->  'Ana'   (starter returns 'Bo')
  (() => { const q = new TicketQueue(); q.enqueue('Ana'); return q.dequeue(); })()  ->  'Ana'   (starter returns undefined)
  ```

- **Explanation:** The starter moves `head` first and then reads, so it returns the second customer, and for a one-customer queue it reads past the end.
- **Hints:**
  - **Hint 1:** In what order should "read the front" and "move the front" happen?
  - **Hint 2:** You need the value saved in a variable before `head` changes.
  - **Hint 3:** Save `items[head]` in a variable, add 1 to `head`, then return the saved value.
- **Starter code:**

  ```js
  class TicketQueue {
    constructor() {
      this.items = [];
      this.head = 0;
    }

    enqueue(item) {
      this.items.push(item);
    }

    dequeue() {
      if (this.head >= this.items.length) {
        return undefined;
      }
      this.head += 1; // TODO: find and fix the bug
      return this.items[this.head];
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: List Length Crashes on Empty

- **Difficulty:** Beginner
- **Concepts:** linked list, `null`, loop condition
- **Problem description:** A node is an object `{ value, next }`, and the last node's `next` is `null`. `listLength(head)` should count the nodes; an empty list (`head` is `null`) has length `0`. The starter gives the wrong count and crashes on an empty list. One fix repairs both.
- **Input:** `head`, the first node or `null`.
- **Output:** The number of nodes.
- **Constraints:** At most 10,000 nodes, no cycles.
- **Example:**

  ```text
  listLength({ value: 1, next: { value: 2, next: null } })  ->  2   (starter returns 1)
  listLength(null)                                          ->  0   (starter throws)
  ```

- **Explanation:** The starter stops when `current.next` is `null`, which is *before* counting the last node, and it reads `.next` of `null` for an empty list.
- **Hints:**
  - **Hint 1:** At the moment the loop stops, which node has not been counted?
  - **Hint 2:** Ask about the node itself, not about its `next`.
  - **Hint 3:** Loop while `current !== null`.
- **Starter code:**

  ```js
  function listLength(head) {
    let count = 0;
    let current = head;
    while (current.next !== null) { // TODO: find and fix the bug
      count += 1;
      current = current.next;
    }
    return count;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Reverse List Loses the Rest

- **Difficulty:** Beginner
- **Concepts:** linked list reversal, stale pointer, order of statements
- **Problem description:** `reverseList(head)` should reverse a singly linked list by turning each `next` around, and return the new head. The starter returns a list with only one node. The helpers `fromArray` and `toArray` are correct. Fix `reverseList`.
- **Input:** `head`, the first node or `null`.
- **Output:** The head of the reversed list.
- **Constraints:** At most 10,000 nodes.
- **Example:**

  ```text
  toArray(reverseList(fromArray([1, 2, 3])))  ->  [3, 2, 1]   (starter returns [1])
  toArray(reverseList(fromArray([])))         ->  []          (starter returns [])
  ```

- **Explanation:** After `current.next = previous`, the old link to the rest of the list is gone, so `current = current.next` walks backwards instead of forwards.
- **Hints:**
  - **Hint 1:** Which line destroys the only reference to the remaining nodes?
  - **Hint 2:** Remember the next node *before* you overwrite `current.next`.
  - **Hint 3:** Save `next = current.next`, then relink, then move `previous` and set `current = next`.
- **Starter code:**

  ```js
  function fromArray(values) {
    let head = null;
    for (let index = values.length - 1; index >= 0; index -= 1) {
      head = { value: values[index], next: head };
    }
    return head;
  }

  function toArray(head) {
    const values = [];
    let current = head;
    while (current !== null) {
      values.push(current.value);
      current = current.next;
    }
    return values;
  }

  function reverseList(head) {
    let previous = null;
    let current = head;
    while (current !== null) {
      current.next = previous;
      previous = current;
      current = current.next; // TODO: find and fix the bug
    }
    return previous;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Keys Turn Into Strings

- **Difficulty:** Basic
- **Concepts:** frequency counter, object keys, coercion
- **Problem description:** `mostCommonValue(numbers)` should return the number that appears most often (a **number**, not text). If several tie, return the smallest of them. The starter returns text such as `'3'`. Fix it.
- **Input:** `numbers`, an array of integers from 0 to 1000.
- **Output:** The most common number, or `null` for an empty array.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  mostCommonValue([3, 1, 3, 2])  ->  3      (starter returns '3')
  mostCommonValue([4, 5])        ->  4      (starter returns '4')
  mostCommonValue([])            ->  null   (starter returns null, correct)
  ```

- **Explanation:** 3 appears twice. An object turns every key into text, and `for...in` hands back those texts.
- **Hints:**
  - **Hint 1:** Print `typeof key` inside the second loop.
  - **Hint 2:** Convert the key back when you remember it as the best value.
  - **Hint 3:** Store `Number(key)` in `bestValue`.
- **Starter code:**

  ```js
  function mostCommonValue(numbers) {
    const counts = {};
    for (const value of numbers) {
      counts[value] = (counts[value] || 0) + 1;
    }
    let bestValue = null;
    let bestCount = 0;
    for (const key in counts) {
      if (counts[key] > bestCount) {
        bestCount = counts[key];
        bestValue = key; // TODO: find and fix the bug
      }
    }
    return bestValue;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: NaN in the Tally

- **Difficulty:** Basic
- **Concepts:** frequency counter, uninitialised counter, `NaN`
- **Problem description:** `countLetters(text)` should return an object that maps each letter to how many times it appears. The starter fills it with `NaN`. Fix it.
- **Input:** `text`, a string of lowercase letters (may be empty).
- **Output:** An object such as `{ a: 2, b: 1 }`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  countLetters('aba')  ->  { a: 2, b: 1 }         (starter returns { a: NaN, b: NaN })
  countLetters('')     ->  {}                     (starter returns {}, correct)
  ```

- **Explanation:** The first time a letter is seen, `counts[ch]` is `undefined`, and `undefined + 1` is `NaN`, which then stays `NaN`.
- **Hints:**
  - **Hint 1:** What does `counts['a']` hold before `'a'` has ever been counted?
  - **Hint 2:** A new letter needs a starting count of 0.
  - **Hint 3:** Use "the old count, or 0 if there is none, plus 1".
- **Starter code:**

  ```js
  function countLetters(text) {
    const counts = {};
    for (const letter of text) {
      counts[letter] += 1; // TODO: find and fix the bug
    }
    return counts;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Every Bucket Is the Same Array

- **Difficulty:** Basic
- **Concepts:** shared reference, `fill`, array of arrays
- **Problem description:** `groupByRemainder(numbers, divisor)` should return `divisor` buckets, where bucket `r` holds the numbers whose remainder when divided by `divisor` is `r`, in input order. The starter puts every number in every bucket. Fix it.
- **Input:** `numbers`, an array of non-negative integers; `divisor`, an integer of at least 1.
- **Output:** An array of `divisor` arrays.
- **Constraints:** `1 <= divisor <= 100`; `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  groupByRemainder([1, 2, 3, 4], 2)  ->  [[2, 4], [1, 3]]               (starter returns [[1, 2, 3, 4], [1, 2, 3, 4]])
  groupByRemainder([], 3)            ->  [[], [], []]                   (starter returns [[], [], []], correct)
  ```

- **Explanation:** `fill([])` stores **one** array reference in every slot. Pushing into bucket 0 also pushes into bucket 1, because they are the same array.
- **Hints:**
  - **Hint 1:** Check with `buckets[0] === buckets[1]` right after creating them.
  - **Hint 2:** Each bucket must be created separately.
  - **Hint 3:** Build the buckets in a loop that pushes a fresh `[]` each time.
- **Starter code:**

  ```js
  function groupByRemainder(numbers, divisor) {
    const buckets = new Array(divisor).fill([]); // TODO: find and fix the bug
    for (const value of numbers) {
      buckets[value % divisor].push(value);
    }
    return buckets;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Grid Copy Shares Its Rows

- **Difficulty:** Basic
- **Concepts:** matrix, shallow copy, mutation of input
- **Problem description:** `addOneToGrid(grid)` should return a **new** grid in which every cell is one larger, leaving the original grid untouched. The starter returns the right values but also changes the original. Fix it.
- **Input:** `grid`, a rectangular array of arrays of numbers.
- **Output:** A new grid of the same shape with every cell plus 1.
- **Constraints:** `0 <= grid.length <= 100`; each row has the same length.
- **Example:**

  ```text
  addOneToGrid([[1, 2], [3, 4]])  ->  [[2, 3], [4, 5]]   (starter returns [[2, 3], [4, 5]], correct)
  (() => { const grid = [[1, 2], [3, 4]]; addOneToGrid(grid); return grid; })()  ->  [[1, 2], [3, 4]]   (starter returns [[2, 3], [4, 5]])
  ```

- **Explanation:** `grid.slice()` copies only the outer array. The rows inside are the same row arrays, so changing a cell of the copy changes the original.
- **Hints:**
  - **Hint 1:** After the call, print the original grid.
  - **Hint 2:** A copy of a grid needs a copy of each row.
  - **Hint 3:** Build the result row by row: copy a row, change the copy, push it.
- **Starter code:**

  ```js
  function addOneToGrid(grid) {
    const copy = grid.slice(); // TODO: find and fix the bug
    for (let row = 0; row < copy.length; row += 1) {
      for (let col = 0; col < copy[row].length; col += 1) {
        copy[row][col] += 1;
      }
    }
    return copy;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Transpose Only Works on Squares

- **Difficulty:** Basic
- **Concepts:** matrix, row and column bounds, wrong loop bound
- **Problem description:** `transposeGrid(grid)` should swap rows and columns: cell `[r][c]` moves to `[c][r]`. A grid with 2 rows and 3 columns becomes 3 rows and 2 columns. The starter is right only for square grids. Fix it.
- **Input:** `grid`, a rectangular array of arrays (may be empty).
- **Output:** A new grid, columns of the input as rows.
- **Constraints:** Every row has the same length; `0 <= grid.length <= 100`.
- **Example:**

  ```text
  transposeGrid([[1, 2, 3], [4, 5, 6]])  ->  [[1, 4], [2, 5], [3, 6]]   (starter returns [[1, 4], [2, 5]])
  transposeGrid([[1, 2], [3, 4]])        ->  [[1, 3], [2, 4]]           (starter returns [[1, 3], [2, 4]], correct)
  transposeGrid([])                      ->  []                         (starter returns [], correct)
  ```

- **Explanation:** The output needs one row per **column** of the input (3 here). The starter makes one per input **row** (2).
- **Hints:**
  - **Hint 1:** How many rows does the answer have, and where does that number come from?
  - **Hint 2:** It is the length of one input row, but an empty grid has no row to measure.
  - **Hint 3:** Let `columns` be 0 for an empty grid, else `grid[0].length`, and loop `col` up to `columns`.
- **Starter code:**

  ```js
  function transposeGrid(grid) {
    const rows = grid.length;
    const result = [];
    for (let col = 0; col < rows; col += 1) { // TODO: find and fix the bug
      const newRow = [];
      for (let row = 0; row < rows; row += 1) {
        newRow.push(grid[row][col]);
      }
      result.push(newRow);
    }
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Merge Drops the Leftovers

- **Difficulty:** Basic
- **Concepts:** two pointers, merge, leftovers
- **Problem description:** `mergeSorted(first, second)` should merge two ascending arrays into one new ascending array containing every item. The starter sometimes loses the biggest items. Fix it.
- **Input:** `first` and `second`, ascending arrays of numbers.
- **Output:** A new ascending array with all items of both.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  mergeSorted([1, 4], [2, 3, 9])  ->  [1, 2, 3, 4, 9]   (starter returns [1, 2, 3, 4])
  mergeSorted([], [5])            ->  [5]               (starter returns [])
  ```

- **Explanation:** The loop stops as soon as one array is used up. Whatever remains in the other array is never copied, and for an empty `first` nothing is copied at all.
- **Hints:**
  - **Hint 1:** At the moment the loop ends, can both arrays have items left?
  - **Hint 2:** Exactly one of them may still have items, and they are already in order.
  - **Hint 3:** After the loop, copy everything from `first` starting at `i`, then everything from `second` starting at `j`.
- **Starter code:**

  ```js
  function mergeSorted(first, second) {
    const result = [];
    let i = 0;
    let j = 0;
    while (i < first.length && j < second.length) {
      if (first[i] <= second[j]) {
        result.push(first[i]);
        i += 1;
      } else {
        result.push(second[j]);
        j += 1;
      }
    }
    // TODO: find and fix the bug
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Compacting an Empty Array

- **Difficulty:** Basic
- **Concepts:** reader and writer pointers, edge case, in-place update
- **Problem description:** `compactSorted(numbers)` removes duplicates from an ascending array **in place** and returns how many distinct values remain at the front. It works on lists with items but returns `1` for an empty list. Fix it.
- **Input:** `numbers`, an ascending array of integers (changed in place).
- **Output:** The number of distinct values, now stored in `numbers[0 .. length - 1]`.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  (() => { const list = [1, 1, 2, 3, 3]; const length = compactSorted(list); return list.slice(0, length); })()  ->  [1, 2, 3]   (starter returns [1, 2, 3])
  compactSorted([])                                                                                          ->  0           (starter returns 1)
  ```

- **Explanation:** The starter assumes there is a first item that is already "kept", and starts `writeIndex` at 1. With no items nothing is kept, yet it still reports 1.
- **Hints:**
  - **Hint 1:** What should the answer be when there are no items at all?
  - **Hint 2:** The first item is kept automatically only if it exists.
  - **Hint 3:** Return 0 at the start for an empty array; otherwise the existing logic holds.
- **Starter code:**

  ```js
  function compactSorted(numbers) {
    // TODO: find and fix the bug
    let writeIndex = 1;
    for (let readIndex = 1; readIndex < numbers.length; readIndex += 1) {
      if (numbers[readIndex] !== numbers[writeIndex - 1]) {
        numbers[writeIndex] = numbers[readIndex];
        writeIndex += 1;
      }
    }
    return writeIndex;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Touching Intervals Stay Apart

- **Difficulty:** Basic
- **Concepts:** interval merging, overlap test, boundary
- **Problem description:** `mergeIntervals(intervals)` should merge intervals `[start, end]` that overlap **or touch** (such as `[1, 2]` and `[2, 3]`). The starter leaves touching intervals apart. Fix it. Do not change the input.
- **Input:** `intervals`, an array of `[start, end]` pairs with `start <= end`, in any order.
- **Output:** A new array of merged intervals sorted by start.
- **Constraints:** `0 <= intervals.length <= 10000`.
- **Example:**

  ```text
  mergeIntervals([[1, 2], [2, 3], [5, 6]])  ->  [[1, 3], [5, 6]]            (starter returns [[1, 2], [2, 3], [5, 6]])
  mergeIntervals([[1, 5], [2, 3]])          ->  [[1, 5]]                    (starter returns [[1, 5]], correct)
  ```

- **Explanation:** `[1, 2]` ends where `[2, 3]` starts, so they share the point 2 and merge. The starter requires the next start to be strictly before the previous end.
- **Hints:**
  - **Hint 1:** Compare `interval[0]` with `last[1]` when they are equal.
  - **Hint 2:** Sharing exactly one point counts as touching.
  - **Hint 3:** Merge when the next start is less than **or equal to** the current end.
- **Starter code:**

  ```js
  function mergeIntervals(intervals) {
    const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
    const merged = [];
    for (const interval of sorted) {
      const last = merged[merged.length - 1];
      if (merged.length > 0 && interval[0] < last[1]) { // TODO: find and fix the bug
        last[1] = Math.max(last[1], interval[1]);
      } else {
        merged.push([interval[0], interval[1]]);
      }
    }
    return merged;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Unanswered Items Show Zero

- **Difficulty:** Basic
- **Concepts:** monotonic stack, default value, next greater
- **Problem description:** `nextGreaterValues(numbers)` should return, for each item, the first **strictly larger** item to its right, or `-1` if there is none. The starter shows `0` for items with no answer. Fix it.
- **Input:** `numbers`, an array of integers.
- **Output:** An array of the same length.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  nextGreaterValues([2, 1, 3])  ->  [3, 3, -1]   (starter returns [3, 3, 0])
  nextGreaterValues([5, 4])     ->  [-1, -1]     (starter returns [0, 0])
  ```

- **Explanation:** Indexes that stay on the stack at the end never found a larger item. They keep whatever the result array started with.
- **Hints:**
  - **Hint 1:** Which items are never written by the loop?
  - **Hint 2:** Their value is whatever `fill` put there at the start.
  - **Hint 3:** Fill the result with the "no answer" value, `-1`, when you create it.
- **Starter code:**

  ```js
  function nextGreaterValues(numbers) {
    const result = new Array(numbers.length).fill(0); // TODO: find and fix the bug
    const stack = [];
    for (let index = 0; index < numbers.length; index += 1) {
      while (stack.length > 0 && numbers[stack[stack.length - 1]] < numbers[index]) {
        result[stack.pop()] = numbers[index];
      }
      stack.push(index);
    }
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Distance Counts Nodes Not Levels

- **Difficulty:** Basic
- **Concepts:** breadth-first search, shortest path in steps, stale counter
- **Problem description:** `shortestSteps(graph, start, goal)` should return the fewest edges on a path from `start` to `goal`, or `-1` if there is none. The graph maps each node to an array of neighbours. The starter overcounts. Fix it.
- **Input:** `graph`, an object of arrays; `start` and `goal`, node names that exist in `graph`.
- **Output:** The fewest steps, `0` if `start` equals `goal`, `-1` if unreachable.
- **Constraints:** At most 1000 nodes; edges are one-way as listed.
- **Example:**

  ```text
  shortestSteps({ A: ['B', 'C'], B: ['D'], C: [], D: [] }, 'A', 'D')  ->  2    (starter returns 3)
  shortestSteps({ A: ['B', 'C'], B: ['D'], C: [], D: [] }, 'A', 'A')  ->  0    (starter returns 0, correct)
  shortestSteps({ A: ['B', 'C'], B: ['D'], C: [], D: [] }, 'D', 'A')  ->  -1   (starter returns -1, correct)
  ```

- **Explanation:** `A -> B -> D` is 2 edges. The starter adds 1 for every node it takes from the queue (A, B, C) instead of once per distance.
- **Hints:**
  - **Hint 1:** Trace the queue for the first example and print `steps` each time a node is removed.
  - **Hint 2:** A node's distance depends on its parent, not on how many nodes came before it.
  - **Hint 3:** When you first add a neighbour, record its distance as the current node's distance plus 1.
- **Starter code:**

  ```js
  function shortestSteps(graph, start, goal) {
    const visited = new Set([start]);
    const queue = [start];
    let steps = 0;
    while (queue.length > 0) {
      const node = queue.shift();
      if (node === goal) {
        return steps;
      }
      for (const neighbour of graph[node]) {
        if (!visited.has(neighbour)) {
          visited.add(neighbour);
          queue.push(neighbour);
        }
      }
      steps += 1; // TODO: find and fix the bug
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Cycle Sends DFS Round and Round

- **Difficulty:** Intermediate
- **Concepts:** depth-first search, visited set, missing base case
- **Problem description:** `canReach(graph, from, to)` should say whether a path exists from `from` to `to` in a directed graph given as an object of neighbour arrays. It works on graphs without cycles, but crashes with a stack overflow when the graph has a cycle and the answer is `false`. Fix it. Keep the three parameters.
- **Input:** `graph`, an object mapping node names to arrays of neighbours; `from` and `to`, node names.
- **Output:** A boolean. A node can reach itself.
- **Constraints:** At most 1000 nodes; cycles are allowed.
- **Example:**

  ```text
  canReach({ A: ['B'], B: ['A'], C: [] }, 'A', 'C')  ->  false   (starter throws)
  canReach({ A: ['B'], B: ['A'], C: [] }, 'A', 'B')  ->  true    (starter returns true, correct)
  ```

- **Explanation:** From `A` the search visits `B`, then `A` again, then `B`, and never stops, because nothing remembers what was visited.
- **Hints:**
  - **Hint 1:** Trace the calls for `A` to `C`: which node repeats?
  - **Hint 2:** Remember visited nodes in a `Set` and skip them.
  - **Hint 3:** Create the set once, inside `canReach`, and let an inner helper function do the recursion using that set.
- **Starter code:**

  ```js
  function canReach(graph, from, to) {
    // TODO: find and fix the bug
    if (from === to) {
      return true;
    }
    for (const next of graph[from]) {
      if (canReach(graph, next, to)) {
        return true;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Lower Bound Stops at the First Hit

- **Difficulty:** Intermediate
- **Concepts:** binary search, early return, duplicates
- **Problem description:** `firstIndexAtLeast(sorted, target)` should return the **smallest** index whose item is at least `target`, or `sorted.length` if there is none. With repeated values it sometimes returns a later index. Fix it.
- **Input:** `sorted`, an ascending array of integers (duplicates allowed); `target`, an integer.
- **Output:** An index from `0` to `sorted.length`.
- **Constraints:** `0 <= sorted.length <= 100000`.
- **Example:**

  ```text
  firstIndexAtLeast([1, 2, 2, 2, 3], 2)  ->  1   (starter returns 2)
  firstIndexAtLeast([1, 3, 5], 4)        ->  2   (starter returns 2, correct)
  firstIndexAtLeast([1, 3], 9)           ->  2   (starter returns 2, correct)
  ```

- **Explanation:** The middle of the first example is index 2, which holds a 2. The starter returns it at once, without checking whether an earlier 2 exists.
- **Hints:**
  - **Hint 1:** Is finding *a* match enough when the question asks for the *first*?
  - **Hint 2:** A match at the middle means the answer is the middle or somewhere to its left.
  - **Hint 3:** Delete the early return; move `left` past items that are too small, otherwise shrink `right` to the middle.
- **Starter code:**

  ```js
  function firstIndexAtLeast(sorted, target) {
    let left = 0;
    let right = sorted.length;
    while (left < right) {
      const middle = Math.floor((left + right) / 2);
      if (sorted[middle] === target) { // TODO: find and fix the bug
        return middle;
      }
      if (sorted[middle] < target) {
        left = middle + 1;
      } else {
        right = middle;
      }
    }
    return left;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Parent Index Formula Is One-Based

- **Difficulty:** Intermediate
- **Concepts:** heap stored in an array, index arithmetic, sift up
- **Problem description:** A min-heap lives in an array where the children of index `i` are `2i + 1` and `2i + 2`. `pushToMinHeap(heap, value)` should add `value` and move it up until its parent is not larger, then return the same array. The starter breaks the heap rule for some inputs. Fix it.
- **Input:** `heap`, a valid min-heap array; `value`, a number.
- **Output:** The same array, now containing `value`, still a valid min-heap.
- **Constraints:** `0 <= heap.length <= 10000`.
- **Example:**

  ```text
  pushToMinHeap([0, 9, 3, 10], 5)  ->  [0, 5, 3, 10, 9]   (starter returns [0, 9, 3, 10, 5])
  pushToMinHeap([], 4)             ->  [4]                (starter returns [4], correct)
  ```

- **Explanation:** The new 5 sits at index 4, whose parent is index 1 (the 9). 5 is smaller, so they swap. The starter looks at index 2 (the 3) and stops.
- **Hints:**
  - **Hint 1:** From the child formulas, work out which indexes are the children of 1.
  - **Hint 2:** Invert them: both `2i + 1` and `2i + 2` must give back `i`.
  - **Hint 3:** Parent of `index` is `floor((index - 1) / 2)`.
- **Starter code:**

  ```js
  function pushToMinHeap(heap, value) {
    heap.push(value);
    let index = heap.length - 1;
    while (index > 0) {
      const parent = Math.floor(index / 2); // TODO: find and fix the bug
      if (heap[parent] <= heap[index]) {
        break;
      }
      const temporary = heap[parent];
      heap[parent] = heap[index];
      heap[index] = temporary;
      index = parent;
    }
    return heap;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Insert Forgets to Return the Node

- **Difficulty:** Intermediate
- **Concepts:** binary search tree, recursion, base case, duplicates
- **Problem description:** A tree node is `{ value, left, right }`. `insertIntoBst(root, value)` should return the root of the tree after inserting `value`; a value already in the tree is ignored. The starter crashes. There are **two bugs**: fix the crash first, then test duplicates. `inOrder` is correct.
- **Input:** `root`, a node or `null`; `value`, a number.
- **Output:** The root of the updated tree.
- **Constraints:** Fewer than 1000 nodes.
- **Example:**

  ```text
  inOrder(insertIntoBst(insertIntoBst(insertIntoBst(null, 5), 3), 8))  ->  [3, 5, 8]   (starter throws)
  inOrder(insertIntoBst(insertIntoBst(insertIntoBst(null, 5), 3), 5))  ->  [3, 5]      (starter throws)
  ```

- **Explanation:** For an empty spot the starter builds a node and drops it, then reads `root.value` of `null`. Once that is fixed, a repeated 5 would go to the right subtree instead of being ignored.
- **Hints:**
  - **Hint 1:** What does the function return when `root` is `null`?
  - **Hint 2:** The recursive calls use the returned node as the new child, so the base case must hand a node back.
  - **Hint 3:** On `null`, return a new node. On an equal value, return `root` unchanged. Otherwise recurse left or right.
- **Starter code:**

  ```js
  function inOrder(root) {
    if (root === null) {
      return [];
    }
    return [...inOrder(root.left), root.value, ...inOrder(root.right)];
  }

  function insertIntoBst(root, value) {
    if (root === null) {
      const node = { value, left: null, right: null }; // TODO: find and fix the bugs
    }
    if (value < root.value) {
      root.left = insertIntoBst(root.left, value);
    } else {
      root.right = insertIntoBst(root.right, value);
    }
    return root;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Valid Only Against the Parent

- **Difficulty:** Intermediate
- **Concepts:** binary search tree validation, bounds, recursion
- **Problem description:** `isValidBst(node)` should return `true` only if the tree is a valid binary search tree: every value in a left subtree is smaller than the node, and every value in a right subtree is larger, **at every level**. The starter only compares each node with its direct children. Fix it.
- **Input:** `node`, the root (`{ value, left, right }`) or `null`.
- **Output:** A boolean; an empty tree is valid.
- **Constraints:** Fewer than 1000 nodes; values are distinct integers.
- **Example:**

  ```text
  isValidBst({ value: 5, left: null, right: { value: 8, left: { value: 3, left: null, right: null }, right: null } })  ->  false   (starter returns true)
  isValidBst({ value: 2, left: { value: 1, left: null, right: null }, right: { value: 3, left: null, right: null } })  ->  true    (starter returns true, correct)
  ```

- **Explanation:** In the first tree, 3 is smaller than its parent 8, which is fine locally. But 3 sits in the **right** subtree of 5, so it must be larger than 5.
- **Hints:**
  - **Hint 1:** Draw the first tree and check 3 against every ancestor.
  - **Hint 2:** Going right makes the node's value a lower limit for everything below; going left makes it an upper limit.
  - **Hint 3:** Use a helper with `low` and `high`; check `low < value < high`; recurse left with `high = value` and right with `low = value`.
- **Starter code:**

  ```js
  function isValidBst(node) {
    // TODO: find and fix the bug
    if (node === null) {
      return true;
    }
    if (node.left !== null && node.left.value >= node.value) {
      return false;
    }
    if (node.right !== null && node.right.value <= node.value) {
      return false;
    }
    return isValidBst(node.left) && isValidBst(node.right);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Find the Input That Fools the Window

- **Difficulty:** Intermediate
- **Concepts:** sliding window, `if` versus `while`, designing a failing test
- **Problem description:** `longestUniqueRunBuggy(text)` should return the length of the longest stretch of neighbouring characters with no repeated character. It is right for most inputs and wrong for some. Write `windowBreaker()` that returns a string of **four letters from `a`, `b`, `c`** on which `longestUniqueRunBuggy` gives the wrong answer. (No string of three or fewer letters can fool it.)
- **Input:** none.
- **Output:** One string of length 4 that breaks the function.
- **Constraints:** Letters `a`, `b` and `c` only.
- **Example:**

  ```text
  longestUniqueRunBuggy('abcabc')  ->  3   (starter returns 3, correct)
  longestUniqueRunBuggy('bb')      ->  1   (starter returns 1, correct)
  ```

- **Explanation:** These inputs work. The bug needs a repeat whose earlier copy is *not* at the window's left edge, so one removal is not enough to clear it.
- **Hints:**
  - **Hint 1:** When a repeat appears, how many characters must leave the window?
  - **Hint 2:** The window must shrink until the repeated character is gone, which may take several steps.
  - **Hint 3:** Try a string where the repeated letter sits one place inside the window, with letters on both sides of the repeat.
- **Starter code:**

  ```js
  function longestUniqueRunBuggy(text) {
    const seen = new Set();
    let left = 0;
    let best = 0;
    for (let right = 0; right < text.length; right += 1) {
      const character = text[right];
      if (seen.has(character)) {
        seen.delete(text[left]);
        left += 1;
      }
      seen.add(character);
      best = Math.max(best, right - left + 1);
    }
    return best;
  }

  function windowBreaker() {
    // TODO: return a four-letter string on which longestUniqueRunBuggy is wrong
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Memo Key Ignores a Parameter

- **Difficulty:** Intermediate
- **Concepts:** memoization, cache key, stale cached value
- **Problem description:** `gridPaths(rows, cols)` counts the ways to walk from the top-left to the bottom-right of a grid moving only right or down. It uses a cache so that each sub-problem is solved once. It gives wrong answers for grids of 3 by 3 and larger. Fix it.
- **Input:** `rows` and `cols`, integers of at least 1.
- **Output:** The number of paths.
- **Constraints:** `1 <= rows, cols <= 15`.
- **Example:**

  ```text
  gridPaths(3, 3)  ->  6   (starter returns 7)
  gridPaths(2, 3)  ->  3   (starter returns 3, correct)
  gridPaths(1, 5)  ->  1   (starter returns 1, correct)
  ```

- **Explanation:** A 3 by 3 grid has 6 paths. The answer for "2 rows left, 2 columns left" is stored under the key `2` and then reused for "2 rows left, 3 columns left", which is a different question.
- **Hints:**
  - **Hint 1:** What does the sub-problem `count(row, col)` depend on?
  - **Hint 2:** The key of a cache must identify **all** the inputs that change the answer.
  - **Hint 3:** Build one text key from both numbers, such as `row` and `col` joined by a comma.
- **Starter code:**

  ```js
  function gridPaths(rows, cols) {
    const memo = new Map();

    function count(row, col) {
      if (row === 1 || col === 1) {
        return 1;
      }
      if (memo.has(row)) { // TODO: find and fix the bug
        return memo.get(row);
      }
      const total = count(row - 1, col) + count(row, col - 1);
      memo.set(row, total);
      return total;
    }

    return count(rows, cols);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Subsets That Change Afterwards

- **Difficulty:** Intermediate
- **Concepts:** backtracking, recording a result, aliasing
- **Problem description:** `subsetsOf(items)` should return every subset of `items`, built by choosing items in order. Every subset in the starter's answer is empty. Fix it.
- **Input:** `items`, an array of distinct numbers.
- **Output:** An array of subsets (arrays), in the order they are first reached by the recursion: the empty subset first, then each subset before the subsets that extend it.
- **Constraints:** `0 <= items.length <= 10`.
- **Example:**

  ```text
  subsetsOf([1, 2])  ->  [[], [1], [1, 2], [2]]   (starter returns [[], [], [], []])
  subsetsOf([])      ->  [[]]                     (starter returns [[]], correct)
  ```

- **Explanation:** The starter stores the working array `current` itself. Backtracking later pops everything from it, so every stored entry (which is the same array) ends up empty.
- **Hints:**
  - **Hint 1:** How many different arrays does the starter ever create?
  - **Hint 2:** What you store must not be changed by later steps.
  - **Hint 3:** Store a copy of `current` at the moment you record it.
- **Starter code:**

  ```js
  function subsetsOf(items) {
    const result = [];
    const current = [];

    function explore(start) {
      result.push(current); // TODO: find and fix the bug
      for (let index = start; index < items.length; index += 1) {
        current.push(items[index]);
        explore(index + 1);
        current.pop();
      }
    }

    explore(0);
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Forgot to Undo the Choice

- **Difficulty:** Intermediate
- **Concepts:** backtracking, state restore, stale flags
- **Problem description:** `permutationsOf(items)` should return every ordering of the items. The starter returns only the first ordering. Fix it.
- **Input:** `items`, an array of distinct numbers.
- **Output:** An array of all orderings, in the order produced by trying items by index.
- **Constraints:** `0 <= items.length <= 7`.
- **Example:**

  ```text
  permutationsOf([1, 2, 3])  ->  [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]   (starter returns [[1, 2, 3]])
  permutationsOf([])         ->  [[]]                                                                 (starter returns [[]], correct)
  ```

- **Explanation:** After the first complete ordering the search steps back, but the `used` flags for the items stay `true`, so no item can ever be chosen again.
- **Hints:**
  - **Hint 1:** Each recursive step *does* three things: mark, add, recurse. What must happen after the recursion?
  - **Hint 2:** The undo must mirror the do. One undo is already there.
  - **Hint 3:** After removing the item from `current`, set its `used` flag back to `false`.
- **Starter code:**

  ```js
  function permutationsOf(items) {
    const result = [];
    const current = [];
    const used = new Array(items.length).fill(false);

    function build() {
      if (current.length === items.length) {
        result.push(current.slice());
        return;
      }
      for (let index = 0; index < items.length; index += 1) {
        if (used[index]) {
          continue;
        }
        used[index] = true;
        current.push(items[index]);
        build();
        current.pop(); // TODO: find and fix the bug
      }
    }

    build();
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Comparator Returns a Boolean

- **Difficulty:** Intermediate
- **Concepts:** comparator contract, multi-key sort, ties
- **Problem description:** `sortByScoreThenName(players)` should return a new array sorted by `score` from highest to lowest, with ties ordered by `name` from A to Z. The starter's comparator returns `true` or `false`, and the result is left in the wrong order. Fix it. The caller's array must not change.
- **Input:** `players`, an array of `{ name, score }` objects with distinct names.
- **Output:** A new sorted array.
- **Constraints:** `0 <= players.length <= 1000`.
- **Example:** (`names(list)` below means `list.map((player) => player.name).join(' ')`)

  ```text
  names(sortByScoreThenName([{ name: 'Cy', score: 5 }, { name: 'Ana', score: 9 }, { name: 'Bo', score: 5 }]))  ->  'Ana Bo Cy'   (starter returns 'Cy Ana Bo')
  names(sortByScoreThenName([{ name: 'Ana', score: 1 }, { name: 'Bo', score: 2 }, { name: 'Cy', score: 3 }]))  ->  'Cy Bo Ana'   (starter returns 'Ana Bo Cy')
  ```

- **Explanation:** A comparator must return a **number**: negative, zero or positive. `true` becomes 1 and `false` becomes 0, so the engine never sees "this one goes first" (a negative). In Node 22 the starter leaves these inputs unchanged.
- **Hints:**
  - **Hint 1:** What are the three answers a comparator must be able to give?
  - **Hint 2:** Compare scores first; only when they are equal compare names.
  - **Hint 3:** If scores differ return `b.score - a.score`; otherwise return -1, 1 or 0 by comparing the names.
- **Starter code:**

  ```js
  function names(list) {
    return list.map((player) => player.name).join(' ');
  }

  function sortByScoreThenName(players) {
    const copy = players.slice();
    // TODO: find and fix the bug
    copy.sort((a, b) => a.score < b.score || (a.score === b.score && a.name > b.name));
    return copy;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Rotation Larger Than the Array

- **Difficulty:** Medium
- **Concepts:** two bugs, mutation of input, modulo, wrap-around
- **Problem description:** `rotateRight(numbers, k)` should return a **new** array where every item has moved `k` places to the right, wrapping the last items round to the front. The caller's array must not change, and `k` may be larger than the array. The starter has **two bugs**. Fix both.
- **Input:** `numbers`, an array; `k`, a non-negative integer.
- **Output:** A new rotated array.
- **Constraints:** `0 <= numbers.length <= 1000`; `0 <= k <= 100000`.
- **Example:**

  ```text
  rotateRight([1, 2, 3, 4, 5], 2)   ->  [4, 5, 1, 2, 3]   (starter returns [4, 5, 1, 2, 3])
  rotateRight([1, 2, 3, 4, 5], 12)  ->  [4, 5, 1, 2, 3]   (starter returns [1, 2, 3, 4, 5])
  (() => { const list = [1, 2, 3, 4, 5]; rotateRight(list, 2); return list; })()  ->  [1, 2, 3, 4, 5]   (starter returns [1, 2, 3])
  ```

- **Explanation:** Rotating by 12 is the same as rotating by `12 % 5 = 2`. The starter's `splice` removes items from the caller's array, and for a large `k` it removes the whole array.
- **Hints:**
  - **Hint 1:** Call it with `k = 12` and also print the original array afterwards.
  - **Hint 2:** Rotating by the array's length changes nothing, so only `k` modulo the length matters. And `splice` changes the array it is called on.
  - **Hint 3:** Handle the empty array first, compute `shift = k % length`, then join `slice(length - shift)` and `slice(0, length - shift)`.
- **Starter code:**

  ```js
  function rotateRight(numbers, k) {
    // TODO: find and fix the two bugs
    const tail = numbers.splice(numbers.length - k, k);
    return tail.concat(numbers);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Trace the Printing Order

- **Difficulty:** Medium
- **Concepts:** reading code, nested loops, `continue`, `break`
- **Problem description:** `loopLog()` fills and returns an array. **Without calling it**, work out what it returns by tracing by hand, then write `predictLoopLog()` that returns that array. Run `loopLog()` afterwards to check your trace. If you were wrong, find the first row of your table that disagreed.
- **Input:** none.
- **Output:** The array that `loopLog()` returns.
- **Constraints:** Predict first, run second.
- **Example:** (the same code with the outer loop stopping at `outer <= 1` would return this)

  ```text
  [11, 13]
  ```

- **Explanation:** `continue` skips the rest of the current inner pass. `break` leaves the inner loop only; the outer loop carries on with its next value.
- **Hints:**
  - **Hint 1:** Make a table with columns `outer`, `inner`, and what happens.
  - **Hint 2:** Decide for each pair whether `continue`, `break` or the push happens.
  - **Hint 3:** Do all three values of `outer`; `break` does not stop the outer loop.
- **Starter code:**

  ```js
  function loopLog() {
    const log = [];
    for (let outer = 1; outer <= 3; outer += 1) {
      for (let inner = 1; inner <= 3; inner += 1) {
        if (inner === 2) {
          continue;
        }
        if (outer === 2 && inner === 3) {
          break;
        }
        log.push(outer * 10 + inner);
      }
    }
    return log;
  }

  function predictLoopLog() {
    // TODO: return the array that loopLog() returns, without calling loopLog
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Trace the Recursive Calls

- **Difficulty:** Medium
- **Concepts:** reading code, recursion, order of events, call stack
- **Problem description:** `recursionLog()` records messages as a recursive function runs. **Without calling it**, work out the list of messages in order, and write `predictRecursionLog()` that returns it. Then run `recursionLog()` to check.
- **Input:** none.
- **Output:** An array of strings in the order the function records them.
- **Constraints:** Predict first, run second.
- **Example:** (for `walk(2)` instead of `walk(3)` the log is as below)

  ```text
  ['open 2', 'leaf 1', 'leaf 0', 'close 2']
  ```

- **Explanation:** `walk(2)` opens, then the first recursive call `walk(1)` finishes completely, then `walk(0)`, and only then does `close 2` happen.
- **Hints:**
  - **Hint 1:** Draw the calls as a tree: `walk(3)` calls `walk(2)` and `walk(1)`.
  - **Hint 2:** The left call finishes completely before the right call starts.
  - **Hint 3:** Write the "open" when entering, the children's logs in order, then "close" when leaving; values 0 and 1 are leaves.
- **Starter code:**

  ```js
  function recursionLog() {
    const log = [];

    function walk(n) {
      if (n <= 1) {
        log.push('leaf ' + n);
        return;
      }
      log.push('open ' + n);
      walk(n - 1);
      walk(n - 2);
      log.push('close ' + n);
    }

    walk(3);
    return log;
  }

  function predictRecursionLog() {
    // TODO: return the array that recursionLog() returns, without calling it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Second Largest That Counts Twins

- **Difficulty:** Medium
- **Concepts:** reading cryptic code, renaming, duplicates, `-Infinity`
- **Problem description:** `secondLargest(a)` should return the second-largest **distinct** value of an array, or `null` if there are fewer than two distinct values. The names are cryptic (`a`, `m`, `s`, `x`). First read it and decide what `m` and `s` mean. It is wrong when the largest value is repeated. Fix it and rename the variables.
- **Input:** `a`, an array of numbers.
- **Output:** The second-largest distinct value, or `null`.
- **Constraints:** `0 <= a.length <= 1000`.
- **Example:**

  ```text
  secondLargest([5, 5, 3])  ->  3      (starter returns 5)
  secondLargest([1, 9, 4])  ->  4      (starter returns 4, correct)
  secondLargest([4])        ->  null   (starter returns null, correct)
  ```

- **Explanation:** The distinct values of `[5, 5, 3]` are 5 and 3, so the second largest is 3. The starter lets the second 5 become `s`.
- **Hints:**
  - **Hint 1:** Trace `[5, 5, 3]` and write down `m` and `s` after each item.
  - **Hint 2:** What should happen to an item equal to the current largest?
  - **Hint 3:** The second value may only be replaced by an item that is bigger than it and smaller than the largest.
- **Starter code:**

  ```js
  function secondLargest(a) {
    let m = -Infinity;
    let s = -Infinity;
    for (const x of a) {
      if (x > m) {
        s = m;
        m = x;
      } else if (x > s) { // TODO: find and fix the bug
        s = x;
      }
    }
    return s === -Infinity ? null : s;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Expired Index Stays in the Deque

- **Difficulty:** Medium
- **Concepts:** monotonic queue, sliding window maximum, stale state
- **Problem description:** `windowMaximums(numbers, k)` should return the maximum of every window of `k` neighbouring items, using a deque (an array here) of indexes whose values decrease from front to back. The first window is right but later windows repeat an old maximum. Fix it.
- **Input:** `numbers`, an array of numbers; `k`, the window size.
- **Output:** An array with one maximum per window, left to right.
- **Constraints:** `1 <= k <= numbers.length <= 100000`.
- **Example:**

  ```text
  windowMaximums([5, 1, 2, 3], 2)  ->  [5, 2, 3]   (starter returns [5, 5, 5])
  windowMaximums([4], 1)           ->  [4]         (starter returns [4], correct)
  ```

- **Explanation:** The window `[1, 2]` no longer contains the 5 at index 0, yet the starter still reads it from the front of the deque.
- **Hints:**
  - **Hint 1:** At index 2 with `k = 2`, which indexes are still inside the window?
  - **Hint 2:** The front of the deque may have slid out of the window.
  - **Hint 3:** Before reading the answer, if the front index is at most `index - k`, remove it from the front.
- **Starter code:**

  ```js
  function windowMaximums(numbers, k) {
    const result = [];
    const deque = [];
    for (let index = 0; index < numbers.length; index += 1) {
      while (deque.length > 0 && numbers[deque[deque.length - 1]] <= numbers[index]) {
        deque.pop();
      }
      deque.push(index);
      // TODO: find and fix the bug
      if (index >= k - 1) {
        result.push(numbers[deque[0]]);
      }
    }
    return result;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Island Counter Crashes at the Border

- **Difficulty:** Medium
- **Concepts:** grid search, bounds check order, mutation of input
- **Problem description:** `countIslands(grid)` counts groups of `1` cells that touch up, down, left or right (an island) in a grid of `0` and `1`. The starter crashes when a search reaches the top or bottom edge, and it also destroys the grid it was given. Fix **both**: the grid must be unchanged afterwards.
- **Input:** `grid`, a rectangular array of arrays containing `0` and `1`.
- **Output:** The number of islands.
- **Constraints:** `0 <= grid.length <= 50`; rows have equal length.
- **Example:**

  ```text
  countIslands([[1, 0], [0, 1]])  ->  2   (starter throws)
  (() => { const grid = [[1, 1], [0, 1]]; countIslands(grid); return grid; })()  ->  [[1, 1], [0, 1]]   (starter throws)
  ```

- **Explanation:** From the cell `[0][0]` the search steps up to row -1. `grid[-1]` is `undefined`, and reading a column of `undefined` throws. After that is fixed, marking cells as `0` would still change the caller's grid.
- **Hints:**
  - **Hint 1:** Check the row and column limits **before** reading `grid[row][col]`.
  - **Hint 2:** Keep a separate record of visited cells instead of writing to the grid.
  - **Hint 3:** Use a `Set` of keys like `row + ',' + col`; return early on out-of-range, visited or water cells.
- **Starter code:**

  ```js
  function countIslands(grid) {
    let islands = 0;

    function sink(row, col) {
      if (grid[row][col] !== 1) { // TODO: find and fix both bugs
        return;
      }
      grid[row][col] = 0;
      sink(row + 1, col);
      sink(row - 1, col);
      sink(row, col + 1);
      sink(row, col - 1);
    }

    for (let row = 0; row < grid.length; row += 1) {
      for (let col = 0; col < grid[row].length; col += 1) {
        if (grid[row][col] === 1) {
          islands += 1;
          sink(row, col);
        }
      }
    }
    return islands;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Zero Fill Makes Coins Free

- **Difficulty:** Medium
- **Concepts:** dynamic programming table, initial values, unreachable amounts
- **Problem description:** `minCoinsNeeded(coins, amount)` returns the fewest coins that add up to `amount` (each coin value may be used any number of times), or `-1` if that is impossible. The starter always answers `0`. It has **two bugs**. Fix both.
- **Input:** `coins`, an array of positive integers; `amount`, a non-negative integer.
- **Output:** The fewest coins, `0` for amount 0, or `-1`.
- **Constraints:** `1 <= coins.length <= 12`; `0 <= amount <= 10000`.
- **Example:**

  ```text
  minCoinsNeeded([1, 2, 5], 11)  ->  3    (starter returns 0)
  minCoinsNeeded([2], 3)         ->  -1   (starter returns 0)
  minCoinsNeeded([5], 0)         ->  0    (starter returns 0, correct)
  ```

- **Explanation:** 11 = 5 + 5 + 1, three coins. With every table entry starting at 0, `Math.min` can never find anything smaller than a free amount of 0 coins.
- **Hints:**
  - **Hint 1:** What does a table entry mean before you have found a way to make that amount?
  - **Hint 2:** "Not yet possible" should lose every `min` comparison. Only amount 0 starts at 0.
  - **Hint 3:** Fill with `Infinity`, set entry 0 to 0, and at the end turn `Infinity` into `-1`.
- **Starter code:**

  ```js
  function minCoinsNeeded(coins, amount) {
    const best = new Array(amount + 1).fill(0); // TODO: find and fix both bugs
    for (let total = 1; total <= amount; total += 1) {
      for (const coin of coins) {
        if (coin <= total) {
          best[total] = Math.min(best[total], best[total - coin] + 1);
        }
      }
    }
    return best[amount];
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Version 1.10 Is Older Than 1.9?

- **Difficulty:** Medium
- **Concepts:** coercion, comparing text and numbers, parsing
- **Problem description:** `compareVersions(first, second)` compares version texts such as `'1.10'` and `'1.9'` part by part. It returns `-1` if `first` is older, `1` if newer and `0` if equal. A missing part counts as `0`, so `'2'` equals `'2.0'`. The starter says `1.10` is older than `1.9`. Fix it.
- **Input:** `first` and `second`, texts of whole numbers separated by dots.
- **Output:** `-1`, `0` or `1`.
- **Constraints:** At most 5 parts each; each part is at most 4 digits.
- **Example:**

  ```text
  compareVersions('1.10', '1.9')  ->  1    (starter returns -1)
  compareVersions('1.9', '1.10')  ->  -1   (starter returns 1)
  compareVersions('2.0', '2')     ->  0    (starter returns 0, correct)
  ```

- **Explanation:** The parts 10 and 9 are numbers, and 10 is larger. As text, `'10' < '9'` because `'1'` comes before `'9'`.
- **Hints:**
  - **Hint 1:** What type does `split('.')` produce?
  - **Hint 2:** Compare numbers with numbers.
  - **Hint 3:** Convert each part with `Number` (a missing part becomes 0) before the two comparisons.
- **Starter code:**

  ```js
  function compareVersions(first, second) {
    const firstParts = first.split('.');
    const secondParts = second.split('.');
    const length = Math.max(firstParts.length, secondParts.length);
    for (let index = 0; index < length; index += 1) {
      const left = firstParts[index] || '0'; // TODO: find and fix the bug
      const right = secondParts[index] || '0';
      if (left < right) {
        return -1;
      }
      if (left > right) {
        return 1;
      }
    }
    return 0;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Negative Keys Pick Bucket Minus Two

- **Difficulty:** Medium
- **Concepts:** hash table, modulo of negatives, `-0`
- **Problem description:** A hash table stores integer keys in `size` buckets. `bucketIndex(key, size)` must always return a whole number from `0` to `size - 1`. For negative keys the starter returns a negative index (or `-0`), so `putKey` crashes. Fix `bucketIndex`. The result must be a plain `0`, not `-0`.
- **Input:** `key`, an integer (possibly negative); `size`, an integer of at least 1.
- **Output:** An integer from `0` to `size - 1`.
- **Constraints:** `-1000000 <= key <= 1000000`; `1 <= size <= 1000`.
- **Example:**

  ```text
  bucketIndex(12, 5)   ->  2    (starter returns 2, correct)
  bucketIndex(-7, 5)   ->  3    (starter returns -2)
  bucketIndex(-5, 5)   ->  0    (starter returns -0)
  ```

- **Explanation:** In JavaScript the remainder takes the sign of the left number, so `-7 % 5` is `-2`. `buckets[-2]` does not exist. `-5 % 5` is `-0`.
- **Hints:**
  - **Hint 1:** Print `-7 % 5` and `-5 % 5`.
  - **Hint 2:** Add `size` to move a negative remainder into range, then take the remainder again.
  - **Hint 3:** Compute `((key % size) + size) % size`; check that `-5` gives a plain 0.
- **Starter code:**

  ```js
  function bucketIndex(key, size) {
    return key % size; // TODO: find and fix the bug
  }

  function putKey(buckets, key) {
    buckets[bucketIndex(key, buckets.length)].push(key);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Hunt the Bug Through the Pipeline

- **Difficulty:** Medium
- **Concepts:** pipeline debugging, bisecting stages, coercion, edge cases, denominator
- **Problem description:** `summarizeScores(texts)` takes records like `'Ana:80'` and returns the average of the **valid** scores, rounded to one decimal place (`0` if there are none). A score is valid if it is a whole number from 0 to 100; blanks (`'Bo:'`) and non-numbers (`'Cy:abc'`) are ignored. The result is far too large. There are **three bugs** in two of the three stages. Check each stage on one small input to find them.
- **Input:** `texts`, an array of strings of the form `name:score`.
- **Output:** The rounded average of the valid scores, or `0`.
- **Constraints:** `0 <= texts.length <= 1000`; every text contains one colon.
- **Example:**

  ```text
  summarizeScores(['Ana:80', 'Bo:90'])                          ->  85   (starter returns 4045)
  summarizeScores(['Ana:80', 'Bo:', 'Cy:abc', 'Di:100'])        ->  90   (starter returns 20025)
  summarizeScores(['Cy:abc'])                                   ->  0    (starter returns 0, correct)
  ```

- **Explanation:** In the second example the valid scores are 80 and 100, so the average is 90.
- **Hints:**
  - **Hint 1:** Test `parseRecord`, then `isValidRecord`, then the last step, each with one small input.
  - **Hint 2:** `Number('')` is 0. Also ask what type `record.score` has when the total is built, and what the average divides by.
  - **Hint 3:** Reject the empty text explicitly; convert with `Number` when adding; divide by the number of **valid** records.
- **Starter code:**

  ```js
  function parseRecord(text) {
    const parts = text.split(':');
    return { name: parts[0], score: parts[1] };
  }

  function isValidRecord(record) {
    const score = Number(record.score);
    return score >= 0 && score <= 100;
  }

  function summarizeScores(texts) {
    const records = texts.map(parseRecord);
    const valid = records.filter(isValidRecord);
    let total = 0;
    for (const record of valid) {
      total += record.score;
    }
    // TODO: find and fix the three bugs
    return valid.length === 0 ? 0 : Math.round((total / texts.length) * 10) / 10;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

- [ ] I reproduced each bug before I changed any code.
- [ ] I traced at least ten starters by hand before running them.
- [ ] I can name the bug family for every problem I solved.
- [ ] I fixed causes, not symptoms: no special cases for the example inputs.
- [ ] I re-ran the empty, one-item and duplicate inputs after each fix.
- [ ] I can find the faulty stage of a pipeline by checking each stage.

## Solutions and Explanations

### Solution 01: The Skipped Last Seat

```js
const assert = require('node:assert/strict');

function countAbove(numbers, limit) {
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    if (numbers[index] > limit) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countAbove([5, 9, 2, 7], 4), 3);
assert.equal(countAbove([8], 3), 1);
assert.equal(countAbove([], 3), 0);
assert.equal(countAbove([4, 4], 4), 0); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** Symptom: the answer is short by one when the last item qualifies. Shrinking to `[8]` gives 0, so the loop body never runs for the only item. With one item, `length - 1` is 0 and `index < 0` is false. The last valid index is `length - 1`, so the loop must use `index < numbers.length`.

**Dry run (call `countAbove([5, 9, 2, 7], 4)`):**

| Step | index | numbers[index] | > 4 | count |
|---|---|---|---|---|
| 1 | 0 | 5 | yes | 1 |
| 2 | 1 | 9 | yes | 2 |
| 3 | 2 | 2 | no | 2 |
| 4 | 3 | 7 | yes | 3 |

The starter stops after step 3.

**Time complexity:** O(n), n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array returns 0; items equal to the limit are not counted.

**Additional test:** `countAbove([4, 4], 4)` returns `0`.

### Solution 02: Largest of Negatives

```js
const assert = require('node:assert/strict');

function largestValue(numbers) {
  let best = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    if (numbers[index] > best) {
      best = numbers[index];
    }
  }
  return best;
}

assert.equal(largestValue([-4, -2, -9]), -2);
assert.equal(largestValue([3, 8, 1]), 8);
assert.equal(largestValue([-7]), -7);
assert.equal(largestValue([-1, -1]), -1); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** Symptom: `0` is returned for an all-negative list. The result `0` is not even in the input, which says the starting value leaked into the answer. A running maximum must start from a real item, because only real items are candidates. Start with the first item and compare from the second onward.

**Dry run (call `largestValue([-4, -2, -9])`):**

| Step | index | numbers[index] | best |
|---|---|---|---|
| start | | | -4 |
| 1 | 1 | -2 (greater) | -2 |
| 2 | 2 | -9 (not greater) | -2 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item returns that item; all-equal lists return the shared value. (`-Infinity` as a start also works.)

**Additional test:** `largestValue([-1, -1])` returns `-1`.

### Solution 03: Sorted Copy Spoils the Original

```js
const assert = require('node:assert/strict');

function sortedAscending(numbers) {
  const copy = numbers.slice();
  return copy.sort((a, b) => a - b);
}

assert.deepEqual(sortedAscending([3, 1, 2]), [1, 2, 3]);
const list = [3, 1, 2];
sortedAscending(list);
assert.deepEqual(list, [3, 1, 2]);
assert.deepEqual(sortedAscending([]), []);
assert.deepEqual(sortedAscending([2, 2, 1]), [1, 2, 2]); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Symptom: the returned order is right but the caller's list is changed afterwards. Logging the caller's list after the call exposes it. Cause: `numbers.sort` sorts the array in place, and the parameter is the caller's own array. The fix is to copy first with `slice()` and sort the copy.

**Dry run (call `sortedAscending([3, 1, 2])`):**

| Step | numbers | copy |
|---|---|---|
| start | 3, 1, 2 | not yet made |
| after `slice()` | 3, 1, 2 | 3, 1, 2 |
| after `sort` | 3, 1, 2 | 1, 2, 3 |

**Time complexity:** O(n log n) for the sort, n is the length.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty array returns a new empty array.

**Additional test:** `sortedAscending([2, 2, 1])` returns `[1, 2, 2]`.

### Solution 04: Default Sort Puts 10 Before 9

```js
const assert = require('node:assert/strict');

function sortNumbersAscending(numbers) {
  const copy = numbers.slice();
  return copy.sort((a, b) => a - b);
}

assert.deepEqual(sortNumbersAscending([10, 9, 1]), [1, 9, 10]);
assert.deepEqual(sortNumbersAscending([5, 3]), [3, 5]);
assert.deepEqual(sortNumbersAscending([]), []);
assert.deepEqual(sortNumbersAscending([-5, -10, 3]), [-10, -5, 3]); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Symptom: right for `[5, 3]`, wrong for `[10, 9, 1]`. Shrinking shows the failure needs numbers with different digit counts, which points at text comparison. Cause: the default `sort` turns items into text, and `'10'` comes before `'9'` because `'1'` comes before `'9'`. A comparator `(a, b) => a - b` returns a number whose sign decides the order.

**Dry run (comparisons for `[10, 9]`):**

| Step | a | b | a - b | decision |
|---|---|---|---|---|
| 1 | 9 | 10 | -1 | 9 first |
| result | | | | 9, 10 |

(The engine chooses which pairs to compare; the sign of `a - b` decides each one.)

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** Negative numbers, empty input.

**Additional test:** `sortNumbersAscending([-5, -10, 3])` returns `[-10, -5, 3]`.

### Solution 05: Quantities That Glue Together

```js
const assert = require('node:assert/strict');

function totalQuantity(quantities) {
  let total = 0;
  for (const quantity of quantities) {
    total += Number(quantity);
  }
  return total;
}

assert.equal(totalQuantity(['2', '3', '4']), 9);
assert.equal(totalQuantity(['', '5']), 5);
assert.equal(totalQuantity([]), 0);
assert.equal(totalQuantity(['1000', '1']), 1001); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** Symptom: a text such as `'0234'` comes back instead of a number. Logging `typeof total` after the first pass shows `'string'`. Cause: when one side of `+` is text, JavaScript joins instead of adding. Convert each value with `Number` before adding; `Number('')` is `0`, which matches the rule for blanks.

**Dry run (call `totalQuantity(['', '5'])`):**

| Step | quantity | Number(quantity) | total |
|---|---|---|---|
| start | | | 0 |
| 1 | '' | 0 | 0 |
| 2 | '5' | 5 | 5 |

**Time complexity:** O(n), n is the number of texts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0; blanks count as 0.

**Additional test:** `totalQuantity(['1000', '1'])` returns `1001`.

### Solution 06: Shadowed Even Total

```js
const assert = require('node:assert/strict');

function sumEvenNumbers(numbers) {
  let total = 0;
  for (const value of numbers) {
    if (value % 2 === 0) {
      total += value;
    }
  }
  return total;
}

assert.equal(sumEvenNumbers([1, 2, 3, 4]), 6);
assert.equal(sumEvenNumbers([1, 3]), 0);
assert.equal(sumEvenNumbers([]), 0);
assert.equal(sumEvenNumbers([-2, 6]), 4); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Symptom: always `0`, even when evens exist. Printing `total` inside the `if` shows 2, then 4, while the returned `total` stays 0: there are two variables. The inner `let total` lives only inside the braces and hides the outer one, so the outer is never updated. Delete the inner declaration.

**Dry run (call `sumEvenNumbers([1, 2, 3, 4])`):**

| Step | value | even? | total |
|---|---|---|---|
| start | | | 0 |
| 1 | 1 | no | 0 |
| 2 | 2 | yes | 2 |
| 3 | 3 | no | 2 |
| 4 | 4 | yes | 6 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No evens, empty input, negative evens (`-2 % 2` is `-0`, and `-0 === 0` is true).

**Additional test:** `sumEvenNumbers([-2, 6])` returns `4`.

### Solution 07: Allowed After the First Check

```js
const assert = require('node:assert/strict');

function allPositive(numbers) {
  for (const value of numbers) {
    if (value <= 0) {
      return false;
    }
  }
  return true;
}

assert.equal(allPositive([3, -1, 5]), false);
assert.equal(allPositive([]), true);
assert.equal(allPositive([1, 2]), true);
assert.equal(allPositive([0]), false); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Symptom: `[3, -1, 5]` gives `true`. Tracing shows the function returns at the first item, 3, before it meets `-1`. One positive item does not prove that all are positive, but one non-positive item does disprove it. So return `false` early for a counter-example, and `true` only after every item has passed.

**Dry run (call `allPositive([3, -1, 5])`):**

| Step | value | value <= 0 | action |
|---|---|---|---|
| 1 | 3 | no | continue |
| 2 | -1 | yes | return `false` |

**Time complexity:** O(n), stops early on a counter-example.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list is `true` (nothing breaks the rule); zero is not positive.

**Additional test:** `allPositive([0])` returns `false`.

### Solution 08: Average of Nothing

```js
const assert = require('node:assert/strict');

function averageOf(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let total = 0;
  for (const value of numbers) {
    total += value;
  }
  return total / numbers.length;
}

assert.equal(averageOf([2, 4, 9]), 5);
assert.equal(averageOf([]), 0);
assert.equal(averageOf([7]), 7);
assert.equal(averageOf([-2, 2]), 0); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** Symptom: `NaN` for `[]`. A `NaN` almost always comes from `0 / 0`, an undefined number, or arithmetic on `undefined`. Here total and length are both 0. The specification defines the empty case, so check it first and return 0 before the division.

**Dry run (call `averageOf([])`):**

| Step | numbers.length | action | result |
|---|---|---|---|
| 1 | 0 | `length === 0` is true | return 0 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array; negative values that cancel to `0` (`-2 + 2` gives `0`, and `0 / 2` is `0`).

**Additional test:** `averageOf([-2, 2])` returns `0`.

### Solution 09: The List That Never Empties

```js
const assert = require('node:assert/strict');

function evensOf(numbers) {
  const found = [];
  for (const value of numbers) {
    if (value % 2 === 0) {
      found.push(value);
    }
  }
  return found;
}

assert.deepEqual(evensOf([1, 2, 3, 4]), [2, 4]);
evensOf([2, 3]);
assert.deepEqual(evensOf([4, 6]), [4, 6]);
assert.deepEqual(evensOf([]), []);
assert.deepEqual(evensOf([5]), []); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Symptom: a call returns more items than its own input holds, and the same call gives different results as the program runs. A function whose answer depends on earlier calls is keeping state outside itself. `found` was created once, when the file loaded. State that belongs to one call must be created inside that call, so each call starts empty.

**Dry run (two calls):**

| Step | call | found at the start | returns |
|---|---|---|---|
| 1 | `evensOf([2, 3])` | [] | [2] |
| 2 | `evensOf([4, 6])` | [] (new array) | [4, 6] |

**Time complexity:** O(n).

**Space complexity:** O(n) for the returned array; O(1) otherwise.

**Edge cases:** Empty input and all-odd input return a new empty array.

**Additional test:** `evensOf([5])` returns `[]`.

### Solution 10: Countdown Total Forever

```js
const assert = require('node:assert/strict');

function countdownTotal(n) {
  if (n <= 0) {
    return 0;
  }
  return n + countdownTotal(n - 1);
}

assert.equal(countdownTotal(4), 10);
assert.equal(countdownTotal(0), 0);
assert.equal(countdownTotal(1), 1);
assert.equal(countdownTotal(100), 5050); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Symptom: `RangeError: Maximum call stack size exceeded` for `0`. A stack overflow means the recursion never reached a stopping rule. Tracing from 0: the inputs are 0, -1, -2 and so on, and none equals 1. The base case must cover the **smallest** valid input, so stop at `n <= 0` and return 0. Then `countdownTotal(1)` is `1 + 0`.

**Dry run (call `countdownTotal(2)`):**

| Step | call | returns |
|---|---|---|
| 1 | `countdownTotal(2)` | waits for `2 + countdownTotal(1)` |
| 2 | `countdownTotal(1)` | waits for `1 + countdownTotal(0)` |
| 3 | `countdownTotal(0)` | 0 (base case) |
| 4 | back in call 1 | 1 + 0 = 1 |
| 5 | back in call 2 | 2 + 1 = 3 |

**Time complexity:** O(n), n calls.

**Space complexity:** O(n) for the call stack.

**Edge cases:** `0` returns `0`; negative input also stops (`n <= 0`).

**Additional test:** `countdownTotal(100)` returns `5050`.

### Solution 11: Equal Neighbours Slip Through

```js
const assert = require('node:assert/strict');

function isStrictlyIncreasing(numbers) {
  for (let index = 1; index < numbers.length; index += 1) {
    if (numbers[index] <= numbers[index - 1]) {
      return false;
    }
  }
  return true;
}

assert.equal(isStrictlyIncreasing([1, 2, 2, 3]), false);
assert.equal(isStrictlyIncreasing([1, 2, 3]), true);
assert.equal(isStrictlyIncreasing([]), true);
assert.equal(isStrictlyIncreasing([5, 5]), false); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** Symptom: a list with a repeat passes. Shrinking `[1, 2, 2, 3]` to `[2, 2]` still fails, so the equal pair is the trigger. The specification says "greater than", so the pair is bad when the current item is *not* greater, that is, `<=` the previous. The starter's `<` rejects only decreasing pairs.

**Dry run (call `isStrictlyIncreasing([2, 2])`):**

| Step | index | numbers[index] | numbers[index - 1] | `<=` | action |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | true | return `false` |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item lists are `true` because the loop never runs.

**Additional test:** `isStrictlyIncreasing([5, 5])` returns `false`.

### Solution 12: Binary Search Misses the Last Item

```js
const assert = require('node:assert/strict');

function indexInSorted(sorted, target) {
  let left = 0;
  let right = sorted.length - 1;
  while (left <= right) {
    const middle = Math.floor((left + right) / 2);
    if (sorted[middle] === target) {
      return middle;
    }
    if (sorted[middle] < target) {
      left = middle + 1;
    } else {
      right = middle - 1;
    }
  }
  return -1;
}

assert.equal(indexInSorted([1, 3, 5], 5), 2);
assert.equal(indexInSorted([1, 3, 5], 3), 1);
assert.equal(indexInSorted([7], 7), 0);
assert.equal(indexInSorted([], 7), -1);
assert.equal(indexInSorted([1, 3, 5, 7], 1), 0); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** Symptom: `-1` for a value that is present, typically at an end. Shrinking gives `[7]`: the range is `0..0`, one item, and the loop never tests it. When both ends are inclusive, `left === right` still holds one candidate, so the loop must continue while `left <= right`. Each pass halves the range, so it ends.

**Dry run (call `indexInSorted([1, 3, 5], 5)`):**

| Step | left | right | middle | sorted[middle] | action |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | 3 | too small, `left = 2` |
| 2 | 2 | 2 | 2 | 5 | found, return 2 |

**Time complexity:** O(log n), n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array (`right` is -1, loop skipped); one item; target at either end.

**Additional test:** `indexInSorted([1, 3, 5, 7], 1)` returns `0`.

### Solution 13: Right Pointer Starts Past the End

```js
const assert = require('node:assert/strict');

function isPalindromeWord(word) {
  let left = 0;
  let right = word.length - 1;
  while (left < right) {
    if (word[left] !== word[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

assert.equal(isPalindromeWord('noon'), true);
assert.equal(isPalindromeWord('abc'), false);
assert.equal(isPalindromeWord(''), true);
assert.equal(isPalindromeWord('level'), true); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Symptom: real palindromes return `false`. Logging the two characters compared on the first pass prints `n undefined`, so `right` points off the end. Valid indexes run from `0` to `length - 1`; the starter began at `length`. Starting `right` at `word.length - 1` makes the first pair `'n'` and `'n'`.

**Dry run (call `isPalindromeWord('noon')`):**

| Step | left | right | word[left] | word[right] | action |
|---|---|---|---|---|---|
| 1 | 0 | 3 | n | n | equal, move both |
| 2 | 1 | 2 | o | o | equal, move both |
| 3 | 2 | 1 | | | `left < right` false, return `true` |

**Time complexity:** O(n), n is the word length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty string (`right` is -1, loop skipped, `true`); odd length (middle letter never compared).

**Additional test:** `isPalindromeWord('level')` returns `true`.

### Solution 14: One Element Used Twice

```js
const assert = require('node:assert/strict');

function hasPairWithSum(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

assert.equal(hasPairWithSum([1, 4, 6], 8), false);
assert.equal(hasPairWithSum([1, 4, 7], 8), true);
assert.equal(hasPairWithSum([4], 8), false);
assert.equal(hasPairWithSum([4, 4], 8), true); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** Symptom: `true` where only one item doubled reaches the target. Shrinking to `[4]` with target 8 still fails, and the trace shows `left === right === 0`. A pair needs two positions, so the pointers must stay apart: loop while `left < right`. Equal values at two different positions, as in `[4, 4]`, still count.

**Dry run (call `hasPairWithSum([1, 4, 6], 8)`):**

| Step | left | right | sum | action |
|---|---|---|---|---|
| 1 | 0 | 2 | 7 | too small, `left = 1` |
| 2 | 1 | 2 | 10 | too big, `right = 1` |
| 3 | 1 | 1 | | `left < right` false, return `false` |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays return `false`; a repeated value counts when it occupies two positions.

**Additional test:** `hasPairWithSum([4, 4], 8)` returns `true`.

### Solution 15: Window of the Wrong Size

```js
const assert = require('node:assert/strict');

function maxWindowSum(numbers, k) {
  let windowSum = 0;
  for (let index = 0; index < k; index += 1) {
    windowSum += numbers[index];
  }
  let best = windowSum;
  for (let right = k; right < numbers.length; right += 1) {
    windowSum += numbers[right] - numbers[right - k];
    best = Math.max(best, windowSum);
  }
  return best;
}

assert.equal(maxWindowSum([1, 2, 3, 4], 2), 7);
assert.equal(maxWindowSum([5], 1), 5);
assert.equal(maxWindowSum([-3, -1, -2], 2), -3);
assert.equal(maxWindowSum([2, 2, 2], 3), 6); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Symptom: totals too big, and `NaN` when `k` equals the length. A `NaN` means arithmetic on `undefined`, so some index went past the end. The first loop used `index <= k`, adding `k + 1` items. The first window is indexes `0` to `k - 1`. After it, each step adds the entering item and removes the leaving one.

**Dry run (call `maxWindowSum([1, 2, 3, 4], 2)`):**

| Step | right | windowSum | best |
|---|---|---|---|
| first window (1 + 2) | | 3 | 3 |
| 1 | 2 | 3 + 3 - 1 = 5 | 5 |
| 2 | 3 | 5 + 4 - 2 = 7 | 7 |

**Time complexity:** O(n), n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k` equals the length (only the first window); all-negative numbers (best starts from a real window sum, not `0`).

**Additional test:** `maxWindowSum([2, 2, 2], 3)` returns `6`.

### Solution 16: Range Sum Off by One Index

```js
const assert = require('node:assert/strict');

function buildPrefix(numbers) {
  const prefix = [0];
  for (const value of numbers) {
    prefix.push(prefix[prefix.length - 1] + value);
  }
  return prefix;
}

function rangeSum(prefix, left, right) {
  return prefix[right + 1] - prefix[left];
}

const prefix = buildPrefix([2, 4, 6, 8]);
assert.deepEqual(prefix, [0, 2, 6, 12, 20]);
assert.equal(rangeSum(prefix, 1, 2), 10);
assert.equal(rangeSum(prefix, 0, 0), 2);
assert.equal(rangeSum(prefix, 0, 3), 20); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Symptom: results too small by exactly the last item of the range. Checking one item, `rangeSum(prefix, 0, 0)`, gives `0 - 0`, not 2. Cause: `prefix[i]` is the sum of the first `i` items, so it does **not** include the item at index `i`. The total through index `right` lives at `prefix[right + 1]`. Subtract `prefix[left]`, the total before the range.

**Dry run (call `rangeSum([0, 2, 6, 12, 20], 1, 2)`):**

| Step | expression | value |
|---|---|---|
| through right | `prefix[3]` | 12 |
| before left | `prefix[1]` | 2 |
| result | 12 - 2 | 10 |

**Time complexity:** O(1) per query; building the prefix array is O(n).

**Space complexity:** O(1) auxiliary per query.

**Edge cases:** A single item (`left === right`); the full range.

**Additional test:** `rangeSum(prefix, 0, 3)` returns `20`.

### Solution 17: Find the Input That Breaks the Brackets

```js
const assert = require('node:assert/strict');

function isBalancedBuggy(text) {
  const stack = [];
  for (const character of text) {
    if (character === '(') {
      stack.push(character);
    } else if (character === ')') {
      if (stack.length === 0) {
        return false;
      }
      stack.pop();
    }
  }
  return true;
}

function isBalanced(text) {
  let open = 0;
  for (const character of text) {
    if (character === '(') {
      open += 1;
    } else if (character === ')') {
      if (open === 0) {
        return false;
      }
      open -= 1;
    }
  }
  return open === 0;
}

function bracketCounterexample() {
  return '(';
}

const example = bracketCounterexample();
assert.notEqual(isBalancedBuggy(example), isBalanced(example));
assert.equal(isBalancedBuggy(''), isBalanced('')); // no empty-string counterexample
assert.equal(isBalancedBuggy(')'), isBalanced(')')); // ')' is handled correctly
assert.equal(isBalancedBuggy('(())'), true);
assert.equal(isBalancedBuggy('())'), false);
console.log('Solution 17: all tests passed');
```

**Approach:** Strategy: try inputs in order of length and compare with the answer worked out by hand. The empty string and `')'` are handled correctly (the stack check rejects an extra `)`). `'('` is wrong: it pushes, never pops, and the function returns `true` although a bracket is still open. The missing check is "stack is empty at the end". `isBalanced` adds it (here with a counter).

**Dry run (call isBalancedBuggy on a lone open bracket):**

| Step | character | stack after | action |
|---|---|---|---|
| 1 | `(` | `(` | push |
| end | | `(` | loop over, returns `true` (wrong: should be `false`) |

**Time complexity:** O(n) for either checker, n is the string length.

**Space complexity:** O(n) auxiliary for the buggy stack; O(1) for the counter version.

**Edge cases:** `''` is balanced; `')'` is unbalanced and the buggy version already says so.

**Additional test:** `isBalancedBuggy('())')` returns `false` (also asserted above).

### Solution 18: Queue Skips Its First Customer

```js
const assert = require('node:assert/strict');

class TicketQueue {
  constructor() {
    this.items = [];
    this.head = 0;
  }

  enqueue(item) {
    this.items.push(item);
  }

  dequeue() {
    if (this.head >= this.items.length) {
      return undefined;
    }
    const front = this.items[this.head];
    this.head += 1;
    return front;
  }
}

const queue = new TicketQueue();
queue.enqueue('Ana');
queue.enqueue('Bo');
assert.equal(queue.dequeue(), 'Ana');
assert.equal(queue.dequeue(), 'Bo');
assert.equal(queue.dequeue(), undefined);
queue.enqueue('Cy'); // additional test
assert.equal(queue.dequeue(), 'Cy');
console.log('Solution 18: all tests passed');
```

**Approach:** Symptom: the first `dequeue` returns the second customer. A one-customer queue returns `undefined`, so the function reads one place too far. Cause: `head` was moved before the read. Read the front into a variable first, then move `head`, then return the saved value. The guard against an empty queue stays first.

**Dry run (queue holds Ana, Bo):**

| Step | head before | front | head after | returns |
|---|---|---|---|---|
| dequeue 1 | 0 | Ana | 1 | Ana |
| dequeue 2 | 1 | Bo | 2 | Bo |
| dequeue 3 | 2 | (empty check) | 2 | undefined |

**Time complexity:** O(1) per operation.

**Space complexity:** O(n) total for stored items; consumed items are not freed in this version.

**Edge cases:** Empty queue; enqueue after the queue emptied.

**Additional test:** Enqueueing `'Cy'` after emptying then dequeuing returns `'Cy'`.

### Solution 19: List Length Crashes on Empty

```js
const assert = require('node:assert/strict');

function listLength(head) {
  let count = 0;
  let current = head;
  while (current !== null) {
    count += 1;
    current = current.next;
  }
  return count;
}

assert.equal(listLength({ value: 1, next: { value: 2, next: null } }), 2);
assert.equal(listLength(null), 0);
assert.equal(listLength({ value: 9, next: null }), 1);
assert.equal(listLength({ value: 1, next: { value: 2, next: { value: 3, next: null } } }), 3); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Two symptoms, one cause. The count is short by one: the loop stops *at* the last node (its `next` is `null`) without counting it. An empty list throws `TypeError` because `null.next` does not exist. Both come from testing `current.next`. Test the node itself: `current !== null` means "there is a node to count".

**Dry run (call `listLength` on a list of two nodes):**

| Step | current | count |
|---|---|---|
| start | node 1 | 0 |
| 1 | node 2 | 1 |
| 2 | `null` | 2 |

**Time complexity:** O(n), n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list; one node.

**Additional test:** A three-node list returns `3`.

### Solution 20: Reverse List Loses the Rest

```js
const assert = require('node:assert/strict');

function fromArray(values) {
  let head = null;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = { value: values[index], next: head };
  }
  return head;
}

function toArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

function reverseList(head) {
  let previous = null;
  let current = head;
  while (current !== null) {
    const next = current.next;
    current.next = previous;
    previous = current;
    current = next;
  }
  return previous;
}

assert.deepEqual(toArray(reverseList(fromArray([1, 2, 3]))), [3, 2, 1]);
assert.deepEqual(toArray(reverseList(fromArray([]))), []);
assert.deepEqual(toArray(reverseList(fromArray([7]))), [7]);
assert.deepEqual(toArray(reverseList(fromArray([1, 2]))), [2, 1]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Symptom: only the first node survives. Printing `current` after each step shows it is `null` after the very first pass. `current.next = previous` overwrites the only link to the rest of the list, so `current.next` afterwards is `previous`, not the next node. Save the next node in a variable before relinking, then use the saved value to move on.

**Dry run (call `reverseList` on 1, 2, 3):**

| Step | current | next (saved) | previous after |
|---|---|---|---|
| 1 | 1 | 2 | 1 (1 points to null) |
| 2 | 2 | 3 | 2 (2 points to 1) |
| 3 | 3 | null | 3 (3 points to 2) |
| end | null | | returns 3 |

**Time complexity:** O(n), n is the number of nodes.

**Space complexity:** O(1) auxiliary; the nodes are reused.

**Edge cases:** Empty list returns `null`; one node.

**Additional test:** `[1, 2]` reverses to `[2, 1]`.

### Solution 21: Keys Turn Into Strings

```js
const assert = require('node:assert/strict');

function mostCommonValue(numbers) {
  const counts = {};
  for (const value of numbers) {
    counts[value] = (counts[value] || 0) + 1;
  }
  let bestValue = null;
  let bestCount = 0;
  for (const key in counts) {
    if (counts[key] > bestCount) {
      bestCount = counts[key];
      bestValue = Number(key);
    }
  }
  return bestValue;
}

assert.equal(mostCommonValue([3, 1, 3, 2]), 3);
assert.equal(mostCommonValue([4, 5]), 4);
assert.equal(mostCommonValue([]), null);
assert.equal(mostCommonValue([0, 0, 7]), 0); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Symptom: the right answer, but `typeof` it is `'string'`, so `assert.equal(result, 3)` fails. Cause: property names of an object are always text, and `for...in` returns the names. Convert once, where the key is remembered. The tie rule works because whole-number keys are visited in ascending order and only a strictly larger count replaces the best.

**Dry run (call `mostCommonValue([3, 1, 3, 2])`):**

| Step | key | counts[key] | bestValue |
|---|---|---|---|
| start | | | null |
| 1 | '1' | 1 | 1 |
| 2 | '2' | 1 (not larger) | 1 |
| 3 | '3' | 2 | 3 |

**Time complexity:** O(n + d), n items, d distinct values.

**Space complexity:** O(d) auxiliary.

**Edge cases:** Empty array gives `null`; the value `0` works because the result is compared with `null`, not tested for being falsy.

**Additional test:** `mostCommonValue([0, 0, 7])` returns `0`.

### Solution 22: NaN in the Tally

```js
const assert = require('node:assert/strict');

function countLetters(text) {
  const counts = {};
  for (const letter of text) {
    counts[letter] = (counts[letter] || 0) + 1;
  }
  return counts;
}

assert.deepEqual(countLetters('aba'), { a: 2, b: 1 });
assert.deepEqual(countLetters(''), {});
assert.deepEqual(countLetters('zzz'), { z: 3 });
assert.deepEqual(countLetters('ab'), { a: 1, b: 1 }); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** Symptom: every count is `NaN`. `NaN` comes from arithmetic on a non-number, so we print `counts[letter]` before the addition and see `undefined`. A missing property is `undefined`, and `undefined + 1` is `NaN`. Give a new letter the starting value 0 with `(old || 0) + 1`.

**Dry run (call `countLetters('aba')`):**

| Step | letter | counts[letter] before | counts after |
|---|---|---|---|
| 1 | a | undefined, treated as 0 | { a: 1 } |
| 2 | b | undefined, treated as 0 | { a: 1, b: 1 } |
| 3 | a | 1 | { a: 2, b: 1 } |

**Time complexity:** O(n), n is the text length.

**Space complexity:** O(k) auxiliary, k distinct letters.

**Edge cases:** Empty text returns `{}`.

**Additional test:** `countLetters('ab')` returns `{ a: 1, b: 1 }`.

### Solution 23: Every Bucket Is the Same Array

```js
const assert = require('node:assert/strict');

function groupByRemainder(numbers, divisor) {
  const buckets = [];
  for (let index = 0; index < divisor; index += 1) {
    buckets.push([]);
  }
  for (const value of numbers) {
    buckets[value % divisor].push(value);
  }
  return buckets;
}

assert.deepEqual(groupByRemainder([1, 2, 3, 4], 2), [[2, 4], [1, 3]]);
assert.deepEqual(groupByRemainder([], 3), [[], [], []]);
const buckets = groupByRemainder([5], 2);
assert.notEqual(buckets[0], buckets[1]);
assert.deepEqual(groupByRemainder([5, 6, 7], 3), [[6], [7], [5]]); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Symptom: every bucket shows every number. The check `buckets[0] === buckets[1]` prints `true`: the slots hold the **same** array. `fill([])` evaluates `[]` once and copies the reference into each slot. Create each bucket on its own with `push([])` inside a loop, so each is a separate array.

**Dry run (call `groupByRemainder([1, 2, 3], 2)`):**

| Step | value | value % 2 | bucket 0 | bucket 1 |
|---|---|---|---|---|
| start | | | [] | [] |
| 1 | 1 | 1 | [] | [1] |
| 2 | 2 | 0 | [2] | [1] |
| 3 | 3 | 1 | [2] | [1, 3] |

**Time complexity:** O(n + divisor).

**Space complexity:** O(n + divisor) for the output.

**Edge cases:** Empty input; `divisor` of 1 (everything lands in one bucket).

**Additional test:** `groupByRemainder([5, 6, 7], 3)` returns `[[6], [7], [5]]`.

### Solution 24: Grid Copy Shares Its Rows

```js
const assert = require('node:assert/strict');

function addOneToGrid(grid) {
  const result = [];
  for (const row of grid) {
    const newRow = row.slice();
    for (let col = 0; col < newRow.length; col += 1) {
      newRow[col] += 1;
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(addOneToGrid([[1, 2], [3, 4]]), [[2, 3], [4, 5]]);
const grid = [[1, 2], [3, 4]];
addOneToGrid(grid);
assert.deepEqual(grid, [[1, 2], [3, 4]]);
assert.deepEqual(addOneToGrid([]), []);
assert.deepEqual(addOneToGrid([[0]]), [[1]]); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Symptom: the original grid has changed. Printing the original after the call shows the +1 applied. `slice()` makes a **shallow** copy: the outer array is new, but each row is the same array object in both. Writing to `copy[row][col]` writes into the shared row. Copy every row before changing it.

**Dry run (call `addOneToGrid([[1, 2]])`):**

| Step | row (original) | newRow | result |
|---|---|---|---|
| copy row | [1, 2] | [1, 2] | [] |
| add one to each cell | [1, 2] | [2, 3] | [] |
| push | [1, 2] | [2, 3] | [[2, 3]] |

**Time complexity:** O(r × c), r rows and c columns.

**Space complexity:** O(r × c) for the new grid.

**Edge cases:** Empty grid; one cell.

**Additional test:** `addOneToGrid([[0]])` returns `[[1]]`.

### Solution 25: Transpose Only Works on Squares

```js
const assert = require('node:assert/strict');

function transposeGrid(grid) {
  const rows = grid.length;
  const columns = rows === 0 ? 0 : grid[0].length;
  const result = [];
  for (let col = 0; col < columns; col += 1) {
    const newRow = [];
    for (let row = 0; row < rows; row += 1) {
      newRow.push(grid[row][col]);
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(transposeGrid([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]]);
assert.deepEqual(transposeGrid([[1, 2], [3, 4]]), [[1, 3], [2, 4]]);
assert.deepEqual(transposeGrid([]), []);
assert.deepEqual(transposeGrid([[1], [2], [3]]), [[1, 2, 3]]); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Symptom: right for square grids, rows missing for wide grids and `undefined` cells for tall ones. Both only appear when rows and columns differ, so the code mixes them up. The outer loop builds the output rows, and there is one per input **column**. The inner loop collects one input column from every input row. Measure the columns from `grid[0]`, guarding the empty grid.

**Dry run (call `transposeGrid([[1, 2, 3], [4, 5, 6]])`):**

| Step | col | newRow | result |
|---|---|---|---|
| 1 | 0 | [1, 4] | [[1, 4]] |
| 2 | 1 | [2, 5] | [[1, 4], [2, 5]] |
| 3 | 2 | [3, 6] | [[1, 4], [2, 5], [3, 6]] |

**Time complexity:** O(r × c).

**Space complexity:** O(r × c) for the output.

**Edge cases:** Empty grid (no `grid[0]` to measure); one row; one column.

**Additional test:** A tall `[[1], [2], [3]]` becomes `[[1, 2, 3]]`.

### Solution 26: Merge Drops the Leftovers

```js
const assert = require('node:assert/strict');

function mergeSorted(first, second) {
  const result = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    if (first[i] <= second[j]) {
      result.push(first[i]);
      i += 1;
    } else {
      result.push(second[j]);
      j += 1;
    }
  }
  while (i < first.length) {
    result.push(first[i]);
    i += 1;
  }
  while (j < second.length) {
    result.push(second[j]);
    j += 1;
  }
  return result;
}

assert.deepEqual(mergeSorted([1, 4], [2, 3, 9]), [1, 2, 3, 4, 9]);
assert.deepEqual(mergeSorted([], [5]), [5]);
assert.deepEqual(mergeSorted([], []), []);
assert.deepEqual(mergeSorted([6, 7], [1]), [1, 6, 7]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** Symptom: the result is shorter than the two inputs together, and always misses the largest items. Counting lengths exposes it. The main loop ends when either array is used up, but the other may still hold items, all at least as large as everything already copied. Add two tail loops; only one of them runs.

**Dry run (call `mergeSorted([1, 4], [2, 3, 9])`):**

| Step | i | j | action | result |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 <= 2, take 1 | 1 |
| 2 | 1 | 0 | 4 > 2, take 2 | 1, 2 |
| 3 | 1 | 1 | 4 > 3, take 3 | 1, 2, 3 |
| 4 | 1 | 2 | 4 <= 9, take 4 | 1, 2, 3, 4 |
| 5 | 2 | 2 | `first` finished; tail loop copies 9 | 1, 2, 3, 4, 9 |

**Time complexity:** O(n + m), n and m the array lengths.

**Space complexity:** O(n + m) for the result.

**Edge cases:** One or both arrays empty; ties take from `first`.

**Additional test:** `mergeSorted([6, 7], [1])` returns `[1, 6, 7]`.

### Solution 27: Compacting an Empty Array

```js
const assert = require('node:assert/strict');

function compactSorted(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let writeIndex = 1;
  for (let readIndex = 1; readIndex < numbers.length; readIndex += 1) {
    if (numbers[readIndex] !== numbers[writeIndex - 1]) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex += 1;
    }
  }
  return writeIndex;
}

const list = [1, 1, 2, 3, 3];
const length = compactSorted(list);
assert.deepEqual(list.slice(0, length), [1, 2, 3]);
assert.equal(compactSorted([]), 0);
assert.equal(compactSorted([4]), 1);
assert.equal(compactSorted([2, 2, 2]), 1); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Symptom: `1` for an empty array, correct everywhere else. The input shrinks to `[]` and the starter still returns its starting `writeIndex`. The invariant is "the first `writeIndex` positions hold the distinct values so far". Starting at 1 assumes position 0 exists. An empty array has no such position, so answer 0 before the loop.

**Dry run (call `compactSorted([1, 1, 2])`):**

| Step | readIndex | numbers[readIndex] | numbers[writeIndex - 1] | writeIndex after |
|---|---|---|---|---|
| start | | | | 1 |
| 1 | 1 | 1 | 1 (same, skip) | 1 |
| 2 | 2 | 2 | 1 (different, write at 1) | 2 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary; the array is changed in place.

**Edge cases:** Empty array; all values equal.

**Additional test:** `compactSorted([2, 2, 2])` returns `1`.

### Solution 28: Touching Intervals Stay Apart

```js
const assert = require('node:assert/strict');

function mergeIntervals(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (const interval of sorted) {
    const last = merged[merged.length - 1];
    if (merged.length > 0 && interval[0] <= last[1]) {
      last[1] = Math.max(last[1], interval[1]);
    } else {
      merged.push([interval[0], interval[1]]);
    }
  }
  return merged;
}

assert.deepEqual(mergeIntervals([[1, 2], [2, 3], [5, 6]]), [[1, 3], [5, 6]]);
assert.deepEqual(mergeIntervals([[1, 5], [2, 3]]), [[1, 5]]);
assert.deepEqual(mergeIntervals([]), []);
const input = [[3, 4], [1, 3]]; // additional test
assert.deepEqual(mergeIntervals(input), [[1, 4]]);
assert.deepEqual(input, [[3, 4], [1, 3]]);
console.log('Solution 28: all tests passed');
```

**Approach:** Symptom: `[1, 2]` and `[2, 3]` stay separate. Shrinking to just those two intervals shows the comparison `2 < 2` is `false`, a boundary case. The specification says touching intervals merge, so the next start may equal the current end: use `<=`. The input stays untouched because we sort a copy and push new pair arrays.

**Dry run (call `mergeIntervals([[1, 2], [2, 3], [5, 6]])`):**

| Step | interval | last | `start <= last end`? | merged after |
|---|---|---|---|---|
| 1 | [1, 2] | none | no, push | [[1, 2]] |
| 2 | [2, 3] | [1, 2] | 2 <= 2 yes, end = 3 | [[1, 3]] |
| 3 | [5, 6] | [1, 3] | 5 <= 3 no, push | [[1, 3], [5, 6]] |

**Time complexity:** O(n log n) for the sort, n intervals.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty input; one interval inside another; unsorted input.

**Additional test:** `[[3, 4], [1, 3]]` becomes `[[1, 4]]` and the input is unchanged.

### Solution 29: Unanswered Items Show Zero

```js
const assert = require('node:assert/strict');

function nextGreaterValues(numbers) {
  const result = new Array(numbers.length).fill(-1);
  const stack = [];
  for (let index = 0; index < numbers.length; index += 1) {
    while (stack.length > 0 && numbers[stack[stack.length - 1]] < numbers[index]) {
      result[stack.pop()] = numbers[index];
    }
    stack.push(index);
  }
  return result;
}

assert.deepEqual(nextGreaterValues([2, 1, 3]), [3, 3, -1]);
assert.deepEqual(nextGreaterValues([5, 4]), [-1, -1]);
assert.deepEqual(nextGreaterValues([]), []);
assert.deepEqual(nextGreaterValues([2, 2, 3]), [3, 3, -1]); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** Symptom: `0` where `-1` is expected, only for the last item and for items with nothing larger after them. Those are exactly the indexes left on the stack at the end. Nothing writes to their slots, so they keep the value from `fill`. Initialise the result with the "no answer" value, `-1`.

**Dry run (call `nextGreaterValues([2, 1, 3])`):**

| Step | index | stack before | popped | result |
|---|---|---|---|---|
| start | | | | -1, -1, -1 |
| 1 | 0 | empty | none | -1, -1, -1 |
| 2 | 1 | [0] (2 is not < 1) | none | -1, -1, -1 |
| 3 | 2 | [0, 1] | 1, then 0 | 3, 3, -1 |

**Time complexity:** O(n); each index is pushed and popped at most once.

**Space complexity:** O(n) auxiliary for the stack and result.

**Edge cases:** Empty array; equal neighbours (not strictly greater, so the answer comes from a later item).

**Additional test:** `nextGreaterValues([2, 2, 3])` returns `[3, 3, -1]`.

### Solution 30: Distance Counts Nodes Not Levels

```js
const assert = require('node:assert/strict');

function shortestSteps(graph, start, goal) {
  const distance = new Map([[start, 0]]);
  const queue = [start];
  while (queue.length > 0) {
    const node = queue.shift();
    if (node === goal) {
      return distance.get(node);
    }
    for (const neighbour of graph[node]) {
      if (!distance.has(neighbour)) {
        distance.set(neighbour, distance.get(node) + 1);
        queue.push(neighbour);
      }
    }
  }
  return -1;
}

const graph = { A: ['B', 'C'], B: ['D'], C: [], D: [] };
assert.equal(shortestSteps(graph, 'A', 'D'), 2);
assert.equal(shortestSteps(graph, 'A', 'A'), 0);
assert.equal(shortestSteps(graph, 'D', 'A'), -1);
assert.equal(shortestSteps({ A: ['B'], B: ['A'] }, 'A', 'B'), 1); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Symptom: 3 for a path of 2 edges. Printing `steps` as each node leaves the queue shows 0 (A), 1 (B), 2 (C), 3 (D): it counts nodes taken, but B and C are both one step from A. A distance belongs to a node, set once when it is discovered: parent's distance plus 1. A `Map` replaces both the `visited` set and the counter.

**Dry run (call `shortestSteps(graph, 'A', 'D')`):**

| Step | node taken | distance map after |
|---|---|---|
| start | | A:0 |
| 1 | A | A:0, B:1, C:1 |
| 2 | B | A:0, B:1, C:1, D:2 |
| 3 | C | unchanged |
| 4 | D | goal, return 2 |

**Time complexity:** O(V + E) counting each node and edge once, V nodes and E edges (`shift` on a long array can cost more in practice; an index-based queue avoids that).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Start equals goal; unreachable goal; cycles (the map prevents revisits).

**Additional test:** In `{ A: ['B'], B: ['A'] }` the steps from `A` to `B` are `1`.

### Solution 31: Cycle Sends DFS Round and Round

```js
const assert = require('node:assert/strict');

function canReach(graph, from, to) {
  const visited = new Set();

  function visit(node) {
    if (node === to) {
      return true;
    }
    if (visited.has(node)) {
      return false;
    }
    visited.add(node);
    for (const next of graph[node]) {
      if (visit(next)) {
        return true;
      }
    }
    return false;
  }

  return visit(from);
}

const graph = { A: ['B'], B: ['A'], C: [] };
assert.equal(canReach(graph, 'A', 'C'), false);
assert.equal(canReach(graph, 'A', 'B'), true);
assert.equal(canReach(graph, 'C', 'C'), true);
assert.equal(canReach({ X: ['Y'], Y: ['Z'], Z: [] }, 'X', 'Z'), true); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** Symptom: `RangeError: Maximum call stack size exceeded`, only when `to` is unreachable and a cycle exists. Printing each node entered shows `A B A B A B ...`. A recursion must always make progress toward a stopping rule, and here a cycle keeps it from ever stopping. The visited set creates the missing stopping rule: a node already entered is not entered again. The set lives in `canReach`, so each call starts clean (no stale state).

**Dry run (call `canReach(graph, 'A', 'C')`):**

| Step | node | visited after | result |
|---|---|---|---|
| 1 | A | {A} | go to B |
| 2 | B | {A, B} | go to A |
| 3 | A | {A, B} | already visited, `false` |
| 4 | back in B, then A | | no more neighbours, `false` |

**Time complexity:** O(V + E), V nodes and E edges.

**Space complexity:** O(V) for the set and the recursion.

**Edge cases:** `from` equals `to`; self-loop; unreachable target.

**Additional test:** `X -> Y -> Z` reaches `Z`.

### Solution 32: Lower Bound Stops at the First Hit

```js
const assert = require('node:assert/strict');

function firstIndexAtLeast(sorted, target) {
  let left = 0;
  let right = sorted.length;
  while (left < right) {
    const middle = Math.floor((left + right) / 2);
    if (sorted[middle] < target) {
      left = middle + 1;
    } else {
      right = middle;
    }
  }
  return left;
}

assert.equal(firstIndexAtLeast([1, 2, 2, 2, 3], 2), 1);
assert.equal(firstIndexAtLeast([1, 3, 5], 4), 2);
assert.equal(firstIndexAtLeast([1, 3], 9), 2);
assert.equal(firstIndexAtLeast([], 4), 0);
assert.equal(firstIndexAtLeast([2, 2, 2], 2), 0); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** Symptom: the wrong index for repeated values only. Shrinking to `[2, 2, 2]` with target 2 returns 1, not 0. The early return treats "I found a match" as "I found the first match". When the middle item is large enough, the answer is the middle or something to its left, so keep it inside the range with `right = middle`. When it is too small, drop it with `left = middle + 1`. The range closes onto the first position.

**Dry run (call `firstIndexAtLeast([1, 2, 2, 2, 3], 2)`):**

| Step | left | right | middle | sorted[middle] | action |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 2 | not below 2, `right = 2` |
| 2 | 0 | 2 | 1 | 2 | not below 2, `right = 1` |
| 3 | 0 | 1 | 0 | 1 | below 2, `left = 1` |
| end | 1 | 1 | | | return 1 |

**Time complexity:** O(log n), n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array returns 0; target above everything returns the length; all items equal.

**Additional test:** `firstIndexAtLeast([2, 2, 2], 2)` returns `0`.

### Solution 33: Parent Index Formula Is One-Based

```js
const assert = require('node:assert/strict');

function pushToMinHeap(heap, value) {
  heap.push(value);
  let index = heap.length - 1;
  while (index > 0) {
    const parent = Math.floor((index - 1) / 2);
    if (heap[parent] <= heap[index]) {
      break;
    }
    const temporary = heap[parent];
    heap[parent] = heap[index];
    heap[index] = temporary;
    index = parent;
  }
  return heap;
}

assert.deepEqual(pushToMinHeap([0, 9, 3, 10], 5), [0, 5, 3, 10, 9]);
assert.deepEqual(pushToMinHeap([], 4), [4]);
assert.deepEqual(pushToMinHeap([2, 3], 1), [1, 3, 2]);
assert.deepEqual(pushToMinHeap([1, 5, 2], 7), [1, 5, 2, 7]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Symptom: a child larger than its parent is not moved, and the array is no longer a heap (`9` above `5`). Tracing the new item at index 4 shows the code compares it with index 2. With children at `2i + 1` and `2i + 2`, indexes 3 and 4 both belong to parent 1. The formula `floor(index / 2)` is the one-based version (root at 1). With the root at 0, use `floor((index - 1) / 2)`.

**Dry run (call `pushToMinHeap([0, 9, 3, 10], 5)`):**

| Step | index | parent | heap[parent] vs 5 | heap after |
|---|---|---|---|---|
| push | 4 | | | 0, 9, 3, 10, 5 |
| 1 | 4 | 1 | 9 > 5, swap | 0, 5, 3, 10, 9 |
| 2 | 1 | 0 | 0 <= 5, break | 0, 5, 3, 10, 9 |

**Time complexity:** O(log n), the height of the heap.

**Space complexity:** O(1) auxiliary; the array grows by one.

**Edge cases:** Empty heap; new value becomes the root; new value larger than its parent.

**Additional test:** `pushToMinHeap([1, 5, 2], 7)` returns `[1, 5, 2, 7]`.

### Solution 34: Insert Forgets to Return the Node

```js
const assert = require('node:assert/strict');

function inOrder(root) {
  if (root === null) {
    return [];
  }
  return [...inOrder(root.left), root.value, ...inOrder(root.right)];
}

function insertIntoBst(root, value) {
  if (root === null) {
    return { value, left: null, right: null };
  }
  if (value < root.value) {
    root.left = insertIntoBst(root.left, value);
  } else if (value > root.value) {
    root.right = insertIntoBst(root.right, value);
  }
  return root;
}

assert.deepEqual(inOrder(insertIntoBst(insertIntoBst(insertIntoBst(null, 5), 3), 8)), [3, 5, 8]);
assert.deepEqual(inOrder(insertIntoBst(insertIntoBst(insertIntoBst(null, 5), 3), 5)), [3, 5]);
assert.deepEqual(insertIntoBst(null, 1), { value: 1, left: null, right: null });
assert.deepEqual(inOrder(insertIntoBst(insertIntoBst(null, 2), 1)), [1, 2]); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** Symptom: `TypeError: Cannot read properties of null`. The error line reads `root.value` while `root` is `null`, so the base case did not stop the function: it built a node and never returned it. Return it. A caller stores the returned value as the child, so a base case that returns nothing breaks every parent. The second bug appears after the first fix: equal values went right and created duplicates. Add an explicit equal case that changes nothing.

**Dry run (call `insertIntoBst(root5, 3)`, root5 has only 5):**

| Step | call | action | returns |
|---|---|---|---|
| 1 | (5, 3) | 3 < 5, `root.left = insert(null, 3)` | |
| 2 | (null, 3) | base case, build a node | node 3 |
| 3 | back in call 1 | left is now node 3 | root 5 |

**Time complexity:** O(h), h the tree height (O(n) for a skewed tree).

**Space complexity:** O(h) recursion depth.

**Edge cases:** Empty tree; duplicate value; value smaller than everything.

**Additional test:** `insertIntoBst(insertIntoBst(null, 2), 1)` gives in-order `[1, 2]`.

### Solution 35: Valid Only Against the Parent

```js
const assert = require('node:assert/strict');

function isValidBst(node) {
  function check(current, low, high) {
    if (current === null) {
      return true;
    }
    if (current.value <= low || current.value >= high) {
      return false;
    }
    return check(current.left, low, current.value) && check(current.right, current.value, high);
  }
  return check(node, -Infinity, Infinity);
}

const leaf = (value) => ({ value, left: null, right: null });
assert.equal(isValidBst({ value: 5, left: null, right: { value: 8, left: leaf(3), right: null } }), false);
assert.equal(isValidBst({ value: 2, left: leaf(1), right: leaf(3) }), true);
assert.equal(isValidBst(null), true);
assert.equal(isValidBst({ value: 5, left: leaf(7), right: null }), false); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Symptom: a tree with a misplaced deep node is accepted. Drawing it shows 3 is below 8 (fine) but also in the right subtree of 5 (not fine). A node must obey **every** ancestor, not only its parent. Carry the allowed open range `(low, high)` down: going left, the current value becomes the new `high`; going right, it becomes the new `low`.

**Dry run (the first example tree):**

| Step | node | low | high | verdict |
|---|---|---|---|---|
| 1 | 5 | -Infinity | Infinity | inside, go right |
| 2 | 8 | 5 | Infinity | inside, go left |
| 3 | 3 | 5 | 8 | 3 <= 5, return `false` |

**Time complexity:** O(n), n nodes, each visited once.

**Space complexity:** O(h) recursion depth, h the height.

**Edge cases:** Empty tree is valid; a single node; distinct values assumed.

**Additional test:** A left child 7 of root 5 returns `false`.

### Solution 36: Find the Input That Fools the Window

```js
const assert = require('node:assert/strict');

function longestUniqueRunBuggy(text) {
  const seen = new Set();
  let left = 0;
  let best = 0;
  for (let right = 0; right < text.length; right += 1) {
    const character = text[right];
    if (seen.has(character)) {
      seen.delete(text[left]);
      left += 1;
    }
    seen.add(character);
    best = Math.max(best, right - left + 1);
  }
  return best;
}

function longestUniqueRun(text) {
  const seen = new Set();
  let left = 0;
  let best = 0;
  for (let right = 0; right < text.length; right += 1) {
    const character = text[right];
    while (seen.has(character)) {
      seen.delete(text[left]);
      left += 1;
    }
    seen.add(character);
    best = Math.max(best, right - left + 1);
  }
  return best;
}

function windowBreaker() {
  return 'abba';
}

const breaker = windowBreaker();
assert.equal(breaker.length, 4);
assert.notEqual(longestUniqueRunBuggy(breaker), longestUniqueRun(breaker));
assert.equal(longestUniqueRunBuggy('abcabc'), 3);
assert.equal(longestUniqueRunBuggy('bb'), 1);
for (const word of ['', 'a', 'ab', 'aba', 'abc', 'abb', 'bca', 'cbb']) { // additional test
  assert.equal(longestUniqueRunBuggy(word), longestUniqueRun(word));
}
console.log('Solution 36: all tests passed');
```

**Approach:** Strategy: the starter removes **one** character on a repeat. That clears the repeat only if the earlier copy is the leftmost character. In `'abba'` the second `b` removes `a` (not `b`), so the window `'bb'` keeps a repeat, and the next `a` extends it to `'bba'` of length 3 (true answer 2). The fix is `while`: keep removing from the left until the repeat is gone.

**Dry run (call `longestUniqueRunBuggy('abba')`):**

| Step | right | left | window | best |
|---|---|---|---|---|
| 1 | 0 | 0 | a | 1 |
| 2 | 1 | 0 | ab | 2 |
| 3 | 2 | 1 (removed a only) | bb (still a repeat) | 2 |
| 4 | 3 | 1 | bba | 3 (wrong) |

**Time complexity:** O(n) for either version; each character enters and leaves the window at most once.

**Space complexity:** O(k) auxiliary, k distinct characters.

**Edge cases:** The empty string and strings of one or two letters agree with the correct version.

**Additional test:** The loop above compares both functions on eight small words; they agree.

### Solution 37: Memo Key Ignores a Parameter

```js
const assert = require('node:assert/strict');

function gridPaths(rows, cols) {
  const memo = new Map();

  function count(row, col) {
    if (row === 1 || col === 1) {
      return 1;
    }
    const key = row + ',' + col;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const total = count(row - 1, col) + count(row, col - 1);
    memo.set(key, total);
    return total;
  }

  return count(rows, cols);
}

assert.equal(gridPaths(3, 3), 6);
assert.equal(gridPaths(2, 3), 3);
assert.equal(gridPaths(1, 5), 1);
assert.equal(gridPaths(7, 3), 28); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Symptom: `gridPaths(3, 3)` is 7, one too many, while smaller grids are right. Printing the cache keys shows only `2` and `3`: two different questions share a key. `count(2, 2)` is stored under `2`, then `count(2, 3)` stores under `2` too, and a later `count(2, 2)` finds the wrong value. The key must include everything the answer depends on, here both `row` and `col`.

**Dry run (call `gridPaths(3, 3)`, new keys only):**

| Step | key | value stored |
|---|---|---|
| 1 | "2,2" | 2 |
| 2 | "2,3" | 3 |
| 3 | "3,2" | 3 (reuses "2,2", correct 2, plus 1) |
| 4 | "3,3" | 3 + 3 = 6 |

**Time complexity:** O(rows × cols), one computation per key.

**Space complexity:** O(rows × cols) for the cache plus recursion depth O(rows + cols).

**Edge cases:** A single row or column returns 1 without the cache.

**Additional test:** `gridPaths(7, 3)` returns `28`.

### Solution 38: Subsets That Change Afterwards

```js
const assert = require('node:assert/strict');

function subsetsOf(items) {
  const result = [];
  const current = [];

  function explore(start) {
    result.push(current.slice());
    for (let index = start; index < items.length; index += 1) {
      current.push(items[index]);
      explore(index + 1);
      current.pop();
    }
  }

  explore(0);
  return result;
}

assert.deepEqual(subsetsOf([1, 2]), [[], [1], [1, 2], [2]]);
assert.deepEqual(subsetsOf([]), [[]]);
assert.equal(subsetsOf([1, 2, 3]).length, 8);
assert.deepEqual(subsetsOf([5]), [[], [5]]); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** Symptom: the right number of subsets, but all empty. Printing `result` after the whole run shows the same array repeated, because `result.push(current)` stores a **reference**, not a snapshot. `current` is edited all the time and ends empty. Anything recorded during backtracking must be copied at that moment, here with `slice()`.

**Dry run (call `subsetsOf([1, 2])`):**

| Step | action | current | result after |
|---|---|---|---|
| 1 | record | [] | [[]] |
| 2 | push 1, record | [1] | [[], [1]] |
| 3 | push 2, record | [1, 2] | [[], [1], [1, 2]] |
| 4 | pop 2, pop 1, push 2, record | [2] | [[], [1], [1, 2], [2]] |

**Time complexity:** O(n × 2^n), 2^n subsets copied at up to n items each.

**Space complexity:** O(n × 2^n) for the output; O(n) auxiliary.

**Edge cases:** Empty input returns `[[]]`.

**Additional test:** `subsetsOf([5])` returns `[[], [5]]`.

### Solution 39: Forgot to Undo the Choice

```js
const assert = require('node:assert/strict');

function permutationsOf(items) {
  const result = [];
  const current = [];
  const used = new Array(items.length).fill(false);

  function build() {
    if (current.length === items.length) {
      result.push(current.slice());
      return;
    }
    for (let index = 0; index < items.length; index += 1) {
      if (used[index]) {
        continue;
      }
      used[index] = true;
      current.push(items[index]);
      build();
      current.pop();
      used[index] = false;
    }
  }

  build();
  return result;
}

assert.deepEqual(permutationsOf([1, 2, 3]), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]);
assert.deepEqual(permutationsOf([]), [[]]);
assert.deepEqual(permutationsOf([4]), [[4]]);
assert.equal(permutationsOf([1, 2, 3, 4]).length, 24); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** Symptom: one ordering instead of six. Printing `used` after the first result shows `[true, true, true]` at a moment when the search has stepped back, so the flags are stale. Each choice changes two things (`used` and `current`) and must undo both on the way back. The starter undid only `current`.

**Dry run (call `permutationsOf([1, 2])`):**

| Step | action | current | used |
|---|---|---|---|
| 1 | choose 1 | [1] | T, F |
| 2 | choose 2, record [1, 2] | [1, 2] | T, T |
| 3 | undo 2 | [1] | T, F |
| 4 | undo 1 | [] | F, F |
| 5 | choose 2, then 1, record [2, 1] | [2, 1] | T, T |

**Time complexity:** O(n × n!), n! orderings copied at n items each.

**Space complexity:** O(n × n!) for the output; O(n) auxiliary.

**Edge cases:** Empty input gives `[[]]`; one item.

**Additional test:** Four items give 24 orderings.

### Solution 40: Comparator Returns a Boolean

```js
const assert = require('node:assert/strict');

function names(list) {
  return list.map((player) => player.name).join(' ');
}

function sortByScoreThenName(players) {
  const copy = players.slice();
  copy.sort((a, b) => {
    if (a.score !== b.score) {
      return b.score - a.score;
    }
    if (a.name < b.name) {
      return -1;
    }
    if (a.name > b.name) {
      return 1;
    }
    return 0;
  });
  return copy;
}

const input = [{ name: 'Cy', score: 5 }, { name: 'Ana', score: 9 }, { name: 'Bo', score: 5 }];
assert.equal(names(sortByScoreThenName(input)), 'Ana Bo Cy');
assert.equal(names(input), 'Cy Ana Bo');
assert.equal(names(sortByScoreThenName([{ name: 'Ana', score: 1 }, { name: 'Bo', score: 2 }, { name: 'Cy', score: 3 }])), 'Cy Bo Ana');
assert.equal(names(sortByScoreThenName([])), '');
assert.equal(names(sortByScoreThenName([{ name: 'Zed', score: 4 }, { name: 'Amy', score: 4 }])), 'Amy Zed'); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** Symptom: the order is unchanged, or wrong in ways that depend on the input. A comparator must answer "a before b" (negative), "same" (zero) or "a after b" (positive). A boolean gives only 1 or 0, so it never says "before". The fix compares score first (`b.score - a.score` puts higher scores first), then the names, and returns zero for a full tie. The copy keeps the caller's array unchanged.

**Dry run (comparing Cy 5 with Bo 5):**

| Step | check | result |
|---|---|---|
| 1 | `a.score !== b.score`? 5 and 5 | no |
| 2 | `a.name < b.name`? 'Cy' < 'Bo' | no |
| 3 | `a.name > b.name`? | yes, return 1 (Cy after Bo) |

**Time complexity:** O(n log n), n players.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** Empty list; identical scores; the input array is not modified.

**Additional test:** Two players with equal scores come out by name, `Amy Zed`.

### Solution 41: Rotation Larger Than the Array

```js
const assert = require('node:assert/strict');

function rotateRight(numbers, k) {
  const length = numbers.length;
  if (length === 0) {
    return [];
  }
  const shift = k % length;
  return numbers.slice(length - shift).concat(numbers.slice(0, length - shift));
}

assert.deepEqual(rotateRight([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]);
assert.deepEqual(rotateRight([1, 2, 3, 4, 5], 12), [4, 5, 1, 2, 3]);
const list = [1, 2, 3, 4, 5];
rotateRight(list, 2);
assert.deepEqual(list, [1, 2, 3, 4, 5]);
assert.deepEqual(rotateRight([], 3), []);
assert.deepEqual(rotateRight([7, 8], 0), [7, 8]); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** Symptoms: the caller's list shrinks, and `k = 12` returns the unrotated array. Printing the list afterwards shows `[1, 2, 3]`: `splice` removed items from it (mutation). For large `k` the start index `length - k` falls below zero and the cut swallows everything. Rotating by the length changes nothing, so reduce with `k % length` first (guarding the empty array, where `% 0` gives `NaN`), and build the answer from two `slice` copies.

**Dry run (call `rotateRight([1, 2, 3, 4, 5], 12)`):**

| Step | expression | value |
|---|---|---|
| 1 | `shift = 12 % 5` | 2 |
| 2 | `slice(5 - 2)` | [4, 5] |
| 3 | `slice(0, 5 - 2)` | [1, 2, 3] |
| 4 | join | [4, 5, 1, 2, 3] |

**Time complexity:** O(n), n is the array length.

**Space complexity:** O(n) for the new array.

**Edge cases:** Empty array; `k` of 0; `k` equal to a multiple of the length.

**Additional test:** `rotateRight([7, 8], 0)` returns `[7, 8]`.

### Solution 42: Trace the Printing Order

```js
const assert = require('node:assert/strict');

function loopLog() {
  const log = [];
  for (let outer = 1; outer <= 3; outer += 1) {
    for (let inner = 1; inner <= 3; inner += 1) {
      if (inner === 2) {
        continue;
      }
      if (outer === 2 && inner === 3) {
        break;
      }
      log.push(outer * 10 + inner);
    }
  }
  return log;
}

function predictLoopLog() {
  return [11, 13, 21, 31, 33];
}

assert.deepEqual(predictLoopLog(), loopLog());
assert.equal(predictLoopLog().length, 5);
assert.equal(predictLoopLog()[2], 21); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** Strategy: make a row for every `(outer, inner)` pair and decide the action by the order of the checks. `inner === 2` is tested first, so every inner 2 is skipped. For `outer = 2`, `inner = 3` ends the inner loop, which loses the 23 but not the later outer values. After tracing, run the real function. A mismatch tells you which row to recheck.

**Dry run:**

| outer | inner | action | log so far |
|---|---|---|---|
| 1 | 1 | push 11 | 11 |
| 1 | 2 | continue | 11 |
| 1 | 3 | push 13 | 11, 13 |
| 2 | 1 | push 21 | 11, 13, 21 |
| 2 | 2, 3 | continue, then break | 11, 13, 21 |
| 3 | 1, 2, 3 | push 31, skip, push 33 | 11, 13, 21, 31, 33 |

**Time complexity:** O(1), nine passes at most.

**Space complexity:** O(1), a log of five numbers.

**Edge cases:** `break` inside the inner loop does not affect the outer loop.

**Additional test:** The third logged value is `21`.

### Solution 43: Trace the Recursive Calls

```js
const assert = require('node:assert/strict');

function recursionLog() {
  const log = [];

  function walk(n) {
    if (n <= 1) {
      log.push('leaf ' + n);
      return;
    }
    log.push('open ' + n);
    walk(n - 1);
    walk(n - 2);
    log.push('close ' + n);
  }

  walk(3);
  return log;
}

function predictRecursionLog() {
  return ['open 3', 'open 2', 'leaf 1', 'leaf 0', 'close 2', 'leaf 1', 'close 3'];
}

assert.deepEqual(predictRecursionLog(), recursionLog());
assert.equal(predictRecursionLog().length, 7);
assert.equal(predictRecursionLog()[4], 'close 2'); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** Strategy: draw the call tree. `walk(3)` logs `open 3`, then calls `walk(2)` and, only after that call has completely finished, `walk(1)`. `walk(2)` logs `open 2`, calls `walk(1)` (a leaf) and `walk(0)` (a leaf), then logs `close 2`. Messages appear in the order the stack enters and leaves each call: entering messages on the way down, closing messages on the way back up.

**Dry run:**

| Step | call | message |
|---|---|---|
| 1 | walk(3) | open 3 |
| 2 | walk(2) | open 2 |
| 3 | walk(1) | leaf 1 |
| 4 | walk(0) | leaf 0 |
| 5 | back in walk(2) | close 2 |
| 6 | walk(1) from walk(3) | leaf 1 |
| 7 | back in walk(3) | close 3 |

**Time complexity:** O(1) for `n = 3`; the number of calls of `walk(n)` grows roughly like the Fibonacci numbers.

**Space complexity:** O(n) call-stack depth.

**Edge cases:** Values 0 and 1 are leaves; `walk(2)` alone would give four messages.

**Additional test:** The fifth message is `close 2`.

### Solution 44: Second Largest That Counts Twins

```js
const assert = require('node:assert/strict');

function secondLargest(numbers) {
  let largest = -Infinity;
  let second = -Infinity;
  for (const value of numbers) {
    if (value > largest) {
      second = largest;
      largest = value;
    } else if (value > second && value < largest) {
      second = value;
    }
  }
  return second === -Infinity ? null : second;
}

assert.equal(secondLargest([5, 5, 3]), 3);
assert.equal(secondLargest([1, 9, 4]), 4);
assert.equal(secondLargest([4]), null);
assert.equal(secondLargest([]), null);
assert.equal(secondLargest([7, 7]), null); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Reading: `m` is the largest value so far and `s` the runner-up; both start at `-Infinity` so any real number beats them. Trace `[5, 5, 3]`: after the first 5, `m = 5`. The second 5 is not above `m`, but it is above `s`, so `s` becomes 5, a "twin" of the largest. The runner-up must be strictly **below** the largest, so add `value < largest`. The names `largest` and `second` now say what the variables hold.

**Dry run (call `secondLargest([5, 5, 3])`):**

| Step | value | largest | second |
|---|---|---|---|
| start | | -Infinity | -Infinity |
| 1 | 5 | 5 | -Infinity |
| 2 | 5 (equal, skipped) | 5 | -Infinity |
| 3 | 3 | 5 | 3 |

**Time complexity:** O(n), n items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array, one item and all-equal items give `null`.

**Additional test:** `secondLargest([7, 7])` returns `null`.

### Solution 45: Expired Index Stays in the Deque

```js
const assert = require('node:assert/strict');

function windowMaximums(numbers, k) {
  const result = [];
  const deque = [];
  for (let index = 0; index < numbers.length; index += 1) {
    while (deque.length > 0 && numbers[deque[deque.length - 1]] <= numbers[index]) {
      deque.pop();
    }
    deque.push(index);
    if (deque[0] <= index - k) {
      deque.shift();
    }
    if (index >= k - 1) {
      result.push(numbers[deque[0]]);
    }
  }
  return result;
}

assert.deepEqual(windowMaximums([5, 1, 2, 3], 2), [5, 2, 3]);
assert.deepEqual(windowMaximums([4], 1), [4]);
assert.deepEqual(windowMaximums([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]);
assert.deepEqual(windowMaximums([2, 2, 2], 3), [2]); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** Symptom: `[5, 5, 5]`, an old maximum repeated. Printing the deque at index 2 shows `[0, 2]`: index 0 is outside the window `1..2`, yet it is at the front, so it is read as the maximum. The deque holds indexes, and an index must also leave when it slides out of the window. At most one index can expire per step, so one front check suffices.

**Dry run (call `windowMaximums([5, 1, 2, 3], 2)`):**

| Step | index | deque after pops and push | front expired? | recorded |
|---|---|---|---|---|
| 1 | 0 | [0] | no | |
| 2 | 1 | [0, 1] | `0 <= -1` no | 5 |
| 3 | 2 | [0, 2], then the front is removed: [2] | `0 <= 0` yes | 2 |
| 4 | 3 | [3] | no (2 > 1) | 3 |

**Time complexity:** O(n), each index enters and leaves once (`shift` on a long array can cost more in practice).

**Space complexity:** O(k) auxiliary for the deque, plus the output.

**Edge cases:** `k` equal to the length (one window); equal values (popped by `<=`).

**Additional test:** `windowMaximums([2, 2, 2], 3)` returns `[2]`.

### Solution 46: Island Counter Crashes at the Border

```js
const assert = require('node:assert/strict');

function countIslands(grid) {
  const visited = new Set();
  let islands = 0;

  function explore(row, col) {
    const outside = row < 0 || row >= grid.length || col < 0 || col >= grid[row].length;
    if (outside || grid[row][col] !== 1 || visited.has(row + ',' + col)) {
      return;
    }
    visited.add(row + ',' + col);
    explore(row + 1, col);
    explore(row - 1, col);
    explore(row, col + 1);
    explore(row, col - 1);
  }

  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      if (grid[row][col] === 1 && !visited.has(row + ',' + col)) {
        islands += 1;
        explore(row, col);
      }
    }
  }
  return islands;
}

assert.equal(countIslands([[1, 0], [0, 1]]), 2);
const grid = [[1, 1], [0, 1]];
assert.equal(countIslands(grid), 1);
assert.deepEqual(grid, [[1, 1], [0, 1]]);
assert.equal(countIslands([]), 0);
assert.equal(countIslands([[1, 0, 1], [1, 0, 1]]), 2); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Two symptoms. `TypeError: Cannot read properties of undefined` comes from `grid[-1][col]`: the row check must come **before** any read, and `||` stops at the first true test, which makes that order safe. Then the input changed because cells were set to `0` as a visited marker. A `Set` of `'row,col'` keys records visits and the grid stays untouched.

**Dry run (call `countIslands([[1, 1], [0, 1]])`):**

| Step | cell | action | islands |
|---|---|---|---|
| 1 | (0,0) | land, not visited: islands + 1, explore | 1 |
| 2 | (1,0) | water, stop | 1 |
| 3 | (0,1), then (1,1) | land, marked visited | 1 |
| 4 | cells beyond the edge | outside, stop | 1 |
| 5 | later cells in the scan | already visited, skipped | 1 |

**Time complexity:** O(r × c), r rows and c columns.

**Space complexity:** O(r × c) for the set and recursion in the worst case.

**Edge cases:** Empty grid; islands touching every edge; all water.

**Additional test:** `[[1, 0, 1], [1, 0, 1]]` has two islands.

### Solution 47: Zero Fill Makes Coins Free

```js
const assert = require('node:assert/strict');

function minCoinsNeeded(coins, amount) {
  const best = new Array(amount + 1).fill(Infinity);
  best[0] = 0;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total) {
        best[total] = Math.min(best[total], best[total - coin] + 1);
      }
    }
  }
  return best[amount] === Infinity ? -1 : best[amount];
}

assert.equal(minCoinsNeeded([1, 2, 5], 11), 3);
assert.equal(minCoinsNeeded([2], 3), -1);
assert.equal(minCoinsNeeded([5], 0), 0);
assert.equal(minCoinsNeeded([3, 7], 14), 2); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** Symptom: always `0`. Printing the table after the loops shows only zeros, because `Math.min(0, anything)` is 0. A table entry means "fewest coins for this amount", so before any way is found it must say "impossible", which loses every `min`: `Infinity`. Only amount 0 is truly free. If `Infinity` survives to the end, the amount cannot be made, so return `-1`.

**Dry run (call `minCoinsNeeded([2], 3)`):**

| Step | total | coin | best after |
|---|---|---|---|
| start | | | [0, Inf, Inf, Inf] |
| 1 | 1 | 2 (too big) | [0, Inf, Inf, Inf] |
| 2 | 2 | 2: min(Inf, 0 + 1) | [0, Inf, 1, Inf] |
| 3 | 3 | 2: min(Inf, Inf + 1) | [0, Inf, 1, Inf] |
| end | | `best[3]` is Infinity | return -1 |

**Time complexity:** O(amount × coins).

**Space complexity:** O(amount) for the table.

**Edge cases:** Amount 0; unreachable amounts; coins larger than the amount.

**Additional test:** `minCoinsNeeded([3, 7], 14)` returns `2` (7 + 7).

### Solution 48: Version 1.10 Is Older Than 1.9?

```js
const assert = require('node:assert/strict');

function compareVersions(first, second) {
  const firstParts = first.split('.');
  const secondParts = second.split('.');
  const length = Math.max(firstParts.length, secondParts.length);
  for (let index = 0; index < length; index += 1) {
    const left = Number(firstParts[index] || '0');
    const right = Number(secondParts[index] || '0');
    if (left < right) {
      return -1;
    }
    if (left > right) {
      return 1;
    }
  }
  return 0;
}

assert.equal(compareVersions('1.10', '1.9'), 1);
assert.equal(compareVersions('1.9', '1.10'), -1);
assert.equal(compareVersions('2.0', '2'), 0);
assert.equal(compareVersions('1.0.1', '1.0'), 1); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** Symptom: `'1.10'` compares as older than `'1.9'`, though 10 is larger than 9. `split` returns **text**, and `<` on two texts compares character by character, so `'10' < '9'`. Convert each part with `Number` before comparing. A missing part (`undefined`) becomes `'0'` first, so `'2'` and `'2.0'` match.

**Dry run (call `compareVersions('1.10', '1.9')`):**

| Step | index | left | right | action |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | equal, continue |
| 2 | 1 | 10 | 9 | 10 > 9, return 1 |

**Time complexity:** O(p), p the number of parts.

**Space complexity:** O(p) for the two part arrays.

**Edge cases:** Different lengths; trailing zeros; equal versions.

**Additional test:** `compareVersions('1.0.1', '1.0')` returns `1`.

### Solution 49: Negative Keys Pick Bucket Minus Two

```js
const assert = require('node:assert/strict');

function bucketIndex(key, size) {
  return ((key % size) + size) % size;
}

function putKey(buckets, key) {
  buckets[bucketIndex(key, buckets.length)].push(key);
}

assert.equal(bucketIndex(12, 5), 2);
assert.equal(bucketIndex(-7, 5), 3);
assert.equal(bucketIndex(-5, 5), 0);
const buckets = [[], [], [], [], []];
putKey(buckets, -7);
assert.deepEqual(buckets[3], [-7]);
assert.equal(bucketIndex(0, 1), 0); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** Symptom: `TypeError` in `putKey`, because `buckets[-2]` is `undefined`. In JavaScript the remainder has the sign of the left number: `-7 % 5` is `-2`, and `-5 % 5` is `-0`. Adding `size` lifts a remainder from the range `-(size-1)..0` into `1..size`, and a second `% size` maps `size` to 0. Adding before the second remainder also turns `-0` into plain `0`.

**Dry run (call `bucketIndex(-7, 5)`):**

| Step | expression | value |
|---|---|---|
| 1 | `-7 % 5` | -2 |
| 2 | `-2 + 5` | 3 |
| 3 | `3 % 5` | 3 |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** Negative multiples of `size` (the `-0` case); `size` of 1; zero.

**Additional test:** `bucketIndex(0, 1)` returns `0`.

### Solution 50: Hunt the Bug Through the Pipeline

```js
const assert = require('node:assert/strict');

function parseRecord(text) {
  const parts = text.split(':');
  return { name: parts[0], score: parts[1] };
}

function isValidRecord(record) {
  if (record.score === '') {
    return false;
  }
  const score = Number(record.score);
  return score >= 0 && score <= 100;
}

function summarizeScores(texts) {
  const records = texts.map(parseRecord);
  const valid = records.filter(isValidRecord);
  let total = 0;
  for (const record of valid) {
    total += Number(record.score);
  }
  return valid.length === 0 ? 0 : Math.round((total / valid.length) * 10) / 10;
}

assert.equal(summarizeScores(['Ana:80', 'Bo:90']), 85);
assert.equal(summarizeScores(['Ana:80', 'Bo:', 'Cy:abc', 'Di:100']), 90);
assert.equal(summarizeScores(['Cy:abc']), 0);
assert.equal(summarizeScores([]), 0);
assert.equal(summarizeScores(['A:1', 'B:2', 'C:2']), 1.7); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** Check each stage on one small input. `parseRecord('Bo:90')` gives `{ name: 'Bo', score: '90' }`: fine, the score is text on purpose. `isValidRecord({ score: '' })` returns `true`, because `Number('')` is 0: **bug 1**. Adding the valid scores gives `'090...'` text: **bug 2**, a missing `Number`. The divisor was `texts.length`, which counts invalid records too: **bug 3**; the average must divide by `valid.length`.

**Dry run (call `summarizeScores(['Ana:80', 'Bo:', 'Cy:abc', 'Di:100'])`):**

| Step | stage | result |
|---|---|---|
| 1 | parse | scores '80', '', 'abc', '100' as text |
| 2 | validate | Ana yes, Bo no (blank), Cy no (`NaN`), Di yes |
| 3 | total | 0 + 80 + 100 = 180 |
| 4 | average | 180 / 2 = 90 |

**Time complexity:** O(n), n the number of texts.

**Space complexity:** O(n) auxiliary for the record arrays.

**Edge cases:** All records invalid; empty input; rounding to one decimal (`1.666...` becomes `1.7`).

**Additional test:** `['A:1', 'B:2', 'C:2']` gives `1.7`.

