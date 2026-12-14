# Array Traversal and Mutation

> **Phase 3 · Topic 1 of 12 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md), which builds on [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Loops](../../01-javascript-fundamentals/07-loops/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

The arrays lesson taught you to create arrays and call their methods. This lesson adds two skills that every array algorithm depends on:

- **Traversal**: visiting the slots of an array in an order you choose: forwards, backwards, every second slot, or with two indexes at once.
- **Mutation**: changing the array itself by overwriting, swapping, adding, removing or moving slots.

They appear everywhere:

- **In real programs.** A photo editor brightens a picture by overwriting millions of pixel values; copying the whole picture for every edit would waste memory. A music player takes the next song from the front of a queue.
- **In DSA.** Reversing, rotating, partitioning, removing duplicates and merging are interview classics, and each is "change the array, in the right order, without losing data". Sorting, stacks, queues and heaps later assume you can do this.

Two questions run through the lesson. **Should this code change the array it was given, or build a new one?** And **how much moving does it cause?** Removing the first element looks like one small step, but every other element has to slide over.

## B. Prerequisites

- Arrays: index, `length`, `push`, `pop`, `shift`, `unshift`, `slice`, `splice`, and two names referring to one array ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- `for` and `while` loops with `break` ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)).
- Functions with parameters and `return` ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)) and arrow-function callbacks ([Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- Counters and accumulators ([Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md)).
- Trace tables ([Problem Statements, Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md)) and edge cases ([Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md)).

## C. Explanation from zero

### C1. Two jobs: walking and changing

Picture the school corridor of lockers again. A caretaker can **walk** along it, looking inside each locker, and can **change** what is inside: replace a book, swap two books, empty a locker. Adding up scores walks without changing anything. Swapping two lockers changes without walking. Doubling every score does both.

- A **traversal** is a walk along the array: you decide where to start, which direction, how big each step is, and how many walkers (indexes) there are.
- **Mutation** means changing the array itself, so that anyone who looks at it afterwards sees the change.
- A change made where the array already sits, without building a second array, is done **in place**.

### C2. Change this array, or build another one?

Think of a classroom whiteboard. You can **erase and rewrite** on the same board, and everyone looking at it sees the new text: that is in-place mutation. Or you can **write the new version on a second board** and leave the first one as it was: that is building a new array.

```text
IN PLACE                 doubleInPlace(nums)
  before:  nums ---> [ 1 | 2 | 3 ]
  after:   nums ---> [ 2 | 4 | 6 ]       the same row, rewritten

NEW ARRAY                const result = doubled(nums)
  before:  nums ---> [ 1 | 2 | 3 ]
  after:   nums ---> [ 1 | 2 | 3 ]       untouched
           result -> [ 2 | 4 | 6 ]       a second row, built beside the first
```

A variable holds a **reference** (a ticket saying where the row lives), so any other name for the same row sees an in-place change too:

```text
const alias = nums;         nums  --+
                                    +--> [ 2 | 4 | 6 ]      one row, two names
doubleInPlace(nums);        alias --+
```

| | In place | New array |
|---|---|---|
| **Extra memory** | almost none (a few variables) | a second row as long as the answer |
| **The caller's array** | changed, which can surprise other users of it | safe, still holds the original |
| **Testing** | also check what happened to the input | input in, result out |
| **Typical use** | huge arrays, tasks that say "in place" | everyday code, when the original is still needed |

Build a new array unless the task says "in place", the array is huge, or the in-place technique is the skill being practised. Keep one convention: **a function that changes its argument returns nothing**, and **one that builds a new array returns it and leaves the argument alone**. A function that does both leaves callers unsure which to trust.

### C3. Moving things has a cost

Imagine people standing in a line, one per slot. If the person at the **back** leaves, nobody else moves. If the person at the **front** leaves, **everyone** steps forward. If someone leaves from the middle, only the people behind them move. An array behaves like that line, because its slots are numbered and must stay packed with no gaps. This is what `shift()` does inside the array:

```text
shift() on [ a | b | c | d ]                      n = 4 elements
  step 1: copy b into slot 0      [ b | b | c | d ]
  step 2: copy c into slot 1      [ b | c | c | d ]
  step 3: copy d into slot 2      [ b | c | d | d ]
  step 4: drop the last slot      [ b | c | d ]     3 slides

pop() on [ a | b | c | d ]: drop the last slot      [ a | b | c ]     0 slides
```

We measure cost in **slides**: how many elements move to a different slot. Let `n` be the number of elements. `shift()` slides `n - 1` of them, so the work grows in step with `n`: programmers write **O(n)**, read "order n". `pop()` slides none whether `n` is 5 or 5 million: **O(1)**, "constant". (Phase 4 teaches the notation properly; for now O(n) means "grows with the number of elements" and O(1) means "does not".)

The cost is paid on **every call**, so it multiplies inside a loop. Serving a line of 1,000 people with 1,000 calls to `shift()` slides 999 + 998 + ... + 0 = 499,500 elements. Reading the same 1,000 elements with an index loop slides none. Real JavaScript engines add shortcuts, so a stopwatch may flatter `shift` on small arrays; treat "n slides" as the safe model for reasoning.

### C4. Changing the array while you walk it

Imagine counting the books on a shelf from left to right, pulling out every damaged book as you reach it. The next book slides into the gap, right under your finger, and your finger moves on to the following slot: the book that slid over is never looked at.

```text
[ 1 | 0 | 0 | 5 ]    index 1 sees 0, removes it:   [ 1 | 0 | 5 ]
                     the second 0 slid into slot 1, but the loop moves on to index 2 and sees 5
                     result: [ 1, 0, 5 ]  (one 0 survived)
```

There are three safe habits, and the lesson uses all of them:

1. **Walk backwards.** A removal only slides the elements after it, and those are already visited.
2. **Stay put after a removal.** Move to the next index only when nothing was removed.
3. **Use a read index and a write index.** The read index visits every slot. The write index marks where the next kept element belongs. Writing never gets ahead of reading, so nothing unread is overwritten.

The problems build rotating, partitioning (separating elements into groups) and merging (combining two arrays) from these same tools.

## D. Syntax and rules

### D1. The ways to walk an array

| Shape | Code | Use it when |
|---|---|---|
| Forward | `for (let index = 0; index < items.length; index++)` | you need positions, or you change slots |
| Backward | `for (let index = items.length - 1; index >= 0; index--)` | you remove elements, or need the last first |
| Step by 2 | `for (let index = 0; index < items.length; index += 2)` | you want every second slot (start at `1` for the others) |
| Values only | `for (const item of items)` | you need each value and nothing else |
| Callback | `items.forEach((item, index) => { ... })` | you want value and index and need no early exit |
| Index you control | `while (index < items.length)` | the index must not always advance |

Details to remember:

- A backward loop must still run for `index` equal to `0`, so its test is `index >= 0`, not `index > 0`.
- `index += 2` means `index = index + 2`. It lands on 0, 2, 4, ... so on an odd-length array a neighbour at `index + 1` may not exist.
- In `for...of` the variable is a **copy** of what the slot holds. Assigning to it never changes the array (Mistake 1).
- `forEach` returns `undefined` and cannot be stopped with `break`; a `return` inside its callback only leaves that one call.

### D2. Changing slots

**Overwrite.** `items[index] = value;` replaces what was there. The old value is gone unless you saved it.

**Swap two slots.** Park one value in a spare variable first:

```text
const spare = items[i];       save the first value
items[i] = items[j];          overwrite the first slot with the second value
items[j] = spare;             put the saved value into the second slot
```

Without `spare`, the second line destroys the only copy of the first value (Mistake 2). You may see `[items[i], items[j]] = [items[j], items[i]]`, which swaps in one line; this course uses the spare variable because every step is visible.

**Fill.** `items.fill(value)` overwrites every slot; `items.fill(value, start, end)` overwrites from `start` up to but **not including** `end`, like `slice`. It changes the array and returns that same array. A fresh array of a given size is `new Array(size).fill(value)`, because `new Array(3)` alone makes three empty gaps.

**Change the length.** Assigning to `length` cuts the array: `items.length = 3` keeps the first three elements; `items.length = 0` empties it. Do not assign a larger length, which creates empty gaps.

```js
const shelf = [5, 5, 5, 5, 5, 5];
shelf.fill(0, 2, 4);
console.log(shelf);
shelf.length = 3;
console.log(shelf);
console.log(new Array(3).fill('-'));
```

```output
[ 5, 5, 0, 0, 5, 5 ]
[ 5, 5, 0 ]
[ '-', '-', '-' ]
```

`fill(0, 2, 4)` wrote slots 2 and 3. Setting `length` to 3 removed slots 3 to 5 without sliding anything.

**A name is not the array.** Inside a function, `items = []` points the local name at a new empty array and leaves the caller's array alone (Mistake 3). To empty the caller's array, change the array itself: `items.length = 0`.

### D3. What each tool costs

| Call | Changes the array? | Elements slid | Cost |
|---|---|---|---|
| `push(x)`, `pop()` | yes | 0 | O(1) |
| `shift()` | yes | `n - 1` (all the rest) | O(n) |
| `unshift(x)` | yes | `n` (all move back one slot) | O(n) |
| `splice(i, 1)` | yes | the `n - i - 1` after `i` | O(n) |
| `splice(i, 0, x)` | yes | the `n - i` from `i` onwards | O(n) |
| `items.length = k` | yes | 0 | no sliding |
| `slice()`, `concat(...)`, `map(...)`, `filter(...)` | no | copy up to `n` into a **new** array | O(n) time, O(n) extra space |

Here `n` is the number of elements before the call. "Auxiliary space" is the extra memory beyond the input; an in-place method needs O(1): a few variables, no second array.

### D4. Rules for safe changes

1. **Save before you overwrite.** A value that is still needed must be copied somewhere (a spare variable, or its new slot) before its slot is written.
2. **Do not change the length under a forward index loop**, unless you adjust the index: walk backwards, stay put after a removal, or use a read and a write index.
3. **If the loop grows the array, fix the end first**: `const originalLength = items.length;` before the loop stops a loop that keeps pushing from chasing its own tail.
4. **Choose the direction by where the data moves.** Sliding **right** to make room: copy from the **back**. Sliding **left** to close a gap: copy from the **front**. Then a slot is overwritten only after its value has moved.

   ```text
   Insert 'new' at index 1 of [ a | b | c | d ]: grow by one slot, then slide right.
   from the back:  [a|b|c|d|d] -> [a|b|c|c|d] -> [a|b|b|c|d] -> write -> [a|new|b|c|d]   correct
   from the front: slot 2 <- slot 1 gives [a|b|b|d|?]   'c' was overwritten before it moved
   ```

5. **Return a new array, or change the old one and return nothing, never both** (section C2).
6. **Test both halves.** For a function that changes its argument, assert the array afterwards. For one that builds a new array, assert the result **and** that the input is unchanged. In `node:assert/strict`, `assert.equal(a, b)` on arrays passes only for the very same array, so `assert.equal(result, items)` checks "same array" and `assert.notEqual(result, items)` checks "a new array". Use `assert.deepEqual` to compare contents.

## E. Code examples

Each example gives the problem, a plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js).

### Example 1: Five ways to walk one array

**Problem in words.** For five seat names, show the forward walk with positions, the backward walk, every second slot, a total with `for...of`, and the odd positions with `forEach`.

**Plan.** One array, five walks. Each walk collects its answer in a variable that we print.

```js
const seats = ['Ana', 'Ben', 'Cy', 'Di', 'Eli'];

const forward = [];
for (let index = 0; index < seats.length; index++) {
  forward.push(index + ':' + seats[index]);
}
console.log('forward  :', forward.join(' '));

const backward = [];
for (let index = seats.length - 1; index >= 0; index--) {
  backward.push(seats[index]);
}
console.log('backward :', backward.join(' '));

const everySecond = [];
for (let index = 0; index < seats.length; index += 2) {
  everySecond.push(seats[index]);
}
console.log('step by 2:', everySecond.join(' '));

let letters = 0;
for (const name of seats) {
  letters = letters + name.length;
}
console.log('for...of :', letters, 'letters in total');

const oddPositions = [];
seats.forEach((name, index) => {
  if (index % 2 === 1) {
    oddPositions.push(name);
  }
});
console.log('forEach  :', oddPositions.join(' '));
```

```output
forward  : 0:Ana 1:Ben 2:Cy 3:Di 4:Eli
backward : Eli Di Cy Ben Ana
step by 2: Ana Cy Eli
for...of : 13 letters in total
forEach  : Ben Di
```

**Line by line.**

1. The forward loop uses `index` twice: for the label and to read the slot. Indexes run 0 to 4.
2. The backward loop starts at `seats.length - 1`, which is 4, and ends after `index` is 0.
3. `index += 2` visits 0, 2 and 4.
4. `for...of` hands over each name. Only lengths are needed, so no index appears: 3 + 3 + 2 + 2 + 3 = 13.
5. `forEach` passes the name and its index to the callback; `index % 2 === 1` keeps indexes 1 and 3.

### Example 2: In place or new array

**Problem in words.** Double every number in two ways: one function changes the array it receives, the other builds and returns a new one. Check what each does to the original and to a second name for it.

**Plan.** The in-place version overwrites every slot with an index loop and returns nothing. The new-array version pushes each double into an empty array and returns it.

```js
function doubleInPlace(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    numbers[index] = numbers[index] * 2;
  }
}

function doubled(numbers) {
  const result = [];
  for (const number of numbers) {
    result.push(number * 2);
  }
  return result;
}

const original = [1, 2, 3];
const alias = original;

const fresh = doubled(original);
console.log('after doubled():', original, fresh, fresh === original);

const returned = doubleInPlace(original);
console.log('after doubleInPlace():', original, alias, returned);
console.log(alias === original);
```

```output
after doubled(): [ 1, 2, 3 ] [ 2, 4, 6 ] false
after doubleInPlace(): [ 2, 4, 6 ] [ 2, 4, 6 ] undefined
true
```

**Line by line.**

1. `doubleInPlace` writes `numbers[index] * 2` back into every slot. It has no `return`, so a call gives `undefined`; the change is the whole point.
2. `doubled` pushes each double into `result` and returns it. The input is only read.
3. After `doubled(original)`, `original` is still `[1, 2, 3]` and `fresh` is a different array (`fresh === original` is `false`).
4. After `doubleInPlace(original)`, both `original` and `alias` show `[2, 4, 6]`: one array with two names.

### Example 3: Swap and reverse a stretch in place

**Problem in words.** Write `swapSlots`, then `reverseRange`, which reverses the slots from `start` to `end` (both included) inside the same array. Use them on six letters.

**Plan.** `swapSlots` is the spare-variable swap. `reverseRange` keeps two indexes: `left` at the start and `right` at the end. It swaps those two slots, moves `left` right and `right` left, and stops when they meet or cross.

```js
function swapSlots(items, firstIndex, secondIndex) {
  const spare = items[firstIndex];
  items[firstIndex] = items[secondIndex];
  items[secondIndex] = spare;
}

function reverseRange(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    swapSlots(items, left, right);
    left = left + 1;
    right = right - 1;
  }
}

const row = ['a', 'b', 'c', 'd', 'e', 'f'];
swapSlots(row, 0, 5);
console.log(row);
reverseRange(row, 1, 4);
console.log(row);
reverseRange(row, 0, row.length - 1);
console.log(row);
```

```output
[ 'f', 'b', 'c', 'd', 'e', 'a' ]
[ 'f', 'e', 'd', 'c', 'b', 'a' ]
[ 'a', 'b', 'c', 'd', 'e', 'f' ]
```

**Line by line.**

1. `swapSlots(row, 0, 5)` trades `'a'` and `'f'`; the spare holds `'a'` while slot 0 is overwritten.
2. `reverseRange(row, 1, 4)` swaps slots 1 and 4, then 2 and 3; then `left` is 3, `right` is 2 and the loop stops. Slots 0 and 5 are untouched.
3. `reverseRange(row, 0, row.length - 1)` reverses the whole row, which restores the original order.
4. Neither function returns anything. Each changed the one `row` array, so each `console.log(row)` shows a new list.

### Example 4: What `shift` does, and what it costs

**Problem in words.** Write `shiftByHand`, which removes and returns the first element and reports how many slides it needed. Then count the slides needed to serve a line of six people from the front.

**Plan.** Save the first element. Copy each later element one slot left, counting each copy. Cut the array one slot shorter, because the last slot is now a stale duplicate.

```js
function shiftByHand(items) {
  if (items.length === 0) {
    return { first: undefined, moves: 0 };
  }
  const first = items[0];
  let moves = 0;
  for (let index = 1; index < items.length; index++) {
    items[index - 1] = items[index];
    moves = moves + 1;
  }
  items.length = items.length - 1;
  return { first: first, moves: moves };
}

const queue = ['a', 'b', 'c', 'd'];
const result = shiftByHand(queue);
console.log(result, queue);

const line = ['a', 'b', 'c', 'd', 'e', 'f'];
let totalMoves = 0;
while (line.length > 0) {
  totalMoves = totalMoves + shiftByHand(line).moves;
}
console.log('draining 6 people from the front took', totalMoves, 'slides');
```

```output
{ first: 'a', moves: 3 } [ 'b', 'c', 'd' ]
draining 6 people from the front took 15 slides
```

**Line by line.**

1. An empty array has nothing to remove. The early `return` also protects `items.length = items.length - 1`, which would assign `-1` and fail.
2. `const first = items[0]` saves the value about to be overwritten (rule 1).
3. The loop copies slot 1 into slot 0, slot 2 into slot 1, and so on, **from the front**: the right direction for sliding left (rule 4).
4. `items.length = items.length - 1` drops the stale last slot. The first call used 3 slides and left `['b', 'c', 'd']`.
5. Draining six people costs 5 + 4 + 3 + 2 + 1 + 0 = 15 slides. For `n` people the total is `n * (n - 1) / 2`, which grows much faster than `n`.

### Example 5: Remove every zero, three safe ways

**Problem in words.** Remove all zeros from `[0, 4, 0, 0, 5, 6, 0]`: into a new array, then in place walking backwards, then in place with a read index and a write index. Compare the work.

**Plan.** The new-array version pushes the non-zero values. The backward version calls `splice(index, 1)` and counts the slides. The read/write version copies each kept value to the write index and finally cuts the array to that index.

```js
function withoutZerosNew(numbers) {
  const kept = [];
  for (const number of numbers) {
    if (number !== 0) {
      kept.push(number);
    }
  }
  return kept;
}

function removeZerosBackwards(numbers) {
  let slides = 0;
  for (let index = numbers.length - 1; index >= 0; index--) {
    if (numbers[index] === 0) {
      slides = slides + (numbers.length - index - 1);
      numbers.splice(index, 1);
    }
  }
  return slides;
}

function removeZerosCompact(numbers) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex++) {
    if (numbers[readIndex] !== 0) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex = writeIndex + 1;
    }
  }
  numbers.length = writeIndex;
}

const readings = [0, 4, 0, 0, 5, 6, 0];

const kept = withoutZerosNew(readings);
console.log('new array :', kept.join(' '), '| original:', readings.join(' '));

const backwards = readings.slice();
const slides = removeZerosBackwards(backwards);
console.log('backwards :', backwards.join(' '), '|', slides, 'slides');

const compact = readings.slice();
removeZerosCompact(compact);
console.log('read/write:', compact.join(' '), '| each element slid at most once');
```

```output
new array : 4 5 6 | original: 0 4 0 0 5 6 0
backwards : 4 5 6 | 7 slides
read/write: 4 5 6 | each element slid at most once
```

**Line by line.**

1. `withoutZerosNew` leaves `readings` alone and uses a second array (O(n) extra space).
2. In the backward version, the zero at index 6 has nothing after it: 0 slides. At index 3, two elements follow: 2 slides. At index 2, two follow: 2 slides. At index 0, three follow: 3 slides. Total 7. Many removals from a long array add up to O(n²) in the worst case.
3. `readings.slice()` makes copies, so every strategy starts from the same data.
4. The read/write version visits each slot once. `writeIndex` moves only when a keeper is copied, so it never passes `readIndex`. Setting `length` cuts the leftover tail: O(n) work, O(1) extra space.

## F. Manual dry runs

### Dry run 1: The read and write indexes

Trace `removeZerosCompact([0, 4, 0, 0, 5, 6, 0])` from Example 5.

| Step | `readIndex` | `numbers[readIndex]` | Keep it? | `writeIndex` afterwards | `numbers` afterwards |
|---|---|---|---|---|---|
| start | | | | 0 | `[0, 4, 0, 0, 5, 6, 0]` |
| 1 | 0 | 0 | no | 0 | `[0, 4, 0, 0, 5, 6, 0]` |
| 2 | 1 | 4 | yes, write to slot 0 | 1 | `[4, 4, 0, 0, 5, 6, 0]` |
| 3 | 2 | 0 | no | 1 | `[4, 4, 0, 0, 5, 6, 0]` |
| 4 | 3 | 0 | no | 1 | `[4, 4, 0, 0, 5, 6, 0]` |
| 5 | 4 | 5 | yes, write to slot 1 | 2 | `[4, 5, 0, 0, 5, 6, 0]` |
| 6 | 5 | 6 | yes, write to slot 2 | 3 | `[4, 5, 6, 0, 5, 6, 0]` |
| 7 | 6 | 0 | no | 3 | `[4, 5, 6, 0, 5, 6, 0]` |
| end | 7 | loop stops | | 3 | `length = 3` gives `[4, 5, 6]` |

The leftover tail `0, 5, 6, 0` is cut off by the final `length = writeIndex`.

### Dry run 2: Rotating right by three, using reversals

Rotating right by 3 moves the last three elements to the front. Three reversals do it in place: reverse everything, then the first 3, then the rest.

```js
function swapSlots(items, firstIndex, secondIndex) {
  const spare = items[firstIndex];
  items[firstIndex] = items[secondIndex];
  items[secondIndex] = spare;
}

function reverseRange(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    swapSlots(items, left, right);
    left = left + 1;
    right = right - 1;
  }
}

function rotateRight(items, steps) {
  if (items.length < 2) {
    return;
  }
  const shift = steps % items.length;
  reverseRange(items, 0, items.length - 1);
  reverseRange(items, 0, shift - 1);
  reverseRange(items, shift, items.length - 1);
}

const days = [1, 2, 3, 4, 5, 6, 7];
rotateRight(days, 3);
console.log(days.join(' '));
```

```output
5 6 7 1 2 3 4
```

| Step | Call | `days` afterwards |
|---|---|---|
| start | | `[1, 2, 3, 4, 5, 6, 7]` |
| 1 | `reverseRange(days, 0, 6)` | `[7, 6, 5, 4, 3, 2, 1]` |
| 2 | `reverseRange(days, 0, 2)` | `[5, 6, 7, 4, 3, 2, 1]` |
| 3 | `reverseRange(days, 3, 6)` | `[5, 6, 7, 1, 2, 3, 4]` |

`steps % items.length` makes 10 steps on 7 elements behave like 3. When the remainder is 0, `reverseRange(items, 0, -1)` does nothing, because `left < right` is false at once.

### Dry run 3: Merging two lists with one index each

`a` is the next unused slot of the first array and `b` of the second. Each step copies the smaller front element into a new array. (Both inputs are already in increasing order.)

```js
function mergeSorted(first, second) {
  const merged = [];
  let a = 0;
  let b = 0;
  while (a < first.length && b < second.length) {
    if (first[a] <= second[b]) {
      merged.push(first[a]);
      a = a + 1;
    } else {
      merged.push(second[b]);
      b = b + 1;
    }
  }
  while (a < first.length) {
    merged.push(first[a]);
    a = a + 1;
  }
  while (b < second.length) {
    merged.push(second[b]);
    b = b + 1;
  }
  return merged;
}

console.log(mergeSorted([1, 4, 7], [2, 3, 9]).join(' '));
```

```output
1 2 3 4 7 9
```

| Step | `a` | `b` | Compare | Taken | `merged` afterwards |
|---|---|---|---|---|---|
| 1 | 0 | 0 | `1 <= 2` | 1 | `[1]` |
| 2 | 1 | 0 | `4 <= 2`? no | 2 | `[1, 2]` |
| 3 | 1 | 1 | `4 <= 3`? no | 3 | `[1, 2, 3]` |
| 4 | 1 | 2 | `4 <= 9` | 4 | `[1, 2, 3, 4]` |
| 5 | 2 | 2 | `7 <= 9` | 7 | `[1, 2, 3, 4, 7]` |
| 6 | 3 | 2 | `first` is used up: main loop ends | 9, in the leftover loop | `[1, 2, 3, 4, 7, 9]` |

When one input runs out, everything left in the other is at least as large as what was taken, so it is copied as it is.

## G. Common mistakes

### Mistake 1: Assigning to the `for...of` variable

**What you will see.** The array does not change, and there is no error:

```js
const prices = [10, 20, 30];
for (let price of prices) {
  price = price * 2;
}
console.log(prices);
```

```output
[ 10, 20, 30 ]
```

**Why.** `price` is a copy of what the slot holds (section D1). With `const price`, JavaScript would raise an error, since a `const` cannot be reassigned.

**Fix.** Use an index loop and write into the slot: `prices[index] = prices[index] * 2;`.

### Mistake 2: Swapping without a spare

**What you will see.** Both slots end up with the same value:

```js
const pair = ['left', 'right'];
pair[0] = pair[1];
pair[1] = pair[0];
console.log(pair);
```

```output
[ 'right', 'right' ]
```

**Why.** After the first assignment the only copy of `'left'` is gone, so the second line copies `'right'` back.

**Fix.** Save first: `const spare = pair[0];`, then `pair[0] = pair[1];`, then `pair[1] = spare;`.

### Mistake 3: Reassigning the parameter instead of changing the array

**What you will see.** A function meant to empty a list leaves the caller's list full:

```js
function clearAll(items) {
  items = [];
}
const basket = ['egg', 'milk'];
clearAll(basket);
console.log(basket);
```

```output
[ 'egg', 'milk' ]
```

**Why.** `items = []` points the local name at a new empty array. `basket` still points at the old one (section D2).

**Fix.** Change the array both names share: `items.length = 0;`.

### Mistake 4: Using `shift()` to visit every element

**What you will see.** The answer is right, but the input is emptied and the work balloons on long lists:

```js
const tasks = ['a', 'b', 'c'];
const done = [];
while (tasks.length > 0) {
  done.push(tasks.shift());
}
console.log(done, tasks);
```

```output
[ 'a', 'b', 'c' ] []
```

**Why.** Each `shift()` slides every remaining element (section C3), so `n` items cost about `n * (n - 1) / 2` slides. It also empties `tasks`, which the caller may still need.

**Fix.** To read every element, use an index loop or `for...of`. Use `shift()` only when you mean to take items out, and not in loops over long lists.

### Mistake 5: A step of 2 that reads its neighbour past the end

**What you will see.** `NaN` in the last result:

```js
const numbers = [1, 2, 3, 4, 5];
const pairSums = [];
for (let index = 0; index < numbers.length; index += 2) {
  pairSums.push(numbers[index] + numbers[index + 1]);
}
console.log(pairSums);
```

```output
[ 3, 7, NaN ]
```

**Why.** With five elements the last visited index is 4, and `numbers[5]` does not exist, so it reads as `undefined`; `5 + undefined` is `NaN`.

**Fix.** Stop while a neighbour still exists (`index + 1 < numbers.length`) and decide separately what to do with an unpaired last element. Test an odd length whenever you step by 2.

### Mistake 6: Filling an array with one shared array

**What you will see.** One change shows up in every slot:

```js
const rows = new Array(3).fill([]);
rows[0].push('x');
console.log(rows);
```

```output
[ [ 'x' ], [ 'x' ], [ 'x' ] ]
```

**Why.** `fill([])` creates one empty array and puts the same ticket in all three slots: the aliasing of `const alias = original;` again. (A later topic returns to this.)

**Fix.** Use `fill` only with numbers, strings, booleans and `null`. To get separate arrays, create each inside a loop: `rows.push([])`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the memory

What does this print? Draw how many arrays exist after each line.

```js
const a = [1, 2, 3];
const b = a;
const c = a.slice();
b.push(4);
c[0] = 9;
console.log(a, b, c);
console.log(a === b, a === c);
```

<details>
<summary>Check your answer</summary>

It prints these two lines:

```text
[ 1, 2, 3, 4 ] [ 1, 2, 3, 4 ] [ 9, 2, 3 ]
true false
```

```text
after line 3:   a --+
                    +--> [ 1 | 2 | 3 ]      row 1 (two names)
                b --+
                c ------> [ 1 | 2 | 3 ]      row 2 (a copy made by slice)

after line 5:   a, b --> [ 1 | 2 | 3 | 4 ]  push changed row 1, seen through both names
                c -----> [ 9 | 2 | 3 ]      the assignment changed row 2 only
```

`a === b` is `true` because they are one row. `a === c` is `false` because `slice` built a separate row, even though both started with the same contents.

</details>

### Guided exercise 2: Count the slides

An array has 9 elements. How many elements slide for each of `pop()`, `shift()`, `unshift('x')` and `splice(2, 3)`? And how many in total if you empty the array by calling `shift()` nine times?

<details>
<summary>Check your answer</summary>

- `pop()`: 0. Only the last slot is dropped.
- `shift()`: 8 (`n - 1`). Every element after the first moves one slot left.
- `unshift('x')`: 9. Every existing element moves one slot right to open slot 0.
- `splice(2, 3)`: removes slots 2, 3 and 4. The 4 elements after them (old slots 5 to 8) move 3 slots left, so 4 slides.
- Emptying with `shift()`: 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 + 0 = 36, which is `9 * 8 / 2`.

</details>

### Guided exercise 3: Fill in the template

Complete `rotateLeftOne` so that it moves the first element to the end, **in place**, without `shift` or `push`. `[1, 2, 3, 4]` must become `[2, 3, 4, 1]`.

```js
function rotateLeftOne(items) {
  // TODO: save the first element, slide the rest one slot left, write the saved element last
}
```

<details>
<summary>Check your answer</summary>

Sliding left means copying from the front (rule 4), and the first element must be saved before it is overwritten (rule 1).

```js
const assert = require('node:assert/strict');

function rotateLeftOne(items) {
  if (items.length < 2) {
    return;
  }
  const first = items[0];
  for (let index = 1; index < items.length; index++) {
    items[index - 1] = items[index];
  }
  items[items.length - 1] = first;
}

const numbers = [1, 2, 3, 4];
rotateLeftOne(numbers);
assert.deepEqual(numbers, [2, 3, 4, 1]);

const single = [7];
rotateLeftOne(single);
assert.deepEqual(single, [7]);

const empty = [];
rotateLeftOne(empty);
assert.deepEqual(empty, []);
console.log('rotateLeftOne works');
```

```output
rotateLeftOne works
```

The early `return` handles empty and one-element arrays, where there is nothing to move.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with single moves (walk backwards, swap, fill, count slides) and grow into in-place puzzles on removing, rotating, partitioning and merging.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. For **21 to 30**, write the array after every line on paper before you run the code. For **31 to 50**, decide on paper whether the answer should be in place or a new array, and what it costs, before you open Hint 1. Check arrays with `assert.deepEqual`, and for functions that change their argument, check the variable after the call.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write an index loop forwards, backwards and with a step of 2, and say each loop's last index.
- [ ] I can say when `for...of` is enough and why assigning to its variable never changes the array.
- [ ] I can swap two slots with a spare variable and reverse a range of slots in place.
- [ ] I can use `fill` with a start and an end, and `length` to cut or empty an array.
- [ ] I can draw before and after memory diagrams for in-place and new-array functions.
- [ ] I can say how many elements `pop`, `shift`, `unshift` and `splice` slide for an array of `n` elements.
- [ ] I can remove elements without skipping any, in three ways (backwards, stay put, read and write index).
- [ ] I can choose the copying direction when sliding elements so no value is overwritten too soon.
- [ ] I can rotate an array by `k` using three reversals and merge two ordered lists using one index each.

## K. Revision

### Recap

**Traversal** chooses where to start, which direction and how big a step; **mutation** changes the array itself. A change made where the array sits is **in place**; the alternative is a **new array** that leaves the original alone. `shift`, `unshift` and `splice` slide every element behind the change, so their cost grows with the array's length and multiplies inside a loop. Removing while walking is safe backwards, with "stay put", or with a read index and a write index. When elements slide, copy in the direction that never overwrites an unmoved value.

### Rules to remember

- Walk forward with `index < length`, backward with `index >= 0`, and test odd lengths whenever the step is 2.
- A `for...of` variable is a copy: write into slots through an index.
- Save a value before overwriting its slot; swap with a spare variable.
- `fill(value, start, end)` stops before `end`; `length = k` cuts the array; `items = []` inside a function changes nothing for the caller.
- `push` and `pop` slide nothing. `shift`, `unshift` and `splice` slide up to `n` elements.
- Never change an array's length under a forward index loop without adjusting the index.
- Sliding right: copy from the back. Sliding left: copy from the front.
- Change the argument and return nothing, or return a new array and leave the argument alone.

### Self-test

**1.** `a(nums)` doubles each slot and returns nothing; `b(nums)` returns a new array of doubles. What do `x` and the results look like after calling each on `const x = [1, 2]`?

<details>
<summary>Answer</summary>

After `a(x)`, `x` is `[2, 4]` and the call gave back `undefined`. After `b(x)` alone, `x` is still `[1, 2]` and the result is a different array `[2, 4]`.

</details>

**2.** How many elements slide when you call `shift()` on an array of 10, and how many in total if you call it for every element?

<details>
<summary>Answer</summary>

9 slide (`n - 1`). For every element it is 9 + 8 + ... + 0 = 45, which is `n * (n - 1) / 2`, growing much faster than `n`.

</details>

**3.** Why does `for (let i = 0; i < a.length; i++) { if (a[i] === 0) a.splice(i, 1); }` leave a zero behind in `[1, 0, 0, 5]`, and how can you fix it?

<details>
<summary>Answer</summary>

After the zero at index 1 is removed, the second zero slides into index 1, but `i` moves on to 2 and never looks at it, leaving `[1, 0, 5]`. Fix it by looping backwards, by increasing `i` only when nothing was removed, or with a read index and a write index.

</details>

**4.** What does `const nums = [1, 2]; for (let n of nums) { n = n + 10; } console.log(nums);` print?

<details>
<summary>Answer</summary>

`[ 1, 2 ]`. `n` is a copy of each element, so changing it leaves the array alone. Write `nums[index] = nums[index] + 10` in an index loop to change the slots.

</details>

**5.** You make room for a new element by sliding the elements after index 1 one slot to the right inside the same array. Which end do you start copying from, and why?

<details>
<summary>Answer</summary>

From the back. Each slot is then overwritten only after its value has been copied onward. Starting from the front would overwrite an element before it moved and lose it.

</details>

**Previous:** [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md) · **Next:** [Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md)
