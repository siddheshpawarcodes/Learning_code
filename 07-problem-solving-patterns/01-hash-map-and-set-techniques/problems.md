# Hash Map and Hash Set Techniques: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Spot the inner loop that is really a search, and replace it with a lookup in a `Set` or a `Map`.
- Write complement lookups (the two-sum family) with the right order of "ask, then store", for sums, differences, negatives, products and string halves.
- Use seen sets for duplicates and first repeats, and index maps for positions, spans and cycles.
- Design canonical keys that group items (anagrams, fractions, shifted words, shapes, subtrees, directions) in one pass.
- Check and build one-to-one mappings with two maps.
- Count pairs with a `Map` of counts without listing them, and use sets for intersections, unions and runs of consecutive numbers.
- Cache results by input, including keys for several arguments.
- Say when a hash does not apply, and give honest time and space for both the brute-force and the hash version.

## The concept in brief

A hash technique replaces "search the data" with "look it up". When an inner loop only exists to find a value you can compute (the **complement**), remember the earlier items in a `Set` (presence) or a `Map` (position, count, list) and ask instead of scanning.

| Technique | Signal words | Store |
|---|---|---|
| Seen set | duplicate, first repeat, visited | `Set` |
| Complement lookup | add up to, differ by k, other half | `Set` or `Map` |
| Index map | position, last time, first and last | `Map` value to index |
| Canonical key grouping | group, same letters, equivalent | `Map` key to list |
| Mapping check | one-to-one, same pattern | two `Map`s |
| Set operations, run starts | in both, in either, consecutive | `Set`s |
| Pair counting | how many pairs | `Map` of counts |
| Caching | same input again | `Map` input to answer |

The skill that matters most is **recognition**: hear the signal words, and also hear "closest", "sorted", "between" or "O(1) extra space", which say a hash is not the right tool.

## Syntax and important rules

There is no new syntax: `Map`, `Set`, loops and a few habits.

1. **Ask, then store.** Look for the complement before you record the current item, unless an item may match itself.
2. **Use `has` or `??`, never truthiness,** because a stored `0`, `''` or `false` is a real answer.
3. **Arrays and objects are keys by identity.** Turn a pair or a list into a string such as `'3,4'`, with a separator.
4. **A canonical key** is equal for items in one group and different between groups.
5. **A one-to-one rule needs two maps,** one for each direction.
6. **State the cost.** Average O(1) per lookup, O(n) extra space, plus the key-building cost. Name what n is.
7. **Sort before you hash only when order is part of the answer.** From Problem 21 on, write the brute force first, then improve it.

## Worked examples

### Worked Example 1: First Repeat With Both Positions

**Restate the task.** Given a list, find the first item that turns out to be a repeat when scanning left to right, and return **both positions**: where it was first seen and where the repeat was found. Return `null` if nothing repeats.

**Inputs and outputs.** Input: `items`, an array. Output: `[firstPosition, repeatPosition]` or `null`.

**Example by hand.** `['b', 'a', 'c', 'a', 'b']`. Position 3 holds an `a`, which was seen at position 1. That is the first repeat found, so the answer is `[1, 3]`. The `b` at position 4 repeats too, but later.

**Thinking.** The direct way scans all earlier positions for every new item: a loop inside a loop. The inner loop is searching for "the same item, earlier". We can name that exactly, so remember each item with its position. A `Map` from item to position answers "have I seen it, and where?" in one step.

**Pseudocode.**

```text
positionOf = empty Map
for each position, left to right:
    if the item is in positionOf: return [positionOf of the item, this position]
    store the item with this position
return null
```

**Code, with a test and its verified output.**

```js
function firstRepeatWithPositions(items) {
  const positionOf = new Map(); // item -> position where it was first seen
  for (let index = 0; index < items.length; index += 1) {
    const item = items[index];
    if (positionOf.has(item)) {
      return [positionOf.get(item), index];
    }
    positionOf.set(item, index);
  }
  return null;
}

console.log(firstRepeatWithPositions(['b', 'a', 'c', 'a', 'b']));
console.log(firstRepeatWithPositions([7, 8, 9]));
console.log(firstRepeatWithPositions([5, 5]));
```

```output
[ 1, 3 ]
null
[ 0, 1 ]
```

**Why it works, by trace.** For `['b', 'a', 'c', 'a', 'b']` the map grows `b → 0`, `a → 1`, `c → 2`. At position 3 the item `a` is found, so the function returns `[1, 3]` before reaching the second `b`. Time O(n) on average, extra space O(n) for the map. The brute force is O(n²).

### Worked Example 2: Group Words That Are Rotations

**Restate the task.** Two words are **rotations** of each other when one can be turned into the other by moving some letters from the front to the back (`abc`, `bca` and `cab`). Group the words so that each group holds one family of rotations, in order of first appearance.

**Inputs and outputs.** Input: `words`, an array of strings. Output: an array of groups (arrays of words).

**Example by hand.** `['abc', 'bca', 'xyz', 'cab', 'zxy', 'abd']` gives `[['abc', 'bca', 'cab'], ['xyz', 'zxy'], ['abd']]`.

**Thinking.** Comparing every word with every group is a loop inside a loop. Instead, find a **canonical key**: a label that all rotations of a word share. Write all rotations of a word and keep the alphabetically smallest. `abc`, `bca` and `cab` all have the smallest rotation `abc`. Then one `Map` from key to list does the grouping.

**Pseudocode.**

```text
smallestRotation(word): try every start position, keep the smallest rotation
groups = empty Map
for each word: key = smallestRotation(word); add the word to groups[key]
return the lists
```

**Code, with a test and its verified output.**

```js
function smallestRotation(word) {
  let smallest = word;
  for (let start = 1; start < word.length; start += 1) {
    const rotation = word.slice(start) + word.slice(0, start);
    if (rotation < smallest) {
      smallest = rotation;
    }
  }
  return smallest;
}

function groupRotations(words) {
  const groups = new Map();
  for (const word of words) {
    const key = smallestRotation(word);
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const result = groupRotations(['abc', 'bca', 'xyz', 'cab', 'zxy', 'abd']);
console.log(result.map((group) => group.join('+')).join(' | '));
console.log(groupRotations([]).length);
```

```output
abc+bca+cab | xyz+zxy | abd
0
```

**Why it works, by trace.** `bca` has rotations `bca`, `cab`, `abc`; the smallest is `abc`, the same key as `abc` itself. `zxy` has rotations `zxy`, `xyz`, `yzx`; the smallest is `xyz`. Each word costs O(k²) to key (k rotations, each built and compared in O(k)), so n words cost O(n k²) time and O(n k) space. No word is compared with another word.

## How to use this file

1. **Pick the next problem in order.** Each adds a small idea to the ones before it.
2. **Read the statement twice.** Say what goes in and what comes out, and check the `Example` block.
3. **Name the technique first** (seen set, complement, index map, canonical key, mapping check, pair counting, caching) before you write code.
4. **Try before you peek.** Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
5. **Dry run on paper** with a small input and a table with one row per step.
6. **Write your code in a separate file,** run it on the examples and tick the practice boxes.
7. **Then read the solution.** From Problem 21 on, each solution shows the brute force first and then an `Improved approach` with both complexities and a Trade-offs paragraph.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 direct use of one technique, 11 to 20 variations and small reasoning steps), 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**. Arrays are written `[1, 2, 3]`, `null` means "nothing found", and `Map` results are compared in the tests with arrays or `Object.fromEntries`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | First Repeated Ticket Number | Beginner | Seen set returning the first repeat |
| 2 | Gift Card Pair Exists | Beginner | Complement lookup with a Set |
| 3 | Positions of the Matching Pair | Beginner | Complement lookup with a Map of positions |
| 4 | Previous Occurrence Gaps | Beginner | Index map of the last position seen |
| 5 | Largest Value With Its Negative | Beginner | A complement that is the negative |
| 6 | Word Chain Referee | Beginner | Seen set combined with a rule |
| 7 | Group Numbers by Digit Sum | Beginner | A number-valued key and a Map of lists |
| 8 | Word Shape Key | Beginner | Building a canonical key from first appearances |
| 9 | Same Shape Words | Beginner | Mapping check with two Maps |
| 10 | Playlist Overlap Score | Beginner | Intersection size and union size from Sets |
| 11 | Fix the Self-Pairing Bug | Beginner | Debugging store-before-ask |
| 12 | Fix the Falsy Index | Beginner | Debugging a truthiness test on a stored 0 |
| 13 | Fix the Colliding Keys | Beginner | Debugging a compound key without a separator |
| 14 | Two Readings Exactly k Apart | Beginner | Two complements and the k = 0 edge case |
| 15 | Two Numbers That Multiply to a Target | Beginner | A complement by division, with zero |
| 16 | In at Least Two of Three Lists | Beginner | Combining Sets built from several lists |
| 17 | Map Each Position to Its Twin | Beginner | A Map from value to a list of positions |
| 18 | Group Equivalent Fractions | Beginner | A canonical key from the greatest common divisor |
| 19 | Trace the Lookups | Beginner | Recording each step of a complement search |
| 20 | Wrap a Function in a Cache | Beginner | Caching with has, counting real calls |
| 21 | Count Pairs With a Target Sum | Basic | Pair counting with a Map of counts |
| 22 | Split Into Two Known Words | Basic | Complement lookup on string halves |
| 23 | Group Anagrams by Letter Counts | Basic | A canonical key built from letter counts |
| 24 | Group Shifted Words | Basic | A key from the gaps between letters |
| 25 | Minimum Index Sum of Two Lists | Basic | An index Map used across two lists |
| 26 | Odd One Out by Toggling | Basic | A Set that toggles membership |
| 27 | Count Equal Domino Pairs | Basic | An order-free key plus pair counting |
| 28 | Build the Substitution Table | Basic | Building and validating a one-to-one mapping |
| 29 | Fair Swap | Basic | A complement found by algebra |
| 30 | Cache a Symmetric Function | Basic | A canonical key for cache entries |
| 31 | Longest Streak of Consecutive Days | Intermediate | Set with run starts, returning the run |
| 32 | Degree of an Array | Intermediate | Count, first index and last index together |
| 33 | Pair Up by Remainder | Intermediate | Complement remainders with counts |
| 34 | Count Mismatched Offset Pairs | Intermediate | Turning values into a pairing key |
| 35 | Two Values Within t | Intermediate | Bucketing to make a near match exact |
| 36 | Build Words One Letter at a Time | Intermediate | Prefix membership tests with a Set |
| 37 | Matching Rows and Columns | Intermediate | Lists as string keys with pair counting |
| 38 | Design a Two-Sum Stream | Intermediate | A class that keeps a Map of counts |
| 39 | Repeated Segments | Intermediate | Seen and reported Sets for fixed-length segments |
| 40 | Rectangles From Corner Points | Intermediate | Complement lookup on two-dimensional keys |
| 41 | Four Lists That Cancel Out | Medium | Meet in the middle with pair sums |
| 42 | Two-Way Dictionary | Medium | A class with a Map in each direction |
| 43 | Repeating Decimal Digits | Medium | A Map from state to position finds a cycle |
| 44 | Versioned Settings Store | Medium | A Map of per-key histories plus a halving search |
| 45 | Duplicate Files by Content | Medium | Parsing text into group keys |
| 46 | Find Duplicate Subtrees | Medium | Serializing a subtree as its key |
| 47 | Smallest Missing Positive | Medium | A Set and a bound on the answer |
| 48 | Prefix and Suffix Lookup | Medium | Precomputing every key to answer fast |
| 49 | Frequently Bought Together | Medium | Counting pair keys inside many baskets |
| 50 | Most Points on One Line | Medium | Grouping by a reduced direction |

## Problems

### Problem 01: First Repeated Ticket Number

- **Difficulty:** Beginner
- **Concepts:** seen `Set`, `has` before `add`, early `return`
- **Problem description:** A ticket scanner reads ticket numbers in the order people arrive. A ticket is a **repeat** when its number was already scanned earlier. Write `firstRepeatedTicket(tickets)` that returns the first ticket number that turns out to be a repeat, scanning left to right, or `null` when no number repeats. Checking every earlier ticket for each new one is a loop inside a loop. Instead, keep a `Set` of the numbers seen so far and ask it.
- **Input:** `tickets`, an array of whole numbers.
- **Output:** The first repeated number, or `null`.
- **Constraints:** `0 <= tickets.length <= 100000`. "First" means the earliest **position** at which an already-seen number appears again.
- **Example:**

  ```text
  Input:  firstRepeatedTicket([4, 9, 2, 9, 4])
  Output: 9
  Input:  firstRepeatedTicket([1, 2, 3])
  Output: null
  Input:  firstRepeatedTicket([])
  Output: null
  ```

- **Explanation:** In `[4, 9, 2, 9, 4]` the second `9` (position 3) is the first moment a number is seen again. The repeat of `4` comes one step later, so the answer is `9`.
- **Hints:**
  - **Hint 1:** What would a person do with a pencil and paper as the numbers arrive?
  - **Hint 2:** A `Set` answers "is this number already in here?" with `has`. Remember each number with `add`.
  - **Hint 3:** Create an empty set. For each ticket: if the set has it, return it; otherwise add it. If the loop ends, return `null`.
- **Starter code:**

  ```js
  function firstRepeatedTicket(tickets) {
    // TODO: keep a Set of the tickets seen so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Gift Card Pair Exists

- **Difficulty:** Beginner
- **Concepts:** complement lookup, `Set`, "ask, then store"
- **Problem description:** A gift card must be spent on exactly two different items whose prices add up to the card's balance. Write `giftCardPairExists(prices, balance)` that returns `true` when two items at **different positions** have prices adding up to `balance`. For each price the partner it needs is `balance - price`: ask a `Set` of earlier prices whether that partner is there.
- **Input:** `prices`, an array of non-negative whole numbers; `balance`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= prices.length <= 100000`. A single item cannot be used twice.
- **Example:**

  ```text
  Input:  giftCardPairExists([14, 3, 9, 6], 15)
  Output: true
  Input:  giftCardPairExists([5], 10)
  Output: false
  Input:  giftCardPairExists([5, 5], 10)
  Output: true
  ```

- **Explanation:** `9 + 6 = 15` uses two different items. A lone `5` would need a second `5`, and there is none. Two separate items that both cost 5 do make 10.
- **Hints:**
  - **Hint 1:** For the price `p`, which other price would complete the balance?
  - **Hint 2:** Only items seen **earlier** are in the set when you ask. Is that enough to find every pair?
  - **Hint 3:** For each price: if the set has `balance - price`, return `true`; otherwise add the price. Return `false` at the end.
- **Starter code:**

  ```js
  function giftCardPairExists(prices, balance) {
    // TODO: look up balance - price in a Set of earlier prices
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Positions of the Matching Pair

- **Difficulty:** Beginner
- **Concepts:** complement lookup, `Map` from value to position
- **Problem description:** Write `positionsOfMatchingPair(numbers, target)` that returns `[first, second]`, the positions of two different entries whose values add up to `target`, with `first < second`, or `null` when no pair exists. The numbers are **not** sorted and the positions matter, so a `Map` from value to position is the right notebook: look the complement up, then store the current value.
- **Input:** `numbers`, an array of whole numbers (negatives allowed); `target`, a whole number.
- **Output:** An array of two positions, or `null`.
- **Constraints:** `0 <= numbers.length <= 100000`. At most one pair of positions adds up to the target.
- **Example:**

  ```text
  Input:  positionsOfMatchingPair([2, 7, 11, 15], 9)
  Output: [0, 1]
  Input:  positionsOfMatchingPair([8, -3, 5, 1], 2)
  Output: [1, 2]
  Input:  positionsOfMatchingPair([4], 8)
  Output: null
  ```

- **Explanation:** `2 + 7 = 9` sits at positions 0 and 1. `-3 + 5 = 2` sits at positions 1 and 2. A single `4` cannot pair with itself.
- **Hints:**
  - **Hint 1:** A `Set` knows whether the partner exists. What extra thing must you know here?
  - **Hint 2:** Store each value with its position. The stored position of the partner is the `first` position.
  - **Hint 3:** For each position `i`: `needed = target - numbers[i]`. If the map has `needed`, return `[map.get(needed), i]`. Otherwise `map.set(numbers[i], i)`.
- **Starter code:**

  ```js
  function positionsOfMatchingPair(numbers, target) {
    // TODO: Map from value to position; ask for the complement before storing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Previous Occurrence Gaps

- **Difficulty:** Beginner
- **Concepts:** index map, last position seen, updating a stored value
- **Problem description:** For every position in a list, find how far back the previous position holding the **same value** is. Write `previousOccurrenceGaps(items)` that returns an array of the same length. For a value seen for the first time the entry is `-1`. Remember, in a `Map`, the last position where each value was seen, and update it every time the value appears again.
- **Input:** `items`, an array of numbers or strings.
- **Output:** An array of whole numbers (`-1` or a positive gap).
- **Constraints:** `0 <= items.length <= 100000`.
- **Example:**

  ```text
  Input:  previousOccurrenceGaps([5, 1, 5, 5, 1])
  Output: [-1, -1, 2, 1, 3]
  Input:  previousOccurrenceGaps(['a', 'b', 'c'])
  Output: [-1, -1, -1]
  Input:  previousOccurrenceGaps([])
  Output: []
  ```

- **Explanation:** The `5` at position 2 had its previous `5` at position 0, a gap of 2. The `5` at position 3 had one at position 2, a gap of 1. The last `1` at position 4 had one at position 1, a gap of 3.
- **Hints:**
  - **Hint 1:** For each position, which single earlier position matters?
  - **Hint 2:** If the map has the value, the gap is `index - map.get(value)`. Otherwise it is `-1`.
  - **Hint 3:** After computing the gap, **always** store `map.set(value, index)`, so the map holds the most recent position.
- **Starter code:**

  ```js
  function previousOccurrenceGaps(items) {
    // TODO: Map from value to the last position it was seen at
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Largest Value With Its Negative

- **Difficulty:** Beginner
- **Concepts:** complement lookup, a complement that is the negative, `Set`
- **Problem description:** A number is **matched** when its negative also appears in the list (`3` is matched by `-3`). Write `largestWithNegative(numbers)` that returns the largest positive number that is matched, or `0` when no positive number is matched. Build a `Set` of all numbers, then test each positive number `x` by asking whether `-x` is in the set.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A positive whole number, or `0`.
- **Constraints:** `0 <= numbers.length <= 100000`. Zero is not positive, so it never counts.
- **Example:**

  ```text
  Input:  largestWithNegative([3, -2, -3, 2, 7, 1])
  Output: 3
  Input:  largestWithNegative([1, 2, 3])
  Output: 0
  Input:  largestWithNegative([-5, 5, 5])
  Output: 5
  ```

- **Explanation:** In the first list `3` and `2` are matched (by `-3` and `-2`) but `7` has no `-7`. The largest matched is `3`. In the second list no negatives exist.
- **Hints:**
  - **Hint 1:** For a number `x`, what exactly is the partner you are looking for?
  - **Hint 2:** Build the whole set first, because the negative may appear later in the list than `x`.
  - **Hint 3:** `best = 0`. For each `x > 0`: if `set.has(-x)` and `x > best`, set `best = x`. Return `best`.
- **Starter code:**

  ```js
  function largestWithNegative(numbers) {
    // TODO: put all numbers in a Set, then test each positive x with -x
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Word Chain Referee

- **Difficulty:** Beginner
- **Concepts:** seen `Set`, combining a rule with "already used?", early `return`
- **Problem description:** In a word-chain game, players take turns saying a word. Every word after the first must **start with the last letter of the previous word**, and **no word may be used twice**. Write `refereeWordChain(words)` that returns the position of the first word that breaks a rule, or `-1` when the whole game is valid. A `Set` of used words answers the second rule instantly.
- **Input:** `words`, an array of non-empty lower-case words, in the order they were said.
- **Output:** A position (`0` or more), or `-1`.
- **Constraints:** `0 <= words.length <= 100000`. The first word can never break the chaining rule, but it can never be a repeat either.
- **Example:**

  ```text
  Input:  refereeWordChain(['apple', 'egg', 'giraffe', 'egg'])
  Output: 3
  Input:  refereeWordChain(['dog', 'cat'])
  Output: 1
  Input:  refereeWordChain(['cat', 'tiger', 'rat'])
  Output: -1
  ```

- **Explanation:** In the first game every word chains correctly, but `egg` was already used at position 1, so position 3 breaks the rule. `cat` does not start with the last letter of `dog`. The third game is valid.
- **Hints:**
  - **Hint 1:** Which two facts about a word must you check, and which of them needs memory of the past?
  - **Hint 2:** The last letter of a word `w` is `w[w.length - 1]`. The previous word is `words[index - 1]`.
  - **Hint 3:** For each position: if the word is in the used set, return the position; if it is not the first word and its first letter differs from the last letter of the previous word, return the position; otherwise add the word to the set.
- **Starter code:**

  ```js
  function refereeWordChain(words) {
    // TODO: a Set of used words, plus a check against the previous word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Group Numbers by Digit Sum

- **Difficulty:** Beginner
- **Concepts:** grouping, a number as the key, `Map` of arrays
- **Problem description:** Write `groupByDigitSum(numbers)` that groups the numbers by the **sum of their digits**. Return a `Map` whose keys are digit sums and whose values are arrays of the numbers with that digit sum, in their original order. The keys appear in the order in which each digit sum first occurs. The digit sum is the **canonical key**: numbers with the same key belong together.
- **Input:** `numbers`, an array of non-negative whole numbers.
- **Output:** A `Map` from digit sum to an array of numbers.
- **Constraints:** `0 <= numbers.length <= 10000`; each number is at most `1000000`. The digit sum of `0` is `0`.
- **Example:**

  ```text
  Input:  [...groupByDigitSum([12, 21, 30, 7, 103])]
  Output: [[3, [12, 21, 30]], [7, [7]], [4, [103]]]
  Input:  [...groupByDigitSum([])]
  Output: []
  ```

- **Explanation:** `12`, `21` and `30` all have digit sum 3. `7` has digit sum 7, and `103` has `1 + 0 + 3 = 4`. The spread `[...map]` turns the `Map` into an array of `[key, value]` pairs, which is how the example is written.
- **Hints:**
  - **Hint 1:** Write a small helper that returns the digit sum of one number.
  - **Hint 2:** For each number compute the key, create an empty array for the key if the `Map` has none, and push the number into it.
  - **Hint 3:** Digit sum: while `rest > 0`, add `rest % 10` and set `rest = Math.floor(rest / 10)`. Grouping: `if (!groups.has(key)) groups.set(key, []); groups.get(key).push(number);`.
- **Starter code:**

  ```js
  function groupByDigitSum(numbers) {
    // TODO: compute a digit-sum key for each number and group by it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Word Shape Key

- **Difficulty:** Beginner
- **Concepts:** canonical key, numbering letters by first appearance, `Map`
- **Problem description:** Two words have the same **shape** when their letters repeat in the same places: `egg` and `add` both look like "first letter, then a new letter twice". Write `wordShapeKey(word)` that returns a text key describing the shape, so that two words have the same shape exactly when their keys are equal. Number each distinct letter by order of first appearance (0, 1, 2, ...) and join the numbers with commas.
- **Input:** `word`, a string (possibly empty).
- **Output:** A string such as `'0,1,1'`.
- **Constraints:** `0 <= word.length <= 10000`. Letters are compared exactly (case matters).
- **Example:**

  ```text
  Input:  wordShapeKey('egg')
  Output: '0,1,1'
  Input:  wordShapeKey('add')
  Output: '0,1,1'
  Input:  wordShapeKey('abab')
  Output: '0,1,0,1'
  Input:  wordShapeKey('')
  Output: ''
  ```

- **Explanation:** In `egg`, `e` is the first new letter (0), `g` is the second new letter (1), and the last `g` repeats it (1). `add` gives the same numbers, so the keys match. An empty word has no numbers, so its key is the empty string.
- **Hints:**
  - **Hint 1:** What number does a letter get the first time you meet it? What number does it get the next time?
  - **Hint 2:** A `Map` from letter to number remembers it. The next new number is the current `map.size`.
  - **Hint 3:** For each letter: if the map does not have it, `map.set(letter, map.size)`. Push `map.get(letter)` onto an array of parts, and finally return `parts.join(',')`.
- **Starter code:**

  ```js
  function wordShapeKey(word) {
    // TODO: number the letters by first appearance and join the numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Same Shape Words

- **Difficulty:** Beginner
- **Concepts:** mapping check, two `Map`s, one-to-one rule
- **Problem description:** Write `haveSameShapeWords(first, second)` that returns `true` when the letters of `first` can be replaced one-for-one to get `second`. Every letter of `first` must always map to the **same** letter of `second`, and **no two different letters** may map to the same letter. This is a mapping check, so keep a map for each direction.
- **Input:** `first` and `second`, two strings.
- **Output:** A boolean.
- **Constraints:** `0 <= first.length <= 10000`. Strings of different lengths are never the same shape.
- **Example:**

  ```text
  Input:  haveSameShapeWords('egg', 'add')
  Output: true
  Input:  haveSameShapeWords('foo', 'bar')
  Output: false
  Input:  haveSameShapeWords('ab', 'cc')
  Output: false
  Input:  haveSameShapeWords('', '')
  Output: true
  ```

- **Explanation:** `e` becomes `a` and `g` becomes `d`, consistently. In `foo` the letter `o` would have to become both `a` and `r`. In `ab` against `cc` the letters `a` and `b` would both have to become `c`.
- **Hints:**
  - **Hint 1:** Two conditions must hold. Can one map check both?
  - **Hint 2:** Keep `forward` (letter of `first` to letter of `second`) and `backward` (the opposite direction).
  - **Hint 3:** If the lengths differ return `false`. For each position, if `forward` already holds `a` with a different image, or `backward` already holds `b` with a different source, return `false`. Otherwise record both directions.
- **Starter code:**

  ```js
  function haveSameShapeWords(first, second) {
    // TODO: two Maps, one for each direction
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Playlist Overlap Score

- **Difficulty:** Beginner
- **Concepts:** `Set`, intersection size, union size without building the union
- **Problem description:** Two playlists are lists of song ids, and a list may repeat a song. Write `playlistOverlapScore(first, second)` that returns the number of **distinct** songs in both lists divided by the number of distinct songs in either list. The result is between 0 and 1. If both lists are empty, return `0`. You do not need to build the union: its size is `sizeOfFirst + sizeOfSecond - sizeOfBoth`.
- **Input:** `first` and `second`, arrays of whole numbers.
- **Output:** A number from 0 to 1.
- **Constraints:** `0 <= first.length, second.length <= 100000`.
- **Example:**

  ```text
  Input:  playlistOverlapScore([1, 2, 3, 3], [2, 3, 4])
  Output: 0.5
  Input:  playlistOverlapScore([5, 5], [5])
  Output: 1
  Input:  playlistOverlapScore([], [])
  Output: 0
  ```

- **Explanation:** The distinct songs are `{1, 2, 3}` and `{2, 3, 4}`. Two songs are shared (`2` and `3`), and four distinct songs appear in either list (`1, 2, 3, 4`), so the score is `2 / 4`.
- **Hints:**
  - **Hint 1:** First get rid of repeats inside each list. Which structure does that?
  - **Hint 2:** Count how many songs of one set are present in the other set.
  - **Hint 3:** `either = firstSet.size + secondSet.size - shared`. Return `0` if `either` is `0`, otherwise `shared / either`.
- **Starter code:**

  ```js
  function playlistOverlapScore(first, second) {
    // TODO: two Sets, count the shared songs, divide by the size of the union
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Self-Pairing Bug

- **Difficulty:** Beginner
- **Concepts:** debugging, "ask, then store", `Map` of positions
- **Problem description:** The function below should return the positions `[first, second]` of two **different** entries whose values add up to `target`, or `null` when there is no such pair. It has one bug: an entry sometimes pairs with itself, so `pairPositionsNoSelf([3, 4], 6)` returns `[0, 0]` instead of `null`. Find the bug and fix it. You may move lines, but do not add a loop or a new variable.
- **Input:** `numbers`, an array of whole numbers; `target`, a whole number.
- **Output:** `[first, second]` with `first < second`, or `null`.
- **Constraints:** `0 <= numbers.length <= 100000`. At most one pair adds up to the target.
- **Example:**

  ```text
  Input:  pairPositionsNoSelf([3, 4], 6)
  Output: null
  Input:  pairPositionsNoSelf([3, 3], 6)
  Output: [0, 1]
  Input:  pairPositionsNoSelf([1, 5, 9], 14)
  Output: [1, 2]
  ```

- **Explanation:** A lone `3` needs a second `3` to reach 6, and `[3, 4]` has none. In `[3, 3]` there are two separate entries, so they may pair.
- **Hints:**
  - **Hint 1:** Run the code by hand on `[3, 4]` with target 6 and watch what the map holds when `has(3)` is asked.
  - **Hint 2:** The current entry is already in the map when the question is asked. Is that fair?
  - **Hint 3:** Ask the question first, and write the current value into the map only after the question was answered "no".
- **Starter code:**

  ```js
  function pairPositionsNoSelf(numbers, target) {
    // TODO: the order of the lines inside the loop is wrong; fix it
    const positionOf = new Map(); // value -> position
    for (let index = 0; index < numbers.length; index += 1) {
      positionOf.set(numbers[index], index);
      const needed = target - numbers[index];
      if (positionOf.has(needed)) {
        return [positionOf.get(needed), index];
      }
    }
    return null;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Falsy Index

- **Difficulty:** Beginner
- **Concepts:** debugging, `has` versus truthiness, a stored `0`
- **Problem description:** `shortestRepeatGap(items)` should return the smallest distance between two equal items (their positions subtracted), or `-1` when no item repeats. The code below remembers the most recent position of every item, but it misses repeats whose earlier position is `0`: `shortestRepeatGap([7, 1, 7])` returns `-1` instead of `2`. Find the bug and fix it.
- **Input:** `items`, an array of numbers or strings.
- **Output:** The smallest gap, or `-1`.
- **Constraints:** `0 <= items.length <= 100000`.
- **Example:**

  ```text
  Input:  shortestRepeatGap([7, 1, 7])
  Output: 2
  Input:  shortestRepeatGap([1, 2, 3, 1, 2])
  Output: 3
  Input:  shortestRepeatGap([])
  Output: -1
  ```

- **Explanation:** The two `7`s are 2 positions apart. In the second list `1` repeats after 3 steps and `2` repeats after 3 steps.
- **Hints:**
  - **Hint 1:** What does `lastPosition.get(item)` return when the earlier position is `0`? Is that value "true" or "false" inside an `if`?
  - **Hint 2:** A `Map` has a method that asks only whether the key exists.
  - **Hint 3:** Replace the truthiness test by `lastPosition.has(items[index])`, and read the stored position inside the `if`.
- **Starter code:**

  ```js
  function shortestRepeatGap(items) {
    // TODO: the condition in the if statement has a bug
    const lastPosition = new Map(); // item -> most recent position
    let shortest = -1;
    for (let index = 0; index < items.length; index += 1) {
      const previous = lastPosition.get(items[index]);
      if (previous) {
        const gap = index - previous;
        if (shortest === -1 || gap < shortest) {
          shortest = gap;
        }
      }
      lastPosition.set(items[index], index);
    }
    return shortest;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Colliding Keys

- **Difficulty:** Beginner
- **Concepts:** debugging, compound key, separator, seen `Set`
- **Problem description:** A booking is a pair `[room, hour]`. `firstDoubleBooking(bookings)` should return the position of the first booking whose room and hour were already booked earlier, or `-1`. The code below glues the two numbers into one text key, but different bookings can then share a key: `[1, 11]` and `[11, 1]` both become `'111'`. Fix the key so that two bookings share a key only when they are the same booking.
- **Input:** `bookings`, an array of `[room, hour]` pairs of whole numbers.
- **Output:** A position, or `-1`.
- **Constraints:** `0 <= bookings.length <= 100000`.
- **Example:**

  ```text
  Input:  firstDoubleBooking([[1, 11], [11, 1]])
  Output: -1
  Input:  firstDoubleBooking([[2, 9], [3, 9], [2, 9]])
  Output: 2
  Input:  firstDoubleBooking([])
  Output: -1
  ```

- **Explanation:** Room 1 at hour 11 and room 11 at hour 1 are different bookings. Room 2 at hour 9 appears at positions 0 and 2, so position 2 is the first double booking.
- **Hints:**
  - **Hint 1:** Write the key for `[1, 11]` and for `[11, 1]` on paper. What is lost when the numbers are glued together?
  - **Hint 2:** Put a character between the two parts that cannot appear inside a number.
  - **Hint 3:** Build the key from the room, a comma and the hour. The rest of the function stays the same.
- **Starter code:**

  ```js
  function firstDoubleBooking(bookings) {
    // TODO: the key can collide; fix how it is built
    const taken = new Set(); // keys of the slots already booked
    for (let index = 0; index < bookings.length; index += 1) {
      const [room, hour] = bookings[index];
      const key = String(room) + String(hour);
      if (taken.has(key)) {
        return index;
      }
      taken.add(key);
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Two Readings Exactly k Apart

- **Difficulty:** Beginner
- **Concepts:** two complements, `Set`, edge case `k = 0`
- **Problem description:** A sensor logs whole-number readings. Write `hasReadingsKApart(readings, k)` that returns `true` when two entries at **different positions** differ by exactly `k` (the larger minus the smaller). For a reading `x` there are two partners: `x + k` and `x - k`. Ask a `Set` of earlier readings about both. Think about what `k = 0` means.
- **Input:** `readings`, an array of whole numbers; `k`, a whole number with `k >= 0`.
- **Output:** A boolean.
- **Constraints:** `0 <= readings.length <= 100000`.
- **Example:**

  ```text
  Input:  hasReadingsKApart([10, 3, 7], 4)
  Output: true
  Input:  hasReadingsKApart([1, 5, 9], 3)
  Output: false
  Input:  hasReadingsKApart([4, 4], 0)
  Output: true
  Input:  hasReadingsKApart([4], 0)
  Output: false
  ```

- **Explanation:** `7 - 3 = 4`, so the first list works. No two of `1, 5, 9` differ by 3. With `k = 0` we need two equal readings at different positions: `[4, 4]` has them, `[4]` does not.
- **Hints:**
  - **Hint 1:** If an earlier reading `y` and the current `x` differ by `k`, what are the two possible values of `y`?
  - **Hint 2:** Store each reading after asking, so a reading never counts as its own partner. Does this also settle `k = 0`?
  - **Hint 3:** For each `x`: if the set has `x + k` or has `x - k`, return `true`. Otherwise add `x`. Return `false` at the end.
- **Starter code:**

  ```js
  function hasReadingsKApart(readings, k) {
    // TODO: look up both x + k and x - k in a Set of earlier readings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Two Numbers That Multiply to a Target

- **Difficulty:** Beginner
- **Concepts:** complement by division, `Set`, zero as a special case
- **Problem description:** Write `hasProductPair(numbers, target)` that returns `true` when two entries at different positions multiply to `target`. For a non-zero entry `x` the partner is `target / x`. Dividing by zero is not allowed, so zero needs its own thought: `0 * anything` is `0`, so a zero can only help when `target` is `0`.
- **Input:** `numbers`, an array of whole numbers (negatives and zeros allowed); `target`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 100000`. An entry cannot be paired with itself.
- **Example:**

  ```text
  Input:  hasProductPair([2, 5, 3, 7], 15)
  Output: true
  Input:  hasProductPair([4, 6], 10)
  Output: false
  Input:  hasProductPair([0, 4], 0)
  Output: true
  Input:  hasProductPair([0], 0)
  Output: false
  ```

- **Explanation:** `5 * 3 = 15`. `4 * 6 = 24`, not 10. In `[0, 4]` the zero times the 4 is 0. A lone zero has no partner.
- **Hints:**
  - **Hint 1:** What does the loop ask for when `x` is not zero? What if the answer is not a whole number, such as `7 / 2`?
  - **Hint 2:** The set holds only whole numbers, so a fractional partner is simply "not found". Handle `x === 0` in a separate branch.
  - **Hint 3:** If `x` is `0`: return `true` when `target` is `0` and the set is not empty. Otherwise return `true` when the set has `target / x`. Add `x` to the set after the checks.
- **Starter code:**

  ```js
  function hasProductPair(numbers, target) {
    // TODO: Set of earlier numbers; partner is target / x, and zero is special
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: In at Least Two of Three Lists

- **Difficulty:** Beginner
- **Concepts:** `Set` per list, combining sets, a `Map` counter
- **Problem description:** Three teams each submit a list of ticket numbers, and a team may list a number more than once. Write `inAtLeastTwoLists(first, second, third)` that returns every number that appears in **at least two of the three lists**, each number once, sorted from smallest to largest. A number repeated inside a single list still counts only once for that list, so turn each list into a `Set` before counting.
- **Input:** `first`, `second`, `third`, arrays of whole numbers.
- **Output:** A sorted array of distinct numbers.
- **Constraints:** `0 <= length <= 100000` for each list.
- **Example:**

  ```text
  Input:  inAtLeastTwoLists([1, 1, 3], [3, 4], [1, 5])
  Output: [1, 3]
  Input:  inAtLeastTwoLists([1], [2], [3])
  Output: []
  Input:  inAtLeastTwoLists([2, 2], [2], [2])
  Output: [2]
  ```

- **Explanation:** `1` is in the first and third lists, and `3` is in the first and second. `4` and `5` are in one list each. In the last example the number `2` is in all three lists and is reported once.
- **Hints:**
  - **Hint 1:** What should happen to the two `1`s inside the first list?
  - **Hint 2:** For every value in a list's `Set`, add one to a `Map` that counts how many lists hold that value.
  - **Hint 3:** Loop over the three lists, and over each list's `Set`, and add 1 to the counter of each value. Keep the values whose counter is at least 2, then sort them with `(a, b) => a - b`.
- **Starter code:**

  ```js
  function inAtLeastTwoLists(first, second, third) {
    // TODO: one Set per list, a Map counting the lists that hold each value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Map Each Position to Its Twin

- **Difficulty:** Beginner
- **Concepts:** `Map` from value to a list of positions, two passes
- **Problem description:** Write `twinPositions(items)` that returns an array with one entry per position. Entry `i` is the list of **all other positions** that hold the same value as position `i`, in increasing order, or an empty list when the item is unique. First build a `Map` from each value to the list of all positions where it occurs, then use it to answer for every position.
- **Input:** `items`, an array of numbers or strings.
- **Output:** An array of arrays of positions.
- **Constraints:** `0 <= items.length <= 10000`.
- **Example:**

  ```text
  Input:  twinPositions([5, 1, 5, 5])
  Output: [[2, 3], [], [0, 3], [0, 2]]
  Input:  twinPositions(['a', 'b'])
  Output: [[], []]
  Input:  twinPositions([])
  Output: []
  ```

- **Explanation:** The value `5` sits at positions 0, 2 and 3. Position 0 has the twins 2 and 3, position 2 has 0 and 3, position 3 has 0 and 2. The `1` is alone, so its list is empty.
- **Hints:**
  - **Hint 1:** If you knew all positions of `5` at once, how would you answer for position 2?
  - **Hint 2:** Pass 1 builds `value -> [positions]`. Pass 2 copies the list for each position while leaving out the position itself.
  - **Hint 3:** Pass 1: `if (!positionsOf.has(v)) positionsOf.set(v, []); positionsOf.get(v).push(index)`. Pass 2: for each index loop over `positionsOf.get(items[index])` and keep every position that is not `index`.
- **Starter code:**

  ```js
  function twinPositions(items) {
    // TODO: first a Map from value to all its positions, then one list per position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Group Equivalent Fractions

- **Difficulty:** Beginner
- **Concepts:** canonical key, greatest common divisor, `Map` of lists
- **Problem description:** Two fractions are **equivalent** when they have the same value, such as `1/2`, `2/4` and `3/6`. Write `groupEquivalentFractions(fractions)` that groups equivalent fractions. A fraction is a pair `[numerator, denominator]`. The canonical key is the fraction in lowest terms: divide both parts by their greatest common divisor (GCD). Return the groups in order of first appearance, keeping each fraction as it was given.
- **Input:** `fractions`, an array of `[numerator, denominator]` pairs of positive whole numbers.
- **Output:** An array of groups, each an array of the original pairs.
- **Constraints:** `0 <= fractions.length <= 10000`.
- **Example:**

  ```text
  Input:  groupEquivalentFractions([[1, 2], [2, 4], [1, 3], [3, 6], [2, 6]])
  Output: [[[1, 2], [2, 4], [3, 6]], [[1, 3], [2, 6]]]
  Input:  groupEquivalentFractions([[5, 5], [1, 1]])
  Output: [[[5, 5], [1, 1]]]
  Input:  groupEquivalentFractions([])
  Output: []
  ```

- **Explanation:** `1/2`, `2/4` and `3/6` all reduce to `1/2`. `1/3` and `2/6` reduce to `1/3`. Both `5/5` and `1/1` reduce to `1/1`.
- **Hints:**
  - **Hint 1:** What do `2/4` and `3/6` look like after dividing the top and bottom by the same number?
  - **Hint 2:** Write a small GCD helper (Euclid's rule: replace `(a, b)` by `(b, a % b)` until `b` is `0`). Then join the reduced parts with a comma to make a text key.
  - **Hint 3:** `divisor = gcd(top, bottom)`; `key = (top / divisor) + ',' + (bottom / divisor)`. Use the grouping template: create the list if the key is new, then push the original pair.
- **Starter code:**

  ```js
  function groupEquivalentFractions(fractions) {
    // TODO: key = the fraction in lowest terms; Map from key to a list of fractions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Trace the Lookups

- **Difficulty:** Beginner
- **Concepts:** predict then implement, complement lookup, recording steps in an array
- **Problem description:** Before you code, predict the trace for `[1, 6, 4, 5]` and target `9` on paper. Then write `traceComplementSearch(numbers, target)` that walks the list once, using a `Map` from value to position, and returns one text line per number visited: `'<value>: need <partner>, not found'`, or `'<value>: need <partner>, found at <position>'` for the partner's stored position. Stop after the first line that says found. Your lines let a beginner watch a complement search.
- **Input:** `numbers`, an array of whole numbers; `target`, a whole number.
- **Output:** An array of text lines, one per number visited.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  traceComplementSearch([1, 6, 4, 5], 9)
  Output: ['1: need 8, not found', '6: need 3, not found', '4: need 5, not found', '5: need 4, found at 2']
  Input:  traceComplementSearch([1, 2], 10)
  Output: ['1: need 9, not found', '2: need 8, not found']
  Input:  traceComplementSearch([], 5)
  Output: []
  ```

- **Explanation:** At `5` the partner `4` was stored earlier at position 2, so the search stops there. Without a pair, every number gets a "not found" line.
- **Hints:**
  - **Hint 1:** Which lines of the complement lookup produce the information you must print?
  - **Hint 2:** Make the line first (partner, then found or not), push it, and only then decide whether to stop or to store the value.
  - **Hint 3:** For each position: `needed = target - value`. If the map has `needed`, push the "found at" line and return the lines. Otherwise push the "not found" line, then store the value.
- **Starter code:**

  ```js
  function traceComplementSearch(numbers, target) {
    // TODO: build one text line per number while searching
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Wrap a Function in a Cache

- **Difficulty:** Beginner
- **Concepts:** caching, `Map`, `has` before `get`, counting real calls, closure
- **Problem description:** An expensive function should run only once for each input. Write `makeCountingCache(compute)` that returns an object with two methods. `get(input)` returns the answer for `input`, calling `compute(input)` only the first time that input is asked and reusing the stored answer afterwards. `computeCount()` returns how many times `compute` was really called. Answers such as `0` or `undefined` are real answers and must also be remembered.
- **Input:** `compute`, a function of one number or string; later, `input` values.
- **Output:** An object `{ get, computeCount }`.
- **Constraints:** `compute` always returns the same answer for the same input.
- **Example:**

  ```text
  Input:  cache = makeCountingCache((n) => n * n)
          cache.get(0); cache.get(0); cache.get(5); cache.get(5)
  Output: cache.computeCount() is 2
  Input:  cache.get(5)
  Output: 25
  ```

- **Explanation:** The inputs `0` and `5` are each computed once. The answer for `0` is `0`, which is falsy, so the check must use `has`, not the answer's truthiness.
- **Hints:**
  - **Hint 1:** What must be remembered between two calls to `get`?
  - **Hint 2:** Keep a `Map` from input to answer and a counter, both outside `get`, so every call can see them.
  - **Hint 3:** In `get`: if `!answers.has(input)`, add 1 to the counter and store `compute(input)`. Then return `answers.get(input)`.
- **Starter code:**

  ```js
  function makeCountingCache(compute) {
    // TODO: return { get(input) {...}, computeCount() {...} }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Count Pairs With a Target Sum

- **Difficulty:** Basic
- **Concepts:** pair counting, `Map` of counts, ask then record
- **Problem description:** A shop wants to know how many different pairs of items cost exactly `target` together. A **pair** is two different positions `i < j`; equal prices at different positions give different pairs. Write `countSumPairs(numbers, target)` that returns the number of such pairs. Do not list the pairs. For each price, add the number of **earlier** prices that complete it, then record the price in a `Map` of counts. Compare with the two-loop idea, which checks every pair.
- **Input:** `numbers`, an array of whole numbers (negatives and zeros allowed); `target`, a whole number.
- **Output:** A whole number, the count of pairs.
- **Constraints:** `0 <= numbers.length <= 100000`. The answer can reach about 5 billion, which JavaScript numbers hold exactly.
- **Example:**

  ```text
  Input:  countSumPairs([1, 5, 5, 5, 9], 10)
  Output: 4
  Input:  countSumPairs([2, 2, 2], 4)
  Output: 3
  Input:  countSumPairs([1, 2, 3], 10)
  Output: 0
  ```

- **Explanation:** In the first list `1 + 9` is one pair, and the three `5`s form three pairs of equal prices, so 4. In `[2, 2, 2]` every two of the three 2s make a pair: 3 pairs.
- **Hints:**
  - **Hint 1:** When you reach a price `x`, how many earlier prices pair with it?
  - **Hint 2:** That number is how many times `target - x` has been seen so far. Store counts in a `Map`, and use `?? 0` for a price not seen yet.
  - **Hint 3:** For each `x`: `pairs += counts.get(target - x) ?? 0`, and only then `counts.set(x, (counts.get(x) ?? 0) + 1)`.
- **Starter code:**

  ```js
  function countSumPairs(numbers, target) {
    // TODO: a Map of counts of earlier prices; add the matches for each new price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Split Into Two Known Words

- **Difficulty:** Basic
- **Concepts:** complement lookup on strings, `Set` of words, `slice`
- **Problem description:** A product code is valid when it is exactly two dictionary words glued together, such as `sunflower` = `sun` + `flower`. Write `canSplitIntoTwoWords(text, dictionary)` that returns `true` when some cut position splits `text` into a non-empty left part and a non-empty right part that are **both** in the dictionary. The two parts may be the same word. For each cut, the "partner" of the left part is the right part: look both up in a `Set` instead of scanning the dictionary.
- **Input:** `text`, a lower-case string; `dictionary`, an array of lower-case non-empty words.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000`; `0 <= dictionary.length <= 100000`.
- **Example:**

  ```text
  Input:  canSplitIntoTwoWords('sunflower', ['sun', 'flower', 'moon'])
  Output: true
  Input:  canSplitIntoTwoWords('moonmoon', ['moon'])
  Output: true
  Input:  canSplitIntoTwoWords('sun', ['sun'])
  Output: false
  ```

- **Explanation:** `sunflower` cuts into `sun` and `flower`, both known. `moonmoon` is two copies of `moon`. For `sun` the only way to get two non-empty parts uses pieces such as `s` and `un`, which are not words.
- **Hints:**
  - **Hint 1:** How many places can you cut a string of length `L` into two non-empty parts?
  - **Hint 2:** Put the dictionary in a `Set` once. For each cut, `text.slice(0, cut)` is the left part and `text.slice(cut)` the right part.
  - **Hint 3:** For `cut` from 1 to `text.length - 1`: if the set has the left part and the set has the right part, return `true`. After the loop return `false`.
- **Starter code:**

  ```js
  function canSplitIntoTwoWords(text, dictionary) {
    // TODO: Set of dictionary words; try every cut position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Group Anagrams by Letter Counts

- **Difficulty:** Basic
- **Concepts:** canonical key from letter counts, `Map` of lists, `charCodeAt`
- **Problem description:** Group words that are anagrams of each other, like the lesson did, but build the canonical key **without sorting**: count the letters. Write `groupAnagramsByCounts(words)` that returns the groups in order of first appearance, each group in input order. The key is the 26 letter counts (a, b, ... z) joined with commas, so `eat` and `tea` share it. Then name one case where sorting the letters is cheaper than counting.
- **Input:** `words`, an array of lower-case words (possibly empty strings).
- **Output:** An array of groups (arrays of words).
- **Constraints:** `0 <= words.length <= 10000`; each word has at most 1000 letters, all in `a` to `z`.
- **Example:**

  ```text
  Input:  groupAnagramsByCounts(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
  Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
  Input:  groupAnagramsByCounts(['a', 'b', 'a'])
  Output: [['a', 'a'], ['b']]
  Input:  groupAnagramsByCounts([])
  Output: []
  ```

- **Explanation:** `eat`, `tea` and `ate` all contain one `a`, one `e` and one `t`, so their count lists are identical. `tan` and `nat` share another list, and `bat` has its own.
- **Hints:**
  - **Hint 1:** Two words are anagrams exactly when each letter occurs equally often in both.
  - **Hint 2:** The position of a letter in the alphabet is `letter.charCodeAt(0) - 97`. Make 26 counters and add 1 for each letter.
  - **Hint 3:** `counts = new Array(26).fill(0)`; for each letter `counts[code - 97] += 1`; `key = counts.join(',')`. Then use the grouping template.
- **Starter code:**

  ```js
  function groupAnagramsByCounts(words) {
    // TODO: key = the 26 letter counts joined by commas; Map from key to words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Group Shifted Words

- **Difficulty:** Basic
- **Concepts:** canonical key from differences, wrap-around with `% 26`
- **Problem description:** Shifting a word moves every letter the same number of steps forward in the alphabet, wrapping from `z` back to `a`: `abc` shifted by 1 is `bcd`, and `xyz` shifted by 3 is `abc`. Write `groupShiftedWords(words)` that groups words that are shifts of each other, in order of first appearance. The key is the list of **gaps** between neighbouring letters, taken modulo 26 so that the wrap works. A word of one letter has no gaps, so all one-letter words belong together.
- **Input:** `words`, an array of non-empty lower-case words.
- **Output:** An array of groups (arrays of words).
- **Constraints:** `0 <= words.length <= 10000`; each word has at most 100 letters. Words of different lengths are never shifts of each other.
- **Example:**

  ```text
  Input:  groupShiftedWords(['abc', 'bcd', 'acef', 'xyz', 'az', 'ba', 'a', 'z'])
  Output: [['abc', 'bcd', 'xyz'], ['acef'], ['az', 'ba'], ['a', 'z']]
  Input:  groupShiftedWords([])
  Output: []
  ```

- **Explanation:** `abc`, `bcd` and `xyz` all have gaps `1,1`. `az` has gap 25 (from `a` forward to `z`) and `ba` has gap `(0 - 1 + 26) % 26 = 25`, so they match. `acef` has gaps `2,2,1`.
- **Hints:**
  - **Hint 1:** What stays the same when every letter moves by the same number of steps?
  - **Hint 2:** The gap from letter `p` to the next letter `q` is the difference of their codes. A negative difference needs `+ 26` before `% 26`.
  - **Hint 3:** `gap = (code(q) - code(p) + 26) % 26` for each neighbouring pair; `key = gaps.join(',')`. Group with a `Map` from key to list.
- **Starter code:**

  ```js
  function groupShiftedWords(words) {
    // TODO: key = the gaps between neighbouring letters; group by key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Minimum Index Sum of Two Lists

- **Difficulty:** Basic
- **Concepts:** index `Map`, one lookup per item of the second list, tracking a minimum
- **Problem description:** Two friends each rank restaurants in a list (position 0 is the favourite). Write `minimumIndexSum(first, second)` that returns the restaurants that appear in **both** lists and have the **smallest sum of their two positions**, in the order of the first list. Inside one list no restaurant appears twice. Compare with the nested loop that tries every restaurant of one list against every restaurant of the other.
- **Input:** `first` and `second`, arrays of distinct strings (distinct within each list).
- **Output:** An array of strings, empty when nothing is shared.
- **Constraints:** `0 <= length <= 100000` for each list.
- **Example:**

  ```text
  Input:  minimumIndexSum(['shogun', 'tapioca', 'burger'], ['burger', 'shogun', 'tapioca'])
  Output: ['shogun']
  Input:  minimumIndexSum(['a', 'b', 'c'], ['c', 'b', 'a'])
  Output: ['a', 'b', 'c']
  Input:  minimumIndexSum(['x'], ['y'])
  Output: []
  ```

- **Explanation:** In the first example the sums are `shogun` 0 + 1 = 1, `tapioca` 1 + 2 = 3, `burger` 2 + 0 = 2, so only `shogun` has the smallest sum. In the second example every sum is 2, so all three tie.
- **Hints:**
  - **Hint 1:** For each restaurant of one list, what do you need to know about the other list?
  - **Hint 2:** Build a `Map` from restaurant to position for the second list, then walk the first list.
  - **Hint 3:** Keep `bestSum` (start at infinity) and a result list. For each shared item compute `sum`. A smaller sum replaces the result with this item; an equal sum adds it.
- **Starter code:**

  ```js
  function minimumIndexSum(first, second) {
    // TODO: Map from item to position in the second list, then walk the first list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Odd One Out by Toggling

- **Difficulty:** Basic
- **Concepts:** `Set` that toggles membership, `add` and `delete`, an invariant
- **Problem description:** A warehouse scans a crate id when a crate goes out and again when it comes back. Every id is scanned an even number of times, except for one id that is scanned an odd number of times. Write `oddOneOut(numbers)` that returns that id. Do not count the scans. Use a `Set` that **toggles**: when a number arrives and the set already holds it, delete it; otherwise add it. Explain to yourself why only the odd one is left at the end.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** The one number that occurs an odd number of times.
- **Constraints:** `1 <= numbers.length <= 100001`. Exactly one number occurs an odd number of times (its count may be 1, 3, 5, ...). The value `0` is allowed.
- **Example:**

  ```text
  Input:  oddOneOut([4, 1, 2, 1, 2])
  Output: 4
  Input:  oddOneOut([7])
  Output: 7
  Input:  oddOneOut([5, 5, 9, 9, 9])
  Output: 9
  ```

- **Explanation:** In the first list `1` and `2` each occur twice, so they cancel out. In the third list `5` occurs twice and `9` three times, so `9` is the odd one.
- **Hints:**
  - **Hint 1:** Think of the set as "numbers with an odd count so far". What happens to a number's membership each time it is scanned?
  - **Hint 2:** Scanned an even number of times means "not in the set". Scanned an odd number of times means "in the set".
  - **Hint 3:** For each number: `if (set.has(n)) set.delete(n); else set.add(n);`. At the end the set holds one number. Read it with `[...set][0]`.
- **Starter code:**

  ```js
  function oddOneOut(numbers) {
    // TODO: a Set that adds a number the first time and removes it the second time
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Count Equal Domino Pairs

- **Difficulty:** Basic
- **Concepts:** order-free canonical key, pair counting, `Map` of counts
- **Problem description:** A domino is a pair `[a, b]` of dots. Two dominoes are **equal** when they match after turning one around: `[1, 2]` equals `[2, 1]`. Write `countEqualDominoPairs(dominoes)` that returns the number of pairs of positions `i < j` holding equal dominoes. Build a key that is the same for `[a, b]` and `[b, a]` (put the smaller number first), then count pairs as in Problem 21: add the number of earlier dominoes with the same key.
- **Input:** `dominoes`, an array of `[a, b]` pairs of digits from 1 to 9.
- **Output:** A whole number.
- **Constraints:** `0 <= dominoes.length <= 100000`.
- **Example:**

  ```text
  Input:  countEqualDominoPairs([[1, 2], [2, 1], [3, 4], [5, 6]])
  Output: 1
  Input:  countEqualDominoPairs([[1, 2], [1, 2], [1, 1], [1, 2], [2, 2]])
  Output: 3
  Input:  countEqualDominoPairs([])
  Output: 0
  ```

- **Explanation:** In the first list only the first two dominoes are equal. In the second list the three `[1, 2]` dominoes make 3 pairs, and `[1, 1]` and `[2, 2]` have no twin.
- **Hints:**
  - **Hint 1:** What number can you compute from `[a, b]` that does not change when `a` and `b` swap?
  - **Hint 2:** Digits are at most 9, so `smaller * 10 + larger` is a different whole number for every different domino.
  - **Hint 3:** For each domino: `key = Math.min(a, b) * 10 + Math.max(a, b)`; `pairs += counts.get(key) ?? 0`; then add 1 to `counts` for the key.
- **Starter code:**

  ```js
  function countEqualDominoPairs(dominoes) {
    // TODO: key = smaller * 10 + larger; count earlier dominoes with the same key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Build the Substitution Table

- **Difficulty:** Basic
- **Concepts:** building a one-to-one mapping, two `Map`s, state that lasts across several pairs
- **Problem description:** A secret code replaces every letter by another letter. You see several `[plain, coded]` message pairs that were produced with the **same** code. Write `buildSubstitutionTable(messages)` that returns a `Map` from each plain letter to its coded letter, or `null` when the pairs cannot come from one code. The code is invalid when one letter has two different images, when two letters share one image, or when a plain and a coded text have different lengths.
- **Input:** `messages`, an array of `[plain, coded]` string pairs.
- **Output:** A `Map` from plain letter to coded letter, or `null`.
- **Constraints:** `0 <= messages.length <= 1000`; each text has at most 1000 letters. No messages gives an empty `Map`.
- **Example:**

  ```text
  Input:  [...buildSubstitutionTable([['ab', 'xy'], ['ba', 'yx']])]
  Output: [['a', 'x'], ['b', 'y']]
  Input:  buildSubstitutionTable([['ab', 'xy'], ['aa', 'xz']])
  Output: null
  Input:  buildSubstitutionTable([['ab', 'xy'], ['cb', 'xy']])
  Output: null
  ```

- **Explanation:** In the first example the second pair repeats the same code, so the table has two entries. In the second example `a` would have to become both `x` and `z`. In the third example `a` and `c` would both become `x`.
- **Hints:**
  - **Hint 1:** Which two checks did Problem 9 need for a single pair of words? Do they still apply when the maps live across several pairs?
  - **Hint 2:** Create `forward` and `backward` once, outside the loop over the messages, and keep filling them.
  - **Hint 3:** For each message, return `null` if the lengths differ. For each position: if `forward` holds the plain letter with another image, or `backward` holds the coded letter with another source, return `null`. Otherwise record both directions. Return `forward`.
- **Starter code:**

  ```js
  function buildSubstitutionTable(messages) {
    // TODO: forward and backward Maps shared by all message pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Fair Swap

- **Difficulty:** Basic
- **Concepts:** a complement found by algebra, `Set`, brute force versus lookup
- **Problem description:** Alice and Bob each own candy bars of different sizes. They want to swap **one** bar each so that afterwards they own the same total. Write `fairSwap(aliceBars, bobBars)` that returns `[aliceBar, bobBar]` (the sizes to swap), or `null` if no swap works. If there are several, return the one whose Alice bar comes first in Alice's list. Work out on paper which Bob bar goes with a given Alice bar `a`: it is the number `b` with `aliceTotal - a + b = bobTotal - b + a`.
- **Input:** `aliceBars` and `bobBars`, arrays of positive whole numbers.
- **Output:** `[aliceBar, bobBar]` or `null`.
- **Constraints:** `1 <= length <= 10000` for each list.
- **Example:**

  ```text
  Input:  fairSwap([1, 2], [2, 3])
  Output: [1, 2]
  Input:  fairSwap([2], [1, 3])
  Output: [2, 3]
  Input:  fairSwap([1], [2])
  Output: null
  ```

- **Explanation:** In the first example the totals are 3 and 5. Swapping Alice's `1` for Bob's `2` gives 4 and 4. In the third example the totals are 1 and 2, and the gap 1 cannot be shared equally.
- **Hints:**
  - **Hint 1:** Move everything with `b` to one side of the equation and everything with `a` to the other.
  - **Hint 2:** You get `b = a + (bobTotal - aliceTotal) / 2`. If the difference of totals is odd, no swap can work.
  - **Hint 3:** Put Bob's bars in a `Set`. For each Alice bar `a` in order, compute `b` from the formula and return `[a, b]` when the set has `b`. Return `null` at the end.
- **Starter code:**

  ```js
  function fairSwap(aliceBars, bobBars) {
    // TODO: partner b = a + (bobTotal - aliceTotal) / 2, looked up in a Set
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Cache a Symmetric Function

- **Difficulty:** Basic
- **Concepts:** caching, a canonical key for an unordered pair, collision-free key
- **Problem description:** A map service computes the distance between two city ids. The answer does not depend on the order: `compute(a, b)` equals `compute(b, a)`. Write `makeSymmetricCache(compute)` that returns `{ get, computeCount }`. `get(a, b)` returns the answer, calling `compute` only if neither `(a, b)` nor `(b, a)` was asked before. `computeCount()` returns how many real calls happened. Make the key from the smaller id, a comma and the larger id.
- **Input:** `compute`, a function of two non-negative whole numbers; then calls `get(a, b)`.
- **Output:** An object `{ get, computeCount }`.
- **Constraints:** `compute(a, b)` always equals `compute(b, a)`. Ids are non-negative whole numbers.
- **Example:**

  ```text
  Input:  cache = makeSymmetricCache((a, b) => Math.abs(a - b))
          cache.get(2, 5); cache.get(5, 2)
  Output: both calls return 3, and cache.computeCount() is 1
  Input:  cache.get(1, 111); cache.get(11, 11)
  Output: 110 and 0, and cache.computeCount() is 3 (same cache as above)
  ```

- **Explanation:** `(2, 5)` and `(5, 2)` are the same question, so `compute` runs once. The pairs `(1, 111)` and `(11, 11)` are different questions, so each runs, which is why the key needs a separator: without it both would become `1111`.
- **Hints:**
  - **Hint 1:** What single "name" does the unordered pair `{2, 5}` have, whichever order you write it in?
  - **Hint 2:** Take `Math.min(a, b)` and `Math.max(a, b)` and join them with a comma. Store answers in a `Map` under that text.
  - **Hint 3:** In `get`: build the key; if `!answers.has(key)`, count one call and store `compute(a, b)`; return the stored answer.
- **Starter code:**

  ```js
  function makeSymmetricCache(compute) {
    // TODO: return { get(a, b) {...}, computeCount() {...} } with a canonical key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Longest Streak of Consecutive Days

- **Difficulty:** Intermediate
- **Concepts:** `Set`, run starts, returning the run itself, tie rule
- **Problem description:** A fitness app stores the day numbers on which a user trained, in any order and with repeats. A **streak** is a run of consecutive day numbers such as `4, 5, 6`. Write `longestStreak(days)` that returns the days of the longest streak as an array in increasing order. If two streaks are equally long, return the one that starts on the **smaller** day. Do not sort: put the days in a `Set` and start a walk only at a day whose previous day is missing.
- **Input:** `days`, an array of whole numbers (negatives allowed).
- **Output:** An array of consecutive whole numbers, or `[]` for no days.
- **Constraints:** `0 <= days.length <= 100000`.
- **Example:**

  ```text
  Input:  longestStreak([100, 4, 200, 1, 3, 2])
  Output: [1, 2, 3, 4]
  Input:  longestStreak([10, 11, 5, 6])
  Output: [5, 6]
  Input:  longestStreak([7, 7])
  Output: [7]
  ```

- **Explanation:** In the first list `1, 2, 3, 4` is the longest streak. In the second list both `10, 11` and `5, 6` have length 2, so the one starting at 5 wins. Repeated days count once.
- **Hints:**
  - **Hint 1:** In Example 4 of the lesson only the length was needed. What must you remember to return the days?
  - **Hint 2:** Remember the best start and the best length. A walk that ties the best length replaces it only when its start is smaller.
  - **Hint 3:** For each `start` in the set with `!set.has(start - 1)`: count `length` while `set.has(start + length)`. Update the best start and length. At the end build `[bestStart, bestStart + 1, ...]` with `bestLength` entries.
- **Starter code:**

  ```js
  function longestStreak(days) {
    // TODO: Set, walk only from run starts, remember the best start and length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Degree of an Array

- **Difficulty:** Intermediate
- **Concepts:** `Map` holding count, first index and last index together
- **Problem description:** The **degree** of an array is the largest number of times any single value occurs in it. Write `degreeSpan(numbers)` that returns the length of the **shortest contiguous piece** of the array (a slice of neighbouring positions) that has the same degree as the whole array. A piece with the same degree must contain every copy of one of the most frequent values, so the best piece for a value runs from its first position to its last position.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A whole number, `0` for an empty array.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  degreeSpan([1, 2, 2, 3, 1])
  Output: 2
  Input:  degreeSpan([1, 2, 2, 3, 1, 4, 2])
  Output: 6
  Input:  degreeSpan([7])
  Output: 1
  ```

- **Explanation:** In the first array both `1` and `2` occur twice (degree 2). The span of `1` is positions 0 to 4 (length 5) and the span of `2` is positions 1 to 2 (length 2), so the answer is 2. In the second array `2` occurs three times, from position 1 to position 6.
- **Hints:**
  - **Hint 1:** For one value, which two positions and which count describe its best piece?
  - **Hint 2:** Keep one entry per value in a `Map`: how many times it occurred, the first position and the last position. Update the entry on every sighting.
  - **Hint 3:** After one pass, loop over the entries. A larger count replaces the answer; an equal count replaces it only if `last - first + 1` is smaller.
- **Starter code:**

  ```js
  function degreeSpan(numbers) {
    // TODO: Map from value to { count, first, last }, then pick the best entry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Pair Up by Remainder

- **Difficulty:** Intermediate
- **Concepts:** complement of a remainder, `Map` of counts, even and middle cases
- **Problem description:** A teacher wants to split a class into pairs so that the **sum of the two scores in every pair is divisible by `k`**. Write `canPairByRemainder(scores, k)` that returns `true` when all scores can be placed into such pairs (each score used once). Two scores with remainders `r` and `k - r` always fit together, so you only need to count how many scores have each remainder. Handle negative scores: the remainder of `-1` for `k = 5` should be `4`.
- **Input:** `scores`, an array of whole numbers; `k`, a positive whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= scores.length <= 100000`. An odd number of scores can never be paired.
- **Example:**

  ```text
  Input:  canPairByRemainder([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5)
  Output: true
  Input:  canPairByRemainder([1, 2, 3, 4, 5, 6], 10)
  Output: false
  Input:  canPairByRemainder([-1, 1], 2)
  Output: true
  ```

- **Explanation:** In the first list, remainders come in matching counts: two scores with remainder 0, and two each for 1, 2, 3 and 4. In the second list the `1` would need a `9`, which is missing. In the third list `-1` and `1` both have remainder 1, and `1 + 1 = 2` is divisible by 2.
- **Hints:**
  - **Hint 1:** Which remainder must the partner of a score with remainder `r` have?
  - **Hint 2:** Normalise with `((x % k) + k) % k`. Remainder 0 (and remainder `k / 2` when `k` is even) must pair with its own kind, so their counts must be even.
  - **Hint 3:** Count scores per remainder. For every other remainder `r`, the count of `r` must equal the count of `k - r`. If any rule fails return `false`.
- **Starter code:**

  ```js
  function canPairByRemainder(scores, k) {
    // TODO: count the scores by remainder, then compare r with k - r
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count Mismatched Offset Pairs

- **Difficulty:** Intermediate
- **Concepts:** turning a condition into a key, counting the complement, pair counting
- **Problem description:** A pair of positions `i < j` is **in step** when the values climb exactly as fast as the positions: `numbers[j] - numbers[i] === j - i`. Any other pair is **mismatched**. Write `countMismatchedPairs(numbers)` that returns the number of mismatched pairs. Listing every pair is too slow for large inputs. Rewrite the in-step rule so that each position has a single key, count the in-step pairs with a `Map`, and subtract them from the total number of pairs.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 100000`. The total number of pairs of `n` positions is `n * (n - 1) / 2`.
- **Example:**

  ```text
  Input:  countMismatchedPairs([4, 1, 3, 3])
  Output: 5
  Input:  countMismatchedPairs([1, 2, 3, 4, 5])
  Output: 0
  Input:  countMismatchedPairs([7, 7])
  Output: 1
  ```

- **Explanation:** In `[4, 1, 3, 3]` the only in-step pair is positions 1 and 3 (`3 - 1 = 2` and `3 - 1 = 2`), so 6 pairs minus 1 gives 5. In `[1, 2, 3, 4, 5]` every pair is in step. In `[7, 7]` the values do not climb, but the positions do.
- **Hints:**
  - **Hint 1:** Move the `i` terms to one side of `numbers[j] - numbers[i] === j - i`. What do both sides look like?
  - **Hint 2:** The pair is in step exactly when `numbers[i] - i` equals `numbers[j] - j`. That value is the key.
  - **Hint 3:** Walk the positions: `inStep += counts.get(key) ?? 0`, then record the key; also add `index` to the total number of pairs (each position pairs with all earlier ones). Return `total - inStep`.
- **Starter code:**

  ```js
  function countMismatchedPairs(numbers) {
    // TODO: key = value - index; count in-step pairs; subtract from all pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Two Values Within t

- **Difficulty:** Intermediate
- **Concepts:** bucketing, turning a near match into an exact lookup, neighbouring buckets
- **Problem description:** A hash only finds **exact** matches, so "within `t`" needs a trick. Write `hasValuesWithin(numbers, t)` that returns `true` when two entries at different positions differ by **at most `t`**. Cut the number line into **buckets** of width `t + 1`: the bucket of `x` is `Math.floor(x / (t + 1))`. Two values in the same bucket always differ by at most `t`, and a close value of a different bucket must sit in a neighbouring bucket. A `Map` from bucket to one stored value answers both questions.
- **Input:** `numbers`, an array of whole numbers (negatives allowed); `t`, a whole number with `t >= 0`.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  hasValuesWithin([1, 9, 5, 12], 3)
  Output: true
  Input:  hasValuesWithin([1, 9, 5, 12], 2)
  Output: false
  Input:  hasValuesWithin([-5, -3], 2)
  Output: true
  ```

- **Explanation:** `12 - 9 = 3`, which is within 3 but not within 2. For `-5` and `-3` with `t = 2` the buckets are `-2` and `-1`, which are neighbours, and `-3 - (-5) = 2`.
- **Hints:**
  - **Hint 1:** If a second value lands in an already occupied bucket, can you answer `true` at once? Why?
  - **Hint 2:** Otherwise check bucket `b - 1` and bucket `b + 1`, and compare the actual difference with `t`. `Math.floor` rounds negative numbers down correctly.
  - **Hint 3:** For each `x`: `b = Math.floor(x / (t + 1))`. If the map has `b`, return `true`. If it has `b - 1` with `x - stored <= t`, or `b + 1` with `stored - x <= t`, return `true`. Otherwise `map.set(b, x)`.
- **Starter code:**

  ```js
  function hasValuesWithin(numbers, t) {
    // TODO: Map from bucket to a stored value; check the bucket and its neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Build Words One Letter at a Time

- **Difficulty:** Intermediate
- **Concepts:** `Set` of words, prefix membership tests, tie-breaking
- **Problem description:** In a word-building game a player starts with a one-letter word and adds one letter at a time, and **every step must be a word from the list**. A word is **buildable** when all of its prefixes of length 1 up to its own length are in the list (the word itself counts). Write `longestBuildableWord(words)` that returns the longest buildable word. If several have the longest length, return the one that comes first alphabetically; if no word is buildable, return `''`. Looking each prefix up in the array is slow, so keep all words in a `Set` and ask it about each prefix.
- **Input:** `words`, an array of distinct lowercase words.
- **Output:** A string.
- **Constraints:** `0 <= words.length <= 30000`; each word has 1 to 30 letters.
- **Example:**

  ```text
  Input:  longestBuildableWord(['a', 'banana', 'app', 'appl', 'ap', 'apply', 'apple'])
  Output: 'apple'
  Input:  longestBuildableWord(['xyz', 'abc'])
  Output: ''
  ```

- **Explanation:** `apple` and `apply` can both be built from `a`, `ap`, `app`, `appl`, and `apple` comes first alphabetically. `banana` needs `b`, which is missing. In the second list there is no one-letter word to start from.
- **Hints:**
  - **Hint 1:** What question about a prefix must a `Set` answer, and how many prefixes does a word of length 5 have besides itself?
  - **Hint 2:** Build the `Set` once. For each word, test the prefixes of length 1, 2, and so on, up to one letter short of the word.
  - **Hint 3:** For each word, if every shorter prefix is in the set, the word is buildable. Keep `best`: replace it when the word is longer, or equally long and alphabetically smaller.
- **Starter code:**

  ```js
  function longestBuildableWord(words) {
    // TODO: put the words in a Set, check every prefix of each word, keep the best
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Matching Rows and Columns

- **Difficulty:** Intermediate
- **Concepts:** lists as string keys, `Map` of counts, pair counting across two sources
- **Problem description:** A square grid has `n` rows and `n` columns. A row `r` and a column `c` form a **matching pair** when they hold the same numbers in the same order (the row read left to right, the column read top to bottom). Write `countMatchingRowColumnPairs(grid)` that returns how many pairs `(r, c)` match. Comparing every row with every column number by number costs O(n³). Turn each row into a string key, count the keys in a `Map`, then look up the key of each column. Join with a separator: `[1, 11]` and `[11, 1]` would both become `'111'` without one.
- **Input:** `grid`, an array of `n` arrays that each hold `n` whole numbers.
- **Output:** A whole number.
- **Constraints:** `0 <= n <= 200`; numbers may be negative or have several digits.
- **Example:**

  ```text
  Input:  countMatchingRowColumnPairs([[3, 2, 1], [1, 7, 6], [2, 7, 7]])
  Output: 1
  Input:  countMatchingRowColumnPairs([[1, 11], [11, 1]])
  Output: 2
  ```

- **Explanation:** In the first grid, row 2 is `[2, 7, 7]` and column 1 is also `[2, 7, 7]`. In the second grid row 0 equals column 0 and row 1 equals column 1, but row 0 differs from column 1.
- **Hints:**
  - **Hint 1:** If two rows were identical, would they count as two separate matches for one column?
  - **Hint 2:** Count the row keys first. Then build each column as a list and turn it into a key the same way.
  - **Hint 3:** `rowKey = row.join(',')`; `counts[rowKey] += 1`. For each column index, collect `grid[0][c], grid[1][c], ...`, join with `','`, and add the count stored for that key (or 0).
- **Starter code:**

  ```js
  function countMatchingRowColumnPairs(grid) {
    // TODO: count row keys in a Map, then look up the key of every column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Design a Two-Sum Stream

- **Difficulty:** Intermediate
- **Concepts:** a class around a `Map` of counts, complement lookup, the pair that needs the same value twice
- **Problem description:** Numbers arrive one at a time, and between arrivals someone asks: "do two of the stored numbers add up to this target?" Write a class `TwoSumStream` with `add(number)` (stores one more number) and `hasPairWithSum(target)` (returns `true` when two numbers stored at **different arrivals** add up to `target`). Rescanning every stored pair on each question is too slow when there are many numbers. Keep a `Map` from each distinct number to how many times it arrived, and check the complement of each distinct number.
- **Input:** `number` and `target` are whole numbers (negatives allowed).
- **Output:** `add` returns nothing; `hasPairWithSum` returns a boolean.
- **Constraints:** At most 10000 calls in total; the stream starts empty.
- **Example:**

  ```text
  stream = new TwoSumStream()
  stream.add(2); stream.add(5); stream.add(9)
  stream.hasPairWithSum(7)    Output: true     (2 + 5)
  stream.hasPairWithSum(10)   Output: false
  stream.add(5)
  stream.hasPairWithSum(10)   Output: true     (5 + 5, two arrivals)
  ```

- **Explanation:** Before the second `5` arrives, the target `10` would need the single `5` to be used twice, which is not allowed. After it arrives, the count of `5` is 2.
- **Hints:**
  - **Hint 1:** When does the complement of a number equal the number itself?
  - **Hint 2:** Loop over the distinct stored numbers. Their complement is `target - number`.
  - **Hint 3:** For each `[number, count]` in the map: if the complement equals `number`, the pair exists when `count > 1`; otherwise it exists when the map has the complement.
- **Starter code:**

  ```js
  class TwoSumStream {
    constructor() {
      // TODO: create the Map of counts
    }

    add(number) {
      // TODO: count one more arrival of this number
    }

    hasPairWithSum(target) {
      // TODO: check each distinct number's complement
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Repeated Segments

- **Difficulty:** Intermediate
- **Concepts:** two `Set`s (`seen` and `reported`), fixed-length segments, reporting each answer once
- **Problem description:** A lab reads a long text and wants every **segment** (a run of consecutive characters) of a given length that appears **at least twice**, with overlaps allowed. Write `repeatedSegments(text, length)` that returns each such segment **once**, in the order in which its **second** appearance is found while scanning left to right. A `Set` called `seen` answers "have I met this segment before?". A second `Set`, `reported`, stops a segment that appears three or more times from being listed again.
- **Input:** `text`, a string; `length`, a whole number.
- **Output:** An array of strings.
- **Constraints:** `0 <= text.length <= 100000`; `1 <= length <= 20`. A text shorter than `length` has no segments.
- **Example:**

  ```text
  Input:  repeatedSegments('abcabcab', 3)
  Output: ['abc', 'bca', 'cab']
  Input:  repeatedSegments('aaaaa', 2)
  Output: ['aa']
  Input:  repeatedSegments('abcd', 2)
  Output: []
  ```

- **Explanation:** In `abcabcab` the segment `abc` starts at 0 and again at 3, then `bca` at 1 and 4, then `cab` at 2 and 5. In `aaaaa` the segment `aa` starts at 0, 1, 2 and 3, but it is listed once.
- **Hints:**
  - **Hint 1:** What would go wrong if you added a segment to the answer every time you found it already seen?
  - **Hint 2:** The last start position is `text.length - length`. Use `text.slice(start, start + length)`.
  - **Hint 3:** For each segment: if `seen` has it and `reported` does not, push it and add it to `reported`. In every case add it to `seen`.
- **Starter code:**

  ```js
  function repeatedSegments(text, length) {
    // TODO: slide a start position along the text with a seen set and a reported set
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Rectangles From Corner Points

- **Difficulty:** Intermediate
- **Concepts:** complement lookup on two-dimensional keys, counting each shape once
- **Problem description:** A map has distinct points `[x, y]`. A **rectangle** here has sides parallel to the x and y axes, with all four corners in the list. Write `countRectangles(points)` that returns how many rectangles exist. Pick two points as **opposite corners**: their `x` values differ and their `y` values differ. The other two corners must then be `[x1, y2]` and `[x2, y1]`. Store each point as a string key such as `'3,4'` in a `Set` and look those two corners up. Each rectangle has two diagonals, so decide how to avoid counting it twice.
- **Input:** `points`, an array of `[x, y]` pairs of whole numbers, no point repeated.
- **Output:** A whole number.
- **Constraints:** `0 <= points.length <= 500`; coordinates may be negative.
- **Example:**

  ```text
  Input:  countRectangles([[1, 1], [1, 3], [3, 1], [3, 3]])
  Output: 1
  Input:  countRectangles([[0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1]])
  Output: 3
  Input:  countRectangles([[0, 0], [1, 1]])
  Output: 0
  ```

- **Explanation:** The second list is a grid of 3 columns and 2 rows of points. Choosing 2 of the 3 columns gives 3 rectangles. The third list has the opposite corners, but the other two corners are missing.
- **Hints:**
  - **Hint 1:** For the pair `[1, 1]` and `[3, 3]`, which two points would complete the rectangle?
  - **Hint 2:** Count over pairs `first < second` that differ in both coordinates. Count how many times each rectangle is found.
  - **Hint 3:** Build the key `x + ',' + y` for each point and fill a `Set`. For each pair of opposite corners, if both other keys are in the set, add 1 to `found`. Each rectangle is found once for each of its two diagonals, so return `found / 2`.
- **Starter code:**

  ```js
  function countRectangles(points) {
    // TODO: Set of 'x,y' keys; for each pair of opposite corners look up the other two
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Four Lists That Cancel Out

- **Difficulty:** Medium
- **Concepts:** meet in the middle, `Map` of sums with counts, complement of a sum
- **Problem description:** Four lists `a`, `b`, `c` and `d` each hold `n` whole numbers. Write `countCancelingTuples(a, b, c, d)` that returns how many choices of one position from each list, `(i, j, k, l)`, make `a[i] + b[j] + c[k] + d[l]` equal `0`. Four nested loops cost O(n⁴). Split the sum in two halves instead: every `a[i] + b[j]` goes into a `Map` that counts how often each sum occurs, and every `c[k] + d[l]` then needs a partner sum equal to its **negative**. Equal numbers at different positions count as different choices.
- **Input:** `a`, `b`, `c`, `d`: arrays of whole numbers, all with the same length `n`.
- **Output:** A whole number.
- **Constraints:** `0 <= n <= 200`. The answer fits in a normal JavaScript number.
- **Example:**

  ```text
  Input:  countCancelingTuples([1, 2], [-2, -1], [-1, 2], [0, 2])
  Output: 2
  Input:  countCancelingTuples([0], [0], [0], [0])
  Output: 1
  Input:  countCancelingTuples([1], [1], [1], [1])
  Output: 0
  ```

- **Explanation:** In the first example `1 + (-2) + (-1) + 2` and `2 + (-1) + (-1) + 0` both equal 0, and no other choice does. In the last example the only sum is 4.
- **Hints:**
  - **Hint 1:** If you already know `a[i] + b[j]`, which value must `c[k] + d[l]` have?
  - **Hint 2:** Two double loops are far cheaper than one quadruple loop: n² plus n² steps instead of n⁴.
  - **Hint 3:** Pass 1: for every pair of `a` and `b`, increase the count stored for their sum. Pass 2: for every pair of `c` and `d`, add the count stored for `0 - (c[k] + d[l])`, or 0 when it is absent.
- **Starter code:**

  ```js
  function countCancelingTuples(a, b, c, d) {
    // TODO: Map of a+b sums, then look up the negative of each c+d sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Two-Way Dictionary

- **Difficulty:** Medium
- **Concepts:** a class with a `Map` in each direction, keeping both in step, replacing an entry
- **Problem description:** A translation tool needs both "word to translation" and "translation to word" in O(1), and no two words may share one translation. Write a class `TwoWayDictionary` with `put(key, value)`, `getValue(key)`, `getKey(value)`, `removeKey(key)` and `size()`. `put` returns `false` and changes nothing when `value` already belongs to a **different** key. Otherwise it stores the pair, first releasing the old value of `key` if it had one, and returns `true`. `getValue` and `getKey` return `undefined` when absent. `removeKey` returns `true` if it removed a pair, `false` if the key was unknown. Searching one `Map` for a value would cost O(n), so keep two maps.
- **Input:** Keys and values are strings or numbers (a value may be `0` or `''`).
- **Output:** As described for each method.
- **Constraints:** At most 10000 calls.
- **Example:**

  ```text
  dict.put('cat', 'gato')       Output: true
  dict.put('bird', 'gato')      Output: false
  dict.put('cat', 'minino')     Output: true
  dict.getKey('gato')           Output: undefined
  dict.getValue('cat')          Output: 'minino'
  dict.removeKey('cat')         Output: true
  dict.size()                   Output: 0
  ```

- **Explanation:** `gato` belongs to `cat`, so `bird` cannot take it. Replacing `cat`'s value frees `gato`, so the reverse map must lose that entry.
- **Hints:**
  - **Hint 1:** Which two maps do you need, and what must always be true about them?
  - **Hint 2:** Check `has`, not truthiness, so that a stored `0` still counts.
  - **Hint 3:** In `put`: if the value map already has `value` under a key other than `key`, return `false`. If `key` is stored, delete its old value from the value map. Set both directions and return `true`.
- **Starter code:**

  ```js
  class TwoWayDictionary {
    constructor() {
      // TODO: one Map from key to value and one from value to key
    }

    put(key, value) {
      // TODO: refuse a value owned by another key; release the old value of key
    }

    getValue(key) {
      // TODO
    }

    getKey(value) {
      // TODO
    }

    removeKey(key) {
      // TODO: remove the pair from both maps
    }

    size() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Repeating Decimal Digits

- **Difficulty:** Medium
- **Concepts:** `Map` from state to position, cycle detection, long division
- **Problem description:** Dividing `1` by `3` gives `0.3333...` forever. Write `fractionToDecimal(numerator, denominator)` that returns the decimal text, with the digits that repeat forever wrapped in parentheses: `'0.(3)'`. Do long division by hand: the remainder after each digit decides all the digits that follow, so **the same remainder twice means the digits repeat from where it first appeared**. Keep a `Map` from each remainder to the position in the digit text where it first showed up. If the remainder reaches 0 the decimal ends with no parentheses, and a whole-number result has no decimal point.
- **Input:** `numerator` and `denominator`, whole numbers.
- **Output:** A string.
- **Constraints:** `0 <= numerator <= 1000000`; `1 <= denominator <= 10000`.
- **Example:**

  ```text
  Input:  fractionToDecimal(1, 6)
  Output: '0.1(6)'
  Input:  fractionToDecimal(22, 7)
  Output: '3.(142857)'
  Input:  fractionToDecimal(4, 2)
  Output: '2'
  Input:  fractionToDecimal(1, 8)
  Output: '0.125'
  ```

- **Explanation:** For `1 / 6` the remainder 1 gives the digit 1 (leaving remainder 4), and remainder 4 gives the digit 6 and leaves remainder 4 again. The remainder 4 first appeared before the digit `6`, so only the `6` repeats.
- **Hints:**
  - **Hint 1:** After a digit, which one number tells you everything that will happen next?
  - **Hint 2:** The whole part is `Math.floor(numerator / denominator)`. Each step multiplies the remainder by 10, takes the next digit by dividing, and keeps the new remainder.
  - **Hint 3:** Before each digit, if the remainder is in the map, put `(` at its stored position, `)` at the end and stop. Otherwise store the remainder with the current length of the digits, then produce the next digit. Stop when the remainder is 0.
- **Starter code:**

  ```js
  function fractionToDecimal(numerator, denominator) {
    // TODO: long division, with a Map from remainder to digit position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Versioned Settings Store

- **Difficulty:** Medium
- **Concepts:** a `Map` of lists per key, a halving search inside one key's history
- **Problem description:** An app keeps every change of every setting and must answer "what was this setting at time `t`?". Write a class `VersionedStore` with `set(key, value, time)` and `get(key, time)`. For one key, `set` is always called with **increasing** times. `get` returns the value of the latest change of that key whose time is **at most** `time`, or `null` when the key is unknown or all its changes came later. Scanning one big list of all changes costs O(total changes) per question. Group the changes in a `Map` from key to its own list, which is already sorted by time, and use a halving search on that list.
- **Input:** `key` is a string, `value` is a string, `time` is a whole number.
- **Output:** `set` returns nothing; `get` returns a string or `null`.
- **Constraints:** At most 100000 calls.
- **Example:**

  ```text
  store.set('theme', 'light', 1); store.set('theme', 'dark', 5); store.set('lang', 'en', 3)
  store.get('theme', 4)    Output: 'light'
  store.get('theme', 5)    Output: 'dark'
  store.get('theme', 0)    Output: null
  store.get('font', 9)     Output: null
  ```

- **Explanation:** At time 4 the latest `theme` change is the one at time 1. At time 0 nothing has been set yet. The key `font` was never set.
- **Hints:**
  - **Hint 1:** Why is the history of one key already sorted without any sorting step?
  - **Hint 2:** You want the **last** entry with `entry.time <= time`. Remember the best position and keep searching to the right.
  - **Hint 3:** `get`: look up the key's list (none means `null`). Set `low = 0`, `high = last`, `answer = -1`. While `low <= high`: take the middle; if its time is `<= time`, set `answer = middle` and `low = middle + 1`; else `high = middle - 1`. Return that entry's value, or `null` if `answer` is -1.
- **Starter code:**

  ```js
  class VersionedStore {
    constructor() {
      // TODO: a Map from key to a list of { time, value } records
    }

    set(key, value, time) {
      // TODO: append a record to the key's list
    }

    get(key, time) {
      // TODO: find the last record at or before time
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Duplicate Files by Content

- **Difficulty:** Medium
- **Concepts:** parsing text into group keys, `Map` from content to paths
- **Problem description:** A backup tool lists folders as text lines such as `'root/a 1.txt(abcd) 2.txt(efgh)'`: a folder path, then files separated by single spaces, each written as `name(content)`. Write `findDuplicateFiles(directoryLines)` that returns the groups of full paths (`folder + '/' + name`) whose files have **identical content**. Report only groups with two or more files. List the groups in the order their content first appears, and each group's paths in the order they appear. Comparing every file with every other file costs O(n²) content comparisons, so group the paths by content in a `Map`.
- **Input:** `directoryLines`, an array of strings in the format above.
- **Output:** An array of arrays of strings.
- **Constraints:** Folder paths, file names and contents contain no spaces or parentheses, and a content may be empty; every line has at least one file.
- **Example:**

  ```text
  Input:  findDuplicateFiles(['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root 4.txt(efgh)'])
  Output: [['root/a/1.txt', 'root/c/3.txt'], ['root/a/2.txt', 'root/4.txt']]
  Input:  findDuplicateFiles(['root/a 1.txt(x) 2.txt(y)'])
  Output: []
  ```

- **Explanation:** `abcd` appears in `root/a/1.txt` and `root/c/3.txt`, and `efgh` appears in two more files. In the second example no content repeats, so there is no group to report.
- **Hints:**
  - **Hint 1:** What is the one thing that two duplicate files have in common?
  - **Hint 2:** `line.split(' ')` gives the folder first, then the files. For `'1.txt(abcd)'`, `indexOf('(')` marks where the name ends and the content begins.
  - **Hint 3:** For each file: `name` is before the `(`, `content` is between the `(` and the last character. Append `folder + '/' + name` to the list stored for `content`. At the end keep only the lists with more than one path.
- **Starter code:**

  ```js
  function findDuplicateFiles(directoryLines) {
    // TODO: split each line, cut name and content, group paths by content
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Find Duplicate Subtrees

- **Difficulty:** Medium
- **Concepts:** serializing a subtree as its key, post-order, `Map` of counts, reporting once
- **Problem description:** Two subtrees are **identical** when they have the same shape and the same values in the same places. Write `findDuplicateSubtrees(root)` that returns **one node** for each group of identical subtrees that appears two or more times in the tree. Walk the tree in **post-order** (left, right, then the node itself) and report a group's node at the moment its shape is met for the **second** time. Comparing every pair of subtrees is slow. Instead write each subtree as a text key built from the keys of its children, and count the keys in a `Map`. Give a missing child its own marker such as `'#'`, so a node with only a left child and a node with only a right child get different keys.
- **Input:** `root`, a `TreeNode` (fields `value`, `left`, `right`) or `null`.
- **Output:** An array of nodes of the tree.
- **Constraints:** `0 <= nodes <= 5000`; values are whole numbers.
- **Example:**

  ```text
  Tree:     1
           / \
          2   3
         /   / \
        4   2   4
           /
          4
  Input:  findDuplicateSubtrees(root)
  Output: nodes with values [4, 2]
  Input:  findDuplicateSubtrees(null)
  Output: []
  ```

- **Explanation:** The single node `4` appears three times and the subtree `2` with a left child `4` appears twice. Post-order meets the second `4` first, then the second `2`. The third `4` is not reported again.
- **Hints:**
  - **Hint 1:** What text could describe a whole subtree so that equal subtrees give equal text?
  - **Hint 2:** The key of a node needs the key of its left child, its own value and the key of its right child, so compute children first.
  - **Hint 3:** `keyOf(node)`: a missing node is `'#'`. Otherwise `key = '(' + keyOf(left) + ' ' + value + ' ' + keyOf(right) + ')'`. Count it; if the count just became exactly 2, push the node. Return the key to the parent.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function findDuplicateSubtrees(root) {
    // TODO: post-order walk; a Map from subtree key to how many times it appeared
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Smallest Missing Positive

- **Difficulty:** Medium
- **Concepts:** a `Set` plus a bound on the answer, counting up from 1
- **Problem description:** Write `smallestMissingPositive(numbers)` that returns the smallest positive whole number (`1, 2, 3, ...`) that is **not** in the array. Zero, negative numbers and very large numbers are in the data but are never the answer. Checking `1`, then `2`, then `3` against the array with a scan each time is slow. Put the numbers in a `Set` and count upward. The loop is short for a reason you should be able to state: an array of `n` entries can hold at most `n` different positive numbers, so some number from `1` to `n + 1` is always missing.
- **Input:** `numbers`, an array of whole numbers (duplicates and negatives allowed).
- **Output:** A positive whole number.
- **Constraints:** `0 <= numbers.length <= 100000`; each number is between `-1000000000` and `1000000000`.
- **Example:**

  ```text
  Input:  smallestMissingPositive([3, 4, -1, 1])
  Output: 2
  Input:  smallestMissingPositive([1, 2, 0])
  Output: 3
  Input:  smallestMissingPositive([])
  Output: 1
  ```

- **Explanation:** In the first array `1` is present and `2` is not. In the second array `1` and `2` are present, so the answer is the next number. An empty array is missing `1`.
- **Hints:**
  - **Hint 1:** Which numbers could the answer never be, however large they are?
  - **Hint 2:** Start a candidate at 1 and move it up while it is in the set. Why does the loop end after at most `n + 1` candidates?
  - **Hint 3:** `present = Set of numbers`; `candidate = 1`; while `present` has `candidate`, add 1 to it; return `candidate`.
- **Starter code:**

  ```js
  function smallestMissingPositive(numbers) {
    // TODO: Set of the numbers, then count up from 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Prefix and Suffix Lookup

- **Difficulty:** Medium
- **Concepts:** precomputing every key so that queries are one lookup, compound string keys
- **Problem description:** A search box must find a word by its **start and its end** at once. Write a class `WordFilter` with a constructor `new WordFilter(words)` and a method `find(prefix, suffix)` that returns the **largest index** `i` such that `words[i]` starts with `prefix` and ends with `suffix`, or `-1` if there is none. An empty `prefix` or `suffix` matches every word. Scanning all the words on every query is slow when there are many queries. Do the work **once in the constructor**: for each word, store every combination of one of its prefixes and one of its suffixes (including the empty ones) as a key such as `'ap#le'`, with the word's index as the value. A later word overwrites an earlier one under the same key, which gives the largest index.
- **Input:** `words`, an array of lowercase words; `prefix` and `suffix`, lowercase strings (possibly empty).
- **Output:** `find` returns a whole number.
- **Constraints:** `1 <= words.length <= 5000`; each word has 1 to 7 letters; `#` never appears in a word, so it is a safe separator.
- **Example:**

  ```text
  filter = new WordFilter(['apple', 'ape', 'apply'])
  filter.find('ap', 'le')   Output: 0
  filter.find('ap', '')     Output: 2
  filter.find('', 'e')      Output: 1
  filter.find('b', '')      Output: -1
  ```

- **Explanation:** All three words start with `ap`, and the last one has index 2. Only `apple` ends with `le`. The words ending in `e` are `apple` and `ape`, and `ape` has the larger index.
- **Hints:**
  - **Hint 1:** If you listed every `(prefix, suffix)` pair a word could answer, what would a query become?
  - **Hint 2:** A word of length `L` has `L + 1` prefixes and `L + 1` suffixes, because the empty one counts.
  - **Hint 3:** Constructor: for each word index, for each prefix length `0..L` and suffix start `0..L`, set `indexOf.set(prefix + '#' + suffix, index)`. `find`: return the stored index or `-1`.
- **Starter code:**

  ```js
  class WordFilter {
    constructor(words) {
      // TODO: for each word store every prefix + '#' + suffix key with the word's index
    }

    find(prefix, suffix) {
      // TODO: one lookup
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Frequently Bought Together

- **Difficulty:** Medium
- **Concepts:** counting pair keys inside many baskets, de-duplicating inside a basket, ordering a report
- **Problem description:** A shop has a list of baskets, and each basket is an array of item names (a name may appear twice in one basket). Write `frequentPairs(baskets, minimumBaskets)` that finds the pairs of different items that were bought **together in at least `minimumBaskets` baskets**. A pair counts at most once per basket, however many copies of each item it holds. Return an array of `[firstItem, secondItem, count]` with `firstItem < secondItem` alphabetically, sorted by count from high to low, then by `firstItem`, then by `secondItem`. Instead of checking every possible pair of items against every basket, visit each basket once, make the pairs it contains, and count a key like `'bread|milk'` in a `Map`.
- **Input:** `baskets`, an array of arrays of lowercase strings; `minimumBaskets`, a whole number `>= 1`.
- **Output:** An array of `[string, string, number]`.
- **Constraints:** `0 <= baskets.length <= 10000`; each basket has at most 20 items; `|` never appears in a name.
- **Example:**

  ```text
  Input:  frequentPairs([['milk', 'bread', 'milk'], ['milk', 'bread', 'eggs'], ['milk', 'bread'], ['eggs', 'milk']], 2)
  Output: [['bread', 'milk', 3], ['eggs', 'milk', 2]]
  Input:  frequentPairs([['tea']], 1)
  Output: []
  ```

- **Explanation:** `bread` and `milk` share baskets 1, 2 and 3 (the double `milk` in basket 1 counts once). `eggs` and `milk` share baskets 2 and 4. `bread` and `eggs` share only basket 2.
- **Hints:**
  - **Hint 1:** What turns a basket with two copies of `milk` into a basket with one?
  - **Hint 2:** Sort the distinct items of a basket, so that every pair is written in one fixed order: `'bread|milk'`, never `'milk|bread'`.
  - **Hint 3:** For each basket: distinct items, sorted; for each `first < second` position add 1 to `counts` for `first + '|' + second`. At the end split each key, keep counts `>= minimumBaskets` and sort the rows.
- **Starter code:**

  ```js
  function frequentPairs(baskets, minimumBaskets) {
    // TODO: count 'first|second' keys per basket, then filter and sort the rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Most Points on One Line

- **Difficulty:** Medium
- **Concepts:** grouping by a reduced direction, greatest common divisor, one anchor at a time
- **Problem description:** Write `maxPointsOnLine(points)` that returns the largest number of the given points that lie on one straight line. Testing every triple is O(n³). Fix one **anchor** point. Every other point has a direction from the anchor, `(dx, dy)`, and the points on one line through the anchor share the same direction. Group the others by that direction in a `Map` of counts, and the biggest group plus the anchor is the best line through that anchor. Divisions such as `dy / dx` fail for vertical lines and lose accuracy, so reduce `(dx, dy)` by dividing both by their greatest common divisor, and make the signs consistent so `(1, 2)` and `(-1, -2)` are one key.
- **Input:** `points`, an array of distinct `[x, y]` pairs of whole numbers.
- **Output:** A whole number.
- **Constraints:** `0 <= points.length <= 300`; coordinates are between `-10000` and `10000`.
- **Example:**

  ```text
  Input:  maxPointsOnLine([[1, 1], [2, 2], [3, 3]])
  Output: 3
  Input:  maxPointsOnLine([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]])
  Output: 4
  Input:  maxPointsOnLine([[7, 7]])
  Output: 1
  ```

- **Explanation:** In the second list the points `[1, 4]`, `[2, 3]`, `[3, 2]` and `[4, 1]` all have `x + y = 5`, so they lie on one line. Three points `[1, 1]`, `[3, 2]`, `[5, 3]` form a shorter line.
- **Hints:**
  - **Hint 1:** Two points `p` and `q` are on a line through the anchor when the anchor-to-`p` direction and the anchor-to-`q` direction point the same way or the opposite way. How can you give both one label?
  - **Hint 2:** Divide `dx` and `dy` by `gcd(|dx|, |dy|)`. Then flip both signs when `dx < 0`, or when `dx` is 0 and `dy < 0`.
  - **Hint 3:** For each anchor: `counts` is empty; for each other point compute the reduced direction key `dx + ',' + dy` and count it; the best line through this anchor has `1 + max count` points. Keep the largest over all anchors. With fewer than 3 points return the number of points.
- **Starter code:**

  ```js
  function maxPointsOnLine(points) {
    // TODO: for each anchor, count the other points by reduced direction
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can find the inner loop that is really a search and say what the complement is.
- [ ] I can choose between a `Set` and a `Map` and say what the key and the value mean.
- [ ] I ask for the complement before I store the current item, and I can say why.
- [ ] I use `has` or `??` and never test a stored value for truthiness.
- [ ] I can build a canonical key for anagrams, fractions, shifted words and shapes.
- [ ] I can check a one-to-one mapping with two maps.
- [ ] I can count pairs with a `Map` of counts without listing them.
- [ ] I can find consecutive runs with a `Set` and run starts.
- [ ] I can cache a function by its inputs and build a key for several arguments.
- [ ] I can say when a hash does not apply and what to use instead.
- [ ] I can state time and extra space for a brute-force and a hash solution.

## Solutions and Explanations

### Solution 01: First Repeated Ticket Number

```js
const assert = require('node:assert/strict');

function firstRepeatedTicket(tickets) {
  const seen = new Set();
  for (const ticket of tickets) {
    if (seen.has(ticket)) {
      return ticket;
    }
    seen.add(ticket);
  }
  return null;
}

assert.equal(firstRepeatedTicket([4, 9, 2, 9, 4]), 9);
assert.equal(firstRepeatedTicket([1, 2, 3]), null);
assert.equal(firstRepeatedTicket([]), null);
assert.equal(firstRepeatedTicket([7, 7]), 7);
assert.equal(firstRepeatedTicket([0, 5, 0]), 0); // additional test: a repeated 0 is still found
console.log('Solution 01: all tests passed');
```

**Approach:** The `Set` is a notebook of the numbers seen so far. For each ticket we first ask whether it is already in the notebook. The first "yes" is the first repeat, so we return it at once. Otherwise we write the number down and move on. The question "was this number seen before?" costs about one step, so no inner loop is needed. The brute force compares each ticket with every earlier ticket, which is O(n²).

**Dry run:** `[4, 9, 2, 9, 4]`.

| Position | ticket | in `seen`? | `seen` after |
|---|---|---|---|
| 0 | 4 | no | {4} |
| 1 | 9 | no | {4, 9} |
| 2 | 2 | no | {4, 9, 2} |
| 3 | 9 | yes, return 9 | unchanged |

**Time complexity:** O(n) on average, where n is the number of tickets. Each ticket costs one `has` and at most one `add`.

**Space complexity:** O(n) auxiliary in the worst case (all tickets different). The input is not counted.

**Edge cases:** An empty list returns `null`. A repeated `0` is found because `has` is used instead of a truthiness test.

**Additional test:** `firstRepeatedTicket([0, 5, 0])` is `0` (also asserted above).

### Solution 02: Gift Card Pair Exists

```js
const assert = require('node:assert/strict');

function giftCardPairExists(prices, balance) {
  const seenPrices = new Set();
  for (const price of prices) {
    const partner = balance - price;
    if (seenPrices.has(partner)) {
      return true;
    }
    seenPrices.add(price);
  }
  return false;
}

assert.equal(giftCardPairExists([14, 3, 9, 6], 15), true);
assert.equal(giftCardPairExists([5], 10), false);
assert.equal(giftCardPairExists([5, 5], 10), true);
assert.equal(giftCardPairExists([], 4), false);
assert.equal(giftCardPairExists([0, 7], 7), true); // additional test: a free item pairs with a 7
console.log('Solution 02: all tests passed');
```

**Approach:** For the price `p` the only partner that works is `balance - p`, so the inner loop of the brute force is just a search for one named number. We keep the earlier prices in a `Set` and ask for that partner. The current price is added **after** the question, so a single `5` cannot be used twice for a balance of 10, but two separate 5s can: the first is stored before the second asks.

**Dry run:** `prices = [14, 3, 9, 6]`, `balance = 15`.

| Step | price | partner | `seenPrices` before | found? |
|---|---|---|---|---|
| 1 | 14 | 1 | {} | no |
| 2 | 3 | 12 | {14} | no |
| 3 | 9 | 6 | {14, 3} | no |
| 4 | 6 | 9 | {14, 3, 9} | yes, return `true` |

**Time complexity:** O(n) average, one `has` and one `add` per price. The brute force over all pairs is O(n²).

**Space complexity:** O(n) auxiliary for the set.

**Edge cases:** Empty and one-item lists return `false`. Zero is a valid price. Duplicate prices work because of the ask-then-store order.

**Additional test:** `giftCardPairExists([0, 7], 7)` is `true` (also asserted above).

### Solution 03: Positions of the Matching Pair

```js
const assert = require('node:assert/strict');

function positionsOfMatchingPair(numbers, target) {
  const positionOf = new Map(); // value -> position where it was seen
  for (let index = 0; index < numbers.length; index += 1) {
    const needed = target - numbers[index];
    if (positionOf.has(needed)) {
      return [positionOf.get(needed), index];
    }
    positionOf.set(numbers[index], index);
  }
  return null;
}

assert.deepEqual(positionsOfMatchingPair([2, 7, 11, 15], 9), [0, 1]);
assert.deepEqual(positionsOfMatchingPair([8, -3, 5, 1], 2), [1, 2]);
assert.equal(positionsOfMatchingPair([4], 8), null);
assert.equal(positionsOfMatchingPair([], 8), null);
assert.deepEqual(positionsOfMatchingPair([3, 3], 6), [0, 1]); // additional test: equal values at two positions
console.log('Solution 03: all tests passed');
```

**Approach:** A `Set` could say that a partner exists, but the answer needs positions, so the notebook is a `Map` from value to position. For each position we compute the complement `target - value`. If the map holds it, the stored position is the earlier partner and the current index is the later one. If not, we store the current value. Asking before storing means a value never pairs with itself.

**Dry run:** `numbers = [8, -3, 5, 1]`, `target = 2`.

| index | value | needed | map before | action |
|---|---|---|---|---|
| 0 | 8 | -6 | empty | store 8 → 0 |
| 1 | -3 | 5 | 8 → 0 | store -3 → 1 |
| 2 | 5 | -3 | 8 → 0, -3 → 1 | found at 1, return `[1, 2]` |

**Time complexity:** O(n) average. **Space complexity:** O(n) auxiliary for the map.

**Edge cases:** No pair returns `null`. Negative numbers work because the complement is plain subtraction. Two equal values work: the first is stored before the second asks.

**Additional test:** `positionsOfMatchingPair([3, 3], 6)` is `[0, 1]` (also asserted above).

### Solution 04: Previous Occurrence Gaps

```js
const assert = require('node:assert/strict');

function previousOccurrenceGaps(items) {
  const lastPosition = new Map(); // value -> most recent position
  const gaps = [];
  for (let index = 0; index < items.length; index += 1) {
    const value = items[index];
    if (lastPosition.has(value)) {
      gaps.push(index - lastPosition.get(value));
    } else {
      gaps.push(-1);
    }
    lastPosition.set(value, index); // always keep the newest position
  }
  return gaps;
}

assert.deepEqual(previousOccurrenceGaps([5, 1, 5, 5, 1]), [-1, -1, 2, 1, 3]);
assert.deepEqual(previousOccurrenceGaps(['a', 'b', 'c']), [-1, -1, -1]);
assert.deepEqual(previousOccurrenceGaps([]), []);
assert.deepEqual(previousOccurrenceGaps([0, 0, 0]), [-1, 1, 1]); // additional test: a stored position 0 is fine
console.log('Solution 04: all tests passed');
```

**Approach:** Only the **latest** earlier position of a value matters, so the map keeps one number per value and overwrites it every time the value appears. Before overwriting we read it to compute the gap. A value that is not in the map has never been seen, so its gap is `-1`. We test with `has`, because the stored position can be `0`.

**Dry run:** `[5, 1, 5, 5, 1]`.

| index | value | map before | gap | map after |
|---|---|---|---|---|
| 0 | 5 | empty | -1 | 5 → 0 |
| 1 | 1 | 5 → 0 | -1 | 5 → 0, 1 → 1 |
| 2 | 5 | 5 → 0, 1 → 1 | 2 | 5 → 2, 1 → 1 |
| 3 | 5 | 5 → 2, 1 → 1 | 1 | 5 → 3, 1 → 1 |
| 4 | 1 | 5 → 3, 1 → 1 | 3 | 5 → 3, 1 → 4 |

**Time complexity:** O(n) average, one lookup and one write per item.

**Space complexity:** O(d) auxiliary for the map, where d is the number of distinct values, plus the O(n) output.

**Edge cases:** Empty input gives `[]`. All-different input gives all `-1`. A value whose last position is `0` still counts because of `has`.

**Additional test:** `previousOccurrenceGaps([0, 0, 0])` is `[-1, 1, 1]` (also asserted above).

### Solution 05: Largest Value With Its Negative

```js
const assert = require('node:assert/strict');

function largestWithNegative(numbers) {
  const present = new Set(numbers);
  let best = 0;
  for (const number of numbers) {
    if (number > 0 && present.has(-number) && number > best) {
      best = number;
    }
  }
  return best;
}

assert.equal(largestWithNegative([3, -2, -3, 2, 7, 1]), 3);
assert.equal(largestWithNegative([1, 2, 3]), 0);
assert.equal(largestWithNegative([-5, 5, 5]), 5);
assert.equal(largestWithNegative([]), 0);
assert.equal(largestWithNegative([0, 0]), 0); // additional test: zero is not positive
console.log('Solution 05: all tests passed');
```

**Approach:** The partner of `x` is `-x`, which we can name exactly, so a `Set` answers "is `-x` present?" at once. The set is built **before** the scan, because `-x` may come later in the list. Among the positive numbers that pass the test we keep the largest. The brute force scans the whole list for `-x` for every `x`, which is O(n²).

**Dry run:** `[3, -2, -3, 2, 7, 1]`, set `{3, -2, -3, 2, 7, 1}`.

| number | positive? | `-number` in set? | best after |
|---|---|---|---|
| 3 | yes | `-3`: yes | 3 |
| -2 | no | skipped | 3 |
| -3 | no | skipped | 3 |
| 2 | yes | `-2`: yes, but 2 < 3 | 3 |
| 7 | yes | `-7`: no | 3 |
| 1 | yes | `-1`: no | 3 |

**Time complexity:** O(n) average. **Space complexity:** O(n) auxiliary for the set.

**Edge cases:** No match returns `0`. Zero is skipped because it is not positive, even though `-0` and `0` are the same key in a `Set`.

**Additional test:** `largestWithNegative([0, 0])` is `0` (also asserted above).

### Solution 06: Word Chain Referee

```js
const assert = require('node:assert/strict');

function refereeWordChain(words) {
  const used = new Set();
  for (let index = 0; index < words.length; index += 1) {
    const word = words[index];
    if (used.has(word)) {
      return index;
    }
    if (index > 0) {
      const previous = words[index - 1];
      if (previous[previous.length - 1] !== word[0]) {
        return index;
      }
    }
    used.add(word);
  }
  return -1;
}

assert.equal(refereeWordChain(['apple', 'egg', 'giraffe', 'egg']), 3);
assert.equal(refereeWordChain(['dog', 'cat']), 1);
assert.equal(refereeWordChain(['cat', 'tiger', 'rat']), -1);
assert.equal(refereeWordChain([]), -1);
assert.equal(refereeWordChain(['ant', 'tan', 'nat', 'tan']), 3); // additional test: chain fine, word reused
console.log('Solution 06: all tests passed');
```

**Approach:** Two facts decide whether a word is allowed. The chaining rule needs only the previous word, which we can read from the list. The "no repeats" rule needs memory of everything said so far, so we keep a `Set` of used words and ask it. The first problem found is returned immediately. A word that passes both checks is added to the set.

**Dry run:** `['ant', 'tan', 'nat', 'tan']`.

| index | word | in `used`? | last letter of previous vs first letter | result |
|---|---|---|---|---|
| 0 | ant | no | (first word) | add, used = {ant} |
| 1 | tan | no | `t` equals `t` | add |
| 2 | nat | no | `n` equals `n` | add |
| 3 | tan | yes | not checked | return 3 |

**Time complexity:** O(n) average for n words, if word length is treated as small. Hashing a word costs time proportional to its length, so more exactly O(total letters).

**Space complexity:** O(n) auxiliary for the set.

**Edge cases:** An empty list or a one-word list returns `-1`. A word that breaks both rules is reported once, at its position.

**Additional test:** `refereeWordChain(['ant', 'tan', 'nat', 'tan'])` is `3` (also asserted above).

### Solution 07: Group Numbers by Digit Sum

```js
const assert = require('node:assert/strict');

function digitSum(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    total += rest % 10;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function groupByDigitSum(numbers) {
  const groups = new Map();
  for (const number of numbers) {
    const key = digitSum(number);
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(number);
  }
  return groups;
}

assert.deepEqual([...groupByDigitSum([12, 21, 30, 7, 103])], [[3, [12, 21, 30]], [7, [7]], [4, [103]]]);
assert.deepEqual([...groupByDigitSum([])], []);
assert.deepEqual([...groupByDigitSum([0, 9, 90])], [[0, [0]], [9, [9, 90]]]);
assert.deepEqual([...groupByDigitSum([5, 5])], [[5, [5, 5]]]); // additional test: equal numbers share a group
console.log('Solution 07: all tests passed');
```

**Approach:** The digit sum is the canonical key: numbers that should be grouped get the same key. A `Map` from key to array does the grouping in one pass. The first time a key appears we create its empty array, and then every number is pushed into its array. The numbers are never compared with each other.

**Dry run:** `[12, 21, 30, 7, 103]`.

| number | key (digit sum) | groups after |
|---|---|---|
| 12 | 3 | 3 → [12] |
| 21 | 3 | 3 → [12, 21] |
| 30 | 3 | 3 → [12, 21, 30] |
| 7 | 7 | adds 7 → [7] |
| 103 | 4 | adds 4 → [103] |

**Time complexity:** O(n × d) average, where n is the number of numbers and d the digits of one number (at most 7 here), so effectively O(n).

**Space complexity:** O(n) for the groups (they hold every number).

**Edge cases:** Empty input gives an empty `Map`. The number `0` has digit sum `0`, and `has` handles the key `0` correctly.

**Additional test:** `groupByDigitSum([5, 5])` is `[[5, [5, 5]]]` as pairs (also asserted above).

### Solution 08: Word Shape Key

```js
const assert = require('node:assert/strict');

function wordShapeKey(word) {
  const numberOf = new Map(); // letter -> number given at its first appearance
  const parts = [];
  for (const letter of word) {
    if (!numberOf.has(letter)) {
      numberOf.set(letter, numberOf.size);
    }
    parts.push(numberOf.get(letter));
  }
  return parts.join(',');
}

assert.equal(wordShapeKey('egg'), '0,1,1');
assert.equal(wordShapeKey('add'), '0,1,1');
assert.equal(wordShapeKey('abab'), '0,1,0,1');
assert.equal(wordShapeKey(''), '');
assert.equal(wordShapeKey('zzz'), '0,0,0'); // additional test: a single repeated letter
console.log('Solution 08: all tests passed');
```

**Approach:** The shape of a word does not depend on which letters it uses, only on where they repeat. So we rename the letters: the first new letter becomes 0, the next new letter 1, and so on, and every repeat keeps its number. The map's `size` is the next unused number. Joining the numbers with commas gives a key that is equal exactly for words of the same shape. The commas keep `1,11` distinct from `11,1` in longer words.

**Dry run:** `'egg'`.

| letter | map has it? | number given | map after | parts |
|---|---|---|---|---|
| e | no | 0 (size was 0) | e → 0 | 0 |
| g | no | 1 (size was 1) | e → 0, g → 1 | 0, 1 |
| g | yes | 1 | unchanged | 0, 1, 1 |

**Time complexity:** O(k) average for a word of length k.

**Space complexity:** O(k) auxiliary for the map and the parts.

**Edge cases:** An empty word gives `''`. A word of one repeated letter gives all zeros.

**Additional test:** `wordShapeKey('zzz')` is `'0,0,0'` (also asserted above).

### Solution 09: Same Shape Words

```js
const assert = require('node:assert/strict');

function haveSameShapeWords(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const forward = new Map(); // letter of first -> letter of second
  const backward = new Map(); // letter of second -> letter of first
  for (let index = 0; index < first.length; index += 1) {
    const a = first[index];
    const b = second[index];
    if (forward.has(a) && forward.get(a) !== b) {
      return false;
    }
    if (backward.has(b) && backward.get(b) !== a) {
      return false;
    }
    forward.set(a, b);
    backward.set(b, a);
  }
  return true;
}

assert.equal(haveSameShapeWords('egg', 'add'), true);
assert.equal(haveSameShapeWords('foo', 'bar'), false);
assert.equal(haveSameShapeWords('ab', 'cc'), false);
assert.equal(haveSameShapeWords('', ''), true);
assert.equal(haveSameShapeWords('aa', 'a'), false); // additional test: different lengths
console.log('Solution 09: all tests passed');
```

**Approach:** The rule has two halves. "A letter always maps to the same letter" is guarded by the forward map. "No two letters share an image" is guarded by the backward map. If either map already holds the letter with a different partner, the shapes differ. Otherwise we record the pair in both maps and continue. Comparing the keys from Problem 8 is an alternative that gives the same answer.

**Dry run:** `'ab'` against `'cc'`.

| index | a | b | forward before | backward before | decision |
|---|---|---|---|---|---|
| 0 | a | c | empty | empty | record a → c and c → a |
| 1 | b | c | a → c | c → a | `backward.get('c')` is `a`, not `b`, so return `false` |

**Time complexity:** O(n) average, where n is the string length (one pass, two lookups per position).

**Space complexity:** O(s) auxiliary, where s is the number of distinct letters.

**Edge cases:** Two empty strings are the same shape. Different lengths return `false` before any map is built.

**Additional test:** `haveSameShapeWords('aa', 'a')` is `false` (also asserted above).

### Solution 10: Playlist Overlap Score

```js
const assert = require('node:assert/strict');

function playlistOverlapScore(first, second) {
  const firstSongs = new Set(first);
  const secondSongs = new Set(second);
  let shared = 0;
  for (const song of firstSongs) {
    if (secondSongs.has(song)) {
      shared += 1;
    }
  }
  const inEither = firstSongs.size + secondSongs.size - shared;
  if (inEither === 0) {
    return 0;
  }
  return shared / inEither;
}

assert.equal(playlistOverlapScore([1, 2, 3, 3], [2, 3, 4]), 0.5);
assert.equal(playlistOverlapScore([5, 5], [5]), 1);
assert.equal(playlistOverlapScore([], []), 0);
assert.equal(playlistOverlapScore([1], [2]), 0);
assert.equal(playlistOverlapScore([1, 2], [2, 3]), 1 / 3); // additional test: one shared out of three
console.log('Solution 10: all tests passed');
```

**Approach:** Turning each list into a `Set` removes repeats and gives instant membership tests. The shared songs are the ones from the first set that the second set has. A song counted in both sets would be counted twice in `size + size`, so subtracting `shared` gives the size of the union without building it. The empty-union case is checked first so that we never divide by zero.

**Dry run:** `[1, 2, 3, 3]` and `[2, 3, 4]`.

| Step | value |
|---|---|
| `firstSongs` | {1, 2, 3} |
| `secondSongs` | {2, 3, 4} |
| shared (2 and 3 are in both) | 2 |
| `inEither` = 3 + 3 - 2 | 4 |
| result = 2 / 4 | 0.5 |

**Time complexity:** O(n + m) average, for lists of n and m songs.

**Space complexity:** O(n + m) auxiliary for the two sets.

**Edge cases:** Both lists empty returns `0`. Identical lists return `1`. Repeats inside one list do not change the score.

**Additional test:** `playlistOverlapScore([1, 2], [2, 3])` is `1 / 3` (also asserted above).

### Solution 11: Fix the Self-Pairing Bug

```js
const assert = require('node:assert/strict');

function pairPositionsNoSelf(numbers, target) {
  const positionOf = new Map(); // value -> position
  for (let index = 0; index < numbers.length; index += 1) {
    const needed = target - numbers[index];
    if (positionOf.has(needed)) {
      return [positionOf.get(needed), index];
    }
    positionOf.set(numbers[index], index); // store only after asking
  }
  return null;
}

assert.equal(pairPositionsNoSelf([3, 4], 6), null);
assert.deepEqual(pairPositionsNoSelf([3, 3], 6), [0, 1]);
assert.deepEqual(pairPositionsNoSelf([1, 5, 9], 14), [1, 2]);
assert.equal(pairPositionsNoSelf([], 6), null);
assert.deepEqual(pairPositionsNoSelf([6, 0], 6), [0, 1]); // additional test: a zero is a normal partner
console.log('Solution 11: all tests passed');
```

**Approach:** The bug is the order of two lines. When `set` runs first, the current value is already in the map, so for `[3, 4]` and target 6 the question "is there a 3?" is answered by the very `3` we are looking at. Moving `set` after the check means only **earlier** entries can answer. Two separate 3s still work: the first is stored in an earlier pass.

**Dry run:** the fixed code on `[3, 3]`, target 6.

| index | value | needed | map before the question | found? | map after |
|---|---|---|---|---|---|
| 0 | 3 | 3 | empty | no | 3 → 0 |
| 1 | 3 | 3 | 3 → 0 | yes, return `[0, 1]` | unchanged |

**Time complexity:** O(n) average, one lookup and one write per entry.

**Space complexity:** O(n) auxiliary for the map.

**Edge cases:** A single entry or an empty list returns `null`. Zero is a valid value.

**Additional test:** `pairPositionsNoSelf([6, 0], 6)` is `[0, 1]` (also asserted above).

### Solution 12: Fix the Falsy Index

```js
const assert = require('node:assert/strict');

function shortestRepeatGap(items) {
  const lastPosition = new Map(); // item -> most recent position
  let shortest = -1;
  for (let index = 0; index < items.length; index += 1) {
    if (lastPosition.has(items[index])) {
      const gap = index - lastPosition.get(items[index]);
      if (shortest === -1 || gap < shortest) {
        shortest = gap;
      }
    }
    lastPosition.set(items[index], index);
  }
  return shortest;
}

assert.equal(shortestRepeatGap([7, 1, 7]), 2);
assert.equal(shortestRepeatGap([1, 2, 3, 1, 2]), 3);
assert.equal(shortestRepeatGap([]), -1);
assert.equal(shortestRepeatGap([4, 9, 4, 4]), 1);
assert.equal(shortestRepeatGap([5, 5]), 1); // additional test: the repeat of position 0 is found
console.log('Solution 12: all tests passed');
```

**Approach:** The bug is `if (previous)`. For the first item of the list the stored position is `0`, and `0` is falsy, so the test said "never seen". A stored index, count or flag is a real answer even when it is falsy, so ask the map with `has`. Everything else was correct: the map keeps only the newest position, which is exactly the closest earlier twin.

**Dry run:** `[7, 1, 7]`.

| index | item | `has(item)`? | gap | shortest | map after |
|---|---|---|---|---|---|
| 0 | 7 | no | | -1 | 7 → 0 |
| 1 | 1 | no | | -1 | 7 → 0, 1 → 1 |
| 2 | 7 | yes, stored 0 | 2 - 0 = 2 | 2 | 7 → 2, 1 → 1 |

**Time complexity:** O(n) average. **Space complexity:** O(d) auxiliary, where d is the number of distinct items.

**Edge cases:** No repeat or an empty list returns `-1`. Three equal items give gap 1 (the closest pair).

**Additional test:** `shortestRepeatGap([5, 5])` is `1` (also asserted above).

### Solution 13: Fix the Colliding Keys

```js
const assert = require('node:assert/strict');

function firstDoubleBooking(bookings) {
  const taken = new Set(); // keys of the slots already booked
  for (let index = 0; index < bookings.length; index += 1) {
    const [room, hour] = bookings[index];
    const key = room + ',' + hour; // the comma keeps the two parts apart
    if (taken.has(key)) {
      return index;
    }
    taken.add(key);
  }
  return -1;
}

assert.equal(firstDoubleBooking([[1, 11], [11, 1]]), -1);
assert.equal(firstDoubleBooking([[2, 9], [3, 9], [2, 9]]), 2);
assert.equal(firstDoubleBooking([]), -1);
assert.equal(firstDoubleBooking([[1, 11], [1, 11]]), 1);
assert.equal(firstDoubleBooking([[12, 3], [1, 23]]), -1); // additional test: '123' would have collided
console.log('Solution 13: all tests passed');
```

**Approach:** `String(room) + String(hour)` loses the boundary between the numbers. A separator that cannot occur inside a number (a comma) restores it, so equal keys now mean equal bookings. The rest is a plain seen set: return the position of the first key that is already in the set.

**Dry run:** `[[1, 11], [11, 1]]`.

| index | room, hour | old key | new key | in `taken`? |
|---|---|---|---|---|
| 0 | 1, 11 | `111` | `1,11` | no, add |
| 1 | 11, 1 | `111` (collides) | `11,1` | no, add |

**Time complexity:** O(n) average for n bookings; each key has a few characters.

**Space complexity:** O(n) auxiliary for the set of keys.

**Edge cases:** No bookings returns `-1`. A pair that repeats immediately is caught at position 1.

**Additional test:** `firstDoubleBooking([[12, 3], [1, 23]])` is `-1`; the old key made both `'123'` (also asserted above).

### Solution 14: Two Readings Exactly k Apart

```js
const assert = require('node:assert/strict');

function hasReadingsKApart(readings, k) {
  const seen = new Set();
  for (const reading of readings) {
    if (seen.has(reading + k) || seen.has(reading - k)) {
      return true;
    }
    seen.add(reading);
  }
  return false;
}

assert.equal(hasReadingsKApart([10, 3, 7], 4), true);
assert.equal(hasReadingsKApart([1, 5, 9], 3), false);
assert.equal(hasReadingsKApart([4, 4], 0), true);
assert.equal(hasReadingsKApart([4], 0), false);
assert.equal(hasReadingsKApart([-3, 2], 5), true); // additional test: negative readings
console.log('Solution 14: all tests passed');
```

**Approach:** An earlier reading `y` differs from `x` by exactly `k` when `y = x + k` or `y = x - k`, so two named numbers are the complements. We ask the set about both before adding `x`. For `k = 0` both partners equal `x`, so the question becomes "was an equal reading seen earlier?". Because `x` is added only afterwards, a lone `4` does not match itself.

**Dry run:** `[10, 3, 7]`, `k = 4`.

| reading | `reading + 4` | `reading - 4` | in `seen`? | `seen` after |
|---|---|---|---|---|
| 10 | 14 | 6 | no | {10} |
| 3 | 7 | -1 | no | {10, 3} |
| 7 | 11 | 3 | yes, return `true` | unchanged |

**Time complexity:** O(n) average, two lookups per reading.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty and one-item lists return `false`. `k = 0` needs a duplicate.

**Additional test:** `hasReadingsKApart([-3, 2], 5)` is `true` (also asserted above).

### Solution 15: Two Numbers That Multiply to a Target

```js
const assert = require('node:assert/strict');

function hasProductPair(numbers, target) {
  const seen = new Set();
  for (const x of numbers) {
    if (x === 0) {
      // 0 times anything is 0, so a zero pairs with any earlier number when target is 0
      if (target === 0 && seen.size > 0) {
        return true;
      }
    } else if (seen.has(target / x)) {
      return true;
    }
    seen.add(x);
  }
  return false;
}

assert.equal(hasProductPair([2, 5, 3, 7], 15), true);
assert.equal(hasProductPair([4, 6], 10), false);
assert.equal(hasProductPair([0, 4], 0), true);
assert.equal(hasProductPair([0], 0), false);
assert.equal(hasProductPair([-2, 4], -8), true); // additional test: a negative partner
assert.equal(hasProductPair([3, 0], 5), false);
console.log('Solution 15: all tests passed');
```

**Approach:** For a non-zero `x` the partner is `target / x`. If it is not a whole number (such as `7 / 2`), no entry can equal it, so the lookup fails on its own. Zero cannot be divided by, so it is handled apart: a zero gives product `0` with any other entry, which helps only when `target` is `0`. A non-zero `x` with target `0` looks for a zero through `0 / x`, and `-0` and `0` are the same key in a `Set`.

**Dry run:** `[0, 4]`, target 0.

| x | branch | question | answer | `seen` after |
|---|---|---|---|---|
| 0 | zero | target is 0 and `seen` not empty? | no (empty) | {0} |
| 4 | non-zero | `seen.has(0 / 4)`, which is `has(0)` | yes, return `true` | unchanged |

**Time complexity:** O(n) average. **Space complexity:** O(n) auxiliary.

**Edge cases:** A lone zero is `false`. Zero with a non-zero target never pairs.

**Additional test:** `hasProductPair([-2, 4], -8)` is `true` (also asserted above).

### Solution 16: In at Least Two of Three Lists

```js
const assert = require('node:assert/strict');

function inAtLeastTwoLists(first, second, third) {
  const listsHolding = new Map(); // value -> how many of the three lists hold it
  for (const list of [first, second, third]) {
    for (const value of new Set(list)) {
      listsHolding.set(value, (listsHolding.get(value) ?? 0) + 1);
    }
  }
  const result = [];
  for (const [value, count] of listsHolding) {
    if (count >= 2) {
      result.push(value);
    }
  }
  return result.sort((a, b) => a - b);
}

assert.deepEqual(inAtLeastTwoLists([1, 1, 3], [3, 4], [1, 5]), [1, 3]);
assert.deepEqual(inAtLeastTwoLists([1], [2], [3]), []);
assert.deepEqual(inAtLeastTwoLists([2, 2], [2], [2]), [2]);
assert.deepEqual(inAtLeastTwoLists([], [], []), []);
assert.deepEqual(inAtLeastTwoLists([7, 7, 7], [], []), []); // additional test: repeats in one list do not count
console.log('Solution 16: all tests passed');
```

**Approach:** The question is about **lists**, not about how often a number is written. Turning each list into a `Set` removes repeats inside the list, so each list adds at most 1 to a value's counter. After the three lists, the counter of a value is the number of lists holding it. We keep the values with a counter of 2 or more. A `Map` iterates in insertion order, so the sort makes the output order predictable.

**Dry run:** `[1, 1, 3]`, `[3, 4]`, `[1, 5]`.

| list | its Set | counters after |
|---|---|---|
| first | {1, 3} | 1 → 1, 3 → 1 |
| second | {3, 4} | 1 → 1, 3 → 2, 4 → 1 |
| third | {1, 5} | 1 → 2, 3 → 2, 4 → 1, 5 → 1 |

Values with a counter of at least 2 are 1 and 3, so the result is `[1, 3]`.

**Time complexity:** O(n + r log r), where n is the total length of the three lists and r the number of results (the sort).

**Space complexity:** O(n) auxiliary for the sets and the counter.

**Edge cases:** All lists empty gives `[]`. One list full of the same value gives `[]`.

**Additional test:** `inAtLeastTwoLists([7, 7, 7], [], [])` is `[]` (also asserted above).

### Solution 17: Map Each Position to Its Twin

```js
const assert = require('node:assert/strict');

function twinPositions(items) {
  const positionsOf = new Map(); // value -> every position that holds it
  for (let index = 0; index < items.length; index += 1) {
    if (!positionsOf.has(items[index])) {
      positionsOf.set(items[index], []);
    }
    positionsOf.get(items[index]).push(index);
  }

  const result = [];
  for (let index = 0; index < items.length; index += 1) {
    const twins = [];
    for (const position of positionsOf.get(items[index])) {
      if (position !== index) {
        twins.push(position);
      }
    }
    result.push(twins);
  }
  return result;
}

assert.deepEqual(twinPositions([5, 1, 5, 5]), [[2, 3], [], [0, 3], [0, 2]]);
assert.deepEqual(twinPositions(['a', 'b']), [[], []]);
assert.deepEqual(twinPositions([]), []);
assert.deepEqual(twinPositions([0, 0]), [[1], [0]]); // additional test: a value of 0 is an ordinary key
console.log('Solution 17: all tests passed');
```

**Approach:** Pass 1 is the grouping template with positions as the members: `5` maps to `[0, 2, 3]`. Pass 2 answers each position from that list by skipping the position itself. The brute force searches the whole array for every position, which is O(n²) even when the answer is small. Here the lists are built once.

**Dry run:** `[5, 1, 5, 5]`. After pass 1 the map is `5 → [0, 2, 3]`, `1 → [1]`.

| index | value | its list | without itself |
|---|---|---|---|
| 0 | 5 | [0, 2, 3] | [2, 3] |
| 1 | 1 | [1] | [] |
| 2 | 5 | [0, 2, 3] | [0, 3] |
| 3 | 5 | [0, 2, 3] | [0, 2] |

**Time complexity:** O(n + s), where s is the total size of the output. If all items are equal, s is about n², so the output itself is quadratic.

**Space complexity:** O(n) for the map, plus the output.

**Edge cases:** Empty input gives `[]`. Unique items give empty lists.

**Additional test:** `twinPositions([0, 0])` is `[[1], [0]]` (also asserted above).

### Solution 18: Group Equivalent Fractions

```js
const assert = require('node:assert/strict');

function greatestCommonDivisor(first, second) {
  let a = first;
  let b = second;
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function groupEquivalentFractions(fractions) {
  const groups = new Map(); // lowest-terms key -> original fractions
  for (const fraction of fractions) {
    const [numerator, denominator] = fraction;
    const divisor = greatestCommonDivisor(numerator, denominator);
    const key = numerator / divisor + ',' + denominator / divisor;
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(fraction);
  }
  return [...groups.values()];
}

assert.deepEqual(
  groupEquivalentFractions([[1, 2], [2, 4], [1, 3], [3, 6], [2, 6]]),
  [[[1, 2], [2, 4], [3, 6]], [[1, 3], [2, 6]]],
);
assert.deepEqual(groupEquivalentFractions([[5, 5], [1, 1]]), [[[5, 5], [1, 1]]]);
assert.deepEqual(groupEquivalentFractions([]), []);
assert.deepEqual(groupEquivalentFractions([[6, 4], [3, 2]]), [[[6, 4], [3, 2]]]); // additional test: top larger than bottom
console.log('Solution 18: all tests passed');
```

**Approach:** Dividing the top and bottom by their GCD gives the fraction in lowest terms, and two fractions are equal exactly when their lowest terms are equal, so the lowest-terms text is a perfect canonical key. After that the grouping template files each original pair under its key. No fraction is compared with another.

**Dry run:** `[[1, 2], [2, 4], [1, 3], [3, 6], [2, 6]]`.

| fraction | gcd | key | groups after |
|---|---|---|---|
| 1/2 | 1 | `1,2` | `1,2` → [1/2] |
| 2/4 | 2 | `1,2` | `1,2` → [1/2, 2/4] |
| 1/3 | 1 | `1,3` | adds `1,3` → [1/3] |
| 3/6 | 3 | `1,2` | `1,2` → [1/2, 2/4, 3/6] |
| 2/6 | 2 | `1,3` | `1,3` → [1/3, 2/6] |

**Time complexity:** O(n log m) average, where n is the number of fractions and m the largest number (a GCD loop takes about log m steps).

**Space complexity:** O(n) for the groups.

**Edge cases:** Empty input gives `[]`. A fraction already in lowest terms has gcd 1.

**Additional test:** `[[6, 4], [3, 2]]` forms one group (also asserted above).

### Solution 19: Trace the Lookups

```js
const assert = require('node:assert/strict');

function traceComplementSearch(numbers, target) {
  const positionOf = new Map(); // value -> position
  const lines = [];
  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    const needed = target - value;
    if (positionOf.has(needed)) {
      lines.push(value + ': need ' + needed + ', found at ' + positionOf.get(needed));
      return lines;
    }
    lines.push(value + ': need ' + needed + ', not found');
    positionOf.set(value, index);
  }
  return lines;
}

assert.deepEqual(traceComplementSearch([1, 6, 4, 5], 9), [
  '1: need 8, not found',
  '6: need 3, not found',
  '4: need 5, not found',
  '5: need 4, found at 2',
]);
assert.deepEqual(traceComplementSearch([1, 2], 10), ['1: need 9, not found', '2: need 8, not found']);
assert.deepEqual(traceComplementSearch([], 5), []);
assert.deepEqual(traceComplementSearch([3, 3], 6), ['3: need 3, not found', '3: need 3, found at 0']); // additional test: equal values
console.log('Solution 19: all tests passed');
```

**Approach:** The trace is the complement lookup with a note-taking line added at each decision. The order is the whole lesson: compute the partner, ask the map, record what happened, and only then store the value. The early `return` stops after the first "found" line, because the search is over.

**Dry run:** `[1, 6, 4, 5]`, target 9.

| index | value | needed | in map? | line added | map after |
|---|---|---|---|---|---|
| 0 | 1 | 8 | no | `1: need 8, not found` | 1 → 0 |
| 1 | 6 | 3 | no | `6: need 3, not found` | adds 6 → 1 |
| 2 | 4 | 5 | no | `4: need 5, not found` | adds 4 → 2 |
| 3 | 5 | 4 | yes, at 2 | `5: need 4, found at 2` | stop |

**Time complexity:** O(n) average. **Space complexity:** O(n) for the map and the lines.

**Edge cases:** Empty input gives `[]`. No pair gives one "not found" line per number.

**Additional test:** `traceComplementSearch([3, 3], 6)` finds the second 3's partner at position 0 (also asserted above).

### Solution 20: Wrap a Function in a Cache

```js
const assert = require('node:assert/strict');

function makeCountingCache(compute) {
  const answers = new Map(); // input -> answer
  let calls = 0;
  return {
    get(input) {
      if (!answers.has(input)) {
        calls += 1;
        answers.set(input, compute(input));
      }
      return answers.get(input);
    },
    computeCount() {
      return calls;
    },
  };
}

const squareCache = makeCountingCache((n) => n * n);
assert.equal(squareCache.get(0), 0);
assert.equal(squareCache.get(0), 0);
assert.equal(squareCache.get(5), 25);
assert.equal(squareCache.get(5), 25);
assert.equal(squareCache.computeCount(), 2);

const emptyCache = makeCountingCache(() => undefined); // additional test: undefined is a real answer
emptyCache.get('a');
emptyCache.get('a');
assert.equal(emptyCache.computeCount(), 1);
assert.equal(makeCountingCache((n) => n).computeCount(), 0);
console.log('Solution 20: all tests passed');
```

**Approach:** The `Map` and the counter live outside `get`, so they survive between calls (the function remembers them, which is called a closure). `get` first asks `has`. Only on a "no" does it call `compute`, count the call and store the answer. The `has` test matters: the answer for `0` is `0`, and an answer of `undefined` looks like a missing key, so testing the stored value would recompute forever.

**Dry run:** `get(0)`, `get(0)`, `get(5)`, `get(5)` with `n * n`.

| call | `has(input)`? | action | `calls` | map after |
|---|---|---|---|---|
| `get(0)` | no | compute 0, store | 1 | 0 → 0 |
| `get(0)` | yes | reuse | 1 | unchanged |
| `get(5)` | no | compute 25, store | 2 | 0 → 0, 5 → 25 |
| `get(5)` | yes | reuse | 2 | unchanged |

**Time complexity:** O(1) average per `get` beyond the cost of `compute` on a first request.

**Space complexity:** O(d) auxiliary, where d is the number of distinct inputs asked so far.

**Edge cases:** A new cache has `computeCount()` of `0`. Falsy answers are remembered.

**Additional test:** a function that returns `undefined` is called only once for the same input (also asserted above).

### Solution 21: Count Pairs With a Target Sum

The brute-force idea comes first: check every pair of positions.

```js
const assert = require('node:assert/strict');

function countSumPairs(numbers, target) {
  let pairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] + numbers[second] === target) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countSumPairs([1, 5, 5, 5, 9], 10), 4);
assert.equal(countSumPairs([2, 2, 2], 4), 3);
assert.equal(countSumPairs([1, 2, 3], 10), 0);
assert.equal(countSumPairs([], 4), 0);
assert.equal(countSumPairs([-1, 1, 0, 0], 0), 2); // additional test: negatives and zeros
console.log('Solution 21: all tests passed (brute force)');
```

**Approach:** The second loop starts at `first + 1`, so every pair of positions is looked at exactly once. Equal prices at different positions are different pairs, which is why `[2, 2, 2]` gives 3.

**Dry run:** `[2, 2, 2]`, target 4.

| first | second | sum | `pairs` after |
|---|---|---|---|
| 0 | 1 | 4 | 1 |
| 0 | 2 | 4 | 2 |
| 1 | 2 | 4 | 3 |

**Time complexity:** O(n²) for n numbers: n × (n - 1) / 2 sums.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers gives `0`.

**Additional test:** `countSumPairs([-1, 1, 0, 0], 0)` is `2`: `(-1, 1)` and `(0, 0)` (also asserted above).

#### Improved approach: a Map of counts

The inner loop only exists to count earlier values equal to `target - x`. A `Map` of counts answers that in one step.

```js
const assert = require('node:assert/strict');

function countSumPairs(numbers, target) {
  const countOf = new Map(); // value -> how many times seen so far
  let pairs = 0;
  for (const value of numbers) {
    pairs += countOf.get(target - value) ?? 0; // earlier partners, asked before recording
    countOf.set(value, (countOf.get(value) ?? 0) + 1);
  }
  return pairs;
}

assert.equal(countSumPairs([1, 5, 5, 5, 9], 10), 4);
assert.equal(countSumPairs([2, 2, 2], 4), 3);
assert.equal(countSumPairs([1, 2, 3], 10), 0);
assert.equal(countSumPairs([], 4), 0);
assert.equal(countSumPairs([-1, 1, 0, 0], 0), 2);
console.log('Solution 21: all tests passed (Map of counts)');
```

**Dry run of the improved approach:** `[1, 5, 5, 5, 9]`, target 10.

| value | partner | earlier copies of partner | `pairs` after | counts after |
|---|---|---|---|---|
| 1 | 9 | 0 | 0 | 1 → 1 |
| 5 | 5 | 0 | 0 | 1 → 1, 5 → 1 |
| 5 | 5 | 1 | 1 | 5 → 2 |
| 5 | 5 | 2 | 3 | 5 → 3 |
| 9 | 1 | 1 | 4 | 9 → 1 |

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(d) auxiliary, where d is the number of distinct values.

**Trade-offs:** For 100,000 numbers the brute force does about 5 billion sums, the map version about 100,000 lookups. The price is the memory of the map. For ten numbers the loops are just as good. Recording **after** asking is what stops an entry from pairing with itself.

### Solution 22: Split Into Two Known Words

The brute-force idea comes first: look each half up by scanning the dictionary.

```js
const assert = require('node:assert/strict');

function listHasWord(words, word) {
  for (const candidate of words) {
    if (candidate === word) {
      return true;
    }
  }
  return false;
}

function canSplitIntoTwoWords(text, dictionary) {
  for (let cut = 1; cut < text.length; cut += 1) {
    if (listHasWord(dictionary, text.slice(0, cut)) && listHasWord(dictionary, text.slice(cut))) {
      return true;
    }
  }
  return false;
}

assert.equal(canSplitIntoTwoWords('sunflower', ['sun', 'flower', 'moon']), true);
assert.equal(canSplitIntoTwoWords('moonmoon', ['moon']), true);
assert.equal(canSplitIntoTwoWords('sun', ['sun']), false);
assert.equal(canSplitIntoTwoWords('', ['a']), false);
assert.equal(canSplitIntoTwoWords('flowersun', ['sun', 'flower']), true); // additional test: either order
console.log('Solution 22: all tests passed (brute force)');
```

**Approach:** Every cut position from 1 to `length - 1` gives a non-empty left and right part. A cut works when both parts are words, and `listHasWord` finds a word by checking the whole dictionary one entry at a time.

**Dry run:** `'sunfun'`, dictionary `['fun', 'sun']`.

| cut | left | right | left in list? | right in list? |
|---|---|---|---|---|
| 1 | `s` | `unfun` | no (scans both words) | not asked |
| 2 | `su` | `nfun` | no | not asked |
| 3 | `sun` | `fun` | yes | yes, return `true` |

**Time complexity:** O(L × m) word comparisons, where L is the text length and m the number of dictionary words.

**Space complexity:** O(L) auxiliary for the slices.

**Edge cases:** Text of length 0 or 1 has no cut and returns `false`.

**Additional test:** `canSplitIntoTwoWords('flowersun', ['sun', 'flower'])` is `true` (also asserted above).

#### Improved approach: a Set of words

The scan inside `listHasWord` only searches for an exact word, so a `Set` can do it in one step.

```js
const assert = require('node:assert/strict');

function canSplitIntoTwoWords(text, dictionary) {
  const words = new Set(dictionary);
  for (let cut = 1; cut < text.length; cut += 1) {
    if (words.has(text.slice(0, cut)) && words.has(text.slice(cut))) {
      return true;
    }
  }
  return false;
}

assert.equal(canSplitIntoTwoWords('sunflower', ['sun', 'flower', 'moon']), true);
assert.equal(canSplitIntoTwoWords('moonmoon', ['moon']), true);
assert.equal(canSplitIntoTwoWords('sun', ['sun']), false);
assert.equal(canSplitIntoTwoWords('', ['a']), false);
assert.equal(canSplitIntoTwoWords('flowersun', ['sun', 'flower']), true);
console.log('Solution 22: all tests passed (Set)');
```

**Dry run of the improved approach:** `'sunrise'`, dictionary `['sun', 'set']`.

| cut | left | in set? | right | in set? |
|---|---|---|---|---|
| 1 | `s` | no | | not asked |
| 2 | `su` | no | | not asked |
| 3 | `sun` | yes | `rise` | no |
| 4 | `sunr` | no | | not asked |
| 5 | `sunri` | no | | not asked |
| 6 | `sunris` | no | | not asked |

No cut works, so the result is `false`.

**Time complexity of the improved approach:** O(m + L²) on average, where building the set costs O(m) (treating each word as short) and each of the L cuts builds two slices of up to L characters.

**Space complexity of the improved approach:** O(m) for the set, plus O(L) for the slices.

**Trade-offs:** The dictionary scan is replaced by a hash lookup, which matters when the dictionary is large and the text is short, the usual case. If the text were very long, the O(L²) slicing would dominate.

### Solution 23: Group Anagrams by Letter Counts

The brute-force idea comes first: compare every word with each group so far.

```js
const assert = require('node:assert/strict');

function sortedLetters(word) {
  return word.split('').sort().join('');
}

function groupAnagramsByCounts(words) {
  const groups = [];
  for (const word of words) {
    let placed = false;
    for (const group of groups) {
      if (sortedLetters(group[0]) === sortedLetters(word)) {
        group.push(word);
        placed = true;
        break;
      }
    }
    if (!placed) {
      groups.push([word]);
    }
  }
  return groups;
}

assert.deepEqual(
  groupAnagramsByCounts(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']),
  [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']],
);
assert.deepEqual(groupAnagramsByCounts(['a', 'b', 'a']), [['a', 'a'], ['b']]);
assert.deepEqual(groupAnagramsByCounts([]), []);
assert.deepEqual(groupAnagramsByCounts(['', '']), [['', '']]); // additional test: empty words are anagrams
console.log('Solution 23: all tests passed (brute force)');
```

**Approach:** Each new word is compared with the first word of every group until one matches (same sorted letters). If none matches, the word starts a new group. Every word may be compared with many groups.

**Dry run:** `['eat', 'tea', 'tan']`.

| word | groups compared | outcome | groups after |
|---|---|---|---|
| eat | none yet | new group | [eat] |
| tea | `eat`: `aet` equals `aet` | joins | [eat, tea] |
| tan | `eat`: `ant` differs from `aet` | new group | [eat, tea], [tan] |

**Time complexity:** O(n × g × k log k), where n is the number of words, g the number of groups (up to n) and k the word length.

**Space complexity:** O(n × k) for the groups.

**Edge cases:** Empty input gives `[]`. Empty words share the key `''`.

**Additional test:** `groupAnagramsByCounts(['', ''])` is `[['', '']]` (also asserted above).

#### Improved approach: letter counts as the key

A key computed from one word alone removes every comparison between words.

```js
const assert = require('node:assert/strict');

function letterCountKey(word) {
  const counts = new Array(26).fill(0);
  for (const letter of word) {
    counts[letter.charCodeAt(0) - 97] += 1; // 97 is the code of 'a'
  }
  return counts.join(',');
}

function groupAnagramsByCounts(words) {
  const groups = new Map(); // letter-count key -> words
  for (const word of words) {
    const key = letterCountKey(word);
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

assert.deepEqual(
  groupAnagramsByCounts(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']),
  [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']],
);
assert.deepEqual(groupAnagramsByCounts(['a', 'b', 'a']), [['a', 'a'], ['b']]);
assert.deepEqual(groupAnagramsByCounts([]), []);
assert.deepEqual(groupAnagramsByCounts(['', '']), [['', '']]);
console.log('Solution 23: all tests passed (letter counts)');
```

**Dry run of the improved approach:** `['eat', 'tea', 'tan']`. Keys are shown as the non-zero counts; the real key lists all 26.

| word | key (non-zero counts) | key seen before? | groups after |
|---|---|---|---|
| eat | a1 e1 t1 | no | a1e1t1 → [eat] |
| tea | a1 e1 t1 | yes | a1e1t1 → [eat, tea] |
| tan | a1 n1 t1 | no | adds a1n1t1 → [tan] |

**Time complexity of the improved approach:** O(n × (k + 26)) average. **Space complexity of the improved approach:** O(n × k) for the groups plus one key per group.

**Trade-offs:** Counting needs one pass over the letters (O(k)) while sorting needs O(k log k), so counting wins for long words. For short words such as `eat` the 26-number key is longer than the sorted word and sorting is just as good, so choose by the word length.

### Solution 24: Group Shifted Words

The brute-force idea comes first: test each word against a representative of every group.

```js
const assert = require('node:assert/strict');

function isShiftOf(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const shift = (second.charCodeAt(0) - first.charCodeAt(0) + 26) % 26;
  for (let index = 1; index < first.length; index += 1) {
    if ((second.charCodeAt(index) - first.charCodeAt(index) + 26) % 26 !== shift) {
      return false;
    }
  }
  return true;
}

function groupShiftedWords(words) {
  const groups = [];
  for (const word of words) {
    let placed = false;
    for (const group of groups) {
      if (isShiftOf(group[0], word)) {
        group.push(word);
        placed = true;
        break;
      }
    }
    if (!placed) {
      groups.push([word]);
    }
  }
  return groups;
}

assert.deepEqual(
  groupShiftedWords(['abc', 'bcd', 'acef', 'xyz', 'az', 'ba', 'a', 'z']),
  [['abc', 'bcd', 'xyz'], ['acef'], ['az', 'ba'], ['a', 'z']],
);
assert.deepEqual(groupShiftedWords([]), []);
assert.deepEqual(groupShiftedWords(['ab', 'abc']), [['ab'], ['abc']]); // additional test: lengths differ
console.log('Solution 24: all tests passed (brute force)');
```

**Approach:** Two words of the same length are shifts when every letter moves by the same amount, taken modulo 26. `isShiftOf` finds the first letter's shift and checks that every other position has the same shift. Each new word is tried against the first word of every group.

**Dry run:** `['abc', 'bcd', 'xyz']`.

| word | compared with | shift of first letters | all positions agree? | outcome |
|---|---|---|---|---|
| abc | no groups | | | new group |
| bcd | `abc` | 1 | yes (1, 1, 1) | joins |
| xyz | `abc` | 23 | yes (23, 23, 23) | joins |

**Time complexity:** O(n × g × k) for n words, g groups and word length k.

**Space complexity:** O(n × k) for the groups.

**Edge cases:** Different lengths are never shifts. One-letter words always match each other.

**Additional test:** `groupShiftedWords(['ab', 'abc'])` keeps two groups (also asserted above).

#### Improved approach: the gaps as a key

The gaps between neighbouring letters do not change when the whole word is shifted, so they are a canonical key.

```js
const assert = require('node:assert/strict');

function gapKey(word) {
  const gaps = [];
  for (let index = 1; index < word.length; index += 1) {
    gaps.push((word.charCodeAt(index) - word.charCodeAt(index - 1) + 26) % 26);
  }
  return gaps.join(',');
}

function groupShiftedWords(words) {
  const groups = new Map(); // gap key -> words
  for (const word of words) {
    const key = gapKey(word);
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

assert.deepEqual(
  groupShiftedWords(['abc', 'bcd', 'acef', 'xyz', 'az', 'ba', 'a', 'z']),
  [['abc', 'bcd', 'xyz'], ['acef'], ['az', 'ba'], ['a', 'z']],
);
assert.deepEqual(groupShiftedWords([]), []);
assert.deepEqual(groupShiftedWords(['ab', 'abc']), [['ab'], ['abc']]);
console.log('Solution 24: all tests passed (gap key)');
```

**Dry run of the improved approach:** `['abc', 'az', 'ba', 'a']`.

| word | gaps | key | groups after |
|---|---|---|---|
| abc | 1, 1 | `1,1` | `1,1` → [abc] |
| az | 25 | `25` | adds `25` → [az] |
| ba | (0 - 1 + 26) % 26 = 25 | `25` | `25` → [az, ba] |
| a | none | (empty text) | adds the empty key → [a] |

**Time complexity of the improved approach:** O(n × k) average. **Space complexity of the improved approach:** O(n × k).

**Trade-offs:** The brute force compares each word with each group, so its cost grows with the number of groups. The key costs one pass over the word. Words of different lengths get keys of different lengths, so they never collide.

### Solution 25: Minimum Index Sum of Two Lists

The brute-force idea comes first: match every item of one list against every item of the other.

```js
const assert = require('node:assert/strict');

function minimumIndexSum(first, second) {
  let bestSum = Infinity;
  let result = [];
  for (let i = 0; i < first.length; i += 1) {
    for (let j = 0; j < second.length; j += 1) {
      if (first[i] === second[j]) {
        const sum = i + j;
        if (sum < bestSum) {
          bestSum = sum;
          result = [first[i]];
        } else if (sum === bestSum) {
          result.push(first[i]);
        }
      }
    }
  }
  return result;
}

assert.deepEqual(minimumIndexSum(['shogun', 'tapioca', 'burger'], ['burger', 'shogun', 'tapioca']), ['shogun']);
assert.deepEqual(minimumIndexSum(['a', 'b', 'c'], ['c', 'b', 'a']), ['a', 'b', 'c']);
assert.deepEqual(minimumIndexSum(['x'], ['y']), []);
assert.deepEqual(minimumIndexSum([], ['a']), []);
assert.deepEqual(minimumIndexSum(['k'], ['k']), ['k']); // additional test: shared at position 0 in both
console.log('Solution 25: all tests passed (brute force)');
```

**Approach:** Whenever two items are equal, their position sum is a candidate. A smaller sum than the best so far replaces the result list. An equal sum adds the item. Because the outer loop walks the first list, ties come out in the order of the first list.

**Dry run:** `['a', 'b', 'c']` and `['c', 'b', 'a']`.

| i | item | matching j | sum | `bestSum` | result |
|---|---|---|---|---|---|
| 0 | a | 2 | 2 | 2 | [a] |
| 1 | b | 1 | 2 | 2 | [a, b] |
| 2 | c | 0 | 2 | 2 | [a, b, c] |

**Time complexity:** O(n × m) comparisons for lists of n and m items.

**Space complexity:** O(r) auxiliary for the result list.

**Edge cases:** An empty list or no shared item gives `[]`.

**Additional test:** `minimumIndexSum(['k'], ['k'])` is `['k']` with sum 0 (also asserted above).

#### Improved approach: an index Map of the second list

The inner loop only searches the second list for one named item, so remember where each item of the second list sits.

```js
const assert = require('node:assert/strict');

function minimumIndexSum(first, second) {
  const positionInSecond = new Map(); // item -> position in the second list
  for (let j = 0; j < second.length; j += 1) {
    positionInSecond.set(second[j], j);
  }

  let bestSum = Infinity;
  let result = [];
  for (let i = 0; i < first.length; i += 1) {
    if (positionInSecond.has(first[i])) {
      const sum = i + positionInSecond.get(first[i]);
      if (sum < bestSum) {
        bestSum = sum;
        result = [first[i]];
      } else if (sum === bestSum) {
        result.push(first[i]);
      }
    }
  }
  return result;
}

assert.deepEqual(minimumIndexSum(['shogun', 'tapioca', 'burger'], ['burger', 'shogun', 'tapioca']), ['shogun']);
assert.deepEqual(minimumIndexSum(['a', 'b', 'c'], ['c', 'b', 'a']), ['a', 'b', 'c']);
assert.deepEqual(minimumIndexSum(['x'], ['y']), []);
assert.deepEqual(minimumIndexSum([], ['a']), []);
assert.deepEqual(minimumIndexSum(['k'], ['k']), ['k']);
console.log('Solution 25: all tests passed (index Map)');
```

**Dry run of the improved approach:** `['shogun', 'tapioca', 'burger']` and `['burger', 'shogun', 'tapioca']`. The map is `burger → 0, shogun → 1, tapioca → 2`.

| i | item | in map? | sum | `bestSum` | result |
|---|---|---|---|---|---|
| 0 | shogun | yes, at 1 | 1 | 1 | [shogun] |
| 1 | tapioca | yes, at 2 | 3 | 1 | [shogun] |
| 2 | burger | yes, at 0 | 2 | 1 | [shogun] |

**Time complexity of the improved approach:** O(n + m) average. **Space complexity of the improved approach:** O(m) for the map.

**Trade-offs:** The map costs memory proportional to the second list and saves a scan for every item of the first. Both versions rely on every item being unique inside its own list: with repeats, the map would remember only the last position.

### Solution 26: Odd One Out by Toggling

The brute-force idea comes first: count every number by scanning the whole list.

```js
const assert = require('node:assert/strict');

function oddOneOut(numbers) {
  for (const candidate of numbers) {
    let occurrences = 0;
    for (const other of numbers) {
      if (other === candidate) {
        occurrences += 1;
      }
    }
    if (occurrences % 2 === 1) {
      return candidate;
    }
  }
  return null;
}

assert.equal(oddOneOut([4, 1, 2, 1, 2]), 4);
assert.equal(oddOneOut([7]), 7);
assert.equal(oddOneOut([5, 5, 9, 9, 9]), 9);
assert.equal(oddOneOut([2, 0, 2]), 0); // additional test: the odd one is 0
assert.equal(oddOneOut([3, 3, 3]), 3);
console.log('Solution 26: all tests passed (brute force)');
```

**Approach:** For each candidate we count its occurrences with an inner loop. The first candidate whose count is odd is the answer. The inner loop is a search over the whole list for every item.

**Dry run:** `[5, 5, 9, 9, 9]`.

| candidate | occurrences found by the inner loop | odd? |
|---|---|---|
| 5 | 2 | no |
| 5 | 2 | no |
| 9 | 3 | yes, return 9 |

**Time complexity:** O(n²) for n numbers. **Space complexity:** O(1) auxiliary.

**Edge cases:** A single number is its own answer. If no number had an odd count (not allowed here) the function returns `null`.

**Additional test:** `oddOneOut([2, 0, 2])` is `0` (also asserted above).

#### Improved approach: a toggling Set

The set holds exactly the numbers seen an odd number of times so far.

```js
const assert = require('node:assert/strict');

function oddOneOut(numbers) {
  const oddSoFar = new Set(); // numbers seen an odd number of times so far
  for (const number of numbers) {
    if (oddSoFar.has(number)) {
      oddSoFar.delete(number); // the second, fourth, ... sighting cancels the first
    } else {
      oddSoFar.add(number);
    }
  }
  return [...oddSoFar][0];
}

assert.equal(oddOneOut([4, 1, 2, 1, 2]), 4);
assert.equal(oddOneOut([7]), 7);
assert.equal(oddOneOut([5, 5, 9, 9, 9]), 9);
assert.equal(oddOneOut([2, 0, 2]), 0);
assert.equal(oddOneOut([3, 3, 3]), 3);
console.log('Solution 26: all tests passed (toggling Set)');
```

**Dry run of the improved approach:** `[4, 1, 2, 1, 2]`.

| number | in set? | action | set after |
|---|---|---|---|
| 4 | no | add | {4} |
| 1 | no | add | {4, 1} |
| 2 | no | add | {4, 1, 2} |
| 1 | yes | delete | {4, 2} |
| 2 | yes | delete | {4} |

The set holds only `4`, which is the answer.

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(d) auxiliary in the worst case, where d is the number of distinct values.

**Trade-offs:** The set stores only "odd or even" per number, while a `Map` of counts would store the whole count. Memory is still O(n) in the worst case. A bit trick with the XOR operator solves this in O(1) space, but it works only for this exact problem, whereas toggling also tells you **which** numbers are odd when several are.

### Solution 27: Count Equal Domino Pairs

The brute-force idea comes first: compare every pair of dominoes.

```js
const assert = require('node:assert/strict');

function areEqualDominoes(first, second) {
  const sameWay = first[0] === second[0] && first[1] === second[1];
  const turnedAround = first[0] === second[1] && first[1] === second[0];
  return sameWay || turnedAround;
}

function countEqualDominoPairs(dominoes) {
  let pairs = 0;
  for (let first = 0; first < dominoes.length; first += 1) {
    for (let second = first + 1; second < dominoes.length; second += 1) {
      if (areEqualDominoes(dominoes[first], dominoes[second])) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countEqualDominoPairs([[1, 2], [2, 1], [3, 4], [5, 6]]), 1);
assert.equal(countEqualDominoPairs([[1, 2], [1, 2], [1, 1], [1, 2], [2, 2]]), 3);
assert.equal(countEqualDominoPairs([]), 0);
assert.equal(countEqualDominoPairs([[1, 1], [1, 1], [1, 1]]), 3); // additional test: doubles
console.log('Solution 27: all tests passed (brute force)');
```

**Approach:** Two dominoes are equal when they match as they are or when one is turned around. We test every pair of positions once.

**Dry run:** `[[1, 2], [2, 1], [3, 4]]`.

| first | second | same way? | turned around? | `pairs` after |
|---|---|---|---|---|
| 0 | 1 | no | yes (`1 = 1` and `2 = 2`) | 1 |
| 0 | 2 | no | no | 1 |
| 1 | 2 | no | no | 1 |

**Time complexity:** O(n²) for n dominoes. **Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two dominoes gives 0.

**Additional test:** three `[1, 1]` dominoes give 3 pairs (also asserted above).

#### Improved approach: an order-free key and pair counting

Putting the smaller number first gives a key that ignores the turn.

```js
const assert = require('node:assert/strict');

function countEqualDominoPairs(dominoes) {
  const countOf = new Map(); // key -> dominoes seen so far with that key
  let pairs = 0;
  for (const [a, b] of dominoes) {
    const key = Math.min(a, b) * 10 + Math.max(a, b); // digits are 1 to 9, so keys never collide
    pairs += countOf.get(key) ?? 0;
    countOf.set(key, (countOf.get(key) ?? 0) + 1);
  }
  return pairs;
}

assert.equal(countEqualDominoPairs([[1, 2], [2, 1], [3, 4], [5, 6]]), 1);
assert.equal(countEqualDominoPairs([[1, 2], [1, 2], [1, 1], [1, 2], [2, 2]]), 3);
assert.equal(countEqualDominoPairs([]), 0);
assert.equal(countEqualDominoPairs([[1, 1], [1, 1], [1, 1]]), 3);
console.log('Solution 27: all tests passed (order-free key)');
```

**Dry run of the improved approach:** `[[1, 2], [1, 2], [1, 1], [1, 2], [2, 2]]`.

| domino | key | earlier with this key | `pairs` after | counts after |
|---|---|---|---|---|
| [1, 2] | 12 | 0 | 0 | 12 → 1 |
| [1, 2] | 12 | 1 | 1 | 12 → 2 |
| [1, 1] | 11 | 0 | 1 | adds 11 → 1 |
| [1, 2] | 12 | 2 | 3 | 12 → 3 |
| [2, 2] | 22 | 0 | 3 | adds 22 → 1 |

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(k) auxiliary, where k is the number of different dominoes (at most 45).

**Trade-offs:** The key `smaller * 10 + larger` works only because every digit is a single character. For larger numbers use a text key such as `smaller + ',' + larger`. The brute force needs no key but checks every pair.

### Solution 28: Build the Substitution Table

The brute-force idea comes first: collect all letter pairs and compare every two of them.

```js
const assert = require('node:assert/strict');

function buildSubstitutionTable(messages) {
  const letterPairs = []; // every [plain letter, coded letter] seen, in order
  for (const [plain, coded] of messages) {
    if (plain.length !== coded.length) {
      return null;
    }
    for (let index = 0; index < plain.length; index += 1) {
      letterPairs.push([plain[index], coded[index]]);
    }
  }

  for (let first = 0; first < letterPairs.length; first += 1) {
    for (let second = first + 1; second < letterPairs.length; second += 1) {
      const [plainA, codedA] = letterPairs[first];
      const [plainB, codedB] = letterPairs[second];
      // equal plain letters must have equal coded letters, and the other way round
      if ((plainA === plainB) !== (codedA === codedB)) {
        return null;
      }
    }
  }

  const table = new Map();
  for (const [plainLetter, codedLetter] of letterPairs) {
    table.set(plainLetter, codedLetter);
  }
  return table;
}

assert.deepEqual([...buildSubstitutionTable([['ab', 'xy'], ['ba', 'yx']])], [['a', 'x'], ['b', 'y']]);
assert.equal(buildSubstitutionTable([['ab', 'xy'], ['aa', 'xz']]), null);
assert.equal(buildSubstitutionTable([['ab', 'xy'], ['cb', 'xy']]), null);
assert.equal(buildSubstitutionTable([]).size, 0);
assert.equal(buildSubstitutionTable([['abc', 'xy']]), null); // additional test: lengths differ
console.log('Solution 28: all tests passed (brute force)');
```

**Approach:** Any two letter pairs must agree: the same plain letter means the same coded letter, and the same coded letter means the same plain letter. If the two "same" answers differ for some two pairs, the code is invalid. When every pair of pairs agrees, the table is simply the letter pairs written into a `Map`.

**Dry run:** `[['ab', 'xy'], ['aa', 'xz']]`. The letter pairs are `a-x`, `b-y`, `a-x`, `a-z`.

| first | second | same plain? | same coded? | result |
|---|---|---|---|---|
| a-x | b-y | no | no | agree |
| a-x | a-x | yes | yes | agree |
| a-x | a-z | yes | no | disagree, return `null` |

**Time complexity:** O(L²) for L letters in total. **Space complexity:** O(L) auxiliary for the list of letter pairs.

**Edge cases:** No messages gives an empty `Map`. A length mismatch returns `null` at once.

**Additional test:** `[['abc', 'xy']]` is `null` (also asserted above).

#### Improved approach: two Maps shared by all messages

```js
const assert = require('node:assert/strict');

function buildSubstitutionTable(messages) {
  const forward = new Map(); // plain letter -> coded letter
  const backward = new Map(); // coded letter -> plain letter
  for (const [plain, coded] of messages) {
    if (plain.length !== coded.length) {
      return null;
    }
    for (let index = 0; index < plain.length; index += 1) {
      const plainLetter = plain[index];
      const codedLetter = coded[index];
      if (forward.has(plainLetter) && forward.get(plainLetter) !== codedLetter) {
        return null;
      }
      if (backward.has(codedLetter) && backward.get(codedLetter) !== plainLetter) {
        return null;
      }
      forward.set(plainLetter, codedLetter);
      backward.set(codedLetter, plainLetter);
    }
  }
  return forward;
}

assert.deepEqual([...buildSubstitutionTable([['ab', 'xy'], ['ba', 'yx']])], [['a', 'x'], ['b', 'y']]);
assert.equal(buildSubstitutionTable([['ab', 'xy'], ['aa', 'xz']]), null);
assert.equal(buildSubstitutionTable([['ab', 'xy'], ['cb', 'xy']]), null);
assert.equal(buildSubstitutionTable([]).size, 0);
assert.equal(buildSubstitutionTable([['abc', 'xy']]), null);
console.log('Solution 28: all tests passed (two Maps)');
```

**Dry run of the improved approach:** `[['ab', 'xy'], ['cb', 'xy']]`.

| pair | letters | `forward` check | `backward` check | maps after |
|---|---|---|---|---|
| 1 | a, x | empty | empty | a → x; x → a |
| 1 | b, y | empty | empty | adds b → y; y → b |
| 2 | c, x | no `c` yet | `x` already belongs to `a`, not `c`: return `null` | unchanged |

**Time complexity of the improved approach:** O(L) average for L letters. **Space complexity of the improved approach:** O(s), where s is the number of distinct letters.

**Trade-offs:** The brute force compares letter pairs with each other. Two maps remember each letter's partner and answer the same question in one lookup. Keeping the maps outside the message loop is what makes the check span all the messages.

### Solution 29: Fair Swap

The brute-force idea comes first: try every Alice bar with every Bob bar.

```js
const assert = require('node:assert/strict');

function sumOf(bars) {
  let total = 0;
  for (const bar of bars) {
    total += bar;
  }
  return total;
}

function fairSwap(aliceBars, bobBars) {
  const aliceTotal = sumOf(aliceBars);
  const bobTotal = sumOf(bobBars);
  for (const a of aliceBars) {
    for (const b of bobBars) {
      if (aliceTotal - a + b === bobTotal - b + a) {
        return [a, b];
      }
    }
  }
  return null;
}

assert.deepEqual(fairSwap([1, 2], [2, 3]), [1, 2]);
assert.deepEqual(fairSwap([2], [1, 3]), [2, 3]);
assert.equal(fairSwap([1], [2]), null);
assert.equal(fairSwap([1, 5], [2, 2]), null);
assert.deepEqual(fairSwap([1, 1], [2, 2]), [1, 2]); // additional test: duplicates
console.log('Solution 29: all tests passed (brute force)');
```

**Approach:** After swapping `a` for `b`, Alice owns `aliceTotal - a + b` and Bob owns `bobTotal - b + a`. We try every pair and return the first one that makes the totals equal, scanning Alice's list in order.

**Dry run:** `[1, 2]` and `[2, 3]`. Totals are 3 and 5.

| a | b | Alice after | Bob after | equal? |
|---|---|---|---|---|
| 1 | 2 | 3 - 1 + 2 = 4 | 5 - 2 + 1 = 4 | yes, return `[1, 2]` |

**Time complexity:** O(n × m) for lists of n and m bars. **Space complexity:** O(1) auxiliary.

**Edge cases:** When the gap between the totals is odd, no swap exists and the loops finish with `null`.

**Additional test:** `fairSwap([1, 1], [2, 2])` is `[1, 2]` (also asserted above).

#### Improved approach: the partner from algebra

The equation `aliceTotal - a + b = bobTotal - b + a` gives `b = a + (bobTotal - aliceTotal) / 2`, so for each `a` the partner is one named number.

```js
const assert = require('node:assert/strict');

function sumOf(bars) {
  let total = 0;
  for (const bar of bars) {
    total += bar;
  }
  return total;
}

function fairSwap(aliceBars, bobBars) {
  const difference = sumOf(bobBars) - sumOf(aliceBars);
  if (difference % 2 !== 0) {
    return null; // the gap cannot be shared equally
  }
  const bobSizes = new Set(bobBars);
  for (const a of aliceBars) {
    const b = a + difference / 2;
    if (bobSizes.has(b)) {
      return [a, b];
    }
  }
  return null;
}

assert.deepEqual(fairSwap([1, 2], [2, 3]), [1, 2]);
assert.deepEqual(fairSwap([2], [1, 3]), [2, 3]);
assert.equal(fairSwap([1], [2]), null);
assert.equal(fairSwap([1, 5], [2, 2]), null);
assert.deepEqual(fairSwap([1, 1], [2, 2]), [1, 2]);
console.log('Solution 29: all tests passed (Set)');
```

**Dry run of the improved approach:** `[2]` and `[1, 3]`. Totals are 2 and 4, so `difference` is 2.

| a | b = a + 2 / 2 | in Bob's set? | result |
|---|---|---|---|
| 2 | 3 | yes | return `[2, 3]` |

Check: Alice owns `3` and Bob owns `1 + 2 = 3`.

**Time complexity of the improved approach:** O(n + m) average. **Space complexity of the improved approach:** O(m) for the set.

**Trade-offs:** The algebra turns the inner loop into one lookup, but only because the swap rule is a straight equation. When no formula is available, the inner loop stays. Checking that the difference is even first avoids looking up fractions.

### Solution 30: Cache a Symmetric Function

The brute-force idea comes first: keep a list of answered pairs and scan it for either order.

```js
const assert = require('node:assert/strict');

function makeSymmetricCache(compute) {
  const entries = []; // each entry: { first, second, answer }
  let calls = 0;
  return {
    get(a, b) {
      for (const entry of entries) {
        const sameWay = entry.first === a && entry.second === b;
        const swapped = entry.first === b && entry.second === a;
        if (sameWay || swapped) {
          return entry.answer;
        }
      }
      calls += 1;
      const answer = compute(a, b);
      entries.push({ first: a, second: b, answer });
      return answer;
    },
    computeCount() {
      return calls;
    },
  };
}

const cache = makeSymmetricCache((a, b) => Math.abs(a - b));
assert.equal(cache.get(2, 5), 3);
assert.equal(cache.get(5, 2), 3);
assert.equal(cache.computeCount(), 1);
assert.equal(cache.get(1, 111), 110);
assert.equal(cache.get(11, 11), 0);
assert.equal(cache.computeCount(), 3);
cache.get(4, 4); // additional test: an answer of 0 is remembered too
cache.get(4, 4);
assert.equal(cache.computeCount(), 4);
console.log('Solution 30: all tests passed (list scan)');
```

**Approach:** Each request scans the list of earlier answers and accepts a match in either order. Only a request with no match calls `compute` and appends its answer.

**Dry run:** `get(2, 5)`, `get(5, 2)`, `get(1, 111)`.

| call | entries scanned | match? | `calls` after |
|---|---|---|---|
| `get(2, 5)` | none | no, compute 3 | 1 |
| `get(5, 2)` | (2, 5) | yes, swapped | 1 |
| `get(1, 111)` | (2, 5) | no, compute 110 | 2 |

**Time complexity:** O(k) per request, where k is the number of answers cached so far.

**Space complexity:** O(k) for the entries.

**Edge cases:** A new cache has `computeCount()` of 0. A pair of equal ids matches itself.

**Additional test:** two calls of `get(4, 4)` run `compute` once (also asserted above).

#### Improved approach: one canonical key per unordered pair

```js
const assert = require('node:assert/strict');

function makeSymmetricCache(compute) {
  const answers = new Map(); // 'smaller,larger' -> answer
  let calls = 0;
  return {
    get(a, b) {
      const key = Math.min(a, b) + ',' + Math.max(a, b);
      if (!answers.has(key)) {
        calls += 1;
        answers.set(key, compute(a, b));
      }
      return answers.get(key);
    },
    computeCount() {
      return calls;
    },
  };
}

const cache = makeSymmetricCache((a, b) => Math.abs(a - b));
assert.equal(cache.get(2, 5), 3);
assert.equal(cache.get(5, 2), 3);
assert.equal(cache.computeCount(), 1);
assert.equal(cache.get(1, 111), 110);
assert.equal(cache.get(11, 11), 0);
assert.equal(cache.computeCount(), 3);
cache.get(4, 4);
cache.get(4, 4);
assert.equal(cache.computeCount(), 4);
console.log('Solution 30: all tests passed (canonical key)');
```

**Dry run of the improved approach:** `get(2, 5)`, `get(5, 2)`, `get(1, 111)`, `get(11, 11)`.

| call | key | `has(key)`? | `calls` after |
|---|---|---|---|
| `get(2, 5)` | `2,5` | no, compute | 1 |
| `get(5, 2)` | `2,5` | yes | 1 |
| `get(1, 111)` | `1,111` | no, compute | 2 |
| `get(11, 11)` | `11,11` | no, compute | 3 |

**Time complexity of the improved approach:** O(1) average per request, beyond `compute` itself. **Space complexity of the improved approach:** O(k) for k cached pairs.

**Trade-offs:** The scan gets slower with every cached answer, the key lookup does not. Putting the smaller id first is what makes `(a, b)` and `(b, a)` one entry, and the comma stops `(1, 111)` and `(11, 11)` from both becoming `1111`. The answer `0` is kept because the test is `has`, not the truthiness of the answer.

### Solution 31: Longest Streak of Consecutive Days

The straightforward idea comes first: sort a copy, then scan for runs.

```js
const assert = require('node:assert/strict');

function longestStreak(days) {
  if (days.length === 0) {
    return [];
  }
  const sorted = [...days].sort((a, b) => a - b);
  let bestStart = sorted[0];
  let bestLength = 1;
  let runStart = sorted[0];
  let runLength = 1;
  for (let index = 1; index < sorted.length; index += 1) {
    if (sorted[index] === sorted[index - 1]) {
      continue; // a repeated day adds nothing
    }
    if (sorted[index] === sorted[index - 1] + 1) {
      runLength += 1;
    } else {
      runStart = sorted[index];
      runLength = 1;
    }
    if (runLength > bestLength) {
      bestStart = runStart;
      bestLength = runLength;
    }
  }
  const streak = [];
  for (let offset = 0; offset < bestLength; offset += 1) {
    streak.push(bestStart + offset);
  }
  return streak;
}

assert.deepEqual(longestStreak([100, 4, 200, 1, 3, 2]), [1, 2, 3, 4]);
assert.deepEqual(longestStreak([10, 11, 5, 6]), [5, 6]);
assert.deepEqual(longestStreak([7, 7]), [7]);
assert.deepEqual(longestStreak([]), []);
assert.deepEqual(longestStreak([-2, -1, 0, 5]), [-2, -1, 0]); // additional test: negative days
console.log('Solution 31: all tests passed (sort and scan)');
```

**Approach:** After sorting, a streak is a stretch where each day is exactly one more than the previous distinct day. We track the current run and replace the best run only when the current one is **strictly** longer, so a tie keeps the earlier (smaller) start.

**Dry run:** `[10, 11, 5, 6]` sorts to `[5, 6, 10, 11]`.

| day | relation to previous | run start, length | best start, length |
|---|---|---|---|
| 5 | first day | 5, 1 | 5, 1 |
| 6 | previous + 1 | 5, 2 | 5, 2 |
| 10 | gap | 10, 1 | 5, 2 |
| 11 | previous + 1 | 10, 2 | 5, 2 (a tie does not replace) |

**Time complexity:** O(n log n) for n days, because of the sort. **Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Empty input returns `[]`. Repeated days are skipped.

**Additional test:** `longestStreak([-2, -1, 0, 5])` is `[-2, -1, 0]` (also asserted above).

#### Improved approach: a Set and run starts

```js
const assert = require('node:assert/strict');

function longestStreak(days) {
  const present = new Set(days);
  let bestStart = 0;
  let bestLength = 0;
  for (const start of present) {
    if (!present.has(start - 1)) {
      let length = 1;
      while (present.has(start + length)) {
        length += 1;
      }
      if (length > bestLength || (length === bestLength && start < bestStart)) {
        bestStart = start;
        bestLength = length;
      }
    }
  }
  const streak = [];
  for (let offset = 0; offset < bestLength; offset += 1) {
    streak.push(bestStart + offset);
  }
  return streak;
}

assert.deepEqual(longestStreak([100, 4, 200, 1, 3, 2]), [1, 2, 3, 4]);
assert.deepEqual(longestStreak([10, 11, 5, 6]), [5, 6]);
assert.deepEqual(longestStreak([7, 7]), [7]);
assert.deepEqual(longestStreak([]), []);
assert.deepEqual(longestStreak([-2, -1, 0, 5]), [-2, -1, 0]);
console.log('Solution 31: all tests passed (Set)');
```

**Dry run of the improved approach:** `[10, 11, 5, 6]`, set `{10, 11, 5, 6}`.

| start | `start - 1` in set? | walk | length | best start, length |
|---|---|---|---|---|
| 10 | no | 11 present, 12 missing | 2 | 10, 2 |
| 11 | yes | skipped | | 10, 2 |
| 5 | no | 6 present, 7 missing | 2 | 5, 2 (tie, smaller start wins) |
| 6 | yes | skipped | | 5, 2 |

**Time complexity of the improved approach:** O(n) average, because each day is walked over at most once. **Space complexity of the improved approach:** O(n) for the set.

**Trade-offs:** Sorting is O(n log n) and needs no hashing, but it changes a copy of the data and costs a log factor. The set version is linear on average and also works when days arrive one at a time. The tie rule needs a deliberate comparison in the set version, because set order is insertion order, not size order.

### Solution 32: Degree of an Array

The brute-force idea comes first: for every value, scan the whole array.

```js
const assert = require('node:assert/strict');

function degreeSpan(numbers) {
  let bestDegree = 0;
  let shortest = 0;
  for (const value of numbers) {
    let count = 0;
    let first = -1;
    let last = -1;
    for (let index = 0; index < numbers.length; index += 1) {
      if (numbers[index] === value) {
        count += 1;
        if (first === -1) {
          first = index;
        }
        last = index;
      }
    }
    const span = last - first + 1;
    if (count > bestDegree || (count === bestDegree && span < shortest)) {
      bestDegree = count;
      shortest = span;
    }
  }
  return shortest;
}

assert.equal(degreeSpan([1, 2, 2, 3, 1]), 2);
assert.equal(degreeSpan([1, 2, 2, 3, 1, 4, 2]), 6);
assert.equal(degreeSpan([7]), 1);
assert.equal(degreeSpan([]), 0);
assert.equal(degreeSpan([5, 1, 5, 2, 2]), 2); // additional test: two values tie, the tighter span wins
console.log('Solution 32: all tests passed (brute force)');
```

**Approach:** For each value, one scan finds how many times it occurs and its first and last positions. The span `last - first + 1` is the shortest piece holding all its copies. We keep the value with the highest count, and among equal counts the smallest span.

**Dry run:** `[1, 2, 2, 3, 1]` (only distinct values are shown, the loop repeats the same work for repeated values).

| value | count | first | last | span | best degree, shortest |
|---|---|---|---|---|---|
| 1 | 2 | 0 | 4 | 5 | 2, 5 |
| 2 | 2 | 1 | 2 | 2 | 2, 2 (equal count, smaller span) |
| 3 | 1 | 3 | 3 | 1 | 2, 2 |

**Time complexity:** O(n²) for n numbers. **Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array returns `0`. A single value has span 1.

**Additional test:** `degreeSpan([5, 1, 5, 2, 2])` is `2`: both `5` (span 3) and `2` (span 2) have degree 2 (also asserted above).

#### Improved approach: one pass with count, first and last

```js
const assert = require('node:assert/strict');

function degreeSpan(numbers) {
  const infoOf = new Map(); // value -> { count, first, last }
  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    if (!infoOf.has(value)) {
      infoOf.set(value, { count: 0, first: index, last: index });
    }
    const info = infoOf.get(value);
    info.count += 1;
    info.last = index;
  }

  let bestDegree = 0;
  let shortest = 0;
  for (const info of infoOf.values()) {
    const span = info.last - info.first + 1;
    if (info.count > bestDegree || (info.count === bestDegree && span < shortest)) {
      bestDegree = info.count;
      shortest = span;
    }
  }
  return shortest;
}

assert.equal(degreeSpan([1, 2, 2, 3, 1]), 2);
assert.equal(degreeSpan([1, 2, 2, 3, 1, 4, 2]), 6);
assert.equal(degreeSpan([7]), 1);
assert.equal(degreeSpan([]), 0);
assert.equal(degreeSpan([5, 1, 5, 2, 2]), 2);
console.log('Solution 32: all tests passed (one pass)');
```

**Dry run of the improved approach:** `[1, 2, 2, 3, 1]`.

| index | value | entry after |
|---|---|---|
| 0 | 1 | 1: count 1, first 0, last 0 |
| 1 | 2 | 2: count 1, first 1, last 1 |
| 2 | 2 | 2: count 2, first 1, last 2 |
| 3 | 3 | 3: count 1, first 3, last 3 |
| 4 | 1 | 1: count 2, first 0, last 4 |

Second loop: value 1 (count 2, span 5) sets the best; value 2 (count 2, span 2) ties on count and wins on span. The answer is 2.

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(d) for d distinct values.

**Trade-offs:** The brute force asks the array the same questions again and again. The map stores the three facts per value, so each position is touched once. An object per value costs a little more memory than a bare number.

### Solution 33: Pair Up by Remainder

The brute-force idea comes first: for each unused score, search for any unused partner.

```js
const assert = require('node:assert/strict');

function canPairByRemainder(scores, k) {
  if (scores.length % 2 !== 0) {
    return false;
  }
  const used = new Array(scores.length).fill(false);
  for (let first = 0; first < scores.length; first += 1) {
    if (used[first]) {
      continue;
    }
    let partner = -1;
    for (let second = first + 1; second < scores.length; second += 1) {
      if (!used[second] && (scores[first] + scores[second]) % k === 0) {
        partner = second;
        break;
      }
    }
    if (partner === -1) {
      return false;
    }
    used[first] = true;
    used[partner] = true;
  }
  return true;
}

assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5), true);
assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 6], 7), true);
assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 6], 10), false);
assert.equal(canPairByRemainder([-1, 1], 2), true);
assert.equal(canPairByRemainder([], 3), true);
assert.equal(canPairByRemainder([1, 2, 3], 3), false); // additional test: odd number of scores
console.log('Solution 33: all tests passed (brute force)');
```

**Approach:** Take the first unused score and pair it with the first unused score that makes a sum divisible by `k`. Scores with the same remainder are interchangeable, so taking the first partner never spoils a later pairing. If a score finds no partner, pairing is impossible.

**Dry run:** `[1, 2, 3, 4]` with `k = 5`.

| first | partner search | partner found | used after |
|---|---|---|---|
| 0 (score 1) | scores 2, 3, 4 give sums 3, 4, 5 | position 3 (score 4) | 0, 3 |
| 1 (score 2) | score 3 at position 2 gives sum 5 | position 2 (score 3) | 0, 1, 2, 3 |

Every score is paired, so the result is `true`.

**Time complexity:** O(n²) for n scores. **Space complexity:** O(n) auxiliary for the `used` flags.

**Edge cases:** An odd count returns `false` at once. An empty list is `true`.

**Additional test:** `canPairByRemainder([1, 2, 3], 3)` is `false` (also asserted above).

#### Improved approach: count the remainders

```js
const assert = require('node:assert/strict');

function canPairByRemainder(scores, k) {
  if (scores.length % 2 !== 0) {
    return false;
  }
  const countOfRemainder = new Map(); // remainder -> how many scores have it
  for (const score of scores) {
    const remainder = ((score % k) + k) % k; // never negative
    countOfRemainder.set(remainder, (countOfRemainder.get(remainder) ?? 0) + 1);
  }
  for (const [remainder, count] of countOfRemainder) {
    if (remainder === 0 || remainder * 2 === k) {
      if (count % 2 !== 0) {
        return false; // these must pair with their own kind
      }
    } else if (count !== (countOfRemainder.get(k - remainder) ?? 0)) {
      return false;
    }
  }
  return true;
}

assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5), true);
assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 6], 7), true);
assert.equal(canPairByRemainder([1, 2, 3, 4, 5, 6], 10), false);
assert.equal(canPairByRemainder([-1, 1], 2), true);
assert.equal(canPairByRemainder([], 3), true);
assert.equal(canPairByRemainder([1, 2, 3], 3), false);
console.log('Solution 33: all tests passed (remainder counts)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4, 5, 6]` with `k = 10`.

| step | detail |
|---|---|
| remainders counted | 1 → 1, 2 → 1, 3 → 1, 4 → 1, 5 → 1, 6 → 1 |
| remainder 1 | not 0 and not 5; needs `k - 1 = 9`, count 0, but count of 1 is 1 |
| result | `false` |

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(min(n, k)) for the remainder counts.

**Trade-offs:** The brute force searches for a partner each time. Counting by remainder replaces the search by a comparison of two counts. The extra care is for remainder `0` and for `k / 2`, whose partner is the same remainder, so their counts must be even instead of equal to another count. `((x % k) + k) % k` is needed because `%` can return a negative number in JavaScript.

### Solution 34: Count Mismatched Offset Pairs

The brute-force idea comes first: test every pair of positions.

```js
const assert = require('node:assert/strict');

function countMismatchedPairs(numbers) {
  let mismatched = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[second] - numbers[first] !== second - first) {
        mismatched += 1;
      }
    }
  }
  return mismatched;
}

assert.equal(countMismatchedPairs([4, 1, 3, 3]), 5);
assert.equal(countMismatchedPairs([1, 2, 3, 4, 5]), 0);
assert.equal(countMismatchedPairs([7, 7]), 1);
assert.equal(countMismatchedPairs([]), 0);
assert.equal(countMismatchedPairs([9]), 0); // additional test: one position has no pair
console.log('Solution 34: all tests passed (brute force)');
```

**Approach:** Check the rule on every pair of positions and count the pairs that break it.

**Dry run:** `[4, 1, 3, 3]`.

| first | second | value difference | position difference | mismatched? | count after |
|---|---|---|---|---|---|
| 0 | 1 | -3 | 1 | yes | 1 |
| 0 | 2 | -1 | 2 | yes | 2 |
| 0 | 3 | -1 | 3 | yes | 3 |
| 1 | 2 | 2 | 1 | yes | 4 |
| 1 | 3 | 2 | 2 | no | 4 |
| 2 | 3 | 0 | 1 | yes | 5 |

**Time complexity:** O(n²) for n numbers. **Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one number has no pairs and returns `0`.

**Additional test:** `countMismatchedPairs([9])` is `0` (also asserted above).

#### Improved approach: the key value minus index

Moving the terms of `numbers[j] - numbers[i] === j - i` gives `numbers[i] - i === numbers[j] - j`. Two positions are in step exactly when their keys match.

```js
const assert = require('node:assert/strict');

function countMismatchedPairs(numbers) {
  const countOfKey = new Map(); // value - index -> positions seen so far with that key
  let inStep = 0;
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    const key = numbers[index] - index;
    inStep += countOfKey.get(key) ?? 0; // earlier positions that are in step with this one
    total += index; // this position forms a pair with each of the `index` earlier ones
    countOfKey.set(key, (countOfKey.get(key) ?? 0) + 1);
  }
  return total - inStep;
}

assert.equal(countMismatchedPairs([4, 1, 3, 3]), 5);
assert.equal(countMismatchedPairs([1, 2, 3, 4, 5]), 0);
assert.equal(countMismatchedPairs([7, 7]), 1);
assert.equal(countMismatchedPairs([]), 0);
assert.equal(countMismatchedPairs([9]), 0);
console.log('Solution 34: all tests passed (value minus index)');
```

**Dry run of the improved approach:** `[4, 1, 3, 3]`.

| index | key | earlier with this key | `inStep` | `total` | counts after |
|---|---|---|---|---|---|
| 0 | 4 | 0 | 0 | 0 | 4 → 1 |
| 1 | 0 | 0 | 0 | 1 | 4 → 1, 0 → 1 |
| 2 | 1 | 0 | 0 | 3 | adds 1 → 1 |
| 3 | 0 | 1 | 1 | 6 | 0 → 2 |

The result is `6 - 1 = 5`.

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(n) for the map.

**Trade-offs:** It is easier to count the pairs that follow the rule (equal keys) and subtract from all pairs than to count the ones that break it. Adding `index` for each position builds `n * (n - 1) / 2` without a multiplication, which also avoids the `-0` that this formula gives for an empty array.

### Solution 35: Two Values Within t

The brute-force idea comes first: compare every pair.

```js
const assert = require('node:assert/strict');

function hasValuesWithin(numbers, t) {
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (Math.abs(numbers[first] - numbers[second]) <= t) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(hasValuesWithin([1, 9, 5, 12], 3), true);
assert.equal(hasValuesWithin([1, 9, 5, 12], 2), false);
assert.equal(hasValuesWithin([-5, -3], 2), true);
assert.equal(hasValuesWithin([4], 5), false);
assert.equal(hasValuesWithin([4, 4], 0), true); // additional test: t = 0 means equal values
console.log('Solution 35: all tests passed (brute force)');
```

**Approach:** Compare each pair once and return `true` at the first pair whose distance is at most `t`.

**Dry run:** `[1, 9, 5, 12]`, `t = 3`.

| first | second | distance | within 3? |
|---|---|---|---|
| 0 (1) | 1 (9) | 8 | no |
| 0 (1) | 2 (5) | 4 | no |
| 0 (1) | 3 (12) | 11 | no |
| 1 (9) | 2 (5) | 4 | no |
| 1 (9) | 3 (12) | 3 | yes, return `true` |

**Time complexity:** O(n²) for n numbers. **Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers returns `false`.

**Additional test:** `hasValuesWithin([4, 4], 0)` is `true` (also asserted above).

#### Improved approach: buckets of width t + 1

```js
const assert = require('node:assert/strict');

function hasValuesWithin(numbers, t) {
  const width = t + 1;
  const valueInBucket = new Map(); // bucket -> the one value stored in it
  for (const value of numbers) {
    const bucket = Math.floor(value / width);
    if (valueInBucket.has(bucket)) {
      return true; // two values in one bucket differ by at most t
    }
    if (valueInBucket.has(bucket - 1) && value - valueInBucket.get(bucket - 1) <= t) {
      return true;
    }
    if (valueInBucket.has(bucket + 1) && valueInBucket.get(bucket + 1) - value <= t) {
      return true;
    }
    valueInBucket.set(bucket, value);
  }
  return false;
}

assert.equal(hasValuesWithin([1, 9, 5, 12], 3), true);
assert.equal(hasValuesWithin([1, 9, 5, 12], 2), false);
assert.equal(hasValuesWithin([-5, -3], 2), true);
assert.equal(hasValuesWithin([4], 5), false);
assert.equal(hasValuesWithin([4, 4], 0), true);
console.log('Solution 35: all tests passed (buckets)');
```

**Dry run of the improved approach:** `[1, 9, 5, 12]`, `t = 3`, so the width is 4.

| value | bucket | same bucket? | neighbour check | map after |
|---|---|---|---|---|
| 1 | 0 | no | buckets -1 and 1 are empty | 0 → 1 |
| 9 | 2 | no | buckets 1 and 3 are empty | adds 2 → 9 |
| 5 | 1 | no | bucket 0 holds 1: 5 - 1 = 4 > 3; bucket 2 holds 9: 9 - 5 = 4 > 3 | adds 1 → 5 |
| 12 | 3 | no | bucket 2 holds 9: 12 - 9 = 3 <= 3, return `true` | |

**Time complexity of the improved approach:** O(n) average. **Space complexity of the improved approach:** O(n) for the buckets.

**Trade-offs:** Sorting a copy and comparing neighbours is O(n log n), needs no bucket arithmetic and is easier to get right, so for a plain "is there a close pair?" question sorting is often the better choice. Buckets pay off when values arrive one at a time and you must answer after each arrival. A bucket never holds two values, because the second one returns `true` immediately.

### Solution 36: Build Words One Letter at a Time

The brute-force idea comes first: look each prefix up by scanning the whole array.

```js
const assert = require('node:assert/strict');

function longestBuildableWord(words) {
  let best = '';
  for (const word of words) {
    let buildable = true;
    for (let length = 1; length < word.length; length += 1) {
      if (!words.includes(word.slice(0, length))) { // a scan of the whole array
        buildable = false;
        break;
      }
    }
    const longer = word.length > best.length;
    const earlierOfSameLength = word.length === best.length && word < best;
    if (buildable && (longer || earlierOfSameLength)) {
      best = word;
    }
  }
  return best;
}

assert.equal(longestBuildableWord(['a', 'banana', 'app', 'appl', 'ap', 'apply', 'apple']), 'apple');
assert.equal(longestBuildableWord(['xyz', 'abc']), '');
assert.equal(longestBuildableWord([]), '');
assert.equal(longestBuildableWord(['b', 'a']), 'a'); // additional test: tie between two one-letter words
console.log('Solution 36: all tests passed (brute force)');
```

**Approach:** For every word, test each shorter prefix with `includes`, and keep the best buildable word seen so far.

**Dry run:** `['a', 'banana', 'app', 'appl', 'ap', 'apply', 'apple']`.

| word | prefixes checked | all present? | `best` after |
|---|---|---|---|
| `a` | none | yes | `a` |
| `banana` | `b` | no | `a` |
| `app` | `a`, `ap` | yes, longer | `app` |
| `appl` | `a`, `ap`, `app` | yes, longer | `appl` |
| `ap` | `a` | yes, shorter | `appl` |
| `apply` | `a` to `appl` | yes, longer | `apply` |
| `apple` | `a` to `appl` | yes, same length, `apple` < `apply` | `apple` |

**Time complexity:** O(n² · L²) worst case, for n words of at most L letters: each of up to L prefixes is searched through n words, and each comparison reads up to L letters. **Space complexity:** O(L) auxiliary for one prefix.

**Edge cases:** A one-letter word has no shorter prefix to check, so it is always buildable. An empty list returns `''`.

**Additional test:** `longestBuildableWord(['b', 'a'])` is `'a'` (also asserted above).

#### Improved approach: a Set of words

```js
const assert = require('node:assert/strict');

function longestBuildableWord(words) {
  const wordSet = new Set(words); // O(1) average to ask "is this prefix a word?"
  let best = '';
  for (const word of words) {
    let buildable = true;
    for (let length = 1; length < word.length; length += 1) {
      if (!wordSet.has(word.slice(0, length))) {
        buildable = false;
        break;
      }
    }
    const longer = word.length > best.length;
    const earlierOfSameLength = word.length === best.length && word < best;
    if (buildable && (longer || earlierOfSameLength)) {
      best = word;
    }
  }
  return best;
}

assert.equal(longestBuildableWord(['a', 'banana', 'app', 'appl', 'ap', 'apply', 'apple']), 'apple');
assert.equal(longestBuildableWord(['xyz', 'abc']), '');
assert.equal(longestBuildableWord([]), '');
assert.equal(longestBuildableWord(['b', 'a']), 'a');
assert.equal(longestBuildableWord(['w', 'wo', 'wor', 'worl', 'world']), 'world');
console.log('Solution 36: all tests passed (Set)');
```

**Dry run of the improved approach:** the loop and the table are the same as above; the only change is that `wordSet.has(prefix)` answers each prefix question in one step instead of a scan.

**Time complexity of the improved approach:** O(n · L²) on average: each word has up to L prefixes, and cutting and hashing a prefix costs O(L). **Space complexity of the improved approach:** O(n) extra for the Set, whose entries share the input strings.

**Trade-offs:** Sorting the words by length first lets you keep a Set of already buildable words and test only `word.slice(0, -1)`, which costs O(n log n · L) for the sort and O(L) per word afterwards. The plain Set needs no sort and is easier to explain.

### Solution 37: Matching Rows and Columns

The brute-force idea comes first: compare every row with every column number by number.

```js
const assert = require('node:assert/strict');

function countMatchingRowColumnPairs(grid) {
  const size = grid.length;
  let matches = 0;
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      let same = true;
      for (let offset = 0; offset < size; offset += 1) {
        if (grid[row][offset] !== grid[offset][column]) {
          same = false;
          break;
        }
      }
      if (same) {
        matches += 1;
      }
    }
  }
  return matches;
}

assert.equal(countMatchingRowColumnPairs([[3, 2, 1], [1, 7, 6], [2, 7, 7]]), 1);
assert.equal(countMatchingRowColumnPairs([[1, 11], [11, 1]]), 2);
assert.equal(countMatchingRowColumnPairs([]), 0);
assert.equal(countMatchingRowColumnPairs([[1, 1], [1, 1]]), 4); // additional test: equal rows count separately
console.log('Solution 37: all tests passed (brute force)');
```

**Approach:** For each of the `n * n` row and column choices, compare the `n` numbers one by one and stop at the first difference.

**Dry run:** `[[3, 2, 1], [1, 7, 6], [2, 7, 7]]`, row 2 against each column.

| row | column | `grid[2][offset]` vs `grid[offset][column]` | same? |
|---|---|---|---|
| 2 | 0 | `2` vs `3` | no, stop |
| 2 | 1 | `2` vs `2`, `7` vs `7`, `7` vs `7` | yes, `matches` = 1 |
| 2 | 2 | `2` vs `1` | no, stop |

Rows 0 and 1 find no matching column.

**Time complexity:** O(n³) for an n by n grid. **Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid has no pairs. Identical rows each match every identical column.

**Additional test:** `[[1, 1], [1, 1]]` gives 4 (also asserted above).

#### Improved approach: row keys in a Map

```js
const assert = require('node:assert/strict');

function countMatchingRowColumnPairs(grid) {
  const size = grid.length;
  const rowCounts = new Map(); // 'a,b,c' -> how many rows hold exactly these numbers
  for (const row of grid) {
    const key = row.join(','); // the separator keeps [1, 11] and [11, 1] apart from [111]
    rowCounts.set(key, (rowCounts.get(key) ?? 0) + 1);
  }
  let matches = 0;
  for (let column = 0; column < size; column += 1) {
    const cells = [];
    for (let row = 0; row < size; row += 1) {
      cells.push(grid[row][column]);
    }
    matches += rowCounts.get(cells.join(',')) ?? 0;
  }
  return matches;
}

assert.equal(countMatchingRowColumnPairs([[3, 2, 1], [1, 7, 6], [2, 7, 7]]), 1);
assert.equal(countMatchingRowColumnPairs([[1, 11], [11, 1]]), 2);
assert.equal(countMatchingRowColumnPairs([]), 0);
assert.equal(countMatchingRowColumnPairs([[1, 1], [1, 1]]), 4);
assert.equal(countMatchingRowColumnPairs([[-1, 2], [2, -1]]), 2);
console.log('Solution 37: all tests passed (row keys)');
```

**Dry run of the improved approach:** `[[3, 2, 1], [1, 7, 6], [2, 7, 7]]`.

| column | cells | key | count in `rowCounts` | `matches` |
|---|---|---|---|---|
| (rows) | | | `'3,2,1'`: 1, `'1,7,6'`: 1, `'2,7,7'`: 1 | 0 |
| 0 | 3, 1, 2 | `'3,1,2'` | 0 | 0 |
| 1 | 2, 7, 7 | `'2,7,7'` | 1 | 1 |
| 2 | 1, 6, 7 | `'1,6,7'` | 0 | 1 |

**Time complexity of the improved approach:** O(n²): n rows and n columns, each turned into a key in O(n), with one lookup each. **Space complexity of the improved approach:** O(n²) for the n row keys, each O(n) long.

**Trade-offs:** The Map adds memory for the keys, but the work falls from n cubed to n squared. Counting equal rows once also handles duplicates without any extra loop.

### Solution 38: Design a Two-Sum Stream

The brute-force idea comes first: keep every number in an array and test every pair on each question.

```js
const assert = require('node:assert/strict');

class TwoSumStream {
  constructor() {
    this.numbers = [];
  }

  add(number) {
    this.numbers.push(number);
  }

  hasPairWithSum(target) {
    for (let first = 0; first < this.numbers.length; first += 1) {
      for (let second = first + 1; second < this.numbers.length; second += 1) {
        if (this.numbers[first] + this.numbers[second] === target) {
          return true;
        }
      }
    }
    return false;
  }
}

const stream = new TwoSumStream();
stream.add(2);
stream.add(5);
stream.add(9);
assert.equal(stream.hasPairWithSum(7), true);
assert.equal(stream.hasPairWithSum(10), false);
stream.add(5);
assert.equal(stream.hasPairWithSum(10), true);
assert.equal(new TwoSumStream().hasPairWithSum(0), false); // edge case: empty stream
console.log('Solution 38: all tests passed (brute force)');
```

**Approach:** Store arrivals in an array. A question checks every pair of positions, so a number can never pair with itself.

**Dry run:** the stream `2, 5, 9`, question `10`.

| first | second | sum | equals 10? |
|---|---|---|---|
| 0 (2) | 1 (5) | 7 | no |
| 0 (2) | 2 (9) | 11 | no |
| 1 (5) | 2 (9) | 14 | no |

The answer is `false`. After the second `5` arrives, positions 1 and 3 give `5 + 5 = 10`.

**Time complexity:** `add` is O(1); `hasPairWithSum` is O(n²) for n numbers stored. **Space complexity:** O(n) to store the numbers.

**Edge cases:** An empty stream, or one number, has no pair.

**Additional test:** `new TwoSumStream().hasPairWithSum(0)` is `false` (also asserted above).

#### Improved approach: a Map of counts

```js
const assert = require('node:assert/strict');

class TwoSumStream {
  constructor() {
    this.countOf = new Map(); // number -> how many times it has arrived
  }

  add(number) {
    this.countOf.set(number, (this.countOf.get(number) ?? 0) + 1);
  }

  hasPairWithSum(target) {
    for (const [number, count] of this.countOf) {
      const complement = target - number;
      if (complement === number) {
        if (count > 1) {
          return true; // the same value, but from two different arrivals
        }
      } else if (this.countOf.has(complement)) {
        return true;
      }
    }
    return false;
  }
}

const stream = new TwoSumStream();
stream.add(2);
stream.add(5);
stream.add(9);
assert.equal(stream.hasPairWithSum(7), true);
assert.equal(stream.hasPairWithSum(10), false);
stream.add(5);
assert.equal(stream.hasPairWithSum(10), true);
assert.equal(new TwoSumStream().hasPairWithSum(0), false);
const signed = new TwoSumStream();
signed.add(-4);
signed.add(4);
assert.equal(signed.hasPairWithSum(0), true);
console.log('Solution 38: all tests passed (Map of counts)');
```

**Dry run of the improved approach:** question `10` on the stream `2, 5, 9`, then again after the second `5`.

| step | `countOf` | number | complement | result |
|---|---|---|---|---|
| after three adds | 2:1, 5:1, 9:1 | 2 | 8 | not stored |
| | | 5 | 5 | equals itself, count 1, not enough |
| | | 9 | 1 | not stored |
| after `add(5)` | 2:1, 5:2, 9:1 | 2 | 8 | not stored |
| | | 5 | 5 | equals itself, count 2, return `true` |

**Time complexity of the improved approach:** `add` is O(1) on average; `hasPairWithSum` is O(d) for d distinct numbers stored, never more than n. **Space complexity of the improved approach:** O(d) for the map.

**Trade-offs:** Questions get faster (from n² to d), and `add` stays cheap. When every arrival is a new number the map is no smaller than the array, but each question is still much cheaper.

### Solution 39: Repeated Segments

The brute-force idea comes first: for every segment, scan all the earlier start positions.

```js
const assert = require('node:assert/strict');

function repeatedSegments(text, length) {
  const repeated = [];
  for (let later = 1; later + length <= text.length; later += 1) {
    const segment = text.slice(later, later + length);
    for (let earlier = 0; earlier < later; earlier += 1) {
      if (text.slice(earlier, earlier + length) === segment) {
        if (!repeated.includes(segment)) {
          repeated.push(segment);
        }
        break;
      }
    }
  }
  return repeated;
}

assert.deepEqual(repeatedSegments('abcabcab', 3), ['abc', 'bca', 'cab']);
assert.deepEqual(repeatedSegments('aaaaa', 2), ['aa']);
assert.deepEqual(repeatedSegments('abcd', 2), []);
assert.deepEqual(repeatedSegments('abca', 1), ['a']); // additional test: length 1
assert.deepEqual(repeatedSegments('ab', 5), []); // text shorter than the segment length
console.log('Solution 39: all tests passed (brute force)');
```

**Approach:** At each start position, compare its segment with the segment at every earlier start. On a match, add it to the answer unless it is already there.

**Dry run:** `'aaaaa'`, length 2.

| later | segment | first earlier match | `repeated` after |
|---|---|---|---|
| 1 | `aa` | earlier 0 | `['aa']` |
| 2 | `aa` | earlier 0, already listed | `['aa']` |
| 3 | `aa` | earlier 0, already listed | `['aa']` |

**Time complexity:** O(n² · k) for a text of n characters and segment length k. **Space complexity:** O(n) auxiliary for the answer.

**Edge cases:** A text shorter than `length` never enters the loop and returns `[]`.

**Additional test:** `repeatedSegments('abca', 1)` is `['a']` (also asserted above).

#### Improved approach: seen and reported Sets

```js
const assert = require('node:assert/strict');

function repeatedSegments(text, length) {
  const seen = new Set(); // segments met at least once
  const reported = new Set(); // segments already put in the answer
  const repeated = [];
  for (let start = 0; start + length <= text.length; start += 1) {
    const segment = text.slice(start, start + length);
    if (seen.has(segment) && !reported.has(segment)) {
      repeated.push(segment);
      reported.add(segment);
    }
    seen.add(segment);
  }
  return repeated;
}

assert.deepEqual(repeatedSegments('abcabcab', 3), ['abc', 'bca', 'cab']);
assert.deepEqual(repeatedSegments('aaaaa', 2), ['aa']);
assert.deepEqual(repeatedSegments('abcd', 2), []);
assert.deepEqual(repeatedSegments('abca', 1), ['a']);
assert.deepEqual(repeatedSegments('ab', 5), []);
assert.deepEqual(repeatedSegments('', 1), []);
console.log('Solution 39: all tests passed (two Sets)');
```

**Dry run of the improved approach:** `'aaaaa'`, length 2.

| start | segment | in `seen`? | in `reported`? | action | `repeated` |
|---|---|---|---|---|---|
| 0 | `aa` | no | no | add to `seen` | `[]` |
| 1 | `aa` | yes | no | push, add to `reported` | `['aa']` |
| 2 | `aa` | yes | yes | nothing new | `['aa']` |
| 3 | `aa` | yes | yes | nothing new | `['aa']` |

**Time complexity of the improved approach:** O(n · k) on average, because cutting and hashing a segment costs O(k). **Space complexity of the improved approach:** O(n · k) for the Sets in the worst case.

**Trade-offs:** The `reported` Set replaces the `includes` scan of the answer. Two Sets cost more memory, but each question stays a single lookup.

### Solution 40: Rectangles From Corner Points

The brute-force idea comes first: for each pair of opposite corners, scan the whole list for the other two corners.

```js
const assert = require('node:assert/strict');

function countRectangles(points) {
  let found = 0;
  for (let first = 0; first < points.length; first += 1) {
    for (let second = first + 1; second < points.length; second += 1) {
      const [x1, y1] = points[first];
      const [x2, y2] = points[second];
      if (x1 !== x2 && y1 !== y2) {
        let hasThird = false;
        let hasFourth = false;
        for (const [x, y] of points) {
          if (x === x1 && y === y2) {
            hasThird = true;
          }
          if (x === x2 && y === y1) {
            hasFourth = true;
          }
        }
        if (hasThird && hasFourth) {
          found += 1;
        }
      }
    }
  }
  return found / 2; // every rectangle is found once for each of its two diagonals
}

assert.equal(countRectangles([[1, 1], [1, 3], [3, 1], [3, 3]]), 1);
assert.equal(countRectangles([[0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1]]), 3);
assert.equal(countRectangles([[0, 0], [1, 1]]), 0);
assert.equal(countRectangles([]), 0);
assert.equal(countRectangles([[-1, -1], [-1, 2], [3, -1], [3, 2]]), 1); // additional test: negatives
console.log('Solution 40: all tests passed (brute force)');
```

**Approach:** Treat each pair of points that differ in both coordinates as opposite corners, then search the list for the two other corners.

**Dry run:** `[[1, 1], [1, 3], [3, 1], [3, 3]]`.

| pair | opposite corners? | other corners needed | both present? | `found` |
|---|---|---|---|---|
| 0, 1 | no, same x | | | 0 |
| 0, 2 | no, same y | | | 0 |
| 0, 3 | yes | `[1, 3]`, `[3, 1]` | yes | 1 |
| 1, 2 | yes | `[1, 1]`, `[3, 3]` | yes | 2 |
| 1, 3 | no, same y | | | 2 |
| 2, 3 | no, same x | | | 2 |

The answer is `2 / 2 = 1`.

**Time complexity:** O(n³) for n points. **Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than four points can never give a rectangle. Points on one line never differ in both coordinates.

**Additional test:** the four corners with negative numbers give `1` (also asserted above).

#### Improved approach: a Set of point keys

```js
const assert = require('node:assert/strict');

function countRectangles(points) {
  const pointSet = new Set();
  for (const [x, y] of points) {
    pointSet.add(x + ',' + y); // an array would be compared by identity, so use text
  }
  let found = 0;
  for (let first = 0; first < points.length; first += 1) {
    for (let second = first + 1; second < points.length; second += 1) {
      const [x1, y1] = points[first];
      const [x2, y2] = points[second];
      if (x1 !== x2 && y1 !== y2) {
        if (pointSet.has(x1 + ',' + y2) && pointSet.has(x2 + ',' + y1)) {
          found += 1;
        }
      }
    }
  }
  return found / 2;
}

assert.equal(countRectangles([[1, 1], [1, 3], [3, 1], [3, 3]]), 1);
assert.equal(countRectangles([[0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1]]), 3);
assert.equal(countRectangles([[0, 0], [1, 1]]), 0);
assert.equal(countRectangles([]), 0);
assert.equal(countRectangles([[-1, -1], [-1, 2], [3, -1], [3, 2]]), 1);
assert.equal(countRectangles([[0, 0], [0, 1], [1, 0]]), 0);
console.log('Solution 40: all tests passed (Set of keys)');
```

**Dry run of the improved approach:** the same pairs as above, but the two searches become two `has` calls. For the pair `[1, 1]`, `[3, 3]` the keys `'1,3'` and `'3,1'` are both in `pointSet`, so `found` becomes 1. For `[1, 3]`, `[3, 1]` the keys `'1,1'` and `'3,3'` are both present, so `found` becomes 2 and the answer is 1.

**Time complexity of the improved approach:** O(n²), because each of the n(n - 1)/2 pairs needs two O(1) average lookups. **Space complexity of the improved approach:** O(n) for the Set of keys.

**Trade-offs:** For a grid with many points, grouping points by their `x` column and trying pairs of columns can be faster, but it is harder to write. The Set version is the clear first choice.

### Solution 41: Four Lists That Cancel Out

The brute-force idea comes first: try every choice of one number from each list.

```js
const assert = require('node:assert/strict');

function countCancelingTuples(a, b, c, d) {
  let count = 0;
  for (const first of a) {
    for (const second of b) {
      for (const third of c) {
        for (const fourth of d) {
          if (first + second + third + fourth === 0) {
            count += 1;
          }
        }
      }
    }
  }
  return count;
}

assert.equal(countCancelingTuples([1, 2], [-2, -1], [-1, 2], [0, 2]), 2);
assert.equal(countCancelingTuples([0], [0], [0], [0]), 1);
assert.equal(countCancelingTuples([1], [1], [1], [1]), 0);
assert.equal(countCancelingTuples([], [], [], []), 0);
assert.equal(countCancelingTuples([0, 0], [0, 0], [0, 0], [0, 0]), 16); // additional test: equal numbers are different choices
console.log('Solution 41: all tests passed (brute force)');
```

**Approach:** Four nested loops add one number from each list and count the zero sums.

**Dry run:** `[1, 2]`, `[-2, -1]`, `[-1, 2]`, `[0, 2]`, two of the 16 choices.

| first | second | third | fourth | sum | `count` after |
|---|---|---|---|---|---|
| 1 | -2 | -1 | 2 | 0 | 1 |
| 2 | -1 | -1 | 0 | 0 | 2 |

The other 14 choices have a non-zero sum.

**Time complexity:** O(n⁴) for lists of length n. **Space complexity:** O(1) auxiliary.

**Edge cases:** Empty lists give 0. Equal numbers at different positions are counted separately.

**Additional test:** four lists of two zeros give `2 * 2 * 2 * 2 = 16` (also asserted above).

#### Improved approach: meet in the middle

```js
const assert = require('node:assert/strict');

function countCancelingTuples(a, b, c, d) {
  const sumCounts = new Map(); // a[i] + b[j] -> how many (i, j) choices give it
  for (const first of a) {
    for (const second of b) {
      const sum = first + second;
      sumCounts.set(sum, (sumCounts.get(sum) ?? 0) + 1);
    }
  }
  let count = 0;
  for (const third of c) {
    for (const fourth of d) {
      const neededSum = 0 - (third + fourth); // the partner sum that cancels this one
      count += sumCounts.get(neededSum) ?? 0;
    }
  }
  return count;
}

assert.equal(countCancelingTuples([1, 2], [-2, -1], [-1, 2], [0, 2]), 2);
assert.equal(countCancelingTuples([0], [0], [0], [0]), 1);
assert.equal(countCancelingTuples([1], [1], [1], [1]), 0);
assert.equal(countCancelingTuples([], [], [], []), 0);
assert.equal(countCancelingTuples([0, 0], [0, 0], [0, 0], [0, 0]), 16);
assert.equal(countCancelingTuples([5, -5], [4], [1], [0]), 1);
console.log('Solution 41: all tests passed (meet in the middle)');
```

**Dry run of the improved approach:** the same example. The sums of `a` and `b` are `-1`, `0`, `0`, `1`, so `sumCounts` is `-1: 1, 0: 2, 1: 1`.

| third | fourth | sum | `neededSum` | stored count | `count` |
|---|---|---|---|---|---|
| -1 | 0 | -1 | 1 | 1 | 1 |
| -1 | 2 | 1 | -1 | 1 | 2 |
| 2 | 0 | 2 | -2 | none, so 0 | 2 |
| 2 | 2 | 4 | -4 | none, so 0 | 2 |

**Time complexity of the improved approach:** O(n²) on average: two double loops with one O(1) map step each. **Space complexity of the improved approach:** O(n²), because there can be up to n² different sums.

**Trade-offs:** Memory grows from nothing to n² entries, but time falls from n⁴ to n². Two lists of 200 numbers give 40000 sums, which is small; four nested loops would need 1.6 billion steps.

### Solution 42: Two-Way Dictionary

The brute-force idea comes first: one `Map`, and a scan of every entry to find a key by its value.

```js
const assert = require('node:assert/strict');

class TwoWayDictionary {
  constructor() {
    this.valueOfKey = new Map();
  }

  put(key, value) {
    for (const [otherKey, otherValue] of this.valueOfKey) {
      if (otherValue === value && otherKey !== key) {
        return false;
      }
    }
    this.valueOfKey.set(key, value);
    return true;
  }

  getValue(key) {
    return this.valueOfKey.get(key);
  }

  getKey(value) {
    for (const [key, storedValue] of this.valueOfKey) {
      if (storedValue === value) {
        return key;
      }
    }
    return undefined;
  }

  removeKey(key) {
    return this.valueOfKey.delete(key);
  }

  size() {
    return this.valueOfKey.size;
  }
}

const dict = new TwoWayDictionary();
assert.equal(dict.put('cat', 'gato'), true);
assert.equal(dict.put('bird', 'gato'), false);
assert.equal(dict.put('cat', 'minino'), true);
assert.equal(dict.getKey('gato'), undefined);
assert.equal(dict.getValue('cat'), 'minino');
assert.equal(dict.removeKey('cat'), true);
assert.equal(dict.size(), 0);
assert.equal(dict.removeKey('cat'), false); // edge case: unknown key
assert.equal(dict.put('zero', 0), true); // additional test: a value of 0 is a real value
assert.equal(dict.getKey(0), 'zero');
console.log('Solution 42: all tests passed (one Map)');
```

**Approach:** One map from key to value. Looking up by value, and checking that a value is free, both scan all entries.

**Dry run:** `put('bird', 'gato')` when `cat` owns `gato`.

| entry visited | `otherValue === 'gato'`? | `otherKey !== 'bird'`? | result |
|---|---|---|---|
| `cat` -> `gato` | yes | yes | return `false` |

**Time complexity:** `put` and `getKey` are O(n) for n pairs; the other methods are O(1). **Space complexity:** O(n).

**Edge cases:** Removing an unknown key returns `false`. A value of `0` works because the code compares, never tests truthiness.

**Additional test:** `put('zero', 0)` then `getKey(0)` gives `'zero'` (also asserted above).

#### Improved approach: a Map in each direction

```js
const assert = require('node:assert/strict');

class TwoWayDictionary {
  constructor() {
    this.valueOfKey = new Map(); // key -> value
    this.keyOfValue = new Map(); // value -> key; always the mirror image of the first map
  }

  put(key, value) {
    if (this.keyOfValue.has(value) && this.keyOfValue.get(value) !== key) {
      return false; // another key already owns this value
    }
    if (this.valueOfKey.has(key)) {
      this.keyOfValue.delete(this.valueOfKey.get(key)); // release the old value
    }
    this.valueOfKey.set(key, value);
    this.keyOfValue.set(value, key);
    return true;
  }

  getValue(key) {
    return this.valueOfKey.get(key);
  }

  getKey(value) {
    return this.keyOfValue.get(value);
  }

  removeKey(key) {
    if (!this.valueOfKey.has(key)) {
      return false;
    }
    this.keyOfValue.delete(this.valueOfKey.get(key));
    this.valueOfKey.delete(key);
    return true;
  }

  size() {
    return this.valueOfKey.size;
  }
}

const dict = new TwoWayDictionary();
assert.equal(dict.put('cat', 'gato'), true);
assert.equal(dict.put('bird', 'gato'), false);
assert.equal(dict.put('cat', 'minino'), true);
assert.equal(dict.getKey('gato'), undefined);
assert.equal(dict.getValue('cat'), 'minino');
assert.equal(dict.removeKey('cat'), true);
assert.equal(dict.size(), 0);
assert.equal(dict.removeKey('cat'), false);
assert.equal(dict.put('zero', 0), true);
assert.equal(dict.getKey(0), 'zero');
assert.equal(dict.put('zero', 0), true); // storing the same pair again is allowed
assert.equal(dict.size(), 1);
console.log('Solution 42: all tests passed (two Maps)');
```

**Dry run of the improved approach:**

| call | `valueOfKey` | `keyOfValue` | result |
|---|---|---|---|
| `put('cat', 'gato')` | cat: gato | gato: cat | `true` |
| `put('bird', 'gato')` | unchanged | unchanged | `false`, `gato` is owned by `cat` |
| `put('cat', 'minino')` | cat: minino | minino: cat (`gato` deleted first) | `true` |
| `getKey('gato')` | | | `undefined` |
| `removeKey('cat')` | empty | empty | `true` |

**Time complexity of the improved approach:** every method is O(1) on average. **Space complexity of the improved approach:** O(n), with two entries per pair.

**Trade-offs:** The price of fast reverse lookup is a duty to keep both maps identical after every change. Each method that changes one map must change the other, which is why `put` deletes the old value first.

### Solution 43: Repeating Decimal Digits

The brute-force idea comes first: keep the remainders in an array and search it for a repeat.

```js
const assert = require('node:assert/strict');

function fractionToDecimal(numerator, denominator) {
  const wholePart = Math.floor(numerator / denominator);
  let remainder = numerator % denominator;
  if (remainder === 0) {
    return String(wholePart);
  }
  let digits = '';
  const remainders = []; // remainders[i] is the remainder just before digit i was produced
  while (remainder !== 0) {
    const start = remainders.indexOf(remainder); // scans the whole array
    if (start !== -1) {
      return wholePart + '.' + digits.slice(0, start) + '(' + digits.slice(start) + ')';
    }
    remainders.push(remainder);
    remainder *= 10;
    digits += Math.floor(remainder / denominator);
    remainder %= denominator;
  }
  return wholePart + '.' + digits;
}

assert.equal(fractionToDecimal(1, 6), '0.1(6)');
assert.equal(fractionToDecimal(22, 7), '3.(142857)');
assert.equal(fractionToDecimal(4, 2), '2');
assert.equal(fractionToDecimal(1, 8), '0.125');
assert.equal(fractionToDecimal(0, 5), '0');
assert.equal(fractionToDecimal(1, 90), '0.0(1)'); // additional test: the repeat starts after a leading zero
console.log('Solution 43: all tests passed (array search)');
```

**Approach:** Long division. Each step turns the remainder into the next digit and a new remainder. If the new remainder is one already seen, the digits from its first position onward repeat.

**Dry run:** `1 / 6`.

| step | remainder before | seen before? | digit | remainder after | `digits` |
|---|---|---|---|---|---|
| 1 | 1 | no, store | 1 | 4 | `1` |
| 2 | 4 | no, store | 6 | 4 | `16` |
| 3 | 4 | yes, at position 1 | | | `0.1(6)` |

**Time complexity:** O(d²) in the worst case, where d is the denominator: there are at most d different remainders, and `indexOf` scans up to d of them each time. **Space complexity:** O(d).

**Edge cases:** A zero numerator or an exact division returns only the whole part. A decimal that ends, like `1 / 8`, reaches remainder 0 before any repeat.

**Additional test:** `fractionToDecimal(1, 90)` is `'0.0(1)'` (also asserted above).

#### Improved approach: a Map from remainder to position

```js
const assert = require('node:assert/strict');

function fractionToDecimal(numerator, denominator) {
  const wholePart = Math.floor(numerator / denominator);
  let remainder = numerator % denominator;
  if (remainder === 0) {
    return String(wholePart);
  }
  let digits = '';
  const positionOf = new Map(); // remainder -> position in digits where it was first about to be used
  while (remainder !== 0) {
    if (positionOf.has(remainder)) {
      const start = positionOf.get(remainder);
      return wholePart + '.' + digits.slice(0, start) + '(' + digits.slice(start) + ')';
    }
    positionOf.set(remainder, digits.length);
    remainder *= 10;
    digits += Math.floor(remainder / denominator);
    remainder %= denominator;
  }
  return wholePart + '.' + digits;
}

assert.equal(fractionToDecimal(1, 6), '0.1(6)');
assert.equal(fractionToDecimal(22, 7), '3.(142857)');
assert.equal(fractionToDecimal(4, 2), '2');
assert.equal(fractionToDecimal(1, 8), '0.125');
assert.equal(fractionToDecimal(0, 5), '0');
assert.equal(fractionToDecimal(1, 90), '0.0(1)');
assert.equal(fractionToDecimal(1, 3), '0.(3)');
console.log('Solution 43: all tests passed (Map of remainders)');
```

**Dry run of the improved approach:** `1 / 90`.

| step | remainder before | in `positionOf`? | digit | remainder after | `digits` |
|---|---|---|---|---|---|
| 1 | 1 | no, store 1 -> 0 | 0 | 10 | `0` |
| 2 | 10 | no, store 10 -> 1 | 1 | 10 | `01` |
| 3 | 10 | yes, position 1 | | | `0.` + `0` + `(1)` |

**Time complexity of the improved approach:** O(d) steps on average, since a remainder is always smaller than the denominator d and so at most d steps pass before one repeats. **Space complexity of the improved approach:** O(d).

**Trade-offs:** The Map replaces an O(d) scan with an O(1) lookup, so the whole division is linear in d. The idea, "a state that comes back means a cycle", is the same one used for repeated values in a number sequence.

### Solution 44: Versioned Settings Store

The brute-force idea comes first: one flat list of all changes, scanned in full for each question.

```js
const assert = require('node:assert/strict');

class VersionedStore {
  constructor() {
    this.records = []; // every change of every key
  }

  set(key, value, time) {
    this.records.push({ key, value, time });
  }

  get(key, time) {
    let best = null;
    for (const record of this.records) {
      if (record.key === key && record.time <= time) {
        if (best === null || record.time > best.time) {
          best = record;
        }
      }
    }
    return best === null ? null : best.value;
  }
}

const store = new VersionedStore();
store.set('theme', 'light', 1);
store.set('theme', 'dark', 5);
store.set('lang', 'en', 3);
assert.equal(store.get('theme', 4), 'light');
assert.equal(store.get('theme', 5), 'dark');
assert.equal(store.get('theme', 0), null);
assert.equal(store.get('font', 9), null);
assert.equal(store.get('lang', 100), 'en'); // additional test: a time long after the last change
console.log('Solution 44: all tests passed (flat list)');
```

**Approach:** Look at every record, ignore other keys and later times, and keep the record with the largest time.

**Dry run:** `get('theme', 4)`.

| record | right key? | time <= 4? | `best` after |
|---|---|---|---|
| theme, light, 1 | yes | yes | time 1 |
| theme, dark, 5 | yes | no | time 1 |
| lang, en, 3 | no | | time 1 |

The answer is `'light'`.

**Time complexity:** `get` is O(r) for r records in total, `set` is O(1). **Space complexity:** O(r).

**Edge cases:** An unknown key and a time before the first change both return `null`.

**Additional test:** `get('lang', 100)` is `'en'` (also asserted above).

#### Improved approach: a list per key and a halving search

```js
const assert = require('node:assert/strict');

class VersionedStore {
  constructor() {
    this.historyOf = new Map(); // key -> records { time, value }, already in time order
  }

  set(key, value, time) {
    if (!this.historyOf.has(key)) {
      this.historyOf.set(key, []);
    }
    this.historyOf.get(key).push({ time, value });
  }

  get(key, time) {
    const history = this.historyOf.get(key);
    if (history === undefined) {
      return null;
    }
    let low = 0;
    let high = history.length - 1;
    let answer = -1; // position of the latest record at or before `time`
    while (low <= high) {
      const middle = Math.floor((low + high) / 2);
      if (history[middle].time <= time) {
        answer = middle;
        low = middle + 1; // a later record might still qualify
      } else {
        high = middle - 1;
      }
    }
    return answer === -1 ? null : history[answer].value;
  }
}

const store = new VersionedStore();
store.set('theme', 'light', 1);
store.set('theme', 'dark', 5);
store.set('lang', 'en', 3);
assert.equal(store.get('theme', 4), 'light');
assert.equal(store.get('theme', 5), 'dark');
assert.equal(store.get('theme', 0), null);
assert.equal(store.get('font', 9), null);
assert.equal(store.get('lang', 100), 'en');
store.set('theme', 'blue', 9);
store.set('theme', 'red', 12);
assert.equal(store.get('theme', 11), 'blue');
console.log('Solution 44: all tests passed (Map of histories)');
```

**Dry run of the improved approach:** `get('theme', 4)`, history `[{1, light}, {5, dark}]`.

| low | high | middle | `history[middle].time` | action | `answer` |
|---|---|---|---|---|---|
| 0 | 1 | 0 | 1 | `1 <= 4`, go right: `low = 1` | 0 |
| 1 | 1 | 1 | 5 | `5 > 4`, `high = 0` | 0 |
| 1 | 0 | | | loop ends | 0 |

The answer is `'light'`.

**Time complexity of the improved approach:** `set` is O(1) on average; `get` is O(log h), where h is the number of changes of that one key. **Space complexity of the improved approach:** O(r) for all records.

**Trade-offs:** The Map jumps straight to one key's history, and sorted times allow the halving search. This only works because `set` is called with increasing times per key: out-of-order times would need a sort or an insertion at the right place.

### Solution 45: Duplicate Files by Content

The brute-force idea comes first: list every file, then compare each file with all the later ones.

```js
const assert = require('node:assert/strict');

function readFiles(directoryLines) {
  const files = [];
  for (const line of directoryLines) {
    const parts = line.split(' ');
    for (let index = 1; index < parts.length; index += 1) {
      const open = parts[index].indexOf('(');
      files.push({
        path: parts[0] + '/' + parts[index].slice(0, open),
        content: parts[index].slice(open + 1, parts[index].length - 1),
      });
    }
  }
  return files;
}

function findDuplicateFiles(directoryLines) {
  const files = readFiles(directoryLines);
  const grouped = files.map(() => false); // true once a file has joined a group
  const answer = [];
  for (let first = 0; first < files.length; first += 1) {
    if (!grouped[first]) {
      const group = [files[first].path];
      for (let second = first + 1; second < files.length; second += 1) {
        if (files[second].content === files[first].content) {
          group.push(files[second].path);
          grouped[second] = true;
        }
      }
      if (group.length > 1) {
        answer.push(group);
      }
    }
  }
  return answer;
}

const lines = ['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root 4.txt(efgh)'];
assert.deepEqual(findDuplicateFiles(lines), [['root/a/1.txt', 'root/c/3.txt'], ['root/a/2.txt', 'root/4.txt']]);
assert.deepEqual(findDuplicateFiles(['root/a 1.txt(x) 2.txt(y)']), []);
assert.deepEqual(findDuplicateFiles([]), []);
assert.deepEqual(findDuplicateFiles(['r a.txt() b.txt()']), [['r/a.txt', 'r/b.txt']]); // additional test: empty content
console.log('Solution 45: all tests passed (pairwise)');
```

**Approach:** Parse each line into `{ path, content }` records. Then, for each file not yet in a group, collect all later files with equal content.

**Dry run:** the files in the example, as `path: content`.

| first | file | later matches | group | `answer` |
|---|---|---|---|---|
| 0 | `root/a/1.txt`: abcd | `root/c/3.txt` | 2 paths | 1 group |
| 1 | `root/a/2.txt`: efgh | `root/4.txt` | 2 paths | 2 groups |
| 2 | `root/c/3.txt` | already grouped | skipped | 2 groups |
| 3 | `root/4.txt` | already grouped | skipped | 2 groups |

**Time complexity:** O(n² · k) for n files whose contents have length at most k. **Space complexity:** O(n) auxiliary for the records and flags.

**Edge cases:** Unique contents give `[]`. An empty content is still a valid group key.

**Additional test:** `['r a.txt() b.txt()']` gives `[['r/a.txt', 'r/b.txt']]` (also asserted above).

#### Improved approach: group paths by content in a Map

```js
const assert = require('node:assert/strict');

function findDuplicateFiles(directoryLines) {
  const pathsByContent = new Map(); // content -> every path that holds it
  for (const line of directoryLines) {
    const parts = line.split(' '); // parts[0] is the folder, the rest are name(content)
    const folder = parts[0];
    for (let index = 1; index < parts.length; index += 1) {
      const file = parts[index];
      const open = file.indexOf('(');
      const name = file.slice(0, open);
      const content = file.slice(open + 1, file.length - 1);
      if (!pathsByContent.has(content)) {
        pathsByContent.set(content, []);
      }
      pathsByContent.get(content).push(folder + '/' + name);
    }
  }
  return [...pathsByContent.values()].filter((paths) => paths.length > 1);
}

const lines = ['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root 4.txt(efgh)'];
assert.deepEqual(findDuplicateFiles(lines), [['root/a/1.txt', 'root/c/3.txt'], ['root/a/2.txt', 'root/4.txt']]);
assert.deepEqual(findDuplicateFiles(['root/a 1.txt(x) 2.txt(y)']), []);
assert.deepEqual(findDuplicateFiles([]), []);
assert.deepEqual(findDuplicateFiles(['r a.txt() b.txt()']), [['r/a.txt', 'r/b.txt']]);
assert.deepEqual(findDuplicateFiles(['x p.txt(1)', 'y p.txt(1)', 'z q.txt(1)']), [['x/p.txt', 'y/p.txt', 'z/q.txt']]);
console.log('Solution 45: all tests passed (Map by content)');
```

**Dry run of the improved approach:** the example lines.

| file | folder | name | content | `pathsByContent` after |
|---|---|---|---|---|
| `1.txt(abcd)` | `root/a` | `1.txt` | `abcd` | abcd: [`root/a/1.txt`] |
| `2.txt(efgh)` | `root/a` | `2.txt` | `efgh` | adds efgh: [`root/a/2.txt`] |
| `3.txt(abcd)` | `root/c` | `3.txt` | `abcd` | abcd gets `root/c/3.txt` |
| `4.txt(efgh)` | `root` | `4.txt` | `efgh` | efgh gets `root/4.txt` |

Both lists have two paths, so both are kept.

**Time complexity of the improved approach:** O(n · k) on average for n files with contents of length at most k: each file is parsed once and hashed once. **Space complexity of the improved approach:** O(n · k) for the stored contents and paths.

**Trade-offs:** The whole work is the choice of the key: the content text. Real tools compare file size first and hash the content (a short fingerprint) so they never hold large contents in memory.

### Solution 46: Find Duplicate Subtrees

The brute-force idea comes first: list the nodes in post-order and compare each node with every earlier node.

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function sameTree(first, second) {
  if (first === null || second === null) {
    return first === second; // both missing is a match, one missing is not
  }
  return first.value === second.value
    && sameTree(first.left, second.left)
    && sameTree(first.right, second.right);
}

function collectPostOrder(node, nodes) {
  if (node === null) {
    return;
  }
  collectPostOrder(node.left, nodes);
  collectPostOrder(node.right, nodes);
  nodes.push(node);
}

function findDuplicateSubtrees(root) {
  const nodes = [];
  collectPostOrder(root, nodes);
  const duplicates = [];
  for (let index = 0; index < nodes.length; index += 1) {
    let earlierCopies = 0;
    for (let earlier = 0; earlier < index; earlier += 1) {
      if (sameTree(nodes[earlier], nodes[index])) {
        earlierCopies += 1;
      }
    }
    if (earlierCopies === 1) {
      duplicates.push(nodes[index]); // this is the second copy of its shape
    }
  }
  return duplicates;
}

const leftFour = new TreeNode(4);
const innerFour = new TreeNode(4);
const innerTwo = new TreeNode(2, innerFour);
const rightFour = new TreeNode(4);
const root = new TreeNode(1, new TreeNode(2, leftFour), new TreeNode(3, innerTwo, rightFour));
const found = findDuplicateSubtrees(root);
assert.equal(found.length, 2);
assert.equal(found[0], innerFour);
assert.equal(found[1], innerTwo);
assert.deepEqual(findDuplicateSubtrees(null), []);
const mirrored = new TreeNode(1, new TreeNode(2, new TreeNode(3)), new TreeNode(2, null, new TreeNode(3)));
assert.deepEqual(findDuplicateSubtrees(mirrored).map((node) => node.value), [3]); // additional test: the two 2s differ in shape
console.log('Solution 46: all tests passed (pairwise)');
```

**Approach:** Put all nodes in post-order, then compare each node with every earlier node using a recursive `sameTree`. A node with exactly one identical earlier node is the second copy, so it is reported.

**Dry run:** the nodes in post-order are `leftFour`, `leftTwo`, `innerFour`, `innerTwo`, `rightFour`, `3`, `1`.

| node | identical earlier nodes | action |
|---|---|---|
| `leftFour` (4) | 0 | none |
| `leftTwo` (2 with left 4) | 0 | none |
| `innerFour` (4) | 1 | report |
| `innerTwo` (2 with left 4) | 1 | report |
| `rightFour` (4) | 2 | none |
| `3`, `1` | 0 | none |

**Time complexity:** O(n³) worst case for n nodes: about n² / 2 pairs, and one comparison may visit O(n) nodes. **Space complexity:** O(n) auxiliary for the list of nodes and the recursion.

**Edge cases:** An empty tree returns `[]`. A leaf is also a subtree, so equal leaves are duplicates.

**Additional test:** two `2` nodes with their `3` on different sides are not identical; only the leaf `3` is reported (also asserted above).

#### Improved approach: a text key for every subtree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function findDuplicateSubtrees(root) {
  const countOfKey = new Map(); // subtree text -> how many times it has been met
  const duplicates = [];

  function keyOf(node) {
    if (node === null) {
      return '#'; // a marker, so one-child shapes differ from each other
    }
    const key = '(' + keyOf(node.left) + ' ' + node.value + ' ' + keyOf(node.right) + ')';
    const timesBefore = countOfKey.get(key) ?? 0;
    countOfKey.set(key, timesBefore + 1);
    if (timesBefore === 1) {
      duplicates.push(node); // just became the second copy: report once
    }
    return key;
  }

  keyOf(root);
  return duplicates;
}

const leftFour = new TreeNode(4);
const innerFour = new TreeNode(4);
const innerTwo = new TreeNode(2, innerFour);
const rightFour = new TreeNode(4);
const root = new TreeNode(1, new TreeNode(2, leftFour), new TreeNode(3, innerTwo, rightFour));
const found = findDuplicateSubtrees(root);
assert.equal(found.length, 2);
assert.equal(found[0], innerFour);
assert.equal(found[1], innerTwo);
assert.deepEqual(findDuplicateSubtrees(null), []);
const mirrored = new TreeNode(1, new TreeNode(2, new TreeNode(3)), new TreeNode(2, null, new TreeNode(3)));
assert.deepEqual(findDuplicateSubtrees(mirrored).map((node) => node.value), [3]);
assert.deepEqual(findDuplicateSubtrees(new TreeNode(9)), []);
console.log('Solution 46: all tests passed (subtree keys)');
```

**Dry run of the improved approach:** the same tree, in the order `keyOf` finishes each node.

| node | key | count after | action |
|---|---|---|---|
| `leftFour` | `(# 4 #)` | 1 | none |
| `leftTwo` | `((# 4 #) 2 #)` | 1 | none |
| `innerFour` | `(# 4 #)` | 2 | report |
| `innerTwo` | `((# 4 #) 2 #)` | 2 | report |
| `rightFour` | `(# 4 #)` | 3 | none |
| `3` | `(((# 4 #) 2 #) 3 (# 4 #))` | 1 | none |

The root `1` has a key that appears once. The result holds the nodes with values 4 and 2.

**Time complexity of the improved approach:** O(n · h) for n nodes where each key is as long as its subtree; in a tall chain of n nodes this becomes O(n²). **Space complexity of the improved approach:** O(n · h) for the keys, plus O(h) for the recursion, where h is the height.

**Trade-offs:** Handing each new shape a small whole-number id (a Map from `leftId, value, rightId` to its id) keeps every key short and makes the whole walk O(n). The text key is easier to read and to debug, so it is the better first version.

### Solution 47: Smallest Missing Positive

The brute-force idea comes first: test 1, 2, 3, and so on, scanning the array for each candidate.

```js
const assert = require('node:assert/strict');

function smallestMissingPositive(numbers) {
  let candidate = 1;
  while (numbers.includes(candidate)) { // a scan of the whole array
    candidate += 1;
  }
  return candidate;
}

assert.equal(smallestMissingPositive([3, 4, -1, 1]), 2);
assert.equal(smallestMissingPositive([1, 2, 0]), 3);
assert.equal(smallestMissingPositive([]), 1);
assert.equal(smallestMissingPositive([7, 8, 9]), 1);
assert.equal(smallestMissingPositive([1, 1, 1]), 2); // additional test: duplicates
console.log('Solution 47: all tests passed (brute force)');
```

**Approach:** Start at 1 and move up while the candidate is found in the array. The first candidate not found is the answer.

**Dry run:** `[3, 4, -1, 1]`.

| candidate | found in the array? | action |
|---|---|---|
| 1 | yes, at position 3 | move to 2 |
| 2 | no | return 2 |

**Time complexity:** O(n²) for n numbers: up to n + 1 candidates, each searched in O(n). **Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array and an array without 1 both return 1. The loop stops by `n + 1` at the latest, because n entries hold at most n different positive numbers.

**Additional test:** `[1, 1, 1]` gives `2` (also asserted above).

#### Improved approach: a Set of the numbers

```js
const assert = require('node:assert/strict');

function smallestMissingPositive(numbers) {
  const present = new Set(numbers);
  let candidate = 1;
  while (present.has(candidate)) {
    candidate += 1; // at most numbers.length steps before a gap is found
  }
  return candidate;
}

assert.equal(smallestMissingPositive([3, 4, -1, 1]), 2);
assert.equal(smallestMissingPositive([1, 2, 0]), 3);
assert.equal(smallestMissingPositive([]), 1);
assert.equal(smallestMissingPositive([7, 8, 9]), 1);
assert.equal(smallestMissingPositive([1, 1, 1]), 2);
assert.equal(smallestMissingPositive([1000000000, 1]), 2);
assert.equal(smallestMissingPositive([2, 3, 4]), 1);
console.log('Solution 47: all tests passed (Set)');
```

**Dry run of the improved approach:** `[1, 2, 0]`.

| candidate | `present` has it? | action |
|---|---|---|
| 1 | yes | move to 2 |
| 2 | yes | move to 3 |
| 3 | no | return 3 |

**Time complexity of the improved approach:** O(n) on average: building the Set is n inserts, and the loop makes at most n + 1 lookups. **Space complexity of the improved approach:** O(n) for the Set.

**Trade-offs:** The bound on the answer is what keeps the loop short even with numbers like 1000000000. It is possible to use O(1) extra space by moving each number `v` between 1 and n to position `v - 1` inside the array, but that changes the input and is harder to get right, so reach for the Set first.

### Solution 48: Prefix and Suffix Lookup

The brute-force idea comes first: keep the words and scan them from the end on each query.

```js
const assert = require('node:assert/strict');

class WordFilter {
  constructor(words) {
    this.words = words;
  }

  find(prefix, suffix) {
    for (let index = this.words.length - 1; index >= 0; index -= 1) {
      const word = this.words[index];
      if (word.startsWith(prefix) && word.endsWith(suffix)) {
        return index; // scanning from the end finds the largest index first
      }
    }
    return -1;
  }
}

const filter = new WordFilter(['apple', 'ape', 'apply']);
assert.equal(filter.find('ap', 'le'), 0);
assert.equal(filter.find('ap', ''), 2);
assert.equal(filter.find('', 'e'), 1);
assert.equal(filter.find('b', ''), -1);
assert.equal(new WordFilter(['ab']).find('abc', ''), -1); // additional test: prefix longer than the word
console.log('Solution 48: all tests passed (scan)');
```

**Approach:** Check the words from the last to the first and return the first one that has both the prefix and the suffix.

**Dry run:** `find('ap', 'le')`.

| index | word | starts with `ap`? | ends with `le`? | result |
|---|---|---|---|---|
| 2 | `apply` | yes | no | continue |
| 1 | `ape` | yes | no | continue |
| 0 | `apple` | yes | yes | return 0 |

**Time complexity:** The constructor is O(1); each `find` is O(n · L) for n words of at most L letters. **Space complexity:** O(1) auxiliary (the words are shared with the caller).

**Edge cases:** Nothing matches: return `-1`. Empty prefix and suffix match every word, so the last index is returned.

**Additional test:** `new WordFilter(['ab']).find('abc', '')` is `-1` (also asserted above).

#### Improved approach: precompute every prefix and suffix pair

```js
const assert = require('node:assert/strict');

class WordFilter {
  constructor(words) {
    this.indexOfKey = new Map(); // 'prefix#suffix' -> largest index of a word with both
    for (let index = 0; index < words.length; index += 1) {
      const word = words[index];
      for (let prefixLength = 0; prefixLength <= word.length; prefixLength += 1) {
        for (let suffixStart = 0; suffixStart <= word.length; suffixStart += 1) {
          const key = word.slice(0, prefixLength) + '#' + word.slice(suffixStart);
          this.indexOfKey.set(key, index); // a later word overwrites an earlier one
        }
      }
    }
  }

  find(prefix, suffix) {
    return this.indexOfKey.get(prefix + '#' + suffix) ?? -1; // ?? keeps a stored index of 0
  }
}

const filter = new WordFilter(['apple', 'ape', 'apply']);
assert.equal(filter.find('ap', 'le'), 0);
assert.equal(filter.find('ap', ''), 2);
assert.equal(filter.find('', 'e'), 1);
assert.equal(filter.find('b', ''), -1);
assert.equal(new WordFilter(['ab']).find('abc', ''), -1);
assert.equal(filter.find('', ''), 2);
assert.equal(new WordFilter(['a']).find('a', 'a'), 0);
console.log('Solution 48: all tests passed (precomputed keys)');
```

**Dry run of the improved approach:** four of the keys, as the words `apple` (0), `ape` (1), `apply` (2) are added.

| key | after `apple` | after `ape` | after `apply` | `find` result |
|---|---|---|---|---|
| `ap#` | 0 | 1 | 2 | 2 |
| `ap#e` | 0 | 1 | 1 (not a key of `apply`) | 1 |
| `ap#le` | 0 | 0 | 0 | 0 |
| `b#` | none | none | none | -1 |

A word of length L adds `(L + 1) * (L + 1)` keys, for example 36 for `apple`.

**Time complexity of the improved approach:** The constructor is O(n · L³): `(L + 1)²` keys per word, each cut and hashed in O(L). Each `find` is O(L). **Space complexity of the improved approach:** O(n · L³) characters for the keys.

**Trade-offs:** Work moves from every query to one setup. With few queries the scan is cheaper overall; with thousands of queries on short words the precomputed table wins. The cost is bounded here because words have at most 7 letters.

### Solution 49: Frequently Bought Together

The brute-force idea comes first: for every pair of items, count the baskets that hold both.

```js
const assert = require('node:assert/strict');

function compareRows(left, right) {
  if (left[2] !== right[2]) {
    return right[2] - left[2]; // higher count first
  }
  if (left[0] !== right[0]) {
    return left[0] < right[0] ? -1 : 1;
  }
  if (left[1] !== right[1]) {
    return left[1] < right[1] ? -1 : 1;
  }
  return 0;
}

function frequentPairs(baskets, minimumBaskets) {
  const items = [];
  for (const basket of baskets) {
    for (const item of basket) {
      if (!items.includes(item)) {
        items.push(item);
      }
    }
  }
  items.sort();
  const rows = [];
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      let count = 0;
      for (const basket of baskets) {
        if (basket.includes(items[first]) && basket.includes(items[second])) {
          count += 1;
        }
      }
      if (count >= minimumBaskets) {
        rows.push([items[first], items[second], count]);
      }
    }
  }
  return rows.sort(compareRows);
}

const baskets = [['milk', 'bread', 'milk'], ['milk', 'bread', 'eggs'], ['milk', 'bread'], ['eggs', 'milk']];
assert.deepEqual(frequentPairs(baskets, 2), [['bread', 'milk', 3], ['eggs', 'milk', 2]]);
assert.deepEqual(frequentPairs([['tea']], 1), []);
assert.deepEqual(frequentPairs([], 1), []);
assert.deepEqual(frequentPairs([['b', 'a'], ['b', 'a'], ['c', 'a'], ['c', 'a']], 2), [['a', 'b', 2], ['a', 'c', 2]]); // additional test: tied counts
console.log('Solution 49: all tests passed (brute force)');
```

**Approach:** Collect the distinct items, then for each pair of items scan all baskets and count the ones holding both. `includes` ignores repeated copies within a basket.

**Dry run:** the pair `bread`, `milk` over the four baskets.

| basket | has `bread`? | has `milk`? | `count` |
|---|---|---|---|
| 1 | yes | yes | 1 |
| 2 | yes | yes | 2 |
| 3 | yes | yes | 3 |
| 4 | no | yes | 3 |

**Time complexity:** O(u² · b · m) for u distinct items, b baskets and at most m items per basket. **Space complexity:** O(u) auxiliary, plus the output rows.

**Edge cases:** No baskets, or baskets with one item, give `[]`. Ties in count are ordered by the item names.

**Additional test:** equal counts for `a|b` and `a|c` come out in name order (also asserted above).

#### Improved approach: count pair keys basket by basket

```js
const assert = require('node:assert/strict');

function compareRows(left, right) {
  if (left[2] !== right[2]) {
    return right[2] - left[2];
  }
  if (left[0] !== right[0]) {
    return left[0] < right[0] ? -1 : 1;
  }
  if (left[1] !== right[1]) {
    return left[1] < right[1] ? -1 : 1;
  }
  return 0;
}

function frequentPairs(baskets, minimumBaskets) {
  const countOfPair = new Map(); // 'first|second' -> number of baskets holding both
  for (const basket of baskets) {
    const items = [...new Set(basket)].sort(); // one copy of each item, in a fixed order
    for (let first = 0; first < items.length; first += 1) {
      for (let second = first + 1; second < items.length; second += 1) {
        const key = items[first] + '|' + items[second];
        countOfPair.set(key, (countOfPair.get(key) ?? 0) + 1);
      }
    }
  }
  const rows = [];
  for (const [key, count] of countOfPair) {
    if (count >= minimumBaskets) {
      const [first, second] = key.split('|');
      rows.push([first, second, count]);
    }
  }
  return rows.sort(compareRows);
}

const baskets = [['milk', 'bread', 'milk'], ['milk', 'bread', 'eggs'], ['milk', 'bread'], ['eggs', 'milk']];
assert.deepEqual(frequentPairs(baskets, 2), [['bread', 'milk', 3], ['eggs', 'milk', 2]]);
assert.deepEqual(frequentPairs([['tea']], 1), []);
assert.deepEqual(frequentPairs([], 1), []);
assert.deepEqual(frequentPairs([['b', 'a'], ['b', 'a'], ['c', 'a'], ['c', 'a']], 2), [['a', 'b', 2], ['a', 'c', 2]]);
assert.deepEqual(frequentPairs(baskets, 4), []);
console.log('Solution 49: all tests passed (pair keys)');
```

**Dry run of the improved approach:** the four baskets.

| basket | distinct, sorted | pairs counted | `countOfPair` after |
|---|---|---|---|
| 1 | bread, milk | bread\|milk | bread\|milk 1 |
| 2 | bread, eggs, milk | bread\|eggs, bread\|milk, eggs\|milk | bread\|milk 2, bread\|eggs 1, eggs\|milk 1 |
| 3 | bread, milk | bread\|milk | bread\|milk 3 |
| 4 | eggs, milk | eggs\|milk | eggs\|milk 2 |

With a minimum of 2, the rows `bread|milk` (3) and `eggs|milk` (2) are kept and sorted.

**Time complexity of the improved approach:** O(b · m² + p log p), for b baskets of at most m items and p pairs kept: each basket makes at most `m(m - 1)/2` keys. **Space complexity of the improved approach:** O(p_all) for every distinct pair seen, which is never more than the pairs that really occur.

**Trade-offs:** When baskets are small (at most 20 items) and the shop has thousands of items, this is far cheaper than testing every pair of items. For huge baskets the number of pairs per basket grows with the square of its size.

### Solution 50: Most Points on One Line

The brute-force idea comes first: for every pair of points, count how many points lie on the line through them.

```js
const assert = require('node:assert/strict');

function maxPointsOnLine(points) {
  if (points.length <= 2) {
    return points.length;
  }
  let best = 2;
  for (let first = 0; first < points.length; first += 1) {
    for (let second = first + 1; second < points.length; second += 1) {
      const dx = points[second][0] - points[first][0];
      const dy = points[second][1] - points[first][1];
      let onLine = 0;
      for (const [x, y] of points) {
        // (x, y) is on the line when its direction from `first` is parallel to (dx, dy)
        if (dx * (y - points[first][1]) === dy * (x - points[first][0])) {
          onLine += 1;
        }
      }
      if (onLine > best) {
        best = onLine;
      }
    }
  }
  return best;
}

assert.equal(maxPointsOnLine([[1, 1], [2, 2], [3, 3]]), 3);
assert.equal(maxPointsOnLine([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]), 4);
assert.equal(maxPointsOnLine([[7, 7]]), 1);
assert.equal(maxPointsOnLine([]), 0);
assert.equal(maxPointsOnLine([[2, 1], [2, 5], [2, 9]]), 3); // additional test: a vertical line
console.log('Solution 50: all tests passed (brute force)');
```

**Approach:** Two points define a line. The cross-multiplication test `dx * (y - y1) === dy * (x - x1)` is true exactly when a third point is on that line, and it uses no division.

**Dry run:** `[[1, 1], [2, 2], [3, 3], [1, 2]]`, the pair of points 0 and 1.

| point | `dx * (y - 1)` | `dy * (x - 1)` | on the line? |
|---|---|---|---|
| `[1, 1]` | 0 | 0 | yes |
| `[2, 2]` | 1 | 1 | yes |
| `[3, 3]` | 2 | 2 | yes |
| `[1, 2]` | 1 | 0 | no |

So `onLine` is 3.

**Time complexity:** O(n³) for n points. **Space complexity:** O(1) auxiliary.

**Edge cases:** Zero, one or two points need no search. A vertical line works because there is no division.

**Additional test:** `[[2, 1], [2, 5], [2, 9]]` gives `3` (also asserted above).

#### Improved approach: count directions from each anchor

```js
const assert = require('node:assert/strict');

function greatestCommonDivisor(first, second) {
  let larger = Math.abs(first);
  let smaller = Math.abs(second);
  while (smaller !== 0) {
    const rest = larger % smaller;
    larger = smaller;
    smaller = rest;
  }
  return larger;
}

function directionKey(dx, dy) {
  const divisor = greatestCommonDivisor(dx, dy); // never 0, because the points are distinct
  let reducedX = dx / divisor;
  let reducedY = dy / divisor;
  if (reducedX < 0 || (reducedX === 0 && reducedY < 0)) {
    reducedX = 0 - reducedX; // (-1, -2) and (1, 2) must give one key
    reducedY = 0 - reducedY;
  }
  return reducedX + ',' + reducedY;
}

function maxPointsOnLine(points) {
  if (points.length <= 2) {
    return points.length;
  }
  let best = 1;
  for (let anchor = 0; anchor < points.length; anchor += 1) {
    const countOfDirection = new Map();
    let bestThroughAnchor = 0;
    for (let other = anchor + 1; other < points.length; other += 1) {
      const key = directionKey(points[other][0] - points[anchor][0], points[other][1] - points[anchor][1]);
      const count = (countOfDirection.get(key) ?? 0) + 1;
      countOfDirection.set(key, count);
      if (count > bestThroughAnchor) {
        bestThroughAnchor = count;
      }
    }
    if (bestThroughAnchor + 1 > best) {
      best = bestThroughAnchor + 1; // the anchor itself is one more point on the line
    }
  }
  return best;
}

assert.equal(maxPointsOnLine([[1, 1], [2, 2], [3, 3]]), 3);
assert.equal(maxPointsOnLine([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]), 4);
assert.equal(maxPointsOnLine([[7, 7]]), 1);
assert.equal(maxPointsOnLine([]), 0);
assert.equal(maxPointsOnLine([[2, 1], [2, 5], [2, 9]]), 3);
assert.equal(maxPointsOnLine([[1, 1], [2, 2], [3, 3], [1, 2]]), 3);
assert.equal(maxPointsOnLine([[0, 0], [1, 2], [-1, -2], [3, 1]]), 3);
console.log('Solution 50: all tests passed (directions)');
```

**Dry run of the improved approach:** `[[1, 1], [2, 2], [3, 3], [1, 2]]`, anchor `[1, 1]`.

| other | `dx`, `dy` | gcd | key | `countOfDirection` |
|---|---|---|---|---|
| `[2, 2]` | 1, 1 | 1 | `1,1` | `1,1`: 1 |
| `[3, 3]` | 2, 2 | 2 | `1,1` | `1,1`: 2 |
| `[1, 2]` | 0, 1 | 1 | `0,1` | `1,1`: 2, `0,1`: 1 |

The best line through this anchor has `2 + 1 = 3` points. The other anchors find at most 2.

**Time complexity of the improved approach:** O(n² log C) on average, where C is the largest coordinate difference: n anchors, up to n others each, and one gcd of O(log C) steps. **Space complexity of the improved approach:** O(n) for one anchor's map at a time.

**Trade-offs:** Looking only at points after the anchor is enough, because an earlier point on the same line was already its own anchor. Reduced integer directions avoid decimals, so there is no rounding error and no division by zero for vertical lines. The brute force is simpler but cubic.

