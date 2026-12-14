# JavaScript Pitfalls That Affect Coding Challenges

> **Phase 3 · Topic 12 of 12 · Level 3 · Estimated time: 9 hours**
> **Prerequisites:** [Recursion, the Call Stack and Base Cases](../11-recursion-and-the-call-stack/lesson.md), which builds on [References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md) and [Sorting Basics](../03-sorting-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Here is a three-line program that sorts three scores. It does not crash, it does not warn, and it is wrong:

```js
const scores = [10, 9, 1];
scores.sort();
console.log(scores.join(' '));
```

```output
1 10 9
```

JavaScript is not broken. It follows rules from the early web that cannot change, because millions of old pages depend on them. The rules are small and learnable, but none announces itself with an error message: a trap gives a plausible, wrong answer, and you notice only when a test fails.

Where this matters:

- **In real programs.** A shopping total that is off by a fraction of a cent, a price typed as text and added as text, a 17-digit order number whose last digit silently changes, a settings screen where "volume 0" turns into "volume 50".
- **In DSA.** Hidden tests are written to hit exactly these corners: zeros, negatives, empty arrays, duplicates, huge numbers, `NaN`. A sorted list of numbers, a table built with `fill`, a counter keyed by numbers and a digit parser are all places where one trap changes the answer.
- **In interviews.** "What does `[1, 2, 3].map(parseInt)` print?" is a classic question.

The habit this lesson builds is practical: for each trap, write a small **safe utility** that avoids it, and write a **test that exposes the trap** (a test the naive version fails and your version passes). The 50 problems follow that pattern.

## B. Prerequisites

You should already understand:

- Primitive values (`NaN`, `-0`, BigInt) and `typeof` ([Primitive data types](../../01-javascript-fundamentals/02-primitive-data-types/lesson.md)).
- Conversion, coercion, truthy and falsy, `==` versus `===` ([Type conversion](../../01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md)).
- `let`, `const`, `var`, and basic closures ([Scope and arrow functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- Arrays and objects ([Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- `sort` with a comparator ([Sorting basics](../03-sorting-basics/lesson.md)) and shared references ([References](../09-references-copying-and-mutability/lesson.md)).
- `Map`, `Set` and `assert` as used in earlier practice files.

## C. Explanation from zero

### C1. What a "pitfall" is

A pitfall is a rule you did not know about. Think of a power tool whose default setting suits the factory, not you: it works perfectly, at a speed that ruins your wood. Each pitfall below has three beats: **surprise** (what you see), **reason** (the rule behind it), **habit** (the safe move).

### C2. Ordering and comparing values

**Default sort sorts as text.** `sort()` with no comparator turns every item into text and orders the texts like dictionary words, character by character. Analogy: shelving books by the label on the spine, where `B10` sits before `B9` because `1` comes before `9`. The reason: `sort` must work on anything, so its fallback is "compare as text". Habit: for numbers pass `(a, b) => a - b`, and sort a copy if the caller's order matters.

**`==` converts first, `===` does not.** `==` is a lenient clerk who "helpfully" converts both sides to a common type: `0 == ''` is `true` and `0 == '0'` is `true`, yet `'0' == ''` is `false`. Equality that is not even transitive cannot be reasoned about. Habit: write `===` and `!==`. When a value might be missing, spell the test out (`value === null || value === undefined`).

**Text versus numbers.** If both sides of `<` are text, they are compared as dictionary words, so `'10' < '9'` is `true`. If one side is a number, the text is converted: `'10' < 9` is `false`. The `+` operator glues as soon as one side is text: `1 + '2'` is `'12'`. Habit: convert with `Number(...)` once, at the edge of your function, then compare numbers.

**Decimals are approximate.** Computers store numbers in binary, where one-tenth cannot be written exactly, just as one-third cannot be written exactly in decimal (`0.333...`). So `0.1 + 0.2` is `0.30000000000000004`. Habit: never compare computed decimals with `===`. Ask "close enough?" (`Math.abs(a - b) < tolerance`), use a **relative** tolerance for large numbers, and keep money in whole cents (integers), where there is nothing to round off.

**`NaN` is not equal to anything, itself included.** Analogy: a sealed envelope marked "unknown". Is the unknown in my left pocket equal to the unknown in my right? Nobody can say, so the answer is always no: `NaN === NaN` is `false`. Habit: test with `Number.isNaN(value)`. Avoid the older global `isNaN`, which converts first and calls `'hello'` a `NaN`. Also: `indexOf` uses `===` and never finds `NaN`, while `includes`, `Set` and `Map` treat all `NaN` values as one.

**There are two zeros.** `0` and `-0` are different values that `===` calls equal. A negative zero comes from `Math.round(-0.4)`, from `0 * -5`, and from truncating a tiny negative. `console.log` prints `-0`, `1 / -0` is `-Infinity`, and strict `assert.equal(-0, 0)` fails. Habit: `Object.is(value, -0)` detects it, and a result that should be a plain zero is returned as `0`.

### C3. Numbers, text and rounding

**Integers run out.** Ordinary numbers store whole numbers exactly only up to `Number.MAX_SAFE_INTEGER`, which is 9,007,199,254,740,991 (2 to the power 53, minus 1). Past it, arithmetic quietly lands on a whole number that can be stored. Analogy: an odometer that, past a point, can only show every second number. **BigInt** is the cure: a whole-number type with no limit, written with a trailing `n` (`10n`). Its rules: BigInt and number do not mix (`5n + 1` is a `TypeError`), `Math.max` and `JSON.stringify` refuse BigInt, `/` on BigInts drops the fraction, and you must convert from the **original text** (`BigInt('9007199254740993')`), because a number that was already rounded cannot be repaired.

**`parseInt` and `map`.** `parseInt(text, radix)` reads a whole number written in base `radix`. Two traps hide in it. First, `map` calls its function with **three** arguments (item, index, array), so `['1', '2', '3'].map(parseInt)` passes each index as the radix. Second, `parseInt` reads **text**, so a number is converted to text first: `parseInt(1e-7)` reads `'1e-7'` and answers `1`. Habit: write `parseInt(text, 10)` with the radix, wrap it in an arrow function inside `map`, and use `Math.trunc` when you start from a number.

**Rounding negatives.** `Math.round` sends a tie (`.5`) toward positive infinity: `Math.round(2.5)` is `3` but `Math.round(-2.5)` is `-2`. `Math.floor` goes down (`-2.5` becomes `-3`) while `Math.trunc` drops the fraction (`-2.5` becomes `-2`). The remainder `%` takes the sign of the left number: `-7 % 3` is `-1`. Habit: decide what the problem wants ("toward zero", "away from zero", "down") and write that rule yourself.

### C4. Arrays

**Holes.** `new Array(3)` makes an array of length 3 with **no items at all**: three empty slots called **holes**. Analogy: a parking lot with three empty spaces is not a lot with three cars labelled "undefined". `map`, `forEach` and `filter` skip holes, so `new Array(3).map(() => 0)` is still empty. Habit: build the real thing with `Array.from({ length: n }, () => value)`, a loop, or `fill`. `index in array` tells a hole from a real `undefined`.

**`for...in` is for object keys.** It hands you **keys as text** (`'0'`, `'1'`) and also visits extra properties added to the array. So `total + index` glues text, and `values[index + 1]` looks up `'01'`. Habit: walk arrays with `for (let i = 0; ...)` or `for...of`.

**Shared references.** `new Array(3).fill([])` calls `fill` with **one** array, so all three slots hold the same array: the shared-arrow bug of the references lesson in a new spelling. Habit: when each slot must be its own array or object, create it inside a function that runs once per slot: `Array.from({ length: 3 }, () => [])`.

**Changing an array while looping.** The loop and the array share one live length. Removing items with `splice` in a forward loop makes the next item slide into the slot you just left, so the loop steps over it. Adding items with `push` inside `for...of` makes the loop see the new items too (it can run forever), while `forEach` fixes its range at the start and ignores them. Habits: loop backwards when removing, build a new array, store the original length when you want only the original items, and grow an array while walking it only on purpose.

### C5. Truthiness and types

**Falsy is not "missing".** `if (value)` and `value || fallback` treat `0`, `-0`, `0n`, `''`, `false`, `null`, `undefined` and `NaN` alike, as "no". Analogy: a smoke alarm that also rings for toast. A real score of `0` or an intentionally empty name is not missing. Use `??`, which replaces only `null` and `undefined`, or an explicit `=== undefined` test. The same mistake hides in `if (list.indexOf(x))`, which is wrong twice: index `0` is falsy (found, but treated as not found), and `-1` is truthy (not found, but treated as found).

**`typeof null` is `'object'`.** An early mistake that cannot be fixed without breaking old programs. Arrays are also `'object'`, and `NaN` is `'number'`. Habit: ask "is this a real object?" with `typeof value === 'object' && value !== null`, adding `!Array.isArray(value)` when arrays must be excluded.

### C6. `var` and loop closures

A closure remembers the **variable**, not the value it held. `var` creates one variable for the whole function, so functions created in a loop all share it, and by the time they run, the loop has finished. Analogy: one whiteboard rewritten each round, versus a fresh sticky note each round. `let` in a `for` header creates a **new variable for each round**, so each function keeps its own. Habit: use `let` or `const`.

### C7. The habit: guard and exposing test

For every trap, the winning move is the same: put the careful logic in a **small named function** (`sortedNumbers`, `sameNumber`, `isPlainRecord`) and test it with inputs chosen to expose the trap. Inputs worth trying: `0`, `-0`, `''`, `NaN`, `null`, `undefined`, a negative, a tiny decimal, a huge integer, an empty array, duplicates, `'10'` against `'9'`.

## D. Syntax and rules

### D1. The trap and its tool

| Trap | The surprise | The tool |
|---|---|---|
| Default sort | `[10, 9, 1].sort()` gives `[1, 10, 9]` | `sort((a, b) => a - b)` on a copy |
| `==` | `0 == ''` is `true` | `===`, `!==` |
| Text compare | `'10' < '9'` is `true` | `Number(text)` first |
| Decimals | `0.1 + 0.2 !== 0.3` | `Math.abs(a - b) < 1e-9`, or whole cents |
| `NaN` | `NaN === NaN` is `false` | `Number.isNaN(x)`, `includes` |
| `-0` | `Math.round(-0.4)` is `-0` | `Object.is(x, -0)`; return `0` |
| Big integers | `2**53 + 1 === 2**53` | `BigInt`, `Number.isSafeInteger` |
| `parseInt` | `['1','2','3'].map(parseInt)` | `parseInt(text, 10)` in an arrow |
| Rounding | `Math.round(-2.5)` is `-2` | your own rule with `Math.abs` |
| Holes | `new Array(3).map(...)` skips all | `Array.from({ length: n }, fn)` |
| `for...in` | keys are text | `for` or `for...of` |
| Shared `fill` | `new Array(3).fill([])` | `Array.from({ length: 3 }, () => [])` |
| Falsy | `0 \|\| 50` is `50` | `0 ?? 50` is `0` |
| `typeof null` | `'object'` | `value !== null` check |
| `var` in loops | all closures see the last value | `let` |

### D2. New syntax, piece by piece

- **`Array.from({ length: n }, fn)`.** The object `{ length: n }` looks like "an array-like thing with n slots". The second argument is a function that `Array.from` calls once per slot, with `(value, index)`, and whose return value fills that slot. Because the function runs again for every slot, `() => []` gives **n different arrays**. (To return an object literal from an arrow, wrap it in parentheses: `() => ({ count: 0 })`.)
- **`10n` and `BigInt(x)`.** A trailing `n` makes a BigInt literal. `BigInt('123')` converts text exactly. `BigInt(1.5)` is a `RangeError`, because a fraction is not a whole number. `Number.isSafeInteger(x)` tells whether a number is still exact.
- **`value ?? fallback`.** Gives `fallback` only when `value` is `null` or `undefined`.
- **`index in array`.** `true` when that slot holds an item (even `undefined`), `false` for a hole.
- **`Object.is(a, b)`.** Like `===`, except `Object.is(NaN, NaN)` is `true` and `Object.is(0, -0)` is `false`.

### D3. Rules and their reasons

1. **Say what you mean.** `sort()` means "as text", `||` means "falsy", `==` means "after converting". Use the tool whose meaning is the one you want.
2. **Round-off is normal.** Computed decimals differ in the last digit, so "equal" needs a tolerance.
3. **One literal is one object.** Create per-slot containers inside a function that runs once per slot.
4. **Do not change what you are looping over** unless you can say exactly what the loop will see.

## E. Code examples

### Example 1: A numeric sort that leaves the caller's array alone

**Problem in words.** Return a list of numbers in increasing order, without changing the list the caller passed in.

**Plan.** Copy the array, sort the copy with a comparator that subtracts, and return the copy.

```js
function sortedNumbers(values) {
  const copy = [...values];
  copy.sort((a, b) => a - b);
  return copy;
}

const scores = [10, 9, 1];
console.log('default sort:', [...scores].sort().join(' '));
console.log('safe sort:   ', sortedNumbers(scores).join(' '));
console.log('input kept:  ', scores.join(' '));
```

```output
default sort: 1 10 9
safe sort:    1 9 10
input kept:   10 9 1
```

**Line by line.**

1. `const copy = [...values];` makes a new array, so sorting it cannot reach the caller's array.
2. `(a, b) => a - b` returns a negative number when `a` should come first, zero for a tie and a positive number when `b` should come first, so the sort uses numbers, not text.
3. `[...scores].sort()` is the trap on purpose: with no comparator, `10` becomes the text `'10'`, which sorts before `'9'`.
4. The last line prints the original order, proving that the copy protected it.

### Example 2: Comparing numbers that might be decimals, `NaN` or `-0`

**Problem in words.** Write `sameNumber(a, b)` that says whether two computed numbers "are the same answer": decimals within a tiny tolerance, two `NaN` values counting as the same, and `-0` equal to `0`.

**Plan.** Handle the `NaN` pair first, because subtraction cannot compare it. Otherwise measure the gap and accept a very small one.

```js
function sameNumber(a, b) {
  if (Number.isNaN(a) && Number.isNaN(b)) {
    return true; // two failed calculations count as the same answer
  }
  return Math.abs(a - b) < 1e-9;
}

console.log(0.1 + 0.2 === 0.3, sameNumber(0.1 + 0.2, 0.3));
console.log(NaN === NaN, sameNumber(NaN, NaN));
console.log(Object.is(Math.round(-0.4), 0), sameNumber(Math.round(-0.4), 0));
```

```output
false true
false true
false true
```

**Line by line.**

1. `Number.isNaN(a) && Number.isNaN(b)` is the reliable way to ask "are both `NaN`?". `a === NaN` would never be `true`.
2. `Math.abs(a - b) < 1e-9` ignores the invisible last-digit error. `1e-9` means one billionth.
3. Output line one: plain `===` says `false` for `0.1 + 0.2` against `0.3`; the tolerance check says `true`.
4. Output line three: `Object.is` sees that `Math.round(-0.4)` is `-0`, yet `sameNumber` accepts it, because the gap between `-0` and `0` is `0`.

### Example 3: Parsing a list and building arrays that really exist

**Problem in words.** Turn a list of digit texts into numbers, and create a list of zeros. Compare the tempting versions with the safe ones.

**Plan.** Use `parseInt` with an explicit radix inside an arrow function. Build the zero list with `Array.from`, which fills every slot.

```js
function parseDigits(texts) {
  return texts.map((text) => parseInt(text, 10));
}

function makeFilled(count, value) {
  return Array.from({ length: count }, () => value);
}

console.log(['7', '8', '9'].map(parseInt));
console.log(parseDigits(['7', '8', '9']));
console.log(new Array(3).map(() => 0));
console.log(makeFilled(3, 0));
```

```output
[ 7, NaN, NaN ]
[ 7, 8, 9 ]
[ <3 empty items> ]
[ 0, 0, 0 ]
```

**Line by line.**

1. `.map(parseInt)` hands `parseInt` the pair (`'8'`, `1`). Radix `1` does not exist, so the answer is `NaN`; see Dry run 1.
2. `(text) => parseInt(text, 10)` accepts only the item, and passes the radix we chose.
3. `new Array(3).map(() => 0)` runs the callback zero times, because there are no items. The result has three holes, which Node prints as `<3 empty items>`.
4. `Array.from({ length: count }, () => value)` calls its function once for each of the `count` slots, so every slot gets a real value.

### Example 4: Shared rows

**Problem in words.** Make a 2 by 2 grid of dots, put an `X` in the top-left cell, and show that the tempting construction changes two rows.

**Plan.** Build one grid with `new Array(2).fill(row)` (one row array stored twice) and one with `Array.from`, which makes a fresh row per slot.

```js
function makeGrid(rows, columns, startValue) {
  return Array.from({ length: rows }, () => new Array(columns).fill(startValue));
}

const shared = new Array(2).fill(new Array(2).fill('.'));
const fresh = makeGrid(2, 2, '.');
shared[0][0] = 'X';
fresh[0][0] = 'X';

console.log(shared.map((row) => row.join('')).join('/'));
console.log(fresh.map((row) => row.join('')).join('/'));
```

```output
X./X.
X./..
```

**Line by line.**

1. `new Array(2).fill('.')` is safe for the **cells**: a string is a primitive, so each cell holds its own copy.
2. `new Array(2).fill(row)` stores the same row arrow in both slots, so `shared[0]` and `shared[1]` are one array and the `X` appears twice.
3. In `makeGrid`, the arrow function runs once per row, so each row is a new array.
4. `.map((row) => row.join('')).join('/')` prints each row as text, with `/` between rows.

### Example 5: Falsy defaults and `typeof null`

**Problem in words.** Return a volume setting, using `50` when none was given, but keep a volume of `0`. Then decide whether a value is a real record (an object that is neither `null` nor an array).

**Plan.** Use `??` for the default. For the record test, check `typeof`, then rule out `null` and arrays.

```js
function volumeWrong(volume) {
  return volume || 50;
}

function volumeRight(volume) {
  return volume ?? 50;
}

function isPlainRecord(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

console.log(volumeWrong(0), volumeRight(0), volumeRight(undefined));
console.log(typeof null, typeof [], typeof NaN);
console.log(isPlainRecord(null), isPlainRecord([]), isPlainRecord({ volume: 0 }));
```

```output
50 0 50
object object number
false false true
```

**Line by line.**

1. `volume || 50` replaces any falsy volume, so a real `0` becomes `50`. `volume ?? 50` replaces only `null` and `undefined`.
2. The second output line shows three `typeof` surprises: `null` and an array both claim to be `'object'`, and `NaN` claims to be a number.
3. `typeof value === 'object'` alone would let `null` through, and the next property access would crash with a `TypeError`. `!Array.isArray(value)` removes arrays.

## F. Manual dry runs

### Dry run 1: `['1', '2', '3'].map(parseInt)`

`map` calls its function as `callback(item, index, array)`. `parseInt` reads only the first two, treating the index as the radix.

```js
console.log(['1', '2', '3'].map(parseInt).join(' '));
```

```output
1 NaN NaN
```

| Step | item | index (becomes the radix) | The call | Result | Why |
|---|---|---|---|---|---|
| 1 | `'1'` | 0 | `parseInt('1', 0)` | 1 | radix 0 means "use 10" |
| 2 | `'2'` | 1 | `parseInt('2', 1)` | NaN | there is no base-1 number system |
| 3 | `'3'` | 2 | `parseInt('3', 2)` | NaN | base 2 has only the digits 0 and 1 |

The first answer is right by luck, which is how this bug survives testing.

### Dry run 2: Closures created with `var`

```js
const functions = [];
for (var i = 0; i < 3; i += 1) {
  functions.push(() => i);
}
console.log(functions.map((fn) => fn()).join(' '));
```

```output
3 3 3
```

| Step | What runs | The one variable `i` | Functions stored |
|---|---|---|---|
| 1 | `var i = 0;` the test `0 < 3` passes | 0 | none |
| 2 | push a function that will read `i` later | 0 | 1 |
| 3 | `i += 1`, test `1 < 3` passes, push | 1 | 2 |
| 4 | `i += 1`, test `2 < 3` passes, push | 2 | 3 |
| 5 | `i += 1`, test `3 < 3` fails, the loop ends | 3 | 3 |
| 6 | `functions.map((fn) => fn())` calls each function | 3 | each returns the current `i`, which is 3 |

With `let i`, each round has its own variable, and the output is `0 1 2`.

### Dry run 3: Why `'10'` sorts before `'9'`

```js
console.log('10' < '9', '1' < '10', '1' < '9');
console.log([10, 9, 1].sort().join(' '));
```

```output
true true true
1 10 9
```

| Pair of texts | Compare position by position | Result |
|---|---|---|
| `'10'` against `'9'` | position 0: `'1'` (character code 49) against `'9'` (code 57), the first difference decides | `'10'` goes first |
| `'1'` against `'10'` | `'1'` has no more characters while `'10'` does: the shorter text is a prefix, so it goes first | `'1'` goes first |
| `'1'` against `'9'` | position 0: `'1'` (49) against `'9'` (57) | `'1'` goes first |

So the text order is `'1'`, `'10'`, `'9'`, which printed back as numbers is `1 10 9`.

## G. Common mistakes

### Mistake 1: Sorting numbers without a comparator

**What you will see:** `[100, 25, 3]` comes back as `[100, 25, 3]`, apparently "unsorted".

```js
console.log([100, 25, 3].sort());
console.log([100, 25, 3].sort((a, b) => a - b));
```

```output
[ 100, 25, 3 ]
[ 3, 25, 100 ]
```

**Why.** As text, `'100'` < `'25'` < `'3'`.

**Fix.** Always pass `(a, b) => a - b` (or `b - a` for biggest first).

### Mistake 2: Testing for `NaN` with `===`

**What you will see:** a check that never fires.

```js
const result = 0 / 0;
console.log(result === NaN, Number.isNaN(result));
```

```output
false true
```

**Why.** `NaN` is not equal to anything. **Fix.** `Number.isNaN(result)`.

### Mistake 3: `||` for defaults

**What you will see:** a legitimate `0`, `''` or `false` replaced by the default.

```js
const settings = { volume: 0, muted: false };
console.log(settings.volume || 50, settings.muted || true);
console.log(settings.volume ?? 50, settings.muted ?? true);
```

```output
50 true
0 false
```

**Why.** `||` replaces everything falsy. **Fix.** Use `??` when `0`, `''` and `false` are real answers.

### Mistake 4: `new Array(n).fill([])`

**What you will see:** pushing into one row changes every row.

```js
const rows = new Array(3).fill([]);
rows[0].push('x');
console.log(JSON.stringify(rows));
```

```output
[["x"],["x"],["x"]]
```

**Why.** `fill` stored one array three times. **Fix.** `Array.from({ length: 3 }, () => [])`.

### Mistake 5: `.map(parseInt)`

**What you will see:** `[1, NaN, NaN]` from a list of digit texts (Dry run 1). **Why.** `map` passes the index, and `parseInt` uses it as the radix. **Fix.** `texts.map((text) => parseInt(text, 10))`, or `texts.map(Number)` for clean numbers (`Number` ignores extra arguments).

### Mistake 6: Trusting `typeof x === 'object'`

**What you will see:** `TypeError: Cannot convert undefined or null to object`, because `Object.keys(value)` ran on a `null` that passed the check.

**Why.** `typeof null` is `'object'`. **Fix.** Add `value !== null`.

### Mistake 7: Expecting `-0` to equal `0` in a test

**What you will see:** a failing `assert.equal` that prints two values that look identical.

```js
const assert = require('node:assert/strict');
try {
  assert.equal(Math.round(-0.4), 0);
} catch (error) {
  console.log(error.name);
}
```

```output
AssertionError
```

**Why.** Strict `assert.equal` compares with `Object.is`, which tells `-0` from `0`. **Fix.** Return a plain `0` (for example `result === 0 ? 0 : result`).

### Mistake 8: Removing while looping forward

**What you will see:** one match survives.

```js
const numbers = [1, 1, 2];
for (let i = 0; i < numbers.length; i += 1) {
  if (numbers[i] === 1) {
    numbers.splice(i, 1);
  }
}
console.log(numbers.join(' '));
```

```output
1 2
```

**Why.** After `splice(0, 1)` the second `1` slides into slot 0 and `i` moves on to slot 1. **Fix.** Loop backwards, or build a new array of the items you keep.

## H. Guided exercises

### Guided exercise 1: Predict the output

Write down what each line prints before you run it.

```js
console.log([3, 20, 100].sort());
console.log(0 || 'a', 0 ?? 'a');
console.log(typeof null, NaN === NaN);
console.log(Math.round(-1.5), Math.round(1.5));
```

<details>
<summary>Check your answer</summary>

```output
[ 100, 20, 3 ]
a 0
object false
-1 2
```

The default sort orders the texts `'100'`, `'20'`, `'3'`. `||` replaces the `0` but `??` keeps it. `Math.round(-1.5)` is `-1` because a tie goes toward positive infinity, while `1.5` goes to `2`.

</details>

### Guided exercise 2: Write the safe utility

Write `countNaNs(values)` that returns how many items of an array are `NaN`. The array may also hold texts, `undefined` and `null`, and none of those count.

<details>
<summary>Check your answer</summary>

```js
function countNaNs(values) {
  let count = 0;
  for (const value of values) {
    if (Number.isNaN(value)) {
      count += 1;
    }
  }
  return count;
}

console.log(countNaNs([1, NaN, 'hello', undefined, NaN, null]));
```

```output
2
```

`Number.isNaN` is `true` only for the real `NaN`. The global `isNaN` would also count `'hello'` and `undefined`, and `value === NaN` would count none, so this input exposes both mistakes.

</details>

### Guided exercise 3: Fix the shared cards

Each of the three cards should have its own `points`, but changing one changes all three. Fix it.

```js
const cards = new Array(3).fill({ points: 0 });
cards[0].points = 5;
console.log(cards[1].points);
```

<details>
<summary>Check your answer</summary>

It prints `5` because `fill` stored one object in all three slots. Build each card inside a function that runs once per slot:

```js
const cards = Array.from({ length: 3 }, () => ({ points: 0 }));
cards[0].points = 5;
console.log(cards[1].points);
```

```output
0
```

The parentheses around `{ points: 0 }` tell JavaScript that the braces are an object, not the body of the arrow function.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). Every problem asks for a small safe utility and gives tests that expose the trap. Problems 01 to 20 isolate one trap each, 21 to 30 add edge cases, 31 to 40 bring in money, negatives, BigInt and in-place changes, and 41 to 50 combine several traps in short DSA-style tasks, ending with a clean-up pipeline for messy data.

Suggested pacing: do **01 to 10**, then re-read section G. Do **11 to 20**, then take a break, then **21 to 30**, and finish with **31 to 50** one or two at a time. Before you open a solution, write your own test that fails for the naive version.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can predict what `[10, 9, 1].sort()` returns and write the numeric version.
- [ ] I can explain why `0.1 + 0.2 !== 0.3` and compare decimals with a tolerance or in whole cents.
- [ ] I can test for `NaN` correctly and say why `indexOf` cannot find it but `includes` can.
- [ ] I can detect and remove a `-0`, and say where one comes from.
- [ ] I can use `BigInt` beyond `Number.MAX_SAFE_INTEGER` and say what happens when it mixes with numbers.
- [ ] I can say what `['1', '2', '3'].map(parseInt)` returns and write the safe version.
- [ ] I can create arrays with no holes and with independent rows or cards.
- [ ] I can change an array during a loop without skipping items or looping forever.
- [ ] I can choose between `||` and `??`, and write a record check that handles `null` and arrays.
- [ ] I can predict what `var` and `let` closures created in a loop return.

## K. Revision

### Recap

Most JavaScript surprises are rules you can learn: `sort()` compares text, `==` converts, decimals are approximations, `NaN` is not equal to itself, there are two zeros, integers stop being exact past 9,007,199,254,740,991, and `map` overwrites the radix of `parseInt`. Arrays have holes, `for...in` yields text keys, `fill` shares one object, and changing an array during a loop upsets the loop. `0` and `''` are falsy but not missing, `typeof null` is `'object'`, and `var` shares one variable across a loop. For each trap, write a safe function and a test that fails when the trap is present.

### Rules to remember

- Numbers need `sort((a, b) => a - b)`, on a copy.
- Use `===`; compare decimals with a tolerance or work in whole cents.
- `Number.isNaN(x)`, never `x === NaN` or the global `isNaN`.
- `-0 === 0` is `true`, but `Object.is(-0, 0)` is `false`; return a plain `0`.
- BigInt does not mix with numbers; convert from the original text.
- `parseInt(text, 10)` inside an arrow function; `Math.trunc` for numbers.
- `Math.round` sends ties toward positive infinity; write your own rule for negatives.
- `Array.from({ length: n }, () => ...)` builds filled, independent slots.
- `for...in` is for object keys; use `for` or `for...of` on arrays.
- `??` means "missing"; `||` means "falsy". `typeof null` is `'object'`.
- `let` gives each loop round its own variable; `var` shares one.

### Self-test

**1.** What does `[5, 25, 100].sort()` return, and what is the one-line fix?

<details>
<summary>Answer</summary>

`[100, 25, 5]`, because the items are compared as text. The fix is `.sort((a, b) => a - b)`, which returns `[5, 25, 100]`.

</details>

**2.** After `const values = [1, NaN, 3];`, what are `values.indexOf(NaN)` and `values.includes(NaN)`, and which function reliably finds the position?

<details>
<summary>Answer</summary>

`indexOf` gives `-1` (it compares with `===`, and `NaN === NaN` is `false`), and `includes` gives `true`. To find the position, loop over the array and test each item with `Number.isNaN(item)`.

</details>

**3.** Why does `['10', '10', '10'].map(parseInt)` return `[10, NaN, 2]`, and how do you fix it?

<details>
<summary>Answer</summary>

`map` passes the index as the second argument, so the calls are `parseInt('10', 0)` (radix 0 means 10, giving 10), `parseInt('10', 1)` (no base 1, giving `NaN`) and `parseInt('10', 2)` (binary `10`, giving 2). Fix: `.map((text) => parseInt(text, 10))`.

</details>

**4.** `const board = new Array(3).fill([0, 0]);` then `board[0][0] = 1;`. What does `board[2][0]` read, and why?

<details>
<summary>Answer</summary>

It reads `1`. `fill` stored the same inner array in all three slots, so `board[0]` and `board[2]` are one array. Build it with `Array.from({ length: 3 }, () => [0, 0])`.

</details>

**5.** A settings object has `{ retries: 0 }`. What does `settings.retries || 3` give, what does `settings.retries ?? 3` give, and which is right?

<details>
<summary>Answer</summary>

`||` gives `3` because `0` is falsy; `??` gives `0` because `0` is not `null` or `undefined`. If zero retries is a real choice, `??` is right.

</details>

**Previous:** [Recursion, the Call Stack and Base Cases](../11-recursion-and-the-call-stack/lesson.md) · **Next:** [Phase 3 checkpoint](../../assessments/phase-3-checkpoint.md)
