# Big O Notation: Time and Space

> **Phase 4 · Topic 2 of 4 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [What an Algorithm Is and How to Measure Efficiency](../../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A shop owner tests a "find duplicate orders" feature on 1,000 orders. It answers instantly. A year later the shop has 1,000,000 orders and the same feature runs for hours. Nothing in the code changed. The input grew by a factor of 1,000, and the work grew by a factor of a million. Big O notation lets you see that difference **before** the program is written.

The idea shows up everywhere:

- **Search.** A contacts app finds a name among 2 million entries in about 21 steps, because it halves the search range each time.
- **Sorting data.** A good sorting method handles 100,000 spreadsheet rows in a blink. A careless one takes minutes.
- **Memory.** A function that copies a huge list "to be safe" can exhaust a phone's memory. Memory has its own growth rate, called **space complexity**.
- **Interviews and every later topic.** Each data structure and algorithm in this course comes with a time cost and a space cost that you must state and defend.

The previous topic taught you to **count steps**. This topic gives that counting a language: a small family of growth classes that you can recognise by reading code. The next topic teaches the careful method for deriving them, and the one after uses them to justify choosing one solution over another.

## B. Prerequisites

- Counting steps with a counter, using `n` for the input size, and best, average and worst cases: [What an Algorithm Is and How to Measure Efficiency](../../04-complexity-analysis/01-measuring-algorithm-efficiency/lesson.md).
- Loops and nested loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Functions, including passing a function as an argument: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md), [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md).
- Arrays and objects, used by the problems for lists and lookup tables: [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Recursion and the call stack, because stack frames use memory: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Tracing code in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 Growth, not stopwatch time

A guest list of 10 names can be read in full. A list of 10,000,000 names cannot. The useful question is not "how many seconds does my laptop need?" (that changes with the computer) but "**what happens to the amount of work when the list gets bigger?**"

Last topic you counted steps for several values of `n`, the input size. Big O notation writes down the **shape** of that growth, ignoring details that do not change the shape. Our main tool is the **doubling test**: double `n` and see what happens to the step count.

### C.2 The eight growth classes, as pictures

Read the picture first. The notation comes after.

| Class | Say it | Real-life picture |
|---|---|---|
| `O(1)` | constant | Reading the top card of a deck. 10 cards or 10,000, same work. |
| `O(log n)` | logarithmic | Guessing a number from 1 to 1,000,000 with "higher" or "lower" answers. Each guess halves the range: about 20 guesses. |
| `O(n)` | linear | Reading every page of a book. Twice the pages, twice the work. |
| `O(n log n)` | linearithmic | Sorting exam papers by splitting the pile in half again and again, then merging. Each of the `log n` rounds touches all `n` papers. |
| `O(n²)` | quadratic | A party where everyone shakes everyone's hand. Twice the guests, about four times the handshakes. |
| `O(n³)` | cubic | Checking every trio of friends for a photo. Twice the people, eight times the trios. |
| `O(2ⁿ)` | exponential | `n` light switches. Each extra switch doubles the number of on/off patterns. |
| `O(n!)` | factorial | Lining up `n` people in every possible order: `n × (n-1) × ... × 1` orders. |

A **logarithm** answers "how many times can I halve this before I reach 1?". For `n = 1,000,000` it is about 20. We write `log n`, and here it always means halving.

The last two classes explode: at `n = 32`, `2ⁿ` is already about 4.3 billion and `n!` is about 2.6 × 10³⁵. For a million items, assuming very roughly 10⁸ simple steps per second (a feel-good figure, not a promise):

| Class | Steps for n = 1,000,000 | Time |
|---|---|---|
| `O(log n)` | about 20 | instant |
| `O(n)` | 1,000,000 | 0.01 seconds |
| `O(n log n)` | about 20,000,000 | 0.2 seconds |
| `O(n²)` | 10¹² | about 2.8 hours |
| `O(n³)` | 10¹⁸ | about 317 years |

The class matters more than any trick that saves a few steps.

### C.3 What Big O actually claims

`O(n)` is read "big O of n". It promises that **the work grows no faster than a constant times `n`** when `n` is large.

**It is an upper bound.** A function taking `n` steps is `O(n)`, and technically also `O(n²)`, because `n` never outgrows `n²`. That is true but loose, so we always give the **tightest** class we can justify. We say **worst case** unless told otherwise (a linear search is `O(1)` in its best case and `O(n)` in its worst).

**The precise definition comes second.** `f(n)` is `O(g(n))` when fixed positive numbers `c` and `n0` exist so that `f(n) <= c × g(n)` for every `n >= n0`. Beyond some starting size, `g` times a constant stays on or above `f`. Example 2 checks this for `3n + 10` with `c = 4` and `n0 = 10`. Checking many values is evidence, not a proof, and this course needs no formal proofs. You will also meet `Ω` (a lower bound) and `Θ` (a tight bound). In daily speech people say "Big O" and mean the tight bound, and so do we.

### C.4 Dropping constants and lower-order terms

A function costing `n² + 5n + 100` steps is `O(n²)`, for two reasons.

1. **Drop constants.** `3n`, `n / 2` and `100n` are all `O(n)`. A constant depends on what you call "one step" and on the machine. Doubling `n` doubles the work whichever constant you use. (The base of a logarithm is also just a constant factor, so it never matters.)
2. **Drop lower-order terms.** `5n` and `100` matter at small sizes but fade. Example 2 shows that at `n = 10,000` the `n²` term is 99.9% of the work.

Keep **different inputs** separate. A loop over `a` items followed by a loop over `b` items is `O(a + b)`, not `O(n)`.

### C.5 Reading code

For each part ask: *how many times does it run, and how much work does each run do?* The rules in D.2 turn the answers into a class. The big surprise is that a built-in method can hide a loop: `items.includes(x)` looks like one step and may compare `x` with every item.

### C.6 Time versus space, auxiliary versus total

**Time complexity** is how the number of steps grows. **Space complexity** is how the amount of **memory** grows. A function can be fast and hungry, or slow and frugal. Memory has three groups:

- **Input space:** the data you were given.
- **Output space:** the data you return.
- **Auxiliary space:** *extra working memory* your algorithm creates: counters, temporary arrays, a `Set` of seen values, recursion stack frames.

**Total space** is input plus output plus auxiliary. When we say "space complexity" alone we mean **auxiliary** space beyond the output, and we mention the output size when it matters. Reversing an array in place uses `O(1)` auxiliary space. Building a reversed copy needs `O(n)` for the output, and still `O(1)` auxiliary beyond it.

Recursion uses memory too. Each active call keeps a **frame** on the call stack, so a recursion `n` calls deep uses `O(n)` auxiliary space even if it creates no arrays. A loop doing the same job uses `O(1)` (Example 4).

Time and space often trade against each other. A `Set` of seen values makes a duplicate check fast but costs `O(n)` memory.

### C.7 Amortized cost: the occasional expensive step

`items.push(x)` normally costs one step. But an array lives in a block of memory with a fixed **capacity**. When the block is full, the engine must allocate a bigger block and **copy** every item across, costing `n` steps. So is `push` cheap or expensive?

Think of a piggy bank: if you put a few extra coins aside every day, the savings cover the occasional big bill. With **doubling** (each new block has twice the capacity), copies happen at lengths 1, 2, 4, 8, and so on. For `n` pushes the copying totals `1 + 2 + 4 + ... + n`, under `2n`, so the whole series costs under `3n` steps. We say `push` is **`O(1)` amortized**: *one push can cost `O(n)`, but averaged over a long series of pushes it is constant.* Amortized is a guarantee about a whole sequence, not the "average case" of random input. Growing by one slot at a time would copy on every push and make `n` pushes cost `O(n²)` (Example 5).

### C.8 What the JavaScript engine adds

Big O describes growth. A real run also depends on things it ignores:

- **Constants.** A `50n` plan costs more than an `n²` plan for every `n` below 50 (Mistake 6).
- **Hidden loops.** `includes`, `indexOf`, `slice`, `concat`, spreading (`[...items]`) and `join` visit many items. `shift`, `unshift` and `splice` near the front may slide every later item. An engine can optimise some cases, so analysis treats them as `O(n)`.
- **Warm-up and noise.** Node's engine (V8) compiles busy code to faster machine code while the program runs, so timings vary between runs and machines. That is why this course **counts steps**.
- **Memory churn.** Many temporary arrays cost allocation and clean-up time.
- **Hashing.** `Map`, `Set` and object lookups are `O(1)` *on average*, and slower in the worst case.

Use Big O to choose between algorithms. Use measurement to tune the one you chose.

## D. Syntax and rules

### D.1 How to write and say it

```text
O(1)          "constant"                      O(n^2)    "quadratic"   (say "n squared")
O(log n)      "logarithmic"                   O(n^3)    "cubic"
O(n)          "linear"                        O(2^n)    "exponential"
O(n log n)    "linearithmic" / "n log n"      O(n!)     "factorial"
```

`O` stands for "order of growth", and the brackets hold a short formula in `n`. In this course `n` must always be **defined**: "n is the length of the array", "n is the value of the number". In plain text we write `n^2` for `n²`, so a class is an ordinary string such as `'O(n log n)'`. The classes, slowest-growing first, form a **ladder**, and the problems use this exact list:

```js
const GROWTH_LADDER = ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n^2)', 'O(n^3)', 'O(2^n)', 'O(n!)'];
```

In JavaScript the formulas are `Math.log2(n)`, `n * Math.log2(n)`, `n ** 2`, `n ** 3`, `2 ** n` (`**` is the power operator) and a loop multiplying `1 * 2 * ... * n` for `n!`.

### D.2 Rules, with their reasons

1. **Define `n`.** "O(n)" means nothing until you say what `n` measures.
2. **Drop constants.** They depend on the machine and on what you call a step. The shape does not.
3. **Keep only the dominant term.** Smaller terms fade as `n` grows.
4. **Blocks one after another add, so keep the largest.** A fast block after a slow one cannot change the shape.
5. **A block inside a loop multiplies.** All `n` passes repeat the whole inner block.
6. **A variable that is halved or doubled each pass gives `O(log n)`.** One that moves by a fixed amount (adding 2, subtracting 3) is still `O(n)`.
7. **Different inputs, different letters.** Lists of sizes `a` and `b` give `O(a + b)` one after the other, or `O(a × b)` nested.
8. **Say worst case unless told otherwise**, and state time and auxiliary space, saying whether the output is counted.

### D.3 Costs of common JavaScript operations

Treat these as the working costs (`n` is the array or string length):

| Operation | Cost | Reason |
|---|---|---|
| `items[i]`, `items.length`, `push(x)`, `pop()` | `O(1)` (`push` amortized) | direct slot access |
| `shift()`, `unshift(x)`, `splice(i, ...)` | `O(n)` | later items slide over |
| `includes`, `indexOf`, `find`, `some`, `every` | `O(n)` | scan the items |
| `slice`, `concat`, `[...items]`, `map`, `filter`, `join` | `O(n)` | visit or copy every item |
| `sort` with a comparator | `O(n log n)` | comparison sorting |
| `Map` or `Set`: `get`, `set`, `has`, `add`, `delete` | `O(1)` on average | hashing |

## E. Code examples

### Example 1: Count the steps of four small functions as n doubles

**The problem in words.** Count the steps of four tiny functions for `n = 8, 16, 32, 64` and look for the growth shapes.

**The plan.**

```text
stepsReadFirst: one step, whatever n is
stepsHalving:   how many times can n be halved before it reaches 1?
stepsOnePass:   one step per item
stepsAllPairs:  one step per pair (first, second) with first before second
```

**The code and its verified output.**

```js
function stepsReadFirst(n) {
  return 1; // one step, whatever n is
}

function stepsHalving(n) {
  let steps = 0;
  let remaining = n;
  while (remaining > 1) {
    remaining = Math.floor(remaining / 2);
    steps += 1;
  }
  return steps;
}

function stepsOnePass(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) steps += 1;
  return steps;
}

function stepsAllPairs(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) steps += 1;
  }
  return steps;
}

for (const n of [8, 16, 32, 64]) {
  console.log(`n=${n}: first=${stepsReadFirst(n)} halving=${stepsHalving(n)} pass=${stepsOnePass(n)} pairs=${stepsAllPairs(n)}`);
}
console.log('pairs ratio when n doubles from 1000 to 2000:', (stepsAllPairs(2000) / stepsAllPairs(1000)).toFixed(3));
```

```output
n=8: first=1 halving=3 pass=8 pairs=28
n=16: first=1 halving=4 pass=16 pairs=120
n=32: first=1 halving=5 pass=32 pairs=496
n=64: first=1 halving=6 pass=64 pairs=2016
pairs ratio when n doubles from 1000 to 2000: 4.002
```

**Line by line.**

1. `stepsReadFirst` returns 1 for every `n`: constant.
2. `stepsHalving` halves `remaining` with `Math.floor(remaining / 2)` until it reaches 1, counting each halving.
3. `stepsOnePass` adds 1 per index from 0 to `n - 1`.
4. `stepsAllPairs` starts the inner index at `first + 1`, so each pair is counted once. The inner loop runs `n-1`, `n-2`, down to 0 times.
5. The `for...of` loop prints one line per size, and the last line divides two counts.

**Reading the result.** Doubling `n` adds exactly 1 to the halving column (logarithmic), doubles the pass column (linear), and multiplies the pairs column by a little more than 4, fading toward 4 (quadratic). The pairs count is `n × (n - 1) / 2 = n²/2 - n/2`, and dropping the `1/2` and the lower term leaves `O(n²)`.

### Example 2: Why constants and lower-order terms are dropped

**The problem in words.** A function costs `n² + 5n + 100` steps. How much of that comes from `n²` as `n` grows? Then test the formal definition on `3n + 10`.

**The code and its verified output.**

```js
function costWithExtras(n) {
  return n * n + 5 * n + 100;
}

for (const n of [10, 100, 1000, 10000]) {
  const share = (100 * (n * n)) / costWithExtras(n);
  console.log(`n=${n}: cost=${costWithExtras(n)} share of n*n=${share.toFixed(1)}%`);
}

let allHold = true;
for (let n = 10; n <= 100000; n += 1) {
  if (3 * n + 10 > 4 * n) {
    allHold = false;
  }
}
console.log('3n + 10 <= 4n for every n from 10 to 100000:', allHold);
console.log('at n = 9:', 3 * 9 + 10 <= 4 * 9);
```

```output
n=10: cost=250 share of n*n=40.0%
n=100: cost=10600 share of n*n=94.3%
n=1000: cost=1005100 share of n*n=99.5%
n=10000: cost=100050100 share of n*n=99.9%
3n + 10 <= 4n for every n from 10 to 100000: true
at n = 9: false
```

**Line by line.**

1. The first loop prints the percentage of the cost contributed by `n * n`. It climbs from 40% to almost 100%.
2. The second loop tests the definition with `c = 4` and `n0 = 10`. The flag `allHold` turns `false` if any `n` breaks `3n + 10 <= 4n`, which is the same as `10 <= n`.
3. The last line shows why `n0` exists: at `n = 9` the inequality fails (`37 <= 36` is false).

### Example 3: Read the code first, then check by counting

**The problem in words.** Predict the classes of three snippets, then count at `n = 1024` and `n = 2048`.

**The plan.** Two loops in a row add: `O(n)`. A halving loop (about `log n` steps) inside `n` passes multiplies: `O(n log n)`. Every pair: `O(n²)`. The ratios when `n` doubles should be about 2, a little over 2, and about 4.

**The code and its verified output.**

```js
function stepsSequentialLoops(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) steps += 1; // first loop
  for (let index = 0; index < n; index += 1) steps += 1; // second loop
  return steps;
}

function stepsLoopWithHalvingInside(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) {
    for (let size = n; size > 1; size = Math.floor(size / 2)) steps += 1;
  }
  return steps;
}

function stepsAllPairs(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) steps += 1;
  }
  return steps;
}

const readings = [
  ['two loops one after the other', stepsSequentialLoops],
  ['loop with a halving loop inside', stepsLoopWithHalvingInside],
  ['every pair', stepsAllPairs],
];
for (const [label, countSteps] of readings) {
  const small = countSteps(1024);
  const big = countSteps(2048);
  console.log(`${label}: ${small} -> ${big}, ratio ${(big / small).toFixed(2)}`);
}
```

```output
two loops one after the other: 2048 -> 4096, ratio 2.00
loop with a halving loop inside: 10240 -> 22528, ratio 2.20
every pair: 523776 -> 2096128, ratio 4.00
```

**Line by line.**

1. `stepsSequentialLoops` has two loops in a row: `2n` steps, `O(n)`.
2. In `stepsLoopWithHalvingInside` the variable `size` is halved on each inner pass, so the inner loop runs about `log n` times (10 for `n = 1024`). It sits inside a loop of `n` passes, so counts multiply: `1024 × 10 = 10,240`.
3. `stepsAllPairs` is the function from Example 1.
4. `readings` pairs a label with each function. A function is a value, so it can sit in an array and be called later as `countSteps(1024)`.
5. The ratios match the reading.

### Example 4: Same time class, different auxiliary space

**The problem in words.** Add `1 + 2 + ... + n` with a loop and with recursion. Both take `O(n)` time. How much extra memory does each need? We measure how many frames the recursion keeps open at once.

**The code and its verified output.**

```js
function sumToByLoop(n) {
  let total = 0; // two variables, however large n is
  for (let value = 1; value <= n; value += 1) total += value;
  return total;
}

function sumToByRecursion(n, tracker) {
  tracker.depth += 1;
  tracker.deepest = Math.max(tracker.deepest, tracker.depth);
  const result = n === 0 ? 0 : n + sumToByRecursion(n - 1, tracker);
  tracker.depth -= 1;
  return result;
}

const tracker = { depth: 0, deepest: 0 };
console.log(sumToByLoop(1000), sumToByRecursion(1000, tracker));
console.log('deepest recursion:', tracker.deepest, 'frames at once');
```

```output
500500 500500
deepest recursion: 1001 frames at once
```

**Line by line.**

1. `sumToByLoop` uses `total` and `value` only: `O(1)` auxiliary space.
2. `sumToByRecursion` receives a `tracker` object. On entry it adds 1 to `depth` (one more frame is open) and updates `deepest`.
3. `n === 0 ? 0 : n + ...` stops at 0 and otherwise recurses with `n - 1`. On the way out `depth` goes down by 1, because the frame closes.
4. At the deepest point, frames for `n = 1000, 999, ..., 0` are open: 1,001 frames, so `O(n)` auxiliary space.

### Example 5: Amortized cost of `push`

**The problem in words.** Model a dynamic array with capacity 1 at the start. When it is full, copy every item into a block of double the capacity, then store the new item. A push costs `1` plus the items copied. Show each push's cost and compare with growing by one slot.

**The plan.**

```text
length = 0, capacity = 1
for each push:
    copies = 0
    if length equals capacity: copies = length, and the capacity grows
    cost = 1 + copies; length = length + 1
```

**The code and its verified output.**

```js
function pushCosts(pushCount, growByOne) {
  const costs = [];
  let length = 0;
  let capacity = 1;
  for (let push = 1; push <= pushCount; push += 1) {
    let copies = 0;
    if (length === capacity) {
      copies = length;
      capacity = growByOne ? capacity + 1 : capacity * 2;
    }
    costs.push(1 + copies);
    length += 1;
  }
  return costs;
}

function sumOf(numbers) {
  let total = 0;
  for (const value of numbers) total += value;
  return total;
}

console.log(pushCosts(16, false).join(' '));
const doubling = pushCosts(1000, false);
const plusOne = pushCosts(1000, true);
console.log('doubling: total', sumOf(doubling), 'average', (sumOf(doubling) / 1000).toFixed(3));
console.log('grow by one: total', sumOf(plusOne), 'average', (sumOf(plusOne) / 1000).toFixed(1));
```

```output
1 2 3 1 5 1 1 1 9 1 1 1 1 1 1 1
doubling: total 2023 average 2.023
grow by one: total 500500 average 500.5
```

**Line by line.**

1. `length` counts stored items, `capacity` counts available slots. `if (length === capacity)` means the block is full, so the push copies `length` items first.
2. The ternary `growByOne ? capacity + 1 : capacity * 2` picks the growth rule, and `costs.push(1 + copies)` records the cost.
3. In the first output line the expensive pushes are at positions 2, 3, 5, 9 (then 17, 33, ...), with ever longer gaps.
4. Over 1,000 pushes, doubling totals 2,023 (about 2 each). Growing by one totals 500,500 (about 500 each).

## F. Manual dry runs

### Dry run 1: `stepsHalving(100)`

| Step | `remaining` before | after `Math.floor(remaining / 2)` | `steps` after |
|---|---|---|---|
| 1 | 100 | 50 | 1 |
| 2 | 50 | 25 | 2 |
| 3 | 25 | 12 | 3 |
| 4 | 12 | 6 | 4 |
| 5 | 6 | 3 | 5 |
| 6 | 3 | 1 | 6 |

`remaining` is now 1, so the loop stops after 6 halvings. (`2⁶ = 64` and `2⁷ = 128`, and 100 lies between them.)

### Dry run 2: nine pushes with doubling

| Push | `length` before | `capacity` before | Full? | Copies | Cost | `capacity` after |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | no | 0 | 1 | 1 |
| 2 | 1 | 1 | yes | 1 | 2 | 2 |
| 3 | 2 | 2 | yes | 2 | 3 | 4 |
| 4 | 3 | 4 | no | 0 | 1 | 4 |
| 5 | 4 | 4 | yes | 4 | 5 | 8 |
| 6 | 5 | 8 | no | 0 | 1 | 8 |
| 7 | 6 | 8 | no | 0 | 1 | 8 |
| 8 | 7 | 8 | no | 0 | 1 | 8 |
| 9 | 8 | 8 | yes | 8 | 9 | 16 |

The costs `1 2 3 1 5 1 1 1 9` match the verified output of Example 5, and total 24.

## G. Common mistakes

### Mistake 1: Keeping the constants

**What you will see.** An answer such as "O(2n + 5)" or "O(n² + n)".

```js
function stepsTwoNPlusFive(n) {
  let steps = 5; // setup
  for (let index = 0; index < n; index += 1) {
    steps += 2; // two steps per item
  }
  return steps;
}

const smallSteps = stepsTwoNPlusFive(1000);
const bigSteps = stepsTwoNPlusFive(2000);
console.log(smallSteps, bigSteps, (bigSteps / smallSteps).toFixed(3));
```

```output
2005 4005 1.998
```

**Why it happens.** Exact counting feels careful. But the doubling ratio is about 2, the linear shape.

**How to fix it.** Drop constants, keep the dominant term, and write only the shape: `O(n)`.

### Mistake 2: Multiplying blocks that run one after another

**What you will see.** A function with two loops labelled `O(n²)`.

```js
function stepsTwoLoopsAfterEachOther(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) steps += 1;
  for (let index = 0; index < n; index += 1) steps += 1;
  return steps;
}

function stepsLoopInsideLoop(n) {
  let steps = 0;
  for (let outer = 0; outer < n; outer += 1) {
    for (let inner = 0; inner < n; inner += 1) steps += 1;
  }
  return steps;
}

console.log(stepsTwoLoopsAfterEachOther(100), stepsLoopInsideLoop(100));
```

```output
200 10000
```

**Why it happens.** "Two loops" sounds like "squared". Only a loop **inside** a loop multiplies.

**How to fix it.** Look at the braces: is the second loop inside the first loop's body (multiply) or after it (add)?

### Mistake 3: Missing a loop hidden in a built-in method

**What you will see.** "One loop, so `O(n)`", and code that crawls on large inputs.

```js
function countSharedWork(first, second) {
  let comparisons = 0;
  for (const value of first) {
    // second.includes(value) hides this loop: it may compare with every item of second
    for (const candidate of second) {
      comparisons += 1;
      if (candidate === value) break;
    }
  }
  return comparisons;
}

function numbersFrom(start, count) {
  const numbers = [];
  for (let offset = 0; offset < count; offset += 1) numbers.push(start + offset);
  return numbers;
}

console.log(countSharedWork(numbersFrom(0, 500), numbersFrom(1000, 500)));
console.log(countSharedWork(numbersFrom(0, 1000), numbersFrom(5000, 1000)));
```

```output
250000
1000000
```

**Why it happens.** `second.includes(value)` is one call in the source, but scanning is its job. With no shared values the scan never stops early, so each of the `n` passes costs `n`.

**How to fix it.** For each method call inside a loop, check D.3. If it visits many items, multiply.

### Mistake 4: One letter for two unrelated inputs

**What you will see.** "O(n²)" for a nested loop over a 3-item list and a 1,000-item list.

```js
function stepsTwoLists(shortSize, longSize) {
  let steps = 0;
  for (let first = 0; first < shortSize; first += 1) {
    for (let second = 0; second < longSize; second += 1) steps += 1;
  }
  return steps;
}

console.log(stepsTwoLists(3, 1000));
```

```output
3000
```

**Why it happens.** Both loops "go over the input", so the mind says `n × n`. There are two inputs: the real count is `3 × 1000`.

**How to fix it.** Name the sizes `a` and `b` and write `O(a × b)`. If `a` is a small fixed number, the class collapses to `O(b)`.

### Mistake 5: Thinking a skipping loop is logarithmic

**What you will see.** `for (let value = 0; value < n; value += 2)` called `O(log n)`.

```js
function stepsStepByTwo(n) {
  let steps = 0;
  for (let value = 0; value < n; value += 2) steps += 1;
  return steps;
}

function stepsDoubling(n) {
  let steps = 0;
  for (let value = 1; value < n; value *= 2) steps += 1;
  return steps;
}

console.log(stepsStepByTwo(1000), stepsStepByTwo(2000));
console.log(stepsDoubling(1000), stepsDoubling(2000));
```

```output
500 1000
10 11
```

**Why it happens.** Skipping values feels faster, but adding a fixed number still needs `n / 2` passes, which is proportional to `n`.

**How to fix it.** Logarithmic loops **multiply or divide** the variable (`*= 2`, `/= 2`).

### Mistake 6: Believing the better class always wins

**What you will see.** A `50n` plan swapped for an `n²` plan, and the result is faster on small data but hopeless on large data.

```js
function cheaperPlan(n) {
  const planA = 50 * n; // linear, big constant
  const planB = n * n; // quadratic, constant of 1
  if (planA === planB) return `n=${n}: tie at ${planA}`;
  return planA < planB ? `n=${n}: A is cheaper (${planA} vs ${planB})` : `n=${n}: B is cheaper (${planB} vs ${planA})`;
}

for (const n of [10, 50, 100, 200]) {
  console.log(cheaperPlan(n));
}
```

```output
n=10: B is cheaper (100 vs 500)
n=50: tie at 2500
n=100: A is cheaper (5000 vs 10000)
n=200: A is cheaper (10000 vs 40000)
```

**Why it happens.** Big O compares shapes for large `n`. Below the crossing point, constants dominate.

**How to fix it.** Choose by the sizes you expect. For small sizes, count the real steps of both plans.

### Mistake 7: Counting the input as extra memory, or forgetting what the function allocates

**What you will see.** "This reverse function uses `O(n)` space because the array has `n` items", or "this recursive sum uses `O(1)` space because it makes no array".

```js
function reverseCopy(items) {
  const reversed = [];
  for (let index = items.length - 1; index >= 0; index -= 1) {
    reversed.push(items[index]);
  }
  return reversed;
}

function sumRecursive(items, index) {
  if (index === items.length) return 0;
  return items[index] + sumRecursive(items, index + 1);
}
```

**Why it happens.** The input exists whatever the function does, so it is not *extra*. `reverseCopy` builds an output of `n` items and needs only a few variables beyond it. `sumRecursive` creates no arrays but opens `n + 1` frames: `O(n)` auxiliary space.

**How to fix it.** List what the function creates: variables, new arrays, sets and stack frames. Leave out the input, and say how you treat the output.

## H. Guided exercises

### Guided exercise 1: Classify four snippets

State each time class, and what `n` means. Assume the worst case.

```js
function firstOrZero(items) {
  if (items.length === 0) return 0;
  return items[0];
}

function countBigAndSmall(items) {
  let big = 0;
  let small = 0;
  for (const value of items) {
    if (value > 100) big += 1;
  }
  for (const value of items) {
    if (value < 10) small += 1;
  }
  return [big, small];
}

function hasCloseNeighbours(items) {
  for (let first = 0; first < items.length; first += 1) {
    for (let second = 0; second < items.length; second += 1) {
      if (first !== second && Math.abs(items[first] - items[second]) <= 1) return true;
    }
  }
  return false;
}

function countDigits(number) {
  let digits = 0;
  let remaining = number;
  while (remaining > 0) {
    remaining = Math.floor(remaining / 10);
    digits += 1;
  }
  return digits;
}
```

<details><summary>Check your answer</summary>

1. `firstOrZero`: `O(1)`.
2. `countBigAndSmall`: `O(n)`, `n` = array length. Two loops in a row add to `2n`, and the 2 is dropped.
3. `hasCloseNeighbours`: `O(n²)`, `n` = array length. The inner loop sits inside the outer loop. The early `return true` only helps the best case.
4. `countDigits`: `O(log n)`, where `n` is the **value** of the number. Dividing by 10 shrinks the value by a constant factor each pass.

</details>

### Guided exercise 2: Find the crossing point

Plan A costs `5n²` steps and plan B costs `100n`. What is the smallest `n` where plan A costs **more** than plan B?

<details><summary>Check your answer</summary>

`5n² > 100n` means `n > 20`. At `n = 20` both cost 2,000 (a tie). At `n = 21`, plan A costs 2,205 and plan B costs 2,100. The answer is **21**.

</details>

### Guided exercise 3: Time and space of three functions

Give the time class and the auxiliary space (beyond the input and any returned output). `n` is the array length.

1. `sumItems(items)`: a `for` loop and one `total` variable.
2. `doubleAll(items)`: builds and returns a new array with every item times two.
3. `sumRecursive(items, index)` from Mistake 7.

<details><summary>Check your answer</summary>

1. Time `O(n)`, auxiliary space `O(1)`.
2. Time `O(n)`. The output is `O(n)`, and beyond it auxiliary space is `O(1)`. Total space is input plus output: `O(n)`.
3. Time `O(n)`, auxiliary space `O(n)`: `n + 1` frames are open at the deepest call.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems. They write small functions that **count operations**, **classify growth from step counts**, **compare growth** and find where one cost overtakes another, and **report time and space classes** for snippets described as data. Nothing is timed, so answers never vary between machines.

Suggested pacing:

1. Attempt problems 1 to 10 straight after this lesson, saying the class aloud before you code.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write down what `n` means before each solution.
4. For 31 to 40, predict the answer on paper first, then let your code confirm it.
5. Treat 41 to 50 as the challenge set, and do not open a solution before attempting the problem.

## J. Mastery checklist

- [ ] I can name the eight growth classes in order, from slowest-growing to fastest-growing, with a real-life picture for each.
- [ ] I can drop constants and lower-order terms from a step count and write the class.
- [ ] I can classify a function from its step counts at `n` and `2n` using the doubling ratio.
- [ ] I can state the class of a short snippet by deciding which blocks add and which multiply.
- [ ] I can say what `n` means, and use separate letters (`a`, `b`) for unrelated inputs.
- [ ] I can find the smallest `n` at which one cost formula overtakes another.
- [ ] I can separate input, output and auxiliary space, and give the auxiliary space of a loop, a copy and a recursion.
- [ ] I can explain why `push` is `O(1)` amortized even though a single push can cost `O(n)`.
- [ ] I can name three built-in array methods that hide a loop.
- [ ] I can explain why Big O does not predict seconds.

## K. Revision

### Recap

Big O notation names how the time or memory of an algorithm grows with the input size `n`. The eight classes form a ladder from slow-growing to explosive. Constants and lower-order terms are dropped because only the shape matters. Blocks in sequence add, nested blocks multiply, and built-in methods can hide loops. Space splits into input, output and auxiliary parts, and recursion costs stack memory. An amortized cost spreads an occasional expensive step, such as an array resize, over many cheap ones. Real running time also depends on constants and the engine, so we count steps.

### Rules to remember

- Always define `n`. Use `a` and `b` for different inputs.
- Drop constants and keep the dominant term.
- Sequential blocks add (keep the largest). A block inside a loop multiplies.
- Halving or doubling the variable gives `O(log n)`. Adding a fixed step is linear.
- Say worst case unless told otherwise. Say "amortized" only for a series of operations.
- Auxiliary space is the extra memory beyond the input and the output. Recursion depth counts.
- A better class can lose at small `n`. Big O is not a prediction of seconds.

### Self-test

1. Why is `3n + 7` called `O(n)`?

<details><summary>Answer</summary>

The `3` is a constant factor and the `7` a lower-order term. Neither changes the shape: when `n` doubles the work roughly doubles.

</details>

2. For `n = 1,000,000`, roughly how many steps does an `O(n log n)` algorithm take compared with an `O(n²)` one?

<details><summary>Answer</summary>

About 20 million against about one trillion (10¹²). The quadratic algorithm needs around 50,000 times as many steps.

</details>

3. A function reverses an array into a new array. What are its auxiliary, output and total space?

<details><summary>Answer</summary>

Auxiliary space beyond the returned array is `O(1)`, the output is `O(n)`, and total space is `O(n)`. (If you count the new array as auxiliary, say so: then it is `O(n)`.)

</details>

4. A single `push` can take `O(n)` steps. Why is it still called `O(1)` amortized?

<details><summary>Answer</summary>

With doubling, expensive pushes are rare and ever further apart. The copying over `n` pushes totals under `2n`, so the series costs under `3n`: a constant per push on average.

</details>

5. A loop runs over `a` names and calls `blocked.includes(name)` on a list of `b` blocked names each time. What is the time class?

<details><summary>Answer</summary>

`O(a × b)`. `includes` scans up to `b` items and runs `a` times. Two unrelated inputs need two letters.

</details>

**Previous:** [What an Algorithm Is and How to Measure Efficiency](../01-measuring-algorithm-efficiency/lesson.md) · **Next:** [Analyzing Loops and Recursion](../03-analyzing-loops-and-recursion/lesson.md)
