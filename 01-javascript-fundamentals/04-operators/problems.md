# Operators: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 0**
> **Prerequisites:** [Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Use `+ - * / % **` and explain each result, including how a **quotient** and a **remainder** rebuild the original number.
- Turn a division into a whole number with `Math.floor`, `Math.trunc` or `Math.ceil`, and pick the right one for negative numbers.
- Use `%` for even or odd, last digit, divisibility and **wrap-around**, including going backwards past zero.
- Update boxes with `+=`, `*=` and `++`, and say what `n++` and `++n` evaluate to.
- Write range checks with comparisons and `&&`, and avoid the chained-comparison trap.
- Combine conditions with `&&`, `||` and `!`, negate a condition correctly, and use **short-circuiting** as a guard.
- Choose between `||` and `??` for default values, and use `??=`.
- Evaluate an expression by hand using precedence and associativity, and fix bugs that raise no error.
- Apply operator arithmetic to DSA-style index problems: grid cells, heap positions, circular positions, and counting without loops.

## The concept in brief

An **operator** takes values (its **operands**) and produces a new value. Arithmetic operators give numbers (`/` is exact, so whole-number division needs `Math.floor`, and `%` gives the leftover). Comparison operators give booleans. `&&`, `||` and `??` combine values and stop early once the answer is known. Assignment operators (`+=`, `++`) update a box. When several operators share an expression, **precedence** decides who goes first, **associativity** breaks ties, and parentheses override both. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
+  -  *  /  %  **         arithmetic; % is the remainder, ** is power
Math.floor(x)  Math.trunc(x)  Math.ceil(x)  Math.round(x)     rounding tools
Math.abs(x)  Math.min(a, b)  Math.max(a, b)                   helpers
<  >  <=  >=  ===  !==    comparisons; each evaluates to true or false
!  &&  ||  ??            not, and, or, "only if null or undefined"
x += 3   x *= 2   x++   ++x   x ??= 0         update the box x
```

Precedence, first to last: `( )`, then `++ --`, then `! -x` (unary), then `**` (right to left), then `* / %`, then `+ -`, then `< <= > >=`, then `=== !==`, then `&&`, then `|| ??`, then assignment.

**The practice template** (a function with a `TODO` body that you finish with `return`, checked with `assert.equal`) is explained in [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md), section C9. These problems use only numbers, text and booleans, so no `if`, loops, arrays or objects appear yet: the operators do all the work. Test inputs use whole numbers, halves and quarters, which a computer stores exactly.

## Worked examples

### Worked Example 1: Swap the Digits

**Restate the task.** A two-digit number such as `47` is given. Return the number with its two digits swapped (`74`).

**Inputs and output.** Input: `number`, a whole number from 10 to 99. Output: the swapped number (for `90` that is `9`, because `09` is just `9`).

**Solve it by hand first.** `47` is 4 tens and 7 units. Swapped, it is 7 tens and 4 units: `7 * 10 + 4 = 74`. So I need two pieces of the number: the tens digit, and the units digit. The lesson's remainder tricks give both: `Math.floor(47 / 10)` is 4, and `47 % 10` is 7.

**Plan in pseudocode.**

```text
tens  = whole number of tens in number
units = what is left over after the tens
return units * 10 + tens
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function swapDigits(number) {
  const tens = Math.floor(number / 10);
  const units = number % 10;
  return units * 10 + tens;
}

assert.equal(swapDigits(47), 74);
assert.equal(swapDigits(90), 9);
assert.equal(swapDigits(11), 11);
console.log('swapDigits(47) is', swapDigits(47));
```

```output
swapDigits(47) is 74
```

**Trace of the first call.**

| Step | Line | `number` | `tens` | `units` | Handed back |
|---|---|---|---|---|---|
| 1 | call `swapDigits(47)` | 47 | (none) | (none) | |
| 2 | `const tens = Math.floor(number / 10);` (4.7 rounded down) | 47 | 4 | (none) | |
| 3 | `const units = number % 10;` | 47 | 4 | 7 | |
| 4 | `return units * 10 + tens;` (`*` first: 70, then 74) | 47 | 4 | 7 | 74 |

The three tests cover a normal number, a units digit of 0 (the answer has "lost" a digit) and equal digits.

### Worked Example 2: Free Entry Day

**Restate the task.** A museum gives free entry to children under 5 and to visitors aged 65 or more. Students are also free, but only when it is not a holiday. Return `true` when the visitor enters free.

**Inputs and output.** `age` (a whole number), `isStudent` and `isHoliday` (booleans). Output: a boolean.

**Solve it by hand first.** There are three separate ways to qualify, and any one is enough, so they are joined with `||`. The third way needs two things at once, so it uses `&&` with a `!`:

```text
isYoungChild         age < 5
isSenior             age >= 65
isStudentDiscountDay isStudent AND NOT isHoliday
free                 isYoungChild OR isSenior OR isStudentDiscountDay
```

Naming each piece lets the final line read like the rule. Grouping matters. Compare the intended rule with a version whose parentheses are in the wrong place, for a 70-year-old on a holiday:

```js
const age = 70;
const isStudent = false;
const isHoliday = true;
console.log('intended:', age < 5 || age >= 65 || (isStudent && !isHoliday));
console.log('wrong grouping:', (age < 5 || age >= 65 || isStudent) && !isHoliday);
```

```output
intended: true
wrong grouping: false
```

The wrong version makes the holiday rule apply to everyone, so the senior is refused.

**Code and test.**

```js
const assert = require('node:assert/strict');

function getsFreeEntry(age, isStudent, isHoliday) {
  const isYoungChild = age < 5;
  const isSenior = age >= 65;
  const isStudentDiscountDay = isStudent && !isHoliday;
  return isYoungChild || isSenior || isStudentDiscountDay;
}

assert.equal(getsFreeEntry(4, false, false), true);
assert.equal(getsFreeEntry(70, false, true), true);
assert.equal(getsFreeEntry(20, true, false), true);
assert.equal(getsFreeEntry(20, true, true), false);
assert.equal(getsFreeEntry(30, false, false), false);
console.log('getsFreeEntry works');
```

```output
getsFreeEntry works
```

**Trace of `getsFreeEntry(20, true, true)`.**

| Step | Line | `isYoungChild` | `isSenior` | `isStudentDiscountDay` | Handed back |
|---|---|---|---|---|---|
| 1 | `age < 5` is `20 < 5` | false | (none) | (none) | |
| 2 | `age >= 65` is `20 >= 65` | false | false | (none) | |
| 3 | `isStudent && !isHoliday` is `true && false` | false | false | false | |
| 4 | `false \|\| false \|\| false` | false | false | false | false |

Test every combination that matters: one test per way to qualify, and one that fails every way.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D2 (the precedence table) and G.
2. **Do the problems in order.** Problems 01 to 10 teach one operator each; later problems combine them.
3. **For every problem:** read the description and work the example out **by hand**, copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top and one `assert.equal(...)` line per example, write your code between the braces, run `node problem-01.js`, and read any error from the top.
4. **Stuck?** Open **Hint 1** only, then **Hint 2**. Hint 3 gives the idea, never the finished code. Open a solution only after a passing version or an honest attempt.
5. **Test the boundaries.** For every comparison, test the exact edge (`18` for `>= 18`) and one value on each side. Many bugs here raise no error and only show up at a boundary.
6. **Predict first.** Problems 17, 22 and 33 ask you to write down a prediction before you run anything. A wrong prediction is the lesson.
7. **Tick the Practice status boxes** as you go.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Cube It | Beginner | power operator `**` |
| 2 | Cookies Left Over | Beginner | remainder `%` |
| 3 | Boxes That Fill Up | Beginner | whole-number division with `Math.floor` |
| 4 | Chop Off the Decimals | Beginner | `Math.trunc` on a negative number |
| 5 | Next in Line | Beginner | the `++` operator |
| 6 | Old Enough | Beginner | inclusive comparison `>=` |
| 7 | The Opposite | Beginner | `!` (not) |
| 8 | Both Must Be True | Beginner | `&&` (and) |
| 9 | Either One Will Do | Beginner | `\|\|` (or) with two full questions |
| 10 | Number Machine | Beginner | compound assignment `**=`, `+=`, `%=`, `*=` |
| 11 | Average With Parentheses | Beginner | precedence, parentheses |
| 12 | Even or Not | Beginner | `% 2 === 0` |
| 13 | Last Digit | Beginner | `% 10` |
| 14 | Drop the Last Digit | Beginner | `Math.floor(n / 10)` |
| 15 | Guest Fallback | Beginner | `\|\|` as a default |
| 16 | Zero Is a Real Volume | Beginner | `??` as a default |
| 17 | Old Value, New Value | Beginner | postfix `x++` value |
| 18 | Fix the Range Check | Beginner | chained comparison bug |
| 19 | Fix the Bang | Beginner | `!` binds to the nearest value |
| 20 | Triangle Inequality | Beginner | arithmetic before comparison, three `&&` |
| 21 | Which Plus Is It | Basic | `+` joins text, left to right |
| 22 | Odd With Negatives | Basic | remainder keeps the left sign |
| 23 | Hours on a 24-Hour Clock | Basic | forward wrap-around |
| 24 | Percent Done | Basic | `Math.round` and left-to-right `/ *` |
| 25 | Pages Needed | Basic | rounding up a division |
| 26 | Leap Year | Basic | `%`, `&&`, `\|\|` and parentheses |
| 27 | Night Shift | Basic | a range that wraps midnight needs `\|\|` |
| 28 | Numbers Hiding in Text | Basic | convert, then compare |
| 29 | Parenthesise the Mix | Basic | `??` mixed with `\|\|` |
| 30 | Fill Only the Blanks | Basic | `??=` |
| 31 | Days Before | Intermediate | backward wrap-around |
| 32 | The Middle of Three | Intermediate | `Math.min` and `Math.max` with arithmetic |
| 33 | Two Increments in One Line | Intermediate | evaluation order of `x++` and `++x` |
| 34 | Close Enough | Intermediate | comparing decimals with a tolerance |
| 35 | Exactly One | Intermediate | exclusive or with `!==` |
| 36 | Closing Time | Intermediate | negating a condition |
| 37 | Guarded Average | Intermediate | short-circuit guard |
| 38 | Right-to-Left Powers | Intermediate | associativity of `**` |
| 39 | Quotient and Remainder | Intermediate | `Math.trunc` with `%` on negatives |
| 40 | Eighth Power in Three Steps | Intermediate | fewer multiplications |
| 41 | Grid Cell Location | Medium | row and column from a flat index |
| 42 | Heap Family | Medium | parent and child index formulas |
| 43 | Fewest Coins | Medium | greedy chain of `Math.floor` and `%` |
| 44 | Clock After Minutes | Medium | mixed units with wrap-around |
| 45 | Multiples in a Range | Medium | counting with `Math.floor` differences |
| 46 | Sum of Multiples | Medium | closed-form sums and overlap |
| 47 | Fizz-Buzz Without an if | Medium | `&&` and `\|\|` returning values |
| 48 | Duration as Text | Medium | splitting into days, hours, minutes, seconds |
| 49 | Real Calendar Date | Medium | many conditions with named booleans |
| 50 | Fair Shares | Medium | spreading a remainder |

## Problems

### Problem 01: Cube It

- **Difficulty:** Beginner
- **Concepts:** power operator `**`
- **Problem description:** A cube has the same length on every edge, so its volume is the edge length multiplied by itself three times. JavaScript has an operator for repeated multiplication: `**` means "to the power of", so `2 ** 3` is `2 * 2 * 2`, which is `8`. Fill in `cubeVolume` so that it returns the volume of a cube with the given edge length.
- **Input:** `side`, the edge length (a number).
- **Output:** `side` raised to the power 3.
- **Constraints:** `side >= 0`. Tests use whole numbers and halves.
- **Example:**

  ```text
  Input:  cubeVolume(3)
  Output: 27
  Input:  cubeVolume(0.5)
  Output: 0.125
  Input:  cubeVolume(0)
  Output: 0
  ```

- **Explanation:** `3 ** 3` is `3 * 3 * 3 = 27`. For `0.5` the three halves multiply to one eighth, `0.125`.
- **Hints:**
  - **Hint 1:** The volume needs the edge length used three times.
  - **Hint 2:** The power operator is written with two stars, `**`.
  - **Hint 3:** After `return`, write the input name, then `**`, then the exponent 3.
- **Starter code:**

  ```js
  function cubeVolume(side) {
    // TODO: return side raised to the power 3
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Cookies Left Over

- **Difficulty:** Beginner
- **Concepts:** remainder `%`
- **Problem description:** A teacher shares cookies equally among children and hands out only **whole** cookies. Whatever cannot be shared evenly stays in the tin. The remainder operator `%` gives exactly that leftover: `17 % 5` is `2` because five children get 3 cookies each (15 cookies) and 2 remain. Fill in `cookiesLeftOver` so that it returns how many cookies stay in the tin.
- **Input:** `cookies`, the number of cookies, and `children`, the number of children.
- **Output:** the number of cookies left after each child gets the same whole number.
- **Constraints:** `cookies >= 0` (whole number), `children >= 1`.
- **Example:**

  ```text
  Input:  cookiesLeftOver(17, 5)
  Output: 2
  Input:  cookiesLeftOver(20, 5)
  Output: 0
  Input:  cookiesLeftOver(3, 5)
  Output: 3
  ```

- **Explanation:** 17 cookies: 3 each uses 15, leaving 2. 20 cookies share perfectly, leaving 0. With only 3 cookies for 5 children nobody gets a whole cookie, so all 3 stay.
- **Hints:**
  - **Hint 1:** Do the sharing by hand for `17` and `5`. What is left?
  - **Hint 2:** The leftover operator is `%`, with the number being shared on its left.
  - **Hint 3:** `return` the first input, `%`, then the second input.
- **Starter code:**

  ```js
  function cookiesLeftOver(cookies, children) {
    // TODO: return the cookies that cannot be shared evenly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Boxes That Fill Up

- **Difficulty:** Beginner
- **Concepts:** `/`, `Math.floor`
- **Problem description:** A factory packs items into boxes that hold a fixed number each. Only completely full boxes are sent out. `47 / 12` is about `3.92`, which is not a number of boxes. To keep only the whole boxes, round the division **down** with `Math.floor(...)`, which evaluates to the largest whole number that is not above its input. Fill in `fullBoxes` so that it returns how many full boxes can be made.
- **Input:** `items`, the number of items, and `boxCapacity`, how many fit in one box.
- **Output:** the number of completely full boxes.
- **Constraints:** `items >= 0` (whole number), `boxCapacity >= 1`.
- **Example:**

  ```text
  Input:  fullBoxes(47, 12)
  Output: 3
  Input:  fullBoxes(11, 12)
  Output: 0
  Input:  fullBoxes(24, 12)
  Output: 2
  ```

- **Explanation:** 47 items make 3 full boxes (36 items) with 11 left over. 11 items cannot fill even one box. 24 items fill exactly 2 boxes.
- **Hints:**
  - **Hint 1:** What number do you get from `47 / 12`? Which whole number do you want from it?
  - **Hint 2:** `Math.floor(x)` rounds `x` down to a whole number.
  - **Hint 3:** Put the division, in parentheses, inside `Math.floor( ... )` after `return`.
- **Starter code:**

  ```js
  function fullBoxes(items, boxCapacity) {
    // TODO: return the number of completely full boxes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Chop Off the Decimals

- **Difficulty:** Beginner
- **Concepts:** `Math.trunc`, negative numbers
- **Problem description:** Sometimes you want only the whole part of a number and want the decimals thrown away, whatever the sign. `Math.trunc(x)` does exactly that: it "truncates", moving toward zero. It differs from `Math.floor` for negative numbers: `Math.floor(-3.7)` is `-4`, but `Math.trunc(-3.7)` is `-3`. Fill in `wholePart` so that it returns the number with everything after the decimal point removed.
- **Input:** `number`, any number.
- **Output:** the whole part of `number`, moving toward zero.
- **Constraints:** none, but the tests avoid the numbers between `-1` and `0`.
- **Example:**

  ```text
  Input:  wholePart(3.7)
  Output: 3
  Input:  wholePart(-3.7)
  Output: -3
  Input:  wholePart(0.9)
  Output: 0
  ```

- **Explanation:** Chopping the decimals off `3.7` leaves `3`, and off `-3.7` leaves `-3`. `0.9` has no whole part, so the answer is `0`.
- **Hints:**
  - **Hint 1:** For `-3.7`, would "drop the decimals" give `-3` or `-4`?
  - **Hint 2:** One tool in the `Math` toolbox moves toward zero. Its name means "cut off".
  - **Hint 3:** `return Math.trunc(...)` with the input inside the parentheses.
- **Starter code:**

  ```js
  function wholePart(number) {
    // TODO: return number with its decimals chopped off
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Next in Line

- **Difficulty:** Beginner
- **Concepts:** `++`, `let`
- **Problem description:** A deli hands out numbered tickets. `nextTicketNumber` receives the number of the ticket just handed out and must return the number of the next one. Practise the increment operator: `count++` adds 1 to the box `count`, and it is shorthand for `count = count + 1`. An increment needs a box that can change, so copy the input into a `let` box first.
- **Input:** `currentNumber`, a whole number.
- **Output:** `currentNumber` plus 1, produced with `++`.
- **Constraints:** any whole number, negatives included.
- **Example:**

  ```text
  Input:  nextTicketNumber(7)
  Output: 8
  Input:  nextTicketNumber(0)
  Output: 1
  Input:  nextTicketNumber(-1)
  Output: 0
  ```

- **Explanation:** The box starts at 7. The statement `box++;` changes it to 8, and `return box;` hands that back.
- **Hints:**
  - **Hint 1:** You need a box whose value can change. Which keyword makes one?
  - **Hint 2:** Write `++` right after the box name and finish with a semicolon.
  - **Hint 3:** Three lines: create a `let` box holding the input, increment it on its own line, return it.
- **Starter code:**

  ```js
  function nextTicketNumber(currentNumber) {
    // TODO: copy the input into a let box, increase it with ++, return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Old Enough

- **Difficulty:** Beginner
- **Concepts:** comparison `>=`, inclusive boundary
- **Problem description:** A website must know whether a visitor is an adult, meaning **18 or older**. A comparison operator looks at two values and evaluates to a boolean. `>=` means "greater than or equal to", so the boundary value itself counts: `18 >= 18` is `true`, while `18 > 18` is `false`. Fill in `isAdult` so that it returns `true` for ages of 18 and above.
- **Input:** `age`, a whole number of years.
- **Output:** `true` when `age` is 18 or more, otherwise `false`.
- **Constraints:** `age >= 0`.
- **Example:**

  ```text
  Input:  isAdult(18)
  Output: true
  Input:  isAdult(17)
  Output: false
  Input:  isAdult(40)
  Output: true
  ```

- **Explanation:** 18 is exactly on the boundary and "18 or older" includes 18. 17 is one year short. 40 is well above the boundary.
- **Hints:**
  - **Hint 1:** Decide first: does an 18-year-old count as an adult?
  - **Hint 2:** "At least" is written `>=`. "More than" (`>`) would refuse an 18-year-old.
  - **Hint 3:** `return` the comparison of `age` with `18` directly. A comparison already evaluates to a boolean.
- **Starter code:**

  ```js
  function isAdult(age) {
    // TODO: return true when age is 18 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: The Opposite

- **Difficulty:** Beginner
- **Concepts:** `!` (not)
- **Problem description:** The operator `!` ("not") flips a boolean: `!true` is `false` and `!false` is `true`. It has one operand, written after it, so it is called a **unary** operator. A smart-home app stores whether the front door is open, but one screen needs to know whether it is **closed**. Fill in `isDoorClosed` so that it returns the opposite of its input.
- **Input:** `isDoorOpen`, a boolean.
- **Output:** the opposite boolean.
- **Constraints:** the input is always `true` or `false`.
- **Example:**

  ```text
  Input:  isDoorClosed(true)
  Output: false
  Input:  isDoorClosed(false)
  Output: true
  Input:  isDoorClosed(isDoorClosed(true))
  Output: true
  ```

- **Explanation:** An open door is not closed, so `true` gives `false`. Flipping twice returns to the start: the inner call gives `false`, and the outer call flips that to `true`.
- **Hints:**
  - **Hint 1:** If the door is open, what is the answer to "is it closed?"
  - **Hint 2:** `!` goes in front of the value it flips.
  - **Hint 3:** `return` then `!` then the input name.
- **Starter code:**

  ```js
  function isDoorClosed(isDoorOpen) {
    // TODO: return the opposite of isDoorOpen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Both Must Be True

- **Difficulty:** Beginner
- **Concepts:** `&&` (and), two comparisons
- **Problem description:** A roller coaster lets a rider on only if they are **at least 120 cm tall and at least 8 years old**. Both rules must hold. The operator `&&` ("and") evaluates to `true` only when **both** sides are `true`. Fill in `canRideCoaster` so that it returns whether the rider meets both rules.
- **Input:** `heightCm`, the rider's height in centimetres, and `ageYears`, the rider's age in years.
- **Output:** `true` when both rules are met, otherwise `false`.
- **Constraints:** both inputs are positive numbers.
- **Example:**

  ```text
  Input:  canRideCoaster(130, 10)
  Output: true
  Input:  canRideCoaster(130, 7)
  Output: false
  Input:  canRideCoaster(120, 8)
  Output: true
  ```

- **Explanation:** The first rider passes both rules. The second is tall enough but too young. The third sits exactly on both boundaries, and "at least" includes the boundary.
- **Hints:**
  - **Hint 1:** Write each rule as its own yes-or-no question first.
  - **Hint 2:** Each question becomes a comparison with `>=`. Join the two with `&&`.
  - **Hint 3:** `return heightCheck && ageCheck`, where each check is a full comparison.
- **Starter code:**

  ```js
  function canRideCoaster(heightCm, ageYears) {
    // TODO: return true only when the rider is tall enough AND old enough
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Either One Will Do

- **Difficulty:** Beginner
- **Concepts:** `||` (or), two full questions
- **Problem description:** A calendar app numbers the days of the week from 1 (Monday) to 7 (Sunday). Saturday is 6 and Sunday is 7. The operator `||` ("or") evaluates to `true` when **at least one** side is `true`. Fill in `isWeekendDay` so that it returns `true` for 6 and 7, and `false` for the other days.
- **Input:** `dayNumber`, a whole number from 1 to 7.
- **Output:** `true` for a weekend day, otherwise `false`.
- **Constraints:** `1 <= dayNumber <= 7`.
- **Example:**

  ```text
  Input:  isWeekendDay(6)
  Output: true
  Input:  isWeekendDay(7)
  Output: true
  Input:  isWeekendDay(3)
  Output: false
  ```

- **Explanation:** 6 is Saturday and 7 is Sunday, so either answer is enough. Day 3 is neither.
- **Hints:**
  - **Hint 1:** Ask two questions: "is it 6?" and "is it 7?". The answer is `true` if either one is.
  - **Hint 2:** Each side of `||` must be a complete question. `dayNumber === 6 || 7` is a trap: the `7` on its own is always truthy.
  - **Hint 3:** `return` one `===` comparison, then `||`, then a second `===` comparison.
- **Starter code:**

  ```js
  function isWeekendDay(dayNumber) {
    // TODO: return true when dayNumber is 6 or 7
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Number Machine

- **Difficulty:** Beginner
- **Concepts:** compound assignment `**=`, `+=`, `%=`, `*=`
- **Problem description:** A toy "number machine" changes a starting number in four steps: **square it, add 4, keep the remainder after dividing by 7, then multiply by 10**. A compound assignment operator updates a box in place: `value += 4` means `value = value + 4`, and the same pattern works for `-=`, `*=`, `/=`, `%=` and `**=`. Fill in `numberMachine` so that it keeps the number in a `let` box and applies each step with a compound operator, one step per line.
- **Input:** `start`, a whole number.
- **Output:** the number after the four steps.
- **Constraints:** `start >= 0`.
- **Example:**

  ```text
  Input:  numberMachine(5)
  Output: 10
  Input:  numberMachine(3)
  Output: 60
  Input:  numberMachine(0)
  Output: 40
  ```

- **Explanation:** For 5: squared is 25, plus 4 is 29, `29 % 7` is 1 (7 fits 4 times, 28), and times 10 is 10.
- **Hints:**
  - **Hint 1:** Make a `let` box holding `start`, then change that box four times.
  - **Hint 2:** Square: `**= 2`. Add: `+= 4`. Remainder: `%= 7`. Multiply: `*= 10`.
  - **Hint 3:** Four lines, one per step in the order given, then `return` the box.
- **Starter code:**

  ```js
  function numberMachine(start) {
    // TODO: square, add 4, take the remainder by 7, multiply by 10 (compound operators)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Average With Parentheses

- **Difficulty:** Beginner
- **Concepts:** precedence, parentheses
- **Problem description:** The average of three numbers is their sum divided by 3. In JavaScript, `/` is worked out **before** `+`, so `first + second + third / 3` divides only the last number by 3 and then adds the other two. That is a different, wrong answer. Parentheses are worked out first, so they let you choose the order. Fill in `averageOfThree` so that it returns the average of its three inputs.
- **Input:** `first`, `second` and `third`, three numbers.
- **Output:** their average.
- **Constraints:** tests use numbers whose average is exact (whole numbers and halves).
- **Example:**

  ```text
  Input:  averageOfThree(3, 4, 5)
  Output: 4
  Input:  averageOfThree(2.5, 3.5, 6)
  Output: 4
  Input:  averageOfThree(0, 0, 0)
  Output: 0
  ```

- **Explanation:** `3 + 4 + 5` is `12`, and `12 / 3` is `4`. Without parentheses the same numbers give `3 + 4 + 5 / 3`, which is about `8.67`.
- **Hints:**
  - **Hint 1:** Say the steps in words: first add the three numbers, then divide.
  - **Hint 2:** `/` outranks `+`, so the addition will not happen first on its own.
  - **Hint 3:** Put the three additions inside parentheses and divide that whole group by 3.
- **Starter code:**

  ```js
  function averageOfThree(first, second, third) {
    // TODO: return the sum of the three numbers divided by 3
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Even or Not

- **Difficulty:** Beginner
- **Concepts:** `%`, `===`
- **Problem description:** A whole number is **even** when it divides by 2 with nothing left over, so its remainder after dividing by 2 is 0. Fill in `isEvenNumber` so that it returns `true` for even numbers and `false` for odd ones. The comparison `===` is worked out **after** the `%`, so you can write the remainder and the question in one expression.
- **Input:** `number`, a whole number.
- **Output:** `true` when `number` is even, otherwise `false`.
- **Constraints:** `number >= 0`.
- **Example:**

  ```text
  Input:  isEvenNumber(10)
  Output: true
  Input:  isEvenNumber(7)
  Output: false
  Input:  isEvenNumber(0)
  Output: true
  ```

- **Explanation:** `10 % 2` is `0`, so 10 is even. `7 % 2` is `1`, so 7 is odd. Zero shares evenly (0 each), so it is even.
- **Hints:**
  - **Hint 1:** What is the remainder when an even number is shared between 2?
  - **Hint 2:** Take `number % 2`, then ask whether it is `0`.
  - **Hint 3:** After `return`: the remainder expression, then `===`, then 0. The `%` happens first, so no parentheses are needed.
- **Starter code:**

  ```js
  function isEvenNumber(number) {
    // TODO: return true when number is even
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Last Digit

- **Difficulty:** Beginner
- **Concepts:** `% 10`
- **Problem description:** The last digit of a whole number is what is left after taking away as many whole tens as possible, which is exactly the remainder after dividing by 10: `1234 % 10` is `4`. Fill in `lastDigit` so that it returns the last digit of a number.
- **Input:** `number`, a whole number.
- **Output:** its last digit, as a number from 0 to 9.
- **Constraints:** `number >= 0`.
- **Example:**

  ```text
  Input:  lastDigit(1234)
  Output: 4
  Input:  lastDigit(7)
  Output: 7
  Input:  lastDigit(50)
  Output: 0
  ```

- **Explanation:** 1234 is 123 whole tens plus 4 left over. 7 contains no whole tens, so all of it is left. 50 is exactly 5 tens, so nothing is left.
- **Hints:**
  - **Hint 1:** Write 1234 as "some tens plus a few units". What is the few?
  - **Hint 2:** "What is left after whole tens" is a remainder.
  - **Hint 3:** `return` the input `%` 10.
- **Starter code:**

  ```js
  function lastDigit(number) {
    // TODO: return the last digit of number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Drop the Last Digit

- **Difficulty:** Beginner
- **Concepts:** `/`, `Math.floor`, dividing by 10
- **Problem description:** Dividing by 10 shifts every digit one place to the right, and the old last digit becomes a decimal part: `1234 / 10` is `123.4`. Rounding down removes that decimal part. Fill in `dropLastDigit` so that it returns the number without its last digit (a one-digit number becomes `0`). Together with `lastDigit` from Problem 13, this takes a number apart digit by digit.
- **Input:** `number`, a whole number.
- **Output:** the number without its last digit.
- **Constraints:** `number >= 0`.
- **Example:**

  ```text
  Input:  dropLastDigit(1234)
  Output: 123
  Input:  dropLastDigit(7)
  Output: 0
  Input:  dropLastDigit(50)
  Output: 5
  ```

- **Explanation:** `1234 / 10` is `123.4`, and rounding down gives `123`. `7 / 10` is `0.7`, which rounds down to `0`. `50 / 10` is exactly `5`.
- **Hints:**
  - **Hint 1:** What does dividing by 10 do to `1234`?
  - **Hint 2:** The division leaves a decimal part. A `Math` tool removes it by rounding down.
  - **Hint 3:** `return Math.floor(...)` with the division inside the parentheses.
- **Starter code:**

  ```js
  function dropLastDigit(number) {
    // TODO: return number without its last digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Guest Fallback

- **Difficulty:** Beginner
- **Concepts:** `||` as a default, falsy values
- **Problem description:** A greeting banner shows a visitor's name, or `'Guest'` when no name was entered. The operator `||` looks at its left side; if that is **truthy** it hands that value back, and otherwise it hands back its right side. The empty text `''` is falsy, but a single space `' '` is a real character and is truthy. Fill in `defaultName` so that it returns `name`, or `'Guest'` when `name` is empty.
- **Input:** `name`, a string (possibly empty).
- **Output:** `name` itself, or `'Guest'` when it is the empty string.
- **Constraints:** `name` is always a string.
- **Example:**

  ```text
  Input:  defaultName('Maya')
  Output: Maya
  Input:  defaultName('')
  Output: Guest
  Input:  defaultName(' ')
  Output: (one space)
  ```

- **Explanation:** `'Maya'` is truthy, so it is kept. `''` is falsy, so the right side is used. A single space counts as text, so it is kept as it is.
- **Hints:**
  - **Hint 1:** Which strings are falsy? Check the list in the lesson.
  - **Hint 2:** `left || right` evaluates to `left` when `left` is truthy, otherwise to `right`.
  - **Hint 3:** `return` the input, then `||`, then the text `'Guest'` in quotes.
- **Starter code:**

  ```js
  function defaultName(name) {
    // TODO: return name, or 'Guest' when name is empty
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Zero Is a Real Volume

- **Difficulty:** Beginner
- **Concepts:** `??` (nullish coalescing)
- **Problem description:** A music app remembers the volume you last chose, from 0 (muted) to 100. A brand-new user has no saved volume, so the app uses 50. Using `||` here would be a bug, because it would replace a saved `0` (a deliberate mute) with 50. The operator `??` replaces its left side **only** when that side is `null` or `undefined`. Fill in `volumeSetting` so that it returns the saved volume, or `50` when none was ever saved.
- **Input:** `savedVolume`, a number from 0 to 100, or `undefined`, or `null` (nothing saved).
- **Output:** the saved volume, or `50` when nothing was saved.
- **Constraints:** the input is one of the three kinds listed above.
- **Example:**

  ```text
  Input:  volumeSetting(undefined)
  Output: 50
  Input:  volumeSetting(null)
  Output: 50
  Input:  volumeSetting(0)
  Output: 0
  Input:  volumeSetting(30)
  Output: 30
  ```

- **Explanation:** `undefined` and `null` both mean "nothing here", so the backup 50 is used. `0` is a real value, and `??` keeps it. `30` is kept too.
- **Hints:**
  - **Hint 1:** Which of the inputs mean "nothing saved", and which are real choices?
  - **Hint 2:** `??` works like `||`, but it ignores falsy values such as `0`.
  - **Hint 3:** `return` the input, then `??`, then `50`.
- **Starter code:**

  ```js
  function volumeSetting(savedVolume) {
    // TODO: return savedVolume, or 50 when nothing was saved
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Old Value, New Value

- **Difficulty:** Beginner
- **Concepts:** postfix `x++`, the value of an increment
- **Problem description:** **Predict first:** if `let box = 5;` and then `const oldValue = box++;`, what do `oldValue` and `box` hold afterwards? Write your guess down, then run it. The expression `box++` evaluates to the **old** value and grows the box afterwards, like a deli machine that hands you the number on display and then advances the counter. Fill in `incrementReport` so that it does this with a `let` box and returns a piece of text in the form `'<old> then <new>'`. Joining a number and text with `+` produces text.
- **Input:** `start`, a whole number.
- **Output:** the text `'<start> then <start plus 1>'`.
- **Constraints:** any whole number. Use `box++` as the value on the right of a `const` declaration.
- **Example:**

  ```text
  Input:  incrementReport(5)
  Output: 5 then 6
  Input:  incrementReport(0)
  Output: 0 then 1
  Input:  incrementReport(-2)
  Output: -2 then -1
  ```

- **Explanation:** For 5, `box++` hands back 5 (stored in `oldValue`) and then the box becomes 6. The text joins the saved 5, the words ` then `, and the box's current value 6.
- **Hints:**
  - **Hint 1:** After `const oldValue = box++;` there are two numbers to keep track of. Draw both boxes.
  - **Hint 2:** The `++` after the name is the "postfix" flavour: old value out, box grows.
  - **Hint 3:** `return oldValue + ' then ' + box;`. The spaces inside the quotes matter.
- **Starter code:**

  ```js
  function incrementReport(start) {
    // TODO: let box = start; const oldValue = box++; return the text '<old> then <new>'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Fix the Range Check

- **Difficulty:** Beginner
- **Concepts:** chained comparison bug, `&&`
- **Problem description:** A beginner wrote `isOneToTen` to check that a score lies from 1 to 10 inclusive, but it says `true` for `50` and for `0`. The line they wrote looks like school maths, but JavaScript works out `1 <= number` first, gets a **boolean**, and then compares that boolean with `10`. Replace the buggy line so that the function is correct for every number.
- **Input:** `number`, any number.
- **Output:** `true` when `1 <= number <= 10`, otherwise `false`.
- **Constraints:** none. Test the boundaries 1 and 10 and the values just outside them.
- **Example:**

  ```text
  Input:  isOneToTen(5)
  Output: true
  Input:  isOneToTen(50)
  Output: false
  Input:  isOneToTen(10)
  Output: true
  Input:  isOneToTen(0)
  Output: false
  ```

- **Explanation:** 5 and 10 are inside the range (10 is included). 50 and 0 are outside, but the buggy line accepts them: `1 <= 50` is `true`, and `true <= 10` compares `1 <= 10`, which is `true`.
- **Hints:**
  - **Hint 1:** Work out by hand what `1 <= 50` evaluates to. Then what does `<= 10` compare?
  - **Hint 2:** A comparison cannot be chained. Ask two separate questions: "is it at least 1?" and "is it at most 10?".
  - **Hint 3:** Join the two complete comparisons with `&&`.
- **Starter code:**

  ```js
  function isOneToTen(number) {
    // TODO: this line is wrong, replace it
    return 1 <= number <= 10;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Bang

- **Difficulty:** Beginner
- **Concepts:** `!` precedence, parentheses
- **Problem description:** `isNotOverFive` should say `true` when a number is **not greater than 5** (so 5 itself counts). Someone wrote `!number > 5`, and it returns `false` every time. The `!` operator is **unary** and ranks above `>`, so it grabs only the single value right after it: the line means `(!number) > 5`. Fix the function.
- **Input:** `number`, any number.
- **Output:** `true` when `number` is not greater than 5, otherwise `false`.
- **Constraints:** none.
- **Example:**

  ```text
  Input:  isNotOverFive(3)
  Output: true
  Input:  isNotOverFive(5)
  Output: true
  Input:  isNotOverFive(9)
  Output: false
  Input:  isNotOverFive(0)
  Output: true
  ```

- **Explanation:** 3, 5 and 0 are all "not over five". 9 is over five. The buggy line gives `false` for all four: `!3` is `false`, which counts as 0 in a comparison, and `0 > 5` is `false`.
- **Hints:**
  - **Hint 1:** Work out `!9` first, then compare the result with 5.
  - **Hint 2:** You want `!` to apply to the whole question "is it over five?", not just to the number.
  - **Hint 3:** Put the comparison in parentheses, with `!` in front of the parentheses.
- **Starter code:**

  ```js
  function isNotOverFive(number) {
    // TODO: this line always returns false, fix it
    return !number > 5;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Triangle Inequality

- **Difficulty:** Beginner
- **Concepts:** arithmetic before comparison, `&&` with three conditions
- **Problem description:** Three sticks can be joined into a triangle only if **every pair of sticks is longer in total than the third stick**. If two sticks together are exactly as long as the third, they lie flat and make no triangle. Arithmetic is worked out before a comparison, so `sideA + sideB > sideC` needs no parentheses. Fill in `isValidTriangle` so that it returns `true` when all three pair checks pass.
- **Input:** `sideA`, `sideB` and `sideC`, the stick lengths (positive numbers).
- **Output:** `true` when a triangle can be made, otherwise `false`.
- **Constraints:** all lengths are greater than 0.
- **Example:**

  ```text
  Input:  isValidTriangle(3, 4, 5)
  Output: true
  Input:  isValidTriangle(1, 2, 3)
  Output: false
  Input:  isValidTriangle(1, 1, 5)
  Output: false
  Input:  isValidTriangle(5, 5, 5)
  Output: true
  ```

- **Explanation:** For `3, 4, 5`: `3 + 4 > 5`, `3 + 5 > 4` and `4 + 5 > 3` are all true. For `1, 2, 3`, the first pair gives `1 + 2 = 3`, which is not greater than 3, so the sticks lie flat.
- **Hints:**
  - **Hint 1:** List the three pairs: A with B against C, A with C against B, B with C against A.
  - **Hint 2:** Each check is strictly "greater than", and all three must hold at once.
  - **Hint 3:** Three comparisons joined by two `&&`. Naming each one in a `const` makes the last line easy to read.
- **Starter code:**

  ```js
  function isValidTriangle(sideA, sideB, sideC) {
    // TODO: return true only when all three pair checks pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Which Plus Is It

- **Difficulty:** Basic
- **Concepts:** `+` joining text, left-to-right order, parentheses
- **Problem description:** `+` has two jobs: it adds two numbers, but as soon as **one side is text** it joins instead. Operators of the same rank run left to right, so `'Sum: ' + 2 + 3` first makes the text `'Sum: 2'` and then joins `3` onto it, giving `'Sum: 23'`. Fill in `sumLabel` so that it returns the text `'Sum: '` followed by the **numeric sum** of the two inputs.
- **Input:** `first` and `second`, two numbers.
- **Output:** the text `'Sum: '` followed by `first + second` worked out as a number.
- **Constraints:** both inputs are numbers (negatives and decimals allowed).
- **Example:**

  ```text
  Input:  sumLabel(2, 3)
  Output: Sum: 5
  Input:  sumLabel(10, 20)
  Output: Sum: 30
  Input:  sumLabel(-2, 5)
  Output: Sum: 3
  ```

- **Explanation:** The numbers must be added **before** they meet the text: `2 + 3` is 5, and then `'Sum: ' + 5` joins to make `'Sum: 5'`.
- **Hints:**
  - **Hint 1:** Write out `'Sum: ' + 2 + 3` one `+` at a time, left to right. What do you get?
  - **Hint 2:** Which addition do you want done first?
  - **Hint 3:** Put the addition of the two numbers in parentheses (or store it in a `const` box first), then join it to the text.
- **Starter code:**

  ```js
  function sumLabel(first, second) {
    // TODO: return 'Sum: ' followed by the numeric sum of first and second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Odd With Negatives

- **Difficulty:** Basic
- **Concepts:** remainder sign, `!==`
- **Problem description:** **Predict first:** what is `-7 % 2`? In JavaScript the remainder takes the **sign of the left operand**, so negative numbers give negative (or zero) remainders. The test `number % 2 === 1` therefore works for 7 but fails for -7. Fill in `isOddNumber` so that it returns `true` for every odd whole number, positive or negative, and `false` for every even one.
- **Input:** `number`, a whole number (may be negative).
- **Output:** `true` when `number` is odd, otherwise `false`.
- **Constraints:** any whole number.
- **Example:**

  ```text
  Input:  isOddNumber(7)
  Output: true
  Input:  isOddNumber(-7)
  Output: true
  Input:  isOddNumber(-4)
  Output: false
  Input:  isOddNumber(0)
  Output: false
  ```

- **Explanation:** `7 % 2` is `1` and `-7 % 2` is `-1`. Both are non-zero, so both numbers are odd. `-4 % 2` is zero (a special zero, `-0`, which still equals `0`), so -4 is even.
- **Hints:**
  - **Hint 1:** Run `-7 % 2` and look at the answer. Is it `1`?
  - **Hint 2:** An odd number can have remainder `1` or `-1`. An even number always has remainder zero.
  - **Hint 3:** Ask "is the remainder **not** zero?" instead of "is it one?"
- **Starter code:**

  ```js
  function isOddNumber(number) {
    // TODO: return true for every odd whole number, including negative ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Hours on a 24-Hour Clock

- **Difficulty:** Basic
- **Concepts:** wrap-around with `%`, parentheses
- **Problem description:** A clock shows hours 0 to 23, and after 23 it starts again at 0. If it is 22 o'clock and you wait 5 hours, plain addition gives 27, which is not a valid hour. The remainder operator turns a growing count into a position that cycles. Fill in `hourAfter` so that it returns the hour shown after waiting a number of hours (possibly more than a whole day).
- **Input:** `startHour`, a whole number from 0 to 23, and `hoursLater`, a whole number of hours to wait (0 or more).
- **Output:** the hour of the day, from 0 to 23.
- **Constraints:** `0 <= startHour <= 23`, `hoursLater >= 0`.
- **Example:**

  ```text
  Input:  hourAfter(22, 5)
  Output: 3
  Input:  hourAfter(10, 4)
  Output: 14
  Input:  hourAfter(23, 1)
  Output: 0
  Input:  hourAfter(5, 48)
  Output: 5
  ```

- **Explanation:** 22 + 5 is 27, which is one whole day (24) plus 3. 23 + 1 is exactly 24, which wraps to 0. Waiting 48 hours is two whole days, so the clock shows the same hour again.
- **Hints:**
  - **Hint 1:** Add the two numbers first. How many whole days are inside the total?
  - **Hint 2:** What is left after whole days are removed? That is a remainder by 24.
  - **Hint 3:** Parentheses around the addition, then `% 24`. Without the parentheses, `%` would run first.
- **Starter code:**

  ```js
  function hourAfter(startHour, hoursLater) {
    // TODO: return the hour of the day after waiting hoursLater hours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Percent Done

- **Difficulty:** Basic
- **Concepts:** `Math.round`, `/` and `*` left to right
- **Problem description:** A progress bar shows how much of a job is finished as a **whole-number percentage**. The fraction `done / total` is multiplied by 100 and rounded to the nearest whole number. `Math.round(x)` rounds to the nearest whole number, and a tie such as `12.5` rounds **up** to 13. Operators of the same rank go left to right, so `done / total * 100` divides first and then multiplies. Fill in `percentDone` so that it returns the rounded percentage.
- **Input:** `done`, the number of finished tasks, and `total`, the number of tasks in all.
- **Output:** the percentage done, as a whole number from 0 to 100.
- **Constraints:** `total >= 1` and `0 <= done <= total`.
- **Example:**

  ```text
  Input:  percentDone(1, 3)
  Output: 33
  Input:  percentDone(2, 3)
  Output: 67
  Input:  percentDone(1, 8)
  Output: 13
  Input:  percentDone(0, 5)
  Output: 0
  ```

- **Explanation:** One third is `33.33...`, which rounds to 33. Two thirds is `66.66...`, which rounds up to 67. One eighth is exactly `12.5`, and the tie rounds up to 13.
- **Hints:**
  - **Hint 1:** Percent means "out of 100". What do you multiply a fraction by to get a percentage?
  - **Hint 2:** `Math.round(...)` goes around the whole calculation.
  - **Hint 3:** Inside the parentheses, write the division first and the multiplication by 100 second.
- **Starter code:**

  ```js
  function percentDone(done, total) {
    // TODO: return done out of total as a rounded whole-number percentage
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Pages Needed

- **Difficulty:** Basic
- **Concepts:** `Math.ceil`, rounding a division up
- **Problem description:** A shop lists its products on pages with a fixed number of items each. Even a page with a single item counts as a page. So 25 products with 10 per page need 3 pages (two full pages and one page of 5). This is a division that must be rounded **up**: `Math.ceil(x)` evaluates to the smallest whole number that is not below `x`. Fill in `pagesNeeded` so that it returns how many pages are needed to show every item.
- **Input:** `itemCount`, the number of items, and `itemsPerPage`, how many fit on one page.
- **Output:** the number of pages needed (0 when there are no items).
- **Constraints:** `itemCount >= 0` (whole number), `itemsPerPage >= 1`.
- **Example:**

  ```text
  Input:  pagesNeeded(25, 10)
  Output: 3
  Input:  pagesNeeded(20, 10)
  Output: 2
  Input:  pagesNeeded(0, 10)
  Output: 0
  Input:  pagesNeeded(1, 10)
  Output: 1
  ```

- **Explanation:** `25 / 10` is `2.5` and rounding up gives 3. `20 / 10` is exactly `2`, so no extra page is needed. A single item still needs its own page.
- **Hints:**
  - **Hint 1:** Compare this with Problem 03, where partly filled boxes were not counted. What is different here?
  - **Hint 2:** Round **up**, not down. A `Math` tool does that.
  - **Hint 3:** `return Math.ceil(...)` around the division.
- **Starter code:**

  ```js
  function pagesNeeded(itemCount, itemsPerPage) {
    // TODO: return the number of pages needed, counting a partly filled page
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Leap Year

- **Difficulty:** Basic
- **Concepts:** `%`, `&&`, `||`, `!`, parentheses
- **Problem description:** A year is a **leap year** when it is divisible by 4, **except** that century years (divisible by 100) are leap years only if they are also divisible by 400. So 2024 is a leap year, 1900 is not (a century, but not divisible by 400), and 2000 is (divisible by 400). Because `&&` ranks above `||`, mixing them needs parentheses to say what you mean. Fill in `isLeapYear` so that it returns `true` for leap years.
- **Input:** `year`, a whole number of 1 or more.
- **Output:** `true` for a leap year, otherwise `false`.
- **Constraints:** `year >= 1`.
- **Example:**

  ```text
  Input:  isLeapYear(2024)
  Output: true
  Input:  isLeapYear(1900)
  Output: false
  Input:  isLeapYear(2000)
  Output: true
  Input:  isLeapYear(2023)
  Output: false
  ```

- **Explanation:** 2024 divides by 4 and is not a century. 1900 divides by 4 and is a century, but 1900 is not divisible by 400. 2000 is a century that is divisible by 400. 2023 does not divide by 4.
- **Hints:**
  - **Hint 1:** Write three yes-or-no questions: divisible by 4? divisible by 100? divisible by 400?
  - **Hint 2:** The rule reads: divisible by 4 **and** (not a century **or** divisible by 400).
  - **Hint 3:** Name the three questions in `const` boxes, then combine them with `&&`, `||` and `!` and parentheses around the `||` part.
- **Starter code:**

  ```js
  function isLeapYear(year) {
    // TODO: return true when year is a leap year
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Night Shift

- **Difficulty:** Basic
- **Concepts:** a range that wraps past midnight, `||`
- **Problem description:** A security company counts **night hours** as every hour from 22 (10 pm) up to the end of the day, and from the start of the day up to, but not including, 6. So 22, 23, 0, 1, 2, 3, 4 and 5 are night hours. A range that passes midnight is really **two** ranges. Trying `hour >= 22 && hour < 6` would never be `true`, because no number is both at least 22 and below 6. Fill in `isNightHour` so that it returns `true` for night hours.
- **Input:** `hour`, a whole number from 0 to 23.
- **Output:** `true` for a night hour, otherwise `false`.
- **Constraints:** `0 <= hour <= 23`.
- **Example:**

  ```text
  Input:  isNightHour(23)
  Output: true
  Input:  isNightHour(3)
  Output: true
  Input:  isNightHour(12)
  Output: false
  Input:  isNightHour(6)
  Output: false
  ```

- **Explanation:** 23 is in the late part and 3 is in the early part, so both are night. Noon is neither. Hour 6 is the first hour that is **not** night.
- **Hints:**
  - **Hint 1:** Draw the 24 hours in a line and mark the night ones. How many separate stretches are there?
  - **Hint 2:** An hour is night if it is in the late stretch **or** in the early stretch.
  - **Hint 3:** Two comparisons, one for each stretch, joined by `||`. Test the boundary hours 5, 6, 21 and 22.
- **Starter code:**

  ```js
  function isNightHour(hour) {
    // TODO: return true for hours 22, 23, 0, 1, 2, 3, 4 and 5
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Numbers Hiding in Text

- **Difficulty:** Basic
- **Concepts:** converting with `Number`, comparing numbers
- **Problem description:** Numbers that arrive from a web form are **text**. Comparing two pieces of text goes character by character from the left, so `'10' > '9'` is `false`: the first character `'1'` comes before `'9'`. To compare their sizes as numbers, convert them first with `Number(...)` (from the type conversion lesson). Fill in `isLargerNumberText` so that it returns `true` when the first text, read as a number, is larger than the second.
- **Input:** `firstText` and `secondText`, strings that contain only digits.
- **Output:** `true` when the first number is strictly larger than the second, otherwise `false`.
- **Constraints:** both strings are non-empty and contain only the digits 0 to 9.
- **Example:**

  ```text
  Input:  isLargerNumberText('10', '9')
  Output: true
  Input:  isLargerNumberText('9', '10')
  Output: false
  Input:  isLargerNumberText('5', '5')
  Output: false
  Input:  isLargerNumberText('100', '99')
  Output: true
  ```

- **Explanation:** As numbers, 10 is larger than 9, even though the text `'10'` sorts before `'9'`. Equal numbers are not "larger", so the answer is `false`.
- **Hints:**
  - **Hint 1:** Try `'10' > '9'` and `10 > 9` in a scratch file. Why do they differ?
  - **Hint 2:** Turn each text into a number before comparing.
  - **Hint 3:** Convert each text with `Number(...)`, then compare the two results with `>`.
- **Starter code:**

  ```js
  function isLargerNumberText(firstText, secondText) {
    // TODO: return true when the first number is larger than the second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Parenthesise the Mix

- **Difficulty:** Basic
- **Concepts:** `??` mixed with `||`, parentheses
- **Problem description:** A chat app shows a label for each user. If the user chose a **nickname** (anything except `null` or `undefined`) show it. Otherwise show the real name. If the result is empty text, show `'anonymous'`. This needs both `??` (fill in only when missing) and `||` (fill in when empty). JavaScript refuses to run `nickname ?? realName || 'anonymous'`, because it will not guess which operator goes first: you must add parentheses. Fill in `displayLabel` so that it returns the label.
- **Input:** `nickname` (a string, `null` or `undefined`) and `realName` (a string, possibly empty).
- **Output:** the label as described above.
- **Constraints:** `realName` is always a string.
- **Example:**

  ```text
  Input:  displayLabel('Mo', 'Maya')
  Output: Mo
  Input:  displayLabel(null, 'Maya')
  Output: Maya
  Input:  displayLabel(null, '')
  Output: anonymous
  Input:  displayLabel('', 'Maya')
  Output: anonymous
  ```

- **Explanation:** The nickname `'Mo'` exists, so it wins. `null` means "no nickname", so the real name is used. With no nickname and an empty real name, the label falls back to `'anonymous'`. The last case is a subtle one: `''` is not `null` or `undefined`, so `??` keeps the empty nickname, and then `||` replaces the empty text.
- **Hints:**
  - **Hint 1:** Do it in two stages: first pick between nickname and real name, then check for empty text.
  - **Hint 2:** Stage one is `??` (only for `null` and `undefined`). Stage two is `||` (for any empty or falsy value).
  - **Hint 3:** Put stage one in parentheses, and put `|| 'anonymous'` after it.
- **Starter code:**

  ```js
  function displayLabel(nickname, realName) {
    // TODO: return the nickname if given, else the real name, else 'anonymous'
    // Note: nickname ?? realName || 'anonymous' is a SyntaxError.
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Fill Only the Blanks

- **Difficulty:** Basic
- **Concepts:** `??=`, `+`
- **Problem description:** A quiz adds a maths score and an art score. A score that was never entered is `undefined` or `null`, and counts as **10 participation points**. A real score of `0` is a real result and must stay `0`. The operator `??=` ("assign if missing") stores the right side in a box only when the box holds `null` or `undefined`: `score ??= 10;` leaves a `0` alone. Fill in `totalScoreWithGaps` so that it fills the blanks with `??=` and returns the total.
- **Input:** `mathScore` and `artScore`, each a number, `undefined` or `null`.
- **Output:** the total of the two scores, with each missing one counted as 10.
- **Constraints:** present scores are whole numbers from 0 to 100.
- **Example:**

  ```text
  Input:  totalScoreWithGaps(80, undefined)
  Output: 90
  Input:  totalScoreWithGaps(undefined, undefined)
  Output: 20
  Input:  totalScoreWithGaps(0, 50)
  Output: 50
  Input:  totalScoreWithGaps(null, 20)
  Output: 30
  ```

- **Explanation:** In the first case the art score is missing, so the total is `80 + 10`. Both missing gives `10 + 10`. A real `0` is kept, giving `0 + 50`. `null` counts as missing, so `10 + 20`.
- **Hints:**
  - **Hint 1:** Copy each input into a `let` box so that the boxes can be changed.
  - **Hint 2:** `box ??= 10;` replaces the contents only when the box is `null` or `undefined`.
  - **Hint 3:** Fill both boxes, each on its own line, then return their sum.
- **Starter code:**

  ```js
  function totalScoreWithGaps(mathScore, artScore) {
    // TODO: fill missing scores with 10 using ??=, then return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Days Before

- **Difficulty:** Intermediate
- **Concepts:** wrap-around backwards, remainder sign
- **Problem description:** Days of the week are numbered 0 (Sunday) to 6 (Saturday), and after Saturday the week starts again. Going **forward**, `(today + days) % 7` wraps correctly. Going **backward** breaks that formula: 2 (Tuesday) minus 3 days is `-1`, and `-1 % 7` is `-1`, because the remainder keeps the sign of the left operand. Fill in `weekdayBefore` so that it returns the weekday number that is `daysEarlier` days before `today`.
- **Input:** `today`, a whole number from 0 to 6, and `daysEarlier`, a whole number of days (0 or more, possibly more than a week).
- **Output:** a whole number from 0 to 6.
- **Constraints:** `0 <= today <= 6`, `daysEarlier >= 0`.
- **Example:**

  ```text
  Input:  weekdayBefore(2, 3)
  Output: 6
  Input:  weekdayBefore(0, 1)
  Output: 6
  Input:  weekdayBefore(5, 7)
  Output: 5
  Input:  weekdayBefore(3, 10)
  Output: 0
  ```

- **Explanation:** Three days before Tuesday (2) is Saturday (6). One day before Sunday (0) is Saturday (6). A whole week back lands on the same day, 5. Ten days before Wednesday (3) is seven days plus three more, which is Sunday (0).
- **Hints:**
  - **Hint 1:** Work out `today - daysEarlier` for the first example. Is the result a valid weekday number?
  - **Hint 2:** The remainder of a negative number is negative or zero. Adding 7 makes it positive.
  - **Hint 3:** Take `% 7` of the raw day, add 7 to the result, then take `% 7` again. Use parentheses so each step happens in that order.
- **Starter code:**

  ```js
  function weekdayBefore(today, daysEarlier) {
    // TODO: return the weekday number daysEarlier days before today
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: The Middle of Three

- **Difficulty:** Intermediate
- **Concepts:** `Math.min`, `Math.max`, arithmetic identity
- **Problem description:** Return the **middle** of three numbers, meaning the one that is neither the smallest nor the largest. (When values repeat, the middle can equal another value.) Do it **without any comparison operators**. `Math.min(a, b, c)` and `Math.max(a, b, c)` accept three inputs and give the smallest and the largest. Think about what is left when you take the smallest and largest out of the total. Fill in `middleOfThree`.
- **Input:** `first`, `second` and `third`, three whole numbers.
- **Output:** the middle value when the three are put in order.
- **Constraints:** whole numbers, possibly negative or equal.
- **Example:**

  ```text
  Input:  middleOfThree(5, 1, 3)
  Output: 3
  Input:  middleOfThree(2, 2, 9)
  Output: 2
  Input:  middleOfThree(-4, 0, -9)
  Output: -4
  Input:  middleOfThree(7, 7, 7)
  Output: 7
  ```

- **Explanation:** In order, `1, 3, 5` has middle 3. For `2, 2, 9` the ordered list is `2, 2, 9`, so the middle is 2. For `-9, -4, 0` the middle is -4.
- **Hints:**
  - **Hint 1:** Three numbers are in order as smallest, middle, largest. Which two can you find with `Math.min` and `Math.max`?
  - **Hint 2:** The total of all three, minus the smallest, minus the largest, leaves one number.
  - **Hint 3:** `first + second + third - Math.min(...) - Math.max(...)`, with all three numbers inside each `Math` call.
- **Starter code:**

  ```js
  function middleOfThree(first, second, third) {
    // TODO: return the middle value without using comparison operators
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Two Increments in One Line

- **Difficulty:** Intermediate
- **Concepts:** evaluation order, `x++` and `++x` together
- **Problem description:** **Predict first** for `start = 5`: what does the expression `counter++ + ++counter` evaluate to, and what does `counter` hold afterwards? Operands are worked out left to right. `counter++` gives the old value and then grows the box; `++counter` grows the box and then gives the new value. Fill in `sumOfTwoIncrements`: create a `let` box `counter` holding `start`, store `counter++ + ++counter` in a `const` box called `total`, and return the text `'<total> <counter>'`, with one space between the two numbers.
- **Input:** `start`, a whole number.
- **Output:** a text holding the expression's value, a space, and the final value of `counter`.
- **Constraints:** any whole number.
- **Example:**

  ```text
  Input:  sumOfTwoIncrements(5)
  Output: 12 7
  Input:  sumOfTwoIncrements(0)
  Output: 2 2
  Input:  sumOfTwoIncrements(10)
  Output: 22 12
  ```

- **Explanation:** With 5: the left operand `counter++` evaluates to 5 and the box becomes 6. The right operand `++counter` makes the box 7 and evaluates to 7. The sum is `5 + 7 = 12`, and `counter` ends at 7.
- **Hints:**
  - **Hint 1:** Draw the `counter` box and update it after each operand, from left to right.
  - **Hint 2:** The left operand uses the box **before** its increment, the right operand **after** its increment.
  - **Hint 3:** After the `const total = ...` line, `return total + ' ' + counter;`.
- **Starter code:**

  ```js
  function sumOfTwoIncrements(start) {
    // TODO: let counter = start; const total = counter++ + ++counter; return total and counter as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Close Enough

- **Difficulty:** Intermediate
- **Concepts:** comparing decimals with a tolerance, `Math.abs`
- **Problem description:** Because decimals are stored with tiny errors, `0.1 + 0.2 === 0.3` is `false`. Programs therefore ask a different question: **are the two numbers close enough?** `Math.abs(x)` removes a minus sign, so `Math.abs(a - b)` is the distance between `a` and `b`, whichever is larger. Fill in `isCloseEnough` so that it returns `true` when the two numbers are closer than `0.000001` (one millionth).
- **Input:** `first` and `second`, two numbers.
- **Output:** `true` when their distance is less than `0.000001`, otherwise `false`.
- **Constraints:** finite numbers.
- **Example:**

  ```text
  Input:  isCloseEnough(0.1 + 0.2, 0.3)
  Output: true
  Input:  isCloseEnough(1, 1.1)
  Output: false
  Input:  isCloseEnough(5, 5)
  Output: true
  Input:  isCloseEnough(-2, 2)
  Output: false
  ```

- **Explanation:** `0.1 + 0.2` is `0.30000000000000004`, which differs from `0.3` by about `0.00000000000000006`, far below the tolerance. `1` and `1.1` differ by `0.1`, which is too much. `-2` and `2` are 4 apart.
- **Hints:**
  - **Hint 1:** Which number is larger does not matter. What single number says "how far apart"?
  - **Hint 2:** Subtract, remove the sign with `Math.abs`, then compare with the tolerance.
  - **Hint 3:** Subtract, wrap the difference in `Math.abs(...)`, then compare it with `<` and the tolerance written as a number.
- **Starter code:**

  ```js
  function isCloseEnough(first, second) {
    // TODO: return true when the numbers are less than 0.000001 apart
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Exactly One

- **Difficulty:** Intermediate
- **Concepts:** exclusive or, `&&`, `||`, `!`, `!==`
- **Problem description:** A shed has a front door and a back door. A draught blows through only when **exactly one** of the two is open (if both are open the air flows straight through, and if both are closed there is no draught). This is an "exclusive or": true when one side is true and the other is false. First build it from `&&`, `||` and `!` ("at least one, but not both"). Then see whether comparing the two booleans directly gives a shorter version. Fill in `exactlyOneOpen`.
- **Input:** `isFrontOpen` and `isBackOpen`, two booleans.
- **Output:** `true` when exactly one of them is `true`, otherwise `false`.
- **Constraints:** both inputs are booleans.
- **Example:**

  ```text
  Input:  exactlyOneOpen(true, false)
  Output: true
  Input:  exactlyOneOpen(false, true)
  Output: true
  Input:  exactlyOneOpen(true, true)
  Output: false
  Input:  exactlyOneOpen(false, false)
  Output: false
  ```

- **Explanation:** The first two cases have one open door. The third has two open and the fourth none, and neither has exactly one.
- **Hints:**
  - **Hint 1:** Write the four cases in a small table and mark which should give `true`.
  - **Hint 2:** "At least one" is `||`. "Not both" is `!` of an `&&`. Join the two with `&&`.
  - **Hint 3:** For two booleans, `a !== b` asks "are they different?". Which cases of your table does that match?
- **Starter code:**

  ```js
  function exactlyOneOpen(isFrontOpen, isBackOpen) {
    // TODO: return true when exactly one of the two doors is open
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Closing Time

- **Difficulty:** Intermediate
- **Concepts:** negating a condition, `||`, De Morgan's rule
- **Problem description:** A shop is **open** from hour 9 up to, but not including, hour 17, which the open rule writes as `hour >= 9 && hour < 17`. Write `isClosedHour` so that it returns `true` when the shop is closed. Do **not** wrap the whole open rule in `!`: instead, negate it piece by piece. To negate a condition made of comparisons, flip each comparison (`>=` becomes `<`, `<` becomes `>=`) and swap `&&` with `||`. This is called De Morgan's rule.
- **Input:** `hour`, a whole number from 0 to 23.
- **Output:** `true` when the shop is closed, otherwise `false`.
- **Constraints:** `0 <= hour <= 23`.
- **Example:**

  ```text
  Input:  isClosedHour(8)
  Output: true
  Input:  isClosedHour(9)
  Output: false
  Input:  isClosedHour(16)
  Output: false
  Input:  isClosedHour(17)
  Output: true
  ```

- **Explanation:** Hour 8 is before opening. Hour 9 is the first open hour. Hour 16 is the last open hour. Hour 17 is the first closed hour, because the open rule says "up to but not including 17".
- **Hints:**
  - **Hint 1:** When is the shop closed? Either before it opens or from closing time on.
  - **Hint 2:** "Not (at least 9 and below 17)" becomes "below 9 or at least 17".
  - **Hint 3:** One comparison with `<`, then `||`, then one comparison with `>=`.
- **Starter code:**

  ```js
  function isClosedHour(hour) {
    // TODO: return true when the shop is closed (the opposite of hour >= 9 && hour < 17)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Guarded Average

- **Difficulty:** Intermediate
- **Concepts:** short-circuit guard, `&&`, `||`
- **Problem description:** Dividing by zero does not crash JavaScript, but it gives a bad answer: `10 / 0` is `Infinity` and `0 / 0` is `NaN`, and a bad answer like that spreads into every calculation that uses it. A **guard** stops the division from happening: `&&` does not look at its right side when the left side is `false`. Fill in `guardedAverage` so that it returns `total / count`, or `0` when `count` is `0`. Use a guard on the left of `&&`, and `||` to supply the `0`.
- **Input:** `total`, the sum of some values, and `count`, how many values there are.
- **Output:** the average, or `0` when `count` is `0`.
- **Constraints:** `count >= 0`. Tests use averages that are exact.
- **Example:**

  ```text
  Input:  guardedAverage(10, 4)
  Output: 2.5
  Input:  guardedAverage(10, 0)
  Output: 0
  Input:  guardedAverage(0, 5)
  Output: 0
  Input:  guardedAverage(-6, 3)
  Output: -2
  ```

- **Explanation:** 10 shared among 4 gives 2.5. With a count of 0 the guard fails, the division is skipped, and the fallback 0 is used. A total of 0 gives an average of 0 either way.
- **Hints:**
  - **Hint 1:** What question must be `true` before dividing is safe?
  - **Hint 2:** `guard && total / count` evaluates to `false` when the guard fails, and to the average when it passes.
  - **Hint 3:** Put that whole `&&` expression in parentheses and add `|| 0` after it, so `false` becomes `0`.
- **Starter code:**

  ```js
  function guardedAverage(total, count) {
    // TODO: return total / count, or 0 when count is 0, using && and ||
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Right-to-Left Powers

- **Difficulty:** Intermediate
- **Concepts:** associativity of `**`, parentheses, comparing two versions
- **Problem description:** Most operators of equal rank run left to right, but `**` runs **right to left**. So `2 ** 3 ** 2` means `2 ** (3 ** 2)`, which is `2 ** 9`, or `512`, while `(2 ** 3) ** 2` is `8 ** 2`, or `64`. Fill in `powerTowerGap` so that it returns the first form (written with **no** parentheses) minus the second form (written with parentheses around the first two parts).
- **Input:** `base`, `firstPower` and `secondPower`, three small whole numbers.
- **Output:** `base ** firstPower ** secondPower` minus `(base ** firstPower) ** secondPower`.
- **Constraints:** `base >= 1`, powers are at least 1, and results stay below 1000000.
- **Example:**

  ```text
  Input:  powerTowerGap(2, 3, 2)
  Output: 448
  Input:  powerTowerGap(3, 2, 2)
  Output: 0
  Input:  powerTowerGap(2, 1, 5)
  Output: -30
  Input:  powerTowerGap(1, 5, 5)
  Output: 0
  ```

- **Explanation:** For `(2, 3, 2)`: the first form is `2 ** (3 ** 2) = 512`, the second is `8 ** 2 = 64`, and `512 - 64 = 448`. For `(2, 1, 5)`: the first form is `2 ** (1 ** 5) = 2`, the second is `2 ** 5 = 32`, so the gap is `-30`.
- **Hints:**
  - **Hint 1:** Work both forms out by hand for `(2, 3, 2)` before typing.
  - **Hint 2:** Without parentheses, `**` starts from the right-hand pair.
  - **Hint 3:** Two `const` boxes, one for each form, then `return` their difference.
- **Starter code:**

  ```js
  function powerTowerGap(base, firstPower, secondPower) {
    // TODO: return (base ** firstPower ** secondPower) minus ((base ** firstPower) ** secondPower)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Quotient and Remainder

- **Difficulty:** Intermediate
- **Concepts:** `Math.trunc`, `%` with negative numbers
- **Problem description:** Dividing a whole number by another gives a **quotient** and a **remainder** that rebuild the original: `dividend = divisor * quotient + remainder`. JavaScript's `%` takes the sign of the dividend, and that pairs naturally with a quotient that **chops** the decimals (`Math.trunc`). Fill in `divideWithRemainder` so that it returns the text `'<quotient> r <remainder>'`, for example `'3 r 2'`, using `Math.trunc` for the quotient and `%` for the remainder.
- **Input:** `dividend` and `divisor`, whole numbers (either may be negative).
- **Output:** the text `'<quotient> r <remainder>'`.
- **Constraints:** `divisor` is not 0.
- **Example:**

  ```text
  Input:  divideWithRemainder(17, 5)
  Output: 3 r 2
  Input:  divideWithRemainder(-17, 5)
  Output: -3 r -2
  Input:  divideWithRemainder(17, -5)
  Output: -3 r 2
  Input:  divideWithRemainder(20, 5)
  Output: 4 r 0
  ```

- **Explanation:** `-17 / 5` is `-3.4`, and chopping gives `-3`. The remainder is `-17 - 5 * -3`, which is `-2`, and that matches `-17 % 5`. Check: `5 * -3 + -2 = -17`. For `17 / -5` the quotient is `-3` and the remainder is `2`: `-5 * -3 + 2 = 17`.
- **Hints:**
  - **Hint 1:** Work out `-17 / 5` and decide which whole number "chop the decimals" gives.
  - **Hint 2:** Use `Math.trunc` for the quotient, and `%` for the remainder, which keeps the dividend's sign.
  - **Hint 3:** Join with `+`: the quotient, then the text `' r '` (with its spaces), then the remainder.
- **Starter code:**

  ```js
  function divideWithRemainder(dividend, divisor) {
    // TODO: return the text '<quotient> r <remainder>' using Math.trunc and %
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Eighth Power in Three Steps

- **Difficulty:** Intermediate
- **Concepts:** counting operations, fewer multiplications
- **Problem description:** Multiplying a number by itself 8 times in a row (`b * b * b * b * b * b * b * b`) uses **7 multiplications**. A smarter route needs only **3**: square the number (`b * b`), square that result, and square that result again. Each squaring **doubles** the number of copies of `b` that have been multiplied together. Fill in `eighthPower` so that it returns `base` to the power of 8 using exactly three multiplications, with no `**`.
- **Input:** `base`, a number.
- **Output:** `base` multiplied by itself 8 times.
- **Constraints:** tests use small whole numbers and `0.5`.
- **Example:**

  ```text
  Input:  eighthPower(2)
  Output: 256
  Input:  eighthPower(3)
  Output: 6561
  Input:  eighthPower(0.5)
  Output: 0.00390625
  Input:  eighthPower(1)
  Output: 1
  ```

- **Explanation:** For 2: squared is 4, squared again is 16, squared once more is 256. That is `2 ** 8`, reached with three multiplications instead of seven.
- **Hints:**
  - **Hint 1:** After one squaring there are 2 copies of `base` multiplied together. How many after the second squaring?
  - **Hint 2:** Each step multiplies the previous result by itself.
  - **Hint 3:** Three `const` boxes: `base * base`, then that box times itself, then that box times itself. `return` the last one.
- **Starter code:**

  ```js
  function eighthPower(base) {
    // TODO: return base to the power 8 using exactly three multiplications
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Grid Cell Location

- **Difficulty:** Medium
- **Concepts:** `Math.floor`, `%`, flat index to row and column
- **Problem description:** A board game has a grid with a fixed number of **columns**. Its cells are numbered `0, 1, 2, ...` row by row: across the top row from left to right, then across the next row, and so on. Rows and columns are numbered from 0. Computers store grids as one long numbered line, so turning a cell number back into a row and a column is a daily task. Fill in `cellLocation` so that it returns the text `'row R, column C'`.
- **Input:** `cellNumber`, the cell's position in the numbered line, and `columns`, how many cells are in one row.
- **Output:** the text `'row <row>, column <column>'`.
- **Constraints:** `cellNumber >= 0` (whole number), `columns >= 1`.
- **Example:**

  ```text
  Input:  cellLocation(7, 4)
  Output: row 1, column 3
  Input:  cellLocation(0, 4)
  Output: row 0, column 0
  Input:  cellLocation(12, 5)
  Output: row 2, column 2
  Input:  cellLocation(3, 4)
  Output: row 0, column 3
  ```

- **Explanation:** With 4 columns, cells 0 to 3 fill row 0 and cells 4 to 7 fill row 1, so cell 7 is row 1, column 3. With 5 columns, cell 12 follows two full rows (10 cells), so it is row 2, column 2.
- **Hints:**
  - **Hint 1:** Draw a grid with 4 columns and write the cell numbers in. Where does cell 7 land?
  - **Hint 2:** Each full row uses `columns` cells. How many full rows come before the cell, and how many cells are left over?
  - **Hint 3:** The row is a whole-number division and the column is a remainder. Join them into the text with `+`.
- **Starter code:**

  ```js
  function cellLocation(cellNumber, columns) {
    // TODO: return the text 'row <row>, column <column>'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Heap Family

- **Difficulty:** Medium
- **Concepts:** index formulas with `*`, `+`, `Math.floor`
- **Problem description:** A **heap** (a tree-shaped structure from the data structures phase) is stored as one numbered line of positions starting at 0, the top. Family relations are arithmetic: the **left child** of position `p` is at `2 * p + 1`, the **right child** at `2 * p + 2`, and the **parent** at `Math.floor((p - 1) / 2)`. The top has no parent; the formula gives `-1`, which you report as it is. Fill in `heapFamily` so that it returns the text `'parent P, left L, right R'`.
- **Input:** `position`, a whole number from 0 upward.
- **Output:** the text `'parent <parent>, left <left>, right <right>'`.
- **Constraints:** `position >= 0`.
- **Example:**

  ```text
  Input:  heapFamily(1)
  Output: parent 0, left 3, right 4
  Input:  heapFamily(0)
  Output: parent -1, left 1, right 2
  Input:  heapFamily(5)
  Output: parent 2, left 11, right 12
  Input:  heapFamily(6)
  Output: parent 2, left 13, right 14
  ```

- **Explanation:** For position 5: left child `2 * 5 + 1 = 11`, right child `2 * 5 + 2 = 12`, parent `Math.floor(4 / 2) = 2`. Position 6 gives parent `Math.floor(5 / 2) = Math.floor(2.5) = 2`, so positions 5 and 6 are siblings under position 2.
- **Hints:**
  - **Hint 1:** Draw positions 0 to 6 as a tree: 0 on top, 1 and 2 below it, then 3 to 6 on the third level.
  - **Hint 2:** Children come from doubling and adding 1 or 2. Parents undo that.
  - **Hint 3:** Store the three results in `const` boxes, then join them into the text.
- **Starter code:**

  ```js
  function heapFamily(position) {
    // TODO: return the text 'parent <parent>, left <left>, right <right>'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Fewest Coins

- **Difficulty:** Medium
- **Concepts:** chained `Math.floor` and `%`, compound assignment
- **Problem description:** A cashier pays out an amount with coins worth 25, 10, 5 and 1 cent, using as few coins as possible. For these coin values the **greedy** method is best: use as many of the largest coin as fit, then repeat with what is left and the next smaller coin. Each step is a division (how many coins) and a remainder (what is left). Fill in `fewestCoins` so that it returns the smallest number of coins that make the amount.
- **Input:** `cents`, a whole number of cents.
- **Output:** the fewest number of coins (of 25, 10, 5 and 1 cent) that add up to `cents`.
- **Constraints:** `cents >= 0`.
- **Example:**

  ```text
  Input:  fewestCoins(67)
  Output: 6
  Input:  fewestCoins(25)
  Output: 1
  Input:  fewestCoins(0)
  Output: 0
  Input:  fewestCoins(99)
  Output: 9
  ```

- **Explanation:** 67 cents is 2 quarters (50), leaving 17; 1 dime (10), leaving 7; 1 nickel (5), leaving 2; and 2 pennies. That is `2 + 1 + 1 + 2 = 6` coins. For 99: 3 quarters, 2 dimes, no nickel and 4 pennies, which is 9 coins.
- **Hints:**
  - **Hint 1:** Do 67 by hand, largest coin first.
  - **Hint 2:** For one coin value: the coin count is `Math.floor(remaining / value)`, and the new remainder is `remaining % value`.
  - **Hint 3:** Keep a `let` box for what is left and another for the coin count. Whatever remains after the nickels is paid in 1-cent coins, one coin each.
- **Starter code:**

  ```js
  function fewestCoins(cents) {
    // TODO: return the fewest coins of 25, 10, 5 and 1 cent that make cents
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Clock After Minutes

- **Difficulty:** Medium
- **Concepts:** mixed units, wrap-around, `Math.floor`, `%`
- **Problem description:** A digital clock shows an hour (0 to 23) and a minute (0 to 59). Adding minutes means carrying from minutes into hours and wrapping at the end of the day. The easiest route is to convert the time to **minutes since midnight**, add, wrap with `%`, and convert back. Fill in `clockAfterMinutes` so that it returns the new time as **one number** (`hour * 100 + minute`): 9:05 becomes `905` and 0:15 becomes `15`.
- **Input:** `hour` (0 to 23), `minute` (0 to 59) and `minutesToAdd` (0 or more, possibly longer than a day).
- **Output:** the new time as `newHour * 100 + newMinute`.
- **Constraints:** `0 <= hour <= 23`, `0 <= minute <= 59`, `minutesToAdd >= 0`.
- **Example:**

  ```text
  Input:  clockAfterMinutes(23, 45, 30)
  Output: 15
  Input:  clockAfterMinutes(9, 5, 0)
  Output: 905
  Input:  clockAfterMinutes(10, 30, 90)
  Output: 1200
  Input:  clockAfterMinutes(8, 0, 2880)
  Output: 800
  ```

- **Explanation:** 23:45 plus 30 minutes is 00:15 the next day, so the answer is `0 * 100 + 15 = 15`. 10:30 plus 90 minutes is 12:00, so `1200`. Adding 2880 minutes (two whole days) leaves 8:00 unchanged.
- **Hints:**
  - **Hint 1:** Convert 23:45 to minutes since midnight. Add 30 and see whether the result is more than a day.
  - **Hint 2:** A day has `24 * 60` minutes. A name for that number is better than typing 1440 in the middle of a formula.
  - **Hint 3:** After wrapping, hours are `Math.floor(total / 60)` and minutes are `total % 60`.
- **Starter code:**

  ```js
  function clockAfterMinutes(hour, minute, minutesToAdd) {
    // TODO: return the new time as newHour * 100 + newMinute
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Multiples in a Range

- **Difficulty:** Medium
- **Concepts:** counting with `Math.floor` instead of checking each number
- **Problem description:** How many whole numbers from `low` to `high` (both included) are multiples of `divisor`? Testing every number is slow. A formula is faster: among `1, ..., n` there are `Math.floor(n / d)` multiples of `d` (from 1 to 10 the multiples of 3 are 3, 6 and 9, and `Math.floor(10 / 3)` is 3). To start at `low`, count up to `high` and **subtract** the multiples that come before `low`. Fill in `multiplesInRange`.
- **Input:** `low`, `high` and `divisor`, whole numbers.
- **Output:** how many numbers from `low` to `high` (inclusive) are multiples of `divisor`.
- **Constraints:** `1 <= low <= high` and `divisor >= 1`.
- **Example:**

  ```text
  Input:  multiplesInRange(1, 10, 3)
  Output: 3
  Input:  multiplesInRange(4, 20, 5)
  Output: 4
  Input:  multiplesInRange(6, 6, 6)
  Output: 1
  Input:  multiplesInRange(7, 11, 6)
  Output: 0
  ```

- **Explanation:** From 4 to 20 the multiples of 5 are 5, 10, 15 and 20: four of them. From 6 to 6 the single number 6 is a multiple of 6. From 7 to 11 no number is a multiple of 6 (the nearest are 6 and 12, both outside).
- **Hints:**
  - **Hint 1:** First answer: how many multiples of `divisor` are there from 1 up to `high`?
  - **Hint 2:** Then remove those that are smaller than `low`, which means counting from 1 up to `low - 1`.
  - **Hint 3:** The answer is one `Math.floor` division minus another.
- **Starter code:**

  ```js
  function multiplesInRange(low, high, divisor) {
    // TODO: return how many numbers from low to high are multiples of divisor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Sum of Multiples

- **Difficulty:** Medium
- **Concepts:** closed-form sum, `Math.floor`, counting overlaps once
- **Problem description:** Add up every number **below** `limit` that is a multiple of 3 or 5. Below 10 those numbers are 3, 5, 6 and 9, which add up to 23. Testing every number would need a loop; two facts give a shortcut instead. First, the multiples of `d` below `limit` are `d, 2d, ..., m * d` with `m = Math.floor((limit - 1) / d)`, and their sum is `d * m * (m + 1) / 2`. Second, a multiple of both 3 and 5 is a multiple of 15, and both the 3s and the 5s include it, so subtract the sum of the multiples of 15 once. Fill in `sumMultiplesThreeOrFive`.
- **Input:** `limit`, a whole number.
- **Output:** the sum of all multiples of 3 or 5 that are smaller than `limit`.
- **Constraints:** `limit >= 1`.
- **Example:**

  ```text
  Input:  sumMultiplesThreeOrFive(10)
  Output: 23
  Input:  sumMultiplesThreeOrFive(1000)
  Output: 233168
  Input:  sumMultiplesThreeOrFive(1)
  Output: 0
  Input:  sumMultiplesThreeOrFive(16)
  Output: 60
  ```

- **Explanation:** Below 16 the numbers are 3, 5, 6, 9, 10, 12 and 15, which add up to 60 (15 is counted once). By formula: the 3s give `3 * 5 * 6 / 2 = 45`, the 5s give `5 * 3 * 4 / 2 = 30`, the 15s give `15 * 1 * 2 / 2 = 15`, and `45 + 30 - 15 = 60`.
- **Hints:**
  - **Hint 1:** Do `limit = 10` by hand first, and note which numbers are counted twice if you add the 3s and the 5s separately.
  - **Hint 2:** For one divisor `d`: `m = Math.floor((limit - 1) / d)` and the sum is `d * m * (m + 1) / 2`.
  - **Hint 3:** Work out that sum for 3, for 5 and for 15, then `sum3 + sum5 - sum15`.
- **Starter code:**

  ```js
  function sumMultiplesThreeOrFive(limit) {
    // TODO: return the sum of the multiples of 3 or 5 that are below limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Fizz-Buzz Without an if

- **Difficulty:** Medium
- **Concepts:** `&&` and `||` returning values, short-circuit evaluation
- **Problem description:** Fizz-Buzz is a famous warm-up. For a number, return `'FizzBuzz'` if it is a multiple of 15, `'Fizz'` if it is a multiple of 3, `'Buzz'` if it is a multiple of 5, and otherwise the number itself **as text**. The `if` statement is not available yet, but operators can choose. Remember that `&&` and `||` hand back one of their operands: `test && 'Fizz'` evaluates to `'Fizz'` when the test is true and to `false` when it is not, and `||` hands back its first truthy operand. Fill in `fizzBuzzWord`.
- **Input:** `number`, a whole number.
- **Output:** one of `'FizzBuzz'`, `'Fizz'`, `'Buzz'`, or the number as text.
- **Constraints:** `number >= 1`.
- **Example:**

  ```text
  Input:  fizzBuzzWord(15)
  Output: FizzBuzz
  Input:  fizzBuzzWord(9)
  Output: Fizz
  Input:  fizzBuzzWord(10)
  Output: Buzz
  Input:  fizzBuzzWord(7)
  Output: 7
  ```

- **Explanation:** 15 divides by both 3 and 5. 9 divides only by 3. 10 divides only by 5. 7 divides by neither, so the answer is the text `'7'`.
- **Hints:**
  - **Hint 1:** Which of the three tests must be considered first, and why? (15 is also a multiple of 3 and of 5.)
  - **Hint 2:** `number % 3 === 0 && 'Fizz'` evaluates to `'Fizz'` or `false`. A `false` is falsy, so `||` moves on to the next piece.
  - **Hint 3:** Join the three pieces in the right order with `||`, and finish with `String(number)` as the backup.
- **Starter code:**

  ```js
  function fizzBuzzWord(number) {
    // TODO: return 'FizzBuzz', 'Fizz', 'Buzz' or the number as text, without using if
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Duration as Text

- **Difficulty:** Medium
- **Concepts:** splitting into units with `Math.floor` and `%`, named constants
- **Problem description:** A video player shows a clip's length. Split a number of seconds into **days, hours, minutes and seconds**. The method repeats at every level: take the whole number of the biggest unit with `Math.floor`, keep what is left with `%`, and go on to the next smaller unit. Name the unit sizes (`SECONDS_PER_HOUR`) instead of burying `3600` in a formula. Fill in `durationText` so that it returns text such as `'1d 2h 3m 4s'`.
- **Input:** `totalSeconds`, a whole number of seconds.
- **Output:** the text `'<days>d <hours>h <minutes>m <seconds>s'`, always showing all four parts.
- **Constraints:** `totalSeconds >= 0`.
- **Example:**

  ```text
  Input:  durationText(93784)
  Output: 1d 2h 3m 4s
  Input:  durationText(59)
  Output: 0d 0h 0m 59s
  Input:  durationText(3600)
  Output: 0d 1h 0m 0s
  Input:  durationText(86400)
  Output: 1d 0h 0m 0s
  ```

- **Explanation:** 93784 seconds is one day (86400) with 7384 left; 7384 is 2 hours (7200) with 184 left; 184 is 3 minutes (180) with 4 seconds left.
- **Hints:**
  - **Hint 1:** Peel off the biggest unit first. How many whole days are in `93784` seconds, and how many seconds remain?
  - **Hint 2:** Repeat the pair "whole units, then remainder" for hours and for minutes. The final remainder is the seconds.
  - **Hint 3:** Use a `let` box for what remains, and update it with `%=` after each unit. Join the four parts with `+`.
- **Starter code:**

  ```js
  function durationText(totalSeconds) {
    // TODO: return the text '<days>d <hours>h <minutes>m <seconds>s'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Real Calendar Date

- **Difficulty:** Medium
- **Concepts:** many conditions, named booleans, `&&`, `||`, `!`, parentheses
- **Problem description:** A form asks for a month number and a day and must reject impossible dates. Use a year that is **not** a leap year, so February has 28 days; April, June, September and November have 30; every other month has 31. A date is real if the month is 1 to 12, the day is at least 1, and the day fits the month's length. Keep it readable: name each small question in a `const` box, then combine the boxes at the end, with parentheses around the `||` group. Fill in `isRealDate`.
- **Input:** `month` and `day`, whole numbers.
- **Output:** `true` for a real date, otherwise `false`.
- **Constraints:** both inputs are whole numbers (possibly outside the valid ranges).
- **Example:**

  ```text
  Input:  isRealDate(2, 28)
  Output: true
  Input:  isRealDate(2, 29)
  Output: false
  Input:  isRealDate(4, 31)
  Output: false
  Input:  isRealDate(12, 31)
  Output: true
  Input:  isRealDate(13, 1)
  Output: false
  ```

- **Explanation:** February has only 28 days here, so the 29th is rejected. April has 30 days, so the 31st is rejected. December has 31 days. There is no month 13.
- **Hints:**
  - **Hint 1:** Sort the months into three groups by length: February, the four 30-day months, and the rest.
  - **Hint 2:** For each group, write "the month is in the group **and** the day fits the group's length".
  - **Hint 3:** The date is real if the month number is valid **and** the day is at least 1 **and** (one of the three groups fits). Put the `||` group in parentheses.
- **Starter code:**

  ```js
  function isRealDate(month, day) {
    // TODO: return true for real dates in a non-leap year
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Fair Shares

- **Difficulty:** Medium
- **Concepts:** spreading a remainder, comparison to a number, `Number(true)`
- **Problem description:** A system spreads `totalItems` jobs over `bucketCount` workers (buckets numbered from 0) as evenly as possible. Every bucket gets `Math.floor(totalItems / bucketCount)` jobs, and the leftover `totalItems % bucketCount` jobs go **one each to the first buckets**. With 10 jobs and 3 buckets the shares are 4, 3 and 3. Fill in `itemsInBucket` so that it returns how many jobs one bucket receives. A comparison such as `bucketNumber < extraItems` evaluates to `true` or `false`, and `Number(true)` is `1` while `Number(false)` is `0`.
- **Input:** `totalItems`, `bucketCount` and `bucketNumber` (whole numbers, the bucket numbered from 0).
- **Output:** the number of items that bucket receives.
- **Constraints:** `totalItems >= 0`, `bucketCount >= 1`, `0 <= bucketNumber < bucketCount`.
- **Example:**

  ```text
  Input:  itemsInBucket(10, 3, 0)
  Output: 4
  Input:  itemsInBucket(10, 3, 2)
  Output: 3
  Input:  itemsInBucket(2, 5, 1)
  Output: 1
  Input:  itemsInBucket(2, 5, 2)
  Output: 0
  ```

- **Explanation:** 10 jobs over 3 buckets is 3 each with 1 left over, and bucket 0 takes that extra one (4), while buckets 1 and 2 stay at 3. With 2 jobs over 5 buckets, nobody gets a base share, and the 2 leftover jobs go to buckets 0 and 1.
- **Hints:**
  - **Hint 1:** Split the work into the base share every bucket gets and the extras.
  - **Hint 2:** How many extras are there, and which bucket numbers receive one?
  - **Hint 3:** A bucket gets an extra when its number is less than the count of extras. Add `Number(thatComparison)` to the base share.
- **Starter code:**

  ```js
  function itemsInBucket(totalItems, bucketCount, bucketNumber) {
    // TODO: return how many items the given bucket receives
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can say what `%` gives, and rebuild a number from its quotient and remainder.
- [ ] I can choose between `Math.floor`, `Math.trunc`, `Math.ceil` and `Math.round`, including for negative numbers.
- [ ] I can use `%` for even or odd, last digit, wrap-around and divisibility, forwards and backwards.
- [ ] I can rewrite `+=`, `*=` and `++` as plain assignments, and say what `n++` and `++n` evaluate to.
- [ ] I can write a range check with `&&`, and explain why `1 < x < 10` is wrong.
- [ ] I can negate a condition by flipping each comparison and swapping `&&` with `||`.
- [ ] I can explain short-circuiting, and use it as a guard against dividing by zero.
- [ ] I can say when `||` and `??` differ, and use `??=`.
- [ ] I can evaluate a mixed expression by hand with the precedence table, and add parentheses where a reader could hesitate.
- [ ] I can turn index and clock problems into `Math.floor` and `%` formulas, and test their boundaries.

## Solutions and Explanations

### Solution 01: Cube It

```js
const assert = require('node:assert/strict');

function cubeVolume(side) {
  return side ** 3;
}

assert.equal(cubeVolume(3), 27);
assert.equal(cubeVolume(0.5), 0.125); // additional test: a decimal edge
assert.equal(cubeVolume(0), 0); // edge case: no edge, no volume
console.log('Solution 01: all tests passed');
```

**Approach:** `side ** 3` multiplies `side` by itself three times. The right side of `return` is an expression, so it is worked out first and the single value handed back.

**Dry run:** the call `cubeVolume(3)`.

| Step | What happens | `side` | Handed back |
|---|---|---|---|
| 1 | The call starts; `side` is filled with the input. | 3 | |
| 2 | `side ** 3` works out `3 * 3 * 3`. | 3 | |
| 3 | `return` hands back 27 and the function ends. | 3 | 27 |

**Time complexity:** O(1). One power operation, whatever the number.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `0 ** 3` is `0`. Decimals such as `0.5` stay exact because halves are stored exactly.

**Additional test:** `cubeVolume(0.5)` returns `0.125` (also asserted in the code above).

### Solution 02: Cookies Left Over

```js
const assert = require('node:assert/strict');

function cookiesLeftOver(cookies, children) {
  return cookies % children;
}

assert.equal(cookiesLeftOver(17, 5), 2);
assert.equal(cookiesLeftOver(20, 5), 0);
assert.equal(cookiesLeftOver(3, 5), 3); // edge case: fewer cookies than children
assert.equal(cookiesLeftOver(0, 4), 0); // additional test: no cookies at all
console.log('Solution 02: all tests passed');
```

**Approach:** `%` returns what remains after taking away as many whole copies of the right number as fit. Five children fit into 17 cookies three whole times (15), and `17 - 15 = 2` remain.

**Dry run:** the call `cookiesLeftOver(17, 5)`.

| Step | What happens | `cookies` | `children` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. | 17 | 5 | |
| 2 | `17 % 5`: 5 fits 3 times (15), leftover 2. | 17 | 5 | |
| 3 | `return` hands back the leftover. | 17 | 5 | 2 |

**Time complexity:** O(1). One remainder operation.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A perfect share leaves 0. When `cookies < children` nobody gets a cookie, so the remainder is all of `cookies`.

**Additional test:** `cookiesLeftOver(0, 4)` returns `0` (also asserted in the code above).

### Solution 03: Boxes That Fill Up

```js
const assert = require('node:assert/strict');

function fullBoxes(items, boxCapacity) {
  return Math.floor(items / boxCapacity);
}

assert.equal(fullBoxes(47, 12), 3);
assert.equal(fullBoxes(11, 12), 0); // edge case: not enough for one box
assert.equal(fullBoxes(24, 12), 2); // additional test: an exact fit
console.log('Solution 03: all tests passed');
```

**Approach:** `/` gives the exact answer, decimals included, so `47 / 12` is about 3.92. `Math.floor` rounds down to the whole number of times the capacity fits. Rounding down (not to the nearest) matters: 3.92 boxes does not mean 4 full boxes.

**Dry run:** the call `fullBoxes(47, 12)`.

| Step | What happens | `items` | `boxCapacity` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. | 47 | 12 | |
| 2 | `items / boxCapacity` is `47 / 12`, about 3.92. | 47 | 12 | |
| 3 | `Math.floor(3.92...)` is 3, and `return` hands it back. | 47 | 12 | 3 |

**Time complexity:** O(1). One division and one rounding.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Fewer items than the capacity gives `0`. An exact fit (24 and 12) gives `2` and not `1`, because the division is exactly `2`.

**Additional test:** `fullBoxes(24, 12)` returns `2` (also asserted in the code above).

### Solution 04: Chop Off the Decimals

```js
const assert = require('node:assert/strict');

function wholePart(number) {
  return Math.trunc(number);
}

assert.equal(wholePart(3.7), 3);
assert.equal(wholePart(-3.7), -3);
assert.equal(wholePart(0.9), 0); // edge case: no whole part at all
assert.equal(wholePart(5), 5); // additional test: already whole
assert.equal(Math.floor(-3.7), -4); // for comparison: floor moves down, trunc moves toward zero
console.log('Solution 04: all tests passed');
```

**Approach:** `Math.trunc` removes everything after the decimal point, which moves the number toward zero. `Math.floor` moves toward negative infinity, so it would turn `-3.7` into `-4`. The last assertion shows that difference.

**Dry run:** the call `wholePart(-3.7)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | -3.7 | |
| 2 | `Math.trunc(-3.7)` chops off `.7`, leaving -3. | -3.7 | |
| 3 | `return` hands back -3 (`Math.floor` would have given -4). | -3.7 | -3 |

**Time complexity:** O(1). One call to a built-in tool.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A whole number is unchanged. The tests avoid values between `-1` and `0`, where `Math.trunc` returns `-0`, a special zero that `assert.equal` treats as different from `0`.

**Additional test:** `wholePart(5)` returns `5` (also asserted in the code above).

### Solution 05: Next in Line

```js
const assert = require('node:assert/strict');

function nextTicketNumber(currentNumber) {
  let nextNumber = currentNumber;
  nextNumber++;
  return nextNumber;
}

assert.equal(nextTicketNumber(7), 8);
assert.equal(nextTicketNumber(0), 1);
assert.equal(nextTicketNumber(-1), 0); // edge case: crossing zero
assert.equal(nextTicketNumber(99), 100); // additional test: a new digit appears
console.log('Solution 05: all tests passed');
```

**Approach:** `nextNumber++` is shorthand for `nextNumber = nextNumber + 1`. Written alone on its own line, the increment only changes the box. The box has to be a `let` because its value changes. Copying the input into a fresh box leaves the original input untouched.

**Dry run:** the call `nextTicketNumber(7)`.

| Step | Line | `currentNumber` | `nextNumber` |
|---|---|---|---|
| 1 | call `nextTicketNumber(7)` | 7 | (none) |
| 2 | `let nextNumber = currentNumber;` | 7 | 7 |
| 3 | `nextNumber++;` | 7 | 8 |
| 4 | `return nextNumber;` hands back 8 | 7 | 8 |

**Time complexity:** O(1). One increment.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Negative numbers work (`-1` becomes `0`), and the digit count may grow (99 becomes 100).

**Additional test:** `nextTicketNumber(99)` returns `100` (also asserted in the code above).

### Solution 06: Old Enough

```js
const assert = require('node:assert/strict');

function isAdult(age) {
  return age >= 18;
}

assert.equal(isAdult(18), true); // the boundary itself counts
assert.equal(isAdult(17), false);
assert.equal(isAdult(40), true);
assert.equal(isAdult(0), false); // edge case: the smallest age
console.log('Solution 06: all tests passed');
```

**Approach:** A comparison already evaluates to a boolean, so the function returns it directly with no extra steps. `>=` is the inclusive operator: `18 >= 18` is `true`. With `>` an 18-year-old would be refused, which is a classic boundary bug.

**Dry run:** the call `isAdult(18)`.

| Step | What happens | `age` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 18 | |
| 2 | `age >= 18` is `18 >= 18`, so `true`. | 18 | |
| 3 | `return` hands back `true`. | 18 | true |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 17 is the largest age that fails and 18 the smallest that passes, so test both sides of the boundary.

**Additional test:** `isAdult(0)` returns `false` (also asserted in the code above).

### Solution 07: The Opposite

```js
const assert = require('node:assert/strict');

function isDoorClosed(isDoorOpen) {
  return !isDoorOpen;
}

assert.equal(isDoorClosed(true), false);
assert.equal(isDoorClosed(false), true);
assert.equal(isDoorClosed(isDoorClosed(true)), true); // additional test: flipping twice
console.log('Solution 07: all tests passed');
```

**Approach:** `!` flips a boolean. The function states the question in the opposite direction: instead of storing a second fact ("is it closed?"), it derives it from the first. One fact stored once cannot disagree with itself.

**Dry run:** the call `isDoorClosed(true)`, then the outer call from the third test.

| Step | What happens | `isDoorOpen` | Handed back |
|---|---|---|---|
| 1 | `isDoorClosed(true)` starts. | true | |
| 2 | `!true` evaluates to `false`. | true | false |
| 3 | The outer call `isDoorClosed(false)` starts with the returned value. | false | |
| 4 | `!false` evaluates to `true`. | false | true |

**Time complexity:** O(1). One flip.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** There are only two inputs, and both are tested. The double-flip test shows that `!` undoes itself.

**Additional test:** `isDoorClosed(isDoorClosed(true))` returns `true` (also asserted in the code above).

### Solution 08: Both Must Be True

```js
const assert = require('node:assert/strict');

function canRideCoaster(heightCm, ageYears) {
  const isTallEnough = heightCm >= 120;
  const isOldEnough = ageYears >= 8;
  return isTallEnough && isOldEnough;
}

assert.equal(canRideCoaster(130, 10), true);
assert.equal(canRideCoaster(130, 7), false);
assert.equal(canRideCoaster(120, 8), true); // edge case: exactly on both boundaries
assert.equal(canRideCoaster(110, 12), false); // additional test: old enough but too short
console.log('Solution 08: all tests passed');
```

**Approach:** Each rule is its own comparison, stored in a named boolean so the last line reads like the rule. `&&` is `true` only when both sides are. Because `&&` stops early, a rider who is too short never has their age examined.

**Dry run:** the call `canRideCoaster(130, 7)`.

| Step | Line | `heightCm` | `ageYears` | `isTallEnough` | `isOldEnough` |
|---|---|---|---|---|---|
| 1 | call `canRideCoaster(130, 7)` | 130 | 7 | (none) | (none) |
| 2 | `const isTallEnough = heightCm >= 120;` | 130 | 7 | true | (none) |
| 3 | `const isOldEnough = ageYears >= 8;` | 130 | 7 | true | false |
| 4 | `return isTallEnough && isOldEnough;` is `true && false`, so false | 130 | 7 | true | false |

**Time complexity:** O(1). Two comparisons and one `&&`.

**Space complexity:** O(1) auxiliary. Two boolean boxes.

**Edge cases:** Test exactly 120 and exactly 8 (they pass), and failing each rule on its own.

**Additional test:** `canRideCoaster(110, 12)` returns `false` (also asserted in the code above).

### Solution 09: Either One Will Do

```js
const assert = require('node:assert/strict');

function isWeekendDay(dayNumber) {
  return dayNumber === 6 || dayNumber === 7;
}

assert.equal(isWeekendDay(6), true);
assert.equal(isWeekendDay(7), true);
assert.equal(isWeekendDay(3), false);
assert.equal(isWeekendDay(1), false); // edge case: the first day of the week
console.log('Solution 09: all tests passed');
```

**Approach:** Two separate questions joined by `||`: "is it 6?" or "is it 7?". The shorter-looking `dayNumber === 6 || 7` would be a bug: `||` hands back its right side when the left is `false`, and a bare `7` is truthy, so every day other than 6 would give `7` (truthy).

**Dry run:** the calls `isWeekendDay(7)` and `isWeekendDay(3)`.

| Step | Call | `7 === 6` / `3 === 6` | Second question | Handed back |
|---|---|---|---|---|
| 1 | `isWeekendDay(7)` | `7 === 6` is false, so `\|\|` goes on | `7 === 7` is true | true |
| 2 | `isWeekendDay(3)` | `3 === 6` is false, so `\|\|` goes on | `3 === 7` is false | false |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** For 6 the right side is never checked (short-circuit). Days 1 and 5 are the nearest weekdays on each side.

**Additional test:** `isWeekendDay(1)` returns `false` (also asserted in the code above).

### Solution 10: Number Machine

```js
const assert = require('node:assert/strict');

function numberMachine(start) {
  let value = start;
  value **= 2;
  value += 4;
  value %= 7;
  value *= 10;
  return value;
}

assert.equal(numberMachine(5), 10);
assert.equal(numberMachine(3), 60);
assert.equal(numberMachine(0), 40); // edge case: zero squared is zero
assert.equal(numberMachine(1), 50); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** One `let` box carries the number through the four steps. Each compound operator reads the box, works out the right side, and stores the answer back in the same box. The order matters: taking the remainder before adding 4 would give a different answer.

**Dry run:** the call `numberMachine(5)`.

| Step | Line | `value` |
|---|---|---|
| 1 | `let value = start;` | 5 |
| 2 | `value **= 2;` (5 squared) | 25 |
| 3 | `value += 4;` | 29 |
| 4 | `value %= 7;` (29 minus 28) | 1 |
| 5 | `value *= 10;` | 10 |

**Time complexity:** O(1). Four operations, whatever the input.

**Space complexity:** O(1) auxiliary. One box.

**Edge cases:** A start of 0 gives `0`, then `4`, then `4 % 7 = 4`, then `40`. The remainder step always lands between 0 and 6, so every answer is one of 0, 10, 20, up to 60.

**Additional test:** `numberMachine(1)` returns `50` (also asserted in the code above).

### Solution 11: Average With Parentheses

```js
const assert = require('node:assert/strict');

function averageOfThree(first, second, third) {
  return (first + second + third) / 3;
}

assert.equal(averageOfThree(3, 4, 5), 4);
assert.equal(averageOfThree(2.5, 3.5, 6), 4);
assert.equal(averageOfThree(0, 0, 0), 0); // edge case: all zeros
assert.equal(averageOfThree(-3, 0, 3), 0); // additional test: negatives cancel out
console.log('Solution 11: all tests passed');
```

**Approach:** The parentheses make the sum happen first, and only then is the group divided by 3. Without them, `/` (rank 5) outranks `+` (rank 6) and the expression would divide only `third`.

**Dry run:** the call `averageOfThree(3, 4, 5)`, then the same numbers without parentheses.

| Step | Expression being worked out | Result |
|---|---|---|
| 1 | `(first + second + third)` is `(3 + 4 + 5)`: `3 + 4`, then `7 + 5` | 12 |
| 2 | `12 / 3` | 4 |
| bug | `first + second + third / 3`: `5 / 3` first, then `3 + 4 + 1.67` | about 8.67 |

**Time complexity:** O(1). Three operations.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** All zeros give 0, and negative inputs may cancel out. Averages that are not exact (such as `1, 2, 4`) produce a long decimal, so the tests choose exact ones.

**Additional test:** `averageOfThree(-3, 0, 3)` returns `0` (also asserted in the code above).

### Solution 12: Even or Not

```js
const assert = require('node:assert/strict');

function isEvenNumber(number) {
  return number % 2 === 0;
}

assert.equal(isEvenNumber(10), true);
assert.equal(isEvenNumber(7), false);
assert.equal(isEvenNumber(0), true); // edge case: zero is even
assert.equal(isEvenNumber(1), false); // additional test: the smallest odd number
console.log('Solution 12: all tests passed');
```

**Approach:** An even number shares equally between two, so the remainder is 0. `%` has a higher rank than `===`, so `number % 2` is worked out first, and its result is then compared with 0.

**Dry run:** the call `isEvenNumber(7)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 7 | |
| 2 | `number % 2` is `7 % 2`: 2 fits 3 times (6), leftover 1. | 7 | |
| 3 | `1 === 0` is `false`, handed back. | 7 | false |

**Time complexity:** O(1). One remainder and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Zero is even, and 1 is the smallest odd number. This version assumes `number >= 0`; Problem 22 deals with negative numbers.

**Additional test:** `isEvenNumber(1)` returns `false` (also asserted in the code above).

### Solution 13: Last Digit

```js
const assert = require('node:assert/strict');

function lastDigit(number) {
  return number % 10;
}

assert.equal(lastDigit(1234), 4);
assert.equal(lastDigit(7), 7); // edge case: a single digit
assert.equal(lastDigit(50), 0); // edge case: ends in zero
assert.equal(lastDigit(99), 9); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Splitting a number into whole tens and units, the units are the remainder after dividing by 10. `1234 = 123 * 10 + 4`, so `1234 % 10` is `4`.

**Dry run:** the call `lastDigit(1234)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 1234 | |
| 2 | `1234 % 10`: ten fits 123 times (1230), leftover 4. | 1234 | |
| 3 | `return` hands back 4. | 1234 | 4 |

**Time complexity:** O(1). One remainder.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A single digit is its own last digit. A number ending in zero gives `0`. Negative numbers are excluded, because their remainder would be negative.

**Additional test:** `lastDigit(99)` returns `9` (also asserted in the code above).

### Solution 14: Drop the Last Digit

```js
const assert = require('node:assert/strict');

function dropLastDigit(number) {
  return Math.floor(number / 10);
}

assert.equal(dropLastDigit(1234), 123);
assert.equal(dropLastDigit(7), 0); // edge case: nothing remains
assert.equal(dropLastDigit(50), 5);
assert.equal(dropLastDigit(100), 10); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** `number / 10` shifts the digits one place right and leaves a decimal part (`123.4`). `Math.floor` rounds that part away. This is the "quotient" half of the split, and `number % 10` is the "remainder" half: `1234` is rebuilt as `123 * 10 + 4`.

**Dry run:** the call `dropLastDigit(1234)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 1234 | |
| 2 | `number / 10` is `123.4`. | 1234 | |
| 3 | `Math.floor(123.4)` is 123, and `return` hands it back. | 1234 | 123 |

**Time complexity:** O(1). One division and one rounding.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A one-digit number becomes `0`. A number ending in zero divides exactly, so no rounding happens. Negative inputs are excluded.

**Additional test:** `dropLastDigit(100)` returns `10` (also asserted in the code above).

### Solution 15: Guest Fallback

```js
const assert = require('node:assert/strict');

function defaultName(name) {
  return name || 'Guest';
}

assert.equal(defaultName('Maya'), 'Maya');
assert.equal(defaultName(''), 'Guest');
assert.equal(defaultName(' '), ' '); // edge case: one space is a real character
assert.equal(defaultName('0'), '0'); // additional test: the text '0' is truthy
console.log('Solution 15: all tests passed');
```

**Approach:** `name || 'Guest'` hands back `name` when it is truthy and `'Guest'` otherwise. Among strings, only the empty string is falsy. That makes `||` right for "empty means missing". It would be wrong if an empty string were a valid answer, and Problem 16 shows the operator for that case.

**Dry run:** the calls `defaultName('')` and `defaultName('Maya')`.

| Step | Call | Left side truthy? | `\|\|` evaluates to |
|---|---|---|---|
| 1 | `defaultName('')` | no (empty string is falsy) | the right side, `'Guest'` |
| 2 | `defaultName('Maya')` | yes | the left side, `'Maya'` (right side never looked at) |

**Time complexity:** O(1). One truthiness check.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `' '` and `'0'` are non-empty strings, so they are truthy and kept. Only `''` triggers the fallback.

**Additional test:** `defaultName('0')` returns `'0'` (also asserted in the code above).

### Solution 16: Zero Is a Real Volume

```js
const assert = require('node:assert/strict');

function volumeSetting(savedVolume) {
  return savedVolume ?? 50;
}

assert.equal(volumeSetting(undefined), 50);
assert.equal(volumeSetting(null), 50);
assert.equal(volumeSetting(0), 0); // edge case: a muted volume must be kept
assert.equal(volumeSetting(30), 30);
assert.equal(0 || 50, 50); // additional test: this is what || would have done to the muted 0
console.log('Solution 16: all tests passed');
```

**Approach:** `a ?? b` evaluates to `b` only when `a` is `null` or `undefined`. A saved `0` is a real choice, so `??` keeps it. `||` would treat `0` as "missing" because 0 is falsy, silently turning a muted app into one at volume 50.

**Dry run:** the calls `volumeSetting(undefined)` and `volumeSetting(0)`.

| Step | Call | Left side is `null` or `undefined`? | `??` evaluates to |
|---|---|---|---|
| 1 | `volumeSetting(undefined)` | yes | the backup `50` |
| 2 | `volumeSetting(0)` | no (0 is a real value) | the left side, `0` |

**Time complexity:** O(1). One check.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `0` is the important one. `null` and `undefined` behave the same here.

**Additional test:** `0 || 50` evaluates to `50`, which shows the bug that `??` avoids (also asserted in the code above).

### Solution 17: Old Value, New Value

```js
const assert = require('node:assert/strict');

function incrementReport(start) {
  let box = start;
  const oldValue = box++;
  return oldValue + ' then ' + box;
}

assert.equal(incrementReport(5), '5 then 6');
assert.equal(incrementReport(0), '0 then 1');
assert.equal(incrementReport(-2), '-2 then -1'); // edge case: crossing below zero
assert.equal(incrementReport(99), '99 then 100');

// additional test: prefix ++ hands back the NEW value instead
let prefixBox = 5;
const prefixValue = ++prefixBox;
assert.equal(prefixValue, 6);
console.log('Solution 17: all tests passed');
```

**Approach:** Postfix `box++` evaluates to the value the box held **before** the change, and then the box grows. Storing that value in `oldValue` keeps the old number; `box` itself now holds the new one. The `+` joins a number to text, so each piece turns into text and the result is a string.

**Dry run:** the call `incrementReport(5)`.

| Step | Line | `box` | `oldValue` |
|---|---|---|---|
| 1 | `let box = start;` | 5 | (none) |
| 2 | `const oldValue = box++;` (the expression is 5, then the box grows) | 6 | 5 |
| 3 | `return oldValue + ' then ' + box;` is `'5' + ' then ' + 6`, giving `'5 then 6'` | 6 | 5 |

**Time complexity:** O(1). One increment and two joins.

**Space complexity:** O(1) auxiliary. Two boxes and a short result text.

**Edge cases:** Negative starts work. Writing `++box` instead would hand back the new value, so the report would say `'6 then 6'`.

**Additional test:** `++prefixBox` evaluates to `6` (also asserted in the code above).

### Solution 18: Fix the Range Check

```js
const assert = require('node:assert/strict');

function isOneToTen(number) {
  return 1 <= number && number <= 10;
}

assert.equal(isOneToTen(5), true);
assert.equal(isOneToTen(50), false);
assert.equal(isOneToTen(1), true); // edge case: the lower boundary
assert.equal(isOneToTen(10), true); // edge case: the upper boundary
assert.equal(isOneToTen(0), false);
assert.equal(isOneToTen(11), false);
console.log('Solution 18: all tests passed');
```

**Approach:** Two separate comparisons, one for each end of the range, joined by `&&`. Each comparison is a complete question with its own `true` or `false`. `&&` is `true` only when both are, so the number must be at least 1 and at most 10.

**Dry run:** the call `isOneToTen(50)`, then the buggy line.

| Step | Expression | Value |
|---|---|---|
| 1 | `1 <= number` is `1 <= 50` | true |
| 2 | `number <= 10` is `50 <= 10` | false |
| 3 | `true && false` | false (handed back) |
| bug | `1 <= 50` gives `true`; then `true <= 10` compares `1 <= 10` | true (wrong) |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Test both boundaries (1 and 10 pass) and the values just outside (0 and 11 fail). The buggy line accepts 0 and 11 too.

**Additional test:** `isOneToTen(11)` returns `false` (also asserted in the code above).

### Solution 19: Fix the Bang

```js
const assert = require('node:assert/strict');

function isNotOverFive(number) {
  return !(number > 5);
}

assert.equal(isNotOverFive(3), true);
assert.equal(isNotOverFive(5), true); // edge case: exactly five is not over five
assert.equal(isNotOverFive(9), false);
assert.equal(isNotOverFive(0), true); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** `!` flips only the value right after it, so the parentheses make that value the whole comparison `number > 5`. The comparison is worked out to `true` or `false`, and then `!` flips it. Without parentheses, `!number` happens first and produces a boolean that has nothing to do with the number's size.

**Dry run:** the call `isNotOverFive(9)`, then the buggy line.

| Step | Expression | Value |
|---|---|---|
| 1 | `number > 5` is `9 > 5` | true |
| 2 | `!true` | false (handed back) |
| bug | `!number` is `!9`, which is `false`; then `false > 5` compares `0 > 5` | false |

**Time complexity:** O(1). One comparison and one flip.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 5 is the boundary: `5 > 5` is `false`, so the flip gives `true`. The buggy version also returns `false` for 3, 5 and 0, which are exactly the cases that should be `true`.

**Additional test:** `isNotOverFive(0)` returns `true` (also asserted in the code above).

#### Improved approach: flip the comparison

```js
const assert = require('node:assert/strict');

function isNotOverFive(number) {
  return number <= 5;
}

assert.equal(isNotOverFive(3), true);
assert.equal(isNotOverFive(5), true);
assert.equal(isNotOverFive(9), false);
console.log('Solution 19 (improved): all tests passed');
```

**Trade-offs:** "Not greater than 5" is the same as "at most 5", so the `!` is not needed. This is shorter and has no precedence trap. Use `!(...)` when the condition is long and you want to keep its original wording; use the flipped comparison when it is short.

### Solution 20: Triangle Inequality

```js
const assert = require('node:assert/strict');

function isValidTriangle(sideA, sideB, sideC) {
  const abBeatsC = sideA + sideB > sideC;
  const acBeatsB = sideA + sideC > sideB;
  const bcBeatsA = sideB + sideC > sideA;
  return abBeatsC && acBeatsB && bcBeatsA;
}

assert.equal(isValidTriangle(3, 4, 5), true);
assert.equal(isValidTriangle(1, 2, 3), false); // edge case: two sticks exactly as long as the third
assert.equal(isValidTriangle(1, 1, 5), false);
assert.equal(isValidTriangle(5, 5, 5), true);
assert.equal(isValidTriangle(5, 3, 4), true); // additional test: the order of the inputs does not matter
console.log('Solution 20: all tests passed');
```

**Approach:** The addition is worked out before each `>` (rank 6 before rank 7), so no parentheses are needed. All three pair checks are named, and `&&` requires every one of them. Checking all three is required: for `(5, 1, 1)` the first two checks pass (`5 + 1 > 1`), yet the two short sticks cannot reach across the long one, and only the third check catches that.

**Dry run:** the call `isValidTriangle(1, 2, 3)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `abBeatsC` | `1 + 2 > 3` is `3 > 3` | false |
| 2 | `acBeatsB` | `1 + 3 > 2` is `4 > 2` | true |
| 3 | `bcBeatsA` | `2 + 3 > 1` is `5 > 1` | true |
| 4 | `abBeatsC && acBeatsB && bcBeatsA` | `false && ...` | false |

**Time complexity:** O(1). Three additions and three comparisons.

**Space complexity:** O(1) auxiliary. Three boolean boxes.

**Edge cases:** Exactly equal (`3 > 3` is false) makes a flat "triangle", so strict `>` is required. Equal sides (5, 5, 5) pass.

**Additional test:** `isValidTriangle(5, 3, 4)` returns `true` (also asserted in the code above).

### Solution 21: Which Plus Is It

```js
const assert = require('node:assert/strict');

function sumLabel(first, second) {
  return 'Sum: ' + (first + second);
}

assert.equal(sumLabel(2, 3), 'Sum: 5');
assert.equal(sumLabel(10, 20), 'Sum: 30');
assert.equal(sumLabel(-2, 5), 'Sum: 3'); // edge case: a negative number
assert.equal('Sum: ' + 2 + 3, 'Sum: 23'); // additional test: the trap without parentheses
console.log('Solution 21: all tests passed');
```

**Approach:** Parentheses are worked out first, so `(first + second)` adds two numbers into one number. Only then does the outer `+` meet the text and join. Without the parentheses, `+` goes left to right: `'Sum: ' + first` is already text, so `+ second` would join a second piece of text.

**Dry run:** the call `sumLabel(2, 3)`, then the buggy version.

| Step | Expression | Value |
|---|---|---|
| 1 | `(first + second)` is `2 + 3` (both numbers, so it adds) | 5 |
| 2 | `'Sum: ' + 5` (one side is text, so it joins) | `'Sum: 5'` |
| bug 1 | `'Sum: ' + first` is `'Sum: ' + 2` | `'Sum: 2'` |
| bug 2 | `'Sum: 2' + second` is `'Sum: 2' + 3` | `'Sum: 23'` |

**Time complexity:** O(1). One addition and one join.

**Space complexity:** O(1) auxiliary. The result text has a few characters.

**Edge cases:** Negative and decimal sums work (`-2 + 5` is 3). The label is text even though its end looks like a number.

**Additional test:** `'Sum: ' + 2 + 3` evaluates to `'Sum: 23'` (also asserted in the code above).

### Solution 22: Odd With Negatives

```js
const assert = require('node:assert/strict');

function isOddNumber(number) {
  return number % 2 !== 0;
}

assert.equal(isOddNumber(7), true);
assert.equal(isOddNumber(-7), true); // edge case: the remainder is -1
assert.equal(isOddNumber(-4), false);
assert.equal(isOddNumber(0), false);
assert.equal(-7 % 2 === 1, false); // additional test: why "=== 1" fails for negatives
console.log('Solution 22: all tests passed');
```

**Approach:** The remainder keeps the sign of the left operand, so an odd number has remainder `1` (positive) or `-1` (negative). An even number always has remainder zero. Testing "not zero" accepts both signs of odd. Comparing with 0 is the safe habit for every parity test.

**Dry run:** the call `isOddNumber(-7)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | -7 | |
| 2 | `-7 % 2`: 2 fits 3 times toward zero (-6), leftover -1. | -7 | |
| 3 | `-1 !== 0` is `true`, handed back. | -7 | true |

**Time complexity:** O(1). One remainder and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `-4 % 2` is `-0` (a special zero), and `-0 !== 0` is `false` because `-0 === 0` is `true`, so negative even numbers are handled. Zero is even.

**Additional test:** `-7 % 2 === 1` evaluates to `false` (also asserted in the code above).

### Solution 23: Hours on a 24-Hour Clock

```js
const assert = require('node:assert/strict');

function hourAfter(startHour, hoursLater) {
  return (startHour + hoursLater) % 24;
}

assert.equal(hourAfter(22, 5), 3);
assert.equal(hourAfter(10, 4), 14);
assert.equal(hourAfter(23, 1), 0); // edge case: exactly at midnight
assert.equal(hourAfter(5, 48), 5); // additional test: two whole days
console.log('Solution 23: all tests passed');
```

**Approach:** Add the hours, then take the remainder after dividing by 24 to throw away all whole days. The parentheses are essential: `%` ranks above `+`, so `startHour + hoursLater % 24` would only wrap `hoursLater` and leave `22 + 5` as `27`.

**Dry run:** the call `hourAfter(22, 5)`.

| Step | What happens | `startHour` | `hoursLater` | Value |
|---|---|---|---|---|
| 1 | The call starts. | 22 | 5 | |
| 2 | `(startHour + hoursLater)` is `22 + 5`. | 22 | 5 | 27 |
| 3 | `27 % 24`: one whole day (24), leftover 3. | 22 | 5 | 3 |
| 4 | `return` hands back 3. | 22 | 5 | 3 |

**Time complexity:** O(1). One addition and one remainder.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Landing exactly on a multiple of 24 gives 0. Waits of several days work because `%` removes all whole days at once.

**Additional test:** `hourAfter(5, 48)` returns `5` (also asserted in the code above).

### Solution 24: Percent Done

```js
const assert = require('node:assert/strict');

function percentDone(done, total) {
  return Math.round(done / total * 100);
}

assert.equal(percentDone(1, 3), 33);
assert.equal(percentDone(2, 3), 67);
assert.equal(percentDone(1, 8), 13); // edge case: an exact tie (12.5) rounds up
assert.equal(percentDone(0, 5), 0);
assert.equal(percentDone(5, 5), 100); // additional test: everything done
console.log('Solution 24: all tests passed');
```

**Approach:** Inside `Math.round(...)`, `/` and `*` have the same rank, so they run left to right: first the fraction `done / total`, then the scaling by 100. Rounding last gives the nearest whole percentage, and `Math.round` sends exact ties such as 12.5 upward.

**Dry run:** the call `percentDone(2, 3)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `done / total` is `2 / 3` | 0.6666666666666666 |
| 2 | `... * 100` | 66.66666666666666 |
| 3 | `Math.round(66.66...)` rounds to the nearest whole number | 67 |

**Time complexity:** O(1). Two arithmetic operations and one rounding.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `done` of 0 gives 0 and `done` equal to `total` gives 100. The `total` must not be 0, because `0 / 0` is `NaN`. The tests avoid fractions that are very close to a tie but not exact.

**Additional test:** `percentDone(5, 5)` returns `100` (also asserted in the code above).

### Solution 25: Pages Needed

```js
const assert = require('node:assert/strict');

function pagesNeeded(itemCount, itemsPerPage) {
  return Math.ceil(itemCount / itemsPerPage);
}

assert.equal(pagesNeeded(25, 10), 3);
assert.equal(pagesNeeded(20, 10), 2);
assert.equal(pagesNeeded(0, 10), 0); // edge case: no items, no pages
assert.equal(pagesNeeded(1, 10), 1); // additional test: one item still needs a page
console.log('Solution 25: all tests passed');
```

**Approach:** `itemCount / itemsPerPage` is the exact number of pages, such as `2.5`. A partly filled page still has to exist, so the answer rounds **up** with `Math.ceil`. An exact division, like `20 / 10`, is already whole, and `Math.ceil` leaves it alone.

**Dry run:** the call `pagesNeeded(25, 10)`.

| Step | What happens | `itemCount` | `itemsPerPage` | Value |
|---|---|---|---|---|
| 1 | The call starts. | 25 | 10 | |
| 2 | `itemCount / itemsPerPage` is `25 / 10`. | 25 | 10 | 2.5 |
| 3 | `Math.ceil(2.5)` rounds up. | 25 | 10 | 3 |

**Time complexity:** O(1). One division and one rounding.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Zero items need zero pages. One item needs one page. An exact multiple needs no extra page.

**Additional test:** `pagesNeeded(1, 10)` returns `1` (also asserted in the code above).

#### Improved approach: add size minus one, then round down

```js
const assert = require('node:assert/strict');

function pagesNeeded(itemCount, itemsPerPage) {
  return Math.floor((itemCount + itemsPerPage - 1) / itemsPerPage);
}

assert.equal(pagesNeeded(25, 10), 3);
assert.equal(pagesNeeded(20, 10), 2);
assert.equal(pagesNeeded(0, 10), 0);
assert.equal(pagesNeeded(1, 10), 1);
console.log('Solution 25 (improved): all tests passed');
```

**Trade-offs:** Adding `itemsPerPage - 1` before dividing pushes any partly filled page over the next whole number, so rounding **down** gives the same answer as rounding up. You will meet this trick in languages where `/` on whole numbers always rounds down. In JavaScript `Math.ceil` states the intention more clearly, so prefer it here.

### Solution 26: Leap Year

```js
const assert = require('node:assert/strict');

function isLeapYear(year) {
  const isDivisibleBy4 = year % 4 === 0;
  const isCenturyYear = year % 100 === 0;
  const isDivisibleBy400 = year % 400 === 0;
  return isDivisibleBy4 && (!isCenturyYear || isDivisibleBy400);
}

assert.equal(isLeapYear(2024), true);
assert.equal(isLeapYear(1900), false); // edge case: a century that is not divisible by 400
assert.equal(isLeapYear(2000), true); // edge case: a century that is
assert.equal(isLeapYear(2023), false);
assert.equal(isLeapYear(1996), true); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** The three divisibility questions are stored in named booleans. The rule is "divisible by 4, and either not a century or divisible by 400". The parentheses show the grouping, because `&&` outranks `||`: written without them the line would parse as `(isDivisibleBy4 && !isCenturyYear) || isDivisibleBy400`. For years that happens to give the same answers (every multiple of 400 is also a multiple of 4), but it reads as a different rule, so the parentheses are worth keeping.

**Dry run:** the call `isLeapYear(1900)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `isDivisibleBy4` | `1900 % 4` is 0 | true |
| 2 | `isCenturyYear` | `1900 % 100` is 0 | true |
| 3 | `isDivisibleBy400` | `1900 % 400` is 300 | false |
| 4 | `(!isCenturyYear \|\| isDivisibleBy400)` | `false \|\| false` | false |
| 5 | `isDivisibleBy4 && (...)` | `true && false` | false |

**Time complexity:** O(1). Three remainders and a few boolean operations.

**Space complexity:** O(1) auxiliary. Three boolean boxes.

**Edge cases:** Test one ordinary leap year (1996), one century that is not (1900), one that is (2000), and one ordinary non-leap year (2023).

**Additional test:** `isLeapYear(1996)` returns `true` (also asserted in the code above).

### Solution 27: Night Shift

```js
const assert = require('node:assert/strict');

function isNightHour(hour) {
  const isLateEvening = hour >= 22;
  const isEarlyMorning = hour < 6;
  return isLateEvening || isEarlyMorning;
}

assert.equal(isNightHour(23), true);
assert.equal(isNightHour(3), true);
assert.equal(isNightHour(12), false);
assert.equal(isNightHour(6), false); // edge case: the first daytime hour
assert.equal(isNightHour(22), true); // edge case: the first night hour
assert.equal(isNightHour(21), false); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** The night is two stretches on the number line (0 to 5 and 22 to 23), so the test is "in the late stretch **or** in the early stretch". `&&` would ask for an hour that is in both stretches at once, and there is none. Naming each stretch makes the final line read like the rule.

**Dry run:** the calls `isNightHour(3)` and `isNightHour(12)`.

| Step | Call | `isLateEvening` (`hour >= 22`) | `isEarlyMorning` (`hour < 6`) | Handed back |
|---|---|---|---|---|
| 1 | `isNightHour(3)` | false | true | true |
| 2 | `isNightHour(12)` | false | false | false |

**Time complexity:** O(1). Two comparisons and one `||`.

**Space complexity:** O(1) auxiliary. Two boolean boxes.

**Edge cases:** The four boundary hours are 5 (night), 6 (day), 21 (day) and 22 (night). Hour 0 counts as night through the `hour < 6` side.

**Additional test:** `isNightHour(21)` returns `false` (also asserted in the code above).

### Solution 28: Numbers Hiding in Text

```js
const assert = require('node:assert/strict');

function isLargerNumberText(firstText, secondText) {
  return Number(firstText) > Number(secondText);
}

assert.equal(isLargerNumberText('10', '9'), true);
assert.equal(isLargerNumberText('9', '10'), false);
assert.equal(isLargerNumberText('5', '5'), false); // edge case: equal numbers
assert.equal(isLargerNumberText('100', '99'), true);
assert.equal('10' > '9', false); // additional test: compared as text, the answer is wrong
console.log('Solution 28: all tests passed');
```

**Approach:** `Number(...)` converts each text to a real number, and then `>` compares sizes. Comparing the texts directly would go character by character, so `'10'` would lose to `'9'` because `'1'` comes before `'9'`. The conversion is the step that makes the comparison mean what we want.

**Dry run:** the call `isLargerNumberText('10', '9')`.

| Step | Expression | Value |
|---|---|---|
| 1 | `Number(firstText)` is `Number('10')` | 10 |
| 2 | `Number(secondText)` is `Number('9')` | 9 |
| 3 | `10 > 9` | true |
| text | `'10' > '9'` compares `'1'` with `'9'` at the first character | false |

**Time complexity:** O(1) for short numbers. (Converting a text costs time proportional to its length, so strictly it is O(d) for d digits.)

**Space complexity:** O(1) auxiliary. The two converted numbers are temporary values.

**Edge cases:** Equal numbers give `false` because `>` is strict. Different lengths (`'100'` against `'99'`) are exactly where text comparison fails.

**Additional test:** `'10' > '9'` evaluates to `false` (also asserted in the code above).

### Solution 29: Parenthesise the Mix

```js
const assert = require('node:assert/strict');

function displayLabel(nickname, realName) {
  return (nickname ?? realName) || 'anonymous';
}

assert.equal(displayLabel('Mo', 'Maya'), 'Mo');
assert.equal(displayLabel(null, 'Maya'), 'Maya');
assert.equal(displayLabel(null, ''), 'anonymous');
assert.equal(displayLabel('', 'Maya'), 'anonymous'); // edge case: an empty nickname is not "missing"
assert.equal(displayLabel(undefined, 'Sam'), 'Sam'); // additional test: undefined counts as missing
console.log('Solution 29: all tests passed');
```

**Approach:** Stage one, `(nickname ?? realName)`, picks the nickname unless it is `null` or `undefined`. Stage two, `|| 'anonymous'`, replaces any empty (falsy) result. The parentheses are required: JavaScript raises a `SyntaxError` when `??` is mixed with `||` or `&&` without them, because the writer's intention would otherwise be ambiguous.

**Dry run:** the calls `displayLabel(null, 'Maya')` and `displayLabel('', 'Maya')`.

| Step | Call | `nickname ?? realName` | `\|\| 'anonymous'` | Handed back |
|---|---|---|---|---|
| 1 | `displayLabel(null, 'Maya')` | `null` is missing, so `'Maya'` | `'Maya'` is truthy, kept | Maya |
| 2 | `displayLabel('', 'Maya')` | `''` is not missing, so `''` | `''` is falsy, so `'anonymous'` | anonymous |

**Time complexity:** O(1). Two operator checks.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** An empty nickname beats the real name (as `??` is defined) and is then replaced by `'anonymous'`. If you want an empty nickname to fall back to the real name, use `||` for both stages, which is a different rule.

**Additional test:** `displayLabel(undefined, 'Sam')` returns `'Sam'` (also asserted in the code above).

### Solution 30: Fill Only the Blanks

```js
const assert = require('node:assert/strict');

function totalScoreWithGaps(mathScore, artScore) {
  let math = mathScore;
  let art = artScore;
  math ??= 10;
  art ??= 10;
  return math + art;
}

assert.equal(totalScoreWithGaps(80, undefined), 90);
assert.equal(totalScoreWithGaps(undefined, undefined), 20);
assert.equal(totalScoreWithGaps(0, 50), 50); // edge case: a real zero is kept
assert.equal(totalScoreWithGaps(null, 20), 30);
assert.equal(totalScoreWithGaps(0, 0), 0); // additional test: two real zeros
console.log('Solution 30: all tests passed');
```

**Approach:** `math ??= 10;` means "if `math` is `null` or `undefined`, store 10 in it; otherwise do nothing". It is shorthand for `math = math ?? 10`. Using `||=` would also overwrite a real `0` with 10, which would give `60` for `(0, 50)`.

**Dry run:** the call `totalScoreWithGaps(0, undefined)`.

| Step | Line | `math` | `art` |
|---|---|---|---|
| 1 | `let math = mathScore;` | 0 | (none) |
| 2 | `let art = artScore;` | 0 | undefined |
| 3 | `math ??= 10;` (0 is a real value, so nothing happens) | 0 | undefined |
| 4 | `art ??= 10;` (it was missing, so 10 is stored) | 0 | 10 |
| 5 | `return math + art;` | 0 | 10 |

**Time complexity:** O(1). Two checks and one addition.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Zero is real. `null` and `undefined` are both missing. Two real zeros add up to zero, not 20.

**Additional test:** `totalScoreWithGaps(0, 0)` returns `0` (also asserted in the code above).

### Solution 31: Days Before

```js
const assert = require('node:assert/strict');

function weekdayBefore(today, daysEarlier) {
  const rawDay = today - daysEarlier;
  return ((rawDay % 7) + 7) % 7;
}

assert.equal(weekdayBefore(2, 3), 6);
assert.equal(weekdayBefore(0, 1), 6); // edge case: just before the start of the week
assert.equal(weekdayBefore(5, 7), 5); // edge case: exactly one week back
assert.equal(weekdayBefore(3, 10), 0);
assert.equal(weekdayBefore(3, 0), 3); // additional test: zero days back
console.log('Solution 31: all tests passed');
```

**Approach:** The raw day number can be negative, and `%` keeps the sign of the left side, so `rawDay % 7` lands between -6 and 6. Adding 7 moves every negative result into 1 to 6 and every non-negative one into 7 to 13. The final `% 7` brings all of them into 0 to 6. The extra wrap costs nothing for positive numbers.

**Dry run:** the call `weekdayBefore(2, 3)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `const rawDay = today - daysEarlier;` | `2 - 3` | -1 |
| 2 | `rawDay % 7` | remainder keeps the sign | -1 |
| 3 | `... + 7` | `-1 + 7` | 6 |
| 4 | `... % 7` | `6 % 7` | 6 |

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Going back a multiple of 7 lands on the same day (the middle `% 7` gives `-0`, and adding 7 fixes it). Zero days back returns `today` itself.

**Additional test:** `weekdayBefore(3, 0)` returns `3` (also asserted in the code above).

### Solution 32: The Middle of Three

```js
const assert = require('node:assert/strict');

function middleOfThree(first, second, third) {
  const total = first + second + third;
  const smallest = Math.min(first, second, third);
  const largest = Math.max(first, second, third);
  return total - smallest - largest;
}

assert.equal(middleOfThree(5, 1, 3), 3);
assert.equal(middleOfThree(2, 2, 9), 2); // edge case: a repeated value
assert.equal(middleOfThree(-4, 0, -9), -4);
assert.equal(middleOfThree(7, 7, 7), 7); // additional test: all equal
console.log('Solution 32: all tests passed');
```

**Approach:** Of three numbers, exactly one is the smallest, one the largest and one the middle. Take the total of all three, subtract the smallest and the largest, and only the middle remains. The identity needs no comparisons and no special handling of the order of the inputs. With repeated values it still works, because the smallest and largest are each removed once.

**Dry run:** the call `middleOfThree(5, 1, 3)`.

| Step | Line | Value |
|---|---|---|
| 1 | `total = 5 + 1 + 3` | 9 |
| 2 | `smallest = Math.min(5, 1, 3)` | 1 |
| 3 | `largest = Math.max(5, 1, 3)` | 5 |
| 4 | `return total - smallest - largest` is `9 - 1 - 5` | 3 |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** For `2, 2, 9`, the total 13 minus 2 minus 9 leaves 2. When all three are equal, `21 - 7 - 7` is 7. Very large numbers can lose precision in the total, but the tests use small whole numbers.

**Additional test:** `middleOfThree(7, 7, 7)` returns `7` (also asserted in the code above).

### Solution 33: Two Increments in One Line

```js
const assert = require('node:assert/strict');

function sumOfTwoIncrements(start) {
  let counter = start;
  const total = counter++ + ++counter;
  return total + ' ' + counter;
}

assert.equal(sumOfTwoIncrements(5), '12 7');
assert.equal(sumOfTwoIncrements(0), '2 2');
assert.equal(sumOfTwoIncrements(10), '22 12');
assert.equal(sumOfTwoIncrements(-1), '0 1'); // additional test: crossing zero (-1 + 1)
console.log('Solution 33: all tests passed');
```

**Approach:** JavaScript works out the two operands of `+` from left to right. The left `counter++` hands back the old value and then grows the box. The right `++counter` grows the box first and then hands back the new value. So with start `s` the total is `s + (s + 2)`, and the box ends at `s + 2`.

**Dry run:** the call `sumOfTwoIncrements(5)`.

| Step | What is worked out | Value of that part | `counter` afterwards |
|---|---|---|---|
| 1 | `let counter = start;` | | 5 |
| 2 | left operand `counter++` (old value out, then +1) | 5 | 6 |
| 3 | right operand `++counter` (+1 first, then new value out) | 7 | 7 |
| 4 | `5 + 7` is stored in `total` | 12 | 7 |
| 5 | `return total + ' ' + counter` | `'12 7'` | 7 |

**Time complexity:** O(1). Two increments and one addition.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Negative starts work (`-1` gives `-1 + 1 = 0`, and the box ends at 1). Writing the increments in the opposite order, `++counter + counter++`, gives a different total.

**Additional test:** `sumOfTwoIncrements(-1)` returns `'0 1'` (also asserted in the code above).

#### Improved approach: one change per line

```js
const assert = require('node:assert/strict');

function sumOfTwoIncrements(start) {
  let counter = start;
  const leftValue = counter;
  counter += 1;
  counter += 1;
  const rightValue = counter;
  const total = leftValue + rightValue;
  return total + ' ' + counter;
}

assert.equal(sumOfTwoIncrements(5), '12 7');
assert.equal(sumOfTwoIncrements(0), '2 2');
assert.equal(sumOfTwoIncrements(10), '22 12');
console.log('Solution 33 (improved): all tests passed');
```

**Trade-offs:** The result is identical, but every change to `counter` sits on its own line and the order is visible without knowing the postfix and prefix rules. This is the style to write; the one-line form is something to be able to read.

### Solution 34: Close Enough

```js
const assert = require('node:assert/strict');

function isCloseEnough(first, second) {
  return Math.abs(first - second) < 0.000001;
}

assert.equal(isCloseEnough(0.1 + 0.2, 0.3), true);
assert.equal(isCloseEnough(1, 1.1), false);
assert.equal(isCloseEnough(5, 5), true);
assert.equal(isCloseEnough(-2, 2), false);
assert.equal(0.1 + 0.2 === 0.3, false); // additional test: the problem this function solves
console.log('Solution 34: all tests passed');
```

**Approach:** `first - second` is negative when `second` is larger, so `Math.abs` removes the sign and gives the distance. The distance is then compared with a tiny tolerance. The tolerance must be larger than the rounding error (about `0.0000000000000001` for numbers near 1) and smaller than any difference that matters to you.

**Dry run:** the call `isCloseEnough(0.1 + 0.2, 0.3)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `first` is `0.1 + 0.2` | 0.30000000000000004 |
| 2 | `first - second` | about 0.00000000000000006 |
| 3 | `Math.abs(...)` | about 0.00000000000000006 |
| 4 | `... < 0.000001` | true |

**Time complexity:** O(1). One subtraction, one call, one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Order does not matter, thanks to `Math.abs`. A fixed tolerance suits numbers near 1; for very large or very small numbers programmers scale it, which is beyond this topic.

**Additional test:** `0.1 + 0.2 === 0.3` evaluates to `false` (also asserted in the code above).

### Solution 35: Exactly One

```js
const assert = require('node:assert/strict');

function exactlyOneOpen(isFrontOpen, isBackOpen) {
  const isAtLeastOneOpen = isFrontOpen || isBackOpen;
  const areBothOpen = isFrontOpen && isBackOpen;
  return isAtLeastOneOpen && !areBothOpen;
}

assert.equal(exactlyOneOpen(true, false), true);
assert.equal(exactlyOneOpen(false, true), true);
assert.equal(exactlyOneOpen(true, true), false);
assert.equal(exactlyOneOpen(false, false), false); // edge case: nothing open
console.log('Solution 35: all tests passed');
```

**Approach:** "Exactly one" means "at least one" and also "not both". Each part is a named boolean, and the last line combines them. The table below shows why it works for all four cases.

**Dry run:** all four combinations.

| `isFrontOpen` | `isBackOpen` | `isAtLeastOneOpen` | `areBothOpen` | `isAtLeastOneOpen && !areBothOpen` |
|---|---|---|---|---|
| true | false | true | false | true |
| false | true | true | false | true |
| true | true | true | true | false |
| false | false | false | false | false |

**Time complexity:** O(1). A few boolean operations.

**Space complexity:** O(1) auxiliary. Two boolean boxes.

**Edge cases:** Only four inputs exist, and all four are tested.

**Additional test:** `exactlyOneOpen(true, true)` returns `false` (also asserted in the code above).

#### Improved approach: compare the two booleans

```js
const assert = require('node:assert/strict');

function exactlyOneOpen(isFrontOpen, isBackOpen) {
  return isFrontOpen !== isBackOpen;
}

assert.equal(exactlyOneOpen(true, false), true);
assert.equal(exactlyOneOpen(false, true), true);
assert.equal(exactlyOneOpen(true, true), false);
assert.equal(exactlyOneOpen(false, false), false);
console.log('Solution 35 (improved): all tests passed');
```

**Trade-offs:** "Exactly one is true" is the same as "the two are different", so `!==` gives a one-line answer. It only works when both values are real booleans. With other kinds of value (a number and a string, say) `!==` would compare the values themselves, not their truthiness. The `&&`, `||`, `!` version works with any truthy and falsy values and spells out the rule, which is why it is worth knowing.

### Solution 36: Closing Time

```js
const assert = require('node:assert/strict');

function isClosedHour(hour) {
  return hour < 9 || hour >= 17;
}

assert.equal(isClosedHour(8), true);
assert.equal(isClosedHour(9), false); // edge case: the first open hour
assert.equal(isClosedHour(16), false);
assert.equal(isClosedHour(17), true); // edge case: the first closed hour
assert.equal(isClosedHour(0), true);
assert.equal(isClosedHour(20), !(20 >= 9 && 20 < 17)); // additional test: matches the negated open rule
console.log('Solution 36: all tests passed');
```

**Approach:** The open rule is `hour >= 9 && hour < 17`. To negate it, flip each comparison (`>=` to `<`, `<` to `>=`) and swap `&&` for `||`. A closed hour is one that fails **at least one** of the two open conditions, which is exactly what `||` expresses. Both versions give the same answer for every hour, and the negated form needs no `!`.

**Dry run:** the calls `isClosedHour(8)`, `isClosedHour(12)` and `isClosedHour(17)`.

| Step | Call | `hour < 9` | `hour >= 17` | Handed back |
|---|---|---|---|---|
| 1 | `isClosedHour(8)` | true (so `\|\|` stops) | not checked | true |
| 2 | `isClosedHour(12)` | false | false | false |
| 3 | `isClosedHour(17)` | false | true | true |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The boundaries 9 and 17 are where wrongly flipped comparisons show up: `hour <= 9` or `hour > 17` would give wrong answers for exactly those hours.

**Additional test:** `isClosedHour(20)` equals `!(20 >= 9 && 20 < 17)` (also asserted in the code above).

### Solution 37: Guarded Average

```js
const assert = require('node:assert/strict');

function guardedAverage(total, count) {
  return (count !== 0 && total / count) || 0;
}

assert.equal(guardedAverage(10, 4), 2.5);
assert.equal(guardedAverage(10, 0), 0);
assert.equal(guardedAverage(0, 5), 0); // edge case: a real average of zero
assert.equal(guardedAverage(-6, 3), -2);
assert.equal(10 / 0, Infinity); // additional test: what the guard protects us from
assert.equal(Number.isNaN(0 / 0), true);
console.log('Solution 37: all tests passed');
```

**Approach:** `count !== 0 && total / count` has two outcomes. If `count` is 0, the left side is `false`, `&&` stops, and the division never runs. If `count` is not 0, `&&` hands back its right side, the average. Then `|| 0` replaces a falsy outcome (`false`) with 0. A real average of 0 is also falsy, but replacing 0 with 0 changes nothing.

**Dry run:** the calls `guardedAverage(10, 0)` and `guardedAverage(10, 4)`.

| Step | Call | `count !== 0` | Right side of `&&` | `\|\| 0` | Handed back |
|---|---|---|---|---|---|
| 1 | `guardedAverage(10, 0)` | false | skipped (no division) | `false \|\| 0` is 0 | 0 |
| 2 | `guardedAverage(10, 4)` | true | `10 / 4` is 2.5 | 2.5 is truthy, kept | 2.5 |

**Time complexity:** O(1). One check and at most one division.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A negative average is truthy, so it is kept. A real average of 0 falls through to `|| 0` and stays 0. The last two assertions show why the guard exists: dividing by zero gives `Infinity` or `NaN`.

**Additional test:** `10 / 0` evaluates to `Infinity` and `0 / 0` to `NaN` (also asserted in the code above).

### Solution 38: Right-to-Left Powers

```js
const assert = require('node:assert/strict');

function powerTowerGap(base, firstPower, secondPower) {
  const rightFirst = base ** firstPower ** secondPower;
  const leftFirst = (base ** firstPower) ** secondPower;
  return rightFirst - leftFirst;
}

assert.equal(powerTowerGap(2, 3, 2), 448);
assert.equal(powerTowerGap(3, 2, 2), 0); // edge case: both orders happen to agree
assert.equal(powerTowerGap(2, 1, 5), -30);
assert.equal(powerTowerGap(1, 5, 5), 0);
assert.equal(2 ** 3 ** 2, 512); // additional test: the unparenthesised form goes right to left
console.log('Solution 38: all tests passed');
```

**Approach:** Without parentheses, `**` works from the right, so `base ** firstPower ** secondPower` is `base ** (firstPower ** secondPower)`. The second form makes the left pair go first with explicit parentheses. The gap is the difference between the two readings, and it shows that the order really changes the answer.

**Dry run:** the call `powerTowerGap(2, 3, 2)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `rightFirst`, inner part | `3 ** 2` | 9 |
| 2 | `rightFirst` | `2 ** 9` | 512 |
| 3 | `leftFirst`, inner part | `(2 ** 3)` | 8 |
| 4 | `leftFirst` | `8 ** 2` | 64 |
| 5 | `return rightFirst - leftFirst` | `512 - 64` | 448 |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** The gap is 0 when the two readings agree: a base of 1, a `secondPower` of 1, or both powers equal to 2 (the second test). When `firstPower` is 1, the right-first form collapses to `base ** 1`.

**Additional test:** `2 ** 3 ** 2` evaluates to `512` (also asserted in the code above).

### Solution 39: Quotient and Remainder

```js
const assert = require('node:assert/strict');

function divideWithRemainder(dividend, divisor) {
  const quotient = Math.trunc(dividend / divisor);
  const remainder = dividend % divisor;
  return quotient + ' r ' + remainder;
}

assert.equal(divideWithRemainder(17, 5), '3 r 2');
assert.equal(divideWithRemainder(-17, 5), '-3 r -2');
assert.equal(divideWithRemainder(17, -5), '-3 r 2');
assert.equal(divideWithRemainder(20, 5), '4 r 0');
assert.equal(5 * -3 + -2, -17); // additional test: divisor * quotient + remainder rebuilds the dividend
assert.equal(divideWithRemainder(-20, 5), '-4 r 0'); // edge case: the remainder -0 prints as 0 inside text
console.log('Solution 39: all tests passed');
```

**Approach:** `Math.trunc` rounds the exact quotient toward zero, and `%` returns the leftover with the sign of the dividend. These two always fit together: `divisor * quotient + remainder` equals `dividend`. With `Math.floor` for the quotient the pair would no longer fit for negative dividends (`-17 / 5` would floor to `-4` and the remainder `-2` would not rebuild `-17`).

**Dry run:** the call `divideWithRemainder(-17, 5)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `dividend / divisor` | `-17 / 5` | -3.4 |
| 2 | `const quotient = Math.trunc(...)` | chop the decimals | -3 |
| 3 | `const remainder = dividend % divisor` | `-17 % 5` (5 fits 3 times, leftover -2) | -2 |
| 4 | `return quotient + ' r ' + remainder` | `'-3' + ' r ' + '-2'` | `'-3 r -2'` |

**Time complexity:** O(1). A division, a remainder and two joins.

**Space complexity:** O(1) auxiliary. Two boxes and a short result text.

**Edge cases:** The sign of the divisor changes the quotient's sign, not the remainder's sign. When the remainder is the special zero `-0`, joining it into text shows a plain `0`.

**Additional test:** `5 * -3 + -2` equals `-17` (also asserted in the code above).

### Solution 40: Eighth Power in Three Steps

```js
const assert = require('node:assert/strict');

function eighthPower(base) {
  const square = base * base;
  const fourthPower = square * square;
  const result = fourthPower * fourthPower;
  return result;
}

assert.equal(eighthPower(2), 256);
assert.equal(eighthPower(3), 6561);
assert.equal(eighthPower(0.5), 0.00390625); // additional test: a decimal base (exact in binary)
assert.equal(eighthPower(1), 1);
assert.equal(eighthPower(0), 0); // edge case: zero
console.log('Solution 40: all tests passed');
```

**Approach:** Each squaring doubles the number of copies of `base` multiplied together: 2, then 4, then 8. Three multiplications therefore replace seven. The idea, repeated squaring, is how numeric code computes large powers with few multiplications.

**Dry run:** the call `eighthPower(2)`.

| Step | Line | Copies of `base` in it | Value |
|---|---|---|---|
| 1 | `const square = base * base;` | 2 | 4 |
| 2 | `const fourthPower = square * square;` | 4 | 16 |
| 3 | `const result = fourthPower * fourthPower;` | 8 | 256 |
| 4 | `return result;` | | 256 |

**Time complexity:** O(1). Exactly 3 multiplications, compared with 7 for the straight chain. For a power of `2^k`, repeated squaring needs `k` multiplications rather than `2^k - 1`.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** A base of 0 or 1 stays 0 or 1. The `0.5` test works exactly because halves and their powers are stored exactly.

**Additional test:** `eighthPower(0.5)` returns `0.00390625` (also asserted in the code above).

### Solution 41: Grid Cell Location

```js
const assert = require('node:assert/strict');

function cellLocation(cellNumber, columns) {
  const row = Math.floor(cellNumber / columns);
  const column = cellNumber % columns;
  return 'row ' + row + ', column ' + column;
}

assert.equal(cellLocation(7, 4), 'row 1, column 3');
assert.equal(cellLocation(0, 4), 'row 0, column 0'); // edge case: the first cell
assert.equal(cellLocation(12, 5), 'row 2, column 2');
assert.equal(cellLocation(3, 4), 'row 0, column 3'); // edge case: the last cell of the first row
assert.equal(1 * 4 + 3, 7); // additional test: row * columns + column rebuilds the cell number
console.log('Solution 41: all tests passed');
```

**Approach:** Every full row holds `columns` cells. The number of **whole rows** before the cell is the quotient (`Math.floor`), and the position **inside** its row is the remainder (`%`). Quotient and remainder rebuild the cell number: `row * columns + column`. That reverse formula is how code turns a row and column back into a flat position.

**Dry run:** the call `cellLocation(7, 4)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `const row = Math.floor(cellNumber / columns);` | `7 / 4` is 1.75, rounded down | 1 |
| 2 | `const column = cellNumber % columns;` | `7 % 4` (4 fits once, leftover 3) | 3 |
| 3 | `return 'row ' + row + ', column ' + column;` | joins pieces of text and numbers | `'row 1, column 3'` |

**Time complexity:** O(1). A division, a remainder and some joins.

**Space complexity:** O(1) auxiliary. Two boxes and a short result text.

**Edge cases:** Cell 0 is row 0, column 0. A cell that ends a row has the largest column (`columns - 1`), and the next cell starts the next row at column 0.

**Additional test:** `1 * 4 + 3` equals `7`, which rebuilds cell 7 (also asserted in the code above).

### Solution 42: Heap Family

```js
const assert = require('node:assert/strict');

function heapFamily(position) {
  const parent = Math.floor((position - 1) / 2);
  const left = 2 * position + 1;
  const right = 2 * position + 2;
  return 'parent ' + parent + ', left ' + left + ', right ' + right;
}

assert.equal(heapFamily(1), 'parent 0, left 3, right 4');
assert.equal(heapFamily(0), 'parent -1, left 1, right 2'); // edge case: the top has no parent
assert.equal(heapFamily(5), 'parent 2, left 11, right 12');
assert.equal(heapFamily(6), 'parent 2, left 13, right 14');
assert.equal(Math.floor((11 - 1) / 2), 5); // additional test: the parent of a left child is the original
console.log('Solution 42: all tests passed');
```

**Approach:** Each level of the tree doubles in size, so a child's position is double its parent's, plus 1 for the left child or plus 2 for the right child. To go back up, subtract 1 and halve: for a left child (`2p + 1`) that gives `p` exactly, and for a right child (`2p + 2`) it gives `p + 0.5`, which `Math.floor` turns back into `p`.

**Dry run:** the call `heapFamily(5)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `const parent = Math.floor((position - 1) / 2);` | `(5 - 1) / 2` is 2 | 2 |
| 2 | `const left = 2 * position + 1;` | `*` first: 10, then 11 | 11 |
| 3 | `const right = 2 * position + 2;` | 10, then 12 | 12 |
| 4 | `return ...` | joins the pieces | `'parent 2, left 11, right 12'` |

**Time complexity:** O(1). A few arithmetic operations. This constant-time hop between parent and child is what makes a heap fast.

**Space complexity:** O(1) auxiliary. Three boxes and a short result text.

**Edge cases:** Position 0 gives `Math.floor(-1 / 2)`, which is `-1` (floor moves toward the lower number), the conventional "no parent" marker. Positions 5 and 6 are siblings, because both give parent 2.

**Additional test:** `Math.floor((11 - 1) / 2)` returns `5` (also asserted in the code above).

### Solution 43: Fewest Coins

```js
const assert = require('node:assert/strict');

function fewestCoins(cents) {
  let remaining = cents;
  let coinCount = Math.floor(remaining / 25);
  remaining %= 25;
  coinCount += Math.floor(remaining / 10);
  remaining %= 10;
  coinCount += Math.floor(remaining / 5);
  remaining %= 5;
  coinCount += remaining; // what is left is paid in 1-cent coins, one coin each
  return coinCount;
}

assert.equal(fewestCoins(67), 6);
assert.equal(fewestCoins(25), 1);
assert.equal(fewestCoins(0), 0); // edge case: nothing to pay
assert.equal(fewestCoins(99), 9);
assert.equal(fewestCoins(30), 2); // additional test: a quarter and a nickel
console.log('Solution 43: all tests passed');
```

**Approach:** For each coin from largest to smallest, `Math.floor(remaining / value)` says how many fit, and `remaining %= value` keeps what is left for the smaller coins. The compound assignments update the two boxes in place. Taking the biggest coin first is optimal for the coin set 25, 10, 5, 1; for other coin sets (for example 1, 3 and 4 with an amount of 6) the greedy method can give more coins than necessary, so the claim depends on the coins.

**Dry run:** the call `fewestCoins(67)`.

| Step | Line | `remaining` | `coinCount` |
|---|---|---|---|
| 1 | `let remaining = cents;` | 67 | (none) |
| 2 | `let coinCount = Math.floor(remaining / 25);` (2 quarters) | 67 | 2 |
| 3 | `remaining %= 25;` | 17 | 2 |
| 4 | `coinCount += Math.floor(remaining / 10);` (1 dime) | 17 | 3 |
| 5 | `remaining %= 10;` | 7 | 3 |
| 6 | `coinCount += Math.floor(remaining / 5);` (1 nickel) | 7 | 4 |
| 7 | `remaining %= 5;` | 2 | 4 |
| 8 | `coinCount += remaining;` (2 pennies) | 2 | 6 |

**Time complexity:** O(1). A fixed number of operations, whatever the amount.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Zero cents needs zero coins. An exact multiple of a coin leaves a remainder of 0 for the smaller coins. Amounts such as 99 are among those that need the most coins below one dollar (9).

**Additional test:** `fewestCoins(30)` returns `2` (also asserted in the code above).

### Solution 44: Clock After Minutes

```js
const assert = require('node:assert/strict');

function clockAfterMinutes(hour, minute, minutesToAdd) {
  const MINUTES_PER_DAY = 24 * 60;
  const minutesSinceMidnight = hour * 60 + minute;
  const newTotal = (minutesSinceMidnight + minutesToAdd) % MINUTES_PER_DAY;
  const newHour = Math.floor(newTotal / 60);
  const newMinute = newTotal % 60;
  return newHour * 100 + newMinute;
}

assert.equal(clockAfterMinutes(23, 45, 30), 15);
assert.equal(clockAfterMinutes(9, 5, 0), 905);
assert.equal(clockAfterMinutes(10, 30, 90), 1200);
assert.equal(clockAfterMinutes(23, 59, 1), 0); // edge case: exactly midnight
assert.equal(clockAfterMinutes(8, 0, 2880), 800); // two whole days
assert.equal(clockAfterMinutes(0, 0, 1439), 2359); // additional test: the last minute of the day
console.log('Solution 44: all tests passed');
```

**Approach:** Work in one unit, minutes since midnight, where carrying between hours and minutes disappears. Add the minutes, wrap with `%` after one day (a named constant, not a bare 1440), then convert back: whole hours from `Math.floor(total / 60)` and leftover minutes from `total % 60`. Packing the result as `hour * 100 + minute` is just a way to return two numbers as one.

**Dry run:** the call `clockAfterMinutes(23, 45, 30)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `minutesSinceMidnight` | `23 * 60 + 45` (`*` first) | 1425 |
| 2 | `newTotal` | `(1425 + 30) % 1440`: 1455 is one day plus 15 | 15 |
| 3 | `newHour` | `Math.floor(15 / 60)` | 0 |
| 4 | `newMinute` | `15 % 60` | 15 |
| 5 | `return newHour * 100 + newMinute` | `0 * 100 + 15` | 15 |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. Five boxes.

**Edge cases:** Landing exactly on midnight gives `0`. A wait of whole days leaves the time unchanged. Hour 0 means the packed number loses its leading digits (00:15 becomes `15`), which is why the problem states the format.

**Additional test:** `clockAfterMinutes(0, 0, 1439)` returns `2359` (also asserted in the code above).

### Solution 45: Multiples in a Range

```js
const assert = require('node:assert/strict');

function multiplesInRange(low, high, divisor) {
  const upToHigh = Math.floor(high / divisor);
  const beforeLow = Math.floor((low - 1) / divisor);
  return upToHigh - beforeLow;
}

assert.equal(multiplesInRange(1, 10, 3), 3);
assert.equal(multiplesInRange(4, 20, 5), 4);
assert.equal(multiplesInRange(6, 6, 6), 1); // edge case: a range of one number
assert.equal(multiplesInRange(7, 11, 6), 0); // edge case: no multiple inside
assert.equal(multiplesInRange(10, 20, 7), 1); // additional test: only 14
console.log('Solution 45: all tests passed');
```

**Approach:** `Math.floor(n / d)` counts the multiples of `d` among `1` to `n`. The multiples from `low` to `high` are those up to `high` **minus** those that come before `low`, which means those up to `low - 1`. The `- 1` keeps `low` itself in the count when it is a multiple.

**Dry run:** the call `multiplesInRange(7, 11, 6)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `upToHigh` | `Math.floor(11 / 6)`: only 6 | 1 |
| 2 | `beforeLow` | `Math.floor((7 - 1) / 6)`: 6 again | 1 |
| 3 | `return upToHigh - beforeLow` | `1 - 1` | 0 |

**Time complexity:** O(1). Two divisions. Testing each number from `low` to `high` would take about `n` checks, where `n = high - low + 1`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** When `low` is itself a multiple (as in 6 to 6), subtracting up to `low - 1` rather than up to `low` is what keeps it counted. A divisor larger than `high` gives 0.

**Additional test:** `multiplesInRange(10, 20, 7)` returns `1` (also asserted in the code above).

### Solution 46: Sum of Multiples

```js
const assert = require('node:assert/strict');

function sumMultiplesThreeOrFive(limit) {
  const largestAllowed = limit - 1; // "below limit" means at most limit - 1
  const threes = Math.floor(largestAllowed / 3);
  const fives = Math.floor(largestAllowed / 5);
  const fifteens = Math.floor(largestAllowed / 15);

  // d + 2d + ... + m*d is d * (1 + 2 + ... + m), and 1 + 2 + ... + m is m * (m + 1) / 2
  const sumOfThrees = 3 * threes * (threes + 1) / 2;
  const sumOfFives = 5 * fives * (fives + 1) / 2;
  const sumOfFifteens = 15 * fifteens * (fifteens + 1) / 2;

  // multiples of 15 were counted in both the 3s and the 5s, so remove one copy
  return sumOfThrees + sumOfFives - sumOfFifteens;
}

assert.equal(sumMultiplesThreeOrFive(10), 23);
assert.equal(sumMultiplesThreeOrFive(1000), 233168);
assert.equal(sumMultiplesThreeOrFive(1), 0); // edge case: nothing is below 1 that counts
assert.equal(sumMultiplesThreeOrFive(16), 60); // additional test: 15 is counted once
console.log('Solution 46: all tests passed');
```

**Approach:** Count how many multiples of each divisor lie below the limit, and add them with the formula for `1 + 2 + ... + m`. Adding the sum of the 3s to the sum of the 5s counts every multiple of 15 twice (15 is a multiple of both), so subtract the sum of the 15s once. `3 * t * (t + 1) / 2` runs left to right and is always a whole number, because `t * (t + 1)` is always even.

**Dry run:** the call `sumMultiplesThreeOrFive(10)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `largestAllowed` | `10 - 1` | 9 |
| 2 | `threes`, `fives`, `fifteens` | `Math.floor(9 / 3)`, `Math.floor(9 / 5)`, `Math.floor(9 / 15)` | 3, 1, 0 |
| 3 | `sumOfThrees` | `3 * 3 * 4 / 2` (3 + 6 + 9) | 18 |
| 4 | `sumOfFives` | `5 * 1 * 2 / 2` (just 5) | 5 |
| 5 | `sumOfFifteens` | `15 * 0 * 1 / 2` | 0 |
| 6 | `return 18 + 5 - 0` | | 23 |

**Time complexity:** O(1). A fixed number of operations, whatever the limit. Checking every number below `limit` one by one would take about `n` steps, where `n` is `limit`.

**Space complexity:** O(1) auxiliary. Seven boxes.

**Edge cases:** A limit of 1 makes `largestAllowed` zero and every sum zero. The totals stay exact for limits up to millions; beyond about 9 quadrillion JavaScript numbers stop being exact.

**Additional test:** `sumMultiplesThreeOrFive(16)` returns `60` (also asserted in the code above).

### Solution 47: Fizz-Buzz Without an if

```js
const assert = require('node:assert/strict');

function fizzBuzzWord(number) {
  const fizzBuzz = number % 15 === 0 && 'FizzBuzz';
  const fizz = number % 3 === 0 && 'Fizz';
  const buzz = number % 5 === 0 && 'Buzz';
  return fizzBuzz || fizz || buzz || String(number);
}

assert.equal(fizzBuzzWord(15), 'FizzBuzz');
assert.equal(fizzBuzzWord(9), 'Fizz');
assert.equal(fizzBuzzWord(10), 'Buzz');
assert.equal(fizzBuzzWord(7), '7');
assert.equal(fizzBuzzWord(1), '1'); // edge case: the smallest input
assert.equal(fizzBuzzWord(30), 'FizzBuzz'); // additional test: another multiple of 15
console.log('Solution 47: all tests passed');
```

**Approach:** `test && 'word'` evaluates to `'word'` when the test is true, and to `false` when it is not. The final line then uses `||` to pick the **first truthy** operand, so the order of the pieces is the order of priority: 15 first (otherwise 15 would be reported as `'Fizz'`), then 3, then 5, then the number turned into text as the backup. Next topic's `if` statements will make this more direct, but this version shows how `&&` and `||` carry values.

**Dry run:** the calls `fizzBuzzWord(9)` and `fizzBuzzWord(7)`.

| Step | `number` | `fizzBuzz` | `fizz` | `buzz` | `fizzBuzz \|\| fizz \|\| buzz \|\| String(number)` |
|---|---|---|---|---|---|
| 1 | 9 | `false` (9 % 15 is 9) | `'Fizz'` | `false` | `false \|\| 'Fizz'` stops: `'Fizz'` |
| 2 | 7 | `false` | `false` | `false` | all falsy, so the backup: `'7'` |

**Time complexity:** O(1). A few remainders and checks.

**Space complexity:** O(1) auxiliary. Three boxes and a short result text.

**Edge cases:** Multiples of 15 must be tested first. The input `0` would be reported as `'FizzBuzz'` (0 divides by everything), which is why the constraint starts at 1.

**Additional test:** `fizzBuzzWord(30)` returns `'FizzBuzz'` (also asserted in the code above).

### Solution 48: Duration as Text

```js
const assert = require('node:assert/strict');

function durationText(totalSeconds) {
  const SECONDS_PER_MINUTE = 60;
  const SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE;
  const SECONDS_PER_DAY = 24 * SECONDS_PER_HOUR;

  let remaining = totalSeconds;
  const days = Math.floor(remaining / SECONDS_PER_DAY);
  remaining %= SECONDS_PER_DAY;
  const hours = Math.floor(remaining / SECONDS_PER_HOUR);
  remaining %= SECONDS_PER_HOUR;
  const minutes = Math.floor(remaining / SECONDS_PER_MINUTE);
  const seconds = remaining % SECONDS_PER_MINUTE;

  return days + 'd ' + hours + 'h ' + minutes + 'm ' + seconds + 's';
}

assert.equal(durationText(93784), '1d 2h 3m 4s');
assert.equal(durationText(59), '0d 0h 0m 59s');
assert.equal(durationText(3600), '0d 1h 0m 0s');
assert.equal(durationText(86400), '1d 0h 0m 0s');
assert.equal(durationText(0), '0d 0h 0m 0s'); // edge case: no time at all
assert.equal(durationText(100000), '1d 3h 46m 40s'); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** At every level the same two operations apply: `Math.floor(remaining / unit)` counts whole units, and `remaining %= unit` keeps only what is left for the smaller units. Naming the sizes (`SECONDS_PER_HOUR`) means the formulas explain themselves, and an error in one constant is fixed in one place.

**Dry run:** the call `durationText(93784)`.

| Step | Line | Working | `remaining` | Part |
|---|---|---|---|---|
| 1 | `days` | `Math.floor(93784 / 86400)` | 93784 | 1 |
| 2 | `remaining %= SECONDS_PER_DAY;` | `93784 % 86400` | 7384 | |
| 3 | `hours` | `Math.floor(7384 / 3600)` | 7384 | 2 |
| 4 | `remaining %= SECONDS_PER_HOUR;` | `7384 % 3600` | 184 | |
| 5 | `minutes` | `Math.floor(184 / 60)` | 184 | 3 |
| 6 | `seconds` | `184 % 60` | 184 | 4 |
| 7 | `return ...` | joins the four parts | | `'1d 2h 3m 4s'` |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. Seven boxes and a short result text.

**Edge cases:** Exact multiples of a unit give 0 in all smaller units (3600 gives `0d 1h 0m 0s`). Zero seconds gives all zeros.

**Additional test:** `durationText(100000)` returns `'1d 3h 46m 40s'` (also asserted in the code above).

### Solution 49: Real Calendar Date

```js
const assert = require('node:assert/strict');

function isRealDate(month, day) {
  const isMonthNumber = month >= 1 && month <= 12;
  const isDayNumber = day >= 1;
  const isFebruary = month === 2;
  const isThirtyDayMonth = month === 4 || month === 6 || month === 9 || month === 11;

  const fitsFebruary = isFebruary && day <= 28;
  const fitsThirtyDayMonth = isThirtyDayMonth && day <= 30;
  const fitsLongMonth = !isFebruary && !isThirtyDayMonth && day <= 31;

  return isMonthNumber && isDayNumber && (fitsFebruary || fitsThirtyDayMonth || fitsLongMonth);
}

assert.equal(isRealDate(2, 28), true);
assert.equal(isRealDate(2, 29), false); // edge case: no leap years in this problem
assert.equal(isRealDate(4, 31), false);
assert.equal(isRealDate(12, 31), true);
assert.equal(isRealDate(13, 1), false);
assert.equal(isRealDate(0, 10), false);
assert.equal(isRealDate(6, 0), false); // additional test: day 0 does not exist
assert.equal(isRealDate(4, 30), true);
console.log('Solution 49: all tests passed');
```

**Approach:** Each small question has a name, so the last line mirrors the rule: valid month, valid day, and **one of** three length groups fits. The `||` group is in parentheses because `&&` ranks above `||`; without them the last line would be a different rule. A month number outside 1 to 12 is rejected by `isMonthNumber` before the groups matter.

**Dry run:** the call `isRealDate(4, 31)`.

| Step | Line | Working | Value |
|---|---|---|---|
| 1 | `isMonthNumber` | `4 >= 1 && 4 <= 12` | true |
| 2 | `isDayNumber` | `31 >= 1` | true |
| 3 | `isThirtyDayMonth` | `month === 4` is true | true |
| 4 | `fitsFebruary` | `false && ...` | false |
| 5 | `fitsThirtyDayMonth` | `true && 31 <= 30` | false |
| 6 | `fitsLongMonth` | `!false && !true` is false | false |
| 7 | `return true && true && (false \|\| false \|\| false)` | | false |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. Seven boolean boxes.

**Edge cases:** Day 0 and negative days fail `isDayNumber`. Months 0 and 13 fail `isMonthNumber`. The 30th and 31st test each month group at its boundary.

**Additional test:** `isRealDate(6, 0)` returns `false` (also asserted in the code above).

### Solution 50: Fair Shares

```js
const assert = require('node:assert/strict');

function itemsInBucket(totalItems, bucketCount, bucketNumber) {
  const baseShare = Math.floor(totalItems / bucketCount);
  const extraItems = totalItems % bucketCount;
  const getsExtra = bucketNumber < extraItems;
  return baseShare + Number(getsExtra);
}

assert.equal(itemsInBucket(10, 3, 0), 4);
assert.equal(itemsInBucket(10, 3, 1), 3);
assert.equal(itemsInBucket(10, 3, 2), 3);
assert.equal(itemsInBucket(2, 5, 1), 1);
assert.equal(itemsInBucket(2, 5, 2), 0); // edge case: fewer items than buckets
assert.equal(itemsInBucket(0, 3, 0), 0); // edge case: nothing to share
assert.equal(
  itemsInBucket(10, 3, 0) + itemsInBucket(10, 3, 1) + itemsInBucket(10, 3, 2),
  10
); // additional test: the shares add up to the total
console.log('Solution 50: all tests passed');
```

**Approach:** `Math.floor(total / count)` is what every bucket gets for sure, and `total % count` is how many extras remain (always fewer than the number of buckets). Extras go one each to buckets `0, 1, ...`, so bucket `b` gets one exactly when `b < extraItems`. `Number(true)` is 1 and `Number(false)` is 0, which turns that yes-or-no answer into the amount to add. The same arithmetic spreads work over servers or keys over hash buckets.

**Dry run:** the calls `itemsInBucket(10, 3, 0)` and `itemsInBucket(10, 3, 2)`.

| Step | Call | `baseShare` | `extraItems` | `getsExtra` | Handed back |
|---|---|---|---|---|---|
| 1 | `itemsInBucket(10, 3, 0)` | `Math.floor(10 / 3)` is 3 | `10 % 3` is 1 | `0 < 1` is true | `3 + 1` is 4 |
| 2 | `itemsInBucket(10, 3, 2)` | 3 | 1 | `2 < 1` is false | `3 + 0` is 3 |

**Time complexity:** O(1). A division, a remainder, a comparison and an addition.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** With fewer items than buckets the base share is 0 and only the first buckets receive an item. With zero items every bucket gets 0. The shares of all buckets always add up to `totalItems`, and no two shares differ by more than 1.

**Additional test:** the three shares for `(10, 3)` add up to `10` (also asserted in the code above).
