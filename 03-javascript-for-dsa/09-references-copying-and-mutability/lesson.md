# References, Copying and Mutability

> **Phase 3 · Topic 9 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Matrices and Two-Dimensional Arrays](../08-matrices-and-2d-arrays/lesson.md), which builds on [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Here is a four-line program in which nothing touches `scores` after it is created, and yet it grows:

```js
const scores = [70, 85];
const backup = scores;
backup.push(100);
console.log(scores);
```

```output
[ 70, 85, 100 ]
```

`backup` was meant to be a safe copy. It was not a copy at all. Bugs of exactly this shape cause many "my code is right but the answer is wrong" evenings, and they show up everywhere:

- **In real programs.** An undo button must keep an old version of the document while the new one changes. A shopping-cart function that quietly edits the list it was given breaks every other screen that shows that list. A game that tries a move on a "copy" of the board and ruins the real board is the same bug.
- **In DSA.** A backtracking search stores each answer it finds, and storing the *same* working array over and over gives a result full of identical, wrong entries. Dynamic-programming tables built from one shared row, and a simulation step (such as Conway's Game of Life) that must read the old grid while writing a new one, depend on knowing what a copy is.
- **In interviews and tests.** "Is the input array still unchanged afterwards?" is a common hidden test, and `sort` and `reverse` change the array they are called on. Copying also costs time and memory, so it affects the complexity you report.

This lesson gives you one mental picture (variable boxes that hold either a value or an arrow to a shelf) and uses it to explain every behaviour above.

## B. Prerequisites

You should already understand:

- A variable is a labelled box, and `let b = a;` with numbers puts an independent copy in a new box ([Values and variables](../../01-javascript-fundamentals/01-values-and-variables/lesson.md)).
- A function's parameters are boxes filled by the caller, and `return` hands a value back ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- Arrays with `push`, `slice` and `map` ([Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)), and objects with nested objects and spread `{ ...card }` ([Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- Rows of a grid are arrays inside an array ([Matrices](../08-matrices-and-2d-arrays/lesson.md)).
- A function that calls itself on a smaller piece of the problem ([Recursion intuition](../../02-logic-building/08-recursion-intuition/lesson.md)), needed only for deep copies.
- `Map`, `Set` and `assert` as used in earlier practice files.

## C. Explanation from zero

### C1. A box holds either a value or an arrow

In the first lesson a variable was a labelled box holding one value. For numbers, strings, booleans, `undefined` and `null` (the **primitive** values) that picture is exactly right: the value itself sits in the box, and it can never be edited, only replaced by a different value.

Arrays and objects are different. They can be large and they can be edited after they are made, so the computer keeps each one on a **shelf** in memory and the variable's box holds a note with the shelf address. That note is a **reference** (this course also calls it an **arrow**). In diagrams below, `@1`, `@2` are shelf addresses.

```text
  let price = 20;                    const scores = [70, 85];

  +---------+                        +---------+
  | price   |  20                    | scores  | ----------+
  +---------+                        +---------+           v
  the value is in the box                              @1 [ 70 | 85 ]
                                     the box holds an arrow to the shelf
```

Analogy: a sticky note that says `20` versus a sticky note that says "Shelf 12". Whoever holds the second note must walk to the shelf to see what is there.

### C2. Copying a box copies the note

`const b = a;` always means "put a copy of what is in box `a` into box `b`." With a primitive, the copy is the value, so the two boxes become independent. With an array, the copy is the **arrow**, so there is still only one array, now with two names. Two names for one thing are called **aliases**, and changing the thing through either name is called **aliasing** when it surprises someone.

```text
  const b = a;   where a holds 5          const b = a;   where a holds an arrow

  a [ 5 ]    b [ 5 ]                      a [ -> @1 ] ----+
  two separate values                                     +--> @1 [ 70 | 85 ]
                                          b [ -> @1 ] ----+
                                          one array, two names
```


### C3. Functions share, too

A parameter is a box filled by copying what the caller passed in. If the argument is an array, the parameter receives the same arrow. Inside the function there are two very different things you can do:

1. **Go to the shelf and change the thing** (`scores[0] = 1`, `scores.push(5)`). Everyone holding that arrow sees the change, including the caller.
2. **Put a different arrow in your own box** (`scores = [0, 0]`). Only the function's box changes; the caller's box still points at the old array.

Analogy: you give a friend your home address. They can walk in and repaint the living room (kind 1), or write a different address on their own note (kind 2), which leaves your house alone.

A function that changes data it was handed is **mutating** it (**mutation** means changing a thing in place). A function that leaves its arguments alone and **returns a new value** is called **pure** when it also uses nothing from outside and prints nothing. Pure functions are predictable: the same input gives the same output, and nothing else changes.

### C4. `const` seals the note, not the shelf

`const scores = [70, 85];` forbids `scores = somethingElse;` because that would replace the note. It does **not** stop `scores.push(100)`, which edits the shelf item while the note keeps the same address. `const` locks the variable, never the thing it points at.

### C5. Identity versus equality

For primitives, `===` asks "same value?". For arrays and objects, `===` asks "same arrow?", which is called **identity**: are these two names for one shelf item? Two separate shelf items with identical contents are *equal in content* but not *identical*:

```js
const first = [1];
const second = [1];
const third = first;
console.log(first === second, first === third);
console.log(first[0] === second[0], JSON.stringify(first) === JSON.stringify(second));
```

```output
false true
true true
```

`first === second` is `false` because they are two shelf items, even though both look like `[1]`. Analogy: two houses built from the same plan are not the same house. To ask whether *contents* match you must compare the inside, piece by piece (you will write such helpers in the practice problems). In tests, `assert.deepEqual` compares contents and `assert.equal` (which is `===`) compares identity. The same rule explains why `[[1]].includes([1])` is `false`, and why a `Set` or `Map` treats two equal-looking arrays as two different keys.

### C6. Shallow copies: a folder of shortcuts

To get a second, independent array you copy it: `array.slice()` or `[...array]`; for an object, `{ ...card }`. Each makes a **new shelf item** and copies **the items inside it, one level deep**. That is a **shallow copy**.

If the items inside are primitives, the copy is fully independent. If an item inside is itself an array or object, what gets copied is its **arrow**, so the inner thing is shared. Analogy: copy a folder of desktop shortcuts. You now have a second folder, but every shortcut still opens the same original file.

```text
  const copy = { ...trip };

  trip [ -> @1 ]   @1 { name: 'Rome', days: 4, packing: -> @2 }
                                                         |
  copy [ -> @3 ]   @3 { name: 'Rome', days: 4, packing: -+ }       @2 [ 'passport' ]
                   new card, but its packing arrow points at the SAME @2
```

Changing `copy.name` is safe (a top-level line). Changing `copy.packing.push(...)` goes through the shared arrow and changes `trip` too. Grids have the same trap in the most common form: a grid is an array of row arrays, so `[...grid]` is a new outer array holding the **same rows**.

### C7. Deep copies

A **deep copy** copies every level, so nothing is shared with the original. There are three ways:

- **`structuredClone(value)`**, built into modern JavaScript. It copies nested arrays, objects, `Map`, `Set` and dates, handles shared and circular references, and throws an error for things that cannot be copied, such as functions.
- **Write the recursion yourself.** Make a new array; for each item, copy it by calling yourself if it is an array or object, or reuse it if it is a primitive. Example 4 does this.
- **`JSON.parse(JSON.stringify(value))`**, a well-known shortcut for plain data. It is lossy: `undefined` and functions vanish, `NaN` becomes `null`, a date becomes text, and a circular structure throws. Prefer `structuredClone`.

A deep copy costs time and memory proportional to everything copied, so do not make one when a shallow copy is enough.

### C8. Mutating or returning: pick one

Every operation either changes the thing it was called on or returns something new. Never guess which.

| Changes the array itself | Returns a new array and leaves the original alone |
|---|---|
| `push`, `pop`, `shift`, `unshift`, `splice`, `sort`, `reverse`, `fill` | `slice`, `concat`, `map`, `filter`, spread `[...a]` |

(Modern JavaScript also has non-mutating twins: `toSorted()`, `toReversed()`, `toSpliced()` and `with(index, value)`. Older environments lack them, so copy-then-change is the portable habit.) A function you write should follow one rule: either **change its argument and return nothing** (a name like `shuffleInPlace` says so), or **return a new value and change nothing**. A function that does both, such as changing the array and also returning it, invites callers to believe they received a copy.

### C9. `Object.freeze`: a lock on one level

`Object.freeze(thing)` locks `thing`: its properties cannot be added, removed or changed. Two details surprise people. First, the lock is **shallow**: an array inside a frozen object stays editable. Second, in ordinary (sloppy) mode a forbidden change **silently does nothing**; only in **strict mode** (a function whose first line is the text `'use strict';`) does it throw a `TypeError`. Freezing is a safety net for catching accidental changes, not a way to make copies.

## D. Syntax and rules

### D1. The copy toolbox

| Tool | Makes | Depth | Notes |
|---|---|---|---|
| `array.slice()` | new array | shallow | `slice(2)` copies from index 2 on |
| `[...array]` | new array | shallow | extra items allowed: `[0, ...array, 9]` |
| `Array.from(array)` | new array | shallow | also builds arrays from a `Set` |
| `{ ...object }` | new object | shallow | later lines win: `{ ...card, age: 31 }` |
| `Object.assign({}, a, b)` | new object | shallow | copies `a` then `b` into the first argument |
| `structuredClone(value)` | new structure | deep | throws `DataCloneError` for functions |
| `JSON.parse(JSON.stringify(v))` | new structure | deep, lossy | plain data only |

Piece by piece, for the two pieces of new syntax:

- **`...` (spread).** Inside `[ ]` it means "write every item of this array here"; inside `{ }` it means "write every line of this object here". The brackets create the new shelf item. You met object spread already.
- **`Object.assign(target, ...sources)`** copies the lines of each source into `target` **and changes `target`**, then returns it. That is why the first argument is written as a fresh `{}`. `Object.assign(defaults, overrides)` would edit `defaults`.

### D2. Telling things apart

| Question | Tool |
|---|---|
| Is it an array? | `Array.isArray(value)` |
| Is it an object that can hold other things? | `typeof value === 'object' && value !== null` (`typeof null` is also `'object'`) |
| Same shelf item? | `a === b` |
| Same contents? | compare piece by piece, or `assert.deepEqual(a, b)` in tests |

### D3. Rules and their reasons

1. **Assignment copies the box's content**: a value for a primitive, an arrow for an array or object. That is why one is independent and the other shared.
2. **Spread, `slice` and `Object.assign` copy one level.** They copy what is directly inside, and that might be an arrow.
3. **To change part of a nested structure without touching the original, copy each level on the path to the change** and reuse the untouched branches (Practice problems 32, 33 and 43).
4. **When saving a growing working array in a results list, save a copy** (`results.push([...working])`), or every entry will be the same array.

## E. Code examples

### Example 1: A function that changes its caller's array, and one that does not

**Problem in words.** Add 5 bonus points to every exam score. Write one version that changes the array it receives and one that returns a new array, then see what each does to the caller's data.

**Plan.** The in-place version assigns into each slot of the array it was given. The returning version builds a new array and leaves the argument alone.

```js
function addBonusInPlace(scores, bonus) {
  for (let i = 0; i < scores.length; i += 1) {
    scores[i] = scores[i] + bonus;
  }
}

function withBonus(scores, bonus) {
  const result = [];
  for (const score of scores) {
    result.push(score + bonus);
  }
  return result;
}

const exam = [70, 85, 92];
const curved = withBonus(exam, 5);
console.log('exam:  ', exam);
console.log('curved:', curved);

addBonusInPlace(exam, 5);
console.log('exam after the in-place version:', exam);
```

```output
exam:   [ 70, 85, 92 ]
curved: [ 75, 90, 97 ]
exam after the in-place version: [ 75, 90, 97 ]
```

**Line by line.**

1. `scores[i] = scores[i] + bonus;` goes to the shelf item the parameter points at and overwrites a slot. The caller's `exam` points at the same item, so the caller sees it.
2. `const result = [];` creates a brand-new shelf item that only this function knows about, and `result.push(score + bonus);` fills it. The argument is only read.
3. `return result;` hands back the arrow to the new array. `withBonus` is pure: same input, same output, nothing else changed.
4. After `withBonus(exam, 5)`, `exam` is still `[70, 85, 92]`. After `addBonusInPlace(exam, 5)` it has changed, and that function returns nothing.

### Example 2: Alias, shallow copy and deep copy side by side

**Problem in words.** Make three "copies" of a trip card, change each one, and see which changes leak into the original.

**Plan.** `alias` copies only the arrow, `{ ...trip }` makes a shallow copy, and `structuredClone` makes a deep copy. Change a top-level line through each, then change the inner `packing` array through the shallow and deep ones. Finish with identity checks.

```js
const trip = { name: 'Rome', days: 4, packing: ['passport'] };

const alias = trip;
const shallow = { ...trip };
const deep = structuredClone(trip);

alias.name = 'Paris';
shallow.days = 7;
shallow.packing.push('camera');
deep.packing.push('umbrella');

console.log('trip:   ', trip);
console.log('shallow:', shallow);
console.log('deep:   ', deep);
console.log(trip === alias, trip === shallow, trip === deep);
console.log(trip.packing === shallow.packing, trip.packing === deep.packing);
```

```output
trip:    { name: 'Paris', days: 4, packing: [ 'passport', 'camera' ] }
shallow: { name: 'Rome', days: 7, packing: [ 'passport', 'camera' ] }
deep:    { name: 'Rome', days: 4, packing: [ 'passport', 'umbrella' ] }
true false false
true false
```

**Line by line.**

1. `const alias = trip;` copies the arrow: one card, two names. `{ ...trip }` makes a new card whose `packing` line copies the arrow to the inner array. `structuredClone(trip)` makes a new card **and** a new inner array.
2. `alias.name = 'Paris';` changed the one shared card, so `trip.name` is `'Paris'`.
3. `shallow.days = 7;` changed only the shallow card's own line, so `trip.days` is still 4.
4. `shallow.packing.push('camera');` followed the shared arrow, so `trip.packing` also has `'camera'`.
5. `deep.packing.push('umbrella');` changed only the deep copy's own array.
6. The last two lines confirm it: only `alias` is identical to `trip`, and only the shallow copy shares the `packing` array.

### Example 3: Copying a grid: lazy versus real

**Problem in words.** Put an `X` in one copy of a board and an `O` in another, without damaging `board`. Compare `[...board]` with a row-by-row copy.

**Plan.** `[...board]` copies the outer array only. `board.map((row) => [...row])` copies the outer array and each row.

```js
const board = [
  ['.', '.'],
  ['.', '.'],
];
const lazyCopy = [...board];
const realCopy = board.map((row) => [...row]);

lazyCopy[0][1] = 'X';
realCopy[1][0] = 'O';

console.log('board:   ', board);
console.log('lazyCopy:', lazyCopy);
console.log('realCopy:', realCopy);
console.log(board[0] === lazyCopy[0], board[0] === realCopy[0]);
```

```output
board:    [ [ '.', 'X' ], [ '.', '.' ] ]
lazyCopy: [ [ '.', 'X' ], [ '.', '.' ] ]
realCopy: [ [ '.', '.' ], [ 'O', '.' ] ]
true false
```

**Line by line.**

1. `[...board]` makes a new outer array whose slots hold the **same row arrows** as `board`.
2. `board.map((row) => [...row])` collects a fresh copy of every row into a new outer array.
3. `lazyCopy[0][1] = 'X';` follows the shared row arrow, so `board` shows the `X` too.
4. `realCopy[1][0] = 'O';` changes a row nobody else holds, so `board` is untouched.
5. The last line shows why: `board[0] === lazyCopy[0]` is `true` (one row, two holders) and `board[0] === realCopy[0]` is `false`.

A grid's cells are primitives, so copying the rows is enough. A grid of objects would need one more level.

### Example 4: A deep copy written by hand

**Problem in words.** Copy a list that may contain lists inside lists, to any depth, so that nothing is shared.

**Plan.** Make an empty new array. For each item: if it is an array, copy it by calling this same function; otherwise it is a primitive, so reuse it. Stop when there are no more inner arrays.

```js
function copyNested(list) {
  const copy = [];
  for (const item of list) {
    if (Array.isArray(item)) {
      copy.push(copyNested(item));
    } else {
      copy.push(item);
    }
  }
  return copy;
}

const nested = [1, [2, [3, 4]], 5];
const nestedCopy = copyNested(nested);
nestedCopy[1][1].push(99);

console.log(nested);
console.log(nestedCopy);
console.log(nested[1] === nestedCopy[1]);
```

```output
[ 1, [ 2, [ 3, 4 ] ], 5 ]
[ 1, [ 2, [ 3, 4, 99 ] ], 5 ]
false
```

**Line by line.**

1. `const copy = [];` is the new shelf item for this level, and `Array.isArray(item)` asks whether an item is an arrow to an array.
2. `copy.push(copyNested(item));` is the recursive step: the inner array gets its own new array, so its contents are copied too. An array with no inner arrays makes no further calls, which ends the recursion.
3. `copy.push(item);` reuses a primitive, which cannot be shared in a harmful way.
4. `nestedCopy[1][1].push(99);` changes an inner array that exists only in the copy, so `nested` still reads `[3, 4]` there.

### Example 5: `Object.freeze` is silent, shallow, and not a copy

**Problem in words.** Freeze a card and see what happens when code tries to change it in sloppy mode, in strict mode, and through an inner array.

**Plan.** Write two tiny functions, one sloppy and one with `'use strict';`, and call both on a frozen card. Then change the inner array and ask `Object.isFrozen`.

```js
function renameSloppy(card) {
  card.name = 'Zed';
}

function renameStrict(card) {
  'use strict';
  card.name = 'Zed';
}

const card = Object.freeze({ name: 'Maya', tags: ['a'] });

renameSloppy(card);
console.log('after the sloppy rename:', card.name);

try {
  renameStrict(card);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}

card.tags.push('b');
console.log(card.tags, Object.isFrozen(card), Object.isFrozen(card.tags));
```

```output
after the sloppy rename: Maya
TypeError: Cannot assign to read only property 'name' of object '#<Object>'
[ 'a', 'b' ] true false
```

**Line by line.**

1. `Object.freeze({ ... })` locks the card and returns the same card, so `card` holds the frozen card.
2. `renameSloppy(card)` tries to assign and silently fails: the name is still `'Maya'`.
3. `renameStrict(card)` has `'use strict';` as its first line, so the same assignment throws a `TypeError`, which the `catch` prints.
4. `card.tags.push('b')` works, because the lock covers only the card's own lines. `Object.isFrozen(card.tags)` is `false`, confirming the lock was one level deep.

## F. Manual dry runs

A memory dry run needs one extra column: what each **shelf item** holds. Give every array or object its own address (`@1`, `@2`) the moment it is created.

### Dry run 1: Alias, then a real copy

```js
const a = [1, 2];
const b = a;
b.push(3);
const c = [...a];
c.push(4);
console.log(a, b, c);
```

```output
[ 1, 2, 3 ] [ 1, 2, 3 ] [ 1, 2, 3, 4 ]
```

| Step | Line | `a` | `b` | `c` | `@1` | `@2` |
|---|---|---|---|---|---|---|
| 1 | `const a = [1, 2];` | -> @1 | (none) | (none) | `[1, 2]` | |
| 2 | `const b = a;` | -> @1 | -> @1 | (none) | `[1, 2]` | |
| 3 | `b.push(3);` | -> @1 | -> @1 | (none) | `[1, 2, 3]` | |
| 4 | `const c = [...a];` | -> @1 | -> @1 | -> @2 | `[1, 2, 3]` | `[1, 2, 3]` |
| 5 | `c.push(4);` | -> @1 | -> @1 | -> @2 | `[1, 2, 3]` | `[1, 2, 3, 4]` |

Step 2 copied an arrow, so no new address appears. Step 4 created `@2`, so step 5 leaves `@1` alone.

### Dry run 2: A function that replaces versus one that changes

```js
function drop(list) {
  list.pop();
  list = [];
}
const a = [1, 2, 3];
drop(a);
console.log(a);
```

```output
[ 1, 2 ]
```

| Step | What happens | `a` | `list` | `@1` | `@2` |
|---|---|---|---|---|---|
| 1 | `const a = [1, 2, 3];` | -> @1 | (none) | `[1, 2, 3]` | |
| 2 | the call `drop(a)` fills the parameter `list` with a copy of the arrow | -> @1 | -> @1 | `[1, 2, 3]` | |
| 3 | `list.pop();` goes to the shelf and removes the last item | -> @1 | -> @1 | `[1, 2]` | |
| 4 | `list = [];` makes a new array and stores its arrow **in the parameter box only** | -> @1 | -> @2 | `[1, 2]` | `[]` |
| 5 | the call ends and `list` disappears | -> @1 | (gone) | `[1, 2]` | (unreachable) |

`pop` changed the thing, so the caller sees it. `list = [];` changed only the function's own note, so the caller never sees `@2`.

### Dry run 3: `copyNested([1, [2, 3]])`

| Step | Call | `item` | What it does | Value built |
|---|---|---|---|---|
| 1 | `copyNested([1, [2, 3]])` starts | | creates `copy` = `[]` (outer) | `[]` |
| 2 | outer loop | `1` | not an array, so push `1` | `[1]` |
| 3 | outer loop | `[2, 3]` | an array, so call `copyNested([2, 3])` | |
| 4 | inner call starts | | creates its own `copy` = `[]` | `[]` |
| 5 | inner loop | `2`, then `3` | not arrays, so push both | `[2, 3]` |
| 6 | inner call returns | | hands back a **new** array `[2, 3]` | |
| 7 | outer loop continues | | pushes the returned new array | `[1, [2, 3]]` |
| 8 | outer call returns | | the result shares no array with the input | `[1, [2, 3]]` |

## G. Common mistakes

### Mistake 1: Believing `const b = a;` makes a copy

**What you will see:** changing `b` changes `a`, with no error.

```js
const original = [1, 2, 3];
const copy = original;
copy[0] = 99;
console.log(original);
```

```output
[ 99, 2, 3 ]
```

**Why.** Assignment copies the arrow. There is only one array.

**Fix.** Make a real copy: `const copy = [...original];` or `original.slice()`.

### Mistake 2: Expecting `const` to make data read-only

**What you will see:** no error when you push into a `const` array, but an error when you reassign it.

```text
const list = [1];
list.push(2);     // works: the shelf item changes
list = [1, 2];    // TypeError: Assignment to constant variable.
```

**Why.** `const` locks the box, not the shelf item.

**Fix.** For a locked object use `Object.freeze` (shallow), or write code that never mutates it.

### Mistake 3: A shallow copy of nested data

**What you will see:** a change to an inner array or object leaks into the original (Example 2). A grid made with `[...grid]` shares every row, and `Array(3).fill([])` is the same bug in another spelling: `fill` puts the **same** array arrow into all three slots.

**Why.** Spread, `slice` and `Object.assign` copy one level.

**Fix.** Copy every level that you will change: `grid.map((row) => [...row])`, or use `structuredClone(grid)`.

### Mistake 4: Comparing arrays or objects with `===`

**What you will see:** two equal-looking arrays compare as `false`, and `includes` and `indexOf` cannot find an array you built by hand.

```js
const points = [[1, 2], [3, 4]];
console.log(points.includes([1, 2]), points.indexOf([3, 4]));
```

```output
false -1
```

**Why.** `===`, `includes`, `indexOf` and `Set` all compare identity for arrays and objects.

**Fix.** Compare contents yourself, element by element, or turn each item into a comparable key such as `` `${x},${y}` ``.

### Mistake 5: Changing a function's argument by accident

**What you will see:** the caller's array changes after calling a helper that was only supposed to return something. The usual culprits are `sort`, `reverse`, `splice` and `push` on a parameter, and a `map` whose callback edits the objects it receives.

```js
function cheapest(prices) {
  const sorted = prices.sort((a, b) => a - b);
  return sorted[0];
}

const prices = [30, 10, 20];
console.log(cheapest(prices), prices);
```

```output
10 [ 10, 20, 30 ]
```

**Why.** `sort` reorders the array it is called on and returns that same array, so `sorted` is an alias, not a copy.

**Fix.** Copy first: `[...prices].sort(...)`, or avoid sorting when a loop that tracks the minimum is enough.

### Mistake 6: Pushing the same working array into a results list

**What you will see:** a list of results in which every entry looks the same (the final state of the working array).

```js
const working = [];
const snapshots = [];
for (let i = 1; i <= 3; i += 1) {
  working.push(i);
  snapshots.push(working);
}
console.log(snapshots);
```

```output
[ [ 1, 2, 3 ], [ 1, 2, 3 ], [ 1, 2, 3 ] ]
```

**Why.** Each `push` stored the same arrow, so `snapshots` holds one array three times.

**Fix.** Store a copy: `snapshots.push([...working]);` gives `[ [ 1 ], [ 1, 2 ], [ 1, 2, 3 ] ]`.

### Mistake 7: Trusting a freeze to do more than it does

**What you will see:** after `Object.freeze(config)`, `config.mode = 'fast'` does nothing and prints no error, while `config.options.push(...)` still works.

**Why.** In sloppy mode a forbidden write is silently ignored, and the freeze covers one level only (Example 5).

**Fix.** Use `'use strict';` while testing so violations throw, and freeze inner objects too (Practice problem 31).

## H. Guided exercises

### Guided exercise 1: Predict the output

What does this program print? Draw the boxes and addresses before you decide.

```js
const a = [1, 2, 3];
const b = a;
const c = a.slice();
b.push(4);
c.push(5);
function drop(list) {
  list.pop();
  list = [];
}
drop(a);
console.log(a, b, c);
```

<details>
<summary>Check your answer</summary>

It prints `[ 1, 2, 3 ] [ 1, 2, 3 ] [ 1, 2, 3, 5 ]`.

| Line | `a` | `b` | `c` | `@1` | `@2` |
|---|---|---|---|---|---|
| `const a`, `const b` | -> @1 | -> @1 | | `[1, 2, 3]` | |
| `const c = a.slice();` | -> @1 | -> @1 | -> @2 | `[1, 2, 3]` | `[1, 2, 3]` |
| `b.push(4);` | -> @1 | -> @1 | -> @2 | `[1, 2, 3, 4]` | `[1, 2, 3]` |
| `c.push(5);` | -> @1 | -> @1 | -> @2 | `[1, 2, 3, 4]` | `[1, 2, 3, 5]` |
| `drop(a)`: `list.pop()` | -> @1 | -> @1 | -> @2 | `[1, 2, 3]` | `[1, 2, 3, 5]` |

`list = [];` affects only the parameter box, so `a` and `b` (both `@1`) end as `[1, 2, 3]`.

</details>

### Guided exercise 2: Fix the shared scores

Both players should start with their own scores, but changing one changes the other. Fix it.

```js
const startScores = [0, 0];
const playerOne = { name: 'Ana', scores: startScores };
const playerTwo = { name: 'Ben', scores: startScores };
playerOne.scores[0] = 10;
console.log(playerTwo.scores[0]);
```

<details>
<summary>Check your answer</summary>

It prints `10` because both players hold the arrow to `startScores`. Give each player a copy:

```js
const startScores = [0, 0];
const playerOne = { name: 'Ana', scores: [...startScores] };
const playerTwo = { name: 'Ben', scores: [...startScores] };
playerOne.scores[0] = 10;
console.log(playerTwo.scores[0]);
```

```output
0
```

The scores are numbers, so a shallow copy of the array is enough.

</details>

### Guided exercise 3: Make it pure

`addItem` should return the cart with the item added, but callers complain that their old cart changed too. Rewrite it without changing its argument.

```js
function addItem(cart, item) {
  cart.push(item);
  return cart;
}
```

<details>
<summary>Check your answer</summary>

```js
function addItem(cart, item) {
  return [...cart, item];
}

const before = ['apple'];
const after = addItem(before, 'pear');
console.log(before, after);
```

```output
[ 'apple' ] [ 'apple', 'pear' ]
```

`[...cart, item]` builds a new array holding the old items and then the new one, so the argument is never touched. The original also returned the array it mutated, which made it look like a copy.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). Problems 01 to 10 each isolate one idea, 11 to 30 add reasoning (content equality, shared parts, grids, snapshots), and 31 to 50 combine ideas (deep freeze, path copying, a purity checker, deep copy and equality by hand, linked chains, a Game of Life step).

Suggested pacing: do **01 to 10**, then re-read section G. Draw the boxes and addresses on paper for every problem from **11** on. Do **21 to 30** after a break, then **31 to 50** one or two at a time, trying each without hints first.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can draw variable boxes and shelf addresses for a short program and say which names are aliases.
- [ ] I can predict what a function does to its caller's array or object, and tell "change the thing" from "replace my own note".
- [ ] I can explain why `const list = []` still allows `list.push(1)`.
- [ ] I can say why `[1] === [1]` is `false`, and write a function that compares two arrays by content.
- [ ] I can make a shallow copy of an array or object with three different tools, and say what each shares.
- [ ] I can find the level at which a copy stops being independent, and fix it with `map`, `structuredClone` or a hand-written copy.
- [ ] I can list which array methods mutate and which return a new array.
- [ ] I can rewrite a mutating function as a pure one, and the other way round.
- [ ] I can explain what `Object.freeze` does, what it does not do, and when it throws.
- [ ] I can save snapshots of a changing array without saving the same array repeatedly.

## K. Revision

### Recap

A variable box holds a primitive value directly, but for an array or object it holds a **reference**, an arrow to a shelf item. Assigning or passing copies the arrow, so two names can share one thing (aliasing) and a function can change its caller's data. `const` locks the box, not the thing. `===` on objects compares identity, not contents. `slice`, spread and `Object.assign` make **shallow** copies that still share nested items; `structuredClone` or recursion makes a **deep** copy. A good function either changes its argument and returns nothing, or returns a new value and changes nothing. `Object.freeze` is a shallow lock that fails silently outside strict mode.

### Rules to remember

- Arrays and objects are reached through arrows. `b = a` copies the arrow; primitives are copied by value.
- `const` locks the variable, never the thing it points at.
- Inside a function, `list.push(...)` changes the caller's array, but `list = [...]` does not.
- `===`, `includes`, `indexOf`, `Set` and `Map` compare arrays and objects by identity.
- Spread, `slice` and `Object.assign` copy one level. Copy every level you will change.
- `sort`, `reverse`, `splice`, `push`, `pop`, `shift`, `unshift` and `fill` change the array itself.
- Save `[...working]`, not `working`, when taking snapshots.
- `Object.freeze` is shallow, and silent unless `'use strict'` is on.

### Self-test

**1.** After `const a = [1, 2]; const b = a; b.push(3);`, what is `a`, and why?

<details>
<summary>Answer</summary>

`a` is `[1, 2, 3]`. `const b = a;` copied the arrow, so both names reach one array, and `push` changed it.

</details>

**2.** What does `[1, 2] === [1, 2]` evaluate to, and what would you write to compare their contents?

<details>
<summary>Answer</summary>

It is `false`: each literal creates a new array and `===` compares identity. To compare contents, check the lengths and then each pair of items at the same index (or use `assert.deepEqual` in a test).

</details>

**3.** Does `const list = [1];` stop `list.push(2)`? Does it stop `list = [1, 2]`?

<details>
<summary>Answer</summary>

It does not stop `list.push(2)`, which edits the array the box points at. It does stop `list = [1, 2]`, which would replace the arrow: `TypeError: Assignment to constant variable.`

</details>

**4.** `const copy = { ...card };` where `card.tags` is an array. If you run `copy.tags.push('x')`, does `card.tags` change? Name one way to avoid that.

<details>
<summary>Answer</summary>

Yes. Spread copied the arrow to `tags`, so both cards share the array. Use `structuredClone(card)`, or copy that level too: `{ ...card, tags: [...card.tags] }`.

</details>

**5.** After `const locked = Object.freeze({ list: [1] });`, what happens on `locked.list.push(2)` and on `locked.list = []`?

<details>
<summary>Answer</summary>

`locked.list.push(2)` works, because the freeze is shallow. `locked.list = []` silently does nothing in sloppy mode and throws a `TypeError` in strict mode.

</details>

**Previous:** [Matrices and Two-Dimensional Arrays](../08-matrices-and-2d-arrays/lesson.md) · **Next:** [Reusable Helpers and Function Composition](../10-helpers-and-function-composition/lesson.md)
