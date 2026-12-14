# Arithmetic Patterns and Basic Mathematical Problem-Solving: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 2**
> **Prerequisites:** [Pattern Printing](../05-pattern-printing/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Find any term of an arithmetic or geometric sequence from its position, without off-by-one errors.
- Add up sequences with loops and with formulas (Gauss's pairing, squares, cubes, geometric sums), and test a formula against a loop.
- Generate Fibonacci numbers with two variables, and use them in larger tasks.
- Use `**`, `Math.sqrt`, `Math.cbrt` and rounding functions, and test for perfect squares, cubes and triangular numbers safely.
- Convert between decimal, binary and hexadecimal by hand, and work with binary text.
- Use `%` for clocks, cycles, wrap-around and "reduce at every step" arithmetic, including negative numbers.
- Compare decimals with a tolerance, keep money in whole cents, and spot the safe integer limit.
- Replace a loop with a closed form, and state what each costs.

## The concept in brief

A sequence is a list of numbers made by a rule. **Arithmetic** sequences add a fixed step, **geometric** ones multiply by a fixed ratio, and term `k` is `k - 1` steps from the first term. A sum of terms (a series) often has a **closed form**: `1 + 2 + ... + n` is `n * (n + 1) / 2`, and any arithmetic sum is `count * (first + last) / 2`. A formula is only trusted after a loop confirms it. Number bases reuse the digit-peeling loop with 2 or 16 in place of 10. The remainder `%` wraps numbers around like a clock, and decimals are stored inexactly, so tolerances and whole cents keep results honest. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
first + (k - 1) * d                  arithmetic term k
first * r ** (k - 1)                 geometric term k
n * (n + 1) / 2                      1 + 2 + ... + n
count * (first + last) / 2           any arithmetic sum
first * (r ** count - 1) / (r - 1)   geometric sum (r is not 1)
next = previous + current; previous = current; current = next     Fibonacci step
digit = n % base;  text = DIGITS[digit] + text;  n = Math.floor(n / base)    to a base
value = value * base + digitValue                                            from a base
((x % m) + m) % m                    wrap into 0..m-1, even for negative x
Math.abs(a - b) < tolerance          compare decimals
Number.isSafeInteger(x)              is a whole number still exact?
```

`^` is XOR, not a power: use `**`. `-7 % 3` is `-1`. `Math.round(-2.5)` is `-2`. Whole numbers are exact only up to 9007199254740991.

**The practice template.** Every problem gives a function to fill in. Put `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example. Arrays and objects are compared with `assert.deepEqual`. Note that `assert.equal` treats `-0` and `0` as different, so make sure a zero result is a plain `0`.

## Worked examples

### Worked Example 1: Sum of the First n Even Numbers

**Restate the task.** Write `sumOfFirstEvens(n)`: the sum of the first `n` even numbers, `2 + 4 + ... + 2n`. For `n = 4` that is `2 + 4 + 6 + 8 = 20`.

**Inputs and output.** Input: `n`, a whole number, `0 <= n <= 100000`. Output: one whole number (0 when `n` is 0).

**Explore by hand.** Run the loop for small `n` and write the totals down: 2, 6, 12, 20, 30. Look at them next to `n`: `1 * 2`, `2 * 3`, `3 * 4`, `4 * 5`, `5 * 6`. So the total looks like `n * (n + 1)`. That is a guess, so we test it: pair first with last (`2 + 2n`) and count `n` terms, and Gauss's formula gives `n * (2 + 2n) / 2 = n * (n + 1)`. Both routes agree.

**Plan in pseudocode.**

```text
loop version:     total = 0; for k from 1 to n: total = total + 2 * k
formula version:  n * (n + 1)
test:             the two agree for every n from 0 to 100
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sumOfFirstEvens(n) {
  let total = 0;
  for (let k = 1; k <= n; k++) {
    total = total + 2 * k;
  }
  return total;
}

function sumOfFirstEvensFormula(n) {
  return n * (n + 1);
}

for (let n = 0; n <= 100; n++) {
  assert.equal(sumOfFirstEvensFormula(n), sumOfFirstEvens(n));
}
assert.equal(sumOfFirstEvens(4), 20);
console.log('sum of the first 4 even numbers is', sumOfFirstEvensFormula(4));
```

```output
sum of the first 4 even numbers is 20
```

**Trace of `sumOfFirstEvens(4)`.**

| Check | `k` | `k <= 4`? | `total` after | formula `k * (k + 1)` |
|---|---|---|---|---|
| 1 | 1 | true | 2 | 2 |
| 2 | 2 | true | 6 | 6 |
| 3 | 3 | true | 12 | 12 |
| 4 | 4 | true | 20 | 20 |
| 5 | 5 | false | 20 | |

**Why this shape?** The loop is the answer key, and the formula is the fast version. Testing 101 values of `n` against the loop is what turns the pattern guess into something you can rely on.

### Worked Example 2: Is It a Power of Two?

**Restate the task.** Write `isPowerOfTwoNumber(n)` that returns `true` when `n` is 1, 2, 4, 8, 16... and `false` otherwise.

**Inputs and output.** Input: `n`, a whole number, `0 <= n <= 1000000000`. Output: a boolean.

**Solve it by hand first.** A power of two is made only of factors of 2, so halving it again and again must reach exactly 1. For 64: 64, 32, 16, 8, 4, 2, 1. For 40: 40, 20, 10, 5. Now 5 is odd and not 1, so 40 is not a power of two. The remainder `n % 2 === 0` says "still even, so halve again". Zero must be rejected first, because `0 % 2` is 0 for ever and halving 0 never changes it.

**Plan in pseudocode.**

```text
if n < 1: return false
while n is even: n = n / 2
return n is 1
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function isPowerOfTwoNumber(n) {
  if (n < 1) {
    return false;
  }
  while (n % 2 === 0) {
    n = n / 2;
  }
  return n === 1;
}

assert.equal(isPowerOfTwoNumber(64), true);
assert.equal(isPowerOfTwoNumber(40), false);
assert.equal(isPowerOfTwoNumber(1), true);
assert.equal(isPowerOfTwoNumber(0), false);
console.log('isPowerOfTwoNumber(64) is', isPowerOfTwoNumber(64));
```

```output
isPowerOfTwoNumber(64) is true
```

**Trace of `isPowerOfTwoNumber(40)`.**

| Check | `n` | `n % 2 === 0`? | `n` after |
|---|---|---|---|
| 1 | 40 | true | 20 |
| 2 | 20 | true | 10 |
| 3 | 10 | true | 5 |
| 4 | 5 | false | 5 |

The loop stops with `n = 5`, and `5 === 1` is `false`. **Testing habit to copy.** The guard `n < 1` protects the loop from an infinite run, so always test `0`.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse earlier ones.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand** (a table of terms, or a trace table) before you touch the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line for each example. Test the smallest and the largest allowed input too.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution, compare it with yours, and follow its dry run.
4. **Explore before you write a formula.** In the "loop versus formula" problems (21, 22, 35, 36, 50), print the first ten answers of a loop and look for the pattern, then test your formula against the loop for many inputs.
5. **Broken code is shown in `text` blocks.** Problems 15 and 16 print a faulty version inside the description. Do not paste it into your file.
6. **Arrays and objects.** Problem 08 returns an object. Problems 20, 30, 32, 33, 34, 38 and 41 use arrays as inputs or outputs.
7. **Built-in converters.** `toString(2)` and `parseInt(text, 2)` exist. Solutions never use them to do the work, and the tests only use them as an answer key.
8. **Safe numbers.** Read each Constraints line: the limits keep every result a safe integer.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Nth Term of an Arithmetic Sequence | Beginner | the term formula and the fence-post rule |
| 2 | Nth Term of a Geometric Sequence | Beginner | `**` and the geometric term formula |
| 3 | Add 1 to n with a Loop | Beginner | an accumulator over a range |
| 4 | Add Any Range with Gauss | Beginner | `count * (first + last) / 2` |
| 5 | Sum of the First n Squares | Beginner | accumulating powers |
| 6 | Hypotenuse Length | Beginner | `Math.sqrt` |
| 7 | A 12-Hour Clock That Counts 1 to 12 | Beginner | `%` with a 1-based wrap |
| 8 | Four Ways to Round | Beginner | `floor`, `ceil`, `round`, `trunc` on negatives |
| 9 | How Many Bits | Beginner | counting halvings |
| 10 | Binary Text to Number | Beginner | `value * 2 + bit` |
| 11 | Decimal to Binary Text | Beginner | repeated division, digits in front |
| 12 | Fibonacci with Your Own Seeds | Beginner | two variables, the update order and 1-based positions |
| 13 | How Many Terms | Beginner | gaps plus one |
| 14 | Is It in the Sequence? | Beginner | `%` to test a step, sign of the difference |
| 15 | Fix the Series Sum | Beginner | operator precedence in a formula |
| 16 | Fix the Negative Remainder | Beginner | wrapping a negative index |
| 17 | Perfect Square Check | Beginner | round the root, then square it back |
| 18 | Perfect Cube Check | Beginner | `Math.cbrt` and negative cubes |
| 19 | Byte to Hex | Beginner | a lookup text and two hex digits |
| 20 | Powers of Two by Doubling | Beginner | geometric growth by repeated multiplication |
| 21 | Squares from Odd Numbers | Basic | pattern exploration, loop versus `n * n` |
| 22 | Sum of Cubes Without a Loop | Basic | a formula found from a table |
| 23 | Geometric Sum by Formula | Basic | the `r = 1` edge case |
| 24 | Triangular Number Check | Basic | growing a running total until it passes `n` |
| 25 | Staircase Coins | Basic | counting rows with a loop, then a formula |
| 26 | Square Root by Counting Up | Basic | a loop that avoids `Math.sqrt` |
| 27 | Parse Text in Any Base | Basic | base conversion with validation |
| 28 | Number to Any Base Text | Basic | one function for bases 2 to 16 |
| 29 | Last Digit of a Power | Basic | reduce with `%` at every step |
| 30 | Weekday After N Days | Basic | `%` with negative days |
| 31 | Nearly Equal Numbers | Intermediate | absolute versus relative tolerance |
| 32 | Prices in Cents | Intermediate | rounding each price to whole cents |
| 33 | Fibonacci Up to a Limit | Intermediate | generating a sequence into an array |
| 34 | Arithmetic, Geometric or Neither | Intermediate | testing a rule on every neighbour |
| 35 | Multiples of 3 or 5: Loop vs Formula | Intermediate | closed form with overlap removed |
| 36 | Stars in a Diamond | Intermediate | counting a pattern by formula |
| 37 | Perfect Number Check | Intermediate | summing proper divisors |
| 38 | Missing Number by Sum | Intermediate | expected sum minus actual sum |
| 39 | Largest Factorial Within a Limit | Intermediate | fast growth and the safe range |
| 40 | Binet's Formula Breaks | Intermediate | a closed form against floating-point error |
| 41 | Hex Colour to RGB | Medium | base 16 on pairs of digits |
| 42 | Sum of Two Squares | Medium | a loop plus the perfect-square test |
| 43 | Pythagorean Triples | Medium | nested loops and perfect squares |
| 44 | Exact Floor Square Root | Medium | `Math.sqrt` plus a correction |
| 45 | Power with a Remainder | Medium | repeated squaring, driven by binary digits |
| 46 | Add Two Binary Texts | Medium | column addition with a carry in base 2 |
| 47 | Longest Binary Gap | Medium | reading the binary digits of a number |
| 48 | Fibonacci Remainders Repeat | Medium | a cycle in modular arithmetic |
| 49 | Last Person Standing | Medium | modular recurrence |
| 50 | Bulb Switcher | Medium | brute force first, then a pattern |

## Problems

### Problem 01: Nth Term of an Arithmetic Sequence

- **Difficulty:** Beginner
- **Concepts:** arithmetic sequence, term formula, the fence-post rule
- **Problem description:** An arithmetic sequence starts at a first term and adds the same difference every step: 3, 7, 11, 15 and so on. Write `arithmeticTerm` so that it returns the term at a given position, counting the first term as position 1, without a loop. Think of a staircase: standing on step `k` means you have climbed only `k - 1` steps.
- **Input:** `first` (the first term), `difference` (the amount added each step, may be negative or zero), `position` (which term to return).
- **Output:** the term at that position.
- **Constraints:** `first` and `difference` are whole numbers between -1000 and 1000; `1 <= position <= 1000`.
- **Example:**

  ```text
  Input:  arithmeticTerm(3, 4, 1)
  Output: 3
  Input:  arithmeticTerm(3, 4, 10)
  Output: 39
  Input:  arithmeticTerm(20, -5, 4)
  Output: 5
  ```

- **Explanation:** The first term needs no steps, so position 1 gives 3. Position 10 is 9 steps of 4 from the start: `3 + 9 * 4 = 39`. The sequence 20, 15, 10, 5 reaches 5 at position 4.
- **Hints:**
  - **Hint 1:** How many times has the difference been added when you are standing on the first term?
  - **Hint 2:** At position `k` the difference has been added `k - 1` times.
  - **Hint 3:** Return `first + (position - 1) * difference`.
- **Starter code:**

  ```js
  function arithmeticTerm(first, difference, position) {
    // TODO: return the term at the given position (the first term is position 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Nth Term of a Geometric Sequence

- **Difficulty:** Beginner
- **Concepts:** geometric sequence, `**`, ratio
- **Problem description:** A geometric sequence multiplies by the same ratio every step: 3, 6, 12, 24 has ratio 2. Write `geometricTerm` so that it returns the term at a given position (the first term is position 1). Use the power operator `**` rather than a loop: the first term is multiplied by the ratio `position - 1` times.
- **Input:** `first` (the first term), `ratio` (the multiplier), `position` (which term to return).
- **Output:** the term at that position.
- **Constraints:** `first` and `ratio` are whole numbers between -10 and 10; `1 <= position <= 15`, so every term is a safe integer.
- **Example:**

  ```text
  Input:  geometricTerm(3, 2, 1)
  Output: 3
  Input:  geometricTerm(3, 2, 5)
  Output: 48
  Input:  geometricTerm(5, 10, 4)
  Output: 5000
  ```

- **Explanation:** Position 5 multiplies 3 by 2 four times: `3 * 2 ** 4 = 3 * 16 = 48`. Position 1 multiplies by the ratio zero times, because anything to the power 0 is 1. `5 * 10 ** 3` is 5000.
- **Hints:**
  - **Hint 1:** How many multiplications by the ratio separate position 1 from position `k`?
  - **Hint 2:** `ratio ** (position - 1)` is the combined multiplier.
  - **Hint 3:** Return `first * ratio ** (position - 1)`. The power runs before the multiplication.
- **Starter code:**

  ```js
  function geometricTerm(first, ratio, position) {
    // TODO: return the term at the given position using the power operator
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Add 1 to n with a Loop

- **Difficulty:** Beginner
- **Concepts:** accumulator, `for` loop, sum of a range
- **Problem description:** Write `sumUpTo` so that it adds up every whole number from 1 to `n` with a loop. This is the slow, trustworthy method: it is the answer key that the formula in the next problem will be tested against. A total box starts at 0 and each trip adds the current counter.
- **Input:** `n`, how far to count.
- **Output:** `1 + 2 + ... + n`; for `n = 0` there is nothing to add, so the answer is 0.
- **Constraints:** `0 <= n <= 100000`.
- **Example:**

  ```text
  Input:  sumUpTo(5)
  Output: 15
  Input:  sumUpTo(0)
  Output: 0
  ```

- **Explanation:** `1 + 2 + 3 + 4 + 5` is 15. With `n = 0` the loop condition `1 <= 0` is false at once, so the total keeps its starting value 0.
- **Hints:**
  - **Hint 1:** Where must the running total live so it remembers earlier trips?
  - **Hint 2:** The counter goes from 1 up to and including `n`.
  - **Hint 3:** `total = 0`; for `k` from 1 to `n`: `total = total + k`; return `total`.
- **Starter code:**

  ```js
  function sumUpTo(n) {
    // TODO: add the numbers 1, 2, ..., n with a loop and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Add Any Range with Gauss

- **Difficulty:** Beginner
- **Concepts:** Gauss's pairing, closed form, `count * (first + last) / 2`
- **Problem description:** Write `sumOfRange` so that it returns the sum of every whole number from `low` to `high`, both included, **without a loop**. Pair the first number with the last, the second with the one before the last, and so on: each pair adds to `low + high`, and there are `count` numbers in total, counted twice by the pairing, so halve the result.
- **Input:** `low` and `high`, whole numbers with `low <= high`.
- **Output:** the sum of all whole numbers from `low` to `high`.
- **Constraints:** `-100000 <= low <= high <= 100000`.
- **Example:**

  ```text
  Input:  sumOfRange(1, 10)
  Output: 55
  Input:  sumOfRange(5, 17)
  Output: 143
  Input:  sumOfRange(-3, 3)
  Output: 0
  ```

- **Explanation:** From 5 to 17 there are `17 - 5 + 1 = 13` numbers, and each end-pair adds to 22: `13 * 22 / 2 = 143`. From -3 to 3 the pairs add to 0, so the sum is 0.
- **Hints:**
  - **Hint 1:** From 5 to 17, is the count of numbers `17 - 5` or one more?
  - **Hint 2:** Fence posts: the count is `high - low + 1`.
  - **Hint 3:** Return `count * (low + high) / 2`. Multiply first, divide last.
- **Starter code:**

  ```js
  function sumOfRange(low, high) {
    // TODO: return the sum of low, low + 1, ..., high using a formula (no loop)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Sum of the First n Squares

- **Difficulty:** Beginner
- **Concepts:** accumulator, `**`, powers in a loop
- **Problem description:** Write `sumOfSquaresUpTo` so that it returns `1 * 1 + 2 * 2 + ... + n * n`. Square each counter value with `**`, add it to a running total, and return the total. Print the first few answers on paper (1, 5, 14, 30, 55) and notice how quickly they grow.
- **Input:** `n`, the last number to square.
- **Output:** the sum of the squares of 1 to `n`; 0 when `n` is 0.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sumOfSquaresUpTo(4)
  Output: 30
  Input:  sumOfSquaresUpTo(0)
  Output: 0
  ```

- **Explanation:** `1 + 4 + 9 + 16 = 30`. For `n = 0` the loop never runs and the total stays 0.
- **Hints:**
  - **Hint 1:** What do you add on each trip, `k` or something made from `k`?
  - **Hint 2:** `k ** 2` is `k` squared.
  - **Hint 3:** `total = 0`; for `k` from 1 to `n`: `total = total + k ** 2`; return `total`.
- **Starter code:**

  ```js
  function sumOfSquaresUpTo(n) {
    // TODO: add the squares 1, 4, 9, ..., n * n and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Hypotenuse Length

- **Difficulty:** Beginner
- **Concepts:** `Math.sqrt`, squaring, right triangles
- **Problem description:** In a right-angled triangle, the square of the longest side (the hypotenuse) equals the sum of the squares of the other two sides: `a * a + b * b = c * c`. Write `hypotenuseLength` so that it returns `c` for given `a` and `b`. This is a first use of a square root: it undoes squaring.
- **Input:** `a` and `b`, the lengths of the two shorter sides.
- **Output:** the length of the hypotenuse, as a number (it may have decimals).
- **Constraints:** `0 <= a, b <= 100000`.
- **Example:**

  ```text
  Input:  hypotenuseLength(3, 4)
  Output: 5
  Input:  hypotenuseLength(5, 12)
  Output: 13
  Input:  hypotenuseLength(0, 7)
  Output: 7
  ```

- **Explanation:** `3 * 3 + 4 * 4 = 25`, and the square root of 25 is 5. With `a = 0` the triangle is flat: `0 + 49 = 49` and the root is 7.
- **Hints:**
  - **Hint 1:** First find `c * c` from the two sides.
  - **Hint 2:** Which `Math` function turns 25 back into 5?
  - **Hint 3:** Return `Math.sqrt(a ** 2 + b ** 2)`.
- **Starter code:**

  ```js
  function hypotenuseLength(a, b) {
    // TODO: return the length of the longest side of the right triangle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: A 12-Hour Clock That Counts 1 to 12

- **Difficulty:** Beginner
- **Concepts:** `%`, wrap-around, a 1-based range
- **Problem description:** A clock face shows the hours 1 to 12, with no 0. Write `clockHourAfter` so that it returns the hour shown after waiting some hours: 10 o'clock plus 5 hours is 3 o'clock. The remainder operator wraps from 0 to 11, so move the hour down by one, wrap, and move it back up. This is the trick for any counting that starts at 1.
- **Input:** `startHour` (1 to 12) and `hoursLater` (hours to wait).
- **Output:** the hour shown on the clock, from 1 to 12.
- **Constraints:** `1 <= startHour <= 12`; `0 <= hoursLater <= 1000000`.
- **Example:**

  ```text
  Input:  clockHourAfter(10, 5)
  Output: 3
  Input:  clockHourAfter(12, 1)
  Output: 1
  Input:  clockHourAfter(12, 0)
  Output: 12
  ```

- **Explanation:** 10 and 5 more is 15, which wraps past 12 to 3. After 12 o'clock comes 1 o'clock. Waiting 0 hours leaves 12 where it is, which a plain `% 12` would turn into 0.
- **Hints:**
  - **Hint 1:** Try `(startHour + hoursLater) % 12` on `(12, 0)`. What goes wrong?
  - **Hint 2:** Shift the hour into the range 0 to 11 first by subtracting 1.
  - **Hint 3:** Return `((startHour - 1 + hoursLater) % 12) + 1`.
- **Starter code:**

  ```js
  function clockHourAfter(startHour, hoursLater) {
    // TODO: return the hour (1 to 12) shown after waiting hoursLater hours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Four Ways to Round

- **Difficulty:** Beginner
- **Concepts:** `Math.floor`, `Math.ceil`, `Math.round`, `Math.trunc`, negative numbers
- **Problem description:** Write `roundingResults` so that it returns an object with four properties, `floor`, `ceil`, `round` and `trunc`, holding what each `Math` function gives for the same number. The four disagree on negative numbers and on halves, so predict the results for `-2.5` on paper before you run your code: it is the best way to learn them.
- **Input:** `x`, a number with decimals or a whole number.
- **Output:** an object `{ floor, ceil, round, trunc }`.
- **Constraints:** the absolute value of `x` is at least 1 and at most 1000000. (Numbers between -1 and 0 produce a `-0`, which the solution explains.)
- **Example:**

  ```text
  Input:  roundingResults(2.5)
  Output: { floor: 2, ceil: 3, round: 3, trunc: 2 }
  Input:  roundingResults(-2.5)
  Output: { floor: -3, ceil: -2, round: -2, trunc: -2 }
  ```

- **Explanation:** For 2.5, `floor` goes down to 2, `ceil` goes up to 3, `round` sends a half upwards to 3, and `trunc` cuts the decimals (2). For -2.5, `floor` goes down to -3 and `ceil` up to -2; `round` sends a half toward positive infinity, to -2; `trunc` cuts the decimals toward zero, also -2.
- **Hints:**
  - **Hint 1:** Which of the four always moves toward smaller numbers, and which toward larger?
  - **Hint 2:** An object literal looks like `{ name: value, other: value }`.
  - **Hint 3:** Call each of the four functions on `x` and put the results in one object.
- **Starter code:**

  ```js
  function roundingResults(x) {
    // TODO: return an object with the floor, ceil, round and trunc of x
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: How Many Bits

- **Difficulty:** Beginner
- **Concepts:** repeated halving, binary digits, `do...while`
- **Problem description:** Every whole number can be written in binary with some number of digits (bits). Write `bitsNeeded` so that it returns how many binary digits `n` needs, without building the text. Halve `n` (dropping the remainder) until it reaches 0, counting the halvings: each halving drops one binary digit, just as dividing by 10 drops one decimal digit. Zero is written `0`, which is one digit.
- **Input:** `n`, a whole number.
- **Output:** the number of binary digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  bitsNeeded(37)
  Output: 6
  Input:  bitsNeeded(8)
  Output: 4
  Input:  bitsNeeded(0)
  Output: 1
  ```

- **Explanation:** 37 is `100101` in binary, with 6 digits. 8 is `1000`, with 4. Halving 37 gives 18, 9, 4, 2, 1, 0: six halvings.
- **Hints:**
  - **Hint 1:** What does `Math.floor(n / 2)` remove from the binary form of `n`?
  - **Hint 2:** For `n = 0` a `while` loop would run zero times. Which loop runs at least once?
  - **Hint 3:** `count = 0`; do: `count = count + 1`, `n = Math.floor(n / 2)`; while `n > 0`; return `count`.
- **Starter code:**

  ```js
  function bitsNeeded(n) {
    // TODO: count how many halvings it takes to reach 0 (at least one)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Binary Text to Number

- **Difficulty:** Beginner
- **Concepts:** `value * 2 + bit`, reading a string by index, binary to decimal
- **Problem description:** Write `binaryTextToNumber` so that it turns a text of `'0'` and `'1'` characters into the number it stands for: `'100101'` is 37. Go through the characters from the left. Each step doubles the value so far (every earlier digit moves up one place) and then adds the new digit. This is the calculator-display idea from digit manipulation, with 2 in place of 10.
- **Input:** `bits`, a text made only of the characters `'0'` and `'1'`.
- **Output:** the decimal value, as a number.
- **Constraints:** `1 <= bits.length <= 30`. Leading zeros are allowed.
- **Example:**

  ```text
  Input:  binaryTextToNumber('100101')
  Output: 37
  Input:  binaryTextToNumber('0011')
  Output: 3
  Input:  binaryTextToNumber('1')
  Output: 1
  ```

- **Explanation:** `'100101'`: the values after each character are 1, 2, 4, 9, 18, 37. Leading zeros keep the value at 0 until the first 1 arrives, so `'0011'` is 3.
- **Hints:**
  - **Hint 1:** What is the value before you have read any characters?
  - **Hint 2:** `Number('1')` turns a character into the number 1.
  - **Hint 3:** `value = 0`; for each character from the left: `value = value * 2 + Number(character)`.
- **Starter code:**

  ```js
  function binaryTextToNumber(bits) {
    // TODO: return the number that the binary text stands for
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Decimal to Binary Text

- **Difficulty:** Beginner
- **Concepts:** repeated division by 2, building text, number bases
- **Problem description:** Write `toBinaryText` so that it returns a whole number written in binary, as text: 37 becomes `'100101'`. This is the digit-peeling loop with 2 in place of 10. The remainder `n % 2` is the last binary digit and `Math.floor(n / 2)` drops it, but the digits arrive from the right, so each new digit must go in **front** of the text built so far. Zero must come out as `'0'`.
- **Input:** `n`, a whole number.
- **Output:** the binary digits of `n`, as text, with no leading zeros.
- **Constraints:** `0 <= n <= 1000000000`. Do not use `toString(2)`.
- **Example:**

  ```text
  Input:  toBinaryText(37)
  Output: '100101'
  Input:  toBinaryText(8)
  Output: '1000'
  Input:  toBinaryText(0)
  Output: '0'
  ```

- **Explanation:** 37 gives remainders 1, 0, 1, 0, 0, 1 as it is halved down to 0, and putting each in front gives `'100101'`. For 0 the loop would not run and leave an empty text, so the function answers `'0'` directly.
- **Hints:**
  - **Hint 1:** What is the last binary digit of 37, and what is left after dropping it?
  - **Hint 2:** `text = digit + text` puts the new digit in front (adding the digit **on the right** would reverse the answer).
  - **Hint 3:** If `n` is 0 return `'0'`. Otherwise, while `n > 0`: `digit = n % 2`, `text = digit + text`, `n = Math.floor(n / 2)`.
- **Starter code:**

  ```js
  function toBinaryText(n) {
    // TODO: return n written in binary, as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fibonacci with Your Own Seeds

- **Difficulty:** Beginner
- **Concepts:** two state variables, update order, 1-based positions
- **Problem description:** In the Fibonacci rule each term is the sum of the two before it, and the usual start is 0 and 1. Other starts give other families: starting with 2 and 1 gives the Lucas numbers 2, 1, 3, 4, 7, 11, 18. Write `seededTerm` so that it returns the term at a given position, when the sequence starts with two given **seeds**. Position 1 is `first` and position 2 is `second`. Keep two boxes and slide them forward, computing the new sum **before** overwriting anything.
- **Input:** `first` and `second` (the seeds) and `position` (which term to return).
- **Output:** the term at that position.
- **Constraints:** `0 <= first, second <= 100`; `1 <= position <= 60`.
- **Example:**

  ```text
  Input:  seededTerm(2, 1, 7)
  Output: 18
  Input:  seededTerm(0, 1, 10)
  Output: 34
  Input:  seededTerm(5, 8, 1)
  Output: 5
  ```

- **Explanation:** From the seeds 2 and 1 the terms are 2, 1, 3, 4, 7, 11, 18, so position 7 is 18. With seeds 0 and 1 these are the Fibonacci numbers, and position 10 is 34. Position 1 needs no steps at all.
- **Hints:**
  - **Hint 1:** Which two numbers does the very first move need?
  - **Hint 2:** Each move turns the pair `(a, b)` into `(b, a + b)`. How many moves reach position `p`?
  - **Hint 3:** `a = first`, `b = second`; repeat `position - 1` times: `next = a + b`, `a = b`, `b = next`; return `a`.
- **Starter code:**

  ```js
  function seededTerm(first, second, position) {
    // TODO: return the term at the given position of a Fibonacci-style sequence
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: How Many Terms

- **Difficulty:** Beginner
- **Concepts:** arithmetic sequence, gaps plus one, inverting the term formula
- **Problem description:** An arithmetic sequence starts at `first`, adds `difference` each step and ends exactly at `last`. Write `termCount` so that it returns how many terms the sequence has, without listing them. Think of fence posts: the distance from `first` to `last` holds some number of steps (the gaps), and the number of terms (the posts) is one more.
- **Input:** `first`, `last` and `difference`.
- **Output:** the number of terms from `first` to `last` inclusive.
- **Constraints:** `difference` is not 0; `last` is reached exactly, so `(last - first) / difference` is a whole number that is 0 or more. All values are whole numbers between -100000 and 100000.
- **Example:**

  ```text
  Input:  termCount(3, 39, 4)
  Output: 10
  Input:  termCount(10, 2, -2)
  Output: 5
  Input:  termCount(7, 7, 5)
  Output: 1
  ```

- **Explanation:** From 3 to 39 is a distance of 36, which is 9 steps of 4, so there are 10 terms. The sequence 10, 8, 6, 4, 2 has 5 terms. When `first` equals `last` there are no steps and one term.
- **Hints:**
  - **Hint 1:** How far is it from `first` to `last`, and how many steps of `difference` fit in that distance?
  - **Hint 2:** The steps are the gaps between terms. How do gaps relate to terms?
  - **Hint 3:** Return `(last - first) / difference + 1`.
- **Starter code:**

  ```js
  function termCount(first, last, difference) {
    // TODO: return how many terms the sequence has, counting both ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Is It in the Sequence?

- **Difficulty:** Beginner
- **Concepts:** `%` as a divisibility test, sign of the difference, a special case
- **Problem description:** An arithmetic sequence starts at `first` and goes on for ever, adding `difference` each step. Write `isInArithmeticSequence` so that it tells whether `target` appears in it. The target must be a whole number of steps away from `first`, and those steps must go in the direction of the difference: in 3, 7, 11, ... the number -1 is a whole number of steps away (-1 step) but lies **before** the start, so it does not count. A difference of 0 is a special case.
- **Input:** `first`, `difference` (may be negative or zero) and `target`.
- **Output:** `true` if `target` is one of the terms, otherwise `false`.
- **Constraints:** all values are whole numbers between -100000 and 100000.
- **Example:**

  ```text
  Input:  isInArithmeticSequence(3, 4, 39)
  Output: true
  Input:  isInArithmeticSequence(3, 4, -1)
  Output: false
  Input:  isInArithmeticSequence(20, -5, 5)
  Output: true
  Input:  isInArithmeticSequence(6, 0, 7)
  Output: false
  ```

- **Explanation:** 39 is `(39 - 3) / 4 = 9` steps from 3, so it is a term. -1 is `-1` steps away, and a negative number of steps is not allowed. 5 is 3 steps of -5 from 20. With difference 0 the sequence is 6, 6, 6, so only 6 is in it.
- **Hints:**
  - **Hint 1:** Compute the distance `target - first`. What must be true of it if the target is a term?
  - **Hint 2:** It must divide evenly by `difference`, and the number of steps (the quotient) must not be negative.
  - **Hint 3:** If `difference` is 0, compare `target` with `first`. Otherwise check that `gap % difference === 0` and `gap / difference >= 0`.
- **Starter code:**

  ```js
  function isInArithmeticSequence(first, difference, target) {
    // TODO: return true when target is one of first, first + difference, first + 2 * difference, ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Series Sum

- **Difficulty:** Beginner
- **Concepts:** operator precedence, the arithmetic series formula
- **Problem description:** A student wrote the function below to add up an arithmetic series from its first term, last term and number of terms. It should return `count * (first + last) / 2`, but it gives wrong answers, such as 33.5 for the series 5, 8, 11, 14, 17 (which adds to 55). Read the code in the box, work out in what order the operators run, and write a corrected `arithmeticSeriesSum`. Do not paste the broken version into your file.

  ```text
  function arithmeticSeriesSum(first, last, count) {
    return count * first + last / 2;
  }
  ```

- **Input:** `first`, `last` and `count` (how many terms there are).
- **Output:** the sum of the series.
- **Constraints:** the terms form an arithmetic sequence of `count >= 1` whole numbers; `first` and `last` are between -100000 and 100000.
- **Example:**

  ```text
  Input:  arithmeticSeriesSum(5, 17, 5)
  Output: 55
  Input:  arithmeticSeriesSum(2, 2, 1)
  Output: 2
  Input:  arithmeticSeriesSum(10, 4, 4)
  Output: 28
  ```

- **Explanation:** The broken code evaluates `count * first` (25) and `last / 2` (8.5) separately and adds them: 33.5. Multiplication and division run before addition, and nothing groups `first + last`. The series 10, 8, 6, 4 adds to 28: `4 * (10 + 4) / 2`.
- **Hints:**
  - **Hint 1:** Which part of the formula must be added **before** it is multiplied by the count?
  - **Hint 2:** Parentheses override the normal order of operators.
  - **Hint 3:** Return `count * (first + last) / 2`.
- **Starter code:**

  ```js
  function arithmeticSeriesSum(first, last, count) {
    // TODO: return the sum of an arithmetic series using the pairing formula
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Negative Remainder

- **Difficulty:** Beginner
- **Concepts:** `%` with negative numbers, wrapping into `0` to `length - 1`
- **Problem description:** A music player keeps its playlist in a circle. The song number is `index`, and pressing "previous" on song 0 should jump to the last song. A programmer wrote the function below, but it returns negative song numbers when `index` is negative, because in JavaScript the remainder keeps the **sign of the left number**. Write a corrected `wrapIndex` that always returns a number from 0 to `length - 1`. Do not paste the broken version into your file.

  ```text
  function wrapIndex(index, length) {
    return index % length;
  }
  ```

- **Input:** `index` (any whole number, positive or negative) and `length` (how many songs there are).
- **Output:** the matching song number, from 0 to `length - 1`.
- **Constraints:** `1 <= length <= 1000`; `-1000000 <= index <= 1000000`. A result of zero must be a plain `0`.
- **Example:**

  ```text
  Input:  wrapIndex(7, 5)
  Output: 2
  Input:  wrapIndex(-1, 5)
  Output: 4
  Input:  wrapIndex(-6, 5)
  Output: 4
  Input:  wrapIndex(-5, 5)
  Output: 0
  ```

- **Explanation:** 7 wraps once around five songs and lands on 2. Going back one from song 0 reaches the last song, 4. -6 is a full turn plus one step back: 4. The broken code returns -1 for `(-1, 5)` and -1 for `(-6, 5)`.
- **Hints:**
  - **Hint 1:** What does `-1 % 5` give?
  - **Hint 2:** Adding `length` to a negative remainder moves it into the correct range, but it also changes values that were already correct.
  - **Hint 3:** Wrap twice: `((index % length) + length) % length`. The second `%` brings the already-correct values back.
- **Starter code:**

  ```js
  function wrapIndex(index, length) {
    // TODO: return index wrapped into the range 0 to length - 1, for negative index too
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Perfect Square Check

- **Difficulty:** Beginner
- **Concepts:** `Math.sqrt`, `Math.round`, safe checking of a root
- **Problem description:** A perfect square is a whole number that is the square of a whole number: 49 is, because `7 * 7 = 49`. Write `isPerfectSquare`. Take the square root, round it to the nearest whole number, and check whether squaring that whole number gives `n` back. Squaring in whole numbers removes any doubt left by the floating-point square root.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is a perfect square, otherwise `false`.
- **Constraints:** `0 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  isPerfectSquare(49)
  Output: true
  Input:  isPerfectSquare(50)
  Output: false
  Input:  isPerfectSquare(0)
  Output: true
  ```

- **Explanation:** The root of 49 is 7, and `7 * 7` is 49. The root of 50 is about 7.07, which rounds to 7, and `7 * 7` is 49, not 50. Zero is `0 * 0`.
- **Hints:**
  - **Hint 1:** If `n` is a perfect square, what whole number does its root equal?
  - **Hint 2:** Round the root with `Math.round`, then compare the rounded root squared with `n`.
  - **Hint 3:** `root = Math.round(Math.sqrt(n))`; return `root * root === n`.
- **Starter code:**

  ```js
  function isPerfectSquare(n) {
    // TODO: return true when n is the square of a whole number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Perfect Cube Check

- **Difficulty:** Beginner
- **Concepts:** `Math.cbrt`, negative numbers, rounding the root
- **Problem description:** A perfect cube is a whole number that is the cube of a whole number: 27 is `3 * 3 * 3`. Unlike squares, cubes can be negative, because `-3 * -3 * -3` is `-27`. Write `isPerfectCube` using the cube root function `Math.cbrt`, which accepts negative numbers. As with squares, round the root and then cube it back in whole numbers to confirm.
- **Input:** `n`, a whole number (negative, zero or positive).
- **Output:** `true` if `n` is a perfect cube, otherwise `false`.
- **Constraints:** `-1000000000000 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  isPerfectCube(27)
  Output: true
  Input:  isPerfectCube(-8)
  Output: true
  Input:  isPerfectCube(28)
  Output: false
  ```

- **Explanation:** The cube root of 27 is 3 and `3 ** 3` is 27. The cube root of -8 is -2 and `(-2) ** 3` is -8. The cube root of 28 is about 3.04; rounded to 3 and cubed it gives 27, not 28.
- **Hints:**
  - **Hint 1:** Why would `Math.sqrt(-8)` not help here?
  - **Hint 2:** `Math.cbrt(-8)` is `-2`. Round it with `Math.round`.
  - **Hint 3:** `root = Math.round(Math.cbrt(n))`; return `root ** 3 === n`.
- **Starter code:**

  ```js
  function isPerfectCube(n) {
    // TODO: return true when n is the cube of a whole number (negative cubes count)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Byte to Hex

- **Difficulty:** Beginner
- **Concepts:** base 16, a lookup text, `Math.floor`, `%`
- **Problem description:** A byte is a whole number from 0 to 255. In hexadecimal (base 16) it always fits in exactly two digits, using 0 to 9 and then A to F for 10 to 15. Write `byteToHex` so that it returns those two characters as text, with a leading zero when needed: 255 is `'FF'` and 10 is `'0A'`. Split the value into sixteens with `Math.floor(value / 16)` and the remainder `value % 16`, and look each part up in the text `'0123456789ABCDEF'`.
- **Input:** `value`, a whole number from 0 to 255.
- **Output:** a text of exactly two uppercase hex characters.
- **Constraints:** `0 <= value <= 255`. Do not use `toString(16)`.
- **Example:**

  ```text
  Input:  byteToHex(255)
  Output: 'FF'
  Input:  byteToHex(10)
  Output: '0A'
  Input:  byteToHex(128)
  Output: '80'
  ```

- **Explanation:** `255 = 15 * 16 + 15`, and 15 is `'F'` twice. `10 = 0 * 16 + 10`, giving `'0'` and `'A'`. `128 = 8 * 16 + 0`, giving `'8'` and `'0'`.
- **Hints:**
  - **Hint 1:** How many whole sixteens are in the value, and how many are left over?
  - **Hint 2:** For a lookup text `DIGITS`, the character `DIGITS[11]` is `'B'`.
  - **Hint 3:** Return `DIGITS[Math.floor(value / 16)] + DIGITS[value % 16]`.
- **Starter code:**

  ```js
  function byteToHex(value) {
    // TODO: return the two-character hexadecimal text for a number from 0 to 255
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Powers of Two by Doubling

- **Difficulty:** Beginner
- **Concepts:** geometric growth, repeated multiplication, building an array
- **Problem description:** Write `powersOfTwoUpTo` so that it returns an array of every power of two that is at most `limit`: 1, 2, 4, 8, and so on. Do not use `**`. Start with 1 and keep doubling, adding each value to the array while it does not exceed the limit. This is a geometric sequence built by its step rule, and it shows how few doublings reach big numbers.
- **Input:** `limit`, the largest value allowed.
- **Output:** an array of the powers of two from 1 up to the largest one that is at most `limit`, in increasing order. When `limit` is 0 the array is empty.
- **Constraints:** `0 <= limit <= 1000000000000`.
- **Example:**

  ```text
  Input:  powersOfTwoUpTo(20)
  Output: [1, 2, 4, 8, 16]
  Input:  powersOfTwoUpTo(1)
  Output: [1]
  Input:  powersOfTwoUpTo(0)
  Output: []
  ```

- **Explanation:** 16 is at most 20, but the next power, 32, is not, so the loop stops after 16. For limit 1, the first power (1) fits and 2 does not. For limit 0 even 1 is too big, so the array stays empty.
- **Hints:**
  - **Hint 1:** What single value starts the sequence, and what multiplier produces the next one?
  - **Hint 2:** The loop should run while the current power is at most the limit.
  - **Hint 3:** `power = 1`; while `power <= limit`: push `power`, then `power = power * 2`.
- **Starter code:**

  ```js
  function powersOfTwoUpTo(limit) {
    // TODO: return an array of 1, 2, 4, 8, ... up to the limit, using repeated doubling
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Squares from Odd Numbers

- **Difficulty:** Basic
- **Concepts:** pattern exploration, sum of odd numbers, loop versus `n * n`
- **Problem description:** Add the first few odd numbers and watch what happens: `1 = 1`, `1 + 3 = 4`, `1 + 3 + 5 = 9`, `1 + 3 + 5 + 7 = 16`. The totals are the square numbers: a square grid grows from `(n - 1)` by `(n - 1)` to `n` by `n` by adding an L-shaped border of `2n - 1` dots. Write `squareByAdding` so that it returns `n` squared using **only addition**: start the total at 0, and add the odd numbers 1, 3, 5, ... one after another, `n` of them.
- **Input:** `n`, how many odd numbers to add.
- **Output:** the sum of the first `n` odd numbers, which equals `n * n`.
- **Constraints:** `0 <= n <= 10000`. Do not use `*` or `**` inside the function.
- **Example:**

  ```text
  Input:  squareByAdding(4)
  Output: 16
  Input:  squareByAdding(9)
  Output: 81
  Input:  squareByAdding(0)
  Output: 0
  ```

- **Explanation:** For 4 the odd numbers are 1, 3, 5, 7, and their sum is 16. For 0 there is nothing to add, and `0 * 0` is 0 as well.
- **Hints:**
  - **Hint 1:** How do you get from one odd number to the next?
  - **Hint 2:** Keep two boxes: the current odd number (start 1) and the running total (start 0).
  - **Hint 3:** Repeat `n` times: add `odd` to `total`, then add 2 to `odd`. Return `total`.
- **Starter code:**

  ```js
  function squareByAdding(n) {
    // TODO: add the first n odd numbers (1, 3, 5, ...) and return the total, without multiplying
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Sum of Cubes Without a Loop

- **Difficulty:** Basic
- **Concepts:** finding a formula from a table, triangular numbers, closed form
- **Problem description:** The sums of cubes `1³ + 2³ + ... + n³` for `n = 1` to `5` are 1, 9, 36, 100, 225. Put the triangular numbers beside them: 1, 3, 6, 10, 15. Is there a link? Find it, and write `sumOfCubesFormula` so that it returns the sum of the first `n` cubes **without a loop**. A loop would be the answer key to test your formula against, so write one in your test file and compare the two for every `n` from 0 to 100.
- **Input:** `n`, how many cubes to add.
- **Output:** `1 ** 3 + 2 ** 3 + ... + n ** 3`, or 0 when `n` is 0.
- **Constraints:** `0 <= n <= 10000` (the result stays below 2.6 * 10^15, a safe integer).
- **Example:**

  ```text
  Input:  sumOfCubesFormula(3)
  Output: 36
  Input:  sumOfCubesFormula(5)
  Output: 225
  Input:  sumOfCubesFormula(0)
  Output: 0
  ```

- **Explanation:** `1 + 8 + 27 = 36`, and 36 is `6 * 6`, where 6 is the third triangular number. `225 = 15 * 15`, and 15 is the fifth triangular number.
- **Hints:**
  - **Hint 1:** Compare 1, 9, 36, 100, 225 with the squares of 1, 3, 6, 10, 15.
  - **Hint 2:** The triangular number for `n` is `n * (n + 1) / 2`.
  - **Hint 3:** Return the triangular number squared: `(n * (n + 1) / 2) ** 2`.
- **Starter code:**

  ```js
  function sumOfCubesFormula(n) {
    // TODO: return the sum of the first n cubes using a formula (no loop)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Geometric Sum by Formula

- **Difficulty:** Basic
- **Concepts:** geometric series, closed form, the `ratio = 1` special case
- **Problem description:** The sum of a geometric series with first term `first`, ratio `ratio` and `count` terms is `first * (ratio ** count - 1) / (ratio - 1)`. For `1 + 2 + 4 + ... + 128` this gives `255`, one less than the next power of two. Write `geometricSum` using the formula. It divides by `ratio - 1`, so a ratio of 1 needs its own rule: every term is the same, and the sum is `first * count`.
- **Input:** `first`, `ratio` and `count` (the number of terms).
- **Output:** the sum of the first `count` terms.
- **Constraints:** `1 <= count <= 20`; `ratio` and `first` are whole numbers between -10 and 10; the absolute value of the answer is below 10^15. A sum of zero must come out as a plain `0`, not `-0`.
- **Example:**

  ```text
  Input:  geometricSum(1, 2, 8)
  Output: 255
  Input:  geometricSum(2, 3, 5)
  Output: 242
  Input:  geometricSum(5, 1, 4)
  Output: 20
  Input:  geometricSum(1, -2, 4)
  Output: -5
  Input:  geometricSum(1, -1, 4)
  Output: 0
  ```

- **Explanation:** `2 + 6 + 18 + 54 + 162 = 242`, and the formula gives `2 * (243 - 1) / 2 = 242`. With ratio 1 there are four 5s: 20. With ratio -2 the terms are 1, -2, 4, -8, adding to -5. With ratio -1 the terms 1, -1, 1, -1 cancel to 0.
- **Hints:**
  - **Hint 1:** What would the formula do if `ratio - 1` were 0?
  - **Hint 2:** Handle `ratio === 1` first, in its own `if`.
  - **Hint 3:** Otherwise compute `first * (ratio ** count - 1) / (ratio - 1)`, multiplying before dividing. When the formula gives `-0` (zero divided by a negative number), return a plain `0`: `-0 === 0` is `true`, so `sum === 0 ? 0 : sum` repairs it.
- **Starter code:**

  ```js
  function geometricSum(first, ratio, count) {
    // TODO: return the sum of the first count terms of the geometric sequence, using a formula
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Triangular Number Check

- **Difficulty:** Basic
- **Concepts:** triangular numbers, a growing total, stopping when the total passes `n`
- **Problem description:** The triangular numbers are the running totals of 1, 1 + 2, 1 + 2 + 3, and so on: 1, 3, 6, 10, 15, 21. Write `isTriangularNumber` so that it tells whether `n` is one of them. Keep adding 1, then 2, then 3, ..., to a total, and stop as soon as the total is at least `n`. If the total landed exactly on `n`, it is triangular. If it jumped over `n`, it is not.
- **Input:** `n`, a positive whole number.
- **Output:** `true` if `n` is a triangular number, otherwise `false`.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isTriangularNumber(10)
  Output: true
  Input:  isTriangularNumber(11)
  Output: false
  Input:  isTriangularNumber(1)
  Output: true
  ```

- **Explanation:** The running totals go 1, 3, 6, 10, so 10 is hit exactly. For 11 the totals go 1, 3, 6, 10, 15 and jump from 10 over 11 to 15.
- **Hints:**
  - **Hint 1:** What are the first five running totals?
  - **Hint 2:** Use a `while (total < n)` loop that adds a growing step, so the loop ends once the total is `n` or more.
  - **Hint 3:** `total = 0`, `step = 0`; while `total < n`: `step = step + 1`, `total = total + step`. Return `total === n`.
- **Starter code:**

  ```js
  function isTriangularNumber(n) {
    // TODO: return true when n equals 1 + 2 + ... + k for some k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Staircase Coins

- **Difficulty:** Basic
- **Concepts:** triangular numbers, counting rows with a loop, closed form with `Math.sqrt`
- **Problem description:** You build a staircase from coins: row 1 has 1 coin, row 2 has 2 coins, row 3 has 3, and so on. You have `coins` coins. Write `completeRows` so that it returns how many **complete** rows you can build. A row with too few coins does not count. Use a loop first: subtract the next row's size from the coins left while you can afford it.
- **Input:** `coins`, the number of coins.
- **Output:** the number of complete rows.
- **Constraints:** `0 <= coins <= 1000000000`.
- **Example:**

  ```text
  Input:  completeRows(5)
  Output: 2
  Input:  completeRows(8)
  Output: 3
  Input:  completeRows(0)
  Output: 0
  ```

- **Explanation:** With 5 coins, row 1 uses 1 and row 2 uses 2, leaving 2 coins, which cannot pay for row 3. With 8 coins, rows 1 to 3 use 6, leaving 2 coins, not enough for row 4.
- **Hints:**
  - **Hint 1:** How many coins does it cost to add row number `rows + 1`?
  - **Hint 2:** Keep `remaining` and `rows`. The loop continues while `remaining` can pay for the next row.
  - **Hint 3:** While `remaining >= rows + 1`: `rows = rows + 1`, `remaining = remaining - rows`. Return `rows`.
- **Starter code:**

  ```js
  function completeRows(coins) {
    // TODO: return how many complete rows 1, 2, 3, ... the coins can build
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Square Root by Counting Up

- **Difficulty:** Basic
- **Concepts:** integer square root, a search loop, avoiding `Math.sqrt`
- **Problem description:** The **integer square root** of `n` is the largest whole number `r` with `r * r <= n`: for 17 it is 4, because `4 * 4 = 16` fits and `5 * 5 = 25` does not. Write `integerSquareRoot` **without** `Math.sqrt`. Start with `r = 0` and keep increasing `r` while the **next** square, `(r + 1) * (r + 1)`, still fits under `n`. This slow, certain method is also the answer key for the faster version in Problem 44.
- **Input:** `n`, a whole number.
- **Output:** the largest whole number `r` with `r * r <= n`.
- **Constraints:** `0 <= n <= 10000000000` (the loop runs at most 100000 times).
- **Example:**

  ```text
  Input:  integerSquareRoot(17)
  Output: 4
  Input:  integerSquareRoot(16)
  Output: 4
  Input:  integerSquareRoot(0)
  Output: 0
  ```

- **Explanation:** For 17 the candidates 1, 2, 3 and 4 all fit (squares 1, 4, 9, 16), and 5 does not (25), so the answer is 4. For 16, the root 4 fits exactly. For 0 even 1 * 1 is too big, so the answer stays 0.
- **Hints:**
  - **Hint 1:** What do you test each time: `r * r <= n`, or the square of the next candidate?
  - **Hint 2:** If you test `r * r`, you will end one step too far. Test `(r + 1) * (r + 1)` instead, and increase `r` only when it fits.
  - **Hint 3:** `r = 0`; while `(r + 1) * (r + 1) <= n`: `r = r + 1`. Return `r`.
- **Starter code:**

  ```js
  function integerSquareRoot(n) {
    // TODO: return the largest whole number r with r * r <= n, without Math.sqrt
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Parse Text in Any Base

- **Difficulty:** Basic
- **Concepts:** number bases up to 16, a lookup text, validation, `value * base + digit`
- **Problem description:** Write `parseInBase` so that it turns text such as `'FF'` (base 16) or `'1011'` (base 2) into a number. The digits are `0` to `9` and then `A` to `F` (lower case is accepted too). Go through the characters from the left: `value = value * base + digitValue`. Find a character's value by looking for it in the text `'0123456789ABCDEF'`. If any character is not a valid digit in that base (`'2'` in base 2, or `'Z'` anywhere), or if the text is empty, return `-1`.
- **Input:** `text` and `base`.
- **Output:** the value of the text in that base, or `-1` when the text is empty or contains a character that is not a digit of the base.
- **Constraints:** `2 <= base <= 16`; `text.length <= 12`.
- **Example:**

  ```text
  Input:  parseInBase('100101', 2)
  Output: 37
  Input:  parseInBase('ff', 16)
  Output: 255
  Input:  parseInBase('12', 2)
  Output: -1
  Input:  parseInBase('', 10)
  Output: -1
  ```

- **Explanation:** In base 2 the digits are 0 and 1, and `'100101'` is 37. `'ff'` is `15 * 16 + 15 = 255`. The character `'2'` is not a base-2 digit, so the text is invalid. An empty text has no digits at all.
- **Hints:**
  - **Hint 1:** What is the value of a character such as `'B'`? Where does it sit in the lookup text?
  - **Hint 2:** `DIGITS.indexOf(character)` gives the position, or `-1` when it is not there. A valid digit must also be less than `base`.
  - **Hint 3:** Return `-1` for empty text. For each character: `digit = DIGITS.indexOf(character.toUpperCase())`; if `digit === -1 || digit >= base` return `-1`; else `value = value * base + digit`.
- **Starter code:**

  ```js
  function parseInBase(text, base) {
    // TODO: return the value of text in the given base, or -1 if it is empty or has an invalid digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Number to Any Base Text

- **Difficulty:** Basic
- **Concepts:** repeated division by any base, a lookup text, digits in front
- **Problem description:** Write `toBaseText` so that it returns a whole number written in a base from 2 to 16, as upper-case text: 255 in base 16 is `'FF'`, 10 in base 2 is `'1010'`. It is the loop of Problem 11 with `base` in place of 2 and a lookup text for digits above 9. Zero must give `'0'`.
- **Input:** `n` (the number) and `base` (2 to 16).
- **Output:** the digits of `n` in that base, as text, with no leading zeros.
- **Constraints:** `0 <= n <= 1000000000000`; `2 <= base <= 16`. Do not use `toString(base)`.
- **Example:**

  ```text
  Input:  toBaseText(255, 16)
  Output: 'FF'
  Input:  toBaseText(10, 2)
  Output: '1010'
  Input:  toBaseText(64, 8)
  Output: '100'
  Input:  toBaseText(0, 7)
  Output: '0'
  ```

- **Explanation:** `255 = 15 * 16 + 15`, and 15 is `'F'` twice. `64 = 1 * 64 + 0 * 8 + 0`, which is `'100'` in base 8. Zero is a one-digit number in every base.
- **Hints:**
  - **Hint 1:** What does `n % base` give, and what does `Math.floor(n / base)` leave?
  - **Hint 2:** A remainder of 11 must become the character `'B'`. Use a lookup text.
  - **Hint 3:** If `n` is 0 return `'0'`. Otherwise, while `n > 0`: `text = DIGITS[n % base] + text`, then `n = Math.floor(n / base)`.
- **Starter code:**

  ```js
  function toBaseText(n, base) {
    // TODO: return n written in the given base (2 to 16), as upper-case text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Last Digit of a Power

- **Difficulty:** Basic
- **Concepts:** modular arithmetic, reducing at every step, `% 10`
- **Problem description:** What is the last digit of `7` multiplied by itself 200 times? The number itself has about 170 digits, far beyond what JavaScript stores exactly, but the last digit only depends on the **last digit** of each product. Write `lastDigitOfPower` so that it returns the last digit of `base ** exponent` by multiplying one factor at a time and keeping only the remainder after dividing by 10: `(a * b) % 10` equals `((a % 10) * (b % 10)) % 10`.
- **Input:** `base` and `exponent`.
- **Output:** the last (ones) digit of `base` multiplied by itself `exponent` times. Anything to the power 0 is 1.
- **Constraints:** `0 <= base <= 1000000`; `0 <= exponent <= 1000000`.
- **Example:**

  ```text
  Input:  lastDigitOfPower(2, 10)
  Output: 4
  Input:  lastDigitOfPower(7, 200)
  Output: 1
  Input:  lastDigitOfPower(5, 0)
  Output: 1
  ```

- **Explanation:** `2 ** 10` is 1024, ending in 4. The last digits of the powers of 7 cycle 7, 9, 3, 1, so 200 steps (a multiple of 4) end on 1. Any base to the power 0 is 1.
- **Hints:**
  - **Hint 1:** Does the last digit of a product depend on more than the last digits of the factors?
  - **Hint 2:** Start with `digit = 1` and, `exponent` times, replace it by `(digit * (base % 10)) % 10`.
  - **Hint 3:** `digit` never exceeds 9, so no number in the loop ever gets large.
- **Starter code:**

  ```js
  function lastDigitOfPower(base, exponent) {
    // TODO: return the last digit of base ** exponent without computing the big number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Weekday After N Days

- **Difficulty:** Basic
- **Concepts:** `%` as a cycle of 7, negative days, an array of names
- **Problem description:** The week repeats every 7 days. Write `weekdayAfter` so that it returns the name of the weekday that comes `days` days after `startDay`, or before it when `days` is negative. The names are in this array, in order: `['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']`. Find the start day's position with `indexOf`, add `days`, wrap the position into 0 to 6 with a remainder that also works for negative numbers, and read the name at that position.
- **Input:** `startDay` (one of the seven names) and `days` (whole number, may be negative).
- **Output:** the weekday name `days` days from `startDay`.
- **Constraints:** `-1000000 <= days <= 1000000`.
- **Example:**

  ```text
  Input:  weekdayAfter('Fri', 10)
  Output: 'Mon'
  Input:  weekdayAfter('Mon', -1)
  Output: 'Sun'
  Input:  weekdayAfter('Sat', 14)
  Output: 'Sat'
  ```

- **Explanation:** Friday is position 5, and `5 + 10 = 15`, which wraps to position 1, Monday. One day before Monday is position 0, Sunday. Two weeks later is the same day.
- **Hints:**
  - **Hint 1:** Which position do 'Sun' and 'Sat' have in the array?
  - **Hint 2:** `-8 % 7` is `-1`. What must you do to a negative remainder?
  - **Hint 3:** `position = ((start + days) % 7 + 7) % 7`, then return `DAY_NAMES[position]`.
- **Starter code:**

  ```js
  function weekdayAfter(startDay, days) {
    const DAY_NAMES = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    // TODO: return the name of the weekday that is `days` days after startDay
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Nearly Equal Numbers

- **Difficulty:** Intermediate
- **Concepts:** floating-point error, absolute and relative tolerance, `Math.abs`, `Math.max`
- **Problem description:** `0.1 + 0.2 === 0.3` is `false`, because decimals are stored with tiny errors. Write `isNearlyEqual` so that it returns `true` when two numbers are equal apart from such errors. A fixed tolerance such as 0.000000001 is not enough: next to the number 1000000000000000 the smallest possible gap between two stored numbers is already 0.125, far above the tolerance, while near 0 even a gap of 0.001 matters. So scale the tolerance: two numbers are nearly equal when `Math.abs(a - b)` is at most `1e-9` times the larger of 1, `Math.abs(a)` and `Math.abs(b)`.
- **Input:** `a` and `b`, ordinary (finite) numbers.
- **Output:** `true` when the numbers are nearly equal, otherwise `false`.
- **Constraints:** `-1e15 <= a, b <= 1e15`.
- **Example:**

  ```text
  Input:  isNearlyEqual(0.1 + 0.2, 0.3)
  Output: true
  Input:  isNearlyEqual(1000, 1001)
  Output: false
  Input:  isNearlyEqual(1000000000000000, 1000000000000000.25)
  Output: true
  ```

- **Explanation:** The first pair differs by about 5.6e-17, far below `1e-9 * 1`. The second differs by 1, far above `1e-9 * 1001`. The third differs by 0.25, which is the smallest gap between stored numbers near 10^15, and far below `1e-9 * 10^15`.
- **Hints:**
  - **Hint 1:** What is the size of the difference, and what does `Math.abs` do to it?
  - **Hint 2:** Why does the tolerance have to grow with the size of the numbers?
  - **Hint 3:** `scale = Math.max(1, Math.abs(a), Math.abs(b))`; return `Math.abs(a - b) <= 1e-9 * scale`.
- **Starter code:**

  ```js
  function isNearlyEqual(a, b) {
    // TODO: return true when a and b differ only by a tiny, size-scaled amount
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Prices in Cents

- **Difficulty:** Intermediate
- **Concepts:** floating-point error in money, `Math.round`, whole numbers
- **Problem description:** A shop adds up prices written with decimals, but adding decimals gives tiny errors: `0.1 + 0.2` is `0.30000000000000004`, which is not 30 cents. The professional habit is to work in whole cents. Write `totalInCents` so that it converts **each** price to whole cents with `Math.round(price * 100)` (because `19.99 * 100` is `1998.9999999999998`, rounding repairs it), adds the whole numbers, and returns the total in cents.
- **Input:** `prices`, an array of prices in dollars, each with at most two decimal places.
- **Output:** the total in cents, as a whole number; 0 for an empty array.
- **Constraints:** `0 <= prices.length <= 1000`; each price is between 0 and 100000.
- **Example:**

  ```text
  Input:  totalInCents([19.99, 5.01])
  Output: 2500
  Input:  totalInCents([0.1, 0.2])
  Output: 30
  Input:  totalInCents([0.07, 0.07, 0.07])
  Output: 21
  Input:  totalInCents([])
  Output: 0
  ```

- **Explanation:** `19.99` is 1999 cents and `5.01` is 501, total 2500. `0.07 * 100` is `7.000000000000001`, which rounds to 7, so three of them give 21 where the plain sum of the decimals times 100 would be 21.000000000000004.
- **Hints:**
  - **Hint 1:** Do the rounding on each price, before adding, not on the total.
  - **Hint 2:** `Math.round(price * 100)` gives whole cents.
  - **Hint 3:** `total = 0`; for each price: `total = total + Math.round(price * 100)`; return `total`.
- **Starter code:**

  ```js
  function totalInCents(prices) {
    // TODO: return the total of the prices, in whole cents
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Fibonacci Up to a Limit

- **Difficulty:** Intermediate
- **Concepts:** generating a sequence into an array, a `while` loop on the term, two variables
- **Problem description:** Write `fibonacciUpTo` so that it returns an array of all the Fibonacci numbers that are at most `limit`, in order, starting `0, 1, 1, 2, 3, 5, 8`. You do not know in advance how many terms there are, so a `while` loop that tests the **current** term against the limit is a better fit than a counter. Store a term, then move the pair forward.
- **Input:** `limit`, the largest value allowed.
- **Output:** an array of the Fibonacci numbers from 0 up to the largest one that is at most `limit`.
- **Constraints:** `0 <= limit <= 1000000000000000` (10^15).
- **Example:**

  ```text
  Input:  fibonacciUpTo(10)
  Output: [0, 1, 1, 2, 3, 5, 8]
  Input:  fibonacciUpTo(0)
  Output: [0]
  Input:  fibonacciUpTo(1)
  Output: [0, 1, 1]
  ```

- **Explanation:** After 8 comes 13, which is above 10, so the array stops at 8. With limit 0 only the first term fits. With limit 1 the terms 0, 1 and the second 1 fit, and 2 does not.
- **Hints:**
  - **Hint 1:** Which variable does the loop condition look at: the one you are about to store?
  - **Hint 2:** Keep `previous` (the term to store) and `current` (the one after it). Start at 0 and 1.
  - **Hint 3:** While `previous <= limit`: push `previous`; `next = previous + current`; `previous = current`; `current = next`.
- **Starter code:**

  ```js
  function fibonacciUpTo(limit) {
    // TODO: return the Fibonacci numbers 0, 1, 1, 2, 3, ... that are at most limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Arithmetic, Geometric or Neither

- **Difficulty:** Intermediate
- **Concepts:** testing a rule on every neighbour, cross-multiplication, early `false`
- **Problem description:** Write `classifySequence` so that it looks at an array of numbers and returns `'arithmetic'` if every step adds the same amount, `'geometric'` if every step multiplies by the same ratio, `'both'` if both are true (such as `5, 5, 5`), and `'neither'` otherwise. To test the ratio **without dividing**, use the fact that for a geometric sequence each term squared equals the term before times the term after: `b * b === a * c` for any three neighbours `a, b, c`. Division would bring in decimals; multiplication stays exact for whole numbers.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** one of `'arithmetic'`, `'geometric'`, `'both'`, `'neither'`.
- **Constraints:** the array has between 3 and 50 elements; no element is 0; every element is between -1000 and 1000.
- **Example:**

  ```text
  Input:  classifySequence([3, 7, 11, 15])
  Output: 'arithmetic'
  Input:  classifySequence([2, 6, 18, 54])
  Output: 'geometric'
  Input:  classifySequence([5, 5, 5])
  Output: 'both'
  Input:  classifySequence([1, 2, 4, 7])
  Output: 'neither'
  ```

- **Explanation:** 3, 7, 11, 15 always adds 4. 2, 6, 18, 54 always multiplies by 3: `6 * 6 = 2 * 18` and `18 * 18 = 6 * 54`. Five repeated is a constant sequence: difference 0 and ratio 1. For 1, 2, 4, 7 the steps are 1, 2, 3 and the ratios 2, 2, 1.75.
- **Hints:**
  - **Hint 1:** Two flags, one for each rule, both starting as `true`.
  - **Hint 2:** For each position `i` from 1 up to the second-to-last, check the step `numbers[i + 1] - numbers[i]` against the first step, and `numbers[i] * numbers[i]` against `numbers[i - 1] * numbers[i + 1]`.
  - **Hint 3:** Set a flag to `false` the moment its rule fails. At the end, combine the two flags into one of the four answers.
- **Starter code:**

  ```js
  function classifySequence(numbers) {
    // TODO: return 'arithmetic', 'geometric', 'both' or 'neither'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Multiples of 3 or 5: Loop vs Formula

- **Difficulty:** Intermediate
- **Concepts:** closed form, overlap (counted twice), arithmetic series, optimization
- **Problem description:** Write `sumOfMultiples` so that it returns the sum of all numbers **below** `limit` that are multiples of 3 or of 5 (below 10 they are 3, 5, 6 and 9, adding to 23). A loop over every number up to `limit` works, but for a limit of a hundred million it makes a hundred million trips. Use a formula instead. The multiples of `k` below `limit` are `k, 2k, 3k, ..., m * k` where `m = Math.floor((limit - 1) / k)`, which is an arithmetic series with sum `k * m * (m + 1) / 2`. Multiples of both 3 and 5 are multiples of 15, and they are counted twice, so subtract their sum once. Write the loop in your test file first, as the answer key.
- **Input:** `limit`, a whole number.
- **Output:** the sum of all multiples of 3 or 5 that are less than `limit`; 0 when there are none.
- **Constraints:** `0 <= limit <= 100000000` (the answer stays below 2.4 * 10^15, a safe integer).
- **Example:**

  ```text
  Input:  sumOfMultiples(10)
  Output: 23
  Input:  sumOfMultiples(16)
  Output: 60
  Input:  sumOfMultiples(1000)
  Output: 233168
  Input:  sumOfMultiples(1)
  Output: 0
  ```

- **Explanation:** Below 16 the numbers are 3, 5, 6, 9, 10, 12, 15, adding to 60. In the formula, multiples of 3 have `m = 5` and give `3 * 5 * 6 / 2 = 45`, multiples of 5 have `m = 3` and give `5 * 3 * 4 / 2 = 30`, and multiples of 15 have `m = 1` and give `15 * 1 * 2 / 2 = 15`. The total is `45 + 30 - 15 = 60`, because 15 was counted in both of the first two sums.
- **Hints:**
  - **Hint 1:** How many multiples of 3 are below 16? Use `Math.floor((16 - 1) / 3)`.
  - **Hint 2:** Write a small helper that returns the sum of the multiples of any `k` below `limit`, and use it three times.
  - **Hint 3:** Return `sum(3) + sum(5) - sum(15)`. Guard `limit <= 1` first, because `m` would be negative.
- **Starter code:**

  ```js
  function sumOfMultiples(limit) {
    // TODO: return the sum of the multiples of 3 or 5 below limit, using a formula (no loop over limit)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Stars in a Diamond

- **Difficulty:** Intermediate
- **Concepts:** counting a pattern by formula, sum of odd numbers, loop versus closed form
- **Problem description:** In the Pattern Printing topic you printed diamonds. Here you only **count** the stars, without printing. A diamond of `rows` has a top half of `rows` lines with 1, 3, 5, ... stars (the last, widest line has `2 * rows - 1` stars), followed by a bottom half of `rows - 1` lines that run back down (..., 5, 3, 1). For `rows = 3` it looks like the picture below. Write `starsInDiamond` so that it returns the total number of stars using a formula. The first `r` odd numbers add up to `r * r`, so the top half has one square's worth of stars and the bottom half another. Check your formula against a pair of nested loops.

  ```text
    *
   ***
  *****
   ***
    *
  ```

- **Input:** `rows`, the number of lines in the top half, counting the widest line.
- **Output:** the total number of stars in the whole diamond.
- **Constraints:** `1 <= rows <= 1000000`.
- **Example:**

  ```text
  Input:  starsInDiamond(3)
  Output: 13
  Input:  starsInDiamond(1)
  Output: 1
  Input:  starsInDiamond(5)
  Output: 41
  ```

- **Explanation:** For 3 rows the top half has `1 + 3 + 5 = 9` stars, and the bottom half `3 + 1 = 4`, so 13. One row is a single star. For 5 rows the halves have `5 * 5 = 25` and `4 * 4 = 16` stars.
- **Hints:**
  - **Hint 1:** How many stars are in the top half, counting from 1 star up to `2 * rows - 1`?
  - **Hint 2:** The bottom half is the same pattern with one row fewer.
  - **Hint 3:** Return `rows * rows + (rows - 1) * (rows - 1)`.
- **Starter code:**

  ```js
  function starsInDiamond(rows) {
    // TODO: return the total number of stars in a diamond whose widest line is the rows-th line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Perfect Number Check

- **Difficulty:** Intermediate
- **Concepts:** divisors, summing with a loop, the remainder as a divisibility test
- **Problem description:** A **proper divisor** of `n` is a smaller whole number that divides `n` exactly: the proper divisors of 6 are 1, 2 and 3. A **perfect number** equals the sum of its proper divisors: `1 + 2 + 3 = 6`. Write `isPerfectNumber` with a plain loop: try every candidate from 1 up to half of `n` (nothing larger than half can divide `n`, except `n` itself), and add the ones where `n % candidate === 0`. Faster ways to find divisors come in the next topic; this problem is about the sum and the comparison.
- **Input:** `n`, a positive whole number.
- **Output:** `true` if `n` is a perfect number, otherwise `false`.
- **Constraints:** `1 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  isPerfectNumber(6)
  Output: true
  Input:  isPerfectNumber(28)
  Output: true
  Input:  isPerfectNumber(12)
  Output: false
  Input:  isPerfectNumber(1)
  Output: false
  ```

- **Explanation:** The proper divisors of 28 are 1, 2, 4, 7 and 14, which add to 28. Those of 12 are 1, 2, 3, 4 and 6, which add to 16, not 12. The number 1 has no proper divisors, so its sum is 0, not 1.
- **Hints:**
  - **Hint 1:** What does `n % divisor === 0` tell you?
  - **Hint 2:** The loop runs from 1 up to `Math.floor(n / 2)`.
  - **Hint 3:** `sum = 0`; for each candidate that divides `n`: `sum = sum + candidate`; return `sum === n`.
- **Starter code:**

  ```js
  function isPerfectNumber(n) {
    // TODO: return true when n equals the sum of its proper divisors
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Missing Number by Sum

- **Difficulty:** Intermediate
- **Concepts:** expected sum by formula, subtraction, arrays
- **Problem description:** An array holds `n` different whole numbers taken from `0, 1, 2, ..., n`, so exactly one number of that range is missing. Write `missingNumber` so that it finds the missing one. The numbers 0 to `n` should add up to `n * (n + 1) / 2` (Gauss), so the missing number is that expected total minus the actual total of the array. No sorting and no nested loops are needed.
- **Input:** `numbers`, an array of `n` different whole numbers from 0 to `n`, in any order.
- **Output:** the one number between 0 and `n` that is not in the array.
- **Constraints:** `1 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  missingNumber([3, 0, 1])
  Output: 2
  Input:  missingNumber([0])
  Output: 1
  Input:  missingNumber([1])
  Output: 0
  Input:  missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1])
  Output: 8
  ```

- **Explanation:** With 3 numbers, the range is 0 to 3 and should add to `3 * 4 / 2 = 6`. The array adds to 4, so 2 is missing. With the array `[1]` the range is 0 to 1, which should add to 1; the array adds to 1, so the missing number is 0.
- **Hints:**
  - **Hint 1:** What is `n` in terms of the length of the array?
  - **Hint 2:** Add up the array with a loop, and compute the expected total with the formula.
  - **Hint 3:** Return `n * (n + 1) / 2 - actualSum`, where `n = numbers.length`.
- **Starter code:**

  ```js
  function missingNumber(numbers) {
    // TODO: return the one number from 0 to numbers.length that is not in the array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Largest Factorial Within a Limit

- **Difficulty:** Intermediate
- **Concepts:** factorial growth, the safe integer range, a loop that stops before overflowing
- **Problem description:** The factorial `n!` multiplies `1 * 2 * 3 * ... * n`: `5! = 120`. It grows faster than any power: `10!` is 3628800 and `20!` is above 2 * 10^18, far past the 9007199254740991 where JavaScript stops being exact. Write `largestFactorialWithin` so that it returns the largest `n` (at least 1) for which `n!` is at most `limit`. Multiply the next factor into a running factorial only when the result still fits, so the loop stops before it can go wrong.
- **Input:** `limit`, a positive whole number.
- **Output:** the largest `n >= 1` with `n! <= limit`.
- **Constraints:** `1 <= limit <= 9007199254740991`.
- **Example:**

  ```text
  Input:  largestFactorialWithin(120)
  Output: 5
  Input:  largestFactorialWithin(719)
  Output: 5
  Input:  largestFactorialWithin(1000000)
  Output: 9
  Input:  largestFactorialWithin(1)
  Output: 1
  ```

- **Explanation:** `5! = 120` fits in 120, and `6! = 720` does not. 719 is one short of 720, so the answer is still 5. `9! = 362880` fits in a million and `10! = 3628800` does not. For limit 1, `1!` fits and `2! = 2` does not.
- **Hints:**
  - **Hint 1:** Keep `n` and `factorial` (start at 1 and 1). What would the next factorial be?
  - **Hint 2:** Test `factorial * (n + 1) <= limit` **before** you accept the next step.
  - **Hint 3:** While `factorial * (n + 1) <= limit`: `n = n + 1`, `factorial = factorial * n`. Return `n`.
- **Starter code:**

  ```js
  function largestFactorialWithin(limit) {
    // TODO: return the largest n (at least 1) for which n! is at most limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Binet's Formula Breaks

- **Difficulty:** Intermediate
- **Concepts:** closed form versus loop, floating-point error, the golden ratio
- **Problem description:** Fibonacci numbers have a closed form, Binet's formula: `F(n)` is `phi ** n / Math.sqrt(5)` rounded to the nearest whole number, where `phi = (1 + Math.sqrt(5)) / 2` (about 1.618, the golden ratio). It needs no loop, but `phi` is stored with a tiny error that grows with every power. Write `firstBinetMismatch` so that it finds the first position `n` from 0 up to `maxPosition` where Binet's rounded answer differs from the Fibonacci number found by the loop (two variables, as in the lesson). Return that position, or `-1` if the formula is right everywhere in the range. The exact position can depend on the JavaScript engine's `**`; the expected values here are for Node.
- **Input:** `maxPosition`, the last position to check.
- **Output:** the first position where the formula and the loop disagree, or `-1`.
- **Constraints:** `0 <= maxPosition <= 75` (the loop's Fibonacci numbers stay below 2.2 * 10^15, safe integers).
- **Example:**

  ```text
  Input:  firstBinetMismatch(50)
  Output: -1
  Input:  firstBinetMismatch(71)
  Output: 71
  Input:  firstBinetMismatch(75)
  Output: 71
  ```

- **Explanation:** Up to position 70 the rounded formula and the loop agree, so a check up to 50 finds nothing. At position 71 the true value is 308061521170129, but the formula's rounded result is 308061521170130, one too large. The loop's values are exact all the way to position 75, so this is a precision loss in the formula, not in the loop.
- **Hints:**
  - **Hint 1:** Walk through the positions with the usual `previous`/`current` pair, and at each one compute the formula value too.
  - **Hint 2:** `Math.round(phi ** n / Math.sqrt(5))` is the formula value; compare it with `previous` using `!==`.
  - **Hint 3:** Return the position as soon as they differ. If the loop ends, return `-1`.
- **Starter code:**

  ```js
  function firstBinetMismatch(maxPosition) {
    // TODO: return the first position (0 to maxPosition) where Binet's formula and the loop disagree, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Hex Colour to RGB

- **Difficulty:** Medium
- **Concepts:** base 16, pairs of digits, a lookup text, arrays
- **Problem description:** Web colours are written as `#RRGGBB`: two hexadecimal digits for red, two for green and two for blue. Each pair is a byte from 0 to 255, with the first digit worth 16 times the second: `FF` is `15 * 16 + 15 = 255`. Write `hexColorToRgb` so that it turns a colour text such as `'#FF8000'` into an array of three numbers `[red, green, blue]`. Look up each digit's value in the text `'0123456789ABCDEF'`, and accept lower-case letters too.
- **Input:** `code`, a text of exactly 7 characters: `#` followed by six hexadecimal digits.
- **Output:** an array of three whole numbers from 0 to 255.
- **Constraints:** the input is always valid, as described. Do not use `parseInt` or `toString`.
- **Example:**

  ```text
  Input:  hexColorToRgb('#FF8000')
  Output: [255, 128, 0]
  Input:  hexColorToRgb('#00ff7f')
  Output: [0, 255, 127]
  Input:  hexColorToRgb('#000000')
  Output: [0, 0, 0]
  ```

- **Explanation:** `FF` is 255, `80` is `8 * 16 + 0 = 128` and `00` is 0. In `00ff7f` the pairs are `00`, `ff` (255) and `7f`, which is `7 * 16 + 15 = 127`.
- **Hints:**
  - **Hint 1:** Where do the three pairs start in the text, once the `#` is skipped?
  - **Hint 2:** A pair is `sixteens * 16 + ones`, where each digit's value is its position in the lookup text.
  - **Hint 3:** For `start` of 1, 3 and 5: `value = DIGITS.indexOf(code[start].toUpperCase()) * 16 + DIGITS.indexOf(code[start + 1].toUpperCase())`; push each value.
- **Starter code:**

  ```js
  function hexColorToRgb(code) {
    // TODO: return [red, green, blue] for a text such as '#FF8000'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Sum of Two Squares

- **Difficulty:** Medium
- **Concepts:** loop plus perfect-square test, early exit, square roots
- **Problem description:** Some numbers are the sum of two squares: `25 = 9 + 16 = 3 * 3 + 4 * 4` (and also `0 + 25`), `50 = 1 + 49`. Others are not: 3 and 21 cannot be written like that. Write `isSumOfTwoSquares` so that it tells which kind `n` is. Try every first square `a * a` while it fits in `n`, and for each one ask whether what is left, `n - a * a`, is a perfect square (use the root-then-square-back test). Return `true` at the first success.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n = a * a + b * b` for some whole numbers `a` and `b` (zero allowed), otherwise `false`.
- **Constraints:** `0 <= n <= 10000000000` (the loop runs at most 100001 times).
- **Example:**

  ```text
  Input:  isSumOfTwoSquares(25)
  Output: true
  Input:  isSumOfTwoSquares(3)
  Output: false
  Input:  isSumOfTwoSquares(50)
  Output: true
  Input:  isSumOfTwoSquares(0)
  Output: true
  ```

- **Explanation:** For 50, `a = 0` leaves 50 (not a square), and `a = 1` leaves 49, which is `7 * 7`: success. For 3, `a = 0` leaves 3, `a = 1` leaves 2, and `a = 2` is too big (4 > 3), so the answer is `false`. Zero is `0 + 0`.
- **Hints:**
  - **Hint 1:** How large can `a` get before `a * a` is bigger than `n`?
  - **Hint 2:** For each `a`, the leftover `n - a * a` is never negative inside the loop.
  - **Hint 3:** For `a` from 0 while `a * a <= n`: `left = n - a * a`, `root = Math.round(Math.sqrt(left))`; if `root * root === left` return `true`. After the loop return `false`.
- **Starter code:**

  ```js
  function isSumOfTwoSquares(n) {
    // TODO: return true when n equals a * a + b * b for some whole numbers a and b
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Pythagorean Triples

- **Difficulty:** Medium
- **Concepts:** nested loops, perfect squares, breaking out of an inner loop
- **Problem description:** A Pythagorean triple is three whole numbers `a < b < c` with `a * a + b * b = c * c`, such as `3, 4, 5`. Write `countPythagoreanTriples` so that it counts the triples whose longest side `c` is at most `limit`. Use two nested loops over `a` and `b` (with `b` greater than `a`), compute `a * a + b * b`, and test whether it is a perfect square whose root is at most `limit`. Once `a * a + b * b` is already larger than `limit * limit`, no bigger `b` can work, so leave the inner loop with `break`.
- **Input:** `limit`, the largest allowed value of `c`.
- **Output:** the number of triples `(a, b, c)` with `1 <= a < b` and `c <= limit`.
- **Constraints:** `1 <= limit <= 500`.
- **Example:**

  ```text
  Input:  countPythagoreanTriples(5)
  Output: 1
  Input:  countPythagoreanTriples(4)
  Output: 0
  Input:  countPythagoreanTriples(20)
  Output: 6
  ```

- **Explanation:** Up to 5 only `3, 4, 5` works. Up to 20 the triples are `3,4,5`, `5,12,13`, `6,8,10`, `8,15,17`, `9,12,15` and `12,16,20`.
- **Hints:**
  - **Hint 1:** `a` can range from 1 upward, and `b` from `a + 1` upward. How do you get `c`?
  - **Hint 2:** `c = Math.round(Math.sqrt(a * a + b * b))`, confirmed by `c * c === a * a + b * b`.
  - **Hint 3:** Inside the inner loop, if `a * a + b * b > limit * limit`, `break`. Otherwise, if it is a perfect square, add 1 to the count.
- **Starter code:**

  ```js
  function countPythagoreanTriples(limit) {
    // TODO: count the triples a < b < c with a * a + b * b = c * c and c <= limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Exact Floor Square Root

- **Difficulty:** Medium
- **Concepts:** `Math.sqrt` plus a correction loop, floating-point precision, optimization
- **Problem description:** Problem 26 found the integer square root by counting up, which is slow for big numbers. `Math.floor(Math.sqrt(n))` is nearly instant, but for numbers above about 4.5 * 10^15 the stored square root can be rounded **up** to a whole number when it should be just below it: `Math.sqrt(4503599761588224)` gives `67108865`, but `67108865 * 67108865` is `4503599761588225`, which is bigger than `n`. Write `floorSquareRootExact` that starts from the floating-point guess and then **corrects** it: while `root * root > n`, subtract 1; while `(root + 1) * (root + 1) <= n`, add 1.
- **Input:** `n`, a whole number.
- **Output:** the largest whole number `r` with `r * r <= n`.
- **Constraints:** `0 <= n <= 9000000000000000` (9 * 10^15).
- **Example:**

  ```text
  Input:  floorSquareRootExact(17)
  Output: 4
  Input:  floorSquareRootExact(0)
  Output: 0
  Input:  floorSquareRootExact(4503599761588224)
  Output: 67108864
  Input:  floorSquareRootExact(4503599761588225)
  Output: 67108865
  ```

- **Explanation:** 4503599761588225 is `67108865 * 67108865`, so its root is exactly that. One less, 4503599761588224, is not a square, and its floor root is 67108864, but the floating-point root rounds up to 67108865. The correction loop notices that `67108865 * 67108865` is too big and steps down.
- **Hints:**
  - **Hint 1:** Start with `root = Math.floor(Math.sqrt(n))`. Could it be one too high? One too low?
  - **Hint 2:** Two small `while` loops can repair either error. The first step the guess down, the second step it up.
  - **Hint 3:** `while (root * root > n) { root = root - 1; }` then `while ((root + 1) * (root + 1) <= n) { root = root + 1; }`.
- **Starter code:**

  ```js
  function floorSquareRootExact(n) {
    // TODO: return the largest whole number r with r * r <= n, starting from Math.sqrt and correcting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Power with a Remainder

- **Difficulty:** Medium
- **Concepts:** modular arithmetic, repeated squaring, binary digits of the exponent
- **Problem description:** Write `powerMod` so that it returns `base ** exponent` divided by `modulus`, keeping only the **remainder**, even for exponents like 10^15 where the power itself is astronomically large. Multiplying `exponent` times is too slow. Use repeated squaring: look at the exponent in binary. When its last binary digit is 1 (`exponent % 2 === 1`), multiply the result by the current base; then square the base and halve the exponent (`Math.floor(exponent / 2)`). After every multiplication, reduce with `% modulus` so the numbers stay small.
- **Input:** `base`, `exponent` and `modulus`.
- **Output:** the remainder of `base` to the power `exponent`, divided by `modulus`.
- **Constraints:** `0 <= base <= 1000000000`; `0 <= exponent <= 1000000000000000`; `1 <= modulus <= 10000000` (so every product stays below 10^14).
- **Example:**

  ```text
  Input:  powerMod(2, 10, 1000)
  Output: 24
  Input:  powerMod(3, 13, 7)
  Output: 3
  Input:  powerMod(7, 0, 5)
  Output: 1
  Input:  powerMod(5, 3, 1)
  Output: 0
  ```

- **Explanation:** `2 ** 10 = 1024`, whose remainder after dividing by 1000 is 24. `3 ** 13 = 1594323`, which leaves 3 when divided by 7. Anything to the power 0 is 1, and anything leaves remainder 0 when the modulus is 1.
- **Hints:**
  - **Hint 1:** `a * b % m` equals `(a % m) * (b % m) % m`, so you can reduce at every step.
  - **Hint 2:** Start `result = 1 % modulus` and `base = base % modulus`. Each trip: if the exponent is odd, fold the base into the result.
  - **Hint 3:** While `exponent > 0`: if `exponent % 2 === 1`, `result = result * base % modulus`; then `base = base * base % modulus`, `exponent = Math.floor(exponent / 2)`.
- **Starter code:**

  ```js
  function powerMod(base, exponent, modulus) {
    // TODO: return (base ** exponent) % modulus without computing the huge power
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Add Two Binary Texts

- **Difficulty:** Medium
- **Concepts:** column addition in base 2, carry, working from the right, text building
- **Problem description:** Add two binary numbers given as text, the way you add on paper: from the rightmost column, add the two digits plus any carry. In binary, `1 + 1` is `10`: write 0 and carry 1. The texts can be longer than 50 digits, so do **not** convert them to numbers: work digit by digit and build the answer text. Walk two positions `i` and `j` backwards from the end of each text; a position that has run out counts as digit 0. Keep going while there is a digit left in either text or a carry waiting.
- **Input:** `a` and `b`, binary texts (only `'0'` and `'1'`).
- **Output:** the sum as a binary text, with no leading zeros.
- **Constraints:** `1 <= a.length, b.length <= 100`; neither text has leading zeros, except the text `'0'` itself.
- **Example:**

  ```text
  Input:  addBinaryTexts('11', '1')
  Output: '100'
  Input:  addBinaryTexts('1010', '1011')
  Output: '10101'
  Input:  addBinaryTexts('0', '0')
  Output: '0'
  ```

- **Explanation:** `11 + 1`: the right column is `1 + 1 = 10`, so write 0 and carry 1; the next column is `1 + 0 + 1 = 10`, write 0 and carry 1; no digits are left, but the carry becomes the leading 1: `'100'` (3 + 1 = 4). For `0 + 0` there is one column with sum 0.
- **Hints:**
  - **Hint 1:** In each column, what is the largest possible sum of two digits and a carry?
  - **Hint 2:** The digit to write is `sum % 2` and the new carry is `Math.floor(sum / 2)`.
  - **Hint 3:** `i = a.length - 1`, `j = b.length - 1`, `carry = 0`. While `i >= 0 || j >= 0 || carry > 0`: `sum = carry`; add `Number(a[i])` if `i >= 0`; add `Number(b[j])` if `j >= 0`; put `sum % 2` in front of the answer; reduce `i`, `j`.
- **Starter code:**

  ```js
  function addBinaryTexts(a, b) {
    // TODO: return the sum of two binary texts as a binary text, working column by column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Longest Binary Gap

- **Difficulty:** Medium
- **Concepts:** binary digits by `% 2` and halving, a run counter, best so far
- **Problem description:** The **binary gap** of a number is a run of zeros in its binary form with a 1 on **both** sides. `9` is `1001`, with a gap of 2. `20` is `10100`: the two zeros at the end have no 1 after them, so only the single zero in the middle counts. Write `longestBinaryGap` so that it returns the length of the longest gap, or 0 when there is none. Do not build the binary text: peel the binary digits from the right with `n % 2` and `Math.floor(n / 2)`, remembering whether you have already seen a 1 and how long the current run of zeros is.
- **Input:** `n`, a whole number.
- **Output:** the length of the longest binary gap, or 0.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  longestBinaryGap(9)
  Output: 2
  Input:  longestBinaryGap(529)
  Output: 4
  Input:  longestBinaryGap(20)
  Output: 1
  Input:  longestBinaryGap(32)
  Output: 0
  ```

- **Explanation:** 529 is `1000010001`: it has a run of 4 zeros and a run of 3, both between ones, so the answer is 4. 20 is `10100`: the trailing zeros are not closed by a 1 on the right. 32 is `100000`, a single 1 followed by zeros, so there is no gap.
- **Hints:**
  - **Hint 1:** Reading from the right, zeros before the first 1 must be ignored. How will you know when the first 1 has been seen?
  - **Hint 2:** A gap is complete only when you reach the next 1. Compare the run with the best so far at that moment.
  - **Hint 3:** On a 1: if a 1 was already seen, `longest = Math.max(longest, run)`; set `seenOne = true`, `run = 0`. On a 0: if `seenOne`, `run = run + 1`.
- **Starter code:**

  ```js
  function longestBinaryGap(n) {
    // TODO: return the longest run of zeros that has a 1 on both sides in the binary form of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Fibonacci Remainders Repeat

- **Difficulty:** Medium
- **Concepts:** modular arithmetic, a repeating cycle, detecting when a state returns
- **Problem description:** Take the Fibonacci numbers 0, 1, 1, 2, 3, 5, 8, 13, ... and keep only the remainders after dividing by `modulus`. The remainders always repeat in a cycle, beginning again at 0, 1. With modulus 2 they run 0, 1, 1, 0, 1, 1, 0, ... so the cycle has length 3. Write `fibonacciCycleLength` so that it returns the length of the cycle (called the Pisano period). Keep the last two remainders as a pair and move it forward, reducing each sum with `%`: the cycle is over the first time the pair is back at `(0, 1)`. For modulus 1 every remainder is 0, so the pair `(0, 0)` repeats at once and the length is 1.
- **Input:** `modulus`, the number to divide by.
- **Output:** the number of moves it takes for the pair of remainders to return to its starting pair.
- **Constraints:** `1 <= modulus <= 1000`.
- **Example:**

  ```text
  Input:  fibonacciCycleLength(2)
  Output: 3
  Input:  fibonacciCycleLength(3)
  Output: 8
  Input:  fibonacciCycleLength(10)
  Output: 60
  Input:  fibonacciCycleLength(1)
  Output: 1
  ```

- **Explanation:** Modulo 3 the pairs go (0,1), (1,1), (1,2), (2,0), (0,2), (2,2), (2,1), (1,0) and then (0,1) again: 8 moves. Modulo 10 the last digits of the Fibonacci numbers repeat every 60 terms.
- **Hints:**
  - **Hint 1:** The next remainder depends only on the last two. What does that tell you about the first repeated pair?
  - **Hint 2:** Start with `previous = 0`, `current = 1 % modulus`, and count the moves.
  - **Hint 3:** Repeat: `next = (previous + current) % modulus`, `previous = current`, `current = next`, `moves = moves + 1`; stop when `previous === 0 && current === 1 % modulus`.
- **Starter code:**

  ```js
  function fibonacciCycleLength(modulus) {
    // TODO: return how many moves it takes for the remainder pair to return to (0, 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Last Person Standing

- **Difficulty:** Medium
- **Concepts:** modular recurrence, working up from the smallest case, simulation as an answer key
- **Problem description:** `people` are numbered 1, 2, ..., `people` and stand in a circle. Counting starts at person 1, which counts as 1. Every `step`-th person is removed, and counting restarts from the next person. This continues until one person is left. For 7 people and step 3 the removal order is 3, 6, 2, 7, 5, 1 and person 4 survives. Simulating this with an array works, but there is a short loop with `%`. Number the positions from 0. With one person, the survivor is at position 0. With `k` people, the survivor is at position `(positionWithKMinusOne + step) % k`, because after the first removal the circle of `k - 1` people starts counting from a shifted place. Write `lastPersonStanding` using that recurrence, and test it against a simulation.
- **Input:** `people` (how many people) and `step` (every `step`-th person is removed).
- **Output:** the number (from 1) of the last person left.
- **Constraints:** `1 <= people <= 1000000`; `1 <= step <= 1000`.
- **Example:**

  ```text
  Input:  lastPersonStanding(7, 3)
  Output: 4
  Input:  lastPersonStanding(5, 2)
  Output: 3
  Input:  lastPersonStanding(10, 1)
  Output: 10
  Input:  lastPersonStanding(1, 5)
  Output: 1
  ```

- **Explanation:** With step 1 the people are removed in order 1, 2, 3, ..., so the last one, number 10, survives. With 5 people and step 2 the removal order is 2, 4, 1, 5, leaving person 3. A circle of one person has no one to remove.
- **Hints:**
  - **Hint 1:** Solve the tiny cases by hand: 1 person, then 2 people with step 3.
  - **Hint 2:** Go from the smallest circle upward: for `size` from 2 to `people`, update one variable using the previous size's answer.
  - **Hint 3:** `survivor = 0`; for `size` from 2 to `people`: `survivor = (survivor + step) % size`. Return `survivor + 1`.
- **Starter code:**

  ```js
  function lastPersonStanding(people, step) {
    // TODO: return the number (from 1) of the person who is left after every step-th person is removed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Bulb Switcher

- **Difficulty:** Medium
- **Concepts:** brute force first, then a pattern, perfect squares, closed form
- **Problem description:** There are `n` bulbs in a row, all off. In round 1 you flip every bulb. In round 2 you flip every 2nd bulb, in round 3 every 3rd bulb, and so on until round `n`, when you flip only the last bulb. How many bulbs are on at the end? A simulation costs about `n * n / 2` flips, far too slow for `n = 10^12`. So explore: write a small simulation for `n` up to 30 (an array of `true` and `false` is allowed), print which bulbs are on (1, 4, 9, 16, 25: the squares!) and turn the pattern into a formula. Why squares? Bulb `k` is flipped once for each divisor of `k`; divisors pair up (`d` with `k / d`), so the count is even, except when `d` and `k / d` are the same number, which happens only for perfect squares. Bulbs flipped an odd number of times end up on.
- **Input:** `n`, the number of bulbs.
- **Output:** the number of bulbs that are on after round `n`.
- **Constraints:** `0 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  bulbsOnAfterRounds(1)
  Output: 1
  Input:  bulbsOnAfterRounds(4)
  Output: 2
  Input:  bulbsOnAfterRounds(10)
  Output: 3
  Input:  bulbsOnAfterRounds(0)
  Output: 0
  ```

- **Explanation:** For 10 bulbs the bulbs that end on are 1, 4 and 9, the perfect squares up to 10. For 4 bulbs they are 1 and 4. With no bulbs none can be on.
- **Hints:**
  - **Hint 1:** Run the simulation for `n = 1` to `20` and write down which bulbs are on.
  - **Hint 2:** How many perfect squares are there that are at most `n`?
  - **Hint 3:** That count is the integer square root of `n`. Use `Math.sqrt` and fix possible off-by-one errors as in Problem 44.
- **Starter code:**

  ```js
  function bulbsOnAfterRounds(n) {
    // TODO: return how many bulbs are on after rounds 1 to n of flipping every k-th bulb
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can find term `k` of an arithmetic or geometric sequence, and say why the arithmetic one uses `k - 1`.
- [ ] I can sum 1 to n and any arithmetic sequence with a formula, and check it against a loop.
- [ ] I can explain why `n * (n + 1) / 2`, squares, cubes and geometric sums have closed forms, and say what each saves.
- [ ] I can generate Fibonacci numbers with two variables in the right update order.
- [ ] I can test perfect squares and cubes without being fooled by floating point.
- [ ] I can convert numbers to and from binary and hexadecimal by hand.
- [ ] I can use `%` for clocks, cycles and wrap-around, including negative numbers.
- [ ] I can compare decimals with a tolerance and keep money in whole cents.
- [ ] I can say when a result leaves the safe integer range and what goes wrong.
- [ ] I can state the cost of a loop, of a formula and of a base conversion.

## Solutions and Explanations

### Solution 01: Nth Term of an Arithmetic Sequence

```js
const assert = require('node:assert/strict');

function arithmeticTerm(first, difference, position) {
  return first + (position - 1) * difference;
}

assert.equal(arithmeticTerm(3, 4, 1), 3);
assert.equal(arithmeticTerm(3, 4, 10), 39);
assert.equal(arithmeticTerm(7, 0, 500), 7); // edge case: a difference of 0 never changes the term
assert.equal(arithmeticTerm(20, -5, 4), 5); // additional test: a negative difference
console.log('Solution 01: all tests passed');
```

**Approach:** The first term sits at position 1 and needs no steps. Each later position adds one more difference, so position `k` is `k - 1` steps from the start. Multiply the difference by that count and add it to the first term. This is the fence-post rule: 10 posts have 9 gaps.

**Dry run:** the call `arithmeticTerm(3, 4, 10)`.

| Step | value |
|---|---|
| `position - 1` | 9 |
| `(position - 1) * difference` | 9 * 4 = 36 |
| `first + 36` | 3 + 36 = 39 |

The function returns 39.

**Time complexity:** O(1). A few operations, whatever the position. (A loop that adds the difference `position - 1` times would be O(position).)

**Space complexity:** O(1) auxiliary. No extra variables.

**Edge cases:** Position 1 returns `first`. A difference of 0 gives a constant sequence. A negative difference counts down. Writing `position * difference` is the classic off-by-one slip and returns the second term for position 1.

**Additional test:** `arithmeticTerm(20, -5, 4)` returns `5` (also asserted in the code above).

### Solution 02: Nth Term of a Geometric Sequence

```js
const assert = require('node:assert/strict');

function geometricTerm(first, ratio, position) {
  return first * ratio ** (position - 1);
}

assert.equal(geometricTerm(3, 2, 1), 3);
assert.equal(geometricTerm(3, 2, 5), 48);
assert.equal(geometricTerm(5, 10, 4), 5000);
assert.equal(geometricTerm(7, 1, 15), 7); // edge case: ratio 1 never changes the term
assert.equal(geometricTerm(2, -3, 3), 18); // additional test: a negative ratio alternates signs, 2, -6, 18
console.log('Solution 02: all tests passed');
```

**Approach:** Going from one term to the next multiplies by the ratio, so term `k` is the first term multiplied by the ratio `k - 1` times. The power operator `**` does that repeated multiplication in one step. Because `**` binds tighter than `*`, `first * ratio ** (position - 1)` raises the ratio first and then multiplies. The parentheses around `position - 1` are required.

**Dry run:** the call `geometricTerm(3, 2, 5)`.

| Step | value |
|---|---|
| `position - 1` | 4 |
| `ratio ** 4` | 2 * 2 * 2 * 2 = 16 |
| `first * 16` | 3 * 16 = 48 |

**Time complexity:** O(1). One power and one multiplication (the engine computes the power in a few steps).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Position 1 gives `ratio ** 0`, which is 1, so the answer is `first`. A ratio of 1 gives a constant sequence, and a negative ratio flips the sign each step. Leaving out the parentheses (`ratio ** position - 1`) subtracts 1 from the wrong thing.

**Additional test:** `geometricTerm(2, -3, 3)` returns `18` (also asserted in the code above).

### Solution 03: Add 1 to n with a Loop

```js
const assert = require('node:assert/strict');

function sumUpTo(n) {
  let total = 0;
  for (let k = 1; k <= n; k++) {
    total = total + k;
  }
  return total;
}

assert.equal(sumUpTo(5), 15);
assert.equal(sumUpTo(0), 0); // edge case: nothing to add
assert.equal(sumUpTo(1), 1);
assert.equal(sumUpTo(100), 5050); // additional test: the sum in the lesson
console.log('Solution 03: all tests passed');
```

**Approach:** `total` is an accumulator that starts at 0, the value that means "nothing added yet". The loop counter `k` takes the values 1, 2, ..., `n`, and each trip adds the current `k`. The condition uses `<=` so that `n` itself is included.

**Dry run:** the call `sumUpTo(5)`.

| Check | `k` | `k <= 5`? | `total` after |
|---|---|---|---|
| 1 | 1 | true | 1 |
| 2 | 2 | true | 3 |
| 3 | 3 | true | 6 |
| 4 | 4 | true | 10 |
| 5 | 5 | true | 15 |
| 6 | 6 | false | 15 |

**Time complexity:** O(n), where `n` is the argument: one addition per trip.

**Space complexity:** O(1) auxiliary: `total` and `k`.

**Edge cases:** `n = 0` skips the loop and returns 0. Using `k < n` would leave out `n` itself and return 10 for `n = 5`.

**Additional test:** `sumUpTo(100)` returns `5050` (also asserted in the code above).

### Solution 04: Add Any Range with Gauss

```js
const assert = require('node:assert/strict');

function sumOfRange(low, high) {
  const count = high - low + 1;
  return (count * (low + high)) / 2;
}

assert.equal(sumOfRange(1, 10), 55);
assert.equal(sumOfRange(5, 17), 143);
assert.equal(sumOfRange(-3, 3), 0);
assert.equal(sumOfRange(4, 4), 4); // edge case: a range with one number
assert.equal(sumOfRange(-5, -1), -15); // additional test: all negative

// Answer key: the formula must match a plain loop.
for (let low = -6; low <= 6; low++) {
  for (let high = low; high <= 6; high++) {
    let total = 0;
    for (let k = low; k <= high; k++) {
      total = total + k;
    }
    assert.equal(sumOfRange(low, high), total);
  }
}
console.log('Solution 04: all tests passed');
```

**Approach:** Write the range forwards and backwards: every column adds to `low + high`, and there are `count` columns. That counts every number twice, so the sum is `count * (low + high) / 2`. The count is `high - low + 1` because both ends are included (fence posts). The product `count * (low + high)` is always even, so the division is exact. The loop at the bottom is the answer key: the formula agrees with it for every range between -6 and 6.

**Dry run:** the call `sumOfRange(5, 17)`.

| Step | value |
|---|---|
| `count = 17 - 5 + 1` | 13 |
| `low + high` | 22 |
| `count * 22` | 286 |
| `286 / 2` | 143 |

**Time complexity:** O(1). Four arithmetic operations, whatever the size of the range. (The loop version is O(count).)

**Space complexity:** O(1) auxiliary. The test loop at the bottom is not part of the function.

**Edge cases:** A single number gives itself. Negative and mixed ranges work because the formula only uses subtraction, addition and multiplication. Forgetting the `+ 1` in the count is the classic mistake and gives 130 for `(5, 17)`.

**Additional test:** `sumOfRange(-5, -1)` returns `-15` (also asserted in the code above).

### Solution 05: Sum of the First n Squares

```js
const assert = require('node:assert/strict');

function sumOfSquaresUpTo(n) {
  let total = 0;
  for (let k = 1; k <= n; k++) {
    total = total + k ** 2;
  }
  return total;
}

assert.equal(sumOfSquaresUpTo(4), 30);
assert.equal(sumOfSquaresUpTo(0), 0); // edge case: the loop never runs
assert.equal(sumOfSquaresUpTo(1), 1);
assert.equal(sumOfSquaresUpTo(10), 385); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The same accumulator shape as Problem 03, except the thing added on each trip is `k` squared. `k ** 2` is `k * k`, so the loop adds 1, 4, 9, 16 and so on. There is also a closed form, `n * (n + 1) * (2 * n + 1) / 6`, which `examples.js` tests against this very loop: for `n = 4` it is `4 * 5 * 9 / 6 = 30`.

**Dry run:** the call `sumOfSquaresUpTo(4)`.

| Check | `k` | `k ** 2` | `total` after |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 4 | 5 |
| 3 | 3 | 9 | 14 |
| 4 | 4 | 16 | 30 |
| 5 | 5 | (loop ends) | 30 |

**Time complexity:** O(n), where `n` is the argument: one square and one addition per trip.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` returns 0. For `n = 10000` the answer is about 3.3 * 10^11, far inside the safe integer range.

**Additional test:** `sumOfSquaresUpTo(10)` returns `385` (also asserted in the code above).

### Solution 06: Hypotenuse Length

```js
const assert = require('node:assert/strict');

function hypotenuseLength(a, b) {
  return Math.sqrt(a ** 2 + b ** 2);
}

assert.equal(hypotenuseLength(3, 4), 5);
assert.equal(hypotenuseLength(5, 12), 13);
assert.equal(hypotenuseLength(0, 7), 7); // edge case: a flat triangle
assert.equal(hypotenuseLength(8, 15), 17); // additional test
assert.equal(Math.abs(hypotenuseLength(1, 1) - 1.4142135) < 0.000001, true); // not a whole number: compare with a tolerance
console.log('Solution 06: all tests passed');
```

**Approach:** Square both sides, add the squares to get `c * c`, then take the square root to undo the squaring. `**` binds tighter than `+`, so the parentheses are not needed inside, but the whole sum must sit inside `Math.sqrt( ... )`. The built-in `Math.hypot(a, b)` does the same job, but writing the formula shows what it does.

**Dry run:** the call `hypotenuseLength(5, 12)`.

| Step | value |
|---|---|
| `a ** 2` | 25 |
| `b ** 2` | 144 |
| sum | 169 |
| `Math.sqrt(169)` | 13 |

**Time complexity:** O(1). Three operations and one square root.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One side 0 gives the other side. When the root is not a whole number (`1, 1`), the result has decimals and must be compared with a tolerance, not `===`.

**Additional test:** `hypotenuseLength(8, 15)` returns `17` (also asserted in the code above).

### Solution 07: A 12-Hour Clock That Counts 1 to 12

```js
const assert = require('node:assert/strict');

function clockHourAfter(startHour, hoursLater) {
  const zeroBased = startHour - 1; // 1..12 becomes 0..11
  const wrapped = (zeroBased + hoursLater) % 12;
  return wrapped + 1; // back to 1..12
}

assert.equal(clockHourAfter(10, 5), 3);
assert.equal(clockHourAfter(12, 1), 1);
assert.equal(clockHourAfter(12, 0), 12); // edge case: no waiting
assert.equal(clockHourAfter(3, 24), 3); // two full turns return to the start
assert.equal(clockHourAfter(7, 1000000), 11); // additional test: 1000000 % 12 is 4, and 7 + 4 = 11
console.log('Solution 07: all tests passed');
```

**Approach:** The remainder operator produces 0 to 11, but a clock shows 1 to 12. Subtract 1 so the hours become 0 to 11, add the waiting time, wrap with `% 12`, then add 1 to return to the 1 to 12 range. The wrap makes 12 turn into 1 after one more hour, and a whole number of turns changes nothing.

**Dry run:** the call `clockHourAfter(10, 5)`.

| Step | value |
|---|---|
| `zeroBased = 10 - 1` | 9 |
| `zeroBased + hoursLater` | 14 |
| `14 % 12` (wrapped) | 2 |
| `wrapped + 1` | 3 |

**Time complexity:** O(1). A few operations, even for a million hours.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `(12, 0)` stays 12: the shifted value is 11 and wraps to 11. Without the shift, `(12 + 0) % 12` would show 0 on the clock. Adding exactly 12 hours returns the same hour.

**Additional test:** `clockHourAfter(7, 1000000)` returns `11` (also asserted in the code above).

### Solution 08: Four Ways to Round

```js
const assert = require('node:assert/strict');

function roundingResults(x) {
  return {
    floor: Math.floor(x),
    ceil: Math.ceil(x),
    round: Math.round(x),
    trunc: Math.trunc(x),
  };
}

assert.deepEqual(roundingResults(2.5), { floor: 2, ceil: 3, round: 3, trunc: 2 });
assert.deepEqual(roundingResults(-2.5), { floor: -3, ceil: -2, round: -2, trunc: -2 });
assert.deepEqual(roundingResults(4), { floor: 4, ceil: 4, round: 4, trunc: 4 }); // edge case: a whole number
assert.deepEqual(roundingResults(-7.2), { floor: -8, ceil: -7, round: -7, trunc: -7 }); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** Each property is one call. The learning is in the answers: `floor` always moves to the smaller neighbour (so -2.5 becomes -3), `ceil` to the larger one, `trunc` chops off the decimals (toward zero) and `round` goes to the nearest whole number, with halves going **up** toward positive infinity (2.5 becomes 3 and -2.5 becomes -2). For positive numbers `floor` and `trunc` agree; for negatives `ceil` and `trunc` agree.

**Dry run:** the call `roundingResults(-2.5)`.

| Function | direction | result |
|---|---|---|
| `Math.floor(-2.5)` | down | -3 |
| `Math.ceil(-2.5)` | up | -2 |
| `Math.round(-2.5)` | nearest, half up | -2 |
| `Math.trunc(-2.5)` | toward zero | -2 |

**Time complexity:** O(1). Four calls.

**Space complexity:** O(1) auxiliary: one small object of fixed size.

**Edge cases:** A whole number is unchanged by all four. For numbers between -1 and 0, such as `-0.4`, `Math.round` and `Math.trunc` return `-0`, a negative zero that prints as `0` but is not equal to `0` under `assert.equal`. The constraints keep the input away from that range.

**Additional test:** `roundingResults(-7.2)` gives `floor: -8` and the other three `-7` (also asserted in the code above).

### Solution 09: How Many Bits

```js
const assert = require('node:assert/strict');

function bitsNeeded(n) {
  let count = 0;
  do {
    count = count + 1;
    n = Math.floor(n / 2);
  } while (n > 0);
  return count;
}

assert.equal(bitsNeeded(37), 6);
assert.equal(bitsNeeded(8), 4);
assert.equal(bitsNeeded(0), 1); // edge case: zero is written with one digit
assert.equal(bitsNeeded(1), 1);
assert.equal(bitsNeeded(255), 8); // additional test: the largest 8-bit number
assert.equal(bitsNeeded(256), 9);
console.log('Solution 09: all tests passed');
```

**Approach:** Dividing by 2 and rounding down removes the last binary digit, exactly as `Math.floor(n / 10)` removes the last decimal digit. The number of halvings needed to reach 0 is the number of binary digits. A `do...while` makes the body run once even for `n = 0`, which is written with one digit.

**Dry run:** the call `bitsNeeded(37)`.

| Trip | `n` at the start | `count` after | `n` after the halving | `n > 0`? |
|---|---|---|---|---|
| 1 | 37 | 1 | 18 | true |
| 2 | 18 | 2 | 9 | true |
| 3 | 9 | 3 | 4 | true |
| 4 | 4 | 4 | 2 | true |
| 5 | 2 | 5 | 1 | true |
| 6 | 1 | 6 | 0 | false |

**Time complexity:** O(log n), where `n` is the argument: one trip per binary digit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` gives 1. Powers of two are boundaries: 255 needs 8 bits and 256 needs 9.

#### Improved approach: a logarithm

```js
const assert = require('node:assert/strict');

function bitsNeededByLog(n) {
  if (n === 0) {
    return 1;
  }
  return Math.floor(Math.log2(n)) + 1;
}

for (let n = 0; n <= 5000; n++) {
  let count = 0;
  let rest = n;
  do {
    count = count + 1;
    rest = Math.floor(rest / 2);
  } while (rest > 0);
  assert.equal(bitsNeededByLog(n), count);
}
assert.equal(bitsNeededByLog(1000000000), 30);
assert.equal(bitsNeededByLog(2 ** 30 - 1), 30);
console.log('Solution 09 (improved): all tests passed');
```

**Trade-offs:** `Math.log2(n)` is how many times you can halve `n`, so its floor plus one is the digit count. It runs in O(1), but it relies on floating-point logarithms. For the allowed inputs (up to a billion) it agrees with the loop, as the test shows. For huge numbers near 2^49 the logarithm of `2 ** 49 - 1` rounds up to 49 exactly and the answer would be off by one, so the loop is the safer version.

**Additional test:** `bitsNeeded(255)` returns `8` and `bitsNeeded(256)` returns `9` (also asserted in the code above).

### Solution 10: Binary Text to Number

```js
const assert = require('node:assert/strict');

function binaryTextToNumber(bits) {
  let value = 0;
  for (let index = 0; index < bits.length; index++) {
    value = value * 2 + Number(bits[index]);
  }
  return value;
}

assert.equal(binaryTextToNumber('100101'), 37);
assert.equal(binaryTextToNumber('0011'), 3);
assert.equal(binaryTextToNumber('1'), 1);
assert.equal(binaryTextToNumber('0'), 0); // edge case
assert.equal(binaryTextToNumber('11111111'), 255); // additional test: all ones
assert.equal(binaryTextToNumber('100101'), parseInt('100101', 2)); // the built-in as an answer key
console.log('Solution 10: all tests passed');
```

**Approach:** The value starts at 0. Reading a new digit on the right of a number is the same as doubling the number (every digit moves up one place) and adding the new digit, so `value * 2 + digit` handles each character in turn. `Number('1')` turns the character into a number; without it, `value * 2 + '1'` would join text instead of adding.

**Dry run:** the call `binaryTextToNumber('1101')`.

| Step | `index` | character | `value` after: `value * 2 + digit` |
|---|---|---|---|
| start | | | 0 |
| 1 | 0 | `'1'` | 0 * 2 + 1 = 1 |
| 2 | 1 | `'1'` | 1 * 2 + 1 = 3 |
| 3 | 2 | `'0'` | 3 * 2 + 0 = 6 |
| 4 | 3 | `'1'` | 6 * 2 + 1 = 13 |

The function returns 13.

**Time complexity:** O(d), where `d` is the length of the text: one step per character.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Leading zeros leave the value at 0 until the first 1. A single `'0'` returns 0. A text of 30 ones stays below 2^30 and is exact.

**Additional test:** `binaryTextToNumber('11111111')` returns `255` (also asserted in the code above).

### Solution 11: Decimal to Binary Text

```js
const assert = require('node:assert/strict');

function toBinaryText(n) {
  if (n === 0) {
    return '0';
  }
  let text = '';
  while (n > 0) {
    const digit = n % 2;
    text = digit + text; // the new digit goes in front
    n = Math.floor(n / 2);
  }
  return text;
}

assert.equal(toBinaryText(37), '100101');
assert.equal(toBinaryText(8), '1000');
assert.equal(toBinaryText(0), '0'); // edge case
assert.equal(toBinaryText(1), '1');
assert.equal(toBinaryText(1000000000), '111011100110101100101000000000'); // additional test: the largest allowed input
for (let n = 0; n <= 1000; n++) {
  assert.equal(toBinaryText(n), n.toString(2)); // the built-in as an answer key
}
console.log('Solution 11: all tests passed');
```

**Approach:** Halving with a remainder peels the binary digits from the right, like dividing by 10 does for decimal digits. The first digit produced is the **last** digit of the answer, so every new digit is joined on the left of the text. `digit + text` adds a number to a text, which joins them (the result is text). Zero never enters the loop, so it is answered first.

**Dry run:** the call `toBinaryText(13)`.

| Check | `n` | `n > 0`? | `digit` | `text` after | `n` after the halving |
|---|---|---|---|---|---|
| 1 | 13 | true | 1 | `'1'` | 6 |
| 2 | 6 | true | 0 | `'01'` | 3 |
| 3 | 3 | true | 1 | `'101'` | 1 |
| 4 | 1 | true | 1 | `'1101'` | 0 |
| 5 | 0 | false | (skipped) | `'1101'` | 0 |

**Time complexity:** O(log n), where `n` is the argument: one trip per binary digit.

**Space complexity:** O(log n) for the returned text; auxiliary space beyond the result is O(1).

**Edge cases:** `0` gives `'0'`, `1` gives `'1'`, and a power of two gives a 1 followed by zeros. Using `text + digit` returns the digits reversed (`'1011'` for 13).

**Additional test:** `toBinaryText(1000000000)` returns `'111011100110101100101000000000'` (also asserted in the code above).

### Solution 12: Fibonacci with Your Own Seeds

```js
const assert = require('node:assert/strict');

function seededTerm(first, second, position) {
  let current = first;
  let following = second;
  for (let move = 1; move < position; move++) {
    const next = current + following; // compute before overwriting
    current = following;
    following = next;
  }
  return current;
}

assert.equal(seededTerm(2, 1, 7), 18);
assert.equal(seededTerm(0, 1, 10), 34);
assert.equal(seededTerm(5, 8, 1), 5); // edge case: no moves
assert.equal(seededTerm(5, 8, 2), 8);
assert.equal(seededTerm(0, 1, 60), 956722026041); // additional test: Fibonacci number 59
console.log('Solution 12: all tests passed');
```

**Approach:** Two boxes hold two neighbouring terms: `current` is the term at the position being visited and `following` is the one after it. Each move computes their sum into a third box, moves `following` into `current`, and puts the sum into `following`. After `position - 1` moves, `current` is the term at `position`. Position 1 needs no moves and position 2 needs one.

**Dry run:** the call `seededTerm(2, 1, 7)`.

| Move | `current` before | `following` before | `next` | `current` after | `following` after |
|---|---|---|---|---|---|
| 1 | 2 | 1 | 3 | 1 | 3 |
| 2 | 1 | 3 | 4 | 3 | 4 |
| 3 | 3 | 4 | 7 | 4 | 7 |
| 4 | 4 | 7 | 11 | 7 | 11 |
| 5 | 7 | 11 | 18 | 11 | 18 |
| 6 | 11 | 18 | 29 | 18 | 29 |

After 6 moves `current` is 18.

**Time complexity:** O(position): one move per step.

**Space complexity:** O(1) auxiliary: three boxes, however large the position.

**Edge cases:** Positions 1 and 2 return the seeds themselves. Setting `current = following` before computing `next` would use the wrong value (Mistake 6 in the lesson). With seeds up to 100 and position 60 the terms stay below about 10^14, so they are safe integers.

**Additional test:** `seededTerm(0, 1, 60)` returns `956722026041` (also asserted in the code above).

### Solution 13: How Many Terms

```js
const assert = require('node:assert/strict');

function termCount(first, last, difference) {
  const steps = (last - first) / difference; // the gaps between terms
  return steps + 1; // one more term than gaps
}

assert.equal(termCount(3, 39, 4), 10);
assert.equal(termCount(10, 2, -2), 5);
assert.equal(termCount(7, 7, 5), 1); // edge case: a single term
assert.equal(termCount(-10, 10, 5), 5); // additional test: crossing zero

// Answer key: build the list and count it.
let counted = 0;
for (let term = 3; term <= 39; term = term + 4) {
  counted = counted + 1;
}
assert.equal(termCount(3, 39, 4), counted);
console.log('Solution 13: all tests passed');
```

**Approach:** The distance from `first` to `last` is `last - first`. Each step covers `difference`, so the number of steps is that distance divided by the step. A sequence with `s` steps has `s + 1` terms, because both ends count (a fence with 9 gaps has 10 posts). The division is exact because the constraints promise that `last` is reached.

**Dry run:** the call `termCount(3, 39, 4)`.

| Step | value |
|---|---|
| `last - first` | 36 |
| `steps = 36 / 4` | 9 |
| `steps + 1` | 10 |

**Time complexity:** O(1). Three operations. (Counting by a loop would be O(terms).)

**Space complexity:** O(1) auxiliary.

**Edge cases:** `first === last` gives 0 steps and 1 term. A negative difference works because `last - first` is negative as well, so the division is positive. Returning `steps` without the `+ 1` is the usual off-by-one error.

**Additional test:** `termCount(-10, 10, 5)` returns `5` (also asserted in the code above).

### Solution 14: Is It in the Sequence?

```js
const assert = require('node:assert/strict');

function isInArithmeticSequence(first, difference, target) {
  if (difference === 0) {
    return target === first;
  }
  const gap = target - first;
  const wholeSteps = gap % difference === 0;
  const forwards = gap / difference >= 0;
  return wholeSteps && forwards;
}

assert.equal(isInArithmeticSequence(3, 4, 39), true);
assert.equal(isInArithmeticSequence(3, 4, 40), false);
assert.equal(isInArithmeticSequence(3, 4, -1), false); // a whole number of steps, but before the start
assert.equal(isInArithmeticSequence(20, -5, 5), true);
assert.equal(isInArithmeticSequence(20, -5, 25), false);
assert.equal(isInArithmeticSequence(6, 0, 6), true); // edge case: difference 0
assert.equal(isInArithmeticSequence(6, 0, 7), false);
assert.equal(isInArithmeticSequence(3, 4, 3), true); // the first term itself
console.log('Solution 14: all tests passed');
```

**Approach:** A term is `first` plus a whole, non-negative number of steps. So the distance `gap = target - first` must be an exact multiple of `difference` (`gap % difference === 0`), and the number of steps `gap / difference` must be 0 or more. A difference of 0 would divide by zero, so it is handled first: only `first` itself is in the sequence.

**Dry run:** the call `isInArithmeticSequence(20, -5, 5)`.

| Step | value |
|---|---|
| `gap = 5 - 20` | -15 |
| `gap % -5` | 0 (an exact multiple) |
| `gap / -5` | 3 (not negative) |
| result | `true && true` is `true` |

**Time complexity:** O(1). A few operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `target === first` gives gap 0 and 0 steps, so it is a term. A gap that is a multiple but in the wrong direction (`-1` for `3, 4`) fails the `forwards` test. `%` can return `-0`, but `-0 === 0` is `true`, so the comparison still works.

**Additional test:** `isInArithmeticSequence(20, -5, 25)` returns `false` (also asserted in the code above).

### Solution 15: Fix the Series Sum

```js
const assert = require('node:assert/strict');

function arithmeticSeriesSum(first, last, count) {
  return (count * (first + last)) / 2;
}

assert.equal(arithmeticSeriesSum(5, 17, 5), 55);
assert.equal(arithmeticSeriesSum(2, 2, 1), 2); // edge case: one term
assert.equal(arithmeticSeriesSum(10, 4, 4), 28);

// Answer key: build each series by a loop and compare.
for (let first = -5; first <= 5; first++) {
  for (let difference = -3; difference <= 3; difference++) {
    for (let count = 1; count <= 8; count++) {
      let total = 0;
      let term = first;
      for (let i = 0; i < count; i++) {
        total = total + term;
        term = term + difference;
      }
      const last = first + (count - 1) * difference;
      assert.equal(arithmeticSeriesSum(first, last, count), total);
    }
  }
}
console.log('Solution 15: all tests passed');
```

**Approach:** In `count * first + last / 2`, JavaScript runs `*` and `/` before `+`, so the code computes `count * first` and `last / 2` separately and adds them. Gauss's pairing needs the first and last terms to be added **first**, then multiplied by the count and halved. Parentheses force that order: `count * (first + last)`. The outer pair of parentheses is not needed but makes the "multiply, then divide by 2" reading clear. The 616-case answer key at the bottom confirms the corrected formula against loops.

**Dry run:** the call `arithmeticSeriesSum(5, 17, 5)`.

| Step | broken code | fixed code |
|---|---|---|
| first part | `count * first` = 25 | `first + last` = 22 |
| second part | `last / 2` = 8.5 | `count * 22` = 110 |
| combine | 25 + 8.5 = 33.5 | 110 / 2 = 55 |

**Time complexity:** O(1). Four operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One term (`first === last`, `count` 1) gives `first`. A decreasing series works. The product `count * (first + last)` is always even for a true arithmetic series, so the division leaves no decimals.

**Additional test:** `arithmeticSeriesSum(10, 4, 4)` returns `28` (also asserted in the code above).

### Solution 16: Fix the Negative Remainder

```js
const assert = require('node:assert/strict');

function wrapIndex(index, length) {
  return ((index % length) + length) % length;
}

assert.equal(wrapIndex(7, 5), 2);
assert.equal(wrapIndex(-1, 5), 4);
assert.equal(wrapIndex(-6, 5), 4);
assert.equal(wrapIndex(-5, 5), 0); // edge case: a negative multiple gives a plain 0
assert.equal(wrapIndex(0, 1), 0); // a one-song playlist
assert.equal(wrapIndex(-1000000, 7), 6); // additional test: 1000000 is 142857 * 7 + 1

for (let index = -30; index <= 30; index++) {
  const result = wrapIndex(index, 7);
  assert.equal(result >= 0 && result < 7, true); // always inside the playlist
  assert.equal(wrapIndex(index + 7, 7), result); // one full turn changes nothing
}
console.log('Solution 16: all tests passed');
```

**Approach:** `index % length` lies between `-(length - 1)` and `length - 1`. Adding `length` moves every possible value into the range 1 to `2 * length - 1`, so it is never negative. The final `% length` brings values that were already correct (and had `length` added) back down. Two remainders and one addition give a result from 0 to `length - 1` for every `index`.

**Dry run:** the calls `wrapIndex(-6, 5)` and `wrapIndex(-1000000, 7)`.

| Step | `(-6, 5)` | `(-1000000, 7)` |
|---|---|---|
| `index % length` | -1 | -1 |
| `+ length` | 4 | 6 |
| `% length` | 4 | 6 |

Both plain remainders are negative (-6 is one step before a multiple of 5, and -1000000 one step before a multiple of 7), and the extra `+ length` and `% length` repair them.

**Time complexity:** O(1). Two remainders and one addition.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A negative multiple of `length` gives `index % length` equal to `-0`; adding `length` and taking `%` again gives a plain `0`. A length of 1 always gives 0.

**Additional test:** `wrapIndex(-1000000, 7)` returns `6` (also asserted in the code above).

### Solution 17: Perfect Square Check

```js
const assert = require('node:assert/strict');

function isPerfectSquare(n) {
  const root = Math.round(Math.sqrt(n));
  return root * root === n;
}

assert.equal(isPerfectSquare(49), true);
assert.equal(isPerfectSquare(50), false);
assert.equal(isPerfectSquare(0), true); // edge case
assert.equal(isPerfectSquare(1), true);
assert.equal(isPerfectSquare(1000000000000), true); // 1000000 * 1000000
assert.equal(isPerfectSquare(999999999999), false); // additional test: one below a square

// Answer key: a loop that counts squares up instead of using Math.sqrt.
let nextSquare = 0;
let step = 0;
for (let n = 0; n <= 2000; n++) {
  if (n > nextSquare) {
    step = step + 1;
    nextSquare = step * step;
  }
  assert.equal(isPerfectSquare(n), n === nextSquare);
}
console.log('Solution 17: all tests passed');
```

**Approach:** If `n` is a perfect square, its root is a whole number. `Math.sqrt` works with rounded decimals, so we take the **nearest** whole number to the root with `Math.round` and square it in whole numbers. If the square equals `n`, the root was whole. If not, `n` lies between two squares and is not a perfect square. This is safer than `Number.isInteger(Math.sqrt(n))`, which can be fooled for very large numbers.

**Dry run:** the calls `isPerfectSquare(49)` and `isPerfectSquare(50)`.

| Step | `n = 49` | `n = 50` |
|---|---|---|
| `Math.sqrt(n)` | 7 | 7.0710678... |
| `root = Math.round(...)` | 7 | 7 |
| `root * root` | 49 | 49 |
| equals `n`? | true | false (49 is not 50) |

**Time complexity:** O(1). One square root, one rounding, one multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 1 are squares. The largest allowed input has a root of 10^6, and `root * root` is 10^12, far below the safe limit. For `n` near 2^53 the multiplication could leave the safe range, which is why the constraint stops at 10^12.

**Additional test:** `isPerfectSquare(999999999999)` returns `false` (also asserted in the code above).

### Solution 18: Perfect Cube Check

```js
const assert = require('node:assert/strict');

function isPerfectCube(n) {
  const root = Math.round(Math.cbrt(n));
  return root ** 3 === n;
}

assert.equal(isPerfectCube(27), true);
assert.equal(isPerfectCube(-8), true);
assert.equal(isPerfectCube(28), false);
assert.equal(isPerfectCube(0), true); // edge case
assert.equal(isPerfectCube(-9), false);
assert.equal(isPerfectCube(1000000000000), true); // additional test: 10000 cubed
assert.equal(isPerfectCube(999999999999), false);

for (let root = -50; root <= 50; root++) {
  assert.equal(isPerfectCube(root ** 3), true); // every cube is recognised
}
console.log('Solution 18: all tests passed');
```

**Approach:** The same idea as Problem 17 with the cube root. `Math.cbrt` accepts negative numbers (`Math.cbrt(-8)` is `-2`), so no special case is needed for them. Round the root to the nearest whole number, cube it with `**`, and compare with `n`. If the cube of the rounded root is `n`, then `n` is a perfect cube.

**Dry run:** the calls `isPerfectCube(-8)` and `isPerfectCube(28)`.

| Step | `n = -8` | `n = 28` |
|---|---|---|
| `Math.cbrt(n)` | -2 | 3.0365889... |
| `root = Math.round(...)` | -2 | 3 |
| `root ** 3` | -8 | 27 |
| equals `n`? | true | false |

**Time complexity:** O(1). One cube root, one rounding, one power.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero is a cube (`0 ** 3`). Negative cubes are cubes of negative roots. Numbers just next to a cube (`28`, `-9`) round to the neighbouring root and fail the final comparison.

**Additional test:** `isPerfectCube(1000000000000)` returns `true` (also asserted in the code above).

### Solution 19: Byte to Hex

```js
const assert = require('node:assert/strict');

const DIGITS = '0123456789ABCDEF';

function byteToHex(value) {
  const sixteens = Math.floor(value / 16);
  const ones = value % 16;
  return DIGITS[sixteens] + DIGITS[ones];
}

assert.equal(byteToHex(255), 'FF');
assert.equal(byteToHex(10), '0A');
assert.equal(byteToHex(128), '80');
assert.equal(byteToHex(0), '00'); // edge case: both digits are zero
assert.equal(byteToHex(16), '10'); // additional test: the first value with a non-zero sixteens digit

for (let value = 0; value <= 255; value++) {
  // The built-in is only an answer key here.
  assert.equal(byteToHex(value), value.toString(16).padStart(2, '0').toUpperCase());
}
console.log('Solution 19: all tests passed');
```

**Approach:** Hexadecimal is base 16, so a byte is `sixteens * 16 + ones`, where both parts are from 0 to 15. `Math.floor(value / 16)` gives the first part and `value % 16` the second, the same two moves as for decimal digits. Each part is turned into a character by reading the lookup text `'0123456789ABCDEF'` at that position. Both lookups are defined, because a byte's sixteens part is at most 15, so the answer always has exactly two characters (a leading `'0'` appears naturally).

**Dry run:** the call `byteToHex(10)`.

| Step | value |
|---|---|
| `sixteens = Math.floor(10 / 16)` | 0 |
| `ones = 10 % 16` | 10 |
| `DIGITS[0]` | `'0'` |
| `DIGITS[10]` | `'A'` |
| result | `'0A'` |

**Time complexity:** O(1). Two lookups, a division and a remainder.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 gives `'00'`, 15 gives `'0F'`, 16 gives `'10'` and 255 gives `'FF'`. A value above 255 would make `sixteens` larger than 15 and `DIGITS[sixteens]` would be `undefined`, which is why the constraint exists.

**Additional test:** `byteToHex(16)` returns `'10'` (also asserted in the code above).

### Solution 20: Powers of Two by Doubling

```js
const assert = require('node:assert/strict');

function powersOfTwoUpTo(limit) {
  const powers = [];
  let power = 1;
  while (power <= limit) {
    powers.push(power);
    power = power * 2;
  }
  return powers;
}

assert.deepEqual(powersOfTwoUpTo(20), [1, 2, 4, 8, 16]);
assert.deepEqual(powersOfTwoUpTo(1), [1]);
assert.deepEqual(powersOfTwoUpTo(0), []); // edge case: nothing fits
assert.deepEqual(powersOfTwoUpTo(64), [1, 2, 4, 8, 16, 32, 64]); // additional test: the limit is itself a power
assert.equal(powersOfTwoUpTo(1000000000000).length, 40); // 2 ** 0 up to 2 ** 39
console.log('Solution 20: all tests passed');
```

**Approach:** A geometric sequence with first term 1 and ratio 2 is built by its step rule: start at 1, and each trip multiplies by 2. The `while` condition `power <= limit` stops as soon as a power is too big, and the check happens before each value is stored, so no power above the limit is ever added. Doubling is also the reason the array stays short: even a limit of a trillion needs only 40 values.

**Dry run:** the call `powersOfTwoUpTo(20)`.

| Check | `power` | `power <= 20`? | `powers` after | `power` after doubling |
|---|---|---|---|---|
| 1 | 1 | true | [1] | 2 |
| 2 | 2 | true | [1, 2] | 4 |
| 3 | 4 | true | [1, 2, 4] | 8 |
| 4 | 8 | true | [1, 2, 4, 8] | 16 |
| 5 | 16 | true | [1, 2, 4, 8, 16] | 32 |
| 6 | 32 | false | [1, 2, 4, 8, 16] | 32 |

**Time complexity:** O(log limit): the value doubles each trip, so the loop runs about `log2(limit)` times.

**Space complexity:** O(log limit) for the returned array; auxiliary space beyond the result is O(1).

**Edge cases:** A limit of 0 gives an empty array, a limit of 1 gives `[1]`, and a limit that is exactly a power of two includes it (`<=`, not `<`).

**Additional test:** `powersOfTwoUpTo(64)` ends with `64` (also asserted in the code above).

### Solution 21: Squares from Odd Numbers

```js
const assert = require('node:assert/strict');

function squareByAdding(n) {
  let total = 0;
  let odd = 1;
  for (let count = 0; count < n; count++) {
    total = total + odd;
    odd = odd + 2; // the next odd number
  }
  return total;
}

assert.equal(squareByAdding(4), 16);
assert.equal(squareByAdding(9), 81);
assert.equal(squareByAdding(0), 0); // edge case: nothing to add
assert.equal(squareByAdding(1), 1);
assert.equal(squareByAdding(10000), 100000000); // additional test: the largest allowed input

for (let n = 0; n <= 200; n++) {
  assert.equal(squareByAdding(n), n * n); // the pattern holds for every n tried
}
console.log('Solution 21: all tests passed');
```

**Approach:** The odd numbers 1, 3, 5, ... differ by 2, so one box `odd` that grows by 2 produces all of them. A second box `total` collects them. After `n` additions the total equals `n * n`, because going from `n - 1` squared to `n` squared adds an L-shaped border of `2n - 1` dots, which is exactly the `n`-th odd number. The loop at the bottom is the evidence: it compares the result with `n * n` for 201 values.

**Dry run:** the call `squareByAdding(4)`.

| Trip | `total` before | `odd` before | `total` after | `odd` after |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 3 |
| 2 | 1 | 3 | 4 | 5 |
| 3 | 4 | 5 | 9 | 7 |
| 4 | 9 | 7 | 16 | 9 |

**Time complexity:** O(n), where `n` is the argument: one addition of an odd number per trip. The formula `n * n` is O(1), which is the point: the pattern turns a loop into one multiplication.

**Space complexity:** O(1) auxiliary: `total`, `odd` and `count`.

**Edge cases:** `n = 0` runs zero trips and returns 0. The largest input adds 10000 numbers and gives 100 million, well inside the safe range.

**Additional test:** `squareByAdding(10000)` returns `100000000` (also asserted in the code above).

### Solution 22: Sum of Cubes Without a Loop

```js
const assert = require('node:assert/strict');

function sumOfCubesFormula(n) {
  const triangular = (n * (n + 1)) / 2;
  return triangular ** 2;
}

assert.equal(sumOfCubesFormula(3), 36);
assert.equal(sumOfCubesFormula(5), 225);
assert.equal(sumOfCubesFormula(0), 0); // edge case: no cubes to add
assert.equal(sumOfCubesFormula(1), 1);

// Answer key: a loop that adds the cubes one by one.
let total = 0;
for (let n = 1; n <= 100; n++) {
  total = total + n ** 3;
  assert.equal(sumOfCubesFormula(n), total);
}
assert.equal(sumOfCubesFormula(10000), 2500500025000000); // additional test: the largest allowed input
console.log('Solution 22: all tests passed');
```

**Approach:** The table 1, 9, 36, 100, 225 matches 1², 3², 6², 10², 15²: the squares of the triangular numbers 1, 3, 6, 10, 15. So the sum of the first `n` cubes is `T(n) * T(n)` with `T(n) = n * (n + 1) / 2`. A pattern spotted from a table is only a guess, so the loop at the bottom checks it for 100 values of `n`. (The pattern is a proven fact, but the habit of testing is what matters.)

**Dry run:** the call `sumOfCubesFormula(5)`.

| Step | value |
|---|---|
| `n * (n + 1)` | 5 * 6 = 30 |
| `triangular = 30 / 2` | 15 |
| `triangular ** 2` | 225 |
| loop answer key | 1 + 8 + 27 + 64 + 125 = 225 |

**Time complexity:** O(1): a handful of operations. The loop version is O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` gives 0. At `n = 10000` the triangular number is 50005000 and its square is about 2.5 * 10^15, still below 9.007 * 10^15, so the answer is exact. For much larger `n` the square would leave the safe range.

**Additional test:** `sumOfCubesFormula(10000)` returns `2500500025000000` (also asserted in the code above).

### Solution 23: Geometric Sum by Formula

```js
const assert = require('node:assert/strict');

function geometricSum(first, ratio, count) {
  if (ratio === 1) {
    return first * count; // every term is the same, and the formula would divide by 0
  }
  const sum = (first * (ratio ** count - 1)) / (ratio - 1);
  return sum === 0 ? 0 : sum; // a zero divided by a negative ratio - 1 would be -0
}

assert.equal(geometricSum(1, 2, 8), 255);
assert.equal(geometricSum(2, 3, 5), 242);
assert.equal(geometricSum(5, 1, 4), 20); // edge case: ratio 1
assert.equal(geometricSum(1, -2, 4), -5);
assert.equal(geometricSum(3, 0, 5), 3); // additional test: after the first term every term is 0
assert.equal(geometricSum(1, -1, 4), 0); // terms cancel in pairs: a plain 0, not -0
assert.equal(geometricSum(0, -3, 6), 0); // a first term of 0 makes every term 0

// Answer key: add the terms one by one.
for (let first = -3; first <= 3; first++) {
  for (const ratio of [-3, -2, -1, 0, 1, 2, 3, 5]) {
    let total = 0;
    let term = first;
    for (let count = 1; count <= 10; count++) {
      total = total + term;
      term = term * ratio;
      assert.equal(geometricSum(first, ratio, count), total);
    }
  }
}
console.log('Solution 23: all tests passed');
```

**Approach:** Multiply the series by `ratio` and subtract the original: almost every term cancels, leaving `first * (ratio ** count - 1)` on one side and `ratio - 1` on the other. That gives the formula. It divides by `ratio - 1`, which is 0 when `ratio` is 1, so that case is answered first with `first * count`. The product is computed before the division, so the division is exact for whole numbers (the top is a multiple of `ratio - 1`).

**Dry run:** the call `geometricSum(2, 3, 5)`.

| Step | value |
|---|---|
| `ratio === 1`? | false |
| `ratio ** count` | 3 ** 5 = 243 |
| `243 - 1` | 242 |
| `first * 242` | 484 |
| `ratio - 1` | 2 |
| `sum = 484 / 2` | 242 |
| `sum === 0`? | false, so return 242 |

A loop gives the same: 2 + 6 + 18 + 54 + 162 = 242.

**Time complexity:** O(1): one power and a few operations. The loop version is O(count).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Ratio 1 is the special case. Ratio 0 works (`0 ** count` is 0, so the sum is `first`). Ratio -1 with an even count, or a first term of 0, gives `0` divided by `-2`, which is `-0`. A negative zero prints as `0` but fails `assert.equal`, so the last line of the function turns it into a plain `0`.

**Additional test:** `geometricSum(3, 0, 5)` returns `3` (also asserted in the code above).

### Solution 24: Triangular Number Check

```js
const assert = require('node:assert/strict');

function isTriangularNumber(n) {
  let total = 0;
  let step = 0;
  while (total < n) {
    step = step + 1;
    total = total + step;
  }
  return total === n;
}

assert.equal(isTriangularNumber(10), true);
assert.equal(isTriangularNumber(11), false);
assert.equal(isTriangularNumber(1), true); // edge case: the smallest input
assert.equal(isTriangularNumber(2), false);
assert.equal(isTriangularNumber(999961560), true); // additional test: the 44720th triangular number
assert.equal(isTriangularNumber(999961561), false);
console.log('Solution 24: all tests passed');
```

**Approach:** The running totals 1, 3, 6, 10, 15 increase, so once the total reaches or passes `n` there is no reason to continue. If it stopped **on** `n`, then `n` is triangular. If it jumped past `n`, no later total can be `n` and no earlier total was. A `while (total < n)` loop expresses exactly that.

**Dry run:** the calls `isTriangularNumber(10)` and `isTriangularNumber(11)`.

| Check | `step` after | `total` after | `total < 10`? (before this step) |
|---|---|---|---|
| 1 | 1 | 1 | true |
| 2 | 2 | 3 | true |
| 3 | 3 | 6 | true |
| 4 | 4 | 10 | true |
| 5 | | | false (stop) |

The loop stops with `total = 10`, so `10` is triangular. For 11, the same four steps leave `total = 10 < 11`, a fifth step makes `total = 15`, and `15 === 11` is `false`.

**Time complexity:** O(sqrt n), where `n` is the argument: the `k`-th total is about `k * k / 2`, so the loop runs about `sqrt(2n)` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `1` is triangular (one step). `2` jumps from 1 to 3 and fails. At the largest input the loop runs about 44721 times, which is instant.

#### Improved approach: a perfect-square test

```js
const assert = require('node:assert/strict');

function isPerfectSquare(n) {
  const root = Math.round(Math.sqrt(n));
  return root * root === n;
}

function isTriangularBySquare(n) {
  return isPerfectSquare(8 * n + 1);
}

function isTriangularByLoop(n) {
  let total = 0;
  let step = 0;
  while (total < n) {
    step = step + 1;
    total = total + step;
  }
  return total === n;
}

for (let n = 1; n <= 20000; n++) {
  assert.equal(isTriangularBySquare(n), isTriangularByLoop(n));
}
assert.equal(isTriangularBySquare(999961560), true);
assert.equal(isTriangularBySquare(999961561), false);
console.log('Solution 24 (improved): all tests passed');
```

**Trade-offs:** The number `n` is triangular exactly when `8 * n + 1` is a perfect square (for `n = 10`, `81 = 9 * 9`). The test is O(1) instead of O(sqrt n), but the reason it works needs algebra, so the loop is the version to trust first, and the test above checks the shortcut against it for 20000 values.

**Additional test:** `isTriangularNumber(999961560)` returns `true` (also asserted in the code above).

### Solution 25: Staircase Coins

```js
const assert = require('node:assert/strict');

function completeRows(coins) {
  let rows = 0;
  let remaining = coins;
  while (remaining >= rows + 1) {
    rows = rows + 1;
    remaining = remaining - rows; // pay for the new row
  }
  return rows;
}

assert.equal(completeRows(5), 2);
assert.equal(completeRows(8), 3);
assert.equal(completeRows(0), 0); // edge case: no coins
assert.equal(completeRows(1), 1);
assert.equal(completeRows(6), 3); // exactly enough for three rows
assert.equal(completeRows(1000000000), 44720); // additional test: the largest allowed input
console.log('Solution 25: all tests passed');
```

**Approach:** Keep the coins `remaining` and the rows built so far. The next row would be number `rows + 1` and cost that many coins. While the remaining coins can pay for it, build it: increase `rows`, then subtract its size. When the next row is too expensive, stop: the rows built are the complete ones.

**Dry run:** the call `completeRows(8)`.

| Check | `rows` | `remaining` | `remaining >= rows + 1`? | after the body: `rows`, `remaining` |
|---|---|---|---|---|
| 1 | 0 | 8 | 8 >= 1, true | 1, 7 |
| 2 | 1 | 7 | 7 >= 2, true | 2, 5 |
| 3 | 2 | 5 | 5 >= 3, true | 3, 2 |
| 4 | 3 | 2 | 2 >= 4, false | stop |

**Time complexity:** O(sqrt n), where `n` is `coins`: a staircase of `r` rows needs about `r * r / 2` coins, so there are about `sqrt(2n)` rows.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 coins gives 0 rows, 1 coin gives 1, and exactly 6 coins builds three rows with nothing left over.

#### Improved approach: a closed form

```js
const assert = require('node:assert/strict');

function completeRowsFormula(coins) {
  // rows * (rows + 1) / 2 <= coins  gives  rows <= (sqrt(8 * coins + 1) - 1) / 2
  return Math.floor((Math.sqrt(8 * coins + 1) - 1) / 2);
}

function completeRowsLoop(coins) {
  let rows = 0;
  let remaining = coins;
  while (remaining >= rows + 1) {
    rows = rows + 1;
    remaining = remaining - rows;
  }
  return rows;
}

for (let coins = 0; coins <= 100000; coins++) {
  assert.equal(completeRowsFormula(coins), completeRowsLoop(coins));
}
assert.equal(completeRowsFormula(1000000000), 44720);
assert.equal(completeRowsFormula(999961559), 44719); // one coin short of 44720 rows
console.log('Solution 25 (improved): all tests passed');
```

**Trade-offs:** `rows` complete rows need `rows * (rows + 1) / 2` coins, and solving that inequality for `rows` gives the square-root formula, which is O(1). It depends on floating-point `Math.sqrt` being accurate near whole numbers; the test compares it with the loop for 100001 values and at the boundary near a billion. The loop needs no such check, so write it first.

**Additional test:** `completeRows(1000000000)` returns `44720` (also asserted in the code above).

### Solution 26: Square Root by Counting Up

```js
const assert = require('node:assert/strict');

function integerSquareRoot(n) {
  let root = 0;
  while ((root + 1) * (root + 1) <= n) {
    root = root + 1;
  }
  return root;
}

assert.equal(integerSquareRoot(17), 4);
assert.equal(integerSquareRoot(16), 4);
assert.equal(integerSquareRoot(0), 0); // edge case
assert.equal(integerSquareRoot(99), 9);
assert.equal(integerSquareRoot(10000000000), 100000); // additional test: the largest allowed input

for (let n = 0; n <= 5000; n++) {
  assert.equal(integerSquareRoot(n), Math.floor(Math.sqrt(n))); // Math.sqrt as an answer key
}
console.log('Solution 26: all tests passed');
```

**Approach:** Start at root 0 and ask whether the **next** candidate still fits: is `(root + 1) * (root + 1)` at most `n`? If so, move up. The loop stops at the first root whose successor is too big, which is the largest root that fits. Testing the next square rather than the current one means the loop never overshoots, so no step back is needed.

**Dry run:** the call `integerSquareRoot(17)`.

| Check | `root` | `(root + 1) * (root + 1)` | `<= 17`? | `root` after |
|---|---|---|---|---|
| 1 | 0 | 1 | true | 1 |
| 2 | 1 | 4 | true | 2 |
| 3 | 2 | 9 | true | 3 |
| 4 | 3 | 16 | true | 4 |
| 5 | 4 | 25 | false | 4 |

**Time complexity:** O(sqrt n), where `n` is the argument: one trip per candidate up to the root.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` gives 0 because `1 * 1` already exceeds 0. A perfect square gives its exact root. With `n` up to 10^10, `(root + 1) * (root + 1)` never exceeds about 10^10, which is a safe integer.

**Additional test:** `integerSquareRoot(10000000000)` returns `100000` (also asserted in the code above).

### Solution 27: Parse Text in Any Base

```js
const assert = require('node:assert/strict');

const DIGITS = '0123456789ABCDEF';

function parseInBase(text, base) {
  if (text.length === 0) {
    return -1;
  }
  let value = 0;
  for (let index = 0; index < text.length; index++) {
    const digit = DIGITS.indexOf(text[index].toUpperCase());
    if (digit === -1 || digit >= base) {
      return -1; // not a digit of this base
    }
    value = value * base + digit;
  }
  return value;
}

assert.equal(parseInBase('100101', 2), 37);
assert.equal(parseInBase('ff', 16), 255);
assert.equal(parseInBase('12', 2), -1);
assert.equal(parseInBase('', 10), -1); // edge case: empty text
assert.equal(parseInBase('0', 2), 0);
assert.equal(parseInBase('7Z', 16), -1);
assert.equal(parseInBase('FFFFFFFFFFFF', 16), 281474976710655); // additional test: twelve digits
assert.equal(parseInBase('1A', 11), 21);
console.log('Solution 27: all tests passed');
```

**Approach:** Each character is looked up in the digit text, and its position is its value (`'B'` sits at position 11). A character is valid only if it is found (`digit !== -1`) and is smaller than the base. Valid digits feed the calculator-display rule: shift the value one place (`value * base`) and add the digit. The empty text is rejected first, because it has no digits to read.

**Dry run:** the call `parseInBase('1A', 11)`.

| Step | `index` | character | `digit` | valid? | `value` after |
|---|---|---|---|---|---|
| start | | | | | 0 |
| 1 | 0 | `'1'` | 1 | yes (1 < 11) | 0 * 11 + 1 = 1 |
| 2 | 1 | `'A'` | 10 | yes (10 < 11) | 1 * 11 + 10 = 21 |

The function returns 21.

**Time complexity:** O(d), where `d` is the length of the text: one lookup and one multiply-add per character (the lookup searches a 16-character text, which is a fixed cost).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty text, a letter beyond `F`, a punctuation mark, and a digit that is too big for the base (`'2'` in base 2, `'A'` in base 10) all return -1. Lower-case letters are accepted through `toUpperCase()`. Twelve hex digits give at most 2^48, which is safe.

**Additional test:** `parseInBase('FFFFFFFFFFFF', 16)` returns `281474976710655` (also asserted in the code above).

### Solution 28: Number to Any Base Text

```js
const assert = require('node:assert/strict');

const DIGITS = '0123456789ABCDEF';

function toBaseText(n, base) {
  if (n === 0) {
    return '0';
  }
  let text = '';
  while (n > 0) {
    text = DIGITS[n % base] + text; // the new digit goes in front
    n = Math.floor(n / base);
  }
  return text;
}

assert.equal(toBaseText(255, 16), 'FF');
assert.equal(toBaseText(10, 2), '1010');
assert.equal(toBaseText(64, 8), '100');
assert.equal(toBaseText(0, 7), '0'); // edge case
assert.equal(toBaseText(1000000000000, 16), 'E8D4A51000'); // additional test: the largest allowed input

for (let base = 2; base <= 16; base++) {
  for (let n = 0; n <= 300; n++) {
    // The built-ins are only an answer key here.
    assert.equal(toBaseText(n, base), n.toString(base).toUpperCase());
    assert.equal(parseInt(toBaseText(n, base), base), n);
  }
}
console.log('Solution 28: all tests passed');
```

**Approach:** The digit-peeling loop works in any base: `n % base` is the last digit in that base, and `Math.floor(n / base)` drops it. The remainders arrive from the right, so each new digit is joined on the **left** of the text. The remainder is always from 0 to `base - 1`, so it is a valid position in the lookup text. Zero never enters the loop and is answered first.

**Dry run:** the call `toBaseText(255, 16)`.

| Check | `n` | `n > 0`? | `n % 16` | `text` after | `n` after |
|---|---|---|---|---|---|
| 1 | 255 | true | 15 | `'F'` | 15 |
| 2 | 15 | true | 15 | `'FF'` | 0 |
| 3 | 0 | false | (skipped) | `'FF'` | 0 |

**Time complexity:** O(log n) for a fixed base, where `n` is the argument: one trip per digit, about `log base (n)`.

**Space complexity:** O(log n) for the returned text; auxiliary space beyond the result is O(1).

**Edge cases:** Zero gives `'0'`. A number that is a power of the base gives a 1 followed by zeros (`64` in base 8 is `'100'`). The test loop covers every base from 2 to 16.

**Additional test:** `toBaseText(1000000000000, 16)` returns `'E8D4A51000'` (also asserted in the code above).

### Solution 29: Last Digit of a Power

```js
const assert = require('node:assert/strict');

function lastDigitOfPower(base, exponent) {
  const baseDigit = base % 10;
  let digit = 1; // the last digit of base ** 0
  for (let step = 0; step < exponent; step++) {
    digit = (digit * baseDigit) % 10;
  }
  return digit;
}

assert.equal(lastDigitOfPower(2, 10), 4);
assert.equal(lastDigitOfPower(7, 200), 1);
assert.equal(lastDigitOfPower(5, 0), 1); // edge case: any base to the power 0
assert.equal(lastDigitOfPower(10, 3), 0);
assert.equal(lastDigitOfPower(999999, 1000000), 1); // additional test: 9 to an even power ends in 1

for (let base = 0; base <= 9; base++) {
  for (let exponent = 0; exponent <= 15; exponent++) {
    assert.equal(lastDigitOfPower(base, exponent), (base ** exponent) % 10); // small enough to compute exactly
  }
}
console.log('Solution 29: all tests passed');
```

**Approach:** The last digit of a product depends only on the last digits of the factors, so we may reduce after every multiplication: `(a * b) % 10 = ((a % 10) * (b % 10)) % 10`. Start with the last digit of `base ** 0`, which is 1, and multiply by the base's last digit `exponent` times, keeping only the remainder. The running `digit` never exceeds 9, so the product `digit * baseDigit` never exceeds 81.

**Dry run:** the call `lastDigitOfPower(7, 5)` (7 to the 5th is 16807).

| Step | `digit` before | `digit * 7` | `digit` after `% 10` |
|---|---|---|---|
| 1 | 1 | 7 | 7 |
| 2 | 7 | 49 | 9 |
| 3 | 9 | 63 | 3 |
| 4 | 3 | 21 | 1 |
| 5 | 1 | 7 | 7 |

The function returns 7, the last digit of 16807.

**Time complexity:** O(exponent): one multiplication and remainder per step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exponent 0 returns 1, even for base 0 (the loop runs no steps). A base ending in 0 gives 0 for every exponent of 1 or more. A base ending in 5 always gives 5. The reduction also keeps all numbers small, whereas `999999 ** 1000000` is far beyond the safe range.

#### Improved approach: use the cycle

```js
const assert = require('node:assert/strict');

function lastDigitOfPowerByCycle(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  // Last digits repeat with period 4 for exponents 1, 2, 3, ...
  const shortExponent = ((exponent - 1) % 4) + 1;
  let digit = 1;
  for (let step = 0; step < shortExponent; step++) {
    digit = (digit * (base % 10)) % 10;
  }
  return digit;
}

function lastDigitOfPowerByLoop(base, exponent) {
  let digit = 1;
  for (let step = 0; step < exponent; step++) {
    digit = (digit * (base % 10)) % 10;
  }
  return digit;
}

for (let base = 0; base <= 30; base++) {
  for (let exponent = 0; exponent <= 200; exponent++) {
    assert.equal(lastDigitOfPowerByCycle(base, exponent), lastDigitOfPowerByLoop(base, exponent));
  }
}
assert.equal(lastDigitOfPowerByCycle(7, 200), 1);
console.log('Solution 29 (improved): all tests passed');
```

**Trade-offs:** For every whole number, the last digits of its powers 1, 2, 3, ... repeat with a period that divides 4 (7 gives 7, 9, 3, 1, 7, ...). So at most four multiplications are needed whatever the exponent, and the cost drops from O(exponent) to O(1). The cycle fact is easy to explore with a table but harder to prove, so the test checks it against the plain loop for 31 bases and 201 exponents.

**Additional test:** `lastDigitOfPower(999999, 1000000)` returns `1` (also asserted in the code above).

### Solution 30: Weekday After N Days

```js
const assert = require('node:assert/strict');

function weekdayAfter(startDay, days) {
  const DAY_NAMES = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  const startPosition = DAY_NAMES.indexOf(startDay);
  const position = (((startPosition + days) % 7) + 7) % 7;
  return DAY_NAMES[position];
}

assert.equal(weekdayAfter('Fri', 10), 'Mon');
assert.equal(weekdayAfter('Mon', -1), 'Sun');
assert.equal(weekdayAfter('Sat', 14), 'Sat');
assert.equal(weekdayAfter('Sun', -8), 'Sat');
assert.equal(weekdayAfter('Wed', 0), 'Wed'); // edge case: no days
assert.equal(weekdayAfter('Tue', -1000000), 'Mon'); // additional test: -1000000 % 7 is -6, so Tuesday (2) moves to position 1
console.log('Solution 30: all tests passed');
```

**Approach:** Number the days 0 to 6 using their place in the array. Moving `days` days changes the position by `days`, and the week repeats every 7, so the new position is the sum wrapped with `% 7`. A plain `%` can return a negative number when the sum is negative, so the position is wrapped twice: `((x % 7) + 7) % 7`, always giving 0 to 6.

**Dry run:** the call `weekdayAfter('Sun', -8)`.

| Step | value |
|---|---|
| `startPosition` | 0 (`'Sun'`) |
| `startPosition + days` | -8 |
| `-8 % 7` | -1 |
| `-1 + 7` | 6 |
| `6 % 7` | 6 |
| `DAY_NAMES[6]` | `'Sat'` |

**Time complexity:** O(1). One search in an array of fixed length 7 and a few operations.

**Space complexity:** O(1) auxiliary: the array always has 7 names.

**Edge cases:** A multiple of 7 returns the same day. Negative days wrap backwards through Sunday to Saturday. A million days is just 1 remainder step. If `startDay` were not a valid name, `indexOf` would return -1 and the answer would be wrong; the constraints rule that out.

**Additional test:** `weekdayAfter('Tue', -1000000)` returns `'Mon'` (also asserted in the code above).

### Solution 31: Nearly Equal Numbers

```js
const assert = require('node:assert/strict');

function isNearlyEqual(a, b) {
  const scale = Math.max(1, Math.abs(a), Math.abs(b));
  return Math.abs(a - b) <= 1e-9 * scale;
}

assert.equal(isNearlyEqual(0.1 + 0.2, 0.3), true);
assert.equal(isNearlyEqual(1000, 1001), false);
assert.equal(isNearlyEqual(1e15, 1e15 + 0.25), true); // additional test: neighbouring stored numbers near 10^15
assert.equal(isNearlyEqual(0, 0), true); // edge case
assert.equal(isNearlyEqual(0, 0.001), false);
assert.equal(isNearlyEqual(-0.1 - 0.2, -0.3), true);

// A fixed tolerance would get the large pair wrong:
assert.equal(Math.abs(1e15 - (1e15 + 0.25)) <= 1e-9, false);
console.log('Solution 31: all tests passed');
```

**Approach:** The difference of two nearly equal numbers is a tiny error, but "tiny" depends on how big the numbers are: an error of 0.25 is enormous next to 1 and invisible next to 10^15. So the allowed error is `1e-9` times a scale, the larger of 1 and the two absolute values. The `1` in `Math.max` stops the tolerance from collapsing to nothing when both numbers are near 0. `Math.abs` makes the comparison work whichever number is larger.

**Dry run:** the calls `isNearlyEqual(0.1 + 0.2, 0.3)` and `isNearlyEqual(1000, 1001)`.

| Step | first call | second call |
|---|---|---|
| `Math.abs(a - b)` | about 5.6e-17 | 1 |
| `scale` | `max(1, 0.3, 0.3)` = 1 | `max(1, 1000, 1001)` = 1001 |
| allowed: `1e-9 * scale` | 1e-9 | 0.000001001 |
| difference <= allowed? | true | false |

**Time complexity:** O(1). A few operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` and `0` are equal (difference 0). Two numbers that differ by 0.001 near 0 are not nearly equal. The relative tolerance of 1e-9 is a choice; real programs pick it to suit their data.

**Additional test:** `isNearlyEqual(1e15, 1e15 + 0.25)` returns `true` (also asserted in the code above).

### Solution 32: Prices in Cents

```js
const assert = require('node:assert/strict');

function totalInCents(prices) {
  let total = 0;
  for (const price of prices) {
    total = total + Math.round(price * 100);
  }
  return total;
}

assert.equal(totalInCents([19.99, 5.01]), 2500);
assert.equal(totalInCents([0.1, 0.2]), 30);
assert.equal(totalInCents([0.07, 0.07, 0.07]), 21);
assert.equal(totalInCents([]), 0); // edge case: no prices
assert.equal(totalInCents([19.99]), 1999); // additional test: 19.99 * 100 is 1998.9999999999998 before rounding

// The tempting shortcut is wrong:
assert.notEqual((0.07 + 0.07 + 0.07) * 100, 21);
console.log('Solution 32: all tests passed');
```

**Approach:** Whole numbers are exact in JavaScript, decimals are not. Each price is turned into cents the moment it is read, and `Math.round` removes the tiny error (`1998.9999999999998` becomes `1999`). All the adding then happens with whole numbers, so no further error can creep in. Rounding **each price** matters: adding the decimals first and rounding the total can drift when there are many prices.

**Dry run:** the call `totalInCents([0.07, 0.07, 0.07])`.

| Step | `price` | `price * 100` | `Math.round(...)` | `total` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0.07 | 7.000000000000001 | 7 | 7 |
| 2 | 0.07 | 7.000000000000001 | 7 | 14 |
| 3 | 0.07 | 7.000000000000001 | 7 | 21 |

**Time complexity:** O(p), where `p` is the number of prices: one multiplication and rounding each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. A price with more than two decimal places would be rounded to the nearest cent, which the constraints exclude. The total stays far below 2^53 for 1000 prices of at most 100000 dollars (10^10 cents each).

**Additional test:** `totalInCents([19.99])` returns `1999` (also asserted in the code above).

### Solution 33: Fibonacci Up to a Limit

```js
const assert = require('node:assert/strict');

function fibonacciUpTo(limit) {
  const terms = [];
  let previous = 0;
  let current = 1;
  while (previous <= limit) {
    terms.push(previous);
    const next = previous + current;
    previous = current;
    current = next;
  }
  return terms;
}

assert.deepEqual(fibonacciUpTo(10), [0, 1, 1, 2, 3, 5, 8]);
assert.deepEqual(fibonacciUpTo(0), [0]); // edge case
assert.deepEqual(fibonacciUpTo(1), [0, 1, 1]);
assert.deepEqual(fibonacciUpTo(2), [0, 1, 1, 2]);
const biggest = fibonacciUpTo(1000000000000000); // additional test: the largest allowed limit
assert.equal(biggest.length, 74);
assert.equal(biggest[73], 806515533049393);
console.log('Solution 33: all tests passed');
```

**Approach:** The loop condition looks at `previous`, the term that is about to be stored. While it fits under the limit, store it and move the pair forward (compute `next` first, then slide). The first term that exceeds the limit ends the loop and is never stored. Fibonacci numbers grow quickly (about 1.6 times each step), so even a limit of 10^15 gives only 74 terms.

**Dry run:** the call `fibonacciUpTo(10)`.

| Check | `previous` | `previous <= 10`? | `terms` after | `current` after the move |
|---|---|---|---|---|
| 1 | 0 | true | [0] | 1 |
| 2 | 1 | true | [0, 1] | 2 |
| 3 | 1 | true | [0, 1, 1] | 3 |
| 4 | 2 | true | [0, 1, 1, 2] | 5 |
| 5 | 3 | true | [0, 1, 1, 2, 3] | 8 |
| 6 | 5 | true | [0, 1, 1, 2, 3, 5] | 13 |
| 7 | 8 | true | [0, 1, 1, 2, 3, 5, 8] | 21 |
| 8 | 13 | false | stop | |

**Time complexity:** O(log limit): the terms grow geometrically, so the number of trips is about `log(limit)` divided by `log(1.618)`.

**Space complexity:** O(log limit) for the returned array; auxiliary space beyond the result is O(1).

**Edge cases:** Limit 0 gives `[0]` and limit 1 gives `[0, 1, 1]` (the value 1 appears twice, as terms 2 and 3). At the largest limit the loop computes one term past it (about 1.3 * 10^15), still a safe integer.

**Additional test:** `fibonacciUpTo(1000000000000000)` has 74 terms and ends with `806515533049393` (also asserted in the code above).

### Solution 34: Arithmetic, Geometric or Neither

```js
const assert = require('node:assert/strict');

function classifySequence(numbers) {
  const difference = numbers[1] - numbers[0];
  let isArithmetic = true;
  let isGeometric = true;
  for (let index = 1; index < numbers.length - 1; index++) {
    const before = numbers[index - 1];
    const here = numbers[index];
    const after = numbers[index + 1];
    if (after - here !== difference) {
      isArithmetic = false;
    }
    if (here * here !== before * after) {
      isGeometric = false;
    }
  }
  if (isArithmetic && isGeometric) {
    return 'both';
  }
  if (isArithmetic) {
    return 'arithmetic';
  }
  if (isGeometric) {
    return 'geometric';
  }
  return 'neither';
}

assert.equal(classifySequence([3, 7, 11, 15]), 'arithmetic');
assert.equal(classifySequence([2, 6, 18, 54]), 'geometric');
assert.equal(classifySequence([5, 5, 5]), 'both'); // edge case: a constant sequence is both
assert.equal(classifySequence([1, 2, 4, 7]), 'neither');
assert.equal(classifySequence([1, -1, 1, -1]), 'geometric'); // additional test: ratio -1
assert.equal(classifySequence([10, 7, 4, 1]), 'arithmetic');
assert.equal(classifySequence([1, 2, 3]), 'arithmetic');
console.log('Solution 34: all tests passed');
```

**Approach:** Two flags start as `true`, and each neighbouring triple `before, here, after` may switch them off. A sequence is arithmetic when every step equals the first step. It is geometric when the ratio from one term to the next never changes, which for non-zero whole numbers is the same as `here * here === before * after` (the cross-multiplied form of `here / before === after / here`). Cross-multiplying avoids division, so no decimal errors can appear. At the end the two flags give one of four answers.

**Dry run:** the call `classifySequence([2, 6, 18, 54])`. The first step `difference` is 4.

| `index` | `before` | `here` | `after` | `after - here` equals 4? | `here * here` | `before * after` | equal? |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 6 | 18 | 12, no: `isArithmetic = false` | 36 | 36 | yes |
| 2 | 6 | 18 | 54 | 36, no | 324 | 324 | yes |

`isArithmetic` is `false` and `isGeometric` is still `true`, so the answer is `'geometric'`.

**Time complexity:** O(n), where `n` is the array length: one pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A constant sequence has difference 0 and ratio 1, so it is both. Negative ratios work (`1, -1, 1, -1`). Zeros are excluded because `0, 0, 5` would pass the cross-multiplication test without being a geometric sequence. An early exit is possible once both flags are `false`, but the simple loop is clear enough.

**Additional test:** `classifySequence([1, -1, 1, -1])` returns `'geometric'` (also asserted in the code above).

### Solution 35: Multiples of 3 or 5: Loop vs Formula

```js
const assert = require('node:assert/strict');

function sumOfMultiples(limit) {
  if (limit <= 1) {
    return 0;
  }
  function sumOfMultiplesOf(k) {
    const count = Math.floor((limit - 1) / k); // how many multiples of k are below limit
    return (k * count * (count + 1)) / 2; // k * (1 + 2 + ... + count)
  }
  return sumOfMultiplesOf(3) + sumOfMultiplesOf(5) - sumOfMultiplesOf(15);
}

assert.equal(sumOfMultiples(10), 23);
assert.equal(sumOfMultiples(16), 60);
assert.equal(sumOfMultiples(1000), 233168);
assert.equal(sumOfMultiples(1), 0); // edge case
assert.equal(sumOfMultiples(0), 0);
assert.equal(sumOfMultiples(100000000), 2333333316666668); // additional test: the largest allowed input

// Answer key: a loop over every number.
function sumByLoop(limit) {
  let total = 0;
  for (let number = 1; number < limit; number++) {
    if (number % 3 === 0 || number % 5 === 0) {
      total = total + number;
    }
  }
  return total;
}
for (let limit = 0; limit <= 2000; limit++) {
  assert.equal(sumOfMultiples(limit), sumByLoop(limit));
}
assert.equal(sumOfMultiples(1000000), sumByLoop(1000000));
console.log('Solution 35: all tests passed');
```

**Approach:** The multiples of `k` below `limit` are `k * 1, k * 2, ..., k * count`, where `count = Math.floor((limit - 1) / k)`. Their sum is `k * (1 + 2 + ... + count)`, and Gauss's formula gives `k * count * (count + 1) / 2`. Adding the sums for 3 and 5 counts every multiple of 15 twice, so the sum for 15 is subtracted once. The loop version in the test file visits every number below the limit and is the answer key: the formula matches it for every limit up to 2000 and for 1 000 000.

**Dry run:** the call `sumOfMultiples(10)`.

| Step | `k` | `count = floor(9 / k)` | `k * count * (count + 1) / 2` |
|---|---|---|---|
| `sumOfMultiplesOf(3)` | 3 | 3 | 3 * 3 * 4 / 2 = 18 (3 + 6 + 9) |
| `sumOfMultiplesOf(5)` | 5 | 1 | 5 * 1 * 2 / 2 = 5 |
| `sumOfMultiplesOf(15)` | 15 | 0 | 0 |

The result is `18 + 5 - 0 = 23`.

**Time complexity:** O(1). Three small calculations, whatever the limit. The loop is O(limit): about 100 million trips for the largest input.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit of 0 or 1 has no multiples below it; without the guard, `count` would be -1 and the formula would return `-0` for limit 0. The limit 16 test is the first where 15 is counted twice and the subtraction matters. The largest answer, 2333333316666668, is below 2^53.

**Additional test:** `sumOfMultiples(100000000)` returns `2333333316666668` (also asserted in the code above).

### Solution 36: Stars in a Diamond

```js
const assert = require('node:assert/strict');

function starsInDiamond(rows) {
  const topHalf = rows * rows; // 1 + 3 + ... + (2 * rows - 1)
  const bottomHalf = (rows - 1) * (rows - 1); // the same pattern with one row fewer
  return topHalf + bottomHalf;
}

assert.equal(starsInDiamond(3), 13);
assert.equal(starsInDiamond(1), 1); // edge case: a single star
assert.equal(starsInDiamond(5), 41);
assert.equal(starsInDiamond(2), 5);
assert.equal(starsInDiamond(1000000), 1999998000001); // additional test: the largest allowed input

// Answer key: count the stars line by line, as the nested loops of a printing program would.
function countByLines(rows) {
  let stars = 0;
  for (let line = 1; line <= 2 * rows - 1; line++) {
    const distanceFromMiddle = line <= rows ? rows - line : line - rows;
    stars = stars + (2 * (rows - distanceFromMiddle) - 1);
  }
  return stars;
}
for (let rows = 1; rows <= 200; rows++) {
  assert.equal(starsInDiamond(rows), countByLines(rows));
}
console.log('Solution 36: all tests passed');
```

**Approach:** The top half has the lines 1, 3, 5, ..., `2 * rows - 1` stars, and the first `rows` odd numbers add up to `rows * rows`. The bottom half repeats the pattern without the widest line, which is the same sum with `rows - 1` terms: `(rows - 1) * (rows - 1)`. The answer key counts line by line: a line that is `distanceFromMiddle` lines from the widest line has `2 * (rows - distanceFromMiddle) - 1` stars. Formula and loop agree for 200 diamonds.

**Dry run:** the call `starsInDiamond(3)`, with the lines of the diamond.

| Line | stars | running total |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 3 | 4 |
| 3 | 5 | 9 (top half, `3 * 3`) |
| 4 | 3 | 12 |
| 5 | 1 | 13 (bottom half added 4, `2 * 2`) |

**Time complexity:** O(1). Two multiplications and an addition, whatever the size of the diamond. Counting by lines is O(rows), and printing the diamond is O(rows * rows).

**Space complexity:** O(1) auxiliary.

**Edge cases:** One row gives `1 + 0 = 1`. The largest answer is about 2 * 10^12, far below the safe limit. The formula counts stars; printing a diamond of a million rows would produce a text that does not fit in memory.

**Additional test:** `starsInDiamond(1000000)` returns `1999998000001` (also asserted in the code above).

### Solution 37: Perfect Number Check

```js
const assert = require('node:assert/strict');

function isPerfectNumber(n) {
  let sum = 0;
  for (let candidate = 1; candidate <= Math.floor(n / 2); candidate++) {
    if (n % candidate === 0) {
      sum = sum + candidate;
    }
  }
  return sum === n;
}

assert.equal(isPerfectNumber(6), true);
assert.equal(isPerfectNumber(28), true);
assert.equal(isPerfectNumber(12), false);
assert.equal(isPerfectNumber(1), false); // edge case: no proper divisors, so the sum is 0
assert.equal(isPerfectNumber(496), true);
assert.equal(isPerfectNumber(8128), true); // additional test: the fourth perfect number

const perfectBelow10000 = [];
for (let n = 1; n < 10000; n++) {
  if (isPerfectNumber(n)) {
    perfectBelow10000.push(n);
  }
}
assert.deepEqual(perfectBelow10000, [6, 28, 496, 8128]);
console.log('Solution 37: all tests passed');
```

**Approach:** A number larger than `n / 2` cannot divide `n` exactly unless it is `n` itself, and `n` is not a proper divisor. So the candidates are 1 to `Math.floor(n / 2)`. The test `n % candidate === 0` picks the divisors, and the running `sum` adds them. A perfect number is one where that sum equals `n`.

**Dry run:** the call `isPerfectNumber(6)`; `Math.floor(6 / 2)` is 3.

| `candidate` | `6 % candidate` | divides? | `sum` after |
|---|---|---|---|
| 1 | 0 | yes | 1 |
| 2 | 0 | yes | 3 |
| 3 | 0 | yes | 6 |

After the loop `sum` is 6, and `6 === 6` is `true`.

**Time complexity:** O(n), where `n` is the argument: about `n / 2` remainder tests. (Looking only up to the square root of `n`, with pairs of divisors, makes it far faster; the next topic does exactly that.)

**Space complexity:** O(1) auxiliary.

**Edge cases:** `1` has no candidates (`Math.floor(1 / 2)` is 0), so the sum is 0 and the answer is `false`. Deficient numbers (sum below `n`, like 8 with 1 + 2 + 4 = 7) and abundant ones (sum above `n`, like 12) both give `false`. The only perfect numbers below 10000 are 6, 28, 496 and 8128.

**Additional test:** `isPerfectNumber(8128)` returns `true` (also asserted in the code above).

### Solution 38: Missing Number by Sum

```js
const assert = require('node:assert/strict');

function missingNumber(numbers) {
  const n = numbers.length;
  const expectedSum = (n * (n + 1)) / 2; // 0 + 1 + ... + n
  let actualSum = 0;
  for (const value of numbers) {
    actualSum = actualSum + value;
  }
  return expectedSum - actualSum;
}

assert.equal(missingNumber([3, 0, 1]), 2);
assert.equal(missingNumber([0]), 1);
assert.equal(missingNumber([1]), 0); // edge case: 0 is the missing number
assert.equal(missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]), 8);

// Answer key: remove each number from the full range in turn.
for (let n = 1; n <= 30; n++) {
  for (let missing = 0; missing <= n; missing++) {
    const numbers = [];
    for (let value = n; value >= 0; value--) {
      if (value !== missing) {
        numbers.push(value);
      }
    }
    assert.equal(missingNumber(numbers), missing);
  }
}
console.log('Solution 38: all tests passed');
```

**Approach:** The full range 0 to `n` always adds to `n * (n + 1) / 2`, and `n` is the length of the array because exactly one of the `n + 1` numbers is missing. Add up what is actually in the array. Whatever is missing from the total is the missing number. One pass and no sorting.

**Dry run:** the call `missingNumber([3, 0, 1])`.

| Step | value |
|---|---|
| `n = numbers.length` | 3 |
| `expectedSum = 3 * 4 / 2` | 6 |
| `actualSum = 3 + 0 + 1` | 4 |
| `expectedSum - actualSum` | 2 |

**Time complexity:** O(n), where `n` is the array length: one pass to add. The formula itself is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** When 0 is the missing number, the sums are equal to `n * (n + 1) / 2` and the difference is 0 (a plain 0, not `-0`). When `n` itself is missing (`[0]`), the actual sum is smaller than the expected one by `n`. For 100000 numbers the sums reach about 5 * 10^9, well inside the safe range.

**Additional test:** `missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1])` returns `8` (also asserted in the code above).

### Solution 39: Largest Factorial Within a Limit

```js
const assert = require('node:assert/strict');

function largestFactorialWithin(limit) {
  let n = 1;
  let factorial = 1; // n!
  while (factorial * (n + 1) <= limit) {
    n = n + 1;
    factorial = factorial * n;
  }
  return n;
}

assert.equal(largestFactorialWithin(120), 5);
assert.equal(largestFactorialWithin(719), 5);
assert.equal(largestFactorialWithin(720), 6);
assert.equal(largestFactorialWithin(1000000), 9);
assert.equal(largestFactorialWithin(1), 1); // edge case: only 1! fits
assert.equal(largestFactorialWithin(Number.MAX_SAFE_INTEGER), 18); // additional test: the last factorial that is a safe integer

// 19! is already beyond the safe range, which is why the answer stops at 18.
let nineteen = 1;
for (let factor = 2; factor <= 19; factor++) {
  nineteen = nineteen * factor;
}
assert.equal(Number.isSafeInteger(nineteen), false);
console.log('Solution 39: all tests passed');
```

**Approach:** Keep `n` and `factorial = n!`. The next factorial would be `factorial * (n + 1)`. If it still fits under the limit, accept it: increase `n` and update `factorial`. If not, stop, and `n` is the answer. Testing the **next** value before accepting it means `factorial` is always a value that fits. The test itself may multiply past 2^53, where results are rounded, but a rounded product of something above the limit is still above the limit (the limit is at most 2^53 - 1), so the comparison is never fooled.

**Dry run:** the call `largestFactorialWithin(720)`.

| Check | `n` | `factorial` | `factorial * (n + 1)` | `<= 720`? | after the body: `n`, `factorial` |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | true | 2, 2 |
| 2 | 2 | 2 | 6 | true | 3, 6 |
| 3 | 3 | 6 | 24 | true | 4, 24 |
| 4 | 4 | 24 | 120 | true | 5, 120 |
| 5 | 5 | 120 | 720 | true | 6, 720 |
| 6 | 6 | 720 | 5040 | false | stop |

**Time complexity:** O(n), where `n` is the answer. Because factorials grow so fast, `n` is at most 18 for any allowed limit, so the cost is effectively constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit of 1 returns 1 (the factorials of 0 and 1 are both 1, and the answer is the larger of the two, 1). A limit exactly equal to a factorial (`120`, `720`) includes it. For the largest limit the answer is 18, because 19! is 121645100408832000, which is above 2^53.

**Additional test:** `largestFactorialWithin(Number.MAX_SAFE_INTEGER)` returns `18` (also asserted in the code above).

### Solution 40: Binet's Formula Breaks

```js
const assert = require('node:assert/strict');

function firstBinetMismatch(maxPosition) {
  const phi = (1 + Math.sqrt(5)) / 2;
  let previous = 0; // Fibonacci number at the current position, from the loop
  let current = 1;
  for (let position = 0; position <= maxPosition; position++) {
    const byFormula = Math.round(phi ** position / Math.sqrt(5));
    if (byFormula !== previous) {
      return position;
    }
    const next = previous + current;
    previous = current;
    current = next;
  }
  return -1;
}

assert.equal(firstBinetMismatch(50), -1);
assert.equal(firstBinetMismatch(70), -1); // edge case: the position just before the first mismatch
assert.equal(firstBinetMismatch(71), 71);
assert.equal(firstBinetMismatch(75), 71);
assert.equal(firstBinetMismatch(0), -1); // additional test: position 0 is correct (the formula gives 0)
console.log('Solution 40: all tests passed');
```

**Approach:** Walk the positions with the two-variable loop, so that `previous` holds the exact Fibonacci number for the current position. At each position, compute Binet's value with `phi ** position / Math.sqrt(5)` rounded to a whole number, and compare. `phi` is stored with a relative error near 10^-16, and raising it to a power multiplies that error, so by position 71 (where the numbers have 15 digits) the formula is off by one. The first difference is returned at once, and `-1` means no difference was found.

**Dry run:** the call `firstBinetMismatch(71)`, showing selected positions.

| `position` | loop value `previous` | `phi ** position / Math.sqrt(5)` rounded | equal? |
|---|---|---|---|
| 0 | 0 | 0 | yes |
| 1 | 1 | 1 | yes |
| 10 | 55 | 55 | yes |
| 50 | 12586269025 | 12586269025 | yes |
| 70 | 190392490709135 | 190392490709135 | yes |
| 71 | 308061521170129 | 308061521170130 | no, return 71 |

**Time complexity:** O(maxPosition): one formula evaluation and one loop move per position.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `maxPosition` below 71 returns `-1`. The position 71 comes from the way Node computes `**`; the language allows engines to differ in the last bit of a power, so another engine could report a slightly different first mismatch. The lesson to remember is that a closed form is only as good as the arithmetic under it: the loop, using only additions of whole numbers, is exact all the way to position 78.

**Additional test:** `firstBinetMismatch(0)` returns `-1` (also asserted in the code above).

### Solution 41: Hex Colour to RGB

```js
const assert = require('node:assert/strict');

const DIGITS = '0123456789ABCDEF';

function hexColorToRgb(code) {
  const channels = [];
  for (let start = 1; start <= 5; start = start + 2) {
    const sixteens = DIGITS.indexOf(code[start].toUpperCase());
    const ones = DIGITS.indexOf(code[start + 1].toUpperCase());
    channels.push(sixteens * 16 + ones);
  }
  return channels;
}

assert.deepEqual(hexColorToRgb('#FF8000'), [255, 128, 0]);
assert.deepEqual(hexColorToRgb('#00ff7f'), [0, 255, 127]);
assert.deepEqual(hexColorToRgb('#000000'), [0, 0, 0]); // edge case: black
assert.deepEqual(hexColorToRgb('#FFFFFF'), [255, 255, 255]); // additional test: white

// Answer key: build the code text from known channels with the built-in and read it back.
for (const red of [0, 1, 16, 127, 255]) {
  for (const green of [0, 15, 128, 200]) {
    for (const blue of [0, 9, 99, 254]) {
      const code = '#' + [red, green, blue].map((v) => v.toString(16).padStart(2, '0')).join('');
      assert.deepEqual(hexColorToRgb(code), [red, green, blue]);
    }
  }
}
console.log('Solution 41: all tests passed');
```

**Approach:** After the `#`, the code is three pairs of hex digits starting at positions 1, 3 and 5. Each pair is a number from 0 to 255: the first digit is worth sixteen times as much as the second, so `value = sixteens * 16 + ones`. A digit's value is its position in the lookup text `'0123456789ABCDEF'`, found with `indexOf`; `toUpperCase()` lets lower-case letters through. The loop steps by 2 so each trip handles one pair.

**Dry run:** the call `hexColorToRgb('#00ff7f')`.

| `start` | pair | `sixteens` | `ones` | channel `sixteens * 16 + ones` | `channels` after |
|---|---|---|---|---|---|
| 1 | `'00'` | 0 | 0 | 0 | [0] |
| 3 | `'ff'` | 15 | 15 | 255 | [0, 255] |
| 5 | `'7f'` | 7 | 15 | 127 | [0, 255, 127] |

**Time complexity:** O(1). Always three pairs: a fixed number of lookups and multiplications.

**Space complexity:** O(1) auxiliary besides the 3-element result.

**Edge cases:** `#000000` gives all zeros and `#FFFFFF` all 255. Upper- and lower-case letters give the same values. The function trusts that the input is valid, as the constraints promise; an invalid character would make `indexOf` return -1 and produce a wrong number.

**Additional test:** `hexColorToRgb('#FFFFFF')` returns `[255, 255, 255]` (also asserted in the code above).

### Solution 42: Sum of Two Squares

```js
const assert = require('node:assert/strict');

function isSumOfTwoSquares(n) {
  for (let a = 0; a * a <= n; a++) {
    const left = n - a * a;
    const root = Math.round(Math.sqrt(left));
    if (root * root === left) {
      return true;
    }
  }
  return false;
}

assert.equal(isSumOfTwoSquares(25), true);
assert.equal(isSumOfTwoSquares(3), false);
assert.equal(isSumOfTwoSquares(50), true);
assert.equal(isSumOfTwoSquares(0), true); // edge case: 0 + 0
assert.equal(isSumOfTwoSquares(21), false);
assert.equal(isSumOfTwoSquares(10000000000), true); // additional test: 100000 squared plus 0
assert.equal(isSumOfTwoSquares(9999999999), false);

// Answer key: try every pair (a, b) directly.
for (let n = 0; n <= 300; n++) {
  let found = false;
  for (let a = 0; a * a <= n; a++) {
    for (let b = 0; b * b <= n; b++) {
      if (a * a + b * b === n) {
        found = true;
      }
    }
  }
  assert.equal(isSumOfTwoSquares(n), found);
  if (n % 4 === 3) {
    assert.equal(found, false); // a pattern worth noticing: no number of the form 4k + 3 works
  }
}
console.log('Solution 42: all tests passed');
```

**Approach:** If `n = a * a + b * b`, then once `a` is chosen, `b * b` must equal `n - a * a`. So the loop tries each `a` while `a * a` still fits in `n` and asks whether the leftover is a perfect square, using the rounded-root test from Problem 17. The first success settles it. If no `a` works, no pair exists. This replaces a double loop over `a` and `b` by a single loop plus one square root per trip.

**Dry run:** the calls `isSumOfTwoSquares(50)` and `isSumOfTwoSquares(3)`.

| `n` | `a` | `a * a <= n`? | `left = n - a * a` | perfect square? |
|---|---|---|---|---|
| 50 | 0 | true | 50 | no |
| 50 | 1 | true | 49 | yes (7 * 7): return `true` |
| 3 | 0 | true | 3 | no |
| 3 | 1 | true | 2 | no |
| 3 | 2 | 4 <= 3 is false | (loop ends) | return `false` |

**Time complexity:** O(sqrt n), where `n` is the argument: at most about `sqrt(n)` trips, each with a square root.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` is `0 + 0`. A perfect square is always true (`a = 0`). Every number of the form `4k + 3` (3, 7, 11, 21, ...) is false: a square leaves remainder 0 or 1 when divided by 4, so two squares cannot leave 3. The test loop confirms this for all `n` up to 300.

**Additional test:** `isSumOfTwoSquares(9999999999)` returns `false` (also asserted in the code above).

### Solution 43: Pythagorean Triples

```js
const assert = require('node:assert/strict');

function countPythagoreanTriples(limit) {
  let count = 0;
  for (let a = 1; a <= limit; a++) {
    for (let b = a + 1; b <= limit; b++) {
      const sumOfSquares = a * a + b * b;
      if (sumOfSquares > limit * limit) {
        break; // a larger b only makes the sum bigger
      }
      const c = Math.round(Math.sqrt(sumOfSquares));
      if (c * c === sumOfSquares) {
        count = count + 1;
      }
    }
  }
  return count;
}

assert.equal(countPythagoreanTriples(5), 1);
assert.equal(countPythagoreanTriples(4), 0);
assert.equal(countPythagoreanTriples(20), 6);
assert.equal(countPythagoreanTriples(1), 0); // edge case: no room for a < b < c
assert.equal(countPythagoreanTriples(100), 52);
assert.equal(countPythagoreanTriples(500), 386); // additional test: the largest allowed input

// Answer key: a triple loop with no shortcuts.
for (let limit = 1; limit <= 60; limit++) {
  let slowCount = 0;
  for (let a = 1; a <= limit; a++) {
    for (let b = a + 1; b <= limit; b++) {
      for (let c = b + 1; c <= limit; c++) {
        if (a * a + b * b === c * c) {
          slowCount = slowCount + 1;
        }
      }
    }
  }
  assert.equal(countPythagoreanTriples(limit), slowCount);
}
console.log('Solution 43: all tests passed');
```

**Approach:** Choose the two shorter sides `a < b` with two loops, compute `a * a + b * b`, and ask whether it is a perfect square (rounded root squared back). If it is and its root `c` does not exceed `limit`, count the triple. The `break` is the optimization: for a fixed `a`, increasing `b` only increases the sum, so once the sum is larger than `limit * limit`, no later `b` can have `c <= limit`. The check on the sum replaces a separate check on `c`.

**Dry run:** the call `countPythagoreanTriples(5)`; `limit * limit` is 25.

| `a` | `b` | `a * a + b * b` | result |
|---|---|---|---|
| 1 | 2 | 5 | not a square |
| 1 | 3 | 10 | not a square |
| 1 | 4 | 17 | not a square |
| 1 | 5 | 26 | more than 25: `break` |
| 2 | 3 | 13 | not a square |
| 2 | 4 | 20 | not a square |
| 2 | 5 | 29 | more than 25: `break` |
| 3 | 4 | 25 | `5 * 5`: count becomes 1 |

For `a = 3, b = 5` and for `a = 4, b = 5` the sums are 34 and 41, which break at once, and `a = 5` has no `b`. The count is 1.

**Time complexity:** O(limit squared) in the worst case, where `limit` is the argument: two nested loops, each trip with one square root. The `break` roughly halves the work. The triple-loop answer key is O(limit cubed).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Limits 1 to 4 give 0. Multiples of a triple count separately (`3,4,5` and `6,8,10`). Each triple is counted once because `a < b` is enforced.

**Additional test:** `countPythagoreanTriples(500)` returns `386` (also asserted in the code above).

### Solution 44: Exact Floor Square Root

```js
const assert = require('node:assert/strict');

function floorSquareRootExact(n) {
  let root = Math.floor(Math.sqrt(n)); // a very good guess, possibly off by one
  while (root * root > n) {
    root = root - 1; // the guess was too high
  }
  while ((root + 1) * (root + 1) <= n) {
    root = root + 1; // the guess was too low
  }
  return root;
}

assert.equal(floorSquareRootExact(17), 4);
assert.equal(floorSquareRootExact(0), 0); // edge case
assert.equal(floorSquareRootExact(4503599761588224), 67108864);
assert.equal(floorSquareRootExact(4503599761588225), 67108865);
assert.equal(floorSquareRootExact(9000000000000000), 94868329); // additional test: the largest allowed input

// The plain version is wrong for that number: Math.sqrt rounds up to a whole number.
assert.equal(Math.floor(Math.sqrt(4503599761588224)), 67108865);

// Answer key: counting up, as in Problem 26.
for (let n = 0; n <= 5000; n++) {
  let counted = 0;
  while ((counted + 1) * (counted + 1) <= n) {
    counted = counted + 1;
  }
  assert.equal(floorSquareRootExact(n), counted);
}
console.log('Solution 44: all tests passed');
```

**Approach:** `Math.sqrt` is accurate to about 16 significant digits, so its floor is almost always right and never far off. The two `while` loops repair the cases where it is off by one: if the square of the guess is above `n`, the guess is too high and goes down; if the next square still fits, the guess is too low and goes up. The loops are short (at most a step or two), so the function stays O(1) while being exact. Problem 26's counting loop would take up to 94 million trips for the largest input.

**Dry run:** the call `floorSquareRootExact(4503599761588224)`.

| Step | `root` | check | `root` after |
|---|---|---|---|
| guess | `Math.floor(Math.sqrt(n))` | 67108865 | 67108865 |
| first `while` | 67108865 | `root * root` = 4503599761588225 > `n`: true | 67108864 |
| first `while` again | 67108864 | `root * root` = 4503599627370496 > `n`: false | 67108864 |
| second `while` | 67108864 | `(root + 1)` squared = 4503599761588225 <= `n`: false | 67108864 |

**Time complexity:** O(1) in practice: one square root and at most a couple of correction steps, for any allowed `n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Perfect squares are found by the guess itself. The constraint `n <= 9 * 10^15` keeps `(root + 1) * (root + 1)` close to the safe range; beyond it the squares themselves would be inexact. The answer for 4503599761588225 shows the guess being exactly right.

**Additional test:** `floorSquareRootExact(9000000000000000)` returns `94868329` (also asserted in the code above).

### Solution 45: Power with a Remainder

```js
const assert = require('node:assert/strict');

function powerMod(base, exponent, modulus) {
  let result = 1 % modulus; // 1 % 1 is 0, so modulus 1 gives 0
  let factor = base % modulus;
  while (exponent > 0) {
    if (exponent % 2 === 1) {
      result = (result * factor) % modulus; // this binary digit of the exponent is 1
    }
    factor = (factor * factor) % modulus; // square: 2^k becomes 2^(k+1)
    exponent = Math.floor(exponent / 2); // drop the binary digit we just used
  }
  return result;
}

assert.equal(powerMod(2, 10, 1000), 24);
assert.equal(powerMod(3, 13, 7), 3);
assert.equal(powerMod(7, 0, 5), 1);
assert.equal(powerMod(5, 3, 1), 0); // edge case: modulus 1
assert.equal(powerMod(2, 1000000, 10000000), 7109376); // additional test
assert.equal(powerMod(123456789, 1000000000000000, 9999991) < 9999991, true); // a huge exponent still finishes at once

// Answer key: multiply one factor at a time.
function slowPowerMod(base, exponent, modulus) {
  let result = 1 % modulus;
  for (let step = 0; step < exponent; step++) {
    result = (result * base) % modulus;
  }
  return result;
}
for (let base = 0; base <= 20; base++) {
  for (let exponent = 0; exponent <= 60; exponent++) {
    for (const modulus of [1, 2, 7, 10, 97]) {
      assert.equal(powerMod(base, exponent, modulus), slowPowerMod(base, exponent, modulus));
    }
  }
}
assert.equal(powerMod(2, 100000, 9999991), slowPowerMod(2, 100000, 9999991));
console.log('Solution 45: all tests passed');
```

**Approach:** Write the exponent in binary: for example `13 = 1101 = 8 + 4 + 1`, so `b ** 13 = b ** 8 * b ** 4 * b ** 1`. The loop looks at the exponent's last binary digit (`exponent % 2`). While it walks up the digits, `factor` takes the values `b`, `b ** 2`, `b ** 4`, `b ** 8` by squaring. Whenever a binary digit is 1, the matching `factor` is multiplied into `result`. Every product is reduced with `% modulus`, so numbers never exceed `(modulus - 1) ** 2`, below 10^14. The number of trips is the number of binary digits of the exponent, about 50 for 10^15.

**Dry run:** the call `powerMod(3, 13, 7)`; `13` is `1101` in binary.

| Trip | `exponent` | odd? | `result` after | `factor` after squaring | `exponent` after |
|---|---|---|---|---|---|
| start | 13 | | 1 | 3 | |
| 1 | 13 | yes | 1 * 3 % 7 = 3 | 3 * 3 % 7 = 2 | 6 |
| 2 | 6 | no | 3 | 2 * 2 % 7 = 4 | 3 |
| 3 | 3 | yes | 3 * 4 % 7 = 5 | 4 * 4 % 7 = 2 | 1 |
| 4 | 1 | yes | 5 * 2 % 7 = 3 | 2 * 2 % 7 = 4 | 0 |

The function returns 3.

**Time complexity:** O(log e), where `e` is the exponent: one trip per binary digit. The simple loop in the answer key is O(e).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exponent 0 returns `1 % modulus` (1, or 0 when the modulus is 1). A base larger than the modulus is reduced first. With modulus up to 10^7, each product is below 10^14, which is a safe integer.

**Additional test:** `powerMod(2, 1000000, 10000000)` returns `7109376` (also asserted in the code above).

### Solution 46: Add Two Binary Texts

```js
const assert = require('node:assert/strict');

function addBinaryTexts(a, b) {
  let i = a.length - 1;
  let j = b.length - 1;
  let carry = 0;
  let result = '';
  while (i >= 0 || j >= 0 || carry > 0) {
    let sum = carry;
    if (i >= 0) {
      sum = sum + Number(a[i]);
      i = i - 1;
    }
    if (j >= 0) {
      sum = sum + Number(b[j]);
      j = j - 1;
    }
    result = (sum % 2) + result; // the digit to write goes in front
    carry = Math.floor(sum / 2);
  }
  return result;
}

assert.equal(addBinaryTexts('11', '1'), '100');
assert.equal(addBinaryTexts('1010', '1011'), '10101');
assert.equal(addBinaryTexts('0', '0'), '0'); // edge case: one column with sum 0
assert.equal(addBinaryTexts('1111', '1'), '10000');
assert.equal(addBinaryTexts('1'.repeat(60), '1'), '1' + '0'.repeat(60)); // additional test: longer than any exact number

// Answer key: whole-number arithmetic for numbers small enough to be exact.
for (let x = 0; x <= 40; x++) {
  for (let y = 0; y <= 40; y++) {
    assert.equal(addBinaryTexts(x.toString(2), y.toString(2)), (x + y).toString(2));
  }
}
console.log('Solution 46: all tests passed');
```

**Approach:** This is school column addition in base 2. Starting at the right ends of both texts, each column adds up to three things: a digit of `a`, a digit of `b` and the carry from the previous column, so `sum` is between 0 and 3. The digit to write is `sum % 2`, and the carry for the next column is `Math.floor(sum / 2)`. A text that has run out simply contributes nothing. The loop continues while either text has digits left or the carry is 1, so the final carry becomes a leading 1. Because it never converts the whole text to a number, it works for texts far longer than 53 digits.

**Dry run:** the call `addBinaryTexts('1011', '110')` (11 + 6).

| Column | `i`, `j` | digits added | `sum` | digit written | `carry` after | `result` after |
|---|---|---|---|---|---|---|
| 1 | 3, 2 | 1 + 0 + carry 0 | 1 | 1 | 0 | `'1'` |
| 2 | 2, 1 | 1 + 1 + carry 0 | 2 | 0 | 1 | `'01'` |
| 3 | 1, 0 | 0 + 1 + carry 1 | 2 | 0 | 1 | `'001'` |
| 4 | 0, -1 | 1 + (none) + carry 1 | 2 | 0 | 1 | `'0001'` |
| 5 | -1, -1 | (none) + carry 1 | 1 | 1 | 0 | `'10001'` |

The function returns `'10001'`, which is 17.

**Time complexity:** O(d), where `d` is the length of the longer text plus one: one column per digit.

**Space complexity:** O(d) for the returned text; auxiliary space beyond the result is O(1).

**Edge cases:** Texts of different lengths work because an exhausted text adds nothing. A carry after the last column adds one extra digit (`'1111' + '1'`). `'0' + '0'` produces one `'0'` (the loop runs once because `i` and `j` start at 0).

**Additional test:** `addBinaryTexts` of sixty ones and `'1'` gives a 1 followed by sixty zeros (also asserted in the code above).

### Solution 47: Longest Binary Gap

```js
const assert = require('node:assert/strict');

function longestBinaryGap(n) {
  let seenOne = false;
  let run = 0; // zeros since the last 1 that we saw
  let longest = 0;
  while (n > 0) {
    const bit = n % 2;
    if (bit === 1) {
      if (seenOne) {
        longest = Math.max(longest, run); // the run is closed by this 1
      }
      seenOne = true;
      run = 0;
    } else if (seenOne) {
      run = run + 1;
    }
    n = Math.floor(n / 2);
  }
  return longest;
}

assert.equal(longestBinaryGap(9), 2);
assert.equal(longestBinaryGap(529), 4);
assert.equal(longestBinaryGap(20), 1);
assert.equal(longestBinaryGap(32), 0);
assert.equal(longestBinaryGap(0), 0); // edge case
assert.equal(longestBinaryGap(15), 0);
assert.equal(longestBinaryGap(1041), 5); // additional test: 10000010001 has runs of 5 and 3

// Answer key: scan the binary text from the built-in.
for (let n = 0; n <= 2000; n++) {
  const pieces = n.toString(2).split('1'); // the zeros between ones, plus the zeros after the last 1
  let expected = 0;
  for (let index = 1; index < pieces.length - 1; index++) {
    expected = Math.max(expected, pieces[index].length);
  }
  assert.equal(longestBinaryGap(n), expected);
}
console.log('Solution 47: all tests passed');
```

**Approach:** Peeling from the right, the first zeros are trailing zeros, which have no 1 after them, so they are ignored until a 1 has been seen (`seenOne`). After that, each 0 extends the current `run`. The next 1 closes the run, so that is the moment to compare it with `longest` using `Math.max`. Then `run` restarts from 0. Since the leftmost binary digit of a positive number is always 1, a run can never be left open at the end of the loop.

**Dry run:** the call `longestBinaryGap(529)`; 529 is `1000010001`, read from the right.

| Step | `n` | `bit` | `seenOne` after | `run` after | `longest` after |
|---|---|---|---|---|---|
| 1 | 529 | 1 | true | 0 | 0 |
| 2 | 264 | 0 | true | 1 | 0 |
| 3 | 132 | 0 | true | 2 | 0 |
| 4 | 66 | 0 | true | 3 | 0 |
| 5 | 33 | 1 | true | 0 | 3 |
| 6 | 16 | 0 | true | 1 | 3 |
| 7 | 8 | 0 | true | 2 | 3 |
| 8 | 4 | 0 | true | 3 | 3 |
| 9 | 2 | 0 | true | 4 | 3 |
| 10 | 1 | 1 | true | 0 | 4 |

The loop then ends (`n` is 0) with `longest = 4`.

**Time complexity:** O(log n), where `n` is the argument: one trip per binary digit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` and powers of two have no gap (a single 1). A number such as `20` (`10100`) ignores its trailing zeros. A run of zeros at the left end is impossible, since binary numbers have no leading zeros.

**Additional test:** `longestBinaryGap(1041)` returns `5` (also asserted in the code above).

### Solution 48: Fibonacci Remainders Repeat

```js
const assert = require('node:assert/strict');

function fibonacciCycleLength(modulus) {
  const startCurrent = 1 % modulus; // 1 % 1 is 0
  let previous = 0;
  let current = startCurrent;
  let moves = 0;
  do {
    const next = (previous + current) % modulus;
    previous = current;
    current = next;
    moves = moves + 1;
  } while (!(previous === 0 && current === startCurrent));
  return moves;
}

assert.equal(fibonacciCycleLength(2), 3);
assert.equal(fibonacciCycleLength(3), 8);
assert.equal(fibonacciCycleLength(10), 60);
assert.equal(fibonacciCycleLength(1), 1); // edge case: every remainder is 0
assert.equal(fibonacciCycleLength(5), 20);
assert.equal(fibonacciCycleLength(7), 16); // additional test

// Answer key: the remainders really do repeat with that period.
for (let modulus = 1; modulus <= 60; modulus++) {
  const period = fibonacciCycleLength(modulus);
  const remainders = [0, 1 % modulus];
  for (let index = 2; index <= period + 40; index++) {
    remainders.push((remainders[index - 1] + remainders[index - 2]) % modulus);
  }
  for (let index = 0; index <= 40; index++) {
    assert.equal(remainders[index + period], remainders[index]);
  }
}
console.log('Solution 48: all tests passed');
```

**Approach:** The next Fibonacci remainder depends only on the previous two, so the sequence of remainders is a path through pairs `(previous, current)`. There are only `modulus * modulus` possible pairs, so a pair must eventually repeat, and because each pair has exactly one successor and exactly one predecessor, the first pair to repeat is the starting pair `(0, 1)`. The loop moves the pair forward, counting the moves, and stops when the starting pair returns. A `do...while` is needed because the loop must run at least once before comparing with the start. The test loop confirms that, for 60 moduli, the remainders really repeat with that period.

**Dry run:** the call `fibonacciCycleLength(3)`.

| Move | `next` | pair `(previous, current)` after | back at `(0, 1)`? |
|---|---|---|---|
| start | | (0, 1) | |
| 1 | (0 + 1) % 3 = 1 | (1, 1) | no |
| 2 | (1 + 1) % 3 = 2 | (1, 2) | no |
| 3 | (1 + 2) % 3 = 0 | (2, 0) | no |
| 4 | (2 + 0) % 3 = 2 | (0, 2) | no |
| 5 | (0 + 2) % 3 = 2 | (2, 2) | no |
| 6 | (2 + 2) % 3 = 1 | (2, 1) | no |
| 7 | (2 + 1) % 3 = 0 | (1, 0) | no |
| 8 | (1 + 0) % 3 = 1 | (0, 1) | yes: return 8 |

**Time complexity:** O(p), where `p` is the cycle length, which is at most `6 * modulus`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With modulus 1 the start pair is `(0, 0)` (since `1 % 1` is 0) and it returns after one move. With modulus 2 the answer is 3. Reducing each sum with `%` keeps all numbers below the modulus, so there is no overflow however long the cycle.

**Additional test:** `fibonacciCycleLength(7)` returns `16` (also asserted in the code above).

### Solution 49: Last Person Standing

```js
const assert = require('node:assert/strict');

function lastPersonStanding(people, step) {
  let survivor = 0; // position (from 0) of the survivor in a circle of 1 person
  for (let size = 2; size <= people; size++) {
    survivor = (survivor + step) % size;
  }
  return survivor + 1;
}

assert.equal(lastPersonStanding(7, 3), 4);
assert.equal(lastPersonStanding(5, 2), 3);
assert.equal(lastPersonStanding(10, 1), 10);
assert.equal(lastPersonStanding(1, 5), 1); // edge case: one person
assert.equal(lastPersonStanding(41, 3), 31); // additional test: the classic puzzle with 41 people

// Answer key: simulate the circle with an array.
function simulate(people, step) {
  const circle = [];
  for (let person = 1; person <= people; person++) {
    circle.push(person);
  }
  let index = 0;
  while (circle.length > 1) {
    index = (index + step - 1) % circle.length;
    circle.splice(index, 1); // remove that person; the next one slides into this index
  }
  return circle[0];
}
for (let people = 1; people <= 60; people++) {
  for (let step = 1; step <= 8; step++) {
    assert.equal(lastPersonStanding(people, step), simulate(people, step));
  }
}
console.log('Solution 49: all tests passed');
```

**Approach:** Work up from the smallest circle. With 1 person the survivor is at position 0. In a circle of `size` people, the first person removed is at position `(step - 1) % size`, and counting then restarts from the next position. Relabelling the remaining `size - 1` people from that restart point (position 0, 1, 2, ...) turns the problem into the circle of `size - 1`, whose survivor is already known. Mapping back to the old labels shifts every position by `step` and wraps with `% size`. So `survivor = (survivor + step) % size`. After the loop, positions start at 0, so add 1 to get the person's number.

**Dry run:** the call `lastPersonStanding(7, 3)`.

| `size` | `survivor` before | `(survivor + 3) % size` | `survivor` after |
|---|---|---|---|
| 1 | | | 0 |
| 2 | 0 | 3 % 2 | 1 |
| 3 | 1 | 4 % 3 | 1 |
| 4 | 1 | 4 % 4 | 0 |
| 5 | 0 | 3 % 5 | 3 |
| 6 | 3 | 6 % 6 | 0 |
| 7 | 0 | 3 % 7 | 3 |

The survivor is at position 3, which is person 4.

**Time complexity:** O(n), where `n` is `people`: one update per circle size. (The simulation with `splice` is O(n squared), because each removal shifts the rest of the array.)

**Space complexity:** O(1) auxiliary. The simulation in the test needs an array of `n` people.

**Edge cases:** One person returns 1 without any loop trips. Step 1 always leaves the last person (`people`). A `step` larger than the circle simply wraps around.

**Additional test:** `lastPersonStanding(41, 3)` returns `31` (also asserted in the code above).

### Solution 50: Bulb Switcher

```js
const assert = require('node:assert/strict');

function bulbsOnAfterRounds(n) {
  // The bulbs that stay on are the perfect squares up to n, so count them.
  let root = Math.floor(Math.sqrt(n));
  while (root * root > n) {
    root = root - 1;
  }
  while ((root + 1) * (root + 1) <= n) {
    root = root + 1;
  }
  return root;
}

assert.equal(bulbsOnAfterRounds(1), 1);
assert.equal(bulbsOnAfterRounds(4), 2);
assert.equal(bulbsOnAfterRounds(10), 3);
assert.equal(bulbsOnAfterRounds(0), 0); // edge case: no bulbs
assert.equal(bulbsOnAfterRounds(100), 10);
assert.equal(bulbsOnAfterRounds(1000000000000), 1000000); // additional test: the largest allowed input
assert.equal(bulbsOnAfterRounds(999999999999), 999999);

// Answer key: simulate every round, and see which bulbs end up on.
function simulate(n) {
  const isOn = [];
  for (let bulb = 0; bulb <= n; bulb++) {
    isOn.push(false);
  }
  for (let round = 1; round <= n; round++) {
    for (let bulb = round; bulb <= n; bulb = bulb + round) {
      isOn[bulb] = !isOn[bulb];
    }
  }
  const lit = [];
  for (let bulb = 1; bulb <= n; bulb++) {
    if (isOn[bulb]) {
      lit.push(bulb);
    }
  }
  return lit;
}
assert.deepEqual(simulate(30), [1, 4, 9, 16, 25]); // exactly the perfect squares
for (let n = 0; n <= 300; n++) {
  assert.equal(bulbsOnAfterRounds(n), simulate(n).length);
}
console.log('Solution 50: all tests passed');
```

**Approach:** Bulb `k` is flipped in round `d` exactly when `d` divides `k`, so it is flipped once for every divisor of `k`. It ends on only if it was flipped an odd number of times. Divisors come in pairs `d` and `k / d`, which are different numbers, so a normal `k` has an even number of divisors. The only way to get an odd count is a divisor that is its own partner, `d = k / d`, meaning `k = d * d`, a perfect square. So the bulbs left on are `1, 4, 9, ...` up to `n`, and there are `floor(sqrt(n))` of them. The correction loops from Problem 44 make the integer root exact. The simulation in the test, with its array of on/off values, shows the pattern directly for small `n`.

**Dry run:** the call `bulbsOnAfterRounds(10)`, with the divisors of each bulb (each divisor is one flip).

| Bulb | divisors | number of flips | on at the end? |
|---|---|---|---|
| 1 | 1 | 1 | yes |
| 2 | 1, 2 | 2 | no |
| 4 | 1, 2, 4 | 3 | yes |
| 6 | 1, 2, 3, 6 | 4 | no |
| 8 | 1, 2, 4, 8 | 4 | no |
| 9 | 1, 3, 9 | 3 | yes |

Bulbs 3, 5, 7 and 10 each have two or four divisors (even), so they end off. Three bulbs are on, and `Math.floor(Math.sqrt(10))` is 3.

**Time complexity:** O(1) for the formula. The simulation takes about `n` times the harmonic sum of its divisors, O(n log n) flips, which is far too slow for `n = 10^12`.

**Space complexity:** O(1) auxiliary for the formula. The simulation needs an array of `n + 1` flags.

**Edge cases:** `n = 0` gives 0. Just below a perfect square (`999999999999`) the count is one less than at the square. For `n` this large `Math.sqrt` alone is accurate, but the correction loops keep the function safe for the whole allowed range.

**Additional test:** `bulbsOnAfterRounds(1000000000000)` returns `1000000` (also asserted in the code above).

