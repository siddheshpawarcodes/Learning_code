# Number and Digit Manipulation: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 1**
> **Prerequisites:** [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Read the last digit with `n % 10` and drop it with `Math.floor(n / 10)`.
- Write the digit-peeling loop (read, use, drop) and trace it with a table of `n` and `digit`.
- Count, add, multiply, reverse and compare digits, using accumulators with correct starting values.
- Find the largest, smallest and second largest digit of a number.
- Handle `0` and negative numbers on purpose, with `do...while` and `Math.abs`.
- Find a digit by position, counted from the right or from the left, with counters and place values.
- Build numbers from digits (`value * 10 + digit`, or `digit * place`) and remove, swap or rearrange digits.
- Recognise palindromic, Armstrong, happy, self-dividing and strictly increasing numbers, and compute a digital root.
- Use digit arrays and ten-slot tally arrays for carries, rearranging digits and the next bigger number.
- Compare the arithmetic method with the string shortcut and say what each costs.
- State the cost of a digit loop: O(d) time for `d` digits, which is O(log n).

## The concept in brief

A number is a row of digits, and two moves take it apart. `n % 10` **reads** the last digit, because the remainder after dividing by 10 is the ones digit. `Math.floor(n / 10)` **drops** it, because dividing by 10 shifts every digit one place right and `Math.floor` throws away the decimals. A `while (n > 0)` loop that reads, uses and then drops a digit visits every digit once, from right to left. What you do with each digit (count it, add it, compare it, build with it) is an accumulator from the previous topic. Zero (one digit, but a `while` loop skips it) and negative numbers (`-123 % 10` is `-3`) need handling on purpose. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
n % 10                       last digit of n (for n >= 0)
Math.floor(n / 10)           n without its last digit
Math.abs(n)                  n without its minus sign

while (n > 0) {              visits each digit, right to left
  const digit = n % 10;      1. read
  ...                        2. use (count, add, compare, build)
  n = Math.floor(n / 10);    3. drop
}

do { ... } while (n > 0);    like the loop above, but 0 counts as one digit

reversed = reversed * 10 + digit             build a number, digit by digit (reverses)
built = built + digit * place;  place = place * 10     rebuild in the same order
```

Starting values: count `0`, sum `0`, product `1`, largest `0`, smallest `9`. Save `const original = n;` if you need the number after the loop. A digit is a number from 0 to 9, not a character.

**The practice template.** Every problem gives a function to fill in. Check your work with `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example. Arrays are compared with `assert.deepEqual`.

**Trace tables.** Each row is one check of the condition plus what the body then did, and the last row is the check that fails. A `do...while` checks afterwards, so there each row is one trip. Draw the same table on paper before you code.

## Worked examples

### Worked Example 1: Product Minus Sum

**Restate the task.** Write `productMinusSum(n)` so that it returns (the product of the digits of `n`) minus (the sum of the digits of `n`). For `234`, the product is `2 * 3 * 4 = 24`, the sum is `2 + 3 + 4 = 9`, and the answer is `24 - 9 = 15`.

**Inputs and output.** Input: `n`, a whole number with `1 <= n <= 1000000000`. Output: one number (it can be negative).

**Solve it by hand first.** Peeling 234 gives the digits 4, 3, 2. Two boxes collect them in the **same** pass: a product that starts at `1` (starting at 0 would wipe out everything) and a sum that starts at `0`. At the end subtract.

**Plan in pseudocode.**

```text
product = 1
sum = 0
while n > 0:
    digit = n % 10
    product = product * digit
    sum = sum + digit
    n = Math.floor(n / 10)
return product - sum
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function productMinusSum(n) {
  let product = 1;
  let sum = 0;
  while (n > 0) {
    const digit = n % 10;
    product = product * digit;
    sum = sum + digit;
    n = Math.floor(n / 10);
  }
  return product - sum;
}

assert.equal(productMinusSum(234), 15);
assert.equal(productMinusSum(5), 0);
assert.equal(productMinusSum(40), -4);
console.log('productMinusSum(234) is', productMinusSum(234));
```

```output
productMinusSum(234) is 15
```

**Trace of `productMinusSum(234)`.**

| Check | `n` | `n > 0`? | `digit` | `product` after | `sum` after | `n` after the drop |
|---|---|---|---|---|---|---|
| 1 | 234 | true | 4 | 4 | 4 | 23 |
| 2 | 23 | true | 3 | 12 | 7 | 2 |
| 3 | 2 | true | 2 | 24 | 9 | 0 |
| 4 | 0 | false | (skipped) | 24 | 9 | 0 |

The function returns `24 - 9 = 15`. **Why this shape?** Both accumulators live outside the loop and are updated in one pass, so the number is taken apart only once. The test `40` shows a digit 0 making the product 0, so the answer is `0 - 4 = -4`.

### Worked Example 2: Weighted Digit Sum

**Restate the task.** Write `weightedDigitSum(n)` so that each digit is multiplied by its **position from the right** (ones digit is position 1, tens digit position 2, and so on) and the results are added. For `4705`: `5*1 + 0*2 + 7*3 + 4*4 = 42`.

**Inputs and output.** Input: `n`, a whole number, `0 <= n <= 1000000000`. Output: the weighted sum (0 for `n = 0`).

**Solve it by hand first.** Peeling gives 5, 0, 7, 4, and the positions go 1, 2, 3, 4 in the same order. So a second counter, `position`, starts at 1 and grows by 1 on every trip. It travels next to `digit`, and every trip adds `digit * position` to the total. For `0` the loop does not run and the total stays 0, which is correct.

**Plan in pseudocode.**

```text
total = 0
position = 1
while n > 0:
    digit = n % 10
    total = total + digit * position
    position = position + 1
    n = Math.floor(n / 10)
return total
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function weightedDigitSum(n) {
  let total = 0;
  let position = 1;
  while (n > 0) {
    const digit = n % 10;
    total = total + digit * position;
    position = position + 1;
    n = Math.floor(n / 10);
  }
  return total;
}

assert.equal(weightedDigitSum(4705), 42);
assert.equal(weightedDigitSum(7), 7);
assert.equal(weightedDigitSum(0), 0);
console.log('weightedDigitSum(4705) is', weightedDigitSum(4705));
```

```output
weightedDigitSum(4705) is 42
```

**Trace of `weightedDigitSum(4705)`.**

| Check | `n` | `digit` | `position` | `total` after | `n` after the drop | `position` after |
|---|---|---|---|---|---|---|
| 1 | 4705 | 5 | 1 | 5 | 470 | 2 |
| 2 | 470 | 0 | 2 | 5 | 47 | 3 |
| 3 | 47 | 7 | 3 | 26 | 4 | 4 |
| 4 | 4 | 4 | 4 | 42 | 0 | 5 |
| 5 | 0 | (loop ends) | 5 | 42 | 0 | 5 |

**Order of updates.** A position counter is a second accumulator. Add it **after** you use it in the same trip: updating it first would give the ones digit the weight 2.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse earlier ones.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand with a trace table of `n` and `digit`** before you touch the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line for each example. Test `0` and a one-digit number as well, unless the constraints rule them out.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution, compare it with yours, and follow its trace table.
4. **Broken code is shown in `text` blocks.** Problems 15 and 16 print a faulty version of a function inside the description. Read it, and do not paste it into your file. The starter code you copy is safe to run.
5. **Arrays.** Problems 25, 26, 35, 39 and 45 use arrays (lists in square brackets) as inputs or outputs. Problems 37, 43, 47 and 48 use them inside the solution.
6. **The string shortcut.** Problems 31 and 34 are **comparison problems** and use text conversion on purpose; Problem 03 builds a text answer. Everywhere else, use arithmetic only.
7. **Zero and negatives.** Read each Constraints line. When it allows `0` or a negative number, decide what the answer should be **before** you code.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Last Digit | Beginner | reading the last digit with `% 10` |
| 2 | Drop the Last Digit | Beginner | `Math.floor(n / 10)` |
| 3 | Digits Right to Left | Beginner | the peeling loop with a text accumulator |
| 4 | Count the Digits | Beginner | a counter in the peeling loop |
| 5 | Sum the Digits | Beginner | a sum accumulator |
| 6 | Product of the Digits | Beginner | a product accumulator starting at 1 |
| 7 | Largest Digit | Beginner | best-so-far (largest) |
| 8 | Smallest Digit | Beginner | best-so-far (smallest), starting value 9 |
| 9 | Count the Even Digits | Beginner | `if` inside the loop |
| 10 | Count a Chosen Digit | Beginner | comparing each digit with a parameter |
| 11 | Zero Has One Digit | Beginner | `do...while` for the zero case |
| 12 | Add the Mirror | Beginner | reversing with `reversed * 10 + digit` |
| 13 | Digit at a Place | Beginner | position from the right, and "not enough digits" |
| 14 | The First Digit | Beginner | a loop that stops while two digits remain |
| 15 | Fix the Missing Floor | Beginner | the bug of dividing without `Math.floor` |
| 16 | Fix the Reverse | Beginner | the order of the build step |
| 17 | Sum the Odd Places | Beginner | a position counter and a parity test |
| 18 | Digits of Any Integer | Beginner | zero and negative numbers together |
| 19 | Are All Digits Even | Beginner | an "all" check with early `return false` |
| 20 | Last K Digits | Beginner | `% 100`, `% 1000`: a place value built by a loop |
| 21 | Describe a Number | Basic | several results from one pass |
| 22 | Palindrome Number | Basic | saving the original, reverse and compare |
| 23 | Armstrong Number | Basic | two passes: count digits, then sum powers |
| 24 | Digital Root | Basic | a loop inside a loop; a formula |
| 25 | Number from Digits | Basic | building a number from an array |
| 26 | Split into Digits | Basic | collecting digits in reading order |
| 27 | Digit from the Left | Basic | converting a left position to a right position |
| 28 | Remove a Digit | Basic | rebuilding in order with a place value |
| 29 | Swap First and Last | Basic | first, middle and last digit with place values |
| 30 | Strictly Increasing Digits | Basic | remembering the previous digit |
| 31 | Compare: Sum the Digits Two Ways | Intermediate | arithmetic versus text, with negatives |
| 32 | Reverse and Add | Intermediate | repeating reverse + add with a step limit |
| 33 | Happy Number | Intermediate | repeating a digit transformation until a stop rule |
| 34 | Compare: Reverse Two Ways | Intermediate | numbers keep no leading zeros; text does |
| 35 | Digit Tally | Intermediate | ten counters in an array |
| 36 | Second Largest Digit | Intermediate | two best-so-far variables |
| 37 | Largest Number from Digits | Intermediate | rebuilding a number from a tally |
| 38 | Alternating Digit Sum | Intermediate | signs from the left while peeling from the right |
| 39 | Self-Dividing Numbers | Intermediate | a digit test inside a range loop, guarding division by 0 |
| 40 | Digits Needed to Number the Pages | Intermediate | brute force versus counting by groups |
| 41 | Palindrome by Half Reversal | Medium | reversing only half the digits |
| 42 | Reverse a 32-bit Integer | Medium | sign, reverse and a range check |
| 43 | Kaprekar's Routine | Medium | digits to array, sort, build, repeat |
| 44 | Count the Carries | Medium | two numbers peeled together with a carry |
| 45 | Plus One on Digits | Medium | carrying through an array of digits |
| 46 | Barcode Check Digit | Medium | alternating weights from the right |
| 47 | Changes to a Palindrome | Medium | comparing digit pairs from both ends |
| 48 | Next Bigger Number | Medium | the next arrangement of the same digits |
| 49 | The Nth Digit | Medium | locating a digit in 123456789101112... |
| 50 | Count the Ones | Medium | brute force versus place-by-place counting |

## Problems

### Problem 01: Last Digit

- **Difficulty:** Beginner
- **Concepts:** `%`, remainder, the last digit
- **Problem description:** Write `lastDigitOf` so that it returns the last digit of a whole number, the digit in the ones place. The remainder after dividing by 10 is exactly that digit, because every other place in the number is worth a whole number of tens. This is the first of the two moves that every digit problem in this topic uses.
- **Input:** `n`, a whole number.
- **Output:** the ones digit of `n`, a number from 0 to 9.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  lastDigitOf(4705)
  Output: 5
  Input:  lastDigitOf(90)
  Output: 0
  ```

- **Explanation:** `4705` is 470 tens with 5 left over, so the remainder after dividing by 10 is 5. `90` divides by 10 exactly, so nothing is left over and the answer is 0.
- **Hints:**
  - **Hint 1:** Which operator gives what is left over after a division?
  - **Hint 2:** Which number must you divide by so that only the ones place is left over?
  - **Hint 3:** The answer is the remainder of `n` divided by 10. One line of code is enough.
- **Starter code:**

  ```js
  function lastDigitOf(n) {
    // TODO: return the last digit of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Drop the Last Digit

- **Difficulty:** Beginner
- **Concepts:** `/`, `Math.floor`, dropping a digit
- **Problem description:** Write `dropLastDigit` so that it returns the number with its last digit removed: `4705` becomes `470`. A one-digit number becomes `0`, and that is exactly how a digit loop knows it has run out of digits. This is the second of the two moves.
- **Input:** `n`, a whole number.
- **Output:** `n` without its last digit, as a whole number.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  dropLastDigit(4705)
  Output: 470
  Input:  dropLastDigit(7)
  Output: 0
  ```

- **Explanation:** `4705 / 10` is `470.5`, and rounding down gives 470. `7 / 10` is `0.7`, and rounding down gives 0.
- **Hints:**
  - **Hint 1:** Dividing by 10 moves every digit one place to the right. What happens to the last digit?
  - **Hint 2:** Division can leave a decimal part. Which `Math` function rounds down to a whole number?
  - **Hint 3:** Divide `n` by 10, then round the result down.
- **Starter code:**

  ```js
  function dropLastDigit(n) {
    // TODO: return n without its last digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Digits Right to Left

- **Difficulty:** Beginner
- **Concepts:** the peeling loop, a text accumulator
- **Problem description:** Write `digitsRightToLeft` so that it returns the digits of a number as text, starting with the last digit. The peeling loop produces the digits in exactly that order, so your job is to collect them: a text box starts as the empty text `''`, and each trip joins the new digit onto its end. Because the answer is text, zeros are kept.
- **Input:** `n`, a whole number.
- **Output:** a string with one character per digit of `n`, last digit first.
- **Constraints:** `1 <= n <= 1000000000` (zero is the special case of Problem 11).
- **Example:**

  ```text
  Input:  digitsRightToLeft(4705)
  Output: '5074'
  Input:  digitsRightToLeft(1200)
  Output: '0021'
  ```

- **Explanation:** Peeling 4705 gives 5, 0, 7, 4 in that order, which joins into `'5074'`. For 1200 the digits are 0, 0, 2, 1, and because the answer is text the two zeros stay: `'0021'`.
- **Hints:**
  - **Hint 1:** Which digit does the very first trip of the loop produce?
  - **Hint 2:** Start with `let text = '';`. Joining a number onto text with `+` appends it as a character.
  - **Hint 3:** Loop while `n > 0`: read `n % 10`, join it onto `text`, then drop the last digit. Return `text`.
- **Starter code:**

  ```js
  function digitsRightToLeft(n) {
    // TODO: peel the digits and join them into a text, last digit first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count the Digits

- **Difficulty:** Beginner
- **Concepts:** a counter in the peeling loop
- **Problem description:** Write `countDigits` so that it returns how many digits a number has. Use a counter that starts at 0 and goes up by one on every trip of the peeling loop: the loop runs once per digit, so the counter ends equal to the digit count. You do not need the digit's value here, only the fact that one exists.
- **Input:** `n`, a whole number.
- **Output:** the number of digits of `n`.
- **Constraints:** `1 <= n <= 1000000000` (zero is Problem 11).
- **Example:**

  ```text
  Input:  countDigits(4705)
  Output: 4
  Input:  countDigits(9)
  Output: 1
  ```

- **Explanation:** `4705` becomes 470, 47, 4 and 0 after four drops, so the loop runs four times. `9` becomes 0 after one drop.
- **Hints:**
  - **Hint 1:** How many times does the peeling loop run for a number with four digits?
  - **Hint 2:** Create `count` before the loop and add 1 inside it.
  - **Hint 3:** `count = 0`; while `n > 0`: `count = count + 1`, then drop the last digit; return `count`.
- **Starter code:**

  ```js
  function countDigits(n) {
    // TODO: count how many times the last digit can be dropped before n reaches 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Sum the Digits

- **Difficulty:** Beginner
- **Concepts:** a sum accumulator, the peeling loop
- **Problem description:** Write `sumOfDigits` so that it returns the total of all the digits of a number. A total box starts at 0 before the loop, and each trip adds the digit just read. This is the same accumulator you met before, now fed by digits instead of by a counter.
- **Input:** `n`, a whole number.
- **Output:** the sum of the digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  sumOfDigits(4705)
  Output: 16
  Input:  sumOfDigits(0)
  Output: 0
  ```

- **Explanation:** The digits of 4705 are 5, 0, 7 and 4, and `5 + 0 + 7 + 4 = 16`. For `0` the loop body never runs, so the total keeps its starting value 0, which is the right answer here.
- **Hints:**
  - **Hint 1:** Where must the total live so that it remembers the digits from earlier trips?
  - **Hint 2:** Read the digit with `% 10` **before** you drop it.
  - **Hint 3:** `total = 0`; while `n > 0`: `digit = n % 10`, `total = total + digit`, drop the last digit; return `total`.
- **Starter code:**

  ```js
  function sumOfDigits(n) {
    // TODO: add up every digit of n and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Product of the Digits

- **Difficulty:** Beginner
- **Concepts:** a product accumulator, starting value 1
- **Problem description:** Write `productOfDigits` so that it returns the digits of a number multiplied together. The product box must start at `1`, not `0`: multiplying by 0 would wipe out everything. A zero digit anywhere in the number correctly makes the whole product 0.
- **Input:** `n`, a whole number.
- **Output:** the product of the digits of `n`.
- **Constraints:** `1 <= n <= 1000000000` (the number `0` would need special care, because the loop never runs for it).
- **Example:**

  ```text
  Input:  productOfDigits(234)
  Output: 24
  Input:  productOfDigits(4705)
  Output: 0
  ```

- **Explanation:** `2 * 3 * 4 = 24`. `4705` contains the digit 0, so the product is 0.
- **Hints:**
  - **Hint 1:** What starting value leaves a product unchanged when you multiply by it?
  - **Hint 2:** The loop shape is the same as for a sum; only the starting value and the operator change.
  - **Hint 3:** `product = 1`; while `n > 0`: multiply `product` by the digit, then drop the last digit; return `product`.
- **Starter code:**

  ```js
  function productOfDigits(n) {
    // TODO: multiply all the digits of n together and return the product
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Largest Digit

- **Difficulty:** Beginner
- **Concepts:** best-so-far, comparing each digit
- **Problem description:** Write `largestDigit` so that it returns the biggest digit of a number. Keep a box called `largest`. Each trip compares the new digit with the box and replaces the box only if the digit is bigger. Because every digit is at least 0, starting the box at 0 is safe.
- **Input:** `n`, a whole number.
- **Output:** the largest digit of `n`, from 0 to 9.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  largestDigit(4705)
  Output: 7
  Input:  largestDigit(3333)
  Output: 3
  ```

- **Explanation:** The digits of 4705 are 5, 0, 7 and 4. The best so far goes 5, 5, 7, 7, so the answer is 7. In 3333 the box becomes 3 on the first trip and stays 3.
- **Hints:**
  - **Hint 1:** What must the box hold before the first digit is looked at?
  - **Hint 2:** Use an `if` inside the loop that only changes `largest` when `digit > largest`.
  - **Hint 3:** `largest = 0`; each trip: read the digit; if it is bigger than `largest`, store it; then drop the last digit.
- **Starter code:**

  ```js
  function largestDigit(n) {
    // TODO: return the biggest digit of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Smallest Digit

- **Difficulty:** Beginner
- **Concepts:** best-so-far, the starting value 9
- **Problem description:** Write `smallestDigit` so that it returns the smallest digit of a number. The mirror image of Problem 07 has a trap: a `smallest` box that starts at 0 can never be beaten, so the answer would always be 0. It must start **above** every possible digit, which is `9`.
- **Input:** `n`, a whole number.
- **Output:** the smallest digit of `n`, from 0 to 9.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  smallestDigit(5391)
  Output: 1
  Input:  smallestDigit(99)
  Output: 9
  ```

- **Explanation:** The digits of 5391 are 1, 9, 3 and 5, and the smallest is 1. For 99 no digit is smaller than the starting value 9, so 9 stays, which is correct.
- **Hints:**
  - **Hint 1:** Which starting value cannot be smaller than any digit?
  - **Hint 2:** Replace the box only when the new digit is smaller than it.
  - **Hint 3:** `smallest = 9`; each trip: read the digit; if `digit < smallest`, store it; drop the last digit.
- **Starter code:**

  ```js
  function smallestDigit(n) {
    // TODO: return the smallest digit of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Count the Even Digits

- **Difficulty:** Beginner
- **Concepts:** a conditional counter, even and odd
- **Problem description:** Write `countEvenDigits` so that it returns how many digits of a number are even (0, 2, 4, 6 or 8). Zero is even. The counter goes up only on trips where the digit passes the test `digit % 2 === 0`.
- **Input:** `n`, a whole number.
- **Output:** the number of even digits in `n`.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countEvenDigits(4705)
  Output: 2
  Input:  countEvenDigits(1357)
  Output: 0
  ```

- **Explanation:** In 4705 the even digits are 4 and 0, so the answer is 2. In 1357 every digit is odd.
- **Hints:**
  - **Hint 1:** How do you test whether a number is even using `%`?
  - **Hint 2:** Put the test in an `if` inside the loop and add to the counter only when it is true.
  - **Hint 3:** `count = 0`; each trip: read the digit; if `digit % 2 === 0`, add 1 to `count`; drop the last digit.
- **Starter code:**

  ```js
  function countEvenDigits(n) {
    // TODO: count the digits of n that are even
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count a Chosen Digit

- **Difficulty:** Beginner
- **Concepts:** comparing each digit with a parameter
- **Problem description:** Write `countChosenDigit` so that it returns how many times a chosen digit appears in a number. The function has two inputs: the number to take apart and the digit to look for. This is the loop of Problem 09 with a different test, `digit === chosen`.
- **Input:** `n`, a whole number; `chosen`, a single digit from 0 to 9.
- **Output:** how many digits of `n` equal `chosen`.
- **Constraints:** `1 <= n <= 1000000000`, `0 <= chosen <= 9`.
- **Example:**

  ```text
  Input:  countChosenDigit(70707, 7)
  Output: 3
  Input:  countChosenDigit(4705, 9)
  Output: 0
  ```

- **Explanation:** 70707 has the digit 7 three times (first, third and fifth). 4705 has no 9, so the counter never moves.
- **Hints:**
  - **Hint 1:** Which comparison says "this digit is the one I am looking for"?
  - **Hint 2:** Use `===` between the digit and `chosen`.
  - **Hint 3:** `count = 0`; each trip: read the digit; if it equals `chosen`, add 1; drop the last digit.
- **Starter code:**

  ```js
  function countChosenDigit(n, chosen) {
    // TODO: count how many digits of n are equal to chosen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Zero Has One Digit

- **Difficulty:** Beginner
- **Concepts:** `do...while`, the zero case
- **Problem description:** The number `0` has exactly one digit, the digit 0. Predict first: what would the `while (n > 0)` counting loop of Problem 04 return for `0`? Then write `countDigitsWithZero`, which counts the digits of any whole number from 0 up, and returns 1 for 0. Use a loop whose body runs once before the first check.
- **Input:** `n`, a whole number.
- **Output:** the number of digits of `n` (1 for `0`).
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countDigitsWithZero(0)
  Output: 1
  Input:  countDigitsWithZero(4705)
  Output: 4
  ```

- **Explanation:** A plain `while (n > 0)` fails its first check for 0 and counts nothing, so it says 0 digits. A `do...while` counts first and asks afterwards, so `0` is counted once. For 4705 both loops agree: four trips.
- **Hints:**
  - **Hint 1:** How many times does the body of `while (n > 0)` run when `n` is 0?
  - **Hint 2:** Which loop checks its condition **after** the body?
  - **Hint 3:** `count = 0`; do: add 1 to `count`, drop the last digit; while `n > 0`; return `count`.
- **Starter code:**

  ```js
  function countDigitsWithZero(n) {
    // TODO: count the digits of n, so that 0 counts as one digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Add the Mirror

- **Difficulty:** Beginner
- **Concepts:** reversing with `reversed * 10 + digit`, saving the original
- **Problem description:** The **mirror** of a number is its digits in the opposite order: the mirror of `4705` is `5074`. Write `numberPlusMirror` so that it returns the number plus its mirror. Build the mirror like a calculator display: start at 0, and on every trip shift what you have one place left and put the new digit in the ones place. The loop uses `n` up, so keep a copy of the original for the final addition.
- **Input:** `n`, a whole number.
- **Output:** `n` plus the number whose digits are those of `n` in reverse order.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  numberPlusMirror(4705)
  Output: 9779
  Input:  numberPlusMirror(120)
  Output: 141
  ```

- **Explanation:** The mirror of 4705 is 5074, and `4705 + 5074 = 9779`. The mirror of 120 is `021`, which is the number 21 because a number cannot keep a leading zero, so the answer is `120 + 21 = 141`.
- **Hints:**
  - **Hint 1:** Press the digits 5, 0, 7, 4 on a calculator: what does the display show after each press?
  - **Hint 2:** Each trip does `mirror = mirror * 10 + digit`. What will `n` be when the loop ends?
  - **Hint 3:** `original = n`; `mirror = 0`; peel the digits and build `mirror`; return `original + mirror`.
- **Starter code:**

  ```js
  function numberPlusMirror(n) {
    // TODO: build the reversed number, then return n plus that number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Digit at a Place

- **Difficulty:** Beginner
- **Concepts:** position from the right, "not enough digits"
- **Problem description:** Positions are counted from the **right**: place 1 is the ones digit, place 2 the tens digit, and so on. Write `digitAtPlace` so that it returns the digit at a given place, or `-1` if the number does not have that many digits. Be careful with `0`: it has one digit, so place 1 is `0` but place 2 does not exist.
- **Input:** `n`, a whole number; `place`, a whole number counted from the right, starting at 1.
- **Output:** the digit at that place, or `-1` when there is none.
- **Constraints:** `0 <= n <= 1000000000`, `1 <= place <= 20`.
- **Example:**

  ```text
  Input:  digitAtPlace(4705, 3)
  Output: 7
  Input:  digitAtPlace(4705, 5)
  Output: -1
  ```

- **Explanation:** In 4705 the places from the right hold 5, 0, 7, 4, so place 3 holds 7. There is no fifth place, so the answer is `-1`.
- **Hints:**
  - **Hint 1:** To reach place 3, how many digits must you drop first?
  - **Hint 2:** After dropping `place - 1` digits, what does `n` equal when the number was too short?
  - **Hint 3:** Drop `place - 1` times. If `n` is 0 and `place` is bigger than 1, return -1. Otherwise return `n % 10`.
- **Starter code:**

  ```js
  function digitAtPlace(n, place) {
    // TODO: return the digit at that place from the right, or -1 if there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: The First Digit

- **Difficulty:** Beginner
- **Concepts:** a loop that stops while two digits remain
- **Problem description:** Write `firstDigit` so that it returns the leftmost digit of a number. The peeling loop gives you the digits right to left, so the first digit is the **last** one to appear. Instead of `n > 0`, keep dropping digits only while the number still has two or more digits, which means `n >= 10`. What is left is the first digit.
- **Input:** `n`, a whole number.
- **Output:** the first (leftmost) digit of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  firstDigit(4705)
  Output: 4
  Input:  firstDigit(9)
  Output: 9
  ```

- **Explanation:** 4705 becomes 470, then 47, then 4. Now `4 >= 10` is false, so the loop stops and 4 is the answer. 9 is already a single digit, so the loop never runs.
- **Hints:**
  - **Hint 1:** What does dropping digits one at a time leave you with at the very end?
  - **Hint 2:** What condition says "more than one digit left"?
  - **Hint 3:** While `n >= 10`, set `n` to `Math.floor(n / 10)`. Then return `n`.
- **Starter code:**

  ```js
  function firstDigit(n) {
    // TODO: drop digits while two or more remain, then return what is left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Missing Floor

- **Difficulty:** Beginner
- **Concepts:** the bug of dividing by 10 without `Math.floor`
- **Problem description:** `fixedDigitSum(n)` should add up the digits of `n`. A student wrote this version, and for `123` it returns `6.666666666666668` instead of `6`:

  ```text
  function brokenDigitSum(n) {
    let total = 0;
    while (n > 0) {
      total = total + n % 10;
      n = n / 10;
    }
    return total;
  }
  ```

  The line `n = n / 10` keeps the decimals, so `n` becomes 12.3, then 1.23, then 0.123, and the remainders are decimals too. The loop even runs over 300 times before `n` finally underflows to 0. It is safe to run but gives nonsense. Write a corrected version in the starter function.
- **Input:** `n`, a whole number.
- **Output:** the sum of the digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  fixedDigitSum(123)
  Output: 6
  Input:  fixedDigitSum(4705)
  Output: 16
  ```

- **Explanation:** The digits of 123 are 3, 2 and 1, and their sum is 6. The fix keeps `n` a whole number at every step, so `n % 10` is always a real digit.
- **Hints:**
  - **Hint 1:** What is `123 / 10` in JavaScript? Is it a number you can read a digit from?
  - **Hint 2:** Which `Math` function turns 12.3 into 12?
  - **Hint 3:** Change only one line: `n = Math.floor(n / 10);`.
- **Starter code:**

  ```js
  function fixedDigitSum(n) {
    // TODO: write the digit sum again, this time keeping n a whole number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Reverse

- **Difficulty:** Beginner
- **Concepts:** the order of the build step, `reversed * 10 + digit`
- **Problem description:** `fixedReverse(n)` should return the digits of `n` in the opposite order as a number: `4705` becomes `5074`. A student wrote this version, and for `4705` it returns `160`:

  ```text
  function brokenReverse(n) {
    let reversed = 0;
    while (n > 0) {
      const digit = n % 10;
      reversed = digit * 10 + reversed;
      n = Math.floor(n / 10);
    }
    return reversed;
  }
  ```

  The line `reversed = digit * 10 + reversed` shifts the **new** digit one place left instead of shifting the digits collected so far. Think of the calculator: pressing a key moves the old display left, not the new key. Write a corrected version in the starter function.
- **Input:** `n`, a whole number.
- **Output:** the number whose digits are those of `n` in reverse order (leading zeros vanish).
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  fixedReverse(4705)
  Output: 5074
  Input:  fixedReverse(1200)
  Output: 21
  ```

- **Explanation:** The digits arrive as 5, 0, 7, 4, and the display goes 5, 50, 507, 5074. For 1200 they arrive as 0, 0, 2, 1 and the display goes 0, 0, 2, 21.
- **Hints:**
  - **Hint 1:** After the first digit 5, which number should be multiplied by 10 when the next digit 0 arrives?
  - **Hint 2:** The old display moves left. The new digit goes into the ones place.
  - **Hint 3:** Change only one line: `reversed = reversed * 10 + digit;`.
- **Starter code:**

  ```js
  function fixedReverse(n) {
    // TODO: reverse the digits of n, shifting the digits collected so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Sum the Odd Places

- **Difficulty:** Beginner
- **Concepts:** a position counter, a parity test
- **Problem description:** Number the digits 1, 2, 3, ... starting from the **right**: the ones digit is place 1, the tens digit is place 2, and so on. Write `sumOddPlaces` so that it adds the digits at the odd places (1, 3, 5, ...) and ignores the others. Run a second counter, `place`, next to the digit: it starts at 1 and goes up by 1 on every trip. Checksums such as card and barcode numbers work this way.
- **Input:** `n`, a whole number.
- **Output:** the sum of the digits at odd places.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  sumOddPlaces(12345)
  Output: 9
  Input:  sumOddPlaces(4705)
  Output: 12
  ```

- **Explanation:** In 12345 the digits from the right are 5, 4, 3, 2, 1 at places 1 to 5. The odd places hold 5, 3 and 1, and their sum is 9. In 4705 places 1 and 3 hold 5 and 7, which add to 12.
- **Hints:**
  - **Hint 1:** Which box tells you the place of the digit you are looking at?
  - **Hint 2:** A place is odd when `place % 2 === 1`.
  - **Hint 3:** `place = 1`; each trip: read the digit; if `place` is odd, add the digit to `total`; add 1 to `place`; drop the last digit.
- **Starter code:**

  ```js
  function sumOddPlaces(n) {
    // TODO: add the digits at places 1, 3, 5, ... counted from the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Digits of Any Integer

- **Difficulty:** Beginner
- **Concepts:** `Math.abs`, `do...while`, zero and negatives together
- **Problem description:** Write `countDigitsOfInteger` so that it returns the number of digits of **any** whole number, negative ones and zero included. The minus sign is not a digit, so `-482` has 3 digits, and `0` has 1. Two special cases meet in this one function: a plain `while (n > 0)` loop gets both wrong. Remove the sign once at the top, then count with a loop that runs at least once.
- **Input:** `n`, a whole number that may be negative or zero.
- **Output:** the number of digits of `n`, not counting a minus sign.
- **Constraints:** `-1000000000 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countDigitsOfInteger(-482)
  Output: 3
  Input:  countDigitsOfInteger(0)
  Output: 1
  ```

- **Explanation:** `Math.abs(-482)` is 482, which has three digits. For 0 the `do...while` body runs once before its first check, so the answer is 1.
- **Hints:**
  - **Hint 1:** What does `Math.abs(-482)` return?
  - **Hint 2:** Which loop counts the digit 0 once?
  - **Hint 3:** `remaining = Math.abs(n)`; do: add 1 to `count`, drop the last digit of `remaining`; while `remaining > 0`.
- **Starter code:**

  ```js
  function countDigitsOfInteger(n) {
    // TODO: count the digits of n, ignoring the sign, so that 0 has one digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Are All Digits Even

- **Difficulty:** Beginner
- **Concepts:** an "all" check, early `return false`
- **Problem description:** Write `allDigitsEven` so that it returns `true` when every digit of the number is even and `false` otherwise. One odd digit settles the question, so return `false` from **inside** the loop as soon as you meet one. If the loop finishes, no odd digit was found, and the answer is `true`. For `0` there is no odd digit either, and 0 is even, so the answer is `true`.
- **Input:** `n`, a whole number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  allDigitsEven(2468)
  Output: true
  Input:  allDigitsEven(2461)
  Output: false
  ```

- **Explanation:** Every digit of 2468 is even. In 2461 the first digit read is 1, which is odd, so the function can answer `false` right away without looking at the rest.
- **Hints:**
  - **Hint 1:** Does one odd digit settle the answer, or must you look at all of them?
  - **Hint 2:** A `return` inside the loop leaves the whole function.
  - **Hint 3:** While `n > 0`: if the digit is odd, return `false`; drop the last digit. After the loop, return `true`.
- **Starter code:**

  ```js
  function allDigitsEven(n) {
    // TODO: return false as soon as an odd digit appears, true otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Last K Digits

- **Difficulty:** Beginner
- **Concepts:** `% 100`, `% 1000`, a place value built by a loop
- **Problem description:** `n % 10` is the last digit; `n % 100` is the last **two** digits as a number; `n % 1000` is the last three. Write `lastKDigits` so that it returns the number made by the last `k` digits of `n`. Build the divisor (10 to the power `k`) with a loop that multiplies a box by 10, `k` times. If a number has fewer than `k` digits, the answer is the whole number. Leading zeros vanish: the last two digits of 4705 are `05`, which is the number 5.
- **Input:** `n`, a whole number; `k`, how many digits to keep.
- **Output:** the number formed by the last `k` digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`, `1 <= k <= 9`.
- **Example:**

  ```text
  Input:  lastKDigits(4705, 3)
  Output: 705
  Input:  lastKDigits(4705, 2)
  Output: 5
  ```

- **Explanation:** For `k = 3` the divisor is 1000, and `4705 % 1000` is 705. For `k = 2` the divisor is 100, and `4705 % 100` is 5, because 4705 is 47 hundreds with 5 left over.
- **Hints:**
  - **Hint 1:** Which number must you divide by so that the remainder keeps exactly the last three digits?
  - **Hint 2:** Start a box at 1 and multiply it by 10 inside a loop that runs `k` times.
  - **Hint 3:** `divisor = 1`; repeat `k` times: `divisor = divisor * 10`; return `n % divisor`.
- **Starter code:**

  ```js
  function lastKDigits(n, k) {
    // TODO: build 10 to the power k with a loop, then return the remainder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Describe a Number

- **Difficulty:** Basic
- **Concepts:** several results from one pass, returning an object, sign and zero together
- **Problem description:** Write `describeNumber` so that one pass over the digits tells you three facts about a whole number: whether it is negative, how many digits it has, and the sum of its digits. A function can return only one value, but that value can be an object holding several. Handle the sign **before** you take `Math.abs`, because afterwards the information is gone, and make sure `0` counts as one digit.
- **Input:** `n`, a whole number that may be negative or zero.
- **Output:** an object `{ negative, digitCount, digitSum }`: a boolean, a count and a sum. The sum ignores the sign.
- **Constraints:** `-1000000000 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  describeNumber(-482)
  Output: { negative: true, digitCount: 3, digitSum: 14 }
  Input:  describeNumber(0)
  Output: { negative: false, digitCount: 1, digitSum: 0 }
  ```

- **Explanation:** `-482` is below zero, has the digits 4, 8 and 2 (three of them), and `4 + 8 + 2 = 14`. Zero is not negative, has one digit, and the digit sum is 0.
- **Hints:**
  - **Hint 1:** Which fact must you record before the sign is removed?
  - **Hint 2:** Two accumulators, a count and a sum, can both be updated in the same loop.
  - **Hint 3:** `negative = n < 0`; `remaining = Math.abs(n)`; do: add the digit to `digitSum`, add 1 to `digitCount`, drop the last digit; while `remaining > 0`.
- **Starter code:**

  ```js
  function describeNumber(n) {
    // TODO: return { negative, digitCount, digitSum } for n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Palindrome Number

- **Difficulty:** Basic
- **Concepts:** saving the original, reversing and comparing, a guard for negatives
- **Problem description:** A **palindromic number** reads the same forwards and backwards, like `1221`. Write `isPalindromeNumber`. Reverse the digits (as in Problem 12), and compare the result with the **original**, which you must save first because the loop uses `n` up. A negative number is never a palindrome, because the minus sign would have to appear at the end as well.
- **Input:** `n`, a whole number that may be negative.
- **Output:** `true` if the digits read the same in both directions, otherwise `false`.
- **Constraints:** `-1000000000 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isPalindromeNumber(1221)
  Output: true
  Input:  isPalindromeNumber(10)
  Output: false
  ```

- **Explanation:** The reverse of 1221 is 1221, which equals the original. The reverse of 10 is 1, which is not 10. A number that ends in 0 can never be a palindrome (except 0 itself), because its reverse would be shorter.
- **Hints:**
  - **Hint 1:** What do you compare the reversed number with, if the loop has already used `n` up?
  - **Hint 2:** Handle negative numbers first, with an early `return false`.
  - **Hint 3:** If `n < 0` return `false`; `original = n`; build `reversed` by peeling; return `reversed === original`.
- **Starter code:**

  ```js
  function isPalindromeNumber(n) {
    // TODO: reverse the digits and compare with the original number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Armstrong Number

- **Difficulty:** Basic
- **Concepts:** two passes over the digits, the power operator `**`
- **Problem description:** An **Armstrong number** equals the sum of its digits, each raised to the power of **how many digits the number has**. `153` has three digits and `1**3 + 5**3 + 3**3 = 1 + 125 + 27 = 153`. Write `isArmstrongNumber`. You need the digit count **before** you can add any powers, so take two passes: one to count, one to add `digit ** count`. Save the original for the final comparison.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is an Armstrong number, otherwise `false`.
- **Constraints:** `0 <= n <= 1000000000`. (By this definition `0` and every single digit are Armstrong numbers.)
- **Example:**

  ```text
  Input:  isArmstrongNumber(153)
  Output: true
  Input:  isArmstrongNumber(154)
  Output: false
  ```

- **Explanation:** For 153 the digit count is 3, and `1 + 125 + 27 = 153`, which equals the number. For 154 the sum is `1 + 125 + 64 = 190`, which does not.
- **Hints:**
  - **Hint 1:** Why can you not start adding powers during the very first pass?
  - **Hint 2:** Count the digits with a `do...while` on a copy, then peel the original number a second time.
  - **Hint 3:** `count` = number of digits; then `sum = sum + digit ** count` for every digit; return `sum === original`.
- **Starter code:**

  ```js
  function isArmstrongNumber(n) {
    // TODO: count the digits, then add each digit raised to that power
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Digital Root

- **Difficulty:** Basic
- **Concepts:** a loop inside a loop, repeating a digit sum until one digit is left
- **Problem description:** The **digital root** of a number is what you get by adding its digits, then adding the digits of that sum, and so on until a single digit remains. `38` gives `3 + 8 = 11`, then `1 + 1 = 2`, so the digital root is 2. Write `digitalRoot`. The outer loop keeps going while the number has two or more digits; the inner loop is the digit sum you already know.
- **Input:** `n`, a whole number.
- **Output:** the single digit that remains (0 for `0`).
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitalRoot(38)
  Output: 2
  Input:  digitalRoot(9875)
  Output: 2
  ```

- **Explanation:** 9875 becomes `9 + 8 + 7 + 5 = 29`, then `2 + 9 = 11`, then `1 + 1 = 2`. Since 2 has one digit, the process stops.
- **Hints:**
  - **Hint 1:** When does the whole process stop? Write that as a condition on `n`.
  - **Hint 2:** Inside the outer loop, build a fresh `sum` from 0 and replace `n` with it.
  - **Hint 3:** While `n >= 10`: `sum = 0`; peel `n` adding digits to `sum`; then `n = sum`. Return `n`.
- **Starter code:**

  ```js
  function digitalRoot(n) {
    // TODO: repeat the digit sum until n has a single digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Number from Digits

- **Difficulty:** Basic
- **Concepts:** building a number from an array of digits, `value * 10 + digit`
- **Problem description:** Write `numberFromDigits` so that it turns a list of digits, written in reading order, into the number they spell: `[4, 7, 0, 5]` becomes `4705`. This is the calculator again: press the digits one after the other, and each press does `result = result * 10 + digit`. This time the digits come from an array, in reading order, so no reversing happens.
- **Input:** `digits`, an array of whole numbers, each from 0 to 9, most significant digit first.
- **Output:** the number that the digits spell. An empty array gives 0.
- **Constraints:** `0 <= digits.length <= 9`.
- **Example:**

  ```text
  Input:  numberFromDigits([4, 7, 0, 5])
  Output: 4705
  Input:  numberFromDigits([0, 0, 3])
  Output: 3
  ```

- **Explanation:** The display goes 4, 47, 470, 4705. For `[0, 0, 3]` it goes 0, 0, 3: leading zeros disappear because they add nothing.
- **Hints:**
  - **Hint 1:** What does the calculator display show after each digit is pressed?
  - **Hint 2:** Visit the array with `for (const digit of digits)`.
  - **Hint 3:** `result = 0`; for each digit, `result = result * 10 + digit`; return `result`.
- **Starter code:**

  ```js
  function numberFromDigits(digits) {
    // TODO: build the number that the digits spell, first digit first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Split into Digits

- **Difficulty:** Basic
- **Concepts:** collecting digits in an array, `unshift`, reading order
- **Problem description:** Write `splitIntoDigits` so that it returns the digits of a number as an array, in **reading order**: `4705` becomes `[4, 7, 0, 5]`. The peeling loop produces the digits right to left, so each new digit belongs at the **front** of the list. `0` is the digit `0`, so its answer is `[0]`, not an empty array.
- **Input:** `n`, a whole number.
- **Output:** an array of digits, leftmost digit first.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  splitIntoDigits(4705)
  Output: [4, 7, 0, 5]
  Input:  splitIntoDigits(0)
  Output: [0]
  ```

- **Explanation:** The loop reads 5, 0, 7, 4 in that order. Adding each one to the front gives `[5]`, `[0, 5]`, `[7, 0, 5]` and `[4, 7, 0, 5]`.
- **Hints:**
  - **Hint 1:** The first digit you read is the **last** digit of the answer. Which end of the list should each new digit go to?
  - **Hint 2:** `digits.unshift(digit)` adds at the front; `digits.push(digit)` adds at the end.
  - **Hint 3:** `digits = []`; do: `unshift` the last digit, drop it; while `n > 0`. Return `digits`.
- **Starter code:**

  ```js
  function splitIntoDigits(n) {
    // TODO: return the digits of n as an array, leftmost digit first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Digit from the Left

- **Difficulty:** Basic
- **Concepts:** converting a left position into a right position, combining two loops
- **Problem description:** Write `digitFromLeft` so that it returns the digit at a position counted from the **left**: position 1 is the leftmost digit. The peeling loop only knows positions from the right, so first count the digits. The digit at position `p` from the left has `digitCount - p` digits to its right, and that is how many digits to drop before you read it. If the number has fewer than `p` digits, return `-1`.
- **Input:** `n`, a whole number; `position`, counted from the left, starting at 1.
- **Output:** the digit at that position, or `-1` if there is none.
- **Constraints:** `0 <= n <= 1000000000`, `1 <= position <= 20`.
- **Example:**

  ```text
  Input:  digitFromLeft(4705, 3)
  Output: 0
  Input:  digitFromLeft(4705, 5)
  Output: -1
  ```

- **Explanation:** 4705 has 4 digits, and the third from the left is 0. There are `4 - 3 = 1` digits to its right, so drop one digit (giving 470) and read the last digit of that (0). Position 5 does not exist.
- **Hints:**
  - **Hint 1:** You cannot know how many digits sit to the right of a position without first knowing how many digits there are.
  - **Hint 2:** Count the digits with a `do...while` so that `0` counts as one. Then compare `position` with the count.
  - **Hint 3:** If `position > digitCount` return -1. Otherwise drop `digitCount - position` digits and return `n % 10`.
- **Starter code:**

  ```js
  function digitFromLeft(n, position) {
    // TODO: count the digits, then return the digit at that position from the left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Remove a Digit

- **Difficulty:** Basic
- **Concepts:** rebuilding a number in the same order with a place value
- **Problem description:** Write `removeDigit` so that it deletes **every** occurrence of a chosen digit from a number and returns what remains, keeping the other digits in their original order: removing the 0s from `40504` leaves `454`. If nothing remains, return 0. Peeling goes right to left, so rebuild with a place value: a kept digit is added as `digit * place`, and only then does `place` grow by a factor of 10.
- **Input:** `n`, a whole number; `unwanted`, a single digit from 0 to 9.
- **Output:** the number formed by the remaining digits, in order (0 if none remain).
- **Constraints:** `0 <= n <= 1000000000`, `0 <= unwanted <= 9`.
- **Example:**

  ```text
  Input:  removeDigit(40504, 0)
  Output: 454
  Input:  removeDigit(777, 7)
  Output: 0
  ```

- **Explanation:** From 40504, the 0s are skipped and the digits 4, 5, 4 remain: 454. In 777 every digit is a 7, so nothing remains and the result is 0.
- **Hints:**
  - **Hint 1:** What would `reversed * 10 + digit` produce here? Why is it the wrong direction?
  - **Hint 2:** Start `place` at 1. The first kept digit is the ones digit of the answer.
  - **Hint 3:** If `digit` is not `unwanted`: `built = built + digit * place`, then `place = place * 10`. Skip the unwanted digits without touching `place`.
- **Starter code:**

  ```js
  function removeDigit(n, unwanted) {
    // TODO: return n with every digit equal to unwanted removed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Swap First and Last

- **Difficulty:** Basic
- **Concepts:** first, middle and last digit, place values
- **Problem description:** Write `swapFirstAndLast` so that it returns the number you get by exchanging its first and last digits: `4705` becomes `5704`. You need three pieces: the **first** digit (find the place value of the leftmost digit, then divide), the **last** digit (`% 10`), and the **middle** part between them. Then put the pieces back together with place values. A one-digit number is returned unchanged. When the first digit moves to the end and the last becomes the first, a leading zero disappears (`120` becomes `021`, which is 21).
- **Input:** `n`, a whole number.
- **Output:** the number with its first and last digits exchanged.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  swapFirstAndLast(4705)
  Output: 5704
  Input:  swapFirstAndLast(120)
  Output: 21
  ```

- **Explanation:** In 4705 the first digit is 4 and the last is 5, with 70 in the middle, so the result is `5 * 1000 + 70 * 10 + 4 = 5704`. In 120 the first digit is 1, the last is 0, and the middle is 2: `0 * 100 + 2 * 10 + 1 = 21`.
- **Hints:**
  - **Hint 1:** Which place value does the first digit have in 4705? Which in 120?
  - **Hint 2:** Build `place` by multiplying by 10 while `place * 10 <= n`.
  - **Hint 3:** `first = Math.floor(n / place)`, `last = n % 10`, `middle = Math.floor((n % place) / 10)`. The answer is `last * place + middle * 10 + first`.
- **Starter code:**

  ```js
  function swapFirstAndLast(n) {
    // TODO: exchange the first and last digits of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Strictly Increasing Digits

- **Difficulty:** Basic
- **Concepts:** remembering the previous digit, an early `return false`
- **Problem description:** Write `hasStrictlyIncreasingDigits` so that it returns `true` when every digit is **bigger** than the digit on its left: `1357` passes, `1337` fails (the second 3 is not bigger than the first), and `4705` fails. A single digit passes. Peeling goes right to left, so turn the rule around: each digit you read must be **smaller** than the one read just before. Keep that one in a box called `previous`, starting at 10, which is bigger than any digit.
- **Input:** `n`, a whole number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  hasStrictlyIncreasingDigits(1357)
  Output: true
  Input:  hasStrictlyIncreasingDigits(1337)
  Output: false
  ```

- **Explanation:** For 1337 the digits read are 7, 3, 3, 1. The second 3 is not smaller than the first 3, so the answer is `false`. For 1357 the digits read are 7, 5, 3, 1, each smaller than the last.
- **Hints:**
  - **Hint 1:** Which digit do you read first? What should `previous` hold before that?
  - **Hint 2:** Compare with `digit >= previous`. Why `>=` and not `>`?
  - **Hint 3:** `previous = 10`; each trip: read the digit; if `digit >= previous` return `false`; set `previous = digit`; drop the last digit. After the loop, return `true`.
- **Starter code:**

  ```js
  function hasStrictlyIncreasingDigits(n) {
    // TODO: return true only if each digit is bigger than the digit to its left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Compare: Sum the Digits Two Ways

- **Difficulty:** Intermediate
- **Concepts:** arithmetic versus the text shortcut, `String`, `Number`, negatives
- **Problem description:** **This is a comparison problem: the string shortcut is allowed here, and only in this problem and Problem 34.** Write `sumDigitsTwoWays` so that it returns an object with two answers that must agree. `byMath` uses the peeling loop on `Math.abs(n)`. `byText` converts the number with `String(n)`, visits the characters by position, **skips the minus sign**, converts each other character back to a number with `Number(character)`, and adds them up. Joining a character straight onto a total with `+` would glue text together (Mistake 6 in the lesson).
- **Input:** `n`, a whole number that may be negative or zero.
- **Output:** an object `{ byMath, byText }`, both numbers, both equal to the sum of the digits of `n`.
- **Constraints:** `-1000000000 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  sumDigitsTwoWays(4705)
  Output: { byMath: 16, byText: 16 }
  Input:  sumDigitsTwoWays(-305)
  Output: { byMath: 8, byText: 8 }
  ```

- **Explanation:** `String(-305)` is `'-305'`, four characters. The text way must skip the first one and then adds 3, 0 and 5. The arithmetic way never sees a minus sign, because `Math.abs` removed it.
- **Hints:**
  - **Hint 1:** How many characters does `String(-305)` have, and is the first one a digit?
  - **Hint 2:** `text[index]` is a character such as `'3'`. `Number('3')` is the number 3.
  - **Hint 3:** For the text way, loop `index` from 0 to `text.length - 1`; when the character is `'-'`, skip it with `continue`; otherwise add `Number(character)`.
- **Starter code:**

  ```js
  function sumDigitsTwoWays(n) {
    // TODO: return { byMath, byText }, both equal to the digit sum of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Reverse and Add

- **Difficulty:** Intermediate
- **Concepts:** combining reverse and palindrome checks, repeating with a step limit
- **Problem description:** Start with a number. If it is a palindrome, stop. Otherwise add its reverse to it and look again. Count the additions: `87` becomes `87 + 78 = 165`, then `165 + 561 = 726`, then `726 + 627 = 1353`, then `1353 + 3531 = 4884`, a palindrome, after 4 additions. Some numbers (196 is famous) may never reach a palindrome, so write `stepsToPalindrome` with a **step limit**: if no palindrome appears within `maxSteps` additions, return `-1`.
- **Input:** `n`, a whole number; `maxSteps`, how many additions are allowed.
- **Output:** the number of additions needed, or `-1` if more than `maxSteps` are needed.
- **Constraints:** `0 <= n <= 1000`, `0 <= maxSteps <= 25`.
- **Example:**

  ```text
  Input:  stepsToPalindrome(87, 10)
  Output: 4
  Input:  stepsToPalindrome(196, 5)
  Output: -1
  ```

- **Explanation:** 87 needs 4 additions, which is within the limit of 10. 196 has not become a palindrome after 5 additions (the fifth result is 52514), so the answer is `-1`. A number that is already a palindrome needs 0 steps.
- **Hints:**
  - **Hint 1:** Write two small helper functions first: one that reverses a number, and one that says whether it is a palindrome.
  - **Hint 2:** Loop while the number is **not** a palindrome. Stop with `-1` when the step count has reached `maxSteps`.
  - **Hint 3:** `steps = 0`; while `n` is not a palindrome: if `steps === maxSteps` return -1; `n = n + reverse(n)`; add 1 to `steps`. Return `steps`.
- **Starter code:**

  ```js
  function stepsToPalindrome(n, maxSteps) {
    // TODO: add the reverse again and again until n is a palindrome; give up after maxSteps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Happy Number

- **Difficulty:** Intermediate
- **Concepts:** repeating a digit transformation, a stop rule
- **Problem description:** Replace a number by the **sum of the squares of its digits**, and repeat. If you reach `1`, the number is **happy**. For `19`: `1*1 + 9*9 = 82`, then `8*8 + 2*2 = 68`, then `6*6 + 8*8 = 100`, then `1 + 0 + 0 = 1`, so 19 is happy. Other numbers never reach 1. It is a known fact that every one of them eventually falls into the cycle `4, 16, 37, 58, 89, 145, 42, 20`, and then back to 4 again, so the loop can stop when it reaches **1** or **4**. Write `isHappyNumber`.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is happy, otherwise `false`.
- **Constraints:** `1 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  isHappyNumber(19)
  Output: true
  Input:  isHappyNumber(2)
  Output: false
  ```

- **Explanation:** 19 reaches 1 in four steps. For 2 the sequence is `2, 4`, and 4 is in the endless cycle, so 2 is not happy.
- **Hints:**
  - **Hint 1:** Which smaller task does every step repeat? Write it as a helper function.
  - **Hint 2:** The outer loop needs a condition that is false once you reach 1 or 4.
  - **Hint 3:** While `n` is not 1 and not 4: replace `n` with the sum of the squares of its digits. At the end, return whether `n` is 1.
- **Starter code:**

  ```js
  function isHappyNumber(n) {
    // TODO: keep replacing n by the sum of the squares of its digits until it is 1 or 4
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Compare: Reverse Two Ways

- **Difficulty:** Intermediate
- **Concepts:** arithmetic versus text, leading zeros
- **Problem description:** **A second comparison problem: the string shortcut is allowed here.** Write `reverseTwoWays` so that it returns an object with two answers that must agree. `byMath` reverses with `reversed * 10 + digit`. `byText` turns the number into text with `String(n)`, builds a new text by visiting the characters from the **last position to the first**, and finally turns that text back into a number with `Number(...)`. Notice what the text holds for `1200`: `'0021'`, with its zeros. The number does not keep them, and `Number('0021')` is 21.
- **Input:** `n`, a whole number.
- **Output:** an object `{ byMath, byText }`, both equal to the number whose digits are those of `n` in reverse.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  reverseTwoWays(4705)
  Output: { byMath: 5074, byText: 5074 }
  Input:  reverseTwoWays(1200)
  Output: { byMath: 21, byText: 21 }
  ```

- **Explanation:** For 1200 the text way builds `'0021'` and `Number` turns it into 21. The arithmetic way gets the same 21 because the two zeros arrive first, while `reversed` is still 0.
- **Hints:**
  - **Hint 1:** In the text way, which index do you visit first?
  - **Hint 2:** Start `reversedText` as `''` and join each character onto it. A `for` loop can count **down**.
  - **Hint 3:** `text = String(n)`; for `index` from `text.length - 1` down to 0, add `text[index]` to `reversedText`; `byText = Number(reversedText)`.
- **Starter code:**

  ```js
  function reverseTwoWays(n) {
    // TODO: return { byMath, byText }, both the reversed number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Digit Tally

- **Difficulty:** Intermediate
- **Concepts:** an array of ten counters, using the digit as the index
- **Problem description:** Write `digitTally` so that it returns an array of **ten counters**, one for each digit 0 to 9. The counter at index `d` holds how many times the digit `d` appears in the number. The digit itself is the index: when you read a 7, add 1 to `tally[7]`. Zero is a digit, so `digitTally(0)` counts one zero. This array will be useful again in Problems 37 and 43.
- **Input:** `n`, a whole number.
- **Output:** an array of 10 whole numbers.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  digitTally(1223)
  Output: [0, 1, 2, 1, 0, 0, 0, 0, 0, 0]
  Input:  digitTally(0)
  Output: [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ```

- **Explanation:** 1223 has one 1, two 2s and one 3, so slots 1, 2 and 3 hold 1, 2 and 1. The number 0 is one digit, a zero, so slot 0 holds 1.
- **Hints:**
  - **Hint 1:** Which array slot should a digit 7 add to? And a digit 0?
  - **Hint 2:** Start from an array of ten zeros. `tally[digit] = tally[digit] + 1` updates one slot.
  - **Hint 3:** Use a `do...while` so that 0 is counted: read the digit, add 1 to its slot, drop the last digit, repeat while `n > 0`.
- **Starter code:**

  ```js
  function digitTally(n) {
    // TODO: return an array of ten counts, one slot per digit 0 to 9
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Second Largest Digit

- **Difficulty:** Intermediate
- **Concepts:** two best-so-far variables, ties
- **Problem description:** Write `secondLargestDigit` so that it returns the second largest **different** digit of a number, or `-1` if the number has fewer than two different digits. In `4455` the digits are 4 and 5, so the answer is 4. Keep two boxes, `largest` and `second`, both starting at `-1` ("nothing yet"). A new digit that beats `largest` pushes the old champion down into `second`. A digit **equal** to the champion must be ignored, or it would become its own runner-up.
- **Input:** `n`, a whole number.
- **Output:** the second largest distinct digit, or `-1`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  secondLargestDigit(4705)
  Output: 5
  Input:  secondLargestDigit(777)
  Output: -1
  ```

- **Explanation:** The digits of 4705 are 7, 5, 4 and 0. The largest is 7, so the second largest is 5. In 777 there is only one different digit, so there is no runner-up.
- **Hints:**
  - **Hint 1:** When a new champion arrives, what should happen to the old champion?
  - **Hint 2:** A digit that is smaller than `largest` can still be the new `second`. When?
  - **Hint 3:** If `digit > largest`: `second = largest`, `largest = digit`. Otherwise, if `digit < largest` and `digit > second`: `second = digit`.
- **Starter code:**

  ```js
  function secondLargestDigit(n) {
    // TODO: return the second largest different digit, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Largest Number from Digits

- **Difficulty:** Intermediate
- **Concepts:** rebuilding a number from a digit tally
- **Problem description:** Write `largestFromDigits` so that it rearranges the digits of a number into the **largest** number they can make: `4705` becomes `7540`. The biggest digits should come first. Count how many of each digit the number has (an array of ten counters, as in Problem 35), then rebuild the answer by going through the digits from 9 down to 0 and pressing each one as many times as it was counted: `result = result * 10 + digit`.
- **Input:** `n`, a whole number.
- **Output:** the largest number made from the digits of `n` (every digit used exactly once).
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  largestFromDigits(4705)
  Output: 7540
  Input:  largestFromDigits(100)
  Output: 100
  ```

- **Explanation:** 4705 contains 0, 4, 5 and 7 once each. Placing them from the largest to the smallest gives 7540. For 100 the digits 1, 0, 0 are already in the best order.
- **Hints:**
  - **Hint 1:** Which digit must go first to make the number as large as possible?
  - **Hint 2:** Count the digits first with ten counters. Then walk the counters from index 9 down to 0.
  - **Hint 3:** For each digit from 9 down to 0, repeat `tally[digit]` times: `result = result * 10 + digit`.
- **Starter code:**

  ```js
  function largestFromDigits(n) {
    // TODO: count the digits, then rebuild the number from 9 down to 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Alternating Digit Sum

- **Difficulty:** Intermediate
- **Concepts:** a sign that flips on every trip, signs from the left while peeling from the right
- **Problem description:** Give the **leftmost** digit a plus sign and let the signs alternate: `521` is `5 - 2 + 1 = 4`, and `4705` is `4 - 7 + 0 - 5 = -8`. Write `alternatingDigitSum`. The loop meets the digits from the right, so the left end is the **last** digit read. Here is a way to avoid counting first: give the first digit read a plus sign anyway and alternate. If the number has an odd number of digits, every sign is then right. If it has an even number, every sign is opposite, and you negate the total at the end.
- **Input:** `n`, a whole number.
- **Output:** the alternating sum of the digits.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  alternatingDigitSum(521)
  Output: 4
  Input:  alternatingDigitSum(4705)
  Output: -8
  ```

- **Explanation:** For 521, the peeled digits are 1, 2, 5 with signs `+ - +`, which gives 4, and 3 digits is odd, so the signs are right. For 4705 the peeled digits 5, 0, 7, 4 with signs `+ - + -` give 8, and 4 digits is even, so the answer is -8.
- **Hints:**
  - **Hint 1:** Which end of the number should have the plus sign, and which end does the loop reach first?
  - **Hint 2:** Keep a `sign` box that is 1 or -1, and flip it with `sign = -sign` on every trip. Count the digits too.
  - **Hint 3:** Add `sign * digit` each trip. At the end, if the digit count is even, return `0 - total`; otherwise return `total`.
- **Starter code:**

  ```js
  function alternatingDigitSum(n) {
    // TODO: add the digits with alternating signs, plus sign on the leftmost digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Self-Dividing Numbers

- **Difficulty:** Intermediate
- **Concepts:** a digit test inside a range loop, guarding division by zero
- **Problem description:** A number is **self-dividing** if it contains no zero digit and is divisible by **every** one of its digits. `128` is self-dividing, because 128 is divisible by 1, by 2 and by 8. `102` is not, because of the 0, and dividing by a zero digit is not allowed (`102 % 0` is `NaN`). Write `selfDividingBetween` so that it returns an array of all self-dividing numbers from `low` to `high`, inclusive, in order. A small helper that tests one number keeps the range loop clear.
- **Input:** `low` and `high`, whole numbers.
- **Output:** an array of the self-dividing numbers in `[low, high]`, in increasing order (empty if there are none).
- **Constraints:** `1 <= low <= high <= 10000`.
- **Example:**

  ```text
  Input:  selfDividingBetween(1, 22)
  Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 22]
  Input:  selfDividingBetween(47, 85)
  Output: [48, 55, 66, 77]
  ```

- **Explanation:** 48 passes (48 % 4 and 48 % 8 are both 0). 10 and 20 fail because of their 0, and 13 fails because 13 % 3 is 1. Between 47 and 85 only 48, 55, 66 and 77 pass.
- **Hints:**
  - **Hint 1:** Solve "is this one number self-dividing?" first, as its own function.
  - **Hint 2:** For each digit, check for 0 **before** you divide, and return `false` as soon as one digit fails.
  - **Hint 3:** For each `number` from `low` to `high`: peel its digits from a copy; if any digit is 0 or `number % digit !== 0`, reject it; otherwise `push` the number.
- **Starter code:**

  ```js
  function selfDividingBetween(low, high) {
    // TODO: return the self-dividing numbers from low to high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Digits Needed to Number the Pages

- **Difficulty:** Intermediate
- **Concepts:** brute force versus counting by groups, a first optimization
- **Problem description:** A book has `n` pages, numbered 1 to `n`. A printer must print every digit of every page number. How many digits is that in total? Pages 1 to 9 use one digit each, pages 10 to 99 use two, pages 100 to 999 use three, and so on. Write `totalDigitsWritten`. A loop over every page, adding each page's digit count, gives the right answer but needs `n` trips: for `n` near a billion that is far too slow. Try the page-by-page version first to check your small answers, then look for a way that loops over the **groups** (one digit, two digits, three digits, ...) instead.
- **Input:** `n`, the number of pages.
- **Output:** the total number of digits printed.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  totalDigitsWritten(12)
  Output: 15
  Input:  totalDigitsWritten(100)
  Output: 192
  ```

- **Explanation:** For 12 pages: pages 1 to 9 use 9 digits and pages 10, 11, 12 use 2 each, so `9 + 6 = 15`. For 100: `9 + 90 * 2 + 3 = 192`.
- **Hints:**
  - **Hint 1:** How many pages have exactly one digit? Exactly two? Exactly three?
  - **Hint 2:** The last group is usually only partly full: it ends at `n`, not at the next power of ten.
  - **Hint 3:** For each group (starting at 1, 10, 100, ...): `count = end - start + 1`, with `end` limited to `n`; add `count * length` to the total.
- **Starter code:**

  ```js
  function totalDigitsWritten(n) {
    // TODO: return how many digits are needed to write the numbers 1 to n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Palindrome by Half Reversal

- **Difficulty:** Medium
- **Concepts:** reversing only half the digits, stopping when the halves meet, two edge cases
- **Problem description:** Problem 22 reversed the **whole** number. That is more work than needed (and the full reverse of a big number can overflow in some languages). Write `isPalindromeHalf` so that it moves digits from `n` into `reversedHalf` one at a time and stops as soon as `n` is no longer larger than `reversedHalf`: the halves have met. For an even number of digits the two halves are then equal. For an odd number the middle digit has landed in `reversedHalf` as well, so compare `n` with `reversedHalf` after dropping its last digit. Two cases must be rejected first: negative numbers, and any number that ends in 0 (except 0 itself), because a palindrome cannot start with 0.
- **Input:** `n`, a whole number that may be negative.
- **Output:** `true` if the digits read the same in both directions, otherwise `false`.
- **Constraints:** `-1000000000 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isPalindromeHalf(12321)
  Output: true
  Input:  isPalindromeHalf(10)
  Output: false
  ```

- **Explanation:** For 12321 the halves meet with `n = 12` and `reversedHalf = 123`. The middle digit 3 is in `reversedHalf`, and `12 === Math.floor(123 / 10)`. For 10 the guard rejects it at once: without the guard the loop would end with `n = 0` and `reversedHalf = 1`, and the odd-length test would wrongly say `true`.
- **Hints:**
  - **Hint 1:** What is true about `n` and `reversedHalf` at the moment the loop `while (n > reversedHalf)` stops?
  - **Hint 2:** For an odd digit count, which digit is in `reversedHalf` but not in `n`? How do you remove it from the comparison?
  - **Hint 3:** If `n < 0`, or `n` ends in 0 and is not 0, return `false`. Loop: move the last digit of `n` onto `reversedHalf`. Return `n === reversedHalf || n === Math.floor(reversedHalf / 10)`.
- **Starter code:**

  ```js
  function isPalindromeHalf(n) {
    // TODO: reverse only the second half of the digits, then compare the halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Reverse a 32-bit Integer

- **Difficulty:** Medium
- **Concepts:** sign handling, reversing, a range check
- **Problem description:** Write `reverseInt32` so that it reverses the digits of a whole number and keeps its sign: `123` becomes `321`, and `-123` becomes `-321`. Many systems store whole numbers in 32 bits, which can only hold values from `-2147483648` to `2147483647`. If the reversed number falls outside that range, return `0` instead. (JavaScript numbers hold much larger values, so you can check the range **after** reversing; in some languages the multiplication itself would overflow, so the check has to come earlier.)
- **Input:** `n`, a whole number within the 32-bit signed range.
- **Output:** the reversed number with the original sign, or 0 if it does not fit in 32 bits.
- **Constraints:** `-2147483648 <= n <= 2147483647`.
- **Example:**

  ```text
  Input:  reverseInt32(-123)
  Output: -321
  Input:  reverseInt32(1534236469)
  Output: 0
  ```

- **Explanation:** `-123` has the digits 1, 2, 3, which reverse to 321, and the minus sign stays. The reverse of 1534236469 is 9646324351, which is bigger than 2147483647, so the answer is 0. Trailing zeros vanish: `120` gives `21`.
- **Hints:**
  - **Hint 1:** Record the sign first, then work with `Math.abs(n)`.
  - **Hint 2:** Reverse with `reversed * 10 + digit`. Put the sign back with a multiplication.
  - **Hint 3:** `sign = 1` or `-1`; reverse the absolute value; `result = sign * reversed`; if `result > 2147483647` or `result < -2147483648`, return 0.
- **Starter code:**

  ```js
  function reverseInt32(n) {
    // TODO: reverse the digits, keep the sign, return 0 if the result leaves the 32-bit range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Kaprekar's Routine

- **Difficulty:** Medium
- **Concepts:** digits into an array, `sort`, rebuilding numbers, a repeated process
- **Problem description:** Take a four-digit number whose digits are not all the same. Arrange its digits from the largest to the smallest to make the biggest number, and from the smallest to the largest to make the smallest number (leading zeros are allowed: digits 0, 9, 9, 9 make `0999`, which is 999). Subtract the small from the big. Treat the result as a four-digit number again (with leading zeros) and repeat. This always reaches `6174`, and then stays there. Write `kaprekarSteps` to return how many subtractions it takes. If all four digits are equal, the routine reaches 0 and stays there, so return `-1`.
- **Input:** `n`, a whole number written with four digits.
- **Output:** the number of subtractions needed to reach 6174, or -1 if all four digits are equal.
- **Constraints:** `1000 <= n <= 9999`.
- **Example:**

  ```text
  Input:  kaprekarSteps(3524)
  Output: 3
  Input:  kaprekarSteps(6174)
  Output: 0
  ```

- **Explanation:** `5432 - 2345 = 3087`, then `8730 - 0378 = 8352`, then `8532 - 2358 = 6174`: three subtractions. 6174 is already the target, so it needs none.
- **Hints:**
  - **Hint 1:** Always take exactly four digits, so that a result like 999 becomes `0, 9, 9, 9`.
  - **Hint 2:** `digits.sort((a, b) => a - b)` puts the digits in increasing order (the arrow function says "a comes first when `a - b` is negative"). Read the array forwards for the smallest number and backwards for the largest.
  - **Hint 3:** While `n` is not 6174 and not 0: peel four digits into an array, sort, build `smallest` and `largest` with `value * 10 + digit`, set `n = largest - smallest`, add 1 to `steps`.
- **Starter code:**

  ```js
  function kaprekarSteps(n) {
    // TODO: repeat "biggest minus smallest arrangement" until 6174 appears
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count the Carries

- **Difficulty:** Medium
- **Concepts:** two numbers peeled together, a carry state variable
- **Problem description:** When you add two numbers on paper, column by column, a **carry** happens whenever a column adds up to 10 or more: you write the last digit and carry 1 to the next column. Write `countCarries` so that it returns how many carries happen when adding `a` and `b`. Peel both numbers in the same loop. A number that has run out of digits contributes 0 (and `0 % 10` and `Math.floor(0 / 10)` are both 0, so this needs no special code). Each column adds three things: the digit of `a`, the digit of `b`, and the carry from the previous column.
- **Input:** `a` and `b`, whole numbers.
- **Output:** the number of carries.
- **Constraints:** `0 <= a, b <= 1000000000`.
- **Example:**

  ```text
  Input:  countCarries(555, 555)
  Output: 3
  Input:  countCarries(123, 456)
  Output: 0
  ```

- **Explanation:** For 555 + 555 every column gives `5 + 5 = 10` or more (the later ones add the carry too), so all three columns carry. 123 + 456 never reaches 10 in any column.
- **Hints:**
  - **Hint 1:** Do 999 + 1 on paper. Which columns carry?
  - **Hint 2:** The loop must continue while **either** number still has digits: `a > 0 || b > 0`.
  - **Hint 3:** `carry = 0`; each trip: `columnSum = a % 10 + b % 10 + carry`; if it is 10 or more, `carry = 1` and add 1 to the count, otherwise `carry = 0`; then drop the last digit of both.
- **Starter code:**

  ```js
  function countCarries(a, b) {
    // TODO: add a and b column by column and count the carries
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Plus One on Digits

- **Difficulty:** Medium
- **Concepts:** an array of digits, carrying from right to left, `unshift`
- **Problem description:** A very large number is stored as an **array of digits**, the most significant digit first (`[1, 2, 9]` stands for 129). It may be too long to fit in an ordinary number. Write `plusOneDigits` so that it returns a **new** array of digits for the number plus one, and leaves the input array unchanged. Walk from the **last** digit towards the first. A digit below 9 simply becomes one bigger, and you are done. A 9 becomes 0 and passes the carry on to the next digit on the left. If every digit was a 9, the result needs one more digit: a 1 at the front.
- **Input:** `digits`, an array of digits from 0 to 9, with no leading zero (except the array `[0]`).
- **Output:** a new array holding the digits of the number plus one.
- **Constraints:** `1 <= digits.length <= 100`.
- **Example:**

  ```text
  Input:  plusOneDigits([1, 2, 9])
  Output: [1, 3, 0]
  Input:  plusOneDigits([9, 9])
  Output: [1, 0, 0]
  ```

- **Explanation:** In `[1, 2, 9]` the last digit 9 becomes 0 and carries. The next digit 2 becomes 3, and the carry stops. In `[9, 9]` both digits become 0 and the carry falls off the left end, so a new leading 1 is added.
- **Hints:**
  - **Hint 1:** Add 1 to 129 and 199 on paper. At which digit does the carry stop?
  - **Hint 2:** Copy the array first with `digits.slice()`, so the caller's array is not changed.
  - **Hint 3:** For `index` from the last position down to 0: if the digit is below 9, add 1 and return the copy; otherwise set it to 0. If the loop ends, `unshift(1)` onto the copy and return it.
- **Starter code:**

  ```js
  function plusOneDigits(digits) {
    // TODO: return a new array holding the digits of the number plus one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Barcode Check Digit

- **Difficulty:** Medium
- **Concepts:** alternating weights from the right, a checksum
- **Problem description:** The last digit of a product barcode (EAN-13, 13 digits) is a **check digit**: it exists so that a scanner can spot a mistyped number. Here is the test. Count the digits from the **right**. The 1st digit (the check digit itself), the 3rd, the 5th, ... have weight 1. The 2nd, 4th, 6th, ... have weight 3. Multiply every digit by its weight and add everything up. The barcode is valid when the total is a multiple of 10. Write `isValidEan13`. The barcode arrives as a number, so a barcode that starts with zeros has fewer digits: the missing digits are zeros and add nothing, so the same loop works.
- **Input:** `code`, a whole number of at most 13 digits.
- **Output:** `true` if the weighted total is a multiple of 10, otherwise `false`.
- **Constraints:** `0 <= code <= 9999999999999`.
- **Example:**

  ```text
  Input:  isValidEan13(4006381333931)
  Output: true
  Input:  isValidEan13(4006381333932)
  Output: false
  ```

- **Explanation:** From the right, the digits of 4006381333931 are 1, 3, 9, 3, 3, 3, 1, 8, 3, 6, 0, 0, 4 with weights 1, 3, 1, 3, ... The weighted terms add up to 90, a multiple of 10. Changing the last digit to 2 makes the total 91.
- **Hints:**
  - **Hint 1:** Which digit is read first by the peeling loop, and what weight does it get?
  - **Hint 2:** Use a `weight` box that flips between 1 and 3 on every trip (as `sign` flipped in Problem 38).
  - **Hint 3:** `total = 0`, `weight = 1`; each trip: `total = total + digit * weight`; switch the weight; drop the last digit. Return `total % 10 === 0`.
- **Starter code:**

  ```js
  function isValidEan13(code) {
    // TODO: add the digits with weights 1, 3, 1, 3, ... from the right; test for a multiple of 10
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Changes to a Palindrome

- **Difficulty:** Medium
- **Concepts:** digit array, two positions moving inward
- **Problem description:** What is the smallest number of digits you must **change** (replace by any other digit) to turn a number into a palindrome? Compare the first digit with the last, the second with the second-last, and so on, moving inward. Every mismatched pair needs exactly one change, because changing either digit of the pair makes them equal. A matching pair costs nothing, and the middle digit of an odd-length number is never compared. Write `changesToPalindrome`. Split the number into an array of digits in reading order first (as in Problem 26), then use two positions, `left` and `right`.
- **Input:** `n`, a whole number.
- **Output:** the minimum number of digit changes.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  changesToPalindrome(1234)
  Output: 2
  Input:  changesToPalindrome(12321)
  Output: 0
  ```

- **Explanation:** In 1234 the pairs are (1, 4) and (2, 3): both mismatch, so 2 changes (for example 1221). 12321 is already a palindrome. In 1000 only the pair (1, 0) mismatches, so one change is enough (for example 1001).
- **Hints:**
  - **Hint 1:** For a 5-digit number, how many pairs are compared? What happens to the middle digit?
  - **Hint 2:** Put the digits in an array. One position starts at the first digit, the other at the last.
  - **Hint 3:** While `left < right`: if `digits[left] !== digits[right]`, add 1 to `changes`; then `left = left + 1` and `right = right - 1`.
- **Starter code:**

  ```js
  function changesToPalindrome(n) {
    // TODO: split n into digits, then count the mismatched pairs from both ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Next Bigger Number

- **Difficulty:** Medium
- **Concepts:** the next arrangement of the same digits, a digit array, finding a pivot
- **Problem description:** Write `nextBiggerNumber` so that it returns the smallest number that is **bigger** than `n` and uses exactly the same digits, or `-1` if there is none: `1234` gives `1243`, and `4321` gives `-1`. Work on the digit array. Step 1: from the right, find the first digit that is **smaller than the digit on its right** (the pivot). If there is none, the digits are already in the largest order: return -1. Step 2: find the rightmost digit that is **bigger** than the pivot, and swap the two. Step 3: the digits after the pivot are in decreasing order; the smallest arrangement of them is increasing order, so write them from the last to the first.
- **Input:** `n`, a whole number.
- **Output:** the next bigger number made of the same digits, or -1.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  nextBiggerNumber(534976)
  Output: 536479
  Input:  nextBiggerNumber(4321)
  Output: -1
  ```

- **Explanation:** In 534976 the pivot is 4 (it is smaller than the 9 to its right). The rightmost digit bigger than 4 is 6. After the swap the digits are 5, 3, 6, 9, 7, 4, and the tail 9, 7, 4 is rewritten in increasing order as 4, 7, 9, giving 536479. In 4321 every digit is bigger than the one to its right, so there is no pivot.
- **Hints:**
  - **Hint 1:** Which part of the number can you leave alone? Changing the left part makes a bigger number faster than changing the right part.
  - **Hint 2:** The pivot is the rightmost position where `digits[i] < digits[i + 1]`. The tail after the pivot never has such a position.
  - **Hint 3:** Swap the pivot with the rightmost digit bigger than it; then build the answer from `digits[0..pivot]`, followed by the tail read from the last digit back to `pivot + 1`.
- **Starter code:**

  ```js
  function nextBiggerNumber(n) {
    // TODO: find the pivot digit, swap, rewrite the tail in increasing order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: The Nth Digit

- **Difficulty:** Medium
- **Concepts:** digit groups, locating one digit in a long sequence
- **Problem description:** Write all the positive whole numbers one after another with no separators: `123456789101112131415...`. Write `nthDigitOfSequence` so that it returns the digit at position `n` (counting from 1). You cannot build the text for `n` up to a billion, so skip whole groups instead. The one-digit numbers fill 9 positions. The two-digit numbers (10 to 99, ninety of them) fill 180. The three-digit numbers fill 2700, and so on. Subtract whole groups from `n` until `n` falls **inside** a group. Then work out which number in the group holds the digit, and which digit of that number it is.
- **Input:** `n`, a position in the sequence, counted from 1.
- **Output:** the digit at that position.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  nthDigitOfSequence(11)
  Output: 0
  Input:  nthDigitOfSequence(190)
  Output: 1
  ```

- **Explanation:** Positions 1 to 9 are the digits 1 to 9. Position 10 is the 1 of `10`, and position 11 is its 0. Positions 10 to 189 hold the two-digit numbers, and position 190 is the first digit of `100`, which is 1.
- **Hints:**
  - **Hint 1:** How many positions do the numbers with exactly `length` digits use? (There are 9 times a power of ten of them.)
  - **Hint 2:** After skipping groups, the digit is number `start + Math.floor((n - 1) / length)` of the group. Which digit of that number is it?
  - **Hint 3:** The position inside the number is `(n - 1) % length + 1`, counted from the left. Drop `length - position` digits (as in Problem 27) and take `% 10`.
- **Starter code:**

  ```js
  function nthDigitOfSequence(n) {
    // TODO: skip whole groups of equal-length numbers, then find the digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Count the Ones

- **Difficulty:** Medium
- **Concepts:** brute force versus place-by-place counting, a larger optimization
- **Problem description:** How many times does the digit **1** appear when you write every whole number from 1 to `n`? For `n = 13` the numbers are 1, 10, 11, 12 and 13, which contain `1 + 1 + 2 + 1 + 1 = 6` ones. Write `countOnesUpTo`. The direct way peels every number from 1 to `n`, and it needs about `n` times the digit count in work: too slow for `n` near a billion. Write it first for small `n` (it gives you reference answers), then think **place by place**: how many numbers up to `n` have a 1 in the ones place, in the tens place, in the hundreds place, ...?
- **Input:** `n`, a whole number.
- **Output:** the total number of 1 digits in 1, 2, ..., `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  countOnesUpTo(13)
  Output: 6
  Input:  countOnesUpTo(100)
  Output: 21
  ```

- **Explanation:** From 1 to 100, the ones place holds a 1 in 10 numbers (1, 11, 21, and so on up to 91), the tens place holds a 1 in 10 numbers (10 to 19), and 100 adds one more: `10 + 10 + 1 = 21`.
- **Hints:**
  - **Hint 1:** Fix one place, say the tens place. In 0 to 99, how many numbers have a 1 there? What about 0 to 999?
  - **Hint 2:** Split `n` around the place into `high` (digits above), `current` (the digit at the place) and `low` (digits below). Complete blocks above the place contribute `high * place`.
  - **Hint 3:** For the partial block: if `current > 1` add `place`; if `current === 1` add `low + 1`; if `current === 0` add nothing.
- **Starter code:**

  ```js
  function countOnesUpTo(n) {
    // TODO: count the digit 1 in all the numbers from 1 to n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write the read, use and drop steps of a digit loop in the right order, and trace it with a table of `n` and `digit`.
- [ ] I can count, add, multiply, reverse, and find the largest, smallest and second largest digit, with correct starting values.
- [ ] I can make `0` count as one digit, and I can handle negative numbers with `Math.abs`.
- [ ] I can find the digit at a given position from the right and from the left.
- [ ] I can build a number from digits with `value * 10 + digit`, and rebuild one in order with a place value.
- [ ] I can save the original number before a loop that uses it up.
- [ ] I can check palindrome, Armstrong, happy and strictly increasing numbers, and compute a digital root.
- [ ] I can use an array of ten counters, and an array of digits with a carry.
- [ ] I can explain when the string shortcut is fine, and where it needs extra care.
- [ ] I can say why a digit loop runs about `log10(n)` times, not `n` times.

## Solutions and Explanations

### Solution 01: Last Digit

```js
const assert = require('node:assert/strict');

function lastDigitOf(n) {
  return n % 10;
}

assert.equal(lastDigitOf(4705), 5);
assert.equal(lastDigitOf(90), 0);
assert.equal(lastDigitOf(7), 7); // a one-digit number is its own last digit
assert.equal(lastDigitOf(0), 0); // edge case: zero
assert.equal(lastDigitOf(1000000000), 0); // additional test: the largest allowed input
console.log('Solution 01: all tests passed');
```

**Approach:** Every place except the ones place is worth a whole number of tens, so dividing by 10 leaves only the ones digit as a remainder. The `%` operator gives that remainder directly. The function needs no loop and no extra box.

**Dry run:** the call `lastDigitOf(4705)`.

| Step | `n` | `n % 10` |
|---|---|---|
| start | 4705 | (not yet worked out) |
| after `n % 10` | 4705 | 5, because `4705 = 470 * 10 + 5` |

The function returns 5. `n` itself is not changed.

**Time complexity:** O(1). One remainder operation, whatever the size of `n`.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `0` gives 0, a one-digit number gives itself, and a multiple of 10 gives 0. (For negative numbers `%` would give a negative remainder; the constraints rule them out here, and Problem 18 returns to them.)

**Additional test:** `lastDigitOf(1000000000)` returns `0` (also asserted in the code above).

### Solution 02: Drop the Last Digit

```js
const assert = require('node:assert/strict');

function dropLastDigit(n) {
  return Math.floor(n / 10);
}

assert.equal(dropLastDigit(4705), 470);
assert.equal(dropLastDigit(7), 0); // a one-digit number leaves nothing
assert.equal(dropLastDigit(0), 0); // edge case: zero
assert.equal(dropLastDigit(90), 9); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** Dividing by 10 shifts every digit one place to the right, and the old ones digit ends up after the decimal point. `Math.floor` rounds down to a whole number, which throws that decimal part away. What is left is the number without its last digit.

**Dry run:** the call `dropLastDigit(4705)`.

| Step | `n` | value of the expression |
|---|---|---|
| start | 4705 | (not yet worked out) |
| `n / 10` | 4705 | 470.5 |
| `Math.floor(470.5)` | 4705 | 470 |

The function returns 470.

**Time complexity:** O(1). One division and one rounding.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `7` gives `0` (the signal "no digits left"), `0` gives `0`, and `90` gives `9`, not `90`: the zero is the dropped digit. Leaving out `Math.floor` would return `470.5`.

**Additional test:** `dropLastDigit(90)` returns `9` (also asserted in the code above).

### Solution 03: Digits Right to Left

```js
const assert = require('node:assert/strict');

function digitsRightToLeft(n) {
  let text = '';
  while (n > 0) {
    const digit = n % 10;
    text = text + digit;
    n = Math.floor(n / 10);
  }
  return text;
}

assert.equal(digitsRightToLeft(4705), '5074');
assert.equal(digitsRightToLeft(1200), '0021');
assert.equal(digitsRightToLeft(7), '7');
assert.equal(digitsRightToLeft(1000000000), '0000000001'); // additional test: nine zeros then 1
console.log('Solution 03: all tests passed');
```

**Approach:** The text box starts as `''`. Because its left side is text, `text + digit` joins the digit onto the end as a character instead of adding. The loop reads the last digit, joins it, then drops it, so the first digit joined is the last digit of `n`. Zeros stay because text has no "leading zero" rule.

**Dry run:** the call `digitsRightToLeft(1200)`.

| Check | `n` | `n > 0`? | `digit` | `text` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 1200 | true | 0 | `'0'` | 120 |
| 2 | 120 | true | 0 | `'00'` | 12 |
| 3 | 12 | true | 2 | `'002'` | 1 |
| 4 | 1 | true | 1 | `'0021'` | 0 |
| 5 | 0 | false | (skipped) | `'0021'` | 0 |

**Time complexity:** O(d), where d is the number of digits of `n` (about `log10(n)`): one join per digit. (The string grows by one character per trip; engines make appending efficient.)

**Space complexity:** O(d) for the returned text; auxiliary space beyond the result is O(1).

**Edge cases:** `n = 0` is outside the constraints: the loop never runs, so the function returns `''`, which is why Problem 11 exists. Starting with `let text = 0;` would add the digits as numbers instead of joining them.

**Additional test:** `digitsRightToLeft(1000000000)` returns `'0000000001'` (also asserted in the code above).

### Solution 04: Count the Digits

```js
const assert = require('node:assert/strict');

function countDigits(n) {
  let count = 0;
  while (n > 0) {
    count = count + 1;
    n = Math.floor(n / 10);
  }
  return count;
}

assert.equal(countDigits(4705), 4);
assert.equal(countDigits(9), 1);
assert.equal(countDigits(100), 3); // edge case: zeros still count as digits
assert.equal(countDigits(1000000000), 10); // additional test: the largest allowed input
console.log('Solution 04: all tests passed');
```

**Approach:** Each trip of the loop removes exactly one digit, so the number of trips equals the number of digits. The counter is created before the loop, starts at 0, and goes up by 1 on every trip. The digit's value is never needed, so the code never even reads `n % 10`.

**Dry run:** the call `countDigits(305)`.

| Check | `n` | `n > 0`? | `count` after the body | `n` after the drop |
|---|---|---|---|---|
| 1 | 305 | true | 1 | 30 |
| 2 | 30 | true | 2 | 3 |
| 3 | 3 | true | 3 | 0 |
| 4 | 0 | false | 3 | 0 |

The function returns 3. Notice that the middle zero is counted.

**Time complexity:** O(d), where d is the number of digits of `n`, which is about `log10(n) + 1`. Doubling `n` rarely adds a trip.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** `n = 0` is outside the constraints (the loop would return 0, but `0` has one digit; Problem 11 fixes this). `100` returns 3 because zeros are digits too.

**Additional test:** `countDigits(1000000000)` returns `10` (also asserted in the code above).

### Solution 05: Sum the Digits

```js
const assert = require('node:assert/strict');

function sumOfDigits(n) {
  let total = 0;
  while (n > 0) {
    const digit = n % 10;
    total = total + digit;
    n = Math.floor(n / 10);
  }
  return total;
}

assert.equal(sumOfDigits(4705), 16);
assert.equal(sumOfDigits(0), 0); // edge case: the loop never runs
assert.equal(sumOfDigits(7), 7);
assert.equal(sumOfDigits(999999999), 81); // additional test: nine nines
console.log('Solution 05: all tests passed');
```

**Approach:** `total` is created before the loop and starts at 0, meaning "nothing added yet". Each trip reads the digit, adds it to the total, and then drops it. The read comes before the drop; reversed, the digit would be lost.

**Dry run:** the call `sumOfDigits(4705)`.

| Check | `n` | `n > 0`? | `digit` | `total` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 4705 | true | 5 | 5 | 470 |
| 2 | 470 | true | 0 | 5 | 47 |
| 3 | 47 | true | 7 | 12 | 4 |
| 4 | 4 | true | 4 | 16 | 0 |
| 5 | 0 | false | (skipped) | 16 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n` (about `log10(n)`).

**Space complexity:** O(1) auxiliary. Two boxes, `total` and `digit`.

**Edge cases:** `0` skips the loop and returns the starting value 0, which is correct for a sum. A number made only of 9s gives the largest possible sum for its length.

**Additional test:** `sumOfDigits(999999999)` returns `81` (also asserted in the code above).

### Solution 06: Product of the Digits

```js
const assert = require('node:assert/strict');

function productOfDigits(n) {
  let product = 1;
  while (n > 0) {
    const digit = n % 10;
    product = product * digit;
    n = Math.floor(n / 10);
  }
  return product;
}

assert.equal(productOfDigits(234), 24);
assert.equal(productOfDigits(4705), 0); // a zero digit makes the whole product 0
assert.equal(productOfDigits(7), 7);
assert.equal(productOfDigits(99999), 59049); // additional test: 9 * 9 * 9 * 9 * 9
console.log('Solution 06: all tests passed');
```

**Approach:** The product box starts at 1 because 1 is the value that changes nothing when you multiply by it. Each trip multiplies the box by the digit just read. A single digit 0 sets the product to 0, and it stays 0 from then on, which is the right answer.

**Dry run:** the call `productOfDigits(234)`.

| Check | `n` | `n > 0`? | `digit` | `product` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 234 | true | 4 | 4 | 23 |
| 2 | 23 | true | 3 | 12 | 2 |
| 3 | 2 | true | 2 | 24 | 0 |
| 4 | 0 | false | (skipped) | 24 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n` (about `log10(n)`).

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A number containing a 0 gives 0. `n = 0` is outside the constraints: the loop never runs, so the function would return 1, but the product of the digits of 0 is 0. Starting `product` at 0 is the classic bug: every answer would be 0.

**Additional test:** `productOfDigits(99999)` returns `59049` (also asserted in the code above).

### Solution 07: Largest Digit

```js
const assert = require('node:assert/strict');

function largestDigit(n) {
  let largest = 0;
  while (n > 0) {
    const digit = n % 10;
    if (digit > largest) {
      largest = digit;
    }
    n = Math.floor(n / 10);
  }
  return largest;
}

assert.equal(largestDigit(4705), 7);
assert.equal(largestDigit(3333), 3);
assert.equal(largestDigit(0), 0); // edge case: the loop never runs, and 0 is correct
assert.equal(largestDigit(1000000000), 1); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** `largest` holds the biggest digit seen so far. Before any digit has been read it holds 0, which is safe because no digit is smaller than 0. Each trip replaces it only when the new digit is bigger. After the last digit, the box holds the answer.

**Dry run:** the call `largestDigit(4705)`.

| Check | `n` | `n > 0`? | `digit` | `largest` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 4705 | true | 5 | 5 | 470 |
| 2 | 470 | true | 0 | 5 | 47 |
| 3 | 47 | true | 7 | 7 | 4 |
| 4 | 4 | true | 4 | 7 | 0 |
| 5 | 0 | false | (skipped) | 7 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `0` skips the loop and returns the starting value 0, which happens to be correct. A number such as `3333` never changes the box after the first trip.

**Additional test:** `largestDigit(1000000000)` returns `1` (also asserted in the code above).

### Solution 08: Smallest Digit

```js
const assert = require('node:assert/strict');

function smallestDigit(n) {
  let smallest = 9;
  while (n > 0) {
    const digit = n % 10;
    if (digit < smallest) {
      smallest = digit;
    }
    n = Math.floor(n / 10);
  }
  return smallest;
}

assert.equal(smallestDigit(5391), 1);
assert.equal(smallestDigit(99), 9); // edge case: nothing is smaller than the starting 9
assert.equal(smallestDigit(4705), 0);
assert.equal(smallestDigit(987654321), 1); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** `smallest` holds the smallest digit seen so far. It starts at 9, the biggest possible digit, so that the first digit read can only keep or lower it. Each trip replaces it when the new digit is smaller. Starting at 0 would be the bug: nothing is below 0, so the answer would always be 0.

**Dry run:** the call `smallestDigit(4705)`.

| Check | `n` | `n > 0`? | `digit` | `smallest` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 4705 | true | 5 | 5 | 470 |
| 2 | 470 | true | 0 | 0 | 47 |
| 3 | 47 | true | 7 | 0 | 4 |
| 4 | 4 | true | 4 | 0 | 0 |
| 5 | 0 | false | (skipped) | 0 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `99` keeps the starting value 9, which is right. `n = 0` is outside the constraints: the loop would never run and return 9, but the digit of 0 is 0 (Problem 11 shows how to make zero count as one digit).

**Additional test:** `smallestDigit(987654321)` returns `1` (also asserted in the code above).

### Solution 09: Count the Even Digits

```js
const assert = require('node:assert/strict');

function countEvenDigits(n) {
  let count = 0;
  while (n > 0) {
    const digit = n % 10;
    if (digit % 2 === 0) {
      count = count + 1;
    }
    n = Math.floor(n / 10);
  }
  return count;
}

assert.equal(countEvenDigits(4705), 2);
assert.equal(countEvenDigits(1357), 0);
assert.equal(countEvenDigits(100), 2); // edge case: zero is even
assert.equal(countEvenDigits(2468), 4); // additional test: every digit is even
console.log('Solution 09: all tests passed');
```

**Approach:** A digit is even when dividing it by 2 leaves no remainder. The loop reads each digit, and the counter goes up only when `digit % 2 === 0` is true. Everything else is the same peeling loop as before.

**Dry run:** the call `countEvenDigits(4705)`.

| Check | `n` | `digit` | `digit % 2 === 0`? | `count` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 4705 | 5 | false | 0 | 470 |
| 2 | 470 | 0 | true | 1 | 47 |
| 3 | 47 | 7 | false | 1 | 4 |
| 4 | 4 | 4 | true | 2 | 0 |
| 5 | 0 | (loop ends) | | 2 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Zero counts as even, so `100` has two even digits. `n = 0` is outside the constraints: it has one even digit, but the loop would never run and return 0.

**Additional test:** `countEvenDigits(2468)` returns `4` (also asserted in the code above).

### Solution 10: Count a Chosen Digit

```js
const assert = require('node:assert/strict');

function countChosenDigit(n, chosen) {
  let count = 0;
  while (n > 0) {
    const digit = n % 10;
    if (digit === chosen) {
      count = count + 1;
    }
    n = Math.floor(n / 10);
  }
  return count;
}

assert.equal(countChosenDigit(70707, 7), 3);
assert.equal(countChosenDigit(4705, 9), 0); // edge case: the digit is not there
assert.equal(countChosenDigit(4705, 0), 1); // zero can be the chosen digit
assert.equal(countChosenDigit(1000000000, 0), 9); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** The loop is the same as for counting even digits, but the test is `digit === chosen`. The comparison uses strict equality between two numbers (the digit and the parameter), so there is no text involved. The parameter `chosen` is never changed.

**Dry run:** the call `countChosenDigit(70707, 7)`.

| Check | `n` | `digit` | `digit === 7`? | `count` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 70707 | 7 | true | 1 | 7070 |
| 2 | 7070 | 0 | false | 1 | 707 |
| 3 | 707 | 7 | true | 2 | 70 |
| 4 | 70 | 0 | false | 2 | 7 |
| 5 | 7 | 7 | true | 3 | 0 |
| 6 | 0 | (loop ends) | | 3 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A digit that is not in the number gives 0. Looking for 0 works only for zeros **inside** the number, so `n = 0` itself (outside the constraints) would wrongly give 0 even though it is the digit 0.

**Additional test:** `countChosenDigit(1000000000, 0)` returns `9` (also asserted in the code above).

### Solution 11: Zero Has One Digit

```js
const assert = require('node:assert/strict');

function countDigitsWithZero(n) {
  let count = 0;
  do {
    count = count + 1;
    n = Math.floor(n / 10);
  } while (n > 0);
  return count;
}

assert.equal(countDigitsWithZero(0), 1); // edge case: the digit 0 counts once
assert.equal(countDigitsWithZero(4705), 4);
assert.equal(countDigitsWithZero(7), 1);
assert.equal(countDigitsWithZero(10), 2);
assert.equal(countDigitsWithZero(1000000000), 10); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The prediction is that the plain `while` version returns 0 for the number 0, because its first check `0 > 0` is false and the body never runs. A `do...while` runs the body once **before** it checks, so the digit being looked at is always counted, and the check afterwards decides whether more digits are left. An alternative is a guard line, `if (n === 0) { return 1; }`, followed by the plain `while`.

**Dry run:** the call `countDigitsWithZero(0)`, then `countDigitsWithZero(40)`. A `do...while` checks after the body, so each row is one trip.

| Trip | `n` at the start | `count` after | `n` after the drop | `n > 0`? |
|---|---|---|---|---|
| 1 | 0 | 1 | 0 | false (stop) |

| Trip | `n` at the start | `count` after | `n` after the drop | `n > 0`? |
|---|---|---|---|---|
| 1 | 40 | 1 | 4 | true |
| 2 | 4 | 2 | 0 | false (stop) |

**Time complexity:** O(d), where d is the number of digits of `n` (at least 1).

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** `0` returns 1. Numbers with trailing zeros such as `10` are counted correctly (2). For every `n >= 1` the answer equals Problem 04's.

**Additional test:** `countDigitsWithZero(1000000000)` returns `10` (also asserted in the code above).

### Solution 12: Add the Mirror

```js
const assert = require('node:assert/strict');

function numberPlusMirror(n) {
  const original = n;
  let mirror = 0;
  while (n > 0) {
    const digit = n % 10;
    mirror = mirror * 10 + digit;
    n = Math.floor(n / 10);
  }
  return original + mirror;
}

assert.equal(numberPlusMirror(4705), 9779);
assert.equal(numberPlusMirror(120), 141); // the mirror of 120 is 21, not 021
assert.equal(numberPlusMirror(0), 0); // edge case: nothing to reverse
assert.equal(numberPlusMirror(7), 14);
assert.equal(numberPlusMirror(1000000000), 1000000001); // additional test: the mirror is 1
console.log('Solution 12: all tests passed');
```

**Approach:** The loop destroys `n`, so the first line saves it in `original`. The `mirror` box is a calculator display: each trip multiplies it by 10 (shifting the digits collected so far one place left) and adds the new digit in the ones place. The digits arrive last-first, so the finished display is the reversed number. The answer is `original + mirror`.

**Dry run:** the call `numberPlusMirror(120)`, with `original` saved as 120.

| Check | `n` | `n > 0`? | `digit` | `mirror` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 120 | true | 0 | 0 * 10 + 0 = 0 | 12 |
| 2 | 12 | true | 2 | 0 * 10 + 2 = 2 | 1 |
| 3 | 1 | true | 1 | 2 * 10 + 1 = 21 | 0 |
| 4 | 0 | false | (skipped) | 21 | 0 |

The function returns `120 + 21 = 141`.

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** Trailing zeros in `n` become leading zeros in the mirror and vanish (`120` gives mirror 21). `0` returns 0. The largest input has a mirror of 1, so the result is `1000000001`, far inside the safe whole-number range.

**Additional test:** `numberPlusMirror(1000000000)` returns `1000000001` (also asserted in the code above).

### Solution 13: Digit at a Place

```js
const assert = require('node:assert/strict');

function digitAtPlace(n, place) {
  for (let step = 1; step < place; step++) {
    n = Math.floor(n / 10);
  }
  if (n === 0 && place > 1) {
    return -1;
  }
  return n % 10;
}

assert.equal(digitAtPlace(4705, 3), 7);
assert.equal(digitAtPlace(4705, 5), -1);
assert.equal(digitAtPlace(0, 1), 0); // edge case: zero has a ones digit
assert.equal(digitAtPlace(0, 2), -1); // but no tens digit
assert.equal(digitAtPlace(100, 3), 1); // additional test: zeros are real digits
console.log('Solution 13: all tests passed');
```

**Approach:** To reach place `p` from the right, drop `p - 1` digits; then the digit you want is the new last digit. The loop `for (let step = 1; step < place; step++)` runs exactly `place - 1` times. If the number was too short, those drops leave `n` equal to 0, and a missing digit is reported as `-1`. The test needs `place > 1` because the number `0` genuinely has a digit at place 1.

**Dry run:** the call `digitAtPlace(4705, 3)`.

| Check | `step` | `step < 3`? | `n` after the body |
|---|---|---|---|
| 1 | 1 | true | 470 (it started as 4705) |
| 2 | 2 | true | 47 |
| 3 | 3 | false | 47 (loop ends) |

`n` is 47, not 0, so the function returns `47 % 10 = 7`. For `place = 5` the drops continue to 4 and then 0, so `n === 0` and the answer is -1.

**Time complexity:** O(p), where p is the `place` input: at most `p - 1` drops, even if `n` hits 0 early.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** `place` bigger than the digit count gives -1. `n = 0` with place 1 gives 0, with place 2 gives -1. `place = 1` runs the loop zero times and returns the last digit.

**Additional test:** `digitAtPlace(100, 3)` returns `1` (also asserted in the code above).

### Solution 14: The First Digit

```js
const assert = require('node:assert/strict');

function firstDigit(n) {
  while (n >= 10) {
    n = Math.floor(n / 10);
  }
  return n;
}

assert.equal(firstDigit(4705), 4);
assert.equal(firstDigit(9), 9); // edge case: one digit, the loop never runs
assert.equal(firstDigit(0), 0);
assert.equal(firstDigit(10), 1);
assert.equal(firstDigit(1000000000), 1); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** Each drop removes the rightmost digit. If we keep dropping until only one digit is left, that digit is the leftmost one of the original number. A number has more than one digit exactly when it is at least 10, so the condition is `n >= 10`. The loop never reads a digit with `%`, because the answer is simply what remains.

**Dry run:** the call `firstDigit(4705)`.

| Check | `n` | `n >= 10`? | `n` after |
|---|---|---|---|
| 1 | 4705 | true | 470 |
| 2 | 470 | true | 47 |
| 3 | 47 | true | 4 |
| 4 | 4 | false | 4 (returned) |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. The parameter is the only box.

**Edge cases:** Single digits (including 0) are returned unchanged. `10` gives 1. Using `n > 0` as the condition would drop the first digit too and always return 0.

**Additional test:** `firstDigit(1000000000)` returns `1` (also asserted in the code above).

### Solution 15: Fix the Missing Floor

```js
const assert = require('node:assert/strict');

function fixedDigitSum(n) {
  let total = 0;
  while (n > 0) {
    total = total + (n % 10);
    n = Math.floor(n / 10);
  }
  return total;
}

assert.equal(fixedDigitSum(123), 6);
assert.equal(fixedDigitSum(4705), 16);
assert.equal(fixedDigitSum(0), 0); // edge case
assert.equal(fixedDigitSum(7), 7);
assert.equal(fixedDigitSum(999999999), 81); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The only change is `Math.floor(n / 10)` in place of `n / 10`. `n / 10` turns 123 into 12.3, and then `12.3 % 10` is about 2.3, which is not a digit. `Math.floor` rounds back to the whole number 12, so each remainder is a real digit again.

**Dry run:** the fixed code on `fixedDigitSum(123)`, then the first trips of the broken code.

| Check | `n` | `n > 0`? | `digit` | `total` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 123 | true | 3 | 3 | 12 |
| 2 | 12 | true | 2 | 5 | 1 |
| 3 | 1 | true | 1 | 6 | 0 |
| 4 | 0 | false | (skipped) | 6 | 0 |

| Broken trip | `n` | remainder read | `total` after | `n` after (`n / 10`) |
|---|---|---|---|---|
| 1 | 123 | 3 | 3 | 12.3 |
| 2 | 12.3 | about 2.3 | about 5.3 | 1.23 |
| 3 | 1.23 | 1.23 | about 6.53 | 0.123 |

The broken version keeps going until `n` underflows to 0, adding smaller and smaller decimals.

**Time complexity:** O(d), where d is the number of digits of `n`. (The broken version took over 300 trips for any input.)

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `0` skips the loop and returns 0. The tests use whole-number answers, so any decimal leaking in fails `assert.equal`.

**Additional test:** `fixedDigitSum(999999999)` returns `81` (also asserted in the code above).

### Solution 16: Fix the Reverse

```js
const assert = require('node:assert/strict');

function fixedReverse(n) {
  let reversed = 0;
  while (n > 0) {
    const digit = n % 10;
    reversed = reversed * 10 + digit;
    n = Math.floor(n / 10);
  }
  return reversed;
}

assert.equal(fixedReverse(4705), 5074);
assert.equal(fixedReverse(1200), 21); // trailing zeros become leading zeros and vanish
assert.equal(fixedReverse(0), 0); // edge case
assert.equal(fixedReverse(7), 7);
assert.equal(fixedReverse(123456789), 987654321); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Each new digit goes into the ones place, so everything collected before it must move one place left first. That is `reversed * 10` (shift), then `+ digit` (insert). The broken line `digit * 10 + reversed` shifts the wrong number: the new digit moves left and lands in the tens place while the old digits stay put, so the digits pile up in the wrong places.

**Dry run:** the call `fixedReverse(123)`, next to what the broken line would give.

| Check | `n` | `digit` | correct `reversed` after | broken `reversed` after |
|---|---|---|---|---|
| 1 | 123 | 3 | 0 * 10 + 3 = 3 | 3 * 10 + 0 = 30 |
| 2 | 12 | 2 | 3 * 10 + 2 = 32 | 2 * 10 + 30 = 50 |
| 3 | 1 | 1 | 32 * 10 + 1 = 321 | 1 * 10 + 50 = 60 |
| 4 | 0 | (loop ends) | 321 | 60 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes plus the digit.

**Edge cases:** `0` skips the loop and returns 0. A number ending in zeros loses them (`1200` gives 21). The reverse of a 9-digit number can have 9 digits, which is far below the safe whole-number limit.

**Additional test:** `fixedReverse(123456789)` returns `987654321` (also asserted in the code above).

### Solution 17: Sum the Odd Places

```js
const assert = require('node:assert/strict');

function sumOddPlaces(n) {
  let total = 0;
  let place = 1;
  while (n > 0) {
    const digit = n % 10;
    if (place % 2 === 1) {
      total = total + digit;
    }
    place = place + 1;
    n = Math.floor(n / 10);
  }
  return total;
}

assert.equal(sumOddPlaces(12345), 9);
assert.equal(sumOddPlaces(4705), 12);
assert.equal(sumOddPlaces(0), 0); // edge case: the loop never runs
assert.equal(sumOddPlaces(98), 8); // only place 1 is odd
assert.equal(sumOddPlaces(987654321), 25); // additional test: 1 + 3 + 5 + 7 + 9
console.log('Solution 17: all tests passed');
```

**Approach:** `place` is a second counter that travels with `digit`. It starts at 1 for the ones digit and goes up by 1 on every trip, **after** the digit has been used. The test `place % 2 === 1` is true for places 1, 3, 5, and so on. Digits at even places are read and dropped but never added.

**Dry run:** the call `sumOddPlaces(12345)`.

| Check | `n` | `digit` | `place` | odd place? | `total` after | `n` after the drop |
|---|---|---|---|---|---|---|
| 1 | 12345 | 5 | 1 | yes | 5 | 1234 |
| 2 | 1234 | 4 | 2 | no | 5 | 123 |
| 3 | 123 | 3 | 3 | yes | 8 | 12 |
| 4 | 12 | 2 | 4 | no | 8 | 1 |
| 5 | 1 | 1 | 5 | yes | 9 | 0 |
| 6 | 0 | (loop ends) | | | 9 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `0` returns 0. A two-digit number such as `98` contributes only its ones digit. Updating `place` **before** using it would shift every digit by one place and give the other half of the digits.

**Additional test:** `sumOddPlaces(987654321)` returns `25` (also asserted in the code above).

### Solution 18: Digits of Any Integer

```js
const assert = require('node:assert/strict');

function countDigitsOfInteger(n) {
  let remaining = Math.abs(n);
  let count = 0;
  do {
    count = count + 1;
    remaining = Math.floor(remaining / 10);
  } while (remaining > 0);
  return count;
}

assert.equal(countDigitsOfInteger(-482), 3);
assert.equal(countDigitsOfInteger(0), 1); // edge case: zero has one digit
assert.equal(countDigitsOfInteger(7), 1);
assert.equal(countDigitsOfInteger(-1000000000), 10); // additional test: largest size, negative
console.log('Solution 18: all tests passed');
```

**Approach:** Two special cases, two tools. `Math.abs(n)` removes the sign once, before the loop, so `%` and `Math.floor` only ever see a non-negative number. The `do...while` runs its body before the first check, so `0` is counted as one digit. Everything else is the usual counting loop.

**Dry run:** the call `countDigitsOfInteger(-482)`, with `remaining` starting as `Math.abs(-482) = 482`. A `do...while` checks after the body, so each row is one trip.

| Trip | `remaining` at the start | `count` after | `remaining` after the drop | `remaining > 0`? |
|---|---|---|---|---|
| 1 | 482 | 1 | 48 | true |
| 2 | 48 | 2 | 4 | true |
| 3 | 4 | 3 | 0 | false (stop) |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `0` gives 1 (one trip). A negative number gives the same answer as its positive twin. Without `Math.abs`, `-482` would fail `remaining > 0` after one trip with the wrong count of 1.

**Additional test:** `countDigitsOfInteger(-1000000000)` returns `10` (also asserted in the code above).

### Solution 19: Are All Digits Even

```js
const assert = require('node:assert/strict');

function allDigitsEven(n) {
  while (n > 0) {
    const digit = n % 10;
    if (digit % 2 !== 0) {
      return false;
    }
    n = Math.floor(n / 10);
  }
  return true;
}

assert.equal(allDigitsEven(2468), true);
assert.equal(allDigitsEven(2461), false);
assert.equal(allDigitsEven(0), true); // edge case: no odd digit, and 0 is even
assert.equal(allDigitsEven(20), true); // zero is an even digit
assert.equal(allDigitsEven(1000000000), false); // additional test: only the leading 1 is odd
console.log('Solution 19: all tests passed');
```

**Approach:** To prove "all digits are even" you must look at every digit. To disprove it, one odd digit is enough. So the loop returns `false` the moment it sees an odd digit, and only a loop that ran to the end, finding no odd digit, can answer `true` afterwards. The `return true` sits **after** the closing brace of the loop, because putting it inside would stop after the first even digit.

**Dry run:** the call `allDigitsEven(2461)`, then `allDigitsEven(2468)`.

| Check | `n` | `digit` | odd? | action |
|---|---|---|---|---|
| 1 | 2461 | 1 | yes | `return false` at once |

| Check | `n` | `digit` | odd? | action |
|---|---|---|---|---|
| 1 | 2468 | 8 | no | drop, continue |
| 2 | 246 | 6 | no | drop, continue |
| 3 | 24 | 4 | no | drop, continue |
| 4 | 2 | 2 | no | drop, continue |
| 5 | 0 | (loop ends) | | `return true` |

**Time complexity:** O(d) in the worst case (all digits even), where d is the number of digits; it can stop after the first digit.

**Space complexity:** O(1) auxiliary. One digit box.

**Edge cases:** `0` skips the loop and returns `true`, which is correct. A zero digit is even and does not stop the loop. In `1000000000` the odd 1 is the **last** digit to be read, so this input forces the longest run among the `false` answers.

**Additional test:** `allDigitsEven(1000000000)` returns `false` (also asserted in the code above).

### Solution 20: Last K Digits

```js
const assert = require('node:assert/strict');

function lastKDigits(n, k) {
  let divisor = 1;
  for (let step = 0; step < k; step++) {
    divisor = divisor * 10;
  }
  return n % divisor;
}

assert.equal(lastKDigits(4705, 3), 705);
assert.equal(lastKDigits(4705, 2), 5); // the leading zero of 05 vanishes
assert.equal(lastKDigits(123, 5), 123); // edge case: fewer than k digits
assert.equal(lastKDigits(0, 3), 0);
assert.equal(lastKDigits(1000000000, 9), 0); // additional test: nine zeros
console.log('Solution 20: all tests passed');
```

**Approach:** Dividing by 10 to the power `k` leaves the last `k` digits as the remainder, because everything left of them is a whole number of `10^k`. The loop builds `10^k` by multiplying a box that starts at 1 by 10, `k` times. If `n` is smaller than the divisor, the remainder is `n` itself, which is exactly "fewer than k digits".

**Dry run:** the call `lastKDigits(4705, 3)`.

| Check | `step` | `step < 3`? | `divisor` after the body |
|---|---|---|---|
| 1 | 0 | true | 10 |
| 2 | 1 | true | 100 |
| 3 | 2 | true | 1000 |
| 4 | 3 | false | 1000 |

Then `4705 % 1000` is 705, and the function returns 705.

**Time complexity:** O(k) to build the divisor, then O(1) for the remainder.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** When `n` has fewer than `k` digits the whole number comes back. Leading zeros in the answer are not kept (`05` is 5). With `k = 9` the divisor is a billion, which is still exact.

**Additional test:** `lastKDigits(1000000000, 9)` returns `0` (also asserted in the code above).

### Solution 21: Describe a Number

```js
const assert = require('node:assert/strict');

function describeNumber(n) {
  const negative = n < 0;
  let remaining = Math.abs(n);
  let digitCount = 0;
  let digitSum = 0;
  do {
    digitSum = digitSum + (remaining % 10);
    digitCount = digitCount + 1;
    remaining = Math.floor(remaining / 10);
  } while (remaining > 0);
  return { negative, digitCount, digitSum };
}

assert.deepEqual(describeNumber(-482), { negative: true, digitCount: 3, digitSum: 14 });
assert.deepEqual(describeNumber(0), { negative: false, digitCount: 1, digitSum: 0 }); // edge case
assert.deepEqual(describeNumber(7), { negative: false, digitCount: 1, digitSum: 7 });
assert.deepEqual(describeNumber(-1000000000), { negative: true, digitCount: 10, digitSum: 1 }); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Three facts, one pass. The sign is recorded first in `negative`, because after `Math.abs` it can no longer be seen. The `do...while` makes sure `0` is visited once. Each trip updates both accumulators, so the number is taken apart only one time. `{ negative, digitCount, digitSum }` is the shorthand for `{ negative: negative, digitCount: digitCount, digitSum: digitSum }`.

**Dry run:** the call `describeNumber(-482)`, with `negative` already set to `true` and `remaining` starting at 482. Each row is one trip.

| Trip | `remaining` at the start | digit | `digitSum` after | `digitCount` after | `remaining` after the drop |
|---|---|---|---|---|---|
| 1 | 482 | 2 | 2 | 1 | 48 |
| 2 | 48 | 8 | 10 | 2 | 4 |
| 3 | 4 | 4 | 14 | 3 | 0 |

The loop ends because `0 > 0` is false, and the function returns `{ negative: true, digitCount: 3, digitSum: 14 }`.

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. A few boxes, and one small object that is returned.

**Edge cases:** `0` has `negative: false`, one digit and sum 0. Zeros inside a negative number still count as digits. Asking `n < 0` **after** the `Math.abs` line would always say `false`.

**Additional test:** `describeNumber(-1000000000)` returns `{ negative: true, digitCount: 10, digitSum: 1 }` (also asserted in the code above).

### Solution 22: Palindrome Number

```js
const assert = require('node:assert/strict');

function isPalindromeNumber(n) {
  if (n < 0) {
    return false;
  }
  const original = n;
  let reversed = 0;
  while (n > 0) {
    reversed = reversed * 10 + (n % 10);
    n = Math.floor(n / 10);
  }
  return reversed === original;
}

assert.equal(isPalindromeNumber(1221), true);
assert.equal(isPalindromeNumber(10), false); // the reverse is 1
assert.equal(isPalindromeNumber(-121), false); // edge case: negative
assert.equal(isPalindromeNumber(0), true); // edge case: zero
assert.equal(isPalindromeNumber(123454321), true); // additional test: odd number of digits
console.log('Solution 22: all tests passed');
```

**Approach:** A palindrome equals its own reverse. The loop builds the reverse (the calculator method) and uses `n` up, so `original` keeps the starting value for the comparison. Comparing with `n` after the loop would compare with 0 (Mistake 5 in the lesson). The early `return false` handles negative numbers, which would otherwise skip the loop and be compared with 0.

**Dry run:** the call `isPalindromeNumber(1221)`, with `original` saved as 1221.

| Check | `n` | `n > 0`? | digit | `reversed` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 1221 | true | 1 | 1 | 122 |
| 2 | 122 | true | 2 | 12 | 12 |
| 3 | 12 | true | 2 | 122 | 1 |
| 4 | 1 | true | 1 | 1221 | 0 |
| 5 | 0 | false | (skipped) | 1221 | 0 |

`1221 === 1221`, so the function returns `true`.

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `0` is a palindrome (its reverse is 0). `10` gives reversed 1, so `false`. Negative numbers return `false` before the loop. Single digits are always palindromes.

**Additional test:** `isPalindromeNumber(123454321)` returns `true` (also asserted in the code above).

### Solution 23: Armstrong Number

```js
const assert = require('node:assert/strict');

function isArmstrongNumber(n) {
  const original = n;

  let digitCount = 0;
  let counting = n;
  do {
    digitCount = digitCount + 1;
    counting = Math.floor(counting / 10);
  } while (counting > 0);

  let powerSum = 0;
  while (n > 0) {
    const digit = n % 10;
    powerSum = powerSum + digit ** digitCount;
    n = Math.floor(n / 10);
  }
  return powerSum === original;
}

assert.equal(isArmstrongNumber(153), true);
assert.equal(isArmstrongNumber(154), false);
assert.equal(isArmstrongNumber(9474), true);
assert.equal(isArmstrongNumber(0), true); // edge case: 0 ** 1 is 0
assert.equal(isArmstrongNumber(100), false); // additional test: 1 + 0 + 0 is not 100
console.log('Solution 23: all tests passed');
```

**Approach:** The power depends on the digit count, so the first pass counts the digits (with a `do...while`, so that 0 has one digit) on a copy named `counting`. The second pass peels the digits of `n` and adds `digit ** digitCount` for each one. The final comparison uses `original`, because both loops have used their copies up.

**Dry run:** the call `isArmstrongNumber(153)`. The first pass finds `digitCount = 3`. Second pass:

| Check | `n` | `n > 0`? | `digit` | `digit ** 3` | `powerSum` after | `n` after the drop |
|---|---|---|---|---|---|---|
| 1 | 153 | true | 3 | 27 | 27 | 15 |
| 2 | 15 | true | 5 | 125 | 152 | 1 |
| 3 | 1 | true | 1 | 1 | 153 | 0 |
| 4 | 0 | false | (skipped) | | 153 | 0 |

`153 === 153`, so the function returns `true`.

**Time complexity:** O(d), where d is the number of digits of `n`: two passes of d trips each, and each power is a single operation.

**Space complexity:** O(1) auxiliary. A handful of boxes.

**Edge cases:** `0` has one digit and `0 ** 1` is 0. The second loop never runs for 0, so `powerSum` stays 0 and equals the original, which is the right answer. Every single digit is Armstrong (`d ** 1` is `d`). Numbers such as `100` fail: `1 + 0 + 0` is 1.

**Additional test:** `isArmstrongNumber(100)` returns `false` (also asserted in the code above).

### Solution 24: Digital Root

```js
const assert = require('node:assert/strict');

function digitalRoot(n) {
  while (n >= 10) {
    let sum = 0;
    while (n > 0) {
      sum = sum + (n % 10);
      n = Math.floor(n / 10);
    }
    n = sum;
  }
  return n;
}

assert.equal(digitalRoot(38), 2);
assert.equal(digitalRoot(9875), 2);
assert.equal(digitalRoot(7), 7); // edge case: one digit already
assert.equal(digitalRoot(0), 0); // edge case: zero
assert.equal(digitalRoot(999999999), 9); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** The outer loop asks "does `n` still have two or more digits?", that is, `n >= 10`. Each of its trips runs the ordinary digit-sum loop with a fresh `sum`, and the result replaces `n`. The inner loop uses `n` up, and `n = sum` refills it. The sum is always smaller than the number (for two or more digits), so the outer loop must finish.

**Dry run:** the call `digitalRoot(9875)`. Each row is one check of the **outer** condition.

| Outer check | `n` | `n >= 10`? | inner loop computes | `n` after |
|---|---|---|---|---|
| 1 | 9875 | true | 5 + 7 + 8 + 9 = 29 | 29 |
| 2 | 29 | true | 9 + 2 = 11 | 11 |
| 3 | 11 | true | 1 + 1 = 2 | 2 |
| 4 | 2 | false | (skipped) | 2 |

**Time complexity:** O(d) for the first pass, where d is the number of digits; later passes are on much shorter numbers, so the total is a little above O(d). For inputs up to a billion the first sum is at most 81 and the second at most 16, so there are at most three outer trips.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Numbers below 10 skip both loops and are returned as they are, including 0. A multiple of 9 always ends at 9.

**Additional test:** `digitalRoot(999999999)` returns `9` (also asserted in the code above).

#### Improved approach: a formula from the remainder after dividing by 9

```js
const assert = require('node:assert/strict');

function digitalRootFormula(n) {
  if (n === 0) {
    return 0;
  }
  return 1 + ((n - 1) % 9);
}

assert.equal(digitalRootFormula(38), 2);
assert.equal(digitalRootFormula(9875), 2);
assert.equal(digitalRootFormula(0), 0);
assert.equal(digitalRootFormula(999999999), 9);

// Self-check against the loop version for the first 20000 numbers.
function digitalRootLoop(n) {
  while (n >= 10) {
    let sum = 0;
    while (n > 0) {
      sum = sum + (n % 10);
      n = Math.floor(n / 10);
    }
    n = sum;
  }
  return n;
}
for (let n = 0; n <= 20000; n++) {
  assert.equal(digitalRootFormula(n), digitalRootLoop(n));
}
console.log('Solution 24 (improved): all tests passed');
```

**Trade-offs:** A number and its digit sum leave the **same remainder when divided by 9** (because 10, 100, 1000 and every larger power of ten leave remainder 1). So the repeated digit sums never change that remainder, and the single digit left must be the remainder, with 9 standing for remainder 0. The formula `1 + (n - 1) % 9` maps `n >= 1` onto 1 to 9. It runs in O(1) time with O(1) space and no loop. The price is that the idea is less obvious than the loop; use the loop while you are learning to trace digits, and the formula when speed matters.

### Solution 25: Number from Digits

```js
const assert = require('node:assert/strict');

function numberFromDigits(digits) {
  let result = 0;
  for (const digit of digits) {
    result = result * 10 + digit;
  }
  return result;
}

assert.equal(numberFromDigits([4, 7, 0, 5]), 4705);
assert.equal(numberFromDigits([0, 0, 3]), 3); // leading zeros vanish
assert.equal(numberFromDigits([]), 0); // edge case: empty array
assert.equal(numberFromDigits([9]), 9);
assert.equal(numberFromDigits([9, 8, 7, 6, 5, 4, 3, 2, 1]), 987654321); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** The array is already in reading order, so the digits are pressed on the calculator from the first to the last. Each press shifts the display one place left (`result * 10`) and adds the new digit in the ones place. No peeling is needed, because the digits are separate values already.

**Dry run:** the call `numberFromDigits([4, 7, 0, 5])`.

| Trip | `digit` | `result` after (`result * 10 + digit`) |
|---|---|---|
| start | | 0 |
| 1 | 4 | 0 * 10 + 4 = 4 |
| 2 | 7 | 4 * 10 + 7 = 47 |
| 3 | 0 | 47 * 10 + 0 = 470 |
| 4 | 5 | 470 * 10 + 5 = 4705 |

**Time complexity:** O(L), where L is the length of the array: one multiplication and one addition per element.

**Space complexity:** O(1) auxiliary; the input array is only read.

**Edge cases:** An empty array never enters the loop and returns the starting value 0. Leading zeros contribute nothing, so `[0, 0, 3]` gives 3.

**Additional test:** `numberFromDigits([9, 8, 7, 6, 5, 4, 3, 2, 1])` returns `987654321` (also asserted in the code above).

### Solution 26: Split into Digits

```js
const assert = require('node:assert/strict');

function splitIntoDigits(n) {
  const digits = [];
  do {
    digits.unshift(n % 10);
    n = Math.floor(n / 10);
  } while (n > 0);
  return digits;
}

assert.deepEqual(splitIntoDigits(4705), [4, 7, 0, 5]);
assert.deepEqual(splitIntoDigits(0), [0]); // edge case: zero is one digit
assert.deepEqual(splitIntoDigits(100), [1, 0, 0]);
assert.deepEqual(splitIntoDigits(1000000000), [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** The peeling loop reads digits right to left, so every new digit is further **left** than all the digits collected before it. `unshift` puts it at the front of the array, and the finished array is in reading order. A `do...while` makes `0` produce `[0]`.

**Dry run:** the call `splitIntoDigits(4705)`. A `do...while` checks after the body, so each row is one trip.

| Trip | `n` at the start | digit | `digits` after | `n` after the drop | `n > 0`? |
|---|---|---|---|---|---|
| 1 | 4705 | 5 | `[5]` | 470 | true |
| 2 | 470 | 0 | `[0, 5]` | 47 | true |
| 3 | 47 | 7 | `[7, 0, 5]` | 4 | true |
| 4 | 4 | 4 | `[4, 7, 0, 5]` | 0 | false (stop) |

**Time complexity:** O(d²) in the worst case for d digits, because each `unshift` may have to move every element already in the array (about `d * (d - 1) / 2` moves in total). With at most 10 digits this is negligible.

**Space complexity:** O(d) for the returned array; auxiliary space beyond it is O(1).

**Edge cases:** `0` gives `[0]`. Zeros in the middle or the end are real digits: `100` gives `[1, 0, 0]`.

**Additional test:** `splitIntoDigits(1000000000)` returns a 1 followed by nine zeros (also asserted in the code above).

#### Improved approach: push, then reverse once

```js
const assert = require('node:assert/strict');

function splitIntoDigitsFast(n) {
  const digits = [];
  do {
    digits.push(n % 10);
    n = Math.floor(n / 10);
  } while (n > 0);
  digits.reverse();
  return digits;
}

assert.deepEqual(splitIntoDigitsFast(4705), [4, 7, 0, 5]);
assert.deepEqual(splitIntoDigitsFast(0), [0]);
assert.deepEqual(splitIntoDigitsFast(100), [1, 0, 0]);
console.log('Solution 26 (improved): all tests passed');
```

**Trade-offs:** `push` adds at the end without moving anything, and one `reverse` at the end costs O(d), so the whole function is O(d). The first version reads more naturally ("each new digit goes to the front"); this one scales better. For a number with at most ten digits both are instant, but the push-then-reverse habit pays off for long arrays later.

### Solution 27: Digit from the Left

```js
const assert = require('node:assert/strict');

function digitFromLeft(n, position) {
  let digitCount = 0;
  let counting = n;
  do {
    digitCount = digitCount + 1;
    counting = Math.floor(counting / 10);
  } while (counting > 0);

  if (position > digitCount) {
    return -1;
  }
  for (let drops = 0; drops < digitCount - position; drops++) {
    n = Math.floor(n / 10);
  }
  return n % 10;
}

assert.equal(digitFromLeft(4705, 3), 0);
assert.equal(digitFromLeft(4705, 1), 4);
assert.equal(digitFromLeft(4705, 5), -1);
assert.equal(digitFromLeft(0, 1), 0); // edge case: zero has one digit
assert.equal(digitFromLeft(1000000000, 10), 0); // additional test: the last of ten digits
console.log('Solution 27: all tests passed');
```

**Approach:** Counting from the left needs the length. The first loop finds `digitCount` (on a copy, so that `n` survives). The digit at position `p` from the left has `digitCount - p` digits to its right, so dropping exactly that many digits leaves it as the last digit, which `% 10` reads. A position past the end returns -1 before any dropping.

**Dry run:** the call `digitFromLeft(4705, 3)`. The first loop gives `digitCount = 4`, so the drop loop runs `4 - 3 = 1` time.

| Check | `drops` | `drops < 1`? | `n` after the body |
|---|---|---|---|
| 1 | 0 | true | 470 (it started as 4705) |
| 2 | 1 | false | 470 |

`470 % 10` is 0, and the function returns 0.

**Time complexity:** O(d), where d is the number of digits of `n`: one counting pass and at most `d - 1` drops.

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** A `position` bigger than the digit count returns -1. `0` has one digit, so position 1 gives 0 and position 2 gives -1. Position 1 drops `digitCount - 1` digits and returns the first digit.

**Additional test:** `digitFromLeft(1000000000, 10)` returns `0` (also asserted in the code above).

### Solution 28: Remove a Digit

```js
const assert = require('node:assert/strict');

function removeDigit(n, unwanted) {
  let built = 0;
  let place = 1;
  while (n > 0) {
    const digit = n % 10;
    if (digit !== unwanted) {
      built = built + digit * place;
      place = place * 10;
    }
    n = Math.floor(n / 10);
  }
  return built;
}

assert.equal(removeDigit(40504, 0), 454);
assert.equal(removeDigit(4705, 7), 405);
assert.equal(removeDigit(777, 7), 0); // edge case: nothing remains
assert.equal(removeDigit(123, 9), 123); // the digit is not there
assert.equal(removeDigit(1000000000, 0), 1); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Peeling meets the digits from the right, so the first kept digit becomes the ones digit of the answer, the next kept digit the tens digit, and so on. `place` holds the worth of the next free position (1, then 10, then 100, and so on). A kept digit adds `digit * place`, and only then does `place` grow. A removed digit leaves both boxes untouched, so the gap closes.

**Dry run:** the call `removeDigit(4705, 7)`.

| Check | `n` | `digit` | kept? | `built` after | `place` after | `n` after the drop |
|---|---|---|---|---|---|---|
| 1 | 4705 | 5 | yes | 5 | 10 | 470 |
| 2 | 470 | 0 | yes | 5 | 100 | 47 |
| 3 | 47 | 7 | no | 5 | 100 | 4 |
| 4 | 4 | 4 | yes | 405 | 1000 | 0 |
| 5 | 0 | (loop ends) | | 405 | 1000 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** If every digit is removed, `built` keeps 0. If the digit is absent, the number comes back unchanged. Removing a zero such as in `1000000000` leaves `1`. Growing `place` for removed digits too would leave gaps of zeros (`4705` without 7 would give 4005).

**Additional test:** `removeDigit(1000000000, 0)` returns `1` (also asserted in the code above).

### Solution 29: Swap First and Last

```js
const assert = require('node:assert/strict');

function swapFirstAndLast(n) {
  if (n < 10) {
    return n;
  }
  let place = 1;
  while (place * 10 <= n) {
    place = place * 10;
  }
  const first = Math.floor(n / place);
  const last = n % 10;
  const middle = Math.floor((n % place) / 10);
  return last * place + middle * 10 + first;
}

assert.equal(swapFirstAndLast(4705), 5704);
assert.equal(swapFirstAndLast(120), 21); // the zero moves to the front and vanishes
assert.equal(swapFirstAndLast(7), 7); // edge case: one digit
assert.equal(swapFirstAndLast(12), 21);
assert.equal(swapFirstAndLast(1000000000), 1); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The loop finds `place`, the worth of the leftmost digit (1000 for 4705). Then three pieces: `first` is `n` divided by `place`, `last` is the remainder by 10, and `middle` is what is left after removing the first digit (`n % place`) and the last (division by 10). Reassembling puts `last` in the top position and `first` in the ones position. A single digit has nothing to swap, so it is returned at once (without that guard, `place` would be 1 and the formula would add the digit twice).

**Dry run:** the call `swapFirstAndLast(4705)`. The place-finding loop:

| Check | `place` | `place * 10 <= 4705`? | `place` after |
|---|---|---|---|
| 1 | 1 | true | 10 |
| 2 | 10 | true | 100 |
| 3 | 100 | true | 1000 |
| 4 | 1000 | false (`10000 > 4705`) | 1000 |

Then `first = Math.floor(4705 / 1000) = 4`, `last = 4705 % 10 = 5`, `middle = Math.floor((4705 % 1000) / 10) = Math.floor(705 / 10) = 70`, and the result is `5 * 1000 + 70 * 10 + 4 = 5704`.

**Time complexity:** O(d), where d is the number of digits of `n`: the loop that builds `place`; the rest is O(1).

**Space complexity:** O(1) auxiliary. Five boxes.

**Edge cases:** Single digits (and 0) are returned as they are. Two digits swap places (`12` gives 21, middle is 0). A trailing zero moves to the front and disappears (`120` gives 21, `1000000000` gives 1).

**Additional test:** `swapFirstAndLast(1000000000)` returns `1` (also asserted in the code above).

### Solution 30: Strictly Increasing Digits

```js
const assert = require('node:assert/strict');

function hasStrictlyIncreasingDigits(n) {
  let previous = 10;
  while (n > 0) {
    const digit = n % 10;
    if (digit >= previous) {
      return false;
    }
    previous = digit;
    n = Math.floor(n / 10);
  }
  return true;
}

assert.equal(hasStrictlyIncreasingDigits(1357), true);
assert.equal(hasStrictlyIncreasingDigits(1337), false);
assert.equal(hasStrictlyIncreasingDigits(4705), false);
assert.equal(hasStrictlyIncreasingDigits(7), true); // edge case: one digit
assert.equal(hasStrictlyIncreasingDigits(0), true);
assert.equal(hasStrictlyIncreasingDigits(123456789), true); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Reading left to right the digits must go up. The loop reads right to left, so each digit must be smaller than the one read just before it. `previous` remembers that digit. Its starting value is 10, bigger than any digit, so the first digit read always passes. The test uses `>=` because a repeated digit also breaks "strictly" increasing. One failure is enough to return `false` at once.

**Dry run:** the call `hasStrictlyIncreasingDigits(1337)`.

| Check | `n` | `digit` | `digit >= previous`? | `previous` after | action |
|---|---|---|---|---|---|
| 1 | 1337 | 7 | `7 >= 10` false | 7 | drop |
| 2 | 133 | 3 | `3 >= 7` false | 3 | drop |
| 3 | 13 | 3 | `3 >= 3` true | 3 | `return false` |

For `1357` the digits 7, 5, 3, 1 all pass, the loop ends, and the function returns `true`.

**Time complexity:** O(d), where d is the number of digits of `n`; it can stop earlier.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** One-digit numbers and 0 pass (the loop runs at most once, always with `previous = 10`). A repeated digit fails. `4705` fails on the third digit read: the digits come as 5, 0, 7, and 7 is not smaller than the 0 read just before it.

**Additional test:** `hasStrictlyIncreasingDigits(123456789)` returns `true` (also asserted in the code above).

### Solution 31: Compare: Sum the Digits Two Ways

```js
const assert = require('node:assert/strict');

function sumDigitsTwoWays(n) {
  // Way 1: arithmetic, no text anywhere.
  let remaining = Math.abs(n);
  let byMath = 0;
  while (remaining > 0) {
    byMath = byMath + (remaining % 10);
    remaining = Math.floor(remaining / 10);
  }

  // Way 2: the text shortcut. The minus sign is a character, so it must be skipped.
  const text = String(n);
  let byText = 0;
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (character === '-') {
      continue;
    }
    byText = byText + Number(character);
  }
  return { byMath, byText };
}

assert.deepEqual(sumDigitsTwoWays(4705), { byMath: 16, byText: 16 });
assert.deepEqual(sumDigitsTwoWays(-305), { byMath: 8, byText: 8 });
assert.deepEqual(sumDigitsTwoWays(0), { byMath: 0, byText: 0 }); // edge case
assert.deepEqual(sumDigitsTwoWays(-1000000000), { byMath: 1, byText: 1 }); // additional test
assert.equal(String(1e21), '1e+21'); // why the text way fails for numbers this large (outside the constraints)
console.log('Solution 31: all tests passed');
```

**Approach:** Both ways give the same numbers; what differs is the cost and the traps. The arithmetic way works on numbers only and needs `Math.abs` for the sign. The text way reads characters, so it must skip `'-'` and convert every other character with `Number`. Without `Number`, `byText + character` would join text onto the total (`0 + '3'` is `'03'`). The text way is shorter when you already **have** text, such as an ID typed by a user (where leading zeros matter); the arithmetic way is the one that works on every number and in every base.

**Dry run:** the text way on `sumDigitsTwoWays(-305)`, where `String(-305)` is `'-305'`.

| Check | `index` | `character` | action | `byText` after |
|---|---|---|---|---|
| 1 | 0 | `'-'` | `continue` (skip) | 0 |
| 2 | 1 | `'3'` | add `Number('3')` | 3 |
| 3 | 2 | `'0'` | add `Number('0')` | 3 |
| 4 | 3 | `'5'` | add `Number('5')` | 8 |
| 5 | 4 | (loop ends) | | 8 |

The arithmetic way peels 5, 0, 3 from `305` and also reaches 8.

**Time complexity:** O(d) for both ways, where d is the number of digits of `n`.

**Space complexity:** Arithmetic way: O(1) auxiliary. Text way: O(d), because `String(n)` creates a new text with d characters (or d + 1 with a minus sign).

**Edge cases:** `0` gives 0 both ways. Negative numbers need the sign handled in both ways. For numbers from `1e21` upwards (22 digits or more) JavaScript writes the text in exponent form, as in `1e+21`, and its characters `'e'` and `'+'` turn into `NaN`, so the text way breaks (the constraints keep the input far below this).

**Additional test:** `sumDigitsTwoWays(-1000000000)` returns `{ byMath: 1, byText: 1 }` (also asserted in the code above).

### Solution 32: Reverse and Add

```js
const assert = require('node:assert/strict');

function reverseNumber(n) {
  let reversed = 0;
  while (n > 0) {
    reversed = reversed * 10 + (n % 10);
    n = Math.floor(n / 10);
  }
  return reversed;
}

function isPalindrome(n) {
  return reverseNumber(n) === n;
}

function stepsToPalindrome(n, maxSteps) {
  let steps = 0;
  while (!isPalindrome(n)) {
    if (steps === maxSteps) {
      return -1;
    }
    n = n + reverseNumber(n);
    steps = steps + 1;
  }
  return steps;
}

assert.equal(stepsToPalindrome(87, 10), 4);
assert.equal(stepsToPalindrome(121, 10), 0); // already a palindrome
assert.equal(stepsToPalindrome(196, 5), -1);
assert.equal(stepsToPalindrome(89, 24), 24); // additional test: 89 needs 24 steps
assert.equal(stepsToPalindrome(89, 23), -1); // edge case: one step short
console.log('Solution 32: all tests passed');
```

**Approach:** Two small helpers do the digit work, and the main loop is a short story: while the number is not a palindrome, add its reverse and count. The guard `steps === maxSteps` sits **inside** the loop, after the palindrome check failed: it means "still not a palindrome and no steps left". Checking the palindrome first lets a result found on the very last allowed step still count.

**Dry run:** the call `stepsToPalindrome(87, 10)`.

| Check | `n` | palindrome? | `reverseNumber(n)` | `n` after | `steps` after |
|---|---|---|---|---|---|
| 1 | 87 | no | 78 | 165 | 1 |
| 2 | 165 | no | 561 | 726 | 2 |
| 3 | 726 | no | 627 | 1353 | 3 |
| 4 | 1353 | no | 3531 | 4884 | 4 |
| 5 | 4884 | yes | (loop ends) | 4884 | 4 |

**Time complexity:** O(maxSteps * d), where d is the number of digits of the largest number reached: each step reverses once for the check and once for the addition. The numbers can grow by a digit every couple of steps.

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** A palindrome returns 0, even with `maxSteps = 0`. A number that needs more steps than allowed returns -1 (`89` needs exactly 24). `0` is a palindrome. A number such as `10` becomes `10 + 1 = 11` in one step.

**Additional test:** `stepsToPalindrome(89, 24)` returns `24` (also asserted in the code above).

### Solution 33: Happy Number

```js
const assert = require('node:assert/strict');

function sumOfSquaresOfDigits(n) {
  let total = 0;
  while (n > 0) {
    const digit = n % 10;
    total = total + digit * digit;
    n = Math.floor(n / 10);
  }
  return total;
}

function isHappyNumber(n) {
  while (n !== 1 && n !== 4) {
    n = sumOfSquaresOfDigits(n);
  }
  return n === 1;
}

assert.equal(isHappyNumber(19), true);
assert.equal(isHappyNumber(2), false);
assert.equal(isHappyNumber(1), true); // edge case: already 1
assert.equal(isHappyNumber(7), true);
assert.equal(isHappyNumber(1000000), true); // additional test: 1 followed by zeros
console.log('Solution 33: all tests passed');
```

**Approach:** The helper is the digit loop with a squared accumulator. The outer loop repeats the transformation and stops at 1 (happy) or at 4. Number 4 is the stop for unhappy numbers because they all end up in the cycle `4, 16, 37, 58, 89, 145, 42, 20, 4`, and a loop that waited for a repeat of any value could be endless. After the loop `n` is either 1 or 4, so `n === 1` answers the question.

**Dry run:** the call `isHappyNumber(19)`.

| Check | `n` | `n !== 1 && n !== 4`? | `sumOfSquaresOfDigits(n)` | `n` after |
|---|---|---|---|---|
| 1 | 19 | true | 1 + 81 = 82 | 82 |
| 2 | 82 | true | 64 + 4 = 68 | 68 |
| 3 | 68 | true | 36 + 64 = 100 | 100 |
| 4 | 100 | true | 1 + 0 + 0 = 1 | 1 |
| 5 | 1 | false | (skipped) | 1 |

The function returns `true`. For `isHappyNumber(2)` the first step gives 4, the loop stops, and `4 === 1` is `false`.

**Time complexity:** O(s * d), where s is the number of steps before reaching 1 or 4 and d the digits per step. For inputs up to a million the numbers shrink to at most three digits after one step (the sum is at most 6 * 81 = 486), and the cycle is short, so the loop is very fast.

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** `1` is happy at once (no trips). `4` is unhappy at once. Numbers like `1000000` and `10` become 1 after one step.

**Additional test:** `isHappyNumber(1000000)` returns `true` (also asserted in the code above).

### Solution 34: Compare: Reverse Two Ways

```js
const assert = require('node:assert/strict');

function reverseTwoWays(n) {
  // Way 1: arithmetic.
  let remaining = n;
  let byMath = 0;
  while (remaining > 0) {
    byMath = byMath * 10 + (remaining % 10);
    remaining = Math.floor(remaining / 10);
  }

  // Way 2: the text shortcut. Build the text backwards, then convert it to a number.
  const text = String(n);
  let reversedText = '';
  for (let index = text.length - 1; index >= 0; index--) {
    reversedText = reversedText + text[index];
  }
  const byText = Number(reversedText);

  return { byMath, byText };
}

assert.deepEqual(reverseTwoWays(4705), { byMath: 5074, byText: 5074 });
assert.deepEqual(reverseTwoWays(1200), { byMath: 21, byText: 21 });
assert.deepEqual(reverseTwoWays(0), { byMath: 0, byText: 0 }); // edge case
assert.equal(Number('0021'), 21); // the text keeps zeros, the number does not
assert.deepEqual(reverseTwoWays(1000000000), { byMath: 1, byText: 1 }); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** The arithmetic way is the calculator method. The text way visits positions from the last to the first and joins each character, so the result is the reversed **text**; it only becomes a number when `Number(...)` reads it, and a number has no leading zeros. Both ways therefore agree on the number, but only the text way ever holds `'0021'`. If the reversed value must keep its zeros (a PIN, a phone number), keep it as text.

**Dry run:** the text way on `reverseTwoWays(1200)`, where `text` is `'1200'`.

| Check | `index` | `text[index]` | `reversedText` after |
|---|---|---|---|
| 1 | 3 | `'0'` | `'0'` |
| 2 | 2 | `'0'` | `'00'` |
| 3 | 1 | `'2'` | `'002'` |
| 4 | 0 | `'1'` | `'0021'` |
| 5 | -1 | (loop ends) | `'0021'` |

`Number('0021')` is 21. The arithmetic way builds 0, 0, 2, 21 and also ends at 21.

**Time complexity:** O(d) for both ways, where d is the number of digits of `n`.

**Space complexity:** Arithmetic way: O(1) auxiliary. Text way: O(d) for `text` and `reversedText`.

**Edge cases:** `0` gives 0 both ways (`String(0)` is `'0'`). Trailing zeros of `n` vanish in both answers. The loop counting down must end at `index >= 0`; with `index > 0` the first character would be missed.

**Additional test:** `reverseTwoWays(1000000000)` returns `{ byMath: 1, byText: 1 }` (also asserted in the code above).

### Solution 35: Digit Tally

```js
const assert = require('node:assert/strict');

function digitTally(n) {
  const tally = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  do {
    const digit = n % 10;
    tally[digit] = tally[digit] + 1;
    n = Math.floor(n / 10);
  } while (n > 0);
  return tally;
}

assert.deepEqual(digitTally(1223), [0, 1, 2, 1, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(digitTally(0), [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]); // edge case: zero is a digit
assert.deepEqual(digitTally(7777), [0, 0, 0, 0, 0, 0, 0, 4, 0, 0]);
assert.deepEqual(digitTally(1000000000), [9, 1, 0, 0, 0, 0, 0, 0, 0, 0]); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Ten counters live in one array, and the slot number **is** the digit. Reading a digit and adding 1 to `tally[digit]` finds the right counter without any `if`. The `do...while` makes 0 count its own digit. The array is created before the loop, so it remembers all digits.

**Dry run:** the call `digitTally(1223)`. A `do...while` checks after the body, so each row is one trip.

| Trip | `n` at the start | `digit` | `tally` after | `n` after the drop |
|---|---|---|---|---|
| 1 | 1223 | 3 | `[0, 0, 0, 1, 0, 0, 0, 0, 0, 0]` | 122 |
| 2 | 122 | 2 | `[0, 0, 1, 1, 0, 0, 0, 0, 0, 0]` | 12 |
| 3 | 12 | 2 | `[0, 0, 2, 1, 0, 0, 0, 0, 0, 0]` | 1 |
| 4 | 1 | 1 | `[0, 1, 2, 1, 0, 0, 0, 0, 0, 0]` | 0 |

**Time complexity:** O(d), where d is the number of digits of `n`; creating the ten slots is a fixed cost.

**Space complexity:** O(1): the result always has exactly 10 slots, whatever the size of `n`.

**Edge cases:** `0` puts a 1 in slot 0. A number made of one repeated digit puts all its count in one slot. The slots always add up to the digit count of `n`.

**Additional test:** `digitTally(1000000000)` returns `[9, 1, 0, 0, 0, 0, 0, 0, 0, 0]` (also asserted in the code above).

### Solution 36: Second Largest Digit

```js
const assert = require('node:assert/strict');

function secondLargestDigit(n) {
  let largest = -1;
  let second = -1;
  while (n > 0) {
    const digit = n % 10;
    if (digit > largest) {
      second = largest;
      largest = digit;
    } else if (digit < largest && digit > second) {
      second = digit;
    }
    n = Math.floor(n / 10);
  }
  return second;
}

assert.equal(secondLargestDigit(4705), 5);
assert.equal(secondLargestDigit(777), -1);
assert.equal(secondLargestDigit(4455), 4); // a repeated champion is not the runner-up
assert.equal(secondLargestDigit(0), -1); // edge case: one digit, no runner-up
assert.equal(secondLargestDigit(1000000000), 0); // additional test: digits 1 and 0
console.log('Solution 36: all tests passed');
```

**Approach:** `largest` and `second` both start at -1, which is below every digit and means "none yet". A digit above the champion demotes the champion to `second` and takes its place. Otherwise a digit strictly between `second` and `largest` becomes the new runner-up. A digit equal to the champion matches neither test, so it changes nothing, which is exactly what "different digits" needs.

**Dry run:** the call `secondLargestDigit(4705)`.

| Check | `n` | `digit` | which test fires | `largest` after | `second` after |
|---|---|---|---|---|---|
| 1 | 4705 | 5 | `5 > -1` | 5 | -1 |
| 2 | 470 | 0 | `0 < 5` and `0 > -1` | 5 | 0 |
| 3 | 47 | 7 | `7 > 5` | 7 | 5 |
| 4 | 4 | 4 | `4 < 7` but `4 > 5` is false | 7 | 5 |
| 5 | 0 | (loop ends) | | 7 | 5 |

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** A number with one distinct digit (`777`, `5`, `0`) returns -1. A repeated champion (`4455`) is ignored, so 4 is the answer. `1000000000` has the digits 1 and 0, so 0 is the runner-up.

**Additional test:** `secondLargestDigit(1000000000)` returns `0` (also asserted in the code above).

### Solution 37: Largest Number from Digits

```js
const assert = require('node:assert/strict');

function largestFromDigits(n) {
  const tally = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  do {
    const digit = n % 10;
    tally[digit] = tally[digit] + 1;
    n = Math.floor(n / 10);
  } while (n > 0);

  let result = 0;
  for (let digit = 9; digit >= 0; digit--) {
    for (let copy = 0; copy < tally[digit]; copy++) {
      result = result * 10 + digit;
    }
  }
  return result;
}

assert.equal(largestFromDigits(4705), 7540);
assert.equal(largestFromDigits(100), 100);
assert.equal(largestFromDigits(0), 0); // edge case: the digit 0
assert.equal(largestFromDigits(2907), 9720);
assert.equal(largestFromDigits(1000000000), 1000000000); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** The biggest number puts the biggest digits first, so the order of the original digits does not matter, only how many of each there are. The first loop fills ten counters. The second part walks the counters from 9 down to 0, and for each digit presses it `tally[digit]` times on the calculator (`result * 10 + digit`). A `do...while` on the first loop makes `0` work.

**Dry run:** the call `largestFromDigits(4705)`. After counting, `tally` is `[1, 0, 0, 0, 1, 1, 0, 1, 0, 0]` (one each of 0, 4, 5 and 7).

| `digit` | `tally[digit]` | `result` after |
|---|---|---|
| 9, 8 | 0 | 0 |
| 7 | 1 | 7 |
| 6 | 0 | 7 |
| 5 | 1 | 75 |
| 4 | 1 | 754 |
| 3, 2, 1 | 0 | 754 |
| 0 | 1 | 7540 |

**Time complexity:** O(d), where d is the number of digits of `n`: d trips to count, ten counters to visit, and d presses in total.

**Space complexity:** O(1) auxiliary: the ten counters are a fixed size.

**Edge cases:** `0` gives 0. A number such as `100` is already in its best order. Because the digits are placed from the largest, a zero never ends up at the front unless every digit is zero.

**Additional test:** `largestFromDigits(1000000000)` returns `1000000000` (also asserted in the code above).

### Solution 38: Alternating Digit Sum

```js
const assert = require('node:assert/strict');

function alternatingDigitSum(n) {
  let total = 0;
  let sign = 1;
  let digitCount = 0;
  while (n > 0) {
    total = total + sign * (n % 10);
    sign = -sign;
    digitCount = digitCount + 1;
    n = Math.floor(n / 10);
  }
  if (digitCount % 2 === 0) {
    return 0 - total;
  }
  return total;
}

assert.equal(alternatingDigitSum(521), 4);
assert.equal(alternatingDigitSum(4705), -8);
assert.equal(alternatingDigitSum(7), 7);
assert.equal(alternatingDigitSum(0), 0); // edge case: no digits are read
assert.equal(alternatingDigitSum(886996), 0); // additional test: the sum is 0 with an even digit count
console.log('Solution 38: all tests passed');
```

**Approach:** The loop gives the first digit it reads (the ones digit) a plus sign and flips `sign` after every trip. The true rule gives the **leftmost** digit the plus sign. The leftmost digit is the last one read. When the number has an odd number of digits it gets the plus sign in the loop as well, because trips 1, 3 and 5 (and every odd trip) use `+`. With an even number of digits it gets a minus sign, so every sign is the opposite of the true one and the total must be negated. The code writes `0 - total` rather than `-total`, because `-0` is a different value from `0` for `assert.equal`.

**Dry run:** the call `alternatingDigitSum(4705)`.

| Check | `n` | `digit` | `sign` used | `total` after | `digitCount` after |
|---|---|---|---|---|---|
| 1 | 4705 | 5 | +1 | 5 | 1 |
| 2 | 470 | 0 | -1 | 5 | 2 |
| 3 | 47 | 7 | +1 | 12 | 3 |
| 4 | 4 | 4 | -1 | 8 | 4 |
| 5 | 0 | (loop ends) | | 8 | 4 |

The digit count 4 is even, so the function returns `0 - 8 = -8`.

**Time complexity:** O(d), where d is the number of digits of `n`.

**Space complexity:** O(1) auxiliary. Four boxes.

**Edge cases:** `0` skips the loop (count 0, even) and returns `0 - 0`, which is `0`. A negated zero would be `-0`, which prints the same but is not strictly equal to `0`. A single digit keeps its plus sign.

**Additional test:** `alternatingDigitSum(886996)` returns `0` (also asserted in the code above).

### Solution 39: Self-Dividing Numbers

```js
const assert = require('node:assert/strict');

function isSelfDividing(number) {
  let remaining = number;
  while (remaining > 0) {
    const digit = remaining % 10;
    if (digit === 0 || number % digit !== 0) {
      return false;
    }
    remaining = Math.floor(remaining / 10);
  }
  return true;
}

function selfDividingBetween(low, high) {
  const found = [];
  for (let number = low; number <= high; number++) {
    if (isSelfDividing(number)) {
      found.push(number);
    }
  }
  return found;
}

assert.deepEqual(selfDividingBetween(1, 22), [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 22]);
assert.deepEqual(selfDividingBetween(47, 85), [48, 55, 66, 77]);
assert.deepEqual(selfDividingBetween(100, 110), []); // edge case: none (zero digits, 101 fails on the 0)
assert.deepEqual(selfDividingBetween(128, 128), [128]);
assert.equal(selfDividingBetween(1, 10000).length, 339); // additional test: the whole range
console.log('Solution 39: all tests passed');
```

**Approach:** The helper `isSelfDividing` peels the digits of a **copy** named `remaining`, because the original `number` is needed in every test `number % digit`. The check for `digit === 0` comes **first** in the `||`, so the division by zero never happens (`||` stops as soon as its left side is true). One failing digit rejects the number at once. The main function is a plain range loop that collects the passing numbers.

**Dry run:** `isSelfDividing(128)`, then `isSelfDividing(102)`.

| Check | `remaining` | `digit` | `digit === 0 \|\| 128 % digit !== 0`? | result |
|---|---|---|---|---|
| 1 | 128 | 8 | `128 % 8` is 0: false | continue |
| 2 | 12 | 2 | `128 % 2` is 0: false | continue |
| 3 | 1 | 1 | `128 % 1` is 0: false | continue |
| 4 | 0 | (loop ends) | | `true` |

For 102 the first digit read is 2 (passes, since `102 % 2` is 0) and the second is 0, so the function returns `false` on the second check.

**Time complexity:** O(m * d), where m = `high - low + 1` is the size of the range and d the digits per number (at most 5 here).

**Space complexity:** O(k) for the result array, where k is how many numbers qualify; auxiliary space is otherwise O(1).

**Edge cases:** Any number with a 0 digit is rejected (`100` to `110` has none). A range of one number works. Testing `number % digit` before the zero check would produce `NaN` and give wrong answers.

**Additional test:** `selfDividingBetween(1, 10000).length` is `339` (also asserted in the code above).

### Solution 40: Digits Needed to Number the Pages

```js
const assert = require('node:assert/strict');

// Straightforward version: visit every page. Correct, but it needs n trips (too slow near a billion).
function totalDigitsWritten(n) {
  let total = 0;
  for (let page = 1; page <= n; page++) {
    let remaining = page;
    while (remaining > 0) {
      total = total + 1;
      remaining = Math.floor(remaining / 10);
    }
  }
  return total;
}

assert.equal(totalDigitsWritten(12), 15);
assert.equal(totalDigitsWritten(100), 192);
assert.equal(totalDigitsWritten(1), 1); // edge case: a one-page book
assert.equal(totalDigitsWritten(9), 9);
assert.equal(totalDigitsWritten(1000), 2893); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** For each page number, the inner loop counts its digits, and the outer loop adds them up. It is the right answer, and it is the way to produce reference values for small `n`. But it takes one trip per page (plus a few per digit), so for a billion pages it would run for minutes. The improved approach below visits only the ten or so **groups**.

**Dry run:** the call `totalDigitsWritten(12)`.

| `page` | digits of `page` | `total` after |
|---|---|---|
| 1 to 9 | 1 each | 9 |
| 10 | 2 | 11 |
| 11 | 2 | 13 |
| 12 | 2 | 15 |
| 13 | (loop ends: `13 <= 12` is false) | 15 |

**Time complexity:** O(n * d), where n is the number of pages and d the digits per page (up to 10 here).

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `n = 1` gives 1. `n = 9` gives 9 (only one-digit pages). Remember that `n` is the number of pages, not the number of digits.

**Additional test:** `totalDigitsWritten(1000)` returns `2893` (also asserted in the code above).

#### Improved approach: count by groups

```js
const assert = require('node:assert/strict');

function totalDigitsWrittenFast(n) {
  let total = 0;
  let length = 1; // how many digits the numbers of this group have
  let groupStart = 1; // first number of the group: 1, then 10, then 100
  while (groupStart <= n) {
    let groupEnd = groupStart * 10 - 1; // last number of a full group: 9, then 99, then 999
    if (groupEnd > n) {
      groupEnd = n; // the last group may stop early
    }
    total = total + (groupEnd - groupStart + 1) * length;
    length = length + 1;
    groupStart = groupStart * 10;
  }
  return total;
}

assert.equal(totalDigitsWrittenFast(12), 15);
assert.equal(totalDigitsWrittenFast(100), 192);
assert.equal(totalDigitsWrittenFast(1), 1);
assert.equal(totalDigitsWrittenFast(1000000000), 8888888899); // ten trips, not a billion
console.log('Solution 40 (improved): all tests passed');
```

| Check | `groupStart` | `groupEnd` | numbers in the group | `length` | `total` after |
|---|---|---|---|---|---|
| 1 | 1 | 9 | 9 | 1 | 9 |
| 2 | 10 | 99 | 90 | 2 | 189 |
| 3 | 100 | 100 (limited to `n`) | 1 | 3 | 192 |
| 4 | 1000 | (loop ends: `1000 <= 100` is false) | | | 192 |

**Trade-offs:** The group version runs once per **digit length**: O(d) trips, about ten for a billion pages, instead of a billion. It needs the observation that all numbers in a group have the same digit count, so counting them and multiplying replaces visiting them. Use the page-by-page loop to check your small answers, then trust the group version for large `n`.

### Solution 41: Palindrome by Half Reversal

```js
const assert = require('node:assert/strict');

function isPalindromeHalf(n) {
  if (n < 0 || (n % 10 === 0 && n !== 0)) {
    return false;
  }
  let reversedHalf = 0;
  while (n > reversedHalf) {
    reversedHalf = reversedHalf * 10 + (n % 10);
    n = Math.floor(n / 10);
  }
  return n === reversedHalf || n === Math.floor(reversedHalf / 10);
}

assert.equal(isPalindromeHalf(12321), true); // odd number of digits
assert.equal(isPalindromeHalf(1221), true); // even number of digits
assert.equal(isPalindromeHalf(10), false); // edge case: ends in 0
assert.equal(isPalindromeHalf(-121), false); // edge case: negative
assert.equal(isPalindromeHalf(0), true);
assert.equal(isPalindromeHalf(123454321), true); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** Each trip moves the last digit of `n` onto the end of `reversedHalf`. While `n` is still bigger than `reversedHalf`, the number has not been halved yet. When `n` is no longer bigger, the digits that remain in `n` are the **first half** and `reversedHalf` holds the **second half, reversed**. If the number reads the same both ways, those two are equal, except that an odd-length number also moved its middle digit into `reversedHalf`, which `Math.floor(reversedHalf / 10)` removes. The guard handles numbers ending in 0, for which the loop could end with `n = 0` and `reversedHalf = 1` and the odd-length test would say `true` by mistake.

**Dry run:** the call `isPalindromeHalf(12321)`.

| Check | `n` | `reversedHalf` | `n > reversedHalf`? | `reversedHalf` after | `n` after |
|---|---|---|---|---|---|
| 1 | 12321 | 0 | true | 1 | 1232 |
| 2 | 1232 | 1 | true | 12 | 123 |
| 3 | 123 | 12 | true | 123 | 12 |
| 4 | 12 | 123 | false | 123 | 12 |

`12 === 123` is false, but `Math.floor(123 / 10)` is 12 (the middle digit 3 is removed), and `12 === 12` is true, so the function returns `true`. For `1221` the loop stops with `n = 12` and `reversedHalf = 12`, and the first comparison succeeds.

**Time complexity:** O(d), where d is the number of digits of `n`. The loop makes about d / 2 trips, half of the full reverse.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Negative numbers and numbers that end in 0 (such as 10 and 1000000000) return `false` before the loop. `0` passes the guard (`n !== 0` is false) and the loop never runs: `0 === 0` is `true`. One-digit numbers stop at once.

**Additional test:** `isPalindromeHalf(123454321)` returns `true` (also asserted in the code above).

### Solution 42: Reverse a 32-bit Integer

```js
const assert = require('node:assert/strict');

function reverseInt32(n) {
  const sign = n < 0 ? -1 : 1;
  let remaining = Math.abs(n);
  let reversed = 0;
  while (remaining > 0) {
    reversed = reversed * 10 + (remaining % 10);
    remaining = Math.floor(remaining / 10);
  }
  const result = sign * reversed;
  if (result > 2147483647 || result < -2147483648) {
    return 0;
  }
  return result;
}

assert.equal(reverseInt32(123), 321);
assert.equal(reverseInt32(-123), -321);
assert.equal(reverseInt32(120), 21); // trailing zero vanishes
assert.equal(reverseInt32(1534236469), 0); // reversed value too big
assert.equal(reverseInt32(0), 0); // edge case
assert.equal(reverseInt32(1463847412), 2147483641); // additional test: just inside the range
console.log('Solution 42: all tests passed');
```

**Approach:** The sign is recorded first (`-1` or `1`) and the digits are reversed on `Math.abs(n)`. Multiplying by `sign` puts the sign back. JavaScript numbers are accurate for whole numbers far beyond 32 bits (up to about nine quadrillion), and a reversed 10-digit number is at most 9999999999, so the reversal itself never goes wrong and the range can be checked at the end. In a language with 32-bit integers the multiplication `reversed * 10` could overflow, and the check would have to happen before it.

**Dry run:** the call `reverseInt32(-123)`, with `sign = -1` and `remaining = 123`.

| Check | `remaining` | `remaining > 0`? | digit | `reversed` after | `remaining` after |
|---|---|---|---|---|---|
| 1 | 123 | true | 3 | 3 | 12 |
| 2 | 12 | true | 2 | 32 | 1 |
| 3 | 1 | true | 1 | 321 | 0 |
| 4 | 0 | false | (skipped) | 321 | 0 |

`result = -1 * 321 = -321`, which is inside the range, so it is returned. For `1534236469` the reversal reaches 9646324351, and `9646324351 > 2147483647` makes the function return 0.

**Time complexity:** O(d), where d is the number of digits of `n` (at most 10).

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** `0` has sign 1 and reverses to 0. Trailing zeros disappear. The upper bound is inclusive: `1463847412` reverses to `2147483641`, which fits, so it is returned. `2147483647` reverses to 7463847412, which does not fit, so its answer is 0, and so is the answer for `-2147483648`.

**Additional test:** `reverseInt32(1463847412)` returns `2147483641` (also asserted in the code above).

### Solution 43: Kaprekar's Routine

```js
const assert = require('node:assert/strict');

function kaprekarSteps(n) {
  let steps = 0;
  while (n !== 6174 && n !== 0) {
    const digits = [];
    let remaining = n;
    for (let count = 0; count < 4; count++) {
      digits.push(remaining % 10); // always four digits, so leading zeros are kept
      remaining = Math.floor(remaining / 10);
    }
    digits.sort((a, b) => a - b);

    let smallest = 0;
    let largest = 0;
    for (let index = 0; index < 4; index++) {
      smallest = smallest * 10 + digits[index];
      largest = largest * 10 + digits[3 - index];
    }
    n = largest - smallest;
    steps = steps + 1;
  }
  return n === 0 ? -1 : steps;
}

assert.equal(kaprekarSteps(3524), 3);
assert.equal(kaprekarSteps(6174), 0); // edge case: already there
assert.equal(kaprekarSteps(1111), -1); // edge case: all digits equal
assert.equal(kaprekarSteps(1000), 5); // additional test: the leading zeros matter
console.log('Solution 43: all tests passed');
```

**Approach:** Each round peels exactly four digits (a loop of four trips, not `n > 0`), so a result such as 999 is read as `9, 9, 9, 0` and the missing leading zero is kept. `sort` with `(a, b) => a - b` puts the digits in increasing order (it puts `a` first when `a - b` is negative). Reading the sorted array forwards builds the smallest number with the calculator formula, and reading it backwards builds the largest. The difference becomes the new `n`. For all-equal digits the difference is 0 and the loop stops, which the final line reports as `-1`.

**Dry run:** the call `kaprekarSteps(3524)`.

| Check | `n` | sorted digits | `smallest` | `largest` | `n` after | `steps` after |
|---|---|---|---|---|---|---|
| 1 | 3524 | 2, 3, 4, 5 | 2345 | 5432 | 3087 | 1 |
| 2 | 3087 | 0, 3, 7, 8 | 378 | 8730 | 8352 | 2 |
| 3 | 8352 | 2, 3, 5, 8 | 2358 | 8532 | 6174 | 3 |
| 4 | 6174 | (loop ends) | | | 6174 | 3 |

**Time complexity:** O(1). Every round handles exactly four digits, and every valid four-digit start reaches 6174 within 7 rounds, so the total work is bounded by a constant.

**Space complexity:** O(1) auxiliary. The array always has four elements.

**Edge cases:** `6174` returns 0 steps. Numbers such as `1111` or `7777` return -1. A result below 1000 (like 999 or 378 shown as `0378`) keeps its zero because exactly four digits are always taken.

**Additional test:** `kaprekarSteps(1000)` returns `5` (also asserted in the code above): `1000 - 0001 = 999`, then `9990 - 0999 = 8991`, `9981 - 1899 = 8082`, `8820 - 0288 = 8532`, `8532 - 2358 = 6174`.

### Solution 44: Count the Carries

```js
const assert = require('node:assert/strict');

function countCarries(a, b) {
  let carry = 0;
  let carries = 0;
  while (a > 0 || b > 0) {
    const columnSum = (a % 10) + (b % 10) + carry;
    if (columnSum >= 10) {
      carry = 1;
      carries = carries + 1;
    } else {
      carry = 0;
    }
    a = Math.floor(a / 10);
    b = Math.floor(b / 10);
  }
  return carries;
}

assert.equal(countCarries(555, 555), 3);
assert.equal(countCarries(123, 456), 0);
assert.equal(countCarries(999, 1), 3); // numbers of different length
assert.equal(countCarries(0, 0), 0); // edge case: nothing to add
assert.equal(countCarries(1000000000, 1000000000), 0); // additional test: zeros never carry
console.log('Solution 44: all tests passed');
```

**Approach:** `carry` is a state variable that remembers whether the previous column overflowed. Each column adds the two digits and the carry. A sum of 10 or more means a new carry (and one more to the count); otherwise the carry resets to 0. The loop continues while **either** number has digits left. When one number runs out, its `% 10` is 0 and its `Math.floor(b / 10)` stays 0, so the shorter number simply adds zeros. A carry out of the last column is counted when it is made, even though it creates no further column.

**Dry run:** the call `countCarries(999, 1)`.

| Check | `a` | `b` | `columnSum` | `carry` after | `carries` after |
|---|---|---|---|---|---|
| 1 | 999 | 1 | 9 + 1 + 0 = 10 | 1 | 1 |
| 2 | 99 | 0 | 9 + 0 + 1 = 10 | 1 | 2 |
| 3 | 9 | 0 | 9 + 0 + 1 = 10 | 1 | 3 |
| 4 | 0 | 0 | (loop ends) | 1 | 3 |

**Time complexity:** O(d), where d is the digit count of the longer number.

**Space complexity:** O(1) auxiliary. Two state boxes.

**Edge cases:** `0 + 0` gives 0. If one number is 0, there are no carries (`5 + 0`). The condition must use `||`: with `&&` the loop would stop when the shorter number ends, and `999 + 1` would count only one carry.

**Additional test:** `countCarries(1000000000, 1000000000)` returns `0` (also asserted in the code above).

### Solution 45: Plus One on Digits

```js
const assert = require('node:assert/strict');

function plusOneDigits(digits) {
  const result = digits.slice();
  for (let index = result.length - 1; index >= 0; index--) {
    if (result[index] < 9) {
      result[index] = result[index] + 1;
      return result;
    }
    result[index] = 0;
  }
  result.unshift(1);
  return result;
}

assert.deepEqual(plusOneDigits([1, 2, 9]), [1, 3, 0]);
assert.deepEqual(plusOneDigits([9, 9]), [1, 0, 0]);
assert.deepEqual(plusOneDigits([0]), [1]); // edge case: zero plus one
assert.deepEqual(plusOneDigits([4, 3, 2, 1]), [4, 3, 2, 2]);

const original = [1, 9];
plusOneDigits(original);
assert.deepEqual(original, [1, 9]); // the input array is not changed

const twentyNines = [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9];
assert.equal(plusOneDigits(twentyNines).join(''), '100000000000000000000'); // additional test: too big for a number
console.log('Solution 45: all tests passed');
```

**Approach:** `slice()` makes a copy, so the caller's array stays as it was. The loop starts at the **last** digit, the one that receives the +1. A digit below 9 absorbs it and the work is finished (the early `return`). A 9 becomes 0 and "hands the carry left" simply by letting the loop continue to the next index. If the loop ends, every digit was a 9 and is now 0, so a 1 is placed in front with `unshift`.

**Dry run:** the call `plusOneDigits([1, 2, 9])`, starting with `result = [1, 2, 9]`.

| Check | `index` | `result[index]` | `< 9`? | action | `result` after |
|---|---|---|---|---|---|
| 1 | 2 | 9 | no | set to 0, continue | `[1, 2, 0]` |
| 2 | 1 | 2 | yes | add 1, `return` | `[1, 3, 0]` |

**Time complexity:** O(L), where L is the length of the array: at most one visit per element, plus the copy (and, in the all-9 case, one `unshift` that moves L elements).

**Space complexity:** O(L) for the returned copy; auxiliary space beyond it is O(1).

**Edge cases:** `[0]` becomes `[1]`. `[9]` becomes `[1, 0]`. A number with 20 nines is too long for a JavaScript number to hold exactly, but the array version handles it. The input array is never modified.

**Additional test:** `plusOneDigits` of twenty 9s returns a 1 followed by twenty 0s (also asserted in the code above).

### Solution 46: Barcode Check Digit

```js
const assert = require('node:assert/strict');

function isValidEan13(code) {
  let total = 0;
  let weight = 1;
  while (code > 0) {
    const digit = code % 10;
    total = total + digit * weight;
    weight = weight === 1 ? 3 : 1;
    code = Math.floor(code / 10);
  }
  return total % 10 === 0;
}

assert.equal(isValidEan13(4006381333931), true);
assert.equal(isValidEan13(4006381333932), false);
assert.equal(isValidEan13(0), true); // edge case: every weighted term is 0
assert.equal(isValidEan13(5555), true); // short numbers: the missing digits are zeros
assert.equal(isValidEan13(9780306406157), true); // additional test: a real ISBN-13
console.log('Solution 46: all tests passed');
```

**Approach:** The peeling loop reads the digits from the right, which is exactly the order the rule counts in. `weight` starts at 1 for the first digit read (the check digit) and flips between 1 and 3 after each use, so the digits at the odd places count once and those at the even places count three times. A barcode that starts with zeros loses them when stored as a number, but a missing leading digit would have been 0, and `0 * weight` adds nothing. So the loop does not need to know there are 13 digits.

**Dry run:** the call `isValidEan13(5555)`, a short number that follows the same rule.

| Check | `code` | `digit` | `weight` | `total` after | `code` after the drop |
|---|---|---|---|---|---|
| 1 | 5555 | 5 | 1 | 5 | 555 |
| 2 | 555 | 5 | 3 | 20 | 55 |
| 3 | 55 | 5 | 1 | 25 | 5 |
| 4 | 5 | 5 | 3 | 40 | 0 |
| 5 | 0 | (loop ends) | | 40 | 0 |

`40 % 10 === 0`, so the function returns `true`. For `4006381333931` the thirteen weighted terms add up to 90.

**Time complexity:** O(d), where d is the number of digits (at most 13).

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `0` has total 0 and passes: the check does not know whether the barcode is real. A single wrong digit changes the total by 1 to 9 (weight 1) or by 3 to 27 in steps of 3 (weight 3), and none of those is a multiple of 10, so a one-digit typing error is always caught. Swapping two neighbouring digits is caught unless they differ by exactly 5 (equal digits change nothing).

**Additional test:** `isValidEan13(9780306406157)` returns `true` (also asserted in the code above).

### Solution 47: Changes to a Palindrome

```js
const assert = require('node:assert/strict');

function splitIntoDigits(n) {
  const digits = [];
  do {
    digits.unshift(n % 10);
    n = Math.floor(n / 10);
  } while (n > 0);
  return digits;
}

function changesToPalindrome(n) {
  const digits = splitIntoDigits(n);
  let left = 0;
  let right = digits.length - 1;
  let changes = 0;
  while (left < right) {
    if (digits[left] !== digits[right]) {
      changes = changes + 1;
    }
    left = left + 1;
    right = right - 1;
  }
  return changes;
}

assert.equal(changesToPalindrome(1234), 2);
assert.equal(changesToPalindrome(12321), 0);
assert.equal(changesToPalindrome(1000), 1);
assert.equal(changesToPalindrome(7), 0); // edge case: one digit
assert.equal(changesToPalindrome(0), 0);
assert.equal(changesToPalindrome(123456789), 4); // additional test: odd length, the 5 is never compared
console.log('Solution 47: all tests passed');
```

**Approach:** A palindrome needs the digit at position `i` from the left to equal the digit at position `i` from the right. So walk two positions towards each other: `left` from the front and `right` from the back. Each pair that differs costs one change, because setting either digit equal to the other fixes that pair and touches nothing else. The loop stops when the positions meet or cross, so the middle digit of an odd-length number is never compared with anything.

**Dry run:** the call `changesToPalindrome(1234)`, with `digits = [1, 2, 3, 4]`.

| Check | `left` | `right` | `left < right`? | digits compared | `changes` after |
|---|---|---|---|---|---|
| 1 | 0 | 3 | true | 1 and 4: different | 1 |
| 2 | 1 | 2 | true | 2 and 3: different | 2 |
| 3 | 2 | 1 | false | (loop ends) | 2 |

**Time complexity:** O(d), where d is the number of digits: building the array takes up to O(d²) with `unshift` (about 10 digits at most here), and the comparison loop makes d / 2 trips.

**Space complexity:** O(d) for the digit array.

**Edge cases:** One-digit numbers and `0` need 0 changes (the loop never runs). Palindromes need 0. For an odd length the middle digit is skipped automatically.

**Additional test:** `changesToPalindrome(123456789)` returns `4` (also asserted in the code above): the pairs (1, 9), (2, 8), (3, 7) and (4, 6) all differ.

### Solution 48: Next Bigger Number

```js
const assert = require('node:assert/strict');

function nextBiggerNumber(n) {
  const digits = [];
  do {
    digits.unshift(n % 10);
    n = Math.floor(n / 10);
  } while (n > 0);

  // Step 1: the pivot is the rightmost digit that is smaller than the digit after it.
  let pivot = digits.length - 2;
  while (pivot >= 0 && digits[pivot] >= digits[pivot + 1]) {
    pivot = pivot - 1;
  }
  if (pivot < 0) {
    return -1;
  }

  // Step 2: swap the pivot with the rightmost digit that is bigger than it.
  let swapWith = digits.length - 1;
  while (digits[swapWith] <= digits[pivot]) {
    swapWith = swapWith - 1;
  }
  const saved = digits[pivot];
  digits[pivot] = digits[swapWith];
  digits[swapWith] = saved;

  // Step 3: the tail is still in decreasing order, so reading it backwards gives increasing order.
  let result = 0;
  for (let index = 0; index <= pivot; index++) {
    result = result * 10 + digits[index];
  }
  for (let index = digits.length - 1; index > pivot; index--) {
    result = result * 10 + digits[index];
  }
  return result;
}

assert.equal(nextBiggerNumber(1234), 1243);
assert.equal(nextBiggerNumber(534976), 536479);
assert.equal(nextBiggerNumber(4321), -1);
assert.equal(nextBiggerNumber(1999), 9199);
assert.equal(nextBiggerNumber(7), -1); // edge case: one digit
assert.equal(nextBiggerNumber(1000), -1); // edge case: zeros cannot move to the front
assert.equal(nextBiggerNumber(987654312), 987654321); // additional test: only the tail changes
console.log('Solution 48: all tests passed');
```

**Approach:** Keeping a long left part and changing only a short right part gives the smallest increase. The tail to the right of the pivot is in decreasing order (it is the largest arrangement of its digits), so nothing inside it can be rearranged to get bigger. The pivot is the first place, from the right, where a bigger arrangement exists. Swapping it with the **smallest** digit bigger than it (the rightmost one, because the tail is decreasing) raises that place by the least amount. Then the tail can be made as small as possible, which means increasing order. Because the tail was decreasing before the swap, and the swap keeps it decreasing, reading it backwards gives increasing order without any sorting.

**Dry run:** the call `nextBiggerNumber(534976)`, with `digits = [5, 3, 4, 9, 7, 6]`.

| Step | what happens | `digits` after |
|---|---|---|
| pivot search | index 4 (7) is not smaller than the 6 after it, and index 3 (9) is not smaller than the 7 after it, but index 2 (4) is smaller than the 9 after it, so `pivot = 2` | `[5, 3, 4, 9, 7, 6]` |
| swap search | rightmost digit bigger than 4 is 6 at index 5 | `[5, 3, 4, 9, 7, 6]` |
| swap | positions 2 and 5 exchange | `[5, 3, 6, 9, 7, 4]` |
| build | keep `5, 3, 6`, then read the tail backwards: 4, 7, 9 | result 536479 |

**Time complexity:** O(d²) for building the array with `unshift`, where d is the number of digits, plus O(d) for the searches and the rebuild. With at most 10 digits this is instant; building with `push` and `reverse` (Problem 26's improved approach) would make the whole function O(d).

**Space complexity:** O(d) for the digit array.

**Edge cases:** A number whose digits are already in non-increasing order (`4321`, `1000`, `7`, `999`) has no pivot and returns -1. A zero can never be placed first, so `1000` is already the largest arrangement. Equal digits use `>=` and `<=` in the searches, so the pivot is a strictly smaller digit.

**Additional test:** `nextBiggerNumber(987654312)` returns `987654321` (also asserted in the code above).

### Solution 49: The Nth Digit

```js
const assert = require('node:assert/strict');

function nthDigitOfSequence(n) {
  let length = 1; // how many digits each number in this group has
  let count = 9; // how many numbers are in this group
  let start = 1; // the first number in this group
  while (n > length * count) {
    n = n - length * count;
    length = length + 1;
    count = count * 10;
    start = start * 10;
  }

  const number = start + Math.floor((n - 1) / length);
  const position = ((n - 1) % length) + 1; // counted from the left, starting at 1
  let remaining = number;
  for (let drops = 0; drops < length - position; drops++) {
    remaining = Math.floor(remaining / 10);
  }
  return remaining % 10;
}

assert.equal(nthDigitOfSequence(3), 3);
assert.equal(nthDigitOfSequence(11), 0);
assert.equal(nthDigitOfSequence(12), 1);
assert.equal(nthDigitOfSequence(190), 1);
assert.equal(nthDigitOfSequence(1), 1); // edge case: the very first digit
assert.equal(nthDigitOfSequence(1000000000), 1); // additional test: the largest input
console.log('Solution 49: all tests passed');
```

**Approach:** The group of `length`-digit numbers has `count` numbers and fills `length * count` positions. While `n` is beyond a whole group, subtract the group and move to the next one (`length` grows by 1, `count` and `start` grow by a factor of 10). Now `n` points inside the current group. The group numbers are `start`, `start + 1`, `start + 2` and so on, and each takes `length` positions, so the number that holds the digit is `start + Math.floor((n - 1) / length)`, and the digit is the `((n - 1) % length) + 1`-th from the left. The last lines are the "digit from the left" trick of Problem 27: drop the digits to its right, then read the last one.

**Dry run:** the call `nthDigitOfSequence(190)`.

| Step | `n` | `length` | `count` | `start` | what happens |
|---|---|---|---|---|---|
| start | 190 | 1 | 9 | 1 | `190 > 9`: subtract 9 |
| after group 1 | 181 | 2 | 90 | 10 | `181 > 180`: subtract 180 |
| after group 2 | 1 | 3 | 900 | 100 | `1 > 2700` is false: stop |

Then `number = 100 + Math.floor(0 / 3) = 100`, `position = (0 % 3) + 1 = 1`, and the loop drops `3 - 1 = 2` digits (100, then 10, then 1). The result is `1 % 10 = 1`.

**Time complexity:** O(d), where d is the number of digits of the number that holds the answer (at most 9): one trip per skipped group, then at most d drops.

**Space complexity:** O(1) auxiliary. A handful of boxes.

**Edge cases:** `n = 1` is the digit 1. The first digit of a number is read with `position = 1`, the last with `position = length`. Position 10 is the 1 of `10`, position 11 its 0. The values stay far below the safe whole-number limit (the largest group arithmetic is about `9 * 10^8 * 9`).

**Additional test:** `nthDigitOfSequence(1000000000)` returns `1` (also asserted in the code above).

### Solution 50: Count the Ones

```js
const assert = require('node:assert/strict');

// Straightforward version: peel every number from 1 to n. Correct, but slow for large n.
function countOnesUpTo(n) {
  let ones = 0;
  for (let number = 1; number <= n; number++) {
    let remaining = number;
    while (remaining > 0) {
      if (remaining % 10 === 1) {
        ones = ones + 1;
      }
      remaining = Math.floor(remaining / 10);
    }
  }
  return ones;
}

assert.equal(countOnesUpTo(13), 6);
assert.equal(countOnesUpTo(100), 21);
assert.equal(countOnesUpTo(0), 0); // edge case: no numbers at all
assert.equal(countOnesUpTo(1), 1);
assert.equal(countOnesUpTo(1000), 301); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** The outer loop visits every number, and the inner loop is the "count a chosen digit" loop of Problem 10. It is simple and correct, and it gives reference answers for small `n`, but its work grows with `n`: about a billion numbers would take minutes. The improved version below counts by place instead.

**Dry run:** the call `countOnesUpTo(13)`. Only the numbers that contain a 1 change `ones`.

| `number` | digits peeled | ones added | `ones` after |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 to 9 | | 0 | 1 |
| 10 | 0, 1 | 1 | 2 |
| 11 | 1, 1 | 2 | 4 |
| 12 | 2, 1 | 1 | 5 |
| 13 | 3, 1 | 1 | 6 |

**Time complexity:** O(n * d), where d is the number of digits of the numbers (at most 10).

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `n = 0` gives 0 (the loop never runs). Numbers such as `11` and `111` contain several ones and add several.

**Additional test:** `countOnesUpTo(1000)` returns `301` (also asserted in the code above).

#### Improved approach: count place by place

```js
const assert = require('node:assert/strict');

function countOnesUpToFast(n) {
  let ones = 0;
  for (let place = 1; place <= n; place = place * 10) {
    const high = Math.floor(n / (place * 10)); // the digits above this place
    const current = Math.floor(n / place) % 10; // the digit at this place
    const low = n % place; // the digits below this place
    ones = ones + high * place; // every complete block of 10 * place numbers has `place` ones here
    if (current > 1) {
      ones = ones + place;
    } else if (current === 1) {
      ones = ones + low + 1;
    }
  }
  return ones;
}

assert.equal(countOnesUpToFast(13), 6);
assert.equal(countOnesUpToFast(100), 21);
assert.equal(countOnesUpToFast(0), 0);
assert.equal(countOnesUpToFast(1000000000), 900000001); // ten places, not a billion numbers

// Self-check against the straightforward version.
function countOnesSlow(n) {
  let ones = 0;
  for (let number = 1; number <= n; number++) {
    let remaining = number;
    while (remaining > 0) {
      if (remaining % 10 === 1) {
        ones = ones + 1;
      }
      remaining = Math.floor(remaining / 10);
    }
  }
  return ones;
}
for (let n = 0; n <= 3000; n++) {
  assert.equal(countOnesUpToFast(n), countOnesSlow(n));
}
console.log('Solution 50 (improved): all tests passed');
```

| `place` | `high` | `current` | `low` | ones added | `ones` after |
|---|---|---|---|---|---|
| 1 | 1 | 3 | 0 | `1 * 1` for the block, `+ 1` since `current > 1` | 2 |
| 10 | 0 | 1 | 3 | `0 * 10` for the block, `+ 3 + 1` since `current === 1` | 6 |
| 100 | (loop ends: `100 <= 13` is false) | | | | 6 |

This is the call `countOnesUpToFast(13)`. **Trade-offs:** For one place, the numbers 0 to `n` split into complete blocks of `10 * place` numbers (each block has exactly `place` numbers with a 1 at this place) plus one partial block that depends on the `current` digit: nothing when it is 0, a full `place` when it is above 1, and `low + 1` when it is exactly 1. The loop makes one trip per place, so about 10 trips for a billion. The price is that the reasoning is harder than the first version; the self-check in the code compares both versions for every `n` up to 3000.

