# Merge Sort: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Merge two sorted arrays correctly, with leftovers and a clear tie rule, in ascending and descending order.
- Write top-down and bottom-up merge sort, with or without a compare function, and trace both by hand.
- Draw and count the recursion tree: its depth, its merges, its comparisons and the work at each level.
- Explain stability, find the single character that breaks it, and sort strings and records by a key.
- Change the merge step to count inversions, remove duplicates, combine records or merge `k` lists.
- Use a shared buffer, a hybrid cutoff or natural runs, and merge sort a linked list.
- State time `O(n log n)` and auxiliary space `O(n)` correctly, saying what `n` is.

## The concept in brief

Merge sort is **divide and conquer**: cut the array into two halves, sort each half by the same method, and **merge** the two sorted halves into one. A single item (or none) is already sorted, so the recursion stops there. Merging walks one finger down each sorted pile, takes the smaller front item each time, and copies the leftovers when one pile is used up. The recursion tree has about `log2(n)` levels and every level handles `n` items, so the time is `O(n log n)` in every case. The merge writes into new arrays, so the auxiliary space is `O(n)`. When two items tie, taking the **left** one first keeps equal items in their original order: the sort is **stable**. A bottom-up version merges piles of width 1, 2, 4 and so on with loops instead of recursion. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
merge(left, right):    two fingers; while both piles have items, take the smaller front (left on a tie);
                       then copy what is left of the other pile
mergeSort(items):      if length <= 1 return a copy; middle = floor(length / 2);
                       return merge(mergeSort(first half), mergeSort(second half))
bottom-up:             width = 1, 2, 4, ...; merge neighbouring piles of that width until width >= length
```

- **Never call the built-in sorting method** (`sort` or `toSorted`), not even to check an answer: write the expected array as a literal.
- **Counting convention.** A **comparison** is one test of two items' order: `left[i] <= right[j]` in a merge loop (or a call of a supplied compare function). Copying leftovers costs no comparisons.
- **New arrays by default.** A sorting function returns a new array and leaves its input alone, unless the problem says "in place".
- **Where a tie is decided.** Taking the left item on a tie (`<=`) is what makes merge sort stable. Say it in a comment.
- **Reuse your merge.** Many problems build on Problem 01. Copy your `merge` into the file when a problem says to reuse it. Each solution below is self-contained, so it repeats the helper it needs.
- Say what `n` is in every complexity line. Use `assert.deepEqual` for arrays and objects and `assert.equal` for numbers, strings and booleans.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: Biggest Jump in a Merged Schedule

**Restate the task.** Two bus stops publish their departure times in minutes after midnight, each list sorted from earliest to latest. Riders may use either stop. Write `biggestJump(firstTimes, secondTimes)`, which returns the longest wait between two **consecutive** departures when both timetables are combined. With fewer than two departures the answer is `0`.

**Inputs and output.** Two arrays of whole numbers, each sorted ascending. Output: a number.

**By hand.** `[480, 540, 600]` and `[500, 520, 700]` combine into `480 500 520 540 600 700`. The gaps are 20, 20, 20, 60, 100, so the answer is `100`.

**Thinking.** Merging gives one sorted timeline. Neighbours in the timeline are the consecutive departures, so one scan over neighbours finds the biggest gap. Combining two lists is exactly the merge step, which needs no re-sorting.

```text
timeline = merge(firstTimes, secondTimes)
biggest = 0
for index from 1 to the last index of timeline:
    biggest = larger of biggest and (timeline[index] - timeline[index - 1])
return biggest
```

```js
function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function biggestJump(firstTimes, secondTimes) {
  const timeline = merge(firstTimes, secondTimes);
  let biggest = 0;
  for (let index = 1; index < timeline.length; index += 1) {
    const gap = timeline[index] - timeline[index - 1];
    if (gap > biggest) {
      biggest = gap;
    }
  }
  return biggest;
}

console.log(biggestJump([480, 540, 600], [500, 520, 700]));
console.log(biggestJump([60], []));
console.log(biggestJump([], []));
```

```output
100
0
0
```

**Why it works, by trace.** The merge produces `480 500 520 540 600 700`, and the scan sees gaps 20, 20, 20, 60 and 100, keeping the largest. One departure, or none, never enters the loop. Time `O(n + m)`, auxiliary space `O(n + m)` for the timeline, where `n` and `m` are the list lengths.

### Worked Example 2: Largest Number From the Digits

**Restate the task.** Write `largestFromDigits(number)` for a non-negative whole number: rearrange its digits so that the result is as large as possible, and return it as a number.

**By hand.** `2051` has digits 2, 0, 5, 1. Biggest digit first gives `5210`.

**Thinking.** Sorting the digits from largest to smallest does it. Turn the number into a text with `String`, cut it into one-character strings with `split('')`, sort with merge sort using a compare function that puts bigger digits first, join, and convert back with `Number`. The compare function is negative when `a` goes first, so for "bigger first" it is `Number(b) - Number(a)`.

```js
function merge(left, right, compare) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSort(items, compare) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return merge(mergeSort(items.slice(0, middle), compare), mergeSort(items.slice(middle), compare), compare);
}

function largestFromDigits(number) {
  const digits = String(number).split('');
  const biggestFirst = mergeSort(digits, (a, b) => Number(b) - Number(a));
  return Number(biggestFirst.join(''));
}

console.log(largestFromDigits(2051));
console.log(largestFromDigits(7));
console.log(largestFromDigits(100));
console.log(largestFromDigits(0));
```

```output
5210
7
100
0
```

**Why it works, by trace.** `'2051'` becomes `['2','0','5','1']`. The sort orders them `5, 2, 1, 0`, and `'5210'` becomes the number `5210`. `100` stays `100` because its digits `1, 0, 0` are already biggest first. Time `O(d log d)` and space `O(d)`, where `d` is the number of digits.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples, then **trace one example by hand**: which fronts are compared, what is taken, where do the fingers move?
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line and one check per example, including an empty array and a one-item array.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read the trace and the complexity lines.
4. **Tick the Practice status boxes** as you go.
5. Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Zip Two Sorted Piles | Beginner | Merging two ascending arrays with two fingers |
| 2 | Cut the Pile in Two | Beginner | The divide step with `Math.floor` and `slice` |
| 3 | Merge Two Name Lists | Beginner | Merging strings in dictionary order |
| 4 | One Step of the Zipper | Beginner | A single merge step with explicit finger positions |
| 5 | Merge Descending Scores | Beginner | Flipping the comparison for largest-first piles |
| 6 | Top-Down Merge Sort | Beginner | Base case, divide, conquer and combine |
| 7 | Merge Sort With a Compare Function | Beginner | Passing the ordering rule in as a function |
| 8 | Depth of the Split Tree | Beginner | Counting the levels of the recursion tree |
| 9 | Count Merges and Calls | Beginner | Counting the calls and merges of a sort |
| 10 | Refuse Unsorted Input | Beginner | Checking the merge precondition and throwing |
| 11 | Fix the Lost Leftovers | Beginner | Repairing a merge that drops the tail |
| 12 | Where Did Each Item Come From | Beginner | Recording which pile wins each step, ties included |
| 13 | Fix the Lost Middle | Beginner | Repairing an off-by-one in the divide step |
| 14 | List the Subarrays | Beginner | Recording the piles visited by the divide step |
| 15 | Three Piles, Two Merges | Beginner | Reusing merge for three sorted piles |
| 16 | Merge With a Limit | Beginner | Stopping a merge after the first k items |
| 17 | Final Positions in a Merge | Beginner | Predicting where left items land, left first on ties |
| 18 | Merges in the Order They Happen | Beginner | Tracing which merge runs first in the recursion |
| 19 | Largest by Halving | Beginner | Divide and conquer without a merge step |
| 20 | Count the Merge Rounds | Beginner | Rounds needed to merge k lists in pairs |
| 21 | Bottom-Up Merge Sort | Basic | Doubling the pile width with loops only |
| 22 | Snapshot After Each Pass | Basic | Recording the array after every width |
| 23 | Sorted Union Without Duplicates | Basic | A merge that keeps one copy of equal values |
| 24 | Median of Two Sorted Piles | Basic | Merging only as far as the middle |
| 25 | Cross Inversions in One Merge | Basic | Counting larger-left pairs between two sorted piles |
| 26 | Contacts by Last Name | Basic | Stable sort of objects by a string field |
| 27 | Tally the Comparisons | Basic | Counting the comparisons a merge sort makes |
| 28 | Sizes at Each Level | Basic | Pile sizes at every level of the split tree |
| 29 | Bottom-Up Against Top-Down | Basic | Comparing two versions on the same input |
| 30 | Two-Pass Stable Sort | Basic | Sorting by two keys with two stable passes |
| 31 | Inversions While Merging | Intermediate | Counting every out-of-order pair in O(n log n) |
| 32 | Merge With Sentinels | Intermediate | Guard values instead of leftover loops |
| 33 | Skip the Merge When Ordered | Intermediate | A boundary check that saves comparisons |
| 34 | Merge Sort That Drops Duplicates | Intermediate | Removing duplicates during the merge |
| 35 | Pairwise Rounds of Merging | Intermediate | Merging k sorted lists by neighbouring pairs |
| 36 | Compute Each Key Once | Intermediate | Precomputing sort keys so the key function runs n times |
| 37 | Combine Matching Accounts | Intermediate | A merge that sums records with equal keys |
| 38 | Descending Without Flipping the Ties | Intermediate | Why reversing an ascending sort breaks stability |
| 39 | Cheapest Order to Merge Piles | Intermediate | Choosing the merge order that moves the fewest items |
| 40 | Comparisons Saved at Size n | Intermediate | A recurrence for the worst case, against n squared |
| 41 | Larger Items on the Left | Medium | Carrying original positions through a merge |
| 42 | Count the Doubled Pairs | Medium | A counting pass before each merge |
| 43 | How Different Are Two Rankings | Medium | Turning a rank comparison into an inversion count |
| 44 | Build the Worst Case | Medium | Undoing a merge to build a maximum-comparison input |
| 45 | Natural Merge Sort | Medium | Starting from the runs already in the data |
| 46 | Small Pieces by Insertion | Medium | A hybrid that stops recursing on small piles |
| 47 | Join Two Sorted Tables | Medium | A merge that pairs up runs of equal keys |
| 48 | Merge Inside One Array | Medium | One buffer and index ranges instead of slices |
| 49 | Sort a Linked List by Merging | Medium | Slow and fast pointers, cutting and relinking |
| 50 | Merge Runs Like a Binary Counter | Medium | A class that merges equal-sized runs as items arrive |

## Problems

### Problem 01: Zip Two Sorted Piles

- **Difficulty:** Beginner
- **Concepts:** merging, two index variables, copying leftovers, building a new array
- **Problem description:** Two teachers each sorted a pile of exam papers by student number, smallest first. Write `mergeTwoPiles(left, right)` that returns a **new** array holding every number from both piles in ascending order. Keep one finger on the top of each pile, take the smaller top number, and when one pile runs out copy the rest of the other. Do not change the inputs and do not use `sort`.
- **Input:** `left` and `right`, arrays of numbers, each already sorted ascending (duplicates allowed, either may be empty).
- **Output:** A new sorted array of length `left.length + right.length`.
- **Constraints:** `0 <= left.length, right.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeTwoPiles([2, 7, 9], [1, 8])
  Output: [1, 2, 7, 8, 9]
  Input:  mergeTwoPiles([], [4, 6])
  Output: [4, 6]
  Input:  mergeTwoPiles([5, 5], [5])
  Output: [5, 5, 5]
  ```

- **Explanation:** For the first example: `2` against `1` takes `1`; `2` against `8` takes `2`; `7` against `8` takes `7`; `9` against `8` takes `8`. The right pile is now empty, so the leftover `9` is copied.
- **Hints:**
  - **Hint 1:** The smallest number overall must be on top of one of the two piles. Which two numbers do you compare?
  - **Hint 2:** Use `leftIndex` and `rightIndex`, both starting at 0, and a `while` loop that runs while **both** piles still have a number. Move only the finger of the pile you took from.
  - **Hint 3:** After the main loop, at most one pile still has numbers. Add one small loop per pile that copies whatever remains, in order.
- **Starter code:**

  ```js
  function mergeTwoPiles(left, right) {
    // TODO: two fingers, take the smaller top, then copy the leftovers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Cut the Pile in Two

- **Difficulty:** Beginner
- **Concepts:** the divide step, `Math.floor`, `slice`, copying instead of changing
- **Problem description:** The first half of merge sort is cutting a pile in two. Write `splitInHalf(items)` that returns an object `{ left, right }`. `left` holds the first `Math.floor(items.length / 2)` items and `right` holds all the others, so for an odd length the **right** half is bigger by one. Both must be new arrays, and `items` must not change.
- **Input:** `items`, an array of any values.
- **Output:** An object with two new arrays, `left` and `right`.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  splitInHalf([1, 2, 3, 4, 5])
  Output: { left: [1, 2], right: [3, 4, 5] }
  Input:  splitInHalf([9, 8])
  Output: { left: [9], right: [8] }
  Input:  splitInHalf([7])
  Output: { left: [], right: [7] }
  Input:  splitInHalf([])
  Output: { left: [], right: [] }
  ```

- **Explanation:** `Math.floor(5 / 2)` is 2, so the left half has two items and the right half gets the remaining three. A single item cannot be cut into two non-empty halves, which is why merge sort stops before cutting piles of length 1.
- **Hints:**
  - **Hint 1:** First work out how many items the left half must hold. What does `Math.floor` do to `2.5`?
  - **Hint 2:** `items.slice(start, end)` copies the positions from `start` up to but **not** including `end`. `items.slice(start)` copies from `start` to the end.
  - **Hint 3:** The cut position is the floor of half the length. The left half is everything before the cut and the right half is everything from the cut onward: build each with `slice`, then return the two arrays together in one object.
- **Starter code:**

  ```js
  function splitInHalf(items) {
    // TODO: find the middle position, then return { left, right } made with slice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Merge Two Name Lists

- **Difficulty:** Beginner
- **Concepts:** merging strings, comparing strings with `<=`, duplicates
- **Problem description:** Two clubs each keep their member names in dictionary order. Write `mergeNameLists(firstNames, secondNames)` that returns one new list in dictionary order. A name that appears in both lists must appear twice. Every name starts with one capital letter followed by lower-case letters, so the plain comparison `a <= b` orders them like a dictionary. Take from the first list when two names are equal.
- **Input:** `firstNames` and `secondNames`, arrays of strings, each sorted in dictionary order.
- **Output:** A new sorted array with every name from both lists.
- **Constraints:** `0 <= length <= 5000` for each list. Names contain only letters, the first one capital.
- **Example:**

  ```text
  Input:  mergeNameLists(['Ada', 'Cy', 'Eve'], ['Ben', 'Dan'])
  Output: ['Ada', 'Ben', 'Cy', 'Dan', 'Eve']
  Input:  mergeNameLists(['Sam'], ['Sam'])
  Output: ['Sam', 'Sam']
  Input:  mergeNameLists([], ['Zed'])
  Output: ['Zed']
  ```

- **Explanation:** `'Ada'` is before `'Ben'` because `'A'` comes before `'B'`, then `'Ben'` is before `'Cy'`, and so on. Strings compare letter by letter from the left, exactly as numbers compare in the numeric merge.
- **Hints:**
  - **Hint 1:** Is this the same merge as for numbers? What changes besides the data?
  - **Hint 2:** JavaScript compares strings with `<`, `<=` and `>` using alphabetical (character code) order, so `'Ada' <= 'Ben'` is `true`.
  - **Hint 3:** Two fingers, take `first[i]` when `first[i] <= second[j]`, else take `second[j]`. Copy the leftovers of whichever list remains.
- **Starter code:**

  ```js
  function mergeNameLists(firstNames, secondNames) {
    // TODO: the numeric merge also works for strings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: One Step of the Zipper

- **Difficulty:** Beginner
- **Concepts:** merge state, one iteration at a time, returning several values in an object
- **Problem description:** A merge is a loop that repeats one small step. Write `zipperStep(left, right, leftIndex, rightIndex)` that performs **exactly one** step. The fingers sit at `leftIndex` and `rightIndex` (an index equal to the pile's length means "that pile is used up"). Take one item: the smaller of the two fronts (the left one on a tie), or the only available front if one pile is used up. Return `{ value, leftIndex, rightIndex }` with the taken value and the updated fingers. Do not change the arrays.
- **Input:** `left`, `right` sorted arrays of numbers; `leftIndex`, `rightIndex` whole numbers with `0 <= leftIndex <= left.length` and `0 <= rightIndex <= right.length`. At least one pile has an unused item.
- **Output:** An object `{ value, leftIndex, rightIndex }`.
- **Constraints:** Array lengths up to 10000.
- **Example:**

  ```text
  Input:  zipperStep([3, 6], [1, 8], 0, 0)
  Output: { value: 1, leftIndex: 0, rightIndex: 1 }
  Input:  zipperStep([3, 6], [1, 8], 0, 1)
  Output: { value: 3, leftIndex: 1, rightIndex: 1 }
  Input:  zipperStep([3], [8], 1, 0)
  Output: { value: 8, leftIndex: 1, rightIndex: 1 }
  ```

- **Explanation:** In the first call `3` is compared with `1`, and `1` is smaller, so only the right finger moves. In the third call the left pile is used up (`leftIndex` equals its length 1), so the right front `8` is taken without a comparison.
- **Hints:**
  - **Hint 1:** First ask whether each pile still has an unused item. Which cases are there?
  - **Hint 2:** Take from the left when the left pile has an item and either the right pile is used up or `left[leftIndex] <= right[rightIndex]`.
  - **Hint 3:** Compute `takeLeft` as a true/false value. If true, `value = left[leftIndex]` and the left finger moves; otherwise take from the right.
- **Starter code:**

  ```js
  function zipperStep(left, right, leftIndex, rightIndex) {
    // TODO: decide which pile to take from, then return { value, leftIndex, rightIndex }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Merge Descending Scores

- **Difficulty:** Beginner
- **Concepts:** merging in the opposite order, flipping the comparison, tie rule
- **Problem description:** Two leaderboards list scores from **highest to lowest**. Write `mergeDescending(left, right)` that returns a new array with all the scores, highest first. When the two front scores are equal, take the one from `left` first. The structure of the merge is the same as in Problem 01 with one comparison turned around.
- **Input:** `left` and `right`, arrays of numbers sorted from highest to lowest (duplicates allowed, either may be empty).
- **Output:** A new array sorted from highest to lowest.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  mergeDescending([90, 70, 70], [85, 70, 60])
  Output: [90, 85, 70, 70, 70, 60]
  Input:  mergeDescending([], [3, 1])
  Output: [3, 1]
  Input:  mergeDescending([5], [5])
  Output: [5, 5]
  ```

- **Explanation:** `90` beats `85`, then `85` beats `70`. The three `70`s then come out one after another, with the two from `left` first, and the leftover `60` is copied.
- **Hints:**
  - **Hint 1:** In ascending order you take the smaller front. Which front do you take in descending order?
  - **Hint 2:** Replace `<=` with `>=`, so a tie still takes the left item.
  - **Hint 3:** While both piles have scores, take `left[i]` when `left[i] >= right[j]`, otherwise `right[j]`. Then copy the leftovers.
- **Starter code:**

  ```js
  function mergeDescending(left, right) {
    // TODO: the same merge, but the bigger front goes first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Top-Down Merge Sort

- **Difficulty:** Beginner
- **Concepts:** recursion, base case, divide, conquer, combine
- **Problem description:** Write `mergeSort(items)` that returns a **new** array with the numbers in ascending order. Cut the array at `Math.floor(items.length / 2)`, sort each half by calling `mergeSort` on it, and merge the two sorted halves (copy your merge from Problem 01). A pile of 0 or 1 items is already sorted, which is where the recursion stops. The input array must not change and you must not use `sort`.
- **Input:** `items`, an array of numbers (duplicates and negatives allowed).
- **Output:** A new array with the same numbers in ascending order.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeSort([6, 3, 8, 1, 5, 2, 7, 4])
  Output: [1, 2, 3, 4, 5, 6, 7, 8]
  Input:  mergeSort([3, 1, 3, 2, 1])
  Output: [1, 1, 2, 3, 3]
  Input:  mergeSort([4])
  Output: [4]
  Input:  mergeSort([])
  Output: []
  ```

- **Explanation:** The eight numbers are cut into halves of four, then two, then one. The single numbers are already sorted, and the merges on the way back up build `[3, 6]`, `[1, 8]`, then `[1, 3, 6, 8]` and so on until all eight are in order.
- **Hints:**
  - **Hint 1:** When is a pile of numbers already sorted without doing any work?
  - **Hint 2:** The function calls itself twice, once per half. The two halves are smaller than the whole, so the calls make progress toward the base case.
  - **Hint 3:** If the length is at most 1, return a copy. Otherwise cut at the middle, sort the left half, sort the right half, and return the merge of the two sorted results.
- **Starter code:**

  ```js
  function mergeSort(items) {
    // TODO: base case, divide, conquer both halves, combine with a merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Merge Sort With a Compare Function

- **Difficulty:** Beginner
- **Concepts:** compare function, passing a function as a parameter, ties
- **Problem description:** A sorting rule is not always "smaller number first". Write `mergeSortWith(items, compare)` that sorts with a rule supplied by the caller. `compare(a, b)` returns a negative number when `a` must come first, `0` when they are tied, and a positive number when `b` must come first. Return a new array. Two items that tie must stay in the order they had in the input. Use merge sort, not `sort`.
- **Input:** `items`, an array of any values; `compare`, a function of two items.
- **Output:** A new array ordered by `compare`.
- **Constraints:** `0 <= items.length <= 10000`. `compare` is a consistent ordering rule.
- **Example:**

  ```text
  Input:  mergeSortWith([3, 9, 1], (a, b) => b - a)
  Output: [9, 3, 1]
  Input:  mergeSortWith([15, 22, 31, 42, 11], (a, b) => (a % 10) - (b % 10))
  Output: [31, 11, 22, 42, 15]
  Input:  mergeSortWith([], (a, b) => a - b)
  Output: []
  ```

- **Explanation:** The second rule orders by last digit. The last digits are 5, 2, 1, 2, 1, so `31` and `11` (last digit 1) come first, in their input order, then `22` and `42` (last digit 2) in their input order, then `15`.
- **Hints:**
  - **Hint 1:** Where in a merge sort do two items get compared with each other?
  - **Hint 2:** Replace `left[i] <= right[j]` with `compare(left[i], right[j]) <= 0`, and pass `compare` down into every recursive call and into the merge.
  - **Hint 3:** The merge takes the left item when `compare(left front, right front)` is zero or negative, which keeps ties in input order.
- **Starter code:**

  ```js
  function mergeSortWith(items, compare) {
    // TODO: merge sort where every comparison goes through compare
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Depth of the Split Tree

- **Difficulty:** Beginner
- **Concepts:** recursion tree, halving, counting levels
- **Problem description:** Merge sort cuts a pile of `n` items into a left half of `Math.floor(n / 2)` items and a right half with the rest, and keeps cutting until single items remain. The **depth** is the number of cuts on the longest path from the whole pile down to a single item. Write `splitDepth(pileSize)` that returns the depth for a pile of `pileSize` items, using recursion that mirrors the cuts. A pile of 1 has depth 0.
- **Input:** `pileSize`, a whole number of at least 1.
- **Output:** A whole number: the depth.
- **Constraints:** `1 <= pileSize <= 1000000000`.
- **Example:**

  ```text
  Input:  splitDepth(1)
  Output: 0
  Input:  splitDepth(8)
  Output: 3
  Input:  splitDepth(7)
  Output: 3
  Input:  splitDepth(1000000)
  Output: 20
  ```

- **Explanation:** `8` becomes `4`, then `2`, then `1`: three cuts. `7` becomes halves of 3 and 4, and the longest path follows the 4 (`4`, `2`, `1`), so the depth is again 3. A million items need only 20 levels, which is why `n log n` grows so slowly.
- **Hints:**
  - **Hint 1:** Draw the tree for 7 items. Which half is bigger, and does the longest path go through it?
  - **Hint 2:** The bigger half has `pileSize - Math.floor(pileSize / 2)` items. The depth of a pile is one cut plus the depth of its bigger half.
  - **Hint 3:** If the pile has 1 item, the depth is 0. Otherwise return 1 plus the depth of the bigger half.
- **Starter code:**

  ```js
  function splitDepth(pileSize) {
    // TODO: base case, then one cut plus the depth of the larger half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Count Merges and Calls

- **Difficulty:** Beginner
- **Concepts:** counting recursive calls, recursion tree, predicting then confirming
- **Problem description:** Write `countSortCalls(n)` that tells how many times top-down merge sort calls itself, and how many merges it performs, on `n` items. A call on `n` items makes two calls (on `Math.floor(n / 2)` and `n - Math.floor(n / 2)` items) and one merge, unless `n` is 0 or 1, which is a base case with no merge. Count by running the same recursion shape (do not use a formula), then spot the pattern in your results.
- **Input:** `n`, a whole number of at least 0.
- **Output:** An object `{ calls, merges }`. The first call counts as a call.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  countSortCalls(1)
  Output: { calls: 1, merges: 0 }
  Input:  countSortCalls(2)
  Output: { calls: 3, merges: 1 }
  Input:  countSortCalls(8)
  Output: { calls: 15, merges: 7 }
  Input:  countSortCalls(5)
  Output: { calls: 9, merges: 4 }
  ```

- **Explanation:** For `n = 5` the first call cuts into 2 and 3. The pile of 2 costs 3 calls and 1 merge, the pile of 3 costs 5 calls and 2 merges. Adding the first call and its merge gives `1 + 3 + 5 = 9` calls and `1 + 1 + 2 = 4` merges. Compare with `n`: 9 is `2 * 5 - 1` and 4 is `5 - 1`.
- **Hints:**
  - **Hint 1:** What does a call on 0 or 1 items cost?
  - **Hint 2:** For larger piles, the count is the count for the left half plus the count for the right half plus this call (and this merge).
  - **Hint 3:** Base case returns `{ calls: 1, merges: 0 }`. Otherwise recurse on both halves and add: `calls = 1 + leftCalls + rightCalls`, `merges = 1 + leftMerges + rightMerges`.
- **Starter code:**

  ```js
  function countSortCalls(n) {
    // TODO: recurse on the two halves and add up the counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Refuse Unsorted Input

- **Difficulty:** Beginner
- **Concepts:** precondition check, `throw`, error messages
- **Problem description:** `merge` only gives a sorted result when both inputs are sorted. A careful function checks that and says so. Write `mergeChecked(left, right)` that first checks that `left` is sorted ascending and throws `new Error('left is not sorted')` if not, then checks `right` and throws `new Error('right is not sorted')` if not. When both are fine, return the merged array. Equal neighbours count as sorted.
- **Input:** `left` and `right`, arrays of numbers.
- **Output:** The merged ascending array, or a thrown `Error`. Check `left` first.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  mergeChecked([1, 3], [2, 4])
  Output: [1, 2, 3, 4]
  Input:  mergeChecked([3, 1], [2])
  Output: throws Error: left is not sorted
  Input:  mergeChecked([1], [5, 2])
  Output: throws Error: right is not sorted
  Input:  mergeChecked([2, 2], [])
  Output: [2, 2]
  ```

- **Explanation:** In `[3, 1]` the neighbours `3` and `1` are out of order, so the left check fails before the right pile is looked at. An array of 0 or 1 items has no neighbours, so it is always sorted. Equal neighbours such as `2, 2` are in order.
- **Hints:**
  - **Hint 1:** What makes an array "not sorted"? Look at two neighbours.
  - **Hint 2:** Write a small helper that walks `index` from 1 to the end and reports `false` when `items[index - 1] > items[index]`.
  - **Hint 3:** Run the helper on `left`, then on `right`, throwing the matching error. If neither throws, do the ordinary merge.
- **Starter code:**

  ```js
  function mergeChecked(left, right) {
    // TODO: check both piles, throw on the first unsorted one, then merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Lost Leftovers

- **Difficulty:** Beginner
- **Concepts:** debugging, leftover loops, loop exit conditions
- **Problem description:** A student wrote `mergeWithLeftovers(left, right)`. It works for some inputs, but for others the result is **shorter** than `left.length + right.length`. The starter code below is the student's version. Find out why items go missing and fix the function so that it always returns every number from both piles in ascending order.
- **Input:** `left` and `right`, arrays of numbers, each sorted ascending.
- **Output:** A new sorted array containing all the numbers of both inputs.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  mergeWithLeftovers([1, 2], [3, 4, 5])
  Output: [1, 2, 3, 4, 5]     (the buggy version returns [1, 2])
  Input:  mergeWithLeftovers([5], [1, 2])
  Output: [1, 2, 5]           (the buggy version returns [1, 2])
  Input:  mergeWithLeftovers([], [])
  Output: []
  ```

- **Explanation:** In the first example the main loop takes `1` and `2` from `left` and then stops, because `left` is used up. The numbers `3, 4, 5` are still waiting in `right`, and nothing ever copies them.
- **Hints:**
  - **Hint 1:** The main loop runs only while **both** piles have items. What state are the piles in when it stops?
  - **Hint 2:** When the loop stops, one pile is empty and the other may not be. The remaining numbers are already sorted and already bigger than everything taken.
  - **Hint 3:** After the main loop, add one loop for each pile that copies the remaining items in order, using that pile's own finger.
- **Starter code:**

  ```js
  function mergeWithLeftovers(left, right) {
    const merged = [];
    let leftIndex = 0;
    let rightIndex = 0;
    while (leftIndex < left.length && rightIndex < right.length) {
      if (left[leftIndex] <= right[rightIndex]) {
        merged.push(left[leftIndex]);
        leftIndex += 1;
      } else {
        merged.push(right[rightIndex]);
        rightIndex += 1;
      }
    }
    // TODO: something is missing between the loop and the return
    return merged;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Where Did Each Item Come From

- **Difficulty:** Beginner
- **Concepts:** predicting a merge, recording decisions, ties
- **Problem description:** Before you code, predict by hand which pile wins each step of the merge `[1, 4]` with `[2, 3]`. Then write `mergeSources(left, right)` that returns an array with one entry per merged item, in output order: `'L'` if that item came from `left` and `'R'` if it came from `right`. When two fronts are equal, the left one wins. Leftover items count too.
- **Input:** `left` and `right`, arrays of numbers sorted ascending.
- **Output:** An array of the strings `'L'` and `'R'`, of length `left.length + right.length`.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  mergeSources([1, 4], [2, 3])
  Output: ['L', 'R', 'R', 'L']
  Input:  mergeSources([2], [2])
  Output: ['L', 'R']
  Input:  mergeSources([], [9, 9])
  Output: ['R', 'R']
  ```

- **Explanation:** For `[1, 4]` and `[2, 3]` the merged order is `1 2 3 4`: `1` is from the left, `2` and `3` are from the right, and `4` is a leftover from the left. In `[2]` with `[2]` the tie goes to the left item first.
- **Hints:**
  - **Hint 1:** Write the merged result for the first example next to the pile each number came from.
  - **Hint 2:** The merge loop already decides the pile at each step. Record that decision instead of the number.
  - **Hint 3:** In the main loop push `'L'` when taking from `left` and `'R'` when taking from `right`. In each leftover loop push the matching letter for every remaining item.
- **Starter code:**

  ```js
  function mergeSources(left, right) {
    // TODO: run the merge, but record 'L' or 'R' instead of the number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Lost Middle

- **Difficulty:** Beginner
- **Concepts:** debugging the divide step, `slice` boundaries, off-by-one errors
- **Problem description:** The merge below is correct, but the merge sort around it loses a number whenever the array has two or more items. The sorted result is missing an item that was in the input. Fix `mergeSortFixed(items)` so that it returns every item in ascending order. Only the divide step needs repair.
- **Input:** `items`, an array of numbers.
- **Output:** A new array with the same numbers, ascending.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeSortFixed([4, 1, 3, 2])
  Output: [1, 2, 3, 4]     (the buggy version returns [2, 4])
  Input:  mergeSortFixed([5, 3, 1])
  Output: [1, 3, 5]        (the buggy version returns [1, 5])
  Input:  mergeSortFixed([9])
  Output: [9]
  ```

- **Explanation:** For `[5, 3, 1]` the middle is 1. `slice(0, 1)` gives `[5]`, but `slice(2)` gives only `[1]`: the item at position 1 (the number `3`) belongs to neither half. In `[4, 1, 3, 2]` the same thing happens in several calls, so two numbers disappear.
- **Hints:**
  - **Hint 1:** Compare the length of the whole array with the lengths of the two halves. Do they add up?
  - **Hint 2:** `slice(0, middle)` stops just **before** position `middle`. Where must the second half start so that position `middle` is not skipped?
  - **Hint 3:** The second half begins exactly where the first half ends, at `middle`, not one step later.
- **Starter code:**

  ```js
  function merge(left, right) {
    const merged = [];
    let leftIndex = 0;
    let rightIndex = 0;
    while (leftIndex < left.length && rightIndex < right.length) {
      if (left[leftIndex] <= right[rightIndex]) {
        merged.push(left[leftIndex]);
        leftIndex += 1;
      } else {
        merged.push(right[rightIndex]);
        rightIndex += 1;
      }
    }
    while (leftIndex < left.length) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    }
    while (rightIndex < right.length) {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
    return merged;
  }

  function mergeSortFixed(items) {
    if (items.length <= 1) {
      return items.slice();
    }
    const middle = Math.floor(items.length / 2);
    const left = mergeSortFixed(items.slice(0, middle));
    const right = mergeSortFixed(items.slice(middle + 1)); // TODO: this line loses an item
    return merge(left, right);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: List the Subarrays

- **Difficulty:** Beginner
- **Concepts:** the divide step, recursion order, recording what each call sees
- **Problem description:** Write `splitPieces(items)` that lists every pile the divide step of top-down merge sort looks at, in the order the calls happen: first the whole array, then everything from its left half (in the same order, recursively), then everything from its right half. Each pile is a new array. The cut is at `Math.floor(items.length / 2)`, and piles of length 0 or 1 are listed but not cut.
- **Input:** `items`, an array of any values.
- **Output:** An array of arrays, in call order.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  splitPieces([5, 2, 4, 1])
  Output: [[5, 2, 4, 1], [5, 2], [5], [2], [4, 1], [4], [1]]
  Input:  splitPieces([3, 1, 2])
  Output: [[3, 1, 2], [3], [1, 2], [1], [2]]
  Input:  splitPieces([7])
  Output: [[7]]
  ```

- **Explanation:** `[5, 2, 4, 1]` is listed first, then its left half `[5, 2]` and everything under it (`[5]`, `[2]`), and only then the right half `[4, 1]` and its two single items. A pile of 7 has nothing under it.
- **Hints:**
  - **Hint 1:** Draw the tree for `[5, 2, 4, 1]` and read it top to bottom, left branch before right branch.
  - **Hint 2:** Each call records its own pile first, then appends whatever the call on the left half returns, then whatever the call on the right half returns.
  - **Hint 3:** Start a result list with a copy of `items`. If the length is at most 1, return it. Otherwise cut at the middle, recurse on both halves, and append the two returned lists (left first) to the result.
- **Starter code:**

  ```js
  function splitPieces(items) {
    // TODO: record this pile, then the pieces of the left half, then of the right half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Three Piles, Two Merges

- **Difficulty:** Beginner
- **Concepts:** reusing a merge, records, tie order across piles
- **Problem description:** Three warehouses each send a list of orders sorted by delivery `day`. Write `mergeThreePiles(first, second, third)` that returns one list ordered by `day`. Do it with two ordinary two-pile merges: merge `first` with `second`, then merge that result with `third`. When two orders have the same day, the order from the earlier warehouse (`first`, then `second`, then `third`) comes first. Orders are objects such as `{ day: 3, from: 'A' }`.
- **Input:** `first`, `second`, `third`: arrays of objects with a numeric `day`, each sorted by `day` ascending.
- **Output:** A new array of the same objects ordered by `day`, ties in warehouse order.
- **Constraints:** `0 <= length <= 5000` for each array.
- **Example:**

  ```text
  Input:  first  = [{ day: 1, from: 'A' }, { day: 3, from: 'A' }]
          second = [{ day: 3, from: 'B' }]
          third  = [{ day: 2, from: 'C' }, { day: 3, from: 'C' }]
  Output: days and warehouses: 1A, 2C, 3A, 3B, 3C
  ```

- **Explanation:** Merging `first` and `second` gives `1A, 3A, 3B` (the tie on day 3 goes to the left pile, `A`). Merging that with `third` gives `1A, 2C, 3A, 3B, 3C`: on every tie the item from the left pile, which already holds the earlier warehouses, goes first.
- **Hints:**
  - **Hint 1:** Can the merge you already have take a third pile directly? What if you merge two piles first?
  - **Hint 2:** Write the merge for objects by comparing `left[i].day` with `right[j].day` and taking the left on a tie.
  - **Hint 3:** Return the merge of (the merge of `first` and `second`) with `third`. Check who is on the left in each merge so that ties come out in warehouse order.
- **Starter code:**

  ```js
  function mergeThreePiles(first, second, third) {
    // TODO: merge first with second, then merge the result with third
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Merge With a Limit

- **Difficulty:** Beginner
- **Concepts:** stopping a merge early, loop conditions, work proportional to `k`
- **Problem description:** A leaderboard page shows only the first `k` entries of two combined sorted lists. Building the whole merged list would waste effort when the lists are long. Write `mergeFirstK(left, right, k)` that returns only the `k` smallest numbers of the merge, in ascending order (or all of them when there are fewer than `k`). Stop as soon as you have `k` numbers. Do not merge everything and cut afterwards.
- **Input:** `left` and `right`, arrays of numbers sorted ascending; `k`, a whole number.
- **Output:** A new array of length `min(k, left.length + right.length)`.
- **Constraints:** `0 <= k <= 20000`; `0 <= left.length, right.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeFirstK([1, 4, 9], [2, 3, 10, 11], 4)
  Output: [1, 2, 3, 4]
  Input:  mergeFirstK([1, 4, 9], [2, 3, 10, 11], 0)
  Output: []
  Input:  mergeFirstK([1], [2], 5)
  Output: [1, 2]
  ```

- **Explanation:** The merge order is `1, 2, 3, 4, 9, 10, 11`. The first four are `1, 2, 3, 4`, and the loop stops there, before `9`, `10` and `11` are touched. When `k` is larger than the total, every number is returned.
- **Hints:**
  - **Hint 1:** What are the two reasons the merge loop should stop?
  - **Hint 2:** One reason is that `k` numbers have been collected. The other is that both piles are used up.
  - **Hint 3:** Loop while the result is shorter than `k` and at least one pile has an unused item. Each step takes the smaller front, using the other pile alone when one is used up.
- **Starter code:**

  ```js
  function mergeFirstK(left, right, k) {
    // TODO: a merge loop that also stops once k numbers have been taken
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Final Positions in a Merge

- **Difficulty:** Beginner
- **Concepts:** predicting a merge, counting items that go first, tie rule
- **Problem description:** Merge `left` and `right` (the left item goes first on a tie). Write `positionsOfLeftItems(left, right)` that returns, for every item of `left`, the position (starting at 0) where that item ends up in the merged result, **without building the merged array**. For `left[i]`, its position is `i` plus the number of `right` items that must come before it.
- **Input:** `left` and `right`, arrays of numbers sorted ascending (duplicates allowed).
- **Output:** An array of length `left.length`: entry `i` is the final position of `left[i]`.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  positionsOfLeftItems([1, 4, 4], [2, 4, 5])
  Output: [0, 2, 3]
  Input:  positionsOfLeftItems([5], [1, 2])
  Output: [2]
  Input:  positionsOfLeftItems([], [1])
  Output: []
  ```

- **Explanation:** The merged array is `1, 2, 4, 4, 4, 5`. The left `1` lands at 0. The two left `4`s land at 2 and 3, **before** the right `4` at position 4, because a tie takes the left item first. Only the right item `2` is strictly smaller than a left `4`.
- **Hints:**
  - **Hint 1:** Before `left[i]` in the merged array come `i` left items and some right items. Which right items?
  - **Hint 2:** The right items that come first are exactly those **strictly smaller** than `left[i]` (equal ones go after it).
  - **Hint 3:** Keep a `rightIndex` that only moves forward: for each left item, advance it while `right[rightIndex] < left[i]`, then the position is `i + rightIndex`.
- **Starter code:**

  ```js
  function positionsOfLeftItems(left, right) {
    // TODO: one forward-only finger over right, one position per left item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Merges in the Order They Happen

- **Difficulty:** Beginner
- **Concepts:** the order of recursive calls, a merge happens after both halves are done, recording events
- **Problem description:** In top-down merge sort the merges do not all happen at once. The computer sorts the **whole left half** (merges included) before it even starts the right half, and a merge runs only after both of its halves are sorted. Write `mergeOrder(items)` that returns the merges in the exact order they are carried out. Each merge is an object `{ left, right }` holding the two sorted piles that are merged. Cut at `Math.floor(items.length / 2)`.
- **Input:** `items`, an array of numbers.
- **Output:** An array of `{ left, right }` objects in the order the merges happen. One item or none gives `[]`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  mergeOrder([4, 1, 3, 2])
  Output: [ { left: [4], right: [1] }, { left: [3], right: [2] }, { left: [1, 4], right: [2, 3] } ]
  Input:  mergeOrder([5, 9, 1])
  Output: [ { left: [9], right: [1] }, { left: [5], right: [1, 9] } ]
  Input:  mergeOrder([7])
  Output: []
  ```

- **Explanation:** For `[5, 9, 1]` the cut is `[5]` and `[9, 1]`. The left pile needs no merge. The right pile merges `[9]` with `[1]` first, and only then does the last merge combine `[5]` with the sorted `[1, 9]`.
- **Hints:**
  - **Hint 1:** Which merge in `[4, 1, 3, 2]` must wait for another merge to finish?
  - **Hint 2:** Write the usual recursive merge sort, and pass along an array that collects a record each time a merge is about to happen.
  - **Hint 3:** After both recursive calls return their sorted piles, push `{ left, right }` onto the log, then merge and return. Return the log at the end.
- **Starter code:**

  ```js
  function mergeOrder(items) {
    // TODO: top-down merge sort that records each merge as { left, right }, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Largest by Halving

- **Difficulty:** Beginner
- **Concepts:** divide and conquer without sorting, recursion, combining with a comparison
- **Problem description:** Divide and conquer is not only for sorting. Write `largestByHalving(numbers)` that finds the largest number by cutting the array in two halves at `Math.floor(numbers.length / 2)`, finding the largest of each half **by calling itself**, and returning the bigger of the two answers. Use recursion and no loops. An empty array has no largest number, so return `null`.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** The largest number, or `null` for an empty array.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  largestByHalving([3, 9, 2, 7])
  Output: 9
  Input:  largestByHalving([5])
  Output: 5
  Input:  largestByHalving([])
  Output: null
  Input:  largestByHalving([-4, -9])
  Output: -4
  ```

- **Explanation:** `[3, 9, 2, 7]` is cut into `[3, 9]` and `[2, 7]`. Their largest numbers are `9` and `7`, and the bigger of those is `9`. A single number is its own largest.
- **Hints:**
  - **Hint 1:** Which arrays can you answer without cutting?
  - **Hint 2:** For two or more numbers, the largest overall is the larger of the largest of the left half and the largest of the right half.
  - **Hint 3:** Return `null` for length 0 and the only item for length 1. Otherwise cut, recurse on both halves and compare the two answers with `>=` or `>`.
- **Starter code:**

  ```js
  function largestByHalving(numbers) {
    // TODO: base cases for 0 and 1 items, then combine the answers of the two halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Count the Merge Rounds

- **Difficulty:** Beginner
- **Concepts:** merging many lists in pairs, halving, rounds
- **Problem description:** A company has `listCount` sorted lists to combine into one. In each **round** the lists are paired up neighbour by neighbour (first with second, third with fourth, and so on) and each pair is merged into one list. If the number of lists is odd, the last list has no partner and simply waits for the next round. Write `mergeRoundsNeeded(listCount)` that returns how many rounds are needed until a single list remains. Zero or one list needs 0 rounds.
- **Input:** `listCount`, a whole number of at least 0.
- **Output:** A whole number: the rounds needed.
- **Constraints:** `0 <= listCount <= 1000000000`.
- **Example:**

  ```text
  Input:  mergeRoundsNeeded(1)
  Output: 0
  Input:  mergeRoundsNeeded(5)
  Output: 3
  Input:  mergeRoundsNeeded(8)
  Output: 3
  Input:  mergeRoundsNeeded(9)
  Output: 4
  ```

- **Explanation:** Five lists become three after round 1 (two merged pairs plus the waiting list), two after round 2, and one after round 3. Eight lists need 3 rounds (8, 4, 2, 1), and nine lists need one more because the ninth waits at first.
- **Hints:**
  - **Hint 1:** How many lists remain after one round for 4 lists? For 5? For 9?
  - **Hint 2:** The count after a round is `listCount` divided by 2, rounded **up**, because an odd one out stays.
  - **Hint 3:** Repeat "lists = round up of lists / 2, rounds + 1" while more than one list remains, and return the number of rounds. `Math.ceil` rounds up.
- **Starter code:**

  ```js
  function mergeRoundsNeeded(listCount) {
    // TODO: halve the list count (rounding up) until one list remains, counting the rounds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Bottom-Up Merge Sort

- **Difficulty:** Basic
- **Concepts:** iterative merge sort, pile width, nested loops, `slice` at the end of an array
- **Problem description:** Write `mergeSortBottomUp(items)` that sorts without recursion. Start with every item as its own sorted pile of width 1. In each round, merge neighbouring piles (the first two, the next two, and so on) into piles of twice the width, and keep doubling the width until one pile covers the whole array. A last pile with no partner is carried along unchanged. Return a new ascending array and leave the input alone. The function must not call itself.
- **Input:** `items`, an array of numbers.
- **Output:** A new array in ascending order.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeSortBottomUp([4, 3, 2, 1, 0])
  Output: [0, 1, 2, 3, 4]
  Input:  mergeSortBottomUp([4, 4, 1])
  Output: [1, 4, 4]
  Input:  mergeSortBottomUp([3])
  Output: [3]
  Input:  mergeSortBottomUp([])
  Output: []
  ```

- **Explanation:** For `[4, 3, 2, 1, 0]`: width 1 merges the pairs `[4] [3]` and `[2] [1]` and carries `[0]`, giving `3 4 1 2 0`. Width 2 gives `1 2 3 4 0`. Width 4 merges `[1 2 3 4]` with `[0]` to give `0 1 2 3 4`. Width 8 would be at least the length, so the loop stops.
- **Hints:**
  - **Hint 1:** What is the smallest sorted pile you can start with, and how many items does a pile hold after each round?
  - **Hint 2:** An outer loop doubles `width`. An inner loop steps `start` by `2 * width` and cuts two piles with `slice(start, start + width)` and `slice(start + width, start + 2 * width)`.
  - **Hint 3:** Merge the two cut piles (an empty right pile just copies the left) and append the result to a new array. When the inner loop ends, that new array becomes the working array for the next width. Stop when `width` is no longer smaller than the length.
- **Starter code:**

  ```js
  function mergeSortBottomUp(items) {
    // TODO: copy items, then repeat for width = 1, 2, 4, ...: merge neighbouring piles
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Snapshot After Each Pass

- **Difficulty:** Basic
- **Concepts:** tracing bottom-up merge sort, recording state, copying arrays
- **Problem description:** To understand bottom-up merge sort, watch the array after every round. Write `bottomUpSnapshots(items)` that runs bottom-up merge sort (widths 1, 2, 4, ...) and returns an array of snapshots: one copy of the whole working array after each width has been processed. An array of length 0 or 1 needs no round, so it returns `[]`. The last snapshot is the sorted array. Each snapshot must be its own array.
- **Input:** `items`, an array of numbers.
- **Output:** An array of arrays, one per round.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  bottomUpSnapshots([5, 2, 9, 1, 7])
  Output: [[2, 5, 1, 9, 7], [1, 2, 5, 9, 7], [1, 2, 5, 7, 9]]
  Input:  bottomUpSnapshots([2, 1])
  Output: [[1, 2]]
  Input:  bottomUpSnapshots([4])
  Output: []
  ```

- **Explanation:** After width 1 the pairs `[5 2]` and `[9 1]` are sorted and the `7` waits. After width 2 the first four items are one sorted pile. After width 4 the `7` has been merged in and the whole array is sorted. Five items need three rounds.
- **Hints:**
  - **Hint 1:** This is Problem 21 with one extra line per round.
  - **Hint 2:** After each width, push a **copy** of the working array into the answer. If you push the working array itself, later rounds could change what you stored.
  - **Hint 3:** Because every round builds a fresh array, pushing that array is safe. Use `slice()` anyway if you reuse arrays.
- **Starter code:**

  ```js
  function bottomUpSnapshots(items) {
    // TODO: bottom-up merge sort that stores a copy of the array after each width
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Sorted Union Without Duplicates

- **Difficulty:** Basic
- **Concepts:** merging with duplicate removal, comparing with the last written value
- **Problem description:** Two mailing lists of customer numbers are each sorted ascending, and either list may repeat a number. Write `sortedUnion(first, second)` that returns the numbers that appear in **either** list, sorted ascending, each number only once. Do it in a single merge pass: no sorting afterwards and no extra data structure.
- **Input:** `first` and `second`, arrays of numbers sorted ascending (duplicates allowed inside each).
- **Output:** A new ascending array without repeated values.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  sortedUnion([1, 1, 3, 5], [1, 2, 3, 3, 6])
  Output: [1, 2, 3, 5, 6]
  Input:  sortedUnion([4, 4], [])
  Output: [4]
  Input:  sortedUnion([], [])
  Output: []
  ```

- **Explanation:** The merge order is `1 1 1 2 3 3 3 5 6`. Keeping only the first of each run of equal numbers leaves `1 2 3 5 6`.
- **Hints:**
  - **Hint 1:** In a merge, equal numbers come out one after another. What do they have in common with the number just written?
  - **Hint 2:** Do the ordinary merge, but before writing a number compare it with the last number in the result.
  - **Hint 3:** Write the next merged number only when the result is empty or the number differs from the last one written. Equal numbers from the two lists then collapse together too.
- **Starter code:**

  ```js
  function sortedUnion(first, second) {
    // TODO: merge, but skip a number equal to the one just written
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Median of Two Sorted Piles

- **Difficulty:** Basic
- **Concepts:** merging only as far as needed, middle positions, even and odd totals
- **Problem description:** The **median** of a list is its middle value when sorted, or the average of the two middle values when the length is even. Two sorted lists hold test scores of two classes. Write `medianOfTwoSorted(first, second)` that returns the median of all the scores together. Walk the merge only as far as the middle position instead of building the whole merged list.
- **Input:** `first` and `second`, arrays of numbers sorted ascending; together they hold at least one number.
- **Output:** The median, as a number.
- **Constraints:** `1 <= first.length + second.length <= 20000`.
- **Example:**

  ```text
  Input:  medianOfTwoSorted([1, 3], [2])
  Output: 2
  Input:  medianOfTwoSorted([1, 2], [3, 4])
  Output: 2.5
  Input:  medianOfTwoSorted([], [5])
  Output: 5
  ```

- **Explanation:** `[1, 3]` with `[2]` merges to `1, 2, 3`, so the median is the middle value `2`. `[1, 2]` with `[3, 4]` merges to `1, 2, 3, 4`; the middle values are `2` and `3`, and their average is `2.5`.
- **Hints:**
  - **Hint 1:** For `total` numbers, which positions (counting from 0) hold the middle values for odd and even totals?
  - **Hint 2:** The lower middle is at `Math.floor((total - 1) / 2)` and the upper middle at `Math.floor(total / 2)`. For an odd total they are the same position.
  - **Hint 3:** Run merge steps one at a time. Remember the value taken at the lower position and at the upper position, stop after the upper one, and return their average.
- **Starter code:**

  ```js
  function medianOfTwoSorted(first, second) {
    // TODO: take merge steps up to the upper middle position and average the two middle values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Cross Inversions in One Merge

- **Difficulty:** Basic
- **Concepts:** counting pairs during a merge, the "items still waiting" idea
- **Problem description:** Count the pairs `(a, b)` where `a` comes from `left`, `b` comes from `right`, and `a > b` (the left number is bigger, so the pair is out of order). Both arrays are sorted ascending. Write `countCrossInversions(left, right)` that counts all such pairs in one pass, without checking every pair. Equal numbers are not counted.
- **Input:** `left` and `right`, arrays of numbers sorted ascending.
- **Output:** A whole number: how many pairs have the left number strictly bigger.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  countCrossInversions([2, 5, 9], [1, 6, 7])
  Output: 5
  Input:  countCrossInversions([1, 2], [3, 4])
  Output: 0
  Input:  countCrossInversions([5, 6], [1, 2])
  Output: 4
  Input:  countCrossInversions([2], [2])
  Output: 0
  ```

- **Explanation:** In the first example the pairs are `(2, 1)`, `(5, 1)`, `(9, 1)`, `(9, 6)` and `(9, 7)`: five in total. When a right number is taken during the merge, every left number still waiting is bigger than it.
- **Hints:**
  - **Hint 1:** In a merge, when does a right number get taken before some left numbers?
  - **Hint 2:** It happens exactly when that right number is strictly smaller than the left front, and then **all** left numbers from the front onward are bigger than it.
  - **Hint 3:** Merge with two fingers (no result array needed). When you take a right number, add `left.length - leftIndex` to the count. Take the left number on ties.
- **Starter code:**

  ```js
  function countCrossInversions(left, right) {
    // TODO: walk both piles; when a right number wins, add how many left numbers still wait
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Contacts by Last Name

- **Difficulty:** Basic
- **Concepts:** sorting objects by a string field, stability, not copying the objects
- **Problem description:** A phone book is a list of contacts such as `{ first: 'Zoe', last: 'Lee' }`. Write `sortContactsByLastName(contacts)` that returns a **new array** of the **same contact objects** ordered by `last` in dictionary order. Contacts with the same last name keep the order they had in the input. Use merge sort and compare the `last` fields only. Do not change the input array.
- **Input:** `contacts`, an array of objects with string fields `first` and `last` (each last name starts with a capital letter, the rest are lower case).
- **Output:** A new array holding the same objects in order.
- **Constraints:** `0 <= contacts.length <= 5000`.
- **Example:**

  ```text
  Input:  [{ first: 'Zoe', last: 'Lee' }, { first: 'Al', last: 'Cho' }, { first: 'Bo', last: 'Lee' }]
  Output: Al Cho, Zoe Lee, Bo Lee
  Input:  []
  Output: []
  ```

- **Explanation:** `Cho` sorts before `Lee`. The two `Lee` contacts tie, so `Zoe` (earlier in the input) stays before `Bo`. The result holds the very same objects, not copies.
- **Hints:**
  - **Hint 1:** Which field decides the order, and what happens when two last names are equal?
  - **Hint 2:** Use your merge sort shape. In the merge compare `left[i].last` with `right[j].last`.
  - **Hint 3:** Take the left contact when `left[i].last <= right[j].last`: a tie keeps the earlier contact first.
- **Starter code:**

  ```js
  function sortContactsByLastName(contacts) {
    // TODO: stable merge sort comparing the last field
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Tally the Comparisons

- **Difficulty:** Basic
- **Concepts:** counting operations, instrumenting an algorithm, best and worst input shapes
- **Problem description:** Write `tallyComparisons(items)` that sorts `items` with top-down merge sort and returns `{ sorted, comparisons }`. `comparisons` is the number of times two items were compared (`left[i] <= right[j]`) in the merge loops. Copying leftovers does not count. The cut is at `Math.floor(items.length / 2)`.
- **Input:** `items`, an array of numbers.
- **Output:** An object with the sorted array and the comparison count.
- **Constraints:** `0 <= items.length <= 5000`.
- **Example:**

  ```text
  Input:  tallyComparisons([6, 3, 8, 1, 5, 2, 7, 4])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 17 }
  Input:  tallyComparisons([1, 2, 3, 4, 5, 6, 7, 8])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 12 }
  Input:  tallyComparisons([2, 1])
  Output: { sorted: [1, 2], comparisons: 1 }
  Input:  tallyComparisons([9])
  Output: { sorted: [9], comparisons: 0 }
  ```

- **Explanation:** For `[2, 1]` the only merge compares `2` with `1` once. For eight items the merges use 4 + 3 + 3 + 7 = 17 comparisons in the scrambled case and 4 + 2 + 2 + 4 = 12 when the input is already sorted.
- **Hints:**
  - **Hint 1:** Where in merge sort are two items compared? Only there do you add to a counter.
  - **Hint 2:** Keep one counter in the outer function and let the helper functions change it, or have each merge return its own count and add them.
  - **Hint 3:** Add 1 right before each comparison in the merge loop. The base case and the leftover loops add nothing.
- **Starter code:**

  ```js
  function tallyComparisons(items) {
    // TODO: merge sort with a comparison counter, returning { sorted, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Sizes at Each Level

- **Difficulty:** Basic
- **Concepts:** recursion tree analysis, levels, floor and ceiling halves
- **Problem description:** Describe the recursion tree of merge sort by its levels. Write `sizesAtEachLevel(n)` that returns an array of levels. Level 0 is `[n]`. To build the next level, cut every pile of size 2 or more into `Math.floor(size / 2)` and `size - Math.floor(size / 2)` (left size first). Piles of size 1 are not cut and do not appear in the next level. Stop when no pile can be cut.
- **Input:** `n`, a whole number of at least 1.
- **Output:** An array of arrays of pile sizes, from the top level down.
- **Constraints:** `1 <= n <= 100000`.
- **Example:**

  ```text
  Input:  sizesAtEachLevel(7)
  Output: [[7], [3, 4], [1, 2, 2, 2], [1, 1, 1, 1, 1, 1]]
  Input:  sizesAtEachLevel(8)
  Output: [[8], [4, 4], [2, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1, 1]]
  Input:  sizesAtEachLevel(1)
  Output: [[1]]
  ```

- **Explanation:** `7` is cut into `3` and `4`. The `3` becomes `1, 2` and the `4` becomes `2, 2`, giving `[1, 2, 2, 2]`. The three piles of size 2 are cut once more and the pile of size 1 is not, so the last level has six piles. The sizes on each level add up to 7, 7, 7 and 6.
- **Hints:**
  - **Hint 1:** Write the levels for 5 and 6 by hand before coding.
  - **Hint 2:** Keep the current level as an array of sizes. Build the next level by looping over it and cutting only sizes greater than 1.
  - **Hint 3:** Start with `levels = [[n]]`. While the last level has a size above 1, build the next level from it, push it, and continue. Cut a size `s` into `Math.floor(s / 2)` and `s - Math.floor(s / 2)`.
- **Starter code:**

  ```js
  function sizesAtEachLevel(n) {
    // TODO: build the levels one by one, cutting every pile of size 2 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Bottom-Up Against Top-Down

- **Difficulty:** Basic
- **Concepts:** comparing two versions, counting comparisons, uneven lengths
- **Problem description:** Top-down and bottom-up merge sort give the same sorted result but may make different merges when the length is not a power of two. Write `compareSortVersions(items)` that runs both versions on `items` and returns `{ sameResult, topDownComparisons, bottomUpComparisons }`. Count only comparisons in the merge loops. Top-down cuts at `Math.floor(length / 2)`. Bottom-up merges neighbouring piles of width 1, 2, 4, ... and carries an unpaired last pile.
- **Input:** `items`, an array of numbers.
- **Output:** An object: `sameResult` is `true` when both sorted arrays are equal, followed by the two counts.
- **Constraints:** `0 <= items.length <= 5000`.
- **Example:**

  ```text
  Input:  compareSortVersions([5, 4, 3, 2, 1])
  Output: { sameResult: true, topDownComparisons: 7, bottomUpComparisons: 5 }
  Input:  compareSortVersions([1, 2, 3, 4, 5])
  Output: { sameResult: true, topDownComparisons: 5, bottomUpComparisons: 8 }
  Input:  compareSortVersions([8, 7, 6, 5, 4, 3, 2, 1])
  Output: { sameResult: true, topDownComparisons: 12, bottomUpComparisons: 12 }
  ```

- **Explanation:** For five items, top-down cuts `2 | 3` and bottom-up merges `4` with `1` at the end, so the merges differ and so do the counts. For eight items (a power of two) both versions perform exactly the same merges, so the counts match.
- **Hints:**
  - **Hint 1:** You need both sorts, each with its own counter. Which parts can they share?
  - **Hint 2:** A merge helper that returns the merged array and adds its comparisons to a counter object works for both versions.
  - **Hint 3:** Run top-down with one counter and bottom-up with another, then compare the sorted arrays item by item (a loop) and report the two counts.
- **Starter code:**

  ```js
  function compareSortVersions(items) {
    // TODO: run both merge sorts with separate comparison counters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Two-Pass Stable Sort

- **Difficulty:** Basic
- **Concepts:** stability put to use, sorting by two keys with two passes
- **Problem description:** A travel agency lists people as `{ name, city, age }`. They want the list ordered by `city` (dictionary order) and, **inside each city**, by `age` (youngest first); people with the same city and age keep their input order. Write `sortByCityThenAge(people)` using two passes of a **stable** merge sort, each comparing only **one** field: first sort by the less important key (`age`), then sort the result by the more important key (`city`). Return a new array.
- **Input:** `people`, an array of objects with `name`, `city` (string) and `age` (number).
- **Output:** A new array in the required order.
- **Constraints:** `0 <= people.length <= 5000`.
- **Example:**

  ```text
  Input:  [{ name: 'Ann', city: 'Oslo', age: 30 }, { name: 'Bob', city: 'Rome', age: 25 },
           { name: 'Cy', city: 'Oslo', age: 22 }, { name: 'Di', city: 'Rome', age: 25 }]
  Output: names in order: Cy, Ann, Bob, Di
  ```

- **Explanation:** Sorting by age gives `Cy 22, Bob 25, Di 25, Ann 30`. A stable sort by city then groups `Oslo` (`Cy, Ann`) and `Rome` (`Bob, Di`) without disturbing the age order inside each city. `Bob` and `Di` are tied on both keys and stay in input order.
- **Hints:**
  - **Hint 1:** What happens to the earlier ordering when a stable sort reorders by a new key?
  - **Hint 2:** Equal items under the second key keep the order the first pass gave them. So the less important key must be sorted first.
  - **Hint 3:** Write one stable merge sort that takes a function giving the key of an item. Call it with the age key, then with the city key on the result.
- **Starter code:**

  ```js
  function sortByCityThenAge(people) {
    // TODO: stable merge sort by age, then stable merge sort of that result by city
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Inversions While Merging

- **Difficulty:** Intermediate
- **Concepts:** counting during the merge, divide and conquer counting, an O(n log n) answer to an O(n²) question
- **Problem description:** An **inversion** is a pair of positions `i < j` with `items[i] > items[j]`: the pair is out of order. Bubble sort makes one swap per inversion, so the count tells you how scrambled a list is. Testing every pair takes about `n * n / 2` steps, too slow for 100000 numbers. Write `inversionsByMerging(items)` using merge sort: the answer is the inversions inside the left half, plus those inside the right half, plus the pairs that cross the middle (Problem 25, counted while merging). Equal numbers are not inversions. Do not change `items`.
- **Input:** `items`, an array of numbers.
- **Output:** A whole number: the number of inversions.
- **Constraints:** `0 <= items.length <= 100000`. The answer fits in a normal number.
- **Example:**

  ```text
  Input:  inversionsByMerging([2, 4, 1, 3, 5])
  Output: 3
  Input:  inversionsByMerging([5, 4, 3, 2, 1])
  Output: 10
  Input:  inversionsByMerging([2, 2])
  Output: 0
  ```

- **Explanation:** In `[2, 4, 1, 3, 5]` the out-of-order pairs are `(2, 1)`, `(4, 1)` and `(4, 3)`. During the last merge, `1` is taken while `2` and `4` still wait (2 pairs), and `3` is taken while `4` waits (1 pair).
- **Hints:**
  - **Hint 1:** Problem 25 counts the pairs between two sorted piles. What counts the pairs inside each pile?
  - **Hint 2:** Count in the merge step, and add the counts of the two recursive calls on top.
  - **Hint 3:** Keep one running total. In every merge, each time a right item is taken, add `left.length - leftIndex` to it; take the left item on ties. After the recursion, the total is the answer.
- **Starter code:**

  ```js
  function inversionsByMerging(items) {
    // TODO: merge sort that adds left.length - leftIndex whenever a right item wins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Merge With Sentinels

- **Difficulty:** Intermediate
- **Concepts:** sentinel (guard) values, removing special cases, not changing the caller's arrays
- **Problem description:** The usual merge needs two extra loops for leftovers. A **sentinel** is a guard value placed after the last real item so that a pile that is used up can never win a comparison. Write `mergeWithGuards(left, right)` for two ascending arrays of finite numbers. Put `Infinity` after the last item of each pile, then run **one** loop of exactly `left.length + right.length` steps: each step takes the smaller front item (the left one on ties). No leftover loops. Do not change the input arrays.
- **Input:** `left` and `right`, ascending arrays of finite numbers (never `Infinity` itself).
- **Output:** A new ascending array holding all the items.
- **Constraints:** `0 <= length <= 10000` for each array.
- **Example:**

  ```text
  Input:  mergeWithGuards([1, 4, 9], [2, 3, 10])
  Output: [1, 2, 3, 4, 9, 10]
  Input:  mergeWithGuards([], [5])
  Output: [5]
  Input:  mergeWithGuards([], [])
  Output: []
  ```

- **Explanation:** In the first example the left pile runs out after `9` is taken. Its front is then the guard `Infinity`, which loses to `10`, so `10` is taken without any special case.
- **Hints:**
  - **Hint 1:** What front value would always lose a comparison against a real number?
  - **Hint 2:** Make guarded copies of both arrays with `slice`, then push the guard onto the copies, never onto the originals.
  - **Hint 3:** Repeat `left.length + right.length` times: if `guardedLeft[leftIndex] <= guardedRight[rightIndex]` take the left front and move that finger, otherwise take the right front. The loop stops before both guards meet.
- **Starter code:**

  ```js
  function mergeWithGuards(left, right) {
    // TODO: guarded copies, then one loop of left.length + right.length steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Skip the Merge When Ordered

- **Difficulty:** Intermediate
- **Concepts:** a boundary check, counting comparisons, when an optimization pays off
- **Problem description:** If the largest item of the left pile is not bigger than the smallest item of the right pile, the two piles are already in order and need no merging: just copy one after the other. Write `mergeSortSkipping(items)` that returns `{ sorted, comparisons }`. Before every merge, test `left[left.length - 1] <= right[0]`; if it is true, join the piles without a merge. Otherwise merge normally. Every test of two items counts: the boundary check (one per merge call) and each comparison inside a merge loop. Cut at `Math.floor(items.length / 2)`.
- **Input:** `items`, an array of numbers.
- **Output:** `{ sorted, comparisons }` with the new sorted array and the count.
- **Constraints:** `0 <= items.length <= 5000`.
- **Example:**

  ```text
  Input:  mergeSortSkipping([1, 2, 3, 4, 5, 6, 7, 8])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 7 }
  Input:  mergeSortSkipping([6, 3, 8, 1, 5, 2, 7, 4])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 24 }
  Input:  mergeSortSkipping([9])
  Output: { sorted: [9], comparisons: 0 }
  ```

- **Explanation:** A sorted list makes 7 merge calls and every boundary check succeeds, so the cost is 7 (plain merge sort needs 12). The scrambled list passes only some checks and pays one extra comparison per merge call: 24, against 17 for the plain version.
- **Hints:**
  - **Hint 1:** Which two items decide whether two sorted piles are already in order?
  - **Hint 2:** Add 1 to the counter for the boundary check, then either join or call your counting merge.
  - **Hint 3:** After sorting both halves, add 1 to the count; if `left[last] <= right[0]`, push the left items and then the right items into a new array, else merge. Use `<=` so that ties keep input order.
- **Starter code:**

  ```js
  function mergeSortSkipping(items) {
    // TODO: top-down merge sort with a boundary check before each merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Merge Sort That Drops Duplicates

- **Difficulty:** Intermediate
- **Concepts:** removing duplicates inside the merge, equal fronts advance together, piles that are already distinct
- **Problem description:** Write `sortedDistinct(items)` that returns the numbers of `items` in ascending order, each value **once**. Do it with merge sort in which the merge drops duplicates: because both halves have already had their duplicates removed, an equal pair can only be one item from each pile. When the two fronts are equal, write that value once and move **both** fingers. Do not use `Set` and do not compare with the last written value (Problem 23 did that).
- **Input:** `items`, an array of numbers (repeats allowed).
- **Output:** A new ascending array without repeated values.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  sortedDistinct([4, 1, 4, 2, 1])
  Output: [1, 2, 4]
  Input:  sortedDistinct([7, 7, 7])
  Output: [7]
  Input:  sortedDistinct([])
  Output: []
  ```

- **Explanation:** For `[4, 1, 4, 2, 1]` the halves become `[1, 4]` and `[1, 2, 4]`. In the last merge `1` and `1` are equal (write one `1`), then `2` wins, then `4` and `4` are equal (write one `4`).
- **Hints:**
  - **Hint 1:** If a pile has no repeats, can it contain two equal fronts at once?
  - **Hint 2:** The merge now has three cases when comparing the fronts: smaller left, smaller right, equal.
  - **Hint 3:** Left smaller: take left. Right smaller: take right. Equal: take one and advance both fingers. Copy the leftovers as usual. The base case returns a copy of a pile of 0 or 1 items.
- **Starter code:**

  ```js
  function sortedDistinct(items) {
    // TODO: merge sort whose merge writes equal fronts once and advances both fingers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Pairwise Rounds of Merging

- **Difficulty:** Intermediate
- **Concepts:** merging `k` sorted lists, neighbouring pairs, rounds, the odd list waiting
- **Problem description:** A search engine receives `k` result lists, each sorted ascending. Write `mergeManyLists(lists)` that returns one ascending array of all the numbers. Use rounds: in each round pair the lists neighbour by neighbour (first with second, third with fourth, ...), merge every pair with the two-pile merge, and let an unpaired last list wait. Repeat until one list is left. Zero lists give `[]`. Do not change the input lists, and the returned array must be a new array even when there is only one list.
- **Input:** `lists`, an array of ascending arrays of numbers (some may be empty).
- **Output:** One ascending array.
- **Constraints:** `0 <= lists.length <= 1000`; at most 100000 numbers in total.
- **Example:**

  ```text
  Input:  mergeManyLists([[1, 4], [2, 5], [3]])
  Output: [1, 2, 3, 4, 5]
  Input:  mergeManyLists([[7]])
  Output: [7]
  Input:  mergeManyLists([[], []])
  Output: []
  ```

- **Explanation:** In round 1 the first two lists merge into `[1, 2, 4, 5]` and `[3]` waits. In round 2 those two lists merge into the answer.
- **Hints:**
  - **Hint 1:** After one round of pairing, how many lists are left?
  - **Hint 2:** Build the next round in a new array: look at index `0, 2, 4, ...` and check whether a partner exists.
  - **Hint 3:** While more than one list remains: next = [ ]; for each even index, push merge(list at index, list at index + 1) if the partner exists, else push the lone list; then the next round becomes the current one. Return a copy of the survivor.
- **Starter code:**

  ```js
  function mergeManyLists(lists) {
    // TODO: pair neighbouring lists, merge each pair, repeat until one list is left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Compute Each Key Once

- **Difficulty:** Intermediate
- **Concepts:** sorting by a computed key, decorate then sort then undecorate, counting function calls, stability
- **Problem description:** Sorting by a key means comparing `getKey(item)` values. If `getKey` is slow (it parses text or looks up a price), a merge that calls it inside every comparison calls it about twice per comparison, which is many times per item. Write `sortByKeyOnce(items, getKey)` that calls `getKey` **exactly once per item**: first build an array of `{ item, key }` pairs, then merge sort the pairs by `key` (the left pair wins ties), then return the items in the new order. Return a new array and do not change `items`.
- **Input:** `items`, an array of anything; `getKey`, a function that returns a number or a string for an item.
- **Output:** A new array of the same items, ordered by key, ties in input order.
- **Constraints:** `0 <= items.length <= 5000`. Keys are compared with `<=`.
- **Example:**

  ```text
  Input:  sortByKeyOnce(['pear', 'fig', 'apple', 'kiwi'], (word) => word.length)
  Output: ['fig', 'pear', 'kiwi', 'apple']   (getKey was called 4 times)
  Input:  sortByKeyOnce([], (word) => word.length)
  Output: []   (getKey was never called)
  ```

- **Explanation:** The keys are `4, 3, 5, 4`. `fig` (3) comes first. `pear` and `kiwi` both have key 4 and keep their input order, then `apple` (5) comes last. Each of the four words was measured once, however many comparisons the sort made.
- **Hints:**
  - **Hint 1:** Where would a pair object remember a key so that nobody has to compute it again?
  - **Hint 2:** Loop over `items` once to build the pairs, and write the merge sort so that it compares `left[i].key` with `right[j].key`.
  - **Hint 3:** pairs = for each item, `{ item, key: getKey(item) }`. Merge sort the pairs, taking the left pair when its key is `<=` the right key. Then collect `pair.item` for each sorted pair.
- **Starter code:**

  ```js
  function sortByKeyOnce(items, getKey) {
    // TODO: build { item, key } pairs, merge sort them by key, return the items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Combine Matching Accounts

- **Difficulty:** Intermediate
- **Concepts:** merge with a combine rule, a function passed in as a parameter, equal ids advance both fingers
- **Problem description:** Two branches each keep a ledger of `{ id, balance }` records, sorted by `id` ascending, with each id at most once per ledger. Write `combineAccounts(first, second, combine)` that merges the two ledgers into one ledger sorted by `id`. An id that appears in only one ledger is copied. An id that appears in both becomes **one** record whose balance is `combine(firstBalance, secondBalance)`. The function `combine` decides the rule: the caller may add the balances, keep the larger one, and so on. Return new record objects and do not change the inputs.
- **Input:** `first` and `second`, arrays of `{ id, balance }` sorted by `id`; `combine`, a function of two numbers.
- **Output:** A new sorted array of `{ id, balance }` records.
- **Constraints:** `0 <= length <= 5000` for each ledger.
- **Example:**

  ```text
  first  = [{ id: 1, balance: 50 }, { id: 4, balance: 10 }]
  second = [{ id: 1, balance: 25 }, { id: 3, balance: 5 }, { id: 4, balance: -10 }]
  Input:  combineAccounts(first, second, (a, b) => a + b)
  Output: ids 1, 3, 4 with balances 75, 5, 0
  Input:  combineAccounts(first, second, (a, b) => b)
  Output: ids 1, 3, 4 with balances 25, 5, -10
  ```

- **Explanation:** Id `3` is only in the second ledger, so it is copied. Ids `1` and `4` are in both, so `combine` receives the two balances: the sum rule gives `75` and `0`; the rule `(a, b) => b` keeps the second ledger's value.
- **Hints:**
  - **Hint 1:** Compare the two front ids. What should happen when they are equal?
  - **Hint 2:** The ordinary merge has two cases; here there are three: smaller first id, smaller second id, equal ids.
  - **Hint 3:** Equal ids: push `{ id, balance: combine(first[i].balance, second[j].balance) }` and move both fingers. Otherwise push a new copy of the smaller record and move one finger. Copy leftovers as new objects too.
- **Starter code:**

  ```js
  function combineAccounts(first, second, combine) {
    // TODO: three-case merge by id; equal ids use combine(firstBalance, secondBalance)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Descending Without Flipping the Ties

- **Difficulty:** Intermediate
- **Concepts:** stability and direction, why reversing a result breaks ties, choosing the tie rule
- **Problem description:** A leaderboard needs the highest score first, and players with the same score must stay in the order they were entered. A common shortcut is to sort ascending with a stable sort and then reverse the array. That flips every group of ties. Write `sortDescendingStable(records)` for records `{ name, score }` that returns a new array with the **highest score first** and ties in **input order**, using a merge sort whose merge takes the left record when `left.score >= right.score`. Do not reverse anything, do not change `records`.
- **Input:** `records`, an array of objects with a string `name` and a numeric `score`.
- **Output:** A new array of the same objects, descending by score, ties in input order.
- **Constraints:** `0 <= records.length <= 5000`.
- **Example:**

  ```text
  Input:  names in the order Ann 90, Bo 85, Cy 90, Di 85
  Output: names: Ann, Cy, Bo, Di
  Input:  []
  Output: []
  ```

- **Explanation:** Both 90-scorers come first, `Ann` before `Cy` as in the input. Then both 85-scorers, `Bo` before `Di`. Sorting ascending (`Bo, Di, Ann, Cy`) and reversing would give `Cy, Ann, Di, Bo`: every tie flipped.
- **Hints:**
  - **Hint 1:** In a descending merge, which front goes first when the scores differ? And when they are equal?
  - **Hint 2:** On a tie the **left** record came earlier in the input. Which comparison operator takes the left on a tie in descending order?
  - **Hint 3:** In the merge: if `left[i].score >= right[j].score` take the left record, otherwise take the right record. Split, sort both halves and merge exactly as in top-down merge sort.
- **Starter code:**

  ```js
  function sortDescendingStable(records) {
    // TODO: merge sort taking the left record when left.score >= right.score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Cheapest Order to Merge Piles

- **Difficulty:** Intermediate
- **Concepts:** the cost of a merge, choosing the order of merges, a greedy rule checked against brute force
- **Problem description:** You have sorted piles of the given `sizes`. Merging two piles of sizes `a` and `b` moves `a + b` items, and that is its **cost**. You may merge **any** two piles at each step (not only neighbours), and the merged pile can be merged again, until one pile remains. Write `cheapestMergeCost(sizes)` that returns the smallest possible total cost. The rule to use: always merge the **two smallest** piles. Items in early merges get moved again and again, so keep the early merges small.
- **Input:** `sizes`, an array of positive whole numbers (the pile sizes).
- **Output:** The minimum total cost, as a whole number. Zero or one pile costs `0`.
- **Constraints:** `0 <= sizes.length <= 1000`; every size is at most `1000`.
- **Example:**

  ```text
  Input:  cheapestMergeCost([10, 1, 1, 1])
  Output: 18
  Input:  cheapestMergeCost([4, 3, 2])
  Output: 14
  Input:  cheapestMergeCost([7])
  Output: 0
  ```

- **Explanation:** For `[4, 3, 2]` merge `2 + 3` (cost 5), leaving piles `[4, 5]`, then merge those (cost 9): total 14. Merging the first two piles first costs `7 + 9 = 16`. For `[10, 1, 1, 1]` the order `2`, `3`, `13` costs 18, but folding from the left costs `11 + 12 + 13 = 36`.
- **Hints:**
  - **Hint 1:** Try `[4, 3, 2]` with each pair merged first and compare the totals.
  - **Hint 2:** After a merge, the new pile (the sum) joins the others and may become part of the next two smallest.
  - **Hint 3:** total = 0. While more than one pile remains: find and remove the two smallest piles, `pair = their sum`, `total = total + pair`, put `pair` back. Return `total`.
- **Starter code:**

  ```js
  function cheapestMergeCost(sizes) {
    // TODO: repeatedly merge the two smallest piles, adding up the costs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Comparisons Saved at Size n

- **Difficulty:** Intermediate
- **Concepts:** a recurrence for the worst case, recursion tree reasoning, comparing against `n * (n - 1) / 2`
- **Problem description:** Merging two non-empty piles with `t` items in total needs at most `t - 1` comparisons (the last item needs none). So the **worst-case** comparisons of top-down merge sort satisfy: `worst(n) = 0` for `n <= 1`, and otherwise `worst(n) = worst(floor(n / 2)) + worst(n - floor(n / 2)) + (n - 1)`. A bubble or selection sort without early exit always makes `n * (n - 1) / 2` comparisons. Write `comparisonsSaved(n)` that returns `{ mergeSortWorst, quadraticWorst, saved }`, where `saved` is the quadratic count minus the merge sort count. Use recursion for `worst`.
- **Input:** `n`, a whole number of at least 1.
- **Output:** An object with three whole numbers.
- **Constraints:** `1 <= n <= 100000`.
- **Example:**

  ```text
  Input:  comparisonsSaved(8)
  Output: { mergeSortWorst: 17, quadraticWorst: 28, saved: 11 }
  Input:  comparisonsSaved(5)
  Output: { mergeSortWorst: 8, quadraticWorst: 10, saved: 2 }
  Input:  comparisonsSaved(1)
  Output: { mergeSortWorst: 0, quadraticWorst: 0, saved: 0 }
  ```

- **Explanation:** `worst(2) = 1`, `worst(3) = worst(1) + worst(2) + 2 = 3`, and `worst(5) = worst(2) + worst(3) + 4 = 8`. The quadratic count for 5 items is `5 * 4 / 2 = 10`, so merge sort saves 2. For tiny sizes such as 2 and 3 it saves nothing.
- **Hints:**
  - **Hint 1:** Work out `worst(1)`, `worst(2)`, `worst(3)` and `worst(4)` by hand first.
  - **Hint 2:** The recursion has the same shape as the sort itself: two smaller calls, plus the cost of one merge.
  - **Hint 3:** worst(n): if `n <= 1` return 0; `left = floor(n / 2)`; return worst(left) + worst(n - left) + (n - 1). The quadratic count is `n * (n - 1) / 2`.
- **Starter code:**

  ```js
  function comparisonsSaved(n) {
    // TODO: recursive worst-case count, the quadratic count, and their difference
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Larger Items on the Left

- **Difficulty:** Medium
- **Concepts:** merge sort on positions instead of values, carrying original indexes through a merge, a result stored by original position
- **Problem description:** People stand in a line and `heights[i]` is the height of the person at position `i`. For every person count how many people **in front** (at smaller positions) are strictly **taller**. Write `countLargerOnLeft(items)` that returns these counts in the original order. Checking every earlier person costs about `n * n / 2` steps. Instead merge sort the **positions**: order the list of positions `0, 1, 2, ...` by the values they point to. When a right position is taken before the left front, every left position still waiting is taller and stood earlier, so add that number to the count stored for the **right position**.
- **Input:** `items`, an array of numbers.
- **Output:** An array of the same length: `result[i]` is the number of `j < i` with `items[j] > items[i]`.
- **Constraints:** `0 <= items.length <= 50000`.
- **Example:**

  ```text
  Input:  countLargerOnLeft([5, 2, 6, 1])
  Output: [0, 1, 0, 3]
  Input:  countLargerOnLeft([3, 3])
  Output: [0, 0]
  Input:  countLargerOnLeft([])
  Output: []
  ```

- **Explanation:** The `2` has one larger item before it (`5`). The `6` has none. The `1` has three (`5`, `2` and `6`). Equal items do not count, so `[3, 3]` gives zeros.
- **Hints:**
  - **Hint 1:** The merge moves items around, but the counts must stay attached to where each item started. What can you carry through the merge to remember that?
  - **Hint 2:** Sort an array of **indexes**, comparing `items[leftIndexValue]` with `items[rightIndexValue]`, and keep a separate `counts` array indexed by original position.
  - **Hint 3:** When the right index wins (its item is strictly smaller than the left front's item), do `counts[thatRightIndex] += left.length - leftFinger`. Take the left index on ties. Return `counts` when the sort is done.
- **Starter code:**

  ```js
  function countLargerOnLeft(items) {
    // TODO: merge sort the positions and add left.length - leftIndex to the right position's count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Count the Doubled Pairs

- **Difficulty:** Medium
- **Concepts:** a counting pass before the merge, a condition that differs from the sort order, fingers that never move back
- **Problem description:** Count the pairs `i < j` with `items[i] > 2 * items[j]`. Checking all pairs is too slow for 50000 numbers. Use merge sort. After both halves are sorted, the pairs between them are counted in a **separate pass before the merge**, because the condition (`> 2 *`) is not the sorting condition (`<=`) and cannot be counted during the merge. For each right item in ascending order, move a left finger forward while `left[finger] <= 2 * rightItem`; every left item from the finger onward is more than double. The finger never moves back, because the right items grow. Then merge normally.
- **Input:** `items`, an array of whole numbers (negatives allowed).
- **Output:** The number of pairs.
- **Constraints:** `0 <= items.length <= 50000`; each value is between `-1000000000` and `1000000000`.
- **Example:**

  ```text
  Input:  countDoubledPairs([1, 3, 2, 3, 1])
  Output: 2
  Input:  countDoubledPairs([2, 4, 3, 5, 1])
  Output: 3
  Input:  countDoubledPairs([-5, -5])
  Output: 1
  ```

- **Explanation:** In `[2, 4, 3, 5, 1]` the pairs are `(4, 1)`, `(3, 1)` and `(5, 1)`, because each of `4`, `3` and `5` is more than `2 * 1`. The pair `(2, 1)` is not counted: `2` is not more than `2`. In `[-5, -5]`, `-5 > -10` is true.
- **Hints:**
  - **Hint 1:** Could the merge itself count these pairs, as it counts inversions? Why or why not?
  - **Hint 2:** Both halves are sorted, so for a growing right value the first left item that is large enough only moves to the right.
  - **Hint 3:** For each `value` in `right`: while `finger < left.length` and `left[finger] <= 2 * value`, move `finger` forward; then add `left.length - finger`. Afterwards merge `left` and `right` as usual and return the merged pile.
- **Starter code:**

  ```js
  function countDoubledPairs(items) {
    // TODO: merge sort with a counting pass (finger on the left pile) before each merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: How Different Are Two Rankings

- **Difficulty:** Medium
- **Concepts:** reducing a problem to counting inversions, a lookup table of positions, reusing a merge-sort counter
- **Problem description:** Two friends rank the same films, best first. Their **distance** is the number of pairs of films they put in opposite order. Write `rankingDistance(mine, yours)`. First build a lookup table from each film to its position in `yours`. Then rewrite `mine` as a list of those positions. The distance is the number of inversions of that list, which you count with merge sort (Problem 31). Do not compare every pair of films.
- **Input:** `mine` and `yours`, arrays of distinct strings that contain exactly the same films.
- **Output:** A whole number: the number of film pairs ranked in opposite order.
- **Constraints:** `0 <= mine.length === yours.length <= 50000`.
- **Example:**

  ```text
  Input:  rankingDistance(['Alien', 'Brazil', 'Casablanca', 'Dune'], ['Brazil', 'Alien', 'Dune', 'Casablanca'])
  Output: 2
  Input:  rankingDistance(['A', 'B', 'C'], ['C', 'B', 'A'])
  Output: 3
  Input:  rankingDistance([], [])
  Output: 0
  ```

- **Explanation:** In `yours`, `Alien` is at position 1, `Brazil` 0, `Casablanca` 3 and `Dune` 2. So `mine` becomes `[1, 0, 3, 2]`, which has two inversions: `(1, 0)` and `(3, 2)`. The friends disagree about Alien against Brazil and about Casablanca against Dune.
- **Hints:**
  - **Hint 1:** If both friends ranked the films identically, what would `mine` look like after you replace each film by its position in `yours`?
  - **Hint 2:** A `Map` from film to position gives the translation. After it, the question is "how many pairs are out of order in a list of numbers?".
  - **Hint 3:** positions = for each film in `mine`, `lookup.get(film)`. Return the number of inversions of `positions`, counted while merge sorting: add `left.length - leftIndex` whenever a right item wins a merge.
- **Starter code:**

  ```js
  function rankingDistance(mine, yours) {
    // TODO: translate mine into positions in yours, then count inversions with merge sort
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Build the Worst Case

- **Difficulty:** Medium
- **Concepts:** working backwards from a merge, the interleaving that forces every comparison, checking a claim by running it
- **Problem description:** A merge of `t` items makes `t - 1` comparisons exactly when **neither pile runs out early**, that is, when the two largest items are in different piles. Write `worstCaseInput(n)` that returns an arrangement of the numbers `1` to `n` for which the top-down merge sort of Problem 27 (cut at `Math.floor(length / 2)`) makes the **maximum** number of comparisons, the `worst(n)` of Problem 40. Build it backwards: start from the sorted list, decide which items form the left pile and which the right pile so that they interleave perfectly, then arrange each pile by the same method. Many arrangements work; any one is accepted.
- **Input:** `n`, a whole number of at least 1.
- **Output:** An array holding each of `1` to `n` once.
- **Constraints:** `1 <= n <= 5000`.
- **Example:**

  ```text
  Input:  worstCaseInput(1)
  Output: [1]
  Input:  worstCaseInput(4)
  Output: [4, 2, 3, 1]      (merge sort makes 5 comparisons, and worst(4) is 5)
  Input:  worstCaseInput(8)
  Output: [8, 4, 6, 2, 7, 3, 5, 1]      (17 comparisons, and worst(8) is 17)
  ```

- **Explanation:** In `[4, 2, 3, 1]` the halves `[4, 2]` and `[3, 1]` sort to `[2, 4]` and `[1, 3]`. Those interleave: `2` against `1`, `2` against `3`, `4` against `3`, three comparisons, which is all four items can need. The two small merges add one comparison each.
- **Hints:**
  - **Hint 1:** For the final merge of `[1, 2, 3, 4]`, put `4` and `3` in different piles. Which other items must go where so that the piles alternate?
  - **Hint 2:** The piles must alternate along the sorted order. The right pile is the larger one when `n` is odd, so start the alternation by giving the right pile the first item.
  - **Hint 3:** build(sortedValues): if it has 0 or 1 item return it. Items at positions 0, 2, 4, ... go to `rightValues`, positions 1, 3, 5, ... to `leftValues`. Return build(leftValues) followed by build(rightValues).
- **Starter code:**

  ```js
  function worstCaseInput(n) {
    // TODO: build the arrangement backwards by splitting 1..n into alternating piles
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Natural Merge Sort

- **Difficulty:** Medium
- **Concepts:** natural runs, merging neighbouring runs in rounds, input that is already partly sorted
- **Problem description:** A **run** is a maximal stretch of neighbouring items that never goes down (`previous <= current`). Real data often arrives in long runs, and the usual merge sort ignores them and cuts the array into single items anyway. A **natural merge sort** starts from the runs that are already there. Write `naturalMergeSort(items)` that returns `{ sorted, runs }`: first cut `items` into its runs (an item starts a new run when it is smaller than the one before it), then in each round merge neighbouring runs in pairs (an odd run waits), until one run remains. `runs` is the number of runs found at the start. Do not change `items`.
- **Input:** `items`, an array of numbers.
- **Output:** `{ sorted, runs }`. An empty array has `runs` equal to `0`.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  naturalMergeSort([5, 6, 7, 1, 2, 9, 3])
  Output: { sorted: [1, 2, 3, 5, 6, 7, 9], runs: 3 }
  Input:  naturalMergeSort([1, 2, 3])
  Output: { sorted: [1, 2, 3], runs: 1 }
  Input:  naturalMergeSort([3, 2, 1])
  Output: { sorted: [1, 2, 3], runs: 3 }
  ```

- **Explanation:** `[5, 6, 7, 1, 2, 9, 3]` falls into the runs `[5, 6, 7]`, `[1, 2, 9]` and `[3]`. Round 1 merges the first two runs, and `[3]` waits. Round 2 merges the two remaining runs. A fully sorted array is one run and needs no merge at all.
- **Hints:**
  - **Hint 1:** Walk through the array once. When do you start a new run?
  - **Hint 2:** Store each run as its own array, then reuse the pairing rounds of Problem 35 on the list of runs.
  - **Hint 3:** runs = [ ]; for each item, if the current run is not empty and its last item is greater than `item`, close the run and start a new one; push the item. Then, while more than one run remains, merge runs `0 + 1`, `2 + 3`, ... and let an unpaired run wait.
- **Starter code:**

  ```js
  function naturalMergeSort(items) {
    // TODO: cut into runs, then merge neighbouring runs in rounds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Small Pieces by Insertion

- **Difficulty:** Medium
- **Concepts:** a hybrid sort, a cutoff size, insertion sort on small piles, counting merges
- **Problem description:** For a tiny pile, the cuts and merges of merge sort cost more than a simple insertion sort. A **hybrid** sort stops cutting once a pile has at most `cutoff` items and sorts that pile by insertion instead (shift bigger items right while the item before is greater than the one being placed, using `>` so ties stay in order). Write `hybridMergeSort(items, cutoff)` that returns `{ sorted, merges }`, where `merges` is the number of two-pile merges performed. Cut at `Math.floor(length / 2)`. Do not change `items`.
- **Input:** `items`, an array of numbers; `cutoff`, a whole number of at least 1.
- **Output:** `{ sorted, merges }`.
- **Constraints:** `0 <= items.length <= 5000`.
- **Example:**

  ```text
  Input:  hybridMergeSort([5, 2, 9, 1, 7, 3, 8], 3)
  Output: { sorted: [1, 2, 3, 5, 7, 8, 9], merges: 2 }
  Input:  hybridMergeSort([5, 2, 9, 1, 7, 3, 8], 1)
  Output: { sorted: [1, 2, 3, 5, 7, 8, 9], merges: 6 }
  Input:  hybridMergeSort([5, 2, 9], 10)
  Output: { sorted: [2, 5, 9], merges: 0 }
  ```

- **Explanation:** With cutoff 3, the 7 items are cut into 3 and 4. The 3 items are sorted by insertion. The 4 are cut again into two piles of 2, each sorted by insertion, and merged. The last merge joins the two results: 2 merges. A cutoff of 1 is plain merge sort (`n - 1` merges), and a huge cutoff never merges.
- **Hints:**
  - **Hint 1:** What condition on the pile length replaces the usual base case of one item?
  - **Hint 2:** Sort a **copy** of a small pile by insertion: for each position, hold the item aside, shift bigger items right, drop it in the gap.
  - **Hint 3:** sort(pile): if `pile.length <= cutoff` return insertionSort(copy of pile). Otherwise cut, sort both halves, add 1 to `merges`, and return merge(left, right).
- **Starter code:**

  ```js
  function hybridMergeSort(items, cutoff) {
    // TODO: merge sort that sorts piles of at most cutoff items by insertion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Join Two Sorted Tables

- **Difficulty:** Medium
- **Concepts:** a merge that skips unmatched keys, groups of equal keys, pairing every match
- **Problem description:** A shop has a table of customers `{ key, a }` and a table of orders `{ key, b }`, where `key` is a customer number, and both tables are sorted by `key` ascending. A key may repeat in either table. Write `joinSorted(left, right)` that returns one `{ key, a, b }` object for **every** pair of a left record and a right record with the same key, ordered by `key`; inside one key, go through the left records in order and, for each, through the right records in order. Use the two fingers of a merge: advance the finger with the smaller key, and when the keys are equal, pair up the whole group of equal keys on both sides. Do not search with `indexOf` or `find`.
- **Input:** `left` and `right`, arrays of records sorted by `key` (numbers).
- **Output:** An array of `{ key, a, b }` objects.
- **Constraints:** `0 <= length <= 5000` for each table.
- **Example:**

  ```text
  left  = keys 1, 2, 2, 4 with a = x1, x2, x3, x4
  right = keys 2, 2, 3, 4 with b = y1, y2, y3, y4
  Input:  joinSorted(left, right)
  Output: key 2: x2+y1, x2+y2, x3+y1, x3+y2; key 4: x4+y4
  Input:  joinSorted([], right)
  Output: []
  ```

- **Explanation:** Key `1` has no match and key `3` has no match, so they vanish. Key `2` appears twice on each side, so it makes 2 x 2 = 4 pairs. Key `4` makes one.
- **Hints:**
  - **Hint 1:** In a merge, you copy the smaller front. What should you do with the smaller front when you only want matches?
  - **Hint 2:** When the fronts are equal, find where the run of that key ends on each side, then pair every left record of the run with every right record of the run.
  - **Hint 3:** If `left.key < right.key` move left; if `>` move right; else find `leftEnd` and `rightEnd` (first index with another key), push all pairs in two nested loops, and set both fingers to the ends.
- **Starter code:**

  ```js
  function joinSorted(left, right) {
    // TODO: two fingers; on equal keys pair up the whole group on each side
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Merge Inside One Array

- **Difficulty:** Medium
- **Concepts:** index ranges instead of `slice`, one shared buffer, sorting in place, half-open ranges
- **Problem description:** The `slice`-based merge sort creates new arrays at every call. Write `mergeSortWithBuffer(items)` that sorts `items` **in place** and returns the same array. Create exactly **one** extra array, the buffer, of the same length at the start, and never call `slice` inside the recursion. Work with index ranges: `sortRange(low, high)` sorts the stretch from `low` up to, but not including, `high`. It cuts at `middle = low + Math.floor((high - low) / 2)`, sorts both stretches, and merges them: copy the stretch into the buffer, then write the merged result back into `items`. Take the left item on ties.
- **Input:** `items`, an array of numbers.
- **Output:** The same array object, sorted ascending.
- **Constraints:** `0 <= items.length <= 50000`.
- **Example:**

  ```text
  Input:  const data = [5, 2, 4, 1]; mergeSortWithBuffer(data)
  Output: data is now [1, 2, 4, 5] and the call returned data itself
  Input:  mergeSortWithBuffer([])
  Output: []
  ```

- **Explanation:** The stretch `[0, 4)` is cut at 2. The stretches `[0, 2)` and `[2, 4)` are each sorted and merged through the buffer, then the whole `[0, 4)` stretch is merged, always reading from the buffer and writing into `items`.
- **Hints:**
  - **Hint 1:** If you merge `items[low..high)` into itself, you overwrite items you still need. Where can a safe copy live?
  - **Hint 2:** Copy the stretch into the buffer at the **same** index positions, then read from the buffer and write into `items` at a `writeIndex` starting at `low`.
  - **Hint 3:** merge(low, middle, high): copy `low..high` into the buffer; fingers `left = low`, `right = middle`; while both are in range write the smaller buffer item to `items[writeIndex]`; then copy any left leftovers. Right leftovers are already in place.
- **Starter code:**

  ```js
  function mergeSortWithBuffer(items) {
    // TODO: one buffer, sortRange(low, high) and a merge that writes back into items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Sort a Linked List by Merging

- **Difficulty:** Medium
- **Concepts:** slow and fast pointers, cutting a list in two, relinking nodes while merging, no arrays
- **Problem description:** Write `sortList(head)` that sorts a singly linked list by merge sort and returns the new head. Do **not** copy the values into an array and do not create new nodes: relink the nodes you have. To cut the list, find the end of the first half with a **slow** pointer (one step at a time) and a **fast** pointer (two steps at a time), and set that node's `next` to `null`. Sort both halves recursively, then merge them by relinking `next` pointers, taking from the first list on ties. The first half may be one node longer.
- **Input:** `head`, the first `ListNode` (`{ value, next }`), or `null` for an empty list.
- **Output:** The head of the sorted list (`null` for an empty list).
- **Constraints:** `0 <= number of nodes <= 50000`.
- **Example:**

  ```text
  Input:  sortList(4 -> 2 -> 1 -> 3)
  Output: 1 -> 2 -> 3 -> 4
  Input:  sortList(null)
  Output: null
  ```

- **Explanation:** The list `4 -> 2 -> 1 -> 3` is cut into `4 -> 2` and `1 -> 3`. They sort to `2 -> 4` and `1 -> 3`, and relinking the merge gives `1 -> 2 -> 3 -> 4`. The nodes are the original objects with new `next` links.
- **Hints:**
  - **Hint 1:** What is the base case for a list of zero or one node?
  - **Hint 2:** Start `slow` at the head and `fast` at the second node, and move them while `fast` and `fast.next` exist. Where does `slow` stop?
  - **Hint 3:** `slow` ends at the last node of the first half: `second = slow.next`, `slow.next = null`. Merge with a dummy start node and a `tail` pointer: attach the smaller front to `tail.next`, advance, and finally attach whichever list is left.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function sortList(head) {
    // TODO: split with slow and fast pointers, sort both halves, merge by relinking
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Merge Runs Like a Binary Counter

- **Difficulty:** Medium
- **Concepts:** sorting data that arrives one item at a time, runs of size 1, 2, 4, 8, carrying like binary addition, a class with state
- **Problem description:** Numbers arrive one at a time and you must always be able to list them in sorted order. Re-sorting after every arrival is wasteful. Write a class `StreamSorter` that keeps **runs**, each sorted, where level `i` holds either nothing or a run of exactly `2^i` numbers. `add(value)` starts a run of size 1 and **carries** like binary addition: while the current level already holds a run, merge the two (the older run on the left), empty that level and move up one; then store the run at the first empty level. `runSizes()` returns the sizes of the non-empty levels, smallest first. `toArray()` merges all runs into one sorted array and leaves the runs as they are.
- **Input:** `add` receives one number at a time. The class has no constructor arguments.
- **Output:** `runSizes()` returns an array of sizes; `toArray()` returns a new sorted array.
- **Constraints:** At most 20000 calls to `add`.
- **Example:**

  ```text
  After add(5), add(3), add(8), add(1), add(9):
    runSizes() -> [1, 4]
    toArray()  -> [1, 3, 5, 8, 9]
  After zero adds:
    runSizes() -> []    toArray() -> []
  ```

- **Explanation:** Five arrivals is `101` in binary, so there are runs of sizes 1 and 4. The fourth arrival (`1`) carried twice: it merged with `[8]` and then with `[3, 5]`, forming the run `[1, 3, 5, 8]`.
- **Hints:**
  - **Hint 1:** Write the sizes after 1, 2, 3, 4, 5 and 6 arrivals. What do you notice?
  - **Hint 2:** Keep an array `levels`; an empty level holds `null`. A carry is a loop that merges and moves to the next index.
  - **Hint 3:** add: `carry = [value]`, `level = 0`; while `levels[level]` exists, `carry = merge(levels[level], carry)`, clear it, `level + 1`. Store `carry` there (append a new level if needed). toArray: `result = []`; for each level from 0 upward, `result = merge(run, result)`.
- **Starter code:**

  ```js
  class StreamSorter {
    constructor() {
      // TODO: set up the levels
    }

    add(value) {
      // TODO: carry like binary addition, merging equal-sized runs
    }

    runSizes() {
      // TODO: sizes of the non-empty levels, smallest level first
    }

    toArray() {
      // TODO: merge all runs into one sorted array
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write `merge` with leftovers and a tie rule, and say which token makes it stable.
- [ ] I can write top-down merge sort, with a base case that covers the empty array, from memory.
- [ ] I can write bottom-up merge sort and trace its widths on an array whose length is not a power of two.
- [ ] I can draw the recursion tree and count its depth, its merges and its comparisons.
- [ ] I can sort objects and strings by a key with a stable merge sort and without the built-in `sort`.
- [ ] I can count inversions by adding `left.length - leftIndex` in the merge, and explain why.
- [ ] I can change the merge step to drop duplicates, combine records or count cross pairs.
- [ ] I can merge `k` sorted lists in pairs and explain why neighbouring pairs keep tie order.
- [ ] I can state the time and the auxiliary space of merge sort and say what the extra memory is for.
- [ ] I can dry-run a merge on paper with a table and match it to the code.

## Solutions and Explanations

### Solution 01: Zip Two Sorted Piles

```js
const assert = require('node:assert/strict');

function mergeTwoPiles(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

assert.deepEqual(mergeTwoPiles([2, 7, 9], [1, 8]), [1, 2, 7, 8, 9]);
assert.deepEqual(mergeTwoPiles([], [4, 6]), [4, 6]);
assert.deepEqual(mergeTwoPiles([5, 5], [5]), [5, 5, 5]);
assert.deepEqual(mergeTwoPiles([], []), []);
const first = [1, 3];
mergeTwoPiles(first, [2]);
assert.deepEqual(first, [1, 3]); // additional test: the input is not changed
console.log('Solution 01: all tests passed');
```

**Approach:** Each pile is sorted, so the smallest number not yet used is on top of one of the piles. Comparing the two tops and taking the smaller therefore always places the next number of the answer. Only the finger of the pile we took from moves. When one pile is used up, everything left in the other pile is already in order and at least as big as everything taken, so it is copied.

**Dry run:** `left = [2, 7, 9]`, `right = [1, 8]`.

| Step | leftIndex | rightIndex | compare | merged after |
|---|---|---|---|---|
| 1 | 0 | 0 | 2 <= 1 false | 1 |
| 2 | 0 | 1 | 2 <= 8 true | 1, 2 |
| 3 | 1 | 1 | 7 <= 8 true | 1, 2, 7 |
| 4 | 2 | 1 | 9 <= 8 false | 1, 2, 7, 8 |
| 5 | 2 | 2 | right is empty, copy leftover 9 | 1, 2, 7, 8, 9 |

**Time complexity:** O(n + m), where `n` and `m` are the lengths of the piles. Each number is placed once.

**Space complexity:** O(n + m) for the result. Apart from the result, only two indexes are used.

**Edge cases:** An empty pile makes the main loop skip, and the other pile is copied. Equal numbers are both kept. The inputs are never changed.

**Additional test:** `mergeTwoPiles([1, 3], [2])` leaves `[1, 3]` untouched (asserted above).

### Solution 02: Cut the Pile in Two

```js
const assert = require('node:assert/strict');

function splitInHalf(items) {
  const middle = Math.floor(items.length / 2);
  return {
    left: items.slice(0, middle),
    right: items.slice(middle),
  };
}

assert.deepEqual(splitInHalf([1, 2, 3, 4, 5]), { left: [1, 2], right: [3, 4, 5] });
assert.deepEqual(splitInHalf([9, 8]), { left: [9], right: [8] });
assert.deepEqual(splitInHalf([7]), { left: [], right: [7] });
assert.deepEqual(splitInHalf([]), { left: [], right: [] });
const original = [1, 2, 3, 4];
const halves = splitInHalf(original); // additional test: the halves are copies
halves.left.push(99);
assert.deepEqual(original, [1, 2, 3, 4]);
console.log('Solution 02: all tests passed');
```

**Approach:** `Math.floor(length / 2)` is the number of items in the left half, and it is also the index where the right half begins. `slice(0, middle)` copies the positions before `middle` and `slice(middle)` copies the rest. Together they cover every position once. `slice` returns new arrays, so changing a half never changes the original.

**Dry run:** `items = [1, 2, 3, 4, 5]`.

| Step | value | result |
|---|---|---|
| `items.length / 2` | 2.5 | |
| `Math.floor(2.5)` | 2 | `middle = 2` |
| `items.slice(0, 2)` | | `left = [1, 2]` |
| `items.slice(2)` | | `right = [3, 4, 5]` |

**Time complexity:** O(n), where `n` is the length: every item is copied once.

**Space complexity:** O(n) for the two new arrays.

**Edge cases:** An empty array gives two empty halves. A one-item array gives an empty left half and the item on the right, which is why merge sort needs a base case for length 1.

**Additional test:** pushing to `halves.left` leaves the original array unchanged (asserted above).

### Solution 03: Merge Two Name Lists

```js
const assert = require('node:assert/strict');

function mergeNameLists(firstNames, secondNames) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < firstNames.length && secondIndex < secondNames.length) {
    if (firstNames[firstIndex] <= secondNames[secondIndex]) {
      merged.push(firstNames[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(secondNames[secondIndex]);
      secondIndex += 1;
    }
  }
  while (firstIndex < firstNames.length) {
    merged.push(firstNames[firstIndex]);
    firstIndex += 1;
  }
  while (secondIndex < secondNames.length) {
    merged.push(secondNames[secondIndex]);
    secondIndex += 1;
  }
  return merged;
}

assert.deepEqual(mergeNameLists(['Ada', 'Cy', 'Eve'], ['Ben', 'Dan']), ['Ada', 'Ben', 'Cy', 'Dan', 'Eve']);
assert.deepEqual(mergeNameLists(['Sam'], ['Sam']), ['Sam', 'Sam']);
assert.deepEqual(mergeNameLists([], ['Zed']), ['Zed']);
assert.deepEqual(mergeNameLists([], []), []);
assert.deepEqual(mergeNameLists(['Al', 'Alan'], ['Alex']), ['Al', 'Alan', 'Alex']); // additional test: shared prefixes
console.log('Solution 03: all tests passed');
```

**Approach:** The merge never needs to know what the items are, only how to order two of them. `<=` on two strings compares them character by character from the left, so a shorter prefix such as `'Al'` comes before `'Alan'`. Because the comparison is the only change, the loop is the numeric merge with different data.

**Dry run:** `first = ['Ada', 'Cy', 'Eve']`, `second = ['Ben', 'Dan']`.

| Step | firstIndex | secondIndex | compare | merged after |
|---|---|---|---|---|
| 1 | 0 | 0 | 'Ada' <= 'Ben' true | Ada |
| 2 | 1 | 0 | 'Cy' <= 'Ben' false | Ada, Ben |
| 3 | 1 | 1 | 'Cy' <= 'Dan' true | Ada, Ben, Cy |
| 4 | 2 | 1 | 'Eve' <= 'Dan' false | Ada, Ben, Cy, Dan |
| 5 | 2 | 2 | second is empty, copy 'Eve' | Ada, Ben, Cy, Dan, Eve |

**Time complexity:** O(n + m) comparisons of names, where `n` and `m` are the list lengths. (Each comparison looks at a few characters, so the cost also depends on name length.)

**Space complexity:** O(n + m) for the result.

**Edge cases:** Empty lists, equal names (kept twice, first list first), and a name that is a prefix of another (the shorter one is smaller).

**Additional test:** `['Al', 'Alan']` merged with `['Alex']` gives `['Al', 'Alan', 'Alex']` (asserted above).

### Solution 04: One Step of the Zipper

```js
const assert = require('node:assert/strict');

function zipperStep(left, right, leftIndex, rightIndex) {
  const leftHasItem = leftIndex < left.length;
  const rightHasItem = rightIndex < right.length;
  const takeLeft = leftHasItem && (!rightHasItem || left[leftIndex] <= right[rightIndex]);

  if (takeLeft) {
    return { value: left[leftIndex], leftIndex: leftIndex + 1, rightIndex };
  }
  return { value: right[rightIndex], leftIndex, rightIndex: rightIndex + 1 };
}

assert.deepEqual(zipperStep([3, 6], [1, 8], 0, 0), { value: 1, leftIndex: 0, rightIndex: 1 });
assert.deepEqual(zipperStep([3, 6], [1, 8], 0, 1), { value: 3, leftIndex: 1, rightIndex: 1 });
assert.deepEqual(zipperStep([3], [8], 1, 0), { value: 8, leftIndex: 1, rightIndex: 1 });
assert.deepEqual(zipperStep([4], [4], 0, 0), { value: 4, leftIndex: 1, rightIndex: 0 }); // a tie takes the left item

// additional test: repeating the step builds the whole merge
const left = [2, 7, 9];
const right = [1, 8];
const merged = [];
let state = { value: null, leftIndex: 0, rightIndex: 0 };
while (state.leftIndex < left.length || state.rightIndex < right.length) {
  state = zipperStep(left, right, state.leftIndex, state.rightIndex);
  merged.push(state.value);
}
assert.deepEqual(merged, [1, 2, 7, 8, 9]);
console.log('Solution 04: all tests passed');
```

**Approach:** There are only two questions: does each pile still have an unused item, and, if both do, which front is smaller? The left pile is chosen when it has an item and either the right pile is used up or the left front is not bigger than the right front. The step builds a new object, so the caller keeps the old positions if it wants them. A whole merge is this step repeated until both piles are used up (the additional test does exactly that).

**Dry run:** `zipperStep([3, 6], [1, 8], 0, 1)`.

| Step | value computed | result |
|---|---|---|
| `leftHasItem` | 0 < 2 is true | true |
| `rightHasItem` | 1 < 2 is true | true |
| compare fronts | `left[0] <= right[1]` is `3 <= 8` | `takeLeft = true` |
| build the answer | | `{ value: 3, leftIndex: 1, rightIndex: 1 }` |

**Time complexity:** O(1): one comparison and one object.

**Space complexity:** O(1) auxiliary: the returned object holds three numbers.

**Edge cases:** A used-up left pile takes from the right without comparing, a used-up right pile takes from the left, and a tie takes the left item.

**Additional test:** Repeating the step from `(0, 0)` on `[2, 7, 9]` and `[1, 8]` produces `[1, 2, 7, 8, 9]` (asserted above).

### Solution 05: Merge Descending Scores

```js
const assert = require('node:assert/strict');

function mergeDescending(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] >= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

assert.deepEqual(mergeDescending([90, 70, 70], [85, 70, 60]), [90, 85, 70, 70, 70, 60]);
assert.deepEqual(mergeDescending([], [3, 1]), [3, 1]);
assert.deepEqual(mergeDescending([5], [5]), [5, 5]);
assert.deepEqual(mergeDescending([], []), []);
assert.deepEqual(mergeDescending([9, 4], [9, 2]), [9, 9, 4, 2]); // additional test: ties across piles
console.log('Solution 05: all tests passed');
```

**Approach:** In a pile sorted from highest to lowest, the top is the **biggest** remaining score, so the winner of each comparison is the bigger front. Turning `<=` into `>=` keeps the tie rule (left first) and everything else, including the leftover loops, stays the same.

**Dry run:** `left = [90, 70, 70]`, `right = [85, 70, 60]`.

| Step | leftIndex | rightIndex | compare | merged after |
|---|---|---|---|---|
| 1 | 0 | 0 | 90 >= 85 true | 90 |
| 2 | 1 | 0 | 70 >= 85 false | 90, 85 |
| 3 | 1 | 1 | 70 >= 70 true | 90, 85, 70 |
| 4 | 2 | 1 | 70 >= 70 true | 90, 85, 70, 70 |
| 5 | 3 | 1 | left is empty, copy 70 and 60 | 90, 85, 70, 70, 70, 60 |

**Time complexity:** O(n + m), where `n` and `m` are the lengths of the two arrays.

**Space complexity:** O(n + m) for the result.

**Edge cases:** Empty arrays, ties (the left score goes first, which matters when scores belong to records), and one array holding all the biggest scores.

**Additional test:** `mergeDescending([9, 4], [9, 2])` gives `[9, 9, 4, 2]` (asserted above).

### Solution 06: Top-Down Merge Sort

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSort(items) {
  if (items.length <= 1) {
    return items.slice(); // 0 or 1 items: already sorted
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSort(items.slice(0, middle));
  const right = mergeSort(items.slice(middle));
  return merge(left, right);
}

assert.deepEqual(mergeSort([6, 3, 8, 1, 5, 2, 7, 4]), [1, 2, 3, 4, 5, 6, 7, 8]);
assert.deepEqual(mergeSort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3]);
assert.deepEqual(mergeSort([4]), [4]);
assert.deepEqual(mergeSort([]), []);
const input = [5, -2, 9];
assert.deepEqual(mergeSort(input), [-2, 5, 9]); // additional test: negatives
assert.deepEqual(input, [5, -2, 9]); // and the input is unchanged
console.log('Solution 06: all tests passed');
```

**Approach:** Divide, conquer, combine. The base case (length 0 or 1) needs no work. Otherwise the two halves are each strictly shorter than the whole, so the recursion must reach the base case. The merge on the way back up does the sorting, because each merge receives two sorted halves.

**Dry run:** `mergeSort([5, 2, 4, 1])`. Merges happen in this order.

| Merge | left | right | result |
|---|---|---|---|
| 1 | [5] | [2] | [2, 5] |
| 2 | [4] | [1] | [1, 4] |
| 3 | [2, 5] | [1, 4] | [1, 2, 4, 5] |

**Time complexity:** O(n log n), where `n` is the number of items: about `log2(n)` levels, and each level merges `n` items in total.

**Space complexity:** O(n) auxiliary: the halves and merged arrays hold about `n` items at once, plus O(log n) of call stack. The result array is part of that.

**Edge cases:** Empty and one-item arrays take the base case. Duplicates are kept. Negative numbers work because only `<=` is used.

**Additional test:** `mergeSort([5, -2, 9])` gives `[-2, 5, 9]` and leaves the input alone (asserted above).

### Solution 07: Merge Sort With a Compare Function

```js
const assert = require('node:assert/strict');

function mergeWith(left, right, compare) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]); // a tie takes the left item, which keeps the sort stable
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSortWith(items, compare) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSortWith(items.slice(0, middle), compare);
  const right = mergeSortWith(items.slice(middle), compare);
  return mergeWith(left, right, compare);
}

assert.deepEqual(mergeSortWith([3, 9, 1], (a, b) => b - a), [9, 3, 1]);
assert.deepEqual(mergeSortWith([15, 22, 31, 42, 11], (a, b) => (a % 10) - (b % 10)), [31, 11, 22, 42, 15]);
assert.deepEqual(mergeSortWith([], (a, b) => a - b), []);
const words = ['pear', 'fig', 'kiwi', 'plum']; // additional test: strings by length, ties stay in order
assert.deepEqual(mergeSortWith(words, (a, b) => a.length - b.length), ['fig', 'pear', 'kiwi', 'plum']);
console.log('Solution 07: all tests passed');
```

**Approach:** The only place where two items are compared is the merge loop, so that is the only place that changes: `compare(leftFront, rightFront) <= 0` replaces `leftFront <= rightFront`. `compare` is passed into every recursive call. A tie (`0`) takes the left item, so equal items keep their input order.

**Dry run:** `mergeSortWith([15, 22, 31, 42, 11], lastDigit)` where `lastDigit` is `(a, b) => (a % 10) - (b % 10)`.

| Merge | left | right | compare outcomes | result |
|---|---|---|---|---|
| 1 | [15] | [22] | 5 - 2 = 3 (right first) | [22, 15] |
| 2 | [42] | [11] | 2 - 1 = 1 (right first) | [11, 42] |
| 3 | [31] | [11, 42] | 1 - 1 = 0 (tie, left first) | [31, 11, 42] |
| 4 | [22, 15] | [31, 11, 42] | 22 vs 31 right; 22 vs 11 right; 22 vs 42 tie, left; 15 vs 42 right; left leftover 15 | [31, 11, 22, 42, 15] |

**Time complexity:** O(n log n) calls of `compare`, where `n` is the number of items, if `compare` itself is O(1).

**Space complexity:** O(n) auxiliary for the halves and merged arrays, plus O(log n) call stack.

**Edge cases:** An empty array, one item, and ties (kept in input order). `compare` is never called on fewer than two items.

**Additional test:** Sorting `['pear', 'fig', 'kiwi', 'plum']` by length gives `['fig', 'pear', 'kiwi', 'plum']`: the three four-letter words keep their relative order (asserted above).

### Solution 08: Depth of the Split Tree

```js
const assert = require('node:assert/strict');

function splitDepth(pileSize) {
  if (pileSize <= 1) {
    return 0;
  }
  const largerHalf = pileSize - Math.floor(pileSize / 2);
  return 1 + splitDepth(largerHalf);
}

assert.equal(splitDepth(1), 0);
assert.equal(splitDepth(8), 3);
assert.equal(splitDepth(7), 3);
assert.equal(splitDepth(1000000), 20);
// additional test: the depth is the number of doublings needed to reach pileSize
for (let size = 1; size <= 1000; size += 1) {
  let doublings = 0;
  let capacity = 1;
  while (capacity < size) {
    capacity *= 2;
    doublings += 1;
  }
  assert.equal(splitDepth(size), doublings);
}
console.log('Solution 08: all tests passed');
```

**Approach:** The longest path in the tree always follows the bigger half, because a bigger pile needs at least as many more cuts. The bigger half of `n` items has `n - Math.floor(n / 2)` items (the same as `Math.ceil(n / 2)`). So the depth is one cut plus the depth of that bigger half, and a pile of 1 has depth 0. Each step roughly halves the size, so the depth is about `log2(n)`.

**Dry run:** `splitDepth(7)`.

| Call | pileSize | largerHalf | returns |
|---|---|---|---|
| 1 | 7 | 7 - 3 = 4 | 1 + splitDepth(4) |
| 2 | 4 | 4 - 2 = 2 | 1 + splitDepth(2) |
| 3 | 2 | 2 - 1 = 1 | 1 + splitDepth(1) |
| 4 | 1 | | 0 |

Unwinding: call 3 returns 1, call 2 returns 2, call 1 returns 3.

**Time complexity:** O(log n) calls, where `n` is `pileSize`, because the size roughly halves each call.

**Space complexity:** O(log n) for the call stack. Nothing else is stored.

**Edge cases:** `pileSize = 1` returns 0. Powers of two give exactly `log2(n)`. Other sizes give `log2(n)` rounded up.

**Additional test:** For every size from 1 to 1000 the answer equals the number of doublings needed to reach that size (asserted above).

### Solution 09: Count Merges and Calls

```js
const assert = require('node:assert/strict');

function countSortCalls(n) {
  if (n <= 1) {
    return { calls: 1, merges: 0 };
  }
  const leftSize = Math.floor(n / 2);
  const rightSize = n - leftSize;
  const leftCounts = countSortCalls(leftSize);
  const rightCounts = countSortCalls(rightSize);
  return {
    calls: 1 + leftCounts.calls + rightCounts.calls,
    merges: 1 + leftCounts.merges + rightCounts.merges,
  };
}

assert.deepEqual(countSortCalls(1), { calls: 1, merges: 0 });
assert.deepEqual(countSortCalls(2), { calls: 3, merges: 1 });
assert.deepEqual(countSortCalls(8), { calls: 15, merges: 7 });
assert.deepEqual(countSortCalls(5), { calls: 9, merges: 4 });
assert.deepEqual(countSortCalls(0), { calls: 1, merges: 0 });
// additional test: the pattern is calls = 2n - 1 and merges = n - 1
for (let n = 1; n <= 60; n += 1) {
  assert.deepEqual(countSortCalls(n), { calls: 2 * n - 1, merges: n - 1 });
}
console.log('Solution 09: all tests passed');
```

**Approach:** The recursion has the same shape as merge sort, so counting is the same walk: a base case costs one call and no merge, and every other call costs itself, one merge, and the cost of its two halves. The results reveal a pattern. The tree has `n` leaves (one per item) and every non-leaf call has two children, so there are `n - 1` non-leaf calls (each does one merge) and `2n - 1` calls in total.

**Dry run:** `countSortCalls(5)`.

| Call | n | splits into | calls | merges |
|---|---|---|---|---|
| A | 5 | 2 and 3 | 1 + B + C = 9 | 1 + B + C = 4 |
| B | 2 | 1 and 1 | 1 + 1 + 1 = 3 | 1 + 0 + 0 = 1 |
| C | 3 | 1 and 2 | 1 + 1 + 3 = 5 | 1 + 0 + 1 = 2 |

**Time complexity:** O(n) calls, where `n` is the item count, since the walk visits each of the `2n - 1` tree nodes once.

**Space complexity:** O(log n) for the call stack, because the recursion is as deep as the tree.

**Edge cases:** `n = 0` and `n = 1` are base cases. The numbers `2n - 1` and `n - 1` hold for every `n >= 1`.

**Additional test:** For `n` from 1 to 60 the results equal `{ calls: 2n - 1, merges: n - 1 }` (asserted above).

### Solution 10: Refuse Unsorted Input

```js
const assert = require('node:assert/strict');

function isSortedAscending(items) {
  for (let index = 1; index < items.length; index += 1) {
    if (items[index - 1] > items[index]) {
      return false;
    }
  }
  return true;
}

function mergeChecked(left, right) {
  if (!isSortedAscending(left)) {
    throw new Error('left is not sorted');
  }
  if (!isSortedAscending(right)) {
    throw new Error('right is not sorted');
  }
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

assert.deepEqual(mergeChecked([1, 3], [2, 4]), [1, 2, 3, 4]);
assert.throws(() => mergeChecked([3, 1], [2]), { message: 'left is not sorted' });
assert.throws(() => mergeChecked([1], [5, 2]), { message: 'right is not sorted' });
assert.deepEqual(mergeChecked([2, 2], []), [2, 2]);
assert.throws(() => mergeChecked([2, 1], [9, 3]), { message: 'left is not sorted' }); // additional test: left is reported first
console.log('Solution 10: all tests passed');
```

**Approach:** A sorted array has no neighbouring pair with the earlier item bigger. The helper walks the array once and returns `false` at the first such pair. `mergeChecked` runs it on the left pile and then the right pile, throwing a distinct message for each, and only then merges. The check costs one extra pass, which is cheap next to the merge itself.

**Dry run:** `mergeChecked([1], [5, 2])`.

| Step | what is checked | result |
|---|---|---|
| 1 | `isSortedAscending([1])`: the loop starts at index 1, which is not below length 1 | true |
| 2 | `isSortedAscending([5, 2])`: index 1 compares 5 > 2 | false, so throw `'right is not sorted'` |

**Time complexity:** O(n + m), where `n` and `m` are the lengths: two checks and one merge, each linear.

**Space complexity:** O(n + m) for the result when it succeeds, O(1) when it throws.

**Edge cases:** Arrays of length 0 or 1 are always sorted. Equal neighbours pass (`>` is used, not `>=`). Both arrays unsorted reports the left one.

**Additional test:** `mergeChecked([2, 1], [9, 3])` throws the **left** message, because the left pile is checked first (asserted above).

### Solution 11: Fix the Lost Leftovers

```js
const assert = require('node:assert/strict');

function mergeWithLeftovers(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

// The student's version, kept to show what went wrong (no leftover loops).
function mergeWithoutLeftovers(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  return merged;
}

assert.deepEqual(mergeWithLeftovers([1, 2], [3, 4, 5]), [1, 2, 3, 4, 5]);
assert.deepEqual(mergeWithLeftovers([5], [1, 2]), [1, 2, 5]);
assert.deepEqual(mergeWithLeftovers([], []), []);
assert.deepEqual(mergeWithoutLeftovers([5], [1, 2]), [1, 2]); // additional test: the bug loses the 5
console.log('Solution 11: all tests passed');
```

**Approach:** The main loop's condition uses `&&`, so it stops as soon as **one** pile is used up. The other pile may still hold items, and nothing copies them. After the main loop at most one pile has items left, they are already sorted, and every one of them is at least as big as everything already in `merged`. So two plain copy loops, one per pile, complete the job.

**Dry run:** `left = [5]`, `right = [1, 2]`.

| Step | leftIndex | rightIndex | action | merged after |
|---|---|---|---|---|
| 1 | 0 | 0 | 5 <= 1 false, take 1 | 1 |
| 2 | 0 | 1 | 5 <= 2 false, take 2 | 1, 2 |
| 3 | 0 | 2 | right is used up: main loop stops | 1, 2 |
| 4 | 0 | 2 | left leftover loop copies 5 (the buggy version stops at step 3) | 1, 2, 5 |

**Time complexity:** O(n + m), where `n` and `m` are the lengths: each item is placed once.

**Space complexity:** O(n + m) for the result.

**Edge cases:** Both piles empty, one pile empty, and the case where all items of one pile come after all items of the other (the other pile's items are all leftovers).

**Additional test:** The student's version returns `[1, 2]` for `[5]` and `[1, 2]`, losing the `5` (asserted above).

### Solution 12: Where Did Each Item Come From

```js
const assert = require('node:assert/strict');

function mergeSources(left, right) {
  const sources = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      sources.push('L'); // a tie also takes the left item
      leftIndex += 1;
    } else {
      sources.push('R');
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    sources.push('L');
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    sources.push('R');
    rightIndex += 1;
  }
  return sources;
}

assert.deepEqual(mergeSources([1, 4], [2, 3]), ['L', 'R', 'R', 'L']);
assert.deepEqual(mergeSources([2], [2]), ['L', 'R']);
assert.deepEqual(mergeSources([], [9, 9]), ['R', 'R']);
assert.deepEqual(mergeSources([], []), []);
assert.deepEqual(mergeSources([2, 2], [2]), ['L', 'L', 'R']); // additional test: left ties come first
console.log('Solution 12: all tests passed');
```

**Approach:** The merge already makes one decision per output item, namely which pile to take from. Recording `'L'` or `'R'` at that decision, instead of the number, gives the answer. The leftover loops record the pile they copy from. The result is the "shape" of the merge, and it shows the tie rule at work.

**Dry run:** `left = [1, 4]`, `right = [2, 3]`.

| Step | leftIndex | rightIndex | compare | sources after |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 <= 2 true | L |
| 2 | 1 | 0 | 4 <= 2 false | L, R |
| 3 | 1 | 1 | 4 <= 3 false | L, R, R |
| 4 | 1 | 2 | right is used up, leftover loop copies 4 | L, R, R, L |

**Time complexity:** O(n + m), where `n` and `m` are the lengths.

**Space complexity:** O(n + m) for the list of sources.

**Edge cases:** Equal values from both piles give `'L'` first. Empty piles give only the other letter. Both empty gives `[]`.

**Additional test:** `mergeSources([2, 2], [2])` is `['L', 'L', 'R']` (asserted above).

### Solution 13: Fix the Lost Middle

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSortFixed(items) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSortFixed(items.slice(0, middle));
  const right = mergeSortFixed(items.slice(middle)); // starts exactly where the left half ends
  return merge(left, right);
}

// The buggy divide step from the starter code, kept to show the missing item.
function mergeSortLosesMiddle(items) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return merge(mergeSortLosesMiddle(items.slice(0, middle)), mergeSortLosesMiddle(items.slice(middle + 1)));
}

assert.deepEqual(mergeSortFixed([4, 1, 3, 2]), [1, 2, 3, 4]);
assert.deepEqual(mergeSortFixed([5, 3, 1]), [1, 3, 5]);
assert.deepEqual(mergeSortFixed([9]), [9]);
assert.deepEqual(mergeSortFixed([]), []);
assert.deepEqual(mergeSortLosesMiddle([5, 3, 1]), [1, 5]); // additional test: the bug drops the 3
console.log('Solution 13: all tests passed');
```

**Approach:** `slice(0, middle)` copies positions `0` to `middle - 1`. The right half must therefore begin at `middle`, so that every position belongs to exactly one half. Writing `middle + 1` skips position `middle`, so that item is in neither half and disappears. A quick way to catch this kind of bug is to check that the two halves' lengths add up to the whole.

**Dry run:** `mergeSortFixed([5, 3, 1])`, comparing the buggy and the fixed second half.

| Step | buggy | fixed |
|---|---|---|
| middle | 1 | 1 |
| left half | `slice(0, 1)` = [5] | `slice(0, 1)` = [5] |
| right half | `slice(2)` = [1] | `slice(1)` = [3, 1] |
| items covered | 2 of 3 | 3 of 3 |
| final result | [1, 5] | [1, 3, 5] |

**Time complexity:** O(n log n), where `n` is the number of items.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** Arrays of length 0 or 1 return before the divide step, so they never show the bug. Length 2 already does: `slice(2)` is empty, so the second item vanishes. Always check that the output length equals the input length.

**Additional test:** The buggy divide step turns `[5, 3, 1]` into `[1, 5]`, which is missing the `3` (asserted above).

### Solution 14: List the Subarrays

```js
const assert = require('node:assert/strict');

function splitPieces(items) {
  const pieces = [items.slice()];
  if (items.length <= 1) {
    return pieces;
  }
  const middle = Math.floor(items.length / 2);
  const leftPieces = splitPieces(items.slice(0, middle));
  const rightPieces = splitPieces(items.slice(middle));
  for (const piece of leftPieces) {
    pieces.push(piece);
  }
  for (const piece of rightPieces) {
    pieces.push(piece);
  }
  return pieces;
}

assert.deepEqual(splitPieces([5, 2, 4, 1]), [[5, 2, 4, 1], [5, 2], [5], [2], [4, 1], [4], [1]]);
assert.deepEqual(splitPieces([3, 1, 2]), [[3, 1, 2], [3], [1, 2], [1], [2]]);
assert.deepEqual(splitPieces([7]), [[7]]);
assert.deepEqual(splitPieces([]), [[]]);
for (let length = 1; length <= 40; length += 1) { // additional test: a tree with n leaves has 2n - 1 piles
  const numbers = [];
  for (let position = 0; position < length; position += 1) {
    numbers.push(position);
  }
  assert.equal(splitPieces(numbers).length, 2 * length - 1);
}
console.log('Solution 14: all tests passed');
```

**Approach:** Each call lists its own pile first. If the pile has more than one item, it then asks for the pieces of the left half and the pieces of the right half and appends them in that order. This is a pre-order walk of the tree: a node, then the whole left subtree, then the whole right subtree. Copying with `slice` means no list shares an array with another.

**Dry run:** `splitPieces([5, 2, 4, 1])`.

| Call | items | its own pile added | then it appends |
|---|---|---|---|
| 1 | [5, 2, 4, 1] | [5, 2, 4, 1] | results of calls 2 and 5 |
| 2 | [5, 2] | [5, 2] | results of calls 3 and 4 |
| 3 | [5] | [5] | nothing (base case) |
| 4 | [2] | [2] | nothing |
| 5 | [4, 1] | [4, 1] | results of calls 6 and 7 (`[4]`, `[1]`) |

The final list reads `[5,2,4,1]`, `[5,2]`, `[5]`, `[2]`, `[4,1]`, `[4]`, `[1]`.

**Time complexity:** O(n log n), where `n` is the length: the tree has about `2n` piles, and the piles on one level hold `n` items in total, which are copied once per level.

**Space complexity:** O(n log n) for the output (every level holds a copy of all items), plus O(log n) call stack.

**Edge cases:** An empty array gives `[[]]` (the empty pile is still looked at). A one-item array gives one pile.

**Additional test:** For lengths 1 to 40 the number of piles is `2n - 1` (asserted above).

### Solution 15: Three Piles, Two Merges

```js
const assert = require('node:assert/strict');

function mergeByDay(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex].day <= right[rightIndex].day) {
      merged.push(left[leftIndex]); // a tie takes the left order
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeThreePiles(first, second, third) {
  const firstTwo = mergeByDay(first, second);
  return mergeByDay(firstTwo, third);
}

function describe(orders) {
  return orders.map((order) => order.day + order.from);
}

const first = [{ day: 1, from: 'A' }, { day: 3, from: 'A' }];
const second = [{ day: 3, from: 'B' }];
const third = [{ day: 2, from: 'C' }, { day: 3, from: 'C' }];
assert.deepEqual(describe(mergeThreePiles(first, second, third)), ['1A', '2C', '3A', '3B', '3C']);
assert.deepEqual(describe(mergeThreePiles([], [], [{ day: 5, from: 'C' }])), ['5C']);
assert.deepEqual(describe(mergeThreePiles([], [], [])), []);
assert.deepEqual(describe(mergeThreePiles([{ day: 4, from: 'A' }], [{ day: 4, from: 'B' }], [{ day: 4, from: 'C' }])), ['4A', '4B', '4C']); // additional test: a three-way tie
console.log('Solution 15: all tests passed');
```

**Approach:** Merging is reusable. Merging `first` with `second` gives one sorted pile, and merging that with `third` gives the final pile. For ties the rule "left first" does the right thing both times: in the first merge `first` is on the left, and in the second merge the combined pile (holding the earlier warehouses) is on the left of `third`. The same order of arguments would be wrong if we merged `third` first and put it on the left.

**Dry run:** `first = [1A, 3A]`, `second = [3B]`, `third = [2C, 3C]`.

| Merge | left | right | result |
|---|---|---|---|
| 1 | 1A, 3A | 3B | 1A, 3A, 3B (3A <= 3B, tie takes left) |
| 2 | 1A, 3A, 3B | 2C, 3C | 1A vs 2C: 1A; 3A vs 2C: 2C; 3A vs 3C: 3A (tie, left); 3B vs 3C: 3B (tie, left); leftover 3C |

Final order: `1A, 2C, 3A, 3B, 3C`.

**Time complexity:** O(a + b + c) for the first merge of `a` and `b` items plus the second merge of `a + b` and `c` items, which is O(2a + 2b + c): linear in the total number of items.

**Space complexity:** O(a + b + c) for the intermediate and the final arrays.

**Edge cases:** Empty piles, all three days equal (the order stays `A, B, C`), and one pile holding every order.

**Additional test:** Three orders on day 4 stay in the order `A, B, C` (asserted above).

### Solution 16: Merge With a Limit

```js
const assert = require('node:assert/strict');

function mergeFirstK(left, right, k) {
  const firstItems = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (firstItems.length < k && (leftIndex < left.length || rightIndex < right.length)) {
    const leftAvailable = leftIndex < left.length;
    const rightAvailable = rightIndex < right.length;
    if (leftAvailable && (!rightAvailable || left[leftIndex] <= right[rightIndex])) {
      firstItems.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      firstItems.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  return firstItems;
}

assert.deepEqual(mergeFirstK([1, 4, 9], [2, 3, 10, 11], 4), [1, 2, 3, 4]);
assert.deepEqual(mergeFirstK([1, 4, 9], [2, 3, 10, 11], 0), []);
assert.deepEqual(mergeFirstK([1], [2], 5), [1, 2]);
assert.deepEqual(mergeFirstK([], [], 3), []);
assert.deepEqual(mergeFirstK([7, 8], [], 1), [7]); // additional test: one pile only
console.log('Solution 16: all tests passed');
```

**Approach:** The merge produces its output in order, so the first `k` outputs are exactly the first `k` loop steps. This version uses one loop with two stop conditions: `k` items collected, or both piles used up. Inside, it takes from the left when the left pile has an item and either the right pile is empty or the left front is not bigger. This single loop also replaces the leftover loops, because a used-up pile is simply never chosen.

**Dry run:** `left = [1, 4, 9]`, `right = [2, 3, 10, 11]`, `k = 4`.

| Step | leftIndex | rightIndex | decision | firstItems after |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 <= 2, take left | 1 |
| 2 | 1 | 0 | 4 <= 2 false, take right | 1, 2 |
| 3 | 1 | 1 | 4 <= 3 false, take right | 1, 2, 3 |
| 4 | 1 | 2 | 4 <= 10, take left | 1, 2, 3, 4 |
| 5 | 2 | 2 | length 4 is not below `k`, stop | 1, 2, 3, 4 |

**Time complexity:** O(min(k, n + m)), where `n` and `m` are the pile lengths. Only the items that are returned are ever looked at.

**Space complexity:** O(min(k, n + m)) for the result, nothing else beyond two indexes.

**Edge cases:** `k = 0` returns `[]` without entering the loop. A `k` bigger than the total returns everything. Both piles empty returns `[]`.

**Additional test:** `mergeFirstK([7, 8], [], 1)` returns `[7]` (asserted above).

### Solution 17: Final Positions in a Merge

```js
const assert = require('node:assert/strict');

function positionsOfLeftItems(left, right) {
  const positions = [];
  let rightIndex = 0; // how many right items are strictly smaller than the current left item

  for (let leftIndex = 0; leftIndex < left.length; leftIndex += 1) {
    while (rightIndex < right.length && right[rightIndex] < left[leftIndex]) {
      rightIndex += 1;
    }
    positions.push(leftIndex + rightIndex);
  }
  return positions;
}

assert.deepEqual(positionsOfLeftItems([1, 4, 4], [2, 4, 5]), [0, 2, 3]);
assert.deepEqual(positionsOfLeftItems([5], [1, 2]), [2]);
assert.deepEqual(positionsOfLeftItems([], [1]), []);
assert.deepEqual(positionsOfLeftItems([1, 2], [3]), [0, 1]);

// additional test: compare with a real merge that remembers each item's side
function positionsByMerging(left, right) {
  const sides = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length || rightIndex < right.length) {
    const takeLeft = leftIndex < left.length && (rightIndex >= right.length || left[leftIndex] <= right[rightIndex]);
    sides.push(takeLeft ? 'L' : 'R');
    if (takeLeft) {
      leftIndex += 1;
    } else {
      rightIndex += 1;
    }
  }
  const positions = [];
  for (let position = 0; position < sides.length; position += 1) {
    if (sides[position] === 'L') {
      positions.push(position);
    }
  }
  return positions;
}
const samples = [[[1, 1, 2], [1, 2, 2]], [[0, 5, 9], [1, 2, 3, 10]], [[3, 3], [3, 3]]];
for (const [first, second] of samples) {
  assert.deepEqual(positionsOfLeftItems(first, second), positionsByMerging(first, second));
}
console.log('Solution 17: all tests passed');
```

**Approach:** In the merged array, `left[i]` is preceded by the `i` earlier left items (the left pile keeps its order) and by the right items that must come first. Because a tie takes the left item first, only right items **strictly smaller** than `left[i]` come first. As `i` grows, `left[i]` does not shrink, so the set of smaller right items only grows: one forward-only finger over `right` counts them all.

**Dry run:** `left = [1, 4, 4]`, `right = [2, 4, 5]`.

| leftIndex | left item | advance rightIndex while right < item | rightIndex | position = leftIndex + rightIndex |
|---|---|---|---|---|
| 0 | 1 | 2 < 1 false | 0 | 0 |
| 1 | 4 | 2 < 4 true, then 4 < 4 false | 1 | 2 |
| 2 | 4 | 4 < 4 false | 1 | 3 |

**Time complexity:** O(n + m), where `n = left.length` and `m = right.length`: each finger only moves forward.

**Space complexity:** O(n) for the answer, O(1) auxiliary.

**Edge cases:** An empty `left` gives `[]`. Equal values count as "not smaller", so left ties go first. If every right item is smaller, the left items land at the end.

**Additional test:** The answers match the positions found by running a real merge on three sample pairs (asserted above).

### Solution 18: Merges in the Order They Happen

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortAndLog(items, log) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = sortAndLog(items.slice(0, middle), log);
  const right = sortAndLog(items.slice(middle), log);
  log.push({ left, right }); // runs only after BOTH halves are finished
  return merge(left, right);
}

function mergeOrder(items) {
  const log = [];
  sortAndLog(items, log);
  return log;
}

assert.deepEqual(mergeOrder([4, 1, 3, 2]), [
  { left: [4], right: [1] },
  { left: [3], right: [2] },
  { left: [1, 4], right: [2, 3] },
]);
assert.deepEqual(mergeOrder([5, 9, 1]), [
  { left: [9], right: [1] },
  { left: [5], right: [1, 9] },
]);
assert.deepEqual(mergeOrder([7]), []);
assert.deepEqual(mergeOrder([]), []);
assert.equal(mergeOrder([8, 7, 6, 5, 4, 3, 2, 1]).length, 7); // additional test: n items always give n - 1 merges
console.log('Solution 18: all tests passed');
```

**Approach:** The recursion finishes the whole left call before it starts the right call, and the merge line comes **after** both calls return. So the first merge is always between the two leftmost single items, and the last merge is always the top one. The log records a merge at the moment its two halves are ready. The `left` and `right` piles are never changed afterwards, because `merge` builds a new array.

**Dry run:** `mergeOrder([4, 1, 3, 2])`.

| Step | Call | What happens | Log size |
|---|---|---|---|
| 1 | `[4, 1, 3, 2]` | cut into `[4, 1]` and `[3, 2]`, go into `[4, 1]` first | 0 |
| 2 | `[4, 1]` | cut into `[4]` and `[1]`, both are base cases | 0 |
| 3 | back in `[4, 1]` | log `{[4], [1]}`, merge to `[1, 4]` | 1 |
| 4 | `[3, 2]` | cut into `[3]` and `[2]`, log `{[3], [2]}`, merge to `[2, 3]` | 2 |
| 5 | back in `[4, 1, 3, 2]` | log `{[1, 4], [2, 3]}`, merge to `[1, 2, 3, 4]` | 3 |

**Time complexity:** O(n log n), where `n` is the number of items (the merging itself).

**Space complexity:** O(n log n) auxiliary for the log, because each of the `log n` levels stores `n` items across its records; the sort alone needs O(n).

**Edge cases:** Zero or one item gives an empty log. For `n` items there are always `n - 1` merges, one per cut.

**Additional test:** Eight items give seven merges (asserted above).

### Solution 19: Largest by Halving

```js
const assert = require('node:assert/strict');

function largestByHalving(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  if (numbers.length === 1) {
    return numbers[0];
  }
  const middle = Math.floor(numbers.length / 2);
  const leftLargest = largestByHalving(numbers.slice(0, middle));
  const rightLargest = largestByHalving(numbers.slice(middle));
  return leftLargest >= rightLargest ? leftLargest : rightLargest;
}

assert.equal(largestByHalving([3, 9, 2, 7]), 9);
assert.equal(largestByHalving([5]), 5);
assert.equal(largestByHalving([]), null);
assert.equal(largestByHalving([-4, -9]), -4);
assert.equal(largestByHalving([2, 2]), 2);
const ramp = [];
for (let value = 0; value < 1000; value += 1) {
  ramp.push(value);
}
assert.equal(largestByHalving(ramp), 999); // additional test: a longer array
console.log('Solution 19: all tests passed');
```

**Approach:** The largest number of an array is the larger of the largest number of each half, so the problem splits into two smaller copies of itself. A single number is its own largest, which stops the recursion. The recursion tree has the same shape as merge sort's, but the combine step here is one comparison, not a whole merge. That makes the comparisons add up to `n - 1` instead of `n log n`.

**Dry run:** `largestByHalving([3, 9, 2, 7])`.

| Call | numbers | halves | returns |
|---|---|---|---|
| 1 | [3, 9, 2, 7] | [3, 9] and [2, 7] | larger of 9 and 7 = 9 |
| 2 | [3, 9] | [3] and [9] | larger of 3 and 9 = 9 |
| 3 | [2, 7] | [2] and [7] | larger of 2 and 7 = 7 |
| 4 to 7 | single numbers | | the number itself |

**Time complexity:** O(n log n) as written, because each `slice` copies items and every level copies `n` items in total. The number of comparisons is only `n - 1`.

**Space complexity:** O(n) auxiliary for the copies in flight, plus O(log n) call stack.

**Edge cases:** An empty array returns `null`. Negative numbers and equal numbers work, because only `>=` is used.

**Additional test:** `largestByHalving` of the numbers 0 to 999 is `999` (asserted above).

#### Improved approach: index ranges

```js
const assert = require('node:assert/strict');

function largestInRange(numbers, low, high) {
  // looks only at positions low .. high - 1
  if (high - low === 1) {
    return numbers[low];
  }
  const middle = low + Math.floor((high - low) / 2);
  const leftLargest = largestInRange(numbers, low, middle);
  const rightLargest = largestInRange(numbers, middle, high);
  return leftLargest >= rightLargest ? leftLargest : rightLargest;
}

function largestByHalvingFast(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  return largestInRange(numbers, 0, numbers.length);
}

assert.equal(largestByHalvingFast([3, 9, 2, 7]), 9);
assert.equal(largestByHalvingFast([]), null);
assert.equal(largestByHalvingFast([-4, -9]), -4);
assert.equal(largestByHalvingFast([6]), 6);
console.log('Solution 19 (improved): all tests passed');
```

**Trade-offs:** Passing `low` and `high` instead of copying with `slice` makes the whole function O(n) time, because every call now does O(1) work besides its recursive calls, and the auxiliary space is only the O(log n) call stack. The cost is a little more bookkeeping. This is the same idea that a merge sort with one shared buffer uses (Problem 48).

### Solution 20: Count the Merge Rounds

```js
const assert = require('node:assert/strict');

function mergeRoundsNeeded(listCount) {
  let lists = listCount;
  let rounds = 0;
  while (lists > 1) {
    lists = Math.ceil(lists / 2); // pairs merge into one list, an odd list out waits
    rounds += 1;
  }
  return rounds;
}

assert.equal(mergeRoundsNeeded(1), 0);
assert.equal(mergeRoundsNeeded(5), 3);
assert.equal(mergeRoundsNeeded(8), 3);
assert.equal(mergeRoundsNeeded(9), 4);
assert.equal(mergeRoundsNeeded(0), 0);
assert.equal(mergeRoundsNeeded(2), 1);
assert.equal(mergeRoundsNeeded(1000000000), 30); // additional test: 2 to the power 30 is just above a billion
console.log('Solution 20: all tests passed');
```

**Approach:** In one round every pair becomes one list, so `lists` pairs of two become `lists / 2` lists, and a leftover odd list stays: the new count is `Math.ceil(lists / 2)`. Repeat until one list is left, counting rounds. The count halves every round, so the number of rounds is `log2(listCount)` rounded up. The same arithmetic gives the depth of the merge sort tree (Problem 08).

**Dry run:** `mergeRoundsNeeded(5)`.

| Round | lists before | after `Math.ceil(lists / 2)` | rounds so far |
|---|---|---|---|
| 1 | 5 | 3 | 1 |
| 2 | 3 | 2 | 2 |
| 3 | 2 | 1 | 3 |

The loop stops because `lists` is no longer greater than 1.

**Time complexity:** O(log k), where `k` is `listCount`, because the count halves every round.

**Space complexity:** O(1): two numbers.

**Edge cases:** 0 and 1 lists need no round. A power of two needs exactly `log2(k)` rounds and one more list adds a round (8 needs 3, 9 needs 4).

**Additional test:** A billion lists need 30 rounds, because `2^30` is 1,073,741,824, just above a billion (asserted above).

### Solution 21: Bottom-Up Merge Sort

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSortBottomUp(items) {
  let current = items.slice();
  for (let width = 1; width < current.length; width *= 2) {
    const next = [];
    for (let start = 0; start < current.length; start += 2 * width) {
      const left = current.slice(start, start + width);
      const right = current.slice(start + width, start + 2 * width); // empty for an unpaired last pile
      const merged = merge(left, right);
      for (const item of merged) {
        next.push(item);
      }
    }
    current = next;
  }
  return current;
}

assert.deepEqual(mergeSortBottomUp([4, 3, 2, 1, 0]), [0, 1, 2, 3, 4]);
assert.deepEqual(mergeSortBottomUp([4, 4, 1]), [1, 4, 4]);
assert.deepEqual(mergeSortBottomUp([3]), [3]);
assert.deepEqual(mergeSortBottomUp([]), []);
const input = [9, 7, 8, 1, 5, 3, 6, 2, 4, 0, 11, 10, 12]; // additional test: 13 items, not a power of two
assert.deepEqual(mergeSortBottomUp(input), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
assert.deepEqual(input, [9, 7, 8, 1, 5, 3, 6, 2, 4, 0, 11, 10, 12]);
console.log('Solution 21: all tests passed');
```

**Approach:** After round `r` the array consists of sorted piles of width `2^r`. Each round merges neighbouring pairs into piles of double width, so after about `log2(n)` rounds one pile covers everything. `slice` stops quietly at the end of the array, so an unpaired last pile gets an empty partner and `merge` copies it unchanged. The loop stops when `width` is no longer smaller than the length, because one pile already covers the array.

**Dry run:** `[4, 3, 2, 1, 0]`.

| width | pairs merged (left, right) | array after the round |
|---|---|---|
| 1 | [4]+[3], [2]+[1], [0]+[] | 3 4 1 2 0 |
| 2 | [3 4]+[1 2], [0]+[] | 1 2 3 4 0 |
| 4 | [1 2 3 4]+[0] | 0 1 2 3 4 |
| 8 | the loop stops, because 8 < 5 is false | 0 1 2 3 4 |

**Time complexity:** O(n log n), where `n` is the length: about `log2(n)` rounds, each moving every item once.

**Space complexity:** O(n) auxiliary: the working array, the next array and the cut piles. There is no recursion, so no call-stack cost.

**Edge cases:** Length 0 or 1 never enters the loop. A length that is not a power of two leaves a short last pile in some rounds.

**Additional test:** Thirteen scrambled numbers sort correctly and the input is unchanged (asserted above).

### Solution 22: Snapshot After Each Pass

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function bottomUpSnapshots(items) {
  const snapshots = [];
  let current = items.slice();
  for (let width = 1; width < current.length; width *= 2) {
    const next = [];
    for (let start = 0; start < current.length; start += 2 * width) {
      const merged = merge(current.slice(start, start + width), current.slice(start + width, start + 2 * width));
      for (const item of merged) {
        next.push(item);
      }
    }
    current = next;
    snapshots.push(current.slice()); // a copy, so the snapshot never changes later
  }
  return snapshots;
}

assert.deepEqual(bottomUpSnapshots([5, 2, 9, 1, 7]), [[2, 5, 1, 9, 7], [1, 2, 5, 9, 7], [1, 2, 5, 7, 9]]);
assert.deepEqual(bottomUpSnapshots([2, 1]), [[1, 2]]);
assert.deepEqual(bottomUpSnapshots([4]), []);
assert.deepEqual(bottomUpSnapshots([]), []);
const eight = bottomUpSnapshots([8, 7, 6, 5, 4, 3, 2, 1]); // additional test: three rounds, independent copies
assert.equal(eight.length, 3);
assert.deepEqual(eight[0], [7, 8, 5, 6, 3, 4, 1, 2]);
assert.deepEqual(eight[2], [1, 2, 3, 4, 5, 6, 7, 8]);
eight[0][0] = 99;
assert.deepEqual(eight[1], [5, 6, 7, 8, 1, 2, 3, 4]);
console.log('Solution 22: all tests passed');
```

**Approach:** This is Problem 21 with one extra line: after each width, store a copy of the working array. The copy matters if a later round might reuse or change that array. Here every round builds a fresh `next`, but `slice()` makes each snapshot independent anyway, so changing one snapshot cannot disturb another.

**Dry run:** `[5, 2, 9, 1, 7]`.

| width | pairs merged | snapshot stored |
|---|---|---|
| 1 | [5]+[2], [9]+[1], [7]+[] | [2, 5, 1, 9, 7] |
| 2 | [2 5]+[1 9], [7]+[] | [1, 2, 5, 9, 7] |
| 4 | [1 2 5 9]+[7] | [1, 2, 5, 7, 9] |

**Time complexity:** O(n log n), where `n` is the length: `log2(n)` rounds, each merging and copying `n` items.

**Space complexity:** O(n log n) for the snapshots (one copy of `n` items per round), O(n) auxiliary besides them.

**Edge cases:** Length 0 or 1 gives `[]`. Length 2 gives one snapshot, which is the sorted pair.

**Additional test:** Eight reversed numbers give three snapshots, and changing one snapshot leaves the others alone (asserted above).

### Solution 23: Sorted Union Without Duplicates

```js
const assert = require('node:assert/strict');

function sortedUnion(first, second) {
  const union = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length || secondIndex < second.length) {
    let next;
    if (secondIndex >= second.length || (firstIndex < first.length && first[firstIndex] <= second[secondIndex])) {
      next = first[firstIndex];
      firstIndex += 1;
    } else {
      next = second[secondIndex];
      secondIndex += 1;
    }
    if (union.length === 0 || union[union.length - 1] !== next) {
      union.push(next);
    }
  }
  return union;
}

assert.deepEqual(sortedUnion([1, 1, 3, 5], [1, 2, 3, 3, 6]), [1, 2, 3, 5, 6]);
assert.deepEqual(sortedUnion([4, 4], []), [4]);
assert.deepEqual(sortedUnion([], []), []);
assert.deepEqual(sortedUnion([-2, -2, 0], [-2]), [-2, 0]); // additional test: negatives and repeats
console.log('Solution 23: all tests passed');
```

**Approach:** In a merge, equal numbers come out next to each other, whether they were in the same list or in two lists. So after choosing the next merged number, write it only when it differs from the last number written. One loop covers both lists: it takes from `first` when `second` is used up or when the first front is not bigger, and from `second` otherwise. No separate leftover loops are needed.

**Dry run:** `first = [1, 1, 3, 5]`, `second = [1, 2, 3, 3, 6]`.

| Taken | From | Written? | union after |
|---|---|---|---|
| 1 | first | yes (the result is empty) | 1 |
| 1 | first | no (same as last) | 1 |
| 1 | second | no | 1 |
| 2 | second | yes | 1, 2 |
| 3 | first | yes | 1, 2, 3 |
| 3, 3 | second | no, no | 1, 2, 3 |
| 5 | first | yes | 1, 2, 3, 5 |
| 6 | second | yes | 1, 2, 3, 5, 6 |

**Time complexity:** O(n + m), where `n` and `m` are the list lengths.

**Space complexity:** O(n + m) for the result in the worst case (no duplicates).

**Edge cases:** Both lists empty, one list empty, a list that is all one repeated number, and negative numbers.

**Additional test:** `sortedUnion([-2, -2, 0], [-2])` is `[-2, 0]` (asserted above).

### Solution 24: Median of Two Sorted Piles

```js
const assert = require('node:assert/strict');

function medianOfTwoSorted(first, second) {
  const total = first.length + second.length;
  const lowerPosition = Math.floor((total - 1) / 2);
  const upperPosition = Math.floor(total / 2);
  let firstIndex = 0;
  let secondIndex = 0;
  let lowerValue = 0;
  let upperValue = 0;

  for (let step = 0; step <= upperPosition; step += 1) {
    let value;
    if (secondIndex >= second.length || (firstIndex < first.length && first[firstIndex] <= second[secondIndex])) {
      value = first[firstIndex];
      firstIndex += 1;
    } else {
      value = second[secondIndex];
      secondIndex += 1;
    }
    if (step === lowerPosition) {
      lowerValue = value;
    }
    if (step === upperPosition) {
      upperValue = value;
    }
  }
  return (lowerValue + upperValue) / 2;
}

assert.equal(medianOfTwoSorted([1, 3], [2]), 2);
assert.equal(medianOfTwoSorted([1, 2], [3, 4]), 2.5);
assert.equal(medianOfTwoSorted([], [5]), 5);
assert.equal(medianOfTwoSorted([-5, -1], [0]), -1);
assert.equal(medianOfTwoSorted([1, 1], [1, 1]), 1);

// additional test: compare with the median of a fully merged array
function medianByFullMerge(first, second) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;
  while (firstIndex < first.length || secondIndex < second.length) {
    if (secondIndex >= second.length || (firstIndex < first.length && first[firstIndex] <= second[secondIndex])) {
      merged.push(first[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(second[secondIndex]);
      secondIndex += 1;
    }
  }
  const middle = Math.floor(merged.length / 2);
  return merged.length % 2 === 1 ? merged[middle] : (merged[middle - 1] + merged[middle]) / 2;
}
const pairs = [[[1, 5, 9, 12], [2, 3, 4]], [[7], [1, 2, 3, 4, 5]], [[2, 4, 6, 8], [1, 3, 5, 7]]];
for (const [firstList, secondList] of pairs) {
  assert.equal(medianOfTwoSorted(firstList, secondList), medianByFullMerge(firstList, secondList));
}
console.log('Solution 24: all tests passed');
```

**Approach:** Positions are counted from 0. With `total` numbers the middle value for an odd total is at position `(total - 1) / 2`, and for an even total the two middle values are at `total / 2 - 1` and `total / 2`. The expressions `Math.floor((total - 1) / 2)` and `Math.floor(total / 2)` give both cases (for an odd total they are the same position). The loop performs merge steps and remembers the values at those two positions, then stops. The average of the two values is the median, and for an odd total it is that single value.

**Dry run:** `first = [1, 2]`, `second = [3, 4]`: `total = 4`, `lowerPosition = 1`, `upperPosition = 2`.

| step | taken | from | recorded |
|---|---|---|---|
| 0 | 1 | first | nothing |
| 1 | 2 | first | `lowerValue = 2` |
| 2 | 3 | second | `upperValue = 3` |

The loop ends after step 2. The median is `(2 + 3) / 2 = 2.5`.

**Time complexity:** O(n + m) in the worst case, where `n` and `m` are the list lengths: about half of the merge is walked. (A binary search method can do better, but it is a different technique.)

**Space complexity:** O(1) auxiliary: no merged array is built.

**Edge cases:** One list empty, a total of 1 (both positions are 0), all values equal, and negative values.

**Additional test:** Three sample pairs give the same medians as a full merge (asserted above).

### Solution 25: Cross Inversions in One Merge

```js
const assert = require('node:assert/strict');

function countCrossInversions(left, right) {
  let inversions = 0;
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      leftIndex += 1; // the left front is not bigger than this right number: no inversion yet
    } else {
      inversions += left.length - leftIndex; // every left number still waiting is bigger
      rightIndex += 1;
    }
  }
  return inversions;
}

assert.equal(countCrossInversions([2, 5, 9], [1, 6, 7]), 5);
assert.equal(countCrossInversions([1, 2], [3, 4]), 0);
assert.equal(countCrossInversions([5, 6], [1, 2]), 4);
assert.equal(countCrossInversions([2], [2]), 0);
assert.equal(countCrossInversions([], [1]), 0);
assert.equal(countCrossInversions([3, 3, 3], [2, 3]), 3); // additional test: only strictly bigger numbers count
console.log('Solution 25: all tests passed');
```

**Approach:** Walk the merge without storing it. When a right number `r` is chosen before the left front, the left front (and everything behind it in the sorted left pile) is strictly bigger than `r`. That is `left.length - leftIndex` pairs at once. When the left front is not bigger, it moves on without counting. Once the right pile is used up no more pairs can appear, and once the left pile is used up the loop stops, because nothing waiting is bigger.

**Dry run:** `left = [2, 5, 9]`, `right = [1, 6, 7]`.

| Step | leftIndex | rightIndex | compare | action | inversions |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 2 <= 1 false | right wins: add 3 - 0 = 3 | 3 |
| 2 | 0 | 1 | 2 <= 6 true | move left | 3 |
| 3 | 1 | 1 | 5 <= 6 true | move left | 3 |
| 4 | 2 | 1 | 9 <= 6 false | right wins: add 3 - 2 = 1 | 4 |
| 5 | 2 | 2 | 9 <= 7 false | right wins: add 1 | 5 |

**Time complexity:** O(n + m), where `n` and `m` are the lengths: each finger only moves forward.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty pile gives 0. Equal numbers give no inversion (`<=` moves the left finger). Two piles where all of `left` is bigger give `n * m`.

**Additional test:** `[3, 3, 3]` against `[2, 3]` is 3: each `3` is bigger than `2`, and `3` against `3` does not count (asserted above).

### Solution 26: Contacts by Last Name

```js
const assert = require('node:assert/strict');

function mergeByLast(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex].last <= right[rightIndex].last) {
      merged.push(left[leftIndex]); // a tie keeps the earlier contact first
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortContactsByLastName(contacts) {
  if (contacts.length <= 1) {
    return contacts.slice();
  }
  const middle = Math.floor(contacts.length / 2);
  return mergeByLast(sortContactsByLastName(contacts.slice(0, middle)), sortContactsByLastName(contacts.slice(middle)));
}

const zoe = { first: 'Zoe', last: 'Lee' };
const al = { first: 'Al', last: 'Cho' };
const bo = { first: 'Bo', last: 'Lee' };
const contacts = [zoe, al, bo];
const sorted = sortContactsByLastName(contacts);
assert.deepEqual(sorted.map((contact) => contact.first), ['Al', 'Zoe', 'Bo']);
assert.deepEqual(sortContactsByLastName([]), []);
assert.equal(sorted[0], al); // the very same objects, not copies
assert.deepEqual(contacts, [zoe, al, bo]); // the input order is unchanged
const many = [
  { first: 'A', last: 'Ng' }, { first: 'B', last: 'Ng' }, { first: 'C', last: 'Ng' }, { first: 'D', last: 'Ng' },
]; // additional test: all tied, so the order must not change
assert.deepEqual(sortContactsByLastName(many).map((contact) => contact.first), ['A', 'B', 'C', 'D']);
console.log('Solution 26: all tests passed');
```

**Approach:** It is the standard merge sort with the comparison pointed at `.last`. The merge pushes the existing objects, never copies of them, so the output holds the same contacts. The tie rule (`<=`) keeps the contact from the left half, which was earlier in the input, ahead of an equal contact from the right half, so the sort is stable.

**Dry run:** `[Zoe Lee, Al Cho, Bo Lee]`. The cut gives `[Zoe]` and `[Al, Bo]`.

| Merge | left | right | key comparisons | result |
|---|---|---|---|---|
| 1 | [Al Cho] | [Bo Lee] | Cho <= Lee true | [Al, Bo] |
| 2 | [Zoe Lee] | [Al Cho, Bo Lee] | Lee <= Cho false (take Al); Lee <= Lee true (take Zoe); leftover Bo | [Al, Zoe, Bo] |

**Time complexity:** O(n log n) key comparisons, where `n` is the number of contacts.

**Space complexity:** O(n) auxiliary for the arrays of references (the contacts themselves are not copied), plus O(log n) call stack.

**Edge cases:** Empty input, one contact, and every contact tied (the order is unchanged).

**Additional test:** Four contacts with the same last name come back in the original order (asserted above).

### Solution 27: Tally the Comparisons

```js
const assert = require('node:assert/strict');

function tallyComparisons(items) {
  let comparisons = 0;

  function merge(left, right) {
    const merged = [];
    let leftIndex = 0;
    let rightIndex = 0;
    while (leftIndex < left.length && rightIndex < right.length) {
      comparisons += 1; // exactly one comparison per pass of this loop
      if (left[leftIndex] <= right[rightIndex]) {
        merged.push(left[leftIndex]);
        leftIndex += 1;
      } else {
        merged.push(right[rightIndex]);
        rightIndex += 1;
      }
    }
    while (leftIndex < left.length) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    }
    while (rightIndex < right.length) {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
    return merged;
  }

  function sort(pile) {
    if (pile.length <= 1) {
      return pile.slice();
    }
    const middle = Math.floor(pile.length / 2);
    return merge(sort(pile.slice(0, middle)), sort(pile.slice(middle)));
  }

  const sorted = sort(items);
  return { sorted, comparisons };
}

assert.deepEqual(tallyComparisons([6, 3, 8, 1, 5, 2, 7, 4]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 17 });
assert.deepEqual(tallyComparisons([1, 2, 3, 4, 5, 6, 7, 8]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 12 });
assert.deepEqual(tallyComparisons([2, 1]), { sorted: [1, 2], comparisons: 1 });
assert.deepEqual(tallyComparisons([9]), { sorted: [9], comparisons: 0 });
assert.deepEqual(tallyComparisons([]), { sorted: [], comparisons: 0 });
assert.equal(tallyComparisons([5, 4, 3, 2, 1]).comparisons, 7); // additional test: reversed, five items
console.log('Solution 27: all tests passed');
```

**Approach:** The only place where two items meet is the main merge loop, and each pass of that loop compares exactly once, so one `comparisons += 1` at the top of the loop counts everything. Copying leftovers and the base case compare nothing. Because `comparisons` lives in the outer function, both inner functions share it.

**Dry run:** `[2, 1]` and then the first merges of `[6, 3, 8, 1, 5, 2, 7, 4]`.

| Merge | left | right | comparisons added | running total |
|---|---|---|---|---|
| `[2, 1]` | [2] | [1] | 1 | 1 |
| 8 items: 1 | [6] | [3] | 1 | 1 |
| 8 items: 2 | [8] | [1] | 1 | 2 |
| 8 items: 3 | [3, 6] | [1, 8] | 3 | 5 |
| 8 items: 4 to 7 | the right half and the final merge | | 1 + 1 + 3 + 7 | 17 |

**Time complexity:** O(n log n), where `n` is the number of items.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** Empty and one-item arrays make 0 comparisons. A sorted input of 8 items takes 12 (the best case), a scrambled one 17. Both lie between `(n / 2) * log2(n)` and `n * log2(n)`.

**Additional test:** Five reversed items take 7 comparisons (asserted above).

### Solution 28: Sizes at Each Level

```js
const assert = require('node:assert/strict');

function sizesAtEachLevel(n) {
  const levels = [[n]];
  let current = [n];

  while (current.some((size) => size > 1)) {
    const next = [];
    for (const size of current) {
      if (size > 1) {
        const leftSize = Math.floor(size / 2);
        next.push(leftSize);
        next.push(size - leftSize);
      }
    }
    levels.push(next);
    current = next;
  }
  return levels;
}

assert.deepEqual(sizesAtEachLevel(7), [[7], [3, 4], [1, 2, 2, 2], [1, 1, 1, 1, 1, 1]]);
assert.deepEqual(sizesAtEachLevel(8), [[8], [4, 4], [2, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1, 1]]);
assert.deepEqual(sizesAtEachLevel(1), [[1]]);
assert.deepEqual(sizesAtEachLevel(2), [[2], [1, 1]]);
assert.deepEqual(sizesAtEachLevel(5), [[5], [2, 3], [1, 1, 1, 2], [1, 1]]);
for (let n = 1; n <= 64; n += 1) { // additional test: levels, totals and depth
  const levels = sizesAtEachLevel(n);
  let doublings = 0;
  let capacity = 1;
  while (capacity < n) {
    capacity *= 2;
    doublings += 1;
  }
  assert.equal(levels.length, doublings + 1);
  for (const level of levels) {
    let total = 0;
    for (const size of level) {
      total += size;
    }
    assert.ok(total <= n);
  }
}
console.log('Solution 28: all tests passed');
```

**Approach:** Build the tree level by level. A level is the list of pile sizes at one depth. The next level comes from cutting every pile of size 2 or more into `Math.floor(size / 2)` and the rest, left first. Piles of size 1 are done and drop out. The loop continues while some pile can still be cut. The number of levels is one more than the depth from Problem 08, and the sizes on each level add up to at most `n`. They add up to exactly `n` until single items start to drop out.

**Dry run:** `sizesAtEachLevel(7)`.

| Level | Piles | How the next level is made |
|---|---|---|
| 0 | [7] | 7 becomes 3 and 4 |
| 1 | [3, 4] | 3 becomes 1, 2; 4 becomes 2, 2 |
| 2 | [1, 2, 2, 2] | the 1 is done; the three 2s become 1, 1 each |
| 3 | [1, 1, 1, 1, 1, 1] | no pile has size above 1, so the loop stops |

**Time complexity:** O(n), where `n` is the starting size: the total number of piles in all levels is at most `2n - 1`.

**Space complexity:** O(n) for the levels that are returned.

**Edge cases:** `n = 1` gives `[[1]]` and the loop never runs. `n = 2` gives `[[2], [1, 1]]`. Odd sizes put the bigger half on the right.

**Additional test:** For every `n` from 1 to 64 the number of levels is the depth plus one and no level's sizes add up to more than `n` (asserted above).

### Solution 29: Bottom-Up Against Top-Down

```js
const assert = require('node:assert/strict');

function mergeCounting(left, right, counter) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    counter.count += 1;
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortTopDown(items, counter) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return mergeCounting(sortTopDown(items.slice(0, middle), counter), sortTopDown(items.slice(middle), counter), counter);
}

function sortBottomUp(items, counter) {
  let current = items.slice();
  for (let width = 1; width < current.length; width *= 2) {
    const next = [];
    for (let start = 0; start < current.length; start += 2 * width) {
      const left = current.slice(start, start + width);
      const right = current.slice(start + width, start + 2 * width);
      for (const item of mergeCounting(left, right, counter)) {
        next.push(item);
      }
    }
    current = next;
  }
  return current;
}

function compareSortVersions(items) {
  const topCounter = { count: 0 };
  const bottomCounter = { count: 0 };
  const topSorted = sortTopDown(items, topCounter);
  const bottomSorted = sortBottomUp(items, bottomCounter);
  let sameResult = topSorted.length === bottomSorted.length;
  for (let index = 0; index < topSorted.length && sameResult; index += 1) {
    if (topSorted[index] !== bottomSorted[index]) {
      sameResult = false;
    }
  }
  return { sameResult, topDownComparisons: topCounter.count, bottomUpComparisons: bottomCounter.count };
}

assert.deepEqual(compareSortVersions([5, 4, 3, 2, 1]), { sameResult: true, topDownComparisons: 7, bottomUpComparisons: 5 });
assert.deepEqual(compareSortVersions([1, 2, 3, 4, 5]), { sameResult: true, topDownComparisons: 5, bottomUpComparisons: 8 });
assert.deepEqual(compareSortVersions([8, 7, 6, 5, 4, 3, 2, 1]), { sameResult: true, topDownComparisons: 12, bottomUpComparisons: 12 });
assert.deepEqual(compareSortVersions([]), { sameResult: true, topDownComparisons: 0, bottomUpComparisons: 0 });
assert.deepEqual(compareSortVersions([5, 2, 9, 1, 7]), { sameResult: true, topDownComparisons: 7, bottomUpComparisons: 9 }); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** One counting merge serves both sorts, each with its own counter object. Both sorts must return the same array, because both are correct. The counts differ because the **shape** of the merges differs when the length is not a power of two: top-down cuts `5` into `2 | 3`, while bottom-up pairs widths 1, 2 and 4 and merges `4` with `1` last. For a power of two both versions perform the same merges, so the counts agree.

**Dry run:** `[5, 4, 3, 2, 1]`.

| Version | Merge (left + right) | Comparisons |
|---|---|---|
| top-down | [5] + [4] | 1 |
| top-down | [2] + [1] | 1 |
| top-down | [3] + [1, 2] | 2 |
| top-down | [4, 5] + [1, 2, 3] | 3 |
| top-down total | | 7 |
| bottom-up | width 1: [5]+[4], [3]+[2] | 2 |
| bottom-up | width 2: [4 5]+[2 3] | 2 |
| bottom-up | width 4: [2 3 4 5]+[1] | 1 |
| bottom-up total | | 5 |

**Time complexity:** O(n log n) for each sort, where `n` is the number of items.

**Space complexity:** O(n) auxiliary for each sort, plus O(log n) call stack for the top-down one.

**Edge cases:** An empty array gives zero counts. A power-of-two length gives equal counts. Already sorted input is cheap for top-down (5 comparisons for 5 items) but not for bottom-up (8), because bottom-up always merges `4` with `1` at the end.

**Additional test:** `[5, 2, 9, 1, 7]` gives 7 and 9 (asserted above).

### Solution 30: Two-Pass Stable Sort

```js
const assert = require('node:assert/strict');

function mergeSortByKey(items, getKey) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSortByKey(items.slice(0, middle), getKey);
  const right = mergeSortByKey(items.slice(middle), getKey);

  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (getKey(left[leftIndex]) <= getKey(right[rightIndex])) {
      merged.push(left[leftIndex]); // a tie keeps the earlier item first: this is what makes two passes work
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortByCityThenAge(people) {
  const byAge = mergeSortByKey(people, (person) => person.age);
  return mergeSortByKey(byAge, (person) => person.city);
}

const people = [
  { name: 'Ann', city: 'Oslo', age: 30 },
  { name: 'Bob', city: 'Rome', age: 25 },
  { name: 'Cy', city: 'Oslo', age: 22 },
  { name: 'Di', city: 'Rome', age: 25 },
];
assert.deepEqual(sortByCityThenAge(people).map((person) => person.name), ['Cy', 'Ann', 'Bob', 'Di']);
assert.deepEqual(sortByCityThenAge([]), []);
assert.deepEqual(people.map((person) => person.name), ['Ann', 'Bob', 'Cy', 'Di']); // the input is unchanged
// additional test: one pass by city alone leaves the people of a city in input order, not age order
const cityOnly = mergeSortByKey(people, (person) => person.city);
assert.deepEqual(cityOnly.map((person) => person.name), ['Ann', 'Cy', 'Bob', 'Di']);
console.log('Solution 30: all tests passed');
```

**Approach:** A stable sort never reorders items that tie on its key. So if the list is first sorted by the **less important** key (`age`), a later stable sort by the **more important** key (`city`) only has to separate the cities, and inside each city the people are still in age order, because they tie on `city`. Doing it in the opposite order would destroy the work of the first pass. One generic stable merge sort, taking a function that returns the key, serves both passes.

**Dry run:** the four people.

| Pass | Key | Order after the pass |
|---|---|---|
| start | | Ann (Oslo 30), Bob (Rome 25), Cy (Oslo 22), Di (Rome 25) |
| 1 | age, youngest first | Cy 22, Bob 25, Di 25, Ann 30 (Bob stays before Di) |
| 2 | city, A to Z | Cy, Ann (Oslo), Bob, Di (Rome) |

**Time complexity:** O(n log n) for each of the two passes, so O(n log n) overall, where `n` is the number of people.

**Space complexity:** O(n) auxiliary per pass, plus O(log n) call stack.

**Edge cases:** An empty list, a list where everyone shares a city (the result is just the age order), and people tied on both keys (they keep their input order).

**Additional test:** Sorting by city alone gives `Ann, Cy, Bob, Di`: `Ann` stays before `Cy` although `Cy` is younger, which is why the age pass is needed first (asserted above).

### Solution 31: Inversions While Merging

```js
const assert = require('node:assert/strict');

function mergeAndCount(left, right, tally) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) { // a tie is not an inversion, so the left item goes first
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
      tally.inversions += left.length - leftIndex; // every left item still waiting is bigger
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortAndTally(items, tally) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = sortAndTally(items.slice(0, middle), tally);
  const right = sortAndTally(items.slice(middle), tally);
  return mergeAndCount(left, right, tally);
}

function inversionsByMerging(items) {
  const tally = { inversions: 0 };
  sortAndTally(items, tally);
  return tally.inversions;
}

// Checking every pair, only used here to confirm the fast version on small inputs.
function inversionsByPairs(items) {
  let count = 0;
  for (let i = 0; i < items.length; i += 1) {
    for (let j = i + 1; j < items.length; j += 1) {
      if (items[i] > items[j]) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(inversionsByMerging([2, 4, 1, 3, 5]), 3);
assert.equal(inversionsByMerging([5, 4, 3, 2, 1]), 10);
assert.equal(inversionsByMerging([1, 2, 3]), 0);
assert.equal(inversionsByMerging([2, 2]), 0);
assert.equal(inversionsByMerging([]), 0);
const input = [3, 1, 2];
assert.equal(inversionsByMerging(input), 2);
assert.deepEqual(input, [3, 1, 2]); // the input is unchanged
let seed = 12345; // a small repeatable number generator
const scrambled = [];
for (let count = 0; count < 300; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  scrambled.push(Math.floor(seed / 65536) % 50); // many repeated values
}
assert.equal(inversionsByMerging(scrambled), inversionsByPairs(scrambled));
const reversed = []; // additional test: 20000 items, far too many to test pair by pair quickly
for (let value = 20000; value >= 1; value -= 1) {
  reversed.push(value);
}
assert.equal(inversionsByMerging(reversed), (20000 * 19999) / 2);
console.log('Solution 31: all tests passed');
```

**Approach:** Every out-of-order pair lies in exactly one place: both items in the left half, both in the right half, or one in each. The recursion counts the first two kinds. The merge counts the third kind: when a right item is taken before the left front, all `left.length - leftIndex` left items still waiting are bigger than it and sit before it in the original array. A tie takes the left item, so equal numbers are never counted. One shared `tally` object collects the total from every merge.

**Dry run:** `[2, 4, 1, 3, 5]`.

| Merge (left + right) | Step | Added | Total |
|---|---|---|---|
| `[2]` + `[4]` | 2 <= 4, take left | 0 | 0 |
| `[3]` + `[5]` | 3 <= 5, take left | 0 | 0 |
| `[1]` + `[3, 5]` | 1 <= 3, take left | 0 | 0 |
| `[2, 4]` + `[1, 3, 5]` | 1 beats 2: two left items wait | 2 | 2 |
| same | 2 <= 3, take left | 0 | 2 |
| same | 3 beats 4: one left item waits | 1 | 3 |
| same | 4 <= 5, then copy 5 | 0 | 3 |

**Time complexity:** O(n log n), where `n` is the number of items: `log n` levels of merging, each handling `n` items. The pair-by-pair check is O(n²).

**Space complexity:** O(n) auxiliary for the merged arrays, plus O(log n) call stack.

**Edge cases:** An empty or one-item array has no pairs. Equal numbers add nothing. A reversed array of `n` items has the maximum, `n * (n - 1) / 2`.

**Additional test:** A repeatable list of 300 numbers with many repeats gives the same answer as the pair-by-pair check, and 20000 reversed numbers give `199990000` (asserted above).

### Solution 32: Merge With Sentinels

```js
const assert = require('node:assert/strict');

function mergeWithGuards(left, right) {
  const guardedLeft = left.slice(); // copies, so the caller's arrays never get a guard
  guardedLeft.push(Infinity);
  const guardedRight = right.slice();
  guardedRight.push(Infinity);

  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  const total = left.length + right.length;
  for (let step = 0; step < total; step += 1) {
    if (guardedLeft[leftIndex] <= guardedRight[rightIndex]) {
      merged.push(guardedLeft[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(guardedRight[rightIndex]);
      rightIndex += 1;
    }
  }
  return merged;
}

assert.deepEqual(mergeWithGuards([1, 4, 9], [2, 3, 10]), [1, 2, 3, 4, 9, 10]);
assert.deepEqual(mergeWithGuards([], [5]), [5]);
assert.deepEqual(mergeWithGuards([], []), []);
const first = [1, 4];
const second = [2];
mergeWithGuards(first, second);
assert.deepEqual(first, [1, 4]); // no guard leaked into the caller's arrays
assert.deepEqual(second, [2]);
assert.deepEqual(mergeWithGuards([1, 1, 2], [-3, 1, 3]), [-3, 1, 1, 1, 2, 3]); // additional test: negatives and ties
console.log('Solution 32: all tests passed');
```

**Approach:** `Infinity` is bigger than every finite number. When a pile is used up, its front becomes the guard, and the guard loses every comparison against a real item, so the other pile keeps being taken. A pile that still has items beats the other pile's guard because `real <= Infinity` is true. The loop runs exactly `left.length + right.length` times, so it ends before both guards meet. The guards are pushed onto **copies**, not onto the caller's arrays.

**Dry run:** `mergeWithGuards([1, 4, 9], [2, 3, 10])`.

| Step | Left front | Right front | Taken |
|---|---|---|---|
| 0 | 1 | 2 | 1 (left) |
| 1 | 4 | 2 | 2 (right) |
| 2 | 4 | 3 | 3 (right) |
| 3 | 4 | 10 | 4 (left) |
| 4 | 9 | 10 | 9 (left) |
| 5 | Infinity (guard) | 10 | 10 (right) |

**Time complexity:** O(n + m), where `n` and `m` are the two lengths.

**Space complexity:** O(n + m) auxiliary: two guarded copies and the result.

**Edge cases:** Two empty arrays give 0 steps and `[]`. If an input contained `Infinity`, the guard could not tell real items from guards, which is why the problem promises finite numbers.

**Additional test:** `[1, 1, 2]` with `[-3, 1, 3]` gives `[-3, 1, 1, 1, 2, 3]` (asserted above).

### Solution 33: Skip the Merge When Ordered

```js
const assert = require('node:assert/strict');

function mergeCounting(left, right, counter) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    counter.comparisons += 1;
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortSkipping(items, counter) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = sortSkipping(items.slice(0, middle), counter);
  const right = sortSkipping(items.slice(middle), counter);

  counter.comparisons += 1; // the boundary check
  if (left[left.length - 1] <= right[0]) { // <= keeps a tie across the boundary in input order
    const joined = [];
    for (const item of left) {
      joined.push(item);
    }
    for (const item of right) {
      joined.push(item);
    }
    return joined;
  }
  return mergeCounting(left, right, counter);
}

function mergeSortSkipping(items) {
  const counter = { comparisons: 0 };
  const sorted = sortSkipping(items, counter);
  return { sorted, comparisons: counter.comparisons };
}

assert.deepEqual(mergeSortSkipping([1, 2, 3, 4, 5, 6, 7, 8]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 7 });
assert.deepEqual(mergeSortSkipping([6, 3, 8, 1, 5, 2, 7, 4]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 24 });
assert.deepEqual(mergeSortSkipping([9]), { sorted: [9], comparisons: 0 });
assert.deepEqual(mergeSortSkipping([]), { sorted: [], comparisons: 0 });
assert.deepEqual(mergeSortSkipping([2, 1]), { sorted: [1, 2], comparisons: 2 });
assert.deepEqual(mergeSortSkipping([1, 2, 3, 5, 4, 6, 7, 8]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8], comparisons: 12 }); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** After both halves are sorted, one comparison of `left[left.length - 1]` with `right[0]` can save a whole merge: if the biggest left item is not bigger than the smallest right item, writing the left items and then the right items already gives sorted order. That check costs one comparison per merge call, so it pays off on data that is already (nearly) in order and loses on scrambled data.

**Dry run:** `[2, 1]` and `[1, 2, 3, 4]` (cut `[1, 2]` and `[3, 4]`).

| Input | Merge call | Comparisons added | Total |
|---|---|---|---|
| `[2, 1]` | boundary: 2 <= 1 false | 1 | 1 |
| `[2, 1]` | merge loop: 2 <= 1 false, then 1 is taken | 1 | 2 |
| `[1, 2, 3, 4]` | `[1]` + `[2]`: boundary true, join | 1 | 1 |
| `[1, 2, 3, 4]` | `[3]` + `[4]`: boundary true, join | 1 | 2 |
| `[1, 2, 3, 4]` | `[1, 2]` + `[3, 4]`: boundary 2 <= 3 true | 1 | 3 |

**Time complexity:** O(n log n) worst case, O(n) when the input is already sorted, where `n` is the number of items.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** Zero or one item makes no comparison. Equal numbers across the boundary pass the check and stay in input order.

**Additional test:** A list with one adjacent pair out of order, `[1, 2, 3, 5, 4, 6, 7, 8]`, costs 12 (asserted above), between the sorted case (7) and the scrambled case (24).

### Solution 34: Merge Sort That Drops Duplicates

```js
const assert = require('node:assert/strict');

function mergeDistinct(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] < right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else if (left[leftIndex] > right[rightIndex]) {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    } else {
      merged.push(left[leftIndex]); // equal fronts: write the value once, move both fingers
      leftIndex += 1;
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortedDistinct(items) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return mergeDistinct(sortedDistinct(items.slice(0, middle)), sortedDistinct(items.slice(middle)));
}

assert.deepEqual(sortedDistinct([4, 1, 4, 2, 1]), [1, 2, 4]);
assert.deepEqual(sortedDistinct([7, 7, 7]), [7]);
assert.deepEqual(sortedDistinct([]), []);
assert.deepEqual(sortedDistinct([3, 1, 2]), [1, 2, 3]);
let seed = 99; // additional test: 600 numbers between 0 and 49, so many repeats
const crowded = [];
for (let count = 0; count < 600; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  crowded.push(Math.floor(seed / 65536) % 50);
}
const result = sortedDistinct(crowded);
for (let index = 1; index < result.length; index += 1) {
  assert.ok(result[index - 1] < result[index]); // strictly increasing: sorted and no repeats
}
assert.equal(result.length, new Set(crowded).size); // nothing was lost
console.log('Solution 34: all tests passed');
```

**Approach:** By induction, each recursive call returns a pile with **no repeats**. So in a merge, a value can appear at most once in each pile, and an equal pair means exactly one item from each. The merge has three cases: smaller left, smaller right, equal (write once, move both fingers). That is why no comparison with the last written value is needed, unlike Problem 23, where the piles themselves could repeat.

**Dry run:** `[4, 1, 4, 2, 1]` cut into `[4, 1]` and `[4, 2, 1]`, which sort to `[1, 4]` and `[1, 2, 4]`.

| Step | Left front | Right front | Action | Merged so far |
|---|---|---|---|---|
| 1 | 1 | 1 | equal: write 1, move both | `[1]` |
| 2 | 4 | 2 | right smaller: write 2 | `[1, 2]` |
| 3 | 4 | 4 | equal: write 4, move both | `[1, 2, 4]` |
| 4 | none | none | both piles used up | `[1, 2, 4]` |

**Time complexity:** O(n log n), where `n` is the number of items. Piles shrink when values repeat, so the work can be lower.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** An empty array, one item, and an array of one repeated value (the result is a single item).

**Additional test:** 600 repeatable numbers in the range 0 to 49 come back strictly increasing with exactly as many values as the distinct count (asserted above).

### Solution 35: Pairwise Rounds of Merging

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeManyLists(lists) {
  if (lists.length === 0) {
    return [];
  }
  let current = lists.slice(); // a new outer array; merge never changes the inner lists
  while (current.length > 1) {
    const next = [];
    for (let index = 0; index < current.length; index += 2) {
      if (index + 1 < current.length) {
        next.push(merge(current[index], current[index + 1]));
      } else {
        next.push(current[index]); // no partner: this list waits for the next round
      }
    }
    current = next;
  }
  return current[0].slice(); // a copy, so a single input list is never handed back
}

assert.deepEqual(mergeManyLists([[1, 4], [2, 5], [3]]), [1, 2, 3, 4, 5]);
assert.deepEqual(mergeManyLists([[7]]), [7]);
assert.deepEqual(mergeManyLists([[], []]), []);
assert.deepEqual(mergeManyLists([]), []);
const lists = [[9], [1, 5], [3], [2, 8], [4]];
assert.deepEqual(mergeManyLists(lists), [1, 2, 3, 4, 5, 8, 9]); // additional test: five lists, three rounds
assert.deepEqual(lists, [[9], [1, 5], [3], [2, 8], [4]]); // the inputs are unchanged
const single = [[2, 3]];
assert.notEqual(mergeManyLists(single), single[0]); // a new array even for one list
console.log('Solution 35: all tests passed');
```

**Approach:** Each round halves the number of lists (rounding up), so about `log2(k)` rounds are needed for `k` lists. In a round, neighbours are paired with the ordinary merge; an odd list at the end has no partner and is carried into the next round unchanged. Merging neighbours keeps the lists' order and keeps every merge between lists of similar size, which is cheaper than adding lists one by one to a growing result.

**Dry run:** `[[9], [1, 5], [3], [2, 8], [4]]`.

| Round | Lists at the start | Pairs merged | Lists after |
|---|---|---|---|
| 1 | 5 lists | `[9]+[1,5]`, `[3]+[2,8]`; `[4]` waits | `[1,5,9]`, `[2,3,8]`, `[4]` |
| 2 | 3 lists | `[1,5,9]+[2,3,8]`; `[4]` waits | `[1,2,3,5,8,9]`, `[4]` |
| 3 | 2 lists | `[1,2,3,5,8,9]+[4]` | `[1,2,3,4,5,8,9]` |

**Time complexity:** O(n log k), where `n` is the total number of items and `k` the number of lists: each of about `log2(k)` rounds touches every item once.

**Space complexity:** O(n) auxiliary for the lists of the current round.

**Edge cases:** No lists, one list (copied), and empty lists (they merge away).

**Additional test:** Five lists take three rounds, as Problem 20 predicts (asserted above through the result and the unchanged input).

### Solution 36: Compute Each Key Once

```js
const assert = require('node:assert/strict');

function mergePairs(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex].key <= right[rightIndex].key) { // the left pair wins a tie: stable
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortPairs(pairs) {
  if (pairs.length <= 1) {
    return pairs.slice();
  }
  const middle = Math.floor(pairs.length / 2);
  return mergePairs(sortPairs(pairs.slice(0, middle)), sortPairs(pairs.slice(middle)));
}

function sortByKeyOnce(items, getKey) {
  const pairs = [];
  for (const item of items) {
    pairs.push({ item, key: getKey(item) }); // the only place getKey is called
  }
  const result = [];
  for (const pair of sortPairs(pairs)) {
    result.push(pair.item);
  }
  return result;
}

let calls = 0;
function countedLength(word) {
  calls += 1;
  return word.length;
}

assert.deepEqual(sortByKeyOnce(['pear', 'fig', 'apple', 'kiwi'], countedLength), ['fig', 'pear', 'kiwi', 'apple']);
assert.equal(calls, 4);
calls = 0;
assert.deepEqual(sortByKeyOnce([], countedLength), []);
assert.equal(calls, 0);
const many = [];
for (let count = 0; count < 100; count += 1) {
  many.push('x'.repeat((count * 7) % 13 + 1));
}
const sortedMany = sortByKeyOnce(many, countedLength);
assert.equal(calls, 100); // additional test: once per item, although merge sort makes hundreds of comparisons
assert.equal(sortedMany.length, 100);
assert.deepEqual(sortByKeyOnce(['b2', 'a9', 'c1'], (code) => code[1]), ['c1', 'b2', 'a9']); // string keys
console.log('Solution 36: all tests passed');
```

**Approach:** Decorate, sort, undecorate. Each item is paired with its key once, in a plain loop, so `getKey` runs `n` times. The merge sort then compares the stored keys, which costs nothing extra. Finally the items are pulled out of the sorted pairs. A merge sort that called `getKey` inside every comparison would call it about `2 * n * log2(n)` times in total. Using `<=` on the keys keeps ties in input order.

**Dry run:** `['pear', 'fig', 'apple', 'kiwi']`.

| Stage | State |
|---|---|
| decorate (4 calls to `getKey`) | `pear/4`, `fig/3`, `apple/5`, `kiwi/4` |
| merge `[pear/4]` + `[fig/3]` | `4 <= 3` false, so `fig/3, pear/4` |
| merge `[apple/5]` + `[kiwi/4]` | `5 <= 4` false, so `kiwi/4, apple/5` |
| merge the two results | `3 <= 4` take fig; `4 <= 4` take pear (tie, left wins); copy kiwi, apple |
| undecorate | `fig, pear, kiwi, apple` |

**Time complexity:** O(n log n) comparisons of stored keys plus `n` calls of `getKey`, where `n` is the number of items.

**Space complexity:** O(n) auxiliary for the pairs and the merged arrays, plus O(log n) call stack.

**Edge cases:** An empty array never calls `getKey`. Equal keys keep input order. Both numbers and strings work as keys because `<=` compares both.

**Additional test:** For 100 items the key function is called exactly 100 times (asserted above).

### Solution 37: Combine Matching Accounts

```js
const assert = require('node:assert/strict');

function combineAccounts(first, second, combine) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;
  while (firstIndex < first.length && secondIndex < second.length) {
    const a = first[firstIndex];
    const b = second[secondIndex];
    if (a.id < b.id) {
      merged.push({ id: a.id, balance: a.balance });
      firstIndex += 1;
    } else if (a.id > b.id) {
      merged.push({ id: b.id, balance: b.balance });
      secondIndex += 1;
    } else {
      merged.push({ id: a.id, balance: combine(a.balance, b.balance) }); // one record for the shared id
      firstIndex += 1;
      secondIndex += 1;
    }
  }
  while (firstIndex < first.length) {
    merged.push({ id: first[firstIndex].id, balance: first[firstIndex].balance });
    firstIndex += 1;
  }
  while (secondIndex < second.length) {
    merged.push({ id: second[secondIndex].id, balance: second[secondIndex].balance });
    secondIndex += 1;
  }
  return merged;
}

const first = [{ id: 1, balance: 50 }, { id: 4, balance: 10 }];
const second = [{ id: 1, balance: 25 }, { id: 3, balance: 5 }, { id: 4, balance: -10 }];
assert.deepEqual(combineAccounts(first, second, (a, b) => a + b), [
  { id: 1, balance: 75 },
  { id: 3, balance: 5 },
  { id: 4, balance: 0 },
]);
assert.deepEqual(combineAccounts(first, second, (a, b) => b), [
  { id: 1, balance: 25 },
  { id: 3, balance: 5 },
  { id: 4, balance: -10 },
]);
assert.deepEqual(combineAccounts([], [], (a, b) => a + b), []);
assert.deepEqual(first, [{ id: 1, balance: 50 }, { id: 4, balance: 10 }]); // the inputs are unchanged
const copied = combineAccounts(first, [], (a, b) => a + b);
assert.notEqual(copied[0], first[0]); // new objects, not the input records
assert.deepEqual(combineAccounts(first, second, (a, b) => Math.max(a, b)), [ // additional test: keep the larger
  { id: 1, balance: 50 },
  { id: 3, balance: 5 },
  { id: 4, balance: 10 },
]);
console.log('Solution 37: all tests passed');
```

**Approach:** This is the merge with a third case. Compare the fronts' `id`s: the smaller id is copied into a new record and its finger moves; equal ids are written once with the balance chosen by `combine`, and **both** fingers move. The decision about how to combine is handed in as a function, so the same merge can add, keep the larger value, or let the newer ledger win. Records are rebuilt, never reused, so callers cannot change the result by accident.

**Dry run:** the sum rule on the example ledgers.

| Step | First front | Second front | Action | Merged so far |
|---|---|---|---|---|
| 1 | id 1 | id 1 | equal: 50 + 25 | `1:75` |
| 2 | id 4 | id 3 | second smaller | `1:75, 3:5` |
| 3 | id 4 | id 4 | equal: 10 + -10 | `1:75, 3:5, 4:0` |
| 4 | used up | used up | done | same |

**Time complexity:** O(n + m), where `n` and `m` are the two ledger lengths.

**Space complexity:** O(n + m) for the new records (the result itself).

**Edge cases:** Two empty ledgers give `[]`. A ledger merged with an empty one returns copies of its records. The order of the two balances given to `combine` is always first ledger, then second.

**Additional test:** With `Math.max` as the rule, ids 1 and 4 keep `50` and `10` (asserted above).

### Solution 38: Descending Without Flipping the Ties

```js
const assert = require('node:assert/strict');

function mergeDescending(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex].score >= right[rightIndex].score) { // a tie takes the left (earlier) record
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortDescendingStable(records) {
  if (records.length <= 1) {
    return records.slice();
  }
  const middle = Math.floor(records.length / 2);
  return mergeDescending(sortDescendingStable(records.slice(0, middle)), sortDescendingStable(records.slice(middle)));
}

function namesOf(records) {
  const names = [];
  for (const record of records) {
    names.push(record.name);
  }
  return names;
}

const board = [
  { name: 'Ann', score: 90 },
  { name: 'Bo', score: 85 },
  { name: 'Cy', score: 90 },
  { name: 'Di', score: 85 },
];
assert.deepEqual(namesOf(sortDescendingStable(board)), ['Ann', 'Cy', 'Bo', 'Di']);
assert.deepEqual(sortDescendingStable([]), []);
assert.deepEqual(namesOf(board), ['Ann', 'Bo', 'Cy', 'Di']); // the input is unchanged

// additional test: ascending-then-reverse flips the ties, which is the bug this problem avoids
function ascendingStable(records) {
  if (records.length <= 1) {
    return records.slice();
  }
  const middle = Math.floor(records.length / 2);
  const left = ascendingStable(records.slice(0, middle));
  const right = ascendingStable(records.slice(middle));
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length || rightIndex < right.length) {
    if (rightIndex >= right.length || (leftIndex < left.length && left[leftIndex].score <= right[rightIndex].score)) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  return merged;
}
const ascending = ascendingStable(board);
const reversedCopy = [];
for (let index = ascending.length - 1; index >= 0; index -= 1) {
  reversedCopy.push(ascending[index]);
}
assert.deepEqual(namesOf(reversedCopy), ['Cy', 'Ann', 'Di', 'Bo']); // ties flipped
console.log('Solution 38: all tests passed');
```

**Approach:** Stability means ties keep their **input** order, whatever the direction. In a descending merge, flip only the comparison for different scores: the left record goes first when its score is `>=` the right one. The `=` part is the tie rule, and it still picks the left (earlier) record. Reversing an ascending result also reverses every group of ties, so it is a different, wrong answer.

**Dry run:** the four records.

| Merge | Fronts compared | Decision | Result |
|---|---|---|---|
| `[Ann 90]` + `[Bo 85]` | 90 >= 85 | take Ann | `Ann, Bo` |
| `[Cy 90]` + `[Di 85]` | 90 >= 85 | take Cy | `Cy, Di` |
| `[Ann, Bo]` + `[Cy, Di]` | 90 >= 90 (tie) | take Ann (left) | `Ann` |
| same | 85 >= 90 false | take Cy | `Ann, Cy` |
| same | 85 >= 85 (tie) | take Bo (left), then copy Di | `Ann, Cy, Bo, Di` |

**Time complexity:** O(n log n), where `n` is the number of records.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** An empty list, a single record, and a list where everyone ties (the output equals the input order).

**Additional test:** An ascending stable sort followed by a reversal gives `Cy, Ann, Di, Bo`, with both tie groups flipped (asserted above).

### Solution 39: Cheapest Order to Merge Piles

```js
const assert = require('node:assert/strict');

// Removes and returns the smallest pile: it moves the last pile into its slot, then pops.
function takeSmallest(piles) {
  let smallestIndex = 0;
  for (let index = 1; index < piles.length; index += 1) {
    if (piles[index] < piles[smallestIndex]) {
      smallestIndex = index;
    }
  }
  const smallest = piles[smallestIndex];
  piles[smallestIndex] = piles[piles.length - 1];
  piles.pop();
  return smallest;
}

function cheapestMergeCost(sizes) {
  const piles = sizes.slice();
  let totalCost = 0;
  while (piles.length > 1) {
    const first = takeSmallest(piles);
    const second = takeSmallest(piles);
    const merged = first + second; // moving these items is the cost of this merge
    totalCost += merged;
    piles.push(merged);
  }
  return totalCost;
}

// Tries every pair at every step; only used to check the rule on small inputs.
function cheapestByTryingAll(sizes) {
  if (sizes.length <= 1) {
    return 0;
  }
  let best = Infinity;
  for (let i = 0; i < sizes.length; i += 1) {
    for (let j = i + 1; j < sizes.length; j += 1) {
      const rest = [];
      for (let k = 0; k < sizes.length; k += 1) {
        if (k !== i && k !== j) {
          rest.push(sizes[k]);
        }
      }
      const merged = sizes[i] + sizes[j];
      rest.push(merged);
      best = Math.min(best, merged + cheapestByTryingAll(rest));
    }
  }
  return best;
}

assert.equal(cheapestMergeCost([10, 1, 1, 1]), 18);
assert.equal(cheapestMergeCost([4, 3, 2]), 14);
assert.equal(cheapestMergeCost([7]), 0);
assert.equal(cheapestMergeCost([]), 0);
const trials = [[5, 5, 5, 5], [1, 2, 3, 4, 5], [3, 3, 3], [2, 7, 1, 8, 2, 8], [9, 1], [6, 1, 6, 1, 6]];
for (const sizes of trials) { // additional test: the rule matches trying every order
  assert.equal(cheapestMergeCost(sizes), cheapestByTryingAll(sizes));
}
console.log('Solution 39: all tests passed');
```

**Approach:** Every item of a pile is moved again each time its pile is merged. A merge made early produces a pile that is merged again later, so its items are moved more often. It is therefore cheapest to make the early merges out of the smallest piles. Merge the two smallest piles, put the new pile back, and repeat. The brute-force check in the code tries every pair at every step and agrees with the rule on several inputs. (A min-heap would find the two smallest faster.)

**Dry run:** `[4, 3, 2]`.

| Step | Piles before | Two smallest | Cost of this merge | Total |
|---|---|---|---|---|
| 1 | `[4, 3, 2]` | 2 and 3 | 5 | 5 |
| 2 | `[4, 5]` | 4 and 5 | 9 | 14 |
| end | `[9]` | | | 14 |

**Time complexity:** O(k²), where `k` is the number of piles: `k - 1` rounds, each scanning up to `k` piles twice. With a min-heap it is O(k log k).

**Space complexity:** O(k) auxiliary for the copy of `sizes`.

**Edge cases:** No pile or one pile costs 0. Two piles cost their sum. Equal sizes work with any tie choice.

**Additional test:** Six different size lists give the same cost as trying every merge order (asserted above).

### Solution 40: Comparisons Saved at Size n

```js
const assert = require('node:assert/strict');

function worst(n) {
  if (n <= 1) {
    return 0; // nothing to merge
  }
  const leftSize = Math.floor(n / 2);
  return worst(leftSize) + worst(n - leftSize) + (n - 1); // a merge of n items needs at most n - 1 comparisons
}

function comparisonsSaved(n) {
  const mergeSortWorst = worst(n);
  const quadraticWorst = (n * (n - 1)) / 2;
  return { mergeSortWorst, quadraticWorst, saved: quadraticWorst - mergeSortWorst };
}

assert.deepEqual(comparisonsSaved(8), { mergeSortWorst: 17, quadraticWorst: 28, saved: 11 });
assert.deepEqual(comparisonsSaved(5), { mergeSortWorst: 8, quadraticWorst: 10, saved: 2 });
assert.deepEqual(comparisonsSaved(1), { mergeSortWorst: 0, quadraticWorst: 0, saved: 0 });
assert.deepEqual(comparisonsSaved(2), { mergeSortWorst: 1, quadraticWorst: 1, saved: 0 });
assert.deepEqual(comparisonsSaved(100), { mergeSortWorst: 573, quadraticWorst: 4950, saved: 4377 });
for (let power = 1; power <= 10; power += 1) { // additional test: for n = 2^p the worst case is p * 2^p - 2^p + 1
  const n = 2 ** power;
  assert.equal(worst(n), power * n - n + 1);
}
assert.equal(comparisonsSaved(100000).mergeSortWorst, 1568929); // about n * log2(n), against 5 billion
console.log('Solution 40: all tests passed');
```

**Approach:** The worst-case count follows the recursion tree: two smaller sorts plus one merge. A merge of `n` items stops comparing as soon as one pile is empty, so it needs at most `n - 1` comparisons. Adding those over the levels gives about `n * log2(n)`, while the quadratic sorts need about `n * n / 2`. The function mirrors the sort: it cuts at `Math.floor(n / 2)`, exactly like the real merge sort.

**Dry run:** `comparisonsSaved(5)`.

| Call | Cut | Merge cost `n - 1` | Value |
|---|---|---|---|
| `worst(1)` | | | 0 |
| `worst(2)` | 1 + 1 | 1 | 0 + 0 + 1 = 1 |
| `worst(3)` | 1 + 2 | 2 | 0 + 1 + 2 = 3 |
| `worst(5)` | 2 + 3 | 4 | 1 + 3 + 4 = 8 |

The quadratic count is `5 * 4 / 2 = 10`, so `saved` is `10 - 8 = 2`.

**Time complexity:** O(n), where `n` is the input number: the recursion makes `2n - 1` calls in total.

**Space complexity:** O(log n) auxiliary for the call stack, since the depth is about `log2(n)`.

**Edge cases:** `n = 1` returns zeros. For 2 and 3 items merge sort saves nothing; from 4 items on it saves something, and the saving grows quickly.

**Additional test:** For `n = 2, 4, ..., 1024` the count equals `p * n - n + 1` with `n = 2^p` (asserted above), and 100000 items need `1568929` comparisons in the worst case.

### Solution 41: Larger Items on the Left

```js
const assert = require('node:assert/strict');

function mergeIndexes(left, right, items, counts) {
  const merged = [];
  let leftFinger = 0;
  let rightFinger = 0;
  while (leftFinger < left.length && rightFinger < right.length) {
    if (items[left[leftFinger]] <= items[right[rightFinger]]) { // a tie: the left item is not larger
      merged.push(left[leftFinger]);
      leftFinger += 1;
    } else {
      counts[right[rightFinger]] += left.length - leftFinger; // these left positions are earlier AND larger
      merged.push(right[rightFinger]);
      rightFinger += 1;
    }
  }
  while (leftFinger < left.length) {
    merged.push(left[leftFinger]);
    leftFinger += 1;
  }
  while (rightFinger < right.length) {
    merged.push(right[rightFinger]);
    rightFinger += 1;
  }
  return merged;
}

function sortIndexes(indexes, items, counts) {
  if (indexes.length <= 1) {
    return indexes.slice();
  }
  const middle = Math.floor(indexes.length / 2);
  const left = sortIndexes(indexes.slice(0, middle), items, counts);
  const right = sortIndexes(indexes.slice(middle), items, counts);
  return mergeIndexes(left, right, items, counts);
}

function countLargerOnLeft(items) {
  const counts = [];
  const indexes = [];
  for (let index = 0; index < items.length; index += 1) {
    counts.push(0);
    indexes.push(index);
  }
  sortIndexes(indexes, items, counts);
  return counts;
}

function countByPairs(items) {
  const counts = [];
  for (let i = 0; i < items.length; i += 1) {
    let larger = 0;
    for (let j = 0; j < i; j += 1) {
      if (items[j] > items[i]) {
        larger += 1;
      }
    }
    counts.push(larger);
  }
  return counts;
}

assert.deepEqual(countLargerOnLeft([5, 2, 6, 1]), [0, 1, 0, 3]);
assert.deepEqual(countLargerOnLeft([3, 3]), [0, 0]);
assert.deepEqual(countLargerOnLeft([]), []);
assert.deepEqual(countLargerOnLeft([1, 2, 3]), [0, 0, 0]);
assert.deepEqual(countLargerOnLeft([3, 2, 1]), [0, 1, 2]);
let seed = 7; // additional test: 300 repeatable numbers with many ties, against the pair-by-pair answer
const crowded = [];
for (let count = 0; count < 300; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  crowded.push(Math.floor(seed / 65536) % 40);
}
assert.deepEqual(countLargerOnLeft(crowded), countByPairs(crowded));
console.log('Solution 41: all tests passed');
```

**Approach:** The merge moves items around, so the answers cannot be stored in the sorted order. Instead, sort the **positions** (indexes) by the values they point to, and keep a `counts` array that stays indexed by original position. In a merge, every left position came from an earlier part of the array than every right position. If a right item is strictly smaller than the left front, it is smaller than all `left.length - leftFinger` left items still waiting, and those stood before it. So they all add to that right position's count. A tie takes the left item, so equal items add nothing.

**Dry run:** `[5, 2, 6, 1]`.

| Merge (left + right, as positions) | Comparison | Action | `counts` |
|---|---|---|---|
| `[0]` + `[1]` | 5 <= 2 false | position 1 wins, 1 left item waits | `[0, 1, 0, 0]` |
| `[2]` + `[3]` | 6 <= 1 false | position 3 wins, 1 waits | `[0, 1, 0, 1]` |
| `[1, 0]` + `[3, 2]` | 2 <= 1 false | position 3 wins, 2 wait | `[0, 1, 0, 3]` |
| same | 2 <= 6, then 5 <= 6 | left positions go first, then copy 2 | `[0, 1, 0, 3]` |

**Time complexity:** O(n log n), where `n` is the number of items.

**Space complexity:** O(n) auxiliary for the index arrays and `counts`, plus O(log n) call stack.

**Edge cases:** An empty array gives `[]`. Equal items count as zero. A sorted array gives all zeros and a reversed one gives `0, 1, 2, ...`.

**Additional test:** 300 repeatable numbers with many ties match the slow pair-by-pair answer (asserted above).

### Solution 42: Count the Doubled Pairs

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortAndCountDoubled(items, tally) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = sortAndCountDoubled(items.slice(0, middle), tally);
  const right = sortAndCountDoubled(items.slice(middle), tally);

  let finger = 0; // first left item that is more than double the current right item
  for (const value of right) {
    while (finger < left.length && left[finger] <= 2 * value) {
      finger += 1;
    }
    tally.pairs += left.length - finger;
  }
  return merge(left, right);
}

function countDoubledPairs(items) {
  const tally = { pairs: 0 };
  sortAndCountDoubled(items, tally);
  return tally.pairs;
}

function countByPairs(items) {
  let pairs = 0;
  for (let i = 0; i < items.length; i += 1) {
    for (let j = i + 1; j < items.length; j += 1) {
      if (items[i] > 2 * items[j]) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countDoubledPairs([1, 3, 2, 3, 1]), 2);
assert.equal(countDoubledPairs([2, 4, 3, 5, 1]), 3);
assert.equal(countDoubledPairs([-5, -5]), 1);
assert.equal(countDoubledPairs([]), 0);
assert.equal(countDoubledPairs([2147483647, -2147483648]), 1);
let seed = 21; // additional test: 300 repeatable numbers, positive and negative
const mixed = [];
for (let count = 0; count < 300; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  mixed.push((Math.floor(seed / 65536) % 41) - 20);
}
assert.equal(countDoubledPairs(mixed), countByPairs(mixed));
console.log('Solution 42: all tests passed');
```

**Approach:** The recursion counts pairs inside each half; the pass before the merge counts pairs with the first item in the left half and the second in the right half. Both piles are sorted at that moment. As `value` grows through the right pile, `2 * value` grows too, so the left finger only moves forward: every left item from the finger onward is more than double `value`. This is a two-finger walk, so the pass costs `O(left + right)`. The counting needs its own pass because "more than double" is not the order used by the merge. Afterwards the ordinary merge builds the sorted pile for the next level.

**Dry run:** `[2, 4, 3, 5, 1]`, one row per counting pass.

| Piles (left + right) | Counting pass | Added | Total |
|---|---|---|---|
| `[2]` + `[4]` | 4: `2 <= 8`, finger moves, nothing left | 0 | 0 |
| `[5]` + `[1]` | 1: `5 <= 2` false, 1 item waits | 1 | 1 |
| `[3]` + `[1, 5]` | 1: `3 <= 2` false, 1 waits; 5: `3 <= 10`, nothing | 1 | 2 |
| `[2, 4]` + `[1, 3, 5]` | 1: `2 <= 2` move, `4 <= 2` false, 1 waits; 3: `4 <= 6` move; 5: nothing | 1 | 3 |

**Time complexity:** O(n log n), where `n` is the number of items: each level does a counting pass and a merge, each linear.

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** Negative numbers work because `2 * value` still grows with `value`. Large values near the 32-bit limits are safe in JavaScript numbers. An empty or one-item array counts zero pairs.

**Additional test:** 300 repeatable numbers between -20 and 20 agree with the slow pair-by-pair count (asserted above).

### Solution 43: How Different Are Two Rankings

```js
const assert = require('node:assert/strict');

function mergeAndCount(left, right, tally) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
      tally.inversions += left.length - leftIndex;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function sortAndTally(items, tally) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return mergeAndCount(sortAndTally(items.slice(0, middle), tally), sortAndTally(items.slice(middle), tally), tally);
}

function rankingDistance(mine, yours) {
  const positionInYours = new Map();
  for (let index = 0; index < yours.length; index += 1) {
    positionInYours.set(yours[index], index);
  }
  const translated = [];
  for (const film of mine) {
    translated.push(positionInYours.get(film)); // my order, written in your numbers
  }
  const tally = { inversions: 0 };
  sortAndTally(translated, tally);
  return tally.inversions;
}

function distanceByPairs(mine, yours) {
  let disagreements = 0;
  for (let i = 0; i < mine.length; i += 1) {
    for (let j = i + 1; j < mine.length; j += 1) {
      if (yours.indexOf(mine[i]) > yours.indexOf(mine[j])) {
        disagreements += 1;
      }
    }
  }
  return disagreements;
}

assert.equal(rankingDistance(['Alien', 'Brazil', 'Casablanca', 'Dune'], ['Brazil', 'Alien', 'Dune', 'Casablanca']), 2);
assert.equal(rankingDistance(['A', 'B', 'C'], ['C', 'B', 'A']), 3);
assert.equal(rankingDistance([], []), 0);
assert.equal(rankingDistance(['X'], ['X']), 0);
assert.equal(rankingDistance(['A', 'B', 'C', 'D'], ['A', 'B', 'C', 'D']), 0);
const mineList = ['a', 'b', 'c', 'd', 'e', 'f']; // additional test: a shuffled ranking against the pair-by-pair check
const yoursList = ['d', 'a', 'f', 'b', 'e', 'c'];
assert.equal(rankingDistance(mineList, yoursList), distanceByPairs(mineList, yoursList));
assert.equal(rankingDistance(mineList, yoursList), 7);
console.log('Solution 43: all tests passed');
```

**Approach:** Two films are ranked in opposite order by the friends exactly when, after rewriting `mine` as positions in `yours`, that pair is out of order (an inversion). So the problem becomes Problem 31 in disguise. The `Map` makes each film's position a quick lookup (one pass over `yours`), and the inversion count does the rest in `O(n log n)`. The slow `indexOf` check appears only in the test.

**Dry run:** `mine = [Alien, Brazil, Casablanca, Dune]`, `yours = [Brazil, Alien, Dune, Casablanca]`.

| Step | What happens | Result |
|---|---|---|
| 1 | build the lookup from `yours` | Brazil 0, Alien 1, Dune 2, Casablanca 3 |
| 2 | translate `mine` | `[1, 0, 3, 2]` |
| 3 | merge `[1]` + `[0]` | `0` wins, 1 left item waits: 1 |
| 4 | merge `[3]` + `[2]` | `2` wins, 1 waits: total 2 |
| 5 | merge `[0, 1]` + `[2, 3]` | left always wins: total 2 |

**Time complexity:** O(n log n), where `n` is the number of films: one pass for the lookup and the inversion count.

**Space complexity:** O(n) auxiliary for the lookup, the translated list and the merged arrays.

**Edge cases:** Empty lists give 0. Identical rankings give 0. Fully reversed rankings give `n * (n - 1) / 2`.

**Additional test:** The ranking `d a f b e c` against `a b c d e f` differs in 7 pairs, matching the pair-by-pair check (asserted above).

### Solution 44: Build the Worst Case

```js
const assert = require('node:assert/strict');

// Builds the arrangement of the sorted values that makes every merge use the most comparisons.
function buildBackwards(sortedValues) {
  if (sortedValues.length <= 1) {
    return sortedValues.slice();
  }
  const leftValues = [];
  const rightValues = [];
  for (let index = 0; index < sortedValues.length; index += 1) {
    if (index % 2 === 0) {
      rightValues.push(sortedValues[index]); // the right pile gets positions 0, 2, 4, ...
    } else {
      leftValues.push(sortedValues[index]); // the left pile gets 1, 3, 5, ...: floor(n / 2) of them
    }
  }
  const arranged = buildBackwards(leftValues);
  for (const value of buildBackwards(rightValues)) {
    arranged.push(value);
  }
  return arranged;
}

function worstCaseInput(n) {
  const sortedValues = [];
  for (let value = 1; value <= n; value += 1) {
    sortedValues.push(value);
  }
  return buildBackwards(sortedValues);
}

// Checking tools: the counting merge sort from Problem 27 and the formula from Problem 40.
function countComparisons(items) {
  let comparisons = 0;
  function sortPile(pile) {
    if (pile.length <= 1) {
      return pile.slice();
    }
    const middle = Math.floor(pile.length / 2);
    const left = sortPile(pile.slice(0, middle));
    const right = sortPile(pile.slice(middle));
    const merged = [];
    let leftIndex = 0;
    let rightIndex = 0;
    while (leftIndex < left.length && rightIndex < right.length) {
      comparisons += 1;
      if (left[leftIndex] <= right[rightIndex]) {
        merged.push(left[leftIndex]);
        leftIndex += 1;
      } else {
        merged.push(right[rightIndex]);
        rightIndex += 1;
      }
    }
    while (leftIndex < left.length) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    }
    while (rightIndex < right.length) {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
    return merged;
  }
  sortPile(items);
  return comparisons;
}

function worst(n) {
  if (n <= 1) {
    return 0;
  }
  const leftSize = Math.floor(n / 2);
  return worst(leftSize) + worst(n - leftSize) + (n - 1);
}

assert.deepEqual(worstCaseInput(1), [1]);
assert.deepEqual(worstCaseInput(4), [4, 2, 3, 1]);
assert.deepEqual(worstCaseInput(8), [8, 4, 6, 2, 7, 3, 5, 1]);
assert.equal(countComparisons(worstCaseInput(4)), 5);
assert.equal(countComparisons(worstCaseInput(8)), 17);
for (let n = 1; n <= 64; n += 1) { // additional test: every size from 1 to 64
  const built = worstCaseInput(n);
  assert.equal(built.length, n);
  assert.equal(new Set(built).size, n); // each value once
  assert.equal(countComparisons(built), worst(n));
}
assert.equal(countComparisons(worstCaseInput(1000)), 8977);
console.log('Solution 44: all tests passed');
```

**Approach:** A merge of two piles makes every possible comparison when the two largest items are in different piles, so neither pile runs out early. The sorted halves must therefore **interleave**. Work backwards from the sorted list: give the items at positions `1, 3, 5, ...` to the left pile and `0, 2, 4, ...` to the right pile, which also gives the left pile `floor(n / 2)` items as the cut requires. Each pile is then arranged by the same rule, because it too must be a worst case for its own sort. The answer is the left arrangement followed by the right arrangement. The code confirms the claim by counting.

**Dry run:** `worstCaseInput(4)`.

| Call | Sorted values | Left pile (odd positions) | Right pile (even positions) | Result |
|---|---|---|---|---|
| `build` | `[1, 2, 3, 4]` | `[2, 4]` | `[1, 3]` | left then right |
| `build` | `[2, 4]` | `[4]` | `[2]` | `[4, 2]` |
| `build` | `[1, 3]` | `[3]` | `[1]` | `[3, 1]` |
| answer | | | | `[4, 2, 3, 1]` |

Sorting `[4, 2, 3, 1]`: `[4]+[2]` costs 1, `[3]+[1]` costs 1, `[2, 4]+[1, 3]` costs 3, total 5.

**Time complexity:** O(n log n), where `n` is the input number: each recursion level handles `n` values.

**Space complexity:** O(n) auxiliary for the piles and the result.

**Edge cases:** `n = 1` returns `[1]`, `n = 2` returns `[2, 1]`, odd sizes give the right pile one more item (as the cut at `Math.floor` does).

**Additional test:** For every `n` from 1 to 64, and for 1000, the arrangement holds each number once and costs exactly `worst(n)` comparisons (asserted above).

### Solution 45: Natural Merge Sort

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) { // a tie keeps the earlier run first
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function findRuns(items) {
  const runs = [];
  let current = [];
  for (const item of items) {
    if (current.length > 0 && current[current.length - 1] > item) {
      runs.push(current); // the sequence went down: this run is finished
      current = [];
    }
    current.push(item);
  }
  if (current.length > 0) {
    runs.push(current);
  }
  return runs;
}

function naturalMergeSort(items) {
  let runs = findRuns(items);
  const runCount = runs.length;
  if (runCount === 0) {
    return { sorted: [], runs: 0 };
  }
  while (runs.length > 1) {
    const next = [];
    for (let index = 0; index < runs.length; index += 2) {
      if (index + 1 < runs.length) {
        next.push(merge(runs[index], runs[index + 1]));
      } else {
        next.push(runs[index]); // no partner: wait for the next round
      }
    }
    runs = next;
  }
  return { sorted: runs[0], runs: runCount };
}

assert.deepEqual(naturalMergeSort([5, 6, 7, 1, 2, 9, 3]), { sorted: [1, 2, 3, 5, 6, 7, 9], runs: 3 });
assert.deepEqual(naturalMergeSort([1, 2, 3]), { sorted: [1, 2, 3], runs: 1 });
assert.deepEqual(naturalMergeSort([3, 2, 1]), { sorted: [1, 2, 3], runs: 3 });
assert.deepEqual(naturalMergeSort([4, 4, 4]), { sorted: [4, 4, 4], runs: 1 }); // equal items stay in one run
assert.deepEqual(naturalMergeSort([]), { sorted: [], runs: 0 });
const input = [2, 1];
naturalMergeSort(input);
assert.deepEqual(input, [2, 1]); // the input is unchanged
const nearly = []; // additional test: 200 items in order except that one block is swapped to the front
for (let value = 101; value <= 200; value += 1) {
  nearly.push(value);
}
for (let value = 1; value <= 100; value += 1) {
  nearly.push(value);
}
const result = naturalMergeSort(nearly);
assert.equal(result.runs, 2);
assert.equal(result.sorted[0], 1);
assert.equal(result.sorted[199], 200);
console.log('Solution 45: all tests passed');
```

**Approach:** `findRuns` walks the array once and starts a new run whenever an item is smaller than the one before it. A pile of equal items stays in one run, and ties never split a run, so earlier items still come first and the sort is stable. Each run is already sorted, so the sort starts where ordinary merge sort would need `log2(n)` levels to arrive. Then neighbouring runs are merged in rounds, the same pairing as Problem 35, until one run is left. A sorted array is one run and is returned after a single pass.

**Dry run:** `[5, 6, 7, 1, 2, 9, 3]`.

| Round | Runs at the start | Merges | Runs after |
|---|---|---|---|
| find runs | | `5 6 7`, then 1 < 7 starts a new run: `1 2 9`, then 3 < 9: `3` | 3 runs |
| 1 | `[5,6,7]`, `[1,2,9]`, `[3]` | merge the first two; `[3]` waits | `[1,2,5,6,7,9]`, `[3]` |
| 2 | 2 runs | merge them | `[1,2,3,5,6,7,9]` |

**Time complexity:** O(n log r), where `n` is the number of items and `r` the number of runs (`r <= n`): `log2(r)` rounds, each touching every item. Sorted input costs O(n); the worst case, `r = n`, is O(n log n).

**Space complexity:** O(n) auxiliary for the runs and merged arrays.

**Edge cases:** An empty array has 0 runs. One item is one run. A fully reversed array has `n` runs of one item each, which is the worst case.

**Additional test:** Two blocks of 100 numbers, swapped, form two runs and need one merge (asserted above).

### Solution 46: Small Pieces by Insertion

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function insertionSortCopy(pile) {
  const sorted = pile.slice();
  for (let index = 1; index < sorted.length; index += 1) {
    const value = sorted[index];
    let position = index - 1;
    while (position >= 0 && sorted[position] > value) { // > (not >=) keeps equal items in order
      sorted[position + 1] = sorted[position];
      position -= 1;
    }
    sorted[position + 1] = value;
  }
  return sorted;
}

function hybridMergeSort(items, cutoff) {
  const counter = { merges: 0 };
  function sortPile(pile) {
    if (pile.length <= cutoff) {
      return insertionSortCopy(pile); // small pile: no more cutting
    }
    const middle = Math.floor(pile.length / 2);
    const left = sortPile(pile.slice(0, middle));
    const right = sortPile(pile.slice(middle));
    counter.merges += 1;
    return merge(left, right);
  }
  return { sorted: sortPile(items), merges: counter.merges };
}

assert.deepEqual(hybridMergeSort([5, 2, 9, 1, 7, 3, 8], 3), { sorted: [1, 2, 3, 5, 7, 8, 9], merges: 2 });
assert.deepEqual(hybridMergeSort([5, 2, 9, 1, 7, 3, 8], 1), { sorted: [1, 2, 3, 5, 7, 8, 9], merges: 6 });
assert.deepEqual(hybridMergeSort([5, 2, 9], 10), { sorted: [2, 5, 9], merges: 0 });
assert.deepEqual(hybridMergeSort([], 4), { sorted: [], merges: 0 });
let seed = 5; // additional test: every cutoff from 1 to 12 sorts 60 repeatable numbers the same way
const numbers = [];
for (let count = 0; count < 60; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  numbers.push(Math.floor(seed / 65536) % 30);
}
const reference = hybridMergeSort(numbers, 1);
assert.equal(reference.merges, 59); // plain merge sort: n - 1 merges
let previousMerges = reference.merges;
for (let cutoff = 2; cutoff <= 12; cutoff += 1) {
  const result = hybridMergeSort(numbers, cutoff);
  assert.deepEqual(result.sorted, reference.sorted);
  assert.ok(result.merges <= previousMerges); // a bigger cutoff never needs more merges
  previousMerges = result.merges;
}
console.log('Solution 46: all tests passed');
```

**Approach:** The base case changes from "one item" to "at most `cutoff` items". Such a pile is sorted by insertion sort on a copy, which has little overhead for small sizes. Larger piles are cut and merged as usual, and each merge is counted. The cutoff trades merging work against insertion work: a cutoff of 1 is plain merge sort, and a cutoff of at least `n` is plain insertion sort with no merge. Using `>` when shifting leaves equal items in place, so the hybrid stays stable.

**Dry run:** `[5, 2, 9, 1, 7, 3, 8]` with cutoff 3.

| Pile | Length vs cutoff | Action | Merges |
|---|---|---|---|
| `[5,2,9,1,7,3,8]` | 7 > 3 | cut into `[5,2,9]` and `[1,7,3,8]` | 0 |
| `[5,2,9]` | 3 <= 3 | insertion: 2 moves before 5 | `[2,5,9]` |
| `[1,7,3,8]` | 4 > 3 | cut into `[1,7]` and `[3,8]`, each already ordered by insertion | 0 |
| merge `[1,7]` + `[3,8]` | | `[1,3,7,8]` | 1 |
| merge `[2,5,9]` + `[1,3,7,8]` | | `[1,2,3,5,7,8,9]` | 2 |

**Time complexity:** O(n log(n / c) + n * c), where `n` is the number of items and `c` the cutoff: about `log2(n / c)` merge levels and insertion sorts of at most `c * c / 2` steps on each of `n / c` piles. For a fixed small cutoff this is O(n log n).

**Space complexity:** O(n) auxiliary, plus O(log n) call stack.

**Edge cases:** An empty array is a pile of 0 items (at most the cutoff) and returns at once. A cutoff of at least the length means 0 merges.

**Additional test:** For cutoffs 1 to 12 on 60 repeatable numbers the sorted result never changes, plain merge sort makes 59 merges, and bigger cutoffs never merge more (asserted above).

### Solution 47: Join Two Sorted Tables

```js
const assert = require('node:assert/strict');

function joinSorted(left, right) {
  const joined = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    const leftKey = left[leftIndex].key;
    const rightKey = right[rightIndex].key;
    if (leftKey < rightKey) {
      leftIndex += 1; // no match for this left record
    } else if (leftKey > rightKey) {
      rightIndex += 1; // no match for this right record
    } else {
      let leftEnd = leftIndex;
      while (leftEnd < left.length && left[leftEnd].key === leftKey) {
        leftEnd += 1;
      }
      let rightEnd = rightIndex;
      while (rightEnd < right.length && right[rightEnd].key === leftKey) {
        rightEnd += 1;
      }
      for (let l = leftIndex; l < leftEnd; l += 1) {
        for (let r = rightIndex; r < rightEnd; r += 1) {
          joined.push({ key: leftKey, a: left[l].a, b: right[r].b });
        }
      }
      leftIndex = leftEnd; // both fingers jump past the whole group
      rightIndex = rightEnd;
    }
  }
  return joined;
}

function joinByPairs(left, right) {
  const joined = [];
  for (const l of left) {
    for (const r of right) {
      if (l.key === r.key) {
        joined.push({ key: l.key, a: l.a, b: r.b });
      }
    }
  }
  return joined;
}

const left = [{ key: 1, a: 'x1' }, { key: 2, a: 'x2' }, { key: 2, a: 'x3' }, { key: 4, a: 'x4' }];
const right = [{ key: 2, b: 'y1' }, { key: 2, b: 'y2' }, { key: 3, b: 'y3' }, { key: 4, b: 'y4' }];
assert.deepEqual(joinSorted(left, right), [
  { key: 2, a: 'x2', b: 'y1' },
  { key: 2, a: 'x2', b: 'y2' },
  { key: 2, a: 'x3', b: 'y1' },
  { key: 2, a: 'x3', b: 'y2' },
  { key: 4, a: 'x4', b: 'y4' },
]);
assert.deepEqual(joinSorted([], right), []);
assert.deepEqual(joinSorted(left, []), []);
assert.deepEqual(joinSorted([{ key: 1, a: 'p' }], [{ key: 2, b: 'q' }]), []);
let seed = 3; // additional test: two sorted tables of 40 records with many repeated keys
function makeTable(name, length) {
  const table = [];
  let key = 0;
  for (let count = 0; count < length; count += 1) {
    seed = (seed * 1664525 + 1013904223) % 4294967296;
    key += Math.floor(seed / 65536) % 3; // keys never go down; a step of 0 repeats the key
    table.push({ key, [name]: name + count });
  }
  return table;
}
const bigLeft = makeTable('a', 40);
const bigRight = makeTable('b', 40);
assert.deepEqual(joinSorted(bigLeft, bigRight), joinByPairs(bigLeft, bigRight));
console.log('Solution 47: all tests passed');
```

**Approach:** The two fingers of a merge still decide everything, but nothing is copied for keys that exist on one side only: the finger with the smaller key simply moves on. When the keys are equal, a whole **group** of records may share the key on each side. The code finds where each group ends, writes all `left group x right group` pairs with two nested loops, and moves both fingers past the groups, so no match is missed or repeated. The output order follows the problem: by key, then left records, then right records.

**Dry run:** the example tables.

| Fingers (left key, right key) | Action | Pairs added |
|---|---|---|
| 1, 2 | left smaller: skip `x1` | 0 |
| 2, 2 | equal: left group `x2, x3`, right group `y1, y2`; jump both | 4 |
| 4, 3 | right smaller: skip `y3` | 0 |
| 4, 4 | equal: groups `x4` and `y4`; jump both | 1 |
| end | left finger is at the end | total 5 |

**Time complexity:** O(n + m + p), where `n` and `m` are the table lengths and `p` the number of pairs written (a group of `g` on the left and `h` on the right makes `g * h` pairs).

**Space complexity:** O(p) for the output; no other structure is needed.

**Edge cases:** An empty table gives `[]`. Keys on only one side give `[]`. Groups of different sizes multiply out. Keys must really be sorted, or matches are missed.

**Additional test:** Two repeatable 40-record tables with many repeated keys give the same pairs, in the same order, as the nested-loop check (asserted above).

### Solution 48: Merge Inside One Array

```js
const assert = require('node:assert/strict');

// Merges the sorted stretches items[low..middle) and items[middle..high), writing back into items.
function mergeRange(items, buffer, low, middle, high) {
  for (let index = low; index < high; index += 1) {
    buffer[index] = items[index]; // a safe copy of the stretch, at the same positions
  }
  let leftIndex = low;
  let rightIndex = middle;
  let writeIndex = low;
  while (leftIndex < middle && rightIndex < high) {
    if (buffer[leftIndex] <= buffer[rightIndex]) { // left on ties: stable
      items[writeIndex] = buffer[leftIndex];
      leftIndex += 1;
    } else {
      items[writeIndex] = buffer[rightIndex];
      rightIndex += 1;
    }
    writeIndex += 1;
  }
  while (leftIndex < middle) {
    items[writeIndex] = buffer[leftIndex];
    leftIndex += 1;
    writeIndex += 1;
  }
  // Leftover right items are already in their final places in items, so no loop is needed.
}

function sortRange(items, buffer, low, high) {
  if (high - low <= 1) {
    return; // zero or one item is sorted
  }
  const middle = low + Math.floor((high - low) / 2);
  sortRange(items, buffer, low, middle);
  sortRange(items, buffer, middle, high);
  mergeRange(items, buffer, low, middle, high);
}

function mergeSortWithBuffer(items) {
  const buffer = items.slice(); // the only extra array, made once
  sortRange(items, buffer, 0, items.length);
  return items;
}

function mergeSortPlain(items) { // slice-based version, only used to check the result
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSortPlain(items.slice(0, middle));
  const right = mergeSortPlain(items.slice(middle));
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length || rightIndex < right.length) {
    if (rightIndex >= right.length || (leftIndex < left.length && left[leftIndex] <= right[rightIndex])) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  return merged;
}

const data = [5, 2, 4, 1];
const returned = mergeSortWithBuffer(data);
assert.equal(returned, data); // the very same array object
assert.deepEqual(data, [1, 2, 4, 5]);
assert.deepEqual(mergeSortWithBuffer([]), []);
assert.deepEqual(mergeSortWithBuffer([7]), [7]);
assert.deepEqual(mergeSortWithBuffer([3, 3, 1, 3, 2]), [1, 2, 3, 3, 3]);
let seed = 11; // additional test: 1000 repeatable numbers against the slice-based version
const numbers = [];
for (let count = 0; count < 1000; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  numbers.push(Math.floor(seed / 65536) % 500);
}
const expected = mergeSortPlain(numbers);
assert.deepEqual(mergeSortWithBuffer(numbers), expected);
console.log('Solution 48: all tests passed');
```

**Approach:** One buffer, allocated once, replaces the new arrays of the `slice` version. A merge needs a copy of its stretch, because writing into `items` would overwrite items that are still waiting. The copy lives in the buffer at the **same indexes**, so no index arithmetic is needed. The merge reads from the buffer and writes into `items`, starting at `low`. Ranges are half-open: `low` is included and `high` is not, so the length is `high - low` and the two halves share no item.

**Dry run:** `[5, 2, 4, 1]`.

| Call | Stretch | Action | `items` after |
|---|---|---|---|
| `sortRange(0, 4)` | whole | `middle = 2`, sort `[0,2)` then `[2,4)` | |
| `sortRange(0, 2)` | `5, 2` | cut into `[0,1)`, `[1,2)`; merge: 2 before 5 | `[2, 5, 4, 1]` |
| `sortRange(2, 4)` | `4, 1` | merge: 1 before 4 | `[2, 5, 1, 4]` |
| `mergeRange(0, 2, 4)` | buffer `2 5 1 4` | 1, 2, 4 taken in turn; 5 copied as the left leftover | `[1, 2, 4, 5]` |

**Time complexity:** O(n log n), where `n` is the number of items.

**Space complexity:** O(n) auxiliary for the one buffer, plus O(log n) call stack. The total number of items allocated drops from O(n log n) (all the slices) to O(n).

**Edge cases:** An empty array returns itself. Equal items keep their order. The caller's array is changed, as the problem says.

**Additional test:** 1000 repeatable numbers give the same result as the slice-based sort (asserted above).

### Solution 49: Sort a Linked List by Merging

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function mergeLists(first, second) {
  const start = new ListNode(0); // a stand-in node so the first attach needs no special case
  let tail = start;
  while (first !== null && second !== null) {
    if (first.value <= second.value) { // a tie takes the first list: stable
      tail.next = first;
      first = first.next;
    } else {
      tail.next = second;
      second = second.next;
    }
    tail = tail.next;
  }
  tail.next = first !== null ? first : second; // attach whatever is left, in one step
  return start.next;
}

function sortList(head) {
  if (head === null || head.next === null) {
    return head; // zero or one node is sorted
  }
  let slow = head;
  let fast = head.next;
  while (fast !== null && fast.next !== null) {
    slow = slow.next; // one step
    fast = fast.next.next; // two steps
  }
  const secondHalf = slow.next; // slow is the last node of the first half
  slow.next = null; // cut the list in two
  return mergeLists(sortList(head), sortList(secondHalf));
}

function fromArray(values) {
  let head = null;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

assert.deepEqual(toArray(sortList(fromArray([4, 2, 1, 3]))), [1, 2, 3, 4]);
assert.equal(sortList(null), null);
assert.deepEqual(toArray(sortList(fromArray([9]))), [9]);
assert.deepEqual(toArray(sortList(fromArray([2, 1]))), [1, 2]);
assert.deepEqual(toArray(sortList(fromArray([5, 1, 4, 2, 3]))), [1, 2, 3, 4, 5]);
const nodeA = new ListNode(3); // additional test: the same node objects, and ties in input order
const nodeB = new ListNode(1);
const nodeC = new ListNode(3);
nodeA.next = nodeB;
nodeB.next = nodeC;
const sorted = sortList(nodeA);
assert.equal(sorted, nodeB);
assert.equal(sorted.next, nodeA); // the earlier 3 stays first
assert.equal(sorted.next.next, nodeC);
assert.equal(sorted.next.next.next, null);
console.log('Solution 49: all tests passed');
```

**Approach:** The array version cuts with `slice`; a linked list cannot be indexed, so the middle is found by walking: `fast` takes two steps for each step of `slow`, so when `fast` reaches the end, `slow` is at the end of the first half. Setting `slow.next = null` cuts the list. Both halves are sorted recursively. The merge relinks the existing nodes through a `tail` pointer, starting from a stand-in node, and attaches the rest of the unfinished list in one step. Nothing is copied: the result is made of the original nodes.

**Dry run:** `4 -> 2 -> 1 -> 3`.

| Step | List | What happens |
|---|---|---|
| cut | `4 -> 2 -> 1 -> 3` | `slow` stops at 2: halves `4 -> 2` and `1 -> 3` |
| sort first half | `4 -> 2` | cut into `4` and `2`; merge: 2 before 4 |
| sort second half | `1 -> 3` | cut into `1` and `3`; merge: `1 -> 3` |
| merge | `2 -> 4` and `1 -> 3` | 1 <= 2? no, take 1; 2 <= 3, take 2; 4 <= 3? no, take 3; attach 4 |
| result | | `1 -> 2 -> 3 -> 4` |

**Time complexity:** O(n log n), where `n` is the number of nodes: each level walks the list to find the middle and merges.

**Space complexity:** O(log n) auxiliary for the call stack; no arrays and no new data nodes.

**Edge cases:** `null` and a single node come back unchanged. For a two-node list `fast` starts on the second node, so `slow` stays on the first and each half gets one node.

**Additional test:** A list `3 -> 1 -> 3` is sorted by relinking its own node objects, with the earlier `3` still before the later one (asserted above).

### Solution 50: Merge Runs Like a Binary Counter

```js
const assert = require('node:assert/strict');

function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

class StreamSorter {
  constructor() {
    this.levels = []; // levels[i] is null or a sorted run of exactly 2^i numbers
  }

  add(value) {
    let carry = [value];
    let level = 0;
    while (level < this.levels.length && this.levels[level] !== null) {
      carry = merge(this.levels[level], carry); // the older run is on the left
      this.levels[level] = null;
      level += 1; // carry to the next level, like binary addition
    }
    if (level === this.levels.length) {
      this.levels.push(carry);
    } else {
      this.levels[level] = carry;
    }
  }

  runSizes() {
    const sizes = [];
    for (const run of this.levels) {
      if (run !== null) {
        sizes.push(run.length);
      }
    }
    return sizes;
  }

  toArray() {
    let result = [];
    for (const run of this.levels) { // low levels hold the newest numbers, so they go on the right
      if (run !== null) {
        result = merge(run, result);
      }
    }
    return result;
  }
}

const sorter = new StreamSorter();
assert.deepEqual(sorter.runSizes(), []);
assert.deepEqual(sorter.toArray(), []);
for (const value of [5, 3, 8, 1, 9]) {
  sorter.add(value);
}
assert.deepEqual(sorter.runSizes(), [1, 4]);
assert.deepEqual(sorter.toArray(), [1, 3, 5, 8, 9]);
assert.deepEqual(sorter.runSizes(), [1, 4]); // toArray leaves the runs alone

const stream = new StreamSorter(); // additional test: 40 repeatable numbers, checked after every arrival
const expected = []; // kept sorted by plain insertion
let seed = 17;
for (let count = 1; count <= 40; count += 1) {
  seed = (seed * 1664525 + 1013904223) % 4294967296;
  const value = Math.floor(seed / 65536) % 100;
  stream.add(value);
  let position = expected.length;
  expected.push(value);
  while (position > 0 && expected[position - 1] > value) {
    expected[position] = expected[position - 1];
    position -= 1;
  }
  expected[position] = value;
  const sizes = []; // the binary digits of count, smallest first
  for (let bit = 1; bit <= count; bit *= 2) {
    if (Math.floor(count / bit) % 2 === 1) {
      sizes.push(bit);
    }
  }
  assert.deepEqual(stream.runSizes(), sizes);
  assert.deepEqual(stream.toArray(), expected);
}
console.log('Solution 50: all tests passed');
```

**Approach:** Keep sorted runs whose sizes are powers of two, at most one per size. A new number is a run of size 1. If level 0 already holds a run, merge the two (making size 2) and try level 1, and so on: exactly the carries of adding 1 to a binary number. So after `n` arrivals the run sizes are the 1-bits of `n`. A full `add` can cost `O(n)` once, but on average each number is merged `O(log n)` times in total, and `toArray` merges the few runs from the smallest up, which costs `O(n)`.

**Dry run:** add `5, 3, 8, 1, 9`.

| Add | Carries | Levels after (level 0, 1, 2) | `runSizes()` |
|---|---|---|---|
| 5 | none | `[5]` | `[1]` |
| 3 | `[3]` meets `[5]`: merge to `[3,5]`, level 1 is free | empty, `[3,5]` | `[2]` |
| 8 | none | `[8]`, `[3,5]` | `[1, 2]` |
| 1 | meets `[8]`: `[1,8]`; meets `[3,5]`: `[1,3,5,8]` | empty, empty, `[1,3,5,8]` | `[4]` |
| 9 | none | `[9]`, empty, `[1,3,5,8]` | `[1, 4]` |

**Time complexity:** O(n log n) for `n` calls of `add` in total (O(log n) amortised per call, O(n) for the single most expensive call); `toArray` is O(n), where `n` is how many numbers have arrived.

**Space complexity:** O(n) for the runs.

**Edge cases:** Zero arrivals give `[]` for both methods. After `2^k` arrivals there is a single run. Calling `toArray` does not change the runs.

**Additional test:** After each of 40 arrivals, the run sizes equal the binary digits of the count and `toArray` equals a list kept sorted by insertion (asserted above).
