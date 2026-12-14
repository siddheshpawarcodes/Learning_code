# What an Algorithm Is and How to Measure Efficiency

> **Phase 4 · Topic 1 of 4 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [JavaScript Pitfalls That Affect Coding Challenges](../../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine you build a small online shop. You test the search box with ten products you typed in by hand and it answers instantly. A year later the shop sells a million products and the same search box freezes the page for a minute. Nothing in your code changed. Only the **amount of data** did.

This topic gives you a way to see that problem coming. Instead of asking "is my code fast?", you ask a better question: **how much more work does my code do when the input gets bigger?** You answer it with a tool you already know, a counter variable.

Where this matters:

- **Search boxes.** Checking every contact works for 50 items and hurts at 5 million.
- **Games.** A game redraws 60 times a second. If the work per redraw grows quickly with the number of characters, the frame rate collapses.
- **Data clean-up.** "Find the duplicate rows in this spreadsheet" can finish in a blink or never, depending on how it is written.
- **Interviews.** The follow-up to almost every challenge is "can you make it faster?", and you can only answer if you can measure.

Every later choice in this course ("use a hash table", "sort first") is justified by this lesson's idea: the choice does less work as the input grows. The next topic names the shapes of growth. Here we stay hands-on: we count, build tables and look at patterns.

## B. Prerequisites

- Functions that return values, including an object such as `{ index, steps }`: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md) and [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- `for` and `while` loops, early `return`, and loops inside loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Counters that go up by 1: [Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md).
- Linear search and the first match: [Searching and Filtering Arrays](../../03-javascript-for-dsa/02-searching-and-filtering/lesson.md).
- Best-case and worst-case test inputs: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- `Set`: [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Dry-run tables: [Problem Statements, Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 What an algorithm is

Think of a recipe for tea: boil the water, put a tea bag in a cup, pour the water, wait three minutes, remove the bag. Someone who has never made tea can follow it, because every step is clear, the order is fixed, and the recipe ends with a cup of tea.

An **algorithm** is that kind of recipe for a computer: a **precise, finite list of steps that turns an input into an output**. "Precise" means each step can be carried out without guessing. "Finite" means the procedure stops. "Keep adding numbers forever" is not an algorithm.

Keep three words apart. A **problem** says *what* we want ("find the largest number in a list"). An **algorithm** says *how*, in plain steps that do not depend on a language ("remember the first number; look at each other number once; if it is bigger, remember it instead"). A **program** is one way of writing the algorithm in a language such as JavaScript.

One problem usually has many algorithms. To find a name in a paper phone book you can check every name from page one, or open the book in the middle, see which half your name is in, and keep only that half. Both are correct. Their work is very different when the book has a million names.

### C.2 Correct first, then efficient

An algorithm has two separate qualities: **correctness** (the right answer for every valid input) and **efficiency** (how much work and memory it needs). A fast program with wrong answers is worthless, and a correct program that needs three hours is useless in a search box. So make it correct, **then** measure it, **then** improve it only if the measurement says so. This topic is about **time** (steps). Memory comes in the next topic.

### C.3 What we count: basic steps and counters

A computer does millions of tiny actions a second, so we pick **one kind of action that stands for the work** and count only that. A **basic step** is a small action whose cost does not depend on the input size: comparing two numbers, adding two numbers, reading one slot with `items[3]`. For a search the step is "look at one item". For a duplicate check it is "compare two items". Always say which step you count, because the number means nothing without that sentence.

To count, add a **counter**: a variable that starts at `0` and goes up by one each time the chosen step happens. Adding counting code is called **instrumenting** the function. Think of a pedometer. It does not time your walk, which depends on your mood and the hill. It counts steps, and the count is the same whether you stroll or hurry. The counter must never change the answer.

### C.4 What is n? Input size and growth tables

Efficiency is a relationship: **how does the number of steps change as the input grows?** We call the input size **n** and always say what it means. For an array it is the length. For a string it is the number of characters. For two lists we use `n` and `m`. For a single number be careful: `n` could be its **value** or its **number of digits**, which are very different, so say which.

The main tool of this topic is the **growth table**: one row per input size, with the number of steps beside it. Run the instrumented function on sizes such as 10, 100, 1000 (or 2, 4, 8, 16) and write down the counts. Then ask one question: **what happens to the steps when n doubles?** That is the **doubling test**, and it shows the shape of the growth even before you can explain the cause.

### C.5 Words for growth

For now we use plain words. The next topic gives the shapes official names, shown in the third column.

| When n doubles, the steps... | Plain words | Official name (next topic) | Example in this lesson |
|---|---|---|---|
| stay exactly the same | does not grow | constant | read only the first item |
| go up by one more | grows very slowly | logarithmic | halve n again and again |
| double | grows in step with n | linear | look at every item once |
| become about four times as many | grows with the square of n | quadratic | compare every pair of items |
| are multiplied again and again (one extra item doubles the steps) | explodes | exponential | try every on/off setting of n switches |

You do not need the names yet. The picture matters: some work stays flat, some grows gently, some grows in step with the data, and some grows so fast that a slightly bigger input is impossible.

### C.6 Best, worst and average case

The steps often depend on **which input of size n you get**, not only on n. Take **linear search**: look at the items one by one from the first until you find the target or run out. It is like searching your pockets for your keys.

- **Best case**: the keys are in the first pocket. One look.
- **Worst case**: the keys are in the last pocket, or not on you. You look at all `n` pockets.
- **Average case**: the keys are equally likely to be in any pocket. The looks are `1, 2, ..., n`, and their average is `(n + 1) / 2`, about half of `n`.

The average rests on an **assumption** about which inputs are likely, so state it. The best case is rarely useful. The **worst case** is used most, because it is a guarantee: no input of size n costs more.

### C.7 Why a stopwatch is the wrong tool

The first idea is to time the code with a clock:

```js
const start = performance.now(); // a clock built into Node.js
runTheAlgorithm();
const milliseconds = performance.now() - start;
console.log(milliseconds);
```

Run it four times on one laptop and you might see this (invented for illustration; yours will differ, which is the point):

```text
run 1: 4.8 ms
run 2: 1.9 ms
run 3: 1.2 ms
run 4: 1.3 ms
```

The same code gave four answers. A clock does not measure the algorithm, for several reasons:

1. **Different machines.** A phone, a laptop and a server run the same code at different speeds.
2. **Other programs** compete for the processor, so the time depends on what else is running.
3. **Warm-up.** JavaScript engines speed code up while it runs (just-in-time compilation), so the first run is slow and later ones are quick.
4. **Tiny inputs.** A job of a few microseconds is below what a clock measures reliably.
5. **Pauses.** The engine cleans up unused memory (garbage collection) when it chooses, and your timing includes the pause.
6. **Random test failures.** "Must finish in under 2 ms" passes on Monday and fails on Tuesday.

A **step count** has none of these problems. It is the same on every machine and every run, so you can check it with an exact assertion, and it answers the question we care about: how the work **grows**. The counter is our tiny deterministic alternative to a clock. You can even treat it as a "virtual clock" where one tick is one step (Problem 17 builds one).

There is an honest limit. A step count ignores how long each step really takes and ignores constant factors (a loop that does three things per pass is slower than one that does one, yet both grow in step with n). Counts give the **shape**, which matters most when choosing an algorithm.

### C.8 Comparing two algorithms fairly

1. Check that they give **the same answers** on the test inputs.
2. Count **the same kind of step** in both, and say what it is.
3. Run both on the **same inputs**, at several sizes, including each one's worst case.
4. Read the **growth**, not one row. At small n the winner can mislead: in Example 1 the formula costs *more* steps than the loop when n is 1, and far fewer when n is 1000.

## D. Syntax and rules

There is no new JavaScript here: variables, loops, objects and functions you already know, arranged so that they count. There are three ways to get a count out of a function.

**Way 1: a local counter, returned with the answer.** This is the default. Declare `let steps = 0;` inside the function (so each call starts fresh), add `steps += 1;` where the chosen step happens, and return `{ result, steps }`.

**Way 2: a meter object passed in.** When several functions share a count, or you count more than one kind of step, pass an object such as `{ comparisons: 0, additions: 0 }` and increase its fields:

```js
function sumWithMeter(items, meter) {
  let total = 0;
  for (const item of items) {
    total += item;
    meter.additions += 1;
  }
  return total;
}

const meter = { additions: 0 };
sumWithMeter([4, 5, 6], meter);
sumWithMeter([1, 1], meter);
console.log('additions so far:', meter.additions);
```

```output
additions so far: 5
```

The meter keeps growing across both calls (3 + 2 = 5). That is useful for a running total and a trap when you forget to reset it (Mistake 1).

**Way 3: a wrapper that counts calls.** Some problems wrap a function in a helper that counts how often it runs, using a closure (a function that remembers a variable from where it was created, see the helpers topic).

**A printing helper.** Growth tables are easier to read when columns line up. `padStart(8)` pads text on the left with spaces to 8 characters, and `...cells` collects any number of arguments into an array. The examples reuse this helper:

```js
function row(...cells) {
  return cells.map((cell) => String(cell).padStart(8)).join('');
}
```

**Rules of measuring, with reasons**

1. **Say what `n` is and what one step is before you count.** A count without those two sentences cannot be interpreted.
2. **Put the counter where the step happens**, before any early `return`. A counter after a `return` never runs.
3. **Start every measurement from zero.** A local variable does this automatically. A shared meter must be reset by hand.
4. **Do not change behaviour.** Check that the instrumented function gives the same answers.
5. **Count the same step in every algorithm you compare.**
6. **Choose inputs on purpose**: a best case, a worst case, and every position for an exact average. Build them with loops, never with random numbers or a clock, so results repeat exactly.
7. **Measure a ladder of sizes** (10, 100, 1000, or 2, 4, 8, 16) and apply the doubling test.
8. **Built-in methods hide loops.** `includes`, `indexOf` and `sort` do work you cannot see. Write the loop yourself, or count through a callback, to see it.
9. **A step count is a model.** It shows how work grows, not how many milliseconds you will wait.

## E. Code examples

### Example 1: The same answer, two algorithms, counted

**The problem in words.** Add up the numbers from 1 to `n`, either one by one or with the shortcut formula `n * (n + 1) / 2`. Count the work of each.

**The plan.**

```text
rule: one step = one arithmetic operation that builds the answer
loop version:    steps = 0; for each number from 1 to n: add it, steps = steps + 1
formula version: three operations (multiply, add, divide), whatever n is
check both give the same total, then print a growth table
```

**The code and its verified output.**

```js
function sumByLoop(n) {
  let total = 0;
  let steps = 0;
  for (let number = 1; number <= n; number += 1) {
    total += number;
    steps += 1;
  }
  return { total, steps };
}

function sumByFormula(n) {
  const total = (n * (n + 1)) / 2;
  return { total, steps: 3 };
}

function row(...cells) {
  return cells.map((cell) => String(cell).padStart(8)).join('');
}

console.log(row('n', 'loop', 'formula'));
for (const n of [1, 10, 100, 1000]) {
  const byLoop = sumByLoop(n);
  const byFormula = sumByFormula(n);
  console.log(row(n, byLoop.steps, byFormula.steps), '  same total:', byLoop.total === byFormula.total);
}
```

```output
       n    loop formula
       1       1       3   same total: true
      10      10       3   same total: true
     100     100       3   same total: true
    1000    1000       3   same total: true
```

**Line by line.**

1. `sumByLoop(n)` takes `n`, the biggest number to add. Here `n` is a **value**, and the loop runs once per number up to it.
2. `let total = 0; let steps = 0;` are two variables: the answer being built and the counter.
3. Inside the `for` loop, `total += number;` is the step we count, and `steps += 1;` records it right beside it.
4. `return { total, steps };` hands back both the answer and its cost.
5. `sumByFormula` does the whole job in three operations, so it reports `steps: 3` however big `n` is.
6. The loop at the bottom prints one row per `n`. The last column confirms the totals agree (correctness first).

**Reading the table.** When `n` is multiplied by 10, so are the loop's steps. The formula column never moves. At `n = 1` the formula is the *more expensive* one (3 steps against 1), which is why you read growth and not a single row.

### Example 2: Linear search, best, worst and average

**The problem in words.** Count how many items a linear search looks at in the best case, the worst case, and on average over every position.

**The plan.**

```text
steps = 0
for each position from the front:
    steps = steps + 1            (one look at one item)
    if the item is the target: return its position and steps
return -1 and steps              (looked at everything)
```

**The code and its verified output.**

```js
function linearSearchSteps(items, target) {
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) {
    steps += 1;
    if (items[index] === target) {
      return { index, steps };
    }
  }
  return { index: -1, steps };
}

const queue = [40, 15, 70, 25, 90, 35, 60, 10];
console.log('first item   :', linearSearchSteps(queue, 40));
console.log('last item    :', linearSearchSteps(queue, 10));
console.log('missing item :', linearSearchSteps(queue, 99));

let totalSteps = 0;
for (const item of queue) {
  totalSteps += linearSearchSteps(queue, item).steps;
}
console.log('average over all 8 positions:', totalSteps / queue.length);

for (const n of [10, 100, 1000]) {
  const items = [];
  for (let value = 1; value <= n; value += 1) {
    items.push(value);
  }
  let total = 0;
  for (const item of items) {
    total += linearSearchSteps(items, item).steps;
  }
  console.log('n =', n, ' best: 1  worst:', linearSearchSteps(items, n).steps, ' average:', total / n);
}
```

```output
first item   : { index: 0, steps: 1 }
last item    : { index: 7, steps: 8 }
missing item : { index: -1, steps: 8 }
average over all 8 positions: 4.5
n = 10  best: 1  worst: 10  average: 5.5
n = 100  best: 1  worst: 100  average: 50.5
n = 1000  best: 1  worst: 1000  average: 500.5
```

**Line by line.**

1. `steps += 1;` comes **before** the `if`, so the look that finds the target is counted. That is why the first item costs 1, not 0.
2. `return { index, steps };` inside the loop is the early exit at the first match.
3. After the loop, `return { index: -1, steps };` reports a miss. Every item was looked at, so `steps` equals the length.
4. The first three `console.log` lines show the best case, the worst case (last item) and the other worst case (a missing value).
5. The `for ... of queue` loop searches for **each** item once and adds up the steps (1 + 2 + ... + 8 = 36). `totalSteps / queue.length` is the exact average, 4.5, with no randomness.
6. The last loop builds `[1, 2, ..., n]` and repeats the measurement for three sizes.

**Reading the result.** The best case stays at 1, the worst case equals `n`, and the average is `(n + 1) / 2`. Best, worst and average are three different growth stories for one function.

### Example 3: A gallery of growth

**The problem in words.** See the five shapes from section C.5 with real counts, one small function per shape.

**The plan.**

```text
first : look at the first item only          -> 1 step
halve : cut n in half until it reaches 1     -> count the cuts
scan  : look at every item once              -> n steps
pairs : compare every item with every later one
switches: try every on/off setting of n switches (there are 2 x 2 x ... x 2 of them)
```

**The code and its verified output.**

```js
function stepsToReadFirst(n) {
  return n >= 1 ? 1 : 0;
}

function stepsToHalve(n) {
  let steps = 0;
  for (let remaining = n; remaining > 1; remaining = Math.floor(remaining / 2)) {
    steps += 1;
  }
  return steps;
}

function stepsToScan(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) {
    steps += 1;
  }
  return steps;
}

function stepsToComparePairs(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      steps += 1;
    }
  }
  return steps;
}

function stepsToTrySwitches(n) {
  let steps = 0;
  for (let setting = 0; setting < 2 ** n; setting += 1) {
    steps += 1;
  }
  return steps;
}

function row(...cells) {
  return cells.map((cell) => String(cell).padStart(9)).join('');
}

console.log(row('n', 'first', 'halve', 'scan', 'pairs', 'switches'));
for (const n of [2, 4, 8, 16, 20]) {
  console.log(row(n, stepsToReadFirst(n), stepsToHalve(n), stepsToScan(n), stepsToComparePairs(n), stepsToTrySwitches(n)));
}
```

```output
        n    first    halve     scan    pairs switches
        2        1        1        2        1        4
        4        1        2        4        6       16
        8        1        3        8       28      256
       16        1        4       16      120    65536
       20        1        4       20      190  1048576
```

**Line by line.**

1. `stepsToReadFirst` ignores `n` (apart from an empty input having nothing to read). Its cost is flat.
2. `stepsToHalve` counts how many times `n` can be cut in half (rounding down) before it reaches 1. The third part of the `for` header does the cutting.
3. `stepsToScan` is the plain counting loop: one step per item.
4. `stepsToComparePairs` has a loop inside a loop. The inner loop starts at `first + 1` so each pair is counted once.
5. `stepsToTrySwitches` runs `2 ** n` times. `2 ** n` is 2 multiplied by itself `n` times: 2 switches have 4 settings, 3 switches have 8.

**Applying the doubling test.** Compare `n = 8` with `n = 16`. First: 1 and 1, no change. Halve: 3 and 4, one more. Scan: 8 and 16, doubled. Pairs: 28 and 120, a little over four times. Switches: 256 and 65,536. At `n = 20` the switch column passes a million, and each new switch doubles it again, so the "explodes" shape is hopeless beyond tiny inputs.

### Example 4: Comparing two algorithms by their step counts

**The problem in words.** Does a list contain a duplicate? Algorithm A compares every pair. Algorithm B walks the list once and keeps a `Set` of what it has seen. We use inputs with **no** duplicates so neither can stop early: the worst case for both.

**The plan.**

```text
pairs: for each item, compare it with every later item; one step per comparison
set:   for each item, check the Set, then add the item; one step per item
(we treat one Set check as one step: a simplification the later topics revisit)
```

**The code and its verified output.**

```js
function hasDuplicateByPairs(items) {
  let steps = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      steps += 1;
      if (items[first] === items[second]) {
        return { found: true, steps };
      }
    }
  }
  return { found: false, steps };
}

function hasDuplicateBySet(items) {
  const seen = new Set();
  let steps = 0;
  for (const item of items) {
    steps += 1;
    if (seen.has(item)) {
      return { found: true, steps };
    }
    seen.add(item);
  }
  return { found: false, steps };
}

function row(...cells) {
  return cells.map((cell) => String(cell).padStart(9)).join('');
}

console.log(row('n', 'pairs', 'set', 'agree'));
for (const n of [10, 100, 1000]) {
  const distinct = [];
  for (let value = 1; value <= n; value += 1) {
    distinct.push(value * 3);
  }
  const byPairs = hasDuplicateByPairs(distinct);
  const bySet = hasDuplicateBySet(distinct);
  console.log(row(n, byPairs.steps, bySet.steps, byPairs.found === bySet.found));
}
```

```output
        n    pairs      set    agree
       10       45       10     true
      100     4950      100     true
     1000   499500     1000     true
```

**Line by line.**

1. `hasDuplicateByPairs` is the nested loop from Example 3 with a comparison inside. The early `return` makes a duplicate near the front cheap to find.
2. `hasDuplicateBySet` makes an empty `Set`. For each item it asks `seen.has(item)`: a hit is a duplicate, a miss means the item is new, so it is added.
3. In both, `steps += 1;` sits before the early return so the deciding step is counted.
4. The `agree` column checks that both return the same `found` value (rule C.8.1).
5. `value * 3` makes every number different, so neither version can stop early.

**Reading the result.** At `n = 1000`, pairs needs 499,500 steps and the Set needs 1,000. Ten times the data means about a hundred times the steps for pairs (45, 4,950, 499,500), but only ten times for the Set. Counting a Set check as one step is a simplification that the hash table topics revisit. The gap in shape is the lesson.

## F. Manual dry runs

A **dry run** executes the code by hand, one row per step.

### Dry run 1: Linear search with a counter

Input: `linearSearchSteps([40, 15, 70, 25], 70)`.

| Pass | index | steps after `steps += 1` | items[index] | equals 70? | action |
|---|---|---|---|---|---|
| start | | 0 | | | |
| 1 | 0 | 1 | 40 | no | continue |
| 2 | 1 | 2 | 15 | no | continue |
| 3 | 2 | 3 | 70 | yes | `return { index: 2, steps: 3 }` |

The match is at position 2 and needed three looks: the position plus one, because positions start at 0.

### Dry run 2: Duplicates by pairs, with an early exit

Input: `hasDuplicateByPairs([3, 8, 5, 8])`.

| Step | first | second | items[first] | items[second] | equal? | steps |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 3 | 8 | no | 1 |
| 2 | 0 | 2 | 3 | 5 | no | 2 |
| 3 | 0 | 3 | 3 | 8 | no | 3 |
| 4 | 1 | 2 | 8 | 5 | no | 4 |
| 5 | 1 | 3 | 8 | 8 | yes | 5, return `{ found: true, steps: 5 }` |

The duplicate was found after 5 of 6 possible pairs. For `[3, 8, 5, 9]` there is no duplicate, so all `4 * 3 / 2 = 6` pairs are compared.

## G. Common mistakes

### Mistake 1: Forgetting to reset a shared counter

**What you will see.** The same search reports a different number each time.

```js
let steps = 0; // declared outside the function: shared by every call

function searchLeaky(items, target) {
  for (let index = 0; index < items.length; index += 1) {
    steps += 1;
    if (items[index] === target) {
      return steps;
    }
  }
  return steps;
}

console.log(searchLeaky([5, 6, 7], 7));
console.log(searchLeaky([5, 6, 7], 7));
```

```output
3
6
```

**Why it happens.** `steps` lives outside the function, so the second call starts from the first call's total (3).

**How to fix it.** Declare `let steps = 0;` **inside** the function, or reset a shared meter before every measurement.

### Mistake 2: Counting only the interesting event

**What you will see.** A search for a missing item reports 0 steps, which cannot be right: you had to look at every item to learn it is missing.

```js
function searchCountsHits(items, target) {
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) {
    if (items[index] === target) {
      steps += 1; // wrong place: counts only the match
      return { index, steps };
    }
  }
  return { index: -1, steps };
}

console.log(searchCountsHits([5, 6, 7], 7));
console.log(searchCountsHits([5, 6, 7], 99));
```

```output
{ index: 2, steps: 1 }
{ index: -1, steps: 0 }
```

**Why it happens.** The counter is inside the `if`, so it counts successes. The step we chose is "look at one item", which happens on every pass.

**How to fix it.** Move `steps += 1;` to the top of the loop body, outside the `if`.

### Mistake 3: Counting different things in the two algorithms

**What you will see.** Two copies of the same algorithm get different counts, so one "looks" slower.

```js
function largestCountingComparisons(numbers) {
  let best = numbers[0];
  let steps = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    steps += 1; // counts comparisons only
    if (numbers[index] > best) {
      best = numbers[index];
    }
  }
  return { best, steps };
}

function largestCountingEverything(numbers) {
  let best = numbers[0];
  let steps = 1; // counts the first read...
  for (let index = 1; index < numbers.length; index += 1) {
    steps += 1;
    if (numbers[index] > best) {
      best = numbers[index];
      steps += 1; // ...and every assignment too
    }
  }
  return { best, steps };
}

const data = [3, 9, 4, 12, 7, 15, 2, 8];
console.log(largestCountingComparisons(data));
console.log(largestCountingEverything(data));
```

```output
{ best: 15, steps: 7 }
{ best: 15, steps: 11 }
```

**Why it happens.** The two programmers defined "one step" differently. The algorithm is identical, yet the totals are 7 and 11.

**How to fix it.** Write the rule down once ("one step = one comparison") and use it in both.

### Mistake 4: Measuring one input and generalising

**What you will see.** A conclusion such as "the search always takes one step", which is false.

```js
function linearSearchSteps(items, target) {
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) {
    steps += 1;
    if (items[index] === target) {
      return { index, steps };
    }
  }
  return { index: -1, steps };
}

const items = [];
for (let value = 1; value <= 1000; value += 1) {
  items.push(value);
}
console.log('target 1   :', linearSearchSteps(items, 1).steps);
console.log('target 1000:', linearSearchSteps(items, 1000).steps);
```

```output
target 1   : 1
target 1000: 1000
```

**Why it happens.** Looking for the first item is the best case. It says nothing about the worst case, which is 1000 times larger.

**How to fix it.** Measure the best case, the worst case and (when you can) the average, at several sizes.

### Mistake 5: Forgetting what `n` means

**What you will see.** Two functions that both "take a number" have wildly different costs.

```js
function sumUpToSteps(value) {
  let steps = 0;
  for (let number = 1; number <= value; number += 1) {
    steps += 1;
  }
  return steps;
}

function countDigitsSteps(value) {
  let steps = 0;
  for (let remaining = value; remaining > 0; remaining = Math.floor(remaining / 10)) {
    steps += 1;
  }
  return steps;
}

console.log(sumUpToSteps(1000000), countDigitsSteps(1000000));
```

```output
1000000 7
```

**Why it happens.** The first function loops once per number up to the **value** (one million trips). The second loops once per **digit** (seven trips).

**How to fix it.** Say what `n` is first: "n is the value" or "n is the number of digits". The cost is a function of that quantity.

### Mistake 6: Missing the work hidden inside a built-in method

**What you will see.** A count of "6 steps" for a function that really does much more.

```js
function uniqueItemsOuterOnly(items) {
  const unique = [];
  let steps = 0;
  for (const item of items) {
    steps += 1; // counts the outer loop only
    if (!unique.includes(item)) {
      unique.push(item);
    }
  }
  return { unique, steps };
}

function uniqueItemsCountingInside(items) {
  const unique = [];
  let steps = 0;
  for (const item of items) {
    let alreadyThere = false;
    for (const known of unique) {
      steps += 1; // one comparison, written out by hand
      if (known === item) {
        alreadyThere = true;
        break;
      }
    }
    if (!alreadyThere) {
      unique.push(item);
    }
  }
  return { unique, steps };
}

const ids = [1, 2, 3, 4, 5, 6];
console.log(uniqueItemsOuterOnly(ids).steps, uniqueItemsCountingInside(ids).steps);
```

```output
6 15
```

**Why it happens.** `unique.includes(item)` is itself a loop over `unique`. With six different ids the hidden comparisons add up to 15 (`0 + 1 + 2 + 3 + 4 + 5`), the same pair-comparison shape as before.

**How to fix it.** Write the inner loop yourself, as the second function does, or count through a callback. Treat any built-in that searches or sorts as a loop.

## H. Guided exercises

### Guided exercise 1: Predict, then count

How many times does `steps += 1` run for `n = 4` and for `n = 10`?

```js
function mysteryCount(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = 0; second < 3; second += 1) {
      steps += 1;
    }
  }
  return steps;
}
```

<details><summary>Check your answer</summary>

The outer loop runs `n` times and each pass runs the inner loop exactly 3 times, whatever `n` is. The count is `3 * n`: **12** for `n = 4` and **30** for `n = 10`. Doubling `n` doubles the steps, so the growth is in step with `n`. The inner loop is a constant factor, not a second source of growth.

</details>

### Guided exercise 2: Put the counter in the right place

This function returns `{ index, steps }` for the first even number, counting every number it looks at (including the even one). Fill in the two blanks marked `___`.

```text
function firstEvenWithSteps(numbers) {
  let steps = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    ___;
    if (numbers[index] % 2 === 0) {
      return { index, steps };
    }
  }
  return ___;
}
```

<details><summary>Check your answer</summary>

The first blank is `steps += 1`, placed before the `if` so the even number's own look is counted. The second is `{ index: -1, steps }`, the answer when there is no even number. For `[3, 5, 8, 9]` the result is `{ index: 2, steps: 3 }`, and for `[3, 5]` it is `{ index: -1, steps: 2 }`.

</details>

### Guided exercise 3: Read a growth table

Name the growth of each column with the doubling test.

| n | A | B | C |
|---|---|---|---|
| 100 | 7 | 100 | 10000 |
| 200 | 8 | 200 | 40000 |
| 400 | 9 | 400 | 160000 |

<details><summary>Check your answer</summary>

A gains exactly one each time `n` doubles: it grows very slowly. B doubles each time: it grows in step with `n`. C is multiplied by four each time: it grows with the square of `n`. You need only the table, not the code.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems about counting steps, building growth tables, finding best and worst cases and comparing algorithms, with solutions and dry runs. No problem uses a clock or random numbers, so every answer can be checked exactly.

Suggested pacing: do problems 1 to 10 right after this lesson, writing the expected count on paper first. Re-read section G, then do 11 to 20. For 21 to 30 say what `n` and one step are before coding. For 31 to 40 build a growth table each time. Treat 41 to 50 as investigations: predict, measure, compare.

## J. Mastery checklist

- [ ] I can explain what an algorithm is and how it differs from a problem and from a program.
- [ ] I can add a counter that counts one named kind of step, placed before any early `return`.
- [ ] I can return both an answer and its step count from a function.
- [ ] I can build a growth table of `n` against steps for sizes such as 10, 100 and 1000.
- [ ] I can apply the doubling test and name the growth: constant, very slow, in step with n, square or explosive.
- [ ] I can find the best, worst and exact average steps of a linear search and state what the average assumes.
- [ ] I can give four reasons a stopwatch is unreliable and say why a step count is not.
- [ ] I can compare two algorithms fairly and spot work hidden inside a built-in method.

## K. Revision

### Recap

One problem can have several correct algorithms that do very different amounts of work. You measure work by choosing one basic step, saying what `n` is and adding a counter. Running the instrumented code on a ladder of sizes gives a growth table, and the doubling test turns it into a growth shape. A function has a best, a worst and an average case, and the worst case is the usual guarantee. A stopwatch varies with machine, load and warm-up, so we count steps instead.

### Rules to remember

- Correct first, then efficient.
- Say what `n` is and what one step is before counting.
- Put the counter where the step happens, before any early return, and start it from zero.
- Count the same step in every algorithm you compare, and check the answers agree.
- Measure best, worst and average cases at several sizes.
- Use the doubling test: same, plus one, doubled, about four times, or multiplied again and again.
- Build inputs with loops, never random numbers or a clock.
- Built-in methods hide loops, and a step count shows shape, not seconds.

### Self-test

1. What do the words problem, algorithm and program describe?

<details><summary>Answer</summary>

A problem says what result we want. An algorithm is a precise, finite list of steps, independent of any language, that produces it. A program is the algorithm written in a language.

</details>

2. Why is a step count better than a stopwatch for comparing algorithms?

<details><summary>Answer</summary>

A step count is the same on every machine and run, so it can be asserted exactly. A stopwatch changes with the computer, other programs, warm-up and garbage collection. A count also shows how the work grows with `n`.

</details>

3. A linear search runs on 500 items. What are its best, worst and average step counts (one step per item looked at, target equally likely at each position)?

<details><summary>Answer</summary>

Best case 1, worst case 500 (the last item or a missing one), average `(500 + 1) / 2 = 250.5`.

</details>

4. When `n` doubles, the steps of function X go from 90 to 360. How does X grow?

<details><summary>Answer</summary>

The steps became four times as many, so X grows with the square of `n`.

</details>

5. A function calls `items.includes(x)` on every pass of a loop over `items`. Why is counting only the outer loop misleading?

<details><summary>Answer</summary>

`includes` searches the array, so it is a loop of its own. The outer loop runs `n` times and each pass hides up to `n` comparisons, so the real work is far more than `n` steps.

</details>

**Previous:** [JavaScript Pitfalls That Affect Coding Challenges](../../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md) · **Next:** [Big O Notation: Time and Space](../02-big-o-notation/lesson.md)
