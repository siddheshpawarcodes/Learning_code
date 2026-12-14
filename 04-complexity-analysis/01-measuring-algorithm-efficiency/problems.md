# What an Algorithm Is and How to Measure Efficiency: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 4** · **Level 2**
> **Prerequisites:** [JavaScript Pitfalls That Affect Coding Challenges](../../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Add a counter to a loop, a nested loop, a recursive function or a callback so that it counts one named kind of step.
- Return an answer together with its step count, and keep that count honest (right place, fresh start, same rule everywhere).
- Build growth tables of `n` against steps and read them with the doubling test.
- Find the best, worst and exact average step counts of an algorithm by choosing and enumerating inputs.
- Compare two or more algorithms for the same problem fairly: same answers first, then step counts at several sizes.
- Explain why a stopwatch is unreliable and use a counter, or a "virtual clock", instead.

## The concept in brief

An **algorithm** is a precise, finite list of steps that turns an input into an output. Many algorithms solve the same problem, and they can differ enormously in work. To compare them without a stopwatch we pick one **basic step** (a comparison, an addition, a look at one item), add a **counter** that goes up whenever that step happens, and run the code on inputs of different sizes **n**. The table of `n` against steps is a **growth table**. The **doubling test** (what happens to the steps when `n` doubles?) tells the shape: stays the same, grows by one, doubles, becomes about four times as many, or explodes.

The steps can also depend on the input itself, not only on `n`: a linear search costs 1 step in the **best case**, `n` in the **worst case**, and `(n + 1) / 2` on **average** when every position is equally likely.

| When n doubles, the steps... | Plain words |
|---|---|
| stay the same | does not grow |
| go up by one | grows very slowly |
| double | grows in step with n |
| become about four times as many | grows with the square of n |
| multiply again and again | explodes |

## Syntax and important rules

There is no new syntax. Every counter in these problems follows the same shape:

```text
function measure(input) {
  let steps = 0;                // a fresh counter on every call
  for (each step of the algorithm) {
    steps += 1;                 // BEFORE any early return
    ...
  }
  return { result, steps };     // the answer and its cost together
}
```

1. **Say what `n` is and what one step is** before you count. Each problem states its rule: follow it exactly.
2. **Put `steps += 1` where the step happens**, before an early `return`, so the deciding step is counted.
3. **Start from zero on every call.** A counter declared outside a function leaks into the next call.
4. **Count the same step in every version** you compare.
5. **Build test inputs with loops.** No clocks and no random numbers: every count must repeat exactly.
6. **Complexity lines** in the solutions use plain growth words (the next topic introduces the official notation) and state what `n` is. "Auxiliary space" means extra memory beyond the input.

## Worked examples

### Worked Example 1: Count the Trips of a Skipping Loop

**Restate the task.** A loop starts at `0` and adds `stride` each time while the value is below `n`. Count how many times the body runs.

**Inputs and outputs.** Input: `n >= 0` and `stride >= 1` (whole numbers). Output: the number of trips.

**By hand.** `n = 10`, `stride = 3`: values `0, 3, 6, 9`, then 12 is not below 10. That is 4 trips. For `n = 20`: `0, 3, ..., 18` is 7 trips. Doubling `n` took 4 trips to 7: nearly double, so the growth is in step with `n`. A bigger stride makes the loop cheaper but does not change the shape.

**Pseudocode.**

```text
trips = 0
for value from 0 while value < n, adding stride each time:
    trips = trips + 1
return trips
```

**Code, with a test and its verified output.**

```js
function skipLoopTrips(n, stride) {
  let trips = 0;
  for (let value = 0; value < n; value += stride) {
    trips += 1;
  }
  return trips;
}

console.log(skipLoopTrips(10, 3), skipLoopTrips(20, 3), skipLoopTrips(0, 5), skipLoopTrips(1000, 1));
```

```output
4 7 0 1000
```

**Why it works, by trace.** For `(10, 3)`: value 0 (trip 1), 3 (trip 2), 6 (trip 3), 9 (trip 4), 12 fails `12 < 10`. The counter sits inside the loop body, so it counts exactly the passes. Steps grow in step with `n`, with about `n / stride` trips; auxiliary space is constant.

### Worked Example 2: Two Ways to Check a Palindrome

**Restate the task.** A palindrome reads the same forwards and backwards. Compare two algorithms by counting **characters copied or compared**. A: build the reversed text, then compare it with the original. B: compare mirror pairs (first with last, second with second-to-last, ...) and stop at the first mismatch.

**Inputs and outputs.** Input: `text`, a string. Output: `{ isPalindrome, steps }` for each algorithm.

**By hand.** `'racecar'` has 7 characters. A copies 7 and compares 7: 14 steps. B compares 3 mirror pairs: 3 steps. For `'abcdef'`, A copies 6 and compares once (`a` against `f`, a mismatch): 7 steps. B compares once: 1 step.

**Pseudocode.**

```text
A: steps = 0; reversed = ""
   for each character from the back: add it to reversed, steps = steps + 1
   for each position from the front: steps = steps + 1; if text and reversed differ, stop with false
   answer true
B: left = 0, right = last position
   while left < right: steps = steps + 1; if the characters differ, stop with false; move both inward
   answer true
```

**Code, with a test and its verified output.**

```js
function palindromeStepsByReversing(text) {
  let reversed = '';
  let steps = 0;
  for (let index = text.length - 1; index >= 0; index -= 1) {
    reversed += text[index];
    steps += 1;
  }
  for (let index = 0; index < text.length; index += 1) {
    steps += 1;
    if (text[index] !== reversed[index]) {
      return { isPalindrome: false, steps };
    }
  }
  return { isPalindrome: true, steps };
}

function palindromeStepsByMirrorPairs(text) {
  let left = 0;
  let right = text.length - 1;
  let steps = 0;
  while (left < right) {
    steps += 1;
    if (text[left] !== text[right]) {
      return { isPalindrome: false, steps };
    }
    left += 1;
    right -= 1;
  }
  return { isPalindrome: true, steps };
}

for (const text of ['racecar', 'abcdef', '']) {
  const a = palindromeStepsByReversing(text);
  const b = palindromeStepsByMirrorPairs(text);
  console.log(JSON.stringify(text), 'agree:', a.isPalindrome === b.isPalindrome, 'A:', a.steps, 'B:', b.steps);
}
```

```output
"racecar" agree: true A: 14 B: 3
"abcdef" agree: true A: 7 B: 1
"" agree: true A: 0 B: 0
```

**Why it works, by trace.** The `agree` column is the correctness test: both algorithms must give the same answer. B uses far fewer steps (3 against 14 for `'racecar'`), yet both grow in step with `n`: a smaller constant factor, the same shape. B needs no extra memory, while A builds a reversed copy that grows with `n`.

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea.
2. **Read the statement twice**, including the rule for what counts as one step. Check the `Example` block.
3. **Predict before you run.** Write the expected count on paper, then check it with code.
4. **Open hints one at a time.** Hint 3 gives the idea, never the finished code.
5. **Write your code in a separate file**, call it on the examples, and compare with the expected values. Tick the practice status boxes.
6. **Then read the solution.** Compare your counting rule, run the solution file, and read the growth words in the complexity lines.

Difficulty bands: problems 1 to 20 are **Beginner** (1 to 10 use one idea directly, 11 to 20 are variations and small reasoning steps), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium**. Solutions often return objects such as `{ result, steps }`, and tests compare them with `assert.deepEqual`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | Add Up With a Step Count | Beginner | Returning an answer together with its steps |
| 3 | Largest With Comparisons | Beginner | Counting one chosen kind of step |
| 4 | Count Every Match | Beginner | A scan with no early exit always costs n |
| 5 | Name the Case | Beginner | Labelling best, worst and middle cases |
| 6 | Worst Case by Trying Everything | Beginner | Finding a worst case by exhaustive trial |
| 7 | Steps Table for Sizes | Beginner | Building a growth table with a function argument |
| 8 | Does It Double | Beginner | The doubling test as a function |
| 9 | Build a Test Input of Size n | Beginner | Deterministic best-case and worst-case inputs |
| 10 | Test Your Prediction | Beginner | Checking a formula against real counts |
| 11 | Fix the Extra Pass | Beginner | Debugging a loop bound that adds a step |
| 12 | Fix the Misplaced Counter | Beginner | Debugging a counter placed after the early return |
| 13 | Forward or Backward | Beginner | Comparing two versions on the same input |
| 14 | Steps Per Item | Beginner | Reading a growth table as steps divided by n |
| 15 | What Is n Here | Beginner | n as a value versus n as a digit count |
| 16 | Characters Looked At | Beginner | Counting steps over a string |
| 17 | A Clock That Counts Steps | Beginner | A deterministic virtual clock |
| 18 | Multiply by Adding | Beginner | Cost that depends on an input's value |
| 19 | Two Counters, One Pass | Beginner | Counting two kinds of step at once |
| 20 | Fewer Additions | Beginner | Choosing which operand drives the loop |
| 21 | Average Steps for a Hit | Basic | An exact average by enumeration |
| 22 | Cost of Every Case | Basic | Best, worst and total over all inputs |
| 23 | Duplicates by Pairs | Basic | Nested loop with an early exit |
| 24 | Duplicates With a Set | Basic | Comparing two algorithms on one input |
| 25 | Sorted Check Cost | Basic | Best and worst arrangements of the same size |
| 26 | Grid Visits | Basic | Two size parameters, rows and columns |
| 27 | Spy on a Callback | Basic | Counting calls with a closure |
| 28 | Cost of a Pipeline | Basic | Counting callback calls across chained methods |
| 29 | Calls to Add a List | Basic | Counting recursive calls |
| 30 | Break-Even Size | Basic | Where a bigger constant stops mattering |
| 31 | Two Loops or One | Intermediate | Constant factors versus growth |
| 32 | Biggest Input You Can Afford | Intermediate | Turning a budget into a size |
| 33 | Growth Detective | Intermediate | Classifying a black box with the doubling test |
| 34 | Move to the Front | Intermediate | Optimising for repeated searches |
| 35 | Search Without the Bounds Check | Intermediate | Counting two kinds of check, a sentinel |
| 36 | Guess the Number: Count the Questions | Intermediate | Halving versus counting up |
| 37 | How Long Would a User Wait | Intermediate | Turning step counts into waiting verdicts |
| 38 | One More Level, Twice the Work | Intermediate | Counting calls in a branching recursion |
| 39 | Comparisons in a Merge | Intermediate | Two sizes, cost depends on how the lists interleave |
| 40 | Subtraction GCD Versus Remainder GCD | Intermediate | Same answer, very different step counts |
| 41 | Counting Divisions to Test a Prime | Medium | Trial division up to n versus up to its square root |
| 42 | Count the Hidden Scan | Medium | Counting work inside indexOf |
| 43 | Three Ways to Find a Pair | Medium | Three algorithms, one problem |
| 44 | Common Items: Two Sizes, Two Costs | Medium | Costs with two input sizes |
| 45 | Cost Report Table | Medium | Building a table for several algorithms |
| 46 | Best, Worst and Average by Brute Force | Medium | Enumerating every arrangement |
| 47 | Naive Text Search Cost | Medium | Building a worst-case input |
| 48 | Growing a Fixed Array | Medium | Total cost of a sequence of operations |
| 49 | Compare Algorithms Safely | Medium | Correctness before efficiency, in code |
| 50 | Count a Sort's Comparisons | Medium | Instrumenting code you did not write |

## Problems

### Problem 01: Pedometer for a Loop

- **Difficulty:** Beginner
- **Concepts:** counter variable, loop body, counting one step per pass
- **Problem description:** A pedometer counts steps without changing how you walk. Write `loopPedometer(n)` that runs a loop `for (let number = 1; number <= n; number += 1)` and returns how many times the loop body ran. Do not just return `n`: put a counter inside the loop and return the counter. This is the simplest instrumented function: the counter watches the loop and changes nothing else.
- **Input:** `n`, a whole number.
- **Output:** The number of times the loop body ran.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  loopPedometer(5)
  Output: 5
  Input:  loopPedometer(0)
  Output: 0
  ```

- **Explanation:** For `n = 5` the loop visits 1, 2, 3, 4, 5, so the body runs five times. For `n = 0` the condition `1 <= 0` is false at once and the body never runs.
- **Hints:**
  - **Hint 1:** Each pass of the loop is one step. What variable could remember how many passes have happened?
  - **Hint 2:** Declare the counter before the loop, starting at `0`, and increase it inside the loop.
  - **Hint 3:** `passes = 0`. For each number from 1 to `n`: `passes = passes + 1`. After the loop, return `passes`.
- **Starter code:**

  ```js
  function loopPedometer(n) {
    // TODO: add a counter inside the loop and return it
    for (let number = 1; number <= n; number += 1) {
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Add Up With a Step Count

- **Difficulty:** Beginner
- **Concepts:** returning an answer and its cost together, accumulator plus counter
- **Problem description:** Write `sumWithSteps(n)` that adds the numbers `1 + 2 + ... + n` one by one and returns an object `{ total, steps }`. The rule for one step: **one addition into the running total**. Returning both lets a test check the answer and the cost at the same time.
- **Input:** `n`, a whole number.
- **Output:** An object `{ total, steps }`.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sumWithSteps(4)
  Output: { total: 10, steps: 4 }
  Input:  sumWithSteps(0)
  Output: { total: 0, steps: 0 }
  ```

- **Explanation:** For `n = 4` the additions are `0 + 1`, `1 + 2`, `3 + 3`, `6 + 4`: four additions, total 10. With `n = 0` nothing is added.
- **Hints:**
  - **Hint 1:** You need two variables that change together: the running total and the counter.
  - **Hint 2:** Increase `steps` in the same place where you add to `total`.
  - **Hint 3:** `total = 0`, `steps = 0`. For each number from 1 to `n`: add it to `total` and add 1 to `steps`. Return both in an object.
- **Starter code:**

  ```js
  function sumWithSteps(n) {
    // TODO: return { total, steps } where steps counts the additions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Largest With Comparisons

- **Difficulty:** Beginner
- **Concepts:** choosing which step to count, comparisons, empty input
- **Problem description:** Write `largestWithComparisons(numbers)` that finds the largest number and returns `{ largest, comparisons }`. Start by taking the first number as the largest so far (no comparison needed for that). Then compare each remaining number with the largest so far. The rule for one step: **one comparison of a number with the largest so far**.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ largest, comparisons }`. For an empty array return `{ largest: null, comparisons: 0 }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  largestWithComparisons([3, 9, 4])
  Output: { largest: 9, comparisons: 2 }
  Input:  largestWithComparisons([7])
  Output: { largest: 7, comparisons: 0 }
  ```

- **Explanation:** For three numbers the first is taken for free, so only the second and third are compared: two comparisons. A single number needs none.
- **Hints:**
  - **Hint 1:** How many numbers are compared if the first one is the starting guess?
  - **Hint 2:** Handle the empty array before the loop, then start the loop at index `1`.
  - **Hint 3:** If empty, return null and 0. `largest = numbers[0]`. For each index from 1: `comparisons = comparisons + 1`; if the number is bigger than `largest`, replace `largest`.
- **Starter code:**

  ```js
  function largestWithComparisons(numbers) {
    // TODO: return { largest, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count Every Match

- **Difficulty:** Beginner
- **Concepts:** scan with no early exit, steps that do not depend on the data
- **Problem description:** A linear search can stop at the first match, but counting **every** match cannot. Write `countMatchesWithSteps(items, target)` that returns `{ count, steps }`: how many items equal `target`, and how many items were looked at. The rule for one step: **one look at one item**.
- **Input:** `items`, an array of numbers; `target`, a number.
- **Output:** `{ count, steps }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countMatchesWithSteps([4, 7, 4, 9, 4], 4)
  Output: { count: 3, steps: 5 }
  Input:  countMatchesWithSteps([1, 2], 9)
  Output: { count: 0, steps: 2 }
  ```

- **Explanation:** Every item must be examined to know the total number of matches, so the steps equal the length of the array whether the target appears often, once or never.
- **Hints:**
  - **Hint 1:** Can the loop ever stop early here? Why not?
  - **Hint 2:** Count one step on every pass, whether or not the item matches.
  - **Hint 3:** `count = 0`, `steps = 0`. For each item: `steps = steps + 1`; if it equals the target, `count = count + 1`. Return both.
- **Starter code:**

  ```js
  function countMatchesWithSteps(items, target) {
    // TODO: return { count, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Name the Case

- **Difficulty:** Beginner
- **Concepts:** best case, worst case, labelling a measurement
- **Problem description:** A linear search over `n` items looked at `steps` items. Write `nameTheCase(steps, n)` that labels the run: `'empty'` when there were no items (`n` is `0`), `'best'` when only one item was looked at, `'worst'` when every item was looked at, and `'middle'` otherwise. Check in that order, so a one-item list reports `'best'`.
- **Input:** `steps`, the number of looks; `n`, the number of items.
- **Output:** One of the strings `'empty'`, `'best'`, `'worst'`, `'middle'`.
- **Constraints:** `0 <= steps <= n <= 1000`, and `steps` is `0` only when `n` is `0`.
- **Example:**

  ```text
  Input:  nameTheCase(1, 8)
  Output: 'best'
  Input:  nameTheCase(8, 8)
  Output: 'worst'
  Input:  nameTheCase(5, 8)
  Output: 'middle'
  Input:  nameTheCase(0, 0)
  Output: 'empty'
  ```

- **Explanation:** One look means the target was first: the best case. Eight looks for eight items means the whole list was searched: the worst case. Five is in between.
- **Hints:**
  - **Hint 1:** What do the best case and worst case look like in numbers?
  - **Hint 2:** Compare `steps` with `1` and with `n`. Remember that `1` and `n` can be the same number.
  - **Hint 3:** If `n` is 0 answer 'empty'. Else if `steps` is 1 answer 'best'. Else if `steps` equals `n` answer 'worst'. Else 'middle'.
- **Starter code:**

  ```js
  function nameTheCase(steps, n) {
    // TODO: return 'empty', 'best', 'worst' or 'middle'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Worst Case by Trying Everything

- **Difficulty:** Beginner
- **Concepts:** worst case, trying every input, counted linear search
- **Problem description:** Write `worstCaseSearchSteps(items)` that **discovers** the worst case instead of assuming it. Search for every item of the array in turn, and also for one value that is not in the array, using a linear search that counts one step per item looked at (stopping at the first match). Return the largest number of steps any of those searches needed.
- **Input:** `items`, an array of distinct **positive** whole numbers. The value `0` is therefore never in the array and can be used as the missing target.
- **Output:** The largest step count over all the searches.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  worstCaseSearchSteps([5, 9, 2])
  Output: 3
  Input:  worstCaseSearchSteps([7])
  Output: 1
  Input:  worstCaseSearchSteps([])
  Output: 0
  ```

- **Explanation:** For `[5, 9, 2]` the searches cost 1 (for 5), 2 (for 9), 3 (for 2) and 3 (for the missing 0). The largest is 3, which is the length of the array. An empty array costs 0 steps.
- **Hints:**
  - **Hint 1:** You need a small counted search, and a loop that tries it with different targets.
  - **Hint 2:** Keep a `worst` variable that starts at 0 and is replaced whenever a search costs more.
  - **Hint 3:** Write a helper that returns the steps for one target (add 1 per item looked at, stop at the match). Try it for each item, then for target 0. Keep the largest result.
- **Starter code:**

  ```js
  function worstCaseSearchSteps(items) {
    // TODO: try every item and one missing target, return the largest step count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Steps Table for Sizes

- **Difficulty:** Beginner
- **Concepts:** growth table, passing a function as an argument
- **Problem description:** A growth table has one row per input size. Write `stepsTable(sizes, stepsFor)` where `sizes` is an array of input sizes and `stepsFor` is a function that takes a size `n` and returns the number of steps for it. Return an array of rows `{ n, steps }`, in the same order as `sizes`.
- **Input:** `sizes`, an array of whole numbers; `stepsFor`, a function from a number to a number.
- **Output:** An array of objects `{ n, steps }`.
- **Constraints:** `0 <= sizes.length <= 100`.
- **Example:**

  ```text
  Input:  stepsTable([1, 2, 3], (n) => n * 2)
  Output: [{ n: 1, steps: 2 }, { n: 2, steps: 4 }, { n: 3, steps: 6 }]
  Input:  stepsTable([], (n) => n)
  Output: []
  ```

- **Explanation:** For each size the function `stepsFor` is called once and its result is stored beside the size. An empty list of sizes gives an empty table.
- **Hints:**
  - **Hint 1:** `stepsFor` is a value you can call like any function: `stepsFor(n)`.
  - **Hint 2:** Build a new array and add one object per size.
  - **Hint 3:** `rows = []`. For each `n` in `sizes`: push `{ n, steps: stepsFor(n) }`. Return `rows`.
- **Starter code:**

  ```js
  function stepsTable(sizes, stepsFor) {
    // TODO: return one { n, steps } row per size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Does It Double

- **Difficulty:** Beginner
- **Concepts:** doubling test, ratios, naming a growth shape
- **Problem description:** Write `doublingWord(stepsAtN, stepsAtTwoN)` that applies the doubling test to two measurements: the steps at size `n` and the steps at size `2n`. Return `'same'` if the two numbers are equal, `'one more'` if the second is exactly one bigger, `'double'` if the second is between 1.8 and 2.2 times the first, `'quadruple'` if it is between 3.6 and 4.4 times the first, and `'other'` for anything else. Check the words in that order.
- **Input:** `stepsAtN`, `stepsAtTwoN`, whole numbers.
- **Output:** One of `'same'`, `'one more'`, `'double'`, `'quadruple'`, `'other'`.
- **Constraints:** `stepsAtN >= 10` (smaller counts are too small to tell the shapes apart).
- **Example:**

  ```text
  Input:  doublingWord(100, 100)
  Output: 'same'
  Input:  doublingWord(12, 13)
  Output: 'one more'
  Input:  doublingWord(50, 100)
  Output: 'double'
  Input:  doublingWord(28, 120)
  Output: 'quadruple'
  ```

- **Explanation:** 28 steps at `n = 8` and 120 steps at `n = 16` is a ratio of about 4.3, which sits inside the quadruple range. The ranges allow for formulas such as `n * (n - 1) / 2` that are not an exact multiple.
- **Hints:**
  - **Hint 1:** Compare the two numbers directly for 'same' and 'one more'. For the others, look at the ratio `stepsAtTwoN / stepsAtN`.
  - **Hint 2:** A ratio between two bounds is two comparisons joined with `&&`.
  - **Hint 3:** If equal answer 'same'. Else if second is first plus one answer 'one more'. Compute `ratio = second / first`. If it is in [1.8, 2.2] answer 'double', if in [3.6, 4.4] answer 'quadruple', otherwise 'other'.
- **Starter code:**

  ```js
  function doublingWord(stepsAtN, stepsAtTwoN) {
    // TODO: return 'same', 'one more', 'double', 'quadruple' or 'other'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Build a Test Input of Size n

- **Difficulty:** Beginner
- **Concepts:** deterministic test inputs, best-case and worst-case inputs, no randomness
- **Problem description:** To measure an algorithm you need inputs of exactly the size you choose, and the **same** input every time you ask. Write `buildTestInput(n, kind)` that returns an array of `n` numbers. For `'ascending'` it holds `1, 2, ..., n`. For `'descending'` it holds `n, n - 1, ..., 1`. For `'equal'` it holds the number `7` repeated `n` times. For any other `kind` it must throw `new Error('Unknown kind')`. No random numbers: the same call must always give the same array.
- **Input:** `n`, a whole number; `kind`, a string.
- **Output:** An array of `n` numbers (or an error for an unknown kind).
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  buildTestInput(4, 'ascending')
  Output: [1, 2, 3, 4]
  Input:  buildTestInput(3, 'descending')
  Output: [3, 2, 1]
  Input:  buildTestInput(2, 'equal')
  Output: [7, 7]
  Input:  buildTestInput(3, 'spiral')
  Throws: Error('Unknown kind')
  ```

- **Explanation:** A check that stops at the first out-of-order neighbours (Problem 25) costs 1 step on a `'descending'` array and visits every neighbour pair of an `'ascending'` one. Builders like this let you reach the best and the worst case on purpose, at any size.
- **Hints:**
  - **Hint 1:** All three kinds are built with a loop that adds one number per pass.
  - **Hint 2:** Decide the kind first (an `if` for each), then loop. Check for an unknown kind before building anything.
  - **Hint 3:** If `kind` is not one of the three, throw the error. Otherwise `result = []`; for each position from 0 to `n - 1` push `position + 1` (ascending), `n - position` (descending) or `7` (equal). Return `result`.
- **Starter code:**

  ```js
  function buildTestInput(n, kind) {
    // TODO: return the array for the given kind, or throw Error('Unknown kind')
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Test Your Prediction

- **Difficulty:** Beginner
- **Concepts:** predicting a count with a formula, checking it against real counts
- **Problem description:** A good habit is to **predict** a step count with a formula and then check the prediction against the real counter. Write `firstWrongPrediction(stepsFor, predict, sizes)` where `stepsFor(n)` returns the real counted steps for size `n`, `predict(n)` returns the number your formula says, and `sizes` is an array of sizes to try. Return the first size in `sizes` for which the two numbers are different, or `-1` if the prediction is right for every size.
- **Input:** `stepsFor` and `predict`, functions from a number to a number; `sizes`, an array of whole numbers.
- **Output:** The first size where the prediction is wrong, or `-1`.
- **Constraints:** `0 <= sizes.length <= 100`.
- **Example:**

  ```text
  Input:  firstWrongPrediction((n) => n * (n - 1) / 2, (n) => n * n / 2, [2, 4, 6])
  Output: 2
  Input:  firstWrongPrediction((n) => 3 * n, (n) => n + n + n, [1, 5, 10])
  Output: -1
  Input:  firstWrongPrediction((n) => n, (n) => n + 1, [])
  Output: -1
  ```

- **Explanation:** At size 2 the real count is `2 * 1 / 2 = 1` but the prediction `2 * 2 / 2` is 2, so size 2 is the first wrong one. With no sizes to try nothing can be wrong.
- **Hints:**
  - **Hint 1:** Go through the sizes in order and stop at the first disagreement.
  - **Hint 2:** Compare with `!==` and use an early `return` of the size.
  - **Hint 3:** For each `n` in `sizes`: if `stepsFor(n) !== predict(n)` return `n`. After the loop return `-1`.
- **Starter code:**

  ```js
  function firstWrongPrediction(stepsFor, predict, sizes) {
    // TODO: return the first size where the prediction is wrong, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Extra Pass

- **Difficulty:** Beginner
- **Concepts:** loop bound, off-by-one in a measurement, `<` versus `<=`
- **Problem description:** `countedScan(items, target)` should return `{ found, steps }`: whether the target is in the array, and the number of items looked at (one step per item, stopping at the first match). For a target that is **missing**, the version below reports one step too many. Find the loop bound that makes the scan run one pass too far and fix it. A missing target must cost exactly `items.length` steps.
- **Input:** `items`, an array of numbers; `target`, a number.
- **Output:** `{ found, steps }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countedScan([5, 6, 7], 9)
  Output: { found: false, steps: 3 }
  Input:  countedScan([5, 6, 7], 6)
  Output: { found: true, steps: 2 }
  Input:  countedScan([], 1)
  Output: { found: false, steps: 0 }
  ```

- **Explanation:** Three items can be looked at, so a miss costs 3. The buggy version reports 4 because its last pass looks at position 3, which does not exist. For an empty array it reports 1 instead of 0.
- **Hints:**
  - **Hint 1:** What is the last valid index of an array with 3 items?
  - **Hint 2:** The loop runs while the condition holds. Which comparison lets `index` reach `items.length`?
  - **Hint 3:** The last valid index is `items.length - 1`, so the loop condition must stop before `index` reaches `items.length`. Only the comparison in the loop header needs to change.
- **Starter code:**

  ```js
  function countedScan(items, target) {
    // TODO: fix the loop bound so a missing target costs exactly items.length steps
    let steps = 0;
    for (let index = 0; index <= items.length; index += 1) {
      steps += 1;
      if (items[index] === target) {
        return { found: true, steps };
      }
    }
    return { found: false, steps };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Misplaced Counter

- **Difficulty:** Beginner
- **Concepts:** counter placement, early return, off-by-one in a measurement
- **Problem description:** `firstNegativeWithSteps(numbers)` should return `{ index, steps }`: the position of the first negative number (or `-1`) and the number of numbers **looked at**, including the negative one. The version below reports one step too few whenever it finds a negative number. Find the misplaced counter and fix it.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ index, steps }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  firstNegativeWithSteps([4, -2, 7])
  Output: { index: 1, steps: 2 }
  Input:  firstNegativeWithSteps([3, 5])
  Output: { index: -1, steps: 2 }
  Input:  firstNegativeWithSteps([-1])
  Output: { index: 0, steps: 1 }
  ```

- **Explanation:** In `[4, -2, 7]` two numbers are looked at: the 4 and then the `-2`, where the search stops. The buggy version returns `steps: 1` because the counter is raised only after a number has been rejected.
- **Hints:**
  - **Hint 1:** Trace `[-1]` by hand. Does the counter ever run before the `return`?
  - **Hint 2:** The look at an item happens before the test on that item.
  - **Hint 3:** The look at an item happens before the decision about it, so the line that raises the counter belongs above the `if`, where it runs on every pass.
- **Starter code:**

  ```js
  function firstNegativeWithSteps(numbers) {
    // TODO: fix the counter so the negative number's own look is counted
    let steps = 0;
    for (let index = 0; index < numbers.length; index += 1) {
      if (numbers[index] < 0) {
        return { index, steps };
      }
      steps += 1;
    }
    return { index: -1, steps };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Forward or Backward

- **Difficulty:** Beginner
- **Concepts:** comparing two versions on the same input, early exit from either end
- **Problem description:** A list can be searched from the front or from the back. Write `compareScanDirections(items, target)` that counts the items looked at by each scan (one step per item looked at, stopping at the first match from that end) and returns `{ forwardSteps, backwardSteps, cheaper }`. `cheaper` is `'forward'`, `'backward'` or `'tie'`.
- **Input:** `items`, an array of numbers; `target`, a number.
- **Output:** `{ forwardSteps, backwardSteps, cheaper }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  compareScanDirections([5, 8, 1, 9, 3], 5)
  Output: { forwardSteps: 1, backwardSteps: 5, cheaper: 'forward' }
  Input:  compareScanDirections([5, 8, 1, 9, 3], 3)
  Output: { forwardSteps: 5, backwardSteps: 1, cheaper: 'backward' }
  Input:  compareScanDirections([5, 8, 1, 9, 3], 1)
  Output: { forwardSteps: 3, backwardSteps: 3, cheaper: 'tie' }
  ```

- **Explanation:** The 1 is in the exact middle, so both scans need three looks. A missing target costs both scans the whole list, which is also a tie.
- **Hints:**
  - **Hint 1:** The backward scan starts at the last index and counts down.
  - **Hint 2:** Write the two counted scans one after the other, each with its own counter.
  - **Hint 3:** Forward: for index from 0 up, add a step, stop at a match. Backward: for index from `length - 1` down to 0, add a step, stop at a match. Then compare the two counts.
- **Starter code:**

  ```js
  function compareScanDirections(items, target) {
    // TODO: return { forwardSteps, backwardSteps, cheaper }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Steps Per Item

- **Difficulty:** Beginner
- **Concepts:** reading a growth table, normalising by `n`, rounding
- **Problem description:** A growth table lists sizes and steps, but one more column makes the shape easier to see: the **steps per item**, which is `steps / n`. If it stays about the same as `n` grows, the work grows in step with `n`. If it keeps growing, the work grows faster than that. Write `stepsPerItem(rows)` where `rows` is an array of `{ n, steps }` objects. Return an array with `steps / n` for each row, rounded to two decimal places with `Math.round(value * 100) / 100`. A row with `n` equal to `0` gives `0`.
- **Input:** `rows`, an array of objects `{ n, steps }` with whole numbers.
- **Output:** An array of numbers, one per row, in the same order.
- **Constraints:** `0 <= rows.length <= 100`.
- **Example:**

  ```text
  Input:  stepsPerItem([{ n: 10, steps: 10 }, { n: 100, steps: 100 }])
  Output: [1, 1]
  Input:  stepsPerItem([{ n: 10, steps: 45 }, { n: 100, steps: 4950 }])
  Output: [4.5, 49.5]
  Input:  stepsPerItem([{ n: 0, steps: 0 }])
  Output: [0]
  ```

- **Explanation:** In the first table the steps per item stay at 1: the work grows in step with `n`. In the second table the ratio climbs from 4.5 to 49.5 when `n` is multiplied by 10: the work grows faster than `n`.
- **Hints:**
  - **Hint 1:** Go through the rows one at a time and build a new array.
  - **Hint 2:** Divide `steps` by `n`, but only when `n` is not 0.
  - **Hint 3:** For each row: if `n` is 0 push 0. Otherwise push `Math.round((steps / n) * 100) / 100`. Return the new array.
- **Starter code:**

  ```js
  function stepsPerItem(rows) {
    // TODO: return steps / n for each row, rounded to two decimals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: What Is n Here

- **Difficulty:** Beginner
- **Concepts:** meaning of `n`, value versus number of digits
- **Problem description:** For a function that receives a single number, "the input size" is ambiguous. Write `costOfTwoLoops(value)` that runs two loops and returns `{ countingUp, countingDigits }`. The first loop counts up from 1 to `value` and counts one step per number (`countingUp`). The second removes the last digit of `value` again and again with `Math.floor(remaining / 10)` until nothing is left, one step per removed digit (`countingDigits`).
- **Input:** `value`, a whole number.
- **Output:** `{ countingUp, countingDigits }`.
- **Constraints:** `1 <= value <= 100000`.
- **Example:**

  ```text
  Input:  costOfTwoLoops(1000)
  Output: { countingUp: 1000, countingDigits: 4 }
  Input:  costOfTwoLoops(9)
  Output: { countingUp: 9, countingDigits: 1 }
  ```

- **Explanation:** Counting up costs as many steps as the **value**, while removing digits costs as many steps as there are **digits**. If `n` meant the value in the second loop you would expect 1000 steps, not 4.
- **Hints:**
  - **Hint 1:** You need two separate counters and two separate loops.
  - **Hint 2:** The digit loop is a `while` loop that runs while the remaining number is above 0.
  - **Hint 3:** Loop 1: for `number` from 1 to `value`, add 1 to `countingUp`. Loop 2: `remaining = value`; while `remaining > 0`, set `remaining = Math.floor(remaining / 10)` and add 1 to `countingDigits`.
- **Starter code:**

  ```js
  function costOfTwoLoops(value) {
    // TODO: return { countingUp, countingDigits }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Characters Looked At

- **Difficulty:** Beginner
- **Concepts:** input size of a string, counting steps over characters
- **Problem description:** For a string, the input size `n` is the number of characters. Write `countVowelsWithSteps(text)` that counts the vowels (`a`, `e`, `i`, `o`, `u`, lower case only) and returns `{ vowels, steps }`. One step is **one character looked at**. Spaces and other characters are looked at too, so `steps` should equal the length of the text.
- **Input:** `text`, a string.
- **Output:** `{ vowels, steps }`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  countVowelsWithSteps('banana')
  Output: { vowels: 3, steps: 6 }
  Input:  countVowelsWithSteps('rhythm')
  Output: { vowels: 0, steps: 6 }
  Input:  countVowelsWithSteps('')
  Output: { vowels: 0, steps: 0 }
  ```

- **Explanation:** `'banana'` has six characters, so six looks, and three of them (`a`, `a`, `a`) are vowels. A string with no vowels still costs one look per character.
- **Hints:**
  - **Hint 1:** Loop over every character with `for (const character of text)`.
  - **Hint 2:** The step counter goes up for every character. The vowel counter goes up only for vowels.
  - **Hint 3:** For each character: `steps = steps + 1`. If the character is `'a'`, `'e'`, `'i'`, `'o'` or `'u'`, `vowels = vowels + 1`. Return both.
- **Starter code:**

  ```js
  function countVowelsWithSteps(text) {
    // TODO: return { vowels, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: A Clock That Counts Steps

- **Difficulty:** Beginner
- **Concepts:** a deterministic "virtual clock", closure, why not a stopwatch
- **Problem description:** A stopwatch gives different numbers on every run, so tests cannot rely on it. A **step clock** is a clock whose time only moves when your code says so. Write `createStepClock()` that returns an object with three functions: `tick()` moves the clock forward by one; `now()` returns how many ticks have happened so far; `measure(task)` calls the function `task`, and returns how many ticks happened **during** that call. The clock remembers its count between calls using a variable inside `createStepClock` (a closure).
- **Input:** none for `createStepClock()`; `task` is a function for `measure`.
- **Output:** An object `{ tick, now, measure }`.
- **Constraints:** Two different clocks must not share a count.
- **Example:**

  ```text
  const clock = createStepClock();
  clock.now()                                   -> 0
  clock.tick(); clock.tick();
  clock.now()                                   -> 2
  clock.measure(() => { clock.tick(); clock.tick(); clock.tick(); })   -> 3
  clock.now()                                   -> 5
  ```

- **Explanation:** `measure` notes the time before the task, runs the task, and returns the difference. The measured 3 ticks are also part of the clock's total, which is why `now()` is 5 afterwards.
- **Hints:**
  - **Hint 1:** The count must live somewhere all three functions can see, but outside the returned object.
  - **Hint 2:** Declare `let ticks = 0;` inside `createStepClock`, before the `return`. The three functions read and change it.
  - **Hint 3:** `tick` adds 1 to `ticks`. `now` returns `ticks`. `measure(task)` saves `before = ticks`, runs `task()`, then returns `ticks - before`.
- **Starter code:**

  ```js
  function createStepClock() {
    // TODO: return { tick, now, measure }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Multiply by Adding

- **Difficulty:** Beginner
- **Concepts:** counting additions, cost depends on an input's value
- **Problem description:** Multiplication can be built from addition: `a * b` means adding `a` to a running total `b` times. Write `multiplyByAdding(a, b)` that does exactly that, one addition at a time, and returns `{ product, additions }`. The rule for one step: **one addition of `a` to the total**. Do not use the `*` operator.
- **Input:** `a` and `b`, whole numbers (zero or more).
- **Output:** `{ product, additions }`.
- **Constraints:** `0 <= a <= 100000`, `0 <= b <= 100000`.
- **Example:**

  ```text
  Input:  multiplyByAdding(6, 4)
  Output: { product: 24, additions: 4 }
  Input:  multiplyByAdding(5, 0)
  Output: { product: 0, additions: 0 }
  Input:  multiplyByAdding(0, 9)
  Output: { product: 0, additions: 9 }
  ```

- **Explanation:** `6 * 4` adds 6 four times (`6 + 6 + 6 + 6`), so there are 4 additions. The case `0 * 9` still adds 0 nine times, because the loop runs `b` times whatever `a` is: the cost depends on `b`.
- **Hints:**
  - **Hint 1:** Which of the two numbers decides how many times the loop runs?
  - **Hint 2:** Start `product` at 0 and add `a` inside a loop that runs `b` times.
  - **Hint 3:** `product = 0`, `additions = 0`. Repeat `b` times: `product = product + a`, `additions = additions + 1`. Return both.
- **Starter code:**

  ```js
  function multiplyByAdding(a, b) {
    // TODO: return { product, additions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Two Counters, One Pass

- **Difficulty:** Beginner
- **Concepts:** counting two kinds of step, the same size with different inputs
- **Problem description:** While finding the largest number you can count two different things: **comparisons** (one per number after the first) and **updates** (how many times a later number became the new largest). Write `largestWithMeter(numbers)` that returns `{ largest, comparisons, updates }`. The first number is the starting guess and is not counted as an update.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ largest, comparisons, updates }`. For an empty array return `{ largest: null, comparisons: 0, updates: 0 }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  largestWithMeter([1, 2, 3, 4])
  Output: { largest: 4, comparisons: 3, updates: 3 }
  Input:  largestWithMeter([4, 3, 2, 1])
  Output: { largest: 4, comparisons: 3, updates: 0 }
  Input:  largestWithMeter([5])
  Output: { largest: 5, comparisons: 0, updates: 0 }
  ```

- **Explanation:** Both lists have four numbers, so both need three comparisons. But the ascending list sets a new largest at every step (3 updates), while the descending list never does (0 updates). The size alone does not fix every count.
- **Hints:**
  - **Hint 1:** Use two counters that change in different places.
  - **Hint 2:** `comparisons` goes up on every pass. `updates` goes up only inside the `if` that replaces the largest.
  - **Hint 3:** If empty, return the null answer. `largest = numbers[0]`. For each later number: `comparisons = comparisons + 1`; if it is bigger than `largest`, replace `largest` and add 1 to `updates`.
- **Starter code:**

  ```js
  function largestWithMeter(numbers) {
    // TODO: return { largest, comparisons, updates }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fewer Additions

- **Difficulty:** Beginner
- **Concepts:** reasoning about cost, choosing which operand drives a loop
- **Problem description:** Problem 18 added `a` to the total `b` times, so `multiplyByAdding(4, 1000)` needs 1000 additions while `multiplyByAdding(1000, 4)` needs only 4. Both give 4000. Write `multiplyByAddingFewer(a, b)` that always uses the cheaper order: it adds the **larger** number as many times as the **smaller** number says. Return `{ product, additions }`, with one step per addition, and do not use `*`.
- **Input:** `a` and `b`, whole numbers (zero or more).
- **Output:** `{ product, additions }`.
- **Constraints:** `0 <= a <= 100000`, `0 <= b <= 100000`.
- **Example:**

  ```text
  Input:  multiplyByAddingFewer(4, 1000)
  Output: { product: 4000, additions: 4 }
  Input:  multiplyByAddingFewer(1000, 4)
  Output: { product: 4000, additions: 4 }
  Input:  multiplyByAddingFewer(0, 9)
  Output: { product: 0, additions: 0 }
  ```

- **Explanation:** The product does not depend on the order, but the cost does. Looping `min(a, b)` times is never worse than looping `max(a, b)` times, and usually far better.
- **Hints:**
  - **Hint 1:** Which of the two numbers should decide how many times the loop runs?
  - **Hint 2:** `Math.min(a, b)` and `Math.max(a, b)` give you the smaller and the larger.
  - **Hint 3:** `smaller = Math.min(a, b)`, `larger = Math.max(a, b)`. Repeat `smaller` times: add `larger` to `product` and add 1 to `additions`.
- **Starter code:**

  ```js
  function multiplyByAddingFewer(a, b) {
    // TODO: return { product, additions } using the smaller number as the loop count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Average Steps for a Hit

- **Difficulty:** Basic
- **Concepts:** exact average by enumeration, assumption of equally likely positions
- **Problem description:** The average case needs an assumption: here, **each item is equally likely to be the one we look for**. Instead of guessing, count exactly. Write `hitStepTotals(items)` that runs a counted linear search (one step per item looked at, stopping at the match) for **every** item in turn and returns `{ totalSteps, positions }`: the sum of the steps over all those searches, and the number of searches. The average is then `totalSteps / positions`.
- **Input:** `items`, an array of **distinct** numbers.
- **Output:** `{ totalSteps, positions }`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  hitStepTotals([40, 15, 70, 25])
  Output: { totalSteps: 10, positions: 4 }
  Input:  hitStepTotals([9])
  Output: { totalSteps: 1, positions: 1 }
  Input:  hitStepTotals([])
  Output: { totalSteps: 0, positions: 0 }
  ```

- **Explanation:** Searching for the four items costs 1, 2, 3 and 4 steps, which add up to 10. The average is `10 / 4 = 2.5`, which equals `(n + 1) / 2` for `n = 4`.
- **Hints:**
  - **Hint 1:** The step count for one target is the position of that target plus one.
  - **Hint 2:** Use a loop over the items as targets, and for each one an inner counted search.
  - **Hint 3:** `totalSteps = 0`. For each target in `items`: run a counted search and add its steps to `totalSteps`. Return `{ totalSteps, positions: items.length }`.
- **Starter code:**

  ```js
  function hitStepTotals(items) {
    // TODO: search for every item once and return { totalSteps, positions }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Cost of Every Case

- **Difficulty:** Basic
- **Concepts:** best, worst and total cost over every possible input
- **Problem description:** Write `searchCostSummary(items)` that studies a counted linear search (one step per item looked at, stop at the match) over **every possible target**: each item of the array, plus one value that is not in the array. Return `{ best, worst, total, cases }`: the smallest step count, the largest step count, the sum of all step counts and the number of cases tried.
- **Input:** `items`, an array of distinct **positive** whole numbers (so `0` is never in the array and is used as the missing target).
- **Output:** `{ best, worst, total, cases }`.
- **Constraints:** `0 <= items.length <= 300`.
- **Example:**

  ```text
  Input:  searchCostSummary([10, 20, 30])
  Output: { best: 1, worst: 3, total: 9, cases: 4 }
  Input:  searchCostSummary([7])
  Output: { best: 1, worst: 1, total: 2, cases: 2 }
  Input:  searchCostSummary([])
  Output: { best: 0, worst: 0, total: 0, cases: 1 }
  ```

- **Explanation:** For `[10, 20, 30]` the cases cost 1, 2, 3 and (for the missing target) 3. The total is 9 and there are 4 cases. An empty array has only the missing case, and it costs nothing.
- **Hints:**
  - **Hint 1:** Build the list of targets: all the items, then `0`.
  - **Hint 2:** Track the smallest, the largest and the running sum while you go through the targets.
  - **Hint 3:** For each target compute `steps` with a counted search. Update `best` (start it at the first result), `worst`, and `total`. `cases` is the number of targets, `items.length + 1`.
- **Starter code:**

  ```js
  function searchCostSummary(items) {
    // TODO: return { best, worst, total, cases }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Duplicates by Pairs

- **Difficulty:** Basic
- **Concepts:** nested loop with an early exit, counting comparisons
- **Problem description:** Write `firstDuplicatePair(items)` that compares each item with every **later** item (outer index `firstIndex`, inner index from `firstIndex + 1`) and stops at the first pair of equal values. Return `{ firstIndex, secondIndex, comparisons }`. The rule for one step: **one comparison of two items**. If no two items are equal, return `-1` for both indexes and the total number of comparisons made.
- **Input:** `items`, an array of numbers.
- **Output:** `{ firstIndex, secondIndex, comparisons }`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  firstDuplicatePair([3, 8, 5, 8])
  Output: { firstIndex: 1, secondIndex: 3, comparisons: 5 }
  Input:  firstDuplicatePair([1, 2, 3])
  Output: { firstIndex: -1, secondIndex: -1, comparisons: 3 }
  Input:  firstDuplicatePair([4, 4])
  Output: { firstIndex: 0, secondIndex: 1, comparisons: 1 }
  ```

- **Explanation:** In `[3, 8, 5, 8]` the comparisons are 3-8, 3-5, 3-8, 8-5, 8-8: the fifth one matches. With no duplicate in `[1, 2, 3]` all three pairs are compared.
- **Hints:**
  - **Hint 1:** Two loops, one inside the other, with the inner loop starting after the outer index.
  - **Hint 2:** Raise the counter just before comparing the pair, then return at once on a match.
  - **Hint 3:** For `firstIndex` from 0: for `secondIndex` from `firstIndex + 1`: add 1 to `comparisons`; if the two items are equal, return the indexes and the count. After both loops return `-1, -1` and the count.
- **Starter code:**

  ```js
  function firstDuplicatePair(items) {
    // TODO: return { firstIndex, secondIndex, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Duplicates With a Set

- **Difficulty:** Basic
- **Concepts:** comparing two algorithms on one input, a cost model for `Set`
- **Problem description:** Write `duplicateCostComparison(items)` that runs two duplicate searches on the same array and reports their costs as `{ pairComparisons, setChecks }`. **Pairs**: compare each item with every later item, one step per comparison, stopping at the first equal pair. **Set**: walk the items once, one step per item, checking a `Set` of items seen so far and adding the item after the check, stopping when an item is already in the set. (We treat one `Set` check as one step.) If there is no duplicate, both searches run to the end.
- **Input:** `items`, an array of numbers.
- **Output:** `{ pairComparisons, setChecks }`.
- **Constraints:** `0 <= items.length <= 500`.
- **Example:**

  ```text
  Input:  duplicateCostComparison([3, 8, 5, 8])
  Output: { pairComparisons: 5, setChecks: 4 }
  Input:  duplicateCostComparison([1, 2, 3, 4])
  Output: { pairComparisons: 6, setChecks: 4 }
  Input:  duplicateCostComparison([7, 7])
  Output: { pairComparisons: 1, setChecks: 2 }
  ```

- **Explanation:** For `[7, 7]` the pair search needs one comparison, while the Set search needs two checks: the first 7 is new and the second is a hit. On tiny inputs the pairs version can win. With four distinct numbers the gap appears: 6 against 4, and it widens quickly as the list grows.
- **Hints:**
  - **Hint 1:** Write the pairs version as in Problem 23, but you only need its comparison count.
  - **Hint 2:** For the Set version, add 1 to the counter first, then ask `seen.has(item)`.
  - **Hint 3:** Pairs: count comparisons until the first equal pair. Set: `seen = new Set()`; for each item add 1 to `setChecks`; if `seen.has(item)` stop; else `seen.add(item)`. Return both counts.
- **Starter code:**

  ```js
  function duplicateCostComparison(items) {
    // TODO: return { pairComparisons, setChecks }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Sorted Check Cost

- **Difficulty:** Basic
- **Concepts:** best and worst arrangements of the same size, early exit
- **Problem description:** To check whether an array is sorted from smallest to largest (equal neighbours are allowed), compare each item with its right-hand neighbour and stop at the first pair where the left item is bigger. Write `isSortedWithSteps(numbers)` that returns `{ sorted, steps }`, where one step is **one comparison of two neighbours**. Notice that for the same length the cost depends on where the first problem sits.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ sorted, steps }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  isSortedWithSteps([1, 2, 3, 4])
  Output: { sorted: true, steps: 3 }
  Input:  isSortedWithSteps([5, 1, 2, 3])
  Output: { sorted: false, steps: 1 }
  Input:  isSortedWithSteps([1, 2, 9, 4, 5])
  Output: { sorted: false, steps: 3 }
  ```

- **Explanation:** A sorted array of four items needs all three neighbour comparisons: the worst case. An array that breaks at the very first pair needs only one: the best case. Arrays of 0 or 1 items have no neighbours, so they are sorted at a cost of 0.
- **Hints:**
  - **Hint 1:** How many neighbour pairs does an array of `n` items have?
  - **Hint 2:** Loop from index 0 while `index + 1` is still inside the array.
  - **Hint 3:** For each index: add 1 to `steps`; if `numbers[index] > numbers[index + 1]` return `{ sorted: false, steps }`. After the loop return `{ sorted: true, steps }`.
- **Starter code:**

  ```js
  function isSortedWithSteps(numbers) {
    // TODO: return { sorted, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Grid Visits

- **Difficulty:** Basic
- **Concepts:** two size parameters, rows times columns, row-by-row scan
- **Problem description:** A grid is an array of rows, and every row has the same number of cells. Write `findInGridWithSteps(grid, target)` that scans the grid **row by row, left to right**, counting one step per cell looked at, and stops at the first cell equal to `target`. Return `{ row, column, steps }`. If the target is missing, return `-1` for both positions and the number of cells in the grid. Here the input size has two parts, `rows` and `columns`, and the worst case costs `rows * columns`.
- **Input:** `grid`, an array of arrays of numbers (all rows the same length); `target`, a number.
- **Output:** `{ row, column, steps }`.
- **Constraints:** `0 <= grid.length <= 100`, `0 <= grid[0].length <= 100`.
- **Example:**

  ```text
  Input:  findInGridWithSteps([[1, 2, 3], [4, 5, 6]], 5)
  Output: { row: 1, column: 1, steps: 5 }
  Input:  findInGridWithSteps([[1, 2, 3], [4, 5, 6]], 1)
  Output: { row: 0, column: 0, steps: 1 }
  Input:  findInGridWithSteps([[1, 2, 3], [4, 5, 6]], 9)
  Output: { row: -1, column: -1, steps: 6 }
  ```

- **Explanation:** The cell holding 5 is the fifth cell in row-by-row order, so five looks. A missing target costs all `2 * 3 = 6` cells.
- **Hints:**
  - **Hint 1:** Use a loop over rows with a loop over the cells of that row inside it.
  - **Hint 2:** The counter goes in the inner loop, before the comparison, and a match returns at once.
  - **Hint 3:** For each `row`: for each `column`: add 1 to `steps`; if `grid[row][column] === target` return `{ row, column, steps }`. After the loops return `{ row: -1, column: -1, steps }`.
- **Starter code:**

  ```js
  function findInGridWithSteps(grid, target) {
    // TODO: return { row, column, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Spy on a Callback

- **Difficulty:** Basic
- **Concepts:** counting calls, closure, wrapping a function
- **Problem description:** Sometimes you cannot edit a function to add a counter, but you can wrap it. Write `countCalls(fn)` that returns an object `{ spy, getCalls }`. `spy` is a function that passes **all** its arguments to `fn`, returns what `fn` returns, and remembers that it was called. `getCalls()` returns how many times `spy` has been called so far. Each call of `countCalls` gets its own counter.
- **Input:** `fn`, any function.
- **Output:** `{ spy, getCalls }`.
- **Constraints:** `getCalls()` is `0` before the first call to `spy`.
- **Example:**

  ```text
  const counted = countCalls((x) => x * 2);
  counted.getCalls()   -> 0
  counted.spy(4)       -> 8
  counted.spy(5)       -> 10
  counted.getCalls()   -> 2
  ```

- **Explanation:** The spy behaves exactly like the original function but also adds 1 to a private counter every time it runs. The counter is invisible from outside except through `getCalls`.
- **Hints:**
  - **Hint 1:** The counter must live in `countCalls`, outside `spy`, so it survives between calls.
  - **Hint 2:** To forward any number of arguments, write `(...args) => ...` and call `fn(...args)`.
  - **Hint 3:** Start a private counter at 0. `spy` takes any arguments, adds 1 to the counter, then answers whatever `fn` answers for those same arguments. `getCalls` answers the counter. Return both inside one object.
- **Starter code:**

  ```js
  function countCalls(fn) {
    // TODO: return { spy, getCalls }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Cost of a Pipeline

- **Difficulty:** Basic
- **Concepts:** counting callbacks across chained methods, what a filter saves
- **Problem description:** The chain `items.filter(keep).map(transform)` first tests every item and then transforms only the items that were kept. Write `pipelineCalls(items, keep, transform)` that runs this chain with a call counter on each function (the idea from Problem 27; copy your `countCalls` into this file) and returns `{ result, keepCalls, transformCalls }`: the resulting array, how many times `keep` was called and how many times `transform` was called. One step is **one call of a callback**. The wrappers must forward every argument they receive, because `filter` and `map` pass the item, its index and the array.
- **Input:** `items`, an array of numbers; `keep`, a function from a number to a boolean; `transform`, a function from a number to a number.
- **Output:** `{ result, keepCalls, transformCalls }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  pipelineCalls([1, 2, 3, 4, 5, 6], (x) => x % 2 === 0, (x) => x * 2)
  Output: { result: [4, 8, 12], keepCalls: 6, transformCalls: 3 }
  Input:  pipelineCalls([1, 3], (x) => x % 2 === 0, (x) => x * 2)
  Output: { result: [], keepCalls: 2, transformCalls: 0 }
  Input:  pipelineCalls([], (x) => true, (x) => x)
  Output: { result: [], keepCalls: 0, transformCalls: 0 }
  ```

- **Explanation:** `filter` calls `keep` once per item (6 calls). Only the 3 even items survive, so `map` calls `transform` just 3 times. Filtering first spares the transform from work on items that would be thrown away.
- **Hints:**
  - **Hint 1:** Wrap `keep` and `transform` each with its own `countCalls` so the counts stay separate.
  - **Hint 2:** Pass the `spy` functions to `filter` and `map`, and read the counts after the chain has run.
  - **Hint 3:** Wrap `keep` and `transform` with `countCalls`, one wrapper each. Run `filter` with the first wrapper's spy, run `map` on the filtered list with the second wrapper's spy, then read both counts and return them with the result.
- **Starter code:**

  ```js
  function pipelineCalls(items, keep, transform) {
    // TODO: return { result, keepCalls, transformCalls }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Calls to Add a List

- **Difficulty:** Basic
- **Concepts:** counting recursive calls, base case counts as a call
- **Problem description:** Write `sumListWithCalls(numbers)` that adds up an array using **recursion** (no loop for the adding) and returns `{ total, calls }`. Use an inner helper `addFrom(index)` that returns the sum of the items from `index` to the end: if `index` equals the array length it returns `0` (the base case), otherwise it returns `numbers[index]` plus `addFrom(index + 1)`. One step is **one call of `addFrom`**, including the call that hits the base case.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ total, calls }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  sumListWithCalls([4, 5, 6])
  Output: { total: 15, calls: 4 }
  Input:  sumListWithCalls([9])
  Output: { total: 9, calls: 2 }
  Input:  sumListWithCalls([])
  Output: { total: 0, calls: 1 }
  ```

- **Explanation:** For three numbers the calls are `addFrom(0)`, `addFrom(1)`, `addFrom(2)` and finally `addFrom(3)`, the base case. That is `n + 1 = 4` calls, one more than the number of items.
- **Hints:**
  - **Hint 1:** Where in a recursive function does every call pass through, so you can count it?
  - **Hint 2:** The first line of `addFrom` is the right place for the counter, before the base-case test.
  - **Hint 3:** `calls = 0`. `addFrom(index)`: add 1 to `calls`; if `index === numbers.length` return 0; else return `numbers[index] + addFrom(index + 1)`. Return `{ total: addFrom(0), calls }`.
- **Starter code:**

  ```js
  function sumListWithCalls(numbers) {
    // TODO: return { total, calls } using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Break-Even Size

- **Difficulty:** Basic
- **Concepts:** constant factors versus growth, crossover point
- **Problem description:** A clever algorithm may have a large fixed overhead, so a "worse-growing" one wins on small inputs. Write `smallestSizeWhereCheaper(candidateCost, baselineCost, limit)`. Both costs are functions from a size `n` to a number of steps. Return the smallest `n` from 1 up to `limit` for which `candidateCost(n)` is **strictly less** than `baselineCost(n)`, or `-1` if there is no such `n`.
- **Input:** `candidateCost` and `baselineCost`, functions from a number to a number; `limit`, a whole number.
- **Output:** The smallest winning size, or `-1`.
- **Constraints:** `1 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  smallestSizeWhereCheaper((n) => 50 * n, (n) => n * n, 1000)
  Output: 51
  Input:  smallestSizeWhereCheaper((n) => 50 * n, (n) => n * n, 40)
  Output: -1
  Input:  smallestSizeWhereCheaper((n) => 2 * n, (n) => n * n, 100)
  Output: 3
  ```

- **Explanation:** `50 * n` stays above `n * n` while `n` is up to 50 (at 50 they are equal) and falls below it from `n = 51`. With a limit of 40 the candidate never wins. For `2 * n` against `n * n`, size 2 is a tie (4 and 4) and size 3 is the first win (6 against 9).
- **Hints:**
  - **Hint 1:** Try the sizes in order, starting from 1, and stop as soon as the candidate is strictly cheaper.
  - **Hint 2:** A loop with an early `return` does this.
  - **Hint 3:** For `n` from 1 to `limit`: if `candidateCost(n) < baselineCost(n)` return `n`. After the loop return `-1`.
- **Starter code:**

  ```js
  function smallestSizeWhereCheaper(candidateCost, baselineCost, limit) {
    // TODO: return the first size where the candidate is strictly cheaper, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Two Loops or One

- **Difficulty:** Intermediate
- **Concepts:** constant factors versus growth, merging loops
- **Problem description:** To find both the smallest and the largest number you can use **two loops** (one to find the largest, one to find the smallest) or **one loop** that compares each number with both the current largest and the current smallest. Write `minMaxComparisons(numbers)` that does both and returns `{ smallest, largest, twoLoops, oneLoop }`. One step is **one comparison of a number with the current largest or the current smallest**. Both versions take the first number as the starting guess for both, with no comparison. The two versions must find the same smallest and largest.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ smallest, largest, twoLoops, oneLoop }`. For an empty array: `{ smallest: null, largest: null, twoLoops: 0, oneLoop: 0 }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  minMaxComparisons([4, 9, 1, 7])
  Output: { smallest: 1, largest: 9, twoLoops: 6, oneLoop: 6 }
  Input:  minMaxComparisons([5])
  Output: { smallest: 5, largest: 5, twoLoops: 0, oneLoop: 0 }
  ```

- **Explanation:** Each version compares each of the 3 later numbers twice: once for the largest, once for the smallest. Putting both checks inside one loop saves loop overhead but not comparisons, so the counts are equal. Both grow in step with `n`.
- **Hints:**
  - **Hint 1:** Write the two-loop version first, with one counter for both loops.
  - **Hint 2:** In the one-loop version, each later number triggers two comparisons.
  - **Hint 3:** Two loops: loop A updates `largest` (1 step per later number); loop B updates `smallest` (1 step per later number). One loop: for each later number add 2 steps, update both if needed. Return the shared answers and both counts.
- **Starter code:**

  ```js
  function minMaxComparisons(numbers) {
    // TODO: return { smallest, largest, twoLoops, oneLoop }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Biggest Input You Can Afford

- **Difficulty:** Intermediate
- **Concepts:** step budget, growth decides the largest usable size
- **Problem description:** Suppose you can afford at most `budget` steps. Write `largestSizeWithinBudget(stepsFor, budget)` that returns the largest size `n` for which `stepsFor(n) <= budget`, where `stepsFor` is a counting rule (a function from a size to a number of steps) that never decreases as `n` grows. Try `n = 1, 2, 3, ...` and stop at the first size that no longer fits. Never go above `100000`: if that size still fits, return `100000`. If even `n = 1` does not fit, return `0`.
- **Input:** `stepsFor`, a function from a number to a number; `budget`, a whole number.
- **Output:** The largest affordable size, between 0 and 100000.
- **Constraints:** `0 <= budget <= 1000000000`.
- **Example:**

  ```text
  Input:  largestSizeWithinBudget((n) => n * n, 10000)
  Output: 100
  Input:  largestSizeWithinBudget((n) => 3 * n, 100)
  Output: 33
  Input:  largestSizeWithinBudget((n) => 2 ** n, 1000)
  Output: 9
  Input:  largestSizeWithinBudget((n) => 5, 10)
  Output: 100000
  ```

- **Explanation:** The same budget buys very different sizes: 10,000 steps allow `n = 100` when the cost grows with the square of `n`, but `n = 3333` when it grows in step with `n`. With `2 ** n`, only 9 items fit under 1,000 steps (`2 ** 9 = 512`, `2 ** 10 = 1024`).
- **Hints:**
  - **Hint 1:** The cost never decreases, so the first size that does not fit ends the search.
  - **Hint 2:** Keep a variable for the last size that fit, starting at 0.
  - **Hint 3:** For `n` from 1 up to 100000: if `stepsFor(n) > budget` return `n - 1`. After the loop return 100000.
- **Starter code:**

  ```js
  function largestSizeWithinBudget(stepsFor, budget) {
    // TODO: return the largest n (at most 100000) with stepsFor(n) <= budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Growth Detective

- **Difficulty:** Intermediate
- **Concepts:** doubling test on a black box, naming a growth shape
- **Problem description:** You are handed a counting rule `stepsFor` without seeing its code. Write `growthDetective(stepsFor)` that measures it at two sizes, `n = 1000` and `n = 2000`, and names its growth. Let `first = stepsFor(1000)` and `second = stepsFor(2000)`. Return `'constant'` if they are equal; `'very slow'` if `second` is bigger than `first` by at most 3; `'linear'` if `second / first` is between 1.8 and 2.2; `'quadratic'` if it is between 3.6 and 4.4; otherwise `'other'`. Check in that order.
- **Input:** `stepsFor`, a function from a size to a number of steps (at least 5 when `n` is 1000).
- **Output:** One of `'constant'`, `'very slow'`, `'linear'`, `'quadratic'`, `'other'`.
- **Constraints:** `stepsFor` must be cheap enough to call twice (for example it may loop up to `n * n / 2` times).
- **Example:**

  ```text
  Input:  growthDetective((n) => 7 * 3)
  Output: 'constant'
  Input:  growthDetective((n) => Math.floor(Math.log2(n)))
  Output: 'very slow'
  Input:  growthDetective((n) => 3 * n + 5)
  Output: 'linear'
  Input:  growthDetective((n) => n * n)
  Output: 'quadratic'
  Input:  growthDetective((n) => n * n * n)
  Output: 'other'
  ```

- **Explanation:** `Math.floor(Math.log2(n))` goes from 9 to 10 when `n` doubles from 1000 to 2000: one more step, so 'very slow'. Cubing multiplies by 8 when `n` doubles, which none of the named shapes covers.
- **Hints:**
  - **Hint 1:** Call `stepsFor` twice and compare the two results.
  - **Hint 2:** Test equality, then the small difference, then the two ratio ranges.
  - **Hint 3:** If `second === first` return 'constant'. Else if `second - first <= 3` return 'very slow'. Else compute `ratio = second / first` and test the ranges 1.8 to 2.2 and 3.6 to 4.4. Else 'other'.
- **Starter code:**

  ```js
  function growthDetective(stepsFor) {
    // TODO: measure at 1000 and 2000 and name the growth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Move to the Front

- **Difficulty:** Intermediate
- **Concepts:** average case over a pattern of requests, optimising for repeated searches
- **Problem description:** If the same few items are searched for again and again, moving each found item to the **front** of the list makes the next search for it cheap. Write `compareRepeatedSearches(items, queries)` that runs the same searches two ways and returns `{ plainSteps, moveToFrontSteps }`. One step is **one item looked at**, and a search stops at the first match. **Plain**: always search the original order. **Move to front**: search a **copy**, and after each successful search move the found item to the front of that copy. The caller's `items` must stay unchanged.
- **Input:** `items`, an array of distinct numbers; `queries`, an array of numbers to search for in order.
- **Output:** `{ plainSteps, moveToFrontSteps }`, the total steps for each strategy.
- **Constraints:** `0 <= items.length <= 200`, `0 <= queries.length <= 200`.
- **Example:**

  ```text
  Input:  compareRepeatedSearches([1, 2, 3, 4, 5], [5, 5, 5])
  Output: { plainSteps: 15, moveToFrontSteps: 7 }
  Input:  compareRepeatedSearches([1, 2, 3, 4, 5], [5, 4, 5, 4])
  Output: { plainSteps: 18, moveToFrontSteps: 14 }
  Input:  compareRepeatedSearches([1, 2, 3], [9])
  Output: { plainSteps: 3, moveToFrontSteps: 3 }
  ```

- **Explanation:** Plain: three searches for 5 cost 5 each (15). With move to front the first costs 5 and puts 5 first, so the next two cost 1 each (7). A missing target costs the whole list either way.
- **Hints:**
  - **Hint 1:** Write a counted search that returns the position and the steps, and use it for both strategies.
  - **Hint 2:** To move an item to the front of the copy: remove it with `splice(position, 1)`, then put it back with `unshift`.
  - **Hint 3:** Make a copy of the list. For each query: add the cost of searching the original to the plain total, add the cost of searching the copy to the other total, and if the item was found beyond position 0, take it out of the copy (`splice` returns the removed items in an array) and put it back at the front (`unshift`).
- **Starter code:**

  ```js
  function compareRepeatedSearches(items, queries) {
    // TODO: return { plainSteps, moveToFrontSteps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Search Without the Bounds Check

- **Difficulty:** Intermediate
- **Concepts:** counting two kinds of check, sentinel trick, leaving the input unchanged
- **Problem description:** An ordinary search loop does **two** checks per item: "have I run off the end?" (a bounds check) and "is this the target?". A **sentinel** removes the first one: put a copy of the target at the very end of the array so the loop is certain to stop, then take it away again. Write `sentinelSearchWithChecks(items, target)` that pushes `target` onto the end, scans from index 0 with one comparison per position looked at (including the sentinel if it is reached), then removes the sentinel with `pop()`. Afterwards do **one** bounds check: was the position found inside the original array? Return `{ index, comparisons, boundsChecks }`, with `index = -1` when only the sentinel was found. The array must be exactly as before when the function returns.
- **Input:** `items`, an array of numbers; `target`, a number.
- **Output:** `{ index, comparisons, boundsChecks }`. `boundsChecks` is always `1`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  sentinelSearchWithChecks([4, 8, 2], 8)
  Output: { index: 1, comparisons: 2, boundsChecks: 1 }
  Input:  sentinelSearchWithChecks([4, 8, 2], 9)
  Output: { index: -1, comparisons: 4, boundsChecks: 1 }
  Input:  sentinelSearchWithChecks([], 5)
  Output: { index: -1, comparisons: 1, boundsChecks: 1 }
  ```

- **Explanation:** When the target is missing, the sentinel is found at index 3, the fourth comparison. The one bounds check then sees that 3 is not inside the original three items. A plain loop would have made one comparison and one bounds check for every item, about twice as many checks.
- **Hints:**
  - **Hint 1:** Remember the original length before you push the sentinel.
  - **Hint 2:** The loop `while (items[index] !== target)` can never run off the end, because the sentinel stops it.
  - **Hint 3:** `length = items.length`; `items.push(target)`; `index = 0`, `comparisons = 1`. While `items[index] !== target`: `index = index + 1`, `comparisons = comparisons + 1`. Then `items.pop()`, and return `index` if it is below `length`, otherwise `-1`.
- **Starter code:**

  ```js
  function sentinelSearchWithChecks(items, target) {
    // TODO: return { index, comparisons, boundsChecks } and leave items unchanged
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Guess the Number: Count the Questions

- **Difficulty:** Intermediate
- **Concepts:** two strategies for one problem, halving versus counting up
- **Problem description:** A friend thinks of a whole number `secret` between `1` and `high`. You may ask yes/no questions. **Counting up** asks "is it 1? is it 2? ..." until the answer is yes, so it needs `secret` questions. **Halving** keeps a range `low` to `high` (starting at `1` and `high`) and, while `low < high`, asks "is it at most `mid`?" for `mid = Math.floor((low + high) / 2)`; a yes moves `high` down to `mid`, a no moves `low` up to `mid + 1`. One step is **one question**. Write `questionsToGuess(secret, high)` that returns `{ countingUp, halving }`, the number of questions each strategy needs.
- **Input:** `secret` and `high`, whole numbers with `1 <= secret <= high`.
- **Output:** `{ countingUp, halving }`.
- **Constraints:** `1 <= high <= 1000000`.
- **Example:**

  ```text
  Input:  questionsToGuess(37, 100)
  Output: { countingUp: 37, halving: 7 }
  Input:  questionsToGuess(1, 100)
  Output: { countingUp: 1, halving: 7 }
  Input:  questionsToGuess(100, 100)
  Output: { countingUp: 100, halving: 6 }
  ```

- **Explanation:** Counting up needs as many questions as the number itself, so its best case is 1 (when the secret is 1) and its worst case is `high`. Halving needs about the same number of questions whatever the secret is: 6 or 7 for a range of 100, and only about 20 for a range of a million.
- **Hints:**
  - **Hint 1:** Counting up is easy to state: the number of questions equals `secret`.
  - **Hint 2:** For halving, use a `while` loop that shrinks the range and counts one question per pass.
  - **Hint 3:** `low = 1`, `top = high`, `questions = 0`. While `low < top`: `mid = Math.floor((low + top) / 2)`; add 1 to `questions`; if `secret <= mid` set `top = mid`, else set `low = mid + 1`.
- **Starter code:**

  ```js
  function questionsToGuess(secret, high) {
    // TODO: return { countingUp, halving }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: How Long Would a User Wait

- **Difficulty:** Intermediate
- **Concepts:** turning step counts into waiting time, growth table with a verdict
- **Problem description:** Step counts become meaningful when you imagine a person waiting. Suppose a machine does `stepsPerSecond` steps every second. Write `waitingVerdicts(sizes, stepsFor, stepsPerSecond)` that returns, for each size in `sizes`, a verdict word based on how long the steps would take: `'instant'` if under 0.1 seconds, `'smooth'` if under 1 second, `'slow'` if under 10 seconds, and `'too long'` otherwise. To avoid decimal rounding, compare whole numbers: **instant** means `steps * 10 < stepsPerSecond`, **smooth** means `steps < stepsPerSecond`, **slow** means `steps < 10 * stepsPerSecond`.
- **Input:** `sizes`, an array of sizes; `stepsFor`, a counting rule; `stepsPerSecond`, a positive whole number.
- **Output:** An array of verdict strings, one per size, in the same order.
- **Constraints:** `0 <= sizes.length <= 50`.
- **Example:**

  ```text
  Input:  waitingVerdicts([100, 1000, 100000], (n) => n * n, 10000000)
  Output: ['instant', 'smooth', 'too long']
  Input:  waitingVerdicts([3000, 10000], (n) => n * n, 10000000)
  Output: ['smooth', 'too long']
  Input:  waitingVerdicts([100000], (n) => n, 10000000)
  Output: ['instant']
  ```

- **Explanation:** With `n * n` steps, `n = 1000` is 1,000,000 steps: exactly 0.1 seconds, which is not under 0.1, so 'smooth'. `n = 100000` is ten billion steps (1000 seconds). The same machine handles `n = 100000` instantly if the work grows only in step with `n`.
- **Hints:**
  - **Hint 1:** First compute `steps = stepsFor(n)` for each size.
  - **Hint 2:** Check the verdicts from the fastest to the slowest, stopping at the first that applies.
  - **Hint 3:** For each size: if `steps * 10 < stepsPerSecond` push 'instant'; else if `steps < stepsPerSecond` push 'smooth'; else if `steps < 10 * stepsPerSecond` push 'slow'; else push 'too long'.
- **Starter code:**

  ```js
  function waitingVerdicts(sizes, stepsFor, stepsPerSecond) {
    // TODO: return an array of verdict words, one per size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: One More Level, Twice the Work

- **Difficulty:** Intermediate
- **Concepts:** counting calls in a recursion that calls itself twice, explosive growth
- **Problem description:** The function `visit(level)` does nothing when `level` is `0`. Otherwise it calls `visit(level - 1)` **twice**. Write `branchingCalls(depth)` that runs `visit(depth)` with a counter and returns the total number of calls to `visit`, **including** the first call and the calls that hit `level === 0`. One step is **one call of `visit`**.
- **Input:** `depth`, a whole number.
- **Output:** The total number of calls.
- **Constraints:** `0 <= depth <= 16`.
- **Example:**

  ```text
  Input:  branchingCalls(0)
  Output: 1
  Input:  branchingCalls(2)
  Output: 7
  Input:  branchingCalls(10)
  Output: 2047
  ```

- **Explanation:** `visit(1)` makes 1 call plus 2 calls to `visit(0)`: 3. `visit(2)` makes 1 plus two `visit(1)` calls (3 each): 7. Every extra level roughly doubles the total, which is the "explosive" shape: depth 16 already costs 131,071 calls.
- **Hints:**
  - **Hint 1:** Draw `visit(2)` as a tree: the top call has two children, each of which has two children.
  - **Hint 2:** Count at the very start of `visit`, before the `level === 0` test, so every call is counted.
  - **Hint 3:** `calls = 0`. `visit(level)`: add 1 to `calls`; if `level === 0` return; call `visit(level - 1)` twice. Run `visit(depth)` and return `calls`.
- **Starter code:**

  ```js
  function branchingCalls(depth) {
    // TODO: count the calls to visit(level)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Comparisons in a Merge

- **Difficulty:** Intermediate
- **Concepts:** two input sizes, cost that depends on how the inputs interleave, best and worst case
- **Problem description:** Merging two sorted lists into one sorted list keeps one position in each list. While **both** lists still have items, compare the two front items (one step per comparison), take the smaller one (on a tie, take from `first`) and move that list's position forward. When one list is used up, copy what is left of the other **without further comparisons**. Write `mergeComparisons(first, second)` that returns `{ merged, comparisons }`.
- **Input:** `first` and `second`, arrays of numbers, each sorted from smallest to largest.
- **Output:** `{ merged, comparisons }`, the merged sorted array and the number of comparisons.
- **Constraints:** `0 <= first.length, second.length <= 300`.
- **Example:**

  ```text
  Input:  mergeComparisons([1, 3, 5], [2, 4, 6])
  Output: { merged: [1, 2, 3, 4, 5, 6], comparisons: 5 }
  Input:  mergeComparisons([1, 2, 3], [4, 5, 6])
  Output: { merged: [1, 2, 3, 4, 5, 6], comparisons: 3 }
  Input:  mergeComparisons([], [7, 8])
  Output: { merged: [7, 8], comparisons: 0 }
  ```

- **Explanation:** When the lists interleave (`1 2 3 4 5 6` alternating between them) almost every item needs a comparison: 5, one fewer than the 6 items. When every item of `first` is smaller than every item of `second`, each of the 3 items of `first` is compared once with the front of `second`, then `first` is used up and the rest is copied for free: 3.
- **Hints:**
  - **Hint 1:** Keep one position per list. The main loop runs while both positions are inside their lists.
  - **Hint 2:** Add 1 to the counter each time you compare the two front items. After the main loop, copy leftovers with a separate loop and no counting.
  - **Hint 3:** `i = 0`, `j = 0`. While `i < first.length && j < second.length`: add 1; if `first[i] <= second[j]` push `first[i]` and `i = i + 1`, else push `second[j]` and `j = j + 1`. Then push all remaining items of both lists.
- **Starter code:**

  ```js
  function mergeComparisons(first, second) {
    // TODO: return { merged, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Subtraction GCD Versus Remainder GCD

- **Difficulty:** Intermediate
- **Concepts:** same answer, very different step counts, choosing between algorithms
- **Problem description:** The greatest common divisor (GCD) of two positive numbers can be found two ways. **Subtraction**: while `x` and `y` are different, replace the larger by the larger minus the smaller; when they are equal, that value is the GCD. **Remainder** (Euclid's method): while `y` is not 0, replace `(x, y)` by `(y, x % y)`; the GCD is the final `x`. Write `gcdStepCounts(a, b)` that runs both and returns `{ gcd, subtractionSteps, remainderSteps }`. One step is **one pass of the `while` loop**. Both methods must give the same GCD.
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** `{ gcd, subtractionSteps, remainderSteps }`.
- **Constraints:** `1 <= a, b <= 100000`.
- **Example:**

  ```text
  Input:  gcdStepCounts(48, 18)
  Output: { gcd: 6, subtractionSteps: 4, remainderSteps: 3 }
  Input:  gcdStepCounts(1000, 1)
  Output: { gcd: 1, subtractionSteps: 999, remainderSteps: 1 }
  Input:  gcdStepCounts(7, 7)
  Output: { gcd: 7, subtractionSteps: 0, remainderSteps: 1 }
  ```

- **Explanation:** For `(1000, 1)` the subtraction method takes away 1 from 1000 until the numbers meet: 999 passes. The remainder method needs one pass: `1000 % 1` is 0. The two algorithms are equally correct, but one is dramatically cheaper when the numbers are far apart.
- **Hints:**
  - **Hint 1:** Write each method as its own `while` loop with its own step counter.
  - **Hint 2:** Subtraction: `while (x !== y)`, subtract the smaller from the larger. Remainder: `while (y !== 0)`, use a temporary variable to do the swap.
  - **Hint 3:** Subtraction: if `x > y` do `x = x - y` else `y = y - x`, add 1 to the count. Remainder: `leftover = x % y`; `x = y`; `y = leftover`; add 1. Compare the two GCDs.
- **Starter code:**

  ```js
  function gcdStepCounts(a, b) {
    // TODO: return { gcd, subtractionSteps, remainderSteps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Counting Divisions to Test a Prime

- **Difficulty:** Medium
- **Concepts:** same answer with fewer steps, trial division, best case versus worst case
- **Problem description:** To test whether `n` is prime you try to divide it by candidate divisors. **Version A** tries every divisor from `2` up to `n - 1`. **Version B** tries divisors from `2` while `divisor * divisor <= n` (a divisor larger than the square root has a partner smaller than the square root, so those are never needed). Both stop at the first divisor that divides `n` exactly. One step is **one division test** (`n % divisor === 0`). Write `primeDivisionCounts(n)` that runs both and returns `{ isPrime, divisionsAll, divisionsToRoot }`. Both versions must agree on `isPrime`.
- **Input:** `n`, a whole number.
- **Output:** `{ isPrime, divisionsAll, divisionsToRoot }`.
- **Constraints:** `2 <= n <= 100000`.
- **Example:**

  ```text
  Input:  primeDivisionCounts(13)
  Output: { isPrime: true, divisionsAll: 11, divisionsToRoot: 2 }
  Input:  primeDivisionCounts(100)
  Output: { isPrime: false, divisionsAll: 1, divisionsToRoot: 1 }
  Input:  primeDivisionCounts(2)
  Output: { isPrime: true, divisionsAll: 0, divisionsToRoot: 0 }
  ```

- **Explanation:** For a prime such as 13, no divisor ever stops the loop. Version A tests 2 to 12 (11 divisions) while version B tests only 2 and 3 (2 divisions). For the composite 100 both stop at the first test, because 2 divides it: the best case for both. For 2 there are no candidates at all.
- **Hints:**
  - **Hint 1:** Write the two versions as two separate loops with two counters.
  - **Hint 2:** Count the division test **before** checking the remainder, and `break` on a divisor that divides evenly.
  - **Hint 3:** A: for `divisor` from 2 to `n - 1`: add 1; if `n % divisor === 0` it is not prime, stop. B: the same loop but with the condition `divisor * divisor <= n`.
- **Starter code:**

  ```js
  function primeDivisionCounts(n) {
    // TODO: return { isPrime, divisionsAll, divisionsToRoot }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Count the Hidden Scan

- **Difficulty:** Medium
- **Concepts:** work hidden inside a built-in method, counting inside `indexOf`
- **Problem description:** The expression `items.indexOf(item) !== index` is true when an equal item appeared **earlier** in the list, so counting those items counts the repeats. It looks like one step per item, but `indexOf` is itself a scan from the front that stops at the first equal item. Write `countRepeatsWithSteps(items)` that does the same job with a hand-written scan, so the hidden steps can be counted. For each item at position `index`, scan from position 0 comparing each position with the item (one step per position looked at) until you reach the first equal item. If that first equal item sits before `index`, the item is a repeat. Return `{ repeats, steps }` with `steps` the total number of positions looked at.
- **Input:** `items`, an array of numbers.
- **Output:** `{ repeats, steps }`.
- **Constraints:** `0 <= items.length <= 500`. Do not call `indexOf`.
- **Example:**

  ```text
  Input:  countRepeatsWithSteps([5, 7, 5, 5])
  Output: { repeats: 2, steps: 5 }
  Input:  countRepeatsWithSteps([1, 2, 3, 4])
  Output: { repeats: 0, steps: 10 }
  Input:  countRepeatsWithSteps([9, 9, 9])
  Output: { repeats: 2, steps: 3 }
  ```

- **Explanation:** In `[1, 2, 3, 4]` each item is the first of its kind, so the scan for item `k` runs `k + 1` positions: `1 + 2 + 3 + 4 = 10`, the same shape as the pair counts, hidden inside a "one-line" check. In `[9, 9, 9]` every scan stops at position 0, so there are only 3 steps.
- **Hints:**
  - **Hint 1:** For every item you need a small inner loop that starts from position 0.
  - **Hint 2:** The inner loop stops at the first position holding an equal value: that position is `firstPosition`.
  - **Hint 3:** For each `index`: scan `position` from 0, add 1 to `steps`, stop when `items[position] === items[index]`. If `position < index`, add 1 to `repeats`.
- **Starter code:**

  ```js
  function countRepeatsWithSteps(items) {
    // TODO: return { repeats, steps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Three Ways to Find a Pair

- **Difficulty:** Medium
- **Concepts:** three algorithms for one problem, correctness before cost
- **Problem description:** Given numbers sorted from smallest to largest and a `target`, find two numbers at **different positions** whose sum is the target. Write `pairSearchCosts(sortedNumbers, target)` that runs three algorithms and returns the steps each took before it found a pair or gave up: `{ brute, twoPointers, setBased }`. **Brute**: for each position and each later position, one step per sum checked, stopping at a match. **Two pointers**: `left` at the start, `right` at the end; while `left < right`, one step per sum checked; stop on a match, move `left` right if the sum is too small, otherwise move `right` left. **Set**: one step per item; stop if `target - item` is in a `Set` of earlier items, otherwise add the item.
- **Input:** `sortedNumbers`, an array of numbers in ascending order; `target`, a number.
- **Output:** `{ brute, twoPointers, setBased }`.
- **Constraints:** `0 <= sortedNumbers.length <= 300`.
- **Example:**

  ```text
  Input:  pairSearchCosts([1, 3, 5, 7, 9], 12)
  Output: { brute: 7, twoPointers: 2, setBased: 4 }
  Input:  pairSearchCosts([1, 3, 5, 7, 9], 100)
  Output: { brute: 10, twoPointers: 4, setBased: 5 }
  Input:  pairSearchCosts([4], 8)
  Output: { brute: 0, twoPointers: 0, setBased: 1 }
  ```

- **Explanation:** For target 12 the pair is 3 and 9. Brute force checks (1,3), (1,5), (1,7), (1,9), (3,5), (3,7), (3,9): 7 sums. Two pointers checks 1+9 (too small), then 3+9: 2 sums. The set version reaches 7, finds that 12 - 7 = 5 is already stored: 4 items. With no pair at all, brute force checks all 10 pairs.
- **Hints:**
  - **Hint 1:** Write the three algorithms one after the other, each with its own counter.
  - **Hint 2:** In the set version, check for the partner **before** adding the current item, so an item is never paired with itself.
  - **Hint 3:** Brute: two loops with an early exit. Two pointers: `while (left < right)` with a counter. Set: for each item add 1, test `seen.has(target - item)`, then `seen.add(item)`. Return the three counts.
- **Starter code:**

  ```js
  function pairSearchCosts(sortedNumbers, target) {
    // TODO: return { brute, twoPointers, setBased }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Common Items: Two Sizes, Two Costs

- **Difficulty:** Medium
- **Concepts:** two input sizes, `n * m` versus `n + m`, small inputs can mislead
- **Problem description:** How many steps does it take to decide, for **each** item of list `first`, whether it also appears in list `second`? Write `commonItemsCosts(first, second)` that measures two strategies and returns `{ pairSteps, setSteps }`. **Pairs**: for each item of `first`, scan `second` from the start, one step per item of `second` looked at, stopping at the first equal item. **Set**: build a `Set` from `second` (one step per item added), then check each item of `first` against it (one step per item of `first`).
- **Input:** `first` and `second`, arrays of numbers (they may share values).
- **Output:** `{ pairSteps, setSteps }`.
- **Constraints:** `0 <= first.length, second.length <= 300`.
- **Example:**

  ```text
  Input:  commonItemsCosts([3, 8], [8, 1, 3])
  Output: { pairSteps: 4, setSteps: 5 }
  Input:  commonItemsCosts([1, 2, 3], [7, 8, 9, 10])
  Output: { pairSteps: 12, setSteps: 7 }
  Input:  commonItemsCosts([1], [])
  Output: { pairSteps: 0, setSteps: 1 }
  ```

- **Explanation:** In the first example the pairs strategy is cheaper: 3 is found after 3 looks and 8 after 1. With no common items every scan reads all of `second`, giving `3 * 4 = 12` steps against `3 + 4 = 7` for the set. When both lists are 100 items long and share nothing, the totals are 10,000 against 200.
- **Hints:**
  - **Hint 1:** The two input sizes are `n = first.length` and `m = second.length`. The costs depend on both.
  - **Hint 2:** For the pairs strategy, each item of `first` needs a counted scan of `second` with an early exit.
  - **Hint 3:** Pairs: for each item in `first`, for each candidate in `second` add 1, and stop when equal. Set: `setSteps = second.length` (building) plus one step per item of `first`.
- **Starter code:**

  ```js
  function commonItemsCosts(first, second) {
    // TODO: return { pairSteps, setSteps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Cost Report Table

- **Difficulty:** Medium
- **Concepts:** growth table for several algorithms, object keys, building text
- **Problem description:** A comparison is easiest to read as a table. Write `buildCostReport(sizes, algorithms)` where `sizes` is an array of input sizes and `algorithms` is an object whose keys are names and whose values are counting rules (functions from a size to a number of steps). Return an array of text lines. The first line is the header: `'n'` followed by each name, joined with `' | '`. Then one line per size: the size followed by each algorithm's steps for that size, joined with `' | '`. Use the names in the order `Object.keys` gives them.
- **Input:** `sizes`, an array of whole numbers; `algorithms`, an object of name-to-function pairs.
- **Output:** An array of strings.
- **Constraints:** `0 <= sizes.length <= 50`, at most 10 algorithms.
- **Example:**

  ```text
  Input:  buildCostReport([2, 4], { scan: (n) => n, pairs: (n) => n * (n - 1) / 2 })
  Output: ['n | scan | pairs', '2 | 2 | 1', '4 | 4 | 6']
  Input:  buildCostReport([], { scan: (n) => n })
  Output: ['n | scan']
  ```

- **Explanation:** Each row is the size followed by one cell per algorithm, in the same order as the header. With no sizes only the header remains.
- **Hints:**
  - **Hint 1:** `Object.keys(algorithms)` gives the names as an array.
  - **Hint 2:** Build each line as an array of cells, then join the cells with `' | '`.
  - **Hint 3:** `names = Object.keys(algorithms)`. Header cells: `'n'` plus the names. For each size: cells are the size, then `algorithms[name](size)` for each name. Join each cell array and push the line.
- **Starter code:**

  ```js
  function buildCostReport(sizes, algorithms) {
    // TODO: return an array of lines, header first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Best, Worst and Average by Brute Force

- **Difficulty:** Medium
- **Concepts:** enumerating every arrangement, best, worst and average over all inputs of one size
- **Problem description:** The steps of an algorithm can depend on the **order** of the input, not just its size. For small `n` you can find the best case, the worst case and the exact average by trying **every arrangement** of the numbers `1` to `n`. Write `stepStatsOverArrangements(n, countSteps)`, where `countSteps` receives one arrangement (an array) and returns the steps some algorithm needs for it. Call it on a copy of every arrangement and return `{ best, worst, total, arrangements }`: the smallest count, the largest count, the sum of all counts, and how many arrangements there were. The average is `total / arrangements`.
- **Input:** `n`, a whole number; `countSteps`, a function from an array to a number.
- **Output:** `{ best, worst, total, arrangements }`.
- **Constraints:** `1 <= n <= 6`.
- **Example:**

  ```text
  Input:  stepStatsOverArrangements(3, (list) => list.indexOf(3) + 1)
  Output: { best: 1, worst: 3, total: 12, arrangements: 6 }
  Input:  stepStatsOverArrangements(1, (list) => 7)
  Output: { best: 7, worst: 7, total: 7, arrangements: 1 }
  ```

- **Explanation:** The rule `list.indexOf(3) + 1` is the number of steps a linear search needs to find 3. Among the six arrangements of 1, 2, 3 the value 3 sits in each position exactly twice, so the counts are `1, 1, 2, 2, 3, 3`: best 1, worst 3, total 12, and an average of 2, which is `(3 + 1) / 2`.
- **Hints:**
  - **Hint 1:** For `n = 3` list all six arrangements by hand first: 123, 132, 213, 231, 312, 321.
  - **Hint 2:** Build arrangements one position at a time with a recursive helper. Keep a list of values placed so far and a flag for each value that says whether it is used.
  - **Hint 3:** `place()`: if the list has `n` values, measure it and record it. Otherwise for each unused value from 1 to `n`: mark it used, push it, call `place()`, then pop it and mark it unused again.
- **Starter code:**

  ```js
  function stepStatsOverArrangements(n, countSteps) {
    // TODO: try every arrangement of 1..n and return { best, worst, total, arrangements }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Naive Text Search Cost

- **Difficulty:** Medium
- **Concepts:** building a worst-case input, two input sizes, comparisons of characters
- **Problem description:** The naive way to find `pattern` inside `text` tries every start position from 0 to `text.length - pattern.length`. At each start it compares the pattern with the text **character by character** and stops at the first mismatch. Write `naiveSearchComparisons(text, pattern)` that returns `{ index, comparisons }`: the first start position where the whole pattern matches (or `-1`), and the number of character comparisons made. One step is **one comparison of a text character with a pattern character**. An empty pattern matches at position 0 with 0 comparisons. A pattern longer than the text cannot match and costs 0 comparisons.
- **Input:** `text` and `pattern`, strings.
- **Output:** `{ index, comparisons }`.
- **Constraints:** `0 <= text.length, pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  naiveSearchComparisons('abcabc', 'cab')
  Output: { index: 2, comparisons: 5 }
  Input:  naiveSearchComparisons('aaaaaaaa', 'aaab')
  Output: { index: -1, comparisons: 20 }
  Input:  naiveSearchComparisons('ab', 'abc')
  Output: { index: -1, comparisons: 0 }
  ```

- **Explanation:** In `'abcabc'`, start 0 and start 1 fail at their first comparison (1 each), and start 2 matches all 3 characters: 5 comparisons. In `'aaaaaaaa'` with the pattern `'aaab'` every one of the 5 start positions matches three `a`s before failing on `b`: `5 * 4 = 20`. That text and pattern are a **worst-case input**: the mismatch always comes late.
- **Hints:**
  - **Hint 1:** Two loops: one over start positions and one over the pattern's characters.
  - **Hint 2:** Count one comparison for each pair of characters you compare, and leave the inner loop at the first mismatch.
  - **Hint 3:** For `start` from 0 to `text.length - pattern.length`: for `offset` from 0 to `pattern.length - 1`: add 1 to the count and compare `text[start + offset]` with `pattern[offset]`; on a mismatch stop the inner loop; if all matched return `start`.
- **Starter code:**

  ```js
  function naiveSearchComparisons(text, pattern) {
    // TODO: return { index, comparisons }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Growing a Fixed Array

- **Difficulty:** Medium
- **Concepts:** total cost of a sequence of operations, growth strategy, average cost per operation
- **Problem description:** Imagine storage that holds a fixed number of items. It starts with room for **1** item. When you append an item and the storage is **full**, you must allocate bigger storage and **copy every existing item** into it (one step per item copied). The storage's new size is `growthRule(capacity)`, a function you are given. Write `copyCostOfAppends(count, growthRule)` that simulates `count` appends and returns the total number of items copied. Appending to storage with room costs no copying. Compare the rule `(c) => c + 1` with `(c) => c * 2` on the same count.
- **Input:** `count`, the number of appends; `growthRule`, a function from a capacity to a bigger capacity.
- **Output:** The total number of items copied over all appends.
- **Constraints:** `0 <= count <= 10000`, and `growthRule(c)` is always greater than `c`.
- **Example:**

  ```text
  Input:  copyCostOfAppends(4, (c) => c * 2)
  Output: 3
  Input:  copyCostOfAppends(4, (c) => c + 1)
  Output: 6
  Input:  copyCostOfAppends(0, (c) => c * 2)
  Output: 0
  ```

- **Explanation:** With doubling: the 2nd append copies 1 item (capacity becomes 2), the 3rd copies 2 (capacity 4), the 4th fits. Total 3. With plus-one the 2nd append copies 1, the 3rd copies 2, the 4th copies 3: total 6. For 1000 appends doubling copies 1,023 items in all, but plus-one copies 499,500.
- **Hints:**
  - **Hint 1:** Keep two variables: `size` (items stored) and `capacity` (room available).
  - **Hint 2:** An append needs a copy only when `size === capacity`.
  - **Hint 3:** `size = 0`, `capacity = 1`, `copies = 0`. Repeat `count` times: if `size === capacity`, add `size` to `copies` and set `capacity = growthRule(capacity)`. Then add 1 to `size`. Return `copies`.
- **Starter code:**

  ```js
  function copyCostOfAppends(count, growthRule) {
    // TODO: return the total number of items copied
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Compare Algorithms Safely

- **Difficulty:** Medium
- **Concepts:** correctness before efficiency, comparing counted algorithms in code, error on disagreement
- **Problem description:** A cost comparison is meaningless if the algorithms disagree on the answer. Write `compareAlgorithmsSafely(algorithms, input)`, where `algorithms` is an object whose keys are names and whose values are functions that take `input` and return `{ result, steps }`. Run every algorithm on the same input. If a result differs from the first algorithm's (compare with `!==`; results are numbers, strings or booleans), **throw** `new Error('Algorithms disagree: A gave X but B gave Y')`, with `A` the first name and `X` its result, and `B` the first name that differs and `Y` its result. Otherwise return `{ result, steps, cheapest }`: the shared result, an object mapping each name to its steps, and the name with the fewest steps (the first in key order on a tie). With no algorithms, throw `new Error('No algorithms to compare')`.
- **Input:** `algorithms`, an object of name-to-function pairs; `input`, any value passed to each function.
- **Output:** `{ result, steps, cheapest }`.
- **Constraints:** At most 10 algorithms.
- **Example:**

  ```text
  Input:  algorithms = { loop: sumByLoop, formula: sumByFormula }, input = 10
  Output: { result: 55, steps: { loop: 10, formula: 3 }, cheapest: 'formula' }
  Input:  algorithms = { loop: sumByLoop, broken: brokenSum }, input = 10   (brokenSum answers 56)
  Throws: Error('Algorithms disagree: loop gave 55 but broken gave 56')
  ```

- **Explanation:** For input 10 the loop makes 10 additions and the formula uses 3 operations, so the formula is cheapest. A broken algorithm must never "win" on cost: the function refuses to compare until the answers agree.
- **Hints:**
  - **Hint 1:** Run the first algorithm to get the reference result, then check each other one against it.
  - **Hint 2:** `Object.keys(algorithms)` gives the names in order. Throw as soon as a result differs.
  - **Hint 3:** `names = Object.keys(algorithms)`; if empty throw. Run each name, store `steps[name]`. Compare each result with the first with `!==`. Track the name with the smallest steps, updating only when strictly smaller.
- **Starter code:**

  ```js
  function compareAlgorithmsSafely(algorithms, input) {
    // TODO: return { result, steps, cheapest } or throw if the answers differ
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Count a Sort's Comparisons

- **Difficulty:** Medium
- **Concepts:** instrumenting an algorithm you did not write, best and worst input arrangements
- **Problem description:** Here is a sorting method, in words, that you did not design. For each position `i` from 1 to the end: remember `value = items[i]` and set `j = i`. While `j > 0`: if `items[j - 1]` is bigger than `value`, copy it one slot to the right and decrease `j`; otherwise stop. Finally store `value` at `items[j]`. Write `insertionSortWithComparisons(numbers)` that runs this on a **copy** of `numbers` and returns `{ sorted, comparisons }`, where one step is **one evaluation of "is `items[j - 1]` bigger than `value`"**. Predict the counts for a sorted list and a reversed list before you run anything.
- **Input:** `numbers`, an array of numbers.
- **Output:** `{ sorted, comparisons }`, the sorted copy and the number of comparisons. The input must not change.
- **Constraints:** `0 <= numbers.length <= 500`.
- **Example:**

  ```text
  Input:  insertionSortWithComparisons([1, 2, 3, 4])
  Output: { sorted: [1, 2, 3, 4], comparisons: 3 }
  Input:  insertionSortWithComparisons([4, 3, 2, 1])
  Output: { sorted: [1, 2, 3, 4], comparisons: 6 }
  Input:  insertionSortWithComparisons([2, 1, 3])
  Output: { sorted: [1, 2, 3], comparisons: 2 }
  ```

- **Explanation:** In a sorted list every value is compared once with its left neighbour and stays put: `n - 1` comparisons. In a reversed list every value must travel all the way to the front, so position `i` costs `i` comparisons: `1 + 2 + 3 = 6` for four items. The same length, two very different costs.
- **Hints:**
  - **Hint 1:** Copy the array first, so the caller's array is untouched.
  - **Hint 2:** Count one comparison each time you evaluate "is the left neighbour bigger?", whether the answer is yes or no. When `j` reaches 0 there is no comparison.
  - **Hint 3:** `sorted = numbers.slice()`. For `i` from 1: `value = sorted[i]`, `j = i`. While `j > 0`: add 1 to `comparisons`; if `sorted[j - 1] > value` set `sorted[j] = sorted[j - 1]` and `j = j - 1`, otherwise stop. Then `sorted[j] = value`.
- **Starter code:**

  ```js
  function insertionSortWithComparisons(numbers) {
    // TODO: return { sorted, comparisons } and leave numbers unchanged
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can add a counter that counts one named step, before any early return, and start it fresh on every call.
- [ ] I can return both an answer and its step count and test them with exact assertions.
- [ ] I can build a growth table and apply the doubling test to name the growth.
- [ ] I can find best, worst and exact average counts by choosing or enumerating inputs.
- [ ] I can explain at least four reasons a stopwatch is unreliable, and why a step count is not.
- [ ] I can compare two algorithms fairly: same answers, same step definition, several sizes.
- [ ] I can say what `n` is for an array, a string, a number and two lists.
- [ ] I can spot work hidden inside a built-in method and count it honestly.
- [ ] I can count steps in loops, nested loops, recursion and callbacks.

## Solutions and Explanations

### Solution 01: Pedometer for a Loop

```js
const assert = require('node:assert/strict');

function loopPedometer(n) {
  let passes = 0;
  for (let number = 1; number <= n; number += 1) {
    passes += 1;
  }
  return passes;
}

assert.equal(loopPedometer(5), 5);
assert.equal(loopPedometer(0), 0);
assert.equal(loopPedometer(1), 1);
assert.equal(loopPedometer(1000), 1000); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** The counter lives outside the loop (so it survives every pass) and is raised inside the loop body, once per pass. The loop is untouched, so the counter only watches.

**Dry run (call `loopPedometer(3)`):**

| Step | number | passes |
|---|---|---|
| start | (not yet set) | 0 |
| pass 1 | 1 | 1 |
| pass 2 | 2 | 2 |
| pass 3 | 3 | 3 |
| `4 <= 3` is false | | return 3 |

**Time complexity:** `n` loop passes, so the work grows in step with `n`.

**Space complexity:** Constant auxiliary space: the variables `passes` and `number`.

**Edge cases:** `n = 0` never enters the loop and returns 0.

**Additional test:** `loopPedometer(1000)` returns `1000` (also asserted above).

### Solution 02: Add Up With a Step Count

```js
const assert = require('node:assert/strict');

function sumWithSteps(n) {
  let total = 0;
  let steps = 0;
  for (let number = 1; number <= n; number += 1) {
    total += number;
    steps += 1;
  }
  return { total, steps };
}

assert.deepEqual(sumWithSteps(4), { total: 10, steps: 4 });
assert.deepEqual(sumWithSteps(0), { total: 0, steps: 0 });
assert.deepEqual(sumWithSteps(1), { total: 1, steps: 1 });
assert.deepEqual(sumWithSteps(100), { total: 5050, steps: 100 }); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The answer (`total`) and the cost (`steps`) are two accumulators updated side by side: every time one addition happens, both change. Returning them in one object lets a test check both.

**Dry run (call `sumWithSteps(4)`):**

| Step | number | total | steps |
|---|---|---|---|
| start | | 0 | 0 |
| pass 1 | 1 | 1 | 1 |
| pass 2 | 2 | 3 | 2 |
| pass 3 | 3 | 6 | 3 |
| pass 4 | 4 | 10 | 4 |

**Time complexity:** exactly `n` additions, so the steps grow in step with `n`.

**Space complexity:** Constant auxiliary space: two numbers and the returned object.

**Edge cases:** `n = 0` gives `{ total: 0, steps: 0 }` because the loop never runs.

**Additional test:** `sumWithSteps(100)` gives `{ total: 5050, steps: 100 }` (also asserted above).

### Solution 03: Largest With Comparisons

```js
const assert = require('node:assert/strict');

function largestWithComparisons(numbers) {
  if (numbers.length === 0) {
    return { largest: null, comparisons: 0 };
  }
  let largest = numbers[0];
  let comparisons = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    comparisons += 1;
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  return { largest, comparisons };
}

assert.deepEqual(largestWithComparisons([3, 9, 4]), { largest: 9, comparisons: 2 });
assert.deepEqual(largestWithComparisons([7]), { largest: 7, comparisons: 0 });
assert.deepEqual(largestWithComparisons([]), { largest: null, comparisons: 0 });
assert.deepEqual(largestWithComparisons([5, 5, 5, 5]), { largest: 5, comparisons: 3 }); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Taking `numbers[0]` as the starting guess costs no comparison, so the loop begins at index 1 and counts one comparison per remaining number. The counter goes before the `if`, so a comparison is counted whether or not it changes `largest`.

**Dry run (call `largestWithComparisons([3, 9, 4])`):**

| Step | index | numbers[index] | comparisons | largest |
|---|---|---|---|---|
| start | | | 0 | 3 |
| pass 1 | 1 | 9 | 1 | 9 |
| pass 2 | 2 | 4 | 2 | 9 |

**Time complexity:** `n - 1` comparisons, so the work grows in step with `n`, where `n` is the array length.

**Space complexity:** Constant auxiliary space.

**Edge cases:** The empty array is handled before `numbers[0]` is read. One element means zero comparisons. Equal numbers still cost one comparison each.

**Additional test:** `[5, 5, 5, 5]` gives 3 comparisons (also asserted above).

### Solution 04: Count Every Match

```js
const assert = require('node:assert/strict');

function countMatchesWithSteps(items, target) {
  let count = 0;
  let steps = 0;
  for (const item of items) {
    steps += 1;
    if (item === target) {
      count += 1;
    }
  }
  return { count, steps };
}

assert.deepEqual(countMatchesWithSteps([4, 7, 4, 9, 4], 4), { count: 3, steps: 5 });
assert.deepEqual(countMatchesWithSteps([1, 2], 9), { count: 0, steps: 2 });
assert.deepEqual(countMatchesWithSteps([], 1), { count: 0, steps: 0 });
assert.deepEqual(countMatchesWithSteps([6], 6), { count: 1, steps: 1 }); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** There is no `return` inside the loop, because a total can only be known after every item is seen. The step counter is raised on every pass and the match counter only on a match, so the two counters measure different things.

**Dry run (call `countMatchesWithSteps([4, 7, 4], 4)`):**

| Step | item | steps | count |
|---|---|---|---|
| start | | 0 | 0 |
| pass 1 | 4 | 1 | 1 |
| pass 2 | 7 | 2 | 1 |
| pass 3 | 4 | 3 | 2 |

**Time complexity:** always exactly `n` looks, where `n` is the array length. Best, worst and average case are the same, because there is no early exit.

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty array gives 0 and 0. A target that never appears still costs `n` steps.

**Additional test:** `([6], 6)` gives `{ count: 1, steps: 1 }` (also asserted above).

### Solution 05: Name the Case

```js
const assert = require('node:assert/strict');

function nameTheCase(steps, n) {
  if (n === 0) {
    return 'empty';
  }
  if (steps === 1) {
    return 'best';
  }
  if (steps === n) {
    return 'worst';
  }
  return 'middle';
}

assert.equal(nameTheCase(1, 8), 'best');
assert.equal(nameTheCase(8, 8), 'worst');
assert.equal(nameTheCase(5, 8), 'middle');
assert.equal(nameTheCase(0, 0), 'empty');
assert.equal(nameTheCase(1, 1), 'best'); // additional test: best is checked before worst
console.log('Solution 05: all tests passed');
```

**Approach:** The best case is one look and the worst case is `n` looks, so two comparisons classify the run. The order of the checks matters: when `n` is 1 the single look is both best and worst, and the specification says `'best'` wins, so `'best'` is tested before `'worst'`. `'empty'` comes first because `steps === 1` and `steps === n` mean nothing when there are no items.

**Dry run (call `nameTheCase(8, 8)`):**

| Check | Test | Result |
|---|---|---|
| 1 | `n === 0` | false |
| 2 | `steps === 1` (8 is not 1) | false |
| 3 | `steps === n` (8 equals 8) | true, return `'worst'` |

**Time complexity:** three comparisons whatever the numbers are, so the work does not grow.

**Space complexity:** Constant auxiliary space: no new variables.

**Edge cases:** `n = 0` is separate; `n = 1` with `steps = 1` is `'best'`; `n = 2` with `steps = 2` is `'worst'`.

**Additional test:** `nameTheCase(1, 1)` returns `'best'` (also asserted above).

### Solution 06: Worst Case by Trying Everything

```js
const assert = require('node:assert/strict');

function stepsToFind(items, target) {
  let steps = 0;
  for (const item of items) {
    steps += 1;
    if (item === target) {
      return steps;
    }
  }
  return steps;
}

function worstCaseSearchSteps(items) {
  let worst = stepsToFind(items, 0); // 0 is never in the list: a miss
  for (const item of items) {
    const steps = stepsToFind(items, item);
    if (steps > worst) {
      worst = steps;
    }
  }
  return worst;
}

assert.equal(worstCaseSearchSteps([5, 9, 2]), 3);
assert.equal(worstCaseSearchSteps([7]), 1);
assert.equal(worstCaseSearchSteps([]), 0);
assert.equal(worstCaseSearchSteps([4, 8, 1, 6, 3, 9]), 6); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** `stepsToFind` is a counted linear search that returns only the step count. The worst case is the maximum over every possible target, so we start with the cost of the missing target and replace it whenever some item costs more. The result always equals the length of the array, which confirms the rule "worst case = `n` looks" by experiment.

**Dry run (call `worstCaseSearchSteps([5, 9, 2])`):**

| Target | steps | worst after |
|---|---|---|
| 0 (missing) | 3 | 3 |
| 5 | 1 | 3 |
| 9 | 2 | 3 |
| 2 | 3 | 3 |

**Time complexity:** with `n` items there are `n + 1` searches of up to `n` steps each, about `n * n` steps in total (grows with the square of `n`). The worst case it reports is `n`.

**Space complexity:** Constant auxiliary space: no copy of the array.

**Edge cases:** An empty array makes the missing-target search cost 0, and the loop does not run, so the answer is 0.

**Additional test:** A six-item array gives 6 (also asserted above).

### Solution 07: Steps Table for Sizes

```js
const assert = require('node:assert/strict');

function stepsTable(sizes, stepsFor) {
  const rows = [];
  for (const n of sizes) {
    rows.push({ n, steps: stepsFor(n) });
  }
  return rows;
}

assert.deepEqual(stepsTable([1, 2, 3], (n) => n * 2), [
  { n: 1, steps: 2 },
  { n: 2, steps: 4 },
  { n: 3, steps: 6 },
]);
assert.deepEqual(stepsTable([], (n) => n), []);
assert.deepEqual(stepsTable([10, 20], (n) => n * n), [
  { n: 10, steps: 100 },
  { n: 20, steps: 400 },
]); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** The table builder does not need to know what is being counted. It receives the counting rule as a function, calls it once per size, and records the pair. That is the same shape every later growth table in this topic will use.

**Dry run (sizes 1 and 2, with the rule `n * 2`):**

| Step | n | stepsFor(n) | rows after |
|---|---|---|---|
| start | | | `[]` |
| pass 1 | 1 | 2 | `[{ n: 1, steps: 2 }]` |
| pass 2 | 2 | 4 | `[{ n: 1, steps: 2 }, { n: 2, steps: 4 }]` |

**Time complexity:** one call to `stepsFor` per size, so the work grows in step with the number of sizes `k` (plus whatever `stepsFor` itself costs).

**Space complexity:** The output array has `k` rows (`k` is the number of sizes). Auxiliary space beyond the output is constant.

**Edge cases:** An empty `sizes` array gives `[]`.

**Additional test:** `stepsTable([10, 20], (n) => n * n)` doubles `n` and quadruples the steps (also asserted above).

### Solution 08: Does It Double

```js
const assert = require('node:assert/strict');

function doublingWord(stepsAtN, stepsAtTwoN) {
  if (stepsAtTwoN === stepsAtN) {
    return 'same';
  }
  if (stepsAtTwoN === stepsAtN + 1) {
    return 'one more';
  }
  const ratio = stepsAtTwoN / stepsAtN;
  if (ratio >= 1.8 && ratio <= 2.2) {
    return 'double';
  }
  if (ratio >= 3.6 && ratio <= 4.4) {
    return 'quadruple';
  }
  return 'other';
}

assert.equal(doublingWord(100, 100), 'same');
assert.equal(doublingWord(12, 13), 'one more');
assert.equal(doublingWord(50, 100), 'double');
assert.equal(doublingWord(28, 120), 'quadruple');
assert.equal(doublingWord(10, 1000), 'other');
assert.equal(doublingWord(4950, 19900), 'quadruple'); // additional test: n = 100 to 200, all pairs
console.log('Solution 08: all tests passed');
```

**Approach:** The exact cases ('same', 'one more') are tested with `===`, because the doubling test for constant and very slow growth is about the difference. The other two shapes are tested by the **ratio**, with a range because real formulas such as `n * (n - 1) / 2` are close to, not exactly, a multiple. The order of the checks matters only for tiny numbers, which the constraint `stepsAtN >= 10` excludes.

**Dry run (call `doublingWord(28, 120)`):**

| Step | Check | Result |
|---|---|---|
| 1 | `120 === 28` | false |
| 2 | `120 === 29` | false |
| 3 | `ratio = 120 / 28` | about 4.29 |
| 4 | `4.29` in [1.8, 2.2] | false |
| 5 | `4.29` in [3.6, 4.4] | true, return `'quadruple'` |

**Time complexity:** a fixed number of comparisons, so the work does not grow.

**Space complexity:** Constant auxiliary space: one `ratio` variable.

**Edge cases:** A ratio such as 3 (steps tripling) is none of the listed shapes and returns `'other'`.

**Additional test:** `doublingWord(4950, 19900)` is the pair count going from `n = 100` to `n = 200`: `'quadruple'` (also asserted above).

### Solution 09: Build a Test Input of Size n

```js
const assert = require('node:assert/strict');

function buildTestInput(n, kind) {
  if (kind !== 'ascending' && kind !== 'descending' && kind !== 'equal') {
    throw new Error('Unknown kind');
  }
  const result = [];
  for (let position = 0; position < n; position += 1) {
    if (kind === 'ascending') {
      result.push(position + 1);
    } else if (kind === 'descending') {
      result.push(n - position);
    } else {
      result.push(7);
    }
  }
  return result;
}

assert.deepEqual(buildTestInput(4, 'ascending'), [1, 2, 3, 4]);
assert.deepEqual(buildTestInput(3, 'descending'), [3, 2, 1]);
assert.deepEqual(buildTestInput(2, 'equal'), [7, 7]);
assert.deepEqual(buildTestInput(0, 'ascending'), []);
assert.throws(() => buildTestInput(3, 'spiral'), { message: 'Unknown kind' });

function neighbourChecks(numbers) { // additional test: reach the best and worst case of a sorted check on purpose
  let checks = 0;
  for (let index = 0; index + 1 < numbers.length; index += 1) {
    checks += 1;
    if (numbers[index] > numbers[index + 1]) {
      break;
    }
  }
  return checks;
}
assert.equal(neighbourChecks(buildTestInput(50, 'descending')), 1);
assert.equal(neighbourChecks(buildTestInput(50, 'ascending')), 49);
console.log('Solution 09: all tests passed');
```

**Approach:** The kind is validated first, so a typo fails loudly instead of returning a wrong array. Then one loop builds the values from the position: `position + 1` counts up, `n - position` counts down, and `7` never changes. Nothing random is involved, so two calls with the same arguments give equal arrays, which is what makes growth tables repeatable. The final test shows the point of the builder: on the descending input a sorted check stops after 1 neighbour comparison, and on the ascending input it needs all 49.

**Dry run (call `buildTestInput(3, 'descending')`):**

| position | `n - position` | result after |
|---|---|---|
| start | | `[]` |
| 0 | 3 | `[3]` |
| 1 | 2 | `[3, 2]` |
| 2 | 1 | `[3, 2, 1]` |

**Time complexity:** `n` loop passes, so the work grows in step with `n`.

**Space complexity:** The output holds `n` numbers, so the memory grows in step with `n`. Beyond the output, constant auxiliary space.

**Edge cases:** `n = 0` gives `[]`. An unknown kind throws even when `n` is 0.

**Additional test:** The sorted check costs 1 step on `buildTestInput(50, 'descending')` and 49 on the ascending one (also asserted above).

### Solution 10: Test Your Prediction

```js
const assert = require('node:assert/strict');

function firstWrongPrediction(stepsFor, predict, sizes) {
  for (const n of sizes) {
    if (stepsFor(n) !== predict(n)) {
      return n;
    }
  }
  return -1;
}

assert.equal(firstWrongPrediction((n) => (n * (n - 1)) / 2, (n) => (n * n) / 2, [2, 4, 6]), 2);
assert.equal(firstWrongPrediction((n) => 3 * n, (n) => n + n + n, [1, 5, 10]), -1);
assert.equal(firstWrongPrediction((n) => n, (n) => n + 1, []), -1);

function countPairs(n) { // additional test: a real counted nested loop against its formula
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      steps += 1;
    }
  }
  return steps;
}
assert.equal(firstWrongPrediction(countPairs, (n) => (n * (n - 1)) / 2, [0, 1, 2, 5, 10, 30]), -1);
assert.equal(firstWrongPrediction(countPairs, (n) => (n * n) / 2, [0, 1, 2, 5]), 1);
console.log('Solution 10: all tests passed');
```

**Approach:** The function is a loop with an early return: the first size where the real count and the prediction disagree is the answer, and `-1` (an impossible size) means "no disagreement found". It checks a hypothesis the way a scientist would: a formula is only believed after it survives the real counts. The additional test shows a wrong formula (`n * n / 2`) being caught at size 1, where the real count is 0 but the prediction is 0.5.

**Dry run (call with the real count `n * (n - 1) / 2`, prediction `n * n / 2`, sizes 2, 4, 6):**

| size | real count | predicted | equal? | action |
|---|---|---|---|---|
| 2 | 1 | 2 | no | return 2 |

**Time complexity:** at most one call to each function per size, so the work grows in step with the number of sizes (plus the cost of `stepsFor` itself).

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty `sizes` array returns `-1`. A size of 0 is allowed: both numbers must still agree there.

**Additional test:** The counted pair loop matches `n * (n - 1) / 2` for every size tried and fails the wrong formula at size 1 (also asserted above).

### Solution 11: Fix the Extra Pass

```js
const assert = require('node:assert/strict');

function countedScan(items, target) {
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) { // `<`, not `<=`
    steps += 1;
    if (items[index] === target) {
      return { found: true, steps };
    }
  }
  return { found: false, steps };
}

assert.deepEqual(countedScan([5, 6, 7], 9), { found: false, steps: 3 });
assert.deepEqual(countedScan([5, 6, 7], 6), { found: true, steps: 2 });
assert.deepEqual(countedScan([], 1), { found: false, steps: 0 });
assert.deepEqual(countedScan([4, 4], 4), { found: true, steps: 1 }); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** Valid positions run from 0 to `items.length - 1`, so the loop must stop **before** `items.length`. With `<=` the last pass looks at a position that holds nothing (`undefined`), and because the counter is raised on every pass, that extra look is counted. The counter was in the right place all along: the bug was in the loop bound, a classic off-by-one that also makes the *answer* slightly wrong whenever the target could equal `undefined`.

**Dry run (call `countedScan([5, 6, 7], 9)` after the fix):**

| index | `index < 3`? | steps | items[index] equals 9? |
|---|---|---|---|
| 0 | yes | 1 | no (5) |
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | yes | 3 | no (7) |
| 3 | no, stop | 3 | |

**Time complexity:** at most `n` looks, where `n` is the array length: best case 1, worst case `n`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty array now costs 0 steps. A repeated value is found at its first position.

**Additional test:** `([4, 4], 4)` returns `{ found: true, steps: 1 }` (also asserted above).

### Solution 12: Fix the Misplaced Counter

```js
const assert = require('node:assert/strict');

function firstNegativeWithSteps(numbers) {
  let steps = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1; // the look happens before the test
    if (numbers[index] < 0) {
      return { index, steps };
    }
  }
  return { index: -1, steps };
}

assert.deepEqual(firstNegativeWithSteps([4, -2, 7]), { index: 1, steps: 2 });
assert.deepEqual(firstNegativeWithSteps([3, 5]), { index: -1, steps: 2 });
assert.deepEqual(firstNegativeWithSteps([-1]), { index: 0, steps: 1 });
assert.deepEqual(firstNegativeWithSteps([]), { index: -1, steps: 0 });
assert.deepEqual(firstNegativeWithSteps([1, 2, 3, -4]), { index: 3, steps: 4 }); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** In the buggy version the `steps += 1` came after the `if`. When the `if` fired, `return` left the function before the counter line could run, so the winning look was never counted. Putting the counter first means every item that is examined is counted before any decision about it.

**Dry run (call `firstNegativeWithSteps([4, -2, 7])`):**

| Pass | index | steps after `steps += 1` | numbers[index] | negative? |
|---|---|---|---|---|
| 1 | 0 | 1 | 4 | no |
| 2 | 1 | 2 | -2 | yes, return `{ index: 1, steps: 2 }` |

**Time complexity:** between 1 and `n` looks (best and worst case), where `n` is the array length: the worst case grows in step with `n`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** A list with no negative number costs `n` steps. A negative first number costs 1.

**Additional test:** `[1, 2, 3, -4]` gives `{ index: 3, steps: 4 }` (also asserted above).

### Solution 13: Forward or Backward

```js
const assert = require('node:assert/strict');

function compareScanDirections(items, target) {
  let forwardSteps = 0;
  for (let index = 0; index < items.length; index += 1) {
    forwardSteps += 1;
    if (items[index] === target) {
      break;
    }
  }

  let backwardSteps = 0;
  for (let index = items.length - 1; index >= 0; index -= 1) {
    backwardSteps += 1;
    if (items[index] === target) {
      break;
    }
  }

  let cheaper = 'tie';
  if (forwardSteps < backwardSteps) {
    cheaper = 'forward';
  } else if (backwardSteps < forwardSteps) {
    cheaper = 'backward';
  }
  return { forwardSteps, backwardSteps, cheaper };
}

const list = [5, 8, 1, 9, 3];
assert.deepEqual(compareScanDirections(list, 5), { forwardSteps: 1, backwardSteps: 5, cheaper: 'forward' });
assert.deepEqual(compareScanDirections(list, 3), { forwardSteps: 5, backwardSteps: 1, cheaper: 'backward' });
assert.deepEqual(compareScanDirections(list, 1), { forwardSteps: 3, backwardSteps: 3, cheaper: 'tie' });
assert.deepEqual(compareScanDirections(list, 99), { forwardSteps: 5, backwardSteps: 5, cheaper: 'tie' });
assert.deepEqual(compareScanDirections([], 1), { forwardSteps: 0, backwardSteps: 0, cheaper: 'tie' }); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Each scan has its own counter and counts the same kind of step (one look at one item). `break` leaves a loop at the first match, after the counter has already been raised for that look. Neither direction is better overall: which one wins depends on where the target sits, which is the lesson of best, worst and average cases.

**Dry run (call `compareScanDirections([5, 8, 1, 9, 3], 3)`):**

| Scan | index | step count | item | match? |
|---|---|---|---|---|
| forward | 0 | 1 | 5 | no |
| forward | 1 to 4 | 2 to 5 | 8, 1, 9, 3 | yes at index 4 |
| backward | 4 | 1 | 3 | yes, stop |

Forward 5, backward 1, so `'backward'`.

**Time complexity:** each scan makes at most `n` looks (`n` is the array length), so the work grows in step with `n`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** A missing target costs both scans `n` steps (tie). An empty array costs 0 and 0 (tie).

**Additional test:** The empty list returns a tie with 0 and 0 (also asserted above).

### Solution 14: Steps Per Item

```js
const assert = require('node:assert/strict');

function stepsPerItem(rows) {
  const ratios = [];
  for (const row of rows) {
    if (row.n === 0) {
      ratios.push(0);
    } else {
      ratios.push(Math.round((row.steps / row.n) * 100) / 100);
    }
  }
  return ratios;
}

assert.deepEqual(stepsPerItem([{ n: 10, steps: 10 }, { n: 100, steps: 100 }]), [1, 1]);
assert.deepEqual(stepsPerItem([{ n: 10, steps: 45 }, { n: 100, steps: 4950 }]), [4.5, 49.5]);
assert.deepEqual(stepsPerItem([{ n: 0, steps: 0 }]), [0]);
assert.deepEqual(stepsPerItem([]), []);
assert.deepEqual(stepsPerItem([{ n: 8, steps: 3 }, { n: 16, steps: 4 }]), [0.38, 0.25]); // additional test: slower than linear
console.log('Solution 14: all tests passed');
```

**Approach:** Dividing the steps by the input size removes the part of the growth that is "just more items". What remains tells the shape: a flat column means growth in step with `n`; a column that climbs means growth faster than that (the pair counts above climb by about 10 when `n` is multiplied by 10); a column that falls means growth slower than `n` (halving steps 3 and 4 give 0.38 and 0.25). `Math.round(x * 100) / 100` keeps two decimals, and the guard for `n = 0` avoids dividing by zero.

**Dry run (call `stepsPerItem([{ n: 10, steps: 45 }, { n: 100, steps: 4950 }])`):**

| row | steps / n | after `Math.round(x * 100) / 100` | ratios after |
|---|---|---|---|
| `n: 10, steps: 45` | 4.5 | 4.5 | `[4.5]` |
| `n: 100, steps: 4950` | 49.5 | 49.5 | `[4.5, 49.5]` |

**Time complexity:** one division per row, so the work grows in step with the number of rows.

**Space complexity:** The output has one number per row, so it grows in step with the number of rows. Beyond the output, constant auxiliary space.

**Edge cases:** `n = 0` is answered with 0 instead of dividing. An empty table gives `[]`.

**Additional test:** Rows `(8, 3)` and `(16, 4)` give `[0.38, 0.25]` (also asserted above): the steps per item fall, so the growth is slower than linear.

### Solution 15: What Is n Here

```js
const assert = require('node:assert/strict');

function costOfTwoLoops(value) {
  let countingUp = 0;
  for (let number = 1; number <= value; number += 1) {
    countingUp += 1;
  }

  let countingDigits = 0;
  let remaining = value;
  while (remaining > 0) {
    remaining = Math.floor(remaining / 10);
    countingDigits += 1;
  }
  return { countingUp, countingDigits };
}

assert.deepEqual(costOfTwoLoops(1000), { countingUp: 1000, countingDigits: 4 });
assert.deepEqual(costOfTwoLoops(9), { countingUp: 9, countingDigits: 1 });
assert.deepEqual(costOfTwoLoops(1), { countingUp: 1, countingDigits: 1 });
assert.deepEqual(costOfTwoLoops(100000), { countingUp: 100000, countingDigits: 6 }); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Both loops are correct and both are "loops over a number", yet they measure different quantities. The first runs once per number up to `value`, so its cost is the **value**. The second runs once per decimal digit, so its cost is the **number of digits**, about the length of the written number. Whenever a function receives a plain number, state which quantity `n` stands for before you describe the cost.

**Dry run (call `costOfTwoLoops(1000)`, second loop only):**

| Pass | remaining before | remaining after | countingDigits |
|---|---|---|---|
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | 100 | 10 | 2 |
| 3 | 10 | 1 | 3 |
| 4 | 1 | 0 | 4 |

**Time complexity:** the first loop takes `value` steps (grows in step with the value). The second takes about one step per digit, which grows very slowly: ten times the value adds one step.

**Space complexity:** Constant auxiliary space.

**Edge cases:** `value = 1` costs 1 and 1. Powers of ten such as `100000` have one more digit than the number just below them.

**Additional test:** `100000` gives `{ countingUp: 100000, countingDigits: 6 }` (also asserted above).

### Solution 16: Characters Looked At

```js
const assert = require('node:assert/strict');

function countVowelsWithSteps(text) {
  let vowels = 0;
  let steps = 0;
  for (const character of text) {
    steps += 1;
    if (character === 'a' || character === 'e' || character === 'i' || character === 'o' || character === 'u') {
      vowels += 1;
    }
  }
  return { vowels, steps };
}

assert.deepEqual(countVowelsWithSteps('banana'), { vowels: 3, steps: 6 });
assert.deepEqual(countVowelsWithSteps('rhythm'), { vowels: 0, steps: 6 });
assert.deepEqual(countVowelsWithSteps(''), { vowels: 0, steps: 0 });
assert.deepEqual(countVowelsWithSteps('a b'), { vowels: 1, steps: 3 }); // additional test: the space is looked at
console.log('Solution 16: all tests passed');
```

**Approach:** `for (const character of text)` visits each character once, so `steps` ends up equal to the length of the string, `n`. The vowel counter is separate: it changes only when the test is true. The two counters tell different stories: `steps` depends only on the length, `vowels` depends on the letters.

**Dry run (call `countVowelsWithSteps('bad')`):**

| Pass | character | steps | vowels |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | a | 2 | 1 |
| 3 | d | 3 | 1 |

**Time complexity:** one look per character, so the work grows in step with `n`, the string length.

**Space complexity:** Constant auxiliary space. The loop does not copy the string.

**Edge cases:** The empty string gives 0 and 0. Upper-case letters are not vowels by this problem's rule.

**Additional test:** `'a b'` has three characters (the space counts), so `steps` is 3 (also asserted above).

### Solution 17: A Clock That Counts Steps

```js
const assert = require('node:assert/strict');

function createStepClock() {
  let ticks = 0;
  return {
    tick() {
      ticks += 1;
    },
    now() {
      return ticks;
    },
    measure(task) {
      const before = ticks;
      task();
      return ticks - before;
    },
  };
}

const clock = createStepClock();
assert.equal(clock.now(), 0);
clock.tick();
clock.tick();
assert.equal(clock.now(), 2);
assert.equal(clock.measure(() => {
  clock.tick();
  clock.tick();
  clock.tick();
}), 3);
assert.equal(clock.now(), 5);

// Additional test: measure a real algorithm, and check that clocks do not share a count.
function addAll(items, theClock) {
  let total = 0;
  for (const item of items) {
    total += item;
    theClock.tick();
  }
  return total;
}
const other = createStepClock();
assert.equal(other.measure(() => addAll([4, 5, 6, 7], other)), 4);
assert.equal(clock.now(), 5);
console.log('Solution 17: all tests passed');
```

**Approach:** The variable `ticks` is created inside `createStepClock`, so each clock gets its own. The three returned functions all remember it (a closure). `measure` subtracts the time before the task from the time after, which gives the ticks that happened in between, and it never resets the clock. Because nothing reads the real time, two runs always print the same numbers.

**Dry run (the example calls on one clock):**

| Call | `ticks` before | `ticks` after | returns |
|---|---|---|---|
| `now()` | 0 | 0 | 0 |
| `tick()` twice | 0 | 2 | |
| `now()` | 2 | 2 | 2 |
| `measure(task with 3 ticks)` | 2 | 5 | 5 - 2 = 3 |
| `now()` | 5 | 5 | 5 |

**Time complexity:** each clock function does one step, so the work does not grow. `measure` adds the cost of the task it runs.

**Space complexity:** Constant auxiliary space per clock: one number.

**Edge cases:** Measuring an empty task returns 0. A second clock starts at 0 and does not change the first (asserted above).

**Additional test:** `other.measure(() => addAll([4, 5, 6, 7], other))` is 4, one tick per addition, and the first clock still reads 5 (also asserted above).

### Solution 18: Multiply by Adding

```js
const assert = require('node:assert/strict');

function multiplyByAdding(a, b) {
  let product = 0;
  let additions = 0;
  for (let repeat = 0; repeat < b; repeat += 1) {
    product += a;
    additions += 1;
  }
  return { product, additions };
}

assert.deepEqual(multiplyByAdding(6, 4), { product: 24, additions: 4 });
assert.deepEqual(multiplyByAdding(5, 0), { product: 0, additions: 0 });
assert.deepEqual(multiplyByAdding(0, 9), { product: 0, additions: 9 });
assert.deepEqual(multiplyByAdding(4, 1000), { product: 4000, additions: 1000 }); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** The loop runs `b` times and adds `a` each time, so `b` alone decides the cost. That is why `0 * 9` is still nine additions: the loop does not know that `a` is 0. The cost is a function of the input's **value** `b`, the same situation as Problem 15.

**Dry run (call `multiplyByAdding(6, 4)`):**

| Pass | repeat | product | additions |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | 1 | 12 | 2 |
| 3 | 2 | 18 | 3 |
| 4 | 3 | 24 | 4 |

**Time complexity:** exactly `b` additions, so the work grows in step with the value of `b`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** `b = 0` gives 0 additions. `a = 0` still costs `b` additions.

**Additional test:** `multiplyByAdding(4, 1000)` needs 1000 additions (also asserted above), the cost that Problem 20 removes.

### Solution 19: Two Counters, One Pass

```js
const assert = require('node:assert/strict');

function largestWithMeter(numbers) {
  if (numbers.length === 0) {
    return { largest: null, comparisons: 0, updates: 0 };
  }
  let largest = numbers[0];
  let comparisons = 0;
  let updates = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    comparisons += 1;
    if (numbers[index] > largest) {
      largest = numbers[index];
      updates += 1;
    }
  }
  return { largest, comparisons, updates };
}

assert.deepEqual(largestWithMeter([1, 2, 3, 4]), { largest: 4, comparisons: 3, updates: 3 });
assert.deepEqual(largestWithMeter([4, 3, 2, 1]), { largest: 4, comparisons: 3, updates: 0 });
assert.deepEqual(largestWithMeter([5]), { largest: 5, comparisons: 0, updates: 0 });
assert.deepEqual(largestWithMeter([]), { largest: null, comparisons: 0, updates: 0 });
assert.deepEqual(largestWithMeter([2, 9, 4, 9, 11]), { largest: 11, comparisons: 4, updates: 2 }); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Each counter sits where its own step happens. `comparisons` is raised before the `if`, so it counts every pass. `updates` is raised inside the `if`, so it counts only the passes that change `largest`. The first number is the starting guess and costs neither. Equal numbers are not updates because the test is `>`, not `>=`.

**Dry run (call `largestWithMeter([2, 9, 4, 9, 11])`):**

| index | number | comparisons | bigger than `largest`? | updates | largest |
|---|---|---|---|---|---|
| start | | 0 | | 0 | 2 |
| 1 | 9 | 1 | yes | 1 | 9 |
| 2 | 4 | 2 | no | 1 | 9 |
| 3 | 9 | 3 | no (equal) | 1 | 9 |
| 4 | 11 | 4 | yes | 2 | 11 |

**Time complexity:** `n - 1` comparisons always, so the work grows in step with `n`. The number of updates is between 0 and `n - 1`, depending on the order of the numbers.

**Space complexity:** Constant auxiliary space.

**Edge cases:** Empty array returns the null answer. A single number has 0 comparisons and 0 updates.

**Additional test:** `[2, 9, 4, 9, 11]` gives 4 comparisons and 2 updates (also asserted above).

### Solution 20: Fewer Additions

```js
const assert = require('node:assert/strict');

function multiplyByAddingFewer(a, b) {
  const smaller = Math.min(a, b);
  const larger = Math.max(a, b);
  let product = 0;
  let additions = 0;
  for (let repeat = 0; repeat < smaller; repeat += 1) {
    product += larger;
    additions += 1;
  }
  return { product, additions };
}

assert.deepEqual(multiplyByAddingFewer(4, 1000), { product: 4000, additions: 4 });
assert.deepEqual(multiplyByAddingFewer(1000, 4), { product: 4000, additions: 4 });
assert.deepEqual(multiplyByAddingFewer(0, 9), { product: 0, additions: 0 });
assert.deepEqual(multiplyByAddingFewer(7, 7), { product: 49, additions: 7 }); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** The product is the same in either order, so we are free to choose the order that costs less. A loop that adds `larger` exactly `smaller` times does `min(a, b)` additions, while Problem 18's loop did `b`. This is a first example of **improving an algorithm by reasoning about cost** instead of changing what it computes: the answers are identical and the step counts are not.

**Dry run (call `multiplyByAddingFewer(4, 1000)`):**

| Step | smaller | larger | product | additions |
|---|---|---|---|---|
| start | 4 | 1000 | 0 | 0 |
| after 1 pass | 4 | 1000 | 1000 | 1 |
| after 2 passes | 4 | 1000 | 2000 | 2 |
| after 3 passes | 4 | 1000 | 3000 | 3 |
| after 4 passes | 4 | 1000 | 4000 | 4 |

**Time complexity:** `min(a, b)` additions: never more than the plain version, and tiny when one number is small.

**Space complexity:** Constant auxiliary space.

**Edge cases:** If either number is 0, the smaller is 0 and no addition happens. Equal numbers cost that many additions.

**Additional test:** `(7, 7)` costs 7 additions (also asserted above).

### Solution 21: Average Steps for a Hit

```js
const assert = require('node:assert/strict');

function stepsToFindItem(items, target) {
  let steps = 0;
  for (const item of items) {
    steps += 1;
    if (item === target) {
      return steps;
    }
  }
  return steps;
}

function hitStepTotals(items) {
  let totalSteps = 0;
  for (const target of items) {
    totalSteps += stepsToFindItem(items, target);
  }
  return { totalSteps, positions: items.length };
}

assert.deepEqual(hitStepTotals([40, 15, 70, 25]), { totalSteps: 10, positions: 4 });
assert.deepEqual(hitStepTotals([9]), { totalSteps: 1, positions: 1 });
assert.deepEqual(hitStepTotals([]), { totalSteps: 0, positions: 0 });
const eight = hitStepTotals([1, 2, 3, 4, 5, 6, 7, 8]); // additional test
assert.deepEqual(eight, { totalSteps: 36, positions: 8 });
assert.equal(eight.totalSteps / eight.positions, (8 + 1) / 2);
console.log('Solution 21: all tests passed');
```

**Approach:** No randomness is needed for an average: visit every position once and add up the costs. Finding the item at position `p` (counting from 0) costs `p + 1` steps, so the totals are `1 + 2 + ... + n = n * (n + 1) / 2`, and the average is `(n + 1) / 2`. Returning the total and the count (instead of dividing) keeps the answers exact whole numbers.

**Dry run (call `hitStepTotals([40, 15, 70, 25])`):**

| target | steps to find it | totalSteps after |
|---|---|---|
| 40 | 1 | 1 |
| 15 | 2 | 3 |
| 70 | 3 | 6 |
| 25 | 4 | 10 |

**Time complexity:** `n` searches of up to `n` steps: the steps counted add up to `n * (n + 1) / 2`, which grows with the square of `n` (`n` is the array length). The *average search* costs about `n / 2`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty array has no positions and no steps. The distinct-values promise matters: with duplicates the search would stop at the first copy.

**Additional test:** For eight items the total is 36 and the average `36 / 8 = 4.5` equals `(8 + 1) / 2` (also asserted above).

### Solution 22: Cost of Every Case

```js
const assert = require('node:assert/strict');

function stepsToFindItem(items, target) {
  let steps = 0;
  for (const item of items) {
    steps += 1;
    if (item === target) {
      return steps;
    }
  }
  return steps;
}

function searchCostSummary(items) {
  const targets = [...items, 0]; // every item, then a value that is missing
  let best = stepsToFindItem(items, targets[0]);
  let worst = best;
  let total = 0;
  for (const target of targets) {
    const steps = stepsToFindItem(items, target);
    if (steps < best) {
      best = steps;
    }
    if (steps > worst) {
      worst = steps;
    }
    total += steps;
  }
  return { best, worst, total, cases: targets.length };
}

assert.deepEqual(searchCostSummary([10, 20, 30]), { best: 1, worst: 3, total: 9, cases: 4 });
assert.deepEqual(searchCostSummary([7]), { best: 1, worst: 1, total: 2, cases: 2 });
assert.deepEqual(searchCostSummary([]), { best: 0, worst: 0, total: 0, cases: 1 });
assert.deepEqual(searchCostSummary([5, 3, 8, 1, 9]), { best: 1, worst: 5, total: 20, cases: 6 }); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** The list of every possible situation is "each item as the target, plus one missing target". For each we measure the steps and keep the smallest, the largest and the sum. `best` and `worst` start from the first measured value so that an empty array (whose only case costs 0) still returns sensible numbers. The summary shows that for `n` items the best case is 1, the worst is `n`, and the average over all `n + 1` cases is a bit above `n / 2`.

**Dry run (call `searchCostSummary([10, 20, 30])`):**

| target | steps | best | worst | total |
|---|---|---|---|---|
| 10 | 1 | 1 | 1 | 1 |
| 20 | 2 | 1 | 2 | 3 |
| 30 | 3 | 1 | 3 | 6 |
| 0 (missing) | 3 | 1 | 3 | 9 |

**Time complexity:** `n + 1` searches of up to `n` steps, about `n * n` steps in all: grows with the square of `n` (`n` is the array length).

**Space complexity:** The `targets` array holds `n + 1` numbers, so extra memory grows in step with `n`. (Counting the input and output as well, total space also grows in step with `n`.)

**Edge cases:** For an empty array the only target is `0` and costs 0 steps. A single item: both cases cost 1.

**Additional test:** Five items: hits cost 1+2+3+4+5 = 15 and the miss 5, so the total is 20 (also asserted above).

### Solution 23: Duplicates by Pairs

```js
const assert = require('node:assert/strict');

function firstDuplicatePair(items) {
  let comparisons = 0;
  for (let firstIndex = 0; firstIndex < items.length; firstIndex += 1) {
    for (let secondIndex = firstIndex + 1; secondIndex < items.length; secondIndex += 1) {
      comparisons += 1;
      if (items[firstIndex] === items[secondIndex]) {
        return { firstIndex, secondIndex, comparisons };
      }
    }
  }
  return { firstIndex: -1, secondIndex: -1, comparisons };
}

assert.deepEqual(firstDuplicatePair([3, 8, 5, 8]), { firstIndex: 1, secondIndex: 3, comparisons: 5 });
assert.deepEqual(firstDuplicatePair([1, 2, 3]), { firstIndex: -1, secondIndex: -1, comparisons: 3 });
assert.deepEqual(firstDuplicatePair([4, 4]), { firstIndex: 0, secondIndex: 1, comparisons: 1 });
assert.deepEqual(firstDuplicatePair([]), { firstIndex: -1, secondIndex: -1, comparisons: 0 });
assert.deepEqual(firstDuplicatePair([1, 2, 3, 4, 5, 6]), { firstIndex: -1, secondIndex: -1, comparisons: 15 }); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** This is the pair-visiting loop of Example 3 in the lesson with a test inside. The counter goes before the comparison so the winning comparison is counted, and the `return` inside the inner loop is the early exit. If both loops finish, nothing matched, and the counter holds every pair: `n * (n - 1) / 2`.

**Dry run (call `firstDuplicatePair([3, 8, 5, 8])`):**

| comparisons | firstIndex | secondIndex | items compared | equal? |
|---|---|---|---|---|
| 1 | 0 | 1 | 3 and 8 | no |
| 2 | 0 | 2 | 3 and 5 | no |
| 3 | 0 | 3 | 3 and 8 | no |
| 4 | 1 | 2 | 8 and 5 | no |
| 5 | 1 | 3 | 8 and 8 | yes, return |

**Time complexity:** best case 1 comparison; worst case (no duplicate) `n * (n - 1) / 2`, which grows with the square of `n` (`n` is the array length).

**Space complexity:** Constant auxiliary space.

**Edge cases:** Empty and one-item arrays make no comparison. Three or more equal numbers are reported at the first pair in loop order.

**Additional test:** Six distinct numbers make all 15 comparisons (also asserted above).

### Solution 24: Duplicates With a Set

```js
const assert = require('node:assert/strict');

function duplicateCostComparison(items) {
  let pairComparisons = 0;
  let pairsDone = false;
  for (let first = 0; first < items.length && !pairsDone; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      pairComparisons += 1;
      if (items[first] === items[second]) {
        pairsDone = true;
        break;
      }
    }
  }

  const seen = new Set();
  let setChecks = 0;
  for (const item of items) {
    setChecks += 1;
    if (seen.has(item)) {
      break;
    }
    seen.add(item);
  }
  return { pairComparisons, setChecks };
}

assert.deepEqual(duplicateCostComparison([3, 8, 5, 8]), { pairComparisons: 5, setChecks: 4 });
assert.deepEqual(duplicateCostComparison([1, 2, 3, 4]), { pairComparisons: 6, setChecks: 4 });
assert.deepEqual(duplicateCostComparison([7, 7]), { pairComparisons: 1, setChecks: 2 });
assert.deepEqual(duplicateCostComparison([]), { pairComparisons: 0, setChecks: 0 });

const many = []; // additional test: 200 distinct numbers, the worst case for both
for (let value = 0; value < 200; value += 1) {
  many.push(value);
}
assert.deepEqual(duplicateCostComparison(many), { pairComparisons: 19900, setChecks: 200 });
console.log('Solution 24: all tests passed');
```

**Approach:** The two algorithms are measured on the same input with the same kind of unit (one comparison for pairs, one `Set` check for the set). The pairs version needs a flag, `pairsDone`, because `break` only leaves the inner loop and the outer loop must stop too. The set version checks first, then adds, so a duplicate is caught when it appears a second time. The `Set` check counted as one step is a simplification, which the hash table topics examine.

**Dry run (call `duplicateCostComparison([7, 7])`):**

| Algorithm | Step | What happens | count |
|---|---|---|---|
| pairs | 1 | compare items 0 and 1: equal, stop | 1 |
| set | 1 | `has(7)` is false, add 7 | 1 |
| set | 2 | `has(7)` is true, stop | 2 |

**Time complexity:** pairs: up to `n * (n - 1) / 2` comparisons (grows with the square of `n`). Set: up to `n` checks (grows in step with `n`). `n` is the array length.

**Space complexity:** Pairs uses constant auxiliary space. The set version keeps up to `n` items in the `Set`, so its extra memory grows in step with `n`: it buys speed with memory.

**Edge cases:** Empty input costs 0 for both. A duplicate pair at the very front can make pairs cheaper on small lists, as in `[7, 7]`.

**Additional test:** For 200 distinct numbers the counts are 19,900 and 200 (also asserted above).

### Solution 25: Sorted Check Cost

```js
const assert = require('node:assert/strict');

function isSortedWithSteps(numbers) {
  let steps = 0;
  for (let index = 0; index + 1 < numbers.length; index += 1) {
    steps += 1;
    if (numbers[index] > numbers[index + 1]) {
      return { sorted: false, steps };
    }
  }
  return { sorted: true, steps };
}

assert.deepEqual(isSortedWithSteps([1, 2, 3, 4]), { sorted: true, steps: 3 });
assert.deepEqual(isSortedWithSteps([5, 1, 2, 3]), { sorted: false, steps: 1 });
assert.deepEqual(isSortedWithSteps([1, 2, 9, 4, 5]), { sorted: false, steps: 3 });
assert.deepEqual(isSortedWithSteps([7]), { sorted: true, steps: 0 });
assert.deepEqual(isSortedWithSteps([]), { sorted: true, steps: 0 });
assert.deepEqual(isSortedWithSteps([2, 2, 3]), { sorted: true, steps: 2 }); // additional test: equal neighbours are fine
console.log('Solution 25: all tests passed');
```

**Approach:** The loop condition `index + 1 < numbers.length` keeps the right-hand neighbour inside the array, so an array of `n` items has `n - 1` neighbour pairs. The counter is raised before each comparison, and the first descent ends the work. The cheapest arrays (broken at the first pair) cost 1, and the dearest (fully sorted) cost `n - 1`: same length, very different cost.

**Dry run (call `isSortedWithSteps([1, 2, 9, 4, 5])`):**

| index | steps | pair compared | descent? |
|---|---|---|---|
| 0 | 1 | 1 and 2 | no |
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | 3 | 9 and 4 | yes, return `{ sorted: false, steps: 3 }` |

**Time complexity:** best case 1 step; worst case (a sorted array) `n - 1` steps, which grows in step with `n` (`n` is the array length).

**Space complexity:** Constant auxiliary space.

**Edge cases:** Zero or one item has no pairs, so 0 steps and `sorted: true`.

**Additional test:** `[2, 2, 3]` is sorted because equal neighbours do not break the order (also asserted above).

### Solution 26: Grid Visits

```js
const assert = require('node:assert/strict');

function findInGridWithSteps(grid, target) {
  let steps = 0;
  for (let row = 0; row < grid.length; row += 1) {
    for (let column = 0; column < grid[row].length; column += 1) {
      steps += 1;
      if (grid[row][column] === target) {
        return { row, column, steps };
      }
    }
  }
  return { row: -1, column: -1, steps };
}

const grid = [[1, 2, 3], [4, 5, 6]];
assert.deepEqual(findInGridWithSteps(grid, 5), { row: 1, column: 1, steps: 5 });
assert.deepEqual(findInGridWithSteps(grid, 1), { row: 0, column: 0, steps: 1 });
assert.deepEqual(findInGridWithSteps(grid, 9), { row: -1, column: -1, steps: 6 });
assert.deepEqual(findInGridWithSteps([], 1), { row: -1, column: -1, steps: 0 });
assert.deepEqual(findInGridWithSteps([[7, 7], [7, 7], [7, 8]], 8), { row: 2, column: 1, steps: 6 }); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** Two nested loops visit the cells in row-by-row order, and the counter sits in the inner loop so that each cell costs one step. The input has two sizes: `rows` and `columns`. A missing target costs `rows * columns`, the number of cells. Doubling both sizes therefore makes the worst case four times as big.

**Dry run (call `findInGridWithSteps([[1, 2, 3], [4, 5, 6]], 5)`):**

| steps | row | column | cell | equals 5? |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | no |
| 2 | 0 | 1 | 2 | no |
| 3 | 0 | 2 | 3 | no |
| 4 | 1 | 0 | 4 | no |
| 5 | 1 | 1 | 5 | yes, return |

**Time complexity:** best case 1 step; worst case `rows * columns` steps (the number of cells, call it `n`, so the work grows in step with `n`).

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty grid has no cells (0 steps). A grid of empty rows also costs 0.

**Additional test:** The 8 in the last cell of a 3-by-2 grid costs all 6 steps (also asserted above).

### Solution 27: Spy on a Callback

```js
const assert = require('node:assert/strict');

function countCalls(fn) {
  let calls = 0;
  const spy = (...args) => {
    calls += 1;
    return fn(...args);
  };
  const getCalls = () => calls;
  return { spy, getCalls };
}

const counted = countCalls((x) => x * 2);
assert.equal(counted.getCalls(), 0);
assert.equal(counted.spy(4), 8);
assert.equal(counted.spy(5), 10);
assert.equal(counted.getCalls(), 2);

const joiner = countCalls((a, b) => a + '-' + b); // additional test: several arguments, separate counters
assert.equal(joiner.spy('x', 'y'), 'x-y');
assert.equal(joiner.getCalls(), 1);
assert.equal(counted.getCalls(), 2);
console.log('Solution 27: all tests passed');
```

**Approach:** The variable `calls` belongs to one invocation of `countCalls`, so every wrapper has its own private counter. `spy` increases it and then returns whatever `fn` returns, so code using the spy sees the same results as before. The rest parameter `...args` collects any number of arguments and `fn(...args)` hands them all on, which keeps the wrapper working for callbacks that expect an index or an array too.

**Dry run (the example calls):**

| Call | `calls` after | returned |
|---|---|---|
| `getCalls()` | 0 | 0 |
| `spy(4)` | 1 | 8 |
| `spy(5)` | 2 | 10 |
| `getCalls()` | 2 | 2 |

**Time complexity:** each spy call adds one step to whatever the wrapped function costs, so the wrapper adds constant work per call.

**Space complexity:** Constant auxiliary space per wrapper: one counter.

**Edge cases:** Calling `getCalls()` before any `spy` call returns 0. A second wrapper from another `countCalls` call starts at 0 independently.

**Additional test:** A two-argument function works through the spy, and the first counter is unaffected (also asserted above).

### Solution 28: Cost of a Pipeline

```js
const assert = require('node:assert/strict');

function countCalls(fn) {
  let calls = 0;
  const spy = (...args) => {
    calls += 1;
    return fn(...args);
  };
  return { spy, getCalls: () => calls };
}

function pipelineCalls(items, keep, transform) {
  const keepCounter = countCalls(keep);
  const transformCounter = countCalls(transform);
  const result = items.filter(keepCounter.spy).map(transformCounter.spy);
  return { result, keepCalls: keepCounter.getCalls(), transformCalls: transformCounter.getCalls() };
}

const isEven = (x) => x % 2 === 0;
const double = (x) => x * 2;
assert.deepEqual(pipelineCalls([1, 2, 3, 4, 5, 6], isEven, double), { result: [4, 8, 12], keepCalls: 6, transformCalls: 3 });
assert.deepEqual(pipelineCalls([1, 3], isEven, double), { result: [], keepCalls: 2, transformCalls: 0 });
assert.deepEqual(pipelineCalls([], () => true, (x) => x), { result: [], keepCalls: 0, transformCalls: 0 });
assert.deepEqual(pipelineCalls([2, 4, 6], isEven, double), { result: [4, 8, 12], keepCalls: 3, transformCalls: 3 }); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** We cannot edit `filter` and `map`, but we can count how often they call the functions we give them. Each callback has its own spy so the two counts stay separate. `filter` is defined to call `keep` once for every item, so `keepCalls` always equals the array length. `map` runs on the shorter, already-filtered list, so `transformCalls` equals the number of items that passed. The call counts are fixed by the language rules, so they are identical on every run. The lesson: the **order** of a pipeline decides how many times the expensive step runs.

**Dry run (call `pipelineCalls([1, 2, 3, 4], isEven, double)`):**

| Stage | callback calls | outcome |
|---|---|---|
| `filter` | `keep(1)`, `keep(2)`, `keep(3)`, `keep(4)`: 4 calls | kept: 2 and 4 |
| `map` | `transform(2)`, `transform(4)`: 2 calls | result `[4, 8]` |

**Time complexity:** `n` calls to `keep` plus `k` calls to `transform`, where `n` is the array length and `k <= n` is the number of items kept: the work grows in step with `n`.

**Space complexity:** `filter` creates an intermediate array of up to `n` items and `map` another of `k` items, so extra memory grows in step with `n`.

**Edge cases:** An empty array makes no calls. If nothing passes, `map` is never asked to transform anything.

**Additional test:** When every item passes, both callbacks run 3 times (also asserted above).

### Solution 29: Calls to Add a List

```js
const assert = require('node:assert/strict');

function sumListWithCalls(numbers) {
  let calls = 0;

  function addFrom(index) {
    calls += 1;
    if (index === numbers.length) {
      return 0;
    }
    return numbers[index] + addFrom(index + 1);
  }

  const total = addFrom(0);
  return { total, calls };
}

assert.deepEqual(sumListWithCalls([4, 5, 6]), { total: 15, calls: 4 });
assert.deepEqual(sumListWithCalls([9]), { total: 9, calls: 2 });
assert.deepEqual(sumListWithCalls([]), { total: 0, calls: 1 });
assert.deepEqual(sumListWithCalls([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), { total: 55, calls: 11 }); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** Every recursive call goes through the top of `addFrom`, so the counter goes on its first line, before the base-case test; then the base-case call is counted too. The chain of calls has one call per item and one final call for "past the end". The counter lives in the outer function, so all the calls share it and `sumListWithCalls` starts it fresh each time it runs.

**Dry run (call `sumListWithCalls([4, 5, 6])`):**

| Call | index | calls | action |
|---|---|---|---|
| `addFrom(0)` | 0 | 1 | wait for `addFrom(1)` |
| `addFrom(1)` | 1 | 2 | wait for `addFrom(2)` |
| `addFrom(2)` | 2 | 3 | wait for `addFrom(3)` |
| `addFrom(3)` | 3 | 4 | base case, return 0 |
| unwinding | | | 6 + 0 = 6, then 5 + 6 = 11, then 4 + 11 = 15 |

**Time complexity:** `n + 1` calls, so the work grows in step with `n`, where `n` is the array length.

**Space complexity:** The call stack holds up to `n + 1` pending calls at once, so auxiliary space grows in step with `n`. A plain loop would need only constant extra space.

**Edge cases:** An empty array makes exactly one call (the base case). Very long arrays can overflow the call stack, which is why the constraint stops at 1000.

**Additional test:** Ten numbers cost 11 calls (also asserted above).

### Solution 30: Break-Even Size

```js
const assert = require('node:assert/strict');

function smallestSizeWhereCheaper(candidateCost, baselineCost, limit) {
  for (let n = 1; n <= limit; n += 1) {
    if (candidateCost(n) < baselineCost(n)) {
      return n;
    }
  }
  return -1;
}

assert.equal(smallestSizeWhereCheaper((n) => 50 * n, (n) => n * n, 1000), 51);
assert.equal(smallestSizeWhereCheaper((n) => 50 * n, (n) => n * n, 40), -1);
assert.equal(smallestSizeWhereCheaper((n) => 2 * n, (n) => n * n, 100), 3);
assert.equal(smallestSizeWhereCheaper((n) => n + 5, (n) => n, 100), -1); // additional test: never cheaper
console.log('Solution 30: all tests passed');
```

**Approach:** The two cost functions are the counting rules of two algorithms. Trying `n = 1, 2, 3, ...` in order and stopping at the first strict win finds the crossover. The example shows the main lesson: an algorithm whose cost is `50 * n` grows in step with `n`, and loses to `n * n` only while `n` is small. Once `n` passes 50 the square is bigger for good. A large constant factor delays the win, but cannot prevent it.

**Dry run (candidate `2 * n`, baseline `n * n`, limit 100):**

| n | candidate `2 * n` | baseline `n * n` | candidate cheaper? |
|---|---|---|---|
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | 4 | 4 | no (tie) |
| 3 | 6 | 9 | yes, return 3 |

**Time complexity:** at most `limit` iterations, each calling the two cost functions once, so the work grows in step with `limit`.

**Space complexity:** Constant auxiliary space.

**Edge cases:** A tie is not a win, so tying sizes are skipped. If the candidate is never cheaper within the limit the answer is `-1`.

**Additional test:** `n + 5` is never cheaper than `n`, so the answer is `-1` (also asserted above).

### Solution 31: Two Loops or One

```js
const assert = require('node:assert/strict');

function minMaxComparisons(numbers) {
  if (numbers.length === 0) {
    return { smallest: null, largest: null, twoLoops: 0, oneLoop: 0 };
  }

  let twoLoops = 0;
  let largest = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    twoLoops += 1;
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  let smallest = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    twoLoops += 1;
    if (numbers[index] < smallest) {
      smallest = numbers[index];
    }
  }

  let oneLoop = 0;
  let smallestAgain = numbers[0];
  let largestAgain = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    oneLoop += 2; // one comparison for each of the two checks
    if (numbers[index] > largestAgain) {
      largestAgain = numbers[index];
    }
    if (numbers[index] < smallestAgain) {
      smallestAgain = numbers[index];
    }
  }
  assert.equal(smallestAgain, smallest); // correctness first: both versions agree
  assert.equal(largestAgain, largest);
  return { smallest, largest, twoLoops, oneLoop };
}

assert.deepEqual(minMaxComparisons([4, 9, 1, 7]), { smallest: 1, largest: 9, twoLoops: 6, oneLoop: 6 });
assert.deepEqual(minMaxComparisons([5]), { smallest: 5, largest: 5, twoLoops: 0, oneLoop: 0 });
assert.deepEqual(minMaxComparisons([]), { smallest: null, largest: null, twoLoops: 0, oneLoop: 0 });
assert.deepEqual(minMaxComparisons([3, 3, 3]), { smallest: 3, largest: 3, twoLoops: 4, oneLoop: 4 }); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** The two-loop version passes over the numbers twice with one comparison per pass. The one-loop version passes once and makes two comparisons per number. In both, every later number is compared with both the largest and the smallest, so the total is `2 * (n - 1)`. **Fusing the loops removed loop overhead but no comparisons**, so the growth is identical. To really reduce the count you must skip comparisons, not merge loops. The assertions inside confirm both versions found the same answer before their costs are compared.

**Dry run (call `minMaxComparisons([4, 9, 1, 7])`):**

| Version | Pass over indexes 1, 2, 3 | steps added | running total |
|---|---|---|---|
| two loops, largest | 9, 1, 7 | 3 | 3 |
| two loops, smallest | 9, 1, 7 | 3 | 6 |
| one loop | 9, 1, 7, two checks each | 6 | 6 |

**Time complexity:** `2 * (n - 1)` comparisons for both versions, so the work grows in step with `n` (`n` is the array length).

**Space complexity:** Constant auxiliary space.

**Edge cases:** Empty input is handled first. One number costs 0. Equal numbers cost the same as different ones, because no early exit exists.

**Additional test:** `[3, 3, 3]` costs 4 comparisons both ways (also asserted above).

### Solution 32: Biggest Input You Can Afford

```js
const assert = require('node:assert/strict');

function largestSizeWithinBudget(stepsFor, budget) {
  for (let n = 1; n <= 100000; n += 1) {
    if (stepsFor(n) > budget) {
      return n - 1;
    }
  }
  return 100000;
}

assert.equal(largestSizeWithinBudget((n) => n * n, 10000), 100);
assert.equal(largestSizeWithinBudget((n) => 3 * n, 100), 33);
assert.equal(largestSizeWithinBudget((n) => 2 ** n, 1000), 9);
assert.equal(largestSizeWithinBudget((n) => 5, 10), 100000);
assert.equal(largestSizeWithinBudget((n) => n, 0), 0); // additional test: nothing fits
console.log('Solution 32: all tests passed');
```

**Approach:** Because the cost never decreases, the first size that exceeds the budget is also the end of the affordable sizes, so the answer is the size just before it. Returning `n - 1` covers the case `n = 1` too: if even size 1 is too dear the result is 0. The experiment reads the lesson's point backwards: instead of "how many steps does this size cost?" it asks "how big an input does this budget buy?", and the answer depends enormously on the growth shape: 100 for squares, 3333 for linear, 9 for doubling.

**Dry run (cost rule `2 ** n`, budget 1000):**

| n | `2 ** n` | over 1000? | action |
|---|---|---|---|
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 8 | 256 | no | continue |
| 9 | Build a Test Input of Size n | Beginner | Deterministic best-case and worst-case inputs |
| 10 | Test Your Prediction | Beginner | Checking a formula against real counts |

**Time complexity:** at most 100,000 calls to `stepsFor`, stopping early at the first size over budget.

**Space complexity:** Constant auxiliary space.

**Edge cases:** A budget of 0 returns 0 when `stepsFor(1)` is positive. A flat cost never exceeds the budget, so the cap 100000 is returned.

**Additional test:** `(n) => n` with budget 0 returns 0 (also asserted above).

### Solution 33: Growth Detective

```js
const assert = require('node:assert/strict');

function growthDetective(stepsFor) {
  const first = stepsFor(1000);
  const second = stepsFor(2000);
  if (second === first) {
    return 'constant';
  }
  if (second - first <= 3) {
    return 'very slow';
  }
  const ratio = second / first;
  if (ratio >= 1.8 && ratio <= 2.2) {
    return 'linear';
  }
  if (ratio >= 3.6 && ratio <= 4.4) {
    return 'quadratic';
  }
  return 'other';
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

assert.equal(growthDetective((n) => 7 * 3), 'constant');
assert.equal(growthDetective((n) => Math.floor(Math.log2(n))), 'very slow');
assert.equal(growthDetective((n) => 3 * n + 5), 'linear');
assert.equal(growthDetective((n) => n * n), 'quadratic');
assert.equal(growthDetective((n) => n * n * n), 'other');
assert.equal(growthDetective(stepsToComparePairs), 'quadratic'); // additional test: a real counted loop
console.log('Solution 33: all tests passed');
```

**Approach:** The doubling test needs only two measurements, and the code treats `stepsFor` as a black box. Equal counts mean no growth; a tiny difference means the count goes up by a small constant when `n` doubles; a ratio near 2 or near 4 means linear or square growth. The ratio ranges allow for formulas such as `3 * n + 5` (ratio 1.998) and `n * (n - 1) / 2` (ratio 4.002) that are close to, not exactly, a clean multiple. The additional test feeds in a genuinely counted nested loop.

**Dry run (cost rule `3 * n + 5`):**

| Step | Value |
|---|---|
| `first = stepsFor(1000)` | 3005 |
| `second = stepsFor(2000)` | 6005 |
| equal? / difference at most 3? | no / no |
| `ratio` | about 1.998 |
| in [1.8, 2.2]? | yes, return `'linear'` |

**Time complexity:** two calls to `stepsFor` plus a few comparisons. The cost of the detective is the cost of `stepsFor(2000)`, which for the pair-counting loop is about 2 million steps.

**Space complexity:** Constant auxiliary space.

**Edge cases:** The constraint that `stepsFor(1000)` is at least 5 keeps the "difference at most 3" test from catching genuine linear growth at tiny counts (5 doubling to 10 is a difference of 5). Growth that matches none of the named shapes (cubes, doubling per item) falls into `'other'`.

**Additional test:** The real pair-counting loop gives `'quadratic'` (also asserted above).

### Solution 34: Move to the Front

```js
const assert = require('node:assert/strict');

function searchOnce(list, target) {
  let steps = 0;
  for (let position = 0; position < list.length; position += 1) {
    steps += 1;
    if (list[position] === target) {
      return { position, steps };
    }
  }
  return { position: -1, steps };
}

function compareRepeatedSearches(items, queries) {
  const copy = items.slice(); // never change the caller's array
  let plainSteps = 0;
  let moveToFrontSteps = 0;
  for (const target of queries) {
    plainSteps += searchOnce(items, target).steps;
    const found = searchOnce(copy, target);
    moveToFrontSteps += found.steps;
    if (found.position > 0) {
      copy.unshift(copy.splice(found.position, 1)[0]);
    }
  }
  return { plainSteps, moveToFrontSteps };
}

const original = [1, 2, 3, 4, 5];
assert.deepEqual(compareRepeatedSearches(original, [5, 5, 5]), { plainSteps: 15, moveToFrontSteps: 7 });
assert.deepEqual(compareRepeatedSearches(original, [5, 4, 5, 4]), { plainSteps: 18, moveToFrontSteps: 14 });
assert.deepEqual(compareRepeatedSearches([1, 2, 3], [9]), { plainSteps: 3, moveToFrontSteps: 3 });
assert.deepEqual(compareRepeatedSearches([], []), { plainSteps: 0, moveToFrontSteps: 0 });
assert.deepEqual(original, [1, 2, 3, 4, 5]); // additional test: the input was not changed
console.log('Solution 34: all tests passed');
```

**Approach:** Both strategies use the same counted search, so the step rule is identical. The plain strategy searches the unchanged list, and the move-to-front strategy searches a copy that is rearranged after each hit. `copy.splice(position, 1)` removes the item and returns it in a one-item array; `[0]` takes it out; `unshift` puts it at the front. The trick helps when the same items are requested repeatedly (the common case in real programs), because popular items drift to the front. For an even spread of requests it does not help much, and the worst case of a single search is still `n`.

**Dry run (call `compareRepeatedSearches([1, 2, 3, 4, 5], [5, 5, 5])`):**

| Query | plain steps | copy before | steps in copy | copy after |
|---|---|---|---|---|
| 5 | 5 | 1,2,3,4,5 | 5 | 5,1,2,3,4 |
| 5 | 5 | 5,1,2,3,4 | 1 | 5,1,2,3,4 |
| 5 | 5 | 5,1,2,3,4 | 1 | 5,1,2,3,4 |
| total | 15 | | 7 | |

**Time complexity:** each search costs at most `n` looks (`n` is the list length), and moving an item costs another `n` shifts at most, so `q` queries cost up to about `q * n` steps in the worst case. The counted steps are the looks only.

**Space complexity:** The copy holds `n` items, so extra memory grows in step with `n`.

**Edge cases:** A missing target changes nothing. A hit already at position 0 needs no move. Empty lists and no queries give zeros.

**Additional test:** The original array is still `[1, 2, 3, 4, 5]` after the calls (also asserted above).

### Solution 35: Search Without the Bounds Check

```js
const assert = require('node:assert/strict');

function sentinelSearchWithChecks(items, target) {
  const originalLength = items.length;
  items.push(target); // the sentinel: guarantees the loop stops
  let index = 0;
  let comparisons = 1; // the first comparison happens in the loop test below
  while (items[index] !== target) {
    index += 1;
    comparisons += 1;
  }
  items.pop(); // restore the caller's array

  let boundsChecks = 0;
  boundsChecks += 1; // the only bounds check: was it a real item?
  const found = index < originalLength;
  return { index: found ? index : -1, comparisons, boundsChecks };
}

const list = [4, 8, 2];
assert.deepEqual(sentinelSearchWithChecks(list, 8), { index: 1, comparisons: 2, boundsChecks: 1 });
assert.deepEqual(sentinelSearchWithChecks(list, 9), { index: -1, comparisons: 4, boundsChecks: 1 });
assert.deepEqual(sentinelSearchWithChecks([], 5), { index: -1, comparisons: 1, boundsChecks: 1 });
assert.deepEqual(list, [4, 8, 2]); // additional test: the sentinel was removed again
assert.deepEqual(sentinelSearchWithChecks([6, 6], 6), { index: 0, comparisons: 1, boundsChecks: 1 });
console.log('Solution 35: all tests passed');
```

**Approach:** After `push(target)` the target is certainly somewhere in the array, so the `while` loop needs no "am I past the end?" check: it stops on its own. Each position costs one comparison instead of two checks. Only after the loop do we ask once whether the stop position is inside the original array (`index < originalLength`). Removing the sentinel with `pop()` leaves the caller's data exactly as it was. The saving is about half the checks per item, a constant factor: the search still grows in step with `n`.

**Dry run (call `sentinelSearchWithChecks([4, 8, 2], 9)`):**

| Step | items | index | comparisons | items[index] equals 9? |
|---|---|---|---|---|
| after push | 4, 8, 2, 9 | 0 | 1 | no (4) |
| loop pass 1 | 4, 8, 2, 9 | 1 | 2 | no (8) |
| loop pass 2 | 4, 8, 2, 9 | 2 | 3 | no (2) |
| loop pass 3 | 4, 8, 2, 9 | 3 | 4 | yes (the sentinel) |
| after pop | 4, 8, 2 | 3 | 4 | 3 is not below 3, so index -1 |

**Time complexity:** between 1 and `n + 1` comparisons (`n` is the array length), so the worst case grows in step with `n`.

**Space complexity:** Constant auxiliary space: the sentinel is added to and removed from the input array itself, so no copy is made.

**Edge cases:** An empty array finds the sentinel at index 0 and returns -1. If the target appears twice, the first position wins.

**Additional test:** After the calls, `list` is still `[4, 8, 2]` (also asserted above).

### Solution 36: Guess the Number: Count the Questions

```js
const assert = require('node:assert/strict');

function questionsToGuess(secret, high) {
  let low = 1;
  let top = high;
  let halving = 0;
  while (low < top) {
    const mid = Math.floor((low + top) / 2);
    halving += 1; // one question: "is it at most mid?"
    if (secret <= mid) {
      top = mid;
    } else {
      low = mid + 1;
    }
  }
  return { countingUp: secret, halving };
}

assert.deepEqual(questionsToGuess(37, 100), { countingUp: 37, halving: 7 });
assert.deepEqual(questionsToGuess(1, 100), { countingUp: 1, halving: 7 });
assert.deepEqual(questionsToGuess(100, 100), { countingUp: 100, halving: 6 });
assert.deepEqual(questionsToGuess(1, 1), { countingUp: 1, halving: 0 });
assert.deepEqual(questionsToGuess(500000, 1000000), { countingUp: 500000, halving: 19 }); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** Counting up asks about one number per question, so it needs exactly `secret` questions. Halving asks one question that removes about half of the remaining range, so the range shrinks `high, high/2, high/4, ...` and reaches a single number after about as many questions as halvings: the same slow growth as the halving column in the lesson's growth gallery. A range of 100 needs 6 or 7 questions and a range of one million only 19, while counting up may need a million.

**Dry run (call `questionsToGuess(37, 100)`):**

| Question | low | top | mid | `37 <= mid`? | new range |
|---|---|---|---|---|---|
| 1 | 1 | 100 | 50 | yes | 1 to 50 |
| 2 | 1 | 50 | 25 | no | 26 to 50 |
| 3 | 26 | 50 | 38 | yes | 26 to 38 |
| 4 | 26 | 38 | 32 | no | 33 to 38 |
| 5 | 33 | 38 | 35 | no | 36 to 38 |
| 6 | 36 | 38 | 37 | yes | 36 to 37 |
| 7 | 36 | 37 | 36 | no | 37 to 37, stop |

**Time complexity:** counting up: up to `high` questions (grows in step with `high`). Halving: about one more question each time `high` doubles (grows very slowly).

**Space complexity:** Constant auxiliary space.

**Edge cases:** `high = 1` needs no halving question at all. The secret at either end of the range still costs about the same number of questions.

**Additional test:** A secret of 500,000 in a million needs 19 questions (also asserted above).

### Solution 37: How Long Would a User Wait

```js
const assert = require('node:assert/strict');

function waitingVerdicts(sizes, stepsFor, stepsPerSecond) {
  const verdicts = [];
  for (const n of sizes) {
    const steps = stepsFor(n);
    if (steps * 10 < stepsPerSecond) {
      verdicts.push('instant');
    } else if (steps < stepsPerSecond) {
      verdicts.push('smooth');
    } else if (steps < 10 * stepsPerSecond) {
      verdicts.push('slow');
    } else {
      verdicts.push('too long');
    }
  }
  return verdicts;
}

const square = (n) => n * n;
assert.deepEqual(waitingVerdicts([100, 1000, 100000], square, 10000000), ['instant', 'smooth', 'too long']);
assert.deepEqual(waitingVerdicts([3000, 10000], square, 10000000), ['smooth', 'too long']);
assert.deepEqual(waitingVerdicts([100000], (n) => n, 10000000), ['instant']);
assert.deepEqual(waitingVerdicts([], square, 10000000), []);
assert.deepEqual(waitingVerdicts([5000, 6000], square, 10000000), ['slow', 'slow']); // additional test: 2.5 s and 3.6 s
console.log('Solution 37: all tests passed');
```

**Approach:** Dividing steps by the speed would give a time in seconds, but decimals such as 0.1 cannot always be stored exactly. Multiplying instead keeps every comparison in whole numbers: "under 0.1 seconds" becomes `steps * 10 < stepsPerSecond`. The checks go from the fastest verdict to the slowest. The point of the exercise: the **same machine** gives very different verdicts depending on how the steps grow with `n`. This also shows why waiting time is a poor measure of an algorithm: change `stepsPerSecond` and every verdict changes, while the step counts stay the same.

**Dry run (call `waitingVerdicts([100, 1000, 100000], square, 10000000)`):**

| n | steps | `steps * 10 < 10,000,000`? | `steps < 10,000,000`? | `steps < 100,000,000`? | verdict |
|---|---|---|---|---|---|
| 100 | 10,000 | yes | | | instant |
| 1000 | 1,000,000 | no (10,000,000 is not less) | yes | | smooth |
| 100000 | 10,000,000,000 | no | no | no | too long |

**Time complexity:** one call to `stepsFor` and a few comparisons per size, so the work grows in step with the number of sizes.

**Space complexity:** The output array has one word per size, so it grows in step with the number of sizes. Beyond the output, constant auxiliary space.

**Edge cases:** An empty `sizes` array returns `[]`. Boundary values (exactly 0.1, 1 or 10 seconds) go to the slower verdict, as asserted by the `n = 1000` case.

**Additional test:** `n = 5000` and `6000` need 25 and 36 million steps (2.5 and 3.6 seconds): `['slow', 'slow']` (also asserted above).

### Solution 38: One More Level, Twice the Work

```js
const assert = require('node:assert/strict');

function branchingCalls(depth) {
  let calls = 0;

  function visit(level) {
    calls += 1;
    if (level === 0) {
      return;
    }
    visit(level - 1);
    visit(level - 1);
  }

  visit(depth);
  return calls;
}

assert.equal(branchingCalls(0), 1);
assert.equal(branchingCalls(1), 3);
assert.equal(branchingCalls(2), 7);
assert.equal(branchingCalls(10), 2047);
assert.equal(branchingCalls(11), 2 * branchingCalls(10) + 1); // additional test: one more level doubles the work (plus one)
console.log('Solution 38: all tests passed');
```

**Approach:** The recursion tree has two children at every call above level 0, so the calls at tree depth `k` (the top call is depth 0) number `2 ** k`, and the total is `1 + 2 + 4 + ... + 2 ** depth = 2 ** (depth + 1) - 1`. The counter is on the first line of `visit`, so every call is counted, including the ones that stop at level 0. The pattern in the table is the "explosive" growth of the lesson: adding **one** level doubles the work.

**Dry run (call `branchingCalls(2)`):**

| Call | level | calls so far |
|---|---|---|
| `visit(2)` | 2 | 1 |
| `visit(1)` (first child) | 1 | 2 |
| `visit(0)` | 0 | 3 |
| `visit(0)` | 0 | 4 |
| `visit(1)` (second child) | 1 | 5 |
| `visit(0)` | 0 | 6 |
| `visit(0)` | 0 | 7 |

**Time complexity:** `2 ** (depth + 1) - 1` calls: the work doubles each time `depth` goes up by one (explosive growth).

**Space complexity:** The call stack never holds more than `depth + 1` calls at once, so auxiliary space grows in step with `depth`, much more slowly than the number of calls.

**Edge cases:** `depth = 0` makes exactly one call. The constraint stops at 16 because depth 25 would need over 60 million calls.

**Additional test:** `branchingCalls(11)` equals `2 * branchingCalls(10) + 1` (also asserted above).

### Solution 39: Comparisons in a Merge

```js
const assert = require('node:assert/strict');

function mergeComparisons(first, second) {
  const merged = [];
  let comparisons = 0;
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    comparisons += 1;
    if (first[i] <= second[j]) {
      merged.push(first[i]);
      i += 1;
    } else {
      merged.push(second[j]);
      j += 1;
    }
  }
  while (i < first.length) {
    merged.push(first[i]); // leftovers cost no comparison
    i += 1;
  }
  while (j < second.length) {
    merged.push(second[j]);
    j += 1;
  }
  return { merged, comparisons };
}

assert.deepEqual(mergeComparisons([1, 3, 5], [2, 4, 6]), { merged: [1, 2, 3, 4, 5, 6], comparisons: 5 });
assert.deepEqual(mergeComparisons([1, 2, 3], [4, 5, 6]), { merged: [1, 2, 3, 4, 5, 6], comparisons: 3 });
assert.deepEqual(mergeComparisons([4, 5, 6], [1, 2, 3]), { merged: [1, 2, 3, 4, 5, 6], comparisons: 3 });
assert.deepEqual(mergeComparisons([], [7, 8]), { merged: [7, 8], comparisons: 0 });
assert.deepEqual(mergeComparisons([2, 2], [2]), { merged: [2, 2, 2], comparisons: 2 }); // additional test: ties come from `first`
console.log('Solution 39: all tests passed');
```

**Approach:** Every comparison places exactly one item into `merged`, and the comparing stops as soon as one list is used up, because the other list's remaining items are already in order and can be copied without being compared. So the number of comparisons is the number of items placed before a list runs out: at least `min(n, m)` (when one list is entirely smaller) and at most `n + m - 1` (when the lists interleave perfectly). The same two sizes can therefore cost 3 or 5 comparisons depending on the **arrangement**, as the first two examples show.

**Dry run (call `mergeComparisons([1, 3, 5], [2, 4, 6])`):**

| comparison | i | j | compare | taken | merged after |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 <= 2 | 1 | 1 |
| 2 | 1 | 0 | 3 <= 2 is false | 2 | 1, 2 |
| 3 | 1 | 1 | 3 <= 4 | 3 | 1, 2, 3 |
| 4 | 2 | 1 | 5 <= 4 is false | 4 | 1, 2, 3, 4 |
| 5 | 2 | 2 | 5 <= 6 | 5 | 1, 2, 3, 4, 5 |
| leftover | 3 | 2 | `first` is used up; copy 6 | 6 | 1, 2, 3, 4, 5, 6 |

**Time complexity:** between `min(n, m)` and `n + m - 1` comparisons, where `n` and `m` are the two lengths, so the worst case grows in step with `n + m`. The copying adds up to `n + m` more steps, which are not comparisons.

**Space complexity:** The merged array holds `n + m` items, so extra memory grows in step with `n + m`.

**Edge cases:** An empty list means no comparison at all. Equal items are taken from `first` first (`<=`), which keeps equal items in their original order.

**Additional test:** `[2, 2]` with `[2]` needs 2 comparisons and gives `[2, 2, 2]` (also asserted above).

### Solution 40: Subtraction GCD Versus Remainder GCD

```js
const assert = require('node:assert/strict');

function gcdStepCounts(a, b) {
  let x = a;
  let y = b;
  let subtractionSteps = 0;
  while (x !== y) {
    if (x > y) {
      x = x - y;
    } else {
      y = y - x;
    }
    subtractionSteps += 1;
  }
  const bySubtraction = x;

  let first = a;
  let second = b;
  let remainderSteps = 0;
  while (second !== 0) {
    const leftover = first % second;
    first = second;
    second = leftover;
    remainderSteps += 1;
  }
  assert.equal(first, bySubtraction); // correctness first: both methods agree
  return { gcd: first, subtractionSteps, remainderSteps };
}

assert.deepEqual(gcdStepCounts(48, 18), { gcd: 6, subtractionSteps: 4, remainderSteps: 3 });
assert.deepEqual(gcdStepCounts(1000, 1), { gcd: 1, subtractionSteps: 999, remainderSteps: 1 });
assert.deepEqual(gcdStepCounts(7, 7), { gcd: 7, subtractionSteps: 0, remainderSteps: 1 });
assert.deepEqual(gcdStepCounts(100, 75), { gcd: 25, subtractionSteps: 3, remainderSteps: 2 }); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** Both loops are correct, as the assertion inside confirms. The subtraction loop removes the smaller number once per pass, so numbers that are far apart take a very long time: `(1000, 1)` needs 999 passes. The remainder loop removes **as many copies of the smaller number as fit** in a single `%` step, so the numbers shrink fast: each pair of passes at least halves the larger number. This is the first example in the course where choosing a smarter algorithm turns about a thousand steps into one, with the same answer.

**Dry run (call `gcdStepCounts(48, 18)`):**

| Method | Pass | x, y (or first, second) after | count |
|---|---|---|---|
| subtraction | 1 | 30, 18 | 1 |
| subtraction | 2 | 12, 18 | 2 |
| subtraction | 3 | 12, 6 | 3 |
| subtraction | 4 | 6, 6 (stop) | 4 |
| remainder | 1 | 18, 12 | 1 |
| remainder | 2 | 12, 6 | 2 |
| remainder | 3 | 6, 0 (stop) | 3 |

**Time complexity:** subtraction: up to about `max(a, b)` passes (grows in step with the larger number). Remainder: very few passes (grows very slowly: roughly the number of digits).

**Space complexity:** Constant auxiliary space.

**Edge cases:** Equal numbers need 0 subtraction passes and 1 remainder pass (`7 % 7` is 0). A pair where one divides the other finishes the remainder method in one pass.

**Additional test:** `(100, 75)` gives GCD 25 in 3 and 2 passes (also asserted above).

### Solution 41: Counting Divisions to Test a Prime

```js
const assert = require('node:assert/strict');

function primeDivisionCounts(n) {
  let isPrime = true;
  let divisionsAll = 0;
  for (let divisor = 2; divisor < n; divisor += 1) {
    divisionsAll += 1;
    if (n % divisor === 0) {
      isPrime = false;
      break;
    }
  }

  let isPrimeToRoot = true;
  let divisionsToRoot = 0;
  for (let divisor = 2; divisor * divisor <= n; divisor += 1) {
    divisionsToRoot += 1;
    if (n % divisor === 0) {
      isPrimeToRoot = false;
      break;
    }
  }
  assert.equal(isPrimeToRoot, isPrime); // correctness first: both versions agree
  return { isPrime, divisionsAll, divisionsToRoot };
}

assert.deepEqual(primeDivisionCounts(13), { isPrime: true, divisionsAll: 11, divisionsToRoot: 2 });
assert.deepEqual(primeDivisionCounts(100), { isPrime: false, divisionsAll: 1, divisionsToRoot: 1 });
assert.deepEqual(primeDivisionCounts(2), { isPrime: true, divisionsAll: 0, divisionsToRoot: 0 });
assert.deepEqual(primeDivisionCounts(9973), { isPrime: true, divisionsAll: 9971, divisionsToRoot: 98 }); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** If `n` has a divisor bigger than its square root, it also has a partner divisor smaller than the square root, and that partner would have stopped the loop earlier. So trying divisors past the square root can never change the answer, and version B stops at `divisor * divisor > n` (multiplying avoids `Math.sqrt` rounding). The answers agree, as the assertion checks, but for a prime the costs differ enormously: `n - 2` divisions against about `sqrt(n)`. A composite number with a small factor is cheap for both, which is the best case.

**Dry run (call `primeDivisionCounts(13)`, version B only):**

| divisor | `divisor * divisor <= 13`? | division test | divisionsToRoot |
|---|---|---|---|
| 2 | yes (4) | 13 % 2 = 1 | 1 |
| 3 | yes (9) | 13 % 3 = 1 | 2 |
| 4 | no (16), stop | | 2 |

**Time complexity:** version A: up to `n - 2` divisions for a prime (grows in step with `n`). Version B: up to about the square root of `n` (for `n = 9973` that is 98), which grows far more slowly than `n`. A composite with a small factor costs very little in both. Here `n` is the value tested.

**Space complexity:** Constant auxiliary space.

**Edge cases:** `n = 2` has no candidate divisors in either version. `n = 4` stops at the first division in both. Perfect squares such as 9 are caught when `divisor * divisor` equals `n`, because the test uses `<=`.

**Additional test:** For the prime 9973 the counts are 9971 and 98 (also asserted above).

### Solution 42: Count the Hidden Scan

```js
const assert = require('node:assert/strict');

function countRepeatsWithSteps(items) {
  let repeats = 0;
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) {
    // a hand-written indexOf: scan from the front until the first equal item
    let position = 0;
    steps += 1;
    while (items[position] !== items[index]) {
      position += 1;
      steps += 1;
    }
    if (position < index) {
      repeats += 1;
    }
  }
  return { repeats, steps };
}

assert.deepEqual(countRepeatsWithSteps([5, 7, 5, 5]), { repeats: 2, steps: 5 });
assert.deepEqual(countRepeatsWithSteps([1, 2, 3, 4]), { repeats: 0, steps: 10 });
assert.deepEqual(countRepeatsWithSteps([9, 9, 9]), { repeats: 2, steps: 3 });
assert.deepEqual(countRepeatsWithSteps([]), { repeats: 0, steps: 0 });
assert.deepEqual(countRepeatsWithSteps([1, 2, 3, 4, 5, 6, 7, 8]), { repeats: 0, steps: 36 }); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** The inner scan always finds something, because the item at `index` is itself in the list, so the `while` loop is sure to stop at or before `index`. The count of positions looked at is `firstPosition + 1`, exactly what `indexOf` does silently. The step total therefore depends on **where the first copies sit**: all-distinct lists are the worst case, with `1 + 2 + ... + n = n * (n + 1) / 2` steps. A list with early repeats is cheap, as `[9, 9, 9]` shows. Whenever a loop body calls a built-in that searches, add its hidden loop to your count.

**Dry run (call `countRepeatsWithSteps([5, 7, 5, 5])`):**

| index | item | positions scanned | first position | repeat? | steps | repeats |
|---|---|---|---|---|---|---|
| 0 | 5 | 0 | 0 | no | 1 | 0 |
| 1 | 7 | 0, 1 | 1 | no | 3 | 0 |
| 2 | 5 | 0 | 0 | yes | 4 | 1 |
| 3 | 5 | 0 | 0 | yes | 5 | 2 |

**Time complexity:** between `n` steps (every item repeats an early one) and `n * (n + 1) / 2` steps (all distinct), where `n` is the array length. The worst case grows with the square of `n`, although the loop looks like a single pass.

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty array has no scans. The first item is never a repeat.

**Additional test:** Eight distinct numbers cost 36 steps, `8 * 9 / 2` (also asserted above).

### Solution 43: Three Ways to Find a Pair

```js
const assert = require('node:assert/strict');

function pairSearchCosts(sortedNumbers, target) {
  let brute = 0;
  let bruteDone = false;
  for (let first = 0; first < sortedNumbers.length && !bruteDone; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      brute += 1;
      if (sortedNumbers[first] + sortedNumbers[second] === target) {
        bruteDone = true;
        break;
      }
    }
  }

  let twoPointers = 0;
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left < right) {
    twoPointers += 1;
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      break;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }

  const seen = new Set();
  let setBased = 0;
  for (const item of sortedNumbers) {
    setBased += 1;
    if (seen.has(target - item)) {
      break;
    }
    seen.add(item);
  }
  return { brute, twoPointers, setBased };
}

const prices = [1, 3, 5, 7, 9];
assert.deepEqual(pairSearchCosts(prices, 12), { brute: 7, twoPointers: 2, setBased: 4 });
assert.deepEqual(pairSearchCosts(prices, 100), { brute: 10, twoPointers: 4, setBased: 5 });
assert.deepEqual(pairSearchCosts([4], 8), { brute: 0, twoPointers: 0, setBased: 1 });
assert.deepEqual(pairSearchCosts([], 5), { brute: 0, twoPointers: 0, setBased: 0 });
assert.deepEqual(pairSearchCosts([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 100), { brute: 45, twoPointers: 9, setBased: 10 }); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** All three solve the same problem, and each step is one candidate examined: a sum checked (brute, two pointers) or an item processed (set). Brute force visits every pair. The two-pointer walk uses the sorted order to discard one number per step, so it never needs more than `n - 1` steps. The set version uses memory to remember what it has seen and needs at most `n` steps. Note how little the three differ for 5 numbers (10, 4, 5 in the worst case) and how large the gap becomes at 10 numbers (45, 9, 10).

**Dry run (call `pairSearchCosts([1, 3, 5, 7, 9], 12)`, two pointers):**

| step | left | right | sum | decision |
|---|---|---|---|---|
| 1 | 0 | 4 | 1 + 9 = 10 | too small, `left` becomes 1 |
| 2 | 1 | 4 | 3 + 9 = 12 | equals the target, stop |

**Time complexity:** worst case (no pair), where `n` is the array length: brute force `n * (n - 1) / 2` (grows with the square of `n`), two pointers `n - 1` (grows in step with `n`), set `n` (grows in step with `n`).

**Space complexity:** Brute force and two pointers use constant auxiliary space. The set version stores up to `n` numbers, so its extra memory grows in step with `n`. Two pointers needs sorted input, which this problem provides.

**Edge cases:** An empty array costs nothing in any version. One number cannot pair with itself: two pointers and brute force never compare, and the set version checks first, then adds.

**Additional test:** Ten numbers with an impossible target cost 45, 9 and 10 steps (also asserted above).

### Solution 44: Common Items: Two Sizes, Two Costs

```js
const assert = require('node:assert/strict');

function commonItemsCosts(first, second) {
  let pairSteps = 0;
  let pairCommon = 0;
  for (const item of first) {
    for (const candidate of second) {
      pairSteps += 1;
      if (candidate === item) {
        pairCommon += 1;
        break;
      }
    }
  }

  const lookup = new Set();
  let setSteps = 0;
  for (const item of second) {
    setSteps += 1; // one step to add each item of second
    lookup.add(item);
  }
  let setCommon = 0;
  for (const item of first) {
    setSteps += 1; // one step to check each item of first
    if (lookup.has(item)) {
      setCommon += 1;
    }
  }
  assert.equal(setCommon, pairCommon); // correctness first: both find the same items
  return { pairSteps, setSteps };
}

assert.deepEqual(commonItemsCosts([3, 8], [8, 1, 3]), { pairSteps: 4, setSteps: 5 });
assert.deepEqual(commonItemsCosts([1, 2, 3], [7, 8, 9, 10]), { pairSteps: 12, setSteps: 7 });
assert.deepEqual(commonItemsCosts([1], []), { pairSteps: 0, setSteps: 1 });
assert.deepEqual(commonItemsCosts([], [1, 2]), { pairSteps: 0, setSteps: 2 });

const hundred = []; // additional test: two lists of 100 numbers with nothing in common
const otherHundred = [];
for (let value = 0; value < 100; value += 1) {
  hundred.push(value);
  otherHundred.push(value + 1000);
}
assert.deepEqual(commonItemsCosts(hundred, otherHundred), { pairSteps: 10000, setSteps: 200 });
console.log('Solution 44: all tests passed');
```

**Approach:** The input has two sizes, `n = first.length` and `m = second.length`, and each strategy's cost is a formula in both. With no shared items every scan of `second` runs to the end, so pairs costs `n * m`. The set strategy pays `m` to build and `n` to check: `n + m`. Because pairs can stop early on a hit, it sometimes wins on tiny lists (the first example), a reminder to read growth and not one row. The `Set` check counted as one step is the same simplification as in Problem 24.

**Dry run (call `commonItemsCosts([3, 8], [8, 1, 3])`, pairs strategy):**

| item of `first` | positions of `second` looked at | steps added | pairSteps |
|---|---|---|---|
| 3 | 8, 1, 3 (found at the third) | 3 | 3 |
| 8 | 8 (found at the first) | 1 | 4 |

**Time complexity:** pairs: between `n` and `n * m` steps (worst case grows with the product of the two sizes). Set: exactly `n + m` steps (grows in step with the total number of items).

**Space complexity:** Pairs uses constant auxiliary space. The set stores up to `m` numbers, so its extra memory grows in step with `m`.

**Edge cases:** An empty `first` costs nothing for pairs. An empty `second` makes every scan empty, but each item of `first` still costs one set check.

**Additional test:** Two disjoint lists of 100 numbers cost 10,000 against 200 steps (also asserted above).

### Solution 45: Cost Report Table

```js
const assert = require('node:assert/strict');

function buildCostReport(sizes, algorithms) {
  const names = Object.keys(algorithms);
  const lines = [['n', ...names].join(' | ')];
  for (const n of sizes) {
    const cells = [n];
    for (const name of names) {
      cells.push(algorithms[name](n));
    }
    lines.push(cells.join(' | '));
  }
  return lines;
}

const scan = (n) => n;
const pairs = (n) => (n * (n - 1)) / 2;
assert.deepEqual(buildCostReport([2, 4], { scan, pairs }), ['n | scan | pairs', '2 | 2 | 1', '4 | 4 | 6']);
assert.deepEqual(buildCostReport([], { scan }), ['n | scan']);
assert.deepEqual(buildCostReport([5], {}), ['n', '5']);
assert.deepEqual(buildCostReport([10, 100], { scan, pairs }), ['n | scan | pairs', '10 | 10 | 45', '100 | 100 | 4950']); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** The names come from `Object.keys`, which lists them in the order they were written, and the same list is used for the header and for every row, so the columns always line up. Each row starts as an array holding the size, receives one cell per algorithm by calling the counting rule stored under that name, and is joined with `' | '` at the end. Passing the counting rules as values means the report builder never needs to know what is being counted.

**Dry run (call `buildCostReport([2, 4], { scan, pairs })`):**

| Step | cells | line added |
|---|---|---|
| header | `n`, `scan`, `pairs` | `n \| scan \| pairs` |
| size 2 | 2, `scan(2)` = 2, `pairs(2)` = 1 | `2 \| 2 \| 1` |
| size 4 | 4, `scan(4)` = 4, `pairs(4)` = 6 | `4 \| 4 \| 6` |

**Time complexity:** one call to each counting rule per size, so the work grows in step with `sizes.length * names.length` (plus the cost of the rules).

**Space complexity:** The output has one line per size plus a header, so it grows in step with the number of sizes. Beyond the output, auxiliary space is a few small arrays.

**Edge cases:** No sizes gives the header only. No algorithms gives just the sizes, as asserted.

**Additional test:** Sizes 10 and 100 produce `'100 | 100 | 4950'` (also asserted above).

### Solution 46: Best, Worst and Average by Brute Force

```js
const assert = require('node:assert/strict');

function stepStatsOverArrangements(n, countSteps) {
  let best = Infinity;
  let worst = -Infinity;
  let total = 0;
  let arrangements = 0;
  const current = [];
  const used = [];
  for (let value = 0; value <= n; value += 1) {
    used.push(false);
  }

  function place() {
    if (current.length === n) {
      const steps = countSteps(current.slice()); // pass a copy so countSteps cannot disturb us
      if (steps < best) {
        best = steps;
      }
      if (steps > worst) {
        worst = steps;
      }
      total += steps;
      arrangements += 1;
      return;
    }
    for (let value = 1; value <= n; value += 1) {
      if (!used[value]) {
        used[value] = true;
        current.push(value);
        place();
        current.pop();
        used[value] = false;
      }
    }
  }

  place();
  return { best, worst, total, arrangements };
}

function stepsToFind(list, target) {
  let steps = 0;
  for (const item of list) {
    steps += 1;
    if (item === target) {
      return steps;
    }
  }
  return steps;
}

assert.deepEqual(stepStatsOverArrangements(3, (list) => stepsToFind(list, 3)), { best: 1, worst: 3, total: 12, arrangements: 6 });
assert.deepEqual(stepStatsOverArrangements(1, () => 7), { best: 7, worst: 7, total: 7, arrangements: 1 });
assert.deepEqual(stepStatsOverArrangements(4, (list) => stepsToFind(list, 4)), { best: 1, worst: 4, total: 60, arrangements: 24 });

function recordCount(list) { // how many times a new largest value appears, first value included
  let records = 0;
  let largest = 0;
  for (const item of list) {
    if (item > largest) {
      largest = item;
      records += 1;
    }
  }
  return records;
}
assert.deepEqual(stepStatsOverArrangements(3, recordCount), { best: 1, worst: 3, total: 11, arrangements: 6 }); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** The recursive helper `place` builds each arrangement one slot at a time: try every value that is still unused, recurse, then undo the choice (`pop` and `used[value] = false`) so the next value gets a turn. Whenever the list is full it is one complete arrangement, which is measured and recorded. The totals let you compute the exact average `total / arrangements`. For the search for the value 3 the average is 2 steps, `(3 + 1) / 2`, the same as in Problem 21, now confirmed by brute force over every input.

**Dry run (call `stepStatsOverArrangements(3, ...)` with the search for 3):**

| arrangement | steps to find 3 |
|---|---|
| 1, 2, 3 | 3 |
| 1, 3, 2 | 2 |
| 2, 1, 3 | 3 |
| 2, 3, 1 | 2 |
| 3, 1, 2 | 1 |
| 3, 2, 1 | 1 |
| summary | best 1, worst 3, total 12, arrangements 6 |

**Time complexity:** `n!` arrangements, each costing the measured function's work plus building it: `n! = 720` for `n = 6`, and the count is multiplied by `n + 1` every time `n` grows by one (explosive growth), which is why the constraint stops at 6.

**Space complexity:** The recursion goes `n` calls deep and the `current` and `used` lists hold about `n` values, so auxiliary space grows in step with `n` (the `slice` copy adds another `n`).

**Edge cases:** `n = 1` has exactly one arrangement. The tracked best and worst start at `Infinity` and `-Infinity` so that the first measurement replaces them.

**Additional test:** For `recordCount` with `n = 3` the counts are 3, 2, 2, 2, 1, 1: total 11 (also asserted above).

### Solution 47: Naive Text Search Cost

```js
const assert = require('node:assert/strict');

function naiveSearchComparisons(text, pattern) {
  let comparisons = 0;
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let matched = true;
    for (let offset = 0; offset < pattern.length; offset += 1) {
      comparisons += 1;
      if (text[start + offset] !== pattern[offset]) {
        matched = false;
        break;
      }
    }
    if (matched) {
      return { index: start, comparisons };
    }
  }
  return { index: -1, comparisons };
}

assert.deepEqual(naiveSearchComparisons('abcabc', 'cab'), { index: 2, comparisons: 5 });
assert.deepEqual(naiveSearchComparisons('aaaaaaaa', 'aaab'), { index: -1, comparisons: 20 });
assert.deepEqual(naiveSearchComparisons('ab', 'abc'), { index: -1, comparisons: 0 });
assert.deepEqual(naiveSearchComparisons('abc', ''), { index: 0, comparisons: 0 });
assert.deepEqual(naiveSearchComparisons('abcdef', 'abc'), { index: 0, comparisons: 3 });

const worstText = 'a'.repeat(100); // additional test: the worst-case input family
const worstPattern = 'a'.repeat(9) + 'b';
assert.deepEqual(naiveSearchComparisons(worstText, worstPattern), { index: -1, comparisons: 91 * 10 });
console.log('Solution 47: all tests passed');
```

**Approach:** The outer loop tries each start; the inner loop counts one comparison per character pair and leaves at the first mismatch. The cost depends on **where mismatches happen**. If they come at once (random-looking text) each start costs about 1 comparison, so the total is about `n`. If they come at the very end of the pattern (the worst case: a text of `a`s with a pattern of `a`s ending in `b`) each of the `n - m + 1` starts costs `m` comparisons. Building a worst-case input on purpose is part of measuring honestly.

**Dry run (call `naiveSearchComparisons('abcabc', 'cab')`):**

| start | characters compared | comparisons added | total |
|---|---|---|---|
| 0 | `a` against `c`: mismatch | 1 | 1 |
| 1 | Pedometer for a Loop | Beginner | Placing a counter inside a loop |
| 2 | `c`, `a`, `b` all match | 3 | 5, return index 2 |

**Time complexity:** best case about `m` comparisons (an immediate match, `m` the pattern length); worst case `(n - m + 1) * m`, where `n` is the text length. For `n = 100` and `m = 10` that is 910.

**Space complexity:** Constant auxiliary space.

**Edge cases:** An empty pattern matches at 0 for free (the inner loop never runs). A pattern longer than the text makes the outer loop's bound negative, so nothing is compared.

**Additional test:** The 100-character text of `a`s against a pattern of nine `a`s and a `b` costs 910 comparisons (also asserted above).

### Solution 48: Growing a Fixed Array

```js
const assert = require('node:assert/strict');

function copyCostOfAppends(count, growthRule) {
  let size = 0;
  let capacity = 1;
  let copies = 0;
  for (let append = 0; append < count; append += 1) {
    if (size === capacity) {
      copies += size; // copy every stored item into the bigger storage
      capacity = growthRule(capacity);
    }
    size += 1;
  }
  return copies;
}

const doubling = (c) => c * 2;
const plusOne = (c) => c + 1;
assert.equal(copyCostOfAppends(4, doubling), 3);
assert.equal(copyCostOfAppends(4, plusOne), 6);
assert.equal(copyCostOfAppends(0, doubling), 0);
assert.equal(copyCostOfAppends(1000, doubling), 1023);
assert.equal(copyCostOfAppends(1000, plusOne), 499500); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** Most appends are free; occasionally one is expensive because everything must be copied. With **plus one**, the storage is full at every append after the first, so appends copy `1 + 2 + ... + (n - 1)` items, which grows with the square of `n`. With **doubling**, expensive appends become rarer as the storage grows, and the copies add up to `1 + 2 + 4 + ... < 2n`, which grows only in step with `n`. Spread over `n` appends, plus-one costs about `n / 2` copies per append and doubling costs under 2. A growth table over several `count` values shows it immediately.

**Dry run (4 appends, doubling rule `c * 2`):**

| append | size before | capacity before | full? | copies after | capacity after | size after |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | no | 0 | 1 | 1 |
| 2 | 1 | 1 | yes, copy 1 | 1 | 2 | 2 |
| 3 | 2 | 2 | yes, copy 2 | 3 | 4 | 3 |
| 4 | 3 | 4 | no | 3 | 4 | 4 |

**Time complexity:** `count` loop passes, plus the copy work being counted: about `2 * count` copies in total with doubling (grows in step with `count`), and `count * (count - 1) / 2` with plus-one (grows with the square of `count`).

**Space complexity:** Constant auxiliary space: the function only simulates the storage with numbers.

**Edge cases:** Zero appends copy nothing. The first append never copies, because the storage starts with room for one.

**Additional test:** 1000 appends cost 499,500 copies with plus-one (also asserted above), against 1,023 with doubling.

### Solution 49: Compare Algorithms Safely

```js
const assert = require('node:assert/strict');

function compareAlgorithmsSafely(algorithms, input) {
  const names = Object.keys(algorithms);
  if (names.length === 0) {
    throw new Error('No algorithms to compare');
  }
  const first = algorithms[names[0]](input);
  const steps = {};
  steps[names[0]] = first.steps;
  let cheapest = names[0];
  for (let index = 1; index < names.length; index += 1) {
    const name = names[index];
    const outcome = algorithms[name](input);
    if (outcome.result !== first.result) {
      throw new Error('Algorithms disagree: ' + names[0] + ' gave ' + first.result + ' but ' + name + ' gave ' + outcome.result);
    }
    steps[name] = outcome.steps;
    if (outcome.steps < steps[cheapest]) {
      cheapest = name;
    }
  }
  return { result: first.result, steps, cheapest };
}

function sumByLoop(n) {
  let total = 0;
  let steps = 0;
  for (let number = 1; number <= n; number += 1) {
    total += number;
    steps += 1;
  }
  return { result: total, steps };
}
const sumByFormula = (n) => ({ result: (n * (n + 1)) / 2, steps: 3 });
const brokenSum = (n) => ({ result: (n * (n + 1)) / 2 + 1, steps: 1 });

assert.deepEqual(compareAlgorithmsSafely({ loop: sumByLoop, formula: sumByFormula }, 10), {
  result: 55,
  steps: { loop: 10, formula: 3 },
  cheapest: 'formula',
});
assert.throws(() => compareAlgorithmsSafely({ loop: sumByLoop, broken: brokenSum }, 10), {
  message: 'Algorithms disagree: loop gave 55 but broken gave 56',
});
assert.throws(() => compareAlgorithmsSafely({}, 10), { message: 'No algorithms to compare' });
assert.equal(compareAlgorithmsSafely({ loop: sumByLoop, formula: sumByFormula }, 1).cheapest, 'loop'); // additional test: a tiny input
console.log('Solution 49: all tests passed');
```

**Approach:** The first algorithm's answer is the reference. Every other algorithm must return the same `result`, otherwise the function throws before any cost is reported, because a cheaper wrong answer is not an improvement. Steps are stored in an object keyed by name, and `cheapest` is updated only on a **strictly** smaller count so that ties keep the earliest name. The additional test repeats the lesson's warning: at size 1 the loop (1 step) beats the formula (3 steps), so the cheapest algorithm depends on the input size.

**Dry run (call with `{ loop, formula }` and input 10):**

| Step | name | result | steps | cheapest after |
|---|---|---|---|---|
| reference | loop | 55 | 10 | loop |
| compare | formula | 55 (equal) | 3 | formula (3 is less than 10) |

**Time complexity:** one call per algorithm plus constant work, so the cost is the sum of the algorithms' own costs (about `k` calls for `k` algorithms).

**Space complexity:** The returned `steps` object holds one number per algorithm, so extra memory grows in step with `k`.

**Edge cases:** No algorithms throws. A single algorithm is the cheapest by default. Equal step counts keep the first name in key order.

**Additional test:** For input 1 the loop (1 step) beats the formula (3 steps) (also asserted above).

### Solution 50: Count a Sort's Comparisons

```js
const assert = require('node:assert/strict');

function insertionSortWithComparisons(numbers) {
  const sorted = numbers.slice(); // never change the caller's array
  let comparisons = 0;
  for (let i = 1; i < sorted.length; i += 1) {
    const value = sorted[i];
    let j = i;
    while (j > 0) {
      comparisons += 1; // one evaluation of "is the left neighbour bigger?"
      if (sorted[j - 1] > value) {
        sorted[j] = sorted[j - 1];
        j -= 1;
      } else {
        break;
      }
    }
    sorted[j] = value;
  }
  return { sorted, comparisons };
}

assert.deepEqual(insertionSortWithComparisons([1, 2, 3, 4]), { sorted: [1, 2, 3, 4], comparisons: 3 });
assert.deepEqual(insertionSortWithComparisons([4, 3, 2, 1]), { sorted: [1, 2, 3, 4], comparisons: 6 });
assert.deepEqual(insertionSortWithComparisons([2, 1, 3]), { sorted: [1, 2, 3], comparisons: 2 });
assert.deepEqual(insertionSortWithComparisons([]), { sorted: [], comparisons: 0 });

const original = [3, 1, 2]; // additional test: the input is unchanged
insertionSortWithComparisons(original);
assert.deepEqual(original, [3, 1, 2]);

const sortedTwenty = []; // growth table: sorted versus reversed input
const reversedTwenty = [];
for (let value = 1; value <= 20; value += 1) {
  sortedTwenty.push(value);
  reversedTwenty.push(21 - value);
}
assert.equal(insertionSortWithComparisons(sortedTwenty).comparisons, 19);
assert.equal(insertionSortWithComparisons(reversedTwenty).comparisons, 190);
console.log('Solution 50: all tests passed');
```

**Approach:** The counter goes **inside** the `while` loop, before the decision, so every evaluation of "is the left neighbour bigger?" is counted whether it answers yes or no. When `j` reaches 0 the loop ends without a comparison. A sorted list answers "no" at once for every position, so it costs `n - 1`. A reversed list answers "yes" all the way to the front, so position `i` costs `i`, a total of `n * (n - 1) / 2`: 190 for 20 items, against 19 for a sorted list. The same method has a very cheap best case and a square-growing worst case. The mixed case `[2, 1, 3]` falls in between.

**Dry run (call `insertionSortWithComparisons([2, 1, 3])`):**

| i | value | j | comparison | `sorted[j - 1] > value`? | comparisons | array after |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 2 > 1, yes: shift, `j` = 0 | 1 | 2, 2, 3 |
| 1 | 1 | 0 | none (`j > 0` fails) | | 1 | 1, 2, 3 (value stored at 0) |
| 2 | 3 | 2 | 2 | 2 > 3, no: stop | 2 | 1, 2, 3 |

**Time complexity:** best case (already sorted) `n - 1` comparisons: grows in step with `n`. Worst case (reversed) `n * (n - 1) / 2`: grows with the square of `n`. `n` is the array length.

**Space complexity:** The copy holds `n` numbers, so extra memory grows in step with `n`. The sort itself works in place on that copy.

**Edge cases:** An empty or one-item array has no comparisons. Equal neighbours stop the shifting because `>` is strict.

**Additional test:** The original `[3, 1, 2]` is unchanged after the call, and the 20-item tables give 19 and 190 (also asserted above).
