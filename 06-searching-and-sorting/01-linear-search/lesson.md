# Linear Search

> **Phase 6 · Topic 1 of 8 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Choosing the Right Data Structure](../../05-data-structures/11-choosing-data-structures/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every time a program has to answer "is it in here?" or "where is it?", something has to look. The contacts app that finds "Priya" in a short list, the test runner that reports the first failing test, the game that looks for the first empty seat, the `grep` tool that prints the log lines containing ERROR: all of them walk through the items one by one until the answer is known. That walk is **linear search**.

It is also the search that every other search is measured against:

- **It is the baseline.** Binary search (next topic) and hash tables (Phase 5) exist because linear search gets slow on large data. You cannot judge what they save until you know what a linear search costs.
- **It is a building block.** Counting matches, finding the closest value, validating a list and finding a cell in a grid are all linear scans with a small twist.
- **It is often the right answer.** For unsorted data searched once, for a few dozen items, or for a rule instead of an exact value, nothing beats it.
- **It is a clean place to learn cost analysis.** You can count its work exactly, and the best, worst and average cases all appear in a few lines of code.

[Searching and Filtering Arrays](../../03-javascript-for-dsa/02-searching-and-filtering/lesson.md) taught you to write the scans behind `indexOf`, `find` and `filter`. This lesson studies the **algorithm** itself: why it is correct, what it costs, its variations, the sentinel trick, and when to use it.

## B. Prerequisites

You should already be comfortable with:

- Loops, `return` inside a loop, `break` and nested loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Functions, including passing a function as a parameter: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md) and [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md).
- Arrays and objects: [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Hand-written first-match scans and "not found": [Searching and Filtering Arrays](../../03-javascript-for-dsa/02-searching-and-filtering/lesson.md).
- Two-dimensional arrays: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Counting steps and reading Big O: [Measuring Efficiency](../../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md) and [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- Class syntax, for a few problems: [Arrays and Dynamic Arrays](../../05-data-structures/01-arrays-and-dynamic-arrays/lesson.md).

## C. Explanation from zero

### C.1 A drawer of unlabelled keys

You stand at a shed with a drawer of keys in no particular order. One key opens the shed. You try the first key. If the lock turns, you stop. If not, you try the second key, then the third, and so on.

Three things are worth noticing, because they are the whole algorithm:

1. **You stop the moment the lock turns.** The remaining keys no longer matter.
2. **You can only say "none of these keys fits" after trying every key.** One failed key tells you nothing about the others.
3. **There is no shortcut.** The keys are in no order, so a failed key gives no hint about where the right one is.

This is a **linear search** (or **sequential search**): look at the items one after another until you find what you want or run out. "Linear" means the effort grows in a straight line with the number of items.

### C.2 The algorithm in plain steps

The thing you are looking for is the **target**. Each look at one item, to see whether it is the target, is one **comparison**. The position of an item is its **index**, counted from 0.

```text
start at index 0
while there is an item at the current index:
    compare the item with the target
    if they are equal: report the current index and stop
    move to the next index
report "not found"
```

Why is this correct? The reason is an **invariant** (a statement that stays true during the loop): *before the item at index `i` is tested, every item at indexes `0` to `i - 1` has been tested and none was the target.* A reported hit really equals the target. If the loop runs out of items, the invariant says all were tested and none matched, so "not found" is true. You will reason this way again in binary search.

### C.3 What a search answers

A search can be asked three different questions, and each needs its own "not found" answer.

| Question | Answer when found | Answer when missing |
|---|---|---|
| Is it there? | `true` | `false` |
| Where is it? | the index, `0` or more | `-1` |
| Which item is it? | the item itself | `undefined` (or `null`) |

The "missing" answer must be something that can never be a real answer, which is why positions use `-1`. Test it explicitly (`=== -1`): index `0` is a good answer, but `0` counts as false in an `if`, so `if (index)` is a bug.

### C.4 The variations

The same scan answers many questions. What changes is where it starts, when it stops and what it remembers.

| Variation | Direction | Stops early? | Comparisons |
|---|---|---|---|
| First occurrence | forward | yes, at the first hit | 1 to n |
| Last occurrence | backward | yes, at the first hit from the back | 1 to n |
| All occurrences, or a count | either | no, every item must be tested | always n |
| Search by a rule (a **predicate**, a function that answers true or false about one item) | either | yes, if you only need the first hit | 1 to n |
| Best so far (smallest, closest, longest) | forward | no, a better item may still be ahead | always n |

Scanning **backward** is the natural way to find the last occurrence: the first hit from the back is the last in the array. Scanning forward and remembering the latest hit also works, but it can never stop early. A scan that must see everything can still stop early if you know the best possible answer in advance, for example a perfect score of 100.

### C.5 Counting the cost

To measure an algorithm we count its main step. For a search, the main step is the comparison. Suppose the list has `n` items.

- **Best case:** the target is the first item. **1** comparison.
- **Worst case:** the target is last, or missing. **n** comparisons. A missing target always costs n, because you cannot say "missing" before testing every item.
- **Average case:** this needs an assumption. Suppose the target is in the list and is equally likely to be at any position. The costs for positions 1, 2, ..., n are 1, 2, ..., n, whose total is `n * (n + 1) / 2`. Dividing by n gives an average of **(n + 1) / 2**, about half the list.

| n | best | average (target present) | worst |
|---|---|---|---|
| 10 | 1 | 5.5 | 10 |
| 1,000 | 1 | 500.5 | 1,000 |
| 1,000,000 | 1 | 500,000.5 | 1,000,000 |

Misses cost n each, so they pull the average up. If some items are searched for far more often than others, putting the popular items near the front lowers the average.

In Big O terms (n is the number of items, or characters in a string, or cells in a grid), linear search takes **O(n) time** in the worst and average cases and **O(1)** in the best case. Its **auxiliary space** (extra memory beyond the input) is **O(1)**: a loop variable and a counter. A search that returns all matches also needs room for that list. Real engines differ in detail, so read these as shapes of growth, not stopwatch times.

**Can anything beat n?** Not without extra knowledge. In unordered data, an algorithm that skipped even one item might have skipped the one holding the target, so every item must be looked at. To do better you need a sorted order (binary search, next topic) or an index built in advance (hash tables, Phase 5).

### C.6 The sentinel idea

A plain scan asks two questions for every item: "have I run off the end?" and "is this the target?". A **sentinel**, a guard value placed so that the loop is certain to stop, removes the first question. The recipe:

1. Remember the last item, and overwrite it with the target. Now a match exists, so the loop cannot run past the end.
2. Scan with only the "is this the target?" test.
3. Put the last item back.
4. Decide whether the hit was real: it is real if it happened before the last index, or if the original last item was the target. Otherwise only the guard matched, and the answer is "not found".

Trade-offs: the loop does about half the tests, but JavaScript checks array bounds itself, so the gain here is small. The idea matters more in lower-level languages. The array is changed for a moment, so it cannot be read-only or shared with code running at the same time, and the restore and the final check are steps people forget.

### C.7 Other shapes to search

- **Strings.** A string is a row of characters, so the same loop reads `text[index]` and compares with `===`. `'A' === 'a'` is false. (Finding a whole word inside a text is a scan inside a scan, covered in [Strings as Data Structures](../../05-data-structures/02-strings-as-data-structures/lesson.md).)
- **Arrays of objects.** Compare one field, such as `orders[index].id === wantedId`. Return the object itself when you want the item and the index when you want the position.
- **Grids.** Use two loops, rows outside and columns inside. Rows top to bottom, left to right in each row, is **row-major order**, and "first" means first in that order. To leave both loops at once, `return` from inside a function: a `break` only leaves the inner loop. Here n is the number of cells.
- **Sequences without positions.** A linked list or a stream of incoming data has no `items[index]`; you can only ask for "the next one". Linear search is then the only option.

### C.8 When linear search is the right answer

| Situation | Why linear search fits |
|---|---|
| Unsorted data, searched once or a few times | Sorting costs more than one scan, and an index costs about n steps to build. |
| A small collection (a few dozen items) | Anything cleverer costs more to set up than it saves. |
| Data that changes all the time | Keeping a sorted order or an index up to date costs work at every change. |
| A rule rather than an exact value ("the first order above 100") | There is no single key to index or to halve on. |
| A source with no positions (list, stream, file) | Items can only be visited in order. |
| You need every match, or the best by a rule | Every item must be seen anyway. |
| Hits are usually near the front (newest first) | The average cost is far below n. |

It is the wrong tool when the data is **large**, searched **many times** by an exact key, and could be sorted or hashed. Rough rule: `m` scans over `n` items cost about `m * n` comparisons, while building a lookup once costs about `n` steps and then about 1 step per search.

## D. Syntax and rules

Linear search needs no new JavaScript. It is a loop with a `return` inside, in a few repeatable shapes.

**Template 1: first occurrence (forward).**

```js
for (let index = 0; index < items.length; index++) {
  if (items[index] === target) {
    return index;   // early exit: the answer is known
  }
}
return -1;          // reached only after every item was tested
```

- `index < items.length` stops after the last item, because the last index is `length - 1`.
- `return index;` inside the loop ends the whole function at the first hit.
- `return -1;` sits after the loop, never inside an `else`, because one mismatch proves nothing about the rest.

**Template 2: last occurrence (backward).** Start at `items.length - 1`, test `index >= 0`, use `index--`. The first hit is the last occurrence.

**Template 3: all occurrences.** Create `const positions = [];` before the loop, `positions.push(index)` on a hit, and no early `return`. Return `positions` (an empty array means none).

**Template 4: a rule as a parameter.** Replace `items[index] === target` by `rule(items[index])`. Calling a rule needs parentheses; passing one to a function uses just its name, as in `findFirstWhere(items, isBig)`.

**Template 5: counting comparisons.** Put `comparisons += 1;` at the top of the loop body, before the `if`. Placed after the `if`, a hit would return before the counter moved, and the count would be one short.

**Template 6: grid.** Loop `row` from `0` to `grid.length - 1`, and inside it loop `col` from `0` to `grid[row].length - 1`. Return `{ row, col }` from the middle of the inner loop. Use `grid[row].length` and not `grid[0].length`, so that rows of different lengths also work.

**Template 7: sentinel.** See Example 4.

Rules, with their reasons:

1. **Decide the "not found" answer first, and write it in a comment.** The caller needs to know what to test.
2. **Know what `===` compares.** Numbers, strings and booleans are compared by value. Two objects are equal only if they are the very same object, so `{ id: 9 } === { id: 9 }` is false: search by a field. `NaN === NaN` is false too (use `Number.isNaN(item)`).
3. **Test results explicitly:** `index !== -1`, never `if (index)`.
4. **Do not change the data you search.** The sentinel is the one exception, and it puts everything back.
5. **State what n is** (items, characters or cells) in a complexity.

## E. Code examples

### Example 1: Linear search with a comparison counter

**The problem in words.** Find a number and report the position and the number of comparisons, so we can check the claims of section C.5.

**The plan.**

```text
comparisons = 0
for each index from the front:
    comparisons = comparisons + 1
    if the item equals the target: return the index and comparisons
return -1 and comparisons
```

```js
function linearSearch(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    comparisons += 1;
    if (items[index] === target) {
      return { index, comparisons };
    }
  }
  return { index: -1, comparisons };
}

const shelf = [40, 15, 72, 15, 8, 99, 23, 61];
console.log('40:', linearSearch(shelf, 40));
console.log('72:', linearSearch(shelf, 72));
console.log('61:', linearSearch(shelf, 61));
console.log('50:', linearSearch(shelf, 50));
console.log('empty:', linearSearch([], 50));
```

```output
40: { index: 0, comparisons: 1 }
72: { index: 2, comparisons: 3 }
61: { index: 7, comparisons: 8 }
50: { index: -1, comparisons: 8 }
empty: { index: -1, comparisons: 0 }
```

**Line by line.**

1. `let comparisons = 0;` starts the counter before the loop, so it survives every pass.
2. `comparisons += 1;` runs once per item tested, before the test.
3. `return { index, comparisons };` is shorthand for `{ index: index, comparisons: comparisons }` and leaves the function at the first hit.
4. `return { index: -1, comparisons };` runs only if the loop finished.
5. The calls show the best case (40, 1 comparison), a middle hit, the worst hit (61, last place, 8), the worst miss (50, all 8) and an empty list (0).

### Example 2: First, last and all occurrences

**The problem in words.** The shelf holds `15` twice. Find its first, last and every position.

```js
function firstIndex(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

function lastIndex(items, target) {
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

function allIndexes(items, target) {
  const positions = [];
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      positions.push(index);
    }
  }
  return positions;
}

const shelf = [40, 15, 72, 15, 8, 99, 23, 61];
console.log('first 15:', firstIndex(shelf, 15));
console.log('last 15:', lastIndex(shelf, 15));
console.log('all 15:', allIndexes(shelf, 15).join(', '));
console.log('all 50:', allIndexes(shelf, 50).length, 'matches');
```

```output
first 15: 1
last 15: 3
all 15: 1, 3
all 50: 0 matches
```

**Line by line.**

1. `firstIndex` is Template 1.
2. `lastIndex` starts at `items.length - 1` and counts down to `0`. The first hit it sees is the last occurrence, so it can stop there.
3. `allIndexes` never returns inside the loop: a match is stored with `push` and the scan goes on, so it always tests every item.

### Example 3: Searching by a rule, in objects and in a grid

**The problem in words.** Find the first order above 100, and the first free seat in a seating grid.

```js
function findFirstWhere(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index])) {
      return items[index];
    }
  }
  return undefined;
}

function findInGrid(grid, rule) {
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (rule(grid[row][col])) {
        return { row, col };
      }
    }
  }
  return null;
}

const orders = [
  { id: 'A1', total: 30 },
  { id: 'B7', total: 120 },
  { id: 'C3', total: 250 },
];
const bigOrder = findFirstWhere(orders, (order) => order.total > 100);
console.log('first order over 100:', bigOrder.id);
console.log('order over 900:', findFirstWhere(orders, (order) => order.total > 900));

const seats = [
  ['taken', 'taken', 'taken'],
  ['taken', 'free', 'free'],
];
console.log('first free seat:', findInGrid(seats, (seat) => seat === 'free'));
console.log('broken seat:', findInGrid(seats, (seat) => seat === 'broken'));
```

```output
first order over 100: B7
order over 900: undefined
first free seat: { row: 1, col: 1 }
broken seat: null
```

**Line by line.**

1. `rule(items[index])` calls the function we were given with one item and gets `true` or `false`.
2. `return items[index];` hands back the matching object itself, not a copy. `return undefined;` says "no item passed".
3. `findInGrid` has a loop inside a loop and reads `grid[row].length` for each row.
4. `return { row, col };` from inside the inner loop leaves both loops at once.
5. `(order) => order.total > 100` is an arrow function: a short rule written where it is needed.

### Example 4: The sentinel search

**The problem in words.** Find a number without testing `index < items.length` on every step, and leave the array as it was.

**The plan.**

```text
if the list is empty: return -1
save the last item, then overwrite it with the target (the guard)
index = 0
while items[index] is not the target: index = index + 1
put the saved last item back
if index is before the last position, or the saved item was the target: return index
otherwise return -1
```

```js
function sentinelSearch(items, target) {
  const lastIndex = items.length - 1;
  if (lastIndex < 0) {
    return -1;
  }
  const savedLast = items[lastIndex];
  items[lastIndex] = target;
  let index = 0;
  while (items[index] !== target) {
    index += 1;
  }
  items[lastIndex] = savedLast;
  if (index < lastIndex || savedLast === target) {
    return index;
  }
  return -1;
}

const shelf = [40, 15, 72, 15, 8, 99, 23, 61];
console.log('8:', sentinelSearch(shelf, 8));
console.log('61:', sentinelSearch(shelf, 61));
console.log('50:', sentinelSearch(shelf, 50));
console.log('shelf afterwards:', shelf.join(' '));
```

```output
8: 4
61: 7
50: -1
shelf afterwards: 40 15 72 15 8 99 23 61
```

**Line by line.**

1. The empty list is handled first, because there is no last item to overwrite.
2. `savedLast` remembers what the last slot really held, and `items[lastIndex] = target;` plants the guard.
3. `while (items[index] !== target)` has one test only. It stops at the first real hit or, at worst, at the guard.
4. `items[lastIndex] = savedLast;` restores the array before anything else.
5. A hit before `lastIndex` is real. A hit at `lastIndex` is real only if the saved item was the target (the case `61`). Otherwise only the guard matched (the case `50`).
6. The last line proves that the shelf is unchanged.

### Example 5: Measuring the average

**The problem in words.** Test the claim "the average cost for a present target is (n + 1) / 2" by searching for every item once.

```js
function comparisonsFor(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    comparisons += 1;
    if (items[index] === target) {
      return comparisons;
    }
  }
  return comparisons;
}

function averageHitComparisons(size) {
  const items = [];
  for (let value = 0; value < size; value++) {
    items.push(value);
  }
  let total = 0;
  for (let target = 0; target < size; target++) {
    total += comparisonsFor(items, target);
  }
  return total / size;
}

for (const size of [8, 100, 1000]) {
  const items = [];
  for (let value = 0; value < size; value++) {
    items.push(value);
  }
  const missCost = comparisonsFor(items, -1);
  console.log('n =', size, '| best 1 | worst', missCost, '| average hit', averageHitComparisons(size));
}
```

```output
n = 8 | best 1 | worst 8 | average hit 4.5
n = 100 | best 1 | worst 100 | average hit 50.5
n = 1000 | best 1 | worst 1000 | average hit 500.5
```

**Line by line.**

1. `averageHitComparisons` builds the list `0, 1, ..., size - 1`, searches for each value once and adds the costs. The target at index `k` costs `k + 1`.
2. The total is `1 + 2 + ... + size`, and dividing by `size` gives `(size + 1) / 2`: `4.5`, `50.5`, `500.5`.
3. Searching for `-1` (never in the list) shows the worst case: every item is tested.

## F. Manual dry runs

### Dry run 1: Counted search for 72

`linearSearch([40, 15, 72, 15, 8, 99, 23, 61], 72)`

| Step | index | items[index] | equals 72? | comparisons after |
|---|---|---|---|---|
| 1 | 0 | 40 | no | 1 |
| 2 | 1 | 15 | no | 2 |
| 3 | 2 | 72 | yes, `return { index: 2, comparisons: 3 }` | 3 |

Items 3 to 7 were never looked at.

### Dry run 2: Last occurrence by scanning backward

`lastIndex([40, 15, 72, 15, 8, 99, 23, 61], 15)`

| Step | index | items[index] | equals 15? | Action |
|---|---|---|---|---|
| 1 | 7 | 61 | no | `index--` |
| 2 | 6 | 23 | no | `index--` |
| 3 | 5 | 99 | no | `index--` |
| 4 | 4 | 8 | no | `index--` |
| 5 | 3 | 15 | yes | `return 3` |

Five comparisons. A forward scan that remembers the latest hit would always make 8.

### Dry run 3: The sentinel search for a missing value

`sentinelSearch([4, 8, 15, 16], 99)`. Here `lastIndex` is 3 and `savedLast` is 16.

| Step | items now | index | items[index] | Action |
|---|---|---|---|---|
| after the guard | 4, 8, 15, 99 | 0 | 4 | not 99, `index` becomes 1 |
| 2 | 4, 8, 15, 99 | 1 | 8 | not 99, `index` becomes 2 |
| 3 | 4, 8, 15, 99 | 2 | 15 | not 99, `index` becomes 3 |
| 4 | 4, 8, 15, 99 | 3 | 99 | equals 99, the loop stops |
| restore | 4, 8, 15, 16 | 3 | | `3 < 3` is false and `16 === 99` is false, so `return -1` |

## G. Common mistakes

### Mistake 1: Giving up at the first mismatch

**What you will see.** A target that is in the list is reported as missing.

```js
function indexOfGivesUp(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    } else {
      return -1; // wrong: one mismatch settles nothing
    }
  }
  return -1;
}

console.log(indexOfGivesUp([4, 8, 15], 15));
```

```output
-1
```

**Why it happens.** The `else` runs on the first item (not 15) and returns before 15 is reached. A mismatch rules out one item only.

**How to fix it.** Delete the `else`. Put `return -1` after the loop, where it runs only when every item has been tested.

### Mistake 2: Using the index as a yes or no

**What you will see.** A person at position 0 is "not in the queue", and a missing person "is".

```js
function indexOfValue(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

const queue = ['Ana', 'Ben', 'Cy'];
if (indexOfValue(queue, 'Ana')) {
  console.log('Ana is in the queue');
} else {
  console.log('Ana is NOT in the queue');
}
if (indexOfValue(queue, 'Zed')) {
  console.log('Zed is in the queue');
}
```

```output
Ana is NOT in the queue
Zed is in the queue
```

**Why it happens.** `if` treats `0` as false and every other number, including `-1`, as true.

**How to fix it.** Compare explicitly: `indexOfValue(queue, 'Ana') !== -1`.

### Mistake 3: Running one step past the end

**What you will see.** A crash, but only when the target is missing.

```js
function findOrderIndex(orders, wantedId) {
  for (let index = 0; index <= orders.length; index++) {
    if (orders[index].id === wantedId) {
      return index;
    }
  }
  return -1;
}

const orders = [{ id: 'A1' }, { id: 'B7' }];
console.log(findOrderIndex(orders, 'B7'));
try {
  console.log(findOrderIndex(orders, 'Z9'));
} catch (error) {
  console.log('crash:', error.message);
}
```

```output
1
crash: Cannot read properties of undefined (reading 'id')
```

**Why it happens.** `<=` lets `index` reach `orders.length`, one slot past the last item. `orders[2]` is `undefined`, and reading `.id` of it fails. A hit returns before that point, so the bug hides until a miss.

**How to fix it.** Use `index < orders.length`. The last valid index is `length - 1`.

### Mistake 4: Comparing objects, or NaN, with `===`

**What you will see.** An object that is clearly in the list is "not found".

```js
function indexOfRecord(records, wanted) {
  for (let index = 0; index < records.length; index++) {
    if (records[index] === wanted) {
      return index;
    }
  }
  return -1;
}

const records = [{ id: 7 }, { id: 9 }];
console.log(indexOfRecord(records, { id: 9 }));
console.log(indexOfRecord(records, records[1]));
console.log(indexOfRecord([1, NaN, 3], NaN));
```

```output
-1
1
-1
```

**Why it happens.** `===` on objects asks "the very same object?", and `{ id: 9 }` written again is a new object. `NaN` is not equal to anything, itself included.

**How to fix it.** Compare a field (`records[index].id === wanted.id`), or compare a rule you wrote. For `NaN`, test `Number.isNaN(items[index])`.

### Mistake 5: A `break` that only leaves the inner loop

**What you will see.** The grid search reports the last match instead of the first.

```js
function findInGridWrong(grid, target) {
  let found = null;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (grid[row][col] === target) {
        found = { row, col };
        break; // leaves only the inner loop
      }
    }
  }
  return found;
}

const grid = [
  [1, 7, 3],
  [4, 5, 7],
];
console.log(findInGridWrong(grid, 7));
```

```output
{ row: 1, col: 2 }
```

**Why it happens.** After `break` the outer loop moves on to the next row and overwrites `found`. The first match was at row 0, column 1.

**How to fix it.** Use `return { row, col };` inside the inner loop, which ends the whole function.

### Mistake 6: A sentinel search without the final check

**What you will see.** A missing value is reported at the last position.

```js
function sentinelWithoutCheck(items, target) {
  const lastIndex = items.length - 1;
  const savedLast = items[lastIndex];
  items[lastIndex] = target;
  let index = 0;
  while (items[index] !== target) {
    index += 1;
  }
  items[lastIndex] = savedLast;
  return index; // wrong: the guard may be the only match
}

console.log(sentinelWithoutCheck([4, 8, 15, 16], 99));
```

```output
3
```

**Why it happens.** The loop stopped on the guard at index 3, and the function treated that as a real hit.

**How to fix it.** After restoring the array, return `index` only if `index < lastIndex || savedLast === target`, and `-1` otherwise. Always restore the last item before returning.

## H. Guided exercises

### Guided exercise 1: Predict the comparisons

For `[9, 4, 7, 4, 1, 5]`, how many comparisons does each search make? (a) first `4`, forward; (b) last `4`, backward; (c) `6`, forward; (d) all `4`s.

<details><summary>Check your answer</summary>

(a) 2: the items `9` and `4` are tested, then the scan stops. (b) 3: scanning from the back tests `5`, `1` and then `4` at index 3, which is the last `4`. (c) 6: the target is missing, so every item is tested. (d) 6: collecting all matches never stops early. The forward scan for the first `4` and the backward scan for the last `4` found different items at different costs.

</details>

### Guided exercise 2: Fill in the template

This function should return the index of the **last** item that is below a limit, or `-1`. Fill the three blanks `___`.

```text
function lastBelow(numbers, limit) {
  for (let index = ___; index >= 0; index--) {
    if (___) {
      return index;
    }
  }
  return ___;
}
```

<details><summary>Check your answer</summary>

The loop starts at `numbers.length - 1`, the test is `numbers[index] < limit`, and the final value is `-1`. For `lastBelow([3, 9, 2, 8], 5)` the scan tests `8` (no), then `2` (yes) and returns `2`.

</details>

### Guided exercise 3: Is linear search the right tool?

For each situation, answer "linear search is fine" or "use something else", and say why. (1) Find the first overdue invoice in today's 40 invoices. (2) Look up a customer by id among five million customers, 10,000 times a day. (3) Find the first line of a 300-line log containing the word ERROR. (4) Find all products under 10 dollars in an unsorted catalogue.

<details><summary>Check your answer</summary>

(1) Fine: a small list, a rule instead of a key, searched once. (2) Something else: 10,000 scans of up to five million items is far too much work. Build a lookup table (hash map) once, or keep the customers sorted and use binary search. (3) Fine: a rule over data read in order. (4) Fine: you need every match, so every item must be seen however the data is stored.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems about the search algorithm itself: result reports and comparison counts, first, last and all occurrences, strings, objects and grids, the sentinel idea, best, average and worst case, small classes that keep statistics, and deciding when a scan is the right tool. Each has a full solution with a dry run and a complexity note.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, working an example by hand before you code.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write down the best, worst and average case of your solution before running it.
4. For 31 to 40, test an empty list and a one-item list first.
5. Treat 41 to 50 as design practice: say aloud why your scan may stop where it stops.

## J. Mastery checklist

- [ ] I can explain, in two sentences, why a linear search may say "not found" only after testing every item.
- [ ] I can write the first-occurrence, last-occurrence and all-occurrences scans from memory.
- [ ] I can add a comparison counter in the right place and predict its value for a given input by hand.
- [ ] I can state the best, worst and average number of comparisons for a list of n items and explain where `(n + 1) / 2` comes from.
- [ ] I can search an array of objects by a field, a string by character, and a grid in row-major order, stopping early.
- [ ] I can write a sentinel search that restores the array and returns the right answer when only the guard matches.
- [ ] I can say what n means for a string, an array and a grid when stating the cost.
- [ ] I can name at least four situations where linear search is the right choice and two where it is not.
- [ ] I can find and fix a search that gives up too early, runs past the end, or leaves only one loop of a grid search.

## K. Revision

### Recap

A linear search tests the items one after another until it finds the target or runs out. It is correct because, before each test, every earlier item has been tested and rejected. It costs 1 comparison at best, n at worst and about n / 2 on average when the target is present, with O(1) extra space. Variations change the direction, the stopping rule and what is remembered. A sentinel trades a restore step for fewer loop tests. Without a sorted order or a prepared index, nothing beats a scan in the worst case, so it is the right tool for small, changing, rule-based or one-off searches.

### Rules to remember

- Return from inside the loop on a hit, and return the "not found" value after the loop, never inside an `else`.
- Never test a position as a yes or no: compare with `-1`.
- A scan for all matches, a count or a best value must see every item, unless a known best possible value lets it stop early.
- Count a comparison once per item tested, before the test.
- Best case 1, worst case n, average (n + 1) / 2 for a present target, n for a missing one. Say what n is.
- Objects are compared by identity with `===`: search by a field. `NaN` never equals anything.
- Leave both loops of a grid search with `return`, not `break`.
- A sentinel must be restored, and its hit must be checked for being real.

### Self-test

1. A list has 1,000 items and your target is missing. How many comparisons does a linear search make, and why can it not make fewer?

<details><summary>Answer</summary>

1,000. Any untested item might be the target, and the list has no order that could rule out items in bulk, so "missing" can only be said after all 1,000 tests.

</details>

2. Why does `lastIndex` scan from the back instead of from the front?

<details><summary>Answer</summary>

The first hit from the back is the last occurrence, so the scan can stop there. A forward scan must continue to the end to be sure no later occurrence exists.

</details>

3. Where must `comparisons += 1` go in the scan, and what happens if you put it after the `if`?

<details><summary>Answer</summary>

It goes at the top of the loop body, before the test. After the `if`, a hit returns before the counter runs, so a hit at position p is counted as p - 1 comparisons, one short.

</details>

4. What are the two things you must do in a sentinel search before you can trust the answer?

<details><summary>Answer</summary>

Put the original last item back, and check that the hit was real: the index is before the last position, or the original last item equals the target. Otherwise only the guard matched and the answer is "not found".

</details>

5. You must find one customer by id, once, in an unsorted list of 500 customers. Should you sort the list first or build a lookup table? Why?

<details><summary>Answer</summary>

Neither. A single scan costs at most 500 comparisons. Sorting costs more than that, and building a lookup table costs about 500 steps before the first answer.

</details>

**Previous:** [Choosing the Right Data Structure](../../05-data-structures/11-choosing-data-structures/lesson.md) · **Next:** [Binary Search](../02-binary-search/lesson.md)
