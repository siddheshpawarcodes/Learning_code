# Quicksort and Partitioning: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Merge Sort](../05-merge-sort/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Partition a range around a pivot with the Lomuto and the Hoare scheme, and say what each one returns and guarantees.
- Write recursive in-place quicksort with correct inclusive bounds and a base case that covers empty ranges.
- Count comparisons, swaps and recursion depth, and explain the O(n log n) average and the O(n²) worst case.
- Choose pivots (first, last, middle, median of three, seeded pseudo-random) and measure their effect on sorted, reversed and jumbled input.
- Handle duplicates with the three-way (Dutch national flag) partition.
- Find the kth smallest, a median and the `k` smallest or closest items with quickselect.
- Use a single partition for rearranging tasks such as evens first, and build larger tools such as an iterative quicksort and a small score board.

## The concept in brief

A **partition** rearranges a range of an array around a **pivot** so that smaller items come first and bigger items last. **Quicksort** partitions, then sorts the two sides recursively, in place and without a merge step. One partition of `m` items costs about `m` comparisons. Balanced splits give O(n log n) time. Lopsided splits (a sorted array with a first or last pivot, or equal items with the Lomuto loop) cost `n(n - 1) / 2` comparisons and a call stack `n - 1` deep. **Quickselect** keeps only the side that holds the wanted place and finds the kth smallest in average O(n). The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```js
// Range items[low..high] includes BOTH ends. Lomuto: the pivot is items[high].
function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;                       // next slot for an item smaller than the pivot
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];            // swap items[scan] and items[boundary]
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];            // put the pivot home
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}
```

| Scheme | Pivot | Returns | Recursion |
|---|---|---|---|
| Lomuto | `items[high]` (swap another choice there first) | the pivot's final index `p` | `low..p-1` and `p+1..high` |
| Hoare | the middle value | a split index `right` (the pivot is not home) | `low..right` and `right+1..high` |
| Three-way | a value | `lessEnd` and `greaterStart`; the equal band is home | `low..lessEnd-1` and `greaterStart+1..high` |

- **Base case:** `if (low >= high) return;` covers empty and one-item ranges.
- **Comparison counting:** one comparison per test of an item against the pivot, counted right before the test. A Lomuto partition of `m` items makes `m - 1`. A swap is counted only when it exchanges two different slots, unless a problem says otherwise.
- **Never call the built-in sorting method.** Compare results with `assert.deepEqual` against a literal array, or with a helper that counts values.
- **Quicksort and quickselect change the array they are given.** Copy first (`[...items]`) when the original must survive.
- **Keep arrays small in tests** (at most about 1,000 items): a worst case nests as many calls as there are items.
- Tests: `assert.equal` for numbers, strings and booleans, `assert.deepEqual` for arrays and objects.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: Bring the Small Items Forward

**Restate the task.** A shop wants every price below a limit at the front of its list. Write `bringSmallForward(items, limit)`. It rearranges the array **in place** so that all items smaller than `limit` come first, and returns how many there are. The order inside each group does not matter.

**Inputs and output.** `items`: an array of numbers (maybe empty). `limit`: a number. Result: the count of items smaller than `limit`.

**Solve it by hand first.** Take `[7, 2, 9, 4, 3, 8, 5]` and `limit = 5`. Keep a `boundary`: the slot where the next small item belongs. Scan from the left. The 7 is not small. The 2 is small, so swap it with the slot at the boundary (the 7), and the boundary moves to 1. Continue: 4 and 3 are small too. The final count is 3 and the front reads `2 4 3`.

**Plan in pseudocode.**

```text
boundary = 0
for each scan from the front:
    if items[scan] < limit: swap items[scan] with items[boundary]; boundary = boundary + 1
return boundary
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function bringSmallForward(items, limit) {
  let boundary = 0;
  for (let scan = 0; scan < items.length; scan++) {
    if (items[scan] < limit) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  return boundary;
}

const prices = [7, 2, 9, 4, 3, 8, 5];
assert.equal(bringSmallForward(prices, 5), 3);
assert.deepEqual(prices, [2, 4, 3, 7, 9, 8, 5]);
assert.equal(bringSmallForward([], 5), 0);
assert.equal(bringSmallForward([9, 8], 5), 0);
console.log('bringSmallForward works');
```

```output
bringSmallForward works
```

**Trace of the first call.**

| `scan` | `items[scan]` | Small? | `boundary` afterwards | Array afterwards |
|---|---|---|---|---|
| 0 | 7 | no | 0 | 7 2 9 4 3 8 5 |
| 1 | 2 | yes | 1 | 2 7 9 4 3 8 5 |
| 2 | 9 | no | 1 | 2 7 9 4 3 8 5 |
| 3 | 4 | yes | 2 | 2 4 9 7 3 8 5 |
| 4 | 3 | yes | 3 | 2 4 3 7 9 8 5 |
| 5 | 8 | no | 3 | 2 4 3 7 9 8 5 |
| 6 | 5 | no (not below 5) | 3 | 2 4 3 7 9 8 5 |

**Why this shape?** Everything before `boundary` is known to be small, and everything between `boundary` and `scan` is known to be big, so a swap always exchanges a small item with the first big one. This is the loop inside the Lomuto partition, with a limit instead of a pivot.

### Worked Example 2: Sort in Place by Partitioning

**Restate the task.** Write `quickSort(items, low, high)`, which sorts `items[low..high]` in place with the Lomuto partition, and returns the array. A caller may pass only the array: the whole array is then sorted.

**Inputs and output.** `items`: an array of numbers. `low`, `high`: the first and last index of the range, both included (defaults: the whole array). Result: the same array, sorted.

**Solve it by hand first.** Sort `[5, 2, 9, 1, 7, 3]`. The pivot is 3 (the last item). Partitioning gives `2 1 3 5 7 9`: the 3 is home at index 2. Now sort `0..1` (pivot 1, giving `1 2`) and `3..5` (pivot 9, then pivot 7). Ranges with one item or none stop the recursion.

**Plan in pseudocode.**

```text
quickSort(items, low, high):
    if low >= high: return items
    p = lomutoPartition(items, low, high)
    quickSort(items, low, p - 1)
    quickSort(items, p + 1, high)
    return items
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

function quickSort(items, low = 0, high = items.length - 1) {
  if (low >= high) {
    return items;
  }
  const pivotIndex = lomutoPartition(items, low, high);
  quickSort(items, low, pivotIndex - 1);
  quickSort(items, pivotIndex + 1, high);
  return items;
}

assert.deepEqual(quickSort([5, 2, 9, 1, 7, 3]), [1, 2, 3, 5, 7, 9]);
assert.deepEqual(quickSort([]), []);
assert.deepEqual(quickSort([4]), [4]);
assert.deepEqual(quickSort([2, 2, 1, 2]), [1, 2, 2, 2]);
console.log('quickSort works');
```

```output
quickSort works
```

**Trace of the first call.**

| Range | Pivot | Pivot ends at | Array afterwards |
|---|---|---|---|
| 0..5 | 3 | 2 | 2 1 3 5 7 9 |
| 0..1 | 1 | 0 | 1 2 3 5 7 9 |
| 0..-1 and 1..1 | none | | unchanged |
| 3..5 | 9 | 5 | 1 2 3 5 7 9 |
| 3..4 | 7 | 4 | 1 2 3 5 7 9 |
| 3..3, 5..4 and 6..5 | none | | unchanged |

**Why this shape?** The default parameters let a caller write `quickSort(items)`. The base case is `>=`, because ranges such as `0..-1` and `6..5` are empty. The recursive calls leave the pivot index out, so each call gets a smaller range, and when both sides are sorted the array is sorted.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C.3 to C.9 and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples, then work an example **by hand** on paper: where does the boundary or the pointer move, and what does the array look like after each swap?
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check per example, including an empty array and an array of equal items.
   - Run `node problem-01.js` and read any error from the top. A `RangeError: Maximum call stack size exceeded` means a recursive call did not get a smaller range.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table and its complexity lines.
4. **Tick the Practice status boxes** as you go.
5. **Counting convention.** A comparison is one test of an item against the pivot. Swaps are counted only when they exchange two different slots, unless a problem says otherwise.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Sizes of the Two Sides | Beginner | counting items in inclusive ranges, including empty ones |
| 2 | Is the Pivot Home | Beginner | checking what a partition promises |
| 3 | Lomuto Partition | Beginner | the Lomuto loop on a whole array |
| 4 | Where Will the Pivot Land | Beginner | predicting the pivot's index without partitioning |
| 5 | Partition a Range | Beginner | partitioning `items[low..high]` and nothing else |
| 6 | Sort a Stretch | Beginner | recursion with inclusive bounds on part of an array |
| 7 | Largest First | Beginner | reversing the test to sort descending |
| 8 | Pivot at Any Index | Beginner | swapping a chosen pivot to the end first |
| 9 | Median of Three Values | Beginner | the middle of three values using only comparisons |
| 10 | Evens First, Boundary Style | Beginner | the boundary loop with a rule instead of a pivot |
| 11 | Count the Comparisons | Beginner | counting the work of one partition |
| 12 | Fix the Missing Final Swap | Beginner | repairing a partition that leaves the pivot behind |
| 13 | Fix the Endless Recursion | Beginner | repairing recursive bounds that never shrink |
| 14 | Trace the Partition | Beginner | recording the array after every swap |
| 15 | Count the Partition Calls | Beginner | reading the recursion tree of a run |
| 16 | Fewer Swaps for Negatives First | Beginner | two partition styles compared by swap count |
| 17 | Quicksort by Key | Beginner | sorting words or records by a key function |
| 18 | Log the Calls | Beginner | predicting the order of recursive calls |
| 19 | Verify a Sort Result | Beginner | testing a sort without a trusted sort |
| 20 | Most Balanced Pivot | Beginner | choosing the pivot that splits most evenly |
| 21 | Hoare Partition | Basic | two pointers walking inward, split index |
| 22 | Partition Scrambles Ties | Basic | seeing that a partition is not stable |
| 23 | Stable Partition with Extra Space | Basic | keeping order by paying with a second array |
| 24 | Count Every Comparison | Basic | counting comparisons over a whole quicksort |
| 25 | Worst Case on Sorted Input | Basic | the n(n - 1) / 2 worst case, measured |
| 26 | Equal Items Make Lopsided Splits | Basic | `<` versus `<=` in the Lomuto test on duplicates |
| 27 | Middle Pivot Rescues Sorted Input | Basic | a middle pivot on ordered data |
| 28 | Median-of-Three Pivot | Basic | choosing among first, middle and last |
| 29 | Which Items Are Already Home | Basic | prefix maximum and suffix minimum to find fixed items |
| 30 | Quickselect Kth Smallest | Basic | recursion on one side only |
| 31 | Hoare Quicksort | Intermediate | recursing on `low..split` and `split+1..high` |
| 32 | Fix the Hoare Recursion | Intermediate | repairing a Hoare sort that never ends |
| 33 | Lomuto Versus Hoare Swaps | Intermediate | measuring two schemes on the same data |
| 34 | Dutch National Flag Partition | Intermediate | three bands around a pivot value |
| 35 | Three-Way Quicksort | Intermediate | removing the duplicates problem |
| 36 | Random Pivot Quicksort | Intermediate | a seeded pivot choice inside a sort |
| 37 | Median of Any Length | Intermediate | quickselect for one or two middle places |
| 38 | Quickselect Without Recursion | Intermediate | narrowing a range with a loop |
| 39 | Smallest k in Any Order | Intermediate | stopping a partition at exactly k |
| 40 | Split Into Three Bands | Intermediate | two partition passes on one array |
| 41 | Partial Quicksort | Medium | sorting only the first k places |
| 42 | Smaller Side First | Medium | bounding the call stack by recursing on the smaller side |
| 43 | Quicksort Without Recursion | Medium | an explicit stack of ranges |
| 44 | Small Range Cutoff | Medium | switching to insertion sort for tiny ranges |
| 45 | Comparisons From a Recurrence | Medium | balanced, worst and average cost from a recurrence |
| 46 | Worst Order Among All Orders | Medium | exhaustive search of small inputs |
| 47 | Quickselect by Distance | Medium | quickselect with a computed key and a tie rule |
| 48 | Instrumented Sorter | Medium | a class that runs and measures every pivot rule |
| 49 | Three-Way Quickselect | Medium | duplicates and selection together |
| 50 | Score Board Analytics | Medium | a small class built from several partitions |

## Problems

### Problem 01: Sizes of the Two Sides

- **Difficulty:** Beginner
- **Concepts:** inclusive ranges, counting `high - low + 1`, empty ranges
- **Problem description:** A range `items[low..high]` includes both ends, so it holds `high - low + 1` items, and when `high` is smaller than `low` it is empty. After a Lomuto partition puts the pivot home at index `p`, quicksort continues on `low..p-1` and on `p+1..high`. Write `sideSizes(low, high, p)`, which returns how many items each of those two sides holds. No array is needed: the three numbers are enough, and they show why both sides are smaller than the range they came from.
- **Input:** `low`, `high` and `p`, whole numbers with `low <= p <= high`.
- **Output:** An object `{ left, right }`: the number of items in `low..p-1` and in `p+1..high`.
- **Constraints:** `0 <= low <= high <= 1000`. A side may hold 0 items.
- **Example:**

  ```text
  Input:  sideSizes(0, 8, 3)
  Output: { left: 3, right: 5 }
  Input:  sideSizes(4, 4, 4)
  Output: { left: 0, right: 0 }
  ```

- **Explanation:** In `0..8` with the pivot at 3, the left side is `0..2` (3 items) and the right side is `4..8` (5 items). The one-item range `4..4` has nothing on either side: its left side `4..3` ends before it starts, so it is empty. This is why a base case must accept `low > high`.
- **Hints:**
  - **Hint 1:** Count the slots of `2..5` on your fingers: 2, 3, 4, 5. How does that relate to `5 - 2`?
  - **Hint 2:** The number of slots from `first` to `last`, both included, is `last - first + 1`. Apply it to each side.
  - **Hint 3:** left side runs from low to p - 1, right side from p + 1 to high; count each as last - first + 1 and simplify. Neither count can be negative, because low <= p <= high.
- **Starter code:**

  ```js
  function sideSizes(low, high, p) {
    // TODO: return { left, right }, the item counts of low..p-1 and p+1..high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Is the Pivot Home

- **Difficulty:** Beginner
- **Concepts:** what a partition promises, left and right scans, early return
- **Problem description:** After a partition, the pivot is **home**: nothing to its left is bigger and nothing to its right is smaller, so it sits where it would be in the sorted array. Write `isPivotHome(items, index)`, which checks this for the item at `index`. Items equal to the pivot may be on either side.
- **Input:** `items`, an array of numbers; `index`, a valid index.
- **Output:** `true` when every item left of `index` is at most `items[index]` and every item right of it is at least `items[index]`; otherwise `false`.
- **Constraints:** `1 <= items.length <= 1000`, `0 <= index < items.length`. Do not change the array.
- **Example:**

  ```text
  Input:  isPivotHome([2, 4, 3, 5, 9, 8, 7], 3)
  Output: true
  Input:  isPivotHome([2, 4, 3, 5, 9, 8, 7], 2)
  Output: false
  ```

- **Explanation:** Around the 5 (index 3) the left side `2 4 3` has nothing bigger than 5 and the right side `9 8 7` has nothing smaller. Around the 3 (index 2) the 4 on the left is bigger than 3, so it is not home.
- **Hints:**
  - **Hint 1:** Two separate checks: one for the left side, one for the right side.
  - **Hint 2:** Store `items[index]` in a variable. One loop covers the indexes before `index`, another the indexes after it.
  - **Hint 3:** pivot = items[index]; for each slot left of index: if it is greater than pivot, return false; for each slot right of index: if it is smaller than pivot, return false; after both loops return true.
- **Starter code:**

  ```js
  function isPivotHome(items, index) {
    // TODO: return true when nothing on the left is bigger and nothing on the right is smaller
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Lomuto Partition

- **Difficulty:** Beginner
- **Concepts:** Lomuto partition, boundary, pivot is the last item, returning the pivot's index
- **Problem description:** Write `partitionLast(items)`, which rearranges the whole array **in place** around its last item (the pivot) with the Lomuto scheme. Afterwards the items smaller than the pivot come first, then the pivot, then the others. Return the pivot's new index. Use a `boundary` that marks where the next smaller item belongs, and put the pivot home with one last swap.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** The final index of the pivot. The array is changed in place.
- **Constraints:** `1 <= items.length <= 1000`. Compare with strict `<`. The order inside each side is whatever the algorithm produces.
- **Example:**

  ```text
  Input:  items = [8, 3, 6, 1, 9, 2, 5];  partitionLast(items)
  Output: 3, and items is now [3, 1, 2, 5, 9, 6, 8]
  Input:  items = [3, 2, 1];  partitionLast(items)
  Output: 0, and items is now [1, 2, 3]
  ```

- **Explanation:** The pivot is 5. The smaller items 3, 1 and 2 are swapped to the front in the order they are met. The final swap exchanges the pivot with the item at the boundary (index 3, the 8), so the pivot sits at index 3. In `[3, 2, 1]` nothing is smaller than 1, so the boundary stays at 0 and the pivot swaps with the 3.
- **Hints:**
  - **Hint 1:** Keep one variable for "where the next small item goes" and one for the item you are looking at.
  - **Hint 2:** The scan stops one slot before the pivot. When it finds a smaller item, swap it with the boundary slot and move the boundary one step right.
  - **Hint 3:** pivot = last item; boundary = 0; for scan from 0 to length - 2: if items[scan] < pivot, swap items[scan] with items[boundary] and add 1 to boundary; after the loop swap items[boundary] with the last slot; return boundary.
- **Starter code:**

  ```js
  function partitionLast(items) {
    // TODO: Lomuto partition around the last item; return the pivot's final index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Where Will the Pivot Land

- **Difficulty:** Beginner
- **Concepts:** predicting a partition by counting, strict comparison, duplicates
- **Problem description:** You can tell where a pivot will end up without partitioning at all: it lands after every item that is strictly smaller than it. Write `landingIndex(items, pivotIndex)`, which returns that index for the item at `pivotIndex` by counting. The array must stay unchanged. Items equal to the pivot do not count, because the Lomuto partition sends them to the right of the pivot's spot.
- **Input:** `items`, an array of numbers; `pivotIndex`, a valid index.
- **Output:** The number of items strictly smaller than `items[pivotIndex]`.
- **Constraints:** `1 <= items.length <= 1000`. Do not change the array.
- **Example:**

  ```text
  Input:  landingIndex([7, 2, 9, 4, 3, 8, 5], 6)
  Output: 3
  Input:  landingIndex([4, 4, 4], 0)
  Output: 0
  ```

- **Explanation:** The items smaller than 5 are 2, 4 and 3: three of them, so the 5 lands at index 3. In `[4, 4, 4]` no item is strictly smaller than 4, so the pivot lands at index 0.
- **Hints:**
  - **Hint 1:** The pivot has to stand after all the smaller items, and nothing else matters.
  - **Hint 2:** One loop, one counter.
  - **Hint 3:** pivot = items[pivotIndex]; count = 0; for every item: if it is less than pivot, add 1 to count; return count.
- **Starter code:**

  ```js
  function landingIndex(items, pivotIndex) {
    // TODO: count the items strictly smaller than items[pivotIndex]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Partition a Range

- **Difficulty:** Beginner
- **Concepts:** inclusive range `low..high`, partitioning part of an array, leaving the rest untouched
- **Problem description:** Quicksort partitions smaller and smaller stretches of one array. Write `partitionRange(items, low, high)`, which does the Lomuto partition of `items[low..high]` (both ends included) around `items[high]`, and returns the pivot's final index in the **whole** array. Items outside the range must not move.
- **Input:** `items`, an array of numbers; `low` and `high`, indexes with `0 <= low <= high < items.length`.
- **Output:** The pivot's final index (between `low` and `high`). The array is changed in place, inside the range only.
- **Constraints:** `1 <= items.length <= 1000`. Strict `<` for the comparison.
- **Example:**

  ```text
  Input:  items = [9, 9, 4, 7, 2, 5, 9];  partitionRange(items, 2, 5)
  Output: 4, and items is now [9, 9, 4, 2, 5, 7, 9]
  Input:  items = [6, 1, 8];  partitionRange(items, 1, 1)
  Output: 1, and items is unchanged
  ```

- **Explanation:** The range is `4 7 2 5` and the pivot is 5. The smaller items 4 and 2 move to the front of the range, and the pivot lands at index 4. The two 9s before the range and the 9 after it never move. A range of one item is already partitioned.
- **Hints:**
  - **Hint 1:** The same loop as for a whole array, but start and stop at `low` and `high` instead of `0` and `length - 1`.
  - **Hint 2:** `boundary` starts at `low`, the scan runs from `low` to `high - 1`, and the pivot is `items[high]`.
  - **Hint 3:** pivot = items[high]; boundary = low; for scan from low to high - 1: if items[scan] < pivot, swap it with items[boundary] and add 1 to boundary; swap items[boundary] with items[high]; return boundary.
- **Starter code:**

  ```js
  function partitionRange(items, low, high) {
    // TODO: Lomuto partition of items[low..high] around items[high]; return the pivot's index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Sort a Stretch

- **Difficulty:** Beginner
- **Concepts:** recursion on `low..high`, inclusive bounds, base case for empty ranges
- **Problem description:** Quicksort only ever works on a stretch of the array. Write `quickSortStretch(items, from, to)`, which sorts the items at indexes `from` to `to` (both included) **in place** and returns the array. Items outside the stretch must not move. Use a Lomuto partition (write it as a helper) and recurse on the two sides of the pivot. A stretch with `from > to` is empty and needs no work.
- **Input:** `items`, an array of numbers; `from` and `to`, indexes (`to` may be smaller than `from`).
- **Output:** The same array, with only `items[from..to]` sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`; when `from <= to`, `0 <= from` and `to < items.length`.
- **Example:**

  ```text
  Input:  quickSortStretch([9, 8, 5, 3, 7, 2, 1], 2, 5)
  Output: [9, 8, 2, 3, 5, 7, 1]
  Input:  quickSortStretch([3, 1, 2], 1, 0)
  Output: [3, 1, 2]
  ```

- **Explanation:** The stretch is `5 3 7 2`. Sorted it reads `2 3 5 7`, and the 9, 8 and the final 1 stay where they were. In the second call `from` is bigger than `to`, so the stretch is empty.
- **Hints:**
  - **Hint 1:** Whatever size the stretch is, the recursion needs the same two things: a base case and a partition.
  - **Hint 2:** Stop when `from >= to`. Otherwise partition `from..to`, then recurse on `from..pivotIndex - 1` and `pivotIndex + 1..to`.
  - **Hint 3:** quickSortStretch(items, from, to): if from >= to return items; p = partition of items[from..to] around items[to]; quickSortStretch(items, from, p - 1); quickSortStretch(items, p + 1, to); return items.
- **Starter code:**

  ```js
  function quickSortStretch(items, from, to) {
    // TODO: sort items[from..to] in place with a Lomuto partition and two recursive calls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Largest First

- **Difficulty:** Beginner
- **Concepts:** reversing the partition test, descending order, recursion
- **Problem description:** A leaderboard shows the biggest score first. Write `quickSortDescending(items)`, which sorts the whole array in place from the biggest item to the smallest, using quicksort with a Lomuto partition, and returns the array. Only one comparison in your partition has to change compared with the ascending version.
- **Input:** `items`, an array of numbers (possibly empty, possibly with repeats and negative numbers).
- **Output:** The same array, sorted descending.
- **Constraints:** `0 <= items.length <= 1000`. No built-in sorting method.
- **Example:**

  ```text
  Input:  quickSortDescending([4, 9, 1, 7, 7, 3])
  Output: [9, 7, 7, 4, 3, 1]
  Input:  quickSortDescending([])
  Output: []
  ```

- **Explanation:** In a descending sort, "belongs on the left of the pivot" means "is bigger than the pivot". The partition moves items bigger than the pivot to the front, puts the pivot after them, and the recursion handles each side.
- **Hints:**
  - **Hint 1:** In the ascending partition the small zone holds items smaller than the pivot. What should the front zone hold now?
  - **Hint 2:** Change `items[scan] < pivot` to `items[scan] > pivot`. Everything else, including the base case, stays.
  - **Hint 3:** partition: pivot = items[high]; for scan from low to high - 1: if items[scan] is greater than pivot, swap it to the boundary and move the boundary; finally swap the pivot to the boundary. Recurse on both sides as usual.
- **Starter code:**

  ```js
  function quickSortDescending(items) {
    // TODO: quicksort in place, biggest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Pivot at Any Index

- **Difficulty:** Beginner
- **Concepts:** choosing a pivot, swapping it to the end, reusing the Lomuto loop
- **Problem description:** The Lomuto loop expects the pivot at the end of the range. To use another item as the pivot, swap it to the end first. Write `partitionAt(items, low, high, pivotIndex)`, which partitions `items[low..high]` around the item at `pivotIndex` (a value inside the range) and returns that pivot's final index.
- **Input:** `items`, an array of numbers; `low <= high`; `pivotIndex`, an index with `low <= pivotIndex <= high`.
- **Output:** The pivot's final index. The array is changed in place, inside the range only.
- **Constraints:** `1 <= items.length <= 1000`. Strict `<` for the comparison.
- **Example:**

  ```text
  Input:  items = [4, 9, 2, 7, 5, 1, 6];  partitionAt(items, 0, 6, 3)
  Output: 5, and items is now [4, 2, 6, 5, 1, 7, 9]
  Input:  items = [1, 2, 3, 4, 5];  partitionAt(items, 0, 4, 2)
  Output: 2, and items is unchanged
  ```

- **Explanation:** The chosen pivot is the 7. Swapped to the end, the array reads `4 9 2 6 5 1 7`. Five items are smaller than 7, so after the partition it sits at index 5. In the second call the pivot 3 has two smaller items, so it lands at index 2, where it already was.
- **Hints:**
  - **Hint 1:** You already have a partition that works when the pivot is last.
  - **Hint 2:** First exchange the slots `pivotIndex` and `high`. Then run the loop from problem 05.
  - **Hint 3:** swap items[pivotIndex] with items[high]; pivot = items[high]; boundary = low; scan from low to high - 1, moving each smaller item to the boundary; swap items[boundary] with items[high]; return boundary.
- **Starter code:**

  ```js
  function partitionAt(items, low, high, pivotIndex) {
    // TODO: move the chosen pivot to items[high], then run the Lomuto partition; return its final index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Median of Three Values

- **Difficulty:** Beginner
- **Concepts:** median, comparisons with `&&` and `||`, pivot choice
- **Problem description:** The **median** of three numbers is the one in the middle when they are ordered. Choosing it as the pivot avoids the worst splits, which is why quicksort implementations use "median of three". Write `medianOfThree(a, b, c)`, which returns the middle value using comparisons only. Do not put the numbers in an array and do not sort.
- **Input:** `a`, `b`, `c`, three numbers (two or three of them may be equal).
- **Output:** The value that is neither the smallest nor the biggest. When values repeat, return that value.
- **Constraints:** Any finite numbers.
- **Example:**

  ```text
  Input:  medianOfThree(3, 9, 5)
  Output: 5
  Input:  medianOfThree(2, 2, 7)
  Output: 2
  ```

- **Explanation:** Ordered, the first call reads 3, 5, 9, so the median is 5. In the second call the values are 2, 2, 7, so the middle one is 2.
- **Hints:**
  - **Hint 1:** The median is the value that lies between the other two.
  - **Hint 2:** `b` is the median when `a <= b <= c` or `c <= b <= a`. Check the same for `a`.
  - **Hint 3:** if b is between a and c (in either direction) return b; otherwise if a is between b and c return a; otherwise return c.
- **Starter code:**

  ```js
  function medianOfThree(a, b, c) {
    // TODO: return the middle value of a, b and c without sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Evens First, Boundary Style

- **Difficulty:** Beginner
- **Concepts:** partition by a rule, boundary loop, `%`, in-place rearranging
- **Problem description:** Partitioning does not need a pivot. Write `evensFirst(numbers)`, which rearranges the array **in place** so that all even numbers come before all odd numbers, and returns how many even numbers there are. Use the one-direction boundary method from the lesson: a `boundary` marks where the next even number belongs, and a scan swaps each even number it finds into that slot. The order inside each group may be anything.
- **Input:** `numbers`, an array of whole numbers (possibly empty, possibly negative).
- **Output:** The count of even numbers. The array is rearranged.
- **Constraints:** `0 <= numbers.length <= 1000`. `0` is even. A number `n` is even when `n % 2 === 0`, which also holds for negative evens such as `-4`.
- **Example:**

  ```text
  Input:  numbers = [3, 8, 5, 6, 1, 4];  evensFirst(numbers)
  Output: 3, and numbers is now [8, 6, 4, 3, 1, 5]
  Input:  numbers = [7, 9];  evensFirst(numbers)
  Output: 0, and numbers is unchanged
  ```

- **Explanation:** The even numbers 8, 6 and 4 are swapped to the front in the order they are met, pushing 3, 5 and 1 towards the back. With no even numbers, the boundary never moves.
- **Hints:**
  - **Hint 1:** This is the loop of the worked example "Bring the Small Items Forward", with a different test.
  - **Hint 2:** The test is `numbers[scan] % 2 === 0`. Swap with `numbers[boundary]`, then add one to `boundary`.
  - **Hint 3:** boundary = 0; for each scan from the front: if numbers[scan] is even, swap numbers[scan] with numbers[boundary] and add 1 to boundary; return boundary.
- **Starter code:**

  ```js
  function evensFirst(numbers) {
    // TODO: move even numbers to the front with a boundary; return how many there are
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Count the Comparisons

- **Difficulty:** Beginner
- **Concepts:** counting comparisons and swaps, cost of one partition
- **Problem description:** Write `partitionCounted(items)`, which runs the Lomuto partition around the last item (as in problem 03) and reports what it cost. Return an object with the pivot's final index, the number of **comparisons** (one for each item tested against the pivot) and the number of **swaps** (count a swap only when it exchanges two different slots). The comparison count never depends on the data, but the swap count does.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** An object `{ pivotIndex, comparisons, swaps }`. The array is partitioned in place.
- **Constraints:** `1 <= items.length <= 1000`. Strict `<` for the comparison.
- **Example:**

  ```text
  Input:  partitionCounted([8, 3, 6, 1, 9, 2, 5])
  Output: { pivotIndex: 3, comparisons: 6, swaps: 4 }
  Input:  partitionCounted([1, 2, 3, 4])
  Output: { pivotIndex: 3, comparisons: 3, swaps: 0 }
  ```

- **Explanation:** Seven items mean six comparisons, because the pivot is not compared with itself. In the first call the swaps are 3 with 8, 1 with 8, 2 with 6 and the final pivot swap: four. In the second call every small item is already at the boundary and the pivot is already home, so no swap exchanges two different slots.
- **Hints:**
  - **Hint 1:** Add to the comparison counter once for every pass of the loop, before the test.
  - **Hint 2:** A swap of a slot with itself changes nothing. Count a swap only when `scan !== boundary` (and, for the pivot, when `boundary !== high`).
  - **Hint 3:** comparisons = 0, swaps = 0; each scan: comparisons + 1; if the item is smaller: if scan differs from boundary, swap and swaps + 1; move boundary. After the loop: if boundary differs from the last index, swap and swaps + 1. Return the three numbers.
- **Starter code:**

  ```js
  function partitionCounted(items) {
    // TODO: partition around the last item and return { pivotIndex, comparisons, swaps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Missing Final Swap

- **Difficulty:** Beginner
- **Concepts:** pivot placement, debugging a partition
- **Problem description:** The function `partitionHome` below should partition the whole array around its last item and return the pivot's final index, like problem 03. It returns an index, but the pivot is not there: it is still sitting in the last slot. Find what is missing and fix it. The loop above the missing line is correct.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** The pivot's final index, with the pivot actually at that index and the array partitioned around it.
- **Constraints:** `1 <= items.length <= 1000`. Do not change the loop; add what is missing.
- **Example:**

  ```text
  Input:  items = [3, 1, 2];  partitionHome(items)
  Output: 1, and items is now [1, 2, 3]  (the broken version leaves [1, 3, 2])
  Input:  items = [5, 1, 4, 2, 3];  partitionHome(items)
  Output: 2, and items is now [1, 2, 3, 5, 4]
  ```

- **Explanation:** After the loop the small items `1` and `2` fill the front and the boundary is 1, but the 2 (the pivot) still sits in the last slot. The missing step is to swap the pivot with the item at the boundary, so `[1, 3, 2]` becomes `[1, 2, 3]`.
- **Hints:**
  - **Hint 1:** Where should the pivot be when the function returns?
  - **Hint 2:** The slot at `boundary` holds a bigger item, so the pivot and that item can exchange places.
  - **Hint 3:** after the loop, swap items[boundary] with items[high] (using a spare variable), then return boundary.
- **Starter code:**

  ```js
  function partitionHome(items) {
    const high = items.length - 1;
    const pivot = items[high];
    let boundary = 0;
    for (let scan = 0; scan < high; scan++) {
      if (items[scan] < pivot) {
        const spare = items[scan];
        items[scan] = items[boundary];
        items[boundary] = spare;
        boundary += 1;
      }
    }
    // TODO: the pivot is not home yet; fix this before the function returns
    return boundary;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Endless Recursion

- **Difficulty:** Beginner
- **Concepts:** recursive bounds, base case, `RangeError`, debugging recursion
- **Problem description:** The function `quickSortSafe` below should sort `items[low..high]` in place, but it crashes with `RangeError: Maximum call stack size exceeded` on many inputs. The helper `partitionForSafeSort` is correct. There are **two** bugs in `quickSortSafe`: one in the base case and one in a recursive call. Find and fix both.
- **Input:** `items`, an array of numbers; `low` and `high`, the first and last index of the range (an empty array is called with `0` and `-1`).
- **Output:** The same array, with `items[low..high]` sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. Do not change the helper.
- **Example:**

  ```text
  Input:  quickSortSafe([3, 1, 2], 0, 2)
  Output: [1, 2, 3]
  Input:  quickSortSafe([], 0, -1)
  Output: []
  ```

- **Explanation:** The base case must also stop on empty ranges (where `high` is smaller than `low`), because a pivot at either end of its range produces one. And the pivot is already home after the partition, so no recursive call may include it, otherwise a range can come back unchanged forever.
- **Hints:**
  - **Hint 1:** Ask of each recursive call: is its range strictly smaller than the range it came from?
  - **Hint 2:** An empty range has `low > high`. Which comparison catches it? And which index does the right-hand call start at?
  - **Hint 3:** the stop test is low >= high; the left call covers low to pivotIndex - 1; the right call must cover pivotIndex + 1 to high.
- **Starter code:**

  ```js
  function partitionForSafeSort(items, low, high) {
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (items[scan] < pivot) {
        const spare = items[scan];
        items[scan] = items[boundary];
        items[boundary] = spare;
        boundary += 1;
      }
    }
    const spare = items[boundary];
    items[boundary] = items[high];
    items[high] = spare;
    return boundary;
  }

  function quickSortSafe(items, low, high) {
    if (low === high) {
      return items;
    }
    const pivotIndex = partitionForSafeSort(items, low, high);
    quickSortSafe(items, low, pivotIndex - 1);
    quickSortSafe(items, pivotIndex, high);
    // TODO: fix the base case above and the second recursive call
    return items;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Trace the Partition

- **Difficulty:** Beginner
- **Concepts:** following a partition step by step, recording snapshots, strings from arrays
- **Problem description:** Write `partitionTrace(items)`, which partitions the whole array around its last item (Lomuto) and returns a list of snapshots. Record one snapshot, the array written as numbers separated by single spaces, right after every swap that exchanges **two different slots**, including the final swap that puts the pivot home. First work out the answer by hand, then write the code and compare.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** An array of strings, in the order the swaps happened. It is empty when no real swap happens. The input array is partitioned in place.
- **Constraints:** `1 <= items.length <= 1000`. Strict `<` for the comparison.
- **Example:**

  ```text
  Input:  partitionTrace([8, 3, 6, 1, 9, 2, 5])
  Output: ['3 8 6 1 9 2 5', '3 1 6 8 9 2 5', '3 1 2 8 9 6 5', '3 1 2 5 9 6 8']
  Input:  partitionTrace([1, 2, 3])
  Output: []
  ```

- **Explanation:** The first three snapshots come from moving 3, 1 and 2 into the small zone; the fourth is the pivot swap. In `[1, 2, 3]` each small item is already at the boundary and the pivot is already home, so nothing is recorded.
- **Hints:**
  - **Hint 1:** Keep a list of strings and push to it whenever you perform a real swap.
  - **Hint 2:** `items.join(' ')` makes the snapshot string. Skip swaps where the two indexes are equal.
  - **Hint 3:** trace = []; for each scan: if item < pivot: if scan differs from boundary, swap and push the snapshot; add 1 to boundary. After the loop, if boundary differs from the last index, swap and push the snapshot. Return trace.
- **Starter code:**

  ```js
  function partitionTrace(items) {
    // TODO: Lomuto partition around the last item; return the snapshot after each real swap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Count the Partition Calls

- **Difficulty:** Beginner
- **Concepts:** recursion tree, calls versus partitions, base case
- **Problem description:** Quicksort calls itself many times, but only calls on ranges with **two or more** items run a partition. Write `countPartitionCalls(items)`, which runs Lomuto quicksort (last item as pivot) on a **copy** of the array and returns how many partitions were run. Calls on empty or one-item ranges stop at the base case and are not counted. The input array must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of partitions.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countPartitionCalls([1, 2, 3, 4, 5])
  Output: 4
  Input:  countPartitionCalls([4, 6, 2, 7, 1, 3, 5])
  Output: 4
  ```

- **Explanation:** In the sorted array every pivot is the biggest of its range, so the ranges have 5, 4, 3 and 2 items: four partitions. For the seven-item array the ranges with two or more items are `0..6`, `0..3`, `0..1` and `5..6`; the others are single items or empty.
- **Hints:**
  - **Hint 1:** Add a counter next to the base case, so you can tell the two kinds of call apart.
  - **Hint 2:** Increase the counter right after the base-case check, because only calls that get past it partition.
  - **Hint 3:** copy = a copy of items; count = 0; sortRange(low, high): if low >= high return; count + 1; p = partition; sortRange(low, p - 1); sortRange(p + 1, high). Call sortRange on the whole copy and return count.
- **Starter code:**

  ```js
  function countPartitionCalls(items) {
    // TODO: run Lomuto quicksort on a copy and count the partitions that run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fewer Swaps for Negatives First

- **Difficulty:** Beginner
- **Concepts:** partition by a rule, boundary style versus two-ended style, counting swaps
- **Problem description:** A report must list all negative numbers before the others. There are two ways to partition: the **boundary style** (a scan moves each negative number to a growing front zone, as in problem 10) and the **two-ended style** (a `left` pointer from the front finds a non-negative number, a `right` pointer from the back finds a negative one, and the two are swapped). Write `negativesFirstSwapCounts(numbers)`, which runs both styles, each on its own copy, and returns the number of swaps each one made. Count only swaps of two different slots. Zero is not negative.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** An object `{ boundary, twoEnded }`. The input array must stay unchanged.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  negativesFirstSwapCounts([4, -1, 5, -2, 6, -3])
  Output: { boundary: 3, twoEnded: 2 }
  Input:  negativesFirstSwapCounts([5, -1, -2, -3, -4, 6])
  Output: { boundary: 4, twoEnded: 1 }
  ```

- **Explanation:** In the second array the boundary style swaps each of the four negative numbers with the front zone's next slot: four swaps. The two-ended style notices that only the 5 and the -4 are out of place: one swap, and the three middle negatives never move.
- **Hints:**
  - **Hint 1:** Write the boundary version first: it is the loop from problem 10 with a different test and a swap counter.
  - **Hint 2:** For the two-ended version use one loop `while (left < right)`: advance `left` over negatives, retreat `right` over non-negatives, otherwise swap and move both.
  - **Hint 3:** left = 0, right = last; while left < right: if numbers[left] is negative, left + 1; else if numbers[right] is not negative, right - 1; else swap them, count it, left + 1, right - 1.
- **Starter code:**

  ```js
  function negativesFirstSwapCounts(numbers) {
    // TODO: partition two copies, one per style, and return { boundary, twoEnded } swap counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Quicksort by Key

- **Difficulty:** Beginner
- **Concepts:** key function, sorting words and records, comparing keys instead of items
- **Problem description:** Real data is rarely a list of plain numbers. Write `quickSortByKey(items, getKey)`, which sorts `items` in place, ascending by the key that `getKey(item)` returns, and returns the array. A key is a number or a string, and keys are compared with `<`. Compute the pivot's key once per partition. The order of items with equal keys is not specified.
- **Input:** `items`, an array of any values; `getKey`, a function that takes one item and returns its key.
- **Output:** The same array, sorted ascending by key.
- **Constraints:** `0 <= items.length <= 1000`. No built-in sorting method.
- **Example:**

  ```text
  Input:  quickSortByKey(['pear', 'fig', 'banana', 'apple'], (word) => word.length)
  Output: ['fig', 'pear', 'apple', 'banana']
  Input:  quickSortByKey([{ name: 'Cy', age: 31 }, { name: 'Ana', age: 25 }], (person) => person.age)
  Output: [{ name: 'Ana', age: 25 }, { name: 'Cy', age: 31 }]
  ```

- **Explanation:** The word lengths are 4, 3, 6 and 5, and the items are ordered by those numbers while still being words. The people are ordered by `age`, whatever else a record contains.
- **Hints:**
  - **Hint 1:** Quicksort only needs the answer to "does this item belong before the pivot?".
  - **Hint 2:** Replace `items[scan] < pivot` by `getKey(items[scan]) < pivotKey`, where `pivotKey = getKey(items[high])`.
  - **Hint 3:** partition(low, high): pivotKey = getKey(items[high]); scan from low to high - 1; if getKey(items[scan]) < pivotKey, swap it to the boundary; finally swap the pivot to the boundary. Recurse on both sides.
- **Starter code:**

  ```js
  function quickSortByKey(items, getKey) {
    // TODO: quicksort in place, ascending by getKey(item)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Log the Calls

- **Difficulty:** Beginner
- **Concepts:** order of recursive calls, depth-first, reading a recursion tree
- **Problem description:** Quicksort finishes the whole left side of a pivot before it starts on the right side. Write `quickSortCallLog(items)`, which runs Lomuto quicksort (last item as pivot) on a **copy** of the array and returns a list of log lines, one for each call that runs a partition (ranges of two or more items), in the order the calls start. A line reads `sort <low>..<high> pivot <value>`, where `<value>` is the last item of that range when the call begins. Work the answer out by hand before you run your code.
- **Input:** `items`, an array of numbers (possibly empty). The input must not change.
- **Output:** An array of strings.
- **Constraints:** `0 <= items.length <= 200`.
- **Example:**

  ```text
  Input:  quickSortCallLog([2, 1])
  Output: ['sort 0..1 pivot 1']
  Input:  quickSortCallLog([9, 4, 7, 1, 8, 2, 6, 3, 5])
  Output: ['sort 0..8 pivot 5', 'sort 0..3 pivot 3', 'sort 0..1 pivot 2', 'sort 5..8 pivot 8', 'sort 5..6 pivot 6']
  ```

- **Explanation:** The first partition (pivot 5) finishes with the pivot at index 4. The left side `0..3` is handled completely, with its own left side `0..1`, before `5..8` starts. Calls on one-item or empty ranges are not logged.
- **Hints:**
  - **Hint 1:** Push the log line at the moment a call starts, before it makes its own recursive calls.
  - **Hint 2:** Read `copy[high]` before partitioning, because the partition moves the pivot.
  - **Hint 3:** sortRange(low, high): if low >= high return; push 'sort low..high pivot copy[high]'; p = partition; sortRange(low, p - 1); sortRange(p + 1, high).
- **Starter code:**

  ```js
  function quickSortCallLog(items) {
    // TODO: run Lomuto quicksort on a copy and return the log lines in call order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Verify a Sort Result

- **Difficulty:** Beginner
- **Concepts:** testing a sort, ordered check, same items with the same counts, `Map`
- **Problem description:** How do you test a sorting function when the built-in sort is off limits? Check two facts. The result must be in ascending order, and it must contain exactly the same items as the original (nothing lost, nothing invented, same repeat counts). Write `verifySortResult(original, result)` that returns `true` only when both facts hold. Do not sort either array.
- **Input:** `original` and `result`, arrays of numbers.
- **Output:** `true` or `false`. Neither array may be changed.
- **Constraints:** `0 <= original.length, result.length <= 1000`.
- **Example:**

  ```text
  Input:  verifySortResult([3, 1, 2], [1, 2, 3])
  Output: true
  Input:  verifySortResult([3, 1, 2], [1, 3, 2])
  Output: false
  Input:  verifySortResult([3, 1, 2], [1, 2, 2])
  Output: false
  ```

- **Explanation:** The second result has the right items but is out of order (3 before 2). The third is in order but contains 2 twice and lacks 3. Both fail. Two empty arrays pass, because both facts hold vacuously.
- **Hints:**
  - **Hint 1:** Two independent checks: neighbours in order, and same contents.
  - **Hint 2:** For the contents, count each value of `original` in a `Map`, then subtract while scanning `result`; a missing value or a count below zero means the arrays differ.
  - **Hint 3:** if the lengths differ return false; for each i from 1: if result[i - 1] > result[i] return false; build counts from original; for each value in result: if its count is missing or 0 return false, otherwise subtract 1; return true.
- **Starter code:**

  ```js
  function verifySortResult(original, result) {
    // TODO: return true when result is ascending and holds exactly the items of original
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Most Balanced Pivot

- **Difficulty:** Beginner
- **Concepts:** balanced and lopsided splits, counting smaller items, nested loops
- **Problem description:** The best pivot of an array is the one that splits the rest into two equal halves, because balanced splits keep quicksort fast. If an item has `smaller` items strictly smaller than it, a partition around it leaves `smaller` items on its left and `n - 1 - smaller` on its right. Write `mostBalancedIndex(items)`, which returns the index of the item whose two sides differ the least in size. If several items tie, return the smallest index. Count with loops: do not sort and do not partition.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** An index.
- **Constraints:** `1 <= items.length <= 500`. The array must stay unchanged.
- **Example:**

  ```text
  Input:  mostBalancedIndex([7, 2, 9, 4, 3, 8, 5])
  Output: 6
  Input:  mostBalancedIndex([1, 2, 3, 4])
  Output: 1
  ```

- **Explanation:** In the first array the 5 has 3 smaller items (2, 4, 3) and 3 other items on its right: a perfect split, so index 6 wins. In `[1, 2, 3, 4]` the items 2 and 3 both split 1 and 2 (a difference of 1), and the smaller index 1 is returned.
- **Hints:**
  - **Hint 1:** For one candidate, count how many items are smaller than it.
  - **Hint 2:** The imbalance is `Math.abs(smaller - (items.length - 1 - smaller))`. Keep the best imbalance and its index so far.
  - **Hint 3:** best = none; for each index i: smaller = count of items less than items[i]; gap = |smaller - (n - 1 - smaller)|; if no best yet or gap is less than bestGap, remember i and gap. Return the remembered index.
- **Starter code:**

  ```js
  function mostBalancedIndex(items) {
    // TODO: return the index of the item that splits the others most evenly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Hoare Partition

- **Difficulty:** Basic
- **Concepts:** Hoare partition, two pointers, `do ... while`, split index
- **Problem description:** The Hoare partition walks two pointers towards each other instead of scanning from one end. Write `hoareSplit(items)`, which partitions the whole array in place using the **middle item** (`Math.floor((0 + last) / 2)`) as the pivot value. Start `left` at `-1` and `right` at `length`. Repeat: move `left` right while its item is smaller than the pivot, move `right` left while its item is bigger than the pivot, and if `left >= right` return `right`; otherwise swap the two items. Use `do ... while` loops, because each pointer must move once before its first test.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** The split index `right`. Every item at indexes `0..right` is at most the pivot value, and every item after it is at least the pivot value.
- **Constraints:** `1 <= items.length <= 1000`. The pivot is not moved to a final place, and the split index is not necessarily where the pivot ended.
- **Example:**

  ```text
  Input:  items = [3, 1, 2];  hoareSplit(items)
  Output: 0, and items is now [1, 3, 2]
  Input:  items = [5, 4, 3, 2, 1];  hoareSplit(items)
  Output: 2, and items is now [1, 2, 3, 4, 5]
  ```

- **Explanation:** In the first call the pivot value is 1. `left` stops at 3 (index 0), `right` stops at the 1 (index 1), and they swap. Then `left` stops at index 1 and `right` at index 0: they have crossed, so the split index is 0. In the second call the pivot value is 3: the pairs (5, 1) and (4, 2) swap, and both pointers meet at index 2.
- **Hints:**
  - **Hint 1:** Each pointer stops on an item that is on the wrong side. Items equal to the pivot make both pointers stop.
  - **Hint 2:** `do { left += 1; } while (items[left] < pivot);` and the mirror image for `right`. A `while (true)` loop ends through its `return`.
  - **Hint 3:** pivot = middle item; left = -1; right = length; loop: move left forward until items[left] >= pivot; move right backward until items[right] <= pivot; if left >= right return right; swap items[left] and items[right].
- **Starter code:**

  ```js
  function hoareSplit(items) {
    // TODO: Hoare partition around the middle item's value; return the split index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Partition Scrambles Ties

- **Difficulty:** Basic
- **Concepts:** stability, partition by a rule, in-place cost, `Map`
- **Problem description:** Students are partitioned by a pass mark so that everyone **below** it stands in front. Write `orderAfterPartition(records, pivotScore)`, which copies the array and moves the records with `score < pivotScore` to the front with the boundary method (swap each such record into the next front slot, as in problem 10), then returns two things: the names in their new order, and whether the partition was **stable**. It is stable when, for every score value, the students who share it appear in the same order as before.
- **Input:** `records`, an array of `{ name, score }` objects (names are distinct); `pivotScore`, a number.
- **Output:** `{ names, stable }`. The input array must stay unchanged.
- **Constraints:** `0 <= records.length <= 500`.
- **Example:**

  ```text
  Input:  orderAfterPartition([{ name: 'Ana', score: 3 }, { name: 'Ben', score: 8 }, { name: 'Cy', score: 3 }, { name: 'Dee', score: 8 }, { name: 'Eli', score: 1 }], 5)
  Output: { names: ['Ana', 'Cy', 'Eli', 'Dee', 'Ben'], stable: false }
  Input:  orderAfterPartition([{ name: 'Al', score: 1 }, { name: 'Bo', score: 9 }], 5)
  Output: { names: ['Al', 'Bo'], stable: true }
  ```

- **Explanation:** Eli (1) swaps with the first slot after the front zone, which holds Ben, so Ben moves to the end, behind Dee. Ben and Dee both scored 8 and were in the order Ben, Dee; now they are Dee, Ben. The partition is fast but not stable.
- **Hints:**
  - **Hint 1:** Do the partition on a copy, then compare orders.
  - **Hint 2:** For each score keep the list of names in the original order, then look at the result and check that each score's names come out in the same order.
  - **Hint 3:** copy = [...records]; boundary partition on copy; before = Map score -> names in input order; after = Map score -> names in output order; stable is true when every score has the same name list in both maps.
- **Starter code:**

  ```js
  function orderAfterPartition(records, pivotScore) {
    // TODO: partition a copy by score < pivotScore; return { names, stable }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Stable Partition with Extra Space

- **Difficulty:** Basic
- **Concepts:** stable partition, trading space for order, two passes
- **Problem description:** When equal records must stay in order, the in-place swaps of problem 22 are not allowed. Write `stablePartitionRecords(records, passMark)`, which returns a **new** array holding first all records with `score >= passMark`, then all the others, each group in the same order as in the input. Do not change the input array.
- **Input:** `records`, an array of `{ name, score }` objects; `passMark`, a number.
- **Output:** A new array of the same record objects.
- **Constraints:** `0 <= records.length <= 500`. No built-in sorting method.
- **Example:**

  ```text
  Input:  stablePartitionRecords([{ name: 'Ana', score: 3 }, { name: 'Ben', score: 8 }, { name: 'Cy', score: 3 }, { name: 'Dee', score: 8 }, { name: 'Eli', score: 1 }], 5)
  Output: records in the order Ben, Dee, Ana, Cy, Eli
  Input:  stablePartitionRecords([], 5)
  Output: []
  ```

- **Explanation:** The two passing records, Ben and Dee, come first and keep their original order. The three others follow, still in the order Ana, Cy, Eli.
- **Hints:**
  - **Hint 1:** You are allowed a second array this time.
  - **Hint 2:** Two passes over the input, or one pass with two lists that are joined at the end.
  - **Hint 3:** passed = []; others = []; for each record in order: if its score is at least passMark push it to passed, otherwise to others; return passed followed by others.
- **Starter code:**

  ```js
  function stablePartitionRecords(records, passMark) {
    // TODO: return a new array with passing records first, each group in input order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Count Every Comparison

- **Difficulty:** Basic
- **Concepts:** total comparisons of a whole sort, sum over partitions, copy first
- **Problem description:** One partition of `m` items costs `m - 1` comparisons, and quicksort runs many partitions. Write `quickSortComparisons(items)`, which sorts a **copy** of the array with Lomuto quicksort (last item as pivot) and returns the total number of comparisons made across all partitions. The input array must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The total number of comparisons.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  quickSortComparisons([9, 4, 7, 1, 8, 2, 6, 3, 5])
  Output: 16
  Input:  quickSortComparisons([1, 2, 3, 4, 5])
  Output: 10
  ```

- **Explanation:** The jumbled array is split well: partitions of 9, 4, 2, 4 and 2 items cost `8 + 3 + 1 + 3 + 1 = 16`. The sorted array has partitions of 5, 4, 3 and 2 items: `4 + 3 + 2 + 1 = 10`.
- **Hints:**
  - **Hint 1:** Count inside the partition loop, once for each item tested against the pivot.
  - **Hint 2:** Keep the counter outside the recursive function so all calls add to the same total, for example in a variable of the enclosing function.
  - **Hint 3:** total = 0; sortRange(low, high): if low >= high return; for each scan: total + 1 and the usual test; place the pivot; recurse on both sides. Sort a copy and return total.
- **Starter code:**

  ```js
  function quickSortComparisons(items) {
    // TODO: sort a copy with Lomuto quicksort and return the total number of comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Worst Case on Sorted Input

- **Difficulty:** Basic
- **Concepts:** worst case, `n(n - 1) / 2`, recursion depth, measuring against a formula
- **Problem description:** With the last item as pivot, quicksort on an already sorted array is the worst case. Write `worstCaseReport(n)`, which builds the sorted array `[1, 2, ..., n]`, sorts it with Lomuto quicksort, and returns an object with the total `comparisons`, the `depth` (the deepest nesting of calls that run a partition, where the first call counts as depth 1) and `matchesFormula`: whether `comparisons` equals `n * (n - 1) / 2`.
- **Input:** `n`, a whole number.
- **Output:** `{ comparisons, depth, matchesFormula }`.
- **Constraints:** `0 <= n <= 500`, so the recursion stays within the engine's stack limit.
- **Example:**

  ```text
  Input:  worstCaseReport(5)
  Output: { comparisons: 10, depth: 4, matchesFormula: true }
  Input:  worstCaseReport(1)
  Output: { comparisons: 0, depth: 0, matchesFormula: true }
  ```

- **Explanation:** For `n = 5` the partitions have 5, 4, 3 and 2 items and cost 4, 3, 2 and 1 comparisons: 10, which is `5 * 4 / 2`. Each pivot is the biggest of its range, so every call nests in the previous one: depth 4. With one item no partition runs.
- **Hints:**
  - **Hint 1:** Build the array with a loop, then reuse your counted quicksort from problem 24 and add a depth parameter.
  - **Hint 2:** Pass `depth + 1` into each recursive call and keep the largest depth seen in a variable.
  - **Hint 3:** items = 1..n; comparisons = 0; maxDepth = 0; sortRange(low, high, depth): if low >= high return; maxDepth = max(maxDepth, depth); count the partition's comparisons; recurse with depth + 1. Compare comparisons with n * (n - 1) / 2.
- **Starter code:**

  ```js
  function worstCaseReport(n) {
    // TODO: sort [1..n] with Lomuto quicksort; return { comparisons, depth, matchesFormula }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Equal Items Make Lopsided Splits

- **Difficulty:** Basic
- **Concepts:** duplicates, strict `<` versus `<=`, lopsided splits, callback test
- **Problem description:** The Lomuto loop moves an item to the front zone only when `items[scan] < pivot`, so every item equal to the pivot stays on the right. Would `<=` be better? Write `strictAndLooseSplit(items)`, which runs one Lomuto partition of the whole array around its **last** item twice, once with `<` and once with `<=`, each time on a fresh copy. Return the final index of the pivot in both versions. With many equal items, both tests make a lopsided split, one on each side.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** `{ strict, loose }`: the pivot's final index with `<` and with `<=`.
- **Constraints:** `1 <= items.length <= 1000`. The input array must not change.
- **Example:**

  ```text
  Input:  strictAndLooseSplit([5, 5, 5, 5])
  Output: { strict: 0, loose: 3 }
  Input:  strictAndLooseSplit([2, 9, 4, 7])
  Output: { strict: 2, loose: 2 }
  ```

- **Explanation:** In `[5, 5, 5, 5]` the pivot is 5. With `<` no item moves, so the pivot stays at index 0 with all three others to its right. With `<=` all three move left, so the pivot lands at index 3. In `[2, 9, 4, 7]` no other item equals the pivot 7, so both tests agree.
- **Hints:**
  - **Hint 1:** The two runs are the same loop. Only the test differs.
  - **Hint 2:** Write one helper that takes a function `goesLeft(item, pivot)` and returns the boundary, then call it with two arrow functions.
  - **Hint 3:** copy the array; pivot = last item; boundary = 0; for each scan before the last: if goesLeft(copy[scan], pivot) swap it with copy[boundary] and add 1 to boundary; the pivot's final index is the boundary.
- **Starter code:**

  ```js
  function strictAndLooseSplit(items) {
    // TODO: return { strict, loose }, the pivot's final index using < and using <=
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Middle Pivot Rescues Sorted Input

- **Difficulty:** Basic
- **Concepts:** pivot rules, sorted input, comparison counting, swapping the pivot to the end
- **Problem description:** With the last item as pivot a sorted array is the worst case. The **middle** item of each range is a far better pivot there. Write `pivotRuleCosts(n)`, which sorts the array `[1, 2, ..., n]` twice with Lomuto quicksort: once with the last item as pivot and once with the middle item `items[Math.floor((low + high) / 2)]` of each range, swapped to `high` first. Return the total number of comparisons of each run, counting one per item tested against the pivot.
- **Input:** `n`, a whole number.
- **Output:** `{ lastPivot, middlePivot }`.
- **Constraints:** `0 <= n <= 500`.
- **Example:**

  ```text
  Input:  pivotRuleCosts(7)
  Output: { lastPivot: 21, middlePivot: 10 }
  Input:  pivotRuleCosts(1)
  Output: { lastPivot: 0, middlePivot: 0 }
  ```

- **Explanation:** With the last pivot the ranges hold 7, 6, 5, 4, 3 and 2 items, costing `6 + 5 + 4 + 3 + 2 + 1 = 21`. The middle item of a sorted range is its median, so 7 items split into 3 and 3: `6 + 2 + 2 = 10`.
- **Hints:**
  - **Hint 1:** One quicksort that receives a pivot rule as a function covers both runs.
  - **Hint 2:** Before the partition loop, swap `items[chosenIndex]` with `items[high]`. After that the loop is the one you know.
  - **Hint 3:** build [1..n]; sortRange(low, high): stop if low >= high; chosen = rule(low, high); swap chosen with high; run the Lomuto loop counting one comparison per scan; recurse on both sides without the pivot. Call it once per rule on a fresh array.
- **Starter code:**

  ```js
  function pivotRuleCosts(n) {
    // TODO: sort [1..n] with a last pivot and with a middle pivot; return { lastPivot, middlePivot }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Median-of-Three Pivot

- **Difficulty:** Basic
- **Concepts:** median of three, index of a value, sub-ranges, tie rules
- **Problem description:** A popular pivot rule looks at the first, middle and last items of a range and picks the **median** of those three (the value that is neither the biggest nor the smallest). Write `medianOfThreeIndex(items, low, high)`, which returns the **index** of that item. The middle index is `Math.floor((low + high) / 2)`. If the middle item is a median, return it; otherwise if the first item is, return `low`; otherwise return `high`. This tie rule makes equal values pick the middle.
- **Input:** `items`, an array of numbers; `low` and `high`, a range with `0 <= low <= high < items.length`.
- **Output:** One of the three indexes `low`, the middle, or `high`.
- **Constraints:** The array must not change. For a two-item range the middle index equals `low`.
- **Example:**

  ```text
  Input:  medianOfThreeIndex([8, 1, 5, 9, 2, 7], 0, 5)
  Output: 5
  Input:  medianOfThreeIndex([3, 3, 3], 0, 2)
  Output: 1
  ```

- **Explanation:** In the first call the three candidates are 8 (index 0), 5 (index 2) and 7 (index 5). Sorted by hand they read 5, 7, 8, so the median is the 7 at index 5. In the second call all three are equal, so the tie rule returns the middle index.
- **Hints:**
  - **Hint 1:** A value is the median when it is between the other two, in either direction.
  - **Hint 2:** The middle item is a median if `first <= middle <= last` or `last <= middle <= first`. Test the first item the same way.
  - **Hint 3:** middle = floor((low + high) / 2); read the three values; if middle's value lies between the others return middle; else if first's value lies between the others return low; else return high.
- **Starter code:**

  ```js
  function medianOfThreeIndex(items, low, high) {
    // TODO: return the index (low, middle or high) of the median of the three values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Which Items Are Already Home

- **Difficulty:** Basic
- **Concepts:** prefix maximum, suffix minimum, home items, one pass each way
- **Problem description:** An item is **home** when nothing to its left is bigger and nothing to its right is smaller, as in problem 02. Checking each item with two loops costs O(n²). Write `homeIndexes(items)`, which returns the indexes of all home items in increasing order, in O(n) time. Record, for every slot, the biggest value to its left and the smallest value to its right, then compare.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** An array of indexes.
- **Constraints:** `0 <= items.length <= 1000`. Equal items count as home. The array must not change.
- **Example:**

  ```text
  Input:  homeIndexes([2, 4, 3, 5, 9, 8, 7])
  Output: [0, 3]
  Input:  homeIndexes([4, 3, 2, 1])
  Output: []
  ```

- **Explanation:** The 2 has nothing on its left and only bigger items on its right, so it is home. The 5 has 4 as the biggest item on its left and 7 as the smallest on its right, so it is home too. Every other item fails: the 4 has the smaller 3 on its right, and 9, 8 and 7 each have a bigger item on their left or a smaller one on their right.
- **Hints:**
  - **Hint 1:** For slot `i`, two facts decide everything: the biggest value before it and the smallest value after it.
  - **Hint 2:** Walk left to right keeping the biggest so far, and store what it was *before* each slot. Walk right to left for the smallest.
  - **Hint 3:** biggestBefore[i] = biggest of items[0..i-1] (nothing before slot 0: use -Infinity); smallestAfter[i] = smallest of items[i+1..end] (use Infinity at the last slot); item i is home when biggestBefore[i] <= items[i] <= smallestAfter[i].
- **Starter code:**

  ```js
  function homeIndexes(items) {
    // TODO: return the indexes of items with nothing bigger on the left and nothing smaller on the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Quickselect Kth Smallest

- **Difficulty:** Basic
- **Concepts:** quickselect, recursion on one side, place versus `k`, copy first
- **Problem description:** To find the `k`-th smallest item you do not need a sorted array. Partition once; if the pivot landed at the wanted place you are done, otherwise continue on the one side that holds the place. Write `kthSmallest(items, k)` with the Lomuto partition (last item as pivot). Counting is from 1: `k = 1` is the smallest. Work on a copy so the caller's array stays as it was.
- **Input:** `items`, a non-empty array of numbers; `k`, a whole number.
- **Output:** The `k`-th smallest value (equal values count separately).
- **Constraints:** `1 <= k <= items.length <= 1000`. No sorting method.
- **Example:**

  ```text
  Input:  kthSmallest([9, 4, 7, 1, 8, 2, 6], 3)
  Output: 4
  Input:  kthSmallest([5, 1, 5, 3, 5], 4)
  Output: 5
  ```

- **Explanation:** Sorted, the first array reads 1, 2, 4, 6, 7, 8, 9, so the third smallest is 4. In the second array the order is 1, 3, 5, 5, 5, so the fourth smallest is a 5. A place counts from 0, so `k` is place `k - 1`.
- **Hints:**
  - **Hint 1:** After a Lomuto partition the pivot is at its sorted position `p`. Compare `p` with the wanted place.
  - **Hint 2:** Convert `k` to a place first (`k - 1`). Three cases: equal, smaller (go left), bigger (go right). Stop when the range holds one item.
  - **Hint 3:** select(low, high, place): if low equals high return that item; p = partition of low..high; if place equals p return items[p]; if place is smaller than p return select(low, p - 1, place); otherwise return select(p + 1, high, place).
- **Starter code:**

  ```js
  function kthSmallest(items, k) {
    // TODO: copy the array, then quickselect place k - 1 with the Lomuto partition
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Hoare Quicksort

- **Difficulty:** Intermediate
- **Concepts:** Hoare recursion, split index, default parameters, in place
- **Problem description:** Problem 21 wrote one Hoare partition. Now build the sort around it. The helper `hoareSplitRange` below is correct: it partitions `items[low..high]` around the value of the middle item and returns the **split index**, where `low..split` holds items at most the pivot and `split+1..high` items at least the pivot. Write `hoareQuickSort(items, low = 0, high = items.length - 1)`, which sorts `items[low..high]` in place and returns the array. Remember that, unlike Lomuto, the split index stays inside the left call.
- **Input:** `items`, an array of numbers; optional `low` and `high`, the first and last index of the range.
- **Output:** The same array, with `items[low..high]` sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. No sorting method.
- **Example:**

  ```text
  Input:  hoareQuickSort([6, 2, 9, 5, 8, 1, 7])
  Output: [1, 2, 5, 6, 7, 8, 9]
  Input:  hoareQuickSort([])
  Output: []
  ```

- **Explanation:** The first split cuts the array into `1 2 5` (indexes 0 to 2) and `9 8 6 7` (indexes 3 to 6). Each part is sorted by the same two recursive calls. For `[]` the defaults are `low = 0` and `high = -1`, so the base case stops at once.
- **Hints:**
  - **Hint 1:** The shape is the same as Lomuto quicksort. Only the partition call and the two ranges change.
  - **Hint 2:** After the split `s`, the left range is `low..s` and the right range is `s + 1..high`. The base case is still `low >= high`.
  - **Hint 3:** if low >= high return items; s = hoareSplitRange(items, low, high); hoareQuickSort(items, low, s); hoareQuickSort(items, s + 1, high); return items.
- **Starter code:**

  ```js
  function hoareSplitRange(items, low, high) {
    const pivot = items[Math.floor((low + high) / 2)];
    let left = low - 1;
    let right = high + 1;
    while (true) {
      do {
        left += 1;
      } while (items[left] < pivot);
      do {
        right -= 1;
      } while (items[right] > pivot);
      if (left >= right) {
        return right;
      }
      const spare = items[left];
      items[left] = items[right];
      items[right] = spare;
    }
  }

  function hoareQuickSort(items, low = 0, high = items.length - 1) {
    // TODO: sort items[low..high] in place with hoareSplitRange and return items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Fix the Hoare Recursion

- **Difficulty:** Intermediate
- **Concepts:** Hoare pivot choice, split index, endless recursion, debugging
- **Problem description:** The function `hoareSortRange` below sorts `[3, 1, 2]` correctly, but `[1, 2, 3]`, `[1, 2]` and `[4, 1, 3, 2]` crash with `RangeError: Maximum call stack size exceeded`. The recursion in `hoareSortRange` is correct. The bug is in the helper `splitRangeHoare`: it makes a bad choice that lets the split index equal `high`, so the call on `low..split` receives the whole range again. Find the bad line and fix it. Do not change `hoareSortRange`.
- **Input:** `items`, an array of numbers; `low` and `high`, the first and last index of the range.
- **Output:** The same array, with `items[low..high]` sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. An empty array is called with `0` and `-1`.
- **Example:**

  ```text
  Input:  hoareSortRange([1, 2, 3], 0, 2)
  Output: [1, 2, 3]
  Input:  hoareSortRange([4, 1, 3, 2], 0, 3)
  Output: [1, 2, 3, 4]
  ```

- **Explanation:** In `[1, 2, 3]` the last item is the pivot, and it is also the biggest value. The pointer `left` walks to the pivot's own slot (index 2), `right` stops there too, and the split index is `high`. The next call, `low..high`, is the same range again, for ever. A pivot taken from the middle cannot do this: for a range of two or more items its split index is always below `high`.
- **Hints:**
  - **Hint 1:** Run `[1, 2]` by hand with the starter code and write down the split index.
  - **Hint 2:** Look at where the pivot value comes from. Which item has been used in this topic for Hoare?
  - **Hint 3:** the pivot value must be read from the middle slot, index floor((low + high) / 2), instead of from slot high; nothing else changes.
- **Starter code:**

  ```js
  function splitRangeHoare(items, low, high) {
    const pivot = items[high]; // TODO: this line is the bug
    let left = low - 1;
    let right = high + 1;
    while (true) {
      do {
        left += 1;
      } while (items[left] < pivot);
      do {
        right -= 1;
      } while (items[right] > pivot);
      if (left >= right) {
        return right;
      }
      const spare = items[left];
      items[left] = items[right];
      items[right] = spare;
    }
  }

  function hoareSortRange(items, low, high) {
    if (low >= high) {
      return items;
    }
    const split = splitRangeHoare(items, low, high);
    hoareSortRange(items, low, split);
    hoareSortRange(items, split + 1, high);
    return items;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Lomuto Versus Hoare Swaps

- **Difficulty:** Intermediate
- **Concepts:** swap counting, comparing two schemes, whole-sort cost, copy first
- **Problem description:** Hoare is said to swap less than Lomuto. Measure it. Write `swapCounts(items)`, which sorts one copy with Lomuto quicksort (last item as pivot, including the final swap that puts the pivot home) and another copy with Hoare quicksort (the middle item's value as pivot), and returns how many swaps each made over the whole sort. A swap counts only when it exchanges two **different** slots: swapping a slot with itself is not counted.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** `{ lomuto, hoare }`.
- **Constraints:** `0 <= items.length <= 1000`. The input array must not change.
- **Example:**

  ```text
  Input:  swapCounts([9, 4, 7, 1, 8, 2, 6, 3, 5])
  Output: { lomuto: 10, hoare: 8 }
  Input:  swapCounts([1, 2, 3, 4, 5])
  Output: { lomuto: 0, hoare: 0 }
  ```

- **Explanation:** In the jumbled array Lomuto swaps once per small item that is not already in place, plus once per pivot that is not already home. Hoare swaps two wrongly placed items at a time. In the sorted array every Lomuto swap would be with the same slot, and the two Hoare pointers meet on the middle item, so nothing is counted.
- **Hints:**
  - **Hint 1:** Write one small swap that takes a counter, and use it in both sorts. Count only when `i !== j`.
  - **Hint 2:** The two sorts need different recursion: Lomuto uses `low..p-1` and `p+1..high`, Hoare uses `low..split` and `split+1..high`.
  - **Hint 3:** copy twice; lomutoSort and hoareSort each call a counted swap; run both on their copies; return both totals.
- **Starter code:**

  ```js
  function swapCounts(items) {
    // TODO: sort one copy with each scheme, counting swaps of two different slots
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Dutch National Flag Partition

- **Difficulty:** Intermediate
- **Concepts:** three-way partition, three markers, `scan` stays after a swap, equal band
- **Problem description:** Duplicates need a partition with three bands: smaller than the pivot value, equal to it, bigger than it. Write `flagPartition(items, pivot)`, which rearranges the whole array in place with a single pass and the markers `lessEnd` (start `0`), `scan` (start `0`) and `greaterStart` (start `length - 1`), looping while `scan <= greaterStart`. A smaller item swaps with `lessEnd`, then both markers move on. An equal item moves only `scan`. A bigger item swaps with `greaterStart` and only `greaterStart` moves back.
- **Input:** `items`, an array of numbers (possibly empty); `pivot`, a number that need not occur in the array.
- **Output:** `{ lessEnd, greaterStart }`. Afterwards `items[0..lessEnd-1]` are smaller, `items[lessEnd..greaterStart]` equal, and the rest bigger.
- **Constraints:** `0 <= items.length <= 1000`. No sorting method.
- **Example:**

  ```text
  Input:  items = [2, 0, 2, 1, 1, 0];  flagPartition(items, 1)
  Output: { lessEnd: 2, greaterStart: 3 }, and items is now [0, 0, 1, 1, 2, 2]
  Input:  items = [4, 1, 3];  flagPartition(items, 2)
  Output: { lessEnd: 1, greaterStart: 0 }, and items is now [1, 3, 4]
  ```

- **Explanation:** In the first call the two 1s end up at indexes 2 and 3, so the equal band is `2..3`. In the second call no item equals 2: the equal band is empty, which shows as `greaterStart` being one less than `lessEnd`.
- **Hints:**
  - **Hint 1:** Every slot belongs to exactly one zone: smaller, equal, not yet looked at, bigger.
  - **Hint 2:** After a swap with `greaterStart` the item that arrived at `scan` has not been looked at, so `scan` must not move.
  - **Hint 3:** lessEnd = 0; scan = 0; greaterStart = last index; while scan <= greaterStart: if items[scan] < pivot swap scan with lessEnd and add 1 to both; else if items[scan] > pivot swap scan with greaterStart and subtract 1 from greaterStart; else add 1 to scan. Return both markers.
- **Starter code:**

  ```js
  function flagPartition(items, pivot) {
    // TODO: one pass with lessEnd, scan and greaterStart; return { lessEnd, greaterStart }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Three-Way Quicksort

- **Difficulty:** Intermediate
- **Concepts:** three-way quicksort, duplicates, equal band is home, comparison counting
- **Problem description:** Use the three-way partition inside a whole sort and the equal items stop being a problem. Write `threeWayQuickSort(items)`, which sorts the array in place and returns the total number of comparisons. For each range `low..high` with two or more items, take the value of `items[high]` as the pivot, run the three-way loop of problem 34 on that range, and then sort `low..lessEnd-1` and `greaterStart+1..high`. The equal band is already in place. Count **one comparison each time the loop looks at `items[scan]`**.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of comparisons. The array itself ends up sorted.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  items = [4, 4, 4, 4, 4, 4];  threeWayQuickSort(items)
  Output: 6, and items is still [4, 4, 4, 4, 4, 4]
  Input:  items = [3, 1, 2];  threeWayQuickSort(items)
  Output: 3, and items is now [1, 2, 3]
  ```

- **Explanation:** For six equal items the first partition looks at each of the six items once and finds them all in the equal band, so both side ranges are empty: 6 comparisons, where Lomuto would need `6 * 5 / 2 = 15`. For `[3, 1, 2]` the loop looks at the 3, then at the 2 that took its place, then at the 1: 3 comparisons.
- **Hints:**
  - **Hint 1:** The three-way loop has no separate "put the pivot home" step. The pivot item is simply the first item of the equal band.
  - **Hint 2:** Count inside the `while` loop, once per pass, before the three-way `if`.
  - **Hint 3:** total = 0; sortRange(low, high): stop if low >= high; pivot = items[high]; three markers over low..high; each loop pass adds 1 to total; after the loop call sortRange(low, lessEnd - 1) and sortRange(greaterStart + 1, high). Return total.
- **Starter code:**

  ```js
  function threeWayQuickSort(items) {
    // TODO: sort in place with a three-way partition per range; return the number of comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Random Pivot Quicksort

- **Difficulty:** Intermediate
- **Concepts:** pseudo-random pivot, seeded generator, comparison counting, same result for every seed
- **Problem description:** A random pivot makes a bad input unlikely to hurt, and a **seeded** generator keeps every test repeatable. The helper `makeNextBelow(seed)` below is given: it returns a function `nextBelow(limit)` that gives a whole number from `0` to `limit - 1`. Write `randomPivotSort(items, seed)`, which sorts a **copy** with Lomuto quicksort. For every range of two or more items it calls `nextBelow(high - low + 1)` exactly once, takes the item at index `low + draw` as the pivot, swaps it to `high`, and partitions. Return the sorted copy and the number of comparisons.
- **Input:** `items`, an array of numbers (possibly empty); `seed`, a whole number from 1 to 2147483646.
- **Output:** `{ sorted, comparisons }`.
- **Constraints:** `0 <= items.length <= 1000`. The input array must not change. No sorting method.
- **Example:**

  ```text
  Input:  randomPivotSort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 42)
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], comparisons: 22 }
  Input:  randomPivotSort([], 5)
  Output: { sorted: [], comparisons: 0 }
  ```

- **Explanation:** For seed 42 the first draw with limit 10 is 4, so the 5 is the pivot and the first partition splits 10 items into 4 and 5. The total, 22, is far below the 45 comparisons of a last-item pivot on this sorted input. A different seed gives a different count, but the sorted result is always the same.
- **Hints:**
  - **Hint 1:** The sort is the one from problem 27 with a different rule for choosing the pivot index.
  - **Hint 2:** Call `nextBelow` once per partition, before swapping, and only for ranges with two or more items. A different call order gives different numbers.
  - **Hint 3:** copy = [...items]; nextBelow = makeNextBelow(seed); sortRange(low, high): stop if low >= high; chosen = low + nextBelow(high - low + 1); swap chosen with high; Lomuto loop counting comparisons; recurse on both sides. Return the copy and the count.
- **Starter code:**

  ```js
  function makeNextBelow(seed) {
    let state = seed;
    return function nextBelow(limit) {
      state = (state * 16807) % 2147483647;
      return state % limit;
    };
  }

  function randomPivotSort(items, seed) {
    // TODO: Lomuto quicksort of a copy with a seeded random pivot; return { sorted, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Median of Any Length

- **Difficulty:** Intermediate
- **Concepts:** median, quickselect for two places, even and odd lengths, no full sort
- **Problem description:** The **median** is the middle value of the sorted order; when the count is even it is the average of the two middle values. Sorting everything just to read one or two places is wasteful, so use quickselect. Write `medianByQuickselect(items)`, which works on a copy. For `n` items the upper middle sits at place `Math.floor(n / 2)` (counting from 0); for an even `n` the lower middle sits at place `n / 2 - 1`. You may reuse one selection function for both places.
- **Input:** `items`, a non-empty array of numbers.
- **Output:** The median, a number (it can end in `.5`).
- **Constraints:** `1 <= items.length <= 1000`. No sorting method. The input array must not change.
- **Example:**

  ```text
  Input:  medianByQuickselect([9, 2, 7])
  Output: 7
  Input:  medianByQuickselect([7, 1, 5, 3])
  Output: 4
  ```

- **Explanation:** Sorted, `[9, 2, 7]` reads 2, 7, 9, and the middle place is 1, holding 7. Sorted, `[7, 1, 5, 3]` reads 1, 3, 5, 7: the two middle values are 3 and 5, and their average is 4.
- **Hints:**
  - **Hint 1:** Odd count: one selection. Even count: two selections and an average.
  - **Hint 2:** Selecting a place leaves the array partly arranged, but the same items are still in it, so a second selection on the same copy is valid.
  - **Hint 3:** work = copy; select(place) narrows low and high with Lomuto partitions until the pivot lands on place; upper = select(floor(n / 2)); if n is odd return upper; lower = select(n / 2 - 1); return (lower + upper) / 2.
- **Starter code:**

  ```js
  function medianByQuickselect(items) {
    // TODO: use quickselect on a copy; return the median
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Quickselect Without Recursion

- **Difficulty:** Intermediate
- **Concepts:** quickselect as a loop, narrowing `low` and `high`, kth largest as a place, counting partitions
- **Problem description:** Quickselect visits only one side, so it needs no recursion: a loop can narrow `low` and `high` instead. Write `kthLargestLoop(items, k)`, which finds the `k`-th **largest** value (`k = 1` is the biggest) on a copy. In ascending order the `k`-th largest sits at place `n - k` counting from 0. Use the Lomuto partition with the last item as pivot, and count how many partitions run (a range of one item is not partitioned).
- **Input:** `items`, a non-empty array of numbers; `k`, a whole number.
- **Output:** `{ value, partitions }`.
- **Constraints:** `1 <= k <= items.length <= 1000`. No recursion and no sorting method.
- **Example:**

  ```text
  Input:  kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 2)
  Output: { value: 8, partitions: 3 }
  Input:  kthLargestLoop([5], 1)
  Output: { value: 5, partitions: 0 }
  ```

- **Explanation:** Ascending, the first array reads 1, 2, 4, 6, 7, 8, 9: the second largest is 8, at place 5. The first partition puts the pivot 6 at place 3, so the loop continues on the right side (`4..6`), then on `4..5`, and the last range holds one item. A single item has no partition to run.
- **Hints:**
  - **Hint 1:** The recursive version made a call on one side. Here, one side means updating `low` or `high`.
  - **Hint 2:** After each partition: if the pivot's index equals the place, stop; if the place is smaller, set `high = boundary - 1`; otherwise set `low = boundary + 1`.
  - **Hint 3:** place = n - k; low = 0; high = n - 1; while low < high: partition low..high, add 1 to partitions, and then stop, go left or go right as described. After the loop the answer is the item at index low.
- **Starter code:**

  ```js
  function kthLargestLoop(items, k) {
    // TODO: loop with low and high on a copy; return { value, partitions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Smallest k in Any Order

- **Difficulty:** Intermediate
- **Concepts:** stopping a partition at exactly `k`, quickselect without the answer value, prefix of the array, copy first
- **Problem description:** To list the `k` smallest items you do not need them in order. Keep partitioning the side that contains index `k - 1`; when a pivot lands exactly on `k - 1`, everything before it is at most that pivot, so the first `k` slots hold the `k` smallest items. Write `smallestKAnyOrder(items, k)`, which works on a copy and returns those first `k` items. Their order does not matter, so tests should compare the items, not the order.
- **Input:** `items`, an array of numbers; `k`, a whole number.
- **Output:** A new array with the `k` smallest items (equal items count separately).
- **Constraints:** `0 <= k <= items.length <= 1000`. No sorting method. The input array must not change.
- **Example:**

  ```text
  Input:  smallestKAnyOrder([9, 4, 7, 1, 8, 2, 6], 3)
  Output: the values 1, 2 and 4, in any order
  Input:  smallestKAnyOrder([5, 2], 0)
  Output: []
  ```

- **Explanation:** The three smallest values of the first array are 1, 2 and 4. After one partition around 6 the pivot sits at index 3, which is past index 2, so the loop continues on the left side only. For `k = 0` nothing is wanted.
- **Hints:**
  - **Hint 1:** You want a pivot at index `k - 1`, or a range that has shrunk to that one index.
  - **Hint 2:** If the pivot lands before `k - 1`, move `low` up; if after, move `high` down; if on it, stop.
  - **Hint 3:** if k is 0 return []; low = 0; high = n - 1; while low < high: partition low..high; if the pivot index equals k - 1 stop; else if it is smaller set low = index + 1; else set high = index - 1. Return the first k items of the copy.
- **Starter code:**

  ```js
  function smallestKAnyOrder(items, k) {
    // TODO: partition a copy until index k - 1 is settled; return its first k items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Split Into Three Bands

- **Difficulty:** Intermediate
- **Concepts:** two partition passes, second pass starts where the first ended, ranges as bands, in place
- **Problem description:** Exam scores must be sorted into three bands: **low** (`score < lowLimit`), **middle** (`lowLimit <= score < highLimit`) and **high** (`score >= highLimit`), with the bands in that order, but the order inside a band does not matter. Write `splitIntoBands(items, lowLimit, highLimit)`, which rearranges the array in place using **two** boundary passes: the first moves every item below `lowLimit` to the front; the second starts at the end of that front zone and moves every item below `highLimit` to follow it. Return the size of each band.
- **Input:** `items`, an array of numbers; `lowLimit` and `highLimit`, numbers with `lowLimit <= highLimit`.
- **Output:** `{ low, middle, high }`: how many items are in each band.
- **Constraints:** `0 <= items.length <= 1000`. O(n) time and O(1) extra space.
- **Example:**

  ```text
  Input:  items = [5, 12, 1, 9, 20, 3, 15];  splitIntoBands(items, 4, 10)
  Output: { low: 2, middle: 2, high: 3 }, and items is now [1, 3, 5, 9, 20, 12, 15]
  Input:  items = [];  splitIntoBands(items, 1, 2)
  Output: { low: 0, middle: 0, high: 0 }
  ```

- **Explanation:** The first pass collects 1 and 3 at the front. The second pass starts at index 2 and collects 5 and 9, which are below 10. The three items left over (20, 12 and 15) are the high band. The order inside each band is what the two passes produce.
- **Hints:**
  - **Hint 1:** The first pass is the loop of worked example 1. What should the second pass do about the items already placed in the first pass?
  - **Hint 2:** Remember `boundary` after the first pass. Start the second scan there, with the same `boundary`.
  - **Hint 3:** boundary = 0; for each scan from 0: if items[scan] < lowLimit swap with boundary and add 1; lowCount = boundary; for each scan from lowCount: if items[scan] < highLimit swap with boundary and add 1; middle = boundary - lowCount; high = length - boundary.
- **Starter code:**

  ```js
  function splitIntoBands(items, lowLimit, highLimit) {
    // TODO: two boundary passes in place; return { low, middle, high }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Partial Quicksort

- **Difficulty:** Medium
- **Concepts:** pruning a recursion, pivot index against `k - 1`, counting partitions, copy first
- **Problem description:** A race page shows only the 3 fastest times, so sorting every time wastes work. After a Lomuto partition the right side holds only items bigger than the pivot. If the pivot's index is already `k - 1` or more, none of the first `k` places lies on the right, so that side can be skipped. Write `sortFirstK(items, k)`, which works on a copy with Lomuto quicksort (last item as pivot). It always recurses into the left side, and into the right side only when the pivot's index is smaller than `k - 1`. Return the first `k` items in ascending order and the number of partitions run (a range of fewer than two items runs none). For `k = 0` return at once.
- **Input:** `items`, an array of numbers; `k`, a whole number.
- **Output:** `{ prefix, partitions }`.
- **Constraints:** `0 <= k <= items.length <= 1000`. The input array must not change. No sorting method.
- **Example:**

  ```text
  Input:  sortFirstK([9, 4, 7, 1, 8, 2, 6, 3, 5], 3)
  Output: { prefix: [1, 2, 3], partitions: 3 }
  Input:  sortFirstK([5, 2], 0)
  Output: { prefix: [], partitions: 0 }
  ```

- **Explanation:** A full quicksort of the first array runs 5 partitions. Here the pivot 5 lands at index 4, which is not below `k - 1 = 2`, so the right side is skipped. The pivot 3 lands at index 2: skipped again. The range `0..1` finishes the job.
- **Hints:**
  - **Hint 1:** Start from the recursive sort of worked example 2. Only one of its two recursive calls becomes conditional.
  - **Hint 2:** The left call is always needed, because it holds the smallest places. The right range starts at `boundary + 1`, which matters only if that index is at most `k - 1`.
  - **Hint 3:** if k is 0 return an empty prefix; copy the array; sortRange(low, high): stop if low >= high; partition and add 1 to the count; sortRange(low, boundary - 1); if boundary < k - 1 then sortRange(boundary + 1, high). Return the first k items of the copy and the count.
- **Starter code:**

  ```js
  function sortFirstK(items, k) {
    // TODO: Lomuto quicksort of a copy that skips right sides it does not need; return { prefix, partitions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Smaller Side First

- **Difficulty:** Medium
- **Concepts:** call-stack depth, recursing on the smaller side, a loop for the bigger side, depth parameter
- **Problem description:** On a sorted array plain quicksort nests about `n` calls deep, and a deep enough stack ends in a `RangeError`. A safeguard: after partitioning, **recurse into the smaller side** and let a `while` loop continue with the bigger side by updating `low` or `high`. The smaller side holds fewer than half of the items, so the nesting stays near `log₂ n`. Write `quickSortSmallFirst(items)`, which sorts a copy with Lomuto (last item as pivot) and returns it with `maxDepth`: the first call has depth 1, each nested call is one deeper, and every call counts, even one on an empty range. When both sides are equally big, recurse into the left side.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** `{ sorted, maxDepth }`.
- **Constraints:** `0 <= items.length <= 1000`. The input array must not change. No sorting method.
- **Example:**

  ```text
  Input:  quickSortSmallFirst([1, 2, 3, 4, 5, 6, 7])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7], maxDepth: 2 }
  Input:  quickSortSmallFirst([4])
  Output: { sorted: [4], maxDepth: 1 }
  ```

- **Explanation:** In the sorted array the pivot always lands last, so the left side is big and the right side empty. The empty right side is the nested call (depth 2) and the loop carries on with the left side. Plain recursion would reach depth 7.
- **Hints:**
  - **Hint 1:** After the partition, the side sizes are `boundary - low` and `high - boundary`.
  - **Hint 2:** The recursive function needs a `depth` parameter. It makes one recursive call for the smaller side, then moves `low` or `high` past the pivot so the loop handles the bigger side.
  - **Hint 3:** sortRange(low, high, depth): remember the biggest depth seen; while low < high: partition; if left size <= right size then sortRange(low, boundary - 1, depth + 1) and set low = boundary + 1; otherwise sortRange(boundary + 1, high, depth + 1) and set high = boundary - 1. Start with depth 1.
- **Starter code:**

  ```js
  function quickSortSmallFirst(items) {
    // TODO: recurse on the smaller side, loop on the bigger side; return { sorted, maxDepth }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Quicksort Without Recursion

- **Difficulty:** Medium
- **Concepts:** explicit stack, `push` and `pop`, ranges as objects, pending work
- **Problem description:** A recursive call remembers a `low` and a `high` on the call stack. You can keep that to-do list yourself in an array used as a **stack** (last in, first out: `push` adds at the end, `pop` removes from the end). Write `quickSortStack(items)`, which sorts a copy with Lomuto quicksort (last item as pivot) using one loop and no recursive calls. Push `{ low: 0, high: length - 1 }` first, if it holds two or more items. Each round pops a range and partitions it, then pushes the **right** range and afterwards the **left** range (so the left one is popped next), each only if it holds two or more items. Also return `maxPending`: the most ranges that ever wait on the stack, measured after the first push and after each round's pushes.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** `{ sorted, maxPending }`.
- **Constraints:** `0 <= items.length <= 1000`. No recursion and no sorting method.
- **Example:**

  ```text
  Input:  quickSortStack([9, 4, 7, 1, 8, 2, 6, 3, 5])
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8, 9], maxPending: 2 }
  Input:  quickSortStack([])
  Output: { sorted: [], maxPending: 0 }
  ```

- **Explanation:** The first partition puts the pivot 5 at index 4, so the ranges `0..3` and `5..8` wait together. Later rounds never leave more than two ranges waiting. An empty array pushes nothing.
- **Hints:**
  - **Hint 1:** Whatever the recursive version passed to a call, the stack must store.
  - **Hint 2:** Push objects such as `{ low: 0, high: 3 }`. Calling `pop()` returns the most recently pushed object and shortens the array.
  - **Hint 3:** pending = []; if length >= 2 push the whole range; maxPending = pending length; while pending is not empty: range = pop; partition range.low..range.high; if the right range holds 2+ items push it; if the left range holds 2+ items push it; update maxPending with the stack's length.
- **Starter code:**

  ```js
  function quickSortStack(items) {
    // TODO: sort a copy with a stack of { low, high } ranges; return { sorted, maxPending }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Small Range Cutoff

- **Difficulty:** Medium
- **Concepts:** hybrid sort, insertion sort inside a range, cutoff, counting partitions and runs
- **Problem description:** Partitioning a tiny range costs more bookkeeping than it saves, so many libraries stop at a small size and finish with insertion sort. Write `hybridQuickSort(items, cutoff)`, which sorts a copy. For a range `low..high` it works by size: fewer than two items, nothing; from two up to `cutoff` items, an insertion sort of that range only (counted as one insertion run); more than `cutoff` items, a Lomuto partition with the last item as pivot (counted as one partition) and then both sides without the pivot. Return `{ sorted, partitions, insertionRuns }`.
- **Input:** `items`, an array of numbers (possibly empty); `cutoff`, a whole number of at least 1.
- **Output:** `{ sorted, partitions, insertionRuns }`.
- **Constraints:** `0 <= items.length <= 1000`. The input array must not change. No sorting method except your own insertion sort.
- **Example:**

  ```text
  Input:  hybridQuickSort([9, 4, 7, 1, 8, 2, 6, 3, 5], 3)
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8, 9], partitions: 3, insertionRuns: 2 }
  Input:  hybridQuickSort([9, 4, 7, 1, 8, 2, 6, 3, 5], 9)
  Output: { sorted: [1, 2, 3, 4, 5, 6, 7, 8, 9], partitions: 0, insertionRuns: 1 }
  ```

- **Explanation:** With cutoff 3 the ranges `0..8`, `0..3` and `5..8` are partitioned, while `0..1` and `5..6` hold two items each and go to insertion sort. With cutoff 9 the whole array is one insertion run.
- **Hints:**
  - **Hint 1:** Decide by the size `high - low + 1` before doing anything else.
  - **Hint 2:** The insertion sort treats `items[low]` as the first sorted item and must never look left of `low`.
  - **Hint 3:** size = high - low + 1; if size < 2 stop; if size <= cutoff: for next from low + 1 to high: held = item at next; slot = next - 1; while slot >= low and the item at slot is bigger than held, shift it one place right and move slot left; put held at slot + 1. Otherwise partition, count it, and recurse on both sides.
- **Starter code:**

  ```js
  function hybridQuickSort(items, cutoff) {
    // TODO: partition big ranges, insertion-sort small ones; return { sorted, partitions, insertionRuns }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Comparisons From a Recurrence

- **Difficulty:** Medium
- **Concepts:** recurrence, filling a table of costs, balanced, worst and average splits, `Math.round`
- **Problem description:** You can predict quicksort's cost without running it. Let `cost(m)` be the comparisons for `m` items. One partition makes `m - 1` comparisons and leaves `left` items on one side and `m - 1 - left` on the other, so `cost(m) = (m - 1) + cost(left) + cost(m - 1 - left)`, with `cost(0) = cost(1) = 0`. Write `recurrenceCosts(n)`, which fills a table for `m = 0` up to `n` by a loop, three times. **Balanced:** `left = Math.floor((m - 1) / 2)`. **Worst:** `left = m - 1`. **Average:** every `left` from `0` to `m - 1` is equally likely, so `cost(m) = (m - 1) + (the sum of cost(left) + cost(m - 1 - left) for each left) / m`. Round the average with `Math.round(value * 100) / 100`.
- **Input:** `n`, a whole number.
- **Output:** `{ balanced, worst, average }` for `n` items.
- **Constraints:** `0 <= n <= 2000`. Fill arrays with loops; do not call a recursive function.
- **Example:**

  ```text
  Input:  recurrenceCosts(7)
  Output: { balanced: 10, worst: 21, average: 13.49 }
  Input:  recurrenceCosts(1)
  Output: { balanced: 0, worst: 0, average: 0 }
  ```

- **Explanation:** Balanced splits cut 7 items into 3 and 3: `6 + 2 + 2 = 10`, because 3 items cost 2. The worst case adds `6 + 5 + 4 + 3 + 2 + 1 = 21`. The average lies between the two.
- **Hints:**
  - **Hint 1:** `cost(m)` needs only smaller sizes, so compute sizes in increasing order and keep every result.
  - **Hint 2:** Start three arrays at `[0]` and push one value per size. The average needs an inner loop over `left`.
  - **Hint 3:** for size from 1 to n: balanced[size] = size - 1 + balanced[l] + balanced[size - 1 - l] with l = floor((size - 1) / 2); worst[size] = size - 1 + worst[size - 1]; total = sum of average[p] + average[size - 1 - p] for p from 0 to size - 1; average[size] = size - 1 + total / size. Return the entries at n, with the average rounded.
- **Starter code:**

  ```js
  function recurrenceCosts(n) {
    // TODO: fill three tables of costs; return { balanced, worst, average }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Worst Order Among All Orders

- **Difficulty:** Medium
- **Concepts:** exhaustive search, building every order with a `used` array, choose-explore-undo, counting comparisons
- **Problem description:** Which input order really is the worst for Lomuto quicksort with a last-item pivot? For tiny sizes you can try every order. Write `exploreOrders(n)`, which builds **every** ordering of the values `1..n` (there are `n!` of them), sorts a copy of each with Lomuto quicksort (last item as pivot) while counting comparisons (one per item tested against the pivot), and reports the extremes. Build the orders with a recursive helper: it tries each value not yet used (a `used` array marks the placed ones), places it, recurses, then takes it back. Return the number of orders, the fewest comparisons, the most, and how many orders reach the most.
- **Input:** `n`, a whole number.
- **Output:** `{ orders, fewest, most, mostCount }`.
- **Constraints:** `0 <= n <= 8`. For `n = 0` there is exactly one order, the empty one. No sorting method.
- **Example:**

  ```text
  Input:  exploreOrders(3)
  Output: { orders: 6, fewest: 2, most: 3, mostCount: 4 }
  Input:  exploreOrders(1)
  Output: { orders: 1, fewest: 0, most: 0, mostCount: 1 }
  ```

- **Explanation:** The orders 123, 132, 213, 231, 312 and 321 cost 3, 2, 3, 3, 2 and 3 comparisons. In 132 and 312 the pivot 2 splits the rest into two one-item sides, so only 2 comparisons are needed. Four of the six orders reach the maximum, 3.
- **Hints:**
  - **Hint 1:** First write a function that returns the comparison count of one given order.
  - **Hint 2:** To build the orders, keep an `order` array and a `used` array. When `order` holds `n` values, test it. Otherwise try every unused value: place it, recurse, remove it.
  - **Hint 3:** build(): if order has n values then cost = comparisons for a copy of order, add 1 to orders, lower fewest if cost is smaller, and for most: a bigger cost sets most = cost and mostCount = 1, an equal cost adds 1 to mostCount; otherwise for value from 1 to n: if not used, mark it, push it, build(), pop it, unmark it.
- **Starter code:**

  ```js
  function exploreOrders(n) {
    // TODO: try every order of 1..n; return { orders, fewest, most, mostCount }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Quickselect by Distance

- **Difficulty:** Medium
- **Concepts:** quickselect with a computed key, a `comesBefore` helper, tie rule, place `k - 1`
- **Problem description:** A map app wants the `k`-th closest stop to your position. Write `kthClosest(items, target, k)`, which returns the `k`-th closest number to `target`. Closer means a smaller `Math.abs(value - target)`. When two numbers are equally far, the **smaller number comes first**. Run quickselect on a copy: a Lomuto partition with the last item as pivot, in a loop that narrows `low` and `high` around place `k - 1`. Replace the test `work[scan] < pivot` with a helper `comesBefore(first, second)` that applies the two rules above.
- **Input:** `items`, a non-empty array of numbers; `target`, a number; `k`, a whole number.
- **Output:** The `k`-th closest value.
- **Constraints:** `1 <= k <= items.length <= 1000`. The input array must not change. No sorting method.
- **Example:**

  ```text
  Input:  kthClosest([10, 4, 7, 15, 1, 9], 8, 3)
  Output: 10
  Input:  kthClosest([10, 4, 7, 15, 1, 9], 8, 5)
  Output: 1
  ```

- **Explanation:** The distances from 8 are 2, 4, 1, 7, 7 and 1. The order is 7 and 9 (both at distance 1, 7 first), then 10, then 4, then 1 and 15 (both at distance 7, 1 first). The third is 10, the fifth is 1.
- **Hints:**
  - **Hint 1:** Quickselect only needs to ask one question about two items: does this one come before the pivot?
  - **Hint 2:** The tie rule makes the order strict, so two different values never tie. Compare distances first, and compare the values only when the distances are equal.
  - **Hint 3:** comesBefore(first, second): firstGap = |first - target|; secondGap = |second - target|; if the gaps differ return firstGap < secondGap; otherwise return first < second. Then place = k - 1; loop while low < high: Lomuto partition with comesBefore; stop if boundary is place; else narrow to the side that holds place.
- **Starter code:**

  ```js
  function kthClosest(items, target, k) {
    // TODO: quickselect on a copy using a comesBefore(first, second) helper
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Instrumented Sorter

- **Difficulty:** Medium
- **Concepts:** a class that measures, pivot rules in one function, error for an unknown rule, comparing rules
- **Problem description:** Write a class `PivotLab` that runs and measures every pivot rule. `new PivotLab(items)` keeps a copy. `measure(rule)` sorts a fresh copy with Lomuto quicksort, where the pivot index of each range `low..high` comes from the rule, and swaps that item to `high` first. The rules: `'first'` (`low`), `'last'` (`high`), `'middle'` (`Math.floor((low + high) / 2)`) and `'median'` (the index of the median of the first, middle and last items; the middle wins a tie, then the first, as in problem 28). It returns `{ comparisons, maxDepth, sorted }`, where `maxDepth` is the deepest nesting of calls on ranges of two or more items (the first such call has depth 1; 0 if none). An unknown rule throws `new Error('Unknown pivot rule: ' + rule)`. `report()` returns `{ first, last, middle, median }` with each rule's comparison count. `bestRule()` returns the rule with the fewest comparisons, ties going to the earlier rule in that order.
- **Input:** `items`, an array of numbers (possibly empty); `rule`, a string.
- **Output:** As described for each method.
- **Constraints:** `0 <= items.length <= 1000`. Measuring must never change the stored items. No sorting method.
- **Example:**

  ```text
  Input:  new PivotLab([1, 2, 3, 4, 5, 6, 7]).report()
  Output: { first: 21, last: 21, middle: 10, median: 10 }
  Input:  new PivotLab([]).bestRule()
  Output: 'first'
  ```

- **Explanation:** On sorted input a first or last pivot costs `6 + 5 + 4 + 3 + 2 + 1 = 21`, while a middle or median pivot splits evenly: `6 + 2 + 2 = 10`. An empty array costs 0 for every rule, so the earliest rule wins.
- **Hints:**
  - **Hint 1:** One helper `chooseIndex(rule, work, low, high)` keeps `measure` short and in one piece.
  - **Hint 2:** Check the rule name at the start of `measure`, so an unknown name is reported even for an empty array. `report` and `bestRule` call `measure`, each time on a fresh copy.
  - **Hint 3:** measure(rule): throw if the rule is not one of the four; work = copy; sortRange(low, high, depth): stop if low >= high; remember the biggest depth; chosen = chooseIndex(...); swap chosen with high; Lomuto loop adding 1 to comparisons per item tested; recurse on both sides with depth + 1. bestRule: start with 'first', replace only when a rule has strictly fewer comparisons.
- **Starter code:**

  ```js
  class PivotLab {
    constructor(items) {
      // TODO: keep a copy of items
    }

    measure(rule) {
      // TODO: return { comparisons, maxDepth, sorted } or throw for an unknown rule
    }

    report() {
      // TODO: return { first, last, middle, median } comparison counts
    }

    bestRule() {
      // TODO: return the rule with the fewest comparisons
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Three-Way Quickselect

- **Difficulty:** Medium
- **Concepts:** three-way partition inside quickselect, equal band, `lessEnd` and `greaterStart`, duplicates and selection together
- **Problem description:** Quickselect with the Lomuto loop is slow on many equal items, just as quicksort is. Write `kthSmallestThreeWay(items, k)`, which finds the `k`-th smallest value (`k = 1` is the smallest) on a copy, with a loop and the three-way partition of problem 34 around the last item of the range `low..high`. Count the partitions. After each partition the equal band `lessEnd..greaterStart` is in its final place. If place `k - 1` lies inside the band, the answer is the pivot. If it lies before `lessEnd`, set `high = lessEnd - 1`; if after `greaterStart`, set `low = greaterStart + 1`. A range of one item is never partitioned: that item is the answer.
- **Input:** `items`, a non-empty array of numbers; `k`, a whole number.
- **Output:** `{ value, partitions }`.
- **Constraints:** `1 <= k <= items.length <= 1000`. The input array must not change. No sorting method.
- **Example:**

  ```text
  Input:  kthSmallestThreeWay([5, 3, 5, 1, 5, 5, 2, 5], 2)
  Output: { value: 2, partitions: 2 }
  Input:  kthSmallestThreeWay([7, 7, 7, 7, 7], 3)
  Output: { value: 7, partitions: 1 }
  ```

- **Explanation:** In the first call the pivot 5 leaves three smaller items, then five 5s. Place 1 lies before the equal band, so the loop continues on `0..2`, where a second partition (pivot 2) puts 2 at index 1. In the second call every item equals the pivot, so one partition settles everything.
- **Hints:**
  - **Hint 1:** This is the loop of problem 38 with the Lomuto partition replaced by the three-way partition.
  - **Hint 2:** Compare `place` with both markers: it can be left of the band, inside it, or right of it.
  - **Hint 3:** place = k - 1; low = 0; high = last index; while low < high: three-way partition low..high around items[high]; add 1 to partitions; if place < lessEnd then high = lessEnd - 1; else if place > greaterStart then low = greaterStart + 1; else return the pivot with the count. After the loop return the item at low.
- **Starter code:**

  ```js
  function kthSmallestThreeWay(items, k) {
    // TODO: loop with a three-way partition on a copy; return { value, partitions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Score Board Analytics

- **Difficulty:** Medium
- **Concepts:** a class built from several partition tools, quickselect, partial sort, boundary pass, error for empty data
- **Problem description:** Build a class `ScoreBoard` for exam scores. `add(score)` stores a score in `this.scores`. `median()` returns the middle score, or the mean of the two middle scores when the count is even, and throws `new Error('No scores yet')` when empty. `topScores(k)` returns the `k` best scores, best first (all of them when `k` is larger, and `[]` for `k = 0`). `countAtLeast(limit)` returns how many scores are at least `limit`, using one boundary pass. Every query works on a **copy**, so `this.scores` keeps its order. Use quickselect to place the median and the cut for the top `k`, and quicksort only the top `k`; use no sorting method.
- **Input:** `score` and `limit`, numbers; `k`, a whole number.
- **Output:** As described for each method.
- **Constraints:** At most 1000 scores.
- **Example:**

  ```text
  Input:  scores added: 72, 90, 55, 90, 81, 67;  board.median()
  Output: 76.5
  Input:  same board;  board.topScores(3)  and  board.countAtLeast(70)
  Output: [90, 90, 81]  and  4
  ```

- **Explanation:** Ascending, the scores read 55, 67, 72, 81, 90, 90, so the middle pair is 72 and 81, with mean 76.5. The three best are 90, 90 and 81. Four scores (72, 81, 90, 90) are at least 70.
- **Hints:**
  - **Hint 1:** Write the tools first: a Lomuto partition, a loop that places one wanted index, and a recursive quicksort of a range. The class methods call them on copies.
  - **Hint 2:** After placing index `p`, everything before it is at most `work[p]` and everything after is at least `work[p]`. The lower middle score is the biggest item before the upper middle place; the top `k` are the items from place `n - k`.
  - **Hint 3:** median: copy; upperPlace = floor(n / 2); place it; if n is odd return that item; otherwise find the biggest item before upperPlace and return the mean of it and the item at upperPlace. topScores: wanted = min(k, n); copy; place index n - wanted; quicksort the range n - wanted .. n - 1; read it from the end.
- **Starter code:**

  ```js
  class ScoreBoard {
    constructor() {
      this.scores = [];
    }

    add(score) {
      // TODO: store the score
    }

    median() {
      // TODO: quickselect on a copy; throw an Error when empty
    }

    topScores(k) {
      // TODO: place the cut, sort only the top k, return best first
    }

    countAtLeast(limit) {
      // TODO: one boundary pass on a copy
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write the Lomuto partition and recursive quicksort without looking at notes.
- [ ] I can write the Hoare partition and say why its recursion keeps the split index.
- [ ] I can explain which inputs cause the worst case and compute `n(n - 1) / 2` comparisons for them.
- [ ] I can choose and implement a pivot rule (middle, median of three, seeded pseudo-random).
- [ ] I can write the three-way partition and explain why `scan` does not move after a swap with `greaterStart`.
- [ ] I can find the kth smallest with quickselect and convert between `k`, place and "kth largest".
- [ ] I can fix a quicksort that loops forever by checking the bounds of its recursive calls.
- [ ] I can solve a partition-only task in one pass with O(1) extra space.
- [ ] I solved at least 40 of the 50 problems without opening the hints.

## Solutions and Explanations

### Solution 01: Sizes of the Two Sides

```js
const assert = require('node:assert/strict');

function sideSizes(low, high, p) {
  const left = p - 1 - low + 1; // low..p-1: last - first + 1
  const right = high - (p + 1) + 1; // p+1..high
  return { left, right };
}

assert.deepEqual(sideSizes(0, 8, 3), { left: 3, right: 5 });
assert.deepEqual(sideSizes(4, 4, 4), { left: 0, right: 0 });
assert.deepEqual(sideSizes(2, 6, 2), { left: 0, right: 4 }); // additional test: pivot at the front
assert.deepEqual(sideSizes(2, 6, 6), { left: 4, right: 0 });
for (let p = 5; p <= 12; p++) {
  const sizes = sideSizes(5, 12, p);
  assert.equal(sizes.left + sizes.right + 1, 12 - 5 + 1); // both sides plus the pivot fill the range
}
console.log('Solution 01: all tests passed');
```

**Approach:** The count of slots from `first` to `last`, both included, is `last - first + 1`. For the left side `first` is `low` and `last` is `p - 1`; for the right side `first` is `p + 1` and `last` is `high`. The code keeps the long form so the rule stays visible; it simplifies to `p - low` and `high - p`. When the pivot sits at an end of the range, the formula gives 0 for that side, which is exactly the "empty range" that the base case `low >= high` must tolerate.

**Dry run:** `sideSizes(0, 8, 3)`.

| Step | Calculation | Value |
|---|---|---|
| left side is `0..2` | `3 - 1 - 0 + 1` | 3 |
| right side is `4..8` | `8 - 4 + 1` | 5 |
| check: sides plus pivot | `3 + 5 + 1` | 9, the size of `0..8` |

**Time complexity:** O(1): two subtractions.

**Space complexity:** O(1) auxiliary: the result object.

**Edge cases:** `p === low` gives `left: 0`; `p === high` gives `right: 0`; a one-item range gives both 0. Because the two sides plus the pivot always fill the range, each side is smaller than the range, so the recursion shrinks.

**Additional test:** `sideSizes(2, 6, 2)` returns `{ left: 0, right: 4 }` (also asserted above).

### Solution 02: Is the Pivot Home

```js
const assert = require('node:assert/strict');

function isPivotHome(items, index) {
  const pivot = items[index];
  for (let left = 0; left < index; left++) {
    if (items[left] > pivot) {
      return false;
    }
  }
  for (let right = index + 1; right < items.length; right++) {
    if (items[right] < pivot) {
      return false;
    }
  }
  return true;
}

assert.equal(isPivotHome([2, 4, 3, 5, 9, 8, 7], 3), true);
assert.equal(isPivotHome([2, 4, 3, 5, 9, 8, 7], 2), false);
assert.equal(isPivotHome([5], 0), true);
assert.equal(isPivotHome([3, 3, 3], 1), true); // additional test: equal items may be on both sides
assert.equal(isPivotHome([1, 2, 0], 0), false); // a smaller item on the right
console.log('Solution 02: all tests passed');
```

**Approach:** "Home" means no item on the left is bigger and no item on the right is smaller. Two loops check exactly that, and the first violation returns `false` at once. Strict tests (`>` on the left, `<` on the right) let equal items sit on either side, as a partition allows.

**Dry run:** `isPivotHome([2, 4, 3, 5, 9, 8, 7], 2)`, pivot `3`.

| Step | Slot checked | Value | Violation? |
|---|---|---|---|
| 1 | left 0 | 2 | no (2 is not bigger than 3) |
| 2 | left 1 | 4 | yes (4 is bigger than 3): `return false` |

**Time complexity:** O(n), where n is `items.length`: every other item is looked at once in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item array is home. An index at either end has one empty side, so only the other loop does work.

**Additional test:** `isPivotHome([3, 3, 3], 1)` is `true` (also asserted above).

### Solution 03: Lomuto Partition

```js
const assert = require('node:assert/strict');

function partitionLast(items) {
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  for (let scan = 0; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

const first = [8, 3, 6, 1, 9, 2, 5];
assert.equal(partitionLast(first), 3);
assert.deepEqual(first, [3, 1, 2, 5, 9, 6, 8]);
const reversed = [3, 2, 1];
assert.equal(partitionLast(reversed), 0);
assert.deepEqual(reversed, [1, 2, 3]);
const single = [7];
assert.equal(partitionLast(single), 0); // additional test: one item
assert.deepEqual(single, [7]);
const ties = [2, 2, 2];
assert.equal(partitionLast(ties), 0); // equal items stay on the right
console.log('Solution 03: all tests passed');
```

**Approach:** Everything before `boundary` is smaller than the pivot, everything from `boundary` up to `scan - 1` is at least as big, and the rest is unexamined. A smaller item found at `scan` is swapped with the first big item at `boundary`, so the small zone grows by one. After the scan, the pivot swaps with `items[boundary]`: that item is a big one, so it can safely go to the end.

**Dry run:** `partitionLast([8, 3, 6, 1, 9, 2, 5])`, pivot `5`.

| `scan` | `items[scan]` | Smaller than 5? | `boundary` afterwards | Array afterwards |
|---|---|---|---|---|
| 0 | 8 | no | 0 | 8 3 6 1 9 2 5 |
| 1 | 3 | yes | 1 | 3 8 6 1 9 2 5 |
| 2 | 6 | no | 1 | 3 8 6 1 9 2 5 |
| 3 | 1 | yes | 2 | 3 1 6 8 9 2 5 |
| 4 | 9 | no | 2 | 3 1 6 8 9 2 5 |
| 5 | 2 | yes | 3 | 3 1 2 8 9 6 5 |
| end | pivot | swap slots 3 and 6 | 3 | 3 1 2 5 9 6 8 |

**Time complexity:** O(n), where n is `items.length`: `n - 1` comparisons and at most `n` swaps.

**Space complexity:** O(1) auxiliary: a few variables.

**Edge cases:** With one item the loop does not run and the pivot swaps with itself. A pivot that is the smallest item leaves `boundary` at 0. Equal items are not smaller, so `[2, 2, 2]` returns 0.

**Additional test:** `partitionLast([2, 2, 2])` returns `0` (also asserted above).

### Solution 04: Where Will the Pivot Land

```js
const assert = require('node:assert/strict');

function landingIndex(items, pivotIndex) {
  const pivot = items[pivotIndex];
  let count = 0;
  for (let index = 0; index < items.length; index++) {
    if (items[index] < pivot) {
      count += 1;
    }
  }
  return count;
}

// Cross-check against a real Lomuto partition around the last item.
function partitionLast(items) {
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  for (let scan = 0; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

assert.equal(landingIndex([7, 2, 9, 4, 3, 8, 5], 6), 3);
assert.equal(landingIndex([4, 4, 4], 0), 0);
assert.equal(landingIndex([10, 30, 20], 2), 1); // additional test: pivot in the middle of the order
assert.equal(landingIndex([5], 0), 0);
for (const data of [[8, 3, 6, 1, 9, 2, 5], [1, 2, 3, 4], [4, 3, 2, 1], [2, 2, 1, 2]]) {
  const predicted = landingIndex(data, data.length - 1);
  assert.equal(partitionLast([...data]), predicted);
}
console.log('Solution 04: all tests passed');
```

**Approach:** After a Lomuto partition the pivot has exactly the strictly smaller items before it, so its index equals how many there are. Counting needs one read-only pass and no swaps. The cross-check at the bottom runs a real partition and confirms the prediction on four arrays.

**Dry run:** `landingIndex([7, 2, 9, 4, 3, 8, 5], 6)`, pivot `5`.

| `index` | `items[index]` | Smaller than 5? | `count` |
|---|---|---|---|
| 0 | 7 | no | 0 |
| 1 | 2 | yes | 1 |
| 2 | 9 | no | 1 |
| 3 | 4 | yes | 2 |
| 4 | 3 | yes | 3 |
| 5 | 8 | no | 3 |
| 6 | 5 | no (equal to itself) | 3 |

**Time complexity:** O(n), where n is `items.length`: one pass.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** All items equal gives 0. The pivot itself is not strictly smaller than itself, so it is not counted. A one-item array gives 0.

**Additional test:** `landingIndex([10, 30, 20], 2)` is `1` (also asserted above).

### Solution 05: Partition a Range

```js
const assert = require('node:assert/strict');

function partitionRange(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

const inside = [9, 9, 4, 7, 2, 5, 9];
assert.equal(partitionRange(inside, 2, 5), 4);
assert.deepEqual(inside, [9, 9, 4, 2, 5, 7, 9]);
const one = [6, 1, 8];
assert.equal(partitionRange(one, 1, 1), 1);
assert.deepEqual(one, [6, 1, 8]);
const whole = [3, 1, 2];
assert.equal(partitionRange(whole, 0, 2), 1); // additional test: the range is the whole array
assert.deepEqual(whole, [1, 2, 3]);
console.log('Solution 05: all tests passed');
```

**Approach:** The loop of problem 03 with `0` replaced by `low` and the last index replaced by `high`. Because the scan and every swap stay between `low` and `high`, nothing outside the range can change.

**Dry run:** `partitionRange([9, 9, 4, 7, 2, 5, 9], 2, 5)`, pivot `5`, `boundary` starts at 2.

| `scan` | `items[scan]` | Smaller than 5? | `boundary` afterwards | Array afterwards |
|---|---|---|---|---|
| 2 | 4 | yes (swap with itself) | 3 | 9 9 4 7 2 5 9 |
| 3 | 7 | no | 3 | 9 9 4 7 2 5 9 |
| 4 | 2 | yes | 4 | 9 9 4 2 7 5 9 |
| end | pivot | swap slots 4 and 5 | 4 | 9 9 4 2 5 7 9 |

**Time complexity:** O(m), where m is the range size `high - low + 1`: `m - 1` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A range with `low === high` has an empty loop and returns `low`. A range that is the whole array behaves as in problem 03.

**Additional test:** `partitionRange([3, 1, 2], 0, 2)` returns `1` and leaves `[1, 2, 3]` (also asserted above).

### Solution 06: Sort a Stretch

```js
const assert = require('node:assert/strict');

function partitionRange(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

function quickSortStretch(items, from, to) {
  if (from >= to) {
    return items;
  }
  const pivotIndex = partitionRange(items, from, to);
  quickSortStretch(items, from, pivotIndex - 1);
  quickSortStretch(items, pivotIndex + 1, to);
  return items;
}

assert.deepEqual(quickSortStretch([9, 8, 5, 3, 7, 2, 1], 2, 5), [9, 8, 2, 3, 5, 7, 1]);
assert.deepEqual(quickSortStretch([3, 1, 2], 1, 0), [3, 1, 2]);
assert.deepEqual(quickSortStretch([5, 1, 4, 2, 3], 0, 4), [1, 2, 3, 4, 5]); // additional test: the whole array
assert.deepEqual(quickSortStretch([], 0, -1), []);
assert.deepEqual(quickSortStretch([6, 5, 4, 3], 2, 3), [6, 5, 3, 4]); // a stretch at the end
console.log('Solution 06: all tests passed');
```

**Approach:** The recursion is quicksort with `from` and `to` in place of `0` and `length - 1`. The base case `from >= to` also covers empty stretches, such as the one that appears when the pivot lands at `from`. Both recursive calls skip the pivot, and the partition never touches slots outside `from..to`, so the rest of the array stays as it was.

**Dry run:** `quickSortStretch([9, 8, 5, 3, 7, 2, 1], 2, 5)`.

| Call | Stretch | Pivot | Pivot ends at | Array afterwards |
|---|---|---|---|---|
| 1 | 2..5 | 2 | 2 | 9 8 2 3 7 5 1 |
| 2 | 2..1 | none | | unchanged (empty) |
| 3 | 3..5 | 5 | 4 | 9 8 2 3 5 7 1 |
| 4 to 6 | 3..3, 5..5 and others | none | | unchanged |

**Time complexity:** O(m log m) on average and O(m²) in the worst case, where m is the stretch length `to - from + 1`.

**Space complexity:** O(log m) auxiliary on average for the call stack, O(m) in the worst case. No second array is created.

**Edge cases:** An empty array, `from > to` and a one-item stretch all return at once. A stretch that ends at the last index works the same as any other.

**Additional test:** `quickSortStretch([5, 1, 4, 2, 3], 0, 4)` sorts the whole array (also asserted above).

### Solution 07: Largest First

```js
const assert = require('node:assert/strict');

function partitionDescending(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] > pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

function sortDescendingRange(items, low, high) {
  if (low >= high) {
    return;
  }
  const pivotIndex = partitionDescending(items, low, high);
  sortDescendingRange(items, low, pivotIndex - 1);
  sortDescendingRange(items, pivotIndex + 1, high);
}

function quickSortDescending(items) {
  sortDescendingRange(items, 0, items.length - 1);
  return items;
}

assert.deepEqual(quickSortDescending([4, 9, 1, 7, 7, 3]), [9, 7, 7, 4, 3, 1]);
assert.deepEqual(quickSortDescending([]), []);
assert.deepEqual(quickSortDescending([-2, 5, -9, 0]), [5, 0, -2, -9]); // additional test: negative numbers
assert.deepEqual(quickSortDescending([1, 2, 3, 4]), [4, 3, 2, 1]);
assert.deepEqual(quickSortDescending([6]), [6]);
console.log('Solution 07: all tests passed');
```

**Approach:** The ascending partition gathers items smaller than the pivot at the front. Flipping the test to `>` gathers items bigger than the pivot instead, so the pivot ends with its bigger items on the left and its smaller ones on the right, which is descending order. The recursion, the base case and the bounds stay the same.

**Dry run:** `quickSortDescending([4, 9, 1, 7, 7, 3])`.

| Range | Pivot | Pivot ends at | Array afterwards |
|---|---|---|---|
| 0..5 | 3 | 4 | 4 9 7 7 3 1 |
| 0..3 | 7 | 1 | 9 7 7 4 3 1 |
| 2..3 | 4 | 3 | 9 7 7 4 3 1 |
| 0..0, 2..2, 5..5 and empty ranges | none | | unchanged |

**Time complexity:** O(n log n) on average, O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(log n) auxiliary on average for the call stack, O(n) in the worst case.

**Edge cases:** An empty array and a one-item array do nothing. Repeated values (the two 7s) are not bigger than the pivot, so they stay together on its right.

**Additional test:** `quickSortDescending([-2, 5, -9, 0])` returns `[5, 0, -2, -9]` (also asserted above).

### Solution 08: Pivot at Any Index

```js
const assert = require('node:assert/strict');

function partitionAt(items, low, high, pivotIndex) {
  const moved = items[pivotIndex];
  items[pivotIndex] = items[high];
  items[high] = moved;
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

const first = [4, 9, 2, 7, 5, 1, 6];
assert.equal(partitionAt(first, 0, 6, 3), 5);
assert.deepEqual(first, [4, 2, 6, 5, 1, 7, 9]);
const second = [1, 2, 3, 4, 5];
assert.equal(partitionAt(second, 0, 4, 2), 2);
assert.deepEqual(second, [1, 2, 3, 4, 5]);
const inner = [8, 3, 6, 1, 9, 2, 5];
assert.equal(partitionAt(inner, 2, 5, 2), 4); // additional test: a range inside the array
assert.deepEqual(inner, [8, 3, 2, 1, 6, 9, 5]);
assert.equal(partitionAt([5], 0, 0, 0), 0);
console.log('Solution 08: all tests passed');
```

**Approach:** The Lomuto loop only knows how to use `items[high]` as the pivot. Swapping the chosen item to `high` first lets the same loop work for any pivot. The item that was at `high` takes the chosen item's old slot, which is inside the range, so the range still holds the same values.

**Dry run:** `partitionAt([4, 9, 2, 7, 5, 1, 6], 0, 6, 3)`.

| Step | `boundary` | Array afterwards |
|---|---|---|
| swap slots 3 and 6 | | 4 9 2 6 5 1 7 |
| `scan` 0: 4 < 7 (swap with itself) | 1 | 4 9 2 6 5 1 7 |
| `scan` 1: 9 not smaller | 1 | 4 9 2 6 5 1 7 |
| `scan` 2: 2 < 7, swap with slot 1 | 2 | 4 2 9 6 5 1 7 |
| `scan` 3: 6 < 7, swap with slot 2 | 3 | 4 2 6 9 5 1 7 |
| `scan` 4: 5 < 7, swap with slot 3 | 4 | 4 2 6 5 9 1 7 |
| `scan` 5: 1 < 7, swap with slot 4 | 5 | 4 2 6 5 1 9 7 |
| end: swap slots 5 and 6 | 5 | 4 2 6 5 1 7 9 |

**Time complexity:** O(m), where m is the range size: one extra swap and `m - 1` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When `pivotIndex === high` the first swap does nothing. A one-item range returns `low`. The result index is the number of items below the pivot, as in problem 04.

**Additional test:** `partitionAt([8, 3, 6, 1, 9, 2, 5], 2, 5, 2)` returns `4` (also asserted above).

### Solution 09: Median of Three Values

```js
const assert = require('node:assert/strict');

function medianOfThree(a, b, c) {
  if ((a <= b && b <= c) || (c <= b && b <= a)) {
    return b;
  }
  if ((b <= a && a <= c) || (c <= a && a <= b)) {
    return a;
  }
  return c;
}

assert.equal(medianOfThree(3, 9, 5), 5);
assert.equal(medianOfThree(2, 2, 7), 2);
assert.equal(medianOfThree(8, 1, 4), 4);
assert.equal(medianOfThree(5, 5, 5), 5);
assert.equal(medianOfThree(1, 2, 3), 2); // additional test: already ordered
assert.equal(medianOfThree(3, 2, 1), 2);
assert.equal(medianOfThree(-1, -5, 0), -1);
console.log('Solution 09: all tests passed');
```

**Approach:** A value is the median when it lies between the other two, whichever way round they are. The first `if` asks that about `b`, the second about `a`. If neither holds, `c` must be the median, so no third test is needed. Using `<=` handles repeated values.

**Dry run:** `medianOfThree(3, 9, 5)`.

| Step | Test | Result |
|---|---|---|
| 1 | `3 <= 9 && 9 <= 5` | false (9 is not at most 5) |
| 2 | `5 <= 9 && 9 <= 3` | false |
| 3 | `9 <= 3 && 3 <= 5` | false (9 is not at most 3) |
| 4 | `5 <= 3 && 3 <= 9` | false (5 is not at most 3) |
| 5 | no test matched | `return c`, which is 5 |

**Time complexity:** O(1): at most eight comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal values give that value, for example `(2, 2, 7)` returns 2. Negative numbers and zero need no special handling.

**Additional test:** `medianOfThree(1, 2, 3)` is `2` (also asserted above).

### Solution 10: Evens First, Boundary Style

```js
const assert = require('node:assert/strict');

function evensFirst(numbers) {
  let boundary = 0;
  for (let scan = 0; scan < numbers.length; scan++) {
    if (numbers[scan] % 2 === 0) {
      const spare = numbers[scan];
      numbers[scan] = numbers[boundary];
      numbers[boundary] = spare;
      boundary += 1;
    }
  }
  return boundary;
}

const mixed = [3, 8, 5, 6, 1, 4];
assert.equal(evensFirst(mixed), 3);
assert.deepEqual(mixed, [8, 6, 4, 3, 1, 5]);
const odds = [7, 9];
assert.equal(evensFirst(odds), 0);
assert.deepEqual(odds, [7, 9]);
const negatives = [-3, -4, 0, 7];
assert.equal(evensFirst(negatives), 2); // additional test: negative evens and zero count as even
assert.deepEqual(negatives, [-4, 0, -3, 7]);
assert.equal(evensFirst([]), 0);
console.log('Solution 10: all tests passed');
```

**Approach:** The boundary marks the first slot that does not hold a confirmed even number. Each even number found by the scan swaps into that slot and pushes the boundary on, so the front always holds only even numbers. Odd numbers are skipped, and they end up behind the boundary. In JavaScript `-4 % 2` is `-0`, and `-0 === 0` is `true`, so negative evens pass the test. `-3 % 2` is `-1`, so negative odds fail it.

**Dry run:** `evensFirst([3, 8, 5, 6, 1, 4])`.

| `scan` | `numbers[scan]` | Even? | `boundary` afterwards | Array afterwards |
|---|---|---|---|---|
| 0 | 3 | no | 0 | 3 8 5 6 1 4 |
| 1 | 8 | yes, swap with slot 0 | 1 | 8 3 5 6 1 4 |
| 2 | 5 | no | 1 | 8 3 5 6 1 4 |
| 3 | 6 | yes, swap with slot 1 | 2 | 8 6 5 3 1 4 |
| 4 | 1 | no | 2 | 8 6 5 3 1 4 |
| 5 | 4 | yes, swap with slot 2 | 3 | 8 6 4 3 1 5 |

**Time complexity:** O(n), where n is `numbers.length`: one pass and at most n swaps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. All even numbers means every swap is a slot with itself. The groups are not stable: the odd numbers 5 and 3 changed their relative order.

**Additional test:** `evensFirst([-3, -4, 0, 7])` returns `2` and leaves `[-4, 0, -3, 7]` (also asserted above).

### Solution 11: Count the Comparisons

```js
const assert = require('node:assert/strict');

function partitionCounted(items) {
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  let comparisons = 0;
  let swaps = 0;
  for (let scan = 0; scan < high; scan++) {
    comparisons += 1;
    if (items[scan] < pivot) {
      if (scan !== boundary) {
        const spare = items[scan];
        items[scan] = items[boundary];
        items[boundary] = spare;
        swaps += 1;
      }
      boundary += 1;
    }
  }
  if (boundary !== high) {
    const spare = items[boundary];
    items[boundary] = items[high];
    items[high] = spare;
    swaps += 1;
  }
  return { pivotIndex: boundary, comparisons, swaps };
}

assert.deepEqual(partitionCounted([8, 3, 6, 1, 9, 2, 5]), { pivotIndex: 3, comparisons: 6, swaps: 4 });
assert.deepEqual(partitionCounted([1, 2, 3, 4]), { pivotIndex: 3, comparisons: 3, swaps: 0 });
assert.deepEqual(partitionCounted([4]), { pivotIndex: 0, comparisons: 0, swaps: 0 }); // additional test: one item
assert.deepEqual(partitionCounted([3, 2, 1]), { pivotIndex: 0, comparisons: 2, swaps: 1 });
assert.deepEqual(partitionCounted([5, 1, 4, 2, 3]), { pivotIndex: 2, comparisons: 4, swaps: 3 });
console.log('Solution 11: all tests passed');
```

**Approach:** The comparison counter goes up once per loop pass, so it always ends at `n - 1`: the data cannot change it. Swaps are counted only when two different slots are exchanged, which is when `scan !== boundary` inside the loop and when `boundary !== high` for the pivot. Those depend on the data: a sorted array has none.

**Dry run:** `partitionCounted([8, 3, 6, 1, 9, 2, 5])`.

| `scan` | `items[scan]` | Smaller than 5? | `comparisons` | `swaps` | `boundary` |
|---|---|---|---|---|---|
| 0 | 8 | no | 1 | 0 | 0 |
| 1 | 3 | yes, `scan !== boundary` | 2 | 1 | 1 |
| 2 | 6 | no | 3 | 1 | 1 |
| 3 | 1 | yes, `scan !== boundary` | 4 | 2 | 2 |
| 4 | 9 | no | 5 | 2 | 2 |
| 5 | 2 | yes, `scan !== boundary` | 6 | 3 | 3 |
| end | pivot | `3 !== 6`, swap | 6 | 4 | 3 |

**Time complexity:** O(n), where n is `items.length`: exactly `n - 1` comparisons and at most `n` swaps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item: no comparisons, no swaps. A sorted array: `n - 1` comparisons and 0 swaps. A reversed array such as `[3, 2, 1]`: the only swap is the pivot's.

**Additional test:** `partitionCounted([4])` returns `{ pivotIndex: 0, comparisons: 0, swaps: 0 }` (also asserted above).

### Solution 12: Fix the Missing Final Swap

```js
const assert = require('node:assert/strict');

function partitionHome(items) {
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  for (let scan = 0; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const moved = items[boundary];
  items[boundary] = items[high];
  items[high] = moved;
  return boundary;
}

function pivotIsHome(items, index) {
  for (let slot = 0; slot < items.length; slot++) {
    if (slot < index && items[slot] > items[index]) return false;
    if (slot > index && items[slot] < items[index]) return false;
  }
  return true;
}

const three = [3, 1, 2];
assert.equal(partitionHome(three), 1);
assert.deepEqual(three, [1, 2, 3]);
const five = [5, 1, 4, 2, 3];
assert.equal(partitionHome(five), 2);
assert.deepEqual(five, [1, 2, 3, 5, 4]);
for (const data of [[9], [2, 1], [4, 4, 4], [6, 5, 4, 3, 2, 1], [1, 6, 2, 5, 3, 4]]) {
  const copy = [...data]; // additional tests: the returned index always holds the pivot, home
  const index = partitionHome(copy);
  assert.equal(copy[index], data[data.length - 1]);
  assert.equal(pivotIsHome(copy, index), true);
}
console.log('Solution 12: all tests passed');
```

**Approach:** The loop only gathers the smaller items, so afterwards the pivot is still in the last slot while `boundary` points at the first big item. Swapping the pivot with `items[boundary]` puts the pivot where the zones meet, and the big item that was there is safe at the end. Without that swap the returned index points at an arbitrary big item, and any recursion on either side then works on the wrong ranges.

**Dry run:** `partitionHome([3, 1, 2])`.

| Step | `scan` / action | `boundary` | Array |
|---|---|---|---|
| start | pivot = 2 | 0 | 3 1 2 |
| loop | `scan` 0: 3 is not smaller | 0 | 3 1 2 |
| loop | `scan` 1: 1 is smaller, swap with slot 0 | 1 | 1 3 2 |
| fix | swap slots 1 and 2 | 1 | 1 2 3 |

**Time complexity:** O(n), where n is `items.length`: one pass and one extra swap.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item: the swap is a slot with itself. When the pivot is the biggest item, `boundary` equals `high` and the swap changes nothing, which is correct. Equal items stay on the pivot's right.

**Additional test:** the loop over five arrays checks that the item at the returned index is the old last item and that nothing on either side breaks the rule (also asserted above).

### Solution 13: Fix the Endless Recursion

```js
const assert = require('node:assert/strict');

function partitionForSafeSort(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

function quickSortSafe(items, low, high) {
  if (low >= high) {
    return items;
  }
  const pivotIndex = partitionForSafeSort(items, low, high);
  quickSortSafe(items, low, pivotIndex - 1);
  quickSortSafe(items, pivotIndex + 1, high);
  return items;
}

assert.deepEqual(quickSortSafe([3, 1, 2], 0, 2), [1, 2, 3]);
assert.deepEqual(quickSortSafe([], 0, -1), []);
assert.deepEqual(quickSortSafe([2, 1], 0, 1), [1, 2]); // additional test: pivot lands at low
assert.deepEqual(quickSortSafe([5, 4, 3, 2, 1], 0, 4), [1, 2, 3, 4, 5]);
assert.deepEqual(quickSortSafe([2, 2, 2], 0, 2), [2, 2, 2]);
console.log('Solution 13: all tests passed');
```

**Approach:** Two repairs. First, `low === high` became `low >= high`: when the pivot lands at the first or last slot of a range, one recursive call receives an empty range (`high` smaller than `low`), and `===` never stops it. Second, the right-hand call started at `pivotIndex` instead of `pivotIndex + 1`. The pivot is already home, so including it can hand the same range back (when the pivot lands at `low`), and the calls then repeat forever.

**Dry run:** `quickSortSafe([2, 1], 0, 1)`, fixed version.

| Call | `low`, `high` | Action | Array afterwards |
|---|---|---|---|
| 1 | 0, 1 | pivot 1 lands at 0 | 1 2 |
| 2 | 0, -1 | `low >= high`: return | 1 2 |
| 3 | 1, 1 | `low >= high`: return | 1 2 |

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is the range size.

**Space complexity:** O(log n) auxiliary on average for the call stack, O(n) in the worst case.

**Edge cases:** An empty array is called with `high = -1` and returns at once. Equal items do not loop, because each call excludes its pivot.

**Additional test:** `quickSortSafe([2, 1], 0, 1)` returns `[1, 2]`; with the original code this call overflowed the stack (also asserted above).

### Solution 14: Trace the Partition

```js
const assert = require('node:assert/strict');

function partitionTrace(items) {
  const trace = [];
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  for (let scan = 0; scan < high; scan++) {
    if (items[scan] < pivot) {
      if (scan !== boundary) {
        const spare = items[scan];
        items[scan] = items[boundary];
        items[boundary] = spare;
        trace.push(items.join(' '));
      }
      boundary += 1;
    }
  }
  if (boundary !== high) {
    const spare = items[boundary];
    items[boundary] = items[high];
    items[high] = spare;
    trace.push(items.join(' '));
  }
  return trace;
}

assert.deepEqual(partitionTrace([8, 3, 6, 1, 9, 2, 5]), ['3 8 6 1 9 2 5', '3 1 6 8 9 2 5', '3 1 2 8 9 6 5', '3 1 2 5 9 6 8']);
assert.deepEqual(partitionTrace([1, 2, 3]), []);
assert.deepEqual(partitionTrace([3, 2, 1]), ['1 2 3']);
assert.deepEqual(partitionTrace([4, 9, 2, 7, 5, 1, 6]), ['4 2 9 7 5 1 6', '4 2 5 7 9 1 6', '4 2 5 1 9 7 6', '4 2 5 1 6 7 9']); // additional test
assert.deepEqual(partitionTrace([7]), []);
console.log('Solution 14: all tests passed');
```

**Approach:** The Lomuto loop, with a list that receives `items.join(' ')` after every swap that exchanges two different slots. The `scan !== boundary` and `boundary !== high` checks keep harmless self-swaps out of the trace. The strings give a readable record of how the small zone grows, so you can compare it with a hand trace.

**Dry run:** `partitionTrace([8, 3, 6, 1, 9, 2, 5])`.

| `scan` | `items[scan]` | Event | Snapshot pushed |
|---|---|---|---|
| 0 | 8 | not smaller | none |
| 1 | 3 | swap with slot 0 | `3 8 6 1 9 2 5` |
| 2 | 6 | not smaller | none |
| 3 | 1 | swap with slot 1 | `3 1 6 8 9 2 5` |
| 4 | 9 | not smaller | none |
| 5 | 2 | swap with slot 2 | `3 1 2 8 9 6 5` |
| end | pivot 5 | swap slots 3 and 6 | `3 1 2 5 9 6 8` |

**Time complexity:** O(n²) in the worst case, where n is `items.length`: the pass is O(n), but each snapshot costs O(n) to build and there can be about n of them. Without the trace the partition is O(n).

**Space complexity:** O(n²) for the trace itself in the worst case (about n strings of length n), O(1) auxiliary otherwise.

**Edge cases:** A sorted array and a one-item array return `[]`. If only the pivot moves, the trace has one entry.

**Additional test:** `partitionTrace([4, 9, 2, 7, 5, 1, 6])` returns four snapshots (also asserted above).

### Solution 15: Count the Partition Calls

```js
const assert = require('node:assert/strict');

function countPartitionCalls(items) {
  const copy = [...items];
  let count = 0;

  function partition(low, high) {
    const pivot = copy[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (copy[scan] < pivot) {
        const spare = copy[scan];
        copy[scan] = copy[boundary];
        copy[boundary] = spare;
        boundary += 1;
      }
    }
    const spare = copy[boundary];
    copy[boundary] = copy[high];
    copy[high] = spare;
    return boundary;
  }

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    count += 1;
    const pivotIndex = partition(low, high);
    sortRange(low, pivotIndex - 1);
    sortRange(pivotIndex + 1, high);
  }

  sortRange(0, copy.length - 1);
  return count;
}

assert.equal(countPartitionCalls([1, 2, 3, 4, 5]), 4);
assert.equal(countPartitionCalls([4, 6, 2, 7, 1, 3, 5]), 4);
assert.equal(countPartitionCalls([]), 0);
assert.equal(countPartitionCalls([9, 4, 7, 1, 8, 2, 6, 3, 5]), 5); // additional test
assert.equal(countPartitionCalls([3, 3, 3, 3]), 3);
const original = [2, 1, 3];
countPartitionCalls(original);
assert.deepEqual(original, [2, 1, 3]);
console.log('Solution 15: all tests passed');
```

**Approach:** The counter sits right after the base-case check, so only ranges of two or more items add to it. Sorting a copy leaves the caller's array alone. The count depends on how balanced the splits are: a sorted array of `n` items needs `n - 1` partitions, while balanced splits need fewer, because many ranges shrink to single items without a partition.

**Dry run:** `countPartitionCalls([4, 6, 2, 7, 1, 3, 5])`.

| Range | Result | `count` | Array afterwards |
|---|---|---|---|
| 0..6 | partition, pivot 5 lands at 4 | 1 | 4 2 1 3 5 7 6 |
| 0..3 | partition, pivot 3 lands at 2 | 2 | 2 1 3 4 5 7 6 |
| 0..1 | partition, pivot 1 lands at 0 | 3 | 1 2 3 4 5 7 6 |
| 0..-1, 1..1, 3..3 | base case | 3 | unchanged |
| 5..6 | partition, pivot 6 lands at 5 | 4 | 1 2 3 4 5 6 7 |
| 5..4, 6..6 | base case | 4 | unchanged |

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) for the copy, plus O(log n) average call stack. Counting itself needs O(1).

**Edge cases:** An empty or one-item array gives 0. All-equal arrays of `n` items give `n - 1`, like sorted arrays, because every split is lopsided.

**Additional test:** `countPartitionCalls([9, 4, 7, 1, 8, 2, 6, 3, 5])` is `5` (also asserted above).

### Solution 16: Fewer Swaps for Negatives First

```js
const assert = require('node:assert/strict');

function negativesFirstSwapCounts(numbers) {
  const boundaryCopy = [...numbers];
  let boundary = 0;
  let boundarySwaps = 0;
  for (let scan = 0; scan < boundaryCopy.length; scan++) {
    if (boundaryCopy[scan] < 0) {
      if (scan !== boundary) {
        const spare = boundaryCopy[scan];
        boundaryCopy[scan] = boundaryCopy[boundary];
        boundaryCopy[boundary] = spare;
        boundarySwaps += 1;
      }
      boundary += 1;
    }
  }

  const endsCopy = [...numbers];
  let left = 0;
  let right = endsCopy.length - 1;
  let twoEndedSwaps = 0;
  while (left < right) {
    if (endsCopy[left] < 0) {
      left += 1;
    } else if (endsCopy[right] >= 0) {
      right -= 1;
    } else {
      const spare = endsCopy[left];
      endsCopy[left] = endsCopy[right];
      endsCopy[right] = spare;
      twoEndedSwaps += 1;
      left += 1;
      right -= 1;
    }
  }
  return { boundary: boundarySwaps, twoEnded: twoEndedSwaps };
}

assert.deepEqual(negativesFirstSwapCounts([4, -1, 5, -2, 6, -3]), { boundary: 3, twoEnded: 2 });
assert.deepEqual(negativesFirstSwapCounts([5, -1, -2, -3, -4, 6]), { boundary: 4, twoEnded: 1 });
assert.deepEqual(negativesFirstSwapCounts([]), { boundary: 0, twoEnded: 0 }); // additional test: empty array
assert.deepEqual(negativesFirstSwapCounts([-1, -2, 3, 4]), { boundary: 0, twoEnded: 0 });
assert.deepEqual(negativesFirstSwapCounts([1, 2, -3, -4]), { boundary: 2, twoEnded: 2 });
const original = [5, -1, 6];
negativesFirstSwapCounts(original);
assert.deepEqual(original, [5, -1, 6]);
console.log('Solution 16: all tests passed');
```

**Approach:** The boundary style swaps every negative number that sits behind a non-negative one into the next front slot, so it pays one swap for each such negative. The two-ended style finds a non-negative number on the left and a negative number on the right and fixes both with one swap, so it pays only for pairs that are really out of place. Both work on copies, so the caller's array is untouched. Both are partitions and both are unstable.

**Dry run (two-ended style):** `[5, -1, -2, -3, -4, 6]`.

| Step | `left`, `right` | Action | Array | `twoEndedSwaps` |
|---|---|---|---|---|
| 1 | 0, 5 | `6 >= 0`, so `right` moves | 5 -1 -2 -3 -4 6 | 0 |
| 2 | 0, 4 | `5` is not negative, `-4` is: swap, both move | -4 -1 -2 -3 5 6 | 1 |
| 3 | 1, 3 | `-1` is negative, `left` moves | -4 -1 -2 -3 5 6 | 1 |
| 4 | 2, 3 | `-2` is negative, `left` moves | -4 -1 -2 -3 5 6 | 1 |
| end | 3, 3 | `left < right` is false | -4 -1 -2 -3 5 6 | 1 |

**Time complexity:** O(n), where n is `numbers.length`: each style passes over the array once.

**Space complexity:** O(n) for the two copies; each partition by itself needs O(1) auxiliary space.

**Edge cases:** An empty array and an already partitioned array need no swaps. Zero is not negative, so `[0, -1]` needs a swap in both styles.

**Additional test:** `negativesFirstSwapCounts([])` returns `{ boundary: 0, twoEnded: 0 }` (also asserted above).

### Solution 17: Quicksort by Key

```js
const assert = require('node:assert/strict');

function sortByKeyRange(items, getKey, low, high) {
  if (low >= high) {
    return;
  }
  const pivotKey = getKey(items[high]);
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (getKey(items[scan]) < pivotKey) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const moved = items[boundary];
  items[boundary] = items[high];
  items[high] = moved;
  sortByKeyRange(items, getKey, low, boundary - 1);
  sortByKeyRange(items, getKey, boundary + 1, high);
}

function quickSortByKey(items, getKey) {
  sortByKeyRange(items, getKey, 0, items.length - 1);
  return items;
}

assert.deepEqual(quickSortByKey(['pear', 'fig', 'banana', 'apple'], (word) => word.length), ['fig', 'pear', 'apple', 'banana']);
const people = [{ name: 'Cy', age: 31 }, { name: 'Ana', age: 25 }];
assert.deepEqual(quickSortByKey(people, (person) => person.age), [{ name: 'Ana', age: 25 }, { name: 'Cy', age: 31 }]);
assert.deepEqual(quickSortByKey(['b', 'c', 'a'], (letter) => letter), ['a', 'b', 'c']); // additional test: string keys
assert.deepEqual(quickSortByKey([], (item) => item), []);
const ties = quickSortByKey([{ k: 2 }, { k: 1 }, { k: 2 }, { k: 1 }], (item) => item.k);
assert.deepEqual(ties.map((item) => item.k), [1, 1, 2, 2]); // equal keys end up together
console.log('Solution 17: all tests passed');
```

**Approach:** Quicksort never needs the items themselves, only the answer to "does this item come before the pivot?". Replacing each comparison with a comparison of keys sorts any kind of item by any rule. The pivot's key is computed once before the scan, instead of once per comparison.

**Dry run:** `quickSortByKey(['pear', 'fig', 'banana', 'apple'], word => word.length)`, keys 4, 3, 6, 5.

| Range | Pivot (key) | Moves | Array afterwards |
|---|---|---|---|
| 0..3 | apple (5) | pear and fig have smaller keys (swaps with themselves); banana does not; pivot swaps with banana's slot | pear fig apple banana |
| 0..1 | fig (3) | pear's key 4 is not smaller; pivot swaps to slot 0 | fig pear apple banana |
| 0..-1, 1..1, 3..3 | none | base case | unchanged |

**Time complexity:** O(n log n) comparisons on average and O(n²) in the worst case, where n is `items.length`, plus one `getKey` call per comparison.

**Space complexity:** O(log n) auxiliary on average for the call stack, O(n) in the worst case.

**Edge cases:** An empty array returns an empty array. Items with equal keys end up next to each other, but their relative order may change (quicksort is not stable).

**Additional test:** `quickSortByKey(['b', 'c', 'a'], letter => letter)` returns `['a', 'b', 'c']` (also asserted above).

### Solution 18: Log the Calls

```js
const assert = require('node:assert/strict');

function quickSortCallLog(items) {
  const copy = [...items];
  const log = [];

  function partition(low, high) {
    const pivot = copy[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (copy[scan] < pivot) {
        const spare = copy[scan];
        copy[scan] = copy[boundary];
        copy[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = copy[boundary];
    copy[boundary] = copy[high];
    copy[high] = moved;
    return boundary;
  }

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    log.push('sort ' + low + '..' + high + ' pivot ' + copy[high]);
    const pivotIndex = partition(low, high);
    sortRange(low, pivotIndex - 1);
    sortRange(pivotIndex + 1, high);
  }

  sortRange(0, copy.length - 1);
  return log;
}

assert.deepEqual(quickSortCallLog([2, 1]), ['sort 0..1 pivot 1']);
assert.deepEqual(quickSortCallLog([9, 4, 7, 1, 8, 2, 6, 3, 5]), [
  'sort 0..8 pivot 5',
  'sort 0..3 pivot 3',
  'sort 0..1 pivot 2',
  'sort 5..8 pivot 8',
  'sort 5..6 pivot 6',
]);
assert.deepEqual(quickSortCallLog([]), []); // additional test: nothing to log
assert.deepEqual(quickSortCallLog([1, 2, 3]), ['sort 0..2 pivot 3', 'sort 0..1 pivot 2']);
const original = [3, 1, 2];
quickSortCallLog(original);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 18: all tests passed');
```

**Approach:** The line is pushed when a call starts, after the base-case check and before the partition, so the pivot value is read while the pivot is still the last item of its range. Because each call finishes `sortRange(low, ...)` completely before `sortRange(..., high)` begins, the log lists a whole left side before any of the right side: a depth-first walk of the recursion tree.

**Dry run:** `quickSortCallLog([9, 4, 7, 1, 8, 2, 6, 3, 5])`.

| Call | Line pushed | Pivot lands at | Array afterwards |
|---|---|---|---|
| 1 | `sort 0..8 pivot 5` | 4 | 4 1 2 3 5 7 6 9 8 |
| 2 | `sort 0..3 pivot 3` | 2 | 1 2 3 4 5 7 6 9 8 |
| 3 | `sort 0..1 pivot 2` | 1 | 1 2 3 4 5 7 6 9 8 |
| 4 | `sort 5..8 pivot 8` | 7 | 1 2 3 4 5 7 6 8 9 |
| 5 | `sort 5..6 pivot 6` | 5 | 1 2 3 4 5 6 7 8 9 |

Calls on single-item or empty ranges (`0..0`, `0..-1`, `3..3`, `5..4` and others) return at the base case and are not logged.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`, plus the cost of building the log lines.

**Space complexity:** O(n) for the copy, plus the log (at most `n - 1` lines) and the call stack.

**Edge cases:** An empty array and a one-item array give an empty log. A sorted array of 3 items gives 2 lines, one for each pivot that is the biggest of its range.

**Additional test:** `quickSortCallLog([])` returns `[]` (also asserted above).

### Solution 19: Verify a Sort Result

```js
const assert = require('node:assert/strict');

function verifySortResult(original, result) {
  if (original.length !== result.length) {
    return false;
  }
  for (let index = 1; index < result.length; index++) {
    if (result[index - 1] > result[index]) {
      return false;
    }
  }
  const counts = new Map();
  for (const value of original) {
    counts.set(value, (counts.get(value) || 0) + 1);
  }
  for (const value of result) {
    const remaining = counts.get(value);
    if (!remaining) {
      return false;
    }
    counts.set(value, remaining - 1);
  }
  return true;
}

assert.equal(verifySortResult([3, 1, 2], [1, 2, 3]), true);
assert.equal(verifySortResult([3, 1, 2], [1, 3, 2]), false);
assert.equal(verifySortResult([3, 1, 2], [1, 2, 2]), false);
assert.equal(verifySortResult([], []), true);
assert.equal(verifySortResult([2, 2, 1], [1, 2, 2]), true); // additional test: repeated values
assert.equal(verifySortResult([1, 2], [1, 2, 2]), false);
const kept = [3, 1, 2];
verifySortResult(kept, [1, 2, 3]);
assert.deepEqual(kept, [3, 1, 2]);
console.log('Solution 19: all tests passed');
```

**Approach:** Two independent facts make a correct sort. Neighbours in order proves the result is ascending. The `Map` of counts proves it holds the same multiset: every value of the result uses up one of the original's copies, and a value that is missing or already used up means the arrays differ. If the lengths match and no value fails, every original value was used exactly once. A result that is in order but has the wrong items passes the first check and fails the second, and the other way round.

**Dry run:** `verifySortResult([3, 1, 2], [1, 2, 2])`.

| Step | Check | Outcome |
|---|---|---|
| 1 | lengths 3 and 3 | equal, continue |
| 2 | neighbours `1 <= 2 <= 2` | ascending, continue |
| 3 | counts from original | `{3: 1, 1: 1, 2: 1}` |
| 4 | value 1 | count 1, becomes 0 |
| 5 | value 2 | count 1, becomes 0 |
| 6 | value 2 again | count 0, `return false` |

**Time complexity:** O(n), where n is the array length: two passes and a `Map` with O(1) average operations.

**Space complexity:** O(k) auxiliary for the `Map`, where k is the number of distinct values (at most n).

**Edge cases:** Two empty arrays pass. Arrays of different lengths fail at once. Repeated values need counts, which is why a plain "is every value present" check is not enough.

**Additional test:** `verifySortResult([2, 2, 1], [1, 2, 2])` is `true` (also asserted above).

### Solution 20: Most Balanced Pivot

```js
const assert = require('node:assert/strict');

function mostBalancedIndex(items) {
  let bestIndex = 0;
  let bestGap = Infinity;
  for (let candidate = 0; candidate < items.length; candidate++) {
    let smaller = 0;
    for (let other = 0; other < items.length; other++) {
      if (items[other] < items[candidate]) {
        smaller += 1;
      }
    }
    const gap = Math.abs(smaller - (items.length - 1 - smaller));
    if (gap < bestGap) {
      bestGap = gap;
      bestIndex = candidate;
    }
  }
  return bestIndex;
}

assert.equal(mostBalancedIndex([7, 2, 9, 4, 3, 8, 5]), 6);
assert.equal(mostBalancedIndex([1, 2, 3, 4]), 1);
assert.equal(mostBalancedIndex([3, 1, 2]), 2); // additional test: the median is in the last slot
assert.equal(mostBalancedIndex([9]), 0);
assert.equal(mostBalancedIndex([5, 5, 5]), 0); // no item is smaller, every gap is the same
console.log('Solution 20: all tests passed');
```

**Approach:** For each candidate, one inner loop counts the strictly smaller items, which is where Lomuto would place it. The other side holds `n - 1 - smaller` items. The gap between the sides measures how lopsided the split is, and the strict `gap < bestGap` keeps the first (lowest-index) candidate among ties. The winner is the median of the array, which is why quicksort implementations try to pick a pivot near it.

**Dry run:** `mostBalancedIndex([1, 2, 3, 4])`.

| `candidate` | Value | `smaller` | Other side | `gap` | `bestIndex` afterwards |
|---|---|---|---|---|---|
| 0 | 1 | 0 | 3 | 3 | 0 |
| 1 | 2 | 1 | 2 | 1 | 1 |
| 2 | 3 | 2 | 1 | 1 | 1 (tie, not less) |
| 3 | 4 | 3 | 0 | 3 | 1 |

**Time complexity:** O(n²), where n is `items.length`: n candidates, each counted with an n-item scan. (Quickselect in problem 30 finds the median in about O(n).)

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item has gap 0. Equal items all have the same count of smaller items, so the first index wins.

**Additional test:** `mostBalancedIndex([3, 1, 2])` is `2` (also asserted above).

### Solution 21: Hoare Partition

```js
const assert = require('node:assert/strict');

function hoareSplit(items) {
  const pivot = items[Math.floor((items.length - 1) / 2)];
  let left = -1;
  let right = items.length;
  while (true) {
    do {
      left += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
  }
}

const small = [3, 1, 2];
assert.equal(hoareSplit(small), 0);
assert.deepEqual(small, [1, 3, 2]);
const reversed = [5, 4, 3, 2, 1];
assert.equal(hoareSplit(reversed), 2);
assert.deepEqual(reversed, [1, 2, 3, 4, 5]);
assert.equal(hoareSplit([4]), 0);
assert.equal(hoareSplit([5, 5]), 0); // additional test: equal items still split the range
for (const data of [[6, 2, 9, 5, 8, 1, 7], [2, 1], [1, 2, 3, 4], [4, 4, 1, 4, 4], [9, 8, 7, 1]]) {
  const work = [...data];
  const pivot = data[Math.floor((data.length - 1) / 2)];
  const split = hoareSplit(work);
  assert.ok(split >= 0 && split < data.length);
  for (let index = 0; index < work.length; index++) {
    if (index <= split) assert.ok(work[index] <= pivot);
    else assert.ok(work[index] >= pivot);
  }
}
console.log('Solution 21: all tests passed');
```

**Approach:** `left` and `right` start just outside the range, so each `do ... while` first moves its pointer and then tests. `left` stops at an item that is not smaller than the pivot, `right` at an item that is not bigger. If the pointers have not crossed, those two items are on the wrong sides and are swapped. When they meet or cross, everything up to `right` is at most the pivot and everything after is at least the pivot, so `right` is the split index. The loop is `while (true)` and ends through its `return`.

**Dry run:** `hoareSplit([5, 4, 3, 2, 1])`, pivot value `3` (the middle item).

| Round | `left` stops at | `right` stops at | Action | Array afterwards |
|---|---|---|---|---|
| 1 | 0 (5 is not smaller than 3) | 4 (1 is not bigger than 3) | swap slots 0 and 4 | 1 4 3 2 5 |
| 2 | 1 (4) | 3 (2) | swap slots 1 and 3 | 1 2 3 4 5 |
| 3 | 2 (3 is not smaller than 3) | 2 (3 is not bigger than 3) | `left >= right`: return 2 | 1 2 3 4 5 |

**Time complexity:** O(n), where n is `items.length`: the two pointers together cross each item at most once (plus a couple of overshoot tests).

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item: both pointers stop at index 0 and the function returns 0. Equal items: both pointers stop on each one, swap them and meet near the middle. The split index is always less than the last index when there are two or more items, so the recursion on `low..split` and `split+1..high` always shrinks.

**Additional test:** `hoareSplit([5, 5])` returns `0` (also asserted above).

### Solution 22: Partition Scrambles Ties

```js
const assert = require('node:assert/strict');

function namesByScore(list) {
  const groups = new Map();
  for (const record of list) {
    if (!groups.has(record.score)) {
      groups.set(record.score, []);
    }
    groups.get(record.score).push(record.name);
  }
  return groups;
}

function orderAfterPartition(records, pivotScore) {
  const work = [...records];
  let boundary = 0;
  for (let scan = 0; scan < work.length; scan++) {
    if (work[scan].score < pivotScore) {
      const spare = work[scan];
      work[scan] = work[boundary];
      work[boundary] = spare;
      boundary += 1;
    }
  }
  const before = namesByScore(records);
  const after = namesByScore(work);
  let stable = true;
  for (const [score, names] of before) {
    if (names.join(',') !== after.get(score).join(',')) {
      stable = false;
    }
  }
  return { names: work.map((record) => record.name), stable };
}

const class1 = [
  { name: 'Ana', score: 3 },
  { name: 'Ben', score: 8 },
  { name: 'Cy', score: 3 },
  { name: 'Dee', score: 8 },
  { name: 'Eli', score: 1 },
];
assert.deepEqual(orderAfterPartition(class1, 5), { names: ['Ana', 'Cy', 'Eli', 'Dee', 'Ben'], stable: false });
assert.deepEqual(orderAfterPartition([{ name: 'Al', score: 1 }, { name: 'Bo', score: 9 }], 5), { names: ['Al', 'Bo'], stable: true });
assert.deepEqual(orderAfterPartition([], 5), { names: [], stable: true }); // additional test: no records
assert.deepEqual(class1.map((record) => record.name), ['Ana', 'Ben', 'Cy', 'Dee', 'Eli']); // the input is unchanged
console.log('Solution 22: all tests passed');
```

**Approach:** The partition is the boundary loop on a copy. To detect instability, two `Map`s list, for each score, the names in the original order and in the new order. If any score's list changed, two equal-score students traded places. Eli's swap is the cause: the 1 jumps over Ben (8) and Dee (8) into the front zone, and the item it replaces, Ben, lands behind Dee.

**Dry run:** `orderAfterPartition(class1, 5)` (partition part, `boundary` starts at 0).

| `scan` | Record | Below 5? | `boundary` afterwards | Names in the copy |
|---|---|---|---|---|
| 0 | Ana 3 | yes (swap with itself) | 1 | Ana Ben Cy Dee Eli |
| 1 | Ben 8 | no | 1 | Ana Ben Cy Dee Eli |
| 2 | Cy 3 | yes, swap with slot 1 | 2 | Ana Cy Ben Dee Eli |
| 3 | Dee 8 | no | 2 | Ana Cy Ben Dee Eli |
| 4 | Eli 1 | yes, swap with slot 2 | 3 | Ana Cy Eli Dee Ben |

The score-8 list changed from `Ben,Dee` to `Dee,Ben`, so `stable` is `false`.

**Time complexity:** O(n), where n is `records.length`: the partition, two grouping passes and the comparison are each linear.

**Space complexity:** O(n) auxiliary for the copy and the two maps.

**Edge cases:** No records: nothing to compare, so `stable` stays `true`. A partition that moves only items with unique scores cannot reveal instability, as in the second example.

**Additional test:** `orderAfterPartition([], 5)` returns `{ names: [], stable: true }` (also asserted above).

### Solution 23: Stable Partition with Extra Space

```js
const assert = require('node:assert/strict');

function stablePartitionRecords(records, passMark) {
  const passed = [];
  const others = [];
  for (const record of records) {
    if (record.score >= passMark) {
      passed.push(record);
    } else {
      others.push(record);
    }
  }
  return [...passed, ...others];
}

const class1 = [
  { name: 'Ana', score: 3 },
  { name: 'Ben', score: 8 },
  { name: 'Cy', score: 3 },
  { name: 'Dee', score: 8 },
  { name: 'Eli', score: 1 },
];
const result = stablePartitionRecords(class1, 5);
assert.deepEqual(result.map((record) => record.name), ['Ben', 'Dee', 'Ana', 'Cy', 'Eli']);
assert.deepEqual(stablePartitionRecords([], 5), []);
assert.equal(result[0], class1[1]); // additional test: the very same record objects come back
assert.deepEqual(class1.map((record) => record.name), ['Ana', 'Ben', 'Cy', 'Dee', 'Eli']); // the input is unchanged
assert.deepEqual(stablePartitionRecords(class1, 0).map((record) => record.name), ['Ana', 'Ben', 'Cy', 'Dee', 'Eli']);
console.log('Solution 23: all tests passed');
```

**Approach:** A stable partition must keep the order inside each group, and the cheap way to do that is to stop swapping and instead copy each record, in order, into one of two lists. The two lists are joined with the passing group first. The cost of keeping the order is the second array: O(n) extra space, where the swap-based partition of problem 22 needs O(1).

**Dry run:** `stablePartitionRecords(class1, 5)`.

| Record | Score at least 5? | `passed` afterwards | `others` afterwards |
|---|---|---|---|
| Ana 3 | no | (empty) | Ana |
| Ben 8 | yes | Ben | Ana |
| Cy 3 | no | Ben | Ana, Cy |
| Dee 8 | yes | Ben, Dee | Ana, Cy |
| Eli 1 | no | Ben, Dee | Ana, Cy, Eli |

Joined: Ben, Dee, Ana, Cy, Eli.

**Time complexity:** O(n), where n is `records.length`: one pass and one join.

**Space complexity:** O(n) auxiliary for the two lists and the result.

**Edge cases:** An empty list returns an empty list. A pass mark that every record meets returns the records in their original order.

**Additional test:** `result[0]` is the same object as `class1[1]`, so no record was copied or changed (also asserted above).

### Solution 24: Count Every Comparison

```js
const assert = require('node:assert/strict');

function quickSortComparisons(items) {
  const copy = [...items];
  let total = 0;

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = copy[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      total += 1;
      if (copy[scan] < pivot) {
        const spare = copy[scan];
        copy[scan] = copy[boundary];
        copy[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = copy[boundary];
    copy[boundary] = copy[high];
    copy[high] = moved;
    sortRange(low, boundary - 1);
    sortRange(boundary + 1, high);
  }

  sortRange(0, copy.length - 1);
  return total;
}

assert.equal(quickSortComparisons([9, 4, 7, 1, 8, 2, 6, 3, 5]), 16);
assert.equal(quickSortComparisons([1, 2, 3, 4, 5]), 10);
assert.equal(quickSortComparisons([]), 0);
assert.equal(quickSortComparisons([2, 2, 2, 2]), 6); // additional test: equal items are a worst case
assert.equal(quickSortComparisons([5, 4, 3, 2, 1]), 10);
const original = [3, 1, 2];
assert.equal(quickSortComparisons(original), 2);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 24: all tests passed');
```

**Approach:** `total` lives in the outer function, so every recursive call adds to the same number. The counter is incremented once per loop pass, exactly the `m - 1` tests of each partition. The sort runs on a copy, because the question is about cost, not about changing the caller's data.

**Dry run:** `quickSortComparisons([9, 4, 7, 1, 8, 2, 6, 3, 5])`.

| Range | Items | Comparisons in this partition | `total` afterwards |
|---|---|---|---|
| 0..8 | 9 | 8 | 8 |
| 0..3 | 4 | 3 | 11 |
| 0..1 | 2 | 1 | 12 |
| 5..8 | 4 | 3 | 15 |
| 5..6 | 2 | 1 | 16 |

All other calls are on one-item or empty ranges and cost nothing.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`: the answer is the same number the algorithm spends.

**Space complexity:** O(n) for the copy, plus the call stack, which is O(log n) on average and O(n) in the worst case.

**Edge cases:** An empty or one-item array costs 0. Sorted, reversed and all-equal arrays of `n` items cost `n(n - 1) / 2`.

**Additional test:** `quickSortComparisons([2, 2, 2, 2])` is `6`, which is `4 * 3 / 2` (also asserted above).

### Solution 25: Worst Case on Sorted Input

```js
const assert = require('node:assert/strict');

function worstCaseReport(n) {
  const items = [];
  for (let value = 1; value <= n; value++) {
    items.push(value);
  }
  let comparisons = 0;
  let depth = 0;

  function sortRange(low, high, level) {
    if (low >= high) {
      return;
    }
    if (level > depth) {
      depth = level;
    }
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      comparisons += 1;
      if (items[scan] < pivot) {
        const spare = items[scan];
        items[scan] = items[boundary];
        items[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = items[boundary];
    items[boundary] = items[high];
    items[high] = moved;
    sortRange(low, boundary - 1, level + 1);
    sortRange(boundary + 1, high, level + 1);
  }

  sortRange(0, n - 1, 1);
  return { comparisons, depth, matchesFormula: comparisons === (n * (n - 1)) / 2 };
}

assert.deepEqual(worstCaseReport(5), { comparisons: 10, depth: 4, matchesFormula: true });
assert.deepEqual(worstCaseReport(1), { comparisons: 0, depth: 0, matchesFormula: true });
assert.deepEqual(worstCaseReport(0), { comparisons: 0, depth: 0, matchesFormula: true });
assert.deepEqual(worstCaseReport(100), { comparisons: 4950, depth: 99, matchesFormula: true }); // additional test
assert.deepEqual(worstCaseReport(2), { comparisons: 1, depth: 1, matchesFormula: true });
console.log('Solution 25: all tests passed');
```

**Approach:** On sorted input the last item is the biggest of its range, so `boundary` ends at `high`: the left call receives all remaining items and the right call is empty. The ranges therefore have sizes `n, n - 1, ..., 2`, costing `(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2` comparisons, and each call nests inside the previous one, so the depth is `n - 1`. The function measures both rather than just trusting the formula.

**Dry run:** `worstCaseReport(5)`.

| Range | `level` | Pivot | Comparisons | `comparisons` total |
|---|---|---|---|---|
| 0..4 | 1 | 5 | 4 | 4 |
| 0..3 | 2 | 4 | 3 | 7 |
| 0..2 | 3 | 3 | 2 | 9 |
| 0..1 | 4 | 2 | 1 | 10 |

Result: `depth` 4, `comparisons` 10, and `5 * 4 / 2` is 10, so `matchesFormula` is `true`.

**Time complexity:** O(n²), where n is the array size: the worst case being measured.

**Space complexity:** O(n) for the array, and O(n) call stack, one frame per level. This is why the constraint stops at 500.

**Edge cases:** `n = 0` and `n = 1` run no partition. `n * (n - 1) / 2` is `0` for them (as `-0` for `n = 0`, which `===` treats as `0`).

**Additional test:** `worstCaseReport(100)` gives `{ comparisons: 4950, depth: 99, matchesFormula: true }` (also asserted above).

### Solution 26: Equal Items Make Lopsided Splits

```js
const assert = require('node:assert/strict');

function strictAndLooseSplit(items) {
  function boundaryAfter(goesLeft) {
    const work = [...items];
    const high = work.length - 1;
    const pivot = work[high];
    let boundary = 0;
    for (let scan = 0; scan < high; scan++) {
      if (goesLeft(work[scan], pivot)) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    return boundary; // the pivot's final index, as the last swap would put it
  }

  return {
    strict: boundaryAfter((item, pivot) => item < pivot),
    loose: boundaryAfter((item, pivot) => item <= pivot),
  };
}

assert.deepEqual(strictAndLooseSplit([5, 5, 5, 5]), { strict: 0, loose: 3 });
assert.deepEqual(strictAndLooseSplit([2, 9, 4, 7]), { strict: 2, loose: 2 });
assert.deepEqual(strictAndLooseSplit([6]), { strict: 0, loose: 0 }); // additional test: one item
assert.deepEqual(strictAndLooseSplit([3, 8, 3, 1, 3]), { strict: 1, loose: 3 });
const original = [4, 4, 1];
strictAndLooseSplit(original);
assert.deepEqual(original, [4, 4, 1]);
console.log('Solution 26: all tests passed');
```

**Approach:** The Lomuto loop is the same in both versions; only the test that decides "goes to the front zone" changes, so it is passed in as a small function. After the loop, `boundary` is where the pivot would be swapped in, which is its final index. The result shows the trap: `<` leaves every equal item on the right (index 0 for equal items), `<=` pulls every equal item to the left (index `n - 1`). Either way one side gets all the equal items, so neither test fixes duplicates. Only a **three-way** partition does (problem 34).

**Dry run:** `strictAndLooseSplit([3, 8, 3, 1, 3])`, pivot `3`.

| `scan` | `work[scan]` | `<` moves it? | strict `boundary` | `<=` moves it? | loose `boundary` |
|---|---|---|---|---|---|
| start | | | 0 | | 0 |
| 0 | 3 | no | 0 | yes | 1 |
| 1 | 8 | no | 0 | no | 1 |
| 2 | 3 | no | 0 | yes | 2 |
| 3 | 1 | yes | 1 | yes | 3 |

**Time complexity:** O(n), where n is `items.length`: two passes of one loop.

**Space complexity:** O(n) auxiliary for the two copies, because the input must not change.

**Edge cases:** One item: the loop is empty and both indexes are 0. If no item equals the pivot the two tests agree, as in the second example.

**Additional test:** `strictAndLooseSplit([6])` returns `{ strict: 0, loose: 0 }` (also asserted above).

### Solution 27: Middle Pivot Rescues Sorted Input

```js
const assert = require('node:assert/strict');

function pivotRuleCosts(n) {
  function cost(chooseIndex) {
    const items = [];
    for (let value = 1; value <= n; value++) {
      items.push(value);
    }
    let comparisons = 0;

    function sortRange(low, high) {
      if (low >= high) {
        return;
      }
      const chosen = chooseIndex(low, high);
      let spare = items[chosen];
      items[chosen] = items[high];
      items[high] = spare;
      const pivot = items[high];
      let boundary = low;
      for (let scan = low; scan < high; scan++) {
        comparisons += 1;
        if (items[scan] < pivot) {
          spare = items[scan];
          items[scan] = items[boundary];
          items[boundary] = spare;
          boundary += 1;
        }
      }
      spare = items[boundary];
      items[boundary] = items[high];
      items[high] = spare;
      sortRange(low, boundary - 1);
      sortRange(boundary + 1, high);
    }

    sortRange(0, n - 1);
    return comparisons;
  }

  return {
    lastPivot: cost((low, high) => high),
    middlePivot: cost((low, high) => Math.floor((low + high) / 2)),
  };
}

assert.deepEqual(pivotRuleCosts(7), { lastPivot: 21, middlePivot: 10 });
assert.deepEqual(pivotRuleCosts(1), { lastPivot: 0, middlePivot: 0 });
assert.deepEqual(pivotRuleCosts(0), { lastPivot: 0, middlePivot: 0 });
assert.deepEqual(pivotRuleCosts(15), { lastPivot: 105, middlePivot: 34 }); // additional test
assert.deepEqual(pivotRuleCosts(100), { lastPivot: 4950, middlePivot: 480 });
console.log('Solution 27: all tests passed');
```

**Approach:** One quicksort takes the pivot rule as a function. It swaps the chosen item to `high`, and from there the loop is the Lomuto loop. On sorted data the last item is the biggest of its range, so every split is lopsided. The middle item is the median, so every split is even, and the partition leaves the range sorted again, which keeps the next middle item a median too. The cost drops from `n(n - 1) / 2` to about `n log₂ n`.

**Dry run:** `pivotRuleCosts(7)`, middle rule.

| Range | Items | Middle index and pivot | Comparisons | Total |
|---|---|---|---|---|
| 0..6 | 7 | 3, value 4 | 6 | 6 |
| 0..2 | 3 | 1, value 2 | 2 | 8 |
| 4..6 | 3 | 5, value 6 | 2 | 10 |

Ranges of one item cost nothing. The last-pivot run costs `6 + 5 + 4 + 3 + 2 + 1 = 21`.

**Time complexity:** O(n log n) for the middle rule and O(n²) for the last rule, where n is the array size.

**Space complexity:** O(n) for the array, plus the call stack: O(log n) for the middle rule and O(n) for the last rule.

**Edge cases:** `n = 0` and `n = 1` run no partition. The middle rule is not safe against every input: a crafted order can still make it lopsided, which is why median of three and random pivots exist.

**Additional test:** `pivotRuleCosts(15)` gives `{ lastPivot: 105, middlePivot: 34 }` (also asserted above).

### Solution 28: Median-of-Three Pivot

```js
const assert = require('node:assert/strict');

function medianOfThreeIndex(items, low, high) {
  const middle = Math.floor((low + high) / 2);
  const first = items[low];
  const center = items[middle];
  const last = items[high];
  if ((first <= center && center <= last) || (last <= center && center <= first)) {
    return middle;
  }
  if ((center <= first && first <= last) || (last <= first && first <= center)) {
    return low;
  }
  return high;
}

assert.equal(medianOfThreeIndex([8, 1, 5, 9, 2, 7], 0, 5), 5);
assert.equal(medianOfThreeIndex([3, 3, 3], 0, 2), 1);
assert.equal(medianOfThreeIndex([4, 9], 0, 1), 0); // additional test: two items, the middle is the first
assert.equal(medianOfThreeIndex([9, 1, 8, 2, 5, 7, 3], 2, 6), 4); // a sub-range: values 8, 5, 3
assert.equal(medianOfThreeIndex([2, 3, 1], 0, 2), 0);
assert.equal(medianOfThreeIndex([1, 2, 3], 0, 2), 1);
console.log('Solution 28: all tests passed');
```

**Approach:** A value is the median of three when it lies between the other two, whichever way they point, so each test has two halves joined by `||`. The code tests the middle slot first, then the first slot, and the last slot is the median whenever neither of the others is. Using `<=` lets equal values qualify, which gives the tie rule of the problem. The middle index is computed from `low` and `high`, so the function works on any sub-range of the array.

**Dry run:** `medianOfThreeIndex([8, 1, 5, 9, 2, 7], 0, 5)`: `middle = floor(5 / 2) = 2`.

| Check | Values | Result |
|---|---|---|
| middle is median | `8 <= 5` is false; `7 <= 5` is false | no |
| first is median | `5 <= 8 && 8 <= 7` false; `7 <= 8 && 8 <= 5` false | no |
| otherwise | the last item, 7 | return 5 |

**Time complexity:** O(1): at most eight comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A two-item range has `middle === low`, so the answer is `low`. A one-item range returns `low`. Equal values return the middle index.

**Additional test:** `medianOfThreeIndex([4, 9], 0, 1)` returns `0` (also asserted above).

### Solution 29: Which Items Are Already Home

```js
const assert = require('node:assert/strict');

function homeIndexes(items) {
  const biggestBefore = [];
  let biggest = -Infinity;
  for (let index = 0; index < items.length; index++) {
    biggestBefore.push(biggest); // the biggest of the slots to the left of index
    if (items[index] > biggest) {
      biggest = items[index];
    }
  }

  const smallestAfter = [];
  let smallest = Infinity;
  for (let index = items.length - 1; index >= 0; index--) {
    smallestAfter[index] = smallest; // the smallest of the slots to the right of index
    if (items[index] < smallest) {
      smallest = items[index];
    }
  }

  const homes = [];
  for (let index = 0; index < items.length; index++) {
    if (biggestBefore[index] <= items[index] && items[index] <= smallestAfter[index]) {
      homes.push(index);
    }
  }
  return homes;
}

assert.deepEqual(homeIndexes([2, 4, 3, 5, 9, 8, 7]), [0, 3]);
assert.deepEqual(homeIndexes([4, 3, 2, 1]), []);
assert.deepEqual(homeIndexes([]), []);
assert.deepEqual(homeIndexes([5, 5, 5]), [0, 1, 2]); // additional test: equal items are all home
assert.deepEqual(homeIndexes([1, 2, 3, 4]), [0, 1, 2, 3]);
assert.deepEqual(homeIndexes([3, 1, 2, 5, 4]), []);
console.log('Solution 29: all tests passed');
```

**Approach:** An item is home when `biggestBefore <= item <= smallestAfter`. Instead of scanning both sides for every item, two passes fill the answers once: a left-to-right pass remembers the biggest value seen so far (stored *before* it absorbs the current item) and a right-to-left pass does the same for the smallest. A third pass compares. Using `-Infinity` and `Infinity` for the missing sides makes the first and last slot work without special cases.

**Dry run:** `homeIndexes([2, 4, 3, 5, 9, 8, 7])`.

| `index` | Item | `biggestBefore` | `smallestAfter` | Home? |
|---|---|---|---|---|
| 0 | 2 | -Infinity | 3 | yes |
| 1 | 4 | 2 | 3 | no (4 > 3) |
| 2 | 3 | 4 | 5 | no (4 > 3) |
| 3 | 5 | 4 | 7 | yes |
| 4 | 9 | 5 | 7 | no (9 > 7) |
| 5 | 8 | 9 | 7 | no |
| 6 | 7 | 9 | Infinity | no (9 > 7) |

**Time complexity:** O(n), where n is `items.length`: three passes.

**Space complexity:** O(n) auxiliary for the two helper arrays and the result.

**Edge cases:** An empty array returns an empty array. A sorted array is all home. A reversed array with distinct items has no home item.

**Additional test:** `homeIndexes([5, 5, 5])` returns `[0, 1, 2]` (also asserted above).

### Solution 30: Quickselect Kth Smallest

```js
const assert = require('node:assert/strict');

function kthSmallest(items, k) {
  const work = [...items];

  function select(low, high, place) {
    if (low === high) {
      return work[low];
    }
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    if (place === boundary) {
      return work[boundary];
    }
    if (place < boundary) {
      return select(low, boundary - 1, place);
    }
    return select(boundary + 1, high, place);
  }

  return select(0, work.length - 1, k - 1);
}

assert.equal(kthSmallest([9, 4, 7, 1, 8, 2, 6], 3), 4);
assert.equal(kthSmallest([5, 1, 5, 3, 5], 4), 5);
assert.equal(kthSmallest([42], 1), 42);
assert.equal(kthSmallest([9, 4, 7, 1, 8, 2, 6], 7), 9); // additional test: the biggest
assert.equal(kthSmallest([9, 4, 7, 1, 8, 2, 6], 1), 1);
const original = [3, 1, 2];
assert.equal(kthSmallest(original, 2), 2);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 30: all tests passed');
```

**Approach:** After a Lomuto partition the pivot is at its sorted position, so its index `boundary` tells which side holds the wanted place. Unlike quicksort, only that side is visited. The range always contains the wanted place, so a range of one item must be the answer, and no empty range ever occurs. `k` becomes place `k - 1` once, at the start. The work is done on a copy.

**Dry run:** `kthSmallest([9, 4, 7, 1, 8, 2, 6], 3)`, place 2.

| Range | Pivot | Array after the partition | `boundary` | Next step |
|---|---|---|---|---|
| 0..6 | 6 | 4 1 2 6 8 7 9 | 3 | place 2 < 3: go left |
| 0..2 | 2 | 1 2 4 | 1 | place 2 > 1: go right |
| 2..2 | | 1 2 4 | | one item: return 4 |

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`: the visited ranges shrink roughly by half on average (`n + n/2 + n/4 + ...` is about `2n`), but lopsided splits make them shrink by one.

**Space complexity:** O(n) auxiliary for the copy, plus a call stack that is O(log n) on average and O(n) in the worst case.

**Edge cases:** One item returns itself. `k = 1` and `k = n` are the smallest and biggest. Duplicates count separately, as in the second example.

**Additional test:** `kthSmallest([9, 4, 7, 1, 8, 2, 6], 7)` returns `9` (also asserted above).

### Solution 31: Hoare Quicksort

```js
const assert = require('node:assert/strict');

function hoareSplitRange(items, low, high) {
  const pivot = items[Math.floor((low + high) / 2)];
  let left = low - 1;
  let right = high + 1;
  while (true) {
    do {
      left += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
  }
}

function hoareQuickSort(items, low = 0, high = items.length - 1) {
  if (low >= high) {
    return items;
  }
  const split = hoareSplitRange(items, low, high);
  hoareQuickSort(items, low, split); // the split index belongs to the left part
  hoareQuickSort(items, split + 1, high);
  return items;
}

assert.deepEqual(hoareQuickSort([6, 2, 9, 5, 8, 1, 7]), [1, 2, 5, 6, 7, 8, 9]);
assert.deepEqual(hoareQuickSort([]), []);
assert.deepEqual(hoareQuickSort([3, 3, 3, 3]), [3, 3, 3, 3]); // additional test: equal items
assert.deepEqual(hoareQuickSort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5]);
assert.deepEqual(hoareQuickSort([2, 1]), [1, 2]);
assert.deepEqual(hoareQuickSort([9, 1, 8, 2, 7, 3], 1, 4), [9, 1, 2, 7, 8, 3]); // only slots 1..4 change
console.log('Solution 31: all tests passed');
```

**Approach:** The Hoare split guarantees that `low..split` holds items at most the pivot value and `split+1..high` items at least it, but it does not put the pivot home. So both sides are sorted recursively, and the left call keeps `split`. Both calls are smaller than the original because the split index is always below `high` for two or more items when the middle item is the pivot. The base case `low >= high` handles empty and one-item ranges. The default parameters let a caller pass just the array.

**Dry run:** `hoareQuickSort([6, 2, 9, 5, 8, 1, 7])`.

| Range | Pivot | Split | Array after the split |
|---|---|---|---|
| 0..6 | 5 | 2 | 1 2 5 9 8 6 7 |
| 0..2 | 2 | 1 | 1 2 5 9 8 6 7 |
| 0..1 | 1 | 0 | 1 2 5 9 8 6 7 |
| 3..6 | 8 | 4 | 1 2 5 7 6 8 9 |
| 3..4 | 7 | 3 | 1 2 5 6 7 8 9 |
| 5..6 | 8 | 5 | 1 2 5 6 7 8 9 |

The remaining calls are one-item ranges.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is the number of items: a partition of `m` items costs O(m).

**Space complexity:** O(1) auxiliary for the sorting itself; the call stack is O(log n) on average and O(n) in the worst case.

**Edge cases:** Empty and one-item arrays return at once. Equal items split evenly, because both pointers stop on them, so the all-equal case is not quadratic. A call with `low` and `high` touches only that range.

**Additional test:** `hoareQuickSort([3, 3, 3, 3])` returns `[3, 3, 3, 3]` (also asserted above).

### Solution 32: Fix the Hoare Recursion

```js
const assert = require('node:assert/strict');

function splitRangeHoare(items, low, high) {
  const pivot = items[Math.floor((low + high) / 2)]; // fixed: the middle item, not items[high]
  let left = low - 1;
  let right = high + 1;
  while (true) {
    do {
      left += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
  }
}

function hoareSortRange(items, low, high) {
  if (low >= high) {
    return items;
  }
  const split = splitRangeHoare(items, low, high);
  hoareSortRange(items, low, split);
  hoareSortRange(items, split + 1, high);
  return items;
}

// The old pivot line, kept to show the cause: the split index becomes high.
function splitWithLastPivot(items, low, high) {
  const pivot = items[high];
  let left = low - 1;
  let right = high + 1;
  while (true) {
    do {
      left += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
  }
}

assert.deepEqual(hoareSortRange([1, 2, 3], 0, 2), [1, 2, 3]);
assert.deepEqual(hoareSortRange([4, 1, 3, 2], 0, 3), [1, 2, 3, 4]);
assert.deepEqual(hoareSortRange([], 0, -1), []);
assert.deepEqual(hoareSortRange([1, 2], 0, 1), [1, 2]); // additional test: two items
assert.deepEqual(hoareSortRange([3, 1, 2], 0, 2), [1, 2, 3]);
assert.equal(splitWithLastPivot([1, 2, 3], 0, 2), 2); // the bug: split equals high, so low..split is the whole range
assert.equal(splitRangeHoare([1, 2, 3], 0, 2), 1);
console.log('Solution 32: all tests passed');
```

**Approach:** The recursion `low..split` and `split+1..high` is right for Hoare, but it only makes progress when `split < high`. With the last item as pivot that fails whenever the pivot is the biggest value of its range: `left` walks to the pivot's slot, `right` stops there, and the split is `high`. The call on `low..split` is then the same range, and the stack overflows. Reading the pivot value from the middle slot guarantees `split < high` for two or more items. Only that one line changes. The function `splitWithLastPivot` is kept to show the cause.

**Dry run:** `[1, 2, 3]` with each pivot.

| Version | Pivot value | `left` stops at | `right` stops at | Split | Next calls |
|---|---|---|---|---|---|
| last item | 3 | 2 | 2 | 2 | `0..2` again: endless |
| middle item | 2 | 1 | 1 | 1 | `0..1` and `2..2`, both smaller |

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is the number of items.

**Space complexity:** O(1) auxiliary; the call stack is O(log n) on average and O(n) in the worst case.

**Edge cases:** `[1, 2]` crashed before the fix, and it is the smallest range where the pivot choice matters: the middle item (rounded down) is the first one, so the split is `low`. Empty arrays use `high = -1` and stop at the base case.

**Additional test:** `hoareSortRange([1, 2], 0, 1)` returns `[1, 2]` (also asserted above).

### Solution 33: Lomuto Versus Hoare Swaps

```js
const assert = require('node:assert/strict');

function swapCounts(items) {
  let lomuto = 0;
  let hoare = 0;

  function swapCounted(array, i, j, addOne) {
    if (i !== j) {
      const spare = array[i];
      array[i] = array[j];
      array[j] = spare;
      addOne();
    }
  }

  const lomutoCopy = [...items];
  function lomutoSort(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = lomutoCopy[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (lomutoCopy[scan] < pivot) {
        swapCounted(lomutoCopy, scan, boundary, () => {
          lomuto += 1;
        });
        boundary += 1;
      }
    }
    swapCounted(lomutoCopy, boundary, high, () => {
      lomuto += 1;
    });
    lomutoSort(low, boundary - 1);
    lomutoSort(boundary + 1, high);
  }

  const hoareCopy = [...items];
  function hoareSort(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = hoareCopy[Math.floor((low + high) / 2)];
    let left = low - 1;
    let right = high + 1;
    let split = -1;
    while (split === -1) {
      do {
        left += 1;
      } while (hoareCopy[left] < pivot);
      do {
        right -= 1;
      } while (hoareCopy[right] > pivot);
      if (left >= right) {
        split = right;
      } else {
        swapCounted(hoareCopy, left, right, () => {
          hoare += 1;
        });
      }
    }
    hoareSort(low, split);
    hoareSort(split + 1, high);
  }

  lomutoSort(0, lomutoCopy.length - 1);
  hoareSort(0, hoareCopy.length - 1);
  return { lomuto, hoare };
}

assert.deepEqual(swapCounts([9, 4, 7, 1, 8, 2, 6, 3, 5]), { lomuto: 10, hoare: 8 });
assert.deepEqual(swapCounts([1, 2, 3, 4, 5]), { lomuto: 0, hoare: 0 });
assert.deepEqual(swapCounts([]), { lomuto: 0, hoare: 0 });
assert.deepEqual(swapCounts([2, 2, 2, 2]), { lomuto: 3, hoare: 4 }); // additional test: equal items
assert.deepEqual(swapCounts([3, 1, 2]), { lomuto: 2, hoare: 2 });
assert.deepEqual(swapCounts([4, 2, 9, 6, 1, 7]), { lomuto: 5, hoare: 3 });
const original = [3, 1, 2];
swapCounts(original);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 33: all tests passed');
```

**Approach:** A small helper performs a swap only when the two slots differ and tells the caller to add one to its own counter. Both sorts run on their own copy. Lomuto spends one swap per small item that is not already in place, plus one for the pivot. Hoare swaps a wrongly placed item from the left with a wrongly placed item from the right, fixing two items at once, so it often needs fewer. It is not always fewer: Hoare swaps equal items with each other (the `[2, 2, 2, 2]` case) in return for an even split.

**Dry run:** `swapCounts([3, 1, 2])`.

| Scheme | Step | Array after | Swaps so far |
|---|---|---|---|
| Lomuto | pivot 2; scan 1 < 2, swap slots 1 and 0 | 1 3 2 | 1 |
| Lomuto | pivot home: swap slots 1 and 2 | 1 2 3 | 2 |
| Hoare | pivot 1 (middle); pointers stop at slots 0 and 1, swap | 1 3 2 | 1 |
| Hoare | range 1..2, pivot 3; pointers stop at slots 1 and 2, swap | 1 2 3 | 2 |

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) auxiliary for the two copies, plus the call stack.

**Edge cases:** An empty array makes no swaps. A sorted array makes none either: Lomuto's swaps are all with the same slot, and Hoare's pointers meet at the middle item.

**Additional test:** `swapCounts([2, 2, 2, 2])` is `{ lomuto: 3, hoare: 4 }` (also asserted above).

### Solution 34: Dutch National Flag Partition

```js
const assert = require('node:assert/strict');

function flagPartition(items, pivot) {
  let lessEnd = 0;
  let scan = 0;
  let greaterStart = items.length - 1;
  while (scan <= greaterStart) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[lessEnd];
      items[lessEnd] = spare;
      lessEnd += 1;
      scan += 1;
    } else if (items[scan] > pivot) {
      const spare = items[scan];
      items[scan] = items[greaterStart];
      items[greaterStart] = spare;
      greaterStart -= 1; // the item that arrived at scan has not been looked at: scan stays
    } else {
      scan += 1;
    }
  }
  return { lessEnd, greaterStart };
}

const colours = [2, 0, 2, 1, 1, 0];
assert.deepEqual(flagPartition(colours, 1), { lessEnd: 2, greaterStart: 3 });
assert.deepEqual(colours, [0, 0, 1, 1, 2, 2]);
const absent = [4, 1, 3];
assert.deepEqual(flagPartition(absent, 2), { lessEnd: 1, greaterStart: 0 });
assert.deepEqual(absent, [1, 3, 4]);
assert.deepEqual(flagPartition([], 3), { lessEnd: 0, greaterStart: -1 }); // additional test: empty
const same = [5, 5, 5];
assert.deepEqual(flagPartition(same, 5), { lessEnd: 0, greaterStart: 2 });
assert.deepEqual(same, [5, 5, 5]);
console.log('Solution 34: all tests passed');
```

**Approach:** The array is always in four zones: smaller than the pivot, equal, not yet looked at, bigger. `scan` examines the first unseen item. A smaller item is exchanged with the first equal item (at `lessEnd`), which grows the smaller zone and shifts the equal zone right. An equal item just extends the equal zone. A bigger item is exchanged with the last unseen slot, which grows the bigger zone from the right. The slot that arrives at `scan` is unseen, so `scan` waits. The loop ends when the unseen zone is empty.

**Dry run:** `flagPartition([2, 0, 2, 1, 1, 0], 1)`.

| Step | `lessEnd` after | `scan` after | `greaterStart` after | Item seen and action | Array afterwards |
|---|---|---|---|---|---|
| start | 0 | 0 | 5 | | 2 0 2 1 1 0 |
| 1 | 0 | 0 | 4 | 2 is bigger: swap with slot 5 | 0 0 2 1 1 2 |
| 2 | 1 | 1 | 4 | 0 is smaller: swap with slot 0 | 0 0 2 1 1 2 |
| 3 | 2 | 2 | 4 | 0 is smaller: swap with slot 1 | 0 0 2 1 1 2 |
| 4 | 2 | 2 | 3 | 2 is bigger: swap with slot 4 | 0 0 1 1 2 2 |
| 5 | 2 | 3 | 3 | 1 is equal: move `scan` | 0 0 1 1 2 2 |
| 6 | 2 | 4 | 3 | 1 is equal: move `scan`, loop ends | 0 0 1 1 2 2 |

The result is `lessEnd` 2 and `greaterStart` 3.

**Time complexity:** O(n), where n is `items.length`: each pass moves `scan` forward or `greaterStart` back, so there are at most n passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `greaterStart` as -1 and does not loop. If no item equals the pivot, `greaterStart` ends one below `lessEnd`. All-equal items end with `lessEnd` 0 and `greaterStart` at the last index.

**Additional test:** `flagPartition([], 3)` returns `{ lessEnd: 0, greaterStart: -1 }` (also asserted above).

### Solution 35: Three-Way Quicksort

```js
const assert = require('node:assert/strict');

function threeWayQuickSort(items) {
  let comparisons = 0;

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = items[high];
    let lessEnd = low;
    let scan = low;
    let greaterStart = high;
    while (scan <= greaterStart) {
      comparisons += 1;
      if (items[scan] < pivot) {
        const spare = items[scan];
        items[scan] = items[lessEnd];
        items[lessEnd] = spare;
        lessEnd += 1;
        scan += 1;
      } else if (items[scan] > pivot) {
        const spare = items[scan];
        items[scan] = items[greaterStart];
        items[greaterStart] = spare;
        greaterStart -= 1;
      } else {
        scan += 1;
      }
    }
    sortRange(low, lessEnd - 1);
    sortRange(greaterStart + 1, high);
  }

  sortRange(0, items.length - 1);
  return comparisons;
}

const equal = [4, 4, 4, 4, 4, 4];
assert.equal(threeWayQuickSort(equal), 6);
assert.deepEqual(equal, [4, 4, 4, 4, 4, 4]);
const small = [3, 1, 2];
assert.equal(threeWayQuickSort(small), 3);
assert.deepEqual(small, [1, 2, 3]);
assert.equal(threeWayQuickSort([]), 0);
assert.equal(threeWayQuickSort(new Array(63).fill(4)), 63); // additional test: Lomuto needs 63 * 62 / 2
const mixed = [3, 1, 3, 2, 3, 5, 1, 3, 4];
threeWayQuickSort(mixed);
assert.deepEqual(mixed, [1, 1, 2, 3, 3, 3, 3, 4, 5]);
console.log('Solution 35: all tests passed');
```

**Approach:** The partition leaves the pivot's equal band in its final place, so the recursion skips it entirely: only `low..lessEnd-1` and `greaterStart+1..high` are sorted. Each range loses at least the pivot item, so it shrinks. For many equal items the equal band is large, so the recursion ends fast. The cost is a few more comparisons on distinct items than the Lomuto loop, because the pivot itself is looked at too.

**Dry run:** `threeWayQuickSort([3, 1, 2])`, pivot 2.

| `scan` now | `lessEnd` now | `greaterStart` now | Item seen | Action | Array afterwards |
|---|---|---|---|---|---|
| 0 | 0 | 2 | 3 | bigger: swap with slot 2 | 2 1 3 |
| 0 | 0 | 1 | 2 | equal: `scan` moves | 2 1 3 |
| 1 | 0 | 1 | 1 | smaller: swap with slot 0 | 1 2 3 |

The loop ends with `lessEnd` 1 and `greaterStart` 1 after 3 comparisons. Both side ranges are one item long, so nothing more is counted.

**Time complexity:** O(n log n) on average (faster when many values repeat: about n log d for d distinct values) and O(n²) in the worst case on distinct items such as sorted input, where n is the number of items.

**Space complexity:** O(1) auxiliary; the call stack is O(log n) on average and O(n) in the worst case.

**Edge cases:** An empty or one-item array costs 0. An all-equal array costs exactly n. Sorted distinct items are still quadratic with a last-item pivot: three-way fixes duplicates, not ordered input.

**Additional test:** `threeWayQuickSort(new Array(63).fill(4))` returns `63` (also asserted above).

### Solution 36: Random Pivot Quicksort

```js
const assert = require('node:assert/strict');

function makeNextBelow(seed) {
  let state = seed;
  return function nextBelow(limit) {
    state = (state * 16807) % 2147483647;
    return state % limit;
  };
}

function randomPivotSort(items, seed) {
  const sorted = [...items];
  const nextBelow = makeNextBelow(seed);
  let comparisons = 0;

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    const chosen = low + nextBelow(high - low + 1);
    let spare = sorted[chosen];
    sorted[chosen] = sorted[high];
    sorted[high] = spare;
    const pivot = sorted[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      comparisons += 1;
      if (sorted[scan] < pivot) {
        spare = sorted[scan];
        sorted[scan] = sorted[boundary];
        sorted[boundary] = spare;
        boundary += 1;
      }
    }
    spare = sorted[boundary];
    sorted[boundary] = sorted[high];
    sorted[high] = spare;
    sortRange(low, boundary - 1);
    sortRange(boundary + 1, high);
  }

  sortRange(0, sorted.length - 1);
  return { sorted, comparisons };
}

const ten = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
assert.deepEqual(randomPivotSort(ten, 42), { sorted: ten, comparisons: 22 });
assert.deepEqual(randomPivotSort([], 5), { sorted: [], comparisons: 0 });
assert.equal(randomPivotSort(ten, 2).comparisons, 19); // additional test: another seed, another count
assert.deepEqual(randomPivotSort([9, 4, 7, 1, 8, 2, 6, 3, 5], 42).sorted, [1, 2, 3, 4, 5, 6, 7, 8, 9]);
assert.deepEqual(randomPivotSort([4, 4, 4, 4], 3), { sorted: [4, 4, 4, 4], comparisons: 6 });
assert.deepEqual(randomPivotSort(ten, 7).sorted, randomPivotSort(ten, 8).sorted);
assert.deepEqual(ten, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]); // the input is unchanged
console.log('Solution 36: all tests passed');
```

**Approach:** The sort is the pivot-rule sort of problem 27 with one change: the index to swap to the end is `low + nextBelow(range size)`. The generator is seeded, so the same seed gives the same draws and the same comparison count, and tests can state exact numbers. Nothing about the sorted result depends on the draws: a partition around any item keeps its promises. Only the cost changes, and on a sorted array a random pivot gives lopsided splits only with small probability.

**Dry run:** `randomPivotSort([1, ..., 10], 42)` (the array stays sorted after each partition).

| Range | Draw | Pivot | Comparisons | Total |
|---|---|---|---|---|
| 0..9 | 4 | 5 | 9 | 9 |
| 0..3 | 3 | 4 | 3 | 12 |
| 0..2 | 2 | 3 | 2 | 14 |
| 0..1 | 1 | 2 | 1 | 15 |
| 5..9 | 1 | 7 | 4 | 19 |
| 7..9 | 0 | 8 | 2 | 21 |
| 8..9 | 1 | 10 | 1 | 22 |

**Time complexity:** O(n log n) expected, where n is `items.length`, for any input order: the expectation is over the random draws. The worst case is still O(n²), but no particular input triggers it.

**Space complexity:** O(n) for the copy; the call stack is O(log n) expected.

**Edge cases:** An empty or one-item array makes no draw. Equal items still cost the Lomuto worst case, `n(n - 1) / 2`: a random pivot does not cure duplicates.

**Additional test:** `randomPivotSort(ten, 2).comparisons` is `19` (also asserted above).

### Solution 37: Median of Any Length

```js
const assert = require('node:assert/strict');

function medianByQuickselect(items) {
  const work = [...items];

  function select(place) {
    let low = 0;
    let high = work.length - 1;
    while (low < high) {
      const pivot = work[high];
      let boundary = low;
      for (let scan = low; scan < high; scan++) {
        if (work[scan] < pivot) {
          const spare = work[scan];
          work[scan] = work[boundary];
          work[boundary] = spare;
          boundary += 1;
        }
      }
      const moved = work[boundary];
      work[boundary] = work[high];
      work[high] = moved;
      if (place === boundary) {
        return work[boundary];
      }
      if (place < boundary) {
        high = boundary - 1;
      } else {
        low = boundary + 1;
      }
    }
    return work[low];
  }

  const count = work.length;
  const upper = select(Math.floor(count / 2));
  if (count % 2 === 1) {
    return upper;
  }
  const lower = select(count / 2 - 1);
  return (lower + upper) / 2;
}

assert.equal(medianByQuickselect([9, 2, 7]), 7);
assert.equal(medianByQuickselect([7, 1, 5, 3]), 4);
assert.equal(medianByQuickselect([6]), 6);
assert.equal(medianByQuickselect([1, 2]), 1.5); // additional test: two items
assert.equal(medianByQuickselect([4, 4, 4, 4]), 4);
assert.equal(medianByQuickselect([-3, -1]), -2);
assert.equal(medianByQuickselect([5, 3, 1, 4, 2, 6]), 3.5);
const original = [3, 1, 2];
assert.equal(medianByQuickselect(original), 2);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 37: all tests passed');
```

**Approach:** For `n` items the upper middle is at place `floor(n / 2)`. For an odd `n` that is the only middle value. For an even `n` the lower middle is at place `n / 2 - 1`, and the answer is their average. `select` is quickselect as a loop: it partitions, then keeps only the side that holds the wanted place. After the first selection the copy is partly rearranged but holds the same items, so the second selection can start on it directly.

**Dry run:** `medianByQuickselect([7, 1, 5, 3])`.

| Step | Range and pivot | Array after | Result |
|---|---|---|---|
| select place 2 | `0..3`, pivot 3 | 1 3 5 7 | pivot at 1, so go right |
| | `2..3`, pivot 7 | 1 3 5 7 | pivot at 3, so go left, one item left |
| | range `2..2` | 1 3 5 7 | upper middle is 5 |
| select place 1 | `0..3`, pivot 7 | 1 3 5 7 | pivot at 3, go left |
| | `0..2`, pivot 5 | 1 3 5 7 | pivot at 2, go left |
| | `0..1`, pivot 3 | 1 3 5 7 | pivot at 1: lower middle is 3 |

The median is `(3 + 5) / 2 = 4`.

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`: one or two selections.

**Space complexity:** O(n) auxiliary for the copy. The loop needs no call stack.

**Edge cases:** One item returns itself. An even count averages two values, which can end in `.5`. Negative values and equal values work with the same comparisons.

**Additional test:** `medianByQuickselect([1, 2])` returns `1.5` (also asserted above).

### Solution 38: Quickselect Without Recursion

```js
const assert = require('node:assert/strict');

function kthLargestLoop(items, k) {
  const work = [...items];
  const place = work.length - k; // the k-th largest sits here in ascending order
  let low = 0;
  let high = work.length - 1;
  let partitions = 0;
  while (low < high) {
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    partitions += 1;
    if (place === boundary) {
      return { value: work[boundary], partitions };
    }
    if (place < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
  return { value: work[low], partitions }; // one item is left, and it must be the answer
}

assert.deepEqual(kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 2), { value: 8, partitions: 3 });
assert.deepEqual(kthLargestLoop([5], 1), { value: 5, partitions: 0 });
assert.deepEqual(kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 1), { value: 9, partitions: 2 });
assert.deepEqual(kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 7), { value: 1, partitions: 2 }); // additional test: the smallest
assert.deepEqual(kthLargestLoop([3, 1, 2], 3), { value: 1, partitions: 1 });
const original = [2, 9, 4];
assert.equal(kthLargestLoop(original, 1).value, 9);
assert.deepEqual(original, [2, 9, 4]);
console.log('Solution 38: all tests passed');
```

**Approach:** The recursive quickselect always continued on one side, and the call for that side differs from the current call only in `low` or `high`. So the call becomes an update of those two variables inside a `while` loop, and no stack is needed. `k` becomes place `n - k` first. The loop runs while the range holds two or more items; when it holds one, that item has to be the answer because the wanted place always stays inside the range.

**Dry run:** `kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 2)`, place 5.

| `partitions` | Range | Pivot | `boundary` | Decision |
|---|---|---|---|---|
| 1 | 0..6 | 6 | 3 | place 5 > 3: `low = 4` |
| 2 | 4..6 | 9 | 6 | place 5 < 6: `high = 5` |
| 3 | 4..5 | 7 | 4 | place 5 > 4: `low = 5` |
| | 5..5 | | | loop ends; `work[5]` is 8 |

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) auxiliary for the copy; O(1) beyond that, because there is no recursion.

**Edge cases:** One item makes no partition. `k = 1` finds the biggest and `k = n` the smallest. Equal values are fine: they are counted separately.

**Additional test:** `kthLargestLoop([9, 4, 7, 1, 8, 2, 6], 7)` returns `{ value: 1, partitions: 2 }` (also asserted above).

### Solution 39: Smallest k in Any Order

```js
const assert = require('node:assert/strict');

function smallestKAnyOrder(items, k) {
  if (k === 0) {
    return []; // no pivot index can equal -1, so nothing needs partitioning
  }
  const work = [...items];
  let low = 0;
  let high = work.length - 1;
  while (low < high) {
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    if (boundary === k - 1) {
      break; // everything before the pivot is at most it: the first k slots are done
    }
    if (boundary < k - 1) {
      low = boundary + 1;
    } else {
      high = boundary - 1;
    }
  }
  return work.slice(0, k);
}

// Compares two arrays as bags of values, ignoring order, without sorting.
function sameValues(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const counts = new Map();
  for (const value of first) {
    counts.set(value, (counts.get(value) || 0) + 1);
  }
  for (const value of second) {
    if (!counts.has(value) || counts.get(value) === 0) {
      return false;
    }
    counts.set(value, counts.get(value) - 1);
  }
  return true;
}

assert.ok(sameValues(smallestKAnyOrder([9, 4, 7, 1, 8, 2, 6], 3), [1, 2, 4]));
assert.deepEqual(smallestKAnyOrder([5, 2], 0), []);
assert.ok(sameValues(smallestKAnyOrder([3, 3, 3, 1], 2), [1, 3])); // additional test: duplicates
assert.ok(sameValues(smallestKAnyOrder([5, 2, 8], 3), [2, 5, 8]));
assert.ok(sameValues(smallestKAnyOrder([9, 4, 7, 1, 8, 2, 6], 1), [1]));
const original = [9, 4, 7, 1];
smallestKAnyOrder(original, 2);
assert.deepEqual(original, [9, 4, 7, 1]);
console.log('Solution 39: all tests passed');
```

**Approach:** A Lomuto partition leaves smaller items before the pivot and bigger ones after, so when the pivot lands at `k - 1` the first `k` slots hold the `k` smallest items, in no particular order. If it lands before `k - 1`, more small items are hidden on the right, so `low` moves up. If it lands after, too much is on the left, so `high` moves down. The index `k - 1` always stays inside the range, so when the range shrinks to one item that item is at `k - 1` and the front is settled. A guard for `k = 0` comes first, because index `-1` does not exist. The helper `sameValues` compares bags of values with a `Map` and does not sort.

**Dry run:** `smallestKAnyOrder([9, 4, 7, 1, 8, 2, 6], 3)`, target index 2.

| Range | Pivot | `boundary` | Array after | Decision |
|---|---|---|---|---|
| 0..6 | 6 | 3 | 4 1 2 6 8 7 9 | 3 > 2: `high = 2` |
| 0..2 | 2 | 1 | 1 2 4 6 8 7 9 | 1 < 2: `low = 2` |
| 2..2 | | | | loop ends |

`slice(0, 3)` is `[1, 2, 4]`.

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) auxiliary for the copy and the result (O(k) for the result alone).

**Edge cases:** `k = 0` returns an empty array at once. `k = n` returns a copy of everything. Duplicates of the k-th value can be on either side of the cut, so the returned bag is still correct.

**Additional test:** `smallestKAnyOrder([3, 3, 3, 1], 2)` holds the values 1 and 3 (also asserted above).

### Solution 40: Split Into Three Bands

```js
const assert = require('node:assert/strict');

function splitIntoBands(items, lowLimit, highLimit) {
  let boundary = 0;
  for (let scan = 0; scan < items.length; scan++) {
    if (items[scan] < lowLimit) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const lowCount = boundary;
  for (let scan = lowCount; scan < items.length; scan++) {
    if (items[scan] < highLimit) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  return { low: lowCount, middle: boundary - lowCount, high: items.length - boundary };
}

const scores = [5, 12, 1, 9, 20, 3, 15];
assert.deepEqual(splitIntoBands(scores, 4, 10), { low: 2, middle: 2, high: 3 });
assert.deepEqual(scores, [1, 3, 5, 9, 20, 12, 15]);
assert.deepEqual(splitIntoBands([], 1, 2), { low: 0, middle: 0, high: 0 });
const equalLimits = [7, 7, 7];
assert.deepEqual(splitIntoBands(equalLimits, 7, 7), { low: 0, middle: 0, high: 3 }); // additional test: no middle band
assert.deepEqual(splitIntoBands([10, 3, 10, 3], 3, 10), { low: 0, middle: 2, high: 2 });
assert.deepEqual(splitIntoBands([15, 14, 13], 0, 10), { low: 0, middle: 0, high: 3 });
console.log('Solution 40: all tests passed');
```

**Approach:** Two partitions in a row. After the first pass the front `lowCount` slots hold the low band, and everything behind is at least `lowLimit`. The second pass runs a boundary partition **only on the part behind the low band**, with the test `< highLimit`, so the middle band lands right after the low band and the high band is what remains. Starting the second scan and its boundary at `lowCount` guarantees the low band is not disturbed. Each item is visited at most twice, so the work stays linear.

**Dry run:** `splitIntoBands([5, 12, 1, 9, 20, 3, 15], 4, 10)`.

| Pass | `scan` | Item | Action | `boundary` | Array afterwards |
|---|---|---|---|---|---|
| 1 | 2 | 1 | below 4: swap with slot 0 | 1 | 1 12 5 9 20 3 15 |
| 1 | 5 | 3 | below 4: swap with slot 1 | 2 | 1 3 5 9 20 12 15 |
| 2 | 2 | 5 | below 10: swap with itself | 3 | 1 3 5 9 20 12 15 |
| 2 | 3 | 9 | below 10: swap with itself | 4 | 1 3 5 9 20 12 15 |

The other scans move nothing: in pass 1 the items 5, 12, 9, 20 and 15 are not below 4, and in pass 2 the items 20, 12 and 15 are not below 10. The bands hold 2, 2 and `7 - 4 = 3` items.

**Time complexity:** O(n), where n is `items.length`: two passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns zeros. Equal limits give an empty middle band. Every item equal to `lowLimit` belongs to the middle band, and every item equal to `highLimit` to the high band, because the tests are strict `<`.

**Additional test:** `splitIntoBands([7, 7, 7], 7, 7)` returns `{ low: 0, middle: 0, high: 3 }` (also asserted above).

### Solution 41: Partial Quicksort

```js
const assert = require('node:assert/strict');

function sortFirstK(items, k) {
  if (k === 0) {
    return { prefix: [], partitions: 0 };
  }
  const work = [...items];
  let partitions = 0;

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    partitions += 1;
    sortRange(low, boundary - 1);
    if (boundary < k - 1) {
      sortRange(boundary + 1, high); // some of the first k places are still on the right
    }
  }

  sortRange(0, work.length - 1);
  return { prefix: work.slice(0, k), partitions };
}

const nine = [9, 4, 7, 1, 8, 2, 6, 3, 5];
assert.deepEqual(sortFirstK(nine, 3), { prefix: [1, 2, 3], partitions: 3 });
assert.deepEqual(sortFirstK([5, 2], 0), { prefix: [], partitions: 0 });
assert.deepEqual(sortFirstK(nine, 9), { prefix: [1, 2, 3, 4, 5, 6, 7, 8, 9], partitions: 5 }); // additional test: k = n is a full sort
assert.deepEqual(sortFirstK(nine, 1), { prefix: [1], partitions: 3 });
assert.deepEqual(sortFirstK([2, 1], 2), { prefix: [1, 2], partitions: 1 });
assert.deepEqual(sortFirstK([5], 1), { prefix: [5], partitions: 0 });
assert.deepEqual(nine, [9, 4, 7, 1, 8, 2, 6, 3, 5]);
console.log('Solution 41: all tests passed');
```

**Approach:** After a partition the pivot stands at its final index `boundary`. Every item on the right is bigger than the pivot, so those items fill places `boundary + 1` and later. When `boundary` is already `k - 1` or more, none of those places is among the first `k`, and the right call is skipped. The left call always runs, because it holds the places before the pivot. When the pivot lands before `k - 1`, the right range does start at a wanted place, so it is sorted too. The `k = 0` guard comes first, because the rule `boundary < k - 1` would otherwise compare with `-1` and still run the left calls.

**Dry run:** `sortFirstK([9, 4, 7, 1, 8, 2, 6, 3, 5], 3)`, so `k - 1` is 2.

| Range | Pivot | `boundary` | Array afterwards | Right side (`boundary < 2`?) |
|---|---|---|---|---|
| 0..8 | 5 | 4 | 4 1 2 3 5 7 6 9 8 | no: `5..8` skipped |
| 0..3 | 3 | 2 | 1 2 3 4 5 7 6 9 8 | no: `3..3` skipped |
| 0..1 | 2 | 1 | 1 2 3 4 5 7 6 9 8 | yes, but `2..1` is empty |

Three partitions ran, and `slice(0, 3)` gives `[1, 2, 3]`.

**Time complexity:** O(n + k log k) on average and O(n²) in the worst case, where n is `items.length`. The big ranges are cut down like quickselect, and only the first `k` places are put in order.

**Space complexity:** O(n) auxiliary for the copy, plus the call stack (O(log n) on average).

**Edge cases:** `k = 0` returns at once. `k = n` costs as much as a full sort. `k = 1` still sorts the left side recursively, which is why it ran 3 partitions here.

**Additional test:** `sortFirstK(nine, 9)` runs 5 partitions, like a full quicksort (also asserted above).

### Solution 42: Smaller Side First

```js
const assert = require('node:assert/strict');

function quickSortSmallFirst(items) {
  const sorted = [...items];
  let maxDepth = 0;

  function sortRange(low, high, depth) {
    if (depth > maxDepth) {
      maxDepth = depth;
    }
    while (low < high) {
      const pivot = sorted[high];
      let boundary = low;
      for (let scan = low; scan < high; scan++) {
        if (sorted[scan] < pivot) {
          const spare = sorted[scan];
          sorted[scan] = sorted[boundary];
          sorted[boundary] = spare;
          boundary += 1;
        }
      }
      const moved = sorted[boundary];
      sorted[boundary] = sorted[high];
      sorted[high] = moved;
      if (boundary - low <= high - boundary) {
        sortRange(low, boundary - 1, depth + 1); // smaller (or equal) left side: nested call
        low = boundary + 1; // the loop continues with the right side
      } else {
        sortRange(boundary + 1, high, depth + 1); // smaller right side: nested call
        high = boundary - 1; // the loop continues with the left side
      }
    }
  }

  sortRange(0, sorted.length - 1, 1);
  return { sorted, maxDepth };
}

function isAscending(values) {
  for (let index = 1; index < values.length; index++) {
    if (values[index - 1] > values[index]) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(quickSortSmallFirst([1, 2, 3, 4, 5, 6, 7]), { sorted: [1, 2, 3, 4, 5, 6, 7], maxDepth: 2 });
assert.deepEqual(quickSortSmallFirst([4]), { sorted: [4], maxDepth: 1 });
assert.deepEqual(quickSortSmallFirst([]), { sorted: [], maxDepth: 1 });
assert.equal(quickSortSmallFirst([9, 4, 7, 1, 8, 2, 6, 3, 5]).maxDepth, 3);
const longSorted = [];
for (let value = 1; value <= 500; value++) {
  longSorted.push(value);
}
const longResult = quickSortSmallFirst(longSorted); // additional test: plain recursion would nest 500 deep
assert.equal(longResult.maxDepth, 2);
assert.ok(isAscending(longResult.sorted));
const jumbled = [];
for (let index = 0; index < 1000; index++) {
  jumbled.push((index * 617) % 1000);
}
const jumbledResult = quickSortSmallFirst(jumbled);
assert.ok(isAscending(jumbledResult.sorted));
assert.ok(jumbledResult.maxDepth <= 10); // never deeper than log2(1000) + 1
console.log('Solution 42: all tests passed');
```

**Approach:** The loop does what the second recursive call used to do: after the nested call, it changes `low` or `high` and goes round again. Only the smaller side becomes a nested call. That side has at most `(m - 1) / 2` items out of `m`, so every nested call works on less than half of the range above it, and the depth is at most about `log₂ n` plus one, even when the splits are lopsided. The big side costs no stack at all. The work done is the same as before: only the call stack changes.

**Dry run:** `quickSortSmallFirst([1, 2, 3, 4, 5, 6, 7])`.

| Pass | Range | Pivot | `boundary` | Left / right size | Nested call | Then |
|---|---|---|---|---|---|---|
| 1 | 0..6 | 7 | 6 | 6 / 0 | `sortRange(7, 6, 2)` returns at once | `high = 5` |
| 2 | 0..5 | 6 | 5 | 5 / 0 | `sortRange(6, 5, 2)` returns at once | `high = 4` |
| 3 | 0..4 | 5 | 4 | 4 / 0 | `sortRange(5, 4, 2)` returns at once | `high = 3` |
| 4-6 | 0..3, 0..2, 0..1 | 4, 3, 2 | 3, 2, 1 | the same shape | depth 2 again | `high` shrinks to 0 |

At `low == high == 0` the loop ends. The deepest call had depth 2.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) for the copy. The call stack is O(log n) in every case, which the plain recursion cannot promise.

**Edge cases:** An empty array makes one call of depth 1. Sorted and reversed inputs stay at depth 2. Equal sizes go left by the stated rule, so the depth numbers are repeatable.

**Additional test:** a sorted array of 500 items reaches only depth 2 (also asserted above).

### Solution 43: Quicksort Without Recursion

```js
const assert = require('node:assert/strict');

function quickSortStack(items) {
  const sorted = [...items];
  const pending = [];
  if (sorted.length >= 2) {
    pending.push({ low: 0, high: sorted.length - 1 });
  }
  let maxPending = pending.length;

  while (pending.length > 0) {
    const range = pending.pop();
    const low = range.low;
    const high = range.high;
    const pivot = sorted[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (sorted[scan] < pivot) {
        const spare = sorted[scan];
        sorted[scan] = sorted[boundary];
        sorted[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = sorted[boundary];
    sorted[boundary] = sorted[high];
    sorted[high] = moved;
    if (high - boundary >= 2) {
      pending.push({ low: boundary + 1, high }); // right range first, so the left one is popped first
    }
    if (boundary - low >= 2) {
      pending.push({ low, high: boundary - 1 });
    }
    if (pending.length > maxPending) {
      maxPending = pending.length;
    }
  }
  return { sorted, maxPending };
}

function isAscending(values) {
  for (let index = 1; index < values.length; index++) {
    if (values[index - 1] > values[index]) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(quickSortStack([9, 4, 7, 1, 8, 2, 6, 3, 5]), { sorted: [1, 2, 3, 4, 5, 6, 7, 8, 9], maxPending: 2 });
assert.deepEqual(quickSortStack([]), { sorted: [], maxPending: 0 });
assert.deepEqual(quickSortStack([2, 1]), { sorted: [1, 2], maxPending: 1 });
assert.deepEqual(quickSortStack([7]), { sorted: [7], maxPending: 0 });
const tenSorted = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
assert.deepEqual(quickSortStack(tenSorted), { sorted: tenSorted, maxPending: 1 }); // additional test: a sorted input keeps one range waiting
const jumbled = [];
for (let index = 0; index < 1000; index++) {
  jumbled.push((index * 617) % 1000);
}
assert.ok(isAscending(quickSortStack(jumbled).sorted));
console.log('Solution 43: all tests passed');
```

**Approach:** Each recursive call of the earlier versions needed only `low` and `high`, so the to-do list of calls becomes an array of `{ low, high }` objects. Popping a range plays the part of "the current call". Pushing the two sub-ranges plays the part of the two recursive calls. A range of fewer than two items is never pushed, which is the base case. The right range goes in first so the left comes off first, which matches the order of the recursive version. The loop ends when the stack is empty.

**Dry run:** `quickSortStack([9, 4, 7, 1, 8, 2, 6, 3, 5])`.

| Round | Popped | Pivot | `boundary` | Stack afterwards (bottom to top) |
|---|---|---|---|---|
| start | | | | `0..8` |
| 1 | 0..8 | 5 | 4 | `5..8`, `0..3` |
| 2 | 0..3 | 3 | 2 | `5..8`, `0..1` |
| 3 | 0..1 | 2 | 1 | `5..8` |
| 4 | 5..8 | 8 | 7 | `5..6` |
| 5 | 5..6 | 6 | 5 | (empty) |

The stack held two ranges after rounds 1 and 2, so `maxPending` is 2.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) for the copy, plus the stack, which holds O(log n) ranges on average and up to O(n) in the worst case.

**Edge cases:** Empty and one-item arrays never push, so the loop never runs. Sorted input pushes one range at a time.

**Additional test:** `quickSortStack` on `[1, ..., 10]` returns `maxPending: 1` (also asserted above).

### Solution 44: Small Range Cutoff

```js
const assert = require('node:assert/strict');

function hybridQuickSort(items, cutoff) {
  const sorted = [...items];
  let partitions = 0;
  let insertionRuns = 0;

  function insertionSortRange(low, high) {
    for (let next = low + 1; next <= high; next++) {
      const held = sorted[next];
      let slot = next - 1;
      while (slot >= low && sorted[slot] > held) {
        sorted[slot + 1] = sorted[slot];
        slot -= 1;
      }
      sorted[slot + 1] = held;
    }
  }

  function sortRange(low, high) {
    const size = high - low + 1;
    if (size < 2) {
      return;
    }
    if (size <= cutoff) {
      insertionRuns += 1;
      insertionSortRange(low, high);
      return;
    }
    const pivot = sorted[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (sorted[scan] < pivot) {
        const spare = sorted[scan];
        sorted[scan] = sorted[boundary];
        sorted[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = sorted[boundary];
    sorted[boundary] = sorted[high];
    sorted[high] = moved;
    partitions += 1;
    sortRange(low, boundary - 1);
    sortRange(boundary + 1, high);
  }

  sortRange(0, sorted.length - 1);
  return { sorted, partitions, insertionRuns };
}

const nine = [9, 4, 7, 1, 8, 2, 6, 3, 5];
const ascending = [1, 2, 3, 4, 5, 6, 7, 8, 9];
assert.deepEqual(hybridQuickSort(nine, 3), { sorted: ascending, partitions: 3, insertionRuns: 2 });
assert.deepEqual(hybridQuickSort(nine, 9), { sorted: ascending, partitions: 0, insertionRuns: 1 });
assert.deepEqual(hybridQuickSort(nine, 1), { sorted: ascending, partitions: 5, insertionRuns: 0 }); // additional test: cutoff 1 is plain quicksort
assert.deepEqual(hybridQuickSort([], 4), { sorted: [], partitions: 0, insertionRuns: 0 });
assert.deepEqual(hybridQuickSort([5], 4), { sorted: [5], partitions: 0, insertionRuns: 0 });
assert.deepEqual(hybridQuickSort([3, 3, 1, 3], 2), { sorted: [1, 3, 3, 3], partitions: 1, insertionRuns: 1 });
assert.deepEqual(nine, [9, 4, 7, 1, 8, 2, 6, 3, 5]);
console.log('Solution 44: all tests passed');
```

**Approach:** The range size decides everything. Fewer than two items is the base case. A small range, up to `cutoff` items, goes to an insertion sort that works only on `low..high`: its loop starts at `low + 1` and its `while` stops at `low`, so it never touches the items to the left. A bigger range gets the usual Lomuto partition and two recursive calls without the pivot. Because partitions and insertion runs are counted separately, the two extremes are easy to see: cutoff 1 never uses insertion sort, and a cutoff of at least `n` never partitions.

**Dry run:** `hybridQuickSort([9, 4, 7, 1, 8, 2, 6, 3, 5], 3)`.

| Range | Size | Action | Array afterwards |
|---|---|---|---|
| 0..8 | 9 | partition, pivot 5, `boundary` 4 | 4 1 2 3 5 7 6 9 8 |
| 0..3 | 4 | partition, pivot 3, `boundary` 2 | 1 2 3 4 5 7 6 9 8 |
| 0..1 | 2 | insertion run (already in order) | 1 2 3 4 5 7 6 9 8 |
| 5..8 | 4 | partition, pivot 8, `boundary` 7 | 1 2 3 4 5 7 6 8 9 |
| 5..6 | 2 | insertion run: 7 and 6 swap | 1 2 3 4 5 6 7 8 9 |

The one-item ranges `3..3` and `8..8` do nothing. Totals: 3 partitions, 2 insertion runs.

**Time complexity:** O(n log n) on average and O(n²) in the worst case, where n is `items.length` (the cutoff is a constant, so the small sorts add only a constant factor per leaf).

**Space complexity:** O(n) for the copy; the call stack is O(log n) on average.

**Edge cases:** Empty and one-item inputs do nothing. A cutoff of at least `n` makes the whole call one insertion sort. Equal items are handled by the same loops.

**Additional test:** `hybridQuickSort(nine, 1)` returns 5 partitions and 0 insertion runs (also asserted above).

### Solution 45: Comparisons From a Recurrence

```js
const assert = require('node:assert/strict');

function recurrenceCosts(n) {
  const balanced = [0];
  const worst = [0];
  const average = [0];
  for (let size = 1; size <= n; size++) {
    const left = Math.floor((size - 1) / 2);
    balanced.push(size - 1 + balanced[left] + balanced[size - 1 - left]);
    worst.push(size - 1 + worst[size - 1]);
    let pairTotal = 0;
    for (let place = 0; place < size; place++) {
      pairTotal += average[place] + average[size - 1 - place];
    }
    average.push(size - 1 + pairTotal / size);
  }
  return {
    balanced: balanced[n],
    worst: worst[n],
    average: Math.round(average[n] * 100) / 100,
  };
}

assert.deepEqual(recurrenceCosts(7), { balanced: 10, worst: 21, average: 13.49 });
assert.deepEqual(recurrenceCosts(1), { balanced: 0, worst: 0, average: 0 });
assert.deepEqual(recurrenceCosts(3), { balanced: 2, worst: 3, average: 2.67 });
assert.deepEqual(recurrenceCosts(100), { balanced: 480, worst: 4950, average: 647.85 }); // additional test
assert.equal(recurrenceCosts(50).worst, 50 * 49 / 2);
const big = recurrenceCosts(1000);
assert.ok(big.balanced <= big.average && big.average <= big.worst);
console.log('Solution 45: all tests passed');
```

**Approach:** Each cost depends only on costs of smaller sizes, so three arrays are filled from size 1 upward and the earlier entries are read back. Balanced splits use `left = floor((size - 1) / 2)`. The worst split always leaves `size - 1` items on one side and none on the other. For the average, each of the `size` possible pivot places is equally likely, so the average is the partition cost plus the mean of `average[place] + average[size - 1 - place]`. The first answer matches problem 25's `n(n - 1) / 2` for the worst case. Rounding is done only at the end, so errors do not pile up.

**Dry run:** the tables for sizes up to 7 (average shown to 2 decimals).

| `size` | balanced | worst | average |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 |
| 3 | 2 | 3 | 2.67 |
| 4 | 4 | 6 | 4.83 |
| 5 | 6 | 10 | 7.4 |
| 6 | 8 | 15 | 10.3 |
| 7 | 10 | 21 | 13.49 |

For size 3 the average is `2 + (1 + 0 + 1) / 3 = 2.67`: the pairs are `average[0] + average[2]`, `average[1] + average[1]` and `average[2] + average[0]`.

**Time complexity:** O(n²), where n is the argument: the average's inner loop runs `size` times for each size. Balanced and worst alone would need O(n).

**Space complexity:** O(n) for the three tables.

**Edge cases:** `n = 0` and `n = 1` give zeros. The balanced value grows like `n log₂ n`, the worst like `n² / 2`, and the average lies between them (about 1.39 times the balanced growth).

**Additional test:** `recurrenceCosts(100)` is `{ balanced: 480, worst: 4950, average: 647.85 }` (also asserted above).

### Solution 46: Worst Order Among All Orders

```js
const assert = require('node:assert/strict');

function countComparisons(order) {
  const work = [...order];
  let comparisons = 0;

  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      comparisons += 1;
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    sortRange(low, boundary - 1);
    sortRange(boundary + 1, high);
  }

  sortRange(0, work.length - 1);
  return comparisons;
}

function exploreOrders(n) {
  let orders = 0;
  let fewest = Infinity;
  let most = -1;
  let mostCount = 0;
  const used = [];
  for (let value = 0; value <= n; value++) {
    used.push(false);
  }
  const order = [];

  function build() {
    if (order.length === n) {
      const cost = countComparisons(order);
      orders += 1;
      if (cost < fewest) {
        fewest = cost;
      }
      if (cost > most) {
        most = cost;
        mostCount = 1;
      } else if (cost === most) {
        mostCount += 1;
      }
      return;
    }
    for (let value = 1; value <= n; value++) {
      if (!used[value]) {
        used[value] = true; // choose
        order.push(value);
        build(); // explore
        order.pop(); // undo
        used[value] = false;
      }
    }
  }

  build();
  return { orders, fewest, most, mostCount };
}

assert.deepEqual(exploreOrders(3), { orders: 6, fewest: 2, most: 3, mostCount: 4 });
assert.deepEqual(exploreOrders(1), { orders: 1, fewest: 0, most: 0, mostCount: 1 });
assert.deepEqual(exploreOrders(0), { orders: 1, fewest: 0, most: 0, mostCount: 1 });
assert.deepEqual(exploreOrders(4), { orders: 24, fewest: 4, most: 6, mostCount: 8 });
assert.deepEqual(exploreOrders(6), { orders: 720, fewest: 8, most: 15, mostCount: 32 }); // additional test
assert.equal(exploreOrders(7).mostCount, 64); // 2 to the power n - 1
console.log('Solution 46: all tests passed');
```

**Approach:** `exploreOrders` has two parts. `countComparisons` is the counted quicksort from earlier problems. `build` generates the orders by **choose, explore, undo**: it places an unused value, recurses to fill the next slot, then removes the value so the next candidate can take its place. Each finished order is scored. The worst case is `n(n - 1) / 2`, and the count of orders reaching it is `2^(n - 1)`: at every step the last item of the range must be its smallest or biggest, which is two choices per step. Sorted input is only one of those orders.

**Dry run:** `exploreOrders(3)`; the orders appear in this sequence.

| Order | Comparisons | `fewest` | `most` | `mostCount` |
|---|---|---|---|---|
| 1 2 3 | 3 | 3 | 3 | 1 |
| 1 3 2 | 2 | 2 | 3 | 1 |
| 2 1 3 | 3 | 2 | 3 | 2 |
| 2 3 1 | 3 | 2 | 3 | 3 |
| 3 1 2 | 2 | 2 | 3 | 3 |
| 3 2 1 | 3 | 2 | 3 | 4 |

Order `1 2 3` costs 2 comparisons for pivot 3 and 1 more for the range `[1, 2]`.

**Time complexity:** O(n! · n²), where n is the argument: n! orders, each sorted with at most `n(n - 1) / 2` comparisons.

**Space complexity:** O(n) auxiliary: the `used` and `order` arrays, one copy per order, and recursion of depth about n.

**Edge cases:** `n = 0` has one (empty) order costing 0. `n = 1` also costs 0. For `n = 2` both orders cost 1.

**Additional test:** `exploreOrders(6)` is `{ orders: 720, fewest: 8, most: 15, mostCount: 32 }` (also asserted above).

### Solution 47: Quickselect by Distance

```js
const assert = require('node:assert/strict');

function kthClosest(items, target, k) {
  const work = [...items];

  function comesBefore(first, second) {
    const firstGap = Math.abs(first - target);
    const secondGap = Math.abs(second - target);
    if (firstGap !== secondGap) {
      return firstGap < secondGap;
    }
    return first < second; // equally far: the smaller number comes first
  }

  const place = k - 1;
  let low = 0;
  let high = work.length - 1;
  while (low < high) {
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      if (comesBefore(work[scan], pivot)) {
        const spare = work[scan];
        work[scan] = work[boundary];
        work[boundary] = spare;
        boundary += 1;
      }
    }
    const moved = work[boundary];
    work[boundary] = work[high];
    work[high] = moved;
    if (boundary === place) {
      return work[boundary];
    }
    if (place < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
  return work[low];
}

const stops = [10, 4, 7, 15, 1, 9];
assert.equal(kthClosest(stops, 8, 3), 10);
assert.equal(kthClosest(stops, 8, 5), 1);
assert.equal(kthClosest(stops, 8, 1), 7); // additional test: 7 and 9 tie, the smaller wins
assert.equal(kthClosest(stops, 8, 6), 15);
assert.equal(kthClosest([5], 100, 1), 5);
assert.equal(kthClosest([2, 6, 4], 4, 2), 2);
assert.equal(kthClosest([-5, 5, 0, 6], 1, 3), 6);
assert.equal(kthClosest([3, 3, 3], 3, 2), 3);
assert.deepEqual(stops, [10, 4, 7, 15, 1, 9]);
console.log('Solution 47: all tests passed');
```

**Approach:** Quickselect never needs the numbers themselves, only the order they imply. So the order lives in one helper, `comesBefore`, and the partition loop asks it instead of using `<`. The distance rule alone is not enough, because items at equal distance would be neither before nor after each other and the choice between them would be arbitrary. The tie rule fixes that: two different values always have a clear order, and two equal values really are interchangeable. Everything else is the narrowing loop of problem 38 around place `k - 1`.

**Dry run:** `kthClosest([10, 4, 7, 15, 1, 9], 8, 3)`, place 2. The distances are 2, 4, 1, 7, 7, 1.

| Range | Pivot (distance) | Items before it | `boundary` | Array afterwards | Decision |
|---|---|---|---|---|---|
| 0..5 | 9 (1) | 7 only | 1 | 7 9 10 15 1 4 | 2 > 1: `low = 2` |
| 2..5 | 4 (4) | 10 only | 3 | 7 9 10 4 1 15 | 2 < 3: `high = 2` |
| 2..2 | | | | | loop ends: `work[2]` is 10 |

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`.

**Space complexity:** O(n) auxiliary for the copy; O(1) beyond that, because the loop has no recursion.

**Edge cases:** One item is returned at once. Duplicates of a value are interchangeable, so ties between equal numbers do not matter. `k = n` returns the farthest item, and among equally far ones the biggest.

**Additional test:** `kthClosest(stops, 8, 1)` returns `7`, not `9`, because the distances tie (also asserted above).

### Solution 48: Instrumented Sorter

```js
const assert = require('node:assert/strict');

const RULES = ['first', 'last', 'middle', 'median'];

function chooseIndex(rule, work, low, high) {
  const middle = Math.floor((low + high) / 2);
  if (rule === 'first') {
    return low;
  }
  if (rule === 'last') {
    return high;
  }
  if (rule === 'middle') {
    return middle;
  }
  const firstValue = work[low];
  const middleValue = work[middle];
  const lastValue = work[high];
  if ((firstValue <= middleValue && middleValue <= lastValue) || (lastValue <= middleValue && middleValue <= firstValue)) {
    return middle;
  }
  if ((middleValue <= firstValue && firstValue <= lastValue) || (lastValue <= firstValue && firstValue <= middleValue)) {
    return low;
  }
  return high;
}

class PivotLab {
  constructor(items) {
    this.items = [...items];
  }

  measure(rule) {
    if (!RULES.includes(rule)) {
      throw new Error('Unknown pivot rule: ' + rule);
    }
    const work = [...this.items];
    let comparisons = 0;
    let maxDepth = 0;

    function sortRange(low, high, depth) {
      if (low >= high) {
        return;
      }
      if (depth > maxDepth) {
        maxDepth = depth;
      }
      const chosen = chooseIndex(rule, work, low, high);
      let spare = work[chosen];
      work[chosen] = work[high];
      work[high] = spare;
      const pivot = work[high];
      let boundary = low;
      for (let scan = low; scan < high; scan++) {
        comparisons += 1;
        if (work[scan] < pivot) {
          spare = work[scan];
          work[scan] = work[boundary];
          work[boundary] = spare;
          boundary += 1;
        }
      }
      spare = work[boundary];
      work[boundary] = work[high];
      work[high] = spare;
      sortRange(low, boundary - 1, depth + 1);
      sortRange(boundary + 1, high, depth + 1);
    }

    sortRange(0, work.length - 1, 1);
    return { comparisons, maxDepth, sorted: work };
  }

  report() {
    const counts = {};
    for (const rule of RULES) {
      counts[rule] = this.measure(rule).comparisons;
    }
    return counts;
  }

  bestRule() {
    let best = RULES[0];
    let fewest = this.measure(best).comparisons;
    for (const rule of RULES) {
      const comparisons = this.measure(rule).comparisons;
      if (comparisons < fewest) {
        fewest = comparisons;
        best = rule;
      }
    }
    return best;
  }
}

const sevenSorted = [1, 2, 3, 4, 5, 6, 7];
const lab = new PivotLab(sevenSorted);
assert.deepEqual(lab.report(), { first: 21, last: 21, middle: 10, median: 10 });
assert.equal(new PivotLab([]).bestRule(), 'first');
assert.deepEqual(lab.measure('median'), { comparisons: 10, maxDepth: 2, sorted: sevenSorted });
assert.equal(lab.measure('last').maxDepth, 6);
assert.deepEqual(lab.measure('last'), lab.measure('last')); // measuring again changes nothing
assert.throws(() => lab.measure('random'), /Unknown pivot rule: random/);
const pipe = new PivotLab([1, 3, 5, 7, 9, 8, 6, 4, 2]); // additional test: an organ-pipe order
assert.deepEqual(pipe.report(), { first: 23, last: 24, middle: 24, median: 19 });
assert.equal(pipe.bestRule(), 'median');
assert.equal(new PivotLab([4, 4, 4, 4]).bestRule(), 'first'); // all rules tie
console.log('Solution 48: all tests passed');
```

**Approach:** The class separates three jobs. `chooseIndex` turns a rule name into an index, so the sorting code is written once for all rules. `measure` validates the rule first (so a bad name fails even on an empty array), works on a fresh copy, counts comparisons and tracks the nesting depth of calls on ranges of two or more items. `report` and `bestRule` call `measure` rather than repeating the sort. In `bestRule` the comparison is strict `<`, so the first rule in the list wins every tie, as the problem asked.

**Dry run:** `measure('median')` on `[1, 2, 3, 4, 5, 6, 7]`.

| Range | First, middle, last | Median at index | Pivot | `boundary` | Comparisons | Depth |
|---|---|---|---|---|---|---|
| 0..6 | 1, 4, 7 | 3 | 4 | 3 | 6 | 1 |
| 0..2 | 1, 2, 3 | 1 | 2 | 1 | 2 | 2 |
| 4..6 | 5, 6, 7 | 5 | 6 | 5 | 2 | 2 |

The total is 10 comparisons and the deepest call has depth 2. With `'last'` the same input makes 6 nested partitions and 21 comparisons.

**Time complexity:** One `measure` is O(n log n) on average and O(n²) in the worst case, where n is the number of items; `report` and `bestRule` make four calls, which is the same order.

**Space complexity:** O(n) for the copy made by each `measure`, plus a call stack as deep as `maxDepth`.

**Edge cases:** An empty or one-item array gives 0 comparisons and depth 0 for every rule, so `bestRule` returns `'first'`. An unknown rule throws, even for empty data. The stored `items` are never sorted.

**Additional test:** the organ-pipe order `[1, 3, 5, 7, 9, 8, 6, 4, 2]` reports `{ first: 23, last: 24, middle: 24, median: 19 }` (also asserted above).

### Solution 49: Three-Way Quickselect

```js
const assert = require('node:assert/strict');

function kthSmallestThreeWay(items, k) {
  const work = [...items];
  const place = k - 1;
  let low = 0;
  let high = work.length - 1;
  let partitions = 0;
  while (low < high) {
    const pivot = work[high];
    let lessEnd = low;
    let scan = low;
    let greaterStart = high;
    while (scan <= greaterStart) {
      if (work[scan] < pivot) {
        const spare = work[scan];
        work[scan] = work[lessEnd];
        work[lessEnd] = spare;
        lessEnd += 1;
        scan += 1;
      } else if (work[scan] > pivot) {
        const spare = work[scan];
        work[scan] = work[greaterStart];
        work[greaterStart] = spare;
        greaterStart -= 1; // the item that arrived at scan has not been looked at yet
      } else {
        scan += 1;
      }
    }
    partitions += 1;
    if (place < lessEnd) {
      high = lessEnd - 1;
    } else if (place > greaterStart) {
      low = greaterStart + 1;
    } else {
      return { value: pivot, partitions }; // the place is inside the equal band
    }
  }
  return { value: work[low], partitions };
}

const mixed = [5, 3, 5, 1, 5, 5, 2, 5];
assert.deepEqual(kthSmallestThreeWay(mixed, 2), { value: 2, partitions: 2 });
assert.deepEqual(kthSmallestThreeWay([7, 7, 7, 7, 7], 3), { value: 7, partitions: 1 });
assert.deepEqual(kthSmallestThreeWay(mixed, 1), { value: 1, partitions: 2 });
assert.deepEqual(kthSmallestThreeWay(mixed, 8), { value: 5, partitions: 1 });
assert.deepEqual(kthSmallestThreeWay([7], 1), { value: 7, partitions: 0 });
assert.deepEqual(kthSmallestThreeWay([2, 1], 2), { value: 2, partitions: 1 });
assert.deepEqual(kthSmallestThreeWay(new Array(60).fill(7), 30), { value: 7, partitions: 1 }); // additional test: the Lomuto loop would need 30
assert.deepEqual(mixed, [5, 3, 5, 1, 5, 5, 2, 5]);
console.log('Solution 49: all tests passed');
```

**Approach:** Each pass partitions into three bands: smaller than the pivot, equal to it, bigger. Everything in the equal band is already at its final place, so the wanted place can be compared with both markers. Left of `lessEnd`: the answer is among the smaller items. Right of `greaterStart`: it is among the bigger ones. Otherwise it is inside the band, and the answer is the pivot value itself, whatever else is in the band. With a Lomuto loop, equal items would not be removed this way and an all-equal array would need one pass per item.

**Dry run:** `kthSmallestThreeWay([5, 3, 5, 1, 5, 5, 2, 5], 2)`, place 1.

| Range | Pivot | `lessEnd` | `greaterStart` | Array afterwards | Decision |
|---|---|---|---|---|---|
| 0..7 | 5 | 3 | 7 | 3 1 2 5 5 5 5 5 | place 1 < 3: `high = 2` |
| 0..2 | 2 | 1 | 1 | 1 2 3 5 5 5 5 5 | place 1 is inside the band 1..1: return 2 |

Two partitions ran.

**Time complexity:** O(n) on average and O(n²) in the worst case, where n is `items.length`; many repeated values make it faster.

**Space complexity:** O(n) auxiliary for the copy; O(1) beyond that.

**Edge cases:** A single item returns at once with no partition. When all items are equal, one partition answers any `k`. `k = n` and `k = 1` work like any other place.

**Additional test:** `kthSmallestThreeWay(new Array(60).fill(7), 30)` needs one partition (also asserted above).

### Solution 50: Score Board Analytics

```js
const assert = require('node:assert/strict');

function swapItems(items, first, second) {
  const spare = items[first];
  items[first] = items[second];
  items[second] = spare;
}

// Lomuto partition of items[low..high]; returns the pivot's final index.
function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      swapItems(items, scan, boundary);
      boundary += 1;
    }
  }
  swapItems(items, boundary, high);
  return boundary;
}

// Puts the item that belongs at index place there; smaller items end up before it, bigger after.
function selectPlace(items, place) {
  let low = 0;
  let high = items.length - 1;
  while (low < high) {
    const boundary = lomutoPartition(items, low, high);
    if (boundary === place) {
      return;
    }
    if (place < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
}

function quickSortRange(items, low, high) {
  if (low >= high) {
    return;
  }
  const boundary = lomutoPartition(items, low, high);
  quickSortRange(items, low, boundary - 1);
  quickSortRange(items, boundary + 1, high);
}

class ScoreBoard {
  constructor() {
    this.scores = [];
  }

  add(score) {
    this.scores.push(score);
  }

  median() {
    const size = this.scores.length;
    if (size === 0) {
      throw new Error('No scores yet');
    }
    const work = [...this.scores];
    const upperPlace = Math.floor(size / 2);
    selectPlace(work, upperPlace);
    if (size % 2 === 1) {
      return work[upperPlace];
    }
    let lower = work[0];
    for (let index = 1; index < upperPlace; index++) {
      if (work[index] > lower) {
        lower = work[index]; // the biggest item before the upper middle place
      }
    }
    return (lower + work[upperPlace]) / 2;
  }

  topScores(k) {
    const size = this.scores.length;
    const wanted = k < size ? k : size;
    if (wanted === 0) {
      return [];
    }
    const work = [...this.scores];
    selectPlace(work, size - wanted);
    quickSortRange(work, size - wanted, size - 1);
    const best = [];
    for (let index = size - 1; index >= size - wanted; index--) {
      best.push(work[index]);
    }
    return best;
  }

  countAtLeast(limit) {
    const work = [...this.scores];
    let boundary = 0;
    for (let scan = 0; scan < work.length; scan++) {
      if (work[scan] < limit) {
        swapItems(work, scan, boundary);
        boundary += 1;
      }
    }
    return work.length - boundary;
  }
}

const board = new ScoreBoard();
for (const score of [72, 90, 55, 90, 81, 67]) {
  board.add(score);
}
assert.equal(board.median(), 76.5);
assert.deepEqual(board.topScores(3), [90, 90, 81]);
assert.equal(board.countAtLeast(70), 4);
assert.deepEqual(board.topScores(10), [90, 90, 81, 72, 67, 55]);
assert.deepEqual(board.topScores(0), []);
assert.equal(board.countAtLeast(100), 0);
assert.deepEqual(board.scores, [72, 90, 55, 90, 81, 67]); // queries never reorder the stored scores
board.add(60); // additional test: seven scores, an odd count
assert.equal(board.median(), 72);
assert.throws(() => new ScoreBoard().median(), /No scores yet/);
assert.deepEqual(new ScoreBoard().topScores(2), []);
console.log('Solution 50: all tests passed');
```

**Approach:** Three small tools do the work and the class methods only call them on copies. `selectPlace` is the quickselect loop: it ends with the right item at the asked index, smaller ones before it and bigger ones after. The median asks for the upper middle place; for an even count the lower middle is the biggest item before it, found with one scan. `topScores` places index `n - wanted`, so the top items fill the end, then sorts only that tail with the recursive sort and reads it backwards. `countAtLeast` is the boundary pass of worked example 1, with `< limit` as the small test.

**Dry run:** `topScores(3)` on the scores `72, 90, 55, 90, 81, 67` (place 3).

| Range | Pivot | `boundary` | Array afterwards | Decision |
|---|---|---|---|---|
| 0..5 | 67 | 1 | 55 67 72 90 81 90 | 3 > 1: `low = 2` |
| 2..5 | 90 | 4 | 55 67 72 81 90 90 | 3 < 4: `high = 3` |
| 2..3 | 81 | 3 | 55 67 72 81 90 90 | 3 equals place: stop |

Sorting the tail `3..5` leaves 81 90 90, and reading from the end gives `[90, 90, 81]`.

**Time complexity:** `median` and `countAtLeast` are O(n) on average; `topScores(k)` is O(n + k log k) on average. The worst case of the quickselect and quicksort parts is O(n²). Here n is the number of scores.

**Space complexity:** O(n) auxiliary for the copy each query makes, plus O(k) for the result of `topScores`.

**Edge cases:** An empty board throws from `median` and returns `[]` from `topScores`. `k = 0` returns `[]`; a `k` above the count returns every score. With one score, the median is that score.

**Additional test:** after adding 60, the seven scores have median `72` (also asserted above).

