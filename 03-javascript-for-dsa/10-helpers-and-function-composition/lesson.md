# Reusable Helpers and Function Composition

> **Phase 3 · Topic 10 of 12 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md), which builds on [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md) and [Functions](../../01-javascript-fundamentals/09-functions/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A large program is not one giant recipe. It is many small, named recipes that call each other. A small recipe with one clear job that other code can reuse is called a **helper**. Once you can write helpers, and hand one function to another function, three lines can do the work of thirty:

```js
const prices = [20, 5, 12, 40];
const expensive = prices.filter((price) => price > 10);
const total = expensive.reduce((running, price) => running + price, 0);
console.log(total);
```

```output
72
```

That snippet uses a function passed as a value (`(price) => price > 10`), a method that calls it for you (`filter`), and a running total that boils a list down to one number (`reduce`). By the end of this lesson you will understand each of these well enough to write `filter` and `reduce` yourself.

- **In real programs.** A shop filters products, maps them to prices and reduces them to a bill. A game builds a score keeper for each player. Both are built from helpers, callbacks and small factories.
- **In data structures and algorithms (DSA).** Sorting needs `swap`. Number problems need `isPrime`, `range` and `sum`. Batch processing needs `chunk`. A comparator given to `sort` is a callback. Counting and grouping are `reduce` jobs. Counters, iterators and caches are closures. Recursion, the next topic, is much calmer once calling a function from a function feels ordinary.
- **In interviews.** "Implement `map`, `filter` and `reduce`", "write `compose` or `pipe`" and "write a counter" are classic questions, all covered here.

## B. Prerequisites

- You can write a function with parameters, a default parameter and a `return` ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- You know that a function remembers the boxes around where it was created (a **closure**), and you can write an arrow function ([Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- You can loop over arrays, use `push` and `slice`, and have met `map` and `filter` callbacks ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- You can use an object as a lookup table by key ([Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md)).
- You know that an array handed to a function is shared, not copied, and that spread makes a shallow copy ([References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md)).

## C. Explanation from zero

### C1. Helpers: one tool, one job

Picture the drawer of kitchen tools. A peeler peels, a whisk whisks, a timer times. Each tool does one job, the name says which job, and any recipe can use it. A **helper** is the same thing in code: a small function with **one job**, named after that job, that the rest of the program can reuse.

Why bother? Without a helper you paste the same four lines into five places, and a bug then needs five fixes. With one, you write the idea once, test it once, and give it a name that reads like English: `clamp(volume, 0, 100)` says more than the `if` statements inside it. Four habits make a helper trustworthy:

1. **One job and a verb name.** `clamp`, `chunk`, `swap`, `sum`. Yes-or-no helpers start with `is` or `has`: `isPrime`.
2. **Everything in through parameters, everything out through `return`.** A helper that quietly reads or changes some variable elsewhere cannot be tested alone.
3. **Never change the inputs unless the name promises it.** `swap(items, i, j)` changes its array and says so; `chunk(items, size)` leaves `items` alone and returns new arrays (the previous topic, applied).
4. **Test it with boundaries.** An empty list, one item, zero, the exact edge of a range.

### C2. Functions are values

A function is not a special thing living outside the normal rules. It is a **value**, like a number or a string, and a variable can hold it. Think of a recipe card. You can file the card in a box, give it a second label, hand it to a friend, or put it in a drawer with other cards. Following the recipe is a separate act.

```js
const double = (n) => n * 2;
const sameCard = double;

console.log(double(4));
console.log(sameCard(5));
console.log(double);
console.log(typeof double);
```

```output
8
10
[Function: double]
function
```

The parentheses make the difference:

| Written | Meaning |
|---|---|
| `double` | the recipe card itself (you may pass it, store it, rename it) |
| `double(4)` | **follow** the recipe with the input 4, and get the result `8` |

Because a function is a value, it can sit in an array (`[double, sameCard]`) or in an object (`{ add: (a, b) => a + b }`) and be fetched later and called.

### C3. Callbacks and higher-order functions

Imagine a food processor with interchangeable blades. The machine does the repetitive work of feeding every item through; the blade you slot in decides what happens to each item.

In code the machine is a function that **receives another function as an argument** and calls it. Two words to learn:

- A **callback** is a function you hand to another function so that it can call it for you.
- A **higher-order function** is a function that takes a function, returns a function, or both.

`map`, `filter` and `sort` are higher-order functions, and the functions you pass them are callbacks. You have used them already. Now you write your own, starting with the smallest possible machine:

```js
function applyTwice(operation, value) {
  return operation(operation(value));
}

console.log(applyTwice((n) => n * 2, 5));
console.log(applyTwice((text) => text + '!', 'hi'));
```

```output
20
hi!!
```

`applyTwice` has no idea what `operation` does. It only promises to call it twice, feeding each answer into the next call.

### C4. Map, filter and reduce, written by hand

All three share one shape: **go through the list, call the callback on each item, and collect something**. They differ in what they collect.

| Helper | The callback decides... | What you get back |
|---|---|---|
| **map** | the **new value** for each item | a new array, same length |
| **filter** | **keep this item?** (`true` or `false`) | a new array, same or shorter |
| **reduce** | how to **combine** the answer so far with the next item | one value of any kind |

**Reduce** is the one that needs a picture. Think of a cashier's till display: it shows the running total, and every scanned item updates it. The display is the **accumulator**: a box holding "the answer so far". You give it a **start value** (the display reads 0 before the first item). For each item, a callback looks at the box and the item and **returns what the box should hold next**. After the last item, whatever the box holds is the result.

```text
reduce [20, 12, 40] with start 0 and combine(total, price) = total + price

box = 0
item 20 -> box = 0 + 20 = 20
item 12 -> box = 20 + 12 = 32
item 40 -> box = 32 + 40 = 72     <- the result
```

The accumulator does not have to be a number. If it is an object, reduce can **count** or **group**; if it is an array, reduce can build a list. Examples 3 and 4 show both.

The built-in `array.map`, `array.filter` and `array.reduce` do exactly this. You write them by hand first so that nothing about them stays mysterious; after that the built-ins are fine to use.

### C5. Composition and pipelines

An assembly line has stations. Each station does one small job and passes the product on. Programmers call this **composition**: build a bigger function by feeding the output of one function into the next. A line of such functions is a **pipeline**.

```text
'  Hello Big World '  ->  trim  ->  toLower  ->  joinWithDashes  ->  'hello-big-world'
```

Two ways to say it, and they differ only in reading order:

- **compose** follows school maths, `f(g(x))`: the **inner** function runs first, so you read the line right to left.
- **pipe** reads in the order things happen: the **first** function listed runs first.

Order matters: adding 1 and then doubling is not the same as doubling and then adding 1. A function that builds a pipeline is itself higher-order, because it **returns** a function.

### C6. Closures for counters and factories

You met closures in [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md): a function remembers the boxes around where it was created. Now use that on purpose.

A **factory** is a function whose job is to build and return other functions (or objects of functions). Think of a company that builds vending machines. Each machine it builds has **its own coin box**. Coins put into machine A never show up in machine B, although both were built from the same blueprint.

In code, the blueprint is the factory. Each call to the factory creates a fresh set of boxes, and the function it returns keeps those boxes alive. Two rules decide where a box belongs:

- A box **inside the factory but outside the returned function** is created once per factory call and **remembered between uses**. This is where counters and running totals live.
- A box **inside the returned function** is created again on every use and forgotten at the end, so it cannot remember anything.

### C7. Default, rest and spread

Three small pieces of syntax make helpers flexible. The picture is a tote bag.

- A **default parameter** (`step = 1`) is the fallback when the caller supplies nothing, or supplies `undefined`. It was introduced in [Functions](../../01-javascript-fundamentals/09-functions/lesson.md), and it is evaluated **fresh on every call**.
- A **rest parameter** (`...numbers`) is a tote bag at the end of the parameter list: every extra argument is scooped into **one real array**.
- **Spread** (`...numbers` in a call or an array literal) is tipping the bag out: an array's items are poured onto the table as separate values.

The same three dots mean "gather" in a parameter list and "scatter" everywhere else:

```js
function addAll(...numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

const scores = [3, 9, 4];
console.log(addAll(1, 2, 3));
console.log(addAll());
console.log(addAll(...scores, 10));
console.log(Math.max(...scores));
console.log([...scores, 10]);
```

```output
6
0
26
9
[ 3, 9, 4, 10 ]
```

`addAll(1, 2, 3)` gathers three arguments into `numbers`. `addAll()` gathers none, so `numbers` is an empty array and the answer is the start value, `0`. `addAll(...scores, 10)` first scatters the array into `3, 9, 4`, then adds the `10`, so the call is really `addAll(3, 9, 4, 10)`. `Math.max` wants separate numbers, not an array, so spread bridges the gap.

## D. Syntax and rules

### D1. Three ways to write a function value

```js
function double(n) { return n * 2; }          // declaration
const triple = function (n) { return n * 3; };  // function expression
const quadruple = (n) => n * 4;                 // arrow function
```

All three make a function value that can be passed around. A declaration is ready for the whole scope (hoisting), while an expression or arrow stored in a `const` is only usable **after its line has run**. Use arrows for the short callbacks you hand to other functions, and declarations for named helpers.

### D2. Passing versus calling

```text
numbers.map(double)       pass the recipe; map calls it for each item
numbers.map(double())     call double right now with no input, and pass whatever comes back
numbers.map((n) => double(n))   pass a new small recipe that calls double (also fine)
```

Rule: **write the parentheses only when you want the function to run at that moment.**

### D3. What a callback receives

A callback gets whatever the higher-order function chooses to give it. The hand-written `mapItems` below gives one argument (the item). The built-in `array.map` and `array.filter` give three: the item, its **index** and the whole array. A callback may declare as few parameters as it needs.

### D4. Reduce: the shape and the start value

```text
reduceItems(items, combine, start)       combine(accumulator, item)  must RETURN the next accumulator
```

The start value is the answer for an **empty list**, and its type is the type of the answer:

| Goal | Start | Combine returns |
|---|---|---|
| sum | `0` | `accumulator + item` |
| product | `1` | `accumulator * item` |
| join text | `''` | `accumulator + item` |
| count occurrences | `{}` | the same object with one count raised |
| collect a list | `[]` | the same array with one item added |

If a combine callback changes an accumulator **object or array that reduce itself created** (`{}` or `[]` written in the call), that is safe: nobody else holds it. Never change one that belongs to the caller.

### D5. The factory shape

```text
function makeThing(setting) {
  let remembered = ...;          // one fresh box per call of makeThing
  return function (input) {      // the returned function keeps `setting` and `remembered`
    ... use setting, input, remembered ...
  };
}
```

To hand back several functions that share the same boxes, return an object: `return { add(points) { ... }, total() { ... } };`.

### D6. Rest and spread rules, and their reasons

- A rest parameter must be **last**, and there can be only one: "all the rest" only makes sense at the end of the list. It gives a **real array**, so `length`, `for...of` and `slice` all work.
- Spread works **in calls** (`f(...list)`) and **in array literals** (`[...a, ...b]`). Only things that can be walked item by item can be spread; a plain number cannot. It makes a **shallow copy**: nested objects stay shared.

### D7. Error messages of this topic

| Message | Meaning | Usual cause |
|---|---|---|
| `TypeError: callback is not a function` | the name holds something that cannot be called | the caller passed a result (`double(2)`), a missing argument, or the wrong variable |
| `TypeError: number NaN is not a function` | `map` or `filter` was given a non-function | `numbers.map(double())`: the call ran first |
| `TypeError: Reduce of empty array with no initial value` | built-in `reduce` on `[]` with no start | add a start value |
| `TypeError: Cannot set properties of undefined (setting 'x')` (or `Cannot read ...`) | the accumulator became `undefined` | the combine callback forgot to `return` it |
| `SyntaxError: Rest parameter must be last formal parameter` | `...rest` is not at the end | move it to the end |

## E. Code examples

Each example gives the problem, a plan, the code with its verified output, and a line-by-line explanation. [examples.js](./examples.js) collects the same ideas with `assert` checks: run it with `node examples.js`.

### Example 1: A toolbox of six helpers

**Problem in words.** Build `swap`, `range`, `sum`, `clamp`, `isPrime` and `chunk`, the six helpers that DSA code reaches for most.

**Plan.**

```text
swap(items, i, j)   copy items[i] to a spare box, copy items[j] into slot i, put the spare in slot j
range(start, end, step = 1)  count from start while below end, collecting each value
sum(numbers)        accumulator 0, add each number
clamp(value, low, high)  below low -> low; above high -> high; else value
isPrime(n)          below 2 -> false; try divisors 2.. while divisor * divisor <= n
chunk(items, size)  take slices of length size, stepping the start by size
```

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function range(start, end, step = 1) {
  const numbers = [];
  for (let value = start; value < end; value += step) {
    numbers.push(value);
  }
  return numbers;
}

function sum(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function clamp(value, low, high) {
  if (value < low) return low;
  if (value > high) return high;
  return value;
}

function isPrime(n) {
  if (n < 2) return false;
  for (let divisor = 2; divisor * divisor <= n; divisor += 1) {
    if (n % divisor === 0) return false;
  }
  return true;
}

function chunk(items, size) {
  const pieces = [];
  for (let start = 0; start < items.length; start += size) {
    pieces.push(items.slice(start, start + size));
  }
  return pieces;
}

const letters = ['a', 'b', 'c'];
swap(letters, 0, 2);
console.log(letters);
console.log(range(0, 10, 3));
console.log(sum(range(1, 6)));
console.log(clamp(130, 0, 100), clamp(-5, 0, 100), clamp(42, 0, 100));
console.log(isPrime(1), isPrime(29), isPrime(91));
console.log(chunk([1, 2, 3, 4, 5], 2));
```

```output
[ 'c', 'b', 'a' ]
[ 0, 3, 6, 9 ]
15
100 0 42
false true false
[ [ 1, 2 ], [ 3, 4 ], [ 5 ] ]
```

**Line by line.**

1. `swap`: `const spare = items[i];` saves slot `i` before it is overwritten, like the spare cup in the first lesson. The next two lines move slot `j` into `i` and the spare into `j`. There is no `return`: the array **was changed in place**, which the name promises.
2. `range`: `step = 1` is the default, so `range(1, 6)` counts by ones. The loop stops below `end`, so `end` itself is never included (`range(0, 10, 3)` stops at 9).
3. `sum`: `total` starts at 0, so `sum([])` is `0`.
4. `clamp`: two `if` lines handle the two ways to be out of range; the last line returns the value unchanged.
5. `isPrime`: numbers below 2 are not prime. The loop stops when `divisor * divisor` passes `n`, because a divisor larger than the square root would pair with a smaller one already tried. Any divisor found means `false`.
6. `chunk`: `start` jumps by `size`, and `slice(start, start + size)` cuts one piece. `slice` stops at the end of the array, so the last piece may be shorter. `items` is never touched.

### Example 2: Functions as values and callbacks

**Problem in words.** Show that a function can be stored, passed and called through a table, and write a machine that takes a callback.

**Plan.** Make two small functions, a machine `applyTwice(operation, value)`, and an object that stores functions under names.

```js
const double = (n) => n * 2;
const addOne = (n) => n + 1;

function applyTwice(operation, value) {
  return operation(operation(value));
}

console.log(applyTwice(double, 5));
console.log(applyTwice(addOne, 5));

const operations = {
  add: (a, b) => a + b,
  multiply: (a, b) => a * b,
};
const chosenName = 'multiply';
console.log(operations[chosenName](3, 4));
```

```output
20
7
12
```

**Line by line.**

1. `applyTwice(double, 5)` passes the **card**, not a result (no parentheses after `double`). Inside, `operation(5)` gives 10 and `operation(10)` gives 20. With `addOne` the same machine gives 6, then 7.
2. `operations` stores two functions as property values. `operations[chosenName]` looks up the function by name, and the `(3, 4)` straight after it calls it: `3 * 4` is `12`. A table of functions replaces a long `if / else if` chain.

### Example 3: Map, filter and reduce by hand, then counting and grouping

**Problem in words.** Write the three helpers, use them to rebuild the teaser from section A, then count and group words by their first letter.

**Plan.** Each helper is a loop with a callback inside it. Counting and grouping are reduces whose accumulator is an object.

```js
function mapItems(items, transform) {
  const results = [];
  for (const item of items) {
    results.push(transform(item));
  }
  return results;
}

function filterItems(items, keepItem) {
  const kept = [];
  for (const item of items) {
    if (keepItem(item)) {
      kept.push(item);
    }
  }
  return kept;
}

function reduceItems(items, combine, start) {
  let accumulator = start;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

function countBy(items, getKey) {
  return reduceItems(items, (counts, item) => {
    const key = getKey(item);
    counts[key] = (counts[key] || 0) + 1;
    return counts;
  }, {});
}

function groupBy(items, getKey) {
  return reduceItems(items, (groups, item) => {
    const key = getKey(item);
    if (groups[key] === undefined) {
      groups[key] = [];
    }
    groups[key].push(item);
    return groups;
  }, {});
}

const prices = [20, 5, 12, 40];
const expensive = filterItems(prices, (price) => price > 10);
console.log(expensive);
console.log(reduceItems(expensive, (running, price) => running + price, 0));
console.log(mapItems(prices, (price) => price * 2));

const fruits = ['apple', 'banana', 'avocado', 'blueberry', 'cherry'];
const firstLetter = (word) => word[0];
console.log(countBy(fruits, firstLetter));
console.log(groupBy(fruits, firstLetter));
```

```output
[ 20, 12, 40 ]
72
[ 40, 10, 24, 80 ]
{ a: 2, b: 2, c: 1 }
{
  a: [ 'apple', 'avocado' ],
  b: [ 'banana', 'blueberry' ],
  c: [ 'cherry' ]
}
```

**Line by line.**

1. `mapItems` builds a new array and pushes `transform(item)` for every item, so the result has the same length as the input.
2. `filterItems` pushes the item itself, but only when `keepItem(item)` is `true`.
3. `reduceItems` keeps `accumulator`, starting at `start`. Each pass replaces it with whatever `combine(accumulator, item)` returns. If `items` is empty, the loop never runs and `start` comes back.
4. `countBy` starts from an empty object `{}`. For each item, `getKey` names the bucket. A missing key reads as `undefined`, which `|| 0` turns into 0, so the first sighting becomes 1. The callback **returns `counts`** so the next step receives it.
5. `groupBy` is the same shape, but each bucket is an array: create it the first time a key appears, then `push` the item.
6. The first three `console.log` lines rebuild the section A teaser: keep prices above 10, add them (20 + 12 + 40 is 72), and double every price. `firstLetter` is passed without parentheses, so each helper calls it once per word.

### Example 4: Composition and a pipeline

**Problem in words.** Turn a title such as `'  Hello Big World '` into the URL-friendly text `'hello-big-world'` by chaining three small steps.

**Plan.** Write the three steps. `composeTwo(outer, inner)` returns a function that runs `inner` and then `outer`. `pipe(...steps)` gathers any number of steps and runs them left to right with `reduceItems`, using the value as the start.

```js
function reduceItems(items, combine, start) {
  let accumulator = start;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

function composeTwo(outer, inner) {
  return (value) => outer(inner(value));
}

function pipe(...steps) {
  return (value) => reduceItems(steps, (current, step) => step(current), value);
}

const trim = (text) => text.trim();
const toLower = (text) => text.toLowerCase();
const joinWithDashes = (text) => text.split(' ').join('-');

const addOneThenDouble = composeTwo((n) => n * 2, (n) => n + 1);
const doubleThenAddOne = composeTwo((n) => n + 1, (n) => n * 2);
console.log(addOneThenDouble(5), doubleThenAddOne(5));

const makeSlug = pipe(trim, toLower, joinWithDashes);
console.log(makeSlug('  Hello Big World '));
console.log(pipe()(7));
```

```output
12 11
hello-big-world
7
```

**Line by line.**

1. `composeTwo` returns an arrow function. When it is later called with `value`, it works out `inner(value)` first and feeds that to `outer`.
2. In `addOneThenDouble` the **inner** function is `n + 1`, so 5 becomes 6, then 12. In `doubleThenAddOne` the inner function doubles first, so 5 becomes 10, then 11. Same two steps, different order, different answers.
3. `pipe(...steps)` gathers its arguments into the array `steps`, then returns a function waiting for `value`.
4. Inside, `reduceItems` walks the steps. The accumulator is the **value on its journey**: it starts as the input, and each step receives it and returns the changed version.
5. `makeSlug` is a new function built from three existing ones: trim the ends, lowercase everything, replace spaces with dashes.
6. `pipe()(7)` has no steps, so the loop never runs and the start value `7` comes straight back.

### Example 5: Closures for factories and counters

**Problem in words.** Build a score keeper for each team, where each keeper has its own private total, and use spread to pass a list of points.

**Plan.** The factory `makeScoreKeeper(startingScore = 0)` makes one `score` box per call and returns three functions that share it.

```js
function makeScoreKeeper(startingScore = 0) {
  let score = startingScore;
  return {
    add(points) {
      score += points;
    },
    total() {
      return score;
    },
    reset() {
      score = startingScore;
    },
  };
}

const teamA = makeScoreKeeper();
const teamB = makeScoreKeeper(10);

teamA.add(3);
teamA.add(4);
teamB.add(1);
console.log(teamA.total(), teamB.total());

teamA.reset();
console.log(teamA.total(), teamB.total());

const pointsScored = [2, 5, 1];
for (const points of pointsScored) {
  teamB.add(points);
}
console.log(teamB.total(), Math.max(...pointsScored));
```

```output
7 11
0 11
19 5
```

**Line by line.**

1. `let score = startingScore;` runs once per **call** of `makeScoreKeeper`, so `teamA` and `teamB` get separate boxes.
2. The returned object holds three functions. All three were created inside the factory call, so all three can see and change the same `score`. Nothing outside can reach `score` except through them.
3. `startingScore = 0` is a default, so `makeScoreKeeper()` starts at zero while `makeScoreKeeper(10)` starts at ten.
4. After two `add` calls `teamA` holds 7, and `teamB` holds 10 + 1 = 11.
5. `teamA.reset()` puts `teamA` back to its starting score without touching `teamB`.
6. The loop adds 2, 5 and 1 to `teamB`: 11 + 8 = 19. `Math.max(...pointsScored)` spreads the array into the separate arguments `2, 5, 1` and returns 5.

## F. Manual dry runs

### Dry run 1: `reduceItems([20, 12, 40], add, 0)`

This traces the sum from section A, with `combine` equal to `(running, price) => running + price`.

| Step | `item` | `accumulator` before | `combine(accumulator, item)` | `accumulator` after |
|---|---|---|---|---|
| start | | | | 0 |
| pass 1 | 20 | 0 | 0 + 20 | 20 |
| pass 2 | 12 | 20 | 20 + 12 | 32 |
| pass 3 | 40 | 32 | 32 + 40 | 72 |
| loop ends | | | | 72 returned |

Each row reads the accumulator **before** the callback runs and stores its return value **after**. If the callback forgot to `return`, the "after" column would be `undefined` and pass 2 would fail.

### Dry run 2: `makeSlug('  Big Cat ')`

This traces `pipe(trim, toLower, joinWithDashes)`. Each pass of the reduce inside `pipe` runs one step.

| Step | `step` | `current` before | `current` after |
|---|---|---|---|
| start | | | `'  Big Cat '` |
| pass 1 | `trim` | `'  Big Cat '` | `'Big Cat'` |
| pass 2 | `toLower` | `'Big Cat'` | `'big cat'` |
| pass 3 | `joinWithDashes` | `'big cat'` | `'big-cat'` |

The order of the steps can matter. If `joinWithDashes` ran first on `'  Big Cat '`, the two leading spaces and the trailing space would become dashes (`'--Big-Cat-'`), and `trim` would then have nothing left to remove.

### Dry run 3: Two score keepers

This traces Example 5 up to the first `reset()`. Each factory call owns one `score` box.

| Step | Line | `teamA`'s `score` | `teamB`'s `score` |
|---|---|---|---|
| 1 | `const teamA = makeScoreKeeper();` | 0 | (none) |
| 2 | `const teamB = makeScoreKeeper(10);` | 0 | 10 |
| 3 | `teamA.add(3);` | 3 | 10 |
| 4 | `teamA.add(4);` | 7 | 10 |
| 5 | `teamB.add(1);` | 7 | 11 |
| 6 | `teamA.reset();` | 0 | 11 |

The two columns never affect each other: they belong to two different calls of the factory.

## G. Common mistakes

### Mistake 1: Calling the function instead of passing it

**What you will see:**

```text
TypeError: number NaN is not a function
    at Array.map (<anonymous>)
```

**Why.** In `numbers.map(double())` the parentheses make `double` run **now**, with no input, before `map` starts. `n * 2` with `n` missing is `NaN`, and `map` receives `NaN` as its callback. The same slip with your own helper gives `callback is not a function`.

**Fix.** Pass the card, not the result: `numbers.map(double)`.

### Mistake 2: A callback with braces but no `return`

**What you will see.** No error, but a list of `undefined`:

```js
const numbers = [1, 2, 3];
const doubled = numbers.map((n) => {
  n * 2;
});
console.log(doubled);
```

```output
[ undefined, undefined, undefined ]
```

**Why.** An arrow function with `{ ... }` is a normal function body, so it needs an explicit `return`. Here `n * 2;` is worked out and thrown away.

**Fix.** Write `(n) => n * 2` (no braces, the value is returned automatically), or keep the braces and write `return n * 2;`.

### Mistake 3: The wrong start value for reduce

**What you will see:**

```text
TypeError: Reduce of empty array with no initial value
```

or an answer that is quietly wrong: a product that starts at `0` is always `0`.

**Why.** Reduce needs somewhere to begin. When you give no start value, the built-in `reduce` uses the first item instead, which fails on an empty list and is the wrong shape when the answer is an object or a count. A start value of the wrong kind (`0` for a product, `[]` where a number belongs) spoils every later step.

**Fix.** Ask "what should the answer be for an empty list?" and use that: `0` for a sum, `1` for a product, `''` for text, `{}` for counts, `[]` for a list.

### Mistake 4: Forgetting to return the accumulator

**What you will see:**

```text
TypeError: Cannot set properties of undefined (setting 'b')
```

**Why.** A combine callback such as `(counts, item) => { counts[item] = 1; }` has braces and no `return`, so the next pass receives `undefined` as its accumulator and fails when it touches it (here while handling the item `'b'`).

**Fix.** End the callback with `return counts;`.

### Mistake 5: The remembered box in the wrong place

**What you will see.** A counter that never counts:

```js
function makeBrokenCounter() {
  return () => {
    let count = 0;
    count += 1;
    return count;
  };
}

const counter = makeBrokenCounter();
console.log(counter(), counter(), counter());
```

```output
1 1 1
```

**Why.** `let count = 0;` is inside the returned function, so it is rebuilt on every call and forgotten afterwards. The opposite slip, a box **outside the factory** (top of the file), makes every counter share one box.

**Fix.** Declare the box in the factory, above the `return`: one box per factory call, kept alive by the returned function.

### Mistake 6: A helper that quietly changes its input

**What you will see.** The caller's array is suddenly sorted:

```js
function sortedNumbers(numbers) {
  return numbers.sort((a, b) => a - b);
}

const original = [3, 1, 2];
const result = sortedNumbers(original);
console.log(result, original);
```

```output
[ 1, 2, 3 ] [ 1, 2, 3 ]
```

**Why.** `sort` changes the array it is called on, and the helper hands that same array back. The caller's `original` has been reordered behind its back, and `result` and `original` are one array.

**Fix.** Copy first, then change the copy: `[...numbers].sort((a, b) => a - b)`. The name `sortedNumbers` promised a new sorted list, and now it keeps the promise.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this program print? Draw one box per counter before you decide.

```js
function makeTally() {
  let count = 0;
  return () => {
    count += 1;
    return count;
  };
}

const first = makeTally();
const second = makeTally();
console.log(first(), first(), second(), first());
console.log([5, 5, 5].map(second));
```

<details>
<summary>Check your answer</summary>

It prints `1 2 1 3` and then `[ 2, 3, 4 ]`.

| Call | `first`'s `count` | `second`'s `count` | Returned |
|---|---|---|---|
| `first()` | 1 | 0 | 1 |
| `first()` | 2 | 0 | 2 |
| `second()` | 2 | 1 | 1 |
| `first()` | 3 | 1 | 3 |
| `map(second)` calls it three times | 3 | 2, 3, 4 | 2, 3, 4 |

The two boxes are independent because `makeTally` ran twice. `map` passes each item (and an index) to `second`, but `second` ignores its inputs and only raises its own box.

</details>

### Guided exercise 2: Choose the start value

Complete `productOf` so that it multiplies every number in the list and returns `1` for an empty list. Use the `reduceItems` helper from Example 3.

```js
function productOf(numbers) {
  // TODO: reduce with the right start value
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function reduceItems(items, combine, start) {
  let accumulator = start;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

function productOf(numbers) {
  return reduceItems(numbers, (product, number) => product * number, 1);
}

assert.equal(productOf([2, 3, 4]), 24);
assert.equal(productOf([]), 1);
assert.equal(productOf([7]), 7);
console.log('productOf works');
```

```output
productOf works
```

Multiplying by `1` changes nothing, so `1` is the right place to start, just as `0` is for adding. Starting at `0` would make every product `0`.

</details>

### Guided exercise 3: Write a factory

Write `makePrefixer(prefix)`, which returns a function that puts the prefix in front of any text. Then use it with a list.

```js
function makePrefixer(prefix) {
  // TODO: return a function that takes text and returns prefix + text
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function makePrefixer(prefix) {
  return (text) => prefix + text;
}

const addMr = makePrefixer('Mr. ');
assert.equal(addMr('Lee'), 'Mr. Lee');
assert.equal(makePrefixer('')('Lee'), 'Lee');
assert.deepEqual(['Lee', 'Kim'].map(addMr), ['Mr. Lee', 'Mr. Kim']);
console.log('makePrefixer works');
```

```output
makePrefixer works
```

The returned arrow function is a closure: it remembers `prefix` from the call that made it. Because `addMr` is passed to `map` without parentheses, `map` calls it once per name.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with calling a function you are handed and writing the classic helpers, then write `map`, `filter` and `reduce` by hand, and grow into pipelines, factories and small tools with remembered state.

Suggested pacing: do **Problems 01 to 10**, then re-read C4 and G. Do **11 to 20** after re-reading C6 and C7. Draw the accumulator or the remembered boxes in a table whenever a problem uses reduce or a closure (**21 to 30**). Plan **31 to 50** on paper first, and try each before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write `swap`, `range`, `sum`, `clamp`, `isPrime` and `chunk` from memory and test each at its boundaries.
- [ ] I can say, for any expression, whether it passes a function or calls one, and fix `map(double())`.
- [ ] I can write a function that takes a callback and calls it, and one that returns a new function.
- [ ] I can write `map`, `filter` and `reduce` by hand, and say what the accumulator and the start value are in a given reduce.
- [ ] I can use reduce to sum, count and group, and choose the right start value for each.
- [ ] I can build `composeTwo` and `pipe`, and explain why the order of the steps changes the answer.
- [ ] I can write a counter factory, and explain where the remembered box must be declared and why two counters do not interfere.
- [ ] I can use default, rest and spread parameters correctly, and say which of the three dots gathers and which scatters.
- [ ] I can write a helper that does not change its input, and name it so that it tells the truth.

## K. Revision

### Recap

A **helper** is a small function with one job: inputs through parameters, answer through `return`, and no changes to its inputs unless its name says so. A function is a **value**, so it can be stored, passed as a **callback** and returned; a function that receives or returns a function is **higher-order**. `map` transforms every item, `filter` keeps some, and `reduce` boils a list down to one value by combining an **accumulator** with each item, starting from a value that is also the answer for an empty list. **Composition** feeds one function's output to the next, and a **pipeline** reads in running order. A **closure** gives each function a factory builds its own remembered boxes. Rest gathers arguments into an array; spread scatters an array.

### Rules to remember

- Parentheses run a function; no parentheses pass it. `map(double)`, never `map(double())`.
- A helper has one job, a verb name, inputs through parameters and output through `return`. Name it truthfully: `swap` changes its input, `chunk` does not.
- A callback with `{ }` needs an explicit `return`; one without braces returns its expression.
- The start value of a reduce is the answer for an empty list: `0` to add, `1` to multiply, `{}` to count or group, `[]` to build a list.
- The combine callback of a reduce must return the next accumulator, every time.
- In a factory, the remembered box goes inside the factory and outside the returned function.
- Rest is last in the parameter list and gives a real array; spread scatters an array in a call or in `[...]`.
- Copy before you sort or reverse something that is not yours: `[...items].sort(...)`.

### Self-test

**1.** What is the difference between `numbers.map(double)` and `numbers.map(double())`?

<details>
<summary>Answer</summary>

`numbers.map(double)` passes the function itself, and `map` calls it once per item. `numbers.map(double())` calls `double` immediately with no input and passes whatever it returns (`NaN` for `n * 2`), so `map` throws `TypeError: number NaN is not a function`.

</details>

**2.** What does `reduceItems([4, 5, 6], (total, n) => total + n, 10)` return, and what would it return for `[]`?

<details>
<summary>Answer</summary>

It returns `25`, because the accumulator starts at 10 and then becomes 14, 19 and 25. For `[]` the loop never runs, so the start value `10` comes back.

</details>

**3.** What does `pipe(addOne, double)(3)` return, and what does `composeTwo(addOne, double)(3)` return? Assume `addOne` adds 1 and `double` doubles.

<details>
<summary>Answer</summary>

`pipe(addOne, double)(3)` runs left to right: `addOne(3)` is 4, then `double(4)` is 8. `composeTwo(addOne, double)(3)` runs the inner function first: `double(3)` is 6, then `addOne(6)` is 7.

</details>

**4.** In `function makeCounter() { return () => { let n = 0; n += 1; return n; }; }`, why does every call return `1`, and how do you fix it?

<details>
<summary>Answer</summary>

`let n = 0;` sits inside the returned function, so a fresh `n` is created on every call and forgotten afterwards. Move `let n = 0;` into `makeCounter`, above the `return`, so that one box is made per counter and the returned function keeps it alive.

</details>

**5.** What do the two uses of `...` mean in `function f(...args) { return Math.max(...args); }`?

<details>
<summary>Answer</summary>

The first, in the parameter list, is a **rest** parameter: it gathers all the arguments into one array called `args`. The second, in the call to `Math.max`, is **spread**: it scatters the array back into separate arguments, because `Math.max` wants numbers, not an array.

</details>

**Previous:** [References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md) · **Next:** [Recursion, the Call Stack and Base Cases](../11-recursion-and-the-call-stack/lesson.md)
