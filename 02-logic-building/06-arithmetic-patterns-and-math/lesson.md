# Arithmetic Patterns and Basic Mathematical Problem-Solving

> **Phase 2 · Topic 6 of 9 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Pattern Printing](../05-pattern-printing/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Adding the numbers from 1 to 100 takes a loop with 100 trips. A famous story says a schoolboy named Gauss did it in seconds, because he noticed a pattern. The loop and the pattern give the same answer, and the pattern needs one line:

```js
let total = 0;
for (let k = 1; k <= 100; k++) {
  total = total + k;
}
console.log(total);
console.log((100 * 101) / 2);
```

```output
5050
5050
```

Noticing a pattern, turning it into a formula and checking the formula against a plain loop is the habit this topic builds. Where it shows up:

- **Real programs.** A savings balance that grows 5% a year is a geometric pattern, and a rent that rises by a fixed amount each year is an arithmetic one. Pagination (`Math.ceil(items / perPage)`), striped table rows (`index % 2`) and the next track in a circular playlist are remainder arithmetic. Colours such as `#FF8000` are numbers in base 16. Prices need care, because `19.99 * 100` is not exactly 1999.
- **In DSA.** The work of a loop that does 1 step, then 2, then 3, up to n, is `1 + 2 + ... + n`, which is `n(n + 1) / 2`; Phase 4 uses this to explain why such loops cost O(n²). A full binary tree with k levels has `1 + 2 + 4 + ... + 2^(k-1)` nodes, a geometric sum. Binary search halves the range again and again. A hash table picks a slot with `value % tableSize`. Fibonacci is the standard first example of dynamic programming.
- **In interviews.** "Sum 1 to n without a loop", "is this a perfect square", "convert to binary by hand", "the n-th Fibonacci number" and "why is `0.1 + 0.2` not `0.3`" are everyday warm-up questions.

The method here is to **explore with code**: print a table of terms, spot the pattern, write a formula, then test it against the loop for many inputs. An untested formula is only a guess.

## B. Prerequisites

- You can use `%`, `**`, `Math.floor` and the other `Math` functions ([Operators](../../01-javascript-fundamentals/04-operators/lesson.md)), and you know `0.1 + 0.2` is not exactly `0.3` ([Primitive Data Types](../../01-javascript-fundamentals/02-primitive-data-types/lesson.md)).
- You can write `for` and `while` loops and trace them with a table ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)), and write functions with `return` ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- You can use accumulators and "previous value" variables ([Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md)).
- You can peel digits with `% 10` and `Math.floor(n / 10)` and build a number with `value * 10 + digit` ([Number and Digit Manipulation](../03-digit-manipulation/lesson.md)). Number bases reuse both moves.
- You can read `text[index]` and use `padStart` ([Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md)). A few problems use arrays and objects ([Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).

## C. Explanation from zero

### C1. Sequences, terms and series

A **sequence** is a list of numbers made by a rule, in order. Each number is a **term**, and its **position** counts from 1. A **series** is what you get by adding terms together. There are two ways to describe a sequence:

- the **step rule** says how to get the next term from the one before (used inside loops);
- the **position formula** jumps straight to term number `k` without walking there (used for answers in one step).

| Kind | Step rule | Example | Position formula for term `k` |
|---|---|---|---|
| arithmetic | add the same amount `d` | 3, 7, 11, 15 | `first + (k - 1) * d` |
| geometric | multiply by the same amount `r` | 3, 6, 12, 24 | `first * r ** (k - 1)` |
| squares | position times itself | 1, 4, 9, 16 | `k * k` |
| triangular | add one more each time | 1, 3, 6, 10 | `k * (k + 1) / 2` |
| Fibonacci | add the two terms before | 0, 1, 1, 2, 3, 5 | none that is simple; use a loop |

### C2. Arithmetic sequences and Gauss's pairing

Picture a **staircase** where every step is `d` high. You start on the first step. To stand on step number `k` you have made only `k - 1` climbs, because you did not climb to reach the first one. This is the **fence-post** rule: a fence with 5 posts has 4 gaps. It is the source of most off-by-one mistakes in this topic (Mistake 1).

For the sum, write the numbers forwards, and again backwards underneath:

```text
 1   2   3   4   5   6   7   8   9  10
10   9   8   7   6   5   4   3   2   1
11  11  11  11  11  11  11  11  11  11     10 columns of 11 = 110
```

Every column adds to the same number, `first + last`. The grid counts every number twice, so the sum is half of it: `count * (first + last) / 2`. This works for **any** arithmetic sequence, not only 1 to n. The sum of 5, 8, 11, 14, 17 is `5 * (5 + 17) / 2 = 55`.

### C3. Geometric sequences

A sheet of paper folded in half again and again doubles its thickness each time: 1, 2, 4, 8, 16, and so on. Each term is the one before **times** a fixed **ratio** `r`. Growth is slow at first and then explosive. The partial sums of the powers of two reveal a pattern:

| Terms added | 1 | 1+2 | 1+2+4 | 1+2+4+8 | 1+2+...+16 |
|---|---|---|---|---|---|
| Sum | 1 | 3 | 7 | 15 | 31 |

Each sum is one less than the next power of two. The general formula for the sum of `count` terms is `first * (r ** count - 1) / (r - 1)`. It divides by `r - 1`, so it cannot be used when `r` is 1; in that case every term is the same and the sum is `first * count`.

### C4. Squares, triangular numbers and cubes

Arrange dots. Rows of 1, 2, 3 and 4 dots make a **triangle** of 10 dots (ten bowling pins). That is the triangular number `T(4) = 1 + 2 + 3 + 4`. A 4-by-4 grid has 16 dots, and it can be built by adding L-shaped borders of 1, 3, 5 and 7 dots. So the sum of the first `n` odd numbers is `n * n`. Two neighbouring triangles also fit together into a square: `T(4) + T(3) = 10 + 6 = 16`.

| n | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| triangular `T(n)` | 1 | 3 | 6 | 10 | 15 |
| square `n * n` | 1 | 4 | 9 | 16 | 25 |
| sum of first `n` odd numbers | 1 | 4 | 9 | 16 | 25 |
| sum of first `n` squares | 1 | 5 | 14 | 30 | 55 |
| sum of first `n` cubes | 1 | 9 | 36 | 100 | 225 |

Look at the last row: 1, 9, 36, 100, 225 are the squares of 1, 3, 6, 10, 15, the triangular numbers. So `1³ + ... + n³ = T(n) * T(n)`. The sum of the first `n` squares is `n * (n + 1) * (2 * n + 1) / 6`. You do not need a proof to use these, but you do need a **test**: `examples.js` compares each formula with a loop for many `n`.

### C5. Fibonacci with two variables

Each term is the sum of the two before it, starting 0, 1: then 1, 2, 3, 5, 8. Think of a **caterpillar** moving along the number line: the back half is `previous`, the front half is `current`. A move computes `next = previous + current`, then the back foot goes where the front foot was, and the front foot goes to `next`. The order of those three lines matters (Mistake 6). Each trip of the loop moves the pair one place forward, so term `n` needs `n` trips and only two boxes of memory.

### C6. Loop or formula?

A loop from 1 to `n` runs `n` times, so its time is O(n). A **closed form** (a formula that jumps straight to the answer) uses a fixed number of operations, so it is O(1): for `n = 100000`, three operations instead of 100,000 additions. A formula wins when you know one and the numbers stay in the safe integer range (C10). A loop wins when no formula exists (Fibonacci). Best practice: **write the loop first, then the formula, and assert that they agree** for many inputs. The loop is the answer key for the formula.

### C7. Powers, roots and perfect squares

`2 ** 5` is 32, `Math.sqrt(49)` is 7 and `Math.cbrt(27)` is 3 (cube root). A **perfect square** is a whole number that is the square of a whole number (49 = 7 * 7). To test one, take the square root, round it to the nearest whole number, and check whether squaring it gives `n` back:

```js
function isPerfectSquare(n) {
  const root = Math.round(Math.sqrt(n));
  return root * root === n;
}
console.log(isPerfectSquare(49), isPerfectSquare(50));
```

```output
true false
```

Why not `Number.isInteger(Math.sqrt(n))`? Square roots are computed with rounding in the last bits, and for very large `n` a number just below a square can round to a whole root. Squaring the rounded root back **in whole numbers** removes the doubt. Perfect cubes use `Math.cbrt` in the same way.

### C8. Number bases

We count in tens because we have ten fingers. A computer's smallest parts are on or off, so it counts in twos. A **base** is the number of different digits in a counting system, and each place is worth the base times the place to its right. In base 2 (**binary**) the places are 1, 2, 4, 8, 16, 32 and the digits are 0 and 1:

```text
37 = 32 + 4 + 1    ->    places: 32  16   8   4   2   1
                         digits:  1   0   0   1   0   1     so 37 is 100101 in binary
```

**Decimal to binary.** This is the digit-peeling loop with 2 in place of 10. `37 % 2` is the last binary digit (1), and `Math.floor(37 / 2)` drops it (18). Repeat until the number is 0. The digits arrive from the right, so each new digit goes in **front** of the text built so far.

**Binary to decimal.** This is the "calculator display" of Number and Digit Manipulation with 2 in place of 10: for each digit from the left, `value = value * 2 + digit`.

**Hexadecimal** (base 16) has sixteen digits: 0 to 9, then A to F for 10 to 15. One hex digit is exactly four binary digits, which is why colours (`#FF8000`: red 255, green 128, blue 0) are written in hex. To turn a value 0 to 15 into a character, keep a lookup text `'0123456789ABCDEF'` and read `DIGITS[value]`; to go back, `DIGITS.indexOf(character)` gives the value. JavaScript has `number.toString(2)` and `parseInt(text, 2)`; use them as an **answer key** to check your own code, because the point here is to do the conversion by hand.

### C9. Remainders as a clock

On a 12-hour clock, 10 o'clock plus 5 hours is 3 o'clock: `(10 + 5) % 12` is 3. The remainder operator **wraps around**, which is the core of **modular arithmetic**. Four uses follow:

- **Parity:** `n % 2 === 0` for even.
- **Every k-th item:** `index % k === 0`.
- **Cycles:** `k % 7` repeats 0 to 6 for ever, like the days of a week. The last digits of 2, 4, 8, 16, 32, 64, 128, 256 are 2, 4, 8, 6, 2, 4, 8, 6, a cycle of length 4.
- **Keeping numbers small:** you may reduce at **every** step, because `(a * b) % m` equals `((a % m) * (b % m)) % m`, and the same holds for `+`. The last digit of `7` to the power 200 never needs the huge number itself.

One trap: in JavaScript the remainder takes the **sign of the left number**, so `-7 % 3` is `-1`, not 2. A clock never shows a negative hour. The fix is to wrap twice: `((x % m) + m) % m`.

### C10. Rounding and floating-point care

Four functions round in different directions and disagree on negatives:

| `x` | `Math.floor` | `Math.ceil` | `Math.round` | `Math.trunc` |
|---|---|---|---|---|
| 2.5 | 2 | 3 | 3 | 2 |
| -2.5 | -3 | -2 | -2 | -2 |

`floor` goes down, `ceil` goes up, `trunc` cuts the decimals, and `round` goes to the nearest whole number, with ties going **up** toward positive infinity (so -2.5 becomes -2).

Computers store decimals in binary, and most decimals cannot be written exactly in binary, just as 1/3 cannot be written exactly in decimal. So tiny errors appear:

```js
console.log(0.1 + 0.2);
console.log(19.99 * 100);
console.log(Math.round(1.005 * 100) / 100);
```

```output
0.30000000000000004
1998.9999999999998
1
```

Three habits protect you. **Compare with a tolerance**, not `===`: `Math.abs(a - b) < 0.000001`. **Keep money in whole cents** (integers are exact) and convert only for display. **Round once, at the end**, with `Math.round(value * 100) / 100`, accepting that a few ties such as 1.005 (stored a hair below 1.005) land on the lower side.

Whole numbers are exact only up to `Number.MAX_SAFE_INTEGER`, which is 9007199254740991, or 2⁵³ - 1. Beyond it the last digits are lost without any error. `Number.isSafeInteger(x)` tells you whether `x` is still inside the safe range.

## D. Syntax and rules

### D1. The `Math` and `Number` tools in this topic

| Tool | Meaning | Example |
|---|---|---|
| `a ** b` | `a` to the power `b` | `2 ** 10` is `1024` |
| `Math.sqrt(x)`, `Math.cbrt(x)` | square root, cube root | `Math.sqrt(81)` is `9` |
| `Math.floor`, `Math.ceil`, `Math.round`, `Math.trunc` | rounding (see C10) | `Math.ceil(7 / 2)` is `4` |
| `Math.abs(x)` | remove the sign | `Math.abs(-4)` is `4` |
| `Math.log2(x)`, `Math.log10(x)` | how many times you halve, or divide by ten | `Math.log2(8)` is `3` |
| `Number.isInteger(x)` | is it a whole number | `Number.isInteger(2.5)` is `false` |
| `Number.isSafeInteger(x)` | is it a whole number that is still exact | `Number.isSafeInteger(2 ** 53)` is `false` |

### D2. Two operator warnings

`^` is **not** a power. It is a bit operation called XOR, and `2 ^ 3` is `1` (Mistake 2). Write `2 ** 3`. And `a ** b ** c` groups to the right: `2 ** 3 ** 2` is `2 ** 9`, so add parentheses when in doubt.

### D3. Templates

```text
arithmetic term k      first + (k - 1) * d
arithmetic sum         count * (first + last) / 2
1 + 2 + ... + n        n * (n + 1) / 2
geometric term k       first * r ** (k - 1)
geometric sum          first * (r ** count - 1) / (r - 1)        (r is not 1)
Fibonacci step         next = previous + current; previous = current; current = next
to base b              digit = n % b;  text = DIGITS[digit] + text;  n = Math.floor(n / b)
from base b            value = value * b + (value of the next digit)
wrap into 0..m-1       ((x % m) + m) % m
```

### D4. Rules, with reasons

1. **Count from the right place.** Term `k` is `k - 1` steps from the first term (the fence-post rule).
2. **Test every formula against a loop** on small inputs, including 0 and 1.
3. **Multiply first, divide last.** `n * (n + 1)` is always even (one of two neighbours is even), so dividing it by 2 leaves no remainder.
4. **Never test decimals with `===`.** Use a tolerance, or use whole numbers (cents).
5. **Check the safe range** when numbers grow: factorials, Fibonacci terms and powers leave it quickly.
6. **Decide what negatives mean.** Use `((x % m) + m) % m` for a result from 0 to `m - 1`.
7. **Cost.** A loop to `n` is O(n) time with O(1) auxiliary space. A formula is O(1). A base-`b` conversion runs once per digit, about `log_b(n)` times.

## E. Code examples

### Example 1: Four sequences side by side

**Problem in words.** Print the first eight terms of an arithmetic sequence (3, 7, 11...), a geometric one (3, 6, 12...), the squares and the triangular numbers, in a table.

**Plan.** One loop over the position `k`. Inside, apply each position formula from C1.

```js
const first = 3;
const difference = 4;
const ratio = 2;

function cell(value) {
  return String(value).padStart(12);
}

console.log(cell('k') + cell('arithmetic') + cell('geometric') + cell('square') + cell('triangular'));
for (let k = 1; k <= 8; k++) {
  const arithmetic = first + (k - 1) * difference;
  const geometric = first * ratio ** (k - 1);
  const square = k * k;
  const triangular = (k * (k + 1)) / 2;
  console.log(cell(k) + cell(arithmetic) + cell(geometric) + cell(square) + cell(triangular));
}
```

```output
           k  arithmetic   geometric      square  triangular
           1           3           3           1           1
           2           7           6           4           3
           3          11          12           9           6
           4          15          24          16          10
           5          19          48          25          15
           6          23          96          36          21
           7          27         192          49          28
           8          31         384          64          36
```

**Line by line.**

1. `first`, `difference` and `ratio` are the settings of the two sequences. `cell` pads a value to 12 characters so the columns line up.
2. `first + (k - 1) * difference` is the arithmetic formula. For `k = 1` it is `first + 0`.
3. `first * ratio ** (k - 1)` works because `**` runs before `*`. The power is 1 for `k = 1`.
4. `(k * (k + 1)) / 2` is the triangular formula. Read down the last column: each term is the one before plus `k`.

### Example 2: A sum by loop and by formula

**Problem in words.** Show that the loop and Gauss's formula agree, and count the loop's trips.

**Plan.** Write both functions and compare them for four values of `n`.

```js
function sumByLoop(n) {
  let total = 0;
  let trips = 0;
  for (let k = 1; k <= n; k++) {
    total = total + k;
    trips = trips + 1;
  }
  return { total: total, trips: trips };
}

function sumByFormula(n) {
  return (n * (n + 1)) / 2;
}

console.log('n  loop  formula  trips');
for (const n of [10, 100, 1000, 100000]) {
  const loop = sumByLoop(n);
  console.log(n, loop.total, sumByFormula(n), loop.trips);
}
```

```output
n  loop  formula  trips
10 55 55 10
100 5050 5050 100
1000 500500 500500 1000
100000 5000050000 5000050000 100000
```

**Line by line.**

1. `trips` is a counter that grows with the loop, so we can see the cost. `return { total: total, trips: trips }` returns two results in one object.
2. `sumByFormula` has no loop: one multiplication, one addition, one division.
3. `for (const n of [...])` visits four test values. The two sums always match, and `trips` equals `n`: the loop's work grows with `n`, the formula's does not.

### Example 3: Fibonacci iteratively

**Problem in words.** Print the first ten Fibonacci numbers, then write `fibonacciAt(position)` that returns term `position` (with `fibonacciAt(0)` equal to 0).

**Plan.** Two boxes, `previous` and `current`. Move the pair forward once per trip.

```js
let previous = 0;
let current = 1;
const terms = [];
for (let count = 0; count < 10; count++) {
  terms.push(previous);
  const next = previous + current;
  previous = current;
  current = next;
}
console.log(terms.join(', '));

function fibonacciAt(position) {
  let before = 0;
  let now = 1;
  for (let step = 0; step < position; step++) {
    const next = before + now;
    before = now;
    now = next;
  }
  return before;
}

console.log(fibonacciAt(10));
console.log(fibonacciAt(50));
console.log(fibonacciAt(78), Number.isSafeInteger(fibonacciAt(78)));
console.log(fibonacciAt(79), Number.isSafeInteger(fibonacciAt(79)));
```

```output
0, 1, 1, 2, 3, 5, 8, 13, 21, 34
55
12586269025
8944394323791464 true
14472334024676220 false
```

**Line by line.**

1. The first loop saves `previous` into `terms`, then moves the pair: compute `next`, slide `previous` up to `current`, put `next` in `current`. `terms.join(', ')` joins the array into one text.
2. In `fibonacciAt`, after `position` moves, `before` holds term number `position`. With zero moves it is still 0.
3. The last two lines show the limit. Term 78 is exact. Term 79 is really 14472334024676221, but the function prints ...220, and `Number.isSafeInteger` warns about it.

### Example 4: Number bases by hand

**Problem in words.** Write `toBase(number, base)` and `fromBase(text, base)` for bases 2 to 16.

**Plan.** Use the peeling loop with `base` for `toBase`, and the calculator display for `fromBase`.

```js
const DIGITS = '0123456789ABCDEF';

function toBase(number, base) {
  if (number === 0) {
    return '0';
  }
  let text = '';
  while (number > 0) {
    const digit = number % base;
    text = DIGITS[digit] + text;
    number = Math.floor(number / base);
  }
  return text;
}

function fromBase(text, base) {
  let value = 0;
  for (let index = 0; index < text.length; index++) {
    value = value * base + DIGITS.indexOf(text[index]);
  }
  return value;
}

console.log(toBase(37, 2));
console.log(toBase(255, 16));
console.log(toBase(255, 2));
console.log(fromBase('100101', 2));
console.log(fromBase('FF', 16));
console.log(fromBase('7F', 16));
```

```output
100101
FF
11111111
37
255
127
```

**Line by line.**

1. `DIGITS` is the lookup text. The character at position 11 is `'B'`.
2. `if (number === 0) { return '0'; }` handles zero, which would otherwise give an empty text because the loop never runs.
3. `number % base` is the last digit in that base, and `DIGITS[digit]` turns it into a character.
4. `text = DIGITS[digit] + text` puts each new digit in **front**, because the digits arrive from the right.
5. `fromBase` shifts the display one place (`value * base`) and adds the digit's value (`DIGITS.indexOf(...)`) for each character from the left.
6. 255 is `FF` in hex and eight ones in binary: the largest value one byte can hold.

### Example 5: A clock that wraps

**Problem in words.** Add or subtract minutes on a 24-hour clock: `addMinutes(10, 45, 80)` is `'12:05'`, and 50 minutes before 00:20 is `'23:30'`.

**Plan.** Turn the time into minutes since midnight, wrap into 0..1439 with the safe remainder, then split with `Math.floor(... / 60)` and `% 60`.

```js
function addMinutes(hour, minute, extra) {
  const minutesInDay = 24 * 60;
  const total = hour * 60 + minute + extra;
  const wrapped = ((total % minutesInDay) + minutesInDay) % minutesInDay;
  const newHour = Math.floor(wrapped / 60);
  const newMinute = wrapped % 60;
  return String(newHour).padStart(2, '0') + ':' + String(newMinute).padStart(2, '0');
}

console.log(addMinutes(10, 45, 80));
console.log(addMinutes(23, 30, 45));
console.log(addMinutes(0, 20, -50));
```

```output
12:05
00:15
23:30
```

**Line by line.**

1. Everything is converted to one unit (minutes), because adding in one unit is simpler than adding hours and minutes separately.
2. `((total % minutesInDay) + minutesInDay) % minutesInDay` is the safe remainder. For `-30` the plain `%` gives `-30`, adding 1440 gives 1410, and the last `%` leaves it unchanged.
3. `Math.floor(wrapped / 60)` and `wrapped % 60` are the digit-peeling moves with 60 in place of 10. `padStart(2, '0')` writes 5 as `05`.

## F. Manual dry runs

### Dry run 1: `fibonacciAt(6)`

| Step | `before` at the start | `now` at the start | `next` | `before` after | `now` after |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 2 | 1 | 2 |
| 3 | 1 | 2 | 3 | 2 | 3 |
| 4 | 2 | 3 | 5 | 3 | 5 |
| 5 | 3 | 5 | 8 | 5 | 8 |
| 6 | 5 | 8 | 13 | 8 | 13 |

After six moves `before` is 8, so `fibonacciAt(6)` is 8. The `before` column holds the sequence itself.

### Dry run 2: `toBase(37, 2)`

| Check | `number` | `number > 0`? | `digit` | `text` after | `number` after the drop |
|---|---|---|---|---|---|
| 1 | 37 | true | 1 | `'1'` | 18 |
| 2 | 18 | true | 0 | `'01'` | 9 |
| 3 | 9 | true | 1 | `'101'` | 4 |
| 4 | 4 | true | 0 | `'0101'` | 2 |
| 5 | 2 | true | 0 | `'00101'` | 1 |
| 6 | 1 | true | 1 | `'100101'` | 0 |
| 7 | 0 | false | (skipped) | `'100101'` | 0 |

Because each digit is added in front, the last digit produced (1) ends up first: `'100101'`.

### Dry run 3: `fromBase('1011', 2)`

| Step | `index` | character | digit value | `value` after: `value * 2 + digit` |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | `'1'` | 1 | 0 * 2 + 1 = 1 |
| 2 | 1 | `'0'` | 0 | 1 * 2 + 0 = 2 |
| 3 | 2 | `'1'` | 1 | 2 * 2 + 1 = 5 |
| 4 | 3 | `'1'` | 1 | 5 * 2 + 1 = 11 |

The function returns 11. Check by place values: 8 + 0 + 2 + 1 = 11.

## G. Common mistakes

### Mistake 1: Off by one in the term formula

**What you will see.** Every term is one step too far.

```js
function arithmeticTermWrong(first, difference, position) {
  return first + position * difference;
}
console.log(arithmeticTermWrong(3, 4, 1), arithmeticTermWrong(3, 4, 2));
```

```output
7 11
```

**Why.** Position 1 is the first term, which needs **zero** steps. The code takes one.

**Fix.** Use `(position - 1) * difference`. Test the first term (position 1) every time.

### Mistake 2: `^` is not a power

**What you will see.** `2 ^ 3` gives `1`, not `8`.

```js
console.log(2 ^ 3);
console.log(2 ** 3);
```

```output
1
8
```

**Why.** `^` is the bitwise XOR operator: it compares the binary digits of 2 (`10`) and 3 (`11`) and gives `01`.

**Fix.** Write `2 ** 3`, or `Math.pow(2, 3)`.

### Mistake 3: Comparing decimals with `===`

**What you will see.** A true statement reported as false.

```js
console.log(0.1 + 0.2 === 0.3);
console.log(Math.abs(0.1 + 0.2 - 0.3) < 0.000001);
```

```output
false
true
```

**Why.** The sum is stored as `0.30000000000000004`.

**Fix.** Compare with a tolerance (second line), or use whole numbers such as cents.

### Mistake 4: A negative remainder

**What you will see.** A test for odd numbers that fails for negative numbers.

```js
function isOddBroken(n) {
  return n % 2 === 1;
}
console.log(isOddBroken(7), isOddBroken(-7), -7 % 2);
```

```output
true false -1
```

**Why.** The remainder takes the sign of the left number, so `-7 % 2` is `-1`, never `1`.

**Fix.** Ask `n % 2 !== 0`, and for a 0..m-1 result use `((x % m) + m) % m`.

### Mistake 5: Collecting remainders in the wrong order

**What you will see.** A binary text that is the right digits backwards.

```js
function toBinaryWrong(number) {
  let text = '';
  while (number > 0) {
    text = text + (number % 2);
    number = Math.floor(number / 2);
  }
  return text;
}
console.log(toBinaryWrong(37));
```

```output
101001
```

**Why.** The first remainder is the **last** digit. Joining it on the right puts it last in the text and reverses the answer (the correct one is `100101`).

**Fix.** Put each new digit in front: `text = digit + text`.

### Mistake 6: Overwriting a Fibonacci variable too early

**What you will see.** Powers of two instead of Fibonacci numbers.

```js
let previous = 0;
let current = 1;
const terms = [];
for (let count = 0; count < 6; count++) {
  terms.push(previous);
  previous = current;
  current = previous + current;
}
console.log(terms.join(', '));
```

```output
0, 1, 2, 4, 8, 16
```

**Why.** After `previous = current`, the old `previous` is gone, so `previous + current` adds `current` to itself, and each term is double the one before.

**Fix.** Save `const next = previous + current;` first, then move `previous`, then `current` (Example 3).

### Mistake 7: Trusting a number outside the safe range

**What you will see.** An answer that looks fine but is slightly wrong.

```js
console.log(2 ** 53);
console.log(2 ** 53 + 1);
console.log(Number.isSafeInteger(2 ** 53 + 1));
```

```output
9007199254740992
9007199254740992
false
```

**Why.** Past 2⁵³ - 1, JavaScript cannot represent every whole number, so `+ 1` is lost. No error is shown (Example 3 had the same problem with Fibonacci term 79).

**Fix.** Check `Number.isSafeInteger` on results that may grow, or keep inputs small.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Draw a table with `k`, `term` and `total`.

```js
let term = 2;
let total = 0;
for (let k = 1; k <= 5; k++) {
  total = total + term;
  term = term * 3;
}
console.log(total, term);
```

<details>
<summary>Check your answer</summary>

It prints `242 486`.

| `k` | `total` before | `term` before | `total` after | `term` after |
|---|---|---|---|---|
| 1 | 0 | 2 | 2 | 6 |
| 2 | 2 | 6 | 8 | 18 |
| 3 | 8 | 18 | 26 | 54 |
| 4 | 26 | 54 | 80 | 162 |
| 5 | 80 | 162 | 242 | 486 |

The terms 2, 6, 18, 54, 162 are geometric with ratio 3. The formula agrees: `2 * (3 ** 5 - 1) / (3 - 1)` is 242. After the loop `term` is the **next** term, 486, computed but never added.

</details>

### Guided exercise 2: Find and fix the bug

`isOdd(-3)` should be `true`, but this version returns `false`. Fix it.

```js
function isOdd(n) {
  return n % 2 === 1;
}
```

<details>
<summary>Check your answer</summary>

`-3 % 2` is `-1`, which is not `1` (Mistake 4). An odd number leaves a remainder that is **not zero**, whatever its sign:

```js
const assert = require('node:assert/strict');

function isOdd(n) {
  return n % 2 !== 0;
}

assert.equal(isOdd(7), true);
assert.equal(isOdd(-3), true);
assert.equal(isOdd(10), false);
assert.equal(isOdd(0), false);
console.log('isOdd works');
```

```output
isOdd works
```

</details>

### Guided exercise 3: Fill in the template

Complete `doublingsToReach(start, target)`, which returns how many times `start` must be doubled to reach at least `target`. `doublingsToReach(5, 100)` is 5 (5, 10, 20, 40, 80, 160).

```js
function doublingsToReach(start, target) {
  // TODO: double start until it is at least target, counting the doublings
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function doublingsToReach(start, target) {
  let value = start;
  let doublings = 0;
  while (value < target) {
    value = value * 2;
    doublings = doublings + 1;
  }
  return doublings;
}

assert.equal(doublingsToReach(5, 100), 5);
assert.equal(doublingsToReach(1, 1), 0);
assert.equal(doublingsToReach(3, 4), 1);
console.log('doublingsToReach works');
```

```output
doublingsToReach works
```

A loop whose value doubles each trip needs about `log2(target / start)` trips, far fewer than the target. The counter starts at 0 because a `start` that already reaches the target needs no doubling.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with term formulas and simple sums, then cover Fibonacci, perfect squares and cubes, number bases, remainders and rounding, and end with loop-versus-formula comparisons, binary tricks, fast powers and puzzles such as the Josephus problem.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read sections C9 and C10 and do **11 to 20**. In **21 to 30**, write the loop first and the formula second, and assert that they agree. For **31 to 50**, write the plan in plain steps before you code.

## J. Mastery checklist

- [ ] I can find any term of an arithmetic or geometric sequence from its position, without off-by-one errors.
- [ ] I can sum 1 to n, and any arithmetic sequence, with `count * (first + last) / 2`, and say why it works.
- [ ] I can write a loop and a formula for the same sum and assert that they agree.
- [ ] I can generate Fibonacci numbers with two variables and explain why the update order matters.
- [ ] I can test for perfect squares and cubes without being fooled by floating point.
- [ ] I can convert a whole number to binary and hexadecimal by hand, and back, with a trace table.
- [ ] I can use `%` for parity, cycles and wrap-around, and fix negative remainders with `((x % m) + m) % m`.
- [ ] I can predict what `Math.floor`, `Math.ceil`, `Math.round` and `Math.trunc` do to negative numbers.
- [ ] I can compare decimals with a tolerance and keep money in whole cents.
- [ ] I can say when a number leaves the safe integer range and what goes wrong.

## K. Revision

### Recap

A sequence is a list made by a rule, and a series is its sum. Arithmetic sequences add a fixed step, geometric ones multiply by a fixed ratio, and term `k` is `k - 1` steps from the first. Gauss's pairing gives `count * (first + last) / 2`, and similar formulas exist for squares, cubes and geometric sums. A closed form is O(1) where a loop is O(n), but a formula is only a guess until a loop confirms it. Fibonacci needs two variables updated in the right order. Number bases reuse the digit-peeling loop, and the remainder wraps numbers around like a clock. Decimals are stored inexactly: compare with a tolerance, keep money in cents and watch the safe integer limit.

### Rules to remember

- Term `k` is `first + (k - 1) * d` or `first * r ** (k - 1)`. Test position 1 first.
- `1 + 2 + ... + n` is `n * (n + 1) / 2`. Any arithmetic sum is `count * (first + last) / 2`.
- Write the loop, then the formula, then assert that they agree.
- Fibonacci: compute `next`, then move `previous`, then `current`.
- To base `b`: `n % b` is the last digit; put each new digit in **front**. From base `b`: `value * b + digit`.
- `^` is XOR, not a power. Use `**`.
- `-7 % 3` is `-1`. Use `((x % m) + m) % m` to wrap.
- Never compare decimals with `===`. Use a tolerance, or whole cents.
- Whole numbers are exact only up to 9007199254740991 (`Number.isSafeInteger`).

### Self-test

**1.** What is the 10th term of the arithmetic sequence 3, 7, 11, ...?

<details>
<summary>Answer</summary>

`3 + (10 - 1) * 4 = 39`. The 10th term is only 9 steps away from the first.

</details>

**2.** Use Gauss's pairing to sum 5, 8, 11, 14, 17 (five terms).

<details>
<summary>Answer</summary>

`5 * (5 + 17) / 2 = 55`. Check with a loop: 5 + 8 + 11 + 14 + 17 = 55.

</details>

**3.** Write 13 in binary by repeated division.

<details>
<summary>Answer</summary>

The remainders arrive as 1 (13 % 2, leaving 6), 0 (6 % 2, leaving 3), 1 (3 % 2, leaving 1) and 1 (1 % 2, leaving 0). Written with the last remainder first, that is `1101`: 8 + 4 + 0 + 1 = 13.

</details>

**4.** What are `-7 % 3` and `((-7 % 3) + 3) % 3`?

<details>
<summary>Answer</summary>

`-1` and `2`. The plain remainder keeps the sign of `-7`. Adding 3 makes it 2, and the last `% 3` keeps it inside 0 to 2.

</details>

**5.** Why does `Math.round(1.005 * 100) / 100` print `1` instead of `1.01`?

<details>
<summary>Answer</summary>

`1.005` is stored a hair below 1.005, so `1.005 * 100` is `100.49999999999999`, and `Math.round` rounds it down to 100. Work in whole cents instead.

</details>

**Previous:** [Pattern Printing](../05-pattern-printing/lesson.md) · **Next:** [Divisibility, Factors, Primes, GCD and LCM](../07-primes-factors-gcd-lcm/lesson.md)
