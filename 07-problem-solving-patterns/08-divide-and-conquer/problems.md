# Divide and Conquer: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Recursion and Backtracking](../07-recursion-and-backtracking/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write the three steps (divide, conquer, combine) with a correct base case and a split that always shrinks.
- Decide what the combine step must produce, including the **crossing** case that only exists across the split.
- Return more than one value from a piece (an object holding a sum, a prefix and a suffix) so that parents can combine pieces.
- Write the recurrence for a function and add up the work level by level.
- Apply the idea to fast powers, maximum subarray, counting pairs, selection, trees, grids, skylines and closest points.
- Tell "recurse into both halves" from "keep one half", and spot overlapping sub-problems where the pattern does not fit.

## The concept in brief

Divide and conquer cuts a problem into independent smaller problems of the same kind, solves each by calling the same function, and combines the answers. The skill is the combine step: assume both halves are already correct and ask what is still missing for the whole.

```text
solve(piece):
    if piece is tiny: return the known answer          # base case
    left, right = split(piece)                         # divide
    return combine(solve(left), solve(right))          # conquer, then combine
```

Cost is found level by level. `T(n) = 2T(n/2) + n` is O(n log n), `T(n) = 2T(n/2) + 1` is O(n), `T(n) = T(n/2) + 1` is O(log n).

## Syntax and important rules

1. Pass `low` and `high` (both included) instead of copying slices. The halves are `low..middle` and `middle + 1..high` with `middle = Math.floor((low + high) / 2)`.
2. Base case first. Both new ranges must be strictly smaller than the old one.
3. Say in a comment what a call returns for its piece. When one number is not enough, return an object such as `{ total, prefix, suffix, best }`.
4. Call a recursive function **once** per piece and store the result before using it twice.
5. Name the crossing work explicitly: what can involve items from both halves?
6. Do not change the caller's array unless the problem says so (work on a copy).
7. For complexity state the recurrence, the total time, and the stack depth (auxiliary space); `n` is the number of items unless said otherwise.
8. Tree problems use `class TreeNode { constructor(value, left = null, right = null) {...} }`, given in each starter code.

## Worked examples

### Worked Example 1: Count Positives by Halves

**Restate the task.** Count how many numbers in an array are greater than zero, using divide and conquer.

**Inputs and outputs.** Input `numbers` (array, possibly empty). Output: a whole number.

**By hand.** `[3, -1, 4, 0]` splits into `[3, -1]` and `[4, 0]`. The left has 1 positive, the right has 1, so the answer is 2.

**Pseudocode.**

```text
count(low, high):
    if low equals high: return 1 if numbers[low] > 0 else 0
    middle = floor((low + high) / 2)
    return count(low, middle) + count(middle + 1, high)
```

```js
function countPositives(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  function count(low, high) {
    if (low === high) {
      return numbers[low] > 0 ? 1 : 0;
    }
    const middle = Math.floor((low + high) / 2);
    return count(low, middle) + count(middle + 1, high);
  }
  return count(0, numbers.length - 1);
}

console.log(countPositives([3, -1, 4, 0]));
console.log(countPositives([]));
console.log(countPositives([-5]));
```

```output
2
0
0
```

Time `T(n) = 2T(n/2) + 1`, so O(n). Stack depth O(log n).

### Worked Example 2: Largest Sum of Two Neighbours

**Restate the task.** Return the largest value of `numbers[i] + numbers[i + 1]` over all neighbouring pairs, or `-Infinity` when the array has fewer than two items.

**By hand.** `[1, 5, 2, 9]`: the pairs sum to 6, 7, 11, so the answer is 11. Splitting into `[1, 5]` and `[2, 9]` gives 6 and 11, but the pair `5, 2` (sum 7) **crosses the split**. Combine must also try it.

**Pseudocode.**

```text
best(low, high):
    if low >= high: return -Infinity            # fewer than 2 items
    middle = floor((low + high) / 2)
    return max(best(low, middle), best(middle + 1, high), numbers[middle] + numbers[middle + 1])
```

```js
function largestNeighbourSum(numbers) {
  function best(low, high) {
    if (low >= high) {
      return -Infinity;
    }
    const middle = Math.floor((low + high) / 2);
    const crossing = numbers[middle] + numbers[middle + 1];
    return Math.max(best(low, middle), best(middle + 1, high), crossing);
  }
  return best(0, numbers.length - 1);
}

console.log(largestNeighbourSum([1, 5, 2, 9]));
console.log(largestNeighbourSum([4, -8]));
console.log(largestNeighbourSum([7]));
```

```output
11
-4
-Infinity
```

The crossing pair is the only new idea. Time O(n), stack depth O(log n).

## How to use this file

1. Read the statement twice and check the example.
2. Write the three steps in your own words first: what is the base case, how do I split, what must the combine step do?
3. Open hints one at a time. Hint 3 gives the idea, never the finished code.
4. Draw the tree of calls for a small input. Most bugs are visible there.
5. Write your code in a separate file and run it on the examples. Tick the practice status boxes.
6. Read the solution only afterwards, and compare the recurrence.

Difficulty bands: 1 to 20 Beginner (halves, recurrences, first crossing steps), 21 to 30 Basic (combined ideas, trees, grids), 31 to 40 Intermediate (counting across the split, selection, matrices), 41 to 50 Medium (skylines, closest points, constructions).

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Sum by Halves | Beginner | Split, base case and addition as the combine step |
| 2 | Count Evens in Both Halves | Beginner | Counting with an index range and a one-item base case |
| 3 | Smallest and Largest by Halves | Beginner | Returning an object from each piece |
| 4 | Count a Target by Halves | Beginner | Counting matches, empty input guard |
| 5 | Multiplications for a Power | Beginner | Counting the work of the squaring rule |
| 6 | Cut at the Middle | Beginner | Computing the middle and both halves for odd and even lengths |
| 7 | Word Counts by Halves | Beginner | Merging two frequency objects in the combine step |
| 8 | Product of a List by Halves | Beginner | Identity value for an empty list |
| 9 | Is It Sorted Across the Split | Beginner | Checking the pair that crosses the middle |
| 10 | Reverse Text by Swapping Halves | Beginner | Combining by reversing the order of the answers |
| 11 | Fix the Split That Never Shrinks | Beginner | Debugging a missing base case |
| 12 | Fix the Forgotten Right Half | Beginner | Debugging a combine step that ignores one answer |
| 13 | Cost of Each Level | Beginner | Work per level of the call tree |
| 14 | Total Work for Two Halves | Beginner | Adding up T(n) = 2T(n/2) + n |
| 15 | Total Work for One Half | Beginner | Adding up T(n) = T(n/2) + n |
| 16 | Power with a Negative Exponent | Beginner | Fast power with a reciprocal |
| 17 | Closest to Zero by Halves | Beginner | Combining by comparing absolute values with a tie rule |
| 18 | Count Rising Neighbours | Beginner | Counting pairs that cross the split |
| 19 | Best Sum Crossing the Middle | Beginner | The crossing step of maximum subarray |
| 20 | Longest Word by Halves | Beginner | Combine with a tie rule favouring the left |
| 21 | Common Prefix of Many Words | Basic | Combining two prefixes into one |
| 22 | Maximum Subarray Sum by Halves | Basic | Left, right and crossing cases |
| 23 | Majority Element by Halves | Basic | Testing candidates from both halves |
| 24 | Is the Grid One Color | Basic | Splitting a grid into four quadrants |
| 25 | Balanced Tree From Sorted Values | Basic | Middle value as the root of each subtree |
| 26 | Is Height Balanced | Basic | Returning height and a failure marker together |
| 27 | Longest Run of Ones by Halves | Basic | Summary with prefix, suffix and best |
| 28 | Tree Tilt | Basic | Subtree sums as the answer passed upward |
| 29 | Merge Two Trees by Adding | Basic | Dividing two trees at the same time |
| 30 | Count Univalue Subtrees | Basic | Returning a flag while counting in an outer variable |
| 31 | Count Out-of-Order Pairs | Intermediate | Counting inversions while merging |
| 32 | Cutoff for the Top k | Intermediate | Quickselect: keeping one side |
| 33 | Fibonacci by Matrix Squaring | Intermediate | Fast power on 2 by 2 matrices |
| 34 | Geometric Sum by Halving | Intermediate | Splitting a sum of powers in half |
| 35 | Maximum Subarray With Positions | Intermediate | Carrying indexes through the combine step |
| 36 | Best Stretch from Segment Summaries | Intermediate | Four-value summaries that combine in O(1) |
| 37 | Merge Many Sorted Lists by Pairing | Intermediate | Divide and conquer over the number of lists |
| 38 | Smallest Gap Without Sorting | Intermediate | Splitting by value and checking the border gap |
| 39 | Gray Code by Reflection | Intermediate | Building a sequence from a mirrored smaller one |
| 40 | Count Blocks After Compression | Intermediate | Quadrant splitting with merged uniform blocks |
| 41 | Largest Rectangle in a Histogram by Splitting | Medium | Splitting at the lowest bar |
| 42 | Merge Two Skylines | Medium | Sweeping two outlines and keeping the higher |
| 43 | Skyline of Buildings | Medium | Divide and conquer using the skyline merge |
| 44 | Different Ways to Add Parentheses | Medium | Splitting at every operator and combining all pairs |
| 45 | Beautiful Array | Medium | Constructing by odd and even halves |
| 46 | Closest Pair of Points | Medium | Divide by x and check a strip across the border |
| 47 | Find a Peak in a Grid | Medium | Discarding half the rows by the larger neighbour |
| 48 | Walks of Length k | Medium | Fast power on an adjacency matrix |
| 49 | Balanced Tree From a Sorted Chain | Medium | Finding the middle of a linked list to split it |
| 50 | Tile a Courtyard | Medium | Four quadrants with one forced cell |

## Problems

### Problem 01: Sum by Halves

- **Difficulty:** Beginner
- **Concepts:** split, base case, combine by addition
- **Problem description:** Write `sumByHalves(numbers)` that returns the total of all numbers by splitting the array into a left half and a right half, summing each half with the same function, and adding the two answers. Do not use a loop that adds items one by one.
- **Input:** `numbers`, an array of integers.
- **Output:** The total as a number (0 for an empty array).
- **Constraints:** `0 <= numbers.length <= 1000`. Pass index ranges instead of slices.
- **Example:**

  ```text
  Input:  sumByHalves([1, 2, 3, 4, 5])
  Output: 15
  Input:  sumByHalves([])
  Output: 0
  ```

- **Explanation:** `[1, 2, 3, 4, 5]` splits into `[1, 2]` (sum 3) and `[3, 4, 5]` (sum 12). 3 + 12 = 15. An empty array has no items, so its total is 0.
- **Hints:**
  - **Hint 1:** If someone told you the sum of each half, what would you do with the two numbers?
  - **Hint 2:** A piece with one item needs no splitting: its sum is that item. Handle the empty array before you start.
  - **Hint 3:** Helper `total(low, high)`: if `low === high` return `numbers[low]`; `middle = floor((low + high) / 2)`; return `total(low, middle) + total(middle + 1, high)`.
- **Starter code:**

  ```js
  function sumByHalves(numbers) {
    // TODO: guard the empty array, then split, solve both halves and add
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Count Evens in Both Halves

- **Difficulty:** Beginner
- **Concepts:** divide and conquer, counting, remainder operator
- **Problem description:** Write `countEvensByHalves(numbers)` that returns how many numbers are even. Split the range, count each half, and add. The base case is a single item, which counts 1 if even and 0 otherwise.
- **Input:** `numbers`, an array of integers (negative numbers allowed).
- **Output:** The count of even numbers.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countEvensByHalves([2, 3, 4, 6, 7])
  Output: 3
  Input:  countEvensByHalves([-4, 5])
  Output: 1
  ```

- **Explanation:** In `[2, 3, 4, 6, 7]` the even numbers are 2, 4 and 6. In `[-4, 5]` only `-4` is even, because `-4 % 2` is zero.
- **Hints:**
  - **Hint 1:** What does one item answer on its own?
  - **Hint 2:** The combine step is the same as for a sum: the counts of the two halves add up.
  - **Hint 3:** `count(low, high)`: if `low === high` return 1 when `numbers[low] % 2 === 0`, else 0; otherwise add the counts of `low..middle` and `middle + 1..high`.
- **Starter code:**

  ```js
  function countEvensByHalves(numbers) {
    // TODO: empty array gives 0; otherwise split and add the two counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Smallest and Largest by Halves

- **Difficulty:** Beginner
- **Concepts:** returning an object from a piece, combine by comparing
- **Problem description:** Write `minMaxByHalves(numbers)` that returns the smallest and largest values in one pass of divide and conquer. Each piece returns an object `{ min, max }`, and the parent combines the two objects: the smaller of the two `min`s and the larger of the two `max`es.
- **Input:** `numbers`, a non-empty array of integers.
- **Output:** An object `{ min, max }`.
- **Constraints:** `1 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  minMaxByHalves([4, 9, 2, 7])
  Output: { min: 2, max: 9 }
  Input:  minMaxByHalves([5])
  Output: { min: 5, max: 5 }
  ```

- **Explanation:** The halves `[4, 9]` and `[2, 7]` answer `{ min: 4, max: 9 }` and `{ min: 2, max: 7 }`. Combining gives min 2 and max 9. One item is both the smallest and the largest.
- **Hints:**
  - **Hint 1:** One number is not enough information to return from a piece. What two facts does the parent need?
  - **Hint 2:** For a single item return an object whose `min` and `max` are the same item.
  - **Hint 3:** `combine(a, b)` returns `{ min: smaller of a.min and b.min, max: larger of a.max and b.max }`.
- **Starter code:**

  ```js
  function minMaxByHalves(numbers) {
    // TODO: each piece returns { min, max }; combine the two objects
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count a Target by Halves

- **Difficulty:** Beginner
- **Concepts:** comparison in the base case, counting by halves
- **Problem description:** Write `countTargetByHalves(items, target)` that returns how many items are strictly equal (`===`) to `target`. Split the range in two, count in each half and add.
- **Input:** `items`, an array of numbers or strings; `target`, a value.
- **Output:** The number of items equal to `target`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countTargetByHalves(['a', 'b', 'a'], 'a')
  Output: 2
  Input:  countTargetByHalves([], 'z')
  Output: 0
  ```

- **Explanation:** The letter `'a'` appears at positions 0 and 2. An empty array contains nothing.
- **Hints:**
  - **Hint 1:** This is the evens-counting idea with a different yes/no test.
  - **Hint 2:** Test a single item with `===`, so `'5'` and `5` are different.
  - **Hint 3:** Helper `count(low, high)` returns 1 or 0 for one item and `count(low, middle) + count(middle + 1, high)` otherwise.
- **Starter code:**

  ```js
  function countTargetByHalves(items, target) {
    // TODO: guard the empty array, then split, count and add
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Multiplications for a Power

- **Difficulty:** Beginner
- **Concepts:** fast exponentiation, counting work
- **Problem description:** Fast power computes `b^e` like this: for `e = 0` or `e = 1` no multiplication is needed; otherwise compute `half = b^(floor(e / 2))` once, square it (1 multiplication), and when `e` is odd multiply once more by `b` (1 more). Write `multiplicationsForPower(exponent)` that returns how many multiplications this rule uses. You do not need `b`.
- **Input:** `exponent`, an integer.
- **Output:** The number of multiplications.
- **Constraints:** `0 <= exponent <= 1000000000`.
- **Example:**

  ```text
  Input:  multiplicationsForPower(8)
  Output: 3
  Input:  multiplicationsForPower(5)
  Output: 3
  ```

- **Explanation:** For 8: `b^1` needs 0, `b^2` needs 1, `b^4` needs 2, `b^8` needs 3. For 5: `b^2` needs 1, then squaring (1) and one extra multiply for the odd exponent (1) gives 3.
- **Hints:**
  - **Hint 1:** The count for `e` is built from the count for `floor(e / 2)`.
  - **Hint 2:** The base cases are 0 and 1, both with count 0.
  - **Hint 3:** `count(e) = count(floor(e / 2)) + 1 + (e is odd ? 1 : 0)`.
- **Starter code:**

  ```js
  function multiplicationsForPower(exponent) {
    // TODO: base cases 0 and 1, then count(half) + 1 plus 1 more if odd
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Cut at the Middle

- **Difficulty:** Beginner
- **Concepts:** computing the middle, odd and even lengths, empty halves
- **Problem description:** Write `cutAtMiddle(items)` that returns `[left, right]`, two new arrays. `left` holds the first `floor(length / 2)` items and `right` holds the rest, so for odd lengths the right half is larger. Notice what happens for length 1: this is why recursive functions need a base case at length 1, not just at 0.
- **Input:** `items`, an array.
- **Output:** An array of two arrays.
- **Constraints:** `0 <= items.length <= 1000`. Use `slice` here (this is a one-off cut, not a recursion).
- **Example:**

  ```text
  Input:  cutAtMiddle([1, 2, 3, 4, 5])
  Output: [[1, 2], [3, 4, 5]]
  Input:  cutAtMiddle([9])
  Output: [[], [9]]
  ```

- **Explanation:** Five items: `floor(5 / 2) = 2` go left, the other 3 go right. One item: `floor(1 / 2) = 0` go left, so the left half is empty, and the right half is the same as the input (a split that never shrinks).
- **Hints:**
  - **Hint 1:** Compute how many items go left first.
  - **Hint 2:** `items.slice(0, size)` copies the first `size` items; `items.slice(size)` copies the rest.
  - **Hint 3:** `size = Math.floor(items.length / 2)`; return the two slices in an array.
- **Starter code:**

  ```js
  function cutAtMiddle(items) {
    // TODO: size of the left half, then return [left, right]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Word Counts by Halves

- **Difficulty:** Beginner
- **Concepts:** frequency object, merging two answers
- **Problem description:** Write `wordCountsByHalves(words)` that returns an object mapping each word to how many times it appears. Split the array, get a count object for each half, and combine by adding the counts of the same word.
- **Input:** `words`, an array of lowercase words with at most 3 letters.
- **Output:** An object such as `{ cat: 2 }`.
- **Constraints:** `0 <= words.length <= 1000`. Do not change the input array.
- **Example:**

  ```text
  Input:  wordCountsByHalves(['a', 'b', 'a'])
  Output: { a: 2, b: 1 }
  Input:  wordCountsByHalves([])
  Output: {}
  ```

- **Explanation:** Splitting `['a', 'b', 'a']` after index 0 gives `['a']` and `['b', 'a']`, with answers `{ a: 1 }` and `{ b: 1, a: 1 }`. Merging adds the two `a` counts to 2 and keeps `b` as 1.
- **Hints:**
  - **Hint 1:** A single word returns an object with one key set to 1.
  - **Hint 2:** The combine step starts from a copy of the left object and walks the keys of the right object.
  - **Hint 3:** For each `word` in `right`: `result[word] = (result[word] === undefined ? 0 : result[word]) + right[word]`.
- **Starter code:**

  ```js
  function wordCountsByHalves(words) {
    // TODO: one word -> { word: 1 }; otherwise merge the two halves' objects
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Product of a List by Halves

- **Difficulty:** Beginner
- **Concepts:** identity value of the combine step, empty input
- **Problem description:** Write `productByHalves(numbers)` that multiplies all numbers using halves. Think about what the product of **no numbers** must be, so that combining with an empty piece never changes the answer.
- **Input:** `numbers`, an array of whole numbers that are 0 or more.
- **Output:** The product. An empty array returns the identity value of multiplication.
- **Constraints:** `0 <= numbers.length <= 15`, each value at most 10.
- **Example:**

  ```text
  Input:  productByHalves([2, 3, 4])
  Output: 24
  Input:  productByHalves([])
  Output: 1
  ```

- **Explanation:** `[2]` and `[3, 4]` give 2 and 12, and 2 × 12 = 24. Empty gives 1 because multiplying any answer by 1 leaves it unchanged (for a sum the identity is 0).
- **Hints:**
  - **Hint 1:** What number can you multiply with without changing anything?
  - **Hint 2:** A zero anywhere makes the whole product 0, and the combine step handles that automatically.
  - **Hint 3:** Empty returns 1; one item returns itself; otherwise multiply the answers of the two halves.
- **Starter code:**

  ```js
  function productByHalves(numbers) {
    // TODO: empty -> 1, one item -> itself, else multiply the two halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Is It Sorted Across the Split

- **Difficulty:** Beginner
- **Concepts:** crossing check, combining booleans
- **Problem description:** Write `isSortedByHalves(numbers)` that returns `true` when the numbers never decrease from left to right (equal neighbours are allowed). Split the range. The array is sorted when the left half is sorted, the right half is sorted, **and** the last item of the left half is not larger than the first item of the right half.
- **Input:** `numbers`, an array of integers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 1000`. Empty and one-item arrays are sorted.
- **Example:**

  ```text
  Input:  isSortedByHalves([1, 2, 2, 5])
  Output: true
  Input:  isSortedByHalves([1, 3, 2, 4])
  Output: false
  ```

- **Explanation:** In `[1, 3, 2, 4]` both halves `[1, 3]` and `[2, 4]` are sorted, but `3 > 2` at the border. Only the crossing check finds the problem.
- **Hints:**
  - **Hint 1:** Does knowing that both halves are sorted prove that the whole is sorted?
  - **Hint 2:** Only one pair of neighbours is not inside either half. Which one?
  - **Hint 3:** `return leftOk && rightOk && numbers[middle] <= numbers[middle + 1]`, with a base case of `low >= high` returning `true`.
- **Starter code:**

  ```js
  function isSortedByHalves(numbers) {
    // TODO: both halves sorted AND the border pair in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Reverse Text by Swapping Halves

- **Difficulty:** Beginner
- **Concepts:** combine that changes the order of answers
- **Problem description:** Write `reverseTextByHalves(text)` that reverses a string by splitting it in two, reversing each half with the same function, and joining the reversed **right** half before the reversed **left** half. Do not use `split`, `reverse` or loops.
- **Input:** `text`, a string.
- **Output:** The reversed string.
- **Constraints:** `0 <= text.length <= 1000`. Using `slice` for the halves is fine here.
- **Example:**

  ```text
  Input:  reverseTextByHalves('abcd')
  Output: 'dcba'
  Input:  reverseTextByHalves('a')
  Output: 'a'
  ```

- **Explanation:** `'ab'` reverses to `'ba'` and `'cd'` to `'dc'`. Putting the right answer first gives `'dcba'`.
- **Hints:**
  - **Hint 1:** What must the last letter become? The first?
  - **Hint 2:** Strings of length 0 and 1 are their own reverse. They are the base cases.
  - **Hint 3:** `middle = floor(length / 2)`; return `reverse(text.slice(middle)) + reverse(text.slice(0, middle))`.
- **Starter code:**

  ```js
  function reverseTextByHalves(text) {
    // TODO: base case for length 0 or 1; else right answer then left answer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Split That Never Shrinks

- **Difficulty:** Beginner
- **Concepts:** debugging, base case for one item
- **Problem description:** The function below should return the sum of `numbers[low..high]` (both ends included) by halves, but it crashes with `RangeError: Maximum call stack size exceeded` on any range of one item. Fix it as `rangeSum(numbers, low, high)`. Explain to yourself why a range of one item never gets smaller.
- **Input:** `numbers` (array of integers), `low` and `high` (indexes, `low <= high`).
- **Output:** The sum of the items from `low` to `high`.
- **Constraints:** `0 <= low <= high < numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  rangeSum([1, 2, 3], 0, 2)
  Output: 6
  Input:  rangeSum([4, 6], 1, 1)
  Output: 6
  ```

- **Explanation:** `[1, 2, 3]` sums to 6. A range of one item (index 1 of `[4, 6]`) is just `6`. In the buggy code, `low === high` makes `middle === low`, so the first call receives `low..low` again, the same range it was given.
- **Hints:**
  - **Hint 1:** Trace the buggy code on `rangeSum([4, 6], 1, 1)` and write the arguments of each call.
  - **Hint 2:** The split only shrinks a range that has at least two items.
  - **Hint 3:** Before computing `middle`, add: if `low === high`, return `numbers[low]`.
- **Starter code:**

  ```js
  function rangeSum(numbers, low, high) {
    // TODO: this version never stops on one item. Add the missing base case.
    const middle = Math.floor((low + high) / 2);
    return rangeSum(numbers, low, middle) + rangeSum(numbers, middle + 1, high);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Forgotten Right Half

- **Difficulty:** Beginner
- **Concepts:** debugging, the combine step uses both answers
- **Problem description:** This function should return the tallest height in `heights[low..high]` but returns wrong answers: it computes both halves and then returns only the left answer. Fix it as `tallestOf(heights, low, high)`.
- **Input:** `heights` (array of positive integers), `low` and `high` (indexes).
- **Output:** The largest height in the range.
- **Constraints:** `0 <= low <= high < heights.length <= 1000`.
- **Example:**

  ```text
  Input:  tallestOf([3, 9, 4], 0, 2)
  Output: 9
  Input:  tallestOf([5, 1, 1, 8], 0, 3)
  Output: 8
  ```

- **Explanation:** In `[5, 1, 1, 8]` the left half `[5, 1]` has tallest 5 and the right half has tallest 8. The whole needs the larger of the two. Returning only the left answer gives 5, which is wrong.
- **Hints:**
  - **Hint 1:** Trace the buggy code on `[3, 9, 4]` and see which answer is thrown away.
  - **Hint 2:** The parent must look at both child answers.
  - **Hint 3:** Return the larger of `leftBest` and `rightBest`.
- **Starter code:**

  ```js
  function tallestOf(heights, low, high) {
    if (low === high) {
      return heights[low];
    }
    const middle = Math.floor((low + high) / 2);
    const leftBest = tallestOf(heights, low, middle);
    const rightBest = tallestOf(heights, middle + 1, high);
    // TODO: this returns only the left answer. Combine both.
    return leftBest;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Cost of Each Level

- **Difficulty:** Beginner
- **Concepts:** recurrence `T(n) = 2T(n/2) + n`, work per level
- **Problem description:** A function splits `n` items in half, solves both halves, then spends work equal to the size of the piece on the combine step. Pieces of size 1 cost nothing. Write `costPerLevel(n)` that returns an array with the **total** combine cost of each level of the call tree, from the top level down. Every call at a level costs the size of its piece.
- **Input:** `n`, a power of two (1, 2, 4, 8, ...).
- **Output:** An array of costs, one per level that has a combine step.
- **Constraints:** `1 <= n <= 1048576`.
- **Example:**

  ```text
  Input:  costPerLevel(8)
  Output: [8, 8, 8]
  Input:  costPerLevel(1)
  Output: []
  ```

- **Explanation:** For 8: level 0 has 1 piece of size 8 (cost 8), level 1 has 2 pieces of size 4 (cost 8), level 2 has 4 pieces of size 2 (cost 8). The pieces of size 1 are base cases and cost nothing. For 1 there is nothing to combine.
- **Hints:**
  - **Hint 1:** At each level the number of pieces doubles while their size halves.
  - **Hint 2:** Level cost is `pieces * size`.
  - **Hint 3:** Start with `pieces = 1`, `size = n`. While `size > 1`: record `pieces * size`, then double `pieces` and halve `size`.
- **Starter code:**

  ```js
  function costPerLevel(n) {
    // TODO: record pieces * size for each level until size is 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Total Work for Two Halves

- **Difficulty:** Beginner
- **Concepts:** solving `T(n) = 2T(n/2) + n` by recursion
- **Problem description:** Write `workTwoHalves(n)` that returns `T(n)` for `T(1) = 0` and `T(n) = 2 * T(n / 2) + n`. Compute it with a recursive function that mirrors the formula, then notice the pattern (it equals `n` times the number of levels).
- **Input:** `n`, a power of two.
- **Output:** The total work.
- **Constraints:** `1 <= n <= 1048576`.
- **Example:**

  ```text
  Input:  workTwoHalves(8)
  Output: 24
  Input:  workTwoHalves(1)
  Output: 0
  ```

- **Explanation:** `T(2) = 2 * 0 + 2 = 2`, `T(4) = 2 * 2 + 4 = 8`, `T(8) = 2 * 8 + 8 = 24`, which is `8 * 3` (three levels).
- **Hints:**
  - **Hint 1:** The function is the formula written as code.
  - **Hint 2:** One call on `n / 2` is enough because both halves cost the same.
  - **Hint 3:** If `n === 1` return 0; otherwise return `2 * workTwoHalves(n / 2) + n`.
- **Starter code:**

  ```js
  function workTwoHalves(n) {
    // TODO: base case for 1, then 2 * T(n / 2) + n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Total Work for One Half

- **Difficulty:** Beginner
- **Concepts:** `T(n) = T(n/2) + n`, geometric shrinking
- **Problem description:** An algorithm keeps only one half (rounding down) and spends work `n` on each pass, like quickselect with a perfect pivot. Write `workOneHalf(n)` returning `T(n)` with `T(1) = 0` and `T(n) = T(floor(n / 2)) + n`. Compare the result with `2n` to see why this is O(n), not O(n log n).
- **Input:** `n`, a whole number of at least 1.
- **Output:** The total work.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  workOneHalf(8)
  Output: 14
  Input:  workOneHalf(10)
  Output: 17
  ```

- **Explanation:** For 8: 8 + 4 + 2 = 14. For 10: 10 + 5 + 2 = 17, since `floor(5 / 2) = 2` and `floor(2 / 2) = 1` stops the chain with 0.
- **Hints:**
  - **Hint 1:** Each pass adds the current size and then halves it.
  - **Hint 2:** Stop at 1, which costs nothing.
  - **Hint 3:** Return 0 for `n === 1`; otherwise `n + workOneHalf(Math.floor(n / 2))`.
- **Starter code:**

  ```js
  function workOneHalf(n) {
    // TODO: base case 1, then n + T(floor(n / 2))
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Power with a Negative Exponent

- **Difficulty:** Beginner
- **Concepts:** fast exponentiation, reciprocal for negative exponents
- **Problem description:** Write `powerSigned(base, exponent)` using the squaring idea: compute the power of the half exponent once, square it, and multiply by `base` when the exponent is odd. For a negative exponent, return `1` divided by the power for the positive exponent.
- **Input:** `base` (a non-zero number), `exponent` (an integer, possibly negative).
- **Output:** `base` raised to `exponent`.
- **Constraints:** `-1000 <= exponent <= 1000`. Do not use `**` or `Math.pow`.
- **Example:**

  ```text
  Input:  powerSigned(2, 10)
  Output: 1024
  Input:  powerSigned(2, -3)
  Output: 0.125
  ```

- **Explanation:** `2^-3 = 1 / 2^3 = 1 / 8 = 0.125`. A zero exponent gives 1.
- **Hints:**
  - **Hint 1:** Handle the sign once, then work with a non-negative exponent.
  - **Hint 2:** Store `half = power(base, floor(exponent / 2))` in a variable so it is computed once.
  - **Hint 3:** `positive(e)`: if `e === 0` return 1; `half = positive(floor(e / 2))`; return `half * half` for even `e` and `half * half * base` for odd. Final answer: `exponent < 0 ? 1 / positive(-exponent) : positive(exponent)`.
- **Starter code:**

  ```js
  function powerSigned(base, exponent) {
    // TODO: positive-exponent helper by squaring, then handle negatives
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Closest to Zero by Halves

- **Difficulty:** Beginner
- **Concepts:** combine with a tie rule
- **Problem description:** Write `closestToZeroByHalves(numbers)` that returns the number with the smallest absolute value. If a positive and a negative number tie (for example `-3` and `3`), return the positive one. Solve each half, then combine the two winners.
- **Input:** `numbers`, a non-empty array of integers.
- **Output:** The number closest to zero.
- **Constraints:** `1 <= numbers.length <= 1000`. Use `Math.abs` for absolute values.
- **Example:**

  ```text
  Input:  closestToZeroByHalves([4, -2, 7, -1, 3])
  Output: -1
  Input:  closestToZeroByHalves([-3, 3])
  Output: 3
  ```

- **Explanation:** `-1` has absolute value 1, the smallest. For `-3` and `3` the distances tie, so the positive value wins.
- **Hints:**
  - **Hint 1:** The answer of each half is one number. Which of two numbers wins?
  - **Hint 2:** Compare `Math.abs(a)` with `Math.abs(b)`.
  - **Hint 3:** If the absolute values are equal return `Math.max(a, b)`; otherwise return the one with the smaller absolute value.
- **Starter code:**

  ```js
  function closestToZeroByHalves(numbers) {
    // TODO: pick the winner of each half, then combine with the tie rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Count Rising Neighbours

- **Difficulty:** Beginner
- **Concepts:** pairs that cross the split
- **Problem description:** Write `countRisingByHalves(numbers)` that returns how many positions `i` have `numbers[i] < numbers[i + 1]` (a rise to the next item). Use halves: count in the left half, in the right half, and add one more if the pair across the border rises.
- **Input:** `numbers`, an array of integers.
- **Output:** The number of rising neighbour pairs.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countRisingByHalves([1, 3, 2, 4])
  Output: 2
  Input:  countRisingByHalves([5, 4, 3])
  Output: 0
  ```

- **Explanation:** In `[1, 3, 2, 4]` the pairs are `1 < 3` (rise), `3 < 2` (no), `2 < 4` (rise). The middle pair `3, 2` is inside neither half.
- **Hints:**
  - **Hint 1:** Which pair of neighbours belongs to neither half?
  - **Hint 2:** A range with fewer than two items has no pairs.
  - **Hint 3:** `count(low, middle) + count(middle + 1, high) + (numbers[middle] < numbers[middle + 1] ? 1 : 0)`.
- **Starter code:**

  ```js
  function countRisingByHalves(numbers) {
    // TODO: left count + right count + the border pair
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Best Sum Crossing the Middle

- **Difficulty:** Beginner
- **Concepts:** crossing step of maximum subarray
- **Problem description:** Write `bestSumCrossing(numbers, low, middle, high)` that returns the largest sum of a stretch of neighbouring items that contains **both** `numbers[middle]` and `numbers[middle + 1]`, using only items from `low` to `high`. Walk left from `middle` keeping the best running total, walk right from `middle + 1` doing the same, and add the two bests.
- **Input:** `numbers` (integers), `low <= middle < high` (indexes).
- **Output:** The best crossing sum.
- **Constraints:** `0 <= low <= middle < high < numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  bestSumCrossing([-2, 1, -3, 4, -1, 2, 1, -5, 4], 0, 4, 8)
  Output: 6
  Input:  bestSumCrossing([2, -5, 3], 0, 1, 2)
  Output: 0
  ```

- **Explanation:** In the first example the best crossing stretch is `4, -1, 2, 1` (sum 6). In the second, the stretch must contain `-5` and `3`; extending left to include `2` gives `2 - 5 + 3 = 0`, better than `-2`.
- **Hints:**
  - **Hint 1:** The left part of the stretch must **end** at `middle`; the right part must **start** at `middle + 1`.
  - **Hint 2:** Walking away from the middle and remembering the best running total gives the best left part and the best right part separately.
  - **Hint 3:** Start the best values at `-Infinity` so negative sums are allowed; the answer is `bestLeft + bestRight`.
- **Starter code:**

  ```js
  function bestSumCrossing(numbers, low, middle, high) {
    // TODO: best running total walking left, best walking right, then add
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Longest Word by Halves

- **Difficulty:** Beginner
- **Concepts:** combine with a tie rule favouring the left
- **Problem description:** Write `longestWordByHalves(words)` that returns the longest word. When two words have the same length, the one that comes **earlier** in the array must win. Find the longest word in each half and combine them.
- **Input:** `words`, a non-empty array of strings.
- **Output:** The longest word (the leftmost on ties).
- **Constraints:** `1 <= words.length <= 1000`.
- **Example:**

  ```text
  Input:  longestWordByHalves(['pear', 'fig', 'banana', 'apple'])
  Output: 'banana'
  Input:  longestWordByHalves(['ab', 'cd'])
  Output: 'ab'
  ```

- **Explanation:** `'banana'` has 6 letters. `'ab'` and `'cd'` tie, so the earlier one wins.
- **Hints:**
  - **Hint 1:** In the parent, which half's answer is earlier in the array?
  - **Hint 2:** Only replace the left answer when the right one is strictly longer.
  - **Hint 3:** Return `rightBest.length > leftBest.length ? rightBest : leftBest`.
- **Starter code:**

  ```js
  function longestWordByHalves(words) {
    // TODO: longest of each half, then keep the left unless the right is strictly longer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Common Prefix of Many Words

- **Difficulty:** Basic
- **Concepts:** combining two answers into one, prefixes
- **Problem description:** Write `commonPrefixByHalves(words)` that returns the longest prefix shared by **all** words. Split the array of words, find the common prefix of each half, and combine the two prefixes by keeping the letters they share from the start.
- **Input:** `words`, an array of lowercase strings.
- **Output:** The longest common prefix (`''` if none, or if the array is empty).
- **Constraints:** `0 <= words.length <= 200`, each word has at most 50 letters.
- **Example:**

  ```text
  Input:  commonPrefixByHalves(['flower', 'flow', 'flight'])
  Output: 'fl'
  Input:  commonPrefixByHalves(['dog', 'car'])
  Output: ''
  ```

- **Explanation:** The halves give `'flow'` (from `flower`, `flow`) and `'flight'`; they share `'fl'`. `'dog'` and `'car'` share nothing. One word is its own prefix.
- **Hints:**
  - **Hint 1:** What is the common prefix of just two words?
  - **Hint 2:** The prefix of the whole is the common prefix of the two halves' prefixes.
  - **Hint 3:** `combine(a, b)`: advance `i` while `i < a.length`, `i < b.length` and `a[i] === b[i]`; return `a.slice(0, i)`.
- **Starter code:**

  ```js
  function commonPrefixByHalves(words) {
    // TODO: empty -> ''; one word -> itself; else combine the halves' prefixes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Maximum Subarray Sum by Halves

- **Difficulty:** Basic
- **Concepts:** left, right and crossing cases
- **Problem description:** Write `maxSubarrayByHalves(numbers)` that returns the largest sum of a non-empty stretch of neighbouring items. The best stretch lies entirely in the left half, entirely in the right half, or crosses the middle. Use recursion for the first two and a pass in each direction from the middle for the third.
- **Input:** `numbers`, a non-empty array of integers (negative allowed).
- **Output:** The best stretch sum.
- **Constraints:** `1 <= numbers.length <= 1000`. A stretch must contain at least one item.
- **Example:**

  ```text
  Input:  maxSubarrayByHalves([-2, 1, -3, 4, -1, 2, 1, -5, 4])
  Output: 6
  Input:  maxSubarrayByHalves([-3, -1, -2])
  Output: -1
  ```

- **Explanation:** The stretch `4, -1, 2, 1` sums to 6. With only negative numbers the best stretch is the single largest item, `-1`.
- **Hints:**
  - **Hint 1:** Which of the three cases would you miss if you only recursed?
  - **Hint 2:** A crossing stretch is the best part ending at `middle` plus the best part starting at `middle + 1`.
  - **Hint 3:** Return `max(leftBest, rightBest, crossingSum)` where the crossing sum comes from two loops starting at `-Infinity` and growing away from the middle.
- **Starter code:**

  ```js
  function maxSubarrayByHalves(numbers) {
    // TODO: helper(low, high) with base case, two recursive calls and the crossing sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Majority Element by Halves

- **Difficulty:** Basic
- **Concepts:** candidates from both halves, verification by counting
- **Problem description:** An element is the **majority** if it appears more than half the time. Write `majorityByHalves(numbers)` that returns the majority element or `null` if there is none. If a value is the majority of a whole range, it must be the majority of at least one half, so each half proposes a candidate. When the two candidates differ, count each one over the whole range and keep the one that wins.
- **Input:** `numbers`, an array of integers.
- **Output:** The majority element, or `null`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  majorityByHalves([2, 2, 1, 1, 2, 2, 3])
  Output: 2
  Input:  majorityByHalves([1, 2, 3])
  Output: null
  ```

- **Explanation:** `2` appears 4 times out of 7, more than 3.5. In `[1, 2, 3]` no value appears twice.
- **Hints:**
  - **Hint 1:** If neither half has a majority, can the whole have one?
  - **Hint 2:** Candidates need checking over the whole range, not just their own half.
  - **Hint 3:** If both halves return the same value, check it; otherwise count both over `low..high` and return the one whose count is above `(high - low + 1) / 2`, else `null`. A single item is its own majority.
- **Starter code:**

  ```js
  function majorityByHalves(numbers) {
    // TODO: each piece returns a majority value or null; verify candidates by counting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Is the Grid One Color

- **Difficulty:** Basic
- **Concepts:** splitting a 2D grid into quadrants
- **Problem description:** Write `isGridOneColor(grid)` that returns `true` when every cell holds the same value. Use divide and conquer: split the rows in half and the columns in half, giving up to four quadrants (a single row or column is not split in that direction). The grid is one color when every quadrant is one color **and** the colors agree.
- **Input:** `grid`, a non-empty rectangular array of arrays of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= rows, columns <= 64`. Do not compare every cell in a double loop.
- **Example:**

  ```text
  Input:  isGridOneColor([[1, 1], [1, 1]])
  Output: true
  Input:  isGridOneColor([[1, 1], [1, 0]])
  Output: false
  ```

- **Explanation:** In the second grid the bottom-right quadrant is `0`, a different color from the other three.
- **Hints:**
  - **Hint 1:** A piece with one cell has the color of that cell.
  - **Hint 2:** Let each piece return its color, or `null` when it is mixed.
  - **Hint 3:** Row ranges are `top..rowMiddle` and `rowMiddle + 1..bottom` (only one range when `top === bottom`); same for columns. Return the shared color when all pieces return the same non-null color, else `null`.
- **Starter code:**

  ```js
  function isGridOneColor(grid) {
    // TODO: color(top, bottom, left, right) returns a color or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Balanced Tree From Sorted Values

- **Difficulty:** Basic
- **Concepts:** middle value as root, building trees by halves
- **Problem description:** Write `sortedToBalancedTree(sortedValues)` that builds a binary search tree from values sorted in ascending order. The root is the **lower middle** value (index `floor((low + high) / 2)`), the left subtree is built from the values before it, and the right subtree from the values after it. This keeps the tree as short as possible. Return the root, or `null` for no values.
- **Input:** `sortedValues`, an ascending array of distinct integers.
- **Output:** The root `TreeNode` (fields `value`, `left`, `right`).
- **Constraints:** `0 <= sortedValues.length <= 1000`.
- **Example:**

  ```text
  Input:  sortedToBalancedTree([1, 2, 3, 4, 5, 6, 7]), preorder of the result
  Output: [4, 2, 1, 3, 6, 5, 7]
  Input:  sortedToBalancedTree([1, 2, 3, 4]), preorder of the result
  Output: [2, 1, 3, 4]
  ```

- **Explanation:** Seven values: root 4, left built from `1..3` (root 2), right from `5..7` (root 6). Four values: lower middle is index 1, so the root is 2, with `1` on the left and `3, 4` on the right (root 3, right child 4).
- **Hints:**
  - **Hint 1:** Which value should be the root so both sides have nearly equal size?
  - **Hint 2:** The empty range returns `null`, which is the base case.
  - **Hint 3:** `build(low, high)`: if `low > high` return `null`; `middle = floor((low + high) / 2)`; `new TreeNode(sortedValues[middle], build(low, middle - 1), build(middle + 1, high))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function sortedToBalancedTree(sortedValues) {
    // TODO: build(low, high) with the lower middle as the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Is Height Balanced

- **Difficulty:** Basic
- **Concepts:** returning height and a failure marker together
- **Problem description:** A binary tree is **height balanced** if for every node the heights of its left and right subtrees differ by at most 1. Write `isHeightBalanced(root)` that returns `true` or `false` in a single pass: the helper returns the height of a subtree, or `-1` as soon as any subtree is unbalanced, so no height is recomputed. An empty tree has height 0.
- **Input:** `root`, a `TreeNode` (`value`, `left`, `right`) or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 1000`.
- **Example:**

  ```text
  Input:  isHeightBalanced(tree 1 with children 2 and 3)
  Output: true
  Input:  isHeightBalanced(tree 1 -> left 2 -> left 3, no right children)
  Output: false
  ```

- **Explanation:** In the second tree the root's left subtree has height 2 and its right subtree has height 0, a difference of 2.
- **Hints:**
  - **Hint 1:** The answer for a node depends on the answers of both children.
  - **Hint 2:** If a child is already unbalanced (-1), pass the failure up without more work.
  - **Hint 3:** `height(node)`: null gives 0; get `leftHeight` and `rightHeight`; if either is -1 or they differ by more than 1 return -1; else return `1 + max(leftHeight, rightHeight)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isHeightBalanced(root) {
    // TODO: helper returns the height, or -1 when a subtree is unbalanced
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Longest Run of Ones by Halves

- **Difficulty:** Basic
- **Concepts:** summaries with prefix, suffix and best
- **Problem description:** Write `longestOnesByHalves(bits)` that returns the length of the longest run of consecutive `1`s in an array of `0`s and `1`s. Each piece returns `{ size, prefix, suffix, best }`: its length, how many `1`s start it, how many end it, and its longest run. A run can cross the middle, so combine as: `best = max(left.best, right.best, left.suffix + right.prefix)`.
- **Input:** `bits`, an array of 0s and 1s.
- **Output:** The longest run length (0 for none).
- **Constraints:** `0 <= bits.length <= 1000`.
- **Example:**

  ```text
  Input:  longestOnesByHalves([1, 1, 0, 1, 1, 1])
  Output: 3
  Input:  longestOnesByHalves([0, 0])
  Output: 0
  ```

- **Explanation:** The last three items form a run of 3. In `[1, 1, 1, 1]` the halves each have a run of 2 but the whole run is 4, which only the crossing term `left.suffix + right.prefix` finds.
- **Hints:**
  - **Hint 1:** What do you need to know about each half to find a run that crosses the border?
  - **Hint 2:** The new prefix is the left prefix, extended by the right prefix only if the left half is **all** ones. The suffix is symmetric.
  - **Hint 3:** One item: `ones = bits[i]` for `prefix`, `suffix`, `best`, size 1. Combine prefix: `left.prefix === left.size ? left.size + right.prefix : left.prefix`; suffix: `right.suffix === right.size ? right.size + left.suffix : right.suffix`.
- **Starter code:**

  ```js
  function longestOnesByHalves(bits) {
    // TODO: each piece returns { size, prefix, suffix, best }; combine two summaries
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Tree Tilt

- **Difficulty:** Basic
- **Concepts:** subtree sums passed upward, accumulating a total
- **Problem description:** The **tilt** of a node is the absolute difference between the sum of values in its left subtree and in its right subtree (an empty subtree sums to 0). Write `treeTilt(root)` that returns the sum of the tilts of **all** nodes. Do it in one pass: each call returns the sum of its subtree, and adds the node's tilt to a running total.
- **Input:** `root`, a `TreeNode` or `null`.
- **Output:** The total tilt.
- **Constraints:** `0 <= nodes <= 1000`, values are integers.
- **Example:**

  ```text
  Input:  treeTilt(tree 1 with children 2 and 3)
  Output: 1
  Input:  treeTilt(null)
  Output: 0
  ```

- **Explanation:** The root has left sum 2 and right sum 3, so its tilt is 1. The leaves have two empty subtrees, so their tilt is 0.
- **Hints:**
  - **Hint 1:** What does the parent need back from each child?
  - **Hint 2:** Its subtree sum. The tilt can be computed from the two child sums.
  - **Hint 3:** `sumOf(node)`: null gives 0; `leftSum = sumOf(node.left)`, `rightSum = sumOf(node.right)`; add `Math.abs(leftSum - rightSum)` to a `total` variable declared outside; return `node.value + leftSum + rightSum`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function treeTilt(root) {
    // TODO: helper returns the subtree sum; add each node's tilt to a total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Merge Two Trees by Adding

- **Difficulty:** Basic
- **Concepts:** dividing two structures at the same time
- **Problem description:** Write `mergeTreesByAdding(first, second)` that returns a new tree laid over the two inputs: where both trees have a node at the same position, the new node holds the **sum** of their values; where only one tree has a node, the new tree uses that node's subtree unchanged. Either input may be `null`.
- **Input:** `first`, `second`: `TreeNode` or `null`.
- **Output:** The root of the merged tree.
- **Constraints:** `0 <= nodes <= 1000` in each tree. Do not change the input trees.
- **Example:**

  ```text
  Input:  first  = 1(3(5), 2),  second = 2(1(-, 4), 3(-, 7)), preorder of the merged tree
  Output: [3, 4, 5, 4, 5, 7]
  Input:  mergeTreesByAdding(null, null)
  Output: null
  ```

- **Explanation:** The roots add to 3. Left children: `3 + 1 = 4`, with the left grandchild `5` copied and a right grandchild `4` copied. Right children: `2 + 3 = 5`, with only the right grandchild `7`.
- **Hints:**
  - **Hint 1:** What should the answer be when one of the two trees is empty?
  - **Hint 2:** When both nodes exist, the left subtrees are merged by the same function, and so are the right subtrees.
  - **Hint 3:** If `first === null` return `second`; if `second === null` return `first`; else `new TreeNode(first.value + second.value, merge(first.left, second.left), merge(first.right, second.right))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function mergeTreesByAdding(first, second) {
    // TODO: handle the null cases, then add the values and merge the children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Count Univalue Subtrees

- **Difficulty:** Basic
- **Concepts:** returning a flag while counting
- **Problem description:** A subtree is **univalue** when every node in it holds the same value (a single leaf counts). Write `countUnivalueSubtrees(root)` that returns how many univalue subtrees the tree contains. A helper reports whether its subtree is univalue, and adds to a running count each time one is found.
- **Input:** `root`, a `TreeNode` or `null`.
- **Output:** The number of univalue subtrees.
- **Constraints:** `0 <= nodes <= 1000`.
- **Example:**

  ```text
  Input:  countUnivalueSubtrees(5(1(5, 5), 5(-, 5)))
  Output: 4
  Input:  countUnivalueSubtrees(null)
  Output: 0
  ```

- **Explanation:** The three leaves are univalue, and so is the right subtree `5(-, 5)`. The root is not (it contains 1), and neither is the node `1`.
- **Hints:**
  - **Hint 1:** A node's subtree is univalue only if both children's subtrees are univalue.
  - **Hint 2:** Each child with a value must also equal the node's value; a missing child never spoils it.
  - **Hint 3:** `isUni(node)`: null gives true; get both children's flags first (never skip a call); `ok` is both flags true and each existing child has `child.value === node.value`; if `ok`, add 1 to `count`; return `ok`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countUnivalueSubtrees(root) {
    // TODO: helper returns a boolean and bumps an outer count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Count Out-of-Order Pairs

- **Difficulty:** Intermediate
- **Concepts:** inversions, counting across the split while merging
- **Problem description:** An **inversion** is a pair of positions `i < j` with `numbers[i] > numbers[j]`. Write `countOutOfOrderPairs(numbers)` that counts them in O(n log n) with merge sort's shape: inversions inside the left half, inside the right half, and **across** the halves. While merging two sorted halves, each time a right item is taken before some left items, it forms an inversion with every left item still waiting. Do not change the input array.
- **Input:** `numbers`, an array of integers.
- **Output:** The number of inversions.
- **Constraints:** `0 <= numbers.length <= 5000`. A double loop over all pairs is the O(n²) brute force you are replacing.
- **Example:**

  ```text
  Input:  countOutOfOrderPairs([2, 4, 1, 3, 5])
  Output: 3
  Input:  countOutOfOrderPairs([3, 2, 1])
  Output: 3
  ```

- **Explanation:** In `[2, 4, 1, 3, 5]` the pairs are `(2, 1)`, `(4, 1)` and `(4, 3)`. A sorted array has none.
- **Hints:**
  - **Hint 1:** If both halves were sorted, how could one pass over them count the crossing pairs?
  - **Hint 2:** Let the function return the sorted copy and the count together.
  - **Hint 3:** In the merge: if `left[i] <= right[j]` take the left; otherwise take `right[j]` and add `left.length - i` to the count. Total = left count + right count + merge count.
- **Starter code:**

  ```js
  function countOutOfOrderPairs(numbers) {
    // TODO: helper returns { sorted, count }; merge the halves while counting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Cutoff for the Top k

- **Difficulty:** Intermediate
- **Concepts:** quickselect, keeping one side
- **Problem description:** A contest awards prizes to the top `k` scores. Write `cutoffForTopK(scores, k)` that returns the **k-th largest** score (`k = 1` is the largest) without sorting the whole array. Partition around a pivot, then continue only in the part that contains the wanted position. Duplicates count separately: in `[5, 5, 3]` the 2nd largest is 5. Do not change the input.
- **Input:** `scores` (non-empty integers), `k` (1 up to the length).
- **Output:** The k-th largest score.
- **Constraints:** `1 <= k <= scores.length <= 2000`.
- **Example:**

  ```text
  Input:  cutoffForTopK([9, 4, 7, 1, 8, 3, 6], 2)
  Output: 8
  Input:  cutoffForTopK([5, 5, 5], 3)
  Output: 5
  ```

- **Explanation:** Sorted from largest: `9, 8, 7, ...`, so the 2nd largest is 8. In `[5, 5, 5]` the 3rd largest is still 5.
- **Hints:**
  - **Hint 1:** The k-th largest is the item at index `n - k` of the ascending order.
  - **Hint 2:** After partitioning, the pivot is at its final index. Compare that index with the target.
  - **Hint 3:** Loop: partition `low..high` around `items[high]`; if the pivot index equals the target return it; if the target is smaller set `high = pivotIndex - 1`; else `low = pivotIndex + 1`. Work on a copy.
- **Starter code:**

  ```js
  function cutoffForTopK(scores, k) {
    // TODO: copy, then quickselect for index scores.length - k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Fibonacci by Matrix Squaring

- **Difficulty:** Intermediate
- **Concepts:** fast power applied to 2 by 2 matrices
- **Problem description:** Fibonacci numbers satisfy `F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`. Multiplying the matrix `[[1, 1], [1, 0]]` by itself `n` times gives `[[F(n+1), F(n)], [F(n), F(n-1)]]`. Write `fibonacciByMatrix(n)` that raises that matrix to the power `n` by repeated squaring (one recursive call on `floor(n / 2)`), then returns `F(n)`.
- **Input:** `n`, an integer.
- **Output:** The n-th Fibonacci number.
- **Constraints:** `0 <= n <= 70` (results stay below 2^53).
- **Example:**

  ```text
  Input:  fibonacciByMatrix(10)
  Output: 55
  Input:  fibonacciByMatrix(0)
  Output: 0
  ```

- **Explanation:** `F(10) = 55`. For `n = 0` the matrix power is the identity matrix `[[1, 0], [0, 1]]`, whose top-right cell is 0.
- **Hints:**
  - **Hint 1:** Squaring works for any multiplication that is associative, matrices included.
  - **Hint 2:** Write a helper that multiplies two 2 by 2 matrices (four sums of two products).
  - **Hint 3:** `matrixPower(n)`: `n === 0` gives the identity; `half = matrixPower(floor(n / 2))`; `square = multiply(half, half)`; odd `n` multiplies once more by the base matrix. Answer: `result[0][1]`.
- **Starter code:**

  ```js
  function fibonacciByMatrix(n) {
    // TODO: multiply(a, b) helper, recursive matrixPower, return the top-right cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Geometric Sum by Halving

- **Difficulty:** Intermediate
- **Concepts:** splitting a series in half, returning two values
- **Problem description:** Write `geometricSum(ratio, terms)` that returns `1 + ratio + ratio^2 + ... + ratio^(terms - 1)` without a loop over the terms and without `**`. Use the halving identity: the sum of `2k` terms equals the sum of `k` terms times `(1 + ratio^k)`. Let the helper return both the sum and `ratio^terms`, so the parent can reuse the power. For odd counts, handle one term and continue with an even count.
- **Input:** `ratio` (integer), `terms` (non-negative integer).
- **Output:** The sum (0 when `terms` is 0).
- **Constraints:** `0 <= terms <= 30`, `1 <= ratio <= 3`.
- **Example:**

  ```text
  Input:  geometricSum(2, 4)
  Output: 15
  Input:  geometricSum(5, 0)
  Output: 0
  ```

- **Explanation:** `1 + 2 + 4 + 8 = 15`. With 4 terms, the sum of 2 terms is 3 and `3 * (1 + 2^2) = 15`.
- **Hints:**
  - **Hint 1:** Write the first half and second half of the series. How is the second half related to the first?
  - **Hint 2:** The second half is the first half multiplied by `ratio^k`.
  - **Hint 3:** `solve(t)` returns `{ sum, power }`: `t = 0` gives `{ 0, 1 }`; even `t`: `h = solve(t / 2)`, `sum = h.sum * (1 + h.power)`, `power = h.power * h.power`; odd `t`: `e = solve(t - 1)`, `sum = e.sum + e.power`, `power = e.power * ratio`.
- **Starter code:**

  ```js
  function geometricSum(ratio, terms) {
    // TODO: helper returns { sum, power } for a number of terms
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Maximum Subarray With Positions

- **Difficulty:** Intermediate
- **Concepts:** carrying indexes through left, right and crossing cases
- **Problem description:** Extend the maximum subarray by halves so it also reports **where** the best stretch is. Write `maxSubarrayWithPositions(numbers)` that returns `{ sum, start, end }` with `start` and `end` the first and last index (both included) of the best stretch. Each of the three cases (left, right, crossing) must return its own start and end, and the parent keeps the case with the largest sum.
- **Input:** `numbers`, a non-empty array of integers.
- **Output:** An object `{ sum, start, end }`.
- **Constraints:** `1 <= numbers.length <= 1000`. The best stretch is unique in every test.
- **Example:**

  ```text
  Input:  maxSubarrayWithPositions([-2, 1, -3, 4, -1, 2, 1, -5, 4])
  Output: { sum: 6, start: 3, end: 6 }
  Input:  maxSubarrayWithPositions([-3, -1, -2])
  Output: { sum: -1, start: 1, end: 1 }
  ```

- **Explanation:** The stretch `4, -1, 2, 1` sits at indexes 3 to 6. For all-negative input the best stretch is the single largest item.
- **Hints:**
  - **Hint 1:** Where are the ends of a crossing stretch recorded?
  - **Hint 2:** While walking left, remember the index where the best running total occurred; do the same walking right.
  - **Hint 3:** Crossing = `{ sum: bestLeft + bestRight, start: leftIndex, end: rightIndex }`. Return whichever of left, right, crossing has the largest `sum`.
- **Starter code:**

  ```js
  function maxSubarrayWithPositions(numbers) {
    // TODO: helper returns { sum, start, end }; the crossing case records both indexes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Best Stretch from Segment Summaries

- **Difficulty:** Intermediate
- **Concepts:** four-value summaries combined in O(1)
- **Problem description:** The earlier crossing step scans the range each time. Write `bestStretchBySummaries(numbers)` that finds the same answer in O(n) by making every piece return `{ total, prefix, suffix, best }`: the sum of the whole piece, its best stretch starting at its left end, its best stretch ending at its right end, and its best stretch anywhere. Combine two summaries in constant time.
- **Input:** `numbers`, a non-empty array of integers.
- **Output:** The best stretch sum.
- **Constraints:** `1 <= numbers.length <= 5000`.
- **Example:**

  ```text
  Input:  bestStretchBySummaries([-2, 1, -3, 4, -1, 2, 1, -5, 4])
  Output: 6
  Input:  bestStretchBySummaries([-3, -1, -2])
  Output: -1
  ```

- **Explanation:** Same answers as the scanning version, but the parent never looks at the items, only at the two child summaries.
- **Hints:**
  - **Hint 1:** The best stretch that crosses the middle is `left.suffix + right.prefix`.
  - **Hint 2:** The new prefix either stops inside the left piece or covers all of it and continues into the right piece.
  - **Hint 3:** One item `x`: all four values are `x`. Combine: `total = l.total + r.total`; `prefix = max(l.prefix, l.total + r.prefix)`; `suffix = max(r.suffix, r.total + l.suffix)`; `best = max(l.best, r.best, l.suffix + r.prefix)`.
- **Starter code:**

  ```js
  function bestStretchBySummaries(numbers) {
    // TODO: summary(low, high) returns { total, prefix, suffix, best }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Merge Many Sorted Lists by Pairing

- **Difficulty:** Intermediate
- **Concepts:** divide and conquer over the number of lists, merge-style combine
- **Problem description:** Write `mergeManySorted(lists)` that merges `k` sorted arrays into one sorted array. Merging them one after another into a growing result costs too much. Instead split the **list of lists** in half, merge each half recursively, and then merge the two results with the two-pointer merge. Equal values may appear in any order.
- **Input:** `lists`, an array of ascending arrays of integers (any of them may be empty).
- **Output:** One ascending array with all the items.
- **Constraints:** `0 <= lists.length <= 100`, total items at most 5000. Do not sort the result with `sort`.
- **Example:**

  ```text
  Input:  mergeManySorted([[1, 4], [2, 5], [3]])
  Output: [1, 2, 3, 4, 5]
  Input:  mergeManySorted([[], [7]])
  Output: [7]
  ```

- **Explanation:** `[1, 4]` and `[2, 5]` merge to `[1, 2, 4, 5]` if paired first; merging with `[3]` gives the final list. No lists gives an empty result.
- **Hints:**
  - **Hint 1:** You already know how to merge two sorted arrays.
  - **Hint 2:** The pieces being divided are lists, not items. One list is its own merged answer.
  - **Hint 3:** `mergeRange(low, high)`: if `low > high` return `[]`; if `low === high` return `lists[low]`; else merge `mergeRange(low, middle)` and `mergeRange(middle + 1, high)` with two pointers.
- **Starter code:**

  ```js
  function mergeManySorted(lists) {
    // TODO: two-pointer merge helper, and a recursive split over the lists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Smallest Gap Without Sorting

- **Difficulty:** Intermediate
- **Concepts:** splitting by value, the gap across the border
- **Problem description:** Write `smallestGapUnsorted(numbers)` that returns the smallest difference between two different positions without sorting. Compute the smallest and largest values, split at their midpoint value into a "low" group (`<= midpoint`) and a "high" group (`> midpoint`), and recurse into both. The answer is the smallest of the two groups' answers and the **border gap**: the smallest value of the high group minus the largest value of the low group. If all values are equal the gap is 0.
- **Input:** `numbers`, an array of at least two integers.
- **Output:** The smallest absolute difference between two items.
- **Constraints:** `2 <= numbers.length <= 1000`, values between 0 and 1,000,000. Do not call `sort`.
- **Example:**

  ```text
  Input:  smallestGapUnsorted([8, 1, 5, 12])
  Output: 3
  Input:  smallestGapUnsorted([7, 3, 7])
  Output: 0
  ```

- **Explanation:** Sorted, the items are `1, 5, 8, 12` with gaps 4, 3, 4. Duplicates give a gap of 0.
- **Hints:**
  - **Hint 1:** Any pair with one item in each group is at least as far apart as the closest pair across the border.
  - **Hint 2:** Which two items form the closest cross-group pair?
  - **Hint 3:** `gap(items)`: fewer than two items gives `Infinity`; find `min` and `max`; equal means 0; `mid = (min + max) / 2`; build `low` and `high` arrays; return `Math.min(gap(low), gap(high), minOf(high) - maxOf(low))`.
- **Starter code:**

  ```js
  function smallestGapUnsorted(numbers) {
    // TODO: split the values around the midpoint of min and max and recurse
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Gray Code by Reflection

- **Difficulty:** Intermediate
- **Concepts:** building a sequence from a mirrored smaller one
- **Problem description:** A **Gray code** lists all binary strings of length `n` so that neighbouring strings differ in exactly one position. Write `grayCodeByReflection(n)` that builds it from the answer for `n - 1`: put `'0'` in front of every string of the smaller list, then put `'1'` in front of the smaller list **reversed**. The output is split into two halves, each a copy of the smaller answer (the second one mirrored).
- **Input:** `n`, a whole number.
- **Output:** An array of `2^n` strings.
- **Constraints:** `0 <= n <= 10`. For `n = 0` the list holds one empty string.
- **Example:**

  ```text
  Input:  grayCodeByReflection(2)
  Output: ['00', '01', '11', '10']
  Input:  grayCodeByReflection(0)
  Output: ['']
  ```

- **Explanation:** For `n = 1` the list is `['0', '1']`. Prefix `0`: `['00', '01']`. Reverse is `['1', '0']`, prefix `1`: `['11', '10']`. The seam `01` to `11` differs in one position.
- **Hints:**
  - **Hint 1:** What does the list for `n = 1` look like, and what is the one for `n = 0`?
  - **Hint 2:** Why do the two strings meeting at the middle differ by one character?
  - **Hint 3:** `smaller = gray(n - 1)`; result = each of `smaller` with `'0'` in front, then each of `smaller` taken from last to first with `'1'` in front.
- **Starter code:**

  ```js
  function grayCodeByReflection(n) {
    // TODO: base case n = 0, then prefix and mirror the smaller list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count Blocks After Compression

- **Difficulty:** Intermediate
- **Concepts:** quadrant splitting, merging uniform blocks
- **Problem description:** A square image of 0s and 1s is compressed like this: if the whole block holds one value it is stored as **one block**; otherwise it is split into four equal quadrants, each compressed the same way. Write `countBlocksAfterCompression(grid)` that returns the total number of stored blocks. Each piece should return both its block count and its color (or `null` if mixed), so four equal single blocks merge into one.
- **Input:** `grid`, a square array of arrays whose side is a power of two (1, 2, 4, ...), values 0 or 1.
- **Output:** The number of blocks.
- **Constraints:** side at most 64.
- **Example:**

  ```text
  Input:  countBlocksAfterCompression([[1, 1], [1, 1]])
  Output: 1
  Input:  countBlocksAfterCompression([[1, 0], [0, 1]])
  Output: 4
  ```

- **Explanation:** The first grid is uniform, so one block. The second is mixed and each quadrant is a single cell, giving 4 blocks.
- **Hints:**
  - **Hint 1:** A single cell is one block with its own color.
  - **Hint 2:** After solving the four quadrants, when all four are single blocks of the same color, the parent is also a single block.
  - **Hint 3:** `solve(top, left, size)` returns `{ count, color }`; `size 1` gives `{ 1, grid[top][left] }`; combine four results: if all four `count`s are 1 and all four colors are equal give `{ 1, thatColor }`, else `{ sum of counts, null }`.
- **Starter code:**

  ```js
  function countBlocksAfterCompression(grid) {
    // TODO: solve(top, left, size) returns { count, color }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Largest Rectangle in a Histogram by Splitting

- **Difficulty:** Medium
- **Concepts:** splitting at the lowest bar, three candidate answers
- **Problem description:** A histogram is a row of bars of width 1 with the given heights. Write `largestRectangleBySplitting(heights)` that returns the area of the largest rectangle that fits inside the bars. Split at the **lowest** bar of the current range: the best rectangle either spans the whole range at that lowest height, or lies entirely to its left, or entirely to its right.
- **Input:** `heights`, an array of whole numbers.
- **Output:** The largest area (0 for no bars).
- **Constraints:** `0 <= heights.length <= 1000`, `0 <= heights[i] <= 10000`.
- **Example:**

  ```text
  Input:  largestRectangleBySplitting([2, 1, 5, 6, 2, 3])
  Output: 10
  Input:  largestRectangleBySplitting([])
  Output: 0
  ```

- **Explanation:** Bars 5 and 6 side by side give height 5 times width 2, which is 10. No other rectangle is bigger.
- **Hints:**
  - **Hint 1:** Any rectangle covering the lowest bar can be no taller than that bar.
  - **Hint 2:** After removing the lowest bar, two smaller histograms remain.
  - **Hint 3:** `solve(low, high)`: if `low > high` return 0; find the index `m` of the minimum; return the maximum of `heights[m] * (high - low + 1)`, `solve(low, m - 1)` and `solve(m + 1, high)`.
- **Starter code:**

  ```js
  function largestRectangleBySplitting(heights) {
    // TODO: solve(low, high) splits at the lowest bar
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Merge Two Skylines

- **Difficulty:** Medium
- **Concepts:** merge-style combine step, sweeping two sorted lists
- **Problem description:** A **skyline** is a list of key points `[x, height]`, sorted by `x`. From a key point on, the outline has that height until the next key point. Before the first key point the height is 0, and a skyline ends with height 0. Write `mergeTwoSkylines(first, second)` that returns the outline of both skylines drawn together: at every `x` the height is the larger of the two. Only list a point when the combined height changes.
- **Input:** `first`, `second`, skylines as above (either may be empty).
- **Output:** The merged skyline.
- **Constraints:** each skyline has at most 1000 points; `x` values strictly increase inside one skyline.
- **Example:**

  ```text
  Input:  mergeTwoSkylines([[1, 5], [4, 0]], [[2, 3], [6, 0]])
  Output: [[1, 5], [4, 3], [6, 0]]
  Input:  mergeTwoSkylines([], [[2, 3], [6, 0]])
  Output: [[2, 3], [6, 0]]
  ```

- **Explanation:** From 1 to 4 the first is taller (5). At 4 the first drops to 0 while the second still stands at 3. At 6 everything ends.
- **Hints:**
  - **Hint 1:** Remember the current height of each skyline while you walk along `x`.
  - **Hint 2:** At the next `x`, update every skyline that has a point there (both may), then take the larger height.
  - **Hint 3:** Keep `h1`, `h2`, `last`; `x` = smaller of the two next x values; update `h1` / `h2` when their point sits at `x`; `h = max(h1, h2)`; if `h !== last` push `[x, h]` and set `last = h`.
- **Starter code:**

  ```js
  function mergeTwoSkylines(first, second) {
    // TODO: two indexes, two current heights, push a point only when the height changes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Skyline of Buildings

- **Difficulty:** Medium
- **Concepts:** divide and conquer over the list of buildings, merging skylines
- **Problem description:** Each building is `[left, right, height]`: a flat-topped rectangle standing on the ground from `left` to `right`. Write `skylineOfBuildings(buildings)` that returns the outline of all buildings as key points `[x, height]` (the format of Problem 42). Solve it by splitting the buildings into two halves, finding each half's skyline, and merging the two skylines.
- **Input:** `buildings`, an array of `[left, right, height]` with `left < right` and `height > 0`.
- **Output:** The skyline: a point wherever the outline changes height, ending at height 0.
- **Constraints:** `0 <= buildings.length <= 1000`.
- **Example:**

  ```text
  Input:  skylineOfBuildings([[1, 3, 4]])
  Output: [[1, 4], [3, 0]]
  Input:  skylineOfBuildings([[0, 2, 3], [2, 5, 3]])
  Output: [[0, 3], [5, 0]]
  ```

- **Explanation:** One building gives its left edge and a drop at its right edge. Two neighbours of equal height touch at 2, so the height never changes there and no point is listed.
- **Hints:**
  - **Hint 1:** What is the skyline of exactly one building?
  - **Hint 2:** Reuse your merge idea from Problem 42 as the combine step.
  - **Hint 3:** `solve(low, high)`: one building gives `[[left, height], [right, 0]]`; otherwise `middle = floor((low + high) / 2)` and return `merge(solve(low, middle), solve(middle + 1, high))`. Empty input returns `[]`.
- **Starter code:**

  ```js
  function skylineOfBuildings(buildings) {
    // TODO: solve(low, high) with a merge of two skylines as the combine step
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Different Ways to Add Parentheses

- **Difficulty:** Medium
- **Concepts:** splitting at every operator, combining all pairs of answers
- **Problem description:** An expression such as `2*3-4*5` can be evaluated in different orders by adding parentheses. Write `differentWaysToCompute(expression)` that returns the result of **every** way to group it, sorted ascending (equal results are kept once per grouping). Split at each operator: the results of the left part and the right part are combined for every pair.
- **Input:** `expression`, a string of whole numbers (one or more digits) joined by `+`, `-` or `*`, with no spaces.
- **Output:** An ascending array of results.
- **Constraints:** at most 12 characters; at most 4 operators.
- **Example:**

  ```text
  Input:  differentWaysToCompute('2-1-1')
  Output: [0, 2]
  Input:  differentWaysToCompute('7')
  Output: [7]
  ```

- **Explanation:** `(2-1)-1 = 0` and `2-(1-1) = 2`. A string with no operator is a single number.
- **Hints:**
  - **Hint 1:** If you choose the operator that is applied last, what is left on each side?
  - **Hint 2:** For one operator you get a list of left answers and a list of right answers; try every pair.
  - **Hint 3:** Scan the text; at each operator `solve(left text)` and `solve(right text)` give two lists; for every `a` and `b` push `a op b`. If the scan found no operator return `[Number(text)]`. Sort at the end with `(a, b) => a - b`.
- **Starter code:**

  ```js
  function differentWaysToCompute(expression) {
    // TODO: split at every operator, combine every pair of left and right results
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Beautiful Array

- **Difficulty:** Medium
- **Concepts:** constructing by odd and even halves
- **Problem description:** An arrangement of the numbers `1..n` is **beautiful** if no three positions `i < k < j` satisfy `2 * a[k] = a[i] + a[j]`. Write `beautifulArray(n)` that builds one this way: take the answer for `ceil(n / 2)` and turn each value `v` into `2v - 1` (odd numbers), take the answer for `floor(n / 2)` and turn each value into `2v` (even numbers), and place all the odds before all the evens. The odd and even parts can never form such a triple together, because `a[i] + a[j]` would be odd while `2 * a[k]` is even.
- **Input:** `n`, a whole number.
- **Output:** The array built by the rule above.
- **Constraints:** `0 <= n <= 200`; `n = 0` gives `[]`.
- **Example:**

  ```text
  Input:  beautifulArray(4)
  Output: [1, 3, 2, 4]
  Input:  beautifulArray(1)
  Output: [1]
  ```

- **Explanation:** `beautifulArray(2)` is `[1, 2]`. Odds from it: `[1, 3]`; evens: `[2, 4]`; joined: `[1, 3, 2, 4]`.
- **Hints:**
  - **Hint 1:** What does the answer for `n = 1` look like, and for `n = 0`?
  - **Hint 2:** Doubling or doubling-minus-one keeps a beautiful array beautiful. Why?
  - **Hint 3:** `odds = beautifulArray(ceil(n / 2))` mapped with `2v - 1`; `evens = beautifulArray(floor(n / 2))` mapped with `2v`; return odds followed by evens. Base case: `n` is 0 or 1.
- **Starter code:**

  ```js
  function beautifulArray(n) {
    // TODO: base case, then odds from the larger half and evens from the smaller half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Closest Pair of Points

- **Difficulty:** Medium
- **Concepts:** divide by x, strip check across the border
- **Problem description:** Write `closestPairDistanceSquared(points)` that returns the **squared** distance `dx*dx + dy*dy` between the two closest points (squared, so integers stay exact). Sort by `x`, split into a left half and a right half and find the best squared distance `d` of each. A closer pair could still straddle the border, so collect the points whose `x` is within distance of the middle line (`(x - middleX)^2 < d`), sort them by `y`, and compare each only with the following points whose `y` gap is small enough.
- **Input:** `points`, an array of `[x, y]` integer pairs.
- **Output:** The smallest squared distance between two different entries (two equal points give 0).
- **Constraints:** `2 <= points.length <= 500`, coordinates between -1000 and 1000.
- **Example:**

  ```text
  Input:  closestPairDistanceSquared([[0, 0], [3, 4], [1, 1]])
  Output: 2
  Input:  closestPairDistanceSquared([[2, 2], [9, 9], [2, 2]])
  Output: 0
  ```

- **Explanation:** `(0,0)` and `(1,1)` are `1 + 1 = 2` apart; the other pairs are farther. The second example holds the point `(2, 2)` twice.
- **Hints:**
  - **Hint 1:** Brute force on three or fewer points is fine as the base case.
  - **Hint 2:** Only points near the border can beat `d`; sorted by `y`, each needs few comparisons.
  - **Hint 3:** Sort by `x`; `solve(low, high)`: size at most 3 means check all pairs; else `d = min(solve(low, mid), solve(mid + 1, high))`; strip = points in `low..high` with `(x - midX)^2 < d`; sort the strip by `y`; for each strip point compare with later ones while `(dy)^2 < d`; return the smallest.
- **Starter code:**

  ```js
  function closestPairDistanceSquared(points) {
    // TODO: sort by x, solve(low, high), then check the strip around the middle x
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Find a Peak in a Grid

- **Difficulty:** Medium
- **Concepts:** discarding half the rows, following the larger neighbour
- **Problem description:** A **peak** is a cell strictly larger than each neighbour above, below, left and right (outside the grid counts as smaller than anything). Write `findPeakInGrid(grid)` that returns `[row, column]` of any peak, discarding half the rows each step: look at the middle row of the current range, find its largest cell, and compare that cell with the cells above and below. If one is larger, the range on that side must hold a peak, so continue there; otherwise you have a peak.
- **Input:** `grid`, a non-empty rectangular array of arrays of numbers where no two neighbouring cells are equal.
- **Output:** `[row, column]` of a peak. Any valid peak is accepted; the answer below is what the halving method gives.
- **Constraints:** up to 200 rows and columns.
- **Example:**

  ```text
  Input:  findPeakInGrid([[1, 4], [3, 2]])
  Output: [0, 1]
  Input:  findPeakInGrid([[10]])
  Output: [0, 0]
  ```

- **Explanation:** The first row's largest value is 4 at column 1. Below it is 2, smaller, and above is nothing, so `(0, 1)` is a peak.
- **Hints:**
  - **Hint 1:** The largest cell of a row already beats its left and right neighbours.
  - **Hint 2:** If the cell below is larger, climbing down never leaves the grid, so a peak is down there.
  - **Hint 3:** `low = 0`, `high = rows - 1`; while `low <= high`: `mid`; `col` = column of the largest value in row `mid`; if the cell above is larger set `high = mid - 1`; else if the cell below is larger set `low = mid + 1`; else return `[mid, col]`.
- **Starter code:**

  ```js
  function findPeakInGrid(grid) {
    // TODO: halve the rows, using the largest cell of the middle row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Walks of Length k

- **Difficulty:** Medium
- **Concepts:** fast power on an adjacency matrix
- **Problem description:** A graph is given as an **adjacency matrix**: `adjacency[a][b]` is 1 if you can step from node `a` to node `b`, else 0. A **walk** of length `k` takes exactly `k` steps (nodes may repeat). Multiplying the matrix by itself `k` times gives, in cell `[from][to]`, the number of walks. Write `walksOfLengthK(adjacency, from, to, k)` that returns that count, computing the matrix power by halving `k`, as in fast exponentiation.
- **Input:** `adjacency` (square matrix of 0s and 1s), node numbers `from` and `to`, and `k`.
- **Output:** The number of walks of exactly `k` steps from `from` to `to`.
- **Constraints:** `1 <= nodes <= 5`, `0 <= k <= 30`. `k = 0` counts the walk with no steps (1 only if `from === to`).
- **Example:**

  ```text
  Input:  walksOfLengthK([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 0, 2, 4)
  Output: 2
  Input:  walksOfLengthK([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0, 0, 3)
  Output: 2
  ```

- **Explanation:** On the path 0-1-2, the walks of four steps from 0 to 2 are 0-1-0-1-2 and 0-1-2-1-2.
- **Hints:**
  - **Hint 1:** Which matrix plays the role of the number 1 when multiplying matrices?
  - **Hint 2:** `A^k` is `A^(k/2)` times `A^(k/2)`, with one more `A` when `k` is odd.
  - **Hint 3:** `power(k)`: if `k === 0` return the identity matrix; `half = power(floor(k / 2))`; `square = multiply(half, half)`; for odd `k` return `multiply(square, adjacency)`, else `square`. `multiply` uses three nested loops. Answer: `power(k)[from][to]`.
- **Starter code:**

  ```js
  function walksOfLengthK(adjacency, from, to, k) {
    // TODO: multiply(first, second) and power(k) by halving, then read one cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Balanced Tree From a Sorted Chain

- **Difficulty:** Medium
- **Concepts:** finding the middle of a linked list to split it
- **Problem description:** A sorted singly linked list cannot be indexed, so you cannot jump to the middle as you could in an array. Write `sortedListToBalancedTree(head)` that builds a height-balanced search tree from it: find the middle node with a slow and a fast pointer, make it the root, cut the list before it, and build the left subtree from the first part and the right subtree from the nodes after the middle. The middle of `n` nodes is index `floor(n / 2)`. You may cut (change) the list.
- **Input:** `head`, the first `ListNode` (fields `value`, `next`) of an ascending list, or `null`.
- **Output:** The root `TreeNode` (fields `value`, `left`, `right`), or `null`.
- **Constraints:** `0 <= length <= 1000`.
- **Example:**

  ```text
  Input:  sortedListToBalancedTree(1 -> 2 -> 3 -> 4 -> 5), preorder of the result
  Output: [3, 2, 1, 5, 4]
  Input:  sortedListToBalancedTree(1 -> 2 -> 3 -> 4), preorder of the result
  Output: [3, 2, 1, 4]
  ```

- **Explanation:** Five nodes: the middle is index 2 (value 3). The left part `1 -> 2` has middle index 1 (value 2) with left child 1. The right part `4 -> 5` has middle index 1 (value 5) with left child 4.
- **Hints:**
  - **Hint 1:** Move one pointer one step and another two steps; where is the slow one when the fast one reaches the end?
  - **Hint 2:** Also remember the node just before the slow pointer, so you can cut the list there.
  - **Hint 3:** `build(head)`: `null` gives `null`; find `slow` and `previous`; if `previous` exists set `previous.next = null` and `left = build(head)`, else `left = null`; `right = build(slow.next)`; return a node holding `slow.value` with `left` and `right`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function sortedListToBalancedTree(head) {
    // TODO: slow and fast pointers find the middle; cut the list; build both sides
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Tile a Courtyard

- **Difficulty:** Medium
- **Concepts:** four quadrants, one forced cell, recursion on shrinking squares
- **Problem description:** A square courtyard of side `2^n` has one cell missing (a fountain). Cover every other cell with L-shaped tiles of three cells, with no overlaps. Write `tileCourtyard(n, missingRow, missingColumn)` that returns the grid of tile numbers (the fountain cell is 0). Split the square into four quadrants. Put one tile on the three center cells that do **not** lie in the fountain's quadrant; each quadrant now has exactly one cell already taken, so all four become smaller copies of the same problem. Number tiles `1, 2, ...` in the order the recursion places them: the center tile of a square first, then the quadrants in the order top-left, top-right, bottom-left, bottom-right.
- **Input:** `n`, `missingRow`, `missingColumn` (whole numbers inside the grid).
- **Output:** A `2^n` by `2^n` array of arrays.
- **Constraints:** `0 <= n <= 5`. For `n = 0` the answer is `[[0]]`.
- **Example:**

  ```text
  Input:  tileCourtyard(1, 0, 0)
  Output: [[0, 1], [1, 1]]
  Input:  tileCourtyard(2, 0, 0)
  Output: [[0, 2, 3, 3], [2, 2, 1, 3], [4, 1, 1, 5], [4, 4, 5, 5]]
  ```

- **Explanation:** In the first grid one tile covers the other three cells. In the second, tile 1 sits on the three center cells not in the top-left quadrant, and each quadrant is then filled by one more tile.
- **Hints:**
  - **Hint 1:** A 2 by 2 square with one cell missing is exactly one tile.
  - **Hint 2:** Which center cells belong to each quadrant? The quadrant that holds the fountain keeps it; the other three use their center cell as their missing cell.
  - **Hint 3:** `solve(top, left, side, holeRow, holeColumn)`: count a new tile number; for each quadrant decide its hole (the real one or its center cell, which you then fill with the tile number); if `side` is 2 stop, otherwise call `solve` on the four quadrants in order with their holes.
- **Starter code:**

  ```js
  function tileCourtyard(n, missingRow, missingColumn) {
    // TODO: build a grid of zeros, then solve(top, left, side, holeRow, holeColumn)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write the base case and the split without overlaps or gaps.
- [ ] I can state what the combine step must produce before writing code.
- [ ] I found the crossing case in the maximum subarray and counting problems.
- [ ] I can write and solve the recurrence of any function in this file.
- [ ] I can explain why fast power is O(log n) and why one call per piece matters.
- [ ] I can return several values from a piece and merge them in the parent.
- [ ] I can tell when a problem has overlapping pieces and needs another tool.

## Solutions and Explanations

### Solution 01: Sum by Halves

```js
const assert = require('node:assert/strict');

function sumByHalves(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  function total(low, high) {
    if (low === high) {
      return numbers[low];
    }
    const middle = Math.floor((low + high) / 2);
    return total(low, middle) + total(middle + 1, high);
  }
  return total(0, numbers.length - 1);
}

assert.equal(sumByHalves([1, 2, 3, 4, 5]), 15);
assert.equal(sumByHalves([]), 0);
assert.equal(sumByHalves([7]), 7);
assert.equal(sumByHalves([-2, 2, -3]), -3); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** One item is its own sum. For more items, the sum of the whole is the sum of the left half plus the sum of the right half, and the two halves do not overlap. The empty array is handled before the helper because the helper's base case needs at least one item.

**Dry run:** `[1, 2, 3, 4]`.

| Call | middle | Left answer | Right answer | Returns |
|---|---|---|---|---|
| `total(0, 0)` | none | | | 1 |
| `total(1, 1)` | none | | | 2 |
| `total(0, 1)` | 0 | 1 | 2 | 3 |
| `total(2, 3)` | 2 | 3 | 4 | 7 |
| `total(0, 3)` | 1 | 3 | 7 | 10 |

**Time complexity:** O(n). `T(n) = 2T(n/2) + 1` gives 2n - 1 calls, n being the array length.

**Space complexity:** O(log n) auxiliary for the call stack (depth about log₂ n); no copies are made.

**Edge cases:** Empty array returns 0. One item returns itself. Negative numbers work the same.

**Additional test:** `[-2, 2, -3]` returns `-3` (also asserted above).

### Solution 02: Count Evens in Both Halves

```js
const assert = require('node:assert/strict');

function countEvensByHalves(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  function count(low, high) {
    if (low === high) {
      return numbers[low] % 2 === 0 ? 1 : 0;
    }
    const middle = Math.floor((low + high) / 2);
    return count(low, middle) + count(middle + 1, high);
  }
  return count(0, numbers.length - 1);
}

assert.equal(countEvensByHalves([2, 3, 4, 6, 7]), 3);
assert.equal(countEvensByHalves([-4, 5]), 1);
assert.equal(countEvensByHalves([]), 0);
assert.equal(countEvensByHalves([1, 3, 5]), 0); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** A single item counts 1 when its remainder after dividing by 2 is 0. Larger pieces add the counts of their halves. This is the sum solution with a yes/no test in the base case. `-4 % 2` is `-0`, and `-0 === 0` is true, so negative evens work.

**Dry run:** `[2, 3, 4]`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `count(0, 0)` | | | 1 (2 is even) |
| `count(1, 1)` | | | 0 (3 is odd) |
| `count(0, 1)` | 1 | 0 | 1 |
| `count(2, 2)` | | | 1 (4 is even) |
| `count(0, 2)` | 1 | 1 | 2 |

**Time complexity:** O(n), one call per item plus the internal calls.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty array returns 0 before the helper runs. All odd numbers return 0.

**Additional test:** `[1, 3, 5]` returns `0` (also asserted above).

### Solution 03: Smallest and Largest by Halves

```js
const assert = require('node:assert/strict');

function minMaxByHalves(numbers) {
  function summary(low, high) {
    if (low === high) {
      return { min: numbers[low], max: numbers[low] };
    }
    const middle = Math.floor((low + high) / 2);
    const left = summary(low, middle);
    const right = summary(middle + 1, high);
    return {
      min: left.min < right.min ? left.min : right.min,
      max: left.max > right.max ? left.max : right.max,
    };
  }
  return summary(0, numbers.length - 1);
}

assert.deepEqual(minMaxByHalves([4, 9, 2, 7]), { min: 2, max: 9 });
assert.deepEqual(minMaxByHalves([5]), { min: 5, max: 5 });
assert.deepEqual(minMaxByHalves([-1, -8, -3]), { min: -8, max: -1 });
assert.deepEqual(minMaxByHalves([3, 3]), { min: 3, max: 3 }); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Each piece reports two facts, so it returns an object. Combining two summaries takes the smaller `min` and the larger `max`. The parent never needs to look at the items again, only at the two summaries, which is why the combine step costs O(1).

**Dry run:** `[4, 9, 2, 7]`.

| Call | Left summary | Right summary | Returns |
|---|---|---|---|
| `summary(0, 1)` | 4/4 | 9/9 | min 4, max 9 |
| `summary(2, 3)` | 2/2 | 7/7 | min 2, max 7 |
| `summary(0, 3)` | 4..9 | 2..7 | min 2, max 9 |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack, plus small objects that are created once per call (they are discarded as soon as the parent combines them).

**Edge cases:** One item gives equal min and max. Equal values are fine. The input is promised non-empty.

**Additional test:** `[3, 3]` returns `{ min: 3, max: 3 }` (also asserted above).

### Solution 04: Count a Target by Halves

```js
const assert = require('node:assert/strict');

function countTargetByHalves(items, target) {
  if (items.length === 0) {
    return 0;
  }
  function count(low, high) {
    if (low === high) {
      return items[low] === target ? 1 : 0;
    }
    const middle = Math.floor((low + high) / 2);
    return count(low, middle) + count(middle + 1, high);
  }
  return count(0, items.length - 1);
}

assert.equal(countTargetByHalves(['a', 'b', 'a'], 'a'), 2);
assert.equal(countTargetByHalves([], 'z'), 0);
assert.equal(countTargetByHalves([5, '5', 5], 5), 2);
assert.equal(countTargetByHalves([1, 2, 3], 9), 0); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Same shape as counting evens: the base case compares one item with `===`, and the parent adds the counts. Strict equality keeps `'5'` and `5` apart, as the third assertion shows.

**Dry run:** `['a', 'b', 'a']`, target `'a'`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `count(0, 0)` | | | 1 |
| `count(1, 1)` | | | 0 |
| `count(0, 1)` | 1 | 0 | 1 |
| `count(2, 2)` | | | 1 |
| `count(0, 2)` | 1 | 1 | 2 |

**Time complexity:** O(n) (`T(n) = 2T(n/2) + 1`).

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty array returns 0. No match returns 0. Mixed types are compared strictly.

**Additional test:** `[1, 2, 3]` with target `9` returns `0` (also asserted above).

### Solution 05: Multiplications for a Power

```js
const assert = require('node:assert/strict');

function multiplicationsForPower(exponent) {
  if (exponent <= 1) {
    return 0;
  }
  const forHalf = multiplicationsForPower(Math.floor(exponent / 2));
  const squaring = 1;
  const extra = exponent % 2 === 1 ? 1 : 0;
  return forHalf + squaring + extra;
}

assert.equal(multiplicationsForPower(8), 3);
assert.equal(multiplicationsForPower(5), 3);
assert.equal(multiplicationsForPower(1), 0);
assert.equal(multiplicationsForPower(0), 0);
assert.equal(multiplicationsForPower(15), 6); // additional test
assert.equal(multiplicationsForPower(1000000000), 41);
console.log('Solution 05: all tests passed');
```

**Approach:** The work for `e` is the work for the half exponent, plus one squaring, plus one more multiplication if `e` is odd. Because only one half is computed, the exponent halves each level and the count grows with log₂ of the exponent, not with the exponent.

**Dry run:** `multiplicationsForPower(15)`.

| Call | half | squaring | extra (odd?) | Returns |
|---|---|---|---|---|
| `(1)` | base | | | 0 |
| `(3)` | 1 | 1 | 1 | 2 |
| `(7)` | 3 | 1 | 1 | 4 |
| `(15)` | 7 | 1 | 1 | 6 |

**Time complexity:** O(log e) calls (`T(e) = T(e/2) + 1`), where `e` is the exponent.

**Space complexity:** O(log e) auxiliary for the stack.

**Edge cases:** Exponents 0 and 1 cost 0. A billion needs only 41 multiplications.

**Additional test:** `15` returns `6`, and a billion returns `41` (both asserted above).

### Solution 06: Cut at the Middle

```js
const assert = require('node:assert/strict');

function cutAtMiddle(items) {
  const size = Math.floor(items.length / 2);
  const left = items.slice(0, size);
  const right = items.slice(size);
  return [left, right];
}

assert.deepEqual(cutAtMiddle([1, 2, 3, 4, 5]), [[1, 2], [3, 4, 5]]);
assert.deepEqual(cutAtMiddle([9]), [[], [9]]);
assert.deepEqual(cutAtMiddle([]), [[], []]);
assert.deepEqual(cutAtMiddle([1, 2, 3, 4]), [[1, 2], [3, 4]]); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Round the half length down to get the left size. Everything after those items goes right, so no item is lost or duplicated for any length. For length 1 the left half is empty and the right half equals the input, so a recursive function that only checks "length 0" would call itself on the same input forever. That is why the base case must cover length 1.

**Dry run:** `[1, 2, 3, 4, 5]`.

| Step | Value |
|---|---|
| `items.length` | 5 |
| `size` (floor of 5 / 2) | 2 |
| `left` (`slice(0, 2)`) | `[1, 2]` |
| `right` (`slice(2)`) | `[3, 4, 5]` |

**Time complexity:** O(n): `slice` copies each item once.

**Space complexity:** O(n) auxiliary for the two new arrays.

**Edge cases:** Empty input gives two empty arrays. One item gives an empty left and the item on the right.

**Additional test:** `[1, 2, 3, 4]` splits evenly (asserted above).

### Solution 07: Word Counts by Halves

```js
const assert = require('node:assert/strict');

function mergeCounts(left, right) {
  const merged = {};
  for (const word in left) {
    merged[word] = left[word];
  }
  for (const word in right) {
    const before = merged[word] === undefined ? 0 : merged[word];
    merged[word] = before + right[word];
  }
  return merged;
}

function wordCountsByHalves(words) {
  function counts(low, high) {
    if (low > high) {
      return {};
    }
    if (low === high) {
      const single = {};
      single[words[low]] = 1;
      return single;
    }
    const middle = Math.floor((low + high) / 2);
    return mergeCounts(counts(low, middle), counts(middle + 1, high));
  }
  return counts(0, words.length - 1);
}

assert.deepEqual(wordCountsByHalves(['a', 'b', 'a']), { a: 2, b: 1 });
assert.deepEqual(wordCountsByHalves([]), {});
assert.deepEqual(wordCountsByHalves(['x']), { x: 1 });
assert.deepEqual(wordCountsByHalves(['no', 'no', 'no', 'no']), { no: 4 }); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** A single word is `{ word: 1 }` and an empty range is `{}`. The combine step copies the left counts into a fresh object, then adds each right count to whatever is already there. The merge never changes the two input objects, so the halves stay valid.

**Dry run:** `['a', 'b', 'a']`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `counts(0, 0)` | | | `{ a: 1 }` |
| `counts(1, 1)` | | | `{ b: 1 }` |
| `counts(1, 2)` | `{ b: 1 }` | `{ a: 1 }` | `{ b: 1, a: 1 }` |
| `counts(0, 2)` | `{ a: 1 }` | `{ b: 1, a: 1 }` | `{ a: 2, b: 1 }` |

**Time complexity:** O(n × d) in the worst case, where `d` is the number of distinct words, because each merge walks two objects with up to `d` keys. With few distinct words this is close to O(n).

**Space complexity:** O(d log n) auxiliary at worst for the objects alive on the stack, plus the O(d) result.

**Edge cases:** Empty array returns `{}`. All words equal returns one key.

**Additional test:** four equal words give `{ no: 4 }` (asserted above).

### Solution 08: Product of a List by Halves

```js
const assert = require('node:assert/strict');

function productByHalves(numbers) {
  function product(low, high) {
    if (low > high) {
      return 1; // empty range: the identity of multiplication
    }
    if (low === high) {
      return numbers[low];
    }
    const middle = Math.floor((low + high) / 2);
    return product(low, middle) * product(middle + 1, high);
  }
  return product(0, numbers.length - 1);
}

assert.equal(productByHalves([2, 3, 4]), 24);
assert.equal(productByHalves([]), 1);
assert.equal(productByHalves([5, 0, 2]), 0);
assert.equal(productByHalves([10, 10, 10]), 1000); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The answer for an empty range must be a value that does not change a product when combined with it: that is 1, just as 0 is the identity for a sum. A single item returns itself; larger pieces multiply their halves' answers. Using the identity for empty input means the function needs no special case in the combine step.

**Dry run:** `[2, 3, 4]`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `product(0, 0)` | | | 2 |
| `product(1, 1)` | | | 3 |
| `product(1, 2)` | 3 | 4 | 12 |
| `product(0, 2)` | 2 | 12 | 24 |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty returns 1. Any zero gives 0. Values stay small by the constraints.

**Additional test:** `[10, 10, 10]` returns `1000` (asserted above).

### Solution 09: Is It Sorted Across the Split

```js
const assert = require('node:assert/strict');

function isSortedByHalves(numbers) {
  function sortedRange(low, high) {
    if (low >= high) {
      return true;
    }
    const middle = Math.floor((low + high) / 2);
    const leftOk = sortedRange(low, middle);
    const rightOk = sortedRange(middle + 1, high);
    const bordersOk = numbers[middle] <= numbers[middle + 1];
    return leftOk && rightOk && bordersOk;
  }
  return sortedRange(0, numbers.length - 1);
}

assert.equal(isSortedByHalves([1, 2, 2, 5]), true);
assert.equal(isSortedByHalves([1, 3, 2, 4]), false);
assert.equal(isSortedByHalves([]), true);
assert.equal(isSortedByHalves([4]), true);
assert.equal(isSortedByHalves([1, 2, 3, 0]), false); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Every pair of neighbours is either inside the left half, inside the right half, or the single pair across the border (`middle` and `middle + 1`). The recursion checks the first two kinds, and `bordersOk` checks the third. Without it `[1, 3, 2, 4]` would wrongly pass.

**Dry run:** `[1, 3, 2, 4]`.

| Call | leftOk | rightOk | border | Returns |
|---|---|---|---|---|
| `sortedRange(0, 1)` | true | true | 1 <= 3 | true |
| `sortedRange(2, 3)` | true | true | 2 <= 4 | true |
| `sortedRange(0, 3)` | true | true | 3 <= 2 is false | false |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1` (the loop form is simpler, but this shows the crossing idea).

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty and one-item arrays return `true` (`low >= high`). Equal neighbours pass.

**Additional test:** `[1, 2, 3, 0]` returns `false` (asserted above).

### Solution 10: Reverse Text by Swapping Halves

```js
const assert = require('node:assert/strict');

function reverseTextByHalves(text) {
  if (text.length <= 1) {
    return text;
  }
  const middle = Math.floor(text.length / 2);
  const left = text.slice(0, middle);
  const right = text.slice(middle);
  return reverseTextByHalves(right) + reverseTextByHalves(left);
}

assert.equal(reverseTextByHalves('abcd'), 'dcba');
assert.equal(reverseTextByHalves('a'), 'a');
assert.equal(reverseTextByHalves(''), '');
assert.equal(reverseTextByHalves('hello'), 'olleh'); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** If the left half reversed is `L'` and the right half reversed is `R'`, the whole text reversed is `R'` followed by `L'`. So the combine step puts the answers in the opposite order. Lengths 0 and 1 are their own reverse. For length 2 or more both halves are strictly shorter, so the recursion ends.

**Dry run:** `'abcd'`.

| Call | left | right | Returns |
|---|---|---|---|
| `('a')` | | | `'a'` |
| `('b')` | | | `'b'` |
| `('ab')` | `'a'` | `'b'` | `'b' + 'a'` = `'ba'` |
| `('cd')` | `'c'` | `'d'` | `'dc'` |
| `('abcd')` | `'ab'` | `'cd'` | `'dc' + 'ba'` = `'dcba'` |

**Time complexity:** O(n log n): each level slices and joins about n characters, over about log₂ n levels. n is the text length.

**Space complexity:** O(n) auxiliary for the copies alive during the calls, and the result.

**Edge cases:** Empty and one-character texts return themselves.

**Additional test:** `'hello'` returns `'olleh'` (asserted above).

### Solution 11: Fix the Split That Never Shrinks

```js
const assert = require('node:assert/strict');

function rangeSum(numbers, low, high) {
  if (low === high) {
    return numbers[low]; // the missing base case
  }
  const middle = Math.floor((low + high) / 2);
  return rangeSum(numbers, low, middle) + rangeSum(numbers, middle + 1, high);
}

assert.equal(rangeSum([1, 2, 3], 0, 2), 6);
assert.equal(rangeSum([4, 6], 1, 1), 6);
assert.equal(rangeSum([4, 6], 0, 1), 10);
assert.equal(rangeSum([9, 1, 1, 1, 9], 1, 3), 3); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** With `low === high` the middle equals `low`, so the left call receives `low..low`, exactly the range it was given. It never shrinks, and the stack overflows. A range of one item is the natural base case: its sum is the item. For two or more items, `middle < high`, so both new ranges are strictly smaller.

**Dry run:** `rangeSum([4, 6], 0, 1)`.

| Call | low..high | Action | Returns |
|---|---|---|---|
| 1 | 0..1 | middle 0, call 0..0 and 1..1 | waits |
| 2 | 0..0 | base case | 4 |
| 3 | 1..1 | base case | 6 |
| 1 again | 0..1 | 4 + 6 | 10 |

**Time complexity:** O(k) for a range of k items (`T(k) = 2T(k/2) + 1`).

**Space complexity:** O(log k) auxiliary for the stack.

**Edge cases:** A one-item range returns the item. Ranges from the middle of the array work because only indexes are used.

**Additional test:** `rangeSum([9, 1, 1, 1, 9], 1, 3)` returns `3` (asserted above).

### Solution 12: Fix the Forgotten Right Half

```js
const assert = require('node:assert/strict');

function tallestOf(heights, low, high) {
  if (low === high) {
    return heights[low];
  }
  const middle = Math.floor((low + high) / 2);
  const leftBest = tallestOf(heights, low, middle);
  const rightBest = tallestOf(heights, middle + 1, high);
  return leftBest > rightBest ? leftBest : rightBest;
}

assert.equal(tallestOf([3, 9, 4], 0, 2), 9);
assert.equal(tallestOf([5, 1, 1, 8], 0, 3), 8);
assert.equal(tallestOf([6], 0, 0), 6);
assert.equal(tallestOf([2, 7, 7, 1], 0, 3), 7); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The buggy code solved the right half and then ignored its answer, so the work was wasted and the result depended only on the leftmost item of each range. The combine step must use both answers: the tallest of the whole is the taller of the two halves' tallest.

**Dry run:** `[3, 9, 4]`.

| Call | leftBest | rightBest | Returns |
|---|---|---|---|
| `(0, 0)` | | | 3 |
| `(1, 1)` | | | 9 |
| `(0, 1)` | 3 | 9 | 9 |
| `(2, 2)` | | | 4 |
| `(0, 2)` | 9 | 4 | 9 |

**Time complexity:** O(n), n being the number of heights.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** One item returns itself. Equal tallest values return that value.

**Additional test:** `[2, 7, 7, 1]` returns `7` (asserted above).

### Solution 13: Cost of Each Level

```js
const assert = require('node:assert/strict');

function costPerLevel(n) {
  const costs = [];
  let pieces = 1;
  let size = n;
  while (size > 1) {
    costs.push(pieces * size);
    pieces *= 2;
    size /= 2;
  }
  return costs;
}

assert.deepEqual(costPerLevel(8), [8, 8, 8]);
assert.deepEqual(costPerLevel(1), []);
assert.deepEqual(costPerLevel(2), [2]);
assert.deepEqual(costPerLevel(16), [16, 16, 16, 16]); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Each level of the call tree has twice as many pieces as the level above, and each piece is half the size, so `pieces * size` stays at `n`. We stop when the pieces have size 1, because those are base cases. The number of entries is log₂ n, which is why merge-style algorithms cost n log n.

**Dry run:** `costPerLevel(8)`.

| Step | pieces | size | pushed | costs |
|---|---|---|---|---|
| start | 1 | 8 | | [] |
| level 0 | 1 | 8 | 8 | [8] |
| level 1 | 2 | 4 | 8 | [8, 8] |
| level 2 | 4 | 2 | 8 | [8, 8, 8] |
| end | 8 | 1 | | loop stops |

**Time complexity:** O(log n), one loop pass per level.

**Space complexity:** O(log n) for the returned array.

**Edge cases:** `n = 1` returns `[]`. `n = 2` returns one level.

**Additional test:** `costPerLevel(16)` returns four 16s (asserted above).

### Solution 14: Total Work for Two Halves

```js
const assert = require('node:assert/strict');

function workTwoHalves(n) {
  if (n === 1) {
    return 0;
  }
  return 2 * workTwoHalves(n / 2) + n;
}

assert.equal(workTwoHalves(8), 24);
assert.equal(workTwoHalves(1), 0);
assert.equal(workTwoHalves(2), 2);
assert.equal(workTwoHalves(1024), 10240); // additional test: 1024 * 10 levels
console.log('Solution 14: all tests passed');
```

**Approach:** The code is the formula. Both halves cost the same, so one recursive call doubled stands for both. The result equals `n * log₂ n`: `n` per level, and log₂ n levels. That is why merge sort and the divide and conquer maximum subarray are O(n log n).

**Dry run:** `workTwoHalves(8)`.

| Call | n | Returns |
|---|---|---|
| 1 | 8 | waits for call 2 |
| 2 | 4 | waits for call 3 |
| 3 | 2 | waits for call 4 |
| 4 | 1 | 0 |
| back in 3 | 2 | 2 * 0 + 2 = 2 |
| back in 2, then 1 | 4, 8 | 2 * 2 + 4 = 8, then 2 * 8 + 8 = 24 |

**Time complexity:** O(log n) calls to evaluate the formula.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** `n = 1` returns 0; powers of two only.

**Additional test:** `workTwoHalves(1024)` returns `10240` (asserted above).

### Solution 15: Total Work for One Half

```js
const assert = require('node:assert/strict');

function workOneHalf(n) {
  if (n === 1) {
    return 0;
  }
  return n + workOneHalf(Math.floor(n / 2));
}

assert.equal(workOneHalf(8), 14);
assert.equal(workOneHalf(10), 17);
assert.equal(workOneHalf(1), 0);
assert.ok(workOneHalf(1000000) < 2 * 1000000); // additional test: always below 2n
console.log('Solution 15: all tests passed');
```

**Approach:** Each pass costs the current size, then the size halves: `n + n/2 + n/4 + ...`. This geometric series stays below `2n`, so the whole is O(n), cheaper than the O(n log n) of two halves. This is why quickselect with good pivots finds one item in linear time, while sorting everything costs more.

**Dry run:** `workOneHalf(10)`.

| Call | n | Returns |
|---|---|---|
| 1 | 10 | waits |
| 2 | 5 | waits |
| 3 | 2 | waits |
| 4 | 1 | 0 |
| back in 3 | 2 | 2 + 0 = 2 |
| back in 2, then 1 | 5, 10 | 5 + 2 = 7, then 10 + 7 = 17 |

**Time complexity:** O(log n) calls to evaluate; the value it computes is below 2n.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** 1 returns 0. Odd sizes round down.

**Additional test:** `workOneHalf(1000000)` is below `2000000` (asserted above).

### Solution 16: Power with a Negative Exponent

```js
const assert = require('node:assert/strict');

function powerSigned(base, exponent) {
  function positivePower(power) {
    if (power === 0) {
      return 1;
    }
    const half = positivePower(Math.floor(power / 2));
    if (power % 2 === 0) {
      return half * half;
    }
    return half * half * base;
  }

  if (exponent < 0) {
    return 1 / positivePower(-exponent);
  }
  return positivePower(exponent);
}

assert.equal(powerSigned(2, 10), 1024);
assert.equal(powerSigned(2, -3), 0.125);
assert.equal(powerSigned(5, 0), 1);
assert.equal(powerSigned(-2, 3), -8);
assert.equal(powerSigned(10, -2), 0.01); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** `base^e = (base^(e/2))^2` for even `e`, with one extra `base` when `e` is odd. The half is stored in a variable, so there is one recursive call per level. A negative exponent means `1 / base^|e|`, handled once at the end so the helper only sees non-negative exponents.

**Dry run:** `powerSigned(2, -3)`.

| Step | Call | Value |
|---|---|---|
| 1 | `positivePower(3)` | needs `positivePower(1)` |
| 2 | `positivePower(1)` | needs `positivePower(0)` |
| 3 | `positivePower(0)` | 1 |
| 4 | back in `(1)` | 1 * 1 * 2 = 2 |
| 5 | back in `(3)` | 2 * 2 * 2 = 8 |
| 6 | reciprocal | 1 / 8 = 0.125 |

**Time complexity:** O(log |e|) multiplications, e being the exponent.

**Space complexity:** O(log |e|) auxiliary for the stack.

**Edge cases:** Exponent 0 returns 1. Negative bases work through the odd rule. Floating point results may not be exact for other bases.

**Additional test:** `powerSigned(10, -2)` returns `0.01` (asserted above).

### Solution 17: Closest to Zero by Halves

```js
const assert = require('node:assert/strict');

function closestToZeroByHalves(numbers) {
  function closest(low, high) {
    if (low === high) {
      return numbers[low];
    }
    const middle = Math.floor((low + high) / 2);
    const leftBest = closest(low, middle);
    const rightBest = closest(middle + 1, high);
    const leftDistance = Math.abs(leftBest);
    const rightDistance = Math.abs(rightBest);
    if (leftDistance === rightDistance) {
      return Math.max(leftBest, rightBest);
    }
    return leftDistance < rightDistance ? leftBest : rightBest;
  }
  return closest(0, numbers.length - 1);
}

assert.equal(closestToZeroByHalves([4, -2, 7, -1, 3]), -1);
assert.equal(closestToZeroByHalves([-3, 3]), 3);
assert.equal(closestToZeroByHalves([8]), 8);
assert.equal(closestToZeroByHalves([0, -4]), 0); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** Each half returns its winner. The parent compares absolute values and keeps the smaller; on a tie, `Math.max` keeps the positive value (or zero). The tie rule matters because the two halves cannot see each other, so the parent must apply the rule consistently.

**Dry run:** `[4, -2, 7, -1]`.

| Call | leftBest | rightBest | Returns |
|---|---|---|---|
| `(0, 1)` | 4 | -2 | -2 (2 < 4) |
| `(2, 3)` | 7 | -1 | -1 |
| `(0, 3)` | -2 | -1 | -1 (1 < 2) |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** One item returns itself. `-3` and `3` return 3. Zero always wins.

**Additional test:** `[0, -4]` returns `0` (asserted above).

### Solution 18: Count Rising Neighbours

```js
const assert = require('node:assert/strict');

function countRisingByHalves(numbers) {
  function count(low, high) {
    if (low >= high) {
      return 0; // fewer than two items: no pairs
    }
    const middle = Math.floor((low + high) / 2);
    const borderRises = numbers[middle] < numbers[middle + 1] ? 1 : 0;
    return count(low, middle) + count(middle + 1, high) + borderRises;
  }
  return count(0, numbers.length - 1);
}

assert.equal(countRisingByHalves([1, 3, 2, 4]), 2);
assert.equal(countRisingByHalves([5, 4, 3]), 0);
assert.equal(countRisingByHalves([]), 0);
assert.equal(countRisingByHalves([7]), 0);
assert.equal(countRisingByHalves([1, 2, 3, 4, 5]), 4); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** There are `high - low` neighbour pairs in a range. Those inside `low..middle` and inside `middle + 1..high` are counted by the recursive calls. One pair, `(middle, middle + 1)`, is in neither half, so the combine step counts it. Forgetting it undercounts by one at every split.

**Dry run:** `[1, 3, 2, 4]`.

| Call | border pair | Left | Right | Returns |
|---|---|---|---|---|
| `(0, 1)` | 1 < 3 yes | 0 | 0 | 1 |
| `(2, 3)` | 2 < 4 yes | 0 | 0 | 1 |
| `(0, 3)` | 3 < 2 no | 1 | 1 | 2 |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty and one-item arrays return 0. Equal neighbours do not rise.

**Additional test:** `[1, 2, 3, 4, 5]` returns `4` (asserted above).

### Solution 19: Best Sum Crossing the Middle

```js
const assert = require('node:assert/strict');

function bestSumCrossing(numbers, low, middle, high) {
  let running = 0;
  let bestLeft = -Infinity;
  for (let index = middle; index >= low; index -= 1) {
    running += numbers[index];
    if (running > bestLeft) {
      bestLeft = running;
    }
  }

  running = 0;
  let bestRight = -Infinity;
  for (let index = middle + 1; index <= high; index += 1) {
    running += numbers[index];
    if (running > bestRight) {
      bestRight = running;
    }
  }
  return bestLeft + bestRight;
}

const sample = [-2, 1, -3, 4, -1, 2, 1, -5, 4];
assert.equal(bestSumCrossing(sample, 0, 4, 8), 6);
assert.equal(bestSumCrossing([2, -5, 3], 0, 1, 2), 0);
assert.equal(bestSumCrossing([-1, -2], 0, 0, 1), -3);
assert.equal(bestSumCrossing([1, 2, 3, 4], 0, 1, 3), 10); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** A crossing stretch is a left part that ends at `middle` plus a right part that starts at `middle + 1`. The two parts are chosen independently, so the best total is the best left part plus the best right part. Walking away from the middle and recording the best running total finds each in one pass. Starting the best values at `-Infinity` makes all-negative ranges work.

**Dry run:** `[2, -5, 3]`, `low 0, middle 1, high 2`.

| Walk | index | running | best |
|---|---|---|---|
| left | 1 | -5 | -5 |
| left | 0 | -3 | -3 |
| right | 2 | 3 | 3 |

Result: -3 + 3 = 0.

**Time complexity:** O(k) for a range of k items, one pass over each side.

**Space complexity:** O(1) auxiliary.

**Edge cases:** All-negative input returns the least negative combination of the two forced items. A minimum range of two items works.

**Additional test:** `[1, 2, 3, 4]` with middle 1 returns `10` (asserted above).

### Solution 20: Longest Word by Halves

```js
const assert = require('node:assert/strict');

function longestWordByHalves(words) {
  function longest(low, high) {
    if (low === high) {
      return words[low];
    }
    const middle = Math.floor((low + high) / 2);
    const leftBest = longest(low, middle);
    const rightBest = longest(middle + 1, high);
    return rightBest.length > leftBest.length ? rightBest : leftBest;
  }
  return longest(0, words.length - 1);
}

assert.equal(longestWordByHalves(['pear', 'fig', 'banana', 'apple']), 'banana');
assert.equal(longestWordByHalves(['ab', 'cd']), 'ab');
assert.equal(longestWordByHalves(['x']), 'x');
assert.equal(longestWordByHalves(['aa', 'bb', 'cc', 'dd', 'ee']), 'aa'); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Every piece returns its longest word, preferring the leftmost on ties. Because the left half covers earlier positions, the parent keeps the left answer unless the right one is strictly longer. By induction each level preserves the "leftmost longest" property.

**Dry run:** `['ab', 'cd', 'efg']`.

| Call | leftBest | rightBest | Returns |
|---|---|---|---|
| `(0, 0)` | | | `'ab'` |
| `(1, 1)` | | | `'cd'` |
| `(2, 2)` | | | `'efg'` |
| `(0, 1)` | `'ab'` | `'cd'` | `'ab'` (tie) |
| `(0, 2)` | `'ab'` | `'efg'` | `'efg'` |

With three items `middle` is 1, so `(0, 2)` first calls `(0, 1)` and `(2, 2)`.

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** One word returns itself. All equal lengths return the first word.

**Additional test:** five two-letter words return `'aa'` (asserted above).

### Solution 21: Common Prefix of Many Words

```js
const assert = require('node:assert/strict');

function prefixOfTwo(first, second) {
  let length = 0;
  while (length < first.length && length < second.length && first[length] === second[length]) {
    length += 1;
  }
  return first.slice(0, length);
}

function commonPrefixByHalves(words) {
  if (words.length === 0) {
    return '';
  }
  function prefix(low, high) {
    if (low === high) {
      return words[low];
    }
    const middle = Math.floor((low + high) / 2);
    return prefixOfTwo(prefix(low, middle), prefix(middle + 1, high));
  }
  return prefix(0, words.length - 1);
}

assert.equal(commonPrefixByHalves(['flower', 'flow', 'flight']), 'fl');
assert.equal(commonPrefixByHalves(['dog', 'car']), '');
assert.equal(commonPrefixByHalves(['solo']), 'solo');
assert.equal(commonPrefixByHalves([]), '');
assert.equal(commonPrefixByHalves(['ab', 'abc', 'abcd', 'ab']), 'ab'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Any prefix shared by all words is shared by the words of each half, so it is also a prefix of both halves' answers. The longest such prefix is therefore the common prefix of the two answers, which `prefixOfTwo` finds by walking letters until they differ. One word is its own prefix.

**Dry run:** `['flower', 'flow', 'flight']`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `prefix(0, 0)` | | | `'flower'` |
| `prefix(1, 1)` | | | `'flow'` |
| `prefix(0, 1)` | `'flower'` | `'flow'` | `'flow'` |
| `prefix(2, 2)` | | | `'flight'` |
| `prefix(0, 2)` | `'flow'` | `'flight'` | `'fl'` |

**Time complexity:** O(S), where S is the total number of letters: each level compares at most the length of the shortest prefix per pair.

**Space complexity:** O(log n + L) auxiliary: stack depth plus the prefix strings, L being the longest word.

**Edge cases:** Empty array returns `''`. A single word returns itself. No shared first letter returns `''`.

**Additional test:** `['ab', 'abc', 'abcd', 'ab']` returns `'ab'` (asserted above).

### Solution 22: Maximum Subarray Sum by Halves

```js
const assert = require('node:assert/strict');

function maxSubarrayByHalves(numbers) {
  function best(low, high) {
    if (low === high) {
      return numbers[low];
    }
    const middle = Math.floor((low + high) / 2);
    const leftBest = best(low, middle);
    const rightBest = best(middle + 1, high);

    let running = 0;
    let reachLeft = -Infinity;
    for (let index = middle; index >= low; index -= 1) {
      running += numbers[index];
      reachLeft = Math.max(reachLeft, running);
    }
    running = 0;
    let reachRight = -Infinity;
    for (let index = middle + 1; index <= high; index += 1) {
      running += numbers[index];
      reachRight = Math.max(reachRight, running);
    }
    return Math.max(leftBest, rightBest, reachLeft + reachRight);
  }
  return best(0, numbers.length - 1);
}

assert.equal(maxSubarrayByHalves([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6);
assert.equal(maxSubarrayByHalves([-3, -1, -2]), -1);
assert.equal(maxSubarrayByHalves([5]), 5);
assert.equal(maxSubarrayByHalves([5, -1, 5]), 9); // additional test: only the crossing case finds 9
console.log('Solution 22: all tests passed');
```

**Approach:** Every stretch lies in the left half, in the right half, or contains both `numbers[middle]` and `numbers[middle + 1]`. Recursion answers the first two. For the third, the best left part must end at `middle` and the best right part must start at `middle + 1`; they are chosen independently and added.

**Dry run:** `[2, -1, 3]`.

| Call | leftBest | rightBest | crossing | Returns |
|---|---|---|---|---|
| `best(0, 0)` | | | | 2 |
| `best(1, 1)` | | | | -1 |
| `best(0, 1)` | 2 | -1 | 2 + -1 = 1 | 2 |
| `best(2, 2)` | | | | 3 |
| `best(0, 2)` | 2 | 3 | 1 + 3 = 4 | 4 |

**Time complexity:** O(n log n): `T(n) = 2T(n/2) + n`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** All-negative input returns the largest single item. One item returns itself.

**Additional test:** `[5, -1, 5]` returns `9` (asserted above).

### Solution 23: Majority Element by Halves

```js
const assert = require('node:assert/strict');

function majorityByHalves(numbers) {
  function countIn(value, low, high) {
    let count = 0;
    for (let index = low; index <= high; index += 1) {
      if (numbers[index] === value) {
        count += 1;
      }
    }
    return count;
  }

  function majority(low, high) {
    if (low > high) {
      return null;
    }
    if (low === high) {
      return numbers[low];
    }
    const middle = Math.floor((low + high) / 2);
    const leftCandidate = majority(low, middle);
    const rightCandidate = majority(middle + 1, high);
    const size = high - low + 1;
    if (leftCandidate !== null && countIn(leftCandidate, low, high) * 2 > size) {
      return leftCandidate;
    }
    if (rightCandidate !== null && countIn(rightCandidate, low, high) * 2 > size) {
      return rightCandidate;
    }
    return null;
  }
  return majority(0, numbers.length - 1);
}

assert.equal(majorityByHalves([2, 2, 1, 1, 2, 2, 3]), 2);
assert.equal(majorityByHalves([1, 2, 3]), null);
assert.equal(majorityByHalves([]), null);
assert.equal(majorityByHalves([4]), 4);
assert.equal(majorityByHalves([1, 1, 2, 2]), null); // additional test: a tie is not a majority
console.log('Solution 23: all tests passed');
```

**Approach:** A majority of the whole range holds more than half of the items, so it must hold more than half of at least one half (otherwise it would have at most half in both). So the answer is one of the two candidates. Count each candidate over the **whole** range and keep one whose count is above half.

**Dry run:** `[1, 2, 2]`.

| Call | Candidates | Counts over the range | Returns |
|---|---|---|---|
| `(0, 0)` | | | 1 |
| `(1, 1)` | | | 2 |
| `(0, 1)` | 1 and 2 | 1 of 2, 1 of 2 (not above half) | null |
| `(2, 2)` | | | 2 |
| `(0, 2)` | null and 2 | 2 of 3 for the value 2 | 2 |

**Time complexity:** O(n log n): `T(n) = 2T(n/2) + n` because verifying candidates scans the range.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty returns `null`. An exact tie such as `[1, 1, 2, 2]` has no majority.

**Additional test:** `[1, 1, 2, 2]` returns `null` (asserted above).

### Solution 24: Is the Grid One Color

```js
const assert = require('node:assert/strict');

function isGridOneColor(grid) {
  function splitRange(first, last) {
    if (first === last) {
      return [[first, last]];
    }
    const middle = Math.floor((first + last) / 2);
    return [[first, middle], [middle + 1, last]];
  }

  // Returns the single color of the block, or null when the block is mixed.
  function color(top, bottom, left, right) {
    if (top === bottom && left === right) {
      return grid[top][left];
    }
    const rowRanges = splitRange(top, bottom);
    const columnRanges = splitRange(left, right);
    let shared = null;
    for (const rows of rowRanges) {
      for (const columns of columnRanges) {
        const found = color(rows[0], rows[1], columns[0], columns[1]);
        if (found === null || (shared !== null && found !== shared)) {
          return null;
        }
        shared = found;
      }
    }
    return shared;
  }
  return color(0, grid.length - 1, 0, grid[0].length - 1) !== null;
}

assert.equal(isGridOneColor([[1, 1], [1, 1]]), true);
assert.equal(isGridOneColor([[1, 1], [1, 0]]), false);
assert.equal(isGridOneColor([[5]]), true);
assert.equal(isGridOneColor([[2, 2, 2]]), true);
assert.equal(isGridOneColor([[7], [7], [8]]), false); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Splitting both rows and columns gives up to four blocks; a single row or column is not split in that direction. A block returns its color or `null` when mixed, and the parent is one color only if every block is one color and the colors match. A one-cell block is the base case.

**Dry run:** `[[1, 1], [1, 0]]`.

| Block (rows, columns) | Returns |
|---|---|
| (0..0, 0..0) | 1 |
| (0..0, 1..1) | 1 |
| (1..1, 0..0) | 1 |
| (1..1, 1..1) | 0 (differs from shared 1, so the parent returns null) |
| whole grid (0..1, 0..1) | null, so `false` |

**Time complexity:** O(r × c) in the worst case, one call per cell plus the internal blocks (`T(N) = 4T(N/4) + 1`, N cells). It stops early on a mismatch.

**Space complexity:** O(log(r) + log(c)) auxiliary stack depth; the small range arrays are discarded after each call.

**Edge cases:** A one-cell grid is one color. A single row or column splits only one way.

**Additional test:** `[[7], [7], [8]]` returns `false` (asserted above).

### Solution 25: Balanced Tree From Sorted Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function sortedToBalancedTree(sortedValues) {
  function build(low, high) {
    if (low > high) {
      return null;
    }
    const middle = Math.floor((low + high) / 2);
    const left = build(low, middle - 1);
    const right = build(middle + 1, high);
    return new TreeNode(sortedValues[middle], left, right);
  }
  return build(0, sortedValues.length - 1);
}

function preorder(node) {
  if (node === null) {
    return [];
  }
  return [node.value].concat(preorder(node.left), preorder(node.right));
}

function height(node) {
  return node === null ? 0 : 1 + Math.max(height(node.left), height(node.right));
}

assert.deepEqual(preorder(sortedToBalancedTree([1, 2, 3, 4, 5, 6, 7])), [4, 2, 1, 3, 6, 5, 7]);
assert.deepEqual(preorder(sortedToBalancedTree([1, 2, 3, 4])), [2, 1, 3, 4]);
assert.equal(sortedToBalancedTree([]), null);
assert.equal(height(sortedToBalancedTree([1, 2, 3, 4, 5, 6, 7])), 3);
assert.equal(height(sortedToBalancedTree([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])), 4); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** The middle value has about the same number of values before and after it, and all smaller values belong to its left subtree because the input is sorted, so the result is a valid search tree. Each subtree is built the same way from its sub-range. Halving every time keeps the height at about log₂ n.

**Dry run:** `[1, 2, 3, 4]`.

| Call | low..high | middle | Root | Result |
|---|---|---|---|---|
| `build(0, 3)` | 0..3 | 1 | 2 | builds left, right |
| `build(0, 0)` | 0..0 | 0 | 1 | leaf 1 |
| `build(2, 3)` | 2..3 | 2 | 3 | left null, right `build(3, 3)` |
| `build(3, 3)` | 3..3 | 3 | 4 | leaf 4 |
| preorder | | | | `[2, 1, 3, 4]` |

**Time complexity:** O(n): one node is created per value.

**Space complexity:** O(log n) auxiliary for the stack; the tree itself is O(n) output.

**Edge cases:** Empty input returns `null`. One value gives one node.

**Additional test:** ten values give a tree of height 4 (asserted above).

### Solution 26: Is Height Balanced

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isHeightBalanced(root) {
  // Returns the height of the subtree, or -1 when some part of it is unbalanced.
  function height(node) {
    if (node === null) {
      return 0;
    }
    const leftHeight = height(node.left);
    const rightHeight = height(node.right);
    if (leftHeight === -1 || rightHeight === -1) {
      return -1;
    }
    if (Math.abs(leftHeight - rightHeight) > 1) {
      return -1;
    }
    return 1 + Math.max(leftHeight, rightHeight);
  }
  return height(root) !== -1;
}

const small = new TreeNode(1, new TreeNode(2), new TreeNode(3));
const leaning = new TreeNode(1, new TreeNode(2, new TreeNode(3)));
assert.equal(isHeightBalanced(small), true);
assert.equal(isHeightBalanced(leaning), false);
assert.equal(isHeightBalanced(null), true);
const deepInside = new TreeNode(1, new TreeNode(2, new TreeNode(4, new TreeNode(5))), new TreeNode(3, new TreeNode(6), new TreeNode(7)));
assert.equal(isHeightBalanced(deepInside), false); // additional test: the problem is below the root
console.log('Solution 26: all tests passed');
```

**Approach:** The height of a node is `1 + max(children heights)`, which is why the helper is a divide and conquer over the two subtrees. Use `-1` as a failure marker that travels upward, so each node is visited once. Computing a separate height for every node would revisit nodes many times and cost O(n²) on a skinny tree.

**Dry run:** the `leaning` tree `1 -> 2 -> 3` (all left).

| Call | leftHeight | rightHeight | Returns |
|---|---|---|---|
| `height(3)` | 0 | 0 | 1 |
| `height(2)` | 1 | 0 | 2 |
| `height(1)` | 2 | 0 | -1 (difference 2) |

**Time complexity:** O(n): every node is visited once, n being the number of nodes.

**Space complexity:** O(h) auxiliary for the stack, h being the tree height (O(log n) for balanced, O(n) for a chain).

**Edge cases:** An empty tree is balanced. A single node is balanced.

**Additional test:** a tree whose left side is lopsided below the root returns `false` (asserted above).

### Solution 27: Longest Run of Ones by Halves

```js
const assert = require('node:assert/strict');

function longestOnesByHalves(bits) {
  if (bits.length === 0) {
    return 0;
  }
  function summary(low, high) {
    if (low === high) {
      const one = bits[low];
      return { size: 1, prefix: one, suffix: one, best: one };
    }
    const middle = Math.floor((low + high) / 2);
    const left = summary(low, middle);
    const right = summary(middle + 1, high);
    return {
      size: left.size + right.size,
      prefix: left.prefix === left.size ? left.size + right.prefix : left.prefix,
      suffix: right.suffix === right.size ? right.size + left.suffix : right.suffix,
      best: Math.max(left.best, right.best, left.suffix + right.prefix),
    };
  }
  return summary(0, bits.length - 1).best;
}

assert.equal(longestOnesByHalves([1, 1, 0, 1, 1, 1]), 3);
assert.equal(longestOnesByHalves([0, 0]), 0);
assert.equal(longestOnesByHalves([]), 0);
assert.equal(longestOnesByHalves([1, 1, 1, 1]), 4);
assert.equal(longestOnesByHalves([1, 0, 1, 1, 0, 1, 1, 1, 0]), 3); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** A run that crosses the border is the ones ending the left half plus the ones starting the right half, so each piece reports its `prefix` and `suffix` as well as its `best`. A prefix grows into the right half only when the left half is all ones (`prefix === size`), and symmetrically for the suffix. The combine step is O(1).

**Dry run:** `[1, 1, 0, 1]`.

| Call | left summary | right summary | Returns (size, prefix, suffix, best) |
|---|---|---|---|
| `(0, 1)` | 1,1,1,1 | 1,1,1,1 | 2, 2, 2, 2 |
| `(2, 3)` | 1,0,0,0 | 1,1,1,1 | 2, 0, 1, 1 |
| `(0, 3)` | 2,2,2,2 | 2,0,1,1 | 4, 2, 1, 2 |

**Time complexity:** O(n): `T(n) = 2T(n/2) + 1`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** Empty input returns 0. All zeros return 0. All ones return the length.

**Additional test:** `[1, 0, 1, 1, 0, 1, 1, 1, 0]` returns `3` (asserted above).

### Solution 28: Tree Tilt

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function treeTilt(root) {
  let total = 0;
  function sumOf(node) {
    if (node === null) {
      return 0;
    }
    const leftSum = sumOf(node.left);
    const rightSum = sumOf(node.right);
    total += Math.abs(leftSum - rightSum);
    return node.value + leftSum + rightSum;
  }
  sumOf(root);
  return total;
}

assert.equal(treeTilt(new TreeNode(1, new TreeNode(2), new TreeNode(3))), 1);
assert.equal(treeTilt(null), 0);
assert.equal(treeTilt(new TreeNode(4)), 0);
const bigger = new TreeNode(4, new TreeNode(2, new TreeNode(3), new TreeNode(5)), new TreeNode(9, null, new TreeNode(7)));
assert.equal(treeTilt(bigger), 15); // additional test: see the dry run
console.log('Solution 28: all tests passed');
```

**Approach:** The tilt of a node needs the sums of both subtrees, and the parent needs the sum of this subtree. One function does both jobs: it returns the subtree sum and adds the node's tilt to `total`. Computing sums separately for every node would be O(n²) on a chain.

**Dry run:** the `bigger` tree.

| Node | leftSum | rightSum | Tilt added | Returns |
|---|---|---|---|---|
| 3 (leaf) | 0 | 0 | 0 | 3 |
| 5 (leaf) | 0 | 0 | 0 | 5 |
| 2 | 3 | 5 | 2 | 10 |
| 7 (leaf) | 0 | 0 | 0 | 7 |
| 9 | 0 | 7 | 7 | 16 |
| 4 (root) | 10 | 16 | 6 | 30 |

The total is 0 + 0 + 2 + 0 + 7 + 6 = 15.

**Time complexity:** O(n), each node visited once.

**Space complexity:** O(h) auxiliary stack, h being the tree height.

**Edge cases:** Empty tree returns 0. A single node has tilt 0.

**Additional test:** the `bigger` tree returns `15` (asserted above).

### Solution 29: Merge Two Trees by Adding

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function mergeTreesByAdding(first, second) {
  if (first === null) {
    return second;
  }
  if (second === null) {
    return first;
  }
  const left = mergeTreesByAdding(first.left, second.left);
  const right = mergeTreesByAdding(first.right, second.right);
  return new TreeNode(first.value + second.value, left, right);
}

function preorder(node) {
  if (node === null) {
    return [];
  }
  return [node.value].concat(preorder(node.left), preorder(node.right));
}

const first = new TreeNode(1, new TreeNode(3, new TreeNode(5)), new TreeNode(2));
const second = new TreeNode(2, new TreeNode(1, null, new TreeNode(4)), new TreeNode(3, null, new TreeNode(7)));
assert.deepEqual(preorder(mergeTreesByAdding(first, second)), [3, 4, 5, 4, 5, 7]);
assert.equal(mergeTreesByAdding(null, null), null);
assert.deepEqual(preorder(mergeTreesByAdding(new TreeNode(6), null)), [6]);
assert.deepEqual(preorder(first), [1, 3, 5, 2]); // additional test: inputs are unchanged
console.log('Solution 29: all tests passed');
```

**Approach:** Split both trees at the same time: the left subtrees of the two roots form one sub-problem, and the right subtrees another. If one side is empty the answer is the other side unchanged. The new node is created only when both exist, so the input trees are never modified (parts of them are shared with the result).

**Dry run:** the roots `1` and `2`.

| Call | first | second | Returns |
|---|---|---|---|
| left grandchildren | 5 | null | the node 5 |
| left children | 3 | 1 | node 4 (left 5, right from `null` + 4 = node 4) |
| right children | 2 | 3 | node 5 (right from `null` + 7 = node 7) |
| roots | 1 | 2 | node 3 with the two merged children |

**Time complexity:** O(min(n, m)) calls that create nodes, n and m being the tree sizes.

**Space complexity:** O(h) auxiliary stack, plus the new nodes in the output.

**Edge cases:** Both `null` returns `null`. One `null` returns the other tree.

**Additional test:** the first input still has preorder `[1, 3, 5, 2]` afterwards (asserted above).

### Solution 30: Count Univalue Subtrees

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countUnivalueSubtrees(root) {
  let count = 0;
  function isUnivalue(node) {
    if (node === null) {
      return true;
    }
    const leftOk = isUnivalue(node.left);
    const rightOk = isUnivalue(node.right);
    let sameAsChildren = leftOk && rightOk;
    if (node.left !== null && node.left.value !== node.value) {
      sameAsChildren = false;
    }
    if (node.right !== null && node.right.value !== node.value) {
      sameAsChildren = false;
    }
    if (sameAsChildren) {
      count += 1;
    }
    return sameAsChildren;
  }
  isUnivalue(root);
  return count;
}

const tree = new TreeNode(5, new TreeNode(1, new TreeNode(5), new TreeNode(5)), new TreeNode(5, null, new TreeNode(5)));
assert.equal(countUnivalueSubtrees(tree), 4);
assert.equal(countUnivalueSubtrees(null), 0);
assert.equal(countUnivalueSubtrees(new TreeNode(3)), 1);
assert.equal(countUnivalueSubtrees(new TreeNode(2, new TreeNode(2), new TreeNode(2))), 3); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** A subtree is univalue when both child subtrees are univalue and each existing child holds the node's own value. The two recursive calls are made first and stored in variables, so every node is still visited even when one side fails: skipping a call would miss univalue subtrees below it. Each success adds 1 to `count`.

**Dry run:** the sample tree.

| Node | leftOk | rightOk | Values match | Counted | Returns |
|---|---|---|---|---|---|
| left-left leaf 5 | true | true | yes | 1 | true |
| left-right leaf 5 | true | true | yes | 2 | true |
| node 1 | true | true | no (5 is not 1) | | false |
| right-right leaf 5 | true | true | yes | 3 | true |
| right node 5 | true | true | yes | 4 | true |
| root 5 | false | true | | | false |

**Time complexity:** O(n), each node visited once.

**Space complexity:** O(h) auxiliary stack, h being the tree height.

**Edge cases:** Empty tree returns 0. Every leaf counts as one.

**Additional test:** `2(2, 2)` returns `3` (asserted above).

### Solution 31: Count Out-of-Order Pairs

```js
const assert = require('node:assert/strict');

function countOutOfOrderPairs(numbers) {
  // Returns the sorted copy of numbers[low..high] and its inversion count.
  function sortCount(low, high) {
    if (low > high) {
      return { sorted: [], count: 0 };
    }
    if (low === high) {
      return { sorted: [numbers[low]], count: 0 };
    }
    const middle = Math.floor((low + high) / 2);
    const left = sortCount(low, middle);
    const right = sortCount(middle + 1, high);

    const merged = [];
    let count = left.count + right.count;
    let i = 0;
    let j = 0;
    while (i < left.sorted.length && j < right.sorted.length) {
      if (left.sorted[i] <= right.sorted[j]) {
        merged.push(left.sorted[i]);
        i += 1;
      } else {
        merged.push(right.sorted[j]);
        j += 1;
        count += left.sorted.length - i; // jumps over every left item still waiting
      }
    }
    while (i < left.sorted.length) {
      merged.push(left.sorted[i]);
      i += 1;
    }
    while (j < right.sorted.length) {
      merged.push(right.sorted[j]);
      j += 1;
    }
    return { sorted: merged, count };
  }
  return sortCount(0, numbers.length - 1).count;
}

assert.equal(countOutOfOrderPairs([2, 4, 1, 3, 5]), 3);
assert.equal(countOutOfOrderPairs([3, 2, 1]), 3);
assert.equal(countOutOfOrderPairs([]), 0);
assert.equal(countOutOfOrderPairs([1, 1, 1]), 0); // equal items are not inversions
const input = [5, 4, 3, 2, 1]; // additional test
assert.equal(countOutOfOrderPairs(input), 10);
assert.deepEqual(input, [5, 4, 3, 2, 1]);
console.log('Solution 31: all tests passed');
```

**Approach:** Every inversion is inside the left half, inside the right half, or across them. The first two come from recursion. For the crossing ones, both halves arrive sorted, so when `right[j]` is smaller than `left[i]` it is smaller than **all** left items from `i` onward, and `left.length - i` crossing pairs are counted at once. Taking the left item on ties keeps equal items from counting.

**Dry run:** `[3, 1, 2]`.

| Step | left sorted | right sorted | Action | count |
|---|---|---|---|---|
| halves `[3]`, `[1]` | [3] | [1] | 1 < 3: take 1, add 1 | 1 |
| leftover | [3] | [] | take 3 | 1 |
| halves `[1, 3]`, `[2]` | [1, 3] | [2] | 1 <= 2: take 1 | 1 |
| next | [3] at i = 1 | [2] | 2 < 3: take 2, add 2 - 1 | 2 |
| leftover 3 | | | take 3 | 2 |

**Time complexity:** O(n log n): `T(n) = 2T(n/2) + n`.

**Space complexity:** O(n) auxiliary for the merged arrays (O(n) alive at once per level path, plus O(log n) stack).

**Edge cases:** Empty and one-item arrays give 0. Duplicates are not counted. The input is never changed.

**Additional test:** `[5, 4, 3, 2, 1]` has 10 inversions (asserted above).

### Solution 32: Cutoff for the Top k

```js
const assert = require('node:assert/strict');

function cutoffForTopK(scores, k) {
  const items = scores.slice();
  const target = items.length - k; // index in ascending order
  let low = 0;
  let high = items.length - 1;

  while (true) {
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan += 1) {
      if (items[scan] < pivot) {
        const held = items[scan];
        items[scan] = items[boundary];
        items[boundary] = held;
        boundary += 1;
      }
    }
    const pivotHeld = items[boundary];
    items[boundary] = items[high];
    items[high] = pivotHeld;

    if (boundary === target) {
      return items[boundary];
    }
    if (target < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
}

assert.equal(cutoffForTopK([9, 4, 7, 1, 8, 3, 6], 2), 8);
assert.equal(cutoffForTopK([5, 5, 5], 3), 5);
assert.equal(cutoffForTopK([4], 1), 4);
const data = [9, 4, 7, 1, 8, 3, 6, 5, 5, 2]; // additional test: compare with a sorted copy
const descending = data.slice().sort((a, b) => b - a);
for (let k = 1; k <= data.length; k += 1) {
  assert.equal(cutoffForTopK(data, k), descending[k - 1]);
}
assert.deepEqual(data, [9, 4, 7, 1, 8, 3, 6, 5, 5, 2]);
console.log('Solution 32: all tests passed');
```

**Approach:** The k-th largest sits at index `n - k` when sorted ascending. A partition places the pivot at its final index; if that is the target we are done, and otherwise the target is on one side only, so the other side is discarded. Only one half is solved, so no combine step exists. The loop form needs no recursion because nothing is left to do after the call.

**Dry run:** `[9, 4, 7, 1, 8, 3, 6]`, `k = 2`, target index 5.

| Pass | low..high | pivot | boundary after partition | Action |
|---|---|---|---|---|
| 1 | 0..6 | 6 | 3 | target 5 > 3, low = 4 |
| 2 | 4..6 | 9 | 6 | target 5 < 6, high = 5 |
| 3 | 4..5 | 7 | 4 | target 5 > 4, low = 5 |
| 4 | 5..5 | 8 | 5 | equals target, return 8 |

**Time complexity:** O(n) on average (`n + n/2 + ...`), O(n²) worst case with consistently bad pivots; n is the number of scores.

**Space complexity:** O(n) for the copy, O(1) extra beyond it.

**Edge cases:** All equal values return that value on the first pass. `k = 1` returns the maximum, `k = n` the minimum.

**Additional test:** all ten values of `k` match a sorted copy (asserted above).

### Solution 33: Fibonacci by Matrix Squaring

```js
const assert = require('node:assert/strict');

function multiply(a, b) {
  return [
    [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
    [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
  ];
}

function fibonacciByMatrix(n) {
  const base = [[1, 1], [1, 0]];
  function matrixPower(power) {
    if (power === 0) {
      return [[1, 0], [0, 1]]; // identity matrix
    }
    const half = matrixPower(Math.floor(power / 2));
    const square = multiply(half, half);
    return power % 2 === 0 ? square : multiply(square, base);
  }
  return matrixPower(n)[0][1];
}

assert.equal(fibonacciByMatrix(10), 55);
assert.equal(fibonacciByMatrix(0), 0);
assert.equal(fibonacciByMatrix(1), 1);
assert.equal(fibonacciByMatrix(50), 12586269025); // additional test
assert.equal(fibonacciByMatrix(70), 190392490709135);
console.log('Solution 33: all tests passed');
```

**Approach:** Matrix multiplication is associative, so `M^n = (M^(n/2))^2`, with one extra multiplication by `M` for odd `n`, exactly like numbers. Each level does a constant number of 2 by 2 multiplications and halves `n`. The identity matrix plays the role of 1 for `n = 0`. The top-right cell of `M^n` is `F(n)`.

**Dry run:** `fibonacciByMatrix(5)`.

| Call | half | square | Returns |
|---|---|---|---|
| `matrixPower(0)` | | | `[[1,0],[0,1]]` |
| `matrixPower(1)` | identity | identity | `square * base` = `[[1,1],[1,0]]` |
| `matrixPower(2)` | `[[1,1],[1,0]]` | `[[2,1],[1,1]]` | `[[2,1],[1,1]]` |
| `matrixPower(5)` | `[[2,1],[1,1]]` | `[[5,3],[3,2]]` | `square * base` = `[[8,5],[5,3]]` |

Top-right cell: 5, which is `F(5)`.

**Time complexity:** O(log n) matrix multiplications, each O(1).

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** `n = 0` gives 0 and `n = 1` gives 1. Above `n = 78` the values exceed exact integer range.

**Additional test:** `F(50) = 12586269025` and `F(70) = 190392490709135` (asserted above).

### Solution 34: Geometric Sum by Halving

```js
const assert = require('node:assert/strict');

function geometricSum(ratio, terms) {
  // Returns the sum of `count` terms and ratio^count.
  function solve(count) {
    if (count === 0) {
      return { sum: 0, power: 1 };
    }
    if (count % 2 === 1) {
      const smaller = solve(count - 1);
      return { sum: smaller.sum + smaller.power, power: smaller.power * ratio };
    }
    const half = solve(count / 2);
    return { sum: half.sum * (1 + half.power), power: half.power * half.power };
  }
  return solve(terms).sum;
}

assert.equal(geometricSum(2, 4), 15);
assert.equal(geometricSum(5, 0), 0);
assert.equal(geometricSum(3, 1), 1);
assert.equal(geometricSum(1, 5), 5);
assert.equal(geometricSum(3, 5), 121); // additional test: 1 + 3 + 9 + 27 + 81
assert.equal(geometricSum(2, 10), 1023);
console.log('Solution 34: all tests passed');
```

**Approach:** The second half of a series of `2k` terms is the first half multiplied by `ratio^k`, so the whole is `sum(k) * (1 + ratio^k)`. Returning the power with the sum means no power is recomputed. For an odd count, remove one term at the end (`sum + ratio^(count - 1)`), which leaves an even count that halves on the next call.

**Dry run:** `geometricSum(2, 4)`.

| Call | Uses | Returns |
|---|---|---|
| `solve(0)` | base | sum 0, power 1 |
| `solve(1)` | odd: 0 + 1, 1 * 2 | sum 1, power 2 |
| `solve(2)` | half = `solve(1)`: 1 * (1 + 2) | sum 3, power 4 |
| `solve(4)` | half = `solve(2)`: 3 * (1 + 4) | sum 15, power 16 |

**Time complexity:** O(log t) calls, t being `terms` (an odd step is followed by an even step).

**Space complexity:** O(log t) auxiliary for the stack.

**Edge cases:** Zero terms give 0. Ratio 1 gives `terms`. Large ratios overflow exact integer range, hence the constraints.

**Additional test:** `geometricSum(3, 5)` returns `121` (asserted above).

### Solution 35: Maximum Subarray With Positions

```js
const assert = require('node:assert/strict');

function maxSubarrayWithPositions(numbers) {
  function best(low, high) {
    if (low === high) {
      return { sum: numbers[low], start: low, end: low };
    }
    const middle = Math.floor((low + high) / 2);
    const left = best(low, middle);
    const right = best(middle + 1, high);

    let running = 0;
    let bestLeft = -Infinity;
    let leftIndex = middle;
    for (let index = middle; index >= low; index -= 1) {
      running += numbers[index];
      if (running > bestLeft) {
        bestLeft = running;
        leftIndex = index;
      }
    }
    running = 0;
    let bestRight = -Infinity;
    let rightIndex = middle + 1;
    for (let index = middle + 1; index <= high; index += 1) {
      running += numbers[index];
      if (running > bestRight) {
        bestRight = running;
        rightIndex = index;
      }
    }
    const crossing = { sum: bestLeft + bestRight, start: leftIndex, end: rightIndex };

    let winner = left;
    if (crossing.sum > winner.sum) {
      winner = crossing;
    }
    if (right.sum > winner.sum) {
      winner = right;
    }
    return winner;
  }
  return best(0, numbers.length - 1);
}

assert.deepEqual(maxSubarrayWithPositions([-2, 1, -3, 4, -1, 2, 1, -5, 4]), { sum: 6, start: 3, end: 6 });
assert.deepEqual(maxSubarrayWithPositions([-3, -1, -2]), { sum: -1, start: 1, end: 1 });
assert.deepEqual(maxSubarrayWithPositions([5]), { sum: 5, start: 0, end: 0 });
assert.deepEqual(maxSubarrayWithPositions([5, -1, 5]), { sum: 9, start: 0, end: 2 }); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Same three cases as the sum-only version, but each case carries its start and end. In the crossing case the loops remember the index where the best running total happened on each side. The parent returns the case with the largest sum, so the indexes always belong to the sum they travel with.

**Dry run:** `[5, -1, 5]`.

| Call | left case | crossing case | right case | Returns |
|---|---|---|---|---|
| `best(0, 1)` | 5 at 0..0 | 5 + -1 = 4 at 0..1 | -1 at 1..1 | 5 at 0..0 |
| `best(2, 2)` | | | | 5 at 2..2 |
| `best(0, 2)` | 5 at 0..0 | -1 + 5 = 4, then reaching index 0 gives 4 + 5 = 9 at 0..2 | 5 at 2..2 | 9 at 0..2 |

**Time complexity:** O(n log n): `T(n) = 2T(n/2) + n`.

**Space complexity:** O(log n) auxiliary for the stack.

**Edge cases:** One item returns itself with equal `start` and `end`. All-negative arrays return the single largest item. Ties are not tested because the best stretch is unique.

**Additional test:** `[5, -1, 5]` returns sum 9 at 0..2 (asserted above).

### Solution 36: Best Stretch from Segment Summaries

```js
const assert = require('node:assert/strict');

function bestStretchBySummaries(numbers) {
  function summary(low, high) {
    if (low === high) {
      const only = numbers[low];
      return { total: only, prefix: only, suffix: only, best: only };
    }
    const middle = Math.floor((low + high) / 2);
    const left = summary(low, middle);
    const right = summary(middle + 1, high);
    return {
      total: left.total + right.total,
      prefix: Math.max(left.prefix, left.total + right.prefix),
      suffix: Math.max(right.suffix, right.total + left.suffix),
      best: Math.max(left.best, right.best, left.suffix + right.prefix),
    };
  }
  return summary(0, numbers.length - 1).best;
}

assert.equal(bestStretchBySummaries([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6);
assert.equal(bestStretchBySummaries([-3, -1, -2]), -1);
assert.equal(bestStretchBySummaries([5]), 5);
assert.equal(bestStretchBySummaries([5, -1, 5]), 9); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** Four numbers describe a piece well enough to combine two pieces without looking at their items. The crossing stretch is `left.suffix + right.prefix`. A prefix of the combined piece either stays inside the left piece, or takes all of it (`left.total`) and continues into the right piece. The suffix is symmetric. Constant combine work gives `T(n) = 2T(n/2) + 1`, O(n).

**Dry run:** `[5, -1, 5]`.

| Call | left (total, prefix, suffix, best) | right | Returns |
|---|---|---|---|
| `(0, 1)` | 5, 5, 5, 5 | -1, -1, -1, -1 | 4, 5, 4, 5 |
| `(2, 2)` | | | 5, 5, 5, 5 |
| `(0, 2)` | 4, 5, 4, 5 | 5, 5, 5, 5 | 9, 9, 9, 9 |

For `(0, 2)`: prefix `max(5, 4 + 5) = 9`, best `max(5, 5, 4 + 5) = 9`.

**Time complexity:** O(n): the combine step is O(1).

**Space complexity:** O(log n) auxiliary for the stack plus short-lived summary objects.

**Edge cases:** One item returns four equal values. All-negative arrays return the largest item.

**Additional test:** `[5, -1, 5]` returns `9` (asserted above).

### Solution 37: Merge Many Sorted Lists by Pairing

```js
const assert = require('node:assert/strict');

function mergeTwo(first, second) {
  const merged = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    if (first[i] <= second[j]) {
      merged.push(first[i]);
      i += 1;
    } else {
      merged.push(second[j]);
      j += 1;
    }
  }
  while (i < first.length) {
    merged.push(first[i]);
    i += 1;
  }
  while (j < second.length) {
    merged.push(second[j]);
    j += 1;
  }
  return merged;
}

function mergeManySorted(lists) {
  function mergeRange(low, high) {
    if (low > high) {
      return [];
    }
    if (low === high) {
      return lists[low].slice();
    }
    const middle = Math.floor((low + high) / 2);
    return mergeTwo(mergeRange(low, middle), mergeRange(middle + 1, high));
  }
  return mergeRange(0, lists.length - 1);
}

assert.deepEqual(mergeManySorted([[1, 4], [2, 5], [3]]), [1, 2, 3, 4, 5]);
assert.deepEqual(mergeManySorted([[], [7]]), [7]);
assert.deepEqual(mergeManySorted([]), []);
assert.deepEqual(mergeManySorted([[5], [1, 2], [0, 9], [3, 4]]), [0, 1, 2, 3, 4, 5, 9]); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** The pieces being divided are the lists. Merging the lists one by one into a growing result copies the early items again and again. Pairing merges lists of similar size, so each item is copied once per level of the pairing tree, and there are only about log₂ k levels.

**Dry run:** `[[1, 4], [2, 5], [3]]`.

| Call | Left | Right | Returns |
|---|---|---|---|
| `mergeRange(0, 0)` | | | `[1, 4]` |
| `mergeRange(1, 1)` | | | `[2, 5]` |
| `mergeRange(0, 1)` | `[1, 4]` | `[2, 5]` | `[1, 2, 4, 5]` |
| `mergeRange(2, 2)` | | | `[3]` |
| `mergeRange(0, 2)` | `[1, 2, 4, 5]` | `[3]` | `[1, 2, 3, 4, 5]` |

**Time complexity:** O(N log k), where N is the total number of items and k the number of lists.

**Space complexity:** O(N) auxiliary for the merged arrays, plus O(log k) stack.

**Edge cases:** No lists returns `[]`. Empty lists merge away. Single lists are copied so the input is not shared.

**Additional test:** four lists merge into `[0, 1, 2, 3, 4, 5, 9]` (asserted above).

### Solution 38: Smallest Gap Without Sorting

```js
const assert = require('node:assert/strict');

function smallestGapUnsorted(numbers) {
  function gapOf(items) {
    if (items.length < 2) {
      return Infinity;
    }
    let smallest = items[0];
    let largest = items[0];
    for (const value of items) {
      if (value < smallest) {
        smallest = value;
      }
      if (value > largest) {
        largest = value;
      }
    }
    if (smallest === largest) {
      return 0;
    }
    const midpoint = (smallest + largest) / 2;
    const lowGroup = [];
    const highGroup = [];
    let maxOfLow = -Infinity;
    let minOfHigh = Infinity;
    for (const value of items) {
      if (value <= midpoint) {
        lowGroup.push(value);
        maxOfLow = Math.max(maxOfLow, value);
      } else {
        highGroup.push(value);
        minOfHigh = Math.min(minOfHigh, value);
      }
    }
    return Math.min(gapOf(lowGroup), gapOf(highGroup), minOfHigh - maxOfLow);
  }
  return gapOf(numbers);
}

assert.equal(smallestGapUnsorted([8, 1, 5, 12]), 3);
assert.equal(smallestGapUnsorted([7, 3, 7]), 0);
assert.equal(smallestGapUnsorted([10, 2]), 8);
assert.equal(smallestGapUnsorted([1000000, 0, 500000]), 500000); // additional test
const mixed = [41, 7, 93, 15, 62, 28, 77, 3];
assert.equal(smallestGapUnsorted(mixed), 4); // sorted: 3 7 15 28 41 62 77 93, smallest gap 4
console.log('Solution 38: all tests passed');
```

**Approach:** The midpoint of the smallest and largest values separates the items into a low group and a high group, both non-empty when the values differ. A pair with one item in each group is at least as far apart as the border pair (largest of low, smallest of high), so that single border gap represents all crossing pairs. Pairs inside a group are answered by recursion. Splitting by value halves the value range each time.

**Dry run:** `[8, 1, 5, 12]`.

| Call | min, max, midpoint | Low group | High group | Border gap | Returns |
|---|---|---|---|---|---|
| `gapOf([8, 1, 5, 12])` | 1, 12, 6.5 | [1, 5] | [8, 12] | 8 - 5 = 3 | min(4, 4, 3) = 3 |
| `gapOf([1, 5])` | 1, 5, 3 | [1] | [5] | 4 | 4 |
| `gapOf([8, 12])` | 8, 12, 10 | [8] | [12] | 4 | 4 |

**Time complexity:** O(n log R), where R is the range of values (the value range halves each level, giving about log₂ R levels of O(n) work).

**Space complexity:** O(n log R) auxiliary in the worst case for the group arrays alive along one recursion path.

**Edge cases:** All equal values return 0 immediately. Two items give their difference. Duplicates give 0.

**Additional test:** `[1000000, 0, 500000]` returns `500000` (asserted above).

### Solution 39: Gray Code by Reflection

```js
const assert = require('node:assert/strict');

function grayCodeByReflection(n) {
  if (n === 0) {
    return [''];
  }
  const smaller = grayCodeByReflection(n - 1);
  const result = [];
  for (let index = 0; index < smaller.length; index += 1) {
    result.push('0' + smaller[index]);
  }
  for (let index = smaller.length - 1; index >= 0; index -= 1) {
    result.push('1' + smaller[index]);
  }
  return result;
}

function differences(first, second) {
  let count = 0;
  for (let index = 0; index < first.length; index += 1) {
    if (first[index] !== second[index]) {
      count += 1;
    }
  }
  return count;
}

assert.deepEqual(grayCodeByReflection(2), ['00', '01', '11', '10']);
assert.deepEqual(grayCodeByReflection(0), ['']);
assert.deepEqual(grayCodeByReflection(3), ['000', '001', '011', '010', '110', '111', '101', '100']);
const five = grayCodeByReflection(5); // additional test: neighbours differ in one place
assert.equal(five.length, 32);
for (let index = 1; index < five.length; index += 1) {
  assert.equal(differences(five[index - 1], five[index]), 1);
}
console.log('Solution 39: all tests passed');
```

**Approach:** Take the list for `n - 1`. Writing it once with a leading `0` and once **reversed** with a leading `1` gives two halves. Inside each half neighbours still differ in one place. At the seam, the last item of the first half and the first item of the second half are the same smaller string (the reverse starts where the original ended), so they differ only in the new leading digit.

**Dry run:** `grayCodeByReflection(2)`.

| Call | smaller | Built list |
|---|---|---|
| `(0)` | | `['']` |
| `(1)` | `['']` | `'0'+''`, then `'1'+''`: `['0', '1']` |
| `(2)` | `['0', '1']` | prefix 0: `['00', '01']`; reversed with 1: `['11', '10']` |
| result | | `['00', '01', '11', '10']` |

**Time complexity:** O(n × 2^n): the output has 2^n strings of length n, and the work at level `m` is about `m × 2^m`.

**Space complexity:** O(n × 2^n) for the output; O(n) stack.

**Edge cases:** `n = 0` returns one empty string. `n = 1` returns `['0', '1']`.

**Additional test:** for `n = 5` all 31 neighbouring pairs differ by exactly one character (asserted above).

### Solution 40: Count Blocks After Compression

```js
const assert = require('node:assert/strict');

function countBlocksAfterCompression(grid) {
  // Returns the block count of a square block and its color (null when mixed).
  function solve(top, left, size) {
    if (size === 1) {
      return { count: 1, color: grid[top][left] };
    }
    const half = size / 2;
    const parts = [
      solve(top, left, half),
      solve(top, left + half, half),
      solve(top + half, left, half),
      solve(top + half, left + half, half),
    ];
    let allSingleAndSame = true;
    let total = 0;
    for (const part of parts) {
      total += part.count;
      if (part.count !== 1 || part.color !== parts[0].color) {
        allSingleAndSame = false;
      }
    }
    return allSingleAndSame ? { count: 1, color: parts[0].color } : { count: total, color: null };
  }
  return solve(0, 0, grid.length).count;
}

assert.equal(countBlocksAfterCompression([[1, 1], [1, 1]]), 1);
assert.equal(countBlocksAfterCompression([[1, 0], [0, 1]]), 4);
assert.equal(countBlocksAfterCompression([[0]]), 1);
const oneCell = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]; // additional test
assert.equal(countBlocksAfterCompression(oneCell), 7);
const halves = [[1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 0, 0]];
assert.equal(countBlocksAfterCompression(halves), 4);
console.log('Solution 40: all tests passed');
```

**Approach:** Split the square into four quadrants and solve each. If all four are single blocks of one color, the whole square is a single block of that color; otherwise the counts add up and the color is `null` (mixed), which prevents a later merge. Each cell is visited once, and merging is decided at every level.

**Dry run:** `oneCell` (a 4 by 4 grid of zeros with a single 1 at the bottom right).

| Quadrant | Result |
|---|---|
| top-left 2 by 2 (all 0) | 1 block, color 0 |
| top-right (all 0) | 1 block, color 0 |
| bottom-left (all 0) | 1 block, color 0 |
| bottom-right `[[0, 0], [0, 1]]` | four cells with colors 0, 0, 0, 1: 4 blocks, mixed |
| whole grid | 1 + 1 + 1 + 4 = 7 blocks |

**Time complexity:** O(N) where N is the number of cells: `T(N) = 4T(N/4) + 1`.

**Space complexity:** O(log s) auxiliary for the stack, s being the side length (small arrays of four results per call).

**Edge cases:** A 1 by 1 grid is one block. A uniform grid is one block, however large.

**Additional test:** `oneCell` returns `7` (asserted above).

### Solution 41: Largest Rectangle in a Histogram by Splitting

```js
const assert = require('node:assert/strict');

function largestRectangleBySplitting(heights) {
  function solve(low, high) {
    if (low > high) {
      return 0;
    }
    let lowestIndex = low;
    for (let index = low + 1; index <= high; index += 1) {
      if (heights[index] < heights[lowestIndex]) {
        lowestIndex = index;
      }
    }
    const spanning = heights[lowestIndex] * (high - low + 1);
    const leftBest = solve(low, lowestIndex - 1);
    const rightBest = solve(lowestIndex + 1, high);
    return Math.max(spanning, leftBest, rightBest);
  }
  return solve(0, heights.length - 1);
}

assert.equal(largestRectangleBySplitting([2, 1, 5, 6, 2, 3]), 10);
assert.equal(largestRectangleBySplitting([]), 0);
assert.equal(largestRectangleBySplitting([2, 4]), 4);
assert.equal(largestRectangleBySplitting([3, 3, 3]), 9); // additional test
assert.equal(largestRectangleBySplitting([1, 2, 3, 4, 5]), 9);
console.log('Solution 41: all tests passed');
```

**Approach:** Any rectangle that covers the lowest bar of a range can be no taller than that bar, so the widest such rectangle uses the whole range at that height. Every other rectangle avoids the lowest bar and must sit entirely on one side. So the answer is the maximum of three values: the spanning rectangle, the best on the left, and the best on the right.

**Dry run:** `[2, 1, 5, 6, 2, 3]`.

| Call | Lowest bar | Spanning area | Left, right | Result |
|---|---|---|---|---|
| `solve(0, 5)` | 1 at index 1 | 1 × 6 = 6 | 2, 10 | 10 |
| `solve(2, 5)` | 2 at index 4 | 2 × 4 = 8 | 10, 3 | 10 |
| `solve(2, 3)` | 5 at index 2 | 5 × 2 = 10 | 0, 6 | 10 |

**Time complexity:** O(n log n) when splits are balanced; O(n²) in the worst case (for example increasing heights, where each split removes one bar), n being the number of bars.

**Space complexity:** O(n) auxiliary in the worst case for the call stack, O(log n) when balanced.

**Edge cases:** No bars gives 0. Equal bars: the first lowest index is used, and the result stays correct.

**Additional test:** `[3, 3, 3]` gives `9` (asserted above).

### Solution 42: Merge Two Skylines

```js
const assert = require('node:assert/strict');

function mergeTwoSkylines(first, second) {
  const result = [];
  let i = 0;
  let j = 0;
  let firstHeight = 0;
  let secondHeight = 0;
  let lastHeight = 0;
  while (i < first.length || j < second.length) {
    let x;
    if (j >= second.length) {
      x = first[i][0];
    } else if (i >= first.length) {
      x = second[j][0];
    } else {
      x = Math.min(first[i][0], second[j][0]);
    }
    if (i < first.length && first[i][0] === x) {
      firstHeight = first[i][1];
      i += 1;
    }
    if (j < second.length && second[j][0] === x) {
      secondHeight = second[j][1];
      j += 1;
    }
    const height = Math.max(firstHeight, secondHeight);
    if (height !== lastHeight) {
      result.push([x, height]);
      lastHeight = height;
    }
  }
  return result;
}

assert.deepEqual(mergeTwoSkylines([[1, 5], [4, 0]], [[2, 3], [6, 0]]), [[1, 5], [4, 3], [6, 0]]);
assert.deepEqual(mergeTwoSkylines([], [[2, 3], [6, 0]]), [[2, 3], [6, 0]]);
assert.deepEqual(mergeTwoSkylines([], []), []);
assert.deepEqual(mergeTwoSkylines([[1, 4], [3, 0]], [[1, 2], [5, 0]]), [[1, 4], [3, 2], [5, 0]]); // additional test
assert.deepEqual(mergeTwoSkylines([[2, 3], [4, 0]], [[3, 3], [6, 0]]), [[2, 3], [6, 0]]);
console.log('Solution 42: all tests passed');
```

**Approach:** Walk along `x` from left to right, visiting only the `x` values where one of the skylines has a key point. Keep the current height of each skyline. At each such `x`, update the skyline(s) that have a point there, and take the larger height. A point is recorded only if the combined height differs from the last recorded height.

**Dry run:** first `[[1, 5], [4, 0]]`, second `[[2, 3], [6, 0]]`.

| x | firstHeight | secondHeight | height | Recorded? |
|---|---|---|---|---|
| 1 | 5 | 0 | 5 | yes `[1, 5]` |
| 2 | 5 | 3 | 5 | no (unchanged) |
| 4 | 0 | 3 | 3 | yes `[4, 3]` |
| 6 | 0 | 0 | 0 | yes `[6, 0]` |

**Time complexity:** O(a + b), a and b being the sizes of the two skylines: each point is passed once.

**Space complexity:** O(1) auxiliary besides the result array.

**Edge cases:** An empty skyline returns the other one. Points at the same `x` in both skylines are handled in the same step.

**Additional test:** two skylines starting at the same `x` give `[[1, 4], [3, 2], [5, 0]]` (asserted above).

### Solution 43: Skyline of Buildings

```js
const assert = require('node:assert/strict');

function skylineOfBuildings(buildings) {
  function merge(first, second) {
    const result = [];
    let i = 0;
    let j = 0;
    let firstHeight = 0;
    let secondHeight = 0;
    let lastHeight = 0;
    while (i < first.length || j < second.length) {
      let x;
      if (j >= second.length) {
        x = first[i][0];
      } else if (i >= first.length) {
        x = second[j][0];
      } else {
        x = Math.min(first[i][0], second[j][0]);
      }
      if (i < first.length && first[i][0] === x) {
        firstHeight = first[i][1];
        i += 1;
      }
      if (j < second.length && second[j][0] === x) {
        secondHeight = second[j][1];
        j += 1;
      }
      const height = Math.max(firstHeight, secondHeight);
      if (height !== lastHeight) {
        result.push([x, height]);
        lastHeight = height;
      }
    }
    return result;
  }

  function solve(low, high) {
    if (low === high) {
      const [left, right, height] = buildings[low];
      return [[left, height], [right, 0]];
    }
    const middle = Math.floor((low + high) / 2);
    return merge(solve(low, middle), solve(middle + 1, high));
  }

  if (buildings.length === 0) {
    return [];
  }
  return solve(0, buildings.length - 1);
}

assert.deepEqual(skylineOfBuildings([[1, 3, 4]]), [[1, 4], [3, 0]]);
assert.deepEqual(skylineOfBuildings([[0, 2, 3], [2, 5, 3]]), [[0, 3], [5, 0]]);
assert.deepEqual(skylineOfBuildings([]), []);
const five = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]; // additional test
assert.deepEqual(skylineOfBuildings(five), [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]);
console.log('Solution 43: all tests passed');
```

**Approach:** One building's skyline is its left edge at its height and its right edge at height 0. For more buildings, split the list in two, find each half's skyline recursively, then merge the two skylines with the sweep from Problem 42. The merge only records changes of height, so touching buildings of equal height do not create extra points.

**Dry run:** `[[0, 2, 3], [2, 5, 3]]`.

| Step | Result |
|---|---|
| `solve(0, 0)` | `[[0, 3], [2, 0]]` |
| `solve(1, 1)` | `[[2, 3], [5, 0]]` |
| merge at x = 0 | height 3, recorded |
| merge at x = 2 | first drops to 0, second rises to 3: height stays 3, not recorded |
| merge at x = 5 | height 0, recorded |
| result | `[[0, 3], [5, 0]]` |

**Time complexity:** O(n log n), n being the number of buildings: `T(n) = 2T(n/2) + O(n)`, since a merge costs the sum of the two skyline sizes (at most 2n points).

**Space complexity:** O(n) for the skylines being merged; the stack is O(log n).

**Edge cases:** No buildings returns `[]`. A single building returns two points.

**Additional test:** the five-building city returns the expected seven key points (asserted above).

### Solution 44: Different Ways to Add Parentheses

```js
const assert = require('node:assert/strict');

function differentWaysToCompute(expression) {
  function solve(text) {
    const results = [];
    for (let index = 0; index < text.length; index += 1) {
      const symbol = text[index];
      if (symbol === '+' || symbol === '-' || symbol === '*') {
        const leftResults = solve(text.slice(0, index));
        const rightResults = solve(text.slice(index + 1));
        for (const a of leftResults) {
          for (const b of rightResults) {
            if (symbol === '+') {
              results.push(a + b);
            } else if (symbol === '-') {
              results.push(a - b);
            } else {
              results.push(a * b);
            }
          }
        }
      }
    }
    if (results.length === 0) {
      return [Number(text)];
    }
    return results;
  }
  return solve(expression).sort((a, b) => a - b);
}

assert.deepEqual(differentWaysToCompute('2-1-1'), [0, 2]);
assert.deepEqual(differentWaysToCompute('7'), [7]);
assert.deepEqual(differentWaysToCompute('10+5'), [15]);
assert.deepEqual(differentWaysToCompute('2*3-4*5'), [-34, -14, -10, -10, 10]); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Whichever operator is applied **last** splits the expression into a left part and a right part. Each part is an expression of its own, so its list of possible results comes from the same function. For that operator, every left result combines with every right result. Trying each operator as the last one covers all groupings. A text with no operator is a plain number.

**Dry run:** `'2-1-1'`.

| Last operator | Left results | Right results | Combined |
|---|---|---|---|
| first `-` | `'2'` gives `[2]` | `'1-1'` gives `[0]` | `2 - 0 = 2` |
| second `-` | `'2-1'` gives `[1]` | `'1'` gives `[1]` | `1 - 1 = 0` |
| sorted | | | `[0, 2]` |

**Time complexity:** With k operators the number of groupings is the k-th Catalan number, so the work grows roughly like that count (exponential in k); with at most 4 operators it is tiny.

**Space complexity:** O(number of results) for the lists, plus O(k) stack.

**Edge cases:** A single number returns itself. Multi-digit numbers work because only operators split the text.

**Additional test:** `'2*3-4*5'` gives five results with `-10` appearing twice (asserted above).

### Solution 45: Beautiful Array

```js
const assert = require('node:assert/strict');

function beautifulArray(n) {
  if (n <= 1) {
    return n === 1 ? [1] : [];
  }
  const odds = beautifulArray(Math.ceil(n / 2));
  const evens = beautifulArray(Math.floor(n / 2));
  const result = [];
  for (const value of odds) {
    result.push(2 * value - 1);
  }
  for (const value of evens) {
    result.push(2 * value);
  }
  return result;
}

function isBeautiful(values) {
  for (let i = 0; i < values.length; i += 1) {
    for (let j = i + 2; j < values.length; j += 1) {
      for (let k = i + 1; k < j; k += 1) {
        if (2 * values[k] === values[i] + values[j]) {
          return false;
        }
      }
    }
  }
  return true;
}

assert.deepEqual(beautifulArray(4), [1, 3, 2, 4]);
assert.deepEqual(beautifulArray(1), [1]);
assert.deepEqual(beautifulArray(0), []);
for (let n = 1; n <= 30; n += 1) { // additional test: valid permutation for every size
  const built = beautifulArray(n);
  assert.deepEqual(built.slice().sort((a, b) => a - b), Array.from({ length: n }, (_, index) => index + 1));
  assert.equal(isBeautiful(built), true);
}
console.log('Solution 45: all tests passed');
```

**Approach:** Mapping `v` to `2v - 1` or to `2v` keeps a beautiful array beautiful, because the condition `2 * a[k] = a[i] + a[j]` is unchanged by doubling and shifting every value. Placing all odds before all evens removes every triple that uses both kinds: if `a[i]` is odd and `a[j]` is even, the sum is odd but `2 * a[k]` is even. Triples with all odds or all evens are covered by the smaller answers. The odd part needs `ceil(n / 2)` values, the even part `floor(n / 2)`.

**Dry run:** `beautifulArray(4)`.

| Call | Odds (from) | Evens (from) | Result |
|---|---|---|---|
| `(1)` | | | `[1]` |
| `(2)` | `2*1-1 = 1` from `(1)` | `2*1 = 2` from `(1)` | `[1, 2]` |
| `(4)` | `1, 3` from `(2)` | `2, 4` from `(2)` | `[1, 3, 2, 4]` |

**Time complexity:** O(n log n), n being the input number: each level of the recursion copies about n values in total, over log n levels (`T(n) = 2T(n/2) + O(n)`).

**Space complexity:** O(n) for the output; O(log n) stack.

**Edge cases:** `n = 0` gives `[]`, `n = 1` gives `[1]`. Odd `n` gives the odd part one more value.

**Additional test:** every `n` from 1 to 30 gives a permutation with no bad triple (asserted above).

### Solution 46: Closest Pair of Points

```js
const assert = require('node:assert/strict');

function closestPairDistanceSquared(points) {
  const sorted = points.slice().sort((a, b) => a[0] - b[0]);

  function squared(p, q) {
    return (p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1]);
  }

  function solve(low, high) {
    if (high - low + 1 <= 3) {
      let smallest = Infinity;
      for (let i = low; i <= high; i += 1) {
        for (let j = i + 1; j <= high; j += 1) {
          smallest = Math.min(smallest, squared(sorted[i], sorted[j]));
        }
      }
      return smallest;
    }
    const middle = Math.floor((low + high) / 2);
    const middleX = sorted[middle][0];
    let best = Math.min(solve(low, middle), solve(middle + 1, high));
    const strip = [];
    for (let i = low; i <= high; i += 1) {
      const dx = sorted[i][0] - middleX;
      if (dx * dx < best) {
        strip.push(sorted[i]);
      }
    }
    strip.sort((a, b) => a[1] - b[1]);
    for (let i = 0; i < strip.length; i += 1) {
      for (let j = i + 1; j < strip.length; j += 1) {
        const dy = strip[j][1] - strip[i][1];
        if (dy * dy >= best) {
          break;
        }
        best = Math.min(best, squared(strip[i], strip[j]));
      }
    }
    return best;
  }
  return solve(0, sorted.length - 1);
}

function bruteForce(points) {
  let smallest = Infinity;
  for (let i = 0; i < points.length; i += 1) {
    for (let j = i + 1; j < points.length; j += 1) {
      const dx = points[i][0] - points[j][0];
      const dy = points[i][1] - points[j][1];
      smallest = Math.min(smallest, dx * dx + dy * dy);
    }
  }
  return smallest;
}

assert.equal(closestPairDistanceSquared([[0, 0], [3, 4], [1, 1]]), 2);
assert.equal(closestPairDistanceSquared([[2, 2], [9, 9], [2, 2]]), 0);
assert.equal(closestPairDistanceSquared([[0, 0], [4, 0], [5, 1], [9, 9]]), 2); // pair straddles the border
let seed = 12345;
const scattered = [];
for (let count = 0; count < 200; count += 1) { // additional test: compare with brute force
  seed = (seed * 1103515245 + 12345) % 2147483648;
  const x = seed % 401;
  seed = (seed * 1103515245 + 12345) % 2147483648;
  scattered.push([x, seed % 401]);
}
assert.equal(closestPairDistanceSquared(scattered), bruteForce(scattered));
console.log('Solution 46: all tests passed');
```

**Approach:** After sorting by `x`, each half gives its own best squared distance `d`; the answer is at most the smaller one. A pair that beats `d` must have its points on opposite sides of the middle line, each closer than `d` in `x`, so only strip points matter. Sorted by `y`, a point needs comparing only with later points whose `y` gap is under the limit; the loop stops at the first gap that is too big.

**Dry run:** `[[0, 0], [4, 0], [5, 1], [9, 9]]`, middle point `(4, 0)`.

| Step | Value |
|---|---|
| left half `(0,0), (4,0)` | 16 |
| right half `(5,1), (9,9)` | 80 |
| best before the strip | 16 |
| strip (`dx²` < 16 around x = 4) | `(4,0), (5,1)` |
| compare in the strip | 1 + 1 = 2, new best |
| result | 2 |

**Time complexity:** O(n log² n) with n points, because the strip is sorted at every level (O(n log n) is possible by merging by `y`); the inner strip loop does only a few comparisons per point.

**Space complexity:** O(n) auxiliary for the sorted copy and the strips.

**Edge cases:** Duplicate points give 0 (the strip is skipped since nothing is below 0). Two points are handled by the base case.

**Additional test:** 200 pseudo-random points agree with the brute-force answer (asserted above).

### Solution 47: Find a Peak in a Grid

```js
const assert = require('node:assert/strict');

function findPeakInGrid(grid) {
  let low = 0;
  let high = grid.length - 1;
  while (low <= high) {
    const middle = Math.floor((low + high) / 2);
    let column = 0;
    for (let c = 1; c < grid[middle].length; c += 1) {
      if (grid[middle][c] > grid[middle][column]) {
        column = c;
      }
    }
    const value = grid[middle][column];
    const above = middle > 0 ? grid[middle - 1][column] : -Infinity;
    const below = middle < grid.length - 1 ? grid[middle + 1][column] : -Infinity;
    if (above > value) {
      high = middle - 1;
    } else if (below > value) {
      low = middle + 1;
    } else {
      return [middle, column];
    }
  }
  return [-1, -1]; // not reached for valid input
}

function isPeak(grid, row, column) {
  const value = grid[row][column];
  const neighbours = [[-1, 0], [1, 0], [0, -1], [0, 1]];
  for (const [dr, dc] of neighbours) {
    const r = row + dr;
    const c = column + dc;
    if (r >= 0 && r < grid.length && c >= 0 && c < grid[0].length && grid[r][c] >= value) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(findPeakInGrid([[1, 4], [3, 2]]), [0, 1]);
assert.deepEqual(findPeakInGrid([[10]]), [0, 0]);
assert.deepEqual(findPeakInGrid([[1, 2, 3], [6, 5, 4], [7, 8, 9]]), [2, 2]);
const bumpy = [[1, 2, 1, 2], [2, 9, 2, 1], [1, 2, 1, 2], [3, 1, 4, 1]]; // additional test
const [peakRow, peakColumn] = findPeakInGrid(bumpy);
assert.equal(isPeak(bumpy, peakRow, peakColumn), true);
console.log('Solution 47: all tests passed');
```

**Approach:** The largest cell of the middle row already beats its left and right neighbours. If the cell above is larger, the rows above must contain a peak: walking upward to ever larger values can only stop at a peak, and cannot leave the grid downhill. The same holds for a larger cell below. If neither is larger, the cell is a peak. Each step discards half the rows.

**Dry run:** `[[1, 2, 3], [6, 5, 4], [7, 8, 9]]`.

| low | high | middle | Largest in row | above | below | Action |
|---|---|---|---|---|---|---|
| 0 | 2 | 1 | 6 at column 0 | 1 | 7 | below larger: `low = 2` |
| 2 | 2 | 2 | 9 at column 2 | 4 | none | peak `[2, 2]` |

**Time complexity:** O(c log r) for r rows and c columns: log r steps, each scanning one row.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One cell is its own peak. The first and last rows treat the missing neighbour as negative infinity.

**Additional test:** the 4 by 4 `bumpy` grid returns a verified peak (asserted above).

### Solution 48: Walks of Length k

```js
const assert = require('node:assert/strict');

function walksOfLengthK(adjacency, from, to, k) {
  const size = adjacency.length;

  function multiply(first, second) {
    const product = [];
    for (let row = 0; row < size; row += 1) {
      const productRow = [];
      for (let column = 0; column < size; column += 1) {
        let total = 0;
        for (let middle = 0; middle < size; middle += 1) {
          total += first[row][middle] * second[middle][column];
        }
        productRow.push(total);
      }
      product.push(productRow);
    }
    return product;
  }

  function power(exponent) {
    if (exponent === 0) {
      const identity = [];
      for (let row = 0; row < size; row += 1) {
        const identityRow = [];
        for (let column = 0; column < size; column += 1) {
          identityRow.push(row === column ? 1 : 0);
        }
        identity.push(identityRow);
      }
      return identity;
    }
    const half = power(Math.floor(exponent / 2));
    const square = multiply(half, half);
    return exponent % 2 === 1 ? multiply(square, adjacency) : square;
  }

  return power(k)[from][to];
}

const path = [[0, 1, 0], [1, 0, 1], [0, 1, 0]];
const triangle = [[0, 1, 1], [1, 0, 1], [1, 1, 0]];
assert.equal(walksOfLengthK(path, 0, 2, 4), 2);
assert.equal(walksOfLengthK(triangle, 0, 0, 3), 2);
assert.equal(walksOfLengthK(path, 1, 1, 0), 1);
assert.equal(walksOfLengthK(path, 0, 1, 0), 0);
assert.equal(walksOfLengthK(triangle, 0, 0, 20), 349526); // additional test: (2^20 + 2) / 3
console.log('Solution 48: all tests passed');
```

**Approach:** Cell `[a][b]` of `A^k` counts walks of `k` steps from `a` to `b`, because a walk of `k` steps is a walk of some steps to a middle node followed by the remaining steps. The matrix power uses the squaring rule: `A^k = A^(k/2) × A^(k/2)`, with one extra `A` when `k` is odd. The identity matrix (ones on the diagonal) is the answer for `k = 0`.

**Dry run:** the path graph, `k = 4`, from 0 to 2.

| Call | Matrix result |
|---|---|
| `power(0)` | identity |
| `power(1)` | identity × identity, times `A`: `A` |
| `power(2)` | `A × A`: `[[1,0,1],[0,2,0],[1,0,1]]` |
| `power(4)` | `A² × A²`: cell `[0][2]` = 1·1 + 0·0 + 1·1 = 2 |

**Time complexity:** O(s³ log k) where s is the number of nodes: about log₂ k matrix products, each with three nested loops.

**Space complexity:** O(s² log k) total for the matrices alive on the stack; O(s²) per matrix.

**Edge cases:** `k = 0` returns 1 only when `from === to`. Counts stay exact because the numbers are small integers.

**Additional test:** the triangle with `k = 20` returns `349526` (asserted above).

### Solution 49: Balanced Tree From a Sorted Chain

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function sortedListToBalancedTree(head) {
  if (head === null) {
    return null;
  }
  let previous = null;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    previous = slow;
    slow = slow.next;
    fast = fast.next.next;
  }
  let left = null;
  if (previous !== null) {
    previous.next = null; // cut the list so the left part ends before the middle
    left = sortedListToBalancedTree(head);
  }
  const right = sortedListToBalancedTree(slow.next);
  return new TreeNode(slow.value, left, right);
}

function makeList(values) {
  let head = null;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

function preorder(node) {
  return node === null ? [] : [node.value].concat(preorder(node.left), preorder(node.right));
}

function inorder(node) {
  return node === null ? [] : inorder(node.left).concat([node.value], inorder(node.right));
}

assert.deepEqual(preorder(sortedListToBalancedTree(makeList([1, 2, 3, 4, 5]))), [3, 2, 1, 5, 4]);
assert.deepEqual(preorder(sortedListToBalancedTree(makeList([1, 2, 3, 4]))), [3, 2, 1, 4]);
assert.equal(sortedListToBalancedTree(null), null);
const nine = [1, 2, 3, 4, 5, 6, 7, 8, 9]; // additional test: still sorted when read in order
assert.deepEqual(inorder(sortedListToBalancedTree(makeList(nine))), nine);
console.log('Solution 49: all tests passed');
```

**Approach:** When the fast pointer (two steps at a time) reaches the end, the slow pointer (one step at a time) is at index `floor(n / 2)`, the middle. That node becomes the root. The node before it, `previous`, is cut off so the first part is its own list; the nodes after the middle form the second list. Both are turned into subtrees the same way.

**Dry run:** `1 -> 2 -> 3 -> 4`.

| Call | slow | previous | Left list | Right list |
|---|---|---|---|---|
| `build(1..4)` | 3 | 2 | `1 -> 2` | `4` |
| `build(1..2)` | 2 | 1 | `1` | none |
| `build(1)` | 1 | none | none | none |
| `build(4)` | 4 | none | none | none |
| preorder | | | | `[3, 2, 1, 4]` |

**Time complexity:** O(n log n), n being the number of nodes: each level of the recursion walks the lists once, over about log n levels.

**Space complexity:** O(log n) auxiliary for the stack; the tree is O(n) output.

**Edge cases:** `null` gives `null`. One node: no `previous`, no left subtree, right is `null`.

**Additional test:** the in-order reading of the tree built from nine values equals the original list (asserted above).

### Solution 50: Tile a Courtyard

```js
const assert = require('node:assert/strict');

function tileCourtyard(n, missingRow, missingColumn) {
  const side = 2 ** n;
  const grid = [];
  for (let row = 0; row < side; row += 1) {
    grid.push(new Array(side).fill(0));
  }
  let tileCount = 0;

  function solve(top, left, size, holeRow, holeColumn) {
    tileCount += 1;
    const label = tileCount;
    const half = size / 2;
    const centers = [
      [top + half - 1, left + half - 1],
      [top + half - 1, left + half],
      [top + half, left + half - 1],
      [top + half, left + half],
    ];
    const holes = [];
    for (let quadrant = 0; quadrant < 4; quadrant += 1) {
      const quadrantTop = top + (quadrant >= 2 ? half : 0);
      const quadrantLeft = left + (quadrant % 2 === 1 ? half : 0);
      const holdsHole = holeRow >= quadrantTop && holeRow < quadrantTop + half
        && holeColumn >= quadrantLeft && holeColumn < quadrantLeft + half;
      if (holdsHole) {
        holes.push([holeRow, holeColumn]);
      } else {
        grid[centers[quadrant][0]][centers[quadrant][1]] = label;
        holes.push(centers[quadrant]);
      }
    }
    if (half === 1) {
      return;
    }
    for (let quadrant = 0; quadrant < 4; quadrant += 1) {
      const quadrantTop = top + (quadrant >= 2 ? half : 0);
      const quadrantLeft = left + (quadrant % 2 === 1 ? half : 0);
      solve(quadrantTop, quadrantLeft, half, holes[quadrant][0], holes[quadrant][1]);
    }
  }

  if (n >= 1) {
    solve(0, 0, side, missingRow, missingColumn);
  }
  return grid;
}

function isValidTiling(grid, missingRow, missingColumn) {
  const boxes = new Map();
  for (let row = 0; row < grid.length; row += 1) {
    for (let column = 0; column < grid.length; column += 1) {
      const label = grid[row][column];
      if (label === 0) {
        assert.equal(row === missingRow && column === missingColumn, true);
        continue;
      }
      const box = boxes.get(label) || { cells: 0, minRow: row, maxRow: row, minColumn: column, maxColumn: column };
      box.cells += 1;
      box.minRow = Math.min(box.minRow, row);
      box.maxRow = Math.max(box.maxRow, row);
      box.minColumn = Math.min(box.minColumn, column);
      box.maxColumn = Math.max(box.maxColumn, column);
      boxes.set(label, box);
    }
  }
  for (const box of boxes.values()) {
    if (box.cells !== 3 || box.maxRow - box.minRow > 1 || box.maxColumn - box.minColumn > 1) {
      return false;
    }
  }
  return boxes.size === (grid.length * grid.length - 1) / 3;
}

assert.deepEqual(tileCourtyard(1, 0, 0), [[0, 1], [1, 1]]);
assert.deepEqual(tileCourtyard(2, 0, 0), [[0, 2, 3, 3], [2, 2, 1, 3], [4, 1, 1, 5], [4, 4, 5, 5]]);
assert.deepEqual(tileCourtyard(0, 0, 0), [[0]]);
assert.equal(isValidTiling(tileCourtyard(5, 17, 30), 17, 30), true); // additional test: 32 by 32
assert.equal(isValidTiling(tileCourtyard(3, 7, 7), 7, 7), true);
console.log('Solution 50: all tests passed');
```

**Approach:** A square of side 2 with one cell missing is exactly one tile. For a bigger square, one tile on the three center cells outside the fountain's quadrant leaves each quadrant with exactly one cell that is already covered or missing: the fountain in its own quadrant, a center cell in the other three. Each quadrant is then a smaller copy of the same problem.

**Dry run:** `tileCourtyard(2, 0, 0)`.

| Call | Hole | Tile number | Cells filled |
|---|---|---|---|
| whole 4 by 4 | (0, 0) | 1 | (1,2), (2,1), (2,2) |
| top-left 2 by 2 | (0, 0) | 2 | (0,1), (1,0), (1,1) |
| top-right | (1, 2) | 3 | (0,2), (0,3), (1,3) |
| bottom-left | (2, 1) | 4 | (2,0), (3,0), (3,1) |
| bottom-right | (2, 2) | 5 | (2,3), (3,2), (3,3) |

**Time complexity:** O(N), N being the number of cells (4^n): each call places one tile and calls four quarter-size calls, `T(N) = 4T(N/4) + O(1)`, which adds up to about N/3 calls.

**Space complexity:** O(n) auxiliary for the stack; the grid is O(N) output.

**Edge cases:** `n = 0` returns `[[0]]` (the only cell is the fountain). Any fountain position works.

**Additional test:** a 32 by 32 courtyard with the fountain at (17, 30) is tiled correctly: 341 tiles of three cells in an L (checked above).
