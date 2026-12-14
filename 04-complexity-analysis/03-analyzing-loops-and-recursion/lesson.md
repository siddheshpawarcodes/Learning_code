# Analyzing Loops and Recursion

> **Phase 4 · Topic 3 of 4 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Big O Notation: Time and Space](../02-big-o-notation/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Big O gave you the vocabulary: constant, logarithmic, linear, quadratic, exponential. This topic gives you the skill that uses it: **reading code and working out how much work it does as the input grows, before you run it.**

- **Code review.** A page lists 10,000 orders and, for each order, scans a list of 10,000 customers. That is 100 million comparisons, and a reviewer who can read the two loops spots it in a minute.
- **Recursion that looks innocent.** A function answers `n = 20` instantly and takes minutes at `n = 50`. Drawing its calls as a tree shows why.
- **Interviews.** Almost every solution is followed by "what is the time and space complexity?", and the answer needs a reason.
- **Every later topic.** Merge sort's `n log n`, binary search's `log n`, tree walks and backtracking are all read from loops and recursion trees.

We will not use a stopwatch, because time depends on the machine and the engine. We **count operations with code**, and a count is the same on every machine.

## B. Prerequisites

- Big O classes and dropping constants: [Big O Notation: Time and Space](../02-big-o-notation/lesson.md).
- Counting steps and best and worst case: [What an Algorithm Is and How to Measure Efficiency](../01-measuring-algorithm-efficiency/lesson.md).
- Loops and nested loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Counters, functions and objects: [Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md), [Functions](../../01-javascript-fundamentals/09-functions/lesson.md) and [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Recursion and the call stack: [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md) and [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).

## C. Explanation from zero

### C.1 The one question to ask

To estimate a job you do not time one item. You ask: *how many items, and how many steps per item?* Analyzing code works the same way.

1. **Name `n`.** It is the size of the input: the length of a list or string, or the value of a number when the input is one number. With two inputs use two letters, `n` and `m`.
2. **Pick the basic operation.** This is the line that runs most often, usually the body of the deepest loop.
3. **Count how many times it runs, as a function of `n`.**
4. **Simplify.** Drop constants and smaller terms, as in the Big O lesson.

Unless told otherwise, give the **worst case**: the input that makes the code do the most work.

### C.2 Two ways of knowing: count it and reason it

A **counter** is a variable that starts at 0 and gets `+ 1` next to the line you care about. When the function ends, the counter *is* the exact answer for that input. **Reasoning** means reading the loops and working out a formula such as `n * (n - 1) / 2`.

Use both. Reason a formula, then check it against the counter for small inputs. If they disagree, one of them is wrong. **A formula you could not check is only a guess.**

### C.3 Single loops

| Loop | Passes (times the body runs) |
|---|---|
| `for (let i = 0; i < n; i += 1)` | `n` |
| `for (let i = 0; i < n; i += 2)` | `ceil(n / 2)` |
| `for (let i = a; i < b; i += s)` | `ceil((b - a) / s)` when `b > a`, otherwise 0 |
| `for (let i = 0; i < 100; i += 1)` | `100`, a constant that does not depend on `n` |

A bigger step divides the passes by a constant, so a step of 2 is still linear. A body with a fixed cost multiplies the total by a constant, which Big O drops. A `break` or `return` can stop a loop early, so the analysis states the worst case.

### C.4 Loops in a row, loops inside loops

Analogy: a hotel with `floors` floors and `rooms` rooms on each floor has `floors * rooms` rooms to clean. Cleaning the lobby and then the roof is two separate jobs, so their times add.

- **One block after another: add.** Two loops of `n` passes give `2n`, which is `O(n)`. Of two blocks in a row, the bigger one decides the class.
- **One block inside another, independent bounds: multiply.** `n` outer passes times `m` inner passes give `n * m`.
- **Inner bound depends on the outer variable: add up the inner counts.** Picture a theatre where row 1 has 1 seat, row 2 has 2 seats, up to row `n`. The total is `1 + 2 + ... + n`. Write the sum forwards and backwards:

```text
 1  +   2  + ... + (n-1) +  n
 n  + (n-1) + ... +   2   +  1
```

Every column adds up to `n + 1` and there are `n` columns, so two copies make `n * (n + 1)` and one copy is **`n * (n + 1) / 2`**. A loop with `j < i` adds `0 + 1 + ... + (n - 1)`, which is **`n * (n - 1) / 2`**. Both are about half of `n * n`, so both are `O(n^2)`. The half is a constant.

### C.5 Loops that halve or double

A 1,024-page phone book can be cut in half 10 times before one page is left. The number of halvings is the **logarithm base 2**, written `log2(n)`. In this lesson it means *how many times you can halve `n` before reaching 1*, rounded down when `n` is not a power of two.

| `n` | 1 | 2 | 4 | 8 | 1,024 | 1,048,576 |
|---|---|---|---|---|---|---|
| halvings until 1 | 0 | 1 | 2 | 3 | 10 | 20 |

A loop that **halves** (`size = Math.floor(size / 2)` until `size` is 1) makes `floor(log2(n))` passes. A loop that **doubles** (`size = 1; size < n; size *= 2`) is the same story backwards and makes `ceil(log2(n))` passes. Multiplying by 3 instead of 2 changes the count by a constant factor (about 1.58), so it is still `O(log n)`. When `n` is a number, dividing it by 10 until nothing is left makes as many passes as `n` has digits, and `for (let d = 2; d * d <= n; d += 1)` stops after about `sqrt(n)` passes.

Two combinations need care:

- **A halving loop inside a loop of `n` passes** does `n * log2(n)` work. The inner count does not depend on the outer variable, so we multiply: `O(n log n)`.
- **A loop of `size` passes inside a loop that doubles `size`** does `1 + 2 + 4 + ...`. The inner count depends on the outer variable, so we add. Each term is one more than the sum of all the terms before it (`1 + 2 + 4 = 7 = 8 - 1`), so the total is about `n`: `O(n)`, not `O(n log n)`.

### C.6 Hidden work

- **Function calls.** If a loop of `n` passes calls a helper that loops `i` times, the total is the sum of those costs, not just `n`.
- **Built-in methods.** `includes`, `indexOf`, `slice`, `concat`, `join` and `sort` all contain loops. `if (seen.includes(item))` inside a loop over `n` items is a loop inside a loop.
- **Nested syntax, not nested work.** A scan that walks through runs of equal letters has an inner `while` loop, but its index moves forward across the whole text exactly once, so the total is about `n` passes, not `n^2`. Ask: *how many times can the inner variable move in total?*

### C.7 Counting recursion: the recursion tree

A manager handles one form and hands a pile of `n - 1` to an assistant, who does the same: a **chain** of people. If every person hands two smaller piles to two assistants, the people form a **tree** that doubles at every level.

A **recursion tree** draws every call as a box, with arrows to the calls it makes. The first call is the **root**. Calls that make no further calls are the **leaves**. The tree gives two measurements:

- **Time:** the work in all the boxes added together. If every box does a fixed amount of work, that is the number of boxes. If a box also runs a loop, add that loop's passes.
- **Stack space:** the **depth**, the longest chain of boxes waiting on each other at the same moment. A call that is waiting for the calls it made sits on the call stack in a **frame**.

### C.8 Recurrences: the tree written as one line

A **recurrence** states what one call costs: `T(n) = (cost of the calls it makes) + (work it does itself)`. `T(n)` means "total work for input size `n`". To solve one, **unroll** it:

```text
T(n) = c + T(n-1) = c + c + T(n-2) = ... = n*c + T(0)      so T(n) grows like n
```

Unrolling finds a pattern but is not a proof. We guess from the tree, then **check the guess by counting with code**.

| Recurrence | Example | Total (exact or growth) | Stack depth |
|---|---|---|---|
| `T(n) = T(n-1) + c` | countdown | `n + 1` calls, `O(n)` | `n + 1` |
| `T(n) = T(n-1) + n` | a loop of `n` in each call | `n(n+1)/2` passes, `O(n^2)` | `n + 1` |
| `T(n) = T(n/2) + c` | halving | `floor(log2 n) + 1` calls, `O(log n)` | same |
| `T(n) = T(n/2) + n` | shrinking scans | under `2n`, `O(n)` | `log n` |
| `T(n) = 2T(n/2) + c` | largest by splitting | `2n - 1` calls, `O(n)` | `log n` |
| `T(n) = 2T(n/2) + n` | merge-shaped | `n log2 n + n`, `O(n log n)` | `log n` |
| `T(n) = 2T(n-1) + c` | Towers of Hanoi | `2^(n+1) - 1` calls, `O(2^n)` | `n + 1` |
| `T(n) = T(n-1) + T(n-2) + c` | naive Fibonacci | about `1.6^n` calls, `O(2^n)` | `n` |

For divide-and-conquer shapes, fill a **tree table** with one row per level: how many boxes, how big each is, how much work each does. For `T(n) = 2T(n/2) + n`, level `k` has `2^k` boxes of size `n / 2^k`, so every level does `n` work. With about `log2(n)` levels, the total is about `n * log2(n)`.

### C.9 Stack space is depth, not calls

Time counts **all** the boxes. Stack space counts the **tallest chain** alive together. Naive Fibonacci makes exponentially many calls but never has more than `n` waiting at once: time `O(2^n)`, stack space `O(n)`. A halving recursion needs `O(log n)` stack. A countdown needs `n + 1` frames where the loop version needs `O(1)` extra space. JavaScript allows roughly ten thousand frames (the exact limit varies), so `countdown(100000)` ends with a `RangeError`, while a halving recursion on the same input needs about 17 frames.

Recursion can also copy memory: `items.slice(1)` in every call copies about `n^2 / 2` elements in total, while passing an index copies nothing.

## D. Syntax and rules

There is no new JavaScript. Analysis uses ordinary loops and functions, plus two instrumentation templates and a few formulas.

**Template 1: a counter in a loop.**

```js
let passes = 0;
for (let i = 0; i < n; i += 1) {
  passes += 1; // placed beside the line we are counting
}
```

**Template 2: a tracker for recursion.** One object holds the counts and every call receives the same object. Objects are shared by reference, so all calls update the same numbers.

```js
function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}
```

A recursive function calls `enter(tracker)` first, does its work, calls `leave(tracker)` last and then returns. `calls` is the number of boxes (time). `peakDepth` is the tallest chain (stack space).

| Sum | Value |
|---|---|
| `1 + 2 + ... + n` | `n(n+1)/2` |
| `1 + 2 + 4 + ... + 2^(k-1)` | `2^k - 1` |
| `n + n/2 + n/4 + ...` | less than `2n` |
| `n/1 + n/2 + n/3 + ... + n/n` | about `n * ln(n)` |

**Rules, with reasons:**

1. **State `n` before you state a complexity.** `O(n)` means nothing until we know what `n` measures.
2. **Count one chosen operation, and say which.** Mixed operations make a total meaningless.
3. **Dependent bound: sum. Independent bounds: multiply. Blocks in a row: add and keep the biggest.**
4. **A called function costs what it does, times how often it is called.**
5. **Recursion: time is the sum over all calls, space is the peak depth.** Mixing them up is the most common recursion mistake.
6. **Do not compute exact counts with `Math.log`.** Floating-point division can land just below a whole number: `Math.log(1000) / Math.log(10)` is `2.9999999999999996`. Count halvings or divisions with a loop.
7. **Compare `count(2n)` with `count(n)`.** About the same means constant, one more means logarithmic, twice means linear, four times means quadratic, eight times means cubic. If squaring `n` squares the count, it is exponential.

## E. Code examples

### Example 1: Counting four loop shapes

**The problem in words.** Count how many times the body runs for a single loop, two loops in a row, a loop inside a loop, and a triangle (the inner bound stops at the outer variable). Check the triangle against its formula.

**The plan.**

```text
for each shape: passes = 0, add 1 beside the body, return passes
for n = 1, 2, 4, 8, 16: print the four counts and the triangle formula
```

**The code and its verified output.**

```js
function countSingle(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    passes += 1;
  }
  return passes;
}

function countTwoLoops(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    passes += 1;
  }
  for (let j = 0; j < n; j += 1) {
    passes += 1;
  }
  return passes;
}

function countNested(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

function countTriangle(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

for (const n of [1, 2, 4, 8, 16]) {
  const formula = (n * (n - 1)) / 2;
  console.log(
    `n=${n}: single ${countSingle(n)}, two loops ${countTwoLoops(n)}, ` +
      `nested ${countNested(n)}, triangle ${countTriangle(n)} (formula ${formula})`
  );
}
```

```output
n=1: single 1, two loops 2, nested 1, triangle 0 (formula 0)
n=2: single 2, two loops 4, nested 4, triangle 1 (formula 1)
n=4: single 4, two loops 8, nested 16, triangle 6 (formula 6)
n=8: single 8, two loops 16, nested 64, triangle 28 (formula 28)
n=16: single 16, two loops 32, nested 256, triangle 120 (formula 120)
```

**Line by line.**

1. Each `count...` function starts `passes` at 0 and adds 1 beside the body, so the returned number is exactly how often the body ran.
2. `countTwoLoops` has two loops in a row: `n + n`. `countNested` has independent bounds: `n * n`.
3. `countTriangle` has `j < i`, so row `i` has `i` passes and the total is `0 + 1 + ... + (n - 1)`.
4. Doubling `n` doubles the first two columns and multiplies the nested column by 4. The triangle matches its formula on every row, which is our evidence that the formula is right.

### Example 2: Halving, doubling and two tricky combinations

**The problem in words.** Count the passes of a halving loop and a doubling loop. Then count a halving loop inside a loop of `n` passes, and a loop of `size` passes inside a doubling loop.

**The plan.**

```text
halving: size = n; while size > 1: size = floor(size / 2), count a pass
doubling: size = 1; while size < n: size = size * 2, count a pass
log inside linear: repeat the halving loop n times
linear inside doubling: for each size in 1, 2, 4, ...: count `size` passes
```

**The code and its verified output.**

```js
function countHalving(n) {
  let passes = 0;
  let size = n;
  while (size > 1) {
    size = Math.floor(size / 2);
    passes += 1;
  }
  return passes;
}

function countDoubling(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    passes += 1;
  }
  return passes;
}

// The inner count (the halvings of n) does not depend on i, so it is multiplied by n.
function countLogInsideLinear(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let size = n; size > 1; size = Math.floor(size / 2)) {
      passes += 1;
    }
  }
  return passes;
}

// The inner count (size) depends on the outer variable, so the counts are added up.
function countLinearInsideDoubling(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    for (let k = 0; k < size; k += 1) {
      passes += 1;
    }
  }
  return passes;
}

for (const n of [1, 8, 1000, 1024, 1000000]) {
  console.log(`n=${n}: halving ${countHalving(n)}, doubling ${countDoubling(n)}`);
}
console.log('log inside linear, n=1024:', countLogInsideLinear(1024));
console.log('linear inside doubling, n=1024:', countLinearInsideDoubling(1024));
```

```output
n=1: halving 0, doubling 0
n=8: halving 3, doubling 3
n=1000: halving 9, doubling 10
n=1024: halving 10, doubling 10
n=1000000: halving 19, doubling 20
log inside linear, n=1024: 10240
linear inside doubling, n=1024: 1023
```

**Line by line.**

1. `countHalving` copies `n` into `size` and halves it with `Math.floor` on every pass: `floor(log2(n))` passes.
2. `countDoubling` multiplies `size` by 2 until it reaches `n`. For 1000 the sizes are 1, 2, 4, ..., 512: 10 passes, one more than the halving count because 1000 is not a power of two.
3. `countLogInsideLinear` repeats the halving loop `n` times: `1024 * 10 = 10240`.
4. `countLinearInsideDoubling` adds `1 + 2 + ... + 512 = 1023`, about `n`. Multiplying `n` by `log2(n)` would have predicted 10,240.

### Example 3: Counting calls and depth

**The problem in words.** Run four recursions and report the number of calls and the deepest chain of waiting calls: a countdown (one call on `n - 1`), a halving function (one call on half), naive Fibonacci (two calls, on `n - 1` and `n - 2`) and a function that calls itself twice on `n - 1`.

**The plan.**

```text
tracker = { calls, depth, peakDepth }
every call: enter (calls + 1, depth + 1, update peak), do the work, leave (depth - 1)
```

**The code and its verified output.**

```js
function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function countdown(n, tracker) {
  enter(tracker);
  if (n > 0) {
    countdown(n - 1, tracker);
  }
  leave(tracker);
}

function halveDown(n, tracker) {
  enter(tracker);
  if (n > 1) {
    halveDown(Math.floor(n / 2), tracker);
  }
  leave(tracker);
}

function fibonacci(n, tracker) {
  enter(tracker);
  let result = n;
  if (n >= 2) {
    result = fibonacci(n - 1, tracker) + fibonacci(n - 2, tracker);
  }
  leave(tracker);
  return result;
}

function branchTwice(n, tracker) {
  enter(tracker);
  if (n > 0) {
    branchTwice(n - 1, tracker);
    branchTwice(n - 1, tracker);
  }
  leave(tracker);
}

function report(label, run) {
  const tracker = makeTracker();
  run(tracker);
  console.log(`${label}: calls ${tracker.calls}, peak depth ${tracker.peakDepth}`);
}

report('countdown(10)', (tracker) => countdown(10, tracker));
report('halveDown(1000)', (tracker) => halveDown(1000, tracker));
report('fibonacci(20)', (tracker) => fibonacci(20, tracker));
report('fibonacci(25)', (tracker) => fibonacci(25, tracker));
report('branchTwice(10)', (tracker) => branchTwice(10, tracker));
```

```output
countdown(10): calls 11, peak depth 11
halveDown(1000): calls 10, peak depth 10
fibonacci(20): calls 21891, peak depth 20
fibonacci(25): calls 242785, peak depth 25
branchTwice(10): calls 2047, peak depth 11
```

**Line by line.**

1. `enter` counts the call and the new waiting frame, and remembers the tallest stack so far. `leave` removes the frame just before the call returns, so `depth` is 0 again at the end.
2. `countdown(10)` visits 10, 9, ..., 0: eleven calls, all waiting at once at the bottom. That is `T(n) = T(n-1) + c`. `halveDown(1000)` visits 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1: ten calls, which is `T(n/2) + c`.
3. `fibonacci` stores its answer in a variable so that `leave(tracker)` runs before the `return`. Returning early would skip `leave` and leave the depth wrong.
4. Fibonacci calls grow by about 1.6 for every step in `n`, and `branchTwice` makes `2^(n+1) - 1` calls: exponential time. Yet the peak depth is only `n` and `n + 1`, because the stack holds one root-to-leaf chain at a time.
5. `report` runs any recursion with a fresh tracker, so the four recursions are measured the same way.

### Example 4: A tree table for `T(n) = 2T(n/2) + n`

**The problem in words.** Record how much work each *level* of the recursion tree does, for a function that makes two calls on half the size and also does `n` units of its own work (like the merge step of merge sort).

**The plan.**

```text
a box of size s does s units of its own work (1 unit for a size-1 leaf)
add that work to the row for its level
if s > 1: make two calls on size s / 2, one level deeper
```

**The code and its verified output.**

```js
function recordWork(size, level, workPerLevel) {
  const ownWork = size > 1 ? size : 1;
  if (level === workPerLevel.length) {
    workPerLevel.push(0);
  }
  workPerLevel[level] += ownWork;
  if (size > 1) {
    recordWork(size / 2, level + 1, workPerLevel);
    recordWork(size / 2, level + 1, workPerLevel);
  }
}

const workPerLevel = [];
recordWork(16, 0, workPerLevel);
console.log('work per level:', workPerLevel.join(' '));

let total = 0;
for (const work of workPerLevel) {
  total += work;
}
console.log('levels:', workPerLevel.length, 'total work:', total);
console.log('n * log2(n) + n =', 16 * 4 + 16);
```

```output
work per level: 16 16 16 16 16
levels: 5 total work: 80
n * log2(n) + n = 80
```

**Line by line.**

1. `ownWork` is the box's own work: its size, or 1 for a leaf. `workPerLevel.push(0)` opens a new row the first time the recursion reaches a new level.
2. `workPerLevel[level] += ownWork` adds the box to its row. The two recursive calls use `size / 2` and `level + 1`: two boxes of half the size, one row down.
3. Every row holds 16: 1 box of size 16, 2 of size 8, 4 of size 4, 8 of size 2, and 16 leaves of cost 1.
4. There are `log2(16) + 1 = 5` levels, so the total is `16 * 5 = 80`, which is `n * log2(n) + n`. We found the formula by reading the table and confirmed it with the counted total.

## F. Manual dry runs

### Dry run 1: The triangle loop for `n = 4`

Code: for `i` from 0 to 3, and inside it `j` from 0 while `j < i`, with `passes += 1` in the body.

| Outer `i` | Inner `j` values | `passes` after this row |
|---|---|---|
| 0 | none (`0 < 0` is false) | 0 |
| 1 | 0 | 1 |
| 2 | 0, 1 | 3 |
| 3 | 0, 1, 2 | 6 |

The result 6 equals `4 * 3 / 2`. The inner counts 0, 1, 2, 3 are the rows of the theatre from C.4.

### Dry run 2: The call tree of `fibonacci(4)`

Calls are numbered in the order they start. `Depth` is the number of frames waiting right after the call starts.

| Call # | Call | Depth | Returns |
|---|---|---|---|
| 1 | `fibonacci(4)` | 1 | 3 |
| 2 | `fibonacci(3)` | 2 | 2 |
| 3 | `fibonacci(2)` | 3 | 1 |
| 4 | `fibonacci(1)` | 4 | 1 |
| 5 | `fibonacci(0)` | 4 | 0 |
| 6 | `fibonacci(1)` | 3 | 1 |
| 7 | `fibonacci(2)` | 2 | 1 |
| 8 | `fibonacci(1)` | 3 | 1 |
| 9 | `fibonacci(0)` | 3 | 0 |

Nine calls (matching `2 * fib(5) - 1 = 2 * 5 - 1 = 9`) and a peak depth of 4. Call 7 starts only after the whole subtree of call 2 has finished, which is why the depth falls back to 2.

## G. Common mistakes

### Mistake 1: Multiplying when the inner bound depends on the outer variable

**What you will see.** A claim of `O(n log n)` for a loop whose real count is about `n`.

```js
function countDoublingWithInner(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    for (let k = 0; k < size; k += 1) {
      passes += 1;
    }
  }
  return passes;
}

const n = 256;
console.log('multiplying the two bounds predicts', n * 8);
console.log('counting gives', countDoublingWithInner(n));
```

```output
multiplying the two bounds predicts 2048
counting gives 255
```

**Why it happens.** The outer loop makes 8 passes, but the inner loop only reaches `n` on the very last pass. Earlier passes have much smaller inner loops.

**How to fix it.** Write out the inner count for each outer pass (1, 2, 4, ...) and add them up.

### Mistake 2: Missing the loop inside a built-in method

**What you will see.** A function that "has only one loop" and is slow for large inputs.

```js
function countComparisonsInDuplicateCheck(items) {
  const seen = [];
  let comparisons = 0;
  for (const item of items) {
    // seen.includes(item) hides a loop over `seen`; we write it out to count it.
    let found = false;
    for (const earlier of seen) {
      comparisons += 1;
      if (earlier === item) {
        found = true;
        break;
      }
    }
    if (!found) {
      seen.push(item);
    }
  }
  return comparisons;
}

const distinct = [];
for (let value = 0; value < 1000; value += 1) {
  distinct.push(value);
}
console.log('comparisons for 1000 distinct items:', countComparisonsInDuplicateCheck(distinct));
```

```output
comparisons for 1000 distinct items: 499500
```

**Why it happens.** `includes` is a loop over the whole array. A loop of `n` passes that calls it does `0 + 1 + ... + (n - 1) = n(n - 1)/2` comparisons: 499,500 here.

**How to fix it.** List every built-in call inside a loop and ask what it costs. A later topic replaces the scan with a `Set`, which brings the whole function down to `O(n)`.

### Mistake 3: A counter that resets on every call

**What you will see.** The counted calls are always 1, whatever the input.

```js
function badCountdown(n) {
  let calls = 0; // a new variable in every call
  calls += 1;
  if (n > 0) {
    badCountdown(n - 1);
  }
  return calls;
}

console.log(badCountdown(5));
```

```output
1
```

**Why it happens.** `let calls = 0` creates a fresh variable each time the function runs, and each call updates only its own. The updates never meet.

**How to fix it.** Share one counter by passing a tracker object (Template 2).

### Mistake 4: Mixing up calls and depth

**What you will see.** "Naive Fibonacci uses exponential memory because it makes exponentially many calls."

**Why it happens.** Time counts every box of the recursion tree. Memory counts only the frames waiting at one moment, which is one root-to-leaf chain. In Example 3, `fibonacci(25)` made 242,785 calls with a peak depth of 25.

**How to fix it.** Ask two separate questions: *how many boxes?* (time) and *how tall is the tallest chain?* (stack space).

### Mistake 5: Forgetting the work inside each call

**What you will see.** A recursion called linear (`n` calls) that is slow at large `n`.

```js
function triangleWork(n, tracker) {
  tracker.calls += 1;
  if (n === 0) {
    return;
  }
  for (let i = 0; i < n; i += 1) {
    tracker.passes += 1; // a loop of n passes inside every call
  }
  triangleWork(n - 1, tracker);
}

const tracker = { calls: 0, passes: 0 };
triangleWork(100, tracker);
console.log('calls', tracker.calls, 'loop passes', tracker.passes);
```

```output
calls 101 loop passes 5050
```

**Why it happens.** The number of calls is linear, but each call also runs a loop, so the total is `T(n) = T(n-1) + n`, which is `n(n+1)/2` passes.

**How to fix it.** Total work is the sum of every box's own work, not just the number of boxes.

## H. Guided exercises

### Guided exercise 1: Count a dependent loop

```text
for (let i = 1; i <= n; i += 1) {
  for (let j = i; j <= n; j += 1) {
    passes += 1;
  }
}
```

Write the inner count for each `i` when `n = 5`, add them up, and give the formula and the class.

<details><summary>Check your answer</summary>

The inner counts for `i = 1` to `5` are `5, 4, 3, 2, 1`, which add up to 15. In general the total is `n + (n-1) + ... + 1 = n(n+1)/2`, so `O(n^2)`. The inner bound depends on `i`, so we added instead of multiplying.

</details>

### Guided exercise 2: Write and unroll a recurrence

```js
function total(n) {
  if (n === 0) {
    return 0;
  }
  let sum = 0;
  for (let i = 0; i < n; i += 1) {
    sum += i;
  }
  return sum + total(n - 1);
}
```

Write the recurrence for the loop passes, unroll it, and give the time class and the stack depth.

<details><summary>Check your answer</summary>

Each call does `n` passes and makes one call on `n - 1`, so `T(n) = T(n-1) + n` with `T(0) = 0`. Unrolling gives `n + (n-1) + ... + 1 = n(n+1)/2`: time `O(n^2)`. The stack depth is `n + 1`, so the stack space is `O(n)`.

</details>

### Guided exercise 3: Find the hidden loop

```js
function countDistinctWords(words) {
  const distinct = [];
  for (const word of words) {
    if (!distinct.includes(word)) {
      distinct.push(word);
    }
  }
  return distinct.length;
}
```

Let `n` be the number of words. Give the worst-case time and the auxiliary space.

<details><summary>Check your answer</summary>

`includes` scans `distinct`, which grows by one for each new word. If all words differ, the scans cost `0 + 1 + ... + (n-1) = n(n-1)/2`: worst-case time `O(n^2)`. The auxiliary space is `O(n)` for `distinct`.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: counting loops and calls, closed-form formulas, unusual loop headers, recursion trees, stack limits and small whole-program analyses. Every solution counts operations instead of timing them, and most check a formula against the counter.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, and tabulate the counts for small inputs.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write the formula on paper first, then check it with the counter.
4. For 31 to 40, name the recurrence or the sum before you write code.
5. Treat 41 to 50 as challenges. Do not open a solution before you have attempted the problem.

## J. Mastery checklist

- [ ] I can state what `n` means before I state a complexity.
- [ ] I can count the passes of a loop with a start, a stop and a step, with a counter and with a formula.
- [ ] I can decide whether to add, multiply or sum for loops in a row, nested independently, and nested with a dependent bound.
- [ ] I can derive `n(n+1)/2` and use it for a triangular loop.
- [ ] I can explain why a doubling outer loop with a growing inner loop is linear, not `n log n`.
- [ ] I can find the loop hidden inside a built-in method and add its cost.
- [ ] I can count the calls and the peak depth of a recursive function with a tracker object.
- [ ] I can write and unroll `T(n) = T(n-1) + c`, `T(n/2) + c`, `2T(n/2) + n` and `2T(n-1)`.
- [ ] I can fill a tree table for a divide-and-conquer recursion.
- [ ] I can explain why naive Fibonacci is `O(2^n)` in time but `O(n)` in stack space.

## K. Revision

### Recap

To analyze code, pick the basic operation and count how often it runs. Loops in a row add, independent nested loops multiply, and a nested loop whose bound depends on the outer variable is summed, which gives triangles. Loops that halve or double make about `log2(n)` passes. Hidden loops (function calls and built-in methods) must be added. For recursion, draw the tree: the number of boxes plus the loops inside them is the time, and the tallest chain is the stack space. Check every formula by counting with code.

### Rules to remember

- State `n` first, pick one operation to count, and give the worst case unless told otherwise.
- Blocks in a row add. Independent nested blocks multiply. A dependent bound means: sum the inner count over every outer pass.
- `1 + 2 + ... + n = n(n+1)/2`. A halving or doubling loop makes about `log2(n)` passes.
- Built-in methods contain loops, and a called function costs what it does times how often it is called.
- Recursion: time is the work in all the calls, stack space is the peak depth.
- Check formulas against a counter, and never use `Math.log` for exact counts.

### Self-test

1. A loop `for (let i = 0; i < n; i += 3)` runs how many times for `n = 10`, and what is the class?

<details><summary>Answer</summary>

It runs for `i = 0, 3, 6, 9`, which is 4 passes (`ceil(10 / 3) = 4`). The class is `O(n)`, because the step only changes a constant factor.

</details>

2. An outer loop runs `i` from 1 to `n` and an inner loop runs `j` from 1 to `i`. How many times does the inner body run, and why not `n * n`?

<details><summary>Answer</summary>

`1 + 2 + ... + n = n(n+1)/2` times. The inner bound changes with every outer pass, so the inner counts are added, not multiplied. The class is `O(n^2)`.

</details>

3. A loop `for (let size = 1; size < n; size *= 2)` contains `for (let k = 0; k < size; k += 1)`. Is the total `O(n log n)`?

<details><summary>Answer</summary>

No. The inner count is `size`, which depends on the outer variable, so we add `1 + 2 + 4 + ...`. That stops at `2^ceil(log2 n) - 1`, which is less than `2n`. The total is `O(n)`.

</details>

4. For `T(n) = 2T(n/2) + n`, how much work does each level of the tree do, how many levels are there, and what is the total?

<details><summary>Answer</summary>

Each level does about `n` work (`2^k` boxes of size `n / 2^k`). There are about `log2(n) + 1` levels, so the total is about `n * log2(n)`: `O(n log n)`.

</details>

5. Naive `fibonacci(30)` makes more than 2.6 million calls. What is its stack space?

<details><summary>Answer</summary>

`O(n)` with `n = 30`: the peak depth is 30, because only one root-to-leaf chain of calls is alive at a time. Time is exponential, but space is linear.

</details>

**Previous:** [Big O Notation: Time and Space](../02-big-o-notation/lesson.md) · **Next:** [Brute Force vs Optimized Solutions](../04-brute-force-vs-optimized/lesson.md)
