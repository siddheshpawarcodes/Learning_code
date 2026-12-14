# Objects as Lookup Tables: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Strings and Character Processing](../04-strings-and-character-processing/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Translate codes into values with a table, and answer safely when the key is missing.
- Test for a key with `Object.hasOwn`, and explain why truthiness and `in` are not good enough.
- Build a table from an array of records (an index), from pairs, and by merging two tables.
- Group items by a key, by a computed key, and in two levels.
- Invert a mapping, and handle values that repeat.
- Move between tables and arrays with `Object.entries`, sorting and `Object.fromEntries`.
- Avoid the pitfalls: inherited keys, keys that become strings, key order, and lists shared by accident.
- Read and build nested tables, including following a path of keys.
- Compare scanning a list with building a table, and state the cost of each honestly.

## The concept in brief

A **lookup table** is a plain object used to answer "what goes with this key?" in about one step, however many entries it holds. Building one from `n` items costs one pass, O(n) time and O(n) extra memory. Each later lookup, insert or delete is O(1) on average. Almost every problem here is one of four jobs:

| Job | What goes in | What comes out |
|---|---|---|
| Translate | a code | its meaning, or a default |
| Index | an array of records | a table keyed by one field |
| Group | items that share a key | a table whose values are lists |
| Invert | a table | a table with keys and values swapped |

## Syntax and important rules

```text
Object.hasOwn(table, key)      true if the table itself has the key (not an inherited one)
table[key] = value             add, or replace the value
delete table[key]              remove
Object.entries(table)          array of [key, value] pairs
Object.fromEntries(pairs)      object built from an array of [key, value] pairs
Object.create(null)            an empty table with nothing inherited
```

1. **Ask about keys with `Object.hasOwn`**, not with `if (table[key])` and not with `in`. Stored values such as `0` and `''` are falsy, and names such as `'constructor'` are inherited.
2. **Every key is a string.** `table[1]` and `table['1']` are one key, and every plain object used as a key is the key `'[object Object]'`.
3. **Whole-number keys come first, in ascending order.** Other keys follow in the order they were added.
4. **Create a list before you push to it.** A new key starts with no value at all.
5. **One key holds one value.** Say in your answer whether the first write, the last write or a list wins.
6. A table of records holds the **same objects** as the array it came from (references, not copies).
7. State complexity with `n` defined, and separate extra memory from the size of the input. Lookups are O(1) **on average**, and real engines can differ.

## Worked examples

### Worked Example 1: Currency for a Country Code

**Restate the task.** A payment page knows three countries. `currencyOf(countryCode)` returns the currency code for a country code, and `'unknown'` for any other text. That includes tricky words such as `'toString'`.

**Inputs and outputs.** Input: `countryCode`, a string. Output: a string.

**Example by hand.** `'FR'` gives `'EUR'`. `'XX'` gives `'unknown'`. `'toString'` must also give `'unknown'`, because the table never stored that key.

**Thinking about the table.** The keys are the country codes and the values are the currencies. A miss must be detected by asking "does the table itself have this key?", which is `Object.hasOwn`. The shortcut `table[code] ?? 'unknown'` fails for `'toString'`, because the plain object inherits a function with that name.

**Pseudocode.**

```text
table = { US: 'USD', FR: 'EUR', JP: 'JPY' }
if the table itself has the key countryCode:
    return table[countryCode]
return 'unknown'
```

**Code, with a test and its verified output.**

```js
const currencyByCountry = { US: 'USD', FR: 'EUR', JP: 'JPY' };

function currencyOf(countryCode) {
  if (Object.hasOwn(currencyByCountry, countryCode)) {
    return currencyByCountry[countryCode];
  }
  return 'unknown';
}

console.log(currencyOf('FR'));
console.log(currencyOf('XX'));
console.log(currencyOf('toString'));
console.log(currencyByCountry['toString'] ?? 'unknown');
```

```output
EUR
unknown
unknown
[Function: toString]
```

**Why it works, by trace.** `'FR'` is an own key, so the first `return` gives `'EUR'`. `'XX'` and `'toString'` are not own keys, so both reach `return 'unknown'`. The last line shows the shortcut failing: the inherited function is not `undefined`, so `??` keeps it. Time O(1) per call, extra space O(1).

### Worked Example 2: Orders per Customer

**Restate the task.** You are given orders, each with an `id` and a `customer`. Return a table that maps each customer to the list of their order ids, in the order the orders appear.

**Inputs and outputs.** Input: `orders`, an array of `{ id, customer }` objects. Output: an object whose values are arrays of ids.

**Example by hand.** `[{ id: 1, customer: 'Ana' }, { id: 2, customer: 'Ben' }, { id: 3, customer: 'Ana' }]` gives `{ Ana: [1, 3], Ben: [2] }`.

**Thinking about the table.** Many orders can share a customer, so each value must be a list. The first time a customer appears we create an empty list; every time we add the order id to it.

**Pseudocode.**

```text
groups = empty table
for each order:
    if groups does not have order.customer: groups[order.customer] = empty list
    add order.id to groups[order.customer]
return groups
```

**Code, with a test and its verified output.**

```js
function groupOrdersByCustomer(orders) {
  const groups = {};
  for (const order of orders) {
    if (!Object.hasOwn(groups, order.customer)) {
      groups[order.customer] = [];
    }
    groups[order.customer].push(order.id);
  }
  return groups;
}

const orders = [
  { id: 1, customer: 'Ana' },
  { id: 2, customer: 'Ben' },
  { id: 3, customer: 'Ana' },
];
console.log(groupOrdersByCustomer(orders));
console.log(groupOrdersByCustomer([]));
```

```output
{ Ana: [ 1, 3 ], Ben: [ 2 ] }
{}
```

**Why it works, by trace.** Order 1 creates `Ana: [1]`. Order 2 creates `Ben: [2]`. Order 3 finds `Ana` already there and adds to its list, giving `[1, 3]`. With no orders the loop never runs and the empty table comes back. Time O(n) for `n` orders, extra space O(n) for the lists.

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice.** Say what goes in and what comes out, and check the `Example` block.
3. **Try before you peek.** Open the hints one at a time. Hint 3 gives the idea, never the finished code.
4. **Draw the table.** Use two columns (key, value) and update them step by step. A drawing catches most mistakes before you run anything.
5. **Write your code in a separate file** (for example `problem-07.js`), call your function on the examples, and compare. Tick the practice status boxes.
6. **Only then read the solution.** Compare approaches and read the complexity notes. From Problem 31 on, try the slow idea (scan the list) first, then the table.

Difficulty bands: problems 1-20 are **Beginner** (1-10 use one idea directly, 11-20 are variations and small reasoning steps), 21-30 are **Basic**, 31-40 are **Intermediate** (less obvious approaches and a first optimization), and 41-50 are **Medium** (small applications). Examples write results as arrays and objects, and `null` means "nothing found".

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Weekday Name From Number | Beginner | Translating a number code with a default |
| 2 | Report Card Points | Beginner | Looking up inside a loop and adding up |
| 3 | Is the Key There | Beginner | Key existence with `Object.hasOwn` |
| 4 | Read With a Fallback | Beginner | A fallback that does not hide stored zeros |
| 5 | Add or Update an Entry | Beginner | Telling a new key from an existing key |
| 6 | Remove and Report | Beginner | Deleting an entry and returning what it held |
| 7 | Items Not on the Menu | Beginner | Checking many keys against one table |
| 8 | Build a Phone Book | Beginner | Turning an array of records into a table |
| 9 | Translate a Sentence | Beginner | A word dictionary with unknown words kept |
| 10 | Find the Key for a Value | Beginner | Lookup in the other direction is a scan |
| 11 | Fix the Object Keys | Beginner | Debugging records used as keys |
| 12 | Own, Inherited or Missing | Beginner | Telling the three cases apart with `in` and `Object.hasOwn` |
| 13 | Pairs to Table | Beginner | Building from pairs, last write wins, string keys |
| 14 | Sorted Entries | Beginner | Entries as an array, sorted by key |
| 15 | Key Order Surprise | Beginner | Predicting the order of whole-number keys |
| 16 | Nested Lookup With a Default | Beginner | A table of tables with two safe steps |
| 17 | Index Records by Id | Beginner | Indexing an array by one field |
| 18 | Invert a Mapping | Beginner | Swapping keys and values |
| 19 | Group Words by First Letter | Beginner | Grouping with a list per key |
| 20 | Pick Some Keys | Beginner | Copying only the keys that exist |
| 21 | Group Words by Length | Basic | Grouping by a computed, numeric key |
| 22 | Keep the First Record per Id | Basic | First write wins by checking before writing |
| 23 | Invert With Collisions | Basic | Inverting into lists when values repeat |
| 24 | Names by Department, Sorted | Basic | Grouping, then sorting inside each group |
| 25 | Spending by Category | Basic | Totals per key, with awkward key names |
| 26 | Filter an Object by Value | Basic | An entries pipeline back into an object |
| 27 | Case-Insensitive Glossary | Basic | Normalizing keys when storing and reading |
| 28 | A Dictionary That Accepts Any Word | Basic | A null-prototype table for outside keys |
| 29 | Settings Fallback Chain | Basic | Trying several tables in order |
| 30 | Dispatch Table Calculator | Basic | Functions as values replacing an if-chain |
| 31 | Join Orders to Customers | Intermediate | Scan versus index on two arrays |
| 32 | Compare the Work | Intermediate | Counting operations for scan versus table |
| 33 | Build a Word Index | Intermediate | A table from word to the documents holding it |
| 34 | Two-Level Grouping | Intermediate | A table of tables built in one pass |
| 35 | Is the Mapping One-to-One | Intermediate | Spotting repeated values by inverting |
| 36 | Follow the Alias Chain | Intermediate | Following keys until a stop or a loop |
| 37 | Walk a Nested Table by Path | Intermediate | Reading deep values safely along a path |
| 38 | Set a Nested Path | Intermediate | Creating the missing levels while writing |
| 39 | Diff Two Tables | Intermediate | Comparing tables key by key |
| 40 | Rank Players by Score | Intermediate | Sorting entries by value, then by key |
| 41 | Roman Numeral to Integer | Medium | A value table plus a look-ahead rule |
| 42 | Integer to Roman | Medium | When order matters, use an array of pairs |
| 43 | Morse Decoder | Medium | Inverting an encoding table to decode |
| 44 | Sparse Vector Dot Product | Medium | Tables keyed by position, probing the other table |
| 45 | Remember Answers in a Table | Medium | A table of answers that saves repeated work |
| 46 | Rebuild the Itinerary | Medium | Finding the start, then following the table |
| 47 | Org Chart Sizes | Medium | Inverting a manager table, then counting a team |
| 48 | Flatten a Nested Table | Medium | Recursion over entries with dotted keys |
| 49 | Unflatten Dotted Keys | Medium | Rebuilding nested tables from key paths |
| 50 | Revenue Report by Category | Medium | Index, join, group and sort in one pipeline |

## Problems

### Problem 01: Weekday Name From Number

- **Difficulty:** Beginner
- **Concepts:** lookup table, number keys, default for a missing key
- **Problem description:** A calendar stores each weekday as a number: 1 for Monday up to 7 for Sunday. Write `dayName(dayNumber)` that returns the name of the weekday. Use a lookup table instead of a chain of `if` statements. Any number outside 1 to 7 (including 0 and 3.5) gives `'unknown'`.
- **Input:** `dayNumber`, a number.
- **Output:** A string: the weekday name, or `'unknown'`.
- **Constraints:** `dayNumber` is always a number, never text. The table must hold the seven names.
- **Example:**

  ```text
  Input:  dayName(1)
  Output: 'Monday'
  Input:  dayName(7)
  Output: 'Sunday'
  Input:  dayName(9)
  Output: 'unknown'
  Input:  dayName(0)
  Output: 'unknown'
  ```

- **Explanation:** The table pairs each number with a name, so `dayName(1)` reads the entry for key `1` and finds `'Monday'`. Neither 9 nor 0 has an entry, so the read gives `undefined` and the function answers `'unknown'` instead.
- **Hints:**
  - **Hint 1:** Think of two columns: the day number on the left, the name on the right. What kind of JavaScript value has labelled lines like that?
  - **Hint 2:** An object literal may use numbers as keys, as in `{ 1: 'Monday' }`. The key is stored as the text `'1'`, and `table[3]` still finds it, because the 3 inside the brackets is turned into text too.
  - **Hint 3:** Build the table once, outside the function. Return `table[dayNumber]` when it exists. A missing key reads as `undefined`, and `??` replaces `undefined` with a fallback.
- **Starter code:**

  ```js
  function dayName(dayNumber) {
    // TODO: build a table from 1-7 to weekday names, then look dayNumber up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Report Card Points

- **Difficulty:** Beginner
- **Concepts:** lookup inside a loop, accumulator, unknown keys
- **Problem description:** A school converts letter grades to points: `A` is 4, `B` is 3, `C` is 2, `D` is 1 and `F` is 0. Write `reportCardPoints(grades)` that adds up the points for an array of letter grades. A letter that is not in the table (for example `'X'`, meaning "excused") adds nothing.
- **Input:** `grades`, an array of one-letter uppercase strings.
- **Output:** A number: the total points.
- **Constraints:** `0 <= grades.length <= 1000`. Keep the grade-to-points facts in a table, not in an `if` chain.
- **Example:**

  ```text
  Input:  reportCardPoints(['A', 'B', 'C'])
  Output: 9
  Input:  reportCardPoints(['F', 'X', 'A'])
  Output: 4
  Input:  reportCardPoints([])
  Output: 0
  ```

- **Explanation:** In the first example 4 + 3 + 2 = 9. In the second, `F` adds 0, `X` has no entry so it adds nothing, and `A` adds 4. An empty list adds up to 0.
- **Hints:**
  - **Hint 1:** You need a running total (an accumulator, as in the counters topic) and one lookup per grade.
  - **Hint 2:** Check that the grade is a key of the table before you add its value. Adding `undefined` to a number gives `NaN`.
  - **Hint 3:** `total = 0`. For each grade: if the table itself has that key, add `table[grade]`. Return `total`.
- **Starter code:**

  ```js
  function reportCardPoints(grades) {
    // TODO: look up each grade in a points table and add the points up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Is the Key There

- **Difficulty:** Beginner
- **Concepts:** `Object.hasOwn`, a key versus its value
- **Problem description:** Write `hasKey(table, key)` that returns `true` when the table itself has an entry with that key, and `false` otherwise. The stored value does not matter: an entry holding `0`, `''`, `false` or `undefined` still counts as present. A name that the table only inherits, such as `'toString'`, counts as absent.
- **Input:** `table`, a plain object; `key`, a string.
- **Output:** A boolean.
- **Constraints:** Do not decide by looking at the value (no `table[key]` in your test). Do not use `in`.
- **Example:**

  ```text
  Input:  hasKey({ a: 1 }, 'a')
  Output: true
  Input:  hasKey({ a: 1 }, 'b')
  Output: false
  Input:  hasKey({ zero: 0, none: undefined }, 'none')
  Output: true
  Input:  hasKey({}, 'toString')
  Output: false
  ```

- **Explanation:** `'a'` was written on the table, `'b'` was not. The key `none` is there even though its value is `undefined`. `toString` is not written on an empty table, it is only borrowed from the master object.
- **Hints:**
  - **Hint 1:** The question is about the key, not the value. Which values would fool a test that looks at the value?
  - **Hint 2:** There is a built-in that asks "did this very object get this key?". Its name starts with `Object.has`.
  - **Hint 3:** Pass the table and the key to that built-in and return its answer. Then try your function on a table holding `0`, on one holding `undefined`, and on `'toString'`.
- **Starter code:**

  ```js
  function hasKey(table, key) {
    // TODO: return true only when the table itself has this key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Read With a Fallback

- **Difficulty:** Beginner
- **Concepts:** fallback values, `||` versus `??` versus `Object.hasOwn`
- **Problem description:** Write `readOr(table, key, fallback)` that returns the value stored under `key` when the table itself has that key, and `fallback` when it does not. A stored `0`, `''`, `false` or `null` is a real answer and must come back unchanged. Inherited names such as `'toString'` count as missing.
- **Input:** `table`, a plain object; `key`, a string; `fallback`, any value.
- **Output:** The stored value, or `fallback`.
- **Constraints:** Do not use `||` or `??` to pick the answer. (Both replace some stored values, and neither notices inherited names.)
- **Example:**

  ```text
  Input:  readOr({ qty: 0 }, 'qty', 5)
  Output: 0
  Input:  readOr({}, 'qty', 5)
  Output: 5
  Input:  readOr({ name: '' }, 'name', 'anonymous')
  Output: ''
  Input:  readOr({}, 'toString', 'none')
  Output: 'none'
  ```

- **Explanation:** In the first example the quantity really is 0, so 0 is returned and the fallback is ignored. The last example has no own `toString`, so the fallback wins.
- **Hints:**
  - **Hint 1:** Which stored values does `table[key] || fallback` wrongly replace? Which does `??` wrongly replace?
  - **Hint 2:** Decide first whether the key exists, using the tool from Problem 3. Only then read the value.
  - **Hint 3:** If the table itself has the key, return `table[key]`. Otherwise return `fallback`.
- **Starter code:**

  ```js
  function readOr(table, key, fallback) {
    // TODO: return the stored value when the key exists, otherwise the fallback
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Add or Update an Entry

- **Difficulty:** Beginner
- **Concepts:** adding versus replacing, in-place change, checking before writing
- **Problem description:** Write `setEntry(table, key, value)` that stores `value` under `key` by changing the table itself. It returns the text `'added'` when the key was not in the table before, and `'updated'` when the key already had a value that was replaced. A caller can use the answer to show "created" or "saved" messages.
- **Input:** `table`, a plain object (changed in place); `key`, a string that is never `'__proto__'`; `value`, any value.
- **Output:** The string `'added'` or `'updated'`.
- **Constraints:** Decide "added or updated" **before** you write, because after the write the key always exists.
- **Example:**

  ```text
  Input:  table = {}, setEntry(table, 'a', 1)
  Output: 'added'    (table is now { a: 1 })
  Input:  setEntry(table, 'a', 2)
  Output: 'updated'  (table is now { a: 2 })
  Input:  setEntry(table, 'toString', 5)
  Output: 'added'    (an own entry now hides the inherited one)
  ```

- **Explanation:** The first call finds no `a`, so it adds. The second finds `a` and replaces its value. Even though `toString` can be read from any plain object, it is not an own key until written, so it counts as new.
- **Hints:**
  - **Hint 1:** Assignment `table[key] = value` does both jobs, so it cannot tell you which one it did. Something must be checked first.
  - **Hint 2:** Store the answer to "does the table itself have this key?" in a variable before you assign.
  - **Hint 3:** `const existed = Object.hasOwn(table, key);`, then `table[key] = value;`, then return `'updated'` or `'added'` depending on `existed`.
- **Starter code:**

  ```js
  function setEntry(table, key, value) {
    // TODO: remember whether the key existed, write the value, report which case it was
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Remove and Report

- **Difficulty:** Beginner
- **Concepts:** `delete`, in-place change, returning what was removed
- **Problem description:** A shopping cart is a table from item name to quantity. Write `removeEntry(table, key)` that deletes the entry for `key` from the table itself and returns the value it held, so the caller can say "removed 2 tea". If the table itself has no such key, change nothing and return `undefined`. Inherited names such as `'toString'` count as "no such key", so the inherited function must never be returned.
- **Input:** `table`, a plain object (changed in place); `key`, a string.
- **Output:** The removed value, or `undefined`.
- **Constraints:** Stored values are never `undefined`, so an `undefined` answer can only mean "nothing was removed".
- **Example:**

  ```text
  Input:  table = { tea: 2, cake: 1 }, removeEntry(table, 'tea')
  Output: 2           (table is now { cake: 1 })
  Input:  removeEntry(table, 'tea')
  Output: undefined   (table is unchanged)
  Input:  removeEntry(table, 'toString')
  Output: undefined
  ```

- **Explanation:** The first call finds `tea`, remembers its value 2, deletes the entry and returns 2. The second call finds nothing. The third must not return the inherited function: `toString` is not written on the cart.
- **Hints:**
  - **Hint 1:** Once an entry is deleted its value is gone. When must you read the value?
  - **Hint 2:** First ask whether the table itself has the key. If not, leave at once.
  - **Hint 3:** If the key exists, copy `table[key]` into a variable, then `delete table[key]`, then return the variable.
- **Starter code:**

  ```js
  function removeEntry(table, key) {
    // TODO: delete the entry and return the value it held, or undefined if there was none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Items Not on the Menu

- **Difficulty:** Beginner
- **Concepts:** many keys against one table, building a result array
- **Problem description:** A café menu is a table from item name to price. A customer's order is an array of item names. Write `itemsMissingFromMenu(menu, order)` that returns an array of the ordered items that are **not** on the menu, in the order they were ordered, repeated each time they appear.
- **Input:** `menu`, a plain object from item name to price; `order`, an array of strings.
- **Output:** An array of strings.
- **Constraints:** `0 <= order.length <= 1000`. Item names are arbitrary words, so an order may even contain `'constructor'`. A menu price of `0` (a free item) still counts as being on the menu.
- **Example:**

  ```text
  Input:  itemsMissingFromMenu({ tea: 3, cake: 5 }, ['tea', 'pie', 'cake', 'pie'])
  Output: ['pie', 'pie']
  Input:  itemsMissingFromMenu({ water: 0 }, ['water'])
  Output: []
  Input:  itemsMissingFromMenu({ tea: 3 }, ['toString', 'tea'])
  Output: ['toString']
  ```

- **Explanation:** `pie` is not on the menu, and it is ordered twice, so it appears twice. `water` costs 0 but is listed. `toString` is not written on the menu, so it is missing even though a plain object can answer to that name.
- **Hints:**
  - **Hint 1:** Walk the order one item at a time. For each item you need a yes/no answer about the menu.
  - **Hint 2:** Which of the existence tests handles a price of 0 and the name `'toString'` correctly?
  - **Hint 3:** Start with an empty result array. For each item, if the menu does **not** itself have the key, `push` the item. Return the array.
- **Starter code:**

  ```js
  function itemsMissingFromMenu(menu, order) {
    // TODO: collect the ordered items whose names are not keys of the menu
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Build a Phone Book

- **Difficulty:** Beginner
- **Concepts:** turning an array of records into a table, last write wins
- **Problem description:** Contacts arrive as an array of `{ name, phone }` records. Finding a number by scanning the array is slow when you do it often. Write `buildPhoneBook(contacts)` that returns a new table from each name to its phone number. If a name appears more than once, the **later** record wins.
- **Input:** `contacts`, an array of objects with a string `name` and a string `phone`.
- **Output:** An object from name to phone.
- **Constraints:** `0 <= contacts.length <= 1000`. Names are ordinary words (never `'__proto__'`).
- **Example:**

  ```text
  Input:  buildPhoneBook([{ name: 'Ana', phone: '555-1' }, { name: 'Ben', phone: '555-2' }])
  Output: { Ana: '555-1', Ben: '555-2' }
  Input:  buildPhoneBook([{ name: 'Ana', phone: '555-1' }, { name: 'Ana', phone: '555-9' }])
  Output: { Ana: '555-9' }
  Input:  buildPhoneBook([])
  Output: {}
  ```

- **Explanation:** Each record becomes one entry. In the second example both records use the key `Ana`, and the second write replaces the first value.
- **Hints:**
  - **Hint 1:** Which part of each record is what you will search by, and which part is the answer?
  - **Hint 2:** Start with an empty object and write one entry per record with `book[key] = value`.
  - **Hint 3:** `for (const contact of contacts) { book[contact.name] = contact.phone; }`, then return `book`. No special code is needed for duplicates, because writing a key twice replaces the value.
- **Starter code:**

  ```js
  function buildPhoneBook(contacts) {
    // TODO: return a table from each contact's name to the contact's phone
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Translate a Sentence

- **Difficulty:** Beginner
- **Concepts:** a dictionary, `split` and `join`, unknown words kept
- **Problem description:** Write `translateSentence(sentence, dictionary)` that replaces every word of `sentence` with its translation from `dictionary`. A word the dictionary does not contain stays as it is. This includes words that a plain object would answer to by accident, such as `'constructor'`.
- **Input:** `sentence`, a string of lowercase words separated by single spaces (it may be empty); `dictionary`, a plain object from word to translation.
- **Output:** The translated sentence, a string.
- **Constraints:** No punctuation and no double spaces. Return `''` for an empty sentence.
- **Example:**

  ```text
  Input:  translateSentence('good morning world', { good: 'bon', morning: 'matin' })
  Output: 'bon matin world'
  Input:  translateSentence('', {})
  Output: ''
  Input:  translateSentence('constructor tea', { tea: 'the' })
  Output: 'constructor the'
  ```

- **Explanation:** `good` and `morning` are in the dictionary and are replaced. `world` is not, so it stays. In the last example `constructor` is not a key the dictionary owns, so it is left alone.
- **Hints:**
  - **Hint 1:** Break the sentence into words, handle each word, then glue the words back together.
  - **Hint 2:** `sentence.split(' ')` gives an array of words and `words.join(' ')` joins them. For each word decide: translation or the word itself?
  - **Hint 3:** Make an empty result array. For each word, push `dictionary[word]` if the dictionary itself has the key, else push the word. Return the joined result.
- **Starter code:**

  ```js
  function translateSentence(sentence, dictionary) {
    // TODO: split into words, translate the known ones, join back with spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Find the Key for a Value

- **Difficulty:** Beginner
- **Concepts:** lookup in the "wrong" direction, scanning entries, early return
- **Problem description:** A table maps each student's id to a room number. Asking "who is in room 4?" goes the other way: the room is the value and the id is the key. A table is fast only in the key direction, so this question needs a scan. Write `keyForValue(table, wanted)` that returns the first key (in the order `Object.keys` lists them) whose value is strictly equal (`===`) to `wanted`, or `null` if no entry has that value.
- **Input:** `table`, a plain object; `wanted`, any value.
- **Output:** A string key, or `null`.
- **Constraints:** Return as soon as you find a match. Compare with `===`, so the number `2` and the text `'2'` are different values.
- **Example:**

  ```text
  Input:  keyForValue({ a: 1, b: 2, c: 2 }, 2)
  Output: 'b'
  Input:  keyForValue({ a: 1 }, 5)
  Output: null
  Input:  keyForValue({}, 1)
  Output: null
  Input:  keyForValue({ z: 'x', 5: 'x' }, 'x')
  Output: '5'
  ```

- **Explanation:** Two entries hold 2, and `b` comes first. In the last example the whole-number key `5` is listed before `z` (key order, lesson section C6), so `'5'` is the first match.
- **Hints:**
  - **Hint 1:** A table answers "key to value" in one step. What can you do for "value to key" with the tools you have?
  - **Hint 2:** `Object.entries(table)` gives `[key, value]` pairs you can loop over with `for...of`.
  - **Hint 3:** For each pair, if the value `=== wanted`, return the key at once. After the loop return `null`.
- **Starter code:**

  ```js
  function keyForValue(table, wanted) {
    // TODO: scan the entries and return the first key whose value matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Object Keys

- **Difficulty:** Beginner
- **Concepts:** keys become strings, debugging, records as keys
- **Problem description:** A teacher wrote `buildMarkTable` to store each student's mark in a table. Each student is a record such as `{ id: 'a1', name: 'Ana' }`, and `marks[i]` belongs to `students[i]`. The table should be keyed by the student's `id`. With two students the function returns a table with only **one** entry. Find the bug and fix the line marked `TODO`.
- **Input:** `students`, an array of `{ id, name }` records with distinct string ids; `marks`, an array of numbers with the same length.
- **Output:** An object from student id to mark.
- **Constraints:** Both arrays have the same length, `0 <= length <= 1000`. Keep the index loop; fix only what is wrong.
- **Example:**

  ```text
  Input:  buildMarkTable([{ id: 'a1', name: 'Ana' }, { id: 'b2', name: 'Ben' }], [90, 75])
  Output: { a1: 90, b2: 75 }
  Buggy output was: { '[object Object]': 75 }
  Input:  buildMarkTable([], [])
  Output: {}
  ```

- **Explanation:** A key is always turned into text. A record turns into the text `'[object Object]'`, the same text for every record, so the second write replaced the first. The id is a string that is different for every student.
- **Hints:**
  - **Hint 1:** Print `Object.keys(table)` after the loop. What do you see instead of the ids?
  - **Hint 2:** Whatever you put inside the brackets becomes text. Which part of a student record is already a good piece of text to search by?
  - **Hint 3:** Use `students[i].id` inside the brackets instead of `students[i]`.
- **Starter code:**

  ```js
  function buildMarkTable(students, marks) {
    const table = {};
    for (let i = 0; i < students.length; i += 1) {
      table[students[i]] = marks[i]; // TODO: this line is wrong, fix it
    }
    return table;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Own, Inherited or Missing

- **Difficulty:** Beginner
- **Concepts:** `Object.hasOwn`, `in`, inherited keys, predicting before coding
- **Problem description:** A key can relate to a table in three ways. It can be **own** (written on the table itself), **inherited** (not written there, but a plain object answers to the name anyway, as with `'toString'`), or **missing** (nobody answers to it). Write `classifyKey(table, key)` that returns the text `'own'`, `'inherited'` or `'missing'`. First predict, without running anything, the three answers for the table `{ tea: 3 }` and the keys `'tea'`, `'constructor'` and `'milk'`.
- **Input:** `table`, an object (it may have been made with `Object.create(null)`); `key`, a string.
- **Output:** The string `'own'`, `'inherited'` or `'missing'`.
- **Constraints:** Use `Object.hasOwn` and the `in` operator, and think about which question to ask first.
- **Example:**

  ```text
  Input:  classifyKey({ tea: 3 }, 'tea')
  Output: 'own'
  Input:  classifyKey({ tea: 3 }, 'constructor')
  Output: 'inherited'
  Input:  classifyKey({ tea: 3 }, 'milk')
  Output: 'missing'
  Input:  classifyKey(Object.create(null), 'constructor')
  Output: 'missing'
  ```

- **Explanation:** `tea` was written on the table. `constructor` was not, yet `'constructor' in table` is `true` because of the master object. `milk` is neither. A table made with `Object.create(null)` has no master object, so even `constructor` is missing.
- **Hints:**
  - **Hint 1:** `in` says yes to both own and inherited keys. `Object.hasOwn` says yes only to own keys. What does the first answer plus the second answer tell you?
  - **Hint 2:** If a key is own, you are done. Only if it is not own does `in` become useful.
  - **Hint 3:** If the table itself has the key, return `'own'`. Otherwise, if `key in table` is true, return `'inherited'`. Otherwise return `'missing'`.
- **Starter code:**

  ```js
  function classifyKey(table, key) {
    // TODO: return 'own', 'inherited' or 'missing'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Pairs to Table

- **Difficulty:** Beginner
- **Concepts:** building from pairs, destructuring in a loop, keys are strings
- **Problem description:** Data often arrives as a list of `[key, value]` pairs, for example rows read from a file. Write `tableFromPairs(pairs)` that returns an object holding those entries. When a key appears twice, the later pair wins. Build it with a loop. Do not use `Object.fromEntries`, because the point is to see what it does for you.
- **Input:** `pairs`, an array of two-item arrays `[key, value]`. A key may be a string or a number.
- **Output:** A plain object.
- **Constraints:** `0 <= pairs.length <= 1000`. Keys are never `'__proto__'`.
- **Example:**

  ```text
  Input:  tableFromPairs([['a', 1], ['b', 2]])
  Output: { a: 1, b: 2 }
  Input:  tableFromPairs([['x', 1], ['x', 2]])
  Output: { x: 2 }
  Input:  tableFromPairs([[1, 'one'], ['1', 'uno']])
  Output: { '1': 'uno' }
  Input:  tableFromPairs([])
  Output: {}
  ```

- **Explanation:** In the second example the key `x` is written twice and the last value stays. In the third, the number `1` and the text `'1'` are the same key, so one entry remains.
- **Hints:**
  - **Hint 1:** Each pair has two slots: slot 0 is the key and slot 1 is the value.
  - **Hint 2:** `for (const [key, value] of pairs)` unpacks both slots into two variables at once.
  - **Hint 3:** Start with `{}`, and for each pair write `table[key] = value`. Return the table.
- **Starter code:**

  ```js
  function tableFromPairs(pairs) {
    // TODO: write one entry per pair, later pairs replacing earlier ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Sorted Entries

- **Difficulty:** Beginner
- **Concepts:** `Object.entries`, sorting an array of pairs
- **Problem description:** An object cannot be sorted, but an array of its entries can. Write `entriesSortedByKey(table)` that returns the table's `[key, value]` pairs as an array, sorted alphabetically by key. The table itself must not change. This is how you print a report in alphabetical order.
- **Input:** `table`, a plain object whose keys are lowercase words.
- **Output:** An array of `[key, value]` pairs.
- **Constraints:** Use `localeCompare` to compare two keys. Values can be anything.
- **Example:**

  ```text
  Input:  entriesSortedByKey({ pear: 3, apple: 5, fig: 1 })
  Output: [['apple', 5], ['fig', 1], ['pear', 3]]
  Input:  entriesSortedByKey({ b: 1, a: 2 })
  Output: [['a', 2], ['b', 1]]
  Input:  entriesSortedByKey({})
  Output: []
  ```

- **Explanation:** `Object.entries` lists the pairs in insertion order (`pear`, `apple`, `fig`). Sorting puts them in alphabetical order by key, so `apple` comes first.
- **Hints:**
  - **Hint 1:** Turn the table into an array first. Which built-in gives pairs?
  - **Hint 2:** A comparator for pairs receives two pairs. The key is the item at index 0 of each.
  - **Hint 3:** Sort the array of entries with a comparator that compares the key parts (index 0 of each pair) using `localeCompare`. The array from `Object.entries` is brand new, so sorting it does not touch the table.
- **Starter code:**

  ```js
  function entriesSortedByKey(table) {
    // TODO: get the entries and sort them by key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Key Order Surprise

- **Difficulty:** Beginner
- **Concepts:** key order, whole-number keys, predicting before coding
- **Problem description:** Objects list their keys in a surprising order: keys that look like whole numbers come first in ascending order, and all other keys follow in the order they were added. Write `orderText(table)` that returns the entries as text, `'key=value'` pieces joined by `', '`, **in the order JavaScript lists them**. Do not sort anything yourself. Predict the answer for `{ b: 1, 2: 'x', a: 2, 1: 'y' }` before you run your code.
- **Input:** `table`, a plain object.
- **Output:** A string, `''` for an empty table.
- **Constraints:** Use the order `Object.entries` gives. Do not sort and do not reorder.
- **Example:**

  ```text
  Input:  orderText({ b: 1, 2: 'x', a: 2, 1: 'y' })
  Output: '1=y, 2=x, b=1, a=2'
  Input:  orderText({ z: 1, 10: 'a', 9: 'b' })
  Output: '9=b, 10=a, z=1'
  Input:  orderText({})
  Output: ''
  ```

- **Explanation:** The whole-number keys `1` and `2` jump to the front in ascending order, even though `b` was written first. In the second example `9` comes before `10` because the order is numeric, not alphabetical. After them, `z` follows.
- **Hints:**
  - **Hint 1:** You do not have to work out the order yourself. The engine already gives it to you.
  - **Hint 2:** `Object.entries(table)` is an array of pairs. `map` can turn each pair into a piece of text.
  - **Hint 3:** Map each pair to the text `key + '=' + value`, then join the pieces with `', '`. An empty array joins into the empty string.
- **Starter code:**

  ```js
  function orderText(table) {
    // TODO: turn each entry into 'key=value' and join the pieces with ', '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Nested Lookup With a Default

- **Difficulty:** Beginner
- **Concepts:** table of tables, two safe steps, `null` for "not found"
- **Problem description:** A price catalog is a table of tables: the outer key is a store name, and its value is a table from item name to price. Write `priceAtStore(catalog, store, item)` that returns the price of the item in that store, or `null` when the store is unknown or the store does not sell the item. A price of `0` is a real price and must be returned as `0`.
- **Input:** `catalog`, an object of objects such as `{ Lyon: { tea: 3 }, Paris: { tea: 4, cake: 6 } }`; `store` and `item`, strings.
- **Output:** A number, or `null`.
- **Constraints:** Both levels must be checked: asking for an item of a missing store must not crash. Names such as `'toString'` are not stores and not items.
- **Example:**

  ```text
  Input:  priceAtStore({ Lyon: { tea: 3, cake: 6 }, Paris: { tea: 4 } }, 'Lyon', 'cake')
  Output: 6
  Input:  priceAtStore({ Lyon: { tea: 3 }, Paris: { tea: 4 } }, 'Paris', 'cake')
  Output: null
  Input:  priceAtStore({ Lyon: { tea: 3 } }, 'Nice', 'tea')
  Output: null
  Input:  priceAtStore({ Lyon: { tea: 3 } }, 'toString', 'tea')
  Output: null
  ```

- **Explanation:** The first call finds the Lyon table, then the cake entry. In the second, Paris exists but sells no cake. In the third the store is unknown, so there is no inner table to ask. In the fourth, `toString` is inherited, not a store.
- **Hints:**
  - **Hint 1:** There are two questions, one after the other: does this store exist, and does that store's table have this item?
  - **Hint 2:** Ask the first question with `Object.hasOwn(catalog, store)` and stop with `null` if the answer is no. Only then take `catalog[store]` out.
  - **Hint 3:** Put the inner table in a variable, ask `Object.hasOwn(inner, item)` the same way, and return `inner[item]` when it is there.
- **Starter code:**

  ```js
  function priceAtStore(catalog, store, item) {
    // TODO: check the store, then check the item, then return the price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Index Records by Id

- **Difficulty:** Beginner
- **Concepts:** indexing an array by one field, references to the same record
- **Problem description:** User records come in an array. Finding a user by id means scanning the array each time. Write `indexById(records)` that returns a table from each record's `id` to the **record itself**, so that `index['u2']` finds the user in one step. The table must hold the same record objects as the array, not copies.
- **Input:** `records`, an array of objects that each have a string `id` and other fields. Ids are distinct.
- **Output:** An object from id to record.
- **Constraints:** `0 <= records.length <= 1000`. Do not copy the records.
- **Example:**

  ```text
  Input:  indexById([{ id: 'u1', name: 'Ana' }, { id: 'u2', name: 'Ben' }])
  Output: { u1: { id: 'u1', name: 'Ana' }, u2: { id: 'u2', name: 'Ben' } }
  Input:  indexById([{ id: 'u2', name: 'Ben' }])['u2'].name
  Output: 'Ben'
  Input:  indexById([])
  Output: {}
  ```

- **Explanation:** Each record is stored under its own id. The inner objects are the very same objects that were in the array, so a change made through the table is also visible in the array.
- **Hints:**
  - **Hint 1:** What do you search by (the key), and what do you want back (the value)?
  - **Hint 2:** The value is the whole record, so write the record itself, not a field of it.
  - **Hint 3:** Create `{}`. For each record, `index[record.id] = record`. Return the table.
- **Starter code:**

  ```js
  function indexById(records) {
    // TODO: return a table from each record's id to the record itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Invert a Mapping

- **Difficulty:** Beginner
- **Concepts:** inverting a table, keys and values swap roles
- **Problem description:** Problem 10 had to scan to go from a value back to its key. Build the reverse table once instead. Write `invertMapping(table)` that returns a new table in which every value of the original is a key and every key of the original is the value. You may rely on all values being different from each other, so nothing is lost.
- **Input:** `table`, a plain object whose values are distinct strings.
- **Output:** A new object (the input is not changed).
- **Constraints:** The values are distinct, so no two entries clash after the swap.
- **Example:**

  ```text
  Input:  invertMapping({ FR: 'France', DE: 'Germany' })
  Output: { France: 'FR', Germany: 'DE' }
  Input:  invertMapping({})
  Output: {}
  Input:  invertMapping(invertMapping({ a: 'x', b: 'y' }))
  Output: { a: 'x', b: 'y' }
  ```

- **Explanation:** Each entry `code: country` becomes `country: code`. Inverting twice puts every entry back, as the third example shows.
- **Hints:**
  - **Hint 1:** Look at one entry on paper and write it again with the two sides exchanged.
  - **Hint 2:** `for (const [key, value] of Object.entries(table))` gives you both sides of every entry.
  - **Hint 3:** For each pair, write the new entry with the old value as the key and the old key as the value.
- **Starter code:**

  ```js
  function invertMapping(table) {
    // TODO: build and return a table with every key and value swapped
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Group Words by First Letter

- **Difficulty:** Beginner
- **Concepts:** grouping, create the list before pushing
- **Problem description:** A dictionary app wants words grouped by their first letter. Write `groupByFirstLetter(words)` that returns a table in which each key is a first letter and each value is the array of words that start with it, in the order the words appear in the input.
- **Input:** `words`, an array of non-empty lowercase words.
- **Output:** An object from a letter to an array of words.
- **Constraints:** `0 <= words.length <= 1000`. Letters that no word starts with must not appear as keys.
- **Example:**

  ```text
  Input:  groupByFirstLetter(['kiwi', 'lime', 'kale', 'lemon'])
  Output: { k: ['kiwi', 'kale'], l: ['lime', 'lemon'] }
  Input:  groupByFirstLetter(['plum'])
  Output: { p: ['plum'] }
  Input:  groupByFirstLetter([])
  Output: {}
  ```

- **Explanation:** `kiwi` and `kale` share the key `k` and keep their input order. `lime` and `lemon` share `l`. No other letters appear, so no other keys exist.
- **Hints:**
  - **Hint 1:** Each key has a **list** as its value. What must exist before you can add a word to a list?
  - **Hint 2:** The first time a letter appears you must create its empty list. Later times the list is already there.
  - **Hint 3:** For each word, take `word[0]`. If the table does not yet have that key, set it to `[]`. Then `push` the word onto that list.
- **Starter code:**

  ```js
  function groupByFirstLetter(words) {
    // TODO: create each group's list on first sight, then add the word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Pick Some Keys

- **Difficulty:** Beginner
- **Concepts:** building a smaller table, skipping missing keys
- **Problem description:** An API returns a big record, but a screen needs only a few fields. Write `pickKeys(table, keys)` that returns a **new** table holding only the entries for the requested keys. A requested key that the table does not itself have is skipped (no entry, not even `undefined`). The original table stays unchanged.
- **Input:** `table`, a plain object; `keys`, an array of strings.
- **Output:** A new object whose entries follow the order of `keys`.
- **Constraints:** Inherited names such as `'toString'` are not entries of the table and must be skipped. A stored value such as `0` must be kept.
- **Example:**

  ```text
  Input:  pickKeys({ a: 1, b: 2, c: 3 }, ['a', 'c', 'z'])
  Output: { a: 1, c: 3 }
  Input:  pickKeys({ a: 1 }, ['toString'])
  Output: {}
  Input:  pickKeys({ n: 0 }, ['n'])
  Output: { n: 0 }
  Input:  pickKeys({ a: 1 }, [])
  Output: {}
  ```

- **Explanation:** `z` is not in the table, so it is skipped. `toString` is only inherited, so it is skipped too. The value 0 is a real value and is copied.
- **Hints:**
  - **Hint 1:** Loop over the **requested** keys, not over the table.
  - **Hint 2:** For each requested key, ask whether the table itself has it.
  - **Hint 3:** Start with `{}`. If the table has the key, copy the entry into the new table. Return the new table.
- **Starter code:**

  ```js
  function pickKeys(table, keys) {
    // TODO: copy only the requested entries that the table really has
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Group Words by Length

- **Difficulty:** Basic
- **Concepts:** grouping by a computed key, number keys become strings
- **Problem description:** A word-game helper wants all words of the same length together. Write `groupByLength(words)` that returns a table in which each key is a word length and each value is the array of words with that length, in input order. The key is **computed** from the word instead of being a field you read.
- **Input:** `words`, an array of strings (a word may be the empty string).
- **Output:** An object from length to an array of words.
- **Constraints:** `0 <= words.length <= 1000`. Lengths that no word has must not appear as keys.
- **Example:**

  ```text
  Input:  groupByLength(['cat', 'apple', 'dog', 'plum'])
  Output: { 3: ['cat', 'dog'], 4: ['plum'], 5: ['apple'] }
  Input:  groupByLength(['', 'a'])
  Output: { 0: [''], 1: ['a'] }
  Input:  groupByLength([])
  Output: {}
  ```

- **Explanation:** `cat` and `dog` both have length 3. The keys are the numbers 3, 4 and 5, stored as the texts `'3'`, `'4'` and `'5'`. Because they are whole-number keys they are listed in ascending order, even though `apple` (length 5) came before `plum` (length 4) in the input.
- **Hints:**
  - **Hint 1:** This is the same shape as grouping by first letter. What changes is the expression that produces the key.
  - **Hint 2:** The key for a word is `word.length`. A number inside brackets is turned into text automatically.
  - **Hint 3:** For each word, compute the length, create its list if the table does not have that key yet, then push the word.
- **Starter code:**

  ```js
  function groupByLength(words) {
    // TODO: group the words by word.length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Keep the First Record per Id

- **Difficulty:** Basic
- **Concepts:** first write wins, checking before writing
- **Problem description:** A sign-up log may contain the same id twice because a user clicked twice. The **first** record is the real one. Write `indexKeepFirst(records)` that returns a table from id to record in which, for a repeated id, the earliest record stays and later ones are ignored. (Problem 17 let the last one win by accident. Here you decide on purpose.)
- **Input:** `records`, an array of objects that each have a string `id`.
- **Output:** An object from id to the first record with that id.
- **Constraints:** `0 <= records.length <= 1000`. Do not copy the records.
- **Example:**

  ```text
  Input:  indexKeepFirst([{ id: 'a', note: 'first' }, { id: 'b', note: 'only' }, { id: 'a', note: 'second' }])
  Output: { a: { id: 'a', note: 'first' }, b: { id: 'b', note: 'only' } }
  Input:  indexKeepFirst([])
  Output: {}
  ```

- **Explanation:** The record `second` has the id `a`, which is already in the table, so it is skipped. The table holds the `first` record for `a`.
- **Hints:**
  - **Hint 1:** What happens to the earlier record if you write the same key again?
  - **Hint 2:** To keep the first, you must write only when the key is **not** there yet.
  - **Hint 3:** For each record, if the table does not itself have `record.id`, store the record. Otherwise do nothing.
- **Starter code:**

  ```js
  function indexKeepFirst(records) {
    // TODO: store each id's first record and ignore the later ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Invert With Collisions

- **Difficulty:** Basic
- **Concepts:** inverting into lists, grouping by the old value
- **Problem description:** A schedule maps each day to an activity, and several days can share an activity. Writing the inverse with `inverse[value] = key` would keep only one day per activity. Write `invertToLists(table)` that returns a table from each value to the **array of all keys** that had it, in the order `Object.entries` lists the keys.
- **Input:** `table`, a plain object whose values are strings (values may repeat).
- **Output:** An object from a value to an array of keys.
- **Constraints:** The input is not changed. Every key of the input appears in exactly one list.
- **Example:**

  ```text
  Input:  invertToLists({ monday: 'gym', tuesday: 'work', wednesday: 'gym' })
  Output: { gym: ['monday', 'wednesday'], work: ['tuesday'] }
  Input:  invertToLists({ a: 'x', b: 'y' })
  Output: { x: ['a'], y: ['b'] }
  Input:  invertToLists({})
  Output: {}
  ```

- **Explanation:** `monday` and `wednesday` share the value `gym`, so both end up in its list. When all values are different, every list holds a single key.
- **Hints:**
  - **Hint 1:** Think about grouping: the group name is the old value, and the group members are the old keys.
  - **Hint 2:** Walk the entries. The value is where you look in the new table, and the key is what you add.
  - **Hint 3:** For each `[key, value]` pair, if the new table does not have `value` yet, create `[]` there. Then push `key` onto that list.
- **Starter code:**

  ```js
  function invertToLists(table) {
    // TODO: for each value, collect every key that had that value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Names by Department, Sorted

- **Difficulty:** Basic
- **Concepts:** grouping, then sorting inside each group
- **Problem description:** An HR page lists employees by department. Write `namesByDepartment(employees)` that returns a table from each department to the array of its employee names, **sorted alphabetically** inside each department. The department keys may appear in any order.
- **Input:** `employees`, an array of `{ name, department }` objects with string fields.
- **Output:** An object from department to a sorted array of names.
- **Constraints:** `0 <= employees.length <= 1000`. Names within a department are distinct. Use `localeCompare` for the comparison.
- **Example:**

  ```text
  Input:  namesByDepartment([
            { name: 'Zoe', department: 'Sales' }, { name: 'Amir', department: 'IT' },
            { name: 'Bea', department: 'Sales' }, { name: 'Cal', department: 'IT' } ])
  Output: { Sales: ['Bea', 'Zoe'], IT: ['Amir', 'Cal'] }
  Input:  namesByDepartment([])
  Output: {}
  ```

- **Explanation:** First the names are gathered per department (`Zoe`, `Bea` for Sales). Then each list is sorted, so `Bea` comes before `Zoe` even though `Zoe` was listed first.
- **Hints:**
  - **Hint 1:** There are two stages: gather, then tidy up. Do them one after the other.
  - **Hint 2:** Group exactly as in Problem 19. Afterwards visit every list once. `Object.keys(groups)` or `Object.values(groups)` lets you loop over the lists.
  - **Hint 3:** After grouping, for each list call `sort` with a comparator that uses `first.localeCompare(second)`. `sort` changes the list in place, which is fine because these lists are your own.
- **Starter code:**

  ```js
  function namesByDepartment(employees) {
    // TODO: group the names by department, then sort each department's names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Spending by Category

- **Difficulty:** Basic
- **Concepts:** totals per key, reading a missing total, awkward key names
- **Problem description:** A budget app records expenses as `{ category, cents }`, with amounts in whole cents. Write `totalByCategory(expenses)` that returns a table from each category to the total number of cents spent in it. This is grouping where each group's value is a running total (a number) instead of a list. Categories are whatever the user typed, so one might be called `'constructor'`.
- **Input:** `expenses`, an array of objects with a string `category` and an integer `cents`.
- **Output:** An object from category to total cents.
- **Constraints:** `0 <= expenses.length <= 1000`. Categories with no expenses must not appear.
- **Example:**

  ```text
  Input:  totalByCategory([{ category: 'food', cents: 500 }, { category: 'rent', cents: 80000 }, { category: 'food', cents: 250 }])
  Output: { food: 750, rent: 80000 }
  Input:  totalByCategory([{ category: 'constructor', cents: 100 }])
  Output: { constructor: 100 }
  Input:  totalByCategory([])
  Output: {}
  ```

- **Explanation:** The two `food` expenses add up to 750. For `constructor`, the table does not start with an entry, so the total must start at 0. The inherited function must never be used as the starting total.
- **Hints:**
  - **Hint 1:** For each expense you need the total so far for its category. What is that number the very first time a category appears?
  - **Hint 2:** "The total so far" is the stored value when the table itself has the category, and 0 when it does not. `table[category] ?? 0` would be tricked by the name `constructor`.
  - **Hint 3:** `soFar = table has category ? table[category] : 0`. Then store `soFar + cents` under the category.
- **Starter code:**

  ```js
  function totalByCategory(expenses) {
    // TODO: keep a running total per category, starting each at 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Filter an Object by Value

- **Difficulty:** Basic
- **Concepts:** entries pipeline, `filter`, `Object.fromEntries`
- **Problem description:** Arrays have `filter`, objects do not. The usual trick is a pipeline: turn the object into an array of `[key, value]` pairs, filter the array, and turn the surviving pairs back into an object. Write `pricesAbove(prices, limit)` that returns a **new** table containing only the entries whose price is strictly greater than `limit`, in their original order.
- **Input:** `prices`, a plain object from item name to a number; `limit`, a number.
- **Output:** A new object.
- **Constraints:** The input is not changed. You may finish the pipeline with `Object.fromEntries`, or with a loop.
- **Example:**

  ```text
  Input:  pricesAbove({ tea: 3, cake: 6, pie: 9 }, 5)
  Output: { cake: 6, pie: 9 }
  Input:  pricesAbove({ tea: 3 }, 3)
  Output: {}
  Input:  pricesAbove({ tea: 3, cake: 6 }, -1)
  Output: { tea: 3, cake: 6 }
  ```

- **Explanation:** Only 6 and 9 are greater than 5. In the second example 3 is not strictly greater than 3, so nothing survives.
- **Hints:**
  - **Hint 1:** Three stages: object to array, filter the array, array back to object.
  - **Hint 2:** `Object.entries(prices)` gives pairs. Inside the filter callback, the price is the item at index 1 of the pair.
  - **Hint 3:** Keep the pairs where `pair[1] > limit`. Pass the kept pairs to `Object.fromEntries`.
- **Starter code:**

  ```js
  function pricesAbove(prices, limit) {
    // TODO: entries -> filter by price -> back into an object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Case-Insensitive Glossary

- **Difficulty:** Basic
- **Concepts:** normalizing keys, building and reading with the same rule
- **Problem description:** A glossary should find `'API'`, `'api'` and `' Api '` as the same term. The trick is to **normalize** every term, by trimming spaces and lowercasing, both when you store it and when you look it up. Write `normalizeTerm(term)`, `buildGlossary(entries)` and `lookupTerm(glossary, term)`. `buildGlossary` takes `[term, definition]` pairs and stores them under normalized keys (a later pair for the same normalized term replaces an earlier one). `lookupTerm` returns the definition, or `'unknown term'`.
- **Input:** `entries`, an array of `[term, definition]` string pairs; `glossary`, a table made by `buildGlossary`; `term`, a string.
- **Output:** `normalizeTerm` returns a string. `buildGlossary` returns an object. `lookupTerm` returns a string.
- **Constraints:** Unknown terms include inherited names such as `'constructor'`.
- **Example:**

  ```text
  Input:  glossary = buildGlossary([['API', 'Application programming interface'], ['  Cache ', 'Fast storage']])
  Input:  lookupTerm(glossary, 'api')
  Output: 'Application programming interface'
  Input:  lookupTerm(glossary, ' CACHE')
  Output: 'Fast storage'
  Input:  lookupTerm(glossary, 'constructor')
  Output: 'unknown term'
  ```

- **Explanation:** `'API'` is stored as `'api'` and `'  Cache '` as `'cache'`. The look-ups `'api'` and `' CACHE'` are normalized the same way, so they find those keys. `'constructor'` is not an own key.
- **Hints:**
  - **Hint 1:** If storing and looking up use different rules, a term can be stored under one spelling and searched under another. Use one function for both.
  - **Hint 2:** `term.trim().toLowerCase()` removes the outer spaces and the capital letters.
  - **Hint 3:** In `buildGlossary`, write `glossary[normalizeTerm(term)] = definition` for each pair. In `lookupTerm`, normalize first, then ask the table itself whether it has that key.
- **Starter code:**

  ```js
  function normalizeTerm(term) {
    // TODO: trim the spaces around the term and make it lower case
  }

  function buildGlossary(entries) {
    // TODO: store each definition under its normalized term
  }

  function lookupTerm(glossary, term) {
    // TODO: normalize the term, then return its definition or 'unknown term'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: A Dictionary That Accepts Any Word

- **Difficulty:** Basic
- **Concepts:** `Object.create(null)`, `'__proto__'`, keys from outside
- **Problem description:** Words from a text file can be anything, including `'constructor'`, `'toString'` and even `'__proto__'`. A plain `{}` mishandles `'__proto__'` (writing it does not create an entry) and answers for `'constructor'` without being asked. Write `wordLengthTable(words)` that returns a table from each word to its length, built so that every word in the list is an ordinary key, and any other word reads as `undefined`.
- **Input:** `words`, an array of strings.
- **Output:** A table with no inherited keys.
- **Constraints:** Use `Object.create(null)` for the table. Words may repeat.
- **Example:**

  ```text
  Input:  wordLengthTable(['tea', 'constructor', '__proto__'])
  Output: a table with tea: 3, constructor: 11 and __proto__: 9
  Input:  wordLengthTable(['tea'])['constructor']
  Output: undefined
  Input:  Object.keys(wordLengthTable([]))
  Output: []
  ```

- **Explanation:** In a null-prototype table `'__proto__'` is stored like any other key. And a word that was never added, such as `constructor` in the second example, reads `undefined` instead of an inherited function.
- **Hints:**
  - **Hint 1:** Where does a plain object get its `constructor` from? What if the table had nothing to inherit from?
  - **Hint 2:** `Object.create(null)` returns an empty object with no master object.
  - **Hint 3:** Create the table that way, then write `table[word] = word.length` for each word.
- **Starter code:**

  ```js
  function wordLengthTable(words) {
    // TODO: build a table with no inherited keys from each word to its length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Settings Fallback Chain

- **Difficulty:** Basic
- **Concepts:** several tables in order, first own key wins, falsy values are real
- **Problem description:** An app looks for a setting in the user's settings first, then in the team's settings, then in the built-in defaults. Write `resolveSetting(name, userSettings, teamSettings, defaults)` that returns the value from the **first** table that itself has the key, and `undefined` if none has it. A user who set `fontSize` to `0` or `autosave` to `false` has made a real choice, which must beat the later tables.
- **Input:** `name`, a string; three plain objects.
- **Output:** The setting's value, or `undefined`.
- **Constraints:** Check the tables in the order given. Inherited names such as `'toString'` are not settings.
- **Example:**

  ```text
  Input:  resolveSetting('theme', { theme: 'dark' }, { theme: 'light', size: 14 }, { theme: 'light', size: 12 })
  Output: 'dark'
  Input:  resolveSetting('size', { theme: 'dark' }, { theme: 'light', size: 14 }, { theme: 'light', size: 12 })
  Output: 14
  Input:  resolveSetting('size', { size: 0 }, { size: 14 }, { size: 12 })
  Output: 0
  Input:  resolveSetting('zoom', {}, {}, {})
  Output: undefined
  ```

- **Explanation:** `theme` is found in the user table first. `size` is missing from the user table, so the team table answers. The third example shows why the existence test must not look at the value: 0 is falsy but it is the user's choice.
- **Hints:**
  - **Hint 1:** Put the three tables in an array in priority order, then walk it.
  - **Hint 2:** For each table, the question is "does this table itself have the key?", not "is its value truthy?".
  - **Hint 3:** Loop over the tables. As soon as one has the key, return its value. If the loop ends, return `undefined`.
- **Starter code:**

  ```js
  function resolveSetting(name, userSettings, teamSettings, defaults) {
    // TODO: return the value from the first table that has the key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Dispatch Table Calculator

- **Difficulty:** Basic
- **Concepts:** functions stored as values, calling `table[key](...)`, throwing for unknown keys
- **Problem description:** A long `if / else if` chain that picks an operation can be replaced by a table whose values are **functions**. Write `calculate(operator, left, right)` that looks `operator` up in a table of the four operations `'+'`, `'-'`, `'*'` and `'/'`, calls the function it finds with `left` and `right`, and returns the result. For any other operator, throw an `Error` whose message is `'Unknown operator: '` followed by the operator.
- **Input:** `operator`, a string; `left` and `right`, numbers.
- **Output:** A number. Division follows JavaScript, so `1 / 0` is `Infinity`.
- **Constraints:** No `if` chain over the operators. `'constructor'` and `'toString'` are not operators, so they must throw too.
- **Example:**

  ```text
  Input:  calculate('+', 2, 3)
  Output: 5
  Input:  calculate('/', 9, 3)
  Output: 3
  Input:  calculate('%', 7, 2)
  Output: throws Error('Unknown operator: %')
  Input:  calculate('constructor', 7, 2)
  Output: throws Error('Unknown operator: constructor')
  ```

- **Explanation:** `table['+']` is a function, and `table['+'](2, 3)` calls it. `%` has no entry. A plain-object read of `'constructor'` would find a function that is not an operator, which is why the existence check must come first.
- **Hints:**
  - **Hint 1:** In JavaScript a function is a value, so it can sit in a table like a number does.
  - **Hint 2:** An arrow function such as `(left, right) => left + right` is a value you can write as the value of an entry.
  - **Hint 3:** Build the table once. If the table does not itself have the operator, `throw new Error(...)`. Otherwise return `table[operator](left, right)`.
- **Starter code:**

  ```js
  function calculate(operator, left, right) {
    // TODO: look the operator up in a table of functions, or throw for an unknown one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Join Orders to Customers

- **Difficulty:** Intermediate
- **Concepts:** joining two arrays, scan versus index, cost of each idea
- **Problem description:** A shop keeps an array of orders and an array of customers. Each order stores only a `customerId`, but a report needs the customer's name. Write `attachCustomerNames(orders, customers)` that returns one `{ orderId, customerName }` object per order, in the same order as `orders`. When no customer has that id, the name is `'unknown'`. Think of the slow way first (for every order, scan the customers) and then of the fast way (build an index of the customers once).
- **Input:** `orders`, an array of `{ orderId, customerId }`; `customers`, an array of `{ id, name }` with distinct string ids.
- **Output:** An array of `{ orderId, customerName }`.
- **Constraints:** `0 <= orders.length, customers.length <= 1000`. Your fast version must not search the customers array once per order.
- **Example:**

  ```text
  Input:  attachCustomerNames(
            [{ orderId: 1, customerId: 'c2' }, { orderId: 2, customerId: 'c9' }, { orderId: 3, customerId: 'c1' }],
            [{ id: 'c1', name: 'Ana' }, { id: 'c2', name: 'Ben' }])
  Output: [{ orderId: 1, customerName: 'Ben' }, { orderId: 2, customerName: 'unknown' }, { orderId: 3, customerName: 'Ana' }]
  Input:  attachCustomerNames([], [{ id: 'c1', name: 'Ana' }])
  Output: []
  ```

- **Explanation:** Order 1 belongs to `c2`, which is Ben. Nobody has the id `c9`, so order 2 gets `'unknown'`. The slow idea does up to `customers.length` comparisons for every order, about n × m in total. The index costs m writes once and then one lookup per order, about n + m.
- **Hints:**
  - **Hint 1:** The customers are searched by `id` again and again. That is a sign that `id` should be a key.
  - **Hint 2:** Build a table from customer id to customer name before you look at any order (Problem 17 did the same with whole records).
  - **Hint 3:** First loop over the customers to fill the table. Then loop over the orders, and for each one use the table if it has the customer id, or `'unknown'` if not.
- **Starter code:**

  ```js
  function attachCustomerNames(orders, customers) {
    // TODO: index the customers by id, then build one result object per order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Compare the Work

- **Difficulty:** Intermediate
- **Concepts:** counting operations, scan versus table, when the table pays off
- **Problem description:** Let us measure the idea instead of just claiming it. Write `compareLookupWork(records, ids)` that counts the steps of two strategies for answering "find the record with this id" for every id in `ids`. **Scan strategy:** for each queried id, look at the records from the start until one has that id; each record looked at costs 1 step, and a miss looks at every record. **Table strategy:** build a table with one step per record, then spend one step per queried id. Return `{ scan, table }`.
- **Input:** `records`, an array of `{ id }` objects with distinct string ids; `ids`, an array of queried ids (some may be missing from `records`).
- **Output:** An object with two numbers, `scan` and `table`.
- **Constraints:** `0 <= records.length, ids.length <= 1000`. Count the scan by really scanning (do not guess a formula).
- **Example:**

  ```text
  Input:  compareLookupWork([{ id: 'a' }, { id: 'b' }, { id: 'c' }, { id: 'd' }], ['c', 'a', 'z'])
  Output: { scan: 8, table: 7 }
  Input:  compareLookupWork([{ id: 'a' }, { id: 'b' }, { id: 'c' }], ['a'])
  Output: { scan: 1, table: 4 }
  Input:  compareLookupWork([{ id: 'a' }], [])
  Output: { scan: 0, table: 1 }
  ```

- **Explanation:** In the first example `'c'` is found after 3 looks, `'a'` after 1, and `'z'` is missing so it costs all 4: 3 + 1 + 4 = 8. The table costs 4 writes plus 3 lookups = 7. In the second example only one question is asked, so scanning (1 step) beats building a table (4 steps). A table pays off only when you ask many questions.
- **Hints:**
  - **Hint 1:** The two numbers are computed in different ways. One needs a loop inside a loop, the other is just arithmetic.
  - **Hint 2:** For each queried id, walk the records from the start with a counter. Stop at the first record whose id matches.
  - **Hint 3:** `scan` is the sum of the looks over all queried ids. `table` is `records.length + ids.length`.
- **Starter code:**

  ```js
  function compareLookupWork(records, ids) {
    // TODO: count the scan steps by scanning, and add up the table steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Build a Word Index

- **Difficulty:** Intermediate
- **Concepts:** an index from word to documents, grouping without repeats
- **Problem description:** A search engine does not read every document for every query. It builds an **index** once: for each word, the list of documents that contain it. Write `buildWordIndex(documents)` where `documents[i]` is a text of lowercase words separated by single spaces. Return a table from each word to the array of document numbers (the array positions, starting at 0) that contain it, in ascending order. A document number appears at most once per word, however often the word repeats inside that document.
- **Input:** `documents`, an array of strings. A document may be empty.
- **Output:** An object from a word to an ascending array of numbers.
- **Constraints:** `0 <= documents.length <= 200`. Empty documents contribute no words. Words may be any text except `'__proto__'`, including `'constructor'`.
- **Example:**

  ```text
  Input:  buildWordIndex(['red apple', 'green apple', 'red grape red'])
  Output: { red: [0, 2], apple: [0, 1], green: [1], grape: [2] }
  Input:  buildWordIndex(['', 'a'])
  Output: { a: [1] }
  Input:  buildWordIndex([])
  Output: {}
  ```

- **Explanation:** `red` appears in documents 0 and 2 (twice in document 2, but listed once). `apple` appears in 0 and 1. The empty document splits into one empty piece of text, which is not a word, so it must be skipped.
- **Hints:**
  - **Hint 1:** The groups here are the words, and the members are document numbers. You know the group-by shape already.
  - **Hint 2:** You visit documents in increasing order, so if a word's list already ends with the current number, you have added it already.
  - **Hint 3:** For each document number, split it into words. Skip empty pieces. For each word, create its list if needed, and push the number only when the list is empty or its last item is a different number.
- **Starter code:**

  ```js
  function buildWordIndex(documents) {
    // TODO: build a table from each word to the documents that contain it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Two-Level Grouping

- **Difficulty:** Intermediate
- **Concepts:** a table of tables, creating both levels, totals at the inner level
- **Problem description:** A sales report needs units sold per region and, inside each region, per product. Write `salesByRegionAndProduct(sales)` that returns a table whose keys are regions and whose values are tables from product to the total units sold. Both levels must be created the first time they are needed.
- **Input:** `sales`, an array of `{ region, product, units }` with string `region` and `product` and an integer `units`.
- **Output:** An object of objects.
- **Constraints:** `0 <= sales.length <= 1000`. A region or product with no sales must not appear.
- **Example:**

  ```text
  Input:  salesByRegionAndProduct([
            { region: 'north', product: 'tea', units: 3 }, { region: 'south', product: 'tea', units: 2 },
            { region: 'north', product: 'tea', units: 4 }, { region: 'north', product: 'cake', units: 1 } ])
  Output: { north: { tea: 7, cake: 1 }, south: { tea: 2 } }
  Input:  salesByRegionAndProduct([])
  Output: {}
  ```

- **Explanation:** The two `north` / `tea` sales add up to 7. `north` also has 1 cake, and `south` has its own table with 2 tea.
- **Hints:**
  - **Hint 1:** To update a total you must first reach the right inner table. What if the region has never been seen?
  - **Hint 2:** Handle the outer level first (create `{}` for a new region), then work inside that inner table as if it were a table of its own.
  - **Hint 3:** After making sure the region's table exists, read the current total for the product (0 if the product is new there), add `units`, and write it back.
- **Starter code:**

  ```js
  function salesByRegionAndProduct(sales) {
    // TODO: create the region table on first sight, then add the units under the product
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Is the Mapping One-to-One

- **Difficulty:** Intermediate
- **Concepts:** detecting collisions while inverting, early exit
- **Problem description:** A mapping from student ids to lockers is **one-to-one** when no two students share a locker, that is, no two keys have the same value. Write `isOneToOne(table)` that returns `true` when all values are different and `false` as soon as two keys share a value. Think of inverting the table: a clash shows up when you try to write a value that is already a key of the inverse.
- **Input:** `table`, a plain object whose values are strings.
- **Output:** A boolean.
- **Constraints:** Stop at the first repeated value. Do not compare every pair of values with two nested loops.
- **Example:**

  ```text
  Input:  isOneToOne({ s1: 'L7', s2: 'L9' })
  Output: true
  Input:  isOneToOne({ s1: 'L7', s2: 'L9', s3: 'L7' })
  Output: false
  Input:  isOneToOne({})
  Output: true
  ```

- **Explanation:** In the second example `s1` and `s3` both hold `L7`. While building the inverse, `L7` is written for `s1` and then found already present when `s3` comes along, so the answer is `false`.
- **Hints:**
  - **Hint 1:** Comparing every pair of values works but is slow. What would you need to remember to avoid that?
  - **Hint 2:** Keep a second table whose keys are the values you have already met.
  - **Hint 3:** For each value: if the second table already has it, return `false`. Otherwise record it. If the loop ends, return `true`.
- **Starter code:**

  ```js
  function isOneToOne(table) {
    // TODO: stop with false at the first value that has already been seen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Follow the Alias Chain

- **Difficulty:** Intermediate
- **Concepts:** following keys through a table, detecting a loop
- **Problem description:** When a product is renamed, a table records `oldName: newName`. A name can be renamed again later, so an old name may lead through several steps (`a` to `b` to `c`). A name that is not a key of the table has not been renamed: it is **final**. Write `resolveAlias(aliases, name)` that follows the renames from `name` until it reaches a final name and returns it. If the renames go in a circle (`a` to `b` to `a`), there is no final name: return `null`.
- **Input:** `aliases`, a plain object from a name to the name that replaced it; `name`, a string.
- **Output:** A string (the final name), or `null` for a loop.
- **Constraints:** The function must always stop. A name such as `'toString'` is not a key unless it was written in the table.
- **Example:**

  ```text
  Input:  resolveAlias({ a: 'b', b: 'c' }, 'a')
  Output: 'c'
  Input:  resolveAlias({ a: 'b', b: 'c' }, 'c')
  Output: 'c'
  Input:  resolveAlias({ a: 'b', b: 'a' }, 'a')
  Output: null
  Input:  resolveAlias({}, 'x')
  Output: 'x'
  ```

- **Explanation:** From `a` the table leads to `b`, then to `c`, which is not a key, so `c` is final. From `c` we are already final. In the third example `a` leads to `b` and `b` leads back to `a`, forever.
- **Hints:**
  - **Hint 1:** Each hop moves along one key of the table. If the chain never repeats a key, how many hops can it take at most?
  - **Hint 2:** If you have made as many hops as the table has keys and you are still standing on a key, some key must have been used twice: that is a loop.
  - **Hint 3:** Keep `current` and a hop counter. While the table itself has `current` as a key: if `hops` equals the number of keys, return `null`; otherwise set `current = aliases[current]` and add 1 to `hops`. When the loop ends, return `current`.
- **Starter code:**

  ```js
  function resolveAlias(aliases, name) {
    // TODO: follow the table until a name that is not a key, or detect a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Walk a Nested Table by Path

- **Difficulty:** Intermediate
- **Concepts:** following a path of keys, guarding every step, falsy values are real
- **Problem description:** Configuration files are nested tables, and code often needs a value at a **path**, such as `['server', 'ports', 'http']`. Write `getPath(table, path, fallback)` that follows the keys of `path` one at a time and returns the value found. If any step is missing, or you reach something that is not an object before the path ends, return `fallback`. A stored `0`, `''`, `false` or `null` at the end of the path is a real value and must be returned.
- **Input:** `table`, a plain object; `path`, an array of strings (it may be empty); `fallback`, any value.
- **Output:** The value at the path, or `fallback`.
- **Constraints:** Never crash, even when a step in the middle is `null` or a number. Inherited names such as `'toString'` are not entries. An empty path returns `table` itself.
- **Example:**

  ```text
  Input:  getPath({ a: { b: { c: 5 } } }, ['a', 'b', 'c'], 0)
  Output: 5
  Input:  getPath({ a: { b: { c: 5 } } }, ['a', 'x', 'c'], 0)
  Output: 0
  Input:  getPath({ a: { b: 0 } }, ['a', 'b'], 9)
  Output: 0
  Input:  getPath({ a: null }, ['a', 'b'], 'none')
  Output: 'none'
  ```

- **Explanation:** In the second example the table `a` has no key `x`, so the walk stops with the fallback. In the third, the value at the path is a real `0`. In the fourth, `a` holds `null`, and asking `null` for a key would crash, so we must stop and use the fallback.
- **Hints:**
  - **Hint 1:** Keep a variable for "where I am now". It starts as the whole table.
  - **Hint 2:** Before reading a key from the current spot, check three things: it is an object, it is not `null`, and it itself has the key.
  - **Hint 3:** For each key in the path: if any of those checks fails, return `fallback`; otherwise move to `current[key]`. After the last key, return `current`.
- **Starter code:**

  ```js
  function getPath(table, path, fallback) {
    // TODO: walk the path one key at a time, returning fallback at the first problem
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Set a Nested Path

- **Difficulty:** Intermediate
- **Concepts:** creating the missing levels while writing, mutation, returning the same table
- **Problem description:** Writing is the other half of Problem 37. Write `setPath(table, path, value)` that stores `value` at the end of `path` inside `table`, creating any missing inner tables on the way, and leaves existing entries alone. The table is changed in place, and the function returns that same table so calls can be chained.
- **Input:** `table`, a plain object; `path`, a non-empty array of string keys; `value`, any value.
- **Output:** The same `table` object.
- **Constraints:** Every step of `path` except the last is either missing or already a plain object. Existing sibling entries must survive.
- **Example:**

  ```text
  Input:  setPath({}, ['a', 'b', 'c'], 1)
  Output: { a: { b: { c: 1 } } }
  Input:  setPath({ a: { x: 1 } }, ['a', 'y'], 2)
  Output: { a: { x: 1, y: 2 } }
  Input:  setPath({}, ['k'], 'v')
  Output: { k: 'v' }
  ```

- **Explanation:** In the first example neither `a` nor `b` exists, so both are created. In the second, `a` already exists and keeps its entry `x`, and `y` is added beside it.
- **Hints:**
  - **Hint 1:** Walk down the path like in Problem 37, but where a level is missing, build it instead of giving up.
  - **Hint 2:** Stop one key early. The last key is where you write, not where you walk.
  - **Hint 3:** Keep `current`, starting at `table`. For every key except the last: if `current` does not itself have it, set it to `{}`; then step into it. Finally write `current[lastKey] = value` and return `table`.
- **Starter code:**

  ```js
  function setPath(table, path, value) {
    // TODO: create the missing levels, then store the value at the last key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Diff Two Tables

- **Difficulty:** Intermediate
- **Concepts:** comparing tables key by key, sorted reports
- **Problem description:** A settings screen wants to show what changed between a saved table and an edited one. Write `diffTables(before, after)` that returns an object with three arrays of keys: `added` (keys only in `after`), `removed` (keys only in `before`) and `changed` (keys in both whose values are different, compared with `!==`). Each array is sorted alphabetically.
- **Input:** `before` and `after`, plain objects whose values are primitives (numbers, strings, booleans, `undefined`, `null`).
- **Output:** `{ added, removed, changed }`, each an array of strings.
- **Constraints:** A key that holds `undefined` is still a key. Do not change either input.
- **Example:**

  ```text
  Input:  diffTables({ a: 1, b: 2, c: 3 }, { b: 2, c: 4, d: 5 })
  Output: { added: ['d'], removed: ['a'], changed: ['c'] }
  Input:  diffTables({ x: 1 }, { x: 1 })
  Output: { added: [], removed: [], changed: [] }
  Input:  diffTables({ x: 1 }, { x: undefined })
  Output: { added: [], removed: [], changed: ['x'] }
  ```

- **Explanation:** `d` is new, `a` is gone, `b` is the same, and `c` went from 3 to 4. In the third example the key `x` exists on both sides, but its value changed from 1 to `undefined`.
- **Hints:**
  - **Hint 1:** Two passes: one over the keys of `after`, one over the keys of `before`.
  - **Hint 2:** In the first pass a key is either new (the old table lacks it) or shared (compare the values). In the second pass only the keys that `after` lacks matter.
  - **Hint 3:** Use `Object.hasOwn` for every "is it there" question, never the value. Sort each of the three arrays at the end with `localeCompare`.
- **Starter code:**

  ```js
  function diffTables(before, after) {
    // TODO: collect added, removed and changed keys, then sort each list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Rank Players by Score

- **Difficulty:** Intermediate
- **Concepts:** sorting entries by value, a tie-break, why a table cannot hold a ranking
- **Problem description:** A table maps each player's name to a score. A leaderboard needs the names from the highest score to the lowest, and players with equal scores in alphabetical order. A table cannot promise that order (key order is by insertion, and whole numbers jump first), so the answer is an **array**. Write `rankPlayers(scores)` that returns the array of names in leaderboard order.
- **Input:** `scores`, a plain object from player name to a number.
- **Output:** An array of names.
- **Constraints:** Sort by score descending, then by name ascending using `localeCompare`. The input is not changed.
- **Example:**

  ```text
  Input:  rankPlayers({ ana: 50, ben: 70, cy: 50, dee: 70 })
  Output: ['ben', 'dee', 'ana', 'cy']
  Input:  rankPlayers({ zed: 10 })
  Output: ['zed']
  Input:  rankPlayers({})
  Output: []
  ```

- **Explanation:** `ben` and `dee` share the top score 70, and `ben` comes first alphabetically. `ana` and `cy` share 50 in the same way.
- **Hints:**
  - **Hint 1:** Get an array you can sort. Which of `Object.keys`, `Object.values` and `Object.entries` keeps the name and the score together?
  - **Hint 2:** A comparator for two entries first compares scores (higher first). Only when the scores are equal does it compare names.
  - **Hint 3:** In the comparator compute `difference = second[1] - first[1]`. If it is not 0 return it; otherwise return `first[0].localeCompare(second[0])`. Finally keep only the names with `map`.
- **Starter code:**

  ```js
  function rankPlayers(scores) {
    // TODO: sort the entries by score (high first), then name, and return the names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Roman Numeral to Integer

- **Difficulty:** Medium
- **Concepts:** a value table, a look-ahead rule, accumulator
- **Problem description:** Roman numerals use the symbols `I` (1), `V` (5), `X` (10), `L` (50), `C` (100), `D` (500) and `M` (1000). Symbols are normally added from left to right (`VIII` is 5 + 1 + 1 + 1 = 8). But when a symbol is **smaller than the symbol right after it**, it is subtracted instead (`IV` is 5 - 1 = 4, and `MCMXCIV` is 1994). Write `romanToInteger(text)` that returns the number a Roman numeral stands for. Keep the symbol values in a lookup table.
- **Input:** `text`, a string made only of the seven symbols and forming a valid numeral, or the empty string.
- **Output:** A number (0 for the empty string).
- **Constraints:** The value never exceeds 3999. Read each symbol once, from left to right.
- **Example:**

  ```text
  Input:  romanToInteger('III')
  Output: 3
  Input:  romanToInteger('IV')
  Output: 4
  Input:  romanToInteger('MCMXCIV')
  Output: 1994
  Input:  romanToInteger('')
  Output: 0
  ```

- **Explanation:** In `MCMXCIV` the `C` before `M` is smaller than its neighbour, so it is subtracted (-100). Likewise `X` before `C` (-10) and `I` before `V` (-1). The rest are added: 1000 - 100 + 1000 - 10 + 100 - 1 + 5 = 1994.
- **Hints:**
  - **Hint 1:** First get each symbol's value from a table. Then worry about the add-or-subtract decision.
  - **Hint 2:** For the symbol at position `i`, the deciding fact is the value of the symbol at position `i + 1`. The last symbol has no neighbour.
  - **Hint 3:** Keep a `total`. For each position: if the symbol's value is smaller than the next symbol's value (use 0 when there is no next one), subtract it; otherwise add it.
- **Starter code:**

  ```js
  function romanToInteger(text) {
    // TODO: look up each symbol's value and add it, or subtract it when the next symbol is bigger
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Integer to Roman

- **Difficulty:** Medium
- **Concepts:** when order matters use an array of pairs, greedy subtraction, key order
- **Problem description:** Now the other direction. Write `integerToRoman(number)` that writes a number from 1 to 3999 as a Roman numeral. The method is greedy: take the largest value that still fits, write its symbol, subtract the value, and repeat. The values to try, from largest to smallest, are `1000 M, 900 CM, 500 D, 400 CD, 100 C, 90 XC, 50 L, 40 XL, 10 X, 9 IX, 5 V, 4 IV, 1 I`. Store them as an **array of `[value, symbol]` pairs**, and explain to yourself why a table keyed by the values would be the wrong tool here.
- **Input:** `number`, an integer with `1 <= number <= 3999`.
- **Output:** A string.
- **Constraints:** Use the pairs in the order given. The pairs array is provided in the starter code.
- **Example:**

  ```text
  Input:  integerToRoman(1994)
  Output: 'MCMXCIV'
  Input:  integerToRoman(58)
  Output: 'LVIII'
  Input:  integerToRoman(4)
  Output: 'IV'
  ```

- **Explanation:** For 58: the largest value that fits is 50 (`L`), leaving 8. Then 5 (`V`) fits, leaving 3. Then `I` fits three times. The answer is `LVIII`.
- **Hints:**
  - **Hint 1:** Why does the order of the pairs matter to the method? What would go wrong if 1 were tried first?
  - **Hint 2:** An object with keys `1000`, `900` and so on would list its keys from smallest to largest, because whole-number keys come first in ascending order. That is the opposite of the order you need.
  - **Hint 3:** For each pair, from the first to the last: while the remaining number is at least the pair's value, add the symbol to the result and subtract the value.
- **Starter code:**

  ```js
  const romanPairs = [
    [1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'],
    [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I'],
  ];

  function integerToRoman(number) {
    // TODO: for each pair, write its symbol while its value still fits into the number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Morse Decoder

- **Difficulty:** Medium
- **Concepts:** inverting an encoding table, splitting in two levels, unknown codes
- **Problem description:** Morse code writes each letter as dots and dashes. A table from letter to code is easy to write, but **decoding** needs the other direction: from code to letter. Write `decodeMorse(code)` that decodes a message in which the letters of a word are separated by one space and the words are separated by `' / '`. Build the decoding table by inverting the encoding table from the starter code. A code that is not in the table decodes to `'?'`. The empty message decodes to `''`.
- **Input:** `code`, a string of Morse codes as described.
- **Output:** The decoded text in upper case.
- **Constraints:** The table in the starter code holds only 11 letters. Words are joined with a single space.
- **Example:**

  ```text
  Input:  decodeMorse('... --- ...')
  Output: 'SOS'
  Input:  decodeMorse('.... . .-.. .-.. --- / .-- --- .-. .-.. -..')
  Output: 'HELLO WORLD'
  Input:  decodeMorse('.-.-')
  Output: '?'
  Input:  decodeMorse('')
  Output: ''
  ```

- **Explanation:** `...` is `S`, `---` is `O`, so `... --- ...` is `SOS`. In the second example the `/` marks the word break, giving two words. The code `.-.-` is not in the table.
- **Hints:**
  - **Hint 1:** You already have letter to code. Decoding needs code to letter. Which earlier problem builds a table like that?
  - **Hint 2:** Every code is different, so inverting loses nothing. Build the inverse table once, then use it for every letter.
  - **Hint 3:** Split the message on `' / '` for words and on `' '` for letters. Look up each code in the inverse table (use `'?'` when it is missing), join the letters of a word, then join the words with a space.
- **Starter code:**

  ```js
  const morseByLetter = {
    A: '.-', B: '-...', D: '-..', E: '.', H: '....', L: '.-..',
    O: '---', R: '.-.', S: '...', T: '-', W: '.--',
  };

  function decodeMorse(code) {
    // TODO: invert morseByLetter, then decode word by word and letter by letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Sparse Vector Dot Product

- **Difficulty:** Medium
- **Concepts:** a table keyed by position, looping over the smaller table, memory saved by sparse data
- **Problem description:** A **vector** is a list of numbers, and the **dot product** of two vectors multiplies the numbers at the same position and adds the results. Some vectors are almost all zeros, for example a word-count vector with a million possible positions and only three non-zero ones. Storing a million numbers wastes memory, so such a vector is stored as a table from position to its non-zero value. Write `sparseDot(first, second)` for two such tables. Positions missing from a table are zeros, and zero times anything adds nothing.
- **Input:** `first` and `second`, plain objects from a position (a whole number written as a key) to a non-zero number.
- **Output:** A number.
- **Constraints:** Your work must not depend on how large the positions are. Loop over the **smaller** table only, and look each position up in the other.
- **Example:**

  ```text
  Input:  sparseDot({ 0: 2, 3: 4, 1000000: 1 }, { 3: 5, 8: 9, 1000000: 7 })
  Output: 27
  Input:  sparseDot({}, { 1: 1 })
  Output: 0
  Input:  sparseDot({ 1: 3 }, { 2: 3 })
  Output: 0
  ```

- **Explanation:** Only positions 3 and 1000000 appear in both tables: 4 × 5 = 20 and 1 × 7 = 7, which add up to 27. In the third example no position is shared, so every product is 0 × something.
- **Hints:**
  - **Hint 1:** A position that is missing from either table contributes nothing. So which positions matter?
  - **Hint 2:** Compare the sizes of the two tables (`Object.keys(table).length`) and choose the smaller one to loop over. That keeps the work proportional to the smaller table.
  - **Hint 3:** For each `[position, value]` of the smaller table, if the other table itself has that position, add `value` times the other table's value to the total.
- **Starter code:**

  ```js
  function sparseDot(first, second) {
    // TODO: loop over the smaller table and look each position up in the larger one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Remember Answers in a Table

- **Difficulty:** Medium
- **Concepts:** a table of answers already worked out, recursion, saving repeated work
- **Problem description:** The Fibonacci numbers are `0, 1, 1, 2, 3, 5, 8, ...`, where each number from the third on is the sum of the previous two. The plain recursive definition computes the same values again and again, and for `n = 50` it would take hours. Fix this by keeping a table `memo` from `n` to its answer. Write `fibonacciMemo(n, memo = {})` that returns the `n`-th Fibonacci number (with `fibonacciMemo(0)` equal to 0 and `fibonacciMemo(1)` equal to 1). Before computing a value, check the table. After computing it, store it.
- **Input:** `n`, an integer with `0 <= n <= 70`; `memo`, a table of answers found so far (a fresh empty one when the caller gives none).
- **Output:** A number.
- **Constraints:** `fibonacciMemo(70)` must finish instantly. It must call itself recursively and share the same `memo` table in every call.
- **Example:**

  ```text
  Input:  fibonacciMemo(10)
  Output: 55
  Input:  fibonacciMemo(1)
  Output: 1
  Input:  fibonacciMemo(70)
  Output: 190392490709135
  ```

- **Explanation:** Without the table, working out the answer for 5 asks for the answer for 3 twice, and the repeats multiply as `n` grows. With the table, each value from 2 to `n` is computed once, and every later request is a one-step lookup.
- **Hints:**
  - **Hint 1:** What answers can you give without any work? Those are your base cases.
  - **Hint 2:** The question "have I computed this already?" is a key-existence question. The key is `n`.
  - **Hint 3:** If `n` is 0 or 1, return `n`. If the table has `n`, return its value. Otherwise compute `fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo)`, store it under `n`, and return it.
- **Starter code:**

  ```js
  function fibonacciMemo(n, memo = {}) {
    // TODO: base cases, then check the table, then compute, store and return
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Rebuild the Itinerary

- **Difficulty:** Medium
- **Concepts:** building a from-to table, finding the start, following the table
- **Problem description:** Flight tickets were shuffled. Each ticket is a pair `[from, to]`, and together the tickets form **one trip** that visits each city once with no repeats: every city is the destination of at most one ticket and the origin of at most one ticket. Write `buildItinerary(tickets)` that returns the cities of the trip in travel order. The first city is the one that is **never** a destination.
- **Input:** `tickets`, an array of `[from, to]` pairs of strings (it may be empty).
- **Output:** An array of city names, or `[]` for no tickets.
- **Constraints:** `0 <= tickets.length <= 1000`. The tickets always form a single path with no loop. City names can be any text, even `'constructor'`.
- **Example:**

  ```text
  Input:  buildItinerary([['Paris', 'Rome'], ['Oslo', 'Paris'], ['Rome', 'Cairo']])
  Output: ['Oslo', 'Paris', 'Rome', 'Cairo']
  Input:  buildItinerary([['A', 'B']])
  Output: ['A', 'B']
  Input:  buildItinerary([])
  Output: []
  ```

- **Explanation:** `Oslo` is never a destination, so the trip starts there. The tickets then say Oslo to Paris, Paris to Rome and Rome to Cairo. `Cairo` is not the origin of any ticket, so the trip ends.
- **Hints:**
  - **Hint 1:** Knowing "where do I go from here?" is a lookup. Which table answers it?
  - **Hint 2:** To find the start, you need to know which cities are destinations. A second table whose keys are the destination cities can answer that.
  - **Hint 3:** Build `nextCity[from] = to` and `isDestination[to] = true` in one pass. The start is an origin that is not a destination. From there, keep adding `nextCity[current]` while the table has an entry for `current`.
- **Starter code:**

  ```js
  function buildItinerary(tickets) {
    // TODO: build the two tables, find the start city, then follow the tickets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Org Chart Sizes

- **Difficulty:** Medium
- **Concepts:** inverting a manager table into lists, recursion over a table, remembering answers
- **Problem description:** A company stores who reports to whom as a table `managerOf` from each employee to their direct manager. The top boss is not a key, because the boss has no manager. Write `teamSizes(managerOf)` that returns a table giving, for **every person who appears anywhere in `managerOf`** (as an employee or as a manager), how many people work under them directly or indirectly. A person does not count themselves.
- **Input:** `managerOf`, a plain object from employee name to manager name. There are no loops (nobody is their own boss, even through other people).
- **Output:** An object from person name to team size.
- **Constraints:** `0 <= number of entries <= 1000`. Compute each person's size only once.
- **Example:**

  ```text
  Input:  teamSizes({ bob: 'ann', cy: 'ann', dee: 'bob', eve: 'dee' })
  Output: { ann: 4, bob: 2, cy: 0, dee: 1, eve: 0 }
  Input:  teamSizes({ b: 'a' })
  Output: { a: 1, b: 0 }
  Input:  teamSizes({})
  Output: {}
  ```

- **Explanation:** `ann` manages `bob` and `cy`. `bob` manages `dee`, and `dee` manages `eve`. So `ann` has four people below her (`bob`, `cy`, `dee`, `eve`), `bob` has two, `dee` has one, and `cy` and `eve` have none.
- **Hints:**
  - **Hint 1:** The given table goes from employee up to manager. To count people below someone you need the other direction: from manager down to their direct reports.
  - **Hint 2:** Build `directReports`, a table from a person to the array of their direct reports (an inverse that keeps lists, as in Problem 23). Make sure people with no reports get an empty list too.
  - **Hint 3:** Write a helper that counts a team: for each direct report add 1 (the report) plus the size of that report's own team (a recursive call). Store the result in a `sizes` table, and return the stored value if it is already there.
- **Starter code:**

  ```js
  function teamSizes(managerOf) {
    // TODO: build directReports, then count each team recursively and remember the answers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Flatten a Nested Table

- **Difficulty:** Medium
- **Concepts:** recursion over entries, building dotted keys, nested to flat
- **Problem description:** Settings are often stored nested, but a settings file or a search box may need one flat table whose keys are **paths joined with dots**. Write `flattenTable(table, prefix = '')` that turns `{ a: 1, b: { c: 2, d: { e: 3 } } }` into `{ a: 1, 'b.c': 2, 'b.d.e': 3 }`. A value that is a plain nested object is flattened further. Any other value (number, string, boolean, `null`) is a leaf and is copied under its full dotted key. An empty nested table contributes nothing.
- **Input:** `table`, a plain object whose values are numbers, strings, booleans, `null` or further plain objects (no arrays); `prefix`, the dotted path so far (`''` at the top).
- **Output:** A flat object.
- **Constraints:** No key contains a dot. The function must call itself for nested tables.
- **Example:**

  ```text
  Input:  flattenTable({ a: 1, b: { c: 2, d: { e: 3 } } })
  Output: { a: 1, 'b.c': 2, 'b.d.e': 3 }
  Input:  flattenTable({ x: {} })
  Output: {}
  Input:  flattenTable({ p: { q: null } })
  Output: { 'p.q': null }
  ```

- **Explanation:** `a` is a leaf at the top, so its key stays `a`. `b` is a table: its entry `c` gets the path `b.c`, and inside `d` the entry `e` gets `b.d.e`. `null` is a value, not a table, so `p.q` is a leaf.
- **Hints:**
  - **Hint 1:** Each entry is one of two things: a leaf (copy it) or a nested table (the same job again on a smaller table).
  - **Hint 2:** `typeof value === 'object'` is also `true` for `null`, so rule `null` out separately.
  - **Hint 3:** For each `[key, value]` compute `fullKey`: the key itself when `prefix` is empty, otherwise `prefix + '.' + key`. If the value is a table, flatten it with `fullKey` as its prefix and copy its entries into the result. Otherwise store the leaf under `fullKey`.
- **Starter code:**

  ```js
  function flattenTable(table, prefix = '') {
    // TODO: copy leaves under dotted keys and flatten nested tables recursively
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Unflatten Dotted Keys

- **Difficulty:** Medium
- **Concepts:** splitting paths, creating nested levels, the inverse of Problem 48
- **Problem description:** Reverse Problem 48. Write `unflattenTable(flat)` that turns a flat table whose keys are dotted paths into a nested table: `{ a: 1, 'b.c': 2, 'b.d.e': 3 }` becomes `{ a: 1, b: { c: 2, d: { e: 3 } } }`. Split each key on `'.'` to get its path, create the missing levels as you walk, and store the value at the end of the path.
- **Input:** `flat`, a plain object whose keys are non-empty paths joined by dots.
- **Output:** A nested object.
- **Constraints:** No key is the prefix of another key (so `'a'` and `'a.b'` never appear together). Segments of a path are never empty and never `'__proto__'`.
- **Example:**

  ```text
  Input:  unflattenTable({ a: 1, 'b.c': 2, 'b.d.e': 3 })
  Output: { a: 1, b: { c: 2, d: { e: 3 } } }
  Input:  unflattenTable({ 'x.y': 1, 'x.z': 2 })
  Output: { x: { y: 1, z: 2 } }
  Input:  unflattenTable({})
  Output: {}
  ```

- **Explanation:** `'b.c'` splits into `['b', 'c']`: create `b`, then write `c` inside it. When `'b.d.e'` comes next, `b` already exists and is reused, and `d` is created inside it.
- **Hints:**
  - **Hint 1:** Each flat key is a path, and you wrote a function in Problem 38 that stores a value at a path.
  - **Hint 2:** `key.split('.')` turns `'b.d.e'` into `['b', 'd', 'e']`.
  - **Hint 3:** Start with `{}`. For each `[dottedKey, value]`, walk the path except its last segment, creating `{}` where a level is missing, then write the value under the last segment.
- **Starter code:**

  ```js
  function unflattenTable(flat) {
    // TODO: split each dotted key and store its value at that path in a nested table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Revenue Report by Category

- **Difficulty:** Medium
- **Concepts:** index, join, group and sort in one pipeline
- **Problem description:** An online shop has a **catalog** table from product code (`sku`) to `{ category, priceCents }`, and a list of **orders** `{ sku, quantity }`. Write `revenueReport(orders, catalog)` that returns an array of `[category, totalCents]` rows: for each category, the sum of `priceCents × quantity` over its orders. Orders whose `sku` is not in the catalog are ignored. Sort the rows by total descending, and by category name ascending when totals tie.
- **Input:** `orders`, an array of `{ sku, quantity }`; `catalog`, an object from sku to `{ category, priceCents }`.
- **Output:** An array of `[category, totalCents]` pairs, `[]` when there is nothing to report.
- **Constraints:** `0 <= orders.length <= 1000`. A sku may even be named `'constructor'`, and it is a product only if the catalog itself has it.
- **Example:**

  ```text
  Input:  catalog = { t1: { category: 'tea', priceCents: 300 }, t2: { category: 'tea', priceCents: 450 }, c1: { category: 'cake', priceCents: 600 } }
          orders  = [{ sku: 't1', quantity: 2 }, { sku: 'c1', quantity: 1 }, { sku: 'zz', quantity: 5 }, { sku: 't2', quantity: 1 }]
  Output: [['tea', 1050], ['cake', 600]]
  Input:  revenueReport([{ sku: 'zz', quantity: 1 }], {})
  Output: []
  ```

- **Explanation:** Two `t1` at 300 and one `t2` at 450 make 1050 for tea. The one `c1` makes 600 for cake. The order for `zz` is not in the catalog and is skipped. Tea (1050) ranks above cake (600).
- **Hints:**
  - **Hint 1:** Break it into stages: join each order to its catalog entry, total per category, then sort.
  - **Hint 2:** The catalog already is a table keyed by sku, so the join is one `Object.hasOwn` check plus one read. The totals table is Problem 25's shape.
  - **Hint 3:** After the loop, turn the totals into entries and sort them as in Problem 40: bigger total first, then the category name with `localeCompare`.
- **Starter code:**

  ```js
  function revenueReport(orders, catalog) {
    // TODO: join each order to the catalog, total per category, then sort the rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write a lookup that answers correctly for missing keys, falsy stored values and inherited names.
- [ ] I can build a table from an array of records, from pairs, and from two tables merged together.
- [ ] I can group items by a key, create each list before I push, and group in two levels.
- [ ] I can invert a mapping, and I know what is lost when two keys share a value.
- [ ] I can predict how keys are converted to strings and the order `Object.keys` returns.
- [ ] I can turn a table into an array of entries, sort it, and turn it back into an object.
- [ ] I can read and write along a path of keys in a nested table without crashing.
- [ ] I can choose between a null-prototype table, a plain table and an array of pairs for a given job.
- [ ] I can say when a table beats scanning a list, and give the cost of building it and of one lookup.
- [ ] I can trace a table by hand, one row per step, and match it to my code.

## Solutions and Explanations

### Solution 01: Weekday Name From Number

```js
const assert = require('node:assert/strict');

const weekdayNames = {
  1: 'Monday',
  2: 'Tuesday',
  3: 'Wednesday',
  4: 'Thursday',
  5: 'Friday',
  6: 'Saturday',
  7: 'Sunday',
};

function dayName(dayNumber) {
  return weekdayNames[dayNumber] ?? 'unknown';
}

assert.equal(dayName(1), 'Monday');
assert.equal(dayName(7), 'Sunday');
assert.equal(dayName(9), 'unknown');
assert.equal(dayName(0), 'unknown');
assert.equal(dayName(3.5), 'unknown'); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** The facts live in a table, built once outside the function, and the function only asks a question. Reading `weekdayNames[dayNumber]` turns the number into text (`3` becomes `'3'`) and finds the entry. A missing key reads as `undefined`, and `??` replaces exactly that with `'unknown'`. Adding a new case later means adding one line to the table, not another `if`.

**Dry run:**

| Step | Call | Key looked up | Entry found? | Returned |
|---|---|---|---|---|
| 1 | `dayName(3)` | `'3'` | yes, `'Wednesday'` | `'Wednesday'` |
| 2 | `dayName(9)` | `'9'` | no, so `undefined` | `'unknown'` |
| 3 | `dayName(3.5)` | `'3.5'` | no, so `undefined` | `'unknown'` |

**Time complexity:** O(1). One lookup, whatever the size of the table.

**Space complexity:** O(1) auxiliary. The table has seven fixed entries and is built once, not per call.

**Edge cases:** `0`, negative numbers and decimals have no entry. A number can never equal an inherited name such as `'toString'`, so `??` is safe here. With text typed by a user you would use `Object.hasOwn` instead (Problem 12).

**Additional test:** `dayName(3.5)` is `'unknown'` (also asserted above).

### Solution 02: Report Card Points

```js
const assert = require('node:assert/strict');

const gradePoints = { A: 4, B: 3, C: 2, D: 1, F: 0 };

function reportCardPoints(grades) {
  let total = 0;
  for (const grade of grades) {
    if (Object.hasOwn(gradePoints, grade)) {
      total += gradePoints[grade];
    }
  }
  return total;
}

assert.equal(reportCardPoints(['A', 'B', 'C']), 9);
assert.equal(reportCardPoints(['F', 'X', 'A']), 4);
assert.equal(reportCardPoints([]), 0);
assert.equal(reportCardPoints(['X']), 0);
assert.equal(reportCardPoints(['A', 'A', 'D']), 9); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** One loop and one lookup per grade, adding to a running total. The `Object.hasOwn` test skips letters that have no entry. Without it, `gradePoints['X']` would be `undefined`, and `total + undefined` is `NaN`, which would poison the whole sum. Note that `F` is in the table with the value 0, so it is present and adds 0, which is different from being absent.

**Dry run:** `grades = ['F', 'X', 'A']`.

| Step | `grade` | Table has the key? | Points added | `total` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | `'F'` | yes (value 0) | 0 | 0 |
| 2 | `'X'` | no, skipped | none | 0 |
| 3 | `'A'` | yes (value 4) | 4 | 4 |

**Time complexity:** O(n), where n is `grades.length`: one O(1) lookup per grade.

**Space complexity:** O(1) auxiliary. The table has five fixed entries, and `total` is one number.

**Edge cases:** An empty array returns 0. A list of only unknown letters returns 0. Lowercase letters are unknown because keys are case-sensitive.

**Additional test:** `['A', 'A', 'D']` gives 4 + 4 + 1 = 9 (also asserted above).

### Solution 03: Is the Key There

```js
const assert = require('node:assert/strict');

function hasKey(table, key) {
  return Object.hasOwn(table, key);
}

assert.equal(hasKey({ a: 1 }, 'a'), true);
assert.equal(hasKey({ a: 1 }, 'b'), false);
assert.equal(hasKey({ zero: 0, none: undefined }, 'zero'), true);
assert.equal(hasKey({ zero: 0, none: undefined }, 'none'), true);
assert.equal(hasKey({}, 'toString'), false);
assert.equal(hasKey(Object.create(null), 'a'), false); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** `Object.hasOwn(table, key)` answers exactly the question "was an entry with this key written on this table?". It never looks at the value, so a stored `0` or `undefined` cannot confuse it, and it ignores the inherited lines. It also works on tables made with `Object.create(null)`, which have no `hasOwnProperty` method of their own.

**Dry run:** `table = { zero: 0, none: undefined }`. The last two columns show the tempting wrong tests.

| `key` | `Object.hasOwn` (correct) | `table[key] !== undefined` | `Boolean(table[key])` |
|---|---|---|---|
| `'zero'` | `true` | `true` | `false` (wrong) |
| `'none'` | `true` | `false` (wrong) | `false` (wrong) |
| `'toString'` | `false` | `true` (wrong) | `true` (wrong) |
| `'other'` | `false` | `false` | `false` |

**Time complexity:** O(1) on average. One lookup.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty table gives `false` for every key. A key whose value is `undefined` still counts as present. Both `1` and `'1'` mean the same key, because keys are strings.

**Additional test:** `hasKey(Object.create(null), 'a')` is `false` (also asserted above).

### Solution 04: Read With a Fallback

```js
const assert = require('node:assert/strict');

function readOr(table, key, fallback) {
  if (Object.hasOwn(table, key)) {
    return table[key];
  }
  return fallback;
}

assert.equal(readOr({ qty: 0 }, 'qty', 5), 0);
assert.equal(readOr({}, 'qty', 5), 5);
assert.equal(readOr({ name: '' }, 'name', 'anonymous'), '');
assert.equal(readOr({}, 'toString', 'none'), 'none');
assert.equal(readOr({ flag: false }, 'flag', true), false);
assert.equal(readOr({ gone: null }, 'gone', 'x'), null); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** First ask whether the table itself has the key, then read. That makes the answer depend on the key and never on the stored value, so a legitimate `0`, `''`, `false` or `null` passes through untouched. `||` replaces every falsy value, `??` replaces `null` and `undefined`, and both let inherited names through.

**Dry run:** the three candidate ways on three calls.

| Call | `table[key] \|\| fallback` | `table[key] ?? fallback` | `hasOwn` version (ours) |
|---|---|---|---|
| `readOr({ qty: 0 }, 'qty', 5)` | `5` (wrong) | `0` | `0` |
| `readOr({ gone: null }, 'gone', 5)` | `5` | `5` | `null` (as stored) |
| `readOr({}, 'toString', 'none')` | a function (wrong) | a function (wrong) | `'none'` |

**Time complexity:** O(1) on average.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A stored `undefined` is returned as `undefined` (the key exists). A missing key with fallback `undefined` also returns `undefined`.

**Additional test:** `readOr({ gone: null }, 'gone', 'x')` is `null`, not `'x'` (also asserted above).

### Solution 05: Add or Update an Entry

```js
const assert = require('node:assert/strict');

function setEntry(table, key, value) {
  const alreadyThere = Object.hasOwn(table, key);
  table[key] = value;
  return alreadyThere ? 'updated' : 'added';
}

const table = {};
assert.equal(setEntry(table, 'a', 1), 'added');
assert.deepEqual(table, { a: 1 });
assert.equal(setEntry(table, 'a', 2), 'updated');
assert.deepEqual(table, { a: 2 });
assert.equal(setEntry(table, 'toString', 5), 'added');
assert.equal(table.toString, 5); // additional test: the own entry hides the inherited function
console.log('Solution 05: all tests passed');
```

**Approach:** The assignment `table[key] = value` is the same line of code for "add" and for "replace", so it cannot report which happened. We therefore ask the question first, store the answer in `alreadyThere`, then write, then report. If we asked after writing, the key would always exist and the answer would always be `'updated'`.

**Dry run:** the three calls on one table.

| Step | Call | `alreadyThere` | `table` after the write | Returned |
|---|---|---|---|---|
| 1 | `setEntry(table, 'a', 1)` | `false` | `{ a: 1 }` | `'added'` |
| 2 | `setEntry(table, 'a', 2)` | `true` | `{ a: 2 }` | `'updated'` |
| 3 | `setEntry(table, 'toString', 5)` | `false` | `{ a: 2, toString: 5 }` | `'added'` |

**Time complexity:** O(1) on average: one existence check and one write.

**Space complexity:** O(1) auxiliary. The table changes in place, so no copy is made. (The table may grow by one entry.)

**Edge cases:** Writing the same value again still reports `'updated'`. A value of `undefined` or `0` is stored like any other. Shadowing `toString` with a number is legal but unwise in real code.

**Additional test:** after step 3, `table.toString` is `5` instead of the inherited function (also asserted above).

### Solution 06: Remove and Report

```js
const assert = require('node:assert/strict');

function removeEntry(table, key) {
  if (!Object.hasOwn(table, key)) {
    return undefined;
  }
  const removed = table[key];
  delete table[key];
  return removed;
}

const cart = { tea: 2, cake: 1 };
assert.equal(removeEntry(cart, 'tea'), 2);
assert.deepEqual(cart, { cake: 1 });
assert.equal(removeEntry(cart, 'tea'), undefined);
assert.deepEqual(cart, { cake: 1 });
assert.equal(removeEntry(cart, 'toString'), undefined);
const zeroCart = { gift: 0 }; // additional test: a stored 0 is a real value
assert.equal(removeEntry(zeroCart, 'gift'), 0);
assert.deepEqual(zeroCart, {});
console.log('Solution 06: all tests passed');
```

**Approach:** `delete` throws the value away, so the value must be copied into a variable first. The `Object.hasOwn` guard comes before everything else. Without it, `removeEntry(cart, 'toString')` would copy the inherited function, `delete` would quietly do nothing, and the function would return that function as if it had been removed.

**Dry run:** `cart = { tea: 2, cake: 1 }`.

| Step | Call | Table has the key? | `removed` | `cart` after | Returned |
|---|---|---|---|---|---|
| 1 | `removeEntry(cart, 'tea')` | yes | 2 | `{ cake: 1 }` | 2 |
| 2 | `removeEntry(cart, 'tea')` | no | (not set) | `{ cake: 1 }` | `undefined` |
| 3 | `removeEntry(cart, 'toString')` | no (inherited only) | (not set) | `{ cake: 1 }` | `undefined` |

**Time complexity:** O(1) on average.

**Space complexity:** O(1) auxiliary. The table shrinks in place.

**Edge cases:** A stored `0` is returned as 0 and the entry is removed. A missing key leaves the table untouched. The empty table returns `undefined` for any key.

**Additional test:** `removeEntry({ gift: 0 }, 'gift')` returns `0` and leaves `{}` (also asserted above).

### Solution 07: Items Not on the Menu

```js
const assert = require('node:assert/strict');

function itemsMissingFromMenu(menu, order) {
  const missing = [];
  for (const item of order) {
    if (!Object.hasOwn(menu, item)) {
      missing.push(item);
    }
  }
  return missing;
}

assert.deepEqual(itemsMissingFromMenu({ tea: 3, cake: 5 }, ['tea', 'pie', 'cake', 'pie']), ['pie', 'pie']);
assert.deepEqual(itemsMissingFromMenu({ water: 0 }, ['water']), []);
assert.deepEqual(itemsMissingFromMenu({ tea: 3 }, ['toString', 'tea']), ['toString']);
assert.deepEqual(itemsMissingFromMenu({}, []), []);
assert.deepEqual(itemsMissingFromMenu({}, ['a', 'b']), ['a', 'b']); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** One pass over the order, one existence check per item. `Object.hasOwn` is the right test twice over: a free item (price 0) is still on the menu, which a truthiness test would get wrong, and `'toString'` is not on the menu even though reading it from a plain object does not give `undefined`.

**Dry run:** `menu = { tea: 3, cake: 5 }`, `order = ['tea', 'pie', 'cake', 'pie']`.

| Step | `item` | Menu has it? | `missing` after |
|---|---|---|---|
| start | | | `[]` |
| 1 | `'tea'` | yes | `[]` |
| 2 | `'pie'` | no | `['pie']` |
| 3 | `'cake'` | yes | `['pie']` |
| 4 | `'pie'` | no | `['pie', 'pie']` |

**Time complexity:** O(n), where n is `order.length`: n lookups at O(1) average each.

**Space complexity:** O(k) auxiliary, where k is the number of missing items (at most n). The menu and the order are not copied.

**Edge cases:** An empty order gives `[]`. An empty menu makes every item missing. Duplicate missing items are kept, as the statement asks.

**Additional test:** with an empty menu, `['a', 'b']` is entirely missing (also asserted above).

### Solution 08: Build a Phone Book

```js
const assert = require('node:assert/strict');

function buildPhoneBook(contacts) {
  const book = {};
  for (const contact of contacts) {
    book[contact.name] = contact.phone;
  }
  return book;
}

assert.deepEqual(
  buildPhoneBook([{ name: 'Ana', phone: '555-1' }, { name: 'Ben', phone: '555-2' }]),
  { Ana: '555-1', Ben: '555-2' },
);
assert.deepEqual(
  buildPhoneBook([{ name: 'Ana', phone: '555-1' }, { name: 'Ana', phone: '555-9' }]),
  { Ana: '555-9' },
);
assert.deepEqual(buildPhoneBook([]), {});
const book = buildPhoneBook([{ name: 'Cy', phone: '555-3' }]); // additional test: use the table
assert.equal(book['Cy'], '555-3');
assert.equal(book['Zed'], undefined);
console.log('Solution 08: all tests passed');
```

**Approach:** The name is what callers search by, so it becomes the key, and the phone is the answer, so it becomes the value. Writing `book[contact.name] = contact.phone` once per record builds the table in a single pass. Because one key holds one value, a repeated name simply replaces the earlier phone, which is exactly "the later record wins".

**Dry run:** contacts Ana/555-1, Ben/555-2, Ana/555-9.

| Step | `contact` | Write | `book` after |
|---|---|---|---|
| start | | | `{}` |
| 1 | Ana, 555-1 | `book['Ana'] = '555-1'` | `{ Ana: '555-1' }` |
| 2 | Ben, 555-2 | `book['Ben'] = '555-2'` | `{ Ana: '555-1', Ben: '555-2' }` |
| 3 | Ana, 555-9 | `book['Ana'] = '555-9'` | `{ Ana: '555-9', Ben: '555-2' }` |

**Time complexity:** O(n), where n is the number of contacts. Each write is O(1) on average.

**Space complexity:** O(m) auxiliary, where m is the number of distinct names (at most n). The input array is not changed.

**Edge cases:** An empty array gives `{}`. Duplicate names collapse into one entry. The phone strings are stored by value, so nothing is shared with the records.

**Additional test:** `book['Cy']` is `'555-3'` and an unknown name reads `undefined` (also asserted above).

### Solution 09: Translate a Sentence

```js
const assert = require('node:assert/strict');

function translateSentence(sentence, dictionary) {
  const words = sentence.split(' ');
  const translated = [];
  for (const word of words) {
    if (Object.hasOwn(dictionary, word)) {
      translated.push(dictionary[word]);
    } else {
      translated.push(word);
    }
  }
  return translated.join(' ');
}

assert.equal(translateSentence('good morning world', { good: 'bon', morning: 'matin' }), 'bon matin world');
assert.equal(translateSentence('', {}), '');
assert.equal(translateSentence('constructor tea', { tea: 'the' }), 'constructor the');
assert.equal(translateSentence('tea tea', { tea: 'the' }), 'the the');
assert.equal(translateSentence('hello', {}), 'hello'); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Split the sentence into words, decide for each word whether the dictionary owns it, and join the answers back with single spaces. `Object.hasOwn` keeps `'constructor'` from being "translated" into a function. The empty sentence splits into `['']` (one empty word), which the dictionary does not own, so it joins back into `''` with no special case.

**Dry run:** `sentence = 'good morning world'`, dictionary `{ good: 'bon', morning: 'matin' }`.

| Step | `word` | Dictionary has it? | Pushed | `translated` after |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | `'good'` | yes | `'bon'` | `['bon']` |
| 2 | `'morning'` | yes | `'matin'` | `['bon', 'matin']` |
| 3 | `'world'` | no | `'world'` | `['bon', 'matin', 'world']` |

The final `join(' ')` gives `'bon matin world'`.

**Time complexity:** O(n), where n is the number of characters in the sentence (splitting and joining touch every character; the lookups are O(1) average each).

**Space complexity:** O(n) auxiliary for the array of words and the translated array.

**Edge cases:** An empty sentence returns `''`. An empty dictionary returns the sentence unchanged. A word that is also a plain-object method name stays untouched.

**Additional test:** `translateSentence('hello', {})` is `'hello'` (also asserted above).

### Solution 10: Find the Key for a Value

```js
const assert = require('node:assert/strict');

function keyForValue(table, wanted) {
  for (const [key, value] of Object.entries(table)) {
    if (value === wanted) {
      return key;
    }
  }
  return null;
}

assert.equal(keyForValue({ a: 1, b: 2, c: 2 }, 2), 'b');
assert.equal(keyForValue({ a: 1 }, 5), null);
assert.equal(keyForValue({}, 1), null);
assert.equal(keyForValue({ z: 'x', 5: 'x' }, 'x'), '5');
assert.equal(keyForValue({ a: 2 }, '2'), null); // additional test: === keeps 2 and '2' apart
console.log('Solution 10: all tests passed');
```

**Approach:** A table is indexed by key, not by value, so there is no shortcut: look at the entries one by one until a value matches, then stop. Returning inside the loop makes the first match win, which follows the key order that `Object.entries` uses. (Problem 18 shows how to build the reverse table once so that later "value to key" questions cost one step.)

**Dry run:** `table = { a: 1, b: 2, c: 2 }`, `wanted = 2`.

| Step | `key` | `value` | `value === 2`? | Action |
|---|---|---|---|---|
| 1 | `'a'` | 1 | no | continue |
| 2 | `'b'` | 2 | yes | return `'b'` |

The entry `c` is never looked at.

**Time complexity:** O(n), where n is the number of entries. The worst case (no match) looks at every entry.

**Space complexity:** O(n) auxiliary, because `Object.entries` builds an array of all pairs. A `for...in` loop would avoid that array and use O(1).

**Edge cases:** An empty table returns `null`. `===` means `2` and `'2'` are different. When several entries match, the first in key order wins, and whole-number keys come first.

**Additional test:** `keyForValue({ a: 2 }, '2')` is `null` (also asserted above).

### Solution 11: Fix the Object Keys

```js
const assert = require('node:assert/strict');

function buildMarkTable(students, marks) {
  const table = {};
  for (let i = 0; i < students.length; i += 1) {
    table[students[i].id] = marks[i];
  }
  return table;
}

const students = [{ id: 'a1', name: 'Ana' }, { id: 'b2', name: 'Ben' }];
assert.deepEqual(buildMarkTable(students, [90, 75]), { a1: 90, b2: 75 });
assert.deepEqual(buildMarkTable([], []), {});
assert.deepEqual(Object.keys(buildMarkTable(students, [1, 2])), ['a1', 'b2']);
assert.deepEqual(buildMarkTable([{ id: 'x', name: 'Xi' }], [50]), { x: 50 }); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The bug is in the brackets. Whatever is inside them is converted to text, and a record turns into `'[object Object]'` for every student, so all writes landed on one key and the last one won. The fix is to use a piece of the record that is already good text and is unique: the `id`. The marks stay matched to students by position, as before.

**Dry run:** the two students and marks `[90, 75]`.

| Step | `i` | Key in the buggy line | Table after (buggy) | Key in the fixed line | Table after (fixed) |
|---|---|---|---|---|---|
| 1 | 0 | `'[object Object]'` | `{ '[object Object]': 90 }` | `'a1'` | `{ a1: 90 }` |
| 2 | 1 | `'[object Object]'` | `{ '[object Object]': 75 }` | `'b2'` | `{ a1: 90, b2: 75 }` |

**Time complexity:** O(n), where n is the number of students.

**Space complexity:** O(n) auxiliary for the table.

**Edge cases:** Empty arrays give `{}`. Distinct ids guarantee one entry per student; two students sharing an id would share an entry, and the later mark would win.

**Additional test:** one student with id `'x'` gives `{ x: 50 }` (also asserted above).

### Solution 12: Own, Inherited or Missing

```js
const assert = require('node:assert/strict');

function classifyKey(table, key) {
  if (Object.hasOwn(table, key)) {
    return 'own';
  }
  if (key in table) {
    return 'inherited';
  }
  return 'missing';
}

assert.equal(classifyKey({ tea: 3 }, 'tea'), 'own');
assert.equal(classifyKey({ tea: 3 }, 'constructor'), 'inherited');
assert.equal(classifyKey({ tea: 3 }, 'milk'), 'missing');
assert.equal(classifyKey(Object.create(null), 'constructor'), 'missing');
assert.equal(classifyKey({ a: undefined }, 'a'), 'own'); // additional test: an undefined value is still own
console.log('Solution 12: all tests passed');
```

**Approach:** The two questions overlap: everything own is also found by `in`, so ask the narrower question first. If the key is own we are done. If not, `in` can only be true because of inheritance. If both say no, nobody answers to the name. Asking `in` first would need an extra `hasOwn` test to split "own" from "inherited", so the order above is the shortest.

**Dry run:** table `{ tea: 3 }`, plus a table with no master object.

| Table | `key` | `Object.hasOwn` | `key in table` | Returned |
|---|---|---|---|---|
| `{ tea: 3 }` | `'tea'` | `true` | (not asked) | `'own'` |
| `{ tea: 3 }` | `'constructor'` | `false` | `true` | `'inherited'` |
| `{ tea: 3 }` | `'milk'` | `false` | `false` | `'missing'` |
| `Object.create(null)` | `'constructor'` | `false` | `false` | `'missing'` |

**Time complexity:** O(1) on average.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A key holding `undefined` is still own. A table with no master object can never produce `'inherited'`.

**Additional test:** `classifyKey({ a: undefined }, 'a')` is `'own'` (also asserted above).

### Solution 13: Pairs to Table

```js
const assert = require('node:assert/strict');

function tableFromPairs(pairs) {
  const table = {};
  for (const [key, value] of pairs) {
    table[key] = value;
  }
  return table;
}

assert.deepEqual(tableFromPairs([['a', 1], ['b', 2]]), { a: 1, b: 2 });
assert.deepEqual(tableFromPairs([['x', 1], ['x', 2]]), { x: 2 });
assert.deepEqual(tableFromPairs([[1, 'one'], ['1', 'uno']]), { 1: 'uno' });
assert.deepEqual(tableFromPairs([]), {});
assert.deepEqual(tableFromPairs([['k', undefined]]), { k: undefined }); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** `for (const [key, value] of pairs)` unpacks every two-item pair into two variables, and `table[key] = value` writes the entry. This is the loop that `Object.fromEntries` runs for you. Because a key holds one value, a repeated key is overwritten by the later pair, and because keys become strings, the number `1` and the text `'1'` land on the same entry.

**Dry run:** `pairs = [['x', 1], ['x', 2], [1, 'one'], ['1', 'uno']]`.

| Step | `key` | `value` | `table` after |
|---|---|---|---|
| start | | | `{}` |
| 1 | `'x'` | 1 | `{ x: 1 }` |
| 2 | `'x'` | 2 | `{ x: 2 }` |
| 3 | `1` | `'one'` | `{ '1': 'one', x: 2 }` (the key is the text `'1'`) |
| 4 | `'1'` | `'uno'` | `{ '1': 'uno', x: 2 }` |

**Time complexity:** O(n), where n is the number of pairs.

**Space complexity:** O(m) auxiliary, where m is the number of distinct keys (at most n).

**Edge cases:** An empty list gives `{}`. A stored `undefined` is kept as an entry. Whole-number keys are listed first when printing, even though `x` was written earlier.

**Additional test:** `[['k', undefined]]` gives a table that has the key `k` (also asserted above).

### Solution 14: Sorted Entries

```js
const assert = require('node:assert/strict');

function entriesSortedByKey(table) {
  const entries = Object.entries(table);
  entries.sort((first, second) => first[0].localeCompare(second[0]));
  return entries;
}

assert.deepEqual(entriesSortedByKey({ pear: 3, apple: 5, fig: 1 }), [['apple', 5], ['fig', 1], ['pear', 3]]);
assert.deepEqual(entriesSortedByKey({ b: 1, a: 2 }), [['a', 2], ['b', 1]]);
assert.deepEqual(entriesSortedByKey({}), []);
const original = { pear: 3, apple: 5 }; // additional test: the table keeps its own order
entriesSortedByKey(original);
assert.deepEqual(Object.keys(original), ['pear', 'apple']);
console.log('Solution 14: all tests passed');
```

**Approach:** An object has no sorting tool, so move the data to an array, where sorting exists. `Object.entries` creates a new array of `[key, value]` pairs, and the comparator looks at index 0 of each pair (the key). Sorting changes only that new array, never the table, so callers keep the original untouched.

**Dry run:** `table = { pear: 3, apple: 5, fig: 1 }`.

| Step | State |
|---|---|
| 1. `Object.entries(table)` | `[['pear', 3], ['apple', 5], ['fig', 1]]` |
| 2. keys the comparator looks at | `'pear'`, `'apple'`, `'fig'` |
| 3. after `sort` by key | `[['apple', 5], ['fig', 1], ['pear', 3]]` |
| 4. `table` itself | unchanged: still `{ pear: 3, apple: 5, fig: 1 }` |

**Time complexity:** O(m log m), where m is the number of entries: building the array is O(m) and sorting dominates.

**Space complexity:** O(m) auxiliary for the array of pairs.

**Edge cases:** An empty table gives `[]`. A single entry gives a one-item array. `localeCompare` orders `'apple'` before `'Banana'`, unlike a plain `<` comparison, which puts capital letters first.

**Additional test:** after the call, `Object.keys(original)` is still `['pear', 'apple']` (also asserted above).

### Solution 15: Key Order Surprise

```js
const assert = require('node:assert/strict');

function orderText(table) {
  const pieces = Object.entries(table).map(([key, value]) => key + '=' + value);
  return pieces.join(', ');
}

assert.equal(orderText({ b: 1, 2: 'x', a: 2, 1: 'y' }), '1=y, 2=x, b=1, a=2');
assert.equal(orderText({ z: 1, 10: 'a', 9: 'b' }), '9=b, 10=a, z=1');
assert.equal(orderText({}), '');
assert.equal(orderText({ '01': 'a', 1: 'b' }), '1=b, 01=a'); // additional test: '01' is not a whole number
assert.equal(orderText({ '-1': 'n', 0: 'z' }), '0=z, -1=n');
console.log('Solution 15: all tests passed');
```

**Approach:** The task is to report the order, not to create it, so the code does nothing clever: `Object.entries` already yields the entries in the engine's order, `map` writes each as `key=value`, and `join` glues the pieces. The learning is in the prediction. Whole-number keys form the first group in ascending numeric order. Every other key, including `'01'` and `'-1'`, which are not plain whole numbers, forms the second group in the order written.

**Dry run:** `table = { b: 1, 2: 'x', a: 2, 1: 'y' }`, keys written in the order `b`, `2`, `a`, `1`.

| Key | Whole number? | Group | Position in the listing |
|---|---|---|---|
| `'b'` | no | second (written order) | 3rd |
| `'2'` | yes | first (ascending) | 2nd |
| `'a'` | no | second (written order) | 4th |
| `'1'` | yes | first (ascending) | 1st |

Reading the listing top to bottom gives `1=y, 2=x, b=1, a=2`.

**Time complexity:** O(m), where m is the number of entries.

**Space complexity:** O(m) auxiliary for the entries array, the pieces array and the result text.

**Edge cases:** An empty table gives `''`. `'9'` comes before `'10'` because the order is numeric. A value that is an object would print as `[object Object]`, since `+` turns it into text.

**Additional test:** `{ '01': 'a', 1: 'b' }` gives `'1=b, 01=a'`, because `'01'` has a leading zero and is an ordinary text key (also asserted above).

### Solution 16: Nested Lookup With a Default

```js
const assert = require('node:assert/strict');

function priceAtStore(catalog, store, item) {
  if (!Object.hasOwn(catalog, store)) {
    return null;
  }
  const storePrices = catalog[store];
  if (!Object.hasOwn(storePrices, item)) {
    return null;
  }
  return storePrices[item];
}

const catalog = { Lyon: { tea: 3, cake: 6, water: 0 }, Paris: { tea: 4 } };
assert.equal(priceAtStore(catalog, 'Lyon', 'cake'), 6);
assert.equal(priceAtStore(catalog, 'Paris', 'cake'), null);
assert.equal(priceAtStore(catalog, 'Nice', 'tea'), null);
assert.equal(priceAtStore(catalog, 'toString', 'tea'), null);
assert.equal(priceAtStore(catalog, 'Lyon', 'toString'), null);
assert.equal(priceAtStore(catalog, 'Lyon', 'water'), 0); // additional test: a price of 0 is real
console.log('Solution 16: all tests passed');
```

**Approach:** A nested lookup is two lookups in a row, and each one can miss. We guard both. The outer check protects the inner read: if the store is missing, `catalog[store]` would be `undefined` and `Object.hasOwn(undefined, item)` would crash, so we return before touching it. The inner check then separates "this store sells it" from "this store does not", and it also keeps an item named `'toString'` from returning a function.

**Dry run:** `catalog = { Lyon: { tea: 3, cake: 6, water: 0 }, Paris: { tea: 4 } }`.

| Step | Call | Catalog has store? | Store table has item? | Returned |
|---|---|---|---|---|
| 1 | `('Lyon', 'cake')` | yes | yes | 6 |
| 2 | `('Paris', 'cake')` | yes | no | `null` |
| 3 | `('Nice', 'tea')` | no | (not asked) | `null` |
| 4 | `('Lyon', 'water')` | yes | yes | 0 |

**Time complexity:** O(1) on average: two lookups.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing store, a missing item and an inherited name all return `null`. A stored price of 0 is returned as 0.

**Additional test:** `priceAtStore(catalog, 'Lyon', 'water')` is `0` (also asserted above).

### Solution 17: Index Records by Id

```js
const assert = require('node:assert/strict');

function indexById(records) {
  const index = {};
  for (const record of records) {
    index[record.id] = record;
  }
  return index;
}

const records = [{ id: 'u1', name: 'Ana' }, { id: 'u2', name: 'Ben' }];
const index = indexById(records);
assert.deepEqual(Object.keys(index), ['u1', 'u2']);
assert.equal(index['u2'].name, 'Ben');
assert.equal(index['u2'], records[1]); // the very same object, not a copy
assert.deepEqual(indexById([]), {});
index['u1'].name = 'Anna'; // additional test: a change through the table shows in the array
assert.equal(records[0].name, 'Anna');
console.log('Solution 17: all tests passed');
```

**Approach:** Choose the field you search by (`id`) as the key and keep the whole record as the value. One pass writes one entry per record. Writing `index[record.id] = record` stores an arrow to the record, so the table and the array both lead to the same objects. That is cheap in memory, and it means an update made through either path is visible through the other.

**Dry run:** the two records above.

| Step | `record` | Write | `index` after |
|---|---|---|---|
| start | | | `{}` |
| 1 | `{ id: 'u1', name: 'Ana' }` | `index['u1'] = record` | `{ u1: <Ana's record> }` |
| 2 | `{ id: 'u2', name: 'Ben' }` | `index['u2'] = record` | `{ u1: <Ana's record>, u2: <Ben's record> }` |

**Time complexity:** O(n), where n is the number of records. Each later lookup is O(1) on average.

**Space complexity:** O(n) auxiliary for the table's entries. The records themselves are not copied.

**Edge cases:** An empty array gives `{}`. With duplicate ids the later record would replace the earlier one (Problem 22 handles that choice).

**Additional test:** after `index['u1'].name = 'Anna'`, `records[0].name` is `'Anna'` (also asserted above).

### Solution 18: Invert a Mapping

```js
const assert = require('node:assert/strict');

function invertMapping(table) {
  const inverse = {};
  for (const [key, value] of Object.entries(table)) {
    inverse[value] = key;
  }
  return inverse;
}

assert.deepEqual(invertMapping({ FR: 'France', DE: 'Germany' }), { France: 'FR', Germany: 'DE' });
assert.deepEqual(invertMapping({}), {});
assert.deepEqual(invertMapping(invertMapping({ a: 'x', b: 'y' })), { a: 'x', b: 'y' });
const original = { a: 'x' }; // additional test: the input is not changed
invertMapping(original);
assert.deepEqual(original, { a: 'x' });
console.log('Solution 18: all tests passed');
```

**Approach:** Go through the entries once and write each one backwards: the old value becomes the new key, the old key becomes the new value. After that, the question "which key had this value?" is a one-step lookup instead of the scan from Problem 10. This only works cleanly because the values are distinct. If two keys shared a value, the second write would replace the first (Problem 23 handles that).

**Dry run:** `table = { FR: 'France', DE: 'Germany' }`.

| Step | `key` | `value` | Write | `inverse` after |
|---|---|---|---|---|
| start | | | | `{}` |
| 1 | `'FR'` | `'France'` | `inverse['France'] = 'FR'` | `{ France: 'FR' }` |
| 2 | `'DE'` | `'Germany'` | `inverse['Germany'] = 'DE'` | `{ France: 'FR', Germany: 'DE' }` |

**Time complexity:** O(m), where m is the number of entries.

**Space complexity:** O(m) auxiliary for the new table (plus the temporary array from `Object.entries`).

**Edge cases:** An empty table gives `{}`. Values are used as keys, so they must be text-like. A number value would become a string key.

**Additional test:** the input table is untouched after the call (also asserted above).

### Solution 19: Group Words by First Letter

```js
const assert = require('node:assert/strict');

function groupByFirstLetter(words) {
  const groups = {};
  for (const word of words) {
    const letter = word[0];
    if (!Object.hasOwn(groups, letter)) {
      groups[letter] = [];
    }
    groups[letter].push(word);
  }
  return groups;
}

assert.deepEqual(groupByFirstLetter(['kiwi', 'lime', 'kale', 'lemon']), { k: ['kiwi', 'kale'], l: ['lime', 'lemon'] });
assert.deepEqual(groupByFirstLetter(['plum']), { p: ['plum'] });
assert.deepEqual(groupByFirstLetter([]), {});
assert.deepEqual(groupByFirstLetter(['a', 'b', 'a']), { a: ['a', 'a'], b: ['b'] }); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Each key owns a list, and a list must exist before anything can be pushed to it. So for every word we read its first letter, create the empty list the first time that letter shows up, and then push. Because we walk the words in input order, every list ends up in input order too.

**Dry run:** `words = ['kiwi', 'lime', 'kale', 'lemon']`.

| Step | `word` | `letter` | Had the key? | `groups` after |
|---|---|---|---|---|
| start | | | | `{}` |
| 1 | `'kiwi'` | `'k'` | no, create `[]` | `{ k: ['kiwi'] }` |
| 2 | `'lime'` | `'l'` | no, create `[]` | `{ k: ['kiwi'], l: ['lime'] }` |
| 3 | `'kale'` | `'k'` | yes | `{ k: ['kiwi', 'kale'], l: ['lime'] }` |
| 4 | `'lemon'` | `'l'` | yes | `{ k: ['kiwi', 'kale'], l: ['lime', 'lemon'] }` |

**Time complexity:** O(n), where n is the number of words.

**Space complexity:** O(n) auxiliary: the lists together hold n words.

**Edge cases:** An empty input gives `{}`. A single-letter word is its own first letter. Words are assumed non-empty, because `''[0]` is `undefined`.

**Additional test:** `['a', 'b', 'a']` gives `{ a: ['a', 'a'], b: ['b'] }` (also asserted above).

### Solution 20: Pick Some Keys

```js
const assert = require('node:assert/strict');

function pickKeys(table, keys) {
  const picked = {};
  for (const key of keys) {
    if (Object.hasOwn(table, key)) {
      picked[key] = table[key];
    }
  }
  return picked;
}

assert.deepEqual(pickKeys({ a: 1, b: 2, c: 3 }, ['a', 'c', 'z']), { a: 1, c: 3 });
assert.deepEqual(pickKeys({ a: 1 }, ['toString']), {});
assert.deepEqual(pickKeys({ n: 0 }, ['n']), { n: 0 });
assert.deepEqual(pickKeys({ a: 1 }, []), {});
const source = { a: 1, b: 2 }; // additional test: the source keeps all its entries
pickKeys(source, ['a']);
assert.deepEqual(source, { a: 1, b: 2 });
console.log('Solution 20: all tests passed');
```

**Approach:** Loop over the requested keys, because that list is usually shorter than the table. For each one, copy the entry only if the table itself has it. That skips missing keys without creating `undefined` entries, and skips inherited names such as `toString`. The new table is a separate object, so the original is never changed.

**Dry run:** `table = { a: 1, b: 2, c: 3 }`, `keys = ['a', 'c', 'z']`.

| Step | `key` | Table has it? | `picked` after |
|---|---|---|---|
| start | | | `{}` |
| 1 | `'a'` | yes | `{ a: 1 }` |
| 2 | `'c'` | yes | `{ a: 1, c: 3 }` |
| 3 | `'z'` | no, skipped | `{ a: 1, c: 3 }` |

**Time complexity:** O(k), where k is `keys.length`: one lookup per requested key.

**Space complexity:** O(k) auxiliary for the new table.

**Edge cases:** No requested keys gives `{}`. A requested key repeated twice is simply written twice with the same value. The result lists whole-number keys first, as always.

**Additional test:** the source table is unchanged after the call (also asserted above).

### Solution 21: Group Words by Length

```js
const assert = require('node:assert/strict');

function groupByLength(words) {
  const groups = {};
  for (const word of words) {
    const length = word.length;
    if (!Object.hasOwn(groups, length)) {
      groups[length] = [];
    }
    groups[length].push(word);
  }
  return groups;
}

assert.deepEqual(groupByLength(['cat', 'apple', 'dog', 'plum']), { 3: ['cat', 'dog'], 4: ['plum'], 5: ['apple'] });
assert.deepEqual(groupByLength(['', 'a']), { 0: [''], 1: ['a'] });
assert.deepEqual(groupByLength([]), {});
assert.deepEqual(Object.keys(groupByLength(['apple', 'cat'])), ['3', '5']); // additional test: ascending, not written order
console.log('Solution 21: all tests passed');
```

**Approach:** The only difference from grouping by first letter is the expression that produces the key: `word.length`. A number used in brackets turns into text, so the key for a 3-letter word is `'3'`, and both `Object.hasOwn(groups, 3)` and `groups[3]` find it. We still create the list on first sight and then push.

**Dry run:** `words = ['cat', 'apple', 'dog', 'plum']`.

| Step | `word` | `length` | Had the key? | `groups` after |
|---|---|---|---|---|
| start | | | | `{}` |
| 1 | `'cat'` | 3 | no, create `[]` | `{ 3: ['cat'] }` |
| 2 | `'apple'` | 5 | no, create `[]` | `{ 3: ['cat'], 5: ['apple'] }` |
| 3 | `'dog'` | 3 | yes | `{ 3: ['cat', 'dog'], 5: ['apple'] }` |
| 4 | `'plum'` | 4 | no, create `[]` | `{ 3: [...], 4: ['plum'], 5: [...] }` (listed 3, 4, 5) |

**Time complexity:** O(n), where n is the number of words.

**Space complexity:** O(n) auxiliary for the lists.

**Edge cases:** The empty string has length 0, so it lives under the key `'0'`. Because every key is a whole number, the listing order is ascending whatever the input order.

**Additional test:** `Object.keys(groupByLength(['apple', 'cat']))` is `['3', '5']` (also asserted above).

### Solution 22: Keep the First Record per Id

```js
const assert = require('node:assert/strict');

function indexKeepFirst(records) {
  const index = {};
  for (const record of records) {
    if (!Object.hasOwn(index, record.id)) {
      index[record.id] = record;
    }
  }
  return index;
}

const records = [
  { id: 'a', note: 'first' },
  { id: 'b', note: 'only' },
  { id: 'a', note: 'second' },
];
const index = indexKeepFirst(records);
assert.deepEqual(index, { a: { id: 'a', note: 'first' }, b: { id: 'b', note: 'only' } });
assert.equal(index['a'], records[0]); // the very same first record
assert.deepEqual(indexKeepFirst([]), {});
assert.equal(indexKeepFirst([{ id: 'x', n: 1 }, { id: 'x', n: 2 }, { id: 'x', n: 3 }])['x'].n, 1); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** A plain write always lets the last record win, because a key holds one value and writing again replaces it. To make the first win, we write only when the key is not there yet. The check must come before the write, and it must be `Object.hasOwn` on the id, since an id might equal an inherited name.

**Dry run:** the three records above.

| Step | `record.id` | Table has it? | Action | `index` keys after |
|---|---|---|---|---|
| 1 | `'a'` (note `first`) | no | store | `a` |
| 2 | `'b'` (note `only`) | no | store | `a`, `b` |
| 3 | `'a'` (note `second`) | yes | skip | `a`, `b` |

**Time complexity:** O(n), where n is the number of records.

**Space complexity:** O(m) auxiliary, where m is the number of distinct ids.

**Edge cases:** An empty array gives `{}`. If every record has the same id, only the first remains.

**Additional test:** three records with id `'x'` leave the one with `n: 1` (also asserted above).

### Solution 23: Invert With Collisions

```js
const assert = require('node:assert/strict');

function invertToLists(table) {
  const inverse = {};
  for (const [key, value] of Object.entries(table)) {
    if (!Object.hasOwn(inverse, value)) {
      inverse[value] = [];
    }
    inverse[value].push(key);
  }
  return inverse;
}

assert.deepEqual(
  invertToLists({ monday: 'gym', tuesday: 'work', wednesday: 'gym' }),
  { gym: ['monday', 'wednesday'], work: ['tuesday'] },
);
assert.deepEqual(invertToLists({ a: 'x', b: 'y' }), { x: ['a'], y: ['b'] });
assert.deepEqual(invertToLists({}), {});
assert.deepEqual(invertToLists({ b: 'v', 2: 'v', 1: 'v' }), { v: ['1', '2', 'b'] }); // additional test: entry order
console.log('Solution 23: all tests passed');
```

**Approach:** This combines two moves you know. Inverting swaps the roles of key and value, and grouping keeps a list per key. So the old value is the group name, and the old keys are the members. Every old key is pushed exactly once, so nothing is lost, which is the point of using lists.

**Dry run:** `table = { monday: 'gym', tuesday: 'work', wednesday: 'gym' }`.

| Step | `key` | `value` | Had `value` as a key? | `inverse` after |
|---|---|---|---|---|
| start | | | | `{}` |
| 1 | `'monday'` | `'gym'` | no, create `[]` | `{ gym: ['monday'] }` |
| 2 | `'tuesday'` | `'work'` | no, create `[]` | `{ gym: ['monday'], work: ['tuesday'] }` |
| 3 | `'wednesday'` | `'gym'` | yes | `{ gym: ['monday', 'wednesday'], work: ['tuesday'] }` |

**Time complexity:** O(m), where m is the number of entries.

**Space complexity:** O(m) auxiliary: all m keys end up in lists.

**Edge cases:** An empty table gives `{}`. The order inside each list follows `Object.entries`, which lists whole-number keys first.

**Additional test:** `{ b: 'v', 2: 'v', 1: 'v' }` gives `{ v: ['1', '2', 'b'] }` (also asserted above).

### Solution 24: Names by Department, Sorted

```js
const assert = require('node:assert/strict');

function namesByDepartment(employees) {
  const groups = {};
  for (const employee of employees) {
    if (!Object.hasOwn(groups, employee.department)) {
      groups[employee.department] = [];
    }
    groups[employee.department].push(employee.name);
  }
  for (const names of Object.values(groups)) {
    names.sort((first, second) => first.localeCompare(second));
  }
  return groups;
}

const employees = [
  { name: 'Zoe', department: 'Sales' },
  { name: 'Amir', department: 'IT' },
  { name: 'Bea', department: 'Sales' },
  { name: 'Cal', department: 'IT' },
];
assert.deepEqual(namesByDepartment(employees), { Sales: ['Bea', 'Zoe'], IT: ['Amir', 'Cal'] });
assert.deepEqual(namesByDepartment([]), {});
assert.deepEqual(namesByDepartment([{ name: 'Solo', department: 'Ops' }]), { Ops: ['Solo'] });
assert.deepEqual(namesByDepartment([{ name: 'b', department: 'X' }, { name: 'a', department: 'X' }]), { X: ['a', 'b'] }); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Two separate stages keep the code simple. Stage one is the usual grouping. Stage two visits every finished list once and sorts it. Sorting at the end is cheaper than keeping each list ordered while inserting. `Object.values(groups)` hands over the lists themselves (not copies), so `sort` changes them in place.

**Dry run:** the four employees above.

| Stage | Step | State of `groups` |
|---|---|---|
| gather | `Zoe`, Sales | `{ Sales: ['Zoe'] }` |
| gather | `Amir`, IT | `{ Sales: ['Zoe'], IT: ['Amir'] }` |
| gather | `Bea`, Sales | `{ Sales: ['Zoe', 'Bea'], IT: ['Amir'] }` |
| gather | `Cal`, IT | `{ Sales: ['Zoe', 'Bea'], IT: ['Amir', 'Cal'] }` |
| sort | list `['Zoe', 'Bea']` | becomes `['Bea', 'Zoe']` |
| sort | list `['Amir', 'Cal']` | stays `['Amir', 'Cal']` |

**Time complexity:** O(n log n) in the worst case, where n is the number of employees: grouping is O(n), and sorting lists whose total length is n costs at most O(n log n).

**Space complexity:** O(n) auxiliary for the lists.

**Edge cases:** An empty input gives `{}`. A department with one employee has a one-item list, which `sort` leaves alone.

**Additional test:** two names added as `b`, `a` come out as `['a', 'b']` (also asserted above).

### Solution 25: Spending by Category

```js
const assert = require('node:assert/strict');

function totalByCategory(expenses) {
  const totals = {};
  for (const expense of expenses) {
    const soFar = Object.hasOwn(totals, expense.category) ? totals[expense.category] : 0;
    totals[expense.category] = soFar + expense.cents;
  }
  return totals;
}

assert.deepEqual(
  totalByCategory([
    { category: 'food', cents: 500 },
    { category: 'rent', cents: 80000 },
    { category: 'food', cents: 250 },
  ]),
  { food: 750, rent: 80000 },
);
assert.deepEqual(totalByCategory([{ category: 'constructor', cents: 100 }]), { constructor: 100 });
assert.deepEqual(totalByCategory([]), {});
assert.deepEqual(totalByCategory([{ category: 'toString', cents: 5 }, { category: 'toString', cents: 7 }]), { toString: 12 }); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** The value for each category is a number, and each expense updates it: read the total so far, add the cents, write it back. The total so far is 0 when the category is new. We decide "new" with `Object.hasOwn`, because `totals['constructor'] ?? 0` would produce the inherited function, and `function + 100` turns into a long piece of text instead of a number. (Counting how often things appear has its own topic, Frequency Counters. Here we add amounts.)

**Dry run:** the three expenses above.

| Step | `category` | Table has it? | `soFar` | Written | `totals` after |
|---|---|---|---|---|---|
| start | | | | | `{}` |
| 1 | `'food'` | no | 0 | 500 | `{ food: 500 }` |
| 2 | `'rent'` | no | 0 | 80000 | `{ food: 500, rent: 80000 }` |
| 3 | `'food'` | yes | 500 | 750 | `{ food: 750, rent: 80000 }` |

**Time complexity:** O(n), where n is the number of expenses.

**Space complexity:** O(c) auxiliary, where c is the number of distinct categories.

**Edge cases:** An empty list gives `{}`. A category named after an inherited member (`'constructor'`, `'toString'`) works because the check is `hasOwn`. Using whole cents avoids floating-point rounding such as `0.1 + 0.2`.

**Additional test:** two `toString` expenses of 5 and 7 give `{ toString: 12 }` (also asserted above).

### Solution 26: Filter an Object by Value

```js
const assert = require('node:assert/strict');

function pricesAbove(prices, limit) {
  const keptPairs = Object.entries(prices).filter((pair) => pair[1] > limit);
  return Object.fromEntries(keptPairs);
}

assert.deepEqual(pricesAbove({ tea: 3, cake: 6, pie: 9 }, 5), { cake: 6, pie: 9 });
assert.deepEqual(pricesAbove({ tea: 3 }, 3), {});
assert.deepEqual(pricesAbove({ tea: 3, cake: 6 }, -1), { tea: 3, cake: 6 });
assert.deepEqual(pricesAbove({}, 0), {});
const original = { tea: 3, cake: 6 }; // additional test: the input is not changed
pricesAbove(original, 4);
assert.deepEqual(original, { tea: 3, cake: 6 });
console.log('Solution 26: all tests passed');
```

**Approach:** Arrays have the tools (`filter`), so move the data into an array and back. `Object.entries` makes the pairs, `filter` keeps the pairs whose price (index 1) is above the limit, and `Object.fromEntries` rebuilds an object from the survivors in the same order. Nothing touches the input, because every step makes a new array or a new object.

**Dry run:** `prices = { tea: 3, cake: 6, pie: 9 }`, `limit = 5`.

| Stage | Result |
|---|---|
| `Object.entries(prices)` | `[['tea', 3], ['cake', 6], ['pie', 9]]` |
| filter: `3 > 5`? | no, `['tea', 3]` is dropped |
| filter: `6 > 5`? | yes, `['cake', 6]` is kept |
| filter: `9 > 5`? | yes, `['pie', 9]` is kept |
| `Object.fromEntries([['cake', 6], ['pie', 9]])` | `{ cake: 6, pie: 9 }` |

**Time complexity:** O(m), where m is the number of entries: one pass to list, one to filter, one to rebuild.

**Space complexity:** O(m) auxiliary for the temporary arrays and the result.

**Edge cases:** An empty table gives `{}`. A limit equal to a price drops that entry (strictly greater). Values that are not numbers would compare unpredictably, so the problem promises numbers.

**Additional test:** the input still has both entries after the call (also asserted above).

### Solution 27: Case-Insensitive Glossary

```js
const assert = require('node:assert/strict');

function normalizeTerm(term) {
  return term.trim().toLowerCase();
}

function buildGlossary(entries) {
  const glossary = {};
  for (const [term, definition] of entries) {
    glossary[normalizeTerm(term)] = definition;
  }
  return glossary;
}

function lookupTerm(glossary, term) {
  const key = normalizeTerm(term);
  if (Object.hasOwn(glossary, key)) {
    return glossary[key];
  }
  return 'unknown term';
}

const glossary = buildGlossary([['API', 'Application programming interface'], ['  Cache ', 'Fast storage']]);
assert.equal(normalizeTerm('  Hello '), 'hello');
assert.equal(lookupTerm(glossary, 'api'), 'Application programming interface');
assert.equal(lookupTerm(glossary, ' CACHE'), 'Fast storage');
assert.equal(lookupTerm(glossary, 'bug'), 'unknown term');
assert.equal(lookupTerm(glossary, 'constructor'), 'unknown term');
assert.equal(lookupTerm(buildGlossary([['Web', 'first'], ['WEB', 'second']]), 'web'), 'second'); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Keys are compared exactly, so `'API'` and `'api'` would be different keys. The cure is to turn every term into one standard form, its **normalized** form, in one function, and to use that same function for storing and for looking up. If the two sides ever used different rules, a stored term could never be found. After normalizing, the usual `Object.hasOwn` check protects against inherited names.

**Dry run:**

| Step | Action | `glossary` or result |
|---|---|---|
| 1 | store `'API'` | key `normalizeTerm('API')` = `'api'` |
| 2 | store `'  Cache '` | key `normalizeTerm('  Cache ')` = `'cache'` |
| 3 | look up `' CACHE'` | key `'cache'` is own, so `'Fast storage'` |
| 4 | look up `'bug'` | key `'bug'` is not own, so `'unknown term'` |
| 5 | look up `'constructor'` | not own (inherited only), so `'unknown term'` |

**Time complexity:** O(n · L) to build, where n is the number of entries and L the longest term, because trimming and lowercasing touch each character. A lookup is O(L).

**Space complexity:** O(n) auxiliary for the glossary.

**Edge cases:** Terms that differ only in case or outer spaces share one entry, and the later definition replaces the earlier one. An empty term normalizes to `''`, which is a valid key.

**Additional test:** `'Web'` then `'WEB'` leaves the definition `'second'` (also asserted above).

### Solution 28: A Dictionary That Accepts Any Word

```js
const assert = require('node:assert/strict');

function wordLengthTable(words) {
  const table = Object.create(null);
  for (const word of words) {
    table[word] = word.length;
  }
  return table;
}

const table = wordLengthTable(['tea', 'constructor', '__proto__', 'toString']);
assert.equal(table['tea'], 3);
assert.equal(table['constructor'], 11);
assert.equal(table['__proto__'], 9);
assert.equal(table['toString'], 8);
assert.deepEqual(Object.keys(table), ['tea', 'constructor', '__proto__', 'toString']);
assert.equal(wordLengthTable(['tea'])['valueOf'], undefined);
assert.deepEqual(Object.keys(wordLengthTable([])), []);
const plain = {}; // additional test: what the plain object would have done
plain['__proto__'] = 9;
assert.deepEqual(Object.keys(plain), []);
console.log('Solution 28: all tests passed');
```

**Approach:** `Object.create(null)` makes an empty object that has no master object, so there are no inherited names to collide with, and `'__proto__'` is an ordinary key. The loop is the usual one. The only change from a normal table is how it was created. A reader gets `undefined` for any word that was never added, including `valueOf` and `constructor`.

**Dry run:** `words = ['tea', '__proto__']`.

| Step | `word` | Write | `table` after |
|---|---|---|---|
| start | | | empty table, no master object |
| 1 | `'tea'` | `table['tea'] = 3` | `{ tea: 3 }` |
| 2 | `'__proto__'` | `table['__proto__'] = 9` | `{ tea: 3, __proto__: 9 }` (an ordinary entry) |

With a plain `{}`, step 2 would not have created an entry at all (the last assertion shows `Object.keys(plain)` is empty).

**Time complexity:** O(n), where n is the number of words.

**Space complexity:** O(m) auxiliary, where m is the number of distinct words.

**Edge cases:** An empty list gives an empty table. Repeated words are written again with the same length. The result has no `hasOwnProperty` method, so test keys with `Object.hasOwn(table, key)`.

**Additional test:** a plain object silently ignores the write to `'__proto__'` (also asserted above).

### Solution 29: Settings Fallback Chain

```js
const assert = require('node:assert/strict');

function resolveSetting(name, userSettings, teamSettings, defaults) {
  const tablesInPriorityOrder = [userSettings, teamSettings, defaults];
  for (const table of tablesInPriorityOrder) {
    if (Object.hasOwn(table, name)) {
      return table[name];
    }
  }
  return undefined;
}

const user = { theme: 'dark' };
const team = { theme: 'light', size: 14 };
const defaults = { theme: 'light', size: 12, autosave: false };
assert.equal(resolveSetting('theme', user, team, defaults), 'dark');
assert.equal(resolveSetting('size', user, team, defaults), 14);
assert.equal(resolveSetting('autosave', user, team, defaults), false);
assert.equal(resolveSetting('size', { size: 0 }, team, defaults), 0);
assert.equal(resolveSetting('zoom', {}, {}, {}), undefined);
assert.equal(resolveSetting('toString', user, team, defaults), undefined); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** Keep the tables in an array in priority order and ask each one the same question: does this table itself have the key? The first yes decides the answer, and the function returns at once. Asking about the key (not the value) is what lets a user's `0` or `false` beat the team and default values. If no table has the key, the loop finishes and `undefined` means "not a setting".

**Dry run:** `name = 'size'`, the user, team and defaults tables above.

| Step | Table | Has `'size'`? | Action |
|---|---|---|---|
| 1 | user `{ theme: 'dark' }` | no | try the next table |
| 2 | team `{ theme: 'light', size: 14 }` | yes | return 14 |

The defaults table is never asked.

**Time complexity:** O(t), where t is the number of tables (3 here): one O(1) lookup per table.

**Space complexity:** O(1) auxiliary (the array holds three arrows to existing tables).

**Edge cases:** A setting present only in the defaults table is found last. A setting whose value is `false`, `0`, `''` or `undefined` still counts as present in the first table that has it.

**Additional test:** `resolveSetting('toString', ...)` is `undefined`, because no table owns that key (also asserted above).

### Solution 30: Dispatch Table Calculator

```js
const assert = require('node:assert/strict');

const operations = {
  '+': (left, right) => left + right,
  '-': (left, right) => left - right,
  '*': (left, right) => left * right,
  '/': (left, right) => left / right,
};

function calculate(operator, left, right) {
  if (!Object.hasOwn(operations, operator)) {
    throw new Error('Unknown operator: ' + operator);
  }
  return operations[operator](left, right);
}

assert.equal(calculate('+', 2, 3), 5);
assert.equal(calculate('-', 2, 3), -1);
assert.equal(calculate('*', 4, 5), 20);
assert.equal(calculate('/', 9, 3), 3);
assert.throws(() => calculate('%', 7, 2), { message: 'Unknown operator: %' });
assert.throws(() => calculate('constructor', 7, 2), { message: 'Unknown operator: constructor' });
assert.equal(calculate('/', 1, 0), Infinity); // additional test: JavaScript division by zero
console.log('Solution 30: all tests passed');
```

**Approach:** The table pairs each operator symbol with a small function that does the work. The facts live in the table and the decision logic is one existence check plus one call, so adding `'%'` later means adding one line. `operations[operator](left, right)` reads in two steps: first `operations[operator]` finds the function, then `(left, right)` calls it. The `Object.hasOwn` guard comes first, otherwise `operations['constructor']` would be called as if it were an operator.

**Dry run:** two calls.

| Step | Call | Table has the operator? | Evaluation | Result |
|---|---|---|---|---|
| 1 | `calculate('*', 4, 5)` | yes | `operations['*']` is the function, called with 4 and 5 | 20 |
| 2 | `calculate('constructor', 7, 2)` | no | the guard throws before any call | `Error: Unknown operator: constructor` |

**Time complexity:** O(1): one lookup and one call.

**Space complexity:** O(1) auxiliary. The table of four functions is built once.

**Edge cases:** An empty-string operator throws. Division by zero returns `Infinity` (JavaScript's rule), not an error. A caller can catch the thrown error with `try`/`catch`.

**Additional test:** `calculate('/', 1, 0)` is `Infinity` (also asserted above).

### Solution 31: Join Orders to Customers

```js
const assert = require('node:assert/strict');

function attachCustomerNames(orders, customers) {
  const result = [];
  for (const order of orders) {
    let customerName = 'unknown';
    for (const customer of customers) {
      if (customer.id === order.customerId) {
        customerName = customer.name;
        break;
      }
    }
    result.push({ orderId: order.orderId, customerName });
  }
  return result;
}

const customers = [{ id: 'c1', name: 'Ana' }, { id: 'c2', name: 'Ben' }];
const orders = [
  { orderId: 1, customerId: 'c2' },
  { orderId: 2, customerId: 'c9' },
  { orderId: 3, customerId: 'c1' },
];
assert.deepEqual(attachCustomerNames(orders, customers), [
  { orderId: 1, customerName: 'Ben' },
  { orderId: 2, customerName: 'unknown' },
  { orderId: 3, customerName: 'Ana' },
]);
assert.deepEqual(attachCustomerNames([], customers), []);
assert.deepEqual(attachCustomerNames([{ orderId: 7, customerId: 'c1' }], []), [{ orderId: 7, customerName: 'unknown' }]);
assert.deepEqual(attachCustomerNames([{ orderId: 8, customerId: 'c1' }, { orderId: 9, customerId: 'c1' }], customers), [
  { orderId: 8, customerName: 'Ana' },
  { orderId: 9, customerName: 'Ana' },
]); // additional test: a customer can have many orders
console.log('Solution 31: all tests passed');
```

**Approach:** The straightforward version does exactly what the sentence says: for each order, scan the customers until the id matches (`break` stops the scan early), and fall back to `'unknown'` when the scan ends without a match. It is correct, but every order may walk the whole customer list.

**Dry run:** the three orders against customers `c1`, `c2`.

| Step | Order | Customers compared | Match | `customerName` |
|---|---|---|---|---|
| 1 | order 1, `c2` | `c1` (no), `c2` (yes) | yes, after 2 comparisons | `'Ben'` |
| 2 | order 2, `c9` | `c1` (no), `c2` (no) | none, after 2 comparisons | `'unknown'` |
| 3 | order 3, `c1` | `c1` (yes) | yes, after 1 comparison | `'Ana'` |

**Time complexity:** O(n × m), where n is the number of orders and m the number of customers: up to m comparisons per order.

**Space complexity:** O(n) auxiliary for the result array.

**Edge cases:** No orders gives `[]`. No customers makes every name `'unknown'`. Several orders for one customer each scan separately.

**Additional test:** two orders for `c1` both get `'Ana'` (also asserted above).

#### Improved approach: Index the customers first

```js
const assert = require('node:assert/strict');

function attachCustomerNames(orders, customers) {
  const nameById = {};
  for (const customer of customers) {
    nameById[customer.id] = customer.name;
  }
  const result = [];
  for (const order of orders) {
    const customerName = Object.hasOwn(nameById, order.customerId) ? nameById[order.customerId] : 'unknown';
    result.push({ orderId: order.orderId, customerName });
  }
  return result;
}

const customers = [{ id: 'c1', name: 'Ana' }, { id: 'c2', name: 'Ben' }];
const orders = [
  { orderId: 1, customerId: 'c2' },
  { orderId: 2, customerId: 'c9' },
  { orderId: 3, customerId: 'c1' },
];
assert.deepEqual(attachCustomerNames(orders, customers), [
  { orderId: 1, customerName: 'Ben' },
  { orderId: 2, customerName: 'unknown' },
  { orderId: 3, customerName: 'Ana' },
]);
assert.deepEqual(attachCustomerNames([], customers), []);
assert.deepEqual(attachCustomerNames([{ orderId: 5, customerId: 'toString' }], customers), [{ orderId: 5, customerName: 'unknown' }]);
console.log('Solution 31 (improved): all tests passed');
```

**Trade-offs:** The index costs one pass over the customers, O(m) time and O(m) extra memory, and then each order needs one O(1) average lookup, so the total is O(n + m) instead of O(n × m). With 1,000 orders and 1,000 customers that is about 2,000 steps instead of up to 1,000,000. For two or three orders the plain scan is just as good, and shorter. The `Object.hasOwn` check also stops an id such as `'toString'` from matching an inherited function.

### Solution 32: Compare the Work

```js
const assert = require('node:assert/strict');

function compareLookupWork(records, ids) {
  let scan = 0;
  for (const id of ids) {
    for (const record of records) {
      scan += 1;
      if (record.id === id) {
        break;
      }
    }
  }
  const table = records.length + ids.length;
  return { scan, table };
}

const four = [{ id: 'a' }, { id: 'b' }, { id: 'c' }, { id: 'd' }];
assert.deepEqual(compareLookupWork(four, ['c', 'a', 'z']), { scan: 8, table: 7 });
assert.deepEqual(compareLookupWork([{ id: 'a' }, { id: 'b' }, { id: 'c' }], ['a']), { scan: 1, table: 4 });
assert.deepEqual(compareLookupWork([{ id: 'a' }], []), { scan: 0, table: 1 });
const many = []; // additional test: 100 records, every id asked once
const wanted = [];
for (let i = 0; i < 100; i += 1) {
  many.push({ id: 'r' + i });
  wanted.push('r' + i);
}
assert.deepEqual(compareLookupWork(many, wanted), { scan: 5050, table: 200 });
console.log('Solution 32: all tests passed');
```

**Approach:** The scan cost is measured by really scanning: for every queried id, a counter goes up by one for each record looked at, and the inner loop stops at the first match. The table cost has no loops to simulate: it is one step per record to build the table plus one step per query. Comparing the two numbers shows the lesson's claim in plain figures.

**Dry run:** `records` have ids `a, b, c, d` and `ids = ['c', 'a', 'z']`.

| Step | Queried id | Records looked at | Looks | `scan` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | `'c'` | `a`, `b`, `c` (match) | 3 | 3 |
| 2 | `'a'` | `a` (match) | 1 | 4 |
| 3 | `'z'` | `a`, `b`, `c`, `d` (no match) | 4 | 8 |

The table strategy costs `4 + 3 = 7`, so the result is `{ scan: 8, table: 7 }`.

**Time complexity:** O(q × n) for this counting code, where n is `records.length` and q is `ids.length`, because it performs the very scans it is counting. The numbers it reports are what matter: the scan strategy costs up to q × n, the table strategy n + q.

**Space complexity:** O(1) auxiliary: two counters.

**Edge cases:** No queries means a scan cost of 0 and a table cost of `records.length`. A miss costs `records.length` looks. For a single query on a short list, scanning is cheaper than building a table.

**Additional test:** 100 records and 100 hits cost 1 + 2 + ... + 100 = 5,050 scan steps against 200 table steps (also asserted above).

### Solution 33: Build a Word Index

```js
const assert = require('node:assert/strict');

function buildWordIndex(documents) {
  const index = {};
  for (let number = 0; number < documents.length; number += 1) {
    for (const word of documents[number].split(' ')) {
      if (word === '') {
        continue;
      }
      if (!Object.hasOwn(index, word)) {
        index[word] = [];
      }
      const list = index[word];
      if (list.length === 0 || list[list.length - 1] !== number) {
        list.push(number);
      }
    }
  }
  return index;
}

assert.deepEqual(buildWordIndex(['red apple', 'green apple', 'red grape red']), {
  red: [0, 2],
  apple: [0, 1],
  green: [1],
  grape: [2],
});
assert.deepEqual(buildWordIndex(['', 'a']), { a: [1] });
assert.deepEqual(buildWordIndex([]), {});
assert.deepEqual(buildWordIndex(['constructor tea', 'tea']), { constructor: [0], tea: [0, 1] }); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** This is grouping where the key is a word and the members are document numbers. Because documents are visited in increasing order, each list is ascending automatically, and a repeat inside one document can be spotted by comparing with the **last** item of the list: if it already equals the current number, skip. An empty document splits into `['']`, whose single piece is not a word, so `continue` skips it.

**Dry run:** `['red apple', 'green apple', 'red grape red']`.

| Step | Document | `word` | Action | `index` after |
|---|---|---|---|---|
| 1 | 0 | `'red'` | create list, push 0 | `{ red: [0] }` |
| 2 | 0 | `'apple'` | create list, push 0 | `{ red: [0], apple: [0] }` |
| 3 | 1 | `'green'` | create list, push 1 | `{ ..., green: [1] }` |
| 4 | 1 | `'apple'` | last item is 0, so push 1 | `{ red: [0], apple: [0, 1], green: [1] }` |
| 5 | 2 | `'red'` | last item is 0, so push 2 | `{ red: [0, 2], apple: [0, 1], green: [1] }` |
| 6 | 2 | `'grape'` | create list, push 2 | `{ ..., grape: [2] }` |
| 7 | 2 | `'red'` | last item is already 2, skip | unchanged |

**Time complexity:** O(w), where w is the total number of characters in all documents (splitting touches each character, and each word costs O(1) average table work).

**Space complexity:** O(p) auxiliary, where p is the number of (word, document) pairs stored.

**Edge cases:** No documents gives `{}`. An empty document adds nothing but still uses up a document number. A word named `constructor` works because of the `hasOwn` check.

**Additional test:** `['constructor tea', 'tea']` gives `{ constructor: [0], tea: [0, 1] }` (also asserted above).

### Solution 34: Two-Level Grouping

```js
const assert = require('node:assert/strict');

function salesByRegionAndProduct(sales) {
  const table = {};
  for (const sale of sales) {
    if (!Object.hasOwn(table, sale.region)) {
      table[sale.region] = {};
    }
    const regionTable = table[sale.region];
    const soFar = Object.hasOwn(regionTable, sale.product) ? regionTable[sale.product] : 0;
    regionTable[sale.product] = soFar + sale.units;
  }
  return table;
}

const sales = [
  { region: 'north', product: 'tea', units: 3 },
  { region: 'south', product: 'tea', units: 2 },
  { region: 'north', product: 'tea', units: 4 },
  { region: 'north', product: 'cake', units: 1 },
];
assert.deepEqual(salesByRegionAndProduct(sales), { north: { tea: 7, cake: 1 }, south: { tea: 2 } });
assert.deepEqual(salesByRegionAndProduct([]), {});
assert.deepEqual(salesByRegionAndProduct([{ region: 'east', product: 'pie', units: 0 }]), { east: { pie: 0 } });
assert.deepEqual(
  salesByRegionAndProduct([{ region: 'x', product: 'constructor', units: 2 }, { region: 'x', product: 'constructor', units: 3 }]),
  { x: { constructor: 5 } },
); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** There are two get-or-create steps, one per level. First make sure the region has its own inner table. Then, working inside that inner table, read the product's total so far (0 when new), add the units and write it back. Saving `table[sale.region]` in a variable keeps the second half short and shows that the inner table is an ordinary table.

**Dry run:** the four sales above.

| Step | Sale | Region table exists? | `soFar` | `table` after |
|---|---|---|---|---|
| 1 | north, tea, 3 | no, create `{}` | 0 | `{ north: { tea: 3 } }` |
| 2 | south, tea, 2 | no, create `{}` | 0 | `{ north: { tea: 3 }, south: { tea: 2 } }` |
| 3 | north, tea, 4 | yes | 3 | `{ north: { tea: 7 }, south: { tea: 2 } }` |
| 4 | north, cake, 1 | yes | 0 | `{ north: { tea: 7, cake: 1 }, south: { tea: 2 } }` |

**Time complexity:** O(n), where n is the number of sales.

**Space complexity:** O(k) auxiliary, where k is the number of distinct (region, product) pairs.

**Edge cases:** No sales gives `{}`. A sale of 0 units still creates its entries. Both region and product names are protected from inherited names by `hasOwn`.

**Additional test:** two sales of a product named `constructor` add up to 5 (also asserted above).

### Solution 35: Is the Mapping One-to-One

```js
const assert = require('node:assert/strict');

function isOneToOne(table) {
  const seenValues = {};
  for (const value of Object.values(table)) {
    if (Object.hasOwn(seenValues, value)) {
      return false;
    }
    seenValues[value] = true;
  }
  return true;
}

assert.equal(isOneToOne({ s1: 'L7', s2: 'L9' }), true);
assert.equal(isOneToOne({ s1: 'L7', s2: 'L9', s3: 'L7' }), false);
assert.equal(isOneToOne({}), true);
assert.equal(isOneToOne({ a: 'constructor' }), true);
assert.equal(isOneToOne({ a: 'constructor', b: 'constructor' }), false); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Comparing every value with every other value takes about m × m checks. Instead we build the keys of an inverse table as we go: each value we meet becomes a key of `seenValues`. If a value is already a key there, two entries share it, so the answer is `false` right away. Only when every value has been new do we answer `true`. The stored `true` does not matter, because only the existence of the key is used.

**Dry run:** `{ s1: 'L7', s2: 'L9', s3: 'L7' }`.

| Step | `value` | `seenValues` has it? | Action |
|---|---|---|---|
| start | | | `seenValues` is `{}` |
| 1 | `'L7'` | no | record it |
| 2 | `'L9'` | no | record it |
| 3 | `'L7'` | yes | return `false` |

**Time complexity:** O(m), where m is the number of entries: one pass, stopping early on a repeat.

**Space complexity:** O(m) auxiliary for `seenValues` in the worst case (all values different).

**Edge cases:** An empty table is one-to-one. A single entry is one-to-one. A value that looks like an inherited name is not mistaken for a repeat, because of `Object.hasOwn`.

**Additional test:** two keys that both hold `'constructor'` give `false` (also asserted above).

### Solution 36: Follow the Alias Chain

```js
const assert = require('node:assert/strict');

function resolveAlias(aliases, name) {
  const maxHops = Object.keys(aliases).length;
  let current = name;
  let hops = 0;
  while (Object.hasOwn(aliases, current)) {
    if (hops === maxHops) {
      return null;
    }
    current = aliases[current];
    hops += 1;
  }
  return current;
}

assert.equal(resolveAlias({ a: 'b', b: 'c' }, 'a'), 'c');
assert.equal(resolveAlias({ a: 'b', b: 'c' }, 'c'), 'c');
assert.equal(resolveAlias({ a: 'b', b: 'a' }, 'a'), null);
assert.equal(resolveAlias({}, 'x'), 'x');
assert.equal(resolveAlias({ a: 'b', b: 'c', c: 'd' }, 'a'), 'd');
assert.equal(resolveAlias({ a: 'a' }, 'a'), null); // additional test: a name that renames itself
console.log('Solution 36: all tests passed');
```

**Approach:** Every hop follows one key of the table. A chain with no loop never uses the same key twice, so it can make at most `m` hops, where `m` is the number of keys. If we have already made `m` hops and are still standing on a key, one key must have been used twice, which means the names go in a circle, so we return `null`. Otherwise the loop ends by itself when we land on a name that is not a key: the final name.

**Dry run:** `aliases = { a: 'b', b: 'a' }`, `name = 'a'`, so `maxHops` is 2.

| Step | `current` | Is a key? | `hops` before the check | Action |
|---|---|---|---|---|
| 1 | `'a'` | yes | 0 | `0 !== 2`, so `current = 'b'`, `hops = 1` |
| 2 | `'b'` | yes | 1 | `1 !== 2`, so `current = 'a'`, `hops = 2` |
| 3 | `'a'` | yes | 2 | `hops === maxHops`, so return `null` |

For `{ a: 'b', b: 'c' }` and `'a'`: `a` leads to `b` (1 hop), `b` leads to `c` (2 hops), `c` is not a key, so the loop ends and `'c'` is returned. The chain used exactly `maxHops` hops and was still allowed.

**Time complexity:** O(m), where m is the number of keys in `aliases`: at most m hops, each an O(1) average lookup (plus O(m) to count the keys).

**Space complexity:** O(m) auxiliary for the temporary array that `Object.keys` creates. Everything else is a few variables.

**Edge cases:** An empty table returns the name itself. A name that renames itself is a loop. A name that is not a key is already final, even if some other name leads to it.

**Additional test:** `{ a: 'a' }` with `'a'` returns `null` (also asserted above).

### Solution 37: Walk a Nested Table by Path

```js
const assert = require('node:assert/strict');

function getPath(table, path, fallback) {
  let current = table;
  for (const key of path) {
    if (typeof current !== 'object' || current === null || !Object.hasOwn(current, key)) {
      return fallback;
    }
    current = current[key];
  }
  return current;
}

const config = { a: { b: { c: 5 } } };
assert.equal(getPath(config, ['a', 'b', 'c'], 0), 5);
assert.equal(getPath(config, ['a', 'x', 'c'], 0), 0);
assert.equal(getPath({ a: { b: 0 } }, ['a', 'b'], 9), 0);
assert.equal(getPath({ a: null }, ['a', 'b'], 'none'), 'none');
assert.equal(getPath(config, [], 'none'), config);
assert.equal(getPath(config, ['a', 'toString'], 'none'), 'none'); // additional test: inherited names are not entries
assert.equal(getPath({ a: 5 }, ['a', 'b'], 'none'), 'none');
console.log('Solution 37: all tests passed');
```

**Approach:** `current` marks where we are, starting at the whole table. Before each step we make sure the step is possible: `current` must be an object (numbers and strings have no entries to read), must not be `null` (whose type is also `'object'` and which would crash `Object.hasOwn`), and must itself have the next key. Any failure returns the fallback. Because the checks look at keys and never at values, a stored `0` or `false` at the end is returned as it is.

**Dry run:** `config = { a: { b: { c: 5 } } }`.

| Step | Path | `key` | `current` before | Checks pass? | `current` after |
|---|---|---|---|---|---|
| 1 | `['a', 'b', 'c']` | `'a'` | the whole table | yes | `{ b: { c: 5 } }` |
| 2 | | `'b'` | `{ b: { c: 5 } }` | yes | `{ c: 5 }` |
| 3 | | `'c'` | `{ c: 5 }` | yes | 5 |
| | | | | returns `current` | 5 |
| 4 | `['a', 'x', 'c']`, key `'x'` | `'x'` | `{ b: { c: 5 } }` | no, no own key `x` | returns fallback `0` |

**Time complexity:** O(p), where p is `path.length`: one O(1) average step per key.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty path returns the table itself. A `null` or number in the middle gives the fallback. The inherited name `'toString'` fails the `hasOwn` check.

**Additional test:** `getPath(config, ['a', 'toString'], 'none')` is `'none'` (also asserted above).

### Solution 38: Set a Nested Path

```js
const assert = require('node:assert/strict');

function setPath(table, path, value) {
  let current = table;
  for (let i = 0; i < path.length - 1; i += 1) {
    const key = path[i];
    if (!Object.hasOwn(current, key)) {
      current[key] = {};
    }
    current = current[key];
  }
  current[path[path.length - 1]] = value;
  return table;
}

assert.deepEqual(setPath({}, ['a', 'b', 'c'], 1), { a: { b: { c: 1 } } });
assert.deepEqual(setPath({ a: { x: 1 } }, ['a', 'y'], 2), { a: { x: 1, y: 2 } });
assert.deepEqual(setPath({}, ['k'], 'v'), { k: 'v' });
const target = { keep: true };
assert.equal(setPath(target, ['n', 'm'], 0), target); // additional test: the same object comes back
assert.deepEqual(target, { keep: true, n: { m: 0 } });
console.log('Solution 38: all tests passed');
```

**Approach:** Walk down the path, but at every level except the last, build the level if it is missing, then step into it. The loop stops one key early (`path.length - 1`), because the last key is where the value is written rather than another place to walk through. Existing inner tables are reused, so sibling entries such as `x` survive.

**Dry run:** `table = {}`, `path = ['a', 'b', 'c']`, `value = 1`.

| Step | `i` | `key` | Action | `table` after |
|---|---|---|---|---|
| 1 | 0 | `'a'` | missing, create `{}`, step in | `{ a: {} }` |
| 2 | 1 | `'b'` | missing, create `{}`, step in | `{ a: { b: {} } }` |
| end | | | loop over; `current` is the table `b` | |
| 3 | | `'c'` | write `current['c'] = 1` | `{ a: { b: { c: 1 } } }` |

**Time complexity:** O(p), where p is `path.length`.

**Space complexity:** O(p) auxiliary in the worst case for the new inner tables (when every level is missing). Otherwise O(1).

**Edge cases:** A one-key path just writes into the top table. An existing value at the last key is replaced. The function assumes every middle step is missing or already an object, as promised.

**Additional test:** the returned object is the very `target` that was passed in, now holding `n: { m: 0 }` (also asserted above).

### Solution 39: Diff Two Tables

```js
const assert = require('node:assert/strict');

function diffTables(before, after) {
  const added = [];
  const removed = [];
  const changed = [];
  for (const key of Object.keys(after)) {
    if (!Object.hasOwn(before, key)) {
      added.push(key);
    } else if (before[key] !== after[key]) {
      changed.push(key);
    }
  }
  for (const key of Object.keys(before)) {
    if (!Object.hasOwn(after, key)) {
      removed.push(key);
    }
  }
  const alphabetical = (first, second) => first.localeCompare(second);
  return { added: added.sort(alphabetical), removed: removed.sort(alphabetical), changed: changed.sort(alphabetical) };
}

assert.deepEqual(diffTables({ a: 1, b: 2, c: 3 }, { b: 2, c: 4, d: 5 }), { added: ['d'], removed: ['a'], changed: ['c'] });
assert.deepEqual(diffTables({ x: 1 }, { x: 1 }), { added: [], removed: [], changed: [] });
assert.deepEqual(diffTables({ x: 1 }, { x: undefined }), { added: [], removed: [], changed: ['x'] });
assert.deepEqual(diffTables({}, {}), { added: [], removed: [], changed: [] });
assert.deepEqual(diffTables({}, { z: 1, y: 2 }), { added: ['y', 'z'], removed: [], changed: [] }); // additional test: sorted
console.log('Solution 39: all tests passed');
```

**Approach:** Two passes, each answering a different question. Over the keys of `after`: a key the old table lacks is **added**, and a key both have with different values is **changed**. Over the keys of `before`: a key the new table lacks is **removed**. Every "is it there?" question uses `Object.hasOwn`, so a key holding `undefined` is still treated as present. The three arrays are sorted at the end so the report does not depend on key order.

**Dry run:** `before = { a: 1, b: 2, c: 3 }`, `after = { b: 2, c: 4, d: 5 }`.

| Pass | `key` | In the other table? | Values | Action |
|---|---|---|---|---|
| after | `'b'` | yes | 2 and 2 | same, nothing |
| after | `'c'` | yes | 3 and 4 | `changed` gets `'c'` |
| after | `'d'` | no | | `added` gets `'d'` |
| before | `'a'` | no | | `removed` gets `'a'` |
| before | `'b'` | yes | | nothing |
| before | `'c'` | yes | | nothing |

**Time complexity:** O(a + b + k log k), where a and b are the sizes of `after` and `before` and k is the largest of the three result lists (sorting).

**Space complexity:** O(a + b) auxiliary for the key arrays and the result lists.

**Edge cases:** Two empty tables give three empty arrays. A value changing to `undefined` counts as changed. If the values were objects, `!==` would compare identity, which is why the problem promises primitives.

**Additional test:** `{}` versus `{ z: 1, y: 2 }` gives `added: ['y', 'z']`, sorted although `z` was written first (also asserted above).

### Solution 40: Rank Players by Score

```js
const assert = require('node:assert/strict');

function rankPlayers(scores) {
  const entries = Object.entries(scores);
  entries.sort((first, second) => {
    const difference = second[1] - first[1];
    if (difference !== 0) {
      return difference;
    }
    return first[0].localeCompare(second[0]);
  });
  return entries.map((entry) => entry[0]);
}

assert.deepEqual(rankPlayers({ ana: 50, ben: 70, cy: 50, dee: 70 }), ['ben', 'dee', 'ana', 'cy']);
assert.deepEqual(rankPlayers({ zed: 10 }), ['zed']);
assert.deepEqual(rankPlayers({}), []);
assert.deepEqual(rankPlayers({ b: 1, a: 1, c: 2 }), ['c', 'a', 'b']);
const original = { low: 1, high: 9 }; // additional test: the table is not changed
rankPlayers(original);
assert.deepEqual(Object.keys(original), ['low', 'high']);
console.log('Solution 40: all tests passed');
```

**Approach:** A table cannot hold a ranking, so we move to an array of `[name, score]` pairs and sort it. The comparator works in two stages: `second[1] - first[1]` is positive when the second player has the higher score (so the second goes first, giving descending order); if the scores tie, the difference is 0 and the names decide with `localeCompare`. A last `map` keeps just the names.

**Dry run:** `{ ana: 50, ben: 70, cy: 50, dee: 70 }`.

| Stage | Result |
|---|---|
| `Object.entries` | `[['ana', 50], ['ben', 70], ['cy', 50], ['dee', 70]]` |
| compare `ana` with `ben` | `70 - 50 = 20`, positive, so `ben` goes before `ana` |
| compare `ben` with `dee` | `70 - 70 = 0`, tie, so `'ben'.localeCompare('dee')` is negative: `ben` first |
| compare `ana` with `cy` | tie at 50, so `ana` first |
| sorted entries | `[['ben', 70], ['dee', 70], ['ana', 50], ['cy', 50]]` |
| `map` to names | `['ben', 'dee', 'ana', 'cy']` |

**Time complexity:** O(m log m), where m is the number of players: building the array is O(m) and sorting dominates.

**Space complexity:** O(m) auxiliary for the array of pairs and the result.

**Edge cases:** An empty table gives `[]`. All-equal scores give alphabetical order. Negative scores work, because only the sign of the difference matters.

**Additional test:** after the call, `Object.keys(original)` is still `['low', 'high']` (also asserted above).

### Solution 41: Roman Numeral to Integer

```js
const assert = require('node:assert/strict');

const romanValues = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };

function romanToInteger(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    const value = romanValues[text[i]];
    const nextValue = i + 1 < text.length ? romanValues[text[i + 1]] : 0;
    if (value < nextValue) {
      total -= value;
    } else {
      total += value;
    }
  }
  return total;
}

assert.equal(romanToInteger('III'), 3);
assert.equal(romanToInteger('IV'), 4);
assert.equal(romanToInteger('MCMXCIV'), 1994);
assert.equal(romanToInteger(''), 0);
assert.equal(romanToInteger('LVIII'), 58);
assert.equal(romanToInteger('MMMCMXCIX'), 3999); // additional test: the largest numeral
console.log('Solution 41: all tests passed');
```

**Approach:** The table turns each symbol into a number in one lookup. The only real decision is add or subtract, and it depends on the **next** symbol: a symbol smaller than its right-hand neighbour is subtracted. The last symbol has no neighbour, so we compare it with 0, which means it is always added. The input is promised to be valid, so every symbol is a key of the table.

**Dry run:** `text = 'MCMXCIV'`.

| Step | Symbol | `value` | `nextValue` | Action | `total` after |
|---|---|---|---|---|---|
| 1 | `M` | 1000 | 100 | add | 1000 |
| 2 | `C` | 100 | 1000 | subtract (100 < 1000) | 900 |
| 3 | `M` | 1000 | 10 | add | 1900 |
| 4 | `X` | 10 | 100 | subtract | 1890 |
| 5 | `C` | 100 | 1 | add | 1990 |
| 6 | `I` | 1 | 5 | subtract | 1989 |
| 7 | `V` | 5 | 0 (no next) | add | 1994 |

**Time complexity:** O(n), where n is `text.length`: one pass with two O(1) lookups per symbol.

**Space complexity:** O(1) auxiliary. The table has seven fixed entries.

**Edge cases:** The empty string never enters the loop and returns 0. A single symbol is always added. Invalid numerals are outside the promise, so a stray letter would give `NaN`.

**Additional test:** `'MMMCMXCIX'` is 3999 (also asserted above).

### Solution 42: Integer to Roman

```js
const assert = require('node:assert/strict');

const romanPairs = [
  [1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'],
  [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I'],
];

function integerToRoman(number) {
  let remaining = number;
  let result = '';
  for (const [value, symbol] of romanPairs) {
    while (remaining >= value) {
      result += symbol;
      remaining -= value;
    }
  }
  return result;
}

assert.equal(integerToRoman(1994), 'MCMXCIV');
assert.equal(integerToRoman(58), 'LVIII');
assert.equal(integerToRoman(4), 'IV');
assert.equal(integerToRoman(3999), 'MMMCMXCIX');
assert.equal(integerToRoman(1), 'I');
assert.deepEqual(Object.keys({ 1000: 'M', 900: 'CM', 5: 'V' }), ['5', '900', '1000']); // additional test: why not an object
console.log('Solution 42: all tests passed');
```

**Approach:** The greedy method needs the values tried from largest to smallest, so the collection has an order that matters. An object cannot promise that order: its whole-number keys are listed in ascending numeric order, the reverse of what we need (the last assertion shows it). An array of `[value, symbol]` pairs keeps exactly the order we write. For each pair, the `while` loop writes the symbol as many times as the value still fits. The special pairs such as `900 CM` and `4 IV` are in the list so that no extra subtraction rule is needed.

**Dry run:** `number = 58`.

| Step | Pair | Fits? (`remaining >= value`) | `result` | `remaining` |
|---|---|---|---|---|
| start | | | `''` | 58 |
| 1 | the six pairs from `[1000, 'M']` down to `[90, 'XC']` | no, each is larger than 58 | `''` | 58 |
| 2 | `[50, 'L']` | yes | `'L'` | 8 |
| 3 | `[40, 'XL']`, `[10, 'X']`, `[9, 'IX']` | no | `'L'` | 8 |
| 4 | `[5, 'V']` | yes | `'LV'` | 3 |
| 5 | `[4, 'IV']` | no | `'LV'` | 3 |
| 6 | `[1, 'I']` | yes, three times | `'LVIII'` | 0 |

**Time complexity:** O(1). The number is at most 3999, so the loop visits 13 pairs and writes at most about 15 symbols.

**Space complexity:** O(1) auxiliary. The pairs array has 13 fixed items.

**Edge cases:** 1 gives `'I'`. 3999 is the largest value the symbols can write. Numbers such as 40 and 90 use the subtractive pairs, so `'XXXX'` is never produced.

**Additional test:** `Object.keys({ 1000: 'M', 900: 'CM', 5: 'V' })` is `['5', '900', '1000']`, ascending (also asserted above).

### Solution 43: Morse Decoder

```js
const assert = require('node:assert/strict');

const morseByLetter = {
  A: '.-', B: '-...', D: '-..', E: '.', H: '....', L: '.-..',
  O: '---', R: '.-.', S: '...', T: '-', W: '.--',
};

function decodeMorse(code) {
  if (code === '') {
    return '';
  }
  const letterByMorse = {};
  for (const [letter, morse] of Object.entries(morseByLetter)) {
    letterByMorse[morse] = letter;
  }
  const words = [];
  for (const wordCode of code.split(' / ')) {
    let word = '';
    for (const morse of wordCode.split(' ')) {
      word += Object.hasOwn(letterByMorse, morse) ? letterByMorse[morse] : '?';
    }
    words.push(word);
  }
  return words.join(' ');
}

assert.equal(decodeMorse('... --- ...'), 'SOS');
assert.equal(decodeMorse('.... . .-.. .-.. --- / .-- --- .-. .-.. -..'), 'HELLO WORLD');
assert.equal(decodeMorse('.-.-'), '?');
assert.equal(decodeMorse(''), '');
assert.equal(decodeMorse('- . .-.-'), 'TE?'); // additional test: unknown codes become '?'
console.log('Solution 43: all tests passed');
```

**Approach:** The encoding table answers "which code does this letter have?", and decoding asks the reverse, so we invert it once: each code becomes a key and each letter its value. All codes are different, so nothing is lost (the one-to-one case from Problem 18). Then the message is split in two levels, words on `' / '` and letters on `' '`, and every code is looked up in the inverse, with `'?'` as the answer for a miss. The empty message is handled first because `''.split(' ')` would give one empty code, which would wrongly decode to `'?'`.

**Dry run:** `code = '.... . / ...'`.

| Step | Piece | Lookup | `word` / `words` after |
|---|---|---|---|
| 1 | split on `' / '` | `['.... .', '...']` | (two word codes) |
| 2 | letter code `....` | `letterByMorse['....']` is `'H'` | `word = 'H'` |
| 3 | letter code `.` | `letterByMorse['.']` is `'E'` | `word = 'HE'`, `words = ['HE']` |
| 4 | letter code `...` | `letterByMorse['...']` is `'S'` | `word = 'S'`, `words = ['HE', 'S']` |
| 5 | `join(' ')` | | `'HE S'` |

**Time complexity:** O(c + t), where c is the number of characters in `code` and t the size of the code table (11 here): building the inverse is O(t), and the decoding pass touches each character.

**Space complexity:** O(t + c) auxiliary for the inverse table and the pieces.

**Edge cases:** An empty message returns `''`. An unknown code gives `'?'` in its place. A code that equals an inherited name cannot occur, but `hasOwn` is used anyway.

**Additional test:** `'- . .-.-'` decodes to `'TE?'` (also asserted above).

### Solution 44: Sparse Vector Dot Product

```js
const assert = require('node:assert/strict');

function sparseDot(first, second) {
  const small = Object.keys(first).length <= Object.keys(second).length ? first : second;
  const large = small === first ? second : first;
  let total = 0;
  for (const [position, value] of Object.entries(small)) {
    if (Object.hasOwn(large, position)) {
      total += value * large[position];
    }
  }
  return total;
}

assert.equal(sparseDot({ 0: 2, 3: 4, 1000000: 1 }, { 3: 5, 8: 9, 1000000: 7 }), 27);
assert.equal(sparseDot({}, { 1: 1 }), 0);
assert.equal(sparseDot({ 1: 3 }, { 2: 3 }), 0);
assert.equal(sparseDot({ 0: 3, 1: 4 }, { 0: 3, 1: 4 }), 25);
assert.equal(sparseDot({ 5: 2 }, { 1: 1, 2: 1, 3: 1, 4: 1, 5: 10 }), 20); // additional test: sizes differ
console.log('Solution 44: all tests passed');
```

**Approach:** Only positions present in **both** tables can add anything, since a missing position is a zero. So we need not look at every possible position (there may be a million). We loop over the smaller table and ask the larger one, with one `Object.hasOwn` lookup per position, whether it has that position too. Choosing the smaller table to loop over keeps the work proportional to the smaller size.

**Dry run:** `first = { 0: 2, 3: 4, 1000000: 1 }`, `second = { 3: 5, 8: 9, 1000000: 7 }`. Both have 3 entries, so `small` is `first`.

| Step | `position` | `value` | `second` has it? | Added | `total` after |
|---|---|---|---|---|---|
| start | | | | | 0 |
| 1 | `'0'` | 2 | no | none | 0 |
| 2 | `'3'` | 4 | yes (5) | 20 | 20 |
| 3 | `'1000000'` | 1 | yes (7) | 7 | 27 |

**Time complexity:** O(a + b) for this code, where a and b are the sizes of the two tables, because counting the keys costs that much. The loop and the lookups cost only O(min(a, b)). The size of the positions does not matter.

**Space complexity:** O(a + b) auxiliary for the temporary key arrays and the entries of the smaller table.

**Edge cases:** An empty table gives 0. Tables with no shared position give 0. When the sizes are equal either table can be the loop table.

**Additional test:** a one-entry table against a five-entry table loops over just one entry and gives 2 × 10 = 20 (also asserted above).

### Solution 45: Remember Answers in a Table

```js
const assert = require('node:assert/strict');

function fibonacciMemo(n, memo = {}) {
  if (n <= 1) {
    return n;
  }
  if (Object.hasOwn(memo, n)) {
    return memo[n];
  }
  const answer = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
  memo[n] = answer;
  return answer;
}

assert.equal(fibonacciMemo(10), 55);
assert.equal(fibonacciMemo(0), 0);
assert.equal(fibonacciMemo(1), 1);
assert.equal(fibonacciMemo(50), 12586269025);
assert.equal(fibonacciMemo(70), 190392490709135);
const memo = {}; // additional test: the table holds every value from 2 to n
fibonacciMemo(6, memo);
assert.deepEqual(memo, { 2: 1, 3: 2, 4: 3, 5: 5, 6: 8 });
console.log('Solution 45: all tests passed');
```

**Approach:** Computing the answer for `n` needs the answers for `n - 1` and `n - 2`, and those need smaller ones, so the same small questions are asked many times. The table `memo` remembers every answer once it is known. A call first answers the base cases (0 and 1), then checks whether the table has `n`, and only then does the real work, storing the result before returning. Passing the same `memo` into both recursive calls is what lets them share what they learn. The default `memo = {}` gives each top-level call its own fresh table.

**Dry run:** `fibonacciMemo(5)`.

| Step | What happens | `memo` after |
|---|---|---|
| 1 | `fib(5)` asks `fib(4)`, which asks `fib(3)`, which asks `fib(2)`; `fib(2)` = `fib(1)` + `fib(0)` = 1 + 0 | `{ 2: 1 }` |
| 2 | `fib(3)` = `fib(2)` (just computed) + `fib(1)` = 1 + 1 | `{ 2: 1, 3: 2 }` |
| 3 | `fib(4)` = `fib(3)` + `fib(2)`; the second is a table hit (1), so 2 + 1 | `{ 2: 1, 3: 2, 4: 3 }` |
| 4 | `fib(5)` = `fib(4)` + `fib(3)`; the second is a table hit (2), so 3 + 2 | `{ 2: 1, 3: 2, 4: 3, 5: 5 }` |

**Time complexity:** O(n) in `n`: each value from 2 to n is computed once, which makes about 2n - 1 calls in total. Without the table the number of calls grows exponentially.

**Space complexity:** O(n) auxiliary: the table holds n - 1 entries and the recursion goes n levels deep.

**Edge cases:** 0 and 1 are base cases and never touch the table. The results stay below 2^53 up to `n = 78`, so ordinary numbers are exact for the promised range of 70.

**Additional test:** after `fibonacciMemo(6, memo)` the table holds the values for 2 to 6 (also asserted above).

### Solution 46: Rebuild the Itinerary

```js
const assert = require('node:assert/strict');

function buildItinerary(tickets) {
  const nextCity = {};
  const isDestination = {};
  for (const [from, to] of tickets) {
    nextCity[from] = to;
    isDestination[to] = true;
  }

  let start;
  for (const [from] of tickets) {
    if (!Object.hasOwn(isDestination, from)) {
      start = from;
    }
  }
  if (start === undefined) {
    return [];
  }

  const route = [start];
  let current = start;
  while (Object.hasOwn(nextCity, current)) {
    current = nextCity[current];
    route.push(current);
  }
  return route;
}

assert.deepEqual(buildItinerary([['Paris', 'Rome'], ['Oslo', 'Paris'], ['Rome', 'Cairo']]), ['Oslo', 'Paris', 'Rome', 'Cairo']);
assert.deepEqual(buildItinerary([['A', 'B']]), ['A', 'B']);
assert.deepEqual(buildItinerary([]), []);
assert.deepEqual(buildItinerary([['constructor', 'toString']]), ['constructor', 'toString']); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Two tables answer the two questions. `nextCity` answers "where do I fly from here?". `isDestination` has a key for every city that some ticket flies **to**, so the start of the trip is the origin that is not among them. Once the start is known, we follow `nextCity` one step at a time until a city has no outgoing ticket. Using `Object.hasOwn` for every question keeps odd city names from matching inherited members. With no tickets there is no origin, so `start` stays `undefined` and the answer is `[]`.

**Dry run:** `tickets = [['Paris', 'Rome'], ['Oslo', 'Paris'], ['Rome', 'Cairo']]`.

| Step | Action | State |
|---|---|---|
| 1 | build tables from the three tickets | `nextCity = { Paris: 'Rome', Oslo: 'Paris', Rome: 'Cairo' }`; destinations: `Rome`, `Paris`, `Cairo` |
| 2 | check origins: `Paris` is a destination, `Oslo` is not, `Rome` is | `start = 'Oslo'` |
| 3 | `current = 'Oslo'` has a next city | route `['Oslo', 'Paris']` |
| 4 | `current = 'Paris'` has a next city | route `['Oslo', 'Paris', 'Rome']` |
| 5 | `current = 'Rome'` has a next city | route `['Oslo', 'Paris', 'Rome', 'Cairo']` |
| 6 | `'Cairo'` is not a key of `nextCity` | stop and return the route |

**Time complexity:** O(n), where n is the number of tickets: three passes, each step O(1) average.

**Space complexity:** O(n) auxiliary for the two tables and the route.

**Edge cases:** No tickets gives `[]`. One ticket gives two cities. City names that equal inherited names work because of `hasOwn`.

**Additional test:** the single ticket `['constructor', 'toString']` gives both names in order (also asserted above).

### Solution 47: Org Chart Sizes

```js
const assert = require('node:assert/strict');

function teamSizes(managerOf) {
  const directReports = {};
  for (const [employee, manager] of Object.entries(managerOf)) {
    if (!Object.hasOwn(directReports, employee)) {
      directReports[employee] = [];
    }
    if (!Object.hasOwn(directReports, manager)) {
      directReports[manager] = [];
    }
    directReports[manager].push(employee);
  }

  const sizes = {};
  function countTeam(person) {
    if (Object.hasOwn(sizes, person)) {
      return sizes[person];
    }
    let size = 0;
    for (const report of directReports[person]) {
      size += 1 + countTeam(report);
    }
    sizes[person] = size;
    return size;
  }

  for (const person of Object.keys(directReports)) {
    countTeam(person);
  }
  return sizes;
}

assert.deepEqual(teamSizes({ bob: 'ann', cy: 'ann', dee: 'bob', eve: 'dee' }), { ann: 4, bob: 2, cy: 0, dee: 1, eve: 0 });
assert.deepEqual(teamSizes({ b: 'a' }), { a: 1, b: 0 });
assert.deepEqual(teamSizes({}), {});
assert.deepEqual(teamSizes({ x: 'boss', y: 'boss', z: 'boss' }), { boss: 3, x: 0, y: 0, z: 0 }); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** The given table points upward (employee to manager), but counting a team means going downward. So the first loop inverts it into `directReports`, a table from each person to a **list** of their direct reports (the repeated-values case of inversion), and gives every person an entry, even those with no reports. The helper `countTeam` then says: a team is every direct report plus everything below each of them. Its answers go into `sizes`, and the first line returns a stored answer, so no person is computed twice even though several people may lead to the same subtree.

**Dry run:** `{ bob: 'ann', cy: 'ann', dee: 'bob', eve: 'dee' }`. After the first loop `directReports` is `{ bob: ['dee'], ann: ['bob', 'cy'], cy: [], dee: ['eve'], eve: [] }`. The second loop visits the people in the order `bob`, `ann`, `cy`, `dee`, `eve`.

| Step | Call | Work | `sizes` after |
|---|---|---|---|
| 1 | `countTeam('bob')` | calls `countTeam('dee')`, which calls `countTeam('eve')`: eve has no reports, so 0 | `{ eve: 0 }` |
| 2 | back in `dee` | one report: 1 + 0 = 1 | `{ eve: 0, dee: 1 }` |
| 3 | back in `bob` | one report: 1 + 1 = 2 | `{ eve: 0, dee: 1, bob: 2 }` |
| 4 | `countTeam('ann')` | `bob` is stored (2): 1 + 2; `cy` has none: 1 + 0; total 4 | `{ ..., cy: 0, ann: 4 }` |
| 5 | `cy`, `dee`, `eve` | all stored, nothing to compute | final: `ann: 4, bob: 2, cy: 0, dee: 1, eve: 0` |

**Time complexity:** O(n), where n is the number of people: each person is counted once, and each report is visited once while counting its manager.

**Space complexity:** O(n) auxiliary for the two tables and the lists, plus recursion depth up to the height of the chart.

**Edge cases:** An empty table gives `{}`. The top boss appears only as a manager, but still gets a size. The input must have no loops, otherwise the recursion would never end.

**Additional test:** three people under `boss` give `boss: 3` (also asserted above).

### Solution 48: Flatten a Nested Table

```js
const assert = require('node:assert/strict');

function flattenTable(table, prefix = '') {
  const flat = {};
  for (const [key, value] of Object.entries(table)) {
    const fullKey = prefix === '' ? key : prefix + '.' + key;
    if (typeof value === 'object' && value !== null) {
      const inner = flattenTable(value, fullKey);
      for (const [innerKey, innerValue] of Object.entries(inner)) {
        flat[innerKey] = innerValue;
      }
    } else {
      flat[fullKey] = value;
    }
  }
  return flat;
}

assert.deepEqual(flattenTable({ a: 1, b: { c: 2, d: { e: 3 } } }), { a: 1, 'b.c': 2, 'b.d.e': 3 });
assert.deepEqual(flattenTable({ x: {} }), {});
assert.deepEqual(flattenTable({ p: { q: null } }), { 'p.q': null });
assert.deepEqual(flattenTable({}), {});
assert.deepEqual(flattenTable({ s: 'text', t: false }), { s: 'text', t: false }); // additional test: flat input stays as it is
console.log('Solution 48: all tests passed');
```

**Approach:** Every entry is a leaf or a nested table. A leaf is copied under its full dotted key. A nested table is the same job on a smaller input, so the function calls itself with the longer prefix and copies the returned flat entries into its own result. The prefix carries the path so far, which is why the top-level call starts with `''`. `value !== null` is needed because `typeof null` is `'object'`. An empty nested table returns `{}`, so nothing is copied.

**Dry run:** `{ a: 1, b: { c: 2, d: { e: 3 } } }`.

| Step | Call | Entry | Action | Returns / flat after |
|---|---|---|---|---|
| 1 | `flatten(top, '')` | `a: 1` | leaf, `fullKey = 'a'` | `{ a: 1 }` |
| 2 | `flatten(top, '')` | `b: {...}` | table, recurse with prefix `'b'` | (waits) |
| 3 | `flatten(b, 'b')` | `c: 2` | leaf, `fullKey = 'b.c'` | `{ 'b.c': 2 }` |
| 4 | `flatten(b, 'b')` | `d: {...}` | table, recurse with prefix `'b.d'` | (waits) |
| 5 | `flatten(d, 'b.d')` | `e: 3` | leaf, `fullKey = 'b.d.e'` | returns `{ 'b.d.e': 3 }` |
| 6 | back in `flatten(b, 'b')` | | copy the returned entry | returns `{ 'b.c': 2, 'b.d.e': 3 }` |
| 7 | back in `flatten(top, '')` | | copy both entries | `{ a: 1, 'b.c': 2, 'b.d.e': 3 }` |

**Time complexity:** O(n · d), where n is the total number of entries across all levels and d the nesting depth: each entry is copied once per level it passes through on the way up.

**Space complexity:** O(n) for the result, plus recursion depth d.

**Edge cases:** An empty table and a table holding only empty tables give `{}`. `null` is a leaf. Arrays would be treated like tables, which is why the problem excludes them.

**Additional test:** a table with no nesting comes back unchanged (also asserted above).

### Solution 49: Unflatten Dotted Keys

```js
const assert = require('node:assert/strict');

function unflattenTable(flat) {
  const nested = {};
  for (const [dottedKey, value] of Object.entries(flat)) {
    const path = dottedKey.split('.');
    let current = nested;
    for (let i = 0; i < path.length - 1; i += 1) {
      if (!Object.hasOwn(current, path[i])) {
        current[path[i]] = {};
      }
      current = current[path[i]];
    }
    current[path[path.length - 1]] = value;
  }
  return nested;
}

assert.deepEqual(unflattenTable({ a: 1, 'b.c': 2, 'b.d.e': 3 }), { a: 1, b: { c: 2, d: { e: 3 } } });
assert.deepEqual(unflattenTable({ 'x.y': 1, 'x.z': 2 }), { x: { y: 1, z: 2 } });
assert.deepEqual(unflattenTable({}), {});
assert.deepEqual(unflattenTable({ 'a.b.c.d': 0 }), { a: { b: { c: { d: 0 } } } }); // additional test: one deep key
console.log('Solution 49: all tests passed');
```

**Approach:** This is Problem 38 run once per entry. Each dotted key splits into a path. We walk every segment except the last, creating an empty inner table wherever the level is missing and reusing it when it exists, and finally write the value under the last segment. Because later keys reuse the levels created by earlier ones, `'b.c'` and `'b.d.e'` end up sharing the single table `b`.

**Dry run:** `{ a: 1, 'b.c': 2, 'b.d.e': 3 }`.

| Step | Dotted key | Path | Levels walked | `nested` after |
|---|---|---|---|---|
| 1 | `'a'` | `['a']` | none (one segment) | `{ a: 1 }` |
| 2 | `'b.c'` | `['b', 'c']` | create `b` | `{ a: 1, b: { c: 2 } }` |
| 3 | `'b.d.e'` | `['b', 'd', 'e']` | reuse `b`, create `d` | `{ a: 1, b: { c: 2, d: { e: 3 } } }` |

**Time complexity:** O(n · s), where n is the number of entries and s the longest path: splitting and walking each key.

**Space complexity:** O(n · s) for the nested result in the worst case (no shared levels).

**Edge cases:** An empty table gives `{}`. A key without a dot is written at the top level. Prefix clashes such as `'a'` with `'a.b'` are excluded by the problem.

**Additional test:** the single key `'a.b.c.d'` creates four levels (also asserted above).

### Solution 50: Revenue Report by Category

```js
const assert = require('node:assert/strict');

function revenueReport(orders, catalog) {
  const totals = {};
  for (const order of orders) {
    if (!Object.hasOwn(catalog, order.sku)) {
      continue;
    }
    const product = catalog[order.sku];
    const earned = product.priceCents * order.quantity;
    const soFar = Object.hasOwn(totals, product.category) ? totals[product.category] : 0;
    totals[product.category] = soFar + earned;
  }

  const rows = Object.entries(totals);
  rows.sort((first, second) => {
    const difference = second[1] - first[1];
    if (difference !== 0) {
      return difference;
    }
    return first[0].localeCompare(second[0]);
  });
  return rows;
}

const catalog = {
  t1: { category: 'tea', priceCents: 300 },
  t2: { category: 'tea', priceCents: 450 },
  c1: { category: 'cake', priceCents: 600 },
};
const orders = [
  { sku: 't1', quantity: 2 },
  { sku: 'c1', quantity: 1 },
  { sku: 'zz', quantity: 5 },
  { sku: 't2', quantity: 1 },
];
assert.deepEqual(revenueReport(orders, catalog), [['tea', 1050], ['cake', 600]]);
assert.deepEqual(revenueReport([{ sku: 'zz', quantity: 1 }], {}), []);
assert.deepEqual(revenueReport([], catalog), []);
assert.deepEqual(revenueReport([{ sku: 'constructor', quantity: 2 }], catalog), []);
assert.deepEqual(revenueReport([{ sku: 'c1', quantity: 1 }, { sku: 't1', quantity: 2 }], catalog), [['cake', 600], ['tea', 600]]); // additional test: tie
console.log('Solution 50: all tests passed');
```

**Approach:** Three stages, each one a tool from this topic. The catalog is already a table keyed by sku, so joining an order to its product is one `Object.hasOwn` check and one read, and unknown skus (including `'constructor'`) are skipped with `continue`. The product's category is the group key, and the amount `priceCents × quantity` is added to that category's running total (the shape of Problem 25). Finally `Object.entries` turns the totals into rows, and the comparator from Problem 40 puts the bigger total first and breaks ties by category name.

**Dry run:** the four orders above.

| Step | Order | In catalog? | Earned | `totals` after |
|---|---|---|---|---|
| 1 | `t1` × 2 | yes (tea, 300) | 600 | `{ tea: 600 }` |
| 2 | `c1` × 1 | yes (cake, 600) | 600 | `{ tea: 600, cake: 600 }` |
| 3 | `zz` × 5 | no, skipped | | unchanged |
| 4 | `t2` × 1 | yes (tea, 450) | 450 | `{ tea: 1050, cake: 600 }` |
| 5 | sort rows | | | `[['tea', 1050], ['cake', 600]]` |

**Time complexity:** O(n + c log c), where n is the number of orders and c the number of categories: one pass over the orders, then a sort of the category rows.

**Space complexity:** O(c) auxiliary for the totals and the rows.

**Edge cases:** No orders, or only unknown skus, give `[]`. Equal totals are ordered by category name. The catalog and the orders are not changed.

**Additional test:** one cake order and two tea orders both total 600, so `cake` comes before `tea` (also asserted above).

