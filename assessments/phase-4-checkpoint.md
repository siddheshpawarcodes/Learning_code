# Phase 4 Checkpoint: Complexity Analysis

> **Time:** about 75 minutes · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 4 topics of [Phase 4](../04-complexity-analysis/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. When a question has a number as its answer, work it out by hand and show the steps. When a question asks for a class, say what `n` is first.
2. Do **Part B** in your editor and terminal. Save each task in its own file (for example `my-practice/phase-4/task-1.js`). Write your tests from the examples **before** you write the function, and run them with `node:assert/strict`. Never use a clock or random numbers: in this phase every measurement is a step count.
3. Only then open the [answer key](#answer-key) and mark yourself.
4. Be honest when marking. Phase 5 onwards compares every structure and algorithm by its cost, so this checkpoint tells you whether you can read and state a cost reliably.

## Part A: Knowledge check (15 points, 1 point each)

1. What is an algorithm? Why is "correct first, then efficient" the right order? Give two reasons a stopwatch is a poor way to compare two algorithms, and say what we count instead.
2. A linear search returns as soon as it finds the target. You add `steps += 1` to count the items it looks at. Where must the counter go relative to the comparison and the `return`, and what must you do to the counter before each measurement?
3. A linear search runs on a list of `n = 100` items. How many items does it look at in the best case, the worst case, and (when the target is equally likely to be at any position) on average? What does the average assume?
4. A function takes 500 steps at `n = 1,000`. Name the growth (constant, logarithmic, linear, quadratic or cubic) if it takes (a) 500, (b) 550, (c) 1,000, (d) 2,000, (e) 4,000 steps at `n = 2,000`.
5. Write the eight growth classes in order, from slowest-growing to fastest-growing. Roughly how many times can 1,000,000 be halved before reaching 1?
6. Write the Big O class of (a) `3n² + 5n + 20` steps, (b) `n + n log n` steps, (c) exactly 100 steps whatever `n` is, (d) `n/2 + 10` steps. Why do we drop constants and lower-order terms?
7. Give the time class of each, saying what `n`, `a` and `b` mean: (a) one loop over `n` items, then a loop inside a loop over the same `n` items; (b) a loop over `n` items that calls `list.includes(item)` in its body, on a list of length `n`; (c) a loop over `a` items, then a separate loop over `b` items; (d) for each of `a` items, a loop over `b` items.
8. Give the cost of `items[i]`, `items.push(x)`, `items.shift()`, `items.includes(x)`, `items.slice()`, `items.sort((a, b) => a - b)` and `set.has(x)` for an array or set of `n` items.
9. What is the auxiliary space of (a) summing an array with a loop, (b) `[...items].reverse()`, (c) a recursive countdown from `n`? What is the difference between auxiliary space and total space? Why is `push` called `O(1)` amortized when one push can cost `O(n)`?
10. Without running the code, how many times does the body run for `n = 1000` in (a) `for (let i = 1; i < n; i *= 2)`, (b) `for (let i = 0; i < n; i += 5)`, (c) `for (let i = n; i > 0; i -= 3)`? Which of the three is logarithmic?
11. Inside `for (let i = 0; i < n; i += 1)` sits `for (let j = 0; j < i; j += 1)`. How many times does the inner body run in total for `n = 1000`? What is the formula for `1 + 2 + ... + m`, and what is the class of this code?
12. `countdown(n)` calls `countdown(n - 1)` until `n` is 0. How many calls does `countdown(5)` make, how deep does the call stack get, and what are the time and auxiliary space classes? Then: a function does `n` units of work, then calls itself on each half of its input. Write its recurrence and give its class.
13. Name four of the seven optimization levers and give the price of each. What should you write first and keep in the file, and why?
14. For `numbers = [3, 1, 4, 1, 5]`, write the prefix-sum table and use it to get the total of the items at indexes 1 to 3 (both included). Why does the table start with an extra 0?
15. A problem says `n` can be up to 100,000. With a planning budget of about 100 million simple steps per second, is an `O(n²)` brute force acceptable? What about `O(n log n)`? Give two situations where an optimization is not worth making.

## Part B: Coding tasks (30 points, 5 points each)

For every task, write your tests first. In every task, "a step" is exactly what the task says it is, so that your counts match the examples.

### Task 1: Search with a step count

Write `findWithSteps(items, target)` that returns `{ index, steps }`. `index` is the position of the first item equal to `target`, or `-1`. `steps` is the number of items looked at. Stop as soon as the target is found. Then write `averageHitSteps(n)`, which builds the list `[0, 1, ..., n - 1]`, searches for every value in it using `findWithSteps`, and returns the average number of steps (`0` when `n` is 0).

```text
findWithSteps([4, 8, 15, 16], 4)    ->  { index: 0, steps: 1 }
findWithSteps([4, 8, 15, 16], 16)   ->  { index: 3, steps: 4 }
findWithSteps([4, 8, 15, 16], 99)   ->  { index: -1, steps: 4 }
findWithSteps([], 1)                ->  { index: -1, steps: 0 }
averageHitSteps(4)                  ->  2.5
averageHitSteps(100)                ->  50.5
```

### Task 2: Classify growth with the doubling test

Write `classifyGrowth(stepsAt)`. `stepsAt` is a function that takes an input size `n` and returns the number of steps for that size. Compute `ratio = stepsAt(2000) / stepsAt(1000)` and return a class by these rules. If `stepsAt(1000)` is 0, return `'unknown'`.

| ratio | returns |
|---|---|
| exactly 1 | `'O(1)'` |
| above 1, below 1.5 | `'O(log n)'` |
| 1.5 up to (not including) 2.05 | `'O(n)'` |
| 2.05 up to (not including) 3 | `'O(n log n)'` |
| 3 up to (not including) 6 | `'O(n^2)'` |
| 6 up to (not including) 10 | `'O(n^3)'` |
| anything else | `'unknown'` |

```text
classifyGrowth(n => 42)                          ->  'O(1)'
classifyGrowth(n => 3 * n + 7)                   ->  'O(n)'
classifyGrowth(n => 2 * n * n + 50 * n)          ->  'O(n^2)'
classifyGrowth(n => 0)                           ->  'unknown'
```

Also test a logarithmic function, an `n log n` function and a cubic one. In a comment, say why constants such as the `2` and the `50` above do not change the answer.

### Task 3: Count four loop shapes

Write `loopShapes(n)` that runs four loops, each with its own counter that goes up by 1 every time the loop body runs, and returns `{ linear, quadratic, triangular, halving }`:

- `linear`: one loop over `i` from 0 up to `n - 1`.
- `quadratic`: a loop over `i` from 0 up to `n - 1` with a loop over `j` from 0 up to `n - 1` inside it.
- `triangular`: the same, but the inner loop runs `j` from 0 while `j < i`.
- `halving`: start with `size = n` and, while `size > 1`, replace `size` with `Math.floor(size / 2)`.

```text
loopShapes(8)   ->  { linear: 8, quadratic: 64, triangular: 28, halving: 3 }
loopShapes(1)   ->  { linear: 1, quadratic: 1, triangular: 0, halving: 0 }
loopShapes(0)   ->  { linear: 0, quadratic: 0, triangular: 0, halving: 0 }
```

In a comment, write the class of each of the four.

### Task 4: Count the calls of naive Fibonacci

Write `analyseFibonacci(n)` using the plain two-call recursion (`fib(0)` is 0, `fib(1)` is 1, and otherwise `fib(k - 1) + fib(k - 2)`). It returns `{ value, calls, peakDepth }`: the answer, the number of times the recursive function was called (the first call counts), and the greatest number of calls waiting at the same moment (the first call has depth 1). Pass the depth down as a parameter and keep the counters outside the recursive function, not in a global that never resets.

```text
analyseFibonacci(4)    ->  { value: 3, calls: 9, peakDepth: 4 }
analyseFibonacci(1)    ->  { value: 1, calls: 1, peakDepth: 1 }
analyseFibonacci(0)    ->  { value: 0, calls: 1, peakDepth: 1 }
analyseFibonacci(10)   ->  { value: 55, calls: 177, peakDepth: 10 }
```

In a comment, give the time class and the stack-space class, and say why they differ.

### Task 5: Equal pairs, brute force against optimized

Write two functions that count the pairs of positions `i < j` with `numbers[i] === numbers[j]`. Both return `{ pairs, steps }`.

- `countEqualPairsBrute(numbers)` compares every pair of positions. One step is one comparison of two items.
- `countEqualPairsFast(numbers)` makes one pass and keeps a `Map` from each value to how many times it has been seen. One step is one item processed.

```text
countEqualPairsBrute([1, 2, 1, 1, 3, 2])   ->  { pairs: 4, steps: 15 }
countEqualPairsFast([1, 2, 1, 1, 3, 2])    ->  { pairs: 4, steps: 6 }
countEqualPairsBrute([])                   ->  { pairs: 0, steps: 0 }
countEqualPairsFast([7])                   ->  { pairs: 0, steps: 1 }
```

Then verify the fast version against the brute force on every array of length 0 to 5 whose items are 0, 1 or 2 (364 arrays in all). Generate them with loops, not random numbers. In a comment, state the time and auxiliary space of both versions and name the lever the fast one uses.

### Task 6: Cache the repeated work

From an even number the *Collatz rule* goes to half of it; from an odd number it goes to three times it plus one. Repeating the rule reaches 1 for every start anyone has tried. `chainLength(n, cache, counter)` returns how many steps it takes to get from `n` to 1, so `chainLength(1, ...)` is 0 and `chainLength(6, ...)` is 8 (the chain is 6, 3, 10, 5, 16, 8, 4, 2, 1).

Write it recursively. `cache` is a `Map` from a number to its chain length, created by the caller and shared by every call. `counter` is an object `{ computed: 0 }`: add 1 to `counter.computed` each time the function does real work, meaning a number that is not 1 and is not already in the cache. Throw a `RangeError` if `n` is not a whole number of at least 1.

```text
const cache = new Map();
const counter = { computed: 0 };
chainLength(6, cache, counter)    ->  8     counter.computed is 8
chainLength(6, cache, counter)    ->  8     counter.computed is still 8
chainLength(12, cache, counter)   ->  9     counter.computed is 9 (12 leads to 6, already known)
chainLength(27, new Map(), { computed: 0 })   ->  111
chainLength(0, cache, counter)    ->  throws RangeError
```

Then show with counters that finding the chain length of every number from 1 to 30 does less real work with one shared cache than with a fresh cache for each number.

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies and the comments it asks for, 1 for being able to explain it and trace it by hand on one example.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Questions 1, 2, 3, 4; Task 1 | [What an Algorithm Is and How to Measure Efficiency](../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md) |
| Questions 5, 6, 7, 8, 9; Task 2 | [Big O Notation: Time and Space](../04-complexity-analysis/02-big-o-notation/lesson.md) |
| Questions 10, 11, 12; Tasks 3, 4 | [Analyzing Loops and Recursion](../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) |
| Questions 13, 14, 15; Tasks 5, 6 | [Brute Force vs Optimized Solutions](../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) |
| The step counts in Tasks 1-6 | the "Common mistakes" of [What an Algorithm Is and How to Measure Efficiency](../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md) (counter placement, counting different things) |

Redo problems 21-40 of those topics without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. An algorithm is a precise, finite list of steps that solves a problem for every valid input. Correct comes first because a fast wrong answer is worthless, and the simple correct version becomes the reference that tells you whether a faster version is also right. A stopwatch depends on the machine, on what else is running, on how the engine warms up and on which input you happened to pick, so two runs differ. A step count is the same on every machine and every run: we count the basic operations (looks, comparisons, additions) and say what one step is.
2. Put the counter before the comparison and before the `return`, so the look that finds the target is counted too. A counter placed after an early `return` never runs for the last, successful look. Reset the counter to 0 before each measurement, or the steps of earlier runs pile up.
3. Best case: 1 (the target is first). Worst case: 100 (the target is last or absent). Average: the looks are `1, 2, ..., 100`, and their average is `(n + 1) / 2 = 50.5`. The average assumes that every position is equally likely and that the target is present.
4. The ratio is steps at `2n` divided by steps at `n`: (a) 500 gives 1, constant; (b) 550 gives 1.1, logarithmic (a tiny increase per doubling); (c) 1,000 gives 2, linear; (d) 2,000 gives 4, quadratic; (e) 4,000 gives 8, cubic.
5. `O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n^2)`, `O(n^3)`, `O(2^n)`, `O(n!)`. Halving 1,000,000 until it reaches 1 takes about 20 steps (19 whole halvings, since `log2(1,000,000)` is about 19.9).
6. (a) `O(n^2)`; (b) `O(n log n)` (the larger term wins); (c) `O(1)`; (d) `O(n)`. Constants depend on the machine and on what you call a step, and lower-order terms fade as `n` grows, so neither changes the shape of the growth, which is what Big O describes.
7. (a) `O(n^2)`, with `n` the number of items: the loops are in a row, so you keep the larger, the nested one. (b) `O(n^2)`: `includes` hides a scan of `n` items, and it runs `n` times. (c) `O(a + b)`: blocks in a row add. (d) `O(a * b)`: a block inside a loop multiplies.
8. `items[i]`: `O(1)`. `push`: `O(1)` amortized. `shift`: `O(n)` (every later item slides over). `includes`: `O(n)`. `slice`: `O(n)` (it copies every item). `sort` with a comparator: `O(n log n)`. `set.has(x)`: `O(1)` on average.
9. (a) `O(1)`: a few variables. (b) `O(n)`: the spread makes a copy. (c) `O(n)`: the call stack holds about `n + 1` frames at the deepest point. Auxiliary space is the extra memory the algorithm creates; total space also counts the input and the output. Occasionally a push finds the array full and copies it into one twice as large, which costs `O(n)`, but that happens rarely: over `n` pushes the copying adds up to less than `2n` item moves, so the average cost per push stays constant.
10. (a) 10 passes (`i` is 1, 2, 4, ..., 512; then 1024 stops it): logarithmic, because `i` is doubled each time. (b) 200 passes: a fixed step is linear. (c) 334 passes (`i` is 1000, 997, ..., 1): linear.
11. In pass `i` the inner body runs `i` times, so the total is `0 + 1 + ... + 999 = 499,500`. The formula is `1 + 2 + ... + m = m(m + 1) / 2`; here `m = n - 1`, giving `n(n - 1) / 2`. That is about half of `n * n`, and dropping the constant `1/2` leaves `O(n^2)`.
12. `countdown(5)` calls `countdown(5)`, `countdown(4)`, ..., `countdown(0)`: 6 calls (`n + 1`). The stack is 6 frames deep at the deepest point (`n + 1`). Time is `O(n)` and auxiliary space is `O(n)` because of the frames, where a loop would use `O(1)` extra space. The recurrence is `T(n) = 2T(n/2) + n`: every level of the call tree does `n` work in total, and there are about `log2(n)` levels, so the class is `O(n log n)`.
13. Any four of: early exit (nothing, but the worst case is unchanged); precomputation (setup time and memory); sorting (`O(n log n)` time, and a copy if the original must stay unchanged); hashing with a `Set` or `Map` (`O(n)` memory); prefix sums (`O(n)` memory); two indexes (the data must be sorted); caching (one stored answer per distinct input). Write the brute force first and keep it: it is your first working answer and the referee that every faster version is tested against.
14. The table is `[0, 3, 4, 8, 9, 14]`: `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + numbers[i]`. The total of indexes 1 to 3 is `prefix[3 + 1] - prefix[1] = 9 - 3 = 6` (and indeed `1 + 4 + 1 = 6`). The extra 0 at the front means a range starting at index 0 needs no special case, because `prefix[0]` is 0.
15. `n²` is `10^10` steps, which at `10^8` steps per second is about 100 seconds: not acceptable. `n log n` is about `1.7` million steps (`100,000 * 17`), which finishes in a fraction of a second: fine. An optimization is not worth it when the input is tiny, when only a few questions are asked (building a table for one question is wasted), when the data changes between questions (a precomputed table goes stale), or when it makes the code much harder to read for no gain you can measure.

A check of the numeric answers above (verified by running it):

```js
let doublingPasses = 0;
for (let i = 1; i < 1000; i *= 2) {
  doublingPasses += 1;
}
let stridePasses = 0;
for (let i = 0; i < 1000; i += 5) {
  stridePasses += 1;
}
let downPasses = 0;
for (let i = 1000; i > 0; i -= 3) {
  downPasses += 1;
}
let triangle = 0;
for (let i = 0; i < 1000; i += 1) {
  for (let j = 0; j < i; j += 1) {
    triangle += 1;
  }
}
let halvings = 0;
for (let size = 1000000; size > 1; size = Math.floor(size / 2)) {
  halvings += 1;
}
const numbers = [3, 1, 4, 1, 5];
const prefix = [0];
for (let i = 0; i < numbers.length; i += 1) {
  prefix.push(prefix[i] + numbers[i]);
}
console.log(doublingPasses, stridePasses, downPasses, triangle, halvings);
console.log(prefix.join(' '), prefix[4] - prefix[1], 100000 * 17);
```

```output
10 200 334 499500 19
0 3 4 8 9 14 6 1700000
```

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** The counter goes before the comparison, so the successful look is counted, and it is a local variable, so every call starts from zero. For the average, a search for the value at position `p` takes `p + 1` steps, so the average over all targets is `(n + 1) / 2`:

```js
const assert = require('node:assert/strict');

function findWithSteps(items, target) {
  let steps = 0;
  for (let i = 0; i < items.length; i += 1) {
    steps += 1; // one look at one item, counted before the check
    if (items[i] === target) {
      return { index: i, steps };
    }
  }
  return { index: -1, steps };
}

function averageHitSteps(n) {
  if (n === 0) {
    return 0;
  }
  const items = [];
  for (let value = 0; value < n; value += 1) {
    items.push(value);
  }
  let total = 0;
  for (const target of items) {
    total += findWithSteps(items, target).steps;
  }
  return total / n;
}

assert.deepEqual(findWithSteps([4, 8, 15, 16], 4), { index: 0, steps: 1 });
assert.deepEqual(findWithSteps([4, 8, 15, 16], 16), { index: 3, steps: 4 });
assert.deepEqual(findWithSteps([4, 8, 15, 16], 99), { index: -1, steps: 4 });
assert.deepEqual(findWithSteps([], 1), { index: -1, steps: 0 });
assert.deepEqual(findWithSteps([5, 5, 5], 5), { index: 0, steps: 1 });
assert.equal(averageHitSteps(4), 2.5);
assert.equal(averageHitSteps(100), 50.5);
assert.equal(averageHitSteps(1), 1);
assert.equal(averageHitSteps(0), 0);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** The ratio of the steps at `2n` to the steps at `n` shows the class. A constant such as `2` and a lower-order term such as `50 * n` barely move the ratio at sizes this large, so they do not change the answer. The test is weakest when a big constant hides the growth, so it is used at large sizes:

```js
const assert = require('node:assert/strict');

function classifyGrowth(stepsAt) {
  const small = stepsAt(1000);
  if (small === 0) {
    return 'unknown';
  }
  const ratio = stepsAt(2000) / small;
  if (ratio === 1) {
    return 'O(1)';
  }
  if (ratio > 1 && ratio < 1.5) {
    return 'O(log n)';
  }
  if (ratio >= 1.5 && ratio < 2.05) {
    return 'O(n)';
  }
  if (ratio >= 2.05 && ratio < 3) {
    return 'O(n log n)';
  }
  if (ratio >= 3 && ratio < 6) {
    return 'O(n^2)';
  }
  if (ratio >= 6 && ratio < 10) {
    return 'O(n^3)';
  }
  return 'unknown';
}

// Whole passes of a halving loop: 1 + floor(log2 n), written with the bit length of n.
const bitLength = (n) => n.toString(2).length;

assert.equal(classifyGrowth((n) => 42), 'O(1)');
assert.equal(classifyGrowth((n) => bitLength(n)), 'O(log n)');
assert.equal(classifyGrowth((n) => 3 * n + 7), 'O(n)');
assert.equal(classifyGrowth((n) => n * bitLength(n)), 'O(n log n)');
assert.equal(classifyGrowth((n) => 2 * n * n + 50 * n), 'O(n^2)');
assert.equal(classifyGrowth((n) => n * n * n + n), 'O(n^3)');
assert.equal(classifyGrowth((n) => 0), 'unknown');
assert.equal(classifyGrowth((n) => n * n * n * n), 'unknown');
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Each counter goes up once per body pass. The triangular count is `0 + 1 + ... + (n - 1) = n(n - 1) / 2`, and the halving loop runs `floor(log2 n)` times for `n >= 1`. The classes are `O(n)`, `O(n^2)`, `O(n^2)` (about half of `n * n`) and `O(log n)`:

```js
const assert = require('node:assert/strict');

function loopShapes(n) {
  let linear = 0;
  for (let i = 0; i < n; i += 1) {
    linear += 1;
  }
  let quadratic = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      quadratic += 1;
    }
  }
  let triangular = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 1) {
      triangular += 1;
    }
  }
  let halving = 0;
  for (let size = n; size > 1; size = Math.floor(size / 2)) {
    halving += 1;
  }
  return { linear, quadratic, triangular, halving };
}

assert.deepEqual(loopShapes(8), { linear: 8, quadratic: 64, triangular: 28, halving: 3 });
assert.deepEqual(loopShapes(1), { linear: 1, quadratic: 1, triangular: 0, halving: 0 });
assert.deepEqual(loopShapes(0), { linear: 0, quadratic: 0, triangular: 0, halving: 0 });

// Check the closed forms for every size from 1 to 64.
for (let n = 1; n <= 64; n += 1) {
  const shapes = loopShapes(n);
  assert.equal(shapes.linear, n);
  assert.equal(shapes.quadratic, n * n);
  assert.equal(shapes.triangular, (n * (n - 1)) / 2);
  assert.equal(shapes.halving, n.toString(2).length - 1);
}
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** The counters live in the outer function, so every call of `analyseFibonacci` starts from zero. The depth is passed down as a parameter: a call at depth `d` makes its two calls at depth `d + 1`. The number of calls is `2 * fib(n + 1) - 1`, so time is `O(2^n)`, while at any moment only one chain from the root down is waiting, at most `n` calls, so the stack space is `O(n)`. Time counts every box of the call tree; stack space counts only the tallest chain:

```js
const assert = require('node:assert/strict');

function analyseFibonacci(n) {
  let calls = 0;
  let peakDepth = 0;
  function fib(k, depth) {
    calls += 1;
    if (depth > peakDepth) {
      peakDepth = depth;
    }
    if (k < 2) {
      return k;
    }
    return fib(k - 1, depth + 1) + fib(k - 2, depth + 1);
  }
  const value = fib(n, 1);
  return { value, calls, peakDepth };
}

assert.deepEqual(analyseFibonacci(4), { value: 3, calls: 9, peakDepth: 4 });
assert.deepEqual(analyseFibonacci(1), { value: 1, calls: 1, peakDepth: 1 });
assert.deepEqual(analyseFibonacci(0), { value: 0, calls: 1, peakDepth: 1 });
assert.deepEqual(analyseFibonacci(10), { value: 55, calls: 177, peakDepth: 10 });

// calls = 2 * fib(n + 1) - 1, and the depth is n (1 for n = 0).
for (let n = 0; n <= 15; n += 1) {
  const result = analyseFibonacci(n);
  const next = analyseFibonacci(n + 1);
  assert.equal(result.calls, 2 * next.value - 1);
  assert.equal(result.peakDepth, Math.max(n, 1));
}
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** The brute force makes `n(n - 1) / 2` comparisons whatever the data. The fast version looks each item up once: when `x` arrives, every earlier copy of `x` forms a pair with it, so it adds the number of copies seen so far. The brute force is `O(n^2)` time and `O(1)` auxiliary space. The fast version is `O(n)` time on average and `O(k)` auxiliary space, where `k` is the number of distinct values (at most `n`). The lever is hashing, and its price is that extra memory:

```js
const assert = require('node:assert/strict');

function countEqualPairsBrute(numbers) {
  let pairs = 0;
  let steps = 0;
  for (let i = 0; i < numbers.length; i += 1) {
    for (let j = i + 1; j < numbers.length; j += 1) {
      steps += 1; // one comparison of two items
      if (numbers[i] === numbers[j]) {
        pairs += 1;
      }
    }
  }
  return { pairs, steps };
}

function countEqualPairsFast(numbers) {
  const seen = new Map();
  let pairs = 0;
  let steps = 0;
  for (const value of numbers) {
    steps += 1; // one item processed
    const before = seen.get(value) ?? 0;
    pairs += before;
    seen.set(value, before + 1);
  }
  return { pairs, steps };
}

assert.deepEqual(countEqualPairsBrute([1, 2, 1, 1, 3, 2]), { pairs: 4, steps: 15 });
assert.deepEqual(countEqualPairsFast([1, 2, 1, 1, 3, 2]), { pairs: 4, steps: 6 });
assert.deepEqual(countEqualPairsBrute([]), { pairs: 0, steps: 0 });
assert.deepEqual(countEqualPairsFast([]), { pairs: 0, steps: 0 });
assert.deepEqual(countEqualPairsBrute([7]), { pairs: 0, steps: 0 });
assert.deepEqual(countEqualPairsFast([7]), { pairs: 0, steps: 1 });
assert.equal(countEqualPairsFast([4, 4, 4, 4]).pairs, 6);

// Verify against the brute force on every array of length 0 to 5 with items 0, 1 or 2.
let checked = 0;
for (let length = 0; length <= 5; length += 1) {
  const total = 3 ** length;
  for (let code = 0; code < total; code += 1) {
    const numbers = [];
    let rest = code;
    for (let position = 0; position < length; position += 1) {
      numbers.push(rest % 3);
      rest = Math.floor(rest / 3);
    }
    assert.equal(countEqualPairsFast(numbers).pairs, countEqualPairsBrute(numbers).pairs, 'failed on ' + numbers.join(','));
    checked += 1;
  }
}
assert.equal(checked, 364);
console.log('Task 5 passed after', checked, 'arrays');
```

```output
Task 5 passed after 364 arrays
```

**Task 6.** The cache is created by the caller and passed down, so every call shares it, and the key is the number itself, which identifies the call exactly. `counter.computed` counts only cache misses, the real work. With one shared cache, a chain that runs into an earlier chain stops there, so computing 1 to 30 takes 140 real steps instead of 441:

```js
const assert = require('node:assert/strict');

function chainLength(n, cache, counter) {
  if (!Number.isInteger(n) || n < 1) {
    throw new RangeError(`n must be a whole number of at least 1, got ${n}`);
  }
  if (n === 1) {
    return 0;
  }
  if (cache.has(n)) {
    return cache.get(n);
  }
  counter.computed += 1; // real work: a number we have not seen before
  const next = n % 2 === 0 ? n / 2 : 3 * n + 1;
  const length = 1 + chainLength(next, cache, counter);
  cache.set(n, length);
  return length;
}

const cache = new Map();
const counter = { computed: 0 };
assert.equal(chainLength(6, cache, counter), 8);
assert.equal(counter.computed, 8);
assert.equal(chainLength(6, cache, counter), 8);
assert.equal(counter.computed, 8);
assert.equal(chainLength(12, cache, counter), 9);
assert.equal(counter.computed, 9);
assert.equal(chainLength(27, new Map(), { computed: 0 }), 111);
assert.equal(chainLength(1, new Map(), { computed: 0 }), 0);
assert.throws(() => chainLength(0, cache, counter), RangeError);
assert.throws(() => chainLength(2.5, cache, counter), RangeError);

// One shared cache against a fresh cache for every number.
const sharedCache = new Map();
const sharedCounter = { computed: 0 };
let separateWork = 0;
for (let n = 1; n <= 30; n += 1) {
  const sharedLength = chainLength(n, sharedCache, sharedCounter);
  const freshCounter = { computed: 0 };
  const freshLength = chainLength(n, new Map(), freshCounter);
  assert.equal(sharedLength, freshLength);
  separateWork += freshCounter.computed;
}
assert.equal(sharedCounter.computed, 140);
assert.equal(separateWork, 441);
assert.ok(sharedCounter.computed < separateWork);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

For each task, award 2 points if all the examples give the right result, 2 if your edge cases and the comments the task asks for (classes, time and space, why the constants do not matter) match the key's, and 1 if you can trace your code by hand on one example. Add up Parts A and B and compare with the pass mark.

**Next:** [Phase 5: Core Data Structures](../05-data-structures/README.md)
