# Primitive Data Types

> **Phase 1 · Topic 2 of 14 · Level 0 · Estimated time: 8 hours**
> **Prerequisites:** [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

In the last lesson you met three kinds of value: numbers, strings and booleans. JavaScript has seven basic kinds, called **primitive data types**, and each has rules (and a few surprises) that decide whether a program gives correct answers. Here are six lines that look wrong but are not bugs:

```js
console.log(0.1 + 0.2);
console.log(typeof null);
console.log(10 / 0);
console.log(0 / 0);
console.log(Number.MAX_SAFE_INTEGER + 2);
console.log(typeof undefined);
```

```output
0.30000000000000004
object
Infinity
NaN
9007199254740992
undefined
```

Every line is the language doing what it was designed to do. This lesson explains why.

- **In real programs.** A shop that adds decimal prices and compares the total with `===` can reject correct payments. Order numbers on large websites can exceed JavaScript's exact whole-number limit, which is why their interfaces often send them as text. A missing form field and a deliberately cleared one are different situations, and JavaScript has two values for them. One `NaN` quietly turns every later result into `NaN`.
- **In data structures and algorithms (DSA).** `Infinity` is the standard starting value when you look for the smallest item: every real item beats it. The exact-integer limit decides when sums, products, factorials and Fibonacci numbers go wrong, and `BigInt` is the fix. `null` is how later lessons say "no next item" in lists and trees. A binary-search midpoint made from huge numbers can silently lose digits.
- **In interviews.** "Why is `0.1 + 0.2` not `0.3`?" and "What does `typeof null` return?" are classic warm-up questions.

## B. Prerequisites

- You can tell number, string and boolean literals apart, and you know that quotes change a value's meaning ([Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md), section C1).
- You can create `const` and `let` boxes, and you know that a copy of a value is independent of the original (sections C4 to C7).
- You can use `===` and `!==` to ask a yes-or-no question (section C8).
- You can fill in a practice template, which is a function with a `TODO` body that ends in `return`, and check it with `assert.equal(actual, expected)` (section C9 of that lesson). Nothing about the template changes here.

## C. Explanation from zero

### C1. What "primitive" means

Think of LEGO. A primitive is a single brick: one complete piece with no smaller pieces to reach into, and it cannot be reshaped. To change what you have built, you swap one brick for another. A **primitive value** is a basic, single value that cannot be changed in place. A **type** is the kind of value it is. JavaScript has exactly seven primitive types:

| Type | Plain description | Example literals |
|---|---|---|
| **number** | an amount, whole or decimal | `42`, `3.5`, `-7` |
| **string** | text | `'Maya'`, `''` |
| **boolean** | one of two answers | `true`, `false` |
| **undefined** | "no value has been put here" | `undefined` |
| **null** | "empty, on purpose" | `null` |
| **bigint** | whole numbers of any size | `123n` |
| **symbol** | a guaranteed-unique tag (awareness only) | `Symbol('id')` |

Later lessons build collections out of these bricks. This lesson stays with the single bricks.

One idea to hold on to: **the type belongs to the value, not to the box.** A `let` box that holds a number now may hold text later. Dry run 2 (section F) shows it happening.

### C2. Numbers: one type for whole and decimal

Picture one tape measure. It has no separate "whole-number" version: it measures `7` and `7.5` with the same marks. JavaScript is the same. `7`, `7.5`, `-3` and `0` all have the type **number**, and `7.0` is just another way to write `7`. Two special values live in this type.

**Dividing by zero is not an error.** `10 / 0` evaluates to `Infinity`, a number bigger than every other number. Picture a bucket under a running tap that never overflows: adding a litre changes nothing, so `Infinity + 1` is still `Infinity`. There is also `-Infinity`. `Infinity` is useful on purpose: to find the smallest of some numbers, start your answer at `Infinity` and any real number will beat it.

**Some calculations have no sensible answer.** `0 / 0` asks "what number times zero is zero?", and every number fits. A calculator shows an error; JavaScript gives **`NaN`**, short for "Not a Number". Strangely, `NaN` itself has the type number: it is the number type's way of saying "the calculation failed". Two rules make `NaN` slippery:

- `NaN` is not equal to anything, **not even to itself**. `NaN === NaN` is `false`. So you cannot ask "is this NaN?" with `===`. Use the built-in tool `Number.isNaN(value)`, which answers `true` only for `NaN`.
- `NaN` spreads. Any calculation that touches `NaN` produces `NaN`, so one bad value can poison a long chain of arithmetic (Dry run 3 shows it).

The related tool `Number.isFinite(value)` answers `true` for an ordinary number and `false` for `NaN`, `Infinity`, `-Infinity` and anything that is not a number at all. (The next lesson returns to `NaN` and to where it usually comes from: failed conversions.)

### C3. Decimals and why `0.1 + 0.2` misbehaves

Try writing one third as a decimal: `0.3333...` never ends. If you only have five digits of room you write `0.33333`, and three of those add up to `0.99999`, not `1`. Nobody blames the arithmetic: the number simply does not fit.

A computer has the same trouble. It counts in **binary**, where each position is a `0` or a `1`. In that system `0.5` and `0.25` are tidy, but `0.1` (one tenth) repeats forever, like one third does in decimal. The computer keeps the closest value that fits into its fixed 64 binary slots, a scheme called **floating point** (the decimal point "floats" to wherever it is needed). The stored `0.1` and `0.2` are each a hair off, and their sum shows it: `0.30000000000000004`. This is not a JavaScript flaw: Python, Java, C and spreadsheets behave the same way.

Rules that keep you safe:

1. **Whole numbers, halves, quarters and eighths are exact** (inside the safe range of section C4). Most tenths and hundredths are not.
2. **Never compare calculated decimals with `===`.** `0.1 + 0.2 === 0.3` is `false`.
3. **Count money in whole cents.** `1999` cents is exact; `19.99` dollars may not be.
4. **Round at the end.** `Math.round(x * 100) / 100` scales to hundredths, rounds to a whole number, and scales back.

(Comparison symbols such as `<` and `>` arrive in the operators lesson, so for now compare with `===` and `!==`, after rounding.)

### C4. Whole numbers: the safe range

The 64 binary slots hold a limited number of digits, which has a second consequence. Imagine a ruler with a mark for every whole number up to a point, then a mark only for every second whole number, then every fourth, and so on. A number that falls between marks is moved to the nearest mark. JavaScript's whole numbers behave like that ruler. Every whole number up to **9,007,199,254,740,991** (about nine quadrillion) has its own mark. That limit is `Number.MAX_SAFE_INTEGER`, with `Number.MIN_SAFE_INTEGER` as its negative twin. Whole numbers inside the range are **safe integers**, and `Number.isSafeInteger(value)` tells you whether a value is one.

Past the limit, marks are two apart, so `Number.MAX_SAFE_INTEGER + 1` and `Number.MAX_SAFE_INTEGER + 2` both land on the same mark. There is **no error**; the digits are just quietly wrong. Far beyond that, near `1.8` followed by 308 zeros (`Number.MAX_VALUE`), numbers overflow to `Infinity`.

### C5. BigInt: exact whole numbers of any size

When you need every digit of a huge whole number, JavaScript offers a separate type, **bigint**. Write the digits followed by `n`: `123n`. Its `+`, `-` and `*` are exact however large the numbers grow. Three rules:

- A BigInt has no decimals, so `/` **drops the fraction**: `7n / 2n` is `3n`.
- You **cannot mix** BigInts and ordinary numbers in arithmetic. `1n + 1` is an error; write `1n + 1n`.
- `1n === 1` is `false`, because they are different types. (The next lesson shows how to convert between types on purpose.)

Use numbers for everyday work and BigInt only when exact huge whole numbers matter.

### C6. Strings, booleans, `undefined` and `null`

**Strings** are text between quotes. Their length counts every character, including spaces: the **empty string** `''` has length 0, while `' '` (one space) has length 1. Strings are compared character by character, and capital letters are different characters: `'cat' === 'Cat'` is `false`. This lesson borrows three string tools from the strings lesson: `text.length` (the number of characters), `text.toUpperCase()` and `text.toLowerCase()` (a copy in capitals or small letters). A dot after a value means "ask this value".

**Booleans** have exactly two values, `true` and `false`, in lowercase with no quotes. Every `===` question evaluates to one. The text `'true'` is a string, not a boolean.

**`undefined`** is an empty form field that nobody filled in. JavaScript produces it by itself in three situations: a `let` box declared without a value; a function called with fewer inputs than it has parameters (the missing parameter box holds `undefined`); and a function that never reaches a `return`.

**`null`** is a form field where someone deliberately wrote "N/A". It only appears when a programmer writes it, to say "nothing is meant to be here"; later lessons use it for "no next item". So `undefined` is the language saying "nothing was provided", and `null` is the programmer saying "nothing is intended". They are different values: `null === undefined` is `false`.

### C7. Symbols (awareness only)

Each call `Symbol('label')` makes a brand-new, one-of-a-kind value. Two symbols made with the same label are **not** equal, like two tickets with the same printed word but different serial numbers. Symbols exist so advanced code can create labels that can never clash. You will not need to write them for a long time; just recognise the word `symbol` when `typeof` reports it.

### C8. Primitives cannot be changed in place

A printed bus ticket cannot be edited. To "change" it you print a new ticket and put it in the holder instead. Primitives work the same way. `word.toUpperCase()` does not alter `word`: it **gives back a new string**, and the original stays as it was. To keep the new one you must store it: `word = word.toUpperCase();` replaces the whole value in the box. Numbers are the same: `score + 1` never changes the number 5, and `score = score + 1` swaps a different number into the box. This is the real reason copies were independent in the last lesson. A value that can never change cannot be affected through a copy.

### C9. Asking for the type: `typeof`

`typeof` is an operator that you write in front of a value. It evaluates to a **string** naming the value's type:

| Expression | Evaluates to | Note |
|---|---|---|
| `typeof 42` | `'number'` | whole and decimal alike |
| `typeof 'hi'` | `'string'` | |
| `typeof true` | `'boolean'` | |
| `typeof undefined` | `'undefined'` | |
| `typeof 10n` | `'bigint'` | |
| `typeof Symbol('id')` | `'symbol'` | |
| `typeof NaN` | `'number'` | quirk: `NaN` is a number-type value |
| `typeof null` | `'object'` | quirk: a historic mistake, see below |
| `typeof neverDeclaredName` | `'undefined'` | quirk: no `ReferenceError`, unlike every other use of an undeclared name |
| `typeof makeTotal` | `'function'` | functions are not primitives, but `typeof` has a word for them |

Why does `null` report `'object'`? It was a mistake in the very first version of JavaScript in 1995. Fixing it now would break old websites, so it stays. `'object'` names a family of values you will meet in later lessons; it does **not** mean `null` is one. To test for `null`, write `value === null`.

## D. Syntax and rules

### D1. Writing each literal

| Type | Ways to write it | Rules |
|---|---|---|
| number | `42`, `-7`, `3.14`, `0.5`, `.5` | digits, optional decimal point, optional `-` |
| number (long) | `1e3`, `2.5e-3`, `1_000_000` | `1e3` means 1 times 10 to the power 3 (1000); `2.5e-3` is 0.0025; underscores are ignored and help the eye |
| number (special) | `Infinity`, `-Infinity`, `NaN` | capital first letter, no quotes |
| string | `'text'`, `"text"`, `''` | matching quotes |
| boolean | `true`, `false` | lowercase, no quotes |
| undefined, null | `undefined`, `null` | lowercase, no quotes |
| bigint | `123n`, `-5n` | whole digits then `n`; `1.5n` is a `SyntaxError` |
| symbol | `Symbol('label')` | capital `S`, parentheses, no `new` |

### D2. `typeof`, piece by piece

```text
typeof score === 'number'
```

1. **`typeof`** is a keyword in lowercase, followed by a space and then one value or name.
2. It evaluates to a **string**, always in lowercase: `'number'`, never `'Number'`.
3. **`===`** compares that string with the name you expect. The expected name needs **quotes**. Without them, `typeof score === number` looks for a box called `number` and fails with `ReferenceError: number is not defined`.
4. `typeof` applies to the one value right after it, and it is worked out **before** `+`. So `typeof 5 + 'x'` is `'numberx'`, and `typeof (5 + 5)` is `'number'`. Use parentheses when you mean the type of a whole calculation.

### D3. The built-in tools this lesson borrows

A word, a dot, then a name: `Number.isNaN` means "the tool called `isNaN` from JavaScript's `Number` toolbox". Tools that answer a question or compute something are followed by parentheses holding their inputs.

| Tool | What it does | Example |
|---|---|---|
| `Number.isNaN(x)` | `true` only for `NaN` | `Number.isNaN(0 / 0)` is `true` |
| `Number.isFinite(x)` | `true` for an ordinary number (not `NaN`, `Infinity` or a non-number) | `Number.isFinite(25)` is `true` |
| `Number.isInteger(x)` | `true` for a whole number | `Number.isInteger(7.0)` is `true` |
| `Number.isSafeInteger(x)` | `true` for a whole number inside the safe range | `Number.isSafeInteger(2.5)` is `false` |
| `Number.MAX_SAFE_INTEGER` | the value `9007199254740991` (no parentheses: it is a value) | also `Number.MIN_SAFE_INTEGER`, `Number.MAX_VALUE` |
| `Math.round(x)` | nearest whole number; halves go **up** | `Math.round(2.5)` is `3`, `Math.round(-2.5)` is `-2` |
| `Math.trunc(x)` | drops the decimal part | `Math.trunc(-2.9)` is `-2` |
| `Math.abs(x)` | removes a minus sign | `Math.abs(-4)` is `4` |
| `Math.min(a, b)`, `Math.max(a, b)` | the smaller, the larger | `Math.max(3, 8)` is `8` |
| `text.length` | number of characters | `'cat'.length` is `3` |
| `text.toUpperCase()`, `text.toLowerCase()` | a new copy of the text | `'cat'.toUpperCase()` is `'CAT'` |

A few more (`Math.pow`, `Math.sign`, `Number.EPSILON`) are explained inside the problems that need them. The strings lesson covers many more string tools.

## E. Code examples

Each example states the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are collected in [examples.js](./examples.js).

### Example 1: A tour of the seven types

**Problem in words.** Make one value of each primitive type and ask `typeof` what it thinks of each.

**Plan.** Store each value in a box, then print `typeof` for each box.

```js
const wholeNumber = 42;
const decimalNumber = 3.5;
const greeting = 'Maya';
const isOpen = true;
let nothingYet;
const noValue = null;
const bigCount = 12345678901234567890n;
const uniqueTag = Symbol('ticket');

console.log(typeof wholeNumber);
console.log(typeof decimalNumber);
console.log(typeof greeting);
console.log(typeof isOpen);
console.log(typeof nothingYet);
console.log(typeof noValue);
console.log(typeof bigCount);
console.log(typeof uniqueTag);
```

**Line by line.**

1. `const wholeNumber = 42;` and `const decimalNumber = 3.5;` store two numbers, which will report the same type.
2. `const greeting = 'Maya';` stores a string and `const isOpen = true;` a boolean.
3. `let nothingYet;` creates a box with no value, so it holds `undefined`. (It must be `let`: a `const` needs its value on the same line.)
4. `const noValue = null;` stores `null` on purpose.
5. `const bigCount = 12345678901234567890n;` stores a bigint (digits then `n`), and `const uniqueTag = Symbol('ticket');` a one-of-a-kind symbol.
6. The eight `console.log(typeof ...)` lines print the type name of what each box holds. `null` prints the quirk `object`.

**Verified output.**

```output
number
number
string
boolean
undefined
object
bigint
symbol
```

### Example 2: The special number values

**Problem in words.** Divide by zero, ask what comes out, and check the results with the right tools.

**Plan.** Compute `10 / 0`, `-10 / 0` and `0 / 0`, then test the third with `===` and with `Number.isNaN`.

```js
const shareOfZero = 10 / 0;
const negativeShare = -10 / 0;
const notANumber = 0 / 0;

console.log(shareOfZero);
console.log(negativeShare);
console.log(notANumber);
console.log(typeof notANumber);
console.log(notANumber === notANumber);
console.log(Number.isNaN(notANumber));
console.log(Number.isFinite(shareOfZero));
console.log(Number.isFinite(25));
```

**Line by line.**

1. `10 / 0` evaluates to `Infinity`, and `-10 / 0` to `-Infinity`. No error stops the program. `0 / 0` has no sensible answer, so it gives `NaN`.
2. `typeof notANumber` prints `number`, and `notANumber === notANumber` is `false`: `NaN` is not equal to itself.
3. `Number.isNaN(notANumber)` is the reliable question, and it answers `true`.
4. `Number.isFinite(shareOfZero)` is `false` because infinity is not an ordinary number; `Number.isFinite(25)` is `true`.

**Verified output.**

```output
Infinity
-Infinity
NaN
number
false
true
false
true
```

### Example 3: Decimals and money

**Problem in words.** Show the `0.1 + 0.2` surprise, then handle money safely in two ways: whole cents, and rounding at the end.

**Plan.** Print the surprise, compute a total in cents, then round a decimal sum to hundredths.

```js
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log(0.5 + 0.25);

const priceInCents = 1999;
const quantity = 3;
const totalCents = priceInCents * quantity;
console.log(totalCents);
console.log(totalCents / 100);

const rawTotal = 1.1 + 2.2;
const roundedTotal = Math.round(rawTotal * 100) / 100;
console.log(rawTotal);
console.log(roundedTotal);
console.log(roundedTotal === 3.3);
```

**Line by line.**

1. `0.1 + 0.2` shows the hair-width error, so comparing it with `0.3` gives `false`. `0.5 + 0.25` is exactly `0.75`, because halves and quarters are tidy in binary.
2. `1999 * 3` multiplies whole numbers, so `totalCents` is exactly `5997`. Dividing by 100 only at the very end, to display dollars, gives `59.97`.
3. `1.1 + 2.2` has the same kind of error as before.
4. `Math.round(rawTotal * 100)` gives the whole number `330`, and `/ 100` turns that back into `3.3`, the stored number closest to the price we mean. With the error gone, `roundedTotal === 3.3` is `true`.

**Verified output.**

```output
0.30000000000000004
false
0.75
5997
59.97
3.3000000000000003
3.3
true
```

### Example 4: The safe range and BigInt

**Problem in words.** Show what happens at the edge of exact whole numbers, and how `BigInt` avoids it.

**Plan.** Add 1 and 2 to the biggest safe integer as a number, then do the same with a bigint.

```js
const biggestSafe = Number.MAX_SAFE_INTEGER;
console.log(biggestSafe);
console.log(biggestSafe + 1);
console.log(biggestSafe + 2);
console.log(biggestSafe + 1 === biggestSafe + 2);
console.log(Number.isSafeInteger(biggestSafe));
console.log(Number.isSafeInteger(biggestSafe + 1));

const exactBiggest = 9007199254740991n;
console.log(exactBiggest + 1n);
console.log(exactBiggest + 2n);
console.log(exactBiggest + 1n === exactBiggest + 2n);
console.log(typeof exactBiggest);
```

**Line by line.**

1. `biggestSafe` holds `9007199254740991`. Adding 1 gives `9007199254740992`, still exact.
2. Adding 2 should give `...993`, but that number has no mark on the ruler, so it lands on `...992`. Both sums print the same, so the `===` line prints `true`.
3. `Number.isSafeInteger` says `true` for the limit and `false` one past it: a warning light for exactly this problem.
4. `exactBiggest` is the same value as a bigint. Adding `1n` and `2n` gives `...992n` and `...993n`: different, and correct. The last line confirms the type is `bigint`.

**Verified output.**

```output
9007199254740991
9007199254740992
9007199254740992
true
true
false
9007199254740992n
9007199254740993n
false
bigint
```

### Example 5: Empty values and text that cannot be edited

**Problem in words.** Show the difference between `undefined` and `null`, and show that a string method returns a new string instead of changing the old one.

**Plan.** Print the two empty values, compare them, then make loud copies of a word in two ways.

```js
let missing;
const deliberatelyEmpty = null;
console.log(missing);
console.log(deliberatelyEmpty);
console.log(missing === deliberatelyEmpty);

const word = 'cat';
const loudWord = word.toUpperCase();
console.log(word);
console.log(loudWord);
console.log(word.length);

let label = 'cat';
label = label.toUpperCase();
console.log(label);
```

**Line by line.**

1. `missing` was never given a value, so it holds `undefined`. `deliberatelyEmpty` holds `null` because we wrote it. They print differently, and `missing === deliberatelyEmpty` is `false`.
2. `word.toUpperCase()` makes a **new** string `'CAT'`, which `loudWord` stores. `word` still holds `'cat'`, and `word.length` is `3`.
3. `label = label.toUpperCase();` stores the new text back into the same `let` box. That replaces the whole value; it does not edit the old one.

**Verified output.**

```output
undefined
null
false
cat
CAT
3
CAT
```

## F. Manual dry runs

### Dry run 1: From a decimal price to whole cents

The price `19.99` must become the whole number `1999`.

```js
const price = 19.99;
const scaled = price * 100;
const cents = Math.round(scaled);
console.log(scaled);
console.log(cents);
```

```output
1998.9999999999998
1999
```

| Step | Line that runs | `price` | `scaled` | `cents` |
|---|---|---|---|---|
| 1 | `const price = 19.99;` | 19.99 (stored a hair off) | (none) | (none) |
| 2 | `const scaled = price * 100;` | 19.99 | 1998.9999999999998 | (none) |
| 3 | `const cents = Math.round(scaled);` | 19.99 | 1998.9999999999998 | 1999 |
| 4 | `console.log(scaled);` | 19.99 | 1998.9999999999998 | 1999 |
| 5 | `console.log(cents);` | 19.99 | 1998.9999999999998 | 1999 |

Step 2 shows why you round: the product is a hair below `1999`. `Math.round` moves it to the nearest whole number, and the cents are exact from then on. Using `Math.trunc` here would give `1998`, an error of one cent.

### Dry run 2: The type belongs to the value

```js
let box;
console.log(typeof box);
box = 5;
console.log(typeof box);
box = 'five';
console.log(typeof box);
box = box.length;
console.log(typeof box, box);
```

```output
undefined
number
string
number 4
```

| Step | Line that runs | `box` holds | `typeof box` |
|---|---|---|---|
| 1 | `let box;` | `undefined` | `'undefined'` |
| 2 | `box = 5;` | `5` | `'number'` |
| 3 | `box = 'five';` | `'five'` | `'string'` |
| 4 | `box = box.length;` (right side first: `'five'` has 4 characters) | `4` | `'number'` |

The box never changed kind. Each assignment threw the old value away and stored a new value that carries its own type.

### Dry run 3: `NaN` travels

A price is missing, so a calculation starts from `0 / 0`.

```js
const start = 0 / 0;
const withTax = start * 1.2;
const finalPrice = withTax + 5;
console.log(finalPrice);
console.log(Number.isNaN(finalPrice));
```

```output
NaN
true
```

| Step | Line that runs | `start` | `withTax` | `finalPrice` |
|---|---|---|---|---|
| 1 | `const start = 0 / 0;` | `NaN` | (none) | (none) |
| 2 | `const withTax = start * 1.2;` | `NaN` | `NaN` | (none) |
| 3 | `const finalPrice = withTax + 5;` | `NaN` | `NaN` | `NaN` |

No step raised an error. The first `NaN` flowed through every later line, so checking **once at the end** with `Number.isNaN` is enough to know that something went wrong earlier.

## G. Common mistakes

### Mistake 1: Comparing calculated decimals with `===`

**What you will see:**

```js
const total = 0.1 + 0.2;
console.log(total === 0.3);
```

```output
false
```

**Why.** The stored `0.1` and `0.2` are slightly off (section C3), so their sum is not the stored `0.3`.

**Fix.** Work in whole units (`10 + 20 === 30` cents) or round both sides to the same number of places before comparing: `Math.round(total * 100) === Math.round(0.3 * 100)`.

### Mistake 2: Checking for `NaN` with `===`

**What you will see:** the check never succeeds.

```js
const result = 0 / 0;
console.log(result === NaN);
console.log(Number.isNaN(result));
```

```output
false
true
```

**Why.** `NaN` is not equal to anything, including itself, so `=== NaN` is always `false`.

**Fix.** Ask with `Number.isNaN(result)`.

### Mistake 3: Mixing a BigInt with a number

**What you will see:**

```text
TypeError: Cannot mix BigInt and other types, use explicit conversions
```

**Why.** `5n + 1` adds a bigint to a number, and JavaScript refuses to guess which kind of answer you want.

**Fix.** Keep both sides the same type: `5n + 1n`. (Converting on purpose is in the next lesson.)

### Mistake 4: Expecting `typeof null` to say `'null'`

**What you will see:** `typeof value === 'null'` never succeeds, because `typeof null` is `'object'` (section C9).

**Fix.** Test with `value === null`, not with `typeof`.

### Mistake 5: Throwing away the new string

**What you will see:** no error, and no change.

```js
const word = 'cat';
word.toUpperCase();
console.log(word);
```

```output
cat
```

**Why.** Strings cannot be changed in place, so `toUpperCase()` returns a new string, and here nobody stored it. (Editing one character directly, as in `word[0] = 'b'`, is also silently ignored in an ordinary Node file. `word[0]` means the first character; the strings lesson explains it.)

**Fix.** Keep the result: `const loudWord = word.toUpperCase();`, or `word = word.toUpperCase();` when `word` is a `let` box.

### Mistake 6: Trusting whole numbers beyond the safe range

**What you will see:** a big number that quietly changes.

```js
console.log(9007199254740993);
console.log(9007199254740993n);
```

```output
9007199254740992
9007199254740993n
```

**Why.** The first is a number, so it lands on the nearest mark. The second is a bigint and keeps every digit.

**Fix.** Check with `Number.isSafeInteger`; use `BigInt` when exact huge values matter.

### Mistake 7: Writing the type name wrongly

**What you will see:** the check is always `false`, or an error.

```js
console.log(typeof 5 === 'Number');
console.log(typeof 5 === 'number');
```

```output
false
true
```

**Why.** `typeof` reports lowercase names. `'Number'` with a capital never matches, and `typeof 5 === number` without quotes gives `ReferenceError: number is not defined`.

**Fix.** Lowercase, in quotes: `'number'`, `'string'`, `'boolean'`, `'undefined'`, `'bigint'`, `'symbol'`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the types

What do these six expressions evaluate to? Write all six before you look.

```text
typeof 7.0
typeof '7'
typeof 7n
typeof (3 === 3)
typeof null
typeof NaN
```

<details>
<summary>Check your answer</summary>

`'number'`, `'string'`, `'bigint'`, `'boolean'`, `'object'`, `'number'`.

`7.0` is the same number as `7`. Quotes make `'7'` a string. The `n` makes `7n` a bigint. The question `3 === 3` evaluates to a boolean. `null` is the historic quirk, and `NaN` is a number-type value.

</details>

### Guided exercise 2: Repair the money check

A shop adds a `0.1` coin and a `0.2` coin and checks that the total is `0.3`. The check says `false`. Repair it without changing what is being asked.

```js
const total = 0.1 + 0.2;
console.log(total === 0.3);
```

<details>
<summary>Check your answer</summary>

Count in whole cents. Ten and twenty are exact, so their sum is exact.

```js
const totalCents = 10 + 20;
console.log(totalCents === 30);
```

```output
true
```

Rounding works too: `Math.round(total * 100) === Math.round(0.3 * 100)` compares `30` with `30`.

</details>

### Guided exercise 3: Fill in the template

Complete the function so that it answers `true` for an ordinary number and `false` for `NaN`, `Infinity` and anything that is not a number. Use one built-in tool.

```js
function isUsableNumber(value) {
  // TODO: return true only for an ordinary number
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function isUsableNumber(value) {
  return Number.isFinite(value);
}

assert.equal(isUsableNumber(25), true);
assert.equal(isUsableNumber(NaN), false);
assert.equal(isUsableNumber(Infinity), false);
assert.equal(isUsableNumber('25'), false);
console.log('isUsableNumber works');
```

```output
isUsableNumber works
```

`Number.isFinite` already refuses `NaN`, both infinities and non-numbers such as the text `'25'`, so one call replaces several checks.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with direct uses of one idea (ask for a type, spot a `NaN`, write a bigint) and grow into small puzzles about money in cents, exact limits and signed zero. Each has three hints, a starter template and a full solution at the end of the file.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read sections C2 to C4 and do **11 to 20**. Re-read section G before **21 to 30**. Plan **31 to 50** on paper before you type, and try each without hints first.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can name the seven primitive types and write a literal for each.
- [ ] I can predict what `typeof` reports for a value, including the three quirks (`null`, `NaN`, a name never declared).
- [ ] I can explain why `0.1 + 0.2 !== 0.3`, and give two ways to handle decimals safely.
- [ ] I can say what produces `Infinity` and `NaN`, and how to test for `NaN`.
- [ ] I can explain what `Number.MAX_SAFE_INTEGER` means and what goes wrong beyond it.
- [ ] I can write BigInt literals, predict `7n / 2n`, and explain why `1n + 1` is an error.
- [ ] I can say the difference between `undefined` and `null`, and where each comes from.
- [ ] I can explain why `word.toUpperCase();` on its own changes nothing, and how to keep the result.
- [ ] I can fill in a practice template that uses `typeof`, a `Number` tool or a `Math` tool, and check it with `assert.equal`.

## K. Revision

### Recap

JavaScript has seven **primitive** types, small unchangeable values. The type belongs to the value, and `typeof` reports it as a lowercase string. Numbers include `Infinity` and `NaN`. Decimals are stored approximately and whole numbers are exact only up to `Number.MAX_SAFE_INTEGER`, so count money in cents, round before comparing, and use `BigInt` for exact huge whole numbers. `undefined` means nothing was provided; `null` means nothing is intended.

### Rules to remember

- Seven primitives: number, string, boolean, undefined, null, bigint, symbol. The type belongs to the value, not the box.
- `typeof` gives a lowercase string. `typeof null` is `'object'`; test with `value === null`.
- `NaN !== NaN`: use `Number.isNaN(value)`. One `NaN` spreads. Division by zero gives `Infinity`.
- Never compare calculated decimals with `===`. Count money in cents, and round at the end.
- Whole numbers are exact only inside the safe range (`Number.isSafeInteger`).
- BigInt: `123n`, never mixed with numbers, and `/` drops the fraction.
- `text.toUpperCase()` returns a new string; store it if you want to keep it.

### Self-test

**1.** Why does `0.1 + 0.2 === 0.3` give `false`, and what is a safe way to add prices?

<details>
<summary>Answer</summary>

Tenths cannot be stored exactly in binary, so the stored `0.1` and `0.2` are slightly off, and their sum is `0.30000000000000004`. Add whole cents instead (`10 + 20`), or round the decimal result before comparing: `Math.round(total * 100) / 100`.

</details>

**2.** What do `typeof null`, `typeof NaN` and `typeof undefined` evaluate to? How would you test for `null` correctly?

<details>
<summary>Answer</summary>

`'object'`, `'number'` and `'undefined'`. The `'object'` for `null` is a historic quirk, so test with `value === null`.

</details>

**3.** What does `Number.MAX_SAFE_INTEGER + 1 === Number.MAX_SAFE_INTEGER + 2` give, and what would you use for exact big whole numbers?

<details>
<summary>Answer</summary>

It gives `true`, because past the safe limit the number type cannot store every whole number, so both sums land on the same stored value (`9007199254740992`). Use `BigInt`, for example `9007199254740991n + 2n`, which is exactly `9007199254740993n`.

</details>

**4.** What is the difference between `undefined` and `null`, and what does `null === undefined` give?

<details>
<summary>Answer</summary>

`undefined` is what JavaScript supplies when nothing was provided (an unfilled `let` box, a missing input, no `return`). `null` is written on purpose to say "nothing here". They are different values, so `null === undefined` is `false`.

</details>

**5.** After `let word = 'cat'; word.toUpperCase();` what does `word` hold, and why?

<details>
<summary>Answer</summary>

It still holds `'cat'`. Strings cannot be changed in place; `toUpperCase()` returned a new string `'CAT'`, which was thrown away because nothing stored it. `word = word.toUpperCase();` would store it.

</details>

**Previous:** [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md) · **Next:** [Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md)
