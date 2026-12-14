# Phase 3 Checkpoint: JavaScript for DSA

> **Time:** about 2 hours · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 12 topics of [Phase 3](../03-javascript-for-dsa/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Where a question shows code, write down what you think it prints before you run anything, and give a reason in one sentence.
2. Do **Part B** in your editor and terminal. Save each task in its own file (for example `my-practice/phase-3/task-1.js`). For every task, write your `assert` lines from the examples **before** the function, then run them with `node`. Add at least two edge cases of your own.
3. Only then open the [answer key](#answer-key) and mark yourself.
4. Be honest when marking. Phase 4 starts measuring the cost of code, and every phase after it assumes that these tools (arrays, `sort`, `Map` and `Set`, grids, references, recursion) are already reliable in your hands.

## Part A: Knowledge check (15 points, 1 point each)

1. What does `const nums = [1, 2, 3]; for (let n of nums) { n = n * 2; } console.log(nums);` print, and why? Write the loop that really doubles every slot. Also: for an array of 1000 elements, how many elements does `shift()` have to slide, and how many does `pop()`?
2. This code tries to remove every `2`: `const a = [2, 2, 3]; for (let i = 0; i < a.length; i += 1) { if (a[i] === 2) { a.splice(i, 1); } }`. What is `a` afterwards, and why? Name two ways to remove without skipping anything.
3. What do `find`, `findIndex`, `some` and `every` return when called on an empty array? Why is `if (list.indexOf(x))` a wrong way to ask "is `x` in the list?"
4. What does `[10, 9, 100, 1].sort()` return, and why? Write the one-line fix. Does `sort` change the array it is called on, and what does it return?
5. A comparator `(a, b) => a.age > b.age` is meant to sort people by age. What is wrong with it? Write a correct comparator that sorts by age, and by name (A to Z) when ages are equal. What does it mean that `sort` is stable?
6. What do `'a'.charCodeAt(0)` and `String.fromCharCode(66)` give? Is `'Zebra' < 'apple'` true or false, and why? Write an expression that moves the small letter `ch` forward by `k` places in the alphabet, wrapping from `z` back to `a`.
7. With `const table = {};`, what does `table['constructor']` give, and what bug does that cause in `if (table[word])`? Name two safe ways to ask "is this key really in the table?" What does `Object.keys({ b: 1, 2: 'x', a: 2, 1: 'y' })` return?
8. What do `new Set([1, 2, 2, '2']).size`, `new Map().get('x')` and `new Map([[[1], 'a']]).get([1])` give? After `map.set('a', 1); map.set('b', 2); map.set('a', 3);`, in which order does `[...map.keys()]` list the keys?
9. In a letter tally, `counts[ch] += 1` is wrong the first time a letter appears. Why? Give two correct ways to write the update. Which two passes would you make to find the first character that occurs only once?
10. After `const grid = Array(3).fill([]); grid[0].push('x');`, what does `grid` look like, and how do you build three independent rows instead? In `grid[a][b]`, which index is the row? What are the dimensions of the transpose of a grid with 2 rows and 3 columns?
11. After `const a = [1, 2]; const b = a; b.push(3);`, what is `a`? Why is `const` no obstacle here, and what does `[1] === [1]` give? Which of `function f(list) { list = [9]; }` and `function g(list) { list.push(9); }` changes the caller's array?
12. After `const matrix = [[1, 2], [3, 4]]; const copy = [...matrix]; copy[0][0] = 99;`, what is `matrix[0][0]`, and why? Give two ways to make a copy that is independent all the way down. Which of `push`, `slice`, `sort`, `map`, `reverse` and `concat` change the array they are called on?
13. What is the difference between `nums.map(double)` and `nums.map(double())`? What does `[].reduce((sum, x) => sum + x)` do, and how do you fix it? In a counter factory, where must the remembered `count` be declared so two counters do not share it?
14. A function `fib(n)` returns `n` when `n < 2` and `fib(n - 1) + fib(n - 2)` otherwise. How many calls does `fib(4)` make in total, counting the first one? What is the largest number of calls waiting on the stack at the same moment? Name two ways to fix a recursion that overflows the stack on a very long input.
15. Predict: `['1', '2', '3'].map(parseInt)`; `[NaN].indexOf(NaN)` and `[NaN].includes(NaN)`; and the values returned by the three functions collected in `for (var i = 0; i < 3; i += 1) { fns.push(() => i); }`. What changes if `var` becomes `let`?

## Part B: Coding tasks (30 points, 5 points each)

For every task, write your test cases (as `assert` lines) **before** you write the function.

### Task 1: Remove in place

Write `removeWhere(list, shouldRemove)` that removes, **in the array that was passed in**, every element for which `shouldRemove(element)` is `true`. Keep the order of the other elements, do not create a second array, and return how many elements were removed.

```text
const values = [1, 2, 4, 5, 6, 7]
removeWhere(values, (x) => x % 2 === 0)   ->  3      values is now [1, 5, 7]
removeWhere([2, 2, 3, 2], (x) => x === 2) ->  3
removeWhere([1, 3], (x) => x % 2 === 0)   ->  0
removeWhere([], (x) => true)              ->  0
```

### Task 2: Closest to zero

Write `closestToZero(values)` that returns the number in `values` with the smallest distance from zero. If a negative and a positive number are equally close, return the positive one. Ignore everything that is not a finite number (text, `NaN`, `Infinity`, `null`). If nothing is left, return `null`. Never return `-0`; return a plain `0`. Do it in one pass, without sorting.

```text
closestToZero([8, -3, 5, 3])      ->  3
closestToZero([-4, -2, -9])       ->  -2
closestToZero(['1', NaN, 7])      ->  7
closestToZero([NaN, Infinity])    ->  null
closestToZero([-0, 5])            ->  0     (a real 0, not -0)
```

### Task 3: Plan the day

Write `planDay(tasks)` where each task is an object `{ title, priority, minutes }`. Return a **new** array in the order to do them: lower `priority` number first; if priorities are equal, shorter `minutes` first; if those are equal too, `title` from A to Z. The array that was passed in must keep its original order.

```text
planDay([
  { title: 'Mail', priority: 10, minutes: 15 },
  { title: 'Gym', priority: 9, minutes: 60 },
  { title: 'Call', priority: 9, minutes: 15 },
])
->  Call (9, 15), Gym (9, 60), Mail (10, 15)
```

### Task 4: Top words

Write `topWords(text, k, ignore = new Set())` that counts the words of `text` and returns the `k` most frequent ones as `[word, count]` pairs. Words are separated by one or more spaces and are compared in lower case. Words in the `ignore` set (given in lower case) are not counted. Sort by count, highest first; for equal counts by word from A to Z. If there are fewer than `k` different words, return all of them.

```text
topWords('the cat and The dog and THE bird', 2)                  ->  [['the', 3], ['and', 2]]
topWords('the cat and The dog and THE bird', 2, new Set(['the']))  ->  [['and', 2], ['bird', 1]]
topWords('a  b   a', 1)                                          ->  [['a', 2]]
topWords('', 3)                                                  ->  []
```

### Task 5: Rotate a grid

Write `rotateRight(grid)` that returns a **new** grid: the given rectangular grid turned 90 degrees clockwise. A grid with `R` rows and `C` columns becomes a grid with `C` rows and `R` columns. The original must not change, and the rows of the result must be separate arrays. An empty grid `[]` gives `[]`.

```text
rotateRight([[1, 2, 3],
             [4, 5, 6]])    ->  [[4, 1],
                                 [5, 2],
                                 [6, 3]]
rotateRight([[1, 2, 3]])    ->  [[1], [2], [3]]
rotateRight([])             ->  []
```

### Task 6: Count the stair climbs

(a) Write `makeCounter()` that returns an object with three methods: `tick()` adds 1 to a hidden count, `value()` returns it, `reset()` sets it back to 0. Two counters must not share their count.

(b) You can climb a staircase one or two steps at a time. Write `countWaysTracked(n)` that counts the different ways to climb `n` steps **with a recursive function that makes two calls** (the last step was a single step, or it was a double step), and also counts how many calls the recursion made, using a counter from part (a). Return `{ ways, calls }`. Standing at the bottom of 0 steps counts as one way. For `n` that is not a whole number of at least 0, throw a `RangeError`. Calling it twice with the same `n` must give the same result.

```text
countWaysTracked(0)   ->  { ways: 1, calls: 1 }
countWaysTracked(2)   ->  { ways: 2, calls: 3 }
countWaysTracked(4)   ->  { ways: 5, calls: 9 }
countWaysTracked(-1)  ->  throws RangeError
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance. A question with several parts needs all its parts in substance.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (and the ones you wrote yourself), 1 for being able to explain the function and trace it by hand on one example.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Questions 1, 2; Task 1 | [Array Traversal and Mutation](../03-javascript-for-dsa/01-array-traversal-and-mutation/lesson.md) |
| Question 3; Task 2 | [Searching and Filtering Arrays](../03-javascript-for-dsa/02-searching-and-filtering/lesson.md) |
| Questions 4, 5; Tasks 3, 4 (the sorting step) | [Sorting Basics with sort() and Comparators](../03-javascript-for-dsa/03-sorting-basics/lesson.md) |
| Question 6; Task 4 (splitting and normalising) | [Strings and Character Processing](../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md) |
| Question 7 | [Objects as Lookup Tables](../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md) |
| Question 8; Task 4 (the `Map` and the `Set`) | [Map and Set](../03-javascript-for-dsa/06-map-and-set/lesson.md) |
| Question 9; Task 4 (the counting) | [Frequency Counters](../03-javascript-for-dsa/07-frequency-counters/lesson.md) |
| Question 10; Task 5 | [Matrices and Two-Dimensional Arrays](../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md) |
| Questions 11, 12; Tasks 1, 3, 5 (changing versus copying) | [References, Copying and Mutability](../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md) |
| Question 13; Tasks 1, 4, 6a (callbacks, default parameters, closures) | [Reusable Helpers and Function Composition](../03-javascript-for-dsa/10-helpers-and-function-composition/lesson.md) |
| Question 14; Task 6b | [Recursion, the Call Stack and Base Cases](../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md) |
| Question 15; Task 2 | [JavaScript Pitfalls That Affect Coding Challenges](../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md) |

Re-read the lesson's "Common mistakes", redo problems 21-40 of those topics without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. It prints `[ 1, 2, 3 ]`. The loop variable `n` is a copy of each element (for numbers, a copy of the value), so assigning to `n` changes the copy and never the array. To change the slots, use an index: `for (let i = 0; i < nums.length; i += 1) { nums[i] = nums[i] * 2; }`. `shift()` slides the other 999 elements one slot towards the front; `pop()` slides none.
2. `a` is `[2, 3]`. After the first `splice`, the second `2` moves into slot 0, but `i` has already moved on to 1, so that `2` is never looked at. Safe ways: loop backwards from the last index; do not increase `i` after a removal; or use a read index and a write index to compact the array, then cut `length`.
3. `find` gives `undefined`, `findIndex` gives `-1`, `some` gives `false` and `every` gives `true` (nothing can fail a test over zero items). `indexOf` gives the position, not a yes or no: not found is `-1`, which counts as true, and found at the very first slot is `0`, which counts as false. Write `list.indexOf(x) !== -1`, or use `includes`.
4. `[1, 10, 100, 9]`. With no comparator, `sort` turns the items into text and compares them character by character, and `'10'` and `'100'` come before `'9'`. The fix is `.sort((a, b) => a - b)`: a negative result puts `a` first, zero keeps them tied, a positive result puts `b` first. `sort` changes the array it is called on and returns that same array, not a copy, so copy first (`data.slice().sort(...)`) when the original order matters.
5. The comparator returns `true` or `false`, which become `1` and `0`. It can never be negative, so it never says "`a` goes first", and the result is unreliable. A correct one is `(a, b) => a.age - b.age || a.name.localeCompare(b.name)`: if the ages differ, the first part decides; if they are equal, it is `0`, which is false, so `||` moves on to the names. Stable means that items that compare as equal keep their original relative order.
6. `97` and `'B'`. `'Zebra' < 'apple'` is `true`: strings are compared by character codes, the code of `'Z'` is 90 and the code of `'a'` is 97, so capitals come before small letters. The shifted letter is `String.fromCharCode(((ch.charCodeAt(0) - 97 + k) % 26) + 97)`: move to a position from 0 to 25, add `k`, wrap with `% 26`, and move back to a code.
7. `table['constructor']` gives the built-in `Object` function, which every plain object inherits. So `if (table[word])` is true for the word `'constructor'` even though nobody stored it. Safe ways: `Object.hasOwn(table, key)`, an object made with `Object.create(null)`, or a `Map` (`map.has(key)`). The keys come out as `['1', '2', 'b', 'a']`: whole-number keys first in ascending order (as text), then the other keys in the order they were added.
8. `3` (the values `1`, `2` and the text `'2'`), `undefined`, and `undefined`: a `Map` compares object keys by identity, and `[1]` in the lookup is a different array from the one stored. Overwriting a key keeps its original place, so the keys are `['a', 'b']`.
9. The first time, `counts[ch]` is `undefined`, and `undefined + 1` is `NaN`, so the tally becomes `NaN` and stays `NaN`. Correct: `counts[ch] = (counts[ch] ?? 0) + 1;` or `if (!Object.hasOwn(counts, ch)) { counts[ch] = 0; }` before adding; with a `Map`, `map.set(ch, (map.get(ch) ?? 0) + 1)`. For the first unique character: pass 1 builds the tally; pass 2 walks the text in order and returns the first character whose count is `1`.
10. `[['x'], ['x'], ['x']]`: `fill` puts the same array into all three slots, so there is one row with three names. Build separate rows with `Array.from({ length: 3 }, () => [])`, or with a loop that pushes a new `[]` each time. In `grid[a][b]`, `a` is the row and `b` the column. The transpose of 2 rows by 3 columns has 3 rows by 2 columns.
11. `a` is `[1, 2, 3]`: `b = a` copies the reference, not the array, so `a` and `b` are two names for one array. `const` only forbids pointing the name at something else; it does not lock the array's contents. `[1] === [1]` is `false`: two separate arrays, and `===` on arrays asks whether they are the same one. Only `g` changes the caller's array; `f` points its own parameter at a new array, and the caller's name still points at the old one.
12. `99`. The spread copies only the top level: the new outer array holds the same row arrays. Independent copies: `matrix.map((row) => [...row])` or `structuredClone(matrix)`. `push`, `sort` and `reverse` change the array they are called on; `slice`, `map` and `concat` return a new array.
13. `nums.map(double)` passes the function itself, and `map` calls it for each element. `nums.map(double())` calls `double` once with no argument first and passes whatever it returned (here `NaN`) as the callback, which fails with a `TypeError`. `[].reduce((sum, x) => sum + x)` throws `TypeError: Reduce of empty array with no initial value`; give a start value: `reduce((sum, x) => sum + x, 0)`. The `count` variable is declared inside the factory function but outside the function that is returned, so each call of the factory makes its own `count`.
14. 9 calls: `fib(4)` calls `fib(3)` and `fib(2)`; `fib(3)` calls `fib(2)` and `fib(1)`; and so on until every branch ends at a base case. The deepest stack is 4 calls: `fib(4)`, `fib(3)`, `fib(2)`, `fib(1)`. Fixes for a stack overflow: rewrite the recursion as a loop (with an array used as a stack if it branches), or change it so each call halves the problem and the depth stays small.
15. `[1, NaN, NaN]`: `map` passes the index as a second argument, so the calls are `parseInt('1', 0)`, `parseInt('2', 1)` and `parseInt('3', 2)`, and only the first is valid. `[NaN].indexOf(NaN)` is `-1` (it compares with `===`, and `NaN === NaN` is `false`); `[NaN].includes(NaN)` is `true`. With `var` there is one `i` for the whole loop, and it is `3` when the functions are called later, so the three results are `[3, 3, 3]`. With `let` each round has its own `i`, so the results are `[0, 1, 2]`.

A check of the numeric and printed answers above (verified by running it):

```js
const nums = [1, 2, 3];
for (let n of nums) {
  n = n * 2;
}
const a = [2, 2, 3];
for (let i = 0; i < a.length; i += 1) {
  if (a[i] === 2) {
    a.splice(i, 1);
  }
}
let calls = 0;
function fib(n) {
  calls += 1;
  return n < 2 ? n : fib(n - 1) + fib(n - 2);
}
fib(4);
const withVar = [];
for (var i = 0; i < 3; i += 1) {
  withVar.push(() => i);
}
console.log(JSON.stringify(nums), JSON.stringify(a), JSON.stringify([10, 9, 100, 1].sort()));
console.log(JSON.stringify(Object.keys({ b: 1, 2: 'x', a: 2, 1: 'y' })), new Set([1, 2, 2, '2']).size);
console.log(['1', '2', '3'].map(parseInt).join(' '), [NaN].indexOf(NaN), [NaN].includes(NaN));
console.log(calls, JSON.stringify(withVar.map((f) => f())), 'Zebra' < 'apple');
```

```output
[1,2,3] [2,3] [1,10,100,9]
["1","2","b","a"] 3
1 NaN NaN -1 true
9 [3,3,3] true
```

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** A read index visits every slot; a write index marks where the next kept element goes. Elements that stay are copied down to the write index, and at the end `length` cuts off the leftover tail. The function never builds a second array, and it never skips an element, because the loop does not remove anything while it walks:

```js
const assert = require('node:assert/strict');

function removeWhere(list, shouldRemove) {
  let write = 0;
  for (let read = 0; read < list.length; read += 1) {
    if (!shouldRemove(list[read])) {
      list[write] = list[read];
      write += 1;
    }
  }
  const removed = list.length - write;
  list.length = write;
  return removed;
}

const isEven = (x) => x % 2 === 0;

const values = [1, 2, 4, 5, 6, 7];
const sameArray = values;
assert.equal(removeWhere(values, isEven), 3);
assert.deepEqual(values, [1, 5, 7]);
assert.equal(sameArray, values);
assert.deepEqual(sameArray, [1, 5, 7]);

const twos = [2, 2, 3, 2];
assert.equal(removeWhere(twos, (x) => x === 2), 3);
assert.deepEqual(twos, [3]);

const odds = [1, 3];
assert.equal(removeWhere(odds, isEven), 0);
assert.deepEqual(odds, [1, 3]);

const everything = [2, 4, 6];
assert.equal(removeWhere(everything, isEven), 3);
assert.deepEqual(everything, []);

const empty = [];
assert.equal(removeWhere(empty, () => true), 0);
assert.deepEqual(empty, []);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** `Number.isFinite` is `false` for text, `NaN`, `Infinity` and `null`, so one guard throws out everything that is not a usable number. The best-so-far starts as `null` (a "nothing yet" marker), not as `0`, so all-negative input works. The tie rule is part of the comparison: equal distance and a bigger value (the positive one) wins. A `-0` is turned into a plain `0` at the end:

```js
const assert = require('node:assert/strict');

function closestToZero(values) {
  let best = null;
  for (const value of values) {
    if (!Number.isFinite(value)) {
      continue;
    }
    const distance = Math.abs(value);
    if (best === null || distance < Math.abs(best) || (distance === Math.abs(best) && value > best)) {
      best = value;
    }
  }
  if (best === 0) {
    return 0;
  }
  return best;
}

assert.equal(closestToZero([8, -3, 5, 3]), 3);
assert.equal(closestToZero([3, -3]), 3);
assert.equal(closestToZero([-4, -2, -9]), -2);
assert.equal(closestToZero(['1', NaN, 7]), 7);
assert.equal(closestToZero([NaN, Infinity]), null);
assert.equal(closestToZero([]), null);
assert.equal(closestToZero([null, '0']), null);
assert.equal(closestToZero([Infinity, 4]), 4);
assert.ok(Object.is(closestToZero([-0, 5]), 0));
assert.ok(Object.is(closestToZero([0, -0]), 0));
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** `slice()` makes a copy first, so the caller's array keeps its order. The comparator uses subtraction for the two number keys (never a boolean) and `localeCompare` for the text key; each `||` moves on to the next rule only when the previous one returned `0`:

```js
const assert = require('node:assert/strict');

function planDay(tasks) {
  return tasks.slice().sort(
    (a, b) => a.priority - b.priority || a.minutes - b.minutes || a.title.localeCompare(b.title),
  );
}

const tasks = [
  { title: 'Mail', priority: 10, minutes: 15 },
  { title: 'Gym', priority: 9, minutes: 60 },
  { title: 'Call', priority: 9, minutes: 15 },
];
const titles = (list) => list.map((task) => task.title);

assert.deepEqual(titles(planDay(tasks)), ['Call', 'Gym', 'Mail']);
assert.deepEqual(titles(tasks), ['Mail', 'Gym', 'Call']);
assert.notEqual(planDay(tasks), tasks);

const ties = [
  { title: 'Walk', priority: 2, minutes: 30 },
  { title: 'Bake', priority: 2, minutes: 30 },
  { title: 'Read', priority: 2, minutes: 10 },
];
assert.deepEqual(titles(planDay(ties)), ['Read', 'Bake', 'Walk']);
assert.deepEqual(planDay([]), []);
assert.deepEqual(titles(planDay([{ title: 'Only', priority: 1, minutes: 5 }])), ['Only']);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** `toLowerCase` normalises, `split(' ')` makes empty pieces for repeated spaces (they are skipped), and a `Set` answers "is this word ignored?" at once. The tally is a `Map` with `?? 0` for a first sighting. The pairs are sorted with a two-rule comparator and cut to `k` with `slice`:

```js
const assert = require('node:assert/strict');

function topWords(text, k, ignore = new Set()) {
  const counts = new Map();
  for (const piece of text.toLowerCase().split(' ')) {
    if (piece === '' || ignore.has(piece)) {
      continue;
    }
    counts.set(piece, (counts.get(piece) ?? 0) + 1);
  }
  const pairs = [...counts.entries()];
  pairs.sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
  return pairs.slice(0, k);
}

const sentence = 'the cat and The dog and THE bird';
assert.deepEqual(topWords(sentence, 2), [['the', 3], ['and', 2]]);
assert.deepEqual(topWords(sentence, 2, new Set(['the'])), [['and', 2], ['bird', 1]]);
assert.deepEqual(topWords('a  b   a', 1), [['a', 2]]);
assert.deepEqual(topWords('', 3), []);
assert.deepEqual(topWords('x y', 5), [['x', 1], ['y', 1]]);
assert.deepEqual(topWords('x y', 0), []);
assert.deepEqual(topWords('the the', 2, new Set(['the'])), []);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** The cell at row `r`, column `c` of the original lands in row `c`, column `rows - 1 - r` of the result. Each row of the result comes from its own `Array.from` call, so no two rows are the same array, and every cell is assigned, so there are no gaps. The original is only read:

```js
const assert = require('node:assert/strict');

function rotateRight(grid) {
  const rows = grid.length;
  if (rows === 0) {
    return [];
  }
  const cols = grid[0].length;
  const rotated = Array.from({ length: cols }, () => new Array(rows));
  for (let r = 0; r < rows; r += 1) {
    for (let c = 0; c < cols; c += 1) {
      rotated[c][rows - 1 - r] = grid[r][c];
    }
  }
  return rotated;
}

const grid = [
  [1, 2, 3],
  [4, 5, 6],
];
const result = rotateRight(grid);
assert.deepEqual(result, [[4, 1], [5, 2], [6, 3]]);
assert.deepEqual(grid, [[1, 2, 3], [4, 5, 6]]);
assert.notEqual(result[0], result[1]);
assert.notEqual(result[0], grid[0]);
assert.deepEqual(rotateRight([[1, 2, 3]]), [[1], [2], [3]]);
assert.deepEqual(rotateRight([[1], [2]]), [[2, 1]]);
assert.deepEqual(rotateRight([[7]]), [[7]]);
assert.deepEqual(rotateRight([]), []);
assert.deepEqual(rotateRight([[]]), []);
assert.deepEqual(rotateRight(rotateRight(rotateRight(rotateRight(grid)))), grid);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** The counter keeps `count` in the factory's own scope, so each `makeCounter()` call has a private box. The recursion has one base case that covers both 0 and 1 steps, and two recursive calls. Because `countWaysTracked` creates a fresh counter for every run, a second run starts from 0 and gives the same answer:

```js
const assert = require('node:assert/strict');

function makeCounter() {
  let count = 0;
  return {
    tick() {
      count += 1;
    },
    value() {
      return count;
    },
    reset() {
      count = 0;
    },
  };
}

function countWaysTracked(n) {
  if (!Number.isInteger(n) || n < 0) {
    throw new RangeError(`n must be a whole number of at least 0, got ${n}`);
  }
  const counter = makeCounter();
  function ways(steps) {
    counter.tick();
    if (steps < 2) {
      return 1;
    }
    return ways(steps - 1) + ways(steps - 2);
  }
  const total = ways(n);
  return { ways: total, calls: counter.value() };
}

const first = makeCounter();
const second = makeCounter();
first.tick();
first.tick();
second.tick();
assert.equal(first.value(), 2);
assert.equal(second.value(), 1);
first.reset();
assert.equal(first.value(), 0);
assert.equal(second.value(), 1);

assert.deepEqual(countWaysTracked(0), { ways: 1, calls: 1 });
assert.deepEqual(countWaysTracked(1), { ways: 1, calls: 1 });
assert.deepEqual(countWaysTracked(2), { ways: 2, calls: 3 });
assert.deepEqual(countWaysTracked(3), { ways: 3, calls: 5 });
assert.deepEqual(countWaysTracked(4), { ways: 5, calls: 9 });
assert.deepEqual(countWaysTracked(5), { ways: 8, calls: 15 });
assert.deepEqual(countWaysTracked(4), countWaysTracked(4));
assert.throws(() => countWaysTracked(-1), RangeError);
assert.throws(() => countWaysTracked(2.5), RangeError);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

For each task, award 2 points if all the examples give the right result, 2 if your edge cases (empty input, nothing matching, ties, invalid input, the original left unchanged where the task says so) behave like the key's, and 1 if you can trace your code by hand on one example. Add up Parts A and B and compare with the pass mark.

**Next:** [Phase 4: Complexity Analysis](../04-complexity-analysis/README.md)
