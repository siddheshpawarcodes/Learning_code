# Functions: Parameters, Arguments and Return Values

> **Phase 1 · Topic 9 of 14 · Level 1 · Estimated time: 10 hours**
> **Prerequisites:** [Nested Loops](../08-nested-loops/lesson.md) (and everything before it)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

You have been writing functions since the first lesson. Every practice problem so far began with a shape like this one:

```js
function makeTotal(price, quantity) {
  // TODO: your code goes here
}
```

[Topic 1](../01-values-and-variables/lesson.md) introduced it as a fill-in-the-blank box and promised a proper explanation later. **This is that lesson.** The template is opened up: what each part means, what the computer does when it is used, and how to design your own.

A **function** is a named, reusable recipe: a block of code you write once, give a name, and run whenever you need it, each time with different inputs. You have already used functions other people wrote: `console.log(...)` is one, and so is `Math.floor(...)`.

- **In real programs.** An online shop works out "price plus tax" in a hundred places, and a function lets it write that rule once. Every button click and every web request runs a function. When the tax rate changes, you fix one place.
- **In data structures and algorithms (DSA).** Every algorithm you will meet is a function: `isPrime(n)`, `binarySearch(...)`, `mergeSort(...)`. Interview questions begin "write a function that...". Big algorithms are small functions calling each other, and an algorithm's running time describes how a function's work grows with its input. Recursion, a function that calls itself, is a later topic that needs every idea below.
- **In testing and debugging.** `assert.equal(makeTotal(3, 4), 12)` calls a function and checks what it handed back. Small named functions can be tested one at a time, so a bug has fewer places to hide.

## B. Prerequisites

- You can declare `const` and `let` boxes, and you know a copy is independent of the original ([Values and Variables](../01-values-and-variables/lesson.md), sections C4 to C7).
- You have met the practice template, `return`, and `assert.equal` ([Values and Variables](../01-values-and-variables/lesson.md), section C9).
- You can make decisions with `if` and `else` and leave early with a guard clause ([Conditional Statements](../06-conditionals/lesson.md)).
- You can write a `for` loop and build a result inside it ([Loops](../07-loops/lesson.md)).
- You can build text with `+` and with template literals ([Strings and Template Literals](../05-strings-and-template-literals/lesson.md)).

## C. Explanation from zero

### C1. The problem: the same steps in many places

A shop adds 25 percent tax to every price:

```js
const shirtTotal = 40 + 40 * 25 / 100;
const shoeTotal = 120 + 120 * 25 / 100;
const hatTotal = 15 + 15 * 25 / 100;
console.log(shirtTotal, shoeTotal, hatTotal);
```

```output
50 150 18.75
```

The same calculation appears three times. If the tax rate changes you must find and edit every copy, one forgotten copy is a bug, and a reader has to decode the formula each time to learn what it means.

The cure is a **recipe card**. A card has a **name** at the top, a list of the **ingredients you must bring**, the **steps**, and the **dish** it hands back. Writing the card is called **defining** (or **declaring**) a function, and defining it cooks nothing. Following the card with real ingredients is called **calling** (or **invoking**) it. One card can be used a thousand times.

### C2. What happens during a call

Suppose a function `addTax(price, taxPercent)` exists, and a line contains `addTax(200, 25)`. The computer does this:

1. **Pause** the line that contains the call.
2. Create **fresh boxes** for the inputs and fill them with **copies** of the values you supplied: `price` holds `200`, `taxPercent` holds `25`.
3. Run the **body** (the steps between the curly braces) from top to bottom.
4. At `return`, **hand the value back**, throw the fresh boxes away, and end the function.
5. **Resume** the paused line, with the call replaced by the handed-back value.

```text
  const total = addTax(200, 25);        step 1: pause here
                   |
                   v     step 2: price = 200, taxPercent = 25  (new boxes)
        +-------------------------------+
        | const tax = price * ... ;     |   step 3: body runs
        | return price + tax;           |   step 4: hand back 250, boxes vanish
        +-------------------------------+
                   |
                   v     step 5: the call becomes 250
  const total = 250;
```

Two consequences matter. First, **a call is an expression**: it evaluates to a value, so you can store it, print it, add to it, or pass it to another call. Second, **every call gets its own fresh boxes**: two calls never share their inputs or the boxes made in the body. Those boxes exist only while the call runs. The next lesson, [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md), explains exactly where each name can be seen.

### C3. Parameters and arguments

Picture a restaurant order form with blanks printed on it: `Soup: ____  Drink: ____`. The printed blanks are fixed. What the customer writes in them changes every time.

| Word | Where it lives | Restaurant picture | Example |
|---|---|---|---|
| **parameter** | in the **definition**, inside the parentheses | the printed blank | `price`, `taxPercent` in `function addTax(price, taxPercent)` |
| **argument** | in the **call**, inside the parentheses | what the customer writes | `200`, `25` in `addTax(200, 25)` |

People mix the two words up constantly. In this course, "parameter" means the box and "argument" means the value that fills it.

- **Arguments fill parameters by position**, not by name. The first argument goes into the first parameter, the second into the second. Swapping two arguments swaps what the function sees.
- **Each argument is an expression, worked out before the call.** `addTax(100 + 100, 5 * 5)` passes `200` and `25`.
- **JavaScript does not count.** Supply too few arguments and each missing parameter holds `undefined`. Supply too many and the extras are ignored without a word.

```js
function remainingBudget(budget, spent) {
  return budget - spent;
}

console.log(remainingBudget(100, 30));
console.log(remainingBudget(30, 100));
console.log(remainingBudget(100));
```

```output
70
-70
NaN
```

The same numbers in the other order give a different answer. With the second argument missing, `spent` holds `undefined`, and `100 - undefined` is `NaN` ("not a number", from the primitive types lesson).

Finally, **arguments are copies**, exactly like `const backup = apples;` in topic 1. If the body changes a parameter, only that call's own box changes. The caller's variable is never touched. Dry run 2 shows this step by step.

### C4. `return`, `undefined`, and the difference from `console.log`

Three facts about `return`:

1. `return` hands back **one value** and **ends the function immediately**. Any line after it, in that run, never executes.
2. If the function finishes without reaching a `return`, or reaches a bare `return;`, the call evaluates to `undefined`, the special value for "nothing here".
3. Only **one** value comes back. You have no arrays or objects yet, so when two answers are needed, build one piece of text (`'3 remainder 2'`) or write two functions.

In topic 1 you learned that `console.log` shows and `return` hands back. The full comparison:

| | `console.log(x)` | `return x` |
|---|---|---|
| Who gets it | a person reading the terminal | the code that made the call |
| Does the function end? | no | yes |
| Can other code use the value? | no | yes: store it, add to it, check it |
| Can `assert.equal` check it? | not directly | yes |

Anything a function does besides handing back a value, such as printing, is called a **side effect**. A function that only calculates and returns is easy to test and reuse. The habit for this course: **calculate and return; print only when printing is the whole job.**

### C5. Default parameters

When no argument is supplied for a parameter it holds `undefined`, which is rarely what you want. A **default parameter** gives it a fallback value, written with `=` in the parentheses:

```js
function greet(name = 'friend') {
  return 'Hello, ' + name + '!';
}

console.log(greet());
console.log(greet('Maya'));
console.log(greet(undefined));
console.log(greet(''));
```

```output
Hello, friend!
Hello, Maya!
Hello, friend!
Hello, !
```

The default is used **only when the argument is missing or is exactly `undefined`**. The empty string `''` is a real value, so it wins. The same is true of `0`, `false` and `null`.

Put parameters with defaults **last**, so callers can leave them off. To skip a middle parameter, pass `undefined` in its place (Example 3). A default may use parameters written **before** it: `function area(width, height = width)` makes a square when only `width` is given.

### C6. Functions calling functions

A function body can call any function, including ones you wrote. Think of a kitchen: the head chef asks the sauce chef for the sauce, **waits** until it is handed over, then carries on. When `finalPrice` calls `applyDiscount`, `finalPrice` pauses, `applyDiscount` runs and returns, and `finalPrice` resumes with the answer. Programmers call this pile of paused calls the **call stack**; the name matters in later topics.

This is how big problems get solved: **decomposition**, splitting a task into small steps that each get a name.

1. Write the task as a few plain-English steps.
2. Turn each step into a small function.
3. Write one function that calls the small ones in order.

Each small function can be tested alone, reused, and understood in seconds. A function with one clear job also gets a clear name (section D5).

### C7. Functions are values: function expressions

Everything so far used a **function declaration**. JavaScript has a second way to make a function, because a function is itself a **value**, just as `42` and `'Maya'` are. You can write the function **as an expression** and keep it in a `const` box:

```js
const doubleIt = function (number) {
  return number * 2;
};
console.log(doubleIt(4));
const sameThing = doubleIt;
console.log(sameThing(10));
```

```output
8
20
```

It is a recipe card kept inside a labelled box. Calling it looks identical, because the box's name is followed by parentheses. `const sameThing = doubleIt;` copies the card into a second box, and both calls work. The practical difference is timing: a declaration can be called on a line **above** its definition, but an expression lives in a `const` box that is empty until its line has run, so calling it earlier fails with the same "before initialization" error you met in topic 1 (Mistake 6 below). The next lesson explains why. In this course, use declarations by default and expressions when you want a function in a box. The short `=>` form you may have seen is the next lesson's topic; for now, read past it.

## D. Syntax and rules

### D1. A declaration, piece by piece

```js
function addTax(price, taxPercent) {
  const tax = price * taxPercent / 100;
  return price + tax;
}
```

1. **`function`** is a keyword that says "here comes a recipe".
2. **`addTax`** is the **name**. The naming rules are the same as for variables.
3. **`(price, taxPercent)`** is the **parameter list**: names separated by commas. A function with no inputs still needs the parentheses.
4. **`{`** opens the **body** and **`}`** closes it.
5. Between the braces are the **statements** that run on every call, ending with `return` if the function should hand something back.
6. **There is no semicolon after the closing `}`** of a declaration. It is a complete statement already.

### D2. A call, piece by piece

```js
addTax(200, 25)
```

The **name**, an opening **`(`**, the **arguments** separated by commas, and a closing **`)`**. The parentheses mean "run it now". Writing only `addTax` (no parentheses) does **not** run anything: it names the function itself (Mistake 2). Parentheses are required even when there are no arguments: `getAnswer()`.

### D3. What a call evaluates to

| The function does this | What the call evaluates to |
|---|---|
| reaches `return 5;` | `5`, and the function ends there |
| reaches `return;` | `undefined` |
| ends without reaching any `return` | `undefined` |
| has a line written after the `return` that ran | the same value as before; that line never runs |

### D4. A function expression, piece by piece

```js
const cube = function (number) {
  return number * number * number;
};
```

1. **`const cube =`** is an ordinary variable declaration: a sealed box named `cube`.
2. **`function (number) { ... }`** is the same recipe as before with **no name** between `function` and the parentheses. The box supplies the name.
3. **`;`** at the end **is required**: this is a whole `const` statement, so it ends like one.

| | Declaration | Expression in a `const` box |
|---|---|---|
| Looks like | `function cube(n) { ... }` | `const cube = function (n) { ... };` |
| Callable above its own line? | yes | no (the box is empty until the line runs) |
| Ends with `;`? | no | yes |
| Same name declared twice? | silently allowed: the later one wins (Mistake 7) | an error: `const` refuses a second declaration |

### D5. Naming functions

- **Start with a verb:** `calculateTax`, `formatPrice`, `countVowels`, `getFullName`. A function does something, so its name says what.
- **Yes/no functions read like questions:** `isEven`, `hasDiscount`, `canVote`, matching the boolean names from topic 1.
- **Name what it does, not how.** `isEven` survives a rewrite; `checkRemainderIsZero` does not. Avoid empty names such as `doStuff` and `handle`.
- **One job per function.** If the honest name needs "and" (`readAndPrint`), it is two functions.
- **Name parameters by meaning** (`radius`, `taxPercent`), not `x`. A one-letter name is acceptable only in tiny maths helpers.
- **Use each function name once per file** (Mistake 7).

### D6. New error messages

| Message | Meaning | Usual cause |
|---|---|---|
| `TypeError: price is not a function` | you put parentheses after a name that holds something else | `const price = 5;` then `price(2);`, or a variable and a function sharing a name |
| `ReferenceError: Cannot access 'cube' before initialization` | the box exists but is still empty | calling a function expression above its line |
| `ReferenceError: addTx is not defined` | no box has that name | a typo in the function's name |
| `AssertionError ... undefined !== 12` | the call handed back `undefined` | a missing `return` (again the first suspect) |

## E. Code examples

Each example gives the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are collected in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: One recipe, three prices

**Problem in words.** Redo the shop from C1 with a function, so the tax rule is written once.

**Plan.** The inputs are a price and a tax percentage. Work out the tax, add it to the price, and return the sum.

```js
function addTax(price, taxPercent) {
  const tax = price * taxPercent / 100;
  return price + tax;
}

console.log(addTax(40, 25));
console.log(addTax(120, 25));
console.log(addTax(15, 25));
```

```output
50
150
18.75
```

**Line by line.**

1. `function addTax(price, taxPercent) {` defines the recipe. Nothing runs yet.
2. `const tax = price * taxPercent / 100;` works out the tax in a fresh box for this call.
3. `return price + tax;` hands back the price plus the tax and ends the call.
4. Each `console.log(addTax(...))` works out the call first, then prints the value. The answers match C1, but the rule now lives in one place and the tax percentage is an input.

### Example 2: Showing versus returning

**Problem in words.** Write two versions of "double a number": one prints the answer, one hands it back. Compare what a caller receives.

**Plan.** Call each version, store what comes back, and print what each variable holds.

```js
function showDouble(number) {
  console.log('showDouble says:', number * 2);
}

function getDouble(number) {
  return number * 2;
}

const fromShow = showDouble(5);
const fromGet = getDouble(5);
console.log('fromShow holds:', fromShow);
console.log('fromGet holds:', fromGet);
console.log('getDouble(5) + 1 is', getDouble(5) + 1);
```

```output
showDouble says: 10
fromShow holds: undefined
fromGet holds: 10
getDouble(5) + 1 is 11
```

**Line by line.**

1. `const fromShow = showDouble(5);` runs the call, which prints the first output line. With no `return`, the call evaluates to `undefined`, and that is what is stored.
2. `const fromGet = getDouble(5);` prints nothing and stores the returned `10`.
3. The next two lines print what the boxes hold: `undefined` and `10`.
4. The last line shows a returned value working inside a bigger expression: `10 + 1`.

### Example 3: Defaults and argument order

**Problem in words.** A trip takes a distance in kilometres. Assume a speed of 50 km per hour and no rest stop unless told otherwise. Return the total minutes.

**Plan.** Driving minutes are `distance / speed * 60`. Add the rest minutes. Give `speed` and `rest` defaults.

```js
function tripMinutes(distanceKm, speedKmPerHour = 50, restMinutes = 0) {
  return distanceKm / speedKmPerHour * 60 + restMinutes;
}

console.log(tripMinutes(100));
console.log(tripMinutes(100, 100));
console.log(tripMinutes(100, undefined, 30));
```

```output
120
60
150
```

**Line by line.**

1. The header declares three parameters. The last two carry defaults.
2. `tripMinutes(100)` fills only `distanceKm`: `100 / 50 * 60 + 0` is `120`.
3. `tripMinutes(100, 100)` replaces the speed: `100 / 100 * 60 + 0` is `60`.
4. `tripMinutes(100, undefined, 30)` wants a rest stop but not a new speed. The middle argument cannot be left empty, so `undefined` stands in for it and the default speed applies: `100 / 50 * 60 + 30` is `150`.

### Example 4: Small functions that call each other

**Problem in words.** Work out the final price of an item after a percentage discount and then percentage tax.

**Plan.** Three steps, so three functions: `applyDiscount`, `addTax`, and `finalPrice`, which calls the first two in order.

```js
function applyDiscount(price, discountPercent) {
  return price - price * discountPercent / 100;
}

function addTax(price, taxPercent) {
  return price + price * taxPercent / 100;
}

function finalPrice(price, discountPercent, taxPercent) {
  const discounted = applyDiscount(price, discountPercent);
  return addTax(discounted, taxPercent);
}

console.log(finalPrice(200, 10, 25));
```

```output
225
```

**Line by line.**

1. `applyDiscount` and `addTax` each do one job and know nothing about each other.
2. `finalPrice` calls `applyDiscount`, pauses, and receives `180`, which is stored in `discounted`.
3. `return addTax(discounted, taxPercent);` calls `addTax` with `180` and `25`, receives `225`, and hands that back. Dry run 1 traces the pauses.

### Example 5: Functions as values

**Problem in words.** Make a function with a function expression, copy it into another box, and see what the function itself looks like when printed.

**Plan.** Store a `cube` function in a `const`, call it, copy it, and print the box without parentheses.

```js
console.log(areaOfSquare(5));

function areaOfSquare(side) {
  return side * side;
}

const cube = function (number) {
  return number * number * number;
};

const sameCube = cube;
console.log(cube(3));
console.log(sameCube(2));
console.log(typeof cube);
console.log(cube);
```

```output
25
27
8
function
[Function: cube]
```

**Line by line.**

1. `areaOfSquare(5)` is called on a line **above** its definition. A declaration allows this.
2. `const cube = function (number) {...};` stores a function in a sealed box.
3. `const sameCube = cube;` copies the function into a second box.
4. `cube(3)` and `sameCube(2)` both run the same recipe: `27` and `8`.
5. `typeof cube` says `'function'`: a function is a kind of value.
6. `console.log(cube)` has no parentheses, so it prints the function itself, `[Function: cube]`, rather than running it.

## F. Manual dry runs

A dry run of function code needs one new column: **who is running**. Each row is one step, and a paused function keeps its boxes until it resumes.

### Dry run 1: Nested calls in `finalPrice(200, 10, 25)`

This traces Example 4.

| Step | What happens | Running | Paused | `discounted` (inside `finalPrice`) | Handed back |
|---|---|---|---|---|---|
| 1 | `finalPrice(200, 10, 25)` is called. Boxes `price` 200, `discountPercent` 10, `taxPercent` 25 appear. | `finalPrice` | | (none) | |
| 2 | `applyDiscount(price, discountPercent)` is called with copies 200 and 10. | `applyDiscount` | `finalPrice` | (none) | |
| 3 | `return 200 - 200 * 10 / 100` works out `200 - 20`. `applyDiscount`'s boxes vanish. | `finalPrice` | | (none) | 180 |
| 4 | `const discounted = 180;` stores the returned value. | `finalPrice` | | 180 | |
| 5 | `addTax(discounted, taxPercent)` is called with copies 180 and 25. | `addTax` | `finalPrice` | 180 | |
| 6 | `return 180 + 180 * 25 / 100` works out `180 + 45`. `addTax`'s boxes vanish. | `finalPrice` | | 180 | 225 |
| 7 | `finalPrice` returns that value to its caller. | caller | | | 225 |

The caller of `finalPrice` is paused from step 1 until step 7. Pausing and resuming like this is how every nested call works.

### Dry run 2: Arguments are copies

```js
function addBonus(points) {
  points = points + 10;
  return points;
}

const score = 5;
const boosted = addBonus(score);
console.log(score, boosted);
```

```output
5 15
```

| Step | Line | `score` (the caller's box) | `points` (this call's box) | `boosted` |
|---|---|---|---|---|
| 1 | `const score = 5;` | 5 | (none yet) | (none) |
| 2 | `addBonus(score)` is called: the **value** 5 is copied into a new box | 5 | 5 | (none) |
| 3 | `points = points + 10;` | 5 | 15 | (none) |
| 4 | `return points;` hands back 15; `points` is thrown away | 5 | (gone) | (none) |
| 5 | `const boosted = 15;` stores the handed-back value | 5 | (gone) | 15 |

`score` was 5 in every row. Changing `points` changed only the copy.

### Dry run 3: `return` inside a loop

```js
function firstFactor(number) {
  for (let candidate = 2; candidate < number; candidate = candidate + 1) {
    if (number % candidate === 0) {
      return candidate;
    }
  }
  return number;
}
console.log(firstFactor(15));
```

```output
3
```

| Step | What happens | `number` | `candidate` | Handed back |
|---|---|---|---|---|
| 1 | the call starts | 15 | (none) | |
| 2 | loop starts: `candidate = 2`; `2 < 15` is true | 15 | 2 | |
| 3 | `15 % 2` is 1, not 0, so the `if` is skipped | 15 | 2 | |
| 4 | update: `candidate = 3`; `3 < 15` is true | 15 | 3 | |
| 5 | `15 % 3` is 0, so the `if` is true | 15 | 3 | |
| 6 | `return candidate;` leaves the loop and the function at once | 15 | 3 | 3 |

The second `return number;` is never reached for 15. It is reached for numbers such as 7, whose loop finishes without finding a factor. A `return` inside a loop stops everything: the loop, the function, and any lines after.

## G. Common mistakes

### Mistake 1: Forgetting `return`

**What you will see.** No error at the call, and a strange value later:

```js
function addTwo(first, second) {
  const total = first + second;
}

function averageOfTwo(first, second) {
  return addTwo(first, second) / 2;
}

console.log(averageOfTwo(4, 6));
```

```output
NaN
```

**Why.** `addTwo` works out the total and never hands it back, so its call evaluates to `undefined`, and `undefined / 2` is `NaN`. The bug sits in `addTwo`, but the symptom appears in its caller.

**Fix.** Write `return first + second;`. When `NaN` or `undefined` shows up, check each function on the path for a missing `return`.

### Mistake 2: Naming a function without calling it

**What you will see.** The function itself instead of its answer, or nothing at all:

```js
function doubleIt(number) {
  return number * 2;
}

console.log(doubleIt);
console.log(doubleIt(3));
```

```output
[Function: doubleIt]
6
```

**Why.** A name alone means "the function". Only the parentheses mean "run it". A line holding just `doubleIt;` is valid and does nothing.

**Fix.** Add parentheses and the arguments: `doubleIt(3)`.

### Mistake 3: Arguments in the wrong order

**What you will see.** No error, and an answer that looks plausible:

```js
function describePerson(name, age) {
  return name + ' is ' + age + ' years old';
}

console.log(describePerson(31, 'Maya'));
```

```output
31 is Maya years old
```

**Why.** Arguments match parameters by position, and JavaScript never checks that a number landed where a name belongs.

**Fix.** Read the parameter list and the argument list side by side, first to first.

### Mistake 4: Writing code after `return`

**What you will see.** A line that appears to do nothing:

```js
function getDiscount(price) {
  return price / 10;
  console.log('discount worked out');
}

console.log(getDiscount(50));
```

```output
5
```

**Why.** `return` ends the function, so the `console.log` line is never reached, and nothing complains.

**Fix.** Put everything that must happen **before** the `return`.

### Mistake 5: Expecting a function to change the caller's variable

**What you will see.** The variable keeps its old value:

```js
function addOne(count) {
  count = count + 1;
}

let visits = 0;
addOne(visits);
console.log(visits);
```

```output
0
```

**Why.** `count` is a copy of `visits`. The function changed the copy, which was then thrown away.

**Fix.** Make the function **return** the new value and store it where you want it: `visits = addOne(visits);`, with `return count + 1;` inside `addOne`.

### Mistake 6: Calling a function expression too early

**What you will see:**

```text
practice.js:1
console.log(cube(3));
            ^

ReferenceError: Cannot access 'cube' before initialization
```

**Why.** The code called `cube(3)` on a line above `const cube = function (number) { ... };`. The `const` box is empty until its line has run. A declaration would have worked.

**Fix.** Move the call below the definition, or write the function as a declaration.

### Mistake 7: Two functions with the same name

**What you will see.** No error, and the first function silently disappears:

```js
function getPrice() {
  return 10;
}

function getPrice() {
  return 20;
}

console.log(getPrice());
```

```output
20
```

**Why.** Unlike `let` and `const`, repeated function declarations are allowed, and the later one replaces the earlier one.

**Fix.** Give every function in a file its own name. If an old version seems to be running, search for a duplicate name.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this program print, and in what order?

```js
function addOne(number) {
  return number + 1;
}

function showTwice(number) {
  console.log(number * 2);
}

const first = addOne(addOne(3));
const second = showTwice(first);
console.log(first, second);
```

<details>
<summary>Check your answer</summary>

It prints two lines:

```output
10
5 undefined
```

The inner `addOne(3)` returns 4, the outer `addOne(4)` returns 5, so `first` holds 5. `showTwice(5)` **prints** `10` while it runs (that is the first line) and returns nothing, so `second` holds `undefined`. The last line prints the two boxes: `5 undefined`.

</details>

### Guided exercise 2: Find and fix three bugs

This program should print `Kitchen has area 20`. It has three bugs, each from section G.

```text
function getArea(width, height) {
  const area = width * height;
}

function describeRoom(name, width, height) {
  return name + ' has area ' + getArea;
}

console.log(describeRoom(4, 5, 'Kitchen'));
```

<details>
<summary>Check your answer</summary>

1. `getArea` never returns its answer. Add `return area;`.
2. `getArea` is named but never called inside `describeRoom`. Write `getArea(width, height)`.
3. The final call has its arguments out of order. The definition says `name, width, height`, so the call must be `describeRoom('Kitchen', 4, 5)`.

```js
function getArea(width, height) {
  const area = width * height;
  return area;
}

function describeRoom(name, width, height) {
  return name + ' has area ' + getArea(width, height);
}

console.log(describeRoom('Kitchen', 4, 5));
```

```output
Kitchen has area 20
```

</details>

### Guided exercise 3: Write one with a default

Write `priceWithDelivery(price, deliveryFee)` so that the delivery fee is 5 when no fee is given. `priceWithDelivery(20)` must return `25`, and `priceWithDelivery(20, 0)` must return `20` (free delivery).

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function priceWithDelivery(price, deliveryFee = 5) {
  return price + deliveryFee;
}

assert.equal(priceWithDelivery(20), 25);
assert.equal(priceWithDelivery(20, 0), 20);
assert.equal(priceWithDelivery(20, 3), 23);
console.log('priceWithDelivery works');
```

```output
priceWithDelivery works
```

The `0` in the second test is a real value, not a missing one, so the default is not used.

</details>

### Guided exercise 4: Plan with helpers

Break "the average of three scores" into two functions: `sumOfThree(first, second, third)` and `averageOfThree(first, second, third)`, where the second calls the first. `averageOfThree(3, 6, 9)` must return `6`.

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function sumOfThree(first, second, third) {
  return first + second + third;
}

function averageOfThree(first, second, third) {
  const total = sumOfThree(first, second, third);
  return total / 3;
}

assert.equal(sumOfThree(3, 6, 9), 18);
assert.equal(averageOfThree(3, 6, 9), 6);
assert.equal(averageOfThree(0, 0, 0), 0);
console.log('both functions work');
```

```output
both functions work
```

Each function has one job, and `averageOfThree` reads like the plain-English plan: get the total, then divide by 3.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with writing a whole declaration from a blank, grow through parameters, defaults, printing versus returning and function expressions, and finish with multi-function programs such as a prime counter and a card-number check. Every problem has three hints, a starter, and a full solution with a trace table.

Suggested pacing: do **Problems 01 to 10**, then re-read sections C3 and C4. Do **11 to 20**, then re-read section G. Draw a call table like Dry run 1 for any problem where one function calls another (**21 to 30**). Plan **31 to 50** on paper as a list of small functions before you type, and try each without hints before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write a function declaration from a plain-English description, and call it with arguments.
- [ ] I can point at the parameters and the arguments in a piece of code, and explain which is which.
- [ ] I can predict what a call hands back, including `undefined` for a function with no `return`.
- [ ] I can explain the difference between `console.log` and `return`, and say which one `assert.equal` can check.
- [ ] I can explain why changing a parameter does not change the caller's variable.
- [ ] I can write a function with a default parameter, and say exactly when the default is used.
- [ ] I can trace nested calls in a table that shows which function is running and which is paused.
- [ ] I can split a task into small functions with verb-phrase names and have one function call the others.
- [ ] I can write a function expression, copy it into another box, and explain how it differs from a declaration.
- [ ] I can read `is not a function`, `before initialization` and `NaN` from a missing `return`, and find the cause.

## K. Revision

### Recap

A **function** is a named recipe, **defined** once and **called** many times. **Parameters** are the boxes in the definition; the **arguments** in a call fill them by position with **copies**. Each call gets fresh boxes, runs the body, and hands back one value with `return`, which also ends the function; with no `return` the call evaluates to `undefined`. Small functions call each other, and a function is itself a value that can live in a `const` box.

### Rules to remember

- Defining a function runs nothing. Parentheses run it: `name(arguments)`.
- Parameters are in the definition; arguments are in the call. They match by position.
- Arguments are copies. Changing a parameter never changes the caller's variable.
- `return` hands back one value and ends the function. No `return` means `undefined`.
- Calculate and return; print only when printing is the job.
- A default applies only to a missing or `undefined` argument. `0`, `''`, `false` and `null` are real values.
- One job per function, named with a verb (`isEven`, `calculateTax`). One name per function per file.
- A declaration can be called above its line. A function expression cannot.
- `undefined !== 12` or `NaN` from a missing `return`: check each function on the path.

### Self-test

**1.** In `function area(width, height) {...}` called as `area(3, 4)`, which words are parameters and which are arguments?

<details>
<summary>Answer</summary>

`width` and `height` are the parameters: boxes in the definition. `3` and `4` are the arguments: values in the call. `3` goes into `width` and `4` into `height`, by position.

</details>

**2.** What does `const result = showIt(4);` store if `showIt` only prints with `console.log`?

<details>
<summary>Answer</summary>

It stores `undefined`. A function with no `return` evaluates to `undefined` when called. Anything it printed went to the terminal, and the program never got it back.

</details>

**3.** What does this print?

```js
function check(number) {
  if (number > 0) {
    return 'positive';
  }
  return 'not positive';
  console.log('done');
}

console.log(check(5));
console.log(check(-5));
```

<details>
<summary>Answer</summary>

```output
positive
not positive
```

Each call returns before reaching `console.log('done')`, so `done` is never printed. For `5` the first `return` ends the function early. For `-5` the `if` is skipped and the second `return` ends it.

</details>

**4.** Given `function greet(name = 'friend') {...}`, what is `name` for `greet()`, for `greet(undefined)` and for `greet('')`?

<details>
<summary>Answer</summary>

`'friend'`, `'friend'` and `''`. A missing argument and `undefined` both trigger the default. The empty string is a real value, so it is kept.

</details>

**5.** What error does this give, and how do you fix it?

```text
console.log(cube(3));
const cube = function (number) {
  return number * number * number;
};
```

<details>
<summary>Answer</summary>

`ReferenceError: Cannot access 'cube' before initialization`. The `const` box is empty until its line has run. Move the call below the definition, or write `function cube(number) { ... }` as a declaration, which may be called from above.

</details>

**Previous:** [Nested Loops](../08-nested-loops/lesson.md) · **Next:** [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md)
