# Hash Map and Hash Set Techniques

> **Phase 7 · Topic 1 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Think about a theatre coat check. You hand over a coat and receive ticket 47. At the end of the night you show ticket 47 and the attendant walks straight to hook 47. Without tickets she would have to try every coat on every hook, and the queue would grow with every guest. Programs face the same choice all day: **search through everything, or look the answer up.**

- **Duplicate detection.** A sign-up form says "this email is already taken". A log analyser spots the first request id that appears twice.
- **Matching.** A payments system pairs a payment with the invoice whose amount is "payment minus fee". A shop checks whether a gift card can be split across two items.
- **Grouping.** A photo app groups pictures of the same person. A search engine treats `listen` and `silent` as the same bag of letters.
- **Caching.** A web page remembers the answer to an expensive calculation for each input, so the second visitor does not pay for it.

In data structures and algorithms (DSA), this is usually the **first pattern** to try, because it turns a slow "for every item, search the rest" idea (about n × n steps) into a single pass (about n steps). The classic exercises are two sum, contains-duplicate, group anagrams, longest consecutive sequence and "count pairs that add up to k". The same machinery returns later as the "visited" set of a graph search, the prefix-sum map, and memoization in dynamic programming.

This topic is mostly about **recognition**. You already know how `Map` and `Set` work. Here you learn to hear the words in a problem statement that say "look it up", and the words that say "a hash will not help here".

## B. Prerequisites

- `Map` and `Set` methods, and why `has` is safer than a truthy check: [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Objects as lookup tables, and building a table of lists: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md).
- Plain frequency tables, which this lesson does **not** repeat: [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md).
- Why a hash table finds a key in about one step on average: [Hashing, Hash Tables and Sets](../../05-data-structures/06-hash-tables-and-sets/lesson.md).
- Comparing a brute-force idea with an improved one, with Big O: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Sorting a copy, because sorting is the main rival of hashing: [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md).
- Tracing code by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 Look it up instead of searching

The coat check is a **hash map**: the ticket is the **key** and the coat is the **value**. A `Map` answers "do you hold key K, and what goes with it?" in about the same time whether it holds ten entries or ten million. Computer scientists write that as **O(1) on average**. A `Set` is the same idea without values: it only answers "is K in here?".

An array cannot do this. To ask "is 42 in the array?" you look at the items one by one, which costs up to n steps. Inside a loop that runs n times, the total is n × n.

There is a price: a hash structure needs **extra memory** (O(n) for n items) and a moment to build. You trade space for time.

> **The core move:** when your code searches an array for something you could name exactly, remember the items in a `Set` or `Map` and look them up instead.

### C.2 The signal: an inner loop that is really a search

Most hash problems begin as a nested loop whose inner loop only exists to find one thing:

```text
for each item x:
    for each other item y:
        if y is what x needs: ... use it ...
```

Before changing anything, answer three questions:

1. **What exactly is the inner loop searching for?** If you can compute it from `x` alone, that value is the **complement** of `x`. In "two numbers that add up to 9", the complement of 4 is 5.
2. **What must I remember to answer instantly?** If only presence matters, use a `Set`. If you also need a position, a count or a list, use a `Map`.
3. **Do I remember each item before or after asking about it?** This decides whether an item may match itself.

### C.3 The eight techniques

Almost every hash exercise is one of these. The signal words are what you listen for in the statement.

| # | Technique | Signal words | What you store |
|---|---|---|---|
| 1 | **Seen set** | "duplicate", "first repeat", "already visited" | a `Set` of what has been seen |
| 2 | **Complement lookup** | "two numbers that add up to", "difference of k" | a `Set` or `Map` of earlier values |
| 3 | **Index map** | "position of", "last time", "first and last" | a `Map` from value to index |
| 4 | **Grouping by canonical key** | "group", "same letters", "equivalent" | a `Map` from key to list of members |
| 5 | **Mapping check** | "one-to-one", "same pattern", "isomorphic" | two `Map`s, one per direction |
| 6 | **Set operations and run starts** | "in both", "in either", "consecutive" | one or more `Set`s |
| 7 | **Pair counting** | "how many pairs" | a `Map` from value (or key) to count |
| 8 | **Caching** | "same input again", "expensive to compute" | a `Map` from input to answer |

**Seen set.** Walk once and ask "met before?" before adding each item. The first "yes" is the first repeat.

**Complement lookup.** For each item compute the partner it needs and ask whether that partner appeared earlier. The partner is not always a subtraction: it can be `x + k`, a negative, a quotient, or the other half of a word.

**Index map.** Store *where* a value was seen, which answers "how far back was its twin?" and "how long is the span from first to last?".

**Grouping by a canonical key.** A **canonical key** is a label computed from an item so that items you consider the same get the identical label, and different items get different labels. For anagrams the label can be the letters sorted: `tea` and `eat` both become `aet`. One `Map` from label to list then does the grouping with no pairwise comparisons.

**Mapping check.** "Same shape" means each letter of the first string maps to exactly one letter of the second **and no two letters share an image**. The second condition is why a check needs a map in both directions.

**Set operations and run starts.** Intersection, union and difference are loops with `has`. For "consecutive numbers", put the numbers in a `Set` and start counting a run only at a number whose predecessor is missing.

**Pair counting.** Do not list pairs, count them: for each item add "how many earlier items complete a pair with me?" to a total, then record the item.

**Caching.** Before computing, ask a `Map` whether this input was answered already. It is "have I seen it?" asked about the inputs of a function.

### C.4 Choosing the container and the key

Use a **`Set`** when only "seen or not" matters, and a **`Map`** when you need a position, a count, a list or a second value. Both remember insertion order, but neither keeps items sorted.

The **key** is what you look things up by:

- Numbers and strings are compared **by value**: `new Set([3, 3]).size` is 1.
- Arrays and objects are compared **by identity** (are they the same object in memory?). Two separate `[1, 2]` arrays are two different keys. When the thing to look up is a list or a pair, turn it into a **string key** such as `'1,2'`.
- A good key is cheap to compute, equal for things that should match, and different for things that should not. A separator keeps `1,11` different from `11,1`.

### C.5 When hashing does not apply

Hashing is a hammer for **exact matches**. Stop and think when the statement needs something else.

- **Order or ranges.** "Smallest", "largest", "closest to", "between", "sorted", "the kth": a hash keeps no order. Sorting, binary search or a heap fits better.
- **Inexact matching.** "Within 3 of each other" or "starts with" cannot be answered by one exact lookup. (Bucketing values into ranges is a trick you will meet, but ask whether sorting is simpler.)
- **Sorted input and O(1) extra space.** Two pointers (next topic) does the job with no structure.
- **A contiguous stretch with a rule.** "Longest stretch where ..." is a sliding window. A hash may help inside it, but the window is the main idea.
- **Tiny inputs or expensive keys.** For five items a loop is as fast as building a `Map`. A 1,000-letter string as a key costs as much as the search it saved.
- **Keys that can change.** An object used as a key and then modified is a bug. Use a string snapshot.

### C.6 Questions to ask, in order

```text
1. Is a loop searching for an exact value I can compute?       -> look it up (Set or Map)
2. Is the question "have I seen this before?"                  -> seen Set (a Map if the position matters)
3. Must items that "count as equal" be grouped?                -> canonical key, Map of lists
4. Do I need a position, a count or a list per value?          -> Map
5. Does it say closest, sorted, between or smallest?           -> hashing alone will not do; sort or search
6. Is n tiny, or must extra space be O(1)?                     -> a plain loop or two pointers
```

### C.7 Brute force versus hash

| Task | Brute-force idea | Time | Hash idea | Time | Extra space |
|---|---|---|---|---|---|
| Any value twice? | compare every pair | O(n²) | seen `Set` | O(n) | O(n) |
| Two numbers adding to a target | try every pair | O(n²) | complement lookup | O(n) | O(n) |
| Group anagrams | compare each word with each group | O(n²k) | canonical key | O(n k log k) | O(n k) |
| Count pairs with a given sum | try every pair | O(n²) | `Map` of counts | O(n) | O(n) |
| Longest run of consecutive numbers | scan from each number | O(n²) | `Set` and run starts | O(n) | O(n) |

Here n is the number of items and k is the length of one word. Hash times are **averages**, because a lookup is O(1) on average and can degrade in rare worst cases. Sorting instead costs O(n log n) time, so compare, do not assume.

## D. Syntax and rules

No new syntax: you combine `Map`, `Set`, loops and a few habits. Most exercises are one of these templates with a small change.

### Template 1: seen set

```js
const seen = new Set();
for (const item of items) {
  if (seen.has(item)) {
    // a repeat: use it, count it, or return it
  }
  seen.add(item);
}
```

### Template 2: complement lookup (look up first, store second)

```js
const positionOf = new Map(); // value -> index where it was seen
for (let index = 0; index < numbers.length; index += 1) {
  const needed = target - numbers[index]; // the complement
  if (positionOf.has(needed)) {
    // pair found: positionOf.get(needed) and index
  }
  positionOf.set(numbers[index], index); // remember AFTER asking
}
```

### Template 3: group by a canonical key

```js
const groups = new Map();
for (const item of items) {
  const key = makeKey(item); // same key for items that count as equal
  if (!groups.has(key)) {
    groups.set(key, []);
  }
  groups.get(key).push(item);
}
```

### Template 4: mapping check, one map per direction

```js
const forward = new Map();
const backward = new Map();
for (let index = 0; index < first.length; index += 1) {
  const a = first[index];
  const b = second[index];
  if (forward.has(a) && forward.get(a) !== b) { /* a already means something else */ }
  if (backward.has(b) && backward.get(b) !== a) { /* b already belongs to another */ }
  forward.set(a, b);
  backward.set(b, a);
}
```

### Template 5: set and run starts

```js
const present = new Set(numbers);
for (const start of present) {
  if (!present.has(start - 1)) {
    // start begins a run: walk forward while present.has(start + length)
  }
}
```

### Template 6: pair counting

```js
const countOf = new Map();
let pairs = 0;
for (const value of numbers) {
  pairs += countOf.get(target - value) ?? 0; // earlier partners
  countOf.set(value, (countOf.get(value) ?? 0) + 1); // then record this one
}
```

### Template 7: cache

```js
const answers = new Map();
function cachedAnswer(input) {
  if (!answers.has(input)) {
    answers.set(input, expensiveWork(input));
  }
  return answers.get(input);
}
```

### Rules of the pattern, with reasons

1. **Say what the key and the value are, in a comment** (`// value -> index of its last appearance`). It removes most confusion.
2. **Ask, then store.** If you store first, an item can find itself: a `3` pairs with the same `3` when the target is 6.
3. **Use `has`, not truthiness.** A stored index `0`, a count `0` or an empty string are valid values that are falsy, so `if (map.get(key))` treats them as "missing".
4. **Use `??` for defaults.** `map.get(key) ?? 0` gives 0 only when the key is missing, unlike `||`, which also replaces a stored `0`.
5. **Make the key say what you mean.** Join compound values into a string with a separator.
6. **Prefer `Map` over a plain object for outside data.** To a `Map`, `constructor` or `__proto__` are ordinary keys, and number keys stay numbers.
7. **State the cost honestly.** O(n) average time and O(n) extra space; mention key-building cost when keys are long (sorting a word of length k costs O(k log k)).
8. **Check what the statement wants back:** values, positions or a count decide what you store.

## E. Code examples

### Example 1: Two sum with a complement lookup

**The problem in words.** Given a list of numbers and a target, return the **positions** of two different entries whose values add up to the target, or `null`. The list is unordered and positions matter, so sorting would lose them.

**The plan.**

```text
make an empty Map from value to the position where it was seen
for each position, left to right:
    needed = target - the current value
    if needed is in the Map: return [its stored position, current position]
    store the current value with the current position
return null
```

**The code and its verified output.**

```js
function findPairPositions(numbers, target) {
  const positionOf = new Map();
  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    const needed = target - value;
    if (positionOf.has(needed)) {
      return [positionOf.get(needed), index];
    }
    positionOf.set(value, index);
  }
  return null;
}

console.log(findPairPositions([2, 7, 11, 15], 9));
console.log(findPairPositions([3, 2, 4], 6));
console.log(findPairPositions([3, 3], 6));
console.log(findPairPositions([3], 6));
```

```output
[ 0, 1 ]
[ 1, 2 ]
[ 0, 1 ]
null
```

**Line by line.**

1. `const positionOf = new Map();` is the notebook: keys are values passed so far, values are their positions.
2. The `for` loop visits each position once, so it runs n times.
3. `const needed = target - value;` computes the complement.
4. `if (positionOf.has(needed))` is the lookup that replaces a whole inner loop.
5. `return [positionOf.get(needed), index];` the earlier partner comes first.
6. `positionOf.set(value, index);` remembers the value **after** asking. That is why `[3]` with target 6 gives `null`.
7. `[3, 3]` works: the first 3 is stored before the second 3 asks.

### Example 2: The first repeat with a seen set

**The problem in words.** Return the first name in a list that appears for the second time, or `null` if every name is new.

**The plan.**

```text
make an empty Set
for each name: if the Set has it, return it; otherwise add it
return null
```

**The code and its verified output.**

```js
function firstRepeat(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return item;
    }
    seen.add(item);
  }
  return null;
}

console.log(firstRepeat(['mon', 'tue', 'wed', 'tue', 'mon']));
console.log(firstRepeat([4, 8, 15]));
console.log(firstRepeat([]));
```

```output
tue
null
null
```

**Line by line.**

1. `const seen = new Set();` is the "met before" notebook. Presence is all we need.
2. `if (seen.has(item)) { return item; }` the first name already in the notebook is the first repeat. `mon` also repeats, but its second appearance comes later.
3. `seen.add(item);` records the name after the check.
4. The empty list and the all-different list both reach `return null;`.

### Example 3: Grouping anagrams by a canonical key

**The problem in words.** **Anagrams** use exactly the same letters, such as `eat` and `tea`. Group a list of words into families of anagrams, in order of first appearance.

**The plan.**

```text
make an empty Map from key to list
for each word:
    key = the word's letters sorted alphabetically
    create the list for this key if it is missing, then add the word
return all the lists
```

**The code and its verified output.**

```js
function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.split('').sort().join('');
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const grouped = groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']);
console.log(grouped.map((group) => group.join('+')).join(' | '));
console.log(groupAnagrams([]).length);
```

```output
eat+tea+ate | tan+nat | bat
0
```

**Line by line.**

1. `word.split('').sort().join('')` is the canonical key. `eat`, `tea` and `ate` all become `aet`.
2. `if (!groups.has(key)) { groups.set(key, []); }` creates the list for a new family.
3. `groups.get(key).push(word);` files the word under its family.
4. `[...groups.values()]` turns the lists into an array, in insertion order.
5. No word is compared with another word. Each costs one key-building step, O(k log k) for length k.

### Example 4: Longest consecutive sequence with a set

**The problem in words.** Given numbers in any order (repeats allowed), return the length of the longest run of **consecutive whole numbers** such as `1, 2, 3, 4`. Do not sort.

**The plan.**

```text
put every number in a Set
for each number: if (number - 1) is in the Set, skip it (it is inside a run)
otherwise count upward while the next number is in the Set, and keep the largest count
```

**The code and its verified output.**

```js
function longestConsecutive(numbers) {
  const present = new Set(numbers);
  let best = 0;
  for (const start of present) {
    if (!present.has(start - 1)) {
      let length = 1;
      while (present.has(start + length)) {
        length += 1;
      }
      best = Math.max(best, length);
    }
  }
  return best;
}

console.log(longestConsecutive([100, 4, 200, 1, 3, 2]));
console.log(longestConsecutive([5, 5, 5]));
console.log(longestConsecutive([]));
```

```output
4
1
0
```

**Line by line.**

1. `new Set(numbers)` removes repeats and gives instant presence answers.
2. `!present.has(start - 1)` asks whether `start` begins a run. If `start - 1` exists, another number is the true beginning, so we skip.
3. The `while` loop walks the run while each next number is present.
4. Only a run's first number starts a walk, so every number is walked over at most once in the whole program. The work is O(n) although a loop sits inside a loop.

### Example 5: Counting the work

**The problem in words.** We claim brute force does about n × n / 2 checks and the hash version about n. Let us count, using 1,000 multiples of 3 and the target 2000. A sum of two multiples of 3 is a multiple of 3, and 2000 is not, so no pair exists and both versions do all their work.

**The code and its verified output.**

```js
function countChecksBruteForce(numbers, target) {
  let checks = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      checks += 1;
      if (numbers[first] + numbers[second] === target) {
        return checks;
      }
    }
  }
  return checks;
}

function countLookupsWithSet(numbers, target) {
  const seen = new Set();
  let lookups = 0;
  for (const value of numbers) {
    lookups += 1;
    if (seen.has(target - value)) {
      return lookups;
    }
    seen.add(value);
  }
  return lookups;
}

const multiplesOfThree = [];
for (let value = 0; value < 3000; value += 3) {
  multiplesOfThree.push(value);
}

console.log('numbers in the list:', multiplesOfThree.length);
console.log('brute force checks:', countChecksBruteForce(multiplesOfThree, 2000));
console.log('set lookups:', countLookupsWithSet(multiplesOfThree, 2000));
```

```output
numbers in the list: 1000
brute force checks: 499500
set lookups: 1000
```

**Line by line.**

1. `countChecksBruteForce` has a loop inside a loop; the inner index starts at `first + 1` so each pair is seen once, and `checks += 1;` counts every comparison.
2. `countLookupsWithSet` is Example 1 with a `Set` and a counter: one question per number.
3. The final `for` loop builds `0, 3, 6, ..., 2997`, which is 1,000 numbers.

**Reading the result.** 499,500 is `1000 × 999 / 2`. The set version asked 1,000 questions, at the price of a `Set` holding up to 1,000 numbers. Counting steps ignores that one `Set` lookup costs more than one addition, so for tiny lists the brute force can win on a real clock.

## F. Manual dry runs

### Dry run 1: Complement lookup with a hidden trap

Input: `findPairPositions([3, 2, 4], 6)`. The trap: `3 + 3 = 6`, but there is only one 3.

| Step | index | value | needed | Map before | found? | Map after |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 3 | empty | no | 3 → 0 |
| 2 | 1 | 2 | 4 | 3 → 0 | no | 3 → 0, 2 → 1 |
| 3 | 2 | 4 | 2 | 3 → 0, 2 → 1 | yes, position 1 | return `[1, 2]` |

In step 1 the 3 asked for a 3 **before** being stored, so it did not find itself. Storing first would return `[0, 0]`.

### Dry run 2: Longest consecutive sequence

Input: `[100, 4, 200, 1, 3, 2]`.

| Number | Is (number - 1) in the set? | Action | Run length | best |
|---|---|---|---|---|
| 100 | 99: no | starts a run; 101 missing | 1 | 1 |
| 4 | 3: yes | skip | | 1 |
| 200 | 199: no | starts a run; 201 missing | 1 | 1 |
| 1 | 0: no | starts a run; 2, 3, 4 present, 5 missing | 4 | 4 |
| 3 | 2: yes | skip | | 4 |
| 2 | 1: yes | skip | | 4 |

Only 100, 200 and 1 begin walks, and those walks cover 1 + 1 + 4 numbers, so the work stays linear.

## G. Common mistakes

### Mistake 1: Storing before asking

**What you will see.** A value pairs with itself.

```js
function findPairStoreFirst(numbers, target) {
  const positionOf = new Map();
  for (let index = 0; index < numbers.length; index += 1) {
    positionOf.set(numbers[index], index); // stored too early
    const needed = target - numbers[index];
    if (positionOf.has(needed)) {
      return [positionOf.get(needed), index];
    }
  }
  return null;
}

console.log(findPairStoreFirst([3, 4], 6));
```

```output
[ 0, 0 ]
```

**Why it happens.** The map already holds `3 → 0` when the loop asks for a 3.

**How to fix it.** Ask first, then store (Template 2). Duplicates such as `[3, 3]` still work, because the first 3 was stored in an earlier pass.

### Mistake 2: Testing a stored value for truthiness

**What you will see.** A pair that exists is reported missing, but only when the partner sits at position 0.

```js
function findPairTruthy(numbers, target) {
  const positionOf = new Map();
  for (let index = 0; index < numbers.length; index += 1) {
    const partnerPosition = positionOf.get(target - numbers[index]);
    if (partnerPosition) {
      return [partnerPosition, index];
    }
    positionOf.set(numbers[index], index);
  }
  return null;
}

console.log(findPairTruthy([2, 7], 9));
```

```output
null
```

**Why it happens.** The stored position is `0`, which is falsy, so `if (partnerPosition)` fails although the partner was found.

**How to fix it.** Ask `positionOf.has(needed)`, or compare with `undefined`. Never test a stored index, count or flag for truthiness.

### Mistake 3: Using arrays as keys

**What you will see.** Equal-looking pairs are counted as different.

```js
const pairs = [[1, 2], [3, 4], [1, 2]];
console.log('with array keys:', new Set(pairs).size);
console.log('with text keys:', new Set(pairs.map((pair) => pair.join(','))).size);
```

```output
with array keys: 3
with text keys: 2
```

**Why it happens.** Each array literal is its own object, and a `Set` compares objects by identity.

**How to fix it.** Build a string key from the contents (`'1,2'`) and store the string.

### Mistake 4: A key that can collide

**What you will see.** Two different pairs share one key.

```js
function badKey(first, second) {
  return String(first) + String(second);
}

function goodKey(first, second) {
  return first + ',' + second;
}

console.log(badKey(1, 11), badKey(11, 1), badKey(1, 11) === badKey(11, 1));
console.log(goodKey(1, 11), goodKey(11, 1), goodKey(1, 11) === goodKey(11, 1));
```

```output
111 111 true
1,11 11,1 false
```

**Why it happens.** Gluing digits together loses the boundary between the two numbers.

**How to fix it.** Put a separator that cannot appear inside the parts (a comma here) between them.

### Mistake 5: A one-way map for a one-to-one rule

**What you will see.** Two different letters are allowed to share one image.

```js
function sameShapeOneWay(first, second) {
  const forward = new Map();
  for (let index = 0; index < first.length; index += 1) {
    if (forward.has(first[index]) && forward.get(first[index]) !== second[index]) {
      return false;
    }
    forward.set(first[index], second[index]);
  }
  return true;
}

console.log(sameShapeOneWay('ab', 'cc'));
```

```output
true
```

**Why it happens.** The forward map only checks that each letter always maps to the same letter. Nothing notices that `c` is already the image of `a`.

**How to fix it.** Keep a second map from the second string back to the first (Template 4), or compare canonical shape keys.

## H. Guided exercises

### Guided exercise 1: Pick the key

For each task, name the canonical key that puts items that "count as equal" into one group.

1. Group the numbers 12, 21, 30, 103, 301 by their digits (same digits in any order).
2. Group the fractions `1/2`, `2/4`, `3/6`, `1/3`, `2/6` into equal values.
3. Group the words `abc`, `bcd`, `xyz`, `ace` so that words with the same gaps between neighbouring letters are together.

<details><summary>Check your answer</summary>

1. Sort the digits: 12 and 21 give `12`, 30 gives `03`, and 103 and 301 give `013`. Groups: `{12, 21}`, `{30}`, `{103, 301}`.
2. Divide top and bottom by their greatest common divisor: `1/2`, `2/4`, `3/6` all become `1/2`; `1/3` and `2/6` become `1/3`.
3. The key is the list of gaps: `abc`, `bcd` and `xyz` all have gaps `1,1`; `ace` has `2,2`.

A good key is the same inside a group and different between groups.

</details>

### Guided exercise 2: Does a hash fit?

For each statement answer "hash" (which technique) or "something else" (what).

1. "Return the first character that appears twice in a string."
2. "Return the number in the list that is closest to a given price."
3. "Count the pairs of positions whose values add up to a target, in an unsorted list of 100,000 numbers."
4. "Find the longest stretch of a list in which no value repeats."
5. "Given sorted data and O(1) extra memory, find two numbers that add up to a target."

<details><summary>Check your answer</summary>

1. Hash: a seen set.
2. Something else. "Closest" needs order: sort and search, or scan once keeping the best.
3. Hash: pair counting with a `Map` of counts, one pass.
4. Something else, mainly: a contiguous stretch with a rule is a sliding window (a later topic), with a set inside.
5. Something else: two pointers. The sorted order finds the pair with no extra structure.

</details>

### Guided exercise 3: Fill in the pair counter

Fill in the blank marked `___`. The function should count pairs of positions `i < j` with `numbers[i] + numbers[j] === target`.

```text
function countPairs(numbers, target) {
  const countOf = new Map();
  let pairs = 0;
  for (const value of numbers) {
    pairs += ___;
    countOf.set(value, (countOf.get(value) ?? 0) + 1);
  }
  return pairs;
}
```

<details><summary>Check your answer</summary>

The blank is `countOf.get(target - value) ?? 0`: the number of **earlier** items that complete a pair with the current value. Recording comes afterwards, so a value never pairs with itself. For `[1, 1, 1]` and target 2 the loop adds 0, then 1, then 2, for 3 pairs.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems, from direct use of one technique to interview-style challenges, followed by full solutions with dry runs and complexity notes. From problem 21 on, each solution shows the brute-force idea first and then an `#### Improved approach` with a hash, both complexities and a short Trade-offs paragraph.

Suggested pacing:

1. Problems 1 to 10 right after this lesson. Name the technique from C.3 for each.
2. Re-read section G, then problems 11 to 20.
3. For 21 to 30, write the brute force first, count its steps, then improve it.
4. For 31 to 40, name the key and the container (Set or Map) before you code.
5. Treat 41 to 50 as interview practice: finish the sentence "I can look this up because ..." first.
6. Do not open a solution before you have attempted the problem.

## J. Mastery checklist

- [ ] I can find the "inner loop that is really a search" in a brute-force solution and say what the complement is.
- [ ] I can choose between a `Set` and a `Map` and say what the key and the value mean.
- [ ] I can write a complement lookup with the right order (ask, then store) and explain why it matters.
- [ ] I can group items with a canonical key, and name good keys for anagrams, equivalent fractions and shifted words.
- [ ] I can check a one-to-one mapping with two maps and explain why one map is not enough.
- [ ] I can find the longest consecutive run with a `Set` by starting only at run beginnings.
- [ ] I can count pairs with a `Map` of counts without listing the pairs.
- [ ] I can name four signals that point to a hash technique and four situations where hashing does not apply.
- [ ] I can state the time and extra space of a hash solution and say that the time is an average.
- [ ] I can fix the five bugs in section G in code I have not seen before.

## K. Revision

### Recap

Hash techniques replace "search the data" with "look it up". A `Set` answers "have I seen this?", and a `Map` also remembers a position, a count or a list. The eight techniques are the seen set, complement lookup, index map, grouping by canonical key, mapping check, set operations and run starts, pair counting, and caching. "Ask, then store" decides whether an item can match itself. Lists and pairs become string keys. The price is O(n) extra memory, and the pattern does not fit when you need order, closeness, O(1) space on sorted data, or a sliding window.

### Rules to remember

- Look for an inner loop that only searches for a value you can compute.
- `Set` for presence, `Map` for a position, count or list.
- Ask first, then store, unless an item may match itself.
- Use `has` or `??`, never truthiness, for stored values.
- Arrays and objects are keys by identity: turn them into strings with a separator.
- A canonical key is equal inside a group and different between groups.
- A one-to-one mapping check needs a map in both directions.
- Hash lookups are O(1) on average and the space is O(n). Hashing finds exact matches; it gives no order or "closest".

### Self-test

1. What do you look for in a brute-force solution when you think a hash might help?

<details><summary>Answer</summary>

A loop inside a loop whose inner loop only searches for something computable from the outer item (the complement). One lookup in a `Set` or `Map` replaces it.

</details>

2. Why does two sum store the current number after asking for its complement?

<details><summary>Answer</summary>

If it stored first, a single `3` would find itself when the target is 6. Asking first means only earlier entries can be partners.

</details>

3. Why does `new Set([[1, 2], [1, 2]])` not count one distinct pair?

<details><summary>Answer</summary>

Arrays are compared by identity, so the two arrays are different keys and the set has size 2. Join each pair into a string such as `'1,2'` and store the strings.

</details>

4. Name two situations where a hash does not help.

<details><summary>Answer</summary>

For example: the task needs order or closeness; the data is sorted and extra space must be O(1), so two pointers fits; the question is about a contiguous stretch with a rule (a sliding window); the input is so small that a loop is just as fast.

</details>

5. What are the average time and extra space of the `Set` solution for the longest consecutive run, for n numbers?

<details><summary>Answer</summary>

Time O(n) on average, because each number is visited at most twice (once in the outer loop and at most once in a walk from a run's beginning). Extra space O(n) for the `Set`. Sorting would take O(n log n) time.

</details>

**Previous:** [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md) · **Next:** [Two Pointers](../02-two-pointers/lesson.md)
