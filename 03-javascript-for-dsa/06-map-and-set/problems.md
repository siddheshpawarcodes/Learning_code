# Map and Set: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md) and everything before it. Read the [Map and Set lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Create Maps and Sets, and use `set`, `get`, `has`, `delete`, `add`, `size` and `clear` correctly.
- Predict a Map's order after an overwrite, a deletion and a re-insertion.
- Tell a missing key from a key that stores `undefined`, `0` or an empty string, and choose between `has` and `??`.
- Loop over entries, keys and values, and convert between arrays, Sets, Maps and plain objects.
- Remove duplicates while keeping the order of first appearance.
- Write union, intersection, difference, symmetric difference and subset checks by hand.
- Explain why objects match as keys only by identity, build text keys for compound values, and keep `1` and `'1'` apart.
- Use a Set to track visited items, and use Maps of lists or Sets for small real-world models.
- Choose between an object, a Map, a Set and an array, and give honest reasons.

## The concept in brief

A **Map** holds entries, each a **key** paired with a **value**. A **Set** holds distinct values. Both remember the order of first insertion, both accept any value (numbers, text, objects), and both find a key or value in about one step however large they are.

```text
Map                                  Set
 key        value                     values
 'Ana'  ->  82                        'maya'
 'Ben'  ->  95                        'li'
 7      ->  'seven'                   'ana'
```

Two keys or values are "the same" when `===` says so (with `NaN` equal to itself). Numbers, text and booleans match by value and type, so `1` and `'1'` differ. Objects and arrays match only when they are the identical object.

## Syntax and important rules

```text
new Map()                  empty Map            new Map([[k1, v1], [k2, v2]])   from pairs
map.set(k, v)              add or replace; returns the Map
map.get(k)                 value, or undefined if the key is missing
map.has(k)  map.delete(k)  true/false; delete says whether it removed something
map.size                   a property: no parentheses   (never .length)
for (const [k, v] of map)  loop over entries in insertion order
map.keys()  map.values()   iterators: wrap in [...] or Array.from(...) to get arrays
new Set(array)             distinct values          set.add(v)  set.has(v)  set.delete(v)
[...set]                   Set -> array             Object.fromEntries(map)   Map -> object
```

Rules that prevent most bugs:

1. **Never use brackets on a Map.** `map['a'] = 1` creates no entry. Use `set` and `get`.
2. **A missing key gives `undefined`.** Use `map.get(key) ?? fallback` when `undefined` is never a stored value; use `map.has(key)` when it might be, or when `0`, `''` or `false` are real values. Do not write `||` for defaults.
3. **Order is first insertion.** Overwriting keeps the position; deleting then adding moves the key to the end.
4. **Objects and arrays are keys by identity.** Build a text key such as `row + ',' + column` for compound values.
5. **Set operations make a new Set.** Do not change the inputs unless the problem says so.
6. **Convert iterators before using array tools,** and compare Maps in tests through arrays.
7. **Test the edge cases every time:** empty input, one item, a missing key, a stored falsy value, repeated values.

## Worked examples

### Worked Example 1: Which sign-ups are new?

**Restate the task.** The list `oldNames` holds everyone who signed up last week. The list `latestNames` holds this week's sign-ups, possibly with repeats. Return the names in `latestNames` that are not in `oldNames`, each once, in the order they first appear.

**Inputs and outputs.** Input: two arrays of strings. Output: an array of strings (empty when nothing is new).

**Solve it by hand first.** Take `oldNames = ['ana', 'ben']` and `latestNames = ['ben', 'cy', 'dee', 'cy']`. `ben` is known, so skip. `cy` is not known, so report it and add it to the known names. `dee` is new too. The second `cy` is now known, so it is skipped. The answer is `['cy', 'dee']`. A single "known" Set does both jobs: it remembers last week's names and the new names we have already reported.

**Pseudocode.**

```text
known = a Set of oldNames
fresh = an empty list
for each name in latestNames:
    if known does not have name:
        add name to known
        add name to fresh
return fresh
```

**Code, with its verified output.**

```js
function newSignups(oldNames, latestNames) {
  const known = new Set(oldNames);
  const fresh = [];
  for (const name of latestNames) {
    if (!known.has(name)) {
      known.add(name);
      fresh.push(name);
    }
  }
  return fresh;
}

console.log(newSignups(['ana', 'ben'], ['ben', 'cy', 'dee', 'cy']));
console.log(newSignups([], ['x', 'x']));
console.log(newSignups(['x'], ['x']));
```

```output
[ 'cy', 'dee' ]
[ 'x' ]
[]
```

**Test.** A typical case with a repeat (`['cy', 'dee']`), an empty old list with a repeated new name (`['x']`), and nothing new (`[]`). **Cost.** With `n` the length of `latestNames` and `m` the length of `oldNames`: building `known` takes about `m` steps and the loop about `n` steps, so O(n + m) time and O(n + m) extra space for the Set. Checking each name with `oldNames.includes` instead would cost up to `m` steps per name.

### Worked Example 2: Total spending per category

**Restate the task.** Given a list of purchases, each written as `[category, amount]`, return a Map from each category to the sum of its amounts. Categories appear in the order they first occur.

**Inputs and outputs.** Input: an array of two-item arrays. Output: a Map from text to number; an empty Map for an empty list.

**Solve it by hand first.** For `[['food', 12], ['fun', 30], ['food', 8]]`: `food` is new, so its total starts at `0 + 12 = 12`. `fun` is new: `30`. The second `food` finds `12` and becomes `12 + 8 = 20`. The result is `food => 20, fun => 30`.

**Pseudocode.**

```text
totals = an empty Map
for each [category, amount] in purchases:
    soFar = totals.get(category), or 0 if the category is missing
    totals.set(category, soFar + amount)
return totals
```

**Code, with its verified output.**

```js
function totalPerCategory(purchases) {
  const totals = new Map();
  for (const [category, amount] of purchases) {
    const soFar = totals.get(category) ?? 0;
    totals.set(category, soFar + amount);
  }
  return totals;
}

console.log(totalPerCategory([['food', 12], ['fun', 30], ['food', 8]]));
console.log(totalPerCategory([['rent', 0]]));
console.log(totalPerCategory([]));
```

```output
Map(2) { 'food' => 20, 'fun' => 30 }
Map(1) { 'rent' => 0 }
Map(0) {}
```

**Test.** A repeated category, a stored `0` (it must stay a real entry), and the empty list. **Cost.** O(n) time for `n` purchases, because each `get` and `set` takes about one step; O(k) extra space for `k` distinct categories. `?? 0` is safe here because a total is never `undefined`. Frequency counting, where every amount is `1`, is the subject of the next lesson.

## How to use this file

1. **Set up once.** Create a file such as `practice.js` and put `const assert = require('node:assert/strict');` at the top. Paste a problem's starter code below it and add your own `assert` lines from the examples.
2. **Reading the notation.** `Map(2) { 'a' => 1, 'b' => 2 }` is how `console.log` prints a Map with two entries, and `Set(2) { 1, 2 }` a Set. In an Example, a Set written as `{1, 2}` is shown the same way.
3. **Testing Maps and Sets.** `assert.deepEqual` treats two Maps (or two Sets) with the same contents as equal **whatever their order**. When order matters, compare arrays: `assert.deepEqual([...map], [['a', 1], ['b', 2]])` or `assert.deepEqual([...set], [1, 2])`.
4. **No built-in Set methods.** Do not use `set.union`, `set.intersection` or their relatives in the Set-operation problems: writing the loops is the skill.
5. **Try first, on paper.** Draw the Map as a table of entries and cross out or add lines as the code runs.
6. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
7. **Edge cases.** Test empty input, one item, a missing key, a stored `0` or `''`, and repeated values.
8. **Complexity lines.** Solutions state costs with Big O notation (Phase 4 teaches it properly). Read `O(n)` as "the work grows in step with `n`", where each solution says what `n` is, and `O(1)` as "about one step, whatever the size". Real running times also depend on the engine.
9. **Compare with the solution** only after your version passes the examples. Each solution is a complete program you can run on its own.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic, 31-40 Intermediate and 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Build a Score Board | Beginner | creating a Map, `set`, overwriting a key |
| 2 | Look Up a Price | Beginner | `get`, `has`, a stored zero |
| 3 | Describe the Size | Beginner | the `size` property |
| 4 | Remove If Present | Beginner | `delete` and its true/false answer |
| 5 | Keys in Order | Beginner | `keys()` to a real array, insertion order |
| 6 | Total of the Values | Beginner | looping over `values()` |
| 7 | Entries as Text | Beginner | looping over entries with destructuring |
| 8 | Count Distinct Items | Beginner | a Set from an array, `size` |
| 9 | Remove Duplicates, Keep Order | Beginner | Set back to an array |
| 10 | Forbidden Letters | Beginner | `has` on a Set inside a loop |
| 11 | Pairs to Map | Beginner | `new Map(pairs)`, later pairs win |
| 12 | Object to Map | Beginner | `Object.entries` into a Map |
| 13 | Map to Object | Beginner | `Object.fromEntries`, keys become text |
| 14 | Fix the Default Value | Beginner | `has` instead of the or-operator |
| 15 | Add to a Running Total | Beginner | read, change, write back with `??` |
| 16 | Move a Key to the End | Beginner | delete then set changes the order |
| 17 | Format with forEach | Beginner | Map `forEach` gives value first |
| 18 | Pangram Check | Beginner | a Set of letters, comparing sizes |
| 19 | Prune Small Entries | Beginner | deleting while looping is safe |
| 20 | Number Key or Text Key | Beginner | `1` versus `'1'` in a Map and an object |
| 21 | Union of Two Sets | Basic | building a new Set without changing inputs |
| 22 | Intersection of Two Sets | Basic | loop over one Set, ask the other |
| 23 | Difference of Two Sets | Basic | order of arguments matters |
| 24 | Subset Check | Basic | early exit, the empty set |
| 25 | Symmetric Difference | Basic | combining two differences |
| 26 | Common to All Lists | Basic | repeated intersection, empty outer list |
| 27 | Remove Blocked Words | Basic | a Set as a fast filter, normalising case |
| 28 | Follow the Arrows | Basic | visited tracking along a chain |
| 29 | Count Distinct Objects | Basic | identity, not look-alike contents |
| 30 | Unique Records by id | Basic | deduplicating objects with a seen Set |
| 31 | Rank a Score Board | Intermediate | Map to pairs, sort, back to a Map |
| 32 | Group Words by Length | Intermediate | a Map whose values are arrays, number keys |
| 33 | Merge Two Ledgers | Intermediate | combining two Maps with shared keys |
| 34 | Compare Two Maps | Intermediate | added, removed and changed keys |
| 35 | Same Entries? | Intermediate | key present versus value `undefined` |
| 36 | Unique Pairs | Intermediate | a text key for a compound value |
| 37 | Unique Unordered Pairs | Intermediate | normalising a key before storing it |
| 38 | Does the Path Cross Itself? | Intermediate | visited tracking on a grid |
| 39 | A Notebook for Objects | Intermediate | a Map keyed by objects inside a closure |
| 40 | First Shared Item | Intermediate | replacing a nested loop with a Set |
| 41 | Recent Searches | Medium | insertion order as a recency list |
| 42 | Happy Numbers | Medium | detecting a repeat with a visited Set |
| 43 | Available Courses | Medium | a Map of lists checked against a Set |
| 44 | Build a Follow Graph | Medium | a Map of Sets from a list of edges |
| 45 | Mutual Follows | Medium | reading a Map of Sets |
| 46 | Unique Email Addresses | Medium | normalising text, then a Set |
| 47 | Reachable Towns | Medium | visited tracking with a to-do list |
| 48 | Independent Copy of a Map of Lists | Medium | shallow versus deeper copies of a Map |
| 49 | Attach Customer Names | Medium | an index Map used to join two lists |
| 50 | A Tiny Inventory | Medium | a small design around one Map |

## Problems

### Problem 01: Build a Score Board

- **Difficulty:** Beginner
- **Concepts:** `new Map()`, `set`, a key appears once, returning the Map
- **Problem description:** A game keeps its scores in a Map from player name to score. Write a function that creates an empty Map, stores two players with `set`, and returns the Map. Players are stored in the order given. If both names are the same, the Map ends up with one entry holding the later score, because a key can appear only once.
- **Input:** `nameA`, `nameB`: strings. `scoreA`, `scoreB`: numbers.
- **Output:** A Map with the entry for `nameA` first, then the entry for `nameB`.
- **Constraints:** Names are non-empty strings. Scores are numbers, and may be `0`.
- **Example:**

  ```text
  Input:  makeScoreBoard('Ana', 10, 'Ben', 7)
  Output: Map(2) { 'Ana' => 10, 'Ben' => 7 }
  Input:  makeScoreBoard('Ana', 10, 'Ana', 15)
  Output: Map(1) { 'Ana' => 15 }
  ```

- **Explanation:** Two different names give two entries. In the second call the second `set('Ana', 15)` finds the existing key and replaces its value, so the size stays `1`.
- **Hints:**
  - **Hint 1:** A Map starts empty. Which call creates one?
  - **Hint 2:** Which method adds an entry? What does it do when the key already exists?
  - **Hint 3:** Create the Map, call `set` for player A, call `set` for player B, return the Map.
- **Starter code:**

  ```js
  function makeScoreBoard(nameA, scoreA, nameB, scoreB) {
    // TODO: create a Map, store both players with set, and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Look Up a Price

- **Difficulty:** Beginner
- **Concepts:** `get`, `has`, a missing key, a stored `0`
- **Problem description:** A shop keeps its prices in a Map from item name to price. Return the price of an item, or `-1` when the shop does not sell it. Some items are free, so a price of `0` is real data and must be returned as `0`, not mistaken for "missing".
- **Input:** `prices`: a Map from item name (string) to price (number). `item`: a string.
- **Output:** The stored price, or `-1` if `item` is not a key of `prices`.
- **Constraints:** Prices are numbers `>= 0`. The Map may be empty.
- **Example:**

  ```text
  Input:  lookupPrice(new Map([['tea', 3], ['water', 0]]), 'tea')
  Output: 3
  Input:  lookupPrice(new Map([['tea', 3], ['water', 0]]), 'water')
  Output: 0
  Input:  lookupPrice(new Map([['tea', 3], ['water', 0]]), 'gold')
  Output: -1
  ```

- **Explanation:** `tea` and `water` are keys, so their stored prices come back, including the `0`. `gold` is not a key, so the answer is the fallback `-1`.
- **Hints:**
  - **Hint 1:** What does `get` return for a key that is not in the Map?
  - **Hint 2:** Would `if (price)` treat a price of `0` as present? Which method asks "is this key here?" directly?
  - **Hint 3:** If `prices.has(item)`, return `prices.get(item)`; otherwise return `-1`.
- **Starter code:**

  ```js
  function lookupPrice(prices, item) {
    // TODO: return the price, or -1 when the item is not a key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Describe the Size

- **Difficulty:** Beginner
- **Concepts:** `size`, Maps and Sets share it, simple conditions
- **Problem description:** Write one function that describes how full a collection is. It must work for a Map **and** for a Set, because both have the same `size` property. Return `'empty'` when there is nothing in it, `'1 entry'` when there is exactly one, and `'N entries'` (with the number) otherwise.
- **Input:** `collection`: a Map or a Set.
- **Output:** One of the strings described above.
- **Constraints:** The input is always a Map or a Set. Remember that a Set ignores repeated values.
- **Example:**

  ```text
  Input:  describeSize(new Map())
  Output: 'empty'
  Input:  describeSize(new Set(['a', 'a', 'a']))
  Output: '1 entry'
  Input:  describeSize(new Map([['a', 1], ['b', 2]]))
  Output: '2 entries'
  ```

- **Explanation:** The three `'a'` values collapse into one, so that Set has size `1`. The Map with two keys has size `2`.
- **Hints:**
  - **Hint 1:** Is the count of a Map written `size`, `size()` or `length`?
  - **Hint 2:** You need three cases: `0`, `1` and everything else.
  - **Hint 3:** Read `collection.size` once, compare it with `0` and `1`, and build the text for the last case with the number.
- **Starter code:**

  ```js
  function describeSize(collection) {
    // TODO: return 'empty', '1 entry' or 'N entries'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Remove If Present

- **Difficulty:** Beginner
- **Concepts:** `delete` on a Set, the true/false answer it returns
- **Problem description:** A club keeps a Set of member names. Write a function that removes one name and reports what happened: `'removed'` if the name was a member, `'not found'` if it was not. The Set itself must be changed in place. Use the answer that `delete` gives you instead of calling `has` first.
- **Input:** `members`: a Set of strings. `name`: a string.
- **Output:** `'removed'` or `'not found'`. The Set no longer contains `name` afterwards.
- **Constraints:** The Set may be empty.
- **Example:**

  ```text
  Input:  removeIfPresent(new Set(['ana', 'ben', 'cy']), 'ben')
  Output: 'removed'      (the Set now holds ana and cy)
  Input:  removeIfPresent(new Set(['ana']), 'zed')
  Output: 'not found'    (the Set is unchanged)
  ```

- **Explanation:** `delete` returns `true` when it removed something and `false` when the value was not there, so one call both changes the Set and tells you what happened.
- **Hints:**
  - **Hint 1:** What does `members.delete(name)` give back?
  - **Hint 2:** Store that answer in a variable instead of throwing it away.
  - **Hint 3:** `const wasRemoved = members.delete(name);` then return one of the two strings depending on it.
- **Starter code:**

  ```js
  function removeIfPresent(members, name) {
    // TODO: delete the name and return 'removed' or 'not found'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Keys in Order

- **Difficulty:** Beginner
- **Concepts:** `keys()`, iterators versus arrays, insertion order
- **Problem description:** Return the keys of a Map as a real array, in the order they were first inserted. `map.keys()` is not an array, so you cannot index or sort it directly: you must turn it into one.
- **Input:** `map`: a Map whose keys may be strings, numbers or anything else.
- **Output:** An array of the keys, in insertion order. An empty Map gives `[]`.
- **Constraints:** Do not change the Map.
- **Example:**

  ```text
  Input:  keysToArray(new Map([['b', 2], ['a', 1], ['c', 3]]))
  Output: ['b', 'a', 'c']
  Input:  keysToArray(new Map([[2, 'x'], [1, 'y']]))
  Output: [2, 1]
  ```

- **Explanation:** The keys come back in the order they were put in, not sorted, and a number key stays a number.
- **Hints:**
  - **Hint 1:** What does `map.keys()` return, and why can you not write `map.keys()[0]`?
  - **Hint 2:** Two ways to collect the items of something you can loop over: a `for...of` loop that pushes, or spread syntax.
  - **Hint 3:** Create an empty array, loop `for (const key of map.keys())`, push each key, return the array.
- **Starter code:**

  ```js
  function keysToArray(map) {
    // TODO: return the keys of the Map as an array, in insertion order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Total of the Values

- **Difficulty:** Beginner
- **Concepts:** `values()`, `for...of`, an accumulator
- **Problem description:** A Map holds each team member's points. Add up all the values and return the total. You only care about the values here, not the keys, so loop over `map.values()`.
- **Input:** `pointsByPlayer`: a Map from name (string) to points (number, possibly negative).
- **Output:** The sum of all values. An empty Map gives `0`.
- **Constraints:** All values are numbers. Do not change the Map.
- **Example:**

  ```text
  Input:  totalOfValues(new Map([['a', 2], ['b', 5], ['c', 3]]))
  Output: 10
  Input:  totalOfValues(new Map())
  Output: 0
  ```

- **Explanation:** `2 + 5 + 3` is `10`. With no entries the loop never runs and the starting total `0` is returned.
- **Hints:**
  - **Hint 1:** What starting value should a running total have?
  - **Hint 2:** `for (const value of map.values())` visits each value once.
  - **Hint 3:** `let total = 0;` add each value to `total` inside the loop, return `total`.
- **Starter code:**

  ```js
  function totalOfValues(pointsByPlayer) {
    // TODO: return the sum of all the values in the Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Entries as Text

- **Difficulty:** Beginner
- **Concepts:** looping over entries, array destructuring `[key, value]`, `join`
- **Problem description:** Turn a Map into one line of text for a log message. Each entry becomes `key=value`, the entries are separated by a comma and a space, and they appear in insertion order. An empty Map gives the empty string.
- **Input:** `settings`: a Map whose keys and values are strings or numbers.
- **Output:** A string such as `'volume=7, theme=dark'`.
- **Constraints:** A value of `0` must appear as `0`.
- **Example:**

  ```text
  Input:  entriesToText(new Map([['volume', 7], ['theme', 'dark']]))
  Output: 'volume=7, theme=dark'
  Input:  entriesToText(new Map([['retries', 0]]))
  Output: 'retries=0'
  Input:  entriesToText(new Map())
  Output: ''
  ```

- **Explanation:** Each pair is written as key, `=`, value. A single entry needs no separator, and the empty Map has nothing to write.
- **Hints:**
  - **Hint 1:** Looping over a Map directly gives one `[key, value]` pair per turn.
  - **Hint 2:** Collect one small string per entry in an array, then join the array with `', '`.
  - **Hint 3:** `for (const [key, value] of settings) { parts.push(key + '=' + value); }` then `parts.join(', ')`.
- **Starter code:**

  ```js
  function entriesToText(settings) {
    // TODO: return 'key=value' for every entry, joined by ', '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Count Distinct Items

- **Difficulty:** Beginner
- **Concepts:** `new Set(array)`, `size`, types matter
- **Problem description:** Return how many different values an array contains. A value that appears many times counts once. The comparison is exact: `'a'` and `'A'` are different, and the number `1` and the text `'1'` are different.
- **Input:** `values`: an array of numbers and/or strings.
- **Output:** A whole number, `0` or more.
- **Constraints:** Do not change the array.
- **Example:**

  ```text
  Input:  countDistinct([4, 4, 7, 7, 7, 1])
  Output: 3
  Input:  countDistinct([1, '1', 'a', 'A'])
  Output: 4
  Input:  countDistinct([])
  Output: 0
  ```

- **Explanation:** The first array holds the distinct values `4`, `7` and `1`. In the second array no two items are the same value of the same type.
- **Hints:**
  - **Hint 1:** Which collection refuses to store a value twice?
  - **Hint 2:** What happens if you build that collection straight from the array?
  - **Hint 3:** `new Set(values).size`.
- **Starter code:**

  ```js
  function countDistinct(values) {
    // TODO: return the number of different values in the array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Remove Duplicates, Keep Order

- **Difficulty:** Beginner
- **Concepts:** Set to array, first-appearance order, not changing the input
- **Problem description:** Return a new array containing each value of the input once, in the order the values **first** appear. The input array must stay unchanged. This is the most common everyday use of a Set.
- **Input:** `values`: an array of numbers and/or strings.
- **Output:** A new array without repeats.
- **Constraints:** The empty array gives the empty array.
- **Example:**

  ```text
  Input:  removeDuplicates([3, 1, 3, 2, 1])
  Output: [3, 1, 2]
  Input:  removeDuplicates(['b', 'a', 'b'])
  Output: ['b', 'a']
  ```

- **Explanation:** `3` first appears at the front, then `1`, then `2`. The later `3` and `1` are repeats and are dropped.
- **Hints:**
  - **Hint 1:** A Set keeps one copy of each value. Does it also remember which came first?
  - **Hint 2:** After building the Set, how do you get an array back?
  - **Hint 3:** `[...new Set(values)]`, or `Array.from(new Set(values))`.
- **Starter code:**

  ```js
  function removeDuplicates(values) {
    // TODO: return a new array with each value once, in order of first appearance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Forbidden Letters

- **Difficulty:** Beginner
- **Concepts:** `has` on a Set, looping over the characters of a string
- **Problem description:** A word game forbids certain letters. The forbidden letters are stored in a Set of one-character strings. Return `true` if the word contains **any** forbidden letter, and `false` otherwise. The comparison is case-sensitive.
- **Input:** `word`: a string. `forbidden`: a Set of one-character strings.
- **Output:** `true` or `false`.
- **Constraints:** `word` may be empty and `forbidden` may be empty.
- **Example:**

  ```text
  Input:  hasForbiddenLetter('hello', new Set(['x', 'z']))
  Output: false
  Input:  hasForbiddenLetter('lazy', new Set(['x', 'z']))
  Output: true
  Input:  hasForbiddenLetter('', new Set(['x']))
  Output: false
  ```

- **Explanation:** `lazy` contains `z`, which is in the Set. `hello` contains none of the forbidden letters, and the empty word contains no letters at all.
- **Hints:**
  - **Hint 1:** Loop over the characters of `word` with `for...of`.
  - **Hint 2:** For each character ask the Set a yes/no question.
  - **Hint 3:** If `forbidden.has(letter)` return `true` right away; after the loop return `false`.
- **Starter code:**

  ```js
  function hasForbiddenLetter(word, forbidden) {
    // TODO: return true if any character of word is in the forbidden Set
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Pairs to Map

- **Difficulty:** Beginner
- **Concepts:** `new Map(pairs)`, a repeated key keeps its first position and its last value
- **Problem description:** Data often arrives as an array of `[key, value]` pairs, for example from a file or from `Object.entries`. Turn such an array into a Map. If a key appears in more than one pair, the **last** pair's value wins, but the key keeps the position of its first appearance.
- **Input:** `pairs`: an array of two-item arrays `[key, value]`.
- **Output:** A Map holding the entries.
- **Constraints:** Keys may be strings or numbers. The input array may be empty and must not be changed.
- **Example:**

  ```text
  Input:  pairsToMap([['a', 1], ['b', 2]])
  Output: Map(2) { 'a' => 1, 'b' => 2 }
  Input:  pairsToMap([['a', 1], ['b', 2], ['a', 9]])
  Output: Map(2) { 'a' => 9, 'b' => 2 }
  ```

- **Explanation:** In the second call `'a'` appears twice. The second pair replaces the value, and `'a'` stays in front of `'b'` because that is where it was first inserted.
- **Hints:**
  - **Hint 1:** The Map constructor can take an array as its argument. What shape must that array have?
  - **Hint 2:** What does the constructor do when it meets the same key twice?
  - **Hint 3:** `new Map(pairs)`.
- **Starter code:**

  ```js
  function pairsToMap(pairs) {
    // TODO: build and return a Map from the [key, value] pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Object to Map

- **Difficulty:** Beginner
- **Concepts:** `Object.entries`, `new Map`, object keys are text
- **Problem description:** Convert a plain object into a Map with the same entries. This is how you move from the object world (JSON data, configuration) to the Map world. Remember that an object's keys are always text, so a key written as `2` arrives in the Map as the text `'2'`.
- **Input:** `record`: a plain object.
- **Output:** A Map with one entry per own property of the object.
- **Constraints:** The object has only simple values. It may be empty.
- **Example:**

  ```text
  Input:  objectToMap({ x: 1, y: 2 })
  Output: Map(2) { 'x' => 1, 'y' => 2 }
  Input:  objectToMap({ 2: 'b', 1: 'a' })
  Output: Map(2) { '1' => 'a', '2' => 'b' }
  ```

- **Explanation:** The second object's keys are whole numbers, so JavaScript lists them in ascending order and as text, and the Map keeps that order.
- **Hints:**
  - **Hint 1:** Which `Object` function turns an object into an array of `[key, value]` pairs?
  - **Hint 2:** Which constructor turns an array of pairs into a Map?
  - **Hint 3:** `new Map(Object.entries(record))`.
- **Starter code:**

  ```js
  function objectToMap(record) {
    // TODO: return a Map with the same entries as the object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Map to Object

- **Difficulty:** Beginner
- **Concepts:** `Object.fromEntries`, keys become text, collisions
- **Problem description:** Convert a Map into a plain object, for example to print it with `JSON.stringify`. Every key becomes a text property name, so a number key `1` and a text key `'1'` end up as the **same** property, and the later entry wins. Predict what the second example returns before you run it.
- **Input:** `map`: a Map whose keys are strings or numbers.
- **Output:** A plain object.
- **Constraints:** Do not change the Map.
- **Example:**

  ```text
  Input:  mapToPlainObject(new Map([['a', 1], ['b', 2]]))
  Output: { a: 1, b: 2 }
  Input:  mapToPlainObject(new Map([[1, 'number'], ['1', 'text']]))
  Output: { '1': 'text' }
  ```

- **Explanation:** In the second Map there are two entries, but both keys turn into the text `'1'`. The object can hold only one such property, and the later value, `'text'`, replaces the earlier one.
- **Hints:**
  - **Hint 1:** `Object.fromEntries` is the reverse of `Object.entries`.
  - **Hint 2:** A Map is already something that produces `[key, value]` pairs when you loop over it.
  - **Hint 3:** `Object.fromEntries(map)`.
- **Starter code:**

  ```js
  function mapToPlainObject(map) {
    // TODO: return a plain object with one property per entry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Default Value

- **Difficulty:** Beginner
- **Concepts:** `has` versus a falsy check, `||` versus `??`, fix a described bug
- **Problem description:** The function below should return the value stored for a key, or `fallback` when the key is **missing**. It has a bug: a stored `0`, `''` or `false` is treated as missing and replaced by the fallback. Fix it. A key that exists but stores `undefined` counts as present, so `undefined` is returned for it.
- **Input:** `map`: a Map. `key`: any key. `fallback`: the value to use when the key is missing.
- **Output:** The stored value (even if falsy), or `fallback` when `map` has no such key.
- **Constraints:** Do not change the Map.
- **Example:**

  ```text
  Input:  getOrDefault(new Map([['lives', 0]]), 'lives', 3)
  Output: 0        (the buggy version returns 3)
  Input:  getOrDefault(new Map([['nick', '']]), 'nick', 'none')
  Output: ''
  Input:  getOrDefault(new Map(), 'age', 18)
  Output: 18
  ```

- **Explanation:** Both `0` and `''` are real stored values. Only the third call has a missing key and should use the fallback.
- **Hints:**
  - **Hint 1:** Which values count as "false" inside `||`?
  - **Hint 2:** Which Map method answers "is this key here?" without looking at the value?
  - **Hint 3:** If `map.has(key)` return `map.get(key)`, otherwise return `fallback`.
- **Starter code:**

  ```js
  function getOrDefault(map, key, fallback) {
    // BUG: this treats a stored 0, '' or false as missing
    // TODO: use the fallback only when the key is really missing
    return map.get(key) || fallback;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Add to a Running Total

- **Difficulty:** Beginner
- **Concepts:** read, change, write back, `get` with `?? 0`
- **Problem description:** A Map keeps a running total for each name. Add `amount` to the total stored under `key`, treating a missing key as a total of `0`. Store the new total back in the Map (the Map is changed in place), and also return it.
- **Input:** `totals`: a Map from string to number. `key`: a string. `amount`: a number, possibly negative or `0`.
- **Output:** The new total for `key`. The Map now holds that total.
- **Constraints:** Totals are numbers, never `undefined`.
- **Example:**

  ```text
  Input:  totals = Map { 'food' => 12 }, addToTotal(totals, 'food', 8)
  Output: 20      (totals is now Map { 'food' => 20 })
  Input:  totals = Map { 'food' => 20 }, addToTotal(totals, 'fun', 5)
  Output: 5       (totals is now Map { 'food' => 20, 'fun' => 5 })
  ```

- **Explanation:** The first call finds `12` and stores `12 + 8`. The second call finds nothing for `'fun'`, starts from `0`, and adds the new entry after the existing one.
- **Hints:**
  - **Hint 1:** What does `totals.get(key)` give for a new key, and what does `undefined + 5` produce?
  - **Hint 2:** Supply the starting value with `??`.
  - **Hint 3:** `const newTotal = (totals.get(key) ?? 0) + amount;` then `totals.set(key, newTotal)` and return `newTotal`.
- **Starter code:**

  ```js
  function addToTotal(totals, key, amount) {
    // TODO: add amount to the stored total (start from 0), store it, and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Move a Key to the End

- **Difficulty:** Beginner
- **Concepts:** insertion order, `delete` then `set`, `has`
- **Problem description:** Overwriting a key keeps its position, but sometimes you want an entry to become the **last** one, for example to mark it as most recently used. Write a function that moves an existing key to the end of the Map, keeping its value. Change the Map in place. Return `true` if the key was moved, and `false` (leaving the Map unchanged) if the key was not in the Map.
- **Input:** `map`: a Map. `key`: any key.
- **Output:** `true` or `false`. The Map's order changes only when the answer is `true`.
- **Constraints:** A stored value may be `undefined`, `0` or `''`, and the key must still be found and moved.
- **Example:**

  ```text
  Input:  map = Map { 'a' => 1, 'b' => 2, 'c' => 3 }, moveToEnd(map, 'a')
  Output: true      (the keys are now b, c, a, and a still holds 1)
  Input:  map = Map { 'a' => 1 }, moveToEnd(map, 'z')
  Output: false     (the Map is unchanged)
  ```

- **Explanation:** Deleting `'a'` removes it and adding it again puts it after `'c'`. The key `'z'` does not exist, so nothing happens.
- **Hints:**
  - **Hint 1:** What happens to a key's position when you `delete` it and then `set` it again?
  - **Hint 2:** You must read the value **before** deleting. Which method tells you whether the key exists, even if its value is falsy?
  - **Hint 3:** If `!map.has(key)` return `false`; otherwise save `map.get(key)`, `delete`, `set` it back, return `true`.
- **Starter code:**

  ```js
  function moveToEnd(map, key) {
    // TODO: move the key to the end, keeping its value; return true if it moved
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Format with forEach

- **Difficulty:** Beginner
- **Concepts:** `Map.prototype.forEach`, the callback receives the value first and the key second
- **Problem description:** Return an array of lines, one per entry, each written as `key: value`, in insertion order. Use the Map's own `forEach` method. Be careful: unlike `Object.entries`, the callback of a Map's `forEach` receives the **value first** and the **key second**.
- **Input:** `map`: a Map whose keys and values are strings or numbers.
- **Output:** An array of strings. An empty Map gives `[]`.
- **Constraints:** Do not use `for...of`; the point is the `forEach` callback.
- **Example:**

  ```text
  Input:  formatWithForEach(new Map([['a', 1], ['b', 2]]))
  Output: ['a: 1', 'b: 2']
  Input:  formatWithForEach(new Map())
  Output: []
  ```

- **Explanation:** For each entry the callback builds one line from its key and value, and the lines are collected in the order the entries were inserted.
- **Hints:**
  - **Hint 1:** Write the callback as `(value, key) => { ... }`. What goes wrong if you swap the names?
  - **Hint 2:** Create an empty array before the call and push into it from inside the callback.
  - **Hint 3:** `map.forEach((value, key) => { lines.push(key + ': ' + value); });` then return `lines`.
- **Starter code:**

  ```js
  function formatWithForEach(map) {
    // TODO: use map.forEach to build the lines, and return them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Pangram Check

- **Difficulty:** Beginner
- **Concepts:** a Set of letters, case folding, comparing `size` with 26
- **Problem description:** A **pangram** is a sentence that uses every letter of the English alphabet at least once. Return `true` if the sentence is a pangram. Ignore capital letters, spaces, digits and punctuation: only the letters `a` to `z` matter. Collect the letters you meet in a Set.
- **Input:** `sentence`: a string.
- **Output:** `true` or `false`.
- **Constraints:** Count only the ASCII letters `a` to `z` (either case). The empty string is not a pangram.
- **Example:**

  ```text
  Input:  isPangram('The quick brown fox jumps over the lazy dog')
  Output: true
  Input:  isPangram('Hello, world!')
  Output: false
  ```

- **Explanation:** The first sentence contains all 26 letters. The second has only a handful of distinct letters.
- **Hints:**
  - **Hint 1:** First convert the sentence to lower case so `T` and `t` are one letter.
  - **Hint 2:** Add a character to the Set only when it lies between `'a'` and `'z'`. How many letters would a pangram's Set hold?
  - **Hint 3:** Loop over the lower-case characters, `add` the letters, and return `letters.size === 26`.
- **Starter code:**

  ```js
  function isPangram(sentence) {
    // TODO: collect the distinct letters a-z in a Set and check there are 26
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Prune Small Entries

- **Difficulty:** Beginner
- **Concepts:** `delete` while looping, changing a Map in place
- **Problem description:** Remove every entry whose value is **less than** `minimum`, changing the Map in place, and return how many entries were removed. Deleting entries while looping over a Map or Set is safe in JavaScript, and the remaining entries keep their order.
- **Input:** `scores`: a Map from string to number. `minimum`: a number.
- **Output:** The number of removed entries. The Map keeps only entries with a value `>= minimum`.
- **Constraints:** Do not build a new Map: the same Map object must be changed.
- **Example:**

  ```text
  Input:  scores = Map { 'a' => 5, 'b' => 1, 'c' => 3, 'd' => 0 }, pruneSmallEntries(scores, 3)
  Output: 2     (scores is now Map { 'a' => 5, 'c' => 3 })
  Input:  scores = Map { 'a' => 5 }, pruneSmallEntries(scores, 3)
  Output: 0     (scores is unchanged)
  ```

- **Explanation:** `b` (1) and `d` (0) are below `3`, so they are deleted. `c` equals `3`, which is not less than `3`, so it stays.
- **Hints:**
  - **Hint 1:** Loop over `[key, value]` pairs of the Map.
  - **Hint 2:** Inside the loop you may call `scores.delete(key)`. Keep a counter of how many you deleted.
  - **Hint 3:** `if (value < minimum) { scores.delete(key); removed += 1; }`, then return `removed`.
- **Starter code:**

  ```js
  function pruneSmallEntries(scores, minimum) {
    // TODO: delete entries with a value below minimum, return how many were deleted
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Number Key or Text Key

- **Difficulty:** Beginner
- **Concepts:** key types in a Map versus a plain object, predict then implement
- **Problem description:** Store every item of `keys` as a key in **both** a new Map and a new plain object (the value can be `true`). Then return an object with the final number of keys in each: `{ mapSize, objectSize }`. A Map keeps `1` and `'1'` apart, while a plain object turns every key into text. Before writing code, predict the answer for `[1, '1']`.
- **Input:** `keys`: an array of numbers, strings, booleans, `null` or `undefined`.
- **Output:** An object `{ mapSize: <number>, objectSize: <number> }`.
- **Constraints:** `Object.keys` counts the object's own properties. The empty array gives `{ mapSize: 0, objectSize: 0 }`.
- **Example:**

  ```text
  Input:  compareKeyCounts([1, '1'])
  Output: { mapSize: 2, objectSize: 1 }
  Input:  compareKeyCounts([1, 2, 3])
  Output: { mapSize: 3, objectSize: 3 }
  Input:  compareKeyCounts([true, 'true'])
  Output: { mapSize: 2, objectSize: 1 }
  ```

- **Explanation:** In the first call the Map has two different keys, but both turn into the text `'1'` in the object, so it has one property. When all keys are different numbers, they become different text and nothing collides.
- **Hints:**
  - **Hint 1:** What does `object[1]` do to the key `1` before storing it?
  - **Hint 2:** Count the Map with `size` and the object with `Object.keys(...).length`.
  - **Hint 3:** Loop over `keys`; in each turn `map.set(key, true)` and `record[key] = true`.
- **Starter code:**

  ```js
  function compareKeyCounts(keys) {
    // TODO: store each key in a Map and a plain object, return { mapSize, objectSize }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Union of Two Sets

- **Difficulty:** Basic
- **Concepts:** union, building a new Set, not changing the inputs
- **Problem description:** Two school clubs keep their members in Sets. Return a **new** Set holding everyone who is in at least one club. Members of the first club come first (in their original order), followed by members of the second club who were not already included. Neither input Set may change. Do not use the built-in `union` method: write the loop.
- **Input:** `firstClub`, `secondClub`: Sets of strings.
- **Output:** A new Set.
- **Constraints:** Either Set may be empty.
- **Example:**

  ```text
  Input:  unionOf(new Set(['ana', 'ben']), new Set(['ben', 'cy']))
  Output: Set(3) { 'ana', 'ben', 'cy' }
  Input:  unionOf(new Set(), new Set(['dee']))
  Output: Set(1) { 'dee' }
  ```

- **Explanation:** `ben` is in both clubs but appears once in the union, because a Set stores each value once.
- **Hints:**
  - **Hint 1:** If you started with a copy of the first Set, what would still be missing?
  - **Hint 2:** `new Set(firstClub)` makes a copy. Which method adds one value to a Set, ignoring repeats?
  - **Hint 3:** Copy the first Set into `result`, then loop over the second Set and `add` each member.
- **Starter code:**

  ```js
  function unionOf(firstClub, secondClub) {
    // TODO: return a new Set with every member of either Set
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Intersection of Two Sets

- **Difficulty:** Basic
- **Concepts:** intersection, loop over one Set and ask the other with `has`
- **Problem description:** Two people list the films they have seen, each in a Set. Return a **new** Set of the films both have seen, in the order they appear in the first Set. Neither input may change. Do not use the built-in `intersection` method.
- **Input:** `seenByAna`, `seenByBen`: Sets of strings.
- **Output:** A new Set.
- **Constraints:** Either Set may be empty.
- **Example:**

  ```text
  Input:  intersectionOf(new Set(['up', 'cars', 'coco']), new Set(['coco', 'up', 'brave']))
  Output: Set(2) { 'up', 'coco' }
  Input:  intersectionOf(new Set(['up']), new Set(['cars']))
  Output: Set(0) {}
  ```

- **Explanation:** `up` and `coco` are in both Sets. They come out in the order of the first Set, where `up` precedes `coco`.
- **Hints:**
  - **Hint 1:** For each film in the first Set, what single question decides whether it belongs in the answer?
  - **Hint 2:** Which Set method answers that question in about one step?
  - **Hint 3:** Loop over the first Set; if `seenByBen.has(film)`, `add` it to `result`.
- **Starter code:**

  ```js
  function intersectionOf(seenByAna, seenByBen) {
    // TODO: return a new Set of the films present in both Sets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Difference of Two Sets

- **Difficulty:** Basic
- **Concepts:** difference, argument order matters
- **Problem description:** A shop has a Set of products it stocks and a Set of products customers asked for. Return a **new** Set of the products in the **first** Set that are **not** in the second, keeping the first Set's order. For example, "what do we stock that nobody asked for?". Do not use the built-in `difference` method.
- **Input:** `stocked`, `requested`: Sets of strings.
- **Output:** A new Set.
- **Constraints:** Either Set may be empty. Do not change the inputs.
- **Example:**

  ```text
  Input:  differenceOf(new Set(['tea', 'jam', 'rice']), new Set(['jam', 'salt']))
  Output: Set(2) { 'tea', 'rice' }
  Input:  differenceOf(new Set(['jam', 'salt']), new Set(['tea', 'jam', 'rice']))
  Output: Set(1) { 'salt' }
  ```

- **Explanation:** The two calls use the same Sets in the opposite order and give different answers: difference is **not** symmetric.
- **Hints:**
  - **Hint 1:** Which Set do you loop over, and which do you ask questions of?
  - **Hint 2:** You keep an item when the other Set does **not** have it.
  - **Hint 3:** Loop over `stocked`; if `!requested.has(product)`, `add` it to `result`.
- **Starter code:**

  ```js
  function differenceOf(stocked, requested) {
    // TODO: return a new Set of items in the first Set but not in the second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Subset Check

- **Difficulty:** Basic
- **Concepts:** subset, early exit, the empty Set
- **Problem description:** A recipe needs some ingredients, and the pantry holds others. Return `true` if **every** ingredient in the recipe Set is also in the pantry Set (the recipe is a **subset** of the pantry), and `false` otherwise. A recipe that needs nothing is a subset of any pantry. Two equal Sets are subsets of each other. Stop as soon as you find a missing ingredient.
- **Input:** `recipe`, `pantry`: Sets of strings.
- **Output:** `true` or `false`.
- **Constraints:** Either Set may be empty.
- **Example:**

  ```text
  Input:  isSubsetOf(new Set(['egg', 'flour']), new Set(['flour', 'egg', 'milk']))
  Output: true
  Input:  isSubsetOf(new Set(['egg', 'sugar']), new Set(['flour', 'egg', 'milk']))
  Output: false
  Input:  isSubsetOf(new Set(), new Set(['milk']))
  Output: true
  ```

- **Explanation:** In the second example `sugar` is missing, so the answer is `false`. In the third, there is nothing to check, so nothing can be missing.
- **Hints:**
  - **Hint 1:** What would a single missing item tell you immediately?
  - **Hint 2:** Loop over the recipe and ask the pantry about each ingredient.
  - **Hint 3:** If `!pantry.has(ingredient)` return `false`; after the loop return `true`.
- **Starter code:**

  ```js
  function isSubsetOf(recipe, pantry) {
    // TODO: return true when every recipe item is in the pantry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Symmetric Difference

- **Difficulty:** Basic
- **Concepts:** symmetric difference, combining two differences
- **Problem description:** Two weekly to-do lists are stored as Sets. Return a **new** Set of the tasks that appear in **exactly one** of the two lists, in other words, tasks on one list but not the other. Tasks from the first list come first, then those from the second. Do not change the inputs and do not use the built-in `symmetricDifference`.
- **Input:** `thisWeek`, `nextWeek`: Sets of strings.
- **Output:** A new Set.
- **Constraints:** Either Set may be empty.
- **Example:**

  ```text
  Input:  symmetricDifferenceOf(new Set(['a', 'b', 'c']), new Set(['b', 'c', 'd']))
  Output: Set(2) { 'a', 'd' }
  Input:  symmetricDifferenceOf(new Set(['x']), new Set(['x']))
  Output: Set(0) {}
  ```

- **Explanation:** `a` is only in the first list and `d` only in the second. `b` and `c` are in both and are removed. Identical lists have nothing in exactly one.
- **Hints:**
  - **Hint 1:** Which tasks belong to the answer from the first list? And from the second?
  - **Hint 2:** Each half is a difference you already know.
  - **Hint 3:** Add every `thisWeek` item missing from `nextWeek`, then every `nextWeek` item missing from `thisWeek`.
- **Starter code:**

  ```js
  function symmetricDifferenceOf(thisWeek, nextWeek) {
    // TODO: return a new Set of tasks that are in exactly one of the two Sets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Common to All Lists

- **Difficulty:** Basic
- **Concepts:** repeated intersection, an empty outer list, distinct results
- **Problem description:** Several friends each list the movies they like. Return an array of the movies that appear in **every** list, each once, in the order they first appear in the first list. If there are no lists at all, return an empty array. With a single list, the answer is that list without repeats.
- **Input:** `lists`: an array of arrays of numbers or strings (each inner array may contain repeats or be empty).
- **Output:** An array of the shared values.
- **Constraints:** Do not change the input lists. Compare values exactly (`1` and `'1'` differ).
- **Example:**

  ```text
  Input:  commonToAllLists([[1, 2, 3, 4], [2, 3, 5], [3, 2, 9]])
  Output: [2, 3]
  Input:  commonToAllLists([['a', 'b', 'a']])
  Output: ['a', 'b']
  Input:  commonToAllLists([[1, 2], [3]])
  Output: []
  Input:  commonToAllLists([])
  Output: []
  ```

- **Explanation:** Only `2` and `3` occur in all three lists, and `2` comes before `3` in the first list. With no lists there is nothing to share.
- **Hints:**
  - **Hint 1:** Start with the values of the first list. What must happen to them as you meet each further list?
  - **Hint 2:** After each list, keep only the values that list also contains: an intersection, repeated.
  - **Hint 3:** `common` starts as a Set of the first list. For each other list build a Set, keep the values of `common` that the new Set has, and stop early when `common` is empty.
- **Starter code:**

  ```js
  function commonToAllLists(lists) {
    // TODO: return the values present in every inner list, each once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Remove Blocked Words

- **Difficulty:** Basic
- **Concepts:** a Set as a fast filter, normalising case, keeping original spelling
- **Problem description:** A chat filter removes unwanted words. Given the list of words in a message and a list of blocked words, return the message words that are **not** blocked. Ignore case when comparing (`'DARN'` is blocked by `'darn'`), but keep the surviving words exactly as written and in their original order. Repeated allowed words stay repeated. Put the blocked words into a Set so each check takes about one step.
- **Input:** `words`: an array of strings. `blockedWords`: an array of strings.
- **Output:** A new array of the allowed words.
- **Constraints:** Either array may be empty. Do not change the inputs.
- **Example:**

  ```text
  Input:  removeBlockedWords(['Hello', 'darn', 'World', 'DARN'], ['Darn'])
  Output: ['Hello', 'World']
  Input:  removeBlockedWords(['go', 'go'], ['stop'])
  Output: ['go', 'go']
  ```

- **Explanation:** `darn` and `DARN` both match the blocked word `Darn` when case is ignored. In the second call nothing is blocked, so both `go` words stay.
- **Hints:**
  - **Hint 1:** What should you store in the Set so that `Darn`, `darn` and `DARN` are one thing?
  - **Hint 2:** Store lower-case blocked words, and compare each message word after lower-casing it, but push the **original** word.
  - **Hint 3:** Build `blocked` from `blockedWords` with `toLowerCase()`. Loop over `words`; if `!blocked.has(word.toLowerCase())` push `word`.
- **Starter code:**

  ```js
  function removeBlockedWords(words, blockedWords) {
    // TODO: return the words that are not blocked, ignoring case when comparing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Follow the Arrows

- **Difficulty:** Basic
- **Concepts:** visited tracking with a Set, `get` returning `undefined` at a dead end
- **Problem description:** A treasure hunt gives each clue the name of the next clue. The clues are stored in a Map from place to next place. Starting at `start`, follow the arrows and record every place you visit, in order. Stop when you reach a place with no arrow (a dead end), or when the next place is one you have **already visited** (you would walk in circles forever). Return `{ path, loops }`, where `loops` is `true` only if you stopped because of a repeat.
- **Input:** `links`: a Map from place (string) to next place (string). `start`: a string.
- **Output:** An object with `path` (an array of the visited places in order) and `loops` (a boolean).
- **Constraints:** A place is never mapped to `undefined`. `start` may not be a key of `links`; it still counts as visited.
- **Example:**

  ```text
  Input:  followUntilRepeat(new Map([['a', 'b'], ['b', 'c'], ['c', 'a']]), 'a')
  Output: { path: ['a', 'b', 'c'], loops: true }
  Input:  followUntilRepeat(new Map([['a', 'b'], ['b', 'c']]), 'a')
  Output: { path: ['a', 'b', 'c'], loops: false }
  Input:  followUntilRepeat(new Map(), 'z')
  Output: { path: ['z'], loops: false }
  ```

- **Explanation:** In the first call, after `c` the next place is `a`, which is already visited, so we stop with `loops: true`. In the second, `c` has no arrow. In the third, `z` has no arrow either, but it was still visited.
- **Hints:**
  - **Hint 1:** You need two things: the order of the visits and a fast "have I been here?" test.
  - **Hint 2:** A `while` loop can run while the current place is not `undefined`. What does `links.get(place)` return at a dead end?
  - **Hint 3:** Each turn: if `visited.has(current)` return with `loops: true`; otherwise `add` it, push it onto `path`, and set `current = links.get(current)`.
- **Starter code:**

  ```js
  function followUntilRepeat(links, start) {
    // TODO: follow the arrows, return { path, loops }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Count Distinct Objects

- **Difficulty:** Basic
- **Concepts:** identity versus contents, a Set of objects, `JSON.stringify` as a text key
- **Problem description:** Two objects can be the same object, or only look the same. Given an array of plain objects, return `{ byIdentity, byContents }`: `byIdentity` is the number of **different objects** (a Set of the objects themselves counts these), and `byContents` is the number of different **contents**, found by turning each object into text with `JSON.stringify` and counting the distinct texts. Predict both numbers for the example before coding.
- **Input:** `items`: an array of plain objects with simple values (strings, numbers, booleans). Properties are always written in the same order.
- **Output:** An object with two whole numbers.
- **Constraints:** The empty array gives `{ byIdentity: 0, byContents: 0 }`.
- **Example:**

  ```text
  Input:  a = { id: 1, name: 'x' }, b = { id: 1, name: 'x' }, c = { id: 2, name: 'y' }
          countDistinctObjects([a, b, a])
  Output: { byIdentity: 2, byContents: 1 }
  Input:  countDistinctObjects([a, b, c])
  Output: { byIdentity: 3, byContents: 2 }
  ```

- **Explanation:** In the first call `a` and `b` are two separate objects (identity count `2`) with identical contents (content count `1`). In the second, `c` adds a different object with different contents.
- **Hints:**
  - **Hint 1:** What does a Set do when you add an object: compare its properties, or the object itself?
  - **Hint 2:** Two objects with the same properties give the same text from `JSON.stringify`, and text compares by value.
  - **Hint 3:** Keep two Sets. `add(item)` to the first and `add(JSON.stringify(item))` to the second, then return both sizes.
- **Starter code:**

  ```js
  function countDistinctObjects(items) {
    // TODO: return { byIdentity, byContents }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Unique Records by id

- **Difficulty:** Basic
- **Concepts:** deduplicating objects by one field, a seen Set of ids, first occurrence wins
- **Problem description:** A list of customer records may contain the same customer more than once, identified by `id`. Return a new array that keeps only the **first** record for every `id`, in the original order. Ids can be numbers or strings, and `1` and `'1'` count as different ids. Do not change the records.
- **Input:** `records`: an array of objects, each with an `id` property (number or string).
- **Output:** A new array of records.
- **Constraints:** The empty array gives `[]`. Other properties are ignored when deciding whether a record is a repeat.
- **Example:**

  ```text
  Input:  uniqueById([{ id: 1, name: 'Ana' }, { id: 2, name: 'Ben' }, { id: 1, name: 'Ana again' }])
  Output: [{ id: 1, name: 'Ana' }, { id: 2, name: 'Ben' }]
  Input:  uniqueById([{ id: 1 }, { id: '1' }])
  Output: [{ id: 1 }, { id: '1' }]
  ```

- **Explanation:** The third record repeats id `1`, so it is dropped and the first one stays. In the second call the number `1` and the text `'1'` are different ids, so both records stay.
- **Hints:**
  - **Hint 1:** What do you need to remember about each record you have already kept?
  - **Hint 2:** Only the id matters, so store ids, not records.
  - **Hint 3:** Loop over the records. If `!seenIds.has(record.id)`, `add` the id and push the record into the result.
- **Starter code:**

  ```js
  function uniqueById(records) {
    // TODO: return the first record for each id, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Rank a Score Board

- **Difficulty:** Intermediate
- **Concepts:** Map to an array of pairs, `sort` with a comparator, array of pairs back to a Map
- **Problem description:** A Map has no `sort` method, so ranking its entries takes three steps: copy the entries into an array of `[name, score]` pairs, sort that array with a comparator, and build a new Map from the sorted pairs. Return a **new** Map with the same entries ordered by score, highest first. Players with the same score keep their original relative order. The original Map must not change.
- **Input:** `scores`: a Map from name (string) to score (number).
- **Output:** A new Map in ranked order.
- **Constraints:** The empty Map gives an empty Map.
- **Example:**

  ```text
  Input:  rankScoreBoard(new Map([['Ana', 82], ['Ben', 95], ['Chen', 70], ['Dee', 95]]))
  Output: Map(4) { 'Ben' => 95, 'Dee' => 95, 'Ana' => 82, 'Chen' => 70 }
  ```

- **Explanation:** `Ben` and `Dee` tie on `95`. `Ben` was inserted first, so he stays ahead (the standard `sort` is stable, meaning equal items keep their order).
- **Hints:**
  - **Hint 1:** `[...scores]` gives you an array of `[name, score]` pairs.
  - **Hint 2:** In the comparator `(first, second) => ...`, which item of each pair holds the score? Remember the comparator idea from Sorting Basics: a negative result puts `first` before `second`.
  - **Hint 3:** `pairs.sort((first, second) => second[1] - first[1])`, then `new Map(pairs)`.
- **Starter code:**

  ```js
  function rankScoreBoard(scores) {
    // TODO: return a new Map ordered by score, highest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Group Words by Length

- **Difficulty:** Intermediate
- **Concepts:** a Map whose values are arrays, number keys, pushing into a stored array
- **Problem description:** Return a Map from word length to the list of words of that length. Keys are **numbers** (not text, as they would be in a plain object). Lengths appear in the Map in the order they first occur in the input, and the words inside each list keep their input order.
- **Input:** `words`: an array of strings.
- **Output:** A Map from number to array of strings.
- **Constraints:** The empty array gives an empty Map. Repeated words are kept.
- **Example:**

  ```text
  Input:  groupWordsByLength(['tea', 'jam', 'cake', 'fig', 'rice'])
  Output: Map(2) { 3 => ['tea', 'jam', 'fig'], 4 => ['cake', 'rice'] }
  Input:  groupWordsByLength([])
  Output: Map(0) {}
  ```

- **Explanation:** `tea`, `jam` and `fig` all have 3 letters. `cake` and `rice` have 4. The key `3` appears before `4` because a 3-letter word came first.
- **Hints:**
  - **Hint 1:** For each word, what do you need to find or create before you can add the word?
  - **Hint 2:** When the length is not a key yet, `set` an empty array for it. Because arrays are stored by reference, pushing into the array you got back changes the stored one.
  - **Hint 3:** `if (!groups.has(length)) { groups.set(length, []); }` then `groups.get(length).push(word);`.
- **Starter code:**

  ```js
  function groupWordsByLength(words) {
    // TODO: return a Map from length (a number) to the array of words with that length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Merge Two Ledgers

- **Difficulty:** Intermediate
- **Concepts:** combining two Maps, shared keys, not changing the inputs
- **Problem description:** Two shops each keep a ledger Map from product name to units sold. Return a **new** Map with every product from either ledger. A product in both ledgers gets the **sum** of its two numbers. Products of the first ledger come first (in order), then products found only in the second ledger. Neither input may change.
- **Input:** `first`, `second`: Maps from string to number.
- **Output:** A new Map from string to number.
- **Constraints:** Either Map may be empty. A value of `0` is real data and the entry must stay.
- **Example:**

  ```text
  Input:  mergeTotals(new Map([['tea', 5], ['jam', 2]]), new Map([['jam', 3], ['rice', 1]]))
  Output: Map(3) { 'tea' => 5, 'jam' => 5, 'rice' => 1 }
  ```

- **Explanation:** `jam` sells `2` in one shop and `3` in the other, so the merged total is `5`. `tea` and `rice` appear in one ledger each and keep their numbers.
- **Hints:**
  - **Hint 1:** Start from a copy of the first ledger: `new Map(first)` copies the entries.
  - **Hint 2:** For each entry of the second ledger, read the current total (or `0`) and add the new amount.
  - **Hint 3:** `merged.set(product, (merged.get(product) ?? 0) + units)`.
- **Starter code:**

  ```js
  function mergeTotals(first, second) {
    // TODO: return a new Map with the combined totals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Compare Two Maps

- **Difficulty:** Intermediate
- **Concepts:** `has` versus `get`, three lists from one comparison
- **Problem description:** A settings file is saved as a Map, then edited. Compare the **before** and **after** Maps and report the differences as arrays of keys: `added` (keys only in `after`, in the order of `after`), `removed` (keys only in `before`, in the order of `before`) and `changed` (keys in both whose values are not `===`, in the order of `before`). Use `has` to decide whether a key exists, not whether its value is truthy.
- **Input:** `before`, `after`: Maps from string to number or string.
- **Output:** An object `{ added, removed, changed }` of arrays.
- **Constraints:** Do not change the Maps. Values are compared with `===`.
- **Example:**

  ```text
  Input:  diffMaps(new Map([['a', 1], ['b', 2], ['c', 3]]), new Map([['b', 2], ['c', 9], ['d', 4]]))
  Output: { added: ['d'], removed: ['a'], changed: ['c'] }
  Input:  diffMaps(new Map([['x', 1]]), new Map([['x', 1]]))
  Output: { added: [], removed: [], changed: [] }
  ```

- **Explanation:** `a` vanished, `d` is new, `c` kept its key but changed value, and `b` is identical so it is not reported.
- **Hints:**
  - **Hint 1:** One pass over `before` can find both removed and changed keys. Which pass finds added keys?
  - **Hint 2:** For each key of `before`, `after.has(key)` decides between "removed" and "maybe changed".
  - **Hint 3:** Loop over `before`: missing in `after` goes to `removed`, different value goes to `changed`. Loop over `after`: missing in `before` goes to `added`.
- **Starter code:**

  ```js
  function diffMaps(before, after) {
    // TODO: return { added, removed, changed } as arrays of keys
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Same Entries?

- **Difficulty:** Intermediate
- **Concepts:** comparing Maps, a missing key versus a stored `undefined`
- **Problem description:** Return `true` when two Maps have exactly the same keys and each key has the same value (compared with `===`). The order of the entries does not matter. Take care with a naive check such as `second.get(key) === value`: a missing key also gives `undefined`, so it can wrongly match a stored `undefined`.
- **Input:** `first`, `second`: Maps. Values are never `NaN`.
- **Output:** `true` or `false`.
- **Constraints:** Do not change the Maps. Do not compare through `JSON.stringify`.
- **Example:**

  ```text
  Input:  mapsHaveSameEntries(new Map([['a', 1], ['b', 2]]), new Map([['b', 2], ['a', 1]]))
  Output: true
  Input:  mapsHaveSameEntries(new Map([['a', undefined]]), new Map([['b', undefined]]))
  Output: false
  ```

- **Explanation:** The first pair has the same entries in a different order. In the second pair the keys differ, even though looking up `'a'` in the second Map also returns `undefined`.
- **Hints:**
  - **Hint 1:** If the sizes differ, can the Maps be the same?
  - **Hint 2:** With equal sizes, it is enough that every key of the first Map exists in the second Map with the same value.
  - **Hint 3:** Compare `size`; then for each `[key, value]` of `first` return `false` if `!second.has(key)` or `second.get(key) !== value`.
- **Starter code:**

  ```js
  function mapsHaveSameEntries(first, second) {
    // TODO: return true when both Maps have the same keys with the same values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Unique Pairs

- **Difficulty:** Intermediate
- **Concepts:** a text key for a compound value, arrays are not equal by contents
- **Problem description:** A map app records clicked squares as `[column, row]` pairs, with repeats. Return the distinct squares, keeping the first occurrence of each, in the original order. The pair `[1, 2]` and the pair `[2, 1]` are **different** squares. Try `new Set([[1, 2], [1, 2]]).size` first: it is `2`, because each array is a separate object. Build a **text key** from the two numbers and store that in the Set instead.
- **Input:** `pairs`: an array of two-item arrays of whole numbers (possibly negative).
- **Output:** A new array holding the first occurrence of each distinct pair (the original pair arrays, not copies).
- **Constraints:** The empty array gives `[]`. Do not change the input.
- **Example:**

  ```text
  Input:  uniquePairs([[1, 2], [3, 4], [1, 2], [2, 1]])
  Output: [[1, 2], [3, 4], [2, 1]]
  Input:  uniquePairs([[-1, 0], [-1, 0]])
  Output: [[-1, 0]]
  ```

- **Explanation:** The second `[1, 2]` repeats the first and is dropped. `[2, 1]` has the same numbers in the other order, so it is a different square and stays.
- **Hints:**
  - **Hint 1:** What kind of value compares by contents inside a Set: an array, or a string?
  - **Hint 2:** Join the two numbers with a separator that cannot appear inside a number, such as a comma: `'1,2'`.
  - **Hint 3:** For each pair compute `key = pair[0] + ',' + pair[1]`; if the key is new, `add` it and push the pair.
- **Starter code:**

  ```js
  function uniquePairs(pairs) {
    // TODO: return the distinct pairs, first occurrence of each, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Unique Unordered Pairs

- **Difficulty:** Intermediate
- **Concepts:** normalising a key before storing it, `Math.min` and `Math.max`
- **Problem description:** Roads connect towns numbered with whole numbers, and a road from town 3 to town 5 is the **same road** as one from 5 to 3. Given a list of roads written as `[from, to]` pairs, return the distinct roads, keeping the first occurrence of each as it was written, in the original order. The trick is to make both spellings produce the same key: always put the smaller number first when you build it.
- **Input:** `roads`: an array of two-item arrays of whole numbers.
- **Output:** A new array of the first occurrence of each distinct road.
- **Constraints:** The empty array gives `[]`. A road from a town to itself is allowed, for example `[4, 4]`.
- **Example:**

  ```text
  Input:  uniqueUnorderedPairs([[1, 2], [2, 1], [3, 3], [1, 2]])
  Output: [[1, 2], [3, 3]]
  Input:  uniqueUnorderedPairs([[5, 1], [1, 5]])
  Output: [[5, 1]]
  ```

- **Explanation:** `[2, 1]` is the same road as `[1, 2]`. In the second call the first spelling, `[5, 1]`, is the one kept.
- **Hints:**
  - **Hint 1:** What do `[5, 1]` and `[1, 5]` have in common that you can compute?
  - **Hint 2:** Sort the two numbers mentally: the smaller one goes first. Which `Math` functions give the smaller and the larger?
  - **Hint 3:** `key = Math.min(from, to) + ',' + Math.max(from, to)`, then use a Set of keys as in Problem 36.
- **Starter code:**

  ```js
  function uniqueUnorderedPairs(roads) {
    // TODO: return the distinct roads, treating [a, b] and [b, a] as the same
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Does the Path Cross Itself?

- **Difficulty:** Intermediate
- **Concepts:** visited tracking on a grid, text keys for coordinates
- **Problem description:** A walker starts at the position `(0, 0)` and follows a string of moves: `'N'` adds 1 to `y`, `'S'` subtracts 1 from `y`, `'E'` adds 1 to `x`, `'W'` subtracts 1 from `x`. Return `true` if the walker ever stands on a position it has stood on before (the starting position counts as visited at the beginning), and `false` if every step reaches a new position.
- **Input:** `moves`: a string made only of the letters `N`, `S`, `E` and `W`.
- **Output:** `true` or `false`.
- **Constraints:** `moves` may be empty.
- **Example:**

  ```text
  Input:  pathRevisitsPlace('NESW')
  Output: true       (the walker is back at (0, 0))
  Input:  pathRevisitsPlace('NNEE')
  Output: false
  Input:  pathRevisitsPlace('')
  Output: false
  ```

- **Explanation:** `NESW` visits `(0,1)`, `(1,1)`, `(1,0)` and then `(0,0)`, which is the starting position. `NNEE` visits four new positions.
- **Hints:**
  - **Hint 1:** Keep the current `x` and `y` in two variables, and update them for each letter.
  - **Hint 2:** A position is two numbers. Turn it into one string such as `'0,1'` so a Set can compare it.
  - **Hint 3:** Start with `visited = new Set(['0,0'])`. After each move build the key; if `visited.has(key)` return `true`, otherwise `add` it.
- **Starter code:**

  ```js
  function pathRevisitsPlace(moves) {
    // TODO: return true if the walker ever returns to a position already visited
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: A Notebook for Objects

- **Difficulty:** Intermediate
- **Concepts:** a Map keyed by objects, values that are arrays, closures
- **Problem description:** Build a small notebook that attaches notes to **particular objects** without changing those objects. `makeNoteBook()` returns an object with three functions: `addNote(item, text)` stores a note for that exact object; `notesFor(item)` returns an array of its notes in the order they were added (an empty array if there are none), and the returned array must be a **copy** so callers cannot damage the notebook; `itemCount()` returns how many different objects have notes. Inside, keep one Map from item to its array of notes. A look-alike object is a different object and has its own notes.
- **Input:** `makeNoteBook()` takes no input. `item` is any object; `text` is a string.
- **Output:** An object `{ addNote, notesFor, itemCount }`.
- **Constraints:** Two notebooks made by two calls to `makeNoteBook` are independent.
- **Example:**

  ```text
  Input:  book = makeNoteBook(); door = { name: 'door' }; copyOfDoor = { name: 'door' }
          book.addNote(door, 'squeaks'); book.addNote(door, 'needs paint')
  Output: book.notesFor(door)       -> ['squeaks', 'needs paint']
          book.notesFor(copyOfDoor) -> []
          book.itemCount()          -> 1
  ```

- **Explanation:** Both notes went to the one `door` object. `copyOfDoor` looks identical but is another object, so it has no notes.
- **Hints:**
  - **Hint 1:** Where can the Map live so that all three functions share it but nobody else can touch it?
  - **Hint 2:** Declare the Map inside `makeNoteBook`, and define the three functions inside it too, so they can all see it.
  - **Hint 3:** In `addNote`, if `!notes.has(item)` do `notes.set(item, [])`, then `notes.get(item).push(text)`. In `notesFor`, return `[...notes.get(item)]` or `[]`.
- **Starter code:**

  ```js
  function makeNoteBook() {
    // TODO: create a Map inside this function, define addNote, notesFor and itemCount
    // TODO: return an object holding the three functions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: First Shared Item

- **Difficulty:** Intermediate
- **Concepts:** replacing a nested loop with a Set, counting operations
- **Problem description:** Return the first item of `listA` (in `listA`'s order) that also appears somewhere in `listB`, or `undefined` if the lists share nothing. A beginner's answer compares every item of `listA` with every item of `listB` using two nested loops, which does about `n × m` comparisons. Instead, put `listB` into a Set once and ask it about each item of `listA`. The solution section counts the operations of both versions so you can see the gap.
- **Input:** `listA`, `listB`: arrays of numbers or strings.
- **Output:** The first shared item, or `undefined`.
- **Constraints:** Do not use nested loops, `includes` or `indexOf`. Either list may be empty.
- **Example:**

  ```text
  Input:  firstSharedItem([4, 7, 9], [9, 7, 1])
  Output: 7
  Input:  firstSharedItem([1, 2], [3])
  Output: undefined
  ```

- **Explanation:** `4` is not in the second list, but `7` is, and `7` comes before `9` in the first list, so `7` is the answer.
- **Hints:**
  - **Hint 1:** Which list should be turned into a Set, and which one should you walk through?
  - **Hint 2:** Build the Set once, before the loop, not inside it.
  - **Hint 3:** `const inB = new Set(listB);` then loop over `listA` and return the first `item` with `inB.has(item)`.
- **Starter code:**

  ```js
  function firstSharedItem(listA, listB) {
    // TODO: return the first item of listA that is also in listB, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Recent Searches

- **Difficulty:** Medium
- **Concepts:** insertion order as a recency list, `delete` then `add`, evicting the oldest
- **Problem description:** A search box remembers the last few distinct searches in a Set, ordered from **oldest to newest**. Write `addRecentSearch(recent, term, limit)` that records a new search. If `term` is already in the Set, it moves to the newest position (end). If the Set then holds more than `limit` terms, remove the **oldest** term (the first one when you loop). Change the Set in place and return the term that was removed, or `undefined` when nothing was removed.
- **Input:** `recent`: a Set of strings, never larger than `limit` before the call. `term`: a string. `limit`: a whole number `>= 1`.
- **Output:** The evicted term, or `undefined`.
- **Constraints:** Searching for a term that is already present never evicts anything.
- **Example:**

  ```text
  Input:  recent = Set { 'a', 'b', 'c' }, addRecentSearch(recent, 'b', 3)
  Output: undefined      (recent is now a, c, b)
  Input:  recent = Set { 'a', 'c', 'b' }, addRecentSearch(recent, 'd', 3)
  Output: 'a'            (recent is now c, b, d)
  ```

- **Explanation:** In the first call `b` is already known, so it only moves to the end and the size stays `3`. In the second call `d` makes the size `4`, which is over the limit, so the oldest term `a` is removed.
- **Hints:**
  - **Hint 1:** How can you move a value to the end of a Set? Think of what happens when you delete it and add it again.
  - **Hint 2:** After adding, compare `recent.size` with `limit`.
  - **Hint 3:** `recent.delete(term); recent.add(term);` then, if `recent.size > limit`, loop over `recent`, delete the first value you meet and return it.
- **Starter code:**

  ```js
  function addRecentSearch(recent, term, limit) {
    // TODO: make term the newest entry; evict and return the oldest if over the limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Happy Numbers

- **Difficulty:** Medium
- **Concepts:** detecting a repeat with a visited Set, digit manipulation
- **Problem description:** Take a positive whole number and replace it by the **sum of the squares of its digits**. Repeat. Some numbers eventually reach `1` (they are called **happy**); the others fall into a loop and never reach `1`. For example `19` goes `19 -> 82 -> 68 -> 100 -> 1`, so it is happy. Return `true` for a happy number and `false` otherwise. Use a Set of the numbers already seen to notice that the sequence has entered a loop.
- **Input:** `n`: a whole number `>= 1`.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= n <= 2000000`. The sequence always either reaches `1` or repeats a number.
- **Example:**

  ```text
  Input:  isHappyNumber(19)
  Output: true       (19 -> 82 -> 68 -> 100 -> 1)
  Input:  isHappyNumber(2)
  Output: false      (2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4, and 4 repeats)
  Input:  isHappyNumber(1)
  Output: true
  ```

- **Explanation:** For `19`: `1*1 + 9*9 = 82`, then `8*8 + 2*2 = 68`, then `6*6 + 8*8 = 100`, then `1 + 0 + 0 = 1`. For `2` the sequence returns to `4`, which was already seen, so it will cycle forever.
- **Hints:**
  - **Hint 1:** First write a small helper that returns the sum of the squared digits of a number (use `% 10` and `Math.floor(x / 10)`).
  - **Hint 2:** The loop should stop in two cases. What are they?
  - **Hint 3:** While `current !== 1` and `!seen.has(current)`: add `current` to `seen`, then replace it with its sum of squared digits. At the end return `current === 1`.
- **Starter code:**

  ```js
  function isHappyNumber(n) {
    // TODO: return true if repeating "sum of squared digits" reaches 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Available Courses

- **Difficulty:** Medium
- **Concepts:** iterating a Map whose values are arrays, a membership check in a Set, skipping completed items
- **Problem description:** A college stores each course with the list of courses required before it, in a Map. A student's finished courses are kept in a Set. Return an array of the courses the student **can take now**: courses the student has not completed yet whose prerequisites are **all** completed. Keep the order of the Map. A course with no prerequisites (an empty array) is available as long as it is not completed.
- **Input:** `prerequisites`: a Map from course (string) to an array of required courses. `completed`: a Set of course names.
- **Output:** An array of course names.
- **Constraints:** Do not change the inputs. An empty Map gives `[]`.
- **Example:**

  ```text
  Input:  prerequisites = Map { 'math2' => ['math1'], 'physics' => ['math1', 'math2'],
                                'math1' => [], 'art' => [] }
          availableCourses(prerequisites, new Set(['math1']))
  Output: ['math2', 'art']
  ```

- **Explanation:** `math2` needs only `math1`, which is done. `physics` also needs `math2`, which is not. `math1` is already completed. `art` needs nothing.
- **Hints:**
  - **Hint 1:** Loop over the Map's `[course, required]` entries. What disqualifies a course at once?
  - **Hint 2:** For the rest, every item of `required` must pass the Set's `has` check.
  - **Hint 3:** `if (completed.has(course)) continue;` then `required.every((need) => completed.has(need))` decides whether to push.
- **Starter code:**

  ```js
  function availableCourses(prerequisites, completed) {
    // TODO: return the courses that can be taken now, in Map order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Build a Follow Graph

- **Difficulty:** Medium
- **Concepts:** a Map whose values are Sets, creating entries on demand, every person as a key
- **Problem description:** A social app records follows as `[follower, followed]` pairs. Build a Map from **each person** to the Set of people they follow. Every person who appears on either side of any pair must be a key, even if they follow nobody (their Set is empty). A repeated pair adds nothing new. People are keys in the order they first appear when reading each pair left to right.
- **Input:** `follows`: an array of two-item arrays of strings `[follower, followed]`.
- **Output:** A Map from string to a Set of strings.
- **Constraints:** The empty array gives an empty Map. A person may follow themselves.
- **Example:**

  ```text
  Input:  buildFollowGraph([['ana', 'ben'], ['ana', 'cy'], ['ben', 'ana'], ['ana', 'ben']])
  Output: Map(3) { 'ana' => Set { 'ben', 'cy' }, 'ben' => Set { 'ana' }, 'cy' => Set {} }
  ```

- **Explanation:** `cy` never follows anyone, but is followed, so `cy` still gets a key with an empty Set. The last pair repeats the first, and the Set ignores it.
- **Hints:**
  - **Hint 1:** For each pair, which two names might need a brand-new entry?
  - **Hint 2:** Creating an entry means `set(name, new Set())`, and you only do it when `has(name)` is false.
  - **Hint 3:** Ensure both names exist, then `graph.get(follower).add(followed)`.
- **Starter code:**

  ```js
  function buildFollowGraph(follows) {
    // TODO: return a Map from person to the Set of people they follow
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Mutual Follows

- **Difficulty:** Medium
- **Concepts:** reading a Map of Sets, `get` with optional chaining, avoiding double counting
- **Problem description:** Two people are **mutual follows** when each follows the other. Given a follow graph (a Map from person to the Set of people they follow, like the one built in Problem 44), return an array of the mutual pairs written as `'first & second'`, with the two names in alphabetical order inside each string and each pair reported once. The final array must be sorted alphabetically. Someone who follows themselves does not form a pair. A followed person who is not a key of the graph follows nobody.
- **Input:** `graph`: a Map from string to a Set of strings.
- **Output:** A sorted array of strings.
- **Constraints:** Do not change the graph. An empty graph gives `[]`.
- **Example:**

  ```text
  Input:  findMutualFollows(new Map([
            ['ana', new Set(['ben', 'cy'])],
            ['ben', new Set(['ana', 'cy'])],
            ['cy', new Set(['ana'])]]))
  Output: ['ana & ben', 'ana & cy']
  ```

- **Explanation:** `ana` and `ben` follow each other, and so do `ana` and `cy`. `ben` follows `cy`, but `cy` does not follow `ben` back.
- **Hints:**
  - **Hint 1:** For each person and each person they follow, what single lookup tells you whether the follow is returned?
  - **Hint 2:** Every mutual pair shows up twice (once from each side). How can comparing the names with `<` report it only once?
  - **Hint 3:** `graph.get(other)?.has(person)` is `true` for a returned follow (and `undefined` when `other` is not a key). Push `person + ' & ' + other` only when `person < other`, then sort.
- **Starter code:**

  ```js
  function findMutualFollows(graph) {
    // TODO: return the sorted array of 'a & b' strings for mutual follows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Unique Email Addresses

- **Difficulty:** Medium
- **Concepts:** normalising text before storing it, a Set of normalised keys, string methods
- **Problem description:** An email service treats some different-looking addresses as one mailbox. In the **local part** (the text before `@`): all dots are ignored, and everything from the first `+` onward is ignored. The **domain** (the text after `@`) is left exactly as it is, dots included. For example `ana.b+news@mail.com` and `anab@mail.com` reach the same mailbox. Return the number of distinct mailboxes in a list of addresses.
- **Input:** `emails`: an array of strings, each with exactly one `@`, and at least one letter in the local part before any `+`.
- **Output:** A whole number: the count of distinct normalised addresses.
- **Constraints:** The empty array gives `0`. Comparison is case-sensitive.
- **Example:**

  ```text
  Input:  countUniqueEmails(['ana.b+news@mail.com', 'anab@mail.com', 'ana.b@other.com'])
  Output: 2
  Input:  countUniqueEmails(['a@x.com', 'a@xc.om'])
  Output: 2
  ```

- **Explanation:** The first two addresses both normalise to `anab@mail.com`. The third has a different domain. In the second example the dots in the **domain** are not removed, so `x.com` and `xc.om` stay different.
- **Hints:**
  - **Hint 1:** Split the address at `@` to get the local part and the domain.
  - **Hint 2:** In the local part, cut at the first `+` (`indexOf` and `slice`), then remove dots (`split('.')` then `join('')`).
  - **Hint 3:** Put `local + '@' + domain` into a Set for every address, and return `size`.
- **Starter code:**

  ```js
  function countUniqueEmails(emails) {
    // TODO: normalise each address, return how many distinct results there are
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Reachable Towns

- **Difficulty:** Medium
- **Concepts:** visited tracking with a Set, a to-do list, a Map of arrays
- **Problem description:** A courier can drive along **one-way roads**. The roads are stored in a Map: each town maps to an array of the towns you can reach directly from it. Starting in `start`, find every town the courier can reach by following roads any number of times, including `start` itself. Return the towns sorted alphabetically. Roads can form loops, so you must remember which towns you have already handled.
- **Input:** `roads`: a Map from town (string) to an array of towns. `start`: a string.
- **Output:** A sorted array of the reachable towns.
- **Constraints:** A town may be missing from the Map (it has no roads out), and `start` may be missing too, in which case only `start` is reachable.
- **Example:**

  ```text
  Input:  roads = Map { 'A' => ['B', 'C'], 'B' => ['D'], 'C' => ['D'], 'D' => [], 'E' => ['A'] }
          reachableTowns(roads, 'A')
  Output: ['A', 'B', 'C', 'D']
  Input:  reachableTowns(new Map([['A', ['B']], ['B', ['A']]]), 'A')
  Output: ['A', 'B']
  ```

- **Explanation:** From `A` you can drive to `B` and `C`, and from either to `D`. `E` has a road **to** `A`, but there is no road from `A` to `E`, so `E` is not reachable. In the second example the two towns point at each other, and a visited Set stops the walk from going round forever.
- **Hints:**
  - **Hint 1:** Keep an array `todo` of towns whose roads you have not yet followed, and a Set `visited` of towns you have found.
  - **Hint 2:** Take a town from `todo` (`pop`). For each town it leads to, skip it if it is already visited; otherwise mark it visited and put it on `todo`.
  - **Hint 3:** Start with `visited = new Set([start])` and `todo = [start]`. A town without an entry in `roads` leads nowhere: use `roads.get(town) ?? []`.
- **Starter code:**

  ```js
  function reachableTowns(roads, start) {
    // TODO: return the sorted array of towns reachable from start (including start)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Independent Copy of a Map of Lists

- **Difficulty:** Medium
- **Concepts:** a Map copy shares its values, copying one level deeper, references
- **Problem description:** `new Map(original)` copies the entries, but when the values are arrays, the copy and the original **share the same arrays**: pushing into one is visible in the other. Write a function that returns a new Map with the same keys in the same order, where every value is a **new array** holding the same items, so changes to the clone's arrays never affect the original (and the other way round). The items are numbers or strings.
- **Input:** `original`: a Map from string to an array of numbers or strings.
- **Output:** A new Map with independent arrays.
- **Constraints:** Do not change the original. The empty Map gives an empty Map.
- **Example:**

  ```text
  Input:  original = Map { 'a' => [1, 2], 'b' => [] }
          clone = cloneMapOfLists(original); clone.get('a').push(3)
  Output: original.get('a') is still [1, 2]   (clone.get('a') is [1, 2, 3])
  ```

- **Explanation:** The clone's `'a'` array is a separate array with the same items, so the push changes only the clone.
- **Hints:**
  - **Hint 1:** What does `new Map(original)` do with the arrays: duplicate them or reuse them?
  - **Hint 2:** You need to build the new Map entry by entry.
  - **Hint 3:** For each `[key, list]`, call `clone.set(key, [...list])`.
- **Starter code:**

  ```js
  function cloneMapOfLists(original) {
    // TODO: return a new Map whose arrays are copies of the original's arrays
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Attach Customer Names

- **Difficulty:** Medium
- **Concepts:** an index Map used to join two lists, the `has` check, not changing the inputs
- **Problem description:** An online shop has a list of orders, each with a `customerId`, and a separate list of customers with `id` and `name`. Return a new list with one object per order, in the same order, shaped `{ orderId, customerName, total }`. If an order's `customerId` matches no customer, use the name `'unknown'`. Build a Map from customer id to name **once**, instead of searching the customer list for every order. If two customers share an id, the later one wins. Ids match by exact value, so `1` and `'1'` differ.
- **Input:** `orders`: an array of `{ orderId, customerId, total }`. `customers`: an array of `{ id, name }`.
- **Output:** A new array of `{ orderId, customerName, total }` objects.
- **Constraints:** Do not change the inputs. A customer's name may be an empty string, and it must still be used.
- **Example:**

  ```text
  Input:  attachCustomerNames(
            [{ orderId: 'o1', customerId: 2, total: 30 }, { orderId: 'o2', customerId: 9, total: 5 }],
            [{ id: 1, name: 'Ana' }, { id: 2, name: 'Ben' }])
  Output: [{ orderId: 'o1', customerName: 'Ben', total: 30 },
           { orderId: 'o2', customerName: 'unknown', total: 5 }]
  ```

- **Explanation:** Customer `2` is Ben. Customer `9` does not exist, so that order gets `'unknown'`.
- **Hints:**
  - **Hint 1:** Which collection lets you go from an id to a name in about one step?
  - **Hint 2:** Fill it by looping over `customers` once, before touching the orders.
  - **Hint 3:** For each order use `nameById.has(order.customerId)` to choose between `nameById.get(...)` and `'unknown'`, then push a new object.
- **Starter code:**

  ```js
  function attachCustomerNames(orders, customers) {
    // TODO: return one { orderId, customerName, total } per order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: A Tiny Inventory

- **Difficulty:** Medium
- **Concepts:** a small design around one Map, closures, insertion order, deleting empty entries
- **Problem description:** Design a stock-keeping helper. `makeInventory()` returns an object with five functions, all sharing one private Map from item name to quantity. `add(item, quantity)` increases the stock and returns the new quantity. `remove(item, quantity)` decreases it and returns `true`; if the item is not stocked or the stock is too small, it changes nothing and returns `false`; when the stock reaches exactly `0`, the item is **deleted** from the Map. `quantityOf(item)` returns the quantity, or `0` for an unknown item. `itemsInOrder()` returns an array of item names in the order they entered the inventory (an item deleted and later added again goes to the end). `totalUnits()` returns the sum of all quantities.
- **Input:** `makeInventory()` takes no input. `item` is a string and `quantity` a positive whole number.
- **Output:** An object `{ add, remove, quantityOf, itemsInOrder, totalUnits }`. Separate inventories do not share data.
- **Constraints:** Quantities are always positive whole numbers.
- **Example:**

  ```text
  Input:  inv = makeInventory(); inv.add('tea', 5); inv.add('jam', 2); inv.add('tea', 3)
  Output: inv.itemsInOrder() -> ['tea', 'jam'],  inv.totalUnits() -> 10
  Input:  inv.remove('jam', 5)
  Output: false          (only 2 in stock; nothing changes)
  Input:  inv.remove('jam', 2)
  Output: true           (jam is deleted; inv.itemsInOrder() -> ['tea'])
  ```

- **Explanation:** `tea` has `5 + 3 = 8` and `jam` has `2`, so the total is `10`. Removing `5` jam fails, removing exactly `2` empties the shelf and deletes the entry.
- **Hints:**
  - **Hint 1:** Where should the Map live so that all five functions share it and nothing outside can reach it?
  - **Hint 2:** For `remove`, read the current quantity with `?? 0`. Decide between "not enough", "exactly enough" and "more than enough".
  - **Hint 3:** "Exactly enough" means `delete`; "more than enough" means `set` with the smaller number; `itemsInOrder` is `[...stock.keys()]`.
- **Starter code:**

  ```js
  function makeInventory() {
    // TODO: create a Map inside this function; define add, remove, quantityOf,
    // TODO: itemsInOrder and totalUnits; return them in one object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can create a Map and a Set and use `set`, `get`, `has`, `delete`, `add` and `size` without notes. (Problems 1-10)
- [ ] I can say what `get` returns for a missing key, and when I need `has` instead. (Problems 2, 14, 35)
- [ ] I can loop over a Map's entries, keys and values and over a Set. (Problems 5-7, 17)
- [ ] I can convert between arrays, Sets, Maps and plain objects in both directions. (Problems 9, 11-13, 31)
- [ ] I can predict a Map's order after overwriting, deleting and re-adding a key. (Problems 16, 41)
- [ ] I can write union, intersection, difference, symmetric difference and subset checks by hand. (Problems 21-26)
- [ ] I can explain why objects match as keys only by identity, and build a text key for a compound value. (Problems 29, 36-39)
- [ ] I can remove duplicates from numbers, strings and records. (Problems 9, 30, 46)
- [ ] I can use a Set to track visited items in a chain, a grid and a graph of towns. (Problems 28, 38, 42, 47)
- [ ] I can build and read a Map whose values are arrays or Sets. (Problems 32, 44, 45, 48)
- [ ] I can choose between an object, a Map, a Set and an array and give two reasons. (Problems 20, 40, 49, 50)

## Solutions and Explanations

### Solution 01: Build a Score Board

```js
const assert = require('node:assert/strict');

function makeScoreBoard(nameA, scoreA, nameB, scoreB) {
  const board = new Map();
  board.set(nameA, scoreA);
  board.set(nameB, scoreB);
  return board;
}

const board = makeScoreBoard('Ana', 10, 'Ben', 7);
assert.deepEqual([...board], [['Ana', 10], ['Ben', 7]]);
const sameName = makeScoreBoard('Ana', 10, 'Ana', 15);
assert.deepEqual([...sameName], [['Ana', 15]]);
assert.equal(sameName.size, 1);
const zeros = makeScoreBoard('Zed', 0, 'Yan', 0); // additional test: zero scores are stored
assert.equal(zeros.get('Zed'), 0);
assert.equal(zeros.size, 2);
console.log('Solution 01: all tests passed');
```

**Approach:** `new Map()` makes an empty table, and `set(key, value)` adds an entry or, when the key already exists, replaces its value. Calling `set` twice handles both players, and a repeated name simply overwrites the earlier score. We return the Map so the caller can use it.

**Dry run:** `makeScoreBoard('Ana', 10, 'Ana', 15)`:

| Step | Entries in `board` | `board.size` |
|---|---|---|
| after `new Map()` | (empty) | 0 |
| after `set('Ana', 10)` | Ana=10 | 1 |
| after `set('Ana', 15)` | Ana=15 | 1 |

**Time complexity:** O(1). Two `set` calls, each about one step.

**Space complexity:** O(1) auxiliary. The Map holds at most two entries and is the output.

**Edge cases:** Equal names leave one entry. A score of `0` is stored like any other number.

**Additional test:** `makeScoreBoard('Zed', 0, 'Yan', 0)` stores both zeros (asserted above).

### Solution 02: Look Up a Price

```js
const assert = require('node:assert/strict');

function lookupPrice(prices, item) {
  if (prices.has(item)) {
    return prices.get(item);
  }
  return -1;
}

const prices = new Map([['tea', 3], ['water', 0]]);
assert.equal(lookupPrice(prices, 'tea'), 3);
assert.equal(lookupPrice(prices, 'water'), 0); // a free item is not "missing"
assert.equal(lookupPrice(prices, 'gold'), -1);
assert.equal(lookupPrice(new Map(), 'tea'), -1); // additional test: an empty Map
console.log('Solution 02: all tests passed');
```

**Approach:** `has` answers the exact question "is this key in the Map?", so it cannot confuse a stored `0` with a missing key. A check such as `if (prices.get(item))` would treat the free item as missing, because `0` is falsy. (Writing `prices.get(item) ?? -1` also works here, because a price is never `undefined`, but `has` stays correct even if a stored value could be `undefined`.)

**Dry run:** `lookupPrice(prices, 'water')`:

| Step | `prices.has('water')` | Returns |
|---|---|---|
| check | true | `prices.get('water')`, which is `0` |

For `'gold'`, `has` is `false`, the `if` is skipped and the function returns `-1`.

**Time complexity:** O(1). One `has` and at most one `get`, each about one step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A stored `0` is returned; an empty Map always gives `-1`.

**Additional test:** `lookupPrice(new Map(), 'tea')` returns `-1` (asserted above).

### Solution 03: Describe the Size

```js
const assert = require('node:assert/strict');

function describeSize(collection) {
  const count = collection.size;
  if (count === 0) {
    return 'empty';
  }
  if (count === 1) {
    return '1 entry';
  }
  return count + ' entries';
}

assert.equal(describeSize(new Map()), 'empty');
assert.equal(describeSize(new Set(['a', 'a', 'a'])), '1 entry'); // repeats collapse
assert.equal(describeSize(new Map([['a', 1], ['b', 2]])), '2 entries');
assert.equal(describeSize(new Set()), 'empty'); // additional test: an empty Set
assert.equal(describeSize(new Set([1, '1'])), '2 entries'); // number and text differ
console.log('Solution 03: all tests passed');
```

**Approach:** Maps and Sets both expose their count as the property `size`, so one function serves both. We read it once into `count`, handle the two special spellings (`0` and `1`), and build the general text for everything else.

**Dry run:** `describeSize(new Set(['a', 'a', 'a']))`:

| Step | `count` | Branch taken |
|---|---|---|
| `new Set([...])` drops repeats | 1 | |
| `count === 0` | 1 | false |
| `count === 1` | 1 | true, return `'1 entry'` |

**Time complexity:** O(1). Reading `size` does not walk the collection.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty Map or Set gives `'empty'`; a Set built from repeated values counts distinct values only.

**Additional test:** `describeSize(new Set())` is `'empty'`, and `new Set([1, '1'])` has two entries (both asserted above).

### Solution 04: Remove If Present

```js
const assert = require('node:assert/strict');

function removeIfPresent(members, name) {
  const wasRemoved = members.delete(name);
  if (wasRemoved) {
    return 'removed';
  }
  return 'not found';
}

const club = new Set(['ana', 'ben', 'cy']);
assert.equal(removeIfPresent(club, 'ben'), 'removed');
assert.deepEqual([...club], ['ana', 'cy']);
assert.equal(removeIfPresent(club, 'ben'), 'not found'); // already gone
assert.equal(removeIfPresent(new Set(), 'zed'), 'not found'); // additional test: empty Set
assert.deepEqual([...club], ['ana', 'cy']); // a failed delete changes nothing
console.log('Solution 04: all tests passed');
```

**Approach:** `delete` does two jobs at once: it removes the value if present and returns `true`, or returns `false` when there was nothing to remove. Saving that answer in `wasRemoved` means we never need a separate `has` call.

**Dry run:** `removeIfPresent(club, 'ben')` twice, starting from `{ana, ben, cy}`:

| Call | `club` before | `delete` returns | `club` after | Result |
|---|---|---|---|---|
| 1 | ana, ben, cy | true | ana, cy | `'removed'` |
| 2 | ana, cy | false | ana, cy | `'not found'` |

**Time complexity:** O(1). One `delete`, about one step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty Set returns `'not found'`; deleting twice reports `'removed'` only once.

**Additional test:** `removeIfPresent(new Set(), 'zed')` returns `'not found'` (asserted above).

### Solution 05: Keys in Order

```js
const assert = require('node:assert/strict');

function keysToArray(map) {
  const keys = [];
  for (const key of map.keys()) {
    keys.push(key);
  }
  return keys;
}

const letters = new Map([['b', 2], ['a', 1], ['c', 3]]);
assert.deepEqual(keysToArray(letters), ['b', 'a', 'c']);
assert.deepEqual(keysToArray(new Map([[2, 'x'], [1, 'y']])), [2, 1]); // numbers stay numbers
assert.deepEqual(keysToArray(new Map()), []);
letters.set('b', 99); // additional test: overwriting keeps the position
assert.deepEqual(keysToArray(letters), ['b', 'a', 'c']);
console.log('Solution 05: all tests passed');
```

**Approach:** `map.keys()` returns an iterator, which `for...of` can walk but which cannot be indexed or sorted. Looping over it and pushing each key builds an ordinary array, and the order is the Map's insertion order.

**Dry run:** `keysToArray(new Map([['b', 2], ['a', 1], ['c', 3]]))`:

| Step | `key` | `keys` afterwards |
|---|---|---|
| setup | | `[]` |
| 1 | 'b' | `['b']` |
| 2 | 'a' | `['b', 'a']` |
| 3 | 'c' | `['b', 'a', 'c']` |

**Time complexity:** O(n), where n is the number of entries; each key is visited once.

**Space complexity:** O(n) for the returned array; O(1) auxiliary besides it.

**Edge cases:** An empty Map gives `[]`. Overwriting a key's value does not move the key.

**Additional test:** After `letters.set('b', 99)` the keys are still `['b', 'a', 'c']` (asserted above).

#### Improved approach: spread syntax

```js
const assert = require('node:assert/strict');

function keysToArray(map) {
  return [...map.keys()];
}

assert.deepEqual(keysToArray(new Map([['b', 2], ['a', 1]])), ['b', 'a']);
assert.deepEqual(keysToArray(new Map()), []);
assert.deepEqual(Array.from(new Map([[1, 'x']]).keys()), [1]); // Array.from does the same job
console.log('Solution 05 (spread): all tests passed');
```

**Trade-offs:** Spread (or `Array.from`) is shorter and every JavaScript programmer reads it at a glance. The loop shows exactly what happens, and it is the version to use when you also want to filter or transform while collecting. Both cost O(n).

### Solution 06: Total of the Values

```js
const assert = require('node:assert/strict');

function totalOfValues(pointsByPlayer) {
  let total = 0;
  for (const points of pointsByPlayer.values()) {
    total += points;
  }
  return total;
}

assert.equal(totalOfValues(new Map([['a', 2], ['b', 5], ['c', 3]])), 10);
assert.equal(totalOfValues(new Map()), 0);
assert.equal(totalOfValues(new Map([['a', -4], ['b', 1]])), -3); // additional test: negatives
assert.equal(totalOfValues(new Map([['a', 0]])), 0);
console.log('Solution 06: all tests passed');
```

**Approach:** The keys are irrelevant, so we loop over `values()` and add each one to an accumulator that starts at `0`. The starting `0` is also the correct answer for an empty Map, because the loop body never runs.

**Dry run:** `totalOfValues(new Map([['a', 2], ['b', 5], ['c', 3]]))`:

| Step | `points` | `total` after |
|---|---|---|
| setup | | 0 |
| 1 | 2 | 2 |
| 2 | 5 | 7 |
| 3 | 3 | 10 |

**Time complexity:** O(n), where n is the number of entries; each value is visited once.

**Space complexity:** O(1) auxiliary: one number.

**Edge cases:** The empty Map gives `0`; negative values subtract; a value of `0` changes nothing.

**Additional test:** `[['a', -4], ['b', 1]]` totals `-3` (asserted above).

### Solution 07: Entries as Text

```js
const assert = require('node:assert/strict');

function entriesToText(settings) {
  const parts = [];
  for (const [key, value] of settings) {
    parts.push(key + '=' + value);
  }
  return parts.join(', ');
}

assert.equal(entriesToText(new Map([['volume', 7], ['theme', 'dark']])), 'volume=7, theme=dark');
assert.equal(entriesToText(new Map([['retries', 0]])), 'retries=0');
assert.equal(entriesToText(new Map()), '');
assert.equal(entriesToText(new Map([[1, 'a'], [2, 'b']])), '1=a, 2=b'); // additional test: number keys
console.log('Solution 07: all tests passed');
```

**Approach:** Looping over a Map hands out one `[key, value]` pair per turn, and `const [key, value]` unpacks it. We build one `key=value` string per entry in an array, then `join` puts the separator **between** pieces only, so there is no trailing comma. Joining an empty array gives `''`.

**Dry run:** `entriesToText(new Map([['volume', 7], ['theme', 'dark']]))`:

| Step | `key` | `value` | `parts` after |
|---|---|---|---|
| setup | | | `[]` |
| 1 | 'volume' | 7 | `['volume=7']` |
| 2 | 'theme' | 'dark' | `['volume=7', 'theme=dark']` |

`join(', ')` returns `'volume=7, theme=dark'`.

**Time complexity:** O(n) for n entries, treating each small piece of text as one step. Real text building also depends on the total length of the output.

**Space complexity:** O(n) for the `parts` array and the result.

**Edge cases:** An empty Map gives `''`; a value of `0` is written as `0` because `+` converts it to text.

**Additional test:** Number keys give `'1=a, 2=b'` (asserted above).

### Solution 08: Count Distinct Items

```js
const assert = require('node:assert/strict');

function countDistinct(values) {
  return new Set(values).size;
}

assert.equal(countDistinct([4, 4, 7, 7, 7, 1]), 3);
assert.equal(countDistinct([1, '1', 'a', 'A']), 4); // type and case matter
assert.equal(countDistinct([]), 0);
assert.equal(countDistinct([NaN, NaN]), 1); // additional test: NaN equals itself in a Set
assert.equal(countDistinct(['x']), 1);
console.log('Solution 08: all tests passed');
```

**Approach:** A Set stores each value once, so after copying the array into a Set, its `size` is the number of distinct values. No loop is needed because the Set constructor does the adding.

**Dry run:** `countDistinct([4, 4, 7, 7, 7, 1])` (what the Set holds as the constructor adds each item):

| Step | Item added | Set contents | Size |
|---|---|---|---|
| 1 | 4 | {4} | 1 |
| 2 | 4 | {4} | 1 |
| 3 | 7 | {4, 7} | 2 |
| 4-5 | 7, 7 | {4, 7} | 2 |
| 6 | 1 | {4, 7, 1} | 3 |

**Time complexity:** O(n), where n is the array length: each item is added once at about one step.

**Space complexity:** O(d) auxiliary, where d is the number of distinct values (the Set).

**Edge cases:** The empty array gives `0`; `1` and `'1'` count separately; two `NaN` values count as one.

**Additional test:** `countDistinct([NaN, NaN])` is `1` (asserted above).

### Solution 09: Remove Duplicates, Keep Order

```js
const assert = require('node:assert/strict');

function removeDuplicates(values) {
  return [...new Set(values)];
}

const original = [3, 1, 3, 2, 1];
assert.deepEqual(removeDuplicates(original), [3, 1, 2]);
assert.deepEqual(original, [3, 1, 3, 2, 1]); // the input is unchanged
assert.deepEqual(removeDuplicates(['b', 'a', 'b']), ['b', 'a']);
assert.deepEqual(removeDuplicates([]), []);
assert.deepEqual(removeDuplicates([1, '1', 1]), [1, '1']); // additional test: types differ
console.log('Solution 09: all tests passed');
```

**Approach:** A Set remembers the order in which values were first added and ignores repeats, so building one from the array and spreading it back gives each value once, in first-appearance order. The original array is only read, never changed.

**Dry run:** `removeDuplicates([3, 1, 3, 2, 1])`:

| Step | Item | Already in the Set? | Set after |
|---|---|---|---|
| 1 | 3 | no | {3} |
| 2 | 1 | no | {3, 1} |
| 3 | 3 | yes | {3, 1} |
| 4 | 2 | no | {3, 1, 2} |
| 5 | 1 | yes | {3, 1, 2} |

Spreading the Set gives `[3, 1, 2]`.

**Time complexity:** O(n), where n is the array length.

**Space complexity:** O(d) auxiliary for the Set, plus the output array of the same size, where d is the number of distinct values.

**Edge cases:** The empty array gives `[]`; the number `1` and the text `'1'` are both kept.

**Additional test:** `removeDuplicates([1, '1', 1])` is `[1, '1']` (asserted above).

### Solution 10: Forbidden Letters

```js
const assert = require('node:assert/strict');

function hasForbiddenLetter(word, forbidden) {
  for (const letter of word) {
    if (forbidden.has(letter)) {
      return true;
    }
  }
  return false;
}

const banned = new Set(['x', 'z']);
assert.equal(hasForbiddenLetter('hello', banned), false);
assert.equal(hasForbiddenLetter('lazy', banned), true);
assert.equal(hasForbiddenLetter('', banned), false);
assert.equal(hasForbiddenLetter('Zoo', banned), false); // additional test: case-sensitive
assert.equal(hasForbiddenLetter('abc', new Set()), false);
console.log('Solution 10: all tests passed');
```

**Approach:** Walk through the word one character at a time and ask the Set whether the character is forbidden. The first `true` answer lets us return `true` immediately. If the loop ends, no letter matched, so we return `false`.

**Dry run:** `hasForbiddenLetter('lazy', new Set(['x', 'z']))`:

| Step | `letter` | `forbidden.has(letter)` | Action |
|---|---|---|---|
| 1 | 'l' | false | continue |
| 2 | 'a' | false | continue |
| 3 | 'z' | true | `return true` |

**Time complexity:** O(w), where w is the length of the word: each `has` takes about one step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty word or an empty Set always gives `false`; `'Zoo'` has a capital `Z`, which is not the same character as `'z'`.

**Additional test:** `hasForbiddenLetter('Zoo', banned)` is `false` (asserted above).

### Solution 11: Pairs to Map

```js
const assert = require('node:assert/strict');

function pairsToMap(pairs) {
  return new Map(pairs);
}

assert.deepEqual([...pairsToMap([['a', 1], ['b', 2]])], [['a', 1], ['b', 2]]);
const repeated = pairsToMap([['a', 1], ['b', 2], ['a', 9]]);
assert.deepEqual([...repeated], [['a', 9], ['b', 2]]); // last value wins, first position stays
assert.equal(pairsToMap([]).size, 0);
const input = [[1, 'x']]; // additional test: the input array is not changed
assert.equal(pairsToMap(input).get(1), 'x');
assert.deepEqual(input, [[1, 'x']]);
console.log('Solution 11: all tests passed');
```

**Approach:** The Map constructor accepts any list of `[key, value]` pairs and calls `set` for each in turn. Because `set` replaces the value of an existing key without moving it, a repeated key keeps its first position and takes its last value. The input array is only read.

**Dry run:** `pairsToMap([['a', 1], ['b', 2], ['a', 9]])`:

| Step | Pair | Entries after |
|---|---|---|
| 1 | ['a', 1] | a=1 |
| 2 | ['b', 2] | a=1, b=2 |
| 3 | ['a', 9] | a=9, b=2 |

**Time complexity:** O(n), where n is the number of pairs; each is added at about one step.

**Space complexity:** O(k) for the Map, where k is the number of distinct keys (this is the output).

**Edge cases:** The empty array gives an empty Map; number keys stay numbers.

**Additional test:** `pairsToMap([[1, 'x']]).get(1)` is `'x'`, and the input array is unchanged (asserted above).

### Solution 12: Object to Map

```js
const assert = require('node:assert/strict');

function objectToMap(record) {
  return new Map(Object.entries(record));
}

assert.deepEqual([...objectToMap({ x: 1, y: 2 })], [['x', 1], ['y', 2]]);
assert.deepEqual([...objectToMap({ 2: 'b', 1: 'a' })], [['1', 'a'], ['2', 'b']]);
assert.equal(objectToMap({}).size, 0);
const converted = objectToMap({ 7: 'seven' }); // additional test: the key is now text
assert.equal(converted.get('7'), 'seven');
assert.equal(converted.get(7), undefined);
console.log('Solution 12: all tests passed');
```

**Approach:** `Object.entries(record)` returns an array of `[key, value]` pairs, and the Map constructor turns such an array into a Map. The keys were text in the object, so they are text in the Map too, and whole-number-like keys come out first in ascending order because that is how the object listed them.

**Dry run:** `objectToMap({ 2: 'b', 1: 'a' })`:

| Step | Result |
|---|---|
| `Object.entries(record)` | `[['1', 'a'], ['2', 'b']]` |
| `new Map(...)` | `'1' => 'a'`, `'2' => 'b'` |

**Time complexity:** O(n), where n is the number of properties.

**Space complexity:** O(n) for the pairs array and the Map.

**Edge cases:** The empty object gives an empty Map. Look-ups need the text key: `get('7')` works, `get(7)` does not.

**Additional test:** `objectToMap({ 7: 'seven' }).get(7)` is `undefined` (asserted above).

### Solution 13: Map to Object

```js
const assert = require('node:assert/strict');

function mapToPlainObject(map) {
  return Object.fromEntries(map);
}

assert.deepEqual(mapToPlainObject(new Map([['a', 1], ['b', 2]])), { a: 1, b: 2 });
assert.deepEqual(mapToPlainObject(new Map([[1, 'number'], ['1', 'text']])), { 1: 'text' });
assert.deepEqual(mapToPlainObject(new Map()), {});
const sample = new Map([[true, 'yes']]); // additional test: even a boolean key becomes text
assert.deepEqual(Object.keys(mapToPlainObject(sample)), ['true']);
console.log('Solution 13: all tests passed');
```

**Approach:** `Object.fromEntries` accepts anything that produces `[key, value]` pairs, and a Map does exactly that. It creates one object property per pair, converting each key to text, so two Map keys that turn into the same text collide and the later value wins.

**Dry run:** `mapToPlainObject(new Map([[1, 'number'], ['1', 'text']]))`:

| Step | Pair | Property name (as text) | Object after |
|---|---|---|---|
| 1 | [1, 'number'] | '1' | `{ '1': 'number' }` |
| 2 | ['1', 'text'] | '1' | `{ '1': 'text' }` |

**Time complexity:** O(n), where n is the number of entries.

**Space complexity:** O(n) for the new object (the output).

**Edge cases:** Number and boolean keys become text; colliding keys keep only the later value; an empty Map gives `{}`.

**Additional test:** A `true` key becomes the property name `'true'` (asserted above).

#### Improved approach: a loop that shows the conversion

```js
const assert = require('node:assert/strict');

function mapToPlainObject(map) {
  const result = {};
  for (const [key, value] of map) {
    result[key] = value;
  }
  return result;
}

assert.deepEqual(mapToPlainObject(new Map([['a', 1], ['b', 2]])), { a: 1, b: 2 });
assert.deepEqual(mapToPlainObject(new Map([[1, 'number'], ['1', 'text']])), { 1: 'text' });
console.log('Solution 13 (loop): all tests passed');
```

**Trade-offs:** The loop is the same work written out: `result[key] = value` is where the number `1` is turned into the text `'1'`. `Object.fromEntries` is shorter. Use the loop when you want to skip or change entries on the way.

### Solution 14: Fix the Default Value

```js
const assert = require('node:assert/strict');

function getOrDefault(map, key, fallback) {
  if (map.has(key)) {
    return map.get(key);
  }
  return fallback;
}

assert.equal(getOrDefault(new Map([['lives', 0]]), 'lives', 3), 0);
assert.equal(getOrDefault(new Map([['nick', '']]), 'nick', 'none'), '');
assert.equal(getOrDefault(new Map(), 'age', 18), 18);
assert.equal(getOrDefault(new Map([['ok', false]]), 'ok', true), false); // additional test: false is stored
assert.equal(getOrDefault(new Map([['gap', undefined]]), 'gap', 5), undefined); // present, so no fallback
console.log('Solution 14: all tests passed');
```

**Approach:** The bug is `||`: it answers with the right-hand side whenever the left-hand side is falsy, and `0`, `''` and `false` are falsy even though they are real stored values. Asking `has` checks only whether the key exists, so the value itself is never judged. (`map.get(key) ?? fallback` fixes the three falsy cases too, because `??` reacts only to `undefined` and `null`, but it would still replace a stored `undefined` or `null`, which this problem says must be returned.)

**Dry run:** `getOrDefault(new Map([['lives', 0]]), 'lives', 3)`:

| Version | Test | Result |
|---|---|---|
| buggy | `map.get('lives')` is `0`, which is falsy, so `||` picks the fallback | `3` |
| fixed | `map.has('lives')` is `true` | `map.get('lives')`, which is `0` |

**Time complexity:** O(1). One `has` and at most one `get`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Stored `0`, `''`, `false` and `undefined` all come back unchanged; a missing key gives the fallback.

**Additional test:** A stored `false` stays `false` (asserted above).

### Solution 15: Add to a Running Total

```js
const assert = require('node:assert/strict');

function addToTotal(totals, key, amount) {
  const newTotal = (totals.get(key) ?? 0) + amount;
  totals.set(key, newTotal);
  return newTotal;
}

const totals = new Map([['food', 12]]);
assert.equal(addToTotal(totals, 'food', 8), 20);
assert.equal(addToTotal(totals, 'fun', 5), 5);
assert.deepEqual([...totals], [['food', 20], ['fun', 5]]); // 'fun' was added after 'food'
assert.equal(addToTotal(totals, 'food', -20), 0); // additional test: a total of 0 is kept
assert.equal(totals.get('food'), 0);
assert.equal(addToTotal(new Map(), 'new', 0), 0);
console.log('Solution 15: all tests passed');
```

**Approach:** Updating a Map entry is three steps: read the old value, compute the new one, write it back. `totals.get(key) ?? 0` supplies the starting `0` for a key that is not there yet, which avoids the `undefined + number = NaN` trap. Because `set` on an existing key does not move it, existing entries keep their place.

**Dry run:** `addToTotal(totals, 'fun', 5)` with `totals` holding `food=20`:

| Step | `totals.get('fun')` | `?? 0` gives | `newTotal` | `totals` after |
|---|---|---|---|---|
| read | `undefined` | 0 | | food=20 |
| compute | | | 0 + 5 = 5 | food=20 |
| write | | | 5 | food=20, fun=5 |

**Time complexity:** O(1). One `get` and one `set`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A new key starts from `0`; a total of `0` stays an entry; a negative amount lowers the total.

**Additional test:** Adding `-20` to a total of `20` leaves an entry holding `0` (asserted above).

### Solution 16: Move a Key to the End

```js
const assert = require('node:assert/strict');

function moveToEnd(map, key) {
  if (!map.has(key)) {
    return false;
  }
  const value = map.get(key); // read before deleting
  map.delete(key);
  map.set(key, value); // a re-added key goes to the end
  return true;
}

const map = new Map([['a', 1], ['b', 2], ['c', 3]]);
assert.equal(moveToEnd(map, 'a'), true);
assert.deepEqual([...map], [['b', 2], ['c', 3], ['a', 1]]);
assert.equal(moveToEnd(map, 'z'), false);
assert.deepEqual([...map.keys()], ['b', 'c', 'a']); // unchanged
const falsy = new Map([['x', undefined], ['y', 0]]); // additional test: falsy stored values
assert.equal(moveToEnd(falsy, 'x'), true);
assert.deepEqual([...falsy], [['y', 0], ['x', undefined]]);
assert.equal(moveToEnd(new Map([['only', 1]]), 'only'), true);
console.log('Solution 16: all tests passed');
```

**Approach:** A Map orders entries by when each key was most recently added as a new key. Overwriting does not move a key, but deleting it and setting it again does. We first check with `has` (which works even when the stored value is falsy or `undefined`), save the value, delete the entry and set it again.

**Dry run:** `moveToEnd(map, 'a')` with `map` holding `a=1, b=2, c=3`:

| Step | `value` | Entries after |
|---|---|---|
| `map.has('a')` is true | | a=1, b=2, c=3 |
| `const value = map.get('a')` | 1 | a=1, b=2, c=3 |
| `map.delete('a')` | 1 | b=2, c=3 |
| `map.set('a', 1)` | 1 | b=2, c=3, a=1 |

**Time complexity:** O(1). A fixed number of Map operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing key returns `false` and changes nothing; a key already last stays last; stored `undefined` and `0` are handled because we use `has`.

**Additional test:** Moving a key that stores `undefined` works (asserted above).

### Solution 17: Format with forEach

```js
const assert = require('node:assert/strict');

function formatWithForEach(map) {
  const lines = [];
  map.forEach((value, key) => {
    lines.push(key + ': ' + value);
  });
  return lines;
}

assert.deepEqual(formatWithForEach(new Map([['a', 1], ['b', 2]])), ['a: 1', 'b: 2']);
assert.deepEqual(formatWithForEach(new Map()), []);
assert.deepEqual(formatWithForEach(new Map([[3, 'x']])), ['3: x']); // additional test: a number key
assert.deepEqual(formatWithForEach(new Map([['zero', 0]])), ['zero: 0']);
console.log('Solution 17: all tests passed');
```

**Approach:** A Map's `forEach` calls your function once per entry, passing the **value**, then the **key** (the order matches an array's `forEach`, where the first argument is the item and the second the index). The callback pushes one formatted line per entry into `lines`, and the lines come out in insertion order.

**Dry run:** `formatWithForEach(new Map([['a', 1], ['b', 2]]))`:

| Callback call | `value` | `key` | `lines` after |
|---|---|---|---|
| setup | | | `[]` |
| 1 | 1 | 'a' | `['a: 1']` |
| 2 | 2 | 'b' | `['a: 1', 'b: 2']` |

If the parameters were written `(key, value)`, the first line would read `1: a`.

**Time complexity:** O(n), where n is the number of entries.

**Space complexity:** O(n) for the returned array.

**Edge cases:** An empty Map never calls the callback; a value of `0` prints as `0`.

**Additional test:** `new Map([[3, 'x']])` gives `['3: x']` (asserted above).

### Solution 18: Pangram Check

```js
const assert = require('node:assert/strict');

function isPangram(sentence) {
  const letters = new Set();
  for (const character of sentence.toLowerCase()) {
    if (character >= 'a' && character <= 'z') {
      letters.add(character);
    }
  }
  return letters.size === 26;
}

assert.equal(isPangram('The quick brown fox jumps over the lazy dog'), true);
assert.equal(isPangram('Hello, world!'), false);
assert.equal(isPangram(''), false);
assert.equal(isPangram('abcdefghijklmnopqrstuvwxyz'), true); // additional test: each letter once
assert.equal(isPangram('abcdefghijklmnopqrstuvwxy 123'), false); // one letter missing
console.log('Solution 18: all tests passed');
```

**Approach:** Lower-casing makes `T` and `t` the same character. For every character between `'a'` and `'z'` we add it to a Set, which keeps one copy of each letter, so spaces, digits and punctuation are skipped by the `if`. The English alphabet has 26 letters, so the sentence is a pangram exactly when the Set ends with 26 letters.

**Dry run:** `isPangram('Hi, Hi!')`:

| Step | `character` | Letter? | `letters` after |
|---|---|---|---|
| 1 | 'h' | yes | {h} |
| 2 | 'i' | yes | {h, i} |
| 3 | ',' | no | {h, i} |
| 4 | ' ' | no | {h, i} |
| 5-6 | 'h', 'i' | yes (repeats) | {h, i} |
| 7 | '!' | no | {h, i} |

The size is `2`, not `26`, so the answer is `false`.

**Time complexity:** O(n), where n is the length of the sentence.

**Space complexity:** O(1) auxiliary: the Set never holds more than 26 letters.

**Edge cases:** The empty string gives `false`; capitals count as their lower-case letter; one missing letter gives `false`.

**Additional test:** The 25-letter string without `z` returns `false` (asserted above).

### Solution 19: Prune Small Entries

```js
const assert = require('node:assert/strict');

function pruneSmallEntries(scores, minimum) {
  let removed = 0;
  for (const [name, score] of scores) {
    if (score < minimum) {
      scores.delete(name); // safe: deleting during a loop over a Map
      removed += 1;
    }
  }
  return removed;
}

const scores = new Map([['a', 5], ['b', 1], ['c', 3], ['d', 0]]);
const sameObject = scores;
assert.equal(pruneSmallEntries(scores, 3), 2);
assert.deepEqual([...scores], [['a', 5], ['c', 3]]); // order of the survivors is kept
assert.equal(scores, sameObject); // the same Map was changed
assert.equal(pruneSmallEntries(new Map([['a', 5]]), 3), 0);
assert.equal(pruneSmallEntries(new Map(), 3), 0);
const allLow = new Map([['x', 1], ['y', 2]]); // additional test: everything is removed
assert.equal(pruneSmallEntries(allLow, 10), 2);
assert.equal(allLow.size, 0);
console.log('Solution 19: all tests passed');
```

**Approach:** Looping over a Map while deleting from it is allowed: the loop simply skips entries that have already gone, and the survivors keep their order. For each `[name, score]` pair we delete the entry when the score is below the minimum and count it.

**Dry run:** `pruneSmallEntries(scores, 3)` with `a=5, b=1, c=3, d=0`:

| Step | `name` | `score` | `score < 3`? | Map after | `removed` |
|---|---|---|---|---|---|
| 1 | a | 5 | no | a, b, c, d | 0 |
| 2 | b | 1 | yes | a, c, d | 1 |
| 3 | c | 3 | no | a, c, d | 1 |
| 4 | d | 0 | yes | a, c | 2 |

**Time complexity:** O(n), where n is the number of entries.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty Map gives `0`; a value equal to the minimum stays; if every entry is below the minimum the Map ends up empty.

**Additional test:** With a minimum of `10` both entries go and the size is `0` (asserted above).

### Solution 20: Number Key or Text Key

```js
const assert = require('node:assert/strict');

function compareKeyCounts(keys) {
  const map = new Map();
  const record = {};
  for (const key of keys) {
    map.set(key, true);
    record[key] = true; // an object turns the key into text first
  }
  return { mapSize: map.size, objectSize: Object.keys(record).length };
}

assert.deepEqual(compareKeyCounts([1, '1']), { mapSize: 2, objectSize: 1 });
assert.deepEqual(compareKeyCounts([1, 2, 3]), { mapSize: 3, objectSize: 3 });
assert.deepEqual(compareKeyCounts([true, 'true']), { mapSize: 2, objectSize: 1 });
assert.deepEqual(compareKeyCounts([]), { mapSize: 0, objectSize: 0 });
assert.deepEqual(compareKeyCounts([null, 'null', undefined, 'undefined']), { mapSize: 4, objectSize: 2 });
assert.deepEqual(compareKeyCounts([NaN, NaN]), { mapSize: 1, objectSize: 1 }); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** `map.set(key, true)` keeps every distinct value-and-type combination, so `1` and `'1'` are two keys. `record[key] = true` first converts the key to text (`1` becomes `'1'`, `true` becomes `'true'`, `null` becomes `'null'`), so keys that look the same as text collide. Counting each at the end shows the difference.

**Dry run:** `compareKeyCounts([1, '1'])`:

| Step | `key` | Map keys after | Object property names after |
|---|---|---|---|
| 1 | 1 | 1 | '1' |
| 2 | '1' | 1, '1' | '1' |

`map.size` is `2` and `Object.keys(record).length` is `1`.

**Time complexity:** O(n), where n is the number of keys.

**Space complexity:** O(n) for the Map and the object.

**Edge cases:** The empty array gives zeros; `NaN` is one key in a Map (it equals itself there) and one property `'NaN'` in the object.

**Additional test:** `[NaN, NaN]` gives `{ mapSize: 1, objectSize: 1 }` (asserted above).

### Solution 21: Union of Two Sets

```js
const assert = require('node:assert/strict');

function unionOf(firstClub, secondClub) {
  const result = new Set(firstClub); // a copy, so the input stays untouched
  for (const member of secondClub) {
    result.add(member);
  }
  return result;
}

const first = new Set(['ana', 'ben']);
const second = new Set(['ben', 'cy']);
const combined = unionOf(first, second);
assert.deepEqual([...combined], ['ana', 'ben', 'cy']);
assert.deepEqual([...first], ['ana', 'ben']); // inputs unchanged
assert.deepEqual([...second], ['ben', 'cy']);
assert.notEqual(combined, first); // a new Set, not the first one returned
assert.deepEqual([...unionOf(new Set(), new Set(['dee']))], ['dee']);
assert.equal(unionOf(new Set(), new Set()).size, 0); // additional test: both empty
console.log('Solution 21: all tests passed');
```

**Approach:** Start from a copy of the first Set so nothing is missing from it, then add every member of the second Set. `add` ignores a member that is already present, so the shared member `ben` is stored once. Copying first guarantees we never change either input.

**Dry run:** `unionOf(new Set(['ana', 'ben']), new Set(['ben', 'cy']))`:

| Step | `member` | `result` after |
|---|---|---|
| copy | | {ana, ben} |
| 1 | ben | {ana, ben} (already there) |
| 2 | cy | {ana, ben, cy} |

**Time complexity:** O(n + m), where n and m are the sizes of the two Sets: copying n and adding m values at about one step each.

**Space complexity:** O(n + m) for the result (the output); O(1) auxiliary besides it.

**Edge cases:** Either or both Sets empty; identical Sets give a Set of the same size.

**Additional test:** The union of two empty Sets has size `0` (asserted above).

### Solution 22: Intersection of Two Sets

```js
const assert = require('node:assert/strict');

function intersectionOf(seenByAna, seenByBen) {
  const result = new Set();
  for (const film of seenByAna) {
    if (seenByBen.has(film)) {
      result.add(film);
    }
  }
  return result;
}

const ana = new Set(['up', 'cars', 'coco']);
const ben = new Set(['coco', 'up', 'brave']);
assert.deepEqual([...intersectionOf(ana, ben)], ['up', 'coco']); // the first Set's order
assert.deepEqual([...intersectionOf(new Set(['up']), new Set(['cars']))], []);
assert.equal(intersectionOf(new Set(), ben).size, 0);
assert.deepEqual([...ana], ['up', 'cars', 'coco']); // inputs unchanged
assert.deepEqual([...intersectionOf(ana, ana)], ['up', 'cars', 'coco']); // additional test: with itself
console.log('Solution 22: all tests passed');
```

**Approach:** An item is in the intersection exactly when it is in the first Set and the second Set also has it. So we walk through the first Set and keep each item that the second Set confirms with `has`. Results appear in the first Set's order.

**Dry run:** `intersectionOf(ana, ben)` with `ana = {up, cars, coco}` and `ben = {coco, up, brave}`:

| Step | `film` | `ben.has(film)` | `result` after |
|---|---|---|---|
| 1 | up | true | {up} |
| 2 | cars | false | {up} |
| 3 | coco | true | {up, coco} |

**Time complexity:** O(n), where n is the size of the **first** Set; each `has` takes about one step. Looping over the smaller Set is cheaper when you can choose.

**Space complexity:** O(k) for the result, where k is the number of shared items.

**Edge cases:** Either Set empty gives an empty result; a Set intersected with itself is a copy of itself.

**Additional test:** `intersectionOf(ana, ana)` returns all three films (asserted above).

### Solution 23: Difference of Two Sets

```js
const assert = require('node:assert/strict');

function differenceOf(stocked, requested) {
  const result = new Set();
  for (const product of stocked) {
    if (!requested.has(product)) {
      result.add(product);
    }
  }
  return result;
}

const stocked = new Set(['tea', 'jam', 'rice']);
const requested = new Set(['jam', 'salt']);
assert.deepEqual([...differenceOf(stocked, requested)], ['tea', 'rice']);
assert.deepEqual([...differenceOf(requested, stocked)], ['salt']); // argument order matters
assert.deepEqual([...differenceOf(stocked, new Set())], ['tea', 'jam', 'rice']);
assert.equal(differenceOf(new Set(), stocked).size, 0);
assert.equal(differenceOf(stocked, stocked).size, 0); // additional test: a Set minus itself
assert.equal(stocked.size, 3); // inputs unchanged
console.log('Solution 23: all tests passed');
```

**Approach:** The same loop as the intersection with one `!` added: keep an item of the first Set when the second Set does **not** have it. Because we only walk the first Set, swapping the arguments asks a different question and gives a different answer.

**Dry run:** `differenceOf(stocked, requested)` with `stocked = {tea, jam, rice}` and `requested = {jam, salt}`:

| Step | `product` | `requested.has(product)` | `result` after |
|---|---|---|---|
| 1 | tea | false | {tea} |
| 2 | jam | true | {tea} |
| 3 | rice | false | {tea, rice} |

**Time complexity:** O(n), where n is the size of the first Set.

**Space complexity:** O(k) for the result, where k is the number of items kept.

**Edge cases:** Subtracting an empty Set returns a copy; subtracting a Set from itself or from a bigger Set that contains it gives an empty Set.

**Additional test:** `differenceOf(stocked, stocked)` is empty (asserted above).

### Solution 24: Subset Check

```js
const assert = require('node:assert/strict');

function isSubsetOf(recipe, pantry) {
  for (const ingredient of recipe) {
    if (!pantry.has(ingredient)) {
      return false;
    }
  }
  return true;
}

const pantry = new Set(['flour', 'egg', 'milk']);
assert.equal(isSubsetOf(new Set(['egg', 'flour']), pantry), true);
assert.equal(isSubsetOf(new Set(['egg', 'sugar']), pantry), false);
assert.equal(isSubsetOf(new Set(), pantry), true); // nothing needed, nothing missing
assert.equal(isSubsetOf(pantry, pantry), true); // additional test: equal Sets
assert.equal(isSubsetOf(pantry, new Set(['egg'])), false); // the bigger Set is not a subset
assert.equal(isSubsetOf(new Set(), new Set()), true);
console.log('Solution 24: all tests passed');
```

**Approach:** One missing item is enough to answer `false`, so the loop returns immediately at the first ingredient the pantry lacks. Only if the loop finishes does every ingredient exist, and then `true` is correct. An empty recipe never enters the loop, so it is a subset of everything, which agrees with the mathematical definition.

**Dry run:** `isSubsetOf(new Set(['egg', 'sugar']), pantry)`:

| Step | `ingredient` | `pantry.has(ingredient)` | Action |
|---|---|---|---|
| 1 | egg | true | continue |
| 2 | sugar | false | `return false` |

**Time complexity:** O(n) in the worst case, where n is the size of `recipe`; it can stop earlier.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty first Set gives `true` (even against an empty pantry); a larger Set cannot be a subset of a smaller one.

**Additional test:** The whole pantry is a subset of itself, but not of a smaller Set (asserted above).

#### Improved approach: size shortcut

```js
const assert = require('node:assert/strict');

function isSubsetOf(recipe, pantry) {
  if (recipe.size > pantry.size) {
    return false; // distinct items cannot fit into fewer distinct items
  }
  for (const ingredient of recipe) {
    if (!pantry.has(ingredient)) {
      return false;
    }
  }
  return true;
}

const pantry = new Set(['flour', 'egg', 'milk']);
assert.equal(isSubsetOf(new Set(['egg', 'flour']), pantry), true);
assert.equal(isSubsetOf(new Set(['a', 'b', 'c', 'd']), pantry), false); // rejected by size alone
assert.equal(isSubsetOf(new Set(), new Set()), true);
console.log('Solution 24 (size shortcut): all tests passed');
```

**Trade-offs:** Because `size` is known without looping, a quick comparison can answer `false` before any `has` call. It saves time only when the first Set is clearly too big and adds one more rule to remember, so the plain loop is perfectly fine.

### Solution 25: Symmetric Difference

```js
const assert = require('node:assert/strict');

function symmetricDifferenceOf(thisWeek, nextWeek) {
  const result = new Set();
  for (const task of thisWeek) {
    if (!nextWeek.has(task)) {
      result.add(task);
    }
  }
  for (const task of nextWeek) {
    if (!thisWeek.has(task)) {
      result.add(task);
    }
  }
  return result;
}

const first = new Set(['a', 'b', 'c']);
const second = new Set(['b', 'c', 'd']);
assert.deepEqual([...symmetricDifferenceOf(first, second)], ['a', 'd']);
assert.equal(symmetricDifferenceOf(new Set(['x']), new Set(['x'])).size, 0);
assert.deepEqual([...symmetricDifferenceOf(new Set(), second)], ['b', 'c', 'd']);
assert.deepEqual([...symmetricDifferenceOf(second, first)], ['d', 'a']); // additional test: swapped
assert.equal(first.size, 3); // inputs unchanged
console.log('Solution 25: all tests passed');
```

**Approach:** A task is in exactly one list when it is in this week's list but not next week's, or the other way round. Two loops collect those two groups: each is a difference, and together they form the symmetric difference. Shared tasks are never added.

**Dry run:** `symmetricDifferenceOf({a, b, c}, {b, c, d})`:

| Step | Loop | `task` | In the other Set? | `result` after |
|---|---|---|---|---|
| 1 | first | a | no | {a} |
| 2 | first | b | yes | {a} |
| 3 | first | c | yes | {a} |
| 4 | second | b | yes | {a} |
| 5 | second | c | yes | {a} |
| 6 | second | d | no | {a, d} |

**Time complexity:** O(n + m), where n and m are the sizes of the two Sets.

**Space complexity:** O(k) for the result, where k is the number of items in exactly one Set.

**Edge cases:** Identical Sets give an empty result; one empty Set gives a copy of the other.

**Additional test:** Swapping the arguments gives the same members in a different order (`d`, `a`), asserted above.

### Solution 26: Common to All Lists

```js
const assert = require('node:assert/strict');

function commonToAllLists(lists) {
  if (lists.length === 0) {
    return [];
  }
  let common = new Set(lists[0]);
  for (let index = 1; index < lists.length; index += 1) {
    const current = new Set(lists[index]);
    const kept = new Set();
    for (const value of common) {
      if (current.has(value)) {
        kept.add(value);
      }
    }
    common = kept;
    if (common.size === 0) {
      break; // nothing can come back once the shared set is empty
    }
  }
  return [...common];
}

assert.deepEqual(commonToAllLists([[1, 2, 3, 4], [2, 3, 5], [3, 2, 9]]), [2, 3]);
assert.deepEqual(commonToAllLists([['a', 'b', 'a']]), ['a', 'b']);
assert.deepEqual(commonToAllLists([[1, 2], [3]]), []);
assert.deepEqual(commonToAllLists([]), []);
assert.deepEqual(commonToAllLists([[1, 2], [], [1]]), []); // additional test: an empty inner list
assert.deepEqual(commonToAllLists([[1, '1'], ['1']]), ['1']); // types matter
console.log('Solution 26: all tests passed');
```

**Approach:** A value belongs in the answer only if every list contains it, so we start with the first list's distinct values and shrink that Set by one intersection per further list. The Set from each new list lets us test membership in about one step. When the shared Set becomes empty it stays empty, so we stop early.

**Dry run:** `commonToAllLists([[1, 2, 3, 4], [2, 3, 5], [3, 2, 9]])`:

| Step | List processed | `common` before | `common` after |
|---|---|---|---|
| setup | `[1, 2, 3, 4]` | | {1, 2, 3, 4} |
| 1 | `[2, 3, 5]` | {1, 2, 3, 4} | {2, 3} |
| 2 | `[3, 2, 9]` | {2, 3} | {2, 3} |

The result is `[2, 3]`.

**Time complexity:** O(T), where T is the total number of values in all lists: each list is turned into a Set once and `common` is walked once per list, and `common` never grows.

**Space complexity:** O(m) auxiliary, where m is the size of the largest list (the Sets).

**Edge cases:** No lists gives `[]`; one list gives its distinct values; an empty inner list empties the answer.

**Additional test:** `[[1, 2], [], [1]]` gives `[]` (asserted above).

### Solution 27: Remove Blocked Words

```js
const assert = require('node:assert/strict');

function removeBlockedWords(words, blockedWords) {
  const blocked = new Set();
  for (const word of blockedWords) {
    blocked.add(word.toLowerCase());
  }
  const allowed = [];
  for (const word of words) {
    if (!blocked.has(word.toLowerCase())) {
      allowed.push(word); // keep the original spelling
    }
  }
  return allowed;
}

assert.deepEqual(removeBlockedWords(['Hello', 'darn', 'World', 'DARN'], ['Darn']), ['Hello', 'World']);
assert.deepEqual(removeBlockedWords(['go', 'go'], ['stop']), ['go', 'go']);
assert.deepEqual(removeBlockedWords([], ['x']), []);
assert.deepEqual(removeBlockedWords(['A', 'b'], []), ['A', 'b']); // additional test: nothing blocked
assert.deepEqual(removeBlockedWords(['Ok'], ['OK', 'ok']), []); // duplicate blocked words are fine
console.log('Solution 27: all tests passed');
```

**Approach:** To ignore case we store the blocked words in lower case and compare each message word in lower case too, but we push the **original** word, so `Hello` keeps its capital. The Set makes each check about one step, so the cost does not grow with the length of the blocked list the way repeated `includes` calls would.

**Dry run:** `removeBlockedWords(['Hello', 'darn', 'World', 'DARN'], ['Darn'])` with `blocked = {darn}`:

| Step | `word` | Lower case | `blocked.has(...)` | `allowed` after |
|---|---|---|---|---|
| 1 | Hello | hello | false | `['Hello']` |
| 2 | darn | darn | true | `['Hello']` |
| 3 | World | world | false | `['Hello', 'World']` |
| 4 | DARN | darn | true | `['Hello', 'World']` |

**Time complexity:** O(b + w), where b is the number of blocked words and w the number of message words (ignoring the length of each word).

**Space complexity:** O(b + w) for the Set and the output.

**Edge cases:** An empty message gives `[]`; an empty block list keeps everything; repeated allowed words are kept.

**Additional test:** An empty block list returns `['A', 'b']` unchanged (asserted above).

### Solution 28: Follow the Arrows

```js
const assert = require('node:assert/strict');

function followUntilRepeat(links, start) {
  const visited = new Set();
  const path = [];
  let current = start;
  while (current !== undefined) {
    if (visited.has(current)) {
      return { path, loops: true };
    }
    visited.add(current);
    path.push(current);
    current = links.get(current); // undefined at a dead end
  }
  return { path, loops: false };
}

const circle = new Map([['a', 'b'], ['b', 'c'], ['c', 'a']]);
assert.deepEqual(followUntilRepeat(circle, 'a'), { path: ['a', 'b', 'c'], loops: true });
assert.deepEqual(followUntilRepeat(new Map([['a', 'b'], ['b', 'c']]), 'a'), { path: ['a', 'b', 'c'], loops: false });
assert.deepEqual(followUntilRepeat(new Map(), 'z'), { path: ['z'], loops: false });
assert.deepEqual(followUntilRepeat(new Map([['a', 'a']]), 'a'), { path: ['a'], loops: true }); // self-loop
assert.deepEqual(followUntilRepeat(circle, 'b'), { path: ['b', 'c', 'a'], loops: true }); // another start
console.log('Solution 28: all tests passed');
```

**Approach:** `visited` answers "have I been here?" in about one step and `path` remembers the order. Each turn we check the current place first: a repeat means we are going in circles, so we stop with `loops: true`. Otherwise we record the place and move along its arrow. `links.get(current)` gives `undefined` when a place has no arrow, which ends the `while` loop with `loops: false`. Without the `visited` check, a circle would run forever.

**Dry run:** `followUntilRepeat(circle, 'a')` with `a -> b -> c -> a`:

| Step | `current` | `visited.has(current)` | `visited` and `path` after | Next `current` |
|---|---|---|---|---|
| 1 | a | false | {a}, `['a']` | b |
| 2 | b | false | {a, b}, `['a', 'b']` | c |
| 3 | c | false | {a, b, c}, `['a', 'b', 'c']` | a |
| 4 | a | **true** | unchanged | return `loops: true` |

**Time complexity:** O(n), where n is the number of distinct places reached: each is visited at most once.

**Space complexity:** O(n) for the Set and the path.

**Edge cases:** A start with no arrow gives a path of one place; a place that points at itself loops after one visit.

**Additional test:** Starting at `'b'` in the circle gives `['b', 'c', 'a']` with `loops: true` (asserted above).

### Solution 29: Count Distinct Objects

```js
const assert = require('node:assert/strict');

function countDistinctObjects(items) {
  const objects = new Set();
  const contents = new Set();
  for (const item of items) {
    objects.add(item); // compared by identity
    contents.add(JSON.stringify(item)); // text, compared by value
  }
  return { byIdentity: objects.size, byContents: contents.size };
}

const a = { id: 1, name: 'x' };
const b = { id: 1, name: 'x' };
const c = { id: 2, name: 'y' };
assert.deepEqual(countDistinctObjects([a, b, a]), { byIdentity: 2, byContents: 1 });
assert.deepEqual(countDistinctObjects([a, b, c]), { byIdentity: 3, byContents: 2 });
assert.deepEqual(countDistinctObjects([]), { byIdentity: 0, byContents: 0 });
assert.deepEqual(countDistinctObjects([a, a, a]), { byIdentity: 1, byContents: 1 }); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** A Set compares objects by identity, so `objects.size` counts how many separate objects exist even when several look identical. For "same contents", an object is useless as a key, but its `JSON.stringify` text is a string, and strings compare by value. That only works because every object lists its properties in the same order: `{ id: 1, name: 'x' }` and `{ name: 'x', id: 1 }` give different text.

**Dry run:** `countDistinctObjects([a, b, a])`:

| Step | `item` | `objects` size after | `JSON.stringify(item)` | `contents` size after |
|---|---|---|---|---|
| 1 | a | 1 | `{"id":1,"name":"x"}` | 1 |
| 2 | b | 2 | `{"id":1,"name":"x"}` | 1 |
| 3 | a | 2 | `{"id":1,"name":"x"}` | 1 |

**Time complexity:** O(n × s), where n is the number of objects and s the cost of turning one into text (proportional to its number of properties).

**Space complexity:** O(n × s) for the text keys.

**Edge cases:** The empty array gives zeros; one object repeated gives `1` and `1`.

**Additional test:** `[a, a, a]` gives `{ byIdentity: 1, byContents: 1 }` (asserted above).

### Solution 30: Unique Records by id

```js
const assert = require('node:assert/strict');

function uniqueById(records) {
  const seenIds = new Set();
  const unique = [];
  for (const record of records) {
    if (!seenIds.has(record.id)) {
      seenIds.add(record.id);
      unique.push(record);
    }
  }
  return unique;
}

const ana = { id: 1, name: 'Ana' };
const ben = { id: 2, name: 'Ben' };
const anaAgain = { id: 1, name: 'Ana again' };
assert.deepEqual(uniqueById([ana, ben, anaAgain]), [ana, ben]);
assert.equal(uniqueById([ana, ben, anaAgain])[0], ana); // the very same first object is kept
assert.deepEqual(uniqueById([{ id: 1 }, { id: '1' }]), [{ id: 1 }, { id: '1' }]);
assert.deepEqual(uniqueById([]), []);
assert.deepEqual(uniqueById([ana, ana, ana]), [ana]); // additional test: one record repeated
console.log('Solution 30: all tests passed');
```

**Approach:** Only the id decides whether a record is a repeat, so we keep a Set of ids already kept. For each record, an unseen id means "first time": remember the id and keep the record. A seen id means "repeat": skip it. Because we only append the first time we meet an id, the result keeps the original order and the first record of each id.

**Dry run:** `uniqueById([ana, ben, anaAgain])`:

| Step | `record.id` | `seenIds.has(...)` | `seenIds` after | `unique` after |
|---|---|---|---|---|
| 1 | 1 | false | {1} | ana |
| 2 | 2 | false | {1, 2} | ana, ben |
| 3 | 1 | true | {1, 2} | ana, ben |

**Time complexity:** O(n), where n is the number of records.

**Space complexity:** O(d) auxiliary for the id Set, where d is the number of distinct ids, plus the output array.

**Edge cases:** The empty array gives `[]`; id `1` and id `'1'` are different; the kept records are the original objects, not copies.

**Additional test:** `[ana, ana, ana]` gives `[ana]` (asserted above).

### Solution 31: Rank a Score Board

```js
const assert = require('node:assert/strict');

function rankScoreBoard(scores) {
  const pairs = [...scores]; // a new array, so sorting it cannot affect the Map
  pairs.sort((first, second) => second[1] - first[1]);
  return new Map(pairs);
}

const board = new Map([['Ana', 82], ['Ben', 95], ['Chen', 70], ['Dee', 95]]);
const ranked = rankScoreBoard(board);
assert.deepEqual([...ranked], [['Ben', 95], ['Dee', 95], ['Ana', 82], ['Chen', 70]]);
assert.deepEqual([...board.keys()], ['Ana', 'Ben', 'Chen', 'Dee']); // the original keeps its order
assert.notEqual(ranked, board);
assert.equal(rankScoreBoard(new Map()).size, 0);
assert.deepEqual([...rankScoreBoard(new Map([['solo', -5]]))], [['solo', -5]]); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** Sorting belongs to arrays, so we copy the Map's entries into an array of `[name, score]` pairs and sort that. The comparator `second[1] - first[1]` is negative when `first` has the higher score, which places it earlier (highest first). Because `sort` is stable, tied scores keep their original order. A new Map built from the sorted pairs remembers that order.

**Dry run:** `rankScoreBoard(board)`:

| Step | `pairs` |
|---|---|
| `[...scores]` | Ana 82, Ben 95, Chen 70, Dee 95 |
| after `sort` (highest first, ties stable) | Ben 95, Dee 95, Ana 82, Chen 70 |
| `new Map(pairs)` | Ben, Dee, Ana, Chen in that order |

**Time complexity:** O(n log n), where n is the number of entries, dominated by the sort.

**Space complexity:** O(n) for the pairs array and the new Map.

**Edge cases:** An empty Map gives an empty Map; one entry is returned as it is; negative scores sort correctly because the comparator subtracts.

**Additional test:** A one-entry Map with a negative score returns that entry (asserted above).

### Solution 32: Group Words by Length

```js
const assert = require('node:assert/strict');

function groupWordsByLength(words) {
  const groups = new Map();
  for (const word of words) {
    const length = word.length;
    if (!groups.has(length)) {
      groups.set(length, []);
    }
    groups.get(length).push(word);
  }
  return groups;
}

const grouped = groupWordsByLength(['tea', 'jam', 'cake', 'fig', 'rice']);
assert.deepEqual([...grouped], [[3, ['tea', 'jam', 'fig']], [4, ['cake', 'rice']]]);
assert.equal(grouped.get(3).length, 3);
assert.equal(grouped.get('3'), undefined); // the key is a number, not text
assert.equal(groupWordsByLength([]).size, 0);
assert.deepEqual([...groupWordsByLength(['a', 'b', 'a'])], [[1, ['a', 'b', 'a']]]); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** The Map's values are arrays. For each word we make sure an array exists for its length, creating an empty one the first time, then push the word into it. `groups.get(length)` returns the very array stored in the Map (arrays are held by reference), so pushing into it changes what the Map holds. Number keys stay numbers, which a plain object could not do.

**Dry run:** `groupWordsByLength(['tea', 'jam', 'cake', 'fig'])`:

| Step | `word` | `length` | Existed before? | Map after |
|---|---|---|---|---|
| 1 | tea | 3 | no, set `[]` | 3 => [tea] |
| 2 | jam | 3 | yes | 3 => [tea, jam] |
| 3 | cake | 4 | no, set `[]` | 3 => [tea, jam], 4 => [cake] |
| 4 | fig | 3 | yes | 3 => [tea, jam, fig], 4 => [cake] |

**Time complexity:** O(n), where n is the number of words.

**Space complexity:** O(n) for the groups (the output).

**Edge cases:** An empty array gives an empty Map; repeated words stay repeated; the lookup key must be the number `3`, not `'3'`.

**Additional test:** `['a', 'b', 'a']` gives one group `1 => ['a', 'b', 'a']` (asserted above).

### Solution 33: Merge Two Ledgers

```js
const assert = require('node:assert/strict');

function mergeTotals(first, second) {
  const merged = new Map(first); // a copy, so `first` is never changed
  for (const [product, units] of second) {
    merged.set(product, (merged.get(product) ?? 0) + units);
  }
  return merged;
}

const shopOne = new Map([['tea', 5], ['jam', 2]]);
const shopTwo = new Map([['jam', 3], ['rice', 1]]);
const total = mergeTotals(shopOne, shopTwo);
assert.deepEqual([...total], [['tea', 5], ['jam', 5], ['rice', 1]]);
assert.deepEqual([...shopOne], [['tea', 5], ['jam', 2]]); // inputs unchanged
assert.deepEqual([...shopTwo], [['jam', 3], ['rice', 1]]);
assert.deepEqual([...mergeTotals(new Map(), shopTwo)], [['jam', 3], ['rice', 1]]);
assert.deepEqual([...mergeTotals(new Map([['x', 0]]), new Map([['x', 0]]))], [['x', 0]]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Copying the first ledger gives us all of its products in order. For each entry of the second ledger we read the current total (`?? 0` for a product not seen yet), add the new units and store the sum. A product in both ledgers is updated in place, so it keeps the position it had in the first ledger, and new products are appended in the second ledger's order.

**Dry run:** `mergeTotals(shopOne, shopTwo)`:

| Step | `product` | `units` | `merged.get(product)` | Stored | `merged` after |
|---|---|---|---|---|---|
| copy | | | | | tea=5, jam=2 |
| 1 | jam | 3 | 2 | 5 | tea=5, jam=5 |
| 2 | rice | 1 | undefined, so 0 | 1 | tea=5, jam=5, rice=1 |

**Time complexity:** O(n + m), where n and m are the sizes of the two Maps.

**Space complexity:** O(n + m) for the merged Map (the output).

**Edge cases:** An empty ledger returns a copy of the other; a total of `0` stays as an entry.

**Additional test:** Two ledgers that both hold `x = 0` merge to `x = 0` (asserted above).

### Solution 34: Compare Two Maps

```js
const assert = require('node:assert/strict');

function diffMaps(before, after) {
  const added = [];
  const removed = [];
  const changed = [];
  for (const [key, oldValue] of before) {
    if (!after.has(key)) {
      removed.push(key);
    } else if (after.get(key) !== oldValue) {
      changed.push(key);
    }
  }
  for (const key of after.keys()) {
    if (!before.has(key)) {
      added.push(key);
    }
  }
  return { added, removed, changed };
}

const before = new Map([['a', 1], ['b', 2], ['c', 3]]);
const after = new Map([['b', 2], ['c', 9], ['d', 4]]);
assert.deepEqual(diffMaps(before, after), { added: ['d'], removed: ['a'], changed: ['c'] });
assert.deepEqual(diffMaps(new Map([['x', 1]]), new Map([['x', 1]])), { added: [], removed: [], changed: [] });
assert.deepEqual(diffMaps(new Map(), new Map([['n', 1]])), { added: ['n'], removed: [], changed: [] });
// additional test: a key whose value becomes undefined is "changed", not "removed"
assert.deepEqual(diffMaps(new Map([['k', 1]]), new Map([['k', undefined]])), { added: [], removed: [], changed: ['k'] });
console.log('Solution 34: all tests passed');
```

**Approach:** Every key falls into exactly one situation. A key of `before` is either absent from `after` (removed) or present with a different value (changed) or identical (not reported). A key of `after` that `before` lacks is added. So one loop over `before` finds two lists and one loop over `after` finds the third. We use `has` to test for presence, so a key that still exists with the value `undefined` is correctly called "changed", not "removed".

**Dry run:** `diffMaps(before, after)` with `before = {a:1, b:2, c:3}` and `after = {b:2, c:9, d:4}`:

| Step | Loop | `key` | Test result | Lists after |
|---|---|---|---|---|
| 1 | before | a | not in `after` | removed: a |
| 2 | before | b | in `after`, same value | (nothing) |
| 3 | before | c | in `after`, 9 !== 3 | changed: c |
| 4 | after | b | in `before` | (nothing) |
| 5 | after | c | in `before` | (nothing) |
| 6 | after | d | not in `before` | added: d |

**Time complexity:** O(n + m), where n and m are the sizes of `before` and `after`.

**Space complexity:** O(k) for the three result arrays, where k is the number of differences.

**Edge cases:** Identical Maps give three empty arrays; an empty `before` makes every key added.

**Additional test:** A value that changes to `undefined` is reported as changed (asserted above).

### Solution 35: Same Entries?

```js
const assert = require('node:assert/strict');

function mapsHaveSameEntries(first, second) {
  if (first.size !== second.size) {
    return false;
  }
  for (const [key, value] of first) {
    if (!second.has(key)) {
      return false; // a missing key must not match a stored undefined
    }
    if (second.get(key) !== value) {
      return false;
    }
  }
  return true;
}

assert.equal(mapsHaveSameEntries(new Map([['a', 1], ['b', 2]]), new Map([['b', 2], ['a', 1]])), true);
assert.equal(mapsHaveSameEntries(new Map([['a', 1]]), new Map([['a', 2]])), false);
assert.equal(mapsHaveSameEntries(new Map([['a', undefined]]), new Map([['b', undefined]])), false);
assert.equal(mapsHaveSameEntries(new Map(), new Map()), true);
assert.equal(mapsHaveSameEntries(new Map([['a', 1]]), new Map([['a', 1], ['b', 2]])), false); // sizes differ
assert.equal(mapsHaveSameEntries(new Map([['a', undefined]]), new Map([['a', undefined]])), true); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** If the sizes differ the Maps cannot match. With equal sizes, it is enough to check that every key of the first Map exists in the second with the same value, because the second Map then has no room for any extra key. The `has` check is essential: for a missing key `second.get(key)` is `undefined`, which would wrongly equal a stored `undefined`.

**Dry run:** `mapsHaveSameEntries(new Map([['a', undefined]]), new Map([['b', undefined]]))`:

| Step | Check | Result |
|---|---|---|
| 1 | `first.size !== second.size` (1 vs 1) | false, keep going |
| 2 | key `'a'`: `second.has('a')` | false, so `return false` |

**Time complexity:** O(n), where n is the size of the first Map.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty Maps are equal; different sizes are rejected at once; order never matters.

**Additional test:** Two Maps that both store `undefined` under the same key are equal (asserted above).

### Solution 36: Unique Pairs

```js
const assert = require('node:assert/strict');

function uniquePairs(pairs) {
  const seenKeys = new Set();
  const unique = [];
  for (const pair of pairs) {
    const key = pair[0] + ',' + pair[1]; // text compares by value; arrays do not
    if (!seenKeys.has(key)) {
      seenKeys.add(key);
      unique.push(pair);
    }
  }
  return unique;
}

const clicks = [[1, 2], [3, 4], [1, 2], [2, 1]];
assert.deepEqual(uniquePairs(clicks), [[1, 2], [3, 4], [2, 1]]);
assert.equal(new Set(clicks).size, 4); // a Set of the arrays themselves removes nothing
assert.deepEqual(uniquePairs([[-1, 0], [-1, 0]]), [[-1, 0]]);
assert.deepEqual(uniquePairs([]), []);
assert.deepEqual(uniquePairs([[1, 23], [12, 3]]), [[1, 23], [12, 3]]); // additional test: the comma matters
assert.equal(uniquePairs(clicks)[0], clicks[0]); // the original array is kept, not a copy
console.log('Solution 36: all tests passed');
```

**Approach:** Two arrays with the same numbers are still two objects, so a Set of arrays cannot find repeats. A string such as `'1,2'` compares by value, so we build one from each pair and store that in the Set. The comma is important: without it `[1, 23]` and `[12, 3]` would both become `'123'` and be mistaken for each other.

**Dry run:** `uniquePairs([[1, 2], [3, 4], [1, 2], [2, 1]])`:

| Step | `pair` | `key` | Seen before? | `unique` after |
|---|---|---|---|---|
| 1 | [1, 2] | '1,2' | no | [[1, 2]] |
| 2 | [3, 4] | '3,4' | no | [[1, 2], [3, 4]] |
| 3 | [1, 2] | '1,2' | **yes** | unchanged |
| 4 | [2, 1] | '2,1' | no | [[1, 2], [3, 4], [2, 1]] |

**Time complexity:** O(n), where n is the number of pairs.

**Space complexity:** O(d) auxiliary for the key Set, where d is the number of distinct pairs, plus the output array.

**Edge cases:** The empty array gives `[]`; negative numbers work because `-1` becomes the text `'-1'`; the order inside a pair matters.

**Additional test:** `[[1, 23], [12, 3]]` keeps both pairs (asserted above).

### Solution 37: Unique Unordered Pairs

```js
const assert = require('node:assert/strict');

function uniqueUnorderedPairs(roads) {
  const seenKeys = new Set();
  const unique = [];
  for (const road of roads) {
    const smaller = Math.min(road[0], road[1]);
    const larger = Math.max(road[0], road[1]);
    const key = smaller + ',' + larger; // [5, 1] and [1, 5] both give '1,5'
    if (!seenKeys.has(key)) {
      seenKeys.add(key);
      unique.push(road);
    }
  }
  return unique;
}

assert.deepEqual(uniqueUnorderedPairs([[1, 2], [2, 1], [3, 3], [1, 2]]), [[1, 2], [3, 3]]);
assert.deepEqual(uniqueUnorderedPairs([[5, 1], [1, 5]]), [[5, 1]]); // first spelling is kept
assert.deepEqual(uniqueUnorderedPairs([]), []);
assert.deepEqual(uniqueUnorderedPairs([[4, 4], [4, 4]]), [[4, 4]]); // additional test: a road to itself
assert.deepEqual(uniqueUnorderedPairs([[-3, 2], [2, -3]]), [[-3, 2]]);
console.log('Solution 37: all tests passed');
```

**Approach:** The previous problem's text key treats `[a, b]` and `[b, a]` as different. To treat them as the same we **normalise** before storing: always write the smaller number first. Both spellings then produce the same key, the second one is recognised as a repeat, and we keep the road exactly as it was written the first time.

**Dry run:** `uniqueUnorderedPairs([[1, 2], [2, 1], [3, 3]])`:

| Step | `road` | `smaller`, `larger` | `key` | Seen before? | `unique` after |
|---|---|---|---|---|---|
| 1 | [1, 2] | 1, 2 | '1,2' | no | [[1, 2]] |
| 2 | [2, 1] | 1, 2 | '1,2' | **yes** | unchanged |
| 3 | [3, 3] | 3, 3 | '3,3' | no | [[1, 2], [3, 3]] |

**Time complexity:** O(n), where n is the number of roads.

**Space complexity:** O(d) auxiliary for the key Set, where d is the number of distinct roads, plus the output.

**Edge cases:** A road from a town to itself has equal ends and works; negative towns work; the empty list gives `[]`.

**Additional test:** `[[4, 4], [4, 4]]` gives one road (asserted above).

### Solution 38: Does the Path Cross Itself?

```js
const assert = require('node:assert/strict');

function pathRevisitsPlace(moves) {
  let x = 0;
  let y = 0;
  const visited = new Set(['0,0']); // the starting square counts as visited
  for (const move of moves) {
    if (move === 'N') {
      y += 1;
    } else if (move === 'S') {
      y -= 1;
    } else if (move === 'E') {
      x += 1;
    } else if (move === 'W') {
      x -= 1;
    }
    const place = x + ',' + y;
    if (visited.has(place)) {
      return true;
    }
    visited.add(place);
  }
  return false;
}

assert.equal(pathRevisitsPlace('NESW'), true);
assert.equal(pathRevisitsPlace('NNEE'), false);
assert.equal(pathRevisitsPlace(''), false);
assert.equal(pathRevisitsPlace('NS'), true); // additional test: straight back to the start
assert.equal(pathRevisitsPlace('EENNWWS'), false);
assert.equal(pathRevisitsPlace('EENNWWSS'), true);
console.log('Solution 38: all tests passed');
```

**Approach:** The current position is two numbers, `x` and `y`, which we update for each move. To remember positions we turn each into a text key such as `'0,1'`, and a Set answers "have I stood here before?" in about one step. We put the start `'0,0'` in the Set before the first move, so returning there counts. The first repeat ends the function with `true`; finishing all moves means every position was new.

**Dry run:** `pathRevisitsPlace('NESW')`:

| Step | `move` | `x`, `y` | `place` | `visited.has(place)` | `visited` after |
|---|---|---|---|---|---|
| setup | | 0, 0 | | | {0,0} |
| 1 | N | 0, 1 | '0,1' | false | {0,0; 0,1} |
| 2 | E | 1, 1 | '1,1' | false | {0,0; 0,1; 1,1} |
| 3 | S | 1, 0 | '1,0' | false | {0,0; 0,1; 1,1; 1,0} |
| 4 | W | 0, 0 | '0,0' | **true** | `return true` |

**Time complexity:** O(n), where n is the number of moves.

**Space complexity:** O(n) auxiliary for the visited Set, since each move can add one position.

**Edge cases:** The empty string gives `false`; two opposite moves in a row return to the previous position, which is always a repeat.

**Additional test:** `'NS'` returns `true` at once (asserted above).

### Solution 39: A Notebook for Objects

```js
const assert = require('node:assert/strict');

function makeNoteBook() {
  const notesByItem = new Map(); // object -> array of notes; hidden inside the closure

  function addNote(item, text) {
    if (!notesByItem.has(item)) {
      notesByItem.set(item, []);
    }
    notesByItem.get(item).push(text);
  }

  function notesFor(item) {
    if (!notesByItem.has(item)) {
      return [];
    }
    return [...notesByItem.get(item)]; // a copy, so callers cannot change the stored array
  }

  function itemCount() {
    return notesByItem.size;
  }

  return { addNote, notesFor, itemCount };
}

const book = makeNoteBook();
const door = { name: 'door' };
const copyOfDoor = { name: 'door' };
const window1 = { name: 'window' };
assert.equal(book.itemCount(), 0);
book.addNote(door, 'squeaks');
book.addNote(door, 'needs paint');
book.addNote(window1, 'cracked');
assert.deepEqual(book.notesFor(door), ['squeaks', 'needs paint']);
assert.deepEqual(book.notesFor(copyOfDoor), []); // a look-alike is a different object
assert.equal(book.itemCount(), 2);
const copy = book.notesFor(door);
copy.push('vandalised');
assert.deepEqual(book.notesFor(door), ['squeaks', 'needs paint']); // additional test: the copy is safe
assert.equal(makeNoteBook().itemCount(), 0); // notebooks are independent
assert.deepEqual(door, { name: 'door' }); // the objects themselves were never changed
console.log('Solution 39: all tests passed');
```

**Approach:** The Map is created inside `makeNoteBook`, so the three inner functions can all use it but nothing outside can reach it (this is a closure). Objects work as Map keys, matched by identity, so notes belong to one exact object and the objects themselves are never modified. `notesFor` returns a spread copy so a caller cannot alter the stored array by accident.

**Dry run:** the calls in order:

| Call | Map contents afterwards (key: notes) |
|---|---|
| `addNote(door, 'squeaks')` | door: [squeaks] |
| `addNote(door, 'needs paint')` | door: [squeaks, needs paint] |
| `addNote(window1, 'cracked')` | door: [squeaks, needs paint], window1: [cracked] |
| `notesFor(copyOfDoor)` | unchanged; `has(copyOfDoor)` is false, so `[]` |

**Time complexity:** `addNote` and `itemCount` are O(1); `notesFor` is O(k), where k is the number of notes for that item (the copy).

**Space complexity:** O(t) for t stored notes in total.

**Edge cases:** An item with no notes gives `[]`; a look-alike object has its own separate notes; two notebooks never share data.

**Additional test:** Pushing into a returned copy does not change the notebook (asserted above).

### Solution 40: First Shared Item

```js
const assert = require('node:assert/strict');

function firstSharedItem(listA, listB) {
  const inB = new Set(listB); // built once, before the loop
  for (const item of listA) {
    if (inB.has(item)) {
      return item;
    }
  }
  return undefined;
}

assert.equal(firstSharedItem([4, 7, 9], [9, 7, 1]), 7);
assert.equal(firstSharedItem([1, 2], [3]), undefined);
assert.equal(firstSharedItem([], [1]), undefined);
assert.equal(firstSharedItem([1], []), undefined);
assert.equal(firstSharedItem(['b', 'a'], ['a', 'b']), 'b'); // additional test: the order of listA wins
assert.equal(firstSharedItem([1, '1'], ['1']), '1'); // types matter
console.log('Solution 40: all tests passed');
```

**Approach:** Asking "is this item in listB?" with a loop over `listB` costs up to `m` steps each time. A Set answers the same question in about one step, so we pay `m` steps once to build it and then one step per item of `listA`. Walking `listA` in order means the first item that the Set confirms is the first shared item in `listA`'s order.

**Dry run:** `firstSharedItem([4, 7, 9], [9, 7, 1])`, with `inB = {9, 7, 1}`:

| Step | `item` | `inB.has(item)` | Action |
|---|---|---|---|
| 1 | 4 | false | continue |
| 2 | 7 | true | `return 7` |

**Time complexity:** O(a + b), where a and b are the lengths of `listA` and `listB`.

**Space complexity:** O(b) auxiliary for the Set.

**Edge cases:** Either list empty gives `undefined`; `1` and `'1'` are different.

**Additional test:** `firstSharedItem(['b', 'a'], ['a', 'b'])` returns `'b'`, because `listA` decides the order (asserted above).

#### Improved approach: counting the work of both versions

```js
const assert = require('node:assert/strict');

function firstSharedItemNested(listA, listB) {
  let comparisons = 0;
  for (const itemA of listA) {
    for (const itemB of listB) {
      comparisons += 1;
      if (itemA === itemB) {
        return { item: itemA, work: comparisons };
      }
    }
  }
  return { item: undefined, work: comparisons };
}

function firstSharedItemWithSet(listA, listB) {
  let operations = listB.length; // one add for each item put into the Set
  const inB = new Set(listB);
  for (const itemA of listA) {
    operations += 1; // one has() for each item of listA
    if (inB.has(itemA)) {
      return { item: itemA, work: operations };
    }
  }
  return { item: undefined, work: operations };
}

const listA = [];
const listB = [];
for (let value = 0; value < 100; value += 1) {
  listA.push(value);
  listB.push(value + 100); // nothing is shared: the worst case
}
assert.deepEqual(firstSharedItemNested(listA, listB), { item: undefined, work: 10000 });
assert.deepEqual(firstSharedItemWithSet(listA, listB), { item: undefined, work: 200 });
console.log('Solution 40 (counting): all tests passed');
```

**Trade-offs:** With two lists of 100 items and nothing in common, the nested loops make 100 × 100 = 10,000 comparisons, while the Set version does 100 adds and 100 lookups, 200 operations. Doubling the lists to 200 quadruples the first number (40,000) but only doubles the second (400). The Set costs extra memory for its copy of `listB`, and for two tiny lists the simple nested loops are fine. Real timing also depends on the engine.

### Solution 41: Recent Searches

```js
const assert = require('node:assert/strict');

function addRecentSearch(recent, term, limit) {
  recent.delete(term); // a known term is removed first, so add() puts it at the end
  recent.add(term);
  if (recent.size > limit) {
    for (const oldest of recent) {
      recent.delete(oldest);
      return oldest; // only the first (oldest) value is needed
    }
  }
  return undefined;
}

const recent = new Set(['a', 'b', 'c']);
assert.equal(addRecentSearch(recent, 'b', 3), undefined);
assert.deepEqual([...recent], ['a', 'c', 'b']);
assert.equal(addRecentSearch(recent, 'd', 3), 'a');
assert.deepEqual([...recent], ['c', 'b', 'd']);
const small = new Set(); // additional test: filling up from empty, then limit 1
assert.equal(addRecentSearch(small, 'x', 2), undefined);
assert.equal(addRecentSearch(small, 'y', 2), undefined);
assert.equal(addRecentSearch(small, 'z', 2), 'x');
assert.deepEqual([...small], ['y', 'z']);
const single = new Set(['only']);
assert.equal(addRecentSearch(single, 'next', 1), 'only');
assert.equal(addRecentSearch(single, 'next', 1), undefined);
console.log('Solution 41: all tests passed');
```

**Approach:** A Set orders values by when they were last added as new values. Deleting a known term and adding it again therefore makes it the newest, and a new term is simply added at the end. Only a new term can push the size over the limit; then the oldest value is the first one a loop meets, so we delete and return it. A repeated search keeps the size the same and evicts nothing.

**Dry run:** `addRecentSearch(recent, 'd', 3)` with `recent = {a, c, b}`:

| Step | Action | `recent` after | Result |
|---|---|---|---|
| 1 | `delete('d')` (not present) | a, c, b | |
| 2 | `add('d')` | a, c, b, d | size 4 |
| 3 | `4 > 3`, so loop: `oldest` is `a` | c, b, d (after `delete('a')`) | return `'a'` |

**Time complexity:** O(1). A fixed number of Set operations; the loop returns on its first turn.

**Space complexity:** O(1) auxiliary; the Set holds at most `limit` terms.

**Edge cases:** A repeated term never evicts; with `limit` `1` each new term evicts the previous one; an empty Set simply fills up.

**Additional test:** Filling a Set with limit `2` evicts `'x'` on the third term (asserted above).

#### Improved approach: read the first value without a loop

```js
const assert = require('node:assert/strict');

function addRecentSearch(recent, term, limit) {
  recent.delete(term);
  recent.add(term);
  if (recent.size <= limit) {
    return undefined;
  }
  const oldest = recent.values().next().value; // the first value of the Set
  recent.delete(oldest);
  return oldest;
}

const recent = new Set(['a', 'b', 'c']);
assert.equal(addRecentSearch(recent, 'd', 3), 'a');
assert.deepEqual([...recent], ['b', 'c', 'd']);
assert.equal(addRecentSearch(recent, 'c', 3), undefined);
assert.deepEqual([...recent], ['b', 'd', 'c']);
console.log('Solution 41 (next): all tests passed');
```

**Trade-offs:** `recent.values()` is an iterator, and `.next()` asks it for its first item, returned as `{ value, done }`. This states the intent ("take the first value") more directly than a loop that returns immediately, and it is the form you will see in most code. The loop needs no knowledge of `.next()`. Both are constant time.

### Solution 42: Happy Numbers

```js
const assert = require('node:assert/strict');

function sumOfSquaredDigits(number) {
  let total = 0;
  let remaining = number;
  while (remaining > 0) {
    const digit = remaining % 10;
    total += digit * digit;
    remaining = Math.floor(remaining / 10);
  }
  return total;
}

function isHappyNumber(n) {
  const seen = new Set();
  let current = n;
  while (current !== 1 && !seen.has(current)) {
    seen.add(current);
    current = sumOfSquaredDigits(current);
  }
  return current === 1;
}

assert.equal(isHappyNumber(19), true);
assert.equal(isHappyNumber(2), false);
assert.equal(isHappyNumber(1), true);
assert.equal(isHappyNumber(7), true); // 7 -> 49 -> 97 -> 130 -> 10 -> 1
assert.equal(isHappyNumber(4), false);
assert.equal(isHappyNumber(100), true); // additional test: 100 -> 1 at once
assert.equal(sumOfSquaredDigits(82), 68);
console.log('Solution 42: all tests passed');
```

**Approach:** The helper peels digits off with `% 10` and `Math.floor(x / 10)` and adds their squares. The main loop follows the sequence until it hits `1` (happy) or a number it has already seen. Seeing a number twice means the sequence is going round a loop that never contains `1`, so we can stop. Without the Set the loop would run forever for an unhappy number.

**Dry run:** `isHappyNumber(19)`:

| Step | `current` | `current !== 1` and not seen | `seen` after | Next `current` |
|---|---|---|---|---|
| 1 | 19 | yes | {19} | 1 + 81 = 82 |
| 2 | 82 | yes | {19, 82} | 64 + 4 = 68 |
| 3 | 68 | yes | {19, 82, 68} | 36 + 64 = 100 |
| 4 | 100 | yes | {19, 82, 68, 100} | 1 |
| 5 | 1 | no, stop | | return `true` |

**Time complexity:** each step costs O(d), where d is the number of digits. The number of steps is small: for every `n` up to two million the sequence reaches `1` or a repeat within 20 steps.

**Space complexity:** O(s) auxiliary for the Set, where s is the number of steps taken (at most about twenty here).

**Edge cases:** `1` is happy at once; a number whose digit-square sum is `1` (such as `100`) is happy after one step; unhappy numbers always enter a loop, which the Set detects.

**Additional test:** `isHappyNumber(100)` is `true` (asserted above).

### Solution 43: Available Courses

```js
const assert = require('node:assert/strict');

function availableCourses(prerequisites, completed) {
  const available = [];
  for (const [course, required] of prerequisites) {
    if (completed.has(course)) {
      continue; // already taken
    }
    if (required.every((need) => completed.has(need))) {
      available.push(course);
    }
  }
  return available;
}

const prerequisites = new Map([
  ['math2', ['math1']],
  ['physics', ['math1', 'math2']],
  ['math1', []],
  ['art', []],
]);
assert.deepEqual(availableCourses(prerequisites, new Set(['math1'])), ['math2', 'art']);
assert.deepEqual(availableCourses(prerequisites, new Set(['math1', 'math2'])), ['physics', 'art']);
assert.deepEqual(availableCourses(prerequisites, new Set(['math1', 'math2', 'physics', 'art'])), []);
assert.deepEqual(availableCourses(new Map(), new Set(['x'])), []);
assert.deepEqual(availableCourses(prerequisites, new Set()), ['math1', 'art']); // additional test: a fresh student
console.log('Solution 43: all tests passed');
```

**Approach:** Each Map entry gives a course and the array of courses it requires. A course already in `completed` is skipped. For the rest, `required.every(...)` asks "does the Set have every required course?", and it is `true` for an empty array, which is exactly the rule that a course with no prerequisites is available. Looping over the Map keeps the output in the Map's order.

**Dry run:** `availableCourses(prerequisites, new Set(['math1']))`:

| Step | `course` | Completed already? | `required` | All required completed? | `available` after |
|---|---|---|---|---|---|
| 1 | math2 | no | [math1] | yes | [math2] |
| 2 | physics | no | [math1, math2] | no (math2 missing) | [math2] |
| 3 | math1 | yes, skip | | | [math2] |
| 4 | art | no | [] | yes (nothing required) | [math2, art] |

**Time complexity:** O(c + r), where c is the number of courses and r the total length of all prerequisite lists; each `has` takes about one step.

**Space complexity:** O(k) for the result, where k is the number of available courses.

**Edge cases:** An empty Map gives `[]`; a fresh student sees only courses with no prerequisites; a student who has finished everything gets `[]`.

**Additional test:** With no completed courses the answer is `['math1', 'art']` (asserted above).

### Solution 44: Build a Follow Graph

```js
const assert = require('node:assert/strict');

function buildFollowGraph(follows) {
  const graph = new Map();
  for (const [follower, followed] of follows) {
    if (!graph.has(follower)) {
      graph.set(follower, new Set());
    }
    if (!graph.has(followed)) {
      graph.set(followed, new Set()); // a followed person is a key even if they follow nobody
    }
    graph.get(follower).add(followed);
  }
  return graph;
}

// Test helper: turn the Map of Sets into plain arrays so that order can be checked.
function graphToArrays(graph) {
  return [...graph].map(([person, followed]) => [person, [...followed]]);
}

const follows = [['ana', 'ben'], ['ana', 'cy'], ['ben', 'ana'], ['ana', 'ben']];
assert.deepEqual(graphToArrays(buildFollowGraph(follows)), [
  ['ana', ['ben', 'cy']],
  ['ben', ['ana']],
  ['cy', []],
]);
assert.equal(buildFollowGraph([]).size, 0);
assert.deepEqual(graphToArrays(buildFollowGraph([['x', 'x']])), [['x', ['x']]]); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** The Map's values are Sets, and each Set must exist before we can add to it. For every pair we make sure the follower and the followed person both have an entry, creating an empty Set on first sight, and then add the followed person to the follower's Set. The Set silently ignores a repeated pair. Because we create the entry of the followed person too, people who only appear on the right-hand side are included.

**Dry run:** `buildFollowGraph([['ana', 'ben'], ['ana', 'cy'], ['ben', 'ana']])`:

| Step | Pair | Entries created | Graph after |
|---|---|---|---|
| 1 | ana, ben | ana, ben | ana: {ben}, ben: {} |
| 2 | ana, cy | cy | ana: {ben, cy}, ben: {}, cy: {} |
| 3 | ben, ana | none | ana: {ben, cy}, ben: {ana}, cy: {} |

**Time complexity:** O(p), where p is the number of pairs: each step is a few Map and Set operations.

**Space complexity:** O(P + q), where P is the number of people and q the number of distinct follow pairs (the output).

**Edge cases:** An empty list gives an empty Map; a self-follow puts the person in their own Set; a repeated pair is stored once.

**Additional test:** `[['x', 'x']]` gives `x` following `x` (asserted above).

### Solution 45: Mutual Follows

```js
const assert = require('node:assert/strict');

function findMutualFollows(graph) {
  const mutual = [];
  for (const [person, followed] of graph) {
    for (const other of followed) {
      const followsBack = graph.get(other)?.has(person) ?? false;
      if (person < other && followsBack) {
        mutual.push(person + ' & ' + other); // reported only from the alphabetically earlier side
      }
    }
  }
  return mutual.sort();
}

const graph = new Map([
  ['ana', new Set(['ben', 'cy'])],
  ['ben', new Set(['ana', 'cy'])],
  ['cy', new Set(['ana'])],
]);
assert.deepEqual(findMutualFollows(graph), ['ana & ben', 'ana & cy']);
assert.deepEqual(findMutualFollows(new Map()), []);
assert.deepEqual(findMutualFollows(new Map([['x', new Set(['x'])]])), []); // a self-follow is no pair
assert.deepEqual(findMutualFollows(new Map([['ana', new Set(['zed'])]])), []); // zed is not a key
const crowd = new Map([ // additional test: reported pairs come out sorted
  ['dee', new Set(['bo'])],
  ['bo', new Set(['dee', 'al'])],
  ['al', new Set(['bo'])],
]);
assert.deepEqual(findMutualFollows(crowd), ['al & bo', 'bo & dee']);
console.log('Solution 45: all tests passed');
```

**Approach:** For each person and each person they follow (`other`), we ask whether `other`'s own Set contains `person`. `graph.get(other)?.has(person)` is safe even when `other` is not a key: the `?.` stops at `undefined`, and `?? false` turns that into `false`. Each mutual pair would be found twice, once from each person, so we report it only when `person < other` (the alphabetically earlier name), which also puts the names in order inside the string. A final `sort` orders the whole list.

**Dry run:** the three-person `graph` above:

| Step | `person` | `other` | `followsBack` | `person < other` | `mutual` after |
|---|---|---|---|---|---|
| 1 | ana | ben | true | yes | [ana & ben] |
| 2 | ana | cy | true | yes | [ana & ben, ana & cy] |
| 3 | ben | ana | true | no (reported already) | unchanged |
| 4 | ben | cy | false | yes | unchanged |
| 5 | cy | ana | true | no | unchanged |

**Time complexity:** O(F + m log m), where F is the total number of follow relationships (each checked with one `get` and one `has`) and m is the number of mutual pairs being sorted.

**Space complexity:** O(m) for the result.

**Edge cases:** An empty graph gives `[]`; a self-follow fails `person < other`; a followed person who is not a key follows nobody.

**Additional test:** A three-person chain reports `['al & bo', 'bo & dee']` in sorted order (asserted above).

### Solution 46: Unique Email Addresses

```js
const assert = require('node:assert/strict');

function normalizeEmail(email) {
  const parts = email.split('@');
  let local = parts[0];
  const domain = parts[1];
  const plusIndex = local.indexOf('+');
  if (plusIndex !== -1) {
    local = local.slice(0, plusIndex); // ignore everything from the first +
  }
  local = local.split('.').join(''); // remove every dot in the local part
  return local + '@' + domain; // the domain is kept exactly as written
}

function countUniqueEmails(emails) {
  const mailboxes = new Set();
  for (const email of emails) {
    mailboxes.add(normalizeEmail(email));
  }
  return mailboxes.size;
}

assert.equal(countUniqueEmails(['ana.b+news@mail.com', 'anab@mail.com', 'ana.b@other.com']), 2);
assert.equal(countUniqueEmails(['a@x.com', 'a@xc.om']), 2); // domain dots are kept
assert.equal(countUniqueEmails([]), 0);
assert.equal(countUniqueEmails(['same@x.com', 'same@x.com']), 1);
assert.equal(normalizeEmail('a.b.c+d+e@x.org'), 'abc@x.org'); // additional test: cut at the first +
console.log('Solution 46: all tests passed');
```

**Approach:** Two addresses name the same mailbox exactly when their normalised forms are equal, and equal text is something a Set recognises. So the work is two parts: a helper that computes the normal form, and a Set that counts distinct normal forms. The helper splits at `@`, cuts the local part at the first `+` (`indexOf` finds it, `slice` keeps what is before it), removes dots with `split('.').join('')`, and puts the unchanged domain back.

**Dry run:** `normalizeEmail('ana.b+news@mail.com')`:

| Step | Value |
|---|---|
| `split('@')` | `['ana.b+news', 'mail.com']` |
| `local.indexOf('+')` | 5, so `local` becomes `'ana.b'` |
| remove dots | `'anab'` |
| result | `'anab@mail.com'` |

`'anab@mail.com'` normalises to itself, so the Set ends with one entry for these two addresses.

**Time complexity:** O(L), where L is the total number of characters in all addresses.

**Space complexity:** O(d) auxiliary for the Set, where d is the number of distinct mailboxes (plus short temporary strings).

**Edge cases:** The empty list gives `0`; repeated addresses count once; dots in the domain are never removed.

**Additional test:** `'a.b.c+d+e@x.org'` normalises to `'abc@x.org'` (asserted above).

### Solution 47: Reachable Towns

```js
const assert = require('node:assert/strict');

function reachableTowns(roads, start) {
  const visited = new Set([start]); // towns found so far
  const todo = [start]; // towns whose roads have not been followed yet
  while (todo.length > 0) {
    const town = todo.pop();
    for (const next of roads.get(town) ?? []) {
      if (!visited.has(next)) {
        visited.add(next);
        todo.push(next);
      }
    }
  }
  return [...visited].sort();
}

const roads = new Map([
  ['A', ['B', 'C']],
  ['B', ['D']],
  ['C', ['D']],
  ['D', []],
  ['E', ['A']],
]);
assert.deepEqual(reachableTowns(roads, 'A'), ['A', 'B', 'C', 'D']);
assert.deepEqual(reachableTowns(roads, 'E'), ['A', 'B', 'C', 'D', 'E']);
assert.deepEqual(reachableTowns(roads, 'D'), ['D']);
assert.deepEqual(reachableTowns(new Map([['A', ['B']], ['B', ['A']]]), 'A'), ['A', 'B']); // a loop
assert.deepEqual(reachableTowns(new Map(), 'Z'), ['Z']); // additional test: start has no entry
console.log('Solution 47: all tests passed');
```

**Approach:** `visited` records every town we have discovered, so no town is handled twice (which is what stops loops). `todo` holds discovered towns whose outgoing roads we still need to follow. Each turn we take one town off `todo`, look at the towns it leads to, and for every one not yet visited we mark it visited and add it to `todo`. When `todo` is empty, every reachable town is in `visited`. The traversal order does not affect the result, so we sort at the end to give a predictable answer.

**Dry run:** `reachableTowns(roads, 'A')`:

| Step | `town` taken | Roads out | `visited` after | `todo` after |
|---|---|---|---|---|
| setup | | | {A} | [A] |
| 1 | A | B, C | {A, B, C} | [B, C] |
| 2 | C | D | {A, B, C, D} | [B, D] |
| 3 | D | (none) | {A, B, C, D} | [B] |
| 4 | B | D (already visited) | {A, B, C, D} | [] |

`todo` is empty, so the sorted result is `['A', 'B', 'C', 'D']`.

**Time complexity:** O(V + R + V log V), where V is the number of reachable towns and R the number of roads out of them: each town is taken off `todo` once and each road is looked at once, plus the final sort.

**Space complexity:** O(V) for `visited` and `todo`.

**Edge cases:** A start without roads gives just the start; loops terminate because of `visited`; a town with no Map entry is handled by `?? []`.

**Additional test:** `reachableTowns(new Map(), 'Z')` returns `['Z']` (asserted above).

### Solution 48: Independent Copy of a Map of Lists

```js
const assert = require('node:assert/strict');

function cloneMapOfLists(original) {
  const clone = new Map();
  for (const [key, list] of original) {
    clone.set(key, [...list]); // a new array with the same items
  }
  return clone;
}

const original = new Map([['a', [1, 2]], ['b', []]]);
const clone = cloneMapOfLists(original);
clone.get('a').push(3);
assert.deepEqual(original.get('a'), [1, 2]); // the original is untouched
assert.deepEqual(clone.get('a'), [1, 2, 3]);
assert.notEqual(clone.get('b'), original.get('b')); // even empty arrays are separate
assert.deepEqual([...clone.keys()], ['a', 'b']); // same key order
clone.set('c', ['new']); // additional test: adding to the clone's Map
assert.equal(original.has('c'), false);
const shallow = new Map(original); // the trap: a plain Map copy shares the arrays
assert.equal(shallow.get('a'), original.get('a'));
assert.deepEqual([...cloneMapOfLists(new Map())], []);
console.log('Solution 48: all tests passed');
```

**Approach:** `new Map(original)` creates a new Map object, but each key still points at the **same** array as before, because an array is held by reference. To get independent arrays we build the clone entry by entry and store `[...list]`, a new array holding the same items. Because the items are numbers and strings, one extra level of copying is enough: nothing deeper is shared.

**Dry run:** `cloneMapOfLists(new Map([['a', [1, 2]], ['b', []]]))`:

| Step | `key` | `list` | Stored in `clone` |
|---|---|---|---|
| 1 | a | the original `[1, 2]` | a new array `[1, 2]` |
| 2 | b | the original `[]` | a new array `[]` |

**Time complexity:** O(n + t), where n is the number of keys and t the total number of items copied.

**Space complexity:** O(n + t) for the clone (the output).

**Edge cases:** An empty Map gives an empty Map; empty arrays are copied into separate empty arrays; if the items themselves were objects, they would still be shared.

**Additional test:** Adding a key to the clone does not add it to the original (asserted above).

### Solution 49: Attach Customer Names

```js
const assert = require('node:assert/strict');

function attachCustomerNames(orders, customers) {
  const nameById = new Map();
  for (const customer of customers) {
    nameById.set(customer.id, customer.name); // a later duplicate id overwrites
  }
  const result = [];
  for (const order of orders) {
    const customerName = nameById.has(order.customerId) ? nameById.get(order.customerId) : 'unknown';
    result.push({ orderId: order.orderId, customerName, total: order.total });
  }
  return result;
}

const customers = [{ id: 1, name: 'Ana' }, { id: 2, name: 'Ben' }];
const orders = [
  { orderId: 'o1', customerId: 2, total: 30 },
  { orderId: 'o2', customerId: 9, total: 5 },
  { orderId: 'o3', customerId: 1, total: 12 },
];
assert.deepEqual(attachCustomerNames(orders, customers), [
  { orderId: 'o1', customerName: 'Ben', total: 30 },
  { orderId: 'o2', customerName: 'unknown', total: 5 },
  { orderId: 'o3', customerName: 'Ana', total: 12 },
]);
assert.deepEqual(attachCustomerNames([], customers), []);
assert.equal(orders[0].customerName, undefined); // the input orders were not changed
assert.equal(attachCustomerNames([{ orderId: 'x', customerId: '1', total: 1 }], customers)[0].customerName, 'unknown');
const blank = [{ id: 7, name: '' }]; // additional test: an empty name is still a name
assert.equal(attachCustomerNames([{ orderId: 'y', customerId: 7, total: 2 }], blank)[0].customerName, '');
console.log('Solution 49: all tests passed');
```

**Approach:** Searching the customer list for every order would repeat the same scan many times. Instead we scan the customers **once** to build a Map from id to name, and then each order needs a single lookup. `has` decides between "found" and `'unknown'`, so an empty-string name or a `0`-like value is never mistaken for missing. We build new result objects and leave the inputs unchanged. Because the Map compares keys like `===`, the number `1` and the text `'1'` do not match.

**Dry run:** `attachCustomerNames(orders, customers)`, after `nameById = {1 => Ana, 2 => Ben}`:

| Step | `order.customerId` | `nameById.has(...)` | `customerName` |
|---|---|---|---|
| 1 | 2 | true | Ben |
| 2 | 9 | false | unknown |
| 3 | 1 | true | Ana |

**Time complexity:** O(c + o), where c is the number of customers and o the number of orders. A version using `customers.find` inside the order loop would be O(c × o).

**Space complexity:** O(c) auxiliary for the Map, plus the output list.

**Edge cases:** No orders gives `[]`; an unknown or differently typed id gives `'unknown'`; an empty-string name is kept.

**Additional test:** A customer named `''` is returned as `''`, not `'unknown'` (asserted above).

### Solution 50: A Tiny Inventory

```js
const assert = require('node:assert/strict');

function makeInventory() {
  const stock = new Map(); // item -> quantity, private to this inventory

  function add(item, quantity) {
    const newQuantity = (stock.get(item) ?? 0) + quantity;
    stock.set(item, newQuantity);
    return newQuantity;
  }

  function remove(item, quantity) {
    const current = stock.get(item) ?? 0;
    if (current < quantity) {
      return false; // unknown item or not enough stock: change nothing
    }
    if (current === quantity) {
      stock.delete(item); // an empty shelf is removed, not kept at 0
    } else {
      stock.set(item, current - quantity);
    }
    return true;
  }

  function quantityOf(item) {
    return stock.get(item) ?? 0;
  }

  function itemsInOrder() {
    return [...stock.keys()];
  }

  function totalUnits() {
    let total = 0;
    for (const quantity of stock.values()) {
      total += quantity;
    }
    return total;
  }

  return { add, remove, quantityOf, itemsInOrder, totalUnits };
}

const inventory = makeInventory();
assert.equal(inventory.add('tea', 5), 5);
assert.equal(inventory.add('jam', 2), 2);
assert.equal(inventory.add('tea', 3), 8);
assert.deepEqual(inventory.itemsInOrder(), ['tea', 'jam']);
assert.equal(inventory.totalUnits(), 10);
assert.equal(inventory.remove('jam', 5), false); // only 2 in stock
assert.equal(inventory.quantityOf('jam'), 2); // unchanged
assert.equal(inventory.remove('jam', 2), true);
assert.deepEqual(inventory.itemsInOrder(), ['tea']);
assert.equal(inventory.quantityOf('jam'), 0);
assert.equal(inventory.remove('ghost', 1), false);
assert.equal(inventory.remove('tea', 3), true);
assert.equal(inventory.quantityOf('tea'), 5);
inventory.remove('tea', 5); // additional test: a re-added item goes to the end
inventory.add('jam', 1);
inventory.add('tea', 1);
assert.deepEqual(inventory.itemsInOrder(), ['jam', 'tea']);
assert.equal(makeInventory().totalUnits(), 0); // a new inventory is separate and empty
console.log('Solution 50: all tests passed');
```

**Approach:** One private Map holds the whole state, and the five functions share it through the closure. `add` and `remove` use the read-change-write pattern from Problem 15. `remove` has three outcomes, decided by comparing the current stock (`?? 0` makes an unknown item count as `0`) with the quantity asked for: not enough returns `false`, exactly enough deletes the entry, and more than enough stores the smaller number. Deleting at zero keeps `itemsInOrder` honest, and re-adding the item puts it at the end of the Map.

**Dry run:** the first calls in order:

| Call | Result | `stock` afterwards |
|---|---|---|
| `add('tea', 5)` | 5 | tea=5 |
| `add('jam', 2)` | 2 | tea=5, jam=2 |
| `add('tea', 3)` | 8 | tea=8, jam=2 |
| `remove('jam', 5)` | false | tea=8, jam=2 |
| `remove('jam', 2)` | true | tea=8 |
| `add('jam', 1)` | 1 | tea=8, jam=1 |

**Time complexity:** `add`, `remove` and `quantityOf` are O(1); `itemsInOrder` and `totalUnits` are O(k), where k is the number of items in stock.

**Space complexity:** O(k) for the Map.

**Edge cases:** Removing an unknown item or too much returns `false` and changes nothing; removing exactly all deletes the entry; separate inventories do not share data.

**Additional test:** An item removed completely and added again appears at the end of `itemsInOrder` (asserted above).
