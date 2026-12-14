# References, Copying and Mutability: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Matrices and Two-Dimensional Arrays](../08-matrices-and-2d-arrays/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Say, for any line of code, whether a variable box holds a **value** or an **arrow**, and draw the boxes and shelf addresses.
- Predict how **aliases** behave, and what a function can and cannot change in its caller's data.
- Tell **identity** (`===` on arrays and objects) from **equality of contents**, and write the content comparison yourself.
- Make **shallow copies** (`slice`, spread, `Array.from`, `Object.assign`) and **deep copies** (`structuredClone`, hand-written recursion), and know which level each one shares.
- Write **mutating** and **pure** functions on purpose, and test that a function leaves its input unchanged.
- Use `Object.freeze` correctly: shallow, silent outside strict mode, and extended by recursion.
- Update grids, nested records and linked chains without damaging the original, and copy only what changes.
- Save **snapshots** (prefixes, history, results) without storing one array many times.

## The concept in brief

A variable box holds a primitive value directly, but for an array or object it holds a **reference**, an arrow to an item on a shelf. `const b = a;` copies the box's content, so for arrays and objects it makes a second name for the same item (an **alias**). Passing an argument does the same, so a function can change its caller's data. `===` on arrays and objects asks "same item?", not "same contents?". `slice`, spread and `Object.assign` copy one level, so nested arrays and objects stay shared (a **shallow copy**); `structuredClone` or recursion copies every level (a **deep copy**). `const` locks the box, `Object.freeze` locks one level of the item, and neither makes a copy. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const b = a;                  copies the content of box a (a value, or an arrow)
a === b                       primitives: same value?   arrays/objects: same item?
[...list]  list.slice()       new array, same items (shallow)
{ ...card }                   new object, same lines (shallow); later lines win
Object.assign({}, a, b)       new object; the FIRST argument is changed and returned
structuredClone(value)        deep copy; throws DataCloneError for functions
Object.freeze(thing)          locks one level; silent in sloppy mode, TypeError under 'use strict'
Object.isFrozen(thing)        true or false
Array.isArray(value)          is this an array?
```

Changes the array itself: `push pop shift unshift splice sort reverse fill`. Returns something new: `slice concat map filter` and spread.

**Testing references.** Content checks use `assert.deepEqual(actual, expected)`. Identity checks use `assert.equal(a, b)` (same item) and `assert.notEqual(a, b)` (different items). To prove a function did not touch its input, build the input, call the function, then assert the input still has its old contents. A solution that needs strict mode starts with `'use strict';` as the **very first line**, above the `assert` line.

## Worked examples

### Worked Example 1: A Sorted Copy

**Restate the task.** Write `cheapestFirst(prices)` that returns the prices in increasing order, for a caller who will still need the original order.

**Inputs and output.** Input: `prices`, an array of numbers. Output: a **new** array sorted from smallest to largest. The input must keep its order.

**Solve it by hand first.** For `[30, 10, 20]` the answer is `[10, 20, 30]`. The trap: `sort` reorders the array it is called on and returns that same array, so `prices.sort(...)` would also scramble the caller's data.

**Plan in pseudocode.**

```text
copy = a new array with the same items as prices
sort the copy (the copy is ours to change)
return the copy
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function cheapestFirst(prices) {
  const copy = [...prices];
  copy.sort((a, b) => a - b);
  return copy;
}

const prices = [30, 10, 20];
const sorted = cheapestFirst(prices);
assert.deepEqual(sorted, [10, 20, 30]);
assert.deepEqual(prices, [30, 10, 20]); // the input keeps its order
assert.notEqual(sorted, prices); // and the answer is a different array
console.log('cheapestFirst works');
```

```output
cheapestFirst works
```

**Trace of the call.** `@1` is the caller's array and `@2` is the copy.

| Step | Line | `prices` | `copy` | `@1` | `@2` |
|---|---|---|---|---|---|
| 1 | call `cheapestFirst(prices)` | -> @1 | (none) | `[30, 10, 20]` | |
| 2 | `const copy = [...prices];` | -> @1 | -> @2 | `[30, 10, 20]` | `[30, 10, 20]` |
| 3 | `copy.sort((a, b) => a - b);` | -> @1 | -> @2 | `[30, 10, 20]` | `[10, 20, 30]` |
| 4 | `return copy;` hands back the arrow `@2` | -> @1 | -> @2 | `[30, 10, 20]` | `[10, 20, 30]` |

**Testing habit to copy.** The second `assert` checks the input after the call. A function can return the right answer and still have damaged its argument.

### Worked Example 2: Independent Rows

**Restate the task.** A student wrote `Array(3).fill([])` to make three empty rows, and every row filled up at once. Diagnose it, then write `makeIndependentRows(count)` that returns `count` separate empty arrays.

**Diagnose by asking about identity.** If rows are independent, no two of them are the same array. Test that directly:

```js
const bad = Array(3).fill([]);
bad[0].push('x');
console.log(bad);
console.log(bad[0] === bad[1]);
```

```output
[ [ 'x' ], [ 'x' ], [ 'x' ] ]
true
```

`fill` was handed **one** arrow and stored that same arrow in all three slots, so there is one row with three names.

**Plan in pseudocode.**

```text
rows = []
repeat count times:
    add a brand-new empty array (a fresh [] each time)
return rows
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function makeIndependentRows(count) {
  const rows = [];
  for (let i = 0; i < count; i += 1) {
    rows.push([]); // the literal [] runs again on every pass, so each row is a new array
  }
  return rows;
}

const good = makeIndependentRows(3);
good[0].push('x');
assert.deepEqual(good, [['x'], [], []]);
assert.equal(new Set(good).size, 3); // three different arrays
assert.deepEqual(makeIndependentRows(0), []);
console.log('makeIndependentRows works');
```

```output
makeIndependentRows works
```

**Why this shape?** Each time the loop body runs, the literal `[]` creates a new shelf item. `new Set(good).size` counts distinct arrows, which is a quick identity test you can reuse.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, E and G.
2. **Do the problems in order.** Problems 01 to 10 each isolate one idea. Later problems reuse them.
3. **For every problem:**
   - Read the description and examples. **Draw the boxes and shelf addresses** for the example before you type.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one assertion per example. Add an assertion that the **input is unchanged** whenever the problem says it must be.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Open the matching solution only after a passing version or an honest attempt, and compare the dry-run table with your own drawing.
4. **Tick the Practice status boxes** as you go.
5. **Reading a failure.** When `assert.equal` on two arrays says `Values have same structure but are not reference-equal`, the contents match but the arrows differ (use `assert.deepEqual` to compare contents). An unexpected change in the *original* means you changed a shared item.
6. **Problems 10, 20, 31 and 50 involve strict mode.** Their solutions use `'use strict';` (as the first line of the file, or inside one function) so that a forbidden change throws instead of being ignored.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Copy by Value | Beginner | primitives are copied by value |
| 2 | Two Names, One Array | Beginner | an alias shares the array |
| 3 | Same Array or Not? | Beginner | identity with `===` |
| 4 | Make a Real Copy | Beginner | shallow copy of an array |
| 5 | Copy a Card | Beginner | shallow copy of an object |
| 6 | Const Is Not Frozen | Beginner | `const` allows changing contents |
| 7 | Change the Caller's Array | Beginner | an in-place (mutating) function |
| 8 | Leave the Caller's Array Alone | Beginner | a function that returns a new array |
| 9 | Which Methods Change the Array? | Beginner | mutating versus non-mutating methods |
| 10 | Freeze a Card | Beginner | `Object.freeze` and `Object.isFrozen` |
| 11 | Copy and Override | Beginner | spread, then override a line |
| 12 | Spread in the Middle | Beginner | spread inside an array literal |
| 13 | Same Contents? | Beginner | content equality of flat arrays |
| 14 | Identical, Equal or Different? | Beginner | identity checked before content |
| 15 | Empty the Caller's Array | Beginner | change the thing, not your own box |
| 16 | Fix the Shared Tags | Beginner | a shared constant array inside objects |
| 17 | Four Ways to Copy | Beginner | equivalent shallow-copy tools |
| 18 | Merge Without Changing | Beginner | `Object.assign` changes its first argument |
| 19 | Count the Distinct Rows | Beginner | counting different arrows with a `Set` |
| 20 | Did the Rename Work? | Beginner | frozen objects, try and catch |
| 21 | Detect Sharing | Basic | identity of a nested value |
| 22 | Copy One Level Deeper | Basic | copying the level you will change |
| 23 | Which Rows Are Shared? | Basic | finding shared rows in a grid copy |
| 24 | Count the Copied Items | Basic | the cost of spreading inside a loop |
| 25 | Swap Without Touching the Original | Basic | copy first, then change the copy |
| 26 | Remove Without Mutating | Basic | removal that returns a new array |
| 27 | The map That Mutates | Basic | a callback that edits shared objects |
| 28 | Includes Fails on Arrays | Basic | identity versus content when searching |
| 29 | Snapshots Over Time | Basic | storing a copy, not the same object |
| 30 | Copy on the Way In | Basic | defensive deep copy of an argument |
| 31 | Freeze All the Way Down | Intermediate | recursive `deepFreeze` |
| 32 | Update a Nested Field | Intermediate | copying the path to a change |
| 33 | Copy Only the Row That Changes | Intermediate | sharing unchanged rows |
| 34 | Lights Out Move | Intermediate | a pure grid update with neighbours |
| 35 | Did It Mutate My Input? | Intermediate | testing for hidden mutation |
| 36 | What the JSON Copy Loses | Intermediate | limits of the JSON round trip |
| 37 | Hand-Made Deep Copy | Intermediate | recursion over arrays and objects |
| 38 | Prefix Snapshots | Intermediate | growing one array, saving copies |
| 39 | Which Keys Changed? | Intermediate | shallow change detection by identity |
| 40 | Copy Once, Mutate the Copy | Intermediate | one copy instead of many |
| 41 | Deep Equality by Hand | Medium | recursive content comparison |
| 42 | Copy That Keeps the Shape | Medium | deep copy with shared parts and cycles |
| 43 | Set a Value at a Path | Medium | path copying with any depth |
| 44 | Game of Life Generation | Medium | read the old grid, build a new one |
| 45 | Clone a Chain | Medium | copying linked nodes |
| 46 | Clone with Shortcuts | Medium | old-to-new map for extra arrows |
| 47 | Leaf Key Paths | Medium | saving copies of a working path |
| 48 | Count the Shared Objects | Medium | finding aliasing inside a structure |
| 49 | Try, Then Commit or Roll Back | Medium | edit a deep copy, keep the original safe |
| 50 | Immutable Todo Actions | Medium | pure updates that share what is unchanged |

## Problems

### Problem 01: Copy by Value

- **Difficulty:** Beginner
- **Concepts:** primitives, `let`, copying a number into a second box
- **Problem description:** A number is stored directly in its box, so copying it into a second box gives two independent boxes. In `copyThenChangeNumber`, store `start` in a `let` box named `original`, copy that box into a `const` box named `copy`, then add 10 to `original`. Return both final values as a two-item array `[original, copy]` so the caller can see that changing one box left the other alone.
- **Input:** `start`, a number.
- **Output:** an array of two numbers: the final `original`, then `copy`.
- **Constraints:** `start` is any finite number.
- **Example:**

  ```text
  Input:  copyThenChangeNumber(5)
  Output: [15, 5]
  Input:  copyThenChangeNumber(0)
  Output: [10, 0]
  ```

- **Explanation:** `copy` received the number 5 when the copy was made. Adding 10 later changed only the `original` box, so the two boxes end as 15 and 5.
- **Hints:**
  - **Hint 1:** A number sits directly in its box. What happens to the second box when you change the first?
  - **Hint 2:** The box that changes needs `let`. The copy is never changed, so `const` fits it.
  - **Hint 3:** In order: put `start` in `original`, put `original` into `copy`, add 10 to `original`, return a two-item array with `original` first and `copy` second.
- **Starter code:**

  ```js
  function copyThenChangeNumber(start) {
    // TODO: copy start into two boxes, change only one, return [original, copy]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Two Names, One Array

- **Difficulty:** Beginner
- **Concepts:** alias, reference copy, `push` through a second name
- **Problem description:** Assigning an array to a new variable copies only the arrow, so both names reach one array. In `pushThroughAlias`, make a second name for `numbers` (a new `const` box), push `extra` onto the array **through the second name**, and return `numbers.length` read through the first name. The caller's array is meant to grow here: this problem shows the effect on purpose.
- **Input:** `numbers`, an array of numbers (it will be changed), and `extra`, a number.
- **Output:** the length of `numbers` after the push. The caller's array also ends with `extra` as its last item.
- **Constraints:** `numbers` may be empty.
- **Example:**

  ```text
  Input:  const list = [1, 2, 3]; pushThroughAlias(list, 4)
  Output: 4        (and list is now [1, 2, 3, 4])
  Input:  const empty = []; pushThroughAlias(empty, 9)
  Output: 1        (and empty is now [9])
  ```

- **Explanation:** The second name points at the same shelf item as `numbers`, so pushing through it adds the item to the one array both names share, and the length read through `numbers` counts it.
- **Hints:**
  - **Hint 1:** After you copy the variable, how many arrays exist on the shelf?
  - **Hint 2:** `push` goes to the shelf item and changes it, whichever name you used to get there.
  - **Hint 3:** Create the second name from `numbers`, call `push` on the second name, then return the length of `numbers`.
- **Starter code:**

  ```js
  function pushThroughAlias(numbers, extra) {
    // TODO: make a second name, push extra through it, return numbers.length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Same Array or Not?

- **Difficulty:** Beginner
- **Concepts:** identity, `===` on arrays
- **Problem description:** Two arrays can look identical and still be two different shelf items. Write `isSameArray` so that it returns `true` only when both parameters point at the **very same** array, and `false` for two separate arrays, even if their contents match. This is the question a debugger asks when a "copy" turns out to share data.
- **Input:** `first` and `second`, both arrays.
- **Output:** `true` or `false`.
- **Constraints:** both inputs are arrays (possibly empty).
- **Example:**

  ```text
  Input:  const a = [1, 2]; isSameArray(a, a)
  Output: true
  Input:  isSameArray([1, 2], [1, 2])
  Output: false
  ```

- **Explanation:** In the first call both parameters hold the arrow to `a`. In the second call each array literal creates its own shelf item, so the arrows differ.
- **Hints:**
  - **Hint 1:** Each `[1, 2]` you write creates a new array, even if another one looks the same.
  - **Hint 2:** For arrays, strict equality compares the arrows, not the contents.
  - **Hint 3:** Return the answer to the question "is `first` strictly equal to `second`?".
- **Starter code:**

  ```js
  function isSameArray(first, second) {
    // TODO: return true only when both names point at the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Make a Real Copy

- **Difficulty:** Beginner
- **Concepts:** shallow copy of an array, `slice`, spread
- **Problem description:** Write `copyArray` so that it returns a **new** array holding the same items as `numbers`. Changing the returned array afterwards must never change the original. Plain assignment (`const copy = numbers;`) would copy only the arrow, so you need a tool that builds a second shelf item.
- **Input:** `numbers`, an array of numbers.
- **Output:** a new array with the same items in the same order.
- **Constraints:** the input may be empty and must not be changed.
- **Example:**

  ```text
  Input:  copyArray([1, 2, 3])
  Output: [1, 2, 3]     (a different array from the input)
  Input:  copyArray([])
  Output: []            (a different empty array)
  ```

- **Explanation:** The result equals the input in content but is not the same array, so pushing onto it leaves the input unchanged.
- **Hints:**
  - **Hint 1:** What do you need to create so that there are two arrays instead of one?
  - **Hint 2:** The lesson names two tools: the `slice` method and spread inside square brackets.
  - **Hint 3:** Return either the result of calling `slice` with no arguments, or an array literal that spreads `numbers` into it.
- **Starter code:**

  ```js
  function copyArray(numbers) {
    // TODO: return a new array with the same items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Copy a Card

- **Difficulty:** Beginner
- **Concepts:** shallow copy of an object, object spread
- **Problem description:** A card is an object such as `{ name: 'Ana', age: 30 }`. Write `copyCard` so that it returns a new card with the same lines. Changing a line of the copy must not change the original card.
- **Input:** `card`, an object whose lines are a string `name` and a number `age`.
- **Output:** a new object with the same `name` and `age`.
- **Constraints:** the input must not be changed.
- **Example:**

  ```text
  Input:  copyCard({ name: 'Ana', age: 30 })
  Output: { name: 'Ana', age: 30 }     (a different object)
  Input:  const c = copyCard(card); c.age = 31;
  Output: card.age is still 30
  ```

- **Explanation:** Spreading the lines into a new pair of curly braces builds a second card. The lines are numbers and strings, so nothing inside is shared.
- **Hints:**
  - **Hint 1:** The same problem as the array copy, but the shape is curly braces.
  - **Hint 2:** Spread works inside `{ }` too: three dots followed by the object.
  - **Hint 3:** Return a new object literal whose only content is the spread of `card`.
- **Starter code:**

  ```js
  function copyCard(card) {
    // TODO: return a new object with the same lines as card
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Const Is Not Frozen

- **Difficulty:** Beginner
- **Concepts:** `const` and arrays, `push` on a `const` array
- **Problem description:** A `const` box cannot be pointed at a different array, but the array on the shelf can still grow. In `growConstList`, declare `const list = []`, use a loop to push the numbers `1, 2, ..., count` onto it, and return it. Writing `list = [1, 2]` instead would stop with `TypeError: Assignment to constant variable.`, because that tries to put a new arrow in the sealed box. `push` does not touch the box at all.
- **Input:** `count`, a whole number.
- **Output:** a new array holding `1` up to `count`, in order.
- **Constraints:** `0 <= count <= 1000`.
- **Example:**

  ```text
  Input:  growConstList(3)
  Output: [1, 2, 3]
  Input:  growConstList(0)
  Output: []
  ```

- **Explanation:** The `const` box always holds the arrow to the same array. Each `push` makes that array longer, so the list grows without the box ever changing.
- **Hints:**
  - **Hint 1:** `const` seals the box that holds the arrow. The array on the shelf is a separate thing.
  - **Hint 2:** A `for` loop from 1 up to `count`, calling `push` on each pass.
  - **Hint 3:** Create an empty array in a `const` box, repeat for each number from 1 to `count` pushing that number, then return the array.
- **Starter code:**

  ```js
  function growConstList(count) {
    // TODO: build the list 1..count in a const array using push
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Change the Caller's Array

- **Difficulty:** Beginner
- **Concepts:** mutating function, in-place change, returning nothing
- **Problem description:** Some functions are meant to change the data they receive. Write `doubleInPlace` so that every item of `numbers` is replaced by twice its value **inside the same array**. The function returns nothing: the changed array is the result. The words "InPlace" in the name warn every caller that their array will change.
- **Input:** `numbers`, an array of numbers. It is changed by the call.
- **Output:** nothing (`undefined`). After the call, the caller's array holds the doubled values.
- **Constraints:** the array may be empty. Do not create a second array.
- **Example:**

  ```text
  Input:  const list = [1, 2, 3]; doubleInPlace(list)
  Output: undefined        (and list is now [2, 4, 6])
  Input:  const none = []; doubleInPlace(none)
  Output: undefined        (and none is still [])
  ```

- **Explanation:** The parameter and the caller's `list` share one array. Writing into its slots changes what the caller sees, so no `return` is needed.
- **Hints:**
  - **Hint 1:** You must write into the slots of the array you were given, not build a new one.
  - **Hint 2:** Loop over the indexes and assign to `numbers[i]`.
  - **Hint 3:** For each index from 0 to the last one, replace the item at that index with twice what it holds. Do not return anything.
- **Starter code:**

  ```js
  function doubleInPlace(numbers) {
    // TODO: double every item inside the same array; return nothing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Leave the Caller's Array Alone

- **Difficulty:** Beginner
- **Concepts:** pure function, returning a new array
- **Problem description:** This is the careful twin of the previous problem. Write `doubledCopy` so that it returns a **new** array holding twice each item of `numbers`, and leaves the array it was given exactly as it was. A function that never changes its inputs and depends only on them is called **pure**: the same call always gives the same answer, and nothing else in the program is affected.
- **Input:** `numbers`, an array of numbers (must not be changed).
- **Output:** a new array of the doubled values, in the same order.
- **Constraints:** the array may be empty.
- **Example:**

  ```text
  Input:  const list = [1, 2, 3]; doubledCopy(list)
  Output: [2, 4, 6]        (and list is still [1, 2, 3])
  Input:  doubledCopy([])
  Output: []
  ```

- **Explanation:** The result is a separate array, so the caller can keep using the original order and values.
- **Hints:**
  - **Hint 1:** Where will the doubled values live if you must not write into `numbers`?
  - **Hint 2:** Either start an empty array and `push` into it, or use `map`, which returns a new array.
  - **Hint 3:** Make a new array whose item at each position is twice the matching item of `numbers`, and return it. Never assign into `numbers`.
- **Starter code:**

  ```js
  function doubledCopy(numbers) {
    // TODO: return a new array of doubled values; do not change numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Which Methods Change the Array?

- **Difficulty:** Beginner
- **Concepts:** mutating versus non-mutating array methods
- **Problem description:** Knowing which array methods change the array they are called on is the first defence against surprise changes. Write `changesArrayInPlace` so that it receives a method name as text and returns `true` for the eight methods that change their array: `'push'`, `'pop'`, `'shift'`, `'unshift'`, `'splice'`, `'sort'`, `'reverse'` and `'fill'`. It returns `false` for any other text, such as `'slice'`, `'map'`, `'filter'`, `'concat'` or `'includes'`.
- **Input:** `methodName`, a string.
- **Output:** `true` or `false`.
- **Constraints:** match the name exactly (lowercase). Any string that is not one of the eight, including `''`, gives `false`.
- **Example:**

  ```text
  Input:  changesArrayInPlace('splice')
  Output: true
  Input:  changesArrayInPlace('slice')
  Output: false
  ```

- **Explanation:** `splice` removes or inserts items in the array it is called on. `slice` only reads, and returns a new array.
- **Hints:**
  - **Hint 1:** Keep the eight names somewhere, then ask whether the given name is one of them.
  - **Hint 2:** An array of strings can answer that with `includes`. Strings are primitives, so `includes` compares them by value.
  - **Hint 3:** Store the eight names in an array, and return whether `methodName` is among them.
- **Starter code:**

  ```js
  function changesArrayInPlace(methodName) {
    // TODO: return true only for the eight array-changing method names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Freeze a Card

- **Difficulty:** Beginner
- **Concepts:** `Object.freeze`, `Object.isFrozen`, strict mode
- **Problem description:** Freezing an object locks its own lines so that they can no longer be added, removed or changed. Write `freezeCard` so that it freezes the card with `Object.freeze` and returns the same card. Outside strict mode a forbidden change is silently ignored; in strict mode (a file whose first line is `'use strict';`) it throws a `TypeError`. The freeze is **shallow**: it locks only the card's own lines, not objects inside them.
- **Input:** `card`, an object.
- **Output:** the same object, now frozen.
- **Constraints:** do not make a copy; return the original object.
- **Example:**

  ```text
  Input:  const card = { name: 'Ana' }; const result = freezeCard(card);
  Output: result === card is true; Object.isFrozen(card) is true
  Input:  (in strict mode) card.name = 'Bo'
  Output: TypeError, and card.name is still 'Ana'
  ```

- **Explanation:** `Object.freeze` changes the object it is given and returns that same object, so no copy exists.
- **Hints:**
  - **Hint 1:** There is a built-in tool named after the idea.
  - **Hint 2:** `Object.freeze(thing)` locks the thing and returns it.
  - **Hint 3:** Call the freeze tool on `card`, then return `card`.
- **Starter code:**

  ```js
  function freezeCard(card) {
    // TODO: freeze the card and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Copy and Override

- **Difficulty:** Beginner
- **Concepts:** object spread, later lines win, not changing the original
- **Problem description:** A card holds a `name` and a `city`. Write `copyWithNewCity` so that it returns a **new** card with the same name and the given city. The original card must keep its old city. Spread copies the lines of an object, and a line written **after** the spread replaces the copied line of the same name.
- **Input:** `card`, an object with string lines `name` and `city`; `city`, the new city (a string).
- **Output:** a new card with the same `name` and the new `city`.
- **Constraints:** the input card must not be changed.
- **Example:**

  ```text
  Input:  copyWithNewCity({ name: 'Ana', city: 'Leeds' }, 'York')
  Output: { name: 'Ana', city: 'York' }     (the original still says Leeds)
  Input:  copyWithNewCity({ name: 'Bo', city: 'Rome' }, 'Rome')
  Output: { name: 'Bo', city: 'Rome' }      (a new card even though nothing changed)
  ```

- **Explanation:** The spread writes `name` and the old `city` into the new object, and the later `city` line overwrites the old one. Only the new object is touched.
- **Hints:**
  - **Hint 1:** You need a new object. Which tool builds one out of an old one?
  - **Hint 2:** Write the spread first, then the line you want to change.
  - **Hint 3:** Return an object literal that spreads `card` and then has a `city` line using the parameter.
- **Starter code:**

  ```js
  function copyWithNewCity(card, city) {
    // TODO: return a new card with the new city; do not change card
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Spread in the Middle

- **Difficulty:** Beginner
- **Concepts:** spread inside an array literal, returning a new array
- **Problem description:** Write `wrapWith` so that it returns a new array that starts with `first`, continues with every item of `list`, and ends with `last`. The array literal `[ ]` can hold several pieces side by side, and spread writes out all the items of an array at the spot where it appears. The input list must stay as it was.
- **Input:** `list`, an array; `first` and `last`, any values.
- **Output:** a new array with `first`, then the items of `list`, then `last`.
- **Constraints:** `list` may be empty and must not be changed.
- **Example:**

  ```text
  Input:  wrapWith([2, 3], 1, 4)
  Output: [1, 2, 3, 4]
  Input:  wrapWith([], 'a', 'b')
  Output: ['a', 'b']
  ```

- **Explanation:** The spread unpacks `[2, 3]` between the two single values, so the new array has four items, while the input array still has two.
- **Hints:**
  - **Hint 1:** An array literal is a list of pieces separated by commas.
  - **Hint 2:** Three dots in front of an array write its items one by one at that spot.
  - **Hint 3:** Return an array literal with three pieces in order: `first`, the spread of `list`, `last`.
- **Starter code:**

  ```js
  function wrapWith(list, first, last) {
    // TODO: return a new array: first, all items of list, last
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Same Contents?

- **Difficulty:** Beginner
- **Concepts:** equality of contents, comparing item by item
- **Problem description:** `===` on arrays asks "same shelf item?". Often the real question is "do they hold the same numbers in the same order?". Write `haveSameNumbers` so that it answers that. Compare the lengths first, then compare the items at each index. Do not use `JSON.stringify` or `assert.deepEqual` inside the function; the point is to write the comparison yourself.
- **Input:** `first` and `second`, arrays of numbers.
- **Output:** `true` if both arrays have the same length and the same number at every index, otherwise `false`.
- **Constraints:** flat arrays of numbers (no `NaN`, no nested arrays); either may be empty.
- **Example:**

  ```text
  Input:  haveSameNumbers([1, 2, 3], [1, 2, 3])
  Output: true
  Input:  haveSameNumbers([1, 2], [2, 1])
  Output: false
  ```

- **Explanation:** The first pair match at every index. The second pair has equal lengths but `1` differs from `2` at index 0, so the answer is `false`.
- **Hints:**
  - **Hint 1:** Arrays of different lengths can never have the same contents.
  - **Hint 2:** Loop over the indexes and compare `first[i]` with `second[i]`.
  - **Hint 3:** If the lengths differ, return `false`. For each index, if the two items differ, return `false`. If the loop finishes, return `true`.
- **Starter code:**

  ```js
  function haveSameNumbers(first, second) {
    // TODO: compare lengths, then compare item by item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Identical, Equal or Different?

- **Difficulty:** Beginner
- **Concepts:** identity versus equality of contents
- **Problem description:** Two cards can be the very same object, two separate objects with the same lines, or different. Write `describeRelation` so that it returns `'identical'` when both parameters point at the same card, `'equal'` when they are different cards with the same `name` and the same `age`, and `'different'` otherwise. Check identity first, because an object always equals itself.
- **Input:** `first` and `second`, objects with a string `name` and a number `age`.
- **Output:** one of the strings `'identical'`, `'equal'`, `'different'`.
- **Constraints:** both inputs are cards; the inputs must not be changed.
- **Example:**

  ```text
  Input:  const card = { name: 'Ana', age: 30 }; describeRelation(card, card)
  Output: 'identical'
  Input:  describeRelation(card, { name: 'Ana', age: 30 })
  Output: 'equal'
  Input:  describeRelation(card, { name: 'Ana', age: 31 })
  Output: 'different'
  ```

- **Explanation:** The first call compares a card with itself. The second compares two separate cards whose lines match. The third has a different age.
- **Hints:**
  - **Hint 1:** There are two different questions here. Which one is quicker to ask?
  - **Hint 2:** Strict equality on the two cards answers the identity question. Comparing `name` and `age` answers the content question.
  - **Hint 3:** If the two parameters are strictly equal, return `'identical'`. Otherwise, if both lines match, return `'equal'`. Otherwise return `'different'`.
- **Starter code:**

  ```js
  function describeRelation(first, second) {
    // TODO: return 'identical', 'equal' or 'different'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Empty the Caller's Array

- **Difficulty:** Beginner
- **Concepts:** changing the thing versus replacing your own box
- **Problem description:** Write `emptyOut` so that after the call, the array the caller passed in has no items. The same array object must end up empty. A tempting line is `list = [];`, but that creates a new array and stores its arrow in the **parameter box only**, so the caller's array keeps its items. You must change the array on the shelf. The function returns nothing.
- **Input:** `list`, an array (it is changed by the call).
- **Output:** nothing (`undefined`). The caller's array is empty afterwards.
- **Constraints:** do not replace the array; the original array object must be the one that ends up empty.
- **Example:**

  ```text
  Input:  const items = [1, 2, 3]; emptyOut(items)
  Output: undefined        (and items is now [], the same array)
  Input:  const none = []; emptyOut(none)
  Output: undefined        (and none is still [])
  ```

- **Explanation:** Removing items with a method such as `pop` edits the shared array, which the caller sees. Reassigning the parameter would only change the function's own note.
- **Hints:**
  - **Hint 1:** Which kind of change can the caller see: changing the array, or changing your own variable?
  - **Hint 2:** `pop` removes the last item and changes the array it is called on.
  - **Hint 3:** While the array still has items, remove the last one.
- **Starter code:**

  ```js
  function emptyOut(list) {
    // TODO: remove every item from the array you were given; do not reassign list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Shared Tags

- **Difficulty:** Beginner
- **Concepts:** a shared constant array, copying a default
- **Problem description:** Every new item should start with its own tag list holding `'new'`. The starter code keeps the default list in a constant and hands that same array to every item, so adding a tag to one item changes all of them (and the default itself). Fix `makeItem` so that each item gets its **own** array with the default contents. `DEFAULT_TAGS` must never change.
- **Input:** `name`, a string.
- **Output:** a new object `{ name, tags }` whose `tags` array is a fresh copy of `DEFAULT_TAGS`.
- **Constraints:** do not change the value of `DEFAULT_TAGS`; the tags are strings.
- **Example:**

  ```text
  Input:  const pen = makeItem('pen'); const ink = makeItem('ink'); pen.tags.push('sale');
  Output: ink.tags is ['new'], pen.tags is ['new', 'sale'], DEFAULT_TAGS is still ['new']
  Input:  makeItem('cup')
  Output: { name: 'cup', tags: ['new'] }
  ```

- **Explanation:** With the bug, `pen.tags`, `ink.tags` and `DEFAULT_TAGS` are one array, so a push through any of them shows up in all three.
- **Hints:**
  - **Hint 1:** How many tag arrays exist if two items both use `DEFAULT_TAGS`?
  - **Hint 2:** Treat `DEFAULT_TAGS` as a template. Each item needs its own copy, and the items are only strings, so a shallow copy is enough.
  - **Hint 3:** In the `tags` line, put a copy of `DEFAULT_TAGS` (spread it inside square brackets, or use `slice`) instead of the array itself.
- **Starter code:**

  ```js
  const DEFAULT_TAGS = ['new'];

  function makeItem(name) {
    // TODO: tags currently points at the shared DEFAULT_TAGS array; give each item its own copy
    return { name: name, tags: DEFAULT_TAGS };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Four Ways to Copy

- **Difficulty:** Beginner
- **Concepts:** equivalent shallow-copy tools, new array each time
- **Problem description:** The lesson lists several tools that make a shallow copy of an array. Write `fourCopies` so that it returns an array holding four separate copies of `numbers`, made in this order: `numbers.slice()`, `[...numbers]`, `Array.from(numbers)` and `numbers.concat()`. All four have the same contents as the input, yet no two of the five arrays (the input and the four copies) are the same array.
- **Input:** `numbers`, an array of numbers.
- **Output:** an array of four arrays, each equal in content to `numbers`.
- **Constraints:** `numbers` may be empty and must not be changed.
- **Example:**

  ```text
  Input:  fourCopies([1, 2])
  Output: [[1, 2], [1, 2], [1, 2], [1, 2]]     (four different arrays)
  Input:  fourCopies([])
  Output: [[], [], [], []]
  ```

- **Explanation:** Each tool builds its own shelf item. A `Set` holding the input and the four copies would have five entries, because a `Set` counts distinct arrays.
- **Hints:**
  - **Hint 1:** The four tools are all in the lesson's toolbox table.
  - **Hint 2:** `Array.from(x)` builds a new array from any list. `concat()` with nothing inside the parentheses returns a copy.
  - **Hint 3:** Return an array literal whose four items are the four expressions, in the order given.
- **Starter code:**

  ```js
  function fourCopies(numbers) {
    // TODO: return [slice copy, spread copy, Array.from copy, concat copy]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Merge Without Changing

- **Difficulty:** Beginner
- **Concepts:** `Object.assign` changes its first argument, merging into a new object
- **Problem description:** An app has default settings and a smaller object of overrides. Write `mergeSettings` so that it returns a **new** object with every line of `defaults`, where lines from `overrides` replace lines of the same name. Neither input may change. A trap: `Object.assign(defaults, overrides)` writes into `defaults`, its first argument, and returns it.
- **Input:** `defaults` and `overrides`, plain objects with primitive values.
- **Output:** a new merged object.
- **Constraints:** `overrides` may be empty; both inputs must stay as they were.
- **Example:**

  ```text
  Input:  mergeSettings({ theme: 'light', size: 12 }, { size: 14 })
  Output: { theme: 'light', size: 14 }      (defaults still says size 12)
  Input:  mergeSettings({ a: 1 }, {})
  Output: { a: 1 }                          (a new object, not defaults itself)
  ```

- **Explanation:** The new object receives the lines of `defaults` first, then the lines of `overrides`, so an override wins when both have the same name.
- **Hints:**
  - **Hint 1:** Which argument does `Object.assign` change?
  - **Hint 2:** Pass a fresh empty object as the first argument, or spread both objects into one literal.
  - **Hint 3:** Build one object literal that spreads `defaults` and then spreads `overrides`; later lines win.
- **Starter code:**

  ```js
  function mergeSettings(defaults, overrides) {
    // TODO: return a new object; do not change defaults or overrides
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count the Distinct Rows

- **Difficulty:** Beginner
- **Concepts:** identity of rows, `Set` of arrays, shared-row bug
- **Problem description:** A grid made with `Array(3).fill([])` looks like three empty rows, but it holds the **same** row three times. Write `countDistinctRows` so that it returns how many different row arrays the grid really contains, judged by identity and not by contents. A `Set` keeps one entry per distinct item, and for arrays "distinct" means "not the same array".
- **Input:** `grid`, an array of arrays.
- **Output:** a number.
- **Constraints:** `grid` may be empty; rows may be empty or have equal contents.
- **Example:**

  ```text
  Input:  const row = [0, 0]; countDistinctRows([row, row, row])
  Output: 1
  Input:  countDistinctRows([[0], [0], [0]])
  Output: 3
  Input:  countDistinctRows(Array(3).fill([]))
  Output: 1
  ```

- **Explanation:** In the first call all three slots hold one arrow. In the second, three separate literals create three arrays that merely look alike.
- **Hints:**
  - **Hint 1:** Rows with equal contents still count separately. Identical rows count once.
  - **Hint 2:** A `Set` treats two arrays as one entry only when they are the same array.
  - **Hint 3:** Put every row into a `Set` and return the size of the `Set`.
- **Starter code:**

  ```js
  function countDistinctRows(grid) {
    // TODO: return how many different row arrays the grid holds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Did the Rename Work?

- **Difficulty:** Beginner
- **Concepts:** frozen objects, silent failure, `try` and `catch`
- **Problem description:** Writing to a frozen object is silently ignored in ordinary code and throws a `TypeError` in strict mode. Write `tryRename` so that it tries `card.name = newName` and returns `true` if the card's name is now `newName`, or `false` if the rename could not happen. It must **never throw**, whichever mode the program runs in, so wrap the assignment in `try` and `catch` and then check what the card really holds.
- **Input:** `card`, an object with a string `name` (it may be frozen); `newName`, a string.
- **Output:** `true` or `false`.
- **Constraints:** do not copy the card; a successful rename changes the card itself.
- **Example:**

  ```text
  Input:  const card = { name: 'Ana' }; tryRename(card, 'Bo')
  Output: true        (and card.name is now 'Bo')
  Input:  tryRename(Object.freeze({ name: 'Ana' }), 'Bo')
  Output: false
  ```

- **Explanation:** For the plain card the assignment works. For the frozen card the write is ignored (or throws, in strict mode), so the name is not `'Bo'` afterwards.
- **Hints:**
  - **Hint 1:** A forbidden write can end in two ways: silently, or with an error. Your function must handle both.
  - **Hint 2:** Put the assignment inside `try`, and return `false` from `catch`. After the `try`, compare what the card holds with `newName`.
  - **Hint 3:** Try the assignment. If it throws, return `false`. If it did not throw, return whether `card.name` now equals `newName`.
- **Starter code:**

  ```js
  function tryRename(card, newName) {
    // TODO: try card.name = newName; return true only if the card's name is now newName
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Detect Sharing

- **Difficulty:** Basic
- **Concepts:** identity of a nested value, `Object.hasOwn`, spotting a shallow copy
- **Problem description:** After copying an object you often need to know whether the copy still shares an inner array or object with the original. Write `sharesNested` so that it returns `true` when **both** objects have a line called `key` and the two values are the very same array or object (identity, not equal contents). Return `false` when the values are different arrays, or when either object lacks the line. Watch out: if neither object has the line, both lookups give `undefined`, and `undefined === undefined` would wrongly say "shared".
- **Input:** `first` and `second`, objects; `key`, a string naming a line whose value is an array or object whenever the line exists.
- **Output:** `true` or `false`.
- **Constraints:** the inputs must not be changed.
- **Example:**

  ```text
  Input:  const tags = ['a']; sharesNested({ tags }, { tags }, 'tags')
  Output: true
  Input:  sharesNested({ tags: ['a'] }, { tags: ['a'] }, 'tags')
  Output: false
  Input:  sharesNested({}, {}, 'tags')
  Output: false
  ```

- **Explanation:** In the first call both objects hold the arrow to one array. In the second the arrays are equal in content but separate. In the third there is nothing to share.
- **Hints:**
  - **Hint 1:** Compare the two values stored under `key` by identity.
  - **Hint 2:** Check that each object really has the line first. `Object.hasOwn(object, key)` answers that.
  - **Hint 3:** Return whether the first object has the line, and the second object has the line, and the two values are strictly equal.
- **Starter code:**

  ```js
  function sharesNested(first, second, key) {
    // TODO: true only if both have the line and both hold the very same array or object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Copy One Level Deeper

- **Difficulty:** Basic
- **Concepts:** shallow copy limits, copying the level you will change
- **Problem description:** A card holds a `name` and a list of `tags`. A plain `{ ...card }` shares the `tags` array with the original, so pushing a tag on the copy would change the original too. Write `copyCardWithTags` so that it returns a new card whose `tags` is **also** a new array. Build it by hand with spread at both levels; the solution then shows the `structuredClone` alternative.
- **Input:** `card`, an object `{ name, tags }` where `tags` is an array of strings.
- **Output:** a new card with a new `tags` array holding the same strings.
- **Constraints:** the input must not be changed; `tags` may be empty.
- **Example:**

  ```text
  Input:  const card = { name: 'Ana', tags: ['a'] }; const copy = copyCardWithTags(card); copy.tags.push('b');
  Output: card.tags is still ['a']; copy.tags is ['a', 'b']
  Input:  copyCardWithTags({ name: 'Bo', tags: [] })
  Output: { name: 'Bo', tags: [] }       (a new card with a new empty array)
  ```

- **Explanation:** Both levels are new shelf items, so a change to the copy's tags cannot reach the original.
- **Hints:**
  - **Hint 1:** How many shelf items must be new for the copy to be independent?
  - **Hint 2:** Spread the card, then add a `tags` line that holds a copy of the old tags.
  - **Hint 3:** Return an object literal that spreads `card` and then sets `tags` to a spread copy of `card.tags`.
- **Starter code:**

  ```js
  function copyCardWithTags(card) {
    // TODO: return a new card whose tags array is also new
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Which Rows Are Shared?

- **Difficulty:** Basic
- **Concepts:** shared rows in a grid copy, identity per index
- **Problem description:** A copied grid can be partly independent. Write `sharedRowIndexes` so that it receives an original grid and a copy of it (the same number of rows) and returns the indexes of the rows that are **the same array** in both grids, in increasing order. A shallow copy such as `[...grid]` shares every row; a proper copy shares none. This function is a small diagnostic tool for copy bugs.
- **Input:** `original` and `copy`, grids (arrays of arrays) with the same number of rows.
- **Output:** an array of row indexes (numbers), increasing.
- **Constraints:** compare rows by identity, not by contents; the grids must not be changed.
- **Example:**

  ```text
  Input:  const grid = [[1], [2], [3]]; sharedRowIndexes(grid, [...grid])
  Output: [0, 1, 2]
  Input:  sharedRowIndexes(grid, grid.map((row) => [...row]))
  Output: []
  Input:  sharedRowIndexes(grid, [grid[0], [2], grid[2]])
  Output: [0, 2]
  ```

- **Explanation:** In the first call every slot of the copy holds the original row's arrow. In the second every row is new. In the third only rows 0 and 2 are reused.
- **Hints:**
  - **Hint 1:** Look at the two rows at the same position.
  - **Hint 2:** For arrays, strict equality asks "same array?".
  - **Hint 3:** Loop over the row indexes and add the index to the answer whenever the two rows at that index are strictly equal.
- **Starter code:**

  ```js
  function sharedRowIndexes(original, copy) {
    // TODO: return the indexes of rows that are the same array in both grids
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Count the Copied Items

- **Difficulty:** Basic
- **Concepts:** the cost of copying, spread inside a loop
- **Problem description:** Writing `list = [...list, i]` inside a loop adds one item by building a **whole new array**, so every existing item is copied again on every pass. Write `copiedItemsBySpreadLoop` so that it builds the list `0, 1, ..., count - 1` this way and returns the total number of items that the spreads copied. Before each pass the list already holds some items, and spreading copies all of them.
- **Input:** `count`, a whole number.
- **Output:** the total number of items copied by the spreads (a number).
- **Constraints:** `0 <= count <= 1000`; use the spread version, not `push`.
- **Example:**

  ```text
  Input:  copiedItemsBySpreadLoop(4)
  Output: 6          (0 + 1 + 2 + 3 items copied on the four passes)
  Input:  copiedItemsBySpreadLoop(1)
  Output: 0
  ```

- **Explanation:** On pass `i` the list holds `i` items, so that spread copies `i` of them. Adding up `0 + 1 + 2 + 3` gives 6.
- **Hints:**
  - **Hint 1:** How many items does the list hold at the start of each pass?
  - **Hint 2:** Keep a counter, and add the current length to it just before you spread.
  - **Hint 3:** Start with an empty list and a counter of 0. On each pass, add the list's length to the counter, then replace the list with a spread of itself plus the new item. Return the counter.
- **Starter code:**

  ```js
  function copiedItemsBySpreadLoop(count) {
    // TODO: build the list with list = [...list, i] and count the items copied
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Swap Without Touching the Original

- **Difficulty:** Basic
- **Concepts:** copy first, then change the copy, swapping with a spare box
- **Problem description:** Swapping two items changes an array, so to keep the caller's array safe you swap in a **copy**. Write `swappedCopy` so that it returns a new array in which the items at positions `i` and `j` have traded places. The original array must be unchanged. The positions may be equal, in which case the result is just a copy.
- **Input:** `list`, an array; `i` and `j`, valid indexes of `list`.
- **Output:** a new array with the two items swapped.
- **Constraints:** `0 <= i, j < list.length`; do not change `list`.
- **Example:**

  ```text
  Input:  const list = [1, 2, 3]; swappedCopy(list, 0, 2)
  Output: [3, 2, 1]        (and list is still [1, 2, 3])
  Input:  swappedCopy(['a', 'b'], 1, 1)
  Output: ['a', 'b']       (a new array)
  ```

- **Explanation:** The copy gets the swap, and the original keeps its order.
- **Hints:**
  - **Hint 1:** The swap is a change, so decide which array receives it.
  - **Hint 2:** Copy the array first. Then swap in the copy with a spare box, as in the values lesson.
  - **Hint 3:** Make the copy, save the item at `i` in a spare box, write the item at `j` into position `i`, write the spare into position `j`, return the copy.
- **Starter code:**

  ```js
  function swappedCopy(list, i, j) {
    // TODO: return a new array with positions i and j swapped; do not change list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Remove Without Mutating

- **Difficulty:** Basic
- **Concepts:** removal that returns a new array, `slice` pieces, spread
- **Problem description:** `splice` removes an item by changing the array it is called on, which is a bad surprise for a caller who still needs the original. Write `withoutIndex` so that it returns a **new** array holding every item of `list` except the one at position `index`. The original array must keep all its items.
- **Input:** `list`, an array; `index`, a valid position in `list`.
- **Output:** a new array with one item fewer.
- **Constraints:** `0 <= index < list.length`; do not change `list`.
- **Example:**

  ```text
  Input:  const list = [10, 20, 30]; withoutIndex(list, 1)
  Output: [10, 30]        (and list is still [10, 20, 30])
  Input:  withoutIndex([5], 0)
  Output: []
  ```

- **Explanation:** The answer is "everything before position `index`" followed by "everything after it". The skipped item is simply never copied.
- **Hints:**
  - **Hint 1:** Which items survive? Those before the index and those after it.
  - **Hint 2:** `slice(0, index)` and `slice(index + 1)` only read; each returns a new array. Spread can join them.
  - **Hint 3:** Return an array literal that spreads the items before `index` and then the items after `index`.
- **Starter code:**

  ```js
  function withoutIndex(list, index) {
    // TODO: return a new array without the item at index; do not change list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: The map That Mutates

- **Difficulty:** Basic
- **Concepts:** `map` returns a new array but shares the objects inside it
- **Problem description:** `map` returns a new array, so it looks safe, yet the callback receives the **same objects** that the original array holds. The starter code edits each item's `price` and returns the same item, so the caller's objects change as well. Fix `withPriceDoubled` so that the result holds **new** objects with doubled prices and every original object keeps its price.
- **Input:** `items`, an array of objects `{ name, price }`.
- **Output:** a new array of new objects, with each price doubled.
- **Constraints:** `items` may be empty; the original objects must not change.
- **Example:**

  ```text
  Input:  const items = [{ name: 'pen', price: 2 }, { name: 'ink', price: 5 }]; withPriceDoubled(items)
  Output: [{ name: 'pen', price: 4 }, { name: 'ink', price: 10 }]     (items still have prices 2 and 5)
  Input:  withPriceDoubled([])
  Output: []
  ```

- **Explanation:** The new array holds new objects, so the caller's objects are never written to.
- **Hints:**
  - **Hint 1:** The array is new. Are the objects inside it new?
  - **Hint 2:** Inside the callback, build a fresh object with spread and override the `price` line.
  - **Hint 3:** Make the callback return an object literal: spread of `item`, then a `price` line with the doubled price.
- **Starter code:**

  ```js
  function withPriceDoubled(items) {
    return items.map((item) => {
      // TODO: this edits the caller's object; return a new object instead
      item.price = item.price * 2;
      return item;
    });
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Includes Fails on Arrays

- **Difficulty:** Basic
- **Concepts:** identity versus content when searching arrays of arrays
- **Problem description:** A list of points is an array of `[x, y]` pairs. `points.includes([3, 4])` is always `false` for a pair you just typed, because `includes` compares identity and your pair is a new array. Write `containsPoint` so that it returns `true` when some point in `points` has the same `x` and the same `y` as `target`, whichever array object it is.
- **Input:** `points`, an array of two-item arrays of numbers; `target`, a two-item array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `points` may be empty; do not change any input.
- **Example:**

  ```text
  Input:  containsPoint([[1, 2], [3, 4]], [3, 4])
  Output: true
  Input:  containsPoint([[1, 2]], [2, 1])
  Output: false
  Input:  containsPoint([], [0, 0])
  Output: false
  ```

- **Explanation:** The first call finds a point whose two numbers match, even though `[3, 4]` is a different array. The second has the numbers in the other order, so it is a different point.
- **Hints:**
  - **Hint 1:** `includes` will not help here. What does it compare for arrays?
  - **Hint 2:** Loop over the points and compare the two numbers of each point with the target's two numbers.
  - **Hint 3:** For each point, if `point[0]` equals `target[0]` and `point[1]` equals `target[1]`, return `true`. If the loop ends, return `false`.
- **Starter code:**

  ```js
  function containsPoint(points, target) {
    // TODO: return true if some point has the same x and y as target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Snapshots Over Time

- **Difficulty:** Basic
- **Concepts:** snapshots must be copies, aliasing in a results list
- **Problem description:** A counter object starts at `{ value: 0 }`. On each of `steps` steps the counter goes up by 1, and the function records the counter's state in a history list. The starter code pushes the counter itself, so the history ends up holding one object many times. Fix `counterSnapshots` so that each history entry is its own object, showing the counter as it was at that step.
- **Input:** `steps`, a whole number.
- **Output:** an array of `steps` objects `{ value }`, with values `1, 2, ..., steps`.
- **Constraints:** `0 <= steps <= 1000`.
- **Example:**

  ```text
  Input:  counterSnapshots(3)
  Output: [{ value: 1 }, { value: 2 }, { value: 3 }]
  Input:  counterSnapshots(0)
  Output: []
  ```

- **Explanation:** After the bug, all three entries would read `{ value: 3 }`, because they are the single counter object listed three times.
- **Hints:**
  - **Hint 1:** Does `snapshots.push(counter)` store a picture of the counter, or the counter itself?
  - **Hint 2:** Store a copy taken at that moment, and keep changing the original afterwards.
  - **Hint 3:** Push a new object made by spreading the counter, instead of the counter.
- **Starter code:**

  ```js
  function counterSnapshots(steps) {
    const counter = { value: 0 };
    const snapshots = [];
    for (let step = 1; step <= steps; step += 1) {
      counter.value = counter.value + 1;
      snapshots.push(counter); // TODO: this stores the same object every time
    }
    return snapshots;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Copy on the Way In

- **Difficulty:** Basic
- **Concepts:** defensive copy of an argument, `structuredClone`
- **Problem description:** A roster should not change just because the caller later edits the arrays it was built from. Write `createRoster` so that it returns an object `{ teams, teamCount }`, where `teams` is an **independent deep copy** of the teams passed in, and `teamCount` is how many teams there are. Each team has a list of member names, so copying only the outer array would still share every team. Afterwards, changes to the caller's `teams` must not reach the roster, and changes to `roster.teams` must not reach the caller.
- **Input:** `teams`, an array of objects `{ name, members }` where `members` is an array of strings.
- **Output:** an object `{ teams, teamCount }`.
- **Constraints:** `teams` may be empty; the input must not be changed.
- **Example:**

  ```text
  Input:  const teams = [{ name: 'Red', members: ['Ana'] }]; const roster = createRoster(teams); teams[0].members.push('Bo');
  Output: roster.teams[0].members is still ['Ana']; roster.teamCount is 1
  Input:  createRoster([])
  Output: { teams: [], teamCount: 0 }
  ```

- **Explanation:** The roster holds its own team objects and member arrays, so the caller's later `push` cannot reach them.
- **Hints:**
  - **Hint 1:** A copy of the outer array alone still holds the same team objects. How many levels need copying?
  - **Hint 2:** One built-in tool copies every level of plain data.
  - **Hint 3:** Return an object literal whose `teams` line is a deep copy of `teams` made with `structuredClone`, and whose `teamCount` line is the number of teams.
- **Starter code:**

  ```js
  function createRoster(teams) {
    // TODO: return { teams: an independent deep copy, teamCount: how many teams }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Freeze All the Way Down

- **Difficulty:** Intermediate
- **Concepts:** shallow freeze, recursion over nested data, `Object.isFrozen`
- **Problem description:** `Object.freeze` locks one level only, so an array inside a frozen object can still be changed. Write `deepFreeze` so that it freezes the value it receives **and every array and object nested inside it, at any depth**, and returns the same value. A value that is not an object (a number, a string, `null`, and so on) is returned unchanged. Freeze the container first, then visit what it holds.
- **Input:** `value`, any plain data: primitives, arrays and objects nested to any depth.
- **Output:** the same `value`, with every nested array and object frozen.
- **Constraints:** nothing inside `value` is frozen beforehand, there are no functions and no circular references.
- **Example:**

  ```text
  Input:  const config = deepFreeze({ mode: 'fast', tags: ['a'], limits: { max: 3 } });
  Output: Object.isFrozen(config.tags) is true; Object.isFrozen(config.limits) is true
  Input:  deepFreeze(5)
  Output: 5
  ```

- **Explanation:** The top object is frozen, then `tags` and `limits` are frozen by the same function calling itself. The number 5 is not an object, so it is simply returned.
- **Hints:**
  - **Hint 1:** The freeze tool locks one level. What must you do for the levels below?
  - **Hint 2:** For each value held inside, if it is an array or object, give it the same treatment. The function calls itself.
  - **Hint 3:** If the value is not an object (or is `null`), return it. Otherwise freeze it, then call `deepFreeze` on every value it holds, and return it.
- **Starter code:**

  ```js
  function deepFreeze(value) {
    // TODO: freeze value and everything nested inside it; return value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Update a Nested Field

- **Difficulty:** Intermediate
- **Concepts:** copying the path to a change, sharing what stays the same
- **Problem description:** A person record holds a `name`, an `address` object and a `hobbies` array. Write `moveToCity` so that it returns a **new** person whose `address.city` is the given city. The original person and its address must not change. Copy only the objects on the path to the change (the person and the address); the `hobbies` array is untouched, so the new person may keep pointing at the same array.
- **Input:** `person`, an object `{ name, address: { street, city }, hobbies }`; `city`, a string.
- **Output:** a new person object with the new city.
- **Constraints:** do not change `person` or any object inside it.
- **Example:**

  ```text
  Input:  const person = { name: 'Ana', address: { street: '1 Elm', city: 'Leeds' }, hobbies: ['chess'] }; moveToCity(person, 'York')
  Output: { name: 'Ana', address: { street: '1 Elm', city: 'York' }, hobbies: ['chess'] }
  Input:  person.address.city
  Output: 'Leeds'
  ```

- **Explanation:** The result has a new person object and a new address object. Its `hobbies` line still points at the original array, which nobody changed.
- **Hints:**
  - **Hint 1:** Which objects lie on the path from the person down to the city?
  - **Hint 2:** Each object on that path needs a new copy with one line replaced. Spread twice, once per level.
  - **Hint 3:** Return the person spread into a new object, with an `address` line whose value is the old address spread into a new object followed by the new `city` line.
- **Starter code:**

  ```js
  function moveToCity(person, city) {
    // TODO: return a new person with address.city replaced; do not change person
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Copy Only the Row That Changes

- **Difficulty:** Intermediate
- **Concepts:** structural sharing, copying one row instead of the whole grid
- **Problem description:** To change one cell without damaging the original grid, you do not need to copy every row. Write `withCellSet` so that it returns a new grid in which the cell at `(row, col)` holds `value`. The result must be a new outer array, with a **new copy of the changed row**, while every other row is **the same array** as in the original (nothing changed there, so nothing needs copying). The original grid must stay as it was.
- **Input:** `grid`, an array of arrays; `row` and `col`, valid positions; `value`, the new cell value.
- **Output:** a new grid with one changed cell.
- **Constraints:** `0 <= row < grid.length`, `0 <= col < grid[row].length`; the cells are primitives.
- **Example:**

  ```text
  Input:  const grid = [[1, 2], [3, 4], [5, 6]]; withCellSet(grid, 1, 0, 9)
  Output: [[1, 2], [9, 4], [5, 6]]     (grid is unchanged)
  Input:  result[0] === grid[0], result[2] === grid[2], result[1] === grid[1]
  Output: true, true, false
  ```

- **Explanation:** Only row 1 was copied and edited. Rows 0 and 2 are shared between the grids, which is safe because neither grid changes them.
- **Hints:**
  - **Hint 1:** Which row is the only one that must differ between the two grids?
  - **Hint 2:** Copy that row, set the cell in the copy, then copy the outer array and put the new row in its place.
  - **Hint 3:** Make a new row from `grid[row]`, set its cell at `col`, make a new outer array from `grid`, store the new row at position `row` of it, and return it.
- **Starter code:**

  ```js
  function withCellSet(grid, row, col, value) {
    // TODO: return a new grid where only one row is a new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Lights Out Move

- **Difficulty:** Intermediate
- **Concepts:** pure grid update, copying rows, neighbours with bounds checks
- **Problem description:** In the puzzle "Lights Out", a grid of lights is `1` (on) or `0` (off). Pressing a light flips it and its up, down, left and right neighbours that exist: an on light turns off and an off light turns on. Write `pressLight` so that it returns the **new** grid after pressing the light at `(row, col)`. The grid you were given must not change, so that a solver can try moves and go back.
- **Input:** `grid`, an array of rows of `0` and `1`; `row` and `col`, a valid position.
- **Output:** a new grid after the press.
- **Constraints:** every row has the same length; cells are numbers; do not change `grid`.
- **Example:**

  ```text
  Input:  pressLight([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 1, 1)
  Output: [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
  Input:  pressLight([[0, 0], [0, 0]], 0, 0)
  Output: [[1, 1], [1, 0]]
  ```

- **Explanation:** The centre press flips five lights. The corner press flips only three, because two of its neighbours do not exist.
- **Hints:**
  - **Hint 1:** A press changes up to five cells. Which grid do you change?
  - **Hint 2:** Copy every row first (the cells are numbers, so copying rows is enough), then flip cells in the copy. Skip positions outside the grid.
  - **Hint 3:** Copy the grid row by row. For each of the five offsets (no move, up, down, left, right), compute the cell's position; if it lies inside the grid, replace its value `v` with `1 - v`. Return the copy.
- **Starter code:**

  ```js
  function pressLight(grid, row, col) {
    // TODO: return a new grid after flipping the pressed light and its neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Did It Mutate My Input?

- **Difficulty:** Intermediate
- **Concepts:** detecting hidden mutation, snapshot before and after
- **Problem description:** A test can prove that a function is pure with respect to its input: remember what the input looked like, run the function, and see whether the input still looks the same. Write `leavesInputAlone` so that it takes a function `fn` and a plain `input`, calls `fn(input)` exactly once, and returns `true` if the **contents** of `input` are the same afterwards and `false` if they changed. What `fn` returns does not matter. Turn the data into text with `JSON.stringify` to take a snapshot.
- **Input:** `fn`, a function that takes one argument; `input`, plain data (numbers, strings, booleans, `null`, arrays and objects).
- **Output:** `true` or `false`.
- **Constraints:** call `fn` once; a change that leaves the contents identical (such as sorting an already sorted array) cannot be detected, and that is acceptable.
- **Example:**

  ```text
  Input:  leavesInputAlone((list) => list.slice().sort(), [3, 1, 2])
  Output: true
  Input:  leavesInputAlone((list) => list.sort(), [3, 1, 2])
  Output: false
  Input:  leavesInputAlone((list) => list.sort(), [1, 2, 3])
  Output: true
  ```

- **Explanation:** The first function sorts a copy. The second sorts the caller's array into `[1, 2, 3]`, which differs from `[3, 1, 2]`. The third sorts an array that was already in order, so its contents do not change.
- **Hints:**
  - **Hint 1:** To notice a change you must remember what the input looked like before the call.
  - **Hint 2:** `JSON.stringify(input)` gives a piece of text describing the contents, and two texts can be compared with strict equality.
  - **Hint 3:** Take the text snapshot, call `fn` with `input`, take a second snapshot, and return whether the two snapshots are equal.
- **Starter code:**

  ```js
  function leavesInputAlone(fn, input) {
    // TODO: return true if input has the same contents after fn(input) as before
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: What the JSON Copy Loses

- **Difficulty:** Intermediate
- **Concepts:** limits of `JSON.parse(JSON.stringify(...))` as a copy
- **Problem description:** Copying plain data by turning it into JSON text and back is a popular shortcut, but the round trip is lossy. Write `keysLostByJsonCopy` so that it makes that copy of a flat object and returns the list of keys that did **not** survive. A key is lost when the copy has no such line, or when the copy's value is not strictly equal (`===`) to the original's. Return the keys in the order of the original object.
- **Input:** `data`, a flat object whose values are numbers, strings, booleans, `null`, `undefined` or functions.
- **Output:** an array of the lost keys, in the original order.
- **Constraints:** do not change `data`; remember that `NaN` is never strictly equal to anything.
- **Example:**

  ```text
  Input:  keysLostByJsonCopy({ a: 1, b: undefined, c: 'x' })
  Output: ['b']
  Input:  keysLostByJsonCopy({ n: NaN, f: () => 1, ok: true })
  Output: ['n', 'f']
  Input:  keysLostByJsonCopy({})
  Output: []
  ```

- **Explanation:** JSON drops lines whose value is `undefined` or a function, and writes `NaN` and `Infinity` as `null`. Numbers, strings, booleans and `null` survive.
- **Hints:**
  - **Hint 1:** Make the JSON copy first, then compare it with the original.
  - **Hint 2:** A key is lost if the copy has no such line (`Object.hasOwn`) or the two values differ under `===`.
  - **Hint 3:** Build the copy by parsing the stringified data. For each key of `data`, add the key to the answer when the copy lacks it or holds a different value. Return the answer.
- **Starter code:**

  ```js
  function keysLostByJsonCopy(data) {
    // TODO: return the keys that do not survive JSON.parse(JSON.stringify(data))
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Hand-Made Deep Copy

- **Difficulty:** Intermediate
- **Concepts:** recursion over arrays and objects, deep copy
- **Problem description:** Write `deepCopy` so that it returns a copy of any plain data in which **nothing is shared** with the original: every nested array and object is new. Do not use `structuredClone` or the JSON trick; write the recursion yourself. A primitive needs no copying, an array needs a new array whose items are copied the same way, and an object needs a new object whose values are copied the same way.
- **Input:** `value`: a primitive, or arrays and plain objects nested to any depth.
- **Output:** an independent deep copy of `value`.
- **Constraints:** no functions, no circular references; do not change `value`.
- **Example:**

  ```text
  Input:  deepCopy(5)
  Output: 5
  Input:  const data = { a: [1, { b: 2 }] }; const copy = deepCopy(data);
  Output: copy equals data, but copy.a !== data.a and copy.a[1] !== data.a[1]
  Input:  deepCopy(null)
  Output: null
  ```

- **Explanation:** Every container in the copy is new, so changing `copy.a[1].b` leaves `data.a[1].b` as `2`.
- **Hints:**
  - **Hint 1:** Which values never need copying? Which two kinds need a new container?
  - **Hint 2:** `Array.isArray(value)` tells arrays from plain objects, and `Object.keys(value)` lists an object's lines. Remember `typeof null` is `'object'`.
  - **Hint 3:** If the value is not an object, or is `null`, return it. If it is an array, return a new array holding `deepCopy` of each item. Otherwise build a new object that holds `deepCopy` of each value under the same key.
- **Starter code:**

  ```js
  function deepCopy(value) {
    // TODO: return a copy that shares no array or object with value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Prefix Snapshots

- **Difficulty:** Intermediate
- **Concepts:** growing one working array, saving copies
- **Problem description:** The prefixes of `[1, 2, 3]` are `[1]`, `[1, 2]` and `[1, 2, 3]`. Write `allPrefixes` so that it returns all the non-empty prefixes, shortest first, each one a **separate array**. Build them by growing one working array with `push` and saving a **copy** of it after each step. Do not call `slice(0, n)` for each prefix; the point is the snapshot pattern, which backtracking and search code rely on constantly.
- **Input:** `list`, an array.
- **Output:** an array of arrays: the prefixes of `list` from length 1 to `list.length`.
- **Constraints:** do not change `list`; `list` may be empty.
- **Example:**

  ```text
  Input:  allPrefixes([1, 2, 3])
  Output: [[1], [1, 2], [1, 2, 3]]
  Input:  allPrefixes([])
  Output: []
  ```

- **Explanation:** After adding 1 the working array is `[1]`, a copy is saved; after adding 2 it is `[1, 2]`, and so on. Saving the working array itself would give three entries that are all `[1, 2, 3]`.
- **Hints:**
  - **Hint 1:** After each item is added, you have a new prefix to record.
  - **Hint 2:** The working array keeps growing, so the saved entry must be a copy taken at that moment.
  - **Hint 3:** Start with an empty working array and an empty result. For each item, push it onto the working array, then push a copy of the working array onto the result. Return the result.
- **Starter code:**

  ```js
  function allPrefixes(list) {
    // TODO: grow one working array and save a copy of it after each item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Which Keys Changed?

- **Difficulty:** Intermediate
- **Concepts:** shallow change detection by identity, keys present on one side only
- **Problem description:** Programs often decide whether something changed with one quick, shallow check: compare each line of the old and new object with `===`, without looking inside. Write `changedKeys` so that it returns the keys whose lines differ in that sense. A key counts as changed when it exists in only one of the objects, or when its two values are not strictly equal. List the keys of `before` first (in their order), then the keys that exist only in `after`. This check works well exactly when updates copy only what they change.
- **Input:** `before` and `after`, plain objects.
- **Output:** an array of changed keys.
- **Constraints:** do not change either object; do not look inside nested values.
- **Example:**

  ```text
  Input:  const list = [1]; changedKeys({ count: 1, list }, { count: 2, list })
  Output: ['count']
  Input:  changedKeys({ list: [1] }, { list: [1] })
  Output: ['list']          (equal contents, but two different arrays)
  Input:  changedKeys({ a: 1 }, { a: 1, b: 2 })
  Output: ['b']
  ```

- **Explanation:** In the first call `list` is the very same array on both sides, so only `count` changed. In the second the two arrays are separate, so a shallow check reports a change even though the contents match.
- **Hints:**
  - **Hint 1:** This check never looks inside arrays or objects.
  - **Hint 2:** Compare each key's values with `===`. Use `Object.hasOwn` to notice keys that are missing on one side.
  - **Hint 3:** Go through the keys of `before`: add a key when `after` lacks it or the values differ. Then go through the keys of `after` that `before` lacks, and add them. Return the list.
- **Starter code:**

  ```js
  function changedKeys(before, after) {
    // TODO: return the keys that are missing on one side or hold different values (===)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Copy Once, Mutate the Copy

- **Difficulty:** Intermediate
- **Concepts:** the cost of repeated copying, one copy then in-place changes
- **Problem description:** Write `incrementIndexes` so that it returns a new array in which, for every index listed in `indexes`, the item at that position has gone up by 1 (an index that appears twice adds 2). The original `list` must not change. A natural first version produces a new array for each listed index, which copies the whole list `k` times; the better version copies **once** and then changes the copy in place, because nobody else can see it yet. Show the first version first, then improve it.
- **Input:** `list`, an array of numbers; `indexes`, an array of valid positions in `list` (repeats allowed).
- **Output:** a new array with the increments applied.
- **Constraints:** do not change `list` or `indexes`; every index is valid.
- **Example:**

  ```text
  Input:  incrementIndexes([0, 0, 0], [0, 2, 2])
  Output: [1, 0, 2]
  Input:  incrementIndexes([5], [])
  Output: [5]          (a new array)
  ```

- **Explanation:** Index 0 is listed once, so its `0` becomes `1`. Index 2 is listed twice, so its `0` becomes `2`. Index 1 is never listed and stays `0`, giving `[1, 0, 2]`.
- **Hints:**
  - **Hint 1:** How many different arrays do you actually need to hand back? One.
  - **Hint 2:** The copy belongs to you until you return it, so you may change it freely. Copy first, then loop over `indexes`.
  - **Hint 3:** Make a copy of `list`. For each index in `indexes`, add 1 to the copy's item at that index. Return the copy.
- **Starter code:**

  ```js
  function incrementIndexes(list, indexes) {
    // TODO: return a new array with each listed index incremented once per occurrence
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Deep Equality by Hand

- **Difficulty:** Medium
- **Concepts:** content equality at every level, recursion, arrays versus objects
- **Problem description:** `===` on arrays and objects asks "same item?", and `assert.deepEqual` is a test tool, not something to rely on in a program. Write `isDeepEqual` so that it answers "do these two values have the same contents, at every level?". Primitives are equal when `===` says so. Two arrays are equal when they have the same length and equal items at each position. Two plain objects are equal when they have the same keys (in any order) and equal values under each key. An array never equals a plain object, and `null` equals only `null`.
- **Input:** `a` and `b`, any plain data: primitives, arrays and plain objects nested to any depth.
- **Output:** `true` or `false`.
- **Constraints:** no functions, no circular references, no `NaN`, no dates; do not change either input.
- **Example:**

  ```text
  Input:  isDeepEqual({ a: [1, { b: 2 }] }, { a: [1, { b: 2 }] })
  Output: true
  Input:  isDeepEqual({ a: 1, b: 2 }, { b: 2, a: 1 })
  Output: true
  Input:  isDeepEqual([], {})
  Output: false
  Input:  isDeepEqual({ a: 1 }, { a: 1, b: 2 })
  Output: false
  ```

- **Explanation:** The first pair match at every level even though they are separate objects. The second pair lists the keys in a different order, which does not matter for objects. An empty array and an empty object are different kinds of thing. The last pair has different key sets.
- **Hints:**
  - **Hint 1:** If both values are strictly equal, you are done. If either is not an object, they differ.
  - **Hint 2:** Check `null` (its `typeof` is `'object'`), and check that both are arrays or both are not. Then compare key counts, and compare each key's values by calling this same function.
  - **Hint 3:** Return `true` if `a === b`. Return `false` if either is not an object or is `null`, or if exactly one is an array. Get the keys of both; if the counts differ return `false`. For each key of `a`, return `false` if `b` lacks it or the values are not deeply equal. Otherwise return `true`.
- **Starter code:**

  ```js
  function isDeepEqual(a, b) {
    // TODO: compare contents at every level
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Copy That Keeps the Shape

- **Difficulty:** Medium
- **Concepts:** deep copy with shared parts and cycles, `Map` keyed by identity
- **Problem description:** A naive deep copy, like Problem 37's, copies a shared array once per route that leads to it, and never finishes on a structure that loops back on itself. Write `cloneKeepingShape` so that the deep copy **keeps the shape**: if the original reaches one array or object by two routes, the copy reaches **one** new array or object by those routes, and a structure that contains itself becomes a new structure that contains itself. The second parameter, `seen`, is bookkeeping for your recursion (callers pass only `value`): it maps each original array or object to its copy.
- **Input:** `value`, a primitive, or arrays and plain objects (possibly with shared parts and cycles); `seen`, a `Map` (leave the default).
- **Output:** a deep copy with the same shape.
- **Constraints:** no functions; do not change `value`.
- **Example:**

  ```text
  Input:  const shared = [1]; const copy = cloneKeepingShape({ a: shared, b: shared });
  Output: copy.a === copy.b is true, and copy.a !== shared
  Input:  const loop = { name: 'x' }; loop.self = loop; const c = cloneKeepingShape(loop);
  Output: c.self === c is true, and c !== loop
  ```

- **Explanation:** The first copy has one new array reached by two keys, just like the original has one array reached by two keys. In the second, the copy's `self` line points back at the copy, not at the original.
- **Hints:**
  - **Hint 1:** Remember every array or object you have already copied, so that meeting it again does not copy it twice.
  - **Hint 2:** `Map` accepts arrays and objects as keys, compared by identity. Put the new, still empty copy in the map **before** you fill it, so that a loop back to this item finds the copy.
  - **Hint 3:** If the value is not an object, return it. If `seen` already has it, return its stored copy. Otherwise create a new empty array or object, store it in `seen` under the original, then fill it with `cloneKeepingShape` of each item or value (passing `seen` along), and return it.
- **Starter code:**

  ```js
  function cloneKeepingShape(value, seen = new Map()) {
    // TODO: deep copy that keeps shared parts shared and cycles cyclic
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Set a Value at a Path

- **Difficulty:** Medium
- **Concepts:** path copying at any depth, sharing untouched branches
- **Problem description:** Problem 32 updated one fixed field. Write `setIn` so that it updates any field named by a **path**: an array of keys such as `['user', 'tags', 1]` (strings for object keys, numbers for array positions). It returns a new structure in which the value at that path is `value`. Copy only the arrays and objects along the path, keeping each one the same kind (an array stays an array). Every branch off the path is reused, not copied. The original must not change.
- **Input:** `object`, a nested structure of plain objects and arrays; `path`, a non-empty array of keys; `value`, the new value.
- **Output:** a new structure with the value set at the path.
- **Constraints:** every array or object along the path exists, except that the last key may be new; do not change `object`.
- **Example:**

  ```text
  Input:  const state = { user: { name: 'Ana', tags: ['a', 'b'] }, theme: 'dark' };
  Input:  setIn(state, ['user', 'name'], 'Bo')
  Output: { user: { name: 'Bo', tags: ['a', 'b'] }, theme: 'dark' }     (state is unchanged)
  Input:  setIn(state, ['user', 'tags', 1], 'z')
  Output: { user: { name: 'Ana', tags: ['a', 'z'] }, theme: 'dark' }
  Input:  setIn({}, ['x'], 1)
  Output: { x: 1 }
  ```

- **Explanation:** In the first call only the top object and `user` are copied, and the `tags` array is reused. In the second, `tags` is on the path, so it is copied too, while `name` and `theme` are reused.
- **Hints:**
  - **Hint 1:** Think of one step: copy the current container, then set one key in the copy.
  - **Hint 2:** That key gets either the new value (if it was the last key) or an updated version of the child, which is the same problem again with a shorter path.
  - **Hint 3:** Take the first key. Copy the current container (a spread array if it is an array, otherwise a spread object). If the path has only that key, store `value` under it. Otherwise store `setIn` of the child, with the rest of the path, under it. Return the copy.
- **Starter code:**

  ```js
  function setIn(object, path, value) {
    // TODO: return a new structure with value at path; copy only what is on the path
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Game of Life Generation

- **Difficulty:** Medium
- **Concepts:** read the old grid while building a new one, neighbours with bounds checks
- **Problem description:** In Conway's Game of Life a grid of cells is `1` (alive) or `0` (dead). To get the next generation, count each cell's live neighbours among its eight surrounding cells (cells outside the grid count as dead). A live cell with 2 or 3 live neighbours stays alive, and otherwise dies. A dead cell with exactly 3 live neighbours becomes alive. Write `nextGeneration` so that it returns the **new** grid. Every new state depends on the **old** grid, so you must not overwrite old cells while you are still counting from them.
- **Input:** `grid`, an array of rows of `0` and `1`.
- **Output:** a new grid of the same size.
- **Constraints:** the rows have equal length; the input must not be changed.
- **Example:**

  ```text
  Input:  nextGeneration([[0, 0, 0], [1, 1, 1], [0, 0, 0]])
  Output: [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
  Input:  nextGeneration([[1, 1], [1, 1]])
  Output: [[1, 1], [1, 1]]
  Input:  nextGeneration([[0]])
  Output: [[0]]
  ```

- **Explanation:** In the bar, the middle cell has two live neighbours and survives, the ends have one and die, and the cells above and below the middle have three and are born. In the block every live cell has three live neighbours.
- **Hints:**
  - **Hint 1:** If you changed the old grid as you went, later cells would count neighbours that were already updated. Where will the new values go?
  - **Hint 2:** Build a new grid. For every position, count live neighbours by looking at the eight surrounding positions in the old grid, skipping those outside it.
  - **Hint 3:** For each cell, count neighbours using eight row and column steps, ignoring positions outside the grid. If the cell is alive, the new value is 1 for a count of 2 or 3, otherwise 0. If it is dead, the new value is 1 for a count of exactly 3, otherwise 0. Store each into the new grid.
- **Starter code:**

  ```js
  function nextGeneration(grid) {
    // TODO: return the next generation as a new grid; do not change grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Clone a Chain

- **Difficulty:** Medium
- **Concepts:** copying linked nodes, object literals with arrows, no shared node
- **Problem description:** A **chain** is a row of small objects, each holding a `value` and a `next` arrow to the following object (the last one has `next: null`). The chain is known by its first object, the **head**; an empty chain is `null`. Write `cloneChain` so that it returns the head of a **new** chain with new objects holding the same values in the same order, so that changing a node of the copy never changes the original chain. Use a loop and keep track of the copy's last node. A helper `chainFromArray` is provided to build chains for testing.
- **Input:** `head`, the first node of a chain, or `null`; the values are primitives.
- **Output:** the head of the new chain, or `null`.
- **Constraints:** no node of the copy may be a node of the original; do not change the original.
- **Example:**

  ```text
  Input:  cloneChain(chainFromArray([1, 2, 3]))
  Output: a new chain 1 -> 2 -> 3 -> null (three new nodes)
  Input:  cloneChain(null)
  Output: null
  ```

- **Explanation:** The original and the copy have the same values in the same order, but they are two separate chains of three nodes each.
- **Hints:**
  - **Hint 1:** Walk along the original with a variable that holds the node you are looking at. For each one, create a new node.
  - **Hint 2:** Keep the copy's head and the copy's last node, so that every new node can be attached after the previous new node.
  - **Hint 3:** If `head` is `null`, return `null`. Create the first new node and remember it as both head and last. Then move along the original: for each node, create a new node with its value, set the last copy's `next` to it, and make it the new last. Return the head.
- **Starter code:**

  ```js
  function chainFromArray(values) {
    let head = null;
    for (let i = values.length - 1; i >= 0; i -= 1) {
      head = { value: values[i], next: head };
    }
    return head;
  }

  function cloneChain(head) {
    // TODO: return the head of a new chain with the same values; share no node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Clone with Shortcuts

- **Difficulty:** Medium
- **Concepts:** copying a structure with extra arrows, old-to-new `Map`, two passes
- **Problem description:** Each node of this chain holds a `value`, a `next` arrow to the following node (or `null`), and a `shortcut` arrow to **any** node of the same chain (possibly itself) or `null`. Write `cloneWithShortcuts` so that it returns the head of a completely new chain: new nodes with the same values, in which every copied node's `next` and `shortcut` point at the **copied** counterparts of the original targets, never at original nodes. A shortcut may point at a node that is not copied yet, so copy in two passes: first create all the new nodes, remembering which new node belongs to which old node in a `Map`; then connect them. A helper `shortcutChain` builds test chains.
- **Input:** `head`, the first node of the chain, or `null`.
- **Output:** the head of the copy, or `null`.
- **Constraints:** no node of the copy may be a node of the original; do not change the original.
- **Example:**

  ```text
  Input:  const head = shortcutChain([1, 2, 3], [2, null, 0]);   (shortcut targets by position)
  Input:  const copy = cloneWithShortcuts(head);
  Output: values 1, 2, 3; the copy's first shortcut is the copy's third node; its third shortcut is its first node; no original node is reused
  Input:  cloneWithShortcuts(null)
  Output: null
  ```

- **Explanation:** The original's first shortcut targets the original third node, so the copy's first shortcut must target the copy's third node. The `Map` is how you find "the copy of that node".
- **Hints:**
  - **Hint 1:** A shortcut can point forward to a node you have not copied yet. How will you find the copy of a node?
  - **Hint 2:** Do two passes. In the first, make a new node for every old node and store the pair in a `Map`. A `Map` compares object keys by identity.
  - **Hint 3:** Walk the old chain and, for each old node, store a new node (same value, empty arrows) under it in the map. Walk the old chain again: for each old node, set its copy's `next` to the map's copy of `next` (or `null`), and the copy's `shortcut` to the map's copy of `shortcut` (or `null`). Return the copy of the head.
- **Starter code:**

  ```js
  function shortcutChain(values, shortcutIndexes) {
    const nodes = values.map((value) => ({ value: value, next: null, shortcut: null }));
    for (let i = 0; i < nodes.length; i += 1) {
      if (i + 1 < nodes.length) {
        nodes[i].next = nodes[i + 1];
      }
      if (shortcutIndexes[i] !== null) {
        nodes[i].shortcut = nodes[shortcutIndexes[i]];
      }
    }
    return nodes.length === 0 ? null : nodes[0];
  }

  function cloneWithShortcuts(head) {
    // TODO: return the head of a copy whose next and shortcut arrows point at copied nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Leaf Key Paths

- **Difficulty:** Medium
- **Concepts:** one working path, saving copies of it, undoing a step after recursion
- **Problem description:** In a nested object, a **leaf** is a value that is not an object (a number, a string, `null`, and so on). Write `leafPaths` so that it returns the **path** of keys that leads from the top object to each leaf, as an array of keys, in depth-first order following each object's key order. Use one shared working `path` array: add a key before going deeper, remove it when you come back, and when you reach a leaf save a **copy** of the path. An empty object contributes no leaves.
- **Input:** `object`, a nested plain object whose values are primitives, `null` or other plain objects (no arrays).
- **Output:** an array of paths, each an array of strings.
- **Constraints:** do not change the input; there are no circular references.
- **Example:**

  ```text
  Input:  leafPaths({ a: 1, b: { c: 2, d: { e: 3 } } })
  Output: [['a'], ['b', 'c'], ['b', 'd', 'e']]
  Input:  leafPaths({ x: {} })
  Output: []
  Input:  leafPaths({})
  Output: []
  ```

- **Explanation:** The leaf `1` is reached by key `a`, the leaf `2` by `b` then `c`, and the leaf `3` by `b`, `d`, `e`. The empty object under `x` has nothing inside.
- **Hints:**
  - **Hint 1:** Walk down the object and remember the keys taken so far.
  - **Hint 2:** A single working array can be reused if you add a key before going down and remove it after coming back. When you save a finished path, save a copy, or the saved entries will all change as the working array changes.
  - **Hint 3:** Keep a results list and a working path. A helper visits an object: for each key, push the key; if the value is an object (not `null`), visit it; otherwise push a copy of the path onto the results; then pop the key. Return the results.
- **Starter code:**

  ```js
  function leafPaths(object) {
    // TODO: return the key path to every leaf value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Count the Shared Objects

- **Difficulty:** Medium
- **Concepts:** finding aliasing inside a structure, visited tracking, cycles
- **Problem description:** In a nested structure of arrays and objects, some arrays or objects may be reached through **more than one arrow**: the same row stored twice in a grid, or one list used by two records. Write `countSharedObjects` so that it counts how many distinct arrays and objects have **two or more** arrows pointing at them from inside the structure. Count one arrow per array slot or object line that holds it. The root has no arrow pointing at it unless something inside refers back to it. A cycle must not make your function run forever.
- **Input:** `root`, a primitive, or arrays and plain objects (possibly with shared parts and cycles).
- **Output:** the number of shared arrays and objects.
- **Constraints:** no functions; do not change the input.
- **Example:**

  ```text
  Input:  const shared = [1]; countSharedObjects({ a: shared, b: shared })
  Output: 1
  Input:  countSharedObjects(Array(3).fill([]))
  Output: 1
  Input:  countSharedObjects([[1], [1]])
  Output: 0
  Input:  const loop = {}; loop.self = loop; countSharedObjects(loop)
  Output: 0
  ```

- **Explanation:** In the first call one array has two arrows. In the second, the one inner array has three arrows pointing at it, so it counts once. In the third, two separate arrays each have one arrow. In the fourth, `loop` has exactly one arrow pointing at it (its own `self` line).
- **Hints:**
  - **Hint 1:** For every array or object, count how many arrows point at it from inside.
  - **Hint 2:** A `Map` from each container to its arrow count works. Visit each container's contents only once, or a cycle will never end. Register the root first with a count of 0.
  - **Hint 3:** If the root is an object, put it in the map with 0. A helper visits a container: for each value that is an object (not `null`), note whether the map already had it, add 1 to its count, and visit it only if it was new. At the end, count the entries whose count is at least 2.
- **Starter code:**

  ```js
  function countSharedObjects(root) {
    // TODO: count the arrays and objects that have two or more arrows pointing at them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Try, Then Commit or Roll Back

- **Difficulty:** Medium
- **Concepts:** editing a deep copy, all-or-nothing changes, `try` and `catch`
- **Problem description:** Sometimes a group of changes must either all happen or none. Write `applyOrRollback` so that it edits a **deep copy** of `state` by calling each function in `edits` with that copy, in order (each edit changes the copy in place and may throw an error). If every edit succeeds, return the edited copy. If any edit throws, return the **original `state` itself**, untouched, as if nothing had happened. Because the original is never edited, a failure leaves nothing to undo.
- **Input:** `state`, plain nested data; `edits`, an array of functions, each taking the working copy.
- **Output:** the edited copy when all edits succeed, otherwise `state`.
- **Constraints:** `state` must never be changed; `edits` may be empty (then return a copy).
- **Example:**

  ```text
  Input:  const state = { balance: 100, log: [] };
  Input:  applyOrRollback(state, [(s) => { s.balance -= 30; s.log.push('buy'); }])
  Output: { balance: 70, log: ['buy'] }       (state is still { balance: 100, log: [] })
  Input:  applyOrRollback(state, [(s) => { s.balance -= 30; }, (s) => { if (s.balance < 100) { throw new Error('too low'); } }])
  Output: state itself, unchanged
  ```

- **Explanation:** In the second call the first edit succeeds on the copy but the second throws, so the copy is thrown away and the untouched original comes back.
- **Hints:**
  - **Hint 1:** Edit a scratch copy, never the original.
  - **Hint 2:** `structuredClone` makes the deep copy, and `try`/`catch` around the whole sequence of edits catches a failure in any of them.
  - **Hint 3:** Make the deep copy. Inside `try`, call each edit with the copy. If anything throws, return `state`. After the `try`, return the copy.
- **Starter code:**

  ```js
  function applyOrRollback(state, edits) {
    // TODO: run every edit on a deep copy; return the copy, or state if any edit throws
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Immutable Todo Actions

- **Difficulty:** Medium
- **Concepts:** pure updates, copying only what changes, sharing the rest
- **Problem description:** A to-do app keeps its data in a state object `{ nextId, todos }`, where `todos` is an array of `{ id, text, done }`. Write `applyActions` so that it applies a list of actions in order and returns the final state. `{ type: 'add', text }` appends a new todo with `id` equal to the current `nextId` and `done: false`, and increases `nextId` by 1. `{ type: 'toggle', id }` flips `done` for the todo with that id. `{ type: 'remove', id }` removes that todo. An unknown id changes nothing. The starting state and everything inside it must **never be changed** (the tests freeze them), and a todo that did not change must be **the same object** in the result.
- **Input:** `state`, an object `{ nextId, todos }`; `actions`, an array of action objects.
- **Output:** the final state.
- **Constraints:** ids are unique; with no actions you may return `state` itself.
- **Example:**

  ```text
  Input:  const start = { nextId: 3, todos: [{ id: 1, text: 'milk', done: false }, { id: 2, text: 'eggs', done: false }] };
  Input:  applyActions(start, [{ type: 'toggle', id: 2 }, { type: 'add', text: 'tea' }])
  Output: { nextId: 4, todos: [{ id: 1, text: 'milk', done: false }, { id: 2, text: 'eggs', done: true }, { id: 3, text: 'tea', done: false }] }
  Input:  applyActions(start, [{ type: 'remove', id: 1 }])
  Output: { nextId: 3, todos: [{ id: 2, text: 'eggs', done: false }] }
  ```

- **Explanation:** Toggling creates a new todo object for id 2 only; the todo with id 1 is reused. Adding builds a new todos array. The starting state keeps its two original todos.
- **Hints:**
  - **Hint 1:** Treat each action as a step that turns the old state into a new state, never writing into the old one.
  - **Hint 2:** For `add`, build a new array with spread. For `toggle`, use `map`, returning a new todo only for the matching id and the same todo otherwise. For `remove`, use `filter`.
  - **Hint 3:** Start with `current` equal to `state`. For each action, replace `current` by a new state object: for `add`, a new `nextId` and a todos array holding the old todos and the new one; for `toggle`, the old state with a mapped todos array; for `remove`, the old state with a filtered todos array. Return `current`.
- **Starter code:**

  ```js
  function applyActions(state, actions) {
    // TODO: return the final state without changing state or any todo in it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can draw variable boxes and shelf addresses and say which names are aliases.
- [ ] I can predict what a function does to the array or object its caller passed in.
- [ ] I can explain why `const` does not stop `push`, and why `[1] === [1]` is `false`.
- [ ] I can compare two arrays or objects by contents, including nested ones.
- [ ] I can make shallow and deep copies, and say exactly what each one shares.
- [ ] I can write a function as mutating or as pure, and test that it left its input alone.
- [ ] I can update a grid, a nested record or a linked chain without changing the original.
- [ ] I can store snapshots of a changing array without storing one array repeatedly.
- [ ] I can say what `Object.freeze` protects, and what it does not.

## Solutions and Explanations

### Solution 01: Copy by Value

```js
const assert = require('node:assert/strict');

function copyThenChangeNumber(start) {
  let original = start;
  const copy = original;
  original = original + 10;
  return [original, copy];
}

assert.deepEqual(copyThenChangeNumber(5), [15, 5]);
assert.deepEqual(copyThenChangeNumber(0), [10, 0]);
assert.deepEqual(copyThenChangeNumber(-10), [0, -10]); // additional test: a negative start
console.log('Solution 01: all tests passed');
```

**Approach:** A number is stored directly in its box, so `const copy = original;` puts a second, separate 5 into a new box. The later assignment to `original` replaces the value in that one box only. The function returns the two values in an array, which lets the caller see that they differ.

**Dry run (call `copyThenChangeNumber(5)`):**

| Step | Line | `start` | `original` | `copy` |
|---|---|---|---|---|
| 1 | call | 5 | (none) | (none) |
| 2 | `let original = start;` | 5 | 5 | (none) |
| 3 | `const copy = original;` | 5 | 5 | 5 |
| 4 | `original = original + 10;` | 5 | 15 | 5 |
| 5 | `return [original, copy];` | 5 | 15 | 5 |

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. Two boxes plus the two-item result.

**Edge cases:** Zero and negative starts work the same way. Nothing here involves an arrow, so the boxes can never become linked.

**Additional test:** `copyThenChangeNumber(-10)` returns `[0, -10]` (also asserted in the code above).

### Solution 02: Two Names, One Array

```js
const assert = require('node:assert/strict');

function pushThroughAlias(numbers, extra) {
  const alias = numbers;
  alias.push(extra);
  return numbers.length;
}

const list = [1, 2, 3];
assert.equal(pushThroughAlias(list, 4), 4);
assert.deepEqual(list, [1, 2, 3, 4]); // the caller's array grew
const empty = [];
assert.equal(pushThroughAlias(empty, 9), 1);
assert.deepEqual(empty, [9]); // edge case: starting from an empty array
assert.equal(pushThroughAlias(list, 5), 5); // additional test: calling again keeps growing the same array
console.log('Solution 02: all tests passed');
```

**Approach:** `const alias = numbers;` copies the arrow, not the array, so `alias` and `numbers` (and the caller's `list`) all reach one shelf item. `alias.push(extra)` edits that item, and `numbers.length` then counts the new item. This is the aliasing behaviour that the later problems learn to avoid or to use on purpose.

**Dry run (call `pushThroughAlias(list, 4)`):**

| Step | Line | `numbers` | `alias` | `@1` |
|---|---|---|---|---|
| 1 | call, `list` holds the arrow `@1` | -> @1 | (none) | `[1, 2, 3]` |
| 2 | `const alias = numbers;` | -> @1 | -> @1 | `[1, 2, 3]` |
| 3 | `alias.push(extra);` | -> @1 | -> @1 | `[1, 2, 3, 4]` |
| 4 | `return numbers.length;` | -> @1 | -> @1 | returns 4 |

**Time complexity:** O(1). `push` adds one item at the end (amortised constant time).

**Space complexity:** O(1) auxiliary. The alias is just another arrow; no array is copied.

**Edge cases:** An empty array becomes `[9]` and returns 1. Calling the function again on the same array keeps growing it, because every call shares the one array.

**Additional test:** After the first two calls, `pushThroughAlias(list, 5)` returns `5` (also asserted in the code above).

### Solution 03: Same Array or Not?

```js
const assert = require('node:assert/strict');

function isSameArray(first, second) {
  return first === second;
}

const a = [1, 2];
assert.equal(isSameArray(a, a), true);
assert.equal(isSameArray([1, 2], [1, 2]), false);
const b = a;
assert.equal(isSameArray(a, b), true); // additional test: an alias is the same array
assert.equal(isSameArray(a, [...a]), false); // a copy is a different array
assert.equal(isSameArray([], []), false); // edge case: two empty arrays are still two arrays
console.log('Solution 03: all tests passed');
```

**Approach:** For arrays and objects, `===` does not look inside. It asks whether both sides hold the same arrow. Each array literal builds a new shelf item, so two literals are never identical, while two names assigned from one array are.

**Dry run (call `isSameArray([1, 2], [1, 2])`):**

| Step | What happens | `first` | `second` | Result |
|---|---|---|---|---|
| 1 | the first literal builds an array | -> @1 | | |
| 2 | the second literal builds another array | -> @1 | -> @2 | |
| 3 | `first === second` compares `@1` with `@2` | -> @1 | -> @2 | `false` |

**Time complexity:** O(1). One comparison of two arrows, whatever the array sizes.

**Space complexity:** O(1) auxiliary. Nothing is created.

**Edge cases:** Two empty arrays are still two arrays. Comparing an array with itself is `true`.

**Additional test:** `isSameArray(a, b)` for an alias `b` is `true` (also asserted in the code above).

### Solution 04: Make a Real Copy

```js
const assert = require('node:assert/strict');

function copyArray(numbers) {
  return numbers.slice();
}

const original = [1, 2, 3];
const copy = copyArray(original);
assert.deepEqual(copy, [1, 2, 3]);
assert.notEqual(copy, original); // a different array
copy.push(4);
assert.deepEqual(original, [1, 2, 3]); // additional test: changing the copy leaves the original alone
const emptyCopy = copyArray([]);
assert.deepEqual(emptyCopy, []); // edge case: an empty array
console.log('Solution 04: all tests passed');
```

**Approach:** `slice()` with no arguments builds a new array holding the items from the first to the last. The numbers are primitives, so each item is copied as a value and the new array shares nothing with the old one. Writing `[...numbers]` does the same job.

**Dry run (call `copyArray([1, 2, 3])`):**

| Step | What happens | `numbers` | `@1` | `@2` |
|---|---|---|---|---|
| 1 | call; the caller's array is `@1` | -> @1 | `[1, 2, 3]` | |
| 2 | `numbers.slice()` creates a new array and copies the items | -> @1 | `[1, 2, 3]` | `[1, 2, 3]` |
| 3 | `return` hands back the arrow `@2` | -> @1 | `[1, 2, 3]` | `[1, 2, 3]` |

**Time complexity:** O(n), where n is the number of items, because every item is copied once.

**Space complexity:** O(n) for the new array that is returned (O(1) beyond the output).

**Edge cases:** An empty array gives a new empty array. Items that are numbers cannot be shared, but if the items were arrays, they would be (a shallow copy).

**Additional test:** pushing onto `copy` leaves `original` as `[1, 2, 3]` (also asserted in the code above).

### Solution 05: Copy a Card

```js
const assert = require('node:assert/strict');

function copyCard(card) {
  return { ...card };
}

const card = { name: 'Ana', age: 30 };
const copy = copyCard(card);
assert.deepEqual(copy, { name: 'Ana', age: 30 });
assert.notEqual(copy, card);
copy.age = 31;
assert.equal(card.age, 30); // additional test: the original did not change
const odd = copyCard({ name: '', age: 0 });
assert.deepEqual(odd, { name: '', age: 0 }); // edge case: empty and zero values are copied too
console.log('Solution 05: all tests passed');
```

**Approach:** The curly braces create a **new** object, and the spread writes every line of `card` into it. Because `name` is a string and `age` is a number, the copy holds its own values. Assigning `copy.age` therefore changes only the copy.

**Dry run (call `copyCard(card)`):**

| Step | What happens | `card` | `@1` (original) | `@2` (copy) |
|---|---|---|---|---|
| 1 | call | -> @1 | `{ name: 'Ana', age: 30 }` | |
| 2 | `{ ...card }` makes a new object and copies both lines | -> @1 | `{ name: 'Ana', age: 30 }` | `{ name: 'Ana', age: 30 }` |
| 3 | the caller sets `copy.age = 31` | -> @1 | `{ name: 'Ana', age: 30 }` | `{ name: 'Ana', age: 31 }` |

**Time complexity:** O(k), where k is the number of lines (properties) in the card.

**Space complexity:** O(k) for the new object returned.

**Edge cases:** Falsy values such as `0` and `''` are copied like any other. An empty card `{}` gives a new empty object.

**Additional test:** after `copy.age = 31`, `card.age` is still `30` (also asserted in the code above).

### Solution 06: Const Is Not Frozen

```js
const assert = require('node:assert/strict');

function growConstList(count) {
  const list = [];
  for (let number = 1; number <= count; number += 1) {
    list.push(number);
  }
  return list;
}

assert.deepEqual(growConstList(3), [1, 2, 3]);
assert.deepEqual(growConstList(0), []); // edge case: the loop never runs
assert.deepEqual(growConstList(1), [1]);
assert.throws(() => {
  const sealed = [];
  sealed = [1]; // additional test: replacing the arrow in a const box is an error
}, TypeError);
console.log('Solution 06: all tests passed');
```

**Approach:** The `const` box `list` holds one arrow for its whole life. `push` follows that arrow to the shelf and lengthens the array, which `const` allows. Only an assignment such as `list = ...` would try to change the box, and the last test shows that fails with a `TypeError`.

**Dry run (call `growConstList(3)`):**

| Step | `number` | `list` (array `@1`) | Note |
|---|---|---|---|
| start | (none) | `[]` | `const list = [];` the box holds `-> @1` |
| 1 | 1 | `[1]` | `list.push(1)` changes `@1`, not the box |
| 2 | 2 | `[1, 2]` | |
| 3 | 3 | `[1, 2, 3]` | |
| end | 4 | `[1, 2, 3]` | `4 <= 3` is false; `return list` |

**Time complexity:** O(n), where n is `count`: one push per number.

**Space complexity:** O(n) for the returned array (O(1) beyond the output).

**Edge cases:** `count = 0` returns a new empty array. Each call creates its own `list`, so two calls never share one.

**Additional test:** reassigning a `const` array throws `TypeError` (also asserted in the code above).

### Solution 07: Change the Caller's Array

```js
const assert = require('node:assert/strict');

function doubleInPlace(numbers) {
  for (let i = 0; i < numbers.length; i += 1) {
    numbers[i] = numbers[i] * 2;
  }
}

const list = [1, 2, 3];
const result = doubleInPlace(list);
assert.deepEqual(list, [2, 4, 6]); // the caller's array changed
assert.equal(result, undefined); // and nothing was returned
const none = [];
doubleInPlace(none);
assert.deepEqual(none, []); // edge case: an empty array
const same = list;
doubleInPlace(list);
assert.deepEqual(same, [4, 8, 12]); // additional test: an alias sees the change too
console.log('Solution 07: all tests passed');
```

**Approach:** The parameter holds the same arrow as the caller's variable. Writing `numbers[i] = ...` goes to the shelf and changes a slot, so every name that points at the array sees the new values. The function has no `return`, which is the usual way to say "I changed it in place".

**Dry run (call `doubleInPlace(list)` with `list = [1, 2, 3]`):**

| Step | `i` | Line | `@1` (the one array) |
|---|---|---|---|
| start | (none) | call; `numbers` and `list` both hold `-> @1` | `[1, 2, 3]` |
| 1 | 0 | `numbers[0] = 1 * 2` | `[2, 2, 3]` |
| 2 | 1 | `numbers[1] = 2 * 2` | `[2, 4, 3]` |
| 3 | 2 | `numbers[2] = 3 * 2` | `[2, 4, 6]` |
| end | 3 | `3 < 3` is false, so the function returns `undefined` | `[2, 4, 6]` |

**Time complexity:** O(n), where n is the length of the array: each slot is visited once.

**Space complexity:** O(1) auxiliary. No second array is created, which is the advantage of in-place work.

**Edge cases:** An empty array runs the loop zero times. Calling the function twice quadruples the original values, because the same array is changed each time.

**Additional test:** an alias of the array sees the doubled values (also asserted in the code above).

### Solution 08: Leave the Caller's Array Alone

```js
const assert = require('node:assert/strict');

function doubledCopy(numbers) {
  return numbers.map((number) => number * 2);
}

const list = [1, 2, 3];
const result = doubledCopy(list);
assert.deepEqual(result, [2, 4, 6]);
assert.deepEqual(list, [1, 2, 3]); // the input is untouched
assert.notEqual(result, list); // a different array
assert.deepEqual(doubledCopy([]), []); // edge case: an empty array
assert.deepEqual(doubledCopy(list), doubledCopy(list)); // additional test: the same input always gives the same output
console.log('Solution 08: all tests passed');
```

**Approach:** `map` builds a new array by applying the arrow function to each item and collecting the answers, and it never writes into the array it was called on. The function reads `numbers`, changes nothing, uses nothing from outside, and returns a new array, so it is pure. A loop that pushes `number * 2` onto a fresh array would work equally well.

**Dry run (call `doubledCopy([1, 2, 3])`):**

| Step | Item read from `@1` | New array `@2` |
|---|---|---|
| start | | `[]` (created by `map`) |
| 1 | 1 | `[2]` |
| 2 | 2 | `[2, 4]` |
| 3 | 3 | `[2, 4, 6]` |
| end | `@1` is still `[1, 2, 3]` | returned |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(n) for the new array that is returned.

**Edge cases:** An empty array returns a new empty array. Calling it twice on one input gives equal, separate arrays.

**Additional test:** two calls on the same input return equal contents (also asserted in the code above).

### Solution 09: Which Methods Change the Array?

```js
const assert = require('node:assert/strict');

const MUTATING_METHODS = ['push', 'pop', 'shift', 'unshift', 'splice', 'sort', 'reverse', 'fill'];

function changesArrayInPlace(methodName) {
  return MUTATING_METHODS.includes(methodName);
}

assert.equal(changesArrayInPlace('splice'), true);
assert.equal(changesArrayInPlace('slice'), false);
assert.equal(changesArrayInPlace(''), false); // edge case: the empty name
assert.equal(changesArrayInPlace('Push'), false); // capitals do not match
const list = [3, 1, 2];
list.slice(); // additional test: check the claim on a real array
assert.deepEqual(list, [3, 1, 2]); // slice left the array alone
list.reverse();
assert.deepEqual(list, [2, 1, 3]); // reverse changed it
console.log('Solution 09: all tests passed');
```

**Approach:** The eight names are stored once in a constant array. `includes` compares strings by value, so the function answers whether the given text is in that list. The last assertions check the table against reality: `slice` returned a copy and left `list` alone, while `reverse` rearranged `list` itself.

**Dry run (call `changesArrayInPlace('slice')`):**

| Step | What happens | Result |
|---|---|---|
| 1 | `MUTATING_METHODS.includes('slice')` compares `'slice'` with `'push'`, `'pop'`, `'shift'`, `'unshift'`, `'splice'`, `'sort'`, `'reverse'`, `'fill'` | no match |
| 2 | no entry matched, so `includes` answers `false` | `false` |

**Time complexity:** O(m), where m = 8 is the number of stored names. That is a fixed size, so in practice O(1).

**Space complexity:** O(1) auxiliary. The list of names exists once.

**Edge cases:** `''` and wrong capitals return `false`. `'splice'` is true although `'slice'` is false: the letters differ by one, the behaviour by a lot.

**Additional test:** `list.slice()` leaves `[3, 1, 2]` unchanged but `list.reverse()` gives `[2, 1, 3]` (also asserted in the code above).

### Solution 10: Freeze a Card

```js
'use strict';
const assert = require('node:assert/strict');

function freezeCard(card) {
  return Object.freeze(card);
}

const card = { name: 'Ana', tags: ['a'] };
const result = freezeCard(card);
assert.equal(result, card); // the same object, not a copy
assert.equal(Object.isFrozen(card), true);
assert.throws(() => {
  card.name = 'Bo'; // strict mode turns the ignored write into an error
}, TypeError);
assert.equal(card.name, 'Ana');
card.tags.push('b'); // additional test: the freeze is shallow, so the inner array still changes
assert.deepEqual(card.tags, ['a', 'b']);
assert.equal(Object.isFrozen(freezeCard({})), true); // edge case: an empty object
console.log('Solution 10: all tests passed');
```

**Approach:** `Object.freeze(card)` locks the card's own lines and returns the same object, so `return Object.freeze(card);` does both jobs. The first line `'use strict';` makes the forbidden assignment throw so the test can see it. The freeze does not reach the `tags` array: it was never frozen.

**Dry run (call `freezeCard(card)`):**

| Step | What happens | `card` | frozen? |
|---|---|---|---|
| 1 | call; the object is `@1` | -> @1 | no |
| 2 | `Object.freeze(card)` locks the lines of `@1` and returns the arrow `@1` | -> @1 | yes |
| 3 | `card.name = 'Bo'` in strict mode | -> @1 | throws `TypeError`, name stays `'Ana'` |
| 4 | `card.tags.push('b')` follows the arrow to the inner array | -> @1 | works: `tags` is not frozen |

**Time complexity:** O(k), where k is the number of own lines of the card.

**Space complexity:** O(1) auxiliary. The same object is locked, not copied.

**Edge cases:** An empty object can be frozen. Freezing an already frozen object does nothing and does not fail.

**Additional test:** `card.tags.push('b')` still works after the freeze (also asserted in the code above).

### Solution 11: Copy and Override

```js
const assert = require('node:assert/strict');

function copyWithNewCity(card, city) {
  return { ...card, city };
}

const card = { name: 'Ana', city: 'Leeds' };
const moved = copyWithNewCity(card, 'York');
assert.deepEqual(moved, { name: 'Ana', city: 'York' });
assert.deepEqual(card, { name: 'Ana', city: 'Leeds' }); // the original is untouched
assert.notEqual(moved, card);
const same = copyWithNewCity({ name: 'Bo', city: 'Rome' }, 'Rome'); // edge case: nothing changes
assert.deepEqual(same, { name: 'Bo', city: 'Rome' });
console.log('Solution 11: all tests passed');
```

**Approach:** `{ ...card, city }` builds a new object in two steps. The spread writes `name` and the old `city`; then the shorthand `city` line writes the parameter's value under the key `city`, replacing the copied one. The original object is only read.

**Dry run (call `copyWithNewCity(card, 'York')`):**

| Step | What happens | `@1` (card) | `@2` (result) |
|---|---|---|---|
| 1 | call | `{ name: 'Ana', city: 'Leeds' }` | |
| 2 | spread writes the lines of `@1` into a new object | `{ name: 'Ana', city: 'Leeds' }` | `{ name: 'Ana', city: 'Leeds' }` |
| 3 | the line `city` overwrites `city` in the new object | `{ name: 'Ana', city: 'Leeds' }` | `{ name: 'Ana', city: 'York' }` |

**Time complexity:** O(k), where k is the number of lines in the card.

**Space complexity:** O(k) for the new object that is returned.

**Edge cases:** Setting the same city still returns a new object. A card with extra lines keeps them, because the spread copies every line.

**Additional test:** `copyWithNewCity({ name: 'Bo', city: 'Rome' }, 'Rome')` returns an equal but new card (also asserted in the code above).

### Solution 12: Spread in the Middle

```js
const assert = require('node:assert/strict');

function wrapWith(list, first, last) {
  return [first, ...list, last];
}

const list = [2, 3];
assert.deepEqual(wrapWith(list, 1, 4), [1, 2, 3, 4]);
assert.deepEqual(list, [2, 3]); // the input is untouched
assert.deepEqual(wrapWith([], 'a', 'b'), ['a', 'b']); // edge case: an empty list
assert.notEqual(wrapWith(list, 1, 4), list); // additional test: always a new array
console.log('Solution 12: all tests passed');
```

**Approach:** An array literal can hold several pieces. `first` is one piece, `...list` writes every item of `list` at that spot, and `last` is the final piece. The result is a brand-new array, so `list` is only read.

**Dry run (call `wrapWith([2, 3], 1, 4)`):**

| Step | Piece written | New array so far |
|---|---|---|
| 1 | `first` (1) | `[1]` |
| 2 | `...list` (2, then 3) | `[1, 2, 3]` |
| 3 | `last` (4) | `[1, 2, 3, 4]` |

**Time complexity:** O(n), where n is the length of `list`: every item is copied once.

**Space complexity:** O(n) for the returned array.

**Edge cases:** An empty `list` leaves just `first` and `last`. If `first` or `last` were arrays, they would be added as single items (not spread).

**Additional test:** the result is never the same array as `list` (also asserted in the code above).

### Solution 13: Same Contents?

```js
const assert = require('node:assert/strict');

function haveSameNumbers(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  for (let i = 0; i < first.length; i += 1) {
    if (first[i] !== second[i]) {
      return false;
    }
  }
  return true;
}

assert.equal(haveSameNumbers([1, 2, 3], [1, 2, 3]), true);
assert.equal(haveSameNumbers([1, 2], [2, 1]), false);
assert.equal(haveSameNumbers([], []), true); // edge case: two empty arrays have the same contents
assert.equal(haveSameNumbers([1, 2], [1, 2, 3]), false); // additional test: different lengths
const a = [4, 5];
assert.equal(haveSameNumbers(a, [...a]), true); // equal contents, though a !== [...a]
console.log('Solution 13: all tests passed');
```

**Approach:** Two arrays can only have the same contents if they have the same length, so that check comes first and saves work. Then each index is compared, and the first mismatch settles the answer as `false`. If the loop completes with no mismatch, every pair matched.

**Dry run (call `haveSameNumbers([1, 2], [2, 1])`):**

| Step | `i` | `first[i]` | `second[i]` | Result |
|---|---|---|---|---|
| 1 | | | | lengths 2 and 2 are equal, continue |
| 2 | 0 | 1 | 2 | different, `return false` |

**Time complexity:** O(n), where n is the length of the arrays, in the worst case (they match everywhere). It stops early at the first difference.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty arrays are equal (the loop never runs). Different lengths are rejected before any item is read. The same numbers in a different order are not equal.

**Additional test:** `haveSameNumbers(a, [...a])` is `true` even though `a === [...a]` would be `false` (also asserted in the code above).

### Solution 14: Identical, Equal or Different?

```js
const assert = require('node:assert/strict');

function describeRelation(first, second) {
  if (first === second) {
    return 'identical';
  }
  if (first.name === second.name && first.age === second.age) {
    return 'equal';
  }
  return 'different';
}

const card = { name: 'Ana', age: 30 };
assert.equal(describeRelation(card, card), 'identical');
assert.equal(describeRelation(card, { name: 'Ana', age: 30 }), 'equal');
assert.equal(describeRelation(card, { name: 'Ana', age: 31 }), 'different');
const alias = card;
assert.equal(describeRelation(card, alias), 'identical'); // additional test: an alias is the same object
assert.equal(describeRelation(card, { ...card }), 'equal'); // a shallow copy is equal, not identical
console.log('Solution 14: all tests passed');
```

**Approach:** Identity is the stricter relationship, so it is asked first: `===` on objects compares arrows. Only when the arrows differ does the function compare the lines. The order matters, because an object that is identical to another is also equal to it, and the function must report the stronger fact.

**Dry run (call `describeRelation(card, { name: 'Ana', age: 30 })`):**

| Step | Test | Values | Result |
|---|---|---|---|
| 1 | `first === second` | `@1` and `@2` are different objects | false, continue |
| 2 | `first.name === second.name` | `'Ana'` and `'Ana'` | true |
| 3 | `first.age === second.age` | 30 and 30 | true, so `return 'equal'` |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A card compared with itself is `'identical'`, not `'equal'`. A copy made with spread is `'equal'`. If the order of the first two checks were swapped, identical cards would be reported as equal.

**Additional test:** `describeRelation(card, { ...card })` returns `'equal'` (also asserted in the code above).

### Solution 15: Empty the Caller's Array

```js
const assert = require('node:assert/strict');

function emptyOut(list) {
  while (list.length > 0) {
    list.pop();
  }
}

function wrongEmptyOut(list) {
  list = []; // only replaces the parameter's own arrow
}

const items = [1, 2, 3];
const sameArray = items;
emptyOut(items);
assert.deepEqual(items, []);
assert.equal(items, sameArray); // still the very same array object
const none = [];
emptyOut(none);
assert.deepEqual(none, []); // edge case: already empty
const kept = [7, 8];
wrongEmptyOut(kept);
assert.deepEqual(kept, [7, 8]); // additional test: reassigning the parameter did nothing to the caller
console.log('Solution 15: all tests passed');
```

**Approach:** The parameter holds the caller's arrow, so removing items with `pop` edits the array the caller sees. The loop repeats while the array still has items. The helper `wrongEmptyOut` shows the trap: `list = []` writes a new arrow into the function's own box, and the caller's array is never touched.

**Dry run (call `emptyOut(items)` with `items = [1, 2, 3]`):**

| Step | `list.length` before the check | Action | `@1` afterwards |
|---|---|---|---|
| 1 | 3 | `pop` removes 3 | `[1, 2]` |
| 2 | 2 | `pop` removes 2 | `[1]` |
| 3 | 1 | `pop` removes 1 | `[]` |
| 4 | 0 | `0 > 0` is false, loop ends | `[]` |

**Time complexity:** O(n), where n is the starting length: one `pop` per item.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array makes no `pop` calls. Because the same array object is emptied, every alias sees it empty.

**Additional test:** `wrongEmptyOut(kept)` leaves `[7, 8]` (also asserted in the code above).

### Solution 16: Fix the Shared Tags

```js
const assert = require('node:assert/strict');

const DEFAULT_TAGS = ['new'];

function makeItem(name) {
  return { name: name, tags: [...DEFAULT_TAGS] };
}

const pen = makeItem('pen');
const ink = makeItem('ink');
pen.tags.push('sale');
assert.deepEqual(pen.tags, ['new', 'sale']);
assert.deepEqual(ink.tags, ['new']); // the other item is unaffected
assert.deepEqual(DEFAULT_TAGS, ['new']); // additional test: the template never changes
assert.deepEqual(makeItem('cup'), { name: 'cup', tags: ['new'] });
assert.notEqual(makeItem('a').tags, makeItem('b').tags); // edge case: a fresh array on every call
console.log('Solution 16: all tests passed');
```

**Approach:** The bug is that the `tags` line stored the arrow to `DEFAULT_TAGS`, so every item pointed at one array. `[...DEFAULT_TAGS]` builds a new array on every call, and because the tags are strings, a shallow copy is enough. The default now works as a template that is only read, never written.

**Dry run (two calls, then a push):**

| Step | What happens | `DEFAULT_TAGS` | `pen.tags` | `ink.tags` |
|---|---|---|---|---|
| 1 | start | `@1 ['new']` | | |
| 2 | `makeItem('pen')` copies `@1` into `@2` | `@1 ['new']` | `@2 ['new']` | |
| 3 | `makeItem('ink')` copies `@1` into `@3` | `@1 ['new']` | `@2 ['new']` | `@3 ['new']` |
| 4 | `pen.tags.push('sale')` changes `@2` only | `@1 ['new']` | `@2 ['new', 'sale']` | `@3 ['new']` |

**Time complexity:** O(t), where t is the length of the default tag list.

**Space complexity:** O(t) for each new tag array.

**Edge cases:** Every call creates a different array. If the default list held arrays or objects, one more level would have to be copied.

**Additional test:** `DEFAULT_TAGS` is still `['new']` after a push to an item's tags (also asserted in the code above).

### Solution 17: Four Ways to Copy

```js
const assert = require('node:assert/strict');

function fourCopies(numbers) {
  return [numbers.slice(), [...numbers], Array.from(numbers), numbers.concat()];
}

const numbers = [1, 2];
const copies = fourCopies(numbers);
assert.equal(copies.length, 4);
for (const copy of copies) {
  assert.deepEqual(copy, [1, 2]); // same contents as the input
}
assert.equal(new Set([numbers, ...copies]).size, 5); // five distinct arrays, so no sharing
copies[0].push(3);
assert.deepEqual(copies[1], [1, 2]); // additional test: changing one copy leaves the others alone
assert.deepEqual(numbers, [1, 2]);
assert.deepEqual(fourCopies([]), [[], [], [], []]); // edge case: an empty array
console.log('Solution 17: all tests passed');
```

**Approach:** Each of the four expressions builds a new shelf item and copies the items one level deep. The five arrays (the input and four copies) are all different, which the `Set` size confirms. Mutating one copy shows the others are unaffected.

**Dry run (call `fourCopies([1, 2])`):**

| Step | Expression | New array |
|---|---|---|
| 1 | `numbers.slice()` | `@2 [1, 2]` |
| 2 | `[...numbers]` | `@3 [1, 2]` |
| 3 | `Array.from(numbers)` | `@4 [1, 2]` |
| 4 | `numbers.concat()` | `@5 [1, 2]` |
| 5 | the outer literal collects the four arrows | `@6 [@2, @3, @4, @5]` |

**Time complexity:** O(n), where n is the length of `numbers`: four copies of n items is still proportional to n.

**Space complexity:** O(n) for the output: four arrays of n items.

**Edge cases:** An empty array gives four separate empty arrays. For arrays of arrays all four tools would share the inner arrays (they are shallow).

**Additional test:** pushing onto `copies[0]` leaves `copies[1]` as `[1, 2]` (also asserted in the code above).

### Solution 18: Merge Without Changing

```js
const assert = require('node:assert/strict');

function mergeSettings(defaults, overrides) {
  return { ...defaults, ...overrides };
}

const defaults = { theme: 'light', size: 12 };
const merged = mergeSettings(defaults, { size: 14 });
assert.deepEqual(merged, { theme: 'light', size: 14 });
assert.deepEqual(defaults, { theme: 'light', size: 12 }); // the input is untouched
const overrides = { size: 20, font: 'serif' };
assert.deepEqual(mergeSettings(defaults, overrides), { theme: 'light', size: 20, font: 'serif' }); // additional test: a line only in overrides
assert.deepEqual(overrides, { size: 20, font: 'serif' });
const copy = mergeSettings({ a: 1 }, {});
assert.deepEqual(copy, { a: 1 }); // edge case: nothing to override
assert.notEqual(copy, defaults);
console.log('Solution 18: all tests passed');
```

**Approach:** An object literal is a new shelf item. Spreading `defaults` writes its lines first; spreading `overrides` writes its lines afterwards, so the override wins for any shared name. Both inputs are only read. The equivalent `Object.assign({}, defaults, overrides)` is also correct because its first argument is the fresh `{}`; the mistake is passing `defaults` there.

**Dry run (call `mergeSettings({ theme: 'light', size: 12 }, { size: 14 })`):**

| Step | Action | New object `@3` |
|---|---|---|
| 1 | start | `{}` |
| 2 | spread `defaults` (`@1`) | `{ theme: 'light', size: 12 }` |
| 3 | spread `overrides` (`@2`); `size` is written again | `{ theme: 'light', size: 14 }` |
| 4 | return | `@1` is still `{ theme: 'light', size: 12 }` |

**Time complexity:** O(a + b), where a and b are the numbers of lines in the two objects.

**Space complexity:** O(a + b) for the merged object.

**Edge cases:** An empty `overrides` returns a copy of `defaults`, still a different object. Lines that exist only in `overrides` are added. Nested objects inside would be shared (shallow merge).

**Additional test:** merging `{ size: 20, font: 'serif' }` adds `font` and replaces `size` (also asserted in the code above).

### Solution 19: Count the Distinct Rows

```js
const assert = require('node:assert/strict');

function countDistinctRows(grid) {
  const seen = new Set();
  for (const row of grid) {
    seen.add(row);
  }
  return seen.size;
}

const row = [0, 0];
assert.equal(countDistinctRows([row, row, row]), 1);
assert.equal(countDistinctRows([[0], [0], [0]]), 3);
assert.equal(countDistinctRows(Array(3).fill([])), 1); // the shared-row bug, detected
assert.equal(countDistinctRows([]), 0); // edge case: no rows
const built = [];
for (let r = 0; r < 3; r += 1) {
  built.push([]);
}
assert.equal(countDistinctRows(built), 3); // additional test: rows built one by one are separate
console.log('Solution 19: all tests passed');
```

**Approach:** A `Set` stores each value once, and for arrays "the same value" means "the same arrow". Adding every row therefore leaves one entry per distinct row array, whatever the contents. The size of the set is the answer. The helper turns the vague feeling "my rows behave oddly" into a number you can check.

**Dry run (call `countDistinctRows([row, row, row])`):**

| Step | Row added | `seen` after adding | Size |
|---|---|---|---|
| start | | `{}` | 0 |
| 1 | `-> @1` | `{ @1 }` | 1 |
| 2 | `-> @1` again | `{ @1 }` (already there) | 1 |
| 3 | `-> @1` again | `{ @1 }` | 1 |

**Time complexity:** O(r), where r is the number of rows: one `Set` insertion each.

**Space complexity:** O(r) auxiliary for the set.

**Edge cases:** An empty grid gives 0. Rows with equal contents stay separate entries when they are separate arrays.

**Additional test:** three rows built with `push([])` in a loop give 3 (also asserted in the code above).

### Solution 20: Did the Rename Work?

```js
const assert = require('node:assert/strict');

function tryRename(card, newName) {
  try {
    card.name = newName;
  } catch (error) {
    return false; // strict mode: writing to a frozen object throws
  }
  return card.name === newName; // sloppy mode: a frozen object ignores the write silently
}

// The same logic in strict mode, to exercise the catch branch.
function tryRenameStrict(card, newName) {
  'use strict';
  try {
    card.name = newName;
  } catch (error) {
    return false;
  }
  return card.name === newName;
}

const card = { name: 'Ana' };
assert.equal(tryRename(card, 'Bo'), true);
assert.equal(card.name, 'Bo');
const frozen = Object.freeze({ name: 'Ana' });
assert.equal(tryRename(frozen, 'Bo'), false);
assert.equal(tryRenameStrict(frozen, 'Bo'), false); // additional test: strict mode throws, caught
assert.equal(frozen.name, 'Ana');
assert.equal(tryRename(frozen, 'Ana'), true); // edge case: the name already matches
console.log('Solution 20: all tests passed');
```

**Approach:** In sloppy mode a write to a frozen object does nothing and raises no error, so the only way to know is to look at the card afterwards. In strict mode the same write throws a `TypeError`. The function covers both: `catch` handles the thrown case, and the final comparison handles the silent case. The strict twin proves the `catch` branch runs.

**Dry run (call `tryRename(frozen, 'Bo')` in sloppy mode):**

| Step | What happens | `frozen.name` | Result |
|---|---|---|---|
| 1 | `try` block starts; `card.name = 'Bo'` is ignored silently | `'Ana'` | |
| 2 | no error, so `catch` is skipped | `'Ana'` | |
| 3 | `card.name === newName` is `'Ana' === 'Bo'` | `'Ana'` | `false` |

**Time complexity:** O(1). One assignment and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Renaming a frozen card to the name it already has returns `true`, because the name matches even though nothing was written. A card that is not frozen is renamed and `true` is returned.

**Additional test:** `tryRenameStrict(frozen, 'Bo')` returns `false` through the `catch` branch (also asserted in the code above).

### Solution 21: Detect Sharing

```js
const assert = require('node:assert/strict');

function sharesNested(first, second, key) {
  return Object.hasOwn(first, key) && Object.hasOwn(second, key) && first[key] === second[key];
}

const tags = ['a'];
assert.equal(sharesNested({ tags }, { tags }, 'tags'), true);
assert.equal(sharesNested({ tags: ['a'] }, { tags: ['a'] }, 'tags'), false);
assert.equal(sharesNested({}, {}, 'tags'), false); // edge case: undefined === undefined must not count
const original = { name: 'Ana', tags: ['a'] };
assert.equal(sharesNested(original, { ...original }, 'tags'), true); // additional test: a shallow copy shares
assert.equal(sharesNested(original, structuredClone(original), 'tags'), false); // a deep copy does not
assert.equal(sharesNested(original, { tags: original.tags }, 'name'), false); // the second has no 'name'
console.log('Solution 21: all tests passed');
```

**Approach:** Strict equality on two arrays compares their arrows, so `first[key] === second[key]` says whether one inner item is shared. But a missing line reads as `undefined` on both sides, and `undefined === undefined` is `true`, so the function first confirms with `Object.hasOwn` that both objects really own the line. `&&` stops at the first `false`.

**Dry run (call `sharesNested(original, { ...original }, 'tags')`):**

| Step | Test | Values | Result |
|---|---|---|---|
| 1 | `Object.hasOwn(first, 'tags')` | the original has a `tags` line | true |
| 2 | `Object.hasOwn(second, 'tags')` | the spread copy has one too | true |
| 3 | `first['tags'] === second['tags']` | both hold the arrow to `@2`, the original's `tags` array | true |

**Time complexity:** O(1). Three checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two missing lines give `false`. Equal-looking separate arrays give `false`. A line missing from only one object gives `false`.

**Additional test:** a spread copy shares `tags` but a `structuredClone` does not (also asserted in the code above).

### Solution 22: Copy One Level Deeper

```js
const assert = require('node:assert/strict');

function copyCardWithTags(card) {
  return { ...card, tags: [...card.tags] };
}

const card = { name: 'Ana', tags: ['a'] };
const copy = copyCardWithTags(card);
copy.tags.push('b');
assert.deepEqual(card.tags, ['a']); // the original's tags did not grow
assert.deepEqual(copy.tags, ['a', 'b']);
assert.notEqual(copy, card);
assert.notEqual(copy.tags, card.tags); // additional test: both levels are new arrays
assert.deepEqual(copyCardWithTags({ name: 'Bo', tags: [] }), { name: 'Bo', tags: [] }); // edge case: no tags
console.log('Solution 22: all tests passed');
```

**Approach:** The spread copies `name` and the arrow to `tags`; the later `tags` line then replaces that arrow with a new array built from the old one. Both the card and its tags are now separate shelf items. Only the level that changes needs the extra copy, and strings inside `tags` are primitives.

**Dry run (call `copyCardWithTags(card)`):**

| Step | What happens | `card` `@1` | tags `@2` | copy `@3` | copy tags `@4` |
|---|---|---|---|---|---|
| 1 | call | `{ name, tags -> @2 }` | `['a']` | | |
| 2 | the spread makes `@3` with the same lines | same | `['a']` | `{ name, tags -> @2 }` | |
| 3 | `[...card.tags]` makes `@4` and replaces the `tags` line | same | `['a']` | `{ name, tags -> @4 }` | `['a']` |
| 4 | `copy.tags.push('b')` | same | `['a']` | | `['a', 'b']` |

**Time complexity:** O(t), where t is the number of tags.

**Space complexity:** O(t) for the new tags array.

**Edge cases:** An empty `tags` array still becomes a new empty array. If `tags` held objects, those would still be shared by the hand-written version.

**Additional test:** `copy.tags` is a different array from `card.tags` (also asserted in the code above).

#### Improved approach: `structuredClone`

```js
const assert = require('node:assert/strict');

function copyCardWithTags(card) {
  return structuredClone(card);
}

const card = { name: 'Ana', tags: ['a'] };
const copy = copyCardWithTags(card);
copy.tags.push('b');
assert.deepEqual(card.tags, ['a']);
assert.deepEqual(copy, { name: 'Ana', tags: ['a', 'b'] });
assert.notEqual(copy.tags, card.tags);
console.log('Solution 22 (structuredClone): all tests passed');
```

**Trade-offs:** `structuredClone` is one line and stays correct if more nested levels are added later. It copies everything, so it costs more when only one level needs copying, and it throws if the card ever holds a function. The hand-written version copies exactly the level you will change.

### Solution 23: Which Rows Are Shared?

```js
const assert = require('node:assert/strict');

function sharedRowIndexes(original, copy) {
  const shared = [];
  for (let i = 0; i < original.length; i += 1) {
    if (original[i] === copy[i]) {
      shared.push(i);
    }
  }
  return shared;
}

const grid = [[1], [2], [3]];
assert.deepEqual(sharedRowIndexes(grid, [...grid]), [0, 1, 2]);
assert.deepEqual(sharedRowIndexes(grid, grid.map((row) => [...row])), []);
assert.deepEqual(sharedRowIndexes(grid, [grid[0], [2], grid[2]]), [0, 2]); // additional test: a mixed copy
assert.deepEqual(sharedRowIndexes([], []), []); // edge case: no rows
console.log('Solution 23: all tests passed');
```

**Approach:** Rows are arrays, so strict equality on two rows asks "same array?". Walking the row indexes and recording each index where the two grids hold the same arrow gives a direct report of which rows a copy shares. An empty report means the copy's rows are all independent.

**Dry run (call `sharedRowIndexes(grid, [grid[0], [2], grid[2]])`):**

| Step | `i` | `original[i]` | `copy[i]` | Same array? | `shared` |
|---|---|---|---|---|---|
| 1 | 0 | `@1` | `@1` | yes | `[0]` |
| 2 | 1 | `@2` | `@4` (new `[2]`) | no | `[0]` |
| 3 | 2 | `@3` | `@3` | yes | `[0, 2]` |

**Time complexity:** O(r), where r is the number of rows: one comparison per row.

**Space complexity:** O(r) in the worst case for the returned indexes.

**Edge cases:** An empty grid returns `[]`. Rows with equal contents but separate arrays are not reported.

**Additional test:** the mixed copy reports `[0, 2]` (also asserted in the code above).

### Solution 24: Count the Copied Items

```js
const assert = require('node:assert/strict');

function copiedItemsBySpreadLoop(count) {
  let list = [];
  let copied = 0;
  for (let i = 0; i < count; i += 1) {
    copied = copied + list.length; // the spread copies every item the list holds now
    list = [...list, i];
  }
  return copied;
}

assert.equal(copiedItemsBySpreadLoop(4), 6);
assert.equal(copiedItemsBySpreadLoop(1), 0);
assert.equal(copiedItemsBySpreadLoop(0), 0); // edge case: the loop never runs
assert.equal(copiedItemsBySpreadLoop(100), 4950); // additional test: 100 * 99 / 2
console.log('Solution 24: all tests passed');
```

**Approach:** On pass `i` the list holds `i` items, and `[...list, i]` copies all of them into a new array. The counter adds `list.length` just before the spread. The total is `0 + 1 + ... + (count - 1)`, which equals `count * (count - 1) / 2`. Doubling `count` roughly quadruples the work.

**Dry run (call `copiedItemsBySpreadLoop(4)`):**

| Step | `i` | `list.length` before | `copied` after adding | `list` after the spread |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | `[0]` |
| 2 | 1 | 1 | 1 | `[0, 1]` |
| 3 | 2 | 2 | 3 | `[0, 1, 2]` |
| 4 | 3 | 3 | 6 | `[0, 1, 2, 3]` |

**Time complexity:** O(n) for the loop here, where n is `count`; the copying that the loop counts totals O(n squared) items.

**Space complexity:** O(n) for the final list (older lists become garbage, but each pass holds up to two arrays of that size).

**Edge cases:** `count` of 0 or 1 copies nothing. The answer is exactly `count * (count - 1) / 2` for every count.

**Additional test:** `copiedItemsBySpreadLoop(100)` returns `4950` (also asserted in the code above).

#### Improved approach: `push` onto one array

```js
const assert = require('node:assert/strict');

function buildBySpread(count) {
  let list = [];
  for (let i = 0; i < count; i += 1) {
    list = [...list, i];
  }
  return list;
}

function buildByPush(count) {
  const list = [];
  for (let i = 0; i < count; i += 1) {
    list.push(i);
  }
  return list;
}

assert.deepEqual(buildByPush(5), buildBySpread(5));
assert.deepEqual(buildByPush(0), []);
assert.deepEqual(buildByPush(1), [0]);
console.log('Solution 24 (push): all tests passed');
```

**Trade-offs:** `push` writes into one array and copies nothing, so building the list costs O(n) in total instead of O(n squared). Use the spread-in-a-loop pattern only when you truly need every intermediate array to stay unchanged.

### Solution 25: Swap Without Touching the Original

```js
const assert = require('node:assert/strict');

function swappedCopy(list, i, j) {
  const copy = [...list];
  const spare = copy[i];
  copy[i] = copy[j];
  copy[j] = spare;
  return copy;
}

const list = [1, 2, 3];
assert.deepEqual(swappedCopy(list, 0, 2), [3, 2, 1]);
assert.deepEqual(list, [1, 2, 3]); // the original keeps its order
const same = swappedCopy(['a', 'b'], 1, 1);
assert.deepEqual(same, ['a', 'b']); // edge case: the same position twice
assert.notEqual(swappedCopy(list, 1, 1), list); // additional test: still a new array
console.log('Solution 25: all tests passed');
```

**Approach:** The swap itself is a mutation, so the function makes a copy first and mutates only the copy. A spare box holds the first value while the second is copied over it, exactly as when swapping two variables. If `i` equals `j`, the spare equals the item and nothing changes.

**Dry run (call `swappedCopy([1, 2, 3], 0, 2)`):**

| Step | Line | `spare` | `copy` (array `@2`) | `list` (array `@1`) |
|---|---|---|---|---|
| 1 | `const copy = [...list];` | (none) | `[1, 2, 3]` | `[1, 2, 3]` |
| 2 | `const spare = copy[i];` | 1 | `[1, 2, 3]` | `[1, 2, 3]` |
| 3 | `copy[i] = copy[j];` | 1 | `[3, 2, 3]` | `[1, 2, 3]` |
| 4 | `copy[j] = spare;` | 1 | `[3, 2, 1]` | `[1, 2, 3]` |

**Time complexity:** O(n), where n is the length of `list`, because of the copy; the swap itself is O(1).

**Space complexity:** O(n) for the returned copy.

**Edge cases:** Equal positions return an unchanged copy (a new array). A one-item list can only swap position 0 with itself.

**Additional test:** `swappedCopy(list, 1, 1)` returns a different array from `list` (also asserted in the code above).

### Solution 26: Remove Without Mutating

```js
const assert = require('node:assert/strict');

function withoutIndex(list, index) {
  return [...list.slice(0, index), ...list.slice(index + 1)];
}

const list = [10, 20, 30];
assert.deepEqual(withoutIndex(list, 1), [10, 30]);
assert.deepEqual(list, [10, 20, 30]); // the original keeps every item
assert.deepEqual(withoutIndex([5], 0), []); // edge case: removing the only item
assert.deepEqual(withoutIndex(list, 0), [20, 30]); // additional test: the first item
assert.deepEqual(withoutIndex(list, 2), [10, 20]); // the last item
console.log('Solution 26: all tests passed');
```

**Approach:** `slice(0, index)` returns the items before the position and `slice(index + 1)` returns those after it. Both are new arrays and neither changes `list`. Spreading them side by side into a new array literal joins them, and the item at `index` is never copied.

**Dry run (call `withoutIndex([10, 20, 30], 1)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `list.slice(0, 1)` | `[10]` |
| 2 | `list.slice(2)` | `[30]` |
| 3 | `[...[10], ...[30]]` | `[10, 30]` |
| 4 | the original `list` | `[10, 20, 30]` (unchanged) |

**Time complexity:** O(n), where n is the length of `list`: each item is copied at most once (and twice for the two temporary slices).

**Space complexity:** O(n) for the returned array (plus temporary slices of total size n).

**Edge cases:** Removing the first item makes the first slice empty; removing the last makes the second slice empty. A single-item list gives `[]`.

**Additional test:** `withoutIndex(list, 0)` returns `[20, 30]` (also asserted in the code above).

### Solution 27: The map That Mutates

```js
const assert = require('node:assert/strict');

function withPriceDoubled(items) {
  return items.map((item) => ({ ...item, price: item.price * 2 }));
}

const items = [{ name: 'pen', price: 2 }, { name: 'ink', price: 5 }];
const doubled = withPriceDoubled(items);
assert.deepEqual(doubled, [{ name: 'pen', price: 4 }, { name: 'ink', price: 10 }]);
assert.deepEqual(items, [{ name: 'pen', price: 2 }, { name: 'ink', price: 5 }]); // originals untouched
assert.notEqual(doubled[0], items[0]); // additional test: new objects, not the same ones
assert.deepEqual(withPriceDoubled([]), []); // edge case: no items
console.log('Solution 27: all tests passed');
```

**Approach:** `map` gives the callback the very objects stored in `items`. The fixed callback does not write to `item`; it builds a new object by spreading the old lines and writing a doubled `price` after them. The parentheses around the curly braces tell JavaScript that `{ ... }` here is an object, not a function body.

**Dry run (call `withPriceDoubled(items)`):**

| Step | `item` | Callback result | Original object after |
|---|---|---|---|
| 1 | `@1 { pen, 2 }` | new `@3 { pen, 4 }` | `@1` still `price: 2` |
| 2 | `@2 { ink, 5 }` | new `@4 { ink, 10 }` | `@2` still `price: 5` |
| 3 | `map` collects `@3`, `@4` into a new array | | |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(n) for the new array and the n new objects.

**Edge cases:** An empty list returns `[]`. If an item had nested objects, they would still be shared (spread is shallow).

**Additional test:** `doubled[0]` is a different object from `items[0]` (also asserted in the code above).

### Solution 28: Includes Fails on Arrays

```js
const assert = require('node:assert/strict');

function containsPoint(points, target) {
  for (const point of points) {
    if (point[0] === target[0] && point[1] === target[1]) {
      return true;
    }
  }
  return false;
}

assert.equal(containsPoint([[1, 2], [3, 4]], [3, 4]), true);
assert.equal(containsPoint([[1, 2]], [2, 1]), false);
assert.equal(containsPoint([], [0, 0]), false); // edge case: no points
assert.equal([[1, 2], [3, 4]].includes([3, 4]), false); // additional test: includes compares identity
assert.equal(containsPoint([[0, 0]], [0, 0]), true); // zeros are real values
console.log('Solution 28: all tests passed');
```

**Approach:** Each point is an array, so the only reliable comparison is by contents: match the first number and the second number. The loop returns `true` on the first match and `false` only after every point has failed. The assertion on `includes` documents why the built-in cannot be used here.

**Dry run (call `containsPoint([[1, 2], [3, 4]], [3, 4])`):**

| Step | `point` | `point[0] === 3` | `point[1] === 4` | Action |
|---|---|---|---|---|
| 1 | `[1, 2]` | false | (not checked) | next point |
| 2 | `[3, 4]` | true | true | `return true` |

**Time complexity:** O(p), where p is the number of points, in the worst case; each check is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `false`. The pair `[2, 1]` does not match `[1, 2]`, because order matters.

**Additional test:** `[[1, 2], [3, 4]].includes([3, 4])` is `false` (also asserted in the code above).

### Solution 29: Snapshots Over Time

```js
const assert = require('node:assert/strict');

function counterSnapshots(steps) {
  const counter = { value: 0 };
  const snapshots = [];
  for (let step = 1; step <= steps; step += 1) {
    counter.value = counter.value + 1;
    snapshots.push({ ...counter });
  }
  return snapshots;
}

assert.deepEqual(counterSnapshots(3), [{ value: 1 }, { value: 2 }, { value: 3 }]);
assert.deepEqual(counterSnapshots(0), []); // edge case: no steps
const history = counterSnapshots(2);
history[0].value = 99; // additional test: editing one snapshot leaves the others alone
assert.deepEqual(history, [{ value: 99 }, { value: 2 }]);
assert.notEqual(history[0], history[1]);
console.log('Solution 29: all tests passed');
```

**Approach:** The counter is one object that keeps changing. Pushing it would store its arrow again and again, so all entries would display the final state. `{ ...counter }` makes a new object each time, a frozen picture of the counter at that step. Plain numbers inside make a shallow copy sufficient.

**Dry run (call `counterSnapshots(3)`):**

| Step | `counter.value` | Pushed | `snapshots` |
|---|---|---|---|
| start | 0 | | `[]` |
| 1 | 1 | `{ value: 1 }` (new `@2`) | `[{ value: 1 }]` |
| 2 | 2 | `{ value: 2 }` (new `@3`) | `[{ value: 1 }, { value: 2 }]` |
| 3 | 3 | `{ value: 3 }` (new `@4`) | `[{ value: 1 }, { value: 2 }, { value: 3 }]` |

**Time complexity:** O(s), where s is `steps`: one copy of a one-line object per step.

**Space complexity:** O(s) for the snapshots.

**Edge cases:** Zero steps return `[]`. If the counter held nested objects, they would still be shared by each snapshot, so a deeper copy would be needed.

**Additional test:** editing `history[0]` leaves `history[1]` as `{ value: 2 }` (also asserted in the code above).

### Solution 30: Copy on the Way In

```js
const assert = require('node:assert/strict');

function createRoster(teams) {
  return { teams: structuredClone(teams), teamCount: teams.length };
}

const teams = [{ name: 'Red', members: ['Ana'] }];
const roster = createRoster(teams);
teams[0].members.push('Bo');
assert.deepEqual(roster.teams[0].members, ['Ana']); // the roster did not see the push
assert.equal(roster.teamCount, 1);
roster.teams[0].name = 'Blue';
assert.equal(teams[0].name, 'Red'); // additional test: the roster cannot reach the caller's data either
assert.deepEqual(createRoster([]), { teams: [], teamCount: 0 }); // edge case: no teams
assert.notEqual(roster.teams[0], teams[0]);
console.log('Solution 30: all tests passed');
```

**Approach:** The roster must own its data. A shallow copy such as `[...teams]` would give a new outer array but the same team objects and member arrays. `structuredClone` copies every level, so no object or array is shared with the caller. The count is read from the input and is a plain number.

**Dry run (call `createRoster(teams)`):**

| Step | What happens | Caller's team (`@1`) | Caller's members (`@2`) | Roster's team (`@3`) | Roster's members (`@4`) |
|---|---|---|---|---|---|
| 1 | call | `{ Red }` | `['Ana']` | | |
| 2 | `structuredClone(teams)` copies both levels | `{ Red }` | `['Ana']` | `{ Red }` | `['Ana']` |
| 3 | the caller pushes `'Bo'` | `{ Red }` | `['Ana', 'Bo']` | `{ Red }` | `['Ana']` |

**Time complexity:** O(m), where m is the total number of teams and members, because every item is copied once.

**Space complexity:** O(m) for the copy.

**Edge cases:** An empty array gives an empty roster with count 0. Functions inside the data would make `structuredClone` throw, but teams here are plain data.

**Additional test:** renaming a team in the roster leaves the caller's team named `'Red'` (also asserted in the code above).

### Solution 31: Freeze All the Way Down

```js
'use strict';
const assert = require('node:assert/strict');

function deepFreeze(value) {
  if (typeof value !== 'object' || value === null) {
    return value; // numbers, strings, booleans, undefined, null: nothing to freeze
  }
  Object.freeze(value);
  for (const key of Object.keys(value)) {
    deepFreeze(value[key]);
  }
  return value;
}

const config = deepFreeze({ mode: 'fast', tags: ['a'], limits: { max: 3 } });
assert.equal(Object.isFrozen(config), true);
assert.equal(Object.isFrozen(config.tags), true);
assert.equal(Object.isFrozen(config.limits), true);
assert.throws(() => config.tags.push('b'), TypeError); // the inner array is locked now
assert.throws(() => {
  config.limits.max = 9;
}, TypeError);
assert.equal(deepFreeze(5), 5); // edge case: a primitive comes back unchanged
assert.equal(deepFreeze(null), null);
const grid = deepFreeze([[1], [2]]); // additional test: arrays of arrays
assert.equal(Object.isFrozen(grid[1]), true);
console.log('Solution 31: all tests passed');
```

**Approach:** `Object.freeze` locks one level, so the function freezes the container and then calls itself on every value it holds. The values that are objects get frozen and descended into; the values that are primitives return immediately, which is the base case that ends the recursion. The file starts with `'use strict';` so that writes to frozen data throw and the tests can see them.

**Dry run (call `deepFreeze({ tags: ['a'], limits: { max: 3 } })`):**

| Step | Call | Action |
|---|---|---|
| 1 | `deepFreeze(root)` | root is an object, so `Object.freeze(root)` |
| 2 | `deepFreeze(root.tags)` | the array is frozen |
| 3 | `deepFreeze('a')` | a string, returned at once |
| 4 | `deepFreeze(root.limits)` | the object is frozen |
| 5 | `deepFreeze(3)` | a number, returned at once |
| 6 | back in step 1 | returns `root`, now frozen at all three levels |

**Time complexity:** O(m), where m is the total number of values (items and lines) in the structure: each is visited once.

**Space complexity:** O(d) auxiliary for the call stack, where d is the nesting depth.

**Edge cases:** `null` has type `'object'`, so it needs its own check. A circular structure would recurse forever (the problem rules it out; Problem 42 handles cycles).

**Additional test:** `deepFreeze([[1], [2]])` freezes the inner arrays (also asserted in the code above).

### Solution 32: Update a Nested Field

```js
const assert = require('node:assert/strict');

function moveToCity(person, city) {
  return { ...person, address: { ...person.address, city } };
}

const person = { name: 'Ana', address: { street: '1 Elm', city: 'Leeds' }, hobbies: ['chess'] };
const moved = moveToCity(person, 'York');
assert.deepEqual(moved, { name: 'Ana', address: { street: '1 Elm', city: 'York' }, hobbies: ['chess'] });
assert.equal(person.address.city, 'Leeds'); // the original address is untouched
assert.notEqual(moved, person);
assert.notEqual(moved.address, person.address); // the path was copied
assert.equal(moved.hobbies, person.hobbies); // additional test: the unchanged branch is shared
const again = moveToCity(moved, 'York'); // edge case: moving to the same city
assert.deepEqual(again, moved);
console.log('Solution 32: all tests passed');
```

**Approach:** Only two objects are on the path from the person to the city: the person and the address. Each gets a new copy with one line replaced, using an inner spread for the address and an outer spread for the person. Everything off the path (`name`, `street`, `hobbies`) is simply reused, and since nothing ever changes the original, sharing it is safe.

**Dry run (call `moveToCity(person, 'York')`):**

| Step | What happens | Person `@1` | Address `@2` | New person `@3` | New address `@4` |
|---|---|---|---|---|---|
| 1 | start | `address -> @2` | city `Leeds` | | |
| 2 | `{ ...person.address, city }` | `address -> @2` | city `Leeds` | | city `York` |
| 3 | `{ ...person, address: ... }` | `address -> @2` | city `Leeds` | `address -> @4`, `hobbies -> @5` | city `York` |

**Time complexity:** O(k), where k is the number of lines in the person plus the address: only those two objects are copied, not the hobbies.

**Space complexity:** O(k) for the two new objects.

**Edge cases:** Moving to the same city still returns new objects. If the address were missing, spreading `undefined` would produce an address with only the `city` line.

**Additional test:** `moved.hobbies` is the same array as `person.hobbies` (also asserted in the code above).

### Solution 33: Copy Only the Row That Changes

```js
const assert = require('node:assert/strict');

function withCellSet(grid, row, col, value) {
  const newRow = [...grid[row]];
  newRow[col] = value;
  const result = [...grid];
  result[row] = newRow;
  return result;
}

const grid = [[1, 2], [3, 4], [5, 6]];
const updated = withCellSet(grid, 1, 0, 9);
assert.deepEqual(updated, [[1, 2], [9, 4], [5, 6]]);
assert.deepEqual(grid, [[1, 2], [3, 4], [5, 6]]); // the original is untouched
assert.equal(updated[0], grid[0]); // unchanged rows are shared
assert.equal(updated[2], grid[2]);
assert.notEqual(updated[1], grid[1]); // additional test: the changed row is a new array
const single = withCellSet([[0]], 0, 0, 7); // edge case: a one-cell grid
assert.deepEqual(single, [[7]]);
console.log('Solution 33: all tests passed');
```

**Approach:** The change touches one row, so only that row needs a new array. The function copies the row, edits the copy, copies the outer array (a list of arrows), and swaps the new row's arrow into place. The other rows keep the original arrows, which is safe as long as nobody mutates them. This costs O(rows + columns) instead of copying every cell.

**Dry run (call `withCellSet(grid, 1, 0, 9)`):**

| Step | Line | `newRow` | `result` | Grid `grid` |
|---|---|---|---|---|
| 1 | `const newRow = [...grid[1]];` | `@4 [3, 4]` | (none) | `[@1, @2, @3]` |
| 2 | `newRow[0] = 9;` | `@4 [9, 4]` | (none) | `[@1, @2, @3]` |
| 3 | `const result = [...grid];` | `@4 [9, 4]` | `[@1, @2, @3]` | `[@1, @2, @3]` |
| 4 | `result[1] = newRow;` | `@4 [9, 4]` | `[@1, @4, @3]` | `[@1, @2, @3]` |

**Time complexity:** O(r + c), where r is the number of rows and c the length of the changed row.

**Space complexity:** O(r + c) for the new outer array and the new row.

**Edge cases:** A one-cell grid works. If cells were objects, changing a cell's inner state would need yet another copy.

**Additional test:** `updated[1]` is a different array from `grid[1]` (also asserted in the code above).

### Solution 34: Lights Out Move

```js
const assert = require('node:assert/strict');

function pressLight(grid, row, col) {
  const next = grid.map((line) => [...line]);
  const offsets = [[0, 0], [-1, 0], [1, 0], [0, -1], [0, 1]];
  for (const [rowStep, colStep] of offsets) {
    const r = row + rowStep;
    const c = col + colStep;
    if (r >= 0 && r < next.length && c >= 0 && c < next[r].length) {
      next[r][c] = 1 - next[r][c];
    }
  }
  return next;
}

const blank = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
assert.deepEqual(pressLight(blank, 1, 1), [[0, 1, 0], [1, 1, 1], [0, 1, 0]]);
assert.deepEqual(blank, [[0, 0, 0], [0, 0, 0], [0, 0, 0]]); // the input is untouched
assert.deepEqual(pressLight([[0, 0], [0, 0]], 0, 0), [[1, 1], [1, 0]]); // edge case: a corner has fewer neighbours
const once = pressLight(blank, 0, 1);
assert.deepEqual(pressLight(once, 0, 1), blank); // additional test: pressing twice undoes the press
console.log('Solution 34: all tests passed');
```

**Approach:** The function copies every row (the cells are numbers, so a row copy is deep enough), then flips cells in the copy only. The five offsets cover the pressed cell and its four neighbours. A bounds check skips any position outside the grid, and `1 - value` turns `1` into `0` and `0` into `1`. Because the input is never written to, a solver can keep old grids and undo moves.

**Dry run (call `pressLight([[0, 0], [0, 0]], 0, 0)`):**

| Step | Offset | `(r, c)` | Inside? | `next` after |
|---|---|---|---|---|
| 1 | `[0, 0]` | (0, 0) | yes, flip | `[[1, 0], [0, 0]]` |
| 2 | `[-1, 0]` | (-1, 0) | no | `[[1, 0], [0, 0]]` |
| 3 | `[1, 0]` | (1, 0) | yes, flip | `[[1, 0], [1, 0]]` |
| 4 | `[0, -1]` | (0, -1) | no | `[[1, 0], [1, 0]]` |
| 5 | `[0, 1]` | (0, 1) | yes, flip | `[[1, 1], [1, 0]]` |

**Time complexity:** O(r * c), where r and c are the grid's rows and columns, because of the row copies; the five flips are O(1).

**Space complexity:** O(r * c) for the new grid.

**Edge cases:** Corners and edges have fewer than four neighbours. Pressing the same light twice restores the original grid.

**Additional test:** pressing the same light twice returns a grid equal to `blank` (also asserted in the code above).

### Solution 35: Did It Mutate My Input?

```js
const assert = require('node:assert/strict');

function leavesInputAlone(fn, input) {
  const before = JSON.stringify(input);
  fn(input);
  const after = JSON.stringify(input);
  return before === after;
}

assert.equal(leavesInputAlone((list) => list.slice().sort(), [3, 1, 2]), true);
assert.equal(leavesInputAlone((list) => list.sort(), [3, 1, 2]), false);
assert.equal(leavesInputAlone((list) => list.sort(), [1, 2, 3]), true); // a change that leaves the contents equal is invisible
assert.equal(leavesInputAlone((card) => card.tags.push('x'), { tags: [] }), false); // additional test: a nested change
assert.equal(leavesInputAlone((list) => { list = []; }, [1, 2]), true); // edge case: reassigning the parameter is harmless
console.log('Solution 35: all tests passed');
```

**Approach:** `JSON.stringify` writes the whole contents of plain data as one piece of text, so two snapshots can be compared with `===` even though the data is nested. The snapshot is taken **before** the call, because after the call the old contents are gone. Anything `fn` returns is ignored: the question is only whether the input changed.

**Dry run (the second example, sorting in place):**

| Step | What happens | Input `@1` | `before` | `after` |
|---|---|---|---|---|
| 1 | `before = JSON.stringify(input)` | `[3, 1, 2]` | `'[3,1,2]'` | (none) |
| 2 | `fn(input)` sorts the array in place | `[1, 2, 3]` | `'[3,1,2]'` | (none) |
| 3 | `after = JSON.stringify(input)` | `[1, 2, 3]` | `'[3,1,2]'` | `'[1,2,3]'` |
| 4 | `before === after` is false | `[1, 2, 3]` | | returns `false` |

**Time complexity:** O(m), where m is the size of the input, because the data is turned into text twice (plus whatever `fn` does).

**Space complexity:** O(m) for the two snapshot strings.

**Edge cases:** Mutations that leave the contents identical are not detected, and `JSON.stringify` drops functions and `undefined` values, so it suits plain data only. Reassigning the parameter inside `fn` never changes the caller's data.

**Additional test:** a function that pushes onto a nested array is reported as mutating (also asserted in the code above).

### Solution 36: What the JSON Copy Loses

```js
const assert = require('node:assert/strict');

function keysLostByJsonCopy(data) {
  const copy = JSON.parse(JSON.stringify(data));
  const lost = [];
  for (const key of Object.keys(data)) {
    if (!Object.hasOwn(copy, key) || copy[key] !== data[key]) {
      lost.push(key);
    }
  }
  return lost;
}

assert.deepEqual(keysLostByJsonCopy({ a: 1, b: undefined, c: 'x' }), ['b']);
assert.deepEqual(keysLostByJsonCopy({ n: NaN, f: () => 1, ok: true }), ['n', 'f']);
assert.deepEqual(keysLostByJsonCopy({}), []); // edge case: nothing to lose
assert.deepEqual(keysLostByJsonCopy({ big: Infinity, none: null, zero: 0 }), ['big']); // additional test: Infinity becomes null
console.log('Solution 36: all tests passed');
```

**Approach:** The function does the round trip and compares. `JSON.stringify` leaves out lines whose value is `undefined` or a function, so `Object.hasOwn` finds the line missing from the copy. It writes `NaN` and `Infinity` as `null`, so the line exists but `null !== NaN`. Numbers, strings, booleans and `null` come back identical and are not reported.

**Dry run (the second example):**

| Step | `key` | In copy? | `copy[key]` vs `data[key]` | Lost? |
|---|---|---|---|---|
| 1 | `'n'` | yes | `null` vs `NaN` | yes, `['n']` |
| 2 | `'f'` | no (functions are dropped) | | yes, `['n', 'f']` |
| 3 | `'ok'` | yes | `true` vs `true` | no |

**Time complexity:** O(k), where k is the number of keys.

**Space complexity:** O(k) for the copy and the list of lost keys.

**Edge cases:** An empty object loses nothing. `null` survives, since JSON has `null`. Nested dates, sets and `undefined` inside arrays would be lost in other ways; `structuredClone` handles dates and sets but still rejects functions.

**Additional test:** `Infinity` is reported while `null` and `0` are not (also asserted in the code above).

### Solution 37: Hand-Made Deep Copy

```js
const assert = require('node:assert/strict');

function deepCopy(value) {
  if (typeof value !== 'object' || value === null) {
    return value;
  }
  if (Array.isArray(value)) {
    const copy = [];
    for (const item of value) {
      copy.push(deepCopy(item));
    }
    return copy;
  }
  const copy = {};
  for (const key of Object.keys(value)) {
    copy[key] = deepCopy(value[key]);
  }
  return copy;
}

assert.equal(deepCopy(5), 5);
assert.equal(deepCopy(null), null);
const data = { a: [1, { b: 2 }], c: 'x' };
const copy = deepCopy(data);
assert.deepEqual(copy, data);
assert.notEqual(copy.a, data.a);
assert.notEqual(copy.a[1], data.a[1]); // nothing is shared, at any depth
copy.a[1].b = 99;
assert.equal(data.a[1].b, 2); // additional test: editing the copy leaves the original alone
assert.equal(Array.isArray(copy.a), true); // arrays stay arrays
assert.deepEqual(deepCopy([]), []); // edge case: empty containers
assert.deepEqual(deepCopy({}), {});
console.log('Solution 37: all tests passed');
```

**Approach:** Three cases cover all plain data. A primitive (or `null`) is returned as it is, because it cannot be shared in a harmful way; this is the base case. An array becomes a new array whose items are deep copies. Any other object becomes a new object whose values are deep copies under the same keys. The recursion stops at the primitives at the bottom.

**Dry run (call `deepCopy({ a: [1, { b: 2 }] })`):**

| Step | Call | Case | Builds |
|---|---|---|---|
| 1 | `deepCopy(root)` | object | new object `@2`, loops over the key `a` |
| 2 | `deepCopy(root.a)` | array | new array `@3`, loops over `1` and `{ b: 2 }` |
| 3 | `deepCopy(1)` | primitive | returns 1 |
| 4 | `deepCopy({ b: 2 })` | object | new object `@4`, loops over key `b` |
| 5 | `deepCopy(2)` | primitive | returns 2, so `@4` is `{ b: 2 }` |
| 6 | unwinding | | `@3` is `[1, @4]`, `@2` is `{ a: @3 }`, returned |

**Time complexity:** O(m), where m is the number of values in the structure: each is visited once.

**Space complexity:** O(m) for the copy, plus O(d) call-stack depth for nesting depth d.

**Edge cases:** Empty arrays and objects become new empty ones. `null` must be checked before the `typeof` test treats it as an object. Functions, dates and cycles are outside this version's rules (Problem 42 adds cycles).

**Additional test:** after `copy.a[1].b = 99`, `data.a[1].b` is still `2` (also asserted in the code above).

### Solution 38: Prefix Snapshots

```js
const assert = require('node:assert/strict');

function allPrefixes(list) {
  const working = [];
  const prefixes = [];
  for (const item of list) {
    working.push(item);
    prefixes.push([...working]); // a copy, not the working array itself
  }
  return prefixes;
}

assert.deepEqual(allPrefixes([1, 2, 3]), [[1], [1, 2], [1, 2, 3]]);
assert.deepEqual(allPrefixes([]), []); // edge case: no prefixes
assert.deepEqual(allPrefixes(['a']), [['a']]);
const prefixes = allPrefixes([1, 2, 3]);
prefixes[0].push(99); // additional test: the saved arrays are independent
assert.deepEqual(prefixes[1], [1, 2]);
assert.equal(new Set(prefixes).size, 3);
console.log('Solution 38: all tests passed');
```

**Approach:** One working array grows by one item per pass. If the function pushed `working` itself, the result would hold one array three times, all showing the final contents. Pushing `[...working]` stores a frozen picture of the working array at that moment. The input `list` is only read.

**Dry run (call `allPrefixes([1, 2, 3])`):**

| Step | `item` | `working` (`@1`) | Saved copy | `prefixes` |
|---|---|---|---|---|
| 1 | 1 | `[1]` | `@2 [1]` | `[@2]` |
| 2 | 2 | `[1, 2]` | `@3 [1, 2]` | `[@2, @3]` |
| 3 | 3 | `[1, 2, 3]` | `@4 [1, 2, 3]` | `[@2, @3, @4]` |

**Time complexity:** O(n squared), where n is the length of `list`: the copies have lengths 1, 2, ..., n, which add up to about n squared over 2 items.

**Space complexity:** O(n squared) for the output (the output itself holds that many items); auxiliary space beyond the output is O(n) for the working array.

**Edge cases:** An empty list gives `[]`. The same copy-on-save rule applies to every result list in search and backtracking code.

**Additional test:** pushing onto `prefixes[0]` leaves `prefixes[1]` as `[1, 2]` (also asserted in the code above).

### Solution 39: Which Keys Changed?

```js
const assert = require('node:assert/strict');

function changedKeys(before, after) {
  const changed = [];
  for (const key of Object.keys(before)) {
    if (!Object.hasOwn(after, key) || before[key] !== after[key]) {
      changed.push(key);
    }
  }
  for (const key of Object.keys(after)) {
    if (!Object.hasOwn(before, key)) {
      changed.push(key);
    }
  }
  return changed;
}

const list = [1];
assert.deepEqual(changedKeys({ count: 1, list }, { count: 2, list }), ['count']);
assert.deepEqual(changedKeys({ list: [1] }, { list: [1] }), ['list']); // equal contents, different arrays
assert.deepEqual(changedKeys({ a: 1 }, { a: 1, b: 2 }), ['b']);
assert.deepEqual(changedKeys({ a: 1 }, {}), ['a']); // edge case: a key that disappeared
const person = { name: 'Ana', address: { city: 'Leeds' }, hobbies: ['chess'] };
const moved = { ...person, address: { ...person.address, city: 'York' } };
assert.deepEqual(changedKeys(person, moved), ['address']); // additional test: a path-copy update touches one key
console.log('Solution 39: all tests passed');
```

**Approach:** Strict equality on each line gives a shallow check that never looks inside nested values. The first loop reports keys of `before` that are missing from `after` or hold a different value; the second reports keys that exist only in `after`. When updates copy only what they change (as in Problem 32), untouched branches keep their identity, so the check reports exactly the branches that were replaced.

**Dry run (call `changedKeys({ count: 1, list }, { count: 2, list })`):**

| Step | `key` | In `after`? | `before[key] === after[key]` | `changed` |
|---|---|---|---|---|
| 1 | `'count'` | yes | `1 === 2`, false | `['count']` |
| 2 | `'list'` | yes | same arrow `@1`, true | `['count']` |
| 3 | second loop: `'count'`, `'list'` | both exist in `before` | | `['count']` |

**Time complexity:** O(k), where k is the number of keys across both objects.

**Space complexity:** O(k) for the list of changed keys.

**Edge cases:** Equal-looking but separate nested arrays are reported as changed, which is the price of a check that does not look inside. A key present only in `before` is reported by the first loop.

**Additional test:** a path-copy update that replaces only `address` reports `['address']` (also asserted in the code above).

### Solution 40: Copy Once, Mutate the Copy

```js
const assert = require('node:assert/strict');

function incrementIndexes(list, indexes) {
  let current = list;
  for (const index of indexes) {
    current = [...current]; // a whole new array on every pass
    current[index] = current[index] + 1;
  }
  return current === list ? [...list] : current;
}

const list = [0, 0, 0];
assert.deepEqual(incrementIndexes(list, [0, 2, 2]), [1, 0, 2]);
assert.deepEqual(list, [0, 0, 0]); // the original is untouched
const untouched = incrementIndexes([5], []); // edge case: nothing to increment
assert.deepEqual(untouched, [5]);
assert.notEqual(untouched, list);
console.log('Solution 40: all tests passed');
```

**Approach (straightforward):** Treat every increment as its own pure step: copy the array, change the copy, and carry it forward. It is correct and never touches `list`, but each of the `k` indexes copies all `n` items, so the work is about `n * k`. The last line makes sure an empty `indexes` still returns a new array.

**Dry run (call `incrementIndexes([0, 0, 0], [0, 2, 2])`):**

| Step | `index` | New array made | `current` after |
|---|---|---|---|
| start | | | `list` itself, `@1 [0, 0, 0]` |
| 1 | 0 | `@2` | `[1, 0, 0]` |
| 2 | 2 | `@3` | `[1, 0, 1]` |
| 3 | 2 | `@4` | `[1, 0, 2]` |

**Time complexity:** O(n * k), where n is the length of `list` and k the length of `indexes`.

**Space complexity:** O(n) for the result, plus garbage arrays of size n created on each pass (only one is alive at a time).

**Edge cases:** Empty `indexes` returns a copy. Repeated indexes accumulate, because each pass starts from the latest array.

**Additional test:** `incrementIndexes([5], [])` returns a new array equal to `[5]` (also asserted in the code above).

#### Improved approach: copy once

```js
const assert = require('node:assert/strict');

function incrementIndexes(list, indexes) {
  const copy = [...list]; // the only copy
  for (const index of indexes) {
    copy[index] = copy[index] + 1; // nobody else can see the copy yet, so changing it is safe
  }
  return copy;
}

const list = [0, 0, 0];
assert.deepEqual(incrementIndexes(list, [0, 2, 2]), [1, 0, 2]);
assert.deepEqual(list, [0, 0, 0]);
assert.notEqual(incrementIndexes(list, []), list);
console.log('Solution 40 (copy once): all tests passed');
```

**Trade-offs:** A copy is private until it is returned, so changing it in place is as safe as making more copies, and it is much cheaper. The time falls to O(n + k) and the extra space to O(n) for the single copy. Keep the "new array per step" style only when every intermediate version must be kept.

### Solution 41: Deep Equality by Hand

```js
const assert = require('node:assert/strict');

function isDeepEqual(a, b) {
  if (a === b) {
    return true;
  }
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) {
    return false;
  }
  if (Array.isArray(a) !== Array.isArray(b)) {
    return false;
  }
  const keysOfA = Object.keys(a);
  if (keysOfA.length !== Object.keys(b).length) {
    return false;
  }
  for (const key of keysOfA) {
    if (!Object.hasOwn(b, key) || !isDeepEqual(a[key], b[key])) {
      return false;
    }
  }
  return true;
}

assert.equal(isDeepEqual({ a: [1, { b: 2 }] }, { a: [1, { b: 2 }] }), true);
assert.equal(isDeepEqual({ a: 1, b: 2 }, { b: 2, a: 1 }), true); // key order does not matter
assert.equal(isDeepEqual([], {}), false); // an array is not a plain object
assert.equal(isDeepEqual({ a: 1 }, { a: 1, b: 2 }), false);
assert.equal(isDeepEqual(null, {}), false); // edge case: null versus an empty object
assert.equal(isDeepEqual([1, [2, 3]], [1, [2, 4]]), false); // additional test: a difference two levels down
assert.equal(isDeepEqual('a', 'a'), true);
console.log('Solution 41: all tests passed');
```

**Approach:** The first check settles identical values and equal primitives at once. Everything else that is not an object on both sides, or involves `null`, is unequal. For two containers, mismatched kinds (one array, one object) are unequal, and so are different numbers of keys. Then every key of `a` must exist in `b` with a deeply equal value, which is the same question asked one level down. An array's keys are its indexes, so the same code compares arrays.

**Dry run (call `isDeepEqual([1, [2, 3]], [1, [2, 4]])`):**

| Step | Call | Check | Result |
|---|---|---|---|
| 1 | `isDeepEqual(A, B)` | different arrays, both arrays, 2 keys each | go through the keys `'0'`, `'1'` |
| 2 | `isDeepEqual(1, 1)` | `a === b` | true |
| 3 | `isDeepEqual([2, 3], [2, 4])` | both arrays, 2 keys each | go through the keys |
| 4 | `isDeepEqual(2, 2)` | `a === b` | true |
| 5 | `isDeepEqual(3, 4)` | not equal, not objects | false, so every level above returns false |

**Time complexity:** O(m), where m is the number of values in the smaller structure: each pair is compared at most once.

**Space complexity:** O(d) auxiliary for the call stack, where d is the nesting depth.

**Edge cases:** `null` needs its own check because `typeof null` is `'object'`. Keys in a different order are still equal. `NaN` would never be equal to itself under `===`, which is why the constraints rule it out.

**Additional test:** a difference at the second level, `4` instead of `3`, makes the whole comparison `false` (also asserted in the code above).

### Solution 42: Copy That Keeps the Shape

```js
const assert = require('node:assert/strict');

function cloneKeepingShape(value, seen = new Map()) {
  if (typeof value !== 'object' || value === null) {
    return value;
  }
  if (seen.has(value)) {
    return seen.get(value); // already copied: reuse that copy
  }
  const copy = Array.isArray(value) ? [] : {};
  seen.set(value, copy); // record the copy BEFORE filling it, so a cycle can find it
  for (const key of Object.keys(value)) {
    copy[key] = cloneKeepingShape(value[key], seen);
  }
  return copy;
}

const shared = [1];
const data = { a: shared, b: shared };
const copy = cloneKeepingShape(data);
assert.equal(copy.a, copy.b); // the sharing is kept
assert.notEqual(copy.a, shared); // but it is a new array
const loop = { name: 'x' };
loop.self = loop;
const loopCopy = cloneKeepingShape(loop);
assert.equal(loopCopy.self, loopCopy); // the cycle is kept
assert.notEqual(loopCopy, loop);
assert.equal(loopCopy.name, 'x');
const ring = [1];
ring.push(ring); // additional test: an array that contains itself
const ringCopy = cloneKeepingShape(ring);
assert.equal(ringCopy[1], ringCopy);
assert.equal(cloneKeepingShape(7), 7); // edge case: a primitive
console.log('Solution 42: all tests passed');
```

**Approach:** The map `seen` remembers every original container together with its copy. Before copying a container the function asks the map: if it is there, the stored copy is returned, which keeps shared parts shared. Otherwise a new empty container is created and **stored first**, then filled. Storing it first matters for cycles: when the recursion reaches the same original again, it finds the half-built copy instead of starting over forever.

**Dry run (call `cloneKeepingShape(loop)` with `loop.self === loop`):**

| Step | Call | `seen` | Action |
|---|---|---|---|
| 1 | `clone(loop)` | empty | not seen; create `copy = {}` (`@2`) |
| 2 | | `{ loop -> @2 }` | store before filling |
| 3 | key `name` | | `copy.name = 'x'` |
| 4 | key `self`: `clone(loop)` | `{ loop -> @2 }` | already seen, return `@2` |
| 5 | | | `copy.self = @2`; return `@2` |

**Time complexity:** O(m), where m is the number of values in the structure: each container is copied once and each line is visited once.

**Space complexity:** O(m) for the copy and the map, plus O(d) for the call stack.

**Edge cases:** Primitives are returned unchanged. An array that contains itself works because the array is registered before its items are copied. Functions, dates and maps are outside this version.

**Additional test:** an array containing itself is copied with `ringCopy[1] === ringCopy` (also asserted in the code above).

### Solution 43: Set a Value at a Path

```js
const assert = require('node:assert/strict');

function setIn(object, path, value) {
  const key = path[0];
  const rest = path.slice(1);
  const copy = Array.isArray(object) ? [...object] : { ...object };
  copy[key] = rest.length === 0 ? value : setIn(object[key], rest, value);
  return copy;
}

const state = { user: { name: 'Ana', tags: ['a', 'b'] }, theme: 'dark' };
const renamed = setIn(state, ['user', 'name'], 'Bo');
assert.deepEqual(renamed, { user: { name: 'Bo', tags: ['a', 'b'] }, theme: 'dark' });
assert.equal(state.user.name, 'Ana'); // the original is untouched
assert.equal(renamed.user.tags, state.user.tags); // an untouched branch is shared
const retagged = setIn(state, ['user', 'tags', 1], 'z');
assert.deepEqual(retagged.user.tags, ['a', 'z']);
assert.equal(Array.isArray(retagged.user.tags), true); // arrays stay arrays
assert.deepEqual(state.user.tags, ['a', 'b']);
assert.deepEqual(setIn({}, ['x'], 1), { x: 1 }); // edge case: a path of one key on an empty object
assert.equal(setIn(state, ['theme'], 'light').user, state.user); // additional test: only the top is copied
console.log('Solution 43: all tests passed');
```

**Approach:** One step copies the current container (keeping its kind) and sets a single key in the copy. If that key was the last one, the new value goes in. Otherwise the child under that key is itself updated by the same function with the rest of the path, and the updated child goes in. Containers off the path are never touched, so they are shared with the original. This is the same idea as Problem 32, written for any depth.

**Dry run (call `setIn(state, ['user', 'tags', 1], 'z')`):**

| Step | Call | `key` | `rest` | Copy made | Stored |
|---|---|---|---|---|---|
| 1 | `setIn(state, ['user', 'tags', 1], 'z')` | `'user'` | `['tags', 1]` | new object `@2` | result of step 2 |
| 2 | `setIn(state.user, ['tags', 1], 'z')` | `'tags'` | `[1]` | new object `@3` | result of step 3 |
| 3 | `setIn(state.user.tags, [1], 'z')` | `1` | `[]` | new array `@4` | `'z'` at index 1 |
| 4 | unwinding | | | `@3.tags = @4`, `@2.user = @3` | `@2` returned |

**Time complexity:** O(d * k), where d is the length of the path and k the largest number of lines in a container on the path: each step copies one container.

**Space complexity:** O(d * k) for the copies, plus O(d) for the call stack.

**Edge cases:** A path of one key copies only the top container. The last key may be new, as with `['x']` on `{}`. A key in the middle of the path must already exist.

**Additional test:** setting `['theme']` leaves `user` shared with the original (also asserted in the code above).

### Solution 44: Game of Life Generation

```js
const assert = require('node:assert/strict');

function countLiveNeighbours(grid, row, col) {
  let count = 0;
  for (let rowStep = -1; rowStep <= 1; rowStep += 1) {
    for (let colStep = -1; colStep <= 1; colStep += 1) {
      if (rowStep === 0 && colStep === 0) {
        continue; // a cell is not its own neighbour
      }
      const r = row + rowStep;
      const c = col + colStep;
      if (r >= 0 && r < grid.length && c >= 0 && c < grid[r].length) {
        count += grid[r][c];
      }
    }
  }
  return count;
}

function nextGeneration(grid) {
  return grid.map((line, row) =>
    line.map((cell, col) => {
      const neighbours = countLiveNeighbours(grid, row, col); // always reads the OLD grid
      if (cell === 1) {
        return neighbours === 2 || neighbours === 3 ? 1 : 0;
      }
      return neighbours === 3 ? 1 : 0;
    })
  );
}

const bar = [[0, 0, 0], [1, 1, 1], [0, 0, 0]];
const upright = [[0, 1, 0], [0, 1, 0], [0, 1, 0]];
assert.deepEqual(nextGeneration(bar), upright);
assert.deepEqual(bar, [[0, 0, 0], [1, 1, 1], [0, 0, 0]]); // the input is untouched
assert.deepEqual(nextGeneration([[1, 1], [1, 1]]), [[1, 1], [1, 1]]); // a block stays
assert.deepEqual(nextGeneration([[0]]), [[0]]); // edge case: a single dead cell
assert.deepEqual(nextGeneration(nextGeneration(bar)), bar); // additional test: the bar flips back
console.log('Solution 44: all tests passed');
```

**Approach:** The new grid is built with `map`, which creates new rows and never writes into the old ones, so every neighbour count reads the generation that was handed in. That is the key: updating cells in place would make later cells see already-updated neighbours and give wrong answers. The helper counts the eight surrounding cells and ignores positions outside the grid.

**Dry run (call `nextGeneration(bar)`, some cells):**

| Cell `(row, col)` | Old value | Live neighbours | Rule | New value |
|---|---|---|---|---|
| (1, 1) | 1 | 2 | alive with 2 stays alive | 1 |
| (1, 0) | 1 | 1 | alive with 1 dies | 0 |
| (0, 1) | 0 | 3 | dead with exactly 3 is born | 1 |
| (0, 0) | 0 | 2 | dead with 2 stays dead | 0 |

**Time complexity:** O(r * c), where r and c are the grid's rows and columns: eight neighbour reads per cell is a constant.

**Space complexity:** O(r * c) for the new grid.

**Edge cases:** Cells at the border have fewer neighbours, which the bounds check handles. A one-cell grid stays dead. Applying the rule twice to the bar returns it to its start.

**Additional test:** two generations of the horizontal bar give the horizontal bar again (also asserted in the code above).

### Solution 45: Clone a Chain

```js
const assert = require('node:assert/strict');

function chainFromArray(values) {
  let head = null;
  for (let i = values.length - 1; i >= 0; i -= 1) {
    head = { value: values[i], next: head };
  }
  return head;
}

function chainToArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function cloneChain(head) {
  if (head === null) {
    return null;
  }
  const newHead = { value: head.value, next: null };
  let newLast = newHead;
  let current = head.next;
  while (current !== null) {
    const node = { value: current.value, next: null };
    newLast.next = node; // attach after the previous new node
    newLast = node;
    current = current.next;
  }
  return newHead;
}

const original = chainFromArray([1, 2, 3]);
const copy = cloneChain(original);
assert.deepEqual(chainToArray(copy), [1, 2, 3]);
assert.notEqual(copy, original);
assert.notEqual(copy.next, original.next); // no node is shared
copy.next.value = 99;
assert.deepEqual(chainToArray(original), [1, 2, 3]); // additional test: editing the copy leaves the original alone
assert.equal(cloneChain(null), null); // edge case: an empty chain
assert.deepEqual(chainToArray(cloneChain(chainFromArray([7]))), [7]);
console.log('Solution 45: all tests passed');
```

**Approach:** The loop visits each original node once. For each, it creates a new object holding the same value, attaches it after the copy's last node, and moves on. The copy's head is remembered so that it can be returned. No node of the original is ever stored in the copy, so the chains are completely separate. The original is only read.

**Dry run (the first example):**

| Step | `current` | New node | `newLast` after | Copy so far |
|---|---|---|---|---|
| 1 | (before the loop) | `@4 { 1, null }` is `newHead` | `@4` | `1` |
| 2 | node 2 | `@5 { 2, null }` attached to `@4` | `@5` | `1 -> 2` |
| 3 | node 3 | `@6 { 3, null }` attached to `@5` | `@6` | `1 -> 2 -> 3` |
| 4 | `null` | loop ends | | return `@4` |

**Time complexity:** O(n), where n is the number of nodes: one new node per old node.

**Space complexity:** O(n) for the new chain; O(1) auxiliary beyond it.

**Edge cases:** `null` returns `null`. A one-node chain returns one new node. If the values were arrays or objects, they would be shared (a shallow copy of each value).

**Additional test:** changing `copy.next.value` leaves the original chain as `[1, 2, 3]` (also asserted in the code above).

### Solution 46: Clone with Shortcuts

```js
const assert = require('node:assert/strict');

function shortcutChain(values, shortcutIndexes) {
  const nodes = values.map((value) => ({ value: value, next: null, shortcut: null }));
  for (let i = 0; i < nodes.length; i += 1) {
    if (i + 1 < nodes.length) {
      nodes[i].next = nodes[i + 1];
    }
    if (shortcutIndexes[i] !== null) {
      nodes[i].shortcut = nodes[shortcutIndexes[i]];
    }
  }
  return nodes.length === 0 ? null : nodes[0];
}

function cloneWithShortcuts(head) {
  if (head === null) {
    return null;
  }
  const copyOf = new Map(); // old node -> its new node
  for (let node = head; node !== null; node = node.next) {
    copyOf.set(node, { value: node.value, next: null, shortcut: null });
  }
  for (let node = head; node !== null; node = node.next) {
    const copy = copyOf.get(node);
    copy.next = node.next === null ? null : copyOf.get(node.next);
    copy.shortcut = node.shortcut === null ? null : copyOf.get(node.shortcut);
  }
  return copyOf.get(head);
}

// Test helper: list the nodes in order, and describe each shortcut by position.
function nodesOf(head) {
  const nodes = [];
  for (let node = head; node !== null; node = node.next) {
    nodes.push(node);
  }
  return nodes;
}

function shortcutPositions(head) {
  const nodes = nodesOf(head);
  return nodes.map((node) => (node.shortcut === null ? null : nodes.indexOf(node.shortcut)));
}

const original = shortcutChain([1, 2, 3], [2, null, 0]);
const copy = cloneWithShortcuts(original);
assert.deepEqual(nodesOf(copy).map((node) => node.value), [1, 2, 3]);
assert.deepEqual(shortcutPositions(copy), [2, null, 0]); // shortcuts point at the copied nodes
const originalNodes = new Set(nodesOf(original));
for (const node of nodesOf(copy)) {
  assert.equal(originalNodes.has(node), false); // no original node is reused
  assert.equal(node.shortcut === null || !originalNodes.has(node.shortcut), true);
}
assert.deepEqual(shortcutPositions(original), [2, null, 0]); // the original is untouched
assert.equal(cloneWithShortcuts(null), null); // edge case: an empty chain
const selfPointing = cloneWithShortcuts(shortcutChain([5], [0])); // additional test: a shortcut to itself
assert.equal(selfPointing.shortcut, selfPointing);
console.log('Solution 46: all tests passed');
```

**Approach:** The first pass visits every old node and stores a new node for it in the map, with empty arrows. After it, "the copy of any old node" is one lookup away, even for nodes that appear later in the chain. The second pass wires each copy's `next` and `shortcut` through the map, so every arrow in the copy points at a copy. A shortcut to the node itself becomes a shortcut to its own copy.

**Dry run (values `[1, 2, 3]`, shortcut positions `[2, null, 0]`):**

| Step | Old node | Action | `copyOf` entry or wiring |
|---|---|---|---|
| 1 | node 1 | pass 1: create `c1` | node 1 -> `c1` |
| 2 | node 2 | pass 1: create `c2` | node 2 -> `c2` |
| 3 | node 3 | pass 1: create `c3` | node 3 -> `c3` |
| 4 | node 1 | pass 2: wire | `c1.next = c2`, `c1.shortcut = c3` |
| 5 | node 2 | pass 2: wire | `c2.next = c3`, `c2.shortcut = null` |
| 6 | node 3 | pass 2: wire | `c3.next = null`, `c3.shortcut = c1`; return `c1` |

**Time complexity:** O(n), where n is the number of nodes: two passes with constant-time `Map` operations (on average).

**Space complexity:** O(n) for the new nodes and the map.

**Edge cases:** An empty chain returns `null`. A shortcut to the node itself, to an earlier node, or to a later node all work, because every copy exists before any wiring starts.

**Additional test:** a one-node chain whose shortcut points at itself gives a copy that points at itself (also asserted in the code above).

### Solution 47: Leaf Key Paths

```js
const assert = require('node:assert/strict');

function leafPaths(object) {
  const results = [];
  const path = [];

  function visit(current) {
    for (const key of Object.keys(current)) {
      path.push(key);
      const child = current[key];
      if (typeof child === 'object' && child !== null) {
        visit(child);
      } else {
        results.push([...path]); // a copy: the working path keeps changing
      }
      path.pop(); // undo the step before trying the next key
    }
  }

  visit(object);
  return results;
}

assert.deepEqual(leafPaths({ a: 1, b: { c: 2, d: { e: 3 } } }), [['a'], ['b', 'c'], ['b', 'd', 'e']]);
assert.deepEqual(leafPaths({ x: {} }), []); // an empty object has no leaves
assert.deepEqual(leafPaths({}), []);
assert.deepEqual(leafPaths({ n: null, k: { z: 'q' } }), [['n'], ['k', 'z']]); // additional test: null is a leaf
const paths = leafPaths({ a: 1, b: 2 });
paths[0].push('extra');
assert.deepEqual(paths[1], ['b']); // saved paths are independent copies
console.log('Solution 47: all tests passed');
```

**Approach:** One `path` array describes where the walk currently is. Before going into a key it is pushed; after the walk returns from that key it is popped, so the path always matches the current position. At a leaf the function saves `[...path]`. Saving `path` itself would store the one working array many times, and every saved entry would end up empty after the final pops. `null` is treated as a leaf because it is not a container.

**Dry run (call `leafPaths({ a: 1, b: { c: 2 } })`):**

| Step | Action | `path` | `results` |
|---|---|---|---|
| 1 | key `a`: push | `['a']` | `[]` |
| 2 | `1` is a leaf: save a copy | `['a']` | `[['a']]` |
| 3 | pop | `[]` | `[['a']]` |
| 4 | key `b`: push; the value is an object, visit it | `['b']` | `[['a']]` |
| 5 | key `c`: push; `2` is a leaf: save a copy | `['b', 'c']` | `[['a'], ['b', 'c']]` |
| 6 | pop `c`, then pop `b` | `[]` | `[['a'], ['b', 'c']]` |

**Time complexity:** O(m + L * d), where m is the number of lines in the object, L the number of leaves and d the greatest depth: each leaf copies a path of length at most d.

**Space complexity:** O(d) auxiliary for the working path and call stack, plus the output.

**Edge cases:** `{}` and `{ x: {} }` return `[]`. A leaf directly at the top gives a one-key path. Forgetting the final `pop` leaves stale keys in later paths.

**Additional test:** pushing onto `paths[0]` leaves `paths[1]` as `['b']` (also asserted in the code above).

### Solution 48: Count the Shared Objects

```js
const assert = require('node:assert/strict');

function countSharedObjects(root) {
  const arrowsInto = new Map(); // container -> how many arrows point at it
  if (typeof root !== 'object' || root === null) {
    return 0;
  }
  arrowsInto.set(root, 0); // the root is known, but no arrow points at it yet

  function visit(container) {
    for (const key of Object.keys(container)) {
      const child = container[key];
      if (typeof child !== 'object' || child === null) {
        continue;
      }
      const seenBefore = arrowsInto.has(child);
      arrowsInto.set(child, (arrowsInto.get(child) || 0) + 1);
      if (!seenBefore) {
        visit(child); // look inside each container only once, so cycles end
      }
    }
  }

  visit(root);
  let shared = 0;
  for (const count of arrowsInto.values()) {
    if (count >= 2) {
      shared += 1;
    }
  }
  return shared;
}

const shared = [1];
assert.equal(countSharedObjects({ a: shared, b: shared }), 1);
assert.equal(countSharedObjects(Array(3).fill([])), 1);
assert.equal(countSharedObjects([[1], [1]]), 0);
const loop = {};
loop.self = loop;
assert.equal(countSharedObjects(loop), 0); // one arrow into loop: not shared
const x = [];
assert.equal(countSharedObjects({ p: x, q: { r: x } }), 1); // x is reached by two routes
const y = {};
assert.equal(countSharedObjects([x, x, y, y, y]), 2); // additional test: two shared containers
assert.equal(countSharedObjects(5), 0); // edge case: a primitive
assert.equal(countSharedObjects({}), 0);
console.log('Solution 48: all tests passed');
```

**Approach:** Each time the walk meets an array or object stored inside another, that is one arrow into it, so the map's count goes up by one. The contents of a container are explored only the first time it is met, which ends cycles and avoids counting the same arrows twice. The root is entered in the map with 0 first, so a line that refers back to it counts once without starting a second visit. Containers with a count of at least 2 are the shared ones.

**Dry run (call `countSharedObjects({ p: x, q: { r: x } })`, `x = []`):**

| Step | Event | `arrowsInto` |
|---|---|---|
| 1 | root registered | root: 0 |
| 2 | line `p` holds `x`, new: count it and visit it (no lines inside) | root: 0, `x`: 1 |
| 3 | line `q` holds a new object `Q`: count it and visit it | root: 0, `x`: 1, `Q`: 1 |
| 4 | inside `Q`, line `r` holds `x`, already seen: count only | root: 0, `x`: 2, `Q`: 1 |
| 5 | entries with count 2 or more: `x` | answer 1 |

**Time complexity:** O(m), where m is the number of lines and slots in the structure: each container's contents are visited once.

**Space complexity:** O(c) for the map, where c is the number of distinct containers, plus O(d) call stack.

**Edge cases:** A primitive or an empty object gives 0. A cycle like `loop.self = loop` gives `loop` one arrow, so it is not shared. `Array(3).fill([])` counts as one shared array: the three slots hold one arrow target.

**Additional test:** `[x, x, y, y, y]` has two shared containers (also asserted in the code above).

### Solution 49: Try, Then Commit or Roll Back

```js
const assert = require('node:assert/strict');

function applyOrRollback(state, edits) {
  const working = structuredClone(state);
  try {
    for (const edit of edits) {
      edit(working);
    }
  } catch (error) {
    return state; // roll back: the original was never touched
  }
  return working; // commit
}

const state = { balance: 100, log: [] };
const bought = applyOrRollback(state, [
  (s) => {
    s.balance -= 30;
    s.log.push('buy');
  },
]);
assert.deepEqual(bought, { balance: 70, log: ['buy'] });
assert.deepEqual(state, { balance: 100, log: [] }); // the original is untouched
const failed = applyOrRollback(state, [
  (s) => {
    s.balance -= 30;
  },
  (s) => {
    if (s.balance < 100) {
      throw new Error('too low');
    }
  },
]);
assert.equal(failed, state); // the very same original comes back
assert.deepEqual(state, { balance: 100, log: [] }); // and nothing from the first edit leaked
const untouched = applyOrRollback(state, []); // edge case: no edits
assert.deepEqual(untouched, state);
assert.notEqual(untouched, state); // additional test: still a copy, not the original
console.log('Solution 49: all tests passed');
```

**Approach:** All the edits run on `working`, a deep copy, so the original cannot be damaged halfway. If every edit finishes, the copy is returned. If any edit throws, execution jumps to `catch`, the half-edited copy is simply abandoned, and the untouched original is returned. `structuredClone` copies every level, so nested arrays such as `log` are not shared with the original.

**Dry run (the failing call):**

| Step | What happens | `working` | `state` |
|---|---|---|---|
| 1 | `structuredClone(state)` | `{ balance: 100, log: [] }` (new) | `{ balance: 100, log: [] }` |
| 2 | first edit subtracts 30 | `{ balance: 70, log: [] }` | `{ balance: 100, log: [] }` |
| 3 | second edit sees 70 below 100 and throws | `{ balance: 70, log: [] }` | `{ balance: 100, log: [] }` |
| 4 | `catch` runs: `return state` | abandoned | returned, unchanged |

**Time complexity:** O(m + e), where m is the size of the state (the deep copy) and e the total work of the edits.

**Space complexity:** O(m) for the working copy.

**Edge cases:** No edits returns a copy equal to the state. State holding functions would make `structuredClone` throw before the `try`, so it must be plain data.

**Additional test:** with no edits the result equals `state` but is a different object (also asserted in the code above).

### Solution 50: Immutable Todo Actions

```js
'use strict';
const assert = require('node:assert/strict');

function applyActions(state, actions) {
  let current = state;
  for (const action of actions) {
    if (action.type === 'add') {
      const todo = { id: current.nextId, text: action.text, done: false };
      current = { nextId: current.nextId + 1, todos: [...current.todos, todo] };
    } else if (action.type === 'toggle') {
      const todos = current.todos.map((todo) => (todo.id === action.id ? { ...todo, done: !todo.done } : todo));
      current = { ...current, todos: todos };
    } else if (action.type === 'remove') {
      current = { ...current, todos: current.todos.filter((todo) => todo.id !== action.id) };
    }
  }
  return current;
}

// Test helper: freeze everything so that any mutation throws (this file is in strict mode).
function deepFreeze(value) {
  if (typeof value === 'object' && value !== null) {
    Object.freeze(value);
    for (const key of Object.keys(value)) {
      deepFreeze(value[key]);
    }
  }
  return value;
}

const start = deepFreeze({
  nextId: 3,
  todos: [
    { id: 1, text: 'milk', done: false },
    { id: 2, text: 'eggs', done: false },
  ],
});
const result = applyActions(start, [{ type: 'toggle', id: 2 }, { type: 'add', text: 'tea' }]);
assert.deepEqual(result, {
  nextId: 4,
  todos: [
    { id: 1, text: 'milk', done: false },
    { id: 2, text: 'eggs', done: true },
    { id: 3, text: 'tea', done: false },
  ],
});
assert.equal(result.todos[0], start.todos[0]); // an unchanged todo is the same object
assert.notEqual(result.todos[1], start.todos[1]); // the toggled todo is a new object
assert.deepEqual(applyActions(start, [{ type: 'remove', id: 1 }]), { nextId: 3, todos: [{ id: 2, text: 'eggs', done: false }] });
assert.equal(applyActions(start, []), start); // edge case: no actions
assert.deepEqual(applyActions(start, [{ type: 'toggle', id: 99 }]), start); // additional test: an unknown id changes nothing
assert.deepEqual(start.todos[1], { id: 2, text: 'eggs', done: false }); // the starting state never changed
console.log('Solution 50: all tests passed');
```

**Approach:** Each action produces a **new** state from the current one and never writes into it. `add` builds a new todos array with spread. `toggle` uses `map`, which returns a new array in which only the matching todo is a new object (`{ ...todo, done: !todo.done }`) and every other todo is reused. `remove` uses `filter`, which also returns a new array and reuses the todos it keeps. The test freezes the starting state deeply and the file runs in strict mode, so any accidental mutation would throw a `TypeError`.

**Dry run (actions `toggle` id 2, then `add` 'tea'):**

| Step | Action | `current.todos` | Note |
|---|---|---|---|
| start | | `[milk (@1), eggs (@2)]`, `nextId: 3` | `current` is `start` |
| 1 | `toggle` id 2 | `[milk (@1), eggs done (@3)]` | new todos array; `@1` reused; `@2` replaced by new `@3` |
| 2 | `add` 'tea' | `[milk (@1), eggs done (@3), tea (@4)]`, `nextId: 4` | new array and new state; older todos reused |
| end | | | `start` still holds `milk (@1)` and `eggs (@2)` |

**Time complexity:** O(a * t), where a is the number of actions and t the number of todos: each action builds a new array of at most about t arrows.

**Space complexity:** O(a * t) in the worst case if every intermediate state were kept; only the final state is kept here, plus O(t) for the newest array. Only changed todos are copied, so todo objects are never duplicated needlessly.

**Edge cases:** No actions returns `state` itself, which is safe because states are never modified. An unknown id produces an equal state with a new array and the same todo objects. A removed todo's id is not reused, because `nextId` only increases.

**Additional test:** toggling an unknown id leaves an equal state (also asserted in the code above).
