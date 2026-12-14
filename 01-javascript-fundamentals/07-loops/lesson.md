# Loops: for, while, do...while, break and continue

> **Phase 1 · Topic 7 of 14 · Level 1 · Estimated time: 10 hours**
> **Prerequisites:** [Conditional Statements](../06-conditionals/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

So far every line of your programs ran **once**, from top to bottom. A **loop** runs a group of lines again and again, and the computer decides how many times by checking a rule you wrote. Computers are good at exactly the thing people find tiring: doing one small step a million times without getting bored or making a typo.

```js
for (let step = 1; step <= 3; step++) {
  console.log('Step', step);
}
```

```output
Step 1
Step 2
Step 3
```

You will meet loops everywhere:

- **In real programs.** A game redraws the screen sixty times a second. A bank adds interest every month. A spell checker looks at every character you type. A search box looks at one product after another until it finds a match.
- **In data structures and algorithms (DSA).** Almost every algorithm is a loop wrapped around a small decision: look at each value and remember the largest; look until you find the target, then stop; halve the search range until one candidate is left. Loops are also how speed is measured. Asking "how many times does the loop body run?" is the question behind the complexity analysis of Phase 4.
- **In the topics ahead.** When arrays and linked lists arrive, a loop is how you visit every item. Until then a **string** plays that part, because it is a row of characters that you can visit one position at a time.
- **In debugging.** An endless loop and an off-by-one error are two of the most common bugs in all of programming. You will learn to see both coming.

Every loop in this lesson is explained with a **trace table**, the row-per-step table you met in [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md). For loops it gets one row per trip around the loop.

## B. Prerequisites

- You can create a variable with `let`, change it with `=`, and read it ([Values and variables](../01-values-and-variables/lesson.md)). The practice template (a function with a `TODO` body and a `return`) is explained there too.
- You know the operators `%`, `+=`, `++`, `--` and `Math.floor`, and you can combine conditions with `&&`, `||` and `!` ([Operators](../04-operators/lesson.md)).
- You can read a string's `length` and one character with `text[0]` ([Strings and template literals](../05-strings-and-template-literals/lesson.md)).
- You can write `if / else if / else`, and you know `return` ends a function early ([Conditionals](../06-conditionals/lesson.md)).

## C. Explanation from zero

### C1. Why repeat at all?

Suppose a program must print `Hello` three times. You could write three lines. For one thousand times you would write a thousand lines, and changing the message would mean editing all of them. Worse, often you do not know the count in advance: "keep adding until the total passes 50", or "look at every character the user typed". A loop says "do these lines again" and lets the computer work out *how many times* from a rule.

### C2. The three questions every loop answers

Imagine a coach who says "run laps until you have done five". To make that precise, three questions need answers:

1. **Where do we start?** At lap 1.
2. **Do we keep going?** Yes while the lap number is at most 5. Notice this is asked *before* every lap, even the first.
3. **What changes after each lap?** The lap number goes up by 1.

Programmers call these the **initialisation** (init), the **condition** and the **update**. One trip around the loop is an **iteration**. The lines that repeat are the **body**. The box that does the counting is the **counter**, often called `i` (short for *index*) or given a descriptive name like `lap`.

```text
          +-------------------+
          | init (runs once)  |
          +---------+---------+
                    v
          +-------------------+   false
   +----> | condition true?   | -----------> leave the loop
   |      +---------+---------+              (continue after it)
   |                | true
   |                v
   |      +-------------------+
   |      |       body        |
   |      +---------+---------+
   |                v
   |      +-------------------+
   +------|      update       |
          +-------------------+
```

Two facts to remember:

- The condition is checked **before** each trip. If it is `false` the very first time, the body runs **zero** times. That is normal and useful, for example when you add up an empty list of numbers.
- The update happens **after** the body, then the check happens again. The loop ends the moment a check says `false`, and the program carries on with the first line after the loop.

### C3. Remembering across trips: accumulators

Each trip does a small piece of work. To build a final answer you keep a box **outside** the loop that collects the pieces. It is called an **accumulator**. Choose its starting value so that "nothing collected yet" is true:

| You want | Accumulator starts as | Each trip does |
|---|---|---|
| a total | `0` | `total += value` |
| a product | `1` | `product *= value` |
| a count | `0` | `count++` when something matches |
| a piece of text | `''` (empty string) | `text += character` |
| the largest value so far | the first value | replace it when a bigger one appears |

A product starts at `1`, not `0`, because multiplying by `0` would wipe out everything. The box must be created **before** the loop. A box created inside the body is created again on every trip, so it forgets everything the previous trip did.

### C4. Trace tables for loops

A loop is hard to follow in your head because the same lines run many times with different values. The cure is the trace table. This course uses one convention, so you can read every table the same way: **each row is one check of the condition, plus what the body then did.** The last row is the check that fails and ends the loop. Here is `total` collecting the numbers 1 to 4:

| Check | `number` | Condition `number <= 4` | `total` after the body |
|---|---|---|---|
| 1 | 1 | true | 1 |
| 2 | 2 | true | 3 |
| 3 | 3 | true | 6 |
| 4 | 4 | true | 10 |
| 5 | 5 | false | (body skipped) 10 |

The loop body ran four times but the condition was checked five times. Whenever you wonder what a loop does, draw this table.

### C5. `while`: when you cannot count the trips

Think of stirring a sauce **until it thickens**. You do not know in advance whether that takes ten stirs or thirty. You know the *stopping rule*, so you keep going while the sauce is thin. A `while` loop has only a condition: while it is `true`, run the body, then check again. Because the loop has no update line of its own, **you** must put something in the body that eventually makes the condition `false`.

### C6. `do...while`: do first, ask afterwards

Think of tasting soup. You taste it once before you can decide whether it needs more salt. A `do...while` loop runs the body **first** and checks the condition **afterwards**, so the body always runs at least once. A plain `while` checks first and may run the body zero times. Use `do...while` only when "at least once" is truly what you need.

### C7. `break` and `continue`

- **`break`** leaves the loop immediately, like finding your keys and stopping the search of the house.
- **`continue`** abandons the rest of this trip only and jumps to the next one, like seeing that a plate is already clean and moving on to the next plate.

Both are almost always used inside an `if`: "if this is the one I wanted, break", "if this one does not count, continue". Inside a function, `return` also leaves a loop, and it leaves the whole function too.

### C8. Walking along a string

Picture a row of lockers numbered **from 0**. The string `'cat'` has lockers `0`, `1` and `2` holding `c`, `a` and `t`. `text.length` is the number of lockers (3), and the last locker is `length - 1`. A loop whose counter goes from `0` up to `length - 1` visits every character once, in order. This idea comes back in every topic that follows.

### C9. Two bugs every loop writer meets

An **infinite loop** never ends because the condition never becomes `false`, usually because the update is missing or moves the wrong way. An **off-by-one error** runs the body one time too many or one too few. The cure for the second is to count the trips on purpose:

| Loop header | Body runs | Example |
|---|---|---|
| `for (let i = a; i < b; i++)` | `b - a` times (0 if `b <= a`) | `a = 2, b = 7` gives 5 trips: 2, 3, 4, 5, 6 |
| `for (let i = a; i <= b; i++)` | `b - a + 1` times (0 if `b < a`) | `a = 2, b = 7` gives 6 trips: 2 to 7 |

The `+ 1` is the "fence post" effect: a fence with 5 gaps needs 6 posts.

## D. Syntax and rules

### D1. `for`, piece by piece

```js
for (let times = 1; times <= 3; times++) {
  console.log('Hello');
}
```

```output
Hello
Hello
Hello
```

1. **`for`** is the keyword that starts the loop.
2. **`(`** opens the **header**, which holds three parts separated by two semicolons.
3. **`let times = 1`** is the init. It runs **once**, before the first check, and creates the counter.
4. **`times <= 3`** is the condition, checked before every trip.
5. **`times++`** is the update. It runs after every body, before the next check. `++` adds 1, so this is `times = times + 1`.
6. **`)`** closes the header and **`{ ... }`** holds the body.

The counter must be declared with `let`, not `const`, because the update changes it. A counter declared in the header exists **only inside the loop**, so naming it after the loop is a `ReferenceError`. If you need its final value later, declare it **before** the loop (Problem 32 in the practice file does this).

### D2. `while`

```text
while (condition) {
  body        // must change something the condition looks at
}
```

The `for` loop is just a `while` with its three parts written on one line. These two do the same job:

```text
for (let i = 1; i <= 3; i++) {
  body
}
```

```text
let i = 1;
while (i <= 3) {
  body
  i++;
}
```

### D3. `do...while`

```text
do {
  body
} while (condition);
```

The body runs first. Note the **semicolon after the closing parenthesis**: unlike the other loops, `do...while` ends like a statement.

### D4. `break` and `continue`: the exact rules

- `break;` leaves the **innermost** loop at once. Code after the loop runs next. (A loop inside a loop is the next topic.)
- `continue;` skips the rest of the body. In a **`for`** loop the update still runs and the condition is checked next. In a **`while`** loop there is no update line, so if the update sits *after* the `continue`, it is skipped as well, and the loop can become endless (Mistake 3).

### D5. Headers you will write all the time

| You want | Header |
|---|---|
| `0, 1, ..., n - 1` (positions in a string of length `n`) | `for (let i = 0; i < n; i++)` |
| `1, 2, ..., n` | `for (let i = 1; i <= n; i++)` |
| `n, n - 1, ..., 1` | `for (let i = n; i >= 1; i--)` |
| every second number: `0, 2, 4, ...` | `for (let i = 0; i <= n; i += 2)` |
| a string from its last character to its first | `for (let i = text.length - 1; i >= 0; i--)` |

For a countdown the condition `>=` is as important as the update `i--`. With `i > 1` the loop would stop before 1.

### D6. Which loop should I choose?

| Situation | Loop |
|---|---|
| You know how many trips: "10 times", "every character" | `for` |
| You know the stopping rule but not the count | `while` |
| The body must run at least once before the first check | `do...while` |
| You are looking for something and can stop early | any loop plus `break` or `return` |

A loop whose condition is the literal `true` runs until a `break` or `return` inside it stops it. It is legal and useful, but it is exactly where endless loops come from, so make sure a `break` can actually be reached.

### D7. Three habits that prevent most bugs

1. **Write the update first.** Before the body, ask "what moves this loop toward finishing?"
2. **Do not change the counter inside the body** unless that is the whole point of the loop.
3. **When a run hangs**, press **Ctrl+C** in the terminal to stop it. Put a `console.log` of the counter inside the loop to see what it is doing.

## E. Code examples

### Example 1: A times table

**Problem in words.** Print the 4 times table from 4 x 1 to 4 x 5.

**Plan.** The counter is the multiplier, from 1 to 5. Each trip prints one line.

```js
for (let multiplier = 1; multiplier <= 5; multiplier++) {
  console.log('4 x ' + multiplier + ' = ' + 4 * multiplier);
}
```

**Line by line.**

1. `for (let multiplier = 1; multiplier <= 5; multiplier++) {` creates `multiplier` holding 1, keeps looping while it is at most 5, and adds 1 after each trip.
2. `console.log('4 x ' + multiplier + ' = ' + 4 * multiplier);` joins pieces of text. `4 * multiplier` is worked out first (multiplication before `+`), and the number is joined into the text.
3. `}` ends the body, and control returns to the update.

**Verified output.**

```output
4 x 1 = 4
4 x 2 = 8
4 x 3 = 12
4 x 4 = 16
4 x 5 = 20
```

### Example 2: A running total

**Problem in words.** Add up the whole numbers from 1 to 5 and show the total after each step.

**Plan.** Create `total` at 0 before the loop. Each trip adds the current number.

```js
let total = 0;
for (let number = 1; number <= 5; number++) {
  total = total + number;
  console.log('number', number, 'total', total);
}
console.log('Sum of 1 to 5:', total);
```

**Line by line.**

1. `let total = 0;` creates the accumulator **outside** the loop, holding 0 ("nothing added yet").
2. `for (let number = 1; number <= 5; number++) {` visits 1, 2, 3, 4, 5.
3. `total = total + number;` works out the right side first, then stores it back. It reads the old total.
4. `console.log('number', number, 'total', total);` shows the state after each trip.
5. After the loop, `console.log('Sum of 1 to 5:', total);` runs **once**, because it is outside the braces.

**Verified output.**

```output
number 1 total 1
number 2 total 3
number 3 total 6
number 4 total 10
number 5 total 15
Sum of 1 to 5: 15
```

### Example 3: A `while` loop with an unknown number of trips

**Problem in words.** A phone battery shows 60 and loses 12 every hour. It must be charged once it is **below** 20. After how many hours?

**Plan.** We know the stopping rule but not the count, so use `while`: while the battery is still 20 or more, let an hour pass.

```js
let battery = 60;
let hours = 0;
while (battery >= 20) {
  battery = battery - 12;
  hours = hours + 1;
  console.log('hour', hours, 'battery', battery);
}
console.log('Hours until below 20:', hours);
```

**Line by line.**

1. `let battery = 60;` and `let hours = 0;` create two boxes that will change.
2. `while (battery >= 20) {` checks the rule before every trip.
3. `battery = battery - 12;` is the **update**. Without a line that changes `battery`, the condition would stay `true` for ever.
4. `hours = hours + 1;` counts the trips.
5. `console.log(...)` shows the state after each hour.
6. The last `console.log` runs after the loop has ended.

**Verified output.**

```output
hour 1 battery 48
hour 2 battery 36
hour 3 battery 24
hour 4 battery 12
Hours until below 20: 4
```

Dry run 2 below traces this loop in a table. Notice that the battery is allowed to end at 12, below 20: the check happens **before** each trip, so the last trip started at 24.

### Example 4: Walking along a string with `continue` and `break`

**Problem in words.** For the text `'hi you!'`, print each letter with its position. Skip spaces, and stop at the first `!`.

**Plan.** Visit positions 0 to `length - 1`. Read the character. If it is `!`, `break`. If it is a space, `continue`. Otherwise print it.

```js
const message = 'hi you!';
for (let index = 0; index < message.length; index++) {
  const letter = message[index];
  if (letter === '!') {
    break;
  }
  if (letter === ' ') {
    continue;
  }
  console.log(index + ': ' + letter);
}
```

**Line by line.**

1. `for (let index = 0; index < message.length; index++) {` visits positions 0 to 6 (the length is 7, so `index < 7`).
2. `const letter = message[index];` reads one character into a fresh box on every trip. This is a `const` because it is filled once per trip.
3. `if (letter === '!') { break; }` leaves the loop for good. Nothing after the `!` is looked at.
4. `if (letter === ' ') { continue; }` abandons this trip. The update `index++` still runs, and position 3 comes next.
5. `console.log(index + ': ' + letter);` runs only for letters that survived both checks.

**Verified output.**

```output
0: h
1: i
3: y
4: o
5: u
```

Position 2 (the space) was skipped by `continue`, and position 6 (the `!`) ended the loop.

### Example 5: `do...while` versus `while`

**Problem in words.** Count the digits of a whole number by dividing by 10 until nothing is left. The number `0` still has one digit.

**Plan.** Count one digit, then remove it with `Math.floor(number / 10)`, and repeat while something remains. A `do...while` counts before it checks, so `0` gives 1.

```js
let digitCount = 0;
let remaining = 0;
do {
  digitCount = digitCount + 1;
  remaining = Math.floor(remaining / 10);
} while (remaining > 0);
console.log('do...while says:', digitCount);

let wrongCount = 0;
let leftover = 0;
while (leftover > 0) {
  wrongCount = wrongCount + 1;
  leftover = Math.floor(leftover / 10);
}
console.log('while says:', wrongCount);
```

**Line by line.**

1. `do {` starts the loop **without** checking anything.
2. `digitCount = digitCount + 1;` counts the digit we are looking at. This runs once even for 0.
3. `remaining = Math.floor(remaining / 10);` drops the last digit.
4. `} while (remaining > 0);` now checks, and ends the statement with a semicolon.
5. The second loop is a plain `while`. Its first check, `0 > 0`, is `false`, so the body never runs and the answer is the wrong `0`.

**Verified output.**

```output
do...while says: 1
while says: 0
```

## F. Manual dry runs

### Dry run 1: The running total

This traces Example 2 with the convention from C4: one row per check of the condition.

| Check | `number` | `number <= 5`? | `total` after the body |
|---|---|---|---|
| 1 | 1 | true | 0 + 1 = 1 |
| 2 | 2 | true | 1 + 2 = 3 |
| 3 | 3 | true | 3 + 3 = 6 |
| 4 | 4 | true | 6 + 4 = 10 |
| 5 | 5 | true | 10 + 5 = 15 |
| 6 | 6 | false | (loop ends, `total` is still 15) |

The body ran 5 times, the condition was checked 6 times, and the final `console.log` printed 15.

### Dry run 2: The battery

This traces Example 3.

| Check | `battery` | `battery >= 20`? | Body does | `battery` after | `hours` after |
|---|---|---|---|---|---|
| 1 | 60 | true | 60 - 12 | 48 | 1 |
| 2 | 48 | true | 48 - 12 | 36 | 2 |
| 3 | 36 | true | 36 - 12 | 24 | 3 |
| 4 | 24 | true | 24 - 12 | 12 | 4 |
| 5 | 12 | false | (skipped) | 12 | 4 |

The answer is the value of `hours` when the loop ends: 4.

### Dry run 3: `continue` and `break` in a string

This traces Example 4 for `'hi you!'`.

| Check | `index` | `letter` | What happens | Printed |
|---|---|---|---|---|
| 1 | 0 | `h` | neither `if` matches | `0: h` |
| 2 | 1 | `i` | neither `if` matches | `1: i` |
| 3 | 2 | `' '` | `continue`: skip the print | |
| 4 | 3 | `y` | prints | `3: y` |
| 5 | 4 | `o` | prints | `4: o` |
| 6 | 5 | `u` | prints | `5: u` |
| 7 | 6 | `!` | `break`: leave the loop | |

Because of `break`, the check `7 < 7` never happens.

## G. Common mistakes

### Mistake 1: Off by one (`<` where you needed `<=`)

**What you will see.** No error, just an answer that is too small. This should add 1 to 4 and give 10:

```js
let total = 0;
for (let number = 1; number < 4; number++) {
  total = total + number;
}
console.log(total);
```

```output
6
```

**Why.** `number < 4` stops before 4, so only 1, 2 and 3 are added. By the table in C9, `< 4` from 1 runs `4 - 1 = 3` times.

**Fix.** Decide whether the last value belongs in the work. If it does, use `<=`. Count the trips on purpose with a tiny case (`n = 1` should run once).

### Mistake 2: A loop that never ends

**What you will see.** The terminal prints nothing (or prints the same line again and again) and never gives the prompt back.

```text
let count = 1;
while (count <= 3) {
  console.log(count);
}
```

**Why.** Nothing in the body changes `count`, so `count <= 3` is `true` for ever. The same happens when the update moves the wrong way, as in `for (let i = 5; i > 0; i++)`: `i` grows and `i > 0` never fails.

**Fix.** Press **Ctrl+C** to stop it. Then ask "what changes the thing my condition looks at, and in which direction?" Here, add `count++;` as the last line of the body.

### Mistake 3: `continue` that skips the update in a `while`

**What you will see.** The program hangs when it reaches the first value that triggers `continue`.

```text
let number = 0;
while (number < 6) {
  if (number % 2 === 1) {
    continue;
  }
  console.log(number);
  number++;
}
```

**Why.** When `number` is 1, `continue` jumps straight back to the check and skips `number++`, so `number` stays 1 for ever. In a `for` loop the update lives in the header and always runs, which is why the same idea works there.

**Fix.** Make the update happen **before** the `continue`, or use a `for` loop.

### Mistake 4: Reading past the end of a string

**What you will see.** The word `undefined` appears inside your result.

```js
const word = 'abc';
let copy = '';
for (let index = 0; index <= word.length; index++) {
  copy = copy + word[index];
}
console.log(copy);
```

```output
abcundefined
```

**Why.** The positions are 0, 1 and 2, but `index <= 3` also visits position 3. Nothing lives there, so `word[3]` is `undefined`, which gets joined into the text.

**Fix.** Use `index < word.length`. For a string the last valid position is always `length - 1`.

### Mistake 5: Creating the accumulator inside the loop

**What you will see.** A `ReferenceError` after the loop, or a total that never grows.

```text
for (let number = 1; number <= 3; number++) {
  let total = 0;
  total = total + number;
}
console.log(total);

ReferenceError: total is not defined
```

**Why.** A box created between the curly braces of the loop exists only inside them, and it is created again, empty, on every trip. The scope lesson explains this fully; for now remember "boxes made inside the braces vanish at the closing brace".

**Fix.** Declare `let total = 0;` on the line **before** the loop.

### Mistake 6: A `const` counter

**What you will see:**

```text
for (const i = 0; i < 3; i++) {
  console.log(i);
}

0
TypeError: Assignment to constant variable.
```

**Why.** The first trip works and prints 0. Then the update `i++` tries to put a new value into a sealed box.

**Fix.** Declare the counter with `let`.

### Mistake 7: A semicolon right after the header

**What you will see.** The body seems to run only once.

```js
let runs = 0;
for (let i = 0; i < 3; i++);
{
  runs = runs + 1;
}
console.log(runs);
```

```output
1
```

**Why.** The semicolon is itself an empty body. The loop spins three times doing nothing, and then the `{ ... }` block, which is no longer part of the loop, runs once.

**Fix.** Remove the semicolon after `)`.

## H. Guided exercises

Try each exercise on paper first, with a trace table, then open the answer.

### Guided exercise 1: Predict the output

What does this program print? Draw the table before you decide.

```js
let level = 20;
let steps = 0;
while (level > 3) {
  level = level - 6;
  steps++;
}
console.log(level, steps);
```

<details>
<summary>Check your answer</summary>

It prints `2 3`.

| Check | `level` | `level > 3`? | `level` after | `steps` after |
|---|---|---|---|---|
| 1 | 20 | true | 14 | 1 |
| 2 | 14 | true | 8 | 2 |
| 3 | 8 | true | 2 | 3 |
| 4 | 2 | false | 2 | 3 |

The loop does not stop *at* 3. It stops the first time a check fails, and by then `level` has already dropped to 2.

</details>

### Guided exercise 2: Find and fix the bug

This program should print `10` (1 + 2 + 3 + 4) but never finishes.

```text
let count = 1;
let total = 0;
while (count <= 4) {
  total = total + count;
}
console.log(total);
```

<details>
<summary>Check your answer</summary>

Nothing in the body changes `count`, so `count <= 4` stays `true` for ever (Mistake 2). Add the update as the last line of the body:

```js
let count = 1;
let total = 0;
while (count <= 4) {
  total = total + count;
  count++;
}
console.log(total);
```

```output
10
```

</details>

### Guided exercise 3: Fill in the template

Complete the function so that `sumOfSquaresUpTo(3)` returns `14` (1 + 4 + 9). It must use a `for` loop and an accumulator.

```js
function sumOfSquaresUpTo(n) {
  // TODO: add 1*1 + 2*2 + ... + n*n and return the total
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function sumOfSquaresUpTo(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + number * number;
  }
  return total;
}

assert.equal(sumOfSquaresUpTo(3), 14);
assert.equal(sumOfSquaresUpTo(1), 1);
assert.equal(sumOfSquaresUpTo(0), 0);
console.log('sumOfSquaresUpTo works');
```

```output
sumOfSquaresUpTo works
```

The accumulator `total` is created before the loop and starts at 0. For `n = 0` the condition `1 <= 0` fails at once, the body runs zero times, and the function returns the starting value 0.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with one idea at a time (a sum, a countdown, a `while`, a `do...while`, a character count), move to fixing broken loops and combining loops with `if`, and end with small puzzles such as checking a palindrome, validating brackets and a card-number check.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a trace table before you write any loop in **21 to 30**. For **31 to 50** plan on paper first, and try each problem without hints before opening Hint 1. If a run hangs, press Ctrl+C.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can name the three parts of a loop (init, condition, update) and say when each runs.
- [ ] I can write a `for` loop that counts up, counts down, and counts by steps of 2 or more.
- [ ] I can say how many times a loop body runs from its header, including when the answer is zero.
- [ ] I can choose a correct starting value for a total, a product, a count and a piece of text, and explain why the accumulator belongs before the loop.
- [ ] I can write a `while` loop for a job whose number of trips is not known in advance, and point to the line that makes it finish.
- [ ] I can explain the difference between `while` and `do...while` with an example where they disagree.
- [ ] I can use `break` and `continue` correctly, and explain why `continue` can freeze a `while` loop.
- [ ] I can visit every character of a string by position, forwards and backwards, without reading past either end.
- [ ] I can draw a trace table for any loop in this lesson, one row per check.
- [ ] I can spot an endless loop and an off-by-one error, and fix both.

## K. Revision

### Recap

A **loop** repeats a body while a condition holds. A `for` loop packs the init, condition and update into one header. A `while` loop has only a condition, so you place the update yourself, and `do...while` checks afterwards so it always runs once. An **accumulator** declared before the loop remembers results across trips. `break` leaves the loop and `continue` skips to the next trip. A string is visited with positions `0` to `length - 1`. A trace table with one row per check shows exactly what a loop does.

### Rules to remember

- Init runs once, the condition is checked before every trip, the update runs after every body.
- A loop whose first check is `false` runs its body zero times (except `do...while`, which runs once).
- `i < b` from `a` runs `b - a` times; `i <= b` runs `b - a + 1` times.
- Create accumulators before the loop: totals start at `0`, products at `1`, text at `''`.
- Every `while` body must change something its condition looks at.
- In a string of length `n`, valid positions are `0` to `n - 1`. Never use `<= text.length`.
- `continue` in a `for` still runs the update; in a `while` it skips whatever is after it.
- Stop a runaway program with Ctrl+C.

### Self-test

**1.** How many times does the body of `for (let i = 2; i < 9; i += 3)` run, and what values does `i` have?

<details>
<summary>Answer</summary>

It runs 3 times, with `i` equal to 2, 5 and 8. After 8 the update gives 11, and `11 < 9` is `false`.

</details>

**2.** `let n = 10; while (n < 5) { n++; }` and `let m = 10; do { m++; } while (m < 5);`. What do `n` and `m` hold afterwards?

<details>
<summary>Answer</summary>

`n` holds `10` and `m` holds `11`. The `while` checked `10 < 5` first, found `false`, and never ran its body. The `do...while` ran its body once before checking.

</details>

**3.** A product accumulator is declared as `let product = 0;`. What does the loop give, and what should it start at?

<details>
<summary>Answer</summary>

Every trip does `product = product * value`, and `0 * anything` is `0`, so the answer is always `0`. A product accumulator must start at `1`.

</details>

**4.** What does `for (let i = 0; i <= 'dog'.length; i++)` do wrong when it reads `'dog'[i]`?

<details>
<summary>Answer</summary>

The valid positions are 0, 1 and 2. With `<=` the loop also uses `i = 3`, and `'dog'[3]` is `undefined`. The condition should be `i < 'dog'.length`.

</details>

**5.** In a `for` loop, a `continue` is reached on a trip. Does the update (`i++`) still run?

<details>
<summary>Answer</summary>

Yes. In a `for` loop the update is part of the header, so after `continue` the update runs and then the condition is checked. In a `while` loop an update written after the `continue` would be skipped.

</details>

**Previous:** [Conditional Statements](../06-conditionals/lesson.md) · **Next:** [Nested Loops](../08-nested-loops/lesson.md)
