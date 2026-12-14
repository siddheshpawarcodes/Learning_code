# Scope and Arrow Functions: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Functions](../09-functions/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Say which names a line of code can see, by following the **scope chain** from block to function to global.
- Use **block scope** (`let` and `const` inside braces) and **function scope**, and declare a variable outside a block when you need it after the block.
- Predict what **shadowing** does, and fix code where an inner name hides an outer one by accident.
- Explain why `var` leaks out of blocks, and write `let` and `const` instead.
- Predict **hoisting** and **temporal dead zone** behaviour, and fix code that uses a name before its line.
- Write **closures**: functions that remember private variables, such as counters, running totals and small state machines.
- Write **arrow functions** with block bodies and implicit returns, with zero, one or several parameters, and arrows that return arrows.
- Choose between an arrow function and a function declaration, and give a reason.

## The concept in brief

**Scope** is the region of code where a name can be used. JavaScript looks for a name in the current scope first, then in each enclosing scope, and the first match wins; it never looks inward. `let` and `const` live in the nearest pair of braces (**block scope**), and `var` ignores blocks. An inner declaration with the same name **shadows** the outer one. Declarations are **hoisted**: function declarations are ready from the start, `var` starts as `undefined`, and `let` and `const` are locked until their line runs. A **closure** is a function that keeps access to the variables around where it was created. An **arrow function** is a short function expression: `(a, b) => a + b`. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const TAX = 0.25;                    global: visible everywhere in the file
function f(x) { const y = 1; }       x and y are local to f; they vanish when f returns
if (ok) { const z = 2; }             z exists only inside these braces
let total = 0; if (ok) { total = 5; }   declare outside, assign inside, use after the block
const t = (a, b) => a + b;           arrow, implicit return (no braces, no return)
const t = (a, b) => { return a + b; };  arrow with a body: braces need return
const t = n => n * 2;                one plain parameter: parentheses optional
const t = () => 10;                  no parameters: empty parentheses required
function make() { let c = 0; return () => { c = c + 1; return c; }; }   a closure
typeof someName                      'undefined' for a name that is not visible (no crash)
```

**Testing visibility.** The checks in this topic are plain `assert.equal` lines. To check that a name is *not* visible from where you stand, ask `typeof name`: it answers `'undefined'` instead of crashing. Example: `assert.equal(typeof area, 'undefined');`.

**Closures need two steps to test.** Call the outer function once and keep what it returns, then call that result:

```js
const counter = makeClickCounter();
assert.equal(counter(), 1);
assert.equal(counter(), 2);
```

**Prediction problems.** A few problems give you finished code and ask what it returns. Work it out by hand on paper (draw the rooms), type your answer into the `predict...` function, and only then run the checks. Calling the puzzle function inside your answer defeats the point.

**Starter code with bugs.** Fix-it problems give code that is wrong on purpose. Read the error message from the top, find the line, and decide which scope rule was broken.

## Worked examples

### Worked Example 1: A Ticket Machine

**Restate the task.** A theatre hands out numbered tickets such as `A-1`, `A-2`, `A-3`. Each queue has its own prefix letter and its own numbering. Write `makeTicketMachine(prefix)` that returns a function. Each call to the returned function gives the next ticket of that queue.

**Inputs and output.** Input: `prefix`, a string. Output: a function that takes no input and returns a string such as `'A-1'`.

**Solve it by hand first.** For machine `A`: first call `A-1`, second `A-2`. For a second machine `B`: its first call is `B-1`, not `B-3`, because it has its own count. So each machine needs (1) a remembered `prefix`, which is a parameter, and (2) a remembered counter that changes.

**Plan in pseudocode.**

```text
makeTicketMachine(prefix):
    issued = 0                      (private box, made once per machine)
    return a function that:
        issued = issued + 1
        return prefix + '-' + issued
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function makeTicketMachine(prefix) {
  let issued = 0;
  return () => {
    issued = issued + 1;
    return prefix + '-' + issued;
  };
}

const queueA = makeTicketMachine('A');
const queueB = makeTicketMachine('B');
assert.equal(queueA(), 'A-1');
assert.equal(queueA(), 'A-2');
assert.equal(queueB(), 'B-1');
assert.equal(queueA(), 'A-3');
console.log('makeTicketMachine works');
```

```output
makeTicketMachine works
```

**Trace of the five calls.** Each machine owns its own `issued` box.

| Step | Call | `issued` in A | `issued` in B | Returned |
|---|---|---|---|---|
| 1 | `makeTicketMachine('A')` | 0 | (none) | the inner arrow |
| 2 | `makeTicketMachine('B')` | 0 | 0 | a second inner arrow |
| 3 | `queueA()` | 1 | 0 | `'A-1'` |
| 4 | `queueA()` | 2 | 0 | `'A-2'` |
| 5 | `queueB()` | 2 | 1 | `'B-1'` |

**Why this shape?** The box `issued` must live in `makeTicketMachine`, which runs once per machine. If it lived inside the returned arrow, every call would rebuild it at 0 and every ticket would be number 1.

### Worked Example 2: Reading a Scope Puzzle by Hand

**Restate the task.** Say what `puzzle()` returns without running it.

```js
const size = 5;

function puzzle() {
  const size = 2;
  function grow() {
    return size * 10;
  }
  if (size > 1) {
    const size = 7;
    return grow() + size;
  }
  return 0;
}
```

**Method.** For every use of a name, start in the innermost room and walk outward until a box with that label is found. Write down the room it came from.

| Line | Name used | Rooms searched | Found in | Value |
|---|---|---|---|---|
| `size > 1` | `size` | `puzzle` | `puzzle`'s own `size` | 2 |
| `size * 10` inside `grow` | `size` | `grow`, then `puzzle` | `puzzle`'s `size` | 2 |
| `grow() + size` | `size` | the `if` block | the block's own `size` | 7 |

`grow()` is 20 (the `size` it sees is the one from the room where `grow` was written, which is 2) and `size` in the return line is 7, so `puzzle()` returns `27`. The global `size = 5` is never used: every lookup finds a closer box first.

```js
const assert = require('node:assert/strict');

const size = 5;

function puzzle() {
  const size = 2;
  function grow() {
    return size * 10;
  }
  if (size > 1) {
    const size = 7;
    return grow() + size;
  }
  return 0;
}

assert.equal(puzzle(), 27);
assert.equal(size, 5);
console.log('puzzle() is', puzzle());
```

```output
puzzle() is 27
```

**Check the habit.** The answer was found with the table first and the computer second. If your prediction and the computer disagree, one of your table rows is wrong, and finding which one is the whole lesson.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C7 to C9 and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each. Later problems combine them.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand**, drawing the rooms (scopes) when functions sit inside functions.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one `assert.equal(...)` line per example.
   - Write your code at the `TODO`, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the solution, compare it, and read the trace table.
4. **Tick the Practice status boxes** as you go.
5. **Give each file its own names.** Solutions run as separate programs, but if you put several problems in one file, unique function names avoid clashes.
6. **Decimals.** The examples use numbers that a computer stores exactly (whole numbers, halves, quarters), so `assert.equal` behaves.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Read the Outer Constant | Beginner | a function reads a global constant |
| 2 | A Parameter Hides the Outer Name | Beginner | shadowing by a parameter |
| 3 | A Box Inside the Function | Beginner | function-local variables are invisible outside |
| 4 | A Box Inside the Braces | Beginner | block-scoped `const`, outer `let` |
| 5 | The Loop's Own Counter | Beginner | a `for (let ...)` counter vanishes after the loop |
| 6 | Helper Below, Caller Above | Beginner | function declarations are hoisted |
| 7 | The First Arrow | Beginner | arrow with a block body and `return` |
| 8 | Arrow With an Implicit Return | Beginner | arrow without braces |
| 9 | No Parameters, Empty Parentheses | Beginner | zero-parameter arrow |
| 10 | One Parameter, No Parentheses | Beginner | bare single-parameter arrow |
| 11 | A Counter That Remembers | Beginner | a closure with a private counter |
| 12 | Remember the Tip | Beginner | a closure remembering a parameter |
| 13 | Inner Function Reads Outer Locals | Beginner | a nested function uses the enclosing function's boxes |
| 14 | Predict the Shadow | Beginner | predicting shadowing |
| 15 | Fix the Vanishing Loop Variable | Beginner | declare before the loop to use after it |
| 16 | Fix the Missing Return in an Arrow | Beginner | braces need `return` |
| 17 | Pass It In, Do Not Peek | Beginner | one function cannot see another's locals |
| 18 | Arrow With a Default Parameter | Beginner | default values in arrows |
| 19 | Remember the Last Value | Beginner | a closure that stores a value and reports it |
| 20 | Fix the Too-Early Arrow | Beginner | a `const` arrow is not hoisted |
| 21 | Countdown That Stops at Zero | Basic | a closure that returns the old value, then updates |
| 22 | Running Total Keeper | Basic | a closure whose inner function takes input |
| 23 | Private Balance | Basic | a closure with a guard condition |
| 24 | Keep the Counters Apart | Basic | move shared state into the factory |
| 25 | Fix the Accidental Shadow | Basic | an inner `let` hiding an accumulator |
| 26 | Predict Three Nested Scopes | Basic | tracing lookups through three rooms |
| 27 | Range Checker Factory | Basic | a closure remembering two parameters |
| 28 | Catch the Accidental Global | Basic | assignment without a declaration |
| 29 | Arrow With Early Returns | Basic | a block-bodied arrow with several returns |
| 30 | Make It Pure | Basic | replacing an outer variable with parameters and returns |
| 31 | Fibonacci Stepper | Intermediate | a closure holding a previous and current pair |
| 32 | Running Maximum | Intermediate | a closure tracking the best value so far |
| 33 | Running Average | Intermediate | a closure keeping a sum and a count |
| 34 | Fix the Self-Reference | Intermediate | the temporal dead zone with shadowing |
| 35 | Sentence Builder | Intermediate | a closure that grows a string |
| 36 | Arrow Returns an Arrow | Intermediate | a function that returns a function, in arrow form |
| 37 | Modernize the Old Code | Intermediate | `var` and function expressions to `const`, `let` and arrows |
| 38 | Predict var Versus let in a Loop | Intermediate | closures capturing a loop counter |
| 39 | Fix the Shared Loop Box | Intermediate | one shared `var` box versus a box per pass |
| 40 | Cache the Last Square | Intermediate | remembering the last answer to skip repeated work |
| 41 | Prime Generator | Medium | a closure as a number generator |
| 42 | Sum of the Last Three | Medium | a three-variable sliding window |
| 43 | Bracket Depth Tracker | Medium | a stack depth counter with a sticky failure |
| 44 | Shared Cash Drawer | Medium | two inner functions sharing one box |
| 45 | Predict the Hoisting Puzzle | Medium | hoisting of functions and `var` |
| 46 | Collatz Stepper | Medium | a closure as a state machine |
| 47 | Score Keeper With a Winner | Medium | a closure with a number and a finished state |
| 48 | Three Levels Deep | Medium | arrows nested three deep |
| 49 | Streak Tracker | Medium | a closure remembering the previous value |
| 50 | Three Bugs, One Function | Medium | an accidental global, a shadow and a too-early arrow together |

## Problems

### Problem 01: Read the Outer Constant

- **Difficulty:** Beginner
- **Concepts:** global scope, scope chain, `const`
- **Problem description:** A shop uses one tax rate for every price. It is stored once, at the top of the file, in `TAX_RATE`. That makes it a **global** variable, visible from inside every function. Fill in `priceWithTax` so that it returns the price plus its tax. Read `TAX_RATE` from inside the function instead of typing `0.25` again: if the rate changes one day, only one line of the file needs editing.
- **Input:** `price`, a number that is 0 or more.
- **Output:** the price plus the tax, as a number.
- **Constraints:** use the global `TAX_RATE`; do not declare another box with that name.
- **Example:**

  ```text
  Input:  priceWithTax(100)
  Output: 125
  Input:  priceWithTax(0)
  Output: 0
  ```

- **Explanation:** The function has no `TAX_RATE` of its own, so the lookup moves outward to the global scope and finds `0.25`. The tax on 100 is `100 * 0.25 = 25`, and `100 + 25` is `125`.
- **Hints:**
  - **Hint 1:** Look inside the function for a box named `TAX_RATE`. There is none. Where does JavaScript look next?
  - **Hint 2:** Use the name `TAX_RATE` inside the function exactly as you would use a parameter.
  - **Hint 3:** Work out the tax as `price * TAX_RATE`, then return the price plus that tax.
- **Starter code:**

  ```js
  const TAX_RATE = 0.25;

  function priceWithTax(price) {
    // TODO: return the price plus the tax, reading TAX_RATE from the outer scope
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: A Parameter Hides the Outer Name

- **Difficulty:** Beginner
- **Concepts:** shadowing, parameters are local boxes
- **Problem description:** The file has a global box `score` holding `10`. The function `bonusScore` also has a parameter called `score`. Inside the function, which of the two boxes does the name `score` mean? Fill in the function so that it returns the score it was **given** plus `5`. Afterwards, convince yourself that the global `10` can never leak into the answer.
- **Input:** `score`, any number.
- **Output:** the given score plus 5.
- **Constraints:** do not change the global `score` and do not declare a new variable.
- **Example:**

  ```text
  Input:  bonusScore(1)
  Output: 6
  Input:  bonusScore(0)
  Output: 5
  ```

- **Explanation:** A parameter is a brand-new local box, filled by the caller. Its name **shadows** the global one for the whole function. `bonusScore(1)` fills the local box with `1`, so the answer is `1 + 5 = 6`. If the function could see the global box instead, the answer would be 15.
- **Hints:**
  - **Hint 1:** There are two boxes called `score`. Which one is closer to the code between the braces?
  - **Hint 2:** The lookup starts in the nearest room, and a parameter lives in the function's own room.
  - **Hint 3:** `return` the name `score` plus 5. The shadowing does the rest.
- **Starter code:**

  ```js
  const score = 10;

  function bonusScore(score) {
    // TODO: return the given score plus 5
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: A Box Inside the Function

- **Difficulty:** Beginner
- **Concepts:** function scope, local variables, template literals
- **Problem description:** A drawing app describes squares in words. Fill in `describeSquare` so that it works out the area in a `const` box named `area` and returns a sentence. The box `area` belongs to the function: it is built when the function is called and thrown away when the function returns, so no code outside can see it. Your test file will check that with `typeof area`.
- **Input:** `side`, a number that is 0 or more.
- **Output:** a string such as `'Square of side 3 has area 9'`.
- **Constraints:** declare `area` inside the function; the sentence format must match exactly.
- **Example:**

  ```text
  Input:  describeSquare(3)
  Output: 'Square of side 3 has area 9'
  Input:  describeSquare(0)
  Output: 'Square of side 0 has area 0'
  Check:  typeof area   (outside the function)   ->  'undefined'
  ```

- **Explanation:** For `describeSquare(3)` the function builds `side` = 3 and `area` = 9, uses both to build the sentence, and returns it. When the function ends, both boxes vanish, so the top level finds no `area` and `typeof area` is `'undefined'`.
- **Hints:**
  - **Hint 1:** Do the multiplication first and give it a name.
  - **Hint 2:** A template literal such as `` `Square of ${side}` `` puts a variable's value into text.
  - **Hint 3:** `const area = side * side;` then return a template literal that uses `side` and `area`.
- **Starter code:**

  ```js
  function describeSquare(side) {
    // TODO: make a const named area, then return the sentence
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: A Box Inside the Braces

- **Difficulty:** Beginner
- **Concepts:** block scope, `let` declared outside a block, `const` inside a block
- **Problem description:** A game gives a winner a bonus of 50 points. The starter code already declares `let bonus = 0;` **outside** the `if`, because the answer needs it after the block ends. Inside the `if` block, make a `const` named `winnerBonus` holding `50` and store it in `bonus`. Then return the score plus the bonus. The box `winnerBonus` exists only between the braces.
- **Input:** `score` (a number) and `isWinner` (a boolean).
- **Output:** the score plus 50 for a winner, or the unchanged score otherwise.
- **Constraints:** `winnerBonus` must be declared inside the `if` block.
- **Example:**

  ```text
  Input:  bonusForWinner(100, true)
  Output: 150
  Input:  bonusForWinner(100, false)
  Output: 100
  Check:  typeof winnerBonus   (outside)   ->  'undefined'
  ```

- **Explanation:** For a winner, the block builds `winnerBonus` = 50 and copies it into `bonus`; the block ends and `winnerBonus` vanishes, but `bonus` lives in the function's room and keeps 50. `100 + 50 = 150`. For a non-winner the block never runs and `bonus` stays 0.
- **Hints:**
  - **Hint 1:** Two boxes matter here: one for the whole function and one for the braces. Which is which?
  - **Hint 2:** Assigning to `bonus` inside the block changes the function's box, because the lookup goes outward.
  - **Hint 3:** Inside the block, make the `const` and copy it into `bonus`. After the block, add `bonus` to `score` and return the result.
- **Starter code:**

  ```js
  function bonusForWinner(score, isWinner) {
    let bonus = 0;
    if (isWinner) {
      // TODO: make a const named winnerBonus holding 50, then store it in bonus
    }
    // TODO: return the score plus the bonus
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: The Loop's Own Counter

- **Difficulty:** Beginner
- **Concepts:** loop scope, `for (let ...)`, `typeof` as a visibility test
- **Problem description:** The counter of `for (let i = 1; ...)` belongs to the loop. When the loop ends, the box `i` is gone. Fill in `sumWithCounterReport` so that the loop adds `1 + 2 + ... + n` into `total`, and then returns a string made of the total, one space, and `typeof i` evaluated **after** the loop. That second part is your proof that the counter did not survive.
- **Input:** `n`, a whole number that is 0 or more.
- **Output:** a string: the sum, a space, then the text `undefined`.
- **Constraints:** keep `let i` in the loop header; do not declare `i` anywhere else.
- **Example:**

  ```text
  Input:  sumWithCounterReport(5)
  Output: '15 undefined'
  Input:  sumWithCounterReport(0)
  Output: '0 undefined'
  ```

- **Explanation:** For `n = 5` the loop adds 1, 2, 3, 4 and 5 for a total of 15. After the closing brace the loop's room is gone, `i` is not visible, and `typeof i` gives `'undefined'` without an error. With `n = 0` the body never runs.
- **Hints:**
  - **Hint 1:** The loop body can see `total` because it sits in an outer room.
  - **Hint 2:** Join pieces with `+`: a number plus text becomes text.
  - **Hint 3:** Inside the loop, add `i` to `total`. After the loop, join `total`, a space and `typeof i` with `+`.
- **Starter code:**

  ```js
  function sumWithCounterReport(n) {
    let total = 0;
    for (let i = 1; i <= n; i = i + 1) {
      // TODO: add i to total
    }
    // TODO: return total, a space, then typeof i
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Helper Below, Caller Above

- **Difficulty:** Beginner
- **Concepts:** hoisting, function declarations, calling a function from a function
- **Problem description:** Programmers often write the main function first and the small helpers underneath it, so the file reads like a headline followed by details. `totalWithShipping` is written first and calls a helper `shippingFor` that is written **below** it. That works because function declarations are **hoisted**: JavaScript registers them before it runs any line. Fill in both functions. Shipping is free (0) for orders of 50 or more, and 5 otherwise.
- **Input:** `price`, a number that is 0 or more.
- **Output:** `totalWithShipping` returns the price plus the shipping. `shippingFor` returns 0 or 5.
- **Constraints:** keep the order of the two functions as given; the caller stays above the helper.
- **Example:**

  ```text
  Input:  totalWithShipping(20)
  Output: 25
  Input:  totalWithShipping(50)
  Output: 50
  Input:  totalWithShipping(49)
  Output: 54
  ```

- **Explanation:** A price of 20 is under 50, so shipping is 5 and the total is 25. A price of 50 qualifies for free shipping, so nothing is added. The helper is not yet "defined" in the file when `totalWithShipping` is written, but the call only happens later, after the whole file has been read.
- **Hints:**
  - **Hint 1:** Write the helper first, on its own: it takes a price and answers 0 or 5.
  - **Hint 2:** Inside `totalWithShipping`, call the helper like any function and use what it returns.
  - **Hint 3:** `shippingFor` makes one decision about `price >= 50`. `totalWithShipping` adds that helper's answer to the price.
- **Starter code:**

  ```js
  function totalWithShipping(price) {
    // TODO: return the price plus shippingFor(price)
  }

  function shippingFor(price) {
    // TODO: return 0 when the price is 50 or more, otherwise 5
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: The First Arrow

- **Difficulty:** Beginner
- **Concepts:** arrow function, block body, `return`
- **Problem description:** An arrow function is a function written with `=>` instead of the word `function`. It is a value, so it is stored in a `const`. `square` below has its body in braces, and a body in braces needs an explicit `return`. Fill it in so that it returns the number multiplied by itself.
- **Input:** `number`, any number.
- **Output:** `number` times `number`.
- **Constraints:** keep the braces and use `return`; the next problem practises leaving them out.
- **Example:**

  ```text
  Input:  square(4)
  Output: 16
  Input:  square(-3)
  Output: 9
  ```

- **Explanation:** `square(4)` fills the parameter with 4 and returns `4 * 4`, which is 16. A negative number squared is positive, so `-3 * -3` is 9.
- **Hints:**
  - **Hint 1:** Read the first line aloud: "`square` is a function that takes `number` and has a body".
  - **Hint 2:** Inside braces, a value only comes out of the function through `return`.
  - **Hint 3:** One `return` between the braces, of the number times itself.
- **Starter code:**

  ```js
  const square = (number) => {
    // TODO: return the number multiplied by itself
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Arrow With an Implicit Return

- **Difficulty:** Beginner
- **Concepts:** implicit return, arrow without braces
- **Problem description:** When an arrow's body is a single expression, you may drop the braces and the word `return`; the expression's value is handed back automatically (an **implicit return**). The starter's `cube` returns `0` for every input. Replace the `0` with an expression that gives the number multiplied by itself twice (`number * number * number`). Do not add braces.
- **Input:** `number`, any number.
- **Output:** the cube of the number.
- **Constraints:** no braces and no `return`; one expression after the arrow.
- **Example:**

  ```text
  Input:  cube(3)
  Output: 27
  Input:  cube(-2)
  Output: -8
  Input:  cube(0)
  Output: 0
  ```

- **Explanation:** `cube(3)` works out `3 * 3 * 3 = 27`. A negative number cubed stays negative: `-2 * -2 = 4`, then `4 * -2 = -8`.
- **Hints:**
  - **Hint 1:** Everything to the right of `=>` is the value that comes back.
  - **Hint 2:** Replace only the `0`; leave the parameter list and the arrow alone.
  - **Hint 3:** Put the multiplication directly after the arrow: the number, times the number, times the number, and nothing else.
- **Starter code:**

  ```js
  const cube = (number) => 0; // TODO: replace the 0 with number * number * number
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: No Parameters, Empty Parentheses

- **Difficulty:** Beginner
- **Concepts:** zero-parameter arrow, calling versus mentioning a function
- **Problem description:** An arrow with no parameters must still write empty parentheses before the arrow: `() => ...`. Fill in `secondsPerDay` so that it returns the number of seconds in a day. Write the calculation (`24 * 60 * 60`) rather than the finished number, so a reader sees where it comes from. Notice that `secondsPerDay` is the function itself, and `secondsPerDay()` **calls** it.
- **Input:** none.
- **Output:** the number 86400.
- **Constraints:** an arrow with an implicit return; use multiplication.
- **Example:**

  ```text
  Input:  secondsPerDay()
  Output: 86400
  Input:  typeof secondsPerDay
  Output: 'function'
  ```

- **Explanation:** `24 * 60 * 60` is 24 hours times 60 minutes times 60 seconds, which is 86400. Writing the name without parentheses gives the function value, whose `typeof` is `'function'`; adding parentheses runs it.
- **Hints:**
  - **Hint 1:** What do the empty parentheses on the left of the arrow stand for?
  - **Hint 2:** After the arrow, write the multiplication of hours, minutes and seconds.
  - **Hint 3:** After the arrow, multiply hours per day, minutes per hour and seconds per minute.
- **Starter code:**

  ```js
  const secondsPerDay = () => 0; // TODO: replace the 0 with the calculation
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: One Parameter, No Parentheses

- **Difficulty:** Beginner
- **Concepts:** single-parameter shorthand, remainder operator
- **Problem description:** With exactly one plain parameter, an arrow may leave off the parentheses: `number => ...`. You will see this form everywhere online, so you must be able to read and write it. Replace the `false` in `isEven` with an expression that is `true` when the number is even. A number is even when dividing it by 2 leaves remainder 0.
- **Input:** `number`, a whole number (negative numbers included).
- **Output:** `true` for an even number, `false` for an odd one.
- **Constraints:** keep the bare `number` parameter without parentheses; no braces.
- **Example:**

  ```text
  Input:  isEven(4)
  Output: true
  Input:  isEven(7)
  Output: false
  Input:  isEven(0)
  Output: true
  ```

- **Explanation:** `4 % 2` is 0, so the comparison is `true`. `7 % 2` is 1, so it is `false`. Zero divides evenly, so it counts as even.
- **Hints:**
  - **Hint 1:** The `%` operator gives the remainder of a division.
  - **Hint 2:** `===` asks a yes-or-no question, and the answer is exactly what the function should return.
  - **Hint 3:** Ask whether `number % 2` equals 0. The `%` is worked out before `===`, so no extra parentheses are needed.
- **Starter code:**

  ```js
  const isEven = number => false; // TODO: replace false with a test for "even"
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: A Counter That Remembers

- **Difficulty:** Beginner
- **Concepts:** closure, private variable, returning a function
- **Problem description:** A web page counts how many times a button was clicked. Write `makeClickCounter`. It takes no input and **returns a function**. Each call to that returned function adds 1 to a private count and returns the new count. The count lives in a `let` box named `clicks` inside `makeClickCounter`, so it survives between calls, and two counters made separately never share a box.
- **Input:** none for `makeClickCounter`; none for the function it returns.
- **Output:** a function. Its first call returns 1, its second call 2, and so on.
- **Constraints:** do not use any global variable; the count must be private to each counter.
- **Example:**

  ```text
  const counter = makeClickCounter();
  counter()  -> 1
  counter()  -> 2
  counter()  -> 3
  const other = makeClickCounter();
  other()    -> 1
  counter()  -> 4
  ```

- **Explanation:** `makeClickCounter()` builds a room holding `clicks` = 0 and returns a function that remembers that room. Every call to `counter` changes the same box, so the count climbs. `other` came from a second call to `makeClickCounter`, which built a second room with its own `clicks`, so it starts at 1.
- **Hints:**
  - **Hint 1:** The count must be created once, when the counter is made, not each time it is clicked.
  - **Hint 2:** Declare `let clicks = 0;` in the outer function, above the `return`.
  - **Hint 3:** Inside the returned function: add 1 to `clicks`, store it back in the same box, then return `clicks`.
- **Starter code:**

  ```js
  function makeClickCounter() {
    // TODO: create a let box named clicks, starting at 0
    // TODO: return a function that adds 1 to clicks and returns clicks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Remember the Tip

- **Difficulty:** Beginner
- **Concepts:** closure over a parameter, arrow function that is returned
- **Problem description:** A restaurant app adds a fixed tip to bills. Write `makeTipAdder(tip)`. It receives the tip amount and **returns a new function**. The new function receives a `bill` and returns the bill plus the tip. The returned function must remember `tip` even though `makeTipAdder` has already finished: that is a **closure**. Return an arrow function.
- **Input:** `tip`, a number; later, the returned function receives `bill`, a number.
- **Output:** a function that returns `bill + tip`.
- **Constraints:** do not store the tip in a global variable; each adder remembers its own tip.
- **Example:**

  ```text
  const addTwo = makeTipAdder(2);
  addTwo(10)   -> 12
  addTwo(0)    -> 2
  const addFive = makeTipAdder(5);
  addFive(10)  -> 15
  addTwo(10)   -> 12
  ```

- **Explanation:** `makeTipAdder(2)` builds a room where `tip` is 2 and returns an arrow that remembers it. `makeTipAdder(5)` builds a different room where `tip` is 5. The two returned functions carry different boxes, so using one never changes the other.
- **Hints:**
  - **Hint 1:** `tip` is a parameter, so it is a box in the room of `makeTipAdder`.
  - **Hint 2:** A function written inside that room can see `tip`, even after the room's call has ended.
  - **Hint 3:** Return an arrow whose parameter is `bill` and whose body adds `tip` to it.
- **Starter code:**

  ```js
  function makeTipAdder(tip) {
    // TODO: return a function that takes bill and returns bill plus tip
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Inner Function Reads Outer Locals

- **Difficulty:** Beginner
- **Concepts:** nested functions, the scope chain through function rooms
- **Problem description:** A function may contain another function. In `finalBill`, the inner function `tipAmount` has no parameters and no boxes of its own, yet it can work out the tip: the lookup walks outward from `tipAmount`'s room into `finalBill`'s room and finds `subtotal` and `tipFactor` there. Fill in `tipAmount` so that it returns `subtotal * tipFactor`, and make `finalBill` return the subtotal plus the tip.
- **Input:** `subtotal`, a number that is 0 or more; `tipPercent`, a number from 0 to 100 (a whole-number percent).
- **Output:** the subtotal plus the tip, as a number.
- **Constraints:** do not pass any argument to `tipAmount`; it must find the boxes by itself.
- **Example:**

  ```text
  Input:  finalBill(80, 25)
  Output: 100
  Input:  finalBill(50, 0)
  Output: 50
  ```

- **Explanation:** For `finalBill(80, 25)` the factor is `25 / 100 = 0.25`. `tipAmount()` finds `subtotal` (80) and `tipFactor` (0.25) in the enclosing room and returns 20. The bill is `80 + 20 = 100`.
- **Hints:**
  - **Hint 1:** Ask: does `tipAmount` have its own `subtotal`? Where does the lookup go next?
  - **Hint 2:** Inside `tipAmount`, simply write the two names you need.
  - **Hint 3:** `tipAmount` multiplies the two boxes it finds by looking outward. `finalBill` returns the subtotal plus the answer of calling `tipAmount()`.
- **Starter code:**

  ```js
  function finalBill(subtotal, tipPercent) {
    const tipFactor = tipPercent / 100;

    function tipAmount() {
      // TODO: return subtotal times tipFactor, using the boxes of the enclosing function
    }

    // TODO: return the subtotal plus tipAmount()
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Predict the Shadow

- **Difficulty:** Beginner
- **Concepts:** shadowing, scope chain, predicting by hand
- **Problem description:** Here is finished code with two boxes called `planet`: a global one and one inside `visit`. Without running anything, decide what `describeTrip()` returns, and type that exact text into `predictTrip`. For each use of the name `planet`, ask which room the lookup starts in and which box it finds first. Run the checks only after you have written your answer.
- **Input:** none.
- **Output:** the exact string that `describeTrip()` returns.
- **Constraints:** `predictTrip` must return a plain text literal; do not call `describeTrip` inside it.
- **Example:**

  ```text
  Input:  visit()
  Output: 'Mars'
  Input:  predictTrip() === describeTrip()
  Output: true
  ```

- **Explanation:** In `visit`, the lookup finds the local `planet` first, so `visit()` is `'Mars'`. In `describeTrip` there is no `planet` of its own, so the lookup goes outward to the global scope. Work out the two halves, then join them with the middle text.
- **Hints:**
  - **Hint 1:** Do the two uses of `planet` live in the same room?
  - **Hint 2:** `visit()` gives one half; the bare `planet` inside `describeTrip` is the other half.
  - **Hint 3:** The result is the first half, the text `' then '`, and the second half, joined.
- **Starter code:**

  ```js
  const planet = 'Earth';

  function visit() {
    const planet = 'Mars';
    return planet;
  }

  function describeTrip() {
    return visit() + ' then ' + planet;
  }

  function predictTrip() {
    // TODO: return the text that describeTrip() returns, worked out by hand
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Vanishing Loop Variable

- **Difficulty:** Beginner
- **Concepts:** loop scope, declaring a variable outside a loop, `ReferenceError`
- **Problem description:** `firstSquareOver(limit)` should return the smallest whole number `n` (starting at 1) whose square is **greater** than `limit`. The loop is meant to keep increasing `n`, but the code stops with `ReferenceError: n is not defined` at the `return`, because `n` was declared in the loop header and is gone once the loop ends. Fix it so that `n` is declared where the `return` can see it. Switching the `for` into a `while` is fine.
- **Input:** `limit`, a whole number that is 0 or more.
- **Output:** the smallest `n >= 1` with `n * n > limit`.
- **Constraints:** keep the function name; the loop must still increase `n` one at a time.
- **Example:**

  ```text
  Input:  firstSquareOver(10)
  Output: 4
  Input:  firstSquareOver(0)
  Output: 1
  ```

- **Explanation:** For a limit of 10: `1*1`, `2*2` and `3*3` (9) are not greater than 10, but `4*4` (16) is, so the answer is 4. For a limit of 0, even `1*1` is greater, so the loop stops at once and the answer is 1.
- **Hints:**
  - **Hint 1:** Read the error: which name is "not defined", and on which line?
  - **Hint 2:** A variable needed after the loop must be declared **before** it, in the function's room.
  - **Hint 3:** Declare `n` above the loop, starting at 1. Keep increasing it while its square is not over the limit, then return it.
- **Starter code:**

  ```js
  function firstSquareOver(limit) {
    for (let n = 1; n * n <= limit; n = n + 1) {
      // keep increasing n while its square is not over the limit
    }
    return n; // TODO: this fails because n belongs to the loop; fix the declaration
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Missing Return in an Arrow

- **Difficulty:** Beginner
- **Concepts:** block body versus implicit return, `undefined` from a missing `return`
- **Problem description:** `applyCoupon` should return the price after a coupon amount is taken off. The starter code works out `price - coupon` but the function hands back `undefined`. The arrow has braces, so its body is a block, and a block only hands back a value through `return`. The line `price - coupon;` is worked out and then thrown away. Fix the function using an **implicit return**: remove the braces.
- **Input:** `price` and `coupon`, numbers.
- **Output:** `price - coupon`.
- **Constraints:** one expression after the arrow, no braces, no `return`.
- **Example:**

  ```text
  Input:  applyCoupon(50, 8)
  Output: 42
  Input:  applyCoupon(10, 10)
  Output: 0
  ```

- **Explanation:** `50 - 8` is 42. Before the fix, the check `assert.equal(applyCoupon(50, 8), 42)` reports `undefined !== 42`, which is the classic sign of a missing `return`.
- **Hints:**
  - **Hint 1:** Run the starter and read what it hands back. What does `undefined` usually mean?
  - **Hint 2:** There are two valid fixes: add `return` inside the braces, or drop the braces. This problem asks for the second.
  - **Hint 3:** Everything after the arrow, with no braces, is the returned value. Write the subtraction there.
- **Starter code:**

  ```js
  const applyCoupon = (price, coupon) => {
    price - coupon; // TODO: this answer is worked out and then thrown away
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Pass It In, Do Not Peek

- **Difficulty:** Beginner
- **Concepts:** function scope, passing values with arguments and `return`
- **Problem description:** `subtotalOf` works out `price * quantity` in a local box called `subtotal`. `totalWithTax` tries to use the name `subtotal` too, but it lives in a **different room**, so the program stops with `ReferenceError: subtotal is not defined`. One function can never peek into another's boxes. Fix `totalWithTax` so that it gets the subtotal the proper way: by calling `subtotalOf` and using the value it returns. The total is the subtotal plus 25% of it.
- **Input:** `price` and `quantity`, numbers that are 0 or more.
- **Output:** the subtotal plus a quarter of the subtotal.
- **Constraints:** do not copy the multiplication into `totalWithTax`; call `subtotalOf`.
- **Example:**

  ```text
  Input:  totalWithTax(10, 4)
  Output: 50
  Input:  totalWithTax(0, 5)
  Output: 0
  ```

- **Explanation:** `subtotalOf(10, 4)` hands back 40. A quarter of 40 is 10, and `40 + 10` is 50. The box `subtotal` inside `subtotalOf` is gone as soon as that call returns; only its value travels.
- **Hints:**
  - **Hint 1:** Which function's room is `subtotal` created in?
  - **Hint 2:** A value crosses between rooms through `return` and arguments.
  - **Hint 3:** In `totalWithTax`, write `const subtotal = subtotalOf(price, quantity);` first. That is a new box in this function's own room.
- **Starter code:**

  ```js
  function subtotalOf(price, quantity) {
    const subtotal = price * quantity;
    return subtotal;
  }

  function totalWithTax(price, quantity) {
    // TODO: get the subtotal from subtotalOf; the next line cannot see its box
    return subtotal + subtotal * 0.25;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Arrow With a Default Parameter

- **Difficulty:** Beginner
- **Concepts:** default parameter, arrow syntax rules
- **Problem description:** A greeting should say `Hello, friend!` when no name is given. Default parameters work in arrow functions exactly as in declarations: write `name = 'friend'` in the parameter list, and JavaScript uses the default whenever the caller passes nothing (the parameter would otherwise be `undefined`). One syntax rule to learn: a parameter with a default **needs parentheses**, even when it is the only parameter. Fill in `greetPerson`.
- **Input:** `name`, a string, which may be left out.
- **Output:** the string `'Hello, '`, the name, and `'!'`.
- **Constraints:** an arrow function with an implicit return; do not write an `if`.
- **Example:**

  ```text
  Input:  greetPerson('Maya')
  Output: 'Hello, Maya!'
  Input:  greetPerson()
  Output: 'Hello, friend!'
  ```

- **Explanation:** With an argument, the parameter holds `'Maya'`. With no argument, the parameter would be `undefined`, so JavaScript fills in `'friend'` instead.
- **Hints:**
  - **Hint 1:** Look at the parameter list: where could a default value go?
  - **Hint 2:** A default is written as `name = 'friend'`, inside parentheses.
  - **Hint 3:** A default goes in the parameter list as `parameter = value`, and the parentheses stay.
- **Starter code:**

  ```js
  const greetPerson = (name) => 'Hello, ' + name + '!'; // TODO: give name a default of 'friend'
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Remember the Last Value

- **Difficulty:** Beginner
- **Concepts:** closure that changes its own variable, `undefined` check
- **Problem description:** Write `makeMemoryBox(startValue)`. It returns a function that behaves like a one-slot memory. Called **with** a value, it stores that value and returns it. Called **with nothing**, it returns the value stored last (at first, `startValue`). The stored value lives in a `let` box in `makeMemoryBox`, so it survives between calls. Hint: a missing argument arrives as `undefined`.
- **Input:** `startValue`, any value; the returned function takes an optional `value`.
- **Output:** the current stored value.
- **Constraints:** storing `0`, `''` or `false` must work, so test for `undefined` specifically, not for "falsy".
- **Example:**

  ```text
  const box = makeMemoryBox('empty');
  box()         -> 'empty'
  box('hello')  -> 'hello'
  box()         -> 'hello'
  box(0)        -> 0
  box()         -> 0
  ```

- **Explanation:** The first call passes nothing, so the box reports `startValue`. The second call passes `'hello'`, which replaces the stored value. Later calls that pass nothing report the latest stored value, even `0`.
- **Hints:**
  - **Hint 1:** The remembered value must be a `let` box created outside the returned function.
  - **Hint 2:** Inside the returned function, decide: did the caller give a value, or is it `undefined`?
  - **Hint 3:** If a value was given (it is not `undefined`), store it. Then return whatever is stored.
- **Starter code:**

  ```js
  function makeMemoryBox(startValue) {
    // TODO: keep the stored value in a let box
    // TODO: return a function that stores a given value, then returns the stored value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Too-Early Arrow

- **Difficulty:** Beginner
- **Concepts:** temporal dead zone, `const` arrow functions are not hoisted
- **Problem description:** `priceReport` uses a helper called `addTax` one line **before** the line that creates it. Because `addTax` is a `const` holding an arrow function, its name is locked until its line runs, and the program stops with `ReferenceError: Cannot access 'addTax' before initialization`. Fix the function. You can move the definition above its use, or turn the helper into a function declaration.
- **Input:** `price`, a number that is 0 or more.
- **Output:** the string `'Total: '` followed by the price plus 25%.
- **Constraints:** keep the helper's name and keep it inside `priceReport`.
- **Example:**

  ```text
  Input:  priceReport(100)
  Output: 'Total: 125'
  Input:  priceReport(0)
  Output: 'Total: 0'
  ```

- **Explanation:** `addTax(100)` is `100 + 100 * 0.25 = 125`. The fixed function must have the helper ready before the first call. Order matters for `const`; it does not matter for function declarations.
- **Hints:**
  - **Hint 1:** Read the error message: which name, and "before initialization" of what?
  - **Hint 2:** A `const` is usable only after its line has run.
  - **Hint 3:** Swap the first two lines, so the `const addTax = ...` line comes first.
- **Starter code:**

  ```js
  function priceReport(price) {
    const withTax = addTax(price); // TODO: this call runs before addTax exists
    const addTax = (amount) => amount + amount * 0.25;
    return 'Total: ' + withTax;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Countdown That Stops at Zero

- **Difficulty:** Basic
- **Concepts:** closure, returning the old value before updating, a guard at zero
- **Problem description:** A launch timer counts down. Write `makeCountdown(start)`. It returns a function that, on each call, hands back the current number and then lowers it by 1, but it never goes below 0: once it reaches 0 it keeps handing back 0. The first call returns `start` itself. The current number lives in a `let` box in `makeCountdown`. Handing back the **old** value while storing a **new** one needs a small temporary box.
- **Input:** `start`, a whole number that is 0 or more.
- **Output:** a function; its calls return `start`, `start - 1`, ..., `0`, `0`, `0`.
- **Constraints:** each countdown is independent; the value never drops below 0.
- **Example:**

  ```text
  const countdown = makeCountdown(3);
  countdown()  -> 3
  countdown()  -> 2
  countdown()  -> 1
  countdown()  -> 0
  countdown()  -> 0
  ```

- **Explanation:** The first call hands back 3 and lowers the stored number to 2. The next hands back 2 and lowers it to 1, and so on. After the call that hands back 1, the stored number is 0. From then on the guard stops the lowering, so 0 is returned every time.
- **Hints:**
  - **Hint 1:** What must the returned function remember between calls, and where should that box live?
  - **Hint 2:** Copy the current number into a `const` before changing the box, so you can still return the old value.
  - **Hint 3:** Copy the current number into a spare `const`, lower the box only while it is above 0, then return the spare copy.
- **Starter code:**

  ```js
  function makeCountdown(start) {
    // TODO: keep the current number in a let box
    // TODO: return a function that hands back the current number, then lowers it (but never below 0)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Running Total Keeper

- **Difficulty:** Basic
- **Concepts:** closure, input to the returned function, remembered start value
- **Problem description:** A piggy bank app keeps a running total. Write `makeAccumulator(start)`. It returns a function. That function takes an `amount`, adds it to a private total that began at `start`, and returns the **new total**. Different accumulators must not share their totals. Negative amounts are allowed and simply lower the total.
- **Input:** `start`, a number; the returned function takes `amount`, a number.
- **Output:** the total after adding the amount.
- **Constraints:** no global variables; the total is private to each accumulator.
- **Example:**

  ```text
  const savings = makeAccumulator(100);
  savings(10)   -> 110
  savings(-30)  -> 80
  savings(0)    -> 80
  makeAccumulator(0)(5) -> 5
  ```

- **Explanation:** The total starts at 100. Adding 10 makes 110. Adding -30 makes 80, and adding 0 leaves it at 80. The last line creates a brand-new accumulator with its own total of 0, which becomes 5.
- **Hints:**
  - **Hint 1:** The total is changed by every call, so it must be a `let` box that outlives the calls.
  - **Hint 2:** `start` is a parameter of the outer function; the box can begin as a copy of it.
  - **Hint 3:** Start the total box at `start`. The returned arrow adds `amount` to it, stores the result back, and returns it.
- **Starter code:**

  ```js
  function makeAccumulator(start) {
    // TODO: keep a running total, beginning at start
    // TODO: return a function that adds an amount to the total and returns the new total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Private Balance

- **Difficulty:** Basic
- **Concepts:** closure, guard condition, private state nobody can edit directly
- **Problem description:** A wallet must never let you spend more than you have. Write `makeWallet(startingBalance)`. It returns a function `spend(amount)`. If the amount is **at most** the current balance, it subtracts the amount and returns the new balance. Otherwise it changes nothing and returns `-1` as a "not enough money" signal. The balance is hidden in the closure, so no outside code can set it to a wrong value.
- **Input:** `startingBalance`, a number that is 0 or more; `amount`, a number that is 0 or more.
- **Output:** the new balance, or `-1` when the purchase is refused.
- **Constraints:** a refused purchase must not change the balance.
- **Example:**

  ```text
  const wallet = makeWallet(100);
  wallet(30)  -> 70
  wallet(80)  -> -1
  wallet(70)  -> 0
  wallet(1)   -> -1
  ```

- **Explanation:** 30 is affordable, leaving 70. 80 is more than 70, so the wallet refuses and still holds 70. Spending exactly 70 is allowed and leaves 0. With 0 left, even 1 is refused.
- **Hints:**
  - **Hint 1:** What decides between the two outcomes? Write that condition in words first.
  - **Hint 2:** Only change the balance inside the branch where the purchase is allowed.
  - **Hint 3:** If the amount is at most the balance, lower the balance and return it. Otherwise return -1 without touching the balance.
- **Starter code:**

  ```js
  function makeWallet(startingBalance) {
    // TODO: keep the balance in a let box
    // TODO: return a function spend(amount) that subtracts when affordable, otherwise returns -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Keep the Counters Apart

- **Difficulty:** Basic
- **Concepts:** a global box shared by closures, moving state into the factory
- **Problem description:** `makeCounterBox` is supposed to make independent counters, but it has a bug: every counter it makes updates the **same** global box `sharedCount`. So the second counter carries on from where the first stopped. Fix the factory by moving the box **inside** `makeCounterBox`, so that each call creates its own. When you are done, the global `sharedCount` should no longer exist.
- **Input:** none for the factory; none for each counter.
- **Output:** a function whose calls return 1, 2, 3, ... independently of every other counter.
- **Constraints:** delete the global `sharedCount`; keep the function name `makeCounterBox`.
- **Example:**

  ```text
  const first = makeCounterBox();
  const second = makeCounterBox();
  first()   -> 1
  first()   -> 2
  second()  -> 1   (the buggy version gives 3)
  first()   -> 3
  ```

- **Explanation:** In the buggy version one box is shared by both counters, so calls from either one advance it. After the fix each call of `makeCounterBox` builds a new room with its own count, and the counters cannot influence each other.
- **Hints:**
  - **Hint 1:** Count how many boxes called `sharedCount` exist, however many counters you make.
  - **Hint 2:** Which function runs once per counter? That is where each counter's box belongs.
  - **Hint 3:** Delete the global line, and put a `let` box for the count inside `makeCounterBox`, above the `return`.
- **Starter code:**

  ```js
  let sharedCount = 0;

  function makeCounterBox() {
    // TODO: stop using the global sharedCount; give each counter its own box
    return () => {
      sharedCount = sharedCount + 1;
      return sharedCount;
    };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Fix the Accidental Shadow

- **Difficulty:** Basic
- **Concepts:** shadowing by an inner `let`, tracing which box is updated
- **Problem description:** `sumOfEvensUpTo(limit)` should add up the even numbers from 1 to `limit`, but it returns `0` for every input, and no error appears. Someone wrote `let total = 0;` inside the `if`, which made a **new** box called `total` that hides the real one. The new box is updated and thrown away at the closing brace; the real `total` never changes. Find the line and fix it.
- **Input:** `limit`, a whole number that is 0 or more.
- **Output:** the sum of the even numbers from 1 up to and including `limit`.
- **Constraints:** keep one `total` box for the whole function; do not use a formula.
- **Example:**

  ```text
  Input:  sumOfEvensUpTo(10)
  Output: 30
  Input:  sumOfEvensUpTo(1)
  Output: 0
  ```

- **Explanation:** The even numbers up to 10 are 2, 4, 6, 8 and 10, which add up to 30. With `limit` 1 there are none. The buggy version does the right additions but into a box that vanishes every pass.
- **Hints:**
  - **Hint 1:** How many boxes named `total` exist while the loop body runs?
  - **Hint 2:** Assigning to an existing box needs no `let`.
  - **Hint 3:** Inside the `if`, remove the line `let total = 0;` and keep `total = total + n;`.
- **Starter code:**

  ```js
  function sumOfEvensUpTo(limit) {
    let total = 0;
    for (let n = 1; n <= limit; n = n + 1) {
      if (n % 2 === 0) {
        let total = 0; // TODO: this line hides the real total; remove or change it
        total = total + n;
      }
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Predict Three Nested Scopes

- **Difficulty:** Basic
- **Concepts:** scope chain through three rooms, shadowing, predicting by hand
- **Problem description:** Three boxes called `base` exist in this code: a global one, one in `outerLayer`, and one inside the `if` block of `middleLayer`. Without running anything, work out what `puzzleResult()` returns and type that number into `predictPuzzleResult`. For every use of `base`, write down which room you are standing in and which box the lookup finds first. A trap: a box declared later inside a block belongs to that block only, not to the rest of the function.
- **Input:** none.
- **Output:** the number that `puzzleResult()` returns.
- **Constraints:** answer with a number literal; do not call `puzzleResult` or `outerLayer` in your answer.
- **Example:**

  ```text
  Input:  predictPuzzleResult() === puzzleResult()
  Output: true
  Input:  typeof predictPuzzleResult()
  Output: 'number'
  ```

- **Explanation:** Work from the inside out and keep a table: the line `const extra = base * 2;` is in `middleLayer`'s own room, outside the `if` block, so its `base` is found one room further out. Then the block's own `base` is used only on the return line inside the block.
- **Hints:**
  - **Hint 1:** For each `base`, list the rooms from the innermost outward.
  - **Hint 2:** The `const base = 1;` is inside the braces of the `if`. Which lines can see it?
  - **Hint 3:** Compute `extra` first, then the value returned inside the `if`, then `outerLayer()`'s result, then `puzzleResult()`'s.
- **Starter code:**

  ```js
  const base = 100;

  function outerLayer() {
    const base = 10;

    function middleLayer() {
      const extra = base * 2;
      if (extra > 15) {
        const base = 1;
        return extra + base;
      }
      return extra;
    }

    return middleLayer() + base;
  }

  function puzzleResult() {
    return outerLayer() + base;
  }

  function predictPuzzleResult() {
    // TODO: return the number that puzzleResult() returns, worked out by hand
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Range Checker Factory

- **Difficulty:** Basic
- **Concepts:** closure over two parameters, boolean result, inclusive bounds
- **Problem description:** An age filter, a grade filter and a price filter all ask the same question: "is this value between a lower and an upper bound?". Write `makeRangeChecker(min, max)`. It returns a function that takes a `value` and answers `true` when `value` is at least `min` **and** at most `max` (both ends included), otherwise `false`. The two bounds are remembered by the returned function.
- **Input:** `min` and `max`, numbers with `min <= max`; later, `value`, a number.
- **Output:** a function that returns a boolean.
- **Constraints:** do not use any global variable; each checker keeps its own bounds.
- **Example:**

  ```text
  const isTeenAge = makeRangeChecker(13, 19);
  isTeenAge(15)  -> true
  isTeenAge(13)  -> true
  isTeenAge(20)  -> false
  makeRangeChecker(0, 9)(10)  -> false
  ```

- **Explanation:** 15 is between 13 and 19. 13 is exactly the lower bound, and the bounds are included, so it passes. 20 is above 19, so it fails. The second checker has its own bounds 0 and 9 and rejects 10.
- **Hints:**
  - **Hint 1:** Two conditions must both be true. Which operator combines yes-or-no answers?
  - **Hint 2:** `>=` and `<=` include the boundary values.
  - **Hint 3:** Combine the two comparisons (at least `min`, at most `max`) with `&&`, inside a returned arrow.
- **Starter code:**

  ```js
  function makeRangeChecker(min, max) {
    // TODO: return a function that takes value and tells whether min <= value <= max
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Catch the Accidental Global

- **Difficulty:** Basic
- **Concepts:** assignment without a declaration, accidental global variable, `typeof` as a leak detector
- **Problem description:** `averageOfTwoNumbers` returns the right answer, but it has a hidden flaw. The line `sum = first + second;` has no `let` or `const`, so in an ordinary Node file JavaScript creates a **global** variable `sum` that stays alive after the function ends and that any other code can read or overwrite. Nothing warns you. Fix the function so that `sum` is local, then check that `typeof sum` is `'undefined'` outside.
- **Input:** `first` and `second`, numbers.
- **Output:** the average of the two numbers.
- **Constraints:** the answer must not change; no variable may leak out of the function.
- **Example:**

  ```text
  Input:  averageOfTwoNumbers(4, 6)
  Output: 5
  Input:  averageOfTwoNumbers(3, 4)
  Output: 3.5
  Check:  typeof sum   (outside, after the calls)  ->  'undefined'
  ```

- **Explanation:** `(4 + 6) / 2` is 5, which the broken version also gives. The difference is invisible in the answer: after the broken version runs once, `typeof sum` is `'number'`, which proves the box escaped. After the fix, `sum` is a local box and `typeof sum` stays `'undefined'`.
- **Hints:**
  - **Hint 1:** Which line creates a variable without announcing it with a keyword?
  - **Hint 2:** A variable that is never reassigned is declared with `const`.
  - **Hint 3:** Add the missing keyword. A value that is never reassigned takes `const`.
- **Starter code:**

  ```js
  function averageOfTwoNumbers(first, second) {
    sum = first + second; // TODO: this line forgot its declaration
    return sum / 2;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Arrow With Early Returns

- **Difficulty:** Basic
- **Concepts:** arrow function with a block body, several `return` statements
- **Problem description:** A delivery company charges by weight: **15** for a parcel heavier than 20 kg, **8** for one heavier than 5 kg (and at most 20), and **3** for anything else. This needs several decisions in a row, so the arrow function keeps its braces and uses an early `return` for each case. Fill in `shippingByWeight`. Check the boundaries carefully: exactly 20 kg and exactly 5 kg.
- **Input:** `kilograms`, a number that is 0 or more.
- **Output:** the price, as a number: 15, 8 or 3.
- **Constraints:** keep the block body; each case ends the function with its own `return`.
- **Example:**

  ```text
  Input:  shippingByWeight(25)
  Output: 15
  Input:  shippingByWeight(20)
  Output: 8
  Input:  shippingByWeight(5)
  Output: 3
  ```

- **Explanation:** 25 is heavier than 20, so 15. Exactly 20 is not heavier than 20, but it is heavier than 5, so 8. Exactly 5 is not heavier than 5, so it falls through to the last case: 3.
- **Hints:**
  - **Hint 1:** Test the heaviest case first, so each later check can assume "not that heavy".
  - **Hint 2:** "Heavier than" means `>`, not `>=`.
  - **Hint 3:** Test the heaviest case first and return at once, then the middle case, then return the default price.
- **Starter code:**

  ```js
  const shippingByWeight = (kilograms) => {
    // TODO: return 15 above 20 kg, 8 above 5 kg, otherwise 3
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Make It Pure

- **Difficulty:** Basic
- **Concepts:** outer mutable variable versus parameters and return values, function design
- **Problem description:** `buyOldWay` works by changing the global `balance`. That is hard to test and easy to break: any other code can change `balance` too, and the function gives different answers depending on what happened earlier. Write a better design. `nextBalance(currentBalance, price)` **returns** the balance after trying to buy (the price is subtracted only when it is affordable, otherwise the balance stays the same) and touches no outer variable. Then write `balanceAfterThree`, which tries three purchases in a row by feeding each answer into the next call.
- **Input:** `currentBalance`, `price` and the other prices: numbers that are 0 or more.
- **Output:** `nextBalance`: the new balance. `balanceAfterThree`: the balance after the three purchases.
- **Constraints:** neither new function may read or change the global `balance`.
- **Example:**

  ```text
  Input:  nextBalance(100, 30)
  Output: 70
  Input:  nextBalance(20, 30)
  Output: 20
  Input:  balanceAfterThree(100, 30, 50, 40)
  Output: 20
  ```

- **Explanation:** 30 is affordable from 100 (70 left). 50 is affordable from 70 (20 left). 40 is more than 20, so it is refused and 20 stays. Each answer travels to the next call as an argument, instead of being kept in a shared box.
- **Hints:**
  - **Hint 1:** Everything a function needs should arrive as a parameter, and everything it produces should leave through `return`.
  - **Hint 2:** The decision is the same as in `buyOldWay`, but it returns instead of assigning.
  - **Hint 3:** `balanceAfterThree` uses three `const` boxes: `afterFirst`, `afterSecond`, and the final call.
- **Starter code:**

  ```js
  let balance = 100; // an outer variable that the old version keeps changing

  function buyOldWay(price) {
    if (price <= balance) {
      balance = balance - price;
    }
  }

  function nextBalance(currentBalance, price) {
    // TODO: return the balance after trying to buy; touch no outer variable
  }

  function balanceAfterThree(start, firstPrice, secondPrice, thirdPrice) {
    // TODO: call nextBalance three times, feeding each answer into the next call
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Fibonacci Stepper

- **Difficulty:** Intermediate
- **Concepts:** closure with two remembered boxes, previous and current values, a spare box for updating
- **Problem description:** The Fibonacci numbers go 1, 1, 2, 3, 5, 8, 13, ... Each number is the sum of the two before it. Write `makeFibonacciStepper()`. It returns a function that hands out the **next** Fibonacci number every time it is called, starting with 1, 1. The stepper needs two memories: the previous number and the current one. When you move forward, the old current becomes the new previous, so update the boxes in the right order.
- **Input:** none.
- **Output:** a function; its calls return 1, 1, 2, 3, 5, 8, ...
- **Constraints:** each stepper has its own memory; do not use global variables; no loops are needed.
- **Example:**

  ```text
  const stepper = makeFibonacciStepper();
  stepper() -> 1
  stepper() -> 1
  stepper() -> 2
  stepper() -> 3
  stepper() -> 5
  stepper() -> 8
  ```

- **Explanation:** Start with `previous` = 0 and `current` = 1. Each call hands back `current`, then slides forward: the new `current` is `previous + current`, and the new `previous` is the old `current`. Working these out in the wrong order loses a value, exactly like a swap without a spare box.
- **Hints:**
  - **Hint 1:** Which two numbers must the stepper remember between calls?
  - **Hint 2:** Save the value to hand back, and compute the next sum, before overwriting either box.
  - **Hint 3:** Save the answer to hand back, work out the next sum before overwriting anything, then move `previous` and `current` forward.
- **Starter code:**

  ```js
  function makeFibonacciStepper() {
    // TODO: keep previous (starting at 0) and current (starting at 1) in let boxes
    // TODO: return a function that hands back current, then slides both boxes forward
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Running Maximum

- **Difficulty:** Intermediate
- **Concepts:** closure tracking a best-so-far value, a safe starting value
- **Problem description:** A scoreboard shows the highest score seen so far. Write `makeRunningMax()`. It returns a function that takes a number, remembers the largest number it has ever been given (including this one), and returns that largest number. The starting value of the remembered box must be smaller than every possible input, including negative ones; `-Infinity` is such a value, and any number is greater than it.
- **Input:** none for the factory; the returned function takes `value`, a number.
- **Output:** the largest value received so far.
- **Constraints:** each tracker is independent; negative numbers must work from the very first call.
- **Example:**

  ```text
  const best = makeRunningMax();
  best(3)  -> 3
  best(1)  -> 3
  best(7)  -> 7
  best(5)  -> 7
  const low = makeRunningMax();
  low(-5)  -> -5
  low(-9)  -> -5
  ```

- **Explanation:** The best starts at `-Infinity`, so the first value always replaces it. After 3, the value 1 is not larger, so the answer stays 3. 7 replaces it, and 5 does not. The second tracker starts fresh: -5 beats `-Infinity`, and -9 does not beat -5.
- **Hints:**
  - **Hint 1:** What starting value would make a wrong answer for the first negative input?
  - **Hint 2:** Compare the new value with the remembered best, and replace the best only when the new one is larger.
  - **Hint 3:** Start the best at `-Infinity`. In the returned function, replace the best when the new value is larger, then return the best.
- **Starter code:**

  ```js
  function makeRunningMax() {
    // TODO: keep the best value so far, starting below every number
    // TODO: return a function that takes value, updates the best, and returns it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Running Average

- **Difficulty:** Intermediate
- **Concepts:** closure with a sum and a count, deriving a result from two remembered values
- **Problem description:** A thermometer app shows the average of all readings so far. Write `makeRunningAverage()`. It returns a function that takes a reading, adds it to what it has seen, and returns the average of **all** readings so far (the sum divided by how many readings there have been). The function must remember two things, the total and the count, and must not remember the average itself.
- **Input:** none for the factory; the returned function takes `value`, a number.
- **Output:** the average of all values received so far.
- **Constraints:** each tracker keeps its own totals; the tests use numbers whose averages are exact.
- **Example:**

  ```text
  const average = makeRunningAverage();
  average(4)  -> 4
  average(6)  -> 5
  average(8)  -> 6
  average(2)  -> 5
  ```

- **Explanation:** After 4 the average is 4. After 4 and 6 the total is 10 over 2 readings: 5. After 8 the total is 18 over 3: 6. After 2 the total is 20 over 4: 5.
- **Hints:**
  - **Hint 1:** Why is it not enough to remember only the last average?
  - **Hint 2:** Two `let` boxes in the factory: `total` and `count`. Update both on every call.
  - **Hint 3:** Add the value to `total`, add 1 to `count`, then divide the total by the count.
- **Starter code:**

  ```js
  function makeRunningAverage() {
    // TODO: keep a total and a count, both starting at 0
    // TODO: return a function that adds a value and returns the average so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Fix the Self-Reference

- **Difficulty:** Intermediate
- **Concepts:** temporal dead zone, shadowing in a block, `ReferenceError: Cannot access ... before initialization`
- **Problem description:** `totalAfterBonus` should add a bonus to the global `total`, but whenever the bonus is positive it stops with `ReferenceError: Cannot access 'total' before initialization`. The `const total = total + bonus;` line declares a **new** `total` inside the block, and that name is reserved (and locked) from the start of the block. So the `total` on the right side finds the locked inner box, not the global one. Fix the function without changing the answers.
- **Input:** `bonus`, a number (negative bonuses are ignored).
- **Output:** the global `total` plus the bonus when the bonus is positive; otherwise the global `total`.
- **Constraints:** do not change the global `total`; no new global variables.
- **Example:**

  ```text
  Input:  totalAfterBonus(50)
  Output: 150
  Input:  totalAfterBonus(-5)
  Output: 100
  ```

- **Explanation:** The global total is 100. A bonus of 50 gives 150. A negative bonus does nothing, so 100 is returned. The broken version fails on the first line of the block for every positive bonus.
- **Hints:**
  - **Hint 1:** How many boxes named `total` exist inside the block? Which one does the right-hand side find?
  - **Hint 2:** A new name for the new value avoids both the shadow and the lock.
  - **Hint 3:** Use `const boostedTotal = total + bonus;` and return it.
- **Starter code:**

  ```js
  const total = 100;

  function totalAfterBonus(bonus) {
    if (bonus > 0) {
      const total = total + bonus; // TODO: this stops with an error; fix the self-reference
      return total;
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Sentence Builder

- **Difficulty:** Intermediate
- **Concepts:** closure that grows a string, first-element special case
- **Problem description:** A chat app builds a message one word at a time. Write `makeSentenceBuilder(separator)`. It returns a function that takes a `word`, adds it to the text built so far, and returns the whole text. The **first** word has no separator before it; every later word is preceded by the separator. The separator is remembered by the returned function, and so is the text built so far.
- **Input:** `separator`, a string (possibly empty); the returned function takes `word`, a non-empty string.
- **Output:** the whole text so far.
- **Constraints:** each builder has its own text; words are never empty, so an empty text means "no words yet".
- **Example:**

  ```text
  const sentence = makeSentenceBuilder(' ');
  sentence('Hello')  -> 'Hello'
  sentence('big')    -> 'Hello big'
  sentence('world')  -> 'Hello big world'
  makeSentenceBuilder('-')('a')  -> 'a'
  ```

- **Explanation:** The first call starts the text with the word alone. Each later call joins the separator and the new word onto the end. A second builder made with `'-'` has its own empty text and its own separator.
- **Hints:**
  - **Hint 1:** Two things must be remembered: the separator and the text so far.
  - **Hint 2:** Treat the first word differently: if the text is still `''`, there is nothing to separate from.
  - **Hint 3:** If the text is still empty, it becomes the word; otherwise append the separator and then the word. Return the text.
- **Starter code:**

  ```js
  function makeSentenceBuilder(separator) {
    // TODO: keep the text so far in a let box, starting as ''
    // TODO: return a function that adds a word (with the separator, except for the first word)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Arrow Returns an Arrow

- **Difficulty:** Intermediate
- **Concepts:** an arrow that returns an arrow, closure, reading nested arrows
- **Problem description:** Sometimes a function takes its inputs one at a time: first one, which gives back a new function waiting for the next. Writing a function this way is called **currying**. Write `addCurried` so that `addCurried(2)` returns a function that adds 2 to whatever it receives, and `addCurried(2)(3)` therefore gives 5. Do it with an arrow function that returns an arrow function. The inner arrow remembers `first` because it was created in the room where `first` lives.
- **Input:** `first`, a number; later, `second`, a number.
- **Output:** `addCurried(first)` is a function; calling that function with `second` returns `first + second`.
- **Constraints:** no global variables; each call to `addCurried` makes an independent adder.
- **Example:**

  ```text
  Input:  addCurried(2)(3)
  Output: 5
  Input:  const addTen = addCurried(10);  addTen(5)
  Output: 15
  Input:  addTen(-10)
  Output: 0
  ```

- **Explanation:** `addCurried(10)` returns an arrow that remembers `first = 10`. Calling it with 5 gives `10 + 5`. The same adder can be reused as often as you like, and a different `addCurried(1)` would remember a different `first`.
- **Hints:**
  - **Hint 1:** Read `a => b => ...` left to right as "takes `a`, returns a function that takes `b`".
  - **Hint 2:** The outer arrow's body is itself another arrow function.
  - **Hint 3:** Write one arrow whose body is another arrow: the outer takes `first`, the inner takes `second`.
- **Starter code:**

  ```js
  const addCurried = (first) => {
    // TODO: return an arrow function that takes second and returns first + second
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Modernize the Old Code

- **Difficulty:** Intermediate
- **Concepts:** `var` to `const` and `let`, function expression to arrow, comparing two versions
- **Problem description:** Old code you may meet in the wild uses `var` and a long function expression. Below, `oldFinalPrice` takes a coupon off a price and never lets the answer go below zero. Rewrite it as `newFinalPrice`: an arrow function, with **no `var`**, using `const` or `let` correctly. Ask for each variable: is it ever reassigned? Your new version must give the same answers as the old one for every input.
- **Input:** `price` and `coupon`, numbers that are 0 or more.
- **Output:** `price - coupon`, or 0 when that would be negative.
- **Constraints:** write `newFinalPrice` as an arrow function; use no `var`; keep the old function as it is for comparison.
- **Example:**

  ```text
  Input:  newFinalPrice(50, 8)
  Output: 42
  Input:  newFinalPrice(5, 10)
  Output: 0
  Check:  newFinalPrice(a, b) === oldFinalPrice(a, b) for any a and b
  ```

- **Explanation:** 50 minus 8 is 42. For 5 and 10 the difference is -5, which is below zero, so both versions answer 0. Writing the new version with an early `return` means the box holding the difference is never changed, so it can be a `const`.
- **Hints:**
  - **Hint 1:** In the old code, which variable gets a second assignment?
  - **Hint 2:** If you return early when the difference is negative, that variable no longer needs a second assignment.
  - **Hint 3:** Work out the difference into a `const`. If it is negative, return 0 early. Otherwise return the difference.
- **Starter code:**

  ```js
  var oldFinalPrice = function (price, coupon) {
    var discounted = price - coupon;
    if (discounted < 0) {
      discounted = 0;
    }
    return discounted;
  };

  const newFinalPrice = (price, coupon) => {
    // TODO: rewrite oldFinalPrice with const/let and no var
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Predict var Versus let in a Loop

- **Difficulty:** Intermediate
- **Concepts:** closures capturing a loop counter, `var` (one box) against `let` (a box per pass)
- **Problem description:** Both functions below run the same loop. On pass 0 each stores a small arrow function `() => i` in `firstShow`, and after the loop each returns what that arrow reports. The only difference is `var` against `let`. Without running anything, decide what `describeCaptures()` returns and type that text into `predictCaptures`. Remember: a closure remembers the **box**, and `var` has one box for the whole function while `let` makes a new box for each pass.
- **Input:** none.
- **Output:** the exact string that `describeCaptures()` returns.
- **Constraints:** answer with a text literal; do not call the other functions inside it.
- **Example:**

  ```text
  Input:  predictCaptures() === describeCaptures()
  Output: true
  Input:  typeof predictCaptures()
  Output: 'string'
  ```

- **Explanation:** Ask of each version: when the arrow is finally called, what does the box it remembers hold? In one version that box was still changing after the arrow was made; in the other it never changed again.
- **Hints:**
  - **Hint 1:** How many boxes called `i` exist in each version?
  - **Hint 2:** What is the value of the shared box when the loop finishes? (Check the loop test.)
  - **Hint 3:** The `var` version reports the final value of its single box; the `let` version reports the value its own pass-0 box had.
- **Starter code:**

  ```js
  function captureFirstWithVar() {
    let firstShow;
    for (var i = 0; i < 3; i = i + 1) {
      if (i === 0) {
        firstShow = () => i;
      }
    }
    return firstShow();
  }

  function captureFirstWithLet() {
    let firstShow;
    for (let i = 0; i < 3; i = i + 1) {
      if (i === 0) {
        firstShow = () => i;
      }
    }
    return firstShow();
  }

  function describeCaptures() {
    return captureFirstWithVar() + ' and ' + captureFirstWithLet();
  }

  function predictCaptures() {
    // TODO: return the text that describeCaptures() returns, worked out by hand
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Fix the Shared Loop Box

- **Difficulty:** Intermediate
- **Concepts:** `var` shared by closures, `let` per-pass box, a one-word fix with a deep reason
- **Problem description:** `firstMultipleReporter(limit, divisor)` should return a function that, when called, reports the **first** number from 1 to `limit` that divides evenly by `divisor`. It stores the reporting arrow on the pass where the first multiple is found. But the reporter always answers `limit + 1` (for example 21 instead of 7), because the loop uses `var` and the arrow remembers the one shared counter, which ends at `limit + 1`. Fix the function. The fix is small; the explanation is the point.
- **Input:** `limit` and `divisor`, whole numbers with `1 <= divisor <= limit`.
- **Output:** a function that returns the first multiple of `divisor` in `1..limit`.
- **Constraints:** keep the structure (a stored arrow that reports the counter); do not compute the answer in another way.
- **Example:**

  ```text
  Input:  firstMultipleReporter(20, 7)()
  Output: 7
  Input:  firstMultipleReporter(10, 10)()
  Output: 10
  ```

- **Explanation:** Between 1 and 20 the first multiple of 7 is 7. The reporter must still say 7 after the loop has run on to 21. That works only if the arrow remembers a box that stopped changing at 7, which a per-pass `let` box does.
- **Hints:**
  - **Hint 1:** What does the arrow remember: a value or a box?
  - **Hint 2:** Which declaration gives each pass of the loop its own counter box?
  - **Hint 3:** Which keyword gives each pass of a loop its own counter box? Use it in the `for` header instead of `var`.
- **Starter code:**

  ```js
  function firstMultipleReporter(limit, divisor) {
    let report;
    for (var number = 1; number <= limit; number = number + 1) { // TODO: this counter is shared by every pass
      if (number % divisor === 0 && report === undefined) {
        report = () => number;
      }
    }
    return report;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Cache the Last Square

- **Difficulty:** Intermediate
- **Concepts:** closure as a one-slot cache, avoiding repeated work, an outer counter that counts calculations
- **Problem description:** Squaring is cheap, but imagine it were slow. A **cache** remembers the last answer so that asking again for the same input costs nothing. Write `makeCachedSquare()`. It returns a function that squares its input. If the input equals the **last** input, it returns the remembered answer immediately; otherwise it does the real work, remembers the input and answer, and returns the answer. The real work must add 1 to the global `squareWorkCount`, so tests can count how often it really ran.
- **Input:** none for the factory; the returned function takes `number`, a number.
- **Output:** the square of the number.
- **Constraints:** repeated calls with the same number in a row must not increase `squareWorkCount`; only the last input is remembered.
- **Example:**

  ```text
  const cachedSquare = makeCachedSquare();
  cachedSquare(4)  -> 16   (squareWorkCount is 1)
  cachedSquare(4)  -> 16   (still 1)
  cachedSquare(5)  -> 25   (now 2)
  cachedSquare(4)  -> 16   (now 3: the last input was 5)
  ```

- **Explanation:** The first call is real work. The second asks for 4 again, so it reuses 16 for free. 5 is different, so another real calculation happens. Asking for 4 again does not help, because only the **most recent** input is remembered.
- **Hints:**
  - **Hint 1:** What two things must be remembered between calls?
  - **Hint 2:** Check for the cache hit first and return early; do the counted work only after that check.
  - **Hint 3:** Keep `lastInput` and `lastAnswer` in `let` boxes; on a miss do `squareWorkCount = squareWorkCount + 1;` and store both.
- **Starter code:**

  ```js
  let squareWorkCount = 0; // how many times a square was really calculated

  function makeCachedSquare() {
    // TODO: remember the last input and its answer
    // TODO: return a function that reuses the answer when the input repeats, and counts real work otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Prime Generator

- **Difficulty:** Medium
- **Concepts:** closure as a number generator, a helper function shared through the scope chain, a loop inside a closure
- **Problem description:** A **prime** is a whole number above 1 that only 1 and itself divide evenly. Write `makePrimeGenerator()`. It returns a function that hands out the **next prime each time it is called**: 2, then 3, then 5, 7, 11, and so on. The generator remembers the last prime it gave (starting at 1). Each call counts upward from there until the ready-made helper `isPrimeNumber` says yes. The helper is a normal top-level function; the closure reaches it through the scope chain.
- **Input:** none for the factory; none for the returned function.
- **Output:** a function whose calls return 2, 3, 5, 7, 11, 13, ...
- **Constraints:** use `isPrimeNumber`; each generator has its own memory; do not store a list of primes.
- **Example:**

  ```text
  const nextPrime = makePrimeGenerator();
  nextPrime()  -> 2
  nextPrime()  -> 3
  nextPrime()  -> 5
  nextPrime()  -> 7
  nextPrime()  -> 11
  ```

- **Explanation:** After 7, the generator remembers 7. The next call tries 8 (not prime), 9 (not prime), 10 (not prime), 11 (prime), remembers 11 and returns it.
- **Hints:**
  - **Hint 1:** What is the single number the generator must remember between calls?
  - **Hint 2:** Inside the returned function, start a candidate one above the remembered prime and move up while the candidate is not prime.
  - **Hint 3:** Start one above the last prime and keep adding 1 while the helper says no. Store the winner in `lastPrime` and return it.
- **Starter code:**

  ```js
  function isPrimeNumber(n) {
    if (n < 2) {
      return false;
    }
    for (let divisor = 2; divisor * divisor <= n; divisor = divisor + 1) {
      if (n % divisor === 0) {
        return false;
      }
    }
    return true;
  }

  function makePrimeGenerator() {
    // TODO: remember the last prime handed out, starting at 1
    // TODO: return a function that finds, remembers and returns the next prime
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Sum of the Last Three

- **Difficulty:** Medium
- **Concepts:** closure with three shifting variables, sliding window of fixed width
- **Problem description:** A trend display shows the sum of the **three most recent** readings. Write `makeLastThreeSummer()`. It returns a function that takes a number, adds it to its memory of recent readings, and returns the sum of the latest three (or fewer, at the start, when fewer than three have arrived). Keep three `let` boxes: `oldest`, `middle` and `newest`, all starting at 0. Each new reading shifts everything one place: the oldest is dropped, the others move up, and the new value enters as `newest`. This "window slides forward" idea reappears in many array algorithms.
- **Input:** none for the factory; the returned function takes `value`, a number.
- **Output:** the sum of the last three values received (missing ones count as 0).
- **Constraints:** each summer is independent; use three boxes, not a running total that subtracts old values.
- **Example:**

  ```text
  const lastThree = makeLastThreeSummer();
  lastThree(5)   -> 5
  lastThree(3)   -> 8
  lastThree(1)   -> 9
  lastThree(10)  -> 14
  lastThree(0)   -> 11
  ```

- **Explanation:** After 5, 3, 1 the window holds all three (sum 9). Adding 10 drops the 5, leaving 3 + 1 + 10 = 14. Adding 0 drops the 3, leaving 1 + 10 + 0 = 11.
- **Hints:**
  - **Hint 1:** Draw three boxes in a row. What happens to each box when a new value arrives?
  - **Hint 2:** Move values in an order that never overwrites a box before it has been copied: start with the oldest.
  - **Hint 3:** Shift `oldest` from `middle` first, then `middle` from `newest`, then store the new value in `newest`. Return the sum of the three boxes.
- **Starter code:**

  ```js
  function makeLastThreeSummer() {
    // TODO: three let boxes: oldest, middle, newest, all starting at 0
    // TODO: return a function that shifts the window, stores value, and returns the sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Bracket Depth Tracker

- **Difficulty:** Medium
- **Concepts:** closure as a state machine, depth counter, a failure state that stays failed
- **Problem description:** To check that brackets in a text are balanced, programmers keep a **depth** counter: `(` opens one level (depth + 1) and `)` closes one (depth - 1). If a `)` arrives when the depth is already 0, there was nothing to close, so the text is broken for good, even if more `(` follow. Write `makeDepthTracker()`. It returns a function that takes one symbol, `'('` or `')'`, and returns the **current depth**, or `-1` once the sequence has become invalid and for every call after that. A text is balanced when the last answer is 0.
- **Input:** none for the factory; the returned function takes `symbol`, exactly `'('` or `')'`.
- **Output:** the current depth (0 or more), or `-1` when broken.
- **Constraints:** two remembered boxes (the depth and a "broken" flag); each tracker is independent.
- **Example:**

  ```text
  const track = makeDepthTracker();
  track('(')  -> 1
  track('(')  -> 2
  track(')')  -> 1
  track(')')  -> 0
  track(')')  -> -1
  track('(')  -> -1
  ```

- **Explanation:** The first two `(` go two levels deep. Two `)` come back to 0. A third `)` has nothing to close, so the tracker breaks and answers -1. The next `(` would normally give depth 1, but a broken tracker stays broken.
- **Hints:**
  - **Hint 1:** What must be remembered besides the depth, to make failure permanent?
  - **Hint 2:** Check the broken flag first and answer -1 straight away.
  - **Hint 3:** For `(` add 1. For `)` at depth 0 set the flag and answer -1; otherwise subtract 1. Then return the depth.
- **Starter code:**

  ```js
  function makeDepthTracker() {
    // TODO: keep depth (starting at 0) and isBroken (starting false)
    // TODO: return a function that takes symbol and returns the depth, or -1 once broken
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Shared Cash Drawer

- **Difficulty:** Medium
- **Concepts:** two inner functions sharing one outer box, nested functions, a guard condition
- **Problem description:** A till opens a shift with some cash. During the shift two things can happen: sales add money, and refunds take money out (but a refund is refused if the drawer holds less than the refund). Inside `drawerAfterShift`, define two small arrow functions, `addSale(amount)` and `giveRefund(amount)`, that both work on the **same** `let` box `cash` in the enclosing function. Then record two sales and one refund, and return the final cash. Neither inner function returns anything; they change the shared box.
- **Input:** `startingCash`, `firstSale`, `secondSale` and `refund`: numbers that are 0 or more.
- **Output:** the cash in the drawer at the end of the shift.
- **Constraints:** define the two inner functions inside `drawerAfterShift`; a refund larger than the cash on hand does nothing.
- **Example:**

  ```text
  Input:  drawerAfterShift(100, 20, 30, 10)
  Output: 140
  Input:  drawerAfterShift(10, 5, 5, 50)
  Output: 20
  ```

- **Explanation:** For the first call: 100 + 20 + 30 = 150, then the refund of 10 leaves 140. For the second: 10 + 5 + 5 = 20 in the drawer, and a refund of 50 is more than the cash on hand, so it is refused and the answer stays 20.
- **Hints:**
  - **Hint 1:** Where must `cash` be declared so that both inner functions can see the same box?
  - **Hint 2:** The refund guard is a comparison between the amount and the current cash.
  - **Hint 3:** `addSale` adds to `cash`; `giveRefund` subtracts only when the amount is at most `cash`. Call them in order, then return `cash`.
- **Starter code:**

  ```js
  function drawerAfterShift(startingCash, firstSale, secondSale, refund) {
    let cash = startingCash;

    // TODO: define addSale(amount) as an arrow function that adds the amount to cash
    // TODO: define giveRefund(amount) as an arrow function that subtracts the amount only when cash is enough

    // TODO: record the two sales, then the refund, and return cash
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Predict the Hoisting Puzzle

- **Difficulty:** Medium
- **Concepts:** hoisting of function declarations and `var`, a `var` that shadows a global before its line
- **Problem description:** Here is a function with a helper declared **after** its `return`, a `var` declared in the middle, and a global with the same name. Without running anything, work out the exact text `hoistingPuzzle()` returns and type it into `predictHoistingPuzzle`. Before predicting, list what JavaScript registers in the function's room **before any line runs**, and what each registered name holds at that moment.
- **Input:** none.
- **Output:** the exact string that `hoistingPuzzle()` returns.
- **Constraints:** answer with a text literal; do not call `hoistingPuzzle` in your answer.
- **Example:**

  ```text
  Input:  predictHoistingPuzzle() === hoistingPuzzle()
  Output: true
  Input:  color   (the global, after the call)
  Output: 'blue'
  ```

- **Explanation:** Three words are joined with spaces. The first comes from a function that is called before its text appears. The second asks about a name that exists twice, once as the global and once as a hoisted `var`, and the question is asked **before** the `var` line runs. The third is the `var` after assignment.
- **Hints:**
  - **Hint 1:** A function declaration is ready from the start of its room. What about a `var`?
  - **Hint 2:** Which `color` does `typeof color` find: the global, or the one registered in the function's room?
  - **Hint 3:** The hoisted `var` holds `undefined` until its line runs, so `typeof` reports the text `'undefined'`.
- **Starter code:**

  ```js
  const color = 'blue';

  function hoistingPuzzle() {
    const ready = announce();
    const before = typeof color;
    var color = 'red';
    return ready + ' ' + before + ' ' + color;

    function announce() {
      return 'ready';
    }
  }

  function predictHoistingPuzzle() {
    // TODO: return the text that hoistingPuzzle() returns, worked out by hand
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Collatz Stepper

- **Difficulty:** Medium
- **Concepts:** closure as a state machine, returning the old value then updating, a sequence that settles at 1
- **Problem description:** The **Collatz sequence** starts at any positive whole number and repeats one rule: if the number is **even**, halve it; if it is **odd**, multiply it by 3 and add 1. Surprisingly, every starting number that anyone has tried eventually reaches 1. Write `makeCollatzStepper(start)`. It returns a function that hands out the sequence **one term per call**, beginning with `start` itself. Once the sequence reaches 1, every further call returns 1 again. Keep the current term in a closure box.
- **Input:** `start`, a whole number that is 1 or more.
- **Output:** a function; its calls return `start`, then each next term, and finally 1 forever.
- **Constraints:** each stepper has its own current term; no loop is needed in the factory.
- **Example:**

  ```text
  const steps = makeCollatzStepper(6);
  steps() -> 6
  steps() -> 3
  steps() -> 10
  steps() -> 5
  steps() -> 16
  steps() -> 8
  makeCollatzStepper(1)() -> 1
  ```

- **Explanation:** 6 is even, so the next term is 3. 3 is odd: `3 * 3 + 1 = 10`. 10 is even: 5. 5 is odd: 16. Each call hands back the current term and then moves the stored term forward by one rule application. From 1 on, the stored term stays 1.
- **Hints:**
  - **Hint 1:** Which single number must be remembered between calls?
  - **Hint 2:** Save the term you will hand back, then compute and store the next one, unless the term is already 1.
  - **Hint 3:** Hand back the saved term, but first move the stored term: halve it if even, triple it and add 1 if odd, unless it is already 1.
- **Starter code:**

  ```js
  function makeCollatzStepper(start) {
    // TODO: keep the current term in a let box, starting at start
    // TODO: return a function that hands back the current term, then moves to the next one (1 stays 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Score Keeper With a Winner

- **Difficulty:** Medium
- **Concepts:** closure state machine, a boundary that ends the game, string results
- **Problem description:** A game ends as soon as a player's score reaches the target. Write `makeScoreKeeper(target)`. It returns a function that takes the `points` just scored, adds them to a private total, and returns a status text: `'Playing: '` followed by the total while the total is **below** the target, and `'Winner!'` once the total has reached (or passed) the target. After the win, any later points are ignored and the text stays `'Winner!'`.
- **Input:** `target`, a whole number of 1 or more; later, `points`, a number of 0 or more.
- **Output:** a string: `'Playing: ' + total`, or `'Winner!'`.
- **Constraints:** one `let` box is enough; points scored after the win must not change anything; each keeper is independent.
- **Example:**

  ```text
  const keeper = makeScoreKeeper(10);
  keeper(4)    -> 'Playing: 4'
  keeper(3)    -> 'Playing: 7'
  keeper(5)    -> 'Winner!'
  keeper(100)  -> 'Winner!'
  makeScoreKeeper(5)(5)  -> 'Winner!'
  ```

- **Explanation:** 4 and then 3 make 7, still below 10. Adding 5 gives 12, which reaches the target, so the status is `'Winner!'`. Later points are ignored. In the last line, scoring exactly 5 against a target of 5 also wins, because the test is "reached", not "passed".
- **Hints:**
  - **Hint 1:** After the win, should the total keep changing? What does that tell you about when to add?
  - **Hint 2:** Only add points while `total < target`, then decide what to return from the total.
  - **Hint 3:** Add points only while the total is below the target. Return `'Winner!'` when the total has reached the target, otherwise the playing text.
- **Starter code:**

  ```js
  function makeScoreKeeper(target) {
    // TODO: keep the total in a let box, starting at 0
    // TODO: return a function that adds points (until the target is reached) and returns the status text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Three Levels Deep

- **Difficulty:** Medium
- **Concepts:** arrows nested three deep, closures remembering several boxes, partial application
- **Problem description:** A straight line on a graph is described by a **slope** and an **intercept**: the height at position `x` is `slope * x + intercept`. Write `makeLine` as an arrow function that takes the slope and returns an arrow function that takes the intercept and returns an arrow function that takes `x` and returns the height. Three levels deep: the innermost arrow must remember **both** earlier values. Because each level is a function, you can stop early and keep the half-built result, for example a family of lines with the same slope.
- **Input:** `slope`, then `intercept`, then `x`, all numbers, supplied one call at a time.
- **Output:** `slope * x + intercept`.
- **Constraints:** `makeLine` must be an arrow whose body is another arrow, whose body is another arrow.
- **Example:**

  ```text
  Input:  makeLine(2)(3)(10)
  Output: 23
  Input:  const doubleLine = makeLine(2);  doubleLine(1)(4)
  Output: 9
  Input:  doubleLine(0)(4)
  Output: 8
  ```

- **Explanation:** `makeLine(2)` remembers slope 2 and returns a function waiting for an intercept. `makeLine(2)(3)` also remembers intercept 3 and waits for `x`. With `x = 10`: `2 * 10 + 3 = 23`. The half-built `doubleLine` can be reused with different intercepts.
- **Hints:**
  - **Hint 1:** Read it as three functions, each returning the next one.
  - **Hint 2:** The innermost function sees `x` as its own parameter and the other two through the scope chain.
  - **Hint 3:** Three nested arrows with one parameter each: slope, then intercept, then x. The innermost body works out the height.
- **Starter code:**

  ```js
  const makeLine = (slope) => {
    // TODO: return an arrow taking intercept that returns an arrow taking x
    //       that returns slope * x + intercept
  };
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Streak Tracker

- **Difficulty:** Medium
- **Concepts:** closure remembering the previous value, run-length counting, a comparison with a not-yet-set box
- **Problem description:** A habit app counts how many days in a row something happened. Write `makeStreakTracker()`. It returns a function that takes a value and returns the **length of the current streak**: how many times in a row that same value has now arrived, counting this one. A different value than last time starts a new streak at 1. The first value ever received is a streak of 1. This "compare with the previous element" move is the core of many array algorithms, and here it needs only two boxes.
- **Input:** none for the factory; the returned function takes `value` (a number or a string).
- **Output:** the length of the current run of equal values.
- **Constraints:** compare with `===`; each tracker is independent; values are never `undefined`.
- **Example:**

  ```text
  const streak = makeStreakTracker();
  streak(5)  -> 1
  streak(5)  -> 2
  streak(5)  -> 3
  streak(7)  -> 1
  streak(5)  -> 1
  streak(5)  -> 2
  ```

- **Explanation:** The first 5 starts a streak of 1, and two more 5s extend it to 3. A 7 breaks the run, so the length restarts at 1. The following 5 is also a new run, since the previous value was 7, then the next 5 extends it to 2.
- **Hints:**
  - **Hint 1:** What two things must the tracker remember about the past?
  - **Hint 2:** Before the first call there is no previous value; a box holding `undefined` never equals a real value.
  - **Hint 3:** If the value equals the previous one, add 1 to the streak. Otherwise reset the streak to 1 and remember the new value. Return the streak.
- **Starter code:**

  ```js
  function makeStreakTracker() {
    // TODO: keep previous (not set yet) and streak (0) in let boxes
    // TODO: return a function that compares value with previous and returns the streak length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Three Bugs, One Function

- **Difficulty:** Medium
- **Concepts:** accidental global, accidental shadow, temporal dead zone, reading errors one at a time
- **Problem description:** `checkoutTotal(price, quantity, isMember)` should return the order total: the subtotal, minus 50% for members, plus 25% tax on what is left. The starter code has **three different scope bugs**, one from each family in this lesson. It will not run until the first bug is fixed, and the others only show up afterwards, so fix one, run, read the next message, and repeat. When it works, `typeof subtotal` outside must be `'undefined'`.
- **Input:** `price` and `quantity`: numbers that are 0 or more; `isMember`: a boolean.
- **Output:** the total, a number.
- **Constraints:** keep the function and helper names; fix the bugs without changing the formulas.
- **Example:**

  ```text
  Input:  checkoutTotal(10, 4, false)
  Output: 50
  Input:  checkoutTotal(10, 4, true)
  Output: 25
  ```

- **Explanation:** For `(10, 4, false)`: subtotal 40, no discount, tax is 10, total 50. For a member: discount 20 leaves 20, the tax is 5, total 25. The three bugs: one line forgets a declaration, one inner `let` hides the real discount box, and one helper is used above the line that creates it.
- **Hints:**
  - **Hint 1:** Run the starter and read the error message. Which of the three scope problems does it name?
  - **Hint 2:** The silent bugs give wrong answers or leave traces; look for a missing keyword, and for a `let` that makes a second box with an existing name.
  - **Hint 3:** Declare `subtotal` with `const`; change the inner `let discount = ...` into a plain assignment; move the `taxOn` line above the line that calls it.
- **Starter code:**

  ```js
  function checkoutTotal(price, quantity, isMember) {
    subtotal = price * quantity; // TODO: bug 1
    let discount = 0;
    if (isMember) {
      let discount = subtotal * 0.5; // TODO: bug 2
    }
    const taxable = subtotal - discount;
    const total = taxable + taxOn(taxable); // TODO: bug 3
    const taxOn = (amount) => amount * 0.25;
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can follow the scope chain from a block to a function to the global scope and say which box a name finds.
- [ ] I can predict shadowing puzzles on paper and check them against the computer.
- [ ] I declare a variable outside a block or loop when I need it afterwards.
- [ ] I can explain why `var` leaks out of an `if` or `for`, and I write `let` and `const`.
- [ ] I can say what happens when a function, a `var` and a `const` are used before their lines.
- [ ] I can write a closure that keeps a private counter, total or previous value, and I put the private box in the outer function.
- [ ] I can write arrow functions with block bodies, implicit returns and zero, one or several parameters.
- [ ] I can write a function that returns an arrow function and explain which variables it remembers.
- [ ] I can find and fix an accidental global, an accidental shadow and a use before declaration.
- [ ] I can choose between an arrow function and a function declaration and give a reason.

## Solutions and Explanations

### Solution 01: Read the Outer Constant

```js
const assert = require('node:assert/strict');

const TAX_RATE = 0.25;

function priceWithTax(price) {
  const tax = price * TAX_RATE;
  return price + tax;
}

assert.equal(priceWithTax(100), 125);
assert.equal(priceWithTax(0), 0); // edge case: nothing to tax
assert.equal(priceWithTax(10), 12.5); // additional test: a decimal answer
assert.equal(typeof tax, 'undefined'); // the local box is invisible outside the function
console.log('Solution 01: all tests passed');
```

**Approach:** `price` is a parameter and `tax` is a local box, both in the function's room. `TAX_RATE` is in neither: the lookup walks outward and finds it in the global scope. Reading an outer variable needs no special syntax; you just use its name. Keeping the rate in one place means a later change touches one line.

**Dry run:** the call `priceWithTax(100)`.

| Step | Line | Name looked up | Found in | Value |
|---|---|---|---|---|
| 1 | call `priceWithTax(100)` | `price` | the function's room (parameter) | 100 |
| 2 | `const tax = price * TAX_RATE;` | `price`, then `TAX_RATE` | function room, then the global scope | 100 and 0.25, so `tax` = 25 |
| 3 | `return price + tax;` | `price`, `tax` | function room | 100 + 25 = 125 |

**Time complexity:** O(1). One multiplication and one addition.

**Space complexity:** O(1) auxiliary. One extra box, `tax`.

**Edge cases:** A price of 0 gives 0. If the function declared its own `TAX_RATE`, that box would shadow the global one (Problem 02), so the global value would be ignored.

**Additional test:** `priceWithTax(10)` returns `12.5` (also asserted in the code above).

### Solution 02: A Parameter Hides the Outer Name

```js
const assert = require('node:assert/strict');

const score = 10;

function bonusScore(score) {
  return score + 5;
}

assert.equal(bonusScore(1), 6);
assert.equal(bonusScore(0), 5); // edge case: zero
assert.equal(bonusScore(-5), 0); // additional test: a negative score
assert.equal(score, 10); // the global box was never touched
console.log('Solution 02: all tests passed');
```

**Approach:** The parameter `score` is a new box in the function's room. When the body asks for `score`, the nearest room answers first, so the global box is never consulted. The two boxes are unrelated even though they share a label, and changing the parameter could never change the global.

**Dry run:** the call `bonusScore(1)`.

| Step | What happens | Local `score` | Global `score` | Handed back |
|---|---|---|---|---|
| 1 | The call builds the parameter box and fills it with the argument. | 1 | 10 | |
| 2 | `score + 5` looks up `score`, finds the **local** box first, and works out 1 + 5. | 1 | 10 | |
| 3 | `return` hands back 6. The local box is thrown away. | (gone) | 10 | 6 |

**Time complexity:** O(1). One addition.

**Space complexity:** O(1) auxiliary. The parameter box is part of the call itself.

**Edge cases:** Negative inputs work like any number. The global value 10 never appears in an answer.

**Additional test:** `bonusScore(-5)` returns `0` (also asserted in the code above).

### Solution 03: A Box Inside the Function

```js
const assert = require('node:assert/strict');

function describeSquare(side) {
  const area = side * side;
  return `Square of side ${side} has area ${area}`;
}

assert.equal(describeSquare(3), 'Square of side 3 has area 9');
assert.equal(describeSquare(0), 'Square of side 0 has area 0'); // edge case: no area at all
assert.equal(describeSquare(2.5), 'Square of side 2.5 has area 6.25'); // additional test
assert.equal(typeof area, 'undefined'); // area lives only while describeSquare runs
console.log('Solution 03: all tests passed');
```

**Approach:** The multiplication gets a name (`area`) so that the sentence reads clearly. Both `side` and `area` belong to the function's room: they are created on the call and destroyed on return. The template literal inserts the two values. The final `typeof area` shows that the top level cannot see into the function.

**Dry run:** the call `describeSquare(3)`.

| Step | Line | `side` | `area` | Handed back |
|---|---|---|---|---|
| 1 | call `describeSquare(3)` | 3 | (none) | |
| 2 | `const area = side * side;` | 3 | 9 | |
| 3 | `return` builds `Square of side 3 has area 9` | 3 | 9 | the sentence |
| 4 | the call ends, so the room is thrown away | (gone) | (gone) | |

**Time complexity:** O(1). One multiplication and one string build of fixed size.

**Space complexity:** O(1) auxiliary. One extra box, plus the returned string.

**Edge cases:** A side of 0 gives area 0. Decimal sides work; `2.5 * 2.5` is exactly `6.25`.

**Additional test:** `describeSquare(2.5)` returns `'Square of side 2.5 has area 6.25'` (also asserted in the code above).

### Solution 04: A Box Inside the Braces

```js
const assert = require('node:assert/strict');

function bonusForWinner(score, isWinner) {
  let bonus = 0;
  if (isWinner) {
    const winnerBonus = 50;
    bonus = winnerBonus;
  }
  return score + bonus;
}

assert.equal(bonusForWinner(100, true), 150);
assert.equal(bonusForWinner(100, false), 100);
assert.equal(bonusForWinner(0, true), 50); // edge case: a winner with no points yet
assert.equal(typeof winnerBonus, 'undefined'); // the block's box is invisible outside
console.log('Solution 04: all tests passed');
```

**Approach:** The answer is needed after the block, so `bonus` is declared **outside** it with `let` (it is reassigned). `winnerBonus` is used only inside, so a `const` in the block is enough, and it disappears at the closing brace. `bonus = winnerBonus;` has no `let`, so it changes the existing outer box rather than making a new one.

**Dry run:** the call `bonusForWinner(100, true)`.

| Step | Line | `bonus` | `winnerBonus` |
|---|---|---|---|
| 1 | call with `score` = 100, `isWinner` = `true` | (none) | (none) |
| 2 | `let bonus = 0;` | 0 | (none) |
| 3 | `if (isWinner) {` is true: enter the block | 0 | (none) |
| 4 | `const winnerBonus = 50;` | 0 | 50 |
| 5 | `bonus = winnerBonus;` | 50 | 50 |
| 6 | `}` the block ends | 50 | (gone) |
| 7 | `return score + bonus;` is 100 + 50 | 50 | (gone) |

**Time complexity:** O(1). One decision and one addition.

**Space complexity:** O(1) auxiliary. Two small boxes.

**Edge cases:** For a non-winner the block never runs, `bonus` stays 0 and the score is returned unchanged. A score of 0 works.

**Additional test:** `bonusForWinner(0, true)` returns `50` (also asserted in the code above).

### Solution 05: The Loop's Own Counter

```js
const assert = require('node:assert/strict');

function sumWithCounterReport(n) {
  let total = 0;
  for (let i = 1; i <= n; i = i + 1) {
    total = total + i;
  }
  return total + ' ' + typeof i;
}

assert.equal(sumWithCounterReport(5), '15 undefined');
assert.equal(sumWithCounterReport(0), '0 undefined'); // edge case: the loop body never runs
assert.equal(sumWithCounterReport(1), '1 undefined'); // additional test
assert.equal(sumWithCounterReport(10), '55 undefined');
console.log('Solution 05: all tests passed');
```

**Approach:** `total` is declared before the loop, so it belongs to the function's room and survives the loop. `i` is declared in the loop header, so it belongs to the loop's own room and is thrown away when the loop ends. After the loop, `typeof i` finds no box and answers `'undefined'`; it does not crash, which is what makes `typeof` a safe test. Joining a number and text with `+` gives text.

**Dry run:** the call `sumWithCounterReport(3)`.

| Step | Line | `total` | `i` |
|---|---|---|---|
| 1 | `let total = 0;` | 0 | (none) |
| 2 | loop pass 1: `total = total + i;` | 1 | 1 |
| 3 | loop pass 2 | 3 | 2 |
| 4 | loop pass 3 | 6 | 3 |
| 5 | the update makes `i` 4, the test `4 <= 3` fails, the loop ends | 6 | (gone) |
| 6 | `return total + ' ' + typeof i;` gives `'6 undefined'` | 6 | (gone) |

**Time complexity:** O(n), where n is the input number: the loop body runs n times.

**Space complexity:** O(1) auxiliary. Two numbers.

**Edge cases:** With `n = 0` the loop never runs and the total is 0. Using `var i` instead would make `i` visible after the loop, and `typeof i` would be `'number'`.

**Additional test:** `sumWithCounterReport(1)` returns `'1 undefined'` (also asserted in the code above).

### Solution 06: Helper Below, Caller Above

```js
const assert = require('node:assert/strict');

function totalWithShipping(price) {
  return price + shippingFor(price);
}

function shippingFor(price) {
  if (price >= 50) {
    return 0;
  }
  return 5;
}

assert.equal(totalWithShipping(20), 25);
assert.equal(totalWithShipping(50), 50); // edge case: exactly 50 ships free
assert.equal(totalWithShipping(49), 54); // additional test: just under the limit
assert.equal(totalWithShipping(0), 5);
assert.equal(shippingFor(100), 0);
console.log('Solution 06: all tests passed');
```

**Approach:** Before running any line, JavaScript registers every function declaration in the file, so by the time `totalWithShipping(20)` is called at the bottom, `shippingFor` is already known even though its text comes later. The two functions each have their own parameter called `price`; those are separate boxes in separate rooms. The helper makes one decision, and the caller adds its answer.

**Dry run:** the call `totalWithShipping(20)`.

| Step | What happens | `price` in `totalWithShipping` | `price` in `shippingFor` | Result |
|---|---|---|---|---|
| 1 | call `totalWithShipping(20)` | 20 | (none) | |
| 2 | `shippingFor(price)` is called with 20 | 20 | 20 | |
| 3 | `20 >= 50` is false, so `return 5;` | 20 | (gone) | 5 |
| 4 | `price + 5` is 20 + 5, and that is returned | 20 | (gone) | 25 |

**Time complexity:** O(1). One comparison and one addition.

**Space complexity:** O(1) auxiliary. Only the parameter boxes of two calls.

**Edge cases:** Exactly 50 qualifies for free shipping because the test is `>=`. A price of 0 pays 5.

**Additional test:** `totalWithShipping(49)` returns `54` (also asserted in the code above).

### Solution 07: The First Arrow

```js
const assert = require('node:assert/strict');

const square = (number) => {
  return number * number;
};

assert.equal(square(4), 16);
assert.equal(square(-3), 9);
assert.equal(square(0), 0); // edge case: zero squared
assert.equal(square(1.5), 2.25); // additional test: a decimal
assert.equal(typeof square, 'function');
console.log('Solution 07: all tests passed');
```

**Approach:** `(number) => { ... }` is a function with one parameter and a body. Because the body is wrapped in braces, JavaScript runs it like any function body and nothing comes out unless a `return` sends it out. The arrow function itself is a value, so it is stored in a `const`: the name `square` can never be pointed at something else.

**Dry run:** the call `square(4)`.

| Step | What happens | `number` | Handed back |
|---|---|---|---|
| 1 | The call builds the parameter box and fills it with 4. | 4 | |
| 2 | `return number * number;` works out 4 * 4. | 4 | |
| 3 | 16 is handed back and the body ends. | (gone) | 16 |

**Time complexity:** O(1). One multiplication.

**Space complexity:** O(1) auxiliary. Only the parameter.

**Edge cases:** Squaring a negative number gives a positive one. Zero stays zero. Forgetting `return` would hand back `undefined` (Problem 16).

**Additional test:** `square(1.5)` returns `2.25` (also asserted in the code above).

### Solution 08: Arrow With an Implicit Return

```js
const assert = require('node:assert/strict');

const cube = (number) => number * number * number;

assert.equal(cube(3), 27);
assert.equal(cube(-2), -8);
assert.equal(cube(0), 0); // edge case: zero
assert.equal(cube(0.5), 0.125); // additional test: a decimal that a computer stores exactly
console.log('Solution 08: all tests passed');
```

**Approach:** With no braces after the arrow, whatever expression follows is the function's result, so `return` is unnecessary and in fact not allowed there. The three-factor product is one expression. The single line is exactly the same function as the block version `(number) => { return number * number * number; }`.

**Dry run:** the call `cube(3)`.

| Step | Expression being worked out | Value |
|---|---|---|
| 1 | the call fills `number` with 3 | |
| 2 | `number * number` is 3 * 3 | 9 |
| 3 | `9 * number` is 9 * 3 | 27 |
| 4 | the value of the expression is handed back automatically | 27 |

**Time complexity:** O(1). Two multiplications.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Negative numbers stay negative when cubed. `0.5 * 0.5 * 0.5` is exactly `0.125`.

**Additional test:** `cube(0.5)` returns `0.125` (also asserted in the code above).

### Solution 09: No Parameters, Empty Parentheses

```js
const assert = require('node:assert/strict');

const secondsPerDay = () => 24 * 60 * 60;

assert.equal(secondsPerDay(), 86400);
assert.equal(secondsPerDay() / 24, 3600); // additional test: seconds per hour
assert.equal(typeof secondsPerDay, 'function'); // edge case: the name alone is the function itself
assert.equal(typeof secondsPerDay(), 'number'); // the call gives a number
console.log('Solution 09: all tests passed');
```

**Approach:** The empty parentheses say "this function takes no input". The expression after the arrow is worked out each time the function is called and returned automatically. Writing `secondsPerDay` without parentheses gives you the function as a value (so `typeof` says `'function'`), and `secondsPerDay()` runs it and gives the number.

**Dry run:** the call `secondsPerDay()`.

| Step | What happens | Value |
|---|---|---|
| 1 | The call starts. There are no parameter boxes to fill. | |
| 2 | `24 * 60` is worked out first | 1440 |
| 3 | `1440 * 60` | 86400 |
| 4 | the value is handed back | 86400 |

**Time complexity:** O(1). Two multiplications.

**Space complexity:** O(1) auxiliary. No boxes.

**Edge cases:** There is no input to vary. The trap is forgetting the parentheses when calling: `secondsPerDay + 1` adds 1 to a function and gives text, not 86401.

**Additional test:** `secondsPerDay() / 24` returns `3600` (also asserted in the code above).

### Solution 10: One Parameter, No Parentheses

```js
const assert = require('node:assert/strict');

const isEven = number => number % 2 === 0;

assert.equal(isEven(4), true);
assert.equal(isEven(7), false);
assert.equal(isEven(0), true); // edge case: zero is even
assert.equal(isEven(-2), true); // additional test: a negative even number
assert.equal(isEven(-3), false);
console.log('Solution 10: all tests passed');
```

**Approach:** An even number leaves remainder 0 when divided by 2. `number % 2` works out the remainder, then `=== 0` asks the question, and the yes-or-no answer is the function's result. With exactly one parameter and no default, the parentheses around it are optional, so `number => ...` and `(number) => ...` mean the same thing.

**Dry run:** the calls `isEven(7)` and `isEven(4)`.

| Step | Call | `number % 2` | `=== 0` asks | Handed back |
|---|---|---|---|---|
| 1 | `isEven(7)` | 1 | `1 === 0` | `false` |
| 2 | `isEven(4)` | 0 | `0 === 0` | `true` |
| 3 | `isEven(-3)` | -1 | `-1 === 0` | `false` |

**Time complexity:** O(1). One remainder and one comparison.

**Space complexity:** O(1) auxiliary. No boxes.

**Edge cases:** `-2 % 2` is `-0`, and `-0 === 0` is `true`, so negative even numbers work. A negative odd number leaves `-1`, which is not 0.

**Additional test:** `isEven(-2)` returns `true` (also asserted in the code above).

### Solution 11: A Counter That Remembers

```js
const assert = require('node:assert/strict');

function makeClickCounter() {
  let clicks = 0;
  return function () {
    clicks = clicks + 1;
    return clicks;
  };
}

const counter = makeClickCounter();
assert.equal(counter(), 1);
assert.equal(counter(), 2);
assert.equal(counter(), 3);
const other = makeClickCounter();
assert.equal(other(), 1); // edge case: a new counter starts from its own zero
assert.equal(counter(), 4); // additional test: the first counter was not disturbed
assert.equal(typeof clicks, 'undefined'); // the count is private
console.log('Solution 11: all tests passed');
```

**Approach:** `clicks` is created once per call of `makeClickCounter`, in that call's room. The returned function was written inside that room, so it keeps a link to the `clicks` box even after `makeClickCounter` has returned. Every call of the returned function reads, updates and returns that same box. If `let clicks = 0;` were inside the returned function, each call would build a fresh box and always answer 1.

**Dry run:**

| Step | Line | `clicks` of `counter` | `clicks` of `other` | Returned |
|---|---|---|---|---|
| 1 | `const counter = makeClickCounter();` | 0 | (none) | a function |
| 2 | `counter()` | 1 | (none) | 1 |
| 3 | `counter()` | 2 | (none) | 2 |
| 4 | `counter()` | 3 | (none) | 3 |
| 5 | `const other = makeClickCounter();` | 3 | 0 | a function |
| 6 | `other()` | 3 | 1 | 1 |
| 7 | `counter()` | 4 | 1 | 4 |

**Time complexity:** O(1) per call. One addition.

**Space complexity:** O(1) auxiliary per counter: one remembered box.

**Edge cases:** A second counter is independent. Nothing outside can read or reset `clicks`: `typeof clicks` at the top level is `'undefined'`.

**Additional test:** the first counter's fourth call returns `4` even after `other` was used (also asserted in the code above).

### Solution 12: Remember the Tip

```js
const assert = require('node:assert/strict');

function makeTipAdder(tip) {
  return (bill) => bill + tip;
}

const addTwo = makeTipAdder(2);
const addFive = makeTipAdder(5);
assert.equal(addTwo(10), 12);
assert.equal(addTwo(0), 2); // edge case: a bill of zero
assert.equal(addFive(10), 15); // additional test: a different tip
assert.equal(addTwo(10), 12); // the first adder still remembers 2
assert.equal(makeTipAdder(0)(7), 7);
console.log('Solution 12: all tests passed');
```

**Approach:** The parameter `tip` is a box in the room made by each call to `makeTipAdder`. The arrow `(bill) => bill + tip` is created inside that room, so it can see `tip`, and it carries the link with it after the call ends. The arrow has its own parameter `bill`, filled in each time it is called. Two calls to `makeTipAdder` make two rooms, so each arrow remembers a different tip.

**Dry run:**

| Step | Line | `tip` in addTwo's room | `tip` in addFive's room | `bill` | Returned |
|---|---|---|---|---|---|
| 1 | `const addTwo = makeTipAdder(2);` | 2 | (none) | | an arrow |
| 2 | `const addFive = makeTipAdder(5);` | 2 | 5 | | an arrow |
| 3 | `addTwo(10)` | 2 | 5 | 10 | 12 |
| 4 | `addFive(10)` | 2 | 5 | 10 | 15 |
| 5 | `addTwo(0)` | 2 | 5 | 0 | 2 |

**Time complexity:** O(1) per call. One addition.

**Space complexity:** O(1) auxiliary per adder: one remembered number.

**Edge cases:** A tip of 0 returns the bill unchanged. A bill of 0 returns just the tip.

**Additional test:** `addFive(10)` returns `15` (also asserted in the code above).

### Solution 13: Inner Function Reads Outer Locals

```js
const assert = require('node:assert/strict');

function finalBill(subtotal, tipPercent) {
  const tipFactor = tipPercent / 100;

  function tipAmount() {
    return subtotal * tipFactor;
  }

  return subtotal + tipAmount();
}

assert.equal(finalBill(80, 25), 100);
assert.equal(finalBill(50, 0), 50); // edge case: no tip
assert.equal(finalBill(60, 50), 90); // additional test
assert.equal(finalBill(0, 20), 0);
console.log('Solution 13: all tests passed');
```

**Approach:** `tipAmount` declares nothing of its own, so each name in its body is looked up outward. `subtotal` and `tipFactor` are not in `tipAmount`'s room, so the lookup moves to `finalBill`'s room and finds them. The function declaration is hoisted, so it could be called anywhere in `finalBill`, and the final line does exactly that.

**Dry run:** the call `finalBill(80, 25)`.

| Step | What happens | `subtotal` | `tipFactor` | Result |
|---|---|---|---|---|
| 1 | call; the parameters are filled | 80 | (none) | |
| 2 | `const tipFactor = tipPercent / 100;` is 25 / 100 | 80 | 0.25 | |
| 3 | `tipAmount()` is called. It looks for `subtotal`, finds nothing in its own room, and takes `finalBill`'s box; same for `tipFactor` | 80 | 0.25 | 80 * 0.25 = 20 |
| 4 | `subtotal + tipAmount()` is 80 + 20, returned | 80 | 0.25 | 100 |

**Time complexity:** O(1). A division, a multiplication and an addition.

**Space complexity:** O(1) auxiliary. One extra box, plus the temporary call of `tipAmount`.

**Edge cases:** A tip percent of 0 gives a factor of 0, so the bill equals the subtotal. A subtotal of 0 gives 0.

**Additional test:** `finalBill(60, 50)` returns `90` (also asserted in the code above).

### Solution 14: Predict the Shadow

```js
const assert = require('node:assert/strict');

const planet = 'Earth';

function visit() {
  const planet = 'Mars';
  return planet;
}

function describeTrip() {
  return visit() + ' then ' + planet;
}

function predictTrip() {
  return 'Mars then Earth';
}

assert.equal(predictTrip(), 'Mars then Earth');
assert.equal(predictTrip(), describeTrip()); // the prediction matches the real code
assert.equal(visit(), 'Mars'); // additional test: the local box wins inside visit
assert.equal(planet, 'Earth'); // the global box was never changed
console.log('Solution 14: all tests passed');
```

**Approach:** For each use of `planet`, start in the room where the use is written. Inside `visit` the room has its own `planet` (`'Mars'`), so that is the one found. Inside `describeTrip` there is no `planet` in the room, so the search goes outward and finds the global `'Earth'`. Join the halves with the middle text: `'Mars then Earth'`. Writing the answer before running is the skill; the assertions then confirm it.

**Dry run:** the call `describeTrip()`.

| Step | Expression | Name looked up | Found in | Value |
|---|---|---|---|---|
| 1 | `visit()` is called | | | |
| 2 | inside `visit`: `return planet;` | `planet` | `visit`'s own room | `'Mars'` |
| 3 | back in `describeTrip`: `' then '` | | a literal | `' then '` |
| 4 | `planet` | `planet` | not in `describeTrip`, so the global scope | `'Earth'` |
| 5 | the three pieces are joined | | | `'Mars then Earth'` |

**Time complexity:** O(1). Fixed text and two calls.

**Space complexity:** O(1) auxiliary. A few short strings.

**Edge cases:** The main trap is answering `'Mars then Mars'` by assuming the shadow spreads. It does not: each room only affects code written inside it.

**Additional test:** `visit()` returns `'Mars'` and the global `planet` is still `'Earth'` (both asserted in the code above).

### Solution 15: Fix the Vanishing Loop Variable

```js
const assert = require('node:assert/strict');

function firstSquareOver(limit) {
  let n = 1;
  while (n * n <= limit) {
    n = n + 1;
  }
  return n;
}

assert.equal(firstSquareOver(10), 4);
assert.equal(firstSquareOver(0), 1); // edge case: 1 * 1 is already over 0
assert.equal(firstSquareOver(16), 5); // additional test: a perfect square is not "over" itself
assert.equal(firstSquareOver(1), 2);
console.log('Solution 15: all tests passed');
```

**Approach:** `n` is needed after the loop, so it must live in the function's room, not the loop's. Declaring `let n = 1;` first does that. A `while` loop with the same test then increases `n` until `n * n` finally exceeds the limit, and `return n;` can see the box. Declaring a variable in the header of a `for` is perfect when only the loop needs it, and a mistake when the code after the loop needs it too.

**Dry run:** the call `firstSquareOver(10)`.

| Step | `n` | Test `n * n <= limit` | Action |
|---|---|---|---|
| 1 | 1 | 1 <= 10 is true | `n = 2` |
| 2 | 2 | 4 <= 10 is true | `n = 3` |
| 3 | 3 | 9 <= 10 is true | `n = 4` |
| 4 | 4 | 16 <= 10 is false | the loop ends |
| 5 | 4 | | `return n;` hands back 4 |

**Time complexity:** O(sqrt(limit)). `n` grows by 1 until `n * n` passes the limit, which takes about the square root of `limit` steps.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A limit of 0 returns 1 without entering the loop. For 16, `4 * 4` equals the limit but is not greater than it, so the loop continues to 5.

**Additional test:** `firstSquareOver(16)` returns `5` (also asserted in the code above).

### Solution 16: Fix the Missing Return in an Arrow

```js
const assert = require('node:assert/strict');

const applyCoupon = (price, coupon) => price - coupon;

assert.equal(applyCoupon(50, 8), 42);
assert.equal(applyCoupon(10, 10), 0); // edge case: the coupon wipes out the price
assert.equal(applyCoupon(7.5, 0.5), 7); // additional test: decimals
const brokenVersion = (price, coupon) => { price - coupon; };
assert.equal(brokenVersion(50, 8), undefined); // what the starter code did
console.log('Solution 16: all tests passed');
```

**Approach:** After `=>`, braces mean "here comes a body of statements". Inside a body, an expression on its own line is worked out and forgotten, so the function falls off the end and hands back `undefined`. Removing the braces turns the part after the arrow into a single expression whose value is returned automatically. The other valid fix is to keep the braces and write `return price - coupon;`.

**Dry run:** the call `applyCoupon(50, 8)` on the broken and fixed versions.

| Step | Version | What the body does | Handed back |
|---|---|---|---|
| 1 | broken: `{ price - coupon; }` | works out 42, discards it, reaches the closing brace | `undefined` |
| 2 | fixed: `=> price - coupon` | works out 42 and returns it automatically | 42 |

**Time complexity:** O(1). One subtraction.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A coupon equal to the price gives 0. A coupon larger than the price gives a negative number; the problem does not forbid that.

**Additional test:** `applyCoupon(7.5, 0.5)` returns `7` (also asserted in the code above).

### Solution 17: Pass It In, Do Not Peek

```js
const assert = require('node:assert/strict');

function subtotalOf(price, quantity) {
  const subtotal = price * quantity;
  return subtotal;
}

function totalWithTax(price, quantity) {
  const subtotal = subtotalOf(price, quantity);
  return subtotal + subtotal * 0.25;
}

assert.equal(totalWithTax(10, 4), 50);
assert.equal(totalWithTax(0, 5), 0); // edge case: nothing to buy
assert.equal(totalWithTax(8, 1), 10); // additional test
assert.equal(typeof subtotal, 'undefined'); // neither function's box leaks out
console.log('Solution 17: all tests passed');
```

**Approach:** `subtotal` inside `subtotalOf` is local to that call and is thrown away when the call ends, so `totalWithTax` cannot see it. What does cross between rooms is the **value** the function returns. `totalWithTax` calls `subtotalOf`, receives 40, and stores it in its own new box, which happens to share the name `subtotal`. The two boxes are separate, like two people with the same name in different classrooms.

**Dry run:** the call `totalWithTax(10, 4)`.

| Step | What happens | `totalWithTax` boxes | `subtotalOf` boxes | Result |
|---|---|---|---|---|
| 1 | call `totalWithTax(10, 4)` | `price` 10, `quantity` 4 | (none) | |
| 2 | `subtotalOf(price, quantity)` is called and builds its room | `price` 10, `quantity` 4 | `price` 10, `quantity` 4, `subtotal` 40 | |
| 3 | `return subtotal;` hands back 40, and that room is thrown away | `price` 10, `quantity` 4 | (gone) | 40 |
| 4 | `const subtotal = 40;` is stored in this function's own room | `subtotal` 40 | (gone) | |
| 5 | `subtotal + subtotal * 0.25` is 40 + 10 | `subtotal` 40 | (gone) | 50 |

**Time complexity:** O(1). A multiplication, then a multiplication and an addition.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A quantity of 0 gives subtotal 0 and total 0.

**Additional test:** `totalWithTax(8, 1)` returns `10` (also asserted in the code above).

### Solution 18: Arrow With a Default Parameter

```js
const assert = require('node:assert/strict');

const greetPerson = (name = 'friend') => 'Hello, ' + name + '!';

assert.equal(greetPerson('Maya'), 'Hello, Maya!');
assert.equal(greetPerson(), 'Hello, friend!');
assert.equal(greetPerson(undefined), 'Hello, friend!'); // passing undefined also uses the default
assert.equal(greetPerson(''), 'Hello, !'); // edge case: an empty string is a real value
console.log('Solution 18: all tests passed');
```

**Approach:** `name = 'friend'` in the parameter list means "if the caller gives no value, or gives `undefined`, use `'friend'`". The parentheses are required once a default is present; without a default, `name => ...` would be legal. No `if` is needed because the language handles the missing argument for you. The default applies only to `undefined`, so an empty string, which is a real value, is kept.

**Dry run:**

| Step | Call | Argument received | `name` becomes | Handed back |
|---|---|---|---|---|
| 1 | `greetPerson('Maya')` | `'Maya'` | `'Maya'` | `'Hello, Maya!'` |
| 2 | `greetPerson()` | nothing (`undefined`) | the default `'friend'` | `'Hello, friend!'` |
| 3 | `greetPerson('')` | `''` | `''` (not `undefined`) | `'Hello, !'` |

**Time complexity:** O(n), where n is the number of characters in the final text (joining strings copies characters; real engines may optimise).

**Space complexity:** O(n) for the returned string.

**Edge cases:** Passing `undefined` explicitly also triggers the default. An empty string does not.

**Additional test:** `greetPerson('')` returns `'Hello, !'` (also asserted in the code above).

### Solution 19: Remember the Last Value

```js
const assert = require('node:assert/strict');

function makeMemoryBox(startValue) {
  let stored = startValue;
  return (value) => {
    if (value !== undefined) {
      stored = value;
    }
    return stored;
  };
}

const box = makeMemoryBox('empty');
assert.equal(box(), 'empty');
assert.equal(box('hello'), 'hello');
assert.equal(box(), 'hello');
assert.equal(box(0), 0); // edge case: zero is stored even though it is falsy
assert.equal(box(), 0);
const other = makeMemoryBox(5);
assert.equal(other(), 5); // additional test: a separate box with its own memory
assert.equal(box(), 0);
console.log('Solution 19: all tests passed');
```

**Approach:** `stored` is created once per call of `makeMemoryBox` and is shared by every call of the returned arrow, so changes persist. The arrow's own parameter `value` is rebuilt on each call: it holds `undefined` when the caller passes nothing. Testing `value !== undefined` (not `if (value)`) lets `0`, `''` and `false` be stored as real values.

**Dry run:**

| Step | Line | `value` | `stored` afterwards | Returned |
|---|---|---|---|---|
| 1 | `const box = makeMemoryBox('empty');` | | `'empty'` | an arrow |
| 2 | `box()` | `undefined` | `'empty'` | `'empty'` |
| 3 | `box('hello')` | `'hello'` | `'hello'` | `'hello'` |
| 4 | `box()` | `undefined` | `'hello'` | `'hello'` |
| 5 | `box(0)` | `0` | `0` | `0` |
| 6 | `box()` | `undefined` | `0` | `0` |

**Time complexity:** O(1) per call. One comparison.

**Space complexity:** O(1) auxiliary per box: one remembered value.

**Edge cases:** Storing a falsy value works because the test is `!== undefined`. There is no way here to store `undefined` itself, which is acceptable for this problem.

**Additional test:** a second box `makeMemoryBox(5)` keeps its own value (also asserted in the code above).

### Solution 20: Fix the Too-Early Arrow

```js
const assert = require('node:assert/strict');

function priceReport(price) {
  const addTax = (amount) => amount + amount * 0.25;
  const withTax = addTax(price);
  return 'Total: ' + withTax;
}

assert.equal(priceReport(100), 'Total: 125');
assert.equal(priceReport(0), 'Total: 0'); // edge case: nothing to tax
assert.equal(priceReport(8), 'Total: 10'); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** A `const` name is registered at the start of its room but locked until its declaration line runs (the temporal dead zone), so a call placed above that line fails. Swapping the two lines puts the definition first. The rule of thumb: define a `const` helper above the first line that uses it.

**Dry run:** the call `priceReport(100)`.

| Step | Line | `addTax` | `withTax` |
|---|---|---|---|
| 1 | call; the room starts with `addTax` and `withTax` locked | locked | locked |
| 2 | `const addTax = (amount) => ...;` unlocks the name | the arrow | locked |
| 3 | `const withTax = addTax(price);` is 100 + 25 | the arrow | 125 |
| 4 | `return 'Total: ' + withTax;` | the arrow | 125 |

**Time complexity:** O(1). A few arithmetic steps and a string join.

**Space complexity:** O(1) auxiliary. Two small boxes.

**Edge cases:** The price 0 gives `'Total: 0'`. In the broken version every input fails, not only some, because the call always runs before the line.

**Additional test:** `priceReport(8)` returns `'Total: 10'` (also asserted in the code above).

#### Improved approach: a function declaration

```js
const assert = require('node:assert/strict');

function priceReport(price) {
  const withTax = addTax(price);
  return 'Total: ' + withTax;

  function addTax(amount) {
    return amount + amount * 0.25;
  }
}

assert.equal(priceReport(100), 'Total: 125');
assert.equal(priceReport(0), 'Total: 0');
assert.equal(priceReport(8), 'Total: 10');
console.log('Solution 20 (declaration): all tests passed');
```

**Trade-offs:** A function declaration is hoisted completely, so the helper may sit below the code that uses it, and the main steps read first. The cost is that code written after a `return` surprises some readers. The `const` arrow version is stricter (order matters, which catches mistakes) and keeps everything in reading order. Both are correct.

### Solution 21: Countdown That Stops at Zero

```js
const assert = require('node:assert/strict');

function makeCountdown(start) {
  let current = start;
  return () => {
    const shown = current;
    if (current > 0) {
      current = current - 1;
    }
    return shown;
  };
}

const countdown = makeCountdown(3);
assert.equal(countdown(), 3);
assert.equal(countdown(), 2);
assert.equal(countdown(), 1);
assert.equal(countdown(), 0);
assert.equal(countdown(), 0); // the guard keeps it at zero
assert.equal(makeCountdown(0)(), 0); // edge case: starting at zero
const second = makeCountdown(2);
assert.equal(second(), 2); // additional test: an independent countdown
assert.equal(countdown(), 0);
console.log('Solution 21: all tests passed');
```

**Approach:** `current` is the private box. To hand back the old value and also move on, the function first copies `current` into `shown`, then lowers `current` (only while it is above 0), and finally returns the copy. This "save the old value, then update" move is the same idea as the spare box in a swap. Returning `current` after lowering it would skip the starting number.

**Dry run:** the calls on `makeCountdown(2)`.

| Step | Call | `current` before | `shown` | `current` after | Returned |
|---|---|---|---|---|---|
| 1 | `makeCountdown(2)` | | | 2 | an arrow |
| 2 | first call | 2 | 2 | 1 | 2 |
| 3 | second call | 1 | 1 | 0 | 1 |
| 4 | third call | 0 | 0 | 0 (guard: not above 0) | 0 |
| 5 | fourth call | 0 | 0 | 0 | 0 |

**Time complexity:** O(1) per call. One comparison and one subtraction.

**Space complexity:** O(1) auxiliary per countdown: `current`, plus the call's temporary `shown`.

**Edge cases:** Starting at 0 returns 0 forever. After reaching 0 the guard prevents negative numbers.

**Additional test:** a second countdown `makeCountdown(2)` starts at `2` independently (also asserted in the code above).

### Solution 22: Running Total Keeper

```js
const assert = require('node:assert/strict');

function makeAccumulator(start) {
  let total = start;
  return (amount) => {
    total = total + amount;
    return total;
  };
}

const savings = makeAccumulator(100);
assert.equal(savings(10), 110);
assert.equal(savings(-30), 80);
assert.equal(savings(0), 80); // edge case: adding nothing
assert.equal(makeAccumulator(0)(5), 5); // additional test: a fresh accumulator
assert.equal(savings(20), 100); // the first one kept its own total
console.log('Solution 22: all tests passed');
```

**Approach:** The box `total` is created once per call of `makeAccumulator` and starts as a copy of `start` (a number is copied, so later changes to `total` never affect `start`). The returned arrow takes a new `amount` each call, adds it into the shared box, and returns the new total. Because the box lives in the outer function, the total survives from one call to the next.

**Dry run:**

| Step | Line | `amount` | `total` afterwards | Returned |
|---|---|---|---|---|
| 1 | `const savings = makeAccumulator(100);` | | 100 | an arrow |
| 2 | `savings(10)` | 10 | 110 | 110 |
| 3 | `savings(-30)` | -30 | 80 | 80 |
| 4 | `savings(0)` | 0 | 80 | 80 |
| 5 | `savings(20)` | 20 | 100 | 100 |

**Time complexity:** O(1) per call. One addition.

**Space complexity:** O(1) auxiliary per accumulator: one remembered number.

**Edge cases:** Adding 0 changes nothing. Negative amounts lower the total. A start of 0 works.

**Additional test:** `makeAccumulator(0)(5)` returns `5` (also asserted in the code above).

### Solution 23: Private Balance

```js
const assert = require('node:assert/strict');

function makeWallet(startingBalance) {
  let balance = startingBalance;
  return (amount) => {
    if (amount <= balance) {
      balance = balance - amount;
      return balance;
    }
    return -1;
  };
}

const wallet = makeWallet(100);
assert.equal(wallet(30), 70);
assert.equal(wallet(80), -1); // refused: only 70 left
assert.equal(wallet(70), 0); // edge case: spending exactly everything is allowed
assert.equal(wallet(1), -1);
assert.equal(wallet(0), 0); // additional test: spending nothing is always allowed
assert.equal(makeWallet(5)(6), -1);
console.log('Solution 23: all tests passed');
```

**Approach:** `balance` is a private box in the closure. The returned function makes one decision. If the amount fits (`amount <= balance`), it updates the box and returns the new balance. If not, it returns `-1` before touching the box, so a refused purchase leaves the balance exactly as it was. Because the box cannot be reached from outside, no other code can set it to a wrong number.

**Dry run:** the calls on `makeWallet(100)`.

| Step | Call | Test `amount <= balance` | `balance` afterwards | Returned |
|---|---|---|---|---|
| 1 | `makeWallet(100)` | | 100 | an arrow |
| 2 | `wallet(30)` | 30 <= 100, true | 70 | 70 |
| 3 | `wallet(80)` | 80 <= 70, false | 70 | -1 |
| 4 | `wallet(70)` | 70 <= 70, true | 0 | 0 |
| 5 | `wallet(1)` | 1 <= 0, false | 0 | -1 |

**Time complexity:** O(1) per call. One comparison, at most one subtraction.

**Space complexity:** O(1) auxiliary per wallet.

**Edge cases:** Spending exactly the balance is allowed (`<=`). Spending 0 returns the balance unchanged. A refused purchase never changes the balance.

**Additional test:** `wallet(0)` returns `0` when the balance is 0 (also asserted in the code above).

### Solution 24: Keep the Counters Apart

```js
const assert = require('node:assert/strict');

function makeCounterBox() {
  let count = 0;
  return () => {
    count = count + 1;
    return count;
  };
}

const first = makeCounterBox();
const second = makeCounterBox();
assert.equal(first(), 1);
assert.equal(first(), 2);
assert.equal(second(), 1); // the buggy version would give 3
assert.equal(first(), 3);
assert.equal(typeof sharedCount, 'undefined'); // the global box is gone
console.log('Solution 24: all tests passed');
```

**Approach:** In the buggy version the arrow looked up `sharedCount` and found the single global box, so every counter changed the same box. The fix gives each counter its own box by creating it **inside** the function that runs once per counter. The arrow's lookup now finds `count` in the factory's room before it ever reaches the global scope, and each factory call builds a separate room.

**Dry run:** buggy version against the fixed version.

| Step | Call | Buggy: shared box | Fixed: `first`'s `count` | Fixed: `second`'s `count` | Fixed result |
|---|---|---|---|---|---|
| 1 | build `first` and `second` | 0 | 0 | 0 | |
| 2 | `first()` | 1 | 1 | 0 | 1 |
| 3 | `first()` | 2 | 2 | 0 | 2 |
| 4 | `second()` | 3 | 2 | 1 | 1 |
| 5 | `first()` | 4 | 3 | 1 | 3 |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per counter: one remembered number.

**Edge cases:** Creating many counters never affects the others. Nothing outside can read `count`, and `typeof sharedCount` is `'undefined'` because the global is gone.

**Additional test:** `second()` returns `1`, where the buggy version returned `3` (also asserted in the code above).

### Solution 25: Fix the Accidental Shadow

```js
const assert = require('node:assert/strict');

function sumOfEvensUpTo(limit) {
  let total = 0;
  for (let n = 1; n <= limit; n = n + 1) {
    if (n % 2 === 0) {
      total = total + n;
    }
  }
  return total;
}

assert.equal(sumOfEvensUpTo(10), 30);
assert.equal(sumOfEvensUpTo(1), 0); // edge case: no even number at all
assert.equal(sumOfEvensUpTo(6), 12); // additional test
assert.equal(sumOfEvensUpTo(0), 0);
console.log('Solution 25: all tests passed');
```

**Approach:** The line `let total = 0;` inside the `if` created a second box called `total`, local to the block. `total = total + n;` then updated that new box, which was thrown away at the closing brace, while the function's own `total` stayed at 0. Removing the word `let` (indeed the whole line) makes the assignment find the **existing** box by looking outward, so the additions accumulate.

**Dry run:** `sumOfEvensUpTo(6)`, buggy against fixed.

| `n` | Even? | Buggy: block's inner `total` after the update | Buggy: function's `total` | Fixed: `total` |
|---|---|---|---|---|
| 1 | no | (none) | 0 | 0 |
| 2 | yes | 2, then thrown away | 0 | 2 |
| 3 | no | (none) | 0 | 2 |
| 4 | yes | 4, then thrown away | 0 | 6 |
| 5 | no | (none) | 0 | 6 |
| 6 | yes | 6, then thrown away | 0 | 12 |

**Time complexity:** O(n), where n is `limit`: the loop body runs n times.

**Space complexity:** O(1) auxiliary. One accumulator.

**Edge cases:** A limit below 2 has no even numbers and gives 0. This bug is dangerous because the broken version gives 0 even for inputs where the right answer is 0, so only a larger test exposes it.

**Additional test:** `sumOfEvensUpTo(6)` returns `12` (also asserted in the code above).

### Solution 26: Predict Three Nested Scopes

```js
const assert = require('node:assert/strict');

const base = 100;

function outerLayer() {
  const base = 10;

  function middleLayer() {
    const extra = base * 2;
    if (extra > 15) {
      const base = 1;
      return extra + base;
    }
    return extra;
  }

  return middleLayer() + base;
}

function puzzleResult() {
  return outerLayer() + base;
}

function predictPuzzleResult() {
  return 131;
}

assert.equal(predictPuzzleResult(), 131);
assert.equal(predictPuzzleResult(), puzzleResult()); // the prediction matches the real code
assert.equal(outerLayer(), 31); // additional test: the middle answer
assert.equal(base, 100); // the global box was never changed
console.log('Solution 26: all tests passed');
```

**Approach:** Take every use of `base` and search outward from the room where it is written. In `middleLayer`, the line `const extra = base * 2;` is outside the `if` block, so the block's `base` (1) does not exist there; the search passes through `middleLayer` and finds `outerLayer`'s `base` (10). So `extra` is 20. Inside the block, `extra + base` uses the block's own `base`: 21. Back in `outerLayer`, `middleLayer() + base` is 21 + 10 = 31. In `puzzleResult` there is no local `base`, so the global 100 is used: 131.

**Dry run:**

| Step | Expression | `base` found in | Its value | Result |
|---|---|---|---|---|
| 1 | `base * 2` in `middleLayer` (outside the block) | `outerLayer`'s room | 10 | `extra` = 20 |
| 2 | `extra > 15` | | | true, enter the block |
| 3 | `extra + base` inside the block | the block's own room | 1 | 21 |
| 4 | `middleLayer() + base` in `outerLayer` | `outerLayer`'s room | 10 | 21 + 10 = 31 |
| 5 | `outerLayer() + base` in `puzzleResult` | the global scope | 100 | 31 + 100 = 131 |

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. A few small boxes during one call.

**Edge cases:** The trap is letting the block's `base` (1) reach the `extra` line. Then `extra` would be 2, the `if` would not run, and the answer would come out as 112. A block's variable is invisible outside its braces, even for other lines of the same function.

**Additional test:** `outerLayer()` returns `31` (also asserted in the code above).

### Solution 27: Range Checker Factory

```js
const assert = require('node:assert/strict');

function makeRangeChecker(min, max) {
  return (value) => value >= min && value <= max;
}

const isTeenAge = makeRangeChecker(13, 19);
assert.equal(isTeenAge(15), true);
assert.equal(isTeenAge(13), true); // edge case: the lower bound is included
assert.equal(isTeenAge(19), true); // edge case: the upper bound is included
assert.equal(isTeenAge(12), false);
assert.equal(isTeenAge(20), false);
assert.equal(makeRangeChecker(0, 9)(10), false); // additional test: a different checker
assert.equal(makeRangeChecker(5, 5)(5), true);
console.log('Solution 27: all tests passed');
```

**Approach:** `min` and `max` are parameters of `makeRangeChecker`, so they are boxes in the room of each call. The returned arrow reads them through the scope chain. `value >= min && value <= max` asks two questions and answers `true` only when both are `true`. Because every call to the factory builds a new room, each checker remembers its own pair.

**Dry run:** `isTeenAge(20)` and `isTeenAge(13)` on `makeRangeChecker(13, 19)`.

| Step | Call | `value >= 13` | `value <= 19` | Both? | Returned |
|---|---|---|---|---|---|
| 1 | `isTeenAge(20)` | true | false | no | `false` |
| 2 | `isTeenAge(13)` | true | true | yes | `true` |
| 3 | `isTeenAge(12)` | false | (not needed) | no | `false` |

In step 3 the `&&` already knows the answer after the first question and does not ask the second.

**Time complexity:** O(1) per call. Two comparisons.

**Space complexity:** O(1) auxiliary per checker: two remembered numbers.

**Edge cases:** A range with `min === max` accepts exactly that number. Both bounds are included.

**Additional test:** `makeRangeChecker(0, 9)(10)` returns `false` (also asserted in the code above).

### Solution 28: Catch the Accidental Global

```js
const assert = require('node:assert/strict');

function averageOfTwoNumbers(first, second) {
  const sum = first + second;
  return sum / 2;
}

assert.equal(averageOfTwoNumbers(4, 6), 5);
assert.equal(averageOfTwoNumbers(3, 4), 3.5);
assert.equal(averageOfTwoNumbers(0, 0), 0); // edge case: all zeros
assert.equal(typeof sum, 'undefined'); // additional test: nothing leaked out of the function
console.log('Solution 28: all tests passed');
```

**Approach:** Assigning to a name that has not been declared makes ordinary Node code quietly create a global variable. Adding `const` declares `sum` in the function's room instead, where it belongs and where it vanishes when the function returns. The answer does not change, which is why this bug is easy to miss: the evidence is the leftover `sum` visible from outside. Starting a file with `'use strict';` turns the mistake into an immediate `ReferenceError: sum is not defined`.

**Dry run:** the call `averageOfTwoNumbers(4, 6)`, broken against fixed.

| Step | Version | Line | Where `sum` lives | `typeof sum` at the top level afterwards |
|---|---|---|---|---|
| 1 | broken | `sum = first + second;` | the global scope, created silently | `'number'` |
| 2 | fixed | `const sum = first + second;` | the function's room only | `'undefined'` |
| 3 | both | `return sum / 2;` (10 / 2) | | the answer is 5 either way |

**Time complexity:** O(1). One addition and one division.

**Space complexity:** O(1) auxiliary. One local box (in the broken version it is a global box that is never freed).

**Edge cases:** All zeros give 0. The leak is invisible in the answers, so the `typeof` check is what protects you.

**Additional test:** `typeof sum` at the top level is `'undefined'` (also asserted in the code above).

### Solution 29: Arrow With Early Returns

```js
const assert = require('node:assert/strict');

const shippingByWeight = (kilograms) => {
  if (kilograms > 20) {
    return 15;
  }
  if (kilograms > 5) {
    return 8;
  }
  return 3;
};

assert.equal(shippingByWeight(25), 15);
assert.equal(shippingByWeight(20), 8); // edge case: exactly 20 is not heavier than 20
assert.equal(shippingByWeight(6), 8);
assert.equal(shippingByWeight(5), 3); // edge case: exactly 5 is not heavier than 5
assert.equal(shippingByWeight(0), 3); // additional test: an empty parcel
console.log('Solution 29: all tests passed');
```

**Approach:** The body has several statements, so the arrow keeps its braces and uses `return` where it wants to stop. Each `return` ends the function immediately. Checking the heaviest case first means the second `if` only ever sees weights of at most 20, so it does not need to repeat that condition. The final `return 3;` handles everything that fell through.

**Dry run:** the calls `shippingByWeight(20)` and `shippingByWeight(3)`.

| Step | Call | `kilograms > 20` | `kilograms > 5` | Handed back |
|---|---|---|---|---|
| 1 | `shippingByWeight(20)` | `20 > 20` false | `20 > 5` true | 8 |
| 2 | `shippingByWeight(3)` | `3 > 20` false | `3 > 5` false | 3 (the final `return`) |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The boundaries 20 and 5 belong to the lower price because the tests use `>`. Zero is the cheapest case.

**Additional test:** `shippingByWeight(0)` returns `3` (also asserted in the code above).

#### Improved approach: an implicit return with conditional operators

```js
const assert = require('node:assert/strict');

const shippingByWeight = (kilograms) =>
  kilograms > 20 ? 15 : kilograms > 5 ? 8 : 3;

assert.equal(shippingByWeight(25), 15);
assert.equal(shippingByWeight(20), 8);
assert.equal(shippingByWeight(5), 3);
assert.equal(shippingByWeight(0), 3);
console.log('Solution 29 (conditional operators): all tests passed');
```

**Trade-offs:** The whole decision becomes one expression, so the arrow needs no braces and no `return`. Two chained conditional operators are still readable, but three or four are not. The block version with early returns is easier to extend and to step through; choose it when the cases grow.

### Solution 30: Make It Pure

```js
const assert = require('node:assert/strict');

let balance = 100; // an outer variable that the old version keeps changing

function buyOldWay(price) {
  if (price <= balance) {
    balance = balance - price;
  }
}

function nextBalance(currentBalance, price) {
  if (price <= currentBalance) {
    return currentBalance - price;
  }
  return currentBalance;
}

function balanceAfterThree(start, firstPrice, secondPrice, thirdPrice) {
  const afterFirst = nextBalance(start, firstPrice);
  const afterSecond = nextBalance(afterFirst, secondPrice);
  return nextBalance(afterSecond, thirdPrice);
}

assert.equal(nextBalance(100, 30), 70);
assert.equal(nextBalance(20, 30), 20); // edge case: too expensive, balance unchanged
assert.equal(balanceAfterThree(100, 30, 50, 40), 20);
assert.equal(balance, 100); // additional test: the new functions never touched the outer box
buyOldWay(30);
assert.equal(balance, 70); // the old design changed shared state behind our back
console.log('Solution 30: all tests passed');
```

**Approach:** The decision inside `nextBalance` is the same as in `buyOldWay`, but the inputs arrive as parameters and the answer leaves through `return`. Nothing outside is read or written, so the same inputs always give the same output, and a test needs no set-up or clean-up. `balanceAfterThree` threads the value through: each call's answer is stored in a `const` and handed to the next call.

**Dry run:** the call `balanceAfterThree(100, 30, 50, 40)`.

| Step | Line | `afterFirst` | `afterSecond` | Result |
|---|---|---|---|---|
| 1 | `nextBalance(100, 30)`: 30 <= 100, so 100 - 30 | 70 | (none) | |
| 2 | `nextBalance(70, 50)`: 50 <= 70, so 70 - 50 | 70 | 20 | |
| 3 | `nextBalance(20, 40)`: 40 <= 20 is false, balance unchanged | 70 | 20 | 20 |

**Time complexity:** O(1). Three calls, each with one comparison.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** A price equal to the balance is allowed and leaves 0. A refused purchase passes the same balance on.

**Additional test:** after the new functions run, the global `balance` is still `100` (also asserted in the code above).

### Solution 31: Fibonacci Stepper

```js
const assert = require('node:assert/strict');

function makeFibonacciStepper() {
  let previous = 0;
  let current = 1;
  return () => {
    const shown = current;
    const next = previous + current;
    previous = current;
    current = next;
    return shown;
  };
}

const stepper = makeFibonacciStepper();
assert.equal(stepper(), 1);
assert.equal(stepper(), 1);
assert.equal(stepper(), 2);
assert.equal(stepper(), 3);
assert.equal(stepper(), 5);
assert.equal(stepper(), 8);
const another = makeFibonacciStepper(); // additional test: an independent stepper
assert.equal(another(), 1);
let tenth = 0;
const tenthStepper = makeFibonacciStepper();
for (let call = 1; call <= 10; call = call + 1) {
  tenth = tenthStepper();
}
assert.equal(tenth, 55); // edge case: the tenth number
console.log('Solution 31: all tests passed');
```

**Approach:** The two boxes `previous` and `current` hold the last two numbers. A call saves `current` as the answer, works out the next number `previous + current` **before** any box is overwritten, and then slides forward: `previous` takes the old `current`, and `current` takes the sum. The order matters: if `previous = current` came first and `current = previous + current` second, the sum would use the wrong `previous`. The boxes live in the factory, so they survive between calls.

**Dry run:** the first five calls. Before the first call, `previous` is 0 and `current` is 1.

| Call | `shown` | `next` | `previous` after | `current` after | Returned |
|---|---|---|---|---|---|
| 1 | 1 | 0 + 1 = 1 | 1 | 1 | 1 |
| 2 | 1 | 1 + 1 = 2 | 1 | 2 | 1 |
| 3 | 2 | 1 + 2 = 3 | 2 | 3 | 2 |
| 4 | 3 | 2 + 3 = 5 | 3 | 5 | 3 |
| 5 | 5 | 3 + 5 = 8 | 5 | 8 | 5 |

**Time complexity:** O(1) per call. One addition and a few assignments.

**Space complexity:** O(1) auxiliary per stepper: two remembered numbers.

**Edge cases:** The first two calls both return 1. Results are exact for numbers up to about 78 calls; after that the numbers exceed what a JavaScript number can store exactly.

**Additional test:** a second stepper starts again at `1`, and the tenth call of a stepper returns `55` (both asserted in the code above).

### Solution 32: Running Maximum

```js
const assert = require('node:assert/strict');

function makeRunningMax() {
  let best = -Infinity;
  return (value) => {
    if (value > best) {
      best = value;
    }
    return best;
  };
}

const best = makeRunningMax();
assert.equal(best(3), 3);
assert.equal(best(1), 3);
assert.equal(best(7), 7);
assert.equal(best(5), 7);
const low = makeRunningMax();
assert.equal(low(-5), -5); // edge case: a negative first value
assert.equal(low(-9), -5);
assert.equal(best(7), 7); // additional test: an equal value changes nothing
console.log('Solution 32: all tests passed');
```

**Approach:** `best` is the remembered answer so far. `-Infinity` is smaller than every number, so the very first value always replaces it, even when that value is negative. Starting at `0` would be a bug: `low(-5)` would answer `0`, a value that was never given. After the first call each new value either beats the best (replace it) or does not (leave it).

**Dry run:** the calls on `makeRunningMax()`.

| Step | Call | `value > best`? | `best` afterwards | Returned |
|---|---|---|---|---|
| 1 | factory call | | `-Infinity` | an arrow |
| 2 | `best(3)` | 3 > -Infinity, yes | 3 | 3 |
| 3 | `best(1)` | 1 > 3, no | 3 | 3 |
| 4 | `best(7)` | 7 > 3, yes | 7 | 7 |
| 5 | `best(5)` | 5 > 7, no | 7 | 7 |

**Time complexity:** O(1) per call. One comparison.

**Space complexity:** O(1) auxiliary per tracker: one remembered number.

**Edge cases:** Negative values work because of the `-Infinity` start. An equal value is not greater, so nothing changes.

**Additional test:** `best(7)` after the maximum is already 7 returns `7` (also asserted in the code above).

### Solution 33: Running Average

```js
const assert = require('node:assert/strict');

function makeRunningAverage() {
  let total = 0;
  let count = 0;
  return (value) => {
    total = total + value;
    count = count + 1;
    return total / count;
  };
}

const average = makeRunningAverage();
assert.equal(average(4), 4);
assert.equal(average(6), 5);
assert.equal(average(8), 6);
assert.equal(average(2), 5);
assert.equal(makeRunningAverage()(10), 10); // edge case: a single reading is its own average
assert.equal(makeRunningAverage()(-3), -3); // additional test: a negative reading
console.log('Solution 33: all tests passed');
```

**Approach:** An average of everything needs the sum and the count of everything, so those two numbers are the closure's memory. Each call updates both and then divides. Remembering only the previous average would not be enough, because the next average depends on how many readings it was built from. The count is at least 1 whenever the division runs, so there is no division by zero.

**Dry run:** the four calls.

| Step | Call | `total` after | `count` after | `total / count` | Returned |
|---|---|---|---|---|---|
| 1 | `average(4)` | 4 | 1 | 4 / 1 | 4 |
| 2 | `average(6)` | 10 | 2 | 10 / 2 | 5 |
| 3 | `average(8)` | 18 | 3 | 18 / 3 | 6 |
| 4 | `average(2)` | 20 | 4 | 20 / 4 | 5 |

**Time complexity:** O(1) per call. Two additions and one division, no matter how many readings came before.

**Space complexity:** O(1) auxiliary per tracker: two remembered numbers, however many readings arrive.

**Edge cases:** A single reading is its own average. Negative readings work. Averages that are not exact in binary (such as a third) would show tiny rounding differences, so the tests use exact cases.

**Additional test:** `makeRunningAverage()(-3)` returns `-3` (also asserted in the code above).

### Solution 34: Fix the Self-Reference

```js
const assert = require('node:assert/strict');

const total = 100;

function totalAfterBonus(bonus) {
  if (bonus > 0) {
    const boostedTotal = total + bonus;
    return boostedTotal;
  }
  return total;
}

assert.equal(totalAfterBonus(50), 150);
assert.equal(totalAfterBonus(0), 100); // edge case: no bonus
assert.equal(totalAfterBonus(-5), 100); // negative bonuses are ignored
assert.equal(totalAfterBonus(1), 101); // additional test
assert.equal(total, 100); // the global box is untouched
console.log('Solution 34: all tests passed');
```

**Approach:** In the broken line `const total = total + bonus;`, the name `total` is declared in the block, so the block reserves it from its very first line. The right side is worked out **before** the new box is filled, and when it looks up `total` it finds the locked inner box, hence "Cannot access 'total' before initialization". The global `total` is never reached, because the nearest box with that label wins even when it is locked. Giving the new value a different name removes the shadow, so the right side finds the global.

**Dry run:** the call `totalAfterBonus(50)`, broken against fixed.

| Step | Version | Line | Which `total` is found | Result |
|---|---|---|---|---|
| 1 | broken | enter the block: the block's own `total` is reserved and locked | | |
| 2 | broken | `total + bonus` looks up `total` | the block's locked `total` | `ReferenceError` |
| 3 | fixed | `const boostedTotal = total + bonus;` looks up `total` | the global `total` (100) | 150 |
| 4 | fixed | `return boostedTotal;` | | 150 |

**Time complexity:** O(1). One comparison and one addition.

**Space complexity:** O(1) auxiliary. One extra box inside the block.

**Edge cases:** A bonus of 0 or less skips the block, so the broken version only failed for positive bonuses, which is how this bug hides in code that is rarely tested with them.

**Additional test:** `totalAfterBonus(1)` returns `101` (also asserted in the code above).

### Solution 35: Sentence Builder

```js
const assert = require('node:assert/strict');

function makeSentenceBuilder(separator) {
  let text = '';
  return (word) => {
    if (text === '') {
      text = word;
    } else {
      text = text + separator + word;
    }
    return text;
  };
}

const sentence = makeSentenceBuilder(' ');
assert.equal(sentence('Hello'), 'Hello');
assert.equal(sentence('big'), 'Hello big');
assert.equal(sentence('world'), 'Hello big world');
const dash = makeSentenceBuilder('-');
assert.equal(dash('a'), 'a'); // edge case: the first word has no separator
assert.equal(dash('b'), 'a-b'); // additional test: a different separator
assert.equal(makeSentenceBuilder('')('x'), 'x');
console.log('Solution 35: all tests passed');
```

**Approach:** The closure remembers the unchanging `separator` (a parameter) and the changing `text` (a `let` box). The very first word must not get a separator in front of it. Because words are never empty, `text === ''` reliably means "nothing added yet". Every other call joins the separator and the new word onto the end, and returns the whole text.

**Dry run:** the three calls on `makeSentenceBuilder(' ')`.

| Step | Call | `text === ''`? | `text` afterwards | Returned |
|---|---|---|---|---|
| 1 | `makeSentenceBuilder(' ')` | | `''` | an arrow |
| 2 | `sentence('Hello')` | yes | `'Hello'` | `'Hello'` |
| 3 | `sentence('big')` | no | `'Hello big'` | `'Hello big'` |
| 4 | `sentence('world')` | no | `'Hello big world'` | `'Hello big world'` |

**Time complexity:** O(n) per call, where n is the number of characters in the text built so far, because joining strings copies characters (real engines may optimise this).

**Space complexity:** O(n) for the remembered text, where n is its length. That is total space; the auxiliary space of one call is O(1) extra beyond the new string.

**Edge cases:** An empty separator simply glues words together. A builder never shares text with another builder.

**Additional test:** the builder made with `'-'` returns `'a-b'` after `'a'` and `'b'` (also asserted in the code above).

### Solution 36: Arrow Returns an Arrow

```js
const assert = require('node:assert/strict');

const addCurried = (first) => (second) => first + second;

assert.equal(addCurried(2)(3), 5);
const addTen = addCurried(10);
assert.equal(addTen(5), 15);
assert.equal(addTen(-10), 0); // edge case: the result is zero
assert.equal(addCurried(0)(0), 0);
assert.equal(addCurried(1)(1), 2); // additional test: a different adder
assert.equal(addTen(1), 11); // the first adder is unaffected
assert.equal(typeof addCurried(2), 'function'); // the first call gives a function, not a number
console.log('Solution 36: all tests passed');
```

**Approach:** Read `(first) => (second) => first + second` left to right: an arrow that takes `first` and returns another arrow, which takes `second` and returns the sum. The inner arrow is created inside the room where `first` lives, so it remembers `first` (a closure). `addCurried(10)` runs only the outer arrow and gives back the inner one; the second pair of parentheses runs the inner one. Taking arguments one at a time lets you build specialised helpers such as `addTen`.

**Dry run:** the call `addCurried(10)(5)`, in two steps.

| Step | What runs | `first` | `second` | Value |
|---|---|---|---|---|
| 1 | `addCurried(10)`: the outer arrow builds its room | 10 | (none) | the inner arrow |
| 2 | `(5)` is applied to that inner arrow | 10 (remembered) | 5 | |
| 3 | `first + second` is worked out | 10 | 5 | 15 |

**Time complexity:** O(1) per call. One addition.

**Space complexity:** O(1) auxiliary per adder: one remembered number.

**Edge cases:** Negative and zero numbers work. `addCurried(2)` alone is a function, not a number, which the last assertion checks.

**Additional test:** `addCurried(1)(1)` returns `2` (also asserted in the code above).

### Solution 37: Modernize the Old Code

```js
const assert = require('node:assert/strict');

var oldFinalPrice = function (price, coupon) {
  var discounted = price - coupon;
  if (discounted < 0) {
    discounted = 0;
  }
  return discounted;
};

const newFinalPrice = (price, coupon) => {
  const discounted = price - coupon;
  if (discounted < 0) {
    return 0;
  }
  return discounted;
};

assert.equal(newFinalPrice(50, 8), 42);
assert.equal(newFinalPrice(5, 10), 0); // edge case: the coupon is bigger than the price
assert.equal(newFinalPrice(10, 10), 0);
assert.equal(newFinalPrice(0, 0), 0);
assert.equal(newFinalPrice(7.5, 0.5), 7); // additional test: decimals
assert.equal(newFinalPrice(50, 8), oldFinalPrice(50, 8)); // the new version matches the old one
assert.equal(newFinalPrice(5, 10), oldFinalPrice(5, 10));
assert.equal(newFinalPrice(0, 3), oldFinalPrice(0, 3));
console.log('Solution 37: all tests passed');
```

**Approach:** Go variable by variable and ask whether it is ever reassigned. In the old code `discounted` is reassigned to 0 when negative, so a direct translation would use `let`. A nicer rewrite returns 0 early, so `discounted` is set once and can be a `const`: that tells the reader it never changes. The function expression becomes an arrow with a block body (there are two statements' worth of logic, so braces stay). Behaviour is identical for every input.

**Dry run:** the call with `price` 5 and `coupon` 10, in both versions.

| Step | Version | Line | `discounted` | Handed back |
|---|---|---|---|---|
| 1 | old | `var discounted = price - coupon;` | -5 | |
| 2 | old | `if (discounted < 0) { discounted = 0; }` the box is reassigned | 0 | |
| 3 | old | `return discounted;` | 0 | 0 |
| 4 | new | `const discounted = price - coupon;` | -5 | |
| 5 | new | `if (discounted < 0) { return 0; }` returns at once | -5 | 0 |

**Time complexity:** O(1). One subtraction and one comparison.

**Space complexity:** O(1) auxiliary. One box.

**Edge cases:** A coupon equal to the price gives 0 in both versions. A coupon of 0 returns the price. The last three assertions compare the new function with the old one directly, which is the safest way to check a rewrite.

**Additional test:** `newFinalPrice(7.5, 0.5)` returns `7` (also asserted in the code above).

### Solution 38: Predict var Versus let in a Loop

```js
const assert = require('node:assert/strict');

function captureFirstWithVar() {
  let firstShow;
  for (var i = 0; i < 3; i = i + 1) {
    if (i === 0) {
      firstShow = () => i;
    }
  }
  return firstShow();
}

function captureFirstWithLet() {
  let firstShow;
  for (let i = 0; i < 3; i = i + 1) {
    if (i === 0) {
      firstShow = () => i;
    }
  }
  return firstShow();
}

function describeCaptures() {
  return captureFirstWithVar() + ' and ' + captureFirstWithLet();
}

function predictCaptures() {
  return '3 and 0';
}

assert.equal(predictCaptures(), '3 and 0');
assert.equal(predictCaptures(), describeCaptures()); // the prediction matches the real code
assert.equal(captureFirstWithVar(), 3); // additional test: the shared box ended at 3
assert.equal(captureFirstWithLet(), 0); // the pass-0 box stayed at 0
console.log('Solution 38: all tests passed');
```

**Approach:** The arrow `() => i` does not copy `i`; it remembers the **box**. With `var i` there is exactly one box for the whole function. The arrow is made on pass 0, but the loop keeps going until the test `i < 3` fails with `i` equal to 3, and that final value sits in the box when the arrow is finally called, so it reports 3. With `let i`, each pass gets its own box. The arrow made on pass 0 remembers pass 0's box, which still holds 0 when the loop ends and which nothing else changes. The answer is `'3 and 0'`.

**Dry run:**

| Pass | `var` version: the one box `i` | `let` version: this pass's own `i` | What the pass-0 arrow remembers |
|---|---|---|---|
| 0 | 0, the arrow is created | box A holds 0, the arrow is created | `var`: the one box. `let`: box A |
| 1 | 1 | box B holds 1 | unchanged |
| 2 | 2 | box C holds 2 | unchanged |
| end | the update makes it 3, the test `3 < 3` fails | the loop ends, A is still 0 | `var`: 3. `let`: 0 |

**Time complexity:** O(1). A loop of 3 passes.

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** If the loop never ran, `firstShow` would still be `undefined` and calling it would stop the program. The loop always runs here.

**Additional test:** `captureFirstWithVar()` returns `3` and `captureFirstWithLet()` returns `0` (both asserted in the code above).

### Solution 39: Fix the Shared Loop Box

```js
const assert = require('node:assert/strict');

function firstMultipleReporter(limit, divisor) {
  let report;
  for (let number = 1; number <= limit; number = number + 1) {
    if (number % divisor === 0 && report === undefined) {
      report = () => number;
    }
  }
  return report;
}

assert.equal(firstMultipleReporter(20, 7)(), 7);
assert.equal(firstMultipleReporter(10, 3)(), 3);
assert.equal(firstMultipleReporter(10, 10)(), 10); // edge case: the only multiple is the limit
assert.equal(firstMultipleReporter(12, 5)(), 5); // additional test
assert.equal(firstMultipleReporter(1, 1)(), 1);
console.log('Solution 39: all tests passed');
```

**Approach:** The arrow `() => number` remembers a box, not a value. With `var number` there was one box for the whole function, and when the loop finally stopped it held `limit + 1`, so every reporter said 21 instead of 7. With `let number`, each pass of the loop gets a fresh box, and the arrow made on the pass that found the multiple remembers that pass's box, which is never changed again. The one-word change moves the counter from "shared by everyone" to "owned by its pass". The condition `report === undefined` stores only the first reporter.

**Dry run:** `firstMultipleReporter(10, 3)`, broken against fixed.

| Pass | `number` | `number % 3 === 0`? | Action |
|---|---|---|---|
| 1 | 1 | no | nothing |
| 2 | 2 | no | nothing |
| 3 | 3 | yes, and `report` is `undefined` | the arrow is stored; it remembers the box of this pass |
| 4 to 10 | 4 ... 10 | (the arrow is already stored) | nothing is stored again |
| end | `var`: the shared box becomes 11. `let`: pass 3's own box still holds 3 | | `var`: reports 11. `let`: reports 3 |

**Time complexity:** O(limit) for building the reporter, since the loop runs through the whole range; O(1) to call the reporter.

**Space complexity:** O(1) auxiliary. One stored arrow and one remembered box.

**Edge cases:** When the divisor equals the limit, the only multiple is found on the last pass. A divisor of 1 reports 1.

**Additional test:** `firstMultipleReporter(12, 5)()` returns `5` (also asserted in the code above).

### Solution 40: Cache the Last Square

```js
const assert = require('node:assert/strict');

let squareWorkCount = 0; // how many times a square was really calculated

function makeCachedSquare() {
  let lastInput;
  let lastAnswer;
  return (number) => {
    if (number === lastInput) {
      return lastAnswer;
    }
    squareWorkCount = squareWorkCount + 1;
    lastInput = number;
    lastAnswer = number * number;
    return lastAnswer;
  };
}

const cachedSquare = makeCachedSquare();
assert.equal(cachedSquare(4), 16);
assert.equal(squareWorkCount, 1);
assert.equal(cachedSquare(4), 16); // a cache hit: no new work
assert.equal(squareWorkCount, 1);
assert.equal(cachedSquare(5), 25);
assert.equal(squareWorkCount, 2);
assert.equal(cachedSquare(4), 16); // edge case: only the LAST input is remembered
assert.equal(squareWorkCount, 3);
assert.equal(cachedSquare(0), 0); // additional test: zero is a valid input
assert.equal(squareWorkCount, 4);
console.log('Solution 40: all tests passed');
```

**Approach:** Two closure boxes, `lastInput` and `lastAnswer`, start as `undefined`, and no real number equals `undefined`, so the first call is always a miss. On a hit the function returns the stored answer at once, before the counted work. On a miss it adds 1 to the outer counter `squareWorkCount`, stores the new input and answer, and returns the answer. The outer counter is a global the closure reaches through the scope chain, which is deliberate here so that tests can observe how much real work happened.

**Dry run:** the calls 4, 4, 5, 4.

| Step | Call | `number === lastInput`? | `lastInput` after | `lastAnswer` after | `squareWorkCount` after | Returned |
|---|---|---|---|---|---|---|
| 1 | `cachedSquare(4)` | `4 === undefined`, no | 4 | 16 | 1 | 16 |
| 2 | `cachedSquare(4)` | `4 === 4`, yes | 4 | 16 | 1 | 16 |
| 3 | `cachedSquare(5)` | `5 === 4`, no | 5 | 25 | 2 | 25 |
| 4 | `cachedSquare(4)` | `4 === 5`, no | 4 | 16 | 3 | 16 |

**Time complexity:** O(1) per call, with the repeated multiplication skipped on a hit. For a squaring this saving is tiny; for an expensive calculation the same pattern saves real time (this is called **memoization** with a cache of size one).

**Space complexity:** O(1) auxiliary per cache: two remembered numbers.

**Edge cases:** Zero is a valid input and a valid answer; the test `number === lastInput` does not confuse 0 with "nothing stored". A cache of one entry gives no benefit when inputs alternate.

**Additional test:** `cachedSquare(0)` returns `0` and bumps the work count to 4 (also asserted in the code above).

### Solution 41: Prime Generator

```js
const assert = require('node:assert/strict');

function isPrimeNumber(n) {
  if (n < 2) {
    return false;
  }
  for (let divisor = 2; divisor * divisor <= n; divisor = divisor + 1) {
    if (n % divisor === 0) {
      return false;
    }
  }
  return true;
}

function makePrimeGenerator() {
  let lastPrime = 1;
  return () => {
    let candidate = lastPrime + 1;
    while (!isPrimeNumber(candidate)) {
      candidate = candidate + 1;
    }
    lastPrime = candidate;
    return candidate;
  };
}

const nextPrime = makePrimeGenerator();
assert.equal(nextPrime(), 2);
assert.equal(nextPrime(), 3);
assert.equal(nextPrime(), 5);
assert.equal(nextPrime(), 7);
assert.equal(nextPrime(), 11);
const other = makePrimeGenerator();
assert.equal(other(), 2); // edge case: a new generator starts again at 2
let tenth = 0;
const tenthGenerator = makePrimeGenerator();
for (let call = 1; call <= 10; call = call + 1) {
  tenth = tenthGenerator();
}
assert.equal(tenth, 29); // additional test: the tenth prime
console.log('Solution 41: all tests passed');
```

**Approach:** The only memory needed is `lastPrime`. Each call searches upward from `lastPrime + 1` and stops at the first number that the helper accepts. The `candidate` box is a fresh local of each call, because it only matters during that search, while `lastPrime` lives in the factory so that the next call continues from there. `isPrimeNumber` is found by the scope chain: it is not in the arrow or the factory, but it is in the global scope.

**Dry run:** the first four calls.

| Call | `lastPrime` before | Candidates tried (prime?) | Returned | `lastPrime` after |
|---|---|---|---|---|
| 1 | 1 | 2 (yes) | 2 | 2 |
| 2 | 2 | 3 (yes) | 3 | 3 |
| 3 | 3 | 4 (no), 5 (yes) | 5 | 5 |
| 4 | 5 | 6 (no), 7 (yes) | 7 | 7 |

**Time complexity:** each call tries `g` candidates, where `g` is the gap from the last prime to the next one, and each test takes up to about the square root of the candidate in divisions. So a call costs O(g * sqrt(p)), where p is the prime found. Gaps between primes stay small for the sizes used here.

**Space complexity:** O(1) auxiliary per generator: `lastPrime`, plus `candidate` during a call.

**Edge cases:** The first call returns 2, the only even prime. Two generators never affect each other.

**Additional test:** the tenth call of a generator returns `29` (also asserted in the code above).

### Solution 42: Sum of the Last Three

```js
const assert = require('node:assert/strict');

function makeLastThreeSummer() {
  let oldest = 0;
  let middle = 0;
  let newest = 0;
  return (value) => {
    oldest = middle;
    middle = newest;
    newest = value;
    return oldest + middle + newest;
  };
}

const lastThree = makeLastThreeSummer();
assert.equal(lastThree(5), 5); // edge case: fewer than three readings so far
assert.equal(lastThree(3), 8);
assert.equal(lastThree(1), 9);
assert.equal(lastThree(10), 14);
assert.equal(lastThree(0), 11);
assert.equal(lastThree(0), 10);
assert.equal(lastThree(0), 0); // additional test: the large values have slid out
assert.equal(makeLastThreeSummer()(7), 7);
console.log('Solution 42: all tests passed');
```

**Approach:** Three boxes in a row hold the window. A new value shifts everything one place **from the old end first**: `oldest` takes `middle`'s value (the old oldest is dropped), `middle` takes `newest`'s value, and only then is `newest` overwritten. Doing it from the other end would overwrite a box before its value had been copied. The boxes start at 0, so the first calls simply sum the readings that exist.

**Dry run:** the readings 5, 3, 1, 10, 0.

| Call | `value` | `oldest` | `middle` | `newest` | Returned sum |
|---|---|---|---|---|---|
| start | | 0 | 0 | 0 | |
| 1 | 5 | 0 | 0 | 5 | 5 |
| 2 | 3 | 0 | 5 | 3 | 8 |
| 3 | 1 | 5 | 3 | 1 | 9 |
| 4 | 10 | 3 | 1 | 10 | 14 |
| 5 | 0 | 1 | 10 | 0 | 11 |

**Time complexity:** O(1) per call. Three assignments and two additions.

**Space complexity:** O(1) auxiliary per summer: three remembered numbers.

**Edge cases:** Early calls behave as if the missing readings were 0. After three zeros in a row the sum is 0.

**Additional test:** after `0, 0, 0` the window holds only zeros and `lastThree(0)` returns `0` (also asserted in the code above).

### Solution 43: Bracket Depth Tracker

```js
const assert = require('node:assert/strict');

function makeDepthTracker() {
  let depth = 0;
  let isBroken = false;
  return (symbol) => {
    if (isBroken) {
      return -1;
    }
    if (symbol === '(') {
      depth = depth + 1;
    } else if (depth === 0) {
      isBroken = true;
      return -1;
    } else {
      depth = depth - 1;
    }
    return depth;
  };
}

function isBalancedText(text) {
  const track = makeDepthTracker();
  let lastDepth = 0;
  for (let index = 0; index < text.length; index = index + 1) {
    lastDepth = track(text[index]);
  }
  return lastDepth === 0;
}

const track = makeDepthTracker();
assert.equal(track('('), 1);
assert.equal(track('('), 2);
assert.equal(track(')'), 1);
assert.equal(track(')'), 0);
assert.equal(track(')'), -1); // too many closers: broken
assert.equal(track('('), -1); // edge case: it stays broken
assert.equal(makeDepthTracker()(')'), -1); // additional test: a closer first
assert.equal(isBalancedText('(())'), true);
assert.equal(isBalancedText('(()'), false);
assert.equal(isBalancedText(')('), false);
assert.equal(isBalancedText(''), true);
console.log('Solution 43: all tests passed');
```

**Approach:** The tracker is a tiny state machine with two memories: `depth` (how many levels are open) and `isBroken` (a failure that never clears). A `(` adds a level. A `)` removes one, unless the depth is already 0, where there is nothing to close: that sets the flag and answers -1. The flag is checked first on every call, so once broken the answers stay -1. The helper `isBalancedText` shows the use: feed a text through a tracker and see whether the last answer is 0.

**Dry run:** the symbols `(`, `(`, `)`, `)`, `)`, `(`.

| Step | `symbol` | `isBroken` before | Action | `depth` after | `isBroken` after | Returned |
|---|---|---|---|---|---|---|
| 1 | `(` | false | open a level | 1 | false | 1 |
| 2 | `(` | false | open a level | 2 | false | 2 |
| 3 | `)` | false | close a level | 1 | false | 1 |
| 4 | `)` | false | close a level | 0 | false | 0 |
| 5 | `)` | false | nothing to close: break | 0 | true | -1 |
| 6 | `(` | true | already broken | 0 | true | -1 |

**Time complexity:** O(1) per symbol. For a whole text of n symbols, O(n).

**Space complexity:** O(1) auxiliary per tracker: a number and a boolean, however long the text is. This is the same idea as a stack that only counts.

**Edge cases:** The empty text is balanced (depth 0). `)(` is not balanced: it breaks on the first symbol, even though the counts match.

**Additional test:** `makeDepthTracker()(')')` returns `-1` (also asserted in the code above).

### Solution 44: Shared Cash Drawer

```js
const assert = require('node:assert/strict');

function drawerAfterShift(startingCash, firstSale, secondSale, refund) {
  let cash = startingCash;

  const addSale = (amount) => {
    cash = cash + amount;
  };

  const giveRefund = (amount) => {
    if (amount <= cash) {
      cash = cash - amount;
    }
  };

  addSale(firstSale);
  addSale(secondSale);
  giveRefund(refund);
  return cash;
}

assert.equal(drawerAfterShift(100, 20, 30, 10), 140);
assert.equal(drawerAfterShift(10, 5, 5, 50), 20); // the refund is refused
assert.equal(drawerAfterShift(0, 0, 0, 0), 0);
assert.equal(drawerAfterShift(0, 10, 0, 10), 0); // edge case: refunding exactly the cash on hand
assert.equal(typeof cash, 'undefined'); // additional test: the drawer's box is private
console.log('Solution 44: all tests passed');
```

**Approach:** `cash` belongs to the room of `drawerAfterShift`. Both arrows are written inside that room, so both reach the **same** box through the scope chain; whichever one runs, they update one shared amount. They return nothing: their job is the change they make. The refund guard (`amount <= cash`) keeps the box from going negative. The final line reads the box after all three operations.

**Dry run:** the call `drawerAfterShift(10, 5, 5, 50)`.

| Step | Line | Test | `cash` afterwards |
|---|---|---|---|
| 1 | `let cash = startingCash;` | | 10 |
| 2 | `addSale(5)` | | 15 |
| 3 | `addSale(5)` | | 20 |
| 4 | `giveRefund(50)` | `50 <= 20` is false, so nothing happens | 20 |
| 5 | `return cash;` | | 20 |

**Time complexity:** O(1). Three small operations.

**Space complexity:** O(1) auxiliary. One box and two small functions.

**Edge cases:** A refund exactly equal to the cash on hand is allowed. A refund of 0 changes nothing.

**Additional test:** `drawerAfterShift(0, 10, 0, 10)` returns `0` (also asserted in the code above).

### Solution 45: Predict the Hoisting Puzzle

```js
const assert = require('node:assert/strict');

const color = 'blue';

function hoistingPuzzle() {
  const ready = announce();
  const before = typeof color;
  var color = 'red';
  return ready + ' ' + before + ' ' + color;

  function announce() {
    return 'ready';
  }
}

function predictHoistingPuzzle() {
  return 'ready undefined red';
}

assert.equal(predictHoistingPuzzle(), 'ready undefined red');
assert.equal(predictHoistingPuzzle(), hoistingPuzzle()); // the prediction matches the real code
assert.equal(color, 'blue'); // additional test: the global is untouched
assert.equal(hoistingPuzzle(), hoistingPuzzle()); // nothing is left over between calls
console.log('Solution 45: all tests passed');
```

**Approach:** Before any line of `hoistingPuzzle` runs, its room registers three kinds of names. `announce` is a function declaration, so it is fully ready: the early call works and gives `'ready'`. `color` is a `var`, registered with the value `undefined`; that local `color` **shadows the global one from the very start of the room**, so `typeof color` on the second line sees the local `undefined` and reports `'undefined'` (it never reaches the global `'blue'`). After `var color = 'red';` runs, the local box holds `'red'`. The result is `'ready undefined red'`. The global `'blue'` is never used.

**Dry run:**

| Step | Line | Name looked up | Found in | Value |
|---|---|---|---|---|
| 0 | the room is set up | `announce` (ready), `color` (`var`, `undefined`), `ready` and `before` (locked) | | |
| 1 | `const ready = announce();` | `announce` | the function's own room | `'ready'` |
| 2 | `const before = typeof color;` | `color` | the function's own room (hoisted `var`) | `typeof undefined` is `'undefined'` |
| 3 | `var color = 'red';` | `color` | the function's own room | now `'red'` |
| 4 | `return ready + ' ' + before + ' ' + color;` | all three | the function's own room | `'ready undefined red'` |

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. A few small boxes.

**Edge cases:** The common wrong answer is `'ready string red'`, from assuming the global is visible until the `var` line. Hoisting reserves the name for the whole room, which is why modern code declares with `const` and `let` at the top of their scope.

**Additional test:** the global `color` is still `'blue'` after the calls (also asserted in the code above).

### Solution 46: Collatz Stepper

```js
const assert = require('node:assert/strict');

function makeCollatzStepper(start) {
  let current = start;
  return () => {
    const shown = current;
    if (current !== 1) {
      if (current % 2 === 0) {
        current = current / 2;
      } else {
        current = 3 * current + 1;
      }
    }
    return shown;
  };
}

const steps = makeCollatzStepper(6);
assert.equal(steps(), 6);
assert.equal(steps(), 3);
assert.equal(steps(), 10);
assert.equal(steps(), 5);
assert.equal(steps(), 16);
assert.equal(steps(), 8);
assert.equal(makeCollatzStepper(1)(), 1); // edge case: already at 1
const fromFive = makeCollatzStepper(5);
for (let call = 1; call <= 6; call = call + 1) {
  fromFive();
}
assert.equal(fromFive(), 1); // additional test: the 7th term is 1, and so is every one after it
assert.equal(fromFive(), 1);
console.log('Solution 46: all tests passed');
```

**Approach:** The closure remembers the **current** term. Each call saves it as `shown` (the value to hand back), then moves the stored term forward by the rule: halve when even, triple and add 1 when odd. At 1 the rule is skipped, so the sequence stays at 1 instead of cycling 1, 4, 2, 1. Saving `shown` first is what lets the very first call return `start` itself.

**Dry run:** the stepper made with `start` = 5.

| Call | `shown` | Rule applied to `current` | `current` after | Returned |
|---|---|---|---|---|
| 1 | 5 | odd: 3 * 5 + 1 | 16 | 5 |
| 2 | 16 | even: 16 / 2 | 8 | 16 |
| 3 | 8 | even: 8 / 2 | 4 | 8 |
| 4 | 4 | even: 4 / 2 | 2 | 4 |
| 5 | 2 | even: 2 / 2 | 1 | 2 |
| 6 | 1 | none: `current` is 1 | 1 | 1 |
| 7 | 1 | none | 1 | 1 |

**Time complexity:** O(1) per call. One comparison and one arithmetic step.

**Space complexity:** O(1) auxiliary per stepper: one remembered number.

**Edge cases:** A start of 1 is returned once and then stays 1. Terms can climb high before falling (starting at 27 reaches 9232), but they stay well inside what a JavaScript number stores exactly.

**Additional test:** the stepper from 5 returns `1` for its seventh call and every call after that (also asserted in the code above).

### Solution 47: Score Keeper With a Winner

```js
const assert = require('node:assert/strict');

function makeScoreKeeper(target) {
  let total = 0;
  return (points) => {
    if (total < target) {
      total = total + points;
    }
    return total >= target ? 'Winner!' : 'Playing: ' + total;
  };
}

const keeper = makeScoreKeeper(10);
assert.equal(keeper(4), 'Playing: 4');
assert.equal(keeper(3), 'Playing: 7');
assert.equal(keeper(5), 'Winner!');
assert.equal(keeper(100), 'Winner!'); // later points are ignored
assert.equal(makeScoreKeeper(5)(5), 'Winner!'); // edge case: exactly reaching the target wins
assert.equal(makeScoreKeeper(3)(0), 'Playing: 0'); // additional test: scoring zero
console.log('Solution 47: all tests passed');
```

**Approach:** One box is enough, because the total itself tells whether the game is over: it is over when `total >= target`. Points are added only while `total < target`, so after the win the box never changes again and every later call reports `'Winner!'`. The conditional operator `condition ? a : b` picks the text to return. No second "has won" flag is needed, which means fewer things that could disagree with each other.

**Dry run:** the calls on `makeScoreKeeper(10)`.

| Step | Call | `total < 10` before? | `total` after | `total >= 10`? | Returned |
|---|---|---|---|---|---|
| 1 | `keeper(4)` | yes | 4 | no | `'Playing: 4'` |
| 2 | `keeper(3)` | yes | 7 | no | `'Playing: 7'` |
| 3 | `keeper(5)` | yes | 12 | yes | `'Winner!'` |
| 4 | `keeper(100)` | no (12 is not below 10) | 12 | yes | `'Winner!'` |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary per keeper: one remembered number.

**Edge cases:** Reaching the target exactly wins. A total can finish above the target (12 here), because the last points are added in full. Zero points never change the state.

**Additional test:** `makeScoreKeeper(3)(0)` returns `'Playing: 0'` (also asserted in the code above).

### Solution 48: Three Levels Deep

```js
const assert = require('node:assert/strict');

const makeLine = (slope) => (intercept) => (x) => slope * x + intercept;

assert.equal(makeLine(2)(3)(10), 23);
const doubleLine = makeLine(2);
assert.equal(doubleLine(1)(4), 9);
assert.equal(doubleLine(0)(4), 8);
assert.equal(makeLine(-1)(5)(5), 0); // edge case: a falling line crosses zero
assert.equal(makeLine(0)(9)(100), 9); // additional test: a flat line ignores x
const lineFromOrigin = makeLine(1)(0);
assert.equal(lineFromOrigin(7), 7);
console.log('Solution 48: all tests passed');
```

**Approach:** Read the definition as three functions, each created inside the one before. The outer arrow has `slope`. Its body is an arrow that has `intercept` and can see `slope` one room out. Its body is the innermost arrow, which has `x` and can see `intercept` one room out and `slope` two rooms out. When the innermost arrow finally runs, the scope chain supplies all three numbers. Stopping after one or two calls gives half-built functions such as `doubleLine`, each remembering what it has been given.

**Dry run:** the call `makeLine(2)(3)(10)`, one pair of parentheses at a time.

| Step | What runs | `slope` | `intercept` | `x` | Result |
|---|---|---|---|---|---|
| 1 | `makeLine(2)` | 2 | (none) | (none) | an arrow waiting for `intercept` |
| 2 | `(3)` is applied to that arrow | 2 | 3 | (none) | an arrow waiting for `x` |
| 3 | `(10)` is applied to that arrow | 2 (two rooms out) | 3 (one room out) | 10 | `2 * 10 + 3` is 23 |

**Time complexity:** O(1) per call. One multiplication and one addition at the end.

**Space complexity:** O(1) auxiliary per half-built function: one or two remembered numbers.

**Edge cases:** A slope of 0 gives a flat line whose height is the intercept. A half-built function can be reused any number of times.

**Additional test:** `makeLine(0)(9)(100)` returns `9` (also asserted in the code above).

### Solution 49: Streak Tracker

```js
const assert = require('node:assert/strict');

function makeStreakTracker() {
  let previous;
  let streak = 0;
  return (value) => {
    if (value === previous) {
      streak = streak + 1;
    } else {
      streak = 1;
      previous = value;
    }
    return streak;
  };
}

const streak = makeStreakTracker();
assert.equal(streak(5), 1); // edge case: the first value is a streak of 1
assert.equal(streak(5), 2);
assert.equal(streak(5), 3);
assert.equal(streak(7), 1);
assert.equal(streak(5), 1);
assert.equal(streak(5), 2);
const letters = makeStreakTracker();
assert.equal(letters('a'), 1); // additional test: strings work too
assert.equal(letters('a'), 2);
assert.equal(letters('b'), 1);
assert.equal(makeStreakTracker()(0), 1);
console.log('Solution 49: all tests passed');
```

**Approach:** Two boxes live in the factory: `previous`, the last value seen, and `streak`, the length of the current run. A new value equal to `previous` extends the run. Anything else restarts it at 1 and becomes the new `previous`. Before the first call `previous` holds `undefined`, and no real value is `undefined`, so the first value always starts a streak of 1 without a special case.

**Dry run:** the values 5, 5, 7, 5.

| Step | `value` | `value === previous`? | `streak` after | `previous` after | Returned |
|---|---|---|---|---|---|
| start | | | 0 | `undefined` | |
| 1 | 5 | no | 1 | 5 | 1 |
| 2 | 5 | yes | 2 | 5 | 2 |
| 3 | 7 | no | 1 | 7 | 1 |
| 4 | 5 | no | 1 | 5 | 1 |

**Time complexity:** O(1) per call. One comparison.

**Space complexity:** O(1) auxiliary per tracker: two remembered values.

**Edge cases:** The value `0` works as a first value because it is not `undefined`. Strings and numbers are compared with `===`, so `5` and `'5'` count as different values.

**Additional test:** the tracker given `'a'`, `'a'`, `'b'` returns `1`, `2`, `1` (also asserted in the code above).

### Solution 50: Three Bugs, One Function

```js
const assert = require('node:assert/strict');

function checkoutTotal(price, quantity, isMember) {
  const subtotal = price * quantity;
  let discount = 0;
  if (isMember) {
    discount = subtotal * 0.5;
  }
  const taxOn = (amount) => amount * 0.25;
  const taxable = subtotal - discount;
  const total = taxable + taxOn(taxable);
  return total;
}

assert.equal(checkoutTotal(10, 4, false), 50);
assert.equal(checkoutTotal(10, 4, true), 25);
assert.equal(checkoutTotal(0, 5, true), 0); // edge case: an empty order
assert.equal(checkoutTotal(8, 1, true), 5); // additional test: 8 halved is 4, plus 1 tax
assert.equal(typeof subtotal, 'undefined'); // bug 1 fixed: nothing leaked out
console.log('Solution 50: all tests passed');
```

**Approach:** Each bug is from a different family, and they appear in this order when you run the starter. First `taxOn` is called before its line (a locked `const`), which stops the program with `Cannot access 'taxOn' before initialization`: move the helper above the call. Next, members get no discount, because `let discount = ...` inside the `if` made a second box that vanished at the closing brace: make it a plain assignment to the real `discount`. The last bug leaves no error at all: `subtotal = ...` without a keyword created a global, visible only through `typeof subtotal` after a call: declare it with `const`.

**Dry run:** the call `checkoutTotal(10, 4, true)` on the fixed function.

| Step | Line | `subtotal` | `discount` | `taxOn` | `taxable` | `total` |
|---|---|---|---|---|---|---|
| 1 | `const subtotal = price * quantity;` | 40 | (none) | (none) | (none) | (none) |
| 2 | `let discount = 0;` | 40 | 0 | (none) | (none) | (none) |
| 3 | `if (isMember)`: `discount = subtotal * 0.5;` | 40 | 20 | (none) | (none) | (none) |
| 4 | `const taxOn = (amount) => amount * 0.25;` | 40 | 20 | the arrow | (none) | (none) |
| 5 | `const taxable = subtotal - discount;` | 40 | 20 | the arrow | 20 | (none) |
| 6 | `const total = taxable + taxOn(taxable);` is 20 + 5 | 40 | 20 | the arrow | 20 | 25 |
| 7 | `return total;` | 40 | 20 | the arrow | 20 | 25 |

**Time complexity:** O(1). A handful of arithmetic steps.

**Space complexity:** O(1) auxiliary. A few small boxes.

**Edge cases:** An order of 0 gives 0. A non-member skips the `if`, so `discount` stays 0. Starting the file with `'use strict';` would have turned the accidental global into an immediate error.

**Additional test:** `checkoutTotal(8, 1, true)` returns `5` (also asserted in the code above).
