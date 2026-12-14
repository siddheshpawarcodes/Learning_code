# Phase 6 Checkpoint: Searching and Sorting Algorithms

> **Time:** about 2.5 hours · **Pass mark:** 34 out of 42 points, and every coding task attempted
> **Covers:** all 8 topics of [Phase 6](../06-searching-and-sorting/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Where a question gives an array, work it out by hand and write the steps down, not only the answer.
2. Do **Part B** in your editor and terminal. Write your `assert` lines from the examples **before** each function, add at least two edge cases of your own, and run everything with `node`. Do **not** use the built-in `sort()`, and in the search tasks do not use `indexOf`, `includes` or `find`: the algorithms are the point.
3. Only then open the [answer key](#answer-key) and mark yourself honestly. Phase 7 reuses halving, merging and partitioning in almost every pattern, so a weak spot here becomes many weak spots there.

## Part A: Knowledge check (12 points, 1 point each)

1. A list has 40 items. How many comparisons does a linear search make in the best case, in the worst case, and on average when the target is present? Why can it say "not found" only after testing every item? What is wrong with a loop body `if (items[i] === target) { return i; } else { return -1; }`, and with `if (search(list, x))` as a test for "is `x` in the list?"
2. Binary search (inclusive range, floor middle) looks for `30` in `[3, 8, 14, 21, 27, 33, 40, 52, 61, 75, 88]`. List the middle index and its item in every round. What does it return, and what is `low` at the end?
3. (a) Why does `low = mid` (instead of `mid + 1`) never end on `[1, 2]` when searching for `2`? (b) At most how many middles does binary search look at in 1,000,000 sorted items? (c) What does it return for `3` in the unsorted array `[5, 1, 9, 3]`, and what should the answer be?
4. For the sorted array `[1, 3, 3, 3, 6, 8]` give the lower bound and the upper bound of `3` and of `5`. Use them to get the count of 3s, the index of the last 3, and the floor and ceiling of `5` (the largest item at most 5, the smallest item at least 5).
5. (a) A border search uses `high = mid`. Which loop condition goes with it, `low <= high` or `low < high`, and why must `high` start at `items.length`? (b) Where is the minimum of the rotated sorted array `[9, 11, 14, 2, 4, 6]`, and why is the last item the right one to compare the middle with?
6. Bubble sort (inner loop stops at `length - 1 - pass`) runs on `[4, 7, 2, 6, 1]`. Write the array after pass 1 and after pass 2. How many swaps will the whole sort make, and how do you know without finishing it?
7. Which of bubble, selection and insertion sort are stable? Use `[2a, 2b, 1]` (two equal 2s) to show how the unstable one breaks, and name the change that would make insertion sort unstable. Which of the three suits 10,000 items that are almost in order, and why?
8. (a) Merge `[2, 5, 9]` and `[1, 5, 7]`: give the result, the number of comparisons, and which `5` is taken first and why. (b) For merge sort on 8 items: how many levels, how many merges, what time in the best and worst case, and what extra memory?
9. (a) Lomuto partition of `[7, 3, 9, 1, 5, 4]` with the last item as pivot: give the array after the partition, the returned index, and the two ranges handled next. (b) Which input shapes make quicksort with a last-item pivot quadratic, how many comparisons for 6 items already in order, and what is one fix? (c) Is quicksort stable?
10. Counting sort on `[4, 2, 4, 0, 2, 3, 4]`: how many counters, and what are the counts and the prefix sums? In a stable version, which slot gets the rightmost `4`, and why do we walk from right to left? Give one input where counting sort is a bad choice.
11. LSD radix sort on `[38, 215, 47, 120, 9, 301]`: write the array after each of the three passes. Why does it start at the least significant digit, and why must each pass be stable?
12. To find the smallest difference between any two numbers, you sort a copy and compare only neighbours. (a) Why is that enough? (b) What is the total cost? (c) A function does `const sorted = nums.sort((a, b) => a - b)` and its caller later finds its own array reordered. Why, and what is the fix?

## Part B: Coding tasks (30 points, 5 points each)

### Task 1: Linear against binary

Write `compareSearches(sorted, target)` for an ascending array of distinct whole numbers. It runs **both** searches and returns `{ linear, binary }`: how many items a front-to-back scan tests (it stops at a hit; a miss tests all items), and how many middle items an inclusive-range binary search looks at.

```text
compareSearches([1, 3, 5, 7, 9, 11, 13], 7)   ->  { linear: 4, binary: 1 }
compareSearches([1, 3, 5, 7, 9, 11, 13], 2)   ->  { linear: 7, binary: 3 }
compareSearches([], 4)                        ->  { linear: 0, binary: 0 }
```

### Task 2: Count in a range

Write `countInRange(sorted, min, max)` that returns how many items `x` of an ascending array (duplicates allowed) have `min <= x && x <= max`, in `O(log n)` steps: no loop over the items and no `filter`. If `min > max`, return `0`.

```text
countInRange([1, 2, 2, 5, 5, 5, 9], 2, 5)    ->  5
countInRange([1, 2, 2, 5, 5, 5, 9], 5, 5)    ->  3
countInRange([1, 2, 2, 5, 5, 5, 9], 3, 4)    ->  0
countInRange([], 1, 5)                       ->  0
```

### Task 3: Insertion sort by a key

Write `insertionSortBy(items, keyOf)` that sorts `items` **in place**, ascending by `keyOf(item)`, and is **stable**. It returns the number of shifts (times an item moved one place to the right).

```text
const people = [{ name: 'Ana', age: 30 }, { name: 'Bo', age: 25 },
                { name: 'Cy', age: 30 }, { name: 'Di', age: 25 }]
insertionSortBy(people, (p) => p.age)    ->  3   people is now Bo, Di, Ana, Cy
insertionSortBy([9, 4, 7, 1], (x) => x)  ->  5   the array is now [1, 4, 7, 9]
```

### Task 4: Merge sort that counts inversions

Write `mergeSortCount(items)` that returns `{ sorted, inversions }`: a **new** ascending array (the input must not change) and the number of position pairs `i < j` with `items[i] > items[j]`, counted **during the merge**. Equal items are not inversions.

```text
mergeSortCount([3, 1, 2])    ->  { sorted: [1, 2, 3], inversions: 2 }
mergeSortCount([5, 1, 4, 2]) ->  { sorted: [1, 2, 4, 5], inversions: 4 }
mergeSortCount([2, 2, 1])    ->  { sorted: [1, 2, 2], inversions: 2 }
```

### Task 5: Kth largest by partitioning

Write `kthLargest(items, k)` that returns the `k`th largest item (`k = 1` is the largest) with **quickselect**: Lomuto partitions on a copy, and only the side that holds the answer is processed again. The input must not change. Throw a `RangeError` for a `k` that is not a whole number from `1` to `items.length`.

```text
kthLargest([7, 2, 9, 4, 4, 1], 1)  ->  9
kthLargest([7, 2, 9, 4, 4, 1], 3)  ->  4
kthLargest([5], 2)                 ->  throws RangeError
```

### Task 6: Ranks without comparing

Write `rankScores(scores, maxScore)` for whole-number scores from `0` to `maxScore`. Return the ranks **in the original order**: the highest score has rank 1, tied scores share a rank, and the rank after a tie skips (1, 2, 2, 4). Use a tally and one walk over the values from high to low, so the time is `O(n + maxScore)`: no sort, no nested loops. Throw a `RangeError` for a score that is not a whole number from `0` to `maxScore`.

```text
rankScores([88, 92, 88, 75], 100)  ->  [2, 1, 2, 4]
rankScores([100, 0, 100], 100)     ->  [1, 3, 1]
rankScores([101], 100)             ->  throws RangeError
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance; a question with several parts needs all its parts.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (and your own), 1 for being able to explain the function and trace it by hand on one example.
- **Pass:** 34 or more points out of 42, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Question 1; Task 1 (the linear scan) | [Linear Search](../06-searching-and-sorting/01-linear-search/lesson.md) |
| Questions 2, 3; Task 1 (the binary scan) | [Binary Search](../06-searching-and-sorting/02-binary-search/lesson.md) |
| Questions 4, 5; Task 2 | [Binary Search Variations and Boundary Handling](../06-searching-and-sorting/03-binary-search-variations/lesson.md) |
| Questions 6, 7; Task 3 | [Bubble, Selection and Insertion Sort](../06-searching-and-sorting/04-elementary-sorts/lesson.md) |
| Question 8; Task 4 | [Merge Sort](../06-searching-and-sorting/05-merge-sort/lesson.md) |
| Question 9; Task 5 | [Quicksort and Partitioning](../06-searching-and-sorting/06-quicksort/lesson.md) |
| Questions 10, 11; Task 6 (the tally) | [Counting Sort and Other Non-Comparison Sorts](../06-searching-and-sorting/07-counting-sort/lesson.md) |
| Question 12; Task 6 (original positions, ties) | [Sorting as a Problem-Solving Tool](../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) |

Re-read the lesson's "Common mistakes", redo problems 21-40 of those topics without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. Best case 1, worst case 40 (the last item, or a missing target), average `(40 + 1) / 2 = 20.5` for a present target. "Not found" claims that no item matches, and any untested item could still be the target. The loop body decides after the first item; the `-1` belongs after the loop. In `if (search(list, x))`, index `0` is falsy (a hit looks like a miss) and `-1` is truthy (a miss looks like a hit): test `!== -1`.
2. Middle 5 (item 33, too big, so `high = 4`); middle 2 (14, `low = 3`); middle 3 (21, `low = 4`); middle 4 (27, `low = 5`). Now `low > high`: it returns `-1` after 4 looks, and `low = 5` is the insertion position (30 goes before the 33).
3. (a) The middle is 0 and `1 < 2` sets `low = mid`, which is 0 again: nothing changes, forever. `mid + 1` always moves past the item just rejected. (b) `floor(log2 1000000) + 1 = 20`. (c) `-1`: the first middle holds `1` (too small, so indexes 0 and 1 go), the next holds `9` (too big, so the right side goes, with the `3` in it). The right answer is index 3. Binary search needs sorted data.
4. For `3`: lower bound 1, upper bound 4, so the count is `4 - 1 = 3` and the last index is `4 - 1 = 3`. For `5` both bounds are 4: the count is 0. The floor of `5` is the item before the upper bound, `items[3] = 3`; the ceiling is the item at the lower bound, `items[4] = 6` (none if that bound equals `length`).
5. (a) `low < high`: with `high = mid` the middle stays in range, so `low <= high` would repeat forever once `low === high`. `high` starts at `length` because "the answer is past the end" is legal and `length - 1` cannot express it. (b) Index 3 (the item `2`). A middle larger than the last item lies in the big left part, so the minimum is to its right; otherwise the middle is in the small right part and the minimum is there or to its left. The first item as anchor fails when the array is not rotated.
6. `[4, 2, 6, 1, 7]`, then `[2, 4, 1, 6, 7]`. The sort makes **7** swaps: every swap removes exactly one inversion, and there are 7 inverted pairs: (4,2), (4,1), (7,2), (7,6), (7,1), (2,1), (6,1).
7. Bubble and insertion sort are stable; selection sort is not: in `[2a, 2b, 1]` its first swap gives `[1, 2b, 2a]`. `>=` instead of `>` in insertion sort moves equal items past each other. Insertion sort suits almost-sorted data: it costs about `n` plus the few inversions.
8. (a) `[1, 2, 5, 5, 7, 9]` with 5 comparisons: (2,1), (2,5), (5,5), (9,5), (9,7). The left `5` goes first on a tie (`<=`), so equal items keep their order; the leftover `9` is copied without a comparison. (b) 3 levels and 7 merges (`n - 1`). `O(n log n)` in the best and worst case (each of the `log n` levels touches all `n` items), with `O(n)` extra memory for the merged arrays and a stack of depth `O(log n)`.
9. (a) `[3, 1, 4, 7, 5, 9]`, index 2: the pivot `4` is in its final place. Next: indexes 0 to 1 and 3 to 5. (b) Sorted, reversed and all-equal input: each partition peels off only the pivot, so the cost is `n(n - 1) / 2 = 15`. Fixes: a middle, median-of-three or random pivot (swapped to the end first), or a three-way partition for equal items. (c) No: a partition swaps items across the array, so equal items can change order.
10. Five counters (values 0 to 4): counts `[1, 0, 2, 1, 3]`, prefix sums `[1, 1, 3, 4, 7]` (the slot just after each key's block). The rightmost `4` goes to slot `7 - 1 = 6`, the next `4` to slot 5: walking from the right and decrementing keeps equal keys in their original order. It is a bad choice when the range is huge compared with `n` (10 numbers up to a billion) or the keys are not whole numbers.
11. Ones pass `[120, 301, 215, 47, 38, 9]`; tens pass `[301, 9, 215, 120, 38, 47]`; hundreds pass `[9, 38, 47, 120, 215, 301]`. The last pass has the final say, so it must be the most significant digit; earlier passes only decide ties, and a stable pass keeps the order they set.
12. (a) For sorted `a <= b <= c`, `c - a` is at least `b - a` and at least `c - b`: a pair that is not neighbours is never closer than the neighbours between them. (b) `O(n log n)` for the sort plus `O(n)` for the scan, so `O(n log n)`. (c) `sort` reorders the array it is called on and returns that same array, so `sorted` and `nums` are one array. Copy first: `[...nums].sort((a, b) => a - b)`.

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** Count the linear tests, then run the binary search with a counter after each middle is chosen:

```js
const assert = require('node:assert/strict');

function compareSearches(sorted, target) {
  let linear = 0;
  for (let i = 0; i < sorted.length; i += 1) {
    linear += 1;
    if (sorted[i] === target) {
      break;
    }
  }
  let binary = 0;
  let low = 0;
  let high = sorted.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    binary += 1;
    if (sorted[mid] === target) {
      break;
    } else if (sorted[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return { linear, binary };
}

const odds = [1, 3, 5, 7, 9, 11, 13];
assert.deepEqual(compareSearches(odds, 7), { linear: 4, binary: 1 });
assert.deepEqual(compareSearches(odds, 13), { linear: 7, binary: 3 });
assert.deepEqual(compareSearches(odds, 2), { linear: 7, binary: 3 });
assert.deepEqual(compareSearches([], 4), { linear: 0, binary: 0 });
const big = Array.from({ length: 1000 }, (_, i) => 2 * i);
assert.deepEqual(compareSearches(big, 1999), { linear: 1000, binary: 10 });
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** The count is the position just after the last `max` minus the position of the first item that is at least `min`. Both are border searches:

```js
const assert = require('node:assert/strict');

function bound(sorted, goesLeft) {
  let low = 0;
  let high = sorted.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (goesLeft(sorted[mid])) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function countInRange(sorted, min, max) {
  if (min > max) {
    return 0;
  }
  const lower = bound(sorted, (item) => item < min);
  const upper = bound(sorted, (item) => item <= max);
  return upper - lower;
}

const data = [1, 2, 2, 5, 5, 5, 9];
assert.equal(countInRange(data, 2, 5), 5);
assert.equal(countInRange(data, 5, 5), 3);
assert.equal(countInRange(data, 3, 4), 0);
assert.equal(countInRange(data, 0, 100), 7);
assert.equal(countInRange(data, 6, 2), 0);
assert.equal(countInRange([], 1, 5), 0);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Pick up the next item, shift every larger earlier item right, put it down. The strict `>` keeps the sort stable:

```js
const assert = require('node:assert/strict');

function insertionSortBy(items, keyOf) {
  let shifts = 0;
  for (let next = 1; next < items.length; next += 1) {
    const picked = items[next];
    let slot = next;
    while (slot > 0 && keyOf(items[slot - 1]) > keyOf(picked)) {
      items[slot] = items[slot - 1];
      shifts += 1;
      slot -= 1;
    }
    items[slot] = picked;
  }
  return shifts;
}

const people = [
  { name: 'Ana', age: 30 },
  { name: 'Bo', age: 25 },
  { name: 'Cy', age: 30 },
  { name: 'Di', age: 25 },
];
assert.equal(insertionSortBy(people, (p) => p.age), 3);
assert.deepEqual(people.map((p) => p.name), ['Bo', 'Di', 'Ana', 'Cy']);
const numbers = [9, 4, 7, 1];
assert.equal(insertionSortBy(numbers, (x) => x), 5);
assert.deepEqual(numbers, [1, 4, 7, 9]);
assert.equal(insertionSortBy([], (x) => x), 0);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** When a right item is taken, it jumps over every item still waiting on the left, so that many inversions are added. Taking the left item on a tie means equal items are never counted:

```js
const assert = require('node:assert/strict');

function mergeSortCount(items) {
  if (items.length <= 1) {
    return { sorted: items.slice(), inversions: 0 };
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSortCount(items.slice(0, middle));
  const right = mergeSortCount(items.slice(middle));
  const merged = [];
  let inversions = left.inversions + right.inversions;
  let l = 0;
  let r = 0;
  while (l < left.sorted.length && r < right.sorted.length) {
    if (left.sorted[l] <= right.sorted[r]) {
      merged.push(left.sorted[l]);
      l += 1;
    } else {
      merged.push(right.sorted[r]);
      r += 1;
      inversions += left.sorted.length - l;
    }
  }
  return { sorted: merged.concat(left.sorted.slice(l), right.sorted.slice(r)), inversions };
}

assert.deepEqual(mergeSortCount([3, 1, 2]), { sorted: [1, 2, 3], inversions: 2 });
assert.deepEqual(mergeSortCount([5, 1, 4, 2]), { sorted: [1, 2, 4, 5], inversions: 4 });
assert.deepEqual(mergeSortCount([2, 2, 1]), { sorted: [1, 2, 2], inversions: 2 });
assert.deepEqual(mergeSortCount([]), { sorted: [], inversions: 0 });
const original = [4, 1, 3, 1, 5, 2];
assert.equal(mergeSortCount(original).inversions, 7);
assert.deepEqual(original, [4, 1, 3, 1, 5, 2]);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** The `k`th largest belongs in place `length - k`. Each partition puts its pivot in its final place; if that is the wanted place we are done, otherwise only the side that holds it is partitioned again:

```js
const assert = require('node:assert/strict');

function kthLargest(items, k) {
  if (!Number.isInteger(k) || k < 1 || k > items.length) {
    throw new RangeError(`k must be a whole number from 1 to ${items.length}, got ${k}`);
  }
  const work = items.slice();
  const place = work.length - k;
  let low = 0;
  let high = work.length - 1;
  while (low < high) {
    const pivot = work[high];
    let boundary = low;
    for (let scan = low; scan < high; scan += 1) {
      if (work[scan] < pivot) {
        [work[boundary], work[scan]] = [work[scan], work[boundary]];
        boundary += 1;
      }
    }
    [work[boundary], work[high]] = [work[high], work[boundary]];
    if (boundary === place) {
      return work[place];
    }
    if (boundary < place) {
      low = boundary + 1;
    } else {
      high = boundary - 1;
    }
  }
  return work[place];
}

const data = [7, 2, 9, 4, 4, 1];
assert.equal(kthLargest(data, 1), 9);
assert.equal(kthLargest(data, 3), 4);
assert.equal(kthLargest(data, 6), 1);
assert.deepEqual(data, [7, 2, 9, 4, 4, 1]);
assert.equal(kthLargest([5], 1), 5);
assert.equal(kthLargest([3, 3, 3], 2), 3);
assert.throws(() => kthLargest([5], 2), RangeError);
assert.throws(() => kthLargest([5], 0), RangeError);
assert.throws(() => kthLargest([], 1), RangeError);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** A score's rank is one more than the number of strictly higher scores. Walking the values from high to low with a running count gives that for every value, and ties share a rank on their own:

```js
const assert = require('node:assert/strict');

function rankScores(scores, maxScore) {
  const counts = new Array(maxScore + 1).fill(0);
  for (const score of scores) {
    if (!Number.isInteger(score) || score < 0 || score > maxScore) {
      throw new RangeError(`score must be a whole number from 0 to ${maxScore}, got ${score}`);
    }
    counts[score] += 1;
  }
  const rankOf = new Array(maxScore + 1).fill(0);
  let higher = 0;
  for (let value = maxScore; value >= 0; value -= 1) {
    rankOf[value] = higher + 1;
    higher += counts[value];
  }
  return scores.map((score) => rankOf[score]);
}

assert.deepEqual(rankScores([88, 92, 88, 75], 100), [2, 1, 2, 4]);
assert.deepEqual(rankScores([100, 0, 100], 100), [1, 3, 1]);
assert.deepEqual(rankScores([], 100), []);
assert.deepEqual(rankScores([0, 0, 0], 0), [1, 1, 1]);
assert.throws(() => rankScores([101], 100), RangeError);
assert.throws(() => rankScores([7.5], 100), RangeError);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

Add up Parts A and B, scoring each task as described above, and compare with the pass mark.

**Next:** [Phase 7: Essential Problem-Solving Patterns](../07-problem-solving-patterns/README.md)
