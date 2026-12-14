# Map and Set

> **Phase 3 · Topic 6 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Real programs ask two small questions all day long: "what goes with this label?" and "have I seen this before?" A shop looks up a price from a product code. A sign-up form checks whether a username is taken. A game remembers which squares the player has visited.

JavaScript has two tools built for exactly these questions:

- A **Map** answers "what goes with this key?". It is a lookup table like the plain objects from the previous lesson, with more freedom and fewer surprises.
- A **Set** answers "is this value in the collection?", and it never holds the same value twice.

You will use them all through the course:

- **Duplicates.** Removing them, counting the distinct items, and detecting that some exist.
- **Visited tracking.** Mazes, networks and number puzzles must remember which places they have seen, or they walk in circles forever.
- **Comparing collections.** Which friends do two people share? Which sign-ups are new since last week? These are set operations, and you will write them by hand.
- **Fast lookups.** A lookup in a Map or Set takes about the same time for ten entries or ten million. Many Phase 7 techniques are "put things in a Map or Set first, then answer questions quickly".
- **Counting.** The next lesson, Frequency Counters, builds on the Map you meet here.

## B. Prerequisites

- Plain objects as dictionaries, key existence and their pitfalls: [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md).
- Arrays, `for...of` and `Object.entries`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Functions, arrow functions and the `??` operator: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md), [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md), [Operators](../../01-javascript-fundamentals/04-operators/lesson.md).
- Sorting with a comparator, used in a few places: [Sorting Basics](../03-sorting-basics/lesson.md).
- Thinking about empty and one-item inputs: [Test Cases and Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

## C. Explanation from zero

### A cabinet of labelled drawers

Picture a filing cabinet. Every drawer has a label, and the label tells you what is inside. To read a drawer you name its label. To store something you put it in the drawer with that label; if the drawer already holds something, the new thing **replaces** it. Labels do not have to be words. A label can be a number, a yes or no, or even a photograph of a particular person.

That cabinet is a **Map**. Each drawer is one **entry**: a **key** (the label) paired with a **value** (the contents). A key appears at most once, because two drawers with the same label would be confusing. A Map also remembers the order in which the drawers were first added.

```text
          key (label)        value (contents)
         +-----------+      +----------------+
 entry 1 |  'Asha'   | ---> |  '555-0101'    |
 entry 2 |  'Ben'    | ---> |  '555-0102'    |
 entry 3 |    7      | ---> |  'seven'       |
         +-----------+      +----------------+
```

### A guest list at the door

At a party, the host holds a guest list. Anyone can ask "is Maya on the list?" and the answer is yes or no. Writing Maya's name twice does not put two Mayas on the list. You never ask "what is the third guest?", because the list is about **membership**, not positions. That is a **Set**: a collection of distinct values that answers one question quickly, "is this in here?". A Set is like a Map that keeps only the labels and throws the contents away. Like a Map, it remembers the order in which values were first added.

### What the computer is doing

A Map or Set does not search from the front. It uses the key to work out roughly where the entry lives and goes straight there (the trick is called hashing, and Phase 5 builds one from scratch). Two honest consequences follow:

- Checking `has` or `get` takes about **one step**, however many entries there are. Programmers call that constant time, written O(1); Phase 4 teaches the notation. Looking through an array with `includes` checks items one by one, so ten times more items means about ten times more steps (O(n), where n is the number of items).
- For five items an array is just as fast, and a Map or Set uses more memory. Choose them for what they express, and for speed once the collection grows.

### How does a Map decide two keys are "the same"?

A Map or Set compares keys the way `===` does, with two small differences you will rarely hit (`NaN` counts as equal to itself, and `0` and `-0` are one key). So:

- Numbers, strings and booleans match by value, **and by type**: the number `1` and the text `'1'` are different keys.
- Objects and arrays match only when they are **the very same object**. Two objects with identical contents are two different objects, like two houses built from the same plan with different addresses. The key of a Map can therefore be an object, and you need that exact object to find the entry again. ([References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md), later in this phase, goes deeper into this idea.)

### Map or plain object?

An object has been your dictionary until now. Here is how the two differ:

| Question | Plain object | Map |
|---|---|---|
| What can a key be? | Text (or a symbol). Anything else is converted to text first. | Anything: number, text, boolean, `NaN`, an array, an object. |
| In what order do entries come back? | Whole-number-like keys first in ascending order, then the rest in insertion order. | Exactly the insertion order. |
| How many entries? | `Object.keys(obj).length` builds a whole array to count. | `map.size`. |
| Surprise entries? | An object inherits names such as `constructor` and `toString`, so a "missing" key can look present. | None. A new Map is truly empty. |
| Looping | Through `Object.keys`, `Object.values` or `Object.entries`. | Directly with `for...of`. |
| Printing as JSON | `JSON.stringify` works. | `JSON.stringify` prints `{}`. Convert first. |
| Writing it down | `{ a: 1 }` and `obj.a`: short and readable. | `new Map([['a', 1]])` and `.get('a')`: longer. |

A good rule of thumb: use an **object for a record** with a fixed, known set of named fields (`{ name: 'Ana', age: 31 }`). Use a **Map for a dictionary** whose keys arrive as data, are not text, or are added and removed often. Use a **Set** when only membership matters.

## D. Syntax and rules

### Creating them

```js
const emptyMap = new Map();
const priceMap = new Map([['tea', 3], ['jam', 5]]); // from an array of [key, value] pairs
const emptySet = new Set();
const letterSet = new Set(['a', 'b', 'a']);         // from any list; duplicates vanish
```

Piece by piece: `new Map()` builds an empty Map. `new Map([['tea', 3], ['jam', 5]])` is an outer array of **pairs**, each pair a two-item array `[key, value]`. `new Set(['a', 'b', 'a'])` copies the items in, skipping repeats, so the Set holds `'a'` and `'b'`.

### The Map toolbox

| Piece | What it does | What it gives back |
|---|---|---|
| `map.set(key, value)` | Adds the entry, or replaces the value if the key exists. | The Map itself, so calls can be chained. |
| `map.get(key)` | Reads the value stored for the key. | The value, or `undefined` if the key is absent. |
| `map.has(key)` | Asks whether the key is present. | `true` or `false`. |
| `map.delete(key)` | Removes that entry. | `true` if it existed, `false` if not. |
| `map.size` | Counts the entries. | A number. It is a property, so no parentheses. |
| `map.clear()` | Removes every entry. | Nothing useful. |

### The Set toolbox

| Piece | What it does | What it gives back |
|---|---|---|
| `set.add(value)` | Puts the value in; does nothing if it is already there. | The Set itself. |
| `set.has(value)` | Asks whether the value is present. | `true` or `false`. |
| `set.delete(value)` | Removes the value. | `true` if it was present, `false` if not. |
| `set.size` | Counts the values. | A number (a property again). |
| `set.clear()` | Removes everything. | Nothing useful. |

### Looping

```js
for (const [key, value] of map) { /* one entry at a time */ }
for (const key of map.keys()) { /* keys only, in insertion order */ }
for (const value of map.values()) { /* values only */ }
for (const [key, value] of map.entries()) { /* the same as looping over map itself */ }
map.forEach((value, key) => { /* NOTE: value first, then key */ });
for (const value of set) { /* values in insertion order */ }
```

`const [key, value] = pair` is **array destructuring**: it unpacks a two-item array into two named variables, a shorthand for `const key = pair[0]; const value = pair[1];`. A Map's loop hands you one `[key, value]` pair per turn.

`map.keys()`, `map.values()` and `map.entries()` do not return arrays. They return **iterators**: objects that hand out items one at a time, which is enough for `for...of` but not for `[0]`, `.length` or `.sort()`.

### Converting between arrays, Sets, Maps and objects

```js
const unique = new Set(array);               // array -> Set (duplicates dropped)
const listA = [...set];                      // Set -> array
const listB = Array.from(set);               // the same job, written as a function
const pairs = [...map];                      // Map -> array of [key, value] pairs
const keyList = [...map.keys()];             // just the keys, as a real array
const valueList = Array.from(map.values());  // just the values
const copy = new Map(map);                   // a new Map with the same entries
const fromObject = new Map(Object.entries(obj)); // object -> Map
const toObject = Object.fromEntries(map);    // Map -> object (keys become text)
```

The three dots are **spread syntax**. Inside `[ ]`, `...something` unpacks every item of something you can loop over (an array, a string, a Set, `map.keys()`) into the new array. `Array.from(x)` does the same job when you prefer a function call. `Object.fromEntries(pairs)` is the reverse of `Object.entries(obj)`: it builds an object from `[key, value]` pairs.

### Set operations are yours to write

Recent JavaScript versions added `union`, `intersection` and similar methods to Set, but this course leaves them out on purpose: the loops are the skill, and some interview platforms run older engines. You will write them by hand (Example 4 and problems 21-25). Do not use the built-in versions in the practice problems.

### Rules, each with its reason

1. **Use `set`, `get`, `has` and `delete`. Never use brackets on a Map.** `map['a'] = 1` does not create an entry. It sticks an ordinary property onto the Map object, and `map.size` stays `0`.
2. **`size` is a property.** `map.size()` throws a `TypeError`, and `map.length` is `undefined`.
3. **A missing key gives `undefined`.** When `undefined` can never be a stored value, `map.get(key) ?? fallback` supplies a default. When it might be stored, ask `map.has(key)` first. Avoid `||` for defaults, because `0`, `''` and `false` are legal values.
4. **Order is the order of first insertion.** Overwriting a key keeps its position. Deleting a key and adding it again moves it to the end.
5. **Object keys match by identity.** To use a compound value such as the grid square `(2, 5)` as a key, build text from its parts: `row + ',' + column`.
6. **Convert iterators before using array tools.** `[...map.keys()]` gives a real array, and an iterator is used up once you loop over it.
7. **Deleting while looping is safe; adding while looping is risky.** Entries added during a `for...of` are visited too, so a loop that keeps adding can run forever.
8. **`assert.deepEqual` ignores a Map's order.** To test insertion order, compare arrays: `assert.deepEqual([...map.keys()], ['a', 'b'])`.

## E. Code examples

### Example 1: A phone book with a Map

**Problem.** Store three friends' numbers by name, then look them up, overwrite one, remove one and list what is left.

**Plan.** Create the Map, call `set` three times, read with `get` and `has`, overwrite with `set` on an existing key, remove with `delete`, and loop with `for...of`.

**Code and verified output.**

```js
const phoneBook = new Map();
phoneBook.set('Asha', '555-0101');
phoneBook.set('Ben', '555-0102');
phoneBook.set('Chen', '555-0103');

console.log(phoneBook.get('Ben'));
console.log(phoneBook.get('Zed'));
console.log(phoneBook.has('Asha'), phoneBook.has('Zed'));
console.log(phoneBook.size);

phoneBook.set('Ben', '555-9999');
console.log(phoneBook.size);

console.log(phoneBook.delete('Asha'), phoneBook.delete('Asha'));

for (const [name, number] of phoneBook) {
  console.log(name + ' -> ' + number);
}
console.log(phoneBook);
```

```output
555-0102
undefined
true false
3
3
true false
Ben -> 555-9999
Chen -> 555-0103
Map(2) { 'Ben' => '555-9999', 'Chen' => '555-0103' }
```

**Line-by-line explanation.**

1. Each `set(name, number)` adds one entry: the keys are names and the values are phone numbers.
2. `get('Ben')` prints the stored number. `get('Zed')` prints `undefined`, because there is no such key. A missing key is not an error.
3. `has` answers `true` or `false`, and `size` is `3` (no parentheses).
4. The second `set('Ben', ...)` finds the existing key and **replaces** the value. The size stays `3`.
5. `delete('Asha')` returns `true` the first time and `false` the second, because the entry is already gone.
6. The `for...of` loop unpacks each entry into `name` and `number`. Ben comes before Chen because he was inserted first, and overwriting did not move him. The last line shows how `console.log` prints a Map: its size, then `key => value` pairs.

### Example 2: A Set for "seen before?" and for removing duplicates

**Problem.** People arrive in the order `maya, li, maya, ana, li, maya`. Greet newcomers with "Welcome" and returning guests with "Welcome back", then produce the list of distinct names.

**Plan.** Keep a Set called `alreadyWelcomed`. If the name is in the Set, greet again; otherwise add it and greet for the first time. For the distinct names, copy the array into a Set and spread it back.

**Code and verified output.**

```js
const arrivals = ['maya', 'li', 'maya', 'ana', 'li', 'maya'];

const alreadyWelcomed = new Set();
for (const name of arrivals) {
  if (alreadyWelcomed.has(name)) {
    console.log('Welcome back, ' + name);
  } else {
    alreadyWelcomed.add(name);
    console.log('Welcome, ' + name);
  }
}

const distinctNames = [...new Set(arrivals)];
console.log(distinctNames);
console.log(alreadyWelcomed.size, arrivals.length);
```

```output
Welcome, maya
Welcome, li
Welcome back, maya
Welcome, ana
Welcome back, li
Welcome back, maya
[ 'maya', 'li', 'ana' ]
3 6
```

**Line-by-line explanation.**

1. `alreadyWelcomed` is the **visited** pattern you will use again and again: ask `has` first, and `add` only when the answer is no. Maya's second and third arrivals find her in the Set.
2. `new Set(arrivals)` throws away repeats while keeping the order in which each name **first** appeared. `[...]` turns the Set back into an array.
3. A Set never stores a value twice, so its `size` counts the distinct values: three names among six arrivals.

### Example 3: Keys can be anything, and objects match by identity

**Problem.** Attach a note to one particular apple object. Then show how a Map treats an object, a number, a text, `NaN` and `true` as keys, and how a plain object handles the same keys.

**Plan.** Make two look-alike apples. Use one as a Map key and read with each. Repeat with a plain object, then compare the number `1` with the text `'1'` in both kinds of dictionary.

**Code and verified output.**

```js
const appleA = { name: 'apple' };
const appleB = { name: 'apple' };
console.log(appleA === appleB);

const notes = new Map();
notes.set(appleA, 'bruised');
console.log(notes.get(appleA));
console.log(notes.get(appleB));

const plainObject = {};
plainObject[appleA] = 'bruised';
plainObject[appleB] = 'fresh';
console.log(Object.keys(plainObject));

const mixedKeys = new Map([
  [1, 'the number one'],
  ['1', 'the text one'],
  [NaN, 'not a number'],
  [true, 'yes'],
]);
console.log(mixedKeys.size);
console.log(mixedKeys.get(1), '|', mixedKeys.get('1'), '|', mixedKeys.get(NaN));

const objectKeys = {};
objectKeys[1] = 'the number one';
objectKeys['1'] = 'the text one';
console.log(Object.keys(objectKeys), objectKeys[1]);
```

```output
false
bruised
undefined
[ '[object Object]' ]
4
the number one | the text one | not a number
[ '1' ] the text one
```

**Line-by-line explanation.**

1. `appleA` and `appleB` have the same contents but are two separate objects, so `===` prints `false`.
2. The note was stored under `appleA`, so asking with `appleA` finds it. Asking with `appleB` prints `undefined`: a different object, even though it looks identical.
3. A plain object converts every key to text first. Both apples become the text `'[object Object]'`, so the second assignment overwrote the first. Objects as keys need a Map.
4. `mixedKeys` has four entries, because `1`, `'1'`, `NaN` and `true` are four different keys. `get(NaN)` works, although `NaN === NaN` is `false`: a Map treats `NaN` as equal to itself.
5. The plain object turns both `1` and `'1'` into the text `'1'`, so it ends with one key and the second value wins.

### Example 4: Union, intersection, difference and subset by hand

**Problem.** Ana and Ben each have a list of friends. Find everyone in either list (union), the friends they share (intersection), Ana's friends that Ben does not have (difference), and test whether one list lies inside another (subset).

**Plan.** Each function walks through one Set and asks the other Set `has`. Union copies the first Set and adds the second. Intersection keeps items found in both. Difference keeps items missing from the second. Subset returns `false` the moment an item is missing, and `true` if the loop finishes.

**Code and verified output.**

```js
function unionOf(first, second) {
  const result = new Set(first);
  for (const item of second) {
    result.add(item);
  }
  return result;
}

function intersectionOf(first, second) {
  const result = new Set();
  for (const item of first) {
    if (second.has(item)) {
      result.add(item);
    }
  }
  return result;
}

function differenceOf(first, second) {
  const result = new Set();
  for (const item of first) {
    if (!second.has(item)) {
      result.add(item);
    }
  }
  return result;
}

function isSubsetOf(small, big) {
  for (const item of small) {
    if (!big.has(item)) {
      return false;
    }
  }
  return true;
}

const anasFriends = new Set(['Ben', 'Chen', 'Dee']);
const bensFriends = new Set(['Ana', 'Chen', 'Dee', 'Eli']);

console.log([...unionOf(anasFriends, bensFriends)]);
console.log([...intersectionOf(anasFriends, bensFriends)]);
console.log([...differenceOf(anasFriends, bensFriends)]);
console.log(isSubsetOf(new Set(['Chen', 'Dee']), bensFriends), isSubsetOf(anasFriends, bensFriends));
console.log(isSubsetOf(new Set(), bensFriends));
```

```output
[ 'Ben', 'Chen', 'Dee', 'Ana', 'Eli' ]
[ 'Chen', 'Dee' ]
[ 'Ben' ]
true false
true
```

**Line-by-line explanation.**

1. `new Set(first)` copies the first Set, so the function builds a **new** result and never changes its inputs. `add` skips values already present.
2. `intersectionOf` loops over `first` and keeps what `second.has` confirms. Each `has` takes about one step, so the work grows with the size of `first`.
3. `differenceOf` is the same loop with `!` in front: keep what the other Set does **not** have. Order matters: `differenceOf(a, b)` and `differenceOf(b, a)` give different answers.
4. `isSubsetOf` returns `false` at the first missing item. Ana's friend `Ben` is not on Ben's list, so `isSubsetOf(anasFriends, bensFriends)` is `false`.
5. The empty Set is a subset of every Set: the loop never runs and `true` is returned, which matches the mathematical rule.

### Example 5: Order, conversions and sorting a Map

**Problem.** Show that a Map keeps insertion order while an object does not, rank a score table, and move data between Maps and objects.

**Plan.** Put the same four keys into a Map and an object and print each key order. To rank, copy the Map into an array of pairs, sort the pairs by value, and build a new Map from them. Finally show `JSON.stringify` with and without conversion.

**Code and verified output.**

```js
const byInsertion = new Map();
byInsertion.set('pear', 4);
byInsertion.set(2, 'two');
byInsertion.set('apple', 7);
byInsertion.set(1, 'one');
const asObject = { pear: 4, 2: 'two', apple: 7, 1: 'one' };

console.log([...byInsertion.keys()]);
console.log(Object.keys(asObject));

const scores = new Map([['Ana', 82], ['Ben', 95], ['Chen', 70]]);
const pairs = [...scores];
pairs.sort((first, second) => second[1] - first[1]);
const ranked = new Map(pairs);
console.log([...ranked.keys()]);

console.log(JSON.stringify(scores));
console.log(JSON.stringify(Object.fromEntries(scores)));
const rebuilt = new Map(Object.entries({ x: 1, y: 2 }));
console.log(rebuilt);
```

```output
[ 'pear', 2, 'apple', 1 ]
[ '1', '2', 'pear', 'apple' ]
[ 'Ben', 'Ana', 'Chen' ]
{}
{"Ana":82,"Ben":95,"Chen":70}
Map(2) { 'x' => 1, 'y' => 2 }
```

**Line-by-line explanation.**

1. The Map reports its keys exactly as inserted, and the numbers stay numbers.
2. The object reports `'1'` and `'2'` first, as text, because JavaScript puts whole-number-like keys before the others. If the order things arrived in matters, an object will mislead you.
3. `[...scores]` makes an array of `[name, score]` pairs. The comparator `second[1] - first[1]` compares the **score** in each pair, so the highest comes first (the comparator idea from Sorting Basics). A Map has no `sort`, so we sorted an array of its pairs.
4. `new Map(pairs)` builds a fresh Map in the new order: Ben, Ana, Chen.
5. `JSON.stringify(scores)` prints `{}`: a Map's entries are not ordinary properties, so JSON sees nothing. `Object.fromEntries(scores)` turns them into an object first, and `new Map(Object.entries(...))` is the way back.

## F. Manual dry runs

### Dry run 1: Removing duplicates from `[3, 1, 3, 2, 1]`

```js
function removeDuplicatesInOrder(values) {
  const seen = new Set();
  const result = [];
  for (const value of values) {
    if (!seen.has(value)) {
      seen.add(value);
      result.push(value);
    }
  }
  return result;
}
```

| Step | `value` | `seen.has(value)` | Action | `seen` afterwards | `result` afterwards |
|---|---|---|---|---|---|
| setup | | | | empty | `[]` |
| 1 | 3 | false | add, push | {3} | `[3]` |
| 2 | 1 | false | add, push | {3, 1} | `[3, 1]` |
| 3 | 3 | **true** | skip | {3, 1} | `[3, 1]` |
| 4 | 2 | false | add, push | {3, 1, 2} | `[3, 1, 2]` |
| 5 | 1 | **true** | skip | {3, 1, 2} | `[3, 1, 2]` |

The function returns `[3, 1, 2]`. The Set only answers "seen before?"; the array `result` keeps the order of first appearances.

### Dry run 2: One Map through set, overwrite, delete and re-add

Start with `const shelf = new Map();` and run these steps in order.

| Step | Operation | Entries, in order | `shelf.size` |
|---|---|---|---|
| 1 | `shelf.set('milk', 2)` | milk=2 | 1 |
| 2 | `shelf.set('eggs', 12)` | milk=2, eggs=12 | 2 |
| 3 | `shelf.set('milk', 3)` | milk=3, eggs=12 | 2 |
| 4 | `shelf.delete('milk')` | eggs=12 | 1 |
| 5 | `shelf.set('milk', 1)` | eggs=12, milk=1 | 2 |

Step 3 changes the value but **not** the position, because the key already existed. Step 5 puts `milk` at the **end**, because after step 4 it was a brand-new key.

## G. Common mistakes

### Mistake 1: Using brackets on a Map

**What you will see.** The value seems stored, but the Map is empty.

```js
const ages = new Map();
ages['Ana'] = 31;          // WRONG: this is an ordinary property, not an entry
console.log(ages.size);    // 0
console.log(ages.get('Ana')); // undefined
```

**Why it happens.** A Map is also an object, so JavaScript allows `ages['Ana'] = 31` and quietly attaches a property to it. The Map's own table of entries is never touched.

**Fix.** Use `ages.set('Ana', 31)` and `ages.get('Ana')`.

### Mistake 2: `.length` or `.size()` instead of `.size`

**What you will see.** `map.length` prints `undefined`, so a loop `for (let i = 0; i < map.length; i += 1)` does nothing. `map.size()` stops the program with `TypeError: map.size is not a function`.

**Why it happens.** Arrays have `length` and most methods have parentheses, so the habit carries over. The count of a Map or Set is a plain property named `size`.

**Fix.** Write `map.size` and `set.size`, with no parentheses.

### Mistake 3: Expecting look-alike objects or arrays to match

**What you will see.**

```js
const visited = new Set();
visited.add([1, 2]);
console.log(visited.has([1, 2]));   // false
console.log(new Set([[1, 2], [1, 2]]).size); // 2
```

**Why it happens.** Every `[1, 2]` you write creates a new array, and a Set compares arrays by identity, not by contents.

**Fix.** Store something with value-based equality. For a pair of numbers, store text built from the parts, such as `'1,2'`. Or keep the original object in a variable and reuse it as the key.

### Mistake 4: Doing arithmetic on a missing key

**What you will see.** `NaN` appears in your totals.

```js
const totals = new Map();
totals.set('tea', totals.get('tea') + 5); // WRONG: get gave undefined, and undefined + 5 is NaN
console.log(totals.get('tea'));           // NaN
```

**Why it happens.** `get` returns `undefined` for a key that is not there, and `undefined + 5` is `NaN`.

**Fix.** Supply a starting value: `totals.set('tea', (totals.get('tea') ?? 0) + 5)`. Avoid `||` as the fallback, because `0 || 10` gives `10` even when `0` was a real stored value.

### Mistake 5: Mixing up `1` and `'1'`

**What you will see.** `set.has('1')` is `false` although you added `1`; a lookup with a key read from text fails.

**Why it happens.** A Map or Set keeps types apart. Text from `split` or `Object.keys` is text, even when it looks like a number. Plain objects hide the difference by turning every key into text.

**Fix.** Convert once, at the boundary, to the type you stored: `Number(text)` or `String(number)`.

### Mistake 6: Treating `keys()` and `values()` as arrays

**What you will see.** `map.keys()[0]` is `undefined`, `map.keys().length` is `undefined`, and `map.keys().sort()` stops with `TypeError: map.keys(...).sort is not a function`.

**Why it happens.** These methods return iterators, not arrays.

**Fix.** Convert first: `const keyList = [...map.keys()];`, then index, count or sort the array.

### Mistake 7: Printing a Map or Set with `JSON.stringify`

**What you will see.** `JSON.stringify(new Map([['a', 1]]))` prints `{}`, and a Set prints `{}` too. Your saved data is empty.

**Why it happens.** JSON only knows plain object properties and arrays, and the contents of a Map or Set live elsewhere.

**Fix.** Convert first: `JSON.stringify(Object.fromEntries(map))` for a Map with text keys, or `JSON.stringify([...set])` for a Set. To look at a Map while debugging, use `console.log(map)`.

## H. Guided exercises

### Guided exercise 1: Predict the Map

Work out what this prints, drawing the entries in order after every line.

```js
const stock = new Map();
stock.set('tea', 5);
stock.set('jam', 2);
stock.set('tea', 9);
stock.delete('jam');
stock.set('jam', 4);
stock.set(5, 'five');
stock.set('5', 'text five');
console.log(stock.size);
console.log([...stock.keys()]);
console.log(stock.get('tea'), stock.get(5), stock.get('5'), stock.get('honey'));
```

<details><summary>Check your answer</summary>

After `tea` and `jam` the entries are `tea=5, jam=2`. Setting `tea` again overwrites in place (`tea=9, jam=2`). Deleting `jam` and setting it again moves it to the end (`tea=9, jam=4`). The number `5` and the text `'5'` are separate keys, giving four entries in all. The output is:

```text
4
[ 'tea', 'jam', 5, '5' ]
9 five text five undefined
```

</details>

### Guided exercise 2: Write `hasDuplicates`

Write `hasDuplicates(values)` that returns `true` when any value appears more than once in an array, and `false` otherwise (including for an empty array). Find a one-line answer and a loop answer.

<details><summary>Check your answer</summary>

```js
function hasDuplicates(values) {
  return new Set(values).size < values.length;
}

function hasDuplicatesWithLoop(values) {
  const seen = new Set();
  for (const value of values) {
    if (seen.has(value)) {
      return true;
    }
    seen.add(value);
  }
  return false;
}
```

The Set keeps one copy of each value, so it is smaller than the array exactly when some value repeated. The loop version stops as soon as it meets a repeat, which is quicker on a long array whose duplicate sits near the front. For `[4, 7, 4]` both return `true`, and for `[]` both return `false`.

</details>

### Guided exercise 3: Choose the structure

For each job pick an array, an object, a Map or a Set, and say why: (1) the usernames already taken on a website; (2) one person's name, age and email; (3) a note attached to each of several specific button objects, without changing the buttons; (4) the squares of a maze visited so far, written as text such as `'2,5'`.

<details><summary>Check your answer</summary>

1. **Set.** Only membership matters ("is this name taken?") and a name must not be stored twice.
2. **Object.** A record with a fixed, known set of named fields.
3. **Map.** The keys are objects, which need identity matching, and the buttons stay unchanged.
4. **Set.** "Have I been here?" is a membership question, and the text key `'2,5'` compares by value.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with the basic methods and conversions, move through set operations, key types and identity, and finish with small applications such as visited tracking, recent-search lists and a tiny inventory.

Suggested pacing: **problems 1-10** after sections C to E (type each Map and Set method yourself at least once); **11-20**, then re-read section G; **21-30** after redoing dry run 1 by hand; **31-40** with the empty input and the "key exists but holds `undefined`" case tested every time; then one of **41-50** per sitting. Counting with a Map is the main subject of the next lesson, so only a few problems here tally anything.

## J. Mastery checklist

- [ ] I can create a Map and a Set, and use `set`, `get`, `has`, `delete`, `add`, `size` and `clear` without looking them up.
- [ ] I can say what `map.get` returns for a missing key, and when I must call `has` instead of relying on that.
- [ ] I can loop over a Map's entries, keys and values and over a Set, in the order they were first inserted.
- [ ] I can predict how overwriting a key and deleting then re-adding a key change a Map's order.
- [ ] I can explain why an object key matches only the identical object, and why `1` and `'1'` are different keys.
- [ ] I can remove duplicates from an array while keeping the order of first appearance.
- [ ] I can write union, intersection, difference and subset checks for Sets without built-in helpers.
- [ ] I can convert between arrays, Sets, Maps and plain objects in both directions.
- [ ] I can use a Set to track visited items, and build a text key for values such as grid squares.
- [ ] I can choose between an object, a Map, a Set and an array for a job and give two reasons.

## K. Revision

### Recap

A Map is a dictionary of key-value entries and a Set is a collection of distinct values; both remember insertion order and answer `get` or `has` in about one step however large they grow. Keys match like `===`: type matters, and objects match only as the identical object. Iterators from `keys()`, `values()` and `entries()` need converting before array tools work. Set operations are small loops that ask the other Set `has`. Choose objects for fixed records, Maps for flexible dictionaries and Sets for membership.

### Rules to remember

- Use `set`, `get`, `has`, `delete` on a Map and `add`, `has`, `delete` on a Set. Never write `map[key]`.
- `size` is a property: no parentheses, and never `length`.
- `get` returns `undefined` for a missing key. Use `?? fallback` for defaults, and `has` when `undefined` or `0` could be real stored values.
- Overwriting keeps a key's position. Deleting then adding moves it to the end.
- Objects and arrays are keys by identity only. Build a text key for values such as `(row, column)`.
- `1` and `'1'` are different keys. `NaN` is a valid key.
- Convert with `[...x]` or `Array.from(x)` before indexing, counting or sorting.
- Union, intersection, difference and subset are loops over one Set that ask the other `has`.

### Self-test

1. What does `map.get('x')` return when `'x'` is not a key, and how can you tell that from a key that stores `undefined`?

<details><summary>Answer</summary>

It returns `undefined`. Both cases print `undefined`, so ask `map.has('x')`: it is `false` when the key is absent and `true` when `undefined` was stored.

</details>

2. What is `new Set([1, '1', 1, NaN, NaN]).size`?

<details><summary>Answer</summary>

`3`: the values `1`, `'1'` and `NaN`. The second `1` repeats, the text `'1'` is a different type, and `NaN` equals itself inside a Set, so the second `NaN` repeats.

</details>

3. Why does `new Set([[1, 2], [1, 2]]).size` give `2`, and how do you fix it for pairs of numbers?

<details><summary>Answer</summary>

Each `[1, 2]` is a separate array, and a Set compares arrays by identity. Store a text key built from the parts, such as `'1,2'`, which compares by value.

</details>

4. Why can `set.has(x)` be faster than `array.includes(x)` on a large collection?

<details><summary>Answer</summary>

`includes` checks items one by one, so the work grows with the number of items. A Set uses the value to jump to where it would be stored, taking about one step however large the Set is.

</details>

5. Give two differences between a Map and a plain object.

<details><summary>Answer</summary>

Any two of: Map keys can be any value while object keys become text; a Map keeps exact insertion order while an object lists whole-number-like keys first; a Map has `size`; a Map has no inherited keys such as `constructor`; `JSON.stringify` works on an object but prints `{}` for a Map.

</details>

**Previous:** [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md) · **Next:** [Frequency Counters](../07-frequency-counters/lesson.md)
