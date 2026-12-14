# Prefix Sums

> **Phase 7 · Topic 4 of 16 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Sliding Window](../03-sliding-window/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A bank statement shows a running balance after every transaction. To learn how much you spent between the 5th and the 20th, you do not re-add fifteen days of purchases. You subtract the balance on the 4th from the balance on the 20th. A car's odometer works the same way.

Programs use this idea whenever one fixed set of data is asked about again and again:

- **Dashboards.** "How many sign-ups between 3 March and 19 June?" is asked thousands of times against a history that no longer changes.
- **Text and logs.** "How many vowels, or error lines, are there between these two positions?"
- **Maps and images.** "How many trees are inside this rectangle of the map?" Image software uses the same trick (a summed-area table) to blur photographs quickly.
- **Bookings.** "Add 3 guests to every night from the 10th to the 14th" is repeated for hundreds of bookings, and only afterwards is the final list printed. The difference array, a cousin of prefix sums, handles this.

In data structures and algorithms (DSA) prefix sums are the first tool for **subarray** problems (a subarray is a stretch of neighbouring items). Combined with a hash map they find "how many stretches add up to k" in one pass, even when numbers are negative.

This topic is mostly about **recognition**: noticing the statement that says "precompute once, answer many times", and the statement that only looks similar. The previous topic, sliding window, also handles "contiguous stretch" questions, so we will mark where the two patterns part ways.

## B. Prerequisites

- Arrays, `length`, loops over indexes and functions: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- `Map` with `get`, `set` and `has`, and arrays of arrays (grids): [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md) and [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Comparing a brute-force idea with a faster one: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md), which showed a first prefix table.
- Looking something up in a map instead of scanning: [Hash Map and Hash Set Techniques](../01-hash-map-and-set-techniques/lesson.md). Contiguous stretches and when a window fits: [Sliding Window](../03-sliding-window/lesson.md).
- A few problems use a small `class` ([Arrays and Dynamic Arrays](../../05-data-structures/01-arrays-and-dynamic-arrays/lesson.md) has the primer), and one uses [Binary Search](../../06-searching-and-sorting/02-binary-search/lesson.md).

## C. Explanation from zero

### C.1 One question is cheap, ten thousand are not

A shop stores the items sold on each of 365 days. The manager keeps asking: "How many items were sold from day 40 to day 95?" Adding days 40 to 95 is fine once. For 10,000 questions you add up to 365 numbers each time, and most of that work repeats earlier work. The data never changes between questions, so we can **precompute**: do some work once, so that every later question is cheap.

### C.2 The odometer idea

On a road trip the odometer shows the total distance since the start: 120 km after day 1, 300 after day 2, 410 after day 3. To find how far you drove on day 3 alone, subtract the reading after day 2 from the reading after day 3. You never re-drive the trip.

Do the same with numbers. For `[4, 2, 7, 1, 8, 3]`, write the running total after each count of numbers:

| numbers added so far | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| running total | 0 | 4 | 6 | 13 | 14 | 22 | 25 |

The total of `7, 1, 8` (positions 2 to 4) is the reading after 5 numbers (22) minus the reading after 2 numbers (6): `22 - 6 = 16`. It works because 22 contains `4 + 2` plus the wanted `7 + 1 + 8`, while 6 contains only `4 + 2`. Subtracting cancels the part we did not ask about.

### C.3 Words we will use

- **Prefix.** The front part of a list. `[4, 2, 7]` is a prefix of `[4, 2, 7, 1, 8, 3]`, and so is the empty list.
- **Prefix sum.** The total of a prefix. The **prefix array** (or table) stores one per prefix length.
- **Subarray.** A non-empty stretch of neighbouring items. A *subsequence* may skip items; a subarray may not.
- **Range `[left, right]`.** The positions from `left` to `right`, **both included**.
- **Query.** One question, here "what is the total of this range?".
- **Running sum.** The total so far while you scan: the newest prefix sum. The idea works even without storing the whole table.
- **Off-by-one error.** A result wrong by exactly one position, such as missing the last item.

### C.4 The leading zero and the two conventions

For `n` numbers the table has `n + 1` slots:

```text
prefix[0]     = 0                          (the total of zero numbers)
prefix[i + 1] = prefix[i] + numbers[i]
total of numbers[left] .. numbers[right]   = prefix[right + 1] - prefix[left]
```

Memory aid: **the table index is how many numbers have been added.** Up to the right end of the range, `right + 1` numbers have been added, and `left` numbers come *before* the range.

The `0` at the front lets a range starting at position 0 use the same formula: `prefix[left]` is `prefix[0]`, which is 0. Without it you would read `prefix[-1]`, which does not exist.

Ranges come in two styles. **Inclusive** `[left, right]` ("days 3 to 5") is the one above. **Half-open** `[start, end)` leaves out `end` (like `slice`), and its total is `prefix[end] - prefix[start]`. Pick one style and convert questions at the boundary.

### C.5 Not only sums: anything you can undo

Subtraction works because it **undoes** addition. Any running value whose step can be undone works the same way.

| What you accumulate | How you cut off the front part | Notes |
|---|---|---|
| sums | subtract | the main case |
| counts (vowels, ones, even numbers) | subtract | turn each item into 1 or 0, then add up |
| XOR (the `^` operator) | XOR again | `a ^ a` is `0` and `a ^ 0` is `a`, so `^` undoes itself |
| products | divide | fragile: a zero ruins the division, and products grow very fast |
| maximum or minimum | cannot be undone | a prefix maximum cannot give the maximum of a middle range |

For the XOR intro, all you need is this: `^` compares two whole numbers bit by bit (binary digits) and keeps a 1 where the bits differ, so `6 ^ 3` is `5`, `5 ^ 5` is `0`, and `5 ^ 0` is `5`. The order does not matter.

### C.6 Left sum and right sum: the pivot

A **pivot index** (or equilibrium index) is a position where the total to its left equals the total to its right. The pivot item belongs to neither side. The slow idea re-adds both sides for every position: O(n²). The prefix idea computes the `total` once and keeps `leftSum` while scanning. Then `rightSum = total - leftSum - current item`, with no inner loop.

### C.7 Subarray sums and the map

Range queries come with their ranges. In **search** problems nobody gives them: "how many subarrays add up to `k`?" The total of `numbers[i..j]` is `prefix[j + 1] - prefix[i]`, so a stretch adds up to `k` exactly when

```text
prefix[i] = prefix[j + 1] - k
```

Scan left to right with a running sum `s`. The stretches that **end** at the current item and add up to `k` are as many as the earlier prefix values equal to `s - k`. "Have I seen that value, and how many times?" is a hash-map question: the complement lookup of two-sum, applied to prefix values. Keep a `Map` from prefix value to how many times it appeared.

Two details decide correctness. **Seed the map with `0 → 1`**: the empty prefix lets stretches that start at the first item be found. **Look up first, store afterwards**: storing first lets a prefix match itself, which counts an empty stretch.

*Why not a sliding window?* A window moves its ends in one direction because, with non-negative numbers, widening raises the sum and narrowing lowers it. With negative numbers widening can lower the sum, so there is no safe rule for moving an end. The map does not care about signs. Keep the window for non-negative data, where it needs only O(1) extra space.

### C.8 Balanced subarrays

A stretch is **balanced** when it has as many of one kind of item as of another: equal 0s and 1s, or equal wins and losses. Replace each item by `+1` or `-1` (a 1 becomes `+1`, a 0 becomes `-1`). A balanced stretch has total 0, which means two equal prefix values. For the **longest** one, store the **first** position of each prefix value (seed `0 → position 0`); when a value repeats, measure the distance to its first position.

### C.9 Difference arrays: many updates, one read

Sometimes the work is the opposite: many **updates** ("add 5 to every position from 2 to 6") and one final read. Looping over each range costs the range length every time.

Think of a bus. People board at stop 2 and all leave after stop 6. Instead of writing the passenger count for every stop, write two notes: "+5 at stop 2" and "-5 at stop 7" (just after the last). At the end, walk along the stops keeping a running total of the notes: that is the number on board. The list of notes is the **difference array**, and the walk is a prefix sum. Each update writes two slots, so it is O(1), and one O(n) walk rebuilds the array. The two ideas are inverses: a prefix sum turns differences into values, and neighbour differences turn values back into differences.

### C.10 Two dimensions

For a grid, let `table[r][c]` be the total of the rectangle from the top-left corner down to row `r - 1` and across to column `c - 1` (row 0 and column 0 of the table are zeros). To total a rectangle, take the big rectangle that reaches the bottom-right corner, remove the strip above it, remove the strip to its left, and add back the corner removed twice (**inclusion and exclusion**):

```text
              left          right
         ┌─────┬──────────────┐
  top    │  D  │      B       │      region = A - B - C + D
         ├─────┼──────────────┤      A = table[bottom + 1][right + 1]
         │  C  │   REGION     │      B = table[top][right + 1]
 bottom  │     │              │      C = table[bottom + 1][left]
         └─────┴──────────────┘      D = table[top][left]
```

Building uses the same idea for one cell: `table[r + 1][c + 1] = grid[r][c] + table[r][c + 1] + table[r + 1][c] - table[r][c]`.

### C.11 How to recognise prefix sums

| Signal in the statement | Likely tool |
|---|---|
| "many queries", "total between positions i and j", data does not change | prefix table, O(1) per query |
| "left side equals right side", "pivot", "split into equal-sum parts" | total plus a running left sum |
| "how many subarrays sum to / are divisible by k", negatives allowed | running sum plus a `Map` |
| "equal number of X and Y", "balanced" | `+1` / `-1` values, prefix map of first positions |
| "add v to every item from l to r", many times | difference array |
| "sum of a rectangle", "submatrix" | 2D prefix table |
| "how many vowels / ones / evens between positions" | prefix counts |

**When prefix sums does NOT apply:**

- **The data changes between queries.** Each change makes many table entries wrong (Problem 20). Structures built for updates exist (Fenwick and segment trees) but are not part of this topic.
- **There is only one question.** One pass answers it, and a table would never be reused.
- **The question asks for the maximum or minimum of a range.** Maximum has no "undo".
- **All numbers are non-negative and the rule is "longest/shortest stretch with sum at most/at least k", or the window has a fixed size.** A sliding window is simpler and needs O(1) space.
- **The rule is about distinct values or letter frequencies in a window.** That is a window with a frequency map.
- **The stretch may skip items** (a subsequence). Prefix sums describe neighbours only.

| Task | Brute force | Time | Prefix idea | Time |
|---|---|---|---|---|
| `q` range totals over `n` numbers | add each range | O(n * q) | build once, subtract | O(n + q) |
| pivot index | add both sides per position | O(n²) | total and running left sum | O(n) |
| subarrays with sum `k` | every start and end | O(n²) | running sum and map | O(n) on average |
| `u` range updates on `n` items | loop each range | O(n * u) | difference array | O(n + u) |
| `q` rectangle totals on `R * C` cells | add each rectangle | O(R * C * q) | 2D table | O(R * C + q) |

The price is O(n) extra memory for the table or the map: you spend memory to save time.

## D. Syntax and rules

No new JavaScript is needed. The templates are built from loops, arrays and `Map`.

**Template 1: build the table and answer a range.**

```js
const prefix = [0]; // prefix[i] = total of the first i numbers
for (let index = 0; index < numbers.length; index += 1) {
  prefix.push(prefix[index] + numbers[index]);
}
const total = prefix[right + 1] - prefix[left]; // numbers[left] .. numbers[right]
```

**Template 2: prefix counts.** Turn each item into 1 (it counts) or 0 (it does not), then build the same table.

```js
const prefixVowels = [0]; // prefixVowels[i] = vowels among the first i characters
for (let index = 0; index < text.length; index += 1) {
  const isVowel = 'aeiou'.includes(text[index]) ? 1 : 0;
  prefixVowels.push(prefixVowels[index] + isVowel);
}
```

**Template 3: running sum and a map.**

```js
const seen = new Map();
seen.set(0, 1); // the empty prefix
let runningSum = 0;
let count = 0;
for (let index = 0; index < numbers.length; index += 1) {
  runningSum += numbers[index];
  const needed = runningSum - k;
  if (seen.has(needed)) {
    count += seen.get(needed); // look up first ...
  }
  seen.set(runningSum, (seen.get(runningSum) || 0) + 1); // ... store afterwards
}
```

**Template 4: difference array.**

```js
const difference = new Array(length + 1).fill(0); // one spare slot for right + 1
difference[left] += amount;
difference[right + 1] -= amount;
// later: a running sum over difference[0] .. difference[length - 1] gives the final array
```

`new Array(length + 1).fill(0)` makes a list of `length + 1` slots, all set to 0.

**Rules, with reasons**

1. **Say what each slot means, in a comment.** Most bugs come from forgetting whether a slot counts items or positions.
2. **The table has `n + 1` slots, and slot 0 holds the starting value**: 0 for sums, counts and XOR; 1 for products.
3. **Inclusive `[left, right]` means `prefix[right + 1] - prefix[left]`. Half-open `[start, end)` means `prefix[end] - prefix[start]`.** Never mix them.
4. **Seed a prefix map with the empty prefix, and look up before you store.**
5. **In JavaScript `%` can be negative**: `-1 % 5` is `-1`. Use `((value % k) + k) % k` for remainders.
6. **Do not change the caller's array** unless the task says so.
7. **A prefix table suits data that does not change.** An update touches every later entry.
8. **Complexity.** Building is O(n) time and O(n) auxiliary space (extra, not counting the input). Each query is O(1). The map version is O(n) time on average and O(n) space. A difference array is O(n + u) for `u` updates. JavaScript numbers are exact only up to `Number.MAX_SAFE_INTEGER`.

## E. Code examples

### Example 1: Range totals from a prefix table

**The problem in words.** Given daily sales, answer "what is the total from day `left` to day `right`?" in O(1) after one preparation pass.

**The plan.**

```text
prefix = [0]
for each number: add (last prefix entry + number) to prefix
answer(left, right) = prefix[right + 1] - prefix[left]
```

**The code and its verified output.**

```js
function buildPrefix(numbers) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  return prefix;
}

function rangeTotal(prefix, left, right) {
  return prefix[right + 1] - prefix[left];
}

const dailySales = [4, 2, 7, 1, 8, 3];
const prefix = buildPrefix(dailySales);
console.log('prefix table:', prefix.join(' '));
console.log('days 0 to 5:', rangeTotal(prefix, 0, 5));
console.log('days 2 to 4:', rangeTotal(prefix, 2, 4));
console.log('day 3 alone:', rangeTotal(prefix, 3, 3));
console.log('table of an empty list:', buildPrefix([]).join(' '));
```

```output
prefix table: 0 4 6 13 14 22 25
days 0 to 5: 25
days 2 to 4: 16
day 3 alone: 1
table of an empty list: 0
```

**Line by line.**

1. `const prefix = [0];` starts the table with the total of zero numbers.
2. `for (let index = 0; ...)` visits each number once.
3. `prefix.push(prefix[index] + numbers[index]);` the entry for `index + 1` numbers is the entry for `index` numbers plus the next number, and it lands in slot `index + 1`.
4. `rangeTotal` is one subtraction: `right + 1` counts the numbers up to and including `right`, and `left` counts the numbers before the range.
5. The last two `console.log` lines show a one-item range and an empty list, which still gets the entry `0`.

### Example 2: Pivot (equilibrium) index

**The problem in words.** Return the leftmost position where the total of the items on the left equals the total of the items on the right, or `-1` if there is none.

**The plan.**

```text
total = sum of all numbers
leftSum = 0
for each position:
    rightSum = total - leftSum - numbers[position]
    if leftSum equals rightSum: return position
    leftSum = leftSum + numbers[position]
return -1
```

**The code and its verified output.**

```js
function findEquilibriumIndex(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    total += numbers[index];
  }

  let leftSum = 0; // total of everything strictly before `index`
  for (let index = 0; index < numbers.length; index += 1) {
    const rightSum = total - leftSum - numbers[index];
    if (leftSum === rightSum) {
      return index;
    }
    leftSum += numbers[index];
  }
  return -1;
}

console.log(findEquilibriumIndex([1, 7, 3, 6, 5, 6]));
console.log(findEquilibriumIndex([1, 2, 3]));
console.log(findEquilibriumIndex([5]));
console.log(findEquilibriumIndex([]));
```

```output
3
-1
0
-1
```

**Line by line.**

1. The first loop finds `total` once.
2. `leftSum` starts at 0 because nothing is to the left of position 0.
3. `rightSum = total - leftSum - numbers[index]` removes the left part and the pivot item. What remains is the right side.
4. Equal sides mean the pivot is found, so return its position.
5. Otherwise the current item joins the left side, **after** the comparison, because the pivot item must not count on the left.
6. For `[1, 7, 3, 6, 5, 6]` the total is 28. At position 3, `leftSum` is 11 and `rightSum` is `28 - 11 - 6 = 11`. For `[5]` both sides are empty, so position 0 is a pivot. For `[]` there is no position.

### Example 3: Subarray sum equals k, with negative numbers

**The problem in words.** Count the subarrays whose items add up to `k`. The numbers may be negative, which rules out a sliding window.

**The plan.**

```text
seen = map from prefix value to times seen, starting with {0: 1}
runningSum = 0, count = 0
for each number:
    runningSum = runningSum + number
    count = count + (times we have seen runningSum - k)
    record runningSum in seen
```

**The code and its verified output.** The brute-force version counts its steps, so we can compare the work.

```js
function countSubarraysBrute(numbers, k) {
  let count = 0;
  let steps = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      steps += 1;
      sum += numbers[end];
      if (sum === k) {
        count += 1;
      }
    }
  }
  return { count: count, steps: steps };
}

function countSubarraysWithMap(numbers, k) {
  const seen = new Map();
  seen.set(0, 1); // the empty prefix
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const needed = runningSum - k;
    if (seen.has(needed)) {
      count += seen.get(needed);
    }
    seen.set(runningSum, (seen.get(runningSum) || 0) + 1);
  }
  return { count: count, steps: numbers.length };
}

const small = [3, 4, -7, 1, 3, 3, 1, -4];
console.log('small list, k = 7:', countSubarraysWithMap(small, 7).count);

const longList = [];
for (let index = 0; index < 1000; index += 1) {
  longList.push((index % 5) - 2);
}
const slow = countSubarraysBrute(longList, 3);
const fast = countSubarraysWithMap(longList, 3);
console.log('same count:', slow.count === fast.count);
console.log('brute force steps:', slow.steps);
console.log('map steps:', fast.steps);
```

```output
small list, k = 7: 4
same count: true
brute force steps: 500500
map steps: 1000
```

**Line by line.**

1. `countSubarraysBrute` fixes a `start` and grows `end` with a running `sum`. It looks at every start and end pair: `n * (n + 1) / 2` steps.
2. `seen.set(0, 1)` records the empty prefix, so a stretch beginning at position 0 can be matched.
3. `runningSum += numbers[index]` is the newest prefix sum, and `needed = runningSum - k` is the earlier prefix value that would make a stretch ending here add up to `k`.
4. `count += seen.get(needed)` adds one match for every earlier occurrence. The lookup happens **before** the current value is stored.
5. `seen.set(runningSum, (seen.get(runningSum) || 0) + 1)` records this prefix value. `||` supplies 0 when the value is new.
6. The small list gives 4 subarrays: `[3, 4]`, `[3, 4, -7, 1, 3, 3]`, `[1, 3, 3]` and `[3, 3, 1]`. The long list needs 500,500 brute-force steps against 1,000 for the map, with identical answers.

### Example 4: Difference array for range updates

**The problem in words.** A theatre has `length` rows of seats. Each update is `[left, right, amount]`: add `amount` reserved seats to every row from `left` to `right`. Return the final list.

**The plan.**

```text
difference = length + 1 zeros
for each update: difference[left] += amount, difference[right + 1] -= amount
running = 0
for each position: running += difference[position], and result[position] = running
```

**The code and its verified output.**

```js
function applyRangeUpdates(length, updates) {
  const difference = new Array(length + 1).fill(0); // one spare slot for right + 1
  for (const update of updates) {
    const left = update[0];
    const right = update[1];
    const amount = update[2];
    difference[left] += amount; // the change starts here ...
    difference[right + 1] -= amount; // ... and stops after `right`
  }

  const result = [];
  let running = 0;
  for (let index = 0; index < length; index += 1) {
    running += difference[index];
    result.push(running);
  }
  return result;
}

console.log(applyRangeUpdates(5, [[1, 3, 10], [2, 4, 5]]).join(' '));
console.log(applyRangeUpdates(3, []).join(' '));
console.log(applyRangeUpdates(1, [[0, 0, -4]]).join(' '));
```

```output
0 10 15 15 5
0 0 0
-4
```

**Line by line.**

1. `new Array(length + 1).fill(0)` has one spare slot so that `right + 1` is valid when `right` is the last position.
2. Each update writes two slots: the amount appears at `left` and cancels at `right + 1`.
3. The second loop is a prefix sum: `running` carries every change that has started and not yet stopped.
4. For `[[1, 3, 10], [2, 4, 5]]` the notes are `[0, 10, 5, 0, -10, -5]`, whose running sums are `0, 10, 15, 15, 5`.

### Example 5: Rectangle totals with a 2D prefix table

**The problem in words.** Build a table for a grid once, then total any rectangle (rows `top` to `bottom`, columns `left` to `right`, all included) with four lookups.

**The plan.**

```text
table has (rows + 1) x (columns + 1) zeros
table[r + 1][c + 1] = grid[r][c] + table[r][c + 1] + table[r + 1][c] - table[r][c]
region = table[bottom+1][right+1] - table[top][right+1] - table[bottom+1][left] + table[top][left]
```

**The code and its verified output.**

```js
function buildGridPrefix(grid) {
  const rows = grid.length;
  const columns = rows === 0 ? 0 : grid[0].length;
  const table = [];
  for (let row = 0; row <= rows; row += 1) {
    table.push(new Array(columns + 1).fill(0)); // row 0 and column 0 stay 0
  }
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      table[row + 1][column + 1] =
        grid[row][column] + table[row][column + 1] + table[row + 1][column] - table[row][column];
    }
  }
  return table;
}

function regionTotal(table, top, left, bottom, right) {
  return table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left];
}

const grid = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
];
const table = buildGridPrefix(grid);
console.log('whole grid:', regionTotal(table, 0, 0, 2, 2));
console.log('bottom-right 2 by 2:', regionTotal(table, 1, 1, 2, 2));
console.log('top-right 2 by 2:', regionTotal(table, 0, 1, 1, 2));
console.log('single cell:', regionTotal(table, 1, 1, 1, 1));
```

```output
whole grid: 45
bottom-right 2 by 2: 28
top-right 2 by 2: 16
single cell: 5
```

**Line by line.**

1. The table has one extra row and column of zeros, the 2D leading zero.
2. The cell rule adds the cell, the total above it and the total to its left. Those two overlap in the top-left block, so that block is subtracted once.
3. `regionTotal` is the picture from C.10: big rectangle, minus the strip above, minus the strip on the left, plus the corner removed twice.
4. For the bottom-right block: `45 - 6 - 12 + 1 = 28`, and indeed `5 + 6 + 8 + 9 = 28`.

## F. Manual dry runs

### Dry run 1: Build the table and answer one query

Input: `[4, 2, 7, 1, 8, 3]`, query `rangeTotal(prefix, 2, 4)`.

| index | numbers[index] | new entry | table so far |
|---|---|---|---|
| start | | | 0 |
| 0 | 4 | 0 + 4 = 4 | 0, 4 |
| 1 | 2 | 4 + 2 = 6 | 0, 4, 6 |
| 2 | 7 | 6 + 7 = 13 | 0, 4, 6, 13 |
| 3 | 1 | 13 + 1 = 14 | 0, 4, 6, 13, 14 |
| 4 | 8 | 14 + 8 = 22 | 0, 4, 6, 13, 14, 22 |
| 5 | 3 | 22 + 3 = 25 | 0, 4, 6, 13, 14, 22, 25 |

Query: `prefix[4 + 1] - prefix[2] = 22 - 6 = 16`.

### Dry run 2: Subarray sum equals k

Input: `[1, -1, 1, -1]`, `k = 0`. The map starts as `{0: 1}`.

| Step | number | runningSum | needed (sum - 0) | times seen | count after | map after |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 0 | 0:1, 1:1 |
| 2 | -1 | 0 | 0 | 1 | 1 | 0:2, 1:1 |
| 3 | 1 | 1 | 1 | 1 | 2 | 0:2, 1:2 |
| 4 | -1 | 0 | 0 | 2 | 4 | 0:3, 1:2 |

The answer is 4: `[1, -1]` twice, `[-1, 1]`, and the whole array. Step 4 finds two earlier zeros (the empty prefix and the prefix after step 2), so two stretches end here.

### Dry run 3: Difference array

Input: length 5, updates `[1, 3, 10]` and `[2, 4, 5]`.

| Stage | difference (slots 0 to 5) |
|---|---|
| start | 0, 0, 0, 0, 0, 0 |
| after `[1, 3, 10]` | 0, 10, 0, 0, -10, 0 |
| after `[2, 4, 5]` | 0, 10, 5, 0, -10, -5 |

Now the running sum over slots 0 to 4: `0`, `0 + 10 = 10`, `10 + 5 = 15`, `15 + 0 = 15`, `15 - 10 = 5`. The result is `0, 10, 15, 15, 5`. Slot 5, the spare, is never read.

## G. Common mistakes

### Mistake 1: Using `prefix[right] - prefix[left]`

**What you will see.** Totals that miss the last item of the range.

```js
const dailySales = [4, 2, 7, 1, 8, 3];
const prefix = [0];
for (let index = 0; index < dailySales.length; index += 1) {
  prefix.push(prefix[index] + dailySales[index]);
}
// wanted: days 2 to 4, which is 7 + 1 + 8 = 16
console.log(prefix[4] - prefix[2]);
```

```output
8
```

**Why it happens.** `prefix[4]` is the total of the first 4 numbers, which stops at position 3. That subtraction answers the half-open range `[2, 4)`.

**How to fix it.** For an inclusive `right`, use `prefix[right + 1]`.

### Mistake 2: No leading zero, then reading `prefix[left - 1]`

**What you will see.** `NaN` for ranges that start at position 0.

```js
const dailySales = [4, 2, 7, 1, 8, 3];
const prefix = []; // no leading zero
let running = 0;
for (let index = 0; index < dailySales.length; index += 1) {
  running += dailySales[index];
  prefix.push(running);
}
// wanted: days 0 to 2 (4 + 2 + 7 = 13); the formula reads prefix[left - 1] with left = 0
console.log(prefix[2] - prefix[0 - 1]);
```

```output
NaN
```

**Why it happens.** `prefix[-1]` does not exist, so it is `undefined`, and a number minus `undefined` is `NaN`.

**How to fix it.** Start the table with `0`, so no range needs a special case.

### Mistake 3: Forgetting to seed the map

**What you will see.** Subarrays that start at the first item are never counted.

```js
function countWithoutSeed(numbers, k) {
  const seen = new Map(); // missing: seen.set(0, 1)
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    if (seen.has(runningSum - k)) {
      count += seen.get(runningSum - k);
    }
    seen.set(runningSum, (seen.get(runningSum) || 0) + 1);
  }
  return count;
}

// the subarrays are [1, 2] and [3], so the answer should be 2
console.log(countWithoutSeed([1, 2, 3], 3));
```

```output
1
```

**Why it happens.** The stretch `[1, 2]` has running sum 3 and needs an earlier prefix of 0, the empty prefix. Without the seed there is none.

**How to fix it.** Add `seen.set(0, 1)` before the loop.

### Mistake 4: Storing the prefix before looking it up

**What you will see.** Counts that are too big when `k` is 0.

```js
function countStoreFirst(numbers, k) {
  const seen = new Map();
  seen.set(0, 1);
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    seen.set(runningSum, (seen.get(runningSum) || 0) + 1); // stored too early
    if (seen.has(runningSum - k)) {
      count += seen.get(runningSum - k);
    }
  }
  return count;
}

// only [1, -1] adds up to 0, so the answer should be 1
console.log(countStoreFirst([1, -1, 5], 0));
```

```output
4
```

**Why it happens.** With `k = 0` the value we look for is the current prefix, which we just stored, so it matches itself. That counts an empty stretch at every position.

**How to fix it.** Look up first, then store.

### Mistake 5: A sliding window with negative numbers

**What you will see.** A count that is too small.

```js
function countWithWindow(numbers, k) {
  let left = 0;
  let sum = 0;
  let count = 0;
  for (let right = 0; right < numbers.length; right += 1) {
    sum += numbers[right];
    while (sum > k && left <= right) {
      sum -= numbers[left];
      left += 1;
    }
    if (sum === k) {
      count += 1;
    }
  }
  return count;
}

// the subarrays are [2] and [1, -1, 2], so the answer should be 2
console.log(countWithWindow([1, -1, 2], 2));
```

```output
1
```

**Why it happens.** The window shrinks whenever `sum > k`, assuming a smaller window has a smaller sum. With a negative number that assumption is false, and the shrink threw away the start of `[1, -1, 2]`.

**How to fix it.** Use the running sum and a map, which has no such assumption.

### Mistake 6: Ending a difference update one step early

**What you will see.** The change stops one position before `right`.

```js
const difference = new Array(6).fill(0);
difference[1] += 10;
difference[3] -= 10; // wrong: the cancel note belongs at right + 1, which is 4

let running = 0;
const result = [];
for (let index = 0; index < 5; index += 1) {
  running += difference[index];
  result.push(running);
}
console.log(result.join(' ')); // wanted: 0 10 10 10 0
```

```output
0 10 10 0 0
```

**Why it happens.** A "-10" at slot 3 removes the change from position 3 on, but position 3 should still carry it. The removal belongs at `right + 1`, which is 4.

**How to fix it.** Always write `difference[right + 1] -= amount`, and keep the spare slot.

### Mistake 7: Negative remainders

**What you will see.** A remainder of `-1` where `4` was expected, so equal remainders do not match in a map.

```js
console.log(-1 % 5);
console.log(((-1 % 5) + 5) % 5);
```

```output
-1
4
```

**Why it happens.** In JavaScript the sign of `%` follows the left operand.

**How to fix it.** Normalise with `((value % k) + k) % k` before using a remainder as a key.

## H. Guided exercises

### Guided exercise 1: Build and use a table by hand

Write the prefix table for `[3, -1, 4, 0, 2]`, then use it to total positions 1 to 3.

<details><summary>Check your answer</summary>

Table: `0, 3, 2, 6, 6, 8`. Positions 1 to 3 hold `-1, 4, 0`, so the total is `prefix[4] - prefix[1] = 6 - 3 = 3`, which matches `-1 + 4 + 0`. Negative numbers and zeros do not change the method.

</details>

### Guided exercise 2: Fill in the pivot function

Fill the two blanks so the function returns the leftmost pivot index, or `-1`.

```text
function pivot(numbers) {
  let total = 0;
  for (const value of numbers) { total += value; }
  let leftSum = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    if (leftSum === ___) { return index; }
    ___;
  }
  return -1;
}
```

<details><summary>Check your answer</summary>

The first blank is `total - leftSum - numbers[index]` (the right side). The second is `leftSum += numbers[index]`, placed after the comparison. For `[2, 1, -1]` the total is 2, and at position 0 the sides are 0 and `2 - 0 - 2 = 0`, so the function returns 0.

</details>

### Guided exercise 3: Does a prefix sum fit?

For each statement answer "prefix sums" (and which form) or "something else".

1. "Given sales that never change, answer 50,000 questions of the form 'total between day a and day b'."
2. "Find the largest value between positions a and b, for many pairs."
3. "Count subarrays that add up to 10 in an array that may contain negative numbers."
4. "Find the shortest stretch of positive numbers whose sum is at least 100."
5. "Add 1 to every position from l to r, for 100,000 different pairs, then print the array."

<details><summary>Check your answer</summary>

1. Prefix table. 2. Something else: a maximum cannot be undone by subtraction. 3. Prefix sums with a map, because negatives break windows. 4. Something else: a sliding window, since the numbers are positive and the rule is "at least". 5. Difference array.

</details>

### Guided exercise 4: Trace a difference array

Length 4, updates `[0, 1, 2]` and `[1, 3, 3]`. Write the difference array (5 slots) and the final array.

<details><summary>Check your answer</summary>

After the first update: `2, 0, -2, 0, 0`. After the second: `2, 3, -2, 0, -3`. Running sums of the first four slots give the final array `[2, 5, 3, 3]`.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: tables and range queries, pivots, products and counts, then subarray sums with a map, difference arrays and 2D tables. From problem 21 on, each solution shows a brute-force version first and then an `#### Improved approach` using the prefix idea.

Suggested pacing:

1. Do problems 1 to 10 right after this lesson, writing the table on paper first.
2. Re-read section G, then do 11 to 20.
3. For 21 to 30, write the brute force first and count its steps, then improve it.
4. For 31 to 40, say aloud what each map key and value means before you code.
5. Treat 41 to 50 as interview practice.

## J. Mastery checklist

- [ ] I can build a prefix table with the leading zero and answer an inclusive range with `prefix[right + 1] - prefix[left]`.
- [ ] I can explain why the table has `n + 1` entries and convert between inclusive and half-open ranges.
- [ ] I can find a pivot index with `total`, a running `leftSum` and no inner loop.
- [ ] I can count subarrays that add up to `k` with a running sum and a `Map`, and say why the map is seeded with `0 → 1`.
- [ ] I can explain why a sliding window fails when numbers can be negative.
- [ ] I can turn a balanced-subarray question into `+1` / `-1` values and a first-position map.
- [ ] I can apply range updates with a difference array, and total a rectangle with a 2D prefix table.
- [ ] I can name three situations where prefix sums do not apply, and state time and extra space for a prefix solution.

## K. Revision

### Recap

A prefix table stores the running total after every count of items, with a leading 0. Any range total is then one subtraction, so questions about unchanging data cost O(n) to prepare and O(1) each. The same idea finds a pivot with a running left sum, counts subarrays with a given sum using a map of earlier prefix values (negatives allowed), measures balanced stretches by turning items into `+1` / `-1`, and extends to counts, XOR, products and two dimensions. Its mirror image, the difference array, makes range updates O(1) each. The pattern needs an operation that can be undone, so it does not fit range maxima or data that keeps changing.

### Rules to remember

- `prefix[0] = 0`, `prefix[i + 1] = prefix[i] + numbers[i]`; the index is how many numbers have been added.
- Inclusive range: `prefix[right + 1] - prefix[left]`. Half-open: `prefix[end] - prefix[start]`.
- Pivot: `rightSum = total - leftSum - current item`; update `leftSum` after the comparison.
- Subarray sum `k`: seed the map with `0 → 1`, look up `runningSum - k` first, store afterwards.
- Balanced stretches: `+1` / `-1` values; equal prefix values; keep the first position for the longest.
- Difference array: `+amount` at `left`, `-amount` at `right + 1`, then a running sum.
- 2D: `A - B - C + D`. Build the table with the same rule.
- Prefix tables suit data that does not change. Normalise negative remainders.

### Self-test

1. Why does the prefix table have one more entry than the array?

<details><summary>Answer</summary>

`prefix[0] = 0` is the total of zero numbers. It lets a range starting at position 0 use the same formula as every other range, because `prefix[left]` is 0 instead of a missing `prefix[-1]`.

</details>

2. With `prefix = [0, 3, 5, 9, 10]`, what is the total of positions 1 to 2, and of positions 0 to 3?

<details><summary>Answer</summary>

Positions 1 to 2: `prefix[3] - prefix[1] = 9 - 3 = 6`. Positions 0 to 3: `prefix[4] - prefix[0] = 10`.

</details>

3. In "count subarrays with sum `k`", why do we look up `runningSum - k`?

<details><summary>Answer</summary>

A stretch ending here has the sum `runningSum - (earlier prefix)`, which equals `k` exactly when the earlier prefix equals `runningSum - k`. The map says how many earlier prefixes have that value, and each gives one stretch.

</details>

4. Why is a difference array better than a loop for 100,000 range updates on 100,000 items?

<details><summary>Answer</summary>

Looping can touch up to 100,000 items per update, about 10 billion operations. The difference array writes two slots per update (200,000 operations) and then does one O(n) rebuild.

</details>

5. Name two kinds of problem where prefix sums is the wrong tool.

<details><summary>Answer</summary>

For example: a range maximum or minimum (no way to undo it), data that changes between queries (every change makes many entries wrong), and "longest stretch with sum at most k" for non-negative numbers, which a sliding window solves with O(1) extra space.

</details>

**Previous:** [Sliding Window](../03-sliding-window/lesson.md) · **Next:** [Fast and Slow Pointers](../05-fast-and-slow-pointers/lesson.md)
