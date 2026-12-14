# Basic Recursion Intuition: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 2**
> **Prerequisites:** [Divisibility, Factors, Primes, GCD and LCM](../07-primes-factors-gcd-lcm/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Split a problem into a base case, a smaller problem and a combine step, and write that as a function that calls itself.
- Choose a base case answer that fits the combine step (`0` for adding, `1` for multiplying, `''` for joining text).
- Draw an indented call trace and say which work runs on the way down and which on the way up.
- Make a problem smaller in the right way: `n - 1`, half of `n`, a number without its last digit, text or a list without its first item, a narrower range, a pair `(b, a % b)`, or the next link of a chain.
- Check that every recursive call moves towards the base case, and fix a missing return, a wrong base value and a step that skips the base case.
- Carry an answer **down** through a parameter instead of building it on the way **up**.
- Compare a loop with its recursive version and translate one into the other.
- Solve digit, text, list and chain problems with one recursive call per run.
- State the time and auxiliary space of a linear recursion, with `n` defined.

## The concept in brief

A recursive function solves a problem by solving a **smaller copy of the same problem** and then taking one more step. It needs a **base case**, the smallest input, which it answers directly, and a **recursive case**, which calls the function on a smaller input and **combines** the answer. Code before the recursive call runs on the way down, code after it runs on the way back up, and each call has its own parameters. In this topic every function makes at most one recursive call per run. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
function solve(problem):
    if the problem is the smallest case:     1. base case first
        return its answer
    smaller = solve(a smaller version)       2. the recursive call
    return combine(problem, smaller)         3. combine, and RETURN it
```

Base answers: `0` for adding, `1` for multiplying, `''` for joining text. Common ways to shrink: `n - 1`, `Math.floor(n / 2)`, `Math.floor(n / 10)`, `text.slice(1)`, `list.slice(1)`, `(b, a % b)`.

**The practice template.** Every problem gives a function to fill in. Check your work with `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example. Arrays and objects are compared with `assert.deepEqual`.

**Trace notation.** One line per call, indented two spaces deeper than the call that made it. When a call finishes, write a `returns` line lined up with it, after the calls it made.

**Cost.** For a linear recursion with `n` levels, time is O(n) calls and auxiliary space is O(n) waiting calls. Each solution says what `n` is. When a function uses `slice` on text or lists, every call copies part of the data, so the work counted in copied characters is larger; the solutions say so.

## Worked examples

### Worked Example 1: Cups in a Tower

**Restate the task.** A tower of cups has 1 cup in the top row, and each row below has 2 more cups than the row above it: 1, 3, 5, and so on. Write `cupsInRows(rows)` so that it returns the total number of cups in a tower with that many rows. For 3 rows: `1 + 3 + 5 = 9`.

**Inputs and output.** Input: `rows`, a whole number, `0 <= rows <= 1000`. Output: the number of cups (0 for no rows).

**Solve it by hand first.** Row number `k` (counting from the top) has `2 * k - 1` cups. A tower with `rows` rows is the **bottom row** plus a tower with `rows - 1` rows. That is the smaller problem. A tower with no rows has no cups, which is the base case.

**Plan in pseudocode.**

```text
cupsInRows(rows):
    if rows is 0: return 0
    bottomRow = 2 * rows - 1
    return bottomRow + cupsInRows(rows - 1)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function cupsInRows(rows) {
  if (rows === 0) {
    return 0;
  }
  const cupsInBottomRow = 2 * rows - 1;
  return cupsInBottomRow + cupsInRows(rows - 1);
}

assert.equal(cupsInRows(3), 9);
assert.equal(cupsInRows(1), 1);
assert.equal(cupsInRows(0), 0);
assert.equal(cupsInRows(10), 100);
console.log('cupsInRows(3) is', cupsInRows(3));
```

```output
cupsInRows(3) is 9
```

**Trace of `cupsInRows(3)`.**

```text
cupsInRows(3)
  cupsInRows(2)
    cupsInRows(1)
      cupsInRows(0)
      returns 0
    returns 1 + 0 = 1
  returns 3 + 1 = 4
returns 5 + 4 = 9
```

**Why this shape?** The base case `0` fits the combine step (adding). The arguments 3, 2, 1, 0 reach the base case. The test with `10` shows a pattern: 10 rows hold 100 cups, because the sum of the first `k` odd numbers is `k * k`. A good test can double as a way to spot a pattern.

### Worked Example 2: All Digits Odd

**Restate the task.** Write `allDigitsOdd(n)` so that it returns `true` when every digit of `n` is odd and `false` otherwise. `135` gives `true`; `1352` gives `false` because of the 2.

**Inputs and output.** Input: `n`, a whole number, `1 <= n <= 1000000000`. Output: a boolean.

**Solve it by hand first.** Look at the last digit. If it is even, the answer is `false` right away, whatever the other digits are. If it is odd, the answer is the answer for the number without its last digit. When all digits are used up (`n` is `0`) nothing was even, so the answer is `true`. This is a base case that answers `true`, and a recursive case that sometimes stops early with `false`.

**Plan in pseudocode.**

```text
allDigitsOdd(n):
    if n is 0: return true            nothing left to disprove
    if last digit is even: return false
    return allDigitsOdd(n without its last digit)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function allDigitsOdd(n) {
  if (n === 0) {
    return true;
  }
  const lastDigit = n % 10;
  if (lastDigit % 2 === 0) {
    return false;
  }
  return allDigitsOdd(Math.floor(n / 10));
}

assert.equal(allDigitsOdd(135), true);
assert.equal(allDigitsOdd(1352), false);
assert.equal(allDigitsOdd(7), true);
assert.equal(allDigitsOdd(20), false);
console.log('allDigitsOdd(135) is', allDigitsOdd(135));
console.log('allDigitsOdd(1352) is', allDigitsOdd(1352));
```

```output
allDigitsOdd(135) is true
allDigitsOdd(1352) is false
```

**Trace of `allDigitsOdd(1352)`.**

```text
allDigitsOdd(1352)
returns false
```

The last digit 2 is even, so the function stops at the first call and there are only two lines. For `135` the trace is `allDigitsOdd(135)`, `allDigitsOdd(13)`, `allDigitsOdd(1)`, `allDigitsOdd(0)` with `returns true` coming all the way back up.

**Why this shape?** A recursive function may stop early. The call for `20` never reaches `n === 0`, because the first digit it looks at is `0`, which is even. The constraint `n >= 1` avoids the question of whether `0` counts as an odd-digit number.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse earlier ones.
3. **For every problem:**
   - Read the description and the example. Before you code, answer the three questions in writing: what is the base case, how does the problem get smaller, how do I combine?
   - Draw the indented trace of the first example on paper.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line for each example. Test the smallest input as well.
   - Write your code and run `node problem-01.js`. A `RangeError` means the calls never reach the base case: write out the sequence of arguments.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - After a passing version (or an honest attempt) open the matching solution and compare the trace.
4. **Every solution is recursive.** Problems 14 to 16 show broken code inside `text` blocks: read it, do not paste it. Problem 32 shows a loop and asks for its recursive twin.
5. **Printing.** Only Problem 19 prints. Everywhere else the function returns its answer.
6. **Arrays and objects.** Problems 25 to 29, 40, 42, 47, 48 and 50 use arrays (lists in square brackets). Problems 41, 48 and 49 use a **chain**: an object with a `value` and a `next` that is another chain or `null`. Each is explained where it first appears.
7. **Extra parameters.** Problems 33 and 45 carry a second value down through a parameter with a default. The next topics study this idea further.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Repeat a Word | Beginner | base case on text, joining after the call |
| 2 | Sum of Squares | Beginner | the sum pattern with a different term |
| 3 | Factorial | Beginner | a product, and base answer 1 |
| 4 | Countdown Text | Beginner | work before the call; a base case of one item |
| 5 | Count Up Text | Beginner | work after the call |
| 6 | Power | Beginner | two parameters, only one shrinks |
| 7 | Digit Sum | Beginner | dropping the last digit |
| 8 | Digit Count | Beginner | a base case at one digit, not at zero |
| 9 | Length of a Text | Beginner | `slice(1)` as the smaller problem |
| 10 | Mirror Text | Beginner | wrapping the recursive answer on both sides |
| 11 | Count the Calls | Beginner | counting the calls of a recursion |
| 12 | Even or Odd by Subtracting | Beginner | two base cases and a step of 2 |
| 13 | Palindrome Text | Beginner | shrinking from both ends |
| 14 | Fix the Missing Return | Beginner | the bug of an unreturned recursive result |
| 15 | Fix the Wrong Base Value | Beginner | a base answer that breaks the combine step |
| 16 | Fix the Skipped Base Case | Beginner | a step that jumps over the base case |
| 17 | Count a Letter | Beginner | a combine step with a condition |
| 18 | Handshakes | Beginner | turning a story into a recurrence |
| 19 | Down Then Up | Beginner | work both before and after the call |
| 20 | Sum Between Two Numbers | Beginner | shrinking a range, and an empty range |
| 21 | Euclid's GCD | Basic | recursion with no combine step |
| 22 | Binary Text | Basic | halving, and building text on the way up |
| 23 | Steps to Zero | Basic | a rule that picks the step, counting calls |
| 24 | Digital Root | Basic | recursing on a transformed input |
| 25 | Sum of a List | Basic | `list.slice(1)` and an empty-list base case |
| 26 | Largest in a List | Basic | combining with `Math.max`, base case of one item |
| 27 | List Contains a Value | Basic | stopping early with `true` |
| 28 | Is the List Sorted | Basic | comparing the first two items |
| 29 | Reverse a List | Basic | building a new list without changing the old one |
| 30 | Dashes Between Letters | Basic | a base case that avoids a trailing separator |
| 31 | Fast Power | Intermediate | halving the exponent with one stored call |
| 32 | Translate the Loop | Intermediate | loop parts become base case, step and combine |
| 33 | Carry the Answer Down | Intermediate | an accumulator parameter |
| 34 | Power of Two Check | Intermediate | halving with early `false` |
| 35 | Collapse Repeats | Intermediate | looking at the first two letters |
| 36 | Every Other Letter | Intermediate | shrinking by two |
| 37 | Common Prefix | Intermediate | two inputs shrinking together |
| 38 | Subsequence Check | Intermediate | advancing one or both inputs |
| 39 | Binary Text to Number | Intermediate | shrinking from the last letter |
| 40 | Spell the Digits | Intermediate | a lookup table and reading order |
| 41 | Sum of a Chain | Medium | a chain of objects, `null` as the base case |
| 42 | Merge Two Sorted Lists | Medium | choosing which input to shrink |
| 43 | Josephus Survivor | Medium | finding a recurrence by working back from the answer |
| 44 | Thousands Separators | Medium | shrinking by 1000, padding on the way up |
| 45 | Run-Length Text | Medium | a count carried down, text built on the way up |
| 46 | Modular Power | Medium | fast power that stays inside safe integers |
| 47 | GCD of a List | Medium | a recursive function that calls another recursive function |
| 48 | Chain to Reversed List | Medium | the answer assembled after the call, in reverse |
| 49 | Remove from a Chain | Medium | rebuilding a chain without some links |
| 50 | Write the Trace | Medium | a recursion that returns two things and writes its own trace |

## Problems

### Problem 01: Repeat a Word

- **Difficulty:** Beginner
- **Concepts:** base case, recursive call, joining text
- **Problem description:** Write `repeatWord` so that it returns a word joined to itself a given number of times, without using the built-in `repeat`. Think of it as a smaller problem: repeating a word 3 times is the word followed by the word repeated 2 times. The smallest case is repeating it 0 times, which gives the empty text `''`. This is your first function that calls itself.
- **Input:** `word`, a text, and `times`, a whole number of repetitions.
- **Output:** a text made of `word` written `times` times in a row.
- **Constraints:** `0 <= times <= 1000`. `word` can be any text, including `''`.
- **Example:**

  ```text
  Input:  repeatWord('ha', 3)
  Output: 'hahaha'
  Input:  repeatWord('go', 0)
  Output: ''
  ```

- **Explanation:** `repeatWord('ha', 3)` is `'ha'` followed by `repeatWord('ha', 2)`, which is `'ha'` followed by `repeatWord('ha', 1)`, and so on. After three words the number of repetitions left is 0, and that call returns `''`.
- **Hints:**
  - **Hint 1:** What is the answer when `times` is 0, so there is nothing left to repeat?
  - **Hint 2:** If a call for `times - 1` already gives you the right text, what do you add to it?
  - **Hint 3:** If `times` is 0 return `''`. Otherwise return `word` joined to the result of `repeatWord(word, times - 1)`.
- **Starter code:**

  ```js
  function repeatWord(word, times) {
    // TODO: return word repeated times times, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Sum of Squares

- **Difficulty:** Beginner
- **Concepts:** the sum pattern, a different term in the combine step
- **Problem description:** Write `sumOfSquaresTo` so that it returns `1 * 1 + 2 * 2 + ... + n * n`. The shape is the same as the sum of 1 to `n` from the lesson, but the number added in each step is `n * n` instead of `n`. The sum for `n` is `n * n` plus the sum for `n - 1`, and the sum for `0` is `0`. Draw the indented trace for `n = 3` before you code.
- **Input:** `n`, a whole number.
- **Output:** the sum of the squares of the whole numbers from 1 to `n`.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  sumOfSquaresTo(3)
  Output: 14
  Input:  sumOfSquaresTo(0)
  Output: 0
  ```

- **Explanation:** `1 + 4 + 9` is 14. For `n = 0` there is nothing to add, and the function must answer `0` at once.
- **Hints:**
  - **Hint 1:** What is the sum of the squares when `n` is 0?
  - **Hint 2:** What does the call for `n - 1` already contain, and what is left to add for `n`?
  - **Hint 3:** If `n` is 0 return 0. Otherwise return `n * n` plus `sumOfSquaresTo(n - 1)`.
- **Starter code:**

  ```js
  function sumOfSquaresTo(n) {
    // TODO: return 1*1 + 2*2 + ... + n*n, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Factorial

- **Difficulty:** Beginner
- **Concepts:** a product in the combine step, base answer `1`
- **Problem description:** Write `factorialOf` so that it returns `n!`, the product `1 * 2 * 3 * ... * n`. By definition `0!` is `1`, which is the answer for "multiply nothing" and also the value that leaves a product unchanged. The factorial of `n` is `n` times the factorial of `n - 1`.
- **Input:** `n`, a whole number.
- **Output:** the factorial of `n`.
- **Constraints:** `0 <= n <= 15` (the answer stays a safe whole number).
- **Example:**

  ```text
  Input:  factorialOf(5)
  Output: 120
  Input:  factorialOf(0)
  Output: 1
  ```

- **Explanation:** `5 * 4 * 3 * 2 * 1` is 120. For `0` the function must return `1`, not `0`. A base answer of `0` would turn every product into `0`.
- **Hints:**
  - **Hint 1:** Which value of `n` is the smallest, and what is its factorial?
  - **Hint 2:** Write `5!` using `4!`. Which operation joins `5` and `4!`?
  - **Hint 3:** If `n` is 0 return 1. Otherwise return `n * factorialOf(n - 1)`.
- **Starter code:**

  ```js
  function factorialOf(n) {
    // TODO: return n! using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Countdown Text

- **Difficulty:** Beginner
- **Concepts:** work before the call, a base case of one item
- **Problem description:** Write `countdownText` so that it returns the numbers from `n` down to 1 as one text, separated by single spaces, with no space at the end. The function puts `n` at the front and then asks itself for the rest. Predict first: if the function must not leave a trailing space, what should `countdownText(1)` return, and why is it a better base case than `0` here?
- **Input:** `n`, a whole number.
- **Output:** a text such as `'3 2 1'`.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  countdownText(3)
  Output: '3 2 1'
  Input:  countdownText(1)
  Output: '1'
  ```

- **Explanation:** For 3, the text starts with `'3 '` and continues with the text for 2, which starts with `'2 '` and continues with the text for 1. The text for 1 is just `'1'`.
- **Hints:**
  - **Hint 1:** For which `n` is the answer one number with no space?
  - **Hint 2:** The first number of the text for `n` is `n` itself. What follows it?
  - **Hint 3:** If `n` is 1 return `'1'`. Otherwise return `n`, then a space, then `countdownText(n - 1)`, joined together.
- **Starter code:**

  ```js
  function countdownText(n) {
    // TODO: return the numbers n, n-1, ..., 1 separated by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count Up Text

- **Difficulty:** Beginner
- **Concepts:** work after the call
- **Problem description:** Write `countUpText` so that it returns the numbers from 1 up to `n` as one text, separated by single spaces. This is the mirror of Problem 04, and it needs the opposite order of work: the numbers have to be joined **after** the recursive call returns. Predict first: when `countUpText(3)` runs, which call finishes first, and which number is already in the text by then?
- **Input:** `n`, a whole number.
- **Output:** a text such as `'1 2 3'`.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  countUpText(3)
  Output: '1 2 3'
  Input:  countUpText(1)
  Output: '1'
  ```

- **Explanation:** The text for 3 is the text for 2 (`'1 2'`) followed by a space and `3`. The text for 2 is the text for 1 (`'1'`) followed by a space and `2`. So `3` is added last, after the smaller calls have finished.
- **Hints:**
  - **Hint 1:** Which number must be written first, and which call knows it?
  - **Hint 2:** The text for `n - 1` already holds every number below `n`. What is missing?
  - **Hint 3:** If `n` is 1 return `'1'`. Otherwise return `countUpText(n - 1)`, then a space, then `n`.
- **Starter code:**

  ```js
  function countUpText(n) {
    // TODO: return the numbers 1, 2, ..., n separated by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Power

- **Difficulty:** Beginner
- **Concepts:** two parameters where only one shrinks
- **Problem description:** Write `raisedToPower` so that it returns `base` multiplied by itself `exponent` times, without using `**` or `Math.pow`. `2` to the power `3` is `2 * 2 * 2`. The smaller problem lowers the exponent by 1 and leaves the base alone: `base` to the power `exponent` is `base` times `base` to the power `exponent - 1`. The base case is exponent 0, where the answer is 1 (multiplying nothing).
- **Input:** `base`, a whole number, and `exponent`, a whole number.
- **Output:** `base` raised to the power `exponent`.
- **Constraints:** `0 <= base <= 10` and `0 <= exponent <= 15`.
- **Example:**

  ```text
  Input:  raisedToPower(2, 10)
  Output: 1024
  Input:  raisedToPower(7, 0)
  Output: 1
  ```

- **Explanation:** `raisedToPower(2, 10)` is `2 * raisedToPower(2, 9)`, and so on down to `raisedToPower(2, 0)`, which is 1. That is ten multiplications by 2, which gives 1024.
- **Hints:**
  - **Hint 1:** What is any number to the power 0?
  - **Hint 2:** Which of the two parameters changes in the recursive call, and which stays the same?
  - **Hint 3:** If `exponent` is 0 return 1. Otherwise return `base * raisedToPower(base, exponent - 1)`.
- **Starter code:**

  ```js
  function raisedToPower(base, exponent) {
    // TODO: return base to the power exponent, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Digit Sum

- **Difficulty:** Beginner
- **Concepts:** dropping the last digit as the smaller problem
- **Problem description:** Write `digitSumOf` so that it returns the sum of the digits of a number, with no loop. In the digit-manipulation topic a loop peeled digits one at a time. Here the recursion does the peeling: the digit sum of `n` is the last digit (`n % 10`) plus the digit sum of the number without its last digit (`Math.floor(n / 10)`). A number with no digits left is `0`, and its digit sum is `0`.
- **Input:** `n`, a whole number.
- **Output:** the sum of the digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitSumOf(4705)
  Output: 16
  Input:  digitSumOf(0)
  Output: 0
  ```

- **Explanation:** `4705` splits into the last digit 5 and the rest 470. `470` splits into 0 and 47, and so on: `5 + 0 + 7 + 4` is 16. For `0` the base case answers 0 at once.
- **Hints:**
  - **Hint 1:** What is the digit sum of a number that has run out of digits, `0`?
  - **Hint 2:** Which two expressions give the last digit and the number without it?
  - **Hint 3:** If `n` is 0 return 0. Otherwise return `n % 10` plus `digitSumOf(Math.floor(n / 10))`.
- **Starter code:**

  ```js
  function digitSumOf(n) {
    // TODO: return the sum of the digits of n, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Digit Count

- **Difficulty:** Beginner
- **Concepts:** a base case at one digit instead of zero
- **Problem description:** Write `digitCountOf` so that it returns how many digits a whole number has. This time the base case is not `0`. Predict first: if the base case were "`n` is 0 returns 0", what would `digitCountOf(0)` return, and is that right? A better base case is "a number below 10 has exactly one digit". Every other number has one more digit than the number without its last digit.
- **Input:** `n`, a whole number.
- **Output:** the number of digits of `n`. The number `0` has one digit.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitCountOf(4705)
  Output: 4
  Input:  digitCountOf(0)
  Output: 1
  ```

- **Explanation:** `4705` has one more digit than `470`, which has one more than `47`, which has one more than `4`. The number `4` is below 10, so it has one digit, and the total is 4. For `0` the base case gives 1, as it should.
- **Hints:**
  - **Hint 1:** For which numbers can you answer with no recursion at all?
  - **Hint 2:** How many digits does `Math.floor(n / 10)` have compared with `n`?
  - **Hint 3:** If `n` is below 10 return 1. Otherwise return 1 plus `digitCountOf(Math.floor(n / 10))`.
- **Starter code:**

  ```js
  function digitCountOf(n) {
    // TODO: return how many digits n has, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Length of a Text

- **Difficulty:** Beginner
- **Concepts:** `slice(1)` as the smaller problem, an empty text as the base case
- **Problem description:** Write `lengthOfText` so that it returns the number of characters in a text **without** using the `.length` property. The smaller problem is the text without its first character, which is `text.slice(1)`. The length of a text is 1 plus the length of that smaller text. The smallest text is the empty text `''`, and its length is 0. Test for the empty text with `text === ''`.
- **Input:** `text`, a text of any characters.
- **Output:** the number of characters in `text`.
- **Constraints:** `0 <= number of characters <= 1000`.
- **Example:**

  ```text
  Input:  lengthOfText('hello')
  Output: 5
  Input:  lengthOfText('')
  Output: 0
  ```

- **Explanation:** `'hello'` is one character plus `'ello'`, which is one character plus `'llo'`, and so on until the empty text, which counts 0.
- **Hints:**
  - **Hint 1:** What is the length of the empty text?
  - **Hint 2:** What does `text.slice(1)` give for `'hello'`?
  - **Hint 3:** If `text` is `''` return 0. Otherwise return 1 plus `lengthOfText(text.slice(1))`.
- **Starter code:**

  ```js
  function lengthOfText(text) {
    // TODO: return the number of characters in text, without using .length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Mirror Text

- **Difficulty:** Beginner
- **Concepts:** work on both sides of the recursive answer
- **Problem description:** Write `mirrorText` so that it returns the text followed by the same text reversed: `'abc'` becomes `'abccba'`. The first letter appears at both ends of the answer, with the mirror of the rest of the text in between. So each call puts the same letter **before** and **after** the smaller answer. Predict first: what is the mirror of the empty text?
- **Input:** `text`, a text.
- **Output:** a text twice as long as `text`, reading the same forwards and backwards.
- **Constraints:** `0 <= number of characters <= 500`.
- **Example:**

  ```text
  Input:  mirrorText('abc')
  Output: 'abccba'
  Input:  mirrorText('')
  Output: ''
  ```

- **Explanation:** For `'abc'` the first letter is `'a'` and the rest is `'bc'`, whose mirror is `'bccb'`. Putting `'a'` on both sides gives `'abccba'`.
- **Hints:**
  - **Hint 1:** What does a text with no letters mirror to?
  - **Hint 2:** The mirror of the rest is already correct. Which letter goes on each side of it?
  - **Hint 3:** If `text` is `''` return `''`. Otherwise return the first letter, then `mirrorText(text.slice(1))`, then the first letter again.
- **Starter code:**

  ```js
  function mirrorText(text) {
    // TODO: return text followed by its reverse, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Count the Calls

- **Difficulty:** Beginner
- **Concepts:** tracing, counting the calls of a recursion
- **Problem description:** The lesson's `sumTo(n)` calls itself until `n` reaches 0. Calling `sumTo(3)` makes four calls in total: `sumTo(3)`, `sumTo(2)`, `sumTo(1)` and `sumTo(0)`. Write `callCountOfSumTo` so that it returns how many calls `sumTo(n)` makes, counting the first call and the base-case call. Predict first by drawing the indented trace for `n = 5`. Then notice that the count for `n` is one call (this one) plus the count for `n - 1`, and write that as a recursion of its own.
- **Input:** `n`, the argument given to `sumTo`.
- **Output:** the total number of calls that `sumTo(n)` makes.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  callCountOfSumTo(3)
  Output: 4
  Input:  callCountOfSumTo(0)
  Output: 1
  ```

- **Explanation:** For `n = 3` the calls are for 3, 2, 1 and 0, so 4 calls. For `n = 0` only the base-case call happens, so there is 1.
- **Hints:**
  - **Hint 1:** How many calls does `sumTo(0)` make?
  - **Hint 2:** `sumTo(n)` makes its own call, and then everything that `sumTo(n - 1)` makes.
  - **Hint 3:** If `n` is 0 return 1. Otherwise return 1 plus `callCountOfSumTo(n - 1)`.
- **Starter code:**

  ```js
  function callCountOfSumTo(n) {
    // TODO: return how many calls sumTo(n) makes in total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Even or Odd by Subtracting

- **Difficulty:** Beginner
- **Concepts:** two base cases, a step of 2
- **Problem description:** Write `isEvenBySubtracting` so that it tells whether a whole number is even **without** using `%`. Take away 2 over and over: an even number reaches 0 and an odd number reaches 1. So this function needs two base cases, `0` (even, answer `true`) and `1` (odd, answer `false`). Predict first: what would go wrong if you kept only the base case for 0 and called `isEvenBySubtracting(7)`?
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is even, otherwise `false`.
- **Constraints:** `0 <= n <= 5000`.
- **Example:**

  ```text
  Input:  isEvenBySubtracting(6)
  Output: true
  Input:  isEvenBySubtracting(7)
  Output: false
  ```

- **Explanation:** 6 becomes 4, then 2, then 0, which is even. 7 becomes 5, 3 and 1, which is odd. With only a base case for 0, the calls for 7 would go 5, 3, 1, -1, -3, ... and never stop.
- **Hints:**
  - **Hint 1:** Which two numbers can you answer without any further calls?
  - **Hint 2:** The answer for `n` is the same as the answer for `n - 2`.
  - **Hint 3:** If `n` is 0 return `true`. If `n` is 1 return `false`. Otherwise return `isEvenBySubtracting(n - 2)`.
- **Starter code:**

  ```js
  function isEvenBySubtracting(n) {
    // TODO: return true if n is even, without using %
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Palindrome Text

- **Difficulty:** Beginner
- **Concepts:** shrinking a text from both ends
- **Problem description:** Write `isPalindromeText` so that it tells whether a text reads the same forwards and backwards. Compare the first letter with the last letter. If they differ, the answer is `false` at once. If they match, the answer depends on the **middle** of the text: `text.slice(1, -1)` removes the first and the last letter. A text with 0 or 1 letters is a palindrome, and that is the base case.
- **Input:** `text`, lower-case letters only, no spaces.
- **Output:** `true` if `text` is a palindrome, otherwise `false`.
- **Constraints:** `0 <= number of letters <= 1000`.
- **Example:**

  ```text
  Input:  isPalindromeText('level')
  Output: true
  Input:  isPalindromeText('abca')
  Output: false
  ```

- **Explanation:** In `'level'` the two `l` letters match, so the middle `'eve'` is checked, where the two `e` letters match, so the middle `'v'` is checked, which has one letter. In `'abca'` the first letter `a` equals the last letter `a`, but the middle `'bc'` has `b` and `c`, which differ.
- **Hints:**
  - **Hint 1:** Which texts are palindromes without checking anything?
  - **Hint 2:** What does `text.slice(1, -1)` give for `'level'`?
  - **Hint 3:** If the length is 0 or 1 return `true`. If the first and last letters differ return `false`. Otherwise return `isPalindromeText(text.slice(1, -1))`.
- **Starter code:**

  ```js
  function isPalindromeText(text) {
    // TODO: return true if text reads the same backwards, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Missing Return

- **Difficulty:** Beginner
- **Concepts:** the bug of an unreturned recursive result
- **Problem description:** A learner wrote `sumOfDoublesTo(n)`, which should return `2 + 4 + 6 + ... + 2n`, but `sumOfDoublesTo(3)` prints `undefined` instead of `12`. Read the broken code below, find the problem (the answer for every call above the base case is lost), and write a working version in the starter code. Do not paste the broken code into your file.

  ```text
  function sumOfDoublesTo(n) {
    if (n === 0) {
      return 0;
    }
    sumOfDoublesTo(n - 1) + 2 * n;
  }
  ```

- **Input:** `n`, a whole number.
- **Output:** the sum of the first `n` even numbers, `2 + 4 + ... + 2n`.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  sumOfDoublesTo(3)
  Output: 12
  Input:  sumOfDoublesTo(0)
  Output: 0
  ```

- **Explanation:** `2 + 4 + 6` is 12. In the broken code the last line works out the right number but never hands it back, so the function reaches its closing brace and gives back `undefined`.
- **Hints:**
  - **Hint 1:** What does a function return if it has no `return` on the path it takes?
  - **Hint 2:** Which line of the broken code computes the answer but does not give it back?
  - **Hint 3:** Put the word `return` in front of `sumOfDoublesTo(n - 1) + 2 * n`.
- **Starter code:**

  ```js
  function sumOfDoublesTo(n) {
    // TODO: write a working version that returns 2 + 4 + ... + 2n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Wrong Base Value

- **Difficulty:** Beginner
- **Concepts:** a base answer that does not fit the combine step
- **Problem description:** A learner wrote `digitProductOf(n)`, which should multiply all the digits of `n`, but `digitProductOf(234)` gives `0` instead of `24`. Read the code below and find why every answer is `0`. Then write a working version. Think about what number the last call multiplies by, and which base case is correct for a number with one digit.

  ```text
  function digitProductOf(n) {
    if (n === 0) {
      return 0;
    }
    return (n % 10) * digitProductOf(Math.floor(n / 10));
  }
  ```

- **Input:** `n`, a whole number.
- **Output:** the product of the digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitProductOf(234)
  Output: 24
  Input:  digitProductOf(305)
  Output: 0
  ```

- **Explanation:** `2 * 3 * 4` is 24. For `305` the digit `0` really does make the product `0`. In the broken code the chain always ends at `n === 0`, and multiplying by that returned `0` wipes out every result.
- **Hints:**
  - **Hint 1:** What is the last number that gets multiplied into the answer for 234?
  - **Hint 2:** A product with a `0` as its base answer is always `0`. Which number of digits could be the base case instead?
  - **Hint 3:** Stop when `n` is below 10 and return `n` itself (a one-digit number is its own product). Otherwise multiply the last digit by the product for `Math.floor(n / 10)`.
- **Starter code:**

  ```js
  function digitProductOf(n) {
    // TODO: write a working version that returns the product of the digits of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Skipped Base Case

- **Difficulty:** Beginner
- **Concepts:** a step that jumps over the base case
- **Problem description:** A learner wrote `sumEveryOtherDown(n)`, which should add `n`, then `n - 2`, then `n - 4`, and so on, stopping before the numbers reach 0 or below. For `6` it works, but `sumEveryOtherDown(7)` stops the program with a `RangeError`. Read the code below, write out the arguments for `7`, and find where the sequence jumps over the base case. Then write a working version.

  ```text
  function sumEveryOtherDown(n) {
    if (n === 0) {
      return 0;
    }
    return n + sumEveryOtherDown(n - 2);
  }
  ```

- **Input:** `n`, a whole number.
- **Output:** the sum of `n`, `n - 2`, `n - 4`, ... for all those that are greater than 0.
- **Constraints:** `0 <= n <= 2000`.
- **Example:**

  ```text
  Input:  sumEveryOtherDown(6)
  Output: 12
  Input:  sumEveryOtherDown(7)
  Output: 16
  ```

- **Explanation:** For 6 the numbers are 6, 4, 2, which add up to 12. For 7 they are 7, 5, 3, 1, which add up to 16. In the broken code the arguments for 7 go 7, 5, 3, 1, -1, -3, ... and never equal 0.
- **Hints:**
  - **Hint 1:** Write the arguments for `sumEveryOtherDown(7)` one after the other. Does 0 ever appear?
  - **Hint 2:** The test `n === 0` only catches one exact value. Which test catches every value at or below 0?
  - **Hint 3:** Change the base case to `n <= 0` and keep returning 0.
- **Starter code:**

  ```js
  function sumEveryOtherDown(n) {
    // TODO: write a working version that adds n, n - 2, n - 4, ... while above 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Count a Letter

- **Difficulty:** Beginner
- **Concepts:** a combine step that depends on a condition
- **Problem description:** Write `countLetterIn` so that it returns how many times one letter appears in a text, using recursion and no loop. Look at the first letter of the text. If it equals the letter you are counting, this call adds 1 to the answer for the rest of the text. If not, it adds nothing. The empty text contains the letter 0 times. Upper-case and lower-case letters are different characters.
- **Input:** `text`, a text, and `letter`, a text with exactly one character.
- **Output:** the number of times `letter` appears in `text`.
- **Constraints:** `0 <= number of characters <= 1000`.
- **Example:**

  ```text
  Input:  countLetterIn('banana', 'a')
  Output: 3
  Input:  countLetterIn('hello', 'z')
  Output: 0
  ```

- **Explanation:** In `'banana'` the letter `a` is at the second, fourth and sixth places, so the count is 3. `'hello'` has no `z`, so every call adds nothing.
- **Hints:**
  - **Hint 1:** What is the count in the empty text?
  - **Hint 2:** The first letter either matches or it does not. What does each case add to the count for the rest?
  - **Hint 3:** If `text` is `''` return 0. Otherwise let `restCount` be `countLetterIn(text.slice(1), letter)`. Return `1 + restCount` when `text[0] === letter`, and `restCount` when it does not.
- **Starter code:**

  ```js
  function countLetterIn(text, letter) {
    // TODO: return how many times letter appears in text, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Handshakes

- **Difficulty:** Beginner
- **Concepts:** turning a story into a recurrence
- **Problem description:** At a party, every pair of guests shakes hands exactly once. Write `handshakesAmong` so that it returns the total number of handshakes for a given number of guests. Think of the guests arriving one at a time. When the 4th guest arrives, they shake hands with the 3 guests who are already there. So the handshakes for 4 guests are 3 more than the handshakes for 3 guests. One guest, or none, can shake nobody's hand.
- **Input:** `people`, the number of guests.
- **Output:** the number of handshakes.
- **Constraints:** `0 <= people <= 1000`.
- **Example:**

  ```text
  Input:  handshakesAmong(4)
  Output: 6
  Input:  handshakesAmong(1)
  Output: 0
  ```

- **Explanation:** With 4 guests the handshakes are `3 + 2 + 1 + 0` = 6: the second guest shakes 1 hand, the third guest 2 hands, the fourth guest 3 hands, and the first guest arrives to nobody.
- **Hints:**
  - **Hint 1:** How many handshakes happen with 0 or 1 guests?
  - **Hint 2:** The last guest to arrive shakes hands with everybody who is already there. How many people is that?
  - **Hint 3:** If `people` is 1 or less return 0. Otherwise return `people - 1` plus `handshakesAmong(people - 1)`.
- **Starter code:**

  ```js
  function handshakesAmong(people) {
    // TODO: return how many handshakes happen when every pair shakes hands once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Down Then Up

- **Difficulty:** Beginner
- **Concepts:** work both before and after the recursive call
- **Problem description:** Write `printDownThenUp` so that it prints, one number per line, the numbers `n, n - 1, ..., 1` and then `1, 2, ..., n`. So `printDownThenUp(3)` prints 3, 2, 1, 1, 2, 3. You need only one function and one recursive call. A `console.log` line placed **before** the call runs on the way down, and one placed **after** the call runs on the way back up. Predict first: for `n = 2`, in which order do the four lines appear?
- **Input:** `n`, a whole number.
- **Output:** nothing is returned. The function prints `2 * n` lines. For `n = 0` it prints nothing.
- **Constraints:** `0 <= n <= 500`.
- **Example:**

  ```text
  Input:  printDownThenUp(3)
  Output (printed, one per line): 3 2 1 1 2 3
  Input:  printDownThenUp(0)
  Output (printed): nothing
  ```

- **Explanation:** The call for 3 prints `3` before it calls the call for 2. That call prints `2`, calls the call for 1, which prints `1` and calls the call for 0, which prints nothing and returns. Then the call for 1 prints `1`, the call for 2 prints `2`, and the call for 3 prints `3`.
- **Hints:**
  - **Hint 1:** For which `n` does the function have to do nothing at all?
  - **Hint 2:** Each call prints its own `n` twice. Where must the two `console.log` lines sit relative to the recursive call?
  - **Hint 3:** If `n` is 0 return. Otherwise `console.log(n)`, then call `printDownThenUp(n - 1)`, then `console.log(n)` again.
- **Starter code:**

  ```js
  function printDownThenUp(n) {
    // TODO: print n down to 1, then 1 up to n, one number per line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Sum Between Two Numbers

- **Difficulty:** Beginner
- **Concepts:** shrinking a range, an empty range as the base case
- **Problem description:** Write `sumBetween` so that it returns the sum of all whole numbers from `low` up to `high`, including both ends. Here it is the range that shrinks: the numbers from `low` to `high` are `low` itself plus the numbers from `low + 1` to `high`. The argument `low` goes **up**, but the problem gets smaller because the range gets shorter. When `low` is greater than `high`, the range is empty and its sum is 0.
- **Input:** `low` and `high`, whole numbers (negative numbers are allowed).
- **Output:** the sum of every whole number from `low` to `high`; 0 if `low` is greater than `high`.
- **Constraints:** `-500 <= low <= 500` and `-500 <= high <= 500`.
- **Example:**

  ```text
  Input:  sumBetween(3, 6)
  Output: 18
  Input:  sumBetween(5, 4)
  Output: 0
  ```

- **Explanation:** `3 + 4 + 5 + 6` is 18. For `(5, 4)` the range is empty, because 5 is already above 4, so the answer is 0.
- **Hints:**
  - **Hint 1:** When is there nothing left to add?
  - **Hint 2:** Which argument changes in the recursive call, and in which direction?
  - **Hint 3:** If `low > high` return 0. Otherwise return `low + sumBetween(low + 1, high)`.
- **Starter code:**

  ```js
  function sumBetween(low, high) {
    // TODO: return the sum of the whole numbers from low to high, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Euclid's GCD

- **Difficulty:** Basic
- **Concepts:** recursion with no combine step
- **Problem description:** Write `gcdOf` so that it returns the greatest common divisor of two whole numbers, using Euclid's rule recursively. In the previous topic you wrote this as a loop that kept replacing `(a, b)` by `(b, a % b)`. Here the recursive call does the replacing: the GCD of `a` and `b` is the GCD of `b` and `a % b`, and when `b` is 0 the answer is `a`. There is no combine step, because the smaller call's answer is already the answer. Check how the function behaves when `a` is smaller than `b`.
- **Input:** `a` and `b`, whole numbers.
- **Output:** the greatest common divisor of `a` and `b`.
- **Constraints:** `0 <= a <= 1000000000`, `0 <= b <= 1000000000`, and they are not both 0.
- **Example:**

  ```text
  Input:  gcdOf(48, 18)
  Output: 6
  Input:  gcdOf(18, 48)
  Output: 6
  Input:  gcdOf(7, 0)
  Output: 7
  ```

- **Explanation:** `gcdOf(48, 18)` becomes `gcdOf(18, 12)`, then `gcdOf(12, 6)`, then `gcdOf(6, 0)`, which returns 6. For `gcdOf(18, 48)` the first step is `gcdOf(48, 18 % 48)`, and `18 % 48` is 18, so the arguments swap by themselves.
- **Hints:**
  - **Hint 1:** For which value of `b` can you answer at once, and what is the answer?
  - **Hint 2:** Which two numbers replace `a` and `b` in the next call?
  - **Hint 3:** If `b` is 0 return `a`. Otherwise return `gcdOf(b, a % b)`, with nothing added.
- **Starter code:**

  ```js
  function gcdOf(a, b) {
    // TODO: return the greatest common divisor of a and b, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Binary Text

- **Difficulty:** Basic
- **Concepts:** halving as the smaller problem, building text on the way up
- **Problem description:** Write `toBinaryText` so that it returns a whole number written in binary (base 2), as a text of `'0'` and `'1'` characters. By hand you divide by 2 again and again and read the remainders **from last to first**. Recursion gives that order for free: the binary text of `n` is the binary text of `Math.floor(n / 2)` followed by the last binary digit `n % 2`. A number below 2 is already a single binary digit.
- **Input:** `n`, a whole number.
- **Output:** the binary text of `n`, with no leading zeros (except for `0` itself, which gives `'0'`).
- **Constraints:** `0 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  toBinaryText(10)
  Output: '1010'
  Input:  toBinaryText(0)
  Output: '0'
  ```

- **Explanation:** 10 divided by 2 is 5 remainder 0, 5 divided by 2 is 2 remainder 1, 2 divided by 2 is 1 remainder 0, and 1 is below 2. Reading the digits from the last step back to the first gives `1`, `0`, `1`, `0`.
- **Hints:**
  - **Hint 1:** For which numbers is the binary text just the number itself?
  - **Hint 2:** The remainder `n % 2` is the **last** binary digit. Is it joined before or after the text of the smaller number?
  - **Hint 3:** If `n` is below 2 return `String(n)`. Otherwise return `toBinaryText(Math.floor(n / 2))` joined with `n % 2`.
- **Starter code:**

  ```js
  function toBinaryText(n) {
    // TODO: return n written in binary, as text, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Steps to Zero

- **Difficulty:** Basic
- **Concepts:** a rule that chooses the smaller problem, counting calls
- **Problem description:** Start with a whole number. If it is even, divide it by 2. If it is odd, subtract 1. Repeat until the number is 0. Write `stepsToZero` so that it returns how many steps that takes. Each step is one recursive call, and the **rule** decides which smaller number is passed on. The answer for `n` is 1 more than the answer for the number you get after one step.
- **Input:** `n`, a whole number.
- **Output:** the number of steps needed to reach 0.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  stepsToZero(14)
  Output: 6
  Input:  stepsToZero(0)
  Output: 0
  ```

- **Explanation:** 14 becomes 7 (halved), 6 (minus 1), 3 (halved), 2 (minus 1), 1 (halved), 0 (minus 1). That is 6 steps. For `0` no step is needed.
- **Hints:**
  - **Hint 1:** How many steps does it take to get from 0 to 0?
  - **Hint 2:** Decide with `n % 2` whether this step halves `n` or subtracts 1.
  - **Hint 3:** If `n` is 0 return 0. If `n` is even return `1 + stepsToZero(n / 2)`. Otherwise return `1 + stepsToZero(n - 1)`.
- **Starter code:**

  ```js
  function stepsToZero(n) {
    // TODO: return the number of steps (halve if even, subtract 1 if odd) to reach 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Digital Root

- **Difficulty:** Basic
- **Concepts:** recursing on a transformed input, one recursive function calling another
- **Problem description:** The **digital root** of a number comes from adding its digits, then adding the digits of that sum, and so on until one digit is left. For `493193` the digit sum is `29`, then `11`, then `2`, so the digital root is 2. Write `digitalRootOf` recursively. This time the smaller problem is **not** `n - 1`. It is the digit sum of `n`, which is a smaller number for any number with two or more digits. You may write a small recursive helper for the digit sum, as in Problem 07.
- **Input:** `n`, a whole number.
- **Output:** the single digit that the repeated digit sums end on.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitalRootOf(493193)
  Output: 2
  Input:  digitalRootOf(7)
  Output: 7
  ```

- **Explanation:** `4 + 9 + 3 + 1 + 9 + 3` is 29, `2 + 9` is 11, and `1 + 1` is 2. A number that is already one digit is its own digital root.
- **Hints:**
  - **Hint 1:** For which numbers do you stop and return the number itself?
  - **Hint 2:** Which function from an earlier problem gives you the smaller number?
  - **Hint 3:** If `n` is below 10 return `n`. Otherwise return `digitalRootOf(digitSum)`, where `digitSum` is the sum of the digits of `n`, found with a recursive helper.
- **Starter code:**

  ```js
  function digitalRootOf(n) {
    // TODO: return the digital root of n; a recursive helper for the digit sum is allowed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Sum of a List

- **Difficulty:** Basic
- **Concepts:** `list.slice(1)` as the smaller problem, an empty list as the base case
- **Problem description:** Write `sumOfList` so that it returns the sum of all the numbers in an array, using recursion and no loop. The smaller problem is the list **without its first item**, which is `numbers.slice(1)`. The sum of a list is its first item plus the sum of the rest. The empty list has sum 0. `slice` makes a new array, so the original list is never changed.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** the sum of the numbers.
- **Constraints:** `0 <= numbers.length <= 1000`, each number between `-1000` and `1000`.
- **Example:**

  ```text
  Input:  sumOfList([4, 8, 15])
  Output: 27
  Input:  sumOfList([])
  Output: 0
  ```

- **Explanation:** The first item is 4 and the rest is `[8, 15]`, whose sum is 23. So the answer is `4 + 23`. For the empty list there is no first item, so the function returns 0 without looking at `numbers[0]`.
- **Hints:**
  - **Hint 1:** What is the sum of a list with no items?
  - **Hint 2:** What does `numbers.slice(1)` give for `[4, 8, 15]`?
  - **Hint 3:** If `numbers.length` is 0 return 0. Otherwise return `numbers[0] + sumOfList(numbers.slice(1))`.
- **Starter code:**

  ```js
  function sumOfList(numbers) {
    // TODO: return the sum of the numbers in the array, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Largest in a List

- **Difficulty:** Basic
- **Concepts:** combining with `Math.max`, a base case of one item
- **Problem description:** Write `largestInList` so that it returns the largest number in a non-empty array, using recursion and no loop. The largest of a list is the larger of two things: its first item, and the largest of the rest. The base case is a list with **one** item, because an empty list has no largest number. That is why this function stops at length 1 and not at length 0. Combine the two candidates with `Math.max`.
- **Input:** `numbers`, an array of whole numbers with at least one item.
- **Output:** the largest number in the array.
- **Constraints:** `1 <= numbers.length <= 1000`, each number between `-1000000` and `1000000`.
- **Example:**

  ```text
  Input:  largestInList([3, 9, 4])
  Output: 9
  Input:  largestInList([-8])
  Output: -8
  ```

- **Explanation:** The largest of `[3, 9, 4]` is the larger of 3 and the largest of `[9, 4]`. The largest of `[9, 4]` is the larger of 9 and the largest of `[4]`, and `[4]` is the base case that answers 4.
- **Hints:**
  - **Hint 1:** For which lists can you name the largest number without looking at the rest?
  - **Hint 2:** After the recursive call you hold the largest of the rest. What do you compare it with?
  - **Hint 3:** If `numbers.length` is 1 return `numbers[0]`. Otherwise return `Math.max(numbers[0], largestInList(numbers.slice(1)))`.
- **Starter code:**

  ```js
  function largestInList(numbers) {
    // TODO: return the largest number in the array, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: List Contains a Value

- **Difficulty:** Basic
- **Concepts:** stopping early with `true`
- **Problem description:** Write `listContainsValue` so that it tells whether a value appears anywhere in an array, without using `includes`, `indexOf` or a loop. Look at the first item. If it is the value you want, the answer is `true` right now, and **no further call is made**. If not, the answer is whatever the call on the rest of the list says. An empty list contains nothing, so the base case answers `false`. Compare items with `===`.
- **Input:** `items`, an array of numbers or texts, and `target`, the value to look for.
- **Output:** `true` if some item `=== target`, otherwise `false`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  listContainsValue([5, 8, 2], 8)
  Output: true
  Input:  listContainsValue([5, 8, 2], 9)
  Output: false
  ```

- **Explanation:** For target 8 the first item 5 does not match, so the function asks about `[8, 2]`, whose first item matches and returns `true` immediately. For target 9 no item matches, so the calls reach the empty list, which returns `false`.
- **Hints:**
  - **Hint 1:** What is the answer for an empty list?
  - **Hint 2:** There are two ways the function can finish: the first item matches, or it does not. What does each way return?
  - **Hint 3:** If the list is empty return `false`. If `items[0] === target` return `true`. Otherwise return `listContainsValue(items.slice(1), target)`.
- **Starter code:**

  ```js
  function listContainsValue(items, target) {
    // TODO: return true if target is one of the items, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Is the List Sorted

- **Difficulty:** Basic
- **Concepts:** comparing the first two items, a base case of up to one item
- **Problem description:** Write `isListSorted` so that it tells whether an array of numbers is in order from smallest to largest, where equal neighbours are allowed. A list is sorted when its first item is not larger than its second item **and** the rest of the list (starting at the second item) is sorted. A list with no items or one item has no neighbours to compare, so it is sorted. If the first two items are out of order, answer `false` without any further call.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** `true` if every item is less than or equal to the next one, otherwise `false`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  isListSorted([1, 3, 3, 7])
  Output: true
  Input:  isListSorted([1, 5, 2])
  Output: false
  ```

- **Explanation:** In `[1, 3, 3, 7]` every pair is in order (1 <= 3, 3 <= 3, 3 <= 7). In `[1, 5, 2]` the first pair is fine, but the call for `[5, 2]` finds that 5 is larger than 2.
- **Hints:**
  - **Hint 1:** Which lists can you call sorted without comparing anything?
  - **Hint 2:** Compare `numbers[0]` with `numbers[1]`. What do you answer when the first is larger?
  - **Hint 3:** If the length is 0 or 1 return `true`. If `numbers[0] > numbers[1]` return `false`. Otherwise return `isListSorted(numbers.slice(1))`.
- **Starter code:**

  ```js
  function isListSorted(numbers) {
    // TODO: return true if the numbers are in non-decreasing order, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Reverse a List

- **Difficulty:** Basic
- **Concepts:** building a new list with `concat`, leaving the old list untouched
- **Problem description:** Write `reverseList` so that it returns a **new** array with the items in the opposite order, without using the built-in `reverse` and without changing the original array. This is the list twin of reversing a text: the reverse of a list is the reverse of everything after the first item, with the first item placed at the **end**. `reversedRest.concat([firstItem])` makes a new array that ends with `firstItem`.
- **Input:** `items`, an array of any values.
- **Output:** a new array with the same items in reverse order.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  reverseList([1, 2, 3])
  Output: [3, 2, 1]
  Input:  reverseList([])
  Output: []
  ```

- **Explanation:** The first item of `[1, 2, 3]` is 1 and the rest is `[2, 3]`, whose reverse is `[3, 2]`. Putting 1 at the end gives `[3, 2, 1]`. The empty list is its own reverse.
- **Hints:**
  - **Hint 1:** What is the reverse of the empty list?
  - **Hint 2:** The reverse of the rest is already correct. At which end does the first item go?
  - **Hint 3:** If the list is empty return `[]`. Otherwise return `reverseList(items.slice(1)).concat([items[0]])`.
- **Starter code:**

  ```js
  function reverseList(items) {
    // TODO: return a new array with the items in reverse order, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Dashes Between Letters

- **Difficulty:** Basic
- **Concepts:** a base case that avoids a trailing separator
- **Problem description:** Write `joinWithDashes` so that it returns a text with a dash between every pair of neighbouring letters: `'abc'` becomes `'a-b-c'`. There must be no dash at the start or the end. If the base case were the empty text, every letter would be followed by a dash, including the last one. Predict first: which base case avoids that, and what does `joinWithDashes('x')` have to return?
- **Input:** `text`, a text.
- **Output:** the letters of `text` separated by single dashes.
- **Constraints:** `0 <= number of characters <= 500`.
- **Example:**

  ```text
  Input:  joinWithDashes('abc')
  Output: 'a-b-c'
  Input:  joinWithDashes('x')
  Output: 'x'
  ```

- **Explanation:** `'abc'` is the letter `a`, a dash, and the dashed version of `'bc'`, which is `b`, a dash and the dashed version of `'c'`. The text `'c'` has one letter, so it is returned as it is, with no dash after it.
- **Hints:**
  - **Hint 1:** For which texts is no dash needed at all?
  - **Hint 2:** A dash goes between the first letter and the dashed rest, but only when there **is** a rest.
  - **Hint 3:** If the length is 0 or 1 return `text`. Otherwise return `text[0]`, then `'-'`, then `joinWithDashes(text.slice(1))`.
- **Starter code:**

  ```js
  function joinWithDashes(text) {
    // TODO: return the letters of text separated by dashes, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Fast Power

- **Difficulty:** Intermediate
- **Concepts:** halving the exponent, one recursive call stored in a variable
- **Problem description:** Problem 06 multiplied by the base once per unit of the exponent. Write `fastPower` so that it makes far fewer calls by **halving** the exponent. `base` to the power 10 is `(base to the power 5)` times itself. For an odd exponent such as 11, it is `base` times `(base to the power 5)` times itself. Call the function **once**, keep the answer in a variable such as `half`, and use that variable twice. Writing the call twice would do the same work twice.
- **Input:** `base` and `exponent`, whole numbers.
- **Output:** `base` raised to the power `exponent`.
- **Constraints:** `0 <= base`, `0 <= exponent <= 1000000`, and the answer is below `9007199254740991` (so `exponent` is at most 52 when `base` is 2 or more; `0` and `1` can have a huge exponent).
- **Example:**

  ```text
  Input:  fastPower(3, 5)
  Output: 243
  Input:  fastPower(1, 1000000)
  Output: 1
  ```

- **Explanation:** `fastPower(3, 5)` asks for `fastPower(3, 2)` (5 halved and rounded down), which asks for `fastPower(3, 1)`, which asks for `fastPower(3, 0)`, which is 1. Going back up: `3 * 1 * 1` is 3, then `3 * 3` is 9, then `3 * 9 * 9` is 243. For exponent 1000000 only about twenty calls are needed.
- **Hints:**
  - **Hint 1:** What is the base case, and what does halving 5 give when rounded down?
  - **Hint 2:** When the exponent is even, `half * half` is the answer. What changes when it is odd?
  - **Hint 3:** If `exponent` is 0 return 1. Let `half` be `fastPower(base, Math.floor(exponent / 2))`. Return `half * half` for an even exponent and `base * half * half` for an odd one.
- **Starter code:**

  ```js
  function fastPower(base, exponent) {
    // TODO: return base to the power exponent by halving the exponent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Translate the Loop

- **Difficulty:** Intermediate
- **Concepts:** turning loop parts into a base case, a step and a combine step
- **Problem description:** A jar holds `start` coins and the number of coins doubles every day. Here is a loop that counts the days until the jar holds at least `target` coins:

  ```text
  function daysToReachLoop(start, target) {
    let amount = start;
    let days = 0;
    while (amount < target) {
      amount = amount * 2;
      days = days + 1;
    }
    return days;
  }
  ```

  Write the recursive twin `daysToReach(start, target)`, with no loop. The loop condition turns into the **opposite** test for the base case (stop when `amount >= target`). The update `amount = amount * 2` becomes the argument of the recursive call. The counter `days = days + 1` becomes a `1 +` in the combine step. Notice that the argument **grows**, while the distance to the target shrinks.
- **Input:** `start` and `target`, whole numbers.
- **Output:** the number of days until the jar holds at least `target` coins (0 if it already does).
- **Constraints:** `1 <= start <= 1000` and `1 <= target <= 1000000000`.
- **Example:**

  ```text
  Input:  daysToReach(3, 20)
  Output: 3
  Input:  daysToReach(50, 50)
  Output: 0
  ```

- **Explanation:** 3 coins become 6, 12 and 24, so after 3 days the jar holds at least 20. For `(50, 50)` the jar already holds the target, so no day is needed.
- **Hints:**
  - **Hint 1:** Which test says "no more days are needed"?
  - **Hint 2:** What are the new values of `start` and `target` in the call for tomorrow?
  - **Hint 3:** If `start >= target` return 0. Otherwise return `1 + daysToReach(start * 2, target)`.
- **Starter code:**

  ```js
  function daysToReach(start, target) {
    // TODO: return the number of days for start to double up to at least target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Carry the Answer Down

- **Difficulty:** Intermediate
- **Concepts:** an accumulator parameter, building the answer on the way down
- **Problem description:** So far every answer was built on the way **back up**. Write `reverseDigitsOf` so that the answer is built on the way **down** instead, in a second parameter `built`. Each call moves the last digit of `n` onto the end of `built` (`built * 10 + n % 10`) and passes the number without its last digit. When `n` is 0 every digit has been moved, so `built` is the finished answer, and each call above simply returns what it receives. Predict first: what does `reverseDigitsOf(305)` return, with the default `built = 0`?
- **Input:** `n`, a whole number, and `built`, the partly built answer, which starts as `0` by default.
- **Output:** the digits of `n` in reverse order, as a number. Leading zeros of the result vanish.
- **Constraints:** `0 <= n <= 1000000000`. Callers use only `reverseDigitsOf(n)`.
- **Example:**

  ```text
  Input:  reverseDigitsOf(1234)
  Output: 4321
  Input:  reverseDigitsOf(1200)
  Output: 21
  ```

- **Explanation:** Moving the digits one at a time gives `built` the values 4, 43, 432, 4321. For 1200 the digits 0 and 0 come first, `built` stays 0, then becomes 2 and 21, and a number cannot keep leading zeros.
- **Hints:**
  - **Hint 1:** What is the answer once `n` has no digits left?
  - **Hint 2:** What are the new `n` and the new `built` in the recursive call?
  - **Hint 3:** If `n` is 0 return `built`. Otherwise return `reverseDigitsOf(Math.floor(n / 10), built * 10 + (n % 10))`.
- **Starter code:**

  ```js
  function reverseDigitsOf(n, built = 0) {
    // TODO: return the digits of n reversed, carrying the answer down in built
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Power of Two Check

- **Difficulty:** Intermediate
- **Concepts:** halving with an early `false`
- **Problem description:** Write `isPowerOfTwo` so that it tells whether a whole number is 1, 2, 4, 8, 16, and so on (2 multiplied by itself some number of times, including none). Keep halving: a power of two stays a power of two when you halve it, until you reach 1. If the number is **odd** and not 1, it cannot be a power of two, so the answer is `false` at once. Predict first: what does the function do with 12?
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is a power of two, otherwise `false`.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isPowerOfTwo(64)
  Output: true
  Input:  isPowerOfTwo(12)
  Output: false
  ```

- **Explanation:** 64 becomes 32, 16, 8, 4, 2 and 1, so the answer is `true`. 12 becomes 6, then 3, which is odd and is not 1, so the answer is `false`.
- **Hints:**
  - **Hint 1:** Which number is a power of two without any halving?
  - **Hint 2:** What does an odd number other than 1 tell you immediately?
  - **Hint 3:** If `n` is 1 return `true`. If `n` is odd return `false`. Otherwise return `isPowerOfTwo(n / 2)`.
- **Starter code:**

  ```js
  function isPowerOfTwo(n) {
    // TODO: return true if n is 1, 2, 4, 8, ..., using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Collapse Repeats

- **Difficulty:** Intermediate
- **Concepts:** looking at the first two letters, two kinds of recursive step
- **Problem description:** Write `collapseRepeats` so that every run of the same letter becomes one letter: `'aabbbc'` becomes `'abc'`. Look at the first **two** letters. If they are equal, the first one is a duplicate, so drop it and continue with the rest. If they differ, keep the first letter and join it to the collapsed rest. Letters that are equal but not neighbours stay, so `'abab'` is unchanged. A text with fewer than two letters has nothing to collapse.
- **Input:** `text`, a text.
- **Output:** the text with each run of equal letters replaced by one letter.
- **Constraints:** `0 <= number of characters <= 500`.
- **Example:**

  ```text
  Input:  collapseRepeats('aabbbc')
  Output: 'abc'
  Input:  collapseRepeats('abab')
  Output: 'abab'
  ```

- **Explanation:** In `'aabbbc'` the first two letters are both `a`, so one is dropped. Then `'abbbc'` starts with `a` and `b`, which differ, so `a` is kept. The same happens for the `b` run, and `'c'` stands alone.
- **Hints:**
  - **Hint 1:** For which texts is there nothing to collapse?
  - **Hint 2:** Compare `text[0]` with `text[1]`. What do you do in each case?
  - **Hint 3:** If the length is 0 or 1 return `text`. If `text[0] === text[1]` return `collapseRepeats(text.slice(1))`. Otherwise return `text[0]` joined with `collapseRepeats(text.slice(1))`.
- **Starter code:**

  ```js
  function collapseRepeats(text) {
    // TODO: replace each run of equal letters by one letter, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Every Other Letter

- **Difficulty:** Intermediate
- **Concepts:** shrinking by more than one, a base case for two possible lengths
- **Problem description:** Write `everyOtherLetter` so that it returns the 1st, 3rd, 5th, ... letters of a text: `'abcdef'` gives `'ace'`. The function keeps the first letter, **skips** the second, and continues with the text that starts at the third letter, which is `text.slice(2)`. Because each call removes two letters, the text can run out in two ways: with 0 letters left or with 1 letter left. Predict first: which base case catches both?
- **Input:** `text`, a text.
- **Output:** the letters at positions 0, 2, 4, ... of `text`, joined in order.
- **Constraints:** `0 <= number of characters <= 500`.
- **Example:**

  ```text
  Input:  everyOtherLetter('abcdef')
  Output: 'ace'
  Input:  everyOtherLetter('abcde')
  Output: 'ace'
  ```

- **Explanation:** For `'abcdef'` the call keeps `a`, skips `b`, and continues with `'cdef'`, which keeps `c`, skips `d`, and continues with `'ef'`, which keeps `e` and continues with `''`. For `'abcde'` the text runs out after `e` with no letter left to skip.
- **Hints:**
  - **Hint 1:** What does a text with 0 or 1 letters give back?
  - **Hint 2:** Which part of the text is the smaller problem, if one letter is kept and one is skipped?
  - **Hint 3:** If the length is 0 or 1 return `text`. Otherwise return `text[0]` joined with `everyOtherLetter(text.slice(2))`.
- **Starter code:**

  ```js
  function everyOtherLetter(text) {
    // TODO: return the letters at positions 0, 2, 4, ... of text, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Common Prefix

- **Difficulty:** Intermediate
- **Concepts:** two inputs that shrink together, an early stop on a difference
- **Problem description:** Write `commonPrefixOf` so that it returns the longest start that two texts share: for `'flower'` and `'flow'` it is `'flow'`. Compare the first letters. If either text is empty, or the first letters differ, the shared start is the empty text `''`. If they are equal, that letter is the first letter of the answer, followed by the common prefix of the two texts **without** their first letters. Both texts shrink in every call.
- **Input:** `first` and `second`, two texts.
- **Output:** the longest text that both `first` and `second` start with (possibly `''`).
- **Constraints:** `0 <= number of characters <= 500` for each text.
- **Example:**

  ```text
  Input:  commonPrefixOf('flower', 'flow')
  Output: 'flow'
  Input:  commonPrefixOf('dog', 'cat')
  Output: ''
  ```

- **Explanation:** `f`, `l`, `o` and `w` match in both texts, and then the second text has no letters left. For `'dog'` and `'cat'` the first letters `d` and `c` already differ, so the answer is `''`.
- **Hints:**
  - **Hint 1:** In which situations is the answer `''` right away?
  - **Hint 2:** When the first letters match, that letter belongs to the answer. What about the rest?
  - **Hint 3:** If either text is `''` or `first[0] !== second[0]` return `''`. Otherwise return `first[0]` joined with `commonPrefixOf(first.slice(1), second.slice(1))`.
- **Starter code:**

  ```js
  function commonPrefixOf(first, second) {
    // TODO: return the longest start shared by both texts, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Subsequence Check

- **Difficulty:** Intermediate
- **Concepts:** advancing one input or both
- **Problem description:** A text `small` is a **subsequence** of a text `big` when you can find all letters of `small`, in the same order, inside `big`, with other letters allowed in between. `'ace'` is a subsequence of `'abcde'`, but `'aec'` is not. Write `isSubsequenceOf` recursively. If the first letters of both texts match, that letter is found, so continue with both texts shortened. If they differ, skip the first letter of `big` and keep `small` as it is. An empty `small` has been found completely.
- **Input:** `small` and `big`, two texts.
- **Output:** `true` if `small` is a subsequence of `big`, otherwise `false`.
- **Constraints:** `0 <= number of characters <= 500` for each text.
- **Example:**

  ```text
  Input:  isSubsequenceOf('ace', 'abcde')
  Output: true
  Input:  isSubsequenceOf('aec', 'abcde')
  Output: false
  ```

- **Explanation:** For `'ace'` in `'abcde'`: `a` is found at the start, `c` after skipping `b`, and `e` after skipping `d`. For `'aec'` the letter `e` is found at the end of `big`, and then there is no `c` left after it.
- **Hints:**
  - **Hint 1:** Which two situations can you answer at once, one with `true` and one with `false`?
  - **Hint 2:** In which case do both texts get shorter, and in which case only `big`?
  - **Hint 3:** If `small` is `''` return `true`. If `big` is `''` return `false`. If `small[0] === big[0]` return `isSubsequenceOf(small.slice(1), big.slice(1))`. Otherwise return `isSubsequenceOf(small, big.slice(1))`.
- **Starter code:**

  ```js
  function isSubsequenceOf(small, big) {
    // TODO: return true if the letters of small appear in big in order, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Binary Text to Number

- **Difficulty:** Intermediate
- **Concepts:** shrinking from the last character
- **Problem description:** Problem 22 turned a number into binary text. Write `binaryToNumber` for the opposite direction: it reads a text of `'0'` and `'1'` characters as a binary number. This time the smaller problem is the text **without its last character**, `bits.slice(0, -1)`. The value of `'1011'` is twice the value of `'101'`, plus the last digit: appending a digit in binary shifts everything one place left, as appending a digit in decimal multiplies by ten. The empty text has value 0.
- **Input:** `bits`, a text made only of `'0'` and `'1'` characters.
- **Output:** the whole number that `bits` represents.
- **Constraints:** `0 <= number of characters <= 30`.
- **Example:**

  ```text
  Input:  binaryToNumber('1011')
  Output: 11
  Input:  binaryToNumber('0')
  Output: 0
  ```

- **Explanation:** `'101'` is 5, so `'1011'` is `2 * 5 + 1` = 11. The text `'101'` is `2 * 2 + 1`, and `'10'` is `2 * 1 + 0`.
- **Hints:**
  - **Hint 1:** What is the value of the empty text?
  - **Hint 2:** How do you get the last character, and how do you turn `'1'` into the number 1?
  - **Hint 3:** If `bits` is `''` return 0. Otherwise return `2 * binaryToNumber(bits.slice(0, -1))` plus `Number(bits[bits.length - 1])`.
- **Starter code:**

  ```js
  function binaryToNumber(bits) {
    // TODO: return the number that the binary text represents, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Spell the Digits

- **Difficulty:** Intermediate
- **Concepts:** a lookup table, text built in reading order
- **Problem description:** Write `spellDigits` so that it returns the digits of a number as words, separated by spaces: `305` becomes `'three zero five'`. The constant `DIGIT_WORDS` in the starter code gives the word for each digit by position (`DIGIT_WORDS[3]` is `'three'`). Digits come out of a number from the right, but the words must read from the left, so the word for the last digit has to be joined **after** the recursive result. A number below 10 is a single word.
- **Input:** `n`, a whole number.
- **Output:** a text of digit words separated by single spaces.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  spellDigits(305)
  Output: 'three zero five'
  Input:  spellDigits(0)
  Output: 'zero'
  ```

- **Explanation:** The last digit of 305 is 5, and the rest is 30. The text for 30 is the text for 3 (`'three'`), then `'zero'`. The word `'five'` goes on the end of that.
- **Hints:**
  - **Hint 1:** For which numbers is the answer a single word, with no recursion?
  - **Hint 2:** Which part of the answer comes from the recursive call, and which part from `n % 10`?
  - **Hint 3:** If `n` is below 10 return `DIGIT_WORDS[n]`. Otherwise return `spellDigits(Math.floor(n / 10))`, then a space, then `DIGIT_WORDS[n % 10]`.
- **Starter code:**

  ```js
  const DIGIT_WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];

  function spellDigits(n) {
    // TODO: return the digits of n as words separated by spaces, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Sum of a Chain

- **Difficulty:** Medium
- **Concepts:** a chain of objects, `null` as the base case, `node.next` as the smaller problem
- **Problem description:** A **chain** is a way to store a list of numbers using objects. A chain is either `null` (an empty chain) or an object `{ value: 3, next: ... }`, where `value` is a number and `next` is another chain, like a train in which every carriage points to the one behind it. Write `sumOfChain` so that it returns the sum of all the values in a chain. Here the smaller problem is not made with `slice`: it is the chain that starts at `node.next`, which is one link shorter. The empty chain `null` has sum 0.
- **Input:** `node`, the first link of a chain, or `null`.
- **Output:** the sum of the `value` of every link.
- **Constraints:** `0 <= number of links <= 1000`, each value between `-1000` and `1000`.
- **Example:**

  ```text
  Input:  sumOfChain({ value: 3, next: { value: 5, next: { value: 2, next: null } } })
  Output: 10
  Input:  sumOfChain(null)
  Output: 0
  ```

- **Explanation:** The first link holds 3, and the rest of the chain, starting at the link with 5, sums to `5 + 2` = 7. So the answer is `3 + 7`. For `null` there is no link to read, so the function returns 0 before it touches `node.value`.
- **Hints:**
  - **Hint 1:** What is the sum of a chain with no links at all?
  - **Hint 2:** Which property of a link gives you the rest of the chain?
  - **Hint 3:** If `node` is `null` return 0. Otherwise return `node.value + sumOfChain(node.next)`.
- **Starter code:**

  ```js
  function sumOfChain(node) {
    // TODO: return the sum of all the values in the chain, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Merge Two Sorted Lists

- **Difficulty:** Medium
- **Concepts:** choosing which of two inputs to shrink, building a new list
- **Problem description:** Write `mergeSortedLists` so that it takes two arrays that are each sorted from smallest to largest and returns one new sorted array containing all their items. Look at the **front** item of each list. The smaller of the two belongs at the front of the answer, and the rest of the answer is the merge of the two lists with that item taken out. Only one of the two lists shrinks in each call, and which one depends on the data. If one list is empty, the answer is a copy of the other. Do not use `sort`.
- **Input:** `first` and `second`, two arrays of whole numbers, each sorted in non-decreasing order.
- **Output:** a new sorted array with every item of both arrays.
- **Constraints:** `0 <= first.length, second.length <= 500`.
- **Example:**

  ```text
  Input:  mergeSortedLists([1, 4, 9], [2, 3, 10])
  Output: [1, 2, 3, 4, 9, 10]
  Input:  mergeSortedLists([], [5])
  Output: [5]
  ```

- **Explanation:** The fronts are 1 and 2, so 1 goes first, and the merge continues with `[4, 9]` and `[2, 3, 10]`. Then the fronts are 4 and 2, so 2 goes next, and so on. When one list runs out, the other list's remaining items are already in order and are added as they are.
- **Hints:**
  - **Hint 1:** What is the answer when one of the lists is empty?
  - **Hint 2:** Compare `first[0]` and `second[0]`. Which list loses its front item?
  - **Hint 3:** If a list is empty return a copy of the other (`.slice()`). If `first[0] <= second[0]` return `[first[0]].concat(mergeSortedLists(first.slice(1), second))`. Otherwise do the same with `second[0]` and `second.slice(1)`.
- **Starter code:**

  ```js
  function mergeSortedLists(first, second) {
    // TODO: return one sorted array with all the items of both, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Josephus Survivor

- **Difficulty:** Medium
- **Concepts:** finding the recurrence by solving the smaller circle first
- **Problem description:** `people` people stand in a circle, numbered 1 to `people`. Counting starts at person 1, and person 1 says "one". Every `step`-th person is removed from the circle, and counting continues from the next person still in the circle. The last person left is the survivor. Write `survivorOf` so that it returns the survivor's number. With 7 people and step 3, the people leave in the order 3, 6, 2, 7, 5, 1 and person 4 survives. Rather than simulating, use this fact: after the first removal, a circle of `people - 1` people remains, and counting restarts just after the removed person. If you know the survivor's position in **that** smaller circle, you can convert it back to a number in the bigger circle.
- **Input:** `people`, the number of people, and `step`, which person is removed each time.
- **Output:** the number of the surviving person, between 1 and `people`.
- **Constraints:** `1 <= people <= 2000` and `1 <= step <= 1000`.
- **Example:**

  ```text
  Input:  survivorOf(7, 3)
  Output: 4
  Input:  survivorOf(1, 5)
  Output: 1
  ```

- **Explanation:** With one person nobody is removed, so that person survives. With 7 people and step 3, the removals are 3, 6, 2, 7, 5 and 1, and the number 4 is left.
- **Hints:**
  - **Hint 1:** Who survives in a circle of one person?
  - **Hint 2:** Number the circle of `people - 1` survivors starting from the person after the one who was removed. How does a number in that circle map back to a number in the circle of `people`? It is shifted forward by `step` places, wrapping around.
  - **Hint 3:** If `people` is 1 return 1. Otherwise let `smaller` be `survivorOf(people - 1, step)` and return `((smaller + step - 1) % people) + 1`.
- **Starter code:**

  ```js
  function survivorOf(people, step) {
    // TODO: return the number of the last person left, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Thousands Separators

- **Difficulty:** Medium
- **Concepts:** shrinking by 1000, padding on the way back up
- **Problem description:** Write `withThousandsCommas` so that it returns a number as text with a comma between each group of three digits, counted from the right: `1234567` becomes `'1,234,567'`. The smaller problem is the number without its last **three** digits, `Math.floor(n / 1000)`. The last three digits are `n % 1000`, and they must be written with exactly three characters whenever something stands in front of them: `1005` is `'1,005'`, not `'1,5'`. `padStart(3, '0')` adds the zeros. A number below 1000 needs no comma.
- **Input:** `n`, a whole number.
- **Output:** a text of the digits of `n` with commas as thousands separators.
- **Constraints:** `0 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  withThousandsCommas(1234567)
  Output: '1,234,567'
  Input:  withThousandsCommas(1005)
  Output: '1,005'
  ```

- **Explanation:** For 1234567 the last three digits are 567 and the rest is 1234. For 1234 the last three digits are 234 and the rest is 1, which is below 1000 and becomes `'1'`. Joining gives `'1,234,567'`. For 1005 the last three digits are 5, padded to `'005'`.
- **Hints:**
  - **Hint 1:** For which numbers is the answer just the digits of `n`?
  - **Hint 2:** How do you get the last three digits, and how do you make sure they have three characters?
  - **Hint 3:** If `n` is below 1000 return `String(n)`. Otherwise return `withThousandsCommas(Math.floor(n / 1000))`, then `','`, then `String(n % 1000).padStart(3, '0')`.
- **Starter code:**

  ```js
  function withThousandsCommas(n) {
    // TODO: return n as text with commas between groups of three digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Run-Length Text

- **Difficulty:** Medium
- **Concepts:** a count carried down, text built on the way up
- **Problem description:** Write `compressRuns` so that it replaces every run of the same letter by the letter followed by the length of the run: `'aaabcc'` becomes `'a3b1c2'`. Use a second parameter `runLength` (default 1) to carry the length of the current run **down**. If the first two letters are equal, the run goes on, so call again with the text shortened by one and `runLength + 1`. If they differ (or there is no second letter), the run ends: write the first letter and `runLength`, then compress the rest with a fresh count. Predict first: what does `compressRuns('z')` return?
- **Input:** `text`, a text of lower-case letters, and `runLength`, the length of the run so far (callers leave it out).
- **Output:** the compressed text.
- **Constraints:** `0 <= number of characters <= 500`.
- **Example:**

  ```text
  Input:  compressRuns('aaabcc')
  Output: 'a3b1c2'
  Input:  compressRuns('')
  Output: ''
  ```

- **Explanation:** The first three letters are `a`, so the count goes 1, 2, 3 and then `'a3'` is written. The letter `b` is alone, so `'b1'`. The two `c` letters give `'c2'`.
- **Hints:**
  - **Hint 1:** What does the empty text compress to?
  - **Hint 2:** What does `text[1]` give when the text has only one letter? Does `text[0] === text[1]` then?
  - **Hint 3:** If `text` is `''` return `''`. If `text[0] === text[1]` return `compressRuns(text.slice(1), runLength + 1)`. Otherwise return `text[0]`, then `runLength`, then `compressRuns(text.slice(1))`, joined as text.
- **Starter code:**

  ```js
  function compressRuns(text, runLength = 1) {
    // TODO: return the text with each run of equal letters written as letter + length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Modular Power

- **Difficulty:** Medium
- **Concepts:** fast power that stays inside safe integers
- **Problem description:** Write `modularPower` so that it returns the remainder of `base` to the power `exponent` divided by `modulus`, without ever building the huge power itself. In JavaScript `3 ** 1000000` is `Infinity`, so `3 ** 1000000 % 7` is `NaN`. The fix uses a fact about remainders: `(a * b) % m` equals `((a % m) * (b % m)) % m`. Halve the exponent as in Problem 31, and take the remainder after **every** multiplication, so every number stays below `modulus`.
- **Input:** `base`, `exponent` and `modulus`, whole numbers.
- **Output:** `(base ** exponent) % modulus`, calculated without overflow.
- **Constraints:** `0 <= base <= 1000000`, `0 <= exponent <= 1000000000`, `1 <= modulus <= 1000000`.
- **Example:**

  ```text
  Input:  modularPower(2, 10, 1000)
  Output: 24
  Input:  modularPower(3, 1000000, 7)
  Output: 4
  ```

- **Explanation:** `2 ** 10` is 1024, and `1024 % 1000` is 24. For `3` to the power `1000000` the power itself is far too large, but the repeated halving and remainders give the answer 4 with about twenty calls.
- **Hints:**
  - **Hint 1:** What is the base case, and what is `1 % modulus` when `modulus` is 1?
  - **Hint 2:** After the recursive call you hold `half`. What do you do to `half * half` before using it again?
  - **Hint 3:** If `exponent` is 0 return `1 % modulus`. Let `half` be `modularPower(base, Math.floor(exponent / 2), modulus)` and `squared` be `(half * half) % modulus`. Return `squared` for an even exponent, and `(squared * (base % modulus)) % modulus` for an odd one.
- **Starter code:**

  ```js
  function modularPower(base, exponent, modulus) {
    // TODO: return (base ** exponent) % modulus without computing the huge power
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: GCD of a List

- **Difficulty:** Medium
- **Concepts:** one recursive function calling another
- **Problem description:** Write `gcdOfList` so that it returns the greatest common divisor of all the numbers in an array. The GCD of a whole list is the GCD of its first item and the GCD of the rest of the list. A list with one item has that item as its GCD. You need Euclid's `gcdOf` from Problem 21: copy your own recursive version into your file, or write it again. The two functions cooperate: `gcdOfList` makes one recursive call on the shorter list, and `gcdOf` makes one recursive call of its own.
- **Input:** `numbers`, an array of whole numbers greater than 0.
- **Output:** the greatest number that divides every item.
- **Constraints:** `1 <= numbers.length <= 500`, each number between `1` and `1000000000`.
- **Example:**

  ```text
  Input:  gcdOfList([12, 18, 24])
  Output: 6
  Input:  gcdOfList([7])
  Output: 7
  ```

- **Explanation:** The GCD of `[18, 24]` is 6, and the GCD of 12 and 6 is 6. A list of one number has no other number to compare with, so the answer is that number.
- **Hints:**
  - **Hint 1:** For which lists can you answer without a recursive call?
  - **Hint 2:** After the call on the rest you hold one number. Which function turns two numbers into their GCD?
  - **Hint 3:** If the list has one item return `numbers[0]`. Otherwise return `gcdOf(numbers[0], gcdOfList(numbers.slice(1)))`.
- **Starter code:**

  ```js
  // Copy your recursive gcdOf from Problem 21 into your file.
  function gcdOfList(numbers) {
    // TODO: return the GCD of all the numbers, using recursion and gcdOf
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Chain to Reversed List

- **Difficulty:** Medium
- **Concepts:** assembling the answer after the call, in reverse
- **Problem description:** A chain (see Problem 41) can only be read from its first link forward, so reading it backwards looks hard. Recursion makes it natural. Write `chainToReversedList` so that it returns an array holding the chain's values in **reverse** order: the chain 1, 2, 3 gives `[3, 2, 1]`. The call for a link first asks for the reversed list of everything after it, and **then** places its own value at the end. The values are collected on the way back up, so the last link contributes first.
- **Input:** `node`, the first link of a chain (an object with `value` and `next`), or `null`.
- **Output:** a new array with the values of the chain from last to first. The empty chain gives `[]`.
- **Constraints:** `0 <= number of links <= 1000`.
- **Example:**

  ```text
  Input:  chainToReversedList({ value: 1, next: { value: 2, next: { value: 3, next: null } } })
  Output: [3, 2, 1]
  Input:  chainToReversedList(null)
  Output: []
  ```

- **Explanation:** The first link holds 1 and the rest of the chain reverses to `[3, 2]`. Placing 1 at the end gives `[3, 2, 1]`. The empty chain has no values, so its reversed list is `[]`.
- **Hints:**
  - **Hint 1:** What is the reversed list of an empty chain?
  - **Hint 2:** The reversed list of the rest is already correct. At which end does this link's value belong?
  - **Hint 3:** If `node` is `null` return `[]`. Otherwise return `chainToReversedList(node.next).concat([node.value])`.
- **Starter code:**

  ```js
  function chainToReversedList(node) {
    // TODO: return the values of the chain from last to first, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Remove from a Chain

- **Difficulty:** Medium
- **Concepts:** rebuilding a chain without some links
- **Problem description:** Write `removeFromChain` so that it returns a **new** chain with every link whose `value` equals `target` left out. The original chain must stay as it was. Each call first asks for the cleaned version of the rest of the chain. Then, if this link's value is the target, the link is skipped and the answer is just the cleaned rest. Otherwise the answer is a new link with this value whose `next` is the cleaned rest. An empty chain (`null`) stays `null`.
- **Input:** `node`, the first link of a chain or `null`, and `target`, the value to remove.
- **Output:** the first link of a new chain without the removed values, or `null` if nothing is left.
- **Constraints:** `0 <= number of links <= 1000`.
- **Example:**

  ```text
  Input:  removeFromChain({ value: 1, next: { value: 2, next: { value: 1, next: null } } }, 1)
  Output: { value: 2, next: null }
  Input:  removeFromChain(null, 5)
  Output: null
  ```

- **Explanation:** Both links with value 1 are skipped, and only the link with 2 remains, now pointing to `null`. The chain `null` has no links, so there is nothing to remove.
- **Hints:**
  - **Hint 1:** What is the cleaned version of an empty chain?
  - **Hint 2:** The cleaned rest is the same in both cases. What differs between a link that is kept and one that is skipped?
  - **Hint 3:** If `node` is `null` return `null`. Let `rest` be `removeFromChain(node.next, target)`. If `node.value === target` return `rest`. Otherwise return `{ value: node.value, next: rest }`.
- **Starter code:**

  ```js
  function removeFromChain(node, target) {
    // TODO: return a new chain without the links whose value is target, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Write the Trace

- **Difficulty:** Medium
- **Concepts:** a recursive function that returns two things and writes its own trace
- **Problem description:** Throughout this topic you drew call traces by hand. Write `traceFactorial` so that it **draws the trace of the factorial function itself**. It returns an object with two properties: `lines`, an array of text lines in the trace format (a call line `factorial(k)` indented two spaces per level, then the lines of the call for `k - 1` one level deeper, then a `returns` line lined up with the call), and `value`, the factorial of `n`. The second parameter `depth` (default 0) says how deep the call is. The `returns` line shows only the value, for example `returns 2`. The base case `factorial(0)` has two lines: its call line and `returns 1`.
- **Input:** `n`, a whole number, and `depth`, the indentation level (callers leave it out).
- **Output:** an object `{ lines, value }`.
- **Constraints:** `0 <= n <= 15`.
- **Example:**

  ```text
  Input:  traceFactorial(1)
  Output: { lines: ['factorial(1)', '  factorial(0)', '  returns 1', 'returns 1'], value: 1 }
  Input:  traceFactorial(0)
  Output: { lines: ['factorial(0)', 'returns 1'], value: 1 }
  ```

- **Explanation:** For `n = 1` the call line comes first. The call for 0 adds its two lines, indented one level deeper. Then the closing line `returns 1` is lined up with the first call line (no indent), because `1 * 1` is 1.
- **Hints:**
  - **Hint 1:** What are the lines and the value for `n = 0`, at any depth?
  - **Hint 2:** The call for `n - 1` returns its own `lines` and `value`. Which depth do you pass to it, and how do you get this call's `value` from the value of that inner call?
  - **Hint 3:** Make `indent` from `'  '.repeat(depth)`. If `n` is 0 return `{ lines: [indent + 'factorial(0)', indent + 'returns 1'], value: 1 }`. Otherwise call `traceFactorial(n - 1, depth + 1)`, set `value` to `n` times its `value`, and join the opening line, its `lines`, and the closing line with `concat`.
- **Starter code:**

  ```js
  function traceFactorial(n, depth = 0) {
    // TODO: return { lines, value }: the trace lines of factorial(n) and its value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write the base case, the smaller problem and the combine step in plain words before I code.
- [ ] I can draw an indented call trace with `returns` lines.
- [ ] I can tell which lines run on the way down and which on the way up.
- [ ] I can pick a base answer that fits the combine step.
- [ ] I can check that the arguments reach the base case, and fix a step that skips it.
- [ ] I can recurse on numbers (by 1, by halving, by dropping a digit), on text, on lists and on a chain.
- [ ] I can carry a value down through a parameter and build an answer on the way up.
- [ ] I can write a loop and its recursive twin and match their parts.
- [ ] I can state the time and the auxiliary space of a linear recursion.

## Solutions and Explanations

### Solution 01: Repeat a Word

```js
const assert = require('node:assert/strict');

function repeatWord(word, times) {
  if (times === 0) {
    return '';
  }
  return word + repeatWord(word, times - 1);
}

assert.equal(repeatWord('ha', 3), 'hahaha');
assert.equal(repeatWord('go', 0), '');
assert.equal(repeatWord('x', 1), 'x');
assert.equal(repeatWord('', 5), ''); // edge case: an empty word
assert.equal(repeatWord('ab', 4), 'abababab'); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** Repeating a word `times` times is one copy of the word followed by `times - 1` copies, so the smaller problem is `times - 1`. The base case is `times === 0`, where nothing is left to repeat and the answer is the empty text, the value that leaves a joined text unchanged. The combine step joins `word` in front of the smaller answer.

**Dry run (call `repeatWord('ha', 3)`):**

| Step | Call | `times === 0`? | What happens |
|---|---|---|---|
| 1 | `repeatWord('ha', 3)` | no | waits for `repeatWord('ha', 2)` |
| 2 | `repeatWord('ha', 2)` | no | waits for `repeatWord('ha', 1)` |
| 3 | `repeatWord('ha', 1)` | no | waits for `repeatWord('ha', 0)` |
| 4 | `repeatWord('ha', 0)` | yes | returns `''` |
| 5 | back in `times` = 1 | | returns `'ha' + ''` = `'ha'` |
| 6 | back in `times` = 2 | | returns `'ha' + 'ha'` = `'haha'` |
| 7 | back in `times` = 3 | | returns `'ha' + 'haha'` = `'hahaha'` |

**Time complexity:** O(times) calls, where `times` is the argument, each doing one join. If you count the characters copied by the joins, the work grows faster because the text grows, up to about `times * times * word.length` in a simple model. Engines often do better.

**Space complexity:** O(times) auxiliary space for the waiting calls. The result text itself is output, not auxiliary space.

**Edge cases:** `times` of 0 gives `''`; an empty word gives `''` for any `times`; `times` of 1 gives the word itself.

**Additional test:** `repeatWord('ab', 4)` returns `'abababab'` (also asserted in the code above).

### Solution 02: Sum of Squares

```js
const assert = require('node:assert/strict');

function sumOfSquaresTo(n) {
  if (n === 0) {
    return 0;
  }
  return n * n + sumOfSquaresTo(n - 1);
}

assert.equal(sumOfSquaresTo(3), 14);
assert.equal(sumOfSquaresTo(0), 0);
assert.equal(sumOfSquaresTo(1), 1);
assert.equal(sumOfSquaresTo(10), 385);
assert.equal(sumOfSquaresTo(100), (100 * 101 * 201) / 6); // additional test: the closed formula n(n+1)(2n+1)/6
console.log('Solution 02: all tests passed');
```

**Approach:** The sum for `n` is the square of `n` plus the sum for `n - 1`, so each call adds its own square on the way back up. The base case `0` returns `0`, the value that leaves a sum unchanged. The arguments 3, 2, 1, 0 reach the base case.

**Dry run (call `sumOfSquaresTo(3)`):**

| Step | Call | `n === 0`? | What happens |
|---|---|---|---|
| 1 | `sumOfSquaresTo(3)` | no | waits for `(2)`; will add 9 |
| 2 | `sumOfSquaresTo(2)` | no | waits for `(1)`; will add 4 |
| 3 | `sumOfSquaresTo(1)` | no | waits for `(0)`; will add 1 |
| 4 | `sumOfSquaresTo(0)` | yes | returns 0 |
| 5 | back in `n` = 1 | | returns `1 + 0` = 1 |
| 6 | back in `n` = 2 | | returns `4 + 1` = 5 |
| 7 | back in `n` = 3 | | returns `9 + 5` = 14 |

**Time complexity:** O(n) calls, where `n` is the argument, one multiplication and one addition each.

**Space complexity:** O(n) auxiliary space for the waiting calls (a loop would need O(1)).

**Edge cases:** `0` returns `0`; `1` returns `1`.

**Additional test:** `sumOfSquaresTo(100)` equals the closed formula `n(n + 1)(2n + 1) / 6`, which is 338350 (also asserted above).

### Solution 03: Factorial

```js
const assert = require('node:assert/strict');

function factorialOf(n) {
  if (n === 0) {
    return 1;
  }
  return n * factorialOf(n - 1);
}

assert.equal(factorialOf(5), 120);
assert.equal(factorialOf(0), 1);
assert.equal(factorialOf(1), 1);
assert.equal(factorialOf(10), 3628800);
assert.equal(factorialOf(15), 1307674368000); // additional test: the largest allowed input
console.log('Solution 03: all tests passed');
```

**Approach:** `n! = n * (n - 1)!`, so each call multiplies its own `n` by the answer for `n - 1`. The base answer must be `1`, the value that leaves a product unchanged: with `0` every result would be `0`. This is the same shape as the lesson's `factorialRecursive`.

**Dry run (call `factorialOf(3)`):**

| Step | Call | `n === 0`? | What happens |
|---|---|---|---|
| 1 | `factorialOf(3)` | no | waits for `factorialOf(2)` |
| 2 | `factorialOf(2)` | no | waits for `factorialOf(1)` |
| 3 | `factorialOf(1)` | no | waits for `factorialOf(0)` |
| 4 | `factorialOf(0)` | yes | returns 1 |
| 5 | back in `n` = 1 | | returns `1 * 1` = 1 |
| 6 | back in `n` = 2 | | returns `2 * 1` = 2 |
| 7 | back in `n` = 3 | | returns `3 * 2` = 6 |

**Time complexity:** O(n) calls, where `n` is the argument, one multiplication each.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `0` and `1` both return `1`. Above `n = 18` the answer is no longer a safe whole number, which is why the constraint stops at 15.

**Additional test:** `factorialOf(15)` returns `1307674368000` (also asserted above).

### Solution 04: Countdown Text

```js
const assert = require('node:assert/strict');

function countdownText(n) {
  if (n === 1) {
    return '1';
  }
  return n + ' ' + countdownText(n - 1);
}

assert.equal(countdownText(3), '3 2 1');
assert.equal(countdownText(1), '1');
assert.equal(countdownText(5), '5 4 3 2 1');
assert.equal(countdownText(10), '10 9 8 7 6 5 4 3 2 1'); // additional test: a two-digit start
console.log('Solution 04: all tests passed');
```

**Approach:** The text for `n` starts with `n` and then continues with the text for `n - 1`. The number is joined **before** the recursive result, so the numbers appear in the order of the calls going down. The base case is `n === 1`, a single number with no space after it. A base case at `0` would leave a trailing space behind. `n + ' '` joins a number and a text, which gives a text such as `'3 '`.

**Dry run (call `countdownText(3)`):**

| Step | Call | `n === 1`? | What happens |
|---|---|---|---|
| 1 | `countdownText(3)` | no | waits for `countdownText(2)`; will put `'3 '` in front |
| 2 | `countdownText(2)` | no | waits for `countdownText(1)`; will put `'2 '` in front |
| 3 | `countdownText(1)` | yes | returns `'1'` |
| 4 | back in `n` = 2 | | returns `'2 ' + '1'` = `'2 1'` |
| 5 | back in `n` = 3 | | returns `'3 ' + '2 1'` = `'3 2 1'` |

**Time complexity:** O(n) calls, where `n` is the starting number, plus the cost of copying the growing text in each join.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `1` returns `'1'` with no space. The constraint `n >= 1` matters: for `0` the arguments 0, -1, -2, ... would never reach the base case.

**Additional test:** `countdownText(10)` returns `'10 9 8 7 6 5 4 3 2 1'` (also asserted above).

### Solution 05: Count Up Text

```js
const assert = require('node:assert/strict');

function countUpText(n) {
  if (n === 1) {
    return '1';
  }
  return countUpText(n - 1) + ' ' + n;
}

assert.equal(countUpText(3), '1 2 3');
assert.equal(countUpText(1), '1');
assert.equal(countUpText(6), '1 2 3 4 5 6');
assert.equal(countUpText(12), '1 2 3 4 5 6 7 8 9 10 11 12'); // additional test: two-digit numbers
console.log('Solution 05: all tests passed');
```

**Approach:** The text for `n` is the text for `n - 1` followed by a space and `n`. The new number is joined **after** the recursive result, so it is added on the way back up, and the deepest call (`n = 1`) contributes first. Moving `n` from the front (Problem 04) to the back flips the order.

**Dry run (call `countUpText(3)`):**

| Step | Call | `n === 1`? | What happens |
|---|---|---|---|
| 1 | `countUpText(3)` | no | waits for `countUpText(2)`; will add `' 3'` at the back |
| 2 | `countUpText(2)` | no | waits for `countUpText(1)`; will add `' 2'` at the back |
| 3 | `countUpText(1)` | yes | returns `'1'` |
| 4 | back in `n` = 2 | | returns `'1' + ' 2'` = `'1 2'` |
| 5 | back in `n` = 3 | | returns `'1 2' + ' 3'` = `'1 2 3'` |

**Time complexity:** O(n) calls, where `n` is the last number, plus the cost of copying the growing text.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `1` returns `'1'`. Multi-digit numbers work because each number is joined as a whole.

**Additional test:** `countUpText(12)` returns the text up to `'12'` (also asserted above).

### Solution 06: Power

```js
const assert = require('node:assert/strict');

function raisedToPower(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  return base * raisedToPower(base, exponent - 1);
}

assert.equal(raisedToPower(2, 10), 1024);
assert.equal(raisedToPower(7, 0), 1);
assert.equal(raisedToPower(5, 1), 5);
assert.equal(raisedToPower(0, 3), 0);
assert.equal(raisedToPower(10, 15), 1000000000000000); // additional test: the largest allowed input
console.log('Solution 06: all tests passed');
```

**Approach:** `base` to the power `exponent` is `base` times `base` to the power `exponent - 1`. Only the exponent shrinks; the same `base` is passed to every call. The base case answers 1, the value that leaves a product unchanged, so each call just multiplies one more `base` onto the answer.

**Dry run (call `raisedToPower(2, 3)`):**

| Step | Call | `exponent === 0`? | What happens |
|---|---|---|---|
| 1 | `raisedToPower(2, 3)` | no | waits for `raisedToPower(2, 2)` |
| 2 | `raisedToPower(2, 2)` | no | waits for `raisedToPower(2, 1)` |
| 3 | `raisedToPower(2, 1)` | no | waits for `raisedToPower(2, 0)` |
| 4 | `raisedToPower(2, 0)` | yes | returns 1 |
| 5 | back in `exponent` = 1 | | returns `2 * 1` = 2 |
| 6 | back in `exponent` = 2 | | returns `2 * 2` = 4 |
| 7 | back in `exponent` = 3 | | returns `2 * 4` = 8 |

**Time complexity:** O(exponent) calls, where `exponent` is the second argument, one multiplication each. Problem 31 does better by halving the exponent.

**Space complexity:** O(exponent) auxiliary space for the waiting calls.

**Edge cases:** An exponent of 0 gives 1 for every base, including `0` (the usual convention that `0` to the power `0` is 1). A base of 0 with a positive exponent gives 0.

**Additional test:** `raisedToPower(10, 15)` returns `1000000000000000` (also asserted above).

### Solution 07: Digit Sum

```js
const assert = require('node:assert/strict');

function digitSumOf(n) {
  if (n === 0) {
    return 0;
  }
  const lastDigit = n % 10;
  return lastDigit + digitSumOf(Math.floor(n / 10));
}

assert.equal(digitSumOf(4705), 16);
assert.equal(digitSumOf(0), 0);
assert.equal(digitSumOf(9), 9);
assert.equal(digitSumOf(1000000000), 1);
assert.equal(digitSumOf(999999999), 81); // additional test: nine 9s
console.log('Solution 07: all tests passed');
```

**Approach:** The two digit moves from the digit-manipulation topic become the recursion. `n % 10` is the last digit, and `Math.floor(n / 10)` is the smaller problem: the same number with one digit fewer. When `n` becomes `0` there are no digits left, so the sum is `0`. Each call adds its own last digit on the way back up.

**Dry run (call `digitSumOf(472)`):**

| Step | Call | `n === 0`? | Last digit | What happens |
|---|---|---|---|---|
| 1 | `digitSumOf(472)` | no | 2 | waits for `digitSumOf(47)` |
| 2 | `digitSumOf(47)` | no | 7 | waits for `digitSumOf(4)` |
| 3 | `digitSumOf(4)` | no | 4 | waits for `digitSumOf(0)` |
| 4 | `digitSumOf(0)` | yes | (none) | returns 0 |
| 5 | back in `n` = 4 | | 4 | returns `4 + 0` = 4 |
| 6 | back in `n` = 47 | | 7 | returns `7 + 4` = 11 |
| 7 | back in `n` = 472 | | 2 | returns `2 + 11` = 13 |

**Time complexity:** O(d) calls, where `d` is the number of digits of `n` (about `log10(n) + 1`). This matches the digit loop.

**Space complexity:** O(d) auxiliary space for the waiting calls, against O(1) for the loop.

**Edge cases:** `0` returns 0 (correct, since its only digit is 0). Zeros inside the number add nothing, as in `1000000000`.

**Additional test:** `digitSumOf(999999999)` returns `81` (also asserted above).

### Solution 08: Digit Count

```js
const assert = require('node:assert/strict');

function digitCountOf(n) {
  if (n < 10) {
    return 1;
  }
  return 1 + digitCountOf(Math.floor(n / 10));
}

assert.equal(digitCountOf(4705), 4);
assert.equal(digitCountOf(0), 1);
assert.equal(digitCountOf(9), 1);
assert.equal(digitCountOf(10), 2);
assert.equal(digitCountOf(1000000000), 10); // additional test: the largest allowed input
console.log('Solution 08: all tests passed');
```

**Approach:** Dropping the last digit leaves a number with one digit fewer, so the count for `n` is 1 plus the count for `Math.floor(n / 10)`. The base case is "below 10", which holds exactly one digit, **including** `0`. With the base case `n === 0` returning `0`, the number `0` would be reported as having no digits.

**Dry run (call `digitCountOf(4705)`):**

| Step | Call | `n < 10`? | What happens |
|---|---|---|---|
| 1 | `digitCountOf(4705)` | no | waits for `digitCountOf(470)` |
| 2 | `digitCountOf(470)` | no | waits for `digitCountOf(47)` |
| 3 | `digitCountOf(47)` | no | waits for `digitCountOf(4)` |
| 4 | `digitCountOf(4)` | yes | returns 1 |
| 5 | back in `n` = 47 | | returns `1 + 1` = 2 |
| 6 | back in `n` = 470 | | returns `1 + 2` = 3 |
| 7 | back in `n` = 4705 | | returns `1 + 3` = 4 |

**Time complexity:** O(d) calls, where `d` is the number of digits of `n`.

**Space complexity:** O(d) auxiliary space for the waiting calls.

**Edge cases:** `0` returns 1; `9` returns 1; `10` is the first number with 2 digits.

**Additional test:** `digitCountOf(1000000000)` returns `10` (also asserted above).

### Solution 09: Length of a Text

```js
const assert = require('node:assert/strict');

function lengthOfText(text) {
  if (text === '') {
    return 0;
  }
  return 1 + lengthOfText(text.slice(1));
}

assert.equal(lengthOfText('hello'), 5);
assert.equal(lengthOfText(''), 0);
assert.equal(lengthOfText('a'), 1);
assert.equal(lengthOfText('a b'), 3); // a space is a character too
assert.equal(lengthOfText('x'.repeat(500)), 500); // additional test: a long text
console.log('Solution 09: all tests passed');
```

**Approach:** Every non-empty text is one character plus a text that is one character shorter, `text.slice(1)`. The base case is the empty text, whose length is 0. Each call adds its own 1 on the way back up, so the answer is the number of calls that did not hit the base case.

**Dry run (call `lengthOfText('cat')`):**

| Step | Call | `text === ''`? | What happens |
|---|---|---|---|
| 1 | `lengthOfText('cat')` | no | waits for `lengthOfText('at')` |
| 2 | `lengthOfText('at')` | no | waits for `lengthOfText('t')` |
| 3 | `lengthOfText('t')` | no | waits for `lengthOfText('')` |
| 4 | `lengthOfText('')` | yes | returns 0 |
| 5 | back in `'t'` | | returns `1 + 0` = 1 |
| 6 | back in `'at'` | | returns `1 + 1` = 2 |
| 7 | back in `'cat'` | | returns `1 + 2` = 3 |

**Time complexity:** O(n) calls, where `n` is the number of characters. Each `slice(1)` may copy up to `n` characters, so counting copies the work is up to O(n²) in a simple model; engines often share the memory instead.

**Space complexity:** O(n) auxiliary space for the waiting calls (plus the slices, in a simple model).

**Edge cases:** The empty text returns 0; one character returns 1; spaces count.

**Additional test:** a text of 500 letters returns `500` (also asserted above).

### Solution 10: Mirror Text

```js
const assert = require('node:assert/strict');

function mirrorText(text) {
  if (text === '') {
    return '';
  }
  const firstLetter = text[0];
  return firstLetter + mirrorText(text.slice(1)) + firstLetter;
}

assert.equal(mirrorText('abc'), 'abccba');
assert.equal(mirrorText(''), '');
assert.equal(mirrorText('x'), 'xx');
assert.equal(mirrorText('ab'), 'abba');
assert.equal(mirrorText('level'), 'levellevel'); // additional test: a palindrome followed by itself
console.log('Solution 10: all tests passed');
```

**Approach:** The mirror of a text is its first letter, then the mirror of the rest, then the first letter again. The same letter is joined on **both** sides of the smaller answer, so this call's work happens partly before and partly after the recursive result: the answer grows outwards from the middle. The mirror of the empty text is the empty text.

**Dry run (call `mirrorText('abc')`):**

| Step | Call | `text === ''`? | `firstLetter` | What happens |
|---|---|---|---|---|
| 1 | `mirrorText('abc')` | no | `'a'` | waits for `mirrorText('bc')` |
| 2 | `mirrorText('bc')` | no | `'b'` | waits for `mirrorText('c')` |
| 3 | `mirrorText('c')` | no | `'c'` | waits for `mirrorText('')` |
| 4 | `mirrorText('')` | yes | (none) | returns `''` |
| 5 | back in `'c'` | | `'c'` | returns `'c' + '' + 'c'` = `'cc'` |
| 6 | back in `'bc'` | | `'b'` | returns `'b' + 'cc' + 'b'` = `'bccb'` |
| 7 | back in `'abc'` | | `'a'` | returns `'a' + 'bccb' + 'a'` = `'abccba'` |

**Time complexity:** O(n) calls, where `n` is the number of characters, plus the copying done by `slice(1)` and by the joins (up to O(n²) characters in a simple model).

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** The empty text returns `''`; one letter is doubled.

**Additional test:** `mirrorText('level')` returns `'levellevel'`, because `'level'` is its own reverse (also asserted above).

### Solution 11: Count the Calls

```js
const assert = require('node:assert/strict');

function callCountOfSumTo(n) {
  if (n === 0) {
    return 1;
  }
  return 1 + callCountOfSumTo(n - 1);
}

// The lesson's sumTo with a counter added, so that the answer can be checked against a real run.
let calls = 0;
function sumToCounting(n) {
  calls = calls + 1;
  if (n === 0) {
    return 0;
  }
  return n + sumToCounting(n - 1);
}

assert.equal(callCountOfSumTo(3), 4);
assert.equal(callCountOfSumTo(0), 1);
assert.equal(callCountOfSumTo(1000), 1001);
sumToCounting(7);
assert.equal(calls, callCountOfSumTo(7)); // additional test: 8 calls in a real run
console.log('Solution 11: all tests passed');
```

**Approach:** Each call of `sumTo(n)` does one call itself and then everything `sumTo(n - 1)` does, so the count for `n` is 1 plus the count for `n - 1`. The base case `n === 0` makes no further call, so the count is exactly 1. Counting calls is a way to see the cost of a recursion: `n + 1` calls for the argument `n`.

**Dry run (call `callCountOfSumTo(3)`):**

| Step | Call | `n === 0`? | What happens |
|---|---|---|---|
| 1 | `callCountOfSumTo(3)` | no | waits for `callCountOfSumTo(2)` |
| 2 | `callCountOfSumTo(2)` | no | waits for `callCountOfSumTo(1)` |
| 3 | `callCountOfSumTo(1)` | no | waits for `callCountOfSumTo(0)` |
| 4 | `callCountOfSumTo(0)` | yes | returns 1 |
| 5 | back in `n` = 1 | | returns `1 + 1` = 2 |
| 6 | back in `n` = 2 | | returns `1 + 2` = 3 |
| 7 | back in `n` = 3 | | returns `1 + 3` = 4 |

**Time complexity:** O(n) calls, where `n` is the argument, each doing one addition.

**Space complexity:** O(n) auxiliary space for the waiting calls. The answer `n + 1` could also be written directly, in O(1).

**Edge cases:** `0` returns 1, not 0, because the base-case call itself counts.

**Additional test:** counting the calls of a real `sumTo(7)` gives 8, the same as `callCountOfSumTo(7)` (asserted above).

### Solution 12: Even or Odd by Subtracting

```js
const assert = require('node:assert/strict');

function isEvenBySubtracting(n) {
  if (n === 0) {
    return true;
  }
  if (n === 1) {
    return false;
  }
  return isEvenBySubtracting(n - 2);
}

assert.equal(isEvenBySubtracting(6), true);
assert.equal(isEvenBySubtracting(7), false);
assert.equal(isEvenBySubtracting(0), true);
assert.equal(isEvenBySubtracting(1), false);
assert.equal(isEvenBySubtracting(5000), true); // additional test: the largest even input
assert.equal(isEvenBySubtracting(4999), false);
console.log('Solution 12: all tests passed');
```

**Approach:** Subtracting 2 does not change whether a number is even, so the answer for `n` is the answer for `n - 2`. A step of 2 lands on either 0 or 1, never on both, so **both** need a base case: 0 is even and 1 is odd. With only the base case for 0, an odd start would run through 1, -1, -3, ... and never stop.

**Dry run (call `isEvenBySubtracting(7)`):**

| Step | Call | Base case hit? | What happens |
|---|---|---|---|
| 1 | `isEvenBySubtracting(7)` | no | waits for `isEvenBySubtracting(5)` |
| 2 | `isEvenBySubtracting(5)` | no | waits for `isEvenBySubtracting(3)` |
| 3 | `isEvenBySubtracting(3)` | no | waits for `isEvenBySubtracting(1)` |
| 4 | `isEvenBySubtracting(1)` | yes, `n === 1` | returns `false` |
| 5 | back in `n` = 3 | | returns `false` unchanged |
| 6 | back in `n` = 5 | | returns `false` unchanged |
| 7 | back in `n` = 7 | | returns `false` unchanged |

**Time complexity:** O(n) calls, about `n / 2`, where `n` is the argument.

**Space complexity:** O(n) auxiliary space for the waiting calls, about `n / 2` of them.

**Edge cases:** `0` is even and `1` is odd. Using `n % 2` would need one line and no recursion, but it would miss the point: a step of 2 needs two base cases.

**Additional test:** `isEvenBySubtracting(4999)` returns `false` after 2500 calls (also asserted above).

### Solution 13: Palindrome Text

```js
const assert = require('node:assert/strict');

function isPalindromeText(text) {
  if (text.length <= 1) {
    return true;
  }
  const firstLetter = text[0];
  const lastLetter = text[text.length - 1];
  if (firstLetter !== lastLetter) {
    return false;
  }
  return isPalindromeText(text.slice(1, -1));
}

assert.equal(isPalindromeText('level'), true);
assert.equal(isPalindromeText('abca'), false);
assert.equal(isPalindromeText(''), true);
assert.equal(isPalindromeText('a'), true);
assert.equal(isPalindromeText('ab'), false);
assert.equal(isPalindromeText('abccba'), true); // additional test: an even number of letters
assert.equal(isPalindromeText('abcda'), false); // the mismatch is deeper inside
console.log('Solution 13: all tests passed');
```

**Approach:** A text is a palindrome when its first and last letters match **and** the text between them is a palindrome. Slicing off both ends makes the problem two letters smaller, so the base case must cover both lengths 0 and 1. A mismatch ends the function at once with `false`. If the two letters match, the answer is exactly the answer for the middle.

**Dry run (call `isPalindromeText('level')`):**

| Step | Call | `length <= 1`? | First, last | What happens |
|---|---|---|---|---|
| 1 | `isPalindromeText('level')` | no | `'l'`, `'l'` | match, so ask about `'eve'` |
| 2 | `isPalindromeText('eve')` | no | `'e'`, `'e'` | match, so ask about `'v'` |
| 3 | `isPalindromeText('v')` | yes | | returns `true` |
| 4 | back in `'eve'` | | | returns `true` unchanged |
| 5 | back in `'level'` | | | returns `true` unchanged |

**Time complexity:** O(n) calls in the worst case, where `n` is the number of letters (about `n / 2`), plus the copying done by `slice`. It can stop much earlier on a mismatch.

**Space complexity:** O(n) auxiliary space for the waiting calls and the slices.

**Edge cases:** The empty text and one letter are palindromes; a two-letter text is a palindrome only if the letters match.

**Additional test:** `isPalindromeText('abcda')` returns `false` because the mismatch only appears in the middle (also asserted above).

### Solution 14: Fix the Missing Return

```js
const assert = require('node:assert/strict');

function sumOfDoublesTo(n) {
  if (n === 0) {
    return 0;
  }
  return sumOfDoublesTo(n - 1) + 2 * n; // the word "return" was missing in the broken version
}

// A loop version, used only to check the recursive one.
function sumOfDoublesLoop(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + 2 * number;
  }
  return total;
}

assert.equal(sumOfDoublesTo(3), 12);
assert.equal(sumOfDoublesTo(0), 0);
assert.equal(sumOfDoublesTo(1), 2);
for (let n = 0; n <= 50; n++) {
  assert.equal(sumOfDoublesTo(n), sumOfDoublesLoop(n)); // additional test: both versions agree
}
console.log('Solution 14: all tests passed');
```

**Approach:** The broken version computed `sumOfDoublesTo(n - 1) + 2 * n` and then threw the number away, because the line has no `return`. A function that ends without returning gives back `undefined`, so every call above the base case returned `undefined`, including the first. No error message is shown, which is why this bug is easy to miss. The fix is one word. A good habit: every path through a recursive function must end in a `return`.

**Dry run (call `sumOfDoublesTo(3)`):**

| Step | Call | `n === 0`? | What happens |
|---|---|---|---|
| 1 | `sumOfDoublesTo(3)` | no | waits for `sumOfDoublesTo(2)`; will add 6 |
| 2 | `sumOfDoublesTo(2)` | no | waits for `sumOfDoublesTo(1)`; will add 4 |
| 3 | `sumOfDoublesTo(1)` | no | waits for `sumOfDoublesTo(0)`; will add 2 |
| 4 | `sumOfDoublesTo(0)` | yes | returns 0 |
| 5 | back in `n` = 1 | | returns `0 + 2` = 2 |
| 6 | back in `n` = 2 | | returns `2 + 4` = 6 |
| 7 | back in `n` = 3 | | returns `6 + 6` = 12 |

**Time complexity:** O(n) calls, where `n` is the argument.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `0` returns 0. The closed form is `n * (n + 1)`, which could be used to check results.

**Additional test:** the recursive and the loop version agree for every `n` from 0 to 50 (asserted in the loop above).

### Solution 15: Fix the Wrong Base Value

```js
const assert = require('node:assert/strict');

function digitProductOf(n) {
  if (n < 10) {
    return n; // one digit (or 0): the product is the digit itself
  }
  return (n % 10) * digitProductOf(Math.floor(n / 10));
}

assert.equal(digitProductOf(234), 24);
assert.equal(digitProductOf(305), 0);
assert.equal(digitProductOf(7), 7);
assert.equal(digitProductOf(0), 0); // edge case: zero is one digit
assert.equal(digitProductOf(999999999), 387420489); // additional test: nine 9s, which is 9 to the power 9
console.log('Solution 15: all tests passed');
```

**Approach:** The broken version stopped at `n === 0` and returned `0`. Every chain of calls ends at 0, so every product was multiplied by that `0`. A base answer must be a value that fits the combine step, and for multiplication that is `1`, not `0`. But `n === 0` returning `1` would also be wrong, because it would claim that `0` has product 1. The cleaner fix is to stop earlier: a number below 10 is a single digit, and a single digit is its own product. That also covers `0`.

**Dry run (call `digitProductOf(234)`):**

| Step | Call | `n < 10`? | What happens |
|---|---|---|---|
| 1 | `digitProductOf(234)` | no | last digit 4, waits for `digitProductOf(23)` |
| 2 | `digitProductOf(23)` | no | last digit 3, waits for `digitProductOf(2)` |
| 3 | `digitProductOf(2)` | yes | returns 2 |
| 4 | back in `n` = 23 | | returns `3 * 2` = 6 |
| 5 | back in `n` = 234 | | returns `4 * 6` = 24 |

**Time complexity:** O(d) calls, where `d` is the number of digits of `n`.

**Space complexity:** O(d) auxiliary space for the waiting calls.

**Edge cases:** `0` returns 0 and any number with a digit 0 returns 0, as it should. A one-digit number returns itself.

**Additional test:** `digitProductOf(999999999)` returns `387420489` (also asserted above).

### Solution 16: Fix the Skipped Base Case

```js
const assert = require('node:assert/strict');

function sumEveryOtherDown(n) {
  if (n <= 0) {
    return 0; // "at or below 0", because a step of 2 can jump over exactly 0
  }
  return n + sumEveryOtherDown(n - 2);
}

assert.equal(sumEveryOtherDown(6), 12);
assert.equal(sumEveryOtherDown(7), 16);
assert.equal(sumEveryOtherDown(0), 0);
assert.equal(sumEveryOtherDown(1), 1);
assert.equal(sumEveryOtherDown(100), 2550); // additional test: 2 + 4 + ... + 100
assert.equal(sumEveryOtherDown(99), 2500); // 1 + 3 + ... + 99 is 50 * 50
console.log('Solution 16: all tests passed');
```

**Approach:** The broken version tested `n === 0`. From an even start the arguments 6, 4, 2, 0 land on 0, but from an odd start they are 7, 5, 3, 1, -1, -3, ... and the sequence jumps over 0. Writing out the arguments for an odd input shows it. The test `n <= 0` catches 0 and every negative number, so both parities stop. The base answer stays 0, because nothing above 0 is left to add.

**Dry run (call `sumEveryOtherDown(5)`):**

| Step | Call | `n <= 0`? | What happens |
|---|---|---|---|
| 1 | `sumEveryOtherDown(5)` | no | waits for `sumEveryOtherDown(3)`; will add 5 |
| 2 | `sumEveryOtherDown(3)` | no | waits for `sumEveryOtherDown(1)`; will add 3 |
| 3 | `sumEveryOtherDown(1)` | no | waits for `sumEveryOtherDown(-1)`; will add 1 |
| 4 | `sumEveryOtherDown(-1)` | yes | returns 0 |
| 5 | back in `n` = 1 | | returns `1 + 0` = 1 |
| 6 | back in `n` = 3 | | returns `3 + 1` = 4 |
| 7 | back in `n` = 5 | | returns `5 + 4` = 9 |

**Time complexity:** O(n) calls, about `n / 2`, where `n` is the argument.

**Space complexity:** O(n) auxiliary space, about `n / 2` waiting calls.

**Edge cases:** `0` returns 0 at once; `1` makes one extra call (for -1) and returns 1.

**Additional test:** `sumEveryOtherDown(99)` returns `2500`, the sum of the odd numbers up to 99 (also asserted above).

### Solution 17: Count a Letter

```js
const assert = require('node:assert/strict');

function countLetterIn(text, letter) {
  if (text === '') {
    return 0;
  }
  const restCount = countLetterIn(text.slice(1), letter);
  if (text[0] === letter) {
    return 1 + restCount;
  }
  return restCount;
}

assert.equal(countLetterIn('banana', 'a'), 3);
assert.equal(countLetterIn('hello', 'z'), 0);
assert.equal(countLetterIn('', 'a'), 0);
assert.equal(countLetterIn('aaaa', 'a'), 4);
assert.equal(countLetterIn('Banana', 'b'), 0); // additional test: letters are case-sensitive
assert.equal(countLetterIn('mississippi', 's'), 4);
console.log('Solution 17: all tests passed');
```

**Approach:** The count for a text is the count for the rest of the text, plus 1 when the first letter is the one we want. The recursive call comes first and its answer is stored in `restCount`. Then the combine step looks at the first letter and decides whether to add 1. The empty text has none of any letter. The `letter` parameter is passed along unchanged in every call, like the base in Problem 06.

**Dry run (call `countLetterIn('aba', 'a')`):**

| Step | Call | Text empty? | What happens |
|---|---|---|---|
| 1 | `countLetterIn('aba', 'a')` | no | waits for the call on `'ba'` |
| 2 | `countLetterIn('ba', 'a')` | no | waits for the call on `'a'` |
| 3 | `countLetterIn('a', 'a')` | no | waits for the call on `''` |
| 4 | `countLetterIn('', 'a')` | yes | returns 0 |
| 5 | back in `'a'` | | first letter matches: returns `1 + 0` = 1 |
| 6 | back in `'ba'` | | `'b'` does not match: returns 1 |
| 7 | back in `'aba'` | | `'a'` matches: returns `1 + 1` = 2 |

**Time complexity:** O(n) calls, where `n` is the number of characters, plus the copying done by `slice(1)` (up to O(n²) characters in a simple model).

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** The empty text returns 0; letters of a different case do not match.

**Additional test:** `countLetterIn('Banana', 'b')` returns `0`, because `'B'` and `'b'` are different (also asserted above).

### Solution 18: Handshakes

```js
const assert = require('node:assert/strict');

function handshakesAmong(people) {
  if (people <= 1) {
    return 0;
  }
  const handsShakenByNewcomer = people - 1;
  return handsShakenByNewcomer + handshakesAmong(people - 1);
}

assert.equal(handshakesAmong(4), 6);
assert.equal(handshakesAmong(1), 0);
assert.equal(handshakesAmong(0), 0);
assert.equal(handshakesAmong(2), 1);
assert.equal(handshakesAmong(10), 45);
assert.equal(handshakesAmong(1000), (1000 * 999) / 2); // additional test: the closed formula n(n-1)/2
console.log('Solution 18: all tests passed');
```

**Approach:** Imagine the guests arriving one at a time. The last guest shakes hands with all `people - 1` guests already there, and the guests before them have already made `handshakesAmong(people - 1)` handshakes between themselves. Turning a real situation into "the answer for `n` from the answer for `n - 1`" is the same skill as the three questions in the lesson. With 0 or 1 guests nobody shakes hands.

**Dry run (call `handshakesAmong(4)`):**

| Step | Call | `people <= 1`? | What happens |
|---|---|---|---|
| 1 | `handshakesAmong(4)` | no | waits for `(3)`; the newcomer adds 3 |
| 2 | `handshakesAmong(3)` | no | waits for `(2)`; the newcomer adds 2 |
| 3 | `handshakesAmong(2)` | no | waits for `(1)`; the newcomer adds 1 |
| 4 | `handshakesAmong(1)` | yes | returns 0 |
| 5 | back in `people` = 2 | | returns `1 + 0` = 1 |
| 6 | back in `people` = 3 | | returns `2 + 1` = 3 |
| 7 | back in `people` = 4 | | returns `3 + 3` = 6 |

**Time complexity:** O(n) calls, where `n` is the number of guests.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** 0 and 1 guest give 0 handshakes; 2 guests give 1.

**Additional test:** `handshakesAmong(1000)` equals the closed formula `n * (n - 1) / 2`, which is 499500 (also asserted above).

### Solution 19: Down Then Up

```js
const assert = require('node:assert/strict');

function printDownThenUp(n) {
  if (n === 0) {
    return;
  }
  console.log(n); // before the call: runs on the way down
  printDownThenUp(n - 1);
  console.log(n); // after the call: runs on the way back up
}

// Testing helper: runs fn and returns the lines it passed to console.log.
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

assert.deepEqual(captureLogs(() => printDownThenUp(3)), ['3', '2', '1', '1', '2', '3']);
assert.deepEqual(captureLogs(() => printDownThenUp(0)), []);
assert.deepEqual(captureLogs(() => printDownThenUp(1)), ['1', '1']);
assert.deepEqual(captureLogs(() => printDownThenUp(4)), ['4', '3', '2', '1', '1', '2', '3', '4']); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Each call prints its own `n` twice, once before and once after the recursive call. Lines before the call happen while the calls go **down**, so they print n, n - 1, ..., 1. Lines after the call happen while the calls come back **up**, so they print 1, 2, ..., n. The base case does nothing and returns without printing. The helper `captureLogs` collects the printed lines so that the test can compare them.

**Dry run (call `printDownThenUp(2)`):**

| Step | Event | Printed at this step | Printed so far |
|---|---|---|---|
| 1 | `printDownThenUp(2)` starts, prints before its call | `2` | 2 |
| 2 | `printDownThenUp(1)` starts, prints before its call | `1` | 2, 1 |
| 3 | `printDownThenUp(0)` hits the base case | nothing | 2, 1 |
| 4 | back in `n` = 1, prints after its call | `1` | 2, 1, 1 |
| 5 | back in `n` = 2, prints after its call | `2` | 2, 1, 1, 2 |

**Time complexity:** O(n) calls, where `n` is the argument, and `2n` lines printed.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `0` prints nothing; `1` prints `1` twice.

**Additional test:** `printDownThenUp(4)` prints `4 3 2 1 1 2 3 4` (also asserted above).

### Solution 20: Sum Between Two Numbers

```js
const assert = require('node:assert/strict');

function sumBetween(low, high) {
  if (low > high) {
    return 0;
  }
  return low + sumBetween(low + 1, high);
}

assert.equal(sumBetween(3, 6), 18);
assert.equal(sumBetween(5, 4), 0);
assert.equal(sumBetween(7, 7), 7);
assert.equal(sumBetween(-2, 2), 0);
assert.equal(sumBetween(-3, -1), -6);
assert.equal(sumBetween(1, 100), 5050); // additional test: the classic 1 to 100
console.log('Solution 20: all tests passed');
```

**Approach:** The numbers from `low` to `high` are `low` plus the numbers from `low + 1` to `high`. The argument `low` climbs, and the problem gets smaller because the range gets shorter. The distance `high - low` is what shrinks. When `low` passes `high` the range is empty, so the sum is 0. A one-number range such as `(7, 7)` adds `7` and then reaches the empty range `(8, 7)`.

**Dry run (call `sumBetween(3, 5)`):**

| Step | Call | `low > high`? | What happens |
|---|---|---|---|
| 1 | `sumBetween(3, 5)` | no | waits for `sumBetween(4, 5)`; will add 3 |
| 2 | `sumBetween(4, 5)` | no | waits for `sumBetween(5, 5)`; will add 4 |
| 3 | `sumBetween(5, 5)` | no | waits for `sumBetween(6, 5)`; will add 5 |
| 4 | `sumBetween(6, 5)` | yes | returns 0 |
| 5 | back in `low` = 5 | | returns `5 + 0` = 5 |
| 6 | back in `low` = 4 | | returns `4 + 5` = 9 |
| 7 | back in `low` = 3 | | returns `3 + 9` = 12 |

**Time complexity:** O(k) calls, where `k = high - low + 1` is the number of integers in the range (or 1 call when the range is empty).

**Space complexity:** O(k) auxiliary space for the waiting calls.

**Edge cases:** `low > high` returns 0; `low === high` returns that number; negative ranges work the same way.

**Additional test:** `sumBetween(1, 100)` returns `5050` (also asserted above).

### Solution 21: Euclid's GCD

```js
const assert = require('node:assert/strict');

function gcdOf(a, b) {
  if (b === 0) {
    return a;
  }
  return gcdOf(b, a % b);
}

// The loop from the previous topic, used only to check the recursive version.
function gcdLoop(a, b) {
  while (b !== 0) {
    const remainder = a % b;
    a = b;
    b = remainder;
  }
  return a;
}

assert.equal(gcdOf(48, 18), 6);
assert.equal(gcdOf(18, 48), 6);
assert.equal(gcdOf(7, 0), 7);
assert.equal(gcdOf(0, 5), 5);
assert.equal(gcdOf(832040, 514229), 1); // additional test: consecutive Fibonacci numbers, the slowest case
for (let a = 1; a <= 30; a++) {
  for (let b = 1; b <= 30; b++) {
    assert.equal(gcdOf(a, b), gcdLoop(a, b));
  }
}
console.log('Solution 21: all tests passed');
```

**Approach:** Euclid's rule says that `gcd(a, b)` equals `gcd(b, a % b)`, and that the process stops with `a` when `b` reaches 0. The remainder `a % b` is always smaller than `b`, so the second argument gets strictly smaller and must reach 0. The recursive call is the loop's "move to the next pair" and its answer is returned unchanged, so there is no combine step. If `a` is smaller than `b`, then `a % b` is `a`, so the first call simply swaps the two numbers.

**Dry run (call `gcdOf(48, 18)`):**

| Step | Call | `b === 0`? | What happens |
|---|---|---|---|
| 1 | `gcdOf(48, 18)` | no | `48 % 18` is 12, so it calls `gcdOf(18, 12)` |
| 2 | `gcdOf(18, 12)` | no | `18 % 12` is 6, so it calls `gcdOf(12, 6)` |
| 3 | `gcdOf(12, 6)` | no | `12 % 6` is 0, so it calls `gcdOf(6, 0)` |
| 4 | `gcdOf(6, 0)` | yes | returns 6 |
| 5 | back in `gcdOf(12, 6)` | | returns 6 unchanged |
| 6 | back in `gcdOf(18, 12)` | | returns 6 unchanged |
| 7 | back in `gcdOf(48, 18)` | | returns 6 unchanged |

**Time complexity:** O(log(min(a, b))) calls: the remainder shrinks quickly, at least by half every two calls. The loop version has the same count.

**Space complexity:** O(log(min(a, b))) auxiliary space for the waiting calls, against O(1) for the loop.

**Edge cases:** `gcdOf(7, 0)` stops at once with 7, and `gcdOf(0, 5)` takes one step to become `gcdOf(5, 0)`. Both zero is excluded by the constraints.

**Additional test:** `gcdOf(832040, 514229)` returns `1`. Consecutive Fibonacci numbers need the most steps, yet it still takes only about 30 calls (also asserted above, together with a comparison against the loop for every pair from 1 to 30).

### Solution 22: Binary Text

```js
const assert = require('node:assert/strict');

function toBinaryText(n) {
  if (n < 2) {
    return String(n);
  }
  return toBinaryText(Math.floor(n / 2)) + (n % 2);
}

assert.equal(toBinaryText(10), '1010');
assert.equal(toBinaryText(0), '0');
assert.equal(toBinaryText(1), '1');
assert.equal(toBinaryText(255), '11111111');
for (let n = 0; n <= 64; n++) {
  assert.equal(toBinaryText(n), n.toString(2)); // additional test: agrees with the built-in conversion
}
console.log('Solution 22: all tests passed');
```

**Approach:** The binary text of `n` is the binary text of the number with its last binary digit removed (`Math.floor(n / 2)`), followed by that last digit (`n % 2`). The digit is joined **after** the recursive call, which is how the remainders come out in the right order: the loop-based method produced them last to first and needed a reversal. Numbers 0 and 1 are single binary digits, so `String(n)` is the base case. The `+` joins a text and a number into a text.

**Dry run (call `toBinaryText(10)`):**

| Step | Call | `n < 2`? | What happens |
|---|---|---|---|
| 1 | `toBinaryText(10)` | no | waits for `toBinaryText(5)`; will join `10 % 2` = 0 |
| 2 | `toBinaryText(5)` | no | waits for `toBinaryText(2)`; will join `5 % 2` = 1 |
| 3 | `toBinaryText(2)` | no | waits for `toBinaryText(1)`; will join `2 % 2` = 0 |
| 4 | `toBinaryText(1)` | yes | returns `'1'` |
| 5 | back in `n` = 2 | | returns `'1' + 0` = `'10'` |
| 6 | back in `n` = 5 | | returns `'10' + 1` = `'101'` |
| 7 | back in `n` = 10 | | returns `'101' + 0` = `'1010'` |

**Time complexity:** O(log n) calls, where `n` is the number, because the number is halved each time (about `log2(n) + 1` calls).

**Space complexity:** O(log n) auxiliary space for the waiting calls, plus the result text.

**Edge cases:** `0` returns `'0'` and `1` returns `'1'`. Without the base case at 2, `0` would keep calling itself.

**Additional test:** the result matches `n.toString(2)` for every `n` from 0 to 64 (asserted above; the built-in is used only to check).

### Solution 23: Steps to Zero

```js
const assert = require('node:assert/strict');

function stepsToZero(n) {
  if (n === 0) {
    return 0;
  }
  if (n % 2 === 0) {
    return 1 + stepsToZero(n / 2);
  }
  return 1 + stepsToZero(n - 1);
}

assert.equal(stepsToZero(14), 6);
assert.equal(stepsToZero(0), 0);
assert.equal(stepsToZero(1), 1);
assert.equal(stepsToZero(8), 4);
assert.equal(stepsToZero(123), 12); // additional test
assert.equal(stepsToZero(1000000000), 42);
console.log('Solution 23: all tests passed');
```

**Approach:** Each call counts one step (the `1 +`) and then hands the changed number to the next call. The rule picks the smaller problem: an even number is halved, an odd number loses 1, which makes it even for the next call. Both moves make the number smaller, and `n` can only reach 0 from 1, so the base case is always reached. The step count is at most about twice the number of binary digits of `n`.

**Dry run (call `stepsToZero(14)`):** read the last column from the bottom upwards, since answers are produced from the base case outwards.

| Call | `n === 0`? | Even? | Passes on | Returns |
|---|---|---|---|---|
| `stepsToZero(14)` | no | yes | 7 | `1 + 5` = 6 |
| `stepsToZero(7)` | no | no | 6 | `1 + 4` = 5 |
| `stepsToZero(6)` | no | yes | 3 | `1 + 3` = 4 |
| `stepsToZero(3)` | no | no | 2 | `1 + 2` = 3 |
| `stepsToZero(2)` | no | yes | 1 | `1 + 1` = 2 |
| `stepsToZero(1)` | no | no | 0 | `1 + 0` = 1 |
| `stepsToZero(0)` | yes | | | 0 |

**Time complexity:** O(log n) calls, where `n` is the argument: every two calls at least halve the number.

**Space complexity:** O(log n) auxiliary space for the waiting calls.

**Edge cases:** `0` returns 0; `1` returns 1 (subtract 1 gives 0).

**Additional test:** `stepsToZero(123)` returns `12`, and `stepsToZero(1000000000)` returns `42` with only 43 calls (both asserted above).

### Solution 24: Digital Root

```js
const assert = require('node:assert/strict');

// A recursive helper: the sum of the digits of n (as in Problem 07).
function digitSumOf(n) {
  if (n === 0) {
    return 0;
  }
  return (n % 10) + digitSumOf(Math.floor(n / 10));
}

function digitalRootOf(n) {
  if (n < 10) {
    return n;
  }
  return digitalRootOf(digitSumOf(n));
}

assert.equal(digitalRootOf(493193), 2);
assert.equal(digitalRootOf(7), 7);
assert.equal(digitalRootOf(38), 2);
assert.equal(digitalRootOf(0), 0);
assert.equal(digitalRootOf(999999999), 9);
for (let n = 1; n <= 300; n++) {
  assert.equal(digitalRootOf(n), 1 + ((n - 1) % 9)); // additional test: the known formula for n >= 1
}
console.log('Solution 24: all tests passed');
```

**Approach:** A number with one digit is its own digital root: the base case. Otherwise the digit sum is a smaller number (a number with two or more digits is larger than its digit sum, since each digit is worth at least its face value and the higher places are worth more), and its digital root is the same as the original's. So the smaller problem is the **digit sum of `n`**, not `n - 1`. `digitalRootOf` has one recursive call, and the helper `digitSumOf` has one as well, so each function stays linear.

**Dry run (call `digitalRootOf(493193)`):**

| Step | Call | `n < 10`? | Digit sum of `n` | What happens |
|---|---|---|---|---|
| 1 | `digitalRootOf(493193)` | no | 29 | waits for `digitalRootOf(29)` |
| 2 | `digitalRootOf(29)` | no | 11 | waits for `digitalRootOf(11)` |
| 3 | `digitalRootOf(11)` | no | 2 | waits for `digitalRootOf(2)` |
| 4 | `digitalRootOf(2)` | yes | (not needed) | returns 2 |
| 5 | back in `n` = 11 | | | returns 2 unchanged |
| 6 | back in `n` = 29 | | | returns 2 unchanged |
| 7 | back in `n` = 493193 | | | returns 2 unchanged |

**Time complexity:** the helper takes O(d) calls for a number with `d` digits, and `digitalRootOf` makes very few calls (at most about 3 for numbers up to a billion). The total is O(d).

**Space complexity:** O(d) auxiliary space for the waiting calls of the helper.

**Edge cases:** `0` returns 0; every single digit returns itself.

**Additional test:** for `n` from 1 to 300 the result equals `1 + (n - 1) % 9`, a known formula (asserted above).

### Solution 25: Sum of a List

```js
const assert = require('node:assert/strict');

function sumOfList(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  return numbers[0] + sumOfList(numbers.slice(1));
}

assert.equal(sumOfList([4, 8, 15]), 27);
assert.equal(sumOfList([]), 0);
assert.equal(sumOfList([10]), 10);
assert.equal(sumOfList([-5, 5]), 0);
const original = [3, 1, 2];
sumOfList(original);
assert.deepEqual(original, [3, 1, 2]); // additional test: slice makes copies, so the input is not changed

const longList = [];
for (let number = 1; number <= 1000; number++) {
  longList.push(number);
}
assert.equal(sumOfList(longList), 500500);
console.log('Solution 25: all tests passed');
```

**Approach:** The sum of a list is its first item plus the sum of the rest, and the empty list sums to 0. `numbers.slice(1)` is the smaller problem: a **new** array with the first item left out, so the original array is never changed. The base case must test for the empty list **before** reading `numbers[0]`, since an empty list has no first item.

**Dry run (call `sumOfList([4, 8, 15])`):**

| Step | Call | Empty? | What happens |
|---|---|---|---|
| 1 | `sumOfList([4, 8, 15])` | no | waits for `sumOfList([8, 15])`; will add 4 |
| 2 | `sumOfList([8, 15])` | no | waits for `sumOfList([15])`; will add 8 |
| 3 | `sumOfList([15])` | no | waits for `sumOfList([])`; will add 15 |
| 4 | `sumOfList([])` | yes | returns 0 |
| 5 | back in `[15]` | | returns `15 + 0` = 15 |
| 6 | back in `[8, 15]` | | returns `8 + 15` = 23 |
| 7 | back in `[4, 8, 15]` | | returns `4 + 23` = 27 |

**Time complexity:** O(n) calls, where `n` is the length of the list, plus the copying done by `slice(1)`: each call copies up to `n - 1` items, so counting copies the work is O(n²) in a simple model. A later topic passes an index instead to avoid that.

**Space complexity:** O(n) auxiliary space for the waiting calls (O(n²) items if you count every copy that is alive at once).

**Edge cases:** the empty list returns 0; one item returns that item; negative numbers cancel as usual.

**Additional test:** after `sumOfList(original)` the array `original` is unchanged, and a list of 1 to 1000 sums to `500500` (both asserted above).

### Solution 26: Largest in a List

```js
const assert = require('node:assert/strict');

function largestInList(numbers) {
  if (numbers.length === 1) {
    return numbers[0];
  }
  const largestOfRest = largestInList(numbers.slice(1));
  return Math.max(numbers[0], largestOfRest);
}

assert.equal(largestInList([3, 9, 4]), 9);
assert.equal(largestInList([-8]), -8);
assert.equal(largestInList([7, 7, 7]), 7);
assert.equal(largestInList([-5, -2, -9]), -2); // additional test: all negative
assert.equal(largestInList([10, 2, 3]), 10); // the largest is the first item
console.log('Solution 26: all tests passed');
```

**Approach:** The largest item of a list is the larger of the first item and the largest of the rest. The base case is one item, because with nothing to compare against that item is the largest, and because an empty list has no largest item at all (starting from an empty list would need a made-up starting value such as `-Infinity`). The recursive call returns the largest of the rest, and `Math.max` is the combine step.

**Dry run (call `largestInList([3, 9, 4])`):**

| Step | Call | Length is 1? | What happens |
|---|---|---|---|
| 1 | `largestInList([3, 9, 4])` | no | waits for `largestInList([9, 4])` |
| 2 | `largestInList([9, 4])` | no | waits for `largestInList([4])` |
| 3 | `largestInList([4])` | yes | returns 4 |
| 4 | back in `[9, 4]` | | returns `Math.max(9, 4)` = 9 |
| 5 | back in `[3, 9, 4]` | | returns `Math.max(3, 9)` = 9 |

**Time complexity:** O(n) calls, where `n` is the length of the list, plus the copying done by `slice(1)` (up to O(n²) items in a simple model).

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** a one-item list returns that item; negative numbers work, because nothing is compared with a starting value of 0. An empty list is excluded by the constraints.

**Additional test:** `largestInList([-5, -2, -9])` returns `-2` (also asserted above).

### Solution 27: List Contains a Value

```js
const assert = require('node:assert/strict');

function listContainsValue(items, target) {
  if (items.length === 0) {
    return false;
  }
  if (items[0] === target) {
    return true; // found: no further call is made
  }
  return listContainsValue(items.slice(1), target);
}

assert.equal(listContainsValue([5, 8, 2], 8), true);
assert.equal(listContainsValue([5, 8, 2], 9), false);
assert.equal(listContainsValue([], 1), false);
assert.equal(listContainsValue(['a', 'b'], 'b'), true); // additional test: texts work too
assert.equal(listContainsValue([1, 2, 3], '2'), false); // === does not treat 2 and '2' as equal
console.log('Solution 27: all tests passed');
```

**Approach:** There are two ways to finish. If the first item is the target, the answer is `true` immediately and the rest of the list is never examined. If it is not, the answer for the whole list is the answer for the rest. The empty list is where an unsuccessful search ends: `false`. The function never combines anything, it only passes the answer through.

**Dry run (call `listContainsValue([5, 8, 2], 8)`):**

| Step | Call | Empty? | `items[0] === 8`? | What happens |
|---|---|---|---|---|
| 1 | `listContainsValue([5, 8, 2], 8)` | no | no (5) | calls `listContainsValue([8, 2], 8)` |
| 2 | `listContainsValue([8, 2], 8)` | no | yes (8) | returns `true`, no further call |
| 3 | back in `[5, 8, 2]` | | | returns `true` unchanged |

For a missing target such as 9 the calls continue to `[2]` and then `[]`, which returns `false`, and that `false` is passed back unchanged.

**Time complexity:** O(n) calls in the worst case, where `n` is the length of the list; fewer when the target is found early. `slice(1)` adds copying.

**Space complexity:** O(n) auxiliary space for the waiting calls in the worst case.

**Edge cases:** the empty list returns `false`; a target in the first position needs only one call; `===` means `2` and `'2'` are different.

**Additional test:** `listContainsValue([1, 2, 3], '2')` returns `false` (also asserted above).

### Solution 28: Is the List Sorted

```js
const assert = require('node:assert/strict');

function isListSorted(numbers) {
  if (numbers.length <= 1) {
    return true;
  }
  if (numbers[0] > numbers[1]) {
    return false;
  }
  return isListSorted(numbers.slice(1));
}

assert.equal(isListSorted([1, 3, 3, 7]), true);
assert.equal(isListSorted([1, 5, 2]), false);
assert.equal(isListSorted([]), true);
assert.equal(isListSorted([4]), true);
assert.equal(isListSorted([3, 2]), false);
assert.equal(isListSorted([-3, -1, 0, 0, 8]), true); // additional test: negatives and equal neighbours
console.log('Solution 28: all tests passed');
```

**Approach:** A list is sorted when its first two items are in order and the list that starts at the second item is also sorted. Each call checks one pair. A list with fewer than two items has no pair, so it is sorted: that is the base case. The first out-of-order pair ends the whole check with `false`, so the function can stop long before the end.

**Dry run (call `isListSorted([1, 5, 2])`):**

| Step | Call | Length <= 1? | First > second? | What happens |
|---|---|---|---|---|
| 1 | `isListSorted([1, 5, 2])` | no | `1 > 5`? no | calls `isListSorted([5, 2])` |
| 2 | `isListSorted([5, 2])` | no | `5 > 2`? yes | returns `false` |
| 3 | back in `[1, 5, 2]` | | | returns `false` unchanged |

**Time complexity:** O(n) calls in the worst case, where `n` is the length of the list (when it is sorted), plus the copying done by `slice(1)`.

**Space complexity:** O(n) auxiliary space for the waiting calls in the worst case.

**Edge cases:** the empty list and one item are sorted; equal neighbours are allowed because the test is `>`, not `>=`.

**Additional test:** `isListSorted([-3, -1, 0, 0, 8])` returns `true` (also asserted above).

### Solution 29: Reverse a List

```js
const assert = require('node:assert/strict');

function reverseList(items) {
  if (items.length === 0) {
    return [];
  }
  const firstItem = items[0];
  const reversedRest = reverseList(items.slice(1));
  return reversedRest.concat([firstItem]);
}

assert.deepEqual(reverseList([1, 2, 3]), [3, 2, 1]);
assert.deepEqual(reverseList([]), []);
assert.deepEqual(reverseList(['a']), ['a']);
const original = ['x', 'y', 'z'];
assert.deepEqual(reverseList(original), ['z', 'y', 'x']);
assert.deepEqual(original, ['x', 'y', 'z']); // additional test: the input is not changed
console.log('Solution 29: all tests passed');
```

**Approach:** The reverse of a list is the reverse of the rest followed by the first item. The first item must go at the **end**, so it is added after the recursive call, with `concat`. `concat` and `slice` both build **new** arrays, so the original is not changed (unlike the built-in `reverse`, which changes the array it is called on). The item is wrapped in `[firstItem]` so that `concat` adds it as one item, even when the item is itself a list.

**Dry run (call `reverseList([1, 2, 3])`):**

| Step | Call | Empty? | What happens |
|---|---|---|---|
| 1 | `reverseList([1, 2, 3])` | no | waits for `reverseList([2, 3])`; keeps 1 |
| 2 | `reverseList([2, 3])` | no | waits for `reverseList([3])`; keeps 2 |
| 3 | `reverseList([3])` | no | waits for `reverseList([])`; keeps 3 |
| 4 | `reverseList([])` | yes | returns `[]` |
| 5 | back in `[3]` | | returns `[].concat([3])` = `[3]` |
| 6 | back in `[2, 3]` | | returns `[3].concat([2])` = `[3, 2]` |
| 7 | back in `[1, 2, 3]` | | returns `[3, 2].concat([1])` = `[3, 2, 1]` |

**Time complexity:** O(n) calls, where `n` is the length of the list. Each `concat` and `slice` copies up to `n` items, so counting copies the work is O(n²) in a simple model.

**Space complexity:** O(n) auxiliary space for the waiting calls, plus the new array (the output).

**Edge cases:** the empty list gives a new empty list; one item gives a copy.

**Additional test:** after reversing `['x', 'y', 'z']`, the original is still `['x', 'y', 'z']` (also asserted above).

### Solution 30: Dashes Between Letters

```js
const assert = require('node:assert/strict');

function joinWithDashes(text) {
  if (text.length <= 1) {
    return text;
  }
  return text[0] + '-' + joinWithDashes(text.slice(1));
}

assert.equal(joinWithDashes('abc'), 'a-b-c');
assert.equal(joinWithDashes('x'), 'x');
assert.equal(joinWithDashes(''), '');
assert.equal(joinWithDashes('ab'), 'a-b');
assert.equal(joinWithDashes('2024'), '2-0-2-4'); // additional test: digits are just characters
console.log('Solution 30: all tests passed');
```

**Approach:** The dashed version of a text is its first letter, a dash, and the dashed version of the rest. The dash is only needed when something follows, so the base case is a text of **at most one letter**, returned unchanged. With a base case at the empty text, the last letter would be followed by a dash and then by `''`, giving `'a-b-c-'`. The same idea as Problem 04: pick the base case that matches where the separator stops.

**Dry run (call `joinWithDashes('abc')`):**

| Step | Call | Length <= 1? | What happens |
|---|---|---|---|
| 1 | `joinWithDashes('abc')` | no | waits for `joinWithDashes('bc')`; will join `'a-'` in front |
| 2 | `joinWithDashes('bc')` | no | waits for `joinWithDashes('c')`; will join `'b-'` in front |
| 3 | `joinWithDashes('c')` | yes | returns `'c'` |
| 4 | back in `'bc'` | | returns `'b' + '-' + 'c'` = `'b-c'` |
| 5 | back in `'abc'` | | returns `'a' + '-' + 'b-c'` = `'a-b-c'` |

**Time complexity:** O(n) calls, where `n` is the number of characters, plus the copying done by `slice(1)` and the joins.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** the empty text and a one-letter text come back unchanged, with no dash.

**Additional test:** `joinWithDashes('2024')` returns `'2-0-2-4'` (also asserted above).

### Solution 31: Fast Power

```js
const assert = require('node:assert/strict');

function fastPower(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  const half = fastPower(base, Math.floor(exponent / 2)); // one call, answer kept in a variable
  if (exponent % 2 === 0) {
    return half * half;
  }
  return base * half * half;
}

// A copy of the same function with a counter added, to count its calls.
let calls = 0;
function fastPowerCounting(base, exponent) {
  calls = calls + 1;
  if (exponent === 0) {
    return 1;
  }
  const half = fastPowerCounting(base, Math.floor(exponent / 2));
  return exponent % 2 === 0 ? half * half : base * half * half;
}

assert.equal(fastPower(3, 5), 243);
assert.equal(fastPower(1, 1000000), 1);
assert.equal(fastPower(7, 0), 1);
assert.equal(fastPower(0, 5), 0);
for (let base = 0; base <= 9; base++) {
  for (let exponent = 0; exponent <= 15; exponent++) {
    assert.equal(fastPower(base, exponent), base ** exponent);
  }
}
fastPowerCounting(1, 1000000);
assert.equal(calls, 21); // additional test: 21 calls for an exponent of one million
console.log('Solution 31: all tests passed');
```

**Approach:** If `half` is the answer for `Math.floor(exponent / 2)`, then `half * half` is the answer for an even exponent, and `base * half * half` for an odd one (the one extra factor of `base` that rounding down left out). The exponent is cut roughly in half on every call, so it reaches 0 quickly. The recursive call is made **once** and stored in `half`. Writing `fastPower(base, k) * fastPower(base, k)` would compute the same value twice, and that is a different kind of recursion, with two calls, which a later topic studies.

**Dry run (call `fastPower(3, 5)`):**

| Step | Call | `exponent === 0`? | What happens |
|---|---|---|---|
| 1 | `fastPower(3, 5)` | no | waits for `fastPower(3, 2)` |
| 2 | `fastPower(3, 2)` | no | waits for `fastPower(3, 1)` |
| 3 | `fastPower(3, 1)` | no | waits for `fastPower(3, 0)` |
| 4 | `fastPower(3, 0)` | yes | returns 1 |
| 5 | back in `exponent` = 1 | | odd: returns `3 * 1 * 1` = 3 |
| 6 | back in `exponent` = 2 | | even: returns `3 * 3` = 9 |
| 7 | back in `exponent` = 5 | | odd: returns `3 * 9 * 9` = 243 |

**Time complexity:** O(log e) calls, where `e` is the exponent: halving reaches 0 in about `log2(e) + 1` calls. Problem 06 needed `e` calls.

**Space complexity:** O(log e) auxiliary space for the waiting calls. Numbers are floating point, so the answer must stay below the largest safe integer.

**Edge cases:** exponent 0 gives 1; base 0 with a positive exponent gives 0; base 1 with a huge exponent still needs only about 21 calls for a million.

**Additional test:** `fastPowerCounting(1, 1000000)` makes exactly 21 calls (asserted above), and the function agrees with `**` for every base 0 to 9 and exponent 0 to 15.

### Solution 32: Translate the Loop

```js
const assert = require('node:assert/strict');

function daysToReach(start, target) {
  if (start >= target) {
    return 0; // the loop's condition "amount < target" turned around
  }
  return 1 + daysToReach(start * 2, target); // one day, then the same question with a doubled amount
}

// The loop from the problem, used only to check the recursive version.
function daysToReachLoop(start, target) {
  let amount = start;
  let days = 0;
  while (amount < target) {
    amount = amount * 2;
    days = days + 1;
  }
  return days;
}

assert.equal(daysToReach(3, 20), 3);
assert.equal(daysToReach(50, 50), 0);
assert.equal(daysToReach(1, 1000000000), 30);
assert.equal(daysToReach(10, 1), 0); // already above the target
for (let start = 1; start <= 20; start++) {
  for (let target = 1; target <= 200; target++) {
    assert.equal(daysToReach(start, target), daysToReachLoop(start, target)); // additional test
  }
}
console.log('Solution 32: all tests passed');
```

**Approach:** Each loop part has a recursive twin. The starting values `amount = start` and `days = 0` become the parameters and the base answer 0. The condition `amount < target` becomes its **opposite** as the base case: stop when `start >= target`. The update `amount = amount * 2` becomes the argument of the recursive call. The counter update `days = days + 1` becomes the `1 +` in front of the call. Here the argument grows, but the call still gets closer to the base case, because the doubled amount is nearer to the target.

**Dry run (call `daysToReach(3, 20)`):**

| Step | Call | `start >= target`? | What happens |
|---|---|---|---|
| 1 | `daysToReach(3, 20)` | no | waits for `daysToReach(6, 20)` |
| 2 | `daysToReach(6, 20)` | no | waits for `daysToReach(12, 20)` |
| 3 | `daysToReach(12, 20)` | no | waits for `daysToReach(24, 20)` |
| 4 | `daysToReach(24, 20)` | yes | returns 0 |
| 5 | back in `start` = 12 | | returns `1 + 0` = 1 |
| 6 | back in `start` = 6 | | returns `1 + 1` = 2 |
| 7 | back in `start` = 3 | | returns `1 + 2` = 3 |

**Time complexity:** O(log(target / start)) calls, because the amount doubles every call; at most about 31 calls for a target of a billion.

**Space complexity:** O(log(target / start)) auxiliary space for the waiting calls, against O(1) for the loop.

**Edge cases:** `start` already at or above `target` returns 0; `start` of 1 with a target of a billion needs 30 days.

**Additional test:** the recursive and loop versions agree for every start from 1 to 20 and every target from 1 to 200 (asserted above).

### Solution 33: Carry the Answer Down

```js
const assert = require('node:assert/strict');

function reverseDigitsOf(n, built = 0) {
  if (n === 0) {
    return built; // every digit has been moved: built is the answer
  }
  const lastDigit = n % 10;
  return reverseDigitsOf(Math.floor(n / 10), built * 10 + lastDigit);
}

assert.equal(reverseDigitsOf(1234), 4321);
assert.equal(reverseDigitsOf(1200), 21);
assert.equal(reverseDigitsOf(0), 0);
assert.equal(reverseDigitsOf(7), 7);
assert.equal(reverseDigitsOf(305), 503);
assert.equal(reverseDigitsOf(987654321), 123456789); // additional test: nine digits
console.log('Solution 33: all tests passed');
```

**Approach:** The answer is built in `built` on the way **down**. Each call takes the last digit of `n`, shifts `built` one place left (`built * 10`) and adds the digit, then passes the shorter `n` and the longer `built` to the next call. This is the "calculator display" from the digit-manipulation lesson, with the loop replaced by calls. When `n` reaches 0 the answer is complete, and the base case returns `built`. The calls above simply return what they get, so there is no combine step on the way up. The default `built = 0` lets callers write `reverseDigitsOf(1234)`.

**Dry run (call `reverseDigitsOf(1234)`):**

| Step | Call | `n === 0`? | Last digit | New `built` | What happens |
|---|---|---|---|---|---|
| 1 | `reverseDigitsOf(1234, 0)` | no | 4 | `0 * 10 + 4` = 4 | calls `reverseDigitsOf(123, 4)` |
| 2 | `reverseDigitsOf(123, 4)` | no | 3 | `4 * 10 + 3` = 43 | calls `reverseDigitsOf(12, 43)` |
| 3 | `reverseDigitsOf(12, 43)` | no | 2 | `43 * 10 + 2` = 432 | calls `reverseDigitsOf(1, 432)` |
| 4 | `reverseDigitsOf(1, 432)` | no | 1 | `432 * 10 + 1` = 4321 | calls `reverseDigitsOf(0, 4321)` |
| 5 | `reverseDigitsOf(0, 4321)` | yes | (none) | (none) | returns 4321 |
| 6 | the four calls above | | | | each returns 4321 unchanged |

**Time complexity:** O(d) calls, where `d` is the number of digits of `n`.

**Space complexity:** O(d) auxiliary space for the waiting calls. Carrying the answer down does not save space here, because each call still waits for the one below it.

**Edge cases:** `0` returns `built`, which is 0; trailing zeros of `n` disappear in the result (`1200` gives `21`).

**Additional test:** `reverseDigitsOf(987654321)` returns `123456789` (also asserted above).

### Solution 34: Power of Two Check

```js
const assert = require('node:assert/strict');

function isPowerOfTwo(n) {
  if (n === 1) {
    return true; // 1 is 2 to the power 0
  }
  if (n % 2 === 1) {
    return false; // an odd number other than 1 can never be halved down to 1
  }
  return isPowerOfTwo(n / 2);
}

assert.equal(isPowerOfTwo(64), true);
assert.equal(isPowerOfTwo(12), false);
assert.equal(isPowerOfTwo(1), true);
assert.equal(isPowerOfTwo(3), false);
assert.equal(isPowerOfTwo(1073741824), true); // additional test: 2 to the power 30
assert.equal(isPowerOfTwo(1000000000), false);
const powers = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024];
for (let n = 1; n <= 1100; n++) {
  assert.equal(isPowerOfTwo(n), powers.includes(n));
}
console.log('Solution 34: all tests passed');
```

**Approach:** A power of two stays a power of two when you halve it, until you reach 1. Any odd number other than 1 is not a power of two, because halving it would leave a fraction. So the function has two ways to stop: `true` at 1, and `false` at an odd number. Otherwise the number is even, and the answer for `n` is the answer for `n / 2`. The division is exact because `n` is even.

**Dry run (call `isPowerOfTwo(12)`):**

| Step | Call | `n === 1`? | Odd? | What happens |
|---|---|---|---|---|
| 1 | `isPowerOfTwo(12)` | no | no | calls `isPowerOfTwo(6)` |
| 2 | `isPowerOfTwo(6)` | no | no | calls `isPowerOfTwo(3)` |
| 3 | `isPowerOfTwo(3)` | no | yes | returns `false` |
| 4 | back in `n` = 6 | | | returns `false` unchanged |
| 5 | back in `n` = 12 | | | returns `false` unchanged |

**Time complexity:** O(log n) calls, where `n` is the argument, because it is halved each time.

**Space complexity:** O(log n) auxiliary space for the waiting calls.

**Edge cases:** `1` is a power of two; `2` halves to 1; any odd number above 1 stops at once. Zero is excluded: halving 0 gives 0 for ever.

**Additional test:** for every `n` from 1 to 1100 the result matches membership in a list of the powers of two up to 1024 (asserted above).

### Solution 35: Collapse Repeats

```js
const assert = require('node:assert/strict');

function collapseRepeats(text) {
  if (text.length <= 1) {
    return text;
  }
  if (text[0] === text[1]) {
    return collapseRepeats(text.slice(1)); // the first letter is a duplicate: drop it
  }
  return text[0] + collapseRepeats(text.slice(1));
}

assert.equal(collapseRepeats('aabbbc'), 'abc');
assert.equal(collapseRepeats('abab'), 'abab');
assert.equal(collapseRepeats(''), '');
assert.equal(collapseRepeats('aaaa'), 'a');
assert.equal(collapseRepeats('abba'), 'aba'); // additional test: the two outer letters are not neighbours
assert.equal(collapseRepeats('aaabccdd'), 'abcd');
console.log('Solution 35: all tests passed');
```

**Approach:** The first two letters decide what this call does. If they are equal, the first letter is part of a run, so it is dropped and the answer is the collapsed rest, which still contains the second letter of the run. If they differ, the first letter is the last of its run, so it is kept and joined in front of the collapsed rest. A text with fewer than two letters cannot contain a repeat. The two cases are two different recursive steps, but each run makes only one recursive call.

**Dry run (call `collapseRepeats('aabc')`):**

| Step | Call | Length <= 1? | First two letters | What happens |
|---|---|---|---|---|
| 1 | `collapseRepeats('aabc')` | no | `a`, `a` equal | drops one `a`, calls `collapseRepeats('abc')` |
| 2 | `collapseRepeats('abc')` | no | `a`, `b` differ | waits for `collapseRepeats('bc')`; keeps `'a'` |
| 3 | `collapseRepeats('bc')` | no | `b`, `c` differ | waits for `collapseRepeats('c')`; keeps `'b'` |
| 4 | `collapseRepeats('c')` | yes | | returns `'c'` |
| 5 | back in `'bc'` | | | returns `'b' + 'c'` = `'bc'` |
| 6 | back in `'abc'` | | | returns `'a' + 'bc'` = `'abc'` |
| 7 | back in `'aabc'` | | | returns `'abc'` unchanged |

**Time complexity:** O(n) calls, where `n` is the number of characters, plus the copying done by `slice(1)` and the joins.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** the empty text and a single letter are returned unchanged; a text of one repeated letter becomes that one letter.

**Additional test:** `collapseRepeats('abba')` returns `'aba'`, because only neighbouring letters collapse (also asserted above).

### Solution 36: Every Other Letter

```js
const assert = require('node:assert/strict');

function everyOtherLetter(text) {
  if (text.length <= 1) {
    return text;
  }
  return text[0] + everyOtherLetter(text.slice(2));
}

assert.equal(everyOtherLetter('abcdef'), 'ace');
assert.equal(everyOtherLetter('abcde'), 'ace');
assert.equal(everyOtherLetter(''), '');
assert.equal(everyOtherLetter('a'), 'a');
assert.equal(everyOtherLetter('ab'), 'a');
assert.equal(everyOtherLetter('recursion'), 'rcrin'); // additional test: positions 0, 2, 4, 6, 8
console.log('Solution 36: all tests passed');
```

**Approach:** Each call keeps one letter and discards one, so the smaller problem is `text.slice(2)`, two letters shorter. Because the length drops by 2, it reaches 0 from an even length and 1 from an odd length. So the base case is `length <= 1`, which returns the text itself: the empty text, or a lone last letter that is still to be kept. This is the same lesson as Problem 12: a step of 2 needs a base case that covers both parities.

**Dry run (call `everyOtherLetter('abcde')`):**

| Step | Call | Length <= 1? | What happens |
|---|---|---|---|
| 1 | `everyOtherLetter('abcde')` | no | keeps `'a'`, waits for `everyOtherLetter('cde')` |
| 2 | `everyOtherLetter('cde')` | no | keeps `'c'`, waits for `everyOtherLetter('e')` |
| 3 | `everyOtherLetter('e')` | yes | returns `'e'` |
| 4 | back in `'cde'` | | returns `'c' + 'e'` = `'ce'` |
| 5 | back in `'abcde'` | | returns `'a' + 'ce'` = `'ace'` |

**Time complexity:** O(n) calls (about `n / 2`), where `n` is the number of characters, plus the copying done by `slice(2)`.

**Space complexity:** O(n) auxiliary space for the waiting calls (about `n / 2` of them).

**Edge cases:** the empty text and one letter return themselves; two letters return the first one.

**Additional test:** `everyOtherLetter('recursion')` returns `'rcrin'` (also asserted above).

### Solution 37: Common Prefix

```js
const assert = require('node:assert/strict');

function commonPrefixOf(first, second) {
  if (first === '' || second === '' || first[0] !== second[0]) {
    return '';
  }
  return first[0] + commonPrefixOf(first.slice(1), second.slice(1));
}

assert.equal(commonPrefixOf('flower', 'flow'), 'flow');
assert.equal(commonPrefixOf('dog', 'cat'), '');
assert.equal(commonPrefixOf('', 'abc'), '');
assert.equal(commonPrefixOf('same', 'same'), 'same');
assert.equal(commonPrefixOf('ab', 'abc'), 'ab');
assert.equal(commonPrefixOf('prefix', 'pretzel'), 'pre'); // additional test: a difference inside both texts
console.log('Solution 37: all tests passed');
```

**Approach:** If either text is empty, or the first letters differ, no letter can be shared, so the answer is `''`: that is the base case, with three ways to stop. Otherwise the first letter belongs to the answer, and the rest of the answer is the common prefix of both texts without their first letters. Both arguments shrink in every call, and the shorter of the two texts decides the longest possible answer.

**Dry run (call `commonPrefixOf('flax', 'flap')`):**

| Step | Call | First letters | What happens |
|---|---|---|---|
| 1 | `commonPrefixOf('flax', 'flap')` | `f`, `f` equal | waits for `commonPrefixOf('lax', 'lap')`; keeps `'f'` |
| 2 | `commonPrefixOf('lax', 'lap')` | `l`, `l` equal | waits for `commonPrefixOf('ax', 'ap')`; keeps `'l'` |
| 3 | `commonPrefixOf('ax', 'ap')` | `a`, `a` equal | waits for `commonPrefixOf('x', 'p')`; keeps `'a'` |
| 4 | `commonPrefixOf('x', 'p')` | `x`, `p` differ | returns `''` |
| 5 | back in `'ax'` and `'ap'` | | returns `'a' + ''` = `'a'` |
| 6 | back in `'lax'` and `'lap'` | | returns `'l' + 'a'` = `'la'` |
| 7 | back in `'flax'` and `'flap'` | | returns `'f' + 'la'` = `'fla'` |

**Time complexity:** O(p) calls, where `p` is the length of the common prefix (plus one call for the stop), plus the copying done by `slice(1)`.

**Space complexity:** O(p) auxiliary space for the waiting calls.

**Edge cases:** an empty text on either side returns `''`; identical texts return the whole text; a text that is a start of the other returns the shorter text.

**Additional test:** `commonPrefixOf('prefix', 'pretzel')` returns `'pre'` (also asserted above).

### Solution 38: Subsequence Check

```js
const assert = require('node:assert/strict');

function isSubsequenceOf(small, big) {
  if (small === '') {
    return true; // every letter of small was found
  }
  if (big === '') {
    return false; // big ran out before small was complete
  }
  if (small[0] === big[0]) {
    return isSubsequenceOf(small.slice(1), big.slice(1)); // found one letter: move both
  }
  return isSubsequenceOf(small, big.slice(1)); // not found yet: skip a letter of big
}

assert.equal(isSubsequenceOf('ace', 'abcde'), true);
assert.equal(isSubsequenceOf('aec', 'abcde'), false);
assert.equal(isSubsequenceOf('', 'abc'), true);
assert.equal(isSubsequenceOf('abc', ''), false);
assert.equal(isSubsequenceOf('abc', 'abc'), true);
assert.equal(isSubsequenceOf('abcd', 'abc'), false); // additional test: small is longer than big
console.log('Solution 38: all tests passed');
```

**Approach:** Two situations end the recursion. When `small` is empty, all its letters have been found, so the answer is `true`. When `big` is empty (and `small` is not), the letters ran out, so the answer is `false`. The order of these two tests matters: with both empty the answer is `true`. Otherwise, matching first letters move **both** texts forward, and a mismatch moves only `big`. Every call shortens `big`, so the base cases are reached.

**Dry run (call `isSubsequenceOf('ace', 'abcde')`):**

| Step | Call | First letters | What happens |
|---|---|---|---|
| 1 | `isSubsequenceOf('ace', 'abcde')` | `a`, `a` equal | calls `isSubsequenceOf('ce', 'bcde')` |
| 2 | `isSubsequenceOf('ce', 'bcde')` | `c`, `b` differ | calls `isSubsequenceOf('ce', 'cde')` |
| 3 | `isSubsequenceOf('ce', 'cde')` | `c`, `c` equal | calls `isSubsequenceOf('e', 'de')` |
| 4 | `isSubsequenceOf('e', 'de')` | `e`, `d` differ | calls `isSubsequenceOf('e', 'e')` |
| 5 | `isSubsequenceOf('e', 'e')` | `e`, `e` equal | calls `isSubsequenceOf('', '')` |
| 6 | `isSubsequenceOf('', '')` | (small is empty) | returns `true` |

Each of the five calls above step 6 returns the `true` it receives, unchanged.

**Time complexity:** O(m) calls, where `m` is the length of `big`, because every call shortens `big` by one letter; `slice` adds copying.

**Space complexity:** O(m) auxiliary space for the waiting calls.

**Edge cases:** an empty `small` is always `true`; a non-empty `small` with an empty `big` is `false`; identical texts are `true`.

**Additional test:** `isSubsequenceOf('abcd', 'abc')` returns `false` (also asserted above).

### Solution 39: Binary Text to Number

```js
const assert = require('node:assert/strict');

function binaryToNumber(bits) {
  if (bits === '') {
    return 0;
  }
  const withoutLast = bits.slice(0, -1);
  const lastDigit = Number(bits[bits.length - 1]);
  return 2 * binaryToNumber(withoutLast) + lastDigit;
}

assert.equal(binaryToNumber('1011'), 11);
assert.equal(binaryToNumber('0'), 0);
assert.equal(binaryToNumber(''), 0);
assert.equal(binaryToNumber('1'), 1);
assert.equal(binaryToNumber('10000'), 16);
for (let n = 0; n <= 64; n++) {
  assert.equal(binaryToNumber(n.toString(2)), n); // additional test: round trip with the built-in conversion
}
console.log('Solution 39: all tests passed');
```

**Approach:** Writing one more binary digit on the right doubles the value of what is already there and adds the new digit. So the value of a text is twice the value of the text without its last character, plus the last digit. The last character is a text, so `Number(...)` turns `'1'` into the number 1; without it, `+` would join text. The empty text is the base case, with value 0, the value that leaves `2 * value + digit` correct for the first digit.

**Dry run (call `binaryToNumber('1011')`):** answers are produced from the base case outwards, so read the last column from the bottom up.

| Call | Text without the last character | Last digit | Returns |
|---|---|---|---|
| `binaryToNumber('1011')` | `'101'` | 1 | `2 * 5 + 1` = 11 |
| `binaryToNumber('101')` | `'10'` | 1 | `2 * 2 + 1` = 5 |
| `binaryToNumber('10')` | `'1'` | 0 | `2 * 1 + 0` = 2 |
| `binaryToNumber('1')` | `''` | 1 | `2 * 0 + 1` = 1 |
| `binaryToNumber('')` | (base case) | | 0 |

**Time complexity:** O(k) calls, where `k` is the number of characters, plus the copying done by `slice`.

**Space complexity:** O(k) auxiliary space for the waiting calls.

**Edge cases:** the empty text and `'0'` both give 0; leading zeros do not change the value.

**Additional test:** `binaryToNumber(n.toString(2))` equals `n` for every `n` from 0 to 64 (asserted above; the built-in is used only to make test input).

### Solution 40: Spell the Digits

```js
const assert = require('node:assert/strict');

const DIGIT_WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];

function spellDigits(n) {
  if (n < 10) {
    return DIGIT_WORDS[n];
  }
  const wordsBefore = spellDigits(Math.floor(n / 10));
  return wordsBefore + ' ' + DIGIT_WORDS[n % 10];
}

assert.equal(spellDigits(305), 'three zero five');
assert.equal(spellDigits(0), 'zero');
assert.equal(spellDigits(7), 'seven');
assert.equal(spellDigits(1000), 'one zero zero zero');
assert.equal(spellDigits(123456789), 'one two three four five six seven eight nine'); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** Peeling digits with `% 10` produces them from right to left, but the words must read from left to right. So the word for the last digit is joined **after** the words for all the digits before it, which the recursive call supplies. This is the same "work after the call" idea as Problem 05. A number below 10 is one digit, so its word is looked up directly. The lookup array `DIGIT_WORDS` maps a digit to its word by position.

**Dry run (call `spellDigits(305)`):**

| Step | Call | `n < 10`? | What happens |
|---|---|---|---|
| 1 | `spellDigits(305)` | no | waits for `spellDigits(30)`; will add `'five'` |
| 2 | `spellDigits(30)` | no | waits for `spellDigits(3)`; will add `'zero'` |
| 3 | `spellDigits(3)` | yes | returns `'three'` |
| 4 | back in `n` = 30 | | returns `'three' + ' ' + 'zero'` = `'three zero'` |
| 5 | back in `n` = 305 | | returns `'three zero' + ' ' + 'five'` = `'three zero five'` |

**Time complexity:** O(d) calls, where `d` is the number of digits of `n`, plus the copying of the growing text.

**Space complexity:** O(d) auxiliary space for the waiting calls.

**Edge cases:** `0` returns `'zero'`; zeros inside the number are spelled as `'zero'`.

**Additional test:** `spellDigits(123456789)` returns the nine words in order (also asserted above).

### Solution 41: Sum of a Chain

```js
const assert = require('node:assert/strict');

function sumOfChain(node) {
  if (node === null) {
    return 0;
  }
  return node.value + sumOfChain(node.next);
}

const chain = { value: 3, next: { value: 5, next: { value: 2, next: null } } };
assert.equal(sumOfChain(chain), 10);
assert.equal(sumOfChain(null), 0);
assert.equal(sumOfChain({ value: 7, next: null }), 7);
assert.equal(sumOfChain({ value: -4, next: { value: 4, next: null } }), 0);

let longChain = null; // additional test: build a chain of 1000 links, 1 to 1000
for (let number = 1000; number >= 1; number--) {
  longChain = { value: number, next: longChain };
}
assert.equal(sumOfChain(longChain), 500500);
console.log('Solution 41: all tests passed');
```

**Approach:** A chain has the same shape as the problem it represents: a first link plus a shorter chain. So the smaller problem is `node.next`, and the combine step adds the first value to the sum of the rest. The base case is the empty chain, `null`, which has sum 0. Test for `null` **before** reading `node.value`, or reading a property of `null` throws a `TypeError`. No copying happens here, because following `node.next` does not build a new list.

**Dry run (call `sumOfChain` on the chain 3, 5, 2):**

| Step | Call (first link) | `node === null`? | What happens |
|---|---|---|---|
| 1 | link holding 3 | no | waits for the call on the link holding 5; will add 3 |
| 2 | link holding 5 | no | waits for the call on the link holding 2; will add 5 |
| 3 | link holding 2 | no | waits for the call on `null`; will add 2 |
| 4 | `null` | yes | returns 0 |
| 5 | back in the link holding 2 | | returns `2 + 0` = 2 |
| 6 | back in the link holding 5 | | returns `5 + 2` = 7 |
| 7 | back in the link holding 3 | | returns `3 + 7` = 10 |

**Time complexity:** O(n) calls, where `n` is the number of links, with no copying.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** `null` returns 0; a one-link chain returns its value; negative values cancel as usual.

**Additional test:** a chain built by a loop with the values 1 to 1000 sums to `500500` (asserted above).

### Solution 42: Merge Two Sorted Lists

```js
const assert = require('node:assert/strict');

function mergeSortedLists(first, second) {
  if (first.length === 0) {
    return second.slice();
  }
  if (second.length === 0) {
    return first.slice();
  }
  if (first[0] <= second[0]) {
    return [first[0]].concat(mergeSortedLists(first.slice(1), second));
  }
  return [second[0]].concat(mergeSortedLists(first, second.slice(1)));
}

assert.deepEqual(mergeSortedLists([1, 4, 9], [2, 3, 10]), [1, 2, 3, 4, 9, 10]);
assert.deepEqual(mergeSortedLists([], [5]), [5]);
assert.deepEqual(mergeSortedLists([5], []), [5]);
assert.deepEqual(mergeSortedLists([], []), []);
assert.deepEqual(mergeSortedLists([1, 2, 2], [2, 3]), [1, 2, 2, 2, 3]); // additional test: duplicates
const left = [1, 3];
const right = [2];
mergeSortedLists(left, right);
assert.deepEqual(left, [1, 3]); // the inputs are not changed
assert.deepEqual(right, [2]);
console.log('Solution 42: all tests passed');
```

**Approach:** The smallest item of the answer is the smaller of the two front items, because both lists are already sorted. Take it, and the rest of the answer is the merge of the two lists with that item removed. In each call only **one** list shrinks (the one that lost its front item), so there is one recursive call. The base cases are the empty lists: merging with nothing leaves the other list, copied with `slice()` so that the answer is always a new array. Using `<=` takes the item from `first` when the fronts are equal, so equal items keep their original order.

**Dry run (call `mergeSortedLists([1, 4], [2])`):**

| Step | Call | Fronts compared | What happens |
|---|---|---|---|
| 1 | `mergeSortedLists([1, 4], [2])` | `1 <= 2` | waits for `mergeSortedLists([4], [2])`; will put 1 in front |
| 2 | `mergeSortedLists([4], [2])` | `4 <= 2`? no | waits for `mergeSortedLists([4], [])`; will put 2 in front |
| 3 | `mergeSortedLists([4], [])` | `second` is empty | returns a copy of `[4]` |
| 4 | back in step 2 | | returns `[2].concat([4])` = `[2, 4]` |
| 5 | back in step 1 | | returns `[1].concat([2, 4])` = `[1, 2, 4]` |

**Time complexity:** O(n + m) calls, where `n` and `m` are the lengths of the two lists, because every call removes one item. Each `slice` and `concat` copies up to `n + m` items, so counting copies the total work is O((n + m)²) in a simple model.

**Space complexity:** O(n + m) auxiliary space for the waiting calls, plus the output array.

**Edge cases:** one or both lists empty; duplicate items; lists of different lengths.

**Additional test:** merging `[1, 2, 2]` and `[2, 3]` gives `[1, 2, 2, 2, 3]`, and neither input array is changed (both asserted above).

### Solution 43: Josephus Survivor

```js
const assert = require('node:assert/strict');

function survivorOf(people, step) {
  if (people === 1) {
    return 1;
  }
  const smaller = survivorOf(people - 1, step); // the survivor's number in the smaller circle
  return ((smaller + step - 1) % people) + 1; // shift it back into the bigger circle, wrapping around
}

// A direct simulation, used only to check the recursive version.
function survivorBySimulation(people, step) {
  const circle = [];
  for (let number = 1; number <= people; number++) {
    circle.push(number);
  }
  let index = 0;
  while (circle.length > 1) {
    index = (index + step - 1) % circle.length;
    circle.splice(index, 1);
  }
  return circle[0];
}

assert.equal(survivorOf(7, 3), 4);
assert.equal(survivorOf(1, 5), 1);
assert.equal(survivorOf(5, 2), 3);
assert.equal(survivorOf(41, 3), 31); // additional test: the classic circle of 41 people
for (let people = 1; people <= 30; people++) {
  for (let step = 1; step <= 12; step++) {
    assert.equal(survivorOf(people, step), survivorBySimulation(people, step));
  }
}
console.log('Solution 43: all tests passed');
```

**Approach:** With one person, that person survives. With `people` people, the first removal takes the `step`-th person, and counting restarts at the next person. That leaves a circle of `people - 1` people, and the survivor of that smaller circle (numbered from the restart point) is the same person as the survivor of the big circle. A number `s` in the smaller circle corresponds to the number `((s + step - 1) % people) + 1` in the bigger circle: move `step` places forward, wrapping around at `people`. The recursion asks only about the smaller circle, so there is one call per level and no simulation of the whole circle. The formula is checked against a real simulation in the code.

**Dry run (call `survivorOf(5, 2)`):** answers are produced from `survivorOf(1, 2)` outwards, so read the last column from the bottom up.

| Call | `people === 1`? | `smaller` (from the call below) | Returns |
|---|---|---|---|
| `survivorOf(5, 2)` | no | 1 | `((1 + 2 - 1) % 5) + 1` = 3 |
| `survivorOf(4, 2)` | no | 3 | `((3 + 2 - 1) % 4) + 1` = 1 |
| `survivorOf(3, 2)` | no | 1 | `((1 + 2 - 1) % 3) + 1` = 3 |
| `survivorOf(2, 2)` | no | 1 | `((1 + 2 - 1) % 2) + 1` = 1 |
| `survivorOf(1, 2)` | yes | (base case) | 1 |

**Time complexity:** O(n) calls, where `n` is `people`, one arithmetic step each. The simulation used in the test costs more, because every removal shifts the remaining items.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** one person returns 1; a step of 1 removes people in order, so the last person survives; a step larger than the circle simply wraps around, thanks to `%`.

**Additional test:** `survivorOf(41, 3)` returns `31`, the classic answer for 41 people and step 3, and the function agrees with the simulation for every circle up to 30 people and steps up to 12 (asserted above).

### Solution 44: Thousands Separators

```js
const assert = require('node:assert/strict');

function withThousandsCommas(n) {
  if (n < 1000) {
    return String(n);
  }
  const lastThree = String(n % 1000).padStart(3, '0'); // 5 becomes '005'
  return withThousandsCommas(Math.floor(n / 1000)) + ',' + lastThree;
}

assert.equal(withThousandsCommas(1234567), '1,234,567');
assert.equal(withThousandsCommas(1005), '1,005');
assert.equal(withThousandsCommas(999), '999');
assert.equal(withThousandsCommas(1000), '1,000');
assert.equal(withThousandsCommas(0), '0');
assert.equal(withThousandsCommas(1000000000000), '1,000,000,000,000'); // additional test: the largest allowed input
console.log('Solution 44: all tests passed');
```

**Approach:** Dropping the last three digits is the smaller problem, `Math.floor(n / 1000)`, and the dropped digits are `n % 1000`. The text for the bigger part comes first, then a comma, then the last three digits. Those must always have three characters when something stands in front of them, so `padStart(3, '0')` adds the missing zeros (a remainder of 5 becomes `'005'`). The first group, which is the base case (below 1000), has no padding. As in Problem 40, the right-hand part is joined after the recursive call.

**Dry run (call `withThousandsCommas(1234567)`):**

| Step | Call | `n < 1000`? | Last three | What happens |
|---|---|---|---|---|
| 1 | `withThousandsCommas(1234567)` | no | `'567'` | waits for `withThousandsCommas(1234)` |
| 2 | `withThousandsCommas(1234)` | no | `'234'` | waits for `withThousandsCommas(1)` |
| 3 | `withThousandsCommas(1)` | yes | (none) | returns `'1'` |
| 4 | back in `n` = 1234 | | | returns `'1' + ',' + '234'` = `'1,234'` |
| 5 | back in `n` = 1234567 | | | returns `'1,234' + ',' + '567'` = `'1,234,567'` |

**Time complexity:** O(d / 3) calls, where `d` is the number of digits of `n`, which is O(log n), plus the cost of joining short texts.

**Space complexity:** O(d) auxiliary space for the waiting calls and the texts.

**Edge cases:** `0` returns `'0'`; `1000` returns `'1,000'` (the last group is `'000'`); a number just below 1000 has no comma.

**Additional test:** `withThousandsCommas(1000000000000)` returns `'1,000,000,000,000'` (also asserted above).

### Solution 45: Run-Length Text

```js
const assert = require('node:assert/strict');

function compressRuns(text, runLength = 1) {
  if (text === '') {
    return '';
  }
  if (text[0] === text[1]) {
    return compressRuns(text.slice(1), runLength + 1); // the run goes on: carry the count down
  }
  return text[0] + runLength + compressRuns(text.slice(1)); // the run ends: write it, restart the count
}

assert.equal(compressRuns('aaabcc'), 'a3b1c2');
assert.equal(compressRuns(''), '');
assert.equal(compressRuns('z'), 'z1');
assert.equal(compressRuns('abc'), 'a1b1c1');
assert.equal(compressRuns('aaaa'), 'a4');
assert.equal(compressRuns('a'.repeat(12) + 'b'), 'a12b1'); // additional test: a run longer than nine
console.log('Solution 45: all tests passed');
```

**Approach:** The count of the current run travels **down** in the parameter `runLength`, and the finished piece of text is built on the way **up**. If the next letter equals the first, the run continues, so the call drops one letter and adds 1 to the count. Otherwise the run is complete: the letter and its count are written, and the rest of the text starts a new run with the default count 1. For the last letter `text[1]` is `undefined`, which differs from every letter, so the last run is written without a special case. The first call is made with the default `runLength = 1`.

**Dry run (call `compressRuns('aab')`):**

| Step | Call | First two letters | What happens |
|---|---|---|---|
| 1 | `compressRuns('aab', 1)` | `a`, `a` equal | calls `compressRuns('ab', 2)` |
| 2 | `compressRuns('ab', 2)` | `a`, `b` differ | writes `'a'` and 2; waits for `compressRuns('b')` |
| 3 | `compressRuns('b', 1)` | `b`, `undefined` differ | writes `'b'` and 1; waits for `compressRuns('')` |
| 4 | `compressRuns('', 1)` | (empty) | returns `''` |
| 5 | back in `'b'` | | returns `'b' + 1 + ''` = `'b1'` |
| 6 | back in `'ab'` | | returns `'a' + 2 + 'b1'` = `'a2b1'` |
| 7 | back in `'aab'` | | returns `'a2b1'` unchanged |

**Time complexity:** O(n) calls, where `n` is the number of characters, plus the copying done by `slice(1)` and the joins.

**Space complexity:** O(n) auxiliary space for the waiting calls.

**Edge cases:** the empty text returns `''`; a single letter returns the letter and `1`; a run longer than nine is written with all its digits (`'a12'`).

**Additional test:** twelve `a` letters followed by one `b` give `'a12b1'` (also asserted above).

### Solution 46: Modular Power

```js
const assert = require('node:assert/strict');

function modularPower(base, exponent, modulus) {
  if (exponent === 0) {
    return 1 % modulus; // the same as 1, except when modulus is 1 (everything is 0 there)
  }
  const half = modularPower(base, Math.floor(exponent / 2), modulus);
  const squared = (half * half) % modulus; // both factors are below modulus, so the product stays small
  if (exponent % 2 === 0) {
    return squared;
  }
  return (squared * (base % modulus)) % modulus;
}

// A loop that takes the remainder after every step, used only to check small cases.
function modularPowerLoop(base, exponent, modulus) {
  let result = 1 % modulus;
  for (let step = 0; step < exponent; step++) {
    result = (result * base) % modulus;
  }
  return result;
}

assert.equal(modularPower(2, 10, 1000), 24);
assert.equal(modularPower(3, 1000000, 7), 4);
assert.equal(modularPower(5, 0, 13), 1);
assert.equal(modularPower(7, 3, 1), 0); // everything is 0 modulo 1
assert.equal(modularPower(999999, 3000000, 999983), modularPowerLoop(999999, 3000000, 999983)); // additional test: large values
for (let base = 0; base < 15; base++) {
  for (let exponent = 0; exponent < 40; exponent++) {
    for (const modulus of [1, 2, 7, 10, 13, 1000]) {
      assert.equal(modularPower(base, exponent, modulus), modularPowerLoop(base, exponent, modulus));
    }
  }
}
console.log('Solution 46: all tests passed');
```

**Approach:** This is Problem 31 with a remainder after every multiplication. The fact `(a * b) % m = ((a % m) * (b % m)) % m` means the remainder can be taken at any moment without changing the final answer. `half` is already below `modulus`, so `half * half` is at most about `10^12`, which is exact in a JavaScript number, and the remainder brings it back below `modulus`. For an odd exponent, `base % modulus` is used so that the second factor is also small. The recursion halves the exponent, so a billion needs only about 30 calls.

**Dry run (call `modularPower(3, 5, 7)`):**

| Step | Call | `exponent === 0`? | What happens |
|---|---|---|---|
| 1 | `modularPower(3, 5, 7)` | no | waits for `modularPower(3, 2, 7)` |
| 2 | `modularPower(3, 2, 7)` | no | waits for `modularPower(3, 1, 7)` |
| 3 | `modularPower(3, 1, 7)` | no | waits for `modularPower(3, 0, 7)` |
| 4 | `modularPower(3, 0, 7)` | yes | returns `1 % 7` = 1 |
| 5 | back in `exponent` = 1 | | `squared` = `1 % 7` = 1; odd: returns `(1 * 3) % 7` = 3 |
| 6 | back in `exponent` = 2 | | `squared` = `(3 * 3) % 7` = 2; even: returns 2 |
| 7 | back in `exponent` = 5 | | `squared` = `(2 * 2) % 7` = 4; odd: returns `(4 * 3) % 7` = 5 |

The answer 5 matches `243 % 7`, since `3 ** 5` is 243.

**Time complexity:** O(log e) calls, where `e` is the exponent.

**Space complexity:** O(log e) auxiliary space for the waiting calls.

**Edge cases:** exponent 0 gives `1 % modulus`, which is 0 when the modulus is 1; base 0 with a positive exponent gives 0. The constraint `modulus <= 1000000` keeps every product below `10^12`, well inside the safe whole numbers.

**Additional test:** the result agrees with the one-step-at-a-time loop for many small cases and for `modularPower(999999, 3000000, 999983)` (asserted above).

### Solution 47: GCD of a List

```js
const assert = require('node:assert/strict');

function gcdOf(a, b) {
  if (b === 0) {
    return a;
  }
  return gcdOf(b, a % b);
}

function gcdOfList(numbers) {
  if (numbers.length === 1) {
    return numbers[0];
  }
  const gcdOfRest = gcdOfList(numbers.slice(1));
  return gcdOf(numbers[0], gcdOfRest);
}

assert.equal(gcdOfList([12, 18, 24]), 6);
assert.equal(gcdOfList([7]), 7);
assert.equal(gcdOfList([8, 12]), 4);
assert.equal(gcdOfList([17, 5]), 1);
assert.equal(gcdOfList([100, 75, 50, 25]), 25); // additional test: the smallest number is the GCD
console.log('Solution 47: all tests passed');
```

**Approach:** The GCD of a list is the GCD of its first item and the GCD of everything after it, and a one-item list is its own GCD, so the base case is length 1. The recursive call on the shorter list returns one number, and `gcdOf` combines that number with the first item. `gcdOf` is itself recursive (Problem 21), so this is two recursive functions where each has only one recursive call. Each function has its own base case, which is what keeps both finite.

**Dry run (call `gcdOfList([12, 18, 24])`):**

| Step | Call | Length is 1? | What happens |
|---|---|---|---|
| 1 | `gcdOfList([12, 18, 24])` | no | waits for `gcdOfList([18, 24])` |
| 2 | `gcdOfList([18, 24])` | no | waits for `gcdOfList([24])` |
| 3 | `gcdOfList([24])` | yes | returns 24 |
| 4 | back in `[18, 24]` | | returns `gcdOf(18, 24)` = 6 |
| 5 | back in `[12, 18, 24]` | | returns `gcdOf(12, 6)` = 6 |

**Time complexity:** O(n) calls of `gcdOfList`, where `n` is the length of the list, and each `gcdOf` call chain takes O(log m) calls, where `m` is the largest number. Total O(n log m), plus the copying done by `slice(1)`.

**Space complexity:** O(n) auxiliary space for the waiting calls of `gcdOfList` (the `gcdOf` calls finish before the next level continues).

**Edge cases:** one number returns itself; numbers with no common factor give 1.

**Additional test:** `gcdOfList([100, 75, 50, 25])` returns `25` (also asserted above).

### Solution 48: Chain to Reversed List

```js
const assert = require('node:assert/strict');

function chainToReversedList(node) {
  if (node === null) {
    return [];
  }
  const reversedRest = chainToReversedList(node.next);
  return reversedRest.concat([node.value]);
}

const chain = { value: 1, next: { value: 2, next: { value: 3, next: null } } };
assert.deepEqual(chainToReversedList(chain), [3, 2, 1]);
assert.deepEqual(chainToReversedList(null), []);
assert.deepEqual(chainToReversedList({ value: 'only', next: null }), ['only']);
assert.deepEqual(chainToReversedList(chain), [3, 2, 1]); // additional test: a second call gives the same list
assert.deepEqual(chain, { value: 1, next: { value: 2, next: { value: 3, next: null } } }); // the chain is unchanged
console.log('Solution 48: all tests passed');
```

**Approach:** A chain can only be followed from the front, but recursion can **go all the way to the end first** and write on the way back. The call for a link asks for the reversed list of the rest, and only then adds its own value at the end. So the last link's value is added first and the first link's value last. The empty chain is the base case with the empty list. Nothing in the chain is changed, because `concat` builds a new array.

**Dry run (call on the chain 1, 2, 3):**

| Step | Call (first link) | `node === null`? | What happens |
|---|---|---|---|
| 1 | link holding 1 | no | waits for the call on the link holding 2; keeps 1 |
| 2 | link holding 2 | no | waits for the call on the link holding 3; keeps 2 |
| 3 | link holding 3 | no | waits for the call on `null`; keeps 3 |
| 4 | `null` | yes | returns `[]` |
| 5 | back in the link holding 3 | | returns `[].concat([3])` = `[3]` |
| 6 | back in the link holding 2 | | returns `[3].concat([2])` = `[3, 2]` |
| 7 | back in the link holding 1 | | returns `[3, 2].concat([1])` = `[3, 2, 1]` |

**Time complexity:** O(n) calls, where `n` is the number of links, plus the copying done by `concat` (O(n²) items in a simple model).

**Space complexity:** O(n) auxiliary space for the waiting calls, plus the output array.

**Edge cases:** `null` gives `[]`; a one-link chain gives a one-item list.

**Additional test:** a second call returns the same list, and the chain is still `1, 2, 3` afterwards (asserted above).

### Solution 49: Remove from a Chain

```js
const assert = require('node:assert/strict');

function removeFromChain(node, target) {
  if (node === null) {
    return null;
  }
  const rest = removeFromChain(node.next, target);
  if (node.value === target) {
    return rest; // skip this link
  }
  return { value: node.value, next: rest }; // keep this link, in a new object
}

const chain = { value: 1, next: { value: 2, next: { value: 1, next: null } } };
assert.deepEqual(removeFromChain(chain, 1), { value: 2, next: null });
assert.equal(removeFromChain(null, 5), null);
assert.deepEqual(removeFromChain(chain, 9), chain); // nothing to remove: an equal chain
assert.equal(removeFromChain({ value: 4, next: null }, 4), null); // removing the only link leaves nothing
assert.deepEqual(chain, { value: 1, next: { value: 2, next: { value: 1, next: null } } }); // additional test: the original is not changed
console.log('Solution 49: all tests passed');
```

**Approach:** Each call first asks for the cleaned version of the rest of the chain. Then there are two cases. If this link's value is the target, the link is skipped, and the answer is the cleaned rest itself. Otherwise a **new** link object is made with the same value and the cleaned rest as its `next`. The original links are never changed, so the input chain still exists unchanged after the call. The empty chain stays `null`. Removing every link gives `null` too.

**Dry run (call `removeFromChain` on the chain 1, 2, 1 with target 1):**

| Step | Call (link value) | `node === null`? | What happens |
|---|---|---|---|
| 1 | first link, value 1 | no | waits for the call on the link with 2; 1 equals the target, so it will be skipped |
| 2 | middle link, value 2 | no | waits for the call on the last link; 2 differs, so it will be kept |
| 3 | last link, value 1 | no | waits for the call on `null`; 1 equals the target, so it will be skipped |
| 4 | `null` | yes | returns `null` |
| 5 | back in the last link | | skipped: returns `null` (the rest) |
| 6 | back in the middle link | | kept: returns `{ value: 2, next: null }` |
| 7 | back in the first link | | skipped: returns `{ value: 2, next: null }` |

**Time complexity:** O(n) calls, where `n` is the number of links, with no copying of lists (each kept link creates one small object).

**Space complexity:** O(n) auxiliary space for the waiting calls, plus the new chain (the output).

**Edge cases:** an empty chain returns `null`; a chain with no matching values returns an equal new chain; a chain where every value matches returns `null`.

**Additional test:** after the call, the original chain is still `1, 2, 1` (asserted above with `deepEqual`).

### Solution 50: Write the Trace

```js
const assert = require('node:assert/strict');

function traceFactorial(n, depth = 0) {
  const indent = '  '.repeat(depth);
  const opening = indent + 'factorial(' + n + ')';
  if (n === 0) {
    return { lines: [opening, indent + 'returns 1'], value: 1 };
  }
  const inner = traceFactorial(n - 1, depth + 1);
  const value = n * inner.value;
  const closing = indent + 'returns ' + value;
  return { lines: [opening].concat(inner.lines).concat([closing]), value: value };
}

assert.deepEqual(traceFactorial(0), { lines: ['factorial(0)', 'returns 1'], value: 1 });
assert.deepEqual(traceFactorial(1), {
  lines: ['factorial(1)', '  factorial(0)', '  returns 1', 'returns 1'],
  value: 1,
});
assert.deepEqual(traceFactorial(2).lines, [
  'factorial(2)',
  '  factorial(1)',
  '    factorial(0)',
  '    returns 1',
  '  returns 1',
  'returns 2',
]);
const trace = traceFactorial(5); // additional test: the shape for a larger input
assert.equal(trace.value, 120);
assert.equal(trace.lines.length, 12); // two lines for each of the six calls
assert.equal(trace.lines[0], 'factorial(5)');
assert.equal(trace.lines[11], 'returns 120');
console.log('Solution 50: all tests passed');
```

**Approach:** The call for `n` builds its trace from the trace of the call for `n - 1`. The opening line comes first. Then come all the lines of the inner call, which was asked to use `depth + 1`, so they are indented one level deeper. Last comes this call's `returns` line, lined up with its opening line. The `value` is needed for that last line, and it comes from the inner call's `value`, multiplied by `n`. So the function returns **two things at once** in an object, and the base case supplies both. Compare with Example 1 in the lesson, which printed the same shape of trace as the calls ran.

**Dry run (call `traceFactorial(2)`):**

| Step | Call | `n === 0`? | What happens |
|---|---|---|---|
| 1 | `traceFactorial(2, 0)` | no | opening line `'factorial(2)'`; waits for `traceFactorial(1, 1)` |
| 2 | `traceFactorial(1, 1)` | no | opening line `'  factorial(1)'`; waits for `traceFactorial(0, 2)` |
| 3 | `traceFactorial(0, 2)` | yes | returns lines `'    factorial(0)'`, `'    returns 1'` and value 1 |
| 4 | back in `n` = 1 | | `value` = `1 * 1` = 1; lines: its opening, the two inner lines, `'  returns 1'` |
| 5 | back in `n` = 2 | | `value` = `2 * 1` = 2; lines: its opening, the four inner lines, `'returns 2'` (6 lines in all) |

**Time complexity:** O(n) calls, where `n` is the argument, but each `concat` copies the lines built so far, so counting copied lines the work is O(n²), since the trace has `2 * (n + 1)` lines.

**Space complexity:** O(n) auxiliary space for the waiting calls, plus the O(n) output lines.

**Edge cases:** `0` gives two lines and the value 1; the `depth` parameter only affects the indentation.

**Additional test:** `traceFactorial(5)` has 12 lines, starts with `'factorial(5)'`, ends with `'returns 120'` and has the value 120 (asserted above).
