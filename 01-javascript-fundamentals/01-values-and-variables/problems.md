# Values, Literals, Expressions and Variables: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 0**
> **Prerequisites:** none, this is the first coding topic (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write number, string and boolean **literals** correctly, and explain why `7` and `'7'` are different values.
- Work out an **expression** with `+ - * /` and parentheses by hand, and write it in code.
- **Declare** variables with `const` and `let`, give a `let` box a new value, and choose between the two.
- Trace a short program in a **table** with one column per variable, including copies, updates and swaps.
- Tell `=` (store) from `===` and `!==` (ask).
- Read and fix the common beginner errors: `x is not defined`, `Assignment to constant variable.`, a missing `return`, and a few more.
- Choose **legal and readable names**, and replace unexplained "magic numbers" with named constants.
- Fill in the **practice template** (a function with a `TODO` body that ends in `return`) and check it with `assert.equal`.
- Use the first habits of algorithm thinking: swapping and rotating with a spare box, keeping a `previous` and a `current` value, and replacing repeated work with a formula.

## The concept in brief

A **value** is one piece of information: a number (`42`), a string (`'Maya'`) or a boolean (`true`). An **expression** is code that evaluates to a value (`price * quantity`). A **variable** is a labelled box that holds one value. You create it with `const` (a sealed box) or `let` (a box you may refill), store with `=`, and read it by writing its name. The computer runs lines from top to bottom, one at a time, and an assignment works out its **right side first**, then stores the answer. Copies are independent. `=` stores, `===` asks. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const name = value;      a sealed box: filled once, never replaced
let name = value;        a box whose value may be replaced later
name = newValue;         replace the value in an existing box (no let, no const)
a === b                  are they the same?  evaluates to true or false
a !== b                  are they different? evaluates to true or false
+  -  *  /  ( )          arithmetic; * and / before + and -, parentheses first
'text'  "text"           strings; + joins two strings
console.log(x, y)        show values in the terminal (does not hand anything back)
return value;            hand a value back from a function and finish
```

Naming rules: letters, digits, `_` and `$` only; no leading digit; no spaces or hyphens; no reserved words; capital letters matter. Style: camelCase, descriptive, `UPPER_SNAKE_CASE` for fixed facts such as `SECONDS_PER_MINUTE`.

**The practice template.** Every problem gives you a function that looks like this:

```js
function makeTotal(price, quantity) {
  // TODO: your code goes here
}
```

Think of it as a fill-in-the-blank box. **The part between the curly braces is where your code goes.** The names in the parentheses (`price`, `quantity`) are boxes that JavaScript fills in with the inputs, so you can use them like any other variable. `return` hands the answer back to whoever called the function and ends it. Functions get their own lesson later; for now just keep the first line exactly as given and write your lines inside the braces.

**Checking your work.** Save the function in a new file, add this line at the top, and write one `assert.equal` line per example from the problem:

```js
const assert = require('node:assert/strict');
```

```js
assert.equal(makeTotal(3, 4), 12);
```

If the two values match, nothing happens. If they differ, you get an `AssertionError` showing both values. `undefined !== 12` almost always means that a `return` is missing.

## Worked examples

### Worked Example 1: Fuel Cost for a Trip

**Restate the task.** A car drives a number of kilometres. It travels a known number of kilometres on each litre of fuel, and each litre costs a known price. Write `tripFuelCost` so that it returns what the trip's fuel costs.

**Inputs and output.**

- `distanceKm`: how far the car drives, in kilometres.
- `kmPerLiter`: how many kilometres one litre lasts (greater than 0).
- `pricePerLiter`: the cost of one litre.
- Output: the cost of the fuel for the whole trip, as a number.

**Solve it by hand first.** Take 100 km, 10 km per litre, 2 per litre.

1. How many litres does the trip use? `100 / 10 = 10` litres.
2. What do those litres cost? `10 * 2 = 20`.

So `tripFuelCost(100, 10, 2)` must give `20`. Notice that the answer needed **two steps**, and the result of step 1 was used in step 2. That is exactly what a named box is for.

**Plan in pseudocode.**

```text
litersUsed = distanceKm / kmPerLiter
cost       = litersUsed * pricePerLiter
return cost
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function tripFuelCost(distanceKm, kmPerLiter, pricePerLiter) {
  const litersUsed = distanceKm / kmPerLiter;
  const cost = litersUsed * pricePerLiter;
  return cost;
}

assert.equal(tripFuelCost(100, 10, 2), 20);
assert.equal(tripFuelCost(150, 10, 2), 30);
assert.equal(tripFuelCost(0, 10, 2), 0);
console.log('tripFuelCost works');
```

```output
tripFuelCost works
```

**Trace of the first call.**

| Step | Line | `distanceKm` | `kmPerLiter` | `pricePerLiter` | `litersUsed` | `cost` |
|---|---|---|---|---|---|---|
| 1 | call `tripFuelCost(100, 10, 2)` | 100 | 10 | 2 | (none) | (none) |
| 2 | `const litersUsed = distanceKm / kmPerLiter;` | 100 | 10 | 2 | 10 | (none) |
| 3 | `const cost = litersUsed * pricePerLiter;` | 100 | 10 | 2 | 10 | 20 |
| 4 | `return cost;` hands back 20 | 100 | 10 | 2 | 10 | 20 |

**Why this shape?** One long expression, `distanceKm / kmPerLiter * pricePerLiter`, gives the same answer. The two-box version gives each step a name (`litersUsed`), so a reader (and you, next month) can see what the middle number means.

### Worked Example 2: Celsius to Fahrenheit

**Restate the task.** A weather app stores temperatures in Celsius and needs Fahrenheit. The conversion rule is: multiply by 9, divide by 5, then add 32.

**Inputs and output.** Input: `celsius`, a number. Output: the same temperature in Fahrenheit.

**Solve it by hand first, and collect known answers to test with.** Water freezes at 0 Celsius, which is 32 Fahrenheit. Water boils at 100 Celsius, which is 212 Fahrenheit. And the two scales meet at -40 (both read -40). For 20 Celsius:

1. `20 * 9 = 180`
2. `180 / 5 = 36`
3. `36 + 32 = 68`

**The order matters.** Because `*` and `/` happen before `+`, the expression `celsius * 9 / 5 + 32` already does the steps in the right order. A tempting wrong version puts parentheses in the wrong place and gives a very different answer:

```js
const celsius = 20;
console.log('right:', celsius * 9 / 5 + 32);
console.log('wrong:', celsius * (9 / 5 + 32));
```

```output
right: 68
wrong: 676
```

**Plan in pseudocode.**

```text
scaled     = celsius * 9 / 5
fahrenheit = scaled + 32
return fahrenheit
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function celsiusToFahrenheit(celsius) {
  const scaled = celsius * 9 / 5;
  const fahrenheit = scaled + 32;
  return fahrenheit;
}

assert.equal(celsiusToFahrenheit(0), 32);
assert.equal(celsiusToFahrenheit(100), 212);
assert.equal(celsiusToFahrenheit(-40), -40);
assert.equal(celsiusToFahrenheit(20), 68);
console.log('celsiusToFahrenheit(20) is', celsiusToFahrenheit(20));
```

```output
celsiusToFahrenheit(20) is 68
```

**Trace of the call with 20.**

| Step | Line | `celsius` | `scaled` | `fahrenheit` |
|---|---|---|---|---|
| 1 | call `celsiusToFahrenheit(20)` | 20 | (none) | (none) |
| 2 | `const scaled = celsius * 9 / 5;` (20 * 9 = 180, then 180 / 5 = 36) | 20 | 36 | (none) |
| 3 | `const fahrenheit = scaled + 32;` (36 + 32 = 68) | 20 | 36 | 68 |
| 4 | `return fahrenheit;` hands back 68 | 20 | 36 | 68 |

**Testing habit to copy.** The three well-known pairs (0, 100, -40) were found **before** writing any code, so the tests do not depend on the code being right.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each. Later problems reuse the earlier ideas, so skipping ahead makes things harder than they need to be.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand** before you touch the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `const assert = require('node:assert/strict');` line at the top, and write one `assert.equal(...)` line for each example.
   - Write your code between the curly braces, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after you have a passing version (or an honest attempt) open the matching solution, compare it with yours, and read the trace table.
4. **Tick the Practice status boxes** as you go: one for "attempted" and one for "solved without hints".
5. **Three problems print instead of (or as well as) returning** (Problems 09, 42 and 50). For these, run your function and look at the terminal. The solutions check the printed text with a small helper called `captureLogs`. It uses ideas from later lessons, so treat it as a ready-made tool and do not worry about how it works yet.
6. **Decimals.** Some answers are decimals such as `2.5`. The examples only use numbers that a computer stores exactly (whole numbers, halves and quarters), so `assert.equal` will behave. The next lesson explains why some other decimals do not.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Hand Back a Number | Beginner | the template, `return`, a number literal |
| 2 | Hand Back Some Text | Beginner | a string literal and its quotes |
| 3 | Hand Back a Yes | Beginner | a boolean literal |
| 4 | Let the Computer Calculate | Beginner | an expression evaluates to a value |
| 5 | Use the Input | Beginner | a parameter is a box filled by the caller |
| 6 | Name the Box | Beginner | `const` declaration, then `return` |
| 7 | Join Two Pieces of Text | Beginner | joining strings with `+` |
| 8 | Change What the Box Holds | Beginner | `let` and reassignment |
| 9 | Show Me the Value | Beginner | `console.log` with two arguments (printing is not returning) |
| 10 | Ask a Yes or No Question | Beginner | `===` evaluates to a boolean |
| 11 | Parentheses Decide the Order | Beginner | order of operations and parentheses |
| 12 | Split the Bill | Beginner | `/` can give a decimal |
| 13 | Break It into Named Steps | Beginner | several `const` boxes feeding each other |
| 14 | Running Balance | Beginner | updating one `let` box several times |
| 15 | Remember the Previous Value | Beginner | copy a value before overwriting it |
| 16 | Not Equal | Beginner | `!==` |
| 17 | Grow a String Step by Step | Beginner | reassigning a string box |
| 18 | Fix the Typo | Beginner | reading `x is not defined` |
| 19 | Fix the Frozen Box | Beginner | reading `Assignment to constant variable.` |
| 20 | Fix the Missing Return | Beginner | `undefined` from a missing `return` |
| 21 | Swap Two Boxes | Basic | swapping with a spare box |
| 22 | Name Your Constants | Basic | named constants instead of magic numbers |
| 23 | Percent Off | Basic | percent as `* percent / 100` |
| 24 | Three Independent Copies | Basic | copies are independent, traced in a table |
| 25 | Fix the Equals Sign | Basic | `=` stores, `===` asks |
| 26 | Fix the Quotes | Basic | text versus a variable's contents |
| 27 | Fix the Lost Result | Basic | an expression's value must be stored or returned |
| 28 | Empty Text Is Still Text | Basic | the empty string versus a space |
| 29 | Legal Names Only | Basic | naming rules |
| 30 | Check the Change | Basic | comparing a computed value with `===` |
| 31 | Rotate Three Boxes | Intermediate | rotation with one spare box |
| 32 | Store It Once | Intermediate | not repeating a calculation |
| 33 | Right Triangle Check | Intermediate | an expression on each side of `===` |
| 34 | Order Changes the Answer | Intermediate | comparing two versions of a calculation |
| 35 | Sum Without Adding One by One | Intermediate | a formula replaces repeated adding |
| 36 | Nth Term of a Pattern | Intermediate | turning a pattern into a formula |
| 37 | Compound Growth by Hand | Intermediate | each update uses the latest value |
| 38 | Modernize and Rename | Intermediate | `var` to `const` and `let`, descriptive names |
| 39 | Percent Change | Intermediate | order of subtract, divide, multiply |
| 40 | Compare Ratios Exactly | Intermediate | cross-multiplication |
| 41 | Shuffle Puzzle | Medium | a sequence of swaps tracked in a table |
| 42 | Swap Without a Temp | Medium | swapping numbers with arithmetic, printing the result |
| 43 | Horner's Method | Medium | fewer operations by reusing a running value |
| 44 | Online Average | Medium | updating a summary from the old summary |
| 45 | Fibonacci by Hand | Medium | a sliding previous/current pair |
| 46 | Work Backwards | Medium | undoing steps in reverse order |
| 47 | Checkout Pipeline | Medium | one `let` box through several stages |
| 48 | Frame Area | Medium | outer minus inner, with parentheses |
| 49 | Weighted Final Grade | Medium | a weight and its complement |
| 50 | Receipt Printer | Medium | printing and returning in one function |

## Problems

### Problem 01: Hand Back a Number

- **Difficulty:** Beginner
- **Concepts:** the practice template, `return`, number literal
- **Problem description:** This is your first practice template. The function `getTheAnswer` has an empty body, so right now it hands back nothing. Fill it in so that it hands back the number `42`. A number written straight into the code is a number literal, and `return` hands a value back to whoever called the function.
- **Input:** none. The parentheses after the function name are empty.
- **Output:** the number `42` (a number, not the text `'42'`).
- **Constraints:** no inputs; hand back exactly one value.
- **Example:**

  ```text
  Input:  getTheAnswer()
  Output: 42
  Input:  getTheAnswer() + 1
  Output: 43
  ```

- **Explanation:** A call such as `getTheAnswer()` is an expression: it evaluates to whatever the function returns, so it behaves like the number 42 itself. That is why adding 1 gives 43.
- **Hints:**
  - **Hint 1:** Find the line that says TODO. Your line goes just below it, still between the curly braces.
  - **Hint 2:** The word that hands a value back to the caller is `return`.
  - **Hint 3:** The line has three parts: `return`, the number (no quotes), and a semicolon.
- **Starter code:**

  ```js
  function getTheAnswer() {
    // TODO: return the number 42
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Hand Back Some Text

- **Difficulty:** Beginner
- **Concepts:** string literal, quotes, `return`
- **Problem description:** Fill in `getGreeting` so that it hands back the text `Hello, world!`. Text is called a string, and a string literal is written inside quotes. The quotes only mark where the text starts and ends; they are not part of it. Every character between them counts: capital `H`, comma, one space, lowercase `world`, exclamation mark.
- **Input:** none.
- **Output:** the string `Hello, world!` (without the quote marks).
- **Constraints:** no inputs; capital letters, punctuation and the space all count.
- **Example:**

  ```text
  Input:  getGreeting()
  Output: Hello, world!
  Input:  getGreeting() === 'hello, world!'
  Output: false
  ```

- **Explanation:** The first call returns the text exactly as written. The second line compares it with a version that starts with a small `h`. Capital and small letters are different characters, so `===` says `false`.
- **Hints:**
  - **Hint 1:** Text must be wrapped in quotes, or JavaScript reads the words as variable names.
  - **Hint 2:** This course writes strings with single quotes, like `'text'`.
  - **Hint 3:** `return`, then the text in quotes, then a semicolon. Check the comma, the space and the exclamation mark one by one.
- **Starter code:**

  ```js
  function getGreeting() {
    // TODO: return the text Hello, world!
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Hand Back a Yes

- **Difficulty:** Beginner
- **Concepts:** boolean literal, `return`
- **Problem description:** A boolean has only two possible values, `true` and `false`. Fill in `isLampOn` so that it answers "is the lamp on?" with the boolean `true`. Booleans are written in lowercase with no quotes: with quotes it would be ordinary text.
- **Input:** none.
- **Output:** the boolean `true`.
- **Constraints:** no inputs; the answer is the boolean, not the text `'true'`.
- **Example:**

  ```text
  Input:  isLampOn()
  Output: true
  Input:  isLampOn() === 'true'
  Output: false
  ```

- **Explanation:** The first call returns the boolean `true`. The second compares it with the text `'true'`. They print alike, but a boolean and a piece of text are different kinds of value, so `===` says `false`.
- **Hints:**
  - **Hint 1:** There are only two boolean values. Which one means "yes"?
  - **Hint 2:** Type the word in lowercase and leave the quotes out.
  - **Hint 3:** `return`, then the boolean word, then a semicolon.
- **Starter code:**

  ```js
  function isLampOn() {
    // TODO: return the boolean true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Let the Computer Calculate

- **Difficulty:** Beginner
- **Concepts:** expression, `*`, returning an expression
- **Problem description:** There are 60 seconds in a minute and 60 minutes in an hour. Fill in `secondsInOneHour` so that it returns the seconds in one hour, but **write the calculation** instead of typing the answer yourself. `return` works an expression out first and then hands back the result. Writing `60 * 60` shows a reader where the number comes from; a bare `3600` does not.
- **Input:** none.
- **Output:** the number `3600`.
- **Constraints:** no inputs; use multiplication.
- **Example:**

  ```text
  Input:  secondsInOneHour()
  Output: 3600
  Input:  secondsInOneHour() / 60
  Output: 60
  ```

- **Explanation:** `60 * 60` evaluates to `3600`, so that is what the function hands back. Dividing 3600 by 60 gives the 60 minutes back, a handy check.
- **Hints:**
  - **Hint 1:** Work it out on paper first: seconds in a minute, minutes in an hour.
  - **Hint 2:** The multiplication symbol in JavaScript is `*`.
  - **Hint 3:** After `return`, write the two numbers with `*` between them. No variable is needed.
- **Starter code:**

  ```js
  function secondsInOneHour() {
    // TODO: return seconds per minute multiplied by minutes per hour
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Use the Input

- **Difficulty:** Beginner
- **Concepts:** parameter, expression, `*`
- **Problem description:** Until now the parentheses were empty. Now `doubleTheNumber` receives an input called `number`: a labelled box that JavaScript fills in with the value the caller supplies. Inside the braces you read it like any other variable. Return the input multiplied by 2.
- **Input:** `number`, any number (negative and decimal values included).
- **Output:** the input multiplied by 2.
- **Constraints:** the input is always a number.
- **Example:**

  ```text
  Input:  doubleTheNumber(4)
  Output: 8
  Input:  doubleTheNumber(2.5)
  Output: 5
  Input:  doubleTheNumber(0)
  Output: 0
  ```

- **Explanation:** For `doubleTheNumber(4)` JavaScript creates a box `number` holding `4`. The expression `number * 2` reads it and works out `4 * 2`, which is `8`.
- **Hints:**
  - **Hint 1:** The name `number` already exists inside the function. Use it like any variable.
  - **Hint 2:** Multiply that name by 2 with `*`.
  - **Hint 3:** `return`, the name of the input box, `* 2`, then a semicolon.
- **Starter code:**

  ```js
  function doubleTheNumber(number) {
    // TODO: return the input multiplied by 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Name the Box

- **Difficulty:** Beginner
- **Concepts:** `const`, declaring a variable, `return`
- **Problem description:** So far `return` handed back one expression. Now keep a result in a named box first. Inside `rectangleArea`, create a `const` box called `area` that holds `width * height`, then return the box. Naming the middle result makes code easier to read, and you will use this pattern in most later problems.
- **Input:** `width` and `height`, the lengths of two sides (they may be decimals).
- **Output:** the area, which is `width` times `height`.
- **Constraints:** `0 <= width <= 1000` and `0 <= height <= 1000`.
- **Example:**

  ```text
  Input:  rectangleArea(3, 4)
  Output: 12
  Input:  rectangleArea(0, 9)
  Output: 0
  ```

- **Explanation:** For `(3, 4)`, the line `const area = width * height;` stores 12 in the new box `area`. Then `return area;` reads the box and hands back 12.
- **Hints:**
  - **Hint 1:** A declaration has the shape `const name = expression;`.
  - **Hint 2:** Call the box `area`, and use the input names `width` and `height` in the expression.
  - **Hint 3:** Two lines: first declare `area` from the multiplication, then `return` the box.
- **Starter code:**

  ```js
  function rectangleArea(width, height) {
    // TODO: store width * height in a const box named area, then return the box
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Join Two Pieces of Text

- **Difficulty:** Beginner
- **Concepts:** joining strings with `+`, string literal, parameter
- **Problem description:** `+` between two strings joins them end to end. Write `makeGreeting` so that it returns the text `Hello, ` (with a space after the comma), then the name, then an exclamation mark. For `'Maya'` the result is `Hello, Maya!`.
- **Input:** `name`, a string (it may be empty).
- **Output:** the greeting as a string.
- **Constraints:** the input is always a string. Do not trim or change it.
- **Example:**

  ```text
  Input:  makeGreeting('Maya')
  Output: Hello, Maya!
  Input:  makeGreeting('')
  Output: Hello, !
  ```

- **Explanation:** Three pieces are joined left to right: `'Hello, '`, the contents of `name`, and `'!'`. The space lives inside the first piece. An empty name adds nothing, so the space is followed directly by the exclamation mark.
- **Hints:**
  - **Hint 1:** Split the answer into three pieces. Which ones are fixed text, and which one comes from the input?
  - **Hint 2:** Fixed text goes in quotes. The input is a variable, so it has **no** quotes.
  - **Hint 3:** `return` piece one `+` the input `+` piece three.
- **Starter code:**

  ```js
  function makeGreeting(name) {
    // TODO: return 'Hello, ' joined with name and then '!'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Change What the Box Holds

- **Difficulty:** Beginner
- **Concepts:** `let`, reassignment, using the old value
- **Problem description:** In a game, a character loses one life each time it is hit. Write `livesAfterHit` so that it returns the lives left after exactly one hit. Create a `let` box called `lives` that starts at `startingLives`, assign it a value that is one smaller, then return it. A `let` box can be refilled later; a `const` box cannot.
- **Input:** `startingLives`, a whole number.
- **Output:** the number of lives after one hit.
- **Constraints:** `1 <= startingLives <= 100`.
- **Example:**

  ```text
  Input:  livesAfterHit(3)
  Output: 2
  Input:  livesAfterHit(1)
  Output: 0
  ```

- **Explanation:** For `3`, `let lives = startingLives;` stores 3. Then `lives = lives - 1;` reads 3, works out 2, and stores it back in the same box. `return lives;` hands back 2.
- **Hints:**
  - **Hint 1:** The box will change after it is created. Which keyword allows that?
  - **Hint 2:** To replace the contents of an existing box, assign **without** `let`: `lives = ...`.
  - **Hint 3:** Three lines: declare `lives` with `let`, assign `lives` its old value minus 1, return `lives`.
- **Starter code:**

  ```js
  function livesAfterHit(startingLives) {
    // TODO: keep the lives in a let box, take one away, return the box
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Show Me the Value

- **Difficulty:** Beginner
- **Concepts:** `console.log`, two arguments, printing versus returning
- **Problem description:** This problem is about **printing**. Write `printTotal` so that it works out `price * quantity` and prints one line: the label `Total:` followed by the number. Use a single `console.log` with two arguments separated by a comma; it puts a space between them. Printing only shows a value on the screen, so this function does not need to return anything. Run it and look at the terminal.
- **Input:** `price` and `quantity`, both numbers.
- **Output:** prints exactly one line, `Total: ` followed by the product. Nothing is returned.
- **Constraints:** `0 <= price <= 1000` and `0 <= quantity <= 1000`.
- **Example:**

  ```text
  Call:    printTotal(3, 4)
  Prints:  Total: 12
  Call:    printTotal(2.5, 2)
  Prints:  Total: 5
  ```

- **Explanation:** `console.log('Total:', total)` prints its two arguments side by side with one space between them, so the text `Total:` and the number 12 appear as `Total: 12`.
- **Hints:**
  - **Hint 1:** First work out the total and keep it in a `const` box.
  - **Hint 2:** The label is a string, so it needs quotes. The total is a variable, so it does not.
  - **Hint 3:** `console.log(label, theBox);` with a comma between the two things.
- **Starter code:**

  ```js
  function printTotal(price, quantity) {
    // TODO: work out the total, then print the label Total: and the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Ask a Yes or No Question

- **Difficulty:** Beginner
- **Concepts:** `===`, boolean result
- **Problem description:** Write `isSameAnswer` so that it returns `true` when the two inputs are exactly the same value, and `false` otherwise. The symbol `===` asks that question, and its answer is already a boolean, so you can return the whole expression.
- **Input:** `first` and `second`, two numbers or two strings (never one of each).
- **Output:** `true` or `false`.
- **Constraints:** both inputs are the same kind of value.
- **Example:**

  ```text
  Input:  isSameAnswer(5, 5)
  Output: true
  Input:  isSameAnswer(5, 6)
  Output: false
  Input:  isSameAnswer('cat', 'Cat')
  Output: false
  ```

- **Explanation:** `5 === 5` evaluates to `true` and `5 === 6` to `false`. For text, every character must match, and `c` and `C` are different characters.
- **Hints:**
  - **Hint 1:** One symbol asks "are these the same?" and another stores a value. Which is which?
  - **Hint 2:** Use three equals signs, and remember that an expression can follow `return`.
  - **Hint 3:** `return`, the first input, `===`, the second input, a semicolon.
- **Starter code:**

  ```js
  function isSameAnswer(first, second) {
    // TODO: return whether first and second are exactly the same value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Parentheses Decide the Order

- **Difficulty:** Beginner
- **Concepts:** order of operations, parentheses
- **Problem description:** The average of two numbers is their sum divided by 2. Write `averageOfTwo` to return it. Be careful: `first + second / 2` does the division **first**, so it only halves `second` and gives a wrong answer. Use parentheses to make the addition happen first.
- **Input:** `first` and `second`, two numbers.
- **Output:** their average.
- **Constraints:** the inputs are whole numbers (negative values allowed).
- **Example:**

  ```text
  Input:  averageOfTwo(4, 6)
  Output: 5
  Input:  averageOfTwo(3, 4)
  Output: 3.5
  ```

- **Explanation:** Without parentheses, `4 + 6 / 2` is `4 + 3`, which is 7. With them, `(4 + 6) / 2` is `10 / 2`, which is 5. Parentheses are always worked out first.
- **Hints:**
  - **Hint 1:** Try the wrong version by hand with `4` and `6`. What do you get, and why?
  - **Hint 2:** Anything inside parentheses is worked out before the operators outside.
  - **Hint 3:** `return`, an opening parenthesis, the two inputs added, a closing parenthesis, then `/ 2`.
- **Starter code:**

  ```js
  function averageOfTwo(first, second) {
    // TODO: return the sum of first and second, divided by 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Split the Bill

- **Difficulty:** Beginner
- **Concepts:** `/`, decimal results
- **Problem description:** Friends share a restaurant bill equally. Write `costPerPerson` so that it returns what each person pays. Division with `/` can give a decimal, so do not round anything: `10 / 4` is simply `2.5`.
- **Input:** `totalCost`, the whole bill, and `peopleCount`, the number of people sharing it.
- **Output:** the amount one person pays.
- **Constraints:** `peopleCount >= 1`. The tests only use bills that split into whole numbers, halves or quarters.
- **Example:**

  ```text
  Input:  costPerPerson(100, 4)
  Output: 25
  Input:  costPerPerson(10, 4)
  Output: 2.5
  ```

- **Explanation:** Sharing equally means dividing the whole by the number of shares. `100 / 4` is 25 and `10 / 4` is 2.5.
- **Hints:**
  - **Hint 1:** If 4 people share 100, how do you work out one share on paper?
  - **Hint 2:** The division symbol is `/`.
  - **Hint 3:** `return`, the bill, `/`, the number of people.
- **Starter code:**

  ```js
  function costPerPerson(totalCost, peopleCount) {
    // TODO: return the total cost divided by the number of people
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Break It into Named Steps

- **Difficulty:** Beginner
- **Concepts:** several `const` boxes, naming intermediate results
- **Problem description:** A cinema sells adult and child tickets at different prices. Write `ticketTotal` using **two named steps**: store the adult tickets' cost in a `const` box `adultCost`, the child tickets' cost in a `const` box `childCost`, then return their sum. Named steps let a reader see what each middle number means, and a wrong answer is easier to track down.
- **Input:** `adultPrice`, `childPrice`, `adultCount`, `childCount`.
- **Output:** the total cost of all tickets.
- **Constraints:** all inputs are numbers that are zero or more.
- **Example:**

  ```text
  Input:  ticketTotal(20, 10, 2, 3)
  Output: 70
  Input:  ticketTotal(12, 8, 0, 0)
  Output: 0
  ```

- **Explanation:** For `(20, 10, 2, 3)`, `adultCost` is `20 * 2 = 40` and `childCost` is `10 * 3 = 30`. Their sum is 70.
- **Hints:**
  - **Hint 1:** Write the two sub-answers on paper before the total.
  - **Hint 2:** Each sub-answer is a price multiplied by a count.
  - **Hint 3:** Declare `adultCost`, declare `childCost`, then `return` the two boxes added together.
- **Starter code:**

  ```js
  function ticketTotal(adultPrice, childPrice, adultCount, childCount) {
    // TODO: store the adult cost and the child cost in two const boxes, then return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Running Balance

- **Difficulty:** Beginner
- **Concepts:** one `let` box updated several times
- **Problem description:** A bank balance changes step by step. Write `balanceAfterTransactions` using **one** `let` box named `balance`. Start it at `startingBalance`, add the deposit, subtract the withdrawal (each is its own assignment), and return the box. The withdrawal may be bigger than the money available, so the answer can be negative.
- **Input:** `startingBalance`, `deposit` and `withdrawal`, all numbers.
- **Output:** the balance after the deposit and then the withdrawal.
- **Constraints:** `deposit >= 0` and `withdrawal >= 0`.
- **Example:**

  ```text
  Input:  balanceAfterTransactions(100, 50, 30)
  Output: 120
  Input:  balanceAfterTransactions(10, 0, 25)
  Output: -15
  ```

- **Explanation:** The box holds 100, then 150 after the deposit, then 120 after the withdrawal. In the second example it holds 10, then 10, then -15.
- **Hints:**
  - **Hint 1:** Make a small table with one column, `balance`, and one row per line of code.
  - **Hint 2:** Each update reads the old value of `balance` and stores a new one: `balance = balance + ...`.
  - **Hint 3:** Declare `balance` with `let`, add the deposit, subtract the withdrawal, return.
- **Starter code:**

  ```js
  function balanceAfterTransactions(startingBalance, deposit, withdrawal) {
    // TODO: keep the balance in one let box, add the deposit, subtract the withdrawal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Remember the Previous Value

- **Difficulty:** Beginner
- **Concepts:** copy before overwriting, `let`
- **Problem description:** A sensor keeps its newest reading in a `let` box named `currentReading`. When a new reading arrives, that box is overwritten, so the old value would be lost unless you copy it into a box named `previousReading` **first**. Write `changeSinceLastReading` so that it returns how much the reading changed: the new reading minus the previous one. Copy first, overwrite second.
- **Input:** `startingReading`, the reading in the box now, and `arrivingReading`, the new reading.
- **Output:** the arriving reading minus the starting reading.
- **Constraints:** both inputs are numbers (negative allowed).
- **Example:**

  ```text
  Input:  changeSinceLastReading(20, 23)
  Output: 3
  Input:  changeSinceLastReading(20, 15)
  Output: -5
  ```

- **Explanation:** `currentReading` starts at 20 and is copied into `previousReading`. Then it is overwritten with 23, and `23 - 20` is 3. The copy kept the old value safe.
- **Hints:**
  - **Hint 1:** Imagine overwriting first. What would `previousReading` receive?
  - **Hint 2:** Order of lines: fill `currentReading`, copy it, overwrite it, subtract.
  - **Hint 3:** `let currentReading`, then `previousReading` from `currentReading`, then assign the arriving reading, then return the difference.
- **Starter code:**

  ```js
  function changeSinceLastReading(startingReading, arrivingReading) {
    // TODO: copy the current reading into previousReading before you overwrite it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Not Equal

- **Difficulty:** Beginner
- **Concepts:** `!==`, boolean result, strings
- **Problem description:** A profile page needs to know whether a user has changed their name. Write `hasNameChanged` so that it returns `true` when the two names are different and `false` when they are the same. The symbol `!==` asks the opposite question of `===`: "are these different?"
- **Input:** `oldName` and `newName`, two strings.
- **Output:** `true` if the names differ in any way, otherwise `false`.
- **Constraints:** the inputs are strings (possibly empty). Capital letters count.
- **Example:**

  ```text
  Input:  hasNameChanged('Ana', 'Ana')
  Output: false
  Input:  hasNameChanged('Ana', 'ana')
  Output: true
  ```

- **Explanation:** Identical text is not different, so `'Ana' !== 'Ana'` is `false`. A capital `A` and a small `a` are different characters, so `'Ana' !== 'ana'` is `true`.
- **Hints:**
  - **Hint 1:** You want the opposite of "are they the same?".
  - **Hint 2:** The "not the same" symbol is `!==`.
  - **Hint 3:** `return`, the old name, `!==`, the new name.
- **Starter code:**

  ```js
  function hasNameChanged(oldName, newName) {
    // TODO: return whether oldName and newName are different
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Grow a String Step by Step

- **Difficulty:** Beginner
- **Concepts:** `let` with a string, reassigning with `+`
- **Problem description:** Build a full name such as `Ada L. Byron` inside a `let` box named `fullName`. Start with the first name, then **add one piece at a time**, each as its own assignment of the form `fullName = fullName + ...`: a space, the middle initial, a full stop and a space, and finally the last name. Then return the box.
- **Input:** `firstName`, `middleInitial` (one letter, no full stop) and `lastName`, all strings.
- **Output:** the string `firstName`, a space, `middleInitial`, a full stop, a space, `lastName`.
- **Constraints:** all three inputs are non-empty strings.
- **Example:**

  ```text
  Input:  buildFullName('Ada', 'L', 'Byron')
  Output: Ada L. Byron
  Input:  buildFullName('Grace', 'B', 'Hopper')
  Output: Grace B. Hopper
  ```

- **Explanation:** The box grows: `Ada`, then `Ada ` (with a space), then `Ada L`, then `Ada L. `, then `Ada L. Byron`. Each assignment reads the old text and stores a longer one.
- **Hints:**
  - **Hint 1:** Write the finished name and underline which part comes from an input and which is fixed text.
  - **Hint 2:** Fixed pieces such as `' '` and `'. '` go in quotes. The inputs do not.
  - **Hint 3:** Declare `fullName` from `firstName`, then write four small assignments (space, initial, full stop and space, last name), then return.
- **Starter code:**

  ```js
  function buildFullName(firstName, middleInitial, lastName) {
    // TODO: start fullName at firstName and add one piece per assignment
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Fix the Typo

- **Difficulty:** Beginner
- **Concepts:** `x is not defined`, reading an error message
- **Problem description:** This function should return a price plus a tax amount. When you run it, Node stops with `ReferenceError: totl is not defined`. Read the message, find the line it points at, and fix the code. A `ReferenceError` means the program used a name that has no box.
- **Input:** `price` and `taxAmount`, two numbers.
- **Output:** the price plus the tax amount.
- **Constraints:** the inputs are numbers that are zero or more.
- **Example:**

  ```text
  Input:  priceWithTax(50, 4)
  Output: 54
  Input:  priceWithTax(0, 0)
  Output: 0
  ```

- **Explanation:** The first line of the body creates a box named `total`. The `return` line asks for `totl`, which was never created, so JavaScript stops. After the fix the function hands back `50 + 4`, which is 54.
- **Hints:**
  - **Hint 1:** Read the error message: which name does it say is not defined?
  - **Hint 2:** Find where that name is used, and compare it letter by letter with the box that was created.
  - **Hint 3:** Change the `return` line so that it uses the exact name of the box declared one line above.
- **Starter code:**

  ```js
  function priceWithTax(price, taxAmount) {
    const total = price + taxAmount;
    return totl; // TODO: fix the bug on this line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Frozen Box

- **Difficulty:** Beginner
- **Concepts:** `Assignment to constant variable.`, `const` versus `let`
- **Problem description:** This function should return a score after a penalty has been taken off. Running it stops with `TypeError: Assignment to constant variable.` The box `score` was sealed with `const`, and the next line tried to put a new value in. Change the code so that it works.
- **Input:** `startScore` and `penalty`, two numbers.
- **Output:** `startScore` minus `penalty`.
- **Constraints:** `penalty <= startScore`, both numbers are zero or more.
- **Example:**

  ```text
  Input:  scoreAfterPenalty(50, 5)
  Output: 45
  Input:  scoreAfterPenalty(7, 0)
  Output: 7
  ```

- **Explanation:** The box `score` starts at 50 and must be replaced by 45, so it must be a box that allows replacement. Only `let` allows that.
- **Hints:**
  - **Hint 1:** Which line is the error pointing at, and what does that line try to do to the box?
  - **Hint 2:** Does the box ever need a different value after it is created?
  - **Hint 3:** Change the keyword in the line that creates the box.
- **Starter code:**

  ```js
  function scoreAfterPenalty(startScore, penalty) {
    const score = startScore; // TODO: this box is sealed, but the next line changes it
    score = score - penalty;
    return score;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Missing Return

- **Difficulty:** Beginner
- **Concepts:** `return` versus `console.log`, `undefined`
- **Problem description:** `halfOfNumber` prints the half of a number, but the check `assert.equal(halfOfNumber(10), 5)` fails with `undefined !== 5`. The answer reaches the screen but never reaches the code that asked for it, because the function has no `return`. Make it hand the half back. You may delete the `console.log` line.
- **Input:** `number`, any number.
- **Output:** half of the input.
- **Constraints:** none beyond the input being a number.
- **Example:**

  ```text
  Input:  halfOfNumber(10)
  Output: 5
  Input:  halfOfNumber(7)
  Output: 3.5
  ```

- **Explanation:** The body already works out the half correctly. The only missing part is `return half;`. Without it, the call evaluates to `undefined`, the special value for "nothing was handed back".
- **Hints:**
  - **Hint 1:** What does the check receive from the call: the number or `undefined`?
  - **Hint 2:** Printing shows a value to a human; another word hands it to the code.
  - **Hint 3:** Add a `return` line for the box that holds the half, after it is worked out.
- **Starter code:**

  ```js
  function halfOfNumber(number) {
    const half = number / 2;
    console.log(half); // TODO: this prints the answer, but it must be handed back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Swap Two Boxes

- **Difficulty:** Basic
- **Concepts:** swapping with a spare box, reassigning inputs
- **Problem description:** Write `swapAndJoin` so that it swaps the contents of `first` and `second`, and then returns the two texts joined with one space between them, **new** `first` followed by **new** `second`. The inputs are ordinary boxes, so you may assign new values to them. Use a spare `const` box to hold one value while the swap happens. Two assignments alone are not enough.
- **Input:** `first` and `second`, two strings.
- **Output:** one string: the swapped `first`, a space, the swapped `second`.
- **Constraints:** the inputs are strings (they may be equal).
- **Example:**

  ```text
  Input:  swapAndJoin('left', 'right')
  Output: right left
  Input:  swapAndJoin('a', 'a')
  Output: a a
  ```

- **Explanation:** After the swap `first` holds `'right'` and `second` holds `'left'`, so joining them gives `right left`. Equal inputs swap into themselves.
- **Hints:**
  - **Hint 1:** If you copy `second` into `first` straight away, what happens to the old `first`?
  - **Hint 2:** Save one of the values in a spare box before overwriting it.
  - **Hint 3:** Save `first`, put `second` into `first`, put the saved value into `second`, then join.
- **Starter code:**

  ```js
  function swapAndJoin(first, second) {
    // TODO: swap first and second using a spare box, then return them joined by a space
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Name Your Constants

- **Difficulty:** Basic
- **Concepts:** named constants, `UPPER_SNAKE_CASE`, magic numbers
- **Problem description:** A bare `24` or `60` inside a formula is a "magic number": a reader has to guess what it means. Write `daysToMinutes` so that the facts are named. Create two `const` boxes with `UPPER_SNAKE_CASE` names, `HOURS_PER_DAY` (24) and `MINUTES_PER_HOUR` (60), and use them to convert a number of days into minutes.
- **Input:** `days`, a number (it may be a half day).
- **Output:** the number of minutes in that many days.
- **Constraints:** `0 <= days <= 1000`, and `days` is a whole number or ends in `.5`.
- **Example:**

  ```text
  Input:  daysToMinutes(1)
  Output: 1440
  Input:  daysToMinutes(0.5)
  Output: 720
  ```

- **Explanation:** One day has 24 hours and each hour has 60 minutes, so `1 * 24 * 60` is 1440. Half a day is half of that, 720.
- **Hints:**
  - **Hint 1:** How many hours are in a day, and how many minutes are in an hour?
  - **Hint 2:** Declare one `const` box for each fact, with a name that says what it is.
  - **Hint 3:** `return` the input multiplied by the first box and then by the second.
- **Starter code:**

  ```js
  function daysToMinutes(days) {
    // TODO: use named constants HOURS_PER_DAY and MINUTES_PER_HOUR, then return the minutes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Percent Off

- **Difficulty:** Basic
- **Concepts:** percent as `* percent / 100`, naming a middle result
- **Problem description:** A shop takes a percentage off its prices. "Percent" means "out of 100", so 25 percent of a price is `price * 25 / 100`. Write `salePrice` so that it works out the discount in a `const` box named `discount`, then returns the original price minus the discount.
- **Input:** `originalPrice`, a number, and `percentOff`, a number from 0 to 100.
- **Output:** the price after the discount.
- **Constraints:** `0 <= percentOff <= 100`. The tests use values that give exact answers.
- **Example:**

  ```text
  Input:  salePrice(80, 25)
  Output: 60
  Input:  salePrice(50, 0)
  Output: 50
  ```

- **Explanation:** For `(80, 25)`: `80 * 25` is 2000, divided by 100 is 20, so `discount` is 20. Then `80 - 20` is 60. With 0 percent the discount is 0 and the price is unchanged.
- **Hints:**
  - **Hint 1:** Work 25 percent of 80 out on paper: which two numbers do you multiply, and what do you divide by?
  - **Hint 2:** `*` and `/` are worked out left to right, so `price * percent / 100` already does what you need.
  - **Hint 3:** Declare `discount`, then `return` the original price minus `discount`.
- **Starter code:**

  ```js
  function salePrice(originalPrice, percentOff) {
    // TODO: store the discount in a const box, then return the price minus the discount
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Three Independent Copies

- **Difficulty:** Basic
- **Concepts:** copies are independent, trace table
- **Problem description:** Write `sumOfThreeCopies` so that it carries out these steps in order and then returns `a + b + c`. (1) Create `a` holding `start`. (2) Create `b` holding a copy of `a`. (3) Create `c` holding a copy of `b`. (4) Add 1 to `a`. (5) Add 2 to `b`. (6) Add 3 to `c`. **Before you code**, predict the answer for `start = 10` with a table that has one column each for `a`, `b` and `c`, then check your prediction against the example.
- **Input:** `start`, a whole number (negative allowed).
- **Output:** the sum of the three boxes after step 6.
- **Constraints:** `-1000 <= start <= 1000`.
- **Example:**

  ```text
  Input:  sumOfThreeCopies(10)
  Output: 36
  Input:  sumOfThreeCopies(-6)
  Output: -12
  ```

- **Explanation:** Each box got its own copy of 10, so a change to one does not touch the others. They end at `11`, `12` and `13`, and `11 + 12 + 13` is 36.
- **Hints:**
  - **Hint 1:** After step 3, how many separate boxes hold the number 10?
  - **Hint 2:** Each later step changes exactly one box. Use `let` for boxes that change.
  - **Hint 3:** Write the six steps as six lines, in order, then the `return`.
- **Starter code:**

  ```js
  function sumOfThreeCopies(start) {
    // TODO: follow the six steps, then return a + b + c
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Fix the Equals Sign

- **Difficulty:** Basic
- **Concepts:** `=` versus `===`, assignment is an expression
- **Problem description:** `isSameLength` should return `true` when two lengths are equal and `false` otherwise. Instead it hands back a number, so the check `assert.equal(isSameLength(5, 5), true)` fails with `5 !== true`. The program has no error message at all, which makes this kind of bug sneaky. Find the wrong symbol and fix it.
- **Input:** `lengthA` and `lengthB`, two numbers.
- **Output:** `true` if they are equal, otherwise `false`.
- **Constraints:** both inputs are numbers.
- **Example:**

  ```text
  Input:  isSameLength(5, 5)
  Output: true
  Input:  isSameLength(5, 6)
  Output: false
  ```

- **Explanation:** A single `=` stores `lengthB` in `lengthA`, and the whole expression evaluates to the value stored (5 or 6). It never asks a question. The question symbol has three equals signs.
- **Hints:**
  - **Hint 1:** What does the function hand back for `(5, 6)`: a boolean, or a number?
  - **Hint 2:** One symbol stores a value; another asks if two values are the same.
  - **Hint 3:** Replace the symbol on the `return` line with the one that asks.
- **Starter code:**

  ```js
  function isSameLength(lengthA, lengthB) {
    return lengthA = lengthB; // TODO: this stores a value instead of asking a question
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Fix the Quotes

- **Difficulty:** Basic
- **Concepts:** text versus a variable's contents, quotes
- **Problem description:** `welcomeMessage` should greet each user by name, for example `Welcome, Maya!`. Instead it welcomes every user as `Welcome, userName!`. There is no error message, only wrong text. Quotes turn whatever is between them into plain text, so one piece of the `return` line is being treated as text when it should be read from a box. Find it and fix it.
- **Input:** `userName`, a string (it may be empty).
- **Output:** `Welcome, `, then the user's name, then `!`.
- **Constraints:** the input is always a string.
- **Example:**

  ```text
  Input:  welcomeMessage('Maya')
  Output: Welcome, Maya!
  Input:  welcomeMessage('')
  Output: Welcome, !
  ```

- **Explanation:** `'userName'` in quotes is the eight characters u-s-e-r-N-a-m-e, so the buggy version always prints them. Without quotes, `userName` is the box that holds the caller's text.
- **Hints:**
  - **Hint 1:** Call the buggy function with `'Maya'` and read what comes back.
  - **Hint 2:** Which piece of the line should be fixed text, and which should be the contents of a box?
  - **Hint 3:** Remove the quotes around the piece that names the box.
- **Starter code:**

  ```js
  function welcomeMessage(userName) {
    return 'Welcome, ' + 'userName' + '!'; // TODO: one piece is text but should be a box
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fix the Lost Result

- **Difficulty:** Basic
- **Concepts:** an expression's value is lost unless stored or returned
- **Problem description:** `priceWithShipping` should return the price plus the shipping cost, but it returns only the price. The line `price + shipping;` is a perfectly valid expression: the computer works it out, and then nothing keeps the answer, so it vanishes. An expression's value is only useful if you store it in a box, return it, or print it. Fix the function.
- **Input:** `price` and `shipping`, two numbers.
- **Output:** `price` plus `shipping`.
- **Constraints:** both inputs are numbers that are zero or more.
- **Example:**

  ```text
  Input:  priceWithShipping(30, 5)
  Output: 35
  Input:  priceWithShipping(12.5, 2.5)
  Output: 15
  ```

- **Explanation:** In the buggy version, `price + shipping` is evaluated to 35 and immediately forgotten. The next line returns the untouched `price`, 30.
- **Hints:**
  - **Hint 1:** What does the buggy function return for `(30, 5)`? Which line decides that?
  - **Hint 2:** Where does the value of `price + shipping` go after it is worked out?
  - **Hint 3:** Store the sum in a `const` box and return the box, or return the expression directly.
- **Starter code:**

  ```js
  function priceWithShipping(price, shipping) {
    price + shipping; // TODO: this answer is worked out and then thrown away
    return price;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Empty Text Is Still Text

- **Difficulty:** Basic
- **Concepts:** the empty string, `===`
- **Problem description:** A sign-up form must know whether a name field is empty. Write `isEmptyText` so that it returns `true` only when the text has no characters at all. The empty string is written as two quotes with nothing between them: `''`. A single space `' '` is a real character, so a field containing only a space is **not** empty.
- **Input:** `text`, a string.
- **Output:** `true` for the empty string, otherwise `false`.
- **Constraints:** the input is always a string.
- **Example:**

  ```text
  Input:  isEmptyText('')
  Output: true
  Input:  isEmptyText(' ')
  Output: false
  ```

- **Explanation:** `'' === ''` is `true`. A single space is one character, so `' ' === ''` is `false`, as is `'a' === ''`.
- **Hints:**
  - **Hint 1:** What does the empty string look like when written as a literal?
  - **Hint 2:** Ask whether the input is the same as that literal.
  - **Hint 3:** `return`, the input, `===`, then two quote marks with nothing between them.
- **Starter code:**

  ```js
  function isEmptyText(text) {
    // TODO: return whether text is the empty string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Legal Names Only

- **Difficulty:** Basic
- **Concepts:** naming rules, camelCase
- **Problem description:** The program below was typed in a hurry, and JavaScript refuses to run it: `SyntaxError: Unexpected identifier 'price'`. Three of its names break the naming rules (a space, a hyphen, and a leading digit). It is shown in a `text` block because it cannot run. Write the working version in the starter below. The starter already shows how the two **inputs** were fixed; you fix the box inside the body, using a legal camelCase name. The function must return the sum of the two prices.

  ```text
  function priceForTwo(first price, 2nd-price) {
    const total-price = first price + 2nd-price;
    return total-price;
  }
  ```

- **Input:** `firstPrice` and `secondPrice`, two numbers.
- **Output:** the two prices added together.
- **Constraints:** both inputs are numbers that are zero or more.
- **Example:**

  ```text
  Input:  priceForTwo(3, 4)
  Output: 7
  Input:  priceForTwo(2.5, 2.5)
  Output: 5
  ```

- **Explanation:** `first price` has a space, `2nd-price` starts with a digit and has a hyphen, and `total-price` has a hyphen (JavaScript would read it as "total minus price"). camelCase names such as `firstPrice` and `totalPrice` follow every rule.
- **Hints:**
  - **Hint 1:** List the characters a name may contain. Which ones are in the broken names?
  - **Hint 2:** camelCase joins words without spaces and capitalises each new word: `firstPrice`.
  - **Hint 3:** Declare `const totalPrice` as the sum of the two inputs, then `return totalPrice;`.
- **Starter code:**

  ```js
  function priceForTwo(firstPrice, secondPrice) {
    // TODO: store the sum in a const box with a legal name, then return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Check the Change

- **Difficulty:** Basic
- **Concepts:** comparing a computed value with `===`
- **Problem description:** A cashier's helper must check that the change given back is right. The change is correct when `paid - price` equals `change`. Write `isChangeCorrect` so that it returns `true` or `false`. The comparison `===` is worked out **after** the arithmetic on both sides, so `paid - price === change` first subtracts and then compares.
- **Input:** `price`, `paid` and `change`, three numbers.
- **Output:** `true` if the change is right, otherwise `false`.
- **Constraints:** all inputs are whole numbers and `paid >= price`.
- **Example:**

  ```text
  Input:  isChangeCorrect(7, 10, 3)
  Output: true
  Input:  isChangeCorrect(7, 10, 4)
  Output: false
  ```

- **Explanation:** `10 - 7` is 3, and 3 is the change given, so the check passes. For a change of 4 the question `3 === 4` is `false`.
- **Hints:**
  - **Hint 1:** How much change should the customer get? Work it out first.
  - **Hint 2:** An expression can sit on either side of `===`.
  - **Hint 3:** `return`, the amount paid minus the price, `===`, the change given.
- **Starter code:**

  ```js
  function isChangeCorrect(price, paid, change) {
    // TODO: return whether paid minus price equals the change given
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Rotate Three Boxes

- **Difficulty:** Intermediate
- **Concepts:** rotating values with one spare box, order of assignments
- **Problem description:** Rotate the contents of three boxes one place to the left: `first` receives the old `second`, `second` receives the old `third`, and `third` receives the old `first`. One spare box is enough. When the rotation is done, return the three values joined with single spaces, in the order `first`, `second`, `third`.
- **Input:** `first`, `second` and `third`, three strings.
- **Output:** one string: the rotated values separated by single spaces.
- **Constraints:** the inputs are strings (some may be equal).
- **Example:**

  ```text
  Input:  rotateAndJoin('A', 'B', 'C')
  Output: B C A
  Input:  rotateAndJoin('x', 'x', 'y')
  Output: x y x
  ```

- **Explanation:** After the rotation `first` holds `'B'`, `second` holds `'C'` and `third` holds `'A'`. In the second example the values are `x`, `y`, `x` after the left rotation.
- **Hints:**
  - **Hint 1:** The first assignment overwrites one box. Whose value is lost if you do not save it?
  - **Hint 2:** Save the old `first` in a spare box, then fill each box from the one to its right.
  - **Hint 3:** spare = first; first = second; second = third; third = spare; then join with `' '` between.
- **Starter code:**

  ```js
  function rotateAndJoin(first, second, third) {
    // TODO: rotate the three values one place to the left, then return them joined by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Store It Once

- **Difficulty:** Intermediate
- **Concepts:** not repeating a calculation, naming a middle result
- **Problem description:** The starter code returns the total price including tax, and its answer is right, but it works out `price * quantity` **twice**. Rewrite it so that the product is worked out once, stored in a `const` box named `subtotal`, and reused: first the tax (`subtotal * taxRate`), then the total (`subtotal + tax`). The tax rate is a fraction: `0.25` means 25 percent.
- **Input:** `price`, `quantity` and `taxRate`, three numbers.
- **Output:** the subtotal plus the tax on it.
- **Constraints:** all inputs are zero or more. The tests use tax rates such as `0`, `0.25` and `0.5`.
- **Example:**

  ```text
  Input:  totalWithTaxOnce(10, 4, 0.25)
  Output: 50
  Input:  totalWithTaxOnce(100, 1, 0)
  Output: 100
  ```

- **Explanation:** The subtotal is `10 * 4 = 40`, the tax is `40 * 0.25 = 10`, and `40 + 10` is 50. The starter does three multiplications; the improved version does two.
- **Hints:**
  - **Hint 1:** Find the part of the expression that appears twice.
  - **Hint 2:** Give that part a name by storing it in a `const` box, then use the name wherever it appeared.
  - **Hint 3:** `subtotal`, then `tax` from the subtotal, then `return` the subtotal plus the tax.
- **Starter code:**

  ```js
  function totalWithTaxOnce(price, quantity, taxRate) {
    // This works but repeats price * quantity.
    // TODO: store price * quantity in a const box named subtotal, then reuse it
    return price * quantity + price * quantity * taxRate;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Right Triangle Check

- **Difficulty:** Intermediate
- **Concepts:** an expression on each side of `===`
- **Problem description:** A triangle has a right angle exactly when the squares of the two short sides add up to the square of the longest side (Pythagoras). Write `isRightTriangle` so that it returns `true` or `false`. A square is a number multiplied by itself, so `3` squared is `3 * 3`. Both sides of `===` may be whole calculations.
- **Input:** `sideA` and `sideB`, the two shorter sides, and `longestSide`.
- **Output:** `true` if `sideA * sideA + sideB * sideB` equals `longestSide * longestSide`, otherwise `false`.
- **Constraints:** all inputs are positive whole numbers, and `longestSide` really is the longest.
- **Example:**

  ```text
  Input:  isRightTriangle(3, 4, 5)
  Output: true
  Input:  isRightTriangle(2, 3, 4)
  Output: false
  ```

- **Explanation:** For `(3, 4, 5)`: `9 + 16` is 25 and `5 * 5` is 25, so the two sides match. For `(2, 3, 4)`: `4 + 9` is 13 but `4 * 4` is 16, so they do not.
- **Hints:**
  - **Hint 1:** Work the example out on paper: what is the left side, and what is the right side?
  - **Hint 2:** Multiplication and addition are worked out before `===`, so no parentheses are needed.
  - **Hint 3:** `return`, the two squares added, `===`, the square of the longest side.
- **Starter code:**

  ```js
  function isRightTriangle(sideA, sideB, longestSide) {
    // TODO: return whether the squares of the short sides add up to the square of the longest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Order Changes the Answer

- **Difficulty:** Intermediate
- **Concepts:** comparing two versions of a calculation, naming both results
- **Problem description:** A shop wonders whether the order of two steps matters. **Version A:** halve the price first, then add a flat fee. **Version B:** add the fee first, then halve the total. Work out both versions in two named `const` boxes, `halveThenAddFee` and `addFeeThenHalve`, and return A minus B.
- **Input:** `price` and `fee`, two numbers.
- **Output:** the result of version A minus the result of version B.
- **Constraints:** both inputs are numbers that are zero or more. The tests use values that give exact answers.
- **Example:**

  ```text
  Input:  orderGap(100, 10)
  Output: 5
  Input:  orderGap(80, 0)
  Output: 0
  ```

- **Explanation:** Version A is `100 / 2 + 10 = 60`. Version B is `(100 + 10) / 2 = 55`. The gap is 5. With a fee of 0 both orders agree, so the gap is 0.
- **Hints:**
  - **Hint 1:** Work out both versions by hand for `(100, 10)` before writing code.
  - **Hint 2:** In version B the addition must happen first, so it needs parentheses.
  - **Hint 3:** Declare the two boxes, then `return` the first minus the second.
- **Starter code:**

  ```js
  function orderGap(price, fee) {
    // TODO: work out both versions in named boxes, then return version A minus version B
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Sum Without Adding One by One

- **Difficulty:** Intermediate
- **Concepts:** a formula replaces repeated work, counting operations
- **Problem description:** The sum `1 + 2 + 3 + ... + count` can be built by adding one number at a time, which takes `count - 1` additions. For `count = 100` that is 99 additions. There is a shortcut that always takes three operations, however large `count` is: pair the first and last numbers (`1 + 100`), the second and second-to-last (`2 + 99`), and so on. Every pair adds up to `count + 1`, and there are `count / 2` pairs. Write `sumOfFirstNumbers` with that formula.
- **Input:** `count`, a whole number.
- **Output:** the sum of the whole numbers from 1 up to `count`.
- **Constraints:** `0 <= count <= 10000`. For `count = 0` the sum is 0.
- **Example:**

  ```text
  Input:  sumOfFirstNumbers(4)
  Output: 10
  Input:  sumOfFirstNumbers(100)
  Output: 5050
  ```

- **Explanation:** For `4`: the pairs are `1 + 4` and `2 + 3`, two pairs of 5, which is 10. The formula gives `4 * 5 / 2 = 10`. For `100`: `100 * 101 / 2` is 5050, found with one addition, one multiplication and one division instead of 99 additions.
- **Hints:**
  - **Hint 1:** Write `1 + 2 + 3 + 4` and pair the ends. What does each pair add up to?
  - **Hint 2:** Number of pairs times the value of a pair.
  - **Hint 3:** `count * (count + 1) / 2`. The parentheses make the addition happen first.
- **Starter code:**

  ```js
  function sumOfFirstNumbers(count) {
    // TODO: return the sum of 1 to count using the pairing formula
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Nth Term of a Pattern

- **Difficulty:** Intermediate
- **Concepts:** turning a pattern into a formula
- **Problem description:** A pattern starts at `firstTerm` and changes by `step` each time, for example `5, 8, 11, 14, ...` (first term 5, step 3). To find the 4th term you do not need to write the whole pattern out: by position 4 the step has been added exactly three times, one fewer than the position. Write `nthTerm` to return the term at a given position. The step may be negative or zero.
- **Input:** `firstTerm`, `step` and `position` (the first term is position 1).
- **Output:** the term at that position.
- **Constraints:** all inputs are whole numbers, `1 <= position <= 1000`.
- **Example:**

  ```text
  Input:  nthTerm(5, 3, 4)
  Output: 14
  Input:  nthTerm(5, 3, 1)
  Output: 5
  ```

- **Explanation:** Position 4 means three steps from the start: `5 + 3 * 3 = 14`. Position 1 means no steps at all, so the answer is the first term itself.
- **Hints:**
  - **Hint 1:** Write the first few terms of the example and count how many steps it takes to reach each.
  - **Hint 2:** The number of steps is one less than the position.
  - **Hint 3:** `return` the first term plus the step multiplied by `(position - 1)`.
- **Starter code:**

  ```js
  function nthTerm(firstTerm, step, position) {
    // TODO: return the term at the given position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Compound Growth by Hand

- **Difficulty:** Intermediate
- **Concepts:** each update uses the latest value, repeated assignment
- **Problem description:** Savings grow once a year. Each year the interest, which is the **current** balance times the yearly rate, is added to the balance. In year two the interest is worked out on the bigger balance, so it grows faster than a flat amount would. Write `balanceAfterThreeYears` using one `let` box named `balance` that you update three times, once per year. (A later lesson shows a better way to repeat steps.) The rate is a fraction: `0.5` means 50 percent.
- **Input:** `startingBalance` and `yearlyRate`, two numbers.
- **Output:** the balance after three years.
- **Constraints:** both inputs are zero or more. The tests use rates such as `0`, `0.25`, `0.5` and `1`.
- **Example:**

  ```text
  Input:  balanceAfterThreeYears(100, 0.5)
  Output: 337.5
  Input:  balanceAfterThreeYears(1000, 0)
  Output: 1000
  ```

- **Explanation:** The balance goes `100`, then `100 + 100 * 0.5 = 150`, then `150 + 150 * 0.5 = 225`, then `225 + 225 * 0.5 = 337.5`. Every year's interest is worked out on the newest balance.
- **Hints:**
  - **Hint 1:** Make a one-column table for `balance` and fill in one row per year.
  - **Hint 2:** The same line, `balance = balance + balance * yearlyRate;`, is used each year, and each run starts from the box's latest value.
  - **Hint 3:** Declare `balance`, run the update line three times, return.
- **Starter code:**

  ```js
  function balanceAfterThreeYears(startingBalance, yearlyRate) {
    // TODO: update a let box named balance once per year for three years, then return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Modernize and Rename

- **Difficulty:** Intermediate
- **Concepts:** `var` versus `const` and `let`, descriptive names
- **Problem description:** This function was written in the old style: `var` everywhere and cryptic one-letter names. It works, but it is hard to read, and `var` hides some mistakes. Rewrite it so that boxes that never change are `const`, the one box that is reassigned is `let`, and every name says what it holds. Rename the inputs `unitPrice`, `quantity` and `discount`. The behaviour must stay the same. Decide for yourself which of `t` and `r` is reassigned.
- **Input:** `unitPrice`, `quantity` and `discount`, three numbers.
- **Output:** `unitPrice * quantity` minus `discount`.
- **Constraints:** all inputs are numbers that are zero or more.
- **Example:**

  ```text
  Input:  discountedTotal(5, 4, 3)
  Output: 17
  Input:  discountedTotal(10, 1, 10)
  Output: 0
  ```

- **Explanation:** `5 * 4` is 20 and `20 - 3` is 17. Only the box holding the running total changes after it is created, so only that box needs `let`.
- **Hints:**
  - **Hint 1:** Read the code line by line and note which box is given a second value.
  - **Hint 2:** A box that is never reassigned should be `const`. One that is reassigned must be `let`.
  - **Hint 3:** Names to aim for: `subtotal` for the product, `runningTotal` for the box that changes.
- **Starter code:**

  ```js
  function discountedTotal(p, q, d) {
    // TODO: rewrite with const / let and descriptive names (unitPrice, quantity, discount)
    var t = p * q;
    var r = t;
    r = r - d;
    return r;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Percent Change

- **Difficulty:** Intermediate
- **Concepts:** order of subtract, divide and multiply, naming steps
- **Problem description:** A store wants to know by what percent a price changed. Use three named `const` boxes: `difference` (the new value minus the old value), `fraction` (the difference divided by the **old** value) and `percent` (the fraction times 100). Return `percent`. An increase gives a positive number and a decrease gives a negative one.
- **Input:** `oldValue` and `newValue`, two numbers.
- **Output:** the percent change.
- **Constraints:** `oldValue > 0`. The tests use values that give exact answers.
- **Example:**

  ```text
  Input:  percentChange(50, 75)
  Output: 50
  Input:  percentChange(80, 60)
  Output: -25
  ```

- **Explanation:** For `(50, 75)`: the difference is 25, the fraction is `25 / 50 = 0.5`, and `0.5 * 100` is 50. For `(80, 60)`: `-20 / 80 = -0.25`, times 100 is -25.
- **Hints:**
  - **Hint 1:** Work the first example out in three steps on paper.
  - **Hint 2:** Divide by the old value, not the new one: the question is "change relative to where we started".
  - **Hint 3:** Declare the three boxes in order, each using the one before, then return the last.
- **Starter code:**

  ```js
  function percentChange(oldValue, newValue) {
    // TODO: work out difference, fraction and percent in three const boxes, then return percent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Compare Ratios Exactly

- **Difficulty:** Intermediate
- **Concepts:** cross-multiplication, comparing without dividing
- **Problem description:** Pack A costs `priceA` for `sizeA` units and pack B costs `priceB` for `sizeB` units. They cost the same per unit when `priceA / sizeA` equals `priceB / sizeB`. Programmers often avoid dividing for this check and **cross-multiply** instead: `priceA * sizeB` equals `priceB * sizeA` when the ratios are equal. Multiplying whole numbers stays exact and cannot divide by zero, while dividing decimals can leave tiny rounding differences (later lessons explain). Write `isSameUnitPrice` using cross-multiplication.
- **Input:** `priceA`, `sizeA`, `priceB` and `sizeB`.
- **Output:** `true` if the two packs cost the same per unit, otherwise `false`.
- **Constraints:** prices are whole numbers (zero or more), sizes are positive whole numbers.
- **Example:**

  ```text
  Input:  isSameUnitPrice(3, 4, 6, 8)
  Output: true
  Input:  isSameUnitPrice(2, 5, 3, 7)
  Output: false
  ```

- **Explanation:** For `(3, 4, 6, 8)`: `3 * 8` is 24 and `6 * 4` is 24, so the packs cost the same per unit (three quarters each). For `(2, 5, 3, 7)`: `2 * 7` is 14 but `3 * 5` is 15.
- **Hints:**
  - **Hint 1:** If `3 / 4` equals `6 / 8`, multiply both sides by `4` and by `8`. What do you get?
  - **Hint 2:** Each side of the comparison is a product of one price and the **other** pack's size.
  - **Hint 3:** `return`, `priceA * sizeB`, `===`, `priceB * sizeA`.
- **Starter code:**

  ```js
  function isSameUnitPrice(priceA, sizeA, priceB, sizeB) {
    // TODO: return whether the two packs cost the same per unit, using cross-multiplication
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Shuffle Puzzle

- **Difficulty:** Medium
- **Concepts:** a sequence of swaps, reusing a spare `let` box, trace table
- **Problem description:** Three boxes start with the values `first`, `second` and `third`. Apply these three swaps **in this order**: (1) swap `first` and `second`; (2) swap `second` and `third`; (3) swap `first` and `third`. Each swap needs the spare-box trick from Problem 21. Declare one spare box with `let` and reuse it for all three swaps. Return the three values joined by single spaces. Make a trace table on paper first; with three boxes a value can slip away unnoticed.
- **Input:** `first`, `second` and `third`, three strings.
- **Output:** the final `first`, `second` and `third`, joined by single spaces.
- **Constraints:** the inputs are strings (some may be equal).
- **Example:**

  ```text
  Input:  shufflePuzzle('A', 'B', 'C')
  Output: A C B
  Input:  shufflePuzzle('p', 'p', 'q')
  Output: p q p
  ```

- **Explanation:** The boxes go `A B C`, then `B A C` after swap 1, then `B C A` after swap 2, then `A C B` after swap 3. Three swaps together happen to be the same as swapping just the last two.
- **Hints:**
  - **Hint 1:** Treat each swap on its own: save one value, copy, restore.
  - **Hint 2:** A `let` spare box can be given a new value for each swap.
  - **Hint 3:** Nine assignment lines in three groups of three, then the join.
- **Starter code:**

  ```js
  function shufflePuzzle(first, second, third) {
    // TODO: apply the three swaps in order with a spare box, then return the values joined by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Swap Without a Temp

- **Difficulty:** Medium
- **Concepts:** arithmetic swap, `console.log` with two arguments
- **Problem description:** For **numbers** there is a classic puzzle that swaps two boxes without a spare one. (1) `first = first + second;` so `first` now holds the sum. (2) `second = first - second;` so `second` becomes the sum minus the old `second`, which is the old `first`. (3) `first = first - second;` so `first` becomes the sum minus the old `first`, which is the old `second`. Do the three steps, then print the two numbers on **one** line with a single `console.log`, `first` then `second`. The function returns nothing. (In real programs a spare box is clearer; this is a puzzle about what a box can hold.)
- **Input:** `first` and `second`, two numbers.
- **Output:** prints one line with the swapped numbers, separated by a space. Nothing is returned.
- **Constraints:** whole numbers from -1000 to 1000. Do not create any extra boxes.
- **Example:**

  ```text
  Call:    printSwappedNumbers(3, 5)
  Prints:  5 3
  Call:    printSwappedNumbers(10, -4)
  Prints:  -4 10
  ```

- **Explanation:** For `(3, 5)`: `first` becomes 8, then `second` becomes `8 - 5 = 3`, then `first` becomes `8 - 3 = 5`. The printed line is `5 3`.
- **Hints:**
  - **Hint 1:** Do the example by hand with a two-column table, one row per step.
  - **Hint 2:** After step 1, `first` stores the information of both numbers at once.
  - **Hint 3:** The three assignments from the description, then `console.log(first, second);`.
- **Starter code:**

  ```js
  function printSwappedNumbers(first, second) {
    // TODO: swap the numbers with arithmetic only (no spare box), then print them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Horner's Method

- **Difficulty:** Medium
- **Concepts:** fewer operations by reusing a running value, `let`
- **Problem description:** To evaluate `a*x*x*x + b*x*x + c*x + d` directly takes 6 multiplications and 3 additions. **Horner's method** regroups the same polynomial as `((a*x + b)*x + c)*x + d`, which takes only 3 multiplications and 3 additions. Do it step by step with one `let` box named `result`: start it at `a`, then three times multiply it by `x` and add the next coefficient (`b`, then `c`, then `d`). The starter has the direct version; replace it.
- **Input:** `a`, `b`, `c`, `d` (the coefficients) and `x`, all whole numbers.
- **Output:** the value of `a*x*x*x + b*x*x + c*x + d`.
- **Constraints:** all inputs are whole numbers between -20 and 20.
- **Example:**

  ```text
  Input:  evaluateCubic(2, 3, 4, 5, 1)
  Output: 14
  Input:  evaluateCubic(1, 0, 0, 0, 3)
  Output: 27
  ```

- **Explanation:** For `(2, 3, 4, 5, 1)` the box goes `2`, then `2*1 + 3 = 5`, then `5*1 + 4 = 9`, then `9*1 + 5 = 14`. For `(1, 0, 0, 0, 3)` it goes `1`, `3`, `9`, `27`, which is 3 cubed.
- **Hints:**
  - **Hint 1:** Evaluate `((2*1 + 3)*1 + 4)*1 + 5` from the inside out.
  - **Hint 2:** The same two actions repeat: multiply the box by `x`, add the next coefficient.
  - **Hint 3:** `let result = a;` followed by three lines of the form `result = result * x + coefficient;`.
- **Starter code:**

  ```js
  function evaluateCubic(a, b, c, d, x) {
    // TODO: replace this direct version with Horner's method (3 multiplications)
    return a * x * x * x + b * x * x + c * x + d;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Online Average

- **Difficulty:** Medium
- **Concepts:** updating a summary from the old summary, named steps
- **Problem description:** A program receives numbers one at a time and cannot keep them all. It remembers only the **average so far** and **how many numbers it has seen**. Write `updatedAverage` to return the new average once one more number arrives. Rebuild the old total from the old average (`oldSum` is the average times the count), add the new number to get `newSum`, count one more number in `newCount`, and divide.
- **Input:** `currentAverage`, `countSoFar` (how many numbers produced it) and `newValue`.
- **Output:** the average of all the numbers including the new one.
- **Constraints:** `countSoFar >= 0`. When `countSoFar` is 0, `currentAverage` is 0. The tests use exact values.
- **Example:**

  ```text
  Input:  updatedAverage(15, 2, 30)
  Output: 20
  Input:  updatedAverage(0, 0, 8)
  Output: 8
  ```

- **Explanation:** Two numbers (10 and 20) average 15, so their sum was `15 * 2 = 30`. Adding 30 gives 60 over 3 numbers: `60 / 3 = 20`. With no numbers yet, the first one is the average.
- **Hints:**
  - **Hint 1:** What do you need to remember to rebuild the total of all earlier numbers?
  - **Hint 2:** Average times count gives the sum. Then add, count, divide.
  - **Hint 3:** `oldSum`, `newSum`, `newCount` in three `const` boxes, then `return newSum / newCount`.
- **Starter code:**

  ```js
  function updatedAverage(currentAverage, countSoFar, newValue) {
    // TODO: rebuild the old sum, add the new value, count one more, then divide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Fibonacci by Hand

- **Difficulty:** Medium
- **Concepts:** a sliding previous/current pair, order of assignments
- **Problem description:** Two boxes, `previous` and `current`, start with the two inputs. One **step** does three things in this order: (1) work out `next` as `previous + current`; (2) `previous` takes the value of `current`; (3) `current` takes the value of `next`. Do **exactly five steps**, written out one after another (a later lesson shows how to repeat steps without copying them), then return `current`. With inputs `0` and `1` this produces the Fibonacci numbers 1, 1, 2, 3, 5, 8.
- **Input:** `first` and `second`, the starting values of `previous` and `current`.
- **Output:** the value of `current` after five steps.
- **Constraints:** whole numbers from 0 to 100.
- **Example:**

  ```text
  Input:  fibonacciAfterFiveSteps(0, 1)
  Output: 8
  Input:  fibonacciAfterFiveSteps(5, 5)
  Output: 65
  ```

- **Explanation:** The pair `(previous, current)` goes `(0, 1)`, `(1, 1)`, `(1, 2)`, `(2, 3)`, `(3, 5)`, `(5, 8)`, so `current` ends at 8.
- **Hints:**
  - **Hint 1:** Do the first step by hand and write the pair afterwards.
  - **Hint 2:** The order of the slide matters: `previous` must take `current` **before** `current` is overwritten.
  - **Hint 3:** Declare `previous`, `current` and `next` with `let`. Repeat the three-line step five times, then return `current`.
- **Starter code:**

  ```js
  function fibonacciAfterFiveSteps(first, second) {
    // TODO: slide the previous/current pair forward five times, then return current
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Work Backwards

- **Difficulty:** Medium
- **Concepts:** undoing steps in reverse order, inverse operations
- **Problem description:** A number puzzle: "I think of a number, **triple** it, **subtract 4**, then **double** the result. The answer is 22. What was my number?" To undo a list of steps, go through them in **reverse order**, doing the opposite of each: halve (undoes doubling), add 4 (undoes subtracting 4), divide by 3 (undoes tripling). Write `thoughtOfNumber` to find the starting number from the final answer, with one `const` box per undone step.
- **Input:** `answer`, the final result of the puzzle.
- **Output:** the number that was thought of.
- **Constraints:** `answer` always comes from a whole starting number between -100 and 100, so every division is exact.
- **Example:**

  ```text
  Input:  thoughtOfNumber(22)
  Output: 5
  Input:  thoughtOfNumber(-8)
  Output: 0
  ```

- **Explanation:** `22 / 2` is 11, `11 + 4` is 15, `15 / 3` is 5. Check it going forwards: `5 * 3 = 15`, `15 - 4 = 11`, `11 * 2 = 22`. For `-8`: `-4`, then `0`, then `0 / 3 = 0`.
- **Hints:**
  - **Hint 1:** Write the forward steps as a numbered list. Which one happened last?
  - **Hint 2:** Undo the last step first. The opposite of doubling is halving, and so on.
  - **Hint 3:** `beforeDoubling = answer / 2`, then `beforeSubtracting = beforeDoubling + 4`, then return that divided by 3.
- **Starter code:**

  ```js
  function thoughtOfNumber(answer) {
    // TODO: undo the three steps in reverse order, one const box per step, then return the number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Checkout Pipeline

- **Difficulty:** Medium
- **Concepts:** one `let` box through several stages, percent of the current amount
- **Problem description:** A shop works out a bill in stages, always on the **current** amount, in one `let` box named `amount`. (1) `amount` starts as `unitPrice * quantity`. (2) Take `discountPercent` percent off `amount` (as in Problem 23). (3) Add `taxPercent` percent of the **discounted** `amount` as tax. Return `amount`. The order matters: tax is charged on the price after the discount.
- **Input:** `unitPrice`, `quantity`, `discountPercent` and `taxPercent`.
- **Output:** the final amount to pay.
- **Constraints:** percents are from 0 to 100. The tests use values that give exact answers.
- **Example:**

  ```text
  Input:  checkoutTotal(25, 4, 10, 20)
  Output: 108
  Input:  checkoutTotal(10, 3, 0, 0)
  Output: 30
  ```

- **Explanation:** `25 * 4` is 100. A 10 percent discount takes off 10, leaving 90. A 20 percent tax on 90 adds 18, giving 108.
- **Hints:**
  - **Hint 1:** Write a one-column table for `amount` with one row per stage.
  - **Hint 2:** Each stage reads the latest `amount` and stores a new one.
  - **Hint 3:** `amount = amount - amount * discountPercent / 100;` and then a similar line that adds the tax.
- **Starter code:**

  ```js
  function checkoutTotal(unitPrice, quantity, discountPercent, taxPercent) {
    // TODO: keep the bill in one let box named amount and update it stage by stage
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Frame Area

- **Difficulty:** Medium
- **Concepts:** outer minus inner, parentheses, named steps
- **Problem description:** A picture frame is a rectangle with a rectangular opening cut out of the middle. The border has the same thickness on all four sides, so the opening is smaller than the outside by **two** thicknesses in each direction (one on each side). The area of the frame itself is the outer area minus the area of the opening. Use named `const` boxes: `outerArea`, `innerWidth`, `innerHeight` and `innerArea`.
- **Input:** `outerWidth`, `outerHeight` and `borderThickness`.
- **Output:** the area of the border itself.
- **Constraints:** whole numbers, with `2 * borderThickness <= outerWidth` and `2 * borderThickness <= outerHeight`.
- **Example:**

  ```text
  Input:  frameArea(10, 8, 1)
  Output: 32
  Input:  frameArea(5, 4, 0)
  Output: 0
  ```

- **Explanation:** For `(10, 8, 1)`: outer area `10 * 8 = 80`; the opening is `10 - 2 = 8` wide and `8 - 2 = 6` tall, area 48; `80 - 48` is 32. With no border the opening equals the outside, so the frame has area 0.
- **Hints:**
  - **Hint 1:** Draw the frame and mark the border on both sides of the width.
  - **Hint 2:** The opening's width is the outer width minus **two** thicknesses.
  - **Hint 3:** Four boxes: outer area, inner width, inner height, inner area. Return outer minus inner.
- **Starter code:**

  ```js
  function frameArea(outerWidth, outerHeight, borderThickness) {
    // TODO: work out the outer area and the opening's area in named boxes, then subtract
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Weighted Final Grade

- **Difficulty:** Medium
- **Concepts:** a weight and its complement, named steps
- **Problem description:** A course combines an exam score and a project score into a final grade. `examWeight` is a fraction between 0 and 1: `0.25` means the exam counts for a quarter. The project counts for **the rest**, so `projectWeight` is `1 - examWeight`. The final grade is `examScore * examWeight + projectScore * projectWeight`. Store `projectWeight` in a `const` box and return the grade.
- **Input:** `examScore`, `projectScore` and `examWeight`.
- **Output:** the final grade.
- **Constraints:** scores are whole numbers from 0 to 100. `examWeight` is one of `0`, `0.25`, `0.5`, `0.75` or `1`.
- **Example:**

  ```text
  Input:  finalGrade(60, 100, 0.25)
  Output: 90
  Input:  finalGrade(90, 70, 1)
  Output: 90
  ```

- **Explanation:** For `(60, 100, 0.25)`: `projectWeight` is `1 - 0.25 = 0.75`. The exam contributes `60 * 0.25 = 15` and the project `100 * 0.75 = 75`, so the grade is 90. With `examWeight` 1 the project counts for nothing.
- **Hints:**
  - **Hint 1:** If the exam counts for one quarter, what share is left for the project?
  - **Hint 2:** The two weights always add up to 1.
  - **Hint 3:** `projectWeight`, then `return` each score times its weight, added together.
- **Starter code:**

  ```js
  function finalGrade(examScore, projectScore, examWeight) {
    // TODO: work out the project's weight, then return the weighted total of the two scores
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Receipt Printer

- **Difficulty:** Medium
- **Concepts:** printing and returning together, named constant, step-by-step calculation
- **Problem description:** A shop adds a 25 percent sales tax. Write `printReceipt` so that it prints a short receipt **and** returns the final total, so that other code can use the number. Use a `const` named `TAX_RATE` (value `0.25`). Print exactly three lines, each with one `console.log` of two arguments: `Item:` and the item name, `Subtotal:` and the price times the quantity, and `Total with tax:` and the subtotal plus its tax. Then return the total with tax.
- **Input:** `itemName` (a string), `unitPrice` and `quantity` (numbers).
- **Output:** prints three lines, and returns the total with tax.
- **Constraints:** `unitPrice` and `quantity` are numbers that are zero or more. The tests use exact values.
- **Example:**

  ```text
  Call:     printReceipt('Pen', 2, 10)
  Prints:   Item: Pen
            Subtotal: 20
            Total with tax: 25
  Returns:  25
  ```

- **Explanation:** The subtotal is `2 * 10 = 20`. The tax is `20 * 0.25 = 5`, so the total is 25. The same function shows the receipt to a person with `console.log` and hands the number to other code with `return`.
- **Hints:**
  - **Hint 1:** List the numbers you need: the subtotal first, then the total. The total is both printed and returned.
  - **Hint 2:** Calculate everything first, then print the three lines, then return.
  - **Hint 3:** `console.log('Item:', itemName);` and two similar lines, then `return total;`.
- **Starter code:**

  ```js
  function printReceipt(itemName, unitPrice, quantity) {
    // TODO: work out subtotal and total with the TAX_RATE constant, print three lines, return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write number, string and boolean literals and say which is which.
- [ ] I can evaluate `10 - 2 * 3 + 8 / 4` by hand and place parentheses to change the order.
- [ ] I can write a fill-in-the-blank function that stores steps in `const` boxes and ends with `return`.
- [ ] I can use `let` for a box that changes, and trace the changes in a table.
- [ ] I can explain why `let b = a;` followed by changing `a` leaves `b` alone.
- [ ] I can swap and rotate values using a spare box, and explain why a spare is needed.
- [ ] I can say what `=`, `===` and `!==` each do.
- [ ] I can fix `x is not defined`, `Assignment to constant variable.`, a missing `return`, and a misplaced `=` without help.
- [ ] I can choose legal, descriptive names and replace magic numbers with named constants.
- [ ] I can say when a formula does the work of many repeated steps.
- [ ] I can print with `console.log` and return a value, and explain the difference.

## Solutions and Explanations

### Solution 01: Hand Back a Number

```js
const assert = require('node:assert/strict');

function getTheAnswer() {
  return 42;
}

assert.equal(getTheAnswer(), 42);
assert.equal(getTheAnswer() + 1, 43); // additional test: the call behaves like the number itself
assert.equal(getTheAnswer() === '42', false); // edge case: the number 42 is not the text '42'
console.log('Solution 01: all tests passed');
```

**Approach:** The function has no inputs and always gives the same answer, so its whole body is one line. `return 42;` reads the number literal `42`, hands it back to the caller, and ends the function. The number is written without quotes so that it stays a number.

**Dry run:**

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call `getTheAnswer()` starts. There are no input boxes to fill. | |
| 2 | `return 42;` reads the literal 42, hands it back, and the function ends. | 42 |
| 3 | In the test `getTheAnswer() + 1`, the call is replaced by what it returned: `42 + 1`, which is 43. | |

**Time complexity:** O(1). One statement runs, whatever happens around it.

**Space complexity:** O(1) auxiliary. The function creates no boxes of its own.

**Edge cases:** There is no input, so there is nothing to vary. The one trap is the type: `'42'` in quotes would be text, and `assert.equal` would report `'42' !== 42`.

**Additional test:** `getTheAnswer() + 1` returns `43` (also asserted in the code above).

### Solution 02: Hand Back Some Text

```js
const assert = require('node:assert/strict');

function getGreeting() {
  return 'Hello, world!';
}

assert.equal(getGreeting(), 'Hello, world!');
assert.equal(getGreeting() === 'hello, world!', false); // additional test: capital letters matter
assert.equal(getGreeting() === 'Hello, world', false); // edge case: the exclamation mark is part of the text
console.log('Solution 02: all tests passed');
```

**Approach:** The text is a string literal, so it goes inside quotes. The function returns it unchanged. The quotes only mark the start and end of the string, so the returned value is the 13 characters `Hello, world!` and not the quote marks.

**Dry run:**

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call `getGreeting()` starts. | |
| 2 | `return 'Hello, world!';` reads the string literal (13 characters), hands it back, and the function ends. | `Hello, world!` |
| 3 | The test `getGreeting() === 'hello, world!'` compares `H` with `h` at the first character, finds a difference, and evaluates to `false`. | |

**Time complexity:** O(1). The text has a fixed length of 13 characters, so the work does not depend on any input.

**Space complexity:** O(1) auxiliary. No boxes are created; the 13 characters are fixed text in the program.

**Edge cases:** Capital letters, the comma, the single space and the exclamation mark are all characters that `===` checks. Missing any of them gives a different string.

**Additional test:** `getGreeting() === 'hello, world!'` evaluates to `false` (also asserted in the code above).

### Solution 03: Hand Back a Yes

```js
const assert = require('node:assert/strict');

function isLampOn() {
  return true;
}

assert.equal(isLampOn(), true);
assert.equal(isLampOn() === 'true', false); // additional test: the boolean is not the text 'true'
assert.equal(isLampOn() === false, false); // edge case: asking "is it false?" gives false
console.log('Solution 03: all tests passed');
```

**Approach:** There are exactly two boolean values, `true` and `false`. "Yes, the lamp is on" is `true`. It is written in lowercase and without quotes. With quotes it would be a string, and `isLampOn() === 'true'` would then be `true` instead of `false`.

**Dry run:**

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call `isLampOn()` starts. | |
| 2 | `return true;` reads the boolean literal, hands it back, and the function ends. | `true` |
| 3 | The test `isLampOn() === 'true'` compares a boolean with a string. They are different kinds of value, so the result is `false`. | |

**Time complexity:** O(1). One statement runs.

**Space complexity:** O(1) auxiliary. No boxes are created.

**Edge cases:** No input to vary. The trap is quoting the word: `'true'` is text and `isLampOn()` must hand back the real boolean.

**Additional test:** `isLampOn() === 'true'` evaluates to `false` (also asserted in the code above).

### Solution 04: Let the Computer Calculate

```js
const assert = require('node:assert/strict');

function secondsInOneHour() {
  return 60 * 60;
}

assert.equal(secondsInOneHour(), 3600);
assert.equal(secondsInOneHour() * 24, 86400); // additional test: seconds in one day
assert.equal(secondsInOneHour() / 60, 60); // edge case: dividing by 60 gives the minutes back
console.log('Solution 04: all tests passed');
```

**Approach:** `60 * 60` is an expression. When `return` meets an expression, it works it out first and then hands back the single value. Writing the multiplication, instead of the answer `3600`, documents where the number comes from: 60 seconds in a minute times 60 minutes in an hour.

**Dry run:**

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call `secondsInOneHour()` starts. | |
| 2 | `return 60 * 60;` works out the expression `60 * 60`, which evaluates to 3600. | |
| 3 | The value 3600 is handed back and the function ends. | 3600 |

**Time complexity:** O(1). One multiplication.

**Space complexity:** O(1) auxiliary. The result is handed straight back, with no box.

**Edge cases:** No input to vary. The test with `* 24` shows the answer can be reused in a bigger calculation (86400 seconds in a day).

**Additional test:** `secondsInOneHour() * 24` evaluates to `86400` (also asserted in the code above).

### Solution 05: Use the Input

```js
const assert = require('node:assert/strict');

function doubleTheNumber(number) {
  return number * 2;
}

assert.equal(doubleTheNumber(4), 8);
assert.equal(doubleTheNumber(2.5), 5); // additional test: a decimal input
assert.equal(doubleTheNumber(0), 0); // edge case: zero doubled is zero
assert.equal(doubleTheNumber(-3), -6);
console.log('Solution 05: all tests passed');
```

**Approach:** The parentheses in the first line create a box named `number`, filled with whatever the caller passes in. The body reads that box in the expression `number * 2`, which is worked out and handed back. The same function therefore gives a different answer for every input without changing a single character of its code.

**Dry run:** the call `doubleTheNumber(4)`, line by line.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call starts. The box `number` is created and filled with the input. | 4 | |
| 2 | `return number * 2;` reads 4 and works out `4 * 2`, which is 8. | 4 | |
| 3 | The value 8 is handed back and the function ends. | 4 | 8 |

**Time complexity:** O(1). One multiplication, regardless of the size of the number.

**Space complexity:** O(1) auxiliary. Only the input box `number` exists.

**Edge cases:** Zero gives zero. Negative numbers give negative answers (`-3` doubles to `-6`). Decimals work because JavaScript numbers can hold decimals.

**Additional test:** `doubleTheNumber(2.5)` returns `5` (also asserted in the code above).

### Solution 06: Name the Box

```js
const assert = require('node:assert/strict');

function rectangleArea(width, height) {
  const area = width * height;
  return area;
}

assert.equal(rectangleArea(3, 4), 12);
assert.equal(rectangleArea(0, 9), 0); // edge case: a side of length zero
assert.equal(rectangleArea(2.5, 4), 10); // additional test: a decimal side
assert.equal(rectangleArea(5, 5), 25);
console.log('Solution 06: all tests passed');
```

**Approach:** The area needs one multiplication. Storing it in a `const` box named `area` gives the middle result a name, and `return area;` hands back what the box holds. `const` is right because the box is filled once and never changed.

**Dry run:**

| Step | Line | `width` | `height` | `area` |
|---|---|---|---|---|
| 1 | call `rectangleArea(3, 4)` | 3 | 4 | (none) |
| 2 | `const area = width * height;` | 3 | 4 | 12 |
| 3 | `return area;` hands back 12 | 3 | 4 | 12 |

**Time complexity:** O(1). One multiplication, whatever the numbers.

**Space complexity:** O(1) auxiliary. One extra box, `area`.

**Edge cases:** A side of zero gives area 0. Decimals work because JavaScript numbers can hold them.

**Additional test:** `rectangleArea(2.5, 4)` returns `10` (also asserted in the code above).

### Solution 07: Join Two Pieces of Text

```js
const assert = require('node:assert/strict');

function makeGreeting(name) {
  return 'Hello, ' + name + '!';
}

assert.equal(makeGreeting('Maya'), 'Hello, Maya!');
assert.equal(makeGreeting(''), 'Hello, !'); // edge case: an empty name
assert.equal(makeGreeting('Mary Ann'), 'Hello, Mary Ann!'); // additional test: a name with a space
console.log('Solution 07: all tests passed');
```

**Approach:** The answer has three pieces: the fixed text `'Hello, '` (its last character is a space), the input, and the fixed text `'!'`. `+` between strings joins them from left to right. Only the fixed pieces are in quotes; `name` is a variable, so the computer replaces it with its contents.

**Dry run:**

| Step | Piece joined | Text so far |
|---|---|---|
| 1 | `'Hello, '` | `Hello, ` |
| 2 | `name` (holds `'Maya'`) | `Hello, Maya` |
| 3 | `'!'` | `Hello, Maya!` |

The finished text is handed back.

**Time complexity:** O(n), where n is the number of characters in the finished text. Building a new string copies each character once (real engines may optimise this).

**Space complexity:** O(n) for the new string that is returned. No other boxes are created.

**Edge cases:** An empty name leaves `Hello, !`. A name containing a space is kept as it is.

**Additional test:** `makeGreeting('Mary Ann')` returns `'Hello, Mary Ann!'` (also asserted in the code above).

### Solution 08: Change What the Box Holds

```js
const assert = require('node:assert/strict');

function livesAfterHit(startingLives) {
  let lives = startingLives;
  lives = lives - 1;
  return lives;
}

assert.equal(livesAfterHit(3), 2);
assert.equal(livesAfterHit(1), 0); // edge case: the last life is lost
assert.equal(livesAfterHit(10), 9); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The box `lives` must change after it is created, so it is a `let`. The line `lives = lives - 1;` works out its right side first (the old value minus 1) and then stores the answer back in the same box. There is no `let` on that line because the box already exists. A `const` here would stop the program with `Assignment to constant variable.`

**Dry run:**

| Step | Line | `startingLives` | `lives` |
|---|---|---|---|
| 1 | call `livesAfterHit(3)` | 3 | (none) |
| 2 | `let lives = startingLives;` | 3 | 3 |
| 3 | `lives = lives - 1;` (3 - 1 = 2) | 3 | 2 |
| 4 | `return lives;` hands back 2 | 3 | 2 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** With 1 life the answer is 0, not negative, because the constraints promise at least 1. The input box `startingLives` is never changed.

**Additional test:** `livesAfterHit(10)` returns `9` (also asserted in the code above).

### Solution 09: Show Me the Value

```js
const assert = require('node:assert/strict');

function printTotal(price, quantity) {
  const total = price * quantity;
  console.log('Total:', total);
}

// Test helper (ready-made): runs fn and returns the lines it printed instead of showing them.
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

assert.equal(captureLogs(() => printTotal(3, 4)).join('\n'), 'Total: 12');
assert.equal(captureLogs(() => printTotal(2.5, 2)).join('\n'), 'Total: 5'); // additional test
assert.equal(captureLogs(() => printTotal(0, 7)).join('\n'), 'Total: 0'); // edge case
console.log('Solution 09: all tests passed');
```

**Approach:** The total is worked out and kept in a `const` box, then `console.log('Total:', total)` prints the label and the number with one space between. Nothing is returned, because showing is the whole job. The test needs a way to look at printed text: `captureLogs` (ready-made, treat it as a tool) runs the function and collects what it printed, `() => printTotal(3, 4)` is a tiny wrapper that lets the helper run the call, and `.join('\n')` glues the collected lines into one text. These ideas are taught in later lessons.

**Dry run:**

| Step | Line | `price` | `quantity` | `total` | Printed |
|---|---|---|---|---|---|
| 1 | call `printTotal(3, 4)` | 3 | 4 | (none) | |
| 2 | `const total = price * quantity;` | 3 | 4 | 12 | |
| 3 | `console.log('Total:', total);` | 3 | 4 | 12 | `Total: 12` |

**Time complexity:** O(1). One multiplication and one print.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A zero price prints `Total: 0`. The function returns `undefined` because it has no `return`; that is correct for a function whose job is printing.

**Additional test:** `printTotal(2.5, 2)` prints `Total: 5` (also asserted in the code above).

### Solution 10: Ask a Yes or No Question

```js
const assert = require('node:assert/strict');

function isSameAnswer(first, second) {
  return first === second;
}

assert.equal(isSameAnswer(5, 5), true);
assert.equal(isSameAnswer(5, 6), false);
assert.equal(isSameAnswer('cat', 'Cat'), false); // additional test: capital letters differ
assert.equal(isSameAnswer('', ''), true); // edge case: two empty strings are the same
console.log('Solution 10: all tests passed');
```

**Approach:** `first === second` is an expression that evaluates to `true` or `false`, which is exactly the answer wanted, so it can follow `return` directly. There is no need for an extra box, nor for any decision-making: the comparison already is the answer.

**Dry run:**

| Step | What happens | `first` | `second` | Handed back |
|---|---|---|---|---|
| 1 | call `isSameAnswer(5, 6)` | 5 | 6 | |
| 2 | `first === second` reads 5 and 6, asks "same?", answers `false` | 5 | 6 | |
| 3 | `return` hands that answer back | 5 | 6 | `false` |

**Time complexity:** O(1) for numbers. For strings the comparison may look at every character, so O(n) in the length of the shorter text.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Capital letters make strings different. Two empty strings are the same. The inputs have the same kind by the constraints, so a number is never compared with a string.

**Additional test:** `isSameAnswer('cat', 'Cat')` returns `false` (also asserted in the code above).

### Solution 11: Parentheses Decide the Order

```js
const assert = require('node:assert/strict');

function averageOfTwo(first, second) {
  return (first + second) / 2;
}

assert.equal(averageOfTwo(4, 6), 5);
assert.equal(averageOfTwo(3, 4), 3.5); // additional test: the average is a decimal
assert.equal(averageOfTwo(-4, 4), 0); // edge case: opposite numbers average to zero
assert.equal(4 + 6 / 2, 7); // what the version without parentheses would give
console.log('Solution 11: all tests passed');
```

**Approach:** `/` happens before `+`, so `first + second / 2` would halve only `second`. Putting `first + second` inside parentheses makes JavaScript add first and then divide the sum by 2. The last assertion keeps the wrong answer (7) on record as a reminder.

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `(first + second) / 2` | the call has `first` = 4 and `second` = 6 |
| 2 | `(4 + 6) / 2` | the names are replaced by the values in the boxes |
| 3 | `10 / 2` | the parentheses are worked out first |
| 4 | `5` | the division |

**Time complexity:** O(1). One addition and one division.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Opposite numbers (`-4` and `4`) average to 0. Odd sums give a half (`3.5`), which a computer stores exactly.

**Additional test:** `averageOfTwo(3, 4)` returns `3.5` (also asserted in the code above).

### Solution 12: Split the Bill

```js
const assert = require('node:assert/strict');

function costPerPerson(totalCost, peopleCount) {
  return totalCost / peopleCount;
}

assert.equal(costPerPerson(100, 4), 25);
assert.equal(costPerPerson(10, 4), 2.5); // additional test: the answer is a decimal
assert.equal(costPerPerson(9, 1), 9); // edge case: one person pays everything
assert.equal(costPerPerson(0, 5), 0);
console.log('Solution 12: all tests passed');
```

**Approach:** Sharing something equally means dividing the whole by the number of shares, so the answer is one division. `/` does not round: `10 / 4` is exactly `2.5`.

**Dry run:**

| Step | What happens | `totalCost` | `peopleCount` | Handed back |
|---|---|---|---|---|
| 1 | call `costPerPerson(10, 4)` | 10 | 4 | |
| 2 | `totalCost / peopleCount` works out `10 / 4` | 10 | 4 | |
| 3 | `return` hands back 2.5 | 10 | 4 | 2.5 |

**Time complexity:** O(1). One division.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** One person pays the whole bill. A bill of 0 gives 0. `peopleCount` of 0 is excluded by the constraints (dividing by zero is a topic for a later lesson).

**Additional test:** `costPerPerson(10, 4)` returns `2.5` (also asserted in the code above).

### Solution 13: Break It into Named Steps

```js
const assert = require('node:assert/strict');

function ticketTotal(adultPrice, childPrice, adultCount, childCount) {
  const adultCost = adultPrice * adultCount;
  const childCost = childPrice * childCount;
  return adultCost + childCost;
}

assert.equal(ticketTotal(20, 10, 2, 3), 70);
assert.equal(ticketTotal(12, 8, 0, 0), 0); // edge case: nobody buys a ticket
assert.equal(ticketTotal(7.5, 2.5, 2, 2), 20); // additional test: decimal prices
assert.equal(ticketTotal(15, 5, 1, 0), 15);
console.log('Solution 13: all tests passed');
```

**Approach:** The answer is the sum of two smaller answers, so each gets its own `const` box with a name that says what it holds. The final line adds the two boxes. The same result could be written as one long expression, but if the answer were wrong you could not tell which half was at fault.

**Dry run:**

| Step | Line | `adultCost` | `childCost` | Handed back |
|---|---|---|---|---|
| 1 | call `ticketTotal(20, 10, 2, 3)` | (none) | (none) | |
| 2 | `const adultCost = adultPrice * adultCount;` (20 * 2) | 40 | (none) | |
| 3 | `const childCost = childPrice * childCount;` (10 * 3) | 40 | 30 | |
| 4 | `return adultCost + childCost;` (40 + 30) | 40 | 30 | 70 |

**Time complexity:** O(1). Two multiplications and one addition.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A count of 0 makes that group cost 0. Decimal prices such as 7.5 work, and these particular values are stored exactly.

**Additional test:** `ticketTotal(7.5, 2.5, 2, 2)` returns `20` (also asserted in the code above).

### Solution 14: Running Balance

```js
const assert = require('node:assert/strict');

function balanceAfterTransactions(startingBalance, deposit, withdrawal) {
  let balance = startingBalance;
  balance = balance + deposit;
  balance = balance - withdrawal;
  return balance;
}

assert.equal(balanceAfterTransactions(100, 50, 30), 120);
assert.equal(balanceAfterTransactions(0, 20, 20), 0); // edge case: ends at exactly zero
assert.equal(balanceAfterTransactions(10, 0, 25), -15); // additional test: an overdraft
console.log('Solution 14: all tests passed');
```

**Approach:** One `let` box holds the money. Each assignment reads the old balance, works out a new one, and stores it back, so the box tells the story of the transactions in order. The input `startingBalance` is left untouched.

**Dry run:**

| Step | Line | `balance` |
|---|---|---|
| 1 | `let balance = startingBalance;` (call with 100, 50, 30) | 100 |
| 2 | `balance = balance + deposit;` (100 + 50) | 150 |
| 3 | `balance = balance - withdrawal;` (150 - 30) | 120 |
| 4 | `return balance;` hands back 120 | 120 |

**Time complexity:** O(1). Two arithmetic operations.

**Space complexity:** O(1) auxiliary. One extra box, reused for every step.

**Edge cases:** A withdrawal larger than the balance gives a negative number. Depositing and withdrawing the same amount returns the starting balance. In the zero test, `0 + 20 - 20` is 0.

**Additional test:** `balanceAfterTransactions(10, 0, 25)` returns `-15` (also asserted in the code above).

### Solution 15: Remember the Previous Value

```js
const assert = require('node:assert/strict');

function changeSinceLastReading(startingReading, arrivingReading) {
  let currentReading = startingReading;
  const previousReading = currentReading;
  currentReading = arrivingReading;
  return currentReading - previousReading;
}

assert.equal(changeSinceLastReading(20, 23), 3);
assert.equal(changeSinceLastReading(20, 15), -5); // additional test: the reading dropped
assert.equal(changeSinceLastReading(7, 7), 0); // edge case: no change
console.log('Solution 15: all tests passed');
```

**Approach:** The copy must happen **before** the overwrite. `previousReading` takes a copy of the number in `currentReading`; only then does `currentReading` receive the new value. The two boxes are independent after the copy, so the old reading survives. If the two middle lines were swapped, `previousReading` would copy the new value and every answer would be 0.

**Dry run:**

| Step | Line | `currentReading` | `previousReading` |
|---|---|---|---|
| 1 | `let currentReading = startingReading;` (call with 20, 23) | 20 | (none) |
| 2 | `const previousReading = currentReading;` | 20 | 20 |
| 3 | `currentReading = arrivingReading;` | 23 | 20 |
| 4 | `return currentReading - previousReading;` (23 - 20) | 23 | 20 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Equal readings give 0. A falling reading gives a negative change.

**Additional test:** `changeSinceLastReading(20, 15)` returns `-5` (also asserted in the code above).

### Solution 16: Not Equal

```js
const assert = require('node:assert/strict');

function hasNameChanged(oldName, newName) {
  return oldName !== newName;
}

assert.equal(hasNameChanged('Ana', 'Ana'), false);
assert.equal(hasNameChanged('Ana', 'Anna'), true);
assert.equal(hasNameChanged('Ana', 'ana'), true); // additional test: capital letters count
assert.equal(hasNameChanged('', ''), false); // edge case: two empty names are the same
console.log('Solution 16: all tests passed');
```

**Approach:** `!==` asks "are these different?" and evaluates to `true` or `false`. That is exactly the answer wanted, so it follows `return` directly. It always gives the opposite of `===` for the same two values.

**Dry run:**

| Step | What happens | `oldName` | `newName` | Handed back |
|---|---|---|---|---|
| 1 | call `hasNameChanged('Ana', 'ana')` | `'Ana'` | `'ana'` | |
| 2 | `oldName !== newName` compares `A` with `a`, finds a difference, answers `true` | `'Ana'` | `'ana'` | |
| 3 | `return` hands back the answer | `'Ana'` | `'ana'` | `true` |

**Time complexity:** O(n) in the worst case, where n is the length of the shorter name, because the comparison may check every character.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Two empty strings are not different. A difference in capital letters is a difference.

**Additional test:** `hasNameChanged('Ana', 'ana')` returns `true` (also asserted in the code above).

### Solution 17: Grow a String Step by Step

```js
const assert = require('node:assert/strict');

function buildFullName(firstName, middleInitial, lastName) {
  let fullName = firstName;
  fullName = fullName + ' ';
  fullName = fullName + middleInitial;
  fullName = fullName + '. ';
  fullName = fullName + lastName;
  return fullName;
}

assert.equal(buildFullName('Ada', 'L', 'Byron'), 'Ada L. Byron');
assert.equal(buildFullName('Grace', 'B', 'Hopper'), 'Grace B. Hopper');
assert.equal(buildFullName('A', 'B', 'C'), 'A B. C'); // edge case: one-letter names
assert.equal(buildFullName('Linus', 'T', 'Torvalds'), 'Linus T. Torvalds'); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** The box `fullName` is a `let` because it is replaced four times. Each assignment reads the old text, adds one piece with `+`, and stores the longer text back. Fixed pieces (`' '` and `'. '`) are in quotes; the three inputs are boxes, so they are not.

**Dry run:**

| Step | Line | `fullName` afterwards |
|---|---|---|
| 1 | `let fullName = firstName;` (call with `'Ada'`, `'L'`, `'Byron'`) | `Ada` |
| 2 | `fullName = fullName + ' ';` | `Ada ` |
| 3 | `fullName = fullName + middleInitial;` | `Ada L` |
| 4 | `fullName = fullName + '. ';` | `Ada L. ` |
| 5 | `fullName = fullName + lastName;` | `Ada L. Byron` |

**Time complexity:** O(n), where n is the number of characters in the finished name. A fixed number of joins, each copying at most n characters.

**Space complexity:** O(n) for the finished string. Only one extra box.

**Edge cases:** One-letter parts work the same way. The inputs are never changed.

**Additional test:** `buildFullName('Linus', 'T', 'Torvalds')` returns `'Linus T. Torvalds'` (also asserted in the code above).

### Solution 18: Fix the Typo

```js
const assert = require('node:assert/strict');

function priceWithTax(price, taxAmount) {
  const total = price + taxAmount;
  return total;
}

assert.equal(priceWithTax(50, 4), 54);
assert.equal(priceWithTax(0, 0), 0); // edge case: nothing to pay
assert.equal(priceWithTax(9.5, 0.5), 10); // additional test: decimals
console.log('Solution 18: all tests passed');
```

**Approach:** The error message names the culprit: `totl is not defined` means no box has the label `totl`. The box that was created is `total`, so the fix is to ask for `total`. Typos like this are very common; the cure is to compare the name in the message with the name in the declaration, letter by letter.

```text
ReferenceError: totl is not defined
```

**Dry run:**

| Step | Line | `price` | `taxAmount` | `total` |
|---|---|---|---|---|
| 1 | call `priceWithTax(50, 4)` | 50 | 4 | (none) |
| 2 | `const total = price + taxAmount;` | 50 | 4 | 54 |
| 3 | `return total;` hands back 54 | 50 | 4 | 54 |

**Time complexity:** O(1). One addition.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero price and zero tax give 0.

**Additional test:** `priceWithTax(9.5, 0.5)` returns `10` (also asserted in the code above).

### Solution 19: Fix the Frozen Box

```js
const assert = require('node:assert/strict');

function scoreAfterPenalty(startScore, penalty) {
  let score = startScore;
  score = score - penalty;
  return score;
}

assert.equal(scoreAfterPenalty(50, 5), 45);
assert.equal(scoreAfterPenalty(10, 10), 0); // edge case: the penalty wipes out the score
assert.equal(scoreAfterPenalty(7, 0), 7); // additional test: no penalty
console.log('Solution 19: all tests passed');
```

**Approach:** `const score = startScore;` sealed the box, so the next line `score = score - penalty;` was refused with the message below. The value really does change, so the box must be created with `let`. (A second possible fix is to skip the second box entirely and return `startScore - penalty`.)

```text
TypeError: Assignment to constant variable.
```

**Dry run:**

| Step | Line | `startScore` | `penalty` | `score` |
|---|---|---|---|---|
| 1 | call `scoreAfterPenalty(50, 5)` | 50 | 5 | (none) |
| 2 | `let score = startScore;` | 50 | 5 | 50 |
| 3 | `score = score - penalty;` | 50 | 5 | 45 |
| 4 | `return score;` hands back 45 | 50 | 5 | 45 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A penalty equal to the score gives 0. A penalty of 0 changes nothing.

**Additional test:** `scoreAfterPenalty(7, 0)` returns `7` (also asserted in the code above).

### Solution 20: Fix the Missing Return

```js
const assert = require('node:assert/strict');

function halfOfNumber(number) {
  const half = number / 2;
  return half;
}

assert.equal(halfOfNumber(10), 5);
assert.equal(halfOfNumber(7), 3.5); // additional test: an odd number gives a decimal
assert.equal(halfOfNumber(0), 0); // edge case: half of nothing
console.log('Solution 20: all tests passed');
```

**Approach:** The body already worked out the right answer, and `console.log` showed it, but the function never handed it back, so every call evaluated to `undefined`. Adding `return half;` fixes it. The `console.log` line was removed because a function that returns its answer should not also print it. A check on the old version reports `undefined !== 5`.

**Dry run:**

| Step | Line | `number` | `half` | Handed back |
|---|---|---|---|---|
| 1 | call `halfOfNumber(10)` | 10 | (none) | |
| 2 | `const half = number / 2;` | 10 | 5 | |
| 3 | `return half;` | 10 | 5 | 5 |

**Time complexity:** O(1). One division.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero gives 0. Odd numbers give a half, which is stored exactly.

**Additional test:** `halfOfNumber(7)` returns `3.5` (also asserted in the code above).

### Solution 21: Swap Two Boxes

```js
const assert = require('node:assert/strict');

function swapAndJoin(first, second) {
  const spareBox = first;
  first = second;
  second = spareBox;
  return first + ' ' + second;
}

assert.equal(swapAndJoin('left', 'right'), 'right left');
assert.equal(swapAndJoin('tea', 'coffee'), 'coffee tea'); // additional test
assert.equal(swapAndJoin('a', 'a'), 'a a'); // edge case: equal values swap into themselves
console.log('Solution 21: all tests passed');
```

**Approach:** Copying `second` into `first` destroys the old `first`, so it is parked in `spareBox` first. Then the three moves happen in order: save, overwrite, restore. The spare is a `const` because it is filled once; `first` and `second` are input boxes and can be given new values.

**Dry run:**

| Step | Line | `first` | `second` | `spareBox` |
|---|---|---|---|---|
| 1 | call `swapAndJoin('left', 'right')` | `'left'` | `'right'` | (none) |
| 2 | `const spareBox = first;` | `'left'` | `'right'` | `'left'` |
| 3 | `first = second;` | `'right'` | `'right'` | `'left'` |
| 4 | `second = spareBox;` | `'right'` | `'left'` | `'left'` |
| 5 | `return first + ' ' + second;` | `'right'` | `'left'` | `'left'` |

**Time complexity:** O(n), where n is the length of the joined text. The three assignments are O(1) and the join builds one new string.

**Space complexity:** O(n) for the returned string, plus one extra box.

**Edge cases:** Equal inputs give equal outputs. Without the spare box, both boxes would end up holding `'right'` (see the lesson's swap example).

**Additional test:** `swapAndJoin('tea', 'coffee')` returns `'coffee tea'` (also asserted in the code above).

### Solution 22: Name Your Constants

```js
const assert = require('node:assert/strict');

function daysToMinutes(days) {
  const HOURS_PER_DAY = 24;
  const MINUTES_PER_HOUR = 60;
  return days * HOURS_PER_DAY * MINUTES_PER_HOUR;
}

assert.equal(daysToMinutes(1), 1440);
assert.equal(daysToMinutes(2), 2880); // additional test
assert.equal(daysToMinutes(0.5), 720); // edge case: half a day
assert.equal(daysToMinutes(0), 0);
console.log('Solution 22: all tests passed');
```

**Approach:** The conversion needs two facts, 24 hours in a day and 60 minutes in an hour. Naming each in a `const` box with an `UPPER_SNAKE_CASE` name means the formula reads like a sentence: days times hours-per-day times minutes-per-hour. `*` is worked out left to right, so days become hours first and then minutes.

**Dry run:** the call `daysToMinutes(2)`.

| Step | Line | `days` | `HOURS_PER_DAY` | `MINUTES_PER_HOUR` |
|---|---|---|---|---|
| 1 | call `daysToMinutes(2)` | 2 | (none) | (none) |
| 2 | `const HOURS_PER_DAY = 24;` | 2 | 24 | (none) |
| 3 | `const MINUTES_PER_HOUR = 60;` | 2 | 24 | 60 |
| 4 | `return days * HOURS_PER_DAY * MINUTES_PER_HOUR;` works out `2 * 24 = 48`, then `48 * 60 = 2880` | 2 | 24 | 60 |

**Time complexity:** O(1). Two multiplications.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** Zero days is 0 minutes. Half a day (0.5) works because 0.5 is stored exactly.

**Additional test:** `daysToMinutes(2)` returns `2880` (also asserted in the code above).

### Solution 23: Percent Off

```js
const assert = require('node:assert/strict');

function salePrice(originalPrice, percentOff) {
  const discount = originalPrice * percentOff / 100;
  return originalPrice - discount;
}

assert.equal(salePrice(80, 25), 60);
assert.equal(salePrice(50, 0), 50); // edge case: no discount
assert.equal(salePrice(40, 100), 0); // edge case: everything off
assert.equal(salePrice(19, 50), 9.5); // additional test: the answer is a decimal
console.log('Solution 23: all tests passed');
```

**Approach:** "Percent" means "out of 100", so the discount is the price times the percentage, divided by 100. `*` and `/` are worked out left to right, so no parentheses are needed. Keeping the discount in its own box makes the last line read as "price minus discount".

**Dry run:** the call `salePrice(80, 25)`.

| Step | Line | `originalPrice` | `percentOff` | `discount` |
|---|---|---|---|---|
| 1 | call `salePrice(80, 25)` | 80 | 25 | (none) |
| 2 | `const discount = originalPrice * percentOff / 100;` (80 * 25 = 2000, then 2000 / 100) | 80 | 25 | 20 |
| 3 | `return originalPrice - discount;` (80 - 20) | 80 | 25 | 20 |

**Time complexity:** O(1). One multiplication, one division, one subtraction.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 0 percent returns the original price; 100 percent returns 0. The chosen test values divide exactly, so there are no rounding surprises.

**Additional test:** `salePrice(19, 50)` returns `9.5` (also asserted in the code above).

### Solution 24: Three Independent Copies

```js
const assert = require('node:assert/strict');

function sumOfThreeCopies(start) {
  let a = start;
  let b = a;
  let c = b;
  a = a + 1;
  b = b + 2;
  c = c + 3;
  return a + b + c;
}

assert.equal(sumOfThreeCopies(10), 36);
assert.equal(sumOfThreeCopies(0), 6); // edge case: starting at zero
assert.equal(sumOfThreeCopies(-6), -12); // additional test: negative start
console.log('Solution 24: all tests passed');
```

**Approach:** Each `let` line stores a **copy** of a number, so after step 3 there are three separate boxes that each hold `start`. Each later line changes only its own box. So `a` ends at `start + 1`, `b` at `start + 2` and `c` at `start + 3`, and the sum is `3 * start + 6`. The trace table shows this directly.

**Dry run:** the call `sumOfThreeCopies(10)`.

| Step | Line | `a` | `b` | `c` |
|---|---|---|---|---|
| 1 | `let a = start;` | 10 | (none) | (none) |
| 2 | `let b = a;` | 10 | 10 | (none) |
| 3 | `let c = b;` | 10 | 10 | 10 |
| 4 | `a = a + 1;` | 11 | 10 | 10 |
| 5 | `b = b + 2;` | 11 | 12 | 10 |
| 6 | `c = c + 3;` | 11 | 12 | 13 |
| 7 | `return a + b + c;` (11 + 12 + 13) | 11 | 12 | 13 |

**Time complexity:** O(1). Six assignments and two additions.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** A start of 0 gives `1 + 2 + 3 = 6`. Negative starts work the same way, `3 * -6 + 6 = -12`.

**Additional test:** `sumOfThreeCopies(-6)` returns `-12` (also asserted in the code above).

### Solution 25: Fix the Equals Sign

```js
const assert = require('node:assert/strict');

function isSameLength(lengthA, lengthB) {
  return lengthA === lengthB;
}

assert.equal(isSameLength(5, 5), true);
assert.equal(isSameLength(5, 6), false);
assert.equal(isSameLength(0, 0), true); // edge case: zero is a value like any other
assert.equal(isSameLength(2.5, 2.5), true); // additional test: decimals
console.log('Solution 25: all tests passed');
```

**Approach:** The buggy line `lengthA = lengthB` is an **assignment**: it stores `lengthB` in the box `lengthA`, and the whole expression evaluates to the value that was stored, so the function handed back a number. The check then reported `5 !== true`. Changing `=` to `===` turns the assignment into a question that evaluates to a boolean.

```text
AssertionError [ERR_ASSERTION]: Expected values to be strictly equal:

5 !== true
```

**Dry run:** the call `isSameLength(5, 6)` with the fixed code.

| Step | What happens | `lengthA` | `lengthB` | Handed back |
|---|---|---|---|---|
| 1 | call `isSameLength(5, 6)` | 5 | 6 | |
| 2 | `lengthA === lengthB` asks "is 5 the same as 6?" and answers `false`; no box changes | 5 | 6 | |
| 3 | `return` hands back the answer | 5 | 6 | `false` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `isSameLength(0, 0)` is the sharpest test of the bug: the buggy version returns `0`, which is not `true`.

**Additional test:** `isSameLength(2.5, 2.5)` returns `true` (also asserted in the code above).

### Solution 26: Fix the Quotes

```js
const assert = require('node:assert/strict');

function welcomeMessage(userName) {
  return 'Welcome, ' + userName + '!';
}

assert.equal(welcomeMessage('Maya'), 'Welcome, Maya!');
assert.equal(welcomeMessage(''), 'Welcome, !'); // edge case: an empty name
assert.equal(welcomeMessage('Al Bo'), 'Welcome, Al Bo!'); // additional test: a name with a space
console.log('Solution 26: all tests passed');
```

**Approach:** The buggy line joined three **strings**, and the middle one, `'userName'`, was the eight letters of the box's label rather than the text inside the box. Removing the quotes turns it into a reference to the box, so the computer replaces it with the caller's name. The two fixed pieces keep their quotes because they really are text.

**Dry run:**

| Step | Piece joined | Text so far |
|---|---|---|
| 1 | `'Welcome, '` | `Welcome, ` |
| 2 | `userName` (the box holds `'Maya'`) | `Welcome, Maya` |
| 3 | `'!'` | `Welcome, Maya!` |

**Time complexity:** O(n), where n is the number of characters in the finished message (the join builds one new string).

**Space complexity:** O(n) for the returned string. No extra boxes.

**Edge cases:** An empty name gives `Welcome, !`. Names with spaces pass through unchanged.

**Additional test:** `welcomeMessage('Al Bo')` returns `'Welcome, Al Bo!'` (also asserted in the code above).

### Solution 27: Fix the Lost Result

```js
const assert = require('node:assert/strict');

function priceWithShipping(price, shipping) {
  const total = price + shipping;
  return total;
}

assert.equal(priceWithShipping(30, 5), 35);
assert.equal(priceWithShipping(0, 0), 0); // edge case: nothing to pay
assert.equal(priceWithShipping(12.5, 2.5), 15); // additional test: decimals
console.log('Solution 27: all tests passed');
```

**Approach:** The line `price + shipping;` evaluates to a number and then nothing uses it, so the answer is lost; the old code then returned the unchanged `price`. The fix gives the answer a home: store it in a `const` box and return that box. Returning the expression directly, `return price + shipping;`, is equally correct.

**Dry run:**

| Step | Line | `price` | `shipping` | `total` |
|---|---|---|---|---|
| 1 | call `priceWithShipping(30, 5)` | 30 | 5 | (none) |
| 2 | `const total = price + shipping;` | 30 | 5 | 35 |
| 3 | `return total;` hands back 35 | 30 | 5 | 35 |

**Time complexity:** O(1). One addition.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Zero shipping gives the price unchanged, which is why the buggy version passed that one test by luck. Pick tests where the answer differs from the first input.

**Additional test:** `priceWithShipping(12.5, 2.5)` returns `15` (also asserted in the code above).

### Solution 28: Empty Text Is Still Text

```js
const assert = require('node:assert/strict');

function isEmptyText(text) {
  return text === '';
}

assert.equal(isEmptyText(''), true);
assert.equal(isEmptyText(' '), false); // additional test: one space is a character
assert.equal(isEmptyText('a'), false);
assert.equal(isEmptyText('  '), false); // edge case: only spaces is still not empty
console.log('Solution 28: all tests passed');
```

**Approach:** The empty string `''` is a real value: text with zero characters. Asking whether the input `===` that value gives `true` only for text with no characters. A space is a character, so `' '` fails the test.

**Dry run:**

| Step | What happens | `text` | Handed back |
|---|---|---|---|
| 1 | call `isEmptyText(' ')` | `' '` (one space) | |
| 2 | `text === ''` compares one character with zero characters, answers `false` | `' '` | |
| 3 | `return` hands back the answer | `' '` | `false` |

**Time complexity:** O(1). The comparison stops immediately when the lengths differ.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `''` is empty; `' '` and `'  '` are not.

**Additional test:** `isEmptyText(' ')` returns `false` (also asserted in the code above).

### Solution 29: Legal Names Only

```js
const assert = require('node:assert/strict');

function priceForTwo(firstPrice, secondPrice) {
  const totalPrice = firstPrice + secondPrice;
  return totalPrice;
}

assert.equal(priceForTwo(3, 4), 7);
assert.equal(priceForTwo(2.5, 2.5), 5); // additional test: decimals
assert.equal(priceForTwo(0, 0), 0); // edge case: both prices zero
console.log('Solution 29: all tests passed');
```

**Approach:** Each broken name breaks one rule: `first price` contains a space, `2nd-price` starts with a digit and contains a hyphen, and `total-price` contains a hyphen (which JavaScript reads as "total minus price"). The fix replaces each with a camelCase name made only of letters. The names also say what each box holds, which is the convention.

```text
SyntaxError: Unexpected identifier 'price'
```

**Dry run:**

| Step | Line | `firstPrice` | `secondPrice` | `totalPrice` |
|---|---|---|---|---|
| 1 | call `priceForTwo(3, 4)` | 3 | 4 | (none) |
| 2 | `const totalPrice = firstPrice + secondPrice;` | 3 | 4 | 7 |
| 3 | `return totalPrice;` hands back 7 | 3 | 4 | 7 |

**Time complexity:** O(1). One addition.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** Names are case-sensitive, so `totalprice` would be a different box from `totalPrice`.

**Additional test:** `priceForTwo(2.5, 2.5)` returns `5` (also asserted in the code above).

### Solution 30: Check the Change

```js
const assert = require('node:assert/strict');

function isChangeCorrect(price, paid, change) {
  return paid - price === change;
}

assert.equal(isChangeCorrect(7, 10, 3), true);
assert.equal(isChangeCorrect(7, 10, 4), false);
assert.equal(isChangeCorrect(5, 5, 0), true); // edge case: exact payment, no change
assert.equal(isChangeCorrect(7, 10, 0), false); // additional test: change forgotten
console.log('Solution 30: all tests passed');
```

**Approach:** Comparisons are worked out last, so `paid - price === change` first computes `paid - price` and then asks whether that equals `change`. The whole expression is already `true` or `false`, so it follows `return` directly.

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `paid - price === change` | the call has `price` 7, `paid` 10, `change` 3 |
| 2 | `10 - 7 === 3` | the names are replaced by their values |
| 3 | `3 === 3` | the subtraction goes first |
| 4 | `true` | the comparison goes last |

**Time complexity:** O(1). One subtraction and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Paying the exact price needs change 0. Forgetting to give change (0 when 3 is due) is detected.

**Additional test:** `isChangeCorrect(7, 10, 0)` returns `false` (also asserted in the code above).

### Solution 31: Rotate Three Boxes

```js
const assert = require('node:assert/strict');

function rotateAndJoin(first, second, third) {
  const spareBox = first;
  first = second;
  second = third;
  third = spareBox;
  return first + ' ' + second + ' ' + third;
}

assert.equal(rotateAndJoin('A', 'B', 'C'), 'B C A');
assert.equal(rotateAndJoin('x', 'x', 'y'), 'x y x'); // edge case: repeated values
assert.equal(rotateAndJoin('1', '2', '3'), '2 3 1'); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** Only the old `first` is in danger: it is overwritten by the first move, so it is saved in `spareBox` before anything changes. After that every box is filled from the box to its right, which still holds its original value at that moment, and the last box receives the saved value. The order of the assignments matters: reversing them would copy already-overwritten values.

**Dry run:**

| Step | Line | `first` | `second` | `third` | `spareBox` |
|---|---|---|---|---|---|
| 1 | call `rotateAndJoin('A', 'B', 'C')` | `'A'` | `'B'` | `'C'` | (none) |
| 2 | `const spareBox = first;` | `'A'` | `'B'` | `'C'` | `'A'` |
| 3 | `first = second;` | `'B'` | `'B'` | `'C'` | `'A'` |
| 4 | `second = third;` | `'B'` | `'C'` | `'C'` | `'A'` |
| 5 | `third = spareBox;` | `'B'` | `'C'` | `'A'` | `'A'` |
| 6 | `return first + ' ' + second + ' ' + third;` | `'B'` | `'C'` | `'A'` | `'A'` |

**Time complexity:** O(n), where n is the length of the joined text. The four assignments are O(1); the join builds one new string.

**Space complexity:** O(n) for the returned string, plus one extra box.

**Edge cases:** Repeated values rotate correctly (`x x y` becomes `x y x`). Three rotations in a row would bring the values back to where they started.

**Additional test:** `rotateAndJoin('1', '2', '3')` returns `'2 3 1'` (also asserted in the code above).

### Solution 32: Store It Once

```js
const assert = require('node:assert/strict');

function totalWithTaxOnce(price, quantity, taxRate) {
  const subtotal = price * quantity;
  const tax = subtotal * taxRate;
  return subtotal + tax;
}

assert.equal(totalWithTaxOnce(10, 4, 0.25), 50);
assert.equal(totalWithTaxOnce(100, 1, 0), 100); // edge case: no tax
assert.equal(totalWithTaxOnce(8, 3, 0.5), 36); // additional test: a 50 percent tax
console.log('Solution 32: all tests passed');
```

**Approach:** `price * quantity` appeared twice in the starter. Working it out once, storing it in `subtotal`, and reusing the box saves one multiplication and gives the middle result a meaningful name. The tax is the subtotal times the rate, and the total is the subtotal plus the tax.

**Dry run:**

| Step | Line | `subtotal` | `tax` |
|---|---|---|---|
| 1 | call `totalWithTaxOnce(10, 4, 0.25)` | (none) | (none) |
| 2 | `const subtotal = price * quantity;` (10 * 4) | 40 | (none) |
| 3 | `const tax = subtotal * taxRate;` (40 * 0.25) | 40 | 10 |
| 4 | `return subtotal + tax;` (40 + 10) | 40 | 10 |

**Time complexity:** O(1). The starter did 3 multiplications and 1 addition; this version does 2 multiplications and 1 addition. Real engines are fast either way, so the saving here is tiny. The habit matters later, when the repeated work is big.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A tax rate of 0 returns the subtotal. The rate is a fraction, not a percent, so `0.25` means 25 percent.

**Additional test:** `totalWithTaxOnce(8, 3, 0.5)` returns `36` (also asserted in the code above).

### Solution 33: Right Triangle Check

```js
const assert = require('node:assert/strict');

function isRightTriangle(sideA, sideB, longestSide) {
  return sideA * sideA + sideB * sideB === longestSide * longestSide;
}

assert.equal(isRightTriangle(3, 4, 5), true);
assert.equal(isRightTriangle(2, 3, 4), false);
assert.equal(isRightTriangle(5, 12, 13), true); // additional test: another triple
assert.equal(isRightTriangle(1, 1, 1), false); // edge case: the smallest equilateral triangle
console.log('Solution 33: all tests passed');
```

**Approach:** A square is the number multiplied by itself. The comparison `===` is worked out last, so both sides are calculated first and then compared. The whole expression is already `true` or `false`, so it follows `return` directly.

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `sideA * sideA + sideB * sideB === longestSide * longestSide` | the call has 3, 4 and 5 |
| 2 | `3 * 3 + 4 * 4 === 5 * 5` | the names are replaced by their values |
| 3 | `9 + 16 === 25` | each multiplication |
| 4 | `25 === 25` | the addition |
| 5 | `true` | the comparison goes last |

**Time complexity:** O(1). Three multiplications, one addition and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `(1, 1, 1)` gives `1 + 1 === 1`, which is false. If `longestSide` were not the longest, the answer would be unreliable, so the constraints promise it is.

**Additional test:** `isRightTriangle(5, 12, 13)` returns `true` (also asserted in the code above).

### Solution 34: Order Changes the Answer

```js
const assert = require('node:assert/strict');

function orderGap(price, fee) {
  const halveThenAddFee = price / 2 + fee;
  const addFeeThenHalve = (price + fee) / 2;
  return halveThenAddFee - addFeeThenHalve;
}

assert.equal(orderGap(100, 10), 5);
assert.equal(orderGap(80, 0), 0); // edge case: with no fee the order does not matter
assert.equal(orderGap(7, 1), 0.5); // additional test: the gap is always half the fee
console.log('Solution 34: all tests passed');
```

**Approach:** Each version gets its own named box so that both can be read and checked. Version B needs parentheses, because without them `price + fee / 2` would halve only the fee. The final line returns A minus B. Trying more inputs shows the gap is always `fee / 2`: the fee is halved in version B, but paid in full in version A.

**Dry run:**

| Step | Line | `halveThenAddFee` | `addFeeThenHalve` |
|---|---|---|---|
| 1 | call `orderGap(100, 10)` | (none) | (none) |
| 2 | `const halveThenAddFee = price / 2 + fee;` (50 + 10) | 60 | (none) |
| 3 | `const addFeeThenHalve = (price + fee) / 2;` (110 / 2) | 60 | 55 |
| 4 | `return halveThenAddFee - addFeeThenHalve;` (60 - 55) | 60 | 55 |

**Time complexity:** O(1). A handful of arithmetic operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A fee of 0 makes both versions equal. All test values give exact results.

**Additional test:** `orderGap(7, 1)` returns `0.5` (also asserted in the code above).

### Solution 35: Sum Without Adding One by One

```js
const assert = require('node:assert/strict');

function sumOfFirstNumbers(count) {
  return count * (count + 1) / 2;
}

assert.equal(sumOfFirstNumbers(4), 10);
assert.equal(sumOfFirstNumbers(100), 5050);
assert.equal(sumOfFirstNumbers(0), 0); // edge case: an empty sum
assert.equal(sumOfFirstNumbers(1), 1); // additional test: a single number
console.log('Solution 35: all tests passed');
```

**Approach:** Pair the first and last numbers: `1 + count`, `2 + (count - 1)`, and so on. Every pair adds up to `count + 1`, and there are `count / 2` pairs, so the total is `count * (count + 1) / 2`. The parentheses make `count + 1` happen first. (If `count` is odd, there is a half-pair in the middle, and the formula still holds.)

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `count * (count + 1) / 2` | the call has `count` = 4 |
| 2 | `4 * (4 + 1) / 2` | the name is replaced by its value |
| 3 | `4 * 5 / 2` | the parentheses first |
| 4 | `20 / 2` | the multiplication |
| 5 | `10` | the division, and 1 + 2 + 3 + 4 is indeed 10 |

**Time complexity:** O(1). Three operations, whatever `count` is. Adding one at a time would take `count - 1` additions: O(n) in the value of `count`.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `count = 0` gives `0 * 1 / 2`, which is 0. For the allowed range (up to 10000) every step is an exact whole number.

**Additional test:** `sumOfFirstNumbers(1)` returns `1` (also asserted in the code above).

### Solution 36: Nth Term of a Pattern

```js
const assert = require('node:assert/strict');

function nthTerm(firstTerm, step, position) {
  return firstTerm + (position - 1) * step;
}

assert.equal(nthTerm(5, 3, 4), 14);
assert.equal(nthTerm(5, 3, 1), 5); // edge case: position 1 is the first term itself
assert.equal(nthTerm(10, -2, 6), 0); // additional test: a falling pattern
assert.equal(nthTerm(2, 0, 100), 2); // a pattern that never changes
console.log('Solution 36: all tests passed');
```

**Approach:** Reaching position `p` from the first term takes `p - 1` steps, each of size `step`, so the term is `firstTerm + (p - 1) * step`. The parentheses make the subtraction happen before the multiplication. One calculation replaces writing out every term.

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `firstTerm + (position - 1) * step` | the call has 5, 3 and 4 |
| 2 | `5 + (4 - 1) * 3` | the names are replaced by their values |
| 3 | `5 + 3 * 3` | the parentheses first |
| 4 | `5 + 9` | the multiplication |
| 5 | `14` | the addition, matching the pattern 5, 8, 11, 14 |

**Time complexity:** O(1). Three operations. Adding the step one at a time would take `position - 1` additions.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Position 1 means zero steps. A step of 0 repeats the first term forever. Negative steps count downwards.

**Additional test:** `nthTerm(10, -2, 6)` returns `0` (also asserted in the code above).

### Solution 37: Compound Growth by Hand

```js
const assert = require('node:assert/strict');

function balanceAfterThreeYears(startingBalance, yearlyRate) {
  let balance = startingBalance;
  balance = balance + balance * yearlyRate;
  balance = balance + balance * yearlyRate;
  balance = balance + balance * yearlyRate;
  return balance;
}

assert.equal(balanceAfterThreeYears(100, 0.5), 337.5);
assert.equal(balanceAfterThreeYears(1000, 0), 1000); // edge case: no interest
assert.equal(balanceAfterThreeYears(64, 0.25), 125); // additional test
assert.equal(balanceAfterThreeYears(8, 1), 64); // the balance doubles every year
console.log('Solution 37: all tests passed');
```

**Approach:** One `let` box holds the money. The same update line runs three times, and each run reads the **latest** balance, so the interest in year two is worked out on the year-one total. That is why the growth speeds up. A flat three-year interest on the starting balance (`100 * 0.5 * 3`) would give a smaller answer.

**Dry run:**

| Step | Line | `balance` afterwards |
|---|---|---|
| 1 | `let balance = startingBalance;` (call with 100 and 0.5) | 100 |
| 2 | year 1: `balance = balance + balance * yearlyRate;` (100 + 50) | 150 |
| 3 | year 2: the same line (150 + 75) | 225 |
| 4 | year 3: the same line (225 + 112.5) | 337.5 |
| 5 | `return balance;` | 337.5 |

**Time complexity:** O(1). Three updates, a fixed number.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A rate of 0 leaves the balance alone. The test values are exact in binary (halves, quarters), so no rounding surprises occur.

**Additional test:** `balanceAfterThreeYears(64, 0.25)` returns `125` (also asserted in the code above).

### Solution 38: Modernize and Rename

```js
const assert = require('node:assert/strict');

function discountedTotal(unitPrice, quantity, discount) {
  const subtotal = unitPrice * quantity;
  let runningTotal = subtotal;
  runningTotal = runningTotal - discount;
  return runningTotal;
}

assert.equal(discountedTotal(5, 4, 3), 17);
assert.equal(discountedTotal(10, 1, 10), 0); // edge case: the discount wipes out the total
assert.equal(discountedTotal(2.5, 2, 0.5), 4.5); // additional test: decimals
console.log('Solution 38: all tests passed');
```

**Approach:** Reading the old code line by line: `t` is filled once and never reassigned, so it becomes `const subtotal`. `r` is given a second value on the next line, so it must be `let`, and `runningTotal` says what it holds. The inputs `p`, `q` and `d` become `unitPrice`, `quantity` and `discount`. Behaviour is unchanged: the same arithmetic runs in the same order. (A shorter version, `return subtotal - discount;`, also works; the exercise is about choosing `const` or `let` correctly.)

**Dry run:**

| Step | Line | `subtotal` | `runningTotal` |
|---|---|---|---|
| 1 | call `discountedTotal(5, 4, 3)` | (none) | (none) |
| 2 | `const subtotal = unitPrice * quantity;` | 20 | (none) |
| 3 | `let runningTotal = subtotal;` | 20 | 20 |
| 4 | `runningTotal = runningTotal - discount;` (20 - 3) | 20 | 17 |
| 5 | `return runningTotal;` | 20 | 17 |

**Time complexity:** O(1). Two arithmetic operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A discount equal to the subtotal gives 0. Using `const` for `runningTotal` would fail with `Assignment to constant variable.`

**Additional test:** `discountedTotal(2.5, 2, 0.5)` returns `4.5` (also asserted in the code above).

### Solution 39: Percent Change

```js
const assert = require('node:assert/strict');

function percentChange(oldValue, newValue) {
  const difference = newValue - oldValue;
  const fraction = difference / oldValue;
  const percent = fraction * 100;
  return percent;
}

assert.equal(percentChange(50, 75), 50);
assert.equal(percentChange(80, 60), -25);
assert.equal(percentChange(200, 200), 0); // edge case: no change
assert.equal(percentChange(8, 7), -12.5); // additional test: a decimal answer
console.log('Solution 39: all tests passed');
```

**Approach:** Three small steps, each in a named box: how much it changed, how big that is compared with the **starting** value, and that fraction expressed per hundred. Naming the steps keeps the order of subtract, divide, multiply clear. A change relative to the old value is the standard meaning of "percent change".

**Dry run:** the call `percentChange(80, 60)`.

| Step | Line | `difference` | `fraction` | `percent` |
|---|---|---|---|---|
| 1 | call `percentChange(80, 60)` | (none) | (none) | (none) |
| 2 | `const difference = newValue - oldValue;` (60 - 80) | -20 | (none) | (none) |
| 3 | `const fraction = difference / oldValue;` (-20 / 80) | -20 | -0.25 | (none) |
| 4 | `const percent = fraction * 100;` | -20 | -0.25 | -25 |
| 5 | `return percent;` | -20 | -0.25 | -25 |

**Time complexity:** O(1). One subtraction, one division, one multiplication.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** No change gives 0. `oldValue` of 0 is excluded because it would mean dividing by zero. The test values (halves, quarters, eighths) are exact in binary.

**Additional test:** `percentChange(8, 7)` returns `-12.5` (also asserted in the code above).

### Solution 40: Compare Ratios Exactly

```js
const assert = require('node:assert/strict');

function isSameUnitPrice(priceA, sizeA, priceB, sizeB) {
  return priceA * sizeB === priceB * sizeA;
}

assert.equal(isSameUnitPrice(3, 4, 6, 8), true);
assert.equal(isSameUnitPrice(2, 5, 3, 7), false);
assert.equal(isSameUnitPrice(0, 3, 0, 9), true); // edge case: both packs are free
assert.equal(isSameUnitPrice(5, 2, 10, 4), true); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** `priceA / sizeA === priceB / sizeB` becomes `priceA * sizeB === priceB * sizeA` after multiplying both sides by both sizes. Multiplying whole numbers gives exact whole numbers, there is no division by zero to worry about, and one comparison finishes the job. With whole numbers division would work too; cross-multiplying is the habit that stays safe with other numbers.

**Dry run:**

| Step | Expression now | What was worked out |
|---|---|---|
| 1 | `priceA * sizeB === priceB * sizeA` | the call has 3, 4, 6 and 8 |
| 2 | `3 * 8 === 6 * 4` | the names are replaced by their values |
| 3 | `24 === 24` | the two multiplications |
| 4 | `true` | the comparison goes last |

**Time complexity:** O(1). Two multiplications and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Two free packs (price 0) have the same unit price. The sizes are positive by the constraints.

**Additional test:** `isSameUnitPrice(5, 2, 10, 4)` returns `true` (also asserted in the code above).

### Solution 41: Shuffle Puzzle

```js
const assert = require('node:assert/strict');

function shufflePuzzle(first, second, third) {
  let spareBox = first; // swap 1: first and second
  first = second;
  second = spareBox;

  spareBox = second; // swap 2: second and third
  second = third;
  third = spareBox;

  spareBox = first; // swap 3: first and third
  first = third;
  third = spareBox;

  return first + ' ' + second + ' ' + third;
}

assert.equal(shufflePuzzle('A', 'B', 'C'), 'A C B');
assert.equal(shufflePuzzle('x', 'y', 'z'), 'x z y'); // additional test
assert.equal(shufflePuzzle('p', 'p', 'q'), 'p q p'); // edge case: repeated values
console.log('Solution 41: all tests passed');
```

**Approach:** Each swap is the three-line spare-box pattern. The spare is a `let` because it is refilled for every swap. The values are always read from the boxes **as they are at that moment**, so the trace table after each swap is the reliable way to check the work.

**Dry run:** the call `shufflePuzzle('A', 'B', 'C')`, one row per swap.

| After | `first` | `second` | `third` | `spareBox` |
|---|---|---|---|---|
| the call starts | `'A'` | `'B'` | `'C'` | (none) |
| swap 1 (`first` and `second`) | `'B'` | `'A'` | `'C'` | `'A'` |
| swap 2 (`second` and `third`) | `'B'` | `'C'` | `'A'` | `'A'` |
| swap 3 (`first` and `third`) | `'A'` | `'C'` | `'B'` | `'B'` |
| `return` joins them | `'A'` | `'C'` | `'B'` | `'B'` |

**Time complexity:** O(n), where n is the length of the joined text. Nine assignments are O(1); the join builds one new string.

**Space complexity:** O(n) for the returned string, plus one extra box.

**Edge cases:** Equal values stay equal wherever they land. In effect the three swaps equal one swap of `second` and `third`, which the answers confirm.

**Additional test:** `shufflePuzzle('x', 'y', 'z')` returns `'x z y'` (also asserted in the code above).

### Solution 42: Swap Without a Temp

```js
const assert = require('node:assert/strict');

function printSwappedNumbers(first, second) {
  first = first + second; // first now holds the sum of both numbers
  second = first - second; // sum minus the old second leaves the old first
  first = first - second; // sum minus the old first leaves the old second
  console.log(first, second);
}

// Test helper (ready-made): runs fn and returns the lines it printed instead of showing them.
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

assert.equal(captureLogs(() => printSwappedNumbers(3, 5)).join('\n'), '5 3');
assert.equal(captureLogs(() => printSwappedNumbers(10, -4)).join('\n'), '-4 10'); // additional test
assert.equal(captureLogs(() => printSwappedNumbers(7, 7)).join('\n'), '7 7'); // edge case: equal numbers
console.log('Solution 42: all tests passed');
```

**Approach:** After step 1, `first` holds the sum, which contains the information of both numbers. Subtracting the old `second` from the sum leaves the old `first`, and subtracting that from the sum leaves the old `second`. No extra box is needed. The function prints with one `console.log` and returns nothing; the test collects the printed line with the `captureLogs` helper (treat it as a ready-made tool).

**Dry run:** the call `printSwappedNumbers(3, 5)`.

| Step | Line | `first` | `second` |
|---|---|---|---|
| 1 | the call starts | 3 | 5 |
| 2 | `first = first + second;` (3 + 5) | 8 | 5 |
| 3 | `second = first - second;` (8 - 5) | 8 | 3 |
| 4 | `first = first - second;` (8 - 3) | 5 | 3 |
| 5 | `console.log(first, second);` prints `5 3` | 5 | 3 |

**Time complexity:** O(1). Three arithmetic operations and one print.

**Space complexity:** O(1) auxiliary. No extra boxes at all.

**Edge cases:** Equal numbers (`7` and `7`) work. Negative numbers work (`10` and `-4`). With enormous numbers the sum could lose accuracy, which the constraints avoid. A spare box (Problem 21) is the clearer choice in ordinary code and works for any type of value.

**Additional test:** `printSwappedNumbers(10, -4)` prints `-4 10` (also asserted in the code above).

### Solution 43: Horner's Method

```js
const assert = require('node:assert/strict');

function evaluateCubic(a, b, c, d, x) {
  let result = a;
  result = result * x + b;
  result = result * x + c;
  result = result * x + d;
  return result;
}

assert.equal(evaluateCubic(2, 3, 4, 5, 1), 14);
assert.equal(evaluateCubic(1, 0, 0, 0, 3), 27); // additional test: 3 cubed
assert.equal(evaluateCubic(2, 3, 4, 5, 0), 5); // edge case: x = 0 leaves only the last coefficient
assert.equal(evaluateCubic(1, -3, 3, -1, 2), 1); // (x - 1) cubed at x = 2
console.log('Solution 43: all tests passed');
```

**Approach:** Regroup `a*x³ + b*x² + c*x + d` as `((a*x + b)*x + c)*x + d`. Evaluating from the inside out, `result` starts at `a`, and each line multiplies it by `x` and adds the next coefficient. The direct version works out `x*x*x` and `x*x` separately (6 multiplications); this version reuses the running value (3 multiplications).

**Dry run:** the call `evaluateCubic(2, 3, 4, 5, 1)`.

| Step | Line | `result` |
|---|---|---|
| 1 | `let result = a;` | 2 |
| 2 | `result = result * x + b;` (2 * 1 + 3) | 5 |
| 3 | `result = result * x + c;` (5 * 1 + 4) | 9 |
| 4 | `result = result * x + d;` (9 * 1 + 5) | 14 |
| 5 | `return result;` | 14 |

**Time complexity:** O(1) for a cubic: 3 multiplications and 3 additions, against 6 and 3 for the direct form. For a polynomial of degree n, Horner uses n multiplications where the direct form needs about n(n+1)/2, so the saving grows with n.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** `x = 0` leaves `d`. Zero coefficients are fine. Negative values work (`(x - 1)` cubed at 2 is 1).

**Additional test:** `evaluateCubic(1, 0, 0, 0, 3)` returns `27` (also asserted in the code above).

### Solution 44: Online Average

```js
const assert = require('node:assert/strict');

function updatedAverage(currentAverage, countSoFar, newValue) {
  const oldSum = currentAverage * countSoFar;
  const newSum = oldSum + newValue;
  const newCount = countSoFar + 1;
  return newSum / newCount;
}

assert.equal(updatedAverage(15, 2, 30), 20);
assert.equal(updatedAverage(0, 0, 8), 8); // edge case: the very first number
assert.equal(updatedAverage(10, 1, 20), 15); // additional test
assert.equal(updatedAverage(4, 4, 4), 4); // a value equal to the average changes nothing
console.log('Solution 44: all tests passed');
```

**Approach:** An average is a sum divided by a count. The old sum is not stored, but it can be rebuilt: average times count. Add the new number, count one more, and divide. The program therefore needs only two remembered numbers (the average and the count) however many values have arrived. This idea of updating a summary instead of storing everything is used again in later DSA topics.

**Dry run:** the call `updatedAverage(15, 2, 30)`.

| Step | Line | `oldSum` | `newSum` | `newCount` |
|---|---|---|---|---|
| 1 | the call starts | (none) | (none) | (none) |
| 2 | `const oldSum = currentAverage * countSoFar;` (15 * 2) | 30 | (none) | (none) |
| 3 | `const newSum = oldSum + newValue;` (30 + 30) | 30 | 60 | (none) |
| 4 | `const newCount = countSoFar + 1;` | 30 | 60 | 3 |
| 5 | `return newSum / newCount;` (60 / 3) | 30 | 60 | 3 |

**Time complexity:** O(1). A fixed number of operations, no matter how many values came before.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** With a count of 0 the old sum is `0 * 0 = 0`, so the new average is the new value. A new value equal to the current average leaves the average unchanged. The test values are exact; with other decimals the next lessons explain possible rounding.

**Additional test:** `updatedAverage(10, 1, 20)` returns `15` (also asserted in the code above).

### Solution 45: Fibonacci by Hand

```js
const assert = require('node:assert/strict');

function fibonacciAfterFiveSteps(first, second) {
  let previous = first;
  let current = second;

  let next = previous + current; // step 1
  previous = current;
  current = next;

  next = previous + current; // step 2
  previous = current;
  current = next;

  next = previous + current; // step 3
  previous = current;
  current = next;

  next = previous + current; // step 4
  previous = current;
  current = next;

  next = previous + current; // step 5
  previous = current;
  current = next;

  return current;
}

assert.equal(fibonacciAfterFiveSteps(0, 1), 8);
assert.equal(fibonacciAfterFiveSteps(5, 5), 65);
assert.equal(fibonacciAfterFiveSteps(0, 0), 0); // edge case: all zeros stay zero
assert.equal(fibonacciAfterFiveSteps(2, 1), 18); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** One step is three lines: work out `next` from the pair, slide `previous` forward to `current`'s value, then slide `current` forward to `next`. The order matters: `previous = current` must happen **before** `current = next`, or the old `current` is lost. Five copies of the step give five slides. It is long on purpose: copying a step by hand is exactly the repetition that loops will remove.

**Dry run:** the call `fibonacciAfterFiveSteps(0, 1)`, one row per step.

| After | `previous` | `current` | `next` |
|---|---|---|---|
| the call starts | 0 | 1 | (none) |
| step 1 | 1 | 1 | 1 |
| step 2 | 1 | 2 | 2 |
| step 3 | 2 | 3 | 3 |
| step 4 | 3 | 5 | 5 |
| step 5 | 5 | 8 | 8 |

**Time complexity:** O(1) for exactly five steps. With a loop that repeated n steps, it would be O(n) time and still O(1) space, because only three boxes are ever used.

**Space complexity:** O(1) auxiliary. Three extra boxes: `previous`, `current` and `next`.

**Edge cases:** Inputs of `0` and `0` give `0` throughout. Starting from `(0, 1)` gives the Fibonacci number 8, which is the sixth in the sequence 1, 1, 2, 3, 5, 8.

**Additional test:** `fibonacciAfterFiveSteps(2, 1)` returns `18` (also asserted in the code above).

### Solution 46: Work Backwards

```js
const assert = require('node:assert/strict');

function thoughtOfNumber(answer) {
  const beforeDoubling = answer / 2; // undoes: double the result
  const beforeSubtracting = beforeDoubling + 4; // undoes: subtract 4
  return beforeSubtracting / 3; // undoes: triple it
}

// The puzzle itself, used only to check the answer by running the steps forwards.
function runPuzzleForwards(number) {
  const tripled = number * 3;
  const reduced = tripled - 4;
  return reduced * 2;
}

assert.equal(thoughtOfNumber(22), 5);
assert.equal(thoughtOfNumber(-8), 0); // edge case: the starting number was zero
assert.equal(runPuzzleForwards(thoughtOfNumber(-14)), -14); // additional test: a round trip
assert.equal(thoughtOfNumber(runPuzzleForwards(7)), 7); // the round trip the other way
console.log('Solution 46: all tests passed');
```

**Approach:** The puzzle did three things in order: triple, subtract 4, double. The last thing done must be undone first, so the steps are undone in reverse order, each with its opposite: halve, add 4, divide by 3. Naming each box after the value **before** the step it undoes keeps the reverse order readable. The helper `runPuzzleForwards` proves the answer by going forwards again.

**Dry run:** the call `thoughtOfNumber(22)`.

| Step | Line | `beforeDoubling` | `beforeSubtracting` |
|---|---|---|---|
| 1 | the call starts with `answer` = 22 | (none) | (none) |
| 2 | `const beforeDoubling = answer / 2;` (22 / 2) | 11 | (none) |
| 3 | `const beforeSubtracting = beforeDoubling + 4;` (11 + 4) | 11 | 15 |
| 4 | `return beforeSubtracting / 3;` (15 / 3) hands back 5 | 11 | 15 |

**Time complexity:** O(1). Three arithmetic operations.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A starting number of 0 gives the final answer -8, and the function maps -8 back to 0. Negative starting numbers work too, as the round-trip test shows.

**Additional test:** `runPuzzleForwards(thoughtOfNumber(-14))` returns `-14` (also asserted in the code above).

### Solution 47: Checkout Pipeline

```js
const assert = require('node:assert/strict');

function checkoutTotal(unitPrice, quantity, discountPercent, taxPercent) {
  let amount = unitPrice * quantity;
  amount = amount - amount * discountPercent / 100;
  amount = amount + amount * taxPercent / 100;
  return amount;
}

assert.equal(checkoutTotal(25, 4, 10, 20), 108);
assert.equal(checkoutTotal(10, 3, 0, 0), 30); // edge case: no discount and no tax
assert.equal(checkoutTotal(8, 5, 50, 25), 25); // additional test: 40, then 20, then 25
assert.equal(checkoutTotal(20, 1, 25, 0), 15);
console.log('Solution 47: all tests passed');
```

**Approach:** One `let` box follows the bill through three stages. Each stage reads the **latest** `amount`, so the tax in stage 3 is charged on the already discounted price. Swapping stages 2 and 3 would charge tax on the full price and give a different answer, which is why the order is part of the problem.

**Dry run:** the call `checkoutTotal(25, 4, 10, 20)`.

| Step | Line | `amount` afterwards |
|---|---|---|
| 1 | `let amount = unitPrice * quantity;` (25 * 4) | 100 |
| 2 | `amount = amount - amount * discountPercent / 100;` (100 - 10) | 90 |
| 3 | `amount = amount + amount * taxPercent / 100;` (90 + 18) | 108 |
| 4 | `return amount;` | 108 |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 0 percent for both gives the plain subtotal. A 100 percent discount gives 0, and the tax on 0 is 0.

**Additional test:** `checkoutTotal(8, 5, 50, 25)` returns `25` (also asserted in the code above).

### Solution 48: Frame Area

```js
const assert = require('node:assert/strict');

function frameArea(outerWidth, outerHeight, borderThickness) {
  const outerArea = outerWidth * outerHeight;
  const innerWidth = outerWidth - 2 * borderThickness;
  const innerHeight = outerHeight - 2 * borderThickness;
  const innerArea = innerWidth * innerHeight;
  return outerArea - innerArea;
}

assert.equal(frameArea(10, 8, 1), 32);
assert.equal(frameArea(5, 4, 0), 0); // edge case: no border
assert.equal(frameArea(6, 6, 3), 36); // edge case: the border fills the whole picture
assert.equal(frameArea(6, 6, 2), 32); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** The frame is whatever is left when the opening is removed from the outer rectangle. The border appears on **both** sides of each direction, so the opening is `2 * borderThickness` smaller in width and in height. `2 * borderThickness` is worked out before the subtraction because `*` comes before `-`. Naming each measurement keeps the arithmetic checkable.

**Dry run:** the call `frameArea(10, 8, 1)`.

| Step | Line | `outerArea` | `innerWidth` | `innerHeight` | `innerArea` |
|---|---|---|---|---|---|
| 1 | the call starts | (none) | (none) | (none) | (none) |
| 2 | `const outerArea = outerWidth * outerHeight;` | 80 | (none) | (none) | (none) |
| 3 | `const innerWidth = outerWidth - 2 * borderThickness;` (10 - 2) | 80 | 8 | (none) | (none) |
| 4 | `const innerHeight = outerHeight - 2 * borderThickness;` (8 - 2) | 80 | 8 | 6 | (none) |
| 5 | `const innerArea = innerWidth * innerHeight;` | 80 | 8 | 6 | 48 |
| 6 | `return outerArea - innerArea;` (80 - 48) | 80 | 8 | 6 | 48 |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary. Four extra boxes.

**Edge cases:** No border gives 0. A border of half the side leaves an opening of size 0, so the frame is the whole rectangle.

**Additional test:** `frameArea(6, 6, 2)` returns `32` (also asserted in the code above).

### Solution 49: Weighted Final Grade

```js
const assert = require('node:assert/strict');

function finalGrade(examScore, projectScore, examWeight) {
  const projectWeight = 1 - examWeight;
  return examScore * examWeight + projectScore * projectWeight;
}

assert.equal(finalGrade(60, 100, 0.25), 90);
assert.equal(finalGrade(90, 70, 1), 90); // edge case: only the exam counts
assert.equal(finalGrade(88, 12, 0.75), 69); // additional test
assert.equal(finalGrade(80, 100, 0.5), 90);
console.log('Solution 49: all tests passed');
```

**Approach:** The two weights share the whole grade, so they add up to 1 and the project's weight is `1 - examWeight`. The grade adds each score multiplied by its own weight. The multiplications are worked out before the addition, so no parentheses are needed. The allowed weights (quarters) are stored exactly, so the answers are exact.

**Dry run:** the call `finalGrade(60, 100, 0.25)`.

| Step | What happens | `examWeight` | `projectWeight` |
|---|---|---|---|
| 1 | the call starts | 0.25 | (none) |
| 2 | `const projectWeight = 1 - examWeight;` (1 - 0.25) | 0.25 | 0.75 |
| 3 | `examScore * examWeight` is 60 * 0.25 = 15; `projectScore * projectWeight` is 100 * 0.75 = 75 | 0.25 | 0.75 |
| 4 | `return` hands back 15 + 75 | 0.25 | 0.75 |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A weight of 1 means the project counts for nothing; a weight of 0 means the exam counts for nothing. For other decimals, tiny rounding differences are possible (see the next lessons).

**Additional test:** `finalGrade(88, 12, 0.75)` returns `69` (also asserted in the code above).

### Solution 50: Receipt Printer

```js
const assert = require('node:assert/strict');

function printReceipt(itemName, unitPrice, quantity) {
  const TAX_RATE = 0.25;
  const subtotal = unitPrice * quantity;
  const total = subtotal + subtotal * TAX_RATE;
  console.log('Item:', itemName);
  console.log('Subtotal:', subtotal);
  console.log('Total with tax:', total);
  return total;
}

// Test helper (ready-made): runs fn and returns the lines it printed instead of showing them.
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

// Runs printReceipt once, and checks both what it printed and what it returned.
function checkReceipt(itemName, unitPrice, quantity, expectedText, expectedTotal) {
  let returnedTotal;
  const lines = captureLogs(() => {
    returnedTotal = printReceipt(itemName, unitPrice, quantity);
  });
  assert.equal(lines.join('\n'), expectedText);
  assert.equal(returnedTotal, expectedTotal);
}

checkReceipt('Pen', 2, 10, 'Item: Pen\nSubtotal: 20\nTotal with tax: 25', 25);
checkReceipt('Gum', 1, 0, 'Item: Gum\nSubtotal: 0\nTotal with tax: 0', 0); // edge case: nothing bought
checkReceipt('Book', 12, 4, 'Item: Book\nSubtotal: 48\nTotal with tax: 60', 60);
assert.equal(captureLogs(() => printReceipt('Tea', 3, 2)).join('\n'), 'Item: Tea\nSubtotal: 6\nTotal with tax: 7.5'); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** Do all the calculating first, in named boxes, and then print and return. The tax rate is a fixed fact, so it is a `const` in `UPPER_SNAKE_CASE` rather than a bare `0.25`. Printing is for people reading the screen and `return` is for the code that called the function, and this function serves both. The test helper `checkReceipt` captures the printed lines with `captureLogs` (ready-made) and also checks the returned value. Treat both helpers as tools for now.

**Dry run:** the call `printReceipt('Pen', 2, 10)`.

| Step | Line | `subtotal` | `total` | Printed |
|---|---|---|---|---|
| 1 | the call starts | (none) | (none) | |
| 2 | `const subtotal = unitPrice * quantity;` (2 * 10) | 20 | (none) | |
| 3 | `const total = subtotal + subtotal * TAX_RATE;` (20 + 5) | 20 | 25 | |
| 4 | the three `console.log` lines | 20 | 25 | `Item: Pen`, `Subtotal: 20`, `Total with tax: 25` |
| 5 | `return total;` | 20 | 25 | |

**Time complexity:** O(1) for the arithmetic. Printing costs time proportional to the length of the printed text.

**Space complexity:** O(1) auxiliary. Three extra boxes.

**Edge cases:** Buying nothing prints zeros and returns 0. The test values are exact; other decimal prices can carry tiny rounding differences, as the next lessons explain.

**Additional test:** `printReceipt('Tea', 3, 2)` prints `Total with tax: 7.5` (also asserted in the code above).

