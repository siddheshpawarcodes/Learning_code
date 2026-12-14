# Primitive Data Types: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 0**
> **Prerequisites:** [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md) (read this topic's [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Name the seven **primitive types**, write a literal for each, and predict what `typeof` reports, including its quirks.
- Produce and test `Infinity`, `-Infinity` and `NaN` with `Number.isFinite` and `Number.isNaN`.
- Explain and avoid **floating-point** surprises: count money in whole cents and round before comparing.
- Respect the **safe-integer** limit, check it with `Number.isSafeInteger`, and use **BigInt** for exact huge whole numbers without mixing it with numbers.
- Tell `undefined` from `null`, and recognise a `symbol`.
- Explain why primitives (strings included) **cannot be changed in place**, and keep the new value that a tool returns.
- Use the first algorithm habits that grow from this topic: `Infinity` as a starting value, a midpoint that cannot lose digits, and repeated squaring.

## The concept in brief

A **primitive** is a small, unchangeable value. JavaScript has seven kinds: number, string, boolean, undefined, null, bigint and symbol, and the **type belongs to the value, not to the box that holds it**. Numbers cover whole and decimal values and include `Infinity` and `NaN`. Decimals are stored approximately (`0.1 + 0.2` is `0.30000000000000004`), and whole numbers are exact only up to `Number.MAX_SAFE_INTEGER`. `BigInt` is exact for any size, but never mixes with numbers. `undefined` means "nothing was provided" and `null` means "nothing is intended". The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
typeof value                 a lowercase string: 'number', 'string', 'boolean', 'undefined', 'bigint', 'symbol', 'object' (for null), 'function'
Number.isNaN(x)              true only for NaN            Number.isFinite(x)       true for an ordinary number
Number.isInteger(x)          true for a whole number      Number.isSafeInteger(x)  true for a whole number inside the safe range
Number.MAX_SAFE_INTEGER      9007199254740991             Number.MAX_VALUE         about 1.8e308
Math.round(x)  Math.trunc(x)  Math.abs(x)  Math.min(a, b)  Math.max(a, b)
text.length                  text.toUpperCase()           text.toLowerCase()
123n                         a bigint literal (no decimals, never mixed with numbers)
Symbol('label')              a one-of-a-kind value
```

These tools are all explained in section D3 of the lesson. A few extra ones (`Math.pow`, `Math.sign`, `Number.EPSILON`) are explained inside the problem that needs them. There are no `if` statements, loops, `<` or `>` comparisons, `%` or `&&` yet: those arrive in later lessons, so every solution here is built from expressions, `===`, `!==` and the tools above.

**The practice template.** Each problem gives a function whose body you fill in; `return` hands the answer back, exactly as in [the first lesson](../01-values-and-variables/lesson.md). Check your work with `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(actual, expected);` line per example. A BigInt expected value needs its `n` (`assert.equal(sum, 15n)`), and for `NaN` write `assert.equal(Number.isNaN(result), true)`.

## Worked examples

### Worked Example 1: Price Per Metre in Whole Cents

**Restate the task.** A shop sells cable on rolls. Given the price of a whole roll in dollars (a decimal) and the number of whole metres on the roll, return what one metre costs in **whole cents**, rounded to the nearest cent.

**Inputs and output.**

- `rollPriceDollars`: the roll's price, with at most two decimals.
- `metres`: whole metres on the roll, at least 1.
- Output: the price of one metre as a whole number of cents.

**Solve it by hand first.** A 7.50 roll with 3 metres: 7.50 dollars is 750 cents, and `750 / 3 = 250`. A 10.00 roll with 3 metres: 1000 cents, and `1000 / 3` is `333.33...`, which rounds to 333.

**Why cents first?** Dollars such as `4.35` are stored approximately: `4.35 * 100` is `434.99999999999994`, one hair below the 435 we mean. `Math.round` turns the approximation into the exact whole number, and from then on every number is a whole number, which the computer stores exactly.

**Plan in pseudocode.**

```text
rollCents      = round(rollPriceDollars * 100)
centsPerMetre  = round(rollCents / metres)
return centsPerMetre
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function pricePerMetreCents(rollPriceDollars, metres) {
  const rollCents = Math.round(rollPriceDollars * 100);
  const centsPerMetre = Math.round(rollCents / metres);
  return centsPerMetre;
}

assert.equal(pricePerMetreCents(7.5, 3), 250);
assert.equal(pricePerMetreCents(10, 3), 333);
assert.equal(pricePerMetreCents(4.35, 1), 435);
console.log('pricePerMetreCents works');
```

```output
pricePerMetreCents works
```

**Trace of the call `pricePerMetreCents(10, 3)`.**

| Step | Line | `rollPriceDollars` | `metres` | `rollCents` | `centsPerMetre` |
|---|---|---|---|---|---|
| 1 | call `pricePerMetreCents(10, 3)` | 10 | 3 | (none) | (none) |
| 2 | `const rollCents = Math.round(rollPriceDollars * 100);` | 10 | 3 | 1000 | (none) |
| 3 | `const centsPerMetre = Math.round(rollCents / metres);` (1000 / 3 = 333.33..., rounds to 333) | 10 | 3 | 1000 | 333 |
| 4 | `return centsPerMetre;` hands back 333 | 10 | 3 | 1000 | 333 |

### Worked Example 2: Is the Sum Still Exact?

**Restate the task.** Add two whole numbers and report whether the sum is still **exact**, meaning a safe integer.

**Inputs and output.** `first` and `second` are non-negative safe integers. The output is a boolean.

**Solve it by hand first.** `4000 + 5000 = 9000` is far inside the limit, so `true`. `Number.MAX_SAFE_INTEGER + 1` is `9007199254740992`, one past the limit, so `false`. `Number.MAX_SAFE_INTEGER + 0` stays exactly at the limit, so `true`.

**The key idea.** You do not have to predict whether rounding happened. Compute the sum, then ask the result with `Number.isSafeInteger`. If the true sum is past the limit, the stored sum is past it too, so the question answers `false`.

**Plan in pseudocode.**

```text
sum = first + second
return isSafeInteger(sum)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sumIsExact(first, second) {
  const sum = first + second;
  return Number.isSafeInteger(sum);
}

assert.equal(sumIsExact(4000, 5000), true);
assert.equal(sumIsExact(Number.MAX_SAFE_INTEGER, 1), false);
assert.equal(sumIsExact(Number.MAX_SAFE_INTEGER - 1, 1), true);
assert.equal(sumIsExact(Number.MAX_SAFE_INTEGER, 0), true);
console.log('sumIsExact works');
```

```output
sumIsExact works
```

**Trace of the call `sumIsExact(Number.MAX_SAFE_INTEGER, 1)`.**

| Step | Line | `first` | `second` | `sum` | Handed back |
|---|---|---|---|---|---|
| 1 | call starts | 9007199254740991 | 1 | (none) | |
| 2 | `const sum = first + second;` | 9007199254740991 | 1 | 9007199254740992 | |
| 3 | `return Number.isSafeInteger(sum);` (the sum is past the limit) | 9007199254740991 | 1 | 9007199254740992 | `false` |

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C2 to C4 and G.
2. **Do the problems in order.** Problems 01 to 10 use one idea each. Later problems combine them.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand** first.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` per example.
   - Write your code between the curly braces, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution and read the trace table.
4. **Tick the Practice status boxes** as you go.
5. **Predict first.** Several problems (13, 16, 35, 36 and others) ask what JavaScript will do. Write your prediction down before you run anything. Being surprised is part of the lesson.
6. **Problem 50 prints as well as returns.** Its solution checks the printed lines with a small ready-made helper called `captureLogs`; treat it as a black box for now.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Name the Type | Beginner | `typeof` evaluates to a lowercase string |
| 2 | Whole or Decimal | Beginner | one number type, `Number.isInteger` |
| 3 | Divide by Zero | Beginner | division by zero gives `Infinity` or `NaN`, not an error |
| 4 | Make a NaN | Beginner | `0 / 0`, and `NaN` is not equal to itself |
| 5 | Count the Characters | Beginner | `text.length` counts spaces too |
| 6 | Make a Loud Copy | Beginner | `toUpperCase()` returns a new string |
| 7 | Is It a Boolean | Beginner | `typeof` compared with `'boolean'` |
| 8 | A Box With Nothing In It | Beginner | a `let` box without a value holds `undefined` |
| 9 | Empty on Purpose | Beginner | writing `null` deliberately |
| 10 | Write a BigInt | Beginner | a bigint literal ends in `n` |
| 11 | Is It Safe | Beginner | `Number.isSafeInteger` |
| 12 | Add Two Prices | Beginner | rounding a decimal sum to cents |
| 13 | Do the Decimals Add Up | Beginner | predicting `===` on calculated decimals |
| 14 | Beyond the Biggest Number | Beginner | overflow to `Infinity` |
| 15 | Write It with an Exponent | Beginner | `e` notation in number literals |
| 16 | NaN Is a Number | Beginner | the `typeof NaN` quirk |
| 17 | Dollars to Cents | Beginner | `Math.round` after scaling by 100 |
| 18 | Was Anything Passed In | Beginner | a missing input is `undefined` |
| 19 | null Is Not undefined | Beginner | testing for `null` with `===` |
| 20 | Fix the Type Name | Beginner | the exact names `typeof` reports |
| 21 | Cents Left Over | Basic | a remainder from `Math.trunc`, without `%` |
| 22 | Nearly Equal | Basic | comparing calculated decimals after rounding |
| 23 | Room Before the Limit | Basic | the safe limit as a number you can subtract from |
| 24 | Multiply Without Losing Digits | Basic | exact BigInt arithmetic |
| 25 | Fix the Mixed Types | Basic | BigInt and number do not mix |
| 26 | Fix the NaN Check | Basic | `Number.isNaN` instead of `=== NaN` |
| 27 | Case Matters | Basic | strings compare by content and case |
| 28 | Fix the Ignored Copy | Basic | strings cannot change; store the new one |
| 29 | Two Symbols, Same Label | Basic | every symbol is unique |
| 30 | Range with Infinity Starts | Basic | `Infinity` and `-Infinity` as starting values |
| 31 | Split the Bill in Cents | Intermediate | exact cents, then whole-number division |
| 32 | Round to Chosen Places | Intermediate | scale, round and unscale with `Math.pow` |
| 33 | Adding Ten Times or Multiplying | Intermediate | comparing two ways to calculate |
| 34 | One Check for Three Inputs | Intermediate | `NaN` spreads, so check the result once |
| 35 | Five Type Names in One Line | Intermediate | `typeof` on several values, joined |
| 36 | What Type Does Plus Give | Intermediate | `typeof` of a whole calculation |
| 37 | The Self-Comparison Trick | Intermediate | `value !== value` is true only for `NaN` |
| 38 | Largest Safe Amount | Intermediate | the safe limit applied to smaller units |
| 39 | Divides Evenly | Intermediate | `Number.isInteger` as a divisibility test |
| 40 | Discount in Whole Cents | Intermediate | a percentage of a whole amount, rounded once |
| 41 | Does the Step Survive | Medium | a small step vanishes next to a big number |
| 42 | Detect Negative Zero | Medium | `1 / value` reveals `-0` |
| 43 | Count the Safe Integers | Medium | an exact count with BigInt |
| 44 | Repeated Squaring | Medium | fewer multiplications for a big power |
| 45 | Multiply Before Dividing | Medium | BigInt division order |
| 46 | Round Each or Round the Total | Medium | when the order of rounding matters |
| 47 | Round Half Away from Zero | Medium | `Math.round` on negative halves |
| 48 | Safe Squared Distance | Medium | checking that squares and their sum stay exact |
| 49 | Safe Midpoint | Medium | a midpoint that cannot lose digits |
| 50 | Type Report Printer | Medium | printing and returning in one function |

## Problems

### Problem 01: Name the Type

- **Difficulty:** Beginner
- **Concepts:** `typeof`, a string result, `return`
- **Problem description:** Every value has a type, and the operator `typeof` tells you which. You write it in front of a value, and it evaluates to a lowercase string such as `'number'`. Fill in `typeNameOf` so that it hands back the type name of whatever value it receives.
- **Input:** `value`, any value (number, string, boolean, undefined, null, bigint or symbol).
- **Output:** the type name, as a string.
- **Constraints:** one input; return the name exactly as `typeof` reports it.
- **Example:**

  ```text
  Input:  typeNameOf(42)
  Output: 'number'
  Input:  typeNameOf('42')
  Output: 'string'
  Input:  typeNameOf(7.5)
  Output: 'number'
  ```

- **Explanation:** `42` and `7.5` are both numbers, because JavaScript has one number type for whole and decimal values. The quotes in `'42'` make it a string.
- **Hints:**
  - **Hint 1:** You do not have to work out the type yourself. JavaScript has an operator for it.
  - **Hint 2:** The operator is the word `typeof`, followed by a space and the value.
  - **Hint 3:** `return`, then `typeof` and the input box, then a semicolon.
- **Starter code:**

  ```js
  function typeNameOf(value) {
    // TODO: return the type name of value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Whole or Decimal

- **Difficulty:** Beginner
- **Concepts:** one number type, `Number.isInteger`
- **Problem description:** JavaScript does not keep separate types for whole numbers and decimals: `7` and `7.5` are both numbers. Sometimes you still need to know whether a number is **whole** (it has no decimal part). The built-in tool `Number.isInteger(x)` answers that with `true` or `false`. Fill in `isWholeNumber` to return that answer.
- **Input:** `value`, a number.
- **Output:** `true` when the number is whole, otherwise `false`.
- **Constraints:** the input is always a number.
- **Example:**

  ```text
  Input:  isWholeNumber(7)
  Output: true
  Input:  isWholeNumber(7.5)
  Output: false
  Input:  isWholeNumber(7.0)
  Output: true
  ```

- **Explanation:** `7.0` is only another way of writing `7`, so it is whole. `7.5` has a decimal part.
- **Hints:**
  - **Hint 1:** Think about what makes a number whole: nothing after the decimal point.
  - **Hint 2:** The tool lives in the `Number` toolbox, so its name starts with `Number.`
  - **Hint 3:** `return`, then the tool's name with the input in parentheses.
- **Starter code:**

  ```js
  function isWholeNumber(value) {
    // TODO: return true when value is a whole number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Divide by Zero

- **Difficulty:** Beginner
- **Concepts:** division, `Infinity`, `NaN`
- **Problem description:** In many languages, dividing by zero stops the program. JavaScript does not: it hands back a special number instead. Write `averageSpeed` so that it returns the distance divided by the hours, and check by running it what comes back when `hours` is `0`. A trip of zero hours should not crash anything.
- **Input:** `distanceKm` and `hours`, both numbers that are zero or greater.
- **Output:** `distanceKm / hours`, whatever that evaluates to.
- **Constraints:** no `if` is needed; one division is enough.
- **Example:**

  ```text
  Input:  averageSpeed(100, 4)
  Output: 25
  Input:  averageSpeed(100, 0)
  Output: Infinity
  Input:  averageSpeed(0, 0)
  Output: NaN
  ```

- **Explanation:** Dividing a positive number by zero gives `Infinity`, a number bigger than every other number. Zero divided by zero has no sensible answer, so the result is `NaN` ("Not a Number").
- **Hints:**
  - **Hint 1:** The speed is how far you went for each hour.
  - **Hint 2:** The symbol for dividing is `/`.
  - **Hint 3:** `return`, the distance, `/`, the hours. JavaScript deals with the zero cases itself.
- **Starter code:**

  ```js
  function averageSpeed(distanceKm, hours) {
    // TODO: return the distance divided by the hours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Make a NaN

- **Difficulty:** Beginner
- **Concepts:** `NaN`, `Number.isNaN`, `NaN` is not equal to itself
- **Problem description:** `NaN` is the number type's way of saying "this calculation has no sensible answer". Fill in `makeNaN` so that it returns a `NaN` produced by a calculation: zero divided by zero. Then run the example and notice the odd thing about `NaN`: it is not equal to anything, not even to itself.
- **Input:** none.
- **Output:** the value `NaN`.
- **Constraints:** no inputs; calculate it, do not type the word `NaN`.
- **Example:**

  ```text
  Input:  Number.isNaN(makeNaN())
  Output: true
  Input:  makeNaN() === makeNaN()
  Output: false
  Input:  typeof makeNaN()
  Output: 'number'
  ```

- **Explanation:** `Number.isNaN` is the reliable way to recognise `NaN`. Comparing two `NaN` values with `===` gives `false`, so you can never ask "is it NaN?" with `===`. And `NaN` is a number-type value, which is why `typeof` says `'number'`.
- **Hints:**
  - **Hint 1:** Which calculation asks "what number times zero gives zero?", where every number fits?
  - **Hint 2:** It involves dividing zero by zero.
  - **Hint 3:** `return`, then `0 / 0`.
- **Starter code:**

  ```js
  function makeNaN() {
    // TODO: return the result of zero divided by zero
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count the Characters

- **Difficulty:** Beginner
- **Concepts:** string, `text.length`
- **Problem description:** A text field allows a limited number of characters, so a program must count them. Every character counts: letters, digits, punctuation and spaces. Writing `.length` after a string value gives its character count. Fill in `characterCount` to return that number.
- **Input:** `text`, a string (it may be empty).
- **Output:** the number of characters in the string.
- **Constraints:** the input is always a string.
- **Example:**

  ```text
  Input:  characterCount('hello')
  Output: 5
  Input:  characterCount('a b')
  Output: 3
  Input:  characterCount('')
  Output: 0
  ```

- **Explanation:** `'a b'` holds three characters: `a`, a space and `b`. The empty string `''` holds none.
- **Hints:**
  - **Hint 1:** A space is a character like any other.
  - **Hint 2:** Strings can tell you their own size: write a dot after the name.
  - **Hint 3:** `return`, the input box, then `.length`.
- **Starter code:**

  ```js
  function characterCount(text) {
    // TODO: return how many characters text holds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Make a Loud Copy

- **Difficulty:** Beginner
- **Concepts:** string tool `toUpperCase()`, strings are not changed in place
- **Problem description:** Strings cannot be edited in place. A string tool gives you a **new** string and leaves the original alone. The tool `text.toUpperCase()` returns a copy of the text in capital letters. Fill in `makeLoudCopy` so that it returns the loud copy. Afterwards, the text that was passed in must still be as it was.
- **Input:** `text`, a string.
- **Output:** a new string with every letter in capitals.
- **Constraints:** the input is always a string; digits and spaces stay as they are.
- **Example:**

  ```text
  Input:  makeLoudCopy('hi there')
  Output: 'HI THERE'
  Input:  makeLoudCopy('')
  Output: ''
  Input:  makeLoudCopy('Room 7')
  Output: 'ROOM 7'
  ```

- **Explanation:** Letters become capitals; the space and the digit have no capital form, so they are copied unchanged. The empty string has no letters, so its copy is empty too.
- **Hints:**
  - **Hint 1:** You are asked for a copy, not for a change to the original.
  - **Hint 2:** Strings have a tool for capital letters. You reach it with a dot after the string.
  - **Hint 3:** `return`, the input box, `.toUpperCase()` with empty parentheses.
- **Starter code:**

  ```js
  function makeLoudCopy(text) {
    // TODO: return the text in capital letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Is It a Boolean

- **Difficulty:** Beginner
- **Concepts:** `typeof`, `===`, the string `'boolean'`
- **Problem description:** A boolean is `true` or `false`, and nothing else. The text `'false'` and the number `0` are **not** booleans, even though they look related. Fill in `isBooleanValue` so that it answers `true` only when the input really has the boolean type. Compare what `typeof` reports with the expected type name.
- **Input:** `value`, any value.
- **Output:** `true` when `value` is a boolean, otherwise `false`.
- **Constraints:** one input; use `===` and quotes around the type name.
- **Example:**

  ```text
  Input:  isBooleanValue(false)
  Output: true
  Input:  isBooleanValue('false')
  Output: false
  Input:  isBooleanValue(0)
  Output: false
  ```

- **Explanation:** Only the first input is the boolean `false`. `'false'` is a string (it has quotes) and `0` is a number.
- **Hints:**
  - **Hint 1:** First find out what type the input has.
  - **Hint 2:** `typeof value` evaluates to a string. Ask whether it is the string for booleans.
  - **Hint 3:** `return typeof value`, then `===`, then the quoted lowercase type name.
- **Starter code:**

  ```js
  function isBooleanValue(value) {
    // TODO: return true only when value has the boolean type
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: A Box With Nothing In It

- **Difficulty:** Beginner
- **Concepts:** `let` without a value, `undefined`
- **Problem description:** A variable that was created but never given a value holds the special value `undefined`: an empty form field nobody filled in. Inside `emptyBox`, create a `let` box named `box` **without** assigning anything to it, and return the box. (It must be `let`, because a `const` has to receive its value on the same line.)
- **Input:** none.
- **Output:** the value `undefined`.
- **Constraints:** do not write the word `undefined` yourself; let the empty box produce it.
- **Example:**

  ```text
  Input:  emptyBox()
  Output: undefined
  Input:  typeof emptyBox()
  Output: 'undefined'
  ```

- **Explanation:** `let box;` creates the box and leaves it empty. Reading an empty box gives `undefined`, and `typeof` reports that value's type as `'undefined'`.
- **Hints:**
  - **Hint 1:** Declaring a variable and filling it are two separate things.
  - **Hint 2:** Write `let`, the name, and a semicolon, with no `=`.
  - **Hint 3:** One line declares the box without an `=`; the next line returns the box.
- **Starter code:**

  ```js
  function emptyBox() {
    // TODO: declare a let box named box without a value, then return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Empty on Purpose

- **Difficulty:** Beginner
- **Concepts:** `null`, `undefined`, `===`
- **Problem description:** `undefined` is what JavaScript supplies when nothing was provided. `null` is what **you** write when you mean "there is nothing here, on purpose": the "N/A" on a form. They are different values. Fill in `getDeliberateNothing` so that it returns `null`.
- **Input:** none.
- **Output:** the value `null`.
- **Constraints:** write `null` in lowercase with no quotes; `'null'` would be text.
- **Example:**

  ```text
  Input:  getDeliberateNothing() === null
  Output: true
  Input:  getDeliberateNothing() === undefined
  Output: false
  ```

- **Explanation:** The function hands back exactly `null`, so comparing it with `null` gives `true`. Comparing it with `undefined` gives `false` because the two are different values.
- **Hints:**
  - **Hint 1:** There is a word in JavaScript for "empty, on purpose".
  - **Hint 2:** It is a literal, like `true` or `42`: no quotes.
  - **Hint 3:** `return`, then `null`, then a semicolon.
- **Starter code:**

  ```js
  function getDeliberateNothing() {
    // TODO: return null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Write a BigInt

- **Difficulty:** Beginner
- **Concepts:** bigint literal, `typeof`
- **Problem description:** An ordinary number loses digits beyond about nine quadrillion. For exact huge whole numbers JavaScript has the type **bigint**, written as digits followed by the letter `n`. Fill in `bigNumberLiteral` so that it returns the bigint `12345678901234567890`.
- **Input:** none.
- **Output:** the bigint `12345678901234567890n`.
- **Constraints:** the `n` is required; without it you get an ordinary number that has already lost digits.
- **Example:**

  ```text
  Input:  bigNumberLiteral()
  Output: 12345678901234567890n
  Input:  typeof bigNumberLiteral()
  Output: 'bigint'
  Input:  bigNumberLiteral() + 1n
  Output: 12345678901234567891n
  ```

- **Explanation:** The `n` makes it a bigint, so every digit is kept and adding `1n` gives exactly the next whole number. BigInts only mix with other BigInts, which is why the `1` also needs its `n`.
- **Hints:**
  - **Hint 1:** Look at the example output: what character ends the number?
  - **Hint 2:** Type the digits exactly, with no commas or spaces, and put the letter after them.
  - **Hint 3:** `return`, the twenty digits, `n`, then a semicolon.
- **Starter code:**

  ```js
  function bigNumberLiteral() {
    // TODO: return the bigint 12345678901234567890
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Is It Safe

- **Difficulty:** Beginner
- **Concepts:** `Number.isSafeInteger`, the safe range
- **Problem description:** A number is a **safe integer** when it is a whole number inside the range where every whole number can be stored exactly: from `-9007199254740991` to `9007199254740991`. Outside that range, digits quietly go wrong. Fill in `isSafeWholeNumber` so that it answers whether the input is a safe integer, using the built-in tool `Number.isSafeInteger`.
- **Input:** `value`, a number.
- **Output:** `true` for a safe integer, otherwise `false`.
- **Constraints:** the input is always a number.
- **Example:**

  ```text
  Input:  isSafeWholeNumber(9007199254740991)
  Output: true
  Input:  isSafeWholeNumber(9007199254740992)
  Output: false
  Input:  isSafeWholeNumber(2.5)
  Output: false
  ```

- **Explanation:** `9007199254740991` is exactly `Number.MAX_SAFE_INTEGER`, the last safe value. One more is past the limit. `2.5` is not a whole number, so it is not an integer of any kind.
- **Hints:**
  - **Hint 1:** Two things must be true: the number is whole, and it is inside the limit.
  - **Hint 2:** One tool in the `Number` toolbox checks both.
  - **Hint 3:** Return the answer that tool gives for the input.
- **Starter code:**

  ```js
  function isSafeWholeNumber(value) {
    // TODO: return true when value is a safe integer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Add Two Prices

- **Difficulty:** Beginner
- **Concepts:** floating point, `Math.round`
- **Problem description:** Decimal prices are stored approximately, so adding them can leave a tiny error: `1.1 + 2.2` is `3.3000000000000003`. A shop wants clean totals. Write `addPrices` so that it adds the two prices and rounds the sum to two decimal places. Recipe: multiply by 100, round to a whole number with `Math.round`, divide by 100.
- **Input:** `first` and `second`, prices in dollars with at most two decimals.
- **Output:** the total, rounded to two decimals.
- **Constraints:** both prices are zero or greater.
- **Example:**

  ```text
  Input:  addPrices(1.1, 2.2)
  Output: 3.3
  Input:  addPrices(0.1, 0.2)
  Output: 0.3
  Input:  addPrices(5, 0)
  Output: 5
  ```

- **Explanation:** `1.1 + 2.2` is `3.3000000000000003`. Multiplying by 100 gives `330`, `Math.round` makes sure it is a whole number of cents, and dividing the whole number `330` by 100 gives the number `3.3` that a human expects.
- **Hints:**
  - **Hint 1:** The error is far smaller than one cent, so rounding to cents removes it.
  - **Hint 2:** `Math.round(x)` rounds to the nearest whole number, so scale to cents first.
  - **Hint 3:** Add the prices, multiply the sum by 100, round, then divide by 100.
- **Starter code:**

  ```js
  function addPrices(first, second) {
    // TODO: return the sum rounded to two decimal places
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Do the Decimals Add Up

- **Difficulty:** Beginner
- **Concepts:** floating point, `===` on calculated decimals, predicting before running
- **Problem description:** Before you write any code, **predict** each example below: will adding the two decimals give exactly the expected total? Then fill in `doDecimalsAddUp` so that it adds `first` and `second` and compares the sum with `expectedTotal` using `===`, with no rounding. Run your examples and compare them with your predictions. This function is a demonstration of why such a check is unreliable.
- **Input:** `first`, `second` and `expectedTotal`, all numbers.
- **Output:** `true` if `first + second === expectedTotal`, otherwise `false`.
- **Constraints:** do not round; the point is to see the raw result.
- **Example:**

  ```text
  Input:  doDecimalsAddUp(0.5, 0.25, 0.75)
  Output: true
  Input:  doDecimalsAddUp(0.1, 0.2, 0.3)
  Output: false
  Input:  doDecimalsAddUp(1.1, 2.2, 3.3)
  Output: false
  ```

- **Explanation:** Halves and quarters are stored exactly, so `0.5 + 0.25` is exactly `0.75`. The tenths `0.1`, `0.2` and `1.1`, `2.2` are stored approximately, so their sums come out a hair off the numbers a human expects. (Some sums, such as `0.2 + 0.3`, happen to land exactly; that is luck, not a rule.)
- **Hints:**
  - **Hint 1:** Work out `first + second` first, then ask about it.
  - **Hint 2:** The question uses `===`.
  - **Hint 3:** Return the sum compared with the expected total using `===`. Addition is worked out before the comparison, so no parentheses are needed.
- **Starter code:**

  ```js
  function doDecimalsAddUp(first, second, expectedTotal) {
    // TODO: return whether first + second is exactly expectedTotal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Beyond the Biggest Number

- **Difficulty:** Beginner
- **Concepts:** `Number.MAX_VALUE`, overflow, `Infinity`
- **Problem description:** The number type has a largest finite value, stored in `Number.MAX_VALUE` (about `1.8` followed by 308 zeros). If a calculation goes past it, JavaScript does not stop with an error: the result **overflows** to `Infinity`. Fill in `doubleTheBiggest` so that it returns `Number.MAX_VALUE` multiplied by 2.
- **Input:** none.
- **Output:** the result of `Number.MAX_VALUE * 2`.
- **Constraints:** calculate it; do not type the word `Infinity`.
- **Example:**

  ```text
  Input:  doubleTheBiggest()
  Output: Infinity
  Input:  Number.isFinite(doubleTheBiggest())
  Output: false
  ```

- **Explanation:** Twice the largest finite number does not fit, so the result becomes `Infinity`, and `Number.isFinite` reports that it is no longer an ordinary number.
- **Hints:**
  - **Hint 1:** `Number.MAX_VALUE` is a value, so it needs no parentheses.
  - **Hint 2:** Multiply it by 2.
  - **Hint 3:** `return`, the constant, `*`, and the number 2.
- **Starter code:**

  ```js
  function doubleTheBiggest() {
    // TODO: return Number.MAX_VALUE multiplied by 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Write It with an Exponent

- **Difficulty:** Beginner
- **Concepts:** number literal with `e` notation
- **Problem description:** Very large and very small numbers are easier to read with an exponent: `1e3` means 1 times 10 to the power 3, which is `1000`, and `2.5e-3` means `0.0025`. The Moon is about 384,400 kilometres from the Earth. Fill in `earthMoonDistanceKm` so that it returns that distance **written as `3.844e5`**.
- **Input:** none.
- **Output:** the number `384400`.
- **Constraints:** use the exponent form in your code. It is still an ordinary number.
- **Example:**

  ```text
  Input:  earthMoonDistanceKm()
  Output: 384400
  Input:  earthMoonDistanceKm() === 384400
  Output: true
  ```

- **Explanation:** `3.844e5` means 3.844 times 100000, which is 384400. The `e5` moves the decimal point five places to the right.
- **Hints:**
  - **Hint 1:** The `e` stands for "times ten to the power of".
  - **Hint 2:** Start from `3.844` and write `e` and the power directly after it, with no spaces.
  - **Hint 3:** `return`, then `3.844e5`, then a semicolon.
- **Starter code:**

  ```js
  function earthMoonDistanceKm() {
    // TODO: return 384400, written as 3.844e5
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: NaN Is a Number

- **Difficulty:** Beginner
- **Concepts:** `typeof`, the `NaN` and `Infinity` quirks, predicting before running
- **Problem description:** Predict first: what does `typeof NaN` evaluate to? "Not a Number" sounds like it should not be a number, yet `NaN` is a **value of the number type**, and so are `Infinity` and `-Infinity`. Fill in `hasNumberType` so that it answers `true` when the input's type is number and `false` otherwise. Then run the examples and check your prediction.
- **Input:** `value`, any value.
- **Output:** `true` when `typeof value` is `'number'`, otherwise `false`.
- **Constraints:** one input; do not use `Number.isNaN` or `Number.isFinite` here.
- **Example:**

  ```text
  Input:  hasNumberType(7)
  Output: true
  Input:  hasNumberType('7')
  Output: false
  Input:  hasNumberType(NaN)
  Output: true
  Input:  hasNumberType(Infinity)
  Output: true
  ```

- **Explanation:** `typeof` reports only the **type**, not whether the number is usable. `NaN` and `Infinity` are stored as numbers, so they pass this check. The text `'7'` is a string.
- **Hints:**
  - **Hint 1:** The question is only about the type.
  - **Hint 2:** `typeof value` gives a lowercase string to compare.
  - **Hint 3:** Return the `typeof` of the input compared with the quoted lowercase name of the number type.
- **Starter code:**

  ```js
  function hasNumberType(value) {
    // TODO: return true when the type of value is number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Dollars to Cents

- **Difficulty:** Beginner
- **Concepts:** floating point, `Math.round`, working in whole cents
- **Problem description:** Programs that handle money safely count **whole cents**, because whole numbers are stored exactly. Write `dollarsToCents` so that it converts a price in dollars to a whole number of cents. Multiply by 100, then use `Math.round`: the multiplication can land a hair below the whole number you mean (`4.35 * 100` is `434.99999999999994`), and rounding fixes that.
- **Input:** `dollars`, a price with at most two decimals.
- **Output:** the price in cents, as a whole number.
- **Constraints:** `0 <= dollars <= 1000000`.
- **Example:**

  ```text
  Input:  dollarsToCents(19.99)
  Output: 1999
  Input:  dollarsToCents(4.35)
  Output: 435
  Input:  dollarsToCents(0)
  Output: 0
  ```

- **Explanation:** `4.35 * 100` evaluates to `434.99999999999994`. Cutting off the decimals would give `434`, one cent short. `Math.round` moves it to the nearest whole number, `435`.
- **Hints:**
  - **Hint 1:** There are 100 cents in a dollar.
  - **Hint 2:** The product may be slightly off a whole number.
  - **Hint 3:** `return Math.round(` the dollars times 100 `);`
- **Starter code:**

  ```js
  function dollarsToCents(dollars) {
    // TODO: return the price in whole cents
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Was Anything Passed In

- **Difficulty:** Beginner
- **Concepts:** missing input is `undefined`, `===`
- **Problem description:** When a function is called with fewer inputs than it has parameters, each missing parameter box holds `undefined`: nobody filled it in. So `wasLeftOut()` called with nothing has `value` equal to `undefined`. Fill in `wasLeftOut` so that it answers `true` when the input was not provided, and `false` when anything (even `null` or `0`) was provided.
- **Input:** `value`, which may be missing.
- **Output:** `true` if `value` is `undefined`, otherwise `false`.
- **Constraints:** use `===` with `undefined`.
- **Example:**

  ```text
  Input:  wasLeftOut()
  Output: true
  Input:  wasLeftOut(5)
  Output: false
  Input:  wasLeftOut(null)
  Output: false
  ```

- **Explanation:** In the first call no input is given, so `value` is `undefined`. `null` is a value that somebody chose to pass in, so it is not `undefined`.
- **Hints:**
  - **Hint 1:** The first example has empty parentheses: nothing is passed.
  - **Hint 2:** Compare the input with the special value `undefined`, using `===`.
  - **Hint 3:** Return whether the input box is strictly equal to the special value `undefined`.
- **Starter code:**

  ```js
  function wasLeftOut(value) {
    // TODO: return true when no input was provided
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: null Is Not undefined

- **Difficulty:** Beginner
- **Concepts:** `null`, `===`, telling the two empty values apart
- **Problem description:** `undefined` and `null` both mean "no value", but they are different values with different stories: the language supplies `undefined`, while a programmer writes `null` on purpose. Fill in `isDeliberatelyEmpty` so that it answers `true` only when the input is exactly `null`.
- **Input:** `value`, any value.
- **Output:** `true` for `null`, otherwise `false`.
- **Constraints:** use `===`; do not use `typeof`, which reports `'object'` for `null`.
- **Example:**

  ```text
  Input:  isDeliberatelyEmpty(null)
  Output: true
  Input:  isDeliberatelyEmpty(undefined)
  Output: false
  Input:  isDeliberatelyEmpty(0)
  Output: false
  Input:  isDeliberatelyEmpty('')
  Output: false
  ```

- **Explanation:** Only `null` is strictly equal to `null`. `undefined`, the number `0` and the empty string are all different values, even though they might feel "empty".
- **Hints:**
  - **Hint 1:** You are asking one precise question: "is it exactly null?"
  - **Hint 2:** Strict equality tells different values apart.
  - **Hint 3:** Return whether the input box is strictly equal to `null`.
- **Starter code:**

  ```js
  function isDeliberatelyEmpty(value) {
    // TODO: return true only when value is null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Type Name

- **Difficulty:** Beginner
- **Concepts:** exact `typeof` names, fixing a described bug
- **Problem description:** A teammate wrote `isText` to answer whether a value is text. It always returns `false`, even for `'hello'`. The bug is in the word inside the quotes: `typeof` only ever reports a fixed set of lowercase names (`'number'`, `'string'`, `'boolean'`, `'undefined'`, `'bigint'`, `'symbol'`, `'object'`, `'function'`), and `'text'` is not one of them. Fix the function.
- **Input:** `value`, any value.
- **Output:** `true` for a string (including the empty string), otherwise `false`.
- **Constraints:** change only what is wrong.
- **Example:**

  ```text
  Input:  isText('hello')
  Output: true
  Input:  isText(42)
  Output: false
  Input:  isText('')
  Output: true
  ```

- **Explanation:** Text is called a **string** in JavaScript, and `typeof 'hello'` evaluates to `'string'`. Comparing it with `'text'` can never match.
- **Hints:**
  - **Hint 1:** Run `console.log(typeof 'hello')` and read what comes out.
  - **Hint 2:** The comparison only works if the quoted word is exactly what `typeof` reports.
  - **Hint 3:** Replace `'text'` with the lowercase name for the type of text values.
- **Starter code:**

  ```js
  function isText(value) {
    // TODO: fix the bug on the next line
    return typeof value === 'text';
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Cents Left Over

- **Difficulty:** Basic
- **Concepts:** `Math.trunc`, whole-number arithmetic, a remainder without `%`
- **Problem description:** A till holds a total in whole cents, and the cashier wants to show it as dollars and cents. The dollars part is how many full hundreds fit; the cents part is **what is left over**. Write `centsLeftOver` so that it returns the cents that remain after taking out every full dollar. You have no remainder operator yet, but you can find the full dollars with `Math.trunc` (it drops the decimal part) and subtract their value from the total.
- **Input:** `totalCents`, a whole number of cents.
- **Output:** the cents left after removing full dollars, a whole number from 0 to 99.
- **Constraints:** `0 <= totalCents <= 1000000`.
- **Example:**

  ```text
  Input:  centsLeftOver(1999)
  Output: 99
  Input:  centsLeftOver(500)
  Output: 0
  Input:  centsLeftOver(7)
  Output: 7
  ```

- **Explanation:** 1999 cents holds 19 full dollars (1900 cents), and `1999 - 1900 = 99`. 500 cents is exactly 5 dollars, so nothing is left. 7 cents holds no full dollar.
- **Hints:**
  - **Hint 1:** First find how many full dollars the total contains.
  - **Hint 2:** `totalCents / 100` gives a decimal; `Math.trunc` keeps only the whole part.
  - **Hint 3:** Take the full dollars, multiply back by 100, and subtract that from `totalCents`.
- **Starter code:**

  ```js
  function centsLeftOver(totalCents) {
    // TODO: return the cents left after taking out the full dollars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Nearly Equal

- **Difficulty:** Basic
- **Concepts:** comparing calculated decimals, scaling and rounding
- **Problem description:** Two decimals that a human thinks are equal may differ in the last stored digit, so `===` is the wrong tool. Write `nearlyEqual` so that two numbers count as equal when they **agree to six decimal places**. Scale each number by 1,000,000, round it to a whole number with `Math.round`, and compare the two whole numbers with `===`. (A tolerance check with `<` will come with the operators lesson.)
- **Input:** `first` and `second`, ordinary numbers.
- **Output:** `true` when the rounded scaled values match, otherwise `false`.
- **Constraints:** the numbers are between -1000 and 1000.
- **Example:**

  ```text
  Input:  nearlyEqual(0.1 + 0.2, 0.3)
  Output: true
  Input:  nearlyEqual(0.1, 0.2)
  Output: false
  Input:  nearlyEqual(2.0000004, 2)
  Output: true
  Input:  nearlyEqual(2.000001, 2)
  Output: false
  ```

- **Explanation:** `0.1 + 0.2` and `0.3` scaled by a million and rounded are both `300000`. `2.0000004` becomes `2000000` after rounding, the same as `2`, but `2.000001` becomes `2000001`.
- **Hints:**
  - **Hint 1:** Whole numbers are safe to compare with `===`.
  - **Hint 2:** Turn each number into a whole number first: multiply by `1000000` and round.
  - **Hint 3:** Scale and round each number, then compare the two results with `===`.
- **Starter code:**

  ```js
  function nearlyEqual(first, second) {
    // TODO: return true when first and second agree to six decimal places
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Room Before the Limit

- **Difficulty:** Basic
- **Concepts:** `Number.MAX_SAFE_INTEGER`, subtraction
- **Problem description:** A counter must stay exact, so it must never pass `Number.MAX_SAFE_INTEGER` (`9007199254740991`). Write `roomBeforeLimit` so that it returns how many more units the counter can still gain before it reaches that limit. Subtraction does the work, and every number involved is safe, so the answer is exact.
- **Input:** `current`, the counter's current value, a safe integer.
- **Output:** how much can still be added before reaching the limit.
- **Constraints:** `0 <= current <= Number.MAX_SAFE_INTEGER`.
- **Example:**

  ```text
  Input:  roomBeforeLimit(9007199254740000)
  Output: 991
  Input:  roomBeforeLimit(0)
  Output: 9007199254740991
  Input:  roomBeforeLimit(9007199254740991)
  Output: 0
  ```

- **Explanation:** `9007199254740991 - 9007199254740000 = 991`. A counter already at the limit has no room left.
- **Hints:**
  - **Hint 1:** Use the built-in constant rather than typing the long number yourself.
  - **Hint 2:** "How much more until the limit" means limit minus current.
  - **Hint 3:** Return the constant minus the input box.
- **Starter code:**

  ```js
  function roomBeforeLimit(current) {
    // TODO: return how much current can still grow before the safe limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Multiply Without Losing Digits

- **Difficulty:** Basic
- **Concepts:** BigInt arithmetic, the safe range
- **Problem description:** Multiplying two nine-digit numbers can give an eighteen-digit result, which is past the safe limit for ordinary numbers: the last digits would silently be wrong. BigInt keeps every digit. Write `exactProduct` so that it returns the exact product of two bigints.
- **Input:** `first` and `second`, both bigints.
- **Output:** their exact product, a bigint.
- **Constraints:** both inputs are bigints (with an `n`), never plain numbers.
- **Example:**

  ```text
  Input:  exactProduct(123456789n, 987654321n)
  Output: 121932631112635269n
  Input:  exactProduct(10n, 0n)
  Output: 0n
  Input:  exactProduct(99999999999n, 99999999999n)
  Output: 9999999999800000000001n
  ```

- **Explanation:** As ordinary numbers, `123456789 * 987654321` would show `121932631112635260` (the last digit is wrong). With bigints every digit is kept.
- **Hints:**
  - **Hint 1:** Look at the `n` on the examples: the inputs are bigints already.
  - **Hint 2:** `*` works between two bigints, and the answer is a bigint.
  - **Hint 3:** Return the first input multiplied by the second.
- **Starter code:**

  ```js
  function exactProduct(first, second) {
    // TODO: return the exact product of the two bigints
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Fix the Mixed Types

- **Difficulty:** Basic
- **Concepts:** BigInt and number do not mix, fixing a described bug
- **Problem description:** A social site stores a post's like count as a bigint. A teammate wrote `addOneLike` to add a like, but calling it stops the program with `TypeError: Cannot mix BigInt and other types, use explicit conversions`. The `1` in the code is an ordinary number, and a bigint refuses to combine with it. Fix the function.
- **Input:** `likes`, a bigint.
- **Output:** the like count plus one, a bigint.
- **Constraints:** keep the result a bigint; do not use any conversion tool.
- **Example:**

  ```text
  Input:  addOneLike(41n)
  Output: 42n
  Input:  addOneLike(0n)
  Output: 1n
  ```

- **Explanation:** `41n + 1` is an error, but `41n + 1n` is `42n`. Both sides of `+` must be bigints.
- **Hints:**
  - **Hint 1:** Read the error message: it names the problem.
  - **Hint 2:** The `1` has the wrong type for a bigint calculation.
  - **Hint 3:** Write the literal `1` as a bigint: put the letter that marks a bigint after it.
- **Starter code:**

  ```js
  function addOneLike(likes) {
    // TODO: fix the bug on the next line
    return likes + 1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Fix the NaN Check

- **Difficulty:** Basic
- **Concepts:** `NaN` is not equal to itself, `Number.isNaN`, fixing a described bug
- **Problem description:** A teammate wrote `isBrokenResult` to report whether a calculation produced `NaN`. It compares the value with `NaN` using `===`, and it never answers `true`, not even for `0 / 0`. `NaN` is not equal to anything, **including itself**, so `value === NaN` is always `false`. Fix the function with the tool made for this question.
- **Input:** `value`, any value.
- **Output:** `true` only when `value` is `NaN`.
- **Constraints:** do not use `===` with `NaN` in your fix.
- **Example:**

  ```text
  Input:  isBrokenResult(0 / 0)
  Output: true
  Input:  isBrokenResult(5)
  Output: false
  Input:  isBrokenResult(Infinity)
  Output: false
  ```

- **Explanation:** `0 / 0` is `NaN`, so the fixed function says `true`. `5` is an ordinary number, and `Infinity` is a number too (just not `NaN`).
- **Hints:**
  - **Hint 1:** Try `console.log(NaN === NaN)` and see why the original check cannot work.
  - **Hint 2:** The `Number` toolbox has a tool whose name starts with `is`.
  - **Hint 3:** `return Number.isNaN(` with the input inside the parentheses.
- **Starter code:**

  ```js
  function isBrokenResult(value) {
    // TODO: fix the bug on the next line
    return value === NaN;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Case Matters

- **Difficulty:** Basic
- **Concepts:** strings compare by content, `toLowerCase()`
- **Problem description:** Strings are compared character by character, and capital and small letters are different characters, so `'Cat' === 'cat'` is `false`. A search box, however, should treat `Cat` and `cAT` as the same word. Write `sameWordIgnoringCase` so that it returns `true` when the two texts are equal once both are converted to small letters with `toLowerCase()`. Spaces and punctuation still count.
- **Input:** `first` and `second`, strings.
- **Output:** `true` when they match ignoring case, otherwise `false`.
- **Constraints:** both inputs are strings; they may be empty.
- **Example:**

  ```text
  Input:  sameWordIgnoringCase('Cat', 'cAT')
  Output: true
  Input:  sameWordIgnoringCase('Cat', 'Cap')
  Output: false
  Input:  sameWordIgnoringCase('a b', 'ab')
  Output: false
  ```

- **Explanation:** `'Cat'` and `'cAT'` both become `'cat'`. `'cat'` and `'cap'` differ in the last letter. The space in `'a b'` is a character, so it is not the same as `'ab'`.
- **Hints:**
  - **Hint 1:** Make the two texts comparable first, then compare.
  - **Hint 2:** `text.toLowerCase()` returns a small-letter copy of `text`.
  - **Hint 3:** Convert both texts to small letters, then compare the two copies with `===`.
- **Starter code:**

  ```js
  function sameWordIgnoringCase(first, second) {
    // TODO: return true when first and second match, ignoring capital letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Fix the Ignored Copy

- **Difficulty:** Basic
- **Concepts:** primitives cannot be changed in place, storing a returned value
- **Problem description:** A teammate wrote `makeQuiet` to turn text into small letters, but it returns the text unchanged. The line `text.toLowerCase();` does build a small-letter copy, but nothing keeps it: strings cannot be edited in place, so the original `text` is untouched and the copy is thrown away. Fix the function so that the copy is what comes back.
- **Input:** `text`, a string.
- **Output:** the text in small letters.
- **Constraints:** one input; the fix needs no new tools.
- **Example:**

  ```text
  Input:  makeQuiet('HELLO')
  Output: 'hello'
  Input:  makeQuiet('Room 7')
  Output: 'room 7'
  ```

- **Explanation:** After `text.toLowerCase();` the box `text` still holds `'HELLO'`. The new string `'hello'` must be stored or returned, or it disappears.
- **Hints:**
  - **Hint 1:** Which value does the current `return` hand back: the original or the copy?
  - **Hint 2:** An expression's result must be stored or returned to be kept.
  - **Hint 3:** Hand back the new string, not the original box.
- **Starter code:**

  ```js
  function makeQuiet(text) {
    // TODO: fix the bug: the copy is created and then thrown away
    text.toLowerCase();
    return text;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Two Symbols, Same Label

- **Difficulty:** Basic
- **Concepts:** `symbol`, uniqueness, `===`
- **Problem description:** A **symbol** is a value that is guaranteed to be unique. You make one with `Symbol('label')`, where the label is only a description that helps people read output. Two symbols created with the same label are still **different** values, like two tickets with the same printed word but different serial numbers. Write `twoSymbolsMatch` so that it creates two symbols from the same `label` and returns whether they are strictly equal.
- **Input:** `label`, a string.
- **Output:** the boolean answer to "are the two symbols equal?".
- **Constraints:** create the symbols inside the function, using `Symbol(label)` twice.
- **Example:**

  ```text
  Input:  twoSymbolsMatch('id')
  Output: false
  Input:  twoSymbolsMatch('')
  Output: false
  ```

- **Explanation:** Each call of `Symbol(...)` produces a brand-new value, so the two symbols are never equal, whatever their labels say.
- **Hints:**
  - **Hint 1:** Make two symbols, one after the other.
  - **Hint 2:** Store them in two `const` boxes so you can compare them.
  - **Hint 3:** Two `const` boxes, each filled by calling `Symbol(label)`, then return whether they are strictly equal.
- **Starter code:**

  ```js
  function twoSymbolsMatch(label) {
    // TODO: make two symbols from the same label and return whether they are equal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Range with Infinity Starts

- **Difficulty:** Basic
- **Concepts:** `Infinity`, `-Infinity`, `Math.min`, `Math.max`, `let`
- **Problem description:** To find the smallest of several numbers you need a starting answer that **any** real number will beat. `Infinity` is that number: nothing is bigger. To find the largest, start at `-Infinity`. `Math.min(a, b)` returns the smaller of two numbers and `Math.max(a, b)` the larger. Write `spreadOfThree` so that it keeps a `smallest` box starting at `Infinity` and a `largest` box starting at `-Infinity`, updates both with each of the three inputs, and returns `largest - smallest`.
- **Input:** `first`, `second` and `third`, ordinary numbers.
- **Output:** the largest minus the smallest.
- **Constraints:** use the two starting values; the inputs are finite numbers.
- **Example:**

  ```text
  Input:  spreadOfThree(4, 9, 2)
  Output: 7
  Input:  spreadOfThree(5, 5, 5)
  Output: 0
  Input:  spreadOfThree(-3, 0, -8)
  Output: 8
  ```

- **Explanation:** For `(4, 9, 2)` the largest is 9 and the smallest is 2, so the range is `9 - 2 = 7`. When all three are equal, nothing is bigger or smaller, so the range is 0.
- **Hints:**
  - **Hint 1:** Every boxed answer needs a start that is beaten by the first real number.
  - **Hint 2:** Update with `smallest = Math.min(smallest, first);`, then the same for `second` and `third`. Do the mirror image with `Math.max`.
  - **Hint 3:** Two `let` boxes, six update lines, then `return largest - smallest;`.
- **Starter code:**

  ```js
  function spreadOfThree(first, second, third) {
    // TODO: start smallest at Infinity and largest at -Infinity, update both, return largest - smallest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Split the Bill in Cents

- **Difficulty:** Intermediate
- **Concepts:** whole cents, `Math.round`, `Math.trunc`
- **Problem description:** Friends share a restaurant bill equally. To avoid decimal errors, work in whole cents: convert the bill to cents (rounding away the storage error), divide by the number of people, and keep only the **whole cents** each person pays (`Math.trunc` drops the fraction). Any leftover cent is ignored here. Write `centsPerPerson` to return each person's whole-cent share.
- **Input:** `totalDollars`, the bill with at most two decimals, and `people`, a whole number of people.
- **Output:** each person's share in whole cents.
- **Constraints:** `0 <= totalDollars <= 100000`, `1 <= people <= 1000`.
- **Example:**

  ```text
  Input:  centsPerPerson(10, 3)
  Output: 333
  Input:  centsPerPerson(20, 4)
  Output: 500
  Input:  centsPerPerson(0.07, 2)
  Output: 3
  ```

- **Explanation:** 10 dollars is 1000 cents; `1000 / 3` is `333.33...`; keeping the whole part gives 333. 7 cents shared by 2 is 3.5, which becomes 3.
- **Hints:**
  - **Hint 1:** Get to whole cents first, then divide.
  - **Hint 2:** `Math.round` fixes the storage error in the conversion, and `Math.trunc` cuts the division's fraction.
  - **Hint 3:** Three steps: whole cents from the dollars, divide by the people, drop the fraction.
- **Starter code:**

  ```js
  function centsPerPerson(totalDollars, people) {
    // TODO: return each person's whole-cent share of the bill
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Round to Chosen Places

- **Difficulty:** Intermediate
- **Concepts:** scale, round and unscale, `Math.pow`
- **Problem description:** `Math.round` only rounds to a whole number. To round to a chosen number of decimal places, scale up, round, and scale back down. For two places, multiply by 100; for three, by 1000. The scale is 10 raised to the number of places, and `Math.pow(10, places)` calculates it: `Math.pow(10, 2)` is `100` and `Math.pow(10, 0)` is `1`. Write `roundToPlaces` so that it rounds `value` to `places` decimal places.
- **Input:** `value`, a number, and `places`, a whole number of decimal places.
- **Output:** the rounded number.
- **Constraints:** `0 <= places <= 8`; `-1000000 <= value <= 1000000`.
- **Example:**

  ```text
  Input:  roundToPlaces(3.14159, 2)
  Output: 3.14
  Input:  roundToPlaces(2.5, 0)
  Output: 3
  Input:  roundToPlaces(1234.5678, 1)
  Output: 1234.6
  ```

- **Explanation:** For `(3.14159, 2)` the scale is 100: `3.14159 * 100` is about `314.159`, which rounds to `314`, and `314 / 100` is `3.14`. With `places` equal to 0 the scale is 1, so the number is simply rounded to a whole number.
- **Hints:**
  - **Hint 1:** The same scale is used twice, so keep it in a box.
  - **Hint 2:** `const scale = Math.pow(10, places);`
  - **Hint 3:** Multiply by the scale, round, then divide by the scale.
- **Starter code:**

  ```js
  function roundToPlaces(value, places) {
    // TODO: return value rounded to the given number of decimal places
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Adding Ten Times or Multiplying

- **Difficulty:** Intermediate
- **Concepts:** floating-point error accumulates, comparing two ways of calculating
- **Problem description:** Predict first: is adding `0.1` to itself ten times the same as `0.1 * 10`? Mathematically yes. On a computer, every addition rounds its result to the nearest storable number, so the small errors **pile up**, while a single multiplication rounds only once. Write `addingMatchesMultiplying` so that it adds `amount` to itself ten times (ten terms joined by `+`), and returns whether that equals `amount * 10` using `===`. (A loop could do this later; for now write the ten terms.)
- **Input:** `amount`, a number.
- **Output:** `true` when the ten-fold sum equals `amount * 10` exactly, otherwise `false`.
- **Constraints:** no rounding; the exact comparison is the point.
- **Example:**

  ```text
  Input:  addingMatchesMultiplying(0.5)
  Output: true
  Input:  addingMatchesMultiplying(3)
  Output: true
  Input:  addingMatchesMultiplying(0.1)
  Output: false
  ```

- **Explanation:** `0.5` and `3` are stored exactly, so every partial sum is exact. `0.1` is stored approximately, and adding it ten times gives `0.9999999999999999`, while `0.1 * 10` gives exactly `1`.
- **Hints:**
  - **Hint 1:** Make two numbers first: the repeated sum and the product.
  - **Hint 2:** The repeated sum is `amount + amount + ...` with ten copies of `amount`.
  - **Hint 3:** Return whether the two boxes are strictly equal.
- **Starter code:**

  ```js
  function addingMatchesMultiplying(amount) {
    // TODO: compare adding amount ten times with amount * 10
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: One Check for Three Inputs

- **Difficulty:** Intermediate
- **Concepts:** `NaN` spreads through arithmetic, `Number.isNaN`
- **Problem description:** A sensor sends three readings, and any of them might be `NaN` (a failed measurement). You could test each reading separately, but `NaN` **spreads**: any calculation that touches it produces `NaN`. So adding the three readings and testing the **sum once** with `Number.isNaN` is enough. Write `hasBrokenInput` to return `true` when at least one of the three readings is `NaN`.
- **Input:** `first`, `second` and `third`: each is an ordinary finite number or `NaN`.
- **Output:** `true` if any input is `NaN`, otherwise `false`.
- **Constraints:** the inputs are never `Infinity` or `-Infinity`.
- **Example:**

  ```text
  Input:  hasBrokenInput(1, 2, 3)
  Output: false
  Input:  hasBrokenInput(1, NaN, 3)
  Output: true
  Input:  hasBrokenInput(NaN, NaN, NaN)
  Output: true
  ```

- **Explanation:** In `1 + NaN + 3`, the first `+` gives `NaN`, and `NaN + 3` is `NaN` again, so the final sum is `NaN`. With ordinary numbers the sum is an ordinary number.
- **Hints:**
  - **Hint 1:** What happens to the sum if one reading is `NaN`?
  - **Hint 2:** You only need to look at the final sum.
  - **Hint 3:** `return Number.isNaN(` the sum of the three inputs `);`
- **Starter code:**

  ```js
  function hasBrokenInput(first, second, third) {
    // TODO: return true when any of the three inputs is NaN, using one check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Five Type Names in One Line

- **Difficulty:** Intermediate
- **Concepts:** `typeof` quirks, joining strings with `+`, precedence
- **Problem description:** Predict first, then build. Write `fiveTypeNames` so that it returns one string holding the `typeof` names of these five values, in this order, separated by commas **without spaces**: `NaN`, `null`, `10n`, `Symbol('a')` and `undefined`. Join the pieces with `+`. Remember that `typeof` is worked out **before** `+`, so `typeof NaN + ','` is the type name followed by a comma.
- **Input:** none.
- **Output:** a single string of five names separated by commas.
- **Constraints:** no spaces; compute each name with `typeof` rather than typing it.
- **Example:**

  ```text
  Input:  fiveTypeNames()
  Output: 'number,object,bigint,symbol,undefined'
  ```

- **Explanation:** `NaN` is a number-type value, `null` reports the quirk `'object'`, `10n` is a bigint, the symbol reports `'symbol'`, and `undefined` reports `'undefined'`.
- **Hints:**
  - **Hint 1:** Say each type name aloud before you write any code.
  - **Hint 2:** The pattern is `typeof value + ',' + typeof value + ...`; no separator after the last name.
  - **Hint 3:** Five `typeof` expressions, four `','` pieces between them, all joined with `+`.
- **Starter code:**

  ```js
  function fiveTypeNames() {
    // TODO: return the typeof names of NaN, null, 10n, Symbol('a') and undefined, joined by commas
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: What Type Does Plus Give

- **Difficulty:** Intermediate
- **Concepts:** `typeof` of a whole calculation, `+` on numbers, strings and bigints
- **Problem description:** The `+` operator does different jobs depending on the types it meets: it **adds** two numbers, **adds** two bigints, and **joins** two strings. So the type of `first + second` depends on the types of the inputs. Write `typeOfJoined` so that it returns the `typeof` name of the **whole** sum. Careful: `typeof first + second` applies `typeof` to `first` only (it is worked out before `+`), so use parentheses. (Mixing types in one `+` is the topic of the next lesson, so both inputs have the same type here.)
- **Input:** `first` and `second`: two numbers, two strings, or two bigints.
- **Output:** the type name of `first + second`, as a string.
- **Constraints:** the two inputs always have the same type.
- **Example:**

  ```text
  Input:  typeOfJoined(1, 2)
  Output: 'number'
  Input:  typeOfJoined('1', '2')
  Output: 'string'
  Input:  typeOfJoined(1n, 2n)
  Output: 'bigint'
  ```

- **Explanation:** `1 + 2` is the number `3`. `'1' + '2'` joins the text into the string `'12'`. `1n + 2n` is the bigint `3n`.
- **Hints:**
  - **Hint 1:** First decide what `first + second` evaluates to for each example.
  - **Hint 2:** You want the type of that result, so the sum must be worked out before `typeof` looks at it.
  - **Hint 3:** Put the sum in parentheses (or in a box) and apply `typeof` to that.
- **Starter code:**

  ```js
  function typeOfJoined(first, second) {
    // TODO: return the type name of first + second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: The Self-Comparison Trick

- **Difficulty:** Intermediate
- **Concepts:** `NaN !== NaN`, `!==`, a less obvious test
- **Problem description:** Every value is equal to itself, with **one exception**: `NaN`. That fact gives a way to spot `NaN` without any tool: ask whether a value is **different from itself**. Write `differsFromItself` so that it returns `true` when `value !== value`. Then test your function against `Number.isNaN` on several inputs to convince yourself that the two always agree.
- **Input:** `value`, any primitive value.
- **Output:** `true` when the value is not strictly equal to itself, otherwise `false`.
- **Constraints:** use `!==`; the answer is `true` for `NaN` only.
- **Example:**

  ```text
  Input:  differsFromItself(NaN)
  Output: true
  Input:  differsFromItself(5)
  Output: false
  Input:  differsFromItself('NaN')
  Output: false
  Input:  differsFromItself(undefined)
  Output: false
  ```

- **Explanation:** `NaN === NaN` is `false`, so `NaN !== NaN` is `true`. The text `'NaN'` and every other value equal themselves, so the answer is `false`.
- **Hints:**
  - **Hint 1:** The function compares the input with itself.
  - **Hint 2:** The "different from" operator is `!==`.
  - **Hint 3:** Return the input compared with itself using `!==`.
- **Starter code:**

  ```js
  function differsFromItself(value) {
    // TODO: return true when value is not strictly equal to itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Largest Safe Amount

- **Difficulty:** Intermediate
- **Concepts:** `Number.MAX_SAFE_INTEGER`, `Math.trunc`, `Number.isSafeInteger`
- **Problem description:** A bank stores amounts as whole **subunits** (cents, for example), so the stored number is `units * subunitsPerUnit`. That stored number must stay a safe integer. Write `largestSafeAmount` so that it returns the **largest whole number of units** whose stored subunit count is still a safe integer. Divide the safe limit by the subunits per unit, and keep the whole part with `Math.trunc`.
- **Input:** `subunitsPerUnit`, a whole number (100 for cents).
- **Output:** the largest whole number of units that is still safe when stored in subunits.
- **Constraints:** `1 <= subunitsPerUnit <= 1000000`.
- **Example:**

  ```text
  Input:  largestSafeAmount(100)
  Output: 90071992547409
  Input:  largestSafeAmount(1)
  Output: 9007199254740991
  Input:  largestSafeAmount(1000)
  Output: 9007199254740
  ```

- **Explanation:** `9007199254740991 / 100` is about `90071992547409.9`, so 90071992547409 dollars is the biggest whole amount: stored as cents it is `9007199254740900`, which is safe, while one more dollar would be `9007199254741000`, past the limit.
- **Hints:**
  - **Hint 1:** The stored count is `units * subunitsPerUnit`, and it may not pass the safe limit.
  - **Hint 2:** The limit divided by `subunitsPerUnit` is the largest possible `units`, but it may have a fraction.
  - **Hint 3:** Divide the constant by `subunitsPerUnit`, then keep only the whole part.
- **Starter code:**

  ```js
  function largestSafeAmount(subunitsPerUnit) {
    // TODO: return the largest whole number of units that is still safe as subunits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Divides Evenly

- **Difficulty:** Intermediate
- **Concepts:** `Number.isInteger`, whole-number division
- **Problem description:** You have `total` items to put into `groups` equal groups. Can you do it with none left over? Without a remainder operator, use this: when the division comes out as a **whole number**, it divides evenly. Write `dividesEvenly` so that it answers `true` when `total / groups` is a whole number. `Number.isInteger` asks that.
- **Input:** `total` and `groups`, whole numbers.
- **Output:** `true` if `total` splits into `groups` equal whole groups, otherwise `false`.
- **Constraints:** `0 <= total <= 1000000`, `1 <= groups <= 1000000`.
- **Example:**

  ```text
  Input:  dividesEvenly(12, 4)
  Output: true
  Input:  dividesEvenly(10, 4)
  Output: false
  Input:  dividesEvenly(0, 5)
  Output: true
  ```

- **Explanation:** `12 / 4` is `3`, a whole number. `10 / 4` is `2.5`. Zero items split into any number of groups with nothing left over, and `0 / 5` is `0`.
- **Hints:**
  - **Hint 1:** Work out the division and look at the result.
  - **Hint 2:** Is the answer a whole number?
  - **Hint 3:** Divide `total` by `groups` and ask `Number.isInteger` about the answer.
- **Starter code:**

  ```js
  function dividesEvenly(total, groups) {
    // TODO: return true when total / groups is a whole number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Discount in Whole Cents

- **Difficulty:** Intermediate
- **Concepts:** percentages of whole amounts, rounding once, cents
- **Problem description:** A shop prices items in whole cents and gives a percentage discount. The discount itself may come out as a fraction of a cent, so **round the discount once**, to the nearest cent, and subtract it from the price. The final price is then always a whole number of cents. Write `discountedCents` to return `priceCents` minus the rounded discount.
- **Input:** `priceCents`, a whole number of cents, and `percentOff`, a whole number from 0 to 100.
- **Output:** the price after the discount, in whole cents.
- **Constraints:** `0 <= priceCents <= 10000000`, `0 <= percentOff <= 100`.
- **Example:**

  ```text
  Input:  discountedCents(1999, 15)
  Output: 1699
  Input:  discountedCents(1000, 10)
  Output: 900
  Input:  discountedCents(999, 50)
  Output: 499
  ```

- **Explanation:** 15% of 1999 is `299.85`, which rounds to 300, and `1999 - 300 = 1699`. 50% of 999 is `499.5`, which `Math.round` takes up to 500, leaving 499.
- **Hints:**
  - **Hint 1:** The discount is `priceCents * percentOff / 100`.
  - **Hint 2:** Round that discount to whole cents before you subtract it.
  - **Hint 3:** `return priceCents - Math.round(` the discount `);`
- **Starter code:**

  ```js
  function discountedCents(priceCents, percentOff) {
    // TODO: return the price in whole cents after the percentage discount
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Does the Step Survive

- **Difficulty:** Medium
- **Concepts:** precision limits, `Number.EPSILON`, a small step vanishing
- **Problem description:** Numbers are stored with a fixed number of significant digits, so next to a **large** number the gap between neighbouring stored values is large, and a **small** step added to it can vanish. `Number.EPSILON` (about `2.2e-16`) is the gap between `1` and the next larger number. Write `stepSurvives` so that it returns `true` when adding `step` to `base` gives a number different from `base`, and `false` when the step is lost.
- **Input:** `base` and `step`, positive numbers.
- **Output:** `true` if `base + step` is different from `base`, otherwise `false`.
- **Constraints:** use `!==`; no rounding.
- **Example:**

  ```text
  Input:  stepSurvives(1, 0.001)
  Output: true
  Input:  stepSurvives(1, Number.EPSILON / 2)
  Output: false
  Input:  stepSurvives(1e15, 1)
  Output: true
  Input:  stepSurvives(1e16, 1)
  Output: false
  ```

- **Explanation:** Near `1e16` stored numbers are 2 apart, so adding `1` lands back on `1e16`. Half of `Number.EPSILON` is smaller than the gap next to `1`, so that step also disappears. At `1e15` the gap is only 0.125, so `+ 1` is visible.
- **Hints:**
  - **Hint 1:** The question is whether the sum is a different value from `base`.
  - **Hint 2:** Compute `base + step`, then compare.
  - **Hint 3:** Compare the sum with `base` using `!==`; the addition is worked out before the comparison.
- **Starter code:**

  ```js
  function stepSurvives(base, step) {
    // TODO: return true when base + step is different from base
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Detect Negative Zero

- **Difficulty:** Medium
- **Concepts:** `-0`, division by zero, `-Infinity`
- **Problem description:** JavaScript has two zeros: `0` and `-0`. They compare as equal (`0 === -0` is `true`) and print almost alike, but dividing by them gives opposite infinities: `1 / 0` is `Infinity` and `1 / -0` is `-Infinity`. A `-0` appears, for example, from `Math.round(-0.4)`. Write `isNegativeZero` so that it returns `true` only for `-0`, using that division.
- **Input:** `value`, a whole number that may be `0` or `-0`.
- **Output:** `true` only for `-0`.
- **Constraints:** use the division; no other tool is needed.
- **Example:**

  ```text
  Input:  isNegativeZero(-0)
  Output: true
  Input:  isNegativeZero(0)
  Output: false
  Input:  isNegativeZero(-5)
  Output: false
  Input:  isNegativeZero(Math.round(-0.4))
  Output: true
  ```

- **Explanation:** `1 / -0` evaluates to `-Infinity`, so the check says `true`. `1 / 0` is `Infinity`, and `1 / -5` is `-0.2`, so those say `false`. `Math.round(-0.4)` rounds towards zero from the negative side and gives `-0`.
- **Hints:**
  - **Hint 1:** `===` cannot tell the two zeros apart, so find an operation that can.
  - **Hint 2:** Dividing a positive number by each zero gives different infinities.
  - **Hint 3:** Divide 1 by `value` and compare the answer with negative infinity; the division is worked out first.
- **Starter code:**

  ```js
  function isNegativeZero(value) {
    // TODO: return true only when value is -0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Count the Safe Integers

- **Difficulty:** Medium
- **Concepts:** BigInt, the safe range, counting inclusively
- **Problem description:** How many whole numbers lie in the safe range from `-limit` to `limit`, including both ends and zero? There are `limit` negative ones, one zero, and `limit` positive ones. Write `countSafeIntegers` so that it returns that count as a bigint. Use bigints because the exact answer is bigger than the safe limit: an ordinary number would get it wrong.
- **Input:** `limit`, a bigint (the largest safe value; for ordinary numbers it is `9007199254740991n`).
- **Output:** the count of whole numbers from `-limit` to `limit`, a bigint.
- **Constraints:** `limit` is a bigint that is zero or greater.
- **Example:**

  ```text
  Input:  countSafeIntegers(1n)
  Output: 3n
  Input:  countSafeIntegers(0n)
  Output: 1n
  Input:  countSafeIntegers(9007199254740991n)
  Output: 18014398509481983n
  ```

- **Explanation:** For `limit` of `1n` the numbers are `-1`, `0`, `1`: three of them. For the real limit, the answer `2 * 9007199254740991 + 1` is `18014398509481983`; as ordinary numbers JavaScript would print `18014398509481984`, one too many.
- **Hints:**
  - **Hint 1:** Count the negatives, the zero and the positives separately.
  - **Hint 2:** Negatives and positives each contribute `limit` numbers.
  - **Hint 3:** Twice the limit, plus one, with every number written as a bigint.
- **Starter code:**

  ```js
  function countSafeIntegers(limit) {
    // TODO: return how many whole numbers lie from -limit to limit, as a bigint
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Repeated Squaring

- **Difficulty:** Medium
- **Concepts:** BigInt, counting operations, fewer multiplications
- **Problem description:** To compute 2 to the power 64 by multiplying by 2 again and again takes 63 multiplications. Repeated squaring takes only **six**: each step multiplies the current box by itself, which doubles the exponent (2 to the power 1, 2, 4, 8, 16, 32, 64). The answer, `18446744073709551616`, is far past the safe limit, so use bigints. Write `twoToThe64` with one `let` box that starts at `2n` and is squared six times.
- **Input:** none.
- **Output:** the bigint `18446744073709551616n`.
- **Constraints:** use exactly six multiplications, each of the box by itself.
- **Example:**

  ```text
  Input:  twoToThe64()
  Output: 18446744073709551616n
  Input:  twoToThe64() / 2n
  Output: 9223372036854775808n
  ```

- **Explanation:** The box takes the values `2n`, `4n`, `16n`, `256n`, `65536n`, `4294967296n` and finally `18446744073709551616n`. Each is the square of the one before.
- **Hints:**
  - **Hint 1:** Start the box at `2n`. Squaring it gives `4n`, which is 2 to the power 2.
  - **Hint 2:** Squaring means multiplying a value by itself, and the result replaces the old value.
  - **Hint 3:** One `let` box starting at `2n`; six lines that each store the box times itself back into the box; then return the box.
- **Starter code:**

  ```js
  function twoToThe64() {
    // TODO: start a let box at 2n, square it six times, and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Multiply Before Dividing

- **Difficulty:** Medium
- **Concepts:** BigInt division drops the fraction, order of operations
- **Problem description:** A bigint has no decimals, so `/` between bigints **drops the fraction** (`7n / 2n` is `3n`). That makes the order of multiply and divide matter. To take a percentage of a huge whole amount, write `percentOfBig` so that it **multiplies first and divides last**: `total * percent / 100n`. Dividing first would throw digits away before the multiplication can use them.
- **Input:** `total`, a bigint, and `percent`, a bigint from `0n` to `100n`.
- **Output:** the whole part of `percent` percent of `total`, a bigint.
- **Constraints:** both inputs are bigints, so write every number in your code with an `n`.
- **Example:**

  ```text
  Input:  percentOfBig(250n, 33n)
  Output: 82n
  Input:  percentOfBig(99n, 50n)
  Output: 49n
  Input:  percentOfBig(1000000000000000000000n, 7n)
  Output: 70000000000000000000n
  ```

- **Explanation:** `250n * 33n` is `8250n`, and `8250n / 100n` is `82n` (the `.5` is dropped). Dividing first would give `250n / 100n` is `2n`, and `2n * 33n` is `66n`, which is much too small.
- **Hints:**
  - **Hint 1:** Try both orders by hand on the first example and compare.
  - **Hint 2:** Divide as late as possible, so no fraction is dropped early.
  - **Hint 3:** Form the product first, then divide it by one hundred (written as a bigint).
- **Starter code:**

  ```js
  function percentOfBig(total, percent) {
    // TODO: return percent percent of total, multiplying before dividing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Round Each or Round the Total

- **Difficulty:** Medium
- **Concepts:** rounding order, cents, `Math.round`
- **Problem description:** A receipt lists three prices that each have a fraction of a cent (for example after a tax calculation). There are two honest ways to total it: **round the sum once**, or **round every line to cents and add the rounded lines**. They can disagree by a cent or more. Write `roundingGap` to return the first total (in whole cents) **minus** the second total (in whole cents), so a shop can see how far apart the two methods are.
- **Input:** `first`, `second` and `third`, prices in dollars with at most three decimals.
- **Output:** (cents of the rounded sum) minus (sum of the cents of each rounded price), a whole number.
- **Constraints:** prices are zero or greater. The examples avoid exact half-cent cases, whose result depends on how decimals are stored.
- **Example:**

  ```text
  Input:  roundingGap(0.333, 0.333, 0.333)
  Output: 1
  Input:  roundingGap(1.25, 2.5, 0.75)
  Output: 0
  Input:  roundingGap(0.126, 0.126, 0.126)
  Output: -1
  ```

- **Explanation:** Three prices of `0.333` total `0.999`, which is `100` cents when rounded once. Rounding each price gives `33` cents three times, `99` in all, so the gap is `100 - 99 = 1`. Prices that are already whole cents (`1.25`, `2.50`, `0.75`) give no gap. For `0.126`, each rounds up to 13 cents (39 in all) but the sum `0.378` rounds to 38, so the gap is `-1`.
- **Hints:**
  - **Hint 1:** Compute the two totals separately, each in whole cents.
  - **Hint 2:** Method one: `Math.round` of the sum times 100. Method two: `Math.round` of each price times 100, added up.
  - **Hint 3:** Return the first total minus the second.
- **Starter code:**

  ```js
  function roundingGap(first, second, third) {
    // TODO: return (rounded sum in cents) minus (sum of each price rounded to cents)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Round Half Away from Zero

- **Difficulty:** Medium
- **Concepts:** `Math.round` on negative halves, `Math.sign`, `Math.abs`
- **Problem description:** `Math.round` sends half-way values **up**: `Math.round(2.5)` is `3`, but `Math.round(-2.5)` is `-2` (up is towards the positive side). Many people expect `-3`, "round halves away from zero". Two more tools help: `Math.sign(x)` gives `1` for a positive number, `-1` for a negative one and `0` for zero, and `Math.abs(x)` removes the minus sign. Write `roundHalfAwayFromZero` so that `-2.5` becomes `-3`: round the size of the number, then put the sign back.
- **Input:** `value`, a number.
- **Output:** the value rounded to the nearest whole number, with half-way cases going away from zero.
- **Constraints:** `-1000000 <= value <= 1000000`. (A result between `-0.5` and `0` would be `-0`, which equals `0` under `===`; the examples avoid it.)
- **Example:**

  ```text
  Input:  roundHalfAwayFromZero(2.5)
  Output: 3
  Input:  roundHalfAwayFromZero(-2.5)
  Output: -3
  Input:  roundHalfAwayFromZero(-2.4)
  Output: -2
  Input:  roundHalfAwayFromZero(0)
  Output: 0
  ```

- **Explanation:** For `-2.5`: the size is `2.5`, which rounds to `3`, and the sign is `-1`, so the answer is `-3`. For `-2.4`: the size `2.4` rounds to `2`, giving `-2`.
- **Hints:**
  - **Hint 1:** Positive numbers already round the way you want, so work with the size of the number.
  - **Hint 2:** `Math.abs(value)` gives the size; `Math.sign(value)` gives the sign.
  - **Hint 3:** Multiply the sign by `Math.round` of the size.
- **Starter code:**

  ```js
  function roundHalfAwayFromZero(value) {
    // TODO: round half-way cases away from zero
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Safe Squared Distance

- **Difficulty:** Medium
- **Concepts:** the safe range under multiplication, `Number.isSafeInteger`
- **Problem description:** To compare which of two points is closer, programs often compare **squared** distances, `dx * dx + dy * dy`, which avoids square roots. That only works if the squared sum is exact. Write `squaredDistanceIsSafe` so that it returns `true` when `dx * dx + dy * dy` is a safe integer. You need to check only the final sum: all three parts are zero or greater, so if any square already passed the limit, the sum is past it too.
- **Input:** `dx` and `dy`, whole numbers (they may be negative).
- **Output:** `true` when the squared distance is a safe integer, otherwise `false`.
- **Constraints:** `-200000000 <= dx, dy <= 200000000`.
- **Example:**

  ```text
  Input:  squaredDistanceIsSafe(3, 4)
  Output: true
  Input:  squaredDistanceIsSafe(94906265, 0)
  Output: true
  Input:  squaredDistanceIsSafe(94906266, 0)
  Output: false
  Input:  squaredDistanceIsSafe(70000000, 70000000)
  Output: false
  ```

- **Explanation:** `3 * 3 + 4 * 4` is `25`, far inside the limit. `94906265` squared is `9007199136250225`, just under `Number.MAX_SAFE_INTEGER`, while `94906266` squared is past it. Two squares of `70000000` add up to about `9.8e15`, which is over the limit.
- **Hints:**
  - **Hint 1:** Compute the squared distance first.
  - **Hint 2:** Multiplication and addition are worked out before the check, so no parentheses are needed inside the sum.
  - **Hint 3:** Square each offset, add the squares, and give the sum to `Number.isSafeInteger`.
- **Starter code:**

  ```js
  function squaredDistanceIsSafe(dx, dy) {
    // TODO: return true when dx * dx + dy * dy is a safe integer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Safe Midpoint

- **Difficulty:** Medium
- **Concepts:** the safe range under addition, a midpoint without a big sum, `Math.trunc`
- **Problem description:** Binary search (a later topic) repeatedly takes the **midpoint** of a low and a high position. The obvious formula `(low + high) / 2` adds two numbers first, and when both are close to `Number.MAX_SAFE_INTEGER` their sum is past the safe limit and loses a digit. Write `safeMidpoint` so that it never adds the two big numbers: start from `low` and add **half the distance** to `high`, keeping the whole part with `Math.trunc`.
- **Input:** `low` and `high`, whole numbers with `0 <= low <= high <= Number.MAX_SAFE_INTEGER`.
- **Output:** the whole-number midpoint, rounded down.
- **Constraints:** `low + high` must not be computed.
- **Example:**

  ```text
  Input:  safeMidpoint(0, 10)
  Output: 5
  Input:  safeMidpoint(3, 4)
  Output: 3
  Input:  safeMidpoint(9007199254740989, 9007199254740990)
  Output: 9007199254740989
  ```

- **Explanation:** For the last example the true sum `18014398509481979` cannot be stored, so `(low + high) / 2` would come out as `9007199254740990`, which is `high`, not the midpoint. The distance `high - low` is only `1`, half of it is `0.5`, `Math.trunc` makes that `0`, and `low + 0` is the correct `9007199254740989`.
- **Hints:**
  - **Hint 1:** The distance between two safe integers is small and exact, even when the numbers themselves are huge.
  - **Hint 2:** Half the distance, with its fraction dropped, is how far past `low` the midpoint sits.
  - **Hint 3:** Subtract to get the distance, halve it, drop the fraction, and add the result to `low`.
- **Starter code:**

  ```js
  function safeMidpoint(low, high) {
    // TODO: return the midpoint without adding low and high together
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Type Report Printer

- **Difficulty:** Medium
- **Concepts:** `typeof`, joining strings, `console.log`, printing and returning together
- **Problem description:** Write `printTypeReport` so that it prints **two lines**, one for each input, in the form `first: number` and `second: string` (the label, a colon and a space, then the `typeof` name). Then it must also **return** `true` when both inputs have the same type, otherwise `false`. Build each line as one string with `+`, and pass the whole line to a single `console.log` call. Printing shows a human the report; the returned boolean is for the code that called the function.
- **Input:** `first` and `second`, any values.
- **Output:** two printed lines, and a returned boolean.
- **Constraints:** each line is printed by exactly one `console.log` call whose only input is the complete line.
- **Example:**

  ```text
  Input:  printTypeReport(1, 'a')
  Prints: first: number
          second: string
  Returns: false

  Input:  printTypeReport(2, 3)
  Prints: first: number
          second: number
  Returns: true
  ```

- **Explanation:** `typeof 1` is `'number'` and `typeof 'a'` is `'string'`, so the report shows those names and the types differ. For `(2, 3)` both are numbers, so the function returns `true`.
- **Hints:**
  - **Hint 1:** The two jobs are separate: printing, then returning.
  - **Hint 2:** A line is `'first: ' + typeof first`. The second line is built the same way.
  - **Hint 3:** After the two printing lines, return whether the two `typeof` names are strictly equal.
- **Starter code:**

  ```js
  function printTypeReport(first, second) {
    // TODO: print the two report lines, then return whether the types match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can name the seven primitive types, write a literal for each, and predict what `typeof` reports for it.
- [ ] I can explain why `typeof null` is `'object'` and `typeof NaN` is `'number'`, and test for `null` and `NaN` correctly.
- [ ] I can say what produces `Infinity` and `NaN`, and use `Number.isFinite` and `Number.isNaN`.
- [ ] I can explain why `0.1 + 0.2 !== 0.3`, and count in whole cents or round before comparing.
- [ ] I can say what `Number.MAX_SAFE_INTEGER` means and check a value with `Number.isSafeInteger`.
- [ ] I can do exact big arithmetic with BigInt, and I know it never mixes with numbers.
- [ ] I can tell `undefined` from `null`, and say where each comes from.
- [ ] I can explain why `text.toUpperCase();` alone changes nothing, and keep the new string.
- [ ] I can use `Infinity` as a starting value and avoid adding two huge numbers when a subtraction will do.

## Solutions and Explanations

### Solution 01: Name the Type

```js
const assert = require('node:assert/strict');

function typeNameOf(value) {
  return typeof value;
}

assert.equal(typeNameOf(42), 'number');
assert.equal(typeNameOf('42'), 'string');
assert.equal(typeNameOf(7.5), 'number'); // additional test: decimals share the number type
assert.equal(typeNameOf(true), 'boolean');
assert.equal(typeNameOf(undefined), 'undefined'); // edge case: no value at all
assert.equal(typeNameOf(null), 'object'); // the historic quirk
assert.equal(typeNameOf(10n), 'bigint');
console.log('Solution 01: all tests passed');
```

**Approach:** `typeof value` is an expression that evaluates to a string, so the function returns it directly. The returned string is always lowercase. The test for `null` documents the quirk: `typeof null` is `'object'`, not `'null'`.

**Dry run:** the call `typeNameOf(42)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts; the box `value` receives the input. | 42 | |
| 2 | `typeof value` reads 42 and evaluates to the string `'number'`. | 42 | |
| 3 | `return` hands that string back. | 42 | `'number'` |

**Time complexity:** O(1). One operator is applied to one value.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `undefined` reports `'undefined'`. `null` reports `'object'` (a quirk). A decimal and a whole number both report `'number'`.

**Additional test:** `typeNameOf(7.5)` returns `'number'` (also asserted in the code above).

### Solution 02: Whole or Decimal

```js
const assert = require('node:assert/strict');

function isWholeNumber(value) {
  return Number.isInteger(value);
}

assert.equal(isWholeNumber(7), true);
assert.equal(isWholeNumber(7.5), false);
assert.equal(isWholeNumber(7.0), true); // additional test: 7.0 is just another spelling of 7
assert.equal(isWholeNumber(0), true); // edge case: zero
assert.equal(isWholeNumber(-3), true);
assert.equal(isWholeNumber(-3.25), false);
console.log('Solution 02: all tests passed');
```

**Approach:** `Number.isInteger` already answers the question, so the function returns its answer. It does not care how a number was written: `7.0` and `7` are the same stored value, so both give `true`. A number with any decimal part gives `false`.

**Dry run:** the call `isWholeNumber(7.5)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 7.5 | |
| 2 | `Number.isInteger(7.5)` finds a decimal part and evaluates to `false`. | 7.5 | |
| 3 | `return` hands `false` back. | 7.5 | `false` |

**Time complexity:** O(1). One check on one number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero and negative whole numbers count as whole. Very large numbers such as `1e21` are also whole, because at that size every stored number is a whole number.

**Additional test:** `isWholeNumber(7.0)` returns `true` (also asserted in the code above).

### Solution 03: Divide by Zero

```js
const assert = require('node:assert/strict');

function averageSpeed(distanceKm, hours) {
  return distanceKm / hours;
}

assert.equal(averageSpeed(100, 4), 25);
assert.equal(averageSpeed(100, 0), Infinity); // edge case: no error, a special number
assert.equal(Number.isNaN(averageSpeed(0, 0)), true); // zero over zero has no sensible answer
assert.equal(averageSpeed(90, 1.5), 60); // additional test: decimals work
console.log('Solution 03: all tests passed');
```

**Approach:** One division. JavaScript never stops for a zero divisor: a positive number divided by zero evaluates to `Infinity`, and `0 / 0` evaluates to `NaN`. The function therefore needs no special cases, and the caller decides what an `Infinity` speed means. `NaN` is tested with `Number.isNaN`, because `NaN === NaN` is `false`.

**Dry run:** the call `averageSpeed(100, 0)`, step by step.

| Step | What happens | `distanceKm` | `hours` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. | 100 | 0 | |
| 2 | `distanceKm / hours` works out `100 / 0`. | 100 | 0 | |
| 3 | The expression evaluates to `Infinity`; no error is raised; it is handed back. | 100 | 0 | `Infinity` |

**Time complexity:** O(1). One division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Positive divided by zero is `Infinity`; zero divided by zero is `NaN`. (A negative distance over zero would give `-Infinity`, but the constraints rule it out.)

**Additional test:** `averageSpeed(90, 1.5)` returns `60` (also asserted in the code above).

### Solution 04: Make a NaN

```js
const assert = require('node:assert/strict');

function makeNaN() {
  return 0 / 0;
}

assert.equal(Number.isNaN(makeNaN()), true);
assert.equal(makeNaN() === makeNaN(), false); // NaN is not equal to itself
assert.equal(typeof makeNaN(), 'number'); // additional test: NaN has the number type
assert.equal(Number.isNaN(5), false); // edge case: an ordinary number is not NaN
console.log('Solution 04: all tests passed');
```

**Approach:** Zero divided by zero has no sensible answer, so JavaScript evaluates it to `NaN` instead of stopping. Because `NaN` is not equal to anything, even to itself, the only reliable test is `Number.isNaN`. The `typeof` line shows that `NaN` still belongs to the number type.

**Dry run:** the call `makeNaN()`, step by step.

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call starts; there are no inputs. | |
| 2 | `0 / 0` evaluates to `NaN`. | |
| 3 | `return` hands `NaN` back. | `NaN` |
| 4 | In the test, `makeNaN() === makeNaN()` compares `NaN` with `NaN`, which is `false`. | |

**Time complexity:** O(1). One division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `Number.isNaN(5)` is `false`, so the tool does not report ordinary numbers. Another way to get `NaN` is `Infinity - Infinity`.

**Additional test:** `typeof makeNaN()` is `'number'` (also asserted in the code above).

### Solution 05: Count the Characters

```js
const assert = require('node:assert/strict');

function characterCount(text) {
  return text.length;
}

assert.equal(characterCount('hello'), 5);
assert.equal(characterCount('a b'), 3); // additional test: the space counts
assert.equal(characterCount(''), 0); // edge case: the empty string
assert.equal(characterCount(' '), 1); // a single space is one character
console.log('Solution 05: all tests passed');
```

**Approach:** Every string knows how many characters it holds, and writing `.length` after it asks for that number. Spaces, digits and punctuation are characters like letters, so `'a b'` has length 3. The empty string `''` has length 0, while a string containing only a space has length 1.

**Dry run:** the call `characterCount('a b')`, step by step.

| Step | What happens | `text` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `'a b'` | |
| 2 | `text.length` counts `a`, the space and `b`: 3 characters. | `'a b'` | |
| 3 | `return` hands 3 back. | `'a b'` | 3 |

**Time complexity:** O(1). A string stores its own length, so asking for it does not count the characters one by one.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string gives 0; a lone space gives 1.

**Additional test:** `characterCount('a b')` returns `3` (also asserted in the code above).

### Solution 06: Make a Loud Copy

```js
const assert = require('node:assert/strict');

function makeLoudCopy(text) {
  return text.toUpperCase();
}

assert.equal(makeLoudCopy('hi there'), 'HI THERE');
assert.equal(makeLoudCopy(''), ''); // edge case: nothing to capitalise
assert.equal(makeLoudCopy('Room 7'), 'ROOM 7'); // additional test: digits and spaces are kept

const original = 'cat';
const loud = makeLoudCopy(original);
assert.equal(loud, 'CAT');
assert.equal(original, 'cat'); // the original string was not changed
console.log('Solution 06: all tests passed');
```

**Approach:** `text.toUpperCase()` builds and returns a brand-new string; the string it was called on is untouched, because primitives cannot be changed in place. The function hands that new string back. The last test proves the point: after the call, `original` still holds `'cat'`.

**Dry run:** the call `makeLoudCopy('Room 7')`, step by step.

| Step | What happens | `text` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `'Room 7'` | |
| 2 | `text.toUpperCase()` makes a new string: `R-O-O-M`, the space and `7` in capitals. | `'Room 7'` | |
| 3 | `return` hands the new string back; `text` still holds `'Room 7'`. | `'Room 7'` | `'ROOM 7'` |

**Time complexity:** O(n), where n is the number of characters in `text`: each character is looked at once to build the copy.

**Space complexity:** O(n) for the new string that is returned. No other boxes are created.

**Edge cases:** The empty string gives `''`. Characters without a capital form (digits, spaces, punctuation) are copied unchanged. Text that is already in capitals comes back equal to the original.

**Additional test:** `makeLoudCopy('Room 7')` returns `'ROOM 7'` (also asserted in the code above).

### Solution 07: Is It a Boolean

```js
const assert = require('node:assert/strict');

function isBooleanValue(value) {
  return typeof value === 'boolean';
}

assert.equal(isBooleanValue(false), true);
assert.equal(isBooleanValue(true), true);
assert.equal(isBooleanValue('false'), false); // additional test: text that looks like a boolean
assert.equal(isBooleanValue(0), false);
assert.equal(isBooleanValue(undefined), false); // edge case: no value at all
assert.equal(isBooleanValue(null), false);
console.log('Solution 07: all tests passed');
```

**Approach:** `typeof value` evaluates to a string. If the value is a boolean, that string is `'boolean'`, so asking `=== 'boolean'` gives `true`; for every other type the string is different and the answer is `false`. The type name must be lowercase and in quotes, otherwise the comparison never succeeds (or fails with `ReferenceError`).

**Dry run:** the call `isBooleanValue('false')`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `'false'` | |
| 2 | `typeof value` reads a string, so it evaluates to `'string'`. | `'false'` | |
| 3 | `'string' === 'boolean'` asks whether the two strings match: `false`. | `'false'` | |
| 4 | `return` hands `false` back. | `'false'` | `false` |

**Time complexity:** O(1). One `typeof` and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `undefined` and `null` give `false` (their type names are `'undefined'` and `'object'`). Both `true` and `false` give `true`.

**Additional test:** `isBooleanValue('false')` returns `false` (also asserted in the code above).

### Solution 08: A Box With Nothing In It

```js
const assert = require('node:assert/strict');

function emptyBox() {
  let box;
  return box;
}

assert.equal(emptyBox(), undefined);
assert.equal(typeof emptyBox(), 'undefined'); // additional test
assert.equal(emptyBox() === null, false); // edge case: undefined is not null
console.log('Solution 08: all tests passed');
```

**Approach:** `let box;` creates a box and puts nothing in it, so JavaScript fills it with `undefined`. `return box;` reads the box and hands that value back. It has to be `let`: a `const` without a value is a `SyntaxError` (`Missing initializer in const declaration`). A function that has no `return` at all also hands back `undefined`, which is the other common way to meet this value.

**Dry run:** the call `emptyBox()`, step by step.

| Step | Line | `box` | Handed back |
|---|---|---|---|
| 1 | The call starts. | (none) | |
| 2 | `let box;` creates the box and leaves it empty. | `undefined` | |
| 3 | `return box;` reads the box and hands its value back. | `undefined` | `undefined` |

**Time complexity:** O(1). Two statements.

**Space complexity:** O(1) auxiliary. One box.

**Edge cases:** `undefined` and `null` are different values, so `emptyBox() === null` is `false`.

**Additional test:** `typeof emptyBox()` returns `'undefined'` (also asserted in the code above).

### Solution 09: Empty on Purpose

```js
const assert = require('node:assert/strict');

function getDeliberateNothing() {
  return null;
}

assert.equal(getDeliberateNothing() === null, true);
assert.equal(getDeliberateNothing() === undefined, false); // additional test: not the same as undefined
assert.equal(getDeliberateNothing() === 'null', false); // edge case: the text 'null' is a string, not null
assert.equal(typeof getDeliberateNothing(), 'object'); // the historic quirk
console.log('Solution 09: all tests passed');
```

**Approach:** `null` is a literal that means "empty, on purpose". The function returns it directly. Because `null` and `undefined` are two different values, strict equality tells them apart; writing `null` in quotes would produce a string instead. The last test records that `typeof null` reports `'object'`, which is why you test for `null` with `=== null` and never with `typeof`.

**Dry run:** the call `getDeliberateNothing()`, step by step.

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call starts; there are no inputs. | |
| 2 | `return null;` reads the literal `null` and hands it back. | `null` |
| 3 | In the test, `null === undefined` compares two different values: `false`. | |

**Time complexity:** O(1). One statement.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The text `'null'` is not `null`. `typeof` cannot be used to detect `null`.

**Additional test:** `getDeliberateNothing() === undefined` is `false` (also asserted in the code above).

### Solution 10: Write a BigInt

```js
const assert = require('node:assert/strict');

function bigNumberLiteral() {
  return 12345678901234567890n;
}

assert.equal(bigNumberLiteral(), 12345678901234567890n);
assert.equal(typeof bigNumberLiteral(), 'bigint');
assert.equal(bigNumberLiteral() + 1n, 12345678901234567891n); // additional test: exact arithmetic
assert.equal(bigNumberLiteral() === 12345678901234567890, false); // edge case: the plain number lost digits
console.log('Solution 10: all tests passed');
```

**Approach:** Digits followed by `n` form a bigint literal, and BigInt keeps every digit however large the number is. Without the `n`, `12345678901234567890` would be an ordinary number, which can only hold about 15 to 17 significant digits, so it would silently become `12345678901234567000`. The final test shows that the bigint and the plain number are not even equal.

**Dry run:** the call `bigNumberLiteral()`, step by step.

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call starts. | |
| 2 | `return 12345678901234567890n;` reads the bigint literal (every digit kept). | |
| 3 | The bigint is handed back. `typeof` of it is `'bigint'`. | `12345678901234567890n` |

**Time complexity:** O(1). One statement.

**Space complexity:** O(1) auxiliary. (A BigInt's own storage grows with its number of digits, but this one is fixed.)

**Edge cases:** Forgetting the `n` gives a number that has already lost precision. Adding `1` instead of `1n` would raise `TypeError: Cannot mix BigInt and other types`.

**Additional test:** `bigNumberLiteral() + 1n` returns `12345678901234567891n` (also asserted in the code above).

### Solution 11: Is It Safe

```js
const assert = require('node:assert/strict');

function isSafeWholeNumber(value) {
  return Number.isSafeInteger(value);
}

assert.equal(isSafeWholeNumber(9007199254740991), true);
assert.equal(isSafeWholeNumber(9007199254740992), false);
assert.equal(isSafeWholeNumber(2.5), false);
assert.equal(isSafeWholeNumber(-9007199254740991), true); // additional test: the negative limit
assert.equal(isSafeWholeNumber(0), true); // edge case: zero
assert.equal(isSafeWholeNumber(Infinity), false);
console.log('Solution 11: all tests passed');
```

**Approach:** `Number.isSafeInteger` combines both conditions: the value must be a whole number, and it must lie between `Number.MIN_SAFE_INTEGER` and `Number.MAX_SAFE_INTEGER`. The function returns its answer. Inside the range, every whole number has its own exact stored value; outside it, several whole numbers share one stored value.

**Dry run:** the call `isSafeWholeNumber(9007199254740992)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 9007199254740992 | |
| 2 | `Number.isSafeInteger` compares the value with the limit `9007199254740991`: it is one past, so the answer is `false`. | 9007199254740992 | |
| 3 | `return` hands `false` back. | 9007199254740992 | `false` |

**Time complexity:** O(1). A couple of checks on one number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Both limits are safe; one step beyond either is not. Decimals, `Infinity` and `NaN` all answer `false`.

**Additional test:** `isSafeWholeNumber(-9007199254740991)` returns `true` (also asserted in the code above).

### Solution 12: Add Two Prices

```js
const assert = require('node:assert/strict');

function addPrices(first, second) {
  const rawSum = first + second;
  const roundedSum = Math.round(rawSum * 100) / 100;
  return roundedSum;
}

assert.equal(addPrices(1.1, 2.2), 3.3);
assert.equal(addPrices(0.1, 0.2), 0.3);
assert.equal(addPrices(5, 0), 5); // edge case: nothing to round
assert.equal(addPrices(19.99, 5.01), 25); // additional test
assert.equal(addPrices(0.7, 0.1), 0.8); // raw sum is 0.7999999999999999
console.log('Solution 12: all tests passed');
```

**Approach:** The sum is stored with a tiny error (about one part in a quadrillion). Multiplying by 100 moves the cents to the left of the decimal point, `Math.round` snaps to the nearest whole number of cents (the error is far too small to change which whole number is nearest, but it can leave a product such as `434.99999999999994` just under a whole number), and dividing the whole number of cents by 100 gives the stored number closest to the price a human means.

**Dry run:** the call `addPrices(1.1, 2.2)`, step by step.

| Step | Line | `first` | `second` | `rawSum` | `roundedSum` |
|---|---|---|---|---|---|
| 1 | call `addPrices(1.1, 2.2)` | 1.1 | 2.2 | (none) | (none) |
| 2 | `const rawSum = first + second;` | 1.1 | 2.2 | 3.3000000000000003 | (none) |
| 3 | `Math.round(rawSum * 100)` is `Math.round(330)`, which is 330; then `330 / 100` | 1.1 | 2.2 | 3.3000000000000003 | 3.3 |
| 4 | `return roundedSum;` hands back 3.3 | 1.1 | 2.2 | 3.3000000000000003 | 3.3 |

**Time complexity:** O(1). A few arithmetic steps.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Whole-number sums come through unchanged. The method assumes at most two decimals in the inputs; prices with more decimals would be rounded to cents.

**Additional test:** `addPrices(19.99, 5.01)` returns `25` (also asserted in the code above).

### Solution 13: Do the Decimals Add Up

```js
const assert = require('node:assert/strict');

function doDecimalsAddUp(first, second, expectedTotal) {
  return first + second === expectedTotal;
}

assert.equal(doDecimalsAddUp(0.5, 0.25, 0.75), true); // halves and quarters are exact
assert.equal(doDecimalsAddUp(0.1, 0.2, 0.3), false);
assert.equal(doDecimalsAddUp(1.1, 2.2, 3.3), false); // additional test: the sum is 3.3000000000000003
assert.equal(doDecimalsAddUp(2, 3, 5), true); // edge case: whole numbers are always exact
assert.equal(doDecimalsAddUp(0.2, 0.3, 0.5), true); // lucky: this particular sum lands exactly
console.log('Solution 13: all tests passed');
```

**Approach:** Addition is worked out before `===` (arithmetic goes first, comparisons last), so the function asks whether the computed sum is exactly the expected number. Whether the answer is `true` depends on how each number is stored: sums of halves, quarters and whole numbers are exact, but sums of tenths often are not. The lesson of this problem is the unreliability itself: for real checks on decimals, round first (Problem 12) or count in whole cents.

**Dry run:** the call `doDecimalsAddUp(0.1, 0.2, 0.3)`, step by step.

| Step | What happens | Value |
|---|---|---|
| 1 | `first + second` adds the stored values of 0.1 and 0.2. | 0.30000000000000004 |
| 2 | `expectedTotal` holds the stored value of 0.3. | 0.3 |
| 3 | `0.30000000000000004 === 0.3` is `false`: the two stored numbers differ. | `false` |
| 4 | `return` hands `false` back. | `false` |

**Time complexity:** O(1). One addition and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Whole numbers add exactly. Some decimal sums happen to be exact (`0.2 + 0.3`), which is why the bug is easy to miss in testing: it only appears for some inputs.

**Additional test:** `doDecimalsAddUp(1.1, 2.2, 3.3)` returns `false` (also asserted in the code above).

### Solution 14: Beyond the Biggest Number

```js
const assert = require('node:assert/strict');

function doubleTheBiggest() {
  return Number.MAX_VALUE * 2;
}

assert.equal(doubleTheBiggest(), Infinity);
assert.equal(Number.isFinite(doubleTheBiggest()), false);
assert.equal(Number.isFinite(Number.MAX_VALUE), true); // edge case: the limit itself is still finite
assert.equal(doubleTheBiggest() + 1, Infinity); // additional test: Infinity absorbs further arithmetic
console.log('Solution 14: all tests passed');
```

**Approach:** `Number.MAX_VALUE` is the largest finite number the type can store. Doubling it does not fit, so JavaScript stores `Infinity` instead of raising an error. Once a result is `Infinity`, adding to it changes nothing. That silence is the danger: overflow produces a value that looks legitimate, so you test with `Number.isFinite` when a calculation might get huge.

**Dry run:** the call `doubleTheBiggest()`, step by step.

| Step | What happens | Value |
|---|---|---|
| 1 | `Number.MAX_VALUE` reads the largest finite number. | about 1.7976931348623157e+308 |
| 2 | `* 2` would give about 3.6e+308, which does not fit. | overflow |
| 3 | The result is stored as `Infinity` and handed back. | `Infinity` |

**Time complexity:** O(1). One multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `Number.MAX_VALUE` itself is finite. The negative direction overflows to `-Infinity`.

**Additional test:** `doubleTheBiggest() + 1` is still `Infinity` (also asserted in the code above).

### Solution 15: Write It with an Exponent

```js
const assert = require('node:assert/strict');

function earthMoonDistanceKm() {
  return 3.844e5;
}

assert.equal(earthMoonDistanceKm(), 384400);
assert.equal(earthMoonDistanceKm() === 384400, true);
assert.equal(typeof earthMoonDistanceKm(), 'number'); // additional test: it is an ordinary number
assert.equal(1e3, 1000); // edge case: a small exponent
assert.equal(2.5e-3, 0.0025); // a negative exponent moves the point left
console.log('Solution 15: all tests passed');
```

**Approach:** In `3.844e5`, the `e5` means "times 10 to the power 5", or times 100000. Moving the decimal point of `3.844` five places to the right gives `384400`. The exponent form is only a way of writing the literal: the value is stored exactly like any other number, so `3.844e5 === 384400`. A negative exponent such as `2.5e-3` moves the point left.

**Dry run:** the call `earthMoonDistanceKm()`, step by step.

| Step | What happens | Value |
|---|---|---|
| 1 | The call starts; no inputs. | |
| 2 | `3.844e5` is read as 3.844 times 100000. | 384400 |
| 3 | `return` hands the number back. | 384400 |

**Time complexity:** O(1). One statement.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The exponent can be negative for small numbers. Underscores (`384_400`) are another way to make long literals readable.

**Additional test:** `typeof earthMoonDistanceKm()` is `'number'` (also asserted in the code above).

### Solution 16: NaN Is a Number

```js
const assert = require('node:assert/strict');

function hasNumberType(value) {
  return typeof value === 'number';
}

assert.equal(hasNumberType(7), true);
assert.equal(hasNumberType('7'), false);
assert.equal(hasNumberType(NaN), true); // the quirk: NaN has the number type
assert.equal(hasNumberType(Infinity), true); // additional test: so does Infinity
assert.equal(hasNumberType(undefined), false); // edge case
assert.equal(hasNumberType(7n), false); // a bigint is a different type
console.log('Solution 16: all tests passed');
```

**Approach:** `typeof value` gives the type name, and comparing it with `'number'` answers the question. `NaN` and `Infinity` are special **values** of the number type, so they pass. This is why `typeof` cannot tell you whether a number is *usable*: for that you need `Number.isFinite` (no `NaN`, no infinities) or `Number.isNaN`.

**Dry run:** the call `hasNumberType(NaN)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `NaN` | |
| 2 | `typeof value` evaluates to `'number'`: `NaN` is a number-type value. | `NaN` | |
| 3 | `'number' === 'number'` is `true`. | `NaN` | |
| 4 | `return` hands `true` back. | `NaN` | `true` |

**Time complexity:** O(1). One `typeof` and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A bigint is not a number-type value (`'bigint'`), and a numeric string is not either (`'string'`).

**Additional test:** `hasNumberType(Infinity)` returns `true` (also asserted in the code above).

### Solution 17: Dollars to Cents

```js
const assert = require('node:assert/strict');

function dollarsToCents(dollars) {
  const cents = Math.round(dollars * 100);
  return cents;
}

assert.equal(dollarsToCents(19.99), 1999);
assert.equal(dollarsToCents(4.35), 435);
assert.equal(dollarsToCents(0), 0); // edge case: free
assert.equal(dollarsToCents(0.07), 7); // additional test: the product is 7.000000000000001
assert.equal(dollarsToCents(1.15), 115); // the product is 114.99999999999999
console.log('Solution 17: all tests passed');
```

**Approach:** Multiplying by 100 shifts the cents to the left of the decimal point, but because dollars like `4.35` are stored approximately, the product can come out slightly below or above the whole number we mean (`434.99999999999994`, `7.000000000000001`). `Math.round` snaps it to the nearest whole number. Cutting the decimals off with `Math.trunc` instead would give 434, one cent short.

**Dry run:** the call `dollarsToCents(4.35)`, step by step.

| Step | Line | `dollars` | `cents` |
|---|---|---|---|
| 1 | call `dollarsToCents(4.35)` | 4.35 | (none) |
| 2 | `dollars * 100` works out to 434.99999999999994 | 4.35 | (none) |
| 3 | `Math.round(434.99999999999994)` gives the nearest whole number, 435, stored in `cents` | 4.35 | 435 |
| 4 | `return cents;` hands back 435 | 4.35 | 435 |

**Time complexity:** O(1). One multiplication and one rounding.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero gives zero. The method assumes at most two decimals; extra decimals are rounded away.

**Additional test:** `dollarsToCents(0.07)` returns `7` (also asserted in the code above).

### Solution 18: Was Anything Passed In

```js
const assert = require('node:assert/strict');

function wasLeftOut(value) {
  return value === undefined;
}

assert.equal(wasLeftOut(), true); // no input at all
assert.equal(wasLeftOut(5), false);
assert.equal(wasLeftOut(null), false); // additional test: null was passed in on purpose
assert.equal(wasLeftOut(0), false); // edge case: zero is a real value
assert.equal(wasLeftOut(undefined), true); // passing undefined is the same as passing nothing
console.log('Solution 18: all tests passed');
```

**Approach:** When a function is called with fewer inputs than parameters, JavaScript fills each missing parameter box with `undefined`. The function asks, with strict equality, whether the box holds `undefined`. `null`, `0` and `''` are real values that someone passed in, so they answer `false`.

**Dry run:** the call `wasLeftOut()`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call has no inputs, so the box `value` is created and left empty. | `undefined` | |
| 2 | `value === undefined` compares `undefined` with `undefined`: `true`. | `undefined` | |
| 3 | `return` hands `true` back. | `undefined` | `true` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Explicitly passing `undefined` cannot be told apart from passing nothing. `null` and `0` are not `undefined`.

**Additional test:** `wasLeftOut(null)` returns `false` (also asserted in the code above).

### Solution 19: null Is Not undefined

```js
const assert = require('node:assert/strict');

function isDeliberatelyEmpty(value) {
  return value === null;
}

assert.equal(isDeliberatelyEmpty(null), true);
assert.equal(isDeliberatelyEmpty(undefined), false);
assert.equal(isDeliberatelyEmpty(0), false);
assert.equal(isDeliberatelyEmpty(''), false); // additional test: the empty string is a real string
assert.equal(isDeliberatelyEmpty(), false); // edge case: a missing input is undefined, not null
assert.equal(isDeliberatelyEmpty('null'), false); // the text 'null' is not null
console.log('Solution 19: all tests passed');
```

**Approach:** Strict equality compares both the value and the type, and `null` is only strictly equal to `null`. The tempting alternative `typeof value === 'object'` would also be `true` for `null`, but that quirk is not a reliable test. A direct `=== null` says exactly what you mean.

**Dry run:** the call `isDeliberatelyEmpty(undefined)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `undefined` | |
| 2 | `value === null` compares `undefined` with `null`: different values, so `false`. | `undefined` | |
| 3 | `return` hands `false` back. | `undefined` | `false` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `undefined` (including a missing input), `0`, `''` and `'null'` all answer `false`.

**Additional test:** `isDeliberatelyEmpty('')` returns `false` (also asserted in the code above).

### Solution 20: Fix the Type Name

```js
const assert = require('node:assert/strict');

function isText(value) {
  return typeof value === 'string';
}

assert.equal(isText('hello'), true);
assert.equal(isText(42), false);
assert.equal(isText(''), true); // edge case: the empty string is still a string
assert.equal(isText('42'), true); // additional test: digits inside quotes are text
assert.equal(isText(null), false);
console.log('Solution 20: all tests passed');
```

**Approach:** The buggy line compared `typeof value` with `'text'`. But `typeof` has a fixed list of answers, and text values are reported as `'string'`, so the original comparison could never be `true`. Fixing the word inside the quotes fixes the function. The same trap catches `'String'` (wrong capital) and a missing pair of quotes (`ReferenceError: string is not defined`).

**Dry run:** the call `isText('hello')`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `'hello'` | |
| 2 | `typeof value` evaluates to `'string'`. | `'hello'` | |
| 3 | `'string' === 'string'` is `true` (the buggy `'string' === 'text'` was `false`). | `'hello'` | |
| 4 | `return` hands `true` back. | `'hello'` | `true` |

**Time complexity:** O(1). One `typeof` and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string and digit-only strings are strings. `null` reports `'object'`, so it is not text.

**Additional test:** `isText('42')` returns `true` (also asserted in the code above).

### Solution 21: Cents Left Over

```js
const assert = require('node:assert/strict');

function centsLeftOver(totalCents) {
  const fullDollars = Math.trunc(totalCents / 100);
  const centsInFullDollars = fullDollars * 100;
  return totalCents - centsInFullDollars;
}

assert.equal(centsLeftOver(1999), 99);
assert.equal(centsLeftOver(500), 0); // edge case: exactly whole dollars
assert.equal(centsLeftOver(7), 7); // edge case: less than a dollar
assert.equal(centsLeftOver(12345), 45); // additional test
assert.equal(centsLeftOver(0), 0);
console.log('Solution 21: all tests passed');
```

**Approach:** `totalCents / 100` gives dollars with a decimal part, and `Math.trunc` keeps only the whole dollars. Multiplying those whole dollars by 100 gives the cents they account for, and subtracting that from the total leaves what did not fit into a full dollar. Everything here is a whole number, so every step is exact.

**Dry run:** the call `centsLeftOver(1999)`, step by step.

| Step | Line | `totalCents` | `fullDollars` | `centsInFullDollars` |
|---|---|---|---|---|
| 1 | call `centsLeftOver(1999)` | 1999 | (none) | (none) |
| 2 | `const fullDollars = Math.trunc(totalCents / 100);` (19.99 becomes 19) | 1999 | 19 | (none) |
| 3 | `const centsInFullDollars = fullDollars * 100;` | 1999 | 19 | 1900 |
| 4 | `return totalCents - centsInFullDollars;` (1999 - 1900) | 1999 | 19 | 1900 |

The call hands back 99.

**Time complexity:** O(1). Three arithmetic operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A total below 100 has zero full dollars, so the total comes back unchanged. A total that is a multiple of 100 leaves 0.

**Additional test:** `centsLeftOver(12345)` returns `45` (also asserted in the code above).

### Solution 22: Nearly Equal

```js
const assert = require('node:assert/strict');

function nearlyEqual(first, second) {
  const firstScaled = Math.round(first * 1000000);
  const secondScaled = Math.round(second * 1000000);
  return firstScaled === secondScaled;
}

assert.equal(nearlyEqual(0.1 + 0.2, 0.3), true);
assert.equal(nearlyEqual(0.1, 0.2), false);
assert.equal(nearlyEqual(2.0000004, 2), true);
assert.equal(nearlyEqual(2.000001, 2), false); // additional test: differs in the sixth decimal
assert.equal(nearlyEqual(5, 5), true); // edge case: identical numbers
assert.equal(nearlyEqual(-0.1 - 0.2, -0.3), true); // negative numbers work too
console.log('Solution 22: all tests passed');
```

**Approach:** Comparing the raw decimals with `===` fails when their last stored digits differ. Scaling by a million and rounding turns each number into a whole number, and whole numbers compare reliably. Two inputs that differ only by storage error (or by less than half a millionth) round to the same whole number. A different design, comparing the distance between the numbers with a tolerance, needs the `<` operator, which comes later.

**Dry run:** the call `nearlyEqual(0.1 + 0.2, 0.3)`, step by step.

| Step | Line | `first` | `second` | `firstScaled` | `secondScaled` |
|---|---|---|---|---|---|
| 1 | call `nearlyEqual(0.30000000000000004, 0.3)` | 0.30000000000000004 | 0.3 | (none) | (none) |
| 2 | `const firstScaled = Math.round(first * 1000000);` (about 300000.00000000006) | 0.30000000000000004 | 0.3 | 300000 | (none) |
| 3 | `const secondScaled = Math.round(second * 1000000);` | 0.30000000000000004 | 0.3 | 300000 | 300000 |
| 4 | `return firstScaled === secondScaled;` (300000 === 300000) | 0.30000000000000004 | 0.3 | 300000 | 300000 |

The call hands back `true`.

**Time complexity:** O(1). Two multiplications, two roundings, one comparison.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Numbers very close to a rounding boundary (for example `0.0000005`) can fall on different sides, so "six decimal places" is a convention, not a perfect rule. Very large inputs (beyond the constraints) would overflow the safe range after scaling.

**Additional test:** `nearlyEqual(2.000001, 2)` returns `false` (also asserted in the code above).

### Solution 23: Room Before the Limit

```js
const assert = require('node:assert/strict');

function roomBeforeLimit(current) {
  return Number.MAX_SAFE_INTEGER - current;
}

assert.equal(roomBeforeLimit(9007199254740000), 991);
assert.equal(roomBeforeLimit(0), 9007199254740991);
assert.equal(roomBeforeLimit(9007199254740991), 0); // edge case: already at the limit
assert.equal(Number.isSafeInteger(5000 + roomBeforeLimit(5000)), true); // additional test: filling the room stays safe
assert.equal(Number.isSafeInteger(5000 + roomBeforeLimit(5000) + 1), false); // one more is unsafe
console.log('Solution 23: all tests passed');
```

**Approach:** The limit is available as the constant `Number.MAX_SAFE_INTEGER`, so the room left is the limit minus the current value. Both numbers are safe integers and so is their difference, so the subtraction is exact. The last two assertions show the meaning: adding exactly the room leaves a safe counter, and adding one more steps past the limit.

**Dry run:** the call `roomBeforeLimit(9007199254740000)`, step by step.

| Step | What happens | `current` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 9007199254740000 | |
| 2 | `Number.MAX_SAFE_INTEGER` reads 9007199254740991. | 9007199254740000 | |
| 3 | `9007199254740991 - 9007199254740000` is 991, and `return` hands it back. | 9007199254740000 | 991 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary.

**Edge cases:** At the limit the room is 0; at 0 the room is the whole limit.

**Additional test:** `Number.isSafeInteger(5000 + roomBeforeLimit(5000))` is `true` (also asserted in the code above).

### Solution 24: Multiply Without Losing Digits

```js
const assert = require('node:assert/strict');

function exactProduct(first, second) {
  return first * second;
}

assert.equal(exactProduct(123456789n, 987654321n), 121932631112635269n);
assert.equal(exactProduct(10n, 0n), 0n); // edge case: multiplying by zero
assert.equal(exactProduct(99999999999n, 99999999999n), 9999999999800000000001n); // additional test
assert.equal(typeof exactProduct(2n, 3n), 'bigint'); // the result is a bigint too
console.log('Solution 24: all tests passed');
```

**Approach:** `*` between two bigints is exact however many digits the answer has, so the function is a single multiplication. If the inputs were ordinary numbers, the product `123456789 * 987654321` would be `121932631112635260`, because the true answer is past the safe range and the last digits would be rounded away. Using bigints for the inputs is what makes the answer trustworthy.

**Dry run:** the call `exactProduct(123456789n, 987654321n)`, step by step.

| Step | What happens | `first` | `second` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. | 123456789n | 987654321n | |
| 2 | `first * second` multiplies exactly. | 123456789n | 987654321n | |
| 3 | The 18-digit result is handed back with every digit intact. | 123456789n | 987654321n | 121932631112635269n |

**Time complexity:** O(d²) in the number of digits d for the straightforward method, which is O(1) for fixed-size numbers like these. Real engines may be faster for huge values.

**Space complexity:** O(d) for the result, since a BigInt needs storage proportional to its digits. No other boxes.

**Edge cases:** Multiplying by `0n` gives `0n`. Mixing in an ordinary number (`first * 2`) would raise a `TypeError`.

**Additional test:** `exactProduct(99999999999n, 99999999999n)` returns `9999999999800000000001n` (also asserted in the code above).

### Solution 25: Fix the Mixed Types

```js
const assert = require('node:assert/strict');

function addOneLike(likes) {
  return likes + 1n;
}

assert.equal(addOneLike(41n), 42n);
assert.equal(addOneLike(0n), 1n); // edge case: the first like
assert.equal(addOneLike(12345678901234567890n), 12345678901234567891n); // additional test: a huge count stays exact
assert.equal(typeof addOneLike(5n), 'bigint');
console.log('Solution 25: all tests passed');
```

**Approach:** JavaScript refuses to combine a bigint with an ordinary number, because it cannot guess whether you want an exact or a rounded answer. The fix is to make both sides bigints by writing the `1` as `1n`. The result is a bigint too, so the like count never loses a digit. (Converting between the two types on purpose is a topic for the next lesson.)

**Dry run:** the call `addOneLike(41n)`, step by step.

| Step | What happens | `likes` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 41n | |
| 2 | `likes + 1n` adds two bigints: `41n + 1n`. (With the bug, `41n + 1` raised a `TypeError` here.) | 41n | |
| 3 | `return` hands back the result. | 41n | 42n |

**Time complexity:** O(1) for numbers of fixed size (a BigInt addition costs time proportional to its number of digits).

**Space complexity:** O(1) auxiliary, plus the storage of the result.

**Edge cases:** `0n` becomes `1n`. Very large counts stay exact. Calling with an ordinary number (`addOneLike(5)`) would still raise a `TypeError`, because the input must be a bigint.

**Additional test:** `addOneLike(12345678901234567890n)` returns `12345678901234567891n` (also asserted in the code above).

### Solution 26: Fix the NaN Check

```js
const assert = require('node:assert/strict');

function isBrokenResult(value) {
  return Number.isNaN(value);
}

assert.equal(isBrokenResult(0 / 0), true);
assert.equal(isBrokenResult(5), false);
assert.equal(isBrokenResult(Infinity), false);
assert.equal(isBrokenResult(Infinity - Infinity), true); // additional test: another way to make NaN
assert.equal(isBrokenResult(undefined), false); // edge case: not a number at all, so not NaN
assert.equal(NaN === NaN, false); // why the original check could never work
console.log('Solution 26: all tests passed');
```

**Approach:** `NaN` is the only value in JavaScript that is not strictly equal to itself, so `value === NaN` can never be `true`. `Number.isNaN(value)` is built for the question: it answers `true` only for `NaN`. Unlike the older global `isNaN`, it does not guess at other types, so `Number.isNaN(undefined)` is simply `false`.

**Dry run:** the call `isBrokenResult(0 / 0)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call receives the result of `0 / 0`. | `NaN` | |
| 2 | Old code: `NaN === NaN` is `false`, which was the bug. | `NaN` | |
| 3 | Fixed code: `Number.isNaN(NaN)` is `true`. | `NaN` | |
| 4 | `return` hands `true` back. | `NaN` | `true` |

**Time complexity:** O(1). One check.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `Infinity` is a number, not `NaN`. A non-number such as `undefined` is not `NaN` either.

**Additional test:** `isBrokenResult(Infinity - Infinity)` returns `true` (also asserted in the code above).

### Solution 27: Case Matters

```js
const assert = require('node:assert/strict');

function sameWordIgnoringCase(first, second) {
  const firstSmall = first.toLowerCase();
  const secondSmall = second.toLowerCase();
  return firstSmall === secondSmall;
}

assert.equal(sameWordIgnoringCase('Cat', 'cAT'), true);
assert.equal(sameWordIgnoringCase('Cat', 'Cap'), false);
assert.equal(sameWordIgnoringCase('a b', 'ab'), false); // additional test: the space is a character
assert.equal(sameWordIgnoringCase('', ''), true); // edge case: two empty strings
assert.equal(sameWordIgnoringCase('Cat', 'cat '), false); // a trailing space also counts
console.log('Solution 27: all tests passed');
```

**Approach:** Strict equality on strings compares every character, and capitals are different characters from small letters. Converting both texts to small letters first removes the case difference and leaves everything else (spaces, digits, punctuation, letters) to be compared as before. Each `toLowerCase()` returns a new string, and the two copies go into `const` boxes so that `===` can compare them.

**Dry run:** the call `sameWordIgnoringCase('Cat', 'cAT')`, step by step.

| Step | Line | `first` | `second` | `firstSmall` | `secondSmall` |
|---|---|---|---|---|---|
| 1 | call with `'Cat'` and `'cAT'` | `'Cat'` | `'cAT'` | (none) | (none) |
| 2 | `const firstSmall = first.toLowerCase();` | `'Cat'` | `'cAT'` | `'cat'` | (none) |
| 3 | `const secondSmall = second.toLowerCase();` | `'Cat'` | `'cAT'` | `'cat'` | `'cat'` |
| 4 | `return firstSmall === secondSmall;` (`'cat' === 'cat'`) | `'Cat'` | `'cAT'` | `'cat'` | `'cat'` |

The call hands back `true`.

**Time complexity:** O(n), where n is the length of the longer text: both copies and the comparison look at each character once.

**Space complexity:** O(n) auxiliary for the two lowercase copies.

**Edge cases:** Two empty strings are equal. A stray space makes texts differ. The original inputs are never changed.

**Additional test:** `sameWordIgnoringCase('a b', 'ab')` returns `false` (also asserted in the code above).

### Solution 28: Fix the Ignored Copy

```js
const assert = require('node:assert/strict');

function makeQuiet(text) {
  return text.toLowerCase();
}

assert.equal(makeQuiet('HELLO'), 'hello');
assert.equal(makeQuiet('Room 7'), 'room 7');
assert.equal(makeQuiet(''), ''); // edge case: nothing to change
assert.equal(makeQuiet('already small'), 'already small'); // additional test

const original = 'LOUD';
const quiet = makeQuiet(original);
assert.equal(original, 'LOUD'); // the original string is still unchanged
assert.equal(quiet, 'loud');
console.log('Solution 28: all tests passed');
```

**Approach:** A string cannot be edited in place, so `text.toLowerCase()` returns a **new** string and leaves `text` alone. In the buggy version that new string was never stored or returned, so `return text;` handed back the untouched original. Returning the expression's result directly fixes it. Storing it first (`const quiet = text.toLowerCase(); return quiet;`) works equally well.

**Dry run:** the call `makeQuiet('HELLO')`, step by step.

| Step | What happens | `text` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `'HELLO'` | |
| 2 | `text.toLowerCase()` builds the new string `'hello'`. `text` still holds `'HELLO'`. | `'HELLO'` | |
| 3 | `return` hands the new string back. (The bug was `return text;`, which handed back `'HELLO'`.) | `'HELLO'` | `'hello'` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) for the new string.

**Edge cases:** The empty string and text that is already small come back equal. The original string passed in is unchanged afterwards.

**Additional test:** `makeQuiet('already small')` returns `'already small'` (also asserted in the code above).

### Solution 29: Two Symbols, Same Label

```js
const assert = require('node:assert/strict');

function twoSymbolsMatch(label) {
  const firstSymbol = Symbol(label);
  const secondSymbol = Symbol(label);
  return firstSymbol === secondSymbol;
}

assert.equal(twoSymbolsMatch('id'), false);
assert.equal(twoSymbolsMatch(''), false); // edge case: even with an empty label
assert.equal(typeof Symbol('id'), 'symbol'); // additional test: the type name
assert.equal(Symbol('id').description, 'id'); // the label is only a description

const sameTag = Symbol('id');
assert.equal(sameTag === sameTag, true); // one symbol is equal to itself
console.log('Solution 29: all tests passed');
```

**Approach:** Every call of `Symbol(...)` creates a one-of-a-kind value. The label is only a description to help people read output; it plays no part in equality. So two symbols made from the same label are different, and the comparison is `false`. A single symbol compared with itself is `true`, which is the only way a symbol ever matches.

**Dry run:** the call `twoSymbolsMatch('id')`, step by step.

| Step | Line | `label` | `firstSymbol` | `secondSymbol` |
|---|---|---|---|---|
| 1 | call `twoSymbolsMatch('id')` | `'id'` | (none) | (none) |
| 2 | `const firstSymbol = Symbol(label);` | `'id'` | a new symbol (A) | (none) |
| 3 | `const secondSymbol = Symbol(label);` | `'id'` | symbol A | a different new symbol (B) |
| 4 | `return firstSymbol === secondSymbol;` (A versus B) | `'id'` | symbol A | symbol B |

The call hands back `false`.

**Time complexity:** O(1). Two creations and one comparison.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** The label may be empty and the answer is still `false`. `Symbol('id').description` gives the label back.

**Additional test:** `Symbol('id').description` is `'id'`, and `typeof Symbol('id')` is `'symbol'` (also asserted in the code above).

### Solution 30: Range with Infinity Starts

```js
const assert = require('node:assert/strict');

function spreadOfThree(first, second, third) {
  let smallest = Infinity;
  let largest = -Infinity;

  smallest = Math.min(smallest, first);
  smallest = Math.min(smallest, second);
  smallest = Math.min(smallest, third);

  largest = Math.max(largest, first);
  largest = Math.max(largest, second);
  largest = Math.max(largest, third);

  return largest - smallest;
}

assert.equal(spreadOfThree(4, 9, 2), 7);
assert.equal(spreadOfThree(5, 5, 5), 0);
assert.equal(spreadOfThree(-3, 0, -8), 8);
assert.equal(spreadOfThree(10, 1, 6), 9); // additional test
assert.equal(spreadOfThree(0, 0, 0), 0); // edge case: all zero
console.log('Solution 30: all tests passed');
```

**Approach:** The starting answers are chosen so that the first real number always beats them: every number is smaller than `Infinity` and larger than `-Infinity`. After the first input `smallest` and `largest` both equal it, and each later input can only move them outward. This "start with an answer nothing can beat, then improve it" habit is the heart of searching for a minimum or maximum in later lessons, where the same two boxes are updated inside a loop.

**Dry run:** the call `spreadOfThree(4, 9, 2)`, step by step.

| Step | Line | `smallest` | `largest` |
|---|---|---|---|
| 1 | `let smallest = Infinity;` `let largest = -Infinity;` | Infinity | -Infinity |
| 2 | after the `first` updates (4) | 4 | 4 |
| 3 | after the `second` updates (9) | 4 | 9 |
| 4 | after the `third` updates (2) | 2 | 9 |
| 5 | `return largest - smallest;` (9 - 2) | 2 | 9 |

The call hands back 7.

**Time complexity:** O(n) in the number of inputs n; here n is fixed at 3, so O(1).

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Equal inputs give 0. Negative numbers work because `-Infinity` is below every number. With no inputs at all, the boxes would stay at `Infinity` and `-Infinity`, and the range would be `-Infinity - Infinity`, a reminder that this pattern needs at least one real value.

**Additional test:** `spreadOfThree(10, 1, 6)` returns `9` (also asserted in the code above).

### Solution 31: Split the Bill in Cents

```js
const assert = require('node:assert/strict');

function centsPerPerson(totalDollars, people) {
  const totalCents = Math.round(totalDollars * 100);
  const exactShare = totalCents / people;
  return Math.trunc(exactShare);
}

assert.equal(centsPerPerson(10, 3), 333);
assert.equal(centsPerPerson(20, 4), 500);
assert.equal(centsPerPerson(0.07, 2), 3); // 7 cents shared by 2 is 3.5, keep 3
assert.equal(centsPerPerson(0, 5), 0); // edge case: an empty bill
assert.equal(centsPerPerson(9.99, 1), 999); // additional test: one person pays everything
console.log('Solution 31: all tests passed');
```

**Approach:** Convert to whole cents first, because whole numbers are exact and decimals of dollars are not. `Math.round` removes the storage error in the conversion (`0.07 * 100` is `7.000000000000001`). Then divide by the number of people and use `Math.trunc` to keep only the whole cents, because nobody can pay a fraction of a cent. The cents that do not divide evenly are ignored, which a later version of the problem (a fair split) could hand out one at a time.

**Dry run:** the call `centsPerPerson(10, 3)`, step by step.

| Step | Line | `totalDollars` | `people` | `totalCents` | `exactShare` |
|---|---|---|---|---|---|
| 1 | call `centsPerPerson(10, 3)` | 10 | 3 | (none) | (none) |
| 2 | `const totalCents = Math.round(totalDollars * 100);` | 10 | 3 | 1000 | (none) |
| 3 | `const exactShare = totalCents / people;` (1000 / 3) | 10 | 3 | 1000 | 333.3333333333333 |
| 4 | `return Math.trunc(exactShare);` cuts off the fraction | 10 | 3 | 1000 | 333.3333333333333 |

The call hands back 333.

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** An empty bill gives 0. One person pays the whole bill. The total of all shares can be less than the bill by up to `people - 1` cents.

**Additional test:** `centsPerPerson(9.99, 1)` returns `999` (also asserted in the code above).

### Solution 32: Round to Chosen Places

```js
const assert = require('node:assert/strict');

function roundToPlaces(value, places) {
  const scale = Math.pow(10, places);
  return Math.round(value * scale) / scale;
}

assert.equal(roundToPlaces(3.14159, 2), 3.14);
assert.equal(roundToPlaces(2.5, 0), 3); // edge case: zero places means a whole number
assert.equal(roundToPlaces(1234.5678, 1), 1234.6);
assert.equal(roundToPlaces(7.456, 1), 7.5); // additional test
assert.equal(roundToPlaces(1.005, 2), 1); // limitation: 1.005 is stored a hair below 1.005
console.log('Solution 32: all tests passed');
```

**Approach:** Rounding to `places` decimals means: shift the decimal point right by `places` positions (multiply by `10` to that power), round to a whole number, then shift back. `Math.pow(10, places)` provides the scale, and it is kept in one box because it is used twice. The last test records an honest limitation: `1.005` is stored as slightly less than 1.005, so scaling gives `100.49999999999999` and rounds down to `100`. Values exactly on a half-way mark can round the "wrong" way because of how they are stored.

**Dry run:** the call `roundToPlaces(3.14159, 2)`, step by step.

| Step | Line | `value` | `places` | `scale` | Result |
|---|---|---|---|---|---|
| 1 | call `roundToPlaces(3.14159, 2)` | 3.14159 | 2 | (none) | |
| 2 | `const scale = Math.pow(10, places);` | 3.14159 | 2 | 100 | |
| 3 | `value * scale` gives 314.159; `Math.round` gives 314 | 3.14159 | 2 | 100 | 314 |
| 4 | `314 / scale` gives 3.14 and `return` hands it back | 3.14159 | 2 | 100 | 3.14 |

**Time complexity:** O(1). A power, a multiplication, a rounding and a division.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** With `places` equal to 0 the scale is 1 and the function behaves like `Math.round`. Half-way inputs such as `1.005` may round down because of their stored value.

**Additional test:** `roundToPlaces(7.456, 1)` returns `7.5` (also asserted in the code above).

### Solution 33: Adding Ten Times or Multiplying

```js
const assert = require('node:assert/strict');

function addingMatchesMultiplying(amount) {
  const addedTenTimes = amount + amount + amount + amount + amount + amount + amount + amount + amount + amount;
  const multiplied = amount * 10;
  return addedTenTimes === multiplied;
}

assert.equal(addingMatchesMultiplying(0.5), true);
assert.equal(addingMatchesMultiplying(3), true);
assert.equal(addingMatchesMultiplying(0.1), false);
assert.equal(addingMatchesMultiplying(0.25), true); // additional test: a quarter is stored exactly
assert.equal(addingMatchesMultiplying(0), true); // edge case: zero
assert.equal(addingMatchesMultiplying(0.7), false); // the repeated sum is 7.000000000000001
console.log('Solution 33: all tests passed');
```

**Approach:** The long sum is worked out from left to right, one `+` at a time, so every step rounds to the nearest storable number and the tiny errors accumulate. The product rounds once. For amounts that are stored exactly (whole numbers, halves, quarters) nothing is ever rounded, so both ways agree. For tenths they usually do not. Practical rule: the more separate calculations a decimal goes through, the more error it can collect, so prefer whole numbers (cents) and round at the end.

**Dry run:** the call `addingMatchesMultiplying(0.1)`, step by step. The running sum after each `+`:

| Terms added | Running sum |
|---|---|
| 1 | 0.1 |
| 2 | 0.2 |
| 3 | 0.30000000000000004 |
| 4 | 0.4 |
| 5 | 0.5 |
| 6 | 0.6 |
| 7 | 0.7 |
| 8 | 0.7999999999999999 |
| 9 | 0.8999999999999999 |
| 10 | 0.9999999999999999 |

The product `0.1 * 10` is exactly `1`, so `0.9999999999999999 === 1` is `false`.

**Time complexity:** O(1) here: ten additions. For n repeated additions it would be O(n), against one multiplication.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Zero matches. Whole numbers always match. Many (but not all) decimal amounts do not.

**Additional test:** `addingMatchesMultiplying(0.25)` returns `true` (also asserted in the code above).

### Solution 34: One Check for Three Inputs

```js
const assert = require('node:assert/strict');

function hasBrokenInput(first, second, third) {
  const sum = first + second + third;
  return Number.isNaN(sum);
}

assert.equal(hasBrokenInput(1, 2, 3), false);
assert.equal(hasBrokenInput(1, NaN, 3), true);
assert.equal(hasBrokenInput(NaN, NaN, NaN), true);
assert.equal(hasBrokenInput(0, 0, 0), false); // edge case: all zero
assert.equal(hasBrokenInput(-5, 5, NaN), true); // additional test: the bad one is last
assert.equal(hasBrokenInput(NaN, 2, 3), true); // the bad one is first
console.log('Solution 34: all tests passed');
```

**Approach:** Any calculation that touches `NaN` produces `NaN`, so the sum is `NaN` exactly when at least one input is. Checking the sum once replaces three separate checks. This works only for the promised inputs: if `Infinity` and `-Infinity` were both present, `Infinity + -Infinity` would produce a `NaN` out of two inputs that are not `NaN`, which is why the constraints exclude infinities.

**Dry run:** the call `hasBrokenInput(1, NaN, 3)`, step by step.

| Step | What happens | `first` | `second` | `third` | Value |
|---|---|---|---|---|---|
| 1 | The call starts. | 1 | `NaN` | 3 | |
| 2 | `first + second` is `1 + NaN`. | 1 | `NaN` | 3 | `NaN` |
| 3 | `... + third` is `NaN + 3`. | 1 | `NaN` | 3 | `NaN` |
| 4 | `Number.isNaN(NaN)` is `true`; `return` hands it back. | 1 | `NaN` | 3 | `true` |

**Time complexity:** O(1). Two additions and one check; for n inputs it would be O(n) additions.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** All-`NaN` inputs give `true`. Ordinary numbers never produce `NaN` when added, so no false alarm appears for finite inputs.

**Additional test:** `hasBrokenInput(-5, 5, NaN)` returns `true` (also asserted in the code above).

### Solution 35: Five Type Names in One Line

```js
const assert = require('node:assert/strict');

function fiveTypeNames() {
  return typeof NaN + ',' + typeof null + ',' + typeof 10n + ',' + typeof Symbol('a') + ',' + typeof undefined;
}

assert.equal(fiveTypeNames(), 'number,object,bigint,symbol,undefined');
assert.equal(typeof fiveTypeNames(), 'string'); // additional test: the result is one string
assert.equal(fiveTypeNames().length, 37); // edge case: 5 names (6+6+6+6+9 letters) plus 4 commas = 37
console.log('Solution 35: all tests passed');
```

**Approach:** `typeof` binds tighter than `+`, so each `typeof value` is worked out first and becomes a string; the `+` signs then join the strings and the commas from left to right. The five answers are the three quirks and two ordinary names: `NaN` gives `'number'`, `null` gives `'object'`, the bigint `10n` gives `'bigint'`, a symbol gives `'symbol'`, and `undefined` gives `'undefined'`.

**Dry run:** the call `fiveTypeNames()`, step by step.

| Step | Piece | Evaluates to | Text so far |
|---|---|---|---|
| 1 | `typeof NaN` | `'number'` | `number` |
| 2 | `+ ',' + typeof null` | `','`, `'object'` | `number,object` |
| 3 | `+ ',' + typeof 10n` | `','`, `'bigint'` | `number,object,bigint` |
| 4 | `+ ',' + typeof Symbol('a')` | `','`, `'symbol'` | `number,object,bigint,symbol` |
| 5 | `+ ',' + typeof undefined` | `','`, `'undefined'` | `number,object,bigint,symbol,undefined` |

The finished string is handed back.

**Time complexity:** O(1). A fixed number of operations on short strings.

**Space complexity:** O(1) auxiliary. The result is a fixed 37-character string.

**Edge cases:** There is no trailing comma. If `typeof` did not bind first, `typeof NaN + ','` would not make sense, which is why parentheses are needed only when you want the type of a whole calculation.

**Additional test:** the result has length `37` (also asserted in the code above).

### Solution 36: What Type Does Plus Give

```js
const assert = require('node:assert/strict');

function typeOfJoined(first, second) {
  const joined = first + second;
  return typeof joined;
}

assert.equal(typeOfJoined(1, 2), 'number');
assert.equal(typeOfJoined('1', '2'), 'string');
assert.equal(typeOfJoined(1n, 2n), 'bigint');
assert.equal(typeOfJoined(0.5, 0.25), 'number'); // additional test: decimals are numbers too
assert.equal(typeOfJoined('', ''), 'string'); // edge case: two empty strings join into an empty string
console.log('Solution 36: all tests passed');
```

**Approach:** Store the sum in a box first, then ask for the box's type. That sidesteps the precedence trap: `typeof first + second` would apply `typeof` to `first` alone and then join the resulting type name with `second`. Writing `typeof (first + second)` works too. The sum's type follows the inputs: numbers add to a number, bigints add to a bigint, and strings join into a string (`'1' + '2'` is `'12'`, not `3`).

**Dry run:** the call `typeOfJoined('1', '2')`, step by step.

| Step | Line | `first` | `second` | `joined` | Handed back |
|---|---|---|---|---|---|
| 1 | call `typeOfJoined('1', '2')` | `'1'` | `'2'` | (none) | |
| 2 | `const joined = first + second;` joins the two strings | `'1'` | `'2'` | `'12'` | |
| 3 | `return typeof joined;` (the type of the string `'12'`) | `'1'` | `'2'` | `'12'` | `'string'` |

**Time complexity:** O(1) for numbers and bigints of fixed size. Joining strings costs time proportional to their lengths.

**Space complexity:** O(1) auxiliary for numbers; O(n) for the joined string, where n is the total length.

**Edge cases:** Two empty strings join into an empty string, which is still a string. The inputs are never of mixed type, because the next lesson explains what happens then.

**Additional test:** `typeOfJoined(0.5, 0.25)` returns `'number'` (also asserted in the code above).

### Solution 37: The Self-Comparison Trick

```js
const assert = require('node:assert/strict');

function differsFromItself(value) {
  return value !== value;
}

assert.equal(differsFromItself(NaN), true);
assert.equal(differsFromItself(5), false);
assert.equal(differsFromItself('NaN'), false);
assert.equal(differsFromItself(undefined), false); // edge case: undefined equals itself
assert.equal(differsFromItself(0 / 0), true); // additional test: a calculated NaN

// The trick agrees with the built-in tool for every kind of input we try.
assert.equal(differsFromItself(null), Number.isNaN(null));
assert.equal(differsFromItself(Infinity), Number.isNaN(Infinity));
assert.equal(differsFromItself(NaN), Number.isNaN(NaN));
assert.equal(differsFromItself('text'), Number.isNaN('text'));
console.log('Solution 37: all tests passed');
```

**Approach:** `===` returns `true` for a value compared with itself, with exactly one exception, `NaN`. So `value !== value` is `true` only for `NaN`. Before `Number.isNaN` existed, programmers used exactly this test. Today the named tool is clearer to read, so prefer `Number.isNaN(value)` in real code; knowing the trick explains *why* `=== NaN` can never work.

**Dry run:** the call `differsFromItself(NaN)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `NaN` | |
| 2 | `value !== value` asks whether `NaN` is different from `NaN`. | `NaN` | |
| 3 | `NaN === NaN` is `false`, so `NaN !== NaN` is `true`. | `NaN` | `true` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `undefined`, `null`, `0`, `Infinity` and text all equal themselves, so the answer is `false` for every one of them.

**Additional test:** `differsFromItself(0 / 0)` returns `true` (also asserted in the code above).

### Solution 38: Largest Safe Amount

```js
const assert = require('node:assert/strict');

function largestSafeAmount(subunitsPerUnit) {
  const wholeUnits = Math.trunc(Number.MAX_SAFE_INTEGER / subunitsPerUnit);
  return wholeUnits;
}

assert.equal(largestSafeAmount(100), 90071992547409);
assert.equal(largestSafeAmount(1), 9007199254740991); // edge case: the limit itself
assert.equal(largestSafeAmount(1000), 9007199254740);

// The answer is safe as subunits, and one more unit is not (checked for two sizes).
assert.equal(Number.isSafeInteger(largestSafeAmount(100) * 100), true);
assert.equal(Number.isSafeInteger((largestSafeAmount(100) + 1) * 100), false); // additional test
assert.equal(Number.isSafeInteger(largestSafeAmount(7) * 7), true);
assert.equal(Number.isSafeInteger((largestSafeAmount(7) + 1) * 7), false);
console.log('Solution 38: all tests passed');
```

**Approach:** The stored count is `units * subunitsPerUnit`, and it must not exceed `Number.MAX_SAFE_INTEGER`. So `units` may be at most the limit divided by `subunitsPerUnit`. That quotient usually has a fraction, and since units are whole, `Math.trunc` keeps the whole part. The two final pairs of tests confirm the meaning: the answer fits, and one more unit does not.

**Dry run:** the call `largestSafeAmount(100)`, step by step.

| Step | What happens | `subunitsPerUnit` | `wholeUnits` |
|---|---|---|---|
| 1 | The call starts. | 100 | (none) |
| 2 | `Number.MAX_SAFE_INTEGER / 100` works out about 90071992547409.9. | 100 | (none) |
| 3 | `Math.trunc` keeps the whole part and the box is filled. | 100 | 90071992547409 |
| 4 | `return wholeUnits;` hands back 90071992547409. | 100 | 90071992547409 |

**Time complexity:** O(1). One division and one truncation.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** With 1 subunit per unit the answer is the safe limit itself. For the allowed range of `subunitsPerUnit`, the answer can be trusted: the quotient's fraction is never so close to a whole number that rounding would push it over.

**Additional test:** `Number.isSafeInteger((largestSafeAmount(100) + 1) * 100)` is `false` (also asserted in the code above).

### Solution 39: Divides Evenly

```js
const assert = require('node:assert/strict');

function dividesEvenly(total, groups) {
  const share = total / groups;
  return Number.isInteger(share);
}

assert.equal(dividesEvenly(12, 4), true);
assert.equal(dividesEvenly(10, 4), false);
assert.equal(dividesEvenly(0, 5), true); // edge case: nothing to share
assert.equal(dividesEvenly(7, 1), true); // additional test: one group always works
assert.equal(dividesEvenly(1000000, 7), false);
assert.equal(dividesEvenly(999999, 3), true);
console.log('Solution 39: all tests passed');
```

**Approach:** If `groups` goes into `total` with nothing left over, then `total / groups` is a whole number; otherwise it has a fraction. `Number.isInteger` tells the two cases apart. This is reliable for the promised range: when the division does not come out even, its fractional part is at least `1 / groups`, which is far bigger than the storage error for numbers this size. For numbers near the safe limit the test could be fooled by rounding, so the constraints keep the inputs small.

**Dry run:** the call `dividesEvenly(10, 4)`, step by step.

| Step | Line | `total` | `groups` | `share` |
|---|---|---|---|---|
| 1 | call `dividesEvenly(10, 4)` | 10 | 4 | (none) |
| 2 | `const share = total / groups;` | 10 | 4 | 2.5 |
| 3 | `return Number.isInteger(share);` (2.5 has a fraction) | 10 | 4 | 2.5 |

The call hands back `false`.

**Time complexity:** O(1). One division and one check.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero is divisible by every positive number. One group always divides evenly.

**Additional test:** `dividesEvenly(7, 1)` returns `true` (also asserted in the code above).

### Solution 40: Discount in Whole Cents

```js
const assert = require('node:assert/strict');

function discountedCents(priceCents, percentOff) {
  const discount = Math.round(priceCents * percentOff / 100);
  return priceCents - discount;
}

assert.equal(discountedCents(1999, 15), 1699);
assert.equal(discountedCents(1000, 10), 900);
assert.equal(discountedCents(999, 50), 499); // 499.5 rounds up to a 500-cent discount
assert.equal(discountedCents(500, 0), 500); // edge case: no discount
assert.equal(discountedCents(500, 100), 0); // edge case: everything free
assert.equal(discountedCents(333, 33), 223); // additional test: 109.89 rounds to 110
console.log('Solution 40: all tests passed');
```

**Approach:** Multiplication goes before division, so `priceCents * percentOff / 100` first multiplies two whole numbers (exact) and then divides by 100. The result may have a fractional part: that is the discount in fractional cents. It is rounded **once**, to the nearest cent, and subtracted from the price, so the final price is a whole number of cents. Rounding once at the end keeps the arithmetic honest; rounding at several stages would let rounding errors add up.

**Dry run:** the call `discountedCents(1999, 15)`, step by step.

| Step | Line | `priceCents` | `percentOff` | `discount` |
|---|---|---|---|---|
| 1 | call `discountedCents(1999, 15)` | 1999 | 15 | (none) |
| 2 | `1999 * 15 / 100` works out 29985 / 100 = 299.85; `Math.round` gives 300 | 1999 | 15 | 300 |
| 3 | `return priceCents - discount;` (1999 - 300) | 1999 | 15 | 300 |

The call hands back 1699.

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A 0 percent discount returns the price; 100 percent returns 0. Half-cent discounts round up (`499.5` becomes `500`).

**Additional test:** `discountedCents(333, 33)` returns `223` (also asserted in the code above).

### Solution 41: Does the Step Survive

```js
const assert = require('node:assert/strict');

function stepSurvives(base, step) {
  const sum = base + step;
  return sum !== base;
}

assert.equal(stepSurvives(1, 0.001), true);
assert.equal(stepSurvives(1, Number.EPSILON / 2), false);
assert.equal(stepSurvives(1e15, 1), true);
assert.equal(stepSurvives(1e16, 1), false);
assert.equal(stepSurvives(9007199254740992, 1), false); // additional test: right at the end of the safe range
assert.equal(stepSurvives(5, 2), true); // edge case: ordinary numbers are fine
assert.equal(stepSurvives(1, Number.EPSILON), true); // the smallest step that shows next to 1
console.log('Solution 41: all tests passed');
```

**Approach:** Add the step and ask whether the result is a different stored value from `base`. Stored numbers are spaced further apart the bigger they are: next to `1` the gap is about `2.2e-16` (`Number.EPSILON`), near `1e15` it is `0.125`, and near `1e16` it is `2`. A step smaller than about half of the local gap is rounded away and the sum equals the base. This is the same effect that makes `Number.MAX_SAFE_INTEGER + 1` and `+ 2` collide, and it is why adding a tiny number to a huge running total can silently do nothing.

**Dry run:** the call `stepSurvives(1e16, 1)`, step by step.

| Step | Line | `base` | `step` | `sum` |
|---|---|---|---|---|
| 1 | call `stepSurvives(1e16, 1)` | 10000000000000000 | 1 | (none) |
| 2 | `const sum = base + step;` (the exact answer 10000000000000001 is not storable, so it rounds back) | 10000000000000000 | 1 | 10000000000000000 |
| 3 | `return sum !== base;` compares equal values | 10000000000000000 | 1 | 10000000000000000 |

The call hands back `false`.

**Time complexity:** O(1). One addition and one comparison.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A step of exactly `Number.EPSILON` is still visible next to `1`, and half of it is not. A zero step never survives.

**Additional test:** `stepSurvives(9007199254740992, 1)` returns `false` (also asserted in the code above).

### Solution 42: Detect Negative Zero

```js
const assert = require('node:assert/strict');

function isNegativeZero(value) {
  return 1 / value === -Infinity;
}

assert.equal(isNegativeZero(-0), true);
assert.equal(isNegativeZero(0), false);
assert.equal(isNegativeZero(-5), false);
assert.equal(isNegativeZero(5), false);
assert.equal(isNegativeZero(Math.round(-0.4)), true); // additional test: a -0 produced by rounding
assert.equal(isNegativeZero(0 * -1), true); // edge case: zero times a negative number
assert.equal(0 === -0, true); // why === cannot be used here
console.log('Solution 42: all tests passed');
```

**Approach:** Strict equality treats `0` and `-0` as the same value, so a different operation is needed. Dividing 1 by a zero gives an infinity whose sign follows the zero's sign: `1 / 0` is `Infinity`, but `1 / -0` is `-Infinity`. Any non-zero whole number gives a small ordinary number (`1 / -5` is `-0.2`), never `-Infinity`. So `1 / value === -Infinity` is `true` only for `-0`. (The promise that the input is a whole number avoids tiny decimals so small that dividing into them also overflows.)

**Dry run:** the call `isNegativeZero(-0)`, step by step.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `-0` | |
| 2 | `1 / value` works out `1 / -0`, which is `-Infinity`. | `-0` | |
| 3 | `-Infinity === -Infinity` is `true`; `return` hands it back. | `-0` | `true` |

**Time complexity:** O(1). One division and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Plain `0` gives `Infinity`, so `false`. Negative whole numbers give small negative decimals, so `false`. `-0` shows up from `Math.round(-0.4)` and from `0 * -1`.

**Additional test:** `isNegativeZero(Math.round(-0.4))` returns `true` (also asserted in the code above).

### Solution 43: Count the Safe Integers

```js
const assert = require('node:assert/strict');

function countSafeIntegers(limit) {
  const negatives = limit;
  const zero = 1n;
  const positives = limit;
  return negatives + zero + positives;
}

assert.equal(countSafeIntegers(1n), 3n);
assert.equal(countSafeIntegers(0n), 1n); // edge case: only zero
assert.equal(countSafeIntegers(9007199254740991n), 18014398509481983n);
assert.equal(countSafeIntegers(2n), 5n); // additional test: -2, -1, 0, 1, 2
assert.equal(typeof countSafeIntegers(5n), 'bigint');
console.log('Solution 43: all tests passed');
```

**Approach:** The whole numbers from `-limit` to `limit` are `limit` negatives, one zero and `limit` positives, so the count is `limit + 1 + limit`. Naming the three parts makes the reasoning visible. With bigints the answer for the real limit is exactly `18014398509481983n`. With ordinary numbers `2 * 9007199254740991 + 1` is past the safe range and prints `18014398509481984`, one too big, the same loss of exactness that the safe limit warns about.

**Dry run:** the call `countSafeIntegers(2n)`, step by step.

| Step | Line | `limit` | `negatives` | `zero` | `positives` |
|---|---|---|---|---|---|
| 1 | call `countSafeIntegers(2n)` | 2n | (none) | (none) | (none) |
| 2 | `const negatives = limit;` (-2 and -1) | 2n | 2n | (none) | (none) |
| 3 | `const zero = 1n;` | 2n | 2n | 1n | (none) |
| 4 | `const positives = limit;` (1 and 2) | 2n | 2n | 1n | 2n |
| 5 | `return negatives + zero + positives;` (2n + 1n + 2n) | 2n | 2n | 1n | 2n |

The call hands back `5n`.

**Time complexity:** O(1) for bigints of fixed size; BigInt addition costs time proportional to the number of digits.

**Space complexity:** O(1) auxiliary, plus the storage of the bigint result.

**Edge cases:** A limit of `0n` leaves only zero, so the count is `1n`. Every number written in the code carries its `n`, otherwise a `TypeError` appears.

**Additional test:** `countSafeIntegers(2n)` returns `5n` (also asserted in the code above).

### Solution 44: Repeated Squaring

```js
const assert = require('node:assert/strict');

function twoToThe64() {
  let power = 2n; // 2 to the power 1
  power = power * power; // 2 to the power 2  = 4
  power = power * power; // 2 to the power 4  = 16
  power = power * power; // 2 to the power 8  = 256
  power = power * power; // 2 to the power 16 = 65536
  power = power * power; // 2 to the power 32 = 4294967296
  power = power * power; // 2 to the power 64
  return power;
}

assert.equal(twoToThe64(), 18446744073709551616n);
assert.equal(twoToThe64() / 2n, 9223372036854775808n); // additional test: 2 to the power 63
assert.equal(typeof twoToThe64(), 'bigint');
assert.equal(twoToThe64() === 18446744073709552000n, false); // edge case: not the rounded printout of a plain number
console.log('Solution 44: all tests passed');
```

**Approach:** Squaring a power of two doubles its exponent, so six squarings reach exponent 64: 1, 2, 4, 8, 16, 32, 64. The one `let` box is refilled each time with the square of its old value (the right side is worked out first). That is 6 multiplications instead of the 63 needed to multiply by 2 repeatedly. The final value is above the safe limit, so bigints are required: as an ordinary number it would print as `18446744073709552000`, with the last digits wrong.

**Dry run:** the call `twoToThe64()`, step by step.

| Step | Line | `power` | Exponent of 2 |
|---|---|---|---|
| 1 | `let power = 2n;` | 2n | 1 |
| 2 | first squaring | 4n | 2 |
| 3 | second squaring | 16n | 4 |
| 4 | third squaring | 256n | 8 |
| 5 | fourth squaring | 65536n | 16 |
| 6 | fifth squaring | 4294967296n | 32 |
| 7 | sixth squaring | 18446744073709551616n | 64 |

The call then hands back the last value.

**Time complexity:** O(1) here (six multiplications). In general, reaching exponent n by repeated squaring takes about log2(n) multiplications instead of n - 1, which is why the idea matters in algorithms.

**Space complexity:** O(1) auxiliary. One box, whose bigint grows to 65 binary digits.

**Edge cases:** Starting the box at a plain `2` instead of `2n` would run without any error but lose digits at the end: the result would print as `18446744073709552000`.

**Additional test:** `twoToThe64() / 2n` equals `9223372036854775808n` (also asserted in the code above).

### Solution 45: Multiply Before Dividing

```js
const assert = require('node:assert/strict');

function percentOfBig(total, percent) {
  const product = total * percent;
  return product / 100n;
}

assert.equal(percentOfBig(250n, 33n), 82n);
assert.equal(percentOfBig(99n, 50n), 49n);
assert.equal(percentOfBig(1000000000000000000000n, 7n), 70000000000000000000n);
assert.equal(percentOfBig(0n, 50n), 0n); // edge case: nothing to take a percentage of
assert.equal(percentOfBig(100n, 100n), 100n); // additional test: a hundred percent
assert.equal((250n / 100n) * 33n, 66n); // dividing first loses the fraction: 2n * 33n
console.log('Solution 45: all tests passed');
```

**Approach:** BigInt division drops the fraction, so every division can throw information away. Multiplying first keeps the full product, and only the final division discards the part that cannot be a whole number. In the example, `250n * 33n` is `8250n` and `8250n / 100n` is `82n`. The other order gives `250n / 100n` is `2n` (dropping the `.5`), and then `2n * 33n` is `66n`, which is wrong by 16. The last assertion records that wrong answer.

**Dry run:** the call `percentOfBig(250n, 33n)`, step by step.

| Step | Line | `total` | `percent` | `product` |
|---|---|---|---|---|
| 1 | call `percentOfBig(250n, 33n)` | 250n | 33n | (none) |
| 2 | `const product = total * percent;` (250n * 33n) | 250n | 33n | 8250n |
| 3 | `return product / 100n;` (8250n / 100n is 82n; the 0.5 is dropped) | 250n | 33n | 8250n |

The call hands back `82n`.

**Time complexity:** O(1) for fixed-size bigints (cost grows with the number of digits).

**Space complexity:** O(1) auxiliary, plus the result's own storage.

**Edge cases:** Zero stays zero. A percent of `100n` returns `total` unchanged. The result is rounded **down**, not to the nearest whole number.

**Additional test:** `percentOfBig(100n, 100n)` returns `100n` (also asserted in the code above).

### Solution 46: Round Each or Round the Total

```js
const assert = require('node:assert/strict');

function roundingGap(first, second, third) {
  const roundedSumCents = Math.round((first + second + third) * 100);
  const eachRoundedCents = Math.round(first * 100) + Math.round(second * 100) + Math.round(third * 100);
  return roundedSumCents - eachRoundedCents;
}

assert.equal(roundingGap(0.333, 0.333, 0.333), 1);
assert.equal(roundingGap(1.25, 2.5, 0.75), 0);
assert.equal(roundingGap(0.126, 0.126, 0.126), -1); // additional test: the gap can go the other way
assert.equal(roundingGap(2, 3, 4), 0); // edge case: whole dollars never differ
assert.equal(roundingGap(0.004, 0.004, 0.004), 1); // each rounds to 0 cents, the sum rounds to 1
console.log('Solution 46: all tests passed');
```

**Approach:** The two totals are computed exactly as the problem describes, each in whole cents so that the final subtraction is exact. Method one adds first, so rounding happens once, on the sum. Method two rounds every price on its own, so up to three small rounding decisions are added together. When many prices carry fractions of a cent, the two can drift apart, which is why a shop must decide on one rule and apply it consistently (and why the rounding step should be done once, at a clearly chosen place).

**Dry run:** the call `roundingGap(0.333, 0.333, 0.333)`, step by step.

| Step | Line | Value |
|---|---|---|
| 1 | `first + second + third` adds the three prices | 0.9990000000000001 |
| 2 | `Math.round(... * 100)`: 99.9 rounds to 100, stored in `roundedSumCents` | 100 |
| 3 | `Math.round(first * 100)`, `Math.round(second * 100)`, `Math.round(third * 100)` are each `Math.round(33.3)`, which is 33 | 33, 33, 33 |
| 4 | the three are added into `eachRoundedCents` | 99 |
| 5 | `return roundedSumCents - eachRoundedCents;` (100 - 99) | 1 |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Prices that are already whole cents give 0. Prices whose fractions round down individually but add up to a whole cent give a positive gap; the reverse gives a negative gap. Exact half-cent values depend on how the decimal is stored, so they are not tested.

**Additional test:** `roundingGap(0.126, 0.126, 0.126)` returns `-1` (also asserted in the code above).

### Solution 47: Round Half Away from Zero

```js
const assert = require('node:assert/strict');

function roundHalfAwayFromZero(value) {
  const size = Math.abs(value);
  const sign = Math.sign(value);
  return sign * Math.round(size);
}

assert.equal(roundHalfAwayFromZero(2.5), 3);
assert.equal(roundHalfAwayFromZero(-2.5), -3);
assert.equal(roundHalfAwayFromZero(-2.4), -2);
assert.equal(roundHalfAwayFromZero(0), 0); // edge case: sign 0 times 0
assert.equal(roundHalfAwayFromZero(-1.5), -2); // additional test
assert.equal(roundHalfAwayFromZero(-7), -7); // whole numbers stay as they are
assert.equal(Math.round(-2.5), -2); // plain Math.round sends the half up, towards +Infinity
console.log('Solution 47: all tests passed');
```

**Approach:** `Math.round` is not symmetric: it rounds half-way values towards the positive side, so `-2.5` becomes `-2` but `2.5` becomes `3`. To make both sides behave alike, work with the **size** of the number (positive, where `Math.round` already does what we want), then put the sign back by multiplying. `Math.sign` supplies `1`, `-1` or `0`; the `0` case gives `0 * 0`, which is `0`.

**Dry run:** the call `roundHalfAwayFromZero(-2.5)`, step by step.

| Step | Line | `value` | `size` | `sign` | Result |
|---|---|---|---|---|---|
| 1 | call with `-2.5` | -2.5 | (none) | (none) | |
| 2 | `const size = Math.abs(value);` | -2.5 | 2.5 | (none) | |
| 3 | `const sign = Math.sign(value);` | -2.5 | 2.5 | -1 | |
| 4 | `Math.round(size)` is 3, and `-1 * 3` is returned | -2.5 | 2.5 | -1 | -3 |

**Time complexity:** O(1). Three tool calls and one multiplication.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Zero returns 0. Whole numbers are unchanged. A tiny negative such as `-0.4` gives `-0` (see Problem 42), which equals `0` when compared with `===`.

**Additional test:** `roundHalfAwayFromZero(-1.5)` returns `-2` (also asserted in the code above).

### Solution 48: Safe Squared Distance

```js
const assert = require('node:assert/strict');

function squaredDistanceIsSafe(dx, dy) {
  const squaredDistance = dx * dx + dy * dy;
  return Number.isSafeInteger(squaredDistance);
}

assert.equal(squaredDistanceIsSafe(3, 4), true);
assert.equal(squaredDistanceIsSafe(94906265, 0), true);
assert.equal(squaredDistanceIsSafe(94906266, 0), false);
assert.equal(squaredDistanceIsSafe(70000000, 70000000), false);
assert.equal(squaredDistanceIsSafe(-3, -4), true); // additional test: negative offsets square to positive
assert.equal(squaredDistanceIsSafe(0, 0), true); // edge case: the same point
assert.equal(squaredDistanceIsSafe(50000000, 50000000), true); // 5e15 is still under the limit
console.log('Solution 48: all tests passed');
```

**Approach:** Multiplication goes before addition, so the sum of the two squares is worked out in one expression, and only that final value is checked. That single check is enough because every part is zero or greater: if one square were past the limit, the sum would be at least as large, so it would fail the check too. (Negative offsets are fine because squaring removes the sign.)

**Dry run:** the call `squaredDistanceIsSafe(70000000, 70000000)`, step by step.

| Step | What happens | `dx` | `dy` | `squaredDistance` |
|---|---|---|---|---|
| 1 | The call starts. | 70000000 | 70000000 | (none) |
| 2 | `dx * dx` is 4.9e15 and `dy * dy` is 4.9e15; their sum is about 9.8e15. | 70000000 | 70000000 | 9.8e15 |
| 3 | `Number.isSafeInteger(9.8e15)` is `false`: the value is past 9007199254740991. | 70000000 | 70000000 | 9.8e15 |

The call hands back `false`.

**Time complexity:** O(1). Two multiplications, one addition and one check.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** The same point gives 0, which is safe. The largest safe single offset is `94906265`: its square `9007199136250225` fits, while `94906266` does not. The constraints keep each square below about `4e16`, so nothing overflows to `Infinity`.

**Additional test:** `squaredDistanceIsSafe(-3, -4)` returns `true` (also asserted in the code above).

### Solution 49: Safe Midpoint

```js
const assert = require('node:assert/strict');

function safeMidpoint(low, high) {
  const distance = high - low;
  const halfDistance = Math.trunc(distance / 2);
  return low + halfDistance;
}

assert.equal(safeMidpoint(0, 10), 5);
assert.equal(safeMidpoint(3, 4), 3);
assert.equal(safeMidpoint(9007199254740989, 9007199254740990), 9007199254740989);
assert.equal(safeMidpoint(5, 5), 5); // edge case: low equals high
assert.equal(safeMidpoint(0, 9007199254740991), 4503599627370495); // additional test: the widest range
assert.equal(Math.trunc((9007199254740989 + 9007199254740990) / 2), 9007199254740990); // the obvious formula returns high here
console.log('Solution 49: all tests passed');
```

**Approach:** The sum `low + high` can pass the safe limit even when both numbers are safe, and then the stored sum is a neighbouring value, which can shift the midpoint by one. The distance `high - low` is never larger than `high`, so it is always safe and exact. Half the distance (rounded down) is how far past `low` the midpoint lies, and `low + halfDistance` stays between `low` and `high`, so every step is exact. Algorithms that run binary search on huge index ranges use this same form.

**Dry run:** the call `safeMidpoint(9007199254740989, 9007199254740990)`, step by step.

| Step | Line | `low` | `high` | `distance` | `halfDistance` |
|---|---|---|---|---|---|
| 1 | call with the two big numbers | 9007199254740989 | 9007199254740990 | (none) | (none) |
| 2 | `const distance = high - low;` | 9007199254740989 | 9007199254740990 | 1 | (none) |
| 3 | `const halfDistance = Math.trunc(distance / 2);` (0.5 becomes 0) | 9007199254740989 | 9007199254740990 | 1 | 0 |
| 4 | `return low + halfDistance;` (9007199254740989 + 0) | 9007199254740989 | 9007199254740990 | 1 | 0 |

The call hands back `9007199254740989`. The obvious formula would store the sum `18014398509481979` as `18014398509481980` and answer `9007199254740990`.

**Time complexity:** O(1). A subtraction, a division, a truncation and an addition.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** When `low` equals `high` the distance is 0 and the midpoint is `low`. Neighbouring numbers give `low`, which is the usual "round down" rule for a midpoint. For the widest range `(0, 9007199254740991)` the answer is `4503599627370495`.

**Additional test:** `safeMidpoint(0, 9007199254740991)` returns `4503599627370495` (also asserted in the code above).

### Solution 50: Type Report Printer

```js
const assert = require('node:assert/strict');

function printTypeReport(first, second) {
  console.log('first: ' + typeof first);
  console.log('second: ' + typeof second);
  return typeof first === typeof second;
}

// Testing helper (treat it as a black box for now): runs fn and returns everything it printed.
function captureLogs(fn) {
  let captured = '';
  const originalLog = console.log;
  console.log = function (text) {
    captured = captured + text + '\n';
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return captured;
}

function runMixed() {
  printTypeReport(1, 'a');
}
function runSame() {
  printTypeReport(2, 3);
}
function runEmpty() {
  printTypeReport(null, undefined);
}

assert.equal(captureLogs(runMixed), 'first: number\nsecond: string\n');
assert.equal(captureLogs(runSame), 'first: number\nsecond: number\n');
assert.equal(captureLogs(runEmpty), 'first: object\nsecond: undefined\n'); // edge case: the null quirk

// The returned boolean (the printing is captured so that only one success line shows).
let lastAnswer;
function runAndKeepAnswer() {
  lastAnswer = printTypeReport(1, 'a');
}
captureLogs(runAndKeepAnswer);
assert.equal(lastAnswer, false);
function runAndKeepSecondAnswer() {
  lastAnswer = printTypeReport(2, 3);
}
captureLogs(runAndKeepSecondAnswer);
assert.equal(lastAnswer, true); // additional test: same types
console.log('Solution 50: all tests passed');
```

**Approach:** Printing and returning are separate jobs. The two `console.log` calls each print one complete line, built by joining a label and the `typeof` name with `+` (`typeof` is worked out first). The last line returns whether the two type names match, so the calling code can use the answer. The test helper replaces `console.log` for a moment, collects what was printed, and puts it back; treat it as a ready-made tool for now.

**Dry run:** the call `printTypeReport(1, 'a')`, step by step.

| Step | Line | `first` | `second` | Printed | Handed back |
|---|---|---|---|---|---|
| 1 | call `printTypeReport(1, 'a')` | 1 | `'a'` | | |
| 2 | `console.log('first: ' + typeof first);` | 1 | `'a'` | `first: number` | |
| 3 | `console.log('second: ' + typeof second);` | 1 | `'a'` | `second: string` | |
| 4 | `return typeof first === typeof second;` (`'number' === 'string'`) | 1 | `'a'` | | `false` |

**Time complexity:** O(1). Two prints and one comparison.

**Space complexity:** O(1) auxiliary. Two short strings are built.

**Edge cases:** `null` prints `object` (the quirk) and `undefined` prints `undefined`. Two values of the same type, even different numbers, return `true`.

**Additional test:** `printTypeReport(2, 3)` prints two `number` lines and returns `true` (also asserted in the code above).
