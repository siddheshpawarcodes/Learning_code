# Bubble, Selection and Insertion Sort: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Binary Search Variations and Boundary Handling](../03-binary-search-variations/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write bubble, selection and insertion sort in place, ascending and descending, and trace each one by hand.
- Count comparisons, swaps and shifts exactly, and predict them from the shape of the input (sorted, reversed, nearly sorted).
- Improve bubble sort with early exit, a shrinking range and a last-swap shortcut, and explain what each saves.
- Test and explain stability, and sort words, records and parallel arrays by a key or a comparator.
- Stop after `k` rounds and say what is guaranteed: the `k` largest, the `k` smallest or a sorted prefix.
- Insert into a sorted prefix, relate swaps and shifts to inversions, and choose the right sort for a situation.

## The concept in brief

Bubble, selection and insertion sort rearrange an array **in place** with O(1) extra space and O(n²) time in the worst case, where `n` is the number of items. **Bubble** swaps out-of-order neighbours, so after `p` passes the `p` biggest items are home at the right end. **Selection** swaps the smallest waiting item to the front: always `n(n-1)/2` comparisons and at most `n - 1` swaps. **Insertion** slides each new item left into the sorted part: its **shifts** equal the number of **inversions** (pairs with the bigger item on the left), so it is quick on nearly sorted data. Bubble and insertion are **stable** with a strict comparison; plain selection is not. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
swap:        const spare = items[i]; items[i] = items[j]; items[j] = spare;
bubble:      for pass in 0..n-2, for index in 0..n-2-pass: compare items[index] with items[index + 1]
selection:   for start in 0..n-2: smallestIndex = start; scan start+1..n-1; swap start with smallestIndex
insertion:   for next in 1..n-1: value = items[next]; shift bigger items right; items[slot] = value
```

- **Build every sort by hand.** Never call the built-in sorting method (`sort` or `toSorted`), not even to check your answer: write the expected array as a literal instead.
- **Counting convention.** A **comparison** is one test of "is this pair out of order?" between two items. A **swap** is one exchange of two slots. A **shift** is one copy of an item one slot to the right in insertion sort. A loop test such as `slot > 0` is not a comparison.
- **In place by default.** Unless a problem says "on a copy", a sorting function changes the array it receives and returns that same array. Copy with `[...items]` when the input must stay untouched.
- **Strict tests.** Swap or shift only when the left item is strictly out of order, so equal items keep their order.
- Say what `n` is in every cost. Tests: `assert.deepEqual` for arrays and objects, `assert.equal` for numbers, strings and booleans.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: Words by Length, Ties in Order

**Restate the task.** Write `sortWordsByLength(words)`, which returns a **new** array with the words ordered from shortest to longest. Words of equal length must keep the order they had in the input. The input array must not change.

**Inputs and output.** `words`: an array of strings (maybe empty). Result: a new array.

**Solve it by hand first.** Take `['pear', 'fig', 'plum', 'kiwi', 'apple']`, with lengths 4, 3, 4, 4, 5. The shortest word is `fig`. Then come the three words of length 4 in their original order (`pear`, `plum`, `kiwi`), and `apple` is last: `['fig', 'pear', 'plum', 'kiwi', 'apple']`. Insertion sort with a strict "longer than" test produces exactly this, because a new word stops in front of a word that is not longer.

**Plan in pseudocode.**

```text
sorted = a copy of words
for next = 1 .. last index:
    word = sorted[next]; slot = next
    while slot > 0 and the word at slot - 1 is LONGER than word: shift it right, slot = slot - 1
    sorted[slot] = word
return sorted
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sortWordsByLength(words) {
  const sorted = [...words];
  for (let next = 1; next < sorted.length; next++) {
    const word = sorted[next];
    let slot = next;
    while (slot > 0 && sorted[slot - 1].length > word.length) {
      sorted[slot] = sorted[slot - 1];
      slot -= 1;
    }
    sorted[slot] = word;
  }
  return sorted;
}

const original = ['pear', 'fig', 'plum', 'kiwi', 'apple'];
assert.deepEqual(sortWordsByLength(original), ['fig', 'pear', 'plum', 'kiwi', 'apple']);
assert.deepEqual(original, ['pear', 'fig', 'plum', 'kiwi', 'apple']);
assert.deepEqual(sortWordsByLength([]), []);
console.log('sortWordsByLength works');
```

```output
sortWordsByLength works
```

**Trace of the first call.**

| `next` | `word` | Shifted | `sorted` afterwards |
|---|---|---|---|
| 1 | `fig` (3) | `pear` (4 is longer) | fig, pear, plum, kiwi, apple |
| 2 | `plum` (4) | none (`pear` is not longer) | fig, pear, plum, kiwi, apple |
| 3 | `kiwi` (4) | none | fig, pear, plum, kiwi, apple |
| 4 | `apple` (5) | none | fig, pear, plum, kiwi, apple |

**Why this shape?** The copy `[...words]` protects the caller. The strict `>` is what keeps `pear`, `plum` and `kiwi` in their original order: with `>=` they would reverse.

### Worked Example 2: Count the Inversions the Slow Way

**Restate the task.** An **inversion** is a pair of positions `left < right` where `items[left] > items[right]`. Write `countInversions(items)`, which returns how many inversions the array has. Later problems use this count to predict how many swaps a sort will make.

**Inputs and output.** `items`: an array of numbers. Result: a whole number, `0` for a sorted array.

**Solve it by hand first.** `[3, 1, 2]`: the pair (3, 1) is an inversion, (3, 2) is one, (1, 2) is not. Answer: 2. For `[2, 2]` the two equal items are not an inversion, because the test is strictly bigger.

**Plan in pseudocode.**

```text
inversions = 0
for each left position: for each right position after it: if items[left] > items[right]: inversions = inversions + 1
return inversions
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function countInversions(items) {
  let inversions = 0;
  for (let left = 0; left < items.length; left++) {
    for (let right = left + 1; right < items.length; right++) {
      if (items[left] > items[right]) {
        inversions += 1;
      }
    }
  }
  return inversions;
}

assert.equal(countInversions([3, 1, 2]), 2);
assert.equal(countInversions([1, 2, 3]), 0);
assert.equal(countInversions([3, 2, 1]), 3);
assert.equal(countInversions([2, 2]), 0);
assert.equal(countInversions([]), 0);
console.log('countInversions works');
```

```output
countInversions works
```

**Trace of the first call.**

| `left` | `right` | Pair | Inversion? | `inversions` afterwards |
|---|---|---|---|---|
| 0 | 1 | 3, 1 | yes | 1 |
| 0 | 2 | 3, 2 | yes | 2 |
| 1 | 2 | 1, 2 | no | 2 |

**Why this shape?** Two nested loops visit each pair once. That is `n(n-1)/2` comparisons, so this slow count is O(n²) time and O(1) extra space. A reversed array of 3 distinct items has all 3 pairs inverted, which equals `3 * 2 / 2`.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples, then **trace one example by hand** on paper: which pairs are compared, what moves?
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top and write one check per example, including an empty array and a one-item array.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table and its complexity lines.
4. **Tick the Practice status boxes** as you go.
5. Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | One Bubble Pass | Beginner | a single pass that swaps out-of-order neighbours |
| 2 | Trace the Passes | Beginner | recording a copy of the array after every pass |
| 3 | Plain Bubble Sort | Beginner | the full bubble sort with a shrinking range |
| 4 | Largest First Bubble | Beginner | reversing the comparison for descending order |
| 5 | Fix the Lost Value | Beginner | repairing a swap that has no spare variable |
| 6 | Index of the Smallest | Beginner | finding the position of the minimum from a start |
| 7 | Plain Selection Sort | Beginner | the full selection sort |
| 8 | Selection From the Back | Beginner | selecting the largest into the last place |
| 9 | Insert One Value | Beginner | shifting to insert into a sorted array |
| 10 | Plain Insertion Sort | Beginner | the full insertion sort |
| 11 | Order Checker | Beginner | finding the first out-of-order pair |
| 12 | Fix the Wrong Start | Beginner | repairing a selection sort that starts its search wrongly |
| 13 | Fix the Missing Placement | Beginner | repairing an insertion sort that never puts the card down |
| 14 | Words A to Z | Beginner | sorting strings and seeing capitals come first |
| 15 | Case-Blind Alphabet | Beginner | sorting by a lower-case key, keeping the spelling |
| 16 | Scoreboard by Score | Beginner | sorting objects by a numeric field, descending |
| 17 | Plain Bubble Cost | Beginner | counting comparisons and swaps of plain bubble sort |
| 18 | Selection Swap Count | Beginner | counting comparisons and swaps of selection sort |
| 19 | Landing Spots | Beginner | reporting where each picked-up card lands |
| 20 | Leave the Input Alone | Beginner | sorting a copy so the caller's array stays unchanged |
| 21 | Bubble With Early Exit | Basic | stopping when a pass makes no swap |
| 22 | Shrinking Passes | Basic | comparisons saved by skipping the finished tail |
| 23 | Selection Sort Reorders Ties | Basic | predicting how selection reorders equal keys |
| 24 | Fix the Unstable Insertion | Basic | repairing a `>=` that breaks stability |
| 25 | Stability Probe | Basic | testing any sort function for stability |
| 26 | Insertion Sort With a Comparator | Basic | one insertion sort for every order |
| 27 | Sort by Absolute Value | Basic | sorting by a computed key with stable ties |
| 28 | Keep the Pair Together | Basic | sorting two parallel arrays in step |
| 29 | k Largest After k Passes | Basic | what k bubble passes guarantee |
| 30 | Prefix After k Steps | Basic | the sorted prefix of insertion sort |
| 31 | Cheapest k Prices | Intermediate | stopping selection sort after k steps |
| 32 | Last Swap Position | Intermediate | remembering where the last swap happened |
| 33 | Stable Selection Sort | Intermediate | shifting instead of swapping to keep ties in order |
| 34 | Add a Batch to a Sorted List | Intermediate | repeated insertion into a sorted array |
| 35 | Insert Unique | Intermediate | inserting only when the value is absent |
| 36 | Sort the Newcomers | Intermediate | skipping the already sorted prefix |
| 37 | Sort the Indexes | Intermediate | sorting positions instead of values |
| 38 | Three Sorts, One Input | Intermediate | measuring all three sorts on one array |
| 39 | Sort Meter | Intermediate | a class that counts comparisons and swaps |
| 40 | Sorted Bag | Intermediate | a class that keeps its items sorted as they arrive |
| 41 | Cocktail Shaker Sort | Medium | bubbling in both directions |
| 42 | Double Selection | Medium | finding the minimum and maximum in one scan |
| 43 | Binary Insertion Sort | Medium | binary search to find the insertion spot |
| 44 | Minor Key First | Medium | sorting by two keys with two stable passes |
| 45 | Rabbits and Turtles | Medium | predicting the number of bubble passes |
| 46 | Swaps for the Other Direction | Medium | predicting swaps from inversions, descending |
| 47 | Median by Partial Selection | Medium | selection steps only as far as the middle |
| 48 | Within k of Home | Medium | testing how far items are from their sorted places |
| 49 | Choose the Cheapest Sort | Medium | comparing sorts under a cost model |
| 50 | Race Results Board | Medium | a class built on insertion into a sorted list |

## Problems

### Problem 01: One Bubble Pass

- **Difficulty:** Beginner
- **Concepts:** comparing neighbours, swap with a spare, counting swaps
- **Problem description:** Bubble sort is built from one repeated move, a **pass**. Write `bubbleOnePass(items)`, which walks once from the front, compares every neighbouring pair and swaps the pair when the left item is bigger. It changes the array in place and returns how many swaps it made.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of swaps. The array itself is changed.
- **Constraints:** `0 <= items.length <= 1000`. One pass compares each neighbouring pair exactly once, over the whole array.
- **Example:**

  ```text
  Input:  const a = [5, 1, 4, 2, 8];  bubbleOnePass(a)
  Output: 3, and a is now [1, 4, 2, 5, 8]
  Input:  const b = [1, 2, 3];  bubbleOnePass(b)
  Output: 0, and b is still [1, 2, 3]
  Input:  bubbleOnePass([])
  Output: 0
  ```

- **Explanation:** 5 and 1 swap, 5 and 4 swap, 5 and 2 swap, and then 5 meets the bigger 8, so nothing happens. The 5 was carried right until something bigger stopped it: three swaps.
- **Hints:**
  - **Hint 1:** A neighbouring pair is the positions `index` and `index + 1`. How many pairs does an array of n items have?
  - **Hint 2:** The loop must stop early enough that `index + 1` is still inside the array. A swap needs a spare variable.
  - **Hint 3:** `swaps = 0`; for each `index` while `index + 1` is a valid position: if `items[index]` is bigger than `items[index + 1]`, swap them and add 1 to `swaps`. Return `swaps`.
- **Starter code:**

  ```js
  function bubbleOnePass(items) {
    // TODO: one left-to-right pass, swap out-of-order neighbours, return the number of swaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Trace the Passes

- **Difficulty:** Beginner
- **Concepts:** plain bubble sort, shrinking range, copying a snapshot of an array
- **Problem description:** A teacher wants to show a class what each pass of bubble sort does. Write `bubblePassSnapshots(items)`, which runs a **plain** bubble sort on a copy and returns a copy of the array after every pass. A plain bubble sort makes exactly `items.length - 1` passes, and pass number `p` (counting from 0) compares pairs only up to index `items.length - 2 - p`. The input must not change.
- **Input:** `items`, an array of numbers.
- **Output:** An array of arrays: the array after pass 1, after pass 2, and so on. It is empty when there are fewer than two items.
- **Constraints:** `0 <= items.length <= 200`. Every snapshot must be its own copy, so a later pass cannot change an earlier snapshot.
- **Example:**

  ```text
  Input:  bubblePassSnapshots([5, 1, 4, 2, 8])
  Output: [[1, 4, 2, 5, 8], [1, 2, 4, 5, 8], [1, 2, 4, 5, 8], [1, 2, 4, 5, 8]]
  Input:  bubblePassSnapshots([2, 1])
  Output: [[1, 2]]
  Input:  bubblePassSnapshots([7])
  Output: []
  ```

- **Explanation:** Five items need 4 passes. Pass 1 carries the 5 to place 3, pass 2 fixes the 4, and the last two passes change nothing because plain bubble sort does not stop early.
- **Hints:**
  - **Hint 1:** If you push the working array itself into the result, every entry is the same array and shows only the final state.
  - **Hint 2:** Push a copy after each pass: `[...work]` creates a new array with the same items.
  - **Hint 3:** `work` = copy of `items`; for each pass from 0 to `length - 2`: for each `index` from 0 to `length - 2 - pass`, swap if out of order; then push a copy of `work`. Return the list of copies.
- **Starter code:**

  ```js
  function bubblePassSnapshots(items) {
    // TODO: sort a copy with plain bubble sort and record a copy of it after every pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Plain Bubble Sort

- **Difficulty:** Beginner
- **Concepts:** bubble sort, nested loops, shrinking range
- **Problem description:** Write `bubbleSortAscending(items)`, which sorts an array of numbers from smallest to largest by bubble sort. Work in place and return the same array. Use `items.length - 1` passes, and let each pass skip the part at the end that is already finished.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array, now in ascending order.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  bubbleSortAscending([5, 1, 4, 2, 8])
  Output: [1, 2, 4, 5, 8]
  Input:  bubbleSortAscending([3, 3, 1])
  Output: [1, 3, 3]
  Input:  bubbleSortAscending([])
  Output: []
  ```

- **Explanation:** Pass 1 carries the biggest item (8) to the end, pass 2 carries the next biggest, and so on. Equal items such as the two 3s are never swapped, because they are not out of order.
- **Hints:**
  - **Hint 1:** After one pass the biggest item is at the end. After two passes the two biggest are. How many passes are enough?
  - **Hint 2:** The inner loop can stop `pass` places earlier each time: `index < items.length - 1 - pass`.
  - **Hint 3:** for `pass` from 0 to `length - 2`: for `index` from 0 while `index < length - 1 - pass`: if `items[index] > items[index + 1]`, swap them. Return `items`.
- **Starter code:**

  ```js
  function bubbleSortAscending(items) {
    // TODO: passes of neighbour comparisons, each pass one step shorter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Largest First Bubble

- **Difficulty:** Beginner
- **Concepts:** descending order, flipping a comparison
- **Problem description:** A high-score table must list the biggest number first. Write `bubbleSortDescending(items)`, which sorts numbers from largest to smallest by bubble sort, in place, and returns the same array. Think about which item each pass now carries to the end of the unfinished part.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array in descending order.
- **Constraints:** `0 <= items.length <= 1000`. Equal items stay where they are relative to each other.
- **Example:**

  ```text
  Input:  bubbleSortDescending([3, 9, 4])
  Output: [9, 4, 3]
  Input:  bubbleSortDescending([1, 2, 2, 1])
  Output: [2, 2, 1, 1]
  Input:  bubbleSortDescending([5])
  Output: [5]
  ```

- **Explanation:** For descending order a pair is out of order when the left item is **smaller**. In `[3, 9, 4]` the first pass swaps 3 and 9, giving `[9, 3, 4]`, and the 3 then swaps with 4. Each pass carries the smallest waiting item to the end.
- **Hints:**
  - **Hint 1:** In ascending order a pair is out of order when the left item is bigger. What is it here?
  - **Hint 2:** Only the comparison changes. The loops and the swap stay the same.
  - **Hint 3:** Use bubble sort, but swap when `items[index] < items[index + 1]`.
- **Starter code:**

  ```js
  function bubbleSortDescending(items) {
    // TODO: bubble sort where "out of order" means the left item is smaller
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Fix the Lost Value

- **Difficulty:** Beginner
- **Concepts:** swap with a spare variable, repairing a bug
- **Problem description:** A learner's bubble sort returns `[1, 1, 2]` for the input `[3, 1, 2]`: the 3 has vanished and the 1 appears twice. The loops are correct, but the swap is not. Repair `repairBubbleSwap(items)` so that it sorts ascending in place and returns the same array.
- **Input:** `items`, an array of numbers.
- **Output:** The same array, sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. Change only the swap.
- **Example:**

  ```text
  Input:  repairBubbleSwap([3, 1, 2])
  Output: [1, 2, 3]
  Input:  repairBubbleSwap([4, 2, 2, 1])
  Output: [1, 2, 2, 4]
  Input:  repairBubbleSwap([])
  Output: []
  ```

- **Explanation:** The broken swap copies `items[index + 1]` into `items[index]`, which destroys the old `items[index]`, and then copies the new value back. Both slots end up holding the same number.
- **Hints:**
  - **Hint 1:** Run the broken swap by hand on `[3, 1]`. What does each of the two lines do to the array?
  - **Hint 2:** The first assignment overwrites a value that you still need. Where could you keep it safe?
  - **Hint 3:** Save `items[index]` in a spare variable, copy the neighbour into `items[index]`, then write the spare into `items[index + 1]`.
- **Starter code:**

  ```js
  function repairBubbleSwap(items) {
    for (let pass = 0; pass < items.length - 1; pass++) {
      for (let index = 0; index < items.length - 1 - pass; index++) {
        if (items[index] > items[index + 1]) {
          items[index] = items[index + 1];
          items[index + 1] = items[index];
          // TODO: this swap loses a value; fix it with a spare variable
        }
      }
    }
    return items;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Index of the Smallest

- **Difficulty:** Beginner
- **Concepts:** remembering a position instead of a value, strict `<`, ties
- **Problem description:** The key step of selection sort is finding where the smallest waiting item is. Write `indexOfSmallest(items, start)`, which returns the index of the smallest item among the places `start` to the end of the array. If several items tie for smallest, return the **first** of them. Return `-1` when `start` is not a valid place. Do not change the array.
- **Input:** `items`, an array of numbers; `start`, a whole number `>= 0`.
- **Output:** An index, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  indexOfSmallest([29, 10, 14, 37, 13], 0)
  Output: 1
  Input:  indexOfSmallest([29, 10, 14, 37, 13], 2)
  Output: 4
  Input:  indexOfSmallest([4, 2, 2, 5], 0)
  Output: 1
  Input:  indexOfSmallest([1, 2], 2)
  Output: -1
  ```

- **Explanation:** From place 2 the candidates are 14, 37 and 13, and 13 is at index 4. In `[4, 2, 2, 5]` the two 2s tie, so the first one (index 1) is the answer.
- **Hints:**
  - **Hint 1:** Keep the **position** of the best item so far. A value alone cannot be swapped later.
  - **Hint 2:** Start with `start` itself as the best position and scan the places after it.
  - **Hint 3:** If `start` is past the last place, return `-1`. Otherwise `best = start`; for each `index` after `start`: if `items[index]` is strictly smaller than `items[best]`, set `best = index`. Return `best`.
- **Starter code:**

  ```js
  function indexOfSmallest(items, start) {
    // TODO: return the index of the smallest item from start onwards (the first one on a tie)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Plain Selection Sort

- **Difficulty:** Beginner
- **Concepts:** selection sort, swapping into place
- **Problem description:** Write `selectionSortAscending(items)`, which sorts numbers from smallest to largest by selection sort: for each place from the front, find the smallest of the waiting items and swap it into that place. Work in place and return the same array.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array in ascending order.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  selectionSortAscending([29, 10, 14, 37, 13])
  Output: [10, 13, 14, 29, 37]
  Input:  selectionSortAscending([3, 1, 3, 1])
  Output: [1, 1, 3, 3]
  Input:  selectionSortAscending([])
  Output: []
  ```

- **Explanation:** Step 1 swaps the smallest (10) into place 0, step 2 swaps 13 into place 1, step 3 finds 14 already in place, and step 4 swaps 29 into place 3. After each step the front part is finished.
- **Hints:**
  - **Hint 1:** After step `s`, the first `s` places hold the `s` smallest items for good. Which places still need a search?
  - **Hint 2:** The outer loop needs `length - 1` steps: the last item is automatically right. The inner loop starts at `start + 1`.
  - **Hint 3:** for `start` from 0 to `length - 2`: `smallest = start`; for `index` from `start + 1` to the end: if `items[index] < items[smallest]`, `smallest = index`. Then swap places `start` and `smallest`.
- **Starter code:**

  ```js
  function selectionSortAscending(items) {
    // TODO: for each place, find the smallest waiting item and swap it into that place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Selection From the Back

- **Difficulty:** Beginner
- **Concepts:** selection sort mirrored, largest into the last unfinished place
- **Problem description:** Selection sort can also fill the array from the **back**. Write `selectionSortFromBack(items)`, which sorts ascending by repeatedly finding the largest item in the unfinished front part and swapping it into the last unfinished place. Work in place and return the same array.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array in ascending order.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  selectionSortFromBack([4, 1, 3, 2])
  Output: [1, 2, 3, 4]
  Input:  selectionSortFromBack([2, 2, 1])
  Output: [1, 2, 2]
  Input:  selectionSortFromBack([])
  Output: []
  ```

- **Explanation:** For `[4, 1, 3, 2]` the unfinished part is places 0 to 3. The largest is 4, which swaps into place 3, giving `[2, 1, 3, 4]`. Then places 0 to 2 are unfinished, and 3 is already last there. Finally 2 and 1 swap.
- **Hints:**
  - **Hint 1:** Let `end` be the last unfinished place. It starts at the last index and moves left.
  - **Hint 2:** The search runs over places 0 to `end`. Remember the position of the largest item.
  - **Hint 3:** for `end` from `length - 1` down to 1: `largest = 0`; for `index` from 1 to `end`: if `items[index] > items[largest]`, `largest = index`. Swap places `largest` and `end`.
- **Starter code:**

  ```js
  function selectionSortFromBack(items) {
    // TODO: for each end place, find the largest item in 0..end and swap it into the end place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Insert One Value

- **Difficulty:** Beginner
- **Concepts:** insertion into a sorted array, shifting, making room
- **Problem description:** A list is already sorted, and one new value arrives. Write `insertIntoSorted(sortedItems, value)`, which puts the value into the array **in place** so that it stays sorted, by shifting bigger items one place to the right. It returns the index where the value landed. If the array already holds equal values, the new value goes **after** them.
- **Input:** `sortedItems`, an array of numbers in ascending order (possibly empty); `value`, a number.
- **Output:** The index of the new value. The array itself grows by one.
- **Constraints:** `0 <= sortedItems.length <= 1000`. Do not build a second array and do not sort.
- **Example:**

  ```text
  Input:  const a = [2, 4, 6];  insertIntoSorted(a, 5)
  Output: 2, and a is now [2, 4, 5, 6]
  Input:  const b = [2, 4, 6];  insertIntoSorted(b, 9)
  Output: 3, and b is now [2, 4, 6, 9]
  Input:  const c = [2, 4];  insertIntoSorted(c, 2)
  Output: 1, and c is now [2, 2, 4]
  Input:  const d = [];  insertIntoSorted(d, 1)
  Output: 0, and d is now [1]
  ```

- **Explanation:** For `5` the 6 is bigger, so it shifts right and 5 lands at index 2. For `2` in `[2, 4]` only the 4 is strictly bigger, so the new 2 lands behind the old 2, at index 1.
- **Hints:**
  - **Hint 1:** Making room is the first job: add the value at the end with `push`, then slide it left.
  - **Hint 2:** While the left neighbour of the gap is strictly bigger than `value`, copy it one place right and move the gap left.
  - **Hint 3:** `slot = length`; `push(value)`; while `slot > 0` and `items[slot - 1] > value`: `items[slot] = items[slot - 1]`, `slot = slot - 1`. Then `items[slot] = value` and return `slot`.
- **Starter code:**

  ```js
  function insertIntoSorted(sortedItems, value) {
    // TODO: shift bigger items right, drop the value into the gap and return its index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Plain Insertion Sort

- **Difficulty:** Beginner
- **Concepts:** insertion sort, saving the picked-up value, shifting
- **Problem description:** Write `insertionSortAscending(items)`, which sorts numbers from smallest to largest by insertion sort: pick up each item from place 1 onwards, slide the bigger items on its left one place right, and put the item down in the gap. Work in place and return the same array.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array in ascending order.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  insertionSortAscending([12, 11, 13, 5, 6])
  Output: [5, 6, 11, 12, 13]
  Input:  insertionSortAscending([3, 3, 1])
  Output: [1, 3, 3]
  Input:  insertionSortAscending([])
  Output: []
  ```

- **Explanation:** After picking up 11, it slides in front of 12. The 13 stays put. The 5 slides past 13, 12 and 11 to place 0, and the 6 stops behind the 5.
- **Hints:**
  - **Hint 1:** The first item is a sorted group of one. Start picking up cards from place 1.
  - **Hint 2:** Save the picked-up value in a variable before shifting, because the shifting overwrites its place.
  - **Hint 3:** for `next` from 1 to the end: `value = items[next]`, `slot = next`; while `slot > 0` and `items[slot - 1] > value`: copy `items[slot - 1]` into `items[slot]` and decrease `slot`. Then `items[slot] = value`.
- **Starter code:**

  ```js
  function insertionSortAscending(items) {
    // TODO: pick up each item from place 1, shift bigger items right, put the item in the gap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Order Checker

- **Difficulty:** Beginner
- **Concepts:** neighbour test, early exit, "is it sorted?"
- **Problem description:** Before sorting, it is worth asking whether an array is already in order. Write `firstBadPair(items)`, which returns the index `i` of the first neighbouring pair where `items[i]` is bigger than `items[i + 1]`, or `-1` if the array is in ascending order. Equal neighbours are fine. Stop as soon as the answer is known.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The index of the left item of the first out-of-order pair, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Do not change the array.
- **Example:**

  ```text
  Input:  firstBadPair([1, 3, 2, 4])
  Output: 1
  Input:  firstBadPair([1, 2, 2, 3])
  Output: -1
  Input:  firstBadPair([5, 1])
  Output: 0
  Input:  firstBadPair([])
  Output: -1
  ```

- **Explanation:** In `[1, 3, 2, 4]` the pair at places 1 and 2 (3 then 2) is the first one out of order, so the answer is 1. In `[1, 2, 2, 3]` the equal pair is not out of order, so the whole array passes.
- **Hints:**
  - **Hint 1:** A sorted array has no pair where the left item is bigger. One bad pair is enough to answer.
  - **Hint 2:** Compare `items[index]` with `items[index + 1]`, so the loop must stop one place before the end.
  - **Hint 3:** for each `index` from 0 while `index + 1` is a valid place: if `items[index] > items[index + 1]`, return `index`. After the loop return `-1`.
- **Starter code:**

  ```js
  function firstBadPair(items) {
    // TODO: return the index of the first pair with items[i] > items[i + 1], or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Wrong Start

- **Difficulty:** Beginner
- **Concepts:** selection sort, initialising the smallest-so-far, repairing a bug
- **Problem description:** A learner's selection sort returns the input unchanged for `[3, 1, 2]`: after the first step the second step undoes the work. One line is wrong. Repair `repairSelectionStart(items)` so that it sorts ascending in place and returns the same array.
- **Input:** `items`, an array of numbers.
- **Output:** The same array, sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. Change only the line that starts the search for the smallest.
- **Example:**

  ```text
  Input:  repairSelectionStart([3, 1, 2])
  Output: [1, 2, 3]
  Input:  repairSelectionStart([5, 4, 3, 2, 1])
  Output: [1, 2, 3, 4, 5]
  Input:  repairSelectionStart([])
  Output: []
  ```

- **Explanation:** In step 2 the code starts with `smallestIndex = 0`, the place of the already finished smallest item. Nothing in the waiting part beats it, so the swap exchanges place 1 with place 0 and ruins the first step.
- **Hints:**
  - **Hint 1:** After step 1, place 0 is finished. Should a later search ever look at it?
  - **Hint 2:** The first candidate for "smallest so far" should be the first item of the waiting part.
  - **Hint 3:** Initialise `smallestIndex` with `start`, the first waiting place, instead of `0`.
- **Starter code:**

  ```js
  function repairSelectionStart(items) {
    for (let start = 0; start < items.length - 1; start++) {
      let smallestIndex = 0; // TODO: this start is wrong
      for (let index = start + 1; index < items.length; index++) {
        if (items[index] < items[smallestIndex]) {
          smallestIndex = index;
        }
      }
      const spare = items[start];
      items[start] = items[smallestIndex];
      items[smallestIndex] = spare;
    }
    return items;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Missing Placement

- **Difficulty:** Beginner
- **Concepts:** insertion sort, putting the picked-up value down, repairing a bug
- **Problem description:** A learner's insertion sort turns `[3, 1, 2]` into `[3, 3, 3]`. The shifting loop is right, but one line is missing after it. Repair `repairInsertionPlacement(items)` so that it sorts ascending in place and returns the same array.
- **Input:** `items`, an array of numbers.
- **Output:** The same array, sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. Add the missing line; do not change the loops.
- **Example:**

  ```text
  Input:  repairInsertionPlacement([3, 1, 2])
  Output: [1, 2, 3]
  Input:  repairInsertionPlacement([2, 1])
  Output: [1, 2]
  Input:  repairInsertionPlacement([])
  Output: []
  ```

- **Explanation:** Every shift copies a bigger item over the picked-up value's old place, and nothing ever writes the picked-up value back. After the shifts the gap still holds a stale copy.
- **Hints:**
  - **Hint 1:** The code saves `value` at the start of each step. Where is it used afterwards?
  - **Hint 2:** After the `while` loop, `slot` is the gap. What belongs in the gap?
  - **Hint 3:** After the shifting loop ends, write the picked-up value into the gap, whose place is stored in `slot`.
- **Starter code:**

  ```js
  function repairInsertionPlacement(items) {
    for (let next = 1; next < items.length; next++) {
      const value = items[next];
      let slot = next;
      while (slot > 0 && items[slot - 1] > value) {
        items[slot] = items[slot - 1];
        slot -= 1;
      }
      // TODO: something is missing here
    }
    return items;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Words A to Z

- **Difficulty:** Beginner
- **Concepts:** comparing strings with `<` and `>`, character-code order
- **Problem description:** Write `sortWordsAlphabetically(words)`, which sorts an array of strings into plain `<` order with any of the three sorts. It works in place and returns the same array. Strings are compared by character code, so every capital letter comes before every small letter. That is the expected behaviour here.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** The same array in ascending string order.
- **Constraints:** `0 <= words.length <= 500`. Compare with `<` and `>`, and do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  sortWordsAlphabetically(['pear', 'apple', 'fig'])
  Output: ['apple', 'fig', 'pear']
  Input:  sortWordsAlphabetically(['b', 'B', 'a', 'A'])
  Output: ['A', 'B', 'a', 'b']
  Input:  sortWordsAlphabetically([])
  Output: []
  ```

- **Explanation:** In the second example `'A'` and `'B'` have smaller character codes than `'a'` and `'b'`, so both capitals come first. Within each group the letters are in alphabetical order.
- **Hints:**
  - **Hint 1:** `'apple' > 'fig'` is a valid test in JavaScript. It compares character by character.
  - **Hint 2:** You can reuse the insertion sort loops. Only the type of the items changes, not the comparison.
  - **Hint 3:** for `next` from 1: `word = words[next]`; shift every item that is strictly greater than `word` one place right; put `word` in the gap.
- **Starter code:**

  ```js
  function sortWordsAlphabetically(words) {
    // TODO: sort the strings in place with a hand-written sort and return the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Case-Blind Alphabet

- **Difficulty:** Beginner
- **Concepts:** comparing a computed key, `toLowerCase()`, keeping the original spelling
- **Problem description:** A dictionary should list `apple` and `Apple` together. Write `sortWordsCaseBlind(words)`, which sorts strings in place by their **lower-case** form but leaves each word spelled as it was. Words that differ only in case keep the order they had in the input. Return the same array.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** The same array, ordered ignoring case.
- **Constraints:** `0 <= words.length <= 500`. Do not change any word's spelling, and do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  sortWordsCaseBlind(['pear', 'Apple', 'fig', 'apple'])
  Output: ['Apple', 'apple', 'fig', 'pear']
  Input:  sortWordsCaseBlind(['b', 'B', 'a'])
  Output: ['a', 'b', 'B']
  Input:  sortWordsCaseBlind([])
  Output: []
  ```

- **Explanation:** The lower-case forms are `pear`, `apple`, `fig`, `apple`. The two `apple` forms tie, and `Apple` came first in the input, so it stays first. In `['b', 'B', 'a']` the tie between `b` and `B` also keeps the input order.
- **Hints:**
  - **Hint 1:** Compare `word.toLowerCase()` with the neighbour's `toLowerCase()`, but move the original words.
  - **Hint 2:** Use a sort that is stable: insertion sort with a strict `>` never moves a word past an equal key.
  - **Hint 3:** insertion sort: shift an item right only while its lower-case form is strictly greater than the lower-case form of the picked-up word.
- **Starter code:**

  ```js
  function sortWordsCaseBlind(words) {
    // TODO: stable insertion sort on the lower-case form, keeping the original spelling
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Scoreboard by Score

- **Difficulty:** Beginner
- **Concepts:** sorting objects by a field, descending order, swapping whole objects
- **Problem description:** A game keeps its players as objects such as `{ name: 'Ana', score: 30 }`. Write `rankByScore(players)`, which sorts the array in place so that the highest score comes first, using selection sort. Swap whole player objects, never just the scores, so each name stays with its own score. Return the same array.
- **Input:** `players`, an array of objects with a `name` string and a `score` number. All scores are different.
- **Output:** The same array, ordered from the highest score to the lowest.
- **Constraints:** `0 <= players.length <= 500`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  rankByScore([{ name: 'Ana', score: 30 }, { name: 'Ben', score: 50 }, { name: 'Cy', score: 40 }])
  Output: [{ name: 'Ben', score: 50 }, { name: 'Cy', score: 40 }, { name: 'Ana', score: 30 }]
  Input:  rankByScore([{ name: 'Dee', score: 7 }])
  Output: [{ name: 'Dee', score: 7 }]
  Input:  rankByScore([])
  Output: []
  ```

- **Explanation:** Step 1 finds the highest score (Ben, 50) and swaps Ben into place 0. Step 2 finds Cy (40) among the rest and swaps Cy into place 1. Ana is then already in place 2.
- **Hints:**
  - **Hint 1:** Compare `players[index].score`, but move the whole object `players[index]`.
  - **Hint 2:** Selection sort for descending order looks for the largest score in the waiting part.
  - **Hint 3:** for `start` from 0 to `length - 2`: `best = start`; for each later `index`: if `players[index].score > players[best].score`, `best = index`. Swap `players[start]` and `players[best]`.
- **Starter code:**

  ```js
  function rankByScore(players) {
    // TODO: selection sort on the score field, highest first, swapping whole objects
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Plain Bubble Cost

- **Difficulty:** Beginner
- **Concepts:** counting comparisons and swaps, inversions, work on a copy
- **Problem description:** Write `plainBubbleCost(items)`, which runs a **plain** bubble sort on a copy of the array (`items.length - 1` passes, each pass stopping before the finished tail, no early exit) and returns how many comparisons and how many swaps it made. A comparison is one test of "is the left item bigger than the right one?". The input must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** An object `{ comparisons, swaps }`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  plainBubbleCost([3, 1, 2])
  Output: { comparisons: 3, swaps: 2 }
  Input:  plainBubbleCost([1, 2, 3, 4])
  Output: { comparisons: 6, swaps: 0 }
  Input:  plainBubbleCost([4, 3, 2, 1])
  Output: { comparisons: 6, swaps: 6 }
  Input:  plainBubbleCost([])
  Output: { comparisons: 0, swaps: 0 }
  ```

- **Explanation:** For 3 items the passes make 2 and then 1 comparisons, so 3 in total, whatever the order. The swaps are the inversions of the input: `[3, 1, 2]` has two (3 with 1, 3 with 2), and a reversed array of 4 items has `4 * 3 / 2 = 6`.
- **Hints:**
  - **Hint 1:** Increase a comparison counter once per tested pair, before you look at the answer of the test.
  - **Hint 2:** Increase the swap counter only inside the `if` that performs a swap.
  - **Hint 3:** `work` = copy; for each pass, for each `index` up to `length - 2 - pass`: `comparisons += 1`; if out of order, swap and `swaps += 1`. Return both counts.
- **Starter code:**

  ```js
  function plainBubbleCost(items) {
    // TODO: sort a copy with plain bubble sort and return { comparisons, swaps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Selection Swap Count

- **Difficulty:** Beginner
- **Concepts:** counting comparisons and swaps, swaps only when needed
- **Problem description:** Write `selectionCost(items)`, which runs selection sort on a copy of the array and returns how many comparisons and how many swaps it made. A comparison is one test of "is `items[index]` smaller than the smallest so far?". Count a swap only when the smallest item is **not** already in its place. The input must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** An object `{ comparisons, swaps }`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  selectionCost([29, 10, 14, 37, 13])
  Output: { comparisons: 10, swaps: 3 }
  Input:  selectionCost([1, 2, 3, 4, 5])
  Output: { comparisons: 10, swaps: 0 }
  Input:  selectionCost([5, 4, 3, 2, 1])
  Output: { comparisons: 10, swaps: 2 }
  Input:  selectionCost([2, 1])
  Output: { comparisons: 1, swaps: 1 }
  ```

- **Explanation:** For 5 items the steps scan 4, 3, 2 and 1 later items: 10 comparisons for every possible input. Only the swaps differ: a sorted array needs none, and the reversed array needs two (the first swap puts the 1 in front and the 5 in its final place).
- **Hints:**
  - **Hint 1:** The inner loop always runs to the end of the array, so the number of comparisons does not depend on the values.
  - **Hint 2:** Compare `smallestIndex` with `start` before swapping, and count only when they differ.
  - **Hint 3:** copy `items`; for each `start`: `smallestIndex = start`; for each later `index`: `comparisons += 1`, update `smallestIndex` if smaller. If `smallestIndex !== start`: swap and `swaps += 1`.
- **Starter code:**

  ```js
  function selectionCost(items) {
    // TODO: selection sort on a copy; return { comparisons, swaps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Landing Spots

- **Difficulty:** Beginner
- **Concepts:** insertion sort, where each card lands, tracing
- **Problem description:** When insertion sort picks up the item at place `next`, it slides left and lands in some place. Write `landingSpots(items)`, which runs insertion sort on a copy and returns an array with the place where each picked-up item landed, for `next = 1, 2, ...` in order. The first item is never picked up, so the result has `items.length - 1` entries (none for fewer than two items). The input must not change.
- **Input:** `items`, an array of numbers.
- **Output:** An array of places.
- **Constraints:** `0 <= items.length <= 500`. Use a strict `>` when shifting, so a card stops behind an equal card.
- **Example:**

  ```text
  Input:  landingSpots([12, 11, 13, 5, 6])
  Output: [0, 2, 0, 1]
  Input:  landingSpots([1, 2, 3])
  Output: [1, 2]
  Input:  landingSpots([3, 2, 1])
  Output: [0, 0]
  Input:  landingSpots([])
  Output: []
  ```

- **Explanation:** The 11 slides in front of 12 and lands at 0. The 13 does not move: it lands at its own place, 2. The 5 slides to the front (0). The 6 stops behind the 5, at place 1. A card that lands at its own `next` place did not shift at all.
- **Hints:**
  - **Hint 1:** After the shifting loop ends, `slot` is the place where the card is put down.
  - **Hint 2:** Add `slot` to the result list right after you write the card into the gap.
  - **Hint 3:** copy `items`; for `next` from 1: `value`, `slot = next`; shift bigger items right; `work[slot] = value`; push `slot` to the result. Return the result.
- **Starter code:**

  ```js
  function landingSpots(items) {
    // TODO: insertion sort on a copy; return the landing place of each picked-up item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Leave the Input Alone

- **Difficulty:** Beginner
- **Concepts:** sorting a copy, in place versus a new array, array identity
- **Problem description:** A report function receives a list that other code still needs in its original order. Write `sortedCopyByInsertion(items)`, which returns a **new** array holding the same numbers in ascending order, sorted with a hand-written insertion sort. The array that was passed in must keep its original order, and the result must be a different array object.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** A new sorted array.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  const a = [3, 1, 2];  sortedCopyByInsertion(a)
  Output: [1, 2, 3], and a is still [3, 1, 2]
  Input:  sortedCopyByInsertion([2, 2, 1])
  Output: [1, 2, 2]
  Input:  const e = [];  sortedCopyByInsertion(e)
  Output: [], a different array from e
  ```

- **Explanation:** Sorting in place would reorder the caller's data. Copying first means all the shifting happens in the copy, and the original array is never touched.
- **Hints:**
  - **Hint 1:** `const other = items;` does not copy anything: both names point at the same array.
  - **Hint 2:** `[...items]` creates a new array with the same items.
  - **Hint 3:** `copy = [...items]`; insertion sort `copy` in place; return `copy`.
- **Starter code:**

  ```js
  function sortedCopyByInsertion(items) {
    // TODO: copy the array, insertion sort the copy and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Bubble With Early Exit

- **Difficulty:** Basic
- **Concepts:** early exit, a `swapped` flag, counting passes
- **Problem description:** Plain bubble sort keeps walking even when the array is already sorted. Write `bubbleSortEarlyExit(items)`, which sorts numbers in place and stops as soon as a pass makes no swap, because then every neighbouring pair is in order. Each pass stops before the finished tail. Return the number of passes made, **including** the last pass that found nothing to swap.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of passes. The array is sorted in place.
- **Constraints:** `0 <= items.length <= 1000`. An array of 0 or 1 items needs no pass at all. Never make more than `items.length - 1` passes.
- **Example:**

  ```text
  Input:  bubbleSortEarlyExit([1, 2, 3, 4])
  Output: 1
  Input:  bubbleSortEarlyExit([2, 1, 3, 4])
  Output: 2
  Input:  bubbleSortEarlyExit([4, 3, 2, 1])
  Output: 3
  Input:  bubbleSortEarlyExit([1])
  Output: 0
  ```

- **Explanation:** A sorted array needs one pass, which finds no swap. `[2, 1, 3, 4]` swaps in pass 1 and finds nothing in pass 2. `[4, 3, 2, 1]` makes a swap in every one of its `4 - 1 = 3` passes, so the loop simply ends.
- **Hints:**
  - **Hint 1:** A pass with no swaps proves that no neighbouring pair is out of order.
  - **Hint 2:** Set a flag such as `swapped = false` at the start of each pass and set it to `true` inside the swap.
  - **Hint 3:** for each `pass` below `length - 1`: `passes += 1`, `swapped = false`, walk the unfinished part swapping out-of-order pairs and setting the flag. After the walk, `break` if the flag is still false. Return `passes`.
- **Starter code:**

  ```js
  function bubbleSortEarlyExit(items) {
    // TODO: bubble sort that stops after a pass without swaps; return the number of passes made
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Shrinking Passes

- **Difficulty:** Basic
- **Concepts:** counting comparisons, skipping the finished tail, comparing two versions
- **Problem description:** Bubble sort can walk the whole array in every pass, or stop before the tail that is already finished. Write `shrinkingSavings(items)`, which runs an early-exit bubble sort on a copy **twice** and returns how many comparisons each version made: `fullWalk`, where every pass compares all `length - 1` neighbouring pairs, and `shrinking`, where pass `p` (from 0) compares only the pairs up to index `length - 2 - p`. Both versions stop after a pass without swaps. The input must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** An object `{ fullWalk, shrinking }`.
- **Constraints:** `0 <= items.length <= 500`. A comparison is one test of a neighbouring pair.
- **Example:**

  ```text
  Input:  shrinkingSavings([5, 1, 4, 2, 8])
  Output: { fullWalk: 12, shrinking: 9 }
  Input:  shrinkingSavings([3, 2, 1])
  Output: { fullWalk: 4, shrinking: 3 }
  Input:  shrinkingSavings([1, 2, 3])
  Output: { fullWalk: 2, shrinking: 2 }
  Input:  shrinkingSavings([])
  Output: { fullWalk: 0, shrinking: 0 }
  ```

- **Explanation:** `[5, 1, 4, 2, 8]` needs 3 passes. The full walk makes `3 * 4 = 12` comparisons. The shrinking version makes `4 + 3 + 2 = 9`, because after pass 1 the last item is final and after pass 2 the last two are. A sorted array needs one pass either way.
- **Hints:**
  - **Hint 1:** Both versions swap exactly the same pairs, so they need the same number of passes.
  - **Hint 2:** Write one helper with a true/false parameter that decides where the inner loop stops, and call it twice on fresh copies.
  - **Hint 3:** `stop = shrink ? length - 1 - pass : length - 1`; count one comparison per tested pair; leave the pass loop when a pass makes no swap.
- **Starter code:**

  ```js
  function shrinkingSavings(items) {
    // TODO: count the comparisons of early-exit bubble sort with and without the shrinking range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Selection Sort Reorders Ties

- **Difficulty:** Basic
- **Concepts:** selection sort trace, equal keys, why selection sort is not stable
- **Problem description:** Selection sort swaps an item over a long distance, so it can jump over an equal item. Write `tagsAfterSelection(records)`, where each record is `{ tag, key }`. Run plain selection sort on a **copy** by `key` ascending (strict `<`, so the first smallest wins, and swap the smallest into place `start`). Return the tags in their final order. The input must not change.
- **Input:** `records`, an array of objects with a string `tag` and a number `key`.
- **Output:** An array of tags in the order after sorting.
- **Constraints:** `0 <= records.length <= 200`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  tagsAfterSelection([{ tag: 'A', key: 2 }, { tag: 'B', key: 2 }, { tag: 'C', key: 1 }])
  Output: ['C', 'B', 'A']
  Input:  tagsAfterSelection([{ tag: 'X', key: 1 }, { tag: 'Y', key: 2 }, { tag: 'Z', key: 2 }])
  Output: ['X', 'Y', 'Z']
  Input:  tagsAfterSelection([])
  Output: []
  ```

- **Explanation:** In the first example `A` and `B` tie with key 2, and `A` came first. Step 1 swaps `C` into place 0 and moves `A` to place 2, behind `B`. So the tied records came out in the reverse of their input order. In the second example nothing needs to move.
- **Hints:**
  - **Hint 1:** Trace the first step by hand: which record is smallest, and which record does it swap with?
  - **Hint 2:** The record that was at place `start` goes to the place the smallest came from, which may be behind an equal record.
  - **Hint 3:** copy the records; for each `start`: find the first smallest key at or after `start`; swap it into `start`. Build the list of tags from the final order.
- **Starter code:**

  ```js
  function tagsAfterSelection(records) {
    // TODO: selection sort a copy by key and return the tags in their final order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Fix the Unstable Insertion

- **Difficulty:** Basic
- **Concepts:** stability, strict versus non-strict comparison, repairing a bug
- **Problem description:** A class list is sorted by grade, and students with the same grade must stay in their original order. A learner's insertion sort puts equal grades in the **reverse** order: for Ana 2, Cy 2, Ben 1 it returns Ben, Cy, Ana instead of Ben, Ana, Cy. The grades are in order, but the ties are not. Repair `repairStableInsertion(students)` so that it sorts by `grade` ascending in place, is stable and returns the same array.
- **Input:** `students`, an array of objects `{ name, grade }`.
- **Output:** The same array, sorted by grade, ties in their original order.
- **Constraints:** `0 <= students.length <= 500`. Change only the test inside the `while` condition.
- **Example:**

  ```text
  Input:  repairStableInsertion([{ name: 'Ana', grade: 2 }, { name: 'Cy', grade: 2 }, { name: 'Ben', grade: 1 }])
  Output: [{ name: 'Ben', grade: 1 }, { name: 'Ana', grade: 2 }, { name: 'Cy', grade: 2 }]
  Input:  repairStableInsertion([{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }])
  Output: [{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }]
  Input:  repairStableInsertion([])
  Output: []
  ```

- **Explanation:** With `>=` the picked-up student slides past every student whose grade is equal or higher, so Cy jumps over Ana. When only strictly higher grades are shifted, Cy stops right behind Ana.
- **Hints:**
  - **Hint 1:** When should a picked-up student pass another? Only if that student is clearly out of order.
  - **Hint 2:** Two equal grades are not out of order.
  - **Hint 3:** Change the `while` condition so that a student is shifted right only while the left student's grade is strictly greater than the picked-up student's grade.
- **Starter code:**

  ```js
  function repairStableInsertion(students) {
    for (let next = 1; next < students.length; next++) {
      const student = students[next];
      let slot = next;
      while (slot > 0 && students[slot - 1].grade >= student.grade) { // TODO: this test is wrong
        students[slot] = students[slot - 1];
        slot -= 1;
      }
      students[slot] = student;
    }
    return students;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Stability Probe

- **Difficulty:** Basic
- **Concepts:** testing stability, higher-order functions, a fixed test array
- **Problem description:** Write `isStableSort(sortFunction)`, which receives a function that sorts an array of records `{ key, position }` **in place** by `key` ascending, and decides whether that sort is stable. Build a fixed array with keys `[3, 1, 3, 2, 1, 3, 2, 1]`, where each record's `position` is its original index (0 to 7). Call `sortFunction` on it, then return `true` only if the keys are in ascending order **and**, among records with the same key, the `position` values are increasing. Otherwise return `false`.
- **Input:** `sortFunction`, a function that takes an array of records and sorts it in place.
- **Output:** `true` or `false`.
- **Constraints:** The test array has 8 records. The function under test may be buggy, so a sort that does nothing must give `false`.
- **Example:**

  ```text
  Input:  isStableSort(insertionSortByKey)   // a strict insertion sort that you write for the test
  Output: true
  Input:  isStableSort(selectionSortByKey)   // a plain selection sort that you write for the test
  Output: false
  Input:  isStableSort(doNothing)            // a function that leaves the array as it is
  Output: false
  ```

- **Explanation:** A stable sort puts the records with key 1 in the order of positions 1, 4, 7, then key 2 as 3, 6, then key 3 as 0, 2, 5. Selection sort swaps record 0 far away and reaches an order such as 5, 0, 2 for key 3. A function that does nothing leaves keys unsorted.
- **Hints:**
  - **Hint 1:** Two conditions must hold for every neighbouring pair: the keys never decrease, and when two keys are equal, the positions increase.
  - **Hint 2:** Create the array inside `isStableSort` so that each call starts fresh, then call `sortFunction(records)`.
  - **Hint 3:** Build the 8 records from the key list; call the sort; for each neighbouring pair, return `false` if the left key is bigger, or if the keys are equal and the left position is bigger. After the loop return `true`.
- **Starter code:**

  ```js
  function isStableSort(sortFunction) {
    // TODO: run sortFunction on 8 tagged records and check key order and tie order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Insertion Sort With a Comparator

- **Difficulty:** Basic
- **Concepts:** comparator functions, "out of order" as `compare(left, right) > 0`, one sort for every order
- **Problem description:** One insertion sort can order numbers, words and objects if it asks a **comparator** which of two items belongs first. Write `insertionSortWith(items, compare)`, an insertion sort that treats a left item as out of order when `compare(left, right) > 0`, where `left` is the item already in the sorted part and `right` is the picked-up item. Work in place, return the same array and keep tied items in their original order.
- **Input:** `items`, an array of any values; `compare`, a function `(a, b)` that returns a positive number when `a` belongs after `b`, a negative number when before and `0` for a tie.
- **Output:** The same array, ordered by the comparator.
- **Constraints:** `0 <= items.length <= 500`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  insertionSortWith([3, 1, 2], (a, b) => a - b)
  Output: [1, 2, 3]
  Input:  insertionSortWith([3, 1, 2], (a, b) => b - a)
  Output: [3, 2, 1]
  Input:  insertionSortWith(['pear', 'fig', 'plum'], (a, b) => a.length - b.length)
  Output: ['fig', 'pear', 'plum']
  Input:  insertionSortWith([], (a, b) => a - b)
  Output: []
  ```

- **Explanation:** With `(a, b) => b - a` the result is positive when `a` is smaller than `b`, so a smaller left item counts as out of order and the biggest numbers gather at the front. In the word example `pear` and `plum` tie on length and keep their input order.
- **Hints:**
  - **Hint 1:** Wherever the plain sort writes `items[slot - 1] > value`, write a call to `compare` instead.
  - **Hint 2:** The first argument is the item already in the sorted part, the second is the picked-up value. Shift while the result is strictly greater than `0`.
  - **Hint 3:** for `next` from 1: `value = items[next]`; while `slot > 0` and `compare(items[slot - 1], value) > 0`: shift right. Then put `value` in the gap.
- **Starter code:**

  ```js
  function insertionSortWith(items, compare) {
    // TODO: insertion sort that shifts while compare(left, picked-up value) > 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Sort by Absolute Value

- **Difficulty:** Basic
- **Concepts:** sorting by a computed key, `Math.abs`, stable ties
- **Problem description:** Write `sortByAbsolute(numbers)`, which sorts numbers in place by their **distance from zero** (their absolute value), smallest first. Numbers with the same absolute value keep the order they had in the input, so `-3` stays before `3` if it came first. Return the same array.
- **Input:** `numbers`, an array of numbers (possibly empty, negative, zero or repeated).
- **Output:** The same array, ordered by absolute value.
- **Constraints:** `0 <= numbers.length <= 500`. Use a stable sort. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  sortByAbsolute([3, -1, -3, 2])
  Output: [-1, 2, 3, -3]
  Input:  sortByAbsolute([-2, 2, -2])
  Output: [-2, 2, -2]
  Input:  sortByAbsolute([0, -1, 1])
  Output: [0, -1, 1]
  Input:  sortByAbsolute([])
  Output: []
  ```

- **Explanation:** The absolute values of `[3, -1, -3, 2]` are 3, 1, 3, 2, so the order is 1 (`-1`), 2, and then the two 3s in their input order: `3` came before `-3`. In `[-2, 2, -2]` all three tie, so nothing moves.
- **Hints:**
  - **Hint 1:** `Math.abs(-3)` is `3`. The key is the absolute value, but the array keeps the original numbers.
  - **Hint 2:** Insertion sort with a strict `>` on the keys is stable.
  - **Hint 3:** insertion sort: shift an item right while `Math.abs(items[slot - 1]) > Math.abs(value)`.
- **Starter code:**

  ```js
  function sortByAbsolute(numbers) {
    // TODO: stable insertion sort using Math.abs(...) as the key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Keep the Pair Together

- **Difficulty:** Basic
- **Concepts:** parallel arrays, moving two arrays in step, insertion sort
- **Problem description:** A contest stores its scores in one array and the matching names in another, so `names[i]` belongs to `scores[i]`. Write `sortScoresWithNames(scores, names)`, which sorts both arrays **in place** so that the scores are ascending and every name still sits at the same index as its own score. It returns nothing.
- **Input:** `scores`, an array of distinct numbers; `names`, an array of strings with the same length.
- **Output:** Nothing (`undefined`). Both arrays are changed.
- **Constraints:** `0 <= scores.length === names.length <= 500`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  scores = [30, 10, 20], names = ['Ana', 'Ben', 'Cy'];  sortScoresWithNames(scores, names)
  Output: scores is [10, 20, 30] and names is ['Ben', 'Cy', 'Ana']
  Input:  scores = [5], names = ['Dee']
  Output: both arrays unchanged
  Input:  scores = [], names = []
  Output: both arrays unchanged
  ```

- **Explanation:** Ben has the lowest score (10), so Ben moves to place 0 in the names array exactly as the 10 moves to place 0 in the scores array. Whenever one array is shifted or written, the other gets the same move.
- **Hints:**
  - **Hint 1:** Picking up an item means picking up two values: the score and its name.
  - **Hint 2:** Compare scores only, but copy `names[slot - 1]` to `names[slot]` every time you copy a score.
  - **Hint 3:** insertion sort on `scores`: save `score` and `name`; while the left score is bigger, shift both arrays; then write both saved values into the gap.
- **Starter code:**

  ```js
  function sortScoresWithNames(scores, names) {
    // TODO: insertion sort the scores and make every move in the names array too
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: k Largest After k Passes

- **Difficulty:** Basic
- **Concepts:** partial bubble sort, what `k` passes guarantee, reading the result backwards
- **Problem description:** After `k` passes of bubble sort, the `k` biggest items are already home at the end of the array, in order. Write `kLargestByBubble(items, k)`, which runs exactly `k` passes of bubble sort on a **copy** (each pass stops before the finished tail) and returns those `k` largest items, **largest first**. The input must not change.
- **Input:** `items`, an array of numbers; `k`, a whole number with `0 <= k <= items.length`.
- **Output:** An array of the `k` largest items in descending order. Repeated values count separately.
- **Constraints:** `0 <= items.length <= 500`. Do not sort the whole array.
- **Example:**

  ```text
  Input:  kLargestByBubble([3, 9, 4, 1, 7, 2], 2)
  Output: [9, 7]
  Input:  kLargestByBubble([5, 1, 4], 3)
  Output: [5, 4, 1]
  Input:  kLargestByBubble([5, 1, 4], 0)
  Output: []
  ```

- **Explanation:** After two passes over `[3, 9, 4, 1, 7, 2]` the array is `[3, 1, 4, 2, 7, 9]`. The last two places hold 7 and 9. Read from the end, they are `[9, 7]`.
- **Hints:**
  - **Hint 1:** Each pass carries the biggest unfinished item to the end of the unfinished part.
  - **Hint 2:** Stop the pass loop at `k` passes. Passes beyond `items.length - 1` have nothing to do, so `k = items.length` is safe.
  - **Hint 3:** copy; for `pass` from 0 while `pass < k`: walk the pairs up to `length - 2 - pass` and swap if out of order. Then read the copy from the last index backwards, `k` items.
- **Starter code:**

  ```js
  function kLargestByBubble(items, k) {
    // TODO: run k bubble passes on a copy and return the last k items, largest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Prefix After k Steps

- **Difficulty:** Basic
- **Concepts:** partial insertion sort, the sorted prefix, what is not guaranteed
- **Problem description:** After `k` steps of insertion sort (picking up the items at places `1` to `k`), the first `k + 1` items are sorted among themselves, and the rest have not been looked at. Write `insertionPrefix(items, k)`, which does exactly `k` steps on a **copy** and returns the whole copy. The input must not change.
- **Input:** `items`, an array of numbers; `k`, a whole number with `0 <= k <= max(0, items.length - 1)`.
- **Output:** The array after `k` steps: the first `k + 1` places sorted, the other places exactly as in the input.
- **Constraints:** `0 <= items.length <= 500`. Use a strict `>` when shifting.
- **Example:**

  ```text
  Input:  insertionPrefix([5, 2, 9, 1, 7], 2)
  Output: [2, 5, 9, 1, 7]
  Input:  insertionPrefix([5, 2, 9, 1, 7], 3)
  Output: [1, 2, 5, 9, 7]
  Input:  insertionPrefix([5, 2, 9, 1, 7], 0)
  Output: [5, 2, 9, 1, 7]
  Input:  insertionPrefix([], 0)
  Output: []
  ```

- **Explanation:** Step 1 inserts 2 in front of 5, step 2 leaves 9 where it is, and step 3 moves the 1 to the front. The first four places are then sorted, but the 7 has not been touched, and it is not yet in its final place.
- **Hints:**
  - **Hint 1:** The ordinary loop runs `next` from 1 to the last index. How would you stop it after `k` steps?
  - **Hint 2:** Make the loop condition `next <= k`.
  - **Hint 3:** copy; for `next` from 1 up to and including `k`: pick up `copy[next]`, shift bigger items right, put it down. Return the copy.
- **Starter code:**

  ```js
  function insertionPrefix(items, k) {
    // TODO: do k insertion-sort steps on a copy and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Cheapest k Prices

- **Difficulty:** Intermediate
- **Concepts:** partial selection sort, stopping early, counting the work saved
- **Problem description:** A shop page shows only the `k` cheapest prices, so sorting everything would be wasted work. Write `kSmallestBySelection(prices, k)`, which runs selection sort on a **copy** but only as many steps as needed to finish the first `k` places (and never more than `prices.length - 1` steps). It returns the `k` smallest prices in ascending order and the number of comparisons made. A comparison is one test of "is this price smaller than the smallest so far?". The input must not change.
- **Input:** `prices`, an array of numbers; `k`, a whole number with `0 <= k <= prices.length`.
- **Output:** An object `{ smallest, comparisons }`.
- **Constraints:** `0 <= prices.length <= 500`. Do not sort the whole array.
- **Example:**

  ```text
  Input:  kSmallestBySelection([8, 3, 5, 1, 9], 3)
  Output: { smallest: [1, 3, 5], comparisons: 9 }
  Input:  kSmallestBySelection([8, 3, 5, 1, 9], 1)
  Output: { smallest: [1], comparisons: 4 }
  Input:  kSmallestBySelection([4, 2], 2)
  Output: { smallest: [2, 4], comparisons: 1 }
  Input:  kSmallestBySelection([], 0)
  Output: { smallest: [], comparisons: 0 }
  ```

- **Explanation:** Step 1 scans 4 later prices, step 2 scans 3 and step 3 scans 2: `4 + 3 + 2 = 9` comparisons, against 10 for a full sort of 5 prices. For `k = 2` on two prices only one step is needed, because the last remaining item is automatically in place.
- **Hints:**
  - **Hint 1:** After step `s` of selection sort, the first `s` places are final, so `k` steps finish `k` places.
  - **Hint 2:** The step loop needs two limits: fewer than `k` steps, and fewer than `length - 1` steps.
  - **Hint 3:** copy; for `start` from 0 while `start < k` and `start < length - 1`: find the smallest from `start`, counting one comparison per test, and swap it into `start`. Return the first `k` places of the copy and the count.
- **Starter code:**

  ```js
  function kSmallestBySelection(prices, k) {
    // TODO: run only the selection steps needed for k places; return { smallest, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Last Swap Position

- **Difficulty:** Intermediate
- **Concepts:** bubble sort optimisation, remembering the last swap, comparison counting
- **Problem description:** After a bubble pass, everything **after the last swap** is already in its final place, because no pair there needed fixing. Write `bubbleSortLastSwap(items)`, which uses this fact. Keep `end`, the last index that is still unfinished (it starts at `length - 1`). Each pass compares the pairs `(index, index + 1)` for `index` from 0 while `index < end`, and remembers `lastSwap`, the index of the left item in the last swap of that pass (0 if there was none). After the pass set `end = lastSwap`. Stop when `end` is 0. Sort in place and return the number of comparisons made.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of comparisons. The array is sorted in place.
- **Constraints:** `0 <= items.length <= 1000`. A comparison is one test of a neighbouring pair.
- **Example:**

  ```text
  Input:  bubbleSortLastSwap([3, 2, 1, 4, 5, 6])
  Output: 6
  Input:  bubbleSortLastSwap([2, 1, 3, 4, 5, 6, 7, 8])
  Output: 7
  Input:  bubbleSortLastSwap([1, 2, 3])
  Output: 2
  Input:  bubbleSortLastSwap([])
  Output: 0
  ```

- **Explanation:** In `[3, 2, 1, 4, 5, 6]` the first pass makes 5 comparisons and its last swap is at index 1, so the next pass only needs pairs with `index < 1`: one comparison, and then `end` becomes 0. Total 6. A bubble sort with early exit and a plain shrinking range would need `5 + 4 + 3 = 12`.
- **Hints:**
  - **Hint 1:** If the last swap in a pass was at index `p`, the items at places `p + 1` and later were never swapped, so they cannot be out of order.
  - **Hint 2:** Start each pass with `lastSwap = 0`, update it inside the swap branch, and use it to set `end` after the pass.
  - **Hint 3:** `end = length - 1`; while `end > 0`: `lastSwap = 0`; for `index` below `end`: count a comparison, if out of order swap and set `lastSwap = index`. Then `end = lastSwap`.
- **Starter code:**

  ```js
  function bubbleSortLastSwap(items) {
    // TODO: bubble sort that shortens each pass to the last swap position; return the comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Stable Selection Sort

- **Difficulty:** Intermediate
- **Concepts:** making selection sort stable, shifting instead of swapping, trade-offs
- **Problem description:** Selection sort is not stable because its swap throws an item far away. Write `stableSelectionSort(students)`, which sorts objects `{ name, grade }` by `grade` ascending in place and keeps students with equal grades in their original order. In each step find the **first** student with the smallest grade in the waiting part, then **remove** that student by shifting the students between `start` and its place one place to the right, and put it into place `start`. Return the same array.
- **Input:** `students`, an array of objects `{ name, grade }`.
- **Output:** The same array, ordered by grade, ties in input order.
- **Constraints:** `0 <= students.length <= 500`. Do not call the built-in sorting method and do not use `splice`.
- **Example:**

  ```text
  Input:  stableSelectionSort([{ name: 'Ana', grade: 2 }, { name: 'Ben', grade: 1 }, { name: 'Cy', grade: 2 }, { name: 'Dee', grade: 1 }])
  Output: [Ben 1, Dee 1, Ana 2, Cy 2]   (as objects, written here as name and grade)
  Input:  stableSelectionSort([{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }])
  Output: [A 1, B 1]
  Input:  stableSelectionSort([])
  Output: []
  ```

- **Explanation:** Step 1 finds Ben (grade 1) at place 1, shifts Ana right and puts Ben first: Ben, Ana, Cy, Dee. Step 2 finds Dee at place 3, shifts Ana and Cy right and puts Dee at place 1: Ben, Dee, Ana, Cy. Ana and Cy never changed their relative order.
- **Hints:**
  - **Hint 1:** A swap moves the item that was at `start` to a faraway place. A shift moves every item between by one place.
  - **Hint 2:** Save the chosen student in a variable, move the students from `smallest - 1` down to `start` one place right, then write the chosen student at `start`.
  - **Hint 3:** for each `start`: let `smallest` be the first place with the minimum grade from `start`, and `chosen` the student there. Move every student from `start` up to `smallest - 1` one place right, then put `chosen` at place `start`.
- **Starter code:**

  ```js
  function stableSelectionSort(students) {
    // TODO: selection sort that shifts the chosen student into place instead of swapping
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Add a Batch to a Sorted List

- **Difficulty:** Intermediate
- **Concepts:** repeated insertion into a sorted array, counting shifts
- **Problem description:** A sorted list receives a handful of new values. Re-sorting everything would ignore the work already done. Write `addBatch(sortedItems, newItems)`, which inserts each value of `newItems`, in order, into `sortedItems` **in place** by shifting bigger items right, so that the array stays sorted. A new value goes **after** any equal values. Return the total number of shifts made. `newItems` must not change.
- **Input:** `sortedItems`, an array of numbers in ascending order; `newItems`, an array of numbers (unsorted, possibly empty).
- **Output:** The total number of shifts. `sortedItems` has grown and is still sorted.
- **Constraints:** `0 <= sortedItems.length, newItems.length <= 500`.
- **Example:**

  ```text
  Input:  const a = [10, 20, 30];  addBatch(a, [25, 5])
  Output: 5, and a is now [5, 10, 20, 25, 30]
  Input:  const b = [1, 2];  addBatch(b, [])
  Output: 0, and b is still [1, 2]
  Input:  const c = [];  addBatch(c, [3, 1, 2])
  Output: 2, and c is now [1, 2, 3]
  ```

- **Explanation:** Inserting 25 into `[10, 20, 30]` shifts only the 30 (1 shift). Inserting 5 into `[10, 20, 25, 30]` shifts all four items (4 shifts). Total 5. In the last example 3 goes in free, 1 shifts the 3 (1 shift) and 2 shifts the 3 (1 shift).
- **Hints:**
  - **Hint 1:** Each new value is one run of "Insert One Value": push, shift, write.
  - **Hint 2:** The list grows during the loop, so use `sortedItems.length` fresh for each new value.
  - **Hint 3:** for each value in `newItems`: `slot = length`; `push(value)`; while `slot > 0` and the left neighbour is bigger: shift, `shifts += 1`, `slot -= 1`. Write the value into the gap. Return `shifts`.
- **Starter code:**

  ```js
  function addBatch(sortedItems, newItems) {
    // TODO: insert every new value into the sorted array by shifting; return the shift count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Insert Unique

- **Difficulty:** Intermediate
- **Concepts:** insertion into a sorted prefix, detecting a duplicate, changing the array only when needed
- **Problem description:** A sorted list must never hold the same value twice. Write `insertUnique(sortedItems, value)`, which inserts `value` into the ascending array **in place** only if it is not already there. Return `true` when the value was inserted and `false` when it was already present (then the array must stay exactly as it was). Find the place by walking from the **right**, and do not change the array until you know the value is new.
- **Input:** `sortedItems`, an array of distinct numbers in ascending order (possibly empty); `value`, a number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= sortedItems.length <= 1000`.
- **Example:**

  ```text
  Input:  const a = [2, 4, 6];  insertUnique(a, 5)
  Output: true, and a is now [2, 4, 5, 6]
  Input:  const b = [2, 4, 6];  insertUnique(b, 4)
  Output: false, and b is still [2, 4, 6]
  Input:  const c = [];  insertUnique(c, 3)
  Output: true, and c is now [3]
  Input:  const d = [5];  insertUnique(d, 5)
  Output: false, and d is still [5]
  ```

- **Explanation:** For `5`, walking from the right passes the 6 (bigger) and stops in front of the 4 (not bigger and not equal), so 5 is new. For `4` the walk passes the 6 and then meets a 4, so the value is already there.
- **Hints:**
  - **Hint 1:** First find the gap without moving anything: step left while the item on the left is bigger than `value`.
  - **Hint 2:** When the walk stops, the item on its left (if there is one) is either smaller, which means the value is new, or equal, which means a duplicate.
  - **Hint 3:** `slot = length`; while `slot > 0` and `items[slot - 1] > value`: `slot -= 1`. If `slot > 0` and `items[slot - 1] === value`, return `false`. Otherwise grow the array with `push`, shift `slot..end` right and write `value` at `slot`.
- **Starter code:**

  ```js
  function insertUnique(sortedItems, value) {
    // TODO: insert value into the sorted array unless it is already there; return true or false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Sort the Newcomers

- **Difficulty:** Intermediate
- **Concepts:** insertion into a sorted prefix, skipping work already done, counting comparisons
- **Problem description:** A log file is sorted, and then a few unsorted entries are appended at the end. Write `sortAppended(items, sortedCount)`, where the first `sortedCount` items are already in ascending order and the rest are newcomers. Sort the whole array in place by insertion sort, but **start picking up items at place `sortedCount`** (or at place 1 if `sortedCount` is smaller than 1), so the sorted part is not checked again. Return the number of comparisons made. A comparison is one test of "is the left neighbour bigger than the picked-up value?".
- **Input:** `items`, an array of numbers; `sortedCount`, a whole number with `0 <= sortedCount <= items.length`.
- **Output:** The number of comparisons. The array is sorted in place.
- **Constraints:** `0 <= items.length <= 1000`. Use a strict `>` when shifting.
- **Example:**

  ```text
  Input:  const a = [2, 5, 8, 3, 1];  sortAppended(a, 3)
  Output: 7, and a is now [1, 2, 3, 5, 8]
  Input:  sortAppended([1, 2, 3], 3)
  Output: 0
  Input:  const b = [5, 1];  sortAppended(b, 0)
  Output: 1, and b is now [1, 5]
  Input:  sortAppended([], 0)
  Output: 0
  ```

- **Explanation:** The 3 meets 8 and 5 (shifts) and then 2 (stop): 3 comparisons. The 1 meets 8, 5, 3 and 2 (all shifts) and reaches the front: 4 comparisons. Total 7. A full insertion sort would add two comparisons for checking the sorted part `2, 5, 8`.
- **Hints:**
  - **Hint 1:** The ordinary loop starts at `next = 1`. Where should it start when the first `sortedCount` items are known to be sorted?
  - **Hint 2:** The starting place is the larger of `sortedCount` and `1`, since a single item needs no insertion.
  - **Hint 3:** `start = max(sortedCount, 1)`; for `next` from `start`: pick up `items[next]`; while `slot > 0`: count a comparison, shift if the left neighbour is bigger, otherwise stop. Put the value down.
- **Starter code:**

  ```js
  function sortAppended(items, sortedCount) {
    // TODO: insertion sort that starts at the first newcomer; return the comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Sort the Indexes

- **Difficulty:** Intermediate
- **Concepts:** sorting positions instead of values, indirect comparison, stable ties
- **Problem description:** Sometimes you must not move the data, only learn its order. Write `sortedOrderOfIndexes(values)`, which returns an array of **indexes** `0` to `n - 1`, arranged so that following them visits the values from smallest to largest. If two values are equal, the smaller index comes first. The `values` array must not change.
- **Input:** `values`, an array of numbers (possibly empty or with repeats).
- **Output:** An array of indexes.
- **Constraints:** `0 <= values.length <= 500`. Sort the indexes with a hand-written sort and compare `values[index]`.
- **Example:**

  ```text
  Input:  sortedOrderOfIndexes([30, 10, 20])
  Output: [1, 2, 0]
  Input:  sortedOrderOfIndexes([5, 5, 1])
  Output: [2, 0, 1]
  Input:  sortedOrderOfIndexes([4])
  Output: [0]
  Input:  sortedOrderOfIndexes([])
  Output: []
  ```

- **Explanation:** In `[30, 10, 20]` the smallest value (10) is at index 1, then 20 at index 2, then 30 at index 0. In `[5, 5, 1]` the 1 is at index 2, and the two 5s come in index order, 0 then 1.
- **Hints:**
  - **Hint 1:** Start from the list `[0, 1, 2, ...]` and sort that list, not the values.
  - **Hint 2:** To compare two entries `a` and `b` of the index list, compare `values[a]` with `values[b]`.
  - **Hint 3:** Insertion sort on the index list: pick up `order[next]`; shift an entry right while `values[order[slot - 1]]` is strictly greater than `values[picked-up index]`.
- **Starter code:**

  ```js
  function sortedOrderOfIndexes(values) {
    // TODO: build [0, 1, ..., n - 1] and insertion sort it by the values the indexes point to
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Three Sorts, One Input

- **Difficulty:** Intermediate
- **Concepts:** measuring and comparing algorithms, comparisons versus moves
- **Problem description:** Write `compareThreeSorts(items)`, which runs all three sorts on separate **copies** of the same array and reports the work of each as `{ comparisons, moves }`. Use these versions: **bubble** with early exit and a shrinking range (a move is a swap); **selection** that swaps only when the smallest is not already in place (a move is a swap); **insertion** that stops at the first item that is not bigger (a move is a shift, and a comparison is one test of the left neighbour). The input must not change.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** `{ bubble: { comparisons, moves }, selection: { comparisons, moves }, insertion: { comparisons, moves } }`.
- **Constraints:** `0 <= items.length <= 300`.
- **Example:**

  ```text
  Input:  compareThreeSorts([5, 1, 4, 2, 8])
  Output: { bubble: { comparisons: 9, moves: 4 }, selection: { comparisons: 10, moves: 2 }, insertion: { comparisons: 7, moves: 4 } }
  Input:  compareThreeSorts([1, 2, 3, 4])
  Output: { bubble: { comparisons: 3, moves: 0 }, selection: { comparisons: 6, moves: 0 }, insertion: { comparisons: 3, moves: 0 } }
  Input:  compareThreeSorts([])
  Output: every count is 0
  ```

- **Explanation:** For `[5, 1, 4, 2, 8]` (4 inversions) bubble swaps 4 times and insertion shifts 4 times. Selection always makes `5 * 4 / 2 = 10` comparisons but needs only 2 swaps. On sorted input bubble and insertion need `n - 1` comparisons and selection still needs `n(n-1)/2`.
- **Hints:**
  - **Hint 1:** Write three small counting functions first. Each one copies the array and returns its own `{ comparisons, moves }`.
  - **Hint 2:** Count a comparison right before each test. Count a move only when something is swapped or shifted.
  - **Hint 3:** Combine the three results into one object with the keys `bubble`, `selection` and `insertion`.
- **Starter code:**

  ```js
  function compareThreeSorts(items) {
    // TODO: run bubble, selection and insertion sort on copies and return their comparison and move counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Sort Meter

- **Difficulty:** Intermediate
- **Concepts:** a class that counts operations, separating measuring from sorting
- **Problem description:** Instead of putting counters inside every sort, a `SortMeter` object can do the counting. Write the class `SortMeter` with fields `comparisons` and `swaps` (both start at 0) and three methods. `isOutOfOrder(left, right)` counts one comparison and returns `left > right`. `swap(items, i, j)` exchanges two places of the array and counts one swap. `reset()` sets both counters back to 0. Then write `meteredBubbleSort(items, meter)`, an early-exit bubble sort with a shrinking range that uses **only** the meter for its tests and its swaps, and returns the same array.
- **Input:** `items`, an array of numbers; `meter`, a `SortMeter`.
- **Output:** `meteredBubbleSort` returns the same sorted array; the counts are read from the meter.
- **Constraints:** `0 <= items.length <= 500`. The sort must not count anything itself.
- **Example:**

  ```text
  Input:  const meter = new SortMeter();  meteredBubbleSort([5, 1, 4, 2, 8], meter)
  Output: [1, 2, 4, 5, 8], with meter.comparisons 9 and meter.swaps 4
  Input:  meter.reset()
  Output: meter.comparisons 0 and meter.swaps 0
  Input:  new SortMeter().isOutOfOrder(2, 2)
  Output: false
  ```

- **Explanation:** The bubble sort asks the meter "is this pair out of order?" 9 times and asks it to swap 4 times, so the meter ends with 9 and 4. Equal values are not out of order.
- **Hints:**
  - **Hint 1:** A class keeps its counters in `this.comparisons` and `this.swaps`, set in the `constructor`.
  - **Hint 2:** `isOutOfOrder` must add 1 to the counter **before** it returns the answer.
  - **Hint 3:** In the bubble sort replace `items[i] > items[i + 1]` with `meter.isOutOfOrder(items[i], items[i + 1])`, and the three swap lines with `meter.swap(items, i, i + 1)`. Keep a flag to leave early.
- **Starter code:**

  ```js
  class SortMeter {
    constructor() {
      // TODO: start both counters at 0
    }

    isOutOfOrder(left, right) {
      // TODO: count one comparison and return left > right
    }

    swap(items, i, j) {
      // TODO: exchange the two places and count one swap
    }

    reset() {
      // TODO: set both counters back to 0
    }
  }

  function meteredBubbleSort(items, meter) {
    // TODO: early-exit bubble sort that uses meter.isOutOfOrder and meter.swap only
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Sorted Bag

- **Difficulty:** Intermediate
- **Concepts:** a class that stays sorted, insertion from the right, order statistics for free
- **Problem description:** A `SortedBag` receives numbers one at a time and always keeps them in ascending order, so questions about the smallest, the largest and the middle need no sorting later. Write the class with these methods: `add(value)` inserts the value in order (after equal values) by shifting from the right and returns the index where it landed; `size()` returns how many values it holds; `toArray()` returns a **copy** of the sorted values; `min()` and `max()` return the smallest and largest value, or `undefined` when empty; `median()` returns the middle value, and for an even count the **lower** of the two middle values, or `undefined` when empty.
- **Input:** Numbers passed to `add`.
- **Output:** As described for each method.
- **Constraints:** At most 1000 values. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  const bag = new SortedBag();  bag.add(5);  bag.add(1);  bag.add(4)
  Output: toArray() is [1, 4, 5], min() is 1, max() is 5, median() is 4
  Input:  bag.add(2)
  Output: returns 1; toArray() is [1, 2, 4, 5] and median() is 2
  Input:  new SortedBag().min()
  Output: undefined
  ```

- **Explanation:** After 5, 1 and 4 the bag is `[1, 4, 5]`, so the middle value is 4. Adding 2 puts it at index 1: `[1, 2, 4, 5]`. With four values the two middle ones are 2 and 4, and the lower one, 2, is the answer. The median index is `Math.floor((size - 1) / 2)`.
- **Hints:**
  - **Hint 1:** Keep one array in the object, `this.items`, and make sure it is sorted after every `add`.
  - **Hint 2:** `add` is the insertion from "Insert One Value": push, shift bigger items right, write.
  - **Hint 3:** `toArray` should return `[...this.items]`, so that callers cannot change the bag by changing the result.
- **Starter code:**

  ```js
  class SortedBag {
    constructor() {
      // TODO: keep a sorted array in this.items
    }

    add(value) {
      // TODO: insert value in order and return its index
    }

    size() {
      // TODO: how many values are stored
    }

    toArray() {
      // TODO: a copy of the sorted values
    }

    min() {
      // TODO: the smallest value or undefined
    }

    max() {
      // TODO: the largest value or undefined
    }

    median() {
      // TODO: the middle value (the lower middle for an even count) or undefined
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Cocktail Shaker Sort

- **Difficulty:** Medium
- **Concepts:** bubbling in both directions, shrinking both ends, comparison counting
- **Problem description:** Plain bubble sort moves a small item left only one place per pass, so a small item at the far right is slow. The **cocktail shaker sort** alternates directions. Write `cocktailShakerSort(items)` with `lo = 0` and `hi = length - 1`. While `lo < hi`: (1) a **forward** walk compares the pairs `(index, index + 1)` for `index` from `lo` up to `hi - 1`, swapping out-of-order pairs; if it made no swap, stop. Then `hi = hi - 1`. (2) A **backward** walk compares the same kind of pairs for `index` from `hi - 1` down to `lo`; if it made no swap, stop. Then `lo = lo + 1`. Sort in place and return the number of comparisons.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of comparisons. The array is sorted in place.
- **Constraints:** `0 <= items.length <= 1000`. A comparison is one test of a neighbouring pair.
- **Example:**

  ```text
  Input:  cocktailShakerSort([2, 3, 4, 5, 6, 7, 8, 1])
  Output: 18
  Input:  cocktailShakerSort([2, 3, 4, 5, 1])
  Output: 9
  Input:  cocktailShakerSort([1, 2, 3])
  Output: 2
  Input:  cocktailShakerSort([])
  Output: 0
  ```

- **Explanation:** For the first array the forward walk makes 7 comparisons, and its only swap exchanges 8 and 1, so the 8 ends the array and the 1 sits at place 6. The backward walk (6 comparisons) carries the 1 all the way to the front in one go. A last forward walk of 5 comparisons finds no swap, so the sort stops. Total `7 + 6 + 5 = 18`, while early-exit bubble sort needs 7 passes and 28 comparisons.
- **Hints:**
  - **Hint 1:** A backward walk carries the **smallest** unfinished item to the front, like the forward walk carries the biggest to the back.
  - **Hint 2:** After the forward walk the last place is final (`hi` shrinks), and after the backward walk the first place is final (`lo` grows).
  - **Hint 3:** `lo = 0`, `hi = length - 1`; while `lo < hi`: forward walk with a `swapped` flag, `break` if no swap, `hi -= 1`; backward walk the same way, `break` if no swap, `lo += 1`. Count one comparison per tested pair.
- **Starter code:**

  ```js
  function cocktailShakerSort(items) {
    // TODO: alternate forward and backward bubble walks, shrinking both ends; return the comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Double Selection

- **Difficulty:** Medium
- **Concepts:** selection sort from both ends, one scan for two answers, an index that moves after a swap
- **Problem description:** Each step of selection sort can place **two** items: the smallest at the left end and the largest at the right end of the waiting part. Write `doubleSelectionSort(items)`. With `left = 0` and `right = length - 1`, while `left < right`: one scan over places `left` to `right` finds the position of the smallest and the position of the largest item (the first of equal items wins each time); swap the smallest into place `left`, then swap the largest into place `right`; then `left = left + 1` and `right = right - 1`. Sort numbers in place and return the same array.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The same array in ascending order.
- **Constraints:** `0 <= items.length <= 1000`. Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  doubleSelectionSort([4, 1, 3, 2])
  Output: [1, 2, 3, 4]
  Input:  doubleSelectionSort([9, 1, 5, 3])
  Output: [1, 3, 5, 9]
  Input:  doubleSelectionSort([5, 5, 5])
  Output: [5, 5, 5]
  Input:  doubleSelectionSort([])
  Output: []
  ```

- **Explanation:** In `[9, 1, 5, 3]` the smallest (1) is at place 1 and the largest (9) is at place 0. Swapping the 1 into place 0 sends the 9 to place 1, so the position of the largest changed. Swapping the item at the old position (0) into place 3 would be wrong: the 9 now sits at place 1.
- **Hints:**
  - **Hint 1:** Trace `[9, 1, 5, 3]` by hand, step by step, and watch where the 9 is after the first swap.
  - **Hint 2:** If the largest item was at place `left` before the first swap, it moved to the place the smallest came from. Update your remembered position.
  - **Hint 3:** After the scan: swap `left` and `smallestIndex`; if `largestIndex === left`, set `largestIndex = smallestIndex`; then swap `right` and `largestIndex`.
- **Starter code:**

  ```js
  function doubleSelectionSort(items) {
    // TODO: each step puts the smallest at the left end and the largest at the right end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Binary Insertion Sort

- **Difficulty:** Medium
- **Concepts:** binary search on the sorted prefix, comparisons versus shifts
- **Problem description:** The sorted part of insertion sort is sorted, so the place for the next item can be found by **binary search** instead of walking left. Write `binaryInsertionSort(items)`. For each `next` from 1: search the sorted places `0` to `next - 1` for the first place whose item is **strictly bigger** than the picked-up value (use `lo = 0`, `hi = next`; while `lo < hi`: `mid` is the middle; one comparison tests `items[mid] > value`; if true `hi = mid`, else `lo = mid + 1`). The place is `lo`. Then shift the items from `lo` to `next - 1` one place right and write the value at `lo`. Sort in place and return `{ comparisons, shifts }`, where a comparison is one `items[mid] > value` test and a shift is one copy to the right.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The counts. The array is sorted in place.
- **Constraints:** `0 <= items.length <= 500`. Use `Math.floor` for `mid`.
- **Example:**

  ```text
  Input:  binaryInsertionSort([2, 1])
  Output: { comparisons: 1, shifts: 1 }
  Input:  binaryInsertionSort([1, 2, 3])
  Output: { comparisons: 2, shifts: 0 }
  Input:  binaryInsertionSort([4, 3, 2, 1])
  Output: { comparisons: 5, shifts: 6 }
  Input:  binaryInsertionSort([])
  Output: { comparisons: 0, shifts: 0 }
  ```

- **Explanation:** For `[4, 3, 2, 1]` the plain insertion sort makes 6 comparisons, while the binary version makes `1 + 2 + 2 = 5`. The shifts are still 6, because the items must still move. Binary search saves comparisons, not writes.
- **Hints:**
  - **Hint 1:** The strict `>` in the search puts the new item after equal ones, which keeps the sort stable.
  - **Hint 2:** The search only reads. Do the shifting afterwards with a separate loop from `next` down to `lo + 1`.
  - **Hint 3:** `value` is the picked-up item. Find `lo` by binary search, counting one comparison per loop pass. Then move every item from place `lo` up to `next - 1` one place right, counting a shift for each, and put `value` at place `lo`.
- **Starter code:**

  ```js
  function binaryInsertionSort(items) {
    // TODO: insertion sort that finds each place by binary search; return { comparisons, shifts }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Minor Key First

- **Difficulty:** Medium
- **Concepts:** sorting by two keys with two stable passes, why stability matters
- **Problem description:** A phone book must list people by last name, and people with the same last name by first name. Instead of writing one clever comparison, use stability: first sort by the **less important** key (the first name), then sort again by the **more important** key (the last name) with a **stable** sort. The second pass keeps the first-name order inside every group of equal last names. Write `sortByLastThenFirst(people)`, which sorts objects `{ first, last }` in place and returns the same array. Each pass must sort by one field only.
- **Input:** `people`, an array of objects with string fields `first` and `last`.
- **Output:** The same array, ordered by `last`, ties by `first`.
- **Constraints:** `0 <= people.length <= 500`. Compare strings with `<` and `>` (capitals come first). Do not call the built-in sorting method.
- **Example:**

  ```text
  Input:  sortByLastThenFirst([{ first: 'Bob', last: 'Smith' }, { first: 'Ann', last: 'Smith' }, { first: 'Cy', last: 'Jones' }])
  Output: [Cy Jones, Ann Smith, Bob Smith]   (as objects, written here as first and last)
  Input:  sortByLastThenFirst([{ first: 'Zed', last: 'Lee' }])
  Output: [Zed Lee]
  Input:  sortByLastThenFirst([])
  Output: []
  ```

- **Explanation:** Pass 1 orders by first name: Ann, Bob, Cy. Pass 2 orders by last name: Jones first. Ann Smith and Bob Smith tie on the last name, and because the sort is stable they stay in the order pass 1 gave them: Ann, then Bob. If pass 2 were unstable, Bob could end up before Ann.
- **Hints:**
  - **Hint 1:** Write one stable insertion sort that takes the name of the field to sort by, then call it twice.
  - **Hint 2:** The order of the two calls matters: the field that should decide ties goes first.
  - **Hint 3:** Write a helper that insertion-sorts by a field name, shifting an item right only while its field is strictly greater than the picked-up item's field. Call it for the first name, then for the last name.
- **Starter code:**

  ```js
  function sortByLastThenFirst(people) {
    // TODO: two stable passes: first by the first name, then by the last name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Rabbits and Turtles

- **Difficulty:** Medium
- **Concepts:** predicting bubble sort passes, items with bigger items on their left, reasoning before running
- **Problem description:** In bubble sort big items ("rabbits") jump far to the right in one pass, but a small item with bigger items on its left ("turtle") moves exactly **one place left per pass**. So the number of passes depends on how many bigger items sit to the left of each item. Write `passesNeeded(items)`, which returns the number of passes made by an early-exit bubble sort (each pass stops before the finished tail, a pass without a swap ends the sort and counts, and there are never more than `length - 1` passes) **without sorting anything**. For each item count the items to its left that are strictly bigger; let `M` be the largest such count. The answer is `0` for fewer than two items, and otherwise `min(M + 1, length - 1)`.
- **Input:** `items`, an array of numbers (possibly empty).
- **Output:** The number of passes.
- **Constraints:** `0 <= items.length <= 500`. Do not sort or copy the array.
- **Example:**

  ```text
  Input:  passesNeeded([5, 1, 4, 2, 8])
  Output: 3
  Input:  passesNeeded([2, 3, 4, 1])
  Output: 3
  Input:  passesNeeded([1, 2, 3, 4])
  Output: 1
  Input:  passesNeeded([7])
  Output: 0
  ```

- **Explanation:** In `[5, 1, 4, 2, 8]` the 2 has two bigger items on its left (5 and 4), the most of any item, so `M = 2` and the swaps take 2 passes. A third pass finds nothing to swap, so the answer is 3. In `[2, 3, 4, 1]` the 1 has three bigger items to its left, so `M = 3`, but only `4 - 1 = 3` passes ever run.
- **Hints:**
  - **Hint 1:** A turtle loses exactly one bigger item on its left in every pass that swaps it, so the slowest turtle decides how many passes swap anything.
  - **Hint 2:** Count, for each place, how many places to its left hold a strictly bigger number. Keep the maximum.
  - **Hint 3:** if fewer than 2 items return 0; `M = 0`; for each `right`: `count` the `left` places before it with `items[left] > items[right]`; `M = max(M, count)`. Return the smaller of `M + 1` and `length - 1`.
- **Starter code:**

  ```js
  function passesNeeded(items) {
    // TODO: predict the number of passes of early-exit bubble sort without sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Swaps for the Other Direction

- **Difficulty:** Medium
- **Concepts:** inversions, predicting swaps without sorting, descending order
- **Problem description:** Bubble sort for **descending** order swaps a neighbouring pair when the left item is strictly **smaller**. Every such swap removes exactly one pair `(left, right)` with `items[left] < items[right]`, where `left` comes before `right` anywhere in the array, and a finished descending array has no such pair. So the number of swaps is the number of such pairs. Write `swapsToDescending(items)`, which returns that count **without sorting**.
- **Input:** `items`, an array of numbers (possibly empty or with repeats).
- **Output:** The number of swaps a descending bubble sort would make.
- **Constraints:** `0 <= items.length <= 500`. Equal items do not count as a pair, because bubble sort never swaps them.
- **Example:**

  ```text
  Input:  swapsToDescending([1, 2, 3])
  Output: 3
  Input:  swapsToDescending([3, 2, 1])
  Output: 0
  Input:  swapsToDescending([2, 1, 3])
  Output: 2
  Input:  swapsToDescending([5, 5])
  Output: 0
  ```

- **Explanation:** In `[1, 2, 3]` all three pairs (1 and 2, 1 and 3, 2 and 3) have the smaller item on the left, so reversing the array to `[3, 2, 1]` takes 3 swaps. In `[2, 1, 3]` the pairs (2, 3) and (1, 3) count, but (2, 1) is already in descending order.
- **Hints:**
  - **Hint 1:** Think of "Count the Inversions the Slow Way", but with the test turned around.
  - **Hint 2:** Check every pair of places `left < right` once.
  - **Hint 3:** `count = 0`; for each `left`; for each `right` after it: if `items[left] < items[right]`, add 1. Return `count`.
- **Starter code:**

  ```js
  function swapsToDescending(items) {
    // TODO: count the pairs (left before right) where the left item is strictly smaller
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Median by Partial Selection

- **Difficulty:** Medium
- **Concepts:** stopping selection sort halfway, order statistics, counting the work saved
- **Problem description:** The median needs only the middle of a sorted array, so selection sort can stop once the middle places are final. Write `medianBySelection(numbers)`, which runs selection sort on a **copy** for `floor(n / 2) + 1` steps (never more than `n - 1` steps), where `n` is the number of numbers. Then it reads the median: the middle number for an odd `n`, or the average of the two middle numbers for an even `n`. Return `{ median, comparisons }`, where a comparison is one test "is this item smaller than the smallest so far?". The input must not change.
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** An object `{ median, comparisons }`.
- **Constraints:** `1 <= numbers.length <= 500`.
- **Example:**

  ```text
  Input:  medianBySelection([7, 1, 5, 3, 9])
  Output: { median: 5, comparisons: 9 }
  Input:  medianBySelection([4, 1, 3, 2])
  Output: { median: 2.5, comparisons: 6 }
  Input:  medianBySelection([9, 2, 7, 4, 5, 6, 3, 8, 1])
  Output: { median: 5, comparisons: 30 }
  Input:  medianBySelection([10])
  Output: { median: 10, comparisons: 0 }
  ```

- **Explanation:** For 9 numbers the median is at place 4, so 5 steps finish places 0 to 4: `8 + 7 + 6 + 5 + 4 = 30` comparisons, against `9 * 8 / 2 = 36` for a full sort. For 5 numbers it takes 3 steps (9 comparisons instead of 10).
- **Hints:**
  - **Hint 1:** After step `s`, the first `s` places are final. Which places must be final to read the median?
  - **Hint 2:** For odd `n` the median is at place `(n - 1) / 2`. For even `n` the two middle places are `n / 2 - 1` and `n / 2`.
  - **Hint 3:** `steps = min(floor(n / 2) + 1, n - 1)`; run that many selection steps on a copy, counting comparisons; then read one place (odd `n`) or average two places (even `n`).
- **Starter code:**

  ```js
  function medianBySelection(numbers) {
    // TODO: partial selection sort on a copy; return { median, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Within k of Home

- **Difficulty:** Medium
- **Concepts:** nearly sorted data, displacement, a stable sort of the indexes
- **Problem description:** An array is **nearly sorted** if every item is at most `k` places away from the place it will have in the sorted array. Insertion sort loves such arrays, because no item moves more than `k` places. Write `isWithinK(items, k)`, which returns `true` when every item is within `k` places of its sorted place and `false` otherwise. Items with equal values keep their original order in the sorted array (a stable sort), so an array whose items are all equal counts as sorted. Sort the **indexes** with a hand-written stable sort and compare each position with the index found there. The input must not change.
- **Input:** `items`, an array of numbers (possibly empty); `k`, a whole number `>= 0`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  isWithinK([2, 1, 3, 4], 1)
  Output: true
  Input:  isWithinK([3, 1, 2], 1)
  Output: false
  Input:  isWithinK([3, 1, 2], 2)
  Output: true
  Input:  isWithinK([5, 5, 5], 0)
  Output: true
  ```

- **Explanation:** In `[3, 1, 2]` the sorted order is `1, 2, 3`: the 1 moves from place 1 to 0, the 2 from 2 to 1, and the 3 from 0 to 2. The 3 is 2 places from home, so `k = 1` fails and `k = 2` passes.
- **Hints:**
  - **Hint 1:** If `order[p]` is the original index of the item that belongs at sorted place `p`, then that item's distance from home is the difference between `p` and `order[p]`.
  - **Hint 2:** Build `order` by sorting the list `[0, 1, 2, ...]` by `items[index]` with a strict comparison, as in "Sort the Indexes".
  - **Hint 3:** for each place `p`: if the absolute difference of `p` and `order[p]` is more than `k`, return `false`. After the loop return `true`.
- **Starter code:**

  ```js
  function isWithinK(items, k) {
    // TODO: stable-sort the indexes by value, then check |place - original index| <= k for every place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Choose the Cheapest Sort

- **Difficulty:** Medium
- **Concepts:** a cost model, comparing algorithms on real input, tie-breaking
- **Problem description:** Which sort is cheapest depends on what a comparison and a move cost. Write `cheapestSort(items, moveWeight)`, which measures all three sorts on copies of the array and picks the cheapest. Measure them as in "Three Sorts, One Input": **bubble** with early exit and a shrinking range (a move is a swap); **selection** that swaps only when needed (a move is a swap); **insertion** that stops at the first neighbour that is not bigger (a move is a shift). The cost of a sort is `comparisons + moveWeight * moves`. Return `{ winner, costs }`, where `costs` holds the three costs and `winner` is the name with the smallest cost. On a tie the winner is the first in the order `'insertion'`, `'selection'`, `'bubble'`.
- **Input:** `items`, an array of numbers; `moveWeight`, a number `>= 0`.
- **Output:** `{ winner, costs: { bubble, selection, insertion } }`.
- **Constraints:** `0 <= items.length <= 300`. The input must not change.
- **Example:**

  ```text
  Input:  cheapestSort([5, 1, 4, 2, 8], 1)
  Output: { winner: 'insertion', costs: { bubble: 13, selection: 12, insertion: 11 } }
  Input:  cheapestSort([5, 1, 4, 2, 8], 10)
  Output: { winner: 'selection', costs: { bubble: 49, selection: 30, insertion: 47 } }
  Input:  cheapestSort([1, 2, 3, 4], 5)
  Output: { winner: 'insertion', costs: { bubble: 3, selection: 6, insertion: 3 } }
  ```

- **Explanation:** For `[5, 1, 4, 2, 8]` the counts are bubble 9 comparisons and 4 moves, selection 10 and 2, insertion 7 and 4. With `moveWeight = 1` insertion costs `7 + 4 = 11`. With `moveWeight = 10` moves dominate, and selection's 2 moves win: `10 + 20 = 30`. On sorted input bubble and insertion tie at 3, and the tie order picks insertion.
- **Hints:**
  - **Hint 1:** Write three small functions that each copy the array and return `{ comparisons, moves }`.
  - **Hint 2:** Combine them with the cost formula, then compare the three numbers.
  - **Hint 3:** Start with `winner = 'insertion'`; replace it by `'selection'` only if that cost is strictly smaller, then by `'bubble'` only if strictly smaller still.
- **Starter code:**

  ```js
  function cheapestSort(items, moveWeight) {
    // TODO: measure the three sorts, apply comparisons + moveWeight * moves, and pick the winner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Race Results Board

- **Difficulty:** Medium
- **Concepts:** a class built on insertion into a sorted list, removing and re-inserting, ranks
- **Problem description:** A race board lists each runner once with their **best** (smallest) time, fastest first. Write the class `RaceBoard`. `record(runner, seconds)`: if the runner is new, insert the entry in order, **after** any entries with an equal time, and return `true`. If the runner is already on the board and the new time is **not faster** than the stored one, change nothing and return `false`. If the new time is faster, remove the old entry (shifting the later entries left) and insert the new one in order, and return `true`. `top(k)` returns the names of the first `k` runners (fewer if the board is smaller). `rankOf(runner)` returns the 1-based rank or `-1`. `size()` returns the number of runners.
- **Input:** Runner names (strings) and times (numbers).
- **Output:** As described for each method.
- **Constraints:** At most 500 runners. Do not call the built-in sorting method and do not use `splice`.
- **Example:**

  ```text
  Input:  const board = new RaceBoard();  board.record('Ana', 12.5);  board.record('Ben', 11.9);  board.record('Cy', 12.5)
  Output: true, true, true; top(3) is ['Ben', 'Ana', 'Cy']
  Input:  board.record('Cy', 13)
  Output: false (slower than Cy's best)
  Input:  board.record('Cy', 11)
  Output: true; top(3) is ['Cy', 'Ben', 'Ana'] and rankOf('Ana') is 3
  Input:  board.rankOf('Zed')
  Output: -1
  ```

- **Explanation:** Ana and Cy tie at 12.5, and Ana recorded first, so Ana ranks ahead. Cy's slower 13 is ignored, but a faster 11 removes the old 12.5 entry and re-inserts Cy at the front.
- **Hints:**
  - **Hint 1:** Keep an array of entries `{ runner, seconds }` that is sorted by time after every `record`.
  - **Hint 2:** First search for the runner. If found, compare times, and remove the entry by shifting the later entries left and dropping the last place with `pop`.
  - **Hint 3:** Insert like "Insert One Value": push the new entry, shift entries with a strictly bigger time one place right, write the entry into the gap.
- **Starter code:**

  ```js
  class RaceBoard {
    constructor() {
      // TODO: keep the entries in a sorted array
    }

    record(runner, seconds) {
      // TODO: add, ignore or move the runner's entry; return true if the board changed
    }

    top(k) {
      // TODO: names of the first k runners
    }

    rankOf(runner) {
      // TODO: 1-based rank or -1
    }

    size() {
      // TODO: number of runners
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write bubble, selection and insertion sort from memory and trace each on a five-item array.
- [ ] I can count comparisons, swaps and shifts by hand and explain why selection sort always makes `n(n-1)/2` comparisons.
- [ ] I can add early exit and a shrinking range to bubble sort and say what each saves.
- [ ] I can explain inversions and why bubble swaps and insertion shifts equal their number.
- [ ] I can say which sorts are stable, test a sort for stability and repair a `>=` bug.
- [ ] I can sort descending, by a key, by a comparator and by text, with and without ignoring case.
- [ ] I can stop after `k` rounds and state what is guaranteed for each sort.
- [ ] I can choose a sort for a given situation and justify it with counts.
- [ ] I solved at least 40 of the 50 problems without opening the hints.

## Solutions and Explanations

### Solution 01: One Bubble Pass

```js
const assert = require('node:assert/strict');

function bubbleOnePass(items) {
  let swaps = 0;
  for (let index = 0; index < items.length - 1; index++) {
    if (items[index] > items[index + 1]) {
      const spare = items[index];
      items[index] = items[index + 1];
      items[index + 1] = spare;
      swaps += 1;
    }
  }
  return swaps;
}

const first = [5, 1, 4, 2, 8];
assert.equal(bubbleOnePass(first), 3);
assert.deepEqual(first, [1, 4, 2, 5, 8]);
const sorted = [1, 2, 3];
assert.equal(bubbleOnePass(sorted), 0);
assert.deepEqual(sorted, [1, 2, 3]);
assert.equal(bubbleOnePass([]), 0);
assert.equal(bubbleOnePass([2, 2, 2]), 0); // additional test: equal neighbours are not out of order
console.log('Solution 01: all tests passed');
```

**Approach:** An array of `n` items has `n - 1` neighbouring pairs, so the loop runs while `index + 1` is still inside the array. When the left item is bigger, the swap uses a spare variable, and a counter records it. The biggest item met so far keeps moving right, which is why one pass carries the maximum to the end.

**Dry run:** `bubbleOnePass([5, 1, 4, 2, 8])`.

| Step | `index` | Pair | Out of order? | Array afterwards | `swaps` |
|---|---|---|---|---|---|
| 1 | 0 | 5, 1 | yes | 1 5 4 2 8 | 1 |
| 2 | 1 | 5, 4 | yes | 1 4 5 2 8 | 2 |
| 3 | 2 | 5, 2 | yes | 1 4 2 5 8 | 3 |
| 4 | 3 | 5, 8 | no | 1 4 2 5 8 | 3 |

**Time complexity:** O(n), where n is `items.length`: exactly `n - 1` comparisons.

**Space complexity:** O(1) auxiliary: a counter and a spare variable. The array is changed in place.

**Edge cases:** For an empty or one-item array `items.length - 1` is `-1` or `0`, so the loop does not run and the answer is 0. Equal neighbours are not swapped.

**Additional test:** `bubbleOnePass([2, 2, 2])` returns `0` (also asserted above).

### Solution 02: Trace the Passes

```js
const assert = require('node:assert/strict');

function bubblePassSnapshots(items) {
  const work = [...items];
  const snapshots = [];
  for (let pass = 0; pass < work.length - 1; pass++) {
    for (let index = 0; index < work.length - 1 - pass; index++) {
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
      }
    }
    snapshots.push([...work]); // a copy, so later passes cannot change it
  }
  return snapshots;
}

assert.deepEqual(bubblePassSnapshots([5, 1, 4, 2, 8]), [
  [1, 4, 2, 5, 8],
  [1, 2, 4, 5, 8],
  [1, 2, 4, 5, 8],
  [1, 2, 4, 5, 8],
]);
assert.deepEqual(bubblePassSnapshots([2, 1]), [[1, 2]]);
assert.deepEqual(bubblePassSnapshots([7]), []);
const original = [3, 2, 1];
assert.deepEqual(bubblePassSnapshots(original), [[2, 1, 3], [1, 2, 3]]); // additional test
assert.deepEqual(original, [3, 2, 1]); // the input is untouched
console.log('Solution 02: all tests passed');
```

**Approach:** The function sorts a copy (`work`) with plain bubble sort and, after each pass, stores `[...work]`. The spread creates a new array, so the snapshot keeps its own values. Pushing `work` itself would store the same array `n - 1` times, and every entry would show the final result.

**Dry run:** `bubblePassSnapshots([3, 2, 1])`.

| Pass | Pairs compared | `work` after the pass | Snapshot pushed |
|---|---|---|---|
| 0 | (3, 2) swap, (3, 1) swap | 2 1 3 | `[2, 1, 3]` |
| 1 | (2, 1) swap | 1 2 3 | `[1, 2, 3]` |

**Time complexity:** O(n²), where n is `items.length`: `n(n-1)/2` comparisons, and `n - 1` snapshots of `n` items each.

**Space complexity:** O(n²) total, because the result holds `n - 1` arrays of length `n`. The auxiliary space outside the result is O(n) for `work`.

**Edge cases:** Fewer than two items means no passes, so the result is `[]`. The input array is never touched, because only `work` is changed.

**Additional test:** `bubblePassSnapshots([3, 2, 1])` returns `[[2, 1, 3], [1, 2, 3]]` and leaves the original array unchanged (also asserted above).

### Solution 03: Plain Bubble Sort

```js
const assert = require('node:assert/strict');

function bubbleSortAscending(items) {
  for (let pass = 0; pass < items.length - 1; pass++) {
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
      }
    }
  }
  return items;
}

assert.deepEqual(bubbleSortAscending([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8]);
assert.deepEqual(bubbleSortAscending([3, 3, 1]), [1, 3, 3]);
assert.deepEqual(bubbleSortAscending([]), []);
assert.deepEqual(bubbleSortAscending([9]), [9]);
assert.deepEqual(bubbleSortAscending([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5]); // additional test: reversed
assert.deepEqual(bubbleSortAscending([0, -5, 3, -1]), [-5, -1, 0, 3]);
console.log('Solution 03: all tests passed');
```

**Approach:** Each pass carries the biggest unfinished item to the end of the unfinished part, so after `p` passes the last `p` places are final. That is why the inner loop can stop `pass` places earlier each time, and why `n - 1` passes are enough: the last unfinished item must already be in place.

**Dry run:** `bubbleSortAscending([3, 1, 2])`.

| Step | `pass` | `index` | Pair | Action | Array |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 3, 1 | swap | 1 3 2 |
| 2 | 0 | 1 | 3, 2 | swap | 1 2 3 |
| 3 | 1 | 0 | 1, 2 | no swap | 1 2 3 |

**Time complexity:** O(n²), where n is `items.length`: `(n - 1) + (n - 2) + ... + 1 = n(n-1)/2` comparisons whatever the input.

**Space complexity:** O(1) auxiliary. The array is sorted in place.

**Edge cases:** Empty and one-item arrays skip both loops. Equal items are never swapped (strict `>`).

**Additional test:** `bubbleSortAscending([5, 4, 3, 2, 1])` returns `[1, 2, 3, 4, 5]` (also asserted above).

### Solution 04: Largest First Bubble

```js
const assert = require('node:assert/strict');

function bubbleSortDescending(items) {
  for (let pass = 0; pass < items.length - 1; pass++) {
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] < items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
      }
    }
  }
  return items;
}

assert.deepEqual(bubbleSortDescending([3, 9, 4]), [9, 4, 3]);
assert.deepEqual(bubbleSortDescending([1, 2, 2, 1]), [2, 2, 1, 1]);
assert.deepEqual(bubbleSortDescending([5]), [5]);
assert.deepEqual(bubbleSortDescending([]), []);
assert.deepEqual(bubbleSortDescending([1, 2, 3, 4]), [4, 3, 2, 1]); // additional test: ascending input
console.log('Solution 04: all tests passed');
```

**Approach:** For descending order, a neighbouring pair is out of order when the left item is **smaller**. Everything else is the same as in the ascending sort: now each pass carries the smallest waiting item to the end of the unfinished part, and the biggest items gather at the front.

**Dry run:** `bubbleSortDescending([3, 9, 4])`.

| Step | `pass` | `index` | Pair | Left smaller? | Array afterwards |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 3, 9 | yes, swap | 9 3 4 |
| 2 | 0 | 1 | 3, 4 | yes, swap | 9 4 3 |
| 3 | 1 | 0 | 9, 4 | no | 9 4 3 |

**Time complexity:** O(n²), where n is `items.length`: `n(n-1)/2` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal items (`2, 2`) are not swapped, so their order is kept. A one-item or empty array is returned unchanged.

**Additional test:** `bubbleSortDescending([1, 2, 3, 4])` returns `[4, 3, 2, 1]` (also asserted above).

### Solution 05: Fix the Lost Value

```js
const assert = require('node:assert/strict');

function repairBubbleSwap(items) {
  for (let pass = 0; pass < items.length - 1; pass++) {
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] > items[index + 1]) {
        const spare = items[index]; // keep the old value safe first
        items[index] = items[index + 1];
        items[index + 1] = spare;
      }
    }
  }
  return items;
}

assert.deepEqual(repairBubbleSwap([3, 1, 2]), [1, 2, 3]);
assert.deepEqual(repairBubbleSwap([4, 2, 2, 1]), [1, 2, 2, 4]);
assert.deepEqual(repairBubbleSwap([]), []);
assert.deepEqual(repairBubbleSwap([10, -10]), [-10, 10]); // additional test: one pair
console.log('Solution 05: all tests passed');
```

**Approach:** The bug was in the swap, not in the loops. `items[index] = items[index + 1]` overwrites the old left value, so the later line `items[index + 1] = items[index]` copies the **new** value back, and both slots hold the same number. Parking the old value in `spare` first, and writing `spare` into the second slot, keeps both values alive.

**Dry run:** the first swap of `repairBubbleSwap([3, 1, 2])`, at `index = 0`.

| Step | Line | `spare` | `items` |
|---|---|---|---|
| start | | (none) | 3 1 2 |
| 1 | `const spare = items[index];` | 3 | 3 1 2 |
| 2 | `items[index] = items[index + 1];` | 3 | 1 1 2 |
| 3 | `items[index + 1] = spare;` | 3 | 1 3 2 |

The rest of the sort then swaps 3 and 2, and the second pass finds nothing to swap.

**Time complexity:** O(n²), where n is `items.length`.

**Space complexity:** O(1) auxiliary: one spare variable.

**Edge cases:** A swap of two equal values still works. An empty array skips the loops.

**Additional test:** `repairBubbleSwap([10, -10])` returns `[-10, 10]` (also asserted above).

### Solution 06: Index of the Smallest

```js
const assert = require('node:assert/strict');

function indexOfSmallest(items, start) {
  if (start >= items.length) {
    return -1;
  }
  let best = start;
  for (let index = start + 1; index < items.length; index++) {
    if (items[index] < items[best]) {
      best = index;
    }
  }
  return best;
}

assert.equal(indexOfSmallest([29, 10, 14, 37, 13], 0), 1);
assert.equal(indexOfSmallest([29, 10, 14, 37, 13], 2), 4);
assert.equal(indexOfSmallest([4, 2, 2, 5], 0), 1);
assert.equal(indexOfSmallest([1, 2], 2), -1);
assert.equal(indexOfSmallest([], 0), -1);
assert.equal(indexOfSmallest([3, 3, 3], 1), 1); // additional test: ties pick the first from start
console.log('Solution 06: all tests passed');
```

**Approach:** The function remembers the **position** of the best item, because selection sort needs a place to swap from. It starts with `start` as the best and replaces it only when a later item is strictly smaller, so on a tie the first one stays. A `start` past the end has nothing to look at and gives `-1`.

**Dry run:** `indexOfSmallest([29, 10, 14, 37, 13], 2)`.

| Step | `index` | `items[index]` | `items[best]` | Smaller? | `best` |
|---|---|---|---|---|---|
| start | | | 14 | | 2 |
| 1 | 3 | 37 | 14 | no | 2 |
| 2 | 4 | 13 | 14 | yes | 4 |

**Time complexity:** O(m), where m is the number of items from `start` to the end: `m - 1` comparisons.

**Space complexity:** O(1) auxiliary. The array is only read.

**Edge cases:** `start` equal to the length returns `-1`; an empty array returns `-1`. A single waiting item is its own smallest.

**Additional test:** `indexOfSmallest([3, 3, 3], 1)` returns `1` (also asserted above).

### Solution 07: Plain Selection Sort

```js
const assert = require('node:assert/strict');

function selectionSortAscending(items) {
  for (let start = 0; start < items.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < items.length; index++) {
      if (items[index] < items[smallest]) {
        smallest = index;
      }
    }
    if (smallest !== start) {
      const spare = items[start];
      items[start] = items[smallest];
      items[smallest] = spare;
    }
  }
  return items;
}

assert.deepEqual(selectionSortAscending([29, 10, 14, 37, 13]), [10, 13, 14, 29, 37]);
assert.deepEqual(selectionSortAscending([3, 1, 3, 1]), [1, 1, 3, 3]);
assert.deepEqual(selectionSortAscending([]), []);
assert.deepEqual(selectionSortAscending([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5]); // additional test: reversed
assert.deepEqual(selectionSortAscending([7]), [7]);
console.log('Solution 07: all tests passed');
```

**Approach:** After step `s` the first `s` places hold the `s` smallest items for good. Each step scans the waiting part, remembers the position of the smallest and swaps it into place `start`. The swap is skipped when the smallest is already there. `length - 1` steps are enough, because the last item is then the only one left.

**Dry run:** `selectionSortAscending([3, 1, 2])`.

| Step | `start` | Scan finds | `smallest` | Swap | Array afterwards |
|---|---|---|---|---|---|
| 1 | 0 | 1 < 3, then 2 is not < 1 | 1 | places 0 and 1 | 1 3 2 |
| 2 | 1 | 2 < 3 | 2 | places 1 and 2 | 1 2 3 |

**Time complexity:** O(n²), where n is `items.length`: always `(n - 1) + (n - 2) + ... + 1 = n(n-1)/2` comparisons, and at most `n - 1` swaps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays skip the loops. Already sorted input still makes all the comparisons, but no swaps.

**Additional test:** `selectionSortAscending([5, 4, 3, 2, 1])` returns `[1, 2, 3, 4, 5]` (also asserted above).

### Solution 08: Selection From the Back

```js
const assert = require('node:assert/strict');

function selectionSortFromBack(items) {
  for (let end = items.length - 1; end > 0; end--) {
    let largest = 0;
    for (let index = 1; index <= end; index++) {
      if (items[index] > items[largest]) {
        largest = index;
      }
    }
    if (largest !== end) {
      const spare = items[end];
      items[end] = items[largest];
      items[largest] = spare;
    }
  }
  return items;
}

assert.deepEqual(selectionSortFromBack([4, 1, 3, 2]), [1, 2, 3, 4]);
assert.deepEqual(selectionSortFromBack([2, 2, 1]), [1, 2, 2]);
assert.deepEqual(selectionSortFromBack([]), []);
assert.deepEqual(selectionSortFromBack([1, 2, 3]), [1, 2, 3]); // additional test: already sorted
assert.deepEqual(selectionSortFromBack([9, -4, 0]), [-4, 0, 9]);
console.log('Solution 08: all tests passed');
```

**Approach:** This is selection sort turned around. After the step for place `end`, that place and everything after it hold the biggest items in final order. Each step searches places 0 to `end` for the largest item and swaps it into place `end`. The loop stops at `end > 0`, since place 0 is the only one left at the end.

**Dry run:** `selectionSortFromBack([4, 1, 3, 2])`.

| Step | `end` | Search range | `largest` (place) | Swap | Array afterwards |
|---|---|---|---|---|---|
| 1 | 3 | 4, 1, 3, 2 | 0 (value 4) | places 0 and 3 | 2 1 3 4 |
| 2 | 2 | 2, 1, 3 | 2 (value 3) | none, already there | 2 1 3 4 |
| 3 | 1 | 2, 1 | 0 (value 2) | places 0 and 1 | 1 2 3 4 |

**Time complexity:** O(n²), where n is `items.length`: `n(n-1)/2` comparisons and at most `n - 1` swaps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty or one-item array never enters the loop. With ties the **first** largest is chosen, which is fine for plain numbers.

**Additional test:** `selectionSortFromBack([1, 2, 3])` returns `[1, 2, 3]` (also asserted above).

### Solution 09: Insert One Value

```js
const assert = require('node:assert/strict');

function insertIntoSorted(sortedItems, value) {
  let slot = sortedItems.length;
  sortedItems.push(value); // makes room at the end; the gap starts there
  while (slot > 0 && sortedItems[slot - 1] > value) {
    sortedItems[slot] = sortedItems[slot - 1];
    slot -= 1;
  }
  sortedItems[slot] = value;
  return slot;
}

const first = [2, 4, 6];
assert.equal(insertIntoSorted(first, 5), 2);
assert.deepEqual(first, [2, 4, 5, 6]);
const last = [2, 4, 6];
assert.equal(insertIntoSorted(last, 9), 3);
assert.deepEqual(last, [2, 4, 6, 9]);
const tie = [2, 4];
assert.equal(insertIntoSorted(tie, 2), 1);
assert.deepEqual(tie, [2, 2, 4]);
const empty = [];
assert.equal(insertIntoSorted(empty, 1), 0);
assert.deepEqual(empty, [1]);
const front = [5];
assert.equal(insertIntoSorted(front, 1), 0); // additional test: the new value is the smallest
assert.deepEqual(front, [1, 5]);
console.log('Solution 09: all tests passed');
```

**Approach:** `push` adds the value at the end, which creates a gap at index `slot`. While the item just left of the gap is strictly bigger than the value, it is copied one place right and the gap moves left. When the loop stops, the gap is exactly where the value belongs, and the strict `>` puts it **after** equal values.

**Dry run:** `insertIntoSorted([2, 4, 6], 5)`.

| Step | `slot` | Left neighbour | Bigger than 5? | Array afterwards |
|---|---|---|---|---|
| start (after `push`) | 3 | none yet | | 2 4 6 5 |
| 1 | 3 | 6 | yes: shift | 2 4 6 6 |
| 2 | 2 | 4 | no: stop | 2 4 6 6 |
| 3 (write) | 2 | | | 2 4 5 6 |

**Time complexity:** O(n), where n is the number of items before the insertion: at most `n` shifts and `n` comparisons.

**Space complexity:** O(1) auxiliary: the array grows by one slot, which is the result itself.

**Edge cases:** An empty array gets the value at index 0. A value bigger than everything lands at the end after zero shifts.

**Additional test:** inserting `1` into `[5]` returns `0` and gives `[1, 5]` (also asserted above).

### Solution 10: Plain Insertion Sort

```js
const assert = require('node:assert/strict');

function insertionSortAscending(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
  return items;
}

assert.deepEqual(insertionSortAscending([12, 11, 13, 5, 6]), [5, 6, 11, 12, 13]);
assert.deepEqual(insertionSortAscending([3, 3, 1]), [1, 3, 3]);
assert.deepEqual(insertionSortAscending([]), []);
assert.deepEqual(insertionSortAscending([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5]); // additional test: reversed
assert.deepEqual(insertionSortAscending([1, 2, 3]), [1, 2, 3]);
console.log('Solution 10: all tests passed');
```

**Approach:** Before step `next`, the places `0` to `next - 1` hold the original first items in order. Step `next` picks up `items[next]`, shifts every bigger item on its left one place right, and writes the picked-up value into the gap. The value must be saved first, because the first shift overwrites its place.

**Dry run:** `insertionSortAscending([4, 3, 1])`.

| Step | `next` | `value` | Shifts | Array afterwards |
|---|---|---|---|---|
| 1 | 1 | 3 | 4 moves right | 3 4 1 |
| 2 | 2 | 1 | 4 moves right, then 3 moves right | 1 3 4 |

**Time complexity:** O(n²) in the worst case (reversed input), where n is `items.length`; O(n) when the array is already sorted, because each item then needs one comparison.

**Space complexity:** O(1) auxiliary: `value` and `slot`.

**Edge cases:** Empty and one-item arrays skip the loop. Equal items are not shifted (strict `>`), so they keep their order.

**Additional test:** `insertionSortAscending([5, 4, 3, 2, 1])` returns `[1, 2, 3, 4, 5]` (also asserted above).

### Solution 11: Order Checker

```js
const assert = require('node:assert/strict');

function firstBadPair(items) {
  for (let index = 0; index < items.length - 1; index++) {
    if (items[index] > items[index + 1]) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstBadPair([1, 3, 2, 4]), 1);
assert.equal(firstBadPair([1, 2, 2, 3]), -1);
assert.equal(firstBadPair([5, 1]), 0);
assert.equal(firstBadPair([]), -1);
assert.equal(firstBadPair([7]), -1);
assert.equal(firstBadPair([1, 2, 3, 2]), 2); // additional test: the problem is at the end
console.log('Solution 11: all tests passed');
```

**Approach:** A sorted array has no pair with a bigger item on the left, so one bad pair answers the question and the loop can return at once. The "no problem" answer `-1` is returned only after every pair has been tested, never from inside the loop. Strict `>` makes equal neighbours acceptable.

**Dry run:** `firstBadPair([1, 3, 2, 4])`.

| Step | `index` | Pair | Out of order? | Result |
|---|---|---|---|---|
| 1 | 0 | 1, 3 | no | continue |
| 2 | 1 | 3, 2 | yes | `return 1` |

**Time complexity:** O(n), where n is `items.length`: 1 comparison at best (the first pair is bad), `n - 1` at worst (sorted input).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays have no pairs and return `-1`. Index 0 is a real answer, so the caller must compare with `-1` and not test truthiness.

**Additional test:** `firstBadPair([1, 2, 3, 2])` returns `2` (also asserted above).

### Solution 12: Fix the Wrong Start

```js
const assert = require('node:assert/strict');

function repairSelectionStart(items) {
  for (let start = 0; start < items.length - 1; start++) {
    let smallestIndex = start; // the first waiting item is the first candidate
    for (let index = start + 1; index < items.length; index++) {
      if (items[index] < items[smallestIndex]) {
        smallestIndex = index;
      }
    }
    const spare = items[start];
    items[start] = items[smallestIndex];
    items[smallestIndex] = spare;
  }
  return items;
}

assert.deepEqual(repairSelectionStart([3, 1, 2]), [1, 2, 3]);
assert.deepEqual(repairSelectionStart([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5]);
assert.deepEqual(repairSelectionStart([]), []);
assert.deepEqual(repairSelectionStart([2, 1, 2, 1]), [1, 1, 2, 2]); // additional test: duplicates
console.log('Solution 12: all tests passed');
```

**Approach:** With `smallestIndex = 0`, every step after the first compares waiting items with place 0, which already holds the smallest item. Nothing beats it, so `smallestIndex` stays 0 and the swap exchanges place `start` with place 0, undoing earlier work. Starting from `start` limits the search to the waiting part.

**Dry run:** `repairSelectionStart([3, 1, 2])`.

| Step | `start` | `smallestIndex` after the scan | Swap | Array afterwards |
|---|---|---|---|---|
| 1 | 0 | 1 (value 1) | places 0 and 1 | 1 3 2 |
| 2 | 1 | 2 (value 2; it beats the 3) | places 1 and 2 | 1 2 3 |

(With the bug, step 2 would keep `smallestIndex = 0` and swap places 1 and 0, giving `3 1 2` again.)

**Time complexity:** O(n²), where n is `items.length`: `n(n-1)/2` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array skips the loop. A swap of a place with itself is harmless.

**Additional test:** `repairSelectionStart([2, 1, 2, 1])` returns `[1, 1, 2, 2]` (also asserted above).

### Solution 13: Fix the Missing Placement

```js
const assert = require('node:assert/strict');

function repairInsertionPlacement(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value; // put the picked-up value into the gap
  }
  return items;
}

assert.deepEqual(repairInsertionPlacement([3, 1, 2]), [1, 2, 3]);
assert.deepEqual(repairInsertionPlacement([2, 1]), [1, 2]);
assert.deepEqual(repairInsertionPlacement([]), []);
assert.deepEqual(repairInsertionPlacement([1, 2, 3]), [1, 2, 3]); // additional test: no shift happens
console.log('Solution 13: all tests passed');
```

**Approach:** The shifts only copy items to the right; the picked-up value is still sitting in the variable `value`. After the loop, `slot` is the gap, and `items[slot] = value;` puts the card down. The line is needed even when no shift happened (then it rewrites the same value).

**Dry run:** `repairInsertionPlacement([3, 1, 2])`.

| Step | `next` | `value` | Shifts | After the shifts | After `items[slot] = value` |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3 moves right, `slot` becomes 0 | 3 3 2 | 1 3 2 |
| 2 | 2 | 2 | 3 moves right, then 1 is not bigger: `slot` is 1 | 1 3 3 | 1 2 3 |

**Time complexity:** O(n²) worst case, where n is `items.length`; O(n) on sorted input.

**Space complexity:** O(1) auxiliary.

**Edge cases:** On sorted input the missing line would not have shown up, because the unchanged slot already holds `value`. The bug only appears once something shifts.

**Additional test:** `repairInsertionPlacement([1, 2, 3])` returns `[1, 2, 3]` (also asserted above).

### Solution 14: Words A to Z

```js
const assert = require('node:assert/strict');

function sortWordsAlphabetically(words) {
  for (let next = 1; next < words.length; next++) {
    const word = words[next];
    let slot = next;
    while (slot > 0 && words[slot - 1] > word) {
      words[slot] = words[slot - 1];
      slot -= 1;
    }
    words[slot] = word;
  }
  return words;
}

assert.deepEqual(sortWordsAlphabetically(['pear', 'apple', 'fig']), ['apple', 'fig', 'pear']);
assert.deepEqual(sortWordsAlphabetically(['b', 'B', 'a', 'A']), ['A', 'B', 'a', 'b']);
assert.deepEqual(sortWordsAlphabetically([]), []);
assert.deepEqual(sortWordsAlphabetically(['item10', 'item2']), ['item10', 'item2']); // additional test: text order
assert.deepEqual(sortWordsAlphabetically(['ab', 'a']), ['a', 'ab']);
console.log('Solution 14: all tests passed');
```

**Approach:** Insertion sort does not care what the items are, only how `>` compares them. For two strings, `>` compares the character codes from left to right, and a shorter prefix is smaller (`'a' < 'ab'`). Capital letters have smaller codes than small letters, so they come first. `'item10'` comes before `'item2'` because the character `'1'` is smaller than `'2'`.

**Dry run:** `sortWordsAlphabetically(['b', 'B', 'a', 'A'])`.

| Step | `next` | `word` | Shifted (strictly greater) | Array afterwards |
|---|---|---|---|---|
| 1 | 1 | `B` | `b` | B b a A |
| 2 | 2 | `a` | `b` (`B` is smaller) | B a b A |
| 3 | 3 | `A` | `b`, `a`, `B` | A B a b |

**Time complexity:** O(n² * L) in the worst case, where n is the number of words and L is the length of the longest common start of two words (one string comparison costs up to L steps). For short words treat it as O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array is returned as is. Equal words are never shifted, so duplicates keep their order.

**Additional test:** `['item10', 'item2']` stays in that order (also asserted above).

### Solution 15: Case-Blind Alphabet

```js
const assert = require('node:assert/strict');

function sortWordsCaseBlind(words) {
  for (let next = 1; next < words.length; next++) {
    const word = words[next];
    const key = word.toLowerCase();
    let slot = next;
    while (slot > 0 && words[slot - 1].toLowerCase() > key) {
      words[slot] = words[slot - 1];
      slot -= 1;
    }
    words[slot] = word;
  }
  return words;
}

assert.deepEqual(sortWordsCaseBlind(['pear', 'Apple', 'fig', 'apple']), ['Apple', 'apple', 'fig', 'pear']);
assert.deepEqual(sortWordsCaseBlind(['b', 'B', 'a']), ['a', 'b', 'B']);
assert.deepEqual(sortWordsCaseBlind([]), []);
assert.deepEqual(sortWordsCaseBlind(['Zed', 'amy', 'BOB']), ['amy', 'BOB', 'Zed']); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The comparison uses lower-case copies (`toLowerCase()` returns a new string), but the array keeps the original words. Insertion sort with a strict `>` is stable, so words whose lower-case forms are equal stay in their input order. `key` is computed once per picked-up word, not once per comparison.

**Dry run:** `sortWordsCaseBlind(['pear', 'Apple', 'fig', 'apple'])`.

| Step | `next` | `word` (key) | Shifted | Array afterwards |
|---|---|---|---|---|
| 1 | 1 | `Apple` (apple) | `pear` | Apple pear fig apple |
| 2 | 2 | `fig` (fig) | `pear` (`apple` is not greater) | Apple fig pear apple |
| 3 | 3 | `apple` (apple) | `pear`, `fig` (`apple` is not greater than `apple`) | Apple apple fig pear |

**Time complexity:** O(n²) comparisons in the worst case, where n is the number of words (each lower-casing costs time proportional to the word length).

**Space complexity:** O(1) auxiliary apart from the temporary lower-case strings.

**Edge cases:** Words that differ only in case tie and keep their order. An empty array is unchanged.

**Additional test:** `['Zed', 'amy', 'BOB']` becomes `['amy', 'BOB', 'Zed']` (also asserted above).

### Solution 16: Scoreboard by Score

```js
const assert = require('node:assert/strict');

function rankByScore(players) {
  for (let start = 0; start < players.length - 1; start++) {
    let best = start;
    for (let index = start + 1; index < players.length; index++) {
      if (players[index].score > players[best].score) {
        best = index;
      }
    }
    if (best !== start) {
      const spare = players[start]; // the whole object moves, so name and score stay together
      players[start] = players[best];
      players[best] = spare;
    }
  }
  return players;
}

const ana = { name: 'Ana', score: 30 };
const ben = { name: 'Ben', score: 50 };
const cy = { name: 'Cy', score: 40 };
assert.deepEqual(rankByScore([ana, ben, cy]), [
  { name: 'Ben', score: 50 },
  { name: 'Cy', score: 40 },
  { name: 'Ana', score: 30 },
]);
assert.deepEqual(rankByScore([{ name: 'Dee', score: 7 }]), [{ name: 'Dee', score: 7 }]);
assert.deepEqual(rankByScore([]), []);
const ranked = rankByScore([{ name: 'A', score: 1 }, { name: 'B', score: 2 }, { name: 'C', score: 3 }, { name: 'D', score: 0 }]);
assert.deepEqual(ranked.map((player) => player.name), ['C', 'B', 'A', 'D']); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** This is selection sort for descending order. The comparison reads `players[index].score`, but the swap moves the whole object, so each name keeps its own score. Because all scores are different, there are no ties to worry about (selection sort is not stable).

**Dry run:** `rankByScore` on Ana 30, Ben 50, Cy 40.

| Step | `start` | Scan | `best` | Swap | Order afterwards |
|---|---|---|---|---|---|
| 1 | 0 | Ben 50 beats Ana 30; Cy 40 does not beat Ben | 1 | places 0 and 1 | Ben, Ana, Cy |
| 2 | 1 | Cy 40 beats Ana 30 | 2 | places 1 and 2 | Ben, Cy, Ana |

**Time complexity:** O(n²), where n is the number of players: `n(n-1)/2` comparisons and at most `n - 1` swaps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-player arrays are returned unchanged. If scores could tie, the result for tied players would depend on the algorithm, which is why the problem promises distinct scores.

**Additional test:** four players with scores 1, 2, 3, 0 come out as `C, B, A, D` (also asserted above).

### Solution 17: Plain Bubble Cost

```js
const assert = require('node:assert/strict');

function plainBubbleCost(items) {
  const work = [...items];
  let comparisons = 0;
  let swaps = 0;
  for (let pass = 0; pass < work.length - 1; pass++) {
    for (let index = 0; index < work.length - 1 - pass; index++) {
      comparisons += 1; // one test of one pair
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
        swaps += 1;
      }
    }
  }
  return { comparisons, swaps };
}

assert.deepEqual(plainBubbleCost([3, 1, 2]), { comparisons: 3, swaps: 2 });
assert.deepEqual(plainBubbleCost([1, 2, 3, 4]), { comparisons: 6, swaps: 0 });
assert.deepEqual(plainBubbleCost([4, 3, 2, 1]), { comparisons: 6, swaps: 6 });
assert.deepEqual(plainBubbleCost([]), { comparisons: 0, swaps: 0 });
const original = [2, 1];
assert.deepEqual(plainBubbleCost(original), { comparisons: 1, swaps: 1 }); // additional test: two items
assert.deepEqual(original, [2, 1]); // the input is untouched
console.log('Solution 17: all tests passed');
```

**Approach:** The counter goes up once per tested pair, before the test, so a pair that is not swapped still counts. Plain bubble sort tests `(n - 1) + (n - 2) + ... + 1 = n(n-1)/2` pairs whatever the values are. The swap counter goes up only inside the `if`. Each swap removes exactly one inversion, so `swaps` equals the number of inversions of the input.

**Dry run:** `plainBubbleCost([3, 1, 2])`.

| Step | `pass` | `index` | Pair | Swap? | `comparisons` | `swaps` |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 3, 1 | yes | 1 | 1 |
| 2 | 0 | 1 | 3, 2 | yes | 2 | 2 |
| 3 | 1 | 0 | 1, 2 | no | 3 | 2 |

**Time complexity:** O(n²), where n is `items.length`.

**Space complexity:** O(n) auxiliary for the copy `work`; the sort itself needs O(1) beyond it.

**Edge cases:** An empty or one-item array has no pairs, so both counts are 0. Sorted input costs all the comparisons but no swaps, because plain bubble sort has no early exit.

**Additional test:** `plainBubbleCost([2, 1])` returns `{ comparisons: 1, swaps: 1 }` and leaves the input unchanged (also asserted above).

### Solution 18: Selection Swap Count

```js
const assert = require('node:assert/strict');

function selectionCost(items) {
  const work = [...items];
  let comparisons = 0;
  let swaps = 0;
  for (let start = 0; start < work.length - 1; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < work.length; index++) {
      comparisons += 1;
      if (work[index] < work[smallestIndex]) {
        smallestIndex = index;
      }
    }
    if (smallestIndex !== start) {
      const spare = work[start];
      work[start] = work[smallestIndex];
      work[smallestIndex] = spare;
      swaps += 1;
    }
  }
  return { comparisons, swaps };
}

assert.deepEqual(selectionCost([29, 10, 14, 37, 13]), { comparisons: 10, swaps: 3 });
assert.deepEqual(selectionCost([1, 2, 3, 4, 5]), { comparisons: 10, swaps: 0 });
assert.deepEqual(selectionCost([5, 4, 3, 2, 1]), { comparisons: 10, swaps: 2 });
assert.deepEqual(selectionCost([2, 1]), { comparisons: 1, swaps: 1 });
assert.deepEqual(selectionCost([]), { comparisons: 0, swaps: 0 }); // additional test: nothing to do
assert.deepEqual(selectionCost([4, 4, 4]), { comparisons: 3, swaps: 0 }); // equal items never move
console.log('Solution 18: all tests passed');
```

**Approach:** The inner loop always scans the whole waiting part, so the comparison count is `(n - 1) + ... + 1 = n(n-1)/2` for every input. The swap is the only part that depends on the values, and it is counted only when the smallest item is not already at `start`. That keeps swaps at most `n - 1`.

**Dry run:** `selectionCost([29, 10, 14, 37, 13])`.

| `start` | Comparisons in this step | `smallestIndex` | Swap? | Totals (comparisons, swaps) |
|---|---|---|---|---|
| 0 | 4 | 1 | yes | 4, 1 |
| 1 | 3 | 4 | yes | 7, 2 |
| 2 | 2 | 2 | no (already in place) | 9, 2 |
| 3 | 1 | 4 | yes | 10, 3 |

**Time complexity:** O(n²), where n is `items.length`: always `n(n-1)/2` comparisons.

**Space complexity:** O(n) auxiliary for the copy; the sort needs O(1) beyond it.

**Edge cases:** Strict `<` means equal items never become the new smallest, so `[4, 4, 4]` needs no swap. Empty and one-item arrays give `{ comparisons: 0, swaps: 0 }`.

**Additional test:** `selectionCost([4, 4, 4])` returns `{ comparisons: 3, swaps: 0 }` (also asserted above).

### Solution 19: Landing Spots

```js
const assert = require('node:assert/strict');

function landingSpots(items) {
  const work = [...items];
  const spots = [];
  for (let next = 1; next < work.length; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0 && work[slot - 1] > value) {
      work[slot] = work[slot - 1];
      slot -= 1;
    }
    work[slot] = value;
    spots.push(slot); // the place where the card was put down
  }
  return spots;
}

assert.deepEqual(landingSpots([12, 11, 13, 5, 6]), [0, 2, 0, 1]);
assert.deepEqual(landingSpots([1, 2, 3]), [1, 2]);
assert.deepEqual(landingSpots([3, 2, 1]), [0, 0]);
assert.deepEqual(landingSpots([]), []);
assert.deepEqual(landingSpots([7]), []);
assert.deepEqual(landingSpots([2, 2, 2]), [1, 2]); // additional test: equal cards do not move
console.log('Solution 19: all tests passed');
```

**Approach:** After the shifting loop, `slot` is the gap where the picked-up card is written, so it is the landing place. Recording `slot` after each step gives one entry per picked-up card. Because the loop shifts only strictly bigger items, a card stops behind an equal one, and a card that needs no move lands at `next`.

**Dry run:** `landingSpots([12, 11, 13, 5, 6])`.

| Step | `next` | `value` | Shifts | `slot` (landing) | Array afterwards |
|---|---|---|---|---|---|
| 1 | 1 | 11 | 12 | 0 | 11 12 13 5 6 |
| 2 | 2 | 13 | none | 2 | 11 12 13 5 6 |
| 3 | 3 | 5 | 13, 12, 11 | 0 | 5 11 12 13 6 |
| 4 | 4 | 6 | 13, 12, 11 | 1 | 5 6 11 12 13 |

**Time complexity:** O(n²) worst case, where n is `items.length`; O(n) for sorted input.

**Space complexity:** O(n) auxiliary for the copy and the result.

**Edge cases:** Fewer than two items gives `[]`. Equal items land at their own place (`[2, 2, 2]` gives `[1, 2]`).

**Additional test:** `landingSpots([2, 2, 2])` returns `[1, 2]` (also asserted above).

### Solution 20: Leave the Input Alone

```js
const assert = require('node:assert/strict');

function sortedCopyByInsertion(items) {
  const copy = [...items]; // a new array: the caller's array is never touched
  for (let next = 1; next < copy.length; next++) {
    const value = copy[next];
    let slot = next;
    while (slot > 0 && copy[slot - 1] > value) {
      copy[slot] = copy[slot - 1];
      slot -= 1;
    }
    copy[slot] = value;
  }
  return copy;
}

const original = [3, 1, 2];
const result = sortedCopyByInsertion(original);
assert.deepEqual(result, [1, 2, 3]);
assert.deepEqual(original, [3, 1, 2]);
assert.notEqual(result, original); // two different array objects
assert.deepEqual(sortedCopyByInsertion([2, 2, 1]), [1, 2, 2]);
const empty = [];
assert.notEqual(sortedCopyByInsertion(empty), empty); // additional test: even an empty array is copied
assert.deepEqual(sortedCopyByInsertion(empty), []);
console.log('Solution 20: all tests passed');
```

**Approach:** `[...items]` builds a new array holding the same numbers. All the sorting happens on `copy`, so `items` keeps its order. Writing `const copy = items` would only give the same array a second name, and the caller's array would be sorted too.

**Dry run:** `sortedCopyByInsertion([3, 1, 2])`.

| Step | `items` (caller's) | `copy` |
|---|---|---|
| after the spread | 3 1 2 | 3 1 2 |
| `next` = 1, value 1 | 3 1 2 | 1 3 2 |
| `next` = 2, value 2 | 3 1 2 | 1 2 3 |

**Time complexity:** O(n²) worst case, where n is `items.length`, plus O(n) to copy.

**Space complexity:** O(n): the copy is the result.

**Edge cases:** An empty input gives a new empty array, not the same object. The input is read once, to copy it, and never written.

**Additional test:** `sortedCopyByInsertion([])` returns an array that is not the input (also asserted above).

### Solution 21: Bubble With Early Exit

```js
const assert = require('node:assert/strict');

function bubbleSortEarlyExit(items) {
  let passes = 0;
  for (let pass = 0; pass < items.length - 1; pass++) {
    passes += 1;
    let swapped = false;
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swapped = true;
      }
    }
    if (!swapped) {
      break; // no pair was out of order, so the array is sorted
    }
  }
  return passes;
}

assert.equal(bubbleSortEarlyExit([1, 2, 3, 4]), 1);
assert.equal(bubbleSortEarlyExit([2, 1, 3, 4]), 2);
assert.equal(bubbleSortEarlyExit([4, 3, 2, 1]), 3);
assert.equal(bubbleSortEarlyExit([1]), 0);
assert.equal(bubbleSortEarlyExit([]), 0);
const data = [5, 1, 4, 2, 8];
assert.equal(bubbleSortEarlyExit(data), 3); // additional test: the array is sorted too
assert.deepEqual(data, [1, 2, 4, 5, 8]);
console.log('Solution 21: all tests passed');
```

**Approach:** A pass with no swap means every neighbouring pair is in order, and since "not bigger" is transitive, the whole array is sorted. A flag `swapped` is reset at the start of each pass and set when a swap happens. The pass that finds nothing is still a pass, so it is counted before the `break`. The outer loop never exceeds `length - 1` passes, so for `[4, 3, 2, 1]` it ends by itself after 3 passes.

**Dry run:** `bubbleSortEarlyExit([2, 1, 3, 4])`.

| `pass` | Pairs tested | `swapped` | `passes` afterwards |
|---|---|---|---|
| 0 | (2, 1) swap; (2, 3) no; (3, 4) no | `true` | 1 |
| 1 | (1, 2) no; (2, 3) no | `false`, so `break` | 2 |

**Time complexity:** O(n²) worst case, where n is `items.length`; O(n) best case (sorted input: one pass of `n - 1` comparisons).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays make 0 passes. Reversed input makes the maximum `n - 1`.

**Additional test:** `bubbleSortEarlyExit([5, 1, 4, 2, 8])` returns `3` and leaves the array sorted (also asserted above).

### Solution 22: Shrinking Passes

```js
const assert = require('node:assert/strict');

function countBubbleComparisons(items, shrink) {
  const work = [...items];
  let comparisons = 0;
  for (let pass = 0; pass < work.length - 1; pass++) {
    let stop = work.length - 1; // number of pairs this pass walks
    if (shrink) {
      stop = work.length - 1 - pass;
    }
    let swapped = false;
    for (let index = 0; index < stop; index++) {
      comparisons += 1;
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return comparisons;
}

function shrinkingSavings(items) {
  return {
    fullWalk: countBubbleComparisons(items, false),
    shrinking: countBubbleComparisons(items, true),
  };
}

assert.deepEqual(shrinkingSavings([5, 1, 4, 2, 8]), { fullWalk: 12, shrinking: 9 });
assert.deepEqual(shrinkingSavings([3, 2, 1]), { fullWalk: 4, shrinking: 3 });
assert.deepEqual(shrinkingSavings([1, 2, 3]), { fullWalk: 2, shrinking: 2 });
assert.deepEqual(shrinkingSavings([]), { fullWalk: 0, shrinking: 0 });
const original = [2, 3, 4, 5, 1];
assert.deepEqual(shrinkingSavings(original), { fullWalk: 16, shrinking: 10 }); // additional test
assert.deepEqual(original, [2, 3, 4, 5, 1]);
console.log('Solution 22: all tests passed');
```

**Approach:** Both versions swap exactly the same pairs in the same order, because the pairs skipped by the shrinking version are in the finished tail, where no swap can happen. So they make the same number of passes, and only the walk length differs. One helper takes a flag, and the answer calls it on two fresh copies of the input.

**Dry run:** `shrinkingSavings([3, 2, 1])`.

| `pass` | Pairs walked (shrinking) | Pairs walked (full) | Swap in the pass? |
|---|---|---|---|
| 0 | 2 | 2 | yes (3 moves to the end: 2 1 3) |
| 1 | 1 | 2 | yes (2, 1 swap: 1 2 3) |

The pass loop then ends (`pass < 2` is false). Shrinking total: `2 + 1 = 3`. Full walk total: `2 + 2 = 4`.

**Time complexity:** O(n²), where n is `items.length`, for each of the two runs.

**Space complexity:** O(n) auxiliary for each copy.

**Edge cases:** A sorted array needs one pass and gives the same count for both versions (`n - 1`). Empty and one-item arrays give 0.

**Additional test:** `[2, 3, 4, 5, 1]` needs 4 passes: `16` comparisons with the full walk and `4 + 3 + 2 + 1 = 10` with the shrinking range (also asserted above).

### Solution 23: Selection Sort Reorders Ties

```js
const assert = require('node:assert/strict');

function tagsAfterSelection(records) {
  const work = [...records]; // copies the list, not the record objects, which are only reordered
  for (let start = 0; start < work.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < work.length; index++) {
      if (work[index].key < work[smallest].key) {
        smallest = index;
      }
    }
    const spare = work[start];
    work[start] = work[smallest];
    work[smallest] = spare;
  }
  const tags = [];
  for (let index = 0; index < work.length; index++) {
    tags.push(work[index].tag);
  }
  return tags;
}

const first = [{ tag: 'A', key: 2 }, { tag: 'B', key: 2 }, { tag: 'C', key: 1 }];
assert.deepEqual(tagsAfterSelection(first), ['C', 'B', 'A']);
assert.deepEqual(first.map((record) => record.tag), ['A', 'B', 'C']); // the input keeps its order
assert.deepEqual(tagsAfterSelection([{ tag: 'X', key: 1 }, { tag: 'Y', key: 2 }, { tag: 'Z', key: 2 }]), ['X', 'Y', 'Z']);
assert.deepEqual(tagsAfterSelection([]), []);
const four = [{ tag: 'P', key: 2 }, { tag: 'Q', key: 1 }, { tag: 'R', key: 2 }, { tag: 'S', key: 1 }];
assert.deepEqual(tagsAfterSelection(four), ['Q', 'S', 'R', 'P']); // additional test: P and R traded places
console.log('Solution 23: all tests passed');
```

**Approach:** The function is selection sort on a copy, followed by a loop that collects the tags. The instability comes from the swap: the record at `start` is sent to the place the smallest record came from, and that place can be behind an equal-keyed record.

**Dry run:** `tagsAfterSelection` on A (2), B (2), C (1).

| Step | `start` | `smallest` | Swap | Order afterwards |
|---|---|---|---|---|
| 1 | 0 | 2 (C, key 1) | places 0 and 2 | C, B, A |
| 2 | 1 | 1 (A, key 2, is not strictly smaller than B, key 2) | none | C, B, A |

A moved behind B, although it came first.

**Time complexity:** O(n²), where n is `records.length`.

**Space complexity:** O(n) auxiliary for the copy and the tags.

**Edge cases:** An empty list gives `[]`. If the smallest is already in place there is no swap and no reordering of ties.

**Additional test:** the four-record input `P2, Q1, R2, S1` gives `Q, S, R, P`: P and R, both key 2, traded places (also asserted above).

### Solution 24: Fix the Unstable Insertion

```js
const assert = require('node:assert/strict');

function repairStableInsertion(students) {
  for (let next = 1; next < students.length; next++) {
    const student = students[next];
    let slot = next;
    while (slot > 0 && students[slot - 1].grade > student.grade) { // strict: equal grades stay put
      students[slot] = students[slot - 1];
      slot -= 1;
    }
    students[slot] = student;
  }
  return students;
}

assert.deepEqual(
  repairStableInsertion([{ name: 'Ana', grade: 2 }, { name: 'Cy', grade: 2 }, { name: 'Ben', grade: 1 }]),
  [{ name: 'Ben', grade: 1 }, { name: 'Ana', grade: 2 }, { name: 'Cy', grade: 2 }],
);
assert.deepEqual(
  repairStableInsertion([{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }]),
  [{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }],
);
assert.deepEqual(repairStableInsertion([]), []);
const names = repairStableInsertion([
  { name: 'P', grade: 3 }, { name: 'Q', grade: 1 }, { name: 'R', grade: 3 }, { name: 'S', grade: 1 },
]).map((student) => student.name);
assert.deepEqual(names, ['Q', 'S', 'P', 'R']); // additional test: two tied pairs
console.log('Solution 24: all tests passed');
```

**Approach:** With `>=`, a picked-up student passes every student whose grade is equal or higher, so tied students swap order. Changing the test to strict `>` means a student passes only those who are clearly out of order, and stops right behind an equal grade.

**Dry run:** `repairStableInsertion` on Ana 2, Cy 2, Ben 1.

| `next` | Picked up | Students shifted | Order afterwards |
|---|---|---|---|
| 1 | Cy (2) | none: Ana's 2 is not greater than 2 | Ana, Cy, Ben |
| 2 | Ben (1) | Cy (2 > 1), then Ana (2 > 1) | Ben, Ana, Cy |

**Time complexity:** O(n²) worst case, where n is `students.length`; O(n) on sorted input.

**Space complexity:** O(1) auxiliary.

**Edge cases:** All grades equal means no shifts at all, so the order is untouched. An empty array is returned as is.

**Additional test:** grades 3, 1, 3, 1 for P, Q, R, S give `Q, S, P, R` (also asserted above).

### Solution 25: Stability Probe

```js
const assert = require('node:assert/strict');

function isStableSort(sortFunction) {
  const keys = [3, 1, 3, 2, 1, 3, 2, 1];
  const records = [];
  for (let position = 0; position < keys.length; position++) {
    records.push({ key: keys[position], position });
  }
  sortFunction(records);
  for (let index = 0; index < records.length - 1; index++) {
    const left = records[index];
    const right = records[index + 1];
    if (left.key > right.key) {
      return false; // not sorted at all
    }
    if (left.key === right.key && left.position > right.position) {
      return false; // tie order was changed
    }
  }
  return true;
}

// Three sorts to test the probe with (each sorts in place by key).
function insertionSortByKey(records) {
  for (let next = 1; next < records.length; next++) {
    const record = records[next];
    let slot = next;
    while (slot > 0 && records[slot - 1].key > record.key) {
      records[slot] = records[slot - 1];
      slot -= 1;
    }
    records[slot] = record;
  }
}

function selectionSortByKey(records) {
  for (let start = 0; start < records.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < records.length; index++) {
      if (records[index].key < records[smallest].key) {
        smallest = index;
      }
    }
    const spare = records[start];
    records[start] = records[smallest];
    records[smallest] = spare;
  }
}

assert.equal(isStableSort(insertionSortByKey), true);
assert.equal(isStableSort(selectionSortByKey), false);
assert.equal(isStableSort(function doNothing() {}), false);
assert.equal(isStableSort((records) => records.reverse()), false); // additional test: reversing is not sorting
console.log('Solution 25: all tests passed');
```

**Approach:** The test array has several tied keys, and the position field records each record's original index, so tie order can be checked after the sort. A stable result must satisfy two things for every neighbouring pair: the keys never decrease, and for equal keys the positions increase. A function that does nothing fails the first condition, which stops the probe from calling "unchanged" stable.

**Dry run:** the selection sort under test, each entry written `key:position`.

| After | Order |
|---|---|
| start | 3:0 1:1 3:2 2:3 1:4 3:5 2:6 1:7 |
| step 1 | 1:1 3:0 3:2 2:3 1:4 3:5 2:6 1:7 |
| step 2 | 1:1 1:4 3:2 2:3 3:0 3:5 2:6 1:7 |
| step 3 | 1:1 1:4 1:7 2:3 3:0 3:5 2:6 3:2 |
| step 5 (final) | 1:1 1:4 1:7 2:3 2:6 3:5 3:0 3:2 |

The final order is sorted by key, but the key-3 records appear as positions 5, 0, 2. The pair `3:5, 3:0` has `5 > 0`, so the probe returns `false`.

**Time complexity:** O(n) for the check with n = 8 records, plus the cost of the sort under test.

**Space complexity:** O(n) auxiliary for the records.

**Edge cases:** A sort that leaves the array alone, or reverses it, fails the key-order test. A sort could be stable on this input by luck only if it never moves tied records past each other, which is exactly what stability means.

**Additional test:** `isStableSort((records) => records.reverse())` is `false` (also asserted above).

### Solution 26: Insertion Sort With a Comparator

```js
const assert = require('node:assert/strict');

function insertionSortWith(items, compare) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && compare(items[slot - 1], value) > 0) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
  return items;
}

assert.deepEqual(insertionSortWith([3, 1, 2], (a, b) => a - b), [1, 2, 3]);
assert.deepEqual(insertionSortWith([3, 1, 2], (a, b) => b - a), [3, 2, 1]);
assert.deepEqual(insertionSortWith(['pear', 'fig', 'plum'], (a, b) => a.length - b.length), ['fig', 'pear', 'plum']);
assert.deepEqual(insertionSortWith([], (a, b) => a - b), []);
assert.deepEqual(insertionSortWith(['bb', 'a', 'cc', 'd'], (a, b) => a.length - b.length), ['a', 'd', 'bb', 'cc']); // ties keep order
console.log('Solution 26: all tests passed');
```

**Approach:** The only change from the plain sort is that `items[slot - 1] > value` became `compare(items[slot - 1], value) > 0`. A positive result means the left item belongs after the picked-up value, so it must move right. A result of `0` (a tie) or a negative number stops the shifting, which keeps tied items in their input order.

**Dry run:** `insertionSortWith([3, 1, 2], (a, b) => b - a)`.

| Step | `next` | `value` | `compare(left, value)` | Action | Array afterwards |
|---|---|---|---|---|---|
| 1 | 1 | 1 | `compare(3, 1)` is `1 - 3 = -2` | stop | 3 1 2 |
| 2 | 2 | 2 | `compare(1, 2)` is `2 - 1 = 1` | shift 1 right | 3 1 1 |
| 2 | 2 | 2 | `compare(3, 2)` is `2 - 3 = -1` | stop, write 2 | 3 2 1 |

**Time complexity:** O(n²) comparator calls in the worst case, where n is `items.length`; O(n) when the input is already in the wanted order.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty or one-item array never calls the comparator, because the loop does not run.

**Additional test:** words `bb, a, cc, d` sorted by length give `a, d, bb, cc`: the tied words keep their input order (also asserted above).

### Solution 27: Sort by Absolute Value

```js
const assert = require('node:assert/strict');

function sortByAbsolute(numbers) {
  for (let next = 1; next < numbers.length; next++) {
    const value = numbers[next];
    const key = Math.abs(value);
    let slot = next;
    while (slot > 0 && Math.abs(numbers[slot - 1]) > key) {
      numbers[slot] = numbers[slot - 1];
      slot -= 1;
    }
    numbers[slot] = value; // the original number, not its absolute value
  }
  return numbers;
}

assert.deepEqual(sortByAbsolute([3, -1, -3, 2]), [-1, 2, 3, -3]);
assert.deepEqual(sortByAbsolute([-2, 2, -2]), [-2, 2, -2]);
assert.deepEqual(sortByAbsolute([0, -1, 1]), [0, -1, 1]);
assert.deepEqual(sortByAbsolute([]), []);
assert.deepEqual(sortByAbsolute([5, -4, 4, -5]), [-4, 4, 5, -5]); // additional test: two tied pairs
console.log('Solution 27: all tests passed');
```

**Approach:** The comparison uses `Math.abs`, but the array keeps the real numbers, and the picked-up `value` is written back unchanged. A strict `>` on the keys means equal absolute values are never moved past each other, so `3` stays before `-3` when it came first.

**Dry run:** `sortByAbsolute([3, -1, -3, 2])`.

| Step | `next` | `value` (key) | Shifted (key greater than the value's key) | Array afterwards |
|---|---|---|---|---|
| 1 | 1 | -1 (1) | 3 (key 3) | -1 3 -3 2 |
| 2 | 2 | -3 (3) | none (the 3 has key 3, not greater) | -1 3 -3 2 |
| 3 | 3 | 2 (2) | -3 (3), 3 (3); not -1 (1) | -1 2 3 -3 |

**Time complexity:** O(n²) worst case, where n is `numbers.length`; O(n) when already ordered.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero has key 0 and goes first. Numbers with equal keys keep their order. An empty array is returned unchanged.

**Additional test:** `[5, -4, 4, -5]` gives `[-4, 4, 5, -5]` (also asserted above).

### Solution 28: Keep the Pair Together

```js
const assert = require('node:assert/strict');

function sortScoresWithNames(scores, names) {
  for (let next = 1; next < scores.length; next++) {
    const score = scores[next];
    const name = names[next]; // pick up both values
    let slot = next;
    while (slot > 0 && scores[slot - 1] > score) {
      scores[slot] = scores[slot - 1];
      names[slot] = names[slot - 1]; // the name moves with its score
      slot -= 1;
    }
    scores[slot] = score;
    names[slot] = name;
  }
}

const scores = [30, 10, 20];
const names = ['Ana', 'Ben', 'Cy'];
assert.equal(sortScoresWithNames(scores, names), undefined);
assert.deepEqual(scores, [10, 20, 30]);
assert.deepEqual(names, ['Ben', 'Cy', 'Ana']);
const oneScore = [5];
const oneName = ['Dee'];
sortScoresWithNames(oneScore, oneName);
assert.deepEqual([oneScore, oneName], [[5], ['Dee']]);
const noScores = [];
const noNames = [];
sortScoresWithNames(noScores, noNames);
assert.deepEqual([noScores, noNames], [[], []]);
const moreScores = [4, 3, 2, 1];
const moreNames = ['d', 'c', 'b', 'a'];
sortScoresWithNames(moreScores, moreNames); // additional test: reversed input
assert.deepEqual(moreNames, ['a', 'b', 'c', 'd']);
console.log('Solution 28: all tests passed');
```

**Approach:** It is insertion sort on `scores`, with every write repeated on `names`. The picked-up score and name are saved together, each shift copies both arrays at the same index, and both saved values are written into the same gap. Because the two arrays always receive identical moves, `names[i]` keeps describing `scores[i]`.

**Dry run:** `scores = [30, 10, 20]`, `names = ['Ana', 'Ben', 'Cy']`.

| Step | `next` | Picked up | Shifts | `scores` afterwards | `names` afterwards |
|---|---|---|---|---|---|
| 1 | 1 | 10, Ben | 30 and Ana move right | 10 30 20 | Ben Ana Cy |
| 2 | 2 | 20, Cy | 30 and Ana move right; 10 is not bigger | 10 20 30 | Ben Cy Ana |

**Time complexity:** O(n²) worst case, where n is the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays skip the loop. The function returns nothing, so the caller must look at the two arrays. With tied scores the sort would keep the tied pairs in input order, because the test is strict.

**Additional test:** reversed scores `[4, 3, 2, 1]` bring `['d', 'c', 'b', 'a']` to `['a', 'b', 'c', 'd']` (also asserted above).

### Solution 29: k Largest After k Passes

```js
const assert = require('node:assert/strict');

function kLargestByBubble(items, k) {
  const work = [...items];
  for (let pass = 0; pass < k; pass++) {
    for (let index = 0; index < work.length - 1 - pass; index++) {
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
      }
    }
  }
  const largest = [];
  for (let place = work.length - 1; place >= work.length - k; place--) {
    largest.push(work[place]); // the last k places, read from the end
  }
  return largest;
}

assert.deepEqual(kLargestByBubble([3, 9, 4, 1, 7, 2], 2), [9, 7]);
assert.deepEqual(kLargestByBubble([5, 1, 4], 3), [5, 4, 1]);
assert.deepEqual(kLargestByBubble([5, 1, 4], 0), []);
assert.deepEqual(kLargestByBubble([], 0), []);
const original = [2, 8, 8, 1];
assert.deepEqual(kLargestByBubble(original, 2), [8, 8]); // additional test: repeated values count separately
assert.deepEqual(original, [2, 8, 8, 1]);
console.log('Solution 29: all tests passed');
```

**Approach:** After pass `p`, the `p` biggest items sit in the last `p` places in sorted order, so `k` passes are enough and the rest of the sort is never done. The function copies the input, does `k` passes, and reads the last `k` places from the end. Passes after `items.length - 1` have an empty inner loop, so `k = items.length` is safe.

**Dry run:** `kLargestByBubble([3, 9, 4, 1, 7, 2], 2)`.

| `pass` | Walk (pairs up to index `length - 2 - pass`) | `work` afterwards |
|---|---|---|
| 0 | 3,9 no; 9,4 swap; 9,1 swap; 9,7 swap; 9,2 swap | 3 4 1 7 2 9 |
| 1 | 3,4 no; 4,1 swap; 4,7 no; 7,2 swap | 3 1 4 2 7 9 |

The last two places are 7 and 9; read from the end the answer is `[9, 7]`.

**Time complexity:** O(n * k), where n is `items.length`: pass `p` makes `n - 1 - p` comparisons. For small `k` this is much less than a full sort.

**Space complexity:** O(n) auxiliary for the copy, plus O(k) for the result.

**Edge cases:** `k = 0` returns `[]`. Equal values are returned separately (`[8, 8]`). The input is never changed.

**Additional test:** `[2, 8, 8, 1]` with `k = 2` returns `[8, 8]` and leaves the input unchanged (also asserted above).

### Solution 30: Prefix After k Steps

```js
const assert = require('node:assert/strict');

function insertionPrefix(items, k) {
  const work = [...items];
  for (let next = 1; next <= k; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0 && work[slot - 1] > value) {
      work[slot] = work[slot - 1];
      slot -= 1;
    }
    work[slot] = value;
  }
  return work;
}

assert.deepEqual(insertionPrefix([5, 2, 9, 1, 7], 2), [2, 5, 9, 1, 7]);
assert.deepEqual(insertionPrefix([5, 2, 9, 1, 7], 3), [1, 2, 5, 9, 7]);
assert.deepEqual(insertionPrefix([5, 2, 9, 1, 7], 0), [5, 2, 9, 1, 7]);
assert.deepEqual(insertionPrefix([], 0), []);
const original = [5, 2, 9, 1, 7];
assert.deepEqual(insertionPrefix(original, 4), [1, 2, 5, 7, 9]); // additional test: all steps = a full sort
assert.deepEqual(original, [5, 2, 9, 1, 7]);
console.log('Solution 30: all tests passed');
```

**Approach:** Insertion sort picks up the items at places 1, 2, 3 and so on, and after the step for place `next` the places `0` to `next` are sorted among themselves. Stopping the loop at `next <= k` leaves the places after `k` exactly as they were. The sorted prefix is not final: the untouched 7 above may still belong in front of some of those items.

**Dry run:** `insertionPrefix([5, 2, 9, 1, 7], 3)`.

| Step | `next` | `value` | Shifts | `work` afterwards |
|---|---|---|---|---|
| 1 | 1 | 2 | 5 | 2 5 9 1 7 |
| 2 | 2 | 9 | none | 2 5 9 1 7 |
| 3 | 3 | 1 | 9, 5, 2 | 1 2 5 9 7 |

**Time complexity:** O(n + k²) in the worst case, where n is `items.length`: the copy costs O(n), and step `next` shifts at most `next` items.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** `k = 0` returns an unchanged copy. `k = items.length - 1` does the whole sort. An empty array with `k = 0` returns `[]`.

**Additional test:** `k = 4` on the five-item array returns the fully sorted `[1, 2, 5, 7, 9]` (also asserted above).

### Solution 31: Cheapest k Prices

```js
const assert = require('node:assert/strict');

function kSmallestBySelection(prices, k) {
  const work = [...prices];
  let comparisons = 0;
  for (let start = 0; start < k && start < work.length - 1; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < work.length; index++) {
      comparisons += 1;
      if (work[index] < work[smallestIndex]) {
        smallestIndex = index;
      }
    }
    if (smallestIndex !== start) {
      const spare = work[start];
      work[start] = work[smallestIndex];
      work[smallestIndex] = spare;
    }
  }
  return { smallest: work.slice(0, k), comparisons };
}

assert.deepEqual(kSmallestBySelection([8, 3, 5, 1, 9], 3), { smallest: [1, 3, 5], comparisons: 9 });
assert.deepEqual(kSmallestBySelection([8, 3, 5, 1, 9], 1), { smallest: [1], comparisons: 4 });
assert.deepEqual(kSmallestBySelection([4, 2], 2), { smallest: [2, 4], comparisons: 1 });
assert.deepEqual(kSmallestBySelection([], 0), { smallest: [], comparisons: 0 });
const original = [7, 7, 1];
assert.deepEqual(kSmallestBySelection(original, 2), { smallest: [1, 7], comparisons: 3 }); // additional test
assert.deepEqual(original, [7, 7, 1]);
console.log('Solution 31: all tests passed');
```

**Approach:** After step `s` of selection sort the first `s` places are final, so `k` steps finish `k` places and the rest of the array is left alone. The loop has two limits: `start < k`, and `start < length - 1` because the last item needs no step. `slice(0, k)` copies the finished prefix. Each step's scan counts one comparison per later item.

**Dry run:** `kSmallestBySelection([8, 3, 5, 1, 9], 3)`.

| Step | `start` | `smallestIndex` | Swap | `work` afterwards | Comparisons so far |
|---|---|---|---|---|---|
| 1 | 0 | 3 (value 1) | places 0 and 3 | 1 3 5 8 9 | 4 |
| 2 | 1 | 1 (value 3) | none | 1 3 5 8 9 | 7 |
| 3 | 2 | 2 (value 5) | none | 1 3 5 8 9 | 9 |

**Time complexity:** O(n * k), where n is `prices.length`: step `s` makes `n - 1 - s` comparisons. A full sort is O(n²), so a small `k` is much cheaper.

**Space complexity:** O(n) auxiliary for the copy, plus O(k) for the result.

**Edge cases:** `k = 0` makes no step and returns `[]` with 0 comparisons. `k = n` stops after `n - 1` steps. The input is never changed.

**Additional test:** `[7, 7, 1]` with `k = 2` returns `{ smallest: [1, 7], comparisons: 3 }` (also asserted above).

### Solution 32: Last Swap Position

```js
const assert = require('node:assert/strict');

function bubbleSortLastSwap(items) {
  let comparisons = 0;
  let end = items.length - 1; // the last index that may still be out of order
  while (end > 0) {
    let lastSwap = 0;
    for (let index = 0; index < end; index++) {
      comparisons += 1;
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        lastSwap = index;
      }
    }
    end = lastSwap; // nothing after the last swap needs another look
  }
  return comparisons;
}

const first = [3, 2, 1, 4, 5, 6];
assert.equal(bubbleSortLastSwap(first), 6);
assert.deepEqual(first, [1, 2, 3, 4, 5, 6]);
assert.equal(bubbleSortLastSwap([2, 1, 3, 4, 5, 6, 7, 8]), 7);
assert.equal(bubbleSortLastSwap([1, 2, 3]), 2);
assert.equal(bubbleSortLastSwap([]), 0);
assert.equal(bubbleSortLastSwap([5, 4, 3, 2, 1]), 10); // additional test: reversed, no shortcut available
console.log('Solution 32: all tests passed');
```

**Approach:** A swap at index `p` means the pair at `p` and `p + 1` was out of order, but every pair after it was in order, so places `p + 1` onward are final. Setting `end = lastSwap` shrinks the next pass to the pairs before `lastSwap`. A pass with no swap leaves `lastSwap = 0`, which sets `end` to 0 and ends the loop, so the early exit is built in.

**Dry run:** `bubbleSortLastSwap([3, 2, 1, 4, 5, 6])`.

| Pass | `end` | Pairs tested | Swaps | `lastSwap` | `comparisons` so far |
|---|---|---|---|---|---|
| 1 | 5 | (3,2) swap, (3,1) swap, (3,4), (4,5), (5,6) | at index 0 and 1 | 1 | 5 |
| 2 | 1 | (2,1) swap | at index 0 | 0 | 6 |
| end | 0 | the loop condition `end > 0` is false | | | 6 |

**Time complexity:** O(n²) worst case, where n is `items.length`; O(n) on sorted input (one pass, then `end` becomes 0).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays give `end <= 0`, so no pass runs. A reversed array swaps at the end of every pass, so it gains nothing from the shortcut (10 comparisons for 5 items).

**Additional test:** `bubbleSortLastSwap([5, 4, 3, 2, 1])` returns `10` (also asserted above).

### Solution 33: Stable Selection Sort

```js
const assert = require('node:assert/strict');

function stableSelectionSort(students) {
  for (let start = 0; start < students.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < students.length; index++) {
      if (students[index].grade < students[smallest].grade) {
        smallest = index; // strict <, so the first student with the smallest grade wins
      }
    }
    const chosen = students[smallest];
    for (let slot = smallest; slot > start; slot--) {
      students[slot] = students[slot - 1]; // shift instead of swap: nobody jumps over an equal grade
    }
    students[start] = chosen;
  }
  return students;
}

const roster = [
  { name: 'Ana', grade: 2 },
  { name: 'Ben', grade: 1 },
  { name: 'Cy', grade: 2 },
  { name: 'Dee', grade: 1 },
];
stableSelectionSort(roster);
assert.deepEqual(roster.map((student) => student.name), ['Ben', 'Dee', 'Ana', 'Cy']);
assert.deepEqual(
  stableSelectionSort([{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }]),
  [{ name: 'A', grade: 1 }, { name: 'B', grade: 1 }],
);
assert.deepEqual(stableSelectionSort([]), []);
const more = stableSelectionSort([
  { name: 'P', grade: 3 }, { name: 'Q', grade: 3 }, { name: 'R', grade: 1 }, { name: 'S', grade: 3 },
]);
assert.deepEqual(more.map((student) => student.name), ['R', 'P', 'Q', 'S']); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Each step still finds the first smallest student, but instead of swapping it with place `start`, it lifts it out (`chosen`), moves everyone between `start` and its old place one place right, and drops it at `start`. No student ever jumps over an equal one, so equal grades keep their order. The price is more writes: a step can shift up to `n` students, where a swap moves only two.

**Dry run:** the four-student roster (Ana 2, Ben 1, Cy 2, Dee 1).

| Step | `start` | `smallest` | Shifted right | Order afterwards |
|---|---|---|---|---|
| 1 | 0 | 1 (Ben) | Ana | Ben, Ana, Cy, Dee |
| 2 | 1 | 3 (Dee) | Ana, Cy | Ben, Dee, Ana, Cy |
| 3 | 2 | 2 (Ana, the first of the two grade-2 students) | none | Ben, Dee, Ana, Cy |

**Time complexity:** O(n²), where n is `students.length`: `n(n-1)/2` comparisons, and up to `n - 1` shifts per step (so the number of writes can reach O(n²), unlike the O(n) swaps of plain selection sort).

**Space complexity:** O(1) auxiliary.

**Edge cases:** When the smallest is already at `start` the shifting loop does nothing. An empty array is returned unchanged.

**Trade-offs:** Plain selection sort writes at most `2 * (n - 1)` slots but is unstable. This version is stable but writes more, which removes selection sort's main advantage. If stability matters and writes are cheap, insertion sort is simpler.

**Additional test:** grades 3, 3, 1, 3 for P, Q, R, S give `R, P, Q, S` (also asserted above).

### Solution 34: Add a Batch to a Sorted List

```js
const assert = require('node:assert/strict');

function addBatch(sortedItems, newItems) {
  let shifts = 0;
  for (let which = 0; which < newItems.length; which++) {
    const value = newItems[which];
    let slot = sortedItems.length;
    sortedItems.push(value); // room for the new value; the gap starts at the end
    while (slot > 0 && sortedItems[slot - 1] > value) {
      sortedItems[slot] = sortedItems[slot - 1];
      shifts += 1;
      slot -= 1;
    }
    sortedItems[slot] = value;
  }
  return shifts;
}

const first = [10, 20, 30];
assert.equal(addBatch(first, [25, 5]), 5);
assert.deepEqual(first, [5, 10, 20, 25, 30]);
const second = [1, 2];
assert.equal(addBatch(second, []), 0);
assert.deepEqual(second, [1, 2]);
const third = [];
assert.equal(addBatch(third, [3, 1, 2]), 2);
assert.deepEqual(third, [1, 2, 3]);
const batch = [4, 4];
const fourth = [4];
assert.equal(addBatch(fourth, batch), 0); // additional test: equal values land after the old ones
assert.deepEqual(fourth, [4, 4, 4]);
assert.deepEqual(batch, [4, 4]);
console.log('Solution 34: all tests passed');
```

**Approach:** Each new value is one run of insertion: push it to open a gap at the end, shift strictly bigger items right and write the value into the gap. The array is sorted again before the next value arrives, which is the "sorted prefix" idea of insertion sort. Counting a shift each time an item moves gives the total work.

**Dry run:** `addBatch([10, 20, 30], [25, 5])`.

| Step | Value | Shifts for this value | Array afterwards | Total shifts |
|---|---|---|---|---|
| 1 | 25 | 1 (the 30) | 10 20 25 30 | 1 |
| 2 | 5 | 4 (30, 25, 20, 10) | 5 10 20 25 30 | 5 |

**Time complexity:** O(m * (n + m)) shifts in the worst case, where n is `sortedItems.length` at the start and m is `newItems.length`. When m is small, this beats sorting everything again with a quadratic sort.

**Space complexity:** O(1) auxiliary; `sortedItems` grows by m slots, which is the result.

**Edge cases:** An empty batch makes no shift. A batch into an empty list is a plain insertion sort of the batch. Equal values land after the old ones.

**Additional test:** adding `[4, 4]` to `[4]` makes 0 shifts and gives `[4, 4, 4]` (also asserted above).

### Solution 35: Insert Unique

```js
const assert = require('node:assert/strict');

function insertUnique(sortedItems, value) {
  let slot = sortedItems.length;
  while (slot > 0 && sortedItems[slot - 1] > value) {
    slot -= 1; // walk left past bigger items without moving anything
  }
  if (slot > 0 && sortedItems[slot - 1] === value) {
    return false; // already present: the array stays untouched
  }
  sortedItems.push(value); // grow by one place
  for (let place = sortedItems.length - 1; place > slot; place--) {
    sortedItems[place] = sortedItems[place - 1];
  }
  sortedItems[slot] = value;
  return true;
}

const first = [2, 4, 6];
assert.equal(insertUnique(first, 5), true);
assert.deepEqual(first, [2, 4, 5, 6]);
const second = [2, 4, 6];
assert.equal(insertUnique(second, 4), false);
assert.deepEqual(second, [2, 4, 6]);
const third = [];
assert.equal(insertUnique(third, 3), true);
assert.deepEqual(third, [3]);
const fourth = [5];
assert.equal(insertUnique(fourth, 5), false);
assert.deepEqual(fourth, [5]);
const fifth = [2, 4, 6];
assert.equal(insertUnique(fifth, 1), true); // additional test: new smallest value
assert.deepEqual(fifth, [1, 2, 4, 6]);
console.log('Solution 35: all tests passed');
```

**Approach:** Plain insertion changes the array while it searches. Here the search comes first and only reads: walk left past every bigger item to find the gap. When the walk stops, the item on the left is not bigger, so it is either smaller (the value is new) or equal (a duplicate, return `false`). Only for a new value does the code grow the array, shift the tail right and write the value.

**Dry run:** `insertUnique([2, 4, 6], 5)`.

| Step | `slot` | Item on the left | Action | Array |
|---|---|---|---|---|
| start | 3 | 6 | 6 > 5: move the gap left | 2 4 6 |
| 1 | 2 | 4 | 4 > 5 is false: stop; 4 is not equal to 5 | 2 4 6 |
| 2 | 2 | | `push(5)`, then shift the tail: place 3 takes the 6 | 2 4 6 6 |
| 3 | 2 | | write 5 at place 2 | 2 4 5 6 |

**Time complexity:** O(n), where n is `sortedItems.length`: one walk from the right and at most one shift of the tail.

**Space complexity:** O(1) auxiliary; the array grows by one place only when the value is new.

**Edge cases:** An empty array accepts any value. A value equal to the largest item is found in the first check. A value smaller than everything walks all the way to `slot = 0`, which skips the equality test.

**Additional test:** inserting `1` into `[2, 4, 6]` returns `true` and gives `[1, 2, 4, 6]` (also asserted above).

### Solution 36: Sort the Newcomers

```js
const assert = require('node:assert/strict');

function sortAppended(items, sortedCount) {
  let comparisons = 0;
  const firstNewcomer = Math.max(sortedCount, 1); // one item alone is already sorted
  for (let next = firstNewcomer; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (items[slot - 1] > value) {
        items[slot] = items[slot - 1];
        slot -= 1;
      } else {
        break;
      }
    }
    items[slot] = value;
  }
  return comparisons;
}

const first = [2, 5, 8, 3, 1];
assert.equal(sortAppended(first, 3), 7);
assert.deepEqual(first, [1, 2, 3, 5, 8]);
assert.equal(sortAppended([1, 2, 3], 3), 0);
const second = [5, 1];
assert.equal(sortAppended(second, 0), 1);
assert.deepEqual(second, [1, 5]);
assert.equal(sortAppended([], 0), 0);
const third = [1, 2, 3, 0];
assert.equal(sortAppended(third, 3), 3); // additional test: one newcomer that belongs at the front
assert.deepEqual(third, [0, 1, 2, 3]);
console.log('Solution 36: all tests passed');
```

**Approach:** Insertion sort's invariant is that places `0` to `next - 1` are sorted. The caller promises that the first `sortedCount` places already are, so the loop can begin at `sortedCount` and skip the steps that would only confirm the order (one comparison each). Starting at `max(sortedCount, 1)` also covers `sortedCount = 0`, where the first item is a sorted group of one.

**Dry run:** `sortAppended([2, 5, 8, 3, 1], 3)`.

| Step | `next` | `value` | Comparisons in this step | Array afterwards |
|---|---|---|---|---|
| 1 | 3 | 3 | 3 (8, 5 shift; then 2 is not bigger) | 2 3 5 8 1 |
| 2 | 4 | 1 | 4 (8, 5, 3, 2 all shift; the front ends the loop) | 1 2 3 5 8 |

Total: 7 comparisons.

**Time complexity:** O(m * n) worst case, where n is `items.length` and m is the number of newcomers; with few newcomers it is close to O(n), much better than starting over.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `sortedCount = items.length` means no newcomers, so there are 0 comparisons. An empty array is returned as is. If the promise is false (the prefix is not sorted), the result is wrong, which is why the problem states it.

**Additional test:** `[1, 2, 3, 0]` with `sortedCount = 3` makes 3 comparisons (also asserted above), where a full insertion sort would make 5.

### Solution 37: Sort the Indexes

```js
const assert = require('node:assert/strict');

function sortedOrderOfIndexes(values) {
  const order = [];
  for (let index = 0; index < values.length; index++) {
    order.push(index);
  }
  for (let next = 1; next < order.length; next++) {
    const pickedIndex = order[next];
    let slot = next;
    while (slot > 0 && values[order[slot - 1]] > values[pickedIndex]) {
      order[slot] = order[slot - 1];
      slot -= 1;
    }
    order[slot] = pickedIndex;
  }
  return order;
}

assert.deepEqual(sortedOrderOfIndexes([30, 10, 20]), [1, 2, 0]);
assert.deepEqual(sortedOrderOfIndexes([5, 5, 1]), [2, 0, 1]);
assert.deepEqual(sortedOrderOfIndexes([4]), [0]);
assert.deepEqual(sortedOrderOfIndexes([]), []);
const values = [3, 1, 2, 1];
assert.deepEqual(sortedOrderOfIndexes(values), [1, 3, 2, 0]); // additional test: equal values keep index order
assert.deepEqual(values, [3, 1, 2, 1]);
console.log('Solution 37: all tests passed');
```

**Approach:** The array being sorted is the list of indexes, and the **key** of an index `i` is `values[i]`, so the comparison looks one level deeper: `values[order[slot - 1]]`. The `values` array is only read. Strict `>` keeps equal values in index order, because the indexes start in increasing order and equal keys never pass each other.

**Dry run:** `sortedOrderOfIndexes([30, 10, 20])`.

| Step | `next` | `pickedIndex` (value) | Shifted | `order` afterwards |
|---|---|---|---|---|
| start | | | | 0 1 2 |
| 1 | 1 | 1 (10) | index 0 (30 is bigger) | 1 0 2 |
| 2 | 2 | 2 (20) | index 0 (30 is bigger); index 1 (10) is not | 1 2 0 |

**Time complexity:** O(n²) worst case, where n is `values.length`.

**Space complexity:** O(n) for the index list (the result).

**Edge cases:** An empty array gives `[]`. The `values` array is never written, which the last assertion checks. This "sort the indexes" idea is the basis of ranking: `order[0]` is the position of the smallest value.

**Additional test:** `[3, 1, 2, 1]` gives `[1, 3, 2, 0]`: the two 1s keep their index order (also asserted above).

### Solution 38: Three Sorts, One Input

```js
const assert = require('node:assert/strict');

function bubbleWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let pass = 0; pass < work.length - 1; pass++) {
    let swapped = false;
    for (let index = 0; index < work.length - 1 - pass; index++) {
      comparisons += 1;
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
        moves += 1;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return { comparisons, moves };
}

function selectionWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let start = 0; start < work.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < work.length; index++) {
      comparisons += 1;
      if (work[index] < work[smallest]) {
        smallest = index;
      }
    }
    if (smallest !== start) {
      const spare = work[start];
      work[start] = work[smallest];
      work[smallest] = spare;
      moves += 1;
    }
  }
  return { comparisons, moves };
}

function insertionWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let next = 1; next < work.length; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (work[slot - 1] <= value) {
        break;
      }
      work[slot] = work[slot - 1];
      moves += 1;
      slot -= 1;
    }
    work[slot] = value;
  }
  return { comparisons, moves };
}

function compareThreeSorts(items) {
  return { bubble: bubbleWork(items), selection: selectionWork(items), insertion: insertionWork(items) };
}

assert.deepEqual(compareThreeSorts([5, 1, 4, 2, 8]), {
  bubble: { comparisons: 9, moves: 4 },
  selection: { comparisons: 10, moves: 2 },
  insertion: { comparisons: 7, moves: 4 },
});
assert.deepEqual(compareThreeSorts([1, 2, 3, 4]), {
  bubble: { comparisons: 3, moves: 0 },
  selection: { comparisons: 6, moves: 0 },
  insertion: { comparisons: 3, moves: 0 },
});
assert.deepEqual(compareThreeSorts([]), {
  bubble: { comparisons: 0, moves: 0 },
  selection: { comparisons: 0, moves: 0 },
  insertion: { comparisons: 0, moves: 0 },
});
const reversed = [3, 2, 1];
assert.deepEqual(compareThreeSorts(reversed), { // additional test: reversed input
  bubble: { comparisons: 3, moves: 3 },
  selection: { comparisons: 3, moves: 1 },
  insertion: { comparisons: 3, moves: 3 },
});
assert.deepEqual(reversed, [3, 2, 1]);
console.log('Solution 38: all tests passed');
```

**Approach:** Each sort has its own small function that works on a copy and counts comparisons (one per tested pair) and moves (swaps for bubble and selection, shifts for insertion). The final function only gathers the three results. Bubble and insertion stop early on ordered input, but selection must always scan the whole waiting part.

**Dry run:** `compareThreeSorts([5, 1, 4, 2, 8])`.

| Sort | How the counts arise | `comparisons` | `moves` |
|---|---|---|---|
| bubble | passes of 4, 3 and 2 comparisons; swaps 3 + 1 + 0 | 9 | 4 |
| selection | steps of 4, 3, 2 and 1 comparisons; swaps in steps 1 and 2 only | 10 | 2 |
| insertion | cards 1, 4, 2 and 8 cost 1, 2, 3 and 1 comparisons; shifts 1, 1, 2 and 0 | 7 | 4 |

**Time complexity:** O(n²), where n is `items.length`, for each of the three runs.

**Space complexity:** O(n) auxiliary for each copy.

**Edge cases:** An empty or one-item array gives zeros everywhere. Bubble swaps and insertion shifts both equal the number of inversions (4 above), but their comparison counts differ.

**Additional test:** the reversed input `[3, 2, 1]` gives `3, 3` for bubble, `3, 1` for selection and `3, 3` for insertion (also asserted above).

### Solution 39: Sort Meter

```js
const assert = require('node:assert/strict');

class SortMeter {
  constructor() {
    this.comparisons = 0;
    this.swaps = 0;
  }

  isOutOfOrder(left, right) {
    this.comparisons += 1; // count first, then answer
    return left > right;
  }

  swap(items, i, j) {
    const spare = items[i];
    items[i] = items[j];
    items[j] = spare;
    this.swaps += 1;
  }

  reset() {
    this.comparisons = 0;
    this.swaps = 0;
  }
}

function meteredBubbleSort(items, meter) {
  for (let pass = 0; pass < items.length - 1; pass++) {
    let swapped = false;
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (meter.isOutOfOrder(items[index], items[index + 1])) {
        meter.swap(items, index, index + 1);
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return items;
}

const meter = new SortMeter();
assert.deepEqual(meteredBubbleSort([5, 1, 4, 2, 8], meter), [1, 2, 4, 5, 8]);
assert.equal(meter.comparisons, 9);
assert.equal(meter.swaps, 4);
meter.reset();
assert.equal(meter.comparisons, 0);
assert.equal(meter.swaps, 0);
assert.equal(new SortMeter().isOutOfOrder(2, 2), false);
meteredBubbleSort([1, 2, 3], meter); // additional test: a sorted array after the reset
assert.equal(meter.comparisons, 2);
assert.equal(meter.swaps, 0);
console.log('Solution 39: all tests passed');
```

**Approach:** The class keeps the counters, and the sort never mentions them: it asks `meter.isOutOfOrder(...)` for every test and `meter.swap(...)` for every exchange. This separates "what the sort does" from "how its work is measured", and the same meter could be given to a selection sort or any other sort. `isOutOfOrder` increments before it returns, so every question is counted.

**Dry run:** `meteredBubbleSort([2, 1, 3], meter)` with a fresh meter.

| Step | Call | Result | `comparisons` | `swaps` | Array |
|---|---|---|---|---|---|
| 1 | `isOutOfOrder(2, 1)` | true | 1 | 0 | 2 1 3 |
| 2 | `swap(items, 0, 1)` | | 1 | 1 | 1 2 3 |
| 3 | `isOutOfOrder(2, 3)` | false | 2 | 1 | 1 2 3 |
| 4 | `isOutOfOrder(1, 2)` (second pass) | false | 3 | 1 | 1 2 3 |

The second pass made no swap, so the sort stops.

**Time complexity:** O(n²) worst case for the sort, where n is `items.length`; each meter call is O(1).

**Space complexity:** O(1) auxiliary; the meter holds two numbers.

**Edge cases:** An empty or one-item array makes no calls. `reset()` lets one meter measure several sorts. The comparison count includes tests that answer `false`.

**Additional test:** after `reset()`, sorting `[1, 2, 3]` gives 2 comparisons and 0 swaps (also asserted above).

### Solution 40: Sorted Bag

```js
const assert = require('node:assert/strict');

class SortedBag {
  constructor() {
    this.items = [];
  }

  add(value) {
    let slot = this.items.length;
    this.items.push(value); // open a gap at the end
    while (slot > 0 && this.items[slot - 1] > value) {
      this.items[slot] = this.items[slot - 1];
      slot -= 1;
    }
    this.items[slot] = value;
    return slot;
  }

  size() {
    return this.items.length;
  }

  toArray() {
    return [...this.items]; // a copy, so callers cannot disturb the order
  }

  min() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[0];
  }

  max() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[this.items.length - 1];
  }

  median() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[Math.floor((this.items.length - 1) / 2)];
  }
}

const bag = new SortedBag();
bag.add(5);
bag.add(1);
bag.add(4);
assert.deepEqual(bag.toArray(), [1, 4, 5]);
assert.equal(bag.min(), 1);
assert.equal(bag.max(), 5);
assert.equal(bag.median(), 4);
assert.equal(bag.add(2), 1);
assert.deepEqual(bag.toArray(), [1, 2, 4, 5]);
assert.equal(bag.median(), 2);
assert.equal(bag.size(), 4);
const empty = new SortedBag();
assert.equal(empty.min(), undefined);
assert.equal(empty.median(), undefined);
bag.toArray().push(99); // additional test: changing the copy does not change the bag
assert.equal(bag.size(), 4);
assert.equal(bag.add(4), 3); // equal values land after the old ones
console.log('Solution 40: all tests passed');
```

**Approach:** The bag is always sorted, because each `add` is one insertion-sort step on an already sorted array. That makes `min` the first item, `max` the last and `median` the item at index `Math.floor((size - 1) / 2)`, which is the middle for an odd count and the lower middle for an even one. The empty cases are tested first, and `toArray` hands out a copy so the order cannot be broken from outside.

**Dry run:** `add` calls 5, 1, 4 and 2.

| Call | `slot` at the end | `items` afterwards |
|---|---|---|
| `add(5)` | 0 | 5 |
| `add(1)` | 0 (5 shifts right) | 1 5 |
| `add(4)` | 1 (5 shifts right; 1 is not bigger) | 1 4 5 |
| `add(2)` | 1 (5 and 4 shift right) | 1 2 4 5 |

**Time complexity:** `add` is O(n) per call, where n is the number of values in the bag: at most n shifts. `size`, `min`, `max` and `median` are O(1). `toArray` is O(n).

**Space complexity:** O(n) to store n values; O(1) auxiliary per `add`.

**Edge cases:** An empty bag answers `undefined` for `min`, `max` and `median`. Adding a value equal to an existing one puts it after the existing ones and returns that index.

**Additional test:** pushing onto the array from `toArray()` leaves the bag's size at 4, and adding `4` again returns `3` (also asserted above).

### Solution 41: Cocktail Shaker Sort

```js
const assert = require('node:assert/strict');

function cocktailShakerSort(items) {
  let comparisons = 0;
  let lo = 0;
  let hi = items.length - 1;
  while (lo < hi) {
    let swapped = false;
    for (let index = lo; index < hi; index++) { // forward: carry the biggest to the right
      comparisons += 1;
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
    hi -= 1;
    swapped = false;
    for (let index = hi - 1; index >= lo; index--) { // backward: carry the smallest to the left
      comparisons += 1;
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
    lo += 1;
  }
  return comparisons;
}

const long = [2, 3, 4, 5, 6, 7, 8, 1];
assert.equal(cocktailShakerSort(long), 18);
assert.deepEqual(long, [1, 2, 3, 4, 5, 6, 7, 8]);
assert.equal(cocktailShakerSort([2, 3, 4, 5, 1]), 9);
assert.equal(cocktailShakerSort([1, 2, 3]), 2);
assert.equal(cocktailShakerSort([]), 0);
const reversed = [5, 4, 3, 2, 1];
assert.equal(cocktailShakerSort(reversed), 10); // additional test: reversed input
assert.deepEqual(reversed, [1, 2, 3, 4, 5]);
console.log('Solution 41: all tests passed');
```

**Approach:** A forward walk carries the biggest unfinished item to the right end, so `hi` can shrink. A backward walk carries the smallest unfinished item to the left end, so `lo` can grow. That fixes the "turtle" weakness of plain bubble sort: the small 1 in the first example crosses the whole array in a single backward walk. If either walk finds no swap, no pair is out of order and the sort stops.

**Dry run:** `cocktailShakerSort([2, 3, 4, 5, 1])`.

| Walk | Pairs tested | Swaps | Array afterwards | Comparisons so far |
|---|---|---|---|---|
| forward 1 (`lo` 0, `hi` 4) | index 0 to 3 | (5, 1) | 2 3 4 1 5 | 4 |
| backward 1 (`hi` is now 3) | index 2 down to 0 | (4, 1), (3, 1), (2, 1) | 1 2 3 4 5 | 7 |
| forward 2 (`lo` 1, `hi` 3) | index 1 to 2 | none, so stop | 1 2 3 4 5 | 9 |

**Time complexity:** O(n²) worst case, where n is `items.length`; O(n) on sorted input. In the first example it makes 18 comparisons against 28 for early-exit bubble sort.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays never enter the loop. A reversed array gains little (10 comparisons for 5 items, the same as plain bubble sort).

**Additional test:** the reversed `[5, 4, 3, 2, 1]` costs 10 comparisons and is sorted (also asserted above).

### Solution 42: Double Selection

```js
const assert = require('node:assert/strict');

function doubleSelectionSort(items) {
  let left = 0;
  let right = items.length - 1;
  while (left < right) {
    let smallestIndex = left;
    let largestIndex = left;
    for (let index = left + 1; index <= right; index++) {
      if (items[index] < items[smallestIndex]) {
        smallestIndex = index;
      }
      if (items[index] > items[largestIndex]) {
        largestIndex = index;
      }
    }
    let spare = items[left];
    items[left] = items[smallestIndex];
    items[smallestIndex] = spare;
    if (largestIndex === left) {
      largestIndex = smallestIndex; // the largest item was moved by the first swap
    }
    spare = items[right];
    items[right] = items[largestIndex];
    items[largestIndex] = spare;
    left += 1;
    right -= 1;
  }
  return items;
}

assert.deepEqual(doubleSelectionSort([4, 1, 3, 2]), [1, 2, 3, 4]);
assert.deepEqual(doubleSelectionSort([9, 1, 5, 3]), [1, 3, 5, 9]);
assert.deepEqual(doubleSelectionSort([5, 5, 5]), [5, 5, 5]);
assert.deepEqual(doubleSelectionSort([]), []);
assert.deepEqual(doubleSelectionSort([3, 2, 1]), [1, 2, 3]); // additional test: reversed
assert.deepEqual(doubleSelectionSort([2, 7, 1, 8, 2, 8]), [1, 2, 2, 7, 8, 8]);
console.log('Solution 42: all tests passed');
```

**Approach:** One scan finds both the smallest and the largest of the waiting part, and two swaps place them at the two ends. The trap is the order of the swaps: if the largest item was sitting at `left`, the first swap carries it to `smallestIndex`, so `largestIndex` must be updated before the second swap. Without the update the second swap would move whatever the first swap left at `left`.

**Dry run:** `doubleSelectionSort([9, 1, 5, 3])`.

| Step | `left`, `right` | `smallestIndex`, `largestIndex` | After the first swap | `largestIndex` corrected to | After the second swap |
|---|---|---|---|---|---|
| 1 | 0, 3 | 1, 0 | 1 9 5 3 | 1 | 1 3 5 9 |
| 2 | 1, 2 | 1, 2 | 1 3 5 9 | 2 | 1 3 5 9 |

**Time complexity:** O(n²), where n is `items.length`: about `n/2` steps, each scanning the waiting part (and making two tests per item).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays skip the loop. When all items are equal both indexes stay at `left`, and the swaps do nothing. When the smallest or largest is already in place a swap exchanges a place with itself.

**Additional test:** `[2, 7, 1, 8, 2, 8]` gives `[1, 2, 2, 7, 8, 8]` (also asserted above).

### Solution 43: Binary Insertion Sort

```js
const assert = require('node:assert/strict');

function binaryInsertionSort(items) {
  let comparisons = 0;
  let shifts = 0;
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let lo = 0;
    let hi = next; // the sorted part is places 0 to next - 1
    while (lo < hi) {
      const mid = Math.floor((lo + hi) / 2);
      comparisons += 1;
      if (items[mid] > value) {
        hi = mid;
      } else {
        lo = mid + 1; // equal items stay in front of the new one: stable
      }
    }
    for (let place = next; place > lo; place--) {
      items[place] = items[place - 1];
      shifts += 1;
    }
    items[lo] = value;
  }
  return { comparisons, shifts };
}

assert.deepEqual(binaryInsertionSort([2, 1]), { comparisons: 1, shifts: 1 });
assert.deepEqual(binaryInsertionSort([1, 2, 3]), { comparisons: 2, shifts: 0 });
assert.deepEqual(binaryInsertionSort([4, 3, 2, 1]), { comparisons: 5, shifts: 6 });
assert.deepEqual(binaryInsertionSort([]), { comparisons: 0, shifts: 0 });
const eight = [8, 7, 6, 5, 4, 3, 2, 1];
assert.deepEqual(binaryInsertionSort(eight), { comparisons: 17, shifts: 28 }); // additional test: plain needs 28 comparisons
assert.deepEqual(eight, [1, 2, 3, 4, 5, 6, 7, 8]);
assert.equal(binaryInsertionSort([1, 2, 3, 4, 5, 6, 7, 8]).comparisons, 13); // sorted input: plain needs only 7
const repeats = [2, 1, 2, 1];
binaryInsertionSort(repeats);
assert.deepEqual(repeats, [1, 1, 2, 2]);
console.log('Solution 43: all tests passed');
```

**Approach:** The prefix `0..next-1` is sorted, so a binary search can find the first place whose item is strictly bigger than the value: that is where the value belongs, and it lies after any equal items. Each loop pass halves the range and costs one comparison. The shifting is a separate loop, because the search only reads. The comparisons drop to about `log2(next)` per item, but every bigger item still has to move, so the shifts are unchanged.

**Dry run:** `binaryInsertionSort([4, 3, 2, 1])`.

| Step | `next` | `value` | Search (`lo`, `hi`, `mid` tests) | Comparisons | Place | Shifts | Array afterwards |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3 | (0, 1): mid 0, 4 > 3, `hi` 0 | 1 | 0 | 1 | 3 4 2 1 |
| 2 | 2 | 2 | (0, 2): mid 1, 4 > 2, `hi` 1; mid 0, 3 > 2, `hi` 0 | 2 | 0 | 2 | 2 3 4 1 |
| 3 | 3 | 1 | (0, 3): mid 1, 3 > 1, `hi` 1; mid 0, 2 > 1, `hi` 0 | 2 | 0 | 3 | 1 2 3 4 |

Totals: 5 comparisons and 6 shifts.

**Time complexity:** O(n log n) comparisons but still O(n²) shifts in the worst case, where n is `items.length`. The total time is O(n²) because of the shifts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays skip the loop. On sorted input each search still costs about `log2(next)` comparisons: for 8 sorted items it makes 13 comparisons where plain insertion sort makes only 7, so plain insertion sort wins on nearly sorted data.

**Additional test:** the reversed array of 8 items makes 17 comparisons (plain insertion sort makes 28) and 28 shifts (also asserted above).

### Solution 44: Minor Key First

```js
const assert = require('node:assert/strict');

function insertionSortByField(items, field) {
  for (let next = 1; next < items.length; next++) {
    const item = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1][field] > item[field]) { // strict: the pass is stable
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = item;
  }
}

function sortByLastThenFirst(people) {
  insertionSortByField(people, 'first'); // the less important key first
  insertionSortByField(people, 'last'); // the more important key second; stability keeps the first-name order
  return people;
}

assert.deepEqual(
  sortByLastThenFirst([{ first: 'Bob', last: 'Smith' }, { first: 'Ann', last: 'Smith' }, { first: 'Cy', last: 'Jones' }]),
  [{ first: 'Cy', last: 'Jones' }, { first: 'Ann', last: 'Smith' }, { first: 'Bob', last: 'Smith' }],
);
assert.deepEqual(sortByLastThenFirst([{ first: 'Zed', last: 'Lee' }]), [{ first: 'Zed', last: 'Lee' }]);
assert.deepEqual(sortByLastThenFirst([]), []);
const more = sortByLastThenFirst([
  { first: 'Zed', last: 'Lee' }, { first: 'Amy', last: 'Kim' }, { first: 'Bo', last: 'Lee' }, { first: 'Al', last: 'Kim' },
]);
assert.deepEqual(more.map((person) => person.first + ' ' + person.last), ['Al Kim', 'Amy Kim', 'Bo Lee', 'Zed Lee']); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Sorting by the first name puts people with the same last name into first-name order. The second pass, by last name, must be **stable**: it reorders people with different last names but never swaps two people with the same last name, so the first-name order survives inside each group. The order of the two calls is the whole trick: the least important key goes first. The strict `>` in the helper makes each pass stable.

**Dry run:** `sortByLastThenFirst` on Bob Smith, Ann Smith, Cy Jones.

| After | Order |
|---|---|
| start | Bob Smith, Ann Smith, Cy Jones |
| pass 1 (by first name) | Ann Smith, Bob Smith, Cy Jones |
| pass 2 (by last name) | Cy Jones, Ann Smith, Bob Smith |

In pass 2, Cy Jones jumps over both Smiths, but Ann and Bob are never compared as "greater", so they stay in order.

**Time complexity:** O(n²) worst case, where n is `people.length`, for each of the two passes (plus string comparison cost).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-person arrays are returned unchanged. People with identical first and last names keep their input order.

**Additional test:** four people give `Al Kim, Amy Kim, Bo Lee, Zed Lee` (also asserted above).

### Solution 45: Rabbits and Turtles

```js
const assert = require('node:assert/strict');

function passesNeeded(items) {
  if (items.length < 2) {
    return 0;
  }
  let mostBiggerOnLeft = 0;
  for (let right = 1; right < items.length; right++) {
    let biggerOnLeft = 0;
    for (let left = 0; left < right; left++) {
      if (items[left] > items[right]) {
        biggerOnLeft += 1;
      }
    }
    if (biggerOnLeft > mostBiggerOnLeft) {
      mostBiggerOnLeft = biggerOnLeft;
    }
  }
  return Math.min(mostBiggerOnLeft + 1, items.length - 1);
}

// A real early-exit bubble sort, used only to check the prediction.
function actualPasses(items) {
  let passes = 0;
  for (let pass = 0; pass < items.length - 1; pass++) {
    passes += 1;
    let swapped = false;
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return passes;
}

assert.equal(passesNeeded([5, 1, 4, 2, 8]), 3);
assert.equal(passesNeeded([2, 3, 4, 1]), 3);
assert.equal(passesNeeded([1, 2, 3, 4]), 1);
assert.equal(passesNeeded([7]), 0);
assert.equal(passesNeeded([]), 0);
const samples = [[3, 1, 2], [4, 3, 2, 1], [2, 2, 1, 1], [1, 3, 2, 5, 4, 6], [9, 8, 7, 1, 2, 3], [6, 1, 2, 3, 4, 5]];
for (const sample of samples) {
  assert.equal(passesNeeded(sample), actualPasses([...sample])); // additional test: prediction equals reality
}
console.log('Solution 45: all tests passed');
```

**Approach:** During one pass, an item that has a bigger item somewhere on its left is passed by exactly one running maximum, so it moves **one place left** and loses exactly one bigger item on its left. So an item with `c` bigger items to its left needs `c` passes that swap it, and the slowest item (`M = c` at most) decides how many passes swap anything. After those `M` passes, one more pass finds nothing to swap, unless the loop's limit of `length - 1` passes was reached first. That gives `min(M + 1, length - 1)`.

**Dry run:** `passesNeeded([5, 1, 4, 2, 8])`.

| Item (`right`) | Bigger items on its left | Count | `mostBiggerOnLeft` |
|---|---|---|---|
| 1 | 5 | 1 | 1 |
| 4 | 5 | 1 | 1 |
| 2 | 5, 4 | 2 | 2 |
| 8 | none | 0 | 2 |

`min(2 + 1, 5 - 1) = 3` passes.

**Time complexity:** O(n²), where n is `items.length`: two nested loops over pairs. Running the bubble sort costs the same, so the value of this function is the insight, not speed.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two items need no pass. A sorted array has `M = 0` and needs one checking pass. The cap `length - 1` matters when the smallest item is last (`[2, 3, 4, 1]`).

**Additional test:** six sample arrays, including duplicates, give the same answer as a real bubble sort (also asserted above).

### Solution 46: Swaps for the Other Direction

```js
const assert = require('node:assert/strict');

function swapsToDescending(items) {
  let count = 0;
  for (let left = 0; left < items.length; left++) {
    for (let right = left + 1; right < items.length; right++) {
      if (items[left] < items[right]) {
        count += 1; // a pair that is the wrong way round for descending order
      }
    }
  }
  return count;
}

// A real descending bubble sort that counts its swaps, used only to check the prediction.
function actualSwaps(items) {
  let swaps = 0;
  for (let pass = 0; pass < items.length - 1; pass++) {
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (items[index] < items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swaps += 1;
      }
    }
  }
  return swaps;
}

assert.equal(swapsToDescending([1, 2, 3]), 3);
assert.equal(swapsToDescending([3, 2, 1]), 0);
assert.equal(swapsToDescending([2, 1, 3]), 2);
assert.equal(swapsToDescending([5, 5]), 0);
assert.equal(swapsToDescending([]), 0);
for (const sample of [[4, 1, 3, 2], [2, 2, 1, 3, 3], [9, 7, 8, 1, 6, 5]]) {
  assert.equal(swapsToDescending(sample), actualSwaps([...sample])); // additional test: prediction equals reality
}
console.log('Solution 46: all tests passed');
```

**Approach:** Swapping two out-of-order neighbours fixes exactly one pair of items and disturbs no other pair, so the number of swaps equals the number of wrong-way pairs. For descending order a pair is wrong when the left item is strictly smaller, so the function counts those with two nested loops. Reversing an ascending array of `n` distinct items needs all `n(n-1)/2` pairs fixed, which is why `[1, 2, 3]` needs 3.

**Dry run:** `swapsToDescending([2, 1, 3])`.

| `left` | `right` | Pair | Smaller on the left? | `count` |
|---|---|---|---|---|
| 0 | 1 | 2, 1 | no | 0 |
| 0 | 2 | 2, 3 | yes | 1 |
| 1 | 2 | 1, 3 | yes | 2 |

A real descending bubble sort swaps 1 and 3 (giving `2 3 1`) and then 2 and 3 (giving `3 2 1`): also 2 swaps.

**Time complexity:** O(n²), where n is `items.length`: `n(n-1)/2` pair tests.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal items form no pair (`[5, 5]` gives 0). Empty and one-item arrays give 0. A descending array gives 0.

**Additional test:** three samples, including duplicates, match a real descending bubble sort (also asserted above).

### Solution 47: Median by Partial Selection

```js
const assert = require('node:assert/strict');

function medianBySelection(numbers) {
  const work = [...numbers];
  const count = work.length;
  const steps = Math.min(Math.floor(count / 2) + 1, count - 1);
  let comparisons = 0;
  for (let start = 0; start < steps; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < count; index++) {
      comparisons += 1;
      if (work[index] < work[smallestIndex]) {
        smallestIndex = index;
      }
    }
    const spare = work[start];
    work[start] = work[smallestIndex];
    work[smallestIndex] = spare;
  }
  let median;
  if (count % 2 === 1) {
    median = work[(count - 1) / 2];
  } else {
    median = (work[count / 2 - 1] + work[count / 2]) / 2;
  }
  return { median, comparisons };
}

assert.deepEqual(medianBySelection([7, 1, 5, 3, 9]), { median: 5, comparisons: 9 });
assert.deepEqual(medianBySelection([4, 1, 3, 2]), { median: 2.5, comparisons: 6 });
assert.deepEqual(medianBySelection([9, 2, 7, 4, 5, 6, 3, 8, 1]), { median: 5, comparisons: 30 });
assert.deepEqual(medianBySelection([10]), { median: 10, comparisons: 0 });
assert.deepEqual(medianBySelection([2, 8]), { median: 5, comparisons: 1 }); // additional test: two numbers
const original = [6, 1, 4, 2, 3, 5];
assert.deepEqual(medianBySelection(original), { median: 3.5, comparisons: 14 });
assert.deepEqual(original, [6, 1, 4, 2, 3, 5]);
console.log('Solution 47: all tests passed');
```

**Approach:** After step `s` the first `s` places are final. The median lives at place `(n - 1) / 2` for odd `n`, and at places `n / 2 - 1` and `n / 2` for even `n`, so `floor(n / 2) + 1` steps finish every place that is needed. The cap `n - 1` is the usual rule that the last item needs no step of its own. The remaining places are never sorted.

**Dry run:** `medianBySelection([7, 1, 5, 3, 9])`.

| Step | `start` | `smallestIndex` | Swap | `work` afterwards | Comparisons so far |
|---|---|---|---|---|---|
| 1 | 0 | 1 (value 1) | places 0 and 1 | 1 7 5 3 9 | 4 |
| 2 | 1 | 3 (value 3) | places 1 and 3 | 1 3 5 7 9 | 7 |
| 3 | 2 | 2 (value 5) | none | 1 3 5 7 9 | 9 |

`count` is odd, so the median is `work[2]`, which is 5.

**Time complexity:** O(n²), where n is `numbers.length`, but only about three quarters of the comparisons of a full selection sort (`30` against `36` for 9 numbers).

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** One number: no steps, median is that number. Two numbers: one step, then the average of both. The input is never changed.

**Additional test:** `[2, 8]` gives `{ median: 5, comparisons: 1 }` (also asserted above).

### Solution 48: Within k of Home

```js
const assert = require('node:assert/strict');

function isWithinK(items, k) {
  const order = []; // order[p] will be the original index of the item that belongs at sorted place p
  for (let index = 0; index < items.length; index++) {
    order.push(index);
  }
  for (let next = 1; next < order.length; next++) {
    const picked = order[next];
    let slot = next;
    while (slot > 0 && items[order[slot - 1]] > items[picked]) { // strict: equal items keep their order
      order[slot] = order[slot - 1];
      slot -= 1;
    }
    order[slot] = picked;
  }
  for (let place = 0; place < order.length; place++) {
    if (Math.abs(place - order[place]) > k) {
      return false;
    }
  }
  return true;
}

// Insertion sort's shift count, used only to show why nearly sorted input is cheap.
function insertionShifts(items) {
  const work = [...items];
  let shifts = 0;
  for (let next = 1; next < work.length; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0 && work[slot - 1] > value) {
      work[slot] = work[slot - 1];
      shifts += 1;
      slot -= 1;
    }
    work[slot] = value;
  }
  return shifts;
}

assert.equal(isWithinK([2, 1, 3, 4], 1), true);
assert.equal(isWithinK([3, 1, 2], 1), false);
assert.equal(isWithinK([3, 1, 2], 2), true);
assert.equal(isWithinK([5, 5, 5], 0), true);
assert.equal(isWithinK([], 0), true);
assert.equal(isWithinK([4, 3, 2, 1], 2), false); // additional test: the ends are 3 places from home
assert.equal(isWithinK([4, 3, 2, 1], 3), true);
const nearly = [2, 1, 4, 3, 6, 5];
assert.equal(isWithinK(nearly, 1), true);
assert.equal(insertionShifts(nearly) <= nearly.length * 1, true); // at most n * k shifts
console.log('Solution 48: all tests passed');
```

**Approach:** Sorting the list of indexes by the values they point to gives `order`, where `order[p]` is the original place of the item that belongs at sorted place `p`. The distance of that item from home is `|p - order[p]|`. The strict `>` keeps equal values in index order, so equal items count as already at home. When every distance is at most `k`, each insertion-sort item shifts at most `k` places, so the whole sort needs at most `n * k` shifts.

**Dry run:** `isWithinK([3, 1, 2], 1)`.

| Step | `next` | `picked` (value) | Shifted | `order` afterwards |
|---|---|---|---|---|
| start | | | | 0 1 2 |
| 1 | 1 | 1 (1) | index 0 (value 3) | 1 0 2 |
| 2 | 2 | 2 (2) | index 0 (value 3); index 1 (value 1) is not bigger | 1 2 0 |

Distances: place 0 holds index 1 (distance 1), place 1 holds index 2 (distance 1), place 2 holds index 0 (distance 2). The largest is 2, which is more than `k = 1`, so the answer is `false`.

**Time complexity:** O(n²) worst case, where n is `items.length`, for building `order`; the check is O(n).

**Space complexity:** O(n) for the `order` list.

**Edge cases:** An empty array is within any `k`. With `k = 0` the array must already be sorted. Equal values never count as far from home.

**Additional test:** `[4, 3, 2, 1]` fails for `k = 2` and passes for `k = 3` (also asserted above).

### Solution 49: Choose the Cheapest Sort

```js
const assert = require('node:assert/strict');

function bubbleWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let pass = 0; pass < work.length - 1; pass++) {
    let swapped = false;
    for (let index = 0; index < work.length - 1 - pass; index++) {
      comparisons += 1;
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
        moves += 1;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return { comparisons, moves };
}

function selectionWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let start = 0; start < work.length - 1; start++) {
    let smallest = start;
    for (let index = start + 1; index < work.length; index++) {
      comparisons += 1;
      if (work[index] < work[smallest]) {
        smallest = index;
      }
    }
    if (smallest !== start) {
      const spare = work[start];
      work[start] = work[smallest];
      work[smallest] = spare;
      moves += 1;
    }
  }
  return { comparisons, moves };
}

function insertionWork(items) {
  const work = [...items];
  let comparisons = 0;
  let moves = 0;
  for (let next = 1; next < work.length; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (work[slot - 1] <= value) {
        break;
      }
      work[slot] = work[slot - 1];
      moves += 1;
      slot -= 1;
    }
    work[slot] = value;
  }
  return { comparisons, moves };
}

function cheapestSort(items, moveWeight) {
  const bubble = bubbleWork(items);
  const selection = selectionWork(items);
  const insertion = insertionWork(items);
  const costs = {
    bubble: bubble.comparisons + moveWeight * bubble.moves,
    selection: selection.comparisons + moveWeight * selection.moves,
    insertion: insertion.comparisons + moveWeight * insertion.moves,
  };
  let winner = 'insertion'; // first in the tie order
  if (costs.selection < costs[winner]) {
    winner = 'selection';
  }
  if (costs.bubble < costs[winner]) {
    winner = 'bubble';
  }
  return { winner, costs };
}

assert.deepEqual(cheapestSort([5, 1, 4, 2, 8], 1), { winner: 'insertion', costs: { bubble: 13, selection: 12, insertion: 11 } });
assert.deepEqual(cheapestSort([5, 1, 4, 2, 8], 10), { winner: 'selection', costs: { bubble: 49, selection: 30, insertion: 47 } });
assert.deepEqual(cheapestSort([1, 2, 3, 4], 5), { winner: 'insertion', costs: { bubble: 3, selection: 6, insertion: 3 } });
assert.deepEqual(cheapestSort([], 3), { winner: 'insertion', costs: { bubble: 0, selection: 0, insertion: 0 } });
assert.deepEqual(cheapestSort([3, 2, 1], 1), { winner: 'selection', costs: { bubble: 6, selection: 4, insertion: 6 } }); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** Each sort is measured on its own copy, giving `{ comparisons, moves }`. The cost formula weighs a move more or less than a comparison, which is what decides between sorts: selection makes few moves but many comparisons, and insertion and bubble make moves equal to the inversions. Starting `winner` at `'insertion'` and replacing it only on a strictly smaller cost implements the tie order.

**Dry run:** `cheapestSort([5, 1, 4, 2, 8], 10)`.

| Sort | Comparisons | Moves | Cost: comparisons + 10 * moves |
|---|---|---|---|
| bubble | 9 | 4 | 49 |
| selection | 10 | 2 | 30 |
| insertion | 7 | 4 | 47 |

`winner` starts as `'insertion'` (47); selection's 30 is smaller, so it becomes the winner; bubble's 49 is not smaller than 30.

**Time complexity:** O(n²), where n is `items.length`, for the three measurements.

**Space complexity:** O(n) auxiliary for each copy.

**Edge cases:** An empty array costs 0 for every sort, so the tie order gives `'insertion'`. A `moveWeight` of 0 compares only the comparison counts.

**Additional test:** `[3, 2, 1]` with weight 1 gives costs 6, 4 and 6, so selection wins (also asserted above).

### Solution 50: Race Results Board

```js
const assert = require('node:assert/strict');

class RaceBoard {
  constructor() {
    this.entries = []; // { runner, seconds }, fastest first
  }

  record(runner, seconds) {
    for (let index = 0; index < this.entries.length; index++) {
      if (this.entries[index].runner === runner) {
        if (seconds >= this.entries[index].seconds) {
          return false; // not faster than the stored best
        }
        for (let place = index; place < this.entries.length - 1; place++) {
          this.entries[place] = this.entries[place + 1]; // close the gap
        }
        this.entries.pop();
        break;
      }
    }
    const entry = { runner, seconds };
    let slot = this.entries.length;
    this.entries.push(entry);
    while (slot > 0 && this.entries[slot - 1].seconds > seconds) {
      this.entries[slot] = this.entries[slot - 1];
      slot -= 1;
    }
    this.entries[slot] = entry;
    return true;
  }

  top(k) {
    const names = [];
    for (let index = 0; index < k && index < this.entries.length; index++) {
      names.push(this.entries[index].runner);
    }
    return names;
  }

  rankOf(runner) {
    for (let index = 0; index < this.entries.length; index++) {
      if (this.entries[index].runner === runner) {
        return index + 1;
      }
    }
    return -1;
  }

  size() {
    return this.entries.length;
  }
}

const board = new RaceBoard();
assert.equal(board.record('Ana', 12.5), true);
assert.equal(board.record('Ben', 11.9), true);
assert.equal(board.record('Cy', 12.5), true);
assert.deepEqual(board.top(3), ['Ben', 'Ana', 'Cy']);
assert.equal(board.record('Cy', 13), false);
assert.deepEqual(board.top(3), ['Ben', 'Ana', 'Cy']);
assert.equal(board.record('Cy', 11), true);
assert.deepEqual(board.top(3), ['Cy', 'Ben', 'Ana']);
assert.equal(board.rankOf('Ana'), 3);
assert.equal(board.rankOf('Zed'), -1);
assert.equal(board.size(), 3);
assert.deepEqual(board.top(10), ['Cy', 'Ben', 'Ana']); // additional test: k larger than the board
assert.equal(board.record('Ana', 11), true); // ties with Cy's 11, and goes after Cy
assert.deepEqual(board.top(2), ['Cy', 'Ana']);
assert.equal(board.record('Ana', 11), false); // the same time is not faster
console.log('Solution 50: all tests passed');
```

**Approach:** The board keeps its entries sorted by time at all times, so `top` and `rankOf` need no sorting. `record` has three cases. A faster time for a known runner first removes the old entry by shifting later entries left, then inserts like "Insert One Value": push, shift strictly slower entries right, write. The strict `>` puts a new entry after equal times, so earlier arrivals rank ahead. A time that is not faster returns `false` before anything changes.

**Dry run:** the first five calls.

| Call | What happens | Entries afterwards (runner time) |
|---|---|---|
| `record('Ana', 12.5)` | new runner, slot 0 | Ana 12.5 |
| `record('Ben', 11.9)` | new runner, Ana shifts right | Ben 11.9, Ana 12.5 |
| `record('Cy', 12.5)` | new runner, 12.5 is not greater than 12.5, so no shift | Ben 11.9, Ana 12.5, Cy 12.5 |
| `record('Cy', 13)` | known runner, 13 is not faster: `false` | unchanged |
| `record('Cy', 11)` | known runner, faster: old Cy removed, new Cy shifts to the front | Cy 11, Ben 11.9, Ana 12.5 |

**Time complexity:** `record` is O(n), where n is the number of runners: one search, one removal and one insertion. `top(k)` is O(k), `rankOf` is O(n) and `size` is O(1).

**Space complexity:** O(n) for the entries; O(1) auxiliary per call.

**Edge cases:** `top(k)` with `k` larger than the board returns everyone. An unknown runner has rank `-1`. A re-recorded equal time returns `false` and changes nothing.

**Additional test:** `top(10)` returns all three runners, and a second `record('Ana', 11)` after the first returns `false` (also asserted above).

