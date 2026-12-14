# Frequency Counters

> **Phase 3 · Topic 7 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Map and Set](../06-map-and-set/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A librarian wants to know which books were borrowed most this year. Election volunteers tally ballots. A word game checks whether the tiles on your rack can spell a word. A support team wants the five most common error messages out of a million log lines. Each one asks: **how many times does each thing appear?** The answer is a **frequency table**, a small table that pairs each thing with the number of times it showed up.

You will meet frequency tables in many places:

- **In real programs.** Word counts in an editor, "top pages" on a website, error summaries from logs, inventory checks ("do we have enough of every part for this order?"), poll results.
- **In comparing collections.** Are two words made from the same letters (an **anagram**)? Can a magazine supply every letter of a ransom note? You build a table for each side and compare them.
- **In interviews.** Valid Anagram, Ransom Note, First Unique Character, Majority Element and Top K Frequent Elements are all frequency-table problems, and so are the first steps of harder ones.
- **In speed.** Recounting the input for every different item costs about n × n steps. A table is built in one pass, about n steps: the "build once, then look up" idea from [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md).
- **In later topics.** Phase 7 hash techniques and sliding windows build on these habits.

## B. Prerequisites

- `Map` with `get`, `set`, `has`, `size`, `for (const [key, value] of map)` and `Array.from`: [Map and Set](../06-map-and-set/lesson.md).
- Plain objects as tables, `Object.hasOwn`, and object keys becoming strings: [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md).
- Looping over a string, `toLowerCase`, `split`: [Strings and Character Processing](../04-strings-and-character-processing/lesson.md).
- Sorting with a comparator function: [Sorting Basics](../03-sorting-basics/lesson.md).
- Counters and arrays of counters: [Counting and Basic Frequency Problems](../../02-logic-building/04-counting-problems/lesson.md).
- Arrays, `map`, `slice`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Tracing code by hand: [Problem Statements, Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 The tally sheet

Imagine an election. Ten thousand ballots sit in a box, each with one name written on it. There are two ways to find out who won.

**Way one.** Take the first candidate's name and go through all ten thousand ballots counting it. Then do the same for the second candidate, and the third. With 50 candidates you have looked at 500,000 ballots.

**Way two.** Hold a sheet of paper with two columns: *name* and *tally*. Take the ballots out one at a time. When a ballot says "Maya", find Maya's row and add a mark, or write her name with a first mark if she has no row yet. You look at each ballot **once**. At the end the sheet answers every question about the vote without opening the box again.

That sheet is a **frequency table**. The **frequency** of something is how many times it occurs. In JavaScript the sheet is a `Map` (or an object) whose **keys** are the counted things and whose **values** are the counts.

### C.2 The recipe

```text
1. Start with an empty table.
2. Look at each item once.
     If the table already has the item: add 1 to its count.
     Otherwise: add the item with a count of 1.
3. Use the table to answer questions.
```

The table remembers **what** appeared and **how many times**, but not **where** each item was. (A `Map` does remember the order in which each key was *first* added, which helps settle ties.) When a question needs positions, such as "which is the first item that appears only once?", take a **second pass** over the original input with the finished table in your hand.

### C.3 Object or Map?

Both work. For counting, remember this:

| | Map | Plain object |
|---|---|---|
| Number keys | stay numbers (`3` is still `3`) | become text (`'3'`) |
| Odd keys such as `'constructor'` | no surprise | inherited, so a plain read lies |
| Order of keys | first-seen order | whole-number keys first, ascending |
| Different keys | `counts.size` | `Object.keys(counts).length` |

Use a **Map** by default. An object is fine for letters you control, or when the answer must be returned as an object. This lesson shows both.

### C.4 Six jobs a frequency table does

Almost every problem in this topic is one of these jobs, or a mix.

1. **Ask.** "How many times does `'e'` appear?" is one lookup. A key that never appeared has count 0, so ask with `counts.get(key) ?? 0`.
2. **Scan.** "Which item is most frequent? Least frequent? Is there a **majority** (more than half of all items)?" Walk through the table keeping the best entry so far, and decide in advance what happens on a tie.
3. **Compare two tables.** Two words are anagrams when their tables are equal. A **permutation** check is the same idea for lists of numbers. A ransom note can be written when the magazine has at least as many of every letter as the note. Either build both tables and compare them, or build one and **subtract** the other's items from it (Example 2).
4. **Second pass.** Build the table, then walk the original input again and ask the table about each item. "First unique character" works this way.
5. **Sort the entries.** A table has no ranking. For "the top 3 words", turn it into an array of `[key, count]` pairs and sort by count.
6. **Count the counts.** Build a table of the counts themselves: "how many letters appear once, how many twice?" This **frequency of frequencies** answers "do all letters appear equally often?".

### C.5 Speed and memory

Let n be the number of items in the input, and k the number of **different** items (k is at most n). Reading or updating one entry takes about one step on average, so building the table takes about n steps: **O(n) time**. The table holds k entries: **O(k) extra space**. For lowercase letters k never exceeds 26, so the table stays tiny however long the text is. For arbitrary numbers or words, k can be as large as n.

Recounting the input for each different item costs about n × k steps. For 100,000 words with 20,000 different words that is two billion steps, against 100,000 for the table. "About one step" is an honest simplification, since real engines vary; [Phase 4](../../04-complexity-analysis/README.md) explains the notation properly.

### C.6 Does this problem want a frequency table?

Words that point to one: "how many times", "appears exactly / at least / more than", "most / least / top k", "same letters", "anagram", "permutation", "unique", "duplicates", "can be built from", "enough of each".

Signs that another tool fits better:

- The answer depends on **positions or a contiguous stretch** that moves along the data (the sliding window pattern, Phase 7).
- You need a **pair that adds up to a target**, or items **grouped into lists** (hash techniques, Phase 7).
- The items are already **sorted**, so equal items sit side by side and a single counter walk is enough.
- Only a handful of known items exist (digits, dice faces). An array of counters from [Counting Problems](../../02-logic-building/04-counting-problems/lesson.md) is enough.

## D. Syntax and rules

There is no new syntax. You combine tools from Map, objects, loops and sorting into a few templates.

### Template 1: count with a Map

```js
const counts = new Map();
for (const item of items) {
  counts.set(item, (counts.get(item) ?? 0) + 1);
}
```

Piece by piece:

- `for (const item of items)` visits every item once. It also works on a string (you get characters) or on a Map's `values()`.
- `counts.get(item)` returns the count so far, or `undefined` for a new item.
- `?? 0` replaces `undefined` with `0`, so a new item starts from zero. (`||` would also work here, but `??` says exactly what we mean: "use 0 only when nothing is there".)
- `+ 1` adds this occurrence, and `counts.set(item, ...)` stores the new count, replacing the old one.

### Template 2: count with an object

```js
const counts = {};
for (const item of items) {
  if (Object.hasOwn(counts, item)) {
    counts[item] += 1;
  } else {
    counts[item] = 1;
  }
}
```

The `if` asks whether this very object already has the key; the `else` branch creates the entry with its first mark. Writing `counts[item] += 1` **without** this check gives `NaN` for a new key (Mistake 1).

### Template 3: ask, scan, and second pass

```js
const howMany = counts.get(key) ?? 0;        // ask: 0 when the key never appeared

let bestKey = null;                          // scan: find the most frequent key
let bestCount = 0;
for (const [key, count] of counts) {
  if (count > bestCount) {
    bestKey = key;
    bestCount = count;
  }
}

for (const item of items) {                  // second pass over the original input
  if (counts.get(item) === 1) {
    // this item appeared exactly once
  }
}
```

In the scan, `>` keeps the **earlier** key when counts tie, because a Map visits keys in first-seen order and only a strictly bigger count replaces the best. `>=` would pick the later one. For the **least** frequent key, start `bestCount` at `Infinity` and compare with `<`.

### Template 4: compare two tables by subtracting

```js
if (first.length !== second.length) {
  return false;                              // different sizes can never match
}
const available = buildCountMap(first);
for (const item of second) {
  const remaining = available.get(item) ?? 0;
  if (remaining === 0) {
    return false;                            // second needs more of this item than first has
  }
  available.set(item, remaining - 1);
}
return true;
```

For a ransom note the length check is not needed, because the magazine may be longer.

### Template 5: sort the entries

```js
const entries = Array.from(counts);          // an array of [key, count] pairs
entries.sort(function (first, second) {
  if (second[1] !== first[1]) {
    return second[1] - first[1];             // bigger count first
  }
  // tie: decide on purpose, for example alphabetical order of the keys
  if (first[0] < second[0]) return -1;
  if (first[0] > second[0]) return 1;
  return 0;
});
```

`entry[0]` is the key and `entry[1]` is the count. A comparator returns a negative number when `first` goes before `second`, a positive number when it goes after, and `0` for a tie.

### Template 6: count the counts

```js
const countOfCounts = buildCountMap(counts.values());
```

The values of one table become the items of another. After this, `countOfCounts.get(2)` is the number of different keys that appeared exactly twice.

### Rules, each with its reason

1. **Decide the key first.** Are `'A'` and `'a'` the same? `'tea'` and `'tea '`? Normalise (`toLowerCase`, `trim`) **before** counting, because two spellings counted separately cannot be merged afterwards.
2. **Give a missing key a default.** `undefined + 1` is `NaN`, so use `?? 0` or an `if` for the first sighting.
3. **Use a Map when keys come from outside or are numbers.** An object turns number keys into text and reads inherited names such as `'constructor'` as if they were counts.
4. **A key with count 0 is still a key.** After subtracting, `has(key)` is `true` and `size` still includes it. Test the count, not the presence.
5. **Compare tables by content.** `===` on two Maps asks "are these the same object?". Compare `size`, then every entry.
6. **Settle ties on purpose.** Name the tie rule (first seen, smaller key, alphabetical) in your code. A Map's first-seen order makes the first-seen rule free.
7. **Give `sort` a comparator.** Without one, `sort` compares the pairs as text.
8. **State the cost with its letters.** Building is O(n) time and O(k) extra space, with n items and k different items. Sorting the entries adds O(k log k) time.
9. **Do not change the caller's data.** A table is a new object; read the input, do not sort or edit it.

## E. Code examples

The examples share the helper `buildCountMap`, which is Template 1 as a function. Each block repeats it so that it runs on its own.

### Example 1: Build a table with an object and with a Map

**The problem in words.** Count how many times each letter occurs in a word, then count how many times each number occurs in a list.

**The plan.**

```text
make an empty table
for each item: add 1 to its count (start at 1 for a new item)
return the table
```

**The code and its verified output.**

```js
function buildLetterTable(text) {
  const table = {};
  for (const letter of text) {
    if (Object.hasOwn(table, letter)) {
      table[letter] += 1;
    } else {
      table[letter] = 1;
    }
  }
  return table;
}

function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

console.log(buildLetterTable('banana'));
console.log(buildCountMap('banana'));
console.log(buildCountMap([4, 9, 4, 7, 4]));
console.log(buildCountMap([]));
```

```output
{ b: 1, a: 3, n: 2 }
Map(3) { 'b' => 1, 'a' => 3, 'n' => 2 }
Map(3) { 4 => 3, 9 => 1, 7 => 1 }
Map(0) {}
```

**Line by line.**

1. `const table = {};` is the empty sheet, and `for (const letter of text)` visits each character once.
2. `if (Object.hasOwn(table, letter)) { table[letter] += 1; }` the letter has a row, so add a mark.
3. `else { table[letter] = 1; }` the letter is new, so create its row with a count of 1.
4. `buildCountMap` does the same with a Map and the `?? 0` shortcut, and it accepts any list, string or other loopable thing.
5. The four `console.log` lines show an object table, a Map for the same word, a Map with number keys (they stay numbers), and the empty case: no items give an empty table.

### Example 2: Anagrams by comparing two tables

**The problem in words.** Two words are **anagrams** if one can be rearranged into the other, which means they contain exactly the same letters the same number of times. `'listen'` and `'silent'` are anagrams. `'rat'` and `'car'` are not.

**The plan.**

```text
if the lengths differ: return false
build the table for the first word
for each letter of the second word:
    if the table has none of that letter left: return false
    take one away
return true
```

Why it is correct: the lengths are equal, and the second word never asks for more of a letter than the first word has. So the second word uses up exactly as many letters as the first word holds, which leaves nothing over. The two tables are equal.

**The code and its verified output.**

```js
function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function isAnagram(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const available = buildCountMap(first);
  for (const letter of second) {
    const remaining = available.get(letter) ?? 0;
    if (remaining === 0) {
      return false;
    }
    available.set(letter, remaining - 1);
  }
  return true;
}

console.log(isAnagram('listen', 'silent'));
console.log(isAnagram('rat', 'car'));
console.log(isAnagram('aab', 'abb'));
console.log(isAnagram('', ''));
```

```output
true
false
false
true
```

**Line by line.**

1. `if (first.length !== second.length) { return false; }` different lengths cannot match, and this check is what makes the loop below enough.
2. `const available = buildCountMap(first);` is the stock of letters we may use.
3. `const remaining = available.get(letter) ?? 0;` how many of this letter are left; 0 if the first word never had it.
4. `if (remaining === 0) { return false; }` the second word wants a letter that is used up.
5. `available.set(letter, remaining - 1);` takes one letter out of stock.
6. `return true;` every letter was found. `'aab'` against `'abb'` fails on the second `b`, `'rat'` against `'car'` fails on `'c'`, and two empty words are anagrams of each other.

### Example 3: First unique character (a second pass)

**The problem in words.** Return the index of the first character that appears exactly once in the text, or `-1` if there is none. In `'swiss'` the answer is `1`, because `'s'` repeats and `'w'` is the first character that does not.

**The plan.**

```text
build the table of counts
for each index from the start:
    if the count of the character at that index is 1: return the index
return -1
```

The table cannot tell which character came first, so the second pass over the **text** (not over the table) supplies the order.

**The code and its verified output.**

```js
function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function firstUniqueCharacter(text) {
  const counts = buildCountMap(text);
  for (let index = 0; index < text.length; index += 1) {
    if (counts.get(text[index]) === 1) {
      return index;
    }
  }
  return -1;
}

console.log(firstUniqueCharacter('swiss'));
console.log(firstUniqueCharacter('aabb'));
console.log(firstUniqueCharacter('x'));
console.log(firstUniqueCharacter(''));
```

```output
1
-1
0
-1
```

**Line by line.**

1. `const counts = buildCountMap(text);` pass one: count every character.
2. The `for` loop is pass two: it walks the text in order, and `counts.get(text[index]) === 1` asks whether the character at this position is unique.
3. `return index;` the first unique character wins, so we stop at once. `return -1;` means the loop ended without a hit.
4. The four calls show a hit in the middle, no unique character, a one-character text, and an empty text.

### Example 4: The top k words, by sorting the entries

**The problem in words.** Given a list of words and a number `k`, return the `k` most frequent words, most frequent first. When two words tie, the alphabetically earlier word comes first. If there are fewer than `k` different words, return them all.

**The plan.**

```text
build the table of word counts
turn the table into an array of [word, count] pairs
sort: bigger count first, then alphabetical on a tie
take the first k pairs and keep only the words
```

**The code and its verified output.**

```js
function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function topKWords(words, k) {
  const counts = buildCountMap(words);
  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (second[1] !== first[1]) {
      return second[1] - first[1];
    }
    if (first[0] < second[0]) {
      return -1;
    }
    if (first[0] > second[0]) {
      return 1;
    }
    return 0;
  });
  return entries.slice(0, k).map((entry) => entry[0]);
}

const words = ['red', 'blue', 'red', 'green', 'blue', 'red', 'pink'];
console.log(topKWords(words, 2));
console.log(topKWords(words, 3));
console.log(topKWords(words, 0));
console.log(topKWords(words, 10));
```

```output
[ 'red', 'blue' ]
[ 'red', 'blue', 'green' ]
[]
[ 'red', 'blue', 'green', 'pink' ]
```

**Line by line.**

1. `Array.from(counts)` copies the Map's entries into an array of `[word, count]` pairs, because a Map has no `sort`.
2. `return second[1] - first[1];` is positive when `second` has the larger count, which puts `second` first.
3. The two `if` lines break a tie alphabetically (comparing strings with `<` uses alphabetical order).
4. `entries.slice(0, k)` takes at most `k` pairs: the whole array when `k` is too big, nothing when `k` is `0`. `.map((entry) => entry[0])` keeps only the words.
5. The counts are red 3, blue 2, green 1, pink 1, so for `k = 3` the tie between green and pink goes to green.

### Example 5: Counting the counts

**The problem in words.** For a text, report how many different letters appear once, how many appear twice, and so on. In `'mississippi'` the letters are `m` once, `i` four times, `s` four times, `p` twice.

**The plan.**

```text
build the letter table
build a second table whose items are the counts of the first
```

**The code and its verified output.**

```js
function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function countOfCounts(text) {
  const letterCounts = buildCountMap(text);
  return buildCountMap(letterCounts.values());
}

console.log(countOfCounts('mississippi'));
console.log(countOfCounts('aabb'));
console.log(countOfCounts(''));
```

```output
Map(3) { 1 => 1, 4 => 2, 2 => 1 }
Map(1) { 2 => 2 }
Map(0) {}
```

**Line by line.**

1. `buildCountMap(text)` gives `m` 1, `i` 4, `s` 4, `p` 2.
2. `letterCounts.values()` hands over the counts `1, 4, 4, 2` one at a time. Counting them: `1` occurs once, `4` twice, `2` once.
3. In `'aabb'` both letters have count 2, so the second table has one entry. **A table of counts with `size === 1` means every different item appears equally often.**

## F. Manual dry runs

### Dry run 1: Building the table for `'banana'`

| Step | letter | `counts.get(letter)` before | stored | table after |
|---|---|---|---|---|
| start | | | | empty |
| 1 | b | `undefined`, so 0 | 1 | b=1 |
| 2 | a | `undefined`, so 0 | 1 | b=1, a=1 |
| 3 | n | `undefined`, so 0 | 1 | b=1, a=1, n=1 |
| 4 | a | 1 | 2 | b=1, a=2, n=1 |
| 5 | n | 1 | 2 | b=1, a=2, n=2 |
| 6 | a | 2 | 3 | b=1, a=3, n=2 |

The result matches Example 1. Keys sit in first-seen order: b, a, n.

### Dry run 2: `isAnagram('listen', 'silent')` by subtracting

The lengths match (6 and 6). The table from `'listen'` is l=1, i=1, s=1, t=1, e=1, n=1.

| Step | letter of `'silent'` | remaining | action | table after |
|---|---|---|---|---|
| 1 | s | 1 | store 0 | l=1, i=1, s=0, t=1, e=1, n=1 |
| 2 | i | 1 | store 0 | l=1, i=0, s=0, t=1, e=1, n=1 |
| 3 | l | 1 | store 0 | l=0, i=0, s=0, t=1, e=1, n=1 |
| 4 | e | 1 | store 0 | l=0, i=0, s=0, t=1, e=0, n=1 |
| 5 | n | 1 | store 0 | l=0, i=0, s=0, t=1, e=0, n=0 |
| 6 | t | 1 | store 0 | every count is 0 |

The function returns `true`. For `'aab'` against `'abb'` the table is a=2, b=1: the `a` takes a to 1, the first `b` takes b to 0, and the second `b` finds `remaining` equal to 0, so the function returns `false`.

### Dry run 3: `firstUniqueCharacter('swiss')`

Pass one builds the table: s=3, w=1, i=1.

| Index | `text[index]` | count | equals 1? | action |
|---|---|---|---|---|
| 0 | s | 3 | no | go on |
| 1 | w | 1 | yes | return 1 |

The `i` at index 3 is also unique, but the first hit ended the function.

## G. Common mistakes

### Mistake 1: Adding to a count that does not exist yet

**What you will see.** Every count is `NaN`.

```js
const counts = {};
for (const letter of 'aab') {
  counts[letter] += 1;
}
console.log(counts);
```

```output
{ a: NaN, b: NaN }
```

**Why it happens.** The first time a letter appears, `counts[letter]` is `undefined`, and `undefined + 1` is `NaN`, which stays `NaN` forever.

**How to fix it.** Start new keys at 1 with an `if` / `else` (Template 2), or use `(counts.get(item) ?? 0) + 1` with a Map.

### Mistake 2: Words that are also built-in names

**What you will see.** A strange text appears as a count.

```js
const wordCounts = {};
for (const word of ['to', 'be', 'constructor']) {
  wordCounts[word] = (wordCounts[word] || 0) + 1;
}
console.log(wordCounts);
```

```output
{ to: 1, be: 1, constructor: 'function Object() { [native code] }1' }
```

**Why it happens.** A plain object inherits a property named `constructor`. Reading `wordCounts['constructor']` finds that function instead of `undefined`, and adding 1 to a function builds text.

**How to fix it.** Use a Map, or test with `Object.hasOwn(table, key)` as in Template 2, whenever the keys are words typed by people.

### Mistake 3: Comparing two Maps with `===`

**What you will see.** Two identical tables are reported as different.

```js
const first = new Map([['a', 1]]);
const second = new Map([['a', 1]]);
console.log(first === second);
```

```output
false
```

**Why it happens.** `===` on Maps asks "are these the very same object in memory?". Two separate Maps are two objects, however alike they look.

**How to fix it.** Compare the contents: equal `size`, then every `[key, count]` of one table has the same count in the other. Problem 18 asks you to write this.

### Mistake 4: Forgetting the length check in an anagram test

**What you will see.** A longer word is accepted as an anagram of a shorter one.

```js
function isAnagramWithoutLengthCheck(first, second) {
  const available = new Map();
  for (const letter of first) {
    available.set(letter, (available.get(letter) ?? 0) + 1);
  }
  for (const letter of second) {
    const remaining = available.get(letter) ?? 0;
    if (remaining === 0) {
      return false;
    }
    available.set(letter, remaining - 1);
  }
  return true;
}

console.log(isAnagramWithoutLengthCheck('abc', 'ab'));
```

```output
true
```

**Why it happens.** Subtraction proves the second word never needs more than the first word has. It does not prove that nothing is left over: here `c` stays in stock.

**How to fix it.** Return `false` at the start when the lengths differ (Template 4), or check at the end that every remaining count is 0.

### Mistake 5: Expecting object keys to stay numbers

**What you will see.** A "most frequent number" comes back as text.

```js
const numberCounts = {};
for (const value of [3, 3, 5]) {
  numberCounts[value] = (numberCounts[value] || 0) + 1;
}
const keys = Object.keys(numberCounts);
console.log(keys, keys[0] === 3);
```

```output
[ '3', '5' ] false
```

**Why it happens.** Object keys are always text, and `'3' === 3` is `false`. Number-like keys also come out in ascending order, whatever order they arrived in.

**How to fix it.** Count numbers in a Map, where `3` stays `3`, or convert with `Number(key)` when you read the keys back.

### Mistake 6: Sorting the entries without a comparator

**What you will see.** The entries come out in an order that ignores the counts.

```js
const entries = Array.from(new Map([['a', 2], ['b', 10]]));
console.log(entries.sort());
```

```output
[ [ 'a', 2 ], [ 'b', 10 ] ]
```

**Why it happens.** With no comparator, `sort` turns every pair into text (`'a,2'` and `'b,10'`) and orders the text alphabetically. The letter decides and the count is ignored. We wanted `b`, with the larger count, first.

**How to fix it.** Pass a comparator on the counts, such as `(first, second) => second[1] - first[1]`, plus a tie rule (Template 5).

## H. Guided exercises

### Guided exercise 1: Predict the table

What does `buildCountMap([2, 7, 2, 2, 9, 7])` hold, in order? Which key does the scan of Template 3 return as the most frequent? What does `buildCountMap` of its **values** hold, and do the numbers appear equally often?

<details><summary>Check your answer</summary>

The table is `Map(3) { 2 => 3, 7 => 2, 9 => 1 }`. The scan takes `2` (count 3) and never meets a strictly bigger count, so the answer is `2`. The values `3, 2, 1` are all different, so the table of counts is `Map(3) { 3 => 1, 2 => 1, 1 => 1 }`. Its `size` is 3, not 1, so the numbers do **not** appear equally often.

</details>

### Guided exercise 2: Fill in the second pass

`keepSingles(text)` returns the characters that appear exactly once in `text`, in their original order. For `'swiss'` it returns `'wi'`. Fill in the three blanks marked `___`.

```text
function keepSingles(text) {
  const counts = buildCountMap(text);
  let kept = '';
  for (const letter of text) {
    if (___) {
      kept = ___;
    }
  }
  return ___;
}
```

<details><summary>Check your answer</summary>

The blanks are `counts.get(letter) === 1` (this letter appeared exactly once), `kept + letter` (add it to the end) and `kept`. The first pass builds the table and the second pass walks the **text**, so the order of the letters is preserved. For `'banana'` the result is `'b'`, and for `'aabb'` it is `''`.

</details>

### Guided exercise 3: Object or Map?

For each task, choose an object or a Map and give one reason.

1. Count the lowercase letters of a text.
2. Count the words in a message typed by users.
3. Count how often each number appears in an array, then return the most frequent number.
4. Count the letters and return the table as JSON text.

<details><summary>Check your answer</summary>

1. Either. The keys are letters you control, so an object is short and safe.
2. A Map. A user may type `constructor`, which an object reads as an inherited property.
3. A Map. The answer must be a number, and object keys turn into text.
4. An object. `JSON.stringify` prints a Map as `{}`. (`Object.fromEntries(map)` converts it first.)

</details>

## I. Practice problems

Now it is your turn. The file [problems.md](./problems.md) holds 50 problems that move from building tables to comparing, scanning, second passes, sorting entries and counting counts. Full solutions with dry runs and complexity notes follow at the end of the file.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Write the table by hand for a tiny input first.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, say your key choice and your tie rule out loud before coding.
4. For 31 to 40, name which of the six jobs from C.4 the problem needs.
5. Treat 41 to 50 as interview practice: first the table, then the one extra idea that makes the problem work.
6. Do not open a solution until you have attempted the problem.

## J. Mastery checklist

- [ ] I can build a frequency table for characters, words and numbers with both a Map and an object.
- [ ] I can explain why `counts[key] += 1` fails for a new key, and write two ways to start the count correctly.
- [ ] I can say when to choose a Map instead of an object for a frequency table.
- [ ] I can find the most and the least frequent key and state my tie rule.
- [ ] I can decide whether two words or lists have the same items by comparing tables.
- [ ] I can use a second pass over the input to answer "first unique" style questions.
- [ ] I can turn a table into sorted `[key, count]` pairs with a correct comparator and tie-break.
- [ ] I can build a table of counts and use its `size` to test for equal usage.
- [ ] I can state the time as O(n) and the space as O(k), and say what n and k stand for.
- [ ] I can fix the six bugs from section G in code I have not seen before.

## K. Revision

### Recap

A frequency table pairs every different item with the number of times it appears, and it is built in one pass: look the item up, start at 0 for a new one, add 1, store. Once built, it answers how-many questions, finds the most and least common items, compares two collections, supports a second pass for order-dependent questions and, after sorting its entries, ranks the top k. A table of counts shows whether items are used equally often. Building costs O(n) time and O(k) extra space, with n items and k different ones.

### Rules to remember

- Keys are the items, values are the counts. Build: look up with `?? 0`, add 1, store.
- Normalise the keys (case, spaces) before counting.
- Use a Map for numbers and for words from outside.
- A zero count is still a present key; test the count.
- Compare tables by content, never with `===`.
- Settle ties on purpose, and sort entries with a comparator on `entry[1]`.
- Time O(n) to build, extra space O(k); sorting entries adds O(k log k).

### Self-test

1. What are the three steps of the frequency-table recipe?

<details><summary>Answer</summary>

Start with an empty table. For each item, add 1 to its count if the table has it, or add it with a count of 1 if not. Then use the table to answer questions.

</details>

2. Why does `counts[letter] += 1` produce `NaN` for the first `'a'`, and how do you avoid it?

<details><summary>Answer</summary>

`counts['a']` is `undefined` before the first sighting, and `undefined + 1` is `NaN`. Avoid it by starting a new key at 1 (`if` / `else` with `Object.hasOwn`), or by reading with `?? 0` as in `(counts.get(item) ?? 0) + 1`.

</details>

3. Why is a second pass over the input needed for "first unique character", and not just a pass over the table?

<details><summary>Answer</summary>

The table records counts, not positions. To find the **first** character with count 1 you must walk the characters in their original order and look each one up.

</details>

4. Two words have equal length, and the second never asks for more of a letter than the first has. Why are they anagrams?

<details><summary>Answer</summary>

Both words have the same total length, and the second takes only letters the first holds. Nothing is left over, so every count reaches 0 together and the two tables are equal.

</details>

5. For a text of n characters with k different characters, what are the time and the extra space of building its frequency table?

<details><summary>Answer</summary>

Time O(n), because each character is looked up and updated once. Extra space O(k), one entry per different character. Since k is at most n, the space is never worse than O(n), and for lowercase letters it is at most 26 entries.

</details>

**Previous:** [Map and Set](../06-map-and-set/lesson.md) · **Next:** [Matrices and Two-Dimensional Arrays](../08-matrices-and-2d-arrays/lesson.md)
