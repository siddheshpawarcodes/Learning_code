# Test Cases, Edge Cases and Boundary Conditions: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 2**
> **Prerequisites:** [Basic Recursion Intuition](../08-recursion-intuition/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Turn a written requirement into typical, boundary and invalid test cases, and apply the three-point rule (just below, on, just above) to every border.
- Apply the edge-case checklist (empty, one, two, zero, negative, duplicates, sorted, large) to numbers, text, arrays and ranges.
- Find and repair off-by-one errors by running sizes 0, 1 and 2 and tracing the first and last loop trips.
- Derive edge cases from constraints and from JavaScript's own numbers: safe integers, decimals and negative zero.
- Validate input, throw clear and specific errors, and test every guard.
- Write test tables and a small test runner that reports every failure.
- Check a fast function against a slower trusted version with exhaustive and seeded random inputs, and test with properties when no expected values exist.
- Judge how well a set of tests catches bugs.

## The concept in brief

A test case is an input, an expected result worked out by hand from the requirement, and a name. A function is trustworthy when its cases cover the typical inputs, both sides of every border, the edge cases of its input kind, and every input it must refuse.

| Situation | Tool | Example |
|---|---|---|
| A rule with a number in it | the three-point boundary cases | 49, 50, 51 for "50 or more" |
| Input that must be refused | a guard clause and `assert.throws` | age `-1` throws `RangeError` |
| A loop over the input | sizes 0, 1, 2 and the first and last position | `[]`, `['a']`, `['a', 'b']` |
| Many cases at once | a table of `{ name, args, expected }` and a runner | `runTests(fn, cases)` |
| A fast version | a slow trusted version, compared on every small input | `disagreeingInputs(fast, slow, 1, 100000)` |
| Random-looking inputs | a seeded generator, so failures repeat | `makeSeededRandom(42)` |

## Syntax and important rules

There is no new syntax except the three dots in a call. Reuse the tools from the lesson.

1. A test case is `{ name, args, expected }`, where `args` is an array of the arguments. A case that expects an error is `{ name, args, throws }`, where `throws` is an error name such as `'RangeError'`. Call the function with `fn(...testCase.args)`.
2. A report is `{ passed, failed, failures }`. In Problems 31 and 32 each failure is a record such as `{ name, kind: 'wrong', expected, actual }`. Problems 33 and 50 turn records into lines such as `<name>: expected <value> but got <value>` or `<name>: threw <ErrorName>`.
3. Strict `assert.equal` treats `-0` and `0` as different and compares arrays by identity. Use `assert.deepEqual` for contents.
4. When a problem says "refuse", throw the named error type with exactly the given message. Tests check both `name` and `message`.
5. When a starter contains a function labelled as buggy or trusted, do not change it unless the problem says so.
6. No real randomness: use a seeded generator or fixed inputs, so every run gives the same result.
7. Every solution is one complete program that declares everything it uses.

## Worked examples

### Worked Example 1: Test Cases Before Code for a Parking Fee

**Restate the task.** A car park is free for the first 15 minutes. After that, every *started* block of 30 minutes costs 2, and one visit never costs more than 10. A visit lasts a whole number of minutes from 0 to 1440. Anything else is refused with a `RangeError`.

**Groups and borders.** The groups are 0 to 15 (free), 16 to 135 (one to four blocks), 136 to 1440 (capped) and invalid input. The borders are 15 and 16 (free ends), 45 and 46 (a block ends, the next one starts), 135 and 136 (the cap starts) and the extremes 0 and 1440. Invalid: -1, 1441, 2.5.

**By hand.** 16 minutes is 1 minute past the free time, so 1 started block, cost 2. 45 is 30 past, still 1 block, cost 2. 46 is 31 past, so 2 blocks, cost 4. 135 is 120 past, 4 blocks, cost 8. 136 is 121 past, 5 blocks, cost 10. Beyond that the cap holds.

**Pseudocode.**

```text
if minutes is not a whole number from 0 to 1440: refuse
if minutes <= 15: return 0
blocks = round up of (minutes - 15) / 30
return the smaller of (2 * blocks) and 10
```

**Code, with its tests and verified output.**

```js
const assert = require('node:assert/strict');

function parkingFee(minutes) {
  if (!Number.isInteger(minutes) || minutes < 0 || minutes > 1440) {
    throw new RangeError(`minutes must be a whole number from 0 to 1440, but got ${minutes}`);
  }
  if (minutes <= 15) {
    return 0;
  }
  const blocks = Math.ceil((minutes - 15) / 30);
  return Math.min(2 * blocks, 10);
}

const cases = [
  { name: 'lowest value', minutes: 0, expected: 0 },
  { name: 'last free minute', minutes: 15, expected: 0 },
  { name: 'first paid minute', minutes: 16, expected: 2 },
  { name: 'end of block one', minutes: 45, expected: 2 },
  { name: 'start of block two', minutes: 46, expected: 4 },
  { name: 'last minute below the cap', minutes: 135, expected: 8 },
  { name: 'first minute at the cap', minutes: 136, expected: 10 },
  { name: 'highest value', minutes: 1440, expected: 10 },
];

for (const testCase of cases) {
  assert.equal(parkingFee(testCase.minutes), testCase.expected, testCase.name);
}
assert.throws(() => parkingFee(-1), { name: 'RangeError' });
assert.throws(() => parkingFee(1441), { name: 'RangeError' });
assert.throws(() => parkingFee(2.5), { name: 'RangeError' });
console.log('parkingFee: 8 cases and 3 refusals passed');
```

```output
parkingFee: 8 cases and 3 refusals passed
```

**Why it works.** The expected values were worked out from the rules before any code existed, so they can disagree with the code. Each border (15/16, 45/46, 135/136) is tested on both sides, and the extremes 0 and 1440 are tested too. Time O(1) per call, auxiliary space O(1).

### Worked Example 2: Which Cases Catch Which Bug

**Restate the task.** `isBetween(value, low, high)` must be `true` when `value` is from `low` to `high`, **both ends included**. Three buggy versions are given. Find, for each, the cases that expose it, and check that a good test table has at least one case per bug.

**By hand.** With `low = 3` and `high = 7`: 1 is outside (`false`), 3 and 7 are on the ends (`true`), 5 is inside (`true`), 9 is outside (`false`). A version that excludes the low end gets 3 wrong, one that excludes the high end gets 7 wrong, and one that uses `||` instead of `&&` says `true` for everything.

**Code, with verified output.**

```js
const versions = [
  { label: 'strict at the low end', fn: (value, low, high) => value > low && value <= high },
  { label: 'strict at the high end', fn: (value, low, high) => value >= low && value < high },
  { label: 'or instead of and', fn: (value, low, high) => value >= low || value <= high },
];

const cases = [
  { name: 'far below', args: [1, 3, 7], expected: false },
  { name: 'on the low end', args: [3, 3, 7], expected: true },
  { name: 'inside', args: [5, 3, 7], expected: true },
  { name: 'on the high end', args: [7, 3, 7], expected: true },
  { name: 'far above', args: [9, 3, 7], expected: false },
];

for (const version of versions) {
  const failing = [];
  for (const testCase of cases) {
    if (version.fn(...testCase.args) !== testCase.expected) {
      failing.push(testCase.name);
    }
  }
  console.log(`${version.label}: ${failing.join(', ')}`);
}
```

```output
strict at the low end: on the low end
strict at the high end: on the high end
or instead of and: far below, far above
```

**Why it works.** Each bug is caught by exactly the cases that sit where the bug acts: the "inside" case catches none of them. A table with only typical cases would let all three bugs through. This is why borders are tested on the border itself.

## How to use this file

1. Pick the next problem in order. Each one adds a small idea to the ones before it.
2. Read the statement twice. Before you write code, list the cases you would test and work out their expected results by hand.
3. Open the hints one at a time. Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
4. Put your code in a separate file (for example `problem-07.js`) with the starter's `require` line, run it, and tick the practice boxes.
5. Read the solution only after your own tests pass, and compare the cases it chose with yours.
6. When a check fails, find the smallest input that fails before you change anything.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 use one idea directly, 11 to 20 are variations and small reasoning steps), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium**.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Pass Mark Boundary | Beginner | The three-point rule on one border |
| 2 | Boundary Values of a Range | Beginner | Generating the six edge values of a range |
| 3 | Typical, Boundary or Invalid | Beginner | Sorting inputs into the three test families |
| 4 | Predict the Strict Asserts | Beginner | Which strict asserts fail and why |
| 5 | Compare Two Lists | Beginner | What `deepEqual` does for arrays: length first, then items |
| 6 | Empty Input, Clear Error | Beginner | The empty case and a clear error message |
| 7 | Lengths Zero to Four | Beginner | Testing every small size, even and odd |
| 8 | Negative Halves and Negative Zero | Beginner | Rounding negative halves and avoiding `-0` |
| 9 | Duplicates at the Ends | Beginner | Naming cases so a failure points at the cause |
| 10 | Standard Input Shapes | Beginner | Ascending, descending and all-equal inputs of any size |
| 11 | Fix the Loop Bound | Beginner | An off-by-one found with sizes 0, 1 and 2 |
| 12 | Count the Fence Posts | Beginner | Posts versus gaps |
| 13 | Items on a Page | Beginner | One-based page numbers and a partly filled last page |
| 14 | Last N Items | Beginner | The `slice(-0)` trap and a count that is too big |
| 15 | Count the Windows | Beginner | A count that falls to zero |
| 16 | Reject the Strange Values | Beginner | Type-and-range guards tested with odd values |
| 17 | Compare Decimals Safely | Beginner | Tolerance for floating-point answers |
| 18 | Name the Failing Cases | Beginner | Running a test table and listing the failures |
| 19 | Which Bug Does This Test Catch | Beginner | Running one test against several buggy versions |
| 20 | Write the Cases That Catch the Bugs | Beginner | Choosing cases that expose off-by-one mutants |
| 21 | Edge Values From a Range | Basic | Deduplicating and sorting overlapping edges |
| 22 | Can the Total Overflow | Basic | Worst-case totals from constraints |
| 23 | Discount Decision Table | Basic | Two inputs crossed into a decision table with borders |
| 24 | Honest Factorial Limit | Basic | A limit set by the number system |
| 25 | Index Guard | Basic | Both ends of a legal index, with ordered guards |
| 26 | Shorten Long Text | Basic | Text edge cases: empty, exact fit, one too long |
| 27 | Does It Change My Array | Basic | Testing that an input is left unchanged |
| 28 | Separate Calculating From Printing | Basic | Designing a function so it can be tested |
| 29 | Same Items in Any Order | Basic | Comparing results whose order is unspecified |
| 30 | Best and Worst Case Inputs | Basic | Counting operations on chosen inputs |
| 31 | Run Every Case and Report All | Intermediate | A test runner that returns a report |
| 32 | Cases That Expect Errors | Intermediate | A runner that checks thrown error names |
| 33 | Readable Failure Report | Intermediate | Turning a report into exact text |
| 34 | Calendar Date With Clear Errors | Intermediate | Month lengths and leap years as borders |
| 35 | Order Must Not Matter | Intermediate | A metamorphic check: reversing the input must not change the answer |
| 36 | Exhaustive Check of a Digit Counter | Intermediate | One failing input among a hundred thousand |
| 37 | Round Trip Property | Intermediate | A property test when no expected values exist |
| 38 | Rotate Right Fast and Slow | Intermediate | Testing a faster function against a step-by-step one |
| 39 | Repeatable Random Numbers | Intermediate | A seeded generator written by hand |
| 40 | Which Test Fails Which Version | Intermediate | A failure matrix of cases against versions |
| 41 | Random Search With a Seed | Medium | Repeatable random comparison of a fast and a trusted version |
| 42 | Every Small Array | Medium | Generating all small inputs for exhaustive tests |
| 43 | Second Largest Against a Sorted Copy | Medium | A single-pass function checked on every small array |
| 44 | Is This a Valid Sort | Medium | Checking a result by properties, with no expected value |
| 45 | Cases From a Rules Table | Medium | Deriving boundary cases from data |
| 46 | Smallest Catching Set | Medium | Choosing few tests that catch every bug |
| 47 | Branch Coverage by Hand | Medium | Finding which branches no test reached |
| 48 | Validate an Order Record | Medium | Validating nested records with precise messages |
| 49 | Edge Arrays From Constraints | Medium | Building edge inputs from length and value limits |
| 50 | Run a Suite of Suites | Medium | Combining runner, error cases and report in one tool |

## Problems

### Problem 01: Pass Mark Boundary

- **Difficulty:** Beginner
- **Concepts:** the three-point rule, `>=`, `assert.equal`
- **Problem description:** A course passes every student whose score is **50 or more**. Write `gradeResult(score)` that returns `'pass'` or `'fail'`. Then add three `assert.equal` lines that test the border of the rule: the score just below the pass mark, the score exactly on it, and the score just above it. The border is where a `>` that should be `>=` hides, so the middle line matters most.
- **Input:** `score`, a whole number.
- **Output:** The text `'pass'` or `'fail'`.
- **Constraints:** `0 <= score <= 100`.
- **Example:**

  ```text
  Input:  gradeResult(49)
  Output: 'fail'
  Input:  gradeResult(50)
  Output: 'pass'
  Input:  gradeResult(51)
  Output: 'pass'
  ```

- **Explanation:** "50 or more" includes 50 itself, so 50 passes. A version written with `score > 50` would fail 50, and only the middle assertion would notice.
- **Hints:**
  - **Hint 1:** Which three scores surround the border at 50?
  - **Hint 2:** "50 or more" is written `score >= 50` in JavaScript.
  - **Hint 3:** Pseudocode: if the score reaches the pass mark, answer `'pass'`; otherwise answer `'fail'`. Then write three assertions around the border.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function gradeResult(score) {
    // TODO: return 'pass' when score is 50 or more, otherwise 'fail'
  }

  // TODO: add three assert.equal lines for the scores just below, on and just above the pass mark
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Boundary Values of a Range

- **Difficulty:** Beginner
- **Concepts:** boundary values, arrays, building a list by hand
- **Problem description:** A form field accepts whole numbers from `low` to `high`. Testers always try six values around the two ends: one below `low`, `low` itself, one above `low`, one below `high`, `high` itself, and one above `high`. Write `boundaryValues(low, high)` that returns those six values in exactly that order. Two of them (the ones just outside the range) are the values the field must refuse.
- **Input:** `low` and `high`, whole numbers.
- **Output:** An array of six numbers.
- **Constraints:** `high - low >= 3`, so all six values are different.
- **Example:**

  ```text
  Input:  boundaryValues(1, 10)
  Output: [0, 1, 2, 9, 10, 11]
  Input:  boundaryValues(-5, 5)
  Output: [-6, -5, -4, 4, 5, 6]
  Input:  boundaryValues(0, 3)
  Output: [-1, 0, 1, 2, 3, 4]
  ```

- **Explanation:** For `(1, 10)` the low end gives 0, 1, 2 and the high end gives 9, 10, 11. Negative ranges follow the same pattern, and `high - low = 3` is the smallest range where no value repeats.
- **Hints:**
  - **Hint 1:** Each end of the range gives three values: the end minus 1, the end, the end plus 1.
  - **Hint 2:** An array literal can hold expressions: `[low - 1, low, ...]`.
  - **Hint 3:** Pseudocode: the answer lists, in this order, the low end minus one, the low end, the low end plus one, and then the same three values for the high end.
- **Starter code:**

  ```js
  function boundaryValues(low, high) {
    // TODO: return the six values around the two ends of the range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Typical, Boundary or Invalid

- **Difficulty:** Beginner
- **Concepts:** the three families of test input, `Number.isInteger`, guard order
- **Problem description:** A ticket form accepts ages that are whole numbers from 0 to 120. Test planners sort every candidate input into one of three families. Write `classifyAge(value)` that returns `'invalid'` for anything the form must refuse (not a whole number, below 0, above 120, or not a number at all), `'boundary'` for the four values 0, 1, 119 and 120 (the two smallest and two largest valid ages), and `'typical'` for every other valid age.
- **Input:** `value`, any JavaScript value.
- **Output:** The text `'invalid'`, `'boundary'` or `'typical'`.
- **Constraints:** `value` can be a number, text, `null`, `undefined` or `NaN`. The function must never throw.
- **Example:**

  ```text
  Input:  classifyAge(35)
  Output: 'typical'
  Input:  classifyAge(120)
  Output: 'boundary'
  Input:  classifyAge(121)
  Output: 'invalid'
  Input:  classifyAge('30')
  Output: 'invalid'
  ```

- **Explanation:** 35 is well inside the range. 120 is the largest valid age, so it is a boundary. 121 is out of range. The text `'30'` looks like a number but is the wrong kind of value, so it is refused.
- **Hints:**
  - **Hint 1:** Decide invalid first, because the boundary test only makes sense for valid ages.
  - **Hint 2:** `Number.isInteger(value)` is `false` for text, `NaN`, `null` and decimals, so it covers the "not a whole number" cases at once.
  - **Hint 3:** Pseudocode: first decide `'invalid'` (not a whole number, or outside 0 to 120). Then decide `'boundary'` (one of the four values at the two ends of the range). Everything else is `'typical'`.
- **Starter code:**

  ```js
  function classifyAge(value) {
    // TODO: return 'invalid', 'boundary' or 'typical' for the value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Predict the Strict Asserts

- **Difficulty:** Beginner
- **Concepts:** strict `assert.equal`, `assert.deepEqual`, `-0`, `NaN`, `try/catch`
- **Problem description:** The starter holds ten checks written with strict `node:assert`. **Before you run anything**, write down which check numbers will throw an `AssertionError`. Then write `failingCheckNumbers(checks)` that runs each check inside `try/catch` and returns the 1-based numbers of the checks that threw, in increasing order. Compare the result with your prediction. Every surprise is a gap in your model of `assert`.
- **Input:** `checks`, an array of functions that take no arguments and either return normally or throw.
- **Output:** An array of the 1-based positions of the checks that threw.
- **Constraints:** `0 <= checks.length <= 100`. An empty list gives an empty array.
- **Example:**

  ```text
  Checks:  1: assert.equal(2 + 2, 4)   2: assert.equal(2 + 2, 5)   3: assert.equal('4', 4)
  Output:  [2, 3]
  ```

- **Explanation:** Check 1 is true. Check 2 is false. Check 3 fails because strict `assert.equal` does not convert text to a number, so `'4'` and `4` are different values.
- **Hints:**
  - **Hint 1:** A check that throws is exactly what `try/catch` is for.
  - **Hint 2:** Loop with an index from 0. Call `checks[index]()` inside `try`. In `catch`, remember `index + 1`.
  - **Hint 3:** Pseudocode: make an empty answer list. For each position, run the check inside `try`; if it throws, add the position plus one to the list. Return the list.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  const checks = [
    () => assert.equal(0.1 + 0.2, 0.3),
    () => assert.equal(NaN, NaN),
    () => assert.equal(-5 % 5, 0),
    () => assert.equal([1, 2], [1, 2]),
    () => assert.deepEqual([1, 2], [1, 2]),
    () => assert.equal('5', 5),
    () => assert.deepEqual({ a: 1 }, { a: 1 }),
    () => assert.equal(10 / 0, Infinity),
    () => assert.deepEqual([1, 2], [2, 1]),
    () => assert.equal(Math.round(-0.4), 0),
  ];

  function failingCheckNumbers(checkList) {
    // TODO: run every check and return the 1-based numbers of the ones that throw
  }

  console.log(failingCheckNumbers(checks));
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Compare Two Lists

- **Difficulty:** Beginner
- **Concepts:** comparing arrays item by item, length first, early `return false`
- **Problem description:** `assert.equal([1, 2], [1, 2])` fails because it asks whether the two arrays are the *same array*. What `assert.deepEqual` does for lists of numbers or text is simple to write by hand. Write `listsAreEqual(first, second)` that returns `true` when both arrays have the same length and the same item at every position, and `false` otherwise. Compare items with `===`. Do not use `deepEqual`, `JSON.stringify` or `join`.
- **Input:** `first` and `second`, arrays of numbers or text.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 1000`. There are no `NaN` values and no nested arrays.
- **Example:**

  ```text
  Input:  listsAreEqual([1, 2, 3], [1, 2, 3])
  Output: true
  Input:  listsAreEqual([1, 2, 3], [1, 2])
  Output: false
  Input:  listsAreEqual([], [])
  Output: true
  Input:  listsAreEqual([1, 2], [2, 1])
  Output: false
  ```

- **Explanation:** The first pair matches everywhere. The second has different lengths. Two empty lists have nothing that differs, so they are equal. The last pair has the same items but in a different order, so position 0 differs.
- **Hints:**
  - **Hint 1:** If the lengths differ, you already know the answer.
  - **Hint 2:** Otherwise visit every index and stop at the first position where the items differ.
  - **Hint 3:** Pseudocode: if the lengths differ, answer `false`. For each position, if the two items differ, answer `false`. If the loop ends with no difference, answer `true`.
- **Starter code:**

  ```js
  function listsAreEqual(first, second) {
    // TODO: return true only when the lengths match and every position holds the same item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Empty Input, Clear Error

- **Difficulty:** Beginner
- **Concepts:** the empty case, `throw new RangeError`, `assert.throws`
- **Problem description:** The average of a list is its sum divided by its length. For an empty list that is `0 / 0`, which is `NaN`, and a `NaN` on a receipt is a bug that surfaces far from its cause. Write `meanOf(numbers)` that returns the average, and **refuses** an empty list by throwing `new RangeError('meanOf needs at least one number')`. Test the normal case, the one-item case and the refusal.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** The average as a number, or a thrown `RangeError`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  meanOf([2, 4, 6])
  Output: 4
  Input:  meanOf([5])
  Output: 5
  Input:  meanOf([])
  Output: throws RangeError: meanOf needs at least one number
  ```

- **Explanation:** 2 + 4 + 6 is 12, and 12 divided by 3 items is 4. A single item is its own average. An empty list has no average, so the function says so clearly instead of returning `NaN`.
- **Hints:**
  - **Hint 1:** Where does the empty case go: before the work or after it?
  - **Hint 2:** A guard clause at the top checks `numbers.length === 0` and throws.
  - **Hint 3:** Pseudocode: if the list is empty, throw. Otherwise add every number to a running total that starts at 0, then divide the total by the count.
- **Starter code:**

  ```js
  function meanOf(numbers) {
    // TODO: throw a RangeError for an empty list, otherwise return the average
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Lengths Zero to Four

- **Difficulty:** Beginner
- **Concepts:** testing every small size, even and odd lengths, index arithmetic
- **Problem description:** Write `middleItem(items)` that returns the item in the middle of an array. When the length is even there are two middle items, and the function returns the **left** one. An empty array has no middle, so the answer is `undefined`. Small sizes are where index formulas go wrong, so test every length from 0 to 4 before you trust the function.
- **Input:** `items`, an array (possibly empty).
- **Output:** The middle item, or `undefined` for an empty array.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  middleItem([])
  Output: undefined
  Input:  middleItem(['a', 'b'])
  Output: 'a'
  Input:  middleItem(['a', 'b', 'c'])
  Output: 'b'
  Input:  middleItem(['a', 'b', 'c', 'd'])
  Output: 'b'
  ```

- **Explanation:** Three items have the single middle `'b'`. Four items have two middles, `'b'` and `'c'`, and the left one is `'b'`. Two items give `'a'` for the same reason.
- **Hints:**
  - **Hint 1:** Write the middle index for lengths 1, 2, 3 and 4 on paper: 0, 0, 1, 1.
  - **Hint 2:** The pattern is `(length - 1) / 2`, rounded down with `Math.floor`.
  - **Hint 3:** Pseudocode: if the list is empty, answer `undefined`. Otherwise work out the middle position from the length (rounded down) and answer the item at that position.
- **Starter code:**

  ```js
  function middleItem(items) {
    // TODO: return the middle item (the left one when two tie), or undefined for an empty array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Negative Halves and Negative Zero

- **Difficulty:** Beginner
- **Concepts:** negative inputs, rounding halves, negative zero, `Math.round`
- **Problem description:** Write `roundToTen(number)` that rounds a whole number to the nearest multiple of 10, where a half (a number ending in 5) is rounded **away from zero**: 15 becomes 20 and -15 becomes -20. The tempting formula `Math.round(number / 10) * 10` fails twice for negative input. `Math.round(-1.5)` is `-1`, because `Math.round` sends halves towards positive infinity, so -15 would become -10. And `Math.round(-0.4)` is `-0`, so -4 would become `-0`, which strict `assert.equal(..., 0)` rejects. A result of zero must be a plain `0`.
- **Input:** `number`, a whole number.
- **Output:** A multiple of 10.
- **Constraints:** `-1000 <= number <= 1000`.
- **Example:**

  ```text
  Input:  roundToTen(14)
  Output: 10
  Input:  roundToTen(15)
  Output: 20
  Input:  roundToTen(-15)
  Output: -20
  Input:  roundToTen(-4)
  Output: 0
  ```

- **Explanation:** 14 is closer to 10. 15 is exactly halfway, and halves go away from zero, so 20. By symmetry -15 goes to -20. The number -4 is closer to 0 than to -10, and the answer must be an ordinary `0`.
- **Hints:**
  - **Hint 1:** What does the naive formula give for -15 and for -4? Try both by hand or in the console.
  - **Hint 2:** Round the size of the number (its value without the sign), which is never negative, and put the sign back afterwards.
  - **Hint 3:** Pseudocode: take the absolute value, divide by 10, round, multiply by 10. For a negative input answer 0 minus that result, which also turns `-0` into a plain `0`.
- **Starter code:**

  ```js
  function roundToTen(number) {
    // TODO: round to the nearest multiple of 10, halves away from zero, never returning -0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Duplicates at the Ends

- **Difficulty:** Beginner
- **Concepts:** nested loops, named test cases, duplicates at the first and last position
- **Problem description:** Write `hasDuplicates(numbers)` that returns `true` when some value appears at two different positions. Then write a test table with **named** cases, so that a failing test tells you what broke. Include at least: an empty list, one item, all different, two equal items, equal neighbours in the middle, first and last equal, equal only at the last two positions, and all equal. A loop that stops one step early would miss a duplicate at the last position, and only that case would show it.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 200`.
- **Example:**

  ```text
  Input:  hasDuplicates([4, 1, 2, 4])
  Output: true
  Input:  hasDuplicates([1, 2, 3])
  Output: false
  Input:  hasDuplicates([])
  Output: false
  Input:  hasDuplicates([7])
  Output: false
  ```

- **Explanation:** In `[4, 1, 2, 4]` the first and last items are equal. An empty list and a one-item list have no pair of positions, so they cannot contain a duplicate.
- **Hints:**
  - **Hint 1:** A duplicate is a pair of different positions that hold the same value.
  - **Hint 2:** Compare each position with every position after it. The inner loop starts at `first + 1`, so an item is never compared with itself.
  - **Hint 3:** Pseudocode: for each first position, for each later position, if the two items are equal answer `true`. If both loops end, answer `false`.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function hasDuplicates(numbers) {
    // TODO: return true when any value appears at two different positions
  }

  const cases = [
    // TODO: add at least eight cases such as { name: 'empty list', numbers: [], expected: false }
  ];

  for (const testCase of cases) {
    assert.equal(hasDuplicates(testCase.numbers), testCase.expected, testCase.name);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Standard Input Shapes

- **Difficulty:** Beginner
- **Concepts:** ascending, descending and all-equal inputs, building arrays with a loop
- **Problem description:** Whenever a function cares about order or equality, a tester tries three shapes of input: already ascending, descending, and all items equal. Write `makeInputShapes(size)` that returns an object `{ ascending, descending, allEqual }` of three arrays, each with `size` items. `ascending` is `1, 2, ..., size`, `descending` is `size, ..., 2, 1`, and `allEqual` holds the number 7 repeated `size` times. Build the arrays with loops.
- **Input:** `size`, a whole number.
- **Output:** An object with three arrays.
- **Constraints:** `0 <= size <= 1000`.
- **Example:**

  ```text
  Input:  makeInputShapes(4)
  Output: { ascending: [1, 2, 3, 4], descending: [4, 3, 2, 1], allEqual: [7, 7, 7, 7] }
  Input:  makeInputShapes(1)
  Output: { ascending: [1], descending: [1], allEqual: [7] }
  Input:  makeInputShapes(0)
  Output: { ascending: [], descending: [], allEqual: [] }
  ```

- **Explanation:** With size 4, counting up gives 1 to 4, counting down gives 4 to 1, and the third array repeats 7. Size 0 gives three empty arrays because no loop trip happens.
- **Hints:**
  - **Hint 1:** Start three empty arrays and add one item to each per trip.
  - **Hint 2:** For trip `step` from 1 to `size`: `ascending` gets `step`, and `descending` gets `size - step + 1`.
  - **Hint 3:** Pseudocode: make three empty lists. For each `step` from 1 to `size`: add `step` to the first, add the matching countdown value to the second, add 7 to the third. Answer an object holding the three lists.
- **Starter code:**

  ```js
  function makeInputShapes(size) {
    // TODO: return { ascending, descending, allEqual }, each an array of `size` numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Loop Bound

- **Difficulty:** Beginner
- **Concepts:** off-by-one, `<` versus `<=`, sizes 0, 1 and 2
- **Problem description:** `addUpToLimit(limit)` should return `1 + 2 + ... + limit`. The starter version has a one-character bug. **Before you run it**, write down what it returns for `limit` of 0, 1, 2 and 3, and what it *should* return. Which of the four answers happen to be right? Then repair the function and add tests for those four sizes and one larger value.
- **Input:** `limit`, a whole number.
- **Output:** The sum of the whole numbers from 1 to `limit`; `0` when `limit` is 0.
- **Constraints:** `0 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  addUpToLimit(0)
  Output: 0
  Input:  addUpToLimit(1)
  Output: 1
  Input:  addUpToLimit(4)
  Output: 10
  ```

- **Explanation:** For 4 the sum is 1 + 2 + 3 + 4 = 10. For 1 the sum is just 1, which a loop that stops one step early would miss. For 0 there is nothing to add, so 0 is correct.
- **Hints:**
  - **Hint 1:** Which values does `number` take when `limit` is 3? Does it ever reach 3?
  - **Hint 2:** The loop must include `limit`, so the comparison must allow `number` to equal `limit`.
  - **Hint 3:** Trace `limit = 1` by hand: how many times does the loop body run, and how many times should it? Adjust the comparison until the trace matches for 0, 1, 2 and 3.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function addUpToLimit(limit) {
    let total = 0;
    for (let number = 1; number < limit; number += 1) {
      total += number;
    }
    return total;
  }

  // TODO: fix the loop bound above, then add assert.equal lines for limits 0, 1, 2, 3 and 10
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Count the Fence Posts

- **Difficulty:** Beginner
- **Concepts:** fence-post counting, posts versus gaps, guard order
- **Problem description:** A straight fence has a post at both ends and one every `gap` metres between them. Write `fencePostsNeeded(fenceLength, gap)` that returns how many posts are needed. A fence of length 0 still needs one post to mark the spot. Refuse a `gap` below 1 with `new RangeError('gap must be at least 1')`, and a `fenceLength` that is not a whole number of gaps with `new RangeError('fenceLength must be a multiple of gap')`. Check the gap first, because `7 % 0` is `NaN`.
- **Input:** `fenceLength`, a whole number; `gap`, a whole number.
- **Output:** The number of posts, or a thrown `RangeError`.
- **Constraints:** `0 <= fenceLength <= 10000`; `gap` can be any whole number.
- **Example:**

  ```text
  Input:  fencePostsNeeded(12, 4)
  Output: 4
  Input:  fencePostsNeeded(4, 4)
  Output: 2
  Input:  fencePostsNeeded(0, 5)
  Output: 1
  Input:  fencePostsNeeded(7, 3)
  Output: throws RangeError: fenceLength must be a multiple of gap
  ```

- **Explanation:** A 12 metre fence with posts every 4 metres has 3 panels (gaps) and 4 posts, at 0, 4, 8 and 12. A 4 metre fence has 1 panel and 2 posts. A fence of length 0 has no panels but one post.
- **Hints:**
  - **Hint 1:** Draw three panels and count the posts. Is it 3?
  - **Hint 2:** The number of panels is `fenceLength / gap`. Posts are always one more than panels.
  - **Hint 3:** Pseudocode: if the gap is below 1, throw. If the length is not a whole number of gaps (use the remainder), throw. Otherwise the answer is the number of panels plus one post.
- **Starter code:**

  ```js
  function fencePostsNeeded(fenceLength, gap) {
    // TODO: refuse a bad gap or a fence that is not a whole number of gaps, then count the posts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Items on a Page

- **Difficulty:** Beginner
- **Concepts:** one-based page numbers, a partly filled last page, a result that must not go negative
- **Problem description:** A shop shows `pageSize` items per page, and pages are numbered from **1**. Write `itemsOnPage(totalItems, pageSize, pageNumber)` that returns how many items appear on that page. Full pages show `pageSize` items, the last page may show fewer, and a page beyond the last shows 0. Refuse a `pageSize` that is not a whole number of at least 1 with `new RangeError('pageSize must be a whole number of at least 1')`, and a `pageNumber` that is not a whole number of at least 1 with `new RangeError('pageNumber must be a whole number of at least 1')`. Test the border pages: the last full page, the partly filled page and the first empty page.
- **Input:** `totalItems`, a whole number; `pageSize` and `pageNumber`, numbers.
- **Output:** A whole number, or a thrown `RangeError`.
- **Constraints:** `0 <= totalItems <= 100000`.
- **Example:**

  ```text
  Input:  itemsOnPage(25, 10, 1)
  Output: 10
  Input:  itemsOnPage(25, 10, 3)
  Output: 5
  Input:  itemsOnPage(25, 10, 4)
  Output: 0
  Input:  itemsOnPage(20, 10, 2)
  Output: 10
  ```

- **Explanation:** 25 items fill pages 1 and 2 and leave 5 for page 3. Page 4 does not exist, so it shows nothing. With 20 items, page 2 is full and there is no page 3.
- **Hints:**
  - **Hint 1:** How many items come before page 3 when every page holds 10? Page numbers start at 1, not 0.
  - **Hint 2:** The items before page `p` number `(p - 1) * pageSize`. What is left is the total minus that, and the page shows at most `pageSize` of them.
  - **Hint 3:** Pseudocode: validate both numbers. `before` is the page number minus one, times the page size. `remaining` is the total minus `before`. Answer the smaller of `pageSize` and `remaining`, but never below 0.
- **Starter code:**

  ```js
  function itemsOnPage(totalItems, pageSize, pageNumber) {
    // TODO: refuse bad sizes, then return how many items appear on the given page
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Last N Items

- **Difficulty:** Beginner
- **Concepts:** `slice`, a zero count, a count larger than the array
- **Problem description:** Write `lastItems(items, count)` that returns a **new** array holding the last `count` items. If `count` is larger than the array, return all the items. If `count` is 0, return an empty array. Refuse a negative or non-whole `count` with `new RangeError('count must be a whole number of at least 0')`. The shortcut `items.slice(-count)` has a trap: `-0` is `0`, so `slice(-0)` returns the **whole** array instead of nothing.
- **Input:** `items`, an array; `count`, a number.
- **Output:** A new array, or a thrown `RangeError`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  lastItems(['a', 'b', 'c', 'd'], 2)
  Output: ['c', 'd']
  Input:  lastItems(['a', 'b'], 5)
  Output: ['a', 'b']
  Input:  lastItems(['a', 'b'], 0)
  Output: []
  ```

- **Explanation:** The last two of four items are `'c'` and `'d'`. Asking for more items than exist returns everything. Asking for none returns nothing, even though `slice(-0)` would give everything.
- **Hints:**
  - **Hint 1:** Which index does the result start at when you want the last 2 of 4 items?
  - **Hint 2:** The start index is `items.length - count`, but it must not go below 0.
  - **Hint 3:** Pseudocode: validate the count. Work out the start position as the length minus the count, but never below 0, and answer a copy of everything from that position to the end.
- **Starter code:**

  ```js
  function lastItems(items, count) {
    // TODO: refuse a bad count, then return a new array of the last `count` items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Count the Windows

- **Difficulty:** Beginner
- **Concepts:** counting positions, a count that bottoms out at zero
- **Problem description:** A **window** is `windowSize` neighbouring items of a list. A list of 5 items has 3 windows of size 3: items 0 to 2, 1 to 3 and 2 to 4. Write `countWindows(length, windowSize)` that returns how many windows fit in a list of `length` items. If the window is bigger than the list, no window fits and the answer is 0. Refuse a `windowSize` that is not a whole number of at least 1 with `new RangeError('windowSize must be a whole number of at least 1')`.
- **Input:** `length`, a whole number; `windowSize`, a number.
- **Output:** The number of windows, or a thrown `RangeError`.
- **Constraints:** `0 <= length <= 100000`.
- **Example:**

  ```text
  Input:  countWindows(5, 3)
  Output: 3
  Input:  countWindows(3, 3)
  Output: 1
  Input:  countWindows(2, 3)
  Output: 0
  ```

- **Explanation:** In 5 items the first window starts at index 0 and the last at index 2, so there are 3. A window as long as the list fits exactly once. A window longer than the list fits nowhere.
- **Hints:**
  - **Hint 1:** What is the last index at which a window of size 3 can still start in 5 items?
  - **Hint 2:** Starting positions run from 0 to `length - windowSize`, which is `length - windowSize + 1` positions.
  - **Hint 3:** Pseudocode: the number of start positions is the length minus the window size, plus one. If that is below zero, the answer is zero.
- **Starter code:**

  ```js
  function countWindows(length, windowSize) {
    // TODO: refuse a bad window size, then count how many windows fit in the list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Reject the Strange Values

- **Difficulty:** Beginner
- **Concepts:** `Number.isInteger`, type and range guards, a table of odd inputs
- **Problem description:** An order form accepts a quantity that is a **whole number from 1 to 99**. Real users and real programs send odd values: text, `NaN`, `null`, decimals and more. Write `isValidQuantity(value)` that returns `true` only for a valid quantity and `false` for everything else, without ever throwing. Then write a test table of at least twelve values that includes 1, 99, 0, 100, 5.5, `'5'`, `NaN`, `Infinity`, -3, `null`, `undefined` and `true`.
- **Input:** `value`, any JavaScript value.
- **Output:** `true` or `false`.
- **Constraints:** The function must not throw for any input.
- **Example:**

  ```text
  Input:  isValidQuantity(1)
  Output: true
  Input:  isValidQuantity(99)
  Output: true
  Input:  isValidQuantity(100)
  Output: false
  Input:  isValidQuantity('5')
  Output: false
  Input:  isValidQuantity(NaN)
  Output: false
  ```

- **Explanation:** 1 and 99 are the two ends of the allowed range. 100 is one past it. The text `'5'` looks like a number but is the wrong kind of value, and `NaN` is a number-like value that is not a usable number.
- **Hints:**
  - **Hint 1:** Which single built-in check is `false` for text, `NaN`, `null`, `undefined`, `true` and decimals at once?
  - **Hint 2:** `Number.isInteger(value)` is `true` only for whole numbers of the number type. `Infinity` is not one.
  - **Hint 3:** Pseudocode: the value must be a whole number, **and** at least 1, **and** at most 99. Join the three questions with `&&`, so the whole-number test rules out text and `NaN` first.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function isValidQuantity(value) {
    // TODO: return true only for whole numbers from 1 to 99
  }

  const cases = [
    // TODO: add at least twelve cases such as { name: 'lowest valid quantity', value: 1, expected: true }
  ];

  for (const testCase of cases) {
    assert.equal(isValidQuantity(testCase.value), testCase.expected, testCase.name);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Compare Decimals Safely

- **Difficulty:** Beginner
- **Concepts:** floating-point error, tolerance, `Math.abs`
- **Problem description:** `0.1 + 0.2 === 0.3` is `false`, so tests that compare decimals with `===` fail for no good reason. Write `approxEqual(a, b, tolerance)` that returns `true` when the two numbers differ by at most `tolerance`, so a difference exactly equal to the tolerance still counts as equal. If either number is `NaN`, return `false`. A `tolerance` that is negative or `NaN` is refused with `new RangeError('tolerance must be 0 or more')`.
- **Input:** `a` and `b`, numbers (possibly `NaN`, never infinite); `tolerance`, a number.
- **Output:** `true` or `false`, or a thrown `RangeError`.
- **Constraints:** `a` and `b` are finite or `NaN`.
- **Example:**

  ```text
  Input:  approxEqual(0.1 + 0.2, 0.3, 0.000001)
  Output: true
  Input:  approxEqual(1, 1.1, 0.05)
  Output: false
  Input:  approxEqual(10, 10.5, 0.5)
  Output: true
  Input:  approxEqual(NaN, NaN, 1)
  Output: false
  ```

- **Explanation:** `0.1 + 0.2` is `0.30000000000000004`, which is within one millionth of `0.3`. 1 and 1.1 are 0.1 apart, more than 0.05. 10 and 10.5 are exactly 0.5 apart, which is allowed. `NaN` is never equal to anything.
- **Hints:**
  - **Hint 1:** How far apart are the two numbers? Subtract, and ignore the sign.
  - **Hint 2:** `Math.abs(a - b)` is the distance. Compare it with `<=` the tolerance.
  - **Hint 3:** Pseudocode: refuse a tolerance that is not 0 or more (write the test so that `NaN` is refused too). Otherwise compare the absolute difference of `a` and `b` with the tolerance. `Math.abs(NaN - NaN) <= 1` is `false` by itself.
- **Starter code:**

  ```js
  function approxEqual(a, b, tolerance) {
    // TODO: refuse a bad tolerance, then say whether a and b are within tolerance of each other
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Name the Failing Cases

- **Difficulty:** Beginner
- **Concepts:** running a test table, collecting names, `fn(...args)`
- **Problem description:** Write `failingCaseNames(fn, cases)` that runs every case through the function and returns the **names** of the cases whose result differs from `expected`, in the order they appear. A case is `{ name, args, expected }`. The function returns a single value (a number, text or boolean) and never throws, so compare with `!==`. This is the smallest useful test runner: it tells you *which* cases failed, not only that something did.
- **Input:** `fn`, a function; `cases`, an array of `{ name, args, expected }`.
- **Output:** An array of the names of the failing cases (empty when all pass).
- **Constraints:** `0 <= cases.length <= 1000`.
- **Example:**

  ```text
  fn:     (year) => year % 4 === 0
  cases:  'ordinary leap year' (2024, true), 'century, not leap' (1900, false),
          'century, leap' (2000, true), 'ordinary year' (2023, false)
  Output: ['century, not leap']
  ```

- **Explanation:** The function ignores the century rule, so it says 1900 is a leap year (`true`) where `false` is expected. The other three results are right.
- **Hints:**
  - **Hint 1:** For each case you need the actual result and the expected result.
  - **Hint 2:** Call `fn(...testCase.args)` and compare it with `testCase.expected`.
  - **Hint 3:** Start `failing = []`. When the result differs, `push` the case's name. Return `failing` after the loop.
- **Starter code:**

  ```js
  function failingCaseNames(fn, cases) {
    // TODO: return the names of the cases where fn gives a different result than expected
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Which Bug Does This Test Catch

- **Difficulty:** Beginner
- **Concepts:** buggy versions, one test against many functions, the idea of "catching" a bug
- **Problem description:** A test **catches** a buggy version when the version gives a different answer from `expected`. Four versions of `sign(n)` (which should return -1, 0 or 1) are given in the starter, one of them correct. Write `bugsCaught(versions, testCase)` that returns the **positions** (starting at 0) of the versions that fail one test case `{ args, expected }`, in increasing order. Then work out, for the inputs -5, 0 and 7, which versions each input catches.
- **Input:** `versions`, an array of functions; `testCase`, an object `{ args, expected }`.
- **Output:** An array of positions of the failing versions.
- **Constraints:** `1 <= versions.length <= 20`. No version throws.
- **Example:**

  ```text
  Input:  bugsCaught(signVersions, { args: [0], expected: 0 })
  Output: [0, 1]
  Input:  bugsCaught(signVersions, { args: [-5], expected: -1 })
  Output: [3]
  Input:  bugsCaught(signVersions, { args: [7], expected: 1 })
  Output: []
  ```

- **Explanation:** The input 0 exposes the two versions that handle zero wrongly (positions 0 and 1). The input -5 exposes only the version that ignores negative numbers. The input 7 is a typical case that every version answers correctly, so it catches nothing.
- **Hints:**
  - **Hint 1:** Run each version on the test case's arguments and compare with `expected`.
  - **Hint 2:** Use an index loop over `versions`, so you know the position to record.
  - **Hint 3:** Pseudocode: for each position in the versions list, run that version on the case's arguments. If its answer differs from `expected`, add the position to the answer list.
- **Starter code:**

  ```js
  function signZeroPositive(n) {
    return n < 0 ? -1 : 1;
  }
  function signZeroNegative(n) {
    return n > 0 ? 1 : -1;
  }
  function signCorrect(n) {
    if (n < 0) {
      return -1;
    }
    return n > 0 ? 1 : 0;
  }
  function signIgnoresNegatives(n) {
    return n === 0 ? 0 : 1;
  }
  const signVersions = [signZeroPositive, signZeroNegative, signCorrect, signIgnoresNegatives];

  function bugsCaught(versions, testCase) {
    // TODO: return the positions of the versions that give a different answer than testCase.expected
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Write the Cases That Catch the Bugs

- **Difficulty:** Beginner
- **Concepts:** the three-point rule, choosing cases that expose off-by-one bugs
- **Problem description:** `clamp(value, low, high)` keeps a value inside a range: below `low` it gives `low`, above `high` it gives `high`, otherwise the value. The starter has the correct version and four buggy ones: one forgets the low limit, one forgets the high limit, and two have an off-by-one at `low + 1` and `high - 1`. Write `clampCases()` that returns test cases `{ name, args, expected }` for the range `low = 10`, `high = 20`, so that **every** buggy version fails at least one case and the correct version passes them all. Use at least six cases. The helper in the starter tells you which bugs your cases catch.
- **Input:** none.
- **Output:** An array of case objects, each with `args: [value, 10, 20]`.
- **Constraints:** The expected values must come from the rule, not from running the code.
- **Example:**

  ```text
  A case:  { name: 'just below the low end', args: [9, 10, 20], expected: 10 }
  Output:  your cases make the starter print "caught" for all four buggy versions
  ```

- **Explanation:** The value 9 is below the range, so `clamp` must return 10. A version that forgets the low limit returns 9, so this one case catches it. Think about which values would expose the two off-by-one versions.
- **Hints:**
  - **Hint 1:** Try the three-point rule on both ends: just below, on, and just above `low`, and the same around `high`.
  - **Hint 2:** The off-by-one bugs misbehave at the values just *inside* the range: 11 and 19.
  - **Hint 3:** Take one value from each point of the three-point rule around `low` and around `high`, plus one typical value. Work out every expected result from the rule, not from the code.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function clampCorrect(value, low, high) {
    if (value < low) {
      return low;
    }
    if (value > high) {
      return high;
    }
    return value;
  }
  function clampNoLow(value, low, high) {
    if (value > high) {
      return high;
    }
    return value;
  }
  function clampNoHigh(value, low, high) {
    if (value < low) {
      return low;
    }
    return value;
  }
  function clampLowOffByOne(value, low, high) {
    if (value <= low + 1) {
      return low;
    }
    return value > high ? high : value;
  }
  function clampHighOffByOne(value, low, high) {
    if (value >= high - 1) {
      return high;
    }
    return value < low ? low : value;
  }

  function catchesBug(version, cases) {
    for (const testCase of cases) {
      if (version(...testCase.args) !== testCase.expected) {
        return true;
      }
    }
    return false;
  }

  function clampCases() {
    // TODO: return at least six cases like { name, args: [value, 10, 20], expected }
    return [];
  }

  const cases = clampCases();
  for (const testCase of cases) {
    assert.equal(clampCorrect(...testCase.args), testCase.expected, testCase.name);
  }
  for (const version of [clampNoLow, clampNoHigh, clampLowOffByOne, clampHighOffByOne]) {
    console.log(version.name, catchesBug(version, cases) ? 'caught' : 'NOT caught');
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Edge Values From a Range

- **Difficulty:** Basic
- **Concepts:** edge values, removing repeats, numeric `sort` with a comparator
- **Problem description:** Write `edgeValuesFor(min, max)` that returns the edge values of an allowed range `min` to `max` as one list: `min - 1`, `min`, `min + 1`, `max - 1`, `max` and `max + 1`, **sorted from smallest to largest, with no repeats**. For wide ranges that is six values (as in Problem 02), but for a narrow range some of them coincide: `min + 1` can equal `max - 1`, and for `min === max` there are only three different values. The default `sort()` compares as text, so `100` would come before `99`: pass a comparator.
- **Input:** `min` and `max`, whole numbers.
- **Output:** A sorted array of the different edge values.
- **Constraints:** `min <= max`.
- **Example:**

  ```text
  Input:  edgeValuesFor(1, 10)
  Output: [0, 1, 2, 9, 10, 11]
  Input:  edgeValuesFor(5, 5)
  Output: [4, 5, 6]
  Input:  edgeValuesFor(1, 3)
  Output: [0, 1, 2, 3, 4]
  ```

- **Explanation:** For `(1, 3)` the six candidates are 0, 1, 2, 2, 3, 4, and the value 2 appears twice, so it is kept once. For `(5, 5)` the candidates repeat in pairs, leaving 4, 5 and 6.
- **Hints:**
  - **Hint 1:** Start with the six candidate values. Which ones can be equal?
  - **Hint 2:** Build a result list and `push` a candidate only if `includes` says it is not already there.
  - **Hint 3:** Remember that `sort` without a comparator compares as text. Give it a function that subtracts one value from the other, so numbers are ordered by size.
- **Starter code:**

  ```js
  function edgeValuesFor(min, max) {
    // TODO: return the sorted, repeat-free list of min - 1, min, min + 1, max - 1, max, max + 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Can the Total Overflow

- **Difficulty:** Basic
- **Concepts:** constraints, worst-case totals, `Number.MAX_SAFE_INTEGER`
- **Problem description:** A judge promises "at most `maxCount` values, each at most `maxValue`", and your program adds them up. The biggest total the judge can ever send is `maxCount * maxValue`. JavaScript numbers are exact only up to `Number.MAX_SAFE_INTEGER` (9007199254740991), so a bigger total could be silently wrong. Write `isTotalSafe(maxCount, maxValue)` that returns `true` when the worst-case total is still a safe integer. Also write `largestSafeCount(maxValue)` that returns the largest count whose worst-case total is still safe.
- **Input:** `maxCount`, a whole number of at least 0; `maxValue`, a whole number of at least 1.
- **Output:** `isTotalSafe` returns `true` or `false`; `largestSafeCount` returns a whole number.
- **Constraints:** `0 <= maxCount <= 10 ** 18`, `1 <= maxValue <= 10 ** 9`.
- **Example:**

  ```text
  Input:  isTotalSafe(100000, 1000000000)
  Output: true
  Input:  isTotalSafe(1000000000, 1000000000)
  Output: false
  Input:  largestSafeCount(1000000000)
  Output: 9007199
  ```

- **Explanation:** 100000 values of at most 10^9 total at most 10^14, far below 9 * 10^15. A billion values of 10^9 would total 10^18, which is not exact. With values up to 10^9, at most 9007199 of them keep the total at or below the safe limit.
- **Hints:**
  - **Hint 1:** Compute the worst-case total and compare it with the safe limit.
  - **Hint 2:** For the count, ask how many times `maxValue` fits into `Number.MAX_SAFE_INTEGER`, rounded down.
  - **Hint 3:** Idea: `isTotalSafe` compares the product of the two limits with the safe limit. `largestSafeCount` asks how many times `maxValue` fits into the safe limit, rounded down.
- **Starter code:**

  ```js
  function isTotalSafe(maxCount, maxValue) {
    // TODO: return true when maxCount * maxValue is still a safe integer
  }

  function largestSafeCount(maxValue) {
    // TODO: return the largest count whose worst-case total is still a safe integer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Discount Decision Table

- **Difficulty:** Basic
- **Concepts:** two inputs crossed into a decision table, borders in each tier, guard order
- **Problem description:** A shop gives a discount in percent by quantity: 1 to 9 items give 0, 10 to 49 give 5, and 50 to 1000 give 10. A member gets 3 more percentage points, but a discount never exceeds 12. Write `quantityDiscount(quantity, isMember)`. Refuse a quantity that is not a whole number from 1 to 1000 with `new RangeError('quantity must be a whole number from 1 to 1000')`, and an `isMember` that is not `true` or `false` with `new TypeError('isMember must be true or false')`. The quantity is checked first. With two inputs the cases form a **decision table**: every quantity tier is crossed with member and non-member. Test all twelve combinations of the quantities 1, 9, 10, 49, 50 and 1000 with both values of `isMember`.
- **Input:** `quantity`, any value; `isMember`, any value.
- **Output:** The discount in percent, or a thrown error.
- **Constraints:** none beyond the rules above.
- **Example:**

  ```text
  Input:  quantityDiscount(9, false)
  Output: 0
  Input:  quantityDiscount(10, false)
  Output: 5
  Input:  quantityDiscount(49, true)
  Output: 8
  Input:  quantityDiscount(50, true)
  Output: 12
  Input:  quantityDiscount(0, true)
  Output: throws RangeError: quantity must be a whole number from 1 to 1000
  ```

- **Explanation:** 49 items give 5, plus 3 for a member, so 8. 50 items give 10, and 10 + 3 would be 13, but the cap holds it at 12. The quantity 0 is below the allowed range.
- **Hints:**
  - **Hint 1:** Draw the table first: three quantity tiers across, member and non-member down. Write the expected percent in each cell by hand.
  - **Hint 2:** The borders are 9 and 10, and 49 and 50. Include both sides of each, plus the lowest and highest quantity.
  - **Hint 3:** Pseudocode: validate the quantity, then `isMember`. The base percent comes from the tier. Add 3 for a member. If the sum is above 12, answer 12.
- **Starter code:**

  ```js
  function quantityDiscount(quantity, isMember) {
    // TODO: validate the inputs, then return the discount in percent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Honest Factorial Limit

- **Difficulty:** Basic
- **Concepts:** limits set by the number system, refusing instead of lying
- **Problem description:** `n! = 1 * 2 * ... * n`, and `0! = 1`. Factorials grow so fast that JavaScript stops being exact quickly: once a product passes `Number.MAX_SAFE_INTEGER`, the digits it prints are no longer all correct. Write `safeFactorial(n)` that returns `n!` with a loop, and **refuses** instead of returning a wrong number. Throw `new RangeError('n must be a whole number of at least 0')` for a negative or non-whole `n`. When the product would pass the safe limit, throw a `RangeError` whose message is `factorial of 19 is too large to be exact`, with the real `n` in place of 19. Test the border: the largest `n` that works, and the next one.
- **Input:** `n`, any value.
- **Output:** The factorial as a number, or a thrown `RangeError`.
- **Constraints:** `n` can be any value; the function decides.
- **Example:**

  ```text
  Input:  safeFactorial(5)
  Output: 120
  Input:  safeFactorial(0)
  Output: 1
  Input:  safeFactorial(19)
  Output: throws RangeError: factorial of 19 is too large to be exact
  ```

- **Explanation:** 5! is 120. By definition 0! is 1 (the empty product). 19! is about 1.2 * 10^17, far above 9 * 10^15, so it is refused. 18! is 6402373705728000, which is still safe, so the border is between 18 and 19.
- **Hints:**
  - **Hint 1:** Validate `n` first, with `Number.isInteger` and a sign check.
  - **Hint 2:** Multiply in a loop. After each multiplication, ask whether the product has passed the safe limit.
  - **Hint 3:** Pseudocode: `product` starts at 1. For each factor from 2 up to `n`, multiply the product by it and at once check whether it passed the safe limit; if so, throw. After the loop, answer the product.
- **Starter code:**

  ```js
  function safeFactorial(n) {
    // TODO: validate n, multiply in a loop, and refuse when the product passes the safe limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Index Guard

- **Difficulty:** Basic
- **Concepts:** both ends of a legal index, ordered guards, error kinds
- **Problem description:** Reading `items[index]` out of range does not throw in JavaScript, it quietly gives `undefined`. Write `itemAt(items, index)` that returns the item at `index` and refuses bad requests with clear errors, checked in this order. A non-whole `index` (text, decimal, `NaN`) throws `new TypeError('index must be a whole number')`. An empty `items` throws `new RangeError('items is empty')`. An `index` below 0 or at least `items.length` throws a `RangeError` whose message is `index 3 is outside 0..2`, with the real index and the real last legal index filled in. Test the first item, the last item, one before the start and one past the end.
- **Input:** `items`, an array; `index`, any value.
- **Output:** The item, or a thrown error.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  itemAt(['a', 'b', 'c'], 2)
  Output: 'c'
  Input:  itemAt(['a', 'b', 'c'], 3)
  Output: throws RangeError: index 3 is outside 0..2
  Input:  itemAt([], 0)
  Output: throws RangeError: items is empty
  Input:  itemAt(['a'], '0')
  Output: throws TypeError: index must be a whole number
  ```

- **Explanation:** The last legal index of three items is 2. Index 3 is one past the end, the most common off-by-one. An empty array has no legal index at all, which deserves its own message rather than "outside 0..-1".
- **Hints:**
  - **Hint 1:** The legal indexes are `0` to `items.length - 1`. Both ends are included.
  - **Hint 2:** Check the kind of value first, then the empty array, then the range. A range message for an empty array would read badly.
  - **Hint 3:** Pseudocode: if `index` is not a whole number, throw the type error. If the array is empty, throw. If `index` is below 0 or not below the length, throw the range error. Otherwise answer the item at `index`.
- **Starter code:**

  ```js
  function itemAt(items, index) {
    // TODO: refuse a bad index with the stated errors, otherwise return items[index]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Shorten Long Text

- **Difficulty:** Basic
- **Concepts:** text edge cases (empty, exact fit, one too long), an off-by-one in `slice`, guards
- **Problem description:** A table column can show at most `maxLength` characters. Write `truncateText(text, maxLength)` that returns the text unchanged when it fits (its length is at most `maxLength`), and otherwise cuts it and adds three dots so that the result has **exactly** `maxLength` characters. Refuse a `text` that is not text with `new TypeError('text must be text')`, and a `maxLength` that is not a whole number of at least 3 (three dots must fit) with `new RangeError('maxLength must be a whole number of at least 3')`. List the edge cases before you code: empty text, text of exactly `maxLength` characters, one character longer, and the smallest legal `maxLength`.
- **Input:** `text`, any value; `maxLength`, any value.
- **Output:** A string, or a thrown error.
- **Constraints:** none beyond the rules above.
- **Example:**

  ```text
  Input:  truncateText('hello world', 8)
  Output: 'hello...'
  Input:  truncateText('hello', 5)
  Output: 'hello'
  Input:  truncateText('hello!', 5)
  Output: 'he...'
  Input:  truncateText('abcd', 3)
  Output: '...'
  ```

- **Explanation:** `'hello world'` has 11 characters, so it is cut to 5 letters plus the three dots, which is 8. `'hello'` fits exactly in 5. `'hello!'` is one character too long, so only 2 letters remain. With `maxLength` 3 nothing is left but the dots.
- **Hints:**
  - **Hint 1:** Decide first whether the text fits. Is a text of exactly `maxLength` characters too long?
  - **Hint 2:** The dots take 3 of the `maxLength` places, so the kept part has `maxLength - 3` characters.
  - **Hint 3:** Pseudocode: validate both inputs. If the length is at most `maxLength`, answer the text. Otherwise answer the first `maxLength - 3` characters followed by `'...'`.
- **Starter code:**

  ```js
  function truncateText(text, maxLength) {
    // TODO: validate the inputs, then return the text, shortened with '...' when it is too long
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Does It Change My Array

- **Difficulty:** Basic
- **Concepts:** side effects, in-place change, snapshots, why test data matters
- **Problem description:** A function that sorts its input *in place* changes the caller's array, which is a surprising bug. Write `changesInput(fn, input)` that calls `fn(input)` once and returns `true` if the array `input` is different afterwards, and `false` if it is unchanged. Take a snapshot of the contents *before* the call (`JSON.stringify(input)` is enough for arrays of numbers) and compare it with the contents afterwards. The starter has a function that sorts in place and one that sorts a copy. Notice what happens when the input is already sorted.
- **Input:** `fn`, a function that takes one array; `input`, an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= input.length <= 1000`. `fn` does not throw.
- **Example:**

  ```text
  Input:  changesInput(sortedScoresInPlace, [3, 1, 2])
  Output: true
  Input:  changesInput(sortedScoresOnCopy, [3, 1, 2])
  Output: false
  Input:  changesInput(sortedScoresInPlace, [1, 2, 3])
  Output: false
  ```

- **Explanation:** Sorting `[3, 1, 2]` in place leaves the array as `[1, 2, 3]`, which differs from the snapshot. A sort on a copy leaves the original alone. The third case shows a weak test: the in-place sort is still a bug, but on an already sorted array it changes nothing, so this input cannot see it.
- **Hints:**
  - **Hint 1:** You must record the contents before the call, because afterwards the old contents are gone.
  - **Hint 2:** `const before = JSON.stringify(input);` makes a text snapshot that later changes cannot alter.
  - **Hint 3:** Idea: call `fn` on the array once, then take a fresh snapshot text and compare it with the one taken before the call.
- **Starter code:**

  ```js
  function sortedScoresInPlace(scores) {
    return scores.sort((first, second) => first - second);
  }

  function sortedScoresOnCopy(scores) {
    return scores.slice().sort((first, second) => first - second);
  }

  function changesInput(fn, input) {
    // TODO: return true when calling fn(input) leaves input with different contents
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Separate Calculating From Printing

- **Difficulty:** Basic
- **Concepts:** designing for testability, pure functions, `captureLogs`
- **Problem description:** A function that prints is hard to test, because its answer disappears into the console. The cure is to split it in two: one function **calculates** the lines and returns them, and a thin one **prints** them. Write `receiptLines(items)` that returns an array of text lines, and `printReceipt(items)` that prints each line with `console.log`. Each item is `{ name, cents }`, with the price in whole cents. A line is `name: price` with the price shown in dollars with two decimals, and the last line is `Total: ` followed by the sum. The starter gives you `formatCents`.
- **Input:** `items`, an array of `{ name, cents }`; `cents` is a whole number of at least 0.
- **Output:** `receiptLines` returns an array of lines. `printReceipt` prints them and returns nothing.
- **Constraints:** `0 <= items.length <= 100`.
- **Example:**

  ```text
  Input:  receiptLines([])
  Output: ['Total: 0.00']
  Input:  receiptLines([{ name: 'Tea', cents: 250 }])
  Output: ['Tea: 2.50', 'Total: 2.50']
  Input:  receiptLines([{ name: 'Tea', cents: 250 }, { name: 'Cake', cents: 395 }])
  Output: ['Tea: 2.50', 'Cake: 3.95', 'Total: 6.45']
  ```

- **Explanation:** 250 + 395 is 645 cents, which is `6.45`. An empty receipt still has a total line showing `0.00`. The calculation is tested by comparing arrays; only the printer needs the `captureLogs` helper.
- **Hints:**
  - **Hint 1:** Build the lines in a list while you add up the total.
  - **Hint 2:** Push one line per item, then push the total line after the loop.
  - **Hint 3:** Idea: `printReceipt` does no thinking of its own. It asks `receiptLines` for the lines and prints each one.
- **Starter code:**

  ```js
  function formatCents(cents) {
    return (cents / 100).toFixed(2);
  }

  function receiptLines(items) {
    // TODO: return the item lines followed by the total line
  }

  function printReceipt(items) {
    // TODO: print every line of the receipt with console.log
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Same Items in Any Order

- **Difficulty:** Basic
- **Concepts:** comparing results whose order is unspecified, sorting copies, duplicates
- **Problem description:** Some functions promise *which* items they return but not their order, for example "the factors of 12". A test for them must not depend on order. Write `sameItemsAnyOrder(first, second)` that returns `true` when the two arrays hold exactly the same items the same number of times, in any order. `[1, 1, 2]` and `[1, 2, 2]` are **not** the same, although both contain only 1 and 2. Do not change either input array.
- **Input:** `first` and `second`, arrays of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 1000`.
- **Example:**

  ```text
  Input:  sameItemsAnyOrder([1, 2, 3], [3, 2, 1])
  Output: true
  Input:  sameItemsAnyOrder([1, 1, 2], [1, 2, 2])
  Output: false
  Input:  sameItemsAnyOrder([], [])
  Output: true
  Input:  sameItemsAnyOrder([1], [1, 1])
  Output: false
  ```

- **Explanation:** The first pair holds the same three items. The second pair has different counts (two 1s against one 1). The last pair differs in length, so the answer is known immediately.
- **Hints:**
  - **Hint 1:** If both arrays are sorted, equal contents means equal at every position.
  - **Hint 2:** `sort` changes the array it is called on, so sort a `slice()` copy, with the comparator `(a, b) => a - b`.
  - **Hint 3:** Different lengths: `false`. Otherwise sort copies of both and compare position by position.
- **Starter code:**

  ```js
  function sameItemsAnyOrder(first, second) {
    // TODO: return true when both arrays hold the same items the same number of times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Best and Worst Case Inputs

- **Difficulty:** Basic
- **Concepts:** counting operations, best and worst case inputs, first match wins
- **Problem description:** Timing a program gives different numbers on every run, but *counting* the steps gives the same number every time. Write `searchWithCount(items, target)` that looks through `items` from the start, comparing each item with `target`, and returns `{ index, comparisons }`: the position of the **first** match (or `-1`) and how many comparisons it made. The search stops at the first match. Then decide which inputs give the best case, the worst case and the "not found" case for a list of five items.
- **Input:** `items`, an array of numbers; `target`, a number.
- **Output:** An object `{ index, comparisons }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  searchWithCount([4, 8, 15, 16, 23], 4)
  Output: { index: 0, comparisons: 1 }
  Input:  searchWithCount([4, 8, 15, 16, 23], 23)
  Output: { index: 4, comparisons: 5 }
  Input:  searchWithCount([4, 8, 15, 16, 23], 99)
  Output: { index: -1, comparisons: 5 }
  Input:  searchWithCount([], 7)
  Output: { index: -1, comparisons: 0 }
  ```

- **Explanation:** Finding the first item costs one comparison, the best case. Finding the last item, or an item that is not there, forces a look at all five items, the worst case. An empty list needs no comparison.
- **Hints:**
  - **Hint 1:** Each time you compare an item with the target, that is one comparison.
  - **Hint 2:** Keep a counter. Add 1 *before* you test the item, so the matching comparison is counted too.
  - **Hint 3:** Pseudocode: the counter starts at 0. For each position: add 1 to the counter, then if the item equals the target, answer the position and the counter right away. After the loop, answer -1 and the counter.
- **Starter code:**

  ```js
  function searchWithCount(items, target) {
    // TODO: return the position of the first match (or -1) and the number of comparisons made
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Run Every Case and Report All

- **Difficulty:** Intermediate
- **Concepts:** a test runner, crash versus wrong answer, an empty table, structured results
- **Problem description:** `assert.equal` stops at the first wrong answer. Write `runCaseTable(fn, cases)` that runs **every** case and returns a report `{ passed, failed, failures }`. A case is `{ name, args, expected }` and is run as `fn(...args)`. Compare results with `assert.deepEqual` (inside `try/catch`). A wrong answer adds the record `{ name, kind: 'wrong', expected, actual }` to `failures`. A crash inside `fn` adds `{ name, kind: 'crash', errorName }` and the run carries on. An empty `cases` array must throw `new RangeError('runCaseTable needs at least one case')`, because a run that tested nothing should never look like a pass.
- **Input:** `fn`, a function; `cases`, an array of cases.
- **Output:** The report object.
- **Constraints:** `0 <= cases.length <= 1000`.
- **Example:**

  ```text
  Input:  runCaseTable((n) => n * 2, [{ name: 'double 2', args: [2], expected: 4 },
                                      { name: 'wrong on purpose', args: [3], expected: 7 }])
  Output: { passed: 1, failed: 1,
            failures: [{ name: 'wrong on purpose', kind: 'wrong', expected: 7, actual: 6 }] }
  Input:  runCaseTable((text) => text.toUpperCase(), [{ name: 'no argument', args: [], expected: '' }])
  Output: { passed: 0, failed: 1, failures: [{ name: 'no argument', kind: 'crash', errorName: 'TypeError' }] }
  ```

- **Explanation:** 3 doubled is 6, not the expected 7, so the second case is a wrong answer and the first passes. Calling `toUpperCase` on `undefined` throws a `TypeError`, which the runner records instead of crashing.
- **Hints:**
  - **Hint 1:** Calling the function and comparing its answer are two different steps that can fail in different ways.
  - **Hint 2:** Use one `try/catch` around the call (a throw means `crash`) and a second one around `assert.deepEqual` (a throw means `wrong`). Declare `actual` before the first `try`.
  - **Hint 3:** Guard the empty table first. Then for each case: try to call, on a throw record a crash and go to the next case; otherwise try the comparison, count a pass or record a wrong answer.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function runCaseTable(fn, cases) {
    // TODO: run every case and return { passed, failed, failures }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Cases That Expect Errors

- **Difficulty:** Intermediate
- **Concepts:** error cases in a test table, `throws`, four kinds of failure
- **Problem description:** Many requirements say "this input must be refused". Extend the runner so that a case may say which error it expects. Write `runCases(fn, cases)`. A **value case** is `{ name, args, expected }`. An **error case** is `{ name, args, throws }`, where `throws` is an error name such as `'RangeError'` (a case is an error case when `throws` is not `undefined`). The report is `{ passed, failed, failures }`, and each failure is a record with one of four kinds: `{ name, kind: 'wrong', expected, actual }`, `{ name, kind: 'crash', errorName }` (a value case that threw), `{ name, kind: 'no-error', expectedError, actual }` (an error case where nothing was thrown) and `{ name, kind: 'wrong-error', expectedError, errorName }` (a different error name). An empty table throws `new RangeError('runCases needs at least one case')`.
- **Input:** `fn`, a function; `cases`, an array of value and error cases.
- **Output:** The report object.
- **Constraints:** `1 <= cases.length <= 1000` unless you are testing the empty guard.
- **Example:**

  ```text
  fn = (n) => { if (n < 0) throw new RangeError('negative'); return n; }
  Input:  runCases(fn, [{ name: 'ok', args: [4], expected: 4 },
                        { name: 'refuses -1', args: [-1], throws: 'RangeError' },
                        { name: 'wrong kind', args: [-1], throws: 'TypeError' },
                        { name: 'should refuse 4', args: [4], throws: 'RangeError' }])
  Output: { passed: 2, failed: 2, failures: [
            { name: 'wrong kind', kind: 'wrong-error', expectedError: 'TypeError', errorName: 'RangeError' },
            { name: 'should refuse 4', kind: 'no-error', expectedError: 'RangeError', actual: 4 }] }
  ```

- **Explanation:** The first two cases pass. The third expects a `TypeError` but the function throws a `RangeError`. The fourth expects a refusal, but 4 is accepted and returned.
- **Hints:**
  - **Hint 1:** For every case, first decide whether it is a value case or an error case.
  - **Hint 2:** Run the call in `try/catch` and remember what happened: an answer, or a thrown error. Then judge it by the kind of case.
  - **Hint 3:** Value case: a throw is a crash, a different answer is wrong. Error case: no throw is `no-error`, a throw with another `name` is `wrong-error`, a throw with the right `name` passes.
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  function runCases(fn, cases) {
    // TODO: run value cases and error cases, and return { passed, failed, failures }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Readable Failure Report

- **Difficulty:** Intermediate
- **Concepts:** turning data into exact text, plurals, one line per failure
- **Problem description:** A report is data, and people read text. Write `formatReport(report)` that turns the report of Problem 32 into a multi-line string. If `passed + failed` is 0, return `'No tests were run'`. If nothing failed, return `All N tests passed`, using `test` instead of `tests` when N is 1. Otherwise the first line is `P passed, F failed`, followed by one line per failure, each starting with two spaces and a dash: `  - <name>: expected <value> but got <value>` (wrong), `  - <name>: threw <errorName>` (crash), `  - <name>: expected <expectedError> but nothing was thrown` (no-error), and `  - <name>: expected <expectedError> but got <errorName>` (wrong-error). Join the lines with `'\n'`. The starter has `showValue` for the values.
- **Input:** `report`, an object `{ passed, failed, failures }`.
- **Output:** A string.
- **Constraints:** `failures.length` equals `failed`.
- **Example:**

  ```text
  Input:  formatReport({ passed: 1, failed: 0, failures: [] })
  Output: 'All 1 test passed'
  Input:  formatReport({ passed: 0, failed: 0, failures: [] })
  Output: 'No tests were run'
  Input:  formatReport({ passed: 2, failed: 1, failures: [{ name: 'half of 7', kind: 'wrong', expected: 3.5, actual: 3 }] })
  Output: '2 passed, 1 failed\n  - half of 7: expected 3.5 but got 3'
  ```

- **Explanation:** A single passing test needs the singular word. A report with no tests is different from a report with only passes. A failing report starts with counts and lists each failure under them.
- **Hints:**
  - **Hint 1:** Handle the two special cases (no tests, no failures) before the general one.
  - **Hint 2:** Build an array of lines and join it at the end. Choose each failure line by its `kind`.
  - **Hint 3:** Start the array with the summary line. For each failure, push the line for its kind (use `showValue` on `expected` and `actual`). Return the lines joined with a newline.
- **Starter code:**

  ```js
  function showValue(value) {
    if (typeof value === 'number' || value === undefined) {
      return String(value);
    }
    return JSON.stringify(value);
  }

  function formatReport(report) {
    // TODO: return the report as text, using the exact formats described above
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Calendar Date With Clear Errors

- **Difficulty:** Intermediate
- **Concepts:** parsing, one error kind per mistake, month lengths and leap years as borders
- **Problem description:** Write `parseCalendarDate(text)` that turns a date written as `DD/MM/YYYY` into an object `{ day, month, year }` of numbers. Refuse bad input with these errors, checked in this order. Not text: `TypeError` with the message `date must be text, but got number` (the real type name). Wrong shape (exactly ten characters: two digits, `/`, two digits, `/`, four digits): a plain `Error` with the message `date must look like DD/MM/YYYY, but got "1/2/2024"` (the real text in the quotes). Month outside 1 to 12: `RangeError` with `month must be 1 to 12, but got 13`. Year 0: `RangeError` with `year must be 1 to 9999, but got 0`. Day outside the month: `RangeError` with a message such as `day must be 1 to 28 for 02/2023, but got 29`, where the month and year are written as in the text. February has 29 days in a leap year (divisible by 4, except centuries that are not divisible by 400). Build a table with the borders of the calendar: 28 and 29 February in leap and non-leap years, the centuries 1900 and 2000, 30 and 31 April, and 31 December.
- **Input:** `text`, any value.
- **Output:** An object `{ day, month, year }`, or a thrown error.
- **Constraints:** Surrounding spaces are not allowed.
- **Example:**

  ```text
  Input:  parseCalendarDate('29/02/2024')
  Output: { day: 29, month: 2, year: 2024 }
  Input:  parseCalendarDate('29/02/2023')
  Output: throws RangeError: day must be 1 to 28 for 02/2023, but got 29
  Input:  parseCalendarDate('1/2/2024')
  Output: throws Error: date must look like DD/MM/YYYY, but got "1/2/2024"
  Input:  parseCalendarDate('15/13/2024')
  Output: throws RangeError: month must be 1 to 12, but got 13
  ```

- **Explanation:** 2024 is a leap year, so 29 February exists. 2023 is not, so February ends on the 28th. `'1/2/2024'` has only eight characters. Month 13 is one past the end of the year.
- **Hints:**
  - **Hint 1:** Check the kind of value, then the shape, then the month, then the year, then the day. The day limit depends on the month and year, so those come first.
  - **Hint 2:** Write two small helpers: one that says whether a year is a leap year, and one that gives the number of days in a month for a year (30 for April, June, September and November, 28 or 29 for February, otherwise 31).
  - **Hint 3:** Once the shape is right, cut the text into three parts with `slice` and convert each with `Number`. Compare the day with 1 and with the month's last day, and build the message from the parts of the text.
- **Starter code:**

  ```js
  function parseCalendarDate(text) {
    // TODO: refuse bad input with the stated errors, otherwise return { day, month, year }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Order Must Not Matter

- **Difficulty:** Intermediate
- **Concepts:** a metamorphic property, reversing a copy, tests that need no expected values
- **Problem description:** The total, the largest item and the average of a list must not depend on the **order** of the items. You can test that without knowing a single expected answer: run the function on a list and on a reversed copy of it, and compare. Write `orderSensitiveInputs(fn, inputs)` that returns the lists from `inputs` (the original arrays, in their original order) for which `fn(list)` differs from `fn(reversedCopy)`. Compare with `!==`. Do not change any input: `reverse()` changes its array, so reverse a copy made with `slice()`. The starter has two correct functions and two buggy ones. Run your function on the list `[[1, 2, 3], [5], [], [2, 9, 4, 1], [3, 3, 3]]` for each, and notice which lists can never reveal an order bug.
- **Input:** `fn`, a function that takes an array and returns a number or `null`; `inputs`, an array of arrays of numbers.
- **Output:** An array of the inputs that make `fn` order-sensitive.
- **Constraints:** `0 <= inputs.length <= 100`; each list has at most 100 numbers. `fn` does not throw.
- **Example:**

  ```text
  Input:  orderSensitiveInputs(totalOf, [[1, 2, 3], [5], [], [2, 9, 4, 1], [3, 3, 3]])
  Output: []
  Input:  orderSensitiveInputs(totalSkippingLast, [[1, 2, 3], [5], [], [2, 9, 4, 1], [3, 3, 3]])
  Output: [[1, 2, 3], [2, 9, 4, 1]]
  ```

- **Explanation:** A correct total is the same for `[1, 2, 3]` and `[3, 2, 1]`. The buggy total skips the last item, so it gives 3 for `[1, 2, 3]` but 5 for `[3, 2, 1]`. The lists `[5]`, `[]` and `[3, 3, 3]` look the same when reversed, so they can never expose this kind of bug.
- **Hints:**
  - **Hint 1:** For each input you need two answers: one for the list itself and one for its reverse.
  - **Hint 2:** `input.slice().reverse()` is a reversed copy, and the original stays as it was.
  - **Hint 3:** Pseudocode: for each list, make the reversed copy, call `fn` on both, and if the answers differ add the original list to the result.
- **Starter code:**

  ```js
  function totalOf(numbers) {
    let total = 0;
    for (const number of numbers) {
      total += number;
    }
    return total;
  }

  function totalSkippingLast(numbers) {
    let total = 0;
    for (let index = 0; index < numbers.length - 1; index += 1) {
      total += numbers[index];
    }
    return total;
  }

  function largestOfFirstTwo(numbers) {
    if (numbers.length === 0) {
      return null;
    }
    if (numbers.length === 1) {
      return numbers[0];
    }
    return Math.max(numbers[0], numbers[1]);
  }

  function orderSensitiveInputs(fn, inputs) {
    // TODO: return the inputs for which fn gives a different answer on a reversed copy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Exhaustive Check of a Digit Counter

- **Difficulty:** Intermediate
- **Concepts:** a slow trusted version, exhaustive comparison over a range, a floating-point bug
- **Problem description:** `digitCountSlow(n)` counts the digits of a positive whole number by dividing by 10 until nothing is left, so it is easy to trust. `digitCountFast(n)` uses logarithms, `Math.floor(Math.log(n) / Math.LN10) + 1`, which is much shorter, but logarithms are decimals, and decimals are slightly off. Write `disagreeingInputs(fast, trusted, low, high)` that tries every whole number from `low` to `high` (both included) and returns an array of **all** inputs where the two functions give different answers, in increasing order. Run it for 1 to 100000. Hand-picked inputs such as 5, 42 and 999 would not find the problem. Then fix `digitCountFast` by replacing the logarithm with `Math.log10`, and show that the comparison now finds nothing.
- **Input:** `fast` and `trusted`, functions of one number; `low` and `high`, whole numbers.
- **Output:** An array of the disagreeing inputs (empty when they always agree).
- **Constraints:** `low` may be greater than `high`, which means an empty range and an empty answer. Inputs are at least 1.
- **Example:**

  ```text
  Input:  disagreeingInputs(digitCountFast, digitCountSlow, 1, 100000)
  Output: [1000]
  Input:  disagreeingInputs(digitCountFast, digitCountSlow, 1, 999)
  Output: []
  Input:  disagreeingInputs(digitCountFast, digitCountSlow, 5, 3)
  Output: []
  ```

- **Explanation:** Out of 100000 inputs only 1000 breaks: `Math.log(1000) / Math.LN10` is `2.9999999999999996`, not 3, so `Math.floor` gives 2 and the fast function says 3 digits instead of 4. The inputs 999 and 1001 are fine, which is why the failure hides from spot checks.
- **Hints:**
  - **Hint 1:** The slow function defines the right answer. You only need to find the inputs where the other one differs.
  - **Hint 2:** Loop over every number from `low` to `high` and compare the two answers with `!==`.
  - **Hint 3:** Pseudocode: start with an empty list. For each number, if the two answers differ, add the number to the list. Return the list. A loop whose start is above its end never runs, which handles `5, 3`.
- **Starter code:**

  ```js
  function digitCountSlow(n) {
    let count = 0;
    let remaining = n;
    while (remaining > 0) {
      count += 1;
      remaining = Math.floor(remaining / 10);
    }
    return count;
  }

  function digitCountFast(n) {
    return Math.floor(Math.log(n) / Math.LN10) + 1;
  }

  function disagreeingInputs(fast, trusted, low, high) {
    // TODO: return every input from low to high where fast and trusted differ
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Round Trip Property

- **Difficulty:** Intermediate
- **Concepts:** property testing, encode and decode, a bug that only zero reveals
- **Problem description:** Sometimes you have no list of expected answers, but you know a property that must always hold. Converting a number to binary text and back must give the same number. Write `roundTripFailures(encode, decode, values)` that returns, in order, the values for which `decode(encode(value)) !== value`. The starter has a hand-written `toBinaryText` and a `fromBinaryText` that uses `Number.parseInt(text, 2)`. Run your function on the values 0 to 20, find the one input that breaks the pair, and then write a corrected `toBinaryTextFixed` and show that it passes.
- **Input:** `encode` and `decode`, functions of one value; `values`, an array.
- **Output:** An array of the values that do not survive the round trip.
- **Constraints:** `values` holds whole numbers from 0 to 1000000.
- **Example:**

  ```text
  Input:  roundTripFailures(toBinaryText, fromBinaryText, [0, 1, 2, 5, 255])
  Output: [0]
  Input:  roundTripFailures(toBinaryTextFixed, fromBinaryText, [0, 1, 2, 5, 255])
  Output: []
  ```

- **Explanation:** `toBinaryText(0)` returns the empty text, because its loop never runs, and `Number.parseInt('', 2)` is `NaN`, which is not 0. Every other value comes back unchanged. The round-trip test found the bug without anyone writing the expected binary text.
- **Hints:**
  - **Hint 1:** For each value, send it through `encode` and then through `decode`, and compare with the original.
  - **Hint 2:** Collect the values where the comparison fails. `NaN !== 0` is `true`, so a `NaN` result counts as a failure too.
  - **Hint 3:** For the fix, 0 is the one value for which the digit loop makes no digits. Decide what its text should be, and return it before the loop.
- **Starter code:**

  ```js
  function toBinaryText(number) {
    let text = '';
    let remaining = number;
    while (remaining > 0) {
      text = String(remaining % 2) + text;
      remaining = Math.floor(remaining / 2);
    }
    return text;
  }

  function fromBinaryText(text) {
    return Number.parseInt(text, 2);
  }

  function roundTripFailures(encode, decode, values) {
    // TODO: return the values where decode(encode(value)) is not the original value
  }

  function toBinaryTextFixed(number) {
    // TODO: copy toBinaryText and make it work for 0 as well
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Rotate Right Fast and Slow

- **Difficulty:** Intermediate
- **Concepts:** a trusted slow version, positive remainder, large and negative steps, the empty array
- **Problem description:** `rotateRight(items, steps)` returns a **new** array in which every item has moved `steps` places to the right, and the items that fall off the end reappear at the front: rotating `[1, 2, 3, 4]` right by 1 gives `[4, 1, 2, 3]`. Negative `steps` rotate left, `steps` larger than the length keep going round, and an empty array gives an empty array. The starter has `rotateRightSlow`, which moves one item at a time and is easy to believe. Write the **fast** version with `slice` and `concat` (no loop over the steps), then compare it with the slow one for every length from 0 to 6 and every `steps` from -15 to 15.
- **Input:** `items`, an array; `steps`, a whole number.
- **Output:** A new rotated array.
- **Constraints:** `0 <= items.length <= 1000`; `-1000000 <= steps <= 1000000`.
- **Example:**

  ```text
  Input:  rotateRight([1, 2, 3, 4], 1)
  Output: [4, 1, 2, 3]
  Input:  rotateRight([1, 2, 3, 4], -1)
  Output: [2, 3, 4, 1]
  Input:  rotateRight([1, 2, 3, 4], 6)
  Output: [3, 4, 1, 2]
  Input:  rotateRight([], 3)
  Output: []
  ```

- **Explanation:** Rotating by 6 on four items is the same as rotating by 2, because every 4 steps bring the array back. Rotating left by 1 is the same as rotating right by 3. An empty array has nothing to move, and `steps % 0` would be `NaN`.
- **Hints:**
  - **Hint 1:** After `length` steps the array is back where it started, so only `steps` modulo `length` matters.
  - **Hint 2:** Use the positive remainder `((a % n) + n) % n` from the lesson (section D3) so that negative steps work. Then the last `shift` items move to the front.
  - **Hint 3:** Return `[]` for an empty array. Otherwise reduce `steps` to a positive `shift` below the length. The last `shift` items go to the front, followed by the rest, so you need two slices joined with `concat`.
- **Starter code:**

  ```js
  function rotateRightSlow(items, steps) {
    if (items.length === 0) {
      return [];
    }
    const copy = items.slice();
    for (let done = 0; done < Math.abs(steps); done += 1) {
      if (steps > 0) {
        copy.unshift(copy.pop());
      } else {
        copy.push(copy.shift());
      }
    }
    return copy;
  }

  function rotateRight(items, steps) {
    // TODO: return a new array rotated right by steps places, without looping over the steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Repeatable Random Numbers

- **Difficulty:** Intermediate
- **Concepts:** seeded generators, closures, repeatable tests
- **Problem description:** Random test inputs find bugs that hand-picked ones miss, but a failure you cannot repeat is almost useless. A **seeded** generator gives the same sequence every time it starts from the same seed. Write `makeSeededRandom(seed)` that returns a function `nextNumber()`. Inside, a variable `state` starts as `seed`. Each call to `nextNumber()` sets `state = (state * 1664525 + 1013904223) % 4294967296` and returns `state / 4294967296`, a number from 0 up to (not including) 1. Refuse a `seed` that is not a whole number from 0 to 4294967295 with `new RangeError('seed must be a whole number from 0 to 4294967295')`.
- **Input:** `seed`, any value.
- **Output:** A function that returns the next number each time it is called.
- **Constraints:** The multiplication stays below `Number.MAX_SAFE_INTEGER`, so the numbers are exact.
- **Example:**

  ```text
  Input:  makeSeededRandom(1)() * 4294967296
  Output: 1015568748
  Input:  two generators made with the same seed, called three times each
  Output: both give the same three numbers
  Input:  makeSeededRandom(-1)
  Output: throws RangeError: seed must be a whole number from 0 to 4294967295
  ```

- **Explanation:** With seed 1 the first state is `1 * 1664525 + 1013904223 = 1015568748`, and the returned number is that state divided by 4294967296. Two generators with the same seed walk through the same states, so a failing random test can be run again exactly.
- **Hints:**
  - **Hint 1:** The generator has to remember `state` between calls. A function that returns another function can hold it.
  - **Hint 2:** Declare `state` with `let` in the outer function and update it inside the returned function.
  - **Hint 3:** Validate the seed, set `state = seed`, and return a function that updates `state` with the formula above and returns `state` divided by 4294967296.
- **Starter code:**

  ```js
  function makeSeededRandom(seed) {
    // TODO: validate the seed, keep a state variable, and return the nextNumber function
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Which Test Fails Which Version

- **Difficulty:** Intermediate
- **Concepts:** a failure matrix, weak test tables, columns that never fail
- **Problem description:** Four versions of the leap-year rule are in the starter: one with no century rule, one that forgets the 400 rule, one with a wrong 200 rule, and a correct one. Write `failureMatrix(versions, cases)` that returns an array of rows, **one row per case**, where each row has **one boolean per version**: `true` when that version gives a wrong answer for that case. A case is `{ name, args, expected }`. Then write `silentVersions(matrix, versionCount)` that returns the positions of the versions that fail **no** case at all. A silent version is either correct or not tested well enough.
- **Input:** `versions`, an array of functions; `cases`, an array of cases; `matrix`, the result of `failureMatrix`; `versionCount`, a whole number.
- **Output:** `failureMatrix` returns an array of arrays of booleans. `silentVersions` returns an array of positions.
- **Constraints:** No version throws.
- **Example:**

  ```text
  cases: 2024 (true), 2023 (false), 1900 (false), 2000 (true), 2200 (false)
  Input:  failureMatrix(leapVersions, cases)
  Output: [[false, false, false, false],
           [false, false, false, false],
           [true,  false, false, false],
           [false, true,  false, false],
           [true,  false, true,  false]]
  Input:  silentVersions(thatMatrix, 4)
  Output: [3]
  ```

- **Explanation:** The year 1900 exposes only the first version, 2000 only the second, and 2200 exposes the first and the third. The ordinary years 2024 and 2023 expose none, so a table made only of ordinary years would leave all four versions silent. After all five cases only the correct version (position 3) is silent.
- **Hints:**
  - **Hint 1:** The answer is a table with cases down the side and versions across the top.
  - **Hint 2:** Build one row per case with an inner loop over the versions. Each cell is whether the version's answer differs from `expected`.
  - **Hint 3:** For `silentVersions`, look at each column: a version is silent when its cell is `false` in every row. Report the positions of such columns.
- **Starter code:**

  ```js
  function leapNoCenturyRule(year) {
    return year % 4 === 0;
  }
  function leapNo400Rule(year) {
    return year % 4 === 0 && year % 100 !== 0;
  }
  function leapWrong200Rule(year) {
    return year % 100 === 0 ? year % 200 === 0 : year % 4 === 0;
  }
  function leapCorrect(year) {
    return year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0);
  }
  const leapVersions = [leapNoCenturyRule, leapNo400Rule, leapWrong200Rule, leapCorrect];

  function failureMatrix(versions, cases) {
    // TODO: return one row per case, with one boolean per version (true when that version is wrong)
  }

  function silentVersions(matrix, versionCount) {
    // TODO: return the positions of the versions that fail no case
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Random Search With a Seed

- **Difficulty:** Medium
- **Concepts:** seeded random testing, repeatable failures, comparing a fast version with a trusted one
- **Problem description:** When the inputs are too many to try all, test random ones, but use a **seeded** generator so that a failure can be repeated. The starter has `makeGenerator(seed)` (the generator from Problem 39), a trusted `lcmTrusted(a, b)` that counts up until both numbers divide, and `lcmBuggy(a, b)`, a faster version with a hidden flaw. Write `randomSearch(fast, trusted, nextNumber, tries)` that makes up to `tries` attempts. Each attempt draws two numbers `a` and `b`, each as `1 + Math.floor(nextNumber() * 60)` (`a` first), and compares `fast(a, b)` with `trusted(a, b)`. At the first disagreement return `{ attempt, a, b, fast, trusted }`, where `attempt` counts from 1 and `fast` and `trusted` are the two answers. If every attempt agrees, return `null`. Run it with seeds 1 and 42, and note that the same seed always finds the same failure.
- **Input:** `fast` and `trusted`, functions of two numbers; `nextNumber`, a function that returns a number from 0 up to 1; `tries`, a whole number.
- **Output:** An object describing the first disagreement, or `null`.
- **Constraints:** `0 <= tries <= 10000`.
- **Example:**

  ```text
  Input:  randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 200)
  Output: { attempt: 26, a: 20, b: 2, fast: 40, trusted: 20 }
  Input:  randomSearch(lcmBuggy, lcmTrusted, makeGenerator(42), 200)
  Output: { attempt: 8, a: 36, b: 6, fast: 216, trusted: 36 }
  Input:  randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 0)
  Output: null
  ```

- **Explanation:** With seed 1 the first 25 random pairs all agree, and the 26th is `a = 20`, `b = 2`. The buggy function mishandles the case where `a` is a multiple of `b` and returns 40 instead of 20. A different seed produces a different sequence, but a seed never changes its own sequence, so the failure can be reproduced and studied.
- **Hints:**
  - **Hint 1:** A loop over `attempt` from 1 to `tries` is enough. Draw the numbers inside it.
  - **Hint 2:** Draw `a` before `b`, because the generator gives the next number each time it is called, and the order decides which numbers you get.
  - **Hint 3:** Pseudocode: for each attempt, draw `a`, draw `b`, call both functions, and if the answers differ return the record at once. After the loop return `null`.
- **Starter code:**

  ```js
  function makeGenerator(seed) {
    let state = seed;
    return function nextNumber() {
      state = (state * 1664525 + 1013904223) % 4294967296;
      return state / 4294967296;
    };
  }

  function gcdOf(a, b) {
    let x = a;
    let y = b;
    while (y !== 0) {
      const remainder = x % y;
      x = y;
      y = remainder;
    }
    return x;
  }

  function lcmTrusted(a, b) {
    let multiple = Math.max(a, b);
    while (multiple % a !== 0 || multiple % b !== 0) {
      multiple += 1;
    }
    return multiple;
  }

  function lcmBuggy(a, b) {
    if (a % b === 0) {
      return a * b;
    }
    return (a * b) / gcdOf(a, b);
  }

  function randomSearch(fast, trusted, nextNumber, tries) {
    // TODO: draw random pairs and return the first attempt where fast and trusted disagree, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Every Small Array

- **Difficulty:** Medium
- **Concepts:** exhaustive generation, an odometer loop, counting how many inputs there are
- **Problem description:** Most bugs show up on small inputs, so a strong test tries **every** small input. Write `allSmallArrays(maxLength, maxValue)` that returns every array whose length is from 0 to `maxLength` and whose items are whole numbers from 0 to `maxValue`. Order them by length (shortest first), and within one length in dictionary order, like counting: `[0, 0]`, `[0, 1]`, `[1, 0]`, `[1, 1]`. Do this with loops, using an **odometer**: keep an array of `length` digits that start at 0, record a copy, then add one to the last digit, carrying to the left whenever a digit passes `maxValue`.
- **Input:** `maxLength` and `maxValue`, whole numbers.
- **Output:** An array of arrays.
- **Constraints:** `0 <= maxLength <= 6` and `0 <= maxValue <= 4`.
- **Example:**

  ```text
  Input:  allSmallArrays(2, 1)
  Output: [[], [0], [1], [0, 0], [0, 1], [1, 0], [1, 1]]
  Input:  allSmallArrays(1, 2)
  Output: [[], [0], [1], [2]]
  Input:  allSmallArrays(0, 5)
  Output: [[]]
  ```

- **Explanation:** There is one array of length 0, two of length 1 and four of length 2, which is 7 in all. In general length `L` has `(maxValue + 1)` to the power `L` arrays. Always record a **copy** of the odometer, because the odometer keeps changing.
- **Hints:**
  - **Hint 1:** Do one length at a time. For length 0 there is exactly one array, the empty one.
  - **Hint 2:** Counting in a number system with `maxValue + 1` digits: increase the last digit; if it was already `maxValue`, set it to 0 and move one place left.
  - **Hint 3:** For each length, make `length` zeros. Loop: push `digits.slice()`; move a `position` from the end leftwards while the digit there equals `maxValue`, setting each to 0. If `position` fell off the left end you are done, otherwise add 1 to that digit.
- **Starter code:**

  ```js
  function allSmallArrays(maxLength, maxValue) {
    // TODO: return every array of length 0..maxLength with items 0..maxValue, shortest and smallest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Second Largest Against a Sorted Copy

- **Difficulty:** Medium
- **Concepts:** a single-pass function, a trusted version, exhaustive testing on small arrays
- **Problem description:** The **second largest distinct** value of a list is the biggest value that is smaller than the maximum. `[7, 7, 3]` has second largest 3, not 7. If the list has fewer than two different values the answer is `null`. Write `secondLargestDistinct(numbers)` as a **single pass** with two variables, `largest` and `second`, and no sorting. The starter has `secondLargestTrusted`, which sorts a copy and is easy to believe. Then check your function against it for **every** array of length 0 to 4 whose items come from -1, 0 and 1 (generate them with loops, as in Problem 42). A version that forgets duplicates fails this check quickly.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A number, or `null`.
- **Constraints:** `0 <= numbers.length <= 1000`. Values can be negative.
- **Example:**

  ```text
  Input:  secondLargestDistinct([4, 9, 2])
  Output: 4
  Input:  secondLargestDistinct([7, 7, 3])
  Output: 3
  Input:  secondLargestDistinct([5, 5])
  Output: null
  Input:  secondLargestDistinct([-4, -9])
  Output: -9
  ```

- **Explanation:** For `[4, 9, 2]` the maximum is 9 and the largest value below it is 4. In `[7, 7, 3]` the repeated 7 does not count twice. `[5, 5]` has only one distinct value. Negative values must work, so the starting variables cannot be 0.
- **Hints:**
  - **Hint 1:** Keep the largest value seen so far and the largest value seen that is *smaller* than it. Before any value, both are `null`.
  - **Hint 2:** For each value there are three cases: it is a new maximum, it equals the maximum, or it is smaller than the maximum.
  - **Hint 3:** New maximum: the old maximum becomes `second`, the value becomes `largest`. Equal to `largest`: ignore. Smaller than `largest` and bigger than `second` (or `second` is `null`): it becomes `second`.
- **Starter code:**

  ```js
  function secondLargestTrusted(numbers) {
    const sorted = numbers.slice().sort((first, second) => second - first);
    for (const value of sorted) {
      if (value < sorted[0]) {
        return value;
      }
    }
    return null;
  }

  function secondLargestDistinct(numbers) {
    // TODO: one pass, two variables (largest and second), no sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Is This a Valid Sort

- **Difficulty:** Medium
- **Concepts:** property checks, a result with no expected value, matching items without sorting
- **Problem description:** To test a sorting function you do not need to know the sorted answer. You only need to check two properties of the result. It must be in **ascending order** (each item at least as big as the one before it), and it must be a **rearrangement** of the original: the same items the same number of times, nothing lost, nothing invented. Write `isValidSortResult(original, result)` that returns `true` only when both properties hold. Do not sort anything. For the rearrangement, give each item of `result` a partner in `original` that has not been used yet, and fail if no partner exists.
- **Input:** `original` and `result`, arrays of whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 500`.
- **Example:**

  ```text
  Input:  isValidSortResult([3, 1, 2], [1, 2, 3])
  Output: true
  Input:  isValidSortResult([3, 1, 2], [1, 2, 2])
  Output: false
  Input:  isValidSortResult([3, 1, 2], [3, 2, 1])
  Output: false
  Input:  isValidSortResult([2, 2, 1], [1, 2, 2])
  Output: true
  ```

- **Explanation:** `[1, 2, 2]` is in order but has lost the 3 and invented a second 2. `[3, 2, 1]` has the right items but is in the wrong order. `[1, 2, 2]` is a valid sort of `[2, 2, 1]`, where the duplicate 2 matches two different 2s.
- **Hints:**
  - **Hint 1:** If the lengths differ the answer is already `false`.
  - **Hint 2:** Check the order with one pass over `result`. For the items, keep a list of `used` flags, one per position of `original`.
  - **Hint 3:** For each item of `result`, scan `original` for a position that is not used and holds the same value; mark it used. If the scan finds none, return `false`.
- **Starter code:**

  ```js
  function isValidSortResult(original, result) {
    // TODO: true only when result is in ascending order and holds the same items as original
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Cases From a Rules Table

- **Difficulty:** Medium
- **Concepts:** deriving boundary cases from data, removing repeats, expected values from the rule
- **Problem description:** A shipping price depends on weight tiers, each `{ maxWeight, price }`, sorted by `maxWeight`. A parcel belongs to the **first** tier whose `maxWeight` is at least its weight, and a parcel heavier than every tier cannot be shipped (price `null`). Weights are whole numbers from 1 up. Write `boundaryCasesForTiers(tiers)` that **generates the test cases**: for the weight 1, and for every tier the weight `maxWeight` and the weight `maxWeight + 1`. Return them as `{ name, weight, expected }`, sorted by weight with no repeated weight, where `name` is `weight W` and `expected` comes from the rules table (not from any function under test).
- **Input:** `tiers`, an array of `{ maxWeight, price }` with increasing `maxWeight`.
- **Output:** An array of cases.
- **Constraints:** `1 <= tiers.length <= 20`; `maxWeight` values are whole numbers of at least 1.
- **Example:**

  ```text
  Input:  boundaryCasesForTiers([{ maxWeight: 1, price: 5 }, { maxWeight: 5, price: 8 }, { maxWeight: 20, price: 15 }])
  Output: weights 1, 2, 5, 6, 20, 21 with expected 5, 8, 8, 15, 15, null
  Input:  boundaryCasesForTiers([{ maxWeight: 1, price: 5 }, { maxWeight: 2, price: 9 }])
  Output: weights 1, 2, 3 with expected 5, 9, null
  ```

- **Explanation:** For the first table the borders are 1/2, 5/6 and 20/21, so the three-point rule gives 1, 2, 5, 6, 20 and 21. In the second table the tiers are one apart, so `maxWeight + 1` of the first tier equals the `maxWeight` of the second (weight 2). Without removing repeats the list would contain weight 2 twice.
- **Hints:**
  - **Hint 1:** Collect the candidate weights first, then turn them into cases.
  - **Hint 2:** Add a weight to the result only if it is not already there, and sort the weights with the comparator `(a, b) => a - b`.
  - **Hint 3:** The expected price for a weight is found by walking the tiers in order and returning the price of the first one with `maxWeight >= weight`, or `null` when none matches.
- **Starter code:**

  ```js
  function boundaryCasesForTiers(tiers) {
    // TODO: return { name, weight, expected } cases for the weight 1 and both sides of every tier border
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Smallest Catching Set

- **Difficulty:** Medium
- **Concepts:** choosing few tests that catch every bug, greedy selection, ties
- **Problem description:** You have candidate test inputs and a set of known buggy versions, numbered `0` to `bugCount - 1`. You have worked out which bugs each candidate exposes: `catches[i]` is the array of bug numbers that candidate `i` catches. Running every candidate is slow, so pick few. Write `pickCatchingInputs(catches, bugCount)` using this **greedy** rule: repeatedly choose the candidate that catches the most bugs *not yet caught* (on a tie take the lowest index), and stop when every bug is caught or no candidate catches a new one. Return the chosen indexes in the order they were chosen. A bug that no candidate catches stays uncaught. Greedy gives a small set, but not always the very smallest.
- **Input:** `catches`, an array of arrays of bug numbers without repeats; `bugCount`, a whole number.
- **Output:** An array of chosen candidate indexes.
- **Constraints:** `0 <= catches.length <= 100`, `0 <= bugCount <= 100`.
- **Example:**

  ```text
  Input:  pickCatchingInputs([[0, 1], [2], [1, 2, 3], [0]], 4)
  Output: [2, 0]
  Input:  pickCatchingInputs([[0], [0]], 3)
  Output: [0]
  Input:  pickCatchingInputs([], 0)
  Output: []
  ```

- **Explanation:** In the first example candidate 2 catches three new bugs (1, 2 and 3), the most. Then only bug 0 is left, and candidates 0 and 3 both catch it, so the lower index 0 wins the tie. In the second example bugs 1 and 2 are never caught by anything, so after candidate 0 nothing new can be gained.
- **Hints:**
  - **Hint 1:** Keep one flag per bug saying whether it is already caught.
  - **Hint 2:** In each round, for every candidate count the bugs in its list that are not yet caught. Remember the best count and its index, replacing it only for a strictly bigger count.
  - **Hint 3:** If the best count is 0 stop. Otherwise add the best index to the answer, mark its bugs as caught, and start another round.
- **Starter code:**

  ```js
  function pickCatchingInputs(catches, bugCount) {
    // TODO: greedily pick candidates until every catchable bug is caught
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Branch Coverage by Hand

- **Difficulty:** Medium
- **Concepts:** branch coverage, instrumented code, a test set that never reaches some code
- **Problem description:** A test can only find a bug in code it **runs**. Every `if` has two sides, and a test table should reach each side at least once. The starter has `shippingCostTraced(weight, isExpress, hits)`, a function that records the name of every branch it takes by pushing it onto the array `hits`. The seven branch names are listed in `allBranches`. Write `uncoveredBranches(calls)`, where each call is an array `[weight, isExpress]`. Run the traced function once per call, sharing one `hits` array, and return the names from `allBranches` that were **never** hit, in the order of `allBranches`.
- **Input:** `calls`, an array of `[weight, isExpress]` pairs.
- **Output:** An array of branch names that no call reached.
- **Constraints:** `0 <= calls.length <= 100`; weights are whole numbers of at least 1.
- **Example:**

  ```text
  Input:  uncoveredBranches([[1, false], [5, true]])
  Output: ['heavy', 'capped']
  Input:  uncoveredBranches([[30, true]])
  Output: ['light', 'medium', 'standard', 'uncapped']
  Input:  uncoveredBranches([[1, false], [5, true], [30, false]])
  Output: []
  Input:  uncoveredBranches([])
  Output: ['light', 'medium', 'heavy', 'express', 'standard', 'capped', 'uncapped']
  ```

- **Explanation:** Weight 1 takes `light`, `standard` and `uncapped`. Weight 5 with express takes `medium`, `express` and `uncapped`. Neither takes `heavy` or `capped`. The third list adds weight 30, which is heavy and costs 48 before the cap of 40, so it reaches `heavy` and `capped`.
- **Hints:**
  - **Hint 1:** Run the traced function for every call first, then look at what was recorded.
  - **Hint 2:** Pass the same `hits` array to each call, so it collects the branch names of all calls.
  - **Hint 3:** For each name in `allBranches`, if `hits` does not include it, add it to the answer.
- **Starter code:**

  ```js
  const allBranches = ['light', 'medium', 'heavy', 'express', 'standard', 'capped', 'uncapped'];

  function shippingCostTraced(weight, isExpress, hits) {
    let cost;
    if (weight <= 1) {
      hits.push('light');
      cost = 5;
    } else if (weight <= 10) {
      hits.push('medium');
      cost = 8;
    } else {
      hits.push('heavy');
      cost = 8 + (weight - 10) * 2;
    }
    if (isExpress) {
      hits.push('express');
      cost = cost * 2;
    } else {
      hits.push('standard');
    }
    if (cost > 40) {
      hits.push('capped');
      cost = 40;
    } else {
      hits.push('uncapped');
    }
    return cost;
  }

  function uncoveredBranches(calls) {
    // TODO: run every call with one shared hits array and return the branch names never hit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Validate an Order Record

- **Difficulty:** Medium
- **Concepts:** validating nested records, precise messages with paths, wrong types at every level
- **Problem description:** An order is `{ customer, items }`, where `items` is an array of `{ name, quantity }`. Write `orderProblems(order)` that returns an array of messages, one per problem, in this order: first the customer, then the items list, then each item in order (its `name` problem, then its `quantity` problem). The messages are: `'order must be an object'` (when `order` is `null`, an array or not an object; return only this), `'customer must be non-empty text'`, `'items must be an array'` (skip the item checks), `'items must not be empty'`, `'items[1] must be an object'` (with the real position; skip that item's fields), `'items[1].name must be non-empty text'` and `'items[1].quantity must be a whole number from 1 to 99'`. Text made only of spaces is empty. A valid order gives `[]`.
- **Input:** `order`, any value.
- **Output:** An array of message texts.
- **Constraints:** The function must never throw, whatever it is given.
- **Example:**

  ```text
  Input:  orderProblems({ customer: 'Ann', items: [{ name: 'Tea', quantity: 2 }] })
  Output: []
  Input:  orderProblems(null)
  Output: ['order must be an object']
  Input:  orderProblems({})
  Output: ['customer must be non-empty text', 'items must be an array']
  Input:  orderProblems({ customer: 'Ann', items: [{ name: 'Tea', quantity: 2 }, { name: ' ', quantity: 0 }, null] })
  Output: ['items[1].name must be non-empty text', 'items[1].quantity must be a whole number from 1 to 99',
           'items[2] must be an object']
  ```

- **Explanation:** An empty object has no customer and no items array, so it breaks two rules. In the last example item 1 has a blank name and a zero quantity, and item 2 is `null`, so only its object check applies.
- **Hints:**
  - **Hint 1:** Work from the outside in: the order, then its fields, then each item. Guard each level before you read inside it, because `null.name` would throw.
  - **Hint 2:** "Is an object" means `typeof` is `'object'`, it is not `null`, and `Array.isArray` is `false`.
  - **Hint 3:** Return early for a non-object order. Push the customer problem, then handle `items`: not an array, empty, or loop over the positions pushing item messages whose text contains the position.
- **Starter code:**

  ```js
  function orderProblems(order) {
    // TODO: return every problem with the order as a message, or an empty array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Edge Arrays From Constraints

- **Difficulty:** Medium
- **Concepts:** deriving inputs from constraints, extreme corners, removing duplicate inputs
- **Problem description:** A judge promises "the array has `minLength` to `maxLength` items, each from `minValue` to `maxValue`". Write `edgeArraysFor(constraints)` that builds the extreme arrays a tester should try, in this order, skipping any array that was already produced: (1) `[]` if `minLength` is 0; (2) an array of length `max(minLength, 1)` filled with `minValue`; (3) the same length filled with `maxValue`; (4) an array of length `maxLength` filled with `minValue`; (5) an array of length `maxLength` filled with `maxValue`; (6) an array of length `maxLength` that alternates `minValue`, `maxValue`, `minValue`, and so on. Two arrays are the same when they have the same items (compare their `JSON.stringify` text).
- **Input:** `constraints`, an object `{ minLength, maxLength, minValue, maxValue }`.
- **Output:** An array of arrays.
- **Constraints:** `0 <= minLength <= maxLength`, `1 <= maxLength <= 10`, `minValue <= maxValue`.
- **Example:**

  ```text
  Input:  edgeArraysFor({ minLength: 0, maxLength: 3, minValue: -5, maxValue: 5 })
  Output: [[], [-5], [5], [-5, -5, -5], [5, 5, 5], [-5, 5, -5]]
  Input:  edgeArraysFor({ minLength: 2, maxLength: 2, minValue: 1, maxValue: 9 })
  Output: [[1, 1], [9, 9], [1, 9]]
  Input:  edgeArraysFor({ minLength: 1, maxLength: 1, minValue: 0, maxValue: 0 })
  Output: [[0]]
  ```

- **Explanation:** In the second example `minLength` equals `maxLength`, so items (4) and (5) repeat items (2) and (3) and are skipped. In the third example every candidate is `[0]`, so only one array remains.
- **Hints:**
  - **Hint 1:** Write a small helper that makes an array of a given length filled with one value.
  - **Hint 2:** Collect the candidates in the stated order first, then keep a candidate only if its `JSON.stringify` text has not been seen.
  - **Hint 3:** For the alternating array, the item at position `index` is `minValue` when `index` is even and `maxValue` when it is odd.
- **Starter code:**

  ```js
  function edgeArraysFor(constraints) {
    // TODO: build the extreme arrays in the stated order, without repeats
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Run a Suite of Suites

- **Difficulty:** Medium
- **Concepts:** composing a runner, error cases and a report into one tool, guards for empty input
- **Problem description:** Build the final piece of a tiny test framework. A **suite** is `{ title, fn, cases }`, where `cases` use the formats of Problem 32 (value cases and error cases). Write `runSuite(suites)` that runs every suite with the ready-made `runOneSuite` from the starter and returns `{ text, passed, failed }`. The `text` has, per suite, a header `<title>: <P> passed, <F> failed`, followed by one `  - <description>` line for each failure (the starter's `describeFailure` makes the description), and ends with the line `Total: <P> passed, <F> failed`, all joined with `'\n'`. `passed` and `failed` are the totals over all suites. Refuse an empty `suites` array with `new RangeError('runSuite needs at least one suite')`, and a suite with no cases with a `RangeError` whose message is `suite "empty" has no cases`, using the suite's own title.
- **Input:** `suites`, an array of suites.
- **Output:** An object `{ text, passed, failed }`, or a thrown `RangeError`.
- **Constraints:** `1 <= suites.length <= 50` unless you are testing the guard.
- **Example:**

  ```text
  Input:  runSuite([
            { title: 'double', fn: (n) => n * 2,
              cases: [{ name: 'two', args: [2], expected: 4 }, { name: 'zero', args: [0], expected: 0 }] },
            { title: 'refuseNegative', fn: refuseNegative,
              cases: [{ name: 'ok', args: [4], expected: 4 }, { name: 'refuses -1', args: [-1], throws: 'RangeError' },
                      { name: 'should refuse 4', args: [4], throws: 'RangeError' }] }])
  Output: { passed: 4, failed: 1, text:
            'double: 2 passed, 0 failed\n' +
            'refuseNegative: 2 passed, 1 failed\n' +
            '  - should refuse 4: expected RangeError but nothing was thrown\n' +
            'Total: 4 passed, 1 failed' }
  ```

- **Explanation:** The first suite passes both cases. In the second, the case `should refuse 4` expects an error, but 4 is accepted. The totals add the two suites: 2 + 2 passed and 0 + 1 failed.
- **Hints:**
  - **Hint 1:** Run the guards first, then process the suites one by one while keeping running totals.
  - **Hint 2:** Per suite, `runOneSuite(suite.fn, suite.cases)` gives `{ passed, failed, failures }`. Use it for the header, the failure lines and the totals.
  - **Hint 3:** Start an array of lines and two totals. For each suite push its header, push `'  - ' + describeFailure(failure)` for each failure, and add its counts. After the loop push the total line and join with newlines.
- **Starter code:**

  ```js
  function runOneSuite(fn, cases) {
    const report = { passed: 0, failed: 0, failures: [] };
    for (const testCase of cases) {
      let actual;
      let thrown = null;
      try {
        actual = fn(...testCase.args);
      } catch (error) {
        thrown = error;
      }
      let failure = null;
      if (testCase.throws !== undefined) {
        if (thrown === null) {
          failure = { name: testCase.name, kind: 'no-error', expectedError: testCase.throws };
        } else if (thrown.name !== testCase.throws) {
          failure = { name: testCase.name, kind: 'wrong-error', expectedError: testCase.throws, errorName: thrown.name };
        }
      } else if (thrown !== null) {
        failure = { name: testCase.name, kind: 'crash', errorName: thrown.name };
      } else if (JSON.stringify(actual) !== JSON.stringify(testCase.expected)) {
        failure = { name: testCase.name, kind: 'wrong', expected: testCase.expected, actual };
      }
      if (failure === null) {
        report.passed += 1;
      } else {
        report.failed += 1;
        report.failures.push(failure);
      }
    }
    return report;
  }

  function describeFailure(failure) {
    if (failure.kind === 'wrong') {
      return `${failure.name}: expected ${JSON.stringify(failure.expected)} but got ${JSON.stringify(failure.actual)}`;
    }
    if (failure.kind === 'crash') {
      return `${failure.name}: threw ${failure.errorName}`;
    }
    if (failure.kind === 'no-error') {
      return `${failure.name}: expected ${failure.expectedError} but nothing was thrown`;
    }
    return `${failure.name}: expected ${failure.expectedError} but got ${failure.errorName}`;
  }

  function runSuite(suites) {
    // TODO: run every suite and return { text, passed, failed } as described
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the three boundary cases (just below, on, just above) for any border in a rule.
- [ ] I can list typical, boundary and invalid inputs for a requirement, with expected results worked out by hand.
- [ ] I can name the edge cases for numbers, text, arrays and ranges, and try sizes 0, 1 and 2 first.
- [ ] I can find an off-by-one error by tracing the first and last trips of a loop.
- [ ] I can derive edge inputs from constraints, including the largest possible total.
- [ ] I can validate input with guard clauses and test each guard's error name and message.
- [ ] I can explain why strict `assert.equal` fails for `-0` against `0` and for two equal arrays.
- [ ] I can write a test runner that reports every failure and complains when it ran nothing.
- [ ] I can check a fast function against a slow trusted version on every small input and on seeded random inputs.
- [ ] I can test with a property (such as a reversed input giving the same answer) and judge which tests catch which bugs.

## Solutions and Explanations

### Solution 01: Pass Mark Boundary

```js
const assert = require('node:assert/strict');

function gradeResult(score) {
  if (score >= 50) {
    return 'pass';
  }
  return 'fail';
}

assert.equal(gradeResult(49), 'fail'); // just below the border
assert.equal(gradeResult(50), 'pass'); // exactly on the border
assert.equal(gradeResult(51), 'pass'); // just above the border
assert.equal(gradeResult(0), 'fail'); // lowest score allowed
assert.equal(gradeResult(100), 'pass'); // highest score allowed
console.log('Solution 01: all tests passed');
```

**Approach:** The rule changes at 50, so the three tests sit at 49, 50 and 51. The middle test is the one that catches `>` written instead of `>=`. The two extremes, 0 and 100, come from the constraint and cost nothing to add.

**Dry run:** The three border calls.

| Call | `score >= 50` | Returned |
|---|---|---|
| `gradeResult(49)` | false | `'fail'` |
| `gradeResult(50)` | true | `'pass'` |
| `gradeResult(51)` | true | `'pass'` |

**Time complexity:** O(1). One comparison per call.

**Space complexity:** O(1) auxiliary. No extra storage.

**Edge cases:** Exactly 50 passes. A version using `score > 50` would return `'fail'` for 50, and only the second assertion would fail, which is why the on-the-border test cannot be skipped.

**Additional test:** `gradeResult(100)` is `'pass'` (also asserted above).

### Solution 02: Boundary Values of a Range

```js
const assert = require('node:assert/strict');

function boundaryValues(low, high) {
  return [low - 1, low, low + 1, high - 1, high, high + 1];
}

assert.deepEqual(boundaryValues(1, 10), [0, 1, 2, 9, 10, 11]);
assert.deepEqual(boundaryValues(-5, 5), [-6, -5, -4, 4, 5, 6]);
assert.deepEqual(boundaryValues(0, 3), [-1, 0, 1, 2, 3, 4]); // smallest allowed gap
assert.equal(boundaryValues(100, 200).length, 6); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** Each end of the range contributes three values: the end minus one, the end, and the end plus one. An array literal can contain expressions, so the answer is one line. Returning the values in a fixed order makes the result easy to compare with `deepEqual`.

**Dry run:** `boundaryValues(1, 10)`.

| Position | Expression | Value |
|---|---|---|
| 0 | `low - 1` | 0 |
| 1 | `low` | 1 |
| 2 | `low + 1` | 2 |
| 3 | `high - 1` | 9 |
| 4 | `high` | 10 |
| 5 | `high + 1` | 11 |

**Time complexity:** O(1). A fixed six values are built.

**Space complexity:** O(1) auxiliary. The result always holds six numbers, however large `low` and `high` are.

**Edge cases:** With `high - low = 3`, the values `low + 1` and `high - 1` are still different (1 and 2 for `(0, 3)`). With a smaller gap they would repeat, which is why the constraint exists. Negative ranges work because only addition and subtraction are used.

**Additional test:** `boundaryValues(100, 200).length` is `6` (also asserted above).

### Solution 03: Typical, Boundary or Invalid

```js
const assert = require('node:assert/strict');

function classifyAge(value) {
  if (!Number.isInteger(value) || value < 0 || value > 120) {
    return 'invalid';
  }
  if (value <= 1 || value >= 119) {
    return 'boundary';
  }
  return 'typical';
}

assert.equal(classifyAge(35), 'typical');
assert.equal(classifyAge(120), 'boundary');
assert.equal(classifyAge(121), 'invalid');
assert.equal(classifyAge('30'), 'invalid');
assert.equal(classifyAge(0), 'boundary');
assert.equal(classifyAge(2), 'typical'); // additional test: just inside the boundary values
assert.equal(classifyAge(NaN), 'invalid');
assert.equal(classifyAge(null), 'invalid');
console.log('Solution 03: all tests passed');
```

**Approach:** Invalid is decided first, because the other two families only make sense for valid ages. `Number.isInteger` is `false` for text, `NaN`, `null`, `undefined` and decimals, so one test covers all of them, and the two comparisons handle the range. The boundary check then picks the two smallest and two largest valid ages.

**Dry run:** Four calls.

| Call | Whole number in 0 to 120? | `value <= 1 \|\| value >= 119` | Returned |
|---|---|---|---|
| `classifyAge(121)` | no (above 120) | not reached | `'invalid'` |
| `classifyAge(2)` | yes | false | `'typical'` |
| `classifyAge(119)` | yes | true | `'boundary'` |
| `classifyAge('30')` | no (not a number) | not reached | `'invalid'` |

**Time complexity:** O(1). A few comparisons per call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 120 are boundaries, not invalid. `-1` and `121` are the first invalid values on each side. `NaN` and `null` never throw, they are classified as invalid.

**Additional test:** `classifyAge(2)` is `'typical'` (also asserted above), the first age just inside the boundary values.

### Solution 04: Predict the Strict Asserts

```js
const assert = require('node:assert/strict');

function failingCheckNumbers(checkList) {
  const failing = [];
  for (let index = 0; index < checkList.length; index += 1) {
    try {
      checkList[index]();
    } catch (error) {
      failing.push(index + 1);
    }
  }
  return failing;
}

const checks = [
  () => assert.equal(0.1 + 0.2, 0.3),
  () => assert.equal(NaN, NaN),
  () => assert.equal(-5 % 5, 0),
  () => assert.equal([1, 2], [1, 2]),
  () => assert.deepEqual([1, 2], [1, 2]),
  () => assert.equal('5', 5),
  () => assert.deepEqual({ a: 1 }, { a: 1 }),
  () => assert.equal(10 / 0, Infinity),
  () => assert.deepEqual([1, 2], [2, 1]),
  () => assert.equal(Math.round(-0.4), 0),
];

assert.deepEqual(failingCheckNumbers(checks), [1, 3, 4, 6, 9, 10]);
assert.deepEqual(
  failingCheckNumbers([() => assert.equal(2 + 2, 4), () => assert.equal(2 + 2, 5), () => assert.equal('4', 4)]),
  [2, 3],
);
assert.deepEqual(failingCheckNumbers([]), []);
console.log('Solution 04: all tests passed');
```

**Approach:** Each check either returns or throws, so `try/catch` turns it into a yes/no answer. The loop remembers `index + 1` for each throw. The verdicts: check 1 fails (decimals are stored in binary), 2 passes (strict `equal` treats `NaN` as equal to itself), 3 fails (`-0` is a different value from `0`), 4 fails (two different arrays), 5 passes (same contents), 6 fails (text versus number), 7 passes, 8 passes (`Infinity` equals itself), 9 fails (order matters) and 10 fails (`Math.round(-0.4)` is `-0`).

**Dry run:** The three-check example `[equal(2 + 2, 4), equal(2 + 2, 5), equal('4', 4)]`.

| index | Check runs | Throws? | `failing` after |
|---|---|---|---|
| 0 | `assert.equal(4, 4)` | no | `[]` |
| 1 | `assert.equal(4, 5)` | yes | `[2]` |
| 2 | `assert.equal('4', 4)` | yes | `[2, 3]` |

**Time complexity:** O(n), where n is the number of checks. Each runs once.

**Space complexity:** O(k) auxiliary, where k is the number of failing checks (the result list).

**Edge cases:** An empty list returns `[]`. A check that returns normally is not recorded. Numbers are 1-based, so the first check is 1, not 0.

**Additional test:** `failingCheckNumbers([])` is `[]` (also asserted above).

### Solution 05: Compare Two Lists

```js
const assert = require('node:assert/strict');

function listsAreEqual(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  for (let index = 0; index < first.length; index += 1) {
    if (first[index] !== second[index]) {
      return false;
    }
  }
  return true;
}

assert.equal(listsAreEqual([1, 2, 3], [1, 2, 3]), true);
assert.equal(listsAreEqual([1, 2, 3], [1, 2]), false);
assert.equal(listsAreEqual([], []), true);
assert.equal(listsAreEqual([1, 2], [2, 1]), false);
assert.equal(listsAreEqual(['a', 'b'], ['a', 'b']), true); // additional test: text items
console.log('Solution 05: all tests passed');
```

**Approach:** Two lists can only be equal when they have the same length, so that is checked first and settles the answer for different lengths at once. Then the loop compares position by position and returns `false` at the first difference. Reaching the end of the loop proves that no position differed.

**Dry run:** `listsAreEqual([4, 7, 9], [4, 7, 8])`.

| Step | index | `first[index]` | `second[index]` | Same? | Action |
|---|---|---|---|---|---|
| 0 | | | | | lengths 3 and 3 are equal, continue |
| 1 | 0 | 4 | 4 | yes | next |
| 2 | 1 | 7 | 7 | yes | next |
| 3 | 2 | 9 | 8 | no | return `false` |

**Time complexity:** O(n), where n is the common length (O(1) when the lengths differ). Each position is compared at most once.

**Space complexity:** O(1) auxiliary. Only the index is stored.

**Edge cases:** Two empty lists are equal because the loop never runs. A list and its prefix are different because of the length check. The same items in a different order differ at the first position that moved.

**Additional test:** `listsAreEqual(['a', 'b'], ['a', 'b'])` is `true` (also asserted above).

### Solution 06: Empty Input, Clear Error

```js
const assert = require('node:assert/strict');

function meanOf(numbers) {
  if (numbers.length === 0) {
    throw new RangeError('meanOf needs at least one number');
  }
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    total += numbers[index];
  }
  return total / numbers.length;
}

assert.equal(meanOf([2, 4, 6]), 4);
assert.equal(meanOf([5]), 5);
assert.throws(() => meanOf([]), { name: 'RangeError', message: 'meanOf needs at least one number' });
assert.equal(meanOf([-3, 3]), 0); // additional test: negatives cancel out
assert.equal(meanOf([1, 2]), 1.5);
console.log('Solution 06: all tests passed');
```

**Approach:** The guard clause comes first, so nothing is divided before we know the list is not empty. Without it `0 / 0` would silently return `NaN`. After the guard, the usual accumulator pattern adds every number and divides by the length. The refusal test checks both the error `name` and the exact `message`, so a changed message is noticed.

**Dry run:** `meanOf([2, 4, 6])`.

| Step | index | `numbers[index]` | `total` after |
|---|---|---|---|
| guard | | | length is 3, not 0, continue |
| start | | | 0 |
| 1 | 0 | 2 | 2 |
| 2 | 1 | 4 | 6 |
| 3 | 2 | 6 | 12 |
| return | | | 12 / 3 = 4 |

**Time complexity:** O(n), where n is `numbers.length`. One addition per item.

**Space complexity:** O(1) auxiliary. One accumulator.

**Edge cases:** An empty list throws. A one-item list returns that item. Negative numbers work, and `[-3, 3]` returns a plain `0`, not `-0`, because `0 / 2` is `0`.

**Additional test:** `meanOf([-3, 3])` is `0` (also asserted above).

### Solution 07: Lengths Zero to Four

```js
const assert = require('node:assert/strict');

function middleItem(items) {
  if (items.length === 0) {
    return undefined;
  }
  return items[Math.floor((items.length - 1) / 2)];
}

assert.equal(middleItem([]), undefined);
assert.equal(middleItem(['a']), 'a');
assert.equal(middleItem(['a', 'b']), 'a');
assert.equal(middleItem(['a', 'b', 'c']), 'b');
assert.equal(middleItem(['a', 'b', 'c', 'd']), 'b');
assert.equal(middleItem([10, 20, 30, 40, 50]), 30); // additional test: a larger odd length
console.log('Solution 07: all tests passed');
```

**Approach:** The middle index for lengths 1, 2, 3, 4 is 0, 0, 1, 1, which is `(length - 1) / 2` rounded down. The empty case is handled by its own `if`. It would almost work without it (`Math.floor(-0.5)` is `-1`, and `items[-1]` is `undefined`), but an answer that is right by accident is fragile, so the guard states the rule on purpose. Testing all five small lengths covers both parities.

**Dry run:** Every small length.

| `items.length` | `(length - 1) / 2` | after `Math.floor` | Returned, for the first `length` items of `['a', 'b', 'c', 'd']` |
|---|---|---|---|
| 0 | guard | | `undefined` |
| 1 | 0 | 0 | `'a'` |
| 2 | 0.5 | 0 | `'a'` |
| 3 | 1 | 1 | `'b'` |
| 4 | 1.5 | 1 | `'b'` |

**Time complexity:** O(1). One index read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Length 0 returns `undefined`. Even lengths return the left middle item. A length of 1 returns the only item.

**Additional test:** `middleItem([10, 20, 30, 40, 50])` is `30` (also asserted above).

### Solution 08: Negative Halves and Negative Zero

```js
const assert = require('node:assert/strict');

function roundToTen(number) {
  const size = Math.abs(number);
  const roundedSize = Math.round(size / 10) * 10;
  if (number < 0) {
    return 0 - roundedSize;
  }
  return roundedSize;
}

assert.equal(roundToTen(14), 10);
assert.equal(roundToTen(15), 20);
assert.equal(roundToTen(-15), -20);
assert.equal(roundToTen(-14), -10);
assert.equal(roundToTen(-4), 0); // a plain 0, not -0
assert.equal(roundToTen(4), 0);
assert.equal(roundToTen(5), 10);
assert.equal(roundToTen(-5), -10); // additional test: a negative half
assert.equal(roundToTen(0), 0);
assert.equal(roundToTen(-1000), -1000);
console.log('Solution 08: all tests passed');
```

**Approach:** `Math.round` is only symmetrical for non-negative numbers, so the function rounds the **size** of the number, which is never negative, and then restores the sign. Halves of a positive size round up, which for a negative number means away from zero. For a negative input the result is `0 - roundedSize`, which gives the negative number, and for a rounded size of 0 it gives `0 - 0`, a plain `0`, where multiplying by -1 would have produced `-0`.

**Dry run:** Three inputs, with what the naive formula `Math.round(number / 10) * 10` would give.

| `number` | `size` | `Math.round(size / 10) * 10` | Returned | Naive formula |
|---|---|---|---|---|
| -15 | 15 | 20 | `0 - 20` = -20 | -10 |
| -4 | 4 | 0 | `0 - 0` = 0 | -0 |
| 5 | 5 | 10 | 10 | 10 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero stays zero. Negative halves go away from zero. A small negative number returns a plain `0`, which strict `assert.equal` accepts.

**Additional test:** `roundToTen(-5)` is `-10` (also asserted above).

### Solution 09: Duplicates at the Ends

```js
const assert = require('node:assert/strict');

function hasDuplicates(numbers) {
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] === numbers[second]) {
        return true;
      }
    }
  }
  return false;
}

const cases = [
  { name: 'empty list', numbers: [], expected: false },
  { name: 'one item', numbers: [7], expected: false },
  { name: 'all different', numbers: [1, 2, 3], expected: false },
  { name: 'two equal items', numbers: [5, 5], expected: true },
  { name: 'equal neighbours in the middle', numbers: [1, 2, 2, 3], expected: true },
  { name: 'first and last are equal', numbers: [4, 1, 2, 4], expected: true },
  { name: 'equal only at the last two positions', numbers: [1, 2, 3, 3], expected: true },
  { name: 'all items equal', numbers: [9, 9, 9], expected: true },
];

for (const testCase of cases) {
  assert.equal(hasDuplicates(testCase.numbers), testCase.expected, testCase.name);
}
assert.equal(hasDuplicates([-1, 1, -1]), true); // additional test: negative numbers
assert.equal(hasDuplicates([1, 2, 3, 4, 5, 6]), false);
console.log('Solution 09: all tests passed');
```

**Approach:** Every pair of different positions is compared once. The inner loop starts at `first + 1`, so no item is compared with itself and no pair is compared twice. The test table covers the sizes 0, 1 and 2, duplicates in the middle, at the first and last position, and all equal. A buggy inner loop starting at `first` would say `true` for `[7]`, and a loop that stops one step early would miss `equal only at the last two positions`.

**Dry run:** `hasDuplicates([4, 1, 2, 4])`.

| Step | first | second | `numbers[first]` | `numbers[second]` | Equal? |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 4 | 1 | no |
| 2 | 0 | 2 | 4 | 2 | no |
| 3 | 0 | 3 | 4 | 4 | yes, return `true` |

**Time complexity:** O(n²) in the worst case, where n is `numbers.length`, because every pair may be compared. It stops early when a duplicate exists.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item lists never enter the inner loop and return `false`. A duplicate at the very end is found because the loops run to `length - 1`.

**Additional test:** `hasDuplicates([-1, 1, -1])` is `true` (also asserted above).

### Solution 10: Standard Input Shapes

```js
const assert = require('node:assert/strict');

function makeInputShapes(size) {
  const ascending = [];
  const descending = [];
  const allEqual = [];
  for (let step = 1; step <= size; step += 1) {
    ascending.push(step);
    descending.push(size - step + 1);
    allEqual.push(7);
  }
  return { ascending, descending, allEqual };
}

assert.deepEqual(makeInputShapes(4), {
  ascending: [1, 2, 3, 4],
  descending: [4, 3, 2, 1],
  allEqual: [7, 7, 7, 7],
});
assert.deepEqual(makeInputShapes(1), { ascending: [1], descending: [1], allEqual: [7] });
assert.deepEqual(makeInputShapes(0), { ascending: [], descending: [], allEqual: [] });
assert.equal(makeInputShapes(1000).descending[0], 1000); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** One loop counts `step` from 1 to `size`. The ascending array takes `step`, the descending array takes `size - step + 1` (which counts down from `size` to 1 while `step` counts up), and the third array takes the constant 7. When `size` is 0 the loop body never runs, so the three arrays stay empty with no special case.

**Dry run:** `makeInputShapes(3)`.

| step | `ascending` after | `descending` gets | `allEqual` after |
|---|---|---|---|
| start | `[]` | | `[]` |
| 1 | `[1]` | 3 - 1 + 1 = 3 | `[7]` |
| 2 | `[1, 2]` | 3 - 2 + 1 = 2 | `[7, 7]` |
| 3 | `[1, 2, 3]` | 3 - 3 + 1 = 1 | `[7, 7, 7]` |

**Time complexity:** O(n), where n is `size`. Three pushes per trip.

**Space complexity:** O(n) for the three result arrays; O(1) auxiliary beyond the output.

**Edge cases:** Size 0 gives three empty arrays. Size 1 gives one-item arrays, where ascending and descending are the same.

**Additional test:** `makeInputShapes(1000).descending[0]` is `1000` (also asserted above).

### Solution 11: Fix the Loop Bound

```js
const assert = require('node:assert/strict');

function addUpToLimit(limit) {
  let total = 0;
  for (let number = 1; number <= limit; number += 1) {
    total += number;
  }
  return total;
}

assert.equal(addUpToLimit(0), 0);
assert.equal(addUpToLimit(1), 1);
assert.equal(addUpToLimit(2), 3);
assert.equal(addUpToLimit(3), 6);
assert.equal(addUpToLimit(10), 55); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The starter used `number < limit`, so `limit` itself was never added. By hand it returned 0, 0, 1 and 3 for limits 0, 1, 2 and 3, where the right answers are 0, 1, 3 and 6. Only limit 0 was right, and by luck, because the loop does not run in either version. Changing `<` to `<=` includes the last number. Sizes 0, 1 and 2 are the cheapest way to expose this kind of bug.

**Dry run:** `addUpToLimit(3)` with the fixed loop (`total` starts at 0).

| Step | `number` | `number <= 3`? | `total` after |
|---|---|---|---|
| 1 | 1 | yes | 1 |
| 2 | 2 | yes | 3 |
| 3 | 3 | yes | 6 |
| 4 | 4 | no, the loop ends | 6 |

**Time complexity:** O(n), where n is `limit`. One addition per number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `limit` of 0 never enters the loop and returns 0. `limit` of 1 runs the loop exactly once, which is the case that shows the bug.

**Additional test:** `addUpToLimit(10)` is `55` (also asserted above).

### Solution 12: Count the Fence Posts

```js
const assert = require('node:assert/strict');

function fencePostsNeeded(fenceLength, gap) {
  if (gap < 1) {
    throw new RangeError('gap must be at least 1');
  }
  if (fenceLength % gap !== 0) {
    throw new RangeError('fenceLength must be a multiple of gap');
  }
  return fenceLength / gap + 1;
}

assert.equal(fencePostsNeeded(12, 4), 4);
assert.equal(fencePostsNeeded(4, 4), 2);
assert.equal(fencePostsNeeded(0, 5), 1);
assert.equal(fencePostsNeeded(5, 1), 6); // additional test: a post at every metre
assert.throws(() => fencePostsNeeded(7, 3), { name: 'RangeError', message: 'fenceLength must be a multiple of gap' });
assert.throws(() => fencePostsNeeded(10, 0), { name: 'RangeError', message: 'gap must be at least 1' });
console.log('Solution 12: all tests passed');
```

**Approach:** The number of panels (gaps between posts) is `fenceLength / gap`, and there is always one more post than panels, because both ends of the fence need a post. The gap guard comes first: with a gap of 0, `10 % 0` is `NaN`, which would wrongly trigger the "multiple" message or slip past a check.

**Dry run:** Three calls.

| Call | `gap < 1`? | `fenceLength % gap` | panels | posts |
|---|---|---|---|---|
| `fencePostsNeeded(12, 4)` | no | 0 | 3 | 4 |
| `fencePostsNeeded(0, 5)` | no | 0 | 0 | 1 |
| `fencePostsNeeded(7, 3)` | no | 1, so throw | | |

**Time complexity:** O(1). Two comparisons and a division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A fence of length 0 needs one post. A gap of 1 needs `fenceLength + 1` posts. A gap of 0 is refused before any remainder is taken.

**Additional test:** `fencePostsNeeded(5, 1)` is `6` (also asserted above).

### Solution 13: Items on a Page

```js
const assert = require('node:assert/strict');

function itemsOnPage(totalItems, pageSize, pageNumber) {
  if (!Number.isInteger(pageSize) || pageSize < 1) {
    throw new RangeError('pageSize must be a whole number of at least 1');
  }
  if (!Number.isInteger(pageNumber) || pageNumber < 1) {
    throw new RangeError('pageNumber must be a whole number of at least 1');
  }
  const itemsBefore = (pageNumber - 1) * pageSize;
  const remaining = totalItems - itemsBefore;
  return Math.max(0, Math.min(pageSize, remaining));
}

const cases = [
  { name: 'no items at all', args: [0, 10, 1], expected: 0 },
  { name: 'one item', args: [1, 10, 1], expected: 1 },
  { name: 'one short of a full page', args: [9, 10, 1], expected: 9 },
  { name: 'exactly one full page', args: [10, 10, 1], expected: 10 },
  { name: 'first empty page after a full page', args: [10, 10, 2], expected: 0 },
  { name: 'one item on the second page', args: [11, 10, 2], expected: 1 },
  { name: 'first of three pages', args: [25, 10, 1], expected: 10 },
  { name: 'last full page', args: [25, 10, 2], expected: 10 },
  { name: 'partly filled last page', args: [25, 10, 3], expected: 5 },
  { name: 'first page past the end', args: [25, 10, 4], expected: 0 },
  { name: 'far past the end', args: [25, 10, 100], expected: 0 },
];
for (const testCase of cases) {
  assert.equal(itemsOnPage(...testCase.args), testCase.expected, testCase.name);
}
assert.throws(() => itemsOnPage(25, 10, 0), { name: 'RangeError', message: 'pageNumber must be a whole number of at least 1' });
assert.throws(() => itemsOnPage(25, 0, 1), { name: 'RangeError', message: 'pageSize must be a whole number of at least 1' });
assert.throws(() => itemsOnPage(25, 10, 1.5), { name: 'RangeError' }); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Pages are numbered from 1, so the items before page `p` are `(p - 1) * pageSize`. What remains of the total is the most the page can show, and a page never shows more than `pageSize`, so the answer is the smaller of the two. For a page past the end the remainder is negative, and `Math.max(0, ...)` turns it into 0. The test table walks along the borders: 9, 10 and 11 items on pages of 10, and the pages 2, 3 and 4 of 25 items.

**Dry run:** Three calls with `totalItems = 25` and `pageSize = 10`.

| `pageNumber` | `itemsBefore` | `remaining` | `Math.min(10, remaining)` | After `Math.max(0, ...)` |
|---|---|---|---|---|
| 2 | 10 | 15 | 10 | 10 |
| 3 | 20 | 5 | 5 | 5 |
| 4 | 30 | -5 | -5 | 0 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Page 0 is refused, because pages start at 1 (a page 0 would give `itemsBefore` of -10 and a wrong answer). An exact multiple leaves the next page empty. With no items every page is empty.

**Additional test:** `itemsOnPage(25, 10, 1.5)` throws a `RangeError` (also asserted above).

### Solution 14: Last N Items

```js
const assert = require('node:assert/strict');

function lastItems(items, count) {
  if (!Number.isInteger(count) || count < 0) {
    throw new RangeError('count must be a whole number of at least 0');
  }
  return items.slice(Math.max(items.length - count, 0));
}

assert.deepEqual(lastItems(['a', 'b', 'c', 'd'], 2), ['c', 'd']);
assert.deepEqual(lastItems(['a', 'b'], 5), ['a', 'b']);
assert.deepEqual(lastItems(['a', 'b'], 0), []);
assert.deepEqual(lastItems([], 3), []);
assert.throws(() => lastItems(['a'], -1), { name: 'RangeError', message: 'count must be a whole number of at least 0' });
assert.throws(() => lastItems(['a'], 1.5), { name: 'RangeError' });

const original = ['x', 'y']; // additional test: the result is a new array
assert.notEqual(lastItems(original, 2), original);
console.log('Solution 14: all tests passed');
```

**Approach:** The result starts at index `items.length - count` and runs to the end. When `count` is larger than the array that start would be negative, and `slice` would count from the end instead, so `Math.max(..., 0)` clamps it to 0. For `count` 0 the start is `items.length`, and `slice` of that gives an empty array. The shortcut `slice(-count)` fails exactly at `count` 0, where `-0` is read as 0.

**Dry run:** `items = ['a', 'b', 'c', 'd']` and the two other inputs.

| Call | `length - count` | start after `Math.max(..., 0)` | `slice(start)` |
|---|---|---|---|
| `lastItems(['a', 'b', 'c', 'd'], 2)` | 2 | 2 | `['c', 'd']` |
| `lastItems(['a', 'b'], 5)` | -3 | 0 | `['a', 'b']` |
| `lastItems(['a', 'b'], 0)` | 2 | 2 | `[]` |

**Time complexity:** O(k), where k is the number of items copied (at most `items.length`).

**Space complexity:** O(k) for the new array; O(1) auxiliary beyond it.

**Edge cases:** A count of 0 returns an empty array, not the whole array. An empty input returns an empty array. Negative and non-whole counts are refused.

**Additional test:** the result of `lastItems(original, 2)` is a different array from `original` (also asserted above), so changing one never changes the other.

### Solution 15: Count the Windows

```js
const assert = require('node:assert/strict');

function countWindows(length, windowSize) {
  if (!Number.isInteger(windowSize) || windowSize < 1) {
    throw new RangeError('windowSize must be a whole number of at least 1');
  }
  return Math.max(length - windowSize + 1, 0);
}

assert.equal(countWindows(5, 3), 3);
assert.equal(countWindows(3, 3), 1);
assert.equal(countWindows(2, 3), 0);
assert.equal(countWindows(0, 1), 0);
assert.equal(countWindows(1, 1), 1);
assert.equal(countWindows(10, 1), 10); // additional test: windows of size 1
assert.throws(() => countWindows(5, 0), { name: 'RangeError', message: 'windowSize must be a whole number of at least 1' });
console.log('Solution 15: all tests passed');
```

**Approach:** The first window starts at index 0 and the last at index `length - windowSize`, so there are `length - windowSize + 1` starting positions. That count is the fence-post pattern again: positions between 0 and the last start, both included. When the window is longer than the list the expression is zero or negative, and `Math.max(..., 0)` turns every such case into 0.

**Dry run:** Three calls.

| Call | `length - windowSize + 1` | after `Math.max(..., 0)` |
|---|---|---|
| `countWindows(5, 3)` | 3 | 3 |
| `countWindows(3, 3)` | 1 | 1 |
| `countWindows(2, 3)` | 0 | 0 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A window exactly as long as the list fits once. An empty list fits no window. A window of size 1 fits once per item.

**Additional test:** `countWindows(10, 1)` is `10` (also asserted above).

### Solution 16: Reject the Strange Values

```js
const assert = require('node:assert/strict');

function isValidQuantity(value) {
  return Number.isInteger(value) && value >= 1 && value <= 99;
}

const cases = [
  { name: 'lowest valid quantity', value: 1, expected: true },
  { name: 'highest valid quantity', value: 99, expected: true },
  { name: 'typical quantity', value: 42, expected: true },
  { name: 'zero', value: 0, expected: false },
  { name: 'one above the range', value: 100, expected: false },
  { name: 'negative number', value: -3, expected: false },
  { name: 'decimal', value: 5.5, expected: false },
  { name: 'number written as text', value: '5', expected: false },
  { name: 'not a number', value: NaN, expected: false },
  { name: 'infinity', value: Infinity, expected: false },
  { name: 'null', value: null, expected: false },
  { name: 'undefined', value: undefined, expected: false },
  { name: 'boolean', value: true, expected: false },
  { name: 'array holding a valid number', value: [5], expected: false },
];

for (const testCase of cases) {
  assert.equal(isValidQuantity(testCase.value), testCase.expected, testCase.name);
}
assert.equal(isValidQuantity(5.0), true); // additional test: 5.0 is the whole number 5
assert.equal(isValidQuantity(-0), false);
console.log('Solution 16: all tests passed');
```

**Approach:** `Number.isInteger` already refuses text, `NaN`, `Infinity`, `null`, `undefined`, booleans, arrays and decimals, because none of them is a whole number of the number type. After it, two comparisons check the range. `&&` stops at the first `false`, so a comparison like `'5' >= 1` is never reached for the odd values. The table covers both ends of the range, one value past each end, a typical value, and one case per kind of strange value.

**Dry run:** Five values.

| `value` | `Number.isInteger` | `>= 1` | `<= 99` | Result |
|---|---|---|---|---|
| `99` | true | true | true | `true` |
| `100` | true | true | false | `false` |
| `'5'` | false | not reached | not reached | `false` |
| `5.5` | false | not reached | not reached | `false` |
| `NaN` | false | not reached | not reached | `false` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** 5.0 is the whole number 5, so it is valid. `-0` is a whole number but below 1, so it is invalid. The function never throws, whatever it is given.

**Additional test:** `isValidQuantity(5.0)` is `true` (also asserted above).

### Solution 17: Compare Decimals Safely

```js
const assert = require('node:assert/strict');

function approxEqual(a, b, tolerance) {
  if (!(tolerance >= 0)) {
    throw new RangeError('tolerance must be 0 or more');
  }
  return Math.abs(a - b) <= tolerance;
}

assert.equal(approxEqual(0.1 + 0.2, 0.3, 0.000001), true);
assert.equal(approxEqual(1, 1.1, 0.05), false);
assert.equal(approxEqual(10, 10.5, 0.5), true); // exactly on the tolerance
assert.equal(approxEqual(NaN, NaN, 1), false);
assert.equal(approxEqual(0.1 + 0.2, 0.3, 0), false); // additional test: tolerance 0 is strict
assert.throws(() => approxEqual(1, 1, -1), { name: 'RangeError', message: 'tolerance must be 0 or more' });
assert.throws(() => approxEqual(1, 1, NaN), { name: 'RangeError' });
console.log('Solution 17: all tests passed');
```

**Approach:** The distance between two numbers is `Math.abs(a - b)`, and they count as equal when it does not exceed the tolerance. The guard is written `!(tolerance >= 0)` instead of `tolerance < 0` so that a `NaN` tolerance is also refused, because every comparison with `NaN` is `false`. When `a` or `b` is `NaN`, the distance is `NaN` and the comparison is `false`, so no extra code is needed.

**Dry run:** Three calls.

| Call | `a - b` | `Math.abs(...)` | `<= tolerance` |
|---|---|---|---|
| `approxEqual(0.1 + 0.2, 0.3, 0.000001)` | about 5.55e-17 | about 5.55e-17 | true |
| `approxEqual(1, 1.1, 0.05)` | about -0.1 | about 0.1 | false |
| `approxEqual(10, 10.5, 0.5)` | -0.5 | 0.5 | true |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A difference exactly equal to the tolerance counts as equal. A tolerance of 0 behaves like strict equality, so `0.1 + 0.2` and `0.3` differ. A negative or `NaN` tolerance is refused.

**Additional test:** `approxEqual(0.1 + 0.2, 0.3, 0)` is `false` (also asserted above).

### Solution 18: Name the Failing Cases

```js
const assert = require('node:assert/strict');

function failingCaseNames(fn, cases) {
  const failing = [];
  for (const testCase of cases) {
    if (fn(...testCase.args) !== testCase.expected) {
      failing.push(testCase.name);
    }
  }
  return failing;
}

const leapCases = [
  { name: 'ordinary leap year', args: [2024], expected: true },
  { name: 'century, not leap', args: [1900], expected: false },
  { name: 'century, leap', args: [2000], expected: true },
  { name: 'ordinary year', args: [2023], expected: false },
];

assert.deepEqual(failingCaseNames((year) => year % 4 === 0, leapCases), ['century, not leap']);
assert.deepEqual(failingCaseNames((year) => year % 4 === 0 && year % 100 !== 0, leapCases), ['century, leap']);
assert.deepEqual(failingCaseNames((year) => year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0), leapCases), []);
assert.deepEqual(failingCaseNames((year) => true, []), []); // additional test: no cases
console.log('Solution 18: all tests passed');
```

**Approach:** Run every case, compare the actual result with `expected`, and remember the name of each mismatch. The names are collected in order, so the report says *which* cases failed. The test uses three versions of the leap-year rule: one with no century rule (fails 1900), one that forgets the 400 rule (fails 2000), and a correct one (fails nothing).

**Dry run:** `fn = (year) => year % 4 === 0` on `leapCases`.

| Case | `fn(...args)` | `expected` | Differ? | `failing` after |
|---|---|---|---|---|
| ordinary leap year | true | true | no | `[]` |
| century, not leap | true | false | yes | `['century, not leap']` |
| century, leap | true | true | no | `['century, not leap']` |
| ordinary year | false | false | no | `['century, not leap']` |

**Time complexity:** O(c), where c is the number of cases (assuming each call takes constant time).

**Space complexity:** O(f) for the list of failing names, where f is the number of failures.

**Edge cases:** An empty table returns `[]`, which means "nothing failed" and also "nothing was tested", a weakness a later problem fixes. The order of names follows the order of the cases.

**Additional test:** `failingCaseNames((year) => true, [])` is `[]` (also asserted above).

### Solution 19: Which Bug Does This Test Catch

```js
const assert = require('node:assert/strict');

function signZeroPositive(n) {
  return n < 0 ? -1 : 1;
}
function signZeroNegative(n) {
  return n > 0 ? 1 : -1;
}
function signCorrect(n) {
  if (n < 0) {
    return -1;
  }
  return n > 0 ? 1 : 0;
}
function signIgnoresNegatives(n) {
  return n === 0 ? 0 : 1;
}
const signVersions = [signZeroPositive, signZeroNegative, signCorrect, signIgnoresNegatives];

function bugsCaught(versions, testCase) {
  const caught = [];
  for (let index = 0; index < versions.length; index += 1) {
    if (versions[index](...testCase.args) !== testCase.expected) {
      caught.push(index);
    }
  }
  return caught;
}

assert.deepEqual(bugsCaught(signVersions, { args: [0], expected: 0 }), [0, 1]);
assert.deepEqual(bugsCaught(signVersions, { args: [-5], expected: -1 }), [3]);
assert.deepEqual(bugsCaught(signVersions, { args: [7], expected: 1 }), []);
assert.deepEqual(bugsCaught([signCorrect], { args: [-5], expected: -1 }), []); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** The loop uses an index so it can record the position of each failing version. A version is "caught" when its result differs from the expected value. The answers show why one test is never enough: the input 0 exposes two bugs, -5 exposes a different one, and the typical input 7 exposes none.

**Dry run:** `bugsCaught(signVersions, { args: [0], expected: 0 })`.

| index | Version | Result for 0 | Expected | Caught? | `caught` after |
|---|---|---|---|---|---|
| 0 | `signZeroPositive` | 1 | 0 | yes | `[0]` |
| 1 | `signZeroNegative` | -1 | 0 | yes | `[0, 1]` |
| 2 | `signCorrect` | 0 | 0 | no | `[0, 1]` |
| 3 | `signIgnoresNegatives` | 0 | 0 | no | `[0, 1]` |

**Time complexity:** O(v), where v is the number of versions.

**Space complexity:** O(c) for the list of caught positions, where c is the number caught.

**Edge cases:** A correct version is never reported. A case that every version answers correctly, such as 7, gives an empty list. That is the sign of a weak test.

**Additional test:** `bugsCaught([signCorrect], { args: [-5], expected: -1 })` is `[]` (also asserted above).

### Solution 20: Write the Cases That Catch the Bugs

```js
const assert = require('node:assert/strict');

function clampCorrect(value, low, high) {
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}
function clampNoLow(value, low, high) {
  if (value > high) {
    return high;
  }
  return value;
}
function clampNoHigh(value, low, high) {
  if (value < low) {
    return low;
  }
  return value;
}
function clampLowOffByOne(value, low, high) {
  if (value <= low + 1) {
    return low;
  }
  return value > high ? high : value;
}
function clampHighOffByOne(value, low, high) {
  if (value >= high - 1) {
    return high;
  }
  return value < low ? low : value;
}

function catchesBug(version, cases) {
  for (const testCase of cases) {
    if (version(...testCase.args) !== testCase.expected) {
      return true;
    }
  }
  return false;
}

function clampCases() {
  return [
    { name: 'just below the low end', args: [9, 10, 20], expected: 10 },
    { name: 'on the low end', args: [10, 10, 20], expected: 10 },
    { name: 'just above the low end', args: [11, 10, 20], expected: 11 },
    { name: 'typical value inside', args: [15, 10, 20], expected: 15 },
    { name: 'just below the high end', args: [19, 10, 20], expected: 19 },
    { name: 'on the high end', args: [20, 10, 20], expected: 20 },
    { name: 'just above the high end', args: [21, 10, 20], expected: 20 },
  ];
}

const cases = clampCases();
for (const testCase of cases) {
  assert.equal(clampCorrect(...testCase.args), testCase.expected, testCase.name);
}
assert.equal(catchesBug(clampNoLow, cases), true);
assert.equal(catchesBug(clampNoHigh, cases), true);
assert.equal(catchesBug(clampLowOffByOne, cases), true);
assert.equal(catchesBug(clampHighOffByOne, cases), true);
assert.equal(cases.length >= 6, true); // additional test: at least six cases
console.log('Solution 20: all tests passed');
```

**Approach:** Apply the three-point rule to both ends of the range 10 to 20: 9, 10, 11 and 19, 20, 21, plus one typical value. Each bug is caught by a specific value: 9 exposes the forgotten low limit, 21 the forgotten high limit, 11 the low off-by-one, and 19 the high off-by-one. The values 10, 20 and 15 catch none of the four, but they protect against other mistakes, such as returning the wrong limit on the border.

**Dry run:** Which version each case catches.

| Case | Args | Expected | Versions that return something else |
|---|---|---|---|
| just below the low end | 9 | 10 | `clampNoLow` (returns 9) |
| on the low end | 10 | 10 | none |
| just above the low end | 11 | 11 | `clampLowOffByOne` (returns 10) |
| typical value inside | 15 | 15 | none |
| just below the high end | 19 | 19 | `clampHighOffByOne` (returns 20) |
| on the high end | 20 | 20 | none |
| just above the high end | 21 | 20 | `clampNoHigh` (returns 21) |

**Time complexity:** O(c) per version, where c is the number of cases.

**Space complexity:** O(c) for the case list.

**Edge cases:** Testing only the values *on* the borders (10 and 20) would catch none of the four bugs. Different bugs hide at different points of the three-point rule, which is why all six border points are used.

**Additional test:** `cases.length >= 6` is `true` (also asserted above).

### Solution 21: Edge Values From a Range

```js
const assert = require('node:assert/strict');

function edgeValuesFor(min, max) {
  const candidates = [min - 1, min, min + 1, max - 1, max, max + 1];
  const unique = [];
  for (const value of candidates) {
    if (!unique.includes(value)) {
      unique.push(value);
    }
  }
  return unique.sort((first, second) => first - second);
}

assert.deepEqual(edgeValuesFor(1, 10), [0, 1, 2, 9, 10, 11]);
assert.deepEqual(edgeValuesFor(5, 5), [4, 5, 6]);
assert.deepEqual(edgeValuesFor(1, 3), [0, 1, 2, 3, 4]);
assert.deepEqual(edgeValuesFor(1, 2), [0, 1, 2, 3]);
assert.deepEqual(edgeValuesFor(0, 100), [-1, 0, 1, 99, 100, 101]); // additional test: needs the comparator
assert.deepEqual(edgeValuesFor(-5, 5), [-6, -5, -4, 4, 5, 6]);
console.log('Solution 21: all tests passed');
```

**Approach:** Build the six candidates, then keep each value only the first time it appears (`includes` asks whether it is already in the result). Finally sort with the comparator `first - second`, which orders numbers by value. Without a comparator `sort` compares as text, so `100` would sort before `99`, and negative numbers would also come out in a surprising order.

**Dry run:** `edgeValuesFor(1, 3)`, candidates `[0, 1, 2, 2, 3, 4]`.

| Step | `value` | Already in `unique`? | `unique` after |
|---|---|---|---|
| 1 | 0 | no | `[0]` |
| 2 | 1 | no | `[0, 1]` |
| 3 | 2 | no | `[0, 1, 2]` |
| 4 | 2 | yes, skipped | `[0, 1, 2]` |
| 5 | 3 | no | `[0, 1, 2, 3]` |
| 6 | 4 | no | `[0, 1, 2, 3, 4]` |

**Time complexity:** O(1). The list always has six candidates, so each `includes` and the sort work on at most six values.

**Space complexity:** O(1) auxiliary. Two lists of at most six numbers.

**Edge cases:** `min === max` leaves three values. `max = min + 1` leaves four. Without the comparator, `edgeValuesFor(0, 100)` would put `100` and `101` before `99`.

**Additional test:** `edgeValuesFor(0, 100)` is `[-1, 0, 1, 99, 100, 101]` (also asserted above).

### Solution 22: Can the Total Overflow

```js
const assert = require('node:assert/strict');

function isTotalSafe(maxCount, maxValue) {
  return maxCount * maxValue <= Number.MAX_SAFE_INTEGER;
}

function largestSafeCount(maxValue) {
  return Math.floor(Number.MAX_SAFE_INTEGER / maxValue);
}

assert.equal(isTotalSafe(100000, 1000000000), true);
assert.equal(isTotalSafe(1000000000, 1000000000), false);
assert.equal(largestSafeCount(1000000000), 9007199);
assert.equal(isTotalSafe(9007199, 1000000000), true); // the largest safe count
assert.equal(isTotalSafe(9007200, 1000000000), false); // one more is too many
assert.equal(isTotalSafe(0, 1000000000), true);
assert.equal(largestSafeCount(1), Number.MAX_SAFE_INTEGER); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** The biggest total the input can reach is the largest count times the largest value. If that is not above `Number.MAX_SAFE_INTEGER`, every smaller total is exact too. The two functions answer the same question in two directions: `isTotalSafe` checks one pair, and `largestSafeCount` finds the border between safe and unsafe counts. The tests check both sides of that border, 9007199 and 9007200. A product beyond the limit may be rounded, but it is still above the limit, so the comparison stays correct.

**Dry run:** Three calls with `maxValue = 1000000000`.

| Call | Worst-case total | `<= 9007199254740991`? | Result |
|---|---|---|---|
| `isTotalSafe(100000, 1000000000)` | 100000000000000 | yes | `true` |
| `isTotalSafe(9007199, 1000000000)` | 9007199000000000 | yes | `true` |
| `isTotalSafe(9007200, 1000000000)` | 9007200000000000 | no | `false` |

**Time complexity:** O(1). A multiplication or a division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A count of 0 is always safe. With `maxValue` 1 the largest safe count is the safe limit itself. Constraints that look small can overflow when multiplied, which is why the corner (everything at its maximum) is the case to check.

**Additional test:** `largestSafeCount(1)` is `Number.MAX_SAFE_INTEGER` (also asserted above).

### Solution 23: Discount Decision Table

```js
const assert = require('node:assert/strict');

function quantityDiscount(quantity, isMember) {
  if (!Number.isInteger(quantity) || quantity < 1 || quantity > 1000) {
    throw new RangeError('quantity must be a whole number from 1 to 1000');
  }
  if (typeof isMember !== 'boolean') {
    throw new TypeError('isMember must be true or false');
  }
  let percent = 0;
  if (quantity >= 50) {
    percent = 10;
  } else if (quantity >= 10) {
    percent = 5;
  }
  if (isMember) {
    percent += 3;
  }
  return Math.min(percent, 12);
}

// The decision table, worked out by hand from the rules: one column per quantity.
const quantities = [1, 9, 10, 49, 50, 1000];
const expectedForNonMembers = [0, 0, 5, 5, 10, 10];
const expectedForMembers = [3, 3, 8, 8, 12, 12];
for (let index = 0; index < quantities.length; index += 1) {
  assert.equal(quantityDiscount(quantities[index], false), expectedForNonMembers[index], `non-member, ${quantities[index]} items`);
  assert.equal(quantityDiscount(quantities[index], true), expectedForMembers[index], `member, ${quantities[index]} items`);
}

assert.throws(() => quantityDiscount(0, true), { name: 'RangeError', message: 'quantity must be a whole number from 1 to 1000' });
assert.throws(() => quantityDiscount(1001, false), { name: 'RangeError' });
assert.throws(() => quantityDiscount(5.5, true), { name: 'RangeError' });
assert.throws(() => quantityDiscount('5', false), { name: 'RangeError' });
assert.throws(() => quantityDiscount(5, 'yes'), { name: 'TypeError', message: 'isMember must be true or false' });
assert.throws(() => quantityDiscount(0, 'yes'), { name: 'RangeError' }); // additional test: the quantity is checked first
console.log('Solution 23: all tests passed');
```

**Approach:** The tier gives the base percent, the membership adds 3, and `Math.min(..., 12)` applies the cap. The expected values in the test come from the **decision table** written by hand from the rules, not from the function: one row of six numbers per kind of customer, one column per quantity (the lowest, both sides of each tier border, and the highest). The loop walks the table. The cap only shows in the member cells for 50 and 1000, where 13 must become 12. The guards run in the stated order, and the last assertion proves that a bad quantity wins over a bad `isMember`.

**Dry run:** Three calls.

| Call | Base percent | After the member bonus | After the cap |
|---|---|---|---|
| `quantityDiscount(49, true)` | 5 (49 >= 10, not >= 50) | 8 | 8 |
| `quantityDiscount(50, true)` | 10 | 13 | 12 |
| `quantityDiscount(9, false)` | 0 | 0 | 0 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The quantity borders are 9/10 and 49/50. A member at the top tier would reach 13 without the cap. The quantity 1000 is allowed and 1001 is refused, and so is 0. Text such as `'5'` is not a whole number of the number type, so it gets the quantity message.

**Additional test:** `quantityDiscount(0, 'yes')` throws the `RangeError` for the quantity (also asserted above), because the quantity is checked before `isMember`.

### Solution 24: Honest Factorial Limit

```js
const assert = require('node:assert/strict');

function safeFactorial(n) {
  if (!Number.isInteger(n) || n < 0) {
    throw new RangeError('n must be a whole number of at least 0');
  }
  let product = 1;
  for (let factor = 2; factor <= n; factor += 1) {
    product *= factor;
    if (product > Number.MAX_SAFE_INTEGER) {
      throw new RangeError(`factorial of ${n} is too large to be exact`);
    }
  }
  return product;
}

assert.equal(safeFactorial(0), 1);
assert.equal(safeFactorial(1), 1);
assert.equal(safeFactorial(5), 120);
assert.equal(safeFactorial(18), 6402373705728000); // the largest exact factorial
assert.throws(() => safeFactorial(19), { name: 'RangeError', message: 'factorial of 19 is too large to be exact' });
assert.throws(() => safeFactorial(25), { name: 'RangeError', message: 'factorial of 25 is too large to be exact' });
assert.throws(() => safeFactorial(-1), { name: 'RangeError', message: 'n must be a whole number of at least 0' });
assert.throws(() => safeFactorial(2.5), { name: 'RangeError' }); // additional test
assert.throws(() => safeFactorial('5'), { name: 'RangeError' });
console.log('Solution 24: all tests passed');
```

**Approach:** The loop multiplies 2 by 3 by 4 and so on, and checks after every step. The factorials grow, so the first time one passes `Number.MAX_SAFE_INTEGER` the function stops. Every product before that point is exact, because the product of two whole numbers whose true result is still safe is computed exactly. For `n` of 0 or 1 the loop never runs and the answer is 1, which is the empty product. The border sits between 18 and 19, so the tests check 18 (works) and 19 (refused).

**Dry run:** `safeFactorial(19)`, the last three steps (`product` starts at 1 and has been multiplied by 2, 3, ..., 16).

| factor | `product` after multiplying | `> 9007199254740991`? | Action |
|---|---|---|---|
| 17 | 355687428096000 | no | continue |
| 18 | 6402373705728000 | no | continue |
| 19 | 121645100408832000 | yes | throw `RangeError` |

**Time complexity:** O(n) in general, where n is the input, but it never runs more than 19 trips, because larger inputs throw by then. In that sense it is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `safeFactorial(0)` is 1. A negative, decimal or text input is refused with the first message. Large inputs such as 25 are refused as soon as the product passes the limit, not after a long loop.

**Additional test:** `safeFactorial(2.5)` throws a `RangeError` (also asserted above).

### Solution 25: Index Guard

```js
const assert = require('node:assert/strict');

function itemAt(items, index) {
  if (!Number.isInteger(index)) {
    throw new TypeError('index must be a whole number');
  }
  if (items.length === 0) {
    throw new RangeError('items is empty');
  }
  if (index < 0 || index >= items.length) {
    throw new RangeError(`index ${index} is outside 0..${items.length - 1}`);
  }
  return items[index];
}

const letters = ['a', 'b', 'c'];
assert.equal(itemAt(letters, 0), 'a');
assert.equal(itemAt(letters, 2), 'c'); // the last legal index
assert.throws(() => itemAt(letters, 3), { name: 'RangeError', message: 'index 3 is outside 0..2' });
assert.throws(() => itemAt(letters, -1), { name: 'RangeError', message: 'index -1 is outside 0..2' });
assert.throws(() => itemAt([], 0), { name: 'RangeError', message: 'items is empty' });
assert.throws(() => itemAt(letters, 1.5), { name: 'TypeError', message: 'index must be a whole number' });
assert.throws(() => itemAt(letters, '1'), { name: 'TypeError' });
assert.equal(itemAt(['only'], 0), 'only'); // additional test: a one-item array
console.log('Solution 25: all tests passed');
```

**Approach:** The guards are ordered from the most basic question to the most specific: is the index a whole number at all, is there any item to read, and is the index inside `0` to `length - 1`. With the empty check before the range check, an empty array gets a sensible message instead of "outside 0..-1". The tests sit on both ends of the legal range: 0 and `length - 1` work, `-1` and `length` are refused.

**Dry run:** Four calls on `letters = ['a', 'b', 'c']`.

| Call | Whole number? | Empty? | In `0..2`? | Result |
|---|---|---|---|---|
| `itemAt(letters, 2)` | yes | no | yes | `'c'` |
| `itemAt(letters, 3)` | yes | no | no (3 >= 3) | throws `index 3 is outside 0..2` |
| `itemAt(letters, '1')` | no | not reached | not reached | throws `TypeError` |
| `itemAt([], 0)` | yes | yes | not reached | throws `items is empty` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Index 0 of a one-item array is legal, and the same index in an empty array is not. A decimal or text index is the wrong kind of value, so it gets a `TypeError`, not a `RangeError`.

**Additional test:** `itemAt(['only'], 0)` is `'only'` (also asserted above).

### Solution 26: Shorten Long Text

```js
const assert = require('node:assert/strict');

function truncateText(text, maxLength) {
  if (typeof text !== 'string') {
    throw new TypeError('text must be text');
  }
  if (!Number.isInteger(maxLength) || maxLength < 3) {
    throw new RangeError('maxLength must be a whole number of at least 3');
  }
  if (text.length <= maxLength) {
    return text;
  }
  return text.slice(0, maxLength - 3) + '...';
}

assert.equal(truncateText('hello world', 8), 'hello...');
assert.equal(truncateText('hello', 5), 'hello'); // exactly fits
assert.equal(truncateText('hello!', 5), 'he...'); // one character too long
assert.equal(truncateText('abcd', 3), '...'); // smallest legal maxLength
assert.equal(truncateText('abc', 3), 'abc');
assert.equal(truncateText('', 3), ''); // additional test: empty text
assert.equal(truncateText('x'.repeat(100), 10).length, 10);
assert.throws(() => truncateText(42, 5), { name: 'TypeError', message: 'text must be text' });
assert.throws(() => truncateText('abc', 2), { name: 'RangeError', message: 'maxLength must be a whole number of at least 3' });
assert.throws(() => truncateText('abc', 3.5), { name: 'RangeError' });
console.log('Solution 26: all tests passed');
```

**Approach:** The check `text.length <= maxLength` uses `<=`, because a text that **exactly** fits must be left alone, and that is the border to test. When the text is too long, the dots take 3 of the `maxLength` places, so `slice(0, maxLength - 3)` keeps what remains, and the result is always exactly `maxLength` characters long. The smallest legal `maxLength` is 3, which leaves room for nothing but the dots, and the guard refuses anything smaller because `slice` with a negative end would count from the back and give nonsense.

**Dry run:** Four calls.

| Call | `text.length` | Fits? | `slice(0, maxLength - 3)` | Result |
|---|---|---|---|---|
| `truncateText('hello world', 8)` | 11 | no | `'hello'` | `'hello...'` |
| `truncateText('hello!', 5)` | 6 | no | `'he'` | `'he...'` |
| `truncateText('hello', 5)` | 5 | yes | not reached | `'hello'` |
| `truncateText('abcd', 3)` | 4 | no | `''` | `'...'` |

**Time complexity:** O(n), where n is the number of characters kept (the slice copies them).

**Space complexity:** O(n) for the result string.

**Edge cases:** Empty text fits in any legal length. A text of exactly `maxLength` characters is returned as it is, and one more character triggers the cut. A very long text is cut to exactly `maxLength` characters.

**Additional test:** `truncateText('', 3)` is `''` (also asserted above).

### Solution 27: Does It Change My Array

```js
const assert = require('node:assert/strict');

function sortedScoresInPlace(scores) {
  return scores.sort((first, second) => first - second);
}

function sortedScoresOnCopy(scores) {
  return scores.slice().sort((first, second) => first - second);
}

function appendZero(list) {
  list.push(0);
  return list.length;
}

function changesInput(fn, input) {
  const before = JSON.stringify(input);
  fn(input);
  return JSON.stringify(input) !== before;
}

assert.equal(changesInput(sortedScoresInPlace, [3, 1, 2]), true);
assert.equal(changesInput(sortedScoresOnCopy, [3, 1, 2]), false);
assert.equal(changesInput(sortedScoresInPlace, [1, 2, 3]), false); // already sorted: the bug hides
assert.equal(changesInput(appendZero, []), true); // additional test: a change on an empty array
console.log('Solution 27: all tests passed');
```

**Approach:** The snapshot must be taken **before** the call, as text, because text cannot change later. `JSON.stringify` turns the array into text such as `'[3,1,2]'`. After the call the same conversion is compared with the snapshot. A change shows up as different text. The third assertion documents a weakness: an in-place sort on an already sorted array changes nothing, so a test with sorted data would say "no problem". Good tests for this bug use *unsorted* input.

**Dry run:** `changesInput(sortedScoresInPlace, [3, 1, 2])`.

| Step | `input` | Text |
|---|---|---|
| 1 | `[3, 1, 2]` | `before` is `'[3,1,2]'` |
| 2 | `fn(input)` sorts the array itself | `input` is now `[1, 2, 3]` |
| 3 | `JSON.stringify(input)` | `'[1,2,3]'` |
| 4 | `'[1,2,3]' !== '[3,1,2]'` | returns `true` |

**Time complexity:** O(n) plus the cost of `fn`, where n is `input.length`. Two conversions to text.

**Space complexity:** O(n) auxiliary for the snapshot text.

**Edge cases:** An already sorted array hides an in-place sort. An empty array is a fair test only for functions that add items. `JSON.stringify` suits arrays of numbers and text; it would turn `NaN` into `null`.

**Additional test:** `changesInput(appendZero, [])` is `true` (also asserted above).

### Solution 28: Separate Calculating From Printing

```js
const assert = require('node:assert/strict');

// Run fn and return the lines it passed to console.log, instead of printing them.
function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => lines.push(args.join(' '));
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}

function formatCents(cents) {
  return (cents / 100).toFixed(2);
}

function receiptLines(items) {
  const lines = [];
  let total = 0;
  for (const item of items) {
    lines.push(`${item.name}: ${formatCents(item.cents)}`);
    total += item.cents;
  }
  lines.push(`Total: ${formatCents(total)}`);
  return lines;
}

function printReceipt(items) {
  for (const line of receiptLines(items)) {
    console.log(line);
  }
}

assert.deepEqual(receiptLines([]), ['Total: 0.00']);
assert.deepEqual(receiptLines([{ name: 'Tea', cents: 250 }]), ['Tea: 2.50', 'Total: 2.50']);
const twoItems = [{ name: 'Tea', cents: 250 }, { name: 'Cake', cents: 395 }];
assert.deepEqual(receiptLines(twoItems), ['Tea: 2.50', 'Cake: 3.95', 'Total: 6.45']);
assert.deepEqual(captureLogs(() => printReceipt(twoItems)), ['Tea: 2.50', 'Cake: 3.95', 'Total: 6.45']);
assert.deepEqual(receiptLines([{ name: 'Gum', cents: 5 }]), ['Gum: 0.05', 'Total: 0.05']); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** All the thinking (which lines, which total) lives in `receiptLines`, which returns plain data that `assert.deepEqual` can check. `printReceipt` only loops and prints, so there is almost nothing in it to get wrong, and one test with `captureLogs` (a testing helper that catches what was printed) is enough. This split, calculate first and print last, is how you make output code testable.

**Dry run:** `receiptLines(twoItems)`.

| Step | `item` | Line pushed | `total` after |
|---|---|---|---|
| start | | | 0 |
| 1 | Tea, 250 | `'Tea: 2.50'` | 250 |
| 2 | Cake, 395 | `'Cake: 3.95'` | 645 |
| end | | `'Total: 6.45'` | 645 |

**Time complexity:** O(n), where n is `items.length`.

**Space complexity:** O(n) for the returned lines.

**Edge cases:** An empty receipt is just `['Total: 0.00']`. A price under one dollar such as 5 cents is formatted `0.05`. Whole cents keep the total exact, so no decimal comparison is needed.

**Additional test:** `receiptLines([{ name: 'Gum', cents: 5 }])` is `['Gum: 0.05', 'Total: 0.05']` (also asserted above).

### Solution 29: Same Items in Any Order

```js
const assert = require('node:assert/strict');

function sameItemsAnyOrder(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const firstSorted = first.slice().sort((a, b) => a - b);
  const secondSorted = second.slice().sort((a, b) => a - b);
  for (let index = 0; index < firstSorted.length; index += 1) {
    if (firstSorted[index] !== secondSorted[index]) {
      return false;
    }
  }
  return true;
}

assert.equal(sameItemsAnyOrder([1, 2, 3], [3, 2, 1]), true);
assert.equal(sameItemsAnyOrder([1, 1, 2], [1, 2, 2]), false);
assert.equal(sameItemsAnyOrder([], []), true);
assert.equal(sameItemsAnyOrder([1], [1, 1]), false);

const original = [3, 1, 2]; // additional test: the inputs are not changed
sameItemsAnyOrder(original, [1, 2, 3]);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 29: all tests passed');
```

**Approach:** After sorting, two arrays with the same items in the same counts are identical, so order stops mattering. A different length settles the answer at once. `slice()` makes a copy first, because `sort` rearranges the array it is called on, and the comparator `(a, b) => a - b` sorts by number value rather than as text. Comparing sorted copies also catches different counts: `[1, 1, 2]` and `[1, 2, 2]` sort to themselves and differ at index 1.

**Dry run:** `sameItemsAnyOrder([1, 1, 2], [1, 2, 2])`.

| Step | `index` | `firstSorted[index]` | `secondSorted[index]` | Same? |
|---|---|---|---|---|
| start | | `[1, 1, 2]` | `[1, 2, 2]` | lengths 3 and 3, continue |
| 1 | 0 | 1 | 1 | yes |
| 2 | 1 | 1 | 2 | no, return `false` |

**Time complexity:** O(n log n), where n is the array length, for the two sorts. The final comparison is O(n).

**Space complexity:** O(n) auxiliary for the two sorted copies.

**Edge cases:** Two empty arrays are the same. Different lengths are decided before any sorting. The caller's arrays keep their original order.

**Additional test:** after `sameItemsAnyOrder(original, [1, 2, 3])` the array `original` is still `[3, 1, 2]` (also asserted above).

### Solution 30: Best and Worst Case Inputs

```js
const assert = require('node:assert/strict');

function searchWithCount(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index += 1) {
    comparisons += 1;
    if (items[index] === target) {
      return { index, comparisons };
    }
  }
  return { index: -1, comparisons };
}

const sample = [4, 8, 15, 16, 23];
assert.deepEqual(searchWithCount(sample, 4), { index: 0, comparisons: 1 }); // best case
assert.deepEqual(searchWithCount(sample, 23), { index: 4, comparisons: 5 }); // worst case, found
assert.deepEqual(searchWithCount(sample, 99), { index: -1, comparisons: 5 }); // worst case, not found
assert.deepEqual(searchWithCount([], 7), { index: -1, comparisons: 0 });
assert.deepEqual(searchWithCount(sample, 15), { index: 2, comparisons: 3 });
assert.deepEqual(searchWithCount([5, 5, 5], 5), { index: 0, comparisons: 1 }); // additional test: first match wins
console.log('Solution 30: all tests passed');
```

**Approach:** The counter goes up **before** each test, so the comparison that finds the target is counted too. The search stops at the first match, so the best case is one comparison and the worst cases, a last item or a missing item, cost one comparison per item. Counting steps is deterministic, which makes it a good tool for tests: the same input always gives the same count.

**Dry run:** `searchWithCount([4, 8, 15, 16, 23], 15)`.

| Step | `index` | `comparisons` after increment | `items[index] === 15`? | Action |
|---|---|---|---|---|
| 1 | 0 | 1 | no (4) | next |
| 2 | 1 | 2 | no (8) | next |
| 3 | 2 | 3 | yes (15) | return `{ index: 2, comparisons: 3 }` |

**Time complexity:** O(n), where n is `items.length`: best case O(1), worst case n comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list makes zero comparisons. With duplicates the first match wins, so `[5, 5, 5]` costs one comparison. A missing target costs as many comparisons as there are items.

**Additional test:** `searchWithCount([5, 5, 5], 5)` is `{ index: 0, comparisons: 1 }` (also asserted above).

### Solution 31: Run Every Case and Report All

```js
const assert = require('node:assert/strict');

function runCaseTable(fn, cases) {
  if (cases.length === 0) {
    throw new RangeError('runCaseTable needs at least one case');
  }
  const report = { passed: 0, failed: 0, failures: [] };
  for (const testCase of cases) {
    let actual;
    try {
      actual = fn(...testCase.args);
    } catch (error) {
      report.failed += 1;
      report.failures.push({ name: testCase.name, kind: 'crash', errorName: error.name });
      continue;
    }
    try {
      assert.deepEqual(actual, testCase.expected);
      report.passed += 1;
    } catch (error) {
      report.failed += 1;
      report.failures.push({ name: testCase.name, kind: 'wrong', expected: testCase.expected, actual });
    }
  }
  return report;
}

const doubleCases = [
  { name: 'double 2', args: [2], expected: 4 },
  { name: 'wrong on purpose', args: [3], expected: 7 },
];
assert.deepEqual(runCaseTable((n) => n * 2, doubleCases), {
  passed: 1,
  failed: 1,
  failures: [{ name: 'wrong on purpose', kind: 'wrong', expected: 7, actual: 6 }],
});
assert.deepEqual(runCaseTable((text) => text.toUpperCase(), [{ name: 'no argument', args: [], expected: '' }]), {
  passed: 0,
  failed: 1,
  failures: [{ name: 'no argument', kind: 'crash', errorName: 'TypeError' }],
});
assert.throws(() => runCaseTable((n) => n, []), { name: 'RangeError', message: 'runCaseTable needs at least one case' });
assert.deepEqual(runCaseTable((list) => list.slice(), [{ name: 'copies arrays', args: [[1, 2]], expected: [1, 2] }]), {
  passed: 1,
  failed: 0,
  failures: [],
}); // additional test: array results are compared by contents
console.log('Solution 31: all tests passed');
```

**Approach:** Calling the function and judging its answer are two separate steps that fail differently, so each has its own `try/catch`. A throw during the call is a `crash` and the loop moves on with `continue`. A mismatch in `assert.deepEqual` is a `wrong` answer. Declaring `actual` before the first `try` keeps it visible to the second. The guard at the top refuses an empty table, so a run with no cases can never look like a pass.

**Dry run:** `runCaseTable((n) => n * 2, doubleCases)`.

| Step | Case | `actual` | `deepEqual` with expected | `passed` | `failed` |
|---|---|---|---|---|---|
| guard | | | 2 cases, continue | 0 | 0 |
| 1 | double 2 | 4 | 4 vs 4, passes | 1 | 0 |
| 2 | wrong on purpose | 6 | 6 vs 7, throws | 1 | 1 |

**Time complexity:** O(c) calls of `fn` and comparisons, where c is the number of cases (plus the cost of each call and comparison).

**Space complexity:** O(f) for the failure records, where f is the number of failures.

**Edge cases:** An empty table throws. A crash in one case does not stop the later cases. Arrays and objects compare by contents.

**Additional test:** `runCaseTable((list) => list.slice(), ...)` passes a case whose result is an array equal by contents (also asserted above).

### Solution 32: Cases That Expect Errors

```js
const assert = require('node:assert/strict');

function isSame(actual, expected) {
  try {
    assert.deepEqual(actual, expected);
    return true;
  } catch (error) {
    return false;
  }
}

function runCases(fn, cases) {
  if (cases.length === 0) {
    throw new RangeError('runCases needs at least one case');
  }
  const report = { passed: 0, failed: 0, failures: [] };
  for (const testCase of cases) {
    let actual;
    let thrown = null;
    try {
      actual = fn(...testCase.args);
    } catch (error) {
      thrown = error;
    }

    let failure = null;
    if (testCase.throws !== undefined) {
      if (thrown === null) {
        failure = { name: testCase.name, kind: 'no-error', expectedError: testCase.throws, actual };
      } else if (thrown.name !== testCase.throws) {
        failure = { name: testCase.name, kind: 'wrong-error', expectedError: testCase.throws, errorName: thrown.name };
      }
    } else if (thrown !== null) {
      failure = { name: testCase.name, kind: 'crash', errorName: thrown.name };
    } else if (!isSame(actual, testCase.expected)) {
      failure = { name: testCase.name, kind: 'wrong', expected: testCase.expected, actual };
    }

    if (failure === null) {
      report.passed += 1;
    } else {
      report.failed += 1;
      report.failures.push(failure);
    }
  }
  return report;
}

function refuseNegative(n) {
  if (n < 0) {
    throw new RangeError('negative');
  }
  return n;
}

const mixedCases = [
  { name: 'ok', args: [4], expected: 4 },
  { name: 'refuses -1', args: [-1], throws: 'RangeError' },
  { name: 'wrong kind', args: [-1], throws: 'TypeError' },
  { name: 'should refuse 4', args: [4], throws: 'RangeError' },
];
assert.deepEqual(runCases(refuseNegative, mixedCases), {
  passed: 2,
  failed: 2,
  failures: [
    { name: 'wrong kind', kind: 'wrong-error', expectedError: 'TypeError', errorName: 'RangeError' },
    { name: 'should refuse 4', kind: 'no-error', expectedError: 'RangeError', actual: 4 },
  ],
});
assert.deepEqual(runCases(refuseNegative, [{ name: 'unexpected refusal', args: [-2], expected: -2 }]).failures, [
  { name: 'unexpected refusal', kind: 'crash', errorName: 'RangeError' },
]);
assert.deepEqual(runCases(refuseNegative, [{ name: 'wrong value', args: [3], expected: 4 }]).failures, [
  { name: 'wrong value', kind: 'wrong', expected: 4, actual: 3 },
]);
assert.throws(() => runCases(refuseNegative, []), { name: 'RangeError', message: 'runCases needs at least one case' });
console.log('Solution 32: all tests passed');
```

**Approach:** The call is made once, and its outcome is stored as either `actual` or `thrown`. Then the case decides what the outcome means. An error case passes only if something was thrown *and* its `name` matches. A value case passes only if nothing was thrown and the answer matches. Each failing path builds one record, and the final `if` counts it. Keeping "what happened" and "what it means" apart avoids a tangle of nested `try/catch` blocks.

**Dry run:** `runCases(refuseNegative, mixedCases)`.

| Case | Outcome | Kind of case | Verdict |
|---|---|---|---|
| ok | returned 4 | value | same as 4, pass |
| refuses -1 | threw `RangeError` | error | name matches, pass |
| wrong kind | threw `RangeError` | error | expected `TypeError`, `wrong-error` |
| should refuse 4 | returned 4 | error | nothing thrown, `no-error` |

**Time complexity:** O(c) calls and comparisons, where c is the number of cases.

**Space complexity:** O(f) for the failure records, where f is the number of failures.

**Edge cases:** A value case that throws is a `crash`. An error case that returns normally is `no-error`, and its `actual` field shows what came back. An empty table throws.

**Additional test:** a value case whose function throws gives the record `{ name: 'unexpected refusal', kind: 'crash', errorName: 'RangeError' }` (also asserted above).

### Solution 33: Readable Failure Report

```js
const assert = require('node:assert/strict');

function showValue(value) {
  if (typeof value === 'number' || value === undefined) {
    return String(value);
  }
  return JSON.stringify(value);
}

function formatReport(report) {
  if (report.passed + report.failed === 0) {
    return 'No tests were run';
  }
  if (report.failed === 0) {
    const word = report.passed === 1 ? 'test' : 'tests';
    return `All ${report.passed} ${word} passed`;
  }
  const lines = [`${report.passed} passed, ${report.failed} failed`];
  for (const failure of report.failures) {
    if (failure.kind === 'wrong') {
      lines.push(`  - ${failure.name}: expected ${showValue(failure.expected)} but got ${showValue(failure.actual)}`);
    } else if (failure.kind === 'crash') {
      lines.push(`  - ${failure.name}: threw ${failure.errorName}`);
    } else if (failure.kind === 'no-error') {
      lines.push(`  - ${failure.name}: expected ${failure.expectedError} but nothing was thrown`);
    } else {
      lines.push(`  - ${failure.name}: expected ${failure.expectedError} but got ${failure.errorName}`);
    }
  }
  return lines.join('\n');
}

assert.equal(formatReport({ passed: 1, failed: 0, failures: [] }), 'All 1 test passed');
assert.equal(formatReport({ passed: 0, failed: 0, failures: [] }), 'No tests were run');
assert.equal(
  formatReport({ passed: 2, failed: 1, failures: [{ name: 'half of 7', kind: 'wrong', expected: 3.5, actual: 3 }] }),
  '2 passed, 1 failed\n  - half of 7: expected 3.5 but got 3',
);
assert.equal(formatReport({ passed: 3, failed: 0, failures: [] }), 'All 3 tests passed'); // additional test: plural
const allKinds = [
  { name: 'a', kind: 'wrong', expected: 'x', actual: undefined },
  { name: 'b', kind: 'crash', errorName: 'TypeError' },
  { name: 'c', kind: 'no-error', expectedError: 'RangeError', actual: 4 },
  { name: 'd', kind: 'wrong-error', expectedError: 'RangeError', errorName: 'TypeError' },
];
assert.equal(
  formatReport({ passed: 0, failed: 4, failures: allKinds }),
  [
    '0 passed, 4 failed',
    '  - a: expected "x" but got undefined',
    '  - b: threw TypeError',
    '  - c: expected RangeError but nothing was thrown',
    '  - d: expected RangeError but got TypeError',
  ].join('\n'),
);
console.log('Solution 33: all tests passed');
```

**Approach:** The two special reports come first, so the general case can assume there is at least one failure. The singular or plural word is chosen with a conditional expression. The summary line starts the array of lines, each failure adds one line chosen by its `kind`, and `join('\n')` glues the lines together with no trailing newline. `showValue` puts text in quotes, so `"x"` can be told apart from the number `x`.

**Dry run:** `formatReport({ passed: 2, failed: 1, failures: [half-of-7 record] })`.

| Step | Check or action | Result |
|---|---|---|
| 1 | `passed + failed === 0`? | no (3) |
| 2 | `failed === 0`? | no (1) |
| 3 | `lines` starts with the summary | `['2 passed, 1 failed']` |
| 4 | failure kind is `'wrong'` | push `'  - half of 7: expected 3.5 but got 3'` |
| 5 | join with newlines | `'2 passed, 1 failed\n  - half of 7: expected 3.5 but got 3'` |

**Time complexity:** O(f), where f is the number of failures (plus the size of the printed values).

**Space complexity:** O(f) for the lines.

**Edge cases:** Zero tests and zero failures are different reports. One passing test says `test`, not `tests`. A `wrong` failure whose actual value is `undefined` is shown as the word `undefined`.

**Additional test:** `formatReport({ passed: 3, failed: 0, failures: [] })` is `'All 3 tests passed'` (also asserted above).

### Solution 34: Calendar Date With Clear Errors

```js
const assert = require('node:assert/strict');

function isDigit(character) {
  return character >= '0' && character <= '9';
}

function isLeapYear(year) {
  return year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0);
}

function daysInMonth(month, year) {
  if (month === 2) {
    return isLeapYear(year) ? 29 : 28;
  }
  if (month === 4 || month === 6 || month === 9 || month === 11) {
    return 30;
  }
  return 31;
}

function parseCalendarDate(text) {
  if (typeof text !== 'string') {
    throw new TypeError(`date must be text, but got ${typeof text}`);
  }
  let shapeIsRight = text.length === 10 && text[2] === '/' && text[5] === '/';
  if (shapeIsRight) {
    for (const position of [0, 1, 3, 4, 6, 7, 8, 9]) {
      if (!isDigit(text[position])) {
        shapeIsRight = false;
      }
    }
  }
  if (!shapeIsRight) {
    throw new Error(`date must look like DD/MM/YYYY, but got "${text}"`);
  }
  const day = Number(text.slice(0, 2));
  const month = Number(text.slice(3, 5));
  const year = Number(text.slice(6, 10));
  if (month < 1 || month > 12) {
    throw new RangeError(`month must be 1 to 12, but got ${month}`);
  }
  if (year < 1) {
    throw new RangeError(`year must be 1 to 9999, but got ${year}`);
  }
  const lastDay = daysInMonth(month, year);
  if (day < 1 || day > lastDay) {
    throw new RangeError(`day must be 1 to ${lastDay} for ${text.slice(3, 5)}/${text.slice(6, 10)}, but got ${day}`);
  }
  return { day, month, year };
}

const validCases = [
  { name: 'leap day in an ordinary leap year', text: '29/02/2024', expected: { day: 29, month: 2, year: 2024 } },
  { name: 'leap day in a year divisible by 400', text: '29/02/2000', expected: { day: 29, month: 2, year: 2000 } },
  { name: 'last day of February in a century', text: '28/02/1900', expected: { day: 28, month: 2, year: 1900 } },
  { name: 'last day of April', text: '30/04/2024', expected: { day: 30, month: 4, year: 2024 } },
  { name: 'last day of the year', text: '31/12/2024', expected: { day: 31, month: 12, year: 2024 } },
  { name: 'first day of the first year', text: '01/01/0001', expected: { day: 1, month: 1, year: 1 } },
];
for (const testCase of validCases) {
  assert.deepEqual(parseCalendarDate(testCase.text), testCase.expected, testCase.name);
}

const errorCases = [
  { name: 'number instead of text', text: 20240215, errorName: 'TypeError', message: 'date must be text, but got number' },
  { name: 'one digit day and month', text: '1/2/2024', errorName: 'Error', message: 'date must look like DD/MM/YYYY, but got "1/2/2024"' },
  { name: 'wrong separator', text: '15-02-2024', errorName: 'Error', message: 'date must look like DD/MM/YYYY, but got "15-02-2024"' },
  { name: 'letters', text: 'aa/bb/cccc', errorName: 'Error', message: 'date must look like DD/MM/YYYY, but got "aa/bb/cccc"' },
  { name: 'empty text', text: '', errorName: 'Error', message: 'date must look like DD/MM/YYYY, but got ""' },
  { name: 'month 13', text: '15/13/2024', errorName: 'RangeError', message: 'month must be 1 to 12, but got 13' },
  { name: 'month 0', text: '15/00/2024', errorName: 'RangeError', message: 'month must be 1 to 12, but got 0' },
  { name: 'year 0', text: '01/01/0000', errorName: 'RangeError', message: 'year must be 1 to 9999, but got 0' },
  { name: 'no leap day in an ordinary year', text: '29/02/2023', errorName: 'RangeError', message: 'day must be 1 to 28 for 02/2023, but got 29' },
  { name: 'no leap day in 1900', text: '29/02/1900', errorName: 'RangeError', message: 'day must be 1 to 28 for 02/1900, but got 29' },
  { name: 'no leap day in 2100', text: '29/02/2100', errorName: 'RangeError', message: 'day must be 1 to 28 for 02/2100, but got 29' },
  { name: 'only 29 days in a leap February', text: '30/02/2024', errorName: 'RangeError', message: 'day must be 1 to 29 for 02/2024, but got 30' },
  { name: 'April has 30 days', text: '31/04/2024', errorName: 'RangeError', message: 'day must be 1 to 30 for 04/2024, but got 31' },
  { name: 'day 0', text: '00/01/2024', errorName: 'RangeError', message: 'day must be 1 to 31 for 01/2024, but got 0' },
  { name: 'month is checked before the day', text: '99/13/2024', errorName: 'RangeError', message: 'month must be 1 to 12, but got 13' },
];
for (const testCase of errorCases) {
  assert.throws(() => parseCalendarDate(testCase.text), { name: testCase.errorName, message: testCase.message }, testCase.name);
}
assert.deepEqual(parseCalendarDate('15/08/1999'), { day: 15, month: 8, year: 1999 }); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** The checks go from the most general question to the most specific. Is it text? Does it have the right shape? Are the month and year real? And only then, with the month and year known, how many days does that month have? Each failure has its own error kind and a message that quotes the real input. The calendar rules are the borders: the last day of February depends on the leap-year rule (with its century exceptions), and 30 or 31 depends on the month. The table tests each border from both sides: 28 and 29 February in leap and non-leap years, the century years 1900 and 2000, and 30 and 31 April.

**Dry run:** `parseCalendarDate('29/02/2023')`.

| Step | Check | Result |
|---|---|---|
| 1 | `typeof text !== 'string'` | no |
| 2 | length 10, `/` at positions 2 and 5, all other characters digits | shape is right |
| 3 | parts | `day` 29, `month` 2, `year` 2023 |
| 4 | month in 1 to 12, year at least 1 | yes |
| 5 | `daysInMonth(2, 2023)`: 2023 % 4 is 3, not a leap year | `lastDay` is 28 |
| 6 | `29 > 28` | throws `day must be 1 to 28 for 02/2023, but got 29` |

**Time complexity:** O(1). The text has at most ten characters to inspect.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 1900 and 2100 are centuries that are not leap years, 2000 is a century that is. A month number outside 1 to 12 is reported before any day problem. The messages use the original text for the month and year, so `02/2023` keeps its leading zero.

**Additional test:** `parseCalendarDate('15/08/1999')` is `{ day: 15, month: 8, year: 1999 }` (also asserted above).

### Solution 35: Order Must Not Matter

```js
const assert = require('node:assert/strict');

function totalOf(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function totalSkippingLast(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length - 1; index += 1) {
    total += numbers[index];
  }
  return total;
}

function largestOfFirstTwo(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  if (numbers.length === 1) {
    return numbers[0];
  }
  return Math.max(numbers[0], numbers[1]);
}

function largestOf(numbers) {
  if (numbers.length === 0) {
    return null;
  }
  let largest = numbers[0];
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

function orderSensitiveInputs(fn, inputs) {
  const sensitive = [];
  for (const input of inputs) {
    const reversedCopy = input.slice().reverse();
    if (fn(input) !== fn(reversedCopy)) {
      sensitive.push(input);
    }
  }
  return sensitive;
}

const lists = [[1, 2, 3], [5], [], [2, 9, 4, 1], [3, 3, 3]];
assert.deepEqual(orderSensitiveInputs(totalOf, lists), []);
assert.deepEqual(orderSensitiveInputs(largestOf, lists), []);
assert.deepEqual(orderSensitiveInputs(totalSkippingLast, lists), [[1, 2, 3], [2, 9, 4, 1]]);
assert.deepEqual(orderSensitiveInputs(largestOfFirstTwo, lists), [[1, 2, 3], [2, 9, 4, 1]]);
assert.deepEqual(lists[0], [1, 2, 3]); // the inputs are not changed
assert.deepEqual(orderSensitiveInputs(totalSkippingLast, [[5], [], [3, 3, 3]]), []); // additional test: weak inputs hide the bug
console.log('Solution 35: all tests passed');
```

**Approach:** The property is "reordering the input does not change the answer". It needs no expected values: the function is compared with itself on two arrangements of the same data. A bug that treats positions differently, such as skipping the last item or looking only at the first two, gives a different answer when the reversal moves a different item into that position. `slice()` makes the copy that `reverse()` can safely change. The last assertion shows the limit of the method: lists with one item, no item, or all items equal are their own reverse, so they cannot expose an order bug, and a test set made only of them would pass a broken function.

**Dry run:** `orderSensitiveInputs(totalSkippingLast, [[1, 2, 3], [5]])`.

| Step | `input` | `reversedCopy` | `fn(input)` | `fn(reversedCopy)` | Differ? |
|---|---|---|---|---|---|
| 1 | `[1, 2, 3]` | `[3, 2, 1]` | 1 + 2 = 3 | 3 + 2 = 5 | yes, add `[1, 2, 3]` |
| 2 | `[5]` | `[5]` | 0 | 0 | no |

**Time complexity:** O(k * n), where k is the number of inputs and n the longest list, because each list is copied and reversed once and `fn` is called twice.

**Space complexity:** O(n) auxiliary for one reversed copy at a time, plus the result list.

**Edge cases:** An empty list and a one-item list are never order-sensitive. A list of equal items is the same reversed. Choose lists with different items in different positions, such as `[2, 9, 4, 1]`, to make the property check effective.

**Additional test:** `orderSensitiveInputs(totalSkippingLast, [[5], [], [3, 3, 3]])` is `[]` (also asserted above).

### Solution 36: Exhaustive Check of a Digit Counter

```js
const assert = require('node:assert/strict');

function digitCountSlow(n) {
  let count = 0;
  let remaining = n;
  while (remaining > 0) {
    count += 1;
    remaining = Math.floor(remaining / 10);
  }
  return count;
}

function digitCountFast(n) {
  return Math.floor(Math.log(n) / Math.LN10) + 1;
}

function digitCountFixed(n) {
  return Math.floor(Math.log10(n)) + 1;
}

function disagreeingInputs(fast, trusted, low, high) {
  const different = [];
  for (let input = low; input <= high; input += 1) {
    if (fast(input) !== trusted(input)) {
      different.push(input);
    }
  }
  return different;
}

assert.deepEqual(disagreeingInputs(digitCountFast, digitCountSlow, 1, 100000), [1000]);
assert.deepEqual(disagreeingInputs(digitCountFast, digitCountSlow, 1, 999), []);
assert.deepEqual(disagreeingInputs(digitCountFast, digitCountSlow, 5, 3), []);
assert.deepEqual(disagreeingInputs(digitCountFixed, digitCountSlow, 1, 100000), []); // additional test: the fix agrees
console.log('Solution 36: all tests passed');
```

**Approach:** The slow function follows the definition directly: count how many times you can divide by 10. The comparison loop visits every input, so a single bad input among 100000 cannot hide. Here the logarithm of 1000 is slightly less than 3 in binary floating point, so `Math.floor` drops to 2. Spot checks at 999 or 1001 pass, and only an exhaustive run (or a tester who knows to look at exact powers of ten) finds it. `Math.log10` is computed to give exact answers at powers of ten, and the same comparison then reports nothing.

**Dry run:** Three inputs around the failure.

| `input` | `Math.log(input) / Math.LN10` | `digitCountFast` | `digitCountSlow` | Differ? |
|---|---|---|---|---|
| 999 | 2.9995654882259823 | 3 | 3 | no |
| 1000 | 2.9999999999999996 | 3 (`floor` gives 2) | 4 | yes, add 1000 |
| 1001 | 3.0004340774793183 | 4 | 4 | no |

**Time complexity:** O(r * d), where r is the number of inputs in the range and d is the number of digits, because the slow function divides once per digit.

**Space complexity:** O(k) for the list of disagreeing inputs, where k is how many there are.

**Edge cases:** An empty range (`low > high`) returns `[]` because the loop never runs. The inputs must be at least 1, since `Math.log(0)` is `-Infinity` and the slow function returns 0 for 0. The comparison uses `!==`, which suits whole-number answers.

**Additional test:** `disagreeingInputs(digitCountFixed, digitCountSlow, 1, 100000)` is `[]` (also asserted above).

### Solution 37: Round Trip Property

```js
const assert = require('node:assert/strict');

function toBinaryText(number) {
  let text = '';
  let remaining = number;
  while (remaining > 0) {
    text = String(remaining % 2) + text;
    remaining = Math.floor(remaining / 2);
  }
  return text;
}

function fromBinaryText(text) {
  return Number.parseInt(text, 2);
}

function toBinaryTextFixed(number) {
  if (number === 0) {
    return '0';
  }
  return toBinaryText(number);
}

function roundTripFailures(encode, decode, values) {
  const failures = [];
  for (const value of values) {
    if (decode(encode(value)) !== value) {
      failures.push(value);
    }
  }
  return failures;
}

assert.deepEqual(roundTripFailures(toBinaryText, fromBinaryText, [0, 1, 2, 5, 255]), [0]);
assert.deepEqual(roundTripFailures(toBinaryTextFixed, fromBinaryText, [0, 1, 2, 5, 255]), []);
assert.deepEqual(roundTripFailures(toBinaryText, fromBinaryText, []), []);

const allValues = [];
for (let number = 0; number <= 1000; number += 1) {
  allValues.push(number);
  assert.equal(toBinaryTextFixed(number), number.toString(2)); // additional test: agrees with the built-in
}
assert.deepEqual(roundTripFailures(toBinaryTextFixed, fromBinaryText, allValues), []);
console.log('Solution 37: all tests passed');
```

**Approach:** The property is "decoding what you encoded gives back the start". No table of expected binary texts is needed. The loop collects every value that breaks it. The failure is `0`: the digit loop makes no digits for 0, so the text is empty, and `parseInt('', 2)` is `NaN`. Returning `'0'` for 0 before the loop fixes it. As a second opinion, the solution also checks the fixed function against the built-in `number.toString(2)` for every value from 0 to 1000.

**Dry run:** `roundTripFailures(toBinaryText, fromBinaryText, [0, 1, 2])`.

| `value` | `encode(value)` | `decode(...)` | Equals `value`? | `failures` after |
|---|---|---|---|---|
| 0 | `''` | `NaN` | no | `[0]` |
| 1 | `'1'` | 1 | yes | `[0]` |
| 2 | `'10'` | 2 | yes | `[0]` |

**Time complexity:** O(v) round trips, where v is `values.length` (each trip costs a few steps per binary digit).

**Space complexity:** O(f) for the list of failures.

**Edge cases:** 0 is the one input with no digits, which is a typical zero edge case. An empty list of values gives `[]`. A property check cannot tell if both functions are wrong in a matching way, which is why the built-in comparison is added.

**Additional test:** `toBinaryTextFixed(number)` equals `number.toString(2)` for every value from 0 to 1000 (asserted in the loop above).

### Solution 38: Rotate Right Fast and Slow

```js
const assert = require('node:assert/strict');

function rotateRightSlow(items, steps) {
  if (items.length === 0) {
    return [];
  }
  const copy = items.slice();
  for (let done = 0; done < Math.abs(steps); done += 1) {
    if (steps > 0) {
      copy.unshift(copy.pop());
    } else {
      copy.push(copy.shift());
    }
  }
  return copy;
}

function rotateRight(items, steps) {
  if (items.length === 0) {
    return [];
  }
  const shift = ((steps % items.length) + items.length) % items.length;
  const splitPoint = items.length - shift;
  return items.slice(splitPoint).concat(items.slice(0, splitPoint));
}

assert.deepEqual(rotateRight([1, 2, 3, 4], 1), [4, 1, 2, 3]);
assert.deepEqual(rotateRight([1, 2, 3, 4], -1), [2, 3, 4, 1]);
assert.deepEqual(rotateRight([1, 2, 3, 4], 6), [3, 4, 1, 2]);
assert.deepEqual(rotateRight([], 3), []);

let comparisons = 0;
for (let length = 0; length <= 6; length += 1) {
  const items = [];
  for (let value = 0; value < length; value += 1) {
    items.push(value);
  }
  for (let steps = -15; steps <= 15; steps += 1) {
    assert.deepEqual(rotateRight(items, steps), rotateRightSlow(items, steps), `length ${length}, steps ${steps}`);
    comparisons += 1;
  }
}
assert.equal(comparisons, 7 * 31); // additional test: the comparison really ran
console.log('Solution 38: all tests passed');
```

**Approach:** Rotating by `steps` is the same as rotating by `steps` modulo the length, because a full turn changes nothing. The positive remainder `((steps % length) + length) % length` also turns negative steps into the equivalent right rotation (left by 1 is right by `length - 1`). Then the last `shift` items move to the front: the slice from `length - shift` to the end, followed by the slice from 0 up to that point. The slow function, which moves one item at a time, is the trusted version, and the double loop compares both on 7 lengths and 31 step values. The empty array needs its own `if`, since `steps % 0` would be `NaN` (and the slow version would put `undefined` into an empty array without its own guard).

**Dry run:** `rotateRight([1, 2, 3, 4], steps)` for three values of `steps`.

| `steps` | `steps % 4` | `shift` | `splitPoint` (`4 - shift`) | `slice(splitPoint)` + `slice(0, splitPoint)` |
|---|---|---|---|---|
| 1 | 1 | 1 | 3 | `[4]` + `[1, 2, 3]` = `[4, 1, 2, 3]` |
| -1 | -1 | 3 | 1 | `[2, 3, 4]` + `[1]` = `[2, 3, 4, 1]` |
| 6 | 2 | 2 | 2 | `[3, 4]` + `[1, 2]` = `[3, 4, 1, 2]` |

**Time complexity:** O(n) for the fast version, where n is `items.length`, independent of `steps`. The slow version is O(n * steps) because every step moves items.

**Space complexity:** O(n) for the new array.

**Edge cases:** An empty array returns `[]`. `steps` equal to the length, or 0, returns a copy of the items. The inputs are never changed, because `slice` and `concat` build new arrays.

**Additional test:** the number of comparisons made is `7 * 31` (also asserted above), which proves the check ran.

### Solution 39: Repeatable Random Numbers

```js
const assert = require('node:assert/strict');

function makeSeededRandom(seed) {
  if (!Number.isInteger(seed) || seed < 0 || seed > 4294967295) {
    throw new RangeError('seed must be a whole number from 0 to 4294967295');
  }
  let state = seed;
  return function nextNumber() {
    state = (state * 1664525 + 1013904223) % 4294967296;
    return state / 4294967296;
  };
}

assert.equal(makeSeededRandom(1)() * 4294967296, 1015568748);

const firstRun = makeSeededRandom(42);
const secondRun = makeSeededRandom(42);
for (let call = 0; call < 5; call += 1) {
  assert.equal(firstRun(), secondRun());
}

const seedOne = makeSeededRandom(1);
seedOne();
assert.equal(seedOne() * 4294967296, 1586005467); // additional test: the second state for seed 1
assert.notEqual(makeSeededRandom(1)(), makeSeededRandom(2)());

const many = makeSeededRandom(7);
for (let call = 0; call < 1000; call += 1) {
  const value = many();
  assert.ok(value >= 0 && value < 1, 'value must be from 0 up to but not including 1');
}
assert.throws(() => makeSeededRandom(-1), { name: 'RangeError', message: 'seed must be a whole number from 0 to 4294967295' });
assert.throws(() => makeSeededRandom(4294967296), { name: 'RangeError' });
assert.throws(() => makeSeededRandom(1.5), { name: 'RangeError' });
console.log('Solution 39: all tests passed');
```

**Approach:** The outer function runs once and creates `state`. The inner function `nextNumber` is returned and keeps access to `state`, so every call continues from the previous state (a closure). The update is a fixed formula, so the sequence depends only on the seed: the same seed always gives the same numbers, which is what makes a failing random test repeatable. The state never exceeds `4294967296` and the product stays under `Number.MAX_SAFE_INTEGER`, so all arithmetic is exact. Multiplying a result by `4294967296` recovers the integer state exactly, because dividing by a power of two loses nothing.

**Dry run:** `makeSeededRandom(1)` called twice.

| Call | `state` before | Calculation | `state` after |
|---|---|---|---|
| 1 | 1 | 1 * 1664525 + 1013904223 = 1015568748, then `% 4294967296` | 1015568748 |
| 2 | 1015568748 | 1015568748 * 1664525 + 1013904223, then `% 4294967296` | 1586005467 |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary. One number of state.

**Edge cases:** Seed 0 is allowed (its first state is 1013904223). Seeds that are negative, too large, decimal or not numbers are refused. Two generators made with the same seed are independent: each has its own `state`.

**Additional test:** the second state for seed 1 is `1586005467` (also asserted above).

### Solution 40: Which Test Fails Which Version

```js
const assert = require('node:assert/strict');

function leapNoCenturyRule(year) {
  return year % 4 === 0;
}
function leapNo400Rule(year) {
  return year % 4 === 0 && year % 100 !== 0;
}
function leapWrong200Rule(year) {
  return year % 100 === 0 ? year % 200 === 0 : year % 4 === 0;
}
function leapCorrect(year) {
  return year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0);
}
const leapVersions = [leapNoCenturyRule, leapNo400Rule, leapWrong200Rule, leapCorrect];

function failureMatrix(versions, cases) {
  const matrix = [];
  for (const testCase of cases) {
    const row = [];
    for (const version of versions) {
      row.push(version(...testCase.args) !== testCase.expected);
    }
    matrix.push(row);
  }
  return matrix;
}

function silentVersions(matrix, versionCount) {
  const silent = [];
  for (let column = 0; column < versionCount; column += 1) {
    let everFails = false;
    for (const row of matrix) {
      if (row[column]) {
        everFails = true;
      }
    }
    if (!everFails) {
      silent.push(column);
    }
  }
  return silent;
}

const cases = [
  { name: 'ordinary leap year', args: [2024], expected: true },
  { name: 'ordinary year', args: [2023], expected: false },
  { name: 'century, not leap', args: [1900], expected: false },
  { name: 'century divisible by 400', args: [2000], expected: true },
  { name: 'century divisible by 200 only', args: [2200], expected: false },
];

const matrix = failureMatrix(leapVersions, cases);
assert.deepEqual(matrix, [
  [false, false, false, false],
  [false, false, false, false],
  [true, false, false, false],
  [false, true, false, false],
  [true, false, true, false],
]);
assert.deepEqual(silentVersions(matrix, 4), [3]);
assert.deepEqual(silentVersions(failureMatrix(leapVersions, cases.slice(0, 2)), 4), [0, 1, 2, 3]); // additional test
assert.deepEqual(failureMatrix(leapVersions, []), []);
assert.deepEqual(silentVersions([], 4), [0, 1, 2, 3]);
console.log('Solution 40: all tests passed');
```

**Approach:** The outer loop makes one row per case and the inner loop one cell per version, so the table reads "case, then version". Each cell is simply "this version's answer differs from the expected answer". A column with no `true` belongs to a version that no case exposes. Here the final version is silent because it is correct. With only the two ordinary years even the three buggy versions are silent, which shows how weak such a table is.

**Dry run:** The row for 2200 (expected `false`).

| Version | Result for 2200 | Differs from `false`? | Cell |
|---|---|---|---|
| `leapNoCenturyRule` | true (2200 % 4 is 0) | yes | `true` |
| `leapNo400Rule` | false | no | `false` |
| `leapWrong200Rule` | true (2200 % 200 is 0) | yes | `true` |
| `leapCorrect` | false (2200 % 400 is 200) | no | `false` |

**Time complexity:** O(c * v) for `failureMatrix`, where c is the number of cases and v the number of versions. `silentVersions` is O(v * c).

**Space complexity:** O(c * v) for the matrix.

**Edge cases:** No cases give an empty matrix, and then every version is silent. The case 2200 is the only one that exposes the wrong 200 rule, so it earns its place even though 1900 and 2000 are already in the table.

**Additional test:** with only the two ordinary years, all four versions are silent, `[0, 1, 2, 3]` (also asserted above).

### Solution 41: Random Search With a Seed

```js
const assert = require('node:assert/strict');

function makeGenerator(seed) {
  let state = seed;
  return function nextNumber() {
    state = (state * 1664525 + 1013904223) % 4294967296;
    return state / 4294967296;
  };
}

function gcdOf(a, b) {
  let x = a;
  let y = b;
  while (y !== 0) {
    const remainder = x % y;
    x = y;
    y = remainder;
  }
  return x;
}

function lcmTrusted(a, b) {
  let multiple = Math.max(a, b);
  while (multiple % a !== 0 || multiple % b !== 0) {
    multiple += 1;
  }
  return multiple;
}

function lcmBuggy(a, b) {
  if (a % b === 0) {
    return a * b;
  }
  return (a * b) / gcdOf(a, b);
}

function lcmFixed(a, b) {
  return (a / gcdOf(a, b)) * b;
}

function randomSearch(fast, trusted, nextNumber, tries) {
  for (let attempt = 1; attempt <= tries; attempt += 1) {
    const a = 1 + Math.floor(nextNumber() * 60);
    const b = 1 + Math.floor(nextNumber() * 60);
    if (fast(a, b) !== trusted(a, b)) {
      return { attempt, a, b, fast: fast(a, b), trusted: trusted(a, b) };
    }
  }
  return null;
}

assert.deepEqual(randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 200), { attempt: 26, a: 20, b: 2, fast: 40, trusted: 20 });
assert.deepEqual(randomSearch(lcmBuggy, lcmTrusted, makeGenerator(42), 200), { attempt: 8, a: 36, b: 6, fast: 216, trusted: 36 });
assert.equal(randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 0), null);
assert.equal(randomSearch(lcmFixed, lcmTrusted, makeGenerator(1), 200), null); // additional test: the fixed version agrees
const again = randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 200);
assert.deepEqual(again, randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 200)); // the same seed repeats the failure
console.log('Solution 41: all tests passed');
```

**Approach:** The search draws two numbers per attempt from the seeded generator and compares the fast and trusted answers. Because the generator is deterministic, "seed 1, attempt 26" always means the pair (20, 2), which is a failure you can study by hand: `20 % 2` is 0, so the buggy function returns `20 * 2` where the least common multiple is just 20. Real random testing would print the seed with every failure for exactly this reason. Drawing `a` before `b` matters, since the second draw continues the sequence where the first stopped.

**Dry run:** `randomSearch(lcmBuggy, lcmTrusted, makeGenerator(1), 200)`, the key attempts.

| Attempt | `a`, `b` | `lcmBuggy` | `lcmTrusted` | Differ? |
|---|---|---|---|---|
| 1 | 15, 23 | 345 | 345 | no |
| 2 | 31, 43 | 1333 | 1333 | no |
| 3 to 25 | various | agree | agree | no (no `a` is a multiple of `b`) |
| 26 | 20, 2 | 40 | 20 | yes, return `{ attempt: 26, a: 20, b: 2, fast: 40, trusted: 20 }` |

**Time complexity:** O(t) attempts for `t` tries, each costing one call of each function (the trusted function counts up to the answer, so it is slow for big numbers).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `tries` of 0 returns `null`. A correct function gives `null` after all attempts. A failure that needs a rare pair (here "`a` is a multiple of `b`", about 8 percent of the pairs) is found within a few attempts, but a rarer one might need many more, which is when you raise `tries` or search exhaustively.

**Additional test:** `randomSearch(lcmFixed, lcmTrusted, makeGenerator(1), 200)` is `null` (also asserted above).

### Solution 42: Every Small Array

```js
const assert = require('node:assert/strict');

function allSmallArrays(maxLength, maxValue) {
  const result = [];
  for (let length = 0; length <= maxLength; length += 1) {
    const digits = [];
    for (let index = 0; index < length; index += 1) {
      digits.push(0);
    }
    let finished = false;
    while (!finished) {
      result.push(digits.slice());
      let position = length - 1;
      while (position >= 0 && digits[position] === maxValue) {
        digits[position] = 0;
        position -= 1;
      }
      if (position < 0) {
        finished = true;
      } else {
        digits[position] += 1;
      }
    }
  }
  return result;
}

assert.deepEqual(allSmallArrays(2, 1), [[], [0], [1], [0, 0], [0, 1], [1, 0], [1, 1]]);
assert.deepEqual(allSmallArrays(1, 2), [[], [0], [1], [2]]);
assert.deepEqual(allSmallArrays(0, 5), [[]]);
assert.deepEqual(allSmallArrays(2, 0), [[], [0], [0, 0]]);
assert.equal(allSmallArrays(3, 2).length, 1 + 3 + 9 + 27); // additional test: counts add up
assert.equal(allSmallArrays(6, 4).length, 1 + 5 + 25 + 125 + 625 + 3125 + 15625);
console.log('Solution 42: all tests passed');
```

**Approach:** For each length the loop works like a car odometer. Record a copy of the digits, then add one: the last digit goes up, but a digit already at `maxValue` rolls back to 0 and passes the carry one place left. When the carry falls off the left end, every combination has been seen. Length 0 has no digits, so the carry falls off immediately after recording one empty array. `digits.slice()` records a copy, because the same `digits` array is changed on the next trip.

**Dry run:** The length-2 part of `allSmallArrays(2, 1)`.

| Step | `digits` recorded | Odometer step |
|---|---|---|
| 1 | `[0, 0]` | last digit 0 is below 1, so it becomes 1 |
| 2 | `[0, 1]` | last digit is 1 (= `maxValue`), reset to 0 and carry; first digit 0 becomes 1 |
| 3 | `[1, 0]` | last digit becomes 1 |
| 4 | `[1, 1]` | both digits are 1, reset both, the carry falls off the left end, finished |

**Time complexity:** O(T * L), where T is the total number of arrays produced (the sum of `(maxValue + 1)` to the power `L` for `L` up to `maxLength`) and L is `maxLength`, because each array is copied.

**Space complexity:** O(T * L) for the result, which grows exponentially with `maxLength`.

**Edge cases:** `maxLength` 0 gives just the empty array. `maxValue` 0 gives one array per length. The counts match the formula, which the last two assertions check.

**Additional test:** `allSmallArrays(3, 2).length` is `40` (also asserted above).

### Solution 43: Second Largest Against a Sorted Copy

```js
const assert = require('node:assert/strict');

function secondLargestTrusted(numbers) {
  const sorted = numbers.slice().sort((first, second) => second - first);
  for (const value of sorted) {
    if (value < sorted[0]) {
      return value;
    }
  }
  return null;
}

function secondLargestDistinct(numbers) {
  let largest = null;
  let second = null;
  for (const value of numbers) {
    if (largest === null || value > largest) {
      second = largest;
      largest = value;
    } else if (value < largest && (second === null || value > second)) {
      second = value;
    }
  }
  return second;
}

function secondLargestBuggy(numbers) {
  let largest = null;
  let second = null;
  for (const value of numbers) {
    if (largest === null || value > largest) {
      second = largest;
      largest = value;
    } else if (second === null || value > second) {
      second = value; // forgets to check value < largest
    }
  }
  return second;
}

function allSmallArrays(maxLength, maxValue) {
  const result = [];
  for (let length = 0; length <= maxLength; length += 1) {
    const digits = [];
    for (let index = 0; index < length; index += 1) {
      digits.push(0);
    }
    let finished = false;
    while (!finished) {
      result.push(digits.slice());
      let position = length - 1;
      while (position >= 0 && digits[position] === maxValue) {
        digits[position] = 0;
        position -= 1;
      }
      if (position < 0) {
        finished = true;
      } else {
        digits[position] += 1;
      }
    }
  }
  return result;
}

// The first array (from -1, 0, 1 and length 0 to 4) where fn differs from the trusted version, or null.
function firstMismatch(fn) {
  for (const digits of allSmallArrays(4, 2)) {
    const numbers = [];
    for (const digit of digits) {
      numbers.push(digit - 1);
    }
    if (fn(numbers) !== secondLargestTrusted(numbers)) {
      return numbers;
    }
  }
  return null;
}

assert.equal(secondLargestDistinct([4, 9, 2]), 4);
assert.equal(secondLargestDistinct([7, 7, 3]), 3);
assert.equal(secondLargestDistinct([5, 5]), null);
assert.equal(secondLargestDistinct([-4, -9]), -9);
assert.equal(secondLargestDistinct([]), null); // additional test
assert.equal(firstMismatch(secondLargestDistinct), null); // all 121 small arrays agree
assert.deepEqual(firstMismatch(secondLargestBuggy), [-1, -1]); // the duplicate bug is found at once
console.log('Solution 43: all tests passed');
```

**Approach:** The single pass keeps the two best distinct values seen so far. A new maximum pushes the old maximum down to `second`. A value equal to `largest` changes nothing, which is what makes the answer *distinct*. A smaller value replaces `second` only if it beats it. Both variables start as `null` instead of 0, so negative numbers work. The exhaustive check then compares the function with the sorted-copy version on all 121 arrays of length 0 to 4 over the values -1, 0 and 1. The buggy version, which forgets `value < largest`, is exposed by the first array with a repeated value, `[-1, -1]`.

**Dry run:** `secondLargestDistinct([7, 7, 3])`.

| Step | `value` | Case | `largest` after | `second` after |
|---|---|---|---|---|
| start | | | `null` | `null` |
| 1 | 7 | `largest` is `null`, so a new maximum | 7 | `null` |
| 2 | 7 | equal to `largest`, ignored | 7 | `null` |
| 3 | 3 | below `largest`, and `second` is `null` | 7 | 3 |

**Time complexity:** O(n) for `secondLargestDistinct`, where n is `numbers.length`. The trusted version is O(n log n) because of the sort.

**Space complexity:** O(1) auxiliary for the fast version; O(n) for the copy in the trusted version.

**Edge cases:** An empty list and a list of equal values give `null`. Negative values work. The mismatch search covers sizes 0 to 4 and every mix of repeated values.

**Additional test:** `secondLargestDistinct([])` is `null` (also asserted above).

### Solution 44: Is This a Valid Sort

```js
const assert = require('node:assert/strict');

function isValidSortResult(original, result) {
  if (original.length !== result.length) {
    return false;
  }
  for (let index = 1; index < result.length; index += 1) {
    if (result[index] < result[index - 1]) {
      return false;
    }
  }
  const used = [];
  for (let index = 0; index < original.length; index += 1) {
    used.push(false);
  }
  for (const item of result) {
    let matched = false;
    for (let position = 0; position < original.length && !matched; position += 1) {
      if (!used[position] && original[position] === item) {
        used[position] = true;
        matched = true;
      }
    }
    if (!matched) {
      return false;
    }
  }
  return true;
}

function dropsDuplicatesSort(items) {
  const result = [];
  for (const item of items.slice().sort((a, b) => a - b)) {
    if (result.length === 0 || result[result.length - 1] !== item) {
      result.push(item);
    }
  }
  return result;
}

function leavesUnchangedSort(items) {
  return items.slice();
}

assert.equal(isValidSortResult([3, 1, 2], [1, 2, 3]), true);
assert.equal(isValidSortResult([3, 1, 2], [1, 2, 2]), false);
assert.equal(isValidSortResult([3, 1, 2], [3, 2, 1]), false);
assert.equal(isValidSortResult([2, 2, 1], [1, 2, 2]), true);
assert.equal(isValidSortResult([], []), true);
assert.equal(isValidSortResult([3, 1, 2], [1, 2]), false);

const sample = [2, 2, 1, 5, 5, 5];
assert.equal(isValidSortResult(sample, dropsDuplicatesSort(sample)), false); // additional test: a lossy sort
assert.equal(isValidSortResult(sample, leavesUnchangedSort(sample)), false); // an unsorted "sort"
assert.equal(isValidSortResult(sample, sample.slice().sort((a, b) => a - b)), true);
console.log('Solution 44: all tests passed');
```

**Approach:** Two independent properties are checked. Order: no item may be smaller than the one before it. Content: every item of `result` is matched to a different, equal item of `original`; the `used` flags make sure one original item is never matched twice, which is what catches `[1, 2, 2]` against `[3, 1, 2]` (the second 2 finds no unused partner). Equal lengths guarantee that, once every result item has a partner, no original item is left over. The checker never sorts, so it is independent of the function it judges.

**Dry run:** `isValidSortResult([2, 2, 1], [1, 2, 2])`.

| Step | Check | Result |
|---|---|---|
| 1 | lengths 3 and 3 | equal, continue |
| 2 | order: 2 >= 1, 2 >= 2 | in order |
| 3 | item 1: first unused equal in `original` | position 2, `used` is `[F, F, T]` |
| 4 | item 2: first unused equal | position 0, `used` is `[T, F, T]` |
| 5 | item 2: first unused equal | position 1 (0 is used), `used` is `[T, T, T]` |
| 6 | all matched | returns `true` |

**Time complexity:** O(n²), where n is the length, because each result item may scan the whole original.

**Space complexity:** O(n) auxiliary for the `used` flags.

**Edge cases:** Two empty arrays are a valid pair. A result of a different length is rejected at once. Duplicates are handled by the `used` flags. A sort that loses duplicates or returns the input unchanged is caught by a different half of the check.

**Additional test:** a sort that drops duplicates is rejected for `[2, 2, 1, 5, 5, 5]` (also asserted above).

### Solution 45: Cases From a Rules Table

```js
const assert = require('node:assert/strict');

function tierPrice(tiers, weight) {
  for (const tier of tiers) {
    if (weight <= tier.maxWeight) {
      return tier.price;
    }
  }
  return null;
}

function boundaryCasesForTiers(tiers) {
  const candidates = [1];
  for (const tier of tiers) {
    candidates.push(tier.maxWeight, tier.maxWeight + 1);
  }
  const weights = [];
  for (const weight of candidates) {
    if (!weights.includes(weight)) {
      weights.push(weight);
    }
  }
  weights.sort((first, second) => first - second);
  return weights.map((weight) => ({ name: `weight ${weight}`, weight, expected: tierPrice(tiers, weight) }));
}

function shippingPrice(weight) {
  if (weight <= 1) {
    return 5;
  }
  if (weight <= 5) {
    return 8;
  }
  if (weight <= 20) {
    return 15;
  }
  return null;
}

function shippingPriceBuggy(weight) {
  if (weight <= 1) {
    return 5;
  }
  if (weight < 5) {
    return 8;
  }
  if (weight <= 20) {
    return 15;
  }
  return null;
}

function countFailures(fn, cases) {
  let failures = 0;
  for (const testCase of cases) {
    if (fn(testCase.weight) !== testCase.expected) {
      failures += 1;
    }
  }
  return failures;
}

const tiers = [{ maxWeight: 1, price: 5 }, { maxWeight: 5, price: 8 }, { maxWeight: 20, price: 15 }];
const cases = boundaryCasesForTiers(tiers);
assert.deepEqual(
  cases.map((testCase) => testCase.weight),
  [1, 2, 5, 6, 20, 21],
);
assert.deepEqual(
  cases.map((testCase) => testCase.expected),
  [5, 8, 8, 15, 15, null],
);
assert.equal(cases[3].name, 'weight 6');

const closeTiers = boundaryCasesForTiers([{ maxWeight: 1, price: 5 }, { maxWeight: 2, price: 9 }]);
assert.deepEqual(
  closeTiers.map((testCase) => testCase.weight),
  [1, 2, 3],
); // additional test: tiers one apart give no repeated weight
assert.deepEqual(
  closeTiers.map((testCase) => testCase.expected),
  [5, 9, null],
);

assert.equal(countFailures(shippingPrice, cases), 0);
assert.equal(countFailures(shippingPriceBuggy, cases), 1); // only the case on the border at weight 5 fails
console.log('Solution 45: all tests passed');
```

**Approach:** Each tier border sits between `maxWeight` (still in this tier) and `maxWeight + 1` (the next tier or beyond), so those two weights are the "just below" and "just above" points. The weight 1 is the smallest legal weight. Candidates are collected, repeats are removed (tiers one apart make one weight appear twice), and the weights are sorted by value. The expected price is taken from the **rules table** by `tierPrice`, never from the implementation, so the generated cases can judge a real `shippingPrice`. The two test functions show it working: the correct implementation passes every generated case, and a version with `<` instead of `<=` at 5 fails exactly the case on the border.

**Dry run:** The candidates for the first table.

| Step | Source | Weights added | `weights` after dedupe |
|---|---|---|---|
| 1 | the smallest weight | 1 | `[1]` |
| 2 | tier with `maxWeight` 1 | 1, 2 | `[1, 2]` |
| 3 | tier with `maxWeight` 5 | 5, 6 | `[1, 2, 5, 6]` |
| 4 | tier with `maxWeight` 20 | 20, 21 | `[1, 2, 5, 6, 20, 21]` |

**Time complexity:** O(t²) for t tiers, because of the repeat check on at most `2t + 1` weights and the price lookup of up to t tiers per case.

**Space complexity:** O(t) for the weights and the cases.

**Edge cases:** Tiers that are one apart would repeat a weight, which the repeat check removes. The weight just above the last tier has price `null`. The expected values never depend on the function being tested.

**Additional test:** two tiers one apart give the weights `[1, 2, 3]` (also asserted above).

### Solution 46: Smallest Catching Set

```js
const assert = require('node:assert/strict');

function pickCatchingInputs(catches, bugCount) {
  const caught = [];
  for (let bug = 0; bug < bugCount; bug += 1) {
    caught.push(false);
  }
  const picked = [];
  let progress = true;
  while (progress) {
    let bestIndex = -1;
    let bestGain = 0;
    for (let index = 0; index < catches.length; index += 1) {
      let gain = 0;
      for (const bug of catches[index]) {
        if (!caught[bug]) {
          gain += 1;
        }
      }
      if (gain > bestGain) {
        bestGain = gain;
        bestIndex = index;
      }
    }
    if (bestIndex === -1) {
      progress = false;
    } else {
      picked.push(bestIndex);
      for (const bug of catches[bestIndex]) {
        caught[bug] = true;
      }
    }
  }
  return picked;
}

assert.deepEqual(pickCatchingInputs([[0, 1], [2], [1, 2, 3], [0]], 4), [2, 0]);
assert.deepEqual(pickCatchingInputs([[0], [0]], 3), [0]);
assert.deepEqual(pickCatchingInputs([], 0), []);
// additional test: the matrix of Problem 40 turned into "which bugs does each year catch"
// years 2024, 2023, 1900, 2000, 2200 catch the versions [], [], [0], [1], [0, 2]
assert.deepEqual(pickCatchingInputs([[], [], [0], [1], [0, 2]], 3), [4, 3]);
console.log('Solution 46: all tests passed');
```

**Approach:** Each round counts, for every candidate, how many of its bugs are still uncaught, and keeps the best. Using `>` (not `>=`) means an equal count never replaces an earlier candidate, so ties go to the lowest index. When the best gain is 0 there is nothing left to gain, either because everything is caught or because some bugs cannot be caught, and the loop stops. Greedy does not always find the smallest possible set, but it never picks a test that adds nothing new. The last assertion shows the idea on real data: the years 2200 and 2000 together catch all three buggy leap-year rules.

**Dry run:** `pickCatchingInputs([[0, 1], [2], [1, 2, 3], [0]], 4)`.

| Round | Gains of candidates 0, 1, 2, 3 | Best | `picked` after | Bugs caught after |
|---|---|---|---|---|
| 1 | 2, 1, 3, 1 | candidate 2 (gain 3) | `[2]` | 1, 2, 3 |
| 2 | 1, 0, 0, 1 | candidate 0 (first with gain 1) | `[2, 0]` | 0, 1, 2, 3 |
| 3 | 0, 0, 0, 0 | none | `[2, 0]` | stop |

**Time complexity:** O(r * c * k), where r is the number of rounds (at most the number of bugs), c the number of candidates and k the longest list of bugs per candidate.

**Space complexity:** O(b + r), where b is `bugCount`, for the flags and the answer.

**Edge cases:** No candidates or no bugs give `[]`. Bugs that nothing catches are never "picked for". Candidates that catch nothing are never chosen.

**Additional test:** the Problem 40 data gives `[4, 3]` (also asserted above): the year 2200 catches versions 0 and 2, and the year 2000 catches version 1.

### Solution 47: Branch Coverage by Hand

```js
const assert = require('node:assert/strict');

const allBranches = ['light', 'medium', 'heavy', 'express', 'standard', 'capped', 'uncapped'];

function shippingCostTraced(weight, isExpress, hits) {
  let cost;
  if (weight <= 1) {
    hits.push('light');
    cost = 5;
  } else if (weight <= 10) {
    hits.push('medium');
    cost = 8;
  } else {
    hits.push('heavy');
    cost = 8 + (weight - 10) * 2;
  }
  if (isExpress) {
    hits.push('express');
    cost = cost * 2;
  } else {
    hits.push('standard');
  }
  if (cost > 40) {
    hits.push('capped');
    cost = 40;
  } else {
    hits.push('uncapped');
  }
  return cost;
}

function uncoveredBranches(calls) {
  const hits = [];
  for (const call of calls) {
    shippingCostTraced(call[0], call[1], hits);
  }
  const missing = [];
  for (const branch of allBranches) {
    if (!hits.includes(branch)) {
      missing.push(branch);
    }
  }
  return missing;
}

assert.deepEqual(uncoveredBranches([[1, false], [5, true]]), ['heavy', 'capped']);
assert.deepEqual(uncoveredBranches([[30, true]]), ['light', 'medium', 'standard', 'uncapped']);
assert.deepEqual(uncoveredBranches([[1, false], [5, true], [30, false]]), []);
assert.deepEqual(uncoveredBranches([]), allBranches); // additional test: no calls reach nothing
console.log('Solution 47: all tests passed');
```

**Approach:** The traced function does its normal work and also writes down which side of each `if` it took. Sharing one `hits` array across all calls collects the branches reached by the whole test set. Comparing with the full list of branch names shows what no test touched. Each `if` contributes two names, so a good set must send some input down each side: a light, a medium and a heavy parcel, both express settings, and a cost above and below the cap. Reaching every branch does not prove the function correct, but a branch that no test reaches is certainly untested.

**Dry run:** `uncoveredBranches([[1, false], [5, true]])`.

| Call | Branches pushed to `hits` | Cost |
|---|---|---|
| `(1, false)` | `light`, `standard`, `uncapped` | 5 |
| `(5, true)` | `medium`, `express`, `uncapped` | 16 |

| Branch | In `hits`? | In the answer? |
|---|---|---|
| `light`, `medium`, `express`, `standard`, `uncapped` | yes | no |
| `heavy` | no | yes |
| `capped` | no | yes |

**Time complexity:** O(c + b²), where c is the number of calls and b is the number of branch names (7), because each `includes` scans `hits`. In practice O(c) since b is fixed.

**Space complexity:** O(c) for the `hits` array (three names per call).

**Edge cases:** No calls leave all seven branches uncovered. The weights 1, 10 and 11 sit on the borders of the weight tiers, so a stronger set would add them. `capped` needs a heavy or express parcel whose cost is above 40.

**Additional test:** `uncoveredBranches([])` is the whole `allBranches` list (also asserted above).

### Solution 48: Validate an Order Record

```js
const assert = require('node:assert/strict');

function isNonEmptyText(value) {
  return typeof value === 'string' && value.trim() !== '';
}

function isPlainObject(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function orderProblems(order) {
  if (!isPlainObject(order)) {
    return ['order must be an object'];
  }
  const problems = [];
  if (!isNonEmptyText(order.customer)) {
    problems.push('customer must be non-empty text');
  }
  if (!Array.isArray(order.items)) {
    problems.push('items must be an array');
    return problems;
  }
  if (order.items.length === 0) {
    problems.push('items must not be empty');
    return problems;
  }
  for (let index = 0; index < order.items.length; index += 1) {
    const item = order.items[index];
    if (!isPlainObject(item)) {
      problems.push(`items[${index}] must be an object`);
      continue;
    }
    if (!isNonEmptyText(item.name)) {
      problems.push(`items[${index}].name must be non-empty text`);
    }
    if (!Number.isInteger(item.quantity) || item.quantity < 1 || item.quantity > 99) {
      problems.push(`items[${index}].quantity must be a whole number from 1 to 99`);
    }
  }
  return problems;
}

assert.deepEqual(orderProblems({ customer: 'Ann', items: [{ name: 'Tea', quantity: 2 }] }), []);
assert.deepEqual(orderProblems(null), ['order must be an object']);
assert.deepEqual(orderProblems([]), ['order must be an object']);
assert.deepEqual(orderProblems('order'), ['order must be an object']);
assert.deepEqual(orderProblems({}), ['customer must be non-empty text', 'items must be an array']);
assert.deepEqual(orderProblems({ customer: 'Ann', items: [] }), ['items must not be empty']);
assert.deepEqual(
  orderProblems({ customer: 'Ann', items: [{ name: 'Tea', quantity: 2 }, { name: ' ', quantity: 0 }, null] }),
  [
    'items[1].name must be non-empty text',
    'items[1].quantity must be a whole number from 1 to 99',
    'items[2] must be an object',
  ],
);
assert.deepEqual(orderProblems({ customer: '  ', items: [{ name: 'Tea', quantity: 99 }] }), ['customer must be non-empty text']);
assert.deepEqual(orderProblems({ customer: 'Ann', items: [{ name: 'Tea', quantity: 100 }] }), [
  'items[0].quantity must be a whole number from 1 to 99',
]); // additional test: 100 is one past the largest quantity
console.log('Solution 48: all tests passed');
```

**Approach:** The function works from the outside in, and each level is guarded before the next one reads inside it, because reading `null.name` would throw and this function must never throw. Two small helpers name the repeated questions: "is this non-empty text" and "is this a plain object" (an array or `null` is not). Messages carry the position (`items[1].quantity`) so a person can find the problem in a long order. Problems are collected rather than returned one at a time, and a broken `items` list ends the item checks early since there is nothing to loop over.

**Dry run:** The fourth example, `items` of three entries.

| Step | Check | Message pushed |
|---|---|---|
| 1 | order is a plain object, `customer` is `'Ann'` | none |
| 2 | `items` is an array with 3 entries | none |
| 3 | `index` 0: `{ name: 'Tea', quantity: 2 }` | none |
| 4 | `index` 1: name `' '` trims to `''` | `'items[1].name must be non-empty text'` |
| 5 | `index` 1: quantity 0 is below 1 | `'items[1].quantity must be a whole number from 1 to 99'` |
| 6 | `index` 2: `null` is not a plain object | `'items[2] must be an object'`, then `continue` |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(p), where p is the number of problem messages.

**Edge cases:** A blank customer name counts as empty. Quantity 1 and 99 are valid and 0 and 100 are not. An array or `null` is not an order, and a `null` item is reported once rather than crashing the field checks.

**Additional test:** quantity 100 gives one quantity message (also asserted above).

### Solution 49: Edge Arrays From Constraints

```js
const assert = require('node:assert/strict');

function filledArray(length, value) {
  const items = [];
  for (let index = 0; index < length; index += 1) {
    items.push(value);
  }
  return items;
}

function edgeArraysFor(constraints) {
  const { minLength, maxLength, minValue, maxValue } = constraints;
  const shortestNonEmpty = Math.max(minLength, 1);
  const alternating = [];
  for (let index = 0; index < maxLength; index += 1) {
    alternating.push(index % 2 === 0 ? minValue : maxValue);
  }

  const candidates = [];
  if (minLength === 0) {
    candidates.push([]);
  }
  candidates.push(
    filledArray(shortestNonEmpty, minValue),
    filledArray(shortestNonEmpty, maxValue),
    filledArray(maxLength, minValue),
    filledArray(maxLength, maxValue),
    alternating,
  );

  const seen = [];
  const result = [];
  for (const candidate of candidates) {
    const key = JSON.stringify(candidate);
    if (!seen.includes(key)) {
      seen.push(key);
      result.push(candidate);
    }
  }
  return result;
}

assert.deepEqual(edgeArraysFor({ minLength: 0, maxLength: 3, minValue: -5, maxValue: 5 }), [
  [],
  [-5],
  [5],
  [-5, -5, -5],
  [5, 5, 5],
  [-5, 5, -5],
]);
assert.deepEqual(edgeArraysFor({ minLength: 2, maxLength: 2, minValue: 1, maxValue: 9 }), [[1, 1], [9, 9], [1, 9]]);
assert.deepEqual(edgeArraysFor({ minLength: 1, maxLength: 1, minValue: 0, maxValue: 0 }), [[0]]);
assert.deepEqual(edgeArraysFor({ minLength: 0, maxLength: 1, minValue: 3, maxValue: 7 }), [[], [3], [7]]); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** Each constraint gives two edges, and the combinations of them make the extreme arrays: the shortest and the longest legal length, filled with the smallest value, the largest value, or a mix. The empty array is included only when 0 items are allowed. A mix such as `[-5, 5, -5]` catches code that assumes every item is equal. Candidates repeat whenever the limits coincide, so each one is turned into text with `JSON.stringify` and kept only the first time that text is seen. The generated arrays then feed any function whose input obeys those constraints.

**Dry run:** `edgeArraysFor({ minLength: 2, maxLength: 2, minValue: 1, maxValue: 9 })`.

| Step | Candidate | Text | Seen before? | `result` after |
|---|---|---|---|---|
| 1 | length 2 filled with 1 | `'[1,1]'` | no | `[[1, 1]]` |
| 2 | length 2 filled with 9 | `'[9,9]'` | no | `[[1, 1], [9, 9]]` |
| 3 | length 2 (max) filled with 1 | `'[1,1]'` | yes, skipped | unchanged |
| 4 | length 2 (max) filled with 9 | `'[9,9]'` | yes, skipped | unchanged |
| 5 | alternating, length 2 | `'[1,9]'` | no | `[[1, 1], [9, 9], [1, 9]]` |

**Time complexity:** O(L), where L is `maxLength`, because there are at most six candidates of at most L items each, and L is at most 10.

**Space complexity:** O(L) for the candidates and the result.

**Edge cases:** When `minLength` is 0 the empty array appears first. When the limits coincide, most candidates collapse into one. A `maxLength` of 1 makes the alternating array equal to the filled array with `minValue`, so it is skipped.

**Additional test:** `{ minLength: 0, maxLength: 1, minValue: 3, maxValue: 7 }` gives `[[], [3], [7]]` (also asserted above).

### Solution 50: Run a Suite of Suites

```js
const assert = require('node:assert/strict');

function runOneSuite(fn, cases) {
  const report = { passed: 0, failed: 0, failures: [] };
  for (const testCase of cases) {
    let actual;
    let thrown = null;
    try {
      actual = fn(...testCase.args);
    } catch (error) {
      thrown = error;
    }
    let failure = null;
    if (testCase.throws !== undefined) {
      if (thrown === null) {
        failure = { name: testCase.name, kind: 'no-error', expectedError: testCase.throws };
      } else if (thrown.name !== testCase.throws) {
        failure = { name: testCase.name, kind: 'wrong-error', expectedError: testCase.throws, errorName: thrown.name };
      }
    } else if (thrown !== null) {
      failure = { name: testCase.name, kind: 'crash', errorName: thrown.name };
    } else if (JSON.stringify(actual) !== JSON.stringify(testCase.expected)) {
      failure = { name: testCase.name, kind: 'wrong', expected: testCase.expected, actual };
    }
    if (failure === null) {
      report.passed += 1;
    } else {
      report.failed += 1;
      report.failures.push(failure);
    }
  }
  return report;
}

function describeFailure(failure) {
  if (failure.kind === 'wrong') {
    return `${failure.name}: expected ${JSON.stringify(failure.expected)} but got ${JSON.stringify(failure.actual)}`;
  }
  if (failure.kind === 'crash') {
    return `${failure.name}: threw ${failure.errorName}`;
  }
  if (failure.kind === 'no-error') {
    return `${failure.name}: expected ${failure.expectedError} but nothing was thrown`;
  }
  return `${failure.name}: expected ${failure.expectedError} but got ${failure.errorName}`;
}

function runSuite(suites) {
  if (suites.length === 0) {
    throw new RangeError('runSuite needs at least one suite');
  }
  for (const suite of suites) {
    if (suite.cases.length === 0) {
      throw new RangeError(`suite "${suite.title}" has no cases`);
    }
  }
  const lines = [];
  let passed = 0;
  let failed = 0;
  for (const suite of suites) {
    const report = runOneSuite(suite.fn, suite.cases);
    lines.push(`${suite.title}: ${report.passed} passed, ${report.failed} failed`);
    for (const failure of report.failures) {
      lines.push(`  - ${describeFailure(failure)}`);
    }
    passed += report.passed;
    failed += report.failed;
  }
  lines.push(`Total: ${passed} passed, ${failed} failed`);
  return { text: lines.join('\n'), passed, failed };
}

function refuseNegative(n) {
  if (n < 0) {
    throw new RangeError('negative');
  }
  return n;
}

const suites = [
  {
    title: 'double',
    fn: (n) => n * 2,
    cases: [
      { name: 'two', args: [2], expected: 4 },
      { name: 'zero', args: [0], expected: 0 },
    ],
  },
  {
    title: 'refuseNegative',
    fn: refuseNegative,
    cases: [
      { name: 'ok', args: [4], expected: 4 },
      { name: 'refuses -1', args: [-1], throws: 'RangeError' },
      { name: 'should refuse 4', args: [4], throws: 'RangeError' },
    ],
  },
];

assert.deepEqual(runSuite(suites), {
  passed: 4,
  failed: 1,
  text:
    'double: 2 passed, 0 failed\n' +
    'refuseNegative: 2 passed, 1 failed\n' +
    '  - should refuse 4: expected RangeError but nothing was thrown\n' +
    'Total: 4 passed, 1 failed',
});
assert.throws(() => runSuite([]), { name: 'RangeError', message: 'runSuite needs at least one suite' });
assert.throws(() => runSuite([{ title: 'empty', fn: (n) => n, cases: [] }]), {
  name: 'RangeError',
  message: 'suite "empty" has no cases',
});
const crashing = runSuite([{ title: 'upper', fn: (text) => text.toUpperCase(), cases: [{ name: 'no text', args: [], expected: '' }] }]);
assert.equal(crashing.text, 'upper: 0 passed, 1 failed\n  - no text: threw TypeError\nTotal: 0 passed, 1 failed'); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** The guards run first, so no half-finished report is ever built. Then each suite is delegated to `runOneSuite`, which does the hard part (value cases, error cases, crashes). `runSuite` only composes: a header per suite, one indented line per failure from `describeFailure`, and running totals that feed the final line and the returned counts. Splitting the work this way keeps each function small, and each one can be tested alone. This is the same design that real test tools use: a runner, a reporter and a top-level suite that connects them.

**Dry run:** `runSuite(suites)` for the example.

| Step | Suite | `report` from `runOneSuite` | Lines added | Totals after |
|---|---|---|---|---|
| guards | both | 2 and 3 cases, none empty | | 0 passed, 0 failed |
| 1 | `double` | 2 passed, 0 failed | `'double: 2 passed, 0 failed'` | 2, 0 |
| 2 | `refuseNegative` | 2 passed, 1 failed (`should refuse 4`) | `'refuseNegative: 2 passed, 1 failed'`, `'  - should refuse 4: expected RangeError but nothing was thrown'` | 4, 1 |
| end | | | `'Total: 4 passed, 1 failed'` | 4, 1 |

**Time complexity:** O(c) calls and comparisons over all c cases in all suites, plus building the text.

**Space complexity:** O(c + f) for the lines and the failure records, where f is the number of failures.

**Edge cases:** No suites and a suite with no cases are refused, because a run that tested nothing must not look like a success. A crash inside a suite is reported as a failure of that case and the other suites still run. A suite title appears exactly once, in its header.

**Additional test:** a suite whose function crashes gives the text `upper: 0 passed, 1 failed`, the crash line and `Total: 0 passed, 1 failed` (also asserted above).
