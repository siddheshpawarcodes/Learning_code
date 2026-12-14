# Functions: Parameters, Arguments and Return Values: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Nested Loops](../08-nested-loops/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write a **function declaration** from a description, and **call** it with arguments.
- Say which names are **parameters** and which values are **arguments**, and match them by position.
- Tell `return` from `console.log`, and predict the `undefined` that a function without `return` hands back.
- Use **default parameters** correctly, including the cases where `0`, `''` and `false` must not trigger them.
- Build bigger functions from small ones, with **verb-phrase names**, and trace which function is running and which is paused.
- Explain why changing a parameter never changes the caller's variable.
- Write **function expressions**, keep functions in boxes, and read `is not a function` and `before initialization` errors.
- Combine functions with loops and conditions for small DSA-style tasks: primes, digit tools, greedy coin counting, Collatz steps, a card-number check.

## The concept in brief

A **function** is a named, reusable recipe. A **declaration** defines it once; a **call** such as `addTax(200, 25)` runs it. The **parameters** are the input boxes in the definition, the **arguments** are the values in the call, and they match by position, as copies. The body runs top to bottom, and `return` hands back one value and ends the function. Without `return` the call evaluates to `undefined`. A function can call other functions, and the caller pauses until each helper returns. The [lesson](./lesson.md) explains each idea from the beginning. Since topic 1 you have been filling in this template; now you also design it.

## Syntax and important rules

```text
function name(parameter1, parameter2) { body }    a declaration: no semicolon after the }
function name(parameter1, defaultParameter = 5)   a default, used when the argument is missing or undefined
name(argument1, argument2)                        a call: parentheses run the function
return value;                                     hands one value back and ends the function
return;                                           ends the function; the call evaluates to undefined
const name = function (parameter) { body };       a function expression: needs the final semicolon
console.log(x)                                    shows x; the call itself evaluates to undefined
```

- Arguments fill parameters **by position**, as **copies**. Missing arguments are `undefined`; extra arguments are ignored.
- Use `undefined` as a placeholder to skip a middle argument and keep its default.
- A declaration may be called above its line; a function expression may not.
- Name a function with a verb (`calculateTax`) or a question (`isEven`, `hasDiscount`), with one job each. Every function name in a file must be different.
- Check your work with `const assert = require('node:assert/strict');` and one `assert.equal(call, expected)` per example.

## Worked examples

### Worked Example 1: Bill With Tip

**Restate the task.** A restaurant adds a tip to a bill. Unless told otherwise the tip is 10 percent. Write `totalWithTip` so that it returns the bill plus the tip, and use a small helper for the percentage calculation.

**Inputs and output.** `bill` (a number), `tipPercent` (a number, 10 when not given). Output: the bill plus the tip.

**Solve it by hand first.** For a bill of 80 and a 25 percent tip: `80 * 25 / 100 = 20`, so the total is `80 + 20 = 100`. With no tip given: `80 * 10 / 100 = 8`, so `88`. With a 0 percent tip the total is `80`.

**Plan in pseudocode.**

```text
tipAmount(bill, tipPercent)            return bill * tipPercent / 100
totalWithTip(bill, tipPercent = 10)    tip = tipAmount(bill, tipPercent)
                                       return bill + tip
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function tipAmount(bill, tipPercent) {
  return bill * tipPercent / 100;
}

function totalWithTip(bill, tipPercent = 10) {
  const tip = tipAmount(bill, tipPercent);
  return bill + tip;
}

assert.equal(totalWithTip(80, 25), 100);
assert.equal(totalWithTip(80), 88);
assert.equal(totalWithTip(80, 0), 80);
console.log('totalWithTip works');
```

```output
totalWithTip works
```

**Trace of `totalWithTip(80, 25)`.**

| Step | What happens | Running | `bill` | `tipPercent` | `tip` | Handed back |
|---|---|---|---|---|---|---|
| 1 | the call starts; boxes filled with copies | `totalWithTip` | 80 | 25 | (none) | |
| 2 | `tipAmount(bill, tipPercent)` is called; `totalWithTip` pauses | `tipAmount` | 80 | 25 | (none) | |
| 3 | `return 80 * 25 / 100;` hands back 20 | `totalWithTip` | 80 | 25 | (none) | 20 |
| 4 | `const tip = 20;` | `totalWithTip` | 80 | 25 | 20 | |
| 5 | `return bill + tip;` hands back 100 | caller | 80 | 25 | 20 | 100 |

**Why this shape?** The percentage rule lives in one function with one name. The `0` test proves that a real zero is not mistaken for a missing argument.

### Worked Example 2: Is It a Perfect Square?

**Restate the task.** A perfect square is a whole number that is a whole number multiplied by itself (0, 1, 4, 9, 16, ...). Write `isPerfectSquare(number)` to answer `true` or `false`, without using any square-root tool.

**Inputs and output.** `number`, a whole number `>= 0`. Output: a boolean.

**Solve it by hand first.** For 10, try `0 * 0 = 0`, `1 * 1 = 1`, `2 * 2 = 4`, `3 * 3 = 9`. None is 10, and the next, `4 * 4 = 16`, is already too big. Squares only grow, so we can stop: not a perfect square. For 36 we reach `6 * 6 = 36` and can stop with `true` at once.

**Plan in pseudocode.**

```text
for root = 0, 1, 2, ... while root * root <= number
    if root * root equals number, return true      (found it: leave at once)
return false                                       (the loop ended without a match)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function isPerfectSquare(number) {
  for (let root = 0; root * root <= number; root = root + 1) {
    if (root * root === number) {
      return true;
    }
  }
  return false;
}

assert.equal(isPerfectSquare(36), true);
assert.equal(isPerfectSquare(35), false);
assert.equal(isPerfectSquare(0), true);
assert.equal(isPerfectSquare(1), true);
console.log('isPerfectSquare works');
```

```output
isPerfectSquare works
```

**Trace of `isPerfectSquare(10)`.**

| Step | What happens | `number` | `root` | `root * root` |
|---|---|---|---|---|
| 1 | the call starts; `root = 0` | 10 | 0 | 0 |
| 2 | `0 <= 10`; `0 === 10` is false; `root` becomes 1 | 10 | 1 | 1 |
| 3 | `1 <= 10`; not equal; `root` becomes 2 | 10 | 2 | 4 |
| 4 | `4 <= 10`; not equal; `root` becomes 3 | 10 | 3 | 9 |
| 5 | `9 <= 10`; not equal; `root` becomes 4 | 10 | 4 | 16 |
| 6 | `16 <= 10` is false, so the loop ends | 10 | 4 | 16 |
| 7 | `return false;` | 10 | 4 | 16 |

**Why the final `return false` sits after the loop.** Putting `return false` inside the loop would leave the function after the very first non-match. A `return` inside a loop is for "I found the answer"; the "no answer" case belongs after the loop.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each. Later problems reuse the earlier ideas.
3. **For every problem:**
   - Read the description and the example, and work the example out **by hand** before you type.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one `assert.equal(...)` line for each example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt), open the solution and compare. Read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **Starters that contain helper functions** (for example Problem 03) already include the helpers. Leave them exactly as given and write only the function marked `TODO`.
6. **Three problems print** (06, 07 and 33). Run your function and look at the terminal. The solutions check the printed text with `captureLogs`, a ready-made testing helper. Treat it as a black box for now.
7. **Decimals.** Examples use numbers a computer stores exactly (whole numbers, halves, quarters), so `assert.equal` behaves.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Write the Whole Declaration | Beginner | declaration syntax with one parameter |
| 2 | Mind the Order | Beginner | arguments match parameters by position |
| 3 | Call Inside an Expression | Beginner | a call is a value inside a bigger expression |
| 4 | Inside Out | Beginner | nested calls run innermost first |
| 5 | Return Ends the Function | Beginner | early `return` without `else` |
| 6 | Say It Out Loud | Beginner | a function that prints and returns nothing |
| 7 | Print and Return | Beginner | a side effect plus a returned result |
| 8 | A Question-Shaped Function | Beginner | a yes/no function with an `is` name |
| 9 | Build a Sentence | Beginner | returning text from two parameters |
| 10 | A Default Value | Beginner | a default parameter |
| 11 | Default for the Second Parameter | Beginner | a required parameter followed by a defaulted one |
| 12 | Missing Means undefined | Beginner | what an unfilled parameter holds |
| 13 | Reuse the Same Recipe | Beginner | one function, two calls, different arguments |
| 14 | Arguments Are Copies | Beginner | changing a parameter leaves the caller alone |
| 15 | Fix the Swapped Arguments | Beginner | an argument-order bug |
| 16 | Fix the Forgotten Parentheses | Beginner | naming a function versus calling it |
| 17 | Fix the Unreachable Line | Beginner | a line after `return` never runs |
| 18 | Sum Up To a Limit | Beginner | a loop inside a function, `return` after the loop |
| 19 | Smallest of Three | Beginner | a bigger function built from a smaller one |
| 20 | Fix the Print That Should Return | Beginner | printing instead of returning breaks the caller |
| 21 | Zero Is Not Missing | Basic | defaults apply only to `undefined` |
| 22 | Default From an Earlier Parameter | Basic | a default that uses another parameter |
| 23 | Extract the Repeated Calculation | Basic | pulling repeated work into a helper |
| 24 | Unit Conversions in Layers | Basic | a chain of functions, each calling the next |
| 25 | Write a Function Expression | Basic | a function stored in a `const` box |
| 26 | Call Before You Define It | Basic | declaration versus expression timing |
| 27 | Return Inside a Loop | Basic | leaving a loop and function with `return` |
| 28 | Combine Small Questions | Basic | yes/no helpers joined with `&&` |
| 29 | Parameter Controls a Loop | Basic | a parameter decides how many repeats |
| 30 | Return the Text Instead of Printing It | Basic | building and returning a string |
| 31 | Digit Tools | Intermediate | tiny helpers feeding a loop |
| 32 | Least Common Multiple from GCD | Intermediate | reusing one function inside another |
| 33 | Call It Once | Intermediate | store a result instead of calling twice |
| 34 | Fix the Early Return in a Loop | Intermediate | where `return true` belongs |
| 35 | Pack Two Results in One String | Intermediate | one return value, two facts |
| 36 | Format a Duration | Intermediate | a formatting helper used three times |
| 37 | Skip the Middle Default | Intermediate | passing `undefined` on purpose |
| 38 | Guard Against Division by Zero | Intermediate | a guard clause that returns a safe value |
| 39 | Remove the Copy-Paste | Intermediate | one helper replaces three repeated chains |
| 40 | Loop or Formula | Intermediate | comparing two versions with a checker function |
| 41 | Count the Primes | Medium | a yes/no helper called inside a loop |
| 42 | Collatz Steps | Medium | a one-step helper driven by a loop |
| 43 | Reverse the Digits | Medium | a helper feeding a palindrome test |
| 44 | Fewest Coins | Medium | greedy choice split into helpers |
| 45 | Day of the Year | Medium | a lookup helper called in a loop |
| 46 | Pick a Function by Name | Medium | functions stored in a `let` box |
| 47 | Happy Numbers | Medium | iterating a helper until a stopping value |
| 48 | Mini Calculator | Medium | several small functions routed by a string |
| 49 | Minutes Until the Alarm | Medium | wrap-around arithmetic with helpers |
| 50 | Card Number Check | Medium | a checksum built from small functions |

## Problems

### Problem 01: Write the Whole Declaration

- **Difficulty:** Beginner
- **Concepts:** function declaration, parameter, `return`
- **Problem description:** Until now the first line of every function was written for you. This time write the whole declaration yourself: a function named `tripleIt` with one parameter called `number` that returns that number multiplied by 3. A declaration has a keyword, a name, a parameter list in parentheses, and a body in curly braces.
- **Input:** `number`, any number (negative and decimal values included).
- **Output:** `number` multiplied by 3.
- **Constraints:** the input is always a number. Write the function in a new, empty file.
- **Example:**

  ```text
  Input:  tripleIt(4)
  Output: 12
  Input:  tripleIt(0)
  Output: 0
  Input:  tripleIt(-2)
  Output: -6
  ```

- **Explanation:** For `tripleIt(4)` JavaScript creates a box `number` holding `4`, works out `4 * 3`, and hands back `12`. Zero tripled is zero, and a negative number stays negative.
- **Hints:**
  - **Hint 1:** Look back at the first line of any earlier practice template and copy its shape: the keyword, the name, the parentheses.
  - **Hint 2:** The keyword is `function`. After the name come the parentheses with the parameter name inside, then curly braces.
  - **Hint 3:** Between the braces write `return`, the parameter, `* 3`, and a semicolon. There is no semicolon after the closing curly brace.
- **Starter code:**

  ```js
  // TODO: write the declaration of tripleIt. It takes one parameter, number,
  // and returns number multiplied by 3.
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Mind the Order

- **Difficulty:** Beginner
- **Concepts:** two parameters, arguments matched by position
- **Problem description:** A budget app tells you how much money is left. Fill in `moneyLeft` so that it returns the budget minus the amount spent. The call `moneyLeft(100, 30)` puts `100` into `budget` and `30` into `spent`, because arguments fill parameters **by position**. Calling it as `moneyLeft(30, 100)` swaps the roles, so the answer changes.
- **Input:** `budget` and `spent`, both numbers.
- **Output:** `budget` minus `spent`. Overspending gives a negative number, not an error.
- **Constraints:** both inputs are numbers.
- **Example:**

  ```text
  Input:  moneyLeft(100, 30)
  Output: 70
  Input:  moneyLeft(30, 100)
  Output: -70
  ```

- **Explanation:** In the first call `budget` is 100 and `spent` is 30, so `100 - 30` is 70. In the second call the same numbers arrive in the other order, so `budget` is 30 and `spent` is 100, and `30 - 100` is -70.
- **Hints:**
  - **Hint 1:** Say out loud which input goes first in the call, and which parameter receives it.
  - **Hint 2:** Subtraction is not symmetric: `a - b` and `b - a` are different.
  - **Hint 3:** Return the first parameter minus the second parameter.
- **Starter code:**

  ```js
  function moneyLeft(budget, spent) {
    // TODO: return the budget minus the amount spent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Call Inside an Expression

- **Difficulty:** Beginner
- **Concepts:** calling a function from another function, a call as a value
- **Problem description:** The starter already contains a finished helper, `squareOf`. Fill in `sumOfTwoSquares` so that it returns the square of the first number plus the square of the second, and **use `squareOf` for the squaring** instead of multiplying again. A call such as `squareOf(3)` evaluates to a value, so it can sit on either side of a `+`.
- **Input:** `first` and `second`, any numbers.
- **Output:** `first` squared plus `second` squared.
- **Constraints:** leave `squareOf` exactly as given.
- **Example:**

  ```text
  Input:  sumOfTwoSquares(3, 4)
  Output: 25
  Input:  sumOfTwoSquares(-2, 2)
  Output: 8
  ```

- **Explanation:** `squareOf(3)` is 9 and `squareOf(4)` is 16, and `9 + 16` is 25. A negative number squared is positive, so `-2` gives 4, and `4 + 4` is 8.
- **Hints:**
  - **Hint 1:** What does the call `squareOf(3)` evaluate to?
  - **Hint 2:** A call is an expression, so you can add two of them with `+`.
  - **Hint 3:** `return`, a call with `first`, a plus sign, a call with `second`, then a semicolon.
- **Starter code:**

  ```js
  function squareOf(side) {
    return side * side;
  }

  function sumOfTwoSquares(first, second) {
    // TODO: return squareOf(first) plus squareOf(second)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Inside Out

- **Difficulty:** Beginner
- **Concepts:** nested calls, order of evaluation
- **Problem description:** When a call is written inside another call's parentheses, the **inner call runs first** and its returned value becomes the outer call's argument. The starter has two finished helpers, `addOneTo` and `doubleOf`. Fill in `doubleThenAddOne` (double first, then add one) and `addOneThenDouble` (add one first, then double). Build each by putting one helper call inside the other.
- **Input:** `number`, any number.
- **Output:** `doubleThenAddOne(number)` returns `number * 2 + 1`. `addOneThenDouble(number)` returns `(number + 1) * 2`.
- **Constraints:** use the two helpers; do not repeat their arithmetic.
- **Example:**

  ```text
  Input:  doubleThenAddOne(5)
  Output: 11
  Input:  addOneThenDouble(5)
  Output: 12
  Input:  addOneThenDouble(0)
  Output: 2
  ```

- **Explanation:** For `doubleThenAddOne(5)`: `doubleOf(5)` gives 10, then `addOneTo(10)` gives 11. For `addOneThenDouble(5)`: `addOneTo(5)` gives 6, then `doubleOf(6)` gives 12. The same two helpers in a different nesting give different answers.
- **Hints:**
  - **Hint 1:** Which step must happen first? The value of that step becomes the input of the next one.
  - **Hint 2:** The step that happens first is the one in the **innermost** parentheses.
  - **Hint 3:** For doubling first, write `addOneTo(doubleOf(number))`. Do the same kind of nesting, reversed, for the other function.
- **Starter code:**

  ```js
  function addOneTo(number) {
    return number + 1;
  }

  function doubleOf(number) {
    return number * 2;
  }

  function doubleThenAddOne(number) {
    // TODO: double the number first, then add one, using the helpers
  }

  function addOneThenDouble(number) {
    // TODO: add one first, then double, using the helpers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Return Ends the Function

- **Difficulty:** Beginner
- **Concepts:** early `return`, a function that stops at the first match
- **Problem description:** A `return` ends the function at once, so later lines never run. That lets you write a chain of `if` statements **without any `else`**: each `if` returns when it matches, and a function that did not return keeps going. Fill in `signName` so that it returns `'negative'`, `'zero'` or `'positive'` for a number, using only `if` statements that return.
- **Input:** `number`, any number.
- **Output:** `'negative'` if below zero, `'zero'` if exactly zero, `'positive'` otherwise.
- **Constraints:** the input is always a number. Do not use `else`.
- **Example:**

  ```text
  Input:  signName(-7)
  Output: negative
  Input:  signName(0)
  Output: zero
  Input:  signName(3.5)
  Output: positive
  ```

- **Explanation:** For `-7` the first `if` is true, so the function returns `'negative'` and never reads the lines below. For `0` the first `if` is false and the second is true. For `3.5` both are false, so the last line, a plain `return 'positive';`, runs.
- **Hints:**
  - **Hint 1:** Decide which cases must be handled before the final answer.
  - **Hint 2:** Each special case is an `if` with a `return` inside its braces.
  - **Hint 3:** Check negative, then zero, then end with `return 'positive';` on its own line.
- **Starter code:**

  ```js
  function signName(number) {
    // TODO: return 'negative', 'zero' or 'positive' using early returns and no else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Say It Out Loud

- **Difficulty:** Beginner
- **Concepts:** `console.log` inside a function, a function with no `return`
- **Problem description:** Some functions exist to **show** something rather than hand it back. Fill in `printGreeting` so that it prints `Hello, `, the name and an exclamation mark using `console.log`, with no `return`. Run it in your own file and look at the terminal. A call to a function without `return` evaluates to `undefined`.
- **Input:** `name`, a string (it may be empty).
- **Output:** prints one line of the form `Hello, Maya!`. Nothing is returned.
- **Constraints:** print exactly one line, built from a single piece of text (use `+` or a template literal).
- **Example:**

  ```text
  Input:  printGreeting('Maya')
  Printed: Hello, Maya!
  Input:  printGreeting('')
  Printed: Hello, !
  ```

- **Explanation:** For `'Maya'` the function builds the text `Hello, Maya!` and `console.log` shows it. For the empty name the text is `Hello, !`. In both cases the call itself evaluates to `undefined`, because nothing is returned.
- **Hints:**
  - **Hint 1:** Decide which pieces make up the line: fixed text, the input, more fixed text.
  - **Hint 2:** Join the pieces into one string, then pass that string to `console.log`.
  - **Hint 3:** `console.log('Hello, ' + name + '!');` and no `return` line.
- **Starter code:**

  ```js
  function printGreeting(name) {
    // TODO: print Hello, then the name, then an exclamation mark, with console.log
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Print and Return

- **Difficulty:** Beginner
- **Concepts:** side effect plus result, `console.log` and `return` in one function
- **Problem description:** A function may do both jobs: show something **and** hand back an answer. Fill in `announceAndDouble` so that it prints the line `Doubling ` followed by the number, and then returns the number multiplied by 2. The printed line is for a human reading the terminal; the returned value is for the code that made the call.
- **Input:** `number`, any number.
- **Output:** prints `Doubling <number>`, and returns `number * 2`.
- **Constraints:** print exactly one line, and print it **before** returning.
- **Example:**

  ```text
  Input:  announceAndDouble(4)
  Printed: Doubling 4
  Output:  8
  Input:  announceAndDouble(0)
  Printed: Doubling 0
  Output:  0
  ```

- **Explanation:** For `4` the function prints `Doubling 4`, then works out `4 * 2` and returns `8`. The caller can use the 8, for example `announceAndDouble(4) + 1` is 9, but it cannot use the printed text.
- **Hints:**
  - **Hint 1:** Which of the two jobs must come first, and why can nothing come after `return`?
  - **Hint 2:** Print first, with the number joined to the fixed text. Then return.
  - **Hint 3:** One `console.log` line, then `return number * 2;` as the last line.
- **Starter code:**

  ```js
  function announceAndDouble(number) {
    // TODO: print "Doubling " followed by the number, then return the number times 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: A Question-Shaped Function

- **Difficulty:** Beginner
- **Concepts:** boolean result, `%`, naming a yes/no function
- **Problem description:** Functions that answer a yes/no question are named like questions: `isEven`, `hasDiscount`, `canVote`. Fill in `isEven` so that it returns `true` when the number divides by 2 with no remainder, and `false` otherwise. Remember the remainder operator `%` from the operators lesson: `7 % 2` is `1`.
- **Input:** `number`, a whole number (negative values and zero included).
- **Output:** the boolean `true` or `false`.
- **Constraints:** the input is always a whole number. Return a boolean, not the text `'true'`.
- **Example:**

  ```text
  Input:  isEven(10)
  Output: true
  Input:  isEven(7)
  Output: false
  Input:  isEven(0)
  Output: true
  ```

- **Explanation:** `10 % 2` is `0`, so the answer is `true`. `7 % 2` is `1`, so the answer is `false`. Zero divides by 2 with no remainder, so zero is even.
- **Hints:**
  - **Hint 1:** What does the remainder operator give for an even number?
  - **Hint 2:** A comparison with `===` already evaluates to a boolean.
  - **Hint 3:** You can return the comparison directly: no `if` statement is needed.
- **Starter code:**

  ```js
  function isEven(number) {
    // TODO: return true when number % 2 is 0, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Build a Sentence

- **Difficulty:** Beginner
- **Concepts:** two parameters, template literal, returning a string
- **Problem description:** Fill in `makeIntroduction` so that it **returns** a sentence of the form `Hi, I am Maya and I like chess.` built from a name and a hobby. A template literal (text in backticks with `${...}` holes) is a tidy way to place parameters into fixed text. Return the sentence; do not print it, so that a test can check it.
- **Input:** `name` and `hobby`, both strings (either may be empty).
- **Output:** the string `Hi, I am <name> and I like <hobby>.` with a full stop at the end.
- **Constraints:** do not change or trim the inputs.
- **Example:**

  ```text
  Input:  makeIntroduction('Maya', 'chess')
  Output: Hi, I am Maya and I like chess.
  Input:  makeIntroduction('Leo', '')
  Output: Hi, I am Leo and I like .
  ```

- **Explanation:** Each `${...}` hole is replaced by the value of the expression inside it. With an empty hobby the second hole contributes nothing, which leaves a space before the full stop.
- **Hints:**
  - **Hint 1:** Write the sentence once with fixed text, then decide where the two inputs go.
  - **Hint 2:** Use backticks around the sentence and `${name}` and `${hobby}` for the holes.
  - **Hint 3:** `return` followed by the template literal and a semicolon.
- **Starter code:**

  ```js
  function makeIntroduction(name, hobby) {
    // TODO: return the sentence "Hi, I am <name> and I like <hobby>."
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: A Default Value

- **Difficulty:** Beginner
- **Concepts:** default parameter
- **Problem description:** A **default parameter** gives an input a fallback value that is used when the caller leaves the argument out. Fill in `welcomeGuest` so that it returns `Welcome, ` followed by the name and an exclamation mark, and so that the name is `'guest'` when no argument is given. Write the default in the parameter list, as `name = 'guest'`, not in the body.
- **Input:** `name`, a string. It may be left out.
- **Output:** the string `Welcome, <name>!`.
- **Constraints:** use a default parameter; do not use an `if` statement.
- **Example:**

  ```text
  Input:  welcomeGuest('Maya')
  Output: Welcome, Maya!
  Input:  welcomeGuest()
  Output: Welcome, guest!
  ```

- **Explanation:** With an argument, `name` holds `'Maya'`. With no argument, `name` would be `undefined`, so the default `'guest'` is used instead.
- **Hints:**
  - **Hint 1:** Without a default, what would `name` hold for the call `welcomeGuest()`?
  - **Hint 2:** A default is written with `=` right after the parameter name, inside the parentheses.
  - **Hint 3:** Change the header to `function welcomeGuest(name = 'guest')`, then build the sentence as in Problem 09.
- **Starter code:**

  ```js
  function welcomeGuest(name) {
    // TODO: give name the default 'guest' in the header, then return Welcome, <name>!
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Default for the Second Parameter

- **Difficulty:** Beginner
- **Concepts:** required parameter plus a defaulted parameter, default placed last
- **Problem description:** A delivery company charges per kilogram. The weight must always be supplied, but the rate is 2 per kilogram unless the caller gives another rate. Fill in `shippingCost` so that it returns the weight multiplied by the rate, with `ratePerKg` defaulting to `2`. A parameter with a default goes **after** the ones without, so that callers can leave it off.
- **Input:** `weightKg`, a number; `ratePerKg`, a number that may be left out.
- **Output:** `weightKg * ratePerKg`.
- **Constraints:** `0 <= weightKg <= 1000`; use a default parameter, not an `if`.
- **Example:**

  ```text
  Input:  shippingCost(5)
  Output: 10
  Input:  shippingCost(5, 3)
  Output: 15
  Input:  shippingCost(0)
  Output: 0
  ```

- **Explanation:** `shippingCost(5)` leaves out the second argument, so `ratePerKg` is 2 and the cost is `5 * 2`. `shippingCost(5, 3)` supplies a rate, so the default is ignored and the cost is `5 * 3`.
- **Hints:**
  - **Hint 1:** Which input is always needed, and which one can have a fallback?
  - **Hint 2:** Write `ratePerKg = 2` in the parameter list, after `weightKg`.
  - **Hint 3:** The body is a single `return` of the two parameters multiplied.
- **Starter code:**

  ```js
  function shippingCost(weightKg, ratePerKg) {
    // TODO: give ratePerKg the default 2 in the header, then return the cost
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Missing Means undefined

- **Difficulty:** Beginner
- **Concepts:** an unfilled parameter holds `undefined`, calling with no arguments
- **Problem description:** JavaScript does not insist that every parameter receives an argument. A parameter that gets nothing holds the special value `undefined`. Fill in `isMissing` so that it returns `true` when the caller supplied no value for `value`, and `false` for every real value, including `0`, the empty string and `false`. Calling `isMissing()` with empty parentheses is perfectly legal.
- **Input:** `value`, anything, or nothing at all.
- **Output:** `true` when `value` is `undefined`, otherwise `false`.
- **Constraints:** compare with `===`. Do not give `value` a default.
- **Example:**

  ```text
  Input:  isMissing()
  Output: true
  Input:  isMissing(0)
  Output: false
  Input:  isMissing('')
  Output: false
  ```

- **Explanation:** In `isMissing()` no argument arrives, so `value` is `undefined` and `undefined === undefined` is `true`. The number `0` and the empty string are real values, not missing ones, so they give `false`.
- **Hints:**
  - **Hint 1:** What does a parameter hold when the call gives it nothing?
  - **Hint 2:** `undefined` is a value you can compare against, like `5` or `'text'`.
  - **Hint 3:** `return value === undefined;`
- **Starter code:**

  ```js
  function isMissing(value) {
    // TODO: return true when value is undefined, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Reuse the Same Recipe

- **Difficulty:** Beginner
- **Concepts:** one function called twice with different arguments, comparing two results
- **Problem description:** A recipe can be used as often as you like, each time with different inputs and fresh boxes. The starter contains a finished helper, `meanOfPair`, which returns the average of two numbers. Fill in `haveSameMean` so that it answers whether the pair `(firstA, secondA)` has the same average as the pair `(firstB, secondB)`. Call `meanOfPair` twice, once for each pair.
- **Input:** `firstA`, `secondA`, `firstB`, `secondB`, all numbers.
- **Output:** `true` when both pairs have the same average, otherwise `false`.
- **Constraints:** use `meanOfPair` for both averages; use only whole numbers and halves.
- **Example:**

  ```text
  Input:  haveSameMean(2, 6, 1, 7)
  Output: true
  Input:  haveSameMean(2, 6, 3, 7)
  Output: false
  ```

- **Explanation:** For the first call, `meanOfPair(2, 6)` is 4 and `meanOfPair(1, 7)` is 4, so they match. For the second call the averages are 4 and 5.
- **Hints:**
  - **Hint 1:** How many averages do you need, and what are their inputs?
  - **Hint 2:** Each call to `meanOfPair` evaluates to a number, so you can compare two calls with `===`.
  - **Hint 3:** `return` the first call, `===`, the second call.
- **Starter code:**

  ```js
  function meanOfPair(first, second) {
    return (first + second) / 2;
  }

  function haveSameMean(firstA, secondA, firstB, secondB) {
    // TODO: return true when meanOfPair(firstA, secondA) equals meanOfPair(firstB, secondB)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Arguments Are Copies

- **Difficulty:** Beginner
- **Concepts:** parameters are copies, reassigning a parameter
- **Problem description:** When you call `scoreAfterBonus(myScore, 10)`, the function receives a **copy** of the value in `myScore`. Fill in `scoreAfterBonus` so that it changes the parameter `score` directly (`score = score + bonus;`) and then returns it. This is allowed, and it changes only the function's own box. The caller's variable `myScore` stays exactly as it was.
- **Input:** `score` and `bonus`, both numbers.
- **Output:** the score plus the bonus.
- **Constraints:** reassign the parameter `score` inside the function, on purpose, to see that the caller is unaffected.
- **Example:**

  ```text
  Input:  const myScore = 40;  scoreAfterBonus(myScore, 10)
  Output: 50   (and myScore is still 40 afterwards)
  Input:  const level = 7;  scoreAfterBonus(level, 0)
  Output: 7    (and level is still 7)
  ```

- **Explanation:** The call copies 40 into the function's `score` box. `score = score + bonus;` replaces that box's contents with 50, and the function returns 50. The outside box `myScore` was never touched.
- **Hints:**
  - **Hint 1:** Parameters are ordinary boxes, so you may assign to them.
  - **Hint 2:** The statement `score = score + bonus;` reads the old value, adds, and stores the sum back.
  - **Hint 3:** First the assignment, then `return score;`.
- **Starter code:**

  ```js
  function scoreAfterBonus(score, bonus) {
    // TODO: add the bonus to the score parameter itself, then return score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Swapped Arguments

- **Difficulty:** Beginner
- **Concepts:** argument order, reading a call against its definition
- **Problem description:** A programmer wrote `saleLabel`, which should describe a sale price such as `Sale price: 180`. It calls the finished helper `priceAfterDiscount(price, percentOff)`, but the two arguments are in the wrong order. JavaScript raises no error, because both are numbers, and the label shows a strange price. Find the bug and fix the call.
- **Input:** `price` and `percentOff`, numbers (`0 <= percentOff <= 100`).
- **Output:** the string `Sale price: ` followed by the discounted price.
- **Constraints:** do not change `priceAfterDiscount`; fix only the call inside `saleLabel`.
- **Example:**

  ```text
  Input:  saleLabel(200, 10)
  Output: Sale price: 180
  Input:  saleLabel(50, 0)
  Output: Sale price: 50
  ```

- **Explanation:** The correct call is `priceAfterDiscount(200, 10)`: 10 percent of 200 is 20, and `200 - 20` is 180. The buggy call is `priceAfterDiscount(10, 200)`, which takes 200 percent off a price of 10 and gives `Sale price: -10`.
- **Hints:**
  - **Hint 1:** Read the helper's parameter list from left to right. What does it expect first?
  - **Hint 2:** Compare it with the argument list in `saleLabel`. Do the names line up?
  - **Hint 3:** Swap the two arguments inside the call.
- **Starter code:**

  ```js
  function priceAfterDiscount(price, percentOff) {
    return price - price * percentOff / 100;
  }

  function saleLabel(price, percentOff) {
    // TODO: the arguments in the next line are in the wrong order; fix the call
    const salePrice = priceAfterDiscount(percentOff, price);
    return 'Sale price: ' + salePrice;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Forgotten Parentheses

- **Difficulty:** Beginner
- **Concepts:** naming a function versus calling it, parentheses mean "run it"
- **Problem description:** `timesThreePlusTen` is meant to multiply a number by 3 and add 10, using the finished helper `timesThree`. A programmer wrote the helper's name but no parentheses and no argument. JavaScript treats the bare name as the function itself and tries to add `10` to it, which does not give a number. Fix the line so that the helper is actually **called**.
- **Input:** `number`, any number.
- **Output:** `number * 3 + 10`.
- **Constraints:** do not change `timesThree`; fix only the line in `timesThreePlusTen`.
- **Example:**

  ```text
  Input:  timesThreePlusTen(5)
  Output: 25
  Input:  timesThreePlusTen(0)
  Output: 10
  ```

- **Explanation:** `timesThree(5)` evaluates to 15, and `15 + 10` is 25. The buggy line has `timesThree + 10`: the function itself, converted to text, with `10` joined on the end, which is a long string and not a number.
- **Hints:**
  - **Hint 1:** What do the parentheses after a function's name do?
  - **Hint 2:** The call needs the function's name, parentheses, and the value to hand it.
  - **Hint 3:** Replace `timesThree` with `timesThree(number)`.
- **Starter code:**

  ```js
  function timesThree(number) {
    return number * 3;
  }

  function timesThreePlusTen(number) {
    // TODO: the next line names the helper but never calls it; fix it
    return timesThree + 10;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Unreachable Line

- **Difficulty:** Beginner
- **Concepts:** `return` ends the function, lines after it never run
- **Problem description:** `priceAfterCoupon` should take a coupon amount off a price, never going below zero. It returns the **unchanged** price, because the calculation sits on a line **after** a `return`, where it can never run. Fix it so that it returns the reduced price. If the coupon is at least the price, the result is `0`.
- **Input:** `price` and `coupon`, both numbers that are `>= 0`.
- **Output:** `price - coupon`, or `0` if the coupon is at least the price.
- **Constraints:** keep the early return for the large-coupon case.
- **Example:**

  ```text
  Input:  priceAfterCoupon(50, 8)
  Output: 42
  Input:  priceAfterCoupon(5, 8)
  Output: 0
  Input:  priceAfterCoupon(10, 10)
  Output: 0
  ```

- **Explanation:** In the first call the coupon is smaller than the price, so the answer is `50 - 8`. In the others the coupon covers the whole price, so the early `return 0;` ends the function.
- **Hints:**
  - **Hint 1:** Read the function top to bottom, and stop at the first `return` that can run.
  - **Hint 2:** The line `const reduced = price - coupon;` sits after `return price;`. Which comes first, working out or handing back?
  - **Hint 3:** Delete `return price;`, keep the calculation, and put `return reduced;` after it.
- **Starter code:**

  ```js
  function priceAfterCoupon(price, coupon) {
    if (coupon >= price) {
      return 0;
    }
    return price;
    // TODO: the line below never runs; fix the function so it returns the reduced price
    const reduced = price - coupon;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Sum Up To a Limit

- **Difficulty:** Beginner
- **Concepts:** a loop inside a function, `return` after the loop
- **Problem description:** Fill in `sumUpToLimit` so that it adds every whole number from 1 up to and including `limit`. Use a `for` loop and a `let` box for the total, and `return` the total **after** the loop; returning inside the loop would stop it after the first round.
- **Input:** `limit`, a whole number `>= 0`.
- **Output:** `1 + 2 + ... + limit`. For `limit` 0 the total is `0` because there is nothing to add.
- **Constraints:** `0 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  sumUpToLimit(4)
  Output: 10
  Input:  sumUpToLimit(1)
  Output: 1
  Input:  sumUpToLimit(0)
  Output: 0
  ```

- **Explanation:** For `4` the loop adds 1, 2, 3 and 4 to a total that starts at 0: `0 + 1 + 2 + 3 + 4` is 10. For `0` the loop condition `1 <= 0` is false at once, so the function returns the starting total.
- **Hints:**
  - **Hint 1:** What must the total hold before the first number is added?
  - **Hint 2:** Count from 1 to `limit` and add the counter to the total each round.
  - **Hint 3:** `let total = 0;`, a `for` loop from 1 to `limit`, `total = total + counter;`, and a `return total;` below the loop's closing brace.
- **Starter code:**

  ```js
  function sumUpToLimit(limit) {
    // TODO: add 1 + 2 + ... + limit with a loop, then return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Smallest of Three

- **Difficulty:** Beginner
- **Concepts:** building a bigger function from a smaller one, nested calls
- **Problem description:** Finding the smallest of three numbers is easier when you already have a function that finds the smaller of two. The starter contains a finished helper `smallerOfTwo`. Fill in `smallestOfThree` so that it uses the helper: find the smaller of two of the numbers, and then compare that winner with the third.
- **Input:** `first`, `second` and `third`, any numbers.
- **Output:** the smallest of the three.
- **Constraints:** use `smallerOfTwo`; do not write another comparison of your own.
- **Example:**

  ```text
  Input:  smallestOfThree(5, 2, 9)
  Output: 2
  Input:  smallestOfThree(3, 3, 3)
  Output: 3
  Input:  smallestOfThree(-1, -5, 0)
  Output: -5
  ```

- **Explanation:** For `(5, 2, 9)`, `smallerOfTwo(2, 9)` is 2, and `smallerOfTwo(5, 2)` is 2. When all three are equal, any of them is the answer.
- **Hints:**
  - **Hint 1:** The smallest of three is the smaller of "one of them" and "the smallest of the other two".
  - **Hint 2:** The inner call finds the smaller of `second` and `third`.
  - **Hint 3:** Pass `first` and that inner call's result to `smallerOfTwo`.
- **Starter code:**

  ```js
  function smallerOfTwo(first, second) {
    if (first < second) {
      return first;
    }
    return second;
  }

  function smallestOfThree(first, second, third) {
    // TODO: use smallerOfTwo to find the smallest of the three
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Print That Should Return

- **Difficulty:** Beginner
- **Concepts:** `return` versus `console.log`, a missing return surfacing as `NaN` in the caller
- **Problem description:** `halfOfSum` calls `addTwoNumbers` and divides the answer by 2. But `addTwoNumbers` **prints** the sum instead of handing it back, so `halfOfSum` receives `undefined`, and `undefined / 2` is `NaN`. The bug is in `addTwoNumbers`, but the wrong value shows up in a different function. Fix `addTwoNumbers` so that it returns the sum.
- **Input:** `first` and `second`, any numbers.
- **Output:** `halfOfSum(first, second)` returns `(first + second) / 2`. `addTwoNumbers` must **return** `first + second`.
- **Constraints:** after the fix, nothing should be printed.
- **Example:**

  ```text
  Input:  halfOfSum(4, 6)
  Output: 5
  Input:  halfOfSum(0, 0)
  Output: 0
  ```

- **Explanation:** After the fix, `addTwoNumbers(4, 6)` evaluates to 10 and `10 / 2` is 5. Before the fix it printed `10` but evaluated to `undefined`, so `halfOfSum` gave `NaN`.
- **Hints:**
  - **Hint 1:** Which function produces the wrong value, and which one shows the symptom?
  - **Hint 2:** What does a call evaluate to when the function never reaches a `return`?
  - **Hint 3:** Replace the `console.log(...)` line inside `addTwoNumbers` with a `return` of the same expression.
- **Starter code:**

  ```js
  function addTwoNumbers(first, second) {
    // TODO: this prints the sum but it must return it instead
    console.log(first + second);
  }

  function halfOfSum(first, second) {
    return addTwoNumbers(first, second) / 2;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Zero Is Not Missing

- **Difficulty:** Basic
- **Concepts:** default parameters apply only to `undefined`, `0` is a real value
- **Problem description:** A shop gives every customer a 3-unit account credit unless the caller states another amount. A credit of `0` is a legitimate request. Fill in `priceAfterCredit` so that it returns the price minus the credit, with `creditAmount` defaulting to `3`. First predict what `const credit = creditAmount || 3;` would do for a call with `0`; a default parameter reacts only to a **missing** argument.
- **Input:** `price` and `creditAmount` (a number that may be left out), both `>= 0`.
- **Output:** `price - creditAmount`, using 3 when no credit amount is given.
- **Constraints:** use a default parameter; do not use `||` or an `if`.
- **Example:**

  ```text
  Input:  priceAfterCredit(20)
  Output: 17
  Input:  priceAfterCredit(20, 0)
  Output: 20
  Input:  priceAfterCredit(20, 5)
  Output: 15
  ```

- **Explanation:** With no second argument `creditAmount` is 3: `20 - 3`. With `0` the default is **not** used, because `0` is a real value: `20 - 0`. With `||`, the `0` would count as "no value" and the answer would wrongly be 17.
- **Hints:**
  - **Hint 1:** Which values trigger a default: every "empty-looking" value, or only one?
  - **Hint 2:** Put `creditAmount = 3` in the header.
  - **Hint 3:** The body is one subtraction, returned.
- **Starter code:**

  ```js
  function priceAfterCredit(price, creditAmount) {
    // TODO: default creditAmount to 3 in the header, then return the reduced price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Default From an Earlier Parameter

- **Difficulty:** Basic
- **Concepts:** a default value that uses an earlier parameter
- **Problem description:** A default can be worked out from parameters written **before** it. Fill in `boxFootprint` so that it returns the floor area (length times width) of a box. When no width is given the box is square, so the width defaults to the length: write `width = length`.
- **Input:** `length`, a number; `width`, a number that may be left out.
- **Output:** `length * width`, with `width` equal to `length` when missing.
- **Constraints:** `0 <= length <= 1000` and `0 <= width <= 1000`.
- **Example:**

  ```text
  Input:  boxFootprint(4, 5)
  Output: 20
  Input:  boxFootprint(4)
  Output: 16
  Input:  boxFootprint(0)
  Output: 0
  ```

- **Explanation:** In `boxFootprint(4)` there is no width, so `width` copies the value of `length` (4), and the area is `4 * 4`. The default can use `length` because `length` is already filled in.
- **Hints:**
  - **Hint 1:** Parameters are filled from left to right. Which one is already known when the second is filled?
  - **Hint 2:** A default is any expression, so it can name an earlier parameter.
  - **Hint 3:** The header is `function boxFootprint(length, width = length)`.
- **Starter code:**

  ```js
  function boxFootprint(length, width) {
    // TODO: default width to length in the header, then return length times width
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Extract the Repeated Calculation

- **Difficulty:** Basic
- **Concepts:** extracting a helper function, decomposition
- **Problem description:** A bill is the amount plus a tip plus tax, and both are a percentage of the amount. A first draft repeated `amount * percent / 100` twice. Write a helper `percentOf` that returns a percentage of an amount, and `billTotal`, which uses it once for the tip and once for the tax. The percentage rule should appear in exactly one place.
- **Input:** `percentOf(amount, percent)` takes two numbers. `billTotal(amount, tipPercent, taxPercent)` takes three numbers.
- **Output:** `percentOf` returns `amount * percent / 100`. `billTotal` returns the amount plus the tip plus the tax.
- **Constraints:** use only whole numbers; `billTotal` must call `percentOf` rather than repeat its formula.
- **Example:**

  ```text
  Input:  percentOf(200, 10)
  Output: 20
  Input:  billTotal(200, 10, 5)
  Output: 230
  Input:  billTotal(80, 0, 0)
  Output: 80
  ```

- **Explanation:** For `billTotal(200, 10, 5)` the tip is `percentOf(200, 10)`, which is 20, and the tax is `percentOf(200, 5)`, which is 10. The total is `200 + 20 + 10`.
- **Hints:**
  - **Hint 1:** Look for the sentence that is said twice. That sentence becomes the helper.
  - **Hint 2:** Write `percentOf` first and test it alone.
  - **Hint 3:** In `billTotal`, store the tip and the tax in two `const` boxes, each from a `percentOf` call, and return the sum of the three.
- **Starter code:**

  ```js
  function percentOf(amount, percent) {
    // TODO: return the given percentage of the amount
  }

  function billTotal(amount, tipPercent, taxPercent) {
    // TODO: use percentOf for the tip and for the tax, then return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Unit Conversions in Layers

- **Difficulty:** Basic
- **Concepts:** a chain of functions, each calling the one below it
- **Problem description:** Build three conversions as a ladder. Only `secondsFromMinutes` may use the number 60. `secondsFromHours` must turn hours into minutes and call `secondsFromMinutes`; `secondsFromDays` must turn days into hours and call `secondsFromHours`. Each layer trusts the one below it.
- **Input:** one whole number each: `minutes`, `hours` or `days`.
- **Output:** the number of seconds.
- **Constraints:** the inputs are whole numbers `>= 0`.
- **Example:**

  ```text
  Input:  secondsFromMinutes(2)
  Output: 120
  Input:  secondsFromHours(1)
  Output: 3600
  Input:  secondsFromDays(1)
  Output: 86400
  ```

- **Explanation:** One day is 24 hours, which is 1440 minutes, which is `1440 * 60 = 86400` seconds. The days function passes `1 * 24` to the hours function, which passes `24 * 60` to the minutes function.
- **Hints:**
  - **Hint 1:** What is one unit worth in terms of the next smaller unit?
  - **Hint 2:** Convert to the next smaller unit, then call the function that already handles that unit.
  - **Hint 3:** `secondsFromHours(hours)` returns `secondsFromMinutes(hours * 60)`. Do the same kind of step for days, with 24.
- **Starter code:**

  ```js
  function secondsFromMinutes(minutes) {
    // TODO: return the number of seconds in the given minutes
  }

  function secondsFromHours(hours) {
    // TODO: convert hours to minutes, then call secondsFromMinutes
  }

  function secondsFromDays(days) {
    // TODO: convert days to hours, then call secondsFromHours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Write a Function Expression

- **Difficulty:** Basic
- **Concepts:** function expression, a function stored in a `const` box, semicolon
- **Problem description:** The starter stores a function in a `const` box named `rectanglePerimeter`: a **function expression**. Fill in its body so that it returns the perimeter of a rectangle, twice the sum of width and height. Calling it looks the same as calling a declaration. Note the semicolon after the closing brace, and that the function exists only after its line has run.
- **Input:** `width` and `height`, numbers `>= 0`.
- **Output:** `2 * (width + height)`.
- **Constraints:** keep the expression form; do not turn it into a declaration.
- **Example:**

  ```text
  Input:  rectanglePerimeter(3, 4)
  Output: 14
  Input:  rectanglePerimeter(0, 5)
  Output: 10
  Input:  rectanglePerimeter(2.5, 2.5)
  Output: 10
  ```

- **Explanation:** For `(3, 4)` the sum is 7, and twice 7 is 14. For `(0, 5)` the rectangle is flat, so the perimeter is the two long sides, `2 * 5`.
- **Hints:**
  - **Hint 1:** The body between the braces is written exactly as in a declaration.
  - **Hint 2:** Add the two sides first, then double the sum. Parentheses control the order.
  - **Hint 3:** `return 2 * (width + height);`
- **Starter code:**

  ```js
  const rectanglePerimeter = function (width, height) {
    // TODO: return twice the sum of width and height
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Call Before You Define It

- **Difficulty:** Basic
- **Concepts:** declaration versus function expression, order of lines
- **Problem description:** The starter file crashes before any check runs: a function expression does not exist until its line has run, but the file calls it one line **earlier**. Fix it two ways. First keep the expression and change only the **order of the lines**. Second, turn the expression into a declaration and keep the original order, which a declaration allows. Make both `assert.equal` lines pass in each version.
- **Input:** none. This is a whole small program.
- **Output:** no printed output, no error: both checks pass.
- **Constraints:** do not change the numbers or the two `assert.equal` lines.
- **Example:**

  ```text
  Input:  the starter file exactly as given
  Output: ReferenceError: Cannot access 'addServiceCharge' before initialization
  Input:  your reordered file
  Output: (no output, no error)
  Input:  your declaration version in the original order
  Output: (no output, no error)
  ```

- **Explanation:** In the starter, line 2 asks for `addServiceCharge` while its `const` box is still empty. Defining it first fills the box. A declaration works in any order (the next lesson explains how).
- **Hints:**
  - **Hint 1:** Read the error message: which name is being used before it is ready?
  - **Hint 2:** For the first fix, which of the two statements must run first?
  - **Hint 3:** For the second fix, replace `const addServiceCharge = function (price) {...};` by `function addServiceCharge(price) {...}` (no semicolon).
- **Starter code:**

  ```js
  const assert = require('node:assert/strict');

  // TODO: this file crashes with "Cannot access 'addServiceCharge' before initialization".
  // Fix it by changing only the ORDER of the lines, then try the declaration version too.
  const priceWithCharge = addServiceCharge(100);

  const addServiceCharge = function (price) {
    return price * 1.25;
  };

  assert.equal(priceWithCharge, 125);
  assert.equal(addServiceCharge(8), 10);
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Return Inside a Loop

- **Difficulty:** Basic
- **Concepts:** `return` inside a loop, stopping at the first match, returning `-1` after the loop
- **Problem description:** Fill in `positionOfFirstSpace` so that it returns the position (counting from 0) of the first space in a text, or `-1` if there is none. Use a `for` loop over the positions and **return as soon as you find a space**. The `-1` belongs **after** the loop: it means "searched everything, found nothing".
- **Input:** `text`, a string (it may be empty).
- **Output:** the position of the first `' '`, or `-1`.
- **Constraints:** loop over positions `0` up to `text.length - 1`; do not use `indexOf`.
- **Example:**

  ```text
  Input:  positionOfFirstSpace('hello world')
  Output: 5
  Input:  positionOfFirstSpace('nospaces')
  Output: -1
  Input:  positionOfFirstSpace('')
  Output: -1
  ```

- **Explanation:** In `'hello world'` positions 0 to 4 are letters and position 5 is a space, so the function returns 5 without looking at `world`. In `'nospaces'` the loop ends without a match, so `return -1;` runs.
- **Hints:**
  - **Hint 1:** What does the loop need to look at in each round?
  - **Hint 2:** Inside the loop, compare the character at the current position with `' '`. If equal, you have your answer.
  - **Hint 3:** `if (text[position] === ' ') { return position; }` inside the loop, and `return -1;` below the loop.
- **Starter code:**

  ```js
  function positionOfFirstSpace(text) {
    // TODO: loop over the positions; return the position of the first space, or -1 after the loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Combine Small Questions

- **Difficulty:** Basic
- **Concepts:** small yes/no functions, combining them with `&&`
- **Problem description:** A roller coaster admits a rider who is at least 120 cm tall **and** at least 8 years old. Instead of one tangled condition, write three small functions: `isTallEnough`, `isOldEnough`, and `canRideCoaster`, which combines the first two. Each has one job and a name that reads like a question.
- **Input:** `heightCm` and `ageYears`, both whole numbers `>= 0`.
- **Output:** each function returns a boolean.
- **Constraints:** `canRideCoaster` must call the two helper functions, not repeat their comparisons.
- **Example:**

  ```text
  Input:  canRideCoaster(130, 9)
  Output: true
  Input:  canRideCoaster(110, 9)
  Output: false
  Input:  canRideCoaster(120, 8)
  Output: true
  ```

- **Explanation:** For `(130, 9)` both questions say yes. For `(110, 9)` the rider is too short. For `(120, 8)` both values sit exactly on the limits, which count because the rule says "at least".
- **Hints:**
  - **Hint 1:** Write the two helpers first and test each alone.
  - **Hint 2:** "At least" means greater than or equal.
  - **Hint 3:** In `canRideCoaster`, return the first helper's call `&&` the second helper's call.
- **Starter code:**

  ```js
  function isTallEnough(heightCm) {
    // TODO: return true when heightCm is at least 120
  }

  function isOldEnough(ageYears) {
    // TODO: return true when ageYears is at least 8
  }

  function canRideCoaster(heightCm, ageYears) {
    // TODO: return true only when both helper functions answer true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Parameter Controls a Loop

- **Difficulty:** Basic
- **Concepts:** a parameter that sets how many times a loop runs, building a string
- **Problem description:** Fill in `countdownText` so that it returns a countdown as one text: the numbers from `start` down to 1, each followed by a comma and a space, then `liftoff!`. For a start of 3 the text is `3, 2, 1, liftoff!`. A start of 0 gives just `liftoff!`.
- **Input:** `start`, a whole number `>= 0`.
- **Output:** the countdown as a string.
- **Constraints:** `0 <= start <= 100`. Return the text; do not print it.
- **Example:**

  ```text
  Input:  countdownText(3)
  Output: 3, 2, 1, liftoff!
  Input:  countdownText(1)
  Output: 1, liftoff!
  Input:  countdownText(0)
  Output: liftoff!
  ```

- **Explanation:** For `3` the loop adds `3, `, `2, ` and `1, ` to a text that begins empty, and then `liftoff!` is added. For `0` the loop never runs.
- **Hints:**
  - **Hint 1:** Start with an empty text in a `let` box.
  - **Hint 2:** Count **down** from `start` while the counter is at least 1, adding each number and `', '` to the text.
  - **Hint 3:** After the loop, `return text + 'liftoff!';`.
- **Starter code:**

  ```js
  function countdownText(start) {
    // TODO: build the countdown text with a loop, then return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Return the Text Instead of Printing It

- **Difficulty:** Basic
- **Concepts:** building a result and returning it instead of printing inside a loop
- **Problem description:** A colleague printed a times-table row with `console.log` inside a loop. That cannot be tested, because the answer exists only on the screen. Write `timesRowText` so that it **returns** the first `count` multiples of `number` as one text, separated by single spaces, with no space at the start or end: `3 6 9 12` for 3 and 4.
- **Input:** `number`, a whole number; `count`, a whole number `>= 0`.
- **Output:** the multiples `number * 1` up to `number * count`, joined by single spaces. For `count` 0 the text is empty.
- **Constraints:** `0 <= count <= 100`. Do not print anything.
- **Example:**

  ```text
  Input:  timesRowText(3, 4)
  Output: 3 6 9 12
  Input:  timesRowText(5, 1)
  Output: 5
  Input:  timesRowText(7, 0)
  Output: (empty text)
  ```

- **Explanation:** For `(3, 4)` the loop produces 3, 6, 9 and 12. A space goes **before** every number except the first, which avoids a stray space at the end. For `(7, 0)` the text stays empty.
- **Hints:**
  - **Hint 1:** Start with an empty text. What goes between two numbers?
  - **Hint 2:** The first number needs no space in front of it, but every later one does.
  - **Hint 3:** In each round, `if (step > 1) { text = text + ' '; }` and then add `number * step`. Return the text after the loop.
- **Starter code:**

  ```js
  function timesRowText(number, count) {
    // TODO: build the row of multiples as one text and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Digit Tools

- **Difficulty:** Intermediate
- **Concepts:** tiny helper functions feeding a loop, decomposition
- **Problem description:** Many number puzzles need the digits of a number one at a time. Write three functions. `lastDigitOf` returns the last digit (the remainder after dividing by 10). `dropLastDigit` returns the number without its last digit (divide by 10, rounded down with `Math.floor`). `sumOfDigits` repeats those steps in a loop until nothing is left, and **must use the other two functions**.
- **Input:** `number`, a whole number `>= 0`.
- **Output:** `lastDigitOf(472)` is 2, `dropLastDigit(472)` is 47, and `sumOfDigits(472)` is 13 (`4 + 7 + 2`).
- **Constraints:** `0 <= number <= 1000000000`. Do not turn the number into text.
- **Example:**

  ```text
  Input:  lastDigitOf(472)
  Output: 2
  Input:  dropLastDigit(472)
  Output: 47
  Input:  sumOfDigits(472)
  Output: 13
  Input:  sumOfDigits(0)
  Output: 0
  ```

- **Explanation:** The last digit of 472 is 2, leaving 47; then 7, leaving 4; then 4, leaving 0, where the loop stops. The digits 2, 7 and 4 add up to 13. For `0` there are no digits, so the sum is 0.
- **Hints:**
  - **Hint 1:** What does `472 % 10` give? What does `472 / 10` give, and how do you drop the `.2`?
  - **Hint 2:** In `sumOfDigits`, keep a `remaining` number and a `total`. Repeat while `remaining` is above 0.
  - **Hint 3:** Each round: add `lastDigitOf(remaining)` to `total`, then set `remaining` to `dropLastDigit(remaining)`.
- **Starter code:**

  ```js
  function lastDigitOf(number) {
    // TODO: return the last digit of the number
  }

  function dropLastDigit(number) {
    // TODO: return the number with its last digit removed
  }

  function sumOfDigits(number) {
    // TODO: add up the digits using lastDigitOf and dropLastDigit in a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Least Common Multiple from GCD

- **Difficulty:** Intermediate
- **Concepts:** reusing one function inside another, a loop that reassigns parameters
- **Problem description:** The **greatest common divisor** (GCD) of two numbers is the biggest number that divides both with no remainder. The **least common multiple** (LCM) is the smallest positive number that both divide into, and `LCM = first / GCD * second`. Write `greatestCommonDivisor` with Euclid's method (repeatedly replace `(first, second)` by `(second, first % second)` until `second` is 0; the answer is then `first`), and `leastCommonMultiple`, which calls it. Parameters are copies, so you may reassign them.
- **Input:** `first` and `second`, whole numbers `>= 1`.
- **Output:** the GCD, or the LCM, as a whole number.
- **Constraints:** `1 <= first, second <= 1000`.
- **Example:**

  ```text
  Input:  greatestCommonDivisor(12, 18)
  Output: 6
  Input:  leastCommonMultiple(4, 6)
  Output: 12
  Input:  leastCommonMultiple(5, 7)
  Output: 35
  ```

- **Explanation:** 6 is the largest number that divides both 12 and 18. For 4 and 6 the GCD is 2, so the LCM is `4 / 2 * 6`, which is 12. For 5 and 7 the GCD is 1, so the LCM is `5 * 7`.
- **Hints:**
  - **Hint 1:** Do the pair `(12, 18)` by hand: `12 % 18` is 12, so it becomes `(18, 12)`. Keep going until the second number is 0.
  - **Hint 2:** Use a `while` loop that runs while `second` is not 0, with the remainder in a temporary `const`.
  - **Hint 3:** Inside the loop: `const rest = first % second; first = second; second = rest;`. For the LCM, divide before multiplying: `first / gcd * second`.
- **Starter code:**

  ```js
  function greatestCommonDivisor(first, second) {
    // TODO: Euclid's method: replace (first, second) by (second, first % second) until second is 0
  }

  function leastCommonMultiple(first, second) {
    // TODO: use greatestCommonDivisor: return first / gcd * second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Call It Once

- **Difficulty:** Intermediate
- **Concepts:** counting how often a function runs, storing a result instead of calling twice
- **Problem description:** The starter's `slowSquareOf` prints `working...` each time it runs, standing in for a costly calculation. Fill in `squareSummary` so that it returns `<n> squared is <square> and twice that is <double>`, calling `slowSquareOf` **exactly once** per call. Calling a function twice with the same argument repeats the work for nothing: keep the answer in a `const` box and use the box twice. Count the `working...` lines when you run it.
- **Input:** `number`, a whole number.
- **Output:** the summary text. Exactly one `working...` line is printed by each call.
- **Constraints:** do not change `slowSquareOf`; `squareSummary` must call it only once.
- **Example:**

  ```text
  Input:  squareSummary(5)
  Output: 5 squared is 25 and twice that is 50
  Printed: working...      (one line only)
  Input:  squareSummary(0)
  Output: 0 squared is 0 and twice that is 0
  ```

- **Explanation:** The text needs the square in two places. A careless version calls `slowSquareOf(number)` twice and prints twice. `const square = slowSquareOf(number);` does the work once and reads the box twice.
- **Hints:**
  - **Hint 1:** Where in the text is the square needed? How many times?
  - **Hint 2:** A call evaluates to a value, so you can keep that value in a box.
  - **Hint 3:** `const square = slowSquareOf(number);` then build the text from `number`, `square` and `square * 2`.
- **Starter code:**

  ```js
  function slowSquareOf(number) {
    console.log('working...');
    return number * number;
  }

  function squareSummary(number) {
    // TODO: call slowSquareOf only once, keep the answer in a box, and use it twice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Fix the Early Return in a Loop

- **Difficulty:** Intermediate
- **Concepts:** where `return true` and `return false` belong in a loop
- **Problem description:** `hasOnlyOddDigits` should answer `true` only when **every** digit of a positive whole number is odd. The starter walks through the digits from the right but returns `true` at the first odd digit, so `123` wrongly gives `true`. Fix it. One even digit proves the answer is `false`, so that case may return at once; only after checking **all** the digits can you say `true`.
- **Input:** `number`, a whole number `>= 1`.
- **Output:** `true` if every digit is odd, otherwise `false`.
- **Constraints:** `1 <= number <= 1000000000`.
- **Example:**

  ```text
  Input:  hasOnlyOddDigits(135)
  Output: true
  Input:  hasOnlyOddDigits(123)
  Output: false
  Input:  hasOnlyOddDigits(4)
  Output: false
  ```

- **Explanation:** In `135` every digit is odd. In `123` the 3 is odd but the 2 is even, so the answer is `false`. The buggy version stopped at the 3.
- **Hints:**
  - **Hint 1:** Which single finding settles the answer for certain, and which finding only says "so far so good"?
  - **Hint 2:** The early `return` should be triggered by the finding that settles it. The other answer waits until the loop is done.
  - **Hint 3:** Return `false` when a digit is even, and put `return true;` after the loop.
- **Starter code:**

  ```js
  function hasOnlyOddDigits(number) {
    // TODO: this returns the wrong answer for 123; fix where the returns happen
    let remaining = number;
    while (remaining > 0) {
      const digit = remaining % 10;
      if (digit % 2 === 1) {
        return true;
      }
      remaining = Math.floor(remaining / 10);
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Pack Two Results in One String

- **Difficulty:** Intermediate
- **Concepts:** a function returns only one value, combining two facts into text
- **Problem description:** A function hands back only **one** value, but long division produces two facts: the quotient (how many times the divisor fits) and the remainder. Fill in `divideWithRemainder` so that it returns both in one text of the form `3 remainder 2`. Use `Math.floor(dividend / divisor)` for the quotient and `%` for the remainder.
- **Input:** `dividend`, a whole number `>= 0`; `divisor`, a whole number `>= 1`.
- **Output:** the string `<quotient> remainder <remainder>`.
- **Constraints:** `0 <= dividend <= 1000000` and `1 <= divisor <= 1000`.
- **Example:**

  ```text
  Input:  divideWithRemainder(11, 3)
  Output: 3 remainder 2
  Input:  divideWithRemainder(12, 4)
  Output: 3 remainder 0
  Input:  divideWithRemainder(2, 5)
  Output: 0 remainder 2
  ```

- **Explanation:** 3 fits into 11 three times (`3 * 3 = 9`) with 2 left over. 4 fits into 12 exactly three times, leaving nothing. 5 does not fit into 2, so the quotient is 0 and the remainder is 2.
- **Hints:**
  - **Hint 1:** What are the two facts you need? Can one function return two values?
  - **Hint 2:** Work out each fact into its own `const` box, then join them with the word `remainder`.
  - **Hint 3:** `const quotient = Math.floor(dividend / divisor);` and `const remainder = dividend % divisor;`, then return a template literal that uses both.
- **Starter code:**

  ```js
  function divideWithRemainder(dividend, divisor) {
    // TODO: return the quotient and the remainder together in one text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Format a Duration

- **Difficulty:** Intermediate
- **Concepts:** a formatting helper used several times, splitting a number into parts
- **Problem description:** A video player shows a length as `HH:MM:SS`, each part at least two digits (`01:02:05`). Write `padTwoDigits`, which turns a whole number into text of at least two characters by adding a leading `0` when needed (`padStart` is the right string method), and `formatDuration`, which splits a number of seconds into hours, minutes and seconds and calls `padTwoDigits` three times.
- **Input:** `number`, a whole number `>= 0`; `totalSeconds`, a whole number of seconds.
- **Output:** the padded text, and the `HH:MM:SS` text.
- **Constraints:** `0 <= totalSeconds <= 359999`, so hours never exceed 99.
- **Example:**

  ```text
  Input:  padTwoDigits(5)
  Output: 05
  Input:  formatDuration(3725)
  Output: 01:02:05
  Input:  formatDuration(59)
  Output: 00:00:59
  Input:  formatDuration(0)
  Output: 00:00:00
  ```

- **Explanation:** 3725 seconds is 1 hour (3600) with 125 seconds left; 125 seconds is 2 minutes (120) with 5 seconds left. Padded, that is `01:02:05`.
- **Hints:**
  - **Hint 1:** Hours are whole hours in the total; minutes and seconds are what is left after removing the larger units.
  - **Hint 2:** Hours: `Math.floor(totalSeconds / 3600)`. Minutes: the seconds left after hours, divided by 60 and rounded down. Seconds: `totalSeconds % 60`.
  - **Hint 3:** `String(number).padStart(2, '0')` pads a number to two characters. Call your helper once for each of the three parts and join with colons.
- **Starter code:**

  ```js
  function padTwoDigits(number) {
    // TODO: return the number as text, padded with a leading 0 to two characters
  }

  function formatDuration(totalSeconds) {
    // TODO: split into hours, minutes, seconds and return HH:MM:SS using padTwoDigits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Skip the Middle Default

- **Difficulty:** Intermediate
- **Concepts:** passing `undefined` on purpose to keep a default in the middle
- **Problem description:** A trip uses fuel at 10 kilometres per litre unless told otherwise, and fuel costs 2 per litre unless told otherwise. Fill in `tripCost` with two default parameters. Then fill in `cheapTripCost`: a trip at the **normal** fuel use but a price of **1**. Arguments go by position, so to supply the third and keep the default second, pass `undefined` in the middle.
- **Input:** `tripCost(distanceKm, kmPerLiter, pricePerLiter)`: a number, then two numbers that may be left out. `cheapTripCost(distanceKm)`: a number.
- **Output:** `tripCost` returns `distanceKm / kmPerLiter * pricePerLiter`. `cheapTripCost` returns the same trip at price 1.
- **Constraints:** `1 <= kmPerLiter`; use whole numbers. `cheapTripCost` must call `tripCost`.
- **Example:**

  ```text
  Input:  tripCost(100)
  Output: 20
  Input:  tripCost(100, undefined, 3)
  Output: 30
  Input:  cheapTripCost(100)
  Output: 10
  ```

- **Explanation:** `tripCost(100)` uses both defaults: `100 / 10 * 2`. In `tripCost(100, undefined, 3)` the `undefined` counts as missing, so `kmPerLiter` is 10: `100 / 10 * 3`. `cheapTripCost(100)` is the same trip at price 1.
- **Hints:**
  - **Hint 1:** You cannot leave a gap between commas, because arguments are matched by position. What can hold the middle place?
  - **Hint 2:** Which values trigger a default? `undefined` is one of them.
  - **Hint 3:** In `cheapTripCost`, return `tripCost(distanceKm, undefined, 1)`.
- **Starter code:**

  ```js
  function tripCost(distanceKm, kmPerLiter, pricePerLiter) {
    // TODO: default kmPerLiter to 10 and pricePerLiter to 2 in the header, then return the cost
  }

  function cheapTripCost(distanceKm) {
    // TODO: call tripCost with the default fuel use but a price of 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Guard Against Division by Zero

- **Difficulty:** Intermediate
- **Concepts:** a guard clause that returns a safe value, edge cases of division
- **Problem description:** `percentOfTotal` reports what percentage one number is of another (25 out of 200 is 12.5 percent). Dividing by zero does not stop JavaScript: `3 / 0` quietly gives `Infinity` and `0 / 0` gives `NaN`, which would spread through a program as nonsense. When `total` is `0`, return `0` instead, using a guard clause at the top.
- **Input:** `part` and `total`, numbers `>= 0`.
- **Output:** `part / total * 100`, or `0` when `total` is `0`.
- **Constraints:** use only values for which the result is exact (such as halves and quarters).
- **Example:**

  ```text
  Input:  percentOfTotal(25, 200)
  Output: 12.5
  Input:  percentOfTotal(50, 50)
  Output: 100
  Input:  percentOfTotal(3, 0)
  Output: 0
  Input:  percentOfTotal(0, 0)
  Output: 0
  ```

- **Explanation:** For `(25, 200)` the fraction is 0.125, and times 100 is 12.5. For a total of 0 the guard returns 0 before any division happens.
- **Hints:**
  - **Hint 1:** Which input value makes the division unsafe?
  - **Hint 2:** Check for it first and return the safe answer straight away.
  - **Hint 3:** `if (total === 0) { return 0; }` as the first statement, then `return part / total * 100;`.
- **Starter code:**

  ```js
  function percentOfTotal(part, total) {
    // TODO: return 0 when total is 0, otherwise the part as a percentage of the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Remove the Copy-Paste

- **Difficulty:** Intermediate
- **Concepts:** extracting repeated logic into one helper, calling it three times
- **Problem description:** A report card turns three scores into letter grades. The first draft repeated the same `if / else if / else` chain three times. Write `gradeFor`, which turns one score into `'A'` (90 or more), `'B'` (80 or more), `'C'` (70 or more) or `'F'`, and `reportSummary`, which calls it once per subject to return text such as `Math: B, Science: A, Art: C`. The grading rule should exist in one place.
- **Input:** `gradeFor(score)` takes one number. `reportSummary(mathScore, scienceScore, artScore)` takes three.
- **Output:** `gradeFor` returns a one-letter string. `reportSummary` returns `Math: <letter>, Science: <letter>, Art: <letter>`.
- **Constraints:** every score is a whole number from 0 to 100.
- **Example:**

  ```text
  Input:  gradeFor(90)
  Output: A
  Input:  reportSummary(85, 92, 70)
  Output: Math: B, Science: A, Art: C
  Input:  reportSummary(50, 100, 79)
  Output: Math: F, Science: A, Art: C
  ```

- **Explanation:** 85 is at least 80 but below 90, so `B`. 92 is an `A`. 70 is exactly the lowest score for a `C`. In the second report, 50 is below every limit: `F`.
- **Hints:**
  - **Hint 1:** Write the one-score rule first and test it with 90, 89, 80, 79, 70 and 69.
  - **Hint 2:** Check the highest limit first and use early `return` statements.
  - **Hint 3:** `reportSummary` returns a template literal with three `gradeFor(...)` calls inside the holes.
- **Starter code:**

  ```js
  function gradeFor(score) {
    // TODO: return 'A', 'B', 'C' or 'F' for one score
  }

  function reportSummary(mathScore, scienceScore, artScore) {
    // TODO: use gradeFor three times to build "Math: ?, Science: ?, Art: ?"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Loop or Formula

- **Difficulty:** Intermediate
- **Concepts:** two versions of the same function, a checker that compares them, loop versus formula
- **Problem description:** The sum `1 + 2 + ... + n` can be found two ways. `sumByLoop` adds one number at a time. `sumByFormula` uses `n * (n + 1) / 2`: pairing the first number with the last (`1 + n`), the second with the second-to-last, and so on gives about `n / 2` pairs that each add up to `n + 1`. Write both, and `sumsAgreeUpTo(limit)`, which returns `true` when they agree for **every** `n` from 0 to `limit`.
- **Input:** `n`, a whole number `>= 0`; `limit`, a whole number `>= 0`.
- **Output:** the sum as a number, or a boolean for `sumsAgreeUpTo`.
- **Constraints:** `0 <= n <= 1000` and `0 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  sumByLoop(5)
  Output: 15
  Input:  sumByFormula(5)
  Output: 15
  Input:  sumsAgreeUpTo(50)
  Output: true
  ```

- **Explanation:** For 5 the loop adds 1, 2, 3, 4 and 5; the formula gives `5 * 6 / 2`, also 15. A checker trying every `n` from 0 to 50 finds no disagreement, so it returns `true`.
- **Hints:**
  - **Hint 1:** Write each version on its own and test it with a few small values by hand.
  - **Hint 2:** For the checker, loop over every `n` from 0 to `limit` and compare the two calls with `!==`.
  - **Hint 3:** Return `false` inside the loop the moment a pair disagrees, and `true` after the loop.
- **Starter code:**

  ```js
  function sumByLoop(n) {
    // TODO: add 1 + 2 + ... + n with a loop
  }

  function sumByFormula(n) {
    // TODO: return n * (n + 1) / 2
  }

  function sumsAgreeUpTo(limit) {
    // TODO: return true when both versions agree for every n from 0 to limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Count the Primes

- **Difficulty:** Medium
- **Concepts:** a yes/no helper called inside another function's loop, early return from a divisor search
- **Problem description:** A **prime** is a whole number greater than 1 whose only divisors are 1 and itself. Write `isPrimeNumber`, and `countPrimesUpTo`, which counts the primes from 2 up to a limit by asking `isPrimeNumber` about each candidate. To test a number, try divisors from 2 while `divisor * divisor <= number` (divisors come in pairs, so any divisor has a partner that small), and return `false` as soon as one divides evenly.
- **Input:** `number` and `limit`, whole numbers `>= 0`.
- **Output:** `isPrimeNumber` returns a boolean. `countPrimesUpTo` returns how many primes are `<= limit`.
- **Constraints:** `0 <= number <= 1000000` and `0 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  isPrimeNumber(7)
  Output: true
  Input:  isPrimeNumber(9)
  Output: false
  Input:  isPrimeNumber(1)
  Output: false
  Input:  countPrimesUpTo(10)
  Output: 4
  ```

- **Explanation:** 9 is divisible by 3, so it is not prime. 1 is not prime by definition. Between 2 and 10 the primes are 2, 3, 5 and 7: four of them.
- **Hints:**
  - **Hint 1:** Handle the numbers below 2 first. Which answer do they all share?
  - **Hint 2:** Inside `isPrimeNumber`, loop over divisors; a remainder of 0 settles the answer at once.
  - **Hint 3:** `return false;` inside the loop, `return true;` after it. In `countPrimesUpTo`, loop over candidates from 2 to `limit` and count the true answers.
- **Starter code:**

  ```js
  function isPrimeNumber(number) {
    // TODO: return true when number is prime, otherwise false
  }

  function countPrimesUpTo(limit) {
    // TODO: count the primes from 2 to limit using isPrimeNumber
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Collatz Steps

- **Difficulty:** Medium
- **Concepts:** a one-step helper driven by a loop, counting steps
- **Problem description:** The Collatz process repeats one rule on a positive whole number: if it is even, halve it; if odd, triple it and add 1. It is believed (not proven) that every start reaches 1. Write `nextCollatzNumber`, which applies the rule once, and `collatzStepCount`, which counts how many times the rule must be applied to reach 1, using `nextCollatzNumber`.
- **Input:** `number` and `start`, whole numbers `>= 1`.
- **Output:** `nextCollatzNumber` returns the next number. `collatzStepCount` returns the number of steps (0 when `start` is already 1).
- **Constraints:** `1 <= start <= 10000`; every such start reaches 1 in well under 300 steps.
- **Example:**

  ```text
  Input:  nextCollatzNumber(6)
  Output: 3
  Input:  nextCollatzNumber(7)
  Output: 22
  Input:  collatzStepCount(6)
  Output: 8
  Input:  collatzStepCount(1)
  Output: 0
  ```

- **Explanation:** 6 is even, so the next is 3. 7 is odd, so the next is `7 * 3 + 1`, which is 22. From 6 the numbers run 6, 3, 10, 5, 16, 8, 4, 2, 1: 8 steps.
- **Hints:**
  - **Hint 1:** Solve the single-step rule first and test it on its own.
  - **Hint 2:** For the count, keep the current number and a step counter. Repeat while the current number is not 1.
  - **Hint 3:** Each round: `current = nextCollatzNumber(current);` and add 1 to `steps`. Return `steps` after the loop.
- **Starter code:**

  ```js
  function nextCollatzNumber(number) {
    // TODO: return number / 2 when number is even, otherwise number * 3 + 1
  }

  function collatzStepCount(start) {
    // TODO: count the steps from start down to 1 using nextCollatzNumber
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Reverse the Digits

- **Difficulty:** Medium
- **Concepts:** building a number digit by digit, one function feeding another
- **Problem description:** A **palindrome number** reads the same forwards and backwards, such as 121 or 4004. Write `reverseDigits`, which returns the number with its digits reversed, and `isPalindromeNumber`, which uses it. To reverse, repeatedly take the last digit of the original and attach it to the **end** of the new number (multiply what you have by 10, then add the digit). Trailing zeros vanish: `reverseDigits(1200)` is `21`.
- **Input:** `number`, a whole number `>= 0`.
- **Output:** `reverseDigits` returns a number. `isPalindromeNumber` returns a boolean.
- **Constraints:** `0 <= number <= 1000000000`. Do not turn the number into text.
- **Example:**

  ```text
  Input:  reverseDigits(472)
  Output: 274
  Input:  reverseDigits(1200)
  Output: 21
  Input:  isPalindromeNumber(121)
  Output: true
  Input:  isPalindromeNumber(10)
  Output: false
  ```

- **Explanation:** For 472 the digits come off as 2, 7, 4, building 2, then 27, then 274. For 10 the reverse is 1, which differs from 10, so it is not a palindrome. Zero is its own reverse.
- **Hints:**
  - **Hint 1:** Peel digits from the right of the original and build the answer from the left.
  - **Hint 2:** Each round: new answer = old answer times 10, plus the last digit; then drop that digit from the original.
  - **Hint 3:** `reversed = reversed * 10 + remaining % 10;` then `remaining = Math.floor(remaining / 10);`. For the palindrome test, compare the number with its reverse.
- **Starter code:**

  ```js
  function reverseDigits(number) {
    // TODO: return the digits of number in reverse order, as a number
  }

  function isPalindromeNumber(number) {
    // TODO: return true when number equals its own reverse, using reverseDigits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Fewest Coins

- **Difficulty:** Medium
- **Concepts:** greedy choice split into helpers, integer division and remainder
- **Problem description:** A cashier owes `cents` cents of change, with coins worth 25, 10, 5 and 1. Taking as many of the biggest coin as fit, then the next, and so on (a **greedy** strategy) uses the fewest coins. Write helpers `coinsOfValue(amount, coinValue)` (whole coins that fit) and `amountLeftAfter(amount, coinValue)` (what remains), and `fewestCoins`, which applies them for 25, 10 and 5 and counts leftover cents as pennies.
- **Input:** `amount` and `cents`, whole numbers `>= 0`; `coinValue`, a whole number `>= 1`.
- **Output:** `fewestCoins` returns the number of coins as a whole number.
- **Constraints:** `0 <= cents <= 10000`. Use the coin values 25, 10, 5 and 1 only.
- **Example:**

  ```text
  Input:  fewestCoins(41)
  Output: 4
  Input:  fewestCoins(99)
  Output: 9
  Input:  fewestCoins(30)
  Output: 2
  Input:  fewestCoins(0)
  Output: 0
  ```

- **Explanation:** 41 is 25 + 10 + 5 + 1: 4 coins. 99 is three quarters (75), two dimes (20) and four pennies (4): 9 coins. 30 is a quarter and a nickel.
- **Hints:**
  - **Hint 1:** How many 25s fit into 41? What is left afterwards?
  - **Hint 2:** `Math.floor(amount / coinValue)` counts whole coins and `amount % coinValue` is what remains.
  - **Hint 3:** In `fewestCoins`, keep a `remaining` amount and a `coins` count; after the 25, 10 and 5 steps, whatever remains is the number of pennies.
- **Starter code:**

  ```js
  function coinsOfValue(amount, coinValue) {
    // TODO: return how many whole coins of coinValue fit into amount
  }

  function amountLeftAfter(amount, coinValue) {
    // TODO: return what remains of amount after taking those coins
  }

  function fewestCoins(cents) {
    // TODO: take 25s, then 10s, then 5s using the helpers; leftovers are 1-cent coins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Day of the Year

- **Difficulty:** Medium
- **Concepts:** a lookup helper called inside a loop, `switch` in a function
- **Problem description:** March 15 is the 74th day of a normal year. Write `daysInMonth`, which returns the length of a month in a **non-leap** year (February 28; April, June, September and November 30; the others 31), and `dayOfYear`, which adds the lengths of all earlier months to the day of the month. Ignore leap years.
- **Input:** `month`, a whole number from 1 to 12; `day`, a valid day of that month.
- **Output:** `daysInMonth` returns the month's length. `dayOfYear` returns a number from 1 to 365.
- **Constraints:** the date is always valid for a non-leap year.
- **Example:**

  ```text
  Input:  daysInMonth(2)
  Output: 28
  Input:  dayOfYear(1, 1)
  Output: 1
  Input:  dayOfYear(3, 15)
  Output: 74
  Input:  dayOfYear(12, 31)
  Output: 365
  ```

- **Explanation:** Before March there are two full months: 31 and 28 days, which is 59. Adding the 15 days of March gives 74. December 31 is the last day, number 365.
- **Hints:**
  - **Hint 1:** Which months need special treatment, and what is the "everything else" answer?
  - **Hint 2:** A `switch` with several `case` lines in a row (sharing one `return`) fits the 30-day months. Use `default` for the rest.
  - **Hint 3:** In `dayOfYear`, loop `earlierMonth` from 1 to `month - 1`, adding `daysInMonth(earlierMonth)` to a total, and add `day` at the end.
- **Starter code:**

  ```js
  function daysInMonth(month) {
    // TODO: return the number of days in the month (non-leap year)
  }

  function dayOfYear(month, day) {
    // TODO: add the lengths of the earlier months to the day, using daysInMonth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Pick a Function by Name

- **Difficulty:** Medium
- **Concepts:** a function is a value, storing functions in a `let` box, calling through the box
- **Problem description:** A function's name written **without** parentheses is a value: the function itself. You can keep it in a variable and call it through the variable. The starter has three finished functions. Fill in `applyStep` so that `'double'` picks `doubleValue`, `'triple'` picks `tripleValue`, and any other name picks `keepAsIs`. Store the choice in a `let` box named `chosenStep`, and only afterwards call `chosenStep(number)` **once**.
- **Input:** `stepName`, a string; `number`, a number.
- **Output:** the chosen function's result for `number`.
- **Constraints:** do not call `doubleValue`, `tripleValue` or `keepAsIs` directly inside `applyStep`; the only call is through `chosenStep`.
- **Example:**

  ```text
  Input:  applyStep('double', 5)
  Output: 10
  Input:  applyStep('triple', 5)
  Output: 15
  Input:  applyStep('shrink', 5)
  Output: 5
  ```

- **Explanation:** For `'triple'` the box ends up holding `tripleValue`, and `chosenStep(5)` runs it. For `'shrink'` the box keeps its starting value, `keepAsIs`, which returns the number unchanged.
- **Hints:**
  - **Hint 1:** What would the box `chosenStep` hold if no name matched? Start with that.
  - **Hint 2:** Assign a function by writing its name with no parentheses, for example `chosenStep = doubleValue;`.
  - **Hint 3:** `let chosenStep = keepAsIs;`, then an `if` / `else if` chain that reassigns it, then `return chosenStep(number);`.
- **Starter code:**

  ```js
  function keepAsIs(number) {
    return number;
  }

  function doubleValue(number) {
    return number * 2;
  }

  function tripleValue(number) {
    return number * 3;
  }

  function applyStep(stepName, number) {
    // TODO: choose keepAsIs, doubleValue or tripleValue by name, then call the chosen one once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Happy Numbers

- **Difficulty:** Medium
- **Concepts:** iterating a helper until a stopping value, a loop that must always end
- **Problem description:** Replace a positive whole number by the **sum of the squares of its digits**, and repeat. For 19: `1 + 81 = 82`, then `64 + 4 = 68`, then `36 + 64 = 100`, then `1`. A number that reaches 1 is **happy**. Every other number falls into a cycle that always contains 4 (4, 16, 37, 58, 89, 145, 42, 20, back to 4), so the loop can stop at **1 or 4**. Write `sumOfSquaredDigits` (one step) and `isHappyNumber` (the repeating part).
- **Input:** `number` and `start`, whole numbers `>= 1`.
- **Output:** `sumOfSquaredDigits` returns a number. `isHappyNumber` returns a boolean.
- **Constraints:** `1 <= start <= 100000`. Use the fact above to guarantee that the loop ends.
- **Example:**

  ```text
  Input:  sumOfSquaredDigits(19)
  Output: 82
  Input:  isHappyNumber(19)
  Output: true
  Input:  isHappyNumber(2)
  Output: false
  Input:  isHappyNumber(1)
  Output: true
  ```

- **Explanation:** 19 goes 19, 82, 68, 100, 1, so it is happy. 2 goes 2, 4, the marker for the unhappy cycle, so it is not. 1 is happy before any step.
- **Hints:**
  - **Hint 1:** First write the single step and test it on 19 and on 100.
  - **Hint 2:** Repeat the step while the current number is neither 1 nor 4.
  - **Hint 3:** `while (current !== 1 && current !== 4) { current = sumOfSquaredDigits(current); }` then `return current === 1;`.
- **Starter code:**

  ```js
  function sumOfSquaredDigits(number) {
    // TODO: return the sum of the squares of the digits of number
  }

  function isHappyNumber(start) {
    // TODO: repeat sumOfSquaredDigits until the number is 1 or 4; happy means it reached 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Mini Calculator

- **Difficulty:** Medium
- **Concepts:** several small functions routed by a string, `switch` inside a function, guard cases
- **Problem description:** A mini calculator receives an operator symbol and two numbers and returns the whole calculation as text, such as `12 + 5 = 17`. The starter has four finished helpers, one per operation. Fill in `calculate` so that it chooses the helper by operator (`'+'`, `'-'`, `'*'`, `'/'`) and builds the text. Dividing by zero returns `cannot divide by zero`, and any other operator returns `unknown operator`.
- **Input:** `operator`, a string; `first` and `second`, numbers.
- **Output:** the string `<first> <operator> <second> = <result>`, or one of the two messages.
- **Constraints:** use the helpers; use halves and quarters only so results are exact.
- **Example:**

  ```text
  Input:  calculate('+', 12, 5)
  Output: 12 + 5 = 17
  Input:  calculate('/', 9, 2)
  Output: 9 / 2 = 4.5
  Input:  calculate('/', 9, 0)
  Output: cannot divide by zero
  Input:  calculate('%', 9, 2)
  Output: unknown operator
  ```

- **Explanation:** For `'+'`, `addNumbers` gives 17, and the text puts the operator between the numbers. For division by 0 the function must stop before calling the divide helper. `'%'` matches no operator.
- **Hints:**
  - **Hint 1:** A `switch` on `operator` has one `case` per symbol and a `default` for the rest.
  - **Hint 2:** Store the chosen helper's result in a `let` box and build the text once after the `switch`.
  - **Hint 3:** In `case '/'`, return the message when `second === 0`; in `default`, return `'unknown operator'`. End the other cases with `break`.
- **Starter code:**

  ```js
  function addNumbers(first, second) {
    return first + second;
  }

  function subtractNumbers(first, second) {
    return first - second;
  }

  function multiplyNumbers(first, second) {
    return first * second;
  }

  function divideNumbers(first, second) {
    return first / second;
  }

  function calculate(operator, first, second) {
    // TODO: choose a helper by operator and return "<first> <operator> <second> = <result>"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Minutes Until the Alarm

- **Difficulty:** Medium
- **Concepts:** wrap-around arithmetic with `%`, converting a clock time to one number
- **Problem description:** A 24-hour clock shows hours (0 to 23) and minutes (0 to 59). Write `minutesSinceMidnight`, which turns a clock time into one number, and `minutesUntilAlarm`, which uses it twice to find how many minutes from now the alarm rings, **even if that means passing midnight**. An alarm earlier in the day than now rings tomorrow; equal times mean `0`.
- **Input:** `nowHour`, `nowMinute`, `alarmHour`, `alarmMinute`, whole numbers on a 24-hour clock.
- **Output:** the number of minutes from `now` until the next ring, from 0 to 1439.
- **Constraints:** hours are 0 to 23 and minutes are 0 to 59. There are 1440 minutes in a day.
- **Example:**

  ```text
  Input:  minutesUntilAlarm(7, 0, 7, 30)
  Output: 30
  Input:  minutesUntilAlarm(22, 30, 6, 15)
  Output: 465
  Input:  minutesUntilAlarm(23, 59, 0, 0)
  Output: 1
  Input:  minutesUntilAlarm(7, 0, 7, 0)
  Output: 0
  ```

- **Explanation:** 22:30 is minute 1350 and 6:15 is minute 375. The plain difference `375 - 1350` is -975, meaning "yesterday". Adding a day of 1440 minutes gives 465: 7 hours 45 minutes.
- **Hints:**
  - **Hint 1:** Turn both clock times into "minutes since midnight" so that you can subtract them.
  - **Hint 2:** A negative difference means the alarm is on the next day, so add 1440.
  - **Hint 3:** `(alarm - now + 1440) % 1440` handles both cases: a positive difference loses the extra day to the `%`.
- **Starter code:**

  ```js
  function minutesSinceMidnight(hour, minute) {
    // TODO: return the number of minutes from midnight to the given clock time
  }

  function minutesUntilAlarm(nowHour, nowMinute, alarmHour, alarmMinute) {
    // TODO: use minutesSinceMidnight twice and handle the wrap past midnight
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Card Number Check

- **Difficulty:** Medium
- **Concepts:** a checksum built from small functions, a toggle that flips each round
- **Problem description:** Card numbers carry a built-in error check, the **Luhn check**. Starting from the **second digit from the right** and moving left, double every other digit, subtracting 9 if the double exceeds 9. Add all the digits (doubled and untouched). The number is valid when the total ends in 0. Write `doubledDigitValue` (double one digit, subtract 9 when above 9) and `isValidCardNumber`, which walks the digits from the right and uses the helper for every second one.
- **Input:** `digit`, 0 to 9; `cardNumber`, a whole number with no leading zeros.
- **Output:** `doubledDigitValue` returns a number from 0 to 9. `isValidCardNumber` returns a boolean.
- **Constraints:** `1 <= cardNumber <= 999999999999999`. Do not turn the number into text.
- **Example:**

  ```text
  Input:  doubledDigitValue(7)
  Output: 5
  Input:  isValidCardNumber(79927398713)
  Output: true
  Input:  isValidCardNumber(79927398710)
  Output: false
  Input:  isValidCardNumber(378282246310005)
  Output: true
  ```

- **Explanation:** Doubling 7 gives 14, above 9, so subtract 9 to get 5. For `79927398713` the digits, with every second one doubled, add up to 70, which ends in 0. Changing the last digit to 0 gives 67, so the check fails.
- **Hints:**
  - **Hint 1:** Peel digits from the right with `% 10` and `Math.floor(... / 10)`, as in Problem 31.
  - **Hint 2:** Keep a boolean that says whether the **current** digit is doubled. It starts `false` (the last digit is not doubled) and flips every round.
  - **Hint 3:** Each round, add the digit or `doubledDigitValue(digit)` to the total, flip the boolean with `!`, and drop the digit. Return `total % 10 === 0`.
- **Starter code:**

  ```js
  function doubledDigitValue(digit) {
    // TODO: return the digit doubled, minus 9 if the double is above 9
  }

  function isValidCardNumber(cardNumber) {
    // TODO: run the Luhn check from the right, using doubledDigitValue for every second digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write a function declaration from a description and call it with the right arguments.
- [ ] I can point at the parameters and the arguments, and explain why order matters.
- [ ] I can say what a call evaluates to when the function has no `return`.
- [ ] I can explain the difference between `console.log` and `return`.
- [ ] I can explain why changing a parameter does not change the caller's variable.
- [ ] I can write default parameters and say exactly when they are used.
- [ ] I can split a task into small verb-named functions and trace the calls in a table.
- [ ] I can write a function expression and explain when it can be called.
- [ ] I can fix a missing `return`, a forgotten call, swapped arguments and an early `return` in a loop without help.

## Solutions and Explanations

### Solution 01: Write the Whole Declaration

```js
const assert = require('node:assert/strict');

function tripleIt(number) {
  return number * 3;
}

assert.equal(tripleIt(4), 12);
assert.equal(tripleIt(0), 0); // edge case: zero tripled is zero
assert.equal(tripleIt(-2), -6); // additional test: negatives keep their sign
assert.equal(tripleIt(1.5), 4.5);
console.log('Solution 01: all tests passed');
```

**Approach:** The keyword `function` starts the declaration, `tripleIt` is the name, `(number)` is the parameter list, and the body sits between the curly braces. The body is one statement: `return number * 3;` works out the expression and hands the result back. There is no semicolon after the closing brace.

**Dry run:**

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The declaration is read. Nothing runs. | | |
| 2 | The call `tripleIt(4)` starts; `number` is filled with a copy of 4. | 4 | |
| 3 | `return number * 3;` works out `4 * 3` and hands back 12. | 4 | 12 |

**Time complexity:** O(1). One multiplication, whatever the number.

**Space complexity:** O(1) auxiliary. Only the parameter box exists.

**Edge cases:** Zero gives 0, negatives stay negative, and decimals work because JavaScript numbers can hold them.

**Additional test:** `tripleIt(-2)` returns `-6` (also asserted in the code above).

### Solution 02: Mind the Order

```js
const assert = require('node:assert/strict');

function moneyLeft(budget, spent) {
  return budget - spent;
}

assert.equal(moneyLeft(100, 30), 70);
assert.equal(moneyLeft(30, 100), -70); // additional test: swapped arguments, different answer
assert.equal(moneyLeft(50, 50), 0); // edge case: spent exactly the budget
assert.equal(moneyLeft(0, 0), 0);
console.log('Solution 02: all tests passed');
```

**Approach:** The first argument always lands in the first parameter and the second in the second. Because the parameters are named `budget` and `spent`, the body reads like the sentence "budget minus spent". The function cannot know the caller meant something else, so putting the arguments in the right order is the caller's job.

**Dry run:** the call `moneyLeft(30, 100)`.

| Step | What happens | `budget` | `spent` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. The first argument fills `budget`, the second fills `spent`. | 30 | 100 | |
| 2 | `return budget - spent;` works out `30 - 100`. | 30 | 100 | -70 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary. Two parameter boxes.

**Edge cases:** Spending exactly the budget gives 0, and overspending gives a negative number, which is the honest answer for this problem.

**Additional test:** `moneyLeft(30, 100)` returns `-70` (also asserted in the code above).

### Solution 03: Call Inside an Expression

```js
const assert = require('node:assert/strict');

function squareOf(side) {
  return side * side;
}

function sumOfTwoSquares(first, second) {
  return squareOf(first) + squareOf(second);
}

assert.equal(sumOfTwoSquares(3, 4), 25);
assert.equal(sumOfTwoSquares(-2, 2), 8); // additional test: negatives square to positives
assert.equal(sumOfTwoSquares(0, 0), 0); // edge case
console.log('Solution 03: all tests passed');
```

**Approach:** Each call, such as `squareOf(first)`, evaluates to a number. A call in the middle of an expression is replaced by that number, so the whole line is a plain addition. The caller `sumOfTwoSquares` pauses at each call and resumes with the returned value.

**Dry run:** the call `sumOfTwoSquares(3, 4)`.

| Step | What happens | `first` | `second` | Running |
|---|---|---|---|---|
| 1 | The call starts; boxes filled with 3 and 4. | 3 | 4 | `sumOfTwoSquares` |
| 2 | `squareOf(first)` runs with a copy of 3 and returns 9. | 3 | 4 | `squareOf`, then back |
| 3 | `squareOf(second)` runs with a copy of 4 and returns 16. | 3 | 4 | `squareOf`, then back |
| 4 | `9 + 16` is worked out and returned. | 3 | 4 | hands back 25 |

**Time complexity:** O(1). Two multiplications and one addition.

**Space complexity:** O(1) auxiliary. Each helper call uses one short-lived box.

**Edge cases:** Squares are never negative, so a negative input behaves like its positive twin. Zero squares to zero.

**Additional test:** `sumOfTwoSquares(-2, 2)` returns `8` (also asserted in the code above).

### Solution 04: Inside Out

```js
const assert = require('node:assert/strict');

function addOneTo(number) {
  return number + 1;
}

function doubleOf(number) {
  return number * 2;
}

function doubleThenAddOne(number) {
  return addOneTo(doubleOf(number));
}

function addOneThenDouble(number) {
  return doubleOf(addOneTo(number));
}

assert.equal(doubleThenAddOne(5), 11);
assert.equal(addOneThenDouble(5), 12);
assert.equal(addOneThenDouble(0), 2); // edge case: zero
assert.equal(doubleThenAddOne(0), 1);
assert.equal(doubleThenAddOne(-3), -5); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** In `addOneTo(doubleOf(number))` the computer must know the argument before it can start `addOneTo`, so it runs `doubleOf(number)` first. The returned value then fills the outer call's parameter. The step written innermost happens first, which is the reverse of the order you read the names left to right.

**Dry run:** the call `doubleThenAddOne(5)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with `number` holding 5. | `doubleThenAddOne` | |
| 2 | To call `addOneTo`, its argument `doubleOf(number)` must be worked out first. | `doubleOf` | 10 |
| 3 | `addOneTo` is called with a copy of 10. | `addOneTo` | 11 |
| 4 | 11 is handed back to the caller. | `doubleThenAddOne` | 11 |

**Time complexity:** O(1). Two small calls.

**Space complexity:** O(1) auxiliary. Each call's boxes vanish when it returns.

**Edge cases:** Zero gives 1 in one order and 2 in the other, which shows the order matters even for the simplest input.

**Additional test:** `doubleThenAddOne(-3)` returns `-5` (also asserted in the code above).

### Solution 05: Return Ends the Function

```js
const assert = require('node:assert/strict');

function signName(number) {
  if (number < 0) {
    return 'negative';
  }
  if (number === 0) {
    return 'zero';
  }
  return 'positive';
}

assert.equal(signName(-7), 'negative');
assert.equal(signName(0), 'zero'); // edge case: the boundary between the two sides
assert.equal(signName(3.5), 'positive');
assert.equal(signName(-0.5), 'negative'); // additional test: a negative decimal
console.log('Solution 05: all tests passed');
```

**Approach:** Each `if` handles one special case and returns inside its braces. When it returns, the function ends, so the later lines never see that input. A number that survives both `if` statements can only be positive, so the final line returns without any condition. No `else` is needed because the `return` already does the job of "otherwise skip the rest".

**Dry run:** the call `signName(0)`.

| Step | Line | `number` | Result |
|---|---|---|---|
| 1 | the call starts | 0 | |
| 2 | `if (number < 0)` | 0 | `0 < 0` is false, skip the block |
| 3 | `if (number === 0)` | 0 | true, enter the block |
| 4 | `return 'zero';` | 0 | hands back `'zero'`; the last line never runs |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Zero must be tested with `===`, not with `< 0` or `> 0`, or it would fall through to `'positive'`. `-0.5` is negative even though it is close to zero.

**Additional test:** `signName(-0.5)` returns `'negative'` (also asserted in the code above).

### Solution 06: Say It Out Loud

```js
const assert = require('node:assert/strict');

function printGreeting(name) {
  console.log('Hello, ' + name + '!');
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

assert.equal(captureLogs(function () { printGreeting('Maya'); }), 'Hello, Maya!\n');
assert.equal(captureLogs(function () { printGreeting(''); }), 'Hello, !\n'); // edge case: empty name
assert.equal(captureLogs(function () { printGreeting('Leo'); }), 'Hello, Leo!\n'); // additional test
const printed = captureLogs(function () {
  assert.equal(printGreeting('Maya'), undefined); // no return, so the call is undefined
});
assert.equal(printed, 'Hello, Maya!\n');
console.log('Solution 06: all tests passed');
```

**Approach:** The function builds one string from three pieces and gives it to `console.log`. There is no `return`, so the call evaluates to `undefined`, and the last two assertions prove it. The helper `captureLogs` temporarily replaces `console.log` so the test can read what was printed; each `function () { ... }` wrapper is a function that `captureLogs` runs for us. You do not need to understand the helper yet.

**Dry run:** the call `printGreeting('Maya')`.

| Step | What happens | `name` | Printed | Handed back |
|---|---|---|---|---|
| 1 | The call starts; `name` is filled with `'Maya'`. | `'Maya'` | | |
| 2 | `'Hello, ' + name + '!'` is worked out and `console.log` shows it. | `'Maya'` | `Hello, Maya!` | |
| 3 | The body ends with no `return`. | `'Maya'` | | `undefined` |

**Time complexity:** O(n), where n is the number of characters in the finished text, since building the string copies each character once (real engines may optimise this).

**Space complexity:** O(n) auxiliary for the temporary string.

**Edge cases:** An empty name prints `Hello, !`. The function never changes the input.

**Additional test:** `printGreeting('Leo')` prints `Hello, Leo!` (also asserted in the code above).

### Solution 07: Print and Return

```js
const assert = require('node:assert/strict');

function announceAndDouble(number) {
  console.log('Doubling ' + number);
  return number * 2;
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

const printed = captureLogs(function () {
  assert.equal(announceAndDouble(4), 8);
});
assert.equal(printed, 'Doubling 4\n');
const printedZero = captureLogs(function () {
  assert.equal(announceAndDouble(0), 0); // edge case
});
assert.equal(printedZero, 'Doubling 0\n');
const printedDecimal = captureLogs(function () {
  assert.equal(announceAndDouble(2.5) + 1, 6); // additional test: the result is usable in more code
});
assert.equal(printedDecimal, 'Doubling 2.5\n');
console.log('Solution 07: all tests passed');
```

**Approach:** Printing is a side effect and returning is the result, and the function does both, printing first. The `return` must be the last line because nothing after it would run. The `console.log` line joins fixed text with the number, so `'Doubling ' + 4` becomes `Doubling 4`.

**Dry run:** the call `announceAndDouble(4)`.

| Step | Line | `number` | Printed | Handed back |
|---|---|---|---|---|
| 1 | the call starts | 4 | | |
| 2 | `console.log('Doubling ' + number);` | 4 | `Doubling 4` | |
| 3 | `return number * 2;` works out `4 * 2` | 4 | | 8 |

**Time complexity:** O(1) for the arithmetic; building the printed text is proportional to its length.

**Space complexity:** O(1) auxiliary apart from the short temporary text.

**Edge cases:** Zero prints `Doubling 0` and returns `0`. A decimal prints as written: `Doubling 2.5`.

**Additional test:** `announceAndDouble(2.5) + 1` is `6` (also asserted in the code above).

### Solution 08: A Question-Shaped Function

```js
const assert = require('node:assert/strict');

function isEven(number) {
  return number % 2 === 0;
}

assert.equal(isEven(10), true);
assert.equal(isEven(7), false);
assert.equal(isEven(0), true); // edge case: zero is even
assert.equal(isEven(-4), true); // additional test: a negative even number
assert.equal(isEven(-3), false);
console.log('Solution 08: all tests passed');
```

**Approach:** The expression `number % 2 === 0` already evaluates to `true` or `false`, so returning it directly is enough. Wrapping it in `if (...) { return true; } return false;` would only repeat what the expression already says. The name starts with `is`, so a reader knows the result is a yes/no answer.

**Dry run:** the call `isEven(7)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. | 7 | |
| 2 | `number % 2` works out to 1. | 7 | |
| 3 | `1 === 0` evaluates to `false`, which is returned. | 7 | `false` |

**Time complexity:** O(1). One remainder and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `-4 % 2` gives `-0` in JavaScript, and `-0 === 0` is `true`, so negative even numbers work. `-3 % 2` is `-1`, which is not 0, so it is odd.

**Additional test:** `isEven(-4)` returns `true` (also asserted in the code above).

### Solution 09: Build a Sentence

```js
const assert = require('node:assert/strict');

function makeIntroduction(name, hobby) {
  return `Hi, I am ${name} and I like ${hobby}.`;
}

assert.equal(makeIntroduction('Maya', 'chess'), 'Hi, I am Maya and I like chess.');
assert.equal(makeIntroduction('Leo', ''), 'Hi, I am Leo and I like .'); // edge case: empty hobby
assert.equal(makeIntroduction('', 'music'), 'Hi, I am  and I like music.'); // additional test: empty name
console.log('Solution 09: all tests passed');
```

**Approach:** A template literal places the two parameters into fixed text. Each `${...}` hole is replaced by the value of the parameter inside it. The function returns the finished sentence, so a test (or any other code) can use it. Printing would hide the sentence from the test.

**Dry run:** the call `makeIntroduction('Maya', 'chess')`.

| Step | What happens | `name` | `hobby` | Handed back |
|---|---|---|---|---|
| 1 | The call starts; boxes filled. | `'Maya'` | `'chess'` | |
| 2 | The template literal fills the holes: `Hi, I am ` + Maya + ` and I like ` + chess + `.` | `'Maya'` | `'chess'` | |
| 3 | The finished text is returned. | `'Maya'` | `'chess'` | `Hi, I am Maya and I like chess.` |

**Time complexity:** O(n), where n is the number of characters in the finished sentence (each character is copied once).

**Space complexity:** O(n) for the returned string.

**Edge cases:** An empty hobby leaves `like .` and an empty name leaves two spaces. The function does not repair the input, as the constraints require.

**Additional test:** `makeIntroduction('', 'music')` returns `'Hi, I am  and I like music.'` (also asserted in the code above).

### Solution 10: A Default Value

```js
const assert = require('node:assert/strict');

function welcomeGuest(name = 'guest') {
  return 'Welcome, ' + name + '!';
}

assert.equal(welcomeGuest('Maya'), 'Welcome, Maya!');
assert.equal(welcomeGuest(), 'Welcome, guest!');
assert.equal(welcomeGuest(undefined), 'Welcome, guest!'); // edge case: undefined also triggers the default
assert.equal(welcomeGuest('Leo'), 'Welcome, Leo!'); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** `name = 'guest'` in the parameter list says: if the caller gives no argument for `name` (or gives `undefined`), fill the box with `'guest'` instead. If an argument is given, the default is ignored. The body then uses `name` without caring which case happened.

**Dry run:** the call `welcomeGuest()`.

| Step | What happens | `name` | Handed back |
|---|---|---|---|
| 1 | The call starts with no argument. The default fills the box. | `'guest'` | |
| 2 | `'Welcome, ' + name + '!'` is worked out. | `'guest'` | |
| 3 | The text is returned. | `'guest'` | `Welcome, guest!` |

**Time complexity:** O(n), where n is the number of characters in the finished text.

**Space complexity:** O(n) for the returned string.

**Edge cases:** Passing `undefined` explicitly counts as missing, so the default is used. An empty string `''` would **not** trigger the default (Problem 21 explores this).

**Additional test:** `welcomeGuest(undefined)` returns `'Welcome, guest!'` (also asserted in the code above).

### Solution 11: Default for the Second Parameter

```js
const assert = require('node:assert/strict');

function shippingCost(weightKg, ratePerKg = 2) {
  return weightKg * ratePerKg;
}

assert.equal(shippingCost(5), 10);
assert.equal(shippingCost(5, 3), 15);
assert.equal(shippingCost(0), 0); // edge case: nothing to ship
assert.equal(shippingCost(4, 0.5), 2); // additional test: a decimal rate replaces the default
console.log('Solution 11: all tests passed');
```

**Approach:** `weightKg` has no default, so callers must provide it. `ratePerKg = 2` fills the box with 2 whenever the second argument is missing. The default sits last so that a caller can simply stop after the first argument. Defaults are applied before the body starts, so the body never has to check.

**Dry run:** the call `shippingCost(5)`.

| Step | What happens | `weightKg` | `ratePerKg` | Handed back |
|---|---|---|---|---|
| 1 | The call starts; only one argument was given. | 5 | (default used) 2 | |
| 2 | `return weightKg * ratePerKg;` works out `5 * 2`. | 5 | 2 | 10 |

**Time complexity:** O(1). One multiplication.

**Space complexity:** O(1) auxiliary. Two parameter boxes.

**Edge cases:** A weight of 0 gives 0. A supplied rate always overrides the default.

**Additional test:** `shippingCost(4, 0.5)` returns `2` (also asserted in the code above).

### Solution 12: Missing Means undefined

```js
const assert = require('node:assert/strict');

function isMissing(value) {
  return value === undefined;
}

assert.equal(isMissing(), true);
assert.equal(isMissing(0), false);
assert.equal(isMissing(''), false); // edge case: empty text is a real value
assert.equal(isMissing(false), false); // additional test: false is a real value too
assert.equal(isMissing(undefined), true);
assert.equal(isMissing(null), false);
console.log('Solution 12: all tests passed');
```

**Approach:** When the call supplies no argument, the parameter box is created but never filled, and it holds `undefined`. Strict equality against `undefined` is therefore a reliable test for "nothing was given". Values that merely look empty (`0`, `''`, `false`, `null`) are different values from `undefined`, so `===` says `false` for them.

**Dry run:** the call `isMissing()`.

| Step | What happens | `value` | Handed back |
|---|---|---|---|
| 1 | The call has no argument, so `value` is created and left unfilled. | `undefined` | |
| 2 | `undefined === undefined` is evaluated and returned. | `undefined` | `true` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. One parameter box.

**Edge cases:** `0`, `''`, `false` and `null` are all real values and give `false`. Only a missing argument or an explicit `undefined` gives `true`.

**Additional test:** `isMissing(false)` returns `false` (also asserted in the code above).

### Solution 13: Reuse the Same Recipe

```js
const assert = require('node:assert/strict');

function meanOfPair(first, second) {
  return (first + second) / 2;
}

function haveSameMean(firstA, secondA, firstB, secondB) {
  return meanOfPair(firstA, secondA) === meanOfPair(firstB, secondB);
}

assert.equal(haveSameMean(2, 6, 1, 7), true);
assert.equal(haveSameMean(2, 6, 3, 7), false);
assert.equal(haveSameMean(0, 0, 0, 0), true); // edge case: all zeros
assert.equal(haveSameMean(1, 2, 2, 1), true); // additional test: the same numbers in a different order
console.log('Solution 13: all tests passed');
```

**Approach:** Each call to `meanOfPair` gets its own fresh boxes, so the two calls cannot disturb each other. Each evaluates to a number, and `===` compares the two numbers to give a boolean. The recipe was written once and used twice.

**Dry run:** the call `haveSameMean(2, 6, 3, 7)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with 2, 6, 3, 7 in its four boxes. | `haveSameMean` | |
| 2 | `meanOfPair(firstA, secondA)` runs with copies of 2 and 6. | `meanOfPair` | 4 |
| 3 | `meanOfPair(firstB, secondB)` runs with copies of 3 and 7. | `meanOfPair` | 5 |
| 4 | `4 === 5` is evaluated and returned. | `haveSameMean` | `false` |

**Time complexity:** O(1). Two small calls and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** All zeros give equal averages. Order inside a pair does not matter, since addition does not care about order.

**Additional test:** `haveSameMean(1, 2, 2, 1)` returns `true` (also asserted in the code above).

### Solution 14: Arguments Are Copies

```js
const assert = require('node:assert/strict');

function scoreAfterBonus(score, bonus) {
  score = score + bonus; // changes only this call's own box
  return score;
}

const myScore = 40;
assert.equal(scoreAfterBonus(myScore, 10), 50);
assert.equal(myScore, 40); // the caller's box was never touched
const level = 7;
assert.equal(scoreAfterBonus(level, 0), 7); // edge case: a zero bonus
assert.equal(level, 7);
assert.equal(scoreAfterBonus(5, -2), 3); // additional test: a negative bonus
console.log('Solution 14: all tests passed');
```

**Approach:** The call copies the value in `myScore` into the new box `score`. The assignment `score = score + bonus;` works out the right side (40 + 10) and stores 50 in that new box. When the function returns, the box is thrown away. `myScore` is a different box, and nothing ever wrote to it, so it still holds 40. This is the same rule as `const backup = apples;` from topic 1.

**Dry run:** the call `scoreAfterBonus(myScore, 10)`.

| Step | Line | `myScore` (caller) | `score` | `bonus` |
|---|---|---|---|---|
| 1 | `const myScore = 40;` | 40 | (none) | (none) |
| 2 | the call copies 40 and 10 into new boxes | 40 | 40 | 10 |
| 3 | `score = score + bonus;` | 40 | 50 | 10 |
| 4 | `return score;` hands back 50; the call's boxes vanish | 40 | (gone) | (gone) |

**Time complexity:** O(1). One addition.

**Space complexity:** O(1) auxiliary. Two parameter boxes.

**Edge cases:** A zero bonus returns the score unchanged, and the caller's box is unchanged in every case.

**Additional test:** `scoreAfterBonus(5, -2)` returns `3` (also asserted in the code above).

### Solution 15: Fix the Swapped Arguments

```js
const assert = require('node:assert/strict');

function priceAfterDiscount(price, percentOff) {
  return price - price * percentOff / 100;
}

function saleLabel(price, percentOff) {
  const salePrice = priceAfterDiscount(price, percentOff);
  return 'Sale price: ' + salePrice;
}

assert.equal(saleLabel(200, 10), 'Sale price: 180');
assert.equal(saleLabel(50, 0), 'Sale price: 50'); // edge case: no discount
assert.equal(saleLabel(80, 25), 'Sale price: 60'); // additional test
assert.equal(priceAfterDiscount(10, 200), -10); // what the swapped call used to give
console.log('Solution 15: all tests passed');
```

**Approach:** `priceAfterDiscount` expects the price first and the percentage second. The buggy line passed them the other way, so 200 became the percentage and 10 the price, and the result was negative. The fix is to make the argument order in the call match the parameter order in the definition: `priceAfterDiscount(price, percentOff)`. Neither JavaScript nor the types of the values could warn about this, so reading the two lists side by side is the only check.

**Dry run:** the fixed call `saleLabel(200, 10)`.

| Step | What happens | `price` | `percentOff` | `salePrice` |
|---|---|---|---|---|
| 1 | The call starts. | 200 | 10 | (none) |
| 2 | `priceAfterDiscount(price, percentOff)` runs with copies 200 and 10: `200 - 200 * 10 / 100` is 180. | 200 | 10 | 180 |
| 3 | `'Sale price: ' + salePrice` is returned. | 200 | 10 | 180 |

**Time complexity:** O(1). One call and one join.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A discount of 0 percent leaves the price unchanged. The assertion on the swapped call shows the old, wrong result of -10.

**Additional test:** `saleLabel(80, 25)` returns `'Sale price: 60'` (also asserted in the code above).

### Solution 16: Fix the Forgotten Parentheses

```js
const assert = require('node:assert/strict');

function timesThree(number) {
  return number * 3;
}

function timesThreePlusTen(number) {
  return timesThree(number) + 10;
}

assert.equal(timesThreePlusTen(5), 25);
assert.equal(timesThreePlusTen(0), 10); // edge case
assert.equal(timesThreePlusTen(-2), 4); // additional test
assert.equal(typeof timesThree, 'function'); // the bare name is the function itself, not a number
console.log('Solution 16: all tests passed');
```

**Approach:** A function's name on its own is a value: the function. Only the parentheses after the name run it. The fixed line `timesThree(number)` runs the helper with a copy of `number`, evaluates to the product, and `+ 10` then adds to a real number. The bug did not stop the program; it silently produced text, which is why a missing call is easy to overlook.

**Dry run:** the call `timesThreePlusTen(5)`.

| Step | What happens | `number` | Value produced |
|---|---|---|---|
| 1 | The call starts. | 5 | |
| 2 | `timesThree(number)` runs with a copy of 5: `5 * 3`. | 5 | 15 |
| 3 | `15 + 10` is worked out and returned. | 5 | 25 |

**Time complexity:** O(1). One call, one multiplication, one addition.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero gives 10, and negatives work (`-2 * 3 + 10` is 4).

**Additional test:** `timesThreePlusTen(-2)` returns `4` (also asserted in the code above).

### Solution 17: Fix the Unreachable Line

```js
const assert = require('node:assert/strict');

function priceAfterCoupon(price, coupon) {
  if (coupon >= price) {
    return 0;
  }
  const reduced = price - coupon;
  return reduced;
}

assert.equal(priceAfterCoupon(50, 8), 42);
assert.equal(priceAfterCoupon(5, 8), 0);
assert.equal(priceAfterCoupon(10, 10), 0); // edge case: the coupon exactly covers the price
assert.equal(priceAfterCoupon(20, 0), 20); // additional test: a zero coupon
console.log('Solution 17: all tests passed');
```

**Approach:** The original returned the unchanged price on its way to a line that could never run. The fix is to calculate first and return afterwards, so every line before the final `return` has a chance to run. The early `return 0;` stays: it handles the case where the subtraction would go negative, and it ends the function before the calculation is reached.

**Dry run:** the call `priceAfterCoupon(50, 8)`.

| Step | Line | `price` | `coupon` | `reduced` |
|---|---|---|---|---|
| 1 | the call starts | 50 | 8 | (none) |
| 2 | `if (coupon >= price)` is `8 >= 50`, false, so the block is skipped | 50 | 8 | (none) |
| 3 | `const reduced = price - coupon;` | 50 | 8 | 42 |
| 4 | `return reduced;` hands back 42 | 50 | 8 | 42 |

**Time complexity:** O(1). One comparison and one subtraction.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A coupon equal to the price takes the early return and gives 0. A zero coupon gives the price unchanged.

**Additional test:** `priceAfterCoupon(20, 0)` returns `20` (also asserted in the code above).

### Solution 18: Sum Up To a Limit

```js
const assert = require('node:assert/strict');

function sumUpToLimit(limit) {
  let total = 0;
  for (let counter = 1; counter <= limit; counter = counter + 1) {
    total = total + counter;
  }
  return total;
}

assert.equal(sumUpToLimit(4), 10);
assert.equal(sumUpToLimit(1), 1);
assert.equal(sumUpToLimit(0), 0); // edge case: the loop body never runs
assert.equal(sumUpToLimit(100), 5050); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** The `let` box `total` starts at 0, the neutral starting point for adding. The loop adds each whole number from 1 to `limit`. The `return` sits **below** the loop, so it runs once, after every round. For `limit` 0 the loop condition is false at the first check, and the function returns the starting 0.

**Dry run:** the call `sumUpToLimit(4)`.

| Step | What happens | `limit` | `counter` | `total` |
|---|---|---|---|---|
| 1 | `let total = 0;` | 4 | (none) | 0 |
| 2 | loop starts, `counter` is 1; `total = 0 + 1` | 4 | 1 | 1 |
| 3 | `counter` is 2; `total = 1 + 2` | 4 | 2 | 3 |
| 4 | `counter` is 3; `total = 3 + 3` | 4 | 3 | 6 |
| 5 | `counter` is 4; `total = 6 + 4` | 4 | 4 | 10 |
| 6 | `counter` becomes 5; `5 <= 4` is false, so the loop ends | 4 | 5 | 10 |
| 7 | `return total;` hands back 10 | 4 | 5 | 10 |

**Time complexity:** O(n), where n is the value of `limit`: the loop body runs n times.

**Space complexity:** O(1) auxiliary. Two boxes, whatever the limit.

**Edge cases:** A limit of 0 returns 0. A limit of 1 runs the loop once.

**Additional test:** `sumUpToLimit(100)` returns `5050` (also asserted in the code above).

### Solution 19: Smallest of Three

```js
const assert = require('node:assert/strict');

function smallerOfTwo(first, second) {
  if (first < second) {
    return first;
  }
  return second;
}

function smallestOfThree(first, second, third) {
  return smallerOfTwo(first, smallerOfTwo(second, third));
}

assert.equal(smallestOfThree(5, 2, 9), 2);
assert.equal(smallestOfThree(3, 3, 3), 3); // edge case: all equal
assert.equal(smallestOfThree(-1, -5, 0), -5);
assert.equal(smallestOfThree(1, 2, 3), 1); // additional test: already in order
console.log('Solution 19: all tests passed');
```

**Approach:** The smallest of three is the smaller of `first` and "the smaller of `second` and `third`". The inner call runs first and its result becomes the second argument of the outer call. No new comparison logic was written; the new function is built from the old one.

**Dry run:** the call `smallestOfThree(5, 2, 9)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with 5, 2, 9. | `smallestOfThree` | |
| 2 | The inner call `smallerOfTwo(second, third)` runs with 2 and 9. | `smallerOfTwo` | 2 |
| 3 | The outer call `smallerOfTwo(first, 2)` runs with 5 and 2. | `smallerOfTwo` | 2 |
| 4 | 2 is handed back. | `smallestOfThree` | 2 |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When values are equal, `smallerOfTwo` returns the second one, which has the same value, so the answer is right. Negative numbers compare correctly.

**Additional test:** `smallestOfThree(1, 2, 3)` returns `1` (also asserted in the code above).

### Solution 20: Fix the Print That Should Return

```js
const assert = require('node:assert/strict');

function addTwoNumbers(first, second) {
  return first + second;
}

function halfOfSum(first, second) {
  return addTwoNumbers(first, second) / 2;
}

assert.equal(halfOfSum(4, 6), 5);
assert.equal(halfOfSum(0, 0), 0); // edge case
assert.equal(halfOfSum(1, 2), 1.5); // additional test: a half
assert.equal(addTwoNumbers(2, 3), 5); // the helper now hands the sum back
console.log('Solution 20: all tests passed');
```

**Approach:** `console.log` shows a value to a person but does not hand it to the code that called the function, so `halfOfSum` received `undefined`. Replacing the print with `return` makes the call evaluate to the sum. The fix was in `addTwoNumbers`, not in `halfOfSum`, which was correct all along. When a wrong value appears, follow it back to the function that should have produced it.

**Dry run:** the call `halfOfSum(4, 6)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with 4 and 6. | `halfOfSum` | |
| 2 | `addTwoNumbers(first, second)` runs with copies of 4 and 6. | `addTwoNumbers` | |
| 3 | `return first + second;` hands back 10. | back in `halfOfSum` | 10 |
| 4 | `10 / 2` is worked out and returned. | `halfOfSum` | 5 |

**Time complexity:** O(1). One addition and one division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zeros give 0, and an odd sum gives a half (`halfOfSum(1, 2)` is `1.5`). Nothing is printed any more.

**Additional test:** `halfOfSum(1, 2)` returns `1.5` (also asserted in the code above).

### Solution 21: Zero Is Not Missing

```js
const assert = require('node:assert/strict');

function priceAfterCredit(price, creditAmount = 3) {
  return price - creditAmount;
}

// The tempting version treats 0 as "missing", because 0 counts as false in a condition.
function trapPriceAfterCredit(price, creditAmount) {
  const credit = creditAmount || 3;
  return price - credit;
}

assert.equal(priceAfterCredit(20), 17);
assert.equal(priceAfterCredit(20, 0), 20); // edge case: a real zero is respected
assert.equal(priceAfterCredit(20, 5), 15);
assert.equal(priceAfterCredit(20, undefined), 17); // additional test: undefined means missing
assert.equal(trapPriceAfterCredit(20, 0), 17); // the trap gives the wrong answer here
console.log('Solution 21: all tests passed');
```

**Approach:** A default parameter fires only when the argument is missing or exactly `undefined`. The value `0` is a real number, so it passes straight through and the subtraction uses 0. The `||` version asks a different question, "is this value false-like?", and `0` is false-like, so it replaced a legitimate 0 with 3. Use a default parameter when you mean "no argument given", and keep `||` for "any empty-looking value".

**Dry run:** the call `priceAfterCredit(20, 0)`.

| Step | What happens | `price` | `creditAmount` | Handed back |
|---|---|---|---|---|
| 1 | The call starts. The second argument is `0`, a real value, so the default is skipped. | 20 | 0 | |
| 2 | `return price - creditAmount;` works out `20 - 0`. | 20 | 0 | 20 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `undefined` triggers the default, `0` does not. A credit equal to the price gives 0.

**Additional test:** `priceAfterCredit(20, undefined)` returns `17` (also asserted in the code above).

### Solution 22: Default From an Earlier Parameter

```js
const assert = require('node:assert/strict');

function boxFootprint(length, width = length) {
  return length * width;
}

assert.equal(boxFootprint(4, 5), 20);
assert.equal(boxFootprint(4), 16); // no width: the box is square
assert.equal(boxFootprint(0), 0); // edge case: zero length
assert.equal(boxFootprint(3, 0), 0); // additional test: an explicit zero width is respected
console.log('Solution 22: all tests passed');
```

**Approach:** Parameters are filled from left to right. By the time JavaScript reaches `width`, the box `length` already holds its value, so the default expression `length` can read it. An explicit width, even `0`, wins over the default. The body is then a plain multiplication, with no `if` to handle the missing case.

**Dry run:** the call `boxFootprint(4)`.

| Step | What happens | `length` | `width` | Handed back |
|---|---|---|---|---|
| 1 | The call starts; `length` is filled with 4. | 4 | (not yet filled) | |
| 2 | No second argument, so the default `length` is worked out and stored in `width`. | 4 | 4 | |
| 3 | `return length * width;` works out `4 * 4`. | 4 | 4 | 16 |

**Time complexity:** O(1). One multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A zero length gives 0. A default may only use parameters to its **left**: `function f(a = b, b)` would fail, because `b` is not filled yet when `a` is.

**Additional test:** `boxFootprint(3, 0)` returns `0` (also asserted in the code above).

### Solution 23: Extract the Repeated Calculation

```js
const assert = require('node:assert/strict');

function percentOf(amount, percent) {
  return amount * percent / 100;
}

function billTotal(amount, tipPercent, taxPercent) {
  const tip = percentOf(amount, tipPercent);
  const tax = percentOf(amount, taxPercent);
  return amount + tip + tax;
}

assert.equal(percentOf(200, 10), 20);
assert.equal(billTotal(200, 10, 5), 230);
assert.equal(billTotal(80, 0, 0), 80); // edge case: no tip and no tax
assert.equal(billTotal(0, 15, 10), 0); // additional test: an empty bill
console.log('Solution 23: all tests passed');
```

**Approach:** The sentence "this percentage of that amount" is said twice, so it becomes a function with a name. `billTotal` then reads like the plain-English plan: find the tip, find the tax, add them to the amount. If the rule for percentages ever changed, one line would change.

**Dry run:** the call `billTotal(200, 10, 5)`.

| Step | What happens | Running | `tip` | `tax` | Handed back |
|---|---|---|---|---|---|
| 1 | The call starts with 200, 10, 5. | `billTotal` | (none) | (none) | |
| 2 | `percentOf(amount, tipPercent)`: `200 * 10 / 100`. | `percentOf` | (none) | (none) | 20 |
| 3 | `const tip = 20;` | `billTotal` | 20 | (none) | |
| 4 | `percentOf(amount, taxPercent)`: `200 * 5 / 100`. | `percentOf` | 20 | (none) | 10 |
| 5 | `const tax = 10;` then `return 200 + 20 + 10;` | `billTotal` | 20 | 10 | 230 |

**Time complexity:** O(1). Two helper calls and a few additions.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Zero percent gives a zero tip or tax. A bill of 0 stays 0.

**Additional test:** `billTotal(0, 15, 10)` returns `0` (also asserted in the code above).

### Solution 24: Unit Conversions in Layers

```js
const assert = require('node:assert/strict');

function secondsFromMinutes(minutes) {
  return minutes * 60;
}

function secondsFromHours(hours) {
  return secondsFromMinutes(hours * 60);
}

function secondsFromDays(days) {
  return secondsFromHours(days * 24);
}

assert.equal(secondsFromMinutes(2), 120);
assert.equal(secondsFromHours(1), 3600);
assert.equal(secondsFromDays(1), 86400);
assert.equal(secondsFromDays(0), 0); // edge case
assert.equal(secondsFromDays(2), 172800); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Each layer converts its own unit into the next smaller unit and hands the rest of the work down. The number 60 for seconds lives only in the bottom function, so if it were wrong it would be wrong in one place. A call to `secondsFromDays` pauses while `secondsFromHours` runs, which pauses while `secondsFromMinutes` runs.

**Dry run:** the call `secondsFromDays(1)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with `days` = 1. | `secondsFromDays` | |
| 2 | `days * 24` is 24, passed to `secondsFromHours`. | `secondsFromHours` | |
| 3 | `hours * 60` is 1440, passed to `secondsFromMinutes`. | `secondsFromMinutes` | |
| 4 | `1440 * 60` is worked out and handed back. | `secondsFromMinutes` | 86400 |
| 5 | Each waiting function hands the same value back up. | `secondsFromHours`, then `secondsFromDays` | 86400 |

**Time complexity:** O(1). Three calls, three multiplications.

**Space complexity:** O(1) auxiliary. At most three calls are paused at once.

**Edge cases:** Zero days, hours or minutes gives 0 seconds.

**Additional test:** `secondsFromDays(2)` returns `172800` (also asserted in the code above).

### Solution 25: Write a Function Expression

```js
const assert = require('node:assert/strict');

const rectanglePerimeter = function (width, height) {
  return 2 * (width + height);
};

assert.equal(rectanglePerimeter(3, 4), 14);
assert.equal(rectanglePerimeter(0, 5), 10); // edge case: a flat rectangle
assert.equal(rectanglePerimeter(2.5, 2.5), 10); // additional test: decimal sides
const sameTool = rectanglePerimeter; // the function is a value, so it can be copied
assert.equal(sameTool(1, 1), 4);
assert.equal(typeof rectanglePerimeter, 'function');
console.log('Solution 25: all tests passed');
```

**Approach:** The function has no name of its own; the `const` box supplies the name. Everything between the braces is the same as in a declaration. The parentheses around `width + height` make the addition happen before the doubling. The final semicolon is part of the `const` statement. Because `rectanglePerimeter` is a variable, it cannot be called on a line above its definition, which is the difference from a declaration.

**Dry run:** the call `rectanglePerimeter(3, 4)`.

| Step | What happens | `width` | `height` | Handed back |
|---|---|---|---|---|
| 1 | The `const` line runs once and stores the function in the box. | | | |
| 2 | The call starts; boxes filled with copies of 3 and 4. | 3 | 4 | |
| 3 | `2 * (width + height)` works out `2 * 7`. | 3 | 4 | 14 |

**Time complexity:** O(1). One addition and one multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A width or height of 0 gives a flat rectangle with a perimeter of twice the other side.

**Additional test:** `rectanglePerimeter(2.5, 2.5)` returns `10` (also asserted in the code above).

### Solution 26: Call Before You Define It

```js
const assert = require('node:assert/strict');

// Fix 1: keep the function expression, but define it BEFORE the line that calls it.
const addServiceCharge = function (price) {
  return price * 1.25;
};

const priceWithCharge = addServiceCharge(100);

assert.equal(priceWithCharge, 125);
assert.equal(addServiceCharge(8), 10);
assert.equal(addServiceCharge(0), 0); // edge case
console.log('Solution 26: all tests passed');
```

**Approach:** A function expression lives in a `const` box that is created when its line is reached; before that the name cannot be used, which is why the original crashed. Moving the definition up fills the box before the call needs it.

**Dry run:**

| Step | Line | `addServiceCharge` | `priceWithCharge` |
|---|---|---|---|
| 1 | `const addServiceCharge = function (price) {...};` | the function | (none) |
| 2 | `const priceWithCharge = addServiceCharge(100);` calls it: `100 * 1.25` | the function | 125 |
| 3 | `assert.equal(priceWithCharge, 125);` | the function | 125 |

**Time complexity:** O(1). One multiplication per call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The factor 1.25 is exact in binary, so `100 * 1.25` and `8 * 1.25` are exactly 125 and 10. A price of 0 stays 0.

**Additional test:** `addServiceCharge(0)` returns `0` (also asserted in the code above).

#### Improved approach: a declaration

```js
const assert = require('node:assert/strict');

// Fix 2: a declaration may be called on a line above its own definition.
const priceWithCharge = addServiceCharge(100);

function addServiceCharge(price) {
  return price * 1.25;
}

assert.equal(priceWithCharge, 125);
assert.equal(addServiceCharge(8), 10);
assert.equal(addServiceCharge(4), 5); // additional test
console.log('Solution 26 (declaration): all tests passed');
```

**Trade-offs:** The declaration works in any order, which lets you put the main steps of a file at the top and the helpers below. The expression keeps the function in a variable and forces "define before use", which can be clearer for readers who read top to bottom. Both are correct. The next lesson explains why a declaration can be called early.

### Solution 27: Return Inside a Loop

```js
const assert = require('node:assert/strict');

function positionOfFirstSpace(text) {
  for (let position = 0; position < text.length; position = position + 1) {
    if (text[position] === ' ') {
      return position;
    }
  }
  return -1;
}

assert.equal(positionOfFirstSpace('hello world'), 5);
assert.equal(positionOfFirstSpace('nospaces'), -1);
assert.equal(positionOfFirstSpace(''), -1); // edge case: the loop never runs
assert.equal(positionOfFirstSpace(' a'), 0); // additional test: a space at the very start
assert.equal(positionOfFirstSpace('a b c'), 1); // only the first space counts
console.log('Solution 27: all tests passed');
```

**Approach:** The loop checks one position per round. At the first space, `return position;` leaves the loop and the function at once, so a later space is never looked at. Only if the loop finishes with no match does `return -1;` run. Putting `return -1;` inside the loop would stop after the first character that is not a space.

**Dry run:** the call `positionOfFirstSpace('hello world')`.

| Step | What happens | `position` | `text[position]` | Result |
|---|---|---|---|---|
| 1 | the loop starts | 0 | `'h'` | not a space |
| 2 | next round | 1 | `'e'` | not a space |
| 3 | next round | 2 | `'l'` | not a space |
| 4 | next round | 3 | `'l'` | not a space |
| 5 | next round | 4 | `'o'` | not a space |
| 6 | next round | 5 | `' '` | `return 5;` leaves the function |

**Time complexity:** O(n) in the worst case, where n is the length of `text` (no space found); less when a space appears early.

**Space complexity:** O(1) auxiliary. One counter.

**Edge cases:** Empty text skips the loop and returns -1. A space at position 0 returns 0, which is why "not found" is -1 and not 0.

**Additional test:** `positionOfFirstSpace(' a')` returns `0` (also asserted in the code above).

### Solution 28: Combine Small Questions

```js
const assert = require('node:assert/strict');

function isTallEnough(heightCm) {
  return heightCm >= 120;
}

function isOldEnough(ageYears) {
  return ageYears >= 8;
}

function canRideCoaster(heightCm, ageYears) {
  return isTallEnough(heightCm) && isOldEnough(ageYears);
}

assert.equal(canRideCoaster(130, 9), true);
assert.equal(canRideCoaster(110, 9), false);
assert.equal(canRideCoaster(120, 8), true); // edge case: exactly on both limits
assert.equal(canRideCoaster(130, 7), false); // additional test: tall enough but too young
assert.equal(isTallEnough(119), false);
console.log('Solution 28: all tests passed');
```

**Approach:** Each helper answers one question and returns the comparison directly. `canRideCoaster` reads like the rule in plain English: tall enough **and** old enough. The `&&` operator gives `true` only when both sides are `true`. Because each rule has a name, a change to one limit touches one function.

**Dry run:** the call `canRideCoaster(130, 7)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with 130 and 7. | `canRideCoaster` | |
| 2 | `isTallEnough(130)`: `130 >= 120`. | `isTallEnough` | `true` |
| 3 | `isOldEnough(7)`: `7 >= 8`. | `isOldEnough` | `false` |
| 4 | `true && false` is `false`, which is returned. | `canRideCoaster` | `false` |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The limits themselves (120 cm, 8 years) are allowed, since the comparison is `>=`.

**Additional test:** `canRideCoaster(130, 7)` returns `false` (also asserted in the code above).

### Solution 29: Parameter Controls a Loop

```js
const assert = require('node:assert/strict');

function countdownText(start) {
  let text = '';
  for (let counter = start; counter >= 1; counter = counter - 1) {
    text = text + counter + ', ';
  }
  return text + 'liftoff!';
}

assert.equal(countdownText(3), '3, 2, 1, liftoff!');
assert.equal(countdownText(1), '1, liftoff!');
assert.equal(countdownText(0), 'liftoff!'); // edge case: nothing to count
assert.equal(countdownText(5), '5, 4, 3, 2, 1, liftoff!'); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The parameter `start` decides where the loop begins, so one function handles any countdown length. The text box starts empty and grows by one `'number, '` piece per round. Since every number is followed by a comma and space, the closing word is simply appended after the loop.

**Dry run:** the call `countdownText(3)`.

| Step | What happens | `counter` | `text` |
|---|---|---|---|
| 1 | `let text = '';` | (none) | `''` |
| 2 | loop starts; add `3` and `', '` | 3 | `'3, '` |
| 3 | `counter` becomes 2; add | 2 | `'3, 2, '` |
| 4 | `counter` becomes 1; add | 1 | `'3, 2, 1, '` |
| 5 | `counter` becomes 0; `0 >= 1` is false, so the loop ends | 0 | `'3, 2, 1, '` |
| 6 | `return text + 'liftoff!';` | 0 | `'3, 2, 1, liftoff!'` |

**Time complexity:** O(n) where n is the value of `start`: one round per number (the text grows with it).

**Space complexity:** O(n) for the returned text.

**Edge cases:** A start of 0 skips the loop and returns just `'liftoff!'`.

**Additional test:** `countdownText(5)` returns `'5, 4, 3, 2, 1, liftoff!'` (also asserted in the code above).

### Solution 30: Return the Text Instead of Printing It

```js
const assert = require('node:assert/strict');

function timesRowText(number, count) {
  let text = '';
  for (let step = 1; step <= count; step = step + 1) {
    if (step > 1) {
      text = text + ' ';
    }
    text = text + number * step;
  }
  return text;
}

assert.equal(timesRowText(3, 4), '3 6 9 12');
assert.equal(timesRowText(5, 1), '5');
assert.equal(timesRowText(7, 0), ''); // edge case: no multiples at all
assert.equal(timesRowText(2, 5), '2 4 6 8 10'); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Instead of printing inside the loop, the function collects the row in a `let` text box and returns it, so tests can use it. A separator goes **before** every number except the first, which avoids a trailing space without any clean-up. Adding `number * step` to a text joins the number's digits onto it.

**Dry run:** the call `timesRowText(3, 4)`.

| Step | What happens | `step` | `text` |
|---|---|---|---|
| 1 | `let text = '';` | (none) | `''` |
| 2 | step 1: no space; add `3 * 1` | 1 | `'3'` |
| 3 | step 2: add a space, then `3 * 2` | 2 | `'3 6'` |
| 4 | step 3: add a space, then `3 * 3` | 3 | `'3 6 9'` |
| 5 | step 4: add a space, then `3 * 4` | 4 | `'3 6 9 12'` |
| 6 | `step` becomes 5; the loop ends; `return text;` | 5 | `'3 6 9 12'` |

**Time complexity:** O(n), where n is `count`: one round per multiple (the text grows with it).

**Space complexity:** O(n) for the returned text.

**Edge cases:** A count of 0 returns an empty string. A count of 1 returns a single number with no spaces.

**Additional test:** `timesRowText(2, 5)` returns `'2 4 6 8 10'` (also asserted in the code above).

### Solution 31: Digit Tools

```js
const assert = require('node:assert/strict');

function lastDigitOf(number) {
  return number % 10;
}

function dropLastDigit(number) {
  return Math.floor(number / 10);
}

function sumOfDigits(number) {
  let remaining = number;
  let total = 0;
  while (remaining > 0) {
    total = total + lastDigitOf(remaining);
    remaining = dropLastDigit(remaining);
  }
  return total;
}

assert.equal(lastDigitOf(472), 2);
assert.equal(dropLastDigit(472), 47);
assert.equal(sumOfDigits(472), 13);
assert.equal(sumOfDigits(0), 0); // edge case: no digits to add
assert.equal(sumOfDigits(5), 5); // a single digit
assert.equal(sumOfDigits(1000), 1); // additional test: zeros add nothing
console.log('Solution 31: all tests passed');
```

**Approach:** Two tiny functions each do one job: peel off the last digit, and remove it. `sumOfDigits` repeats "add the last digit, drop it" until the number is used up, which happens when `remaining` reaches 0. Naming the two steps makes the loop read like a sentence, and each tool can be reused in later problems (reversing digits, palindromes).

**Dry run:** the call `sumOfDigits(472)`.

| Step | What happens | `remaining` | `total` |
|---|---|---|---|
| 1 | the loop starts | 472 | 0 |
| 2 | `lastDigitOf(472)` is 2; `dropLastDigit(472)` is 47 | 47 | 2 |
| 3 | `lastDigitOf(47)` is 7; `dropLastDigit(47)` is 4 | 4 | 9 |
| 4 | `lastDigitOf(4)` is 4; `dropLastDigit(4)` is 0 | 0 | 13 |
| 5 | `0 > 0` is false; `return total;` | 0 | 13 |

**Time complexity:** O(d), where d is the number of digits in `number` (about log base 10 of the number): one round per digit.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** For 0 the loop condition fails at once, so the sum is 0. Zeros inside the number contribute 0, so `1000` gives 1.

**Additional test:** `sumOfDigits(1000)` returns `1` (also asserted in the code above).

### Solution 32: Least Common Multiple from GCD

```js
const assert = require('node:assert/strict');

function greatestCommonDivisor(first, second) {
  while (second !== 0) {
    const rest = first % second;
    first = second;
    second = rest;
  }
  return first;
}

function leastCommonMultiple(first, second) {
  const divisor = greatestCommonDivisor(first, second);
  return first / divisor * second;
}

assert.equal(greatestCommonDivisor(12, 18), 6);
assert.equal(leastCommonMultiple(4, 6), 12);
assert.equal(leastCommonMultiple(5, 7), 35);
assert.equal(greatestCommonDivisor(7, 7), 7); // edge case: equal numbers
assert.equal(leastCommonMultiple(1, 9), 9); // additional test: one is a factor of the other
assert.equal(greatestCommonDivisor(100, 75), 25);
console.log('Solution 32: all tests passed');
```

**Approach:** Euclid's method rests on one fact: `(first, second)` has the same GCD as `(second, first % second)`. Each round shrinks the numbers until the second is 0, and the first is then the answer. Parameters are copies, so reassigning them does not disturb the caller. `leastCommonMultiple` reuses the first function and divides **before** multiplying, which keeps numbers smaller; `first / divisor` is always whole.

**Dry run:** the call `greatestCommonDivisor(12, 18)`.

| Step | What happens | `first` | `second` | `rest` |
|---|---|---|---|---|
| 1 | the call starts | 12 | 18 | (none) |
| 2 | `second` is not 0; `rest = 12 % 18` | 12 | 18 | 12 |
| 3 | `first = 18; second = 12;` | 18 | 12 | 12 |
| 4 | `rest = 18 % 12` | 18 | 12 | 6 |
| 5 | `first = 12; second = 6;` | 12 | 6 | 6 |
| 6 | `rest = 12 % 6`, then `first = 6; second = 0;` | 6 | 0 | 0 |
| 7 | `second` is 0, so the loop ends; `return first;` | 6 | 0 | 0 |

**Time complexity:** O(log m), where m is the smaller of the two numbers: the numbers at least halve every two rounds.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers give that number as the GCD in one round. When one number divides the other, the LCM is the larger number.

**Additional test:** `leastCommonMultiple(1, 9)` returns `9` (also asserted in the code above).

### Solution 33: Call It Once

```js
const assert = require('node:assert/strict');

function slowSquareOf(number) {
  console.log('working...');
  return number * number;
}

function squareSummary(number) {
  const square = slowSquareOf(number);
  return `${number} squared is ${square} and twice that is ${square * 2}`;
}

// The careless version calls the helper twice.
function wastefulSquareSummary(number) {
  return `${number} squared is ${slowSquareOf(number)} and twice that is ${slowSquareOf(number) * 2}`;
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

const printed = captureLogs(function () {
  assert.equal(squareSummary(5), '5 squared is 25 and twice that is 50');
});
assert.equal(printed, 'working...\n'); // exactly one call
const printedZero = captureLogs(function () {
  assert.equal(squareSummary(0), '0 squared is 0 and twice that is 0'); // edge case
});
assert.equal(printedZero, 'working...\n');
const printedWasteful = captureLogs(function () {
  assert.equal(wastefulSquareSummary(3), '3 squared is 9 and twice that is 18'); // additional test
});
assert.equal(printedWasteful, 'working...\nworking...\n'); // two calls: same text, twice the work
console.log('Solution 33: all tests passed');
```

**Approach:** A call evaluates to a value, and a value can be kept in a box. `const square = slowSquareOf(number);` runs the helper once and remembers the answer, and the text reads the box twice. Both versions return the same text, but the careless one pays for the helper twice, which matters when the helper does real work. The test uses `captureLogs` to count the `working...` lines.

**Dry run:** the call `squareSummary(5)`.

| Step | What happens | Running | `square` | Printed |
|---|---|---|---|---|
| 1 | The call starts with `number` 5. | `squareSummary` | (none) | |
| 2 | `slowSquareOf(number)` runs: it prints, then returns 25. | `slowSquareOf` | (none) | `working...` |
| 3 | `const square = 25;` | `squareSummary` | 25 | |
| 4 | The template reads `number`, `square` and `square * 2` (50). No second call. | `squareSummary` | 25 | |
| 5 | The text is returned. | caller | 25 | |

**Time complexity:** O(1) here. In general, the cost is one run of the helper instead of two, so it is a constant-factor saving of 2.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero squares to zero, and the call count stays 1.

**Additional test:** `wastefulSquareSummary(3)` returns the same kind of text but prints `working...` twice (also asserted in the code above).

### Solution 34: Fix the Early Return in a Loop

```js
const assert = require('node:assert/strict');

function hasOnlyOddDigits(number) {
  let remaining = number;
  while (remaining > 0) {
    const digit = remaining % 10;
    if (digit % 2 === 0) {
      return false; // one even digit settles the answer
    }
    remaining = Math.floor(remaining / 10);
  }
  return true; // every digit was checked and none was even
}

assert.equal(hasOnlyOddDigits(135), true);
assert.equal(hasOnlyOddDigits(123), false);
assert.equal(hasOnlyOddDigits(4), false);
assert.equal(hasOnlyOddDigits(7), true); // edge case: a single odd digit
assert.equal(hasOnlyOddDigits(1357), true); // additional test
assert.equal(hasOnlyOddDigits(2468), false);
console.log('Solution 34: all tests passed');
```

**Approach:** "Every digit is odd" can be disproved by one counterexample but proved only by checking all digits. So an even digit may return `false` at once, while `true` must wait until the loop has looked at every digit. The bug swapped the roles: it returned `true` on the first piece of good news, which proves nothing. For "does every item satisfy a rule?", return `false` inside the loop and `true` after it.

**Dry run:** the call `hasOnlyOddDigits(123)`.

| Step | What happens | `remaining` | `digit` | Result |
|---|---|---|---|---|
| 1 | the loop starts | 123 | (none) | |
| 2 | `digit = 123 % 10`; 3 is odd, so no return | 123 | 3 | continue |
| 3 | `remaining = 12` | 12 | 3 | |
| 4 | `digit = 12 % 10`; 2 is even, so `return false;` | 12 | 2 | `false` |

**Time complexity:** O(d), where d is the number of digits: at most one round per digit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single even digit gives `false`; a single odd digit gives `true`. The constraints exclude 0, which has no digits for the loop to check.

**Additional test:** `hasOnlyOddDigits(1357)` returns `true` (also asserted in the code above).

### Solution 35: Pack Two Results in One String

```js
const assert = require('node:assert/strict');

function divideWithRemainder(dividend, divisor) {
  const quotient = Math.floor(dividend / divisor);
  const remainder = dividend % divisor;
  return `${quotient} remainder ${remainder}`;
}

assert.equal(divideWithRemainder(11, 3), '3 remainder 2');
assert.equal(divideWithRemainder(12, 4), '3 remainder 0');
assert.equal(divideWithRemainder(2, 5), '0 remainder 2'); // edge case: the divisor does not fit
assert.equal(divideWithRemainder(0, 7), '0 remainder 0'); // additional test: zero dividend
console.log('Solution 35: all tests passed');
```

**Approach:** A function hands back exactly one value, so two facts must travel together as one; here, in a single text. `Math.floor` rounds the division down to the number of whole times the divisor fits, and `%` gives what is left. A caller who needs the numbers separately would find a text awkward; for them two functions are better (see below).

**Dry run:** the call `divideWithRemainder(11, 3)`.

| Step | Line | `dividend` | `divisor` | `quotient` | `remainder` |
|---|---|---|---|---|---|
| 1 | the call starts | 11 | 3 | (none) | (none) |
| 2 | `Math.floor(11 / 3)` is `Math.floor(3.666...)` | 11 | 3 | 3 | (none) |
| 3 | `11 % 3` | 11 | 3 | 3 | 2 |
| 4 | the template builds `3 remainder 2` and returns it | 11 | 3 | 3 | 2 |

**Time complexity:** O(1). One division and one remainder.

**Space complexity:** O(n) for the returned text, where n is its length (a few characters).

**Edge cases:** A divisor larger than the dividend gives quotient 0. A zero dividend gives `0 remainder 0`.

**Additional test:** `divideWithRemainder(0, 7)` returns `'0 remainder 0'` (also asserted in the code above).

#### Improved approach: two small functions

```js
const assert = require('node:assert/strict');

function quotientOf(dividend, divisor) {
  return Math.floor(dividend / divisor);
}

function remainderOf(dividend, divisor) {
  return dividend % divisor;
}

function divideWithRemainder(dividend, divisor) {
  return `${quotientOf(dividend, divisor)} remainder ${remainderOf(dividend, divisor)}`;
}

assert.equal(quotientOf(11, 3), 3);
assert.equal(remainderOf(11, 3), 2);
assert.equal(divideWithRemainder(11, 3), '3 remainder 2');
console.log('Solution 35 (two functions): all tests passed');
```

**Trade-offs:** Two functions let a caller ask for just the number it needs, and each can be tested alone. The cost is two calls (and two divisions) when both facts are wanted. The text version is the right choice only when a human will read the result.

### Solution 36: Format a Duration

```js
const assert = require('node:assert/strict');

function padTwoDigits(number) {
  return String(number).padStart(2, '0');
}

function formatDuration(totalSeconds) {
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;
  return `${padTwoDigits(hours)}:${padTwoDigits(minutes)}:${padTwoDigits(seconds)}`;
}

assert.equal(padTwoDigits(5), '05');
assert.equal(padTwoDigits(12), '12');
assert.equal(formatDuration(3725), '01:02:05');
assert.equal(formatDuration(59), '00:00:59');
assert.equal(formatDuration(0), '00:00:00'); // edge case
assert.equal(formatDuration(86399), '23:59:59'); // additional test: the last second of a day
assert.equal(formatDuration(90000), '25:00:00'); // hours may exceed 24
console.log('Solution 36: all tests passed');
```

**Approach:** The formatting rule (two characters, zero-padded) is written once in `padTwoDigits` and used three times. `formatDuration` splits the total: whole hours first, then the minutes inside what remains after hours (`totalSeconds % 3600`), then the seconds inside the last minute (`totalSeconds % 60`). `String(number)` turns the number into text so `padStart` can add leading zeros.

**Dry run:** the call `formatDuration(3725)`.

| Step | Line | `hours` | `minutes` | `seconds` |
|---|---|---|---|---|
| 1 | the call starts with `totalSeconds` 3725 | (none) | (none) | (none) |
| 2 | `Math.floor(3725 / 3600)` | 1 | (none) | (none) |
| 3 | `3725 % 3600` is 125; `Math.floor(125 / 60)` | 1 | 2 | (none) |
| 4 | `3725 % 60` | 1 | 2 | 5 |
| 5 | `padTwoDigits(1)`, `(2)` and `(5)` give `'01'`, `'02'`, `'05'`; the text is `01:02:05` | 1 | 2 | 5 |

**Time complexity:** O(1). A fixed number of arithmetic steps and three small calls.

**Space complexity:** O(1) auxiliary (the result is a text of 8 characters).

**Edge cases:** Zero seconds gives `00:00:00`. Hours above 24 still format (`25:00:00`). Hours of 100 or more would give three digits, which the constraints rule out.

**Additional test:** `formatDuration(86399)` returns `'23:59:59'` (also asserted in the code above).

### Solution 37: Skip the Middle Default

```js
const assert = require('node:assert/strict');

function tripCost(distanceKm, kmPerLiter = 10, pricePerLiter = 2) {
  return distanceKm / kmPerLiter * pricePerLiter;
}

function cheapTripCost(distanceKm) {
  return tripCost(distanceKm, undefined, 1);
}

assert.equal(tripCost(100), 20);
assert.equal(tripCost(100, 20), 10);
assert.equal(tripCost(100, undefined, 3), 30);
assert.equal(cheapTripCost(100), 10);
assert.equal(cheapTripCost(0), 0); // edge case: no distance
assert.equal(tripCost(50, 10, 2), 10); // additional test: all three given
console.log('Solution 37: all tests passed');
```

**Approach:** Arguments are matched by position, so there is no way to say "skip the second one" with an empty gap. `undefined` holds the place and counts as missing, so the default fills the second box. `cheapTripCost` therefore changes only the third value, and if the default fuel use ever changes in `tripCost`, `cheapTripCost` follows automatically.

**Dry run:** the call `cheapTripCost(100)`.

| Step | What happens | Running | `distanceKm` | `kmPerLiter` | `pricePerLiter` |
|---|---|---|---|---|---|
| 1 | The call starts. | `cheapTripCost` | 100 | | |
| 2 | `tripCost(distanceKm, undefined, 1)` is called; the middle `undefined` triggers the default. | `tripCost` | 100 | 10 (default) | 1 |
| 3 | `100 / 10 * 1` is worked out and handed back. | `tripCost` | 100 | 10 | 1 |
| 4 | `cheapTripCost` hands the 10 back. | `cheapTripCost` | 100 | | |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A distance of 0 costs 0. A real value in the middle (`tripCost(100, 20)`) overrides the default.

**Additional test:** `tripCost(50, 10, 2)` returns `10` (also asserted in the code above).

### Solution 38: Guard Against Division by Zero

```js
const assert = require('node:assert/strict');

function percentOfTotal(part, total) {
  if (total === 0) {
    return 0;
  }
  return part / total * 100;
}

assert.equal(percentOfTotal(25, 200), 12.5);
assert.equal(percentOfTotal(50, 50), 100);
assert.equal(percentOfTotal(3, 0), 0); // edge case: unsafe division avoided
assert.equal(percentOfTotal(0, 0), 0);
assert.equal(percentOfTotal(1, 4), 25); // additional test
assert.equal(3 / 0, Infinity); // what an unguarded division would have produced
assert.equal(Number.isNaN(0 / 0), true);
console.log('Solution 38: all tests passed');
```

**Approach:** A guard clause checks the dangerous input first and returns a safe answer straight away, so the risky division never runs. Without the guard JavaScript does not raise an error: `3 / 0` gives `Infinity` and `0 / 0` gives `NaN`, and those values would spread into later calculations. Returning 0 is a design decision made by the problem; another program might prefer to report an error instead.

**Dry run:** the call `percentOfTotal(3, 0)`.

| Step | Line | `part` | `total` | Handed back |
|---|---|---|---|---|
| 1 | the call starts | 3 | 0 | |
| 2 | `if (total === 0)` is true, so enter the block | 3 | 0 | |
| 3 | `return 0;` ends the function; the division is never reached | 3 | 0 | 0 |

**Time complexity:** O(1). One comparison, and at most one division and one multiplication.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A total of 0 gives 0 whatever the part. A part of 0 with a non-zero total gives 0 through the normal path.

**Additional test:** `percentOfTotal(1, 4)` returns `25` (also asserted in the code above).

### Solution 39: Remove the Copy-Paste

```js
const assert = require('node:assert/strict');

function gradeFor(score) {
  if (score >= 90) {
    return 'A';
  }
  if (score >= 80) {
    return 'B';
  }
  if (score >= 70) {
    return 'C';
  }
  return 'F';
}

function reportSummary(mathScore, scienceScore, artScore) {
  return `Math: ${gradeFor(mathScore)}, Science: ${gradeFor(scienceScore)}, Art: ${gradeFor(artScore)}`;
}

assert.equal(gradeFor(90), 'A');
assert.equal(gradeFor(89), 'B');
assert.equal(gradeFor(69), 'F'); // edge case: just below the lowest passing limit
assert.equal(reportSummary(85, 92, 70), 'Math: B, Science: A, Art: C');
assert.equal(reportSummary(50, 100, 79), 'Math: F, Science: A, Art: C'); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** The chain of conditions turns one score into a letter, so it becomes one function. Checking the highest limit first lets each early `return` skip the rest: a score that reaches the `>= 80` test is already known to be below 90. `reportSummary` calls the helper once per subject, so the three subjects can never disagree about the rule.

**Dry run:** the call `reportSummary(85, 92, 70)`.

| Step | What happens | Running | Value produced |
|---|---|---|---|
| 1 | The call starts with 85, 92, 70. | `reportSummary` | |
| 2 | `gradeFor(85)`: not `>= 90`, but `>= 80`. | `gradeFor` | `'B'` |
| 3 | `gradeFor(92)`: `>= 90`. | `gradeFor` | `'A'` |
| 4 | `gradeFor(70)`: not `>= 90` or `>= 80`, but `>= 70`. | `gradeFor` | `'C'` |
| 5 | The template joins the pieces and returns it. | `reportSummary` | `Math: B, Science: A, Art: C` |

**Time complexity:** O(1). Three calls, each with at most three comparisons.

**Space complexity:** O(1) auxiliary (the returned text has a fixed shape).

**Edge cases:** The boundary scores 90, 80 and 70 belong to the higher grade. 69 falls to `'F'`.

**Additional test:** `reportSummary(50, 100, 79)` returns `'Math: F, Science: A, Art: C'` (also asserted in the code above).

### Solution 40: Loop or Formula

```js
const assert = require('node:assert/strict');

function sumByLoop(n) {
  let total = 0;
  for (let counter = 1; counter <= n; counter = counter + 1) {
    total = total + counter;
  }
  return total;
}

function sumByFormula(n) {
  return n * (n + 1) / 2;
}

function sumsAgreeUpTo(limit) {
  for (let n = 0; n <= limit; n = n + 1) {
    if (sumByLoop(n) !== sumByFormula(n)) {
      return false; // one disagreement settles it
    }
  }
  return true; // all of them agreed
}

assert.equal(sumByLoop(5), 15);
assert.equal(sumByFormula(5), 15);
assert.equal(sumByLoop(0), 0); // edge case
assert.equal(sumByFormula(0), 0);
assert.equal(sumsAgreeUpTo(50), true);
assert.equal(sumsAgreeUpTo(0), true); // additional test: only n = 0 is compared
console.log('Solution 40: all tests passed');
```

**Approach:** The loop version does `n` additions. The formula does one multiplication, one addition and one division however large `n` is; it comes from pairing the first and last numbers (`1 + n`), the second and second-to-last, and so on, giving `n / 2` pairs that each add up to `n + 1`. `sumsAgreeUpTo` is a test written as a function: `false` inside the loop at the first disagreement, `true` after the loop. Agreement on 51 values is evidence, not proof; the pairing argument is the proof.

**Dry run:** the call `sumsAgreeUpTo(2)`.

| Step | What happens | `n` | `sumByLoop(n)` | `sumByFormula(n)` | Result |
|---|---|---|---|---|---|
| 1 | the loop starts | 0 | 0 | 0 | equal, continue |
| 2 | next round | 1 | 1 | 1 | equal, continue |
| 3 | next round | 2 | 3 | 3 | equal, continue |
| 4 | `n` becomes 3; `3 <= 2` is false, so the loop ends; `return true;` | 3 | | | `true` |

**Time complexity:** `sumByLoop` is O(n) and `sumByFormula` is O(1), where n is the number it receives. `sumsAgreeUpTo(limit)` is O(limit squared), because round `n` costs O(n) and the rounds go up to `limit`.

**Space complexity:** O(1) auxiliary for each function.

**Edge cases:** `n = 0` gives 0 in both versions. The formula's product `n * (n + 1)` is always even, so the division is exact.

**Additional test:** `sumsAgreeUpTo(0)` returns `true` (also asserted in the code above).

### Solution 41: Count the Primes

```js
const assert = require('node:assert/strict');

function isPrimeNumber(number) {
  if (number < 2) {
    return false;
  }
  for (let divisor = 2; divisor * divisor <= number; divisor = divisor + 1) {
    if (number % divisor === 0) {
      return false; // found a divisor, so it is not prime
    }
  }
  return true; // no divisor up to the square root
}

function countPrimesUpTo(limit) {
  let count = 0;
  for (let candidate = 2; candidate <= limit; candidate = candidate + 1) {
    if (isPrimeNumber(candidate)) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(isPrimeNumber(7), true);
assert.equal(isPrimeNumber(9), false);
assert.equal(isPrimeNumber(1), false); // edge case
assert.equal(isPrimeNumber(2), true); // the smallest prime
assert.equal(isPrimeNumber(997), true);
assert.equal(countPrimesUpTo(10), 4);
assert.equal(countPrimesUpTo(1), 0); // edge case: no candidates
assert.equal(countPrimesUpTo(100), 25); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** The yes/no question "is this number prime?" gets its own function, so `countPrimesUpTo` reads like the plan: for each candidate, ask, and count the yeses. Divisors come in pairs (`3 * 5 = 15`), so one of each pair is at most the square root, and `divisor * divisor <= number` is enough. A found divisor returns `false` at once; only a loop that ends with none found reaches `return true;`.

**Dry run:** the call `countPrimesUpTo(7)`.

| Step | `candidate` | `isPrimeNumber(candidate)` | `count` after |
|---|---|---|---|
| 1 | (start) | | 0 |
| 2 | 2 | `true` (no divisor to test, since `2 * 2 > 2`) | 1 |
| 3 | 3 | `true` | 2 |
| 4 | 4 | `false` (`4 % 2 === 0`) | 2 |
| 5 | 5 | `true` | 3 |
| 6 | 6 | `false` (`6 % 2 === 0`) | 3 |
| 7 | 7 | `true` | 4 |
| 8 | 8 > 7, so the loop ends; `return count;` | | 4 |

**Time complexity:** `isPrimeNumber(n)` is O(square root of n). `countPrimesUpTo(limit)` is at most O(limit * square root of limit), where limit is the number passed in.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 1 are not prime. 2 is prime because the loop body never runs for it. A limit below 2 counts nothing.

**Additional test:** `countPrimesUpTo(100)` returns `25` (also asserted in the code above).

### Solution 42: Collatz Steps

```js
const assert = require('node:assert/strict');

function nextCollatzNumber(number) {
  if (number % 2 === 0) {
    return number / 2;
  }
  return number * 3 + 1;
}

function collatzStepCount(start) {
  let current = start;
  let steps = 0;
  while (current !== 1) {
    current = nextCollatzNumber(current);
    steps = steps + 1;
  }
  return steps;
}

assert.equal(nextCollatzNumber(6), 3);
assert.equal(nextCollatzNumber(7), 22);
assert.equal(collatzStepCount(6), 8);
assert.equal(collatzStepCount(1), 0); // edge case: already at 1
assert.equal(collatzStepCount(3), 7);
assert.equal(collatzStepCount(27), 111); // additional test: a famously long path
console.log('Solution 42: all tests passed');
```

**Approach:** One function knows the rule and the other knows how to repeat it, so you can test the rule on single numbers before trusting the loop. `collatzStepCount` keeps the current number and a counter, and repeats "apply the rule, count one step" until the number is 1. The loop ends only because every start in the constraints is known to reach 1 (no one has proved it for all numbers).

**Dry run:** the call `collatzStepCount(3)`.

| Step | What happens | `current` | `steps` |
|---|---|---|---|
| 1 | start | 3 | 0 |
| 2 | 3 is odd: `3 * 3 + 1` | 10 | 1 |
| 3 | 10 is even: `10 / 2` | 5 | 2 |
| 4 | 5 is odd: `5 * 3 + 1` | 16 | 3 |
| 5 | 16 is even: halve | 8 | 4 |
| 6 | 8 is even: halve | 4 | 5 |
| 7 | 4 is even: halve | 2 | 6 |
| 8 | 2 is even: halve; `1 !== 1` is false, so the loop ends and `return steps;` hands back 7 | 1 | 7 |

**Time complexity:** O(s), where s is the number of steps the start needs (111 for 27). There is no simple formula in terms of the start.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A start of 1 needs 0 steps, because the loop condition is false immediately. Numbers in the middle of a path can grow large before falling.

**Additional test:** `collatzStepCount(27)` returns `111` (also asserted in the code above).

### Solution 43: Reverse the Digits

```js
const assert = require('node:assert/strict');

function reverseDigits(number) {
  let remaining = number;
  let reversed = 0;
  while (remaining > 0) {
    reversed = reversed * 10 + remaining % 10;
    remaining = Math.floor(remaining / 10);
  }
  return reversed;
}

function isPalindromeNumber(number) {
  return number === reverseDigits(number);
}

assert.equal(reverseDigits(472), 274);
assert.equal(reverseDigits(1200), 21); // trailing zeros vanish
assert.equal(reverseDigits(0), 0); // edge case
assert.equal(isPalindromeNumber(121), true);
assert.equal(isPalindromeNumber(10), false);
assert.equal(isPalindromeNumber(4004), true); // additional test
assert.equal(isPalindromeNumber(0), true);
console.log('Solution 43: all tests passed');
```

**Approach:** Peeling the last digit off the original and attaching it to the end of the answer reverses the order: the digit that was last becomes first. Multiplying `reversed` by 10 shifts its digits one place left to make room, and `remaining % 10` is the new digit. `isPalindromeNumber` is a single comparison between the number and the answer of the first function, and its name reads as a question.

**Dry run:** the call `reverseDigits(472)`.

| Step | What happens | `remaining` | `reversed` |
|---|---|---|---|
| 1 | start | 472 | 0 |
| 2 | `reversed = 0 * 10 + 2`; drop the 2 | 47 | 2 |
| 3 | `reversed = 2 * 10 + 7`; drop the 7 | 4 | 27 |
| 4 | `reversed = 27 * 10 + 4`; drop the 4 | 0 | 274 |
| 5 | `0 > 0` is false; `return reversed;` | 0 | 274 |

**Time complexity:** O(d), where d is the number of digits in `number`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero reverses to zero, so it is a palindrome. A number ending in zero, such as 10, reverses to a shorter number, so it is never a palindrome (except 0).

**Additional test:** `isPalindromeNumber(4004)` returns `true` (also asserted in the code above).

### Solution 44: Fewest Coins

```js
const assert = require('node:assert/strict');

function coinsOfValue(amount, coinValue) {
  return Math.floor(amount / coinValue);
}

function amountLeftAfter(amount, coinValue) {
  return amount % coinValue;
}

function fewestCoins(cents) {
  let remaining = cents;
  let coins = 0;
  coins = coins + coinsOfValue(remaining, 25);
  remaining = amountLeftAfter(remaining, 25);
  coins = coins + coinsOfValue(remaining, 10);
  remaining = amountLeftAfter(remaining, 10);
  coins = coins + coinsOfValue(remaining, 5);
  remaining = amountLeftAfter(remaining, 5);
  return coins + remaining; // what is left is paid in 1-cent coins
}

assert.equal(fewestCoins(41), 4);
assert.equal(fewestCoins(99), 9);
assert.equal(fewestCoins(30), 2);
assert.equal(fewestCoins(0), 0); // edge case: no change owed
assert.equal(fewestCoins(4), 4); // additional test: only pennies
assert.equal(coinsOfValue(41, 25), 1);
assert.equal(amountLeftAfter(41, 25), 16);
console.log('Solution 44: all tests passed');
```

**Approach:** Each denomination uses the same two questions: how many fit, and what is left. Those are the two helpers. Working from the biggest coin down, the left-over amount flows into the next step. For the coins 25, 10, 5 and 1 this greedy method is guaranteed to be optimal. It is not optimal for every coin system: with coins 1, 3 and 4, the amount 6 greedily gives 4 + 1 + 1 (three coins), but 3 + 3 (two coins) is better.

**Dry run:** the call `fewestCoins(41)`.

| Step | What happens | `remaining` | `coins` |
|---|---|---|---|
| 1 | start | 41 | 0 |
| 2 | 25s: `Math.floor(41 / 25)` is 1; `41 % 25` is 16 | 16 | 1 |
| 3 | 10s: `Math.floor(16 / 10)` is 1; `16 % 10` is 6 | 6 | 2 |
| 4 | 5s: `Math.floor(6 / 5)` is 1; `6 % 5` is 1 | 1 | 3 |
| 5 | `return coins + remaining;` is `3 + 1` | 1 | 4 |

**Time complexity:** O(1). A fixed number of steps for four coin values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero cents needs zero coins. Amounts below 5 are paid entirely in pennies.

**Additional test:** `fewestCoins(4)` returns `4` (also asserted in the code above).

### Solution 45: Day of the Year

```js
const assert = require('node:assert/strict');

function daysInMonth(month) {
  switch (month) {
    case 2:
      return 28;
    case 4:
    case 6:
    case 9:
    case 11:
      return 30;
    default:
      return 31;
  }
}

function dayOfYear(month, day) {
  let total = 0;
  for (let earlierMonth = 1; earlierMonth < month; earlierMonth = earlierMonth + 1) {
    total = total + daysInMonth(earlierMonth);
  }
  return total + day;
}

assert.equal(daysInMonth(2), 28);
assert.equal(daysInMonth(4), 30);
assert.equal(daysInMonth(12), 31);
assert.equal(dayOfYear(1, 1), 1); // edge case: the first day
assert.equal(dayOfYear(3, 15), 74);
assert.equal(dayOfYear(12, 31), 365);
assert.equal(dayOfYear(3, 1), 60); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** `daysInMonth` is a small lookup: the special months have their own cases, and `default` covers the remaining seven months. In a `switch`, stacked `case` lines share the code below them, so four cases share one `return 30;`, and `return` leaves the function without needing `break`. `dayOfYear` adds the lengths of every month **before** the given month, then adds the day. January has no earlier month, so the loop never runs and the total starts at 0.

**Dry run:** the call `dayOfYear(3, 15)`.

| Step | What happens | `earlierMonth` | `total` |
|---|---|---|---|
| 1 | start | (none) | 0 |
| 2 | `earlierMonth` is 1; `daysInMonth(1)` is 31 | 1 | 31 |
| 3 | `earlierMonth` is 2; `daysInMonth(2)` is 28 | 2 | 59 |
| 4 | `earlierMonth` becomes 3; `3 < 3` is false, so the loop ends | 3 | 59 |
| 5 | `return total + day;` is `59 + 15` | 3 | 74 |

**Time complexity:** O(m), where m is the month number (at most 12), which is a constant bound: O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** January never loops. December 31 gives 365. Leap years are outside the problem.

**Additional test:** `dayOfYear(3, 1)` returns `60` (also asserted in the code above).

### Solution 46: Pick a Function by Name

```js
const assert = require('node:assert/strict');

function keepAsIs(number) {
  return number;
}

function doubleValue(number) {
  return number * 2;
}

function tripleValue(number) {
  return number * 3;
}

function applyStep(stepName, number) {
  let chosenStep = keepAsIs;
  if (stepName === 'double') {
    chosenStep = doubleValue;
  } else if (stepName === 'triple') {
    chosenStep = tripleValue;
  }
  return chosenStep(number);
}

assert.equal(applyStep('double', 5), 10);
assert.equal(applyStep('triple', 5), 15);
assert.equal(applyStep('shrink', 5), 5); // edge case: an unknown name changes nothing
assert.equal(applyStep('', 0), 0); // additional test: an empty name and zero
assert.equal(typeof keepAsIs, 'function'); // a function name without parentheses is a value
console.log('Solution 46: all tests passed');
```

**Approach:** `keepAsIs` without parentheses is the function itself, not a call, so it can be stored in `chosenStep`. The `if` chain only **reassigns** the box. Nothing runs until the last line, where `chosenStep(number)` calls whichever function the box holds. Starting the box at `keepAsIs` covers the "no name matched" case without an `else`. Choosing first and calling once keeps the decision and the action separate.

**Dry run:** the call `applyStep('triple', 5)`.

| Step | Line | `chosenStep` holds | Result |
|---|---|---|---|
| 1 | the call starts | (none) | |
| 2 | `let chosenStep = keepAsIs;` | `keepAsIs` | |
| 3 | `stepName === 'double'` is false | `keepAsIs` | skip |
| 4 | `stepName === 'triple'` is true: `chosenStep = tripleValue;` | `tripleValue` | |
| 5 | `return chosenStep(number);` calls `tripleValue(5)` | `tripleValue` | 15 |

**Time complexity:** O(1). Two comparisons and one call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An unknown or empty step name leaves the default `keepAsIs` in the box. Zero stays zero under all three steps.

**Additional test:** `applyStep('', 0)` returns `0` (also asserted in the code above).

### Solution 47: Happy Numbers

```js
const assert = require('node:assert/strict');

function sumOfSquaredDigits(number) {
  let remaining = number;
  let total = 0;
  while (remaining > 0) {
    const digit = remaining % 10;
    total = total + digit * digit;
    remaining = Math.floor(remaining / 10);
  }
  return total;
}

function isHappyNumber(start) {
  let current = start;
  // Every unhappy number ends up in the cycle that contains 4, so 1 and 4 are the only stopping points.
  while (current !== 1 && current !== 4) {
    current = sumOfSquaredDigits(current);
  }
  return current === 1;
}

assert.equal(sumOfSquaredDigits(19), 82);
assert.equal(sumOfSquaredDigits(100), 1);
assert.equal(isHappyNumber(19), true);
assert.equal(isHappyNumber(2), false);
assert.equal(isHappyNumber(1), true); // edge case: already 1, no steps
assert.equal(isHappyNumber(4), false);
assert.equal(isHappyNumber(7), true); // additional test: 7, 49, 97, 130, 10, 1
console.log('Solution 47: all tests passed');
```

**Approach:** The single step lives in `sumOfSquaredDigits`, so the loop is only about repeating and stopping. A loop that waits for 1 alone would run forever on an unhappy number, going round and round the cycle. The known fact that every unhappy number reaches 4 lets the loop stop at 1 (happy) or 4 (unhappy), so it always ends. The final `current === 1` turns the stopping value into the yes/no answer.

**Dry run:** the call `isHappyNumber(19)`.

| Step | What happens | `current` |
|---|---|---|
| 1 | start | 19 |
| 2 | `1 + 81` | 82 |
| 3 | `64 + 4` | 68 |
| 4 | `36 + 64` | 100 |
| 5 | `1 + 0 + 0`; now `current` is 1, so the loop ends; `return current === 1;` gives `true` | 1 |

**Time complexity:** Each step costs O(d), where d is the number of digits. The number of steps stays small (for starts up to 100000 it is below 20), so the total is tiny in practice.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 1 is happy with no steps; 4 is unhappy with no steps.

**Additional test:** `isHappyNumber(7)` returns `true` (also asserted in the code above).

### Solution 48: Mini Calculator

```js
const assert = require('node:assert/strict');

function addNumbers(first, second) {
  return first + second;
}

function subtractNumbers(first, second) {
  return first - second;
}

function multiplyNumbers(first, second) {
  return first * second;
}

function divideNumbers(first, second) {
  return first / second;
}

function calculate(operator, first, second) {
  let result;
  switch (operator) {
    case '+':
      result = addNumbers(first, second);
      break;
    case '-':
      result = subtractNumbers(first, second);
      break;
    case '*':
      result = multiplyNumbers(first, second);
      break;
    case '/':
      if (second === 0) {
        return 'cannot divide by zero';
      }
      result = divideNumbers(first, second);
      break;
    default:
      return 'unknown operator';
  }
  return `${first} ${operator} ${second} = ${result}`;
}

assert.equal(calculate('+', 12, 5), '12 + 5 = 17');
assert.equal(calculate('/', 9, 2), '9 / 2 = 4.5');
assert.equal(calculate('/', 9, 0), 'cannot divide by zero'); // edge case
assert.equal(calculate('%', 9, 2), 'unknown operator');
assert.equal(calculate('-', 3, 5), '3 - 5 = -2'); // additional test: a negative result
assert.equal(calculate('*', 4, 0.5), '4 * 0.5 = 2');
console.log('Solution 48: all tests passed');
```

**Approach:** The four helpers each do arithmetic and nothing else. `calculate` chooses the helper and describes the result. The `switch` stores the helper's answer in `result`, and the text is built once after the `switch`, so the format exists in one place. The two special cases return early with their own messages. The division guard sits **before** the helper call, so no `Infinity` can appear.

**Dry run:** the call `calculate('/', 9, 2)`.

| Step | What happens | `operator` | `result` |
|---|---|---|---|
| 1 | The call starts; `let result;` leaves the box empty. | `'/'` | `undefined` |
| 2 | The `switch` compares `'/'` with `'+'`, `'-'`, `'*'`, then matches `'/'`. | `'/'` | `undefined` |
| 3 | `second === 0` is `2 === 0`, false, so no early return. | `'/'` | `undefined` |
| 4 | `result = divideNumbers(9, 2);` | `'/'` | 4.5 |
| 5 | `break` leaves the `switch`; the template builds the text and returns it: `9 / 2 = 4.5`. | `'/'` | 4.5 |

**Time complexity:** O(1). One `switch` and one helper call.

**Space complexity:** O(1) auxiliary (plus the returned text).

**Edge cases:** Division by zero and an unknown operator each return a message before the text is built. A negative result prints with its minus sign.

**Additional test:** `calculate('-', 3, 5)` returns `'3 - 5 = -2'` (also asserted in the code above).

### Solution 49: Minutes Until the Alarm

```js
const assert = require('node:assert/strict');

function minutesSinceMidnight(hour, minute) {
  return hour * 60 + minute;
}

function minutesUntilAlarm(nowHour, nowMinute, alarmHour, alarmMinute) {
  const now = minutesSinceMidnight(nowHour, nowMinute);
  const alarm = minutesSinceMidnight(alarmHour, alarmMinute);
  // Adding a whole day first keeps the number positive; % then removes it again if it was not needed.
  return (alarm - now + 1440) % 1440;
}

assert.equal(minutesUntilAlarm(7, 0, 7, 30), 30);
assert.equal(minutesUntilAlarm(22, 30, 6, 15), 465);
assert.equal(minutesUntilAlarm(23, 59, 0, 0), 1);
assert.equal(minutesUntilAlarm(7, 0, 7, 0), 0); // edge case: the alarm rings right now
assert.equal(minutesSinceMidnight(0, 0), 0);
assert.equal(minutesUntilAlarm(0, 0, 23, 59), 1439); // additional test: almost a whole day
console.log('Solution 49: all tests passed');
```

**Approach:** Converting both times into minutes since midnight turns the clock problem into subtraction. If the alarm is later today, `alarm - now` is positive and correct. If it is earlier, the difference is negative, and adding 1440 moves it to tomorrow. Adding 1440 always, then taking `% 1440`, covers both cases with one expression, because a positive difference gains an extra day that the remainder operator removes.

**Dry run:** the call `minutesUntilAlarm(22, 30, 6, 15)`.

| Step | What happens | `now` | `alarm` | Result |
|---|---|---|---|---|
| 1 | `minutesSinceMidnight(22, 30)` is `22 * 60 + 30` | 1350 | (none) | |
| 2 | `minutesSinceMidnight(6, 15)` is `6 * 60 + 15` | 1350 | 375 | |
| 3 | `alarm - now + 1440` is `375 - 1350 + 1440` | 1350 | 375 | 465 |
| 4 | `465 % 1440` is 465, which is returned | 1350 | 375 | 465 |

**Time complexity:** O(1). A few arithmetic steps and two small calls.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal times give `(0 + 1440) % 1440`, which is 0. The largest answer is 1439 (the alarm one minute **before** now).

**Additional test:** `minutesUntilAlarm(0, 0, 23, 59)` returns `1439` (also asserted in the code above).

### Solution 50: Card Number Check

```js
const assert = require('node:assert/strict');

function doubledDigitValue(digit) {
  const doubled = digit * 2;
  if (doubled > 9) {
    return doubled - 9;
  }
  return doubled;
}

function isValidCardNumber(cardNumber) {
  let remaining = cardNumber;
  let total = 0;
  let isDoubled = false; // the last digit is never doubled
  while (remaining > 0) {
    const digit = remaining % 10;
    if (isDoubled) {
      total = total + doubledDigitValue(digit);
    } else {
      total = total + digit;
    }
    isDoubled = !isDoubled; // alternate: plain, doubled, plain, ...
    remaining = Math.floor(remaining / 10);
  }
  return total % 10 === 0;
}

assert.equal(doubledDigitValue(7), 5);
assert.equal(doubledDigitValue(3), 6);
assert.equal(doubledDigitValue(0), 0); // edge case
assert.equal(isValidCardNumber(79927398713), true);
assert.equal(isValidCardNumber(79927398710), false);
assert.equal(isValidCardNumber(378282246310005), true);
assert.equal(isValidCardNumber(1234), false); // additional test
assert.equal(isValidCardNumber(18), true);
console.log('Solution 50: all tests passed');
```

**Approach:** `doubledDigitValue` is one small rule with one name: double, and subtract 9 if the result has two digits. The main function peels digits from the right, and the boolean `isDoubled` flips after every digit, so digits alternate between plain and doubled, starting with plain for the last one. The check digit at the end was chosen so that a valid number's total ends in 0.

**Dry run:** the call `isValidCardNumber(1234)`.

| Step | What happens | `remaining` | `digit` | `isDoubled` before | `total` |
|---|---|---|---|---|---|
| 1 | start | 1234 | (none) | `false` | 0 |
| 2 | digit 4, plain: `total = 0 + 4` | 123 | 4 | `false` | 4 |
| 3 | digit 3, doubled: `doubledDigitValue(3)` is 6 | 12 | 3 | `true` | 10 |
| 4 | digit 2, plain: `total = 10 + 2` | 1 | 2 | `false` | 12 |
| 5 | digit 1, doubled: `doubledDigitValue(1)` is 2 | 0 | 1 | `true` | 14 |
| 6 | the loop ends; `14 % 10 === 0` is false | 0 | | | `false` |

**Time complexity:** O(d), where d is the number of digits in `cardNumber`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single flipped digit changes the total, which is what the check detects. `doubledDigitValue(0)` is 0. Card numbers with leading zeros cannot be stored as numbers, which is why the constraints exclude them.

**Additional test:** `isValidCardNumber(1234)` returns `false` (also asserted in the code above).
