# Number and Digit Manipulation

> **Phase 2 · Topic 3 of 9 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

To a person, `4705` is four digits: 4, 7, 0 and 5. To the computer it is **one** value in one box. Many real tasks need the digits one at a time: showing only the last four digits of a card, adding up the digits of an ID, checking whether a number reads the same backwards. The computer cannot "look at the second digit" directly, so you take the number apart with two small arithmetic tools. Here is the whole idea in three lines:

```js
const n = 4705;
console.log(n % 10);
console.log(Math.floor(n / 10));
```

```output
5
470
```

`n % 10` is the last digit (5). `Math.floor(n / 10)` is the number with its last digit removed (470). Repeat the two moves and every digit comes out, one at a time.

Where this shows up:

- **Real programs.** Check digits on bank cards, barcodes and book numbers (ISBN) are computed from the digits of the number. A receipt shows `•••• 4242`, the last four digits. Splitting 3725 seconds into minutes and seconds uses the same two moves with 60 instead of 10: `Math.floor(3725 / 60)` is 62 minutes and `3725 % 60` is 5 seconds. Prices in cents become dollars and cents the same way, with 100.
- **In DSA and interviews.** "Reverse an integer", "palindrome number", "happy number", "add digits" and "add two numbers column by column with a carry" are classic questions. Converting to binary or hexadecimal uses the same loop with 2 or 16 in place of 10 (a later topic). Big-number arithmetic works one digit at a time.
- **In complexity.** A digit loop runs once per **digit**, not once per unit of value. A number near one billion has only 10 digits, so the loop runs about 10 times, not a billion. The digit count of `n` grows like `log10(n)`; Phase 4 calls this logarithmic time. This is the first topic where the work grows far more slowly than the input.
- **In debugging habits.** Zero and negative numbers are where digit loops break. This topic trains you to ask "what happens for 0, and for -5?" before you trust a function.

Every loop here is explained with a **trace table** with columns for `n` and `digit`, built the same way as in [Loops](../../01-javascript-fundamentals/07-loops/lesson.md): one row per check of the condition.

## B. Prerequisites

- You can use `%` (remainder), `/` (division), `Math.floor` and `**` ([Operators](../../01-javascript-fundamentals/04-operators/lesson.md)).
- You can write `while` and `do...while` loops and trace them one row per check ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)).
- You can write a function that takes parameters and `return`s a value ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- You can use counters, accumulators, flags and best-so-far variables, and know why their starting values matter ([Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md)).
- You can hand-trace code with a table ([Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md)).
- A few problems use an array (a list in square brackets, with `push` to add at the end) ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).

## C. Explanation from zero

### C1. A number is a row of digits

Each digit sits in a **place**, and each place is worth ten times the place to its right. Read `4705` from the right:

| Place | thousands | hundreds | tens | ones |
|---|---|---|---|---|
| Digit | 4 | 7 | 0 | 5 |
| Worth | 4 x 1000 | 7 x 100 | 0 x 10 | 5 x 1 |

So `4705 = 4000 + 700 + 0 + 5`. This is **base ten**, or decimal, because the places go up by factors of ten.

Think of a **train of four carriages** with the ones carriage at the back. The computer keeps the whole train as one block. To work with the carriages you need two moves: **read the last carriage**, and **unhook the last carriage** so that the rest of the train is left.

### C2. The two moves

**Move 1: read the last digit with `n % 10`.** The `%` operator gives the **remainder** after dividing. `4705 / 10` is 470 with 5 left over, so `4705 % 10` is 5. The remainder after dividing by 10 is always the ones digit, because every other place is a whole number of tens.

**Move 2: drop the last digit with `Math.floor(n / 10)`.** Ordinary division gives `4705 / 10 = 470.5`. `Math.floor` rounds **down** to a whole number, which throws away the `.5` and leaves 470, the train without its last carriage.

Walk one number all the way down:

| `n` | `n % 10` (read) | `Math.floor(n / 10)` (drop) |
|---|---|---|
| 4705 | 5 | 470 |
| 470 | 0 | 47 |
| 47 | 7 | 4 |
| 4 | 4 | 0 |
| 0 | 0 | 0 |

When only one digit is left, dropping it gives `0`. A number that has reached `0` has no digits left. That is the stopping signal.

### C3. The digit-peeling loop

Put the two moves in a loop. Read the digit **first**, use it, then drop it:

```text
while n is greater than 0:
    digit = n % 10             // 1. read the last digit
    ... use the digit ...      // 2. count it, add it, compare it, build with it
    n = Math.floor(n / 10)     // 3. drop it
```

Digits arrive **from the right**, the opposite of reading order. The loop runs exactly once per digit. Its trace table follows the loops convention (one row per check; the last row is the check that fails):

| Check | `n` | `n > 0`? | `digit` | `n` after the drop |
|---|---|---|---|---|
| 1 | 4705 | true | 5 | 470 |
| 2 | 470 | true | 0 | 47 |
| 3 | 47 | true | 7 | 4 |
| 4 | 4 | true | 4 | 0 |
| 5 | 0 | false | (body skipped) | 0 |

Four digits, four trips, five checks. Step 2 is the only part that changes from problem to problem.

### C4. What to do with each digit

Each recipe is an accumulator from the previous topic, now fed with digits:

| Goal | Before the loop | In the body, using `digit` |
|---|---|---|
| count the digits | `count = 0` | `count = count + 1` |
| sum of digits | `total = 0` | `total = total + digit` |
| product of digits | `product = 1` | `product = product * digit` |
| largest digit | `largest = 0` | `if (digit > largest) { largest = digit; }` |
| smallest digit | `smallest = 9` | `if (digit < smallest) { smallest = digit; }` |
| count digits with a property | `count = 0` | `if (digit % 2 === 0) { count = count + 1; }` |
| reverse the number | `reversed = 0` | `reversed = reversed * 10 + digit` |
| rebuild in the same order | `built = 0`, `place = 1` | `built = built + digit * place`, then `place = place * 10` |

### C5. Building a number from digits

Picture a **calculator**. Press 4, then 7, then 0, then 5, and the display shows 4, then 47, then 470, then 4705. Each press does `display = display * 10 + digit`: shift everything one place left, then put the new digit in the ones place.

Now feed the calculator the digits in the order the peeling loop produces them: 5, then 0, then 7, then 4. The display shows 5, 50, 507, 5074. The number came out **reversed**. That is the whole reverse algorithm: peel a digit, press it into the display, repeat.

To rebuild a number in the **same** order while peeling from the right, give each digit its place instead: the first digit read goes to the ones place (`digit * 1`), the next to the tens (`digit * 10`), and so on. A `place` box that starts at 1 and is multiplied by 10 on every trip does the counting. Keeping only some of the digits, or changing one, uses this.

### C6. Zero and negative numbers

These are the two special cases, and they break digit loops more often than anything else.

**Zero.** The number `0` has one digit, the digit 0. But `while (n > 0)` fails on its first check, so the body runs **zero** times. For "count the digits" that gives 0, which is wrong. Two cures: a `do...while` (the body runs once before the first check), or an `if (n === 0)` line at the top that returns the answer directly. Other recipes may be fine: the digit sum of 0 is 0 anyway. The product is not: the loop leaves it at its starting value 1, but the product of the digits of 0 is 0.

**Negative numbers.** In JavaScript the remainder takes the **sign of the left number**, and `Math.floor` rounds toward minus infinity:

```js
console.log(-123 % 10);
console.log(Math.floor(-123 / 10));
console.log(Math.trunc(-123 / 10));
console.log(Math.abs(-123) % 10);
```

```output
-3
-13
-12
3
```

`-123 % 10` is `-3`, not 3. `Math.floor(-12.3)` is `-13`, not `-12`. `Math.trunc` cuts the decimals off (giving `-12`), and `Math.abs` returns the number without its minus sign. The rule for this topic: **decide what the sign means for the problem, then take `Math.abs(n)` once at the top** and use the non-negative tools. The digits of -123 are 1, 2, 3.

### C7. Digit positions

Counting positions **from the right** is free: use a `position` counter that starts at 1 (the ones digit) and goes up by 1 on each trip. Counting **from the left** needs more. Either count the digits first and work out the distance, or build a **place value**: start with `place = 1` and multiply by 10 until `place * 10` would be larger than `n`. Then `Math.floor(n / place)` is the leftmost digit. Several problems use both.

### C8. The string shortcut, and why we do not use it here

`String(4705)` gives the text `'4705'`, and then `text.length` and `text[0]` are ready-made. It is fine in a quick script, and a few clearly labelled problems let you compare. Here we use arithmetic because:

- The same two moves work in every number base, and the "carry" idea of addition is built from them.
- Interviewers often say "without converting to a string".
- It needs no extra memory. The text version creates a new string of `d` characters.
- A character is **text**, not a number. `'5' + 3` is `'53'`, not 8 (Mistake 6).

### C9. Size limits

These tools are for **whole numbers**. For `12.5`, `12.5 % 10` is `2.5`, which is not a digit. JavaScript holds whole numbers exactly only up to `Number.MAX_SAFE_INTEGER`, which is `9007199254740991` (sixteen digits). Reversing a big number can leave that range, so the constraints in the problems keep inputs small.

## D. Syntax and rules

### D1. `%` piece by piece

```text
n % 10
```

`n` is the number, `%` is the remainder operator, and `10` is what we divide by. For `n >= 0` the result is always between 0 and 9. `7 % 10` is 7 (ten goes into 7 zero times, with 7 left), `10 % 10` is 0, and `0 % 10` is 0.

### D2. `Math.floor(n / 10)` piece by piece

```text
Math.floor(n / 10)
```

`n / 10` is ordinary division, so it can have decimals. `Math.floor( ... )` rounds the result **down**. For `n >= 0` this equals "n with the last digit removed", and for a single digit it is 0. (`Math.trunc` does the same job for non-negative numbers, but `Math.floor` is the usual choice.)

### D3. Three loop shapes

```js
// 1. while: a body that runs zero times for n = 0 (right for sums, wrong for counting digits)
while (n > 0) {
  const digit = n % 10;
  n = Math.floor(n / 10);
}

// 2. do...while: the body runs at least once, so 0 counts as one digit
do {
  const digit = n % 10;
  n = Math.floor(n / 10);
} while (n > 0);

// 3. for: the update is the drop
for (let rest = n; rest > 0; rest = Math.floor(rest / 10)) {
  const digit = rest % 10;
}
```

### D4. Rules, with reasons

1. **Read the digit before you drop it.** After the drop, the digit is gone (Mistake 4).
2. **Create accumulators before the loop**, and choose a starting value that means "nothing collected yet" (Mistake 7).
3. **A parameter is a private copy of the value.** `n = Math.floor(n / 10)` inside a function does not change the caller's variable. But if you still need the original after the loop (for a palindrome check, for example), save it first: `const original = n;` (Mistake 5).
4. **Handle zero and negatives on purpose.** Write down what the function should return for `0` and for `-5` before you code.
5. **A digit is a number from 0 to 9.** Do not turn it into text unless the problem says so.
6. **Cost.** For a number `n` with `d` digits the loop runs `d` times, about `log10(n) + 1`. Time is O(d), which is O(log n). Auxiliary space is O(1): a few boxes, whatever the size of `n`.

## E. Code examples

### Example 1: Print the digits of a number

**Problem in words.** Show every digit of 4705 together with the value of `n` it came from.

**Plan.** Peel with the three-step template. Step 2 is a `console.log`.

```js
let n = 4705;
while (n > 0) {
  const digit = n % 10;
  console.log('n is', n, 'digit is', digit);
  n = Math.floor(n / 10);
}
console.log('finished, n is', n);
```

```output
n is 4705 digit is 5
n is 470 digit is 0
n is 47 digit is 7
n is 4 digit is 4
finished, n is 0
```

**Line by line.**

1. `let n = 4705;` is the number to take apart. It is `let` because the loop will change it.
2. `while (n > 0) {` keeps going while digits remain.
3. `const digit = n % 10;` reads the last digit into a fresh box on every trip.
4. `console.log(...)` is step 2 of the template, the "use the digit" step.
5. `n = Math.floor(n / 10);` drops the last digit. Without this line the loop would never end.
6. The last `console.log` runs after the loop and shows that `n` has become 0.

### Example 2: Count and sum the digits

**Problem in words.** Write `countDigits` and `sumOfDigits` for whole numbers, and make `countDigits(0)` correct.

**Plan.** Both peel the digits. `countDigits` needs a `do...while` so that 0 counts as one digit. `sumOfDigits` is already right for 0, so a plain `while` is fine.

```js
function countDigits(n) {
  let count = 0;
  do {
    count = count + 1;
    n = Math.floor(n / 10);
  } while (n > 0);
  return count;
}

function sumOfDigits(n) {
  let total = 0;
  while (n > 0) {
    total = total + (n % 10);
    n = Math.floor(n / 10);
  }
  return total;
}

console.log('4705:', countDigits(4705), sumOfDigits(4705));
console.log('7:', countDigits(7), sumOfDigits(7));
console.log('0:', countDigits(0), sumOfDigits(0));
```

```output
4705: 4 16
7: 1 7
0: 1 0
```

**Line by line.**

1. `let count = 0;` starts the counter before the loop.
2. `do {` runs the body first and asks afterwards, so even `n = 0` counts one digit.
3. `count = count + 1;` counts the digit being looked at. `countDigits` never needs the digit itself, only the fact that one exists.
4. `} while (n > 0);` checks after the drop. Note the semicolon.
5. In `sumOfDigits`, `total + (n % 10)` adds the digit just read. The parentheses make the reading clear.
6. For `0`, `sumOfDigits` skips the loop and returns the starting value 0, which is correct.

### Example 3: Reverse a number

**Problem in words.** Return the digits of a whole number in the opposite order as a number: 4705 becomes 5074.

**Plan.** The calculator idea from C5: peel a digit, then `reversed = reversed * 10 + digit`.

```js
function reverseNumber(n) {
  let reversed = 0;
  while (n > 0) {
    const digit = n % 10;
    reversed = reversed * 10 + digit;
    n = Math.floor(n / 10);
  }
  return reversed;
}

console.log(reverseNumber(4705));
console.log(reverseNumber(1200));
```

```output
5074
21
```

**Line by line.**

1. `let reversed = 0;` is the calculator display, which starts at 0.
2. `const digit = n % 10;` reads the digit pressed next.
3. `reversed = reversed * 10 + digit;` shifts the display one place left and adds the digit.
4. `n = Math.floor(n / 10);` drops the digit that was just used.
5. `1200` gives `21`: the digits arrive as 0, 0, 2, 1, so the display is 0, 0, 2, 21. A number cannot keep leading zeros, so they vanish. This is not a bug; it is what numbers do. Dry run 2 shows it.

### Example 4: Negative numbers

**Problem in words.** The digit sum of `-305` should be 8, the same as for `305`.

**Plan.** Take `Math.abs` once at the top, then use the usual loop on the non-negative copy.

```js
function sumOfDigitsOfInteger(n) {
  let remaining = Math.abs(n);
  let total = 0;
  while (remaining > 0) {
    total = total + (remaining % 10);
    remaining = Math.floor(remaining / 10);
  }
  return total;
}

console.log(sumOfDigitsOfInteger(-305));
console.log(sumOfDigitsOfInteger(305));
console.log(sumOfDigitsOfInteger(0));
```

```output
8
8
0
```

**Line by line.**

1. `Math.abs(n)` turns `-305` into `305`, and leaves `305` and `0` unchanged.
2. The loop now only ever sees a non-negative number, so `%` and `Math.floor` behave as in C2.
3. The working copy is named `remaining` here. It makes clear that `n` itself is not being used up.

### Example 5: Keep the original

**Problem in words.** A **Harshad number** is divisible by the sum of its own digits. 18 is one (1 + 8 = 9, and 18 is 2 times 9). Write `isHarshadNumber(n)` for `n >= 1`.

**Plan.** Peel the digits to get the sum, but the final test needs the **original** `n`, which the loop destroys. Save it first.

```js
function isHarshadNumber(n) {
  if (n < 1) {
    return false;
  }
  const original = n;
  let digitSum = 0;
  while (n > 0) {
    digitSum = digitSum + (n % 10);
    n = Math.floor(n / 10);
  }
  return original % digitSum === 0;
}

console.log(isHarshadNumber(18));
console.log(isHarshadNumber(19));
console.log(isHarshadNumber(0));
```

```output
true
false
false
```

**Line by line.**

1. `if (n < 1) { return false; }` is a guard. For `n = 0` the digit sum would be 0, and `0 % 0` is `NaN`, so we answer before dividing.
2. `const original = n;` freezes the starting value in a box the loop will not touch.
3. The loop adds up the digits. By the end `n` is 0, but `original` still holds 18.
4. `original % digitSum === 0` asks whether the digit sum divides the number: `18 % 9` is 0, `19 % 10` is 9.

## F. Manual dry runs

### Dry run 1: `countDigits` with `do...while`

A `do...while` checks **after** the body, so each row below is one trip. Start with `countDigits(305)`:

| Trip | `n` at the start | `count` after | `n` after the drop | `n > 0`? |
|---|---|---|---|---|
| 1 | 305 | 1 | 30 | true |
| 2 | 30 | 2 | 3 | true |
| 3 | 3 | 3 | 0 | false |

The function returns 3. Now `countDigits(0)`:

| Trip | `n` at the start | `count` after | `n` after the drop | `n > 0`? |
|---|---|---|---|---|
| 1 | 0 | 1 | 0 | false |

The body ran once before the first check, so the answer is 1. A plain `while (n > 0)` would have skipped the body and returned 0.

### Dry run 2: `reverseNumber(1200)`

| Check | `n` | `n > 0`? | `digit` | `reversed` after | `n` after the drop |
|---|---|---|---|---|---|
| 1 | 1200 | true | 0 | 0 * 10 + 0 = 0 | 120 |
| 2 | 120 | true | 0 | 0 * 10 + 0 = 0 | 12 |
| 3 | 12 | true | 2 | 0 * 10 + 2 = 2 | 1 |
| 4 | 1 | true | 1 | 2 * 10 + 1 = 21 | 0 |
| 5 | 0 | false | (skipped) | 21 | 0 |

The two trailing zeros arrive first, when `reversed` is still 0, and `0 * 10 + 0` stays 0. They leave no trace, so the answer is 21, not 0021.

### Dry run 3: `sumOfDigitsOfInteger(-305)`

| Step | `remaining` | `remaining > 0`? | digit | `total` after |
|---|---|---|---|---|
| start | `Math.abs(-305) = 305` | | | 0 |
| check 1 | 305 | true | 5 | 5 |
| check 2 | 30 | true | 0 | 5 |
| check 3 | 3 | true | 3 | 8 |
| check 4 | 0 | false | (skipped) | 8 |

The sign was removed once, before the loop. The function returns 8.

## G. Common mistakes

### Mistake 1: Forgetting `Math.floor`

**What you will see.** Strange decimal "digits". This loop is stopped after four trips on purpose, because without `Math.floor` it keeps going for hundreds of trips:

```js
let n = 4705;
let trips = 0;
while (n > 0 && trips < 4) {
  console.log(n % 10);
  n = n / 10;
  trips = trips + 1;
}
```

```output
5
0.5
7.049999999999997
4.705
```

**Why.** `n / 10` keeps the decimals, so `n` becomes 470.5, then 47.05, and the remainders are decimals too.

**Fix.** Always wrap the division: `n = Math.floor(n / 10);`.

### Mistake 2: Zero has no digits (when it should have one)

**What you will see.** `0` is reported as having 0 digits.

```js
function countDigitsLoop(n) {
  let count = 0;
  while (n > 0) {
    count = count + 1;
    n = Math.floor(n / 10);
  }
  return count;
}
console.log(countDigitsLoop(0));
```

```output
0
```

**Why.** `0 > 0` is `false`, so the body never runs.

**Fix.** Use a `do...while`, or return early: `if (n === 0) { return 1; }`.

### Mistake 3: Negative numbers

**What you will see.** Either a wrong answer or a program that never finishes. `while (n > 0)` skips every negative number, so `countDigitsLoop(-482)` returns 0. Changing the condition to `n !== 0` is worse. Floor rounds toward minus infinity, so `n` goes on like this and never reaches 0:

```text
n: -482 -> -49 -> -5 -> -1 -> -1 -> -1 -> -1 ...
```

**Why.** `Math.floor(-0.1)` is `-1`, not 0. Once `n` is `-1`, the drop gives `-1` again for ever.

**Fix.** Take `Math.abs(n)` once at the top (Example 4), and keep the condition `> 0`.

### Mistake 4: Dropping the digit before reading it

**What you will see.** A total that is too small.

```js
function sumWrongOrder(n) {
  let total = 0;
  while (n > 0) {
    n = Math.floor(n / 10);
    total = total + (n % 10);
  }
  return total;
}
console.log(sumWrongOrder(4705));
```

```output
11
```

**Why.** The drop happens first, so the last digit (5) is never read, and the digit read on the final trip is the leftover 0. Trace it: the digits read are 0, 7, 4, and then 0, which makes 11 instead of 16.

**Fix.** Always read, use, then drop.

### Mistake 5: Comparing with a number the loop destroyed

**What you will see.** A palindrome check that says `false` for `121`.

```js
function isPalindromeBroken(n) {
  let reversed = 0;
  while (n > 0) {
    reversed = reversed * 10 + (n % 10);
    n = Math.floor(n / 10);
  }
  return reversed === n;
}
console.log(isPalindromeBroken(121));
```

```output
false
```

**Why.** When the loop ends, `n` is 0. The function compares 121 with 0.

**Fix.** Save `const original = n;` before the loop and compare with `original`.

### Mistake 6: Treating digits as text

**What you will see.** A "sum" that is a long text, such as `04705`.

```js
const text = String(4705);
let total = 0;
for (let index = 0; index < text.length; index++) {
  total = total + text[index];
}
console.log(total);
```

```output
04705
```

**Why.** `text[index]` is a character, not a number. `0 + '4'` joins instead of adding, giving `'04'`, and so on.

**Fix.** Convert each character: `total = total + Number(text[index]);`. With the arithmetic method there are no characters, so the mistake cannot happen.

### Mistake 7: A wrong starting value

**What you will see.** A smallest digit that is always 0.

```js
function smallestDigitWrong(n) {
  let smallest = 0;
  while (n > 0) {
    const digit = n % 10;
    if (digit < smallest) {
      smallest = digit;
    }
    n = Math.floor(n / 10);
  }
  return smallest;
}
console.log(smallestDigitWrong(4705));
```

```output
0
```

**Why.** No digit is below 0, so `smallest` never changes and the function always returns 0. A "smallest so far" box must start **above** every possible digit.

**Fix.** Start at `9`. The same rule appears for the product: it starts at `1`, never `0`.

## H. Guided exercises

Try each exercise on paper first, with a trace table, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Draw the table first.

```js
let n = 9051;
let total = 0;
while (n > 0) {
  const digit = n % 10;
  if (digit % 2 === 1) {
    total = total + digit;
  }
  n = Math.floor(n / 10);
}
console.log(total);
```

<details>
<summary>Check your answer</summary>

It prints `15`.

| Check | `n` | `digit` | odd? | `total` after |
|---|---|---|---|---|
| 1 | 9051 | 1 | yes | 1 |
| 2 | 905 | 5 | yes | 6 |
| 3 | 90 | 0 | no | 6 |
| 4 | 9 | 9 | yes | 15 |
| 5 | 0 | (loop ends) | | 15 |

Only the odd digits 1, 5 and 9 are added.

</details>

### Guided exercise 2: Find and fix the bug

`digitCount(0)` should return 1, but it returns 0. Fix it.

```text
function digitCount(n) {
  let count = 0;
  while (n > 0) {
    count = count + 1;
    n = Math.floor(n / 10);
  }
  return count;
}
```

<details>
<summary>Check your answer</summary>

A `while` checks before the first trip, and `0 > 0` is false (Mistake 2). A `do...while` runs the body once first:

```js
const assert = require('node:assert/strict');

function digitCount(n) {
  let count = 0;
  do {
    count = count + 1;
    n = Math.floor(n / 10);
  } while (n > 0);
  return count;
}

assert.equal(digitCount(0), 1);
assert.equal(digitCount(7), 1);
assert.equal(digitCount(4705), 4);
console.log('digitCount works');
```

```output
digitCount works
```

</details>

### Guided exercise 3: Fill in the template

Complete the function so that `sumBigDigits(8362)` returns `14` (8 + 6, the digits greater than 4).

```js
function sumBigDigits(n) {
  // TODO: add up only the digits that are greater than 4, and return the total
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function sumBigDigits(n) {
  let total = 0;
  while (n > 0) {
    const digit = n % 10;
    if (digit > 4) {
      total = total + digit;
    }
    n = Math.floor(n / 10);
  }
  return total;
}

assert.equal(sumBigDigits(8362), 14);
assert.equal(sumBigDigits(1234), 0);
assert.equal(sumBigDigits(0), 0);
console.log('sumBigDigits works');
```

```output
sumBigDigits works
```

The total starts at 0 before the loop. For `n = 0` the loop is skipped, and 0 is the right answer. Template: read the digit, test it, add it if it passes, drop it.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with the two moves on their own (the last digit, dropping a digit), grow into counting, summing, reversing and comparing digits, move to zero, negatives, positions and building numbers, and finish with classic puzzles such as palindromes, Armstrong numbers, the digital root, a barcode check and the next bigger number made from the same digits. A handful of clearly labelled problems compare the arithmetic way with the string shortcut.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a trace table of `n` and `digit` before you code anything in **21 to 30**. For **31 to 50**, write the plan in plain steps first and attempt each problem before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can read the last digit with `% 10` and drop it with `Math.floor(n / 10)`, and say why each works.
- [ ] I can write the digit-peeling loop from memory, with the read, use and drop steps in the right order.
- [ ] I can draw a trace table with columns for `n` and `digit` for any digit loop.
- [ ] I can count, sum, multiply, reverse, and find the largest and smallest digit, with correct starting values.
- [ ] I can say what a digit function should return for `0`, and make `do...while` or an early return deliver it.
- [ ] I can explain why `-123 % 10` is `-3` and `Math.floor(-123 / 10)` is `-13`, and handle negatives with `Math.abs`.
- [ ] I can build a number from digits with `value * 10 + digit` and with a place value.
- [ ] I can save the original number before a loop that uses it up.
- [ ] I can find the digit at a position counted from the right, and from the left.
- [ ] I can state the time and space cost of a digit loop and say what `n` and `d` mean.

## K. Revision

### Recap

A number is a row of digits, and two moves take it apart: `n % 10` reads the last digit and `Math.floor(n / 10)` drops it. A `while (n > 0)` loop peels the digits from right to left, once per digit, so its cost is about `log10(n)` trips. Inside the loop, the usual accumulators count, add, compare or build with each digit. Building a number from digits uses `value * 10 + digit`, which is why peeling then building gives the reverse. Zero needs special care (it has one digit), and negative numbers need `Math.abs` first. A trace table of `n` and `digit` shows exactly what the loop does.

### Rules to remember

- Read the digit, use it, then drop it, in that order.
- `n % 10` is the last digit; `Math.floor(n / 10)` is the rest. Never leave out the `Math.floor`.
- Digits arrive from right to left. Peel-then-build reverses a number.
- `0` has one digit but `while (n > 0)` runs zero times: use `do...while` or an early return.
- For negatives, take `Math.abs(n)` once at the top.
- Save `original` if you need the number after the loop.
- Starting values: count `0`, sum `0`, product `1`, largest `0`, smallest `9`.
- Cost: O(d) time, where `d` is the digit count (about `log10(n) + 1`), and O(1) auxiliary space.

### Self-test

**1.** What do `4705 % 10` and `Math.floor(4705 / 10)` give?

<details>
<summary>Answer</summary>

`5` and `470`. The remainder after dividing by 10 is the ones digit, and `Math.floor` throws away the decimal part of `470.5`.

</details>

**2.** How many times does the body of `while (n > 0)` run for `n = 90`, and for `n = 0`?

<details>
<summary>Answer</summary>

Twice for 90 (the digits 0 and 9), and zero times for 0, because `0 > 0` is false on the first check.

</details>

**3.** What does `reverseNumber(3050)` return, and why?

<details>
<summary>Answer</summary>

`503`. The digits arrive as 0, 5, 0, 3, so `reversed` becomes 0, 5, 50, 503. The leading zero of the answer disappears because numbers have no leading zeros.

</details>

**4.** What is `-57 % 10`, and how should a digit function treat `-57`?

<details>
<summary>Answer</summary>

`-7`, because the remainder keeps the sign of the left number. Use `Math.abs(-57)`, which gives 57, once at the top, then peel as usual.

</details>

**5.** A function runs a loop that uses `n` up, then compares its result with `n`. What goes wrong, and what is the fix?

<details>
<summary>Answer</summary>

After the loop `n` is 0, so the comparison is against 0, not the original number. Save `const original = n;` before the loop and compare with `original`.

</details>

**Previous:** [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md) · **Next:** [Counting and Basic Frequency Problems](../04-counting-problems/lesson.md)
