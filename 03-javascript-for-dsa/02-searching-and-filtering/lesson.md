# Searching and Filtering Arrays

> **Phase 3 · Topic 2 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md), which builds on [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Loops](../../01-javascript-fundamentals/07-loops/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Almost every program asks questions about a list:

- **Is** this username already taken? (a yes or no)
- **Where** is this song in the playlist? (a position)
- **Which** product has this barcode? (the item itself)
- **Which** emails are unread? **How many** are there? (several items, or a count)
- **Which** flight is the cheapest? (the best item)

All of these are answered by **searching**: looking at the elements one after another until the answer is known. Search engines, shopping filters and game inventories are built from the same few moves.

In DSA this is the base layer. Later topics replace a slow search with a faster one (sorting then **binary search** in Phase 6, hash tables in Phase 5), and you can only judge "faster" if you know what the plain search does and costs. Interview problems also hide searches inside bigger tasks: "find the first element that breaks the rule", "keep only the valid entries".

JavaScript ships ready-made tools: `find`, `findIndex`, `indexOf`, `includes`, `some`, `every`, `filter`. This lesson first builds each one **by hand** with a loop, so that nothing about them is magic, and then shows when to reach for the built-in.

## B. Prerequisites

- Arrays, `length`, indexes, `push`, `slice` and a callback handed to `filter` ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- `for` loops, `break`, and returning early from inside a loop ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- Arrow functions such as `(n) => n > 5` ([Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- Objects and reading a property such as `product.price` ([Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- Counters and "best so far" variables ([Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md)).
- Walking an array by index, and new array versus in place ([Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md)).

## C. Explanation from zero

### C1. Searching a row of lockers

Picture a corridor of numbered lockers, each holding one item, and a caretaker who must answer questions about them. The caretaker cannot see inside a locker from a distance, so the only method is to **open them one at a time, in order**, and stop as soon as the answer is known. That is a **linear search** (also called a **linear scan**): "linear" because the work grows in a straight line with the number of lockers.

Different questions need different answers, and each has a ready-made JavaScript tool:

| The question | Tool | What comes back | When no element fits |
|---|---|---|---|
| Is this exact value in the list? | `includes(value)` | `true` or `false` | `false` |
| Where is this exact value? | `indexOf(value)` | the position | `-1` |
| What is the first element that fits a rule? | `find(rule)` | the element | `undefined` |
| Where is the first element that fits a rule? | `findIndex(rule)` | the position | `-1` |
| Does at least one element fit the rule? | `some(rule)` | `true` or `false` | `false` |
| Do all elements fit the rule? | `every(rule)` | `true` or `false` | `false` (but `true` for an empty list) |
| Which elements fit the rule? | `filter(rule)` | a new array | `[]` |

The same family has `lastIndexOf`, `findLast` and `findLastIndex`, which start from the back. Two questions have no one-word tool: **how many** elements fit (use a counter, or `filter(rule).length`) and **which is the best** (largest, smallest, cheapest): you keep a "best so far" variable while scanning.

### C2. Stop as soon as you know

Asked "is there a locker holding a red book?", the caretaker can stop at the first red book, because one is enough. Asked "are all lockers empty?", the caretaker can stop at the first locker that is not. But "how many hold red books?" or "which holds the heaviest item?" means opening **every** locker, because any one of them could change the answer.

Leaving a scan early is an **early exit**. Inside a function it is a `return` in the middle of the loop:

| Question | Can stop early? | Stops when |
|---|---|---|
| first match, position of the first match | yes | the first match is seen |
| any (`some`, `includes`) | yes | the first match is seen |
| all (`every`) | yes | the first **non**-match is seen |
| all matches, a count, the best value | no | after the last element |

Let `n` be the number of elements. A scan that can stop early makes between 1 and `n` checks depending on where the answer sits, but in the worst case (the answer is last, or missing) it makes `n`, like a scan that never stops early. We write that as **O(n)**, read "order n": the work grows in step with the length. (Phase 4 teaches the notation properly.)

### C3. A rule is a yes-or-no function

A hand-written finder has a problem: the loop is the same every time, but the question changes ("the first even number", "the first word longer than five letters"). The way out is to **pass the question in**, written as a function that looks at **one element** and answers `true` or `false`. Such a function is called a **predicate**.

Think of a doorman with a card listing the entry rule. The routine never changes: look at each person in the queue, ask "does this person pass the rule on the card?", and act on the answer. Change the card and the same doorman checks something else.

```text
isEven    = (number) => number % 2 === 0       the card: "is it even?"
findFirst(numbers, isEven)                     the doorman walks the queue with that card
```

The built-ins `find`, `some`, `every` and `filter` work this way. The array lesson called a function handed to a method a **callback**; a predicate is a callback whose only job is to answer yes or no.

### C4. What "not found" looks like

A search can fail, and the answer must still be a value the caller can test:

- A position search returns `-1`. It cannot be a valid position, since positions start at 0.
- An element search returns `undefined`: "no element".
- A yes or no search returns `false`.
- A collecting search returns an empty array.

Careful with how you **test** these results. Position `0` is a real answer, yet in an `if` the number `0` counts as false, while `-1` counts as true. So `if (list.indexOf(x))` gets both cases backwards (Mistake 1). Compare explicitly: `list.indexOf(x) !== -1`. Likewise `find` can legitimately return `0` or `''`, so test `found !== undefined`, or use `findIndex`, where `-1` is always unambiguous.

### C5. Value equality, and why objects need a rule

`includes` and `indexOf` compare with `===`. For numbers, strings and booleans that means "the same value". For objects it means "the very same object in memory": two separate `{ name: 'Ana' }` objects are **not** equal. So a list of objects is searched with a rule on a field (`person.name === 'Ana'`) using `find`, `some` or `filter`, not with `includes`.

### C6. Filtering builds a new array

`filter` walks the whole array and **builds a new one** from the elements that pass. The original is untouched and the new array holds the **same** objects, not copies. To delete from the array itself you need the in-place techniques from the traversal lesson (backwards `splice`, or a read and a write index). Prefer the new array unless the task says "in place".

## D. Syntax and rules

### D1. The built-ins

| Call | The rule function receives | Notes |
|---|---|---|
| `items.includes(value)` | (no rule) | compares with `===`, but also finds `NaN` |
| `items.indexOf(value)` | (no rule) | compares with `===`, never finds `NaN` |
| `items.lastIndexOf(value)` | (no rule) | scans from the back, returns the position from the front |
| `items.find(rule)` | `(element, index, array)` | the first matching element, or `undefined` |
| `items.findIndex(rule)` | `(element, index, array)` | the first matching position, or `-1` |
| `items.findLast(rule)` | `(element, index, array)` | the last matching element, or `undefined` |
| `items.findLastIndex(rule)` | `(element, index, array)` | the last matching position, or `-1` |
| `items.some(rule)` | `(element, index, array)` | `true` at the first match |
| `items.every(rule)` | `(element, index, array)` | `false` at the first non-match |
| `items.filter(rule)` | `(element, index, array)` | new array, original order |

`includes` and `indexOf` also take a second argument, the position to start from: `items.indexOf(value, 3)` ignores slots 0 to 2. A rule may use only its first parameter. A rule written with `{ }` needs an explicit `return` (the trap from the arrays lesson).

### D2. The six hand-written shapes

Every search is a variation of one of these skeletons. The key idea is where the final `return` sits.

```text
first match            for each index: if rule(items[index]) -> return it
                       return "nothing" (undefined or -1)           <- AFTER the loop

last match             for each index from the BACK: if rule(items[index]) -> return it
                       return "nothing"

any (some)             for each index: if rule(items[index]) -> return true
                       return false                                 <- AFTER the loop

all (every)            for each index: if NOT rule(items[index]) -> return false
                       return true                                  <- AFTER the loop

collect (filter)       kept = []; for each index: if rule(items[index]) -> push
                       return kept

count or best so far   a variable updated inside the loop; return it AFTER the loop
```

### D3. Rules

1. **Exit early with `return` inside the loop only when the answer is now known.** For "any" that is the first match; for "all" it is the first non-match.
2. **The "nothing found" answer goes after the loop.** If a mismatch triggers a `return` inside the loop, the loop stops at element 0 (Mistake 2).
3. **A best-so-far variable starts from the first element**, not from `0`, after checking that the array is not empty (Mistake 3). Starting from `0` invents a winner that is not in the array.
4. **Ties:** `>` keeps the earliest of equal values and `>=` moves to the latest. State which you want.
5. **Empty arrays:** `some` gives `false`, `every` gives `true`, `find` gives `undefined`, `findIndex` gives `-1` and `filter` gives `[]`. `every` is `true` because "no element breaks the rule" is a true statement about no elements. When the question needs at least one element, check `length` first (Mistake 6).
6. **Test results explicitly:** `=== -1`, `!== -1`, `=== undefined`. Do not write `if (result)`.
7. **Searching only reads.** Do not change the array's length during a forward scan (the traversal lesson).

### D4. Choosing the tool and its cost

Use the table in section C1 to pick: an exact value (`includes`, `indexOf`), a rule (`find`, `findIndex`, `some`, `every`), or a collection of matches (`filter`). When the **last** match is wanted, use the backward twins `findLast`, `findLastIndex` and `lastIndexOf`. Counting and "the best by some measure" need a counter or a best-so-far loop.

Let `n` be the number of elements. Every tool above makes at most `n` checks (O(n) time) and needs O(1) extra space, except `filter`, which builds a result of `k` elements (O(k) space). Real engines may be quicker on small arrays, so treat "n checks" as the model.

## E. Code examples

Each example gives the problem, a plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js).

### Example 1: Finding a position by hand

**Problem in words.** Write `indexOfHand` (the position of a value, or `-1`) and `includesHand` (is it there?) without the built-ins. Use them on a guest list, and say how many comparisons each search needed.

**Plan.** Walk the indexes from 0. The moment a slot equals the target, return that index. If the loop ends, return `-1`. `includesHand` asks `indexOfHand` and checks the answer is not `-1`.

```js
function indexOfHand(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

function includesHand(items, target) {
  return indexOfHand(items, target) !== -1;
}

const guests = ['Ana', 'Ben', 'Cy', 'Di', 'Eli'];

const cyPosition = indexOfHand(guests, 'Cy');
console.log('Cy sits at position', cyPosition, 'after', cyPosition + 1, 'comparisons');

const zedPosition = indexOfHand(guests, 'Zed');
console.log('Zed gives', zedPosition, 'after', guests.length, 'comparisons');

console.log('Is Ben invited?', includesHand(guests, 'Ben'));
console.log('Is Zed invited?', includesHand(guests, 'Zed'));
```

```output
Cy sits at position 2 after 3 comparisons
Zed gives -1 after 5 comparisons
Is Ben invited? true
Is Zed invited? false
```

**Line by line.**

1. `return index` inside the loop is the early exit: for `'Cy'`, the slots `'Di'` and `'Eli'` are never looked at.
2. `return -1` is **after** the loop: it is reached only when every slot was checked and none matched.
3. A match at position `p` costs `p + 1` comparisons (positions start at 0), so `'Cy'` at position 2 cost 3. A miss costs `guests.length`, here 5: the worst case.
4. `includesHand` compares with `!== -1`, so a match at position 0 still counts as found.

### Example 2: One loop, any rule

**Problem in words.** Write `findHand`, `findIndexHand`, `someHand`, `everyHand` and `filterHand`, each taking a rule function. Run them on six temperatures with the rule "hotter than 30" and compare with the built-ins.

**Plan.** Each function has the same loop. They differ in what they return when the rule says `true` (the element, the index, `true`) and what they return after the loop (`undefined`, `-1`, `false`). `every` flips the test: it stops at the first element that fails. `filter` pushes into a new array instead of returning.

```js
function findHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return items[index];
    }
  }
  return undefined;
}

function findIndexHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return index;
    }
  }
  return -1;
}

function someHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return true;
    }
  }
  return false;
}

function everyHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (!rule(items[index], index)) {
      return false;
    }
  }
  return true;
}

function filterHand(items, rule) {
  const kept = [];
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      kept.push(items[index]);
    }
  }
  return kept;
}

const temperatures = [18, 25, 31, 22, 35, 12];
const isHot = (temperature) => temperature > 30;

console.log('find      :', findHand(temperatures, isHot), '| built-in:', temperatures.find(isHot));
console.log('findIndex :', findIndexHand(temperatures, isHot), '| built-in:', temperatures.findIndex(isHot));
console.log('some      :', someHand(temperatures, isHot), '| built-in:', temperatures.some(isHot));
console.log('every     :', everyHand(temperatures, isHot), '| built-in:', temperatures.every(isHot));
console.log('filter    :', filterHand(temperatures, isHot).join(' '), '| built-in:', temperatures.filter(isHot).join(' '));
console.log('above 99  :', findHand(temperatures, (t) => t > 99), findIndexHand(temperatures, (t) => t > 99));
```

```output
find      : 31 | built-in: 31
findIndex : 2 | built-in: 2
some      : true | built-in: true
every     : false | built-in: false
filter    : 31 35 | built-in: 31 35
above 99  : undefined -1
```

**Line by line.**

1. `rule` is an ordinary parameter that holds a function. `rule(items[index], index)` calls it with the element and its position, as the built-ins do.
2. `isHot` is the "card" from section C3. `findHand(temperatures, isHot)` passes the function itself, with no parentheses after `isHot`; `isHot()` would call it with nothing.
3. `find` stops at 31 (index 2) and never looks at 22, 35 or 12. `filterHand` cannot stop early, so it also finds 35.
4. `everyHand` returns `false` at the very first temperature, 18, because 18 is not hot.
5. With nothing above 99, `findHand` returns `undefined` and `findIndexHand` returns `-1` (section C4).

### Example 3: The best value in one pass

**Problem in words.** For a list of exam scores, find the highest, the lowest and the second highest **different** score in one pass. Return `null` for an empty list, and `null` for the second highest when there is only one distinct score.

**Plan.** Start `highest` and `lowest` from the first score, so they are real elements. A score that beats `highest` pushes the old `highest` down to runner-up. Otherwise a score below `highest` but above the runner-up becomes the runner-up. A score equal to `highest` changes nothing. Separately, update `lowest`.

```js
function summarizeScores(scores) {
  if (scores.length === 0) {
    return null;
  }
  let highest = scores[0];
  let lowest = scores[0];
  let secondHighest = null;
  for (let index = 1; index < scores.length; index++) {
    const score = scores[index];
    if (score > highest) {
      secondHighest = highest;
      highest = score;
    } else if (score < highest && (secondHighest === null || score > secondHighest)) {
      secondHighest = score;
    }
    if (score < lowest) {
      lowest = score;
    }
  }
  return { highest: highest, lowest: lowest, secondHighest: secondHighest };
}

console.log(summarizeScores([72, 95, 88, 95, 60]));
console.log(summarizeScores([-5, -2, -9]));
console.log(summarizeScores([4, 4]));
console.log(summarizeScores([]));
```

```output
{ highest: 95, lowest: 60, secondHighest: 88 }
{ highest: -2, lowest: -9, secondHighest: -5 }
{ highest: 4, lowest: 4, secondHighest: null }
null
```

**Line by line.**

1. The early `return null` protects `scores[0]`, which would be `undefined` on an empty array.
2. Starting from `scores[0]` makes the all-negative list `[-5, -2, -9]` work; starting `highest` at `0` would wrongly report `0`.
3. `null` in `secondHighest` means "no runner-up yet". The test `secondHighest === null ||` runs first, so the comparison `score > secondHighest` never meets a `null`.
4. When a new highest appears, the old one is saved into `secondHighest` **before** `highest` is overwritten.
5. A repeated `95` fails both tests (`95 > 95` and `95 < 95` are false), so duplicates of the top score do not become the runner-up.

### Example 4: Searching a list of objects

**Problem in words.** A shop keeps products as objects. Find a product by `id`, change its stock through the result, handle an id that does not exist, list the names of products that are in stock and cost at most 10, find the first sold-out position and answer two yes or no questions.

**Plan.** Use a rule on one property: `product.id === 'p3'`. Because `find` returns the same object that sits in the array, a change made through the result shows up in the array. Combine `filter` (keep) with `map` (take the names), and use `?.` for the missing case.

```js
const products = [
  { id: 'p1', name: 'Pen', price: 3, stock: 10 },
  { id: 'p2', name: 'Notebook', price: 8, stock: 0 },
  { id: 'p3', name: 'Ruler', price: 2, stock: 4 },
  { id: 'p4', name: 'Bag', price: 25, stock: 2 },
];

const ruler = products.find((product) => product.id === 'p3');
console.log(ruler);
console.log('same object as in the array?', ruler === products[2]);

ruler.stock = ruler.stock - 1;
console.log('stock seen through the array:', products[2].stock);

const missing = products.find((product) => product.id === 'p9');
console.log('missing:', missing, '| name:', missing?.name);

const affordableNames = products
  .filter((product) => product.stock > 0 && product.price <= 10)
  .map((product) => product.name);
console.log('in stock and at most 10:', affordableNames.join(', '));

const soldOutPosition = products.findIndex((product) => product.stock === 0);
console.log('first sold-out position:', soldOutPosition);
console.log('anything over 20?', products.some((product) => product.price > 20));
console.log('everything in stock?', products.every((product) => product.stock > 0));
```

```output
{ id: 'p3', name: 'Ruler', price: 2, stock: 4 }
same object as in the array? true
stock seen through the array: 3
missing: undefined | name: undefined
in stock and at most 10: Pen, Ruler
first sold-out position: 1
anything over 20? true
everything in stock? false
```

**Line by line.**

1. `find` returns the object, not a copy, so `ruler === products[2]` is `true`, and lowering `ruler.stock` changes `products[2].stock` too.
2. `find` returns `undefined` for the missing id. Reading `missing.name` would throw a `TypeError`; `missing?.name` gives `undefined` instead.
3. The `filter` rule joins two conditions with `&&`: both must hold. `map` then turns the kept products into names. `Notebook` (no stock) and `Bag` (price 25) are dropped.
4. `findIndex` answers 1 because the Notebook has `stock === 0`. `some` is `true` because the Bag costs 25, and `every` is `false` because the Notebook has no stock.

## F. Manual dry runs

### Dry run 1: `findIndexHand` stopping early

Trace `findIndexHand([18, 25, 31, 22, 35, 12], isHot)` from Example 2, where `isHot` means "above 30".

| Step | `index` | `items[index]` | `rule(...)` | Action |
|---|---|---|---|---|
| 1 | 0 | 18 | `false` | continue |
| 2 | 1 | 25 | `false` | continue |
| 3 | 2 | 31 | `true` | `return 2`, function ends |

Slots 3 to 5 (22, 35, 12) are never visited: 3 checks instead of 6. If the rule were `t > 99`, steps 1 to 6 would all say `false`, the loop would end, and the line after it would return `-1`.

### Dry run 2: The runner-up score

Trace `summarizeScores([72, 95, 88, 95, 60])` from Example 3.

| Step | `index` | `score` | What happens | `highest` | `secondHighest` | `lowest` |
|---|---|---|---|---|---|---|
| start | | | start from `scores[0]` | 72 | `null` | 72 |
| 1 | 1 | 95 | `95 > 72`: save 72, then take 95 | 95 | 72 | 72 |
| 2 | 2 | 88 | not above 95; `88 < 95` and `88 > 72` | 95 | 88 | 72 |
| 3 | 3 | 95 | not above 95; `95 < 95` is false: nothing | 95 | 88 | 72 |
| 4 | 4 | 60 | not above 95; `60 > 88` is false; `60 < 72` | 95 | 88 | 60 |
| end | 5 | | loop stops | 95 | 88 | 60 |

The second highest changed twice (72 then 88) and `lowest` changed once. No score is ever skipped, because none of these questions can be answered without seeing every element.

## G. Common mistakes

### Mistake 1: Using a position as a yes or no

**What you will see.** A guest who is first on the list is reported missing, and a guest who is not on the list is reported present:

```js
const guests = ['Ana', 'Ben', 'Cy'];
if (guests.indexOf('Ana')) {
  console.log('Ana is on the list');
} else {
  console.log('Ana is not on the list');
}
if (guests.indexOf('Zed')) {
  console.log('Zed is on the list');
}
```

```output
Ana is not on the list
Zed is on the list
```

**Why.** `indexOf('Ana')` is `0`, which an `if` treats as false, and `indexOf('Zed')` is `-1`, which an `if` treats as true. `find` has the same trap when it returns `0` or `''`.

**Fix.** Ask the real question: `guests.indexOf('Ana') !== -1`, or use `guests.includes('Ana')`.

### Mistake 2: Answering "no" at the first mismatch

**What you will see.** A hand-written `contains` that finds the first element but misses the others:

```js
function containsWrong(items, target) {
  for (const item of items) {
    if (item === target) {
      return true;
    } else {
      return false;
    }
  }
  return false;
}
console.log(containsWrong(['a', 'b', 'c'], 'c'));
console.log(containsWrong(['a', 'b', 'c'], 'a'));
```

```output
false
true
```

**Why.** The `else { return false; }` runs for the first element that does not match, so the function ends at slot 0 and never reaches `'c'`.

**Fix.** Delete the `else`. Keep `return true` inside the loop and a single `return false` after it.

### Mistake 3: Starting the best-so-far at 0

**What you will see.** A result that is not in the list:

```js
function coldestWrong(temperatures) {
  let coldest = 0;
  for (const temperature of temperatures) {
    if (temperature < coldest) {
      coldest = temperature;
    }
  }
  return coldest;
}
console.log(coldestWrong([4, 7, 2]));
```

```output
0
```

**Why.** No temperature in `[4, 7, 2]` is below `0`, so the made-up starting value wins. Tests with a negative number would pass, which hides the bug.

**Fix.** Check for an empty array, then start from `temperatures[0]` and loop from index 1.

### Mistake 4: Using `includes` on objects

**What you will see.** `false` even though the person is in the list:

```js
const people = [{ name: 'Ana' }, { name: 'Ben' }];
console.log(people.includes({ name: 'Ana' }));
console.log(people.some((person) => person.name === 'Ana'));
```

```output
false
true
```

**Why.** `includes` compares with `===`, and the object in the call is a brand-new object (section C5).

**Fix.** Write a rule on a field and use `some` (or `find`).

### Mistake 5: Using `filter` when you only need the first match

**What you will see.** The right answer, but all the work done:

```js
let checks = 0;
const isBig = (n) => {
  checks = checks + 1;
  return n > 10;
};
const numbers = [3, 12, 5, 40, 7, 8];

const viaFilter = numbers.filter(isBig)[0];
console.log(viaFilter, 'after', checks, 'checks');

checks = 0;
const viaFind = numbers.find(isBig);
console.log(viaFind, 'after', checks, 'checks');
```

```output
12 after 6 checks
12 after 2 checks
```

**Why.** `filter` cannot stop early, so it tests all six elements and builds an array, only for you to keep the first. `find` stops at the 12.

**Fix.** Use `find` or `findIndex` for "the first", and `some` for "is there any". Keep `filter` for "all of them".

### Mistake 6: Forgetting that `every` is true for an empty list

**What you will see.** A report that says "everyone passed" when nobody took the test:

```js
const submitted = [];
console.log(submitted.every((score) => score >= 50));
console.log(submitted.some((score) => score >= 50));
```

```output
true
false
```

**Why.** `every` is `true` unless it finds a counterexample, and an empty list has none (section D3, rule 5).

**Fix.** When the question means "at least one, and all", check `submitted.length > 0 && submitted.every(...)`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the answers

What do the last seven lines print? Predict before you run.

```js
const letters = ['b', 'a', 'd', 'a', 'c'];
const isA = (letter) => letter === 'a';
console.log(letters.find(isA));
console.log(letters.findIndex(isA));
console.log(letters.indexOf('z'));
console.log(letters.includes('d'));
console.log(letters.filter(isA).length);
console.log(letters.every(isA));
console.log(letters.findLastIndex(isA));
```

<details>
<summary>Check your answer</summary>

```text
a
1
-1
true
2
false
3
```

`find` returns the element `'a'` (not a position); `findIndex` returns the position of the **first** `'a'`, which is 1. `'z'` is absent, so `indexOf` gives `-1`. `'d'` is present. Two elements pass the rule, so the filtered array has length 2. `every` is `false` because `'b'` fails. `findLastIndex` starts from the back and finds the second `'a'` at position 3.

</details>

### Guided exercise 2: Fill in the template

Complete `lastIndexHand` so that it returns the position of the **last** occurrence of `target`, or `-1`. It must scan from the back and stop at the first hit it meets.

```js
function lastIndexHand(items, target) {
  // TODO: start at the last index, move down to 0, return the index on a match, otherwise -1
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function lastIndexHand(items, target) {
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

assert.equal(lastIndexHand(['a', 'b', 'a', 'c'], 'a'), 2);
assert.equal(lastIndexHand(['a', 'b'], 'z'), -1);
assert.equal(lastIndexHand([], 'a'), -1);
console.log('lastIndexHand works');
```

```output
lastIndexHand works
```

Scanning from the back means the first match seen is the last one in the array, so the function can stop at once. The loop must still reach index 0, so its test is `index >= 0`.

</details>

### Guided exercise 3: Choose the tool

Name the best built-in or technique for each task: (a) is `'cat'` in a list of words, (b) the first order above 100 dollars, (c) the position of the first empty string, (d) all the unread messages, (e) whether every password is at least 8 characters long, (f) the cheapest price.

<details>
<summary>Check your answer</summary>

- (a) `includes('cat')`: an exact value and a yes or no.
- (b) `find((order) => order > 100)`: the first element that fits a rule.
- (c) `findIndex((text) => text === '')` (or `indexOf('')`): a position.
- (d) `filter((message) => !message.read)`: all matches, as a new array.
- (e) `every((password) => password.length >= 8)`: all must pass, and it stops at the first failure.
- (f) A best-so-far loop starting from the first price. "Cheapest" compares elements with each other, so no one-element rule can express it.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with hand-written scans (membership, first and last match, filtering, any and all) and grow into searches over objects, tie rules, early-exit counting and small multi-step tasks.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. For **21 to 30**, write the "found" and "not found" results on paper first. For **31 to 50**, decide before coding whether the scan can stop early, what it returns when nothing matches, and what happens on an empty array.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write, without the built-ins, a loop that returns the first matching element, the first matching position, `true` for any match and `false` for any failure.
- [ ] I can say for any search question whether it can stop early and where its final `return` belongs.
- [ ] I can write a predicate and pass it to a hand-written finder and to `find`, `findIndex`, `some`, `every` and `filter`.
- [ ] I can state what each tool returns when nothing matches, including for an empty array.
- [ ] I can explain why `if (list.indexOf(x))` is wrong and write the correct test.
- [ ] I can find the largest, the smallest and the runner-up in one pass, including when every number is negative.
- [ ] I can say how `includes` and `indexOf` compare values and why objects need `find` or `some` with a field rule.
- [ ] I can search an array of objects by a field and change the found object through the result.
- [ ] I can say how many checks a scan makes in the best and worst case, with `n` defined.

## K. Revision

### Recap

A **linear search** opens the slots one by one. It can stop early for "first match" and "any" (at the first match) and for "all" (at the first non-match), but not for "all matches", a count or the best value. A **predicate** is a function that answers yes or no about one element; handing it to a hand-written loop or to `find`, `findIndex`, `some`, `every` and `filter` lets one loop answer many questions. "Not found" is `-1`, `undefined`, `false` or `[]` and must be tested explicitly. `filter` builds a new array.

### Rules to remember

- Return inside the loop only when the answer is known; return the "nothing found" value after the loop.
- A best-so-far starts from the first element, after an empty check, not from `0`.
- `>` keeps the first of equal values; `>=` takes the last.
- `find` gives an element or `undefined`, `findIndex` and `indexOf` give a position or `-1`, `some` and `includes` give `true` or `false`, `filter` gives an array.
- `every` on an empty array is `true`; `some` on an empty array is `false`.
- Test with `=== -1` or `!== -1`, never `if (position)`.
- `includes` and `indexOf` use `===`: use a field rule for objects.
- A scan makes at most `n` checks. Choose `find` over `filter` when you need only the first match.

### Self-test

**1.** What do `[5, 7].find((n) => n > 9)` and `[5, 7].findIndex((n) => n > 9)` return?

<details>
<summary>Answer</summary>

`undefined` and `-1`. Nothing matches, so each tool returns its "not found" value: no element, and no position.

</details>

**2.** Why does `function has(items, x) { for (const item of items) { if (item === x) { return true; } return false; } }` fail for `has([1, 2], 2)`?

<details>
<summary>Answer</summary>

The `return false` sits inside the loop, so it runs after checking the first element only. `1 === 2` is false, so the function answers `false` before it ever looks at `2`. Move `return false` after the loop.

</details>

**3.** What do `[].some((n) => n > 0)` and `[].every((n) => n > 0)` return, and why?

<details>
<summary>Answer</summary>

`false` and `true`. `some` needs one matching element and there are none. `every` fails only when it finds a counterexample, and an empty array contains none.

</details>

**4.** A scan of `n = 8` elements looks for the first element that satisfies a rule, and the match is at position 2. How many elements does the scan check? How many if nothing matches?

<details>
<summary>Answer</summary>

3 checks (positions 0, 1 and 2), because the scan stops at the match. With no match it checks all 8. In the worst case a scan checks `n` elements.

</details>

**5.** `const list = [{ id: 1 }, { id: 2 }];` Why does `list.includes({ id: 2 })` give `false`, and what should you write instead?

<details>
<summary>Answer</summary>

`includes` compares with `===`, and the object in the call is a new object, not the one stored in the list. Write `list.some((item) => item.id === 2)` (or `find` to get the object itself).

</details>

**Previous:** [Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md) · **Next:** [Sorting Basics with sort() and Comparators](../03-sorting-basics/lesson.md)
