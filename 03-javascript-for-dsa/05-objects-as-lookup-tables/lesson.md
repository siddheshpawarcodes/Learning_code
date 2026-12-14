# Objects as Lookup Tables

> **Phase 3 · Topic 5 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Strings and Character Processing](../04-strings-and-character-processing/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Picture two ways of collecting your coat from a cloakroom. In the first, the attendant walks along the rail and lifts each coat to read its tag until yours turns up. With 300 coats that can mean 300 looks. In the second, you hand over a numbered ticket and the attendant reaches straight for hook 217. The size of the rail hardly changes how long you wait. A **lookup table** is the second method, built from a JavaScript object.

You will meet lookup tables everywhere:

- **In real programs.** A website turns the status number `404` into the words "Not Found". A shop turns a product code into a price. A settings screen turns an option name into its current value. A chat app turns a user id into a profile. Each one holds a table and asks the same question: "what goes with this key?"
- **In reports.** Grouping orders by customer, expenses by category, or students by class means building a table whose values are lists.
- **In DSA.** Many problems say "for every item, find the matching record". The slow idea scans the whole list for every question: n steps per question, and about n × n steps for n questions. The fast idea walks the list once to build a table, then answers each question in about one step. This is the first big speed-up you will meet. The same idea returns with sturdier tools in the next two topics ([Map and Set](../06-map-and-set/lesson.md) and [Frequency Counters](../07-frequency-counters/lesson.md)), and later graphs store each node's neighbours in a table.

This topic is half power and half caution. A plain object was designed to hold the fields of one record, not to be a general dictionary, so it has surprises: keys that are secretly inherited, keys that turn into strings, and an order you may not expect. Code that ignores them passes every test except the one input that happens to be called `'constructor'`.

## B. Prerequisites

You should be comfortable with:

- Object literals, dot and bracket access, adding, changing and deleting properties, `in`, `Object.keys`, `Object.values`, `Object.entries`, `for...of` over entries, `?.` and spread: [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Arrays of objects, `push`, `map` and `filter`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Finding an item by scanning a list, and early `return` from a loop: [Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md).
- Sorting with a comparator, because several table reports sort their entries: [Sorting Basics](../03-sorting-basics/lesson.md).
- `split`, `join`, `toLowerCase` and `trim`: [Strings and Character Processing](../04-strings-and-character-processing/lesson.md).
- Default parameters, `throw new Error(...)` and a function calling itself, used in a few later problems: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md), [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md), [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md).

## C. Explanation from zero

### C1. The cloakroom, in code

At the cloakroom the **ticket** is what you search by and the **coat** is what you get back. A lookup table keeps the same pairing in memory:

```text
 key (ticket)        value (coat)
+-------------+      +---------------------+
| '404'       | ---> | 'Not Found'         |
| '200'       | ---> | 'OK'                |
| '500'       | ---> | 'Server Error'      |
+-------------+      +---------------------+
```

Some words, defined once:

- A **key** is what you search by. A **value** is the answer stored with it. One key with its value is an **entry**.
- A **lookup table** (also called a **dictionary**) is an object used mainly to answer "what goes with this key?" for many different keys.
- A **lookup** is one such question. A **miss** is a lookup whose key is not in the table.

You already know objects. In [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md) the keys were fixed labels typed into the code (`person.name`). In a lookup table the keys are **data**: customer ids, words, codes. There may be thousands of them, they often arrive from input, and you read them with brackets and a variable: `table[key]`.

### C2. Searching a list versus asking a table

Suppose you have student records in an array and want the one with id `'S23'`. The array only knows positions, so the program must look at the records one by one until the id matches: up to a million looks for a million records. The table version builds, once, an object whose keys are the ids and whose values are the records. Then `byId['S23']` goes straight to the record.

How can a table go straight there? Inside, the engine turns each key into a position using a technique called **hashing** (Phase 5 builds a hash table by hand, so the details can wait). What matters is the result: finding, adding or removing one key takes about the same time whether the table holds 10 entries or 10,000. In Big O terms this is **O(1) on average** ("on average", because real engines differ and an unlucky set of keys can be slower).

There is a price. Building the table is one pass over the list, **O(n)** time, and the table needs **O(n)** extra memory. It pays off when you ask many questions. For one question on a short list, a plain scan is fine. For 1,000 questions on 1,000 records, scanning costs up to 1,000,000 looks, while "build once, then look up 1,000 times" costs about 2,000 steps.

### C3. The jobs a lookup table does

Almost every use is one of four jobs:

1. **Translate.** Code in, meaning out: `'FR'` becomes `'France'`.
2. **Index.** Turn an array of records into a table keyed by one field, so you can find a record by that field at once. (This book-style **index** is different from an array position.)
3. **Group.** Many items can share a key, so each value is a **list**: words grouped by first letter.
4. **Invert.** Swap the roles of keys and values: from code-to-country to country-to-code.

A value can itself be another table, which gives a **nested lookup**: `prices['Lyon']['tea']` first finds the Lyon table, then asks it about tea.

### C4. Is the key there? Four ways to ask

Every table question starts with "does this key exist?". There are four ways to write it, and only one is always right:

| You write | The trap |
|---|---|
| `table[key] !== undefined` | A key can exist with the value `undefined`. It is also fooled by inherited keys (below). |
| `if (table[key])` | Fails for the stored values `0`, `''`, `false`, `null` and `NaN`: the key exists, but the test says no. |
| `key in table` | Also says yes for inherited keys (below). |
| `Object.hasOwn(table, key)` | Right: "did this very table get an entry with this key?" |

**What is inherited?** Every plain object you create is secretly linked to one shared **master object** that holds helper lines such as `toString`, `constructor` and `hasOwnProperty`. When you read a label that is not on your card, JavaScript glances at the master card before giving up. So `{}['toString']` is a function, not `undefined`. A line you wrote yourself on the card is **own**. A line found on the master card is **inherited**. The operator `in` accepts both. `Object.hasOwn(table, key)` accepts only own lines.

This matters the moment keys come from outside your program, such as words typed by a user. If a user types `constructor`, then `table['constructor']` returns a function instead of "not found". Use `Object.hasOwn` whenever the key is not under your control.

### C5. Keys are always strings

Whatever you put inside the brackets is turned into text first. The number `2` becomes `'2'`, `true` becomes `'true'`, and the array `[1, 2]` becomes `'1,2'`. So `table[2]` and `table['2']` are the same key, while `'01'` and `1` are different keys. `Object.keys` hands the keys back as strings, so `Object.keys({ 7: 'x' })[0] === 7` is `false`.

A plain object turns into the text `'[object Object]'`, so **every plain object used as a key is the same key**. A record cannot be a key of a plain object. (The next topic's `Map` can do it.) Use strings or whole numbers as keys.

### C6. Key order

The order in which `Object.keys`, `Object.entries` and `for...in` hand over the keys follows two rules:

1. Keys that look like ordinary whole numbers (`'0'`, `'7'`, `'25'`, with no sign, no decimal point and no leading zero) come first, in **ascending number order**, no matter when they were added.
2. All other keys follow in the order they were added.

So `{ b: 1, 10: 'x', a: 2, 9: 'y' }` lists its keys as `9, 10, b, a`. If the order matters to your answer (a ranking, the steps of a recipe), do not trust the table to remember it. Keep the order in an array, or sort the entries on purpose.

### C7. A dictionary with no master object

`Object.create(null)` makes an empty object with **no master card**. It has no inherited lines, so `'constructor' in table` is `false` and every miss is a clean `undefined`. It is the safest choice when you cannot control the keys. Two things change: it prints as `[Object: null prototype] { ... }`, and it has no borrowed helper methods (`table.hasOwnProperty(...)` does not exist). `Object.hasOwn(table, key)` works on both kinds of object, one more reason to prefer it.

One rarer trap: on a plain object, assigning to the key `'__proto__'` does not add an entry. It replaces the master card instead. On a null-prototype object it is an ordinary key. When a program must accept absolutely any text as a key, use a null-prototype object, or use `Map` from the next topic.

## D. Syntax and rules

| You write | It means |
|---|---|
| `const table = {};` | an empty table (it has inherited lines) |
| `const table = Object.create(null);` | an empty table with no inherited lines |
| `table[key] = value;` | add the entry, or replace the value if the key exists |
| `table[key]` | read the value. A miss is `undefined`, unless the key is inherited |
| `Object.hasOwn(table, key)` | `true` if the table itself has this key |
| `delete table[key];` | remove the entry |
| `Object.keys(table)`, `Object.values(table)`, `Object.entries(table)` | arrays of keys, values, `[key, value]` pairs |
| `Object.fromEntries(pairs)` | the reverse of `entries`: build an object from an array of `[key, value]` pairs |
| `table[a][b]` or `table[a]?.[b]` | nested lookup, and the safe form that gives `undefined` when `table[a]` is missing |

New syntax, piece by piece: `Object.fromEntries([['a', 1], ['b', 2]])` returns `{ a: 1, b: 2 }`: each inner two-item array is one entry. And `table[a]?.[b]` is `?.` followed by `[b]`: "if the left side is `undefined` or `null`, stop and give `undefined`; otherwise continue with the brackets".

Five templates cover most of the problems.

```js
// Template 1: translate, with a default for a miss
const meaning = Object.hasOwn(table, code) ? table[code] : 'unknown';

// Template 2: index an array of records by one field
const byId = {};
for (const record of records) {
  byId[record.id] = record;
}

// Template 3: group (get or create the list, then add)
const groups = {};
for (const item of items) {
  const key = keyOf(item);
  if (!Object.hasOwn(groups, key)) {
    groups[key] = [];
  }
  groups[key].push(item);
}

// Template 4: invert (values become keys; a repeated value needs a list)
const inverse = {};
for (const [key, value] of Object.entries(table)) {
  inverse[value] = key;
}

// Template 5: entries pipeline (object -> array -> array tools -> object)
const kept = Object.fromEntries(
  Object.entries(table).filter(([key, value]) => value > 10),
);
```

(`keyOf` stands for whatever expression produces the key from an item, such as `item.city` or `word[0]`.)

Rules, each with its reason:

1. **Ask "is it there?" with `Object.hasOwn`.** Truthiness hides `0` and `''`, and `in` or a plain read can be fooled by inherited names.
2. **Create before you use.** `groups[key].push(item)` crashes on the first item of a new key, because `groups[key]` is `undefined`. Template 3 creates the list first.
3. **A table keeps one value per key.** Writing a key again replaces its value. Decide on purpose: last write wins, first write wins (check `Object.hasOwn` before writing), or keep all of them in a list.
4. **A table of records holds references, not copies.** `byId['S23']` is the same card as the one in the array, so changing one changes the other.
5. **State the cost.** One lookup, insert or delete is O(1) on average. Building a table from n items is O(n) time and O(n) extra memory.

## E. Code examples

### Example 1: Translate codes, and ask the right question

**Problem.** Turn HTTP status numbers into messages. Unknown numbers must give `'Unknown status'`, even when the "number" is really the word `constructor`.

**Plan.**

```text
statusMessages = table from code to message
messageFor(code):
    if the table itself has this key: return its message
    otherwise return 'Unknown status'
```

**Code and verified output.**

```js
const statusMessages = {
  200: 'OK',
  404: 'Not Found',
  500: 'Server Error',
};

function messageFor(code) {
  if (Object.hasOwn(statusMessages, code)) {
    return statusMessages[code];
  }
  return 'Unknown status';
}

console.log(messageFor(404));
console.log(messageFor('404'));
console.log(messageFor(418));
console.log(messageFor('constructor'));
console.log(typeof statusMessages['constructor']);
console.log('constructor' in statusMessages, Object.hasOwn(statusMessages, 'constructor'));
```

```output
Not Found
Not Found
Unknown status
Unknown status
function
true false
```

**Line-by-line explanation.**

1. The keys `200`, `404` and `500` are stored as the strings `'200'`, `'404'` and `'500'`.
2. `Object.hasOwn(statusMessages, code)` asks whether the table itself has the key. A number is fine because the key is converted to text, so `messageFor(404)` and `messageFor('404')` agree.
3. `418` is not in the table, so the `return 'Unknown status'` line runs.
4. `messageFor('constructor')` also gives `'Unknown status'`. The last two lines show why the check matters: `statusMessages['constructor']` is a function (inherited from the master object) and `'constructor' in statusMessages` is `true`, but `Object.hasOwn` correctly says `false`.

### Example 2: Index an array instead of scanning it

**Problem.** Find a student by id in an array. Count how many records a scan looks at, then do the same lookup through a table built once.

**Plan.**

```text
scan: walk the list, add 1 to "looked" for each record, stop at a matching id
table: for each student, byId[student.id] = student    (one pass)
then: byId[id] answers a question in one step
```

**Code and verified output.**

```js
const students = [
  { id: 'S17', name: 'Maya', grade: 91 },
  { id: 'S04', name: 'Omar', grade: 78 },
  { id: 'S23', name: 'Lena', grade: 85 },
  { id: 'S09', name: 'Ravi', grade: 64 },
];

function scanForStudent(list, id) {
  let looked = 0;
  for (const student of list) {
    looked += 1;
    if (student.id === id) {
      return { student, looked };
    }
  }
  return { student: undefined, looked };
}

const byId = {};
for (const student of students) {
  byId[student.id] = student;
}

console.log(scanForStudent(students, 'S23').looked);
console.log(scanForStudent(students, 'S99').looked);
console.log(byId['S23'].name, byId['S99']);
console.log(Object.keys(byId));
```

```output
3
4
Lena undefined
[ 'S17', 'S04', 'S23', 'S09' ]
```

**Line-by-line explanation.**

1. `scanForStudent` is the slow idea. `looked` counts the records inspected. A hit at position 3 costs 3 looks, and a miss costs one look per record.
2. The loop `for (const student of students)` runs once, and `byId[student.id] = student` writes one entry per record: the id is the key and the whole record is the value (Template 2).
3. `byId['S23'].name` is one lookup plus one ordinary property read, so it prints `Lena`. The table holds the **same** record object as the array (no copy).
4. `byId['S99']` is a miss, so it is `undefined`. No error occurs, and no other record had to be examined.
5. `Object.keys(byId)` shows the keys in the order they were added (`'S17'` is not a whole number, so rule 2 of section C6 applies).

### Example 3: Group items by a key

**Problem.** Group fruit names by their first letter, then print the groups with the biggest group first.

**Plan.**

```text
groups = empty table
for each word:
    letter = first character of the word
    if groups has no entry for letter: create an empty list
    add the word to that list
then: sort the entries by list length, biggest first, and print them
```

**Code and verified output.**

```js
const words = ['apple', 'avocado', 'banana', 'blueberry', 'cherry', 'apricot'];
const groups = {};
for (const word of words) {
  const letter = word[0];
  if (!Object.hasOwn(groups, letter)) {
    groups[letter] = [];
  }
  groups[letter].push(word);
}
console.log(groups);

const biggestFirst = Object.entries(groups).sort((left, right) => right[1].length - left[1].length);
for (const [letter, members] of biggestFirst) {
  console.log(letter + ': ' + members.join(', ') + ' (' + members.length + ')');
}
```

```output
{
  a: [ 'apple', 'avocado', 'apricot' ],
  b: [ 'banana', 'blueberry' ],
  c: [ 'cherry' ]
}
a: apple, avocado, apricot (3)
b: banana, blueberry (2)
c: cherry (1)
```

**Line-by-line explanation.**

1. `word[0]` is the first character, and it becomes the key.
2. `!Object.hasOwn(groups, letter)` is `true` the first time a letter is seen. Then `groups[letter] = []` creates an empty list. This is the "create before you use" rule.
3. `groups[letter].push(word)` now always works, because the list exists. The trace is in Dry run 1.
4. `Object.entries(groups)` turns the table into an array of `[letter, list]` pairs, which `.sort(...)` can order. The comparator `right[1].length - left[1].length` puts longer lists first. (An object cannot be sorted, which is why the sorting happens on the array of entries.)
5. The `for...of` loop unpacks each pair into `letter` and `members` and prints one line per group.

### Example 4: Invert a mapping

**Problem.** Turn a code-to-country table into a country-to-code table. Then invert a table where two keys share a value, and keep everybody.

**Plan.**

```text
for each [key, value] entry: write inverse[value] = key
if values can repeat: inverse[value] must be a list, built like a group
```

**Code and verified output.**

```js
const codeToCountry = { FR: 'France', DE: 'Germany', ES: 'Spain' };
const countryToCode = {};
for (const [code, country] of Object.entries(codeToCountry)) {
  countryToCode[country] = code;
}
console.log(countryToCode);
console.log(countryToCode['Spain']);

const teamOf = { Ana: 'red', Ben: 'blue', Cy: 'red' };
const lastWins = {};
const membersOf = {};
for (const [person, team] of Object.entries(teamOf)) {
  lastWins[team] = person;
  if (!Object.hasOwn(membersOf, team)) {
    membersOf[team] = [];
  }
  membersOf[team].push(person);
}
console.log(lastWins);
console.log(membersOf);
```

```output
{ France: 'FR', Germany: 'DE', Spain: 'ES' }
ES
{ red: 'Cy', blue: 'Ben' }
{ red: [ 'Ana', 'Cy' ], blue: [ 'Ben' ] }
```

**Line-by-line explanation.**

1. `for (const [code, country] of Object.entries(codeToCountry))` visits each pair. The new table swaps the roles: `country` is the key and `code` is the value.
2. The three countries are all different, so nothing is lost and `countryToCode['Spain']` is `'ES'`.
3. In `teamOf` the value `'red'` appears twice. `lastWins[team] = person` writes `'red'` twice, and the second write (`Cy`) **replaces** the first (`Ana`). Ana has silently vanished.
4. `membersOf` treats the team as a group key (Template 3), so both people are kept: `red` maps to `['Ana', 'Cy']`. Dry run 2 traces it. When values may repeat, invert into lists.

### Example 5: The surprises, side by side

**Problem.** Show that keys are strings, that whole-number keys jump to the front, and that `Object.create(null)` gives a table with no inherited keys.

**Plan.** Store the number `2` and the text `'2'`, store two different objects as keys, list the keys of a mixed table, and compare a plain table with a null-prototype one.

**Code and verified output.**

```js
const mixed = {};
mixed[2] = 'number two';
mixed['2'] = 'text two';
mixed[{ id: 1 }] = 'first object';
mixed[{ id: 2 }] = 'second object';
console.log(mixed);
console.log(Object.keys({ b: 1, 10: 'x', a: 2, 9: 'y' }));

const safe = Object.create(null);
safe.apple = 3;
console.log('constructor' in {}, 'constructor' in safe);
console.log(Object.keys(safe), Object.hasOwn(safe, 'apple'));
console.log(safe);
```

```output
{ '2': 'text two', '[object Object]': 'second object' }
[ '9', '10', 'b', 'a' ]
true false
[ 'apple' ] true
[Object: null prototype] { apple: 3 }
```

**Line-by-line explanation.**

1. `mixed[2]` and `mixed['2']` are the same key, so only `'text two'` survives. The two object keys both turn into `'[object Object]'`, so they share one entry and the later write wins.
2. The second `console.log` lists `9` and `10` first, in number order, then `b` and `a` in the order they were written (section C6).
3. `'constructor' in {}` is `true` (inherited), but `'constructor' in safe` is `false` because `safe` has no master object.
4. `Object.hasOwn(safe, 'apple')` still works on the null-prototype object, and printing it shows `[Object: null prototype]`.

## F. Manual dry runs

### Dry run 1: Grouping words by first letter

Using Example 3, the table starts empty (`groups = {}`).

| Step | `word` | `letter` | `Object.hasOwn(groups, letter)` | `groups` after the step |
|---|---|---|---|---|
| 1 | `'apple'` | `'a'` | `false`, so create `[]` | `{ a: ['apple'] }` |
| 2 | `'avocado'` | `'a'` | `true` | `{ a: ['apple', 'avocado'] }` |
| 3 | `'banana'` | `'b'` | `false`, so create `[]` | `{ a: [...2 words], b: ['banana'] }` |
| 4 | `'blueberry'` | `'b'` | `true` | `{ a: [...2 words], b: ['banana', 'blueberry'] }` |
| 5 | `'cherry'` | `'c'` | `false`, so create `[]` | `{ a: [...2 words], b: [...2 words], c: ['cherry'] }` |
| 6 | `'apricot'` | `'a'` | `true` | `{ a: ['apple', 'avocado', 'apricot'], b: [...2 words], c: ['cherry'] }` |

The list is created only on the first visit to a letter, and later visits only add. The table gathers `'apricot'` with the other `a` words even though it comes last in the input.

### Dry run 2: Inverting into lists

Using the second half of Example 4. Both tables start empty, and we follow `membersOf`.

| Step | `person` | `team` | `Object.hasOwn(membersOf, team)` | `membersOf` after the step |
|---|---|---|---|---|
| 1 | `'Ana'` | `'red'` | `false`, so create `[]` | `{ red: ['Ana'] }` |
| 2 | `'Ben'` | `'blue'` | `false`, so create `[]` | `{ red: ['Ana'], blue: ['Ben'] }` |
| 3 | `'Cy'` | `'red'` | `true` | `{ red: ['Ana', 'Cy'], blue: ['Ben'] }` |

Compare with `lastWins`: after step 3 it holds `{ red: 'Cy', blue: 'Ben' }`, because writing `lastWins['red']` a second time replaced `'Ana'`.

### Dry run 3: Where does `table['toString']` come from?

Take `const prices = { tea: 3 };`. The card `prices` has one own line. Its master card holds `toString`, `constructor` and a few other helper lines.

| Expression | On the own card? | On the master card? | Result |
|---|---|---|---|
| `prices['tea']` | yes | (not looked at) | `3` |
| `prices['toString']` | no | yes | a function |
| `prices['milk']` | no | no | `undefined` |
| `'toString' in prices` | no | yes | `true` |
| `Object.hasOwn(prices, 'toString')` | no | (never looked at) | `false` |

The second row is the whole problem: a read that should have been a miss quietly returned something. Only the last row asked the question we meant.

## G. Common mistakes

### Mistake 1: Using truthiness as the existence check

**What you will see.** A key that is really there is reported as missing, usually when its value is `0` or an empty string.

```js
const stock = { apples: 0, pears: 4 };

function listedWrong(item) {
  if (stock[item]) {
    return true;
  }
  return false;
}

console.log(listedWrong('apples'), listedWrong('pears'));
console.log(Object.hasOwn(stock, 'apples'));
```

```output
false true
true
```

**Why.** `if (stock[item])` asks "is the value truthy?", and `0` is not. The key `apples` exists, with the value 0.

**Fix.** Ask about the key, not the value: `Object.hasOwn(stock, item)`.

### Mistake 2: Trusting a plain read with outside keys

**What you will see.** A function or other strange value where you expected "not found".

```js
const prices = { tea: 3, coffee: 4 };
const word = 'constructor';
console.log(prices[word] ?? 'not on the menu');
console.log(Object.hasOwn(prices, word) ? prices[word] : 'not on the menu');
```

```output
[Function: Object]
not on the menu
```

**Why.** `prices['constructor']` is found on the master object, so it is not `undefined` and `??` keeps it.

**Fix.** Use `Object.hasOwn` before reading, or build the table with `Object.create(null)`.

### Mistake 3: Expecting keys to keep their type

**What you will see.** Comparisons with numbers fail, and different objects overwrite each other.

```js
const table = { 1: 'one', 2: 'two' };
const firstKey = Object.keys(table)[0];
console.log(firstKey === 1, firstKey === '1', typeof firstKey);

const ages = {};
const ana = { name: 'Ana' };
const ben = { name: 'Ben' };
ages[ana] = 30;
ages[ben] = 25;
console.log(Object.keys(ages), ages[ana]);
```

```output
false true string
[ '[object Object]' ] 25
```

**Why.** Every key becomes a string. Both objects turn into `'[object Object]'`, so the second write replaced the first.

**Fix.** Compare keys as strings (or convert with `Number(key)`). Use a string such as `ana.name` as the key, or store records in an array.

### Mistake 4: Adding to a group that does not exist yet

**What you will see.**

```text
TypeError: Cannot read properties of undefined (reading 'push')
```

```js
const groups = {};
for (const word of ['apple', 'banana']) {
  groups[word[0]].push(word);
}
```

**Why.** On the first word, `groups['a']` is `undefined`, and a dot after `undefined` throws.

**Fix.** Create the list first with Template 3: `if (!Object.hasOwn(groups, key)) { groups[key] = []; }`.

### Mistake 5: Relying on the order of number-like keys

**What you will see.** Entries come out in a different order from the order you added them.

```js
const arrivals = {};
arrivals[30] = 'Zed';
arrivals[5] = 'Amy';
arrivals[12] = 'Bo';
console.log(Object.keys(arrivals));
```

```output
[ '5', '12', '30' ]
```

**Why.** Whole-number keys are always listed first, in ascending number order (section C6).

**Fix.** If arrival order matters, keep the ids in an array (`order.push(id)`), or use a key that is not a plain whole number, such as `'id30'`.

### Mistake 6: Giving every group the same list

**What you will see.** Adding to one group changes all of them.

```js
const shared = [];
const groups = { even: shared, odd: shared };
groups.even.push(2);
groups.odd.push(3);
console.log(groups);
```

```output
{ even: [ 2, 3 ], odd: [ 2, 3 ] }
```

**Why.** `shared` is one list, and both keys hold an arrow to it (the reference picture from objects-basics).

**Fix.** Write a fresh `[]` for each key: `{ even: [], odd: [] }`, or create each list at the moment it is needed (Template 3).

## H. Guided exercises

### Guided exercise 1: Predict, then run

Work out what this prints before you run it.

```js
const bag = { gold: 0, 3: 'x', silver: undefined };
console.log(bag.silver !== undefined, 'silver' in bag, Object.hasOwn(bag, 'silver'));
console.log(bag[3] === bag['3'], Object.hasOwn(bag, 'toString'), 'toString' in bag);
console.log(Object.keys(bag));
```

<details><summary>Check your answer</summary>

It prints `false true true`, then `true false true`, then `[ '3', 'gold', 'silver' ]`.

- The key `silver` exists but holds `undefined`, so the first test says no while `in` and `hasOwn` say yes.
- `3` and `'3'` are one key. `toString` is inherited, so `hasOwn` says `false` and `in` says `true`.
- The whole-number key `'3'` comes first, then `gold` and `silver` in the order they were written.

</details>

### Guided exercise 2: Replace an if-chain with a table

This function is correct but long. Rewrite it with a lookup table so that adding a new zone means adding one line, and unknown zones give `-1`.

```js
function shippingDays(zone) {
  if (zone === 'local') {
    return 1;
  } else if (zone === 'national') {
    return 3;
  } else if (zone === 'overseas') {
    return 10;
  }
  return -1;
}
```

<details><summary>Check your answer</summary>

```js
const daysByZone = { local: 1, national: 3, overseas: 10 };

function shippingDays(zone) {
  return Object.hasOwn(daysByZone, zone) ? daysByZone[zone] : -1;
}
```

The facts now sit in one table and the function only asks a question. `Object.hasOwn` keeps a zone called `'constructor'` from returning a function.

</details>

### Guided exercise 3: Known keys, filled from a condition

Write `splitByPass(scores, passMark)` that returns `{ passed: [...], failed: [...] }`, where `passed` holds the scores that are at least `passMark`. For `([40, 75, 90, 51], 50)` it should return `{ passed: [75, 90, 51], failed: [40] }`.

<details><summary>Check your answer</summary>

```js
function splitByPass(scores, passMark) {
  const result = { passed: [], failed: [] };
  for (const score of scores) {
    const key = score >= passMark ? 'passed' : 'failed';
    result[key].push(score);
  }
  return result;
}
```

When the possible keys are known in advance, you can create all the lists up front, so there is no "create before use" step.

</details>

### Guided exercise 4: List or table?

For each job, say whether an array or a lookup table fits better, and why. (1) The ten most recent search words, newest first. (2) The price of every product, looked up by product code, 2,000 times a day. (3) Each user's profile, found by user id.

<details><summary>Check your answer</summary>

1. **Array.** The order is the point, and a table does not promise the order you want.
2. **Table.** "What goes with this code?" is asked repeatedly, so build the table once and every lookup is one step.
3. **Table.** The user id is a key, and scanning every profile for every request would be slow.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with plain lookups and existence checks, then building tables from arrays, grouping, inverting and entries pipelines, and finish with nested tables and small applications such as Morse decoding, itineraries and a sales report.

Suggested pacing: **problems 1-10** after sections C and D, drawing the table as two columns each time; **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** over two sittings, changing one thing in each solution to see what breaks; then a few of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can explain, with a cloakroom or a similar picture, why a table lookup beats scanning a list for repeated questions.
- [ ] I can write a table from an array of records, keyed by one field, and look a record up by that key.
- [ ] I can test for a key with `Object.hasOwn` and explain what goes wrong with `if (table[key])` and with `in`.
- [ ] I can explain what an inherited key is and show one (`'constructor'` or `'toString'`).
- [ ] I can group items by a key with the "create the list, then add" pattern.
- [ ] I can invert a mapping, and say what happens when two keys share a value.
- [ ] I can predict how keys are turned into strings, and the order `Object.keys` returns them in.
- [ ] I can build a safe dictionary with `Object.create(null)` and say when I need one.
- [ ] I can read and build a nested lookup, and guard a missing level.
- [ ] I can write an entries pipeline: `Object.entries`, then array tools, then a loop or `Object.fromEntries`.
- [ ] I can state the time and extra memory of building a table and of one lookup.

## K. Revision

### Recap

A lookup table is a plain object used to answer "what goes with this key?" in about one step, however many entries it holds. It trades one O(n) pass and O(n) memory for fast repeated questions. Its four jobs are translating, indexing, grouping and inverting. Plain objects bring surprises: inherited keys such as `constructor` (so test with `Object.hasOwn`), keys that are always strings, and whole-number keys that jump to the front. For keys from outside, `Object.create(null)` gives a table with nothing inherited. `Object.entries` and `Object.fromEntries` move between tables and arrays.

### Rules to remember

- Ask "is the key there?" with `Object.hasOwn(table, key)`, never with truthiness, and prefer it to `in`.
- Every key is a string. Never use an object as a key.
- Whole-number keys come first in ascending order. Keep an array when order matters.
- Create the list before you add to it.
- One key holds one value. Inverting loses entries when values repeat, so invert into lists.
- A table of records holds references, not copies.
- Build once in O(n), then each lookup is O(1) on average.

### Self-test

1. Why is `Object.hasOwn(table, key)` safer than `table[key] !== undefined`?

<details><summary>Answer</summary>

`table[key] !== undefined` is fooled by inherited keys (`table['toString']` is a function) and by keys whose stored value is `undefined`. `Object.hasOwn` asks only whether the table itself has an entry with that key.

</details>

2. After `const t = {}; t[1] = 'a'; t['1'] = 'b';`, how many entries does `t` have, and what does `t[1]` return?

<details><summary>Answer</summary>

One entry. Keys are converted to strings, so `1` and `'1'` are the same key, and `t[1]` returns `'b'` because the second write replaced the first.

</details>

3. What does `Object.keys({ z: 1, 2: 'b', a: 3, 1: 'c' })` return?

<details><summary>Answer</summary>

`['1', '2', 'z', 'a']`. The whole-number keys come first in ascending order, then the other keys in the order they were added.

</details>

4. You must group 1,000 words by first letter. Why does `groups[letter].push(word)` crash on its own, and what fixes it?

<details><summary>Answer</summary>

The first time a letter appears, `groups[letter]` is `undefined`, and `undefined.push` throws a `TypeError`. Create the list first: `if (!Object.hasOwn(groups, letter)) { groups[letter] = []; }`.

</details>

5. You have 2,000 records and must answer 2,000 "find the record with this id" questions. Compare scanning with a table, using n for the number of records.

<details><summary>Answer</summary>

Scanning costs up to n looks per question, so about n × n = 4,000,000 looks in total. Building a table is one O(n) pass, and each later lookup is O(1) on average, so the total is about n + n = 4,000 steps, at the price of O(n) extra memory.

</details>

**Previous:** [Strings and Character Processing](../04-strings-and-character-processing/lesson.md) · **Next:** [Map and Set](../06-map-and-set/lesson.md)
