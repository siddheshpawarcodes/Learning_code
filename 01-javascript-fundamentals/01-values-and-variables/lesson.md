# Values, Literals, Expressions and Variables

> **Phase 1 · Topic 1 of 14 · Level 0 · Estimated time: 8 hours**
> **Prerequisites:** None, this is the first lesson (you only need the skills from [Phase 0](../../00-getting-started/README.md): running a file with `node` and using `console.log`)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every program does the same three things: it **takes in information**, **works on it**, and **shows or stores the result**. This lesson names the three building blocks that make that possible:

- a **value** is one piece of information (the number `19`, the text `'Maya'`, the answer `true`);
- an **expression** is code the computer can work out into a value (`19 * 3` works out to `57`);
- a **variable** is a labelled box that remembers a value so you can use it later.

Here they are inside a tiny program of the kind that sits behind every online shop:

```js
const price = 19;
const quantity = 3;
const orderTotal = price * quantity;
console.log('Order total:', orderTotal);
```

```output
Order total: 57
```

You will meet the same blocks everywhere:

- **In real programs.** A game keeps `score`, `lives` and `isGameOver`. A login form compares what you typed with the saved password and gets `true` or `false`. A weather app turns `21` degrees Celsius into Fahrenheit with an expression.
- **In data structures and algorithms (DSA).** An algorithm is a handful of variables changing in a careful order: `largestSoFar`, `count`, `previous`, `current`, `left`, `right`. Swapping two variables is the core move of sorting, and keeping a `previous` and a `current` value is how Fibonacci numbers are made.
- **In dry runs.** A **trace table** (one column per variable, one row per step) records what every box holds after every line. You will use it in every later topic, and in interviews that ask you to "walk through your code".
- **In reading errors.** `x is not defined` and `Assignment to constant variable.` cause a large share of beginner mistakes. You will learn to read both calmly.

## B. Prerequisites

- You can create a `.js` file and run it with `node file.js` ([Setup and your first program](../../00-getting-started/02-setup-and-first-program.md)).
- You have used `console.log` to print something.
- You know that an error message is information, not a punishment, and that the useful part is at the top ([Debugging and problem-solving habits](../../00-getting-started/03-debugging-and-problem-solving-habits.md)).
- You remember school arithmetic, including "multiplication before addition".

## C. Explanation from zero

### C1. Values: the pieces of information

Think of packing for a trip. Your suitcase holds separate things: the number of days away (`4`), a name tag (`Maya`), and the yes-or-no answer to "Did I pack the charger?". Each is **one piece of information**. A program works with exactly this kind of thing, and we call each piece a **value**. This lesson uses three kinds, which programmers call **types**:

| Type | Plain description | Examples |
|---|---|---|
| **number** | an amount you can calculate with | `42`, `3.5`, `-7`, `0` |
| **string** | text: characters placed inside quotes | `'Maya'`, `"hello there"`, `'7'`, `''` |
| **boolean** | exactly one of two answers | `true`, `false` |

(JavaScript has a few more types; the [next lesson](../02-primitive-data-types/lesson.md) covers them all.)

A value written directly in your code is called a **literal**: you literally typed it. `42` is a number literal, `'Maya'` a string literal, `true` a boolean literal.

The **quotes** matter. They tell JavaScript "everything between these marks is plain text, not an instruction". So `7` and `'7'` are different values: the first is a number you can calculate with, the second is text that happens to contain the character 7.

```js
console.log(7 + 1);
console.log('7' + '1');
```

```output
8
71
```

With numbers `+` adds. With strings `+` **joins** the two pieces of text end to end (called **concatenation**). The quotes decide which job `+` does.

### C2. Seeing a value: `console.log`

A program runs silently inside the computer. To see a value you ask for it with `console.log(...)`, which shows whatever is in the parentheses on its own line. Several things separated by commas print on one line with a space between them, and text prints without its quotes:

```js
console.log('Score:', 10);
console.log('Is it raining?', false);
```

```output
Score: 10
Is it raining? false
```

`console.log` only **shows** a value to a human. It does not store the value and does not hand it back to your program. That matters again in section C9.

### C3. Expressions: code that works out to a value

Think of a pocket calculator. You press `2`, `+`, `3` and the display shows `5`. In JavaScript, code that the computer can work out into **one value** is an **expression**, and working it out is called **evaluating**. We say "`2 + 3` **evaluates to** `5`". A literal is the simplest expression: `42` already is a value.

```text
expression            evaluates to
2 + 3                 5
7 / 2                 3.5
'Hello, ' + 'Maya'    'Hello, Maya'
5 === 5               true
```

The symbols that combine values (`+`, `-`, `*` for multiply, `/` for divide) are **operators**. Division can produce decimals: `7 / 2` is `3.5`. With several operators JavaScript uses school-maths order: **parentheses first, then `*` and `/`, then `+` and `-`**, each from left to right. You can work an expression out by rewriting it one step at a time:

```text
10 - 2 * 3 + 8 / 4
10 -   6   + 8 / 4      (2 * 3 first)
10 -   6   +   2        (8 / 4 next)
     4     +   2        (10 - 6)
           6            (4 + 2)
```

```js
console.log(10 - 2 * 3 + 8 / 4);
console.log(2 + 3 * 4);
console.log((2 + 3) * 4);
```

```output
6
14
20
```

The last two lines use the same numbers and operators, and parentheses change the answer. Whenever the order is not what you want, add parentheses.

One honest warning: computers store some decimals with tiny rounding errors (the famous case is `0.1 + 0.2`). The next lesson explains why. The problems here use only whole numbers, halves (`0.5`) and quarters (`0.25`), which are stored exactly.

### C4. Variables: labelled boxes

Picture the boxes you label when you move house. Each has a **label** outside and holds **one thing** inside. A **variable** is exactly that: a **name** attached to a box in the computer's memory that holds **one value**.

```text
   score
+---------+
|   10    |
+---------+
```

You can do three things with a variable:

1. **Create** it. Programmers call this **declaring**.
2. **Put a value in**, called **assigning**. If the box already held something, the old value is thrown away: a box holds one value at a time.
3. **Look inside**, called **reading**. Wherever the name appears in an expression, the computer replaces it with whatever the box holds at that moment.

```js
let score = 10;
console.log(score);
console.log(score + 5);
console.log(score);
```

```output
10
15
10
```

The word `let` is what creates a box (sections C7 and D1 explain it fully). The expression `score + 5` read the box (10) and gave 15, but the box still holds 10. **Reading never changes a variable; only assigning does.**

And a second big idea: the computer follows your lines **from top to bottom, one at a time**, and knows only what is in the boxes **right now**. It forgets what a box held three lines ago, which is why trace tables are so useful: they record the history the computer forgets.

### C5. Updating a box with its own old value

This line confuses almost every beginner:

```text
score = score + 1;
```

In maths class that would be false. In JavaScript a single `=` is **not** a claim about equality. It is an instruction: **work out the right side, then store the answer in the box on the left.** The right side always goes first:

```text
score = score + 1;
        ^^^^^^^^^   step 1: read score (10), add 1: that is 11
^^^^^               step 2: store 11 in the box named score (the 10 is thrown away)
```

| Line run | Right side worked out | `score` afterwards |
|---|---|---|
| `let score = 10;` | 10 | 10 |
| `score = score + 1;` | 10 + 1 = 11 | 11 |
| `score = score + 1;` | 11 + 1 = 12 | 12 |

The same line run twice gives different results, because each run starts from whatever the box holds at that moment.

### C6. Copying a value

```js
let apples = 5;
const backup = apples;
apples = 99;
console.log('apples:', apples);
console.log('backup:', backup);
```

```output
apples: 99
backup: 5
```

`const backup = apples;` reads the box `apples`, gets `5`, and stores a **copy** in a brand-new box. After that the two boxes are independent, like a photocopy of a note: scribbling on the original does not change the copy.

### C7. `let` and `const`

- **`let`** makes a box whose contents you may replace later.
- **`const`** (short for *constant*) makes a box you fill **once**. Afterwards it is sealed, and trying to put a different value in is an error.

Why want a sealed box? If a value should never change (a tax rate, the seconds in a minute), sealing it means a slip of the keyboard cannot change it: JavaScript stops you and points at the line. And a `const` tells every reader, including future you, "this name means the same thing from here on." The rule used throughout this course:

> Start with `const`. Change it to `let` only when the value really must be replaced later.

### C8. Asking versus storing: `=` and `===`

| Symbol | Name | What it does |
|---|---|---|
| `=` | **assignment** | **stores** the value on the right into the box on the left |
| `===` | **strict equality** | **asks** "are these the same?" and evaluates to `true` or `false` |

Analogy: `=` is putting a label on a jar; `===` is holding two jars side by side and asking whether they hold the same thing. The opposite question is `!==` ("is not the same as").

```js
const secretNumber = 7;
const guess = 7;
const isCorrect = guess === secretNumber;
console.log(isCorrect);
console.log(guess !== secretNumber);
```

```output
true
false
```

Line 3 uses both symbols. The computer first works out the question `guess === secretNumber` (answer `true`), and then `=` stores that answer in `isCorrect`. JavaScript also has a looser `==` with surprising habits that a later lesson explains. Always write three.

### C9. The practice template: a fill-in-the-blank box

Every practice problem starts from a shape like this:

```js
function makeTotal(price, quantity) {
  // TODO: your code goes here
}
```

Functions get their own lesson later ([Functions](../09-functions/lesson.md)). For now treat the shape as a **recipe card with a blank to fill in**:

- **`function makeTotal`** says "this is a reusable recipe called `makeTotal`".
- **`(price, quantity)`** lists the **inputs**. Each name is a labelled box that JavaScript fills in whenever someone uses the recipe. Inside, you read `price` and `quantity` like any variable (and you may assign them new values, as with a `let` box).
- **`{ ... }`** (curly braces) mark where the recipe begins and ends. **The part between the curly braces is where your code goes.** Boxes you create in there live only inside the braces.
- **`return`** hands the finished answer back to whoever asked and ends the recipe. `return total;` means "hand back whatever the box `total` holds".

Using a recipe is called **calling** it. A call is an expression: it evaluates to whatever the recipe returned.

```js
function makeTotal(price, quantity) {
  const total = price * quantity;
  return total;
}

console.log(makeTotal(3, 4));
console.log(makeTotal(3, 4) + 1);
```

```output
12
13
```

**Checking your work.** Put `const assert = require('node:assert/strict');` at the top of your file. It asks Node for a ready-made checking tool and keeps it in a `const` box named `assert`. Then `assert.equal(makeTotal(3, 4), 12);` says "the answer must be exactly `12`". If the values match, **nothing happens** (silence is success). If they differ, the program stops with an `AssertionError` that shows both values.

**`return` is not `console.log`.** `console.log(total)` *shows* a value on the screen. `return total` *hands it back* to the code that called the recipe. In a restaurant, `console.log` is the waiter announcing the dish to the room; `return` is placing the plate in the hands of the person who ordered it. The checks read the plate. A function with no `return` hands back the special value `undefined`.

## D. Syntax and rules

### D1. Declaring and assigning, character by character

```js
let score = 10;
```

1. **`let`** is a **keyword**: a word with a fixed meaning in the language. Here: "create a new box".
2. **`score`** is the **name** (label) you chose.
3. **`=`** stores what is on the right into the box on the left.
4. **`10`** is the value to store. It can be any expression, such as `4 * 3` or `price * quantity`.
5. **`;`** ends the **statement** (one complete instruction), like a full stop. JavaScript can often guess where statements end, but guessing sometimes goes wrong, so this course always writes semicolons.

To replace the contents later, assign **without** `let`: `score = 25;`. The box already exists. `let score;` with no value is allowed and holds the special value `undefined` ("nothing put here yet"). A `const` must get its value on the same line, and it can never be assigned again:

| You write | You get |
|---|---|
| `const taxRate;` | `SyntaxError: Missing initializer in const declaration` |
| `const taxRate = 5;` then `taxRate = 8;` | `TypeError: Assignment to constant variable.` |
| `let total = 5;` then `let total = 6;` | `SyntaxError: Identifier 'total' has already been declared` |

`let` always means "make a brand-new box", so a second `let total` asks for a label that is taken. To change the existing box, assign without `let`: `total = 6;`.

### D2. Where `var` fits

Before 2015 JavaScript had one way to create a variable: **`var`**. You will still see it in old tutorials and code, so you must be able to read it. In this course you will **not write it**, because it hides mistakes. The easiest to see: `var` lets you create the same name twice without a word of complaint.

```js
var greeting = 'Hello';
var greeting = 'Goodbye';
console.log(greeting);
```

```output
Goodbye
```

If that was a typo, nothing warns you and the first value silently vanishes. With `let` or `const` the program stops and names the line. A mistake reported at once is far cheaper than one that quietly gives wrong answers. (`var` also differs in where its box is visible; that belongs to [Scope and arrow functions](../10-scope-and-arrow-functions/lesson.md).) Read `var` when you meet it; write `const` and `let`.

### D3. Naming rules (the language insists)

1. Only **letters, digits, `_` and `$`**. No spaces, no hyphens.
2. Must **not start with a digit**.
3. Must **not be a reserved word** (a word the language already uses: `let`, `const`, `var`, `function`, `return`, `true`, `false`, `class`, `if`, `else`, ...).
4. **Case matters**: `score`, `Score` and `SCORE` are three different boxes.

| Name | Legal? | Why |
|---|---|---|
| `totalPrice`, `price2`, `_count` | yes | letters, digits after the first character, underscore |
| `total price` | no | contains a space |
| `user-name` | no | the hyphen reads as "user minus name" |
| `2ndPlace` | no | starts with a digit |
| `class` | no | reserved word |

The reasons: spaces and hyphens would stop JavaScript telling where a name ends and an operator begins; a leading digit would make `2ndPlace` look like a number; reserved words must keep their meaning. Case-sensitivity is why a capital-letter typo causes `x is not defined`.

### D4. Naming conventions (what programmers expect)

- **camelCase**: `totalPrice`, `firstName`, `numberOfStudents`.
- **Say what the box holds.** `totalPrice` beats `x`, and `x` beats `thing`. A name is tiny documentation.
- **Booleans read like questions**: `isLoggedIn`, `hasDiscount`, `canEdit`.
- **Fixed facts in `UPPER_SNAKE_CASE`**: `const SECONDS_PER_MINUTE = 60;`. A bare `60` buried in a formula is a **magic number**: the reader must guess what it means. A named constant removes the guess.
- **Short names** (`n`, `i`) are fine only for tiny, short-lived, maths-style boxes.

### D5. Writing literals, operators and comments

- **Numbers:** digits, an optional decimal point, an optional leading `-`: `42`, `3.5`, `-7`. No commas, no quotes.
- **Strings:** matching single quotes `'...'` or double quotes `"..."` (this course uses single). To include an apostrophe, wrap the text in the other kind: `"It's ready"`. `''` is the empty string, and `' '` (one space) is a real character, so they are different. Other special characters come in the [strings lesson](../05-strings-and-template-literals/lesson.md).
- **Booleans:** `true` and `false`, lowercase, no quotes. `'true'` is text.
- **Operators:** `+ - * /` and parentheses as in C3. The comparisons `===` and `!==` happen **last**, after the arithmetic on both sides, so `2 + 3 === 5` works out `2 + 3` first and then asks `5 === 5`. Join strings with strings and add numbers with numbers: mixing the two with `+` has a surprise that belongs to the [type conversion lesson](../03-type-conversion-and-coercion/lesson.md). Until then, print numbers with `console.log('label:', number)`.
- **Comments:** anything after `//` is a note for humans that the computer ignores. Good comments explain **why**, not what.

### D6. Reading an error message

When Node cannot run your file it prints an error. This one is trimmed to the useful part:

```text
practice.js:2
console.log(scor);
            ^

ReferenceError: scor is not defined
    at Object.<anonymous> (practice.js:2:13)
```

1. **`practice.js:2`** names the file and the **line number**.
2. The next line shows that line of code, and **`^` marks the spot**.
3. **`ReferenceError: scor is not defined`** is the kind of error and a plain-English message: "you used the name `scor`, but no box has that label".
4. Lines starting with `at` list where the error happened. Beginners can ignore them.

| Message | Meaning | Usual cause |
|---|---|---|
| `ReferenceError: x is not defined` | the name has no box | typo, wrong capital letter, never declared, or missing quotes around text |
| `TypeError: Assignment to constant variable.` | a `const` was changed | the box should have been a `let` |

## E. Code examples

Each example below states the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are collected in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: Showing values and expressions

**Problem in words.** Print one value of each type, then print several expressions to see what each evaluates to.

**Plan.** Print three literals, then expressions that use `+`, `/` and `===`.

```js
console.log(42);
console.log('Maya');
console.log(true);
console.log(2 + 3);
console.log(7 / 2);
console.log('Hello, ' + 'Maya');
console.log(5 === 6);
console.log('7' + '1');
```

**Line by line.**

1. `console.log(42);` prints the number `42`.
2. `console.log('Maya');` prints the string `Maya` (no quotes).
3. `console.log(true);` prints the boolean `true`.
4. `console.log(2 + 3);` works out the expression first, then prints `5`.
5. `console.log(7 / 2);` prints the decimal `3.5`.
6. `console.log('Hello, ' + 'Maya');` joins two strings. The space after the comma belongs to the first string.
7. `console.log(5 === 6);` asks whether 5 and 6 are the same: `false`.
8. `console.log('7' + '1');` joins two pieces of text: `71`.

**Verified output.**

```output
42
Maya
true
5
3.5
Hello, Maya
false
71
```

### Example 2: A receipt built from variables

**Problem in words.** A cafe sells 3 muffins at 4 dollars each. Show their cost, then add a 2-dollar coffee and show the new total.

**Plan.** Keep unchanging facts in `const` boxes, work out the cost, then copy it into a `let` box that will change.

```js
const muffinPrice = 4;
const muffinCount = 3;
const muffinCost = muffinPrice * muffinCount;
console.log('Muffins:', muffinCost);

let totalCost = muffinCost;
totalCost = totalCost + 2;
console.log('Total with coffee:', totalCost);
```

**Line by line.**

1. `const muffinPrice = 4;` creates a sealed box holding 4.
2. `const muffinCount = 3;` creates a sealed box holding 3.
3. `const muffinCost = muffinPrice * muffinCount;` reads both boxes, multiplies, and stores 12 in a new sealed box.
4. `console.log('Muffins:', muffinCost);` prints the label and the number.
5. `let totalCost = muffinCost;` creates a box that **can** change and puts a copy of 12 in it.
6. `totalCost = totalCost + 2;` works out the right side first (12 + 2 = 14), then stores 14. The box `muffinCost` still holds 12.
7. `console.log('Total with coffee:', totalCost);` prints the new total.

**Verified output.**

```output
Muffins: 12
Total with coffee: 14
```

### Example 3: Swapping two boxes

**Problem in words.** `leftCup` holds `'tea'` and `rightCup` holds `'coffee'`. Swap them.

**Plan.** Whichever value you copy first overwrites its target, so park one value in a **spare box** first: (1) save the left value, (2) copy the right value into the left box, (3) put the saved value into the right box. First, the tempting two-line version, which is a bug on purpose:

```js
let leftCup = 'tea';
let rightCup = 'coffee';

leftCup = rightCup;
rightCup = leftCup;

console.log('Left cup:', leftCup);
console.log('Right cup:', rightCup);
```

```output
Left cup: coffee
Right cup: coffee
```

After `leftCup = rightCup;` nothing holds `'tea'` any more, so the second line copies `'coffee'` back. The correct version:

```js
let leftCup = 'tea';
let rightCup = 'coffee';

const spareCup = leftCup;
leftCup = rightCup;
rightCup = spareCup;

console.log('Left cup:', leftCup);
console.log('Right cup:', rightCup);
```

**Line by line.**

1. `let leftCup = 'tea';` and `let rightCup = 'coffee';` create the two boxes.
2. `const spareCup = leftCup;` copies `'tea'` into a new box, so it is safe.
3. `leftCup = rightCup;` overwrites the left box with `'coffee'`. The tea survives in `spareCup`.
4. `rightCup = spareCup;` puts the saved tea into the right box.
5. The two `console.log` lines show the result.

**Verified output.**

```output
Left cup: coffee
Right cup: tea
```

### Example 4: Your first practice template

**Problem in words.** Write `makeTotal(price, quantity)` so that it returns the price multiplied by the quantity, and check it with three tests.

**Plan.** Multiply the inputs into a `const` box, `return` the box, and test a normal case, a zero case and a decimal case.

```js
const assert = require('node:assert/strict');

function makeTotal(price, quantity) {
  const total = price * quantity;
  return total;
}

assert.equal(makeTotal(3, 4), 12);
assert.equal(makeTotal(0, 9), 0);
assert.equal(makeTotal(2.5, 2), 5);
console.log('makeTotal works');
```

**Line by line.**

1. `const assert = require('node:assert/strict');` loads Node's checking tool into a sealed box.
2. `function makeTotal(price, quantity) {` begins the recipe; `price` and `quantity` receive the inputs.
3. `const total = price * quantity;` multiplies the inputs and stores the answer.
4. `return total;` hands the answer back and ends the recipe.
5. `}` closes the recipe.
6. `assert.equal(makeTotal(3, 4), 12);` calls the recipe with 3 and 4 and checks the answer is exactly 12.
7. `assert.equal(makeTotal(0, 9), 0);` is a boundary case: zero times anything is zero.
8. `assert.equal(makeTotal(2.5, 2), 5);` shows that decimals work.
9. `console.log('makeTotal works');` runs only if all three checks passed; a failed check stops the program before this line.

**Verified output.**

```output
makeTotal works
```

## F. Manual dry runs

A **dry run** means running the program by hand, one line at a time, writing down what every box holds. When a program gives a wrong answer, a dry run shows the exact line where your picture and the computer's behaviour part ways.

### Dry run 1: A score keeper

A player starts with 0 points, scores a goal (+10), hits double points (times 2), and takes a penalty (-5).

```js
let score = 0;
score = score + 10;
score = score * 2;
score = score - 5;
console.log('Final score:', score);
```

```output
Final score: 15
```

| Step | Line that runs | Right side worked out | `score` afterwards |
|---|---|---|---|
| 1 | `let score = 0;` | 0 | 0 |
| 2 | `score = score + 10;` | 0 + 10 = 10 | 10 |
| 3 | `score = score * 2;` | 10 * 2 = 20 | 20 |
| 4 | `score = score - 5;` | 20 - 5 = 15 | 15 |
| 5 | `console.log('Final score:', score);` | (reads 15, prints it) | 15 |

Printing in step 5 left `score` alone. Only assignments change a box.

### Dry run 2: Swapping the cups

This traces Example 3. `(none)` means the box does not exist yet.

**With a spare box (correct):**

| Step | Line that runs | `leftCup` | `rightCup` | `spareCup` |
|---|---|---|---|---|
| 1 | `let leftCup = 'tea';` | `'tea'` | (none) | (none) |
| 2 | `let rightCup = 'coffee';` | `'tea'` | `'coffee'` | (none) |
| 3 | `const spareCup = leftCup;` | `'tea'` | `'coffee'` | `'tea'` |
| 4 | `leftCup = rightCup;` | `'coffee'` | `'coffee'` | `'tea'` |
| 5 | `rightCup = spareCup;` | `'coffee'` | `'tea'` | `'tea'` |

**Without a spare box (bug):**

| Step | Line that runs | `leftCup` | `rightCup` |
|---|---|---|---|
| 1 | `let leftCup = 'tea';` | `'tea'` | (none) |
| 2 | `let rightCup = 'coffee';` | `'tea'` | `'coffee'` |
| 3 | `leftCup = rightCup;` | `'coffee'` | `'coffee'` |
| 4 | `rightCup = leftCup;` | `'coffee'` | `'coffee'` |

After step 3 of the second table, `'tea'` appears nowhere. The table makes the loss visible; staring at the code often does not.

### Dry run 3: Calling `makeTotal(3, 4)`

This traces the call from Example 4. A call creates the input boxes, runs the body, and hands back a value.

| Step | What happens | `price` | `quantity` | `total` | Handed back |
|---|---|---|---|---|---|
| 1 | The call starts. `price` and `quantity` are created and filled. | 3 | 4 | (none) | |
| 2 | `const total = price * quantity;` reads 3 and 4, stores 12. | 3 | 4 | 12 | |
| 3 | `return total;` reads 12, hands it back; the recipe ends. | 3 | 4 | 12 | 12 |
| 4 | `assert.equal(12, 12)`: the call has been replaced by its returned value; the two match, so nothing happens. | | | | |

## G. Common mistakes

### Mistake 1: Using a name that has no box

**What you will see:**

```text
practice.js:2
console.log(scor);
            ^

ReferenceError: scor is not defined
```

**Why.** JavaScript looks for a box labelled `scor` and finds none. Causes: a typo; a capital-letter slip (`Score` is not `score`); using the name on a line **before** the line that creates it (`ReferenceError: Cannot access 'total' before initialization`, because lines run top to bottom and the computer does not read ahead); or forgetting quotes around text, so `console.log(Hello)` hunts for a box called `Hello`.

**Fix.** Compare the name in the message, letter by letter, with the name you declared. Move the declaration above its first use. If you meant text, put it in quotes.

### Mistake 2: Changing a `const`

**What you will see:**

```text
practice.js:2
taxRate = 8;
        ^

TypeError: Assignment to constant variable.
```

**Why.** `const taxRate = 5;` sealed the box, and line 2 tried to put a new value in.

**Fix.** Decide what you meant. If the value really changes, declare it with `let`. If it should never change, the error just caught a genuine logic bug.

### Mistake 3: Forgetting `return`, or printing instead

**What you will see** when a check such as `assert.equal(makeTotal(3, 4), 12);` runs:

```text
AssertionError [ERR_ASSERTION]: Expected values to be strictly equal:

undefined !== 12
```

**Why.** The recipe worked out the answer but never handed it back. Printing does not help: `console.log(total)` puts the number on the screen, yet the call still hands back `undefined`.

```js
function makeTotal(price, quantity) {
  const total = price * quantity;
  console.log(total);
}

const handedBack = makeTotal(3, 4);
console.log(handedBack);
```

```output
12
undefined
```

The `12` came from the `console.log` **inside** the function; the `undefined` is what the call actually handed back.

**Fix.** Write `return total;`. When a check reports `undefined !== something`, look for a missing `return` first.

### Mistake 4: Writing `=` when you mean `===`

**What you will see.** No error, just a wrong answer:

```js
function isSame(first, second) {
  return first = second;
}

console.log(isSame(3, 3));
console.log(isSame(3, 8));
```

```output
3
8
```

**Why.** `first = second` is an **assignment**: it stores `second` in `first`, and the whole expression evaluates to the value that was stored. The function returns the second input, not `true` or `false`. A single `=` never asks a question.

**Fix.** Use three equals signs: `return first === second;`.

### Mistake 5: Quotes around a variable name

**What you will see.** The label is printed instead of the contents:

```js
const userName = 'Maya';
console.log('userName');
console.log(userName);
```

```output
userName
Maya
```

**Why.** Quotes turn everything between them into plain text. `'userName'` is just the characters u-s-e-r-N-a-m-e, not "whatever the box holds".

**Fix.** Ask of every piece: should it appear exactly as written (quotes), or is it a box to read (no quotes)? Remove the quotes when you want the contents.

### Mistake 6: Writing an assignment backwards

**What you will see:**

```text
practice.js:2
10 = score;
^^

SyntaxError: Invalid left-hand side in assignment
```

**Why.** `=` stores the value on its **right** into the box on its **left**, and `10` is a value, not a box. In maths `10 = score` and `score = 10` mean the same; in JavaScript only `score = 10;` makes sense.

**Fix.** Put the box on the left.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this program print? Draw one table column per variable before you decide.

```js
let apples = 5;
let oranges = apples;
apples = apples + 3;
oranges = oranges * 2;
console.log(apples, oranges);
```

<details>
<summary>Check your answer</summary>

It prints `8 10`.

| Line that runs | `apples` | `oranges` |
|---|---|---|
| `let apples = 5;` | 5 | (none) |
| `let oranges = apples;` | 5 | 5 (a copy) |
| `apples = apples + 3;` | 8 | 5 |
| `oranges = oranges * 2;` | 8 | 10 |

The boxes started with the same number but became independent the moment the copy was made.

</details>

### Guided exercise 2: Find and fix two bugs

This program should print `Total: 75`. It has two bugs, and each produces an error message from this lesson.

```text
const price = 20;
let quantity = 3;
price = 25;
const total = price * quantity;
console.log('Total:', totl);
```

<details>
<summary>Check your answer</summary>

1. Line 3 changes `price`, which line 1 sealed with `const`: `TypeError: Assignment to constant variable.` The price really changes, so declare it with `let`.
2. Line 5 asks for `totl`, which was never declared: `ReferenceError: totl is not defined`. The box is called `total`.

```js
let price = 20;
let quantity = 3;
price = 25;
const total = price * quantity;
console.log('Total:', total);
```

```output
Total: 75
```

</details>

### Guided exercise 3: Fill in the template

Complete the recipe so that it returns the price after a coupon (a fixed amount of money) is taken off. `priceAfterCoupon(50, 8)` must return `42`. Use a `const` box.

```js
function priceAfterCoupon(price, coupon) {
  // TODO: your code goes here
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function priceAfterCoupon(price, coupon) {
  const finalPrice = price - coupon;
  return finalPrice;
}

assert.equal(priceAfterCoupon(50, 8), 42);
assert.equal(priceAfterCoupon(10, 10), 0);
assert.equal(priceAfterCoupon(9.5, 0.5), 9);
console.log('priceAfterCoupon works');
```

```output
priceAfterCoupon works
```

`price` and `coupon` are already boxes, so subtract them, store the answer under a descriptive name, and `return` it. If your check printed `undefined !== 42`, look for a missing `return`.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin very gently (hand back a number, hand back some text) and grow into small puzzles that combine everything above. Each has three hints, a starter template, and a full solution with a trace table at the end of the file.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a trace table whenever a problem has more than two assignments (**21 to 30**). Plan **31 to 50** on paper before you type, and try each without hints before opening Hint 1. Work in your own file for each problem, test with `assert.equal`, and open a solution only after a passing version or an honest attempt.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can tell number, string and boolean literals apart, and explain why `7` and `'7'` are different values.
- [ ] I can evaluate `10 - 2 * 3 + 8 / 4` by hand, step by step, and say where parentheses would change the answer.
- [ ] I can declare a variable with `const` or `let`, and say which to use and why.
- [ ] I can trace a sequence of assignments in a table, and explain what `score = score + 1;` does, including which side is worked out first.
- [ ] I can swap two variables using a third box, and explain why two lines are not enough.
- [ ] I can say the difference between `=` and `===` in one sentence each.
- [ ] I can read `x is not defined` and `Assignment to constant variable.` and fix the code that caused them.
- [ ] I can fill in a practice template with a `return`, check it with `assert.equal`, and explain why `console.log` is not a `return`.
- [ ] I can choose legal, readable camelCase names, and spot names JavaScript rejects.

## K. Revision

### Recap

A **value** is one piece of information (a number, a string or a boolean), and writing one in code gives a **literal**. An **expression** evaluates to one value; parentheses choose the order. A **variable** is a named box holding one value: create it with `const` (sealed) or `let` (replaceable), store with `=`, read it by writing its name. An assignment works out its right side first, and a copy is independent of the original. `=` stores; `===` asks. Every practice problem is a function template where the part between the curly braces is yours and `return` hands the answer back.

### Rules to remember

- Quotes make text: `7` is a number, `'7'` is a string.
- Reading a variable never changes it. Only assignment does.
- Right side first: `score = score + 1;` reads the old value, then stores the new one.
- Swapping two boxes needs a third.
- Start with `const`; use `let` only when the value must change. Read `var`, do not write it.
- Names: letters, digits, `_`, `$`; no spaces, hyphens or leading digit; case matters. Style: camelCase and descriptive.
- `* /` before `+ -`; parentheses first; comparisons last.
- `console.log` shows; `return` hands back. Check with `assert.equal(actual, expected)`.

### Self-test

**1.** What does `console.log('4' + '5')` print, and why is it not `9`?

<details>
<summary>Answer</summary>

It prints `45`. The quotes make `'4'` and `'5'` strings, and `+` between strings joins them. Only numbers (`4 + 5`, no quotes) are added to give `9`.

</details>

**2.** After `let a = 3; let b = a; a = 10;`, what do `a` and `b` hold?

<details>
<summary>Answer</summary>

`a` holds `10` and `b` holds `3`. `let b = a;` stored a copy of 3 in a separate box, so changing `a` afterwards leaves `b` alone.

</details>

**3.** What happens when this runs, and on which line?

```text
const rate = 2;
rate = 3;
```

<details>
<summary>Answer</summary>

Line 2 stops the program with `TypeError: Assignment to constant variable.` The box `rate` was sealed by `const`. To allow the change, declare it with `let`.

</details>

**4.** What does `describe(4)` hand back, and why?

```js
function describe(x) {
  const y = x * 2;
}
```

<details>
<summary>Answer</summary>

It hands back `undefined`. The function computes `y` but has no `return`. Adding `return y;` would make `describe(4)` return `8`.

</details>

**5.** What does `const same = 5 === 5;` store in `same`, and which symbol asks the question?

<details>
<summary>Answer</summary>

It stores `true`. The `===` symbol asks "is 5 the same as 5?", and the single `=` then stores the answer in the box `same`.

</details>

**Previous:** [Debugging and Problem-Solving Habits](../../00-getting-started/03-debugging-and-problem-solving-habits.md) · **Next:** [Primitive Data Types](../02-primitive-data-types/lesson.md)
