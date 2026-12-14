# JavaScript Pitfalls That Affect Coding Challenges: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 3**
> **Prerequisites:** [Recursion, the Call Stack and Base Cases](../11-recursion-and-the-call-stack/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write a **safe utility** that avoids a specific JavaScript trap, and a **test that exposes the trap** (one the naive version fails).
- Sort numbers numerically, compare values strictly, and compare decimals with an absolute or relative **tolerance** or in whole cents.
- Handle `NaN`, `-0`, falsy values (`0`, `''`, `false`) and `null` correctly, including the `typeof null` surprise.
- Use **BigInt** when integers pass the safe limit, and know what it refuses to mix with.
- Parse text safely (`parseInt` with a radix, `map(parseInt)`), and round negative numbers by a rule you choose.
- Build arrays and tables that have **no holes** and **no shared rows**, and loop over arrays with the right loop.
- Change an array while looping over it without skipping or never stopping, and write closures in loops that remember the right value.

## The concept in brief

JavaScript follows a few old rules that produce wrong answers without any error: `sort()` compares text, `==` converts types, decimals are approximate, `NaN` is not equal to itself, `-0` is a second zero, integers stop being exact past 9,007,199,254,740,991, `parseInt` reads text and `map` hands it the index as radix, `new Array(n)` has holes, `for...in` yields text keys, `fill` shares one object, `||` replaces every falsy value, `typeof null` is `'object'`, and `var` shares one variable across a loop. Each problem here asks for a small safe function and gives tests chosen to trigger the trap. The [lesson](./lesson.md) explains every rule from the beginning.

## Syntax and important rules

```text
[10, 9, 1].sort()                    compares as TEXT: [1, 10, 9]
[...list].sort((a, b) => a - b)      numeric order, on a copy
a === b    a !== b                   strict equality: no conversion
Math.abs(a - b) < 1e-9               decimals "close enough" (absolute tolerance)
Number.isNaN(x)                      the reliable NaN test (global isNaN converts first)
Object.is(x, -0)                     true only for negative zero
10n   BigInt('123')   Number.isSafeInteger(x)    BigInt literal, exact conversion from text, safety check
parseInt(text, 10)                   always give the radix; never pass parseInt straight to map
Array.from({ length: n }, () => v)   n real slots; the function runs once per slot
i in list                            true for an item (even undefined), false for a hole
x ?? fallback                        fallback only for null and undefined (|| replaces every falsy value)
typeof x === 'object' && x !== null  a real object (add !Array.isArray(x) to exclude arrays)
```

**Testing pitfalls.**

- Strict `assert.equal` uses `Object.is`: `-0` and `0` are **different**, and `NaN` equals `NaN`. `assert.deepEqual` follows the same rule inside arrays and objects, and also treats a hole and `undefined` as different.
- Put the trap **inside the test** so a reader sees it: `assert.deepEqual([10, 9, 1].sort(), [1, 10, 9]);` documents the surprise, and the next line asserts that your function does better.
- `assert.throws(() => 5n + 1, TypeError)` proves that a trap raises an error.
- Some demonstrations use `var`, `==` or a deliberately broken version. They are labelled as demonstrations: never copy them into your own solutions.

## Worked examples

### Worked Example 1: Sort Prices in Numeric Order

**Restate the task.** Write `sortedPrices(prices)` that returns the prices from smallest to largest and leaves the caller's array in its original order.

**Inputs and output.** Input: `prices`, an array of numbers. Output: a **new** sorted array.

**Solve it by hand first.** For `[10, 9, 1]` the answer is `[1, 9, 10]`. The trap: `sort()` with no comparator orders the items as **text**, and as text `'1'` < `'10'` < `'9'`, so it answers `[1, 10, 9]`.

**Plan in pseudocode.**

```text
copy = a new array with the same items as prices
sort copy with a comparator: negative when a is smaller, positive when b is smaller
return copy
```

**Code and test.** The first assertion records the trap, so the test fails for a function that forgot the comparator.

```js
const assert = require('node:assert/strict');

function sortedPrices(prices) {
  const copy = [...prices];
  copy.sort((a, b) => a - b);
  return copy;
}

const prices = [10, 9, 1];
assert.deepEqual([...prices].sort(), [1, 10, 9]); // the trap: text order
assert.deepEqual(sortedPrices(prices), [1, 9, 10]);
assert.deepEqual(prices, [10, 9, 1]); // the caller's order is untouched
console.log('sortedPrices works');
```

```output
sortedPrices works
```

**Trace of the call `sortedPrices([10, 9, 1])`.**

| Step | Line | `copy` | Note |
|---|---|---|---|
| 1 | `const copy = [...prices];` | `[10, 9, 1]` | a separate array |
| 2 | `copy.sort((a, b) => a - b);` | `[1, 9, 10]` | `9 - 10` is negative, so 9 goes before 10 |
| 3 | `return copy;` | `[1, 9, 10]` | `prices` still reads `[10, 9, 1]` |

### Worked Example 2: Average of an Empty List

**Restate the task.** Write `averageOrNull(numbers)` that returns the average, or `null` when the list is empty.

**Inputs and output.** Input: `numbers`, an array of numbers (possibly empty). Output: a number, or `null`.

**Solve it by hand first.** `[2, 4, 9]` totals 15 over 3 items, so the average is 5. For `[]` the total is 0 and the count is 0, and `0 / 0` is `NaN`, which then spreads through every calculation that uses it. A guard that answers `null` makes the problem visible.

**Plan in pseudocode.**

```text
if numbers has no items: return null
total = 0
for each number: add it to total
return total divided by the count
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function averageOrNull(numbers) {
  if (numbers.length === 0) {
    return null; // 0 / 0 would be NaN
  }
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total / numbers.length;
}

assert.equal(averageOrNull([2, 4, 9]), 5);
assert.equal(averageOrNull([]), null);
assert.equal(Number.isNaN(0 / 0), true); // the trap the guard avoids
console.log('averageOrNull works');
```

```output
averageOrNull works
```

**Why this shape?** The test that matters is the empty list: friendly inputs pass with or without the guard. Choosing the awkward input first is the habit of this whole topic.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, E and G.
2. **Do the problems in order.** Problems 01 to 20 isolate one trap each. Later problems combine traps.
3. **For every problem:**
   - Read the description and the examples. **Predict** what the naive version would do before you write anything.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one assertion per example. Then add one assertion that **exposes the trap** (the naive result, written as a comment-labelled assertion).
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Open the matching solution only after a passing version or an honest attempt, and compare the dry-run table with your own trace.
4. **Tick the Practice status boxes** as you go.
5. **Reading a failure.** `Expected values to be strictly equal: -0 !== 0` means your function returned a negative zero. `Values have same structure but are not reference-equal` means the contents match but the arrays are different objects (use `assert.deepEqual`). A failing deepEqual between `[ <1 empty item> ]` and `[ undefined ]` means a hole was compared with a real `undefined`.
6. **If your program seems to hang** (problems 16, 36, 41 and 44 grow an array or end a loop on a condition), press Ctrl+C and check what your loop condition reads on each pass.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Does the Default Sort Agree? | Beginner | default sort compares text |
| 2 | Count the Exact Matches | Beginner | strict versus loose equality |
| 3 | Does the Total Match? | Beginner | decimal sums with a tolerance |
| 4 | Where Is the NaN? | Beginner | `NaN` never equals itself |
| 5 | Factorial Beyond the Limit | Beginner | BigInt past the safe limit |
| 6 | Digits of a Number Text | Beginner | `map` and the radix of `parseInt` |
| 7 | Zeros That Really Exist | Beginner | holes from `new Array(n)` |
| 8 | Add Up the Positions of Evens | Beginner | `for...in` gives text keys |
| 9 | Independent Score Cards | Beginner | `fill` shares one object |
| 10 | Found at Index Zero | Beginner | a falsy index is still a find |
| 11 | Is It a Plain Record? | Beginner | `typeof null` and arrays |
| 12 | Predict What the Closures See | Beginner | `var` versus `let` in loops |
| 13 | Largest Among Number Texts | Beginner | text compares as text |
| 14 | No Minus Zero in the Report | Beginner | negative zero |
| 15 | Rounding Half Away From Zero | Beginner | `Math.round` on negatives |
| 16 | Double the List in Place | Beginner | growing an array while looping |
| 17 | Whole Part of a Tiny Number | Beginner | `parseInt` reads text |
| 18 | First Missing Entry | Beginner | falsy is not missing |
| 19 | Count the Empty Slots | Beginner | holes versus `undefined` |
| 20 | Largest of Numbers and BigInts | Beginner | BigInt does not mix with numbers |
| 21 | Add Up Mixed Entries | Basic | `+` glues text |
| 22 | Count the Ascents | Basic | index arithmetic with `for...in` |
| 23 | Comparator That Survives NaN | Basic | a comparator that returns `NaN` |
| 24 | Close at Any Scale | Basic | relative tolerance |
| 25 | Keep Numbers and Texts Apart | Basic | object keys turn into text |
| 26 | Seats With Their Own Defaults | Basic | independent copies of a template |
| 27 | Fill Only the Gaps | Basic | holes versus a real `undefined` |
| 28 | Replace Only the NaNs | Basic | `Number.isNaN` versus `isNaN` |
| 29 | Real Settings Beat Defaults | Basic | falsy values and inherited keys |
| 30 | A Scaler for Each Factor | Basic | closures built in a loop |
| 31 | Count Each Kind of Value | Intermediate | the blind spots of `typeof` |
| 32 | Money That Adds Up | Intermediate | whole cents |
| 33 | Clock Parts for Negative Time | Intermediate | truncation, `%` and `-0` |
| 34 | Sign of the Product | Intermediate | `-0`, overflow and underflow |
| 35 | Round to Places, Negatives Included | Intermediate | scaled rounding with tolerance |
| 36 | Insert After Each Match in Place | Intermediate | inserting while looping |
| 37 | Cache That Remembers Zero | Intermediate | falsy cache results |
| 38 | Digit Frequency Table | Intermediate | holes and `NaN` counters |
| 39 | Count Scores in Range | Intermediate | comparisons convert `null`, text and booleans |
| 40 | Sum of Big ID Texts | Intermediate | BigInt from text |
| 41 | Square Root by Bisection | Medium | tolerance in a loop |
| 42 | Cluster Nearby Readings | Medium | numeric sort plus tolerance gaps |
| 43 | Depth of Nested Lists | Medium | recursion and `null` |
| 44 | Reachable Numbers Worklist | Medium | growing a list on purpose |
| 45 | Path Counts for Every Cell | Medium | independent table rows |
| 46 | Tally Every Kind of Value | Medium | `Map` keys versus object keys |
| 47 | Modular Power Past the Safe Limit | Medium | BigInt where ordinary numbers lose digits |
| 48 | Parse a Row of Numbers | Medium | `parseInt`, `Number` and blanks |
| 49 | Two Prices That Hit the Budget | Medium | tolerance and a first optimization |
| 50 | Summarize Messy Readings | Medium | a pipeline of safe habits |

## Problems

### Problem 01: Does the Default Sort Agree?

- **Difficulty:** Beginner
- **Concepts:** default `sort()`, comparator, copying before sorting
- **Problem description:** Called with no comparator, `sort()` turns every item into text and orders the texts like dictionary words, so numbers can land in a surprising order. Write `defaultSortAgrees` so that it returns `true` when a plain `sort()` gives the same order as the numeric comparator `(a, b) => a - b`, and `false` when the two orders differ. A function like this warns you that a bare `sort()` would be a bug. The input array must not change.
- **Input:** `numbers`, an array of finite numbers (no `NaN`).
- **Output:** `true` or `false`.
- **Constraints:** `numbers` may be empty; do not change it.
- **Example:**

  ```text
  Input:  defaultSortAgrees([1, 2, 3])
  Output: true
  Input:  defaultSortAgrees([10, 9, 1])
  Output: false
  Input:  defaultSortAgrees([])
  Output: true
  ```

- **Explanation:** As text, `'10'` comes before `'9'`, so a plain sort gives `[1, 10, 9]` while the numeric sort gives `[1, 9, 10]`. They differ at position 1.
- **Hints:**
  - **Hint 1:** You need two sorted versions, each made from its own copy of the input.
  - **Hint 2:** Spread makes a copy. Sort one copy with `sort()` and no argument, and the other with `(a, b) => a - b`.
  - **Hint 3:** Once both sorted copies exist, walk the positions from 0 to the last. If the two copies differ at any position, return `false`. If the walk finishes, return `true`.
- **Starter code:**

  ```js
  function defaultSortAgrees(numbers) {
    // TODO: sort one copy as text and one numerically, then compare them position by position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Count the Exact Matches

- **Difficulty:** Beginner
- **Concepts:** `===`, loose equality `==`, counting
- **Problem description:** Loose equality `==` converts types before it compares, so `1 == '1'` and `1 == true` are both `true`. Write `countExactMatches` so that it counts how many items of `values` are **strictly** equal to `target`: the same type and the same value. Use a loop and `===`.
- **Input:** `values`, an array of any kinds of values; `target`, any value.
- **Output:** a whole number, the count.
- **Constraints:** `target` is never `NaN` (nothing is strictly equal to `NaN`, not even itself). `values` may be empty.
- **Example:**

  ```text
  Input:  countExactMatches([1, '1', 1, true, '1'], 1)
  Output: 2
  Input:  countExactMatches([1, '1', 1, true, '1'], '1')
  Output: 2
  Input:  countExactMatches([0, '', false, null], 0)
  Output: 1
  ```

- **Explanation:** In the first call only the two numbers `1` match. With `==` the text `'1'` and `true` would match too, and the count would be 5. In the third call only the real `0` is exactly `0`; with `==` the empty text and `false` would match as well.
- **Hints:**
  - **Hint 1:** Which equality operator never converts its operands?
  - **Hint 2:** Keep a counter that starts at 0 and add 1 for each matching item.
  - **Hint 3:** Set `count` to 0. For each value in `values`, if `value === target`, add 1 to `count`. After the loop, return `count`.
- **Starter code:**

  ```js
  function countExactMatches(values, target) {
    // TODO: count the items that are strictly equal to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Does the Total Match?

- **Difficulty:** Beginner
- **Concepts:** floating-point error, tolerance, `Math.abs`
- **Problem description:** A cash register adds up item prices and compares the sum with the total printed on the receipt. Decimals are stored approximately, so `0.1 + 0.2 === 0.3` is `false`. Write `totalMatches` so that it adds all the `prices` and returns `true` when the sum is **within `1e-9`** (one billionth) of `expectedTotal`, and `false` otherwise.
- **Input:** `prices`, an array of finite numbers; `expectedTotal`, a finite number.
- **Output:** `true` or `false`.
- **Constraints:** `prices` may be empty (its sum is 0).
- **Example:**

  ```text
  Input:  totalMatches([0.1, 0.2], 0.3)
  Output: true
  Input:  totalMatches([0.1, 0.2, 0.3], 0.6)
  Output: true
  Input:  totalMatches([0.1, 0.2], 0.4)
  Output: false
  ```

- **Explanation:** `0.1 + 0.2` is stored as `0.30000000000000004`, which differs from `0.3` by about `5.5e-17`. That is far inside `1e-9`, so the totals match. `0.4` is off by `0.1`, which is outside it.
- **Hints:**
  - **Hint 1:** Compute the sum first. Then ask how far apart the two numbers are, instead of whether they are identical.
  - **Hint 2:** `Math.abs(x - y)` is the gap between `x` and `y`, whichever is larger.
  - **Hint 3:** Add the prices with a loop and an accumulator, then answer whether the gap between the total and `expectedTotal` is below one billionth.
- **Starter code:**

  ```js
  function totalMatches(prices, expectedTotal) {
    // TODO: add the prices, then compare with expectedTotal using a tolerance of 1e-9
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Where Is the NaN?

- **Difficulty:** Beginner
- **Concepts:** `NaN`, `Number.isNaN`, `indexOf` limits
- **Problem description:** `NaN` is the one value that is not equal to itself, so `[1, NaN].indexOf(NaN)` answers `-1`, and `value === NaN` is always `false`. Write `positionOfNaN` so that it returns the index of the **first** item that is `NaN`, or `-1` when there is none. A text such as `'hello'` is not `NaN`: only the real value counts.
- **Input:** `values`, an array of any kinds of values.
- **Output:** a whole number: the index, or `-1`.
- **Constraints:** `values` may be empty.
- **Example:**

  ```text
  Input:  positionOfNaN([4, NaN, 7])
  Output: 1
  Input:  positionOfNaN([1, 2, 3])
  Output: -1
  Input:  positionOfNaN(['hello', NaN])
  Output: 1
  ```

- **Explanation:** In the third call `'hello'` is a string, not `NaN`. The global `isNaN('hello')` would say `true` because it converts the text to a number first, and it would answer `0`.
- **Hints:**
  - **Hint 1:** A built-in `indexOf` and `===` cannot help. You need a loop and a different test.
  - **Hint 2:** `Number.isNaN(value)` is `true` only for the real `NaN`.
  - **Hint 3:** For each index from 0 to the last, if `Number.isNaN(values[index])` return that index. After the loop, return `-1`.
- **Starter code:**

  ```js
  function positionOfNaN(values) {
    // TODO: return the index of the first NaN, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Factorial Beyond the Limit

- **Difficulty:** Beginner
- **Concepts:** BigInt, `n` literals, `Number.isSafeInteger`
- **Problem description:** `n!` (n factorial) is `1 * 2 * ... * n`. It grows so fast that ordinary numbers stop being exact: `Number.isSafeInteger` is already `false` for `19!`, and the digits of `23!` and beyond come out wrong. Write `exactFactorial` so that it returns the exact value as a **BigInt**. BigInt literals end in `n` (`1n`), and a BigInt cannot be multiplied with an ordinary number, so convert the loop counter with `BigInt(i)`.
- **Input:** `n`, a whole number with `0 <= n <= 100`.
- **Output:** a BigInt: the exact `n!`.
- **Constraints:** `0! = 1` and `1! = 1`.
- **Example:**

  ```text
  Input:  exactFactorial(5)
  Output: 120n
  Input:  exactFactorial(0)
  Output: 1n
  Input:  exactFactorial(25)
  Output: 15511210043330985984000000n
  ```

- **Explanation:** `25!` has 26 digits. As an ordinary number it prints as `1.5511210043330986e+25`, which is not the exact value, because there are not enough digits of precision.
- **Hints:**
  - **Hint 1:** Start from the BigInt `1n`, not the number `1`.
  - **Hint 2:** Multiply the running product by each counter from 2 to `n`. Write the counter as `BigInt(i)` so both sides are BigInts.
  - **Hint 3:** Start the running result at a BigInt one. For each number from 2 up to `n`, multiply the result by that number (converted to a BigInt). Return the result.
- **Starter code:**

  ```js
  function exactFactorial(n) {
    // TODO: return n! as a BigInt
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Digits of a Number Text

- **Difficulty:** Beginner
- **Concepts:** `parseInt`, radix, `map` passing three arguments
- **Problem description:** Turn a text of digits such as `'2024'` into the array of its digits as numbers. The tempting one-liner `text.split('').map(parseInt)` goes wrong: `map` calls its function as `(item, index, array)`, and `parseInt(text, radix)` takes the **index** as its radix (the number base). Write `digitsOfText` so that every digit comes out right.
- **Input:** `text`, a string made only of the characters `0` to `9`.
- **Output:** an array of numbers, one per character, in order.
- **Constraints:** `text` may be empty.
- **Example:**

  ```text
  Input:  digitsOfText('2024')
  Output: [2, 0, 2, 4]
  Input:  digitsOfText('007')
  Output: [0, 0, 7]
  Input:  digitsOfText('')
  Output: []
  ```

- **Explanation:** `'2024'.split('').map(parseInt)` would call `parseInt('2', 0)`, `parseInt('0', 1)`, `parseInt('2', 2)` and `parseInt('4', 3)`. Radix 0 means "base 10", but base 1 does not exist and `'2'` is not a base-2 digit, so the answer is `[2, NaN, NaN, NaN]`.
- **Hints:**
  - **Hint 1:** Look at the three arguments `map` passes to its function. Which one does `parseInt` misread?
  - **Hint 2:** Do not hand `parseInt` straight to `map`. Convert one character at a time with a call you wrote yourself, giving the radix explicitly.
  - **Hint 3:** Start with an empty array. Convert each character on its own, giving the radix yourself, and add it to the array. Return the array.
- **Starter code:**

  ```js
  function digitsOfText(text) {
    // TODO: return the digits of text as an array of numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Zeros That Really Exist

- **Difficulty:** Beginner
- **Concepts:** array holes, `new Array(n)`, `map` skipping holes
- **Problem description:** `new Array(3)` makes an array of length 3 that holds **no items at all**: three empty slots, called holes. `map` and `forEach` skip holes, so `new Array(3).map(() => 0)` is still three holes, not three zeros. Write `makeZeroList` so that it returns an array of `count` real zeros.
- **Input:** `count`, a whole number.
- **Output:** an array of exactly `count` zeros.
- **Constraints:** `0 <= count <= 1000`.
- **Example:**

  ```text
  Input:  makeZeroList(3)
  Output: [0, 0, 0]
  Input:  makeZeroList(0)
  Output: []
  Input:  makeZeroList(1)
  Output: [0]
  ```

- **Explanation:** In the result, `0 in list` is `true`, because the slot holds an item. In `new Array(3).map(() => 0)` it is `false`, and Node prints `[ <3 empty items> ]`.
- **Hints:**
  - **Hint 1:** A hole is not an item that happens to be `undefined`. There is nothing there for `map` to visit.
  - **Hint 2:** Start from an empty array `[]` and add the zeros yourself with `push`.
  - **Hint 3:** Create an empty array. Repeat `count` times: push `0`. Return the array.
- **Starter code:**

  ```js
  function makeZeroList(count) {
    // TODO: return an array of count real zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Add Up the Positions of Evens

- **Difficulty:** Beginner
- **Concepts:** `for...in` versus an index loop, text keys
- **Problem description:** `for (const index in values)` hands you the positions as **text** (`'0'`, `'1'`, ...). Adding text to a number glues them: `0 + '1'` is `'01'`. Write `sumPositionsOfEvens` so that it returns the sum of the **positions** (not the values) of the even numbers in `values`. Use a loop whose counter is a real number.
- **Input:** `values`, an array of whole numbers (negative ones allowed).
- **Output:** a number: the sum of the indexes where the value is even.
- **Constraints:** an empty array, or one with no even number, gives `0`.
- **Example:**

  ```text
  Input:  sumPositionsOfEvens([5, 8, 2, 7, 4])
  Output: 7
  Input:  sumPositionsOfEvens([1, 3])
  Output: 0
  Input:  sumPositionsOfEvens([])
  Output: 0
  ```

- **Explanation:** In the first call the even values `8`, `2` and `4` sit at positions 1, 2 and 4, and `1 + 2 + 4 = 7`. A `for...in` version would build the text `'0124'` instead of a number.
- **Hints:**
  - **Hint 1:** You need each item's position as a number. Which loop gives you that?
  - **Hint 2:** `for (let i = 0; i < values.length; i += 1)` gives `i` as a number. A number is even when `number % 2 === 0`.
  - **Hint 3:** `total = 0`. For each position `i`: if `values[i]` is even, add `i` (not the value) to `total`. Return `total`.
- **Starter code:**

  ```js
  function sumPositionsOfEvens(values) {
    // TODO: add up the indexes of the even values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Independent Score Cards

- **Difficulty:** Beginner
- **Concepts:** `fill` with an object, shared references
- **Problem description:** A game needs one score card per player, each starting as `{ points: 0 }`. The shortcut `new Array(count).fill({ points: 0 })` evaluates the object literal **once** and stores that one object in every slot, so giving a point to one player gives it to all. Write `makeScoreCards` so that each card is its own object.
- **Input:** `count`, a whole number.
- **Output:** an array of `count` objects, each `{ points: 0 }`.
- **Constraints:** `0 <= count <= 1000`.
- **Example:**

  ```text
  Input:  makeScoreCards(2)
  Output: [{ points: 0 }, { points: 0 }]
  Input:  const cards = makeScoreCards(3); cards[0].points = 5;
  Output: cards[1].points is still 0
  Input:  makeScoreCards(0)
  Output: []
  ```

- **Explanation:** After `cards[0].points = 5`, the other cards must be unaffected. That holds only if the three objects are three different objects.
- **Hints:**
  - **Hint 1:** How many objects exist after `fill({ points: 0 })`? How many do you need?
  - **Hint 2:** An object literal creates a **new** object every time it runs. Put it somewhere that runs once per card.
  - **Hint 3:** Create an empty array. Repeat `count` times: push a fresh `{ points: 0 }` written right there. Return the array.
- **Starter code:**

  ```js
  function makeScoreCards(count) {
    // TODO: return count separate { points: 0 } objects
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Found at Index Zero

- **Difficulty:** Beginner
- **Concepts:** `indexOf`, falsy `0`, truthy `-1`
- **Problem description:** The check `if (list.indexOf(target))` is wrong in two ways: an item found at index `0` gives `0`, which is falsy, and a missing item gives `-1`, which is truthy. Write `isListed` so that it returns `true` when `target` is in `list` (including at the first position) and `false` otherwise. Use `indexOf` and compare its answer explicitly.
- **Input:** `list`, an array of strings; `target`, a string.
- **Output:** `true` or `false`.
- **Constraints:** `list` may be empty.
- **Example:**

  ```text
  Input:  isListed(['a', 'b'], 'a')
  Output: true
  Input:  isListed(['a', 'b'], 'z')
  Output: false
  Input:  isListed([], 'a')
  Output: false
  ```

- **Explanation:** `['a', 'b'].indexOf('a')` is `0`, and `Boolean(0)` is `false`, so a bare `if` would say "not listed". `['a', 'b'].indexOf('z')` is `-1`, and `Boolean(-1)` is `true`, so a bare `if` would say "listed".
- **Hints:**
  - **Hint 1:** What number does `indexOf` return for "found at the start", and what number for "not found"?
  - **Hint 2:** Only one of those numbers means "missing". Test for exactly that number.
  - **Hint 3:** Ask for the position of `target` in `list`, then decide "found or not" by comparing that position with the one number that means missing.
- **Starter code:**

  ```js
  function isListed(list, target) {
    // TODO: return true when target is in list, even at index 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Is It a Plain Record?

- **Difficulty:** Beginner
- **Concepts:** `typeof`, `null`, `Array.isArray`
- **Problem description:** A **record** here means an object with named lines, like `{ name: 'Ana' }`. `typeof` answers `'object'` for a record, but also for `null` (a famous early mistake in the language) and for every array. Write `isPlainRecord` so that it returns `true` only for an object that is neither `null` nor an array, so that code which then reads `value.name` is safe.
- **Input:** `value`, any value.
- **Output:** `true` or `false`.
- **Constraints:** Other object kinds (dates, maps) are not tested.
- **Example:**

  ```text
  Input:  isPlainRecord({ name: 'Ana' })
  Output: true
  Input:  isPlainRecord(null)
  Output: false
  Input:  isPlainRecord([1, 2])
  Output: false
  Input:  isPlainRecord('text')
  Output: false
  ```

- **Explanation:** `typeof null` and `typeof [1, 2]` are both `'object'`, so the `typeof` check alone would say `true` for them. The extra checks remove them.
- **Hints:**
  - **Hint 1:** What does `typeof null` give? And `typeof []`?
  - **Hint 2:** You need three conditions together: the `typeof` answer, "not `null`", and "not an array" (`Array.isArray(value)` answers that last one).
  - **Hint 3:** Join three conditions with `&&`: the `typeof` answer is `'object'`, the value is not `null`, and it is not an array.
- **Starter code:**

  ```js
  function isPlainRecord(value) {
    // TODO: true only for an object that is not null and not an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Predict What the Closures See

- **Difficulty:** Beginner
- **Concepts:** `var` versus `let`, closures created in a loop
- **Problem description:** A closure remembers a **variable**, not the value it had. `var` makes one variable for the whole function, so functions made in a loop all read its final value; `let` in a `for` header makes a new variable for each pass. Write `compareLoopBindings` so that it builds functions in a `var` loop and in a `let` loop (each function returns its loop counter), and **after both loops have finished** calls every function and returns `{ withVar, withLet }`. Using `var` is allowed here, on purpose.
- **Input:** `count`, a whole number.
- **Output:** an object `{ withVar, withLet }`, each an array of `count` numbers.
- **Constraints:** `0 <= count <= 50`. Use different variable names in the two loops.
- **Example:**

  ```text
  Input:  compareLoopBindings(3)
  Output: { withVar: [3, 3, 3], withLet: [0, 1, 2] }
  Input:  compareLoopBindings(1)
  Output: { withVar: [1], withLet: [0] }
  Input:  compareLoopBindings(0)
  Output: { withVar: [], withLet: [] }
  ```

- **Explanation:** With `var`, the loop ends with the counter at `count`, the one value every function sees when it finally runs. With `let`, each pass kept its own counter (0, 1, 2).
- **Hints:**
  - **Hint 1:** Make two arrays of functions, and call them only after both loops are done.
  - **Hint 2:** Each loop pushes an arrow function that returns its counter. One loop declares the counter with `var`, the other with `let`.
  - **Hint 3:** Build `varFunctions` in a `var` loop and `letFunctions` in a `let` loop. Return an object holding the results of calling every function in each list.
- **Starter code:**

  ```js
  function compareLoopBindings(count) {
    // TODO: build the functions with var and with let, call them afterwards, return { withVar, withLet }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Largest Among Number Texts

- **Difficulty:** Beginner
- **Concepts:** comparing text, `Number()`, keeping the original text
- **Problem description:** Numbers that arrive from a form are texts such as `'9'` and `'10'`. Comparing two texts with `>` compares them like dictionary words, character by character, so `'9' > '10'` is `true`. Write `largestNumberText` so that it returns the text whose **number** is largest. Return the text exactly as it was given (do not convert the answer). On a tie, return the one that comes first.
- **Input:** `texts`, a non-empty array of strings, each a valid number such as `'10'`, `'-3'` or `'2.5'`.
- **Output:** one of the strings from `texts`.
- **Constraints:** `texts` is never empty.
- **Example:**

  ```text
  Input:  largestNumberText(['9', '10', '2'])
  Output: '10'
  Input:  largestNumberText(['-3', '-20'])
  Output: '-3'
  Input:  largestNumberText(['007', '7'])
  Output: '007'
  ```

- **Explanation:** As text, `'9'` wins because its first character beats `'1'`. As numbers, `10` is larger than `9`. In the last call both texts hold the number 7, so the first one stays.
- **Hints:**
  - **Hint 1:** Convert before you compare, so that numbers are compared with numbers.
  - **Hint 2:** `Number('10')` gives `10`. Keep the best **text** so far and compare the numbers inside.
  - **Hint 3:** `best` starts as the first text. For each text, if `Number(text)` is greater than `Number(best)`, replace `best`. Return `best`.
- **Starter code:**

  ```js
  function largestNumberText(texts) {
    // TODO: return the text whose number is largest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: No Minus Zero in the Report

- **Difficulty:** Beginner
- **Concepts:** `-0`, `Object.is`, strict comparison
- **Problem description:** JavaScript has two zeros. `-0` appears from `Math.round(-0.4)`, from `0 * -5`, and from truncating a tiny negative number. `-0 === 0` is `true`, so most code does not notice, yet `console.log` prints `-0`, `1 / -0` is `-Infinity`, and a strict `assert.equal(-0, 0)` fails. Write `scrubNegativeZero` so that it returns a plain `0` when given `-0`, and returns every other number unchanged.
- **Input:** `number`, any number (including `NaN` and the infinities).
- **Output:** a number.
- **Constraints:** `NaN` stays `NaN`.
- **Example:**

  ```text
  Input:  scrubNegativeZero(-0)
  Output: 0       (an ordinary zero)
  Input:  scrubNegativeZero(5)
  Output: 5
  Input:  scrubNegativeZero(Math.round(-0.4))
  Output: 0       (an ordinary zero)
  ```

- **Explanation:** `Math.round(-0.4)` is `-0`. After scrubbing, `Object.is(result, -0)` is `false` and `1 / result` is `Infinity`.
- **Hints:**
  - **Hint 1:** Strict equality cannot tell the two zeros apart. What does that let you do?
  - **Hint 2:** The test `number === 0` is `true` for both zeros. In that case you can return a zero that you wrote yourself.
  - **Hint 3:** Use the one comparison that catches both zeros, and in that case hand back a zero you wrote yourself. Every other number goes back unchanged.
- **Starter code:**

  ```js
  function scrubNegativeZero(number) {
    // TODO: return 0 for -0, and number for everything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Rounding Half Away From Zero

- **Difficulty:** Beginner
- **Concepts:** `Math.round` on negatives, rounding rules
- **Problem description:** `Math.round` sends a tie (a `.5`) toward positive infinity: `Math.round(2.5)` is `3` but `Math.round(-2.5)` is `-2`. Many everyday rules (invoices, school marks) round a tie **away from zero** instead: `2.5` gives `3` and `-2.5` gives `-3`. Write `roundHalfAway` so that it follows that rule for any finite number. The result must be a plain `0`, never `-0`, when the answer is zero.
- **Input:** `value`, a finite number.
- **Output:** a whole number.
- **Constraints:** `value` is finite.
- **Example:**

  ```text
  Input:  roundHalfAway(2.5)
  Output: 3
  Input:  roundHalfAway(-2.5)
  Output: -3
  Input:  roundHalfAway(-2.4)
  Output: -2
  Input:  roundHalfAway(-0.4)
  Output: 0       (a plain zero, not -0)
  ```

- **Explanation:** For `-2.5` the size is `2.5`, which rounds to `3`, and the sign is put back. `-0.4` has size `0.4`, which rounds to `0`, and `0 - 0` is a plain zero.
- **Hints:**
  - **Hint 1:** For a positive number, `Math.round` already does what you want. How can you reuse it for negatives?
  - **Hint 2:** Round the size (the number without its minus sign), then subtract the result from `0` rather than negating it. Negating `0` gives `-0`, while `0 - 0` gives `0`.
  - **Hint 3:** For zero or a negative value, round the size and subtract the result from `0`. For a positive value, `Math.round` already does the job.
- **Starter code:**

  ```js
  function roundHalfAway(value) {
    // TODO: round ties away from zero and never return -0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Double the List in Place

- **Difficulty:** Beginner
- **Concepts:** growing an array while looping, `for...of` and live length, in-place change
- **Problem description:** Write `doubleListInPlace` so that it appends a copy of every item to the **end of the same array**: `[1, 2, 3]` becomes `[1, 2, 3, 1, 2, 3]`. It changes the caller's array and returns nothing. The trap: `for (const item of items) { items.push(item); }` never ends, because the loop keeps seeing the items it just added. (A `forEach` loop would stop, because it fixes its range at the start.)
- **Input:** `items`, an array of any values (it will be changed).
- **Output:** nothing (`undefined`). The array in the caller ends up twice as long.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  const list = [1, 2, 3]; doubleListInPlace(list)
  Output: list is now [1, 2, 3, 1, 2, 3]
  Input:  const letters = ['a']; doubleListInPlace(letters)
  Output: letters is now ['a', 'a']
  Input:  const empty = []; doubleListInPlace(empty)
  Output: empty is still []
  ```

- **Explanation:** Only the three original items are copied. A loop that ran until the array stopped growing would copy the copies forever.
- **Hints:**
  - **Hint 1:** Which number must stay fixed while the loop runs, even though `items.length` keeps growing?
  - **Hint 2:** Save the starting length in a `const` before the loop, and stop an index loop at that number.
  - **Hint 3:** Remember the starting length. For each index below it, push the item at that index onto `items`.
- **Starter code:**

  ```js
  function doubleListInPlace(items) {
    // TODO: append a copy of every original item to the end of items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Whole Part of a Tiny Number

- **Difficulty:** Beginner
- **Concepts:** `parseInt` on numbers, `Math.trunc`, `-0`
- **Problem description:** `parseInt` is made for reading text. Given a **number**, it first converts it to text, and very small or very large numbers become exponent text: `parseInt(1e-7)` reads `'1e-7'` and answers `1`. Write `wholePartOf` so that it returns the whole part of a number, dropping the fraction toward zero (`12.9` gives `12`, `-12.9` gives `-12`). A zero result must be a plain `0`, never `-0`.
- **Input:** `value`, a finite number.
- **Output:** a whole number.
- **Constraints:** `value` is finite. The tests use strict `assert.equal`, which tells `-0` from `0`.
- **Example:**

  ```text
  Input:  wholePartOf(12.9)
  Output: 12
  Input:  wholePartOf(-12.9)
  Output: -12
  Input:  wholePartOf(1e-7)
  Output: 0
  Input:  wholePartOf(-0.5)
  Output: 0       (a plain zero, not -0)
  ```

- **Explanation:** `1e-7` is `0.0000001`, whose whole part is 0. For `-0.5`, dropping the fraction gives `-0`, which must become `0`.
- **Hints:**
  - **Hint 1:** Which `Math` function drops the fraction toward zero without going through text?
  - **Hint 2:** `Math.trunc(-0.5)` is `-0`. Problem 14 showed how to replace `-0`.
  - **Hint 3:** Truncate the value. If the result is zero, return your own `0`; otherwise return the result.
- **Starter code:**

  ```js
  function wholePartOf(value) {
    // TODO: return the whole part, dropping the fraction toward zero, never -0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: First Missing Entry

- **Difficulty:** Beginner
- **Concepts:** falsy values, `null`, `undefined`, strict comparison
- **Problem description:** In a list of form answers, only `null` and `undefined` mean "no answer". A score of `0`, an empty text `''`, the answer `false` and even `NaN` are real answers. Testing `!value` treats all of them as missing. Write `firstMissingIndex` so that it returns the index of the first `null` or `undefined`, or `-1` when every slot holds an answer.
- **Input:** `values`, an array of any values.
- **Output:** a whole number: the index, or `-1`.
- **Constraints:** `values` may be empty.
- **Example:**

  ```text
  Input:  firstMissingIndex([0, '', false, NaN, null])
  Output: 4
  Input:  firstMissingIndex([1, undefined, 3])
  Output: 1
  Input:  firstMissingIndex([0, 1])
  Output: -1
  ```

- **Explanation:** In the first call the first four items are all falsy but real answers, so only the `null` at index 4 counts. A test like `values.findIndex((value) => !value)` would answer `0` for that input and for `[0, 1]`.
- **Hints:**
  - **Hint 1:** Which exact values mean "missing"?
  - **Hint 2:** Compare with `null` and with `undefined` separately, using `===`. Do not use `!value`.
  - **Hint 3:** Walk the indexes. At the first item that is exactly `null` or exactly `undefined`, return its index. If none is found, return `-1`.
- **Starter code:**

  ```js
  function firstMissingIndex(values) {
    // TODO: return the index of the first null or undefined, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count the Empty Slots

- **Difficulty:** Beginner
- **Concepts:** array holes, the `in` operator, `undefined` versus empty
- **Problem description:** A **hole** is a slot with no item, which is different from a slot that holds the value `undefined`. `[1, , 3]` (note the double comma) has length 3 but only two items. Reading either kind of slot gives `undefined`, so reading cannot tell them apart. Write `countEmptySlots` so that it returns the number of holes. The test `index in list` is `true` for a slot that holds an item (even `undefined`) and `false` for a hole.
- **Input:** `list`, an array that may contain holes.
- **Output:** a whole number.
- **Constraints:** `0 <= list.length <= 1000`.
- **Example:**

  ```text
  Input:  countEmptySlots([1, , 3])
  Output: 1
  Input:  countEmptySlots(new Array(3))
  Output: 3
  Input:  countEmptySlots([1, undefined, 3])
  Output: 0
  ```

- **Explanation:** In the last call every slot holds an item, even though one is `undefined`. `new Array(3)` has three holes. Methods such as `forEach` skip holes, so counting with them gives the wrong answer.
- **Hints:**
  - **Hint 1:** Comparing with `undefined` is `true` for both kinds of slot. You need a different question.
  - **Hint 2:** `index in list` asks whether the slot has an item at all.
  - **Hint 3:** Count the indexes from 0 to the last for which `index in list` is false.
- **Starter code:**

  ```js
  function countEmptySlots(list) {
    // TODO: return how many slots of list are holes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Largest of Numbers and BigInts

- **Difficulty:** Beginner
- **Concepts:** BigInt, mixing types, comparison operators
- **Problem description:** A list of record numbers may hold ordinary whole numbers and BigInts side by side. `Math.max(5, 10n)` throws a `TypeError`, and so does `5 + 10n`: BigInt and number do not mix in arithmetic or in `Math` functions. The **comparison** operators `<` and `>` do work across the two kinds, and they compare exactly. Write `largestOfMixed` so that it returns the largest item **as it was given** (a number stays a number and a BigInt stays a BigInt).
- **Input:** `values`, a non-empty array of whole numbers and BigInts.
- **Output:** one of the items.
- **Constraints:** `values` is never empty. On a tie, return the first one.
- **Example:**

  ```text
  Input:  largestOfMixed([5, 10n, 7])
  Output: 10n
  Input:  largestOfMixed([3n, 4])
  Output: 4
  Input:  largestOfMixed([2n ** 64n, 1e19])
  Output: 18446744073709551616n
  ```

- **Explanation:** `2n ** 64n` is `18446744073709551616n`, which is larger than `1e19` (ten billion billion). `Math.max` could not even try, because it refuses BigInts.
- **Hints:**
  - **Hint 1:** Try `Math.max(1n, 2n)` in a scratch file and read the error message.
  - **Hint 2:** Comparison with `>` is allowed between a BigInt and a number. Keep a "best so far" in a loop.
  - **Hint 3:** Keep a best-so-far that starts as the first item. Whenever an item is larger, it becomes the new best. Return the best.
- **Starter code:**

  ```js
  function largestOfMixed(values) {
    // TODO: return the largest item without using Math.max
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Add Up Mixed Entries

- **Difficulty:** Basic
- **Concepts:** `+` on numbers and text, `Number()`, accumulators
- **Problem description:** A survey form delivers some answers as numbers and some as text: `[1, '2', 3]`. The `+` operator glues as soon as one side is text, so `entries.reduce((sum, entry) => sum + entry, 0)` builds the text `'123'`, not the number 6. Write `addUpMixedEntries` so that it returns the numeric total.
- **Input:** `entries`, an array of numbers and texts that hold valid numbers (such as `'2'` or `'4.5'`).
- **Output:** a number: the total.
- **Constraints:** every text is a valid number. The total of an empty array is `0`.
- **Example:**

  ```text
  Input:  addUpMixedEntries([1, '2', 3])
  Output: 6
  Input:  addUpMixedEntries(['10', '20'])
  Output: 30
  Input:  addUpMixedEntries(['4', 4.5])
  Output: 8.5
  Input:  addUpMixedEntries([])
  Output: 0
  ```

- **Explanation:** For `[1, '2', 3]` the naive sum is `0 + 1 = 1`, then `1 + '2' = '12'` (the text takes over), then `'12' + 3 = '123'`. Converting each entry to a number first keeps every step a numeric addition.
- **Hints:**
  - **Hint 1:** At which step does a text enter the sum? What should happen to it before that step?
  - **Hint 2:** `Number('2')` gives `2`, and `Number(2)` gives `2`, so one conversion works for both kinds.
  - **Hint 3:** `total = 0`. For each entry, add `Number(entry)` to `total`. Return `total`.
- **Starter code:**

  ```js
  function addUpMixedEntries(entries) {
    // TODO: return the numeric total of numbers and numeric texts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Count the Ascents

- **Difficulty:** Basic
- **Concepts:** `for...in` text keys, index arithmetic
- **Problem description:** An **ascent** is a position where the next value is larger than the current one: in `[1, 3, 2, 4]` there are ascents at positions 0 (1 then 3) and 2 (2 then 4). Write `countAscents` so that it returns how many ascents the array has. Use an index loop: with `for (const index in values)` the index is the text `'0'`, so `index + 1` is the text `'01'` and `values['01']` does not exist.
- **Input:** `values`, an array of numbers.
- **Output:** a whole number.
- **Constraints:** an empty array or a one-item array has `0` ascents.
- **Example:**

  ```text
  Input:  countAscents([1, 3, 2, 4])
  Output: 2
  Input:  countAscents([5, 4, 3])
  Output: 0
  Input:  countAscents([1, 2, 3])
  Output: 2
  Input:  countAscents([7])
  Output: 0
  ```

- **Explanation:** For `[1, 2, 3]` the pairs `1, 2` and `2, 3` both ascend. A `for...in` version compares each value with `undefined` (the value stored under `'01'`, `'11'`, ...), which is never larger, so it would answer `0`.
- **Hints:**
  - **Hint 1:** The last item has no "next" item, so where should the loop stop?
  - **Hint 2:** Use `for (let i = 0; ...)` so `i + 1` is real arithmetic. Compare `values[i]` with `values[i + 1]`.
  - **Hint 3:** `count = 0`. For each `i` from 0 up to `values.length - 2`: if `values[i] < values[i + 1]`, add 1. Return `count`.
- **Starter code:**

  ```js
  function countAscents(values) {
    // TODO: count the positions where the next value is larger
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Comparator That Survives NaN

- **Difficulty:** Basic
- **Concepts:** `sort` comparator, `NaN`, `Number.isNaN`
- **Problem description:** A sort comparator must always answer with a number. The usual `(a, b) => a - b` answers `NaN` when either side is `NaN`, and `sort` treats a `NaN` answer as "equal", so the result depends on where the `NaN` sits (in Node, `[3, NaN, 1, 2].sort((a, b) => a - b)` does not sort at all). Write the comparator `compareNaNLast(a, b)` so that real numbers go by size and every `NaN` goes after all of them.
- **Input:** `a` and `b`, numbers (either may be `NaN`; infinities are allowed).
- **Output:** `-1` when `a` goes first, `1` when `b` goes first, `0` for a tie.
- **Constraints:** two `NaN` values tie. Equal real numbers (including two `Infinity` values) tie.
- **Example:**

  ```text
  Input:  compareNaNLast(1, 2)
  Output: -1
  Input:  compareNaNLast(NaN, 5)
  Output: 1
  Input:  compareNaNLast(5, NaN)
  Output: -1
  Input:  compareNaNLast(NaN, NaN)
  Output: 0
  Input:  [3, NaN, 1, NaN, 2].sort(compareNaNLast)
  Output: [1, 2, 3, NaN, NaN]
  ```

- **Explanation:** `NaN` counts as "bigger than everything", so it is always placed last. Two `NaN` values tie.
- **Hints:**
  - **Hint 1:** Handle the `NaN` cases first, before any subtraction or `<`.
  - **Hint 2:** Ask `Number.isNaN` about `a` and about `b` separately. There are four combinations.
  - **Hint 3:** Both `NaN`: return 0. Only `a` is `NaN`: return 1. Only `b` is `NaN`: return -1. Otherwise compare the real numbers: 0 when equal, -1 when `a < b`, else 1.
- **Starter code:**

  ```js
  function compareNaNLast(a, b) {
    // TODO: real numbers by size, NaN after all of them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Close at Any Scale

- **Difficulty:** Basic
- **Concepts:** absolute versus relative tolerance
- **Problem description:** A fixed tolerance such as `1e-9` is too strict for big numbers: adding `0.1` one million times gives `100000.00000133288`, off by `1.3e-6` from `100000`, a tiny error for such a big number but far over `1e-9`. A **relative** tolerance grows with the numbers. Write `isCloseAtAnyScale` so that two numbers count as close when their gap is at most `1e-9` times the larger of their sizes (ignoring signs), **or** at most `1e-12` (an absolute floor, so that numbers near zero can be close too).
- **Input:** `a` and `b`, finite numbers.
- **Output:** `true` or `false`.
- **Constraints:** both numbers are finite.
- **Example:**

  ```text
  Input:  isCloseAtAnyScale(0.1 + 0.2, 0.3)
  Output: true
  Input:  isCloseAtAnyScale(100000.00000133288, 100000)
  Output: true
  Input:  isCloseAtAnyScale(1, 1.001)
  Output: false
  Input:  isCloseAtAnyScale(0, 1e-13)
  Output: true
  Input:  isCloseAtAnyScale(0, 1e-9)
  Output: false
  ```

- **Explanation:** For `100000.00000133288` against `100000` the gap is about `1.3e-6` and the allowed gap is `100000 * 1e-9 = 1e-4`. Next to `0` only the floor `1e-12` applies, so `1e-13` is close and `1e-9` is not.
- **Hints:**
  - **Hint 1:** A gap of `1.3e-6` means something different next to `100000` than next to `1`. What can you scale by?
  - **Hint 2:** The gap is `Math.abs(a - b)`. The larger size is `Math.max(Math.abs(a), Math.abs(b))`.
  - **Hint 3:** The allowed gap is the larger of `1e-12` and `1e-9` times the larger size. The numbers are close when the gap is at most the allowed gap.
- **Starter code:**

  ```js
  function isCloseAtAnyScale(a, b) {
    // TODO: close when the gap is within 1e-9 of the larger size, or within 1e-12
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Keep Numbers and Texts Apart

- **Difficulty:** Basic
- **Concepts:** object keys become text, `Set`, `NaN` in a `Set`
- **Problem description:** A plain object turns every key into text, so `seen[1]` and `seen['1']` are the **same** entry. A "remove the repeats" function that uses an object as its table of seen values therefore throws away `'1'` after seeing `1`. Write `uniqueKeepingTypes` so that it returns the distinct values in the order they first appear, treating the number `1` and the text `'1'` as different, and treating several `NaN` values as one (a `Set` considers `NaN` equal to itself).
- **Input:** `values`, an array of numbers, texts and booleans.
- **Output:** a new array without repeats.
- **Constraints:** the input is not changed.
- **Example:**

  ```text
  Input:  uniqueKeepingTypes([1, '1', 1, '1'])
  Output: [1, '1']
  Input:  uniqueKeepingTypes([NaN, NaN, 0])
  Output: [NaN, 0]
  Input:  uniqueKeepingTypes(['a', 'b', 'a'])
  Output: ['a', 'b']
  Input:  uniqueKeepingTypes([])
  Output: []
  ```

- **Explanation:** With an object as the table, `1` would set the key `'1'`, and the later text `'1'` would find that key already present and be dropped, giving `[1]`.
- **Hints:**
  - **Hint 1:** What kinds of values can a `Set` hold, and does it keep `1` and `'1'` apart?
  - **Hint 2:** Keep a `Set` of values seen so far. `has` asks, `add` records.
  - **Hint 3:** `seen` is an empty `Set` and `result` an empty array. For each value, if `seen` does not have it, add it to `seen` and push it to `result`. Return `result`.
- **Starter code:**

  ```js
  function uniqueKeepingTypes(values) {
    // TODO: first occurrences only, with 1 and '1' kept apart
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Seats With Their Own Defaults

- **Difficulty:** Basic
- **Concepts:** shared references, shallow versus deep copy, `structuredClone`
- **Problem description:** A hall needs `count` seats, each starting as a copy of a template such as `{ label: '', tags: [] }`. `new Array(count).fill(template)` stores the **same** object in every slot, and a spread copy `{ ...template }` still shares the template's one `tags` array. Write `makeSeats` so that every seat is fully independent of the template and of the other seats.
- **Input:** `count`, a whole number; `template`, an object whose lines hold numbers, texts, arrays or objects (no functions).
- **Output:** an array of `count` seats equal to `template` in content.
- **Constraints:** `0 <= count <= 1000`. The template must not change.
- **Example:**

  ```text
  Input:  makeSeats(2, { label: '', tags: [] })
  Output: [{ label: '', tags: [] }, { label: '', tags: [] }]
  Input:  seats[0].tags.push('vip')   (after the call above)
  Output: seats[1].tags is still []
  Input:  makeSeats(0, { label: '' })
  Output: []
  ```

- **Explanation:** Each seat needs its own `tags` array, so every level must be copied, once per seat.
- **Hints:**
  - **Hint 1:** `fill(template)` and `{ ...template }` both leave the inner array shared. How many levels must be copied?
  - **Hint 2:** `structuredClone(value)` copies every level. It has to run once per seat.
  - **Hint 3:** Repeat `count` times: push a deep copy of the template onto the result.
- **Starter code:**

  ```js
  function makeSeats(count, template) {
    // TODO: return count fully independent copies of template
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fill Only the Gaps

- **Difficulty:** Basic
- **Concepts:** holes versus real `undefined`, the `in` operator
- **Problem description:** A sparse array has holes. Write `fillGaps` so that it returns a **new** array of the same length in which every hole is replaced by `value`, while every real item (including `undefined`, `null` and `0`) is kept. The input must not change. Shortcuts fail: `map` skips holes, and `Array.from(list)` turns holes into real `undefined` items, hiding which ones were holes.
- **Input:** `list`, an array that may contain holes; `value`, the filler.
- **Output:** a new array without holes.
- **Constraints:** `0 <= list.length <= 1000`.
- **Example:**

  ```text
  Input:  fillGaps([1, , 3], 0)
  Output: [1, 0, 3]
  Input:  fillGaps([1, undefined, 3], 0)
  Output: [1, undefined, 3]
  Input:  fillGaps(new Array(2), 'x')
  Output: ['x', 'x']
  Input:  fillGaps([], 0)
  Output: []
  ```

- **Explanation:** In the second call the middle slot holds a real `undefined`, so it is kept. In the first call it is a hole, so it receives `0`.
- **Hints:**
  - **Hint 1:** Reading `list[1]` gives `undefined` for a hole and for a real `undefined`. What can tell them apart?
  - **Hint 2:** `index in list` is `true` for an item and `false` for a hole. Build the answer with a loop that pushes onto a new array.
  - **Hint 3:** For each index: push the item when `index in list`, otherwise push `value`.
- **Starter code:**

  ```js
  function fillGaps(list, value) {
    // TODO: return a new array with only the holes replaced
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Replace Only the NaNs

- **Difficulty:** Basic
- **Concepts:** `Number.isNaN` versus the global `isNaN`
- **Problem description:** The older global `isNaN` first converts its argument to a number, so `isNaN('abc')` is `true` and `isNaN(undefined)` is `true`. `Number.isNaN` does no conversion and is `true` only for the real `NaN`. Write `replaceNaNs` so that it returns a **new** array in which each real `NaN` is replaced by `fallback`, and every other item (texts, `undefined`, `null`, numbers) stays as it was. The input array must not change.
- **Input:** `values`, an array of any values; `fallback`, any value.
- **Output:** a new array of the same length.
- **Constraints:** `values` may be empty.
- **Example:**

  ```text
  Input:  replaceNaNs([1, NaN, 3], 0)
  Output: [1, 0, 3]
  Input:  replaceNaNs([NaN, 'abc', undefined, null], -1)
  Output: [-1, 'abc', undefined, null]
  Input:  replaceNaNs([], 0)
  Output: []
  ```

- **Explanation:** In the second call only the first item is a real `NaN`. `'abc'` and `undefined` would also be replaced by a version that uses the global `isNaN`, and `null` would be kept only by luck (`isNaN(null)` is `false` because `Number(null)` is `0`).
- **Hints:**
  - **Hint 1:** Try `isNaN('abc')` and `Number.isNaN('abc')` in a scratch file.
  - **Hint 2:** Build a new array with a loop and decide for each item.
  - **Hint 3:** `result` is empty. For each value: if `Number.isNaN(value)`, push `fallback`; otherwise push `value`. Return `result`.
- **Starter code:**

  ```js
  function replaceNaNs(values, fallback) {
    // TODO: return a new array with each real NaN replaced by fallback
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Real Settings Beat Defaults

- **Difficulty:** Basic
- **Concepts:** falsy values, `||` versus `??`, inherited keys, `Object.hasOwn`
- **Problem description:** A settings object may hold `{ volume: 0, nickname: '', muted: false }`: every one of those is a real choice. Reading with `settings[key] || fallback` throws the choices away, because `||` replaces every falsy value. A second trap: `settings['toString']` on an object that has no such line returns an **inherited** function. Write `readSetting` so that it returns the value stored under `key` **in the object itself**, whatever that value is (`0`, `''`, `false`, `null`), and returns `fallback` only when the object has no such key of its own.
- **Input:** `settings`, a plain object; `key`, a string; `fallback`, any value.
- **Output:** the stored value, or `fallback`.
- **Constraints:** if the key exists with the value `undefined`, return `undefined`.
- **Example:**

  ```text
  Input:  readSetting({ volume: 0 }, 'volume', 50)
  Output: 0
  Input:  readSetting({ name: '' }, 'name', 'guest')
  Output: ''
  Input:  readSetting({}, 'volume', 50)
  Output: 50
  Input:  readSetting({}, 'toString', 'none')
  Output: 'none'
  ```

- **Explanation:** In the first call `0 || 50` would give `50`, which loses the setting. In the last call `{}` has no own line called `toString`; reading it anyway would return a built-in function.
- **Hints:**
  - **Hint 1:** Which values does `||` treat as "missing"? Which values really are missing?
  - **Hint 2:** `Object.hasOwn(settings, key)` is `true` only when the object itself holds that key.
  - **Hint 3:** Ask whether the object holds the key itself (`Object.hasOwn`). If it does, return what it holds, whatever that is; if not, return `fallback`.
- **Starter code:**

  ```js
  function readSetting(settings, key, fallback) {
    // TODO: the object's own value if it has the key, otherwise fallback
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: A Scaler for Each Factor

- **Difficulty:** Basic
- **Concepts:** closures in loops, `var` versus `let`, `for...of` with `const`
- **Problem description:** Write `makeScalers` so that it returns an array of functions, one per factor: the function at position `i` takes `x` and returns `x * factors[i]`. A teammate used `for (var i = 0; ...)` with arrow functions that read `factors[i]` **when called**. By then `i` equalled `factors.length`, so every answer was `x * undefined`, which is `NaN`. Write a version in which each function keeps its own factor.
- **Input:** `factors`, an array of numbers.
- **Output:** an array of functions, one per factor.
- **Constraints:** `factors` may be empty; do not use `var`.
- **Example:**

  ```text
  Input:  const scalers = makeScalers([2, 3]); scalers[0](10)
  Output: 20
  Input:  scalers[1](10)
  Output: 30
  Input:  makeScalers([]).length
  Output: 0
  ```

- **Explanation:** With `var`, all the functions share one `i`. A fresh variable per pass gives each function its own factor.
- **Hints:**
  - **Hint 1:** What does a function made in a loop remember: a value, or the variable it was made next to?
  - **Hint 2:** A loop that gives each pass its own variable (`let` in the header, or `for (const factor of factors)`) makes the functions independent.
  - **Hint 3:** For each factor, in a loop where the factor is a new variable each pass, push a function that multiplies its argument by that factor.
- **Starter code:**

  ```js
  function makeScalers(factors) {
    // TODO: return one scaling function per factor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Count Each Kind of Value

- **Difficulty:** Intermediate
- **Concepts:** `typeof` blind spots, `null`, arrays, `NaN`
- **Problem description:** `typeof` cannot tell several kinds apart: `null`, arrays and records are all `'object'`, and `NaN` is a `'number'`. Write `countKinds` so that it returns an object counting the values by kind, with the labels `'null'`, `'undefined'`, `'array'`, `'object'` (a record), `'nan'`, `'number'` (any other number), `'string'`, `'boolean'` and `'other'` (BigInts, symbols and functions). Only kinds that appear should be in the result.
- **Input:** `values`, an array of any values.
- **Output:** an object whose lines are kind labels and whose values are counts.
- **Constraints:** an empty array gives `{}`.
- **Example:**

  ```text
  Input:  countKinds([null, [], {}, NaN, 1, 'a', true, undefined, null])
  Output: { null: 2, array: 1, object: 1, nan: 1, number: 1, string: 1, boolean: 1, undefined: 1 }
  Input:  countKinds([5n, () => 1])
  Output: { other: 2 }
  Input:  countKinds([])
  Output: {}
  ```

- **Explanation:** Check `null` and `Array.isArray` **before** `typeof`, and give `NaN` its own `Number.isNaN` check, because `typeof NaN` is `'number'`.
- **Hints:**
  - **Hint 1:** First write a small helper that turns one value into its label. Then count the labels.
  - **Hint 2:** Check the special cases first: `null`, then arrays, then numbers (splitting `NaN` from the rest), then the plain `typeof` answers.
  - **Hint 3:** For each value, find its label and set `counts[label]` to its old count (or 0) plus 1.
- **Starter code:**

  ```js
  function countKinds(values) {
    // TODO: return how many values of each kind there are
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Money That Adds Up

- **Difficulty:** Intermediate
- **Concepts:** floating-point error, whole cents, `Math.round`
- **Problem description:** Adding decimal prices drifts: `0.1 + 0.2 + 0.3` is `0.6000000000000001`. The safe habit for money is to work in **whole cents** (integers add exactly) and divide by 100 only once at the end. Write `addMoney` so that it returns the exact total in dollars. Converting a price with `price * 100` is itself inexact (`4.35 * 100` is `434.99999999999994`), so round each converted price to a whole number.
- **Input:** `prices`, an array of numbers with at most two decimal places (a negative price is a refund).
- **Output:** a number: the total in dollars.
- **Constraints:** an empty array gives `0`.
- **Example:**

  ```text
  Input:  addMoney([0.1, 0.2])
  Output: 0.3
  Input:  addMoney([0.1, 0.2, 0.3])
  Output: 0.6
  Input:  addMoney([19.99, 5.01])
  Output: 25
  Input:  addMoney([10, -4.35])
  Output: 5.65
  ```

- **Explanation:** `[0.1, 0.2, 0.3]` becomes the cents `10 + 20 + 30 = 60`, and `60 / 100` is exactly `0.6`. Truncating `4.35 * 100` instead of rounding it would give `434` cents and lose a cent.
- **Hints:**
  - **Hint 1:** What kind of number adds without any rounding error?
  - **Hint 2:** Convert each price to whole cents with `Math.round(price * 100)`. Rounding repairs the tiny error in the multiplication.
  - **Hint 3:** `totalCents = 0`. For each price, add `Math.round(price * 100)`. Return `totalCents / 100`.
- **Starter code:**

  ```js
  function addMoney(prices) {
    // TODO: add the prices in whole cents and return dollars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Clock Parts for Negative Time

- **Difficulty:** Intermediate
- **Concepts:** `Math.trunc` versus `Math.floor`, the sign of `%`, `-0`
- **Problem description:** A countdown shows time before the start as negative seconds: `-90` means "1 minute 30 seconds to go". Write `splitClock` so that it returns `[minutes, seconds]`, both with the sign of the input: `125` gives `[2, 5]` and `-90` gives `[-1, -30]`. Two traps: `Math.floor(-90 / 60)` is `-2`, which disagrees with `-90 % 60` (that is `-30`), and a part can come out as `-0` (for example `-60 % 60`), which fails strict tests. Return plain zeros.
- **Input:** `totalSeconds`, a whole number (negative, zero or positive).
- **Output:** an array `[minutes, seconds]` of two whole numbers.
- **Constraints:** `|totalSeconds| <= 1000000`.
- **Example:**

  ```text
  Input:  splitClock(125)
  Output: [2, 5]
  Input:  splitClock(-90)
  Output: [-1, -30]
  Input:  splitClock(-30)
  Output: [0, -30]
  Input:  splitClock(-60)
  Output: [-1, 0]
  ```

- **Explanation:** For `-30` the minutes are `Math.trunc(-0.5)`, which is `-0`. For `-60` the seconds are `-60 % 60`, also `-0`. Both must become `0`.
- **Hints:**
  - **Hint 1:** Which rounding goes toward zero, so that `-1.5` becomes `-1` instead of `-2`?
  - **Hint 2:** The remainder `%` keeps the sign of the left number, which is what you want. Clean each part of `-0`, as in Problem 14.
  - **Hint 3:** Minutes: divide by 60 and truncate. Seconds: the remainder. Replace any zero part by a plain `0`, then return both.
- **Starter code:**

  ```js
  function splitClock(totalSeconds) {
    // TODO: return [minutes, seconds], both with the sign of totalSeconds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Sign of the Product

- **Difficulty:** Intermediate
- **Concepts:** `-0`, overflow, underflow, avoiding the multiplication
- **Problem description:** Write `signOfProduct` so that it returns `1`, `-1` or `0` for the sign of the product of all the numbers, **without multiplying them**. Multiplying can go wrong: a tiny positive product underflows to `0` (`1e-200 * 1e-200` is `0`), and a zero product can be `-0`, so `Math.sign(product)` can be `-0`. The sign only depends on whether a zero is present and how many numbers are negative.
- **Input:** `values`, an array of finite numbers.
- **Output:** `1`, `-1` or `0` (never `-0`).
- **Constraints:** the product of an empty array is `1`, so its sign is `1`.
- **Example:**

  ```text
  Input:  signOfProduct([-1, -2, -3])
  Output: -1
  Input:  signOfProduct([1, 5, 0, 2, -3])
  Output: 0
  Input:  signOfProduct([1e-200, 1e-200])
  Output: 1
  Input:  signOfProduct([])
  Output: 1
  ```

- **Explanation:** Three negatives make a negative product. In the third call the true product, `1e-400`, is too small to store, yet counting negatives still answers correctly.
- **Hints:**
  - **Hint 1:** What decides the sign of a product: the sizes of the numbers, or something simpler?
  - **Hint 2:** One zero makes the product zero (`-0 === 0`, so one test catches both zeros). Otherwise an even count of negatives gives a positive product.
  - **Hint 3:** Count the negatives, returning `0` at the first zero. After the loop, return `1` for an even count and `-1` for an odd one.
- **Starter code:**

  ```js
  function signOfProduct(values) {
    // TODO: return 1, -1 or 0 without multiplying
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Round to Places, Negatives Included

- **Difficulty:** Intermediate
- **Concepts:** rounding rules, scaling, tolerance, `-0`
- **Problem description:** Write `roundHalfAwayToPlaces` so that it rounds to a number of decimal places with ties **away from zero**: `1.005` to 2 places is `1.01`, and `-1.005` is `-1.01`. Traps: `Math.round(1.005 * 100) / 100` gives `1` (because `1.005 * 100` is `100.49999999999999`), `(1.005).toFixed(2)` gives `'1.00'`, and `Math.round` rounds negative ties toward positive infinity. Round the **size**, add `1e-9` to the scaled value so that storage error cannot push a tie below the half, and restore the sign with `0 - rounded` (to avoid `-0`).
- **Input:** `value`, a finite number with `|value| <= 1000000`; `places`, a whole number with `0 <= places <= 6`.
- **Output:** a number.
- **Constraints:** a tiny negative value that rounds to zero must give a plain `0`.
- **Example:**

  ```text
  Input:  roundHalfAwayToPlaces(1.005, 2)
  Output: 1.01
  Input:  roundHalfAwayToPlaces(-1.005, 2)
  Output: -1.01
  Input:  roundHalfAwayToPlaces(2.5, 0)
  Output: 3
  Input:  roundHalfAwayToPlaces(-2.5, 0)
  Output: -3
  Input:  roundHalfAwayToPlaces(3.14159, 3)
  Output: 3.142
  Input:  roundHalfAwayToPlaces(-0.0004, 2)
  Output: 0       (a plain zero)
  ```

- **Explanation:** `1.005` scaled by 100 is `100.49999999999999`. Adding `1e-9` lifts it above `100.5`, so `Math.round` gives `101`, and `101 / 100` is `1.01`.
- **Hints:**
  - **Hint 1:** Round the size (the number without its minus sign), so that one rule serves both signs.
  - **Hint 2:** The scale factor is `10 ** places`. Add `1e-9` to the scaled size before `Math.round`.
  - **Hint 3:** Scale the size, nudge it, round it, divide by the factor. For a negative value return `0` minus the result.
- **Starter code:**

  ```js
  function roundHalfAwayToPlaces(value, places) {
    // TODO: round to places decimals, ties away from zero, never -0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Insert After Each Match in Place

- **Difficulty:** Intermediate
- **Concepts:** changing an array while looping, `splice` insertion, looping backwards
- **Problem description:** Write `insertAfterEach` so that it inserts `extra` **right after every item strictly equal to `target`**, in the caller's array, and returns how many insertions it made. Going forward is a trap: an insertion shifts later items to the right, and when `extra` equals `target` the loop meets the item it just inserted and inserts again, forever. Go from the end towards the start instead: an insertion after position `i` only moves items beyond `i`, which are already handled.
- **Input:** `items`, an array (it will be changed); `target` and `extra`, any values.
- **Output:** a whole number: how many items were inserted.
- **Constraints:** `target` is never `NaN`. `extra` may equal `target`. `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  const list = [1, 2, 1]; insertAfterEach(list, 1, 9)
  Output: 2      (list is now [1, 9, 2, 1, 9])
  Input:  const same = [1, 2]; insertAfterEach(same, 1, 1)
  Output: 1      (same is now [1, 1, 2])
  Input:  const none = [5]; insertAfterEach(none, 7, 0)
  Output: 0      (none is still [5])
  ```

- **Explanation:** A forward loop would find the `1`, insert a `1` after it, step onto that new `1`, insert another, and so on. Going backwards, each original item is looked at once.
- **Hints:**
  - **Hint 1:** When you insert at position `i + 1`, which items change position: those before `i` or those after it?
  - **Hint 2:** Count down from the last index. `items.splice(i + 1, 0, extra)` inserts `extra` without removing anything.
  - **Hint 3:** From the last index down to 0: when the item equals `target`, splice `extra` in right after it and count one. Return the count.
- **Starter code:**

  ```js
  function insertAfterEach(items, target, extra) {
    // TODO: insert extra after every item equal to target, in place; return the number of insertions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Cache That Remembers Zero

- **Difficulty:** Intermediate
- **Concepts:** falsy cached values, `Map` and `has`, closures
- **Problem description:** A **cache** remembers the answer of an expensive function so that each key is computed once. The common check `if (cache[key])` treats a stored `0`, `''` or `false` as "not stored", so those answers are computed again on every call. Write `makeCachedLookup(compute)` so that it returns an object with `get(key)`, which returns `compute(key)` but calls `compute` **at most once per key** (even when the answer is `0`, `''`, `false`, `null` or `undefined`), and `computeCount()`, which returns how many times `compute` has been called.
- **Input:** `compute`, a function that takes a text key and returns any value.
- **Output:** an object `{ get, computeCount }`.
- **Constraints:** Keys are strings. Ask "have I stored this key?" without looking at the stored value.
- **Example:**

  ```text
  Input:  const cached = makeCachedLookup((key) => key.length - 3);
          cached.get('abc')
  Output: 0
  Input:  cached.get('abc'); cached.computeCount()
  Output: 1      (the second get did not call compute again)
  Input:  cached.get('abcd'); cached.computeCount()
  Output: 2
  ```

- **Explanation:** `'abc'` gives `0`, which is falsy. A cache that looks at the value would compute again, and `computeCount()` would be `2`.
- **Hints:**
  - **Hint 1:** What question can you ask the cache that does not depend on how the stored value looks?
  - **Hint 2:** A `Map` has `has(key)`, `get(key)` and `set(key, value)`. `has` is `true` even when the stored value is `0`.
  - **Hint 3:** Keep a `Map` and a counter. In `get`: if the map lacks the key, count one and store `compute(key)`. Return the stored value.
- **Starter code:**

  ```js
  function makeCachedLookup(compute) {
    // TODO: return { get, computeCount } where get(key) computes each key at most once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Digit Frequency Table

- **Difficulty:** Intermediate
- **Concepts:** array holes, `NaN` from `undefined + 1`, `fill` for numbers
- **Problem description:** Write `digitFrequencies` so that it counts how often each digit `0` to `9` appears across a list of numbers, and returns an array of 10 counts where position `d` holds the count of the digit `d`. A tempting start, `new Array(10)`, is ten **holes**: `counts[3] += 1` computes `undefined + 1`, which is `NaN`, and `new Array(10).map(() => 0)` is still full of holes. Begin with ten real zeros.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** an array of 10 numbers.
- **Constraints:** every number is at most `Number.MAX_SAFE_INTEGER`. An empty list gives ten zeros.
- **Example:**

  ```text
  Input:  digitFrequencies([1223])
  Output: [0, 1, 2, 1, 0, 0, 0, 0, 0, 0]
  Input:  digitFrequencies([90, 9])
  Output: [1, 0, 0, 0, 0, 0, 0, 0, 0, 2]
  Input:  digitFrequencies([0])
  Output: [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  Input:  digitFrequencies([])
  Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ```

- **Explanation:** `1223` has one `1`, two `2` characters and one `3`. In `[90, 9]` the digit `9` appears twice and `0` once.
- **Hints:**
  - **Hint 1:** What does `+= 1` do to a slot that holds nothing at all?
  - **Hint 2:** `new Array(10).fill(0)` writes a real `0` into all ten slots. `String(number)` gives the digits as characters, and `Number(character)` converts one.
  - **Hint 3:** For each number and each character of its text, add 1 to the counter at that digit. Return the ten counters.
- **Starter code:**

  ```js
  function digitFrequencies(numbers) {
    // TODO: return an array of ten counts, one per digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count Scores in Range

- **Difficulty:** Intermediate
- **Concepts:** comparison operators convert their operands, `null >= 0`, `typeof`
- **Problem description:** A gradebook column mixes real scores with blanks and mistakes. Write `countInRange` so that it counts the entries that are **real numbers** between `low` and `high`, both ends included. The tempting `entry >= low && entry <= high` accepts non-scores, because comparison operators convert their operands: `null >= 0` is `true`, and so are `'' >= 0`, `'70' >= 0` and `true >= 0`. Check `typeof` first. (`NaN` fails every comparison, so it needs no check.)
- **Input:** `entries`, an array of any values; `low` and `high`, finite numbers.
- **Output:** a whole number.
- **Constraints:** when `low` is greater than `high`, the answer is `0`.
- **Example:**

  ```text
  Input:  countInRange([50, null, '', '70', NaN, 100, -1, true, undefined], 0, 100)
  Output: 2
  Input:  countInRange([5, 15, 25], 10, 20)
  Output: 1
  Input:  countInRange([0, 10], 0, 10)
  Output: 2
  Input:  countInRange([], 0, 10)
  Output: 0
  ```

- **Explanation:** Only `50` and `100` are real numbers in range. The plain comparison would also count `null`, `''`, `'70'` and `true`, and answer `6`.
- **Hints:**
  - **Hint 1:** Which entries are numbers at all? Ask `typeof` before you compare.
  - **Hint 2:** Put the `typeof` test first in an `&&` chain, so the comparisons only run for real numbers.
  - **Hint 3:** Count the entries whose `typeof` is `'number'` and that are at least `low` and at most `high`.
- **Starter code:**

  ```js
  function countInRange(entries, low, high) {
    // TODO: count the real numbers in the range, ends included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Sum of Big ID Texts

- **Difficulty:** Intermediate
- **Concepts:** BigInt from text, precision loss, `String(bigint)`
- **Problem description:** Order numbers arrive as texts of digits, such as `'9007199254740993'`. `Number('9007199254740993')` is already `9007199254740992`, because that value is past `Number.MAX_SAFE_INTEGER` and was rounded. Write `sumIdTexts` so that it adds the texts **exactly** and returns the total as a **text** of digits (a text, not a BigInt, because `JSON.stringify` refuses BigInts). Convert from the original text with `BigInt(text)`, never from a number that has been rounded already.
- **Input:** `texts`, an array of strings made only of the digits `0` to `9`.
- **Output:** a string: the exact total.
- **Constraints:** an empty array gives `'0'`.
- **Example:**

  ```text
  Input:  sumIdTexts(['9007199254740993', '1'])
  Output: '9007199254740994'
  Input:  sumIdTexts(['5', '7'])
  Output: '12'
  Input:  sumIdTexts([])
  Output: '0'
  ```

- **Explanation:** With ordinary numbers, `9007199254740992 + 1` cannot be stored exactly, so it stays `9007199254740992`, and the answer is wrong by 2.
- **Hints:**
  - **Hint 1:** Which kind of number keeps every digit? What must you do to the digit texts first?
  - **Hint 2:** `BigInt('123')` converts exactly. A BigInt can only be added to another BigInt, so the running total must start as `0n`.
  - **Hint 3:** `total = 0n`. For each text, add `BigInt(text)` to `total`. Return `String(total)`.
- **Starter code:**

  ```js
  function sumIdTexts(texts) {
    // TODO: add the digit texts exactly and return the total as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Square Root by Bisection

- **Difficulty:** Medium
- **Concepts:** tolerance in a loop condition, bisection, why `===` can never end a loop
- **Problem description:** Find the square root of `x` without `Math.sqrt`, by **bisection**: keep a range `[low, high]` that must contain the answer, test its middle, and discard the half that cannot hold it. Do not wait for `middle * middle === x`: for `x = 2` no stored number squares to exactly `2`, so such a loop might never end. Stop when the range is narrower than `1e-12`, and return its middle.
- **Input:** `x`, a number with `0 <= x <= 1000000`.
- **Output:** a number within `1e-9` of the true square root.
- **Constraints:** do not use `Math.sqrt` or `**` with `0.5`. The loop must end on its own.
- **Example:**

  ```text
  Input:  sqrtByBisection(2)
  Output: about 1.4142135624   (within 1e-9 of Math.SQRT2)
  Input:  sqrtByBisection(0.25)
  Output: about 0.5
  Input:  sqrtByBisection(0)
  Output: about 0
  Input:  sqrtByBisection(1000000)
  Output: about 1000
  ```

- **Explanation:** For `x = 2` start with `[0, 2]`. The middle `1` squares to `1`, below `2`, so the range becomes `[1, 2]`. The range halves each step, so about 40 to 60 steps reach `1e-12`.
- **Hints:**
  - **Hint 1:** If `middle * middle` is below `x`, is the root above or below `middle`?
  - **Hint 2:** The root of a number below 1 is larger than the number, so the top of the starting range is `Math.max(1, x)`.
  - **Hint 3:** Start with `low = 0` and `high = Math.max(1, x)`. While the range is wider than `1e-12`, test the middle and move `low` or `high` to it. Return the middle of the final range.
- **Starter code:**

  ```js
  function sqrtByBisection(x) {
    // TODO: halve a range until it is narrower than 1e-12
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Cluster Nearby Readings

- **Difficulty:** Medium
- **Concepts:** numeric sort, tolerance on a gap, floating-point error
- **Problem description:** Readings close to each other belong to one event. Write `clusterReadings` so that it sorts a **copy** numerically (a plain `sort()` orders by text, so `100` would come before `9`) and starts a new cluster whenever a reading is more than `tolerance` above the previous one. Decimal error can turn a gap that "should be" `0.2` into `0.20000000000000004`, so allow a gap of up to `tolerance + 1e-9`.
- **Input:** `readings`, an array of finite numbers; `tolerance`, a positive number.
- **Output:** an array of clusters. Each cluster is an array in increasing order, and the clusters are in increasing order.
- **Constraints:** the input array must not change. An empty array gives `[]`.
- **Example:**

  ```text
  Input:  clusterReadings([10, 2, 3, 11, 2.05], 0.5)
  Output: [[2, 2.05], [3], [10], [11]]
  Input:  clusterReadings([100, 9, 10], 1)
  Output: [[9, 10], [100]]
  Input:  clusterReadings([0.1, 0.30000000000000004, 0.3], 1e-9)
  Output: [[0.1], [0.3, 0.30000000000000004]]
  Input:  clusterReadings([0.1, 0.30000000000000004], 0.2)
  Output: [[0.1, 0.30000000000000004]]
  ```

- **Explanation:** The sorted order in the second call is `[9, 10, 100]`: gaps of `1` (within the tolerance) and `90`. In the last call the gap `0.20000000000000004` is accepted thanks to the `1e-9` allowance.
- **Hints:**
  - **Hint 1:** Order the readings first, without changing the caller's array.
  - **Hint 2:** After sorting, compare each reading with the last reading of the cluster being built.
  - **Hint 3:** Sort a copy numerically. For each value: if there is no cluster yet, or it is too far above the latest cluster's last item, start a new cluster. Otherwise add it to the latest one.
- **Starter code:**

  ```js
  function clusterReadings(readings, tolerance) {
    // TODO: group the sorted readings into clusters whose neighbours are within tolerance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Depth of Nested Lists

- **Difficulty:** Medium
- **Concepts:** recursion, `typeof null`, arrays and records as containers
- **Problem description:** The **depth** of a value is how many levels of arrays or records sit inside each other. A number, text, boolean, `null` or `undefined` has depth `0`; an empty array or record has depth `1`; otherwise the depth is `1 +` the deepest child. Write `nestingDepth` using recursion. The trap is `null`: `typeof null` is `'object'`, so a check that stops at "is it an object?" goes on to call `Object.values(null)`, which throws a `TypeError`.
- **Input:** `value`: a primitive, `null`, `undefined`, or arrays and plain records nested to any depth (no value contains itself).
- **Output:** a whole number.
- **Constraints:** the structure is finite and has no cycles.
- **Example:**

  ```text
  Input:  nestingDepth(5)
  Output: 0
  Input:  nestingDepth(null)
  Output: 0
  Input:  nestingDepth([])
  Output: 1
  Input:  nestingDepth([1, [2, [3]]])
  Output: 3
  Input:  nestingDepth({ a: null, b: [1] })
  Output: 2
  ```

- **Explanation:** For `{ a: null, b: [1] }`: the record is depth 1 plus its deepest child. `null` has depth 0 and `[1]` has depth 1, so the answer is `1 + 1 = 2`.
- **Hints:**
  - **Hint 1:** Which values can hold other values? The rest are leaves with depth 0: that is the base case.
  - **Hint 2:** A container is an object that is not `null`. `Object.values(container)` lists the children of arrays and records alike.
  - **Hint 3:** Leaf: return 0. Container: find the largest depth among its children (start at 0) and add 1.
- **Starter code:**

  ```js
  function nestingDepth(value) {
    // TODO: 0 for leaves, otherwise 1 + the deepest child, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Reachable Numbers Worklist

- **Difficulty:** Medium
- **Concepts:** growing an array while walking it on purpose, `forEach` fixing its range, duplicates
- **Problem description:** From a number `x` you may move to `x + 3` or to `x * 2`. Write `reachableNumbers` so that it returns every number reachable from `start` that is at most `limit`, each **once**, in discovery order (try `x + 3` before `x * 2`), beginning with `start`. The list is a **worklist**: new numbers are added to the end while you walk it. A loop that re-reads `found.length` on every pass sees them; a `forEach` fixes its range at the start and misses them.
- **Input:** `start`, a whole number `>= 1`; `limit`, a whole number.
- **Output:** an array of whole numbers in discovery order, or `[]` when `start > limit`.
- **Constraints:** `1 <= start <= 1000` and `limit <= 1000`.
- **Example:**

  ```text
  Input:  reachableNumbers(1, 10)
  Output: [1, 4, 2, 7, 8, 5, 10]
  Input:  reachableNumbers(1, 1)
  Output: [1]
  Input:  reachableNumbers(5, 4)
  Output: []
  ```

- **Explanation:** From `1` you reach `4` and `2`; from `4`, `7` and `8`; from `2`, `5` (`4` repeats); from `7`, `10` (`14` is over the limit). Nothing new comes from `8`, `5` or `10`.
- **Hints:**
  - **Hint 1:** Think of a to-do list that you add to while you work through it.
  - **Hint 2:** Walk with an index that is compared with the list's length on every pass. Add a number only if it is within the limit and not already in the list.
  - **Hint 3:** Return `[]` when `start > limit`. Start the list with `start`. For each position, try the two moves and append the allowed new numbers.
- **Starter code:**

  ```js
  function reachableNumbers(start, limit) {
    // TODO: grow the list while walking it, without repeats
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Path Counts for Every Cell

- **Difficulty:** Medium
- **Concepts:** shared rows from `fill`, tables, building independent rows
- **Problem description:** A robot starts at the top-left cell of a grid and may only move right or down. Write `buildPathTable` so that it returns a table where `table[r][c]` is the number of different routes to cell `(r, c)`. The first row and column are all `1`; every other cell is the cell above plus the cell to its left. The trap: `new Array(rows).fill(new Array(columns).fill(1))` stores **one** row in every slot.
- **Input:** `rows` and `columns`, whole numbers with `1 <= rows, columns <= 10`.
- **Output:** a table with `rows` rows and `columns` columns.
- **Constraints:** every row must be its own array.
- **Example:**

  ```text
  Input:  buildPathTable(3, 3)
  Output: [[1, 1, 1], [1, 2, 3], [1, 3, 6]]
  Input:  buildPathTable(2, 2)
  Output: [[1, 1], [1, 2]]
  Input:  buildPathTable(1, 4)
  Output: [[1, 1, 1, 1]]
  ```

- **Explanation:** Cell `(1, 1)` is `1 + 1 = 2` and cell `(2, 2)` is `3 + 3 = 6`. With one shared row the answer would be `[[1, 3, 6], [1, 3, 6], [1, 3, 6]]`.
- **Hints:**
  - **Hint 1:** How many different row arrays does the table need? How many does `fill` create?
  - **Hint 2:** `Array.from({ length: rows }, () => new Array(columns).fill(1))` makes a fresh row of ones for each row.
  - **Hint 3:** Build separate rows of ones. For each cell that is not on the first row or column, set it to the cell above plus the cell to its left.
- **Starter code:**

  ```js
  function buildPathTable(rows, columns) {
    // TODO: return the table of route counts, with independent rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Tally Every Kind of Value

- **Difficulty:** Medium
- **Concepts:** `Map` keys versus object keys, `NaN` and `-0` as keys
- **Problem description:** Write `tallyValues` so that it returns `[value, count]` pairs for the distinct values, in the order they were first seen. Distinct means: `1` and `'1'` differ; all the `NaN` values are one value; `0` and `-0` are one value. A plain object as the tally fails (every key becomes text, so `1` and `'1'` merge), and so does an array with `indexOf` (it never finds `NaN`). A `Map` compares keys the way a `Set` does.
- **Input:** `values`, an array of numbers, texts, booleans, `null` and `undefined`.
- **Output:** an array of `[value, count]` pairs.
- **Constraints:** an empty array gives `[]`.
- **Example:**

  ```text
  Input:  tallyValues([1, '1', 1, NaN, NaN, 0, -0])
  Output: [[1, 2], ['1', 1], [NaN, 2], [0, 2]]
  Input:  tallyValues(['a', 'b', 'a'])
  Output: [['a', 2], ['b', 1]]
  Input:  tallyValues([])
  Output: []
  ```

- **Explanation:** The text `'1'` has its own entry, the two `NaN` values are counted together, and `0` and `-0` share an entry (a `Map` stores `-0` as `0`).
- **Hints:**
  - **Hint 1:** What happens to a key when you use it in an object, such as `counts[1]`?
  - **Hint 2:** A `Map` keeps `1` and `'1'` apart and treats `NaN` as equal to itself. `tally.get(value)` is `undefined` for a new value. `[...tally]` gives the pairs in insertion order.
  - **Hint 3:** For each value, set its entry to its old count (or 0) plus 1. Return the map spread into an array.
- **Starter code:**

  ```js
  function tallyValues(values) {
    // TODO: return [value, count] pairs in first-seen order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Modular Power Past the Safe Limit

- **Difficulty:** Medium
- **Concepts:** BigInt arithmetic, exact remainders, square-and-multiply
- **Problem description:** Write `modularPowerBig(base, exponent, modulus)` so that it returns `(base ** exponent) % modulus` for BigInts without building the huge power: take the remainder after **every** multiplication, and use **square-and-multiply** (an odd exponent puts one factor of `base` into the result; then square `base` and halve the exponent). With ordinary numbers the same loop breaks once `modulus * modulus` passes `2 ** 53`: for the common modulus `1000000007`, `2` to the power `1000000` comes out as `482067661` instead of `235042059`. BigInt division drops the fraction (`5n / 2n` is `2n`).
- **Input:** `base`, `exponent` and `modulus`, all BigInts, with `base >= 0n`, `exponent >= 0n` and `modulus >= 1n`.
- **Output:** a BigInt.
- **Constraints:** the loop must take about as many steps as the exponent has binary digits (about 20 steps for an exponent of one million).
- **Example:**

  ```text
  Input:  modularPowerBig(2n, 10n, 1000n)
  Output: 24n
  Input:  modularPowerBig(2n, 1000000n, 1000000007n)
  Output: 235042059n
  Input:  modularPowerBig(123456789n, 987654321n, 1000000007n)
  Output: 652541198n
  Input:  modularPowerBig(5n, 0n, 7n)
  Output: 1n
  Input:  modularPowerBig(7n, 128n, 1n)
  Output: 0n
  ```

- **Explanation:** `2 ** 10` is `1024`, and `1024 % 1000` is `24`. Anything modulo `1n` is `0n`, and a power with exponent `0n` is `1n` (reduced by the modulus).
- **Hints:**
  - **Hint 1:** `(a * b) % m` equals `((a % m) * (b % m)) % m`. What does that let you do after every multiplication?
  - **Hint 2:** Check whether the exponent is odd (`exponent % 2n === 1n`), then square the base and halve the exponent. BigInt division drops the fraction.
  - **Hint 3:** The result starts at `1n` (reduced by the modulus). While the exponent is above `0n`: if it is odd, multiply the result by the base; square the base; halve the exponent. Reduce every product by the modulus.
- **Starter code:**

  ```js
  function modularPowerBig(base, exponent, modulus) {
    // TODO: square-and-multiply with a remainder after every multiplication
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Parse a Row of Numbers

- **Difficulty:** Medium
- **Concepts:** `Number` versus `parseInt`, blank text, `trim`, `Number.isFinite`
- **Problem description:** A line of comma-separated cells such as `'3, 4.5 ,, x, 12px'` must become numbers. Traps: `Number('')` is `0` (a blank cell would look like a real zero), `parseInt('12px', 10)` is `12` (junk is accepted), and `.map(parseInt)` passes the index as the radix. Write `parseNumberRow` so that it returns `{ numbers, badPositions }`: the valid numbers in order, and the index of each bad cell. A cell is valid when its text, trimmed of spaces at both ends, is not empty and `Number(...)` of it is finite.
- **Input:** `line`, a string (possibly empty).
- **Output:** an object `{ numbers, badPositions }` of two arrays.
- **Constraints:** a line always has at least one cell, so `''` is one blank cell.
- **Example:**

  ```text
  Input:  parseNumberRow('3, 4.5 ,, x, 12px')
  Output: { numbers: [3, 4.5], badPositions: [2, 3, 4] }
  Input:  parseNumberRow('7')
  Output: { numbers: [7], badPositions: [] }
  Input:  parseNumberRow('')
  Output: { numbers: [], badPositions: [0] }
  Input:  parseNumberRow('0, -2')
  Output: { numbers: [0, -2], badPositions: [] }
  ```

- **Explanation:** The blank cell (position 2) and the cells with letters (positions 3 and 4) are bad. The real `0` in the last call is valid: a number must not be rejected just because it is falsy.
- **Hints:**
  - **Hint 1:** What does `Number('')` give? Check for blank text **before** converting.
  - **Hint 2:** `line.split(',')` gives the cells, and `trim()` removes the spaces around one. `Number('12px')` is `NaN`, and `Number.isFinite` rejects `NaN` and the infinities.
  - **Hint 3:** For each cell and its index: trim it; a blank cell is bad, otherwise convert it. A finite value goes to `numbers`; anything else puts the index into `badPositions`.
- **Starter code:**

  ```js
  function parseNumberRow(line) {
    // TODO: return { numbers, badPositions } for the comma-separated cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Two Prices That Hit the Budget

- **Difficulty:** Medium
- **Concepts:** tolerance in a search, nested loops, a first optimization
- **Problem description:** Write `findPricePair` so that it finds two items whose prices add up to `budget`. Scan the second item's position `j` from left to right and, for each `j`, the first item's position `i` from the left up to `j - 1`; return `[i, j]` for the first pair found, or `null`. Compare the sum with the budget using a tolerance of `1e-9`, because `0.1 + 0.2` is not exactly `0.3`.
- **Input:** `prices`, an array of finite numbers; `budget`, a finite number.
- **Output:** an array `[i, j]` with `i < j`, or `null`.
- **Constraints:** `0 <= prices.length <= 1000`. An item cannot be paired with itself.
- **Example:**

  ```text
  Input:  findPricePair([19.99, 5.01, 3], 25)
  Output: [0, 1]
  Input:  findPricePair([0.3, 0.1, 0.2], 0.3)
  Output: [1, 2]
  Input:  findPricePair([1, 2], 10)
  Output: null
  Input:  findPricePair([5], 5)
  Output: null
  ```

- **Explanation:** In the second call `0.3 + 0.1` and `0.3 + 0.2` miss the budget, and `0.1 + 0.2` is `0.30000000000000004`, within `1e-9` of `0.3`. An exact `===` check would answer `null`.
- **Hints:**
  - **Hint 1:** A pair needs two different positions. How can two loops visit every pair exactly once?
  - **Hint 2:** Let `j` run from `1` to the end and `i` from `0` up to `j - 1`. Compare `Math.abs(prices[i] + prices[j] - budget)` with `1e-9`.
  - **Hint 3:** For each `j`, for each earlier `i`: if the sum is within the tolerance of the budget, return `[i, j]`. After both loops, return `null`.
- **Starter code:**

  ```js
  function findPricePair(prices, budget) {
    // TODO: return [i, j] for the first pair that adds up to the budget, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Summarize Messy Readings

- **Difficulty:** Medium
- **Concepts:** a pipeline of safe habits: validation, `typeof`, `NaN`, falsy, `-0`, rounding
- **Problem description:** A sensor log mixes numbers, number-like texts and junk. Write `summarizeReadings` so that it returns `{ count, sum, average, min, max }` over the **valid** readings: finite numbers, and texts that are not blank (after `trim()`) and convert to a finite number. Ignore everything else: `null`, `undefined`, `NaN`, the infinities, blank texts, `'n/a'`, and also booleans and arrays (`Number(true)` is `1` and `Number([7])` is `7`). Round `sum` and `average` to 6 decimal places, ties away from zero. `min` and `max` are returned as read, but never as `-0`. With no valid reading the answer is `{ count: 0, sum: 0, average: null, min: null, max: null }`.
- **Input:** `readings`, an array of any values.
- **Output:** an object `{ count, sum, average, min, max }`.
- **Constraints:** a reading of `0` or `'0'` is valid.
- **Example:**

  ```text
  Input:  summarizeReadings([0.1, 0.2, '0.3', null, 'n/a', '', NaN, undefined, -0, '0'])
  Output: { count: 5, sum: 0.6, average: 0.12, min: 0, max: 0.3 }
  Input:  summarizeReadings(['10', 4, '  2.5  ', true, [7]])
  Output: { count: 3, sum: 16.5, average: 5.5, min: 2.5, max: 10 }
  Input:  summarizeReadings([null, '', 'n/a'])
  Output: { count: 0, sum: 0, average: null, min: null, max: null }
  ```

- **Explanation:** The valid readings are `0.1`, `0.2`, `0.3` (from the text), `-0` and `0`. The raw sum `0.6000000000000001` rounds to `0.6`, the raw average `0.12000000000000002` to `0.12`, and the smallest reading `-0` is reported as `0`.
- **Hints:**
  - **Hint 1:** Decide what "valid" means first. A helper that turns one reading into a number or `null` keeps the loop short.
  - **Hint 2:** Only numbers and texts may be converted, and a text must be non-empty after `trim()`. Skip a reading with `=== null`, not a falsy test: a real `0` is valid.
  - **Hint 3:** Track `count`, `total`, `min` and `max`, and update them for each valid value. Then round the sum and the average, and turn a zero `min` or `max` into a plain `0`.
- **Starter code:**

  ```js
  function summarizeReadings(readings) {
    // TODO: validate, count, sum, average, min and max, with every trap handled
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write a numeric sort and explain what the default `sort()` does with numbers.
- [ ] I can compare decimals with a tolerance and handle money in whole cents.
- [ ] I can test for `NaN` and `-0` correctly, and I know which array tools can and cannot find `NaN`.
- [ ] I can use BigInt for exact integers, and say what it refuses to mix with.
- [ ] I can parse text safely and round negative numbers by a rule I choose.
- [ ] I can build arrays and tables with no holes and no shared rows.
- [ ] I can change an array during a loop without skipping items or looping forever.
- [ ] I can choose between `||` and `??`, and write a check that handles `null` and arrays.
- [ ] I can write a test that exposes the trap my function avoids.

## Solutions and Explanations

### Solution 01: Does the Default Sort Agree?

```js
const assert = require('node:assert/strict');

function defaultSortAgrees(numbers) {
  const asText = [...numbers].sort();
  const asNumbers = [...numbers].sort((a, b) => a - b);
  for (let i = 0; i < numbers.length; i += 1) {
    if (asText[i] !== asNumbers[i]) {
      return false;
    }
  }
  return true;
}

assert.equal(defaultSortAgrees([1, 2, 3]), true);
assert.equal(defaultSortAgrees([10, 9, 1]), false);
assert.equal(defaultSortAgrees([]), true); // edge case: nothing can disagree
assert.equal(defaultSortAgrees([-1, -2]), false); // additional test: as text '-1' comes before '-2'
const original = [10, 9, 1];
defaultSortAgrees(original);
assert.deepEqual(original, [10, 9, 1]); // the input was copied, not sorted
assert.deepEqual([10, 9, 1].sort(), [1, 10, 9]); // the trap itself
console.log('Solution 01: all tests passed');
```

**Approach:** Two copies keep the caller's array in its original order. One copy is sorted the dangerous way (no comparator, so text order) and one the safe way (numeric comparator). If any position holds different numbers, the plain `sort()` would have produced a wrong order for this input.

**Dry run (call `defaultSortAgrees([10, 9, 1])`):**

| Step | `i` | `asText` | `asNumbers` | Compare | Result |
|---|---|---|---|---|---|
| after the two sorts | | `[1, 10, 9]` | `[1, 9, 10]` | | |
| i = 0 | 0 | 1 | 1 | `1 !== 1` is false | keep going |
| i = 1 | 1 | 10 | 9 | `10 !== 9` is true | `return false` |

**Time complexity:** O(n log n), where n is the number of items: the two sorts dominate, and the comparison walk is O(n).

**Space complexity:** O(n) auxiliary for the two copies.

**Edge cases:** An empty array and a one-item array always agree. Negative numbers disagree even when you might expect otherwise: as text `'-1'` comes before `'-2'`, but numerically `-2` comes first.

**Additional test:** `defaultSortAgrees([-1, -2])` returns `false` (also asserted in the code above).

### Solution 02: Count the Exact Matches

```js
const assert = require('node:assert/strict');

function countExactMatches(values, target) {
  let count = 0;
  for (const value of values) {
    if (value === target) {
      count += 1;
    }
  }
  return count;
}

// Demonstration only, never copy this: == converts types before it compares.
function countLooseMatches(values, target) {
  let count = 0;
  for (const value of values) {
    if (value == target) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countExactMatches([1, '1', 1, true, '1'], 1), 2);
assert.equal(countExactMatches([1, '1', 1, true, '1'], '1'), 2);
assert.equal(countExactMatches([0, '', false, null], 0), 1);
assert.equal(countExactMatches([], 5), 0); // edge case: nothing to count
assert.equal(countLooseMatches([1, '1', 1, true, '1'], 1), 5); // the trap: all five "match"
assert.equal(countLooseMatches([0, '', false, null], 0), 3); // additional test: '' and false match 0 too
console.log('Solution 02: all tests passed');
```

**Approach:** `===` never converts: the types must match as well as the values. So the text `'1'` and `true` are not counted when the target is the number `1`. The loop adds 1 to a counter for each strict match. The `countLooseMatches` function is only there so the test can show what the trap would have counted.

**Dry run (call `countExactMatches([1, '1', true], 1)`):**

| Step | `value` | `value === 1` | `count` |
|---|---|---|---|
| start | | | 0 |
| 1 | `1` | true | 1 |
| 2 | `'1'` | false (different type) | 1 |
| 3 | `true` | false (different type) | 1 |

**Time complexity:** O(n), where n is the number of items: one comparison each.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** An empty array gives 0. `null` is strictly equal only to `null`. If `target` were `NaN` the answer would always be 0, which is why the constraints exclude it.

**Additional test:** `countLooseMatches([0, '', false, null], 0)` is `3`, while the strict count is `1` (also asserted in the code above).

### Solution 03: Does the Total Match?

```js
const assert = require('node:assert/strict');

function totalMatches(prices, expectedTotal) {
  let total = 0;
  for (const price of prices) {
    total += price;
  }
  return Math.abs(total - expectedTotal) < 1e-9;
}

assert.equal(totalMatches([0.1, 0.2], 0.3), true);
assert.equal(totalMatches([0.1, 0.2, 0.3], 0.6), true);
assert.equal(totalMatches([0.1, 0.2], 0.4), false);
assert.equal(totalMatches([], 0), true); // edge case: an empty list sums to 0
assert.equal(totalMatches([1.1, 2.2], 3.3), true); // additional test
assert.notEqual(1.1 + 2.2, 3.3); // the trap: an exact comparison fails
assert.notEqual(0.1 + 0.2, 0.3);
console.log('Solution 03: all tests passed');
```

**Approach:** Each decimal is stored as the nearest binary fraction, so sums pick up tiny errors in the last digits. Instead of asking "are the numbers identical?", the function asks "is the gap between them smaller than a billionth?". `Math.abs` turns the gap into a positive number, whichever side is larger.

**Dry run (call `totalMatches([0.1, 0.2], 0.3)`):**

| Step | `price` | `total` | Note |
|---|---|---|---|
| start | | 0 | |
| 1 | 0.1 | 0.1 | |
| 2 | 0.2 | 0.30000000000000004 | stored value of `0.1 + 0.2` |
| compare | | | `Math.abs(0.30000000000000004 - 0.3)` is about `5.5e-17`, which is less than `1e-9`: `true` |

**Time complexity:** O(n), where n is the number of prices.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list totals 0. A tolerance of `1e-9` suits prices of ordinary size; for very large totals use a relative tolerance (Problem 24).

**Additional test:** `totalMatches([1.1, 2.2], 3.3)` is `true`, although `1.1 + 2.2 === 3.3` is `false` (also asserted in the code above).

### Solution 04: Where Is the NaN?

```js
const assert = require('node:assert/strict');

function positionOfNaN(values) {
  for (let index = 0; index < values.length; index += 1) {
    if (Number.isNaN(values[index])) {
      return index;
    }
  }
  return -1;
}

assert.equal(positionOfNaN([4, NaN, 7]), 1);
assert.equal(positionOfNaN([1, 2, 3]), -1);
assert.equal(positionOfNaN(['hello', NaN]), 1); // the text is not a NaN
assert.equal(positionOfNaN([]), -1); // edge case
assert.equal(positionOfNaN([NaN, NaN]), 0); // additional test: the first one wins
assert.equal([NaN].indexOf(NaN), -1); // the trap: indexOf compares with ===
assert.equal(isNaN('hello'), true); // the global isNaN converts first, so it is not a safe test
console.log('Solution 04: all tests passed');
```

**Approach:** `Number.isNaN(x)` asks "is this value the number `NaN`?" and does not convert anything. It is the only test that is `true` for `NaN` and `false` for everything else. A plain loop returns the first index where it is true, and `-1` when the loop finishes.

**Dry run (call `positionOfNaN(['hello', NaN])`):**

| Step | `index` | `values[index]` | `Number.isNaN(...)` | Action |
|---|---|---|---|---|
| 1 | 0 | `'hello'` | false | continue |
| 2 | 1 | `NaN` | true | `return 1` |

**Time complexity:** O(n), where n is the number of items; the loop stops at the first `NaN`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array: `-1`. `undefined`, `null` and `''` are not `NaN`. Note that `includes(NaN)` can answer "is there one?" but cannot tell you where.

**Additional test:** `positionOfNaN([NaN, NaN])` returns `0` (also asserted in the code above).

### Solution 05: Factorial Beyond the Limit

```js
const assert = require('node:assert/strict');

function exactFactorial(n) {
  let result = 1n;
  for (let i = 2; i <= n; i += 1) {
    result = result * BigInt(i);
  }
  return result;
}

// Demonstration only: the same loop with ordinary numbers.
function numberFactorial(n) {
  let result = 1;
  for (let i = 2; i <= n; i += 1) {
    result = result * i;
  }
  return result;
}

assert.equal(exactFactorial(5), 120n);
assert.equal(exactFactorial(0), 1n); // edge case: the loop never runs
assert.equal(exactFactorial(25), 15511210043330985984000000n);
assert.equal(exactFactorial(20), 2432902008176640000n); // additional test
assert.equal(Number.isSafeInteger(numberFactorial(20)), false); // the trap: past the safe limit
assert.notEqual(BigInt(numberFactorial(25)), exactFactorial(25)); // and the digits are wrong
assert.throws(() => 2n * 3, TypeError); // BigInt and number do not mix
console.log('Solution 05: all tests passed');
```

**Approach:** A BigInt stores every digit, however many there are. The running product starts as `1n`. Each loop counter is an ordinary number, so `BigInt(i)` converts it before the multiplication, because `2n * 3` is a `TypeError`. The loop starts at 2 because multiplying by 1 changes nothing.

**Dry run (call `exactFactorial(5)`):**

| Step | `i` | `BigInt(i)` | `result` |
|---|---|---|---|
| start | | | `1n` |
| 1 | 2 | `2n` | `2n` |
| 2 | 3 | `3n` | `6n` |
| 3 | 4 | `4n` | `24n` |
| 4 | 5 | `5n` | `120n` |

**Time complexity:** O(n) multiplications, where n is the input. Each multiplication handles a longer number as the result grows, so the real running time is higher than n steps.

**Space complexity:** O(1) auxiliary besides the result, which itself has about n log n digits' worth of storage.

**Edge cases:** `exactFactorial(0)` and `exactFactorial(1)` return `1n`. Printing a BigInt with `console.log` shows `120n`; `String(120n)` gives `'120'`.

**Additional test:** `exactFactorial(20)` is `2432902008176640000n` (also asserted in the code above).

### Solution 06: Digits of a Number Text

```js
const assert = require('node:assert/strict');

function digitsOfText(text) {
  const digits = [];
  for (const character of text) {
    digits.push(parseInt(character, 10));
  }
  return digits;
}

assert.deepEqual(digitsOfText('2024'), [2, 0, 2, 4]);
assert.deepEqual(digitsOfText('007'), [0, 0, 7]);
assert.deepEqual(digitsOfText(''), []); // edge case: no characters
assert.deepEqual(digitsOfText('9'), [9]); // additional test
assert.deepEqual('2024'.split('').map(parseInt), [2, NaN, NaN, NaN]); // the trap: the index became the radix
console.log('Solution 06: all tests passed');
```

**Approach:** A loop calls `parseInt` itself, so the second argument is always the radix `10` that we chose, and no index is passed. `for...of` over a string visits one character at a time.

**Dry run (call `digitsOfText('2024')`):**

| Step | `character` | `parseInt(character, 10)` | `digits` |
|---|---|---|---|
| start | | | `[]` |
| 1 | `'2'` | 2 | `[2]` |
| 2 | `'0'` | 0 | `[2, 0]` |
| 3 | `'2'` | 2 | `[2, 0, 2]` |
| 4 | `'4'` | 4 | `[2, 0, 2, 4]` |

**Time complexity:** O(n), where n is the length of `text`.

**Space complexity:** O(n) for the result (O(1) beyond the output).

**Edge cases:** An empty text gives `[]`. `'007'` keeps its leading zeros as separate `0` digits.

**Additional test:** `digitsOfText('9')` returns `[9]` (also asserted in the code above).

#### Improved approach: `map` with an arrow function

```js
const assert = require('node:assert/strict');

function digitsOfTextMap(text) {
  return text.split('').map((character) => parseInt(character, 10));
}

assert.deepEqual(digitsOfTextMap('2024'), [2, 0, 2, 4]);
assert.deepEqual(digitsOfTextMap('007'), [0, 0, 7]);
assert.deepEqual(digitsOfTextMap(''), []);
console.log('Solution 06 (map version): all tests passed');
```

**Trade-offs:** The arrow function accepts only the item, so the index never reaches `parseInt`. It is shorter, with the same O(n) time and O(n) space (`split` builds an extra array of one-character texts).

### Solution 07: Zeros That Really Exist

```js
const assert = require('node:assert/strict');

function makeZeroList(count) {
  const zeros = [];
  for (let i = 0; i < count; i += 1) {
    zeros.push(0);
  }
  return zeros;
}

assert.deepEqual(makeZeroList(3), [0, 0, 0]);
assert.deepEqual(makeZeroList(0), []);
assert.deepEqual(makeZeroList(1), [0]);
assert.equal(0 in makeZeroList(3), true); // additional test: the slots hold real items
const holes = new Array(3).map(() => 0);
assert.equal(holes.length, 3); // the trap: the length says 3...
assert.equal(0 in holes, false); // ...but there are no items
console.log('Solution 07: all tests passed');
```

**Approach:** `push` adds a real item at the end, so after `count` pushes every slot holds a zero. `new Array(count)` would only reserve length: `map` visits items, and a hole is not an item.

**Dry run (call `makeZeroList(3)`):**

| Step | `i` | `zeros` |
|---|---|---|
| start | | `[]` |
| 1 | 0 | `[0]` |
| 2 | 1 | `[0, 0]` |
| 3 | 2 | `[0, 0, 0]` |
| end | 3 | the test `3 < 3` fails; return |

**Time complexity:** O(n), where n is `count`.

**Space complexity:** O(n) for the returned array (O(1) beyond the output).

**Edge cases:** `count = 0` returns a new empty array. `new Array(count).fill(0)` is an equally safe alternative, because `fill` writes into every slot, holes included.

**Additional test:** `0 in makeZeroList(3)` is `true`, while `0 in new Array(3).map(() => 0)` is `false` (both asserted above).

### Solution 08: Add Up the Positions of Evens

```js
const assert = require('node:assert/strict');

function sumPositionsOfEvens(values) {
  let total = 0;
  for (let i = 0; i < values.length; i += 1) {
    if (values[i] % 2 === 0) {
      total += i;
    }
  }
  return total;
}

// Demonstration only, never copy this: for...in hands back the positions as text.
function sumPositionsWithForIn(values) {
  let total = 0;
  for (const index in values) {
    if (values[index] % 2 === 0) {
      total += index;
    }
  }
  return total;
}

assert.equal(sumPositionsOfEvens([5, 8, 2, 7, 4]), 7);
assert.equal(sumPositionsOfEvens([1, 3]), 0);
assert.equal(sumPositionsOfEvens([]), 0);
assert.equal(sumPositionsOfEvens([-4, 6]), 1); // additional test: -4 % 2 is -0, which === 0
assert.equal(sumPositionsWithForIn([5, 8, 2, 7, 4]), '0124'); // the trap: a text, not 7
console.log('Solution 08: all tests passed');
```

**Approach:** `let i` in a classic `for` loop is a real number, so `total += i` adds. `for...in` would give `'1'`, then `'2'`, then `'4'`, and `0 + '1'` is the text `'01'`. Checking `values[i] % 2 === 0` also works for negative evens, because `-4 % 2` is `-0` and `-0 === 0` is `true`.

**Dry run (call `sumPositionsOfEvens([5, 8, 2, 7, 4])`):**

| Step | `i` | `values[i]` | even? | `total` |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | 5 | no | 0 |
| 2 | 1 | 8 | yes | 1 |
| 3 | 2 | 2 | yes | 3 |
| 4 | 3 | 7 | no | 3 |
| 5 | 4 | 4 | yes | 7 |

**Time complexity:** O(n), where n is the length of `values`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array: `0`. An even number at position 0 adds nothing but is still found. Odd negatives such as `-3 % 2` give `-1`, not `0`, so they are correctly skipped.

**Additional test:** `sumPositionsOfEvens([-4, 6])` returns `1` (also asserted in the code above).

### Solution 09: Independent Score Cards

```js
const assert = require('node:assert/strict');

function makeScoreCards(count) {
  const cards = [];
  for (let i = 0; i < count; i += 1) {
    cards.push({ points: 0 }); // the literal runs again on every pass: a new object each time
  }
  return cards;
}

assert.deepEqual(makeScoreCards(2), [{ points: 0 }, { points: 0 }]);
assert.deepEqual(makeScoreCards(0), []);
const cards = makeScoreCards(3);
cards[0].points = 5;
assert.equal(cards[1].points, 0); // additional test: the other cards are unaffected
assert.equal(new Set(cards).size, 3); // three different objects
const shared = new Array(3).fill({ points: 0 });
shared[0].points = 5;
assert.equal(shared[1].points, 5); // the trap: fill stored one object three times
console.log('Solution 09: all tests passed');
```

**Approach:** `fill(value)` receives **one** value and copies the reference to every slot. An object literal inside the loop body is evaluated again on every pass, so each pass creates a separate object. `new Set(cards).size` counts distinct objects, which makes a handy independence check.

**Dry run (call `makeScoreCards(2)`):** `@1` and `@2` are shelf addresses.

| Step | `i` | `cards` | Objects on the shelf |
|---|---|---|---|
| start | | `[]` | none |
| 1 | 0 | `[-> @1]` | `@1 { points: 0 }` |
| 2 | 1 | `[-> @1, -> @2]` | `@1 { points: 0 }`, `@2 { points: 0 }` |

**Time complexity:** O(n), where n is `count`.

**Space complexity:** O(n) for the n objects returned.

**Edge cases:** `count = 0` returns an empty array. `Array.from({ length: count }, () => ({ points: 0 }))` is an equally safe one-liner: the arrow function runs once per slot.

**Additional test:** after `cards[0].points = 5`, `cards[1].points` is still `0` (also asserted in the code above).

### Solution 10: Found at Index Zero

```js
const assert = require('node:assert/strict');

function isListed(list, target) {
  return list.indexOf(target) !== -1;
}

assert.equal(isListed(['a', 'b'], 'a'), true);
assert.equal(isListed(['a', 'b'], 'z'), false);
assert.equal(isListed([], 'a'), false); // edge case
assert.equal(isListed(['x', 'y', 'z'], 'z'), true); // additional test: the last position
assert.equal(Boolean(['a', 'b'].indexOf('a')), false); // the trap: found at 0 looks like "no"
assert.equal(Boolean(['a', 'b'].indexOf('z')), true); // the trap: -1 looks like "yes"
console.log('Solution 10: all tests passed');
```

**Approach:** `indexOf` answers with a position, not a yes or no. The only number that means "missing" is `-1`, so the code compares with `-1` explicitly and never lets the number be treated as true or false.

**Dry run (call `isListed(['a', 'b'], 'a')`):**

| Step | What happens | Value |
|---|---|---|
| 1 | `list.indexOf('a')` finds `'a'` at the first slot | `0` |
| 2 | `0 !== -1` | `true` |
| 3 | `return true` | the bare number `0` was never used as a condition |

**Time complexity:** O(n), where n is the length of `list`: `indexOf` scans until it finds a match.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `false`. For `NaN` this would fail, because `indexOf` cannot find it, which is why the constraints say strings; `includes` is the tool that can find `NaN` (see Problem 04).

**Additional test:** `isListed(['x', 'y', 'z'], 'z')` returns `true` (also asserted in the code above).

### Solution 11: Is It a Plain Record?

```js
const assert = require('node:assert/strict');

function isPlainRecord(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

assert.equal(isPlainRecord({ name: 'Ana' }), true);
assert.equal(isPlainRecord(null), false);
assert.equal(isPlainRecord([1, 2]), false);
assert.equal(isPlainRecord('text'), false);
assert.equal(isPlainRecord({}), true); // edge case: an empty record is still a record
assert.equal(isPlainRecord(undefined), false); // additional test
assert.equal(typeof null, 'object'); // the traps: typeof lets null and arrays through
assert.equal(typeof [], 'object');
console.log('Solution 11: all tests passed');
```

**Approach:** The `typeof` test keeps all objects, `value !== null` removes the one that `typeof` mislabels, and `!Array.isArray(value)` removes arrays. The `&&` chain also protects the later checks: for a string, `typeof value === 'object'` is already `false`, so the rest never runs.

**Dry run (call `isPlainRecord(null)`):**

| Step | Check | Result |
|---|---|---|
| 1 | `typeof null === 'object'` | true (the quirk) |
| 2 | `null !== null` | false, so `&&` stops here |
| 3 | the function returns | `false` |

**Time complexity:** O(1): three constant-time checks.

**Space complexity:** O(1).

**Edge cases:** `undefined` has `typeof` `'undefined'`, so it fails the first check. Functions have `typeof` `'function'` and also fail it.

**Additional test:** `isPlainRecord(undefined)` returns `false` (also asserted in the code above).

### Solution 12: Predict What the Closures See

```js
const assert = require('node:assert/strict');

function compareLoopBindings(count) {
  const varFunctions = [];
  for (var counter = 0; counter < count; counter += 1) {
    // var on purpose: this is the trap being demonstrated
    varFunctions.push(() => counter);
  }
  const letFunctions = [];
  for (let step = 0; step < count; step += 1) {
    letFunctions.push(() => step);
  }
  return {
    withVar: varFunctions.map((fn) => fn()),
    withLet: letFunctions.map((fn) => fn()),
  };
}

assert.deepEqual(compareLoopBindings(3), { withVar: [3, 3, 3], withLet: [0, 1, 2] });
assert.deepEqual(compareLoopBindings(1), { withVar: [1], withLet: [0] });
assert.deepEqual(compareLoopBindings(0), { withVar: [], withLet: [] }); // edge case: no functions
assert.deepEqual(compareLoopBindings(2).withVar, [2, 2]); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The functions are created inside the loops but called only afterwards. `var counter` is one variable for the whole function, so all `count` arrow functions read it after the loop left it at `count`. `let step` makes a new variable on every pass, so each arrow function keeps its own value.

**Dry run (call `compareLoopBindings(2)`):**

| Step | `counter` (one shared variable) | `step` of each pass | Functions made |
|---|---|---|---|
| var pass 1 | 0 | | 1 function reading `counter` |
| var pass 2 | 1 | | 2 functions reading `counter` |
| var loop ends | 2 | | |
| let pass 1 | | `step` #1 = 0 | 1 function reading its own `step` |
| let pass 2 | | `step` #2 = 1 | 2 functions, each with its own `step` |
| calls | `counter` is 2 for both | 0 and 1 | `withVar` = `[2, 2]`, `withLet` = `[0, 1]` |

**Time complexity:** O(n), where n is `count`: two loops and two `map` calls.

**Space complexity:** O(n) for the function lists and the results.

**Edge cases:** With `count = 0` the loops never run and both lists are empty. In real code, use `let` or `const`, never `var`.

**Additional test:** `compareLoopBindings(2).withVar` is `[2, 2]` (also asserted in the code above).

### Solution 13: Largest Among Number Texts

```js
const assert = require('node:assert/strict');

function largestNumberText(texts) {
  let best = texts[0];
  for (const text of texts) {
    if (Number(text) > Number(best)) {
      best = text;
    }
  }
  return best;
}

assert.equal(largestNumberText(['9', '10', '2']), '10');
assert.equal(largestNumberText(['-3', '-20']), '-3');
assert.equal(largestNumberText(['007', '7']), '007'); // a tie keeps the first
assert.equal(largestNumberText(['5']), '5'); // edge case: one text
assert.equal(largestNumberText(['2.5', '10']), '10'); // additional test: decimals work too
const textOrder = ['9', '10', '2'].reduce((a, b) => (a > b ? a : b));
assert.equal(textOrder, '9'); // the trap: comparing the texts directly
console.log('Solution 13: all tests passed');
```

**Approach:** Texts compare by characters, numbers compare by size, so the code converts both sides with `Number(...)` inside the comparison but keeps and returns the **text**. The strict `>` means that on a tie the earlier text stays.

**Dry run (call `largestNumberText(['9', '10', '2'])`):**

| Step | `text` | `Number(text) > Number(best)` | `best` |
|---|---|---|---|
| start | | | `'9'` |
| 1 | `'9'` | `9 > 9` false | `'9'` |
| 2 | `'10'` | `10 > 9` true | `'10'` |
| 3 | `'2'` | `2 > 10` false | `'10'` |

**Time complexity:** O(n), where n is the number of texts (each conversion works on a short text).

**Space complexity:** O(1) auxiliary.

**Edge cases:** One text returns itself. Texts with the same number (`'007'` and `'7'`) keep the first. A text that is not a number would become `NaN`, and every comparison with `NaN` is `false`; the constraints rule that out.

**Additional test:** `largestNumberText(['2.5', '10'])` returns `'10'` (also asserted in the code above).

### Solution 14: No Minus Zero in the Report

```js
const assert = require('node:assert/strict');

function scrubNegativeZero(number) {
  if (number === 0) {
    return 0; // both 0 and -0 pass this test; the literal 0 is the plain zero
  }
  return number;
}

assert.equal(scrubNegativeZero(-0), 0); // strict assert.equal uses Object.is, so this proves the zero is plain
assert.equal(scrubNegativeZero(5), 5);
assert.equal(scrubNegativeZero(Math.round(-0.4)), 0);
assert.equal(scrubNegativeZero(-3), -3); // additional test
assert.equal(Number.isNaN(scrubNegativeZero(NaN)), true); // edge case: NaN passes through
assert.equal(Object.is(Math.round(-0.4), -0), true); // the trap: Math.round returns -0 here
assert.throws(() => assert.equal(Math.round(-0.4), 0)); // and strict equal can tell
console.log('Solution 14: all tests passed');
```

**Approach:** `-0 === 0` is `true`, so one comparison catches both zeros, and returning the literal `0` replaces either of them with the plain zero. Every other number (including `NaN`, which is never `=== 0`) is returned unchanged.

**Dry run (call `scrubNegativeZero(-0)`):**

| Step | What happens | Value |
|---|---|---|
| 1 | the call receives `-0` (for example from `Math.round(-0.4)`) | `number` is `-0` |
| 2 | `number === 0` | `true` |
| 3 | `return 0` | `0` (plain zero) |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** `NaN` is not `=== 0` and comes back as `NaN`. The infinities are returned unchanged. A plain `0` is replaced by an identical `0`.

**Additional test:** `scrubNegativeZero(-3)` returns `-3` (also asserted in the code above).

### Solution 15: Rounding Half Away From Zero

```js
const assert = require('node:assert/strict');

function roundHalfAway(value) {
  if (value <= 0) {
    // work on the size, then take it away from 0: 0 - 0 is a plain zero, unlike -0
    return 0 - Math.round(0 - value);
  }
  return Math.round(value);
}

assert.equal(roundHalfAway(2.5), 3);
assert.equal(roundHalfAway(-2.5), -3);
assert.equal(roundHalfAway(-2.4), -2);
assert.equal(roundHalfAway(-0.4), 0); // a plain zero: strict assert.equal rejects -0
assert.equal(roundHalfAway(-0.5), -1); // additional test: a tie just below zero
assert.equal(roundHalfAway(0), 0); // edge case
assert.equal(Math.round(-2.5), -2); // the trap: ties go toward positive infinity
console.log('Solution 15: all tests passed');
```

**Approach:** For positive numbers `Math.round` is already "ties go up, which is away from zero". For zero and negative numbers, the code rounds the size (`0 - value` is positive) and subtracts that from `0`. Writing `-Math.round(...)` would turn a rounded `0` into `-0`; `0 - 0` is a plain `0`.

**Dry run (call `roundHalfAway(-2.5)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `value <= 0` | true |
| 2 | `0 - value` | `2.5` |
| 3 | `Math.round(2.5)` | `3` |
| 4 | `0 - 3` | `-3` |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** `-0.4` gives `0` and `-0.5` gives `-1`. Input `-0` also gives a plain `0`, because it goes through the `0 - ...` branch.

**Additional test:** `roundHalfAway(-0.5)` returns `-1` (also asserted in the code above).

### Solution 16: Double the List in Place

```js
const assert = require('node:assert/strict');

function doubleListInPlace(items) {
  const originalLength = items.length; // remembered, because items.length will keep growing
  for (let i = 0; i < originalLength; i += 1) {
    items.push(items[i]);
  }
}

// Demonstration only: for...of sees the items added during the loop. A cap stops the test.
function countVisitsWhileGrowing(items, cap) {
  let visits = 0;
  for (const item of items) {
    items.push(item);
    visits += 1;
    if (visits === cap) {
      break;
    }
  }
  return visits;
}

const numbers = [1, 2, 3];
doubleListInPlace(numbers);
assert.deepEqual(numbers, [1, 2, 3, 1, 2, 3]);
const letters = ['a'];
doubleListInPlace(letters);
assert.deepEqual(letters, ['a', 'a']);
const empty = [];
doubleListInPlace(empty);
assert.deepEqual(empty, []); // edge case
assert.equal(countVisitsWhileGrowing([1, 2], 10), 10); // the trap: 2 items, yet 10 visits and no end
const grown = [1, 2];
let forEachVisits = 0;
grown.forEach((item) => {
  grown.push(item);
  forEachVisits += 1;
});
assert.equal(forEachVisits, 2); // additional test: forEach fixes its range at the start
console.log('Solution 16: all tests passed');
```

**Approach:** The loop bound is read **once**, into `originalLength`, so the growing array cannot extend the loop. Index `i` always refers to an original item, because new items are only added after position `originalLength - 1`.

**Dry run (call `doubleListInPlace([1, 2])`):**

| Step | `i` | `items[i]` | `items` after the push |
|---|---|---|---|
| start | | | `[1, 2]` (`originalLength` is 2) |
| 1 | 0 | 1 | `[1, 2, 1]` |
| 2 | 1 | 2 | `[1, 2, 1, 2]` |
| end | 2 | | `2 < 2` is false |

**Time complexity:** O(n), where n is the starting length: n pushes.

**Space complexity:** O(n) extra slots added to the caller's array (O(1) auxiliary).

**Edge cases:** An empty array stays empty. The function returns `undefined`: it changes its argument and returns nothing, which matches its name.

**Additional test:** `forEach` visits only the 2 original items even though it pushes (also asserted in the code above).

### Solution 17: Whole Part of a Tiny Number

```js
const assert = require('node:assert/strict');

function wholePartOf(value) {
  const whole = Math.trunc(value);
  if (whole === 0) {
    return 0; // Math.trunc(-0.5) is -0; hand back a plain zero
  }
  return whole;
}

assert.equal(wholePartOf(12.9), 12);
assert.equal(wholePartOf(-12.9), -12);
assert.equal(wholePartOf(1e-7), 0);
assert.equal(wholePartOf(-0.5), 0); // a plain zero: strict assert.equal rejects -0
assert.equal(wholePartOf(1e21), 1e21); // additional test: huge numbers keep their size
assert.equal(parseInt(1e-7), 1); // the trap: parseInt reads the text '1e-7'
assert.equal(parseInt(1e21), 1); // and '1e+21'
assert.equal(Object.is(Math.trunc(-0.5), -0), true);
console.log('Solution 17: all tests passed');
```

**Approach:** `Math.trunc` works on the number itself and drops the fraction toward zero, so no text is involved. It can return `-0` for a small negative number, so a final check replaces any zero by the plain literal `0`.

**Dry run (call `wholePartOf(-0.5)`):**

| Step | What happens | Value |
|---|---|---|
| 1 | `Math.trunc(-0.5)` | `-0` stored in `whole` |
| 2 | `whole === 0` | `true`, because `-0 === 0` |
| 3 | `return 0` | the plain zero |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** Numbers with a fraction below 1 give 0. Numbers at or above `1e21` already have no fraction, and `Math.trunc` returns them as they are.

**Additional test:** `wholePartOf(1e21)` is `1e21`, while `parseInt(1e21)` is `1` (both asserted in the code above).

### Solution 18: First Missing Entry

```js
const assert = require('node:assert/strict');

function firstMissingIndex(values) {
  for (let index = 0; index < values.length; index += 1) {
    if (values[index] === null || values[index] === undefined) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstMissingIndex([0, '', false, NaN, null]), 4);
assert.equal(firstMissingIndex([1, undefined, 3]), 1);
assert.equal(firstMissingIndex([0, 1]), -1);
assert.equal(firstMissingIndex([]), -1); // edge case
assert.equal(firstMissingIndex([null]), 0); // additional test
assert.equal([0, 1].findIndex((value) => !value), 0); // the trap: a real 0 looks "missing"
console.log('Solution 18: all tests passed');
```

**Approach:** "Missing" has a precise meaning (`null` or `undefined`), so the code tests for exactly those two values with `===`. Every other falsy value passes the test and is treated as a real answer. (The short form `value == null` means the same thing, but this course keeps `==` out of solutions.)

**Dry run (call `firstMissingIndex([0, '', null])`):**

| Step | `index` | `values[index]` | `=== null` or `=== undefined` | Action |
|---|---|---|---|---|
| 1 | 0 | `0` | false | continue |
| 2 | 1 | `''` | false | continue |
| 3 | 2 | `null` | true | `return 2` |

**Time complexity:** O(n), where n is the length of `values`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array: `-1`. `NaN` is a real value and is not missing. A hole in the array reads as `undefined`, so it counts as missing here.

**Additional test:** `firstMissingIndex([null])` returns `0` (also asserted in the code above).

### Solution 19: Count the Empty Slots

```js
const assert = require('node:assert/strict');

function countEmptySlots(list) {
  let holes = 0;
  for (let index = 0; index < list.length; index += 1) {
    if (!(index in list)) {
      holes += 1;
    }
  }
  return holes;
}

assert.equal(countEmptySlots([1, , 3]), 1);
assert.equal(countEmptySlots(new Array(3)), 3);
assert.equal(countEmptySlots([1, undefined, 3]), 0);
assert.equal(countEmptySlots([]), 0); // edge case
const withDelete = [1, 2, 3];
delete withDelete[1]; // delete leaves a hole
assert.equal(countEmptySlots(withDelete), 1); // additional test
let visited = 0;
[1, , 3].forEach(() => {
  visited += 1;
});
assert.equal(visited, 2); // the trap: forEach skips the hole
assert.equal([1, , 3][1] === undefined, true); // reading a hole gives undefined, like a real undefined
console.log('Solution 19: all tests passed');
```

**Approach:** `index in list` is a question about the array's slots, not about values: it is `true` when the slot holds an item, even if that item is `undefined`. The loop counts the indexes for which the answer is `false`.

**Dry run (call `countEmptySlots([1, , 3])`):**

| Step | `index` | `index in list` | `holes` |
|---|---|---|---|
| start | | | 0 |
| 1 | 0 | true | 0 |
| 2 | 1 | false | 1 |
| 3 | 2 | true | 1 |

**Time complexity:** O(n), where n is `list.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array has no holes. The `delete` operator on an array item leaves a hole and does not shorten the array.

**Additional test:** `delete withDelete[1]` on `[1, 2, 3]` leaves exactly one hole (also asserted in the code above).

### Solution 20: Largest of Numbers and BigInts

```js
const assert = require('node:assert/strict');

function largestOfMixed(values) {
  let best = values[0];
  for (const value of values) {
    if (value > best) {
      best = value;
    }
  }
  return best;
}

assert.equal(largestOfMixed([5, 10n, 7]), 10n);
assert.equal(largestOfMixed([3n, 4]), 4);
assert.equal(largestOfMixed([2n ** 64n, 1e19]), 18446744073709551616n);
assert.equal(largestOfMixed([8]), 8); // edge case: one item
assert.equal(largestOfMixed([4, 4n]), 4); // additional test: a tie keeps the first
assert.throws(() => Math.max(5, 10n), TypeError); // the trap: Math.max refuses BigInt
assert.throws(() => 5 + 10n, TypeError); // and arithmetic will not mix them
assert.equal(10n > 5, true); // comparison is allowed
assert.equal(1n === 1, false); // but strict equality sees two different types
console.log('Solution 20: all tests passed');
```

**Approach:** `>` compares a BigInt with a number by their exact mathematical values, so the loop works for any mix. The code never does arithmetic on the items, so nothing throws, and it returns the original item, so the type is preserved.

**Dry run (call `largestOfMixed([5, 10n, 7])`):**

| Step | `value` | `value > best` | `best` |
|---|---|---|---|
| start | | | `5` |
| 1 | `5` | `5 > 5` false | `5` |
| 2 | `10n` | `10n > 5` true | `10n` |
| 3 | `7` | `7 > 10n` false | `10n` |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item returns itself. In a tie such as `4` and `4n` the first stays, because `4n > 4` is `false`. A non-integer number would also compare fine; only arithmetic is forbidden.

**Additional test:** `largestOfMixed([4, 4n])` returns `4` (also asserted in the code above).

### Solution 21: Add Up Mixed Entries

```js
const assert = require('node:assert/strict');

function addUpMixedEntries(entries) {
  let total = 0;
  for (const entry of entries) {
    total += Number(entry);
  }
  return total;
}

assert.equal(addUpMixedEntries([1, '2', 3]), 6);
assert.equal(addUpMixedEntries(['10', '20']), 30);
assert.equal(addUpMixedEntries(['4', 4.5]), 8.5);
assert.equal(addUpMixedEntries([]), 0); // edge case
assert.equal(addUpMixedEntries(['-5', 5]), 0); // additional test: negative text
const glued = [1, '2', 3].reduce((sum, entry) => sum + entry, 0);
assert.equal(glued, '123'); // the trap: + glues once a text is involved
console.log('Solution 21: all tests passed');
```

**Approach:** `+` decides between adding and gluing by looking at its operands: if either is text, it glues. Converting every entry with `Number(...)` before the `+` guarantees that both sides are numbers, so `total` stays a number for the whole loop. `Number` leaves a real number unchanged.

**Dry run (call `addUpMixedEntries([1, '2', 3])`):**

| Step | `entry` | `Number(entry)` | `total` |
|---|---|---|---|
| start | | | 0 |
| 1 | `1` | 1 | 1 |
| 2 | `'2'` | 2 | 3 |
| 3 | `3` | 3 | 6 |

**Time complexity:** O(n), where n is the number of entries.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `0`. `'-5'` converts to `-5`. A text that is not a number would become `NaN` and spoil the total, which is why the constraints promise valid texts.

**Additional test:** `addUpMixedEntries(['-5', 5])` returns `0` (also asserted in the code above).

### Solution 22: Count the Ascents

```js
const assert = require('node:assert/strict');

function countAscents(values) {
  let count = 0;
  for (let i = 0; i < values.length - 1; i += 1) {
    if (values[i] < values[i + 1]) {
      count += 1;
    }
  }
  return count;
}

// Demonstration only, never copy this: index is the text '0', '1', ... so index + 1 is '01', '11', ...
function countAscentsWithForIn(values) {
  let count = 0;
  for (const index in values) {
    if (values[index] < values[index + 1]) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countAscents([1, 3, 2, 4]), 2);
assert.equal(countAscents([5, 4, 3]), 0);
assert.equal(countAscents([1, 2, 3]), 2);
assert.equal(countAscents([7]), 0); // edge case: no pair at all
assert.equal(countAscents([]), 0);
assert.equal(countAscents([2, 2, 2]), 0); // additional test: equal neighbours are not ascents
assert.equal(countAscentsWithForIn([1, 2, 3]), 0); // the trap: always compares with undefined
console.log('Solution 22: all tests passed');
```

**Approach:** The loop counter `i` is a real number, so `i + 1` is the next position, and the loop stops one before the end because the last item has no next item. With `for...in`, `index + 1` glues the text `'0'` and the number `1` into `'01'`, which is not an index of the array, so every comparison is against `undefined`.

**Dry run (call `countAscents([1, 3, 2, 4])`):**

| Step | `i` | `values[i]` | `values[i + 1]` | ascent? | `count` |
|---|---|---|---|---|---|
| start | | | | | 0 |
| 1 | 0 | 1 | 3 | yes | 1 |
| 2 | 1 | 3 | 2 | no | 1 |
| 3 | 2 | 2 | 4 | yes | 2 |

**Time complexity:** O(n), where n is the length of `values`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For an empty array `values.length - 1` is `-1`, so the loop never runs. Equal neighbours do not count.

**Additional test:** `countAscents([2, 2, 2])` returns `0` (also asserted in the code above).

### Solution 23: Comparator That Survives NaN

```js
const assert = require('node:assert/strict');

function compareNaNLast(a, b) {
  const aIsNaN = Number.isNaN(a);
  const bIsNaN = Number.isNaN(b);
  if (aIsNaN && bIsNaN) {
    return 0;
  }
  if (aIsNaN) {
    return 1;
  }
  if (bIsNaN) {
    return -1;
  }
  if (a === b) {
    return 0; // also covers two Infinity values, where a - b would be NaN
  }
  return a < b ? -1 : 1;
}

assert.equal(compareNaNLast(1, 2), -1);
assert.equal(compareNaNLast(NaN, 5), 1);
assert.equal(compareNaNLast(5, NaN), -1);
assert.equal(compareNaNLast(NaN, NaN), 0);
assert.deepEqual([3, NaN, 1, NaN, 2].sort(compareNaNLast), [1, 2, 3, NaN, NaN]);
assert.deepEqual([Infinity, 1, Infinity].sort(compareNaNLast), [1, Infinity, Infinity]); // additional test
// The trap (in Node; other engines may order differently, which is the danger):
assert.deepEqual([3, NaN, 1, 2].sort((a, b) => a - b), [3, NaN, 1, 2]); // not sorted at all
console.log('Solution 23: all tests passed');
```

**Approach:** The comparator settles the `NaN` cases first, because every comparison and subtraction involving `NaN` fails. Only when both values are real numbers does it compare their sizes, and it returns the plain `-1`, `0` or `1`, so no `NaN` can ever escape as an answer.

**Dry run (call `compareNaNLast(NaN, 5)`):**

| Step | Check | Result |
|---|---|---|
| 1 | `aIsNaN` | true |
| 2 | `bIsNaN` | false |
| 3 | both `NaN`? | no |
| 4 | only `a` is `NaN` | `return 1`, so `b` (5) goes first |

**Time complexity:** O(1) per comparison; a sort that uses it does O(n log n) comparisons, where n is the number of items.

**Space complexity:** O(1).

**Edge cases:** Two `NaN` tie. Two infinities of the same sign tie. A `-0` and a `0` tie, because `-0 === 0`.

**Additional test:** `[Infinity, 1, Infinity].sort(compareNaNLast)` is `[1, Infinity, Infinity]` (also asserted in the code above).

### Solution 24: Close at Any Scale

```js
const assert = require('node:assert/strict');

function isCloseAtAnyScale(a, b) {
  const gap = Math.abs(a - b);
  const largestSize = Math.max(Math.abs(a), Math.abs(b));
  const allowedGap = Math.max(1e-12, largestSize * 1e-9);
  return gap <= allowedGap;
}

assert.equal(isCloseAtAnyScale(0.1 + 0.2, 0.3), true);
assert.equal(isCloseAtAnyScale(100000.00000133288, 100000), true);
assert.equal(isCloseAtAnyScale(1, 1.001), false);
assert.equal(isCloseAtAnyScale(0, 1e-13), true);
assert.equal(isCloseAtAnyScale(0, 1e-9), false);
assert.equal(isCloseAtAnyScale(-5, -5), true); // additional test: equal negatives
let total = 0;
for (let i = 0; i < 1000000; i += 1) {
  total += 0.1;
}
assert.equal(isCloseAtAnyScale(total, 100000), true); // a million additions of 0.1
assert.equal(Math.abs(total - 100000) < 1e-9, false); // the trap: a fixed tolerance rejects it
console.log('Solution 24: all tests passed');
```

**Approach:** The mistake of a fixed tolerance is that rounding error grows with the size of the numbers: a number near 100000 can only be stored to about 1e-11 of its value, so after many additions its error is far larger than `1e-9`. The allowed gap therefore scales with the larger number, and a floor of `1e-12` keeps comparisons with numbers near zero from demanding an exact match.

**Dry run (call `isCloseAtAnyScale(100000.00000133288, 100000)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `gap = Math.abs(a - b)` | about `1.33e-6` |
| 2 | `largestSize` | `100000.00000133288` |
| 3 | `allowedGap = Math.max(1e-12, largestSize * 1e-9)` | about `1e-4` |
| 4 | `gap <= allowedGap` | `true` |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** For `0` against `0` the gap is `0`, which is within the `1e-12` floor. The tolerances `1e-9` and `1e-12` are choices for this problem; real programs pick them from how much error they can accept.

**Additional test:** `isCloseAtAnyScale(-5, -5)` returns `true` (also asserted in the code above).

### Solution 25: Keep Numbers and Texts Apart

```js
const assert = require('node:assert/strict');

function uniqueKeepingTypes(values) {
  const seen = new Set();
  const result = [];
  for (const value of values) {
    if (!seen.has(value)) {
      seen.add(value);
      result.push(value);
    }
  }
  return result;
}

// Demonstration only, never copy this: an object table turns every key into text.
function uniqueWithObject(values) {
  const seen = {};
  const result = [];
  for (const value of values) {
    if (!seen[value]) {
      seen[value] = true;
      result.push(value);
    }
  }
  return result;
}

assert.deepEqual(uniqueKeepingTypes([1, '1', 1, '1']), [1, '1']);
assert.deepEqual(uniqueKeepingTypes([NaN, NaN, 0]), [NaN, 0]);
assert.deepEqual(uniqueKeepingTypes(['a', 'b', 'a']), ['a', 'b']);
assert.deepEqual(uniqueKeepingTypes([]), []); // edge case
assert.deepEqual(uniqueKeepingTypes([0, -0]), [0]); // additional test: a Set treats 0 and -0 as one
assert.deepEqual(uniqueWithObject([1, '1', 1, '1']), [1]); // the trap: '1' was thrown away
console.log('Solution 25: all tests passed');
```

**Approach:** A `Set` stores values of any type and compares them without converting, so `1` and `'1'` are different members. It also considers `NaN` equal to itself, so repeated `NaN` values collapse. The array `result` keeps the first-seen order, which a `Set` alone would also do, but the loop makes each step visible.

**Dry run (call `uniqueKeepingTypes([1, '1', 1])`):**

| Step | `value` | `seen.has(value)` | `seen` | `result` |
|---|---|---|---|---|
| start | | | empty | `[]` |
| 1 | `1` | false | `{1}` | `[1]` |
| 2 | `'1'` | false (a different type) | `{1, '1'}` | `[1, '1']` |
| 3 | `1` | true | `{1, '1'}` | `[1, '1']` |

**Time complexity:** O(n) on average, where n is the number of values: `has` and `add` take constant time on average.

**Space complexity:** O(n) auxiliary for the `Set` and the result (O(k) if k distinct values).

**Edge cases:** Empty input gives `[]`. The shorter `[...new Set(values)]` returns the same result in the same order.

**Additional test:** `uniqueKeepingTypes([0, -0])` returns `[0]` (also asserted in the code above).

### Solution 26: Seats With Their Own Defaults

```js
const assert = require('node:assert/strict');

function makeSeats(count, template) {
  const seats = [];
  for (let i = 0; i < count; i += 1) {
    seats.push(structuredClone(template)); // a full copy, made once per seat
  }
  return seats;
}

const template = { label: '', tags: [] };
const seats = makeSeats(2, template);
assert.deepEqual(seats, [{ label: '', tags: [] }, { label: '', tags: [] }]);
seats[0].tags.push('vip');
assert.deepEqual(seats[1].tags, []); // the other seat is unaffected
assert.deepEqual(template.tags, []); // so is the template
assert.deepEqual(makeSeats(0, template), []); // edge case
assert.equal(new Set(makeSeats(3, template)).size, 3); // additional test: three different objects
const shallow = { ...template };
assert.equal(shallow.tags === template.tags, true); // the trap: a spread copy shares the inner array
const filled = new Array(2).fill(template);
assert.equal(filled[0] === filled[1], true); // the trap: fill shares the whole object
console.log('Solution 26: all tests passed');
```

**Approach:** Two levels are involved: the seat object and its `tags` array. `structuredClone` copies every level, so each seat gets its own array. Calling it inside the loop makes the copy happen once per seat. Because the template is only read, it stays unchanged.

**Dry run (call `makeSeats(2, { label: '', tags: [] })`):** `@1` is the template's array.

| Step | `i` | Action | Arrays on the shelf |
|---|---|---|---|
| start | | | template `tags` is `@1` |
| 1 | 0 | push a deep copy | seat 0 has its own `tags` `@2` |
| 2 | 1 | push a deep copy | seat 1 has its own `tags` `@3` |
| end | 2 | `2 < 2` is false | `@1`, `@2` and `@3` are three arrays |

**Time complexity:** O(n * s), where n is `count` and s is the size of the template (each clone copies it all).

**Space complexity:** O(n * s) for the seats returned.

**Edge cases:** `count = 0` gives `[]`. `structuredClone` throws for a template that holds a function, which is why the constraints exclude functions.

**Additional test:** `new Set(makeSeats(3, template)).size` is `3` (also asserted in the code above).

### Solution 27: Fill Only the Gaps

```js
const assert = require('node:assert/strict');

function fillGaps(list, value) {
  const result = [];
  for (let index = 0; index < list.length; index += 1) {
    if (index in list) {
      result.push(list[index]);
    } else {
      result.push(value);
    }
  }
  return result;
}

assert.deepEqual(fillGaps([1, , 3], 0), [1, 0, 3]);
assert.deepEqual(fillGaps([1, undefined, 3], 0), [1, undefined, 3]);
assert.deepEqual(fillGaps(new Array(2), 'x'), ['x', 'x']);
assert.deepEqual(fillGaps([], 0), []); // edge case
const sparse = [1, , 3];
fillGaps(sparse, 0);
assert.equal(1 in sparse, false); // additional test: the input still has its hole
assert.equal(1 in [1, , 3].map(() => 0), false); // the trap: map skips holes
assert.deepEqual(Array.from([1, , 3]), [1, undefined, 3]); // the trap: Array.from hides which were holes
console.log('Solution 27: all tests passed');
```

**Approach:** `index in list` distinguishes a slot that holds an item (even `undefined`) from a hole. The loop copies items and writes the filler for holes into a **new** dense array. Because the input array is only read, its holes remain.

**Dry run (call `fillGaps([1, , 3], 0)`):**

| Step | `index` | `index in list` | Pushed | `result` |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | 0 | true | `list[0]` = 1 | `[1]` |
| 2 | 1 | false | the filler `0` | `[1, 0]` |
| 3 | 2 | true | `list[2]` = 3 | `[1, 0, 3]` |

**Time complexity:** O(n), where n is `list.length`.

**Space complexity:** O(n) for the result.

**Edge cases:** An empty array gives `[]`. A real `undefined` item is copied unchanged. If `value` is itself an object, every hole receives that same object (the problem does not ask for copies).

**Additional test:** after `fillGaps(sparse, 0)`, `1 in sparse` is still `false` (also asserted in the code above).

### Solution 28: Replace Only the NaNs

```js
const assert = require('node:assert/strict');

function replaceNaNs(values, fallback) {
  const result = [];
  for (const value of values) {
    if (Number.isNaN(value)) {
      result.push(fallback);
    } else {
      result.push(value);
    }
  }
  return result;
}

assert.deepEqual(replaceNaNs([1, NaN, 3], 0), [1, 0, 3]);
assert.deepEqual(replaceNaNs([NaN, 'abc', undefined, null], -1), [-1, 'abc', undefined, null]);
assert.deepEqual(replaceNaNs([], 0), []); // edge case
const original = [NaN, 2];
replaceNaNs(original, 0);
assert.equal(Number.isNaN(original[0]), true); // additional test: the input is unchanged
assert.equal(isNaN('abc'), true); // the trap: the global isNaN converts first
assert.equal(isNaN(undefined), true);
assert.equal(Number.isNaN('abc'), false);
console.log('Solution 28: all tests passed');
```

**Approach:** `Number.isNaN` is `true` only for the number `NaN`. It never converts, so texts, `undefined` and `null` are left alone. A new array is built so that the caller's array is unchanged.

**Dry run (call `replaceNaNs([NaN, 'abc'], -1)`):**

| Step | `value` | `Number.isNaN(value)` | Pushed | `result` |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | `NaN` | true | `-1` | `[-1]` |
| 2 | `'abc'` | false | `'abc'` | `[-1, 'abc']` |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(n) for the new array.

**Edge cases:** Empty input gives `[]`. `Infinity` is not `NaN` and is kept. The input array is never modified.

**Additional test:** after the call, the caller's first item is still `NaN` (also asserted in the code above).

#### Improved approach: `map`

```js
const assert = require('node:assert/strict');

function replaceNaNsMap(values, fallback) {
  return values.map((value) => (Number.isNaN(value) ? fallback : value));
}

assert.deepEqual(replaceNaNsMap([1, NaN, 3], 0), [1, 0, 3]);
assert.deepEqual(replaceNaNsMap([NaN, 'abc', undefined, null], -1), [-1, 'abc', undefined, null]);
assert.deepEqual(replaceNaNsMap([], 0), []);
console.log('Solution 28 (map version): all tests passed');
```

**Trade-offs:** `map` builds the new array for you and reads more briefly; the loop version shows each step. Both are O(n) time and O(n) space. Note that `map` would skip holes if the input had any.

### Solution 29: Real Settings Beat Defaults

```js
const assert = require('node:assert/strict');

function readSetting(settings, key, fallback) {
  if (Object.hasOwn(settings, key)) {
    return settings[key];
  }
  return fallback;
}

assert.equal(readSetting({ volume: 0 }, 'volume', 50), 0);
assert.equal(readSetting({ name: '' }, 'name', 'guest'), '');
assert.equal(readSetting({}, 'volume', 50), 50);
assert.equal(readSetting({}, 'toString', 'none'), 'none');
assert.equal(readSetting({ muted: false }, 'muted', true), false); // additional test
assert.equal(readSetting({ size: undefined }, 'size', 9), undefined); // edge case: an own key wins
assert.equal({ volume: 0 }.volume || 50, 50); // the trap: || throws away the real zero
assert.equal(typeof {}.toString, 'function'); // the trap: an inherited line appears to exist
console.log('Solution 29: all tests passed');
```

**Approach:** The question is "does this object **itself** hold the key?", not "is the value truthy?". `Object.hasOwn` answers exactly that, and ignores lines inherited from `Object.prototype`, such as `toString` and `constructor`. If the object has the key, its value is returned untouched, falsy or not.

**Dry run (call `readSetting({ volume: 0 }, 'volume', 50)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `Object.hasOwn(settings, 'volume')` | `true` |
| 2 | `settings['volume']` | `0` |
| 3 | `return` | `0` (the fallback `50` is never used) |

**Time complexity:** O(1) for the lookup.

**Space complexity:** O(1).

**Edge cases:** A key set to `undefined` returns `undefined`, as the constraints say. If you want `null` and `undefined` to count as missing too, `settings[key] ?? fallback` does that, but still reads inherited keys.

**Additional test:** `readSetting({ muted: false }, 'muted', true)` returns `false` (also asserted in the code above).

### Solution 30: A Scaler for Each Factor

```js
const assert = require('node:assert/strict');

function makeScalers(factors) {
  const scalers = [];
  for (const factor of factors) {
    scalers.push((x) => x * factor); // each pass has its own `factor`
  }
  return scalers;
}

// Demonstration only, never copy this: var gives one shared i.
function makeBrokenScalers(factors) {
  const scalers = [];
  for (var i = 0; i < factors.length; i += 1) {
    scalers.push((x) => x * factors[i]);
  }
  return scalers;
}

const scalers = makeScalers([2, 3]);
assert.equal(scalers[0](10), 20);
assert.equal(scalers[1](10), 30);
assert.equal(makeScalers([]).length, 0); // edge case
assert.equal(makeScalers([-1, 0.5])[0](8), -8); // additional test
assert.equal(Number.isNaN(makeBrokenScalers([2, 3])[0](10)), true); // the trap: i ended at 2
console.log('Solution 30: all tests passed');
```

**Approach:** `for (const factor of factors)` creates a new `factor` variable on each pass, and each arrow function keeps the one from its own pass. In the broken version the single `i` ends at `factors.length`, so `factors[i]` is `undefined` and `x * undefined` is `NaN`.

**Dry run (call `makeScalers([2, 3])`):**

| Step | `factor` of this pass | Function pushed | `scalers.length` |
|---|---|---|---|
| start | | | 0 |
| 1 | 2 | `(x) => x * 2` | 1 |
| 2 | 3 | `(x) => x * 3` | 2 |
| later | | `scalers[0](10)` is `20`, `scalers[1](10)` is `30` | |

**Time complexity:** O(n) to build, where n is the number of factors; each call of a scaler is O(1).

**Space complexity:** O(n) for the n functions.

**Edge cases:** An empty array gives an empty list. A factor of `0` or a negative factor works the same way, because the function only multiplies.

**Additional test:** `makeScalers([-1, 0.5])[0](8)` returns `-8` (also asserted in the code above).

### Solution 31: Count Each Kind of Value

```js
const assert = require('node:assert/strict');

function kindOf(value) {
  if (value === null) {
    return 'null';
  }
  if (Array.isArray(value)) {
    return 'array';
  }
  const type = typeof value;
  if (type === 'number') {
    return Number.isNaN(value) ? 'nan' : 'number';
  }
  if (type === 'object' || type === 'string' || type === 'boolean' || type === 'undefined') {
    return type;
  }
  return 'other'; // bigint, symbol, function
}

function countKinds(values) {
  const counts = {};
  for (const value of values) {
    const kind = kindOf(value);
    counts[kind] = (counts[kind] ?? 0) + 1;
  }
  return counts;
}

assert.deepEqual(countKinds([null, [], {}, NaN, 1, 'a', true, undefined, null]), {
  null: 2, array: 1, object: 1, nan: 1, number: 1, string: 1, boolean: 1, undefined: 1,
});
assert.deepEqual(countKinds([5n, () => 1]), { other: 2 });
assert.deepEqual(countKinds([]), {}); // edge case
assert.deepEqual(countKinds([0, -0, Infinity]), { number: 3 }); // additional test: zeros and infinity are numbers
assert.equal(typeof null, 'object'); // the traps
assert.equal(typeof NaN, 'number');
console.log('Solution 31: all tests passed');
```

**Approach:** The helper `kindOf` puts the cases that `typeof` gets wrong **first**: `null`, then arrays, then `NaN` inside the number case. What is left can use `typeof` safely. `countKinds` then tallies the labels in an object, using `??` so that a missing count starts at 0.

**Dry run (call `countKinds([null, NaN, [], 7])`):**

| Step | `value` | `kindOf(value)` | `counts` |
|---|---|---|---|
| start | | | `{}` |
| 1 | `null` | `'null'` | `{ null: 1 }` |
| 2 | `NaN` | `'nan'` (typeof says number, `Number.isNaN` says yes) | `{ null: 1, nan: 1 }` |
| 3 | `[]` | `'array'` | `{ null: 1, nan: 1, array: 1 }` |
| 4 | `7` | `'number'` | `{ null: 1, nan: 1, array: 1, number: 1 }` |

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(k) auxiliary for the counts, where k is the number of different kinds (at most 9).

**Edge cases:** `Infinity` and `-0` are numbers, not `NaN`. Functions and BigInts fall into `'other'`. An empty input gives `{}`.

**Additional test:** `countKinds([0, -0, Infinity])` returns `{ number: 3 }` (also asserted in the code above).

### Solution 32: Money That Adds Up

```js
const assert = require('node:assert/strict');

function addMoney(prices) {
  let totalCents = 0;
  for (const price of prices) {
    totalCents += Math.round(price * 100); // rounding repairs the error in the multiplication
  }
  return totalCents / 100;
}

assert.equal(addMoney([0.1, 0.2]), 0.3);
assert.equal(addMoney([0.1, 0.2, 0.3]), 0.6);
assert.equal(addMoney([19.99, 5.01]), 25);
assert.equal(addMoney([10, -4.35]), 5.65);
assert.equal(addMoney([]), 0); // edge case
assert.equal(addMoney([4.35, 0.01]), 4.36); // additional test
assert.equal(0.1 + 0.2 + 0.3, 0.6000000000000001); // the trap: summing decimals drifts
assert.equal(Math.floor(4.35 * 100), 434); // the trap: truncating loses a cent
console.log('Solution 32: all tests passed');
```

**Approach:** Whole numbers below 2 to the power 53 add exactly, so the cents never drift. Each price is turned into cents with `Math.round`, because multiplication by 100 can land a hair below the true value (`434.99999999999994`). The single division by 100 at the end is the only inexact step, and the nearest decimal to the total is what the caller wants.

**Dry run (call `addMoney([0.1, 0.2, 0.3])`):**

| Step | `price` | `Math.round(price * 100)` | `totalCents` |
|---|---|---|---|
| start | | | 0 |
| 1 | 0.1 | 10 | 10 |
| 2 | 0.2 | 20 | 30 |
| 3 | 0.3 | 30 | 60 |
| end | | `60 / 100` | returns `0.6` |

**Time complexity:** O(n), where n is the number of prices.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `0`. Refunds work because `Math.round` of a negative number near a whole number goes to that whole number. Prices with more than two decimals would be rounded to cents, which is why the constraints promise two.

**Additional test:** `addMoney([4.35, 0.01])` returns `4.36` (also asserted in the code above).

### Solution 33: Clock Parts for Negative Time

```js
const assert = require('node:assert/strict');

function plainZero(number) {
  return number === 0 ? 0 : number; // -0 === 0 is true, so this replaces -0 by 0
}

function splitClock(totalSeconds) {
  const minutes = Math.trunc(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return [plainZero(minutes), plainZero(seconds)];
}

assert.deepEqual(splitClock(125), [2, 5]);
assert.deepEqual(splitClock(-90), [-1, -30]);
assert.deepEqual(splitClock(-30), [0, -30]);
assert.deepEqual(splitClock(-60), [-1, 0]);
assert.deepEqual(splitClock(0), [0, 0]); // edge case
assert.deepEqual(splitClock(59), [0, 59]); // additional test
assert.equal(Math.floor(-90 / 60), -2); // the trap: floor disagrees with %
assert.equal(-90 % 60, -30);
assert.equal(Object.is(-60 % 60, -0), true); // the trap: a -0 remainder
assert.equal(Object.is(Math.trunc(-30 / 60), -0), true); // the trap: a -0 quotient
console.log('Solution 33: all tests passed');
```

**Approach:** `Math.trunc` rounds toward zero, which matches the way `%` behaves: the remainder keeps the sign of the dividend, and `minutes * 60 + seconds` equals the input. `deepEqual` is strict about `-0`, so `plainZero` turns either part into an ordinary zero when it is zero.

**Dry run (call `splitClock(-60)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `-60 / 60` | `-1` |
| 2 | `minutes = Math.trunc(-1)` | `-1` |
| 3 | `seconds = -60 % 60` | `-0` |
| 4 | `plainZero(seconds)` | `0` |
| 5 | return | `[-1, 0]` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (a two-item result).

**Edge cases:** Positive input never produces `-0`. `-30` gives `[0, -30]`: the minutes are `Math.trunc(-0.5)`, which is `-0`, cleaned by `plainZero`. A floor-based version would print `-30` seconds as `-1 minute 30 seconds`, a different value.

**Additional test:** `splitClock(59)` returns `[0, 59]` (also asserted in the code above).

### Solution 34: Sign of the Product

```js
const assert = require('node:assert/strict');

function signOfProduct(values) {
  let negatives = 0;
  for (const value of values) {
    if (value === 0) {
      return 0; // one zero decides everything (and -0 === 0 as well)
    }
    if (value < 0) {
      negatives += 1;
    }
  }
  return negatives % 2 === 0 ? 1 : -1;
}

assert.equal(signOfProduct([-1, -2, -3]), -1);
assert.equal(signOfProduct([1, 5, 0, 2, -3]), 0);
assert.equal(signOfProduct([1e-200, 1e-200]), 1);
assert.equal(signOfProduct([]), 1); // edge case
assert.equal(signOfProduct([-1, 0]), 0); // additional test: plain 0, never -0
assert.equal(1e-200 * 1e-200, 0); // the trap: the product underflows to 0
assert.equal(Object.is(Math.sign(-1 * 0), -0), true); // the trap: a product can be -0
console.log('Solution 34: all tests passed');
```

**Approach:** Only two facts matter: is there a zero, and is the count of negative numbers even or odd. Counting needs no large or tiny intermediate products, so it cannot overflow, underflow or produce `-0`. The function returns early at the first zero, because the sign is settled.

**Dry run (call `signOfProduct([-1, 2, -3, -4])`):**

| Step | `value` | zero? | `negatives` |
|---|---|---|---|
| start | | | 0 |
| 1 | -1 | no | 1 |
| 2 | 2 | no | 1 |
| 3 | -3 | no | 2 |
| 4 | -4 | no | 3 |
| end | | | `3 % 2` is 1, so `return -1` |

**Time complexity:** O(n), where n is the number of values (less if a zero appears early).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty product is `1`. Any zero (including `-0`) returns the plain `0`. Huge values such as `1e200` cause no overflow, because nothing is multiplied.

**Additional test:** `signOfProduct([-1, 0])` returns `0` (also asserted in the code above).

### Solution 35: Round to Places, Negatives Included

```js
const assert = require('node:assert/strict');

function roundHalfAwayToPlaces(value, places) {
  const factor = 10 ** places;
  const scaled = Math.abs(value) * factor;
  // 1e-9 absorbs representation error such as 100.49999999999999 for a true 100.5
  const rounded = Math.round(scaled + 1e-9) / factor;
  return value < 0 ? 0 - rounded : rounded; // 0 - 0 is a plain zero, unlike -0
}

assert.equal(roundHalfAwayToPlaces(1.005, 2), 1.01);
assert.equal(roundHalfAwayToPlaces(-1.005, 2), -1.01);
assert.equal(roundHalfAwayToPlaces(2.5, 0), 3);
assert.equal(roundHalfAwayToPlaces(-2.5, 0), -3);
assert.equal(roundHalfAwayToPlaces(3.14159, 3), 3.142);
assert.equal(roundHalfAwayToPlaces(-0.0004, 2), 0); // a plain zero: strict assert.equal rejects -0
assert.equal(roundHalfAwayToPlaces(2.675, 2), 2.68); // additional test: another classic
assert.equal(Math.round(1.005 * 100) / 100, 1); // the trap: the naive rounding
assert.equal((1.005).toFixed(2), '1.00'); // the trap: toFixed has the same problem
assert.equal(Math.round(-2.5), -2); // the trap: negative ties go up
console.log('Solution 35: all tests passed');
```

**Approach:** Rounding the size keeps one rule for both signs. The scaled size of `1.005` is `100.49999999999999`, below the tie only because of storage error, so a tolerance of `1e-9` is added before `Math.round`. Dividing by the factor scales back, and `0 - rounded` restores the sign without producing `-0`. The tolerance treats values within a billionth of a tie as a tie, an accepted trade-off for numbers of ordinary size.

**Dry run (call `roundHalfAwayToPlaces(-1.005, 2)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `factor = 10 ** 2` | `100` |
| 2 | `scaled = Math.abs(-1.005) * 100` | `100.49999999999999` |
| 3 | `Math.round(scaled + 1e-9)` | `101` |
| 4 | `101 / 100` | `1.01` |
| 5 | `value < 0`, so `0 - 1.01` | `-1.01` |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** `-0.0004` rounds to `0 - 0`, a plain zero. `places = 0` rounds to a whole number. The constraint `|value| <= 1000000` keeps the scaled number small enough for the `1e-9` nudge to have an effect.

**Additional test:** `roundHalfAwayToPlaces(2.675, 2)` returns `2.68` (also asserted in the code above).

### Solution 36: Insert After Each Match in Place

```js
const assert = require('node:assert/strict');

function insertAfterEach(items, target, extra) {
  let inserted = 0;
  for (let i = items.length - 1; i >= 0; i -= 1) {
    if (items[i] === target) {
      items.splice(i + 1, 0, extra); // only items after i move, and they are already handled
      inserted += 1;
    }
  }
  return inserted;
}

// Demonstration only: a forward loop with a cap, to show it never settles when extra equals target.
function forwardInsertWithCap(items, target, extra, cap) {
  let inserted = 0;
  for (let i = 0; i < items.length && inserted < cap; i += 1) {
    if (items[i] === target) {
      items.splice(i + 1, 0, extra);
      inserted += 1;
    }
  }
  return inserted;
}

const list = [1, 2, 1];
assert.equal(insertAfterEach(list, 1, 9), 2);
assert.deepEqual(list, [1, 9, 2, 1, 9]);
const same = [1, 2];
assert.equal(insertAfterEach(same, 1, 1), 1);
assert.deepEqual(same, [1, 1, 2]);
const none = [5];
assert.equal(insertAfterEach(none, 7, 0), 0);
assert.deepEqual(none, [5]);
const empty = [];
assert.equal(insertAfterEach(empty, 1, 1), 0); // edge case
const run = [3, 3];
assert.equal(insertAfterEach(run, 3, 0), 2); // additional test: neighbours
assert.deepEqual(run, [3, 0, 3, 0]);
assert.equal(forwardInsertWithCap([1, 2], 1, 1, 5), 5); // the trap: 1 insertion expected, but it runs to the cap
console.log('Solution 36: all tests passed');
```

**Approach:** Inserting after position `i` shifts only the items to the right of `i`. Walking backwards, everything to the right has already been examined, so the shift cannot make the loop skip or revisit anything, and an inserted `extra` that equals `target` is never looked at. `splice(position, 0, value)` deletes zero items and inserts `value` there.

**Dry run (call `insertAfterEach([1, 2, 1], 1, 9)`):**

| Step | `i` | `items[i]` | Action | `items` |
|---|---|---|---|---|
| start | | | | `[1, 2, 1]` |
| 1 | 2 | 1 | match: insert 9 at 3 | `[1, 2, 1, 9]` |
| 2 | 1 | 2 | no match | `[1, 2, 1, 9]` |
| 3 | 0 | 1 | match: insert 9 at 1 | `[1, 9, 2, 1, 9]` |
| end | -1 | | `-1 >= 0` is false | returns 2 |

**Time complexity:** O(n * m) in the worst case, where n is the length and m the number of matches: each `splice` shifts the items after it. A single new array built in one pass would be O(n).

**Space complexity:** O(1) auxiliary, plus m new slots in the caller's array.

**Edge cases:** An empty array gives `0`. Neighbouring matches are each handled once. Returning the count while changing the array fits the problem; a name such as `insertAfterEach` says it changes its argument.

**Additional test:** `insertAfterEach([3, 3], 3, 0)` returns `2` and leaves `[3, 0, 3, 0]` (also asserted in the code above).

### Solution 37: Cache That Remembers Zero

```js
const assert = require('node:assert/strict');

function makeCachedLookup(compute) {
  const cache = new Map();
  let computeTotal = 0;
  return {
    get(key) {
      if (!cache.has(key)) {
        computeTotal += 1;
        cache.set(key, compute(key));
      }
      return cache.get(key);
    },
    computeCount() {
      return computeTotal;
    },
  };
}

// Demonstration only, never copy this: it asks the stored VALUE whether it exists.
function makeBrokenCachedLookup(compute) {
  const cache = {};
  let computeTotal = 0;
  return {
    get(key) {
      if (!cache[key]) {
        computeTotal += 1;
        cache[key] = compute(key);
      }
      return cache[key];
    },
    computeCount() {
      return computeTotal;
    },
  };
}

const cached = makeCachedLookup((key) => key.length - 3);
assert.equal(cached.get('abc'), 0);
assert.equal(cached.get('abc'), 0);
assert.equal(cached.computeCount(), 1);
assert.equal(cached.get('abcd'), 1);
assert.equal(cached.computeCount(), 2);
const blank = makeCachedLookup(() => '');
blank.get('x');
blank.get('x');
assert.equal(blank.computeCount(), 1); // additional test: an empty text is remembered too
const nothing = makeCachedLookup(() => undefined);
nothing.get('x');
nothing.get('x');
assert.equal(nothing.computeCount(), 1); // edge case: even undefined is remembered
const broken = makeBrokenCachedLookup((key) => key.length - 3);
broken.get('abc');
broken.get('abc');
assert.equal(broken.computeCount(), 2); // the trap: a stored 0 looks like "not cached"
console.log('Solution 37: all tests passed');
```

**Approach:** `cache.has(key)` answers "is this key stored?" and does not look at the stored value, so `0`, `''`, `false`, `null` and `undefined` are all remembered. The counter and the `Map` live in the function's scope; the two methods keep access to them (a closure). The broken version asks `!cache[key]`, which is also `true` for a stored `0`.

**Dry run (call `get('abc')` twice, with `compute = (key) => key.length - 3`):**

| Step | `cache.has('abc')` | `computeTotal` | Action | Returned |
|---|---|---|---|---|
| first `get` | false | 0 becomes 1 | `cache.set('abc', 0)` | `0` |
| second `get` | true | 1 | nothing to compute | `0` |

**Time complexity:** O(1) average for each `get`, plus the cost of `compute` for a new key.

**Space complexity:** O(k) for the cache, where k is the number of different keys requested.

**Edge cases:** A result of `undefined` is stored and remembered. If `compute` throws, nothing is stored and the counter has already increased.

**Additional test:** a cache of `() => ''` calls `compute` once for two `get` calls (also asserted in the code above).

### Solution 38: Digit Frequency Table

```js
const assert = require('node:assert/strict');

function digitFrequencies(numbers) {
  const counts = new Array(10).fill(0); // fill writes into every slot, holes included
  for (const number of numbers) {
    for (const character of String(number)) {
      counts[Number(character)] += 1;
    }
  }
  return counts;
}

assert.deepEqual(digitFrequencies([1223]), [0, 1, 2, 1, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(digitFrequencies([90, 9]), [1, 0, 0, 0, 0, 0, 0, 0, 0, 2]);
assert.deepEqual(digitFrequencies([0]), [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(digitFrequencies([]), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]); // edge case
assert.deepEqual(digitFrequencies([11, 111]), [0, 5, 0, 0, 0, 0, 0, 0, 0, 0]); // additional test
const holey = new Array(10);
holey[1] += 1;
assert.equal(Number.isNaN(holey[1]), true); // the trap: undefined + 1 is NaN
assert.equal(0 in new Array(10).map(() => 0), false); // the trap: map skips holes
console.log('Solution 38: all tests passed');
```

**Approach:** The table needs ten real zeros before any counting starts, or `+= 1` adds to `undefined`. `String(number)` gives the digits as characters, and `Number(character)` turns each character into the index of its counter. Using `Number` (not `parseInt`) on a single character needs no radix.

**Dry run (call `digitFrequencies([90, 9])`):**

| Step | `number` | `character` | `counts` (only changed slot shown) |
|---|---|---|---|
| start | | | all ten slots are 0 |
| 1 | 90 | `'9'` | `counts[9]` becomes 1 |
| 2 | 90 | `'0'` | `counts[0]` becomes 1 |
| 3 | 9 | `'9'` | `counts[9]` becomes 2 |
| end | | | `[1, 0, 0, 0, 0, 0, 0, 0, 0, 2]` |

**Time complexity:** O(d), where d is the total number of digits in all the numbers.

**Space complexity:** O(1) auxiliary: the table always has 10 slots (the text of one number is created at a time).

**Edge cases:** `0` counts as one digit `0`. An empty list gives ten zeros. Numbers above the safe limit would already be rounded, which is why the constraints stop at `MAX_SAFE_INTEGER`.

**Additional test:** `digitFrequencies([11, 111])` returns five `1` digits (also asserted in the code above).

### Solution 39: Count Scores in Range

```js
const assert = require('node:assert/strict');

function countInRange(entries, low, high) {
  let count = 0;
  for (const entry of entries) {
    // typeof first: the comparisons below would convert null, '' and '70' to numbers
    if (typeof entry === 'number' && entry >= low && entry <= high) {
      count += 1;
    }
  }
  return count;
}

// Demonstration only, never copy this: the comparison operators convert their operands.
function countInRangeNaive(entries, low, high) {
  let count = 0;
  for (const entry of entries) {
    if (entry >= low && entry <= high) {
      count += 1;
    }
  }
  return count;
}

const messy = [50, null, '', '70', NaN, 100, -1, true, undefined];
assert.equal(countInRange(messy, 0, 100), 2);
assert.equal(countInRange([5, 15, 25], 10, 20), 1);
assert.equal(countInRange([0, 10], 0, 10), 2); // both ends are included
assert.equal(countInRange([], 0, 10), 0); // edge case
assert.equal(countInRange([5, 6], 9, 1), 0); // additional test: low above high
assert.equal(countInRangeNaive(messy, 0, 100), 6); // the trap: null, '', '70' and true all "pass"
assert.equal(null >= 0, true);
assert.equal(NaN >= 0 || NaN <= 100, false); // NaN fails every comparison
console.log('Solution 39: all tests passed');
```

**Approach:** The rule "is this a number?" is about **type**, so it is answered by `typeof` before any comparison can convert the value. Because `&&` stops at the first `false`, the comparisons only ever see real numbers. `NaN` is a number by `typeof`, but every comparison with it is `false`, so it is left out with no extra code.

**Dry run (call `countInRange([50, null, '70', 100, true], 0, 100)`):**

| Step | `entry` | `typeof entry === 'number'` | In range? | `count` |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | `50` | true | yes | 1 |
| 2 | `null` | false (it is `'object'`), so `&&` stops | | 1 |
| 3 | `'70'` | false (it is `'string'`) | | 1 |
| 4 | `100` | true | yes (`100 <= 100`) | 2 |
| 5 | `true` | false (it is `'boolean'`) | | 2 |

**Time complexity:** O(n), where n is the number of entries.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `0`. If `low > high` no number can satisfy both comparisons. Infinite entries are numbers: `Infinity` is counted only if `high` allows it, which finite limits never do.

**Additional test:** `countInRange([5, 6], 9, 1)` returns `0` (also asserted in the code above).

### Solution 40: Sum of Big ID Texts

```js
const assert = require('node:assert/strict');

function sumIdTexts(texts) {
  let total = 0n;
  for (const text of texts) {
    total = total + BigInt(text); // exact conversion from the original text
  }
  return String(total);
}

assert.equal(sumIdTexts(['9007199254740993', '1']), '9007199254740994');
assert.equal(sumIdTexts(['5', '7']), '12');
assert.equal(sumIdTexts([]), '0'); // edge case
assert.equal(sumIdTexts(['99999999999999999999', '1']), '100000000000000000000'); // additional test
assert.equal(Number('9007199254740993') + Number('1'), 9007199254740992); // the trap: both digits lost
assert.throws(() => JSON.stringify({ total: 5n }), TypeError); // why the answer is returned as text
assert.throws(() => BigInt('12abc'), SyntaxError); // the conversion is strict about digits
console.log('Solution 40: all tests passed');
```

**Approach:** `BigInt(text)` reads every digit, so nothing is rounded. The running total is a BigInt too (`0n`), because a BigInt cannot be added to an ordinary number. `String(total)` turns the result back into digits, which is safe to print, store and send as JSON.

**Dry run (call `sumIdTexts(['9007199254740993', '1'])`):**

| Step | `text` | `BigInt(text)` | `total` |
|---|---|---|---|
| start | | | `0n` |
| 1 | `'9007199254740993'` | `9007199254740993n` | `9007199254740993n` |
| 2 | `'1'` | `1n` | `9007199254740994n` |
| end | | | `'9007199254740994'` |

**Time complexity:** O(n * d), where n is the number of texts and d is the number of digits in the longest: each conversion and addition handles d digits.

**Space complexity:** O(d) for the running total.

**Edge cases:** An empty list returns `'0'`. A text with a non-digit (`'12abc'`) makes `BigInt` throw a `SyntaxError`, and an empty text becomes `0n`; the constraints promise digits only.

**Additional test:** `sumIdTexts(['99999999999999999999', '1'])` returns `'100000000000000000000'` (also asserted in the code above).

### Solution 41: Square Root by Bisection

```js
const assert = require('node:assert/strict');

function sqrtByBisection(x) {
  let low = 0;
  let high = Math.max(1, x); // for x below 1 the root is larger than x
  while (high - low > 1e-12) {
    const middle = (low + high) / 2;
    if (middle * middle < x) {
      low = middle; // the root is above the middle
    } else {
      high = middle; // the root is at or below the middle
    }
  }
  return (low + high) / 2;
}

// Demonstration only: how many steps until middle * middle === x exactly? -1 means "never, within the cap".
function stepsUntilExactSquare(x, cap) {
  let low = 0;
  let high = Math.max(1, x);
  for (let step = 1; step <= cap; step += 1) {
    const middle = (low + high) / 2;
    if (middle * middle === x) {
      return step;
    }
    if (middle * middle < x) {
      low = middle;
    } else {
      high = middle;
    }
  }
  return -1;
}

assert.ok(Math.abs(sqrtByBisection(2) - Math.SQRT2) < 1e-9);
assert.ok(Math.abs(sqrtByBisection(0.25) - 0.5) < 1e-9);
assert.ok(Math.abs(sqrtByBisection(0) - 0) < 1e-9); // edge case
assert.ok(Math.abs(sqrtByBisection(1000000) - 1000) < 1e-9);
assert.ok(Math.abs(sqrtByBisection(0.000001) - 0.001) < 1e-9); // additional test: a tiny input
assert.equal(stepsUntilExactSquare(2, 100), -1); // the trap: 100 steps and no exact match
assert.equal(stepsUntilExactSquare(4, 100), 1); // only perfect squares hit exactly
console.log('Solution 41: all tests passed');
```

**Approach:** The invariant is "the square root lies in `[low, high]`". If the middle squared is below `x`, the root is above the middle, so the lower half is discarded; otherwise the upper half is discarded. The loop ends on the **width** of the range, a condition that always becomes true because the width halves each time. Waiting for `middle * middle === x` is not safe: most roots cannot be stored exactly.

**Dry run (call `sqrtByBisection(2)`, first five steps):**

| Step | `low` | `high` | `middle` | `middle * middle` | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | 1 | below 2: `low = 1` |
| 2 | 1 | 2 | 1.5 | 2.25 | not below: `high = 1.5` |
| 3 | 1 | 1.5 | 1.25 | 1.5625 | below: `low = 1.25` |
| 4 | 1.25 | 1.5 | 1.375 | 1.890625 | below: `low = 1.375` |
| 5 | 1.375 | 1.5 | 1.4375 | 2.0664... | not below: `high = 1.4375` |

**Time complexity:** O(log(range / 1e-12)), about 40 to 60 steps for the allowed inputs: the width halves each step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `x = 0` ends near `0` (the range shrinks to `[0, 1e-12]`). For `x` below 1 the top of the range is `1`, because the root of `0.25` is `0.5`, larger than `0.25`. Real programs call `Math.sqrt`; this exercise shows how a tolerance ends a loop.

**Additional test:** `sqrtByBisection(0.000001)` is within `1e-9` of `0.001` (also asserted in the code above).

### Solution 42: Cluster Nearby Readings

```js
const assert = require('node:assert/strict');

function clusterReadings(readings, tolerance) {
  const sorted = [...readings].sort((a, b) => a - b); // a copy, sorted as numbers
  const clusters = [];
  for (const value of sorted) {
    const current = clusters[clusters.length - 1]; // undefined while there are no clusters
    if (current === undefined || value - current[current.length - 1] > tolerance + 1e-9) {
      clusters.push([value]);
    } else {
      current.push(value);
    }
  }
  return clusters;
}

assert.deepEqual(clusterReadings([10, 2, 3, 11, 2.05], 0.5), [[2, 2.05], [3], [10], [11]]);
assert.deepEqual(clusterReadings([100, 9, 10], 1), [[9, 10], [100]]);
assert.deepEqual(clusterReadings([0.1, 0.30000000000000004, 0.3], 1e-9), [[0.1], [0.3, 0.30000000000000004]]);
assert.deepEqual(clusterReadings([0.1, 0.30000000000000004], 0.2), [[0.1, 0.30000000000000004]]);
assert.deepEqual(clusterReadings([], 1), []); // edge case
const original = [100, 9, 10];
clusterReadings(original, 1);
assert.deepEqual(original, [100, 9, 10]); // additional test: the input keeps its order
assert.deepEqual([100, 9, 10].sort(), [10, 100, 9]); // the trap: default sort orders by text
assert.equal(0.30000000000000004 - 0.1 > 0.2, true); // the trap: the gap looks bigger than 0.2
console.log('Solution 42: all tests passed');
```

**Approach:** Two traps are handled. The copy is sorted with a numeric comparator, because the default order is text order. The gap test allows a tiny `1e-9` extra, because a gap computed from decimals can exceed its "true" value by a few units in the last digit. Each value is compared with the last item of the cluster being built, which is the previous reading in sorted order.

**Dry run (call `clusterReadings([100, 9, 10], 1)`):**

| Step | `value` | Last of latest cluster | `value - last` | Action | `clusters` |
|---|---|---|---|---|---|
| after the sort | | | | | sorted is `[9, 10, 100]` |
| 1 | 9 | none | | start a cluster | `[[9]]` |
| 2 | 10 | 9 | 1 | `1 > 1.000000001` is false: join | `[[9, 10]]` |
| 3 | 100 | 10 | 90 | start a cluster | `[[9, 10], [100]]` |

**Time complexity:** O(n log n), where n is the number of readings: the sort dominates; grouping is O(n).

**Space complexity:** O(n) for the sorted copy and the clusters.

**Edge cases:** An empty array gives `[]`. Equal readings fall in the same cluster. A reading is compared with the previous reading, not with the first of the cluster, so a long chain of close readings forms one cluster.

**Additional test:** after the call, the caller's array is still `[100, 9, 10]` (also asserted in the code above).

### Solution 43: Depth of Nested Lists

```js
const assert = require('node:assert/strict');

function nestingDepth(value) {
  if (typeof value !== 'object' || value === null) {
    return 0; // base case: a leaf (this includes null, whose typeof is 'object')
  }
  let deepest = 0;
  for (const child of Object.values(value)) {
    deepest = Math.max(deepest, nestingDepth(child));
  }
  return 1 + deepest;
}

assert.equal(nestingDepth(5), 0);
assert.equal(nestingDepth(null), 0);
assert.equal(nestingDepth([]), 1);
assert.equal(nestingDepth([1, [2, [3]]]), 3);
assert.equal(nestingDepth({ a: null, b: [1] }), 2);
assert.equal(nestingDepth([null]), 1); // additional test: a null inside a list
assert.equal(nestingDepth(undefined), 0); // edge case
assert.throws(() => Object.values(null), TypeError); // the trap: null passes typeof 'object'
console.log('Solution 43: all tests passed');
```

**Approach:** The base case is "not a container": everything whose `typeof` is not `'object'`, and `null`, which has `typeof` `'object'` but no children. For a container, `Object.values` lists the items of an array or the lines of a record, so one loop covers both. The depth is one more than the deepest child.

**Dry run (call `nestingDepth([null, [4]])`):**

| Call | `value` | Container? | Children's depths | Returns |
|---|---|---|---|---|
| A | `[null, [4]]` | yes | calls B and C | |
| B | `null` | no (the `null` check) | | `0` |
| C | `[4]` | yes | calls D | |
| D | `4` | no | | `0` |
| C | | | `[0]` | `1` |
| A | | | `[0, 1]`, deepest is 1 | `2` |

**Time complexity:** O(n), where n is the total number of values inside the structure: each is visited once.

**Space complexity:** O(d) for the call stack, where d is the depth of the structure.

**Edge cases:** An empty array or record returns `1` (the loop does nothing, so `1 + 0`). A cyclic structure would never finish, which the constraints exclude.

**Additional test:** `nestingDepth([null])` returns `1` (also asserted in the code above).

### Solution 44: Reachable Numbers Worklist

```js
const assert = require('node:assert/strict');

function reachableNumbers(start, limit) {
  if (start > limit) {
    return [];
  }
  const found = [start];
  for (let i = 0; i < found.length; i += 1) { // found.length is re-read: the list grows on purpose
    const current = found[i];
    for (const next of [current + 3, current * 2]) {
      if (next <= limit && !found.includes(next)) {
        found.push(next);
      }
    }
  }
  return found;
}

// Demonstration only: forEach fixes its range when it starts, so it never visits the new items.
function reachableWithForEach(start, limit) {
  const found = [start];
  found.forEach((current) => {
    for (const next of [current + 3, current * 2]) {
      if (next <= limit && !found.includes(next)) {
        found.push(next);
      }
    }
  });
  return found;
}

assert.deepEqual(reachableNumbers(1, 10), [1, 4, 2, 7, 8, 5, 10]);
assert.deepEqual(reachableNumbers(1, 1), [1]);
assert.deepEqual(reachableNumbers(5, 4), []);
assert.deepEqual(reachableNumbers(2, 20), [2, 5, 4, 8, 10, 7, 11, 16, 13, 20, 14, 19, 17]); // additional test
assert.deepEqual(reachableWithForEach(1, 10), [1, 4, 2]); // the trap: only the first number was processed
console.log('Solution 44: all tests passed');
```

**Approach:** The loop condition `i < found.length` reads the length on every pass, so numbers appended during the loop are processed later. Each number is added once, because a candidate is skipped when it is over the limit or already in the list. The order of the list is the order of discovery: first all numbers found from `start`, then those found from those, and so on.

**Dry run (call `reachableNumbers(1, 10)`):**

| Step | `i` | `current` | Candidates (`+ 3`, `* 2`) | Added | `found` |
|---|---|---|---|---|---|
| start | | | | | `[1]` |
| 1 | 0 | 1 | 4, 2 | 4, 2 | `[1, 4, 2]` |
| 2 | 1 | 4 | 7, 8 | 7, 8 | `[1, 4, 2, 7, 8]` |
| 3 | 2 | 2 | 5, 4 | 5 (4 is a repeat) | `[1, 4, 2, 7, 8, 5]` |
| 4 | 3 | 7 | 10, 14 | 10 (14 is over) | `[1, 4, 2, 7, 8, 5, 10]` |
| 5 to 7 | 4, 5, 6 | 8, 5, 10 | all over the limit or repeats | none | unchanged |

**Time complexity:** O(n²), where n is the number of numbers found: `includes` scans the list for every candidate.

**Space complexity:** O(n) for the list.

**Edge cases:** `start > limit` returns `[]`. `start = limit` returns `[start]`, since both moves go above the limit.

**Additional test:** `reachableNumbers(2, 20)` returns thirteen numbers (also asserted in the code above).

#### Improved approach: a `Set` for the repeats check

```js
const assert = require('node:assert/strict');

function reachableNumbersFast(start, limit) {
  if (start > limit) {
    return [];
  }
  const found = [start];
  const seen = new Set([start]);
  for (let i = 0; i < found.length; i += 1) {
    const current = found[i];
    for (const next of [current + 3, current * 2]) {
      if (next <= limit && !seen.has(next)) {
        seen.add(next);
        found.push(next);
      }
    }
  }
  return found;
}

assert.deepEqual(reachableNumbersFast(1, 10), [1, 4, 2, 7, 8, 5, 10]);
assert.deepEqual(reachableNumbersFast(5, 4), []);
assert.deepEqual(reachableNumbersFast(2, 20), [2, 5, 4, 8, 10, 7, 11, 16, 13, 20, 14, 19, 17]);
console.log('Solution 44 (Set version): all tests passed');
```

**Trade-offs:** `seen.has` takes constant time on average, so the total is O(n) time instead of O(n²), at the cost of an extra `Set` of O(n) memory. The order of `found` is unchanged. For lists this small the difference is invisible; it matters for large limits.

### Solution 45: Path Counts for Every Cell

```js
const assert = require('node:assert/strict');

function buildPathTable(rows, columns) {
  // the arrow function runs once per row, so every row is a different array
  const table = Array.from({ length: rows }, () => new Array(columns).fill(1));
  for (let r = 1; r < rows; r += 1) {
    for (let c = 1; c < columns; c += 1) {
      table[r][c] = table[r - 1][c] + table[r][c - 1];
    }
  }
  return table;
}

// Demonstration only, never copy this: one row array stored in every slot.
function buildSharedTable(rows, columns) {
  const table = new Array(rows).fill(new Array(columns).fill(1));
  for (let r = 1; r < rows; r += 1) {
    for (let c = 1; c < columns; c += 1) {
      table[r][c] = table[r - 1][c] + table[r][c - 1];
    }
  }
  return table;
}

assert.deepEqual(buildPathTable(3, 3), [[1, 1, 1], [1, 2, 3], [1, 3, 6]]);
assert.deepEqual(buildPathTable(2, 2), [[1, 1], [1, 2]]);
assert.deepEqual(buildPathTable(1, 4), [[1, 1, 1, 1]]);
assert.equal(buildPathTable(3, 7)[2][6], 28); // additional test: 3 rows, 7 columns
const shared = buildSharedTable(3, 3);
assert.deepEqual(shared, [[1, 3, 6], [1, 3, 6], [1, 3, 6]]); // the trap: one row, three names
assert.equal(shared[0] === shared[2], true);
console.log('Solution 45: all tests passed');
```

**Approach:** Every row needs its own array, because each cell of the table depends on the cell above it in a **different** row. `Array.from({ length: rows }, fn)` calls `fn` for each row, and each call builds a fresh row of ones (`fill(1)` is safe for the cells, which are numbers). The nested loops then fill the cells that are not on the first row or column.

**Dry run (call `buildPathTable(2, 3)`):**

| Step | `r` | `c` | Calculation | `table` |
|---|---|---|---|---|
| start | | | two separate rows of ones | `[[1, 1, 1], [1, 1, 1]]` |
| 1 | 1 | 1 | `table[0][1] + table[1][0]` is `1 + 1` | `[[1, 1, 1], [1, 2, 1]]` |
| 2 | 1 | 2 | `table[0][2] + table[1][1]` is `1 + 2` | `[[1, 1, 1], [1, 2, 3]]` |

**Time complexity:** O(r * c), where r is `rows` and c is `columns`: one addition per inner cell.

**Space complexity:** O(r * c) for the table.

**Edge cases:** With one row or one column there are no inner cells, so the table is all ones. With shared rows the answer **at the bottom-right corner** can still look right (the single row acts like a running total), which is why the test compares the whole table.

**Additional test:** `buildPathTable(3, 7)[2][6]` is `28`, the number of routes across a 3 by 7 grid (also asserted in the code above).

### Solution 46: Tally Every Kind of Value

```js
const assert = require('node:assert/strict');

function tallyValues(values) {
  const tally = new Map();
  for (const value of values) {
    tally.set(value, (tally.get(value) ?? 0) + 1);
  }
  return [...tally];
}

// Demonstration only, never copy this: an object turns every key into text.
function tallyWithObject(values) {
  const counts = {};
  for (const value of values) {
    counts[value] = (counts[value] ?? 0) + 1;
  }
  return Object.entries(counts);
}

assert.deepEqual(tallyValues([1, '1', 1, NaN, NaN, 0, -0]), [[1, 2], ['1', 1], [NaN, 2], [0, 2]]);
assert.deepEqual(tallyValues(['a', 'b', 'a']), [['a', 2], ['b', 1]]);
assert.deepEqual(tallyValues([]), []); // edge case
assert.deepEqual(tallyValues([null, undefined, null]), [[null, 2], [undefined, 1]]); // additional test
assert.deepEqual(tallyWithObject([1, '1', 1]), [['1', 3]]); // the trap: 1 and '1' merged, key is text
assert.equal([NaN].indexOf(NaN), -1); // the trap: an indexOf-based tally never groups NaN
console.log('Solution 46: all tests passed');
```

**Approach:** A `Map` accepts any value as a key and compares keys with the same rule as a `Set`: no type conversion, `NaN` equal to itself, and `0` and `-0` the same key. `tally.get(value)` is `undefined` for a value not seen yet, and `?? 0` supplies the starting count (a count is never `null`, so `??` is exact here). A `Map` remembers insertion order, so spreading it gives the pairs in first-seen order.

**Dry run (call `tallyValues([1, '1', 1, NaN])`):**

| Step | `value` | `tally.get(value)` | New count | `tally` |
|---|---|---|---|---|
| 1 | `1` | `undefined` | 1 | `{1: 1}` |
| 2 | `'1'` | `undefined` (a different key) | 1 | `{1: 1, '1': 1}` |
| 3 | `1` | 1 | 2 | `{1: 2, '1': 1}` |
| 4 | `NaN` | `undefined` | 1 | `{1: 2, '1': 1, NaN: 1}` |

**Time complexity:** O(n) on average, where n is the number of values.

**Space complexity:** O(k) for the map, where k is the number of distinct values.

**Edge cases:** Empty input gives `[]`. `null` and `undefined` are valid keys and are kept apart. The stored `-0` key becomes `0`.

**Additional test:** `tallyValues([null, undefined, null])` returns `[[null, 2], [undefined, 1]]` (also asserted in the code above).

### Solution 47: Modular Power Past the Safe Limit

```js
const assert = require('node:assert/strict');

function modularPowerBig(base, exponent, modulus) {
  let result = 1n % modulus; // 1n % 1n is 0n, so a modulus of 1n gives 0n
  let currentBase = base % modulus;
  let remaining = exponent;
  while (remaining > 0n) {
    if (remaining % 2n === 1n) {
      result = (result * currentBase) % modulus; // an odd exponent: take one factor
    }
    currentBase = (currentBase * currentBase) % modulus; // square the base
    remaining = remaining / 2n; // BigInt division drops the fraction
  }
  return result;
}

// Demonstration only: the same loop with ordinary numbers.
function modularPowerNumber(base, exponent, modulus) {
  let result = 1 % modulus;
  let currentBase = base % modulus;
  let remaining = exponent;
  while (remaining > 0) {
    if (remaining % 2 === 1) {
      result = (result * currentBase) % modulus;
    }
    currentBase = (currentBase * currentBase) % modulus;
    remaining = Math.floor(remaining / 2);
  }
  return result;
}

assert.equal(modularPowerBig(2n, 10n, 1000n), 24n);
assert.equal(modularPowerBig(2n, 1000000n, 1000000007n), 235042059n); // about 20 loop steps
assert.equal(modularPowerBig(123456789n, 987654321n, 1000000007n), 652541198n);
assert.equal(modularPowerBig(5n, 0n, 7n), 1n);
assert.equal(modularPowerBig(7n, 128n, 1n), 0n); // edge case: everything is 0 modulo 1
for (const [b, e, m] of [[4n, 13n, 497n], [10n, 18n, 13n], [123n, 45n, 1000n]]) {
  assert.equal(modularPowerBig(b, e, m), (b ** e) % m); // additional test: matches the slow way
}
assert.equal(modularPowerNumber(2, 10, 1000), 24); // fine while the squares stay small
assert.equal(modularPowerNumber(2, 1000000, 1000000007), 482067661); // the trap: wrong, digits were lost
console.log('Solution 47: all tests passed');
```

**Approach:** Writing the exponent in binary, `base ** exponent` is a product of `base ** 1`, `base ** 2`, `base ** 4`, ... for the binary digits that are 1. The loop squares the base each step and multiplies it into the result when the current binary digit is 1. Reducing with `% modulus` after every product keeps all numbers below `modulus * modulus`. With BigInt that product is always exact; with ordinary numbers a product past `2 ** 53` is rounded, and one wrong digit spoils everything after it.

**Dry run (call `modularPowerBig(2n, 10n, 1000n)`):** `10` in binary is `1010`.

| Step | `remaining` | odd? | `result` | `currentBase` after squaring |
|---|---|---|---|---|
| start | 10 | | 1 | 2 |
| 1 | 10 | no | 1 | 4 |
| 2 | 5 | yes | `1 * 4` = 4 | 16 |
| 3 | 2 | no | 4 | 256 |
| 4 | 1 | yes | `4 * 256` = 1024, then `% 1000` = 24 | 65536 % 1000 = 536 |
| end | 0 | | returns `24n` | |

**Time complexity:** O(log e) multiplications, where e is the exponent (one per binary digit); each multiplication works on numbers below the modulus squared.

**Space complexity:** O(1) auxiliary BigInts.

**Edge cases:** An exponent of `0n` skips the loop and returns `1n % modulus`. A modulus of `1n` always gives `0n`. Every BigInt operation here is between two BigInts, so no `TypeError` occurs.

**Additional test:** three more cases are compared with the slow `(b ** e) % m` (also asserted in the code above).

### Solution 48: Parse a Row of Numbers

```js
const assert = require('node:assert/strict');

function parseNumberRow(line) {
  const numbers = [];
  const badPositions = [];
  const cells = line.split(',');
  for (let index = 0; index < cells.length; index += 1) {
    const trimmed = cells[index].trim();
    const value = trimmed === '' ? NaN : Number(trimmed); // Number('') would be 0
    if (Number.isFinite(value)) {
      numbers.push(value);
    } else {
      badPositions.push(index);
    }
  }
  return { numbers, badPositions };
}

assert.deepEqual(parseNumberRow('3, 4.5 ,, x, 12px'), { numbers: [3, 4.5], badPositions: [2, 3, 4] });
assert.deepEqual(parseNumberRow('7'), { numbers: [7], badPositions: [] });
assert.deepEqual(parseNumberRow(''), { numbers: [], badPositions: [0] });
assert.deepEqual(parseNumberRow('0, -2'), { numbers: [0, -2], badPositions: [] });
assert.deepEqual(parseNumberRow('1e3, Infinity'), { numbers: [1000], badPositions: [1] }); // additional test
assert.equal(Number(''), 0); // the trap: blank text becomes a zero
assert.equal(parseInt('12px', 10), 12); // the trap: junk after the digits is ignored
assert.deepEqual('3,4'.split(',').map(parseInt), [3, NaN]); // the trap: map passes the index as radix
console.log('Solution 48: all tests passed');
```

**Approach:** Each cell goes through the same small pipeline: trim the spaces, turn blank text into `NaN` **before** converting, convert with `Number` (which rejects `'12px'` instead of reading part of it), and accept only a finite result. Using `Number.isFinite` rather than a truthiness test keeps a real `0` valid. The cell's index is kept, so bad cells can be reported by position.

**Dry run (call `parseNumberRow('3,,x')`):**

| Step | `index` | `trimmed` | `value` | Action |
|---|---|---|---|---|
| 1 | 0 | `'3'` | 3 | finite: `numbers = [3]` |
| 2 | 1 | `''` | `NaN` (set directly) | `badPositions = [1]` |
| 3 | 2 | `'x'` | `Number('x')` is `NaN` | `badPositions = [1, 2]` |

**Time complexity:** O(n), where n is the length of the line.

**Space complexity:** O(n) for the cells and the two results.

**Edge cases:** `''` is one blank cell, so position 0 is bad. `'Infinity'` converts but is not finite, so it is bad. `Number` also accepts forms such as `'0x10'` (16) and `'1e3'` (1000); the problem accepts whatever `Number` accepts.

**Additional test:** `parseNumberRow('1e3, Infinity')` returns `{ numbers: [1000], badPositions: [1] }` (also asserted in the code above).

### Solution 49: Two Prices That Hit the Budget

```js
const assert = require('node:assert/strict');

function findPricePair(prices, budget) {
  for (let j = 1; j < prices.length; j += 1) {
    for (let i = 0; i < j; i += 1) {
      if (Math.abs(prices[i] + prices[j] - budget) < 1e-9) {
        return [i, j];
      }
    }
  }
  return null;
}

assert.deepEqual(findPricePair([19.99, 5.01, 3], 25), [0, 1]);
assert.deepEqual(findPricePair([0.3, 0.1, 0.2], 0.3), [1, 2]);
assert.equal(findPricePair([1, 2], 10), null);
assert.equal(findPricePair([5], 5), null); // an item cannot pair with itself
assert.equal(findPricePair([], 5), null); // edge case
assert.deepEqual(findPricePair([2.5, 2.5], 5), [0, 1]); // additional test: equal prices
assert.notEqual(0.1 + 0.2, 0.3); // the trap: an exact comparison would answer null
console.log('Solution 49: all tests passed');
```

**Approach:** Two loops visit every pair of positions once (`i < j`). Each sum is compared with the budget by the size of the gap, not with `===`. The scan order (`j` first, then `i`) decides which pair is returned when several exist.

**Dry run (call `findPricePair([0.3, 0.1, 0.2], 0.3)`):**

| Step | `j` | `i` | Sum | Gap to `0.3` | Result |
|---|---|---|---|---|---|
| 1 | 1 | 0 | `0.3 + 0.1` = 0.4 | 0.1 | no |
| 2 | 2 | 0 | `0.3 + 0.2` = 0.5 | 0.2 | no |
| 3 | 2 | 1 | `0.1 + 0.2` = 0.30000000000000004 | about `5.5e-17` | `return [1, 2]` |

**Time complexity:** O(n²), where n is the number of prices: up to n(n-1)/2 pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two prices gives `null`. Equal prices at different positions can pair. A budget made of two negative prices works the same way.

**Additional test:** `findPricePair([2.5, 2.5], 5)` returns `[0, 1]` (also asserted in the code above).

#### Improved approach: whole cents in a `Map`

```js
const assert = require('node:assert/strict');

function findPricePairFast(prices, budget) {
  const budgetCents = Math.round(budget * 100);
  const firstIndexOfCents = new Map();
  for (let j = 0; j < prices.length; j += 1) {
    const cents = Math.round(prices[j] * 100);
    const partner = firstIndexOfCents.get(budgetCents - cents);
    if (partner !== undefined) {
      return [partner, j]; // compare with undefined: a partner at index 0 is falsy but real
    }
    if (!firstIndexOfCents.has(cents)) {
      firstIndexOfCents.set(cents, j);
    }
  }
  return null;
}

assert.deepEqual(findPricePairFast([19.99, 5.01, 3], 25), [0, 1]);
assert.deepEqual(findPricePairFast([0.3, 0.1, 0.2], 0.3), [1, 2]);
assert.equal(findPricePairFast([1, 2], 10), null);
assert.equal(findPricePairFast([5], 5), null);
assert.deepEqual(findPricePairFast([2.5, 2.5], 5), [0, 1]);
console.log('Solution 49 (cents version): all tests passed');
```

**Trade-offs:** Converting to whole cents makes the amounts exact integers, so the `Map` can look up "the price that completes this one" in constant time: O(n) time and O(n) space instead of O(n²). It requires prices with at most two decimals (the nested-loop version works for any decimals within the tolerance). It returns the same pair as the loops: the smallest `j`, and the earliest `i` for that `j`.

### Solution 50: Summarize Messy Readings

```js
const assert = require('node:assert/strict');

function toValidNumber(reading) {
  if (typeof reading === 'number') {
    return Number.isFinite(reading) ? reading : null;
  }
  if (typeof reading === 'string' && reading.trim() !== '') {
    const converted = Number(reading);
    return Number.isFinite(converted) ? converted : null;
  }
  return null; // null, undefined, booleans, arrays, blank text
}

function roundSixPlaces(value) {
  const rounded = Math.round(Math.abs(value) * 1e6 + 1e-9) / 1e6; // ties away from zero
  return value < 0 ? 0 - rounded : rounded;
}

function noMinusZero(value) {
  return value === 0 ? 0 : value;
}

function summarizeReadings(readings) {
  let count = 0;
  let total = 0;
  let min = null;
  let max = null;
  for (const reading of readings) {
    const value = toValidNumber(reading);
    if (value === null) {
      continue; // not "if (!value)": a real 0 is a valid reading
    }
    count += 1;
    total += value;
    if (min === null || value < min) {
      min = value;
    }
    if (max === null || value > max) {
      max = value;
    }
  }
  if (count === 0) {
    return { count: 0, sum: 0, average: null, min: null, max: null };
  }
  return {
    count,
    sum: roundSixPlaces(total),
    average: roundSixPlaces(total / count),
    min: noMinusZero(min),
    max: noMinusZero(max),
  };
}

assert.deepEqual(
  summarizeReadings([0.1, 0.2, '0.3', null, 'n/a', '', NaN, undefined, -0, '0']),
  { count: 5, sum: 0.6, average: 0.12, min: 0, max: 0.3 },
);
assert.deepEqual(
  summarizeReadings(['10', 4, '  2.5  ', true, [7]]),
  { count: 3, sum: 16.5, average: 5.5, min: 2.5, max: 10 },
);
assert.deepEqual(summarizeReadings([null, '', 'n/a']), { count: 0, sum: 0, average: null, min: null, max: null });
assert.deepEqual(summarizeReadings([]), { count: 0, sum: 0, average: null, min: null, max: null }); // edge case
assert.deepEqual(
  summarizeReadings([-2.5, -1]),
  { count: 2, sum: -3.5, average: -1.75, min: -2.5, max: -1 },
); // additional test: negatives
assert.equal(Number(''), 0); // the traps this function avoids
assert.equal(Number(true), 1);
assert.equal(Number([7]), 7);
assert.equal(0.1 + 0.2 + 0.3 === 0.6, false);
console.log('Solution 50: all tests passed');
```

**Approach:** The work splits into small safe pieces. `toValidNumber` decides what counts: only numbers and non-blank texts may be converted, which keeps `true`, `[7]`, `null` and `''` out (`Number` would turn them into `1`, `7`, `0` and `0`). The loop skips invalid readings with `=== null`, so a real `0` stays. Rounding to six places hides float drift in the sum, with ties going away from zero, and `noMinusZero` replaces a `-0` extreme by `0`.

**Dry run (call `summarizeReadings([0.1, '0.3', null, -0])`):**

| Step | `reading` | `toValidNumber` | `count` | `total` | `min` | `max` |
|---|---|---|---|---|---|---|
| start | | | 0 | 0 | null | null |
| 1 | `0.1` | 0.1 | 1 | 0.1 | 0.1 | 0.1 |
| 2 | `'0.3'` | 0.3 | 2 | 0.4 | 0.1 | 0.3 |
| 3 | `null` | `null`, skipped | 2 | 0.4 | 0.1 | 0.3 |
| 4 | `-0` | -0 | 3 | 0.4 | -0 (`-0 < 0.1`) | 0.3 |
| end | | | | | returned as `0` | `{ count: 3, sum: 0.4, average: 0.133333, min: 0, max: 0.3 }` |

**Time complexity:** O(n), where n is the number of readings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No valid reading gives the documented empty summary. A single valid reading has `min` equal to `max`. The infinities and `NaN` are ignored, not summed.

**Additional test:** `summarizeReadings([-2.5, -1])` returns `{ count: 2, sum: -3.5, average: -1.75, min: -2.5, max: -1 }` (also asserted in the code above).
