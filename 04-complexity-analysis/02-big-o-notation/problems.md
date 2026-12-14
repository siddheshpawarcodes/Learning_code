# Big O Notation: Time and Space: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 4** · **Level 2**
> **Prerequisites:** [What an Algorithm Is and How to Measure Efficiency](../01-measuring-algorithm-efficiency/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Name the eight growth classes, order them on a ladder, and match each to a plain-English shape.
- Compute operation counts by running instrumented code, and read the class from the counts.
- Classify growth from step counts using the doubling ratio, and know why small sizes can mislead.
- Drop constants and lower-order terms, and find the size at which one cost overtakes another.
- Separate input, output and auxiliary space, including recursion stack space.
- Explain amortized cost with a dynamic array that doubles.
- Report time and space classes for snippets described as plain data.
- Spot the loops hidden inside built-in operations, and see where real engines and constants matter.

## The concept in brief

Big O notation names **how the work (or the memory) of an algorithm grows as the input size `n` grows**, ignoring constants and lower-order terms. The classes form a ladder, slowest-growing first:

```text
O(1)  <  O(log n)  <  O(n)  <  O(n log n)  <  O(n^2)  <  O(n^3)  <  O(2^n)  <  O(n!)
```

Every problem here is a runnable function. Nothing is timed. You count steps, compute formulas, compare growth, and report classes as data, so every answer is the same on every machine.

## Syntax and important rules

- **Class labels are strings** written exactly as in the ladder above, with `^` for powers: `'O(n^2)'`, `'O(n log n)'`. A **step function** takes `n` and returns a number of steps, such as `(n) => 3 * n + 7`.
- **The doubling bands** (used by problems 11, 12, 26, 40 and 49). With `r = stepsAtTwoN / stepsAtN`, and `n` at least 1000 so that lower-order terms have faded:

| `r` | class |
|---|---|
| exactly 1 | `'O(1)'` |
| below 1.5 | `'O(log n)'` |
| 1.5 up to (not including) 2.1 | `'O(n)'` |
| 2.1 up to (not including) 3 | `'O(n log n)'` |
| 3 up to (not including) 6 | `'O(n^2)'` |
| 6 or more | `'O(n^3)'` |

- **Space convention.** Auxiliary space is the extra memory an algorithm creates beyond its input and beyond the output it returns. Total space is input plus output plus auxiliary.
- **Dynamic array model** (problems 18, 44 and 45). Capacity starts at 1. A push on a full array copies every stored item into a block of double the capacity, then stores the new item. A push costs `1 + items copied`.
- Use `Math.log2(n)` only for sizes that are powers of two, where the answer is exact. Otherwise count with a loop.
- `assert.equal(-0, 0)` fails, because `-0` and `0` are different values to `Object.is`. A product such as `n * (n - 1) / 2` is `-0` when `n` is 1 and the factors have mixed signs, so guard small `n` explicitly when it matters.
- From Problem 21 on, write down what `n` means before you code.

## Worked examples

### Worked Example 1: Which Stage Dominates

**Restate the task.** A function runs three stages: a setup that always takes 10 steps, a scan that takes `n` steps, and a pair check that takes `n × (n - 1) / 2` steps. Count each stage by running real loops, and return the name of the stage with the most steps (`'setup'`, `'scan'` or `'pairs'`). On a tie the earlier stage wins.

**Inputs and outputs.** Input: `n`, a non-negative integer. Output: a string.

**By hand.** `n = 4`: setup 10, scan 4, pairs 6, so `'setup'`. `n = 6`: setup 10, scan 6, pairs 15, so `'pairs'`. The winner changes with `n`, which is why we keep only the dominant term at large `n`.

**Pseudocode.**

```text
count setup, scan and pairs with three loops
winner = setup; if scan is bigger, winner = scan; if pairs is bigger than the best so far, winner = pairs
return winner
```

**Code, with a test and its verified output.**

```js
function dominantStage(n) {
  let setup = 0;
  for (let step = 0; step < 10; step += 1) setup += 1; // a fixed 10 steps
  let scan = 0;
  for (let index = 0; index < n; index += 1) scan += 1;
  let pairs = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) pairs += 1;
  }

  let winner = 'setup';
  let most = setup;
  if (scan > most) {
    winner = 'scan';
    most = scan;
  }
  if (pairs > most) {
    winner = 'pairs';
    most = pairs;
  }
  return winner;
}

for (const n of [4, 5, 6, 1000]) {
  console.log(`n=${n}: ${dominantStage(n)}`);
}
```

```output
n=4: setup
n=5: setup
n=6: pairs
n=1000: pairs
```

**Why it works, by trace.** At `n = 5` the pairs stage counts `5 × 4 / 2 = 10`, tied with the setup, and the strict `>` keeps `'setup'`. At `n = 6` it counts 15 and wins. Time `O(n²)` overall, because the pairs stage dominates for large `n`. Auxiliary space `O(1)`.

### Worked Example 2: Measure the Doubling Ratio of a Step Function

**Restate the task.** Write `doublingRatioOf(stepFunction, n)` that calls the step function at `n` and at `2n` and returns the ratio of the two results, rounded to two decimal places.

**Inputs and outputs.** Input: a function `stepFunction` and a positive integer `n`. Output: a number.

**By hand.** For `(n) => 3 * n + 7` at `n = 1000`: `3007` steps, then `6007` steps, ratio `6007 / 3007 = 1.9976...`, so `2`. The constant 7 barely matters at this size.

**Pseudocode.**

```text
ratio = stepFunction(2n) / stepFunction(n)
return ratio rounded to two decimals
```

**Code, with a test and its verified output.**

```js
function doublingRatioOf(stepFunction, n) {
  const ratio = stepFunction(2 * n) / stepFunction(n);
  return Math.round(ratio * 100) / 100;
}

console.log(doublingRatioOf((n) => 5, 1000));
console.log(doublingRatioOf((n) => 3 * n + 7, 1000));
console.log(doublingRatioOf((n) => n * n, 1000));
console.log(doublingRatioOf((n) => n * Math.floor(Math.log2(n)), 1024));
```

```output
1
2
4
2.2
```

**Why it works, by trace.** A function is a value, so it can be passed in and called twice. `Math.round(ratio * 100) / 100` keeps two decimals. The ratios 1, 2, 4 and a little over 2 are the shapes constant, linear, quadratic and `n log n`. Time `O(1)` plus the cost of two calls. Auxiliary space `O(1)`.

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea.
2. **Read the statement twice.** Say in your own words what goes in and what comes out, and check the `Example` block.
3. **Try before you peek.** Open the hints one at a time. Hint 3 gives the idea, never the finished code.
4. **Dry run on paper** with a small input before you code.
5. **Write your code in a separate file** (for example `problem-07.js`), call it on the examples, and tick the practice boxes.
6. **Only then read the solution.** Compare approaches, then run the solution file to see its assertions pass.

Difficulty bands: 1 to 20 are **Beginner**, 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Fill the Growth Row | Beginner | Evaluating 1, n, n squared and n cubed into an object |
| 2 | Guesses in a Higher-Lower Game | Beginner | Doubling the covered range per guess (log intuition) |
| 3 | Match the Shape to a Class | Beginner | Naming a class from a plain-English shape |
| 4 | Which Class Grows Faster | Beginner | Ranking classes on the ladder |
| 5 | Doubling the Input | Beginner | Computing a doubling ratio |
| 6 | Sequential Blocks Add Up | Beginner | Counting steps of loops that run one after another |
| 7 | Nested Blocks Multiply | Beginner | Counting a loop inside a loop with two sizes |
| 8 | Spot the Hidden Loop | Beginner | Knowing which operations visit many items |
| 9 | Sort the Classes by Growth | Beginner | Ordering classes without changing the input |
| 10 | Drop the Constants | Beginner | Reading the class off polynomial coefficients |
| 11 | Classify From a Doubling Test | Beginner | Turning a step-count ratio into a class |
| 12 | Fix the Exact Doubling Test | Beginner | Debugging an exact test that lower-order terms break |
| 13 | Evaluate a Growth Formula | Beginner | Computing each class's value at a given n |
| 14 | A Bigger Stride Is Still Linear | Beginner | Counting passes of a loop that skips |
| 15 | Run Two Stages in Sequence | Beginner | Sequential classes keep the larger one |
| 16 | Auxiliary and Total Space | Beginner | Separating input, output and auxiliary memory |
| 17 | Nesting Depth of a Snippet | Beginner | Counting loop nesting in a snippet described as data |
| 18 | Count the Resize Copies | Beginner | Counting copies in a doubling dynamic array |
| 19 | Which Plan Wins at Each Size | Beginner | Small inputs can reverse the winner |
| 20 | Back-of-the-Envelope Seconds | Beginner | Turning a step count into seconds |
| 21 | Build a Label From Exponents | Basic | Formatting classes such as O(n^2 log n) |
| 22 | Find the Dominant Term | Basic | Dropping constants and lower-order terms |
| 23 | Where the Quadratic Wins | Basic | Smallest n where n squared passes a linear cost |
| 24 | Biggest Input Within a Budget | Basic | The largest n a class can handle |
| 25 | Tight, Loose or Wrong | Basic | Upper bounds can be valid but loose |
| 26 | Classify a Step Function | Basic | Calling a function at n and 2n to find its class |
| 27 | Spot the Logarithm | Basic | Constant growth per doubling |
| 28 | Count the Brute-Force Candidates | Basic | Pairs, triples, subsets and orderings |
| 29 | Levels Times Work | Basic | Where n log n comes from |
| 30 | Scan Before You Add | Basic | A hidden scan inside a loop, counted |
| 31 | Do They Grow Alike | Intermediate | Same class means the ratio settles |
| 32 | Overtake and Stay Ahead | Intermediate | Finding where one cost stays above another |
| 33 | Spread in a Loop | Intermediate | Copying inside a loop |
| 34 | Drain a Queue With shift | Intermediate | Counting item moves of a front removal |
| 35 | Spend Memory to Save Time | Intermediate | Step counts of a nested check against a Set |
| 36 | Calls Versus Depth | Intermediate | Exponential time with linear stack space |
| 37 | Time Class of a Snippet | Intermediate | Evaluating a snippet described as data |
| 38 | Space From an Allocation List | Intermediate | Auxiliary and total space from data |
| 39 | When Sorting First Pays Off | Intermediate | Up-front cost against per-query cost |
| 40 | Trust the Largest Sizes | Intermediate | Small sizes mislead the doubling test |
| 41 | Spot Exponential or Factorial | Medium | Ratios of consecutive step counts |
| 42 | First Failure of a Witness | Medium | Testing the c and n0 definition |
| 43 | Smallest Witness Constant | Medium | The smallest c that works from n0 |
| 44 | Worst Running Average | Medium | Amortized cost bounds every running average |
| 45 | Does a Charge of Three Cover Every Resize | Medium | The piggy-bank argument for amortized cost |
| 46 | Flips of a Binary Counter | Medium | A second amortized example: bit flips per increment |
| 47 | Peak Memory of a Copying Recursion | Medium | Hidden space from slicing in recursion |
| 48 | Build a Full Complexity Report | Medium | Time, auxiliary and total space from one description |
| 49 | Rank Mystery Functions | Medium | Classifying several functions, then ordering them |
| 50 | Pick the Cheapest Plan Under a Memory Cap | Medium | Choosing between plans by time and space |

## Problems

### Problem 01: Fill the Growth Row

- **Difficulty:** Beginner
- **Concepts:** growth classes, `*`, object literal
- **Problem description:** Four growth classes can be written as formulas in `n`: constant (always 1), linear (`n`), quadratic (`n` times `n`) and cubic (`n` times `n` times `n`). Write `growthRow(n)` that returns an object with those four values, so you can see how quickly they pull apart.
- **Input:** `n`, a whole number.
- **Output:** An object with the properties `constant`, `linear`, `quadratic` and `cubic`.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  growthRow(10)
  Output: { constant: 1, linear: 10, quadratic: 100, cubic: 1000 }
  Input:  growthRow(1)
  Output: { constant: 1, linear: 1, quadratic: 1, cubic: 1 }
  ```

- **Explanation:** At `n = 10` the three growing columns are 10, 10 × 10 and 10 × 10 × 10. At `n = 1` every class gives 1, because classes only separate once `n` grows.
- **Hints:**
  - **Hint 1:** Which of the four values does not depend on `n` at all?
  - **Hint 2:** Multiply `n` by itself for the quadratic value. Use one more multiplication for the cubic value.
  - **Hint 3:** Return an object whose four property names are the class names. The constant property is always 1, the linear property is `n`, and the other two are products of copies of `n`.
- **Starter code:**

  ```js
  function growthRow(n) {
    // TODO: return the object with constant, linear, quadratic and cubic values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Guesses in a Higher-Lower Game

- **Difficulty:** Beginner
- **Concepts:** logarithmic growth, loop that doubles, `while`
- **Problem description:** A friend picks a whole number from 1 to `rangeSize`. After each guess they answer "higher", "lower" or "correct". If you always guess the middle of the numbers still possible, what is the **largest number of guesses** you could ever need? Write `maxGuessesNeeded(rangeSize)`. You do not need to play the game. Notice that one guess handles a range of 1, two guesses can handle a range of 3, and each extra guess roughly doubles what you can handle.
- **Input:** `rangeSize`, the count of possible numbers.
- **Output:** The largest number of guesses needed, as a whole number.
- **Constraints:** `1 <= rangeSize <= 10000000`.
- **Example:**

  ```text
  Input:  maxGuessesNeeded(7)
  Output: 3
  Input:  maxGuessesNeeded(1000)
  Output: 10
  Input:  maxGuessesNeeded(1)
  Output: 1
  ```

- **Explanation:** With 3 guesses you can handle 7 numbers: guess the middle, and each half of 3 numbers needs 2 more guesses. For 1000 numbers, 9 guesses handle only 511 numbers and 10 guesses handle 1023, so 10 are needed.
- **Hints:**
  - **Hint 1:** If `g` guesses can handle `covered` numbers, how many can `g + 1` guesses handle? (Guess the middle, then each half is handled by `g` guesses.)
  - **Hint 2:** Start with 0 guesses and 0 numbers covered. Keep adding a guess until the covered count reaches `rangeSize`.
  - **Hint 3:** `guesses = 0, covered = 0`. While `covered < rangeSize`: `guesses = guesses + 1`, and the new `covered` is twice the old one plus 1 (the middle number itself). Return `guesses`.
- **Starter code:**

  ```js
  function maxGuessesNeeded(rangeSize) {
    // TODO: add guesses until the covered count reaches rangeSize
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Match the Shape to a Class

- **Difficulty:** Beginner
- **Concepts:** growth classes, lookup table, `Object.hasOwn`
- **Problem description:** Each growth class has a plain-English shape. Write `classOfShape(shape)` that maps one of these eight exact phrases to its class label, and returns `'unknown'` for any other text: `'read one item by its index'` is `'O(1)'`; `'halve the search range each step'` is `'O(log n)'`; `'visit every item once'` is `'O(n)'`; `'split in halves and merge back'` is `'O(n log n)'`; `'compare every pair of items'` is `'O(n^2)'`; `'compare every trio of items'` is `'O(n^3)'`; `'try every subset of the items'` is `'O(2^n)'`; `'try every ordering of the items'` is `'O(n!)'`.
- **Input:** `shape`, a string.
- **Output:** A class label string, or `'unknown'`.
- **Constraints:** Matching is exact (same letters and spaces). The input may be any string, including `'constructor'`.
- **Example:**

  ```text
  Input:  classOfShape('visit every item once')
  Output: 'O(n)'
  Input:  classOfShape('try every ordering of the items')
  Output: 'O(n!)'
  Input:  classOfShape('juggle flaming torches')
  Output: 'unknown'
  ```

- **Explanation:** The phrase `'visit every item once'` is the shape of a single loop, which is linear. The third phrase is not in the table, so the answer is `'unknown'`.
- **Hints:**
  - **Hint 1:** A table of "phrase to class" pairs is an object.
  - **Hint 2:** Reading `table[shape]` for a missing phrase gives `undefined`, but some words (like `'constructor'`) exist on every object. `Object.hasOwn(table, key)` asks only about the table's own entries.
  - **Hint 3:** Build the object once. If the table has its own entry for `shape`, return it. Otherwise return `'unknown'`.
- **Starter code:**

  ```js
  function classOfShape(shape) {
    // TODO: look the shape up in a table of the eight phrases
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Which Class Grows Faster

- **Difficulty:** Beginner
- **Concepts:** the growth ladder, comparing ranks
- **Problem description:** Write `growsFaster(classA, classB)` that returns `true` when `classA` grows **strictly faster** than `classB` on the ladder `O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)`, and `false` otherwise (including when the two are equal).
- **Input:** `classA` and `classB`, two labels from the ladder.
- **Output:** A boolean.
- **Constraints:** Both labels are spelled exactly as in the ladder.
- **Example:**

  ```text
  Input:  growsFaster('O(n^2)', 'O(n)')
  Output: true
  Input:  growsFaster('O(n)', 'O(n log n)')
  Output: false
  Input:  growsFaster('O(n)', 'O(n)')
  Output: false
  ```

- **Explanation:** `n²` outgrows `n`, so the first is `true`. `n` does not outgrow `n log n`, so the second is `false`. Equal classes do not grow faster than each other.
- **Hints:**
  - **Hint 1:** The ladder is an ordered list. A class later in the list grows faster.
  - **Hint 2:** Give each label a number: its position on the ladder. A number comparison then settles it.
  - **Hint 3:** Make an object that maps each of the eight labels to its position 0 to 7. Look up both labels and return whether the first position is greater than the second.
- **Starter code:**

  ```js
  function growsFaster(classA, classB) {
    // TODO: compare the ladder positions of the two classes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Doubling the Input

- **Difficulty:** Beginner
- **Concepts:** doubling test, ratio, rounding
- **Problem description:** The doubling test asks: when `n` doubles, how many times bigger does the step count get? Write `doublingRatio(stepsAtN, stepsAtTwoN)` that returns the step count at `2n` divided by the step count at `n`, rounded to **two decimal places**. A ratio near 2 is the linear shape, near 4 the quadratic shape.
- **Input:** `stepsAtN`, the steps counted at size `n`; `stepsAtTwoN`, the steps counted at size `2n`.
- **Output:** A number with at most two decimal places.
- **Constraints:** `stepsAtN > 0`.
- **Example:**

  ```text
  Input:  doublingRatio(100, 200)
  Output: 2
  Input:  doublingRatio(100, 400)
  Output: 4
  Input:  doublingRatio(10240, 22528)
  Output: 2.2
  Input:  doublingRatio(3, 7)
  Output: 2.33
  ```

- **Explanation:** `200 / 100` is 2 and `400 / 100` is 4. `22528 / 10240` is exactly 2.2, a little over 2, which is the `n log n` shape. `7 / 3` is 2.3333..., rounded to 2.33.
- **Hints:**
  - **Hint 1:** The ratio is one number divided by the other.
  - **Hint 2:** `Math.round` rounds to a whole number. To keep two decimals, multiply by 100 first.
  - **Hint 3:** Divide, multiply the result by 100, round it, then divide by 100.
- **Starter code:**

  ```js
  function doublingRatio(stepsAtN, stepsAtTwoN) {
    // TODO: divide, then round to two decimal places
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Sequential Blocks Add Up

- **Difficulty:** Beginner
- **Concepts:** counting steps, loops one after another, adding blocks
- **Problem description:** A report function does three jobs one after another: it adds up `n` prices (one step per price), it finds the largest of the `n` prices (one step per price), and it prints a heading (one step). Write `sequentialBlocksSteps(n)` that runs the three jobs as real loops and statements with a counter, and returns an object `{ steps, growth }`. `steps` is the counted total. `growth` is the class of the whole function, as a label string.
- **Input:** `n`, the number of prices.
- **Output:** An object with a number `steps` and a string `growth`.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  sequentialBlocksSteps(5)
  Output: { steps: 11, growth: 'O(n)' }
  Input:  sequentialBlocksSteps(0)
  Output: { steps: 1, growth: 'O(n)' }
  ```

- **Explanation:** For `n = 5` the jobs cost 5, 5 and 1 steps, so 11 in total. Blocks that run one after another add. The total `2n + 1` has its constants dropped, leaving `O(n)`. With no prices only the heading step remains.
- **Hints:**
  - **Hint 1:** The total is the sum of three separate counts.
  - **Hint 2:** Use one counter. Two `for` loops each add 1 per price, and one more statement adds 1 for the heading.
  - **Hint 3:** `steps = 0`. Loop `n` times adding 1. Loop `n` times adding 1. Add 1 for the heading. Return the object with `steps` and the fixed label for linear growth.
- **Starter code:**

  ```js
  function sequentialBlocksSteps(n) {
    // TODO: count three jobs that run one after another
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Nested Blocks Multiply

- **Difficulty:** Beginner
- **Concepts:** nested loops, multiplying blocks, two input sizes
- **Problem description:** A cinema has `rowCount` rows with `columnCount` seats in each row. A program visits every seat of every row, one step per seat. Write `nestedBlocksSteps(rowCount, columnCount)` that counts the steps by running a loop inside a loop. Because the two sizes are unrelated, the class is `O(rowCount × columnCount)`, not `O(n²)`.
- **Input:** `rowCount` and `columnCount`, two whole numbers.
- **Output:** The number of steps counted.
- **Constraints:** `0 <= rowCount, columnCount <= 1000`.
- **Example:**

  ```text
  Input:  nestedBlocksSteps(3, 4)
  Output: 12
  Input:  nestedBlocksSteps(0, 5)
  Output: 0
  Input:  nestedBlocksSteps(1000, 3)
  Output: 3000
  ```

- **Explanation:** Three rows with four seats each give `3 × 4 = 12` visits. With no rows nothing is visited. A short, wide cinema of 3 columns and 1000 rows takes 3000 steps, nowhere near a million.
- **Hints:**
  - **Hint 1:** For every row you must visit every seat of that row.
  - **Hint 2:** The outer loop counts rows, and the inner loop counts seats. Add 1 to a counter inside the inner loop.
  - **Hint 3:** `steps = 0`. For each row from 0 to `rowCount - 1`: for each seat from 0 to `columnCount - 1`: add 1. Return `steps`.
- **Starter code:**

  ```js
  function nestedBlocksSteps(rowCount, columnCount) {
    // TODO: count one step per seat with a loop inside a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Spot the Hidden Loop

- **Difficulty:** Beginner
- **Concepts:** hidden loops, costs of built-in operations
- **Problem description:** Some operations look like one step but visit many items inside. Write `hasHiddenLoop(operation)` that takes the text of an operation and returns `true` when its cost grows with the size of the data (it hides a loop), `false` when it takes a constant number of steps, and `null` for any text it does not know. Use the working costs from the lesson. Constant: `items[i]`, `items.length`, `items.push(x)`, `items.pop()`, `map.get(key)`, `set.has(x)`, `set.add(x)`. Growing: `items.shift()`, `items.unshift(x)`, `items.splice(i, 1)`, `items.includes(x)`, `items.indexOf(x)`, `items.slice()`, `[...items]`, `items.join(",")`, `items.sort(compare)`.
- **Input:** `operation`, a string.
- **Output:** `true`, `false` or `null`.
- **Constraints:** Match the text exactly as written above.
- **Example:**

  ```text
  Input:  hasHiddenLoop('items.includes(x)')
  Output: true
  Input:  hasHiddenLoop('set.has(x)')
  Output: false
  Input:  hasHiddenLoop('items.fly()')
  Output: null
  ```

- **Explanation:** `includes` scans the items until it finds `x`, so its cost grows with the length. `set.has` uses hashing and takes one step on average. `items.fly()` is not in the list, so the answer is `null`.
- **Hints:**
  - **Hint 1:** The answer for each known operation is fixed. A table (an object) suits that.
  - **Hint 2:** Store `true` or `false` against each operation text. Use `Object.hasOwn` so an unknown text such as `'constructor'` is not mistaken for a known one.
  - **Hint 3:** Build the table once. If the table has its own entry for `operation`, return its value. Otherwise return `null`.
- **Starter code:**

  ```js
  function hasHiddenLoop(operation) {
    // TODO: look the operation up; true = visits many items, false = constant, null = unknown
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Sort the Classes by Growth

- **Difficulty:** Beginner
- **Concepts:** the ladder, `sort` with a comparator, not changing the input
- **Problem description:** Write `sortByGrowth(classNames)` that returns a **new** array of the given class labels ordered from slowest-growing to fastest-growing, following the ladder `O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)`. Keep duplicates. Do not change the array you are given. Sorting the labels alphabetically gives the wrong order, so a comparator is needed.
- **Input:** `classNames`, an array of labels from the ladder.
- **Output:** A new array with the same labels in ladder order.
- **Constraints:** `0 <= classNames.length <= 100`.
- **Example:**

  ```text
  Input:  sortByGrowth(['O(n^2)', 'O(1)', 'O(n log n)'])
  Output: ['O(1)', 'O(n log n)', 'O(n^2)']
  Input:  sortByGrowth(['O(n)', 'O(1)', 'O(n)'])
  Output: ['O(1)', 'O(n)', 'O(n)']
  Input:  sortByGrowth([])
  Output: []
  ```

- **Explanation:** In the first example the ladder positions are 4, 0 and 3, which sort to 0, 3, 4. Alphabetically `'O(2^n)'` would come before `'O(log n)'`, which is wrong.
- **Hints:**
  - **Hint 1:** What number could you attach to each label to make the order obvious?
  - **Hint 2:** Use each label's ladder position. `sort` takes a comparator that returns a negative number when the first item belongs first. `sort` changes its array, so copy it first with `slice()`.
  - **Hint 3:** Copy the array. Sort the copy with a comparator that subtracts the position of the second label from the position of the first. Return the copy.
- **Starter code:**

  ```js
  function sortByGrowth(classNames) {
    // TODO: return a sorted copy using each label's ladder position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Drop the Constants

- **Difficulty:** Beginner
- **Concepts:** dropping constants, lower-order terms, dominant term
- **Problem description:** A step count that is a polynomial in `n` can be stored as a list of coefficients: `coefficients[i]` is the number that multiplies `n` raised to the power `i`. So `[100, 5, 3]` means `100 + 5n + 3n²`. Write `polynomialClass(coefficients)` that returns the Big O class: the highest power with a **non-zero** coefficient decides it, and the size of the coefficient never matters. The class for power 0 is `'O(1)'`, for power 1 `'O(n)'`, and for any higher power `p` it is `'O(n^p)'`. If every coefficient is zero (or the list is empty), return `'O(1)'`.
- **Input:** `coefficients`, an array of numbers (zero, negative or positive).
- **Output:** A class label string.
- **Constraints:** `0 <= coefficients.length <= 20`.
- **Example:**

  ```text
  Input:  polynomialClass([100, 5, 3])
  Output: 'O(n^2)'
  Input:  polynomialClass([7])
  Output: 'O(1)'
  Input:  polynomialClass([0, 4, 0])
  Output: 'O(n)'
  Input:  polynomialClass([])
  Output: 'O(1)'
  ```

- **Explanation:** In `100 + 5n + 3n²` the `n²` term dominates and its coefficient 3 is dropped. In `[0, 4, 0]` the last coefficient is 0, so the term `0n²` vanishes and `4n` is the highest real term.
- **Hints:**
  - **Hint 1:** Which end of the list holds the highest powers?
  - **Hint 2:** Walk from the end toward the start and stop at the first coefficient that is not zero. Its index is the power.
  - **Hint 3:** `power = 0`. For `index` from the last position down to 0: if `coefficients[index]` is not 0, set `power = index` and stop. Then build the label from the power: 0 gives `O(1)`, 1 gives `O(n)`, otherwise `O(n^` followed by the power and `)`.
- **Starter code:**

  ```js
  function polynomialClass(coefficients) {
    // TODO: find the highest power with a non-zero coefficient and name its class
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Classify From a Doubling Test

- **Difficulty:** Beginner
- **Concepts:** doubling test, ratio bands, `if` chain
- **Problem description:** You counted the steps of a function at size `n` and again at size `2n`. Write `classFromDoubling(stepsAtN, stepsAtTwoN)` that uses the **doubling bands** from the top of this file to name the growth class. Let `r = stepsAtTwoN / stepsAtN`. Return `'O(1)'` if `r` is exactly 1, `'O(log n)'` if `r < 1.5`, `'O(n)'` if `r < 2.1`, `'O(n log n)'` if `r < 3`, `'O(n^2)'` if `r < 6`, and `'O(n^3)'` otherwise. Test the bands from the smallest `r` upward.
- **Input:** `stepsAtN` and `stepsAtTwoN`, the step counts at sizes `n` and `2n`.
- **Output:** One of the six class labels.
- **Constraints:** `stepsAtN > 0`. The counts come from a large `n` (at least 1000), where lower-order terms have faded.
- **Example:**

  ```text
  Input:  classFromDoubling(7, 7)
  Output: 'O(1)'
  Input:  classFromDoubling(9, 10)
  Output: 'O(log n)'
  Input:  classFromDoubling(2005, 4005)
  Output: 'O(n)'
  Input:  classFromDoubling(10240, 22528)
  Output: 'O(n log n)'
  Input:  classFromDoubling(499500, 1999000)
  Output: 'O(n^2)'
  ```

- **Explanation:** `7 → 7` did not change, so constant. `9 → 10` is a ratio near 1.11, one more step per doubling, which is logarithmic. `2005 → 4005` is a ratio of 1.9975, the linear shape (the `+5` barely matters). `10240 → 22528` is 2.2, a little over 2. `499500 → 1999000` is 4.002, the quadratic shape.
- **Hints:**
  - **Hint 1:** First compute the ratio of the two counts.
  - **Hint 2:** The bands are ordered, so test them in order and return at the first match.
  - **Hint 3:** `ratio = stepsAtTwoN / stepsAtN`. If `ratio === 1` return constant. Otherwise return the first label whose upper limit the ratio is below (1.5, 2.1, 3, 6). If none matches, return cubic.
- **Starter code:**

  ```js
  function classFromDoubling(stepsAtN, stepsAtTwoN) {
    // TODO: compute the ratio and return the class for its band
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Exact Doubling Test

- **Difficulty:** Beginner
- **Concepts:** debugging, lower-order terms, comparing with a range instead of `===`
- **Problem description:** A classmate wrote `isLinearByDoubling(stepsAtN, stepsAtTwoN)` to decide whether a function is linear. It returns `true` only when the second count is **exactly** double the first. That works for a pure `n`, but a function that costs `2n + 5` steps is also linear, and its counts never double exactly. Fix the function so it returns `true` when the ratio `stepsAtTwoN / stepsAtN` is **at least 1.5 and below 2.1**, and `false` otherwise.
- **Input:** `stepsAtN` and `stepsAtTwoN`, two step counts at sizes `n` and `2n` (large `n`).
- **Output:** A boolean.
- **Constraints:** `stepsAtN > 0`.
- **Example:**

  ```text
  Input:  isLinearByDoubling(2005, 4005)
  Output: true
  Input:  isLinearByDoubling(1000, 2000)
  Output: true
  Input:  isLinearByDoubling(9000, 20000)
  Output: false
  Input:  isLinearByDoubling(1000, 1400)
  Output: false
  ```

- **Explanation:** `2005 → 4005` has ratio 1.9975. The buggy test compares 4005 with 4010 and says `false`, although the code is linear. `9000 → 20000` is 2.22, the `n log n` shape. `1000 → 1400` is 1.4, which is too small to be linear.
- **Hints:**
  - **Hint 1:** Why would the step count of a linear function not double exactly?
  - **Hint 2:** The constant and lower-order terms add a little, so the ratio is close to 2 but not equal to it. Compare the ratio with a range.
  - **Hint 3:** Compute `ratio = stepsAtTwoN / stepsAtN`. Return whether the ratio is at least 1.5 and also below 2.1.
- **Starter code:**

  ```js
  function isLinearByDoubling(stepsAtN, stepsAtTwoN) {
    // TODO: the line below is the bug (it demands an exact doubling). Replace it.
    return stepsAtTwoN === 2 * stepsAtN;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Evaluate a Growth Formula

- **Difficulty:** Beginner
- **Concepts:** growth formulas, `Math.log2`, `**`, factorial loop, `switch`
- **Problem description:** Write `growthValue(className, n)` that returns the value of a class's formula at size `n`: `'O(1)'` gives 1, `'O(log n)'` gives `Math.log2(n)`, `'O(n)'` gives `n`, `'O(n log n)'` gives `n * Math.log2(n)`, `'O(n^2)'` gives `n ** 2`, `'O(n^3)'` gives `n ** 3`, `'O(2^n)'` gives `2 ** n`, and `'O(n!)'` gives `n` factorial (`1 × 2 × ... × n`). For any other label, throw an `Error`.
- **Input:** `className`, a ladder label; `n`, a whole number.
- **Output:** A number.
- **Constraints:** `1 <= n <= 20`, except that `'O(log n)'` and `'O(n log n)'` are only tested with `n` a power of two, where `Math.log2` is exact.
- **Example:**

  ```text
  Input:  growthValue('O(n log n)', 8)
  Output: 24
  Input:  growthValue('O(2^n)', 10)
  Output: 1024
  Input:  growthValue('O(n!)', 5)
  Output: 120
  Input:  growthValue('O(log n)', 1024)
  Output: 10
  ```

- **Explanation:** `8 × log2(8) = 8 × 3 = 24`. `2^10 = 1024`. `5! = 1 × 2 × 3 × 4 × 5 = 120`. `log2(1024) = 10` because 1024 is 2 multiplied by itself 10 times.
- **Hints:**
  - **Hint 1:** Each label is a different formula. Which control structure chooses one of many cases by a value?
  - **Hint 2:** The factorial has no operator. Use a loop that multiplies a running product by 2, 3, and so on up to `n`.
  - **Hint 3:** Use `switch (className)`. Each case returns its formula. The factorial case keeps `product = 1` and multiplies it by each number from 2 to `n`. The default case throws an error.
- **Starter code:**

  ```js
  function growthValue(className, n) {
    // TODO: return the formula's value for the class, or throw for an unknown class
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: A Bigger Stride Is Still Linear

- **Difficulty:** Beginner
- **Concepts:** loop with a step, counting passes, linear growth
- **Problem description:** A loop runs `for (let position = 0; position < n; position += stride)`. It counts as one step each time the body runs. Write `strideSteps(n, stride)` that runs that loop for `n` and again for `2n`, and returns `{ steps, stepsWhenNDoubles }`: the pass counts for the two sizes. Skipping positions makes the loop faster by a constant factor, but doubling `n` still roughly doubles the passes, so the loop is linear and not logarithmic.
- **Input:** `n`, the loop limit; `stride`, how far each pass moves.
- **Output:** An object with `steps` (passes for `n`) and `stepsWhenNDoubles` (passes for `2 * n`).
- **Constraints:** `0 <= n <= 100000` and `1 <= stride <= 1000`.
- **Example:**

  ```text
  Input:  strideSteps(1000, 5)
  Output: { steps: 200, stepsWhenNDoubles: 400 }
  Input:  strideSteps(10, 3)
  Output: { steps: 4, stepsWhenNDoubles: 7 }
  Input:  strideSteps(0, 4)
  Output: { steps: 0, stepsWhenNDoubles: 0 }
  ```

- **Explanation:** With stride 3 and `n = 10` the positions are 0, 3, 6, 9: four passes. With `n = 20` the positions are 0, 3, 6, 9, 12, 15, 18: seven passes. With stride 5 and `n = 1000` there are 200 passes, then 400 for `n = 2000`: exactly doubled.
- **Hints:**
  - **Hint 1:** Count how many values of `position` pass the test `position < limit`.
  - **Hint 2:** The same loop is needed twice with different limits, so write the counting loop once as a small helper function.
  - **Hint 3:** Helper: `passes = 0`. For `position` from 0 while `position < limit`, moving by `stride`: add 1 to `passes`. Return it. Call it with `n` and with `2 * n`.
- **Starter code:**

  ```js
  function strideSteps(n, stride) {
    // TODO: count the passes of the strided loop for n and for 2 * n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Run Two Stages in Sequence

- **Difficulty:** Beginner
- **Concepts:** blocks that run one after another, keeping the larger class
- **Problem description:** An algorithm runs stage A and then stage B. When blocks run one after another their costs add, and the slower-growing one fades, so the class of the whole is the **larger** of the two classes. Write `combineSequential(classA, classB)` that returns that larger class. A real example: "sort the array (`O(n log n)`), then scan it once (`O(n)`)" is `O(n log n)` overall.
- **Input:** `classA` and `classB`, two ladder labels.
- **Output:** The ladder label that grows faster. If they are equal, return that label.
- **Constraints:** Both labels are spelled exactly as on the ladder.
- **Example:**

  ```text
  Input:  combineSequential('O(n)', 'O(n^2)')
  Output: 'O(n^2)'
  Input:  combineSequential('O(n log n)', 'O(n)')
  Output: 'O(n log n)'
  Input:  combineSequential('O(1)', 'O(1)')
  Output: 'O(1)'
  ```

- **Explanation:** `n + n²` is dominated by `n²`. `n log n + n` is dominated by `n log n`. Two constants add to another constant.
- **Hints:**
  - **Hint 1:** Which class would you keep from `n² + n`?
  - **Hint 2:** You already know how to compare classes by their ladder position (Problem 4).
  - **Hint 3:** Give every label its ladder position. Return the label whose position is larger. If the positions are equal, return either label.
- **Starter code:**

  ```js
  function combineSequential(classA, classB) {
    // TODO: return whichever class grows faster
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Auxiliary and Total Space

- **Difficulty:** Beginner
- **Concepts:** input space, output space, auxiliary space, total space
- **Problem description:** Memory use is counted in **cells**, one cell per stored value. **Auxiliary space** is the extra working memory an algorithm creates: its working cells plus its recursion stack frames (count each frame as one cell). It does **not** include the input it was given or the output it returns. **Total space** is input plus output plus auxiliary. Write `spaceTotals(inputCells, outputCells, workingCells, stackFrames)` that returns `{ auxiliary, total }`.
- **Input:** Four non-negative whole numbers: the cells in the input, the cells in the returned output, the cells in working variables and temporary structures, and the number of stack frames open at the deepest point.
- **Output:** An object `{ auxiliary, total }` of two numbers.
- **Constraints:** Each number is between 0 and 1,000,000.
- **Example:**

  ```text
  Input:  spaceTotals(100, 100, 3, 0)
  Output: { auxiliary: 3, total: 203 }
  Input:  spaceTotals(100, 1, 2, 101)
  Output: { auxiliary: 103, total: 204 }
  Input:  spaceTotals(50, 0, 1, 0)
  Output: { auxiliary: 1, total: 51 }
  ```

- **Explanation:** In the first call a copy function has a 100-cell input, builds a 100-cell output and uses 3 working cells: only those 3 are auxiliary, while the total is `100 + 100 + 3`. In the second call a recursive sum has 101 open frames, which join its 2 working cells in the auxiliary space. The third call is an in-place reversal that returns nothing.
- **Hints:**
  - **Hint 1:** Which of the four numbers count as "extra" memory?
  - **Hint 2:** Auxiliary is working cells plus stack frames. Total adds the input and the output to that.
  - **Hint 3:** `auxiliary = workingCells + stackFrames`. `total = inputCells + outputCells + auxiliary`. Return both in an object.
- **Starter code:**

  ```js
  function spaceTotals(inputCells, outputCells, workingCells, stackFrames) {
    // TODO: return { auxiliary, total }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Nesting Depth of a Snippet

- **Difficulty:** Beginner
- **Concepts:** snippets described as data, loop nesting, recursion over nested arrays
- **Problem description:** Instead of showing code, a snippet can be described as data: an array of **nodes** that run one after another. A node is either `{ type: 'step' }` (one plain statement) or `{ type: 'loop', body: [...] }` (a loop whose `body` is another array of nodes). The number of loops nested inside one another is the exponent of the class: a loop inside a loop inside a loop over `n` costs `n³`. Write `loopNestingDepth(snippet)` that returns the **largest number of loops nested inside one another**, or 0 if there are no loops. Loops that follow each other do not add to the depth. Use recursion, because a loop's body has the same shape as the whole snippet.
- **Input:** `snippet`, an array of nodes.
- **Output:** A whole number.
- **Constraints:** At most 5 levels of nesting.
- **Example:**

  ```text
  Input:  loopNestingDepth([{ type: 'step' }])
  Output: 0
  Input:  loopNestingDepth([{ type: 'loop', body: [{ type: 'step' }] }])
  Output: 1
  Input:  loopNestingDepth([{ type: 'loop', body: [{ type: 'loop', body: [{ type: 'step' }] }] }])
  Output: 2
  Input:  loopNestingDepth([{ type: 'loop', body: [] }, { type: 'loop', body: [] }])
  Output: 1
  ```

- **Explanation:** A lone step has no loop. One loop has depth 1. A loop whose body holds a loop has depth 2. Two loops side by side are two separate depth-1 loops, so the largest depth is still 1 (their costs add, they do not multiply).
- **Hints:**
  - **Hint 1:** What is the depth of a loop in terms of the depth of its body?
  - **Hint 2:** A loop adds 1 to whatever its body contains. For a list of nodes you want the largest depth among them.
  - **Hint 3:** Keep `deepest = 0`. For each node that is a loop, compute `1` plus the same function applied to its `body`, and keep the larger value. Steps contribute 0. Return `deepest`.
- **Starter code:**

  ```js
  function loopNestingDepth(snippet) {
    // TODO: return the largest number of loops nested inside one another
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Count the Resize Copies

- **Difficulty:** Beginner
- **Concepts:** dynamic array, capacity doubling, amortized cost
- **Problem description:** Use the **dynamic array model** from the top of this file: capacity starts at 1, a push on a full array copies every stored item into a block of double the capacity, and then stores the new item. Write `resizeCopies(pushCount)` that simulates `pushCount` pushes and returns the **total number of items copied** by all the resizes.
- **Input:** `pushCount`, how many pushes are performed.
- **Output:** The total items copied.
- **Constraints:** `0 <= pushCount <= 100000`.
- **Example:**

  ```text
  Input:  resizeCopies(1)
  Output: 0
  Input:  resizeCopies(5)
  Output: 7
  Input:  resizeCopies(9)
  Output: 15
  Input:  resizeCopies(1000)
  Output: 1023
  ```

- **Explanation:** Push 1 fits. Push 2 finds the array full (length 1, capacity 1) and copies 1 item. Push 3 copies 2. Push 5 copies 4. So five pushes copy `1 + 2 + 4 = 7` items. Push 9 copies 8 more, for 15. Notice that the copies never reach twice the number of pushes.
- **Hints:**
  - **Hint 1:** Track two numbers: how many items are stored, and the capacity.
  - **Hint 2:** Before storing a push, check whether `length === capacity`.
  - **Hint 3:** `length = 0, capacity = 1, copies = 0`. For each push: if `length === capacity`, add `length` to `copies` and double `capacity`. Then add 1 to `length`. Return `copies`.
- **Starter code:**

  ```js
  function resizeCopies(pushCount) {
    // TODO: simulate the pushes and count the copied items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Which Plan Wins at Each Size

- **Difficulty:** Beginner
- **Concepts:** constants versus growth, crossing point, small inputs
- **Problem description:** Plan A costs `100 × n` steps and plan B costs `n × n` steps. Plan B has the worse class but a tiny constant. Write `winnersAtSizes(sizes)` that returns an array with one entry per size: `'A'` when plan A is cheaper, `'B'` when plan B is cheaper and `'tie'` when both cost the same. The results show that the "worse" class wins on small inputs.
- **Input:** `sizes`, an array of positive whole numbers.
- **Output:** An array of `'A'`, `'B'` or `'tie'`, in the same order as `sizes`.
- **Constraints:** `0 <= sizes.length <= 100`, each size is between 1 and 100000.
- **Example:**

  ```text
  Input:  winnersAtSizes([10, 100, 1000])
  Output: ['B', 'tie', 'A']
  Input:  winnersAtSizes([99, 101])
  Output: ['B', 'A']
  Input:  winnersAtSizes([])
  Output: []
  ```

- **Explanation:** At 10, plan A costs 1000 and plan B costs 100, so B. At 100 both cost 10000. At 1000, A costs 100000 and B costs 1000000, so A. The crossing point is exactly 100, because `100n = n²` there.
- **Hints:**
  - **Hint 1:** For one size, compute both costs and compare them.
  - **Hint 2:** Build the result list with a loop that adds one answer per size.
  - **Hint 3:** For each `size`: `costA = 100 * size`, `costB = size * size`. If equal add `'tie'`, else if `costA < costB` add `'A'`, else add `'B'`.
- **Starter code:**

  ```js
  function winnersAtSizes(sizes) {
    // TODO: for each size compare 100 * n with n * n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Back-of-the-Envelope Seconds

- **Difficulty:** Beginner
- **Concepts:** estimating running time, step counts, units
- **Problem description:** Programmers estimate whether an algorithm is fast enough by dividing its step count by the steps the computer does per second. Write `secondsNeeded(className, n, stepsPerSecond)` returning the estimated seconds. The step count is the class formula (`1`, `Math.log2(n)`, `n`, `n * Math.log2(n)`, `n ** 2`, `n ** 3` or `2 ** n`), divided by `stepsPerSecond`. You may reuse Problem 13 (without the factorial). The estimate is rough, and nothing is timed.
- **Input:** `className`, one of `'O(1)'`, `'O(log n)'`, `'O(n)'`, `'O(n log n)'`, `'O(n^2)'`, `'O(n^3)'`, `'O(2^n)'`; `n`, the size; `stepsPerSecond`, a positive number.
- **Output:** The estimated seconds, a number.
- **Constraints:** `1 <= n <= 1000000`, except `'O(2^n)'` which is only used with `n <= 60`. `'O(log n)'` and `'O(n log n)'` are only tested with `n` a power of two.
- **Example:**

  ```text
  Input:  secondsNeeded('O(n^2)', 100000, 100000000)
  Output: 100
  Input:  secondsNeeded('O(n log n)', 1024, 1024)
  Output: 10
  Input:  secondsNeeded('O(2^n)', 30, 1073741824)
  Output: 1
  ```

- **Explanation:** `100000²` is 10¹⁰ steps, and at 10⁸ steps per second that is 100 seconds. For `n log n` at 1024 the count is `1024 × 10 = 10240`, and dividing by 1024 gives 10. `2³⁰` is 1,073,741,824 steps: one second at that speed.
- **Hints:**
  - **Hint 1:** First find the number of steps, then convert steps to seconds.
  - **Hint 2:** Seconds are steps divided by steps per second.
  - **Hint 3:** Compute the class formula's value for `n` (a `switch` on the label works), then divide by `stepsPerSecond`.
- **Starter code:**

  ```js
  function secondsNeeded(className, n, stepsPerSecond) {
    // TODO: evaluate the class formula at n, then divide by stepsPerSecond
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Build a Label From Exponents

- **Difficulty:** Basic
- **Concepts:** string building, class notation, edge cases
- **Problem description:** Many classes have the form `n^p × (log n)^q`. Write `labelFromExponents(powerOfN, powerOfLog)` returning the label. The `n` part is omitted when `p` is 0, written `n` when `p` is 1 and `n^p` when `p` is 2 or more. The `log` part is omitted when `q` is 0, written `log n` when `q` is 1 and `log^q n` when `q` is 2 or more. Join the remaining parts with one space inside `O( )`. If both are omitted the label is `'O(1)'`.
- **Input:** `powerOfN` and `powerOfLog`, two non-negative whole numbers.
- **Output:** A class label string.
- **Constraints:** `0 <= powerOfN <= 9` and `0 <= powerOfLog <= 3`.
- **Example:**

  ```text
  Input:  labelFromExponents(0, 0)
  Output: 'O(1)'
  Input:  labelFromExponents(1, 1)
  Output: 'O(n log n)'
  Input:  labelFromExponents(2, 1)
  Output: 'O(n^2 log n)'
  Input:  labelFromExponents(0, 2)
  Output: 'O(log^2 n)'
  ```

- **Explanation:** `(1, 1)` has the parts `n` and `log n`, joined to `n log n`. `(2, 1)` has `n^2` and `log n`. `(0, 2)` has no `n` part, only `log^2 n`. `(0, 0)` has no parts at all, so `O(1)`.
- **Hints:**
  - **Hint 1:** Work out each part separately, then put them together.
  - **Hint 2:** Collect the parts that exist in a list. `join(' ')` puts one space between them.
  - **Hint 3:** `parts = []`. When a power is not 0, add the `n` part (`'n'`, or `'n^'` plus the power) and the log part (`'log n'`, or `'log^'` plus the power plus `' n'`). If `parts` is empty use `'1'`. Return `'O('`, the joined parts and `')'`.
- **Starter code:**

  ```js
  function labelFromExponents(powerOfN, powerOfLog) {
    // TODO: build the n part and the log part, then wrap them in O( )
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Find the Dominant Term

- **Difficulty:** Basic
- **Concepts:** dropping constants, dominant term, comparing powers and log powers
- **Problem description:** A step count is a sum of terms, each an object `{ coefficient, power, logPower }`, meaning `coefficient × n^power × (log n)^logPower`. Write `dominantTermClass(terms)` returning the Big O label of the sum. Ignore terms whose coefficient is 0. Among the rest the dominant term has the highest `power`, and on equal powers the higher `logPower`. Coefficients never matter, even negative or huge ones. With no term left, return `'O(1)'`. Build the label as in Problem 21.
- **Input:** `terms`, an array of objects with the three number properties.
- **Output:** A class label string.
- **Constraints:** `0 <= terms.length <= 20`. `power` is between 0 and 9 and `logPower` between 0 and 3.
- **Example:**

  ```text
  Input:  dominantTermClass([{ coefficient: 5, power: 2, logPower: 0 }, { coefficient: 1000, power: 1, logPower: 1 }])
  Output: 'O(n^2)'
  Input:  dominantTermClass([{ coefficient: 3, power: 1, logPower: 1 }, { coefficient: 2, power: 1, logPower: 0 }])
  Output: 'O(n log n)'
  Input:  dominantTermClass([{ coefficient: 0, power: 3, logPower: 0 }, { coefficient: 1, power: 1, logPower: 0 }])
  Output: 'O(n)'
  Input:  dominantTermClass([])
  Output: 'O(1)'
  ```

- **Explanation:** `5n²` beats `1000 n log n` however large the 1000 is, because `n²` eventually outgrows `n log n`. `3 n log n` beats `2n` because of the extra log factor. The `0 × n³` term is removed first, leaving `n`.
- **Hints:**
  - **Hint 1:** Which terms can you throw away before comparing anything?
  - **Hint 2:** Keep a best-so-far pair `(power, logPower)`. A term replaces it when its power is higher, or its power is equal and its log power is higher.
  - **Hint 3:** `bestPower = 0`, `bestLog = 0`. For each term with a non-zero coefficient, compare as described and update. Then turn the pair into a label with the rules of Problem 21.
- **Starter code:**

  ```js
  function dominantTermClass(terms) {
    // TODO: skip zero coefficients, keep the highest (power, logPower), then build the label
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Where the Quadratic Wins

- **Difficulty:** Basic
- **Concepts:** crossing point, constants, lower-order terms
- **Problem description:** Plan Q costs `n × n` steps. Plan L costs `linearCoefficient × n + constant` steps: a linear plan with a big constant factor and some set-up cost. For small `n` the quadratic plan is the cheaper one, but it eventually loses. Write `smallestNWhereQuadraticWins(linearCoefficient, constant)` that returns the smallest whole `n >= 1` at which plan Q costs **strictly more** than plan L.
- **Input:** `linearCoefficient` and `constant`, two non-negative whole numbers.
- **Output:** The smallest `n` (at least 1) with `n * n > linearCoefficient * n + constant`.
- **Constraints:** `0 <= linearCoefficient <= 1000` and `0 <= constant <= 1000000`.
- **Example:**

  ```text
  Input:  smallestNWhereQuadraticWins(3, 10)
  Output: 6
  Input:  smallestNWhereQuadraticWins(100, 0)
  Output: 101
  Input:  smallestNWhereQuadraticWins(10, 24)
  Output: 13
  Input:  smallestNWhereQuadraticWins(0, 0)
  Output: 1
  ```

- **Explanation:** With `(3, 10)`: at `n = 5` both cost 25 (a tie, not strictly more), and at `n = 6` the quadratic plan costs 36 against 28. With `(10, 24)`: `n = 12` gives 144 and 144, a tie, so the answer is 13 (169 against 154).
- **Hints:**
  - **Hint 1:** Try `n = 1`, then `n = 2`, and so on, and look for the first `n` where the quadratic cost is strictly bigger.
  - **Hint 2:** A `while` loop that keeps going as long as the quadratic cost is **not yet** bigger is enough.
  - **Hint 3:** `n = 1`. While `n * n <= linearCoefficient * n + constant`: add 1 to `n`. Return `n`.
- **Starter code:**

  ```js
  function smallestNWhereQuadraticWins(linearCoefficient, constant) {
    // TODO: find the first n where n * n is strictly more than the linear plan
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Biggest Input Within a Budget

- **Difficulty:** Basic
- **Concepts:** feeling the classes, step budgets, search by counting up
- **Problem description:** You are allowed `budget` steps. For a given class, what is the largest input size `n` you can afford? Write `largestInputWithinBudget(className, budget)` that returns the largest whole `n >= 1` whose step count is at most `budget` (the formula of the class: `n`, `n * Math.log2(n)`, `n ** 2`, `n ** 3`, `2 ** n` or `n!`). If even `n = 1` does not fit, return 0. The step counts never decrease as `n` grows, so you can count upward until the next size no longer fits.
- **Input:** `className`, one of `'O(n)'`, `'O(n log n)'`, `'O(n^2)'`, `'O(n^3)'`, `'O(2^n)'`, `'O(n!)'`; `budget`, a whole number of steps.
- **Output:** The largest affordable `n`, or 0.
- **Constraints:** `1 <= budget <= 10000000`.
- **Example:**

  ```text
  Input:  largestInputWithinBudget('O(n^2)', 1000000)
  Output: 1000
  Input:  largestInputWithinBudget('O(2^n)', 1000000)
  Output: 19
  Input:  largestInputWithinBudget('O(n!)', 1000000)
  Output: 9
  Input:  largestInputWithinBudget('O(n log n)', 1000)
  Output: 140
  Input:  largestInputWithinBudget('O(2^n)', 1)
  Output: 0
  ```

- **Explanation:** With a million steps a quadratic algorithm handles 1000 items (`1000² = 1,000,000`) and an exponential one only 19 (`2¹⁹ = 524,288`, while `2²⁰` is over a million). Factorial manages 9 (`9! = 362,880`). For `'O(2^n)'` with a budget of 1, `n = 1` already costs 2, so the answer is 0.
- **Hints:**
  - **Hint 1:** You need one function that gives the step count of a class at a given `n`.
  - **Hint 2:** Start from `n = 0` and keep going while the **next** size still fits in the budget.
  - **Hint 3:** `n = 0`. While `stepsFor(className, n + 1) <= budget`: add 1 to `n`. Return `n`. For the factorial use a small loop that multiplies 2 up to `n`.
- **Starter code:**

  ```js
  function largestInputWithinBudget(className, budget) {
    // TODO: count n upward while the next size still fits within the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Tight, Loose or Wrong

- **Difficulty:** Basic
- **Concepts:** Big O as an upper bound, tight and loose bounds
- **Problem description:** Big O is an **upper bound**. If a function really grows like `n`, then saying "it is `O(n)`" is a **tight** bound, saying "it is `O(n^2)`" is still true but **loose**, and saying "it is `O(1)`" is **wrong**, because the function grows faster than a constant. Write `boundVerdict(trueClass, claimedClass)` that takes the function's real class and the class somebody claims, and returns `'tight'` when they are equal, `'loose'` when the claim grows faster than the true class, and `'wrong'` when the claim grows slower.
- **Input:** `trueClass` and `claimedClass`, two ladder labels.
- **Output:** `'tight'`, `'loose'` or `'wrong'`.
- **Constraints:** Both labels are spelled exactly as on the ladder `O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)`.
- **Example:**

  ```text
  Input:  boundVerdict('O(n)', 'O(n)')
  Output: 'tight'
  Input:  boundVerdict('O(n)', 'O(n^2)')
  Output: 'loose'
  Input:  boundVerdict('O(n^2)', 'O(n)')
  Output: 'wrong'
  Input:  boundVerdict('O(1)', 'O(n!)')
  Output: 'loose'
  ```

- **Explanation:** A linear function never outgrows `n²`, so that claim is true but loose. A quadratic function does outgrow `n`, so `O(n)` is wrong for it. Even `O(n!)` is a true (though useless) upper bound for a constant-time function.
- **Hints:**
  - **Hint 1:** Compare where the two classes sit on the ladder.
  - **Hint 2:** The same place means tight. A claim higher up than the truth is a looser upper bound. A claim lower down cannot bound the function.
  - **Hint 3:** Look up the ladder position of each class. If equal return `'tight'`. If the claimed position is larger return `'loose'`. Otherwise return `'wrong'`.
- **Starter code:**

  ```js
  function boundVerdict(trueClass, claimedClass) {
    // TODO: compare the ladder positions and name the verdict
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Classify a Step Function

- **Difficulty:** Basic
- **Concepts:** step functions, passing a function, doubling test
- **Problem description:** A **step function** takes `n` and returns how many steps some algorithm needs for that `n`. Write `classifyStepFunction(stepFunction)` that calls it at `n = 1024` and again at `n = 2048`, then names the class with the doubling bands from the top of this file (the same rule as Problem 11, and you may reuse it). This is how you would classify an instrumented function whose formula you cannot see.
- **Input:** `stepFunction`, a function from `n` to a positive number of steps.
- **Output:** One of `'O(1)'`, `'O(log n)'`, `'O(n)'`, `'O(n log n)'`, `'O(n^2)'` or `'O(n^3)'`.
- **Constraints:** The function returns a positive number at both sizes.
- **Example:**

  ```text
  Input:  classifyStepFunction((n) => 5)
  Output: 'O(1)'
  Input:  classifyStepFunction((n) => 3 * n + 7)
  Output: 'O(n)'
  Input:  classifyStepFunction((n) => n * Math.floor(Math.log2(n)))
  Output: 'O(n log n)'
  Input:  classifyStepFunction((n) => n * n)
  Output: 'O(n^2)'
  ```

- **Explanation:** For `3n + 7` the counts are 3079 and 6151, a ratio of 1.9977, so linear. For `n × floor(log2 n)` they are 10240 and 22528, a ratio of 2.2, so `n log n`. For `n * n` the ratio is exactly 4.
- **Hints:**
  - **Hint 1:** A function can be called like any other: `stepFunction(1024)`.
  - **Hint 2:** Call it twice, divide, and use the same bands as Problem 11.
  - **Hint 3:** `ratio = stepFunction(2048) / stepFunction(1024)`. Return `'O(1)'` if the ratio is exactly 1, then the first label whose upper limit the ratio is under (1.5, 2.1, 3, 6), and `'O(n^3)'` otherwise.
- **Starter code:**

  ```js
  function classifyStepFunction(stepFunction) {
    // TODO: call stepFunction at 1024 and at 2048, then name the class from the ratio
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Spot the Logarithm

- **Difficulty:** Basic
- **Concepts:** logarithmic growth, constant growth per doubling
- **Problem description:** For logarithmic growth the step count does not double when `n` doubles. Instead it goes **up by a fixed amount** with every doubling. You measure a function at the sizes `n = 1, 2, 4, 8, ...` (each size double the one before) and get a list `stepCounts`, where `stepCounts[i]` is the count at `n = 2^i`. Write `stepsAddedPerDoubling(stepCounts)` that returns that fixed amount if every entry is the previous entry plus the same number, and `null` otherwise. An amount of 0 means the work never changed (constant). The list is also `null` when it has fewer than two entries.
- **Input:** `stepCounts`, an array of non-decreasing numbers.
- **Output:** The fixed amount added per doubling, or `null`.
- **Constraints:** `0 <= stepCounts.length <= 30`.
- **Example:**

  ```text
  Input:  stepsAddedPerDoubling([0, 1, 2, 3, 4])
  Output: 1
  Input:  stepsAddedPerDoubling([3, 5, 7, 9])
  Output: 2
  Input:  stepsAddedPerDoubling([5, 5, 5])
  Output: 0
  Input:  stepsAddedPerDoubling([1, 2, 4, 8])
  Output: null
  ```

- **Explanation:** `[0, 1, 2, 3, 4]` is the halving count of Example 1 in the lesson: `log2(n)`. `[3, 5, 7, 9]` adds 2 each time, so it is `2 log n + 3`, still logarithmic. `[5, 5, 5]` adds nothing: constant. `[1, 2, 4, 8]` adds 1, then 2, then 4, so the increase itself grows: that is linear, not logarithmic.
- **Hints:**
  - **Hint 1:** Look at the difference between neighbouring entries.
  - **Hint 2:** The first difference is the candidate. Every later difference must equal it.
  - **Hint 3:** If the list has fewer than 2 entries, return `null`. Let `step = stepCounts[1] - stepCounts[0]`. For each later position, if the difference from the previous entry is not `step`, return `null`. Return `step`.
- **Starter code:**

  ```js
  function stepsAddedPerDoubling(stepCounts) {
    // TODO: return the common difference of neighbouring entries, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Count the Brute-Force Candidates

- **Difficulty:** Basic
- **Concepts:** pairs, triples, subsets, orderings, brute force
- **Problem description:** A brute-force solution checks every candidate. How many are there? Write `candidateCount(kind, n)` for `n` items: `'pairs'` is the ways to choose 2 items, `n × (n - 1) / 2`; `'triples'` the ways to choose 3, `n × (n - 1) × (n - 2) / 6`; `'subsets'` is `2^n` (the empty subset included); `'orderings'` is `n!`. These grow like `n²`, `n³`, `2ⁿ` and `n!`. Any other `kind` throws an `Error`. Return exactly 0 (not `-0`) when there are too few items for a pair or a triple.
- **Input:** `kind`, one of the four words; `n`, the number of items.
- **Output:** The number of candidates.
- **Constraints:** `0 <= n <= 15`.
- **Example:**

  ```text
  Input:  candidateCount('pairs', 5)
  Output: 10
  Input:  candidateCount('triples', 5)
  Output: 10
  Input:  candidateCount('subsets', 10)
  Output: 1024
  Input:  candidateCount('orderings', 5)
  Output: 120
  Input:  candidateCount('pairs', 1)
  Output: 0
  ```

- **Explanation:** Five people form `5 × 4 / 2 = 10` pairs and `5 × 4 × 3 / 6 = 10` trios. Ten switches have `2^10 = 1024` settings. Five people can queue in `5! = 120` orders. One person cannot form a pair. With zero items there is one subset (the empty one) and one ordering (the empty line).
- **Hints:**
  - **Hint 1:** Each kind has its own formula. Choose by the word.
  - **Hint 2:** A pair or triple formula with tiny `n` can give `-0`, which `assert.equal` treats as different from 0. Return 0 early for `n < 2` (pairs) and `n < 3` (triples).
  - **Hint 3:** Use `switch (kind)`. Pairs and triples: guard small `n`, then apply the formula. Subsets: `2 ** n`. Orderings: multiply a running product by 2, 3, ..., `n`. Default: throw.
- **Starter code:**

  ```js
  function candidateCount(kind, n) {
    // TODO: return the number of pairs, triples, subsets or orderings of n items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Levels Times Work

- **Difficulty:** Basic
- **Concepts:** `O(n log n)`, halving levels, work per level
- **Problem description:** Merge sort splits a list of `n` items in half again and again until the pieces have one item, then merges them back. Counting only the splitting levels: from size `n`, a split makes pieces of size `Math.ceil(size / 2)`, and the splitting stops when the piece size is 1. Every level touches all `n` items once. Write `mergeLevelsWork(n)` that returns `{ levels, workPerLevel, totalWork }`: the number of splitting levels, the items touched per level (`n`), and their product. This product is where the `n log n` class comes from.
- **Input:** `n`, the number of items.
- **Output:** An object with `levels`, `workPerLevel` and `totalWork`.
- **Constraints:** `1 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  mergeLevelsWork(8)
  Output: { levels: 3, workPerLevel: 8, totalWork: 24 }
  Input:  mergeLevelsWork(5)
  Output: { levels: 3, workPerLevel: 5, totalWork: 15 }
  Input:  mergeLevelsWork(1)
  Output: { levels: 0, workPerLevel: 1, totalWork: 0 }
  Input:  mergeLevelsWork(1000)
  Output: { levels: 10, workPerLevel: 1000, totalWork: 10000 }
  ```

- **Explanation:** For 8 items the piece sizes go 8, 4, 2, 1: three splits. For 5 items they go 5, 3, 2, 1 (rounding up): three splits. A single item needs no splitting. For 1000 items there are 10 levels of 1000 items each.
- **Hints:**
  - **Hint 1:** Count how many times you can halve the piece size (rounding up) before it reaches 1.
  - **Hint 2:** Use a loop with a variable for the current piece size and a counter for the levels.
  - **Hint 3:** `size = n`, `levels = 0`. While `size > 1`: `size = Math.ceil(size / 2)` and add 1 to `levels`. Return the three values, where `totalWork` is `levels * n`.
- **Starter code:**

  ```js
  function mergeLevelsWork(n) {
    // TODO: count the halving levels, then multiply by n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Scan Before You Add

- **Difficulty:** Basic
- **Concepts:** hidden scan in a loop, counting comparisons, worst case
- **Problem description:** To list the distinct items of `items` in order of first appearance, a student checks each new item against the list built so far, scanning it from the start. Write `uniqueByScanning(items)` doing this **with your own scanning loop** (no `includes` or `indexOf`), and count every comparison between the new item and an item of the list so far. A scan stops at the first match, and an item with no match is added. Return `{ unique, comparisons }`. The same cost hides inside `includes`.
- **Input:** `items`, an array of numbers.
- **Output:** An object with the array `unique` and the number `comparisons`.
- **Constraints:** `0 <= items.length <= 2000`.
- **Example:**

  ```text
  Input:  uniqueByScanning([1, 2, 3, 4])
  Output: { unique: [1, 2, 3, 4], comparisons: 6 }
  Input:  uniqueByScanning([1, 2, 1])
  Output: { unique: [1, 2], comparisons: 2 }
  Input:  uniqueByScanning([5, 5, 5, 5])
  Output: { unique: [5], comparisons: 3 }
  Input:  uniqueByScanning([])
  Output: { unique: [], comparisons: 0 }
  ```

- **Explanation:** For all-different items the scans cost `0 + 1 + 2 + 3 = 6`. For `[1, 2, 1]`, the item 2 is compared with 1 (one comparison) and the second 1 is found at once (one). For `[5, 5, 5, 5]` each repeat is found at the first position. For `n` different items the comparisons reach `n × (n - 1) / 2`, so the worst case is `O(n²)`.
- **Hints:**
  - **Hint 1:** For each new item, how many items of `unique` must you look at before you know?
  - **Hint 2:** Use an inner loop over `unique` with a `found` flag. Count one comparison per look, and stop at a match.
  - **Hint 3:** For each item: `found = false`. Loop over positions of `unique`: add 1 to `comparisons`; if the item matches, set `found = true` and stop. After the loop, if not `found`, add the item to `unique`.
- **Starter code:**

  ```js
  function uniqueByScanning(items) {
    // TODO: scan the unique list for each item, counting comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Do They Grow Alike

- **Difficulty:** Intermediate
- **Concepts:** same class, ratio that levels off, dropping constants numerically
- **Problem description:** Two step functions are in the **same class** when one is a constant multiple of the other for large `n`, so the ratio `first(n) / second(n)` levels off. If the ratio keeps changing, one of them outgrows the other. Write `sameGrowthClass(firstFunction, secondFunction)` that computes the ratio at `n = 1000` and at `n = 1000000`, and returns `true` when the second ratio is between 0.9 and 1.1 times the first ratio (inclusive), and `false` otherwise.
- **Input:** `firstFunction` and `secondFunction`, two functions from `n` to a positive number.
- **Output:** A boolean.
- **Constraints:** Both functions return positive numbers at both sizes.
- **Example:**

  ```text
  Input:  sameGrowthClass((n) => 3 * n + 7, (n) => n)
  Output: true
  Input:  sameGrowthClass((n) => n * n + 5 * n + 100, (n) => n * n)
  Output: true
  Input:  sameGrowthClass((n) => n * n, (n) => 10 * n)
  Output: false
  Input:  sameGrowthClass((n) => n * Math.log2(n), (n) => n)
  Output: false
  ```

- **Explanation:** For `3n + 7` against `n` the ratio is 3.007 at 1000 and 3.000007 at a million: essentially unchanged, so the same class. For `n²` against `10n` the ratio goes from 100 to 100,000, so `n²` outgrows `10n`. For `n log n` against `n` the ratio is the logarithm itself (about 10, then about 20), which keeps growing, so they are different classes.
- **Hints:**
  - **Hint 1:** What happens to `first(n) / second(n)` if the two functions are the same class?
  - **Hint 2:** Compute the ratio at two sizes. Then ask how much the ratio changed between them.
  - **Hint 3:** `small = first(1000) / second(1000)`, `large = first(1000000) / second(1000000)`, `change = large / small`. Return whether `change` is at least 0.9 and at most 1.1.
- **Starter code:**

  ```js
  function sameGrowthClass(firstFunction, secondFunction) {
    // TODO: compare the ratio of the two functions at n = 1000 and n = 1000000
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Overtake and Stay Ahead

- **Difficulty:** Intermediate
- **Concepts:** crossing points, a cost that overtakes then stays ahead, scanning backwards
- **Problem description:** A fast-growing cost may overtake a slow-growing one early, fall behind again, and only win for good later. Write `overtakeSize(fastGrower, slowGrower, limit)` that returns the smallest `n` (from 1 to `limit`) such that `fastGrower(m) > slowGrower(m)` for **every** `m` from `n` up to `limit`. If `fastGrower(limit)` is not above `slowGrower(limit)`, return `-1`.
- **Input:** `fastGrower` and `slowGrower`, two functions from `n` to a number; `limit`, the largest size to check.
- **Output:** The smallest `n` that stays ahead through `limit`, or `-1`.
- **Constraints:** `1 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  overtakeSize((n) => 2 ** n, (n) => n ** 3, 30)
  Output: 10
  Input:  overtakeSize((n) => n * n, (n) => 50 * n, 100)
  Output: 51
  Input:  overtakeSize((n) => n, (n) => n * n, 10)
  Output: -1
  Input:  overtakeSize((n) => n * n, (n) => n, 5)
  Output: 2
  ```

- **Explanation:** `2ⁿ` is ahead of `n³` at `n = 1` (2 against 1), behind from 2 through 9 (at 9: 512 against 729), and ahead for good from 10 (1024 against 1000). The answer is 10, not 1. `n²` beats `50n` once `n > 50`, so 51. A linear cost never beats `n²` by `n = 10`, so `-1`. For `n²` against `n`, they tie at 1 (1 and 1), so the streak of "strictly ahead" starts at 2.
- **Hints:**
  - **Hint 1:** The answer is the start of the final unbroken stretch of "ahead" sizes that reaches `limit`. How can you find where a stretch begins?
  - **Hint 2:** Check the last size first. Then walk **downward** while the size just below is still ahead.
  - **Hint 3:** If the fast cost is not ahead at `limit`, return `-1`. Otherwise `n = limit`. While `n > 1` and `fastGrower(n - 1) > slowGrower(n - 1)`: subtract 1 from `n`. Return `n`.
- **Starter code:**

  ```js
  function overtakeSize(fastGrower, slowGrower, limit) {
    // TODO: find where the final stretch of "ahead" sizes begins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Spread in a Loop

- **Difficulty:** Intermediate
- **Concepts:** hidden copying, quadratic total work, `push` versus rebuilding
- **Problem description:** A common habit is to grow an array with `result = [...result, item]`. The spread copies every item already in `result` into a brand-new array each time. Write `buildWithSpread(items)` that builds a copy of `items` this way, one item at a time, and counts how many items the spreads copy in total. When `result` holds `k` items, the next spread copies `k` of them. Return `{ result, copiedItems }`.
- **Input:** `items`, an array of numbers.
- **Output:** An object with the built array `result` and the number `copiedItems`.
- **Constraints:** `0 <= items.length <= 2000`.
- **Example:**

  ```text
  Input:  buildWithSpread([10, 20, 30, 40])
  Output: { result: [10, 20, 30, 40], copiedItems: 6 }
  Input:  buildWithSpread([7])
  Output: { result: [7], copiedItems: 0 }
  Input:  buildWithSpread([])
  Output: { result: [], copiedItems: 0 }
  ```

- **Explanation:** For four items the spreads copy 0, 1, 2 and 3 items: 6 in total. For `n` items it is `0 + 1 + ... + (n - 1) = n(n - 1)/2`, which is `O(n²)`, although the code has a single loop. The statement `[...result, item]` hides the loop that copies.
- **Hints:**
  - **Hint 1:** How many items does the spread copy on the pass where `result` already has `k` items?
  - **Hint 2:** Add `result.length` to the counter just before you rebuild `result`.
  - **Hint 3:** `result = []`, `copiedItems = 0`. For each item: add `result.length` to `copiedItems`, then set `result` to a new array made of the spread of the old `result` followed by the item. Return both.
- **Starter code:**

  ```js
  function buildWithSpread(items) {
    // TODO: rebuild result with a spread for every item, counting the copied items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Drain a Queue With shift

- **Difficulty:** Intermediate
- **Concepts:** cost of removing from the front, item moves, quadratic total
- **Problem description:** To remove the first item of an array, the textbook model slides every later item one place to the left, which moves `length - 1` items. (Real engines can optimise some cases, so analysis still plans for `O(n)`.) Write `drainByShifting(items)` that empties a copy of `items` by repeatedly removing the **front** item with your own sliding loop (do not call `shift`), counting each single move of an item one place left. Return the total number of moves.
- **Input:** `items`, an array of any values.
- **Output:** The total number of moves.
- **Constraints:** `0 <= items.length <= 2000`. Do not change the array you are given.
- **Example:**

  ```text
  Input:  drainByShifting([1, 2, 3, 4])
  Output: 6
  Input:  drainByShifting(['x'])
  Output: 0
  Input:  drainByShifting([])
  Output: 0
  ```

- **Explanation:** Removing the front of four items moves 3 items. Then 2 items remain to slide, then 1, then 0: `3 + 2 + 1 + 0 = 6`. For `n` items the total is `n(n - 1)/2`, so draining a queue this way is `O(n²)`.
- **Hints:**
  - **Hint 1:** What must happen to the second item when the first is removed?
  - **Hint 2:** Work on a copy. While it is not empty, slide each item from position 1 to the end one place left, counting each slide, then drop the now-duplicated last slot with `pop()`.
  - **Hint 3:** `queue = items.slice()`, `moves = 0`. While `queue.length > 0`: for `position` from 1 to `queue.length - 1`: `queue[position - 1] = queue[position]` and add 1 to `moves`. Then `queue.pop()`. Return `moves`.
- **Starter code:**

  ```js
  function drainByShifting(items) {
    // TODO: remove the front item repeatedly by sliding the others left, counting moves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Spend Memory to Save Time

- **Difficulty:** Intermediate
- **Concepts:** time-space trade-off, `Set`, comparing step counts
- **Problem description:** Two methods check whether `items` has a duplicate, and both stop at the first one found. **Nested check:** for each position compare the item with every later item, one comparison each. **Set check:** keep a `Set` of seen items. For each item count one step for asking `has`; if present stop, otherwise count one more step for `add`. Write `duplicateWorkCompared(items)` running both and returning `{ nestedComparisons, setSteps }`.
- **Input:** `items`, an array of numbers.
- **Output:** An object with the two counts.
- **Constraints:** `0 <= items.length <= 2000`.
- **Example:**

  ```text
  Input:  duplicateWorkCompared([1, 2, 3, 4])
  Output: { nestedComparisons: 6, setSteps: 8 }
  Input:  duplicateWorkCompared([1, 2, 3, 1])
  Output: { nestedComparisons: 3, setSteps: 7 }
  Input:  duplicateWorkCompared([])
  Output: { nestedComparisons: 0, setSteps: 0 }
  ```

- **Explanation:** With no duplicate, four items need `3 + 2 + 1 = 6` nested comparisons, and the `Set` needs a `has` and an `add` per item: 8 steps. For `[1, 2, 3, 1]` the nested check matches on its third comparison, while the `Set` pays 2 each for 1, 2, 3 and 1 for the repeated 1. Small inputs can favour the nested check. Large ones favour the `Set`, at the price of `O(n)` extra memory.
- **Hints:**
  - **Hint 1:** Write the two methods separately, each with its own counter.
  - **Hint 2:** Stop a method as soon as it finds a duplicate: a `return` inside the loops, or a flag.
  - **Hint 3:** Nested: for each `first` and each later `second`, add 1 and stop if the items are equal. Set: per item add 1 for `has`; if present stop; otherwise add the item and add 1 more.
- **Starter code:**

  ```js
  function duplicateWorkCompared(items) {
    // TODO: count the nested comparisons and the Set steps until a duplicate is found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Calls Versus Depth

- **Difficulty:** Intermediate
- **Concepts:** exponential time with small stack space, counting calls, recursion depth
- **Problem description:** The naive recursive Fibonacci is `fib(0) = 0`, `fib(1) = 1`, `fib(n) = fib(n - 1) + fib(n - 2)`. It makes a huge number of calls but never has many waiting at once. Write `fibCallsAndDepth(n)` that runs this recursion (the two-call definition, recursively) and returns `{ calls, deepest }`: the **total number of calls**, counting the first, and the **largest number of calls open at the same moment**. The first measures time, the second stack space.
- **Input:** `n`, which Fibonacci number to compute.
- **Output:** An object with `calls` and `deepest`.
- **Constraints:** `0 <= n <= 20`.
- **Example:**

  ```text
  Input:  fibCallsAndDepth(0)
  Output: { calls: 1, deepest: 1 }
  Input:  fibCallsAndDepth(2)
  Output: { calls: 3, deepest: 2 }
  Input:  fibCallsAndDepth(5)
  Output: { calls: 15, deepest: 5 }
  Input:  fibCallsAndDepth(10)
  Output: { calls: 177, deepest: 10 }
  ```

- **Explanation:** `fib(2)` calls `fib(1)` and `fib(0)`: 3 calls, at most 2 open at once. Each time `n` grows by 1 the calls grow by a factor of about 1.6 (exponential time), but the depth grows by only 1 (linear stack space).
- **Hints:**
  - **Hint 1:** Keep counters outside the recursive function: calls so far, and calls open right now.
  - **Hint 2:** On entering a call add 1 to both and update the "deepest" record. On leaving a call subtract 1 from "open now".
  - **Hint 3:** Create `{ calls: 0, open: 0, deepest: 0 }` and an inner recursive function that updates it. For `k < 2` the value is `k`, otherwise the sum of the two recursive calls. Call it once with `n` and return `calls` and `deepest`.
- **Starter code:**

  ```js
  function fibCallsAndDepth(n) {
    // TODO: run naive recursive Fibonacci while tracking total calls and the deepest open count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Time Class of a Snippet

- **Difficulty:** Intermediate
- **Concepts:** snippets described as data, adding versus multiplying, recursion over a tree
- **Problem description:** A snippet is described as an array of **nodes** that run one after another. The nodes are as in Problem 17, with a `size` added to each loop: `{ type: 'step' }` is one constant-time statement, `{ type: 'loop', size: 'n', body: [...] }` runs its body `n` times, and `size: 'log n'` runs it about `log n` times (a halving counter). Write `timeClassOfSnippet(snippet)` returning the Big O label. Nodes in a sequence add, so the largest wins. A loop multiplies its body's class by its own size. An empty snippet or a plain `step` is `'O(1)'`, and a loop with an empty body still costs its own size. Build labels as in Problem 21 (for example `'O(n^2 log n)'`).
- **Input:** `snippet`, an array of nodes (possibly nested).
- **Output:** A class label string.
- **Constraints:** At most 4 levels of nesting.
- **Example:**

  ```text
  Input:  timeClassOfSnippet([{ type: 'step' }])
  Output: 'O(1)'
  Input:  timeClassOfSnippet([{ type: 'loop', size: 'n', body: [{ type: 'loop', size: 'n', body: [{ type: 'step' }] }] }])
  Output: 'O(n^2)'
  Input:  timeClassOfSnippet([{ type: 'loop', size: 'n', body: [{ type: 'loop', size: 'log n', body: [{ type: 'step' }] }] }])
  Output: 'O(n log n)'
  Input:  timeClassOfSnippet([{ type: 'loop', size: 'n', body: [{ type: 'step' }] }, { type: 'loop', size: 'log n', body: [{ type: 'step' }] }])
  Output: 'O(n)'
  ```

- **Explanation:** A loop of `n` inside a loop of `n` gives `n²`. A halving loop inside a loop of `n` gives `n log n`. Two loops in a row (`n` and `log n`) add, and the larger, `n`, wins.
- **Hints:**
  - **Hint 1:** Describe a class by two numbers: the power of `n` and the power of `log n`. Multiplying adds the powers.
  - **Hint 2:** Write a function that finds the pair for one array of nodes: take each node's own pair and keep the largest (higher `n` power first, then higher `log` power).
  - **Hint 3:** A `step` is `(0, 0)`. A loop calls the same function on its `body`, then adds 1 to the `n` power for size `'n'`, or 1 to the `log` power for `'log n'`. Turn the final pair into a label.
- **Starter code:**

  ```js
  function timeClassOfSnippet(snippet) {
    // TODO: work out (power of n, power of log n) for the snippet, then build the label
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Space From an Allocation List

- **Difficulty:** Intermediate
- **Concepts:** auxiliary space, total space, input and output, data description
- **Problem description:** A function's memory use is described as a list of **allocations** `{ role, cells }`: `role` is `'input'`, `'output'` or `'working'`, and `cells` is `'1'`, `'log n'`, `'n'` or `'n^2'`. Recursion frames count as working allocations (`n` open frames is `{ role: 'working', cells: 'n' }`). Write `spaceReportFromAllocations(allocations)` returning `{ auxiliary, total }` as labels. The auxiliary class is the largest among the `'working'` allocations. The total is the largest among **all** of them. With nothing listed both are `'O(1)'`. The labels are `'O(1)'`, `'O(log n)'`, `'O(n)'` and `'O(n^2)'`.
- **Input:** `allocations`, an array of objects with `role` and `cells`.
- **Output:** An object with the labels `auxiliary` and `total`.
- **Constraints:** `0 <= allocations.length <= 20`.
- **Example:**

  ```text
  Input:  spaceReportFromAllocations([{ role: 'input', cells: 'n' }, { role: 'working', cells: '1' }])
  Output: { auxiliary: 'O(1)', total: 'O(n)' }
  Input:  spaceReportFromAllocations([{ role: 'input', cells: 'n' }, { role: 'working', cells: 'n' }, { role: 'output', cells: 'n' }])
  Output: { auxiliary: 'O(n)', total: 'O(n)' }
  Input:  spaceReportFromAllocations([{ role: 'output', cells: 'n^2' }])
  Output: { auxiliary: 'O(1)', total: 'O(n^2)' }
  Input:  spaceReportFromAllocations([])
  Output: { auxiliary: 'O(1)', total: 'O(1)' }
  ```

- **Explanation:** A pass over an input with a few counters has `O(1)` auxiliary space, though the total includes the input. A function returning an `n × n` grid has a large output and no working memory beyond it.
- **Hints:**
  - **Hint 1:** Two answers are needed: the largest over the working allocations, and the largest over all of them.
  - **Hint 2:** Give the four size words an order (`'1'` smallest, `'n^2'` largest) and keep the largest seen.
  - **Hint 3:** Make a table from size word to position 0 to 3, and a list from position to label. Loop once: update `largestAll` for every allocation and `largestWorking` only for role `'working'`.
- **Starter code:**

  ```js
  function spaceReportFromAllocations(allocations) {
    // TODO: find the largest working allocation and the largest allocation overall
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: When Sorting First Pays Off

- **Difficulty:** Intermediate
- **Concepts:** up-front cost versus per-query cost, precomputation, break-even point
- **Problem description:** You must answer many membership questions about the same `n` numbers. **Plan Scan:** every question scans up to `n` numbers, so `q` questions cost `q × n` steps. **Plan SortFirst:** sort once, which costs `n × L` steps where `L` is the number of times `n` can be halved (rounding up) until it reaches 1, then answer each question with a binary search of `L` steps. `q` questions cost `n × L + q × L`. Write `queriesBeforeSortingPays(n)` that returns the smallest number of questions `q` (at least 1) for which Plan SortFirst costs **strictly less** than Plan Scan.
- **Input:** `n`, the number of items.
- **Output:** The smallest `q` where the sort-first total is strictly lower.
- **Constraints:** `2 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  queriesBeforeSortingPays(2)
  Output: 3
  Input:  queriesBeforeSortingPays(8)
  Output: 5
  Input:  queriesBeforeSortingPays(1024)
  Output: 11
  Input:  queriesBeforeSortingPays(1000000)
  Output: 21
  ```

- **Explanation:** For `n = 8`, `L = 3`. At `q = 4` the plans cost 32 (scan) against `24 + 12 = 36`. At `q = 5` they cost 40 against `24 + 15 = 39`, so sorting first wins. For a million items sorting pays off after only 21 questions, because the up-front cost of 20 million is spread over the questions.
- **Hints:**
  - **Hint 1:** Work out `L` first by counting halvings (rounding up).
  - **Hint 2:** Try `q = 1, 2, 3, ...` and compare the two totals each time.
  - **Hint 3:** `L` = number of times `size = Math.ceil(size / 2)` is needed to reach 1. Then `q = 1`. While `n * L + q * L >= q * n`: add 1 to `q`. Return `q`.
- **Starter code:**

  ```js
  function queriesBeforeSortingPays(n) {
    // TODO: find L, then the smallest q where n * L + q * L < q * n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Trust the Largest Sizes

- **Difficulty:** Intermediate
- **Concepts:** lower-order terms, small sizes mislead, the doubling bands
- **Problem description:** You measured a function at sizes that double and stored the results as `rows`, each `{ n, steps }`, smallest `n` first. At small `n` a constant term can make a linear function look logarithmic. Write `classifyFromSizeTable(rows)` that classifies twice with the doubling bands from the top of this file: from the **first two rows** (`small`) and from the **last two rows** (`large`). Return `{ small, large, agree }`, where `agree` says whether the labels match. With fewer than two rows, return `null`. Trust the large sizes.
- **Input:** `rows`, an array of `{ n, steps }` objects with `n` doubling from one row to the next.
- **Output:** `{ small, large, agree }`, or `null`.
- **Constraints:** `0 <= rows.length <= 20`. All `steps` are positive.
- **Example:**

  ```text
  Input:  classifyFromSizeTable([{ n: 10, steps: 70 }, { n: 20, steps: 90 }, { n: 40, steps: 130 }, { n: 80, steps: 210 }])
  Output: { small: 'O(log n)', large: 'O(n)', agree: false }
  Input:  classifyFromSizeTable([{ n: 10, steps: 100 }, { n: 20, steps: 400 }, { n: 40, steps: 1600 }, { n: 80, steps: 6400 }])
  Output: { small: 'O(n^2)', large: 'O(n^2)', agree: true }
  Input:  classifyFromSizeTable([{ n: 10, steps: 70 }])
  Output: null
  ```

- **Explanation:** The steps `70, 90, 130, 210` come from `2n + 50`. The first ratio, `90 / 70 = 1.29`, lands in the logarithmic band only because the constant 50 is still large. The last ratio, `210 / 130 = 1.62`, is already linear, and later doublings approach 2. The pure quadratic table agrees with itself.
- **Hints:**
  - **Hint 1:** One pair of rows is classified by the rule of Problem 11.
  - **Hint 2:** Write a small helper that turns two rows into a label, then call it for the first pair and for the last pair.
  - **Hint 3:** Fewer than 2 rows: `null`. `small` uses `rows[0]` and `rows[1]`, `large` the last two rows. Each ratio is the later `steps` over the earlier one. `agree` compares the two labels.
- **Starter code:**

  ```js
  function classifyFromSizeTable(rows) {
    // TODO: classify from the first two rows and from the last two rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Spot Exponential or Factorial

- **Difficulty:** Medium
- **Concepts:** ratios of consecutive counts, exponential versus factorial versus polynomial growth
- **Problem description:** The doubling test fits polynomial growth. For exponential and factorial growth, measure at **consecutive** sizes `n = 1, 2, 3, ...` and compare each count with the one before: `counts[i]` is the count at `n = i + 1`. Exponential growth (such as `3 × 2^n`) has the **same** ratio `counts[i + 1] / counts[i]` every time, above 1. Factorial-like growth has a ratio that **keeps rising**. Polynomial growth (`n²`, a constant) has a ratio that **falls**. Write `growthFromConsecutiveCounts(counts)` returning `'O(2^n)'`, `'O(n!)'` or `'polynomial'`, or `null` for fewer than three counts. To stay exact, avoid dividing: for neighbours `a, b, c`, equal ratios means `a × c` equals `b × b`, and a rising ratio means `a × c` is bigger than `b × b`.
- **Input:** `counts`, an array of positive whole numbers sampled from one pure formula.
- **Output:** `'O(2^n)'`, `'O(n!)'`, `'polynomial'`, or `null`.
- **Constraints:** `0 <= counts.length <= 20`. The counts stay below 10¹⁵.
- **Example:**

  ```text
  Input:  growthFromConsecutiveCounts([2, 4, 8, 16, 32])
  Output: 'O(2^n)'
  Input:  growthFromConsecutiveCounts([1, 2, 6, 24, 120])
  Output: 'O(n!)'
  Input:  growthFromConsecutiveCounts([1, 4, 9, 16, 25])
  Output: 'polynomial'
  Input:  growthFromConsecutiveCounts([3, 9])
  Output: null
  ```

- **Explanation:** `2, 4, 8, 16, 32` has the ratio 2 every time. `1, 2, 6, 24, 120` has the ratios 2, 3, 4, 5: rising. `1, 4, 9, 16, 25` has 4, 2.25, 1.78, 1.56: falling. Two numbers give one ratio, which shows no trend.
- **Hints:**
  - **Hint 1:** Compare the two ratios of each group of three neighbours.
  - **Hint 2:** Keep two flags, "every group has equal ratios" and "every group has a rising ratio". A group that breaks a rule turns its flag off.
  - **Hint 3:** With fewer than 3 counts return `null`. For each group `a, b, c`: equal means `a * c === b * b`, rising means `a * c > b * b`. After the loop: all equal with the second count above the first gives `'O(2^n)'`, all rising gives `'O(n!)'`, otherwise `'polynomial'`.
- **Starter code:**

  ```js
  function growthFromConsecutiveCounts(counts) {
    // TODO: compare the ratios of neighbouring counts without dividing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: First Failure of a Witness

- **Difficulty:** Medium
- **Concepts:** the definition of Big O, witnesses `c` and `n0`, evidence versus proof
- **Problem description:** `f(n)` is `O(g(n))` when numbers `c` and `n0` exist with `f(n) <= c × g(n)` for every `n >= n0`. A pair `(c, n0)` is a **witness**. You can test a proposed witness on the sizes from `n0` up to a `limit`. Write `firstWitnessFailure(f, g, c, n0, limit)` returning the **smallest** `n` from `n0` to `limit` where `f(n) > c * g(n)`, or `-1` if the inequality held at every size checked. A `-1` is evidence, not a proof: sizes beyond `limit` are not checked.
- **Input:** `f` and `g`, two functions from `n` to a number; `c`, the constant; `n0`, the first size to check; `limit`, the last size to check.
- **Output:** The first failing size, or `-1`.
- **Constraints:** `1 <= n0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  firstWitnessFailure((n) => 3 * n + 10, (n) => n, 4, 1, 100)
  Output: 1
  Input:  firstWitnessFailure((n) => 3 * n + 10, (n) => n, 4, 10, 100000)
  Output: -1
  Input:  firstWitnessFailure((n) => n * n, (n) => n, 1000, 1, 5000)
  Output: 1001
  Input:  firstWitnessFailure((n) => n, (n) => n * n, 1, 1, 100)
  Output: -1
  ```

- **Explanation:** With `n0 = 1` the claim `3n + 10 <= 4n` fails at `n = 1` (13 against 4), which is why a witness needs a good `n0`. From `n0 = 10` it holds throughout. `n²` against `1000 × n` holds up to 1000 and fails at 1001, so no constant makes `n²` fit under `c × n` forever. Finally `n <= n²` always.
- **Hints:**
  - **Hint 1:** Try the sizes in order from `n0`. What do you do when the inequality fails?
  - **Hint 2:** A loop from `n0` to `limit` with an early `return` of the failing size does it.
  - **Hint 3:** For `n` from `n0` to `limit`: if `f(n) > c * g(n)` return `n`. After the loop return `-1`.
- **Starter code:**

  ```js
  function firstWitnessFailure(f, g, c, n0, limit) {
    // TODO: return the first n where f(n) > c * g(n), or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Smallest Witness Constant

- **Difficulty:** Medium
- **Concepts:** finding `c` for the definition, ceiling, how `n0` changes `c`
- **Problem description:** Given `f`, `g` and a starting size `n0`, find the smallest **whole** constant `c >= 1` such that `f(n) <= c × g(n)` for every whole `n` from `n0` to `limit`. For each `n` the constant must be at least `f(n) / g(n)`, rounded **up** to a whole number, and the answer is the largest of these needs. Write `smallestWitnessConstant(f, g, n0, limit)`. Starting the check later can make `c` much smaller, because early sizes are where lower-order terms hurt most.
- **Input:** `f` and `g`, two functions from `n` to a positive number; `n0` and `limit`, the first and last size to check.
- **Output:** The smallest whole `c`, at least 1.
- **Constraints:** `1 <= n0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  smallestWitnessConstant((n) => 3 * n + 10, (n) => n, 10, 1000)
  Output: 4
  Input:  smallestWitnessConstant((n) => n * n + 5 * n + 100, (n) => n * n, 1, 100)
  Output: 106
  Input:  smallestWitnessConstant((n) => n * n + 5 * n + 100, (n) => n * n, 10, 1000)
  Output: 3
  Input:  smallestWitnessConstant((n) => n, (n) => n * n, 1, 100)
  Output: 1
  ```

- **Explanation:** For `3n + 10` over `n` the ratio is `4` at `n = 10`, and falls toward 3 afterwards, so 4 is enough. For `n² + 5n + 100` over `n²` the ratio is 106 at `n = 1` but only 2.5 at `n = 10`, rounding up to 3. The same function needs a very different constant depending on `n0`.
- **Hints:**
  - **Hint 1:** For one size `n`, what is the least whole `c` that makes `f(n) <= c * g(n)` true?
  - **Hint 2:** That least `c` is `f(n) / g(n)` rounded up with `Math.ceil`. The answer is the biggest of these over all sizes.
  - **Hint 3:** `c = 1`. For `n` from `n0` to `limit`: `need = Math.ceil(f(n) / g(n))`. If `need > c`, set `c = need`. Return `c`.
- **Starter code:**

  ```js
  function smallestWitnessConstant(f, g, n0, limit) {
    // TODO: the largest of ceil(f(n) / g(n)) over n0..limit, at least 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Worst Running Average

- **Difficulty:** Medium
- **Concepts:** amortized cost, running average, dynamic array model
- **Problem description:** Use the **dynamic array model** from the top of this file. Push number `k` costs `1 + (items copied)`. After `k` pushes the **running average** is `(total cost of the first k pushes) / k`. Amortized `O(1)` means this average stays below a constant however long the series is. Write `worstRunningAverage(pushCount)` that returns the **largest** running average seen over `k = 1, 2, ..., pushCount`, as an unrounded number.
- **Input:** `pushCount`, the number of pushes.
- **Output:** The largest running average, a number.
- **Constraints:** `1 <= pushCount <= 100000`.
- **Example:**

  ```text
  Input:  worstRunningAverage(1)
  Output: 1
  Input:  worstRunningAverage(5)
  Output: 2.4
  Input:  worstRunningAverage(9)
  Output: 2.6666666666666665
  Input:  worstRunningAverage(1000)
  Output: 2.9941520467836256
  ```

- **Explanation:** The costs of the first pushes are 1, 2, 3, 1, 5, 1, 1, 1, 9. After 5 pushes the total is 12 and the average is 2.4. After 9 pushes the total is 24, giving 2.67. The running average creeps toward 3 but never reaches it, which is exactly the claim "a push costs about 3 on average".
- **Hints:**
  - **Hint 1:** Simulate the pushes one by one as in Problem 18, but this time keep the cost of each push.
  - **Hint 2:** Keep a running total of the costs. After each push divide the total by the number of pushes so far.
  - **Hint 3:** `length = 0`, `capacity = 1`, `total = 0`, `worst = 0`. For each push number `k`: `cost = 1`; if `length === capacity` then add `length` to `cost` and double `capacity`. Add 1 to `length`, add `cost` to `total`, and if `total / k` is bigger than `worst` update `worst`.
- **Starter code:**

  ```js
  function worstRunningAverage(pushCount) {
    // TODO: simulate the pushes and track the largest running average
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Does a Charge of Three Cover Every Resize

- **Difficulty:** Medium
- **Concepts:** amortized analysis, the piggy-bank (credit) argument
- **Problem description:** Here is the piggy-bank way to see amortized cost. Each push is **charged** a fixed number of coins. The bank starts at 0. On every push, first deposit the charge, then pay the push's real cost (1 plus the items copied, per the **dynamic array model** at the top of this file) from the bank. If the bank ever goes **below 0**, the charge was too small. Write `chargeCoversResizes(pushCount, chargePerPush)` returning `true` if the bank stays at 0 or above after every push, and `false` otherwise.
- **Input:** `pushCount`, the number of pushes; `chargePerPush`, the coins charged per push.
- **Output:** A boolean.
- **Constraints:** `0 <= pushCount <= 100000`, and `0 <= chargePerPush <= 10`.
- **Example:**

  ```text
  Input:  chargeCoversResizes(1000, 3)
  Output: true
  Input:  chargeCoversResizes(1000, 2)
  Output: false
  Input:  chargeCoversResizes(4, 2)
  Output: true
  Input:  chargeCoversResizes(5, 2)
  Output: false
  ```

- **Explanation:** With a charge of 2 the bank runs `1, 1, 0, 1` over four pushes, but push 5 must pay 5 (it copies 4 items) while the bank holds 3, so it drops to -2. A charge of 3 always works: 1 coin pays for the push and 2 are saved, and the savings of the pushes since the last resize pay for the next copy.
- **Hints:**
  - **Hint 1:** The balance after a push is the old balance plus the charge minus the real cost.
  - **Hint 2:** The real cost of a push is the same quantity as in Problems 18 and 44.
  - **Hint 3:** `bank = 0`, `length = 0`, `capacity = 1`. For each push: `cost = 1`; if `length === capacity`, add `length` to `cost` and double `capacity`. Add 1 to `length`. Then `bank = bank + chargePerPush - cost`, and if it is below 0 return `false`. After all pushes return `true`.
- **Starter code:**

  ```js
  function chargeCoversResizes(pushCount, chargePerPush) {
    // TODO: simulate the bank balance and return false if it ever goes below 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Flips of a Binary Counter

- **Difficulty:** Medium
- **Concepts:** amortized cost beyond arrays, worst single step versus total, binary counter
- **Problem description:** A binary counter is an array of 32 bits, the **lowest bit first**, all zeros at the start. To add 1, walk from position 0: while the bit is 1, flip it to 0 and move on. Then flip the first 0 you reach to 1. The **cost** of an increment is the number of bits flipped. Write `counterFlips(incrementCount)` that performs that many increments and returns `{ totalFlips, worstIncrement }`: the flips over all increments and the largest cost of any single increment. One increment can flip many bits, yet the total stays under twice the number of increments: the same amortized idea as `push`.
- **Input:** `incrementCount`, how many times to add 1.
- **Output:** An object with `totalFlips` and `worstIncrement`.
- **Constraints:** `0 <= incrementCount <= 100000` (the counter never runs out of bits).
- **Example:**

  ```text
  Input:  counterFlips(4)
  Output: { totalFlips: 7, worstIncrement: 3 }
  Input:  counterFlips(8)
  Output: { totalFlips: 15, worstIncrement: 4 }
  Input:  counterFlips(1000)
  Output: { totalFlips: 1994, worstIncrement: 10 }
  Input:  counterFlips(0)
  Output: { totalFlips: 0, worstIncrement: 0 }
  ```

- **Explanation:** The first four increments take the counter to 1, 2, 3 and 4, and flip 1, 2, 1 and 3 bits (binary 11 becomes 100: two ones turn to zeros and one zero turns to one). Total 7, worst 3. For 1000 increments the worst one flips 10 bits, yet the total is only 1994, close to 2 per increment.
- **Hints:**
  - **Hint 1:** Adding 1 in binary turns the run of 1s at the low end into 0s and the next 0 into a 1.
  - **Hint 2:** Keep an array of 32 zeros. For each increment count its flips in a small loop, with a running total and a running maximum.
  - **Hint 3:** Per increment: `flips = 0`, `position = 0`. While `bits[position]` is 1: set it to 0, add 1 to `flips` and to `position`. Then set `bits[position]` to 1 and add 1 to `flips`. Add `flips` to the total and update the worst.
- **Starter code:**

  ```js
  function counterFlips(incrementCount) {
    // TODO: run the increments on a 32-bit counter and count the flipped bits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Peak Memory of a Copying Recursion

- **Difficulty:** Medium
- **Concepts:** hidden space in recursion, live memory, stack frames plus copies
- **Problem description:** A student sums a list recursively: `sumFrom(list)` returns 0 for an empty list, and otherwise creates `rest = list.slice(1)` (a copy of everything after the first item), calls `sumFrom(rest)`, and adds `list[0]`. The array `rest` stays alive until its call returns. Write `peakLiveCells(items)` that **runs this recursion** and returns the **peak total length of all `rest` arrays alive at the same moment**. The result shows that besides the `O(n)` stack frames, the copies make the live memory `O(n²)`.
- **Input:** `items`, an array of numbers.
- **Output:** The peak total number of live cells held in `rest` arrays.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  peakLiveCells([1, 2, 3, 4])
  Output: 6
  Input:  peakLiveCells([9])
  Output: 0
  Input:  peakLiveCells([])
  Output: 0
  ```

- **Explanation:** For four items the calls hold `rest` arrays of lengths 3, 2, 1 and 0 at the deepest point, all alive together: `3 + 2 + 1 + 0 = 6`. For `n` items this is `n(n - 1)/2`. Passing an index instead of slicing needs no copies at all.
- **Hints:**
  - **Hint 1:** Track a counter of cells alive right now, and a record of the highest value it reaches.
  - **Hint 2:** When a call creates `rest`, add its length to the live counter. When the call returns, subtract it again.
  - **Hint 3:** Create a tracker `{ live: 0, peak: 0 }` and an inner recursive function. In it, return 0 for an empty list. Otherwise make `rest`, add `rest.length` to `live`, update `peak` if `live` is higher, recurse on `rest`, subtract `rest.length` from `live`, and return the sum. Return `peak` at the end.
- **Starter code:**

  ```js
  function peakLiveCells(items) {
    // TODO: run the slicing recursion and track the peak length of rest arrays alive together
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Build a Full Complexity Report

- **Difficulty:** Medium
- **Concepts:** time, auxiliary space and total space together, recursion frames times frame size
- **Problem description:** A function is described as `{ stages, allocations, recursion }`. `stages` lists the time-class labels of the parts that run one after another. `allocations` is an array of `{ role, cells }`: `role` is `'input'`, `'output'` or `'working'`, and `cells` is `'1'`, `'log n'`, `'n'` or `'n^2'`. `recursion` is `null` or `{ depth, frameCells }`: the frames open at the deepest point (`'1'`, `'log n'` or `'n'`) and the cells in each frame (`'1'` or `'n'`). Stack space is `depth × frameCells`. Write `complexityReport(description)` returning `{ time, auxiliarySpace, totalSpace }`. Time is the largest stage (`'O(1)'` if none). Auxiliary space is the largest of the working allocations and the stack space. Total space is the largest of everything, inputs and outputs included. Space labels are `'O(1)'`, `'O(log n)'`, `'O(n)'`, `'O(n log n)'` and `'O(n^2)'`.
- **Input:** `description`, an object as above.
- **Output:** An object with three class labels.
- **Constraints:** At most 10 stages and 10 allocations.
- **Example:**

  ```text
  Input:  complexityReport({ stages: ['O(n)', 'O(n log n)'], allocations: [{ role: 'input', cells: 'n' }, { role: 'working', cells: 'n' }, { role: 'output', cells: 'n' }], recursion: null })
  Output: { time: 'O(n log n)', auxiliarySpace: 'O(n)', totalSpace: 'O(n)' }
  Input:  complexityReport({ stages: ['O(log n)'], allocations: [{ role: 'input', cells: 'n' }], recursion: { depth: 'log n', frameCells: '1' } })
  Output: { time: 'O(log n)', auxiliarySpace: 'O(log n)', totalSpace: 'O(n)' }
  Input:  complexityReport({ stages: [], allocations: [], recursion: null })
  Output: { time: 'O(1)', auxiliarySpace: 'O(1)', totalSpace: 'O(1)' }
  ```

- **Explanation:** The first function copies and sorts, so its time is `O(n log n)` (the larger stage) and its working copy is `O(n)`. The second is a recursive binary search: the stack holds only `O(log n)` frames, so the auxiliary space is `O(log n)`, though the total is `O(n)` because of the input. `n` frames of `n` cells each would give `O(n^2)`.
- **Hints:**
  - **Hint 1:** Describe each size by a pair (power of `n`, power of `log n`): `'1'` is (0, 0), `'log n'` is (0, 1), `'n'` is (1, 0), `'n^2'` is (2, 0). Multiplying sizes adds the pairs.
  - **Hint 2:** Turn a pair into one rank, `power × 2 + logPower`, so that ranks 0 to 4 follow the order of the five space labels. Time uses the ladder positions from Problem 4.
  - **Hint 3:** `workingRank` is the largest rank among working allocations. `stackRank` is the rank of the pair sum of `depth` and `frameCells` (0 for `null`). Auxiliary is the larger of the two. Total is the larger of that and every allocation's rank. Look the labels up in a five-item list.
- **Starter code:**

  ```js
  function complexityReport(description) {
    // TODO: return { time, auxiliarySpace, totalSpace } from the stages, allocations and recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Rank Mystery Functions

- **Difficulty:** Medium
- **Concepts:** classifying functions you cannot read, stable ordering, doubling bands
- **Problem description:** You receive several named step functions, each `{ name, stepFunction }`. Write `rankStepFunctions(namedFunctions)` that returns the **names** ordered from the slowest-growing function to the fastest-growing one. Find each function's class by calling it at 1024 and 2048 and using the doubling bands from the top of this file (as in Problem 26). Functions in the same class keep their original relative order (a stable ordering). Do not change the array you are given.
- **Input:** `namedFunctions`, an array of objects with a string `name` and a function `stepFunction`.
- **Output:** An array of names.
- **Constraints:** `0 <= namedFunctions.length <= 20`. Each step function returns a positive number at 1024 and 2048.
- **Example:**

  ```text
  Input:  rankStepFunctions([{ name: 'scan', stepFunction: (n) => n + 3 }, { name: 'lookup', stepFunction: (n) => 8 }, { name: 'pairs', stepFunction: (n) => n * (n - 1) / 2 }, { name: 'sortish', stepFunction: (n) => n * Math.floor(Math.log2(n)) }])
  Output: ['lookup', 'scan', 'sortish', 'pairs']
  Input:  rankStepFunctions([{ name: 'b', stepFunction: (n) => 2 * n }, { name: 'a', stepFunction: (n) => n }])
  Output: ['b', 'a']
  Input:  rankStepFunctions([])
  Output: []
  ```

- **Explanation:** `lookup` is constant, `scan` is linear, `sortish` is `n log n` (ratio 2.2) and `pairs` is quadratic (ratio about 4). In the second example both are linear, so they keep their input order, `'b'` before `'a'`.
- **Hints:**
  - **Hint 1:** First give each function a class, then order by class.
  - **Hint 2:** Turn each class label into its ladder position so you can sort by a number. The built-in `sort` is stable, and it changes the array it is called on, so sort a new array.
  - **Hint 3:** Build a new array of `{ name, position }` objects (classify each function with the ratio bands). Sort it by `position`, then collect the names.
- **Starter code:**

  ```js
  function rankStepFunctions(namedFunctions) {
    // TODO: classify each function, sort by class (stable), return the names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Pick the Cheapest Plan Under a Memory Cap

- **Difficulty:** Medium
- **Concepts:** time-space trade-off, choosing by constants and classes, deciding under a limit
- **Problem description:** Several plans solve one task. Each is `{ name, timeClass, constant, spaceClass }`. Its **time cost** at size `n` is `constant ×` (the steps of `timeClass` at `n`), and its **memory** is the cells of `spaceClass` at `n`. Step formulas: `'O(1)'` is 1, `'O(log n)'` is `Math.log2(n)`, `'O(n)'` is `n`, `'O(n log n)'` is `n * Math.log2(n)`, `'O(n^2)'` is `n ** 2` and `'O(n^3)'` is `n ** 3`. Write `pickCheapestPlan(plans, n, memoryCap)` returning the `name` of the plan with the **smallest time cost** among those whose memory is **at most** `memoryCap`. A tie goes to the plan listed first. If none fits, return `null`.
- **Input:** `plans`, an array of plan objects; `n`, the size (a power of two); `memoryCap`, the memory limit in cells.
- **Output:** The chosen plan's name, or `null`.
- **Constraints:** `1 <= n <= 1048576`. `timeClass` and `spaceClass` are among the labels above (a space class is never `'O(n^3)'`). `0 <= plans.length <= 20`.
- **Example:** with `n = 1024` and these plans:

  ```text
  brute:  { name: 'brute',  timeClass: 'O(n^2)',     constant: 1, spaceClass: 'O(1)' }   (cost 1,048,576, memory 1)
  hashed: { name: 'hashed', timeClass: 'O(n)',       constant: 5, spaceClass: 'O(n)' }   (cost 5,120, memory 1,024)
  sorted: { name: 'sorted', timeClass: 'O(n log n)', constant: 2, spaceClass: 'O(1)' }   (cost 20,480, memory 1)

  Input:  pickCheapestPlan([brute, hashed, sorted], 1024, 5000)
  Output: 'hashed'
  Input:  pickCheapestPlan([brute, hashed, sorted], 1024, 100)
  Output: 'sorted'
  Input:  pickCheapestPlan([brute, hashed, sorted], 1024, 0)
  Output: null
  ```

- **Explanation:** With plenty of memory `hashed` is cheapest (5,120 steps). With a cap of 100 cells it does not fit, so `brute` and `sorted` compete and `sorted` wins. With a cap of 0 even one cell is too many, so nothing fits.
- **Hints:**
  - **Hint 1:** A plan is allowed only if its memory fits. Among the allowed plans pick the cheapest in time.
  - **Hint 2:** Write one function that evaluates a class label at `n` (a `switch` does it) and use it for both the time class and the space class.
  - **Hint 3:** `best = null`, `bestCost = Infinity`. For each plan compute `memory` and `cost`. If `memory <= memoryCap` and `cost < bestCost`, remember the plan. Return the remembered name.
- **Starter code:**

  ```js
  function pickCheapestPlan(plans, n, memoryCap) {
    // TODO: skip plans over the memory cap, keep the cheapest in time, return its name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can list the eight growth classes in order and give a real-life picture for each.
- [ ] I can drop constants and lower-order terms and write the class of a step count.
- [ ] I can classify a function from its step counts at `n` and `2n`, and explain why small `n` can mislead.
- [ ] I can say which blocks add and which multiply, and use separate letters for separate inputs.
- [ ] I can find the smallest `n` where one cost passes another, and whether it stays ahead.
- [ ] I can separate input, output and auxiliary space, and count recursion stack space.
- [ ] I can explain amortized `O(1)` for a push, with the doubling argument.
- [ ] I can name built-in operations that hide a loop, and say what real engines and constants add.
- [ ] I can state a class with `n` defined, and give a time and an auxiliary space together.

## Solutions and Explanations

### Solution 01: Fill the Growth Row

```js
const assert = require('node:assert/strict');

function growthRow(n) {
  return {
    constant: 1,
    linear: n,
    quadratic: n * n,
    cubic: n * n * n,
  };
}

assert.deepEqual(growthRow(10), { constant: 1, linear: 10, quadratic: 100, cubic: 1000 });
assert.deepEqual(growthRow(1), { constant: 1, linear: 1, quadratic: 1, cubic: 1 });
assert.deepEqual(growthRow(100), { constant: 1, linear: 100, quadratic: 10000, cubic: 1000000 });
assert.equal(growthRow(20).quadratic / growthRow(10).quadratic, 4); // additional test
assert.equal(growthRow(20).cubic / growthRow(10).cubic, 8);
console.log('Solution 01: all tests passed');
```

**Approach:** Build the object from four expressions. The constant class ignores `n`, the linear class is `n`, and powers are repeated multiplication. The point of the exercise is to see the columns separate as `n` grows.

**Dry run:** `n = 10`.

| Property | Expression | Value |
|---|---|---|
| `constant` | `1` | 1 |
| `linear` | `n` | 10 |
| `quadratic` | `10 * 10` | 100 |
| `cubic` | `10 * 10 * 10` | 1000 |

**Time complexity:** O(1). Four arithmetic operations whatever `n` is.

**Space complexity:** O(1) auxiliary. The returned object has four properties, a fixed size.

**Edge cases:** `n = 1` gives all ones. Numbers stay exact for `n <= 1000` (the cube is at most one billion).

**Additional test:** Doubling `n` from 10 to 20 multiplies the quadratic value by 4 and the cubic value by 8 (also asserted above).

### Solution 02: Guesses in a Higher-Lower Game

```js
const assert = require('node:assert/strict');

function maxGuessesNeeded(rangeSize) {
  let guesses = 0;
  let numbersCovered = 0; // how many numbers this many guesses can always find
  while (numbersCovered < rangeSize) {
    guesses += 1;
    numbersCovered = numbersCovered * 2 + 1;
  }
  return guesses;
}

assert.equal(maxGuessesNeeded(7), 3);
assert.equal(maxGuessesNeeded(1000), 10);
assert.equal(maxGuessesNeeded(1), 1);
assert.equal(maxGuessesNeeded(2), 2);
assert.equal(maxGuessesNeeded(8), 4); // additional test: one past 2^3 - 1
assert.equal(maxGuessesNeeded(1000000), 20);
console.log('Solution 02: all tests passed');
```

**Approach:** After the first guess you can handle 1 number. If `g` guesses handle `covered` numbers, then `g + 1` guesses handle `2 × covered + 1`: the middle number, plus a full range of `covered` numbers on each side. So the covered count goes 1, 3, 7, 15, and so on (`2^g - 1`). The answer is the first `g` whose covered count reaches `rangeSize`. This is the logarithm in action: each guess doubles what you can handle.

**Dry run:** `rangeSize = 1000`.

| After guess | `guesses` | `numbersCovered` | `covered < 1000`? |
|---|---|---|---|
| start | 0 | 0 | yes |
| 1 | 1 | 1 | yes |
| 3 | 3 | 7 | yes |
| 5 | 5 | 31 | yes |
| 9 | 9 | 511 | yes |
| 10 | 10 | 1023 | no, stop |

**Time complexity:** O(log n), where `n` is `rangeSize`. The covered count doubles on each pass.

**Space complexity:** O(1) auxiliary. Two variables.

**Edge cases:** A range of 1 needs 1 guess. A range of 8 needs 4, because 3 guesses cover only 7.

**Additional test:** `maxGuessesNeeded(8)` is `4` (also asserted above).

### Solution 03: Match the Shape to a Class

```js
const assert = require('node:assert/strict');

const CLASS_BY_SHAPE = {
  'read one item by its index': 'O(1)',
  'halve the search range each step': 'O(log n)',
  'visit every item once': 'O(n)',
  'split in halves and merge back': 'O(n log n)',
  'compare every pair of items': 'O(n^2)',
  'compare every trio of items': 'O(n^3)',
  'try every subset of the items': 'O(2^n)',
  'try every ordering of the items': 'O(n!)',
};

function classOfShape(shape) {
  if (Object.hasOwn(CLASS_BY_SHAPE, shape)) {
    return CLASS_BY_SHAPE[shape];
  }
  return 'unknown';
}

assert.equal(classOfShape('visit every item once'), 'O(n)');
assert.equal(classOfShape('try every ordering of the items'), 'O(n!)');
assert.equal(classOfShape('juggle flaming torches'), 'unknown');
assert.equal(classOfShape('read one item by its index'), 'O(1)');
assert.equal(classOfShape('constructor'), 'unknown'); // additional test: not a real entry
assert.equal(classOfShape(''), 'unknown');
console.log('Solution 03: all tests passed');
```

**Approach:** A lookup table is an object whose keys are the phrases. `Object.hasOwn` checks that the table itself has the key. Plain `CLASS_BY_SHAPE['constructor']` would return a built-in function inherited from every object, which is not an answer. Only phrases the table owns are matched.

**Dry run:** `classOfShape('compare every pair of items')`.

| Step | Action | Result |
|---|---|---|
| 1 | `Object.hasOwn(CLASS_BY_SHAPE, shape)` | `true` |
| 2 | `CLASS_BY_SHAPE[shape]` | `'O(n^2)'` |
| 3 | return it | `'O(n^2)'` |

**Time complexity:** O(1) on average for the lookup (it does not depend on how many phrases there are, since the table has a fixed size of 8).

**Space complexity:** O(1) auxiliary. The table has a fixed size.

**Edge cases:** An unknown phrase and the empty string give `'unknown'`. The word `'constructor'` is inherited by every object, and `Object.hasOwn` correctly refuses it.

**Additional test:** `classOfShape('constructor')` is `'unknown'` (also asserted above).

### Solution 04: Which Class Grows Faster

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
  'O(2^n)': 6,
  'O(n!)': 7,
};

function growsFaster(classA, classB) {
  return LADDER_POSITION[classA] > LADDER_POSITION[classB];
}

assert.equal(growsFaster('O(n^2)', 'O(n)'), true);
assert.equal(growsFaster('O(n)', 'O(n log n)'), false);
assert.equal(growsFaster('O(n)', 'O(n)'), false);
assert.equal(growsFaster('O(n!)', 'O(2^n)'), true);
assert.equal(growsFaster('O(1)', 'O(log n)'), false); // additional test
assert.equal(growsFaster('O(2^n)', 'O(n^3)'), true);
console.log('Solution 04: all tests passed');
```

**Approach:** The ladder is an order, so each label gets its position as a number: 0 for `O(1)` up to 7 for `O(n!)`. A class grows faster than another exactly when its position is larger. Equal classes have equal positions, so `>` correctly says `false`.

**Dry run:** `growsFaster('O(n)', 'O(n log n)')`.

| Step | Value |
|---|---|
| position of `'O(n)'` | 2 |
| position of `'O(n log n)'` | 3 |
| `2 > 3` | `false` |

**Time complexity:** O(1). Two lookups and a comparison.

**Space complexity:** O(1) auxiliary. The position table has a fixed size.

**Edge cases:** Equal labels give `false`. Because `n^3` is polynomial and `2^n` is exponential, `2^n` sits later and eventually outgrows it.

**Additional test:** `growsFaster('O(1)', 'O(log n)')` is `false` (also asserted above).

### Solution 05: Doubling the Input

```js
const assert = require('node:assert/strict');

function doublingRatio(stepsAtN, stepsAtTwoN) {
  const ratio = stepsAtTwoN / stepsAtN;
  return Math.round(ratio * 100) / 100;
}

assert.equal(doublingRatio(100, 200), 2);
assert.equal(doublingRatio(100, 400), 4);
assert.equal(doublingRatio(10240, 22528), 2.2);
assert.equal(doublingRatio(3, 7), 2.33);
assert.equal(doublingRatio(1000, 1000), 1); // additional test: constant work
assert.equal(doublingRatio(5, 40), 8);
console.log('Solution 05: all tests passed');
```

**Approach:** Divide the later count by the earlier one. To round to two decimals, multiply by 100, round to a whole number, then divide by 100. A ratio of 1 means no growth, 2 means linear, about 4 means quadratic and about 8 means cubic.

**Dry run:** `doublingRatio(3, 7)`.

| Step | Value |
|---|---|
| `ratio = 7 / 3` | 2.3333... |
| `ratio * 100` | 233.33... |
| `Math.round(...)` | 233 |
| `233 / 100` | 2.33 |

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The inputs are positive, so there is no division by zero. Equal counts give exactly 1.

**Additional test:** `doublingRatio(1000, 1000)` is `1` (also asserted above).

### Solution 06: Sequential Blocks Add Up

```js
const assert = require('node:assert/strict');

function sequentialBlocksSteps(n) {
  let steps = 0;
  for (let price = 0; price < n; price += 1) steps += 1; // add up the prices
  for (let price = 0; price < n; price += 1) steps += 1; // find the largest price
  steps += 1; // print the heading
  return { steps, growth: 'O(n)' };
}

assert.deepEqual(sequentialBlocksSteps(5), { steps: 11, growth: 'O(n)' });
assert.deepEqual(sequentialBlocksSteps(0), { steps: 1, growth: 'O(n)' });
assert.deepEqual(sequentialBlocksSteps(1000), { steps: 2001, growth: 'O(n)' });
assert.equal(sequentialBlocksSteps(10).steps, 21); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Blocks that run one after another **add**: here `n + n + 1`. In the class, the constant 2 and the lone `+ 1` are dropped, leaving `O(n)`. The loops are not nested, so nothing multiplies.

**Dry run:** `n = 3`.

| Job | Steps added | `steps` after |
|---|---|---|
| start | 0 | 0 |
| add up prices (3 passes) | 3 | 3 |
| find the largest (3 passes) | 3 | 6 |
| print the heading | 1 | 7 |

**Time complexity:** O(n), where `n` is the number of prices. The count is `2n + 1`.

**Space complexity:** O(1) auxiliary. One counter and two loop variables.

**Edge cases:** With `n = 0` the loops do nothing and only the heading remains, so `steps` is 1.

**Additional test:** `sequentialBlocksSteps(10).steps` is `21` (also asserted above).

### Solution 07: Nested Blocks Multiply

```js
const assert = require('node:assert/strict');

function nestedBlocksSteps(rowCount, columnCount) {
  let steps = 0;
  for (let row = 0; row < rowCount; row += 1) {
    for (let seat = 0; seat < columnCount; seat += 1) {
      steps += 1;
    }
  }
  return steps;
}

assert.equal(nestedBlocksSteps(3, 4), 12);
assert.equal(nestedBlocksSteps(0, 5), 0);
assert.equal(nestedBlocksSteps(1000, 3), 3000);
assert.equal(nestedBlocksSteps(5, 0), 0);
assert.equal(nestedBlocksSteps(30, 30), 900); // additional test: equal sizes give n squared
console.log('Solution 07: all tests passed');
```

**Approach:** The inner loop runs completely for every pass of the outer loop, so the counts multiply. The class is `O(rowCount × columnCount)`. Only when both sizes are the same number `n` does this become `O(n²)`. If one size is tiny, such as 3, the class behaves like the other size.

**Dry run:** `nestedBlocksSteps(2, 3)`.

| `row` | `seat` values visited | steps added | `steps` after |
|---|---|---|---|
| 0 | 0, 1, 2 | 3 | 3 |
| 1 | 0, 1, 2 | 3 | 6 |

**Time complexity:** O(r × c), with `r` = `rowCount` and `c` = `columnCount`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero rows or zero columns give 0, because the product is 0. The loop bodies never execute.

**Additional test:** `nestedBlocksSteps(30, 30)` is `900` (also asserted above).

### Solution 08: Spot the Hidden Loop

```js
const assert = require('node:assert/strict');

const HIDES_A_LOOP = {
  'items[i]': false,
  'items.length': false,
  'items.push(x)': false,
  'items.pop()': false,
  'map.get(key)': false,
  'set.has(x)': false,
  'set.add(x)': false,
  'items.shift()': true,
  'items.unshift(x)': true,
  'items.splice(i, 1)': true,
  'items.includes(x)': true,
  'items.indexOf(x)': true,
  'items.slice()': true,
  '[...items]': true,
  'items.join(",")': true,
  'items.sort(compare)': true,
};

function hasHiddenLoop(operation) {
  if (Object.hasOwn(HIDES_A_LOOP, operation)) {
    return HIDES_A_LOOP[operation];
  }
  return null;
}

assert.equal(hasHiddenLoop('items.includes(x)'), true);
assert.equal(hasHiddenLoop('set.has(x)'), false);
assert.equal(hasHiddenLoop('items.fly()'), null);
assert.equal(hasHiddenLoop('items.shift()'), true);
assert.equal(hasHiddenLoop('items.push(x)'), false);
assert.equal(hasHiddenLoop('constructor'), null); // additional test: inherited key
console.log('Solution 08: all tests passed');
```

**Approach:** The costs are facts to remember, so a table is the honest solution. `Object.hasOwn` distinguishes "the table knows this operation" from "every object inherits a property of that name". The table values follow the lesson's working costs: direct slot access and hashing are constant, while scanning, shifting items over, copying and sorting visit many items.

**Dry run:** `hasHiddenLoop('items.shift()')`.

| Step | Action | Result |
|---|---|---|
| 1 | `Object.hasOwn(HIDES_A_LOOP, 'items.shift()')` | `true` |
| 2 | read the entry | `true` |

**Time complexity:** O(1). One lookup in a table of fixed size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Unknown text returns `null`, not `false`, so "constant" and "unknown" stay different answers. Real engines can optimise some of these (for example `shift` on short arrays), but analysis treats them as costing `O(n)`.

**Additional test:** `hasHiddenLoop('constructor')` is `null` (also asserted above).

### Solution 09: Sort the Classes by Growth

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
  'O(2^n)': 6,
  'O(n!)': 7,
};

function sortByGrowth(classNames) {
  const copy = classNames.slice();
  copy.sort((first, second) => LADDER_POSITION[first] - LADDER_POSITION[second]);
  return copy;
}

const original = ['O(n^2)', 'O(1)', 'O(n log n)'];
assert.deepEqual(sortByGrowth(original), ['O(1)', 'O(n log n)', 'O(n^2)']);
assert.deepEqual(original, ['O(n^2)', 'O(1)', 'O(n log n)']); // the input is unchanged
assert.deepEqual(sortByGrowth(['O(n)', 'O(1)', 'O(n)']), ['O(1)', 'O(n)', 'O(n)']);
assert.deepEqual(sortByGrowth([]), []);
assert.deepEqual(sortByGrowth(['O(n!)', 'O(2^n)', 'O(log n)']), ['O(log n)', 'O(2^n)', 'O(n!)']); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Give every label its ladder position and sort by that number. The comparator returns a negative number when the first label belongs earlier, which is what `first - second` of the positions gives. `sort` changes the array it is called on, so we sort a copy made with `slice()`. The built-in alphabetical sort would put `'O(2^n)'` before `'O(log n)'`, which is wrong.

**Dry run:** `['O(n^2)', 'O(1)', 'O(n log n)']`.

| Label | Position |
|---|---|
| `'O(n^2)'` | 4 |
| `'O(1)'` | 0 |
| `'O(n log n)'` | 3 |

Sorted by position: 0, 3, 4, which is `['O(1)', 'O(n log n)', 'O(n^2)']`.

**Time complexity:** O(k log k) for `k` labels, from the sort, plus O(k) for the copy.

**Space complexity:** O(k) auxiliary and output, for the new array.

**Edge cases:** An empty array gives an empty array. Duplicates stay next to each other because their positions are equal.

**Additional test:** `['O(n!)', 'O(2^n)', 'O(log n)']` becomes `['O(log n)', 'O(2^n)', 'O(n!)']` (also asserted above).

### Solution 10: Drop the Constants

```js
const assert = require('node:assert/strict');

function polynomialClass(coefficients) {
  let power = 0;
  for (let index = coefficients.length - 1; index >= 0; index -= 1) {
    if (coefficients[index] !== 0) {
      power = index;
      break;
    }
  }

  if (power === 0) return 'O(1)';
  if (power === 1) return 'O(n)';
  return `O(n^${power})`;
}

assert.equal(polynomialClass([100, 5, 3]), 'O(n^2)');
assert.equal(polynomialClass([7]), 'O(1)');
assert.equal(polynomialClass([0, 4, 0]), 'O(n)');
assert.equal(polynomialClass([]), 'O(1)');
assert.equal(polynomialClass([0, 0, 0]), 'O(1)');
assert.equal(polynomialClass([-4, 0, -2]), 'O(n^2)'); // additional test: negative coefficients count
assert.equal(polynomialClass([1, 0, 0, 0, 9, 0, 0]), 'O(n^4)');
console.log('Solution 10: all tests passed');
```

**Approach:** Dropping constants means the size of a coefficient never matters, and dropping lower-order terms means only the highest power that really appears counts. So scan from the highest index downward and stop at the first coefficient that is not zero. A zero coefficient removes its term completely. If nothing is found the polynomial is constant (or zero), which is `O(1)`.

**Dry run:** `[0, 4, 0]`.

| `index` | `coefficients[index]` | Not zero? | `power` |
|---|---|---|---|
| 2 | 0 | no, keep scanning | 0 |
| 1 | 4 | yes, `power = 1`, stop | 1 |

The power is 1, so the answer is `'O(n)'`.

**Time complexity:** O(d), where `d` is the length of the coefficient list (the loop may scan all of it).

**Space complexity:** O(1) auxiliary. One variable plus the returned string.

**Edge cases:** An empty list and an all-zero list give `'O(1)'`. A negative coefficient such as `-2n²` still makes the class `O(n^2)`, because Big O describes growth in size.

**Additional test:** `[-4, 0, -2]` gives `'O(n^2)'` (also asserted above).

### Solution 11: Classify From a Doubling Test

```js
const assert = require('node:assert/strict');

function classFromDoubling(stepsAtN, stepsAtTwoN) {
  const ratio = stepsAtTwoN / stepsAtN;
  if (ratio === 1) return 'O(1)';
  if (ratio < 1.5) return 'O(log n)';
  if (ratio < 2.1) return 'O(n)';
  if (ratio < 3) return 'O(n log n)';
  if (ratio < 6) return 'O(n^2)';
  return 'O(n^3)';
}

assert.equal(classFromDoubling(7, 7), 'O(1)');
assert.equal(classFromDoubling(9, 10), 'O(log n)');
assert.equal(classFromDoubling(2005, 4005), 'O(n)');
assert.equal(classFromDoubling(10240, 22528), 'O(n log n)');
assert.equal(classFromDoubling(499500, 1999000), 'O(n^2)');
assert.equal(classFromDoubling(1000000000, 8000000000), 'O(n^3)'); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The ratio of the counts at `2n` and `n` is the fingerprint of the class: 1 for constant, a little above 1 for logarithmic, about 2 for linear, a little over 2 for `n log n`, about 4 for quadratic and about 8 for cubic. The bands leave room for lower-order terms. Testing from the smallest upward means each `if` only needs an upper limit.

**Dry run:** `classFromDoubling(2005, 4005)`.

| Test | Value | Passes? |
|---|---|---|
| `ratio` | 4005 / 2005 = 1.9975 | |
| `ratio === 1` | false | no |
| `ratio < 1.5` | false | no |
| `ratio < 2.1` | true | yes, return `'O(n)'` |

**Time complexity:** O(1). One division and a few comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exactly equal counts are constant. The bands assume a large `n`, because at small `n` a lower-order term can fake another class (Problem 40).

**Additional test:** `classFromDoubling(1000000000, 8000000000)` is `'O(n^3)'` (also asserted above).

### Solution 12: Fix the Exact Doubling Test

```js
const assert = require('node:assert/strict');

function isLinearByDoubling(stepsAtN, stepsAtTwoN) {
  const ratio = stepsAtTwoN / stepsAtN;
  return ratio >= 1.5 && ratio < 2.1;
}

assert.equal(isLinearByDoubling(2005, 4005), true);
assert.equal(isLinearByDoubling(1000, 2000), true);
assert.equal(isLinearByDoubling(9000, 20000), false);
assert.equal(isLinearByDoubling(1000, 1400), false);
assert.equal(isLinearByDoubling(7, 7), false);
assert.equal(isLinearByDoubling(1000, 1500), true); // additional test: the lower edge of the band
console.log('Solution 12: all tests passed');
```

**Approach:** The bug is the exact comparison `stepsAtTwoN === 2 * stepsAtN`. A linear function such as `2n + 5` has a constant term, so its count at `2n` is `4n + 5`, which is 5 less than double `2n + 5`. The shape is still linear, so we compare the **ratio** with a range that matches the linear band.

**Dry run:** `isLinearByDoubling(2005, 4005)`.

| Version | Computation | Result |
|---|---|---|
| buggy | `4005 === 2 * 2005` is `4005 === 4010` | `false` (wrong) |
| fixed | ratio = 1.9975, `>= 1.5` and `< 2.1` | `true` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A ratio of exactly 1.5 counts as linear in this problem, and 2.1 does not. A ratio of 2.2 is the `n log n` shape, so it is `false`.

**Additional test:** `isLinearByDoubling(1000, 1500)` is `true` (also asserted above).

### Solution 13: Evaluate a Growth Formula

```js
const assert = require('node:assert/strict');

function growthValue(className, n) {
  switch (className) {
    case 'O(1)':
      return 1;
    case 'O(log n)':
      return Math.log2(n);
    case 'O(n)':
      return n;
    case 'O(n log n)':
      return n * Math.log2(n);
    case 'O(n^2)':
      return n ** 2;
    case 'O(n^3)':
      return n ** 3;
    case 'O(2^n)':
      return 2 ** n;
    case 'O(n!)': {
      let product = 1;
      for (let factor = 2; factor <= n; factor += 1) {
        product *= factor;
      }
      return product;
    }
    default:
      throw new Error('Unknown class: ' + className);
  }
}

assert.equal(growthValue('O(n log n)', 8), 24);
assert.equal(growthValue('O(2^n)', 10), 1024);
assert.equal(growthValue('O(n!)', 5), 120);
assert.equal(growthValue('O(log n)', 1024), 10);
assert.equal(growthValue('O(1)', 99), 1);
assert.equal(growthValue('O(n^3)', 10), 1000);
assert.equal(growthValue('O(n!)', 1), 1); // additional test: factorial of 1
assert.throws(() => growthValue('O(n^4)', 3), /Unknown class/);
console.log('Solution 13: all tests passed');
```

**Approach:** One `switch` picks the formula for the label. Powers use `**`. `Math.log2(n)` counts how many times `n` can be halved, and is exact when `n` is a power of two. There is no factorial operator, so a loop multiplies a running product by 2, 3, ..., `n`. Any label outside the ladder is a mistake in the caller, so it throws.

**Dry run:** `growthValue('O(n!)', 5)`.

| `factor` | `product` after |
|---|---|
| start | 1 |
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

**Time complexity:** O(1) for most classes, and O(n) for the factorial loop, where `n` is the argument.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n = 1` the factorial loop never runs and the product stays 1. For `n = 20`, `20!` is about 2.4 × 10¹⁸, which a double stores approximately, so tests stay at smaller sizes. An unknown label throws.

**Additional test:** `growthValue('O(n!)', 1)` is `1` (also asserted above), and `'O(n^4)'` throws.

### Solution 14: A Bigger Stride Is Still Linear

```js
const assert = require('node:assert/strict');

function countPasses(limit, stride) {
  let passes = 0;
  for (let position = 0; position < limit; position += stride) {
    passes += 1;
  }
  return passes;
}

function strideSteps(n, stride) {
  return {
    steps: countPasses(n, stride),
    stepsWhenNDoubles: countPasses(2 * n, stride),
  };
}

assert.deepEqual(strideSteps(1000, 5), { steps: 200, stepsWhenNDoubles: 400 });
assert.deepEqual(strideSteps(10, 3), { steps: 4, stepsWhenNDoubles: 7 });
assert.deepEqual(strideSteps(0, 4), { steps: 0, stepsWhenNDoubles: 0 });
assert.deepEqual(strideSteps(10, 1), { steps: 10, stepsWhenNDoubles: 20 });
assert.deepEqual(strideSteps(7, 10), { steps: 1, stepsWhenNDoubles: 2 }); // additional test: stride bigger than n
console.log('Solution 14: all tests passed');
```

**Approach:** The helper `countPasses` is the loop with a counter. The loop runs `ceil(limit / stride)` times, so the count is about `limit / stride`: a constant factor `1 / stride` times `n`. A constant factor is dropped, so the class is `O(n)`. The doubled count shows it: the two counts differ by a factor close to 2.

**Dry run:** `countPasses(10, 3)`.

| `position` | `position < 10`? | `passes` after |
|---|---|---|
| 0 | yes | 1 |
| 3 | yes | 2 |
| 6 | yes | 3 |
| 9 | yes | 4 |
| 12 | no, stop | 4 |

**Time complexity:** O(n / stride), which is O(n) because the stride is a fixed constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` gives 0 passes. A stride larger than `n` still gives one pass (the position 0), as in `strideSteps(7, 10)`. Doubling does not always double the count exactly, because of rounding up (4 becomes 7 for stride 3).

**Additional test:** `strideSteps(7, 10)` is `{ steps: 1, stepsWhenNDoubles: 2 }` (also asserted above).

### Solution 15: Run Two Stages in Sequence

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
  'O(2^n)': 6,
  'O(n!)': 7,
};

function combineSequential(classA, classB) {
  if (LADDER_POSITION[classA] >= LADDER_POSITION[classB]) {
    return classA;
  }
  return classB;
}

assert.equal(combineSequential('O(n)', 'O(n^2)'), 'O(n^2)');
assert.equal(combineSequential('O(n log n)', 'O(n)'), 'O(n log n)');
assert.equal(combineSequential('O(1)', 'O(1)'), 'O(1)');
assert.equal(combineSequential('O(2^n)', 'O(n^3)'), 'O(2^n)');
assert.equal(combineSequential('O(log n)', 'O(n)'), 'O(n)'); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** When blocks run one after another, the total cost is the sum of the costs. As `n` grows, the faster-growing term takes over and the other fades into a lower-order term, so the class of the sum is the larger class. Comparing ladder positions finds it.

**Dry run:** `combineSequential('O(n log n)', 'O(n)')`.

| Step | Value |
|---|---|
| position of `'O(n log n)'` | 3 |
| position of `'O(n)'` | 2 |
| `3 >= 2` | `true`, return `'O(n log n)'` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal classes return that class. The order of the arguments does not change the answer.

**Additional test:** `combineSequential('O(log n)', 'O(n)')` is `'O(n)'` (also asserted above).

### Solution 16: Auxiliary and Total Space

```js
const assert = require('node:assert/strict');

function spaceTotals(inputCells, outputCells, workingCells, stackFrames) {
  const auxiliary = workingCells + stackFrames;
  const total = inputCells + outputCells + auxiliary;
  return { auxiliary, total };
}

assert.deepEqual(spaceTotals(100, 100, 3, 0), { auxiliary: 3, total: 203 });
assert.deepEqual(spaceTotals(100, 1, 2, 101), { auxiliary: 103, total: 204 });
assert.deepEqual(spaceTotals(50, 0, 1, 0), { auxiliary: 1, total: 51 });
assert.deepEqual(spaceTotals(0, 0, 0, 0), { auxiliary: 0, total: 0 });
assert.deepEqual(spaceTotals(10, 10, 0, 0), { auxiliary: 0, total: 20 }); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Auxiliary space is only what the algorithm adds while working: its variables, temporary structures and stack frames. The input was given to it, and the output is the result it must return, so neither counts as auxiliary. Total space is everything at once, so it adds all three groups.

**Dry run:** `spaceTotals(100, 1, 2, 101)` (a recursive sum of 100 numbers).

| Step | Computation | Value |
|---|---|---|
| auxiliary | `workingCells + stackFrames = 2 + 101` | 103 |
| total | `inputCells + outputCells + auxiliary = 100 + 1 + 103` | 204 |

**Time complexity:** O(1). Two additions.

**Space complexity:** O(1) auxiliary. The returned object has two properties.

**Edge cases:** All zeros give `{ auxiliary: 0, total: 0 }`. An in-place algorithm that returns nothing has `outputCells` of 0.

**Additional test:** `spaceTotals(10, 10, 0, 0)` is `{ auxiliary: 0, total: 20 }` (also asserted above): a function with no extra memory still has input and output.

### Solution 17: Nesting Depth of a Snippet

```js
const assert = require('node:assert/strict');

function loopNestingDepth(snippet) {
  let deepest = 0;
  for (const node of snippet) {
    if (node.type === 'loop') {
      const depth = 1 + loopNestingDepth(node.body); // this loop, plus whatever is nested in it
      if (depth > deepest) {
        deepest = depth;
      }
    }
  }
  return deepest;
}

const step = { type: 'step' };
assert.equal(loopNestingDepth([step]), 0);
assert.equal(loopNestingDepth([{ type: 'loop', body: [step] }]), 1);
assert.equal(loopNestingDepth([{ type: 'loop', body: [{ type: 'loop', body: [step] }] }]), 2);
assert.equal(loopNestingDepth([{ type: 'loop', body: [] }, { type: 'loop', body: [] }]), 1);
assert.equal(loopNestingDepth([]), 0);
const mixed = [{ type: 'loop', body: [step] }, { type: 'loop', body: [{ type: 'loop', body: [{ type: 'loop', body: [step] }] }] }];
assert.equal(loopNestingDepth(mixed), 3); // additional test: the deeper of two sequential loops wins
console.log('Solution 17: all tests passed');
```

**Approach:** A loop's body has the same shape as the whole snippet: an array of nodes. So the depth of a loop is 1 plus the depth of its body, and the depth of a list of nodes is the largest depth among its nodes. That is recursion on a nested structure: the base case is a list with no loops, where the loop never runs and the answer stays 0. A depth of `d` loops over `n` means about `n^d` steps, so this number is the exponent of the class.

**Dry run:** `[{ type: 'loop', body: [{ type: 'loop', body: [step] }] }]`.

| Call | Node being looked at | Computation | Returns |
|---|---|---|---|
| 1 (the snippet) | outer loop | `1 + loopNestingDepth(body)` | waits for call 2 |
| 2 (the outer body) | inner loop | `1 + loopNestingDepth([step])` | waits for call 3 |
| 3 (the inner body) | `step` | not a loop, `deepest` stays 0 | 0 |

Unwinding: call 2 gets `1 + 0 = 1`, and call 1 gets `1 + 1 = 2`.

**Time complexity:** O(s), where `s` is the number of nodes in the description (each node is visited once).

**Space complexity:** O(d) auxiliary for the recursion stack, where `d` is the nesting depth (at most 5 here).

**Edge cases:** An empty snippet and a snippet of only steps return 0. A loop with an empty body still counts as one loop. Side-by-side loops take the maximum, not the sum.

**Additional test:** Two sequential loops, one nested three deep, give 3 (also asserted above).

### Solution 18: Count the Resize Copies

```js
const assert = require('node:assert/strict');

function resizeCopies(pushCount) {
  let length = 0;
  let capacity = 1;
  let copies = 0;
  for (let push = 1; push <= pushCount; push += 1) {
    if (length === capacity) {
      copies += length; // every stored item moves to the bigger block
      capacity *= 2;
    }
    length += 1;
  }
  return copies;
}

assert.equal(resizeCopies(0), 0);
assert.equal(resizeCopies(1), 0);
assert.equal(resizeCopies(5), 7);
assert.equal(resizeCopies(9), 15);
assert.equal(resizeCopies(1000), 1023);
assert.equal(resizeCopies(17), 31); // additional test: right after a resize at 16
assert.equal(resizeCopies(100000) < 2 * 100000, true);
console.log('Solution 18: all tests passed');
```

**Approach:** Simulate exactly what the model says. A resize happens when the array is full (`length === capacity`), and it copies `length` items before doubling the capacity. Resizes happen at lengths 1, 2, 4, 8, ..., so the copies add up to `1 + 2 + 4 + ... `, which is always less than `2 × pushCount`. That is why push is amortized `O(1)`.

**Dry run:** `resizeCopies(5)`.

| Push | `length` before | `capacity` before | Full? | `copies` after | `capacity` after |
|---|---|---|---|---|---|
| 1 | 0 | 1 | no | 0 | 1 |
| 2 | 1 | 1 | yes | 1 | 2 |
| 3 | 2 | 2 | yes | 3 | 4 |
| 4 | 3 | 4 | no | 3 | 4 |
| 5 | 4 | 4 | yes | 7 | 8 |

**Time complexity:** O(n), where `n` is `pushCount`. One loop pass per push.

**Space complexity:** O(1) auxiliary. Three counters (the model does not build a real array).

**Edge cases:** Zero pushes copy nothing. The first push never copies, because the array has room.

**Additional test:** `resizeCopies(17)` is `31` (also asserted above): push 17 finds a full array of 16 and copies 16 more.

### Solution 19: Which Plan Wins at Each Size

```js
const assert = require('node:assert/strict');

function winnersAtSizes(sizes) {
  const winners = [];
  for (const size of sizes) {
    const costA = 100 * size;
    const costB = size * size;
    if (costA === costB) {
      winners.push('tie');
    } else if (costA < costB) {
      winners.push('A');
    } else {
      winners.push('B');
    }
  }
  return winners;
}

assert.deepEqual(winnersAtSizes([10, 100, 1000]), ['B', 'tie', 'A']);
assert.deepEqual(winnersAtSizes([99, 101]), ['B', 'A']);
assert.deepEqual(winnersAtSizes([]), []);
assert.deepEqual(winnersAtSizes([1]), ['B']); // additional test: the smallest size
console.log('Solution 19: all tests passed');
```

**Approach:** Plan A is linear with a big constant and plan B is quadratic with a constant of 1. At small sizes the constant dominates and B costs less. They meet where `100n = n²`, which is `n = 100`. Beyond that, the better class wins for good. Big O is about the long run, so for small inputs, count the real steps.

**Dry run:** `winnersAtSizes([10, 100, 1000])`.

| `size` | `costA` | `costB` | Winner |
|---|---|---|---|
| 10 | 1000 | 100 | `'B'` |
| 100 | 10000 | 10000 | `'tie'` |
| 1000 | 100000 | 1000000 | `'A'` |

**Time complexity:** O(k) for `k` sizes. Each size costs a constant number of operations.

**Space complexity:** O(k) for the output array. Auxiliary space beyond the output is O(1).

**Edge cases:** An empty list gives an empty list. Size 1 gives `'B'` (cost 1 against 100).

**Additional test:** `winnersAtSizes([1])` is `['B']` (also asserted above).

### Solution 20: Back-of-the-Envelope Seconds

```js
const assert = require('node:assert/strict');

function stepsFor(className, n) {
  switch (className) {
    case 'O(1)':
      return 1;
    case 'O(log n)':
      return Math.log2(n);
    case 'O(n)':
      return n;
    case 'O(n log n)':
      return n * Math.log2(n);
    case 'O(n^2)':
      return n ** 2;
    case 'O(n^3)':
      return n ** 3;
    case 'O(2^n)':
      return 2 ** n;
    default:
      throw new Error('Unknown class: ' + className);
  }
}

function secondsNeeded(className, n, stepsPerSecond) {
  return stepsFor(className, n) / stepsPerSecond;
}

assert.equal(secondsNeeded('O(n^2)', 100000, 100000000), 100);
assert.equal(secondsNeeded('O(n log n)', 1024, 1024), 10);
assert.equal(secondsNeeded('O(2^n)', 30, 1073741824), 1);
assert.equal(secondsNeeded('O(1)', 5, 10), 0.1);
assert.equal(secondsNeeded('O(n^3)', 1000, 1000000000), 1); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Two steps: turn the class and `n` into a step count with the class formula, then divide by the machine's speed. The result is a rough estimate. A real machine's speed depends on the code, the engine and memory, so treat the answer as a feel for scale: tens of seconds is borderline, hours is too slow.

**Dry run:** `secondsNeeded('O(n^2)', 100000, 100000000)`.

| Step | Value |
|---|---|
| `stepsFor('O(n^2)', 100000)` | 10,000,000,000 |
| divide by 100,000,000 | 100 |

**Time complexity:** O(1). One formula evaluation and one division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `'O(2^n)'` the value grows past 10¹⁸ quickly, so the constraint caps `n` at 60. `'O(1)'` gives a tiny fraction of a second.

**Additional test:** `secondsNeeded('O(n^3)', 1000, 1000000000)` is `1` (also asserted above).

### Solution 21: Build a Label From Exponents

```js
const assert = require('node:assert/strict');

function labelFromExponents(powerOfN, powerOfLog) {
  const parts = [];
  if (powerOfN === 1) {
    parts.push('n');
  } else if (powerOfN > 1) {
    parts.push('n^' + powerOfN);
  }
  if (powerOfLog === 1) {
    parts.push('log n');
  } else if (powerOfLog > 1) {
    parts.push('log^' + powerOfLog + ' n');
  }
  if (parts.length === 0) {
    parts.push('1');
  }
  return 'O(' + parts.join(' ') + ')';
}

assert.equal(labelFromExponents(0, 0), 'O(1)');
assert.equal(labelFromExponents(1, 1), 'O(n log n)');
assert.equal(labelFromExponents(2, 1), 'O(n^2 log n)');
assert.equal(labelFromExponents(0, 2), 'O(log^2 n)');
assert.equal(labelFromExponents(1, 0), 'O(n)');
assert.equal(labelFromExponents(0, 1), 'O(log n)');
assert.equal(labelFromExponents(3, 0), 'O(n^3)');
assert.equal(labelFromExponents(1, 2), 'O(n log^2 n)'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Each part is decided on its own by the exponent, with three cases: omit (0), plain (1), or with an exponent (2 or more). The existing parts go in a list so that `join(' ')` places exactly one space between them. An empty list means both exponents were 0, which is the constant class `O(1)`.

**Dry run:** `labelFromExponents(2, 1)`.

| Step | `parts` after |
|---|---|
| start | `[]` |
| `powerOfN` is 2, so push `'n^2'` | `['n^2']` |
| `powerOfLog` is 1, so push `'log n'` | `['n^2', 'log n']` |
| `parts` is not empty | `['n^2', 'log n']` |
| join with a space | `'n^2 log n'` |

The result is `'O(n^2 log n)'`.

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. A list of at most two short strings.

**Edge cases:** `(0, 0)` is the only case with no parts, giving `'O(1)'`. A log power of 2 is written `log^2 n`, not `log n^2`.

**Additional test:** `labelFromExponents(1, 2)` is `'O(n log^2 n)'` (also asserted above).

### Solution 22: Find the Dominant Term

```js
const assert = require('node:assert/strict');

function labelFor(powerOfN, powerOfLog) {
  const parts = [];
  if (powerOfN === 1) parts.push('n');
  else if (powerOfN > 1) parts.push('n^' + powerOfN);
  if (powerOfLog === 1) parts.push('log n');
  else if (powerOfLog > 1) parts.push('log^' + powerOfLog + ' n');
  if (parts.length === 0) parts.push('1');
  return 'O(' + parts.join(' ') + ')';
}

function dominantTermClass(terms) {
  let bestPower = 0;
  let bestLog = 0;
  for (const term of terms) {
    if (term.coefficient === 0) continue; // a zero term disappears
    const higherPower = term.power > bestPower;
    const samePowerMoreLog = term.power === bestPower && term.logPower > bestLog;
    if (higherPower || samePowerMoreLog) {
      bestPower = term.power;
      bestLog = term.logPower;
    }
  }
  return labelFor(bestPower, bestLog);
}

const quadraticVsLinearithmic = [
  { coefficient: 5, power: 2, logPower: 0 },
  { coefficient: 1000, power: 1, logPower: 1 },
];
assert.equal(dominantTermClass(quadraticVsLinearithmic), 'O(n^2)');
assert.equal(
  dominantTermClass([{ coefficient: 3, power: 1, logPower: 1 }, { coefficient: 2, power: 1, logPower: 0 }]),
  'O(n log n)'
);
assert.equal(
  dominantTermClass([{ coefficient: 0, power: 3, logPower: 0 }, { coefficient: 1, power: 1, logPower: 0 }]),
  'O(n)'
);
assert.equal(dominantTermClass([]), 'O(1)');
assert.equal(dominantTermClass([{ coefficient: 50, power: 0, logPower: 0 }]), 'O(1)');
assert.equal(
  dominantTermClass([{ coefficient: -4, power: 2, logPower: 1 }, { coefficient: 9, power: 2, logPower: 0 }]),
  'O(n^2 log n)'
); // additional test: a negative coefficient still counts
console.log('Solution 22: all tests passed');
```

**Approach:** Throw away the zero terms, then keep the "best so far" pair `(power, logPower)`. A new term beats it with a higher power, or with the same power and a higher log power. The coefficient is never compared, because a constant factor cannot change which term outgrows the other for large `n`. The helper `labelFor` is the label builder from Problem 21.

**Dry run:** the first example.

| Term | Coefficient | `(power, logPower)` | Compared with best | Best after |
|---|---|---|---|---|
| start | | | | (0, 0) |
| `5 n²` | 5 | (2, 0) | higher power | (2, 0) |
| `1000 n log n` | 1000 | (1, 1) | lower power, no change | (2, 0) |

The best is `(2, 0)`, so the label is `'O(n^2)'`.

**Time complexity:** O(k) for `k` terms.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or only zero terms leaves the start value `(0, 0)`, which is `'O(1)'`. A negative coefficient is non-zero, so the term counts.

**Additional test:** the pair of `n² log n` and `n²` terms (with a negative coefficient) gives `'O(n^2 log n)'` (also asserted above).

### Solution 23: Where the Quadratic Wins

```js
const assert = require('node:assert/strict');

function smallestNWhereQuadraticWins(linearCoefficient, constant) {
  let n = 1;
  while (n * n <= linearCoefficient * n + constant) {
    n += 1;
  }
  return n;
}

assert.equal(smallestNWhereQuadraticWins(3, 10), 6);
assert.equal(smallestNWhereQuadraticWins(100, 0), 101);
assert.equal(smallestNWhereQuadraticWins(10, 24), 13);
assert.equal(smallestNWhereQuadraticWins(0, 0), 1);
assert.equal(smallestNWhereQuadraticWins(1, 0), 2); // additional test: n*n > n needs n >= 2
console.log('Solution 23: all tests passed');
```

**Approach:** The quadratic plan always catches up, because `n²` outgrows any `a × n + c`. We find the crossing by trying `n = 1, 2, 3, ...` and stopping at the first `n` where the quadratic cost is **strictly** above the linear one. Using `<=` in the loop condition keeps looping on ties, which is what "strictly more" requires.

**Dry run:** `smallestNWhereQuadraticWins(3, 10)`.

| `n` | `n * n` | `3 * n + 10` | `n * n <= ...`? |
|---|---|---|---|
| 1 | 1 | 13 | yes, continue |
| 2 | 4 | 16 | yes |
| 3 | 9 | 19 | yes |
| 4 | 16 | 22 | yes |
| 5 | 25 | 25 | yes (a tie) |
| 6 | 36 | 28 | no, stop, return 6 |

**Time complexity:** O(answer), where the answer is about `linearCoefficient + sqrt(constant)`. At most about 2000 passes for the stated limits.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With both inputs 0, `1 > 0`, so the answer is 1. A tie at the boundary does not count as winning.

**Additional test:** `smallestNWhereQuadraticWins(1, 0)` is `2` (also asserted above): at `n = 1`, `1 > 1` is false.

### Solution 24: Biggest Input Within a Budget

```js
const assert = require('node:assert/strict');

function stepsFor(className, n) {
  switch (className) {
    case 'O(n)':
      return n;
    case 'O(n log n)':
      return n * Math.log2(n);
    case 'O(n^2)':
      return n ** 2;
    case 'O(n^3)':
      return n ** 3;
    case 'O(2^n)':
      return 2 ** n;
    case 'O(n!)': {
      let product = 1;
      for (let factor = 2; factor <= n; factor += 1) product *= factor;
      return product;
    }
    default:
      throw new Error('Unknown class: ' + className);
  }
}

function largestInputWithinBudget(className, budget) {
  let n = 0;
  while (stepsFor(className, n + 1) <= budget) {
    n += 1;
  }
  return n;
}

assert.equal(largestInputWithinBudget('O(n^2)', 1000000), 1000);
assert.equal(largestInputWithinBudget('O(n^3)', 1000000), 100);
assert.equal(largestInputWithinBudget('O(2^n)', 1000000), 19);
assert.equal(largestInputWithinBudget('O(n!)', 1000000), 9);
assert.equal(largestInputWithinBudget('O(n)', 5000), 5000);
assert.equal(largestInputWithinBudget('O(n log n)', 1000), 140);
assert.equal(largestInputWithinBudget('O(2^n)', 1), 0); // additional test: even n = 1 costs too much
console.log('Solution 24: all tests passed');
```

**Approach:** Because the step counts never decrease with `n`, the affordable sizes form a block `1, 2, ..., best`. Counting up from 0 and stopping before the first size that no longer fits finds `best`. The result shows the personality of each class: a million steps buys a million linear items, 1000 quadratic items, 100 cubic items, but only 19 exponential or 9 factorial ones.

**Dry run:** `largestInputWithinBudget('O(2^n)', 100)`.

| Check size `n + 1` | `2 ** (n + 1)` | `<= 100`? | `n` after |
|---|---|---|---|
| 1 | 2 | yes | 1 |
| 2 | 4 | yes | 2 |
| 3 | 8 | yes | 3 |
| 4 | 16 | yes | 4 |
| 5 | 32 | yes | 5 |
| 6 | 64 | yes | 6 |
| 7 | 128 | no, stop | 6 |

So 6 is the answer (`2⁶ = 64` fits and `2⁷ = 128` does not).

**Time complexity:** O(answer) passes, and each pass costs O(1) (or O(n) for the factorial). For the linear class and a budget of 10 million this is 10 million passes, which runs in well under a second.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When even `n = 1` is too expensive the loop never runs, and the answer is 0. For `'O(n log n)'`, `n = 1` costs 0 steps, since `log2(1) = 0`.

**Additional test:** `largestInputWithinBudget('O(2^n)', 1)` is `0` (also asserted above).

### Solution 25: Tight, Loose or Wrong

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
  'O(2^n)': 6,
  'O(n!)': 7,
};

function boundVerdict(trueClass, claimedClass) {
  const truePosition = LADDER_POSITION[trueClass];
  const claimedPosition = LADDER_POSITION[claimedClass];
  if (claimedPosition === truePosition) return 'tight';
  if (claimedPosition > truePosition) return 'loose';
  return 'wrong';
}

assert.equal(boundVerdict('O(n)', 'O(n)'), 'tight');
assert.equal(boundVerdict('O(n)', 'O(n^2)'), 'loose');
assert.equal(boundVerdict('O(n^2)', 'O(n)'), 'wrong');
assert.equal(boundVerdict('O(1)', 'O(n!)'), 'loose');
assert.equal(boundVerdict('O(n log n)', 'O(n)'), 'wrong'); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** "`f` is `O(g)`" promises that `f` grows no faster than `g`. A claim at the same ladder position is the exact class (tight). A claim higher up still bounds the function from above, so it is true, but it hides how well the function behaves (loose). A claim lower down says the function grows slower than it really does, which is false (wrong).

**Dry run:** `boundVerdict('O(n^2)', 'O(n)')`.

| Step | Value |
|---|---|
| `truePosition` | 4 |
| `claimedPosition` | 2 |
| equal? | no |
| claimed greater? | no, so return `'wrong'` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A loose bound is still a correct statement. We prefer the tight one because it carries the most information.

**Additional test:** `boundVerdict('O(n log n)', 'O(n)')` is `'wrong'` (also asserted above).

### Solution 26: Classify a Step Function

```js
const assert = require('node:assert/strict');

function classifyStepFunction(stepFunction) {
  const ratio = stepFunction(2048) / stepFunction(1024);
  if (ratio === 1) return 'O(1)';
  if (ratio < 1.5) return 'O(log n)';
  if (ratio < 2.1) return 'O(n)';
  if (ratio < 3) return 'O(n log n)';
  if (ratio < 6) return 'O(n^2)';
  return 'O(n^3)';
}

assert.equal(classifyStepFunction((n) => 5), 'O(1)');
assert.equal(classifyStepFunction((n) => 3 * n + 7), 'O(n)');
assert.equal(classifyStepFunction((n) => n * Math.floor(Math.log2(n))), 'O(n log n)');
assert.equal(classifyStepFunction((n) => n * n), 'O(n^2)');
assert.equal(classifyStepFunction((n) => Math.floor(Math.log2(n))), 'O(log n)');
assert.equal(classifyStepFunction((n) => n ** 3), 'O(n^3)');
assert.equal(classifyStepFunction((n) => n * n + 10 * n + 5), 'O(n^2)'); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** A function is a value, so we call it at two sizes, 1024 and 2048 (a power of two and its double, large enough for lower-order terms to fade). The ratio of the results picks the band. The code of the step function is never inspected: the numbers alone reveal the class.

**Dry run:** `classifyStepFunction((n) => 3 * n + 7)`.

| Step | Value |
|---|---|
| `stepFunction(1024)` | `3 × 1024 + 7 = 3079` |
| `stepFunction(2048)` | `3 × 2048 + 7 = 6151` |
| ratio | 6151 / 3079 = 1.9977 |
| first band it is under | below 2.1 and not below 1.5, so linear |

**Time complexity:** O(1) plus the cost of the two calls.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A function returning a fixed value gives a ratio of exactly 1. A function with a large lower-order term (`n² + 10n + 5`) still lands in the quadratic band, because at 1024 the `n²` part dominates.

**Additional test:** `(n) => n * n + 10 * n + 5` is `'O(n^2)'` (also asserted above).

### Solution 27: Spot the Logarithm

```js
const assert = require('node:assert/strict');

function stepsAddedPerDoubling(stepCounts) {
  if (stepCounts.length < 2) {
    return null;
  }
  const step = stepCounts[1] - stepCounts[0];
  for (let index = 2; index < stepCounts.length; index += 1) {
    if (stepCounts[index] - stepCounts[index - 1] !== step) {
      return null;
    }
  }
  return step;
}

assert.equal(stepsAddedPerDoubling([0, 1, 2, 3, 4]), 1);
assert.equal(stepsAddedPerDoubling([3, 5, 7, 9]), 2);
assert.equal(stepsAddedPerDoubling([5, 5, 5]), 0);
assert.equal(stepsAddedPerDoubling([1, 2, 4, 8]), null);
assert.equal(stepsAddedPerDoubling([4]), null);
assert.equal(stepsAddedPerDoubling([]), null);
assert.equal(stepsAddedPerDoubling([7, 9]), 2); // additional test: one difference, nothing to contradict it
console.log('Solution 27: all tests passed');
```

**Approach:** If the sizes double each time and the steps rise by the same fixed amount `c` each time, the count is `c × log2(n) + b`, which is `O(log n)` when `c > 0` and `O(1)` when `c = 0`. So we take the first difference as the candidate and make sure every later difference equals it. One mismatch means the increase itself is growing, which is a faster class.

**Dry run:** `[3, 5, 7, 9]`.

| `index` | `stepCounts[index] - stepCounts[index - 1]` | Equals `step` (2)? |
|---|---|---|
| (start) | `5 - 3 = 2`, so `step = 2` | |
| 2 | `7 - 5 = 2` | yes |
| 3 | `9 - 7 = 2` | yes |

The loop finishes, so the function returns 2.

**Time complexity:** O(k) for `k` entries.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one entry cannot show a pattern, so `null`. Two entries have exactly one difference, which agrees with itself by definition.

**Additional test:** `stepsAddedPerDoubling([7, 9])` is `2` (also asserted above).

### Solution 28: Count the Brute-Force Candidates

```js
const assert = require('node:assert/strict');

function candidateCount(kind, n) {
  switch (kind) {
    case 'pairs':
      return n < 2 ? 0 : (n * (n - 1)) / 2;
    case 'triples':
      return n < 3 ? 0 : (n * (n - 1) * (n - 2)) / 6;
    case 'subsets':
      return 2 ** n;
    case 'orderings': {
      let product = 1;
      for (let factor = 2; factor <= n; factor += 1) product *= factor;
      return product;
    }
    default:
      throw new Error('Unknown kind: ' + kind);
  }
}

assert.equal(candidateCount('pairs', 5), 10);
assert.equal(candidateCount('triples', 5), 10);
assert.equal(candidateCount('subsets', 10), 1024);
assert.equal(candidateCount('orderings', 5), 120);
assert.equal(candidateCount('pairs', 1), 0);
assert.equal(candidateCount('pairs', 0), 0);
assert.equal(candidateCount('triples', 2), 0);
assert.equal(candidateCount('subsets', 0), 1);
assert.equal(candidateCount('orderings', 0), 1);
assert.equal(candidateCount('orderings', 10), 3628800); // additional test
assert.throws(() => candidateCount('quads', 4), /Unknown kind/);
console.log('Solution 28: all tests passed');
```

**Approach:** Pairs and triples are polynomial (`about n²/2` and `n³/6`), while subsets (`2^n`) and orderings (`n!`) explode. That is why brute force over pairs is fine for thousands of items and brute force over orderings is hopeless beyond about 10. The guards `n < 2` and `n < 3` return a clean 0: without them `n × (n - 1) / 2` is `-0` for `n = 0`, and `-0` fails `assert.equal(..., 0)`.

**Dry run:** `candidateCount('triples', 5)`.

| Step | Value |
|---|---|
| `n < 3`? | no |
| `5 * 4 * 3` | 60 |
| `60 / 6` | 10 |

**Time complexity:** O(1) for pairs, triples and subsets. O(n) for orderings (the factorial loop).

**Space complexity:** O(1) auxiliary.

**Edge cases:** With 0 items there is exactly one subset (the empty one) and one ordering (the empty line). For `n <= 15`, `15!` is about 1.3 × 10¹², which a double stores exactly.

**Additional test:** `candidateCount('orderings', 10)` is `3628800` (also asserted above).

### Solution 29: Levels Times Work

```js
const assert = require('node:assert/strict');

function mergeLevelsWork(n) {
  let size = n;
  let levels = 0;
  while (size > 1) {
    size = Math.ceil(size / 2);
    levels += 1;
  }
  return { levels, workPerLevel: n, totalWork: levels * n };
}

assert.deepEqual(mergeLevelsWork(8), { levels: 3, workPerLevel: 8, totalWork: 24 });
assert.deepEqual(mergeLevelsWork(5), { levels: 3, workPerLevel: 5, totalWork: 15 });
assert.deepEqual(mergeLevelsWork(1), { levels: 0, workPerLevel: 1, totalWork: 0 });
assert.deepEqual(mergeLevelsWork(1000), { levels: 10, workPerLevel: 1000, totalWork: 10000 });
assert.deepEqual(mergeLevelsWork(2), { levels: 1, workPerLevel: 2, totalWork: 2 }); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The number of levels is how many times the piece size can be halved (rounding up) before it reaches 1: about `log2(n)`. Each level handles all `n` items, because the pieces at one level together hold every item. So the total is `levels × n`, about `n log n`. This "n work at each of log n levels" picture explains the class of every good comparison sort.

**Dry run:** `mergeLevelsWork(5)`.

| Step | `size` after `Math.ceil(size / 2)` | `levels` |
|---|---|---|
| start | 5 | 0 |
| 1 | 3 | 1 |
| 2 | 2 | 2 |
| 3 | 1 | 3 |

The loop stops at `size = 1`, so `totalWork = 3 × 5 = 15`.

**Time complexity:** O(log n) for the level count (the loop halves `size`).

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n = 1` no split happens, and the total work is 0. Rounding up matters for odd sizes such as 5.

**Additional test:** `mergeLevelsWork(2)` is `{ levels: 1, workPerLevel: 2, totalWork: 2 }` (also asserted above).

### Solution 30: Scan Before You Add

```js
const assert = require('node:assert/strict');

function uniqueByScanning(items) {
  const unique = [];
  let comparisons = 0;
  for (const item of items) {
    let found = false;
    for (let position = 0; position < unique.length; position += 1) {
      comparisons += 1;
      if (unique[position] === item) {
        found = true;
        break;
      }
    }
    if (!found) {
      unique.push(item);
    }
  }
  return { unique, comparisons };
}

assert.deepEqual(uniqueByScanning([1, 2, 3, 4]), { unique: [1, 2, 3, 4], comparisons: 6 });
assert.deepEqual(uniqueByScanning([1, 2, 1]), { unique: [1, 2], comparisons: 2 });
assert.deepEqual(uniqueByScanning([5, 5, 5, 5]), { unique: [5], comparisons: 3 });
assert.deepEqual(uniqueByScanning([]), { unique: [], comparisons: 0 });
const manyDifferent = [];
for (let value = 0; value < 100; value += 1) manyDifferent.push(value);
assert.equal(uniqueByScanning(manyDifferent).comparisons, 4950); // additional test: n(n-1)/2 for n = 100
console.log('Solution 30: all tests passed');
```

**Approach:** The outer loop visits every item, and the inner loop scans the list built so far, so the work is a loop inside a loop even though the code never says "nested" in one place (with `includes` the inner loop would be hidden entirely). Each new, different item meets everything kept so far, so the comparisons grow like `0 + 1 + ... + (n - 1) = n(n - 1)/2`, which is `O(n²)`.

**Dry run:** `[1, 2, 1]`.

| `item` | `unique` before | Comparisons in this scan | `found`? | `unique` after | `comparisons` total |
|---|---|---|---|---|---|
| 1 | `[]` | 0 | no | `[1]` | 0 |
| 2 | `[1]` | 1 (`1 === 2`? no) | no | `[1, 2]` | 1 |
| 1 | `[1, 2]` | 1 (`1 === 1`, stop) | yes | `[1, 2]` | 2 |

**Time complexity:** O(n²) in the worst case (all different), where `n` is the number of items. The best case is O(n) when all items are equal, since each scan stops at the first position.

**Space complexity:** O(n) for the output list. Auxiliary space beyond it is O(1).

**Edge cases:** An empty input does nothing. All-equal input makes every scan stop at the first position.

**Additional test:** 100 different numbers need `100 × 99 / 2 = 4950` comparisons (also asserted above).

#### Improved approach: a Set

```js
const assert = require('node:assert/strict');

function uniqueWithSet(items) {
  const seen = new Set();
  const unique = [];
  let lookups = 0;
  for (const item of items) {
    lookups += 1; // one membership check per item
    if (!seen.has(item)) {
      seen.add(item);
      unique.push(item);
    }
  }
  return { unique, lookups };
}

assert.deepEqual(uniqueWithSet([1, 2, 1]), { unique: [1, 2], lookups: 3 });
assert.deepEqual(uniqueWithSet([]), { unique: [], lookups: 0 });
const manyDifferent = [];
for (let value = 0; value < 100; value += 1) manyDifferent.push(value);
assert.equal(uniqueWithSet(manyDifferent).lookups, 100);
console.log('Solution 30 improved: all tests passed');
```

**Trade-offs:** A `Set` answers "have I seen this?" in about one step on average, so the work drops from `O(n²)` to `O(n)`. The price is memory: the `Set` holds up to `n` values, which is `O(n)` extra space, where the scanning version needed only the output list. This is the time-for-space trade-off.

### Solution 31: Do They Grow Alike

```js
const assert = require('node:assert/strict');

function sameGrowthClass(firstFunction, secondFunction) {
  const small = firstFunction(1000) / secondFunction(1000);
  const large = firstFunction(1000000) / secondFunction(1000000);
  const change = large / small;
  return change >= 0.9 && change <= 1.1;
}

assert.equal(sameGrowthClass((n) => 3 * n + 7, (n) => n), true);
assert.equal(sameGrowthClass((n) => n * n + 5 * n + 100, (n) => n * n), true);
assert.equal(sameGrowthClass((n) => n * n, (n) => 10 * n), false);
assert.equal(sameGrowthClass((n) => n * Math.log2(n), (n) => n), false);
assert.equal(sameGrowthClass((n) => 5, (n) => 5000), true);
assert.equal(sameGrowthClass((n) => 100 * n, (n) => n), true); // additional test: a big constant is still linear
assert.equal(sameGrowthClass((n) => n * n, (n) => n ** 3), false);
console.log('Solution 31: all tests passed');
```

**Approach:** If `first = c × second` for large `n`, the ratio is the constant `c`. Constants and lower-order terms change the ratio a little at small `n` (3.007 instead of 3), and the change fades at large `n`. If the classes differ, the ratio keeps moving: it grows by a factor of 1000 for `n²` against `n`, and by a factor of about 2 for `n log n` against `n`. Measuring the ratio at two sizes far apart (1000 and a million) and tolerating a 10% change separates the two cases.

**Dry run:** `sameGrowthClass((n) => 3 * n + 7, (n) => n)`.

| Step | Value |
|---|---|
| `small` | 3007 / 1000 = 3.007 |
| `large` | 3000007 / 1000000 = 3.000007 |
| `change` | 3.000007 / 3.007 = 0.9977 |
| within 0.9 to 1.1? | yes, so `true` |

**Time complexity:** O(1) plus four function calls.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two constant functions have a constant ratio, so they match. A quadratic against a cubic changes by a factor of 1000 and fails. This is numerical evidence at two sizes, not a proof.

**Additional test:** `100 * n` against `n` is `true` (also asserted above): a constant factor never changes the class.

### Solution 32: Overtake and Stay Ahead

```js
const assert = require('node:assert/strict');

function overtakeSize(fastGrower, slowGrower, limit) {
  if (fastGrower(limit) <= slowGrower(limit)) {
    return -1;
  }
  let n = limit;
  while (n > 1 && fastGrower(n - 1) > slowGrower(n - 1)) {
    n -= 1;
  }
  return n;
}

assert.equal(overtakeSize((n) => 2 ** n, (n) => n ** 3, 30), 10);
assert.equal(overtakeSize((n) => n * n, (n) => 50 * n, 100), 51);
assert.equal(overtakeSize((n) => n, (n) => n * n, 10), -1);
assert.equal(overtakeSize((n) => n * n, (n) => n, 5), 2);
assert.equal(overtakeSize((n) => n * n, (n) => n, 1), -1); // additional test: limit 1 and a tie
console.log('Solution 32: all tests passed');
```

**Approach:** "Ahead from `n` to `limit`" describes the final unbroken stretch of sizes where the fast cost is strictly above the slow one. We find its start by standing at `limit` (if the fast cost is not ahead there, there is no such stretch) and stepping downward while the size just below is also ahead. Scanning upward for the first "ahead" size would be wrong: `2ⁿ` is ahead at `n = 1`, then behind `n³` for sizes 2 to 9.

**Dry run:** `overtakeSize((n) => 2 ** n, (n) => n ** 3, 12)`.

| `n` | Check `fast(n - 1) > slow(n - 1)` | Result | `n` after |
|---|---|---|---|
| start | `fast(12) = 4096 > 1728` | ahead at the limit | 12 |
| 12 | `fast(11) = 2048 > 1331` | yes | 11 |
| 11 | `fast(10) = 1024 > 1000` | yes | 10 |
| 10 | `fast(9) = 512 > 729` | no, stop | 10 |

**Time complexity:** O(limit) function calls in the worst case, when the fast cost is ahead everywhere.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A tie is not "ahead", which is why `n * n` against `n` first stays ahead at 2. The loop stops at `n = 1`, which is the smallest size.

**Additional test:** `overtakeSize((n) => n * n, (n) => n, 1)` is `-1` (also asserted above): at the limit the two are equal.

### Solution 33: Spread in a Loop

```js
const assert = require('node:assert/strict');

function buildWithSpread(items) {
  let result = [];
  let copiedItems = 0;
  for (const item of items) {
    copiedItems += result.length; // the spread copies every item already in result
    result = [...result, item];
  }
  return { result, copiedItems };
}

assert.deepEqual(buildWithSpread([10, 20, 30, 40]), { result: [10, 20, 30, 40], copiedItems: 6 });
assert.deepEqual(buildWithSpread([7]), { result: [7], copiedItems: 0 });
assert.deepEqual(buildWithSpread([]), { result: [], copiedItems: 0 });
const hundred = [];
for (let value = 0; value < 100; value += 1) hundred.push(value);
assert.equal(buildWithSpread(hundred).copiedItems, 4950); // additional test: n(n-1)/2 for n = 100
console.log('Solution 33: all tests passed');
```

**Approach:** Each `[...result, item]` makes a brand-new array and copies every old item into it. On the pass where `result` has `k` items, `k` items are copied. Summed over the loop that is `0 + 1 + ... + (n - 1) = n(n - 1)/2`, so the single visible loop hides `O(n²)` work. The same trap appears in `reduce` callbacks that return `[...accumulator, value]`.

**Dry run:** `[10, 20, 30, 40]`.

| `item` | `result.length` before | `copiedItems` after | `result` after |
|---|---|---|---|
| 10 | 0 | 0 | `[10]` |
| 20 | 1 | 1 | `[10, 20]` |
| 30 | 2 | 3 | `[10, 20, 30]` |
| 40 | 3 | 6 | `[10, 20, 30, 40]` |

**Time complexity:** O(n²), where `n` is the number of items.

**Space complexity:** O(n) auxiliary for the live array, although each pass allocates a new array of up to `n` items, so about `n²/2` item slots are created over time and then discarded for the garbage collector.

**Edge cases:** Zero or one item copies nothing. The count does not depend on the item values.

**Additional test:** 100 items copy `100 × 99 / 2 = 4950` items (also asserted above).

#### Improved approach: push

```js
const assert = require('node:assert/strict');

function buildWithPush(items) {
  const result = [];
  for (const item of items) {
    result.push(item); // amortized O(1): no copy of the existing items on most passes
  }
  return result;
}

assert.deepEqual(buildWithPush([10, 20, 30, 40]), [10, 20, 30, 40]);
assert.deepEqual(buildWithPush([]), []);
const hundred = [];
for (let value = 0; value < 100; value += 1) hundred.push(value);
assert.equal(buildWithPush(hundred).length, 100);
console.log('Solution 33 improved: all tests passed');
```

**Trade-offs:** `push` adds to the same array, and the engine only occasionally copies when it grows (amortized `O(1)` per push, as in the doubling model). Total time becomes `O(n)`. The spread version can be a reasonable choice when you must not change an existing array (for example in code that treats arrays as read-only), but then do it once, not inside a long loop.

### Solution 34: Drain a Queue With shift

```js
const assert = require('node:assert/strict');

function drainByShifting(items) {
  const queue = items.slice(); // the caller's array stays unchanged
  let moves = 0;
  while (queue.length > 0) {
    for (let position = 1; position < queue.length; position += 1) {
      queue[position - 1] = queue[position]; // slide one item left
      moves += 1;
    }
    queue.pop(); // the last slot is now a duplicate
  }
  return moves;
}

assert.equal(drainByShifting([1, 2, 3, 4]), 6);
assert.equal(drainByShifting(['x']), 0);
assert.equal(drainByShifting([]), 0);
const original = [5, 6, 7];
assert.equal(drainByShifting(original), 3);
assert.deepEqual(original, [5, 6, 7]); // additional test: the input is unchanged
const hundred = [];
for (let value = 0; value < 100; value += 1) hundred.push(value);
assert.equal(drainByShifting(hundred), 4950);
console.log('Solution 34: all tests passed');
```

**Approach:** Removing the front item leaves a hole at position 0, so every later item must slide one place left: `length - 1` moves. We repeat that until the queue is empty. The moves are `(n - 1) + (n - 2) + ... + 0 = n(n - 1)/2`. This is why code that processes a queue with `shift()` in a loop can be quadratic. A real engine may avoid some of the sliding, but the safe analysis is `O(n)` per `shift`.

**Dry run:** `[1, 2, 3, 4]`.

| Round | `queue` before | Moves this round | `moves` total | `queue` after `pop` |
|---|---|---|---|---|
| 1 | `[1, 2, 3, 4]` | 3 | 3 | `[2, 3, 4]` |
| 2 | `[2, 3, 4]` | 2 | 5 | `[3, 4]` |
| 3 | `[3, 4]` | 1 | 6 | `[4]` |
| 4 | `[4]` | 0 | 6 | `[]` |

**Time complexity:** O(n²), where `n` is the number of items.

**Space complexity:** O(n) auxiliary for the copy. The copy is not needed if modifying the input were allowed.

**Edge cases:** An empty array and a single item need no moves.

**Additional test:** The input `[5, 6, 7]` gives 3 moves and is left unchanged (also asserted above).

#### Improved approach: a read position

```js
const assert = require('node:assert/strict');

function drainByPosition(items) {
  const taken = [];
  let position = 0; // the "front" is just a number that moves right
  while (position < items.length) {
    taken.push(items[position]);
    position += 1; // no item moves anywhere
  }
  return taken;
}

assert.deepEqual(drainByPosition([1, 2, 3, 4]), [1, 2, 3, 4]);
assert.deepEqual(drainByPosition([]), []);
assert.deepEqual(drainByPosition(['x']), ['x']);
console.log('Solution 34 improved: all tests passed');
```

**Trade-offs:** Keeping the front as an index means nothing slides, so draining costs `O(n)` and moves 0 items. The price is that removed items stay in memory until the whole array is discarded.

### Solution 35: Spend Memory to Save Time

```js
const assert = require('node:assert/strict');

function duplicateWorkCompared(items) {
  let nestedComparisons = 0;
  let found = false;
  for (let first = 0; first < items.length && !found; first += 1) {
    for (let second = first + 1; second < items.length && !found; second += 1) {
      nestedComparisons += 1;
      if (items[first] === items[second]) found = true;
    }
  }

  let setSteps = 0;
  const seen = new Set();
  for (const item of items) {
    setSteps += 1; // asking has(item)
    if (seen.has(item)) break;
    seen.add(item);
    setSteps += 1; // doing add(item)
  }
  return { nestedComparisons, setSteps };
}

assert.deepEqual(duplicateWorkCompared([1, 2, 3, 4]), { nestedComparisons: 6, setSteps: 8 });
assert.deepEqual(duplicateWorkCompared([1, 2, 3, 1]), { nestedComparisons: 3, setSteps: 7 });
assert.deepEqual(duplicateWorkCompared([7, 7]), { nestedComparisons: 1, setSteps: 3 });
assert.deepEqual(duplicateWorkCompared([]), { nestedComparisons: 0, setSteps: 0 });
assert.deepEqual(duplicateWorkCompared([5]), { nestedComparisons: 0, setSteps: 2 }); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Two ways to answer "is there a duplicate?". The nested check keeps no extra memory but compares pairs, so its worst case is `n(n - 1)/2` comparisons. The `Set` check remembers every item seen, so each item costs two steps, but the total is about `2n`. Both stop at the first duplicate, so a duplicate near the start makes both cheap. The counts show the trade: for small inputs the nested check can be cheaper, and for large inputs the `Set` wins by a wide margin at the price of `O(n)` memory.

**Dry run:** `[1, 2, 3, 1]`.

| Method | Work | Count |
|---|---|---|
| nested | compare 1 with 2, 3, then 1 (match) | 3 |
| set | 1: `has` + `add` (2); 2: 2; 3: 2; second 1: `has` finds it (1) | 7 |

**Time complexity:** nested O(n²) worst case; Set O(n) on average. Here `n` is the number of items.

**Space complexity:** nested O(1) auxiliary; Set O(n) auxiliary.

**Edge cases:** An empty list needs no work. A single item still costs the `Set` two steps (`has` and `add`), while nested needs none.

**Additional test:** `duplicateWorkCompared([5])` is `{ nestedComparisons: 0, setSteps: 2 }` (also asserted above).

### Solution 36: Calls Versus Depth

```js
const assert = require('node:assert/strict');

function fibCallsAndDepth(n) {
  const tracker = { calls: 0, open: 0, deepest: 0 };

  function fib(k) {
    tracker.calls += 1;
    tracker.open += 1;
    tracker.deepest = Math.max(tracker.deepest, tracker.open);
    const value = k < 2 ? k : fib(k - 1) + fib(k - 2);
    tracker.open -= 1;
    return value;
  }

  fib(n);
  return { calls: tracker.calls, deepest: tracker.deepest };
}

assert.deepEqual(fibCallsAndDepth(0), { calls: 1, deepest: 1 });
assert.deepEqual(fibCallsAndDepth(1), { calls: 1, deepest: 1 });
assert.deepEqual(fibCallsAndDepth(2), { calls: 3, deepest: 2 });
assert.deepEqual(fibCallsAndDepth(5), { calls: 15, deepest: 5 });
assert.deepEqual(fibCallsAndDepth(10), { calls: 177, deepest: 10 });
assert.deepEqual(fibCallsAndDepth(20), { calls: 21891, deepest: 20 }); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** The tracker counts every entry into `fib` (time) and keeps the largest number of calls that are open at once (stack space). `fib(k - 1)` finishes completely before `fib(k - 2)` starts, so only one chain of calls from the top to a leaf is ever open, and its length is at most `n`. Yet the call tree has about `1.6^n` nodes. Fibonacci is therefore exponential in time and linear in auxiliary space, a good reminder that time and space are separate questions.

**Dry run:** `fibCallsAndDepth(2)`.

| Event | `calls` | `open` | `deepest` |
|---|---|---|---|
| enter `fib(2)` | 1 | 1 | 1 |
| enter `fib(1)` | 2 | 2 | 2 |
| leave `fib(1)` | 2 | 1 | 2 |
| enter `fib(0)` | 3 | 2 | 2 |
| leave `fib(0)` | 3 | 1 | 2 |
| leave `fib(2)` | 3 | 0 | 2 |

**Time complexity:** exponential: about `O(1.6^n)`, usually stated as `O(2^n)` since it is bounded by it. Here `n` is the argument.

**Space complexity:** O(n) auxiliary, for the stack of at most `n` open calls.

**Edge cases:** `fib(0)` and `fib(1)` make one call each and reach depth 1. The calls obey `calls(n) = 2 × fib(n + 1) - 1`.

**Additional test:** `fibCallsAndDepth(20)` is `{ calls: 21891, deepest: 20 }` (also asserted above).

### Solution 37: Time Class of a Snippet

```js
const assert = require('node:assert/strict');

function labelFor(powerOfN, powerOfLog) {
  const parts = [];
  if (powerOfN === 1) parts.push('n');
  else if (powerOfN > 1) parts.push('n^' + powerOfN);
  if (powerOfLog === 1) parts.push('log n');
  else if (powerOfLog > 1) parts.push('log^' + powerOfLog + ' n');
  if (parts.length === 0) parts.push('1');
  return 'O(' + parts.join(' ') + ')';
}

function exponentsOfSequence(nodes) {
  let bestPower = 0;
  let bestLog = 0;
  for (const node of nodes) {
    let power = 0;
    let logPower = 0;
    if (node.type === 'loop') {
      const inner = exponentsOfSequence(node.body);
      power = inner.power + (node.size === 'n' ? 1 : 0);
      logPower = inner.logPower + (node.size === 'log n' ? 1 : 0);
    }
    if (power > bestPower || (power === bestPower && logPower > bestLog)) {
      bestPower = power;
      bestLog = logPower;
    }
  }
  return { power: bestPower, logPower: bestLog };
}

function timeClassOfSnippet(snippet) {
  const { power, logPower } = exponentsOfSequence(snippet);
  return labelFor(power, logPower);
}

const step = { type: 'step' };
const loopN = (body) => ({ type: 'loop', size: 'n', body });
const loopLog = (body) => ({ type: 'loop', size: 'log n', body });

assert.equal(timeClassOfSnippet([step]), 'O(1)');
assert.equal(timeClassOfSnippet([]), 'O(1)');
assert.equal(timeClassOfSnippet([loopN([step])]), 'O(n)');
assert.equal(timeClassOfSnippet([loopN([loopN([step])])]), 'O(n^2)');
assert.equal(timeClassOfSnippet([loopN([loopLog([step])])]), 'O(n log n)');
assert.equal(timeClassOfSnippet([loopN([step]), loopLog([step])]), 'O(n)');
assert.equal(timeClassOfSnippet([loopN([step]), loopN([loopN([step])])]), 'O(n^2)');
assert.equal(timeClassOfSnippet([loopLog([loopLog([step])])]), 'O(log^2 n)');
assert.equal(timeClassOfSnippet([loopN([loopN([loopLog([step])])])]), 'O(n^2 log n)');
assert.equal(timeClassOfSnippet([loopN([])]), 'O(n)'); // additional test: an empty body still loops
console.log('Solution 37: all tests passed');
```

**Approach:** Describe each class by the pair (power of `n`, power of `log n`). A `step` is `(0, 0)`. A loop first works out its body's pair with the same function (that is the recursion), then adds 1 to the `n` power for a size of `n` or 1 to the `log` power for a size of `log n`. This is the "blocks inside a loop multiply" rule, because multiplying classes adds their powers. Nodes in a sequence add, so we keep the largest pair, comparing the `n` power first and then the `log` power.

**Dry run:** `[loopN([loopLog([step])])]`.

| Call | Node | Body's pair | This node's pair |
|---|---|---|---|
| inner call on `[step]` | `step` | | (0, 0) |
| call on `[loopLog([step])]` | loop of `log n` | (0, 0) | (0, 1) |
| outer call on the snippet | loop of `n` | (0, 1) | (1, 1) |

The pair (1, 1) becomes `'O(n log n)'`.

**Time complexity:** O(s), where `s` is the number of nodes in the description (each node is visited once).

**Space complexity:** O(d) auxiliary for the recursion, where `d` is the nesting depth (at most 4 here).

**Edge cases:** An empty snippet has no nodes, so the start pair (0, 0) stays: `'O(1)'`. A loop with an empty body still contributes its own size. Two loops in a row do not multiply.

**Additional test:** `[loopN([])]` is `'O(n)'` (also asserted above).

### Solution 38: Space From an Allocation List

```js
const assert = require('node:assert/strict');

const POSITION_OF_SIZE = { '1': 0, 'log n': 1, n: 2, 'n^2': 3 };
const LABEL_AT_POSITION = ['O(1)', 'O(log n)', 'O(n)', 'O(n^2)'];

function spaceReportFromAllocations(allocations) {
  let largestAll = 0;
  let largestWorking = 0;
  for (const allocation of allocations) {
    const position = POSITION_OF_SIZE[allocation.cells];
    if (position > largestAll) {
      largestAll = position;
    }
    if (allocation.role === 'working' && position > largestWorking) {
      largestWorking = position;
    }
  }
  return {
    auxiliary: LABEL_AT_POSITION[largestWorking],
    total: LABEL_AT_POSITION[largestAll],
  };
}

assert.deepEqual(
  spaceReportFromAllocations([{ role: 'input', cells: 'n' }, { role: 'working', cells: '1' }]),
  { auxiliary: 'O(1)', total: 'O(n)' }
);
assert.deepEqual(
  spaceReportFromAllocations([
    { role: 'input', cells: 'n' },
    { role: 'working', cells: 'n' },
    { role: 'output', cells: 'n' },
  ]),
  { auxiliary: 'O(n)', total: 'O(n)' }
);
assert.deepEqual(spaceReportFromAllocations([{ role: 'output', cells: 'n^2' }]), { auxiliary: 'O(1)', total: 'O(n^2)' });
assert.deepEqual(spaceReportFromAllocations([]), { auxiliary: 'O(1)', total: 'O(1)' });
assert.deepEqual(
  spaceReportFromAllocations([{ role: 'input', cells: 'n' }, { role: 'working', cells: 'log n' }]),
  { auxiliary: 'O(log n)', total: 'O(n)' }
); // additional test: a halving recursion's stack is O(log n)
console.log('Solution 38: all tests passed');
```

**Approach:** Turn each size word into a position on a short ladder (`'1'` is 0, `'n^2'` is 3), so "largest" becomes "highest position". One pass keeps two records: the highest position over everything (the total) and the highest over `'working'` allocations only (the auxiliary space). The inputs and outputs count towards the total but never towards the auxiliary space. Both records start at 0, the constant class.

**Dry run:** `[{ role: 'input', cells: 'n' }, { role: 'working', cells: 'log n' }]`.

| Allocation | `position` | `largestAll` after | `largestWorking` after |
|---|---|---|---|
| start | | 0 | 0 |
| input, `n` | 2 | 2 | 0 |
| working, `log n` | 1 | 2 | 1 |

Result: auxiliary `LABEL_AT_POSITION[1]` is `'O(log n)'`, total `LABEL_AT_POSITION[2]` is `'O(n)'`.

**Time complexity:** O(k) for `k` allocations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With no allocations both answers are `'O(1)'`. Only an output (no working memory) still has `O(1)` auxiliary space.

**Additional test:** A working allocation of `log n` next to an `n`-cell input gives auxiliary `'O(log n)'` and total `'O(n)'` (also asserted above).

### Solution 39: When Sorting First Pays Off

```js
const assert = require('node:assert/strict');

function queriesBeforeSortingPays(n) {
  let levels = 0; // L: how many halvings (rounding up) until the size reaches 1
  let size = n;
  while (size > 1) {
    size = Math.ceil(size / 2);
    levels += 1;
  }

  let queries = 1;
  while (n * levels + queries * levels >= queries * n) {
    queries += 1;
  }
  return queries;
}

assert.equal(queriesBeforeSortingPays(2), 3);
assert.equal(queriesBeforeSortingPays(8), 5);
assert.equal(queriesBeforeSortingPays(1024), 11);
assert.equal(queriesBeforeSortingPays(1000000), 21);
assert.equal(queriesBeforeSortingPays(3), 7); // additional test: L = 2, so 6 + 2q < 3q needs q > 6
console.log('Solution 39: all tests passed');
```

**Approach:** Plan Scan costs `n` per question. Plan SortFirst pays `n × L` once, then only `L` per question. Each question saves `n - L` steps, and the up-front cost is `n × L`, so the break-even is near `q = n × L / (n - L)`, just over `L`. The loop finds it by trying `q = 1, 2, ...` until sorting first is strictly cheaper. This is the precomputation idea behind many optimisations: pay once so that every later question is cheap.

**Dry run:** `queriesBeforeSortingPays(8)` with `L = 3`.

| `q` | Scan: `q * 8` | SortFirst: `24 + 3q` | `SortFirst >= Scan`? |
|---|---|---|---|
| 1 | 8 | 27 | yes, keep going |
| 2 | 16 | 30 | yes |
| 3 | 24 | 33 | yes |
| 4 | 32 | 36 | yes |
| 5 | 40 | 39 | no, return 5 |

**Time complexity:** O(log n + q) for the answer `q`, which is only slightly more than `log n`. Here `n` is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n = 2`, `L = 1`, so sorting first has a cost of `2 + q` against `2q`, and wins from `q = 3` (a tie at 2). The comparison must be strict.

**Additional test:** `queriesBeforeSortingPays(3)` is `7` (also asserted above).

### Solution 40: Trust the Largest Sizes

```js
const assert = require('node:assert/strict');

function classFromPair(earlierRow, laterRow) {
  const ratio = laterRow.steps / earlierRow.steps;
  if (ratio === 1) return 'O(1)';
  if (ratio < 1.5) return 'O(log n)';
  if (ratio < 2.1) return 'O(n)';
  if (ratio < 3) return 'O(n log n)';
  if (ratio < 6) return 'O(n^2)';
  return 'O(n^3)';
}

function classifyFromSizeTable(rows) {
  if (rows.length < 2) {
    return null;
  }
  const small = classFromPair(rows[0], rows[1]);
  const large = classFromPair(rows[rows.length - 2], rows[rows.length - 1]);
  return { small, large, agree: small === large };
}

const linearWithSetup = [
  { n: 10, steps: 70 },
  { n: 20, steps: 90 },
  { n: 40, steps: 130 },
  { n: 80, steps: 210 },
];
assert.deepEqual(classifyFromSizeTable(linearWithSetup), { small: 'O(log n)', large: 'O(n)', agree: false });
const pureQuadratic = [
  { n: 10, steps: 100 },
  { n: 20, steps: 400 },
  { n: 40, steps: 1600 },
  { n: 80, steps: 6400 },
];
assert.deepEqual(classifyFromSizeTable(pureQuadratic), { small: 'O(n^2)', large: 'O(n^2)', agree: true });
assert.equal(classifyFromSizeTable([{ n: 10, steps: 70 }]), null);
assert.equal(classifyFromSizeTable([]), null);
assert.deepEqual(classifyFromSizeTable([{ n: 8, steps: 24 }, { n: 16, steps: 64 }]), {
  small: 'O(n log n)',
  large: 'O(n log n)',
  agree: true,
}); // additional test: two rows use the same pair twice
console.log('Solution 40: all tests passed');
```

**Approach:** The doubling bands assume lower-order terms have faded. At small `n` they have not, so the first pair of rows can name a wrong class. The last pair is at the largest sizes, where the dominant term is closest to the whole story. Reporting both, plus whether they agree, shows when the table is still "settling". If they disagree, measure larger sizes before trusting a class.

**Dry run:** `2n + 50` rows `70, 90, 130, 210`.

| Pair | Ratio | Band | Label |
|---|---|---|---|
| first two rows (`70`, `90`) | 90 / 70 = 1.29 | below 1.5 | `'O(log n)'` |
| last two rows (`130`, `210`) | 210 / 130 = 1.62 | 1.5 up to 2.1 | `'O(n)'` |

The labels differ, so `agree` is `false`.

**Time complexity:** O(1). Two ratio computations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two rows cannot give a ratio, so the result is `null`. With exactly two rows the first and last pairs are the same pair.

**Additional test:** Two rows give the same label for `small` and `large` (also asserted above).

### Solution 41: Spot Exponential or Factorial

```js
const assert = require('node:assert/strict');

function growthFromConsecutiveCounts(counts) {
  if (counts.length < 3) {
    return null;
  }
  let allEqual = true;
  let allRising = true;
  for (let index = 0; index + 2 < counts.length; index += 1) {
    const a = counts[index];
    const b = counts[index + 1];
    const c = counts[index + 2];
    if (a * c !== b * b) allEqual = false; // c / b is not equal to b / a
    if (a * c <= b * b) allRising = false; // c / b is not bigger than b / a
  }
  if (allEqual && counts[1] > counts[0]) return 'O(2^n)';
  if (allRising) return 'O(n!)';
  return 'polynomial';
}

assert.equal(growthFromConsecutiveCounts([2, 4, 8, 16, 32]), 'O(2^n)');
assert.equal(growthFromConsecutiveCounts([1, 2, 6, 24, 120]), 'O(n!)');
assert.equal(growthFromConsecutiveCounts([1, 4, 9, 16, 25]), 'polynomial');
assert.equal(growthFromConsecutiveCounts([3, 9]), null);
assert.equal(growthFromConsecutiveCounts([3, 9, 27, 81]), 'O(2^n)');
assert.equal(growthFromConsecutiveCounts([5, 5, 5, 5]), 'polynomial');
assert.equal(growthFromConsecutiveCounts([1, 8, 27, 64, 125]), 'polynomial'); // additional test: n cubed
console.log('Solution 41: all tests passed');
```

**Approach:** For positive numbers `a, b, c`, the ratio `c / b` equals `b / a` exactly when `a × c = b × b`, and `c / b` exceeds `b / a` exactly when `a × c > b × b`. That lets us compare ratios with whole-number multiplication and no rounding. A sequence whose ratio never changes (and is above 1) is a geometric sequence, which is exponential. One whose ratio keeps rising grows faster than any exponential, such as `n!`. Anything else, where ratios fall toward 1, is polynomial, as for `n²`, `n³` or a constant.

**Dry run:** `[1, 2, 6, 24]`.

| `index` | `a, b, c` | `a * c` | `b * b` | `allEqual` | `allRising` |
|---|---|---|---|---|---|
| start | | | | true | true |
| 0 | 1, 2, 6 | 6 | 4 | false (6 is not 4) | true (6 > 4) |
| 1 | 2, 6, 24 | 48 | 36 | false | true (48 > 36) |

After the loop `allEqual` is `false` and `allRising` is `true`, so the answer is `'O(n!)'`.

**Time complexity:** O(k) for `k` counts.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than three counts give `null`. A constant sequence has equal ratios (all 1), but because the ratio is not above 1 it is `'polynomial'`. The input is assumed to come from one pure formula, because a blend of several terms can mix the patterns.

**Additional test:** `[1, 8, 27, 64, 125]` (cubes) is `'polynomial'` (also asserted above).

### Solution 42: First Failure of a Witness

```js
const assert = require('node:assert/strict');

function firstWitnessFailure(f, g, c, n0, limit) {
  for (let n = n0; n <= limit; n += 1) {
    if (f(n) > c * g(n)) {
      return n;
    }
  }
  return -1;
}

assert.equal(firstWitnessFailure((n) => 3 * n + 10, (n) => n, 4, 1, 100), 1);
assert.equal(firstWitnessFailure((n) => 3 * n + 10, (n) => n, 4, 10, 100000), -1);
assert.equal(firstWitnessFailure((n) => n * n, (n) => n, 1000, 1, 5000), 1001);
assert.equal(firstWitnessFailure((n) => n, (n) => n * n, 1, 1, 100), -1);
assert.equal(firstWitnessFailure((n) => n * n, (n) => n, 1000, 1, 1000), -1); // additional test: evidence, not proof
console.log('Solution 42: all tests passed');
```

**Approach:** The definition says `f(n) <= c × g(n)` for **all** `n >= n0`. A computer can only check a finite range, so we scan `n0` to `limit` and report the first size that breaks the inequality. A break shows the proposed witness is wrong (or that `f` is not `O(g)` at all). No break shows only that the witness works up to `limit`, which is evidence. The last test shows why: `n²` passes against `1000 × n` up to 1000 and fails right after.

**Dry run:** `firstWitnessFailure((n) => 3 * n + 10, (n) => n, 4, 1, 100)`.

| `n` | `f(n)` | `4 * g(n)` | Fails (`f > 4g`)? |
|---|---|---|---|
| 1 | 13 | 4 | yes, return 1 |

With `n0 = 10` the first check is `40 > 40`, which is false, and every later size also holds, so the result is `-1`.

**Time complexity:** O(limit - n0) calls to `f` and `g`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A tie (`f(n) = c × g(n)`) is not a failure, because the definition uses `<=`. A fast-growing `f` can pass for many sizes and still fail later.

**Additional test:** `n²` against `1000 × n` over `1..1000` gives `-1` (also asserted above), while the same check to 5000 fails at 1001.

### Solution 43: Smallest Witness Constant

```js
const assert = require('node:assert/strict');

function smallestWitnessConstant(f, g, n0, limit) {
  let c = 1;
  for (let n = n0; n <= limit; n += 1) {
    const need = Math.ceil(f(n) / g(n));
    if (need > c) {
      c = need;
    }
  }
  return c;
}

assert.equal(smallestWitnessConstant((n) => 3 * n + 10, (n) => n, 10, 1000), 4);
assert.equal(smallestWitnessConstant((n) => n * n + 5 * n + 100, (n) => n * n, 1, 100), 106);
assert.equal(smallestWitnessConstant((n) => n * n + 5 * n + 100, (n) => n * n, 10, 1000), 3);
assert.equal(smallestWitnessConstant((n) => n, (n) => n * n, 1, 100), 1);
assert.equal(smallestWitnessConstant((n) => 7, (n) => 1, 1, 50), 7); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** At one size `n`, `f(n) <= c × g(n)` holds exactly when `c >= f(n) / g(n)`. The least whole `c` is that ratio rounded up with `Math.ceil`. The constant must work for **every** size from `n0` to `limit`, so it is the largest of these requirements, and never below 1. Moving `n0` later removes the early sizes, where lower-order terms are most harmful, and can shrink the answer a lot: from 106 down to 3 for `n² + 5n + 100`.

**Dry run:** `smallestWitnessConstant((n) => 3 * n + 10, (n) => n, 10, 1000)` (first sizes).

| `n` | `f(n) / g(n)` | `need` | `c` after |
|---|---|---|---|
| start | | | 1 |
| 10 | 40 / 10 = 4 | 4 | 4 |
| 11 | 43 / 11 = 3.91 | 4 | 4 |
| 12 | 46 / 12 = 3.83 | 4 | 4 |
| ... | falling toward 3 | 4 | 4 |

After size 1000 the constant is still 4.

**Time complexity:** O(limit - n0) calls to `f` and `g`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `f(n) <= g(n)` everywhere, every need is 1 or less and `c` stays at 1. A constant function against a constant `g` of 1 needs exactly its own value. This checks the range only, so it is evidence rather than a proof.

**Additional test:** `smallestWitnessConstant((n) => 7, (n) => 1, 1, 50)` is `7` (also asserted above).

### Solution 44: Worst Running Average

```js
const assert = require('node:assert/strict');

function worstRunningAverage(pushCount) {
  let length = 0;
  let capacity = 1;
  let total = 0;
  let worst = 0;
  for (let push = 1; push <= pushCount; push += 1) {
    let cost = 1;
    if (length === capacity) {
      cost += length; // copy every item into the bigger block
      capacity *= 2;
    }
    length += 1;
    total += cost;
    if (total / push > worst) {
      worst = total / push;
    }
  }
  return worst;
}

assert.equal(worstRunningAverage(1), 1);
assert.equal(worstRunningAverage(2), 1.5);
assert.equal(worstRunningAverage(5), 2.4);
assert.equal(worstRunningAverage(9), 24 / 9);
assert.equal(worstRunningAverage(1000), 1536 / 513); // the worst point is right after push 513
assert.equal(worstRunningAverage(100000) < 3, true); // additional test: never reaches 3
console.log('Solution 44: all tests passed');
```

**Approach:** Simulate the model and keep the total cost so far. After each push the average is `total / push`, and we remember the largest. The average peaks right after each resize push (the expensive ones, at pushes 2, 3, 5, 9, 17, ...) and then falls while cheap pushes dilute it. The peaks are `3 × 2^k / (2^k + 1)`, which climb toward 3 but never reach it. That bound of 3 is what "amortized `O(1)`" means numerically.

**Dry run:** `worstRunningAverage(5)`.

| `push` | `cost` | `total` | `total / push` | `worst` |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 (copies 1) | 3 | 1.5 | 1.5 |
| 3 | 3 (copies 2) | 6 | 2 | 2 |
| 4 | 1 | 7 | 1.75 | 2 |
| 5 | 5 (copies 4) | 12 | 2.4 | 2.4 |

**Time complexity:** O(n), where `n` is `pushCount`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With one push the average is 1. The worst average is always reached right after a resize push, never in a stretch of cheap pushes.

**Additional test:** For 100,000 pushes the worst running average is below 3 (also asserted above).

### Solution 45: Does a Charge of Three Cover Every Resize

```js
const assert = require('node:assert/strict');

function chargeCoversResizes(pushCount, chargePerPush) {
  let bank = 0;
  let length = 0;
  let capacity = 1;
  for (let push = 1; push <= pushCount; push += 1) {
    let cost = 1;
    if (length === capacity) {
      cost += length;
      capacity *= 2;
    }
    length += 1;
    bank = bank + chargePerPush - cost;
    if (bank < 0) {
      return false;
    }
  }
  return true;
}

assert.equal(chargeCoversResizes(1000, 3), true);
assert.equal(chargeCoversResizes(1000, 2), false);
assert.equal(chargeCoversResizes(4, 2), true);
assert.equal(chargeCoversResizes(5, 2), false);
assert.equal(chargeCoversResizes(1, 1), true);
assert.equal(chargeCoversResizes(2, 1), false);
assert.equal(chargeCoversResizes(0, 0), true);
assert.equal(chargeCoversResizes(100000, 3), true); // additional test: three always covers it
console.log('Solution 45: all tests passed');
```

**Approach:** Each push deposits its charge, then withdraws its real cost. If the balance never drops below zero, the fixed charge is enough to pay for all the copying, which is the definition of an amortized cost per push. With doubling, a charge of 3 works for a reason you can see: 1 coin pays for the push itself, and 2 coins are saved. By the time the array is full again, the `n / 2` pushes since the last resize have saved `n` coins, exactly enough to copy `n` items.

**Dry run:** `chargeCoversResizes(5, 2)`.

| `push` | Real `cost` | `bank` after (`bank + 2 - cost`) |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 3 | 0 |
| 4 | 1 | 1 |
| 5 | 5 | -2, below 0, return `false` |

**Time complexity:** O(n), where `n` is `pushCount`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero pushes always pass. A charge of 1 fails at the second push, because push 2 costs 2. The bank is checked after every push, because a late dip below zero means the charge was too small at that moment.

**Additional test:** `chargeCoversResizes(100000, 3)` is `true` (also asserted above).

### Solution 46: Flips of a Binary Counter

```js
const assert = require('node:assert/strict');

function counterFlips(incrementCount) {
  const bits = []; // lowest bit first
  for (let position = 0; position < 32; position += 1) {
    bits.push(0);
  }

  let totalFlips = 0;
  let worstIncrement = 0;
  for (let increment = 1; increment <= incrementCount; increment += 1) {
    let flips = 0;
    let position = 0;
    while (bits[position] === 1) {
      bits[position] = 0; // a carry: this 1 becomes 0
      flips += 1;
      position += 1;
    }
    bits[position] = 1; // the first 0 becomes 1
    flips += 1;

    totalFlips += flips;
    if (flips > worstIncrement) {
      worstIncrement = flips;
    }
  }
  return { totalFlips, worstIncrement };
}

assert.deepEqual(counterFlips(4), { totalFlips: 7, worstIncrement: 3 });
assert.deepEqual(counterFlips(8), { totalFlips: 15, worstIncrement: 4 });
assert.deepEqual(counterFlips(1000), { totalFlips: 1994, worstIncrement: 10 });
assert.deepEqual(counterFlips(0), { totalFlips: 0, worstIncrement: 0 });
assert.deepEqual(counterFlips(1), { totalFlips: 1, worstIncrement: 1 });
assert.equal(counterFlips(100000).totalFlips < 2 * 100000, true); // additional test: under two flips per increment
console.log('Solution 46: all tests passed');
```

**Approach:** Simulate the counter exactly as described and count flips. One increment may flip many bits (going from 0111 to 1000 flips four), so the worst single increment costs `O(log n)`, where `n` is the number of increments. But the low bit flips on every increment, the next bit on every second one, the next on every fourth, and so on, so the total is `n + n/2 + n/4 + ...`, less than `2n`. Cheap increments pay for the rare expensive ones, so the amortized cost is `O(1)`. This is the same shape of argument as doubling the array: expensive steps become rarer in proportion to how expensive they are.

**Dry run:** `counterFlips(4)`, bits shown lowest first.

| Increment | Bits before | Flips (carries, then the final 1) | Bits after | `totalFlips` | `worstIncrement` |
|---|---|---|---|---|---|
| 1 | `0 0 0` | 0 carries + 1 | `1 0 0` | 1 | 1 |
| 2 | `1 0 0` | 1 carry + 1 | `0 1 0` | 3 | 2 |
| 3 | `0 1 0` | 0 carries + 1 | `1 1 0` | 4 | 2 |
| 4 | `1 1 0` | 2 carries + 1 | `0 0 1` | 7 | 3 |

**Time complexity:** O(n) in total for `n` increments, because the total flips are under `2n`, although a single increment can cost O(log n).

**Space complexity:** O(1) auxiliary. The 32 bits are a fixed-size array.

**Edge cases:** With no increments nothing flips. The first increment flips exactly one bit. Within the stated limit the counter never needs more than 17 bits.

**Additional test:** For 100,000 increments the total flips stay below 200,000 (also asserted above).

### Solution 47: Peak Memory of a Copying Recursion

```js
const assert = require('node:assert/strict');

function peakLiveCells(items) {
  const tracker = { live: 0, peak: 0 };

  function sumFrom(list) {
    if (list.length === 0) {
      return 0;
    }
    const rest = list.slice(1); // a brand-new array with all but the first item
    tracker.live += rest.length;
    tracker.peak = Math.max(tracker.peak, tracker.live);
    const total = list[0] + sumFrom(rest);
    tracker.live -= rest.length; // this call is finished, so rest can be discarded
    return total;
  }

  sumFrom(items);
  return tracker.peak;
}

assert.equal(peakLiveCells([1, 2, 3, 4]), 6);
assert.equal(peakLiveCells([9]), 0);
assert.equal(peakLiveCells([]), 0);
const hundred = [];
for (let value = 0; value < 100; value += 1) hundred.push(value);
assert.equal(peakLiveCells(hundred), 4950); // additional test: n(n-1)/2 for n = 100
assert.equal(peakLiveCells([5, 5]), 1);
console.log('Solution 47: all tests passed');
```

**Approach:** Each active call keeps its own `rest` alive until that call returns, and the calls are nested, so at the deepest point all the `rest` arrays exist together: lengths `n - 1, n - 2, ..., 0`. The tracker adds a `rest`'s length when it is created and subtracts it when its call returns, and `peak` records the highest total. The stack frames cost `O(n)` too, but the copies dominate: the memory is quadratic although the function looks like a simple linear recursion.

**Dry run:** `[1, 2, 3, 4]`.

| Call on `list` | `rest.length` | `live` after adding | `peak` |
|---|---|---|---|
| `[1, 2, 3, 4]` | 3 | 3 | 3 |
| `[2, 3, 4]` | 2 | 5 | 5 |
| `[3, 4]` | 1 | 6 | 6 |
| `[4]` | 0 | 6 | 6 |
| `[]` | (base case) | 6 | 6 |

As the calls return, `live` falls back to 0. The peak is 6.

**Time complexity:** O(n²), since each of the `n` calls copies up to `n` items with `slice`.

**Space complexity:** O(n²) peak auxiliary memory for the copies, plus O(n) for the stack frames.

**Edge cases:** An empty or one-item list creates no non-empty `rest`, so the peak is 0.

**Additional test:** 100 items give `100 × 99 / 2 = 4950` (also asserted above).

#### Improved approach: pass an index instead of copying

```js
const assert = require('node:assert/strict');

function sumFromIndex(items, index) {
  if (index === items.length) {
    return 0;
  }
  return items[index] + sumFromIndex(items, index + 1); // no copy: only a number changes
}

assert.equal(sumFromIndex([1, 2, 3, 4], 0), 10);
assert.equal(sumFromIndex([], 0), 0);
assert.equal(sumFromIndex([9], 0), 9);
console.log('Solution 47 improved: all tests passed');
```

**Trade-offs:** The index version creates no new arrays, so its auxiliary space is just the `O(n)` stack, and its time falls from `O(n²)` to `O(n)`. A loop would remove even the stack. The slicing version reads naturally ("the sum of the first item and the sum of the rest"), which is why the hidden cost is easy to miss.

### Solution 48: Build a Full Complexity Report

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
  'O(2^n)': 6,
  'O(n!)': 7,
};
const SIZE_PAIR = { '1': [0, 0], 'log n': [0, 1], n: [1, 0], 'n^2': [2, 0] };
const SPACE_LABELS = ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n^2)'];

function rankOfPair(power, logPower) {
  return power * 2 + logPower; // 0 to 4 in the order of SPACE_LABELS
}

function complexityReport(description) {
  let time = 'O(1)';
  for (const stage of description.stages) {
    if (LADDER_POSITION[stage] > LADDER_POSITION[time]) time = stage;
  }

  let workingRank = 0;
  let largestRank = 0;
  for (const allocation of description.allocations) {
    const [power, logPower] = SIZE_PAIR[allocation.cells];
    const rank = rankOfPair(power, logPower);
    if (rank > largestRank) largestRank = rank;
    if (allocation.role === 'working' && rank > workingRank) workingRank = rank;
  }

  let stackRank = 0;
  if (description.recursion !== null) {
    const [depthPower, depthLog] = SIZE_PAIR[description.recursion.depth];
    const [framePower, frameLog] = SIZE_PAIR[description.recursion.frameCells];
    stackRank = rankOfPair(depthPower + framePower, depthLog + frameLog);
  }

  const auxiliaryRank = Math.max(workingRank, stackRank);
  const totalRank = Math.max(largestRank, auxiliaryRank);
  return { time, auxiliarySpace: SPACE_LABELS[auxiliaryRank], totalSpace: SPACE_LABELS[totalRank] };
}

const copyAndSort = {
  stages: ['O(n)', 'O(n log n)'],
  allocations: [{ role: 'input', cells: 'n' }, { role: 'working', cells: 'n' }, { role: 'output', cells: 'n' }],
  recursion: null,
};
assert.deepEqual(complexityReport(copyAndSort), { time: 'O(n log n)', auxiliarySpace: 'O(n)', totalSpace: 'O(n)' });

const binarySearch = {
  stages: ['O(log n)'],
  allocations: [{ role: 'input', cells: 'n' }],
  recursion: { depth: 'log n', frameCells: '1' },
};
assert.deepEqual(complexityReport(binarySearch), { time: 'O(log n)', auxiliarySpace: 'O(log n)', totalSpace: 'O(n)' });
assert.deepEqual(complexityReport({ stages: [], allocations: [], recursion: null }), {
  time: 'O(1)',
  auxiliarySpace: 'O(1)',
  totalSpace: 'O(1)',
});

const bigFrames = { stages: ['O(n)'], allocations: [], recursion: { depth: 'n', frameCells: 'n' } };
assert.deepEqual(complexityReport(bigFrames), { time: 'O(n)', auxiliarySpace: 'O(n^2)', totalSpace: 'O(n^2)' }); // additional test
const inPlace = { stages: ['O(n)'], allocations: [{ role: 'input', cells: 'n' }], recursion: null };
assert.deepEqual(complexityReport(inPlace), { time: 'O(n)', auxiliarySpace: 'O(1)', totalSpace: 'O(n)' });
console.log('Solution 48: all tests passed');
```

**Approach:** Time is the largest stage, because stages run one after another. Space is trickier, so each size gets a pair (power of `n`, power of `log n`), and multiplying sizes adds the pairs. The recursion's stack space is `depth × frameCells`, which is a pair sum. A single number `power × 2 + logPower` orders the five possible space classes, so "largest" becomes `Math.max`. Auxiliary space takes only working allocations and the stack. Total space also takes the inputs and outputs.

**Dry run:** the binary-search description.

| Item | Pair | Rank |
|---|---|---|
| input, `n` | (1, 0) | 2 (counts for total only) |
| stack: depth `log n` times frame `1` | (0, 1) + (0, 0) = (0, 1) | 1 |

Auxiliary rank is `max(0, 1) = 1`, which is `'O(log n)'`. Total rank is `max(2, 1) = 2`, which is `'O(n)'`. Time is `'O(log n)'`, the only stage.

**Time complexity:** O(s + a) for `s` stages and `a` allocations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty description gives `'O(1)'` for all three. Input and output allocations never raise the auxiliary space. A recursion of `n` frames each holding `n` cells gives `'O(n^2)'`.

**Additional test:** `recursion: { depth: 'n', frameCells: 'n' }` gives auxiliary and total space `'O(n^2)'` (also asserted above).

### Solution 49: Rank Mystery Functions

```js
const assert = require('node:assert/strict');

const LADDER_POSITION = {
  'O(1)': 0,
  'O(log n)': 1,
  'O(n)': 2,
  'O(n log n)': 3,
  'O(n^2)': 4,
  'O(n^3)': 5,
};

function classOfStepFunction(stepFunction) {
  const ratio = stepFunction(2048) / stepFunction(1024);
  if (ratio === 1) return 'O(1)';
  if (ratio < 1.5) return 'O(log n)';
  if (ratio < 2.1) return 'O(n)';
  if (ratio < 3) return 'O(n log n)';
  if (ratio < 6) return 'O(n^2)';
  return 'O(n^3)';
}

function rankStepFunctions(namedFunctions) {
  const ranked = namedFunctions.map((entry) => ({
    name: entry.name,
    position: LADDER_POSITION[classOfStepFunction(entry.stepFunction)],
  }));
  ranked.sort((first, second) => first.position - second.position);
  return ranked.map((entry) => entry.name);
}

const mystery = [
  { name: 'scan', stepFunction: (n) => n + 3 },
  { name: 'lookup', stepFunction: (n) => 8 },
  { name: 'pairs', stepFunction: (n) => (n * (n - 1)) / 2 },
  { name: 'sortish', stepFunction: (n) => n * Math.floor(Math.log2(n)) },
];
assert.deepEqual(rankStepFunctions(mystery), ['lookup', 'scan', 'sortish', 'pairs']);
assert.deepEqual(rankStepFunctions([{ name: 'b', stepFunction: (n) => 2 * n }, { name: 'a', stepFunction: (n) => n }]), ['b', 'a']);
assert.deepEqual(rankStepFunctions([]), []);
assert.deepEqual(mystery.map((entry) => entry.name), ['scan', 'lookup', 'pairs', 'sortish']); // the input order is unchanged
assert.deepEqual(
  rankStepFunctions([{ name: 'cube', stepFunction: (n) => n ** 3 }, { name: 'log', stepFunction: (n) => Math.floor(Math.log2(n)) }]),
  ['log', 'cube']
); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** First classify each function from its ratio (the logic of Problem 26), then turn the class into a ladder position so that sorting is a number comparison. `map` builds a **new** array of small objects, so the caller's array is not reordered, and the sort on that new array is stable: equal positions keep their input order. Finally `map` pulls out the names.

**Dry run:** the `mystery` list.

| Name | Counts at 1024 and 2048 | Ratio | Class | Position |
|---|---|---|---|---|
| `scan` | 1027, 2051 | 1.9971 | `'O(n)'` | 2 |
| `lookup` | 8, 8 | 1 | `'O(1)'` | 0 |
| `pairs` | 523776, 2096128 | 4.0019 | `'O(n^2)'` | 4 |
| `sortish` | 10240, 22528 | 2.2 | `'O(n log n)'` | 3 |

Sorted by position: `lookup` (0), `scan` (2), `sortish` (3), `pairs` (4).

**Time complexity:** O(k log k) for `k` functions, plus the cost of calling each function twice.

**Space complexity:** O(k) auxiliary for the ranked array and the output.

**Edge cases:** An empty array gives an empty array. Two functions in the same class stay in their original order because `sort` is stable.

**Additional test:** a cubic and a logarithmic function come out as `['log', 'cube']` (also asserted above).

### Solution 50: Pick the Cheapest Plan Under a Memory Cap

```js
const assert = require('node:assert/strict');

function stepsOfClass(className, n) {
  switch (className) {
    case 'O(1)':
      return 1;
    case 'O(log n)':
      return Math.log2(n);
    case 'O(n)':
      return n;
    case 'O(n log n)':
      return n * Math.log2(n);
    case 'O(n^2)':
      return n ** 2;
    case 'O(n^3)':
      return n ** 3;
    default:
      throw new Error('Unknown class: ' + className);
  }
}

function pickCheapestPlan(plans, n, memoryCap) {
  let bestName = null;
  let bestCost = Infinity;
  for (const plan of plans) {
    const memory = stepsOfClass(plan.spaceClass, n);
    const cost = plan.constant * stepsOfClass(plan.timeClass, n);
    if (memory <= memoryCap && cost < bestCost) {
      bestName = plan.name;
      bestCost = cost;
    }
  }
  return bestName;
}

const brute = { name: 'brute', timeClass: 'O(n^2)', constant: 1, spaceClass: 'O(1)' };
const hashed = { name: 'hashed', timeClass: 'O(n)', constant: 5, spaceClass: 'O(n)' };
const sorted = { name: 'sorted', timeClass: 'O(n log n)', constant: 2, spaceClass: 'O(1)' };
assert.equal(pickCheapestPlan([brute, hashed, sorted], 1024, 5000), 'hashed');
assert.equal(pickCheapestPlan([brute, hashed, sorted], 1024, 100), 'sorted');
assert.equal(pickCheapestPlan([brute, hashed, sorted], 1024, 0), null);
assert.equal(pickCheapestPlan([], 1024, 100), null);
assert.equal(pickCheapestPlan([brute, hashed, sorted], 4, 100), 'brute'); // additional test: at n = 4 the constants decide
console.log('Solution 50: all tests passed');
```

**Approach:** Combine everything: evaluate each plan's time cost (constant times the class formula) and memory (the space class formula), skip plans whose memory exceeds the cap, and keep the cheapest of the rest. The strict `<` keeps the first-listed plan on a tie. The last test shows the lesson's warning: at `n = 4` the "worse" class `brute` (cost 16) beats `hashed` (cost 20) and `sorted` (cost 16, a tie broken by list order) because constants dominate at tiny sizes.

**Dry run:** `pickCheapestPlan([brute, hashed, sorted], 1024, 100)`.

| Plan | Cost | Memory | Memory `<= 100`? | Best after |
|---|---|---|---|---|
| `brute` | `1 × 1024²` = 1,048,576 | 1 | yes | `brute` (1,048,576) |
| `hashed` | `5 × 1024` = 5,120 | 1,024 | no, skipped | `brute` |
| `sorted` | `2 × 1024 × 10` = 20,480 | 1 | yes | `sorted` (20,480 is lower) |

**Time complexity:** O(p) for `p` plans, with a constant amount of work per plan (each formula takes O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No plans, or none that fit, gives `null`. A memory of exactly the cap is allowed (`<=`). Ties keep the earlier plan.

**Additional test:** At `n = 4`, `brute` costs 16, `hashed` costs 20 and `sorted` costs `2 × 4 × 2 = 16`. `brute` and `sorted` tie, and `brute` is listed first (also asserted above).

