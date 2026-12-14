# Arrays and Array Operations

> **Phase 1 · Topic 11 of 14 · Level 1 · Estimated time: 11 hours**
> **Prerequisites:** [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md), which builds on [Loops](../07-loops/lesson.md), [Functions](../09-functions/lesson.md) and [Strings and Template Literals](../05-strings-and-template-literals/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

So far a variable has held **one** value. Real programs hold **collections**: every song in a playlist, every item in a shopping cart, every score in a class. An **array** is an ordered list of values kept under a single name.

```js
const playlist = ['Intro', 'Sunrise', 'Echoes'];
playlist.push('Finale');
console.log(playlist.length);
console.log(playlist[2]);
```

```output
4
Echoes
```

Arrays are everywhere:

- **In real programs.** A chat window is an array of messages, a game keeps an array of enemies, a photo is an array of pixel colours, and the words of a sentence become an array when you split it.
- **In data structures and algorithms (DSA).** Arrays are the foundation. Searching and sorting work on arrays. Two pointers, sliding window and prefix sums are ways of walking along an array. Stacks, queues, heaps and hash tables are usually stored inside arrays, and dynamic programming fills arrays with answers. "You are given an array of numbers..." is the most common opening line in interviews.
- **In your habits.** Arrays teach three habits every programmer needs: counting from zero without slipping by one, knowing whether an operation changes a list or builds a new one, and noticing when two names refer to the same list.

## B. Prerequisites

- You can write a `for` loop with a counter and a stop condition ([Loops](../07-loops/lesson.md)).
- You can write and call a function with parameters and `return` ([Functions](../09-functions/lesson.md)), and read an arrow function such as `(x) => x * 2` ([Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md)).
- You know that a string has a `length` and that `'cat'[0]` gives `'c'` ([Strings and Template Literals](../05-strings-and-template-literals/lesson.md)).
- You know that `0` counts as "false" and `-1` as "true" inside an `if` ([Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md)).
- You can trace variables in a table ([Values and Variables](../01-values-and-variables/lesson.md)).

## C. Explanation from zero

### C1. One name, many slots

Imagine a school corridor with a row of lockers. Each locker holds one thing and has a number painted on its door, so you ask for "locker 2", not "the locker with Maya's scarf". An egg carton is the same idea: a row of slots, each holding one egg. An array is a row of numbered slots in the computer's memory.

```text
index:      0      1      2      3
         +------+------+------+------+
scores   |  90  |  75  |  82  |  64  |
         +------+------+------+------+
```

Four words to learn:

- an **array** is the whole row;
- an **element** is one value stored in a slot (here `90` is an element);
- an **index** (plural *indexes*) is a slot's number;
- the **length** is how many elements the array holds (here 4).

**Indexes start at 0, not 1.** An index says how many steps you are from the start of the row: the first slot is zero steps away, so it is slot 0, and the second is slot 1. Think of a ruler, whose first mark is 0. The consequence to never forget: **the last slot of an array with `length` elements has index `length - 1`**. Four elements live at indexes 0 to 3, and there is no index 4. Mixing up "how many" with "which number is last" is the famous off-by-one mistake.

### C2. Reading and changing one slot

Write the array's name and the index in square brackets to **read** a slot. Put that on the left of `=` to **change** it:

```js
const scores = [90, 75, 82, 64];
console.log(scores[0]);
console.log(scores[3]);
scores[1] = 99;
console.log(scores);
console.log(scores[4]);
```

```output
90
64
[ 90, 99, 82, 64 ]
undefined
```

`console.log` shows an array inside square brackets with commas. The last line is a warning: asking for a slot that does not exist (`scores[4]`) is **not an error**. JavaScript quietly hands back `undefined`, and `scores[-1]` does the same, because negative numbers are not slots. That silence causes many bugs, so be suspicious whenever `undefined` or `NaN` appears.

### C3. The variable holds a tag, not the lockers

Until now a variable box held its value directly. An array is different: the row of slots lives elsewhere in memory, and the variable box holds a **reference**, which is like a ticket saying where that row is.

```text
variable box                 the array, somewhere in memory
+----------+                 index:   0      1      2
|  scores  |  ----------->          [ 90  |  75  |  82 ]
+----------+
```

The consequence is the most important idea in this lesson. Copying a variable copies the **ticket**, not the row:

```js
const original = [1, 2, 3];
const alias = original;
alias.push(4);
console.log(original);
```

```output
[ 1, 2, 3, 4 ]
```

```text
original ---+
            +--->  [ 1 | 2 | 3 | 4 ]     one array, two labels
alias    ---+
```

Changing the array through `alias` changed what `original` sees, because there is only one array. Think of a shared online document: pasting its link into a message does not copy the document, and everyone with the link edits the same file. A separate array needs an explicit copy, like "File, then Make a copy". For arrays that is `slice()` (section D4):

```text
original --->  [ 1 | 2 | 3 ]
copy     --->  [ 1 | 2 | 3 ]       two arrays with the same contents
```

A `const` array can still change. `const` seals the **box that holds the ticket**: you may not point `original` at a different array, but you may change what is inside the array it points to.

### C4. Two families of methods: change the array, or hand back a new one

A **method** is a function that belongs to a value and is called with a dot: `playlist.push('Finale')` means "playlist, add this at the end". Array methods come in two families, and mixing them up is the number one array bug:

| Family | What it does | Examples |
|---|---|---|
| **Changes the array** (also called *mutating*, or working **in place**) | alters the very array you called it on | `push`, `pop`, `shift`, `unshift`, `splice`, `reverse` |
| **Leaves the array alone** | builds and hands back something new (another array, a string, a number or a boolean) | `slice`, `concat`, `map`, `filter`, `join`, `indexOf`, `includes` |

Before using a method, ask: "does this change my list, or give me a new one?" Section D3 has the full table.

### C5. Visiting every element

To process a whole array you loop over it. Picture walking down the corridor and opening each locker in order. There are two ways to write it:

```js
const colors = ['red', 'green', 'blue'];

for (let index = 0; index < colors.length; index++) {
  console.log(index, colors[index]);
}

for (const color of colors) {
  console.log(color);
}
```

```output
0 red
1 green
2 blue
red
green
blue
```

- The **index loop** counts `index` from 0 and stops when `index < colors.length` is false. It does not run for 3, because slot 3 does not exist. Use it when you need the position, or when you need to change slots.
- The **`for...of` loop** hands you each element directly, in order, and keeps no counter. Use it when you only need the values. The `const` is fine because every pass creates a fresh box.

### C6. Handing a recipe to a method: callbacks

Imagine a conveyor belt of items and three machines. The **map** machine changes each item and puts the changed items on a new belt of the same length. The **filter** machine is an inspector who lets some items through and rejects the rest, so the new belt may be shorter. The **forEach** machine does something for each item, such as stamping it, and puts nothing on a new belt.

You give each machine its instruction as a small function, called a **callback**: a function you hand to another function so that it can call it for you, once per element. Arrow functions are perfect for this:

```js
const prices = [5, 12, 8, 20];

const doubled = prices.map((price) => price * 2);
const expensive = prices.filter((price) => price > 10);
prices.forEach((price) => {
  console.log('Price:', price);
});

console.log(doubled);
console.log(expensive);
console.log(prices);
```

```output
Price: 5
Price: 12
Price: 8
Price: 20
[ 10, 24, 16, 40 ]
[ 12, 20 ]
[ 5, 12, 8, 20 ]
```

`(price) => price * 2` reads "given a price, hand back the price times two"; the machine calls it with each element in turn. `map` and `filter` build new arrays, and `prices` is unchanged.

## D. Syntax and rules

### D1. Creating an array, character by character

```js
const scores = [90, 75, 82];
```

1. `const scores` creates a sealed box holding the ticket to the array.
2. `[` and `]` mark where the array starts and ends.
3. The elements go between them, **separated by commas**: `90`, `75`, `82`.
4. `;` ends the statement.

An empty array is `[]` (an empty egg carton, the usual starting point for building a list). Elements may be any values, even other arrays; this course keeps each array to one kind of value, which is easier to reason about. Long arrays may be spread over several lines.

To ask "is this value an array?" use `Array.isArray(value)`. `typeof` is no help, because it answers `'object'` for arrays (a special kind of object, the topic of the next lesson).

### D2. Index, length, and the rules around them

| You write | It means | Result for `[90, 75, 82]` |
|---|---|---|
| `scores[0]` | read the first element | `90` |
| `scores[scores.length - 1]` | read the last element | `82` |
| `scores[1] = 99` | replace the element at index 1 | array becomes `[90, 99, 82]` |
| `scores.length` | how many elements | `3` |
| `scores[3]` | a slot that does not exist | `undefined` |

- An index is a whole number from `0` to `length - 1`.
- `length` has **no parentheses**: it is a fact the array stores, not an action. Actions such as `push(...)` do have them.
- To add to the end use `push`, not `scores[10] = 5`, which would leave empty gaps in between.
- Newer JavaScript also has `scores.at(-1)` for the last element. This course writes `scores[scores.length - 1]` because the same arithmetic is needed everywhere else.

### D3. Methods that change the array, and methods that do not

Take `const a = [10, 20, 30];` as the starting point for each row. The "Changes `a`?" column is the one to memorise.

| Call | Changes `a`? | Gives back | `a` afterwards |
|---|---|---|---|
| `a.push(40)` | **yes** | the new length, `4` | `[10, 20, 30, 40]` |
| `a.pop()` | **yes** | the removed last element, `30` | `[10, 20]` |
| `a.unshift(5)` | **yes** | the new length, `4` | `[5, 10, 20, 30]` |
| `a.shift()` | **yes** | the removed first element, `10` | `[20, 30]` |
| `a.splice(1, 1)` | **yes** | an array of the removed elements, `[20]` | `[10, 30]` |
| `a.reverse()` | **yes** | the same array `a` (not a copy) | `[30, 20, 10]` |
| `a.slice(1)` | no | a new array, `[20, 30]` | `[10, 20, 30]` |
| `a.concat([40])` | no | a new array, `[10, 20, 30, 40]` | `[10, 20, 30]` |
| `a.map(...)`, `a.filter(...)` | no | a new array | `[10, 20, 30]` |
| `a.join('-')` | no | the string `'10-20-30'` | `[10, 20, 30]` |
| `a.indexOf(20)` | no | the position, `1` (or `-1`) | `[10, 20, 30]` |
| `a.includes(20)` | no | `true` or `false` | `[10, 20, 30]` |
| `a.forEach(...)` | no | `undefined` | `[10, 20, 30]` |

Two small facts: `pop` and `shift` on an empty array give back `undefined` and change nothing. And `shift`/`unshift` work at the front, so every other element moves one slot; on a very long array that costs more than `push`/`pop` at the end (later topics measure how much). Another mutating method, `sort`, has its own topic.

### D4. `slice` and `splice`

The two names differ by one letter and behave very differently.

**`slice(start, end)`** copies a section into a new array. It takes elements from index `start` up to but **not including** index `end`, and leaves the original alone.

```js
const letters = ['a', 'b', 'c', 'd', 'e'];
console.log(letters.slice(1, 3));
console.log(letters.slice(2));
console.log(letters.slice(-2));
console.log(letters.slice());
```

```output
[ 'b', 'c' ]
[ 'c', 'd', 'e' ]
[ 'd', 'e' ]
[ 'a', 'b', 'c', 'd', 'e' ]
```

Leaving out `end` means "to the end". A **negative** number counts from the end (`-2` means "two from the end"). With no arguments, `slice()` is a full copy, the separate array promised in section C3. Because `end` is not included, `slice(1, 3)` returns exactly `3 - 1 = 2` elements.

**`splice(start, deleteCount, item1, item2, ...)`** changes the original: starting at `start` it removes `deleteCount` elements, inserts the given items in their place, and returns the removed elements in an array.

| Call on `['a', 'b', 'c', 'd']` | Effect | Returns | Array afterwards |
|---|---|---|---|
| `splice(1, 2)` | remove 2 elements from index 1 | `['b', 'c']` | `['a', 'd']` |
| `splice(1, 0, 'x')` | remove nothing, insert `'x'` at index 1 | `[]` | `['a', 'x', 'b', 'c', 'd']` |
| `splice(1, 1, 'x')` | replace the element at index 1 | `['b']` | `['a', 'x', 'c', 'd']` |

A memory aid: **slice** serves a slice of cake and the cake stays whole; **splice** cuts the cake and glues something in, so the cake changes.

### D5. `concat`, `join`, `split`, `indexOf`, `includes`

- **`first.concat(second)`** returns a new array: the elements of `first` followed by the elements of `second`. Neither original changes.
- **`array.join(separator)`** glues the elements into one string with `separator` between them. `['a', 'b'].join('-')` is `'a-b'`; `join('')` glues with nothing between; with no argument the separator is a comma.
- **`text.split(separator)`** is a **string** method that goes the other way: it cuts the string at every separator and returns an array of the pieces. `'a-b-c'.split('-')` is `['a', 'b', 'c']`, and `'cat'.split('')` is `['c', 'a', 't']`.
- **`array.indexOf(value)`** returns the index of the **first** element strictly equal (`===`) to `value`, or **`-1`** if there is none. `-1` is used because it can never be a real index.
- **`array.includes(value)`** answers `true` or `false`.

```js
const names = ['Maya', 'Omar', 'Lena'];
console.log(names.indexOf('Omar'), names.indexOf('Zed'));
console.log(names.includes('Lena'), names.includes('lena'));
console.log(names.join(' & '));
console.log('2024-05-17'.split('-'));
```

```output
1 -1
true false
Maya & Omar & Lena
[ '2024', '05', '17' ]
```

Because the comparison is strict, `'lena'` does not match `'Lena'`, and the number `5` does not match the string `'5'`.

### D6. The three callback methods

| Method | Callback receives | Callback should return | Method returns |
|---|---|---|---|
| `array.map(callback)` | `(element, index)` | the **new value** for that slot | a new array, **same length** |
| `array.filter(callback)` | `(element, index)` | `true` to keep, `false` to drop | a new array, **same length or shorter** |
| `array.forEach(callback)` | `(element, index)` | nothing needed | `undefined` |

The `index` parameter is optional; leave it out when you do not need it. Remember the two arrow-function shapes from the previous lesson. With no braces, the value of the expression is returned automatically: `(n) => n * 2`. With braces you must write `return` yourself: `(n) => { return n * 2; }`.

### D7. Comparing arrays

`===` on arrays asks "are these **the very same array**?" (same ticket), not "do they hold the same things?". Two separately created arrays are never `===`, even with identical contents. To compare contents, compare the lengths and then each element in a loop, or in tests use `assert.deepEqual(actual, expected)`, which compares element by element.

```js
const first = [1, 2, 3];
const second = [1, 2, 3];
const sameTicket = first;
console.log(first === second);
console.log(first === sameTicket);
console.log(Array.isArray(first), typeof first);
```

```output
false
true
true object
```

For the same reason `assert.equal([1, 2], [1, 2])` fails; use `assert.deepEqual` for arrays. It behaves like `equal` for numbers and strings and walks through arrays element by element.

### D8. The standard loop patterns

Most array tasks use one of these shapes, each with an **accumulator** (a variable that collects the answer):

```text
SUM       total = 0;            for each element: total = total + element
COUNT     count = 0;            for each element: if it matches, count = count + 1
LARGEST   largest = first element;   for each other element: if it is bigger, largest = it
BUILD     result = [];          for each element: result.push(something made from it)
```

Two details matter. A **sum** starts at 0 because adding zero changes nothing. A **largest** starts from the first element, not from 0, because a list of negative numbers has no element bigger than 0. And always ask what an **empty array** should give: the average of no numbers is `0 / 0`, which is `NaN`, so decide what to return before dividing.

## E. Code examples

Each example gives the problem, a plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: A shopping list

**Problem in words.** Start a list of three items, read the first and last, replace one, add and remove at both ends, and see what a missing slot gives.

**Plan.** Create the array, print facts about it, then change it one method at a time, keeping the removed values.

```js
const shoppingList = ['milk', 'eggs', 'bread'];
console.log(shoppingList);
console.log('Items:', shoppingList.length);
console.log('First:', shoppingList[0]);
console.log('Last:', shoppingList[shoppingList.length - 1]);

shoppingList[1] = 'butter';
shoppingList.push('apples');
const bought = shoppingList.shift();
shoppingList.unshift('coffee');
const outOfStock = shoppingList.pop();

console.log('bought:', bought);
console.log('outOfStock:', outOfStock);
console.log(shoppingList);
console.log('Index 9 holds:', shoppingList[9]);
```

```output
[ 'milk', 'eggs', 'bread' ]
Items: 3
First: milk
Last: bread
bought: milk
outOfStock: apples
[ 'coffee', 'butter', 'bread' ]
Index 9 holds: undefined
```

**Line by line.**

1. `const shoppingList = [...]` creates the array of three strings (indexes 0, 1, 2).
2. The first four `console.log` lines print the array, its length (3), the element at index 0, and the element at index `3 - 1 = 2`.
3. `shoppingList[1] = 'butter';` replaces `'eggs'`, and `push('apples')` adds at the end: `milk, butter, bread, apples`.
4. `shift()` removes the first element and gives it back, so `bought` holds `'milk'`.
5. `unshift('coffee')` adds at the front, and `pop()` removes the last element, so `outOfStock` holds `'apples'`.
6. The final lines print the saved values, the list, and the quiet `undefined` for a slot that does not exist.

### Example 2: Sum, average and highest score

**Problem in words.** Given a class's scores, write helpers for the sum and the largest value, then print the average and report who beat it.

**Plan.** `sumOf` uses SUM with `for...of`. `largestOf` uses LARGEST with an index loop starting at 1, because the first element is already the starting candidate. The average is the sum divided by the length.

```js
function sumOf(numbers) {
  let total = 0;
  for (const number of numbers) {
    total = total + number;
  }
  return total;
}

function largestOf(numbers) {
  let largest = numbers[0];
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  return largest;
}

const scores = [72, 95, 88, 61];
const average = sumOf(scores) / scores.length;
console.log('Sum:', sumOf(scores));
console.log('Average:', average);
console.log('Highest:', largestOf(scores));

for (let index = 0; index < scores.length; index++) {
  if (scores[index] > average) {
    console.log('Student', index, 'beat the average with', scores[index]);
  }
}
```

```output
Sum: 316
Average: 79
Highest: 95
Student 1 beat the average with 95
Student 2 beat the average with 88
```

**Line by line.**

1. `sumOf` starts `total` at 0 and adds each element, then returns it.
2. `largestOf` takes `numbers[0]` as the best so far, then compares each later element and keeps the bigger one.
3. `average` is `316 / 4 = 79`.
4. The last loop needs the **position** (to say which student), so it uses an index loop, and prints only elements above 79: 95 at index 1 and 88 at index 2.

### Example 3: Change the caller's array, or return a new one

**Problem in words.** Add bonus points to every score in two ways: one function changes the array it was given, the other returns a new array and leaves the original alone.

**Plan.** An array passed to a function arrives as a **copy of the ticket**, so the function sees the caller's real array. The first function changes slots through that ticket; the second builds a fresh array with BUILD.

```js
function addBonusInPlace(scores, bonus) {
  for (let index = 0; index < scores.length; index++) {
    scores[index] = scores[index] + bonus;
  }
}

function withBonus(scores, bonus) {
  const result = [];
  for (const score of scores) {
    result.push(score + bonus);
  }
  return result;
}

const original = [50, 60, 70];
const newScores = withBonus(original, 5);
console.log('original after withBonus:', original);
console.log('newScores:', newScores);

addBonusInPlace(original, 10);
console.log('original after addBonusInPlace:', original);
```

```output
original after withBonus: [ 50, 60, 70 ]
newScores: [ 55, 65, 75 ]
original after addBonusInPlace: [ 60, 70, 80 ]
```

**Line by line.**

1. `addBonusInPlace` writes `scores[index] = scores[index] + bonus` for every slot. It returns nothing, because its job is the change itself.
2. `withBonus` starts with an empty array `result`, pushes each score plus the bonus, and returns it. The input is only read.
3. After `withBonus`, `original` is still `[50, 60, 70]` and `newScores` is a separate array.
4. After `addBonusInPlace(original, 10)`, `original` is `[60, 70, 80]`, even though the function returned nothing.

A function that changes its input surprises callers who did not expect it. Say so in its name or description, and prefer returning a new array unless changing in place is the point.

### Example 4: In place or new array?

**Problem in words.** Run `slice`, `concat`, `slice().reverse()`, `splice` and `reverse` on one array, printing the array after each call, to see which ones change it.

**Plan.** Keep one array, `letters`, and print it beside every result.

```js
const letters = ['a', 'b', 'c', 'd', 'e'];

const firstTwo = letters.slice(0, 2);
console.log('slice(0, 2):', firstTwo, 'letters:', letters);

const longer = letters.concat(['f']);
console.log('concat:', longer, 'letters:', letters);

const reversedCopy = letters.slice().reverse();
console.log('copy reversed:', reversedCopy, 'letters:', letters);

const cutOut = letters.splice(1, 2);
console.log('splice(1, 2) gave:', cutOut, 'letters:', letters);

letters.reverse();
console.log('after reverse():', letters);
```

```output
slice(0, 2): [ 'a', 'b' ] letters: [ 'a', 'b', 'c', 'd', 'e' ]
concat: [ 'a', 'b', 'c', 'd', 'e', 'f' ] letters: [ 'a', 'b', 'c', 'd', 'e' ]
copy reversed: [ 'e', 'd', 'c', 'b', 'a' ] letters: [ 'a', 'b', 'c', 'd', 'e' ]
splice(1, 2) gave: [ 'b', 'c' ] letters: [ 'a', 'd', 'e' ]
after reverse(): [ 'e', 'd', 'a' ]
```

**Line by line.**

1. `slice(0, 2)` copies indexes 0 and 1. `letters` is untouched.
2. `concat(['f'])` builds a longer array. `letters` is untouched.
3. `letters.slice()` makes a full copy, and `reverse()` flips **the copy**. That is how to get a reversed array while keeping the original.
4. `splice(1, 2)` removes two elements starting at index 1 and gives them back; `letters` is now `a, d, e`.
5. `reverse()` called directly flips `letters` itself.

## F. Manual dry runs

### Dry run 1: Finding the largest value

Trace `largestOf([72, 95, 88, 61])` from Example 2. The loop starts at index 1.

| Step | `index` | `numbers[index]` | Is it bigger than `largest`? | `largest` afterwards |
|---|---|---|---|---|
| start | (none) | (none) | | 72 (`numbers[0]`) |
| 1 | 1 | 95 | 95 > 72, yes | 95 |
| 2 | 2 | 88 | 88 > 95, no | 95 |
| 3 | 3 | 61 | 61 > 95, no | 95 |
| end | 4 | (none) | `4 < 4` is false, the loop stops | 95 |

The function returns 95. The loop never reads `numbers[4]`.

### Dry run 2: An array through a series of method calls

```js
const line = ['Ana', 'Ben', 'Cy'];
console.log(line.push('Di'), line);
console.log(line.shift(), line);
console.log(line.unshift('Eli'), line);
console.log(line.pop(), line);
console.log(line.splice(1, 1, 'Zed'), line);
```

```output
4 [ 'Ana', 'Ben', 'Cy', 'Di' ]
Ana [ 'Ben', 'Cy', 'Di' ]
4 [ 'Eli', 'Ben', 'Cy', 'Di' ]
Di [ 'Eli', 'Ben', 'Cy' ]
[ 'Ben' ] [ 'Eli', 'Zed', 'Cy' ]
```

| Call | What it does | Gives back | `line` afterwards |
|---|---|---|---|
| (start) | | | `['Ana', 'Ben', 'Cy']` |
| `push('Di')` | adds at the end | 4 (new length) | `['Ana', 'Ben', 'Cy', 'Di']` |
| `shift()` | removes the first | `'Ana'` | `['Ben', 'Cy', 'Di']` |
| `unshift('Eli')` | adds at the front | 4 (new length) | `['Eli', 'Ben', 'Cy', 'Di']` |
| `pop()` | removes the last | `'Di'` | `['Eli', 'Ben', 'Cy']` |
| `splice(1, 1, 'Zed')` | replaces index 1 | `['Ben']` (removed) | `['Eli', 'Zed', 'Cy']` |

Each call acts on whatever the previous calls left behind, so when predicting by hand, write the array again after every call.

### Dry run 3: Two names for one array during a function call

Trace `addBonusInPlace(original, 10)` from Example 3, where `original` is `[50, 60, 70]`.

```text
1. Before the call:        original --->  [ 50 | 60 | 70 ]

2. The call starts, and
   the parameter scores
   receives a copy of
   the ticket:             original ---+
                                       +--->  [ 50 | 60 | 70 ]
                           scores   ---+

3. The loop runs three
   times, writing through
   scores:                 original ---+
                                       +--->  [ 60 | 70 | 80 ]
                           scores   ---+

4. The call ends and
   scores disappears:      original --->  [ 60 | 70 | 80 ]
```

The array was never copied. Step 3 changed the one real array, so step 4 shows the change under the name the caller still owns.

## G. Common mistakes

### Mistake 1: Reading one slot past the end

**What you will see.** No error, just `NaN` or `undefined`:

```js
const scores = [10, 20, 30];
let total = 0;
for (let index = 0; index <= scores.length; index++) {
  total = total + scores[index];
}
console.log(total);
```

```output
NaN
```

**Why.** `<=` lets the loop run with `index` equal to 3, but the last slot is 2. `scores[3]` is `undefined`, and `60 + undefined` is `NaN`. The same slip happens with `scores[scores.length]`.

**Fix.** Use `index < scores.length`, and remember: the last index is `length - 1`.

### Mistake 2: Using what a changing method hands back

**What you will see.** A number where you expected an array, or an "extra" array that is the original:

```js
const numbers = [1, 2, 3];
const newLength = numbers.push(4);
const flipped = numbers.reverse();
console.log(newLength);
console.log(flipped);
console.log(flipped === numbers);
```

```output
4
[ 4, 3, 2, 1 ]
true
```

**Why.** `push` returns the new **length**, not the array. `reverse()` flips the original array **and** returns that same array, so `flipped` is not a copy and `numbers` has changed too.

**Fix.** Check the table in D3. To keep the original, flip a copy: `numbers.slice().reverse()`.

### Mistake 3: Mixing up `slice` and `splice`

**What you will see.** A list that shrinks when you only wanted to look, or a "removal" that removes nothing.

```js
const items = ['a', 'b', 'c', 'd'];
const lastTwo = items.splice(-2);
console.log(lastTwo);
console.log(items);
```

```output
[ 'c', 'd' ]
[ 'a', 'b' ]
```

**Why.** `splice(-2)` removes the last two elements from `items`; the function that wanted a peek has damaged the list. `slice(-2)` would have returned the same two elements and left `items` whole.

**Fix.** Use `slice` to read a section, `splice` only when you mean to change the array. Both letters matter: slice has no `p`, so it cannot "put" anything back.

### Mistake 4: Comparing arrays with `===`

**What you will see.** `false` for lists that look identical, or a failing test:

```js
console.log([1, 2, 3] === [1, 2, 3]);
```

```output
false
```

**Why.** Each array literal makes a new array with a new ticket, and `===` compares tickets (section D7).

**Fix.** Compare lengths and elements in a loop, or use `assert.deepEqual(actual, expected)` in tests.

### Mistake 5: Treating `indexOf` as a yes-or-no answer

**What you will see.** The found item is reported missing, and the missing item is reported found:

```js
const names = ['Maya', 'Omar'];
if (names.indexOf('Maya')) {
  console.log('Maya found');
} else {
  console.log('Maya not found');
}
if (names.indexOf('Zed')) {
  console.log('Zed found');
} else {
  console.log('Zed not found');
}
```

```output
Maya not found
Zed found
```

**Why.** `indexOf` returns a position. Maya is at index `0`, which counts as "false" in an `if`; Zed is missing, so the answer is `-1`, which counts as "true".

**Fix.** Ask the question you mean: `names.includes('Maya')`, or `names.indexOf('Maya') !== -1` when you also need the position.

### Mistake 6: A callback with braces and no `return`

**What you will see.** An array full of `undefined`:

```js
const doubled = [1, 2, 3].map((number) => { number * 2; });
console.log(doubled);
```

```output
[ undefined, undefined, undefined ]
```

**Why.** With braces, the arrow function runs its lines and hands back nothing unless you write `return`. The `number * 2` is worked out and thrown away.

**Fix.** Drop the braces, `(number) => number * 2`, or write `{ return number * 2; }`.

### Mistake 7: Removing elements while looping forward

**What you will see.** Some matching elements survive:

```js
const numbers = [2, 2, 3];
for (let index = 0; index < numbers.length; index++) {
  if (numbers[index] === 2) {
    numbers.splice(index, 1);
  }
}
console.log(numbers);
```

```output
[ 2, 3 ]
```

**Why.** After the first `2` at index 0 is removed, the second `2` slides into index 0, but the loop moves on to index 1 and never looks at it.

**Fix.** Loop **backwards** (`index` from `length - 1` down to `0`), so removals never move the elements still to be visited, or build a new array with `filter`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Write the array after every line.

```js
const box = ['pen', 'cup', 'book'];
box[1] = 'lamp';
box.push('key');
const taken = box.shift();
console.log(taken, box, box.length);
```

<details>
<summary>Check your answer</summary>

It prints `pen [ 'lamp', 'book', 'key' ] 3`.

| Line | `box` afterwards |
|---|---|
| `box[1] = 'lamp';` | `['pen', 'lamp', 'book']` |
| `box.push('key');` | `['pen', 'lamp', 'book', 'key']` |
| `const taken = box.shift();` | `['lamp', 'book', 'key']`, and `taken` is `'pen'` |

`length` is read last, after the shift, so it is 3.

</details>

### Guided exercise 2: Fix the damaged list

`lastTwo` should hand back the last two elements and leave `items` alone, but a test shows `items` has shrunk. Fix it.

```js
function lastTwo(items) {
  return items.splice(-2);
}
```

<details>
<summary>Check your answer</summary>

`splice` removes elements from the array it is called on. To read a section without changing anything, use `slice`:

```js
const assert = require('node:assert/strict');

function lastTwo(items) {
  return items.slice(-2);
}

const items = ['a', 'b', 'c', 'd'];
assert.deepEqual(lastTwo(items), ['c', 'd']);
assert.deepEqual(items, ['a', 'b', 'c', 'd']);
assert.deepEqual(lastTwo(['x']), ['x']);
console.log('lastTwo works');
```

```output
lastTwo works
```

The third test shows that `slice(-2)` on a one-element array returns what is there instead of failing.

</details>

### Guided exercise 3: Fill in the template

Complete `middleItem` so that it returns the element in the exact middle of an array whose length is odd. `middleItem(['a', 'b', 'c'])` must return `'b'`.

```js
function middleItem(items) {
  // TODO: return the element in the middle
}
```

<details>
<summary>Check your answer</summary>

For length 3 the middle index is 1, for length 5 it is 2, for length 7 it is 3: always `(length - 1) / 2`.

```js
const assert = require('node:assert/strict');

function middleItem(items) {
  const middleIndex = (items.length - 1) / 2;
  return items[middleIndex];
}

assert.equal(middleItem(['a', 'b', 'c']), 'b');
assert.equal(middleItem([10, 20, 30, 40, 50]), 30);
assert.equal(middleItem(['only']), 'only');
console.log('middleItem works');
```

```output
middleItem works
```

An odd length minus one is even, so dividing by 2 gives a whole number that is a valid index.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with single moves (read one slot, push, pop, join) and grow into small puzzles that combine loops, copies and callbacks.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Write the array after every line for **21 to 30**. For **31 to 50**, plan on paper first and try each problem before opening Hint 1. Check arrays with `assert.deepEqual` and single values with `assert.equal`.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can say the index of every element in a five-element array, and the index of the last element for any length.
- [ ] I can read, replace and add elements, and explain why a missing index gives `undefined` instead of an error.
- [ ] I can sort `push`, `pop`, `shift`, `unshift`, `splice`, `reverse`, `slice`, `concat`, `map`, `filter` and `join` into "changes the array" and "returns something new", and say what each returns.
- [ ] I can draw the memory picture for `const b = a;` and for `const b = a.slice();`, and explain why a function can change the array it receives.
- [ ] I can write loops for sum, count, largest and "build a new array", and decide what an empty array should give.
- [ ] I can use `slice(-2)` and insert with `splice(index, 0, item)`.
- [ ] I can turn a sentence into an array with `split` and back with `join`.
- [ ] I can write simple `map`, `filter` and `forEach` callbacks and say what each method returns.
- [ ] I can explain why `[1, 2] === [1, 2]` is `false` and compare two arrays properly.

## K. Revision

### Recap

An **array** is a row of numbered slots, counted from **0**, with a `length`; the last index is `length - 1`, and a missing index reads as `undefined`. The variable holds a **reference**, so `const b = a;` makes two names for one array and `slice()` makes a real copy. Methods either **change** the array (`push`, `pop`, `shift`, `unshift`, `splice`, `reverse`) or **return something new** (`slice`, `concat`, `map`, `filter`, `join`, `indexOf`, `includes`). Loop with an index when you need positions and with `for...of` when you need only values. `map` transforms every element, `filter` keeps some, `forEach` acts on each.

### Rules to remember

- Indexes start at 0; the last index is `length - 1`; `length` has no parentheses.
- Out-of-range reads give `undefined` without an error, so loop with `<` and `length`.
- `const b = a;` shares one array. Copy with `a.slice()`.
- `push`, `pop`, `shift`, `unshift`, `splice` and `reverse` change the array. `slice`, `concat`, `map`, `filter` and `join` do not.
- `slice(start, end)` stops before `end` and keeps the original; `splice(start, deleteCount, newItem)` changes it and returns what it removed.
- `indexOf` gives `-1` for no match; use `includes` for yes or no.
- `===` on arrays compares identity. Compare contents in a loop, or use `assert.deepEqual` in tests.
- A `{ }` callback needs `return`; an expression-only arrow function returns by itself.

### Self-test

**1.** An array has 6 elements. What is the index of the last one, and what does `items[6]` give?

<details>
<summary>Answer</summary>

The last index is `5`. `items[6]` gives `undefined`, with no error, because there is no slot 6.

</details>

**2.** After `const a = [1, 2]; const b = a; b.push(3);`, what does `a` hold, and why?

<details>
<summary>Answer</summary>

`a` holds `[1, 2, 3]`. `const b = a;` copied the reference, so there is one array with two names. `const b = a.slice();` would have left `a` as `[1, 2]`.

</details>

**3.** What do `const x = [5, 6, 7]; const y = x.slice(1); const z = x.splice(1);` leave in `x`, `y` and `z`?

<details>
<summary>Answer</summary>

`y` is `[6, 7]`, `z` is `[6, 7]` and `x` is `[5]`. `slice(1)` copied from index 1 and left `x` whole; then `splice(1)` removed everything from index 1 out of `x` and returned it.

</details>

**4.** What is `[3, 1, 2].filter((n) => n > 1)`, and how does `filter` differ from `map`?

<details>
<summary>Answer</summary>

It is `[3, 2]`. `filter` keeps the elements for which the callback returns `true`, so the result can be shorter; `map` replaces every element with the callback's result, so the length stays the same.

</details>

**5.** Why does `assert.equal([1, 2], [1, 2])` fail, and what should you write instead?

<details>
<summary>Answer</summary>

`assert.equal` asks whether the two values are the very same array, and two separately written arrays are different arrays. Write `assert.deepEqual([1, 2], [1, 2])`.

</details>

**Previous:** [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md) · **Next:** [Objects and Object Properties](../12-objects-basics/lesson.md)
