# Scope and Arrow Functions

> **Phase 1 · Topic 10 of 14 · Level 1 · Estimated time: 8 hours**
> **Prerequisites:** [Functions: Parameters, Arguments and Return Values](../09-functions/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

As soon as a program has more than one function, two questions appear:

1. **Who is allowed to see this variable?** Can the name `total` be used here, or only over there? The rules that answer this are called **scope**.
2. **What is the shortest clear way to write a tiny function?** JavaScript has a compact form called an **arrow function**.

Here is a small program that uses both ideas, and a third: a function that **remembers** something between calls. By the end of the lesson you will be able to explain every line.

```js
const makeCounter = () => {
  let count = 0;
  return () => {
    count = count + 1;
    return count;
  };
};

const clicks = makeCounter();
console.log(clicks(), clicks(), clicks());
```

```output
1 2 3
```

Where this shows up:

- **In real programs.** Big programs reuse names such as `total`, `count` and `result` thousands of times. Scope lets every function use them privately. A function with memory (a click counter, a ticket-number generator) is built from the idea you just saw.
- **In data structures and algorithms (DSA).** Loop counters, running totals (`best`, `sum`) and pointers (`left`, `right`) are variables living in scopes, and a classic wrong answer is an inner variable hiding an outer one. **Recursion** works because every call gets its own boxes. **Memoization** (remembering answers already worked out) and iterators (hand out the next value each time) are closures.
- **In interviews.** "What does this print?" questions about `var`, `let`, hoisting and closures in loops are very common.
- **In the next lessons.** From arrays onward you will hand small arrow functions to other functions all the time.

## B. Prerequisites

- You can write and call a function with parameters and a `return`, including a function expression stored in a `const` ([Functions](../09-functions/lesson.md)).
- You can declare variables with `const` and `let` ([Values and variables](../01-values-and-variables/lesson.md)).
- You can read an `if` block and a `for` loop ([Conditionals](../06-conditionals/lesson.md), [Loops](../07-loops/lesson.md)).
- You have met `typeof` ([Primitive data types](../02-primitive-data-types/lesson.md)). Here it is a **safe visibility test**: `typeof someName` answers `'undefined'` for a name that does not exist, instead of crashing.

## C. Explanation from zero

### C1. The problem: many names, one program

Picture a school. Every classroom has its own whiteboard, and every teacher writes `total = 12` on it. Each room has its own board, so one teacher's `total` never collides with another's. The hallway has a notice board with school-wide facts (`TAX_RATE = 0.25`) that every room can read. Two rules of sight make this work: from inside a classroom you can look **out** at the hallway board, but you can never look **into** another classroom.

Programs work the same way. The region of code where a name can be used is its **scope**. A variable made inside a function is **local** to it. A variable made outside every function, at the top of the file, is **global**.

### C2. Three kinds of scope

- **Global scope:** the top level of your file, visible everywhere in it. (In Node every file gets its own private top level, so "global" means "global to this file", which is the picture you need.)
- **Function scope:** the parameters and variables declared inside a function's braces. The function builds these boxes **each time it is called** and throws them away when it returns.
- **Block scope:** any pair of curly braces `{ }`, such as the body of an `if`, `else`, `for` or `while`. A `let` or `const` made inside exists only inside. A loop's own counter (`for (let i = 0; ...)`) belongs to the loop.

Scopes sit inside one another like nested boxes:

```text
+-- global scope: the top level of the file ----------------------------+
|  const TAX_RATE = 0.25;                                               |
|                                                                       |
|  +-- function scope: receiptTotal ---------------------------+        |
|  |  price, quantity, subtotal, discount, taxable             |        |
|  |                                                           |        |
|  |  +-- block scope: the braces of the if ------------+      |        |
|  |  |  const bulkDiscount = 5;                        |      |        |
|  |  +-------------------------------------------------+      |        |
|  +-----------------------------------------------------------+        |
+-----------------------------------------------------------------------+
```

A block variable cannot be used once the block has ended:

```js
const orderSize = 5;
if (orderSize > 3) {
  const bulkNote = 'bulk order';
  console.log(bulkNote);
}
console.log(typeof bulkNote);
```

```output
bulk order
undefined
```

After the closing brace the box is gone, so `typeof bulkNote` answers `'undefined'`. (Reading `bulkNote` itself there would stop the program with `ReferenceError: bulkNote is not defined`.)

### C3. The lookup rule: look outward, never inward

When your code uses a name, JavaScript searches for a box with that label. It starts in the **current** scope, then moves to the scope around it, then the next, until it reaches the global scope. **The first match wins.** If nothing matches anywhere, you get `ReferenceError: <name> is not defined`. This ladder of scopes is called the **scope chain**.

```text
code inside the if block uses:   bulkDiscount  -> found in the block, stop
                                 taxable       -> not in the block -> found in the function, stop
                                 TAX_RATE      -> not in the block -> not in the function -> found in global, stop
                                 banana        -> not in block, function or global -> ReferenceError
```

The search only goes **outward**. Global code cannot see function locals, and one function cannot see another function's locals.

### C4. Shadowing: the same name in two rooms

What if an inner scope declares a name that also exists outside? The inner declaration makes a **different box** that **hides** the outer one while you are in that scope. This is **shadowing**. Think of two people called Sam: in your classroom, "Sam" means the one sitting next to you, even though another Sam lives down the hall. Changing the inner Sam never touches the outer one (Example 2).

Shadowing is legal, but shadowing **by accident** means you change a box you did not intend to, and the outer one silently stays as it was (Mistake 3). Prefer different names.

### C5. Local boxes live and die with each call

Every call to a function builds a brand-new set of local boxes and throws them away when the function returns. Two calls never share locals:

```js
function addOneToLocal() {
  let count = 0;
  count = count + 1;
  return count;
}

console.log(addOneToLocal());
console.log(addOneToLocal());
```

```output
1
1
```

The second call does **not** print 2. `count` was destroyed after the first call, and the second call built a fresh one that started at 0. Keep this in mind: it is exactly what closures (C8) change.

### C6. `let` and `const` versus `var`

The first lesson said `var` exists but you should not write it. Now we can say why. `let` and `const` follow **block** scope: every pair of braces is a new room. **`var` ignores blocks.** It respects only **function** scope, so a `var` made inside an `if` or a `for` is visible throughout the whole function, even after the block ends. That leaks names to places you never intended, and `var` also lets you declare one name twice in a scope without complaint. Example 2 shows the difference. In this course you read `var`, and you write `const` and `let`.

### C7. Hoisting and the temporal dead zone

JavaScript reads through a scope **before** running it and registers every name declared there. Programmers call this **hoisting**. Think of a play: before the show, the stage manager writes a cast list with every character's name, but a character cannot walk on stage until the entrance cue arrives. What differs is the state of each name before its cue:

| Kind of name | Before its line runs | Using it early |
|---|---|---|
| **function declaration** (`function welcome() {...}`) | already fully ready | works, so you may call it above its definition |
| **`var`** | exists, holding the empty value `undefined` | gives `undefined` (or `TypeError: x is not a function` if you call it) |
| **`let`, `const`** (an arrow function stored in a `const` counts) | the name is reserved but **locked** | `ReferenceError: Cannot access 'x' before initialization` |

The locked period, from the start of the scope until the declaring line runs, is the **temporal dead zone** ("temporal" means about time). It protects you: using a value before it exists is almost always a bug, and `let` and `const` stop you at once, while `var` lets `undefined` flow quietly onward.

Two details. The lock is about **time**, not position in the file: a function written above a `const` may use it, as long as the call happens after the `const` line has run. And the lock holds even when an outer variable of the same name exists, because the inner name is already reserved (Example 3).

### C8. Closures: a function that remembers

Section C5 said locals are destroyed when a function returns. Yet this works, and it is the most useful idea in the lesson. Read it slowly:

```js
function makeCounter() {
  let count = 0;
  function addOne() {
    count = count + 1;
    return count;
  }
  return addOne;
}
```

1. `makeCounter` is called and builds its room with one box, `count`, holding `0`.
2. Inside, it **creates** a function called `addOne`. That function was written inside the room, so it can see `count` through the scope chain.
3. `return addOne;` hands back the function itself. There are **no parentheses**: `addOne()` would run it, while `addOne` is the function as a value.
4. `makeCounter` finishes. Normally its room would be thrown away. But `addOne` still needs `count`, so the function carries a link to that box, like a **backpack** packed in the room where it was made. The box survives for as long as the function does.
5. Each time you call the returned function, it reads `count` from its backpack, adds 1, stores the answer back in **the same box** and returns it.

A function that remembers the variables around where it was created is called a **closure** (it "closes over" those variables). Three facts to hold on to:

- It remembers the **box**, not a snapshot of the value. It always sees the latest contents.
- Every call to `makeCounter` builds a **new room** with a new `count`, so two counters never interfere (Example 4).
- The box is **private**. Outside code cannot reach `count` at all. Only the returned function can change it.

One famous trap involves loops. Each pass of `for (let i = ...)` gets its **own** `i` box, but `for (var i = ...)` has just **one** box for every pass. Each pass stores a function that returns the loop's counter. The variable keeps the one made on the last pass, so after the loop we can ask it:

```js
let showLastVar;
for (var v = 0; v < 3; v = v + 1) {
  showLastVar = function () { return v; };
}

let showLastLet;
for (let i = 0; i < 3; i = i + 1) {
  showLastLet = function () { return i; };
}

console.log(showLastVar(), showLastLet());
```

```output
3 2
```

With `var`, every function shares one `v`, and by the time you ask, the loop has pushed it to 3. With `let`, the last function remembers its own box, which held 2 (Dry run 3 draws it).

### C9. Arrow functions: a shorter way to write a function

An **arrow function** is a compact function expression. Start from one you know and shorten it in steps:

```text
const add = function (a, b) { return a + b; };    function expression
const add = (a, b) => { return a + b; };         1. drop the word function, put => after the parameters
const add = (a, b) => a + b;                      2. one expression? drop the braces and the word return
```

In step 2 the value of the expression is handed back automatically. This is called an **implicit return** ("implicit" means not spelled out). Read `=>` as "goes to" or "gives": `(a, b) => a + b` is "a and b give a plus b".

Two more shortcuts: with **exactly one** parameter you may drop the parentheses (`n => n * 2`), and with **no** parameters you must write empty ones (`() => 10`). This course keeps the parentheses even for one parameter, but you will see the bare form everywhere online; both mean the same.

An arrow can return another arrow. `(amount) => (number) => number + amount` reads left to right: "a function that takes `amount` and gives back a function that takes `number`". The inner arrow is a closure that remembers `amount`.

### C10. Arrow or declaration?

A simple split that experienced programmers follow:

- **Function declaration** for the main, named functions of a file. They are hoisted (callable from anywhere in their scope), they show their name in error messages, and `function totalPrice(...)` reads like a headline.
- **Arrow function** for short one-expression helpers, for functions returned from other functions (closures), and, from the next lesson on, for small functions you hand to others. An arrow stored in a `const` is **not** usable before its line runs (C7).

Arrow functions also treat the special word `this` differently from declarations. You will meet `this` along with objects; nothing here depends on it.

## D. Syntax and rules

### D1. Arrow syntax, form by form

| You write | Same function as a declaration | Notes |
|---|---|---|
| `() => 10` | `function () { return 10; }` | zero parameters: `()` required |
| `(n) => n * 2` | `function (n) { return n * 2; }` | one parameter |
| `n => n * 2` | the same | bare form: legal only for exactly one plain parameter |
| `(a, b) => a + b` | `function (a, b) { return a + b; }` | two or more: parentheses required |
| `(a, b) => { const sum = a + b; return sum; }` | the same shape | **braces mean a body: write `return`** |
| `(a, b = 1) => a * b` | `function (a, b = 1) {...}` | defaults work as before |

### D2. Rules and their reasons

1. **Declaring a name twice with `let` or `const` in the same scope is an error.** In a *nested* scope it is legal, and it shadows. Reason: two boxes with one label in one room would be ambiguous.
2. **An arrow with braces needs `return`.** Without braces the expression's value is returned for you. Reason: braces open a body that may hold many statements, so JavaScript cannot guess which value you meant. A body without `return` hands back `undefined`.
3. **Assigning to a name that was never declared** (`total = 5;` with no `let`) silently creates an accidental **global** variable in ordinary Node files. Always declare.
4. **Declare a variable in the smallest scope that still works, above its first use.** A small scope limits how far a mistake can spread. If you need a value after a block, declare it *outside* the block and assign inside.

### D3. The error messages of this topic

| Message | Meaning | Usual cause and fix |
|---|---|---|
| `ReferenceError: x is not defined` | no box called `x` is visible here | used a block or function local from outside, or a typo. Declare it in an outer scope, or pass it in |
| `ReferenceError: Cannot access 'x' before initialization` | the box exists but is locked (temporal dead zone) | used a `let`, `const` or arrow-in-`const` above its line. Move the declaration up |
| `TypeError: x is not a function` | `x` holds something that is not a function | calling a `var` function expression before it is assigned (it is `undefined`), or a typo |
| `TypeError: Assignment to constant variable.` | a `const` was replaced | use `let` if the value must change |

## E. Code examples

Each example below states the problem, the plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: A receipt and the scope chain

**Problem in words.** A shop adds 25% tax to an order and takes 5 off orders of three or more items. Return the total, then check which names are visible outside.

**Plan.** Keep the tax rate global. Inside the function compute the subtotal, start `discount` at 0, and change it inside an `if` block. Then add tax.

```js
const TAX_RATE = 0.25;

function receiptTotal(price, quantity) {
  const subtotal = price * quantity;
  let discount = 0;
  if (quantity >= 3) {
    const bulkDiscount = 5;
    discount = bulkDiscount;
  }
  const taxable = subtotal - discount;
  return taxable + taxable * TAX_RATE;
}

console.log('2 items:', receiptTotal(10, 2));
console.log('4 items:', receiptTotal(10, 4));
console.log(typeof subtotal, typeof bulkDiscount, typeof TAX_RATE);
```

```output
2 items: 25
4 items: 43.75
undefined undefined number
```

**Line by line.**

1. `const TAX_RATE = 0.25;` is global: any function in the file can read it.
2. `function receiptTotal(price, quantity) {` opens function scope; `price`, `quantity` and `subtotal` are local to it.
3. `let discount = 0;` is declared **outside** the `if` on purpose, because it is needed after the block.
4. `if (quantity >= 3) {` opens a block scope, and `const bulkDiscount = 5;` exists only inside those braces.
5. `discount = bulkDiscount;` finds `bulkDiscount` in the block and `discount` by looking outward into the function. There is no `let`, so it changes the existing outer box.
6. `return taxable + taxable * TAX_RATE;` finds `TAX_RATE` by looking outward to the global scope.
7. The last line asks from the top level: `subtotal` and `bulkDiscount` are invisible, `TAX_RATE` is a number.

### Example 2: Shadowing, and `var` against `let`

**Problem in words.** Show that an inner variable with an outer variable's name leaves the outer one alone, and that `var` leaks out of a loop while `let` does not.

**Plan.** Declare the same name inside a function. Then write one loop with `var` and one with `let` and look at what survives.

```js
const label = 'outer';

function showLabel() {
  const label = 'inner';
  return label;
}

console.log(showLabel());
console.log(label);
```

```output
inner
outer
```

```js
function countWithVar() {
  for (var step = 0; step < 3; step = step + 1) {
    var doubled = step * 2;
  }
  return step + doubled;
}

function countWithLet() {
  for (let step = 0; step < 3; step = step + 1) {
    const doubled = step * 2;
  }
  return typeof step + ' ' + typeof doubled;
}

console.log(countWithVar());
console.log(countWithLet());
```

```output
7
undefined undefined
```

**Line by line.**

1. `showLabel` declares its own `label`, a different box that hides the global one inside the function. `return label;` finds the inner box first: `'inner'`. The top-level `console.log(label)` sees only the global box: `'outer'`.
2. In `countWithVar`, `var step` and `var doubled` belong to the **function**, not to the loop. After the loop `step` is 3 (the loop stops when `3 < 3` is false) and `doubled` is 4 (from the last pass, step 2). `3 + 4` is `7`.
3. In `countWithLet`, `step` belongs to the loop and `doubled` to the loop body. After the loop neither exists, so both `typeof` checks answer `'undefined'`, and `+` joins the two answers with a space.

### Example 3: Hoisting and the temporal dead zone

**Problem in words.** Call a function above its definition, read a `var` before it is filled, and see what a `const` does.

**Plan.** Run the working cases first, then look at the failing ones (shown as text because they stop the program).

```js
console.log(welcome('Maya'));
console.log(oldStyle);
var oldStyle = 'filled';
console.log(oldStyle);

function welcome(name) {
  return 'Welcome, ' + name + '!';
}
```

```output
Welcome, Maya!
undefined
filled
```

**Line by line.**

1. `welcome('Maya')` runs before the line that defines `welcome`: a function declaration is fully ready from the start of its scope.
2. `console.log(oldStyle);` prints `undefined`: the `var` box exists but nothing has been stored yet. `var oldStyle = 'filled';` then stores the value, and the next line prints it.

Now the locked boxes. Each fragment below stops the program, so the error is shown after the code:

```text
console.log(price);
const price = 20;

ReferenceError: Cannot access 'price' before initialization
```

```text
const level = 'outer';
{
  console.log(level);
  const level = 'inner';
}

ReferenceError: Cannot access 'level' before initialization
```

```text
shout('hi');
var shout = function (text) { return text + '!'; };

TypeError: shout is not a function
```

In the second fragment the block's own `level` is reserved from the moment the block starts, so the line above it cannot fall back to the outer `level`. The third fails differently: a `var` holds `undefined` until its line runs, and `undefined` is not a function.

### Example 4: A counter factory

**Problem in words.** Build a function that hands out independent counters. Each counter remembers its own count, and nobody else can touch it.

**Plan.** `makeCounter` creates `count` and an inner function that updates it, and returns the inner function. Make two counters and call them in a mixed order.

```js
function makeCounter() {
  let count = 0;
  function addOne() {
    count = count + 1;
    return count;
  }
  return addOne;
}

const firstCounter = makeCounter();
const secondCounter = makeCounter();
console.log('first:', firstCounter());
console.log('first:', firstCounter());
console.log('first:', firstCounter());
console.log('second:', secondCounter());
console.log('first:', firstCounter());
console.log(typeof count);
```

```output
first: 1
first: 2
first: 3
second: 1
first: 4
undefined
```

**Line by line.**

1. `let count = 0;` is the private box. It is a `let` because the number will change.
2. `function addOne() {...}` adds 1 to `count` and returns the new count. `return addOne;` hands the function back without calling it.
3. `const firstCounter = makeCounter();` builds one room with one `count`. `const secondCounter = makeCounter();` builds a second room with its own `count`.
4. The five `console.log` lines call the returned functions. Each updates its own box, so `second` is 1 even though `first` has reached 3.
5. `typeof count` at the top level is `'undefined'`: the box is private.

### Example 5: Arrow functions, step by step

**Problem in words.** Write the same job as a function expression and as arrows, see what a missing `return` does, and build a function that returns a function.

**Plan.** Shorten one addition function stage by stage, then show a bug and a closure.

```js
const addWithExpression = function (a, b) { return a + b; };
const addWithBlock = (a, b) => { return a + b; };
const addShort = (a, b) => a + b;
const doubleIt = (n) => n * 2;
const doubleBare = n => n * 2;
const getTen = () => 10;

console.log(addWithExpression(2, 3), addWithBlock(2, 3), addShort(2, 3));
console.log(doubleIt(4), doubleBare(4), getTen());

const forgotReturn = (n) => { n * 2; };
console.log(forgotReturn(4));

const makeAdder = (amount) => (number) => number + amount;
const addFive = makeAdder(5);
console.log(addFive(3), makeAdder(10)(1));
```

```output
5 5 5
8 8 10
undefined
8 11
```

**Line by line.**

1. `addWithExpression` is the function expression you know. `addWithBlock` drops the word `function` and adds `=>`. `addShort` also drops the braces and the `return`. All three give `5`.
2. `doubleIt` has one parameter, `doubleBare` leaves the parentheses off, and `getTen` takes nothing, so its parentheses are empty.
3. `forgotReturn` has **braces**, so `n * 2;` is a statement whose answer is discarded, and the function returns `undefined`.
4. `makeAdder` is an arrow that returns an arrow. `makeAdder(5)` returns a function that remembers `amount = 5`; `addFive(3)` is `3 + 5`. `makeAdder(10)(1)` calls twice in a row: the first call gives the function, the second applies it to `1`.

## F. Manual dry runs

### Dry run 1: The boxes while `receiptTotal(10, 4)` runs

This traces Example 1. `(none)` means the box does not exist yet; `gone` means it was thrown away.

| Step | Line that runs | `subtotal` | `discount` | `bulkDiscount` | `taxable` |
|---|---|---|---|---|---|
| 1 | call with `price` = 10, `quantity` = 4 | (none) | (none) | (none) | (none) |
| 2 | `const subtotal = price * quantity;` | 40 | (none) | (none) | (none) |
| 3 | `let discount = 0;` | 40 | 0 | (none) | (none) |
| 4 | `if (quantity >= 3) {` is true, enter the block | 40 | 0 | (none) | (none) |
| 5 | `const bulkDiscount = 5;` | 40 | 0 | 5 | (none) |
| 6 | `discount = bulkDiscount;` changes the **function's** box | 40 | 5 | 5 | (none) |
| 7 | `}` the block ends | 40 | 5 | gone | (none) |
| 8 | `const taxable = subtotal - discount;` | 40 | 5 | gone | 35 |
| 9 | `return taxable + taxable * TAX_RATE;` finds `TAX_RATE` (0.25) globally: 35 + 8.75 | 40 | 5 | gone | 35 |

The function returns `43.75`. At step 7 the block's box disappears, but its work on `discount` stays, because `discount` was never the block's.

### Dry run 2: Two counters, one factory

This traces the five calls in Example 4. Each counter owns one `count`.

| Step | Line that runs | `count` of `firstCounter` | `count` of `secondCounter` | Handed back |
|---|---|---|---|---|
| 1 | `const firstCounter = makeCounter();` | 0 | (none) | the function `addOne` |
| 2 | `const secondCounter = makeCounter();` | 0 | 0 | a second `addOne` |
| 3 | `firstCounter()` | 1 | 0 | 1 |
| 4 | `firstCounter()` | 2 | 0 | 2 |
| 5 | `firstCounter()` | 3 | 0 | 3 |
| 6 | `secondCounter()` | 3 | 1 | 1 |
| 7 | `firstCounter()` | 4 | 1 | 4 |

The factory's own room is gone after steps 1 and 2; each `count` survives only because its returned function holds a link to it.

### Dry run 3: The loop and the remembered box

This traces the code in C8 (`3 2`). A pass of the loop that runs its body is one row.

| Pass | `let` loop: this pass's own `i` | `showLastLet` remembers | `var` loop: the one shared `v` | `showLastVar` remembers |
|---|---|---|---|---|
| 1 | box A holds 0 | box A | 0 | the shared box |
| 2 | box B holds 1 | box B | 1 | the shared box |
| 3 | box C holds 2 | box C | 2 | the shared box |
| after the loop | A = 0, B = 1, C = 2 | box C, so it returns 2 | 3 (the last update made it 3) | the shared box, so it returns 3 |

## G. Common mistakes

### Mistake 1: Using a block variable after the block

**What you will see:**

```text
ReferenceError: message is not defined
```

```text
if (isMember) {
  const message = 'Welcome back';
}
console.log(message);
```

**Why.** `const message` belongs to the braces of the `if`. After the closing brace the box is gone, and the lookup finds nothing.

**Fix.** Declare the variable where all the code that needs it can see it, then assign inside the block:

```js
const isMember = true;
let message = 'Welcome';
if (isMember) {
  message = 'Welcome back';
}
console.log(message);
```

```output
Welcome back
```

### Mistake 2: Reading another function's local

**What you will see:** `ReferenceError: subtotal is not defined`, from a function that uses a `subtotal` created inside a different function.

**Why.** Rooms cannot look into each other. A local exists only while its own function runs.

**Fix.** Hand the value across on purpose: return it from the first function and pass it into the second as an argument.

### Mistake 3: Shadowing by accident

**What you will see.** No error, only a wrong answer:

```js
function memberPrice(basePrice, isMember) {
  let price = basePrice;
  if (isMember) {
    let price = basePrice - 5;
  }
  return price;
}

console.log(memberPrice(20, true));
```

```output
20
```

**Why.** The `let` inside the `if` made a **new** `price` that hides the outer one. The new box got 15 and vanished at the closing brace, while the outer `price` stayed at 20.

**Fix.** Drop the word `let` inside the block, so the line assigns to the existing box: `price = basePrice - 5;`. The answer becomes 15.

### Mistake 4: Using a `let`, `const` or arrow before its line

**What you will see:**

```text
ReferenceError: Cannot access 'triple' before initialization
```

**Why.** `const triple = (n) => n * 3;` is a `const`, so the name is locked until that line has run (C7). A call above it is too early.

**Fix.** Move the definition above the first call. If you want freedom of order, write `triple` as a function declaration, which is hoisted.

### Mistake 5: An arrow with braces but no `return`

**What you will see:** the arrow hands back `undefined`, so a check such as `assert.equal(doubleIt(4), 8)` reports `undefined !== 8`:

```js
const doubleIt = (n) => { n * 2 };
console.log(doubleIt(4));
```

```output
undefined
```

**Why.** Braces open a body. The expression `n * 2` is worked out and thrown away, because nothing returns it.

**Fix.** Either write `return n * 2;` inside the braces, or remove the braces and use the implicit return: `(n) => n * 2`.

### Mistake 6: Forgetting `let` or `const`

**What you will see.** Nothing, which is the danger:

```js
function addToTally() {
  leakedTotal = 10;
}

addToTally();
console.log(typeof leakedTotal);
```

```output
number
```

**Why.** With no `let` or `const`, the assignment creates a **global** variable that every other function can now see and change. If the file starts with `'use strict';`, JavaScript refuses and reports `ReferenceError: leakedTotal is not defined`.

**Fix.** Declare it: `let leakedTotal = 10;`. Now `typeof leakedTotal` outside the function is `'undefined'`.

### Mistake 7: Putting the private box in the wrong room

**What you will see.** A "counter" that never counts past 1:

```js
function makeBrokenCounter() {
  return function () {
    let count = 0;
    count = count + 1;
    return count;
  };
}

const broken = makeBrokenCounter();
console.log(broken(), broken(), broken());
```

```output
1 1 1
```

**Why.** `let count = 0;` sits inside the **returned** function, so every call builds a fresh `count` (C5). The memory must live in the **outer** function, which runs once.

**Fix.** Move `let count = 0;` above the `return`, into `makeBrokenCounter` itself.

## H. Guided exercises

Try each on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Write down which `level` each line sees.

```js
const level = 1;

function outer() {
  const level = 2;
  function inner() {
    return level + 10;
  }
  return inner() + level;
}

console.log(outer(), level);
```

<details>
<summary>Check your answer</summary>

It prints `14 1`.

- `inner` has no `level` of its own, so it looks outward and finds `outer`'s `level` (2), not the global one. It returns `2 + 10 = 12`.
- `outer` returns `inner() + level`, which is `12 + 2 = 14` (again its own `level`).
- The top-level `console.log` sees only the global `level`, which is 1.

</details>

### Guided exercise 2: Shorten the functions

Rewrite each function as an arrow function with an implicit return, stored in a `const` of the same name.

```js
function tripleThenAdd(number, extra) {
  return number * 3 + extra;
}

function isAdult(age) {
  return age >= 18;
}

function getAnswer() {
  return 42;
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

const tripleThenAdd = (number, extra) => number * 3 + extra;
const isAdult = (age) => age >= 18;
const getAnswer = () => 42;

assert.equal(tripleThenAdd(4, 1), 13);
assert.equal(isAdult(18), true);
assert.equal(getAnswer(), 42);
console.log('arrow versions work');
```

```output
arrow versions work
```

Each body was a single `return` of one expression, so the braces and the word `return` can go. The zero-parameter function keeps empty parentheses.

</details>

### Guided exercise 3: Write a closure

Write `makeMultiplier(factor)`. It returns a function that takes a `number` and returns `number * factor`. After `const triple = makeMultiplier(3);`, `triple(4)` must be `12`.

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function makeMultiplier(factor) {
  return function (number) {
    return number * factor;
  };
}

const triple = makeMultiplier(3);
const half = makeMultiplier(0.5);
assert.equal(triple(4), 12);
assert.equal(half(10), 5);
assert.equal(triple(0), 0);
console.log('makeMultiplier works');
```

```output
makeMultiplier works
```

`factor` is a parameter, so it is a local box of `makeMultiplier`. The returned function uses it, so the box survives, and `triple` and `half` each carry their own `factor`. The one-line arrow form is `(factor) => (number) => number * factor`.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with reading outer names and writing your first arrow functions, and grow into closures that keep running totals, small state machines and a three-bug repair job.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a box diagram for every problem that creates a function inside a function (**21 to 30**). Plan **31 to 50** on paper first, and try each without hints before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can name the three kinds of scope and say which braces create each one.
- [ ] I can say which names a line of code can see by following the scope chain outward.
- [ ] I can predict the output of code with shadowed names and explain why the outer variable is unchanged.
- [ ] I can say why `var` leaks out of an `if` or a `for` and `let` does not.
- [ ] I can predict what happens when a function declaration, a `var` and a `const` are used before their lines, and name the error for the `const`.
- [ ] I can write a function that returns a function, and say where the remembered variable lives and why two instances do not interfere.
- [ ] I can convert a one-expression function declaration into an arrow function, with and without parameters.
- [ ] I can spot an arrow function with braces and no `return`, and fix it.
- [ ] I can choose between an arrow function and a declaration and give a reason.

## K. Revision

### Recap

**Scope** decides where a name can be used: the top of the file is global, each function has its own scope, and each pair of braces is a block scope for `let` and `const`. Lookups go outward along the **scope chain**, and an inner name can **shadow** an outer one. **Hoisting** registers names early: function declarations are fully ready, `var` starts as `undefined`, and `let` and `const` are locked until their line runs. A **closure** is a function that remembers the boxes around where it was created. **Arrow functions** are short function expressions with an implicit return when the body is one expression.

### Rules to remember

- Names are found by looking outward: block, then function, then global. Never inward.
- An inner declaration with the same name makes a **new** box (shadowing) and leaves the outer one untouched.
- Use `const` and `let`. Read `var`, do not write it. A variable needed after a block is declared outside it.
- `const`, `let` and arrows stored in a `const` must be defined before they run. Function declarations may be called early.
- A closure remembers the box, not a copy. Its private box belongs in the outer function, not inside the returned one.
- An arrow with braces needs `return`. Without braces it returns its expression.
- Never assign to a name you did not declare.

### Self-test

**1.** A `const` is declared inside the braces of an `if`. Where can it be used?

<details>
<summary>Answer</summary>

Only inside those braces. After the closing brace the name does not exist. If the value is needed afterwards, declare a `let` outside the block and assign to it inside.

</details>

**2.** What does this print, and why?

```js
const a = 1;
function change() {
  const a = 2;
  return a;
}
console.log(change(), a);
```

<details>
<summary>Answer</summary>

It prints `2 1`. The `a` inside the function is a different box that shadows the global one; the global `a` is never touched.

</details>

**3.** Why does this stop the program, and with which error?

```js
console.log(price);
const price = 20;
```

<details>
<summary>Answer</summary>

`ReferenceError: Cannot access 'price' before initialization`. A `const` name is locked (the temporal dead zone) until its declaration line runs. Moving the `console.log` below the `const` line fixes it.

</details>

**4.** Rewrite `function add(a, b) { return a + b; }` as an arrow function with an implicit return.

<details>
<summary>Answer</summary>

`const add = (a, b) => a + b;` The body is one expression, so braces and `return` are dropped. Two parameters need parentheses.

</details>

**5.** With the `makeCounter` from Example 4, after `const a = makeCounter(); const b = makeCounter();` and the calls `a(); a(); b();`, what do the next `a()` and `b()` return?

<details>
<summary>Answer</summary>

`a()` returns `3` and `b()` returns `2`. Each call to `makeCounter` built its own `count`; `a` had been called twice and `b` once, so each continues from its own box.

</details>

**Previous:** [Functions: Parameters, Arguments and Return Values](../09-functions/lesson.md) · **Next:** [Arrays and Array Operations](../11-arrays-basics/lesson.md)
