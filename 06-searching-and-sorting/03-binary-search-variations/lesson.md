# Binary Search Variations and Boundary Handling

> **Phase 6 · Topic 3 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Binary Search](../02-binary-search/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Basic binary search answers "is this value in the sorted list, and where?" Real programs ask a bigger family of questions about sorted data, and most are about a **border**:

- A log viewer shows "all events between 10:00 and 11:00". It needs the position where 10:00 starts and the position where 11:00 starts, and the count is the difference.
- A shop gives bigger discounts from 50, 120 and 300 euros. Which tier fits a basket of 180? That is "the largest threshold not above 180".
- A search box suggests all words that start with `pre`. In a sorted word list they sit in one block with a first and a last position.
- A leaderboard inserts a new score so the list stays sorted, before or after players with the same score.
- A circular log buffer that has wrapped around is a sorted list that has been **rotated**. The oldest entry is where the order breaks.

Libraries use the same ideas under other names (C++ `lower_bound`, Python `bisect_left`), and these are classic interview questions. They are famous for **off-by-one errors**: answers wrong by exactly one position, usually at an edge. You do not need a different loop for each question. You learn **one** loop that finds a border, the few decisions inside it (`<` or `<=`, `mid + 1` or `mid`), and a way to test it so the edges are checked before they bite.

## B. Prerequisites

- Plain binary search with `low`, `high`, `mid` and halving: [Binary Search](../02-binary-search/lesson.md).
- `while` loops that must always make progress: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Arrays, indexes and `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Rows and columns of a two-dimensional array: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Empty, one-item and edge inputs: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- Tracing code with a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- Reading O(log n): [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).

## C. Explanation from zero

### C.1 From "is it here?" to "where does the answer change?"

Imagine a queue of people in order of age, youngest first: `12, 14, 16, 18, 18, 21, 25`. A bouncer must admit everybody aged 18 or more. He needs to know **where "too young" ends and "old enough" begins**. Ask "is this person 18 or older?" about everybody:

```text
age:     12   14   16   18   18   21   25
answer:  no   no   no   yes  yes  yes  yes
                      ^
                      the border: the first "yes"
```

Because the queue is sorted, once a person says yes everybody after them does too. We call this a **clean border**. With a clean border you ask only the person in the middle. A **no** means the border is after them. A **yes** means the border is at them or before them. Either way half of the queue is thrown away, as in basic binary search. Only the goal changes: not "stop when you find the value" but "find the first yes". Almost every variation in this lesson is this idea with a different yes/no question.

### C.2 The window of possible borders

For `n` items there are `n + 1` possible border positions, `0` to `n`. If the queue is `12, 14, 16`, everybody says no and the border is **after the last person**, at position 3, the array length. So the loop starts with `high = length`, not `length - 1`: "nobody says yes" is a real answer.

Keep `low` and `high` with this promise: *the border is at `low` or later, and at `high` or earlier.* A sentence that stays true after every step is called an **invariant**. Each pass looks at a `mid` strictly before `high`:

- Answer at `mid` is **no**: the border is after it, so `low = mid + 1`.
- Answer at `mid` is **yes**: the border might be `mid` itself, so `high = mid` (not `mid - 1`).

When `low` equals `high`, one position is left, and that is the answer. Because `mid` is always before `high`, reading `items[mid]` never goes off the end.

### C.3 Lower bound and upper bound

Two questions give the two most important boundary searches. Take `2, 4, 4, 4, 7, 9` and target `4`:

```text
index:        0  1  2  3  4  5
value:        2  4  4  4  7  9
value >= 4?   no yes yes yes yes yes      first yes: index 1   -> lower bound
value >  4?   no no  no  no  yes yes      first yes: index 4   -> upper bound
```

- The **lower bound** is the first position whose value is **at least** the target. Equal values say yes, so the border lands before the run of equal values.
- The **upper bound** is the first position whose value is **greater than** the target. Equal values say no, so the border lands after the run.

The two loops differ by one comparison: the "no" case is `items[mid] < target` for the lower bound and `items[mid] <= target` for the upper bound. That single `=` decides which side the equal values fall on.

For a missing target both bounds point to where it would go, and for a target above everything both equal the length. Notice that the lower bound is **the number of items smaller than the target**. That sentence is also the best way to test your code (Example 5).

### C.4 What the two bounds give you

Let `n` be the length, `lb` the lower bound and `ub` the upper bound of the target:

| Question | Answer |
|---|---|
| Insertion position before equal items / after equal items | `lb` / `ub` |
| First position of the target, or "missing" | `lb`, if `lb < n` and `items[lb]` equals the target |
| Last position of the target, or "missing" | `ub - 1`, if `ub > 0` and `items[ub - 1]` equals the target |
| How many times does the target occur? | `ub - lb` |
| How many items from `a` to `b`, both included? | upper bound of `b` minus lower bound of `a` |
| Ceiling: smallest item at least the target | `items[lb]`, if `lb < n` |
| Floor: largest item at most the target | `items[ub - 1]`, if `ub > 0` |
| Closest item to the target | the better of `items[lb - 1]` and `items[lb]`, whichever exist |

Two warnings hide here. A bound is a **position**, not proof that the value is there: for a missing target `lb` points at the item that follows it, so check `items[lb] === target`. And a position can be `n` or `-1`, so check the range **before** reading the array.

### C.5 The same border, with other questions

The yes/no question does not have to compare an item with a target. Any question with a clean border works.

**Rotated sorted array.** Move the first three items of `2, 3, 5, 6, 7, 9` to the back and you get `6, 7, 9, 2, 3, 5`: two sorted blocks. Ask each item "are you **at most the last item**?" (the last item is 5):

```text
value:   6   7   9   2   3   5
answer:  no  no  no  yes yes yes
                      ^ the border is the minimum
```

The first yes is the smallest item. To **search**, find that position (`start`), then run a lower bound pretending the list starts there: virtual position `v` lives at real index `(v + start) % length`. The `%` (remainder) wraps the index from the end back to the front.

**A peak.** A mountain list rises and then falls: `1, 3, 8, 12, 9, 4, 2`. Ask each item "is the **next** item smaller than me?": the answers are `no, no, no, yes, yes, yes, yes`, and the first yes is the top. With several hills there is no clean row, but the decision still works: next item bigger means a peak exists to the right, otherwise at `mid` or to the left.

**A sorted matrix.** If each row is sorted and starts above the end of the previous row, reading row after row gives one long sorted list. You never copy it: with `columns` columns, flat position `p` is row `Math.floor(p / columns)`, column `p % columns`.

**An integer square root.** The squares `0, 1, 4, 9, 16, ...` form a sorted list that you never write down. For 20, ask each `n` "is `n * n` greater than 20?". The first yes is 5, so the whole-number square root of 20 is `5 - 1 = 4`. When the question is a calculation over the whole data ("can the work be done in 5 days?"), the technique is binary search on the answer, taught in Phase 7. Here the question is one comparison or one multiplication.

### C.6 Choosing `<` or `<=`, and `mid + 1`, `mid` or `mid - 1`

| Decision | Choose | Because |
|---|---|---|
| "No" test in the lower bound | `items[mid] < target` | equal values must say yes, so the border sits before them |
| "No" test in the upper bound | `items[mid] <= target` | equal values must say no, so the border sits after them |
| After a no at `mid` | `low = mid + 1` | `mid` is a known no |
| After a yes at `mid` | `high = mid` | `mid` may be the first yes: keep it |
| Loop condition, border search | `while (low < high)` | the answer is the last remaining position |
| Loop condition, exact match (previous lesson) | `while (low <= high)` | a window of one item still has to be inspected |

One question settles every `+ 1` and `- 1`: **"After this comparison, can `mid` still be the answer?"** If not, step past it. If it can, keep it. In the exact-match loop `mid` was just compared and rejected, so both sides step past it. In the border loop a yes does not rule `mid` out, so that side keeps it. The two styles are not interchangeable (Mistake 2).

## D. Syntax and rules

There is no new syntax: `let`, `while`, `Math.floor`, comparisons and indexing. Almost every problem here is this one template with a different question in the middle.

```js
let low = 0;
let high = items.length; // one past the last index: "nobody says yes" is a legal answer

while (low < high) {
  const mid = low + Math.floor((high - low) / 2);
  if (answerAtMidIsNo) {
    low = mid + 1;
  } else {
    high = mid;
  }
}
// low === high: the first "yes", or items.length when there is none
```

Piece by piece:

- `let high = items.length;` the border can be one past the last item (C.2).
- `while (low < high)` continues while more than one border position is possible.
- `low + Math.floor((high - low) / 2)` is the middle. Division gives fractions (`7 / 2` is `3.5`), so `Math.floor` rounds down to a whole index.
- After the loop, read `items[low]` only after checking `low < items.length`.

### Rules, with reasons

1. **The answers must have a clean border.** The loop trusts that a no means "everything before is also a no". On unsorted data that trust is false.
2. **`mid` is always smaller than `high`**, because `low < high`. So `items[mid]` is safe even though `high` can equal `length`, and `mid + 1` is safe in the peak search.
3. **Every pass shrinks the window**: `low = mid + 1` raises `low`, and `high = mid` lowers `high` because `mid < high`. A loop that shrinks every pass must end.
4. **Pair `high = mid` with `low < high`, and `high = mid - 1` with `low <= high`.** Mixing the pairs gives an endless loop or a lost answer.
5. **Check the range, then the value**, and decide what "not found" returns (`-1` for positions, `null` for values), never `undefined` by accident.
6. **Duplicates are why these variations exist.** For "first", "last" or "how many" the exact-match loop may stop on any of the equal values.
7. **Test the edges every time:** empty array, one item, a target below everything, above everything, inside, and equal to the first and the last item.
8. **Complexity.** About log2(n) passes: O(log n) time, O(1) auxiliary space.

## E. Code examples

### Example 1: Lower bound and upper bound

**The problem in words.** Return the first position whose value is at least the target (lower bound) and the first position whose value is greater than the target (upper bound).

**The plan.**

```text
low = 0, high = length
while low < high:
    mid = the middle position
    if items[mid] is a "no" (below the target for the lower bound, at most the target for the upper bound):
        low = mid + 1
    else:
        high = mid
return low
```

**The code and its verified output.**

```js
function lowerBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1; // mid says "no": the border is after it
    } else {
      high = mid; // mid says "yes": the border is at mid or before it
    }
  }
  return low;
}

function upperBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

const readings = [2, 4, 4, 4, 7, 9];
for (const target of [4, 5, 1, 10]) {
  console.log(`target ${target}: lowerBound ${lowerBound(readings, target)}, upperBound ${upperBound(readings, target)}`);
}
console.log('empty array:', lowerBound([], 5), upperBound([], 5));
```

```output
target 4: lowerBound 1, upperBound 4
target 5: lowerBound 4, upperBound 4
target 1: lowerBound 0, upperBound 0
target 10: lowerBound 6, upperBound 6
empty array: 0 0
```

**Line by line.**

1. `let high = sortedNumbers.length;` the border is somewhere from 0 to the length (C.2). `while (low < high)` stops when one position is left.
2. `const mid = ...` is the middle position, always before `high`.
3. `if (sortedNumbers[mid] < target) { low = mid + 1; }` this item is too small, so the border is after it.
4. `else { high = mid; }` this item is at least the target, so it may be the border itself.
5. `upperBound` is the same function with `<=`: equal values now say no, so the border moves past all of them.
6. The empty array gives 0 and 0 with no special code, because the loop never starts.

### Example 2: First, last, count, floor and ceiling from the two bounds

**The problem in words.** Using only the two bounds, find the first and last position of a value, count it, and find the floor (largest value at most the target) and the ceiling (smallest value at least the target).

**The plan.**

```text
first    = lowerBound, if that position holds the target; else -1
last     = upperBound - 1, if that position holds the target; else -1
count    = upperBound - lowerBound
ceiling  = value at lowerBound if the position exists; else null
floor    = value at upperBound - 1 if the position exists; else null
```

**The code and its verified output.**

```js
function lowerBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function upperBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function firstOccurrence(sortedNumbers, target) {
  const index = lowerBound(sortedNumbers, target);
  return index < sortedNumbers.length && sortedNumbers[index] === target ? index : -1;
}

function lastOccurrence(sortedNumbers, target) {
  const index = upperBound(sortedNumbers, target) - 1;
  return index >= 0 && sortedNumbers[index] === target ? index : -1;
}

function countOccurrences(sortedNumbers, target) {
  return upperBound(sortedNumbers, target) - lowerBound(sortedNumbers, target);
}

function ceilingValue(sortedNumbers, target) {
  const index = lowerBound(sortedNumbers, target);
  return index < sortedNumbers.length ? sortedNumbers[index] : null;
}

function floorValue(sortedNumbers, target) {
  const index = upperBound(sortedNumbers, target) - 1;
  return index >= 0 ? sortedNumbers[index] : null;
}

const readings = [2, 4, 4, 4, 7, 9];
console.log('first and last 4:', firstOccurrence(readings, 4), lastOccurrence(readings, 4));
console.log('first and last 5:', firstOccurrence(readings, 5), lastOccurrence(readings, 5));
console.log('count of 4:', countOccurrences(readings, 4), ' count of 5:', countOccurrences(readings, 5));
console.log('floor of 5:', floorValue(readings, 5), ' ceiling of 5:', ceilingValue(readings, 5));
console.log('floor of 1:', floorValue(readings, 1), ' ceiling of 10:', ceilingValue(readings, 10));
```

```output
first and last 4: 1 3
first and last 5: -1 -1
count of 4: 3  count of 5: 0
floor of 5: 4  ceiling of 5: 7
floor of 1: null  ceiling of 10: null
```

**Line by line.**

1. `lowerBound` and `upperBound` are copied from Example 1 so the block runs on its own.
2. `firstOccurrence` checks `index < sortedNumbers.length` **before** reading the array, then checks the value, because the bound of a missing target points at a neighbour.
3. `lastOccurrence` subtracts 1, because the upper bound is the first item **after** the run. It checks `index >= 0` first.
4. `countOccurrences` is the end of the run minus its start.
5. `ceilingValue` is the item at the lower bound, or `null` past the end. `floorValue` is the item before the upper bound, or `null` when there is none. For the missing 5 they are its neighbours 4 and 7.

### Example 3: A rotated sorted array

**The problem in words.** The array `6, 7, 9, 15, 19, 2, 3, 5` was sorted and then rotated, and all values are different. Find the position of the minimum, then of a given value, in O(log n).

**The plan.**

```text
minimum: low = 0, high = last index
    "is items[mid] greater than the last item?"  yes -> low = mid + 1,   no -> high = mid
search:  start = position of the minimum
    lower bound over virtual positions 0..length, reading items[(virtual + start) % length]
    accept the answer only if that item equals the target
```

**The code and its verified output.**

```js
function rotatedMinimumIndex(rotated) {
  let low = 0;
  let high = rotated.length - 1; // the last item always says "yes", so the border is never past it
  const lastValue = rotated[high];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] > lastValue) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function searchRotated(rotated, target) {
  const size = rotated.length;
  if (size === 0) {
    return -1;
  }
  const start = rotatedMinimumIndex(rotated);
  let low = 0;
  let high = size;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[(mid + start) % size] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const realIndex = (low + start) % size;
  return low < size && rotated[realIndex] === target ? realIndex : -1;
}

const rotated = [6, 7, 9, 15, 19, 2, 3, 5];
const minimumIndex = rotatedMinimumIndex(rotated);
console.log('minimum is at index', minimumIndex, 'and equals', rotated[minimumIndex]);
console.log('19 is at', searchRotated(rotated, 19), '| 3 is at', searchRotated(rotated, 3), '| 8 is at', searchRotated(rotated, 8));
console.log('not rotated:', rotatedMinimumIndex([1, 2, 3, 4, 5]), '| two items:', rotatedMinimumIndex([5, 1]));
```

```output
minimum is at index 5 and equals 2
19 is at 4 | 3 is at 6 | 8 is at -1
not rotated: 0 | two items: 1
```

**Line by line.**

1. `let high = rotated.length - 1;` here `length - 1` is correct: the last item is "at most itself", so a yes always exists and the border is never past it.
2. `const lastValue = rotated[high];` the anchor. The **last** item works for every rotation, including none (Mistake 6).
3. `rotated[mid] > lastValue` means the item is in the big front block, so the minimum is after it (`low = mid + 1`). Otherwise keep it (`high = mid`).
4. In `searchRotated`, virtual position `v` is read from `(v + start) % size`, so the loop sees a sorted list. After it, `realIndex` converts the answer back, and the last line checks range and value together.
5. The printed lines test a normal case, a missing value, an unrotated array and a two-item array.

### Example 4: A peak, a matrix and a square root

**The problem in words.** The top of a mountain list, a value in a sorted matrix, and the whole-number square root of a number, all with the same loop.

**The plan.**

```text
peak:   "is the next item bigger?"  yes -> low = mid + 1,  no -> high = mid
matrix: lower bound over flat positions 0 .. rows * columns; row = floor(p / columns), column = p % columns
sqrt:   first n with n * n > number; the answer is that n minus 1
```

**The code and its verified output.**

```js
function mountainPeakIndex(mountain) {
  let low = 0;
  let high = mountain.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // mid < high, so mid + 1 exists
    if (mountain[mid] < mountain[mid + 1]) {
      low = mid + 1; // still climbing
    } else {
      high = mid; // at the top or going down
    }
  }
  return low;
}

function searchSortedMatrix(matrix, target) {
  const columns = matrix.length === 0 ? 0 : matrix[0].length;
  const cellCount = matrix.length * columns;
  let low = 0;
  let high = cellCount;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (matrix[Math.floor(mid / columns)][mid % columns] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const row = Math.floor(low / columns);
  const column = low % columns;
  return low < cellCount && matrix[row][column] === target ? [row, column] : null;
}

function integerSquareRoot(number) {
  let low = 0;
  let high = number + 1; // the first n with n * n > number is at most number + 1
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * mid <= number) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low - 1;
}

const grid = [[1, 3, 5], [7, 9, 11], [13, 15, 17]];
console.log('peak index:', mountainPeakIndex([1, 3, 8, 12, 9, 4, 2]));
console.log('11 is at', searchSortedMatrix(grid, 11), '| 8 is at', searchSortedMatrix(grid, 8));
console.log('square roots:', [0, 1, 15, 16, 17, 99, 100].map(integerSquareRoot).join(' '));
```

```output
peak index: 3
11 is at [ 1, 2 ] | 8 is at null
square roots: 0 1 3 4 4 9 10
```

**Line by line.**

1. `mountainPeakIndex` compares `mountain[mid]` with its right neighbour. `mid + 1` exists because `mid < high <= length - 1`. A bigger next item means still climbing, so the top is after `mid`.
2. `searchSortedMatrix` runs a lower bound on flat positions: `Math.floor(mid / columns)` is the row and `mid % columns` is the column. Its last line checks the range and then the value. An empty matrix has `cellCount` 0 and returns `null` at once.
3. `integerSquareRoot` asks "is `mid * mid <= number`?" A yes means the square still fits, so the first too-big square is after `mid`. The loop ends on the first `n` with `n * n > number`, so `low - 1` is the largest `n` whose square fits.

### Example 5: Trust, but check

**The problem in words.** Compare the fast function with a slow function that is certainly right, on **every** small sorted array. The slow lower bound is "count the items smaller than the target". We test the correct `lowerBound` and a version with the typical bug `high = length - 1`.

**The plan.**

```text
build every sorted array of length 0..5 whose items are 0..3
for each array and each target from -1 to 4:
    expected = count of items smaller than the target (plain loop)
    if the candidate's answer differs: report this array and target, and stop
report nothing when every case agrees
```

**The code and its verified output.**

```js
function lowerBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function lowerBoundWrongHigh(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1; // the bug: the answer "length" can never be reached
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function findFirstFailure(candidate) {
  let sameLength = [[]];
  const everything = [[]];
  for (let length = 1; length <= 5; length += 1) {
    const longer = [];
    for (const shorter of sameLength) {
      const smallestAllowed = shorter.length === 0 ? 0 : shorter[shorter.length - 1];
      for (let value = smallestAllowed; value <= 3; value += 1) {
        const copy = shorter.slice();
        copy.push(value);
        longer.push(copy);
      }
    }
    sameLength = longer;
    for (const numbers of longer) {
      everything.push(numbers);
    }
  }
  for (const numbers of everything) {
    for (let target = -1; target <= 4; target += 1) {
      let expected = 0;
      for (const value of numbers) {
        if (value < target) {
          expected += 1;
        }
      }
      const actual = candidate(numbers, target);
      if (actual !== expected) {
        return `array [${numbers.join(', ')}], target ${target}: expected ${expected}, got ${actual}`;
      }
    }
  }
  return null;
}

console.log('lowerBound:', findFirstFailure(lowerBound));
console.log('lowerBoundWrongHigh:', findFirstFailure(lowerBoundWrongHigh));
```

```output
lowerBound: null
lowerBoundWrongHigh: array [0], target 1: expected 1, got 0
```

**Line by line.**

1. `lowerBoundWrongHigh` differs from `lowerBound` in one place: `high` starts at `length - 1`.
2. `findFirstFailure` first builds `everything`: all 126 sorted arrays of length 0 to 5 with items 0 to 3. Each new array is a copy of a shorter one plus an item not smaller than its last item, so every array stays sorted.
3. The double loop tries every target from -1 to 4: below, inside and above the array. `expected` is the slow answer.
4. The first mismatch is returned as text, and `null` means none exists. The bug shows up on `[0]` with target `1`: the answer is 1, but a window ending at index 0 cannot say 1.

## F. Manual dry runs

### Dry run 1: Lower bound of 4 in `[2, 4, 4, 4, 7, 9]`

`low = 0`, `high = 6`.

| Pass | low | high | mid | items[mid] | `items[mid] < 4`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 4 | no | `high = 3` |
| 2 | 0 | 3 | 1 | 4 | no | `high = 1` |
| 3 | 0 | 1 | 0 | 2 | yes | `low = 1` |
| end | 1 | 1 | | | | return 1 |

The first 4 is at index 1, and exactly one item (the 2) is smaller than 4.

### Dry run 2: Upper bound of 4 in the same array

Only the test changes, to `items[mid] <= 4`.

| Pass | low | high | mid | items[mid] | `items[mid] <= 4`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 4 | yes | `low = 4` |
| 2 | 4 | 6 | 5 | 9 | no | `high = 5` |
| 3 | 4 | 5 | 4 | 7 | no | `high = 4` |
| end | 4 | 4 | | | | return 4 |

The first item above 4 is the 7 at index 4, so the count of 4s is `4 - 1 = 3`. At pass 1 the middle 4 said "go right" here and "go left" in Dry run 1: that difference moves the border past the run of equal values.

### Dry run 3: Minimum of the rotated array `[6, 7, 9, 15, 19, 2, 3, 5]`

The last item is 5, so the test is `items[mid] > 5`. `low = 0`, `high = 7`.

| Pass | low | high | mid | items[mid] | `items[mid] > 5`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | 15 | yes | `low = 4` |
| 2 | 4 | 7 | 5 | 2 | no | `high = 5` |
| 3 | 4 | 5 | 4 | 19 | yes | `low = 5` |
| end | 5 | 5 | | | | return 5 |

`items[5]` is 2, the minimum. At pass 2 the item 2 said "no", yet it was kept (`high = mid`, not `mid - 1`) because it turned out to be the answer.

## G. Common mistakes

### Mistake 1: Starting `high` at `length - 1` in the border loop

**What you will see.** A target above everything gets the wrong position.

```js
function lowerBoundWrongHigh(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log(lowerBoundWrongHigh([1, 3, 5], 3)); // correct: 1
console.log(lowerBoundWrongHigh([1, 3, 5], 9)); // should be 3
```

```output
1
2
```

**Why it happens.** The loop can never return more than `high`, which started at 2, but "nobody says yes" must return 3. Most targets still work, so casual tests miss it.

**How to fix it.** Start with `high = length`, and test a target larger than every item.

### Mistake 2: Mixing `high = mid` with `while (low <= high)`

**What you will see.** The program never finishes. This demo stops itself after 5 passes.

```js
function stuckSearch(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  let passes = 0;
  while (low <= high && passes < 5) { // "passes < 5" only exists to end this demo
    const mid = low + Math.floor((high - low) / 2);
    passes += 1;
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
    console.log(`pass ${passes}: low=${low} high=${high}`);
  }
}

stuckSearch([1, 3, 5], 3);
```

```output
pass 1: low=0 high=1
pass 2: low=1 high=1
pass 3: low=1 high=1
pass 4: low=1 high=1
pass 5: low=1 high=1
```

**Why it happens.** When `low` equals `high`, `mid` equals both. A yes sets `high = mid`, which changes nothing, and `low <= high` stays true: the window stopped shrinking (rule 3).

**How to fix it.** Keep the pairs: `high = mid` with `while (low < high)`, and `high = mid - 1` with `while (low <= high)`.

### Mistake 3: Stopping at the first match when you want the first one

**What you will see.** A position that holds the right value, but not the first one.

```js
function findAnyMatch(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid; // returns as soon as it meets any equal item
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

console.log(findAnyMatch([1, 2, 2, 2, 2, 3], 2)); // the first 2 is at index 1, the last at index 4
```

```output
2
```

**Why it happens.** The exact-match loop may stop on any equal item, and the middle one is one of four.

**How to fix it.** Ask for a border: the lower bound is the first position, the upper bound minus one is the last.

### Mistake 4: Trusting a bound without checking the value

**What you will see.** A "last position" for a value that is not in the array.

```js
function upperBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function lastOccurrenceUnchecked(sortedNumbers, target) {
  return upperBound(sortedNumbers, target) - 1;
}

console.log(lastOccurrenceUnchecked([1, 3, 5], 4)); // 4 is not in the array
```

```output
1
```

**Why it happens.** A bound is where the target **would** go. One step before it is the 3, not a 4.

**How to fix it.** After computing the position, check the range and then `sortedNumbers[position] === target`, as in Example 2.

### Mistake 5: Setting `low = mid` with the rounded-down middle

**What you will see.** An endless loop once the window has two positions.

```js
let low = 0;
let high = 1;
for (let pass = 1; pass <= 4; pass += 1) {
  const mid = low + Math.floor((high - low) / 2);
  console.log(`pass ${pass}: low=${low} high=${high} mid=${mid}`);
  low = mid; // keeps mid, but mid is the same position as low
}
```

```output
pass 1: low=0 high=1 mid=0
pass 2: low=0 high=1 mid=0
pass 3: low=0 high=1 mid=0
pass 4: low=0 high=1 mid=0
```

**Why it happens.** With two positions left, rounding down gives `mid === low`, so `low = mid` changes nothing.

**How to fix it.** Use `low = mid + 1` and `high = mid`, which always shrink. A version that keeps the low side (`low = mid`) needs the rounded-up middle, `low + Math.ceil((high - low) / 2)`. Better: ask for the "first yes" and use the template.

### Mistake 6: Using the wrong anchor in a rotated array

**What you will see.** Correct answers for rotated arrays, a wrong answer for an array that was not rotated.

```js
function rotatedMinimumWrongAnchor(rotated) {
  let low = 0;
  let high = rotated.length - 1;
  const firstValue = rotated[0]; // the bug: compare with the FIRST item
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] >= firstValue) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log(rotatedMinimumWrongAnchor([4, 5, 6, 1, 2, 3]));
console.log(rotatedMinimumWrongAnchor([1, 2, 3, 4, 5]));
```

```output
3
4
```

**Why it happens.** "Are you at least the first item?" has a clean border only when the list really is rotated. With no rotation every item says yes and the loop runs to the end. The last item is always at most itself, so a yes exists for every rotation.

**How to fix it.** Compare with the last item (Example 3), and always test the unrotated array.

## H. Guided exercises

### Guided exercise 1: Predict the bounds

For `[1, 3, 3, 5, 8, 8, 8, 12]`, write the lower and upper bound of the targets 3, 6, 8 and 20, and how many times 8 occurs.

<details><summary>Check your answer</summary>

The lower bound counts the items smaller than the target, and the upper bound counts the items not larger.

| target | lower bound | upper bound |
|---|---|---|
| 3 | 1 | 3 |
| 6 | 4 | 4 |
| 8 | 4 | 7 |
| 20 | 8 | 8 |

The count of 8 is `7 - 4 = 3`. For 6, which is missing, both bounds are equal.

</details>

### Guided exercise 2: Count a range

In the same array, how many items are from 4 up to 8, both included? Write a formula and then a number.

<details><summary>Check your answer</summary>

The items run from the lower bound of 4 up to, not including, the upper bound of 8: `upperBound(8) - lowerBound(4) = 7 - 3 = 4`. They are 5, 8, 8, 8.

</details>

### Guided exercise 3: Pick the loop

For each task, say whether you need the exact-match loop (`while (low <= high)`, `mid - 1` and `mid + 1`) or the border loop (`while (low < high)`, `high = mid`).

1. "Is ticket 4471 in the sorted list of sold tickets?"
2. "At which position does the block of tickets starting with 44 begin?"
3. "How many tickets were sold between 1000 and 2000?"
4. "Where is the smallest item of a rotated list?"

<details><summary>Check your answer</summary>

1. Either works: a plain yes or no does not care which equal item is found.
2. The border loop. "Where does a block begin" is a lower bound.
3. The border loop, twice: upper bound of 2000 minus lower bound of 1000.
4. The border loop. The first item that is "at most the last item" is the minimum.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: the two bounds and what you can build from them, then rotated arrays, peaks, matrices, square roots and closest values, then harder partition-style searches, followed by full solutions with dry runs and complexity notes.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, with a dry run table on paper and an empty-array test every time.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, say the yes/no question out loud before you write code. If you cannot say it, the loop is not ready.
4. For 31 to 40, write the promise of the window in one sentence first.
5. Treat 41 to 50 as interview practice, and check functions with the exhaustive method of Example 5 (Problem 48 builds that tool).

## J. Mastery checklist

- [ ] I can write the yes/no row for a lower bound and for an upper bound on a small array.
- [ ] I can write the border loop from memory: `high = length`, `while (low < high)`, `low = mid + 1`, `high = mid`.
- [ ] I can explain why `<` gives the lower bound and `<=` gives the upper bound.
- [ ] I can build the first position, last position and count of a value from the two bounds, checking the range before reading the array.
- [ ] I can compute the floor and the ceiling of a target and return `null` when they do not exist.
- [ ] I can find the minimum of a rotated array, explain why the anchor is the last item, and search the array with `%`.
- [ ] I can find a peak in a mountain array and explain why `mid + 1` is a valid index.
- [ ] I can search a sorted matrix by converting a flat position to a row and a column.
- [ ] I can compute an integer square root without `Math.sqrt`.
- [ ] I can test a boundary function against a slow counting version on every small array.

## K. Revision

### Recap

Many binary search questions are "where does the answer change from no to yes?". The border loop (`high = length`, `while (low < high)`, `low = mid + 1` after a no, `high = mid` after a yes) finds the border in O(log n). The lower bound uses `<` and the upper bound uses `<=`, which decides whether equal values count as yes or no. First, last, count, insertion point, floor, ceiling and range counts are one or two bounds plus a range check. Rotated arrays, peaks, matrices and square roots use the same loop with another question, and a test against a slow counting version catches the off-by-one errors.

### Rules to remember

- A boundary search needs a clean border: all the no answers first, then all the yes answers.
- Start with `high = length` when "past the end" is a legal answer.
- Border loop: `while (low < high)`, `high = mid`. Exact-match loop: `while (low <= high)`, `high = mid - 1`. Do not mix them.
- The lower bound compares with `<`, the upper bound with `<=`.
- A bound is a position, not proof: check the range, then the value.
- Last position is `upperBound - 1`. Count is `upperBound - lowerBound`.
- Rotated array: compare with the last item and map positions with `(v + start) % length`.
- Test the empty array, one item, below everything, above everything, duplicates and both ends.

### Self-test

1. What does the lower bound of a target return, and how can you say it using the word "smaller"?

<details><summary>Answer</summary>

The first position whose value is at least the target. Equivalently, the number of items strictly smaller than the target, because those items come first.

</details>

2. What is the only difference between the lower-bound code and the upper-bound code, and what does it change?

<details><summary>Answer</summary>

The "no" comparison: `<` for the lower bound, `<=` for the upper bound. With `<=`, items equal to the target say "no", so the border moves past the whole run of equal values.

</details>

3. Why does the border loop start with `high = length` and not `length - 1`?

<details><summary>Answer</summary>

When every item says "no", the answer is `length`. With `high = length - 1` the loop can never return it (Mistake 1).

</details>

4. How do you count how many times a value occurs in a sorted array, and what does it cost?

<details><summary>Answer</summary>

`upperBound - lowerBound`. Each bound is O(log n), so the total is O(log n) however often the value occurs. A linear count is O(n).

</details>

5. Why is `high = mid` used after a yes in the border loop, but `high = mid - 1` in the exact-match loop?

<details><summary>Answer</summary>

In the exact-match loop `mid` was just compared and rejected, so it can be skipped. In the border loop a yes at `mid` may be the first yes, so it must stay. The rule for both: keep `mid` if it can still be the answer.

</details>

**Previous:** [Binary Search](../02-binary-search/lesson.md) · **Next:** [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md)
