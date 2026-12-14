# Linear Search: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 2**
> **Prerequisites:** [Choosing the Right Data Structure](../../05-data-structures/11-choosing-data-structures/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write a linear search that reports where the target is, how many comparisons it took and what happened when it was missing.
- Scan forward, backward and from both ends, and choose the direction that lets the scan stop soonest.
- Find the first, the last and every occurrence in arrays, strings, arrays of objects and grids, and say what "first" means in a grid.
- Search by a rule, by a key, and with your own idea of "equal" (case-insensitive, within a tolerance).
- Count comparisons exactly and explain the best, worst and average case, including searches that sometimes miss.
- Write a sentinel search, restore the array and avoid its classic bug.
- Build small classes that search and keep statistics, and use comparison counts to see what a linear scan costs inside a larger design (sets, streams, many lookups).

## The concept in brief

A **linear search** tests the items one after another until the answer is known. A hit lets it stop early, but "not found" can only be said after every item has been tested. One test of one item against the target is one **comparison**. For `n` items the cost is 1 comparison at best, `n` at worst, and `(n + 1) / 2` on average when the target is present and equally likely to be anywhere. Searches for all matches, a count or a best value must see every item. A **sentinel** is a guard value that removes the "have I run off the end?" test. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
for (let index = 0; index < items.length; index++)         forward scan
for (let index = items.length - 1; index >= 0; index--)    backward scan: the first hit is the last occurrence
comparisons += 1;                                          counter: top of the loop body, before the test
rule(items[index])                                         call a rule; pass it to a function WITHOUT parentheses
```

| Question | Found | Not found |
|---|---|---|
| Is it there? | `true` | `false` |
| Where is it? | the index (0 is real) | `-1` |
| Which item? | the item | `undefined` or `null`, as the problem says |

- **Hand-write every scan.** Do not use `indexOf`, `includes`, `find`, `findIndex`, `some` or `every` to do the searching, and never `sort`. Loops, `push`, `pop`, `length`, `slice` and `Math` helpers are fine. Use a `Map` only where a problem says so.
- **Return the "not found" value after the loop**, never from an `else` inside it.
- **Compare results explicitly** (`=== -1`, `=== null`). Index `0` is a real answer.
- **Count a comparison once per item tested**, before the test, so a hit at position p costs p.
- Cost lines say what `n` is. Best, worst and average cases differ for searches, so name the case.
- Searching only reads data. Leave the input unchanged unless a problem says otherwise, and test that.
- Tests: `assert.equal` for numbers, strings, booleans, `null` and `undefined`; `assert.deepEqual` for arrays and objects. `assert.equal(result, items[2])` checks that the very same object came back.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: First Long Word

**Restate the task.** A spelling game wants the first word that has at least `minLength` letters. Write `firstLongWord(words, minLength)`, which returns `{ word, looks }`: the first such word (or `undefined`) and how many words were looked at.

**Inputs and output.** `words`: an array of strings (maybe empty). `minLength`: a whole number. Result: an object with the word and the count of looks.

**Solve it by hand first.** Take `['to', 'cat', 'puzzle', 'sun']` and `minLength = 4`. Look at `to`: 2 letters, no. `cat`: 3, no. `puzzle`: 6, yes, so the answer is `puzzle` after 3 looks, and `sun` is never looked at. With `minLength = 9` every word fails, so after 4 looks the answer is `undefined`. For an empty list there is nothing to look at: `undefined` after 0 looks.

**Plan in pseudocode.**

```text
looks = 0
for each index from the front:
    looks = looks + 1
    if words[index].length >= minLength: return the word and looks
return undefined and looks
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function firstLongWord(words, minLength) {
  let looks = 0;
  for (let index = 0; index < words.length; index++) {
    looks += 1;
    if (words[index].length >= minLength) {
      return { word: words[index], looks };
    }
  }
  return { word: undefined, looks };
}

const words = ['to', 'cat', 'puzzle', 'sun'];
assert.deepEqual(firstLongWord(words, 4), { word: 'puzzle', looks: 3 });
assert.deepEqual(firstLongWord(words, 9), { word: undefined, looks: 4 });
assert.deepEqual(firstLongWord([], 1), { word: undefined, looks: 0 });
console.log('firstLongWord works');
```

```output
firstLongWord works
```

**Trace of the first call.**

| Step | `index` | `words[index]` | Length at least 4? | `looks` afterwards |
|---|---|---|---|---|
| 1 | 0 | `'to'` | no (2) | 1 |
| 2 | 1 | `'cat'` | no (3) | 2 |
| 3 | 2 | `'puzzle'` | yes (6) | 3, then `return` |

**Why this shape?** The counter moves before the test so that the winning look is counted. The `return` inside the loop is the early exit. `{ word: undefined, looks }` after the loop is reached only after every word failed, so `looks` equals `words.length` there.

### Worked Example 2: Looks for a Whole Batch

**Restate the task.** A help desk checks several names against a list of members. Write `totalLooks(members, requests)`, which returns the **total** number of members looked at, adding up one counted search per request. A search stops at its first match.

**Inputs and output.** `members`: array of strings. `requests`: array of strings, each searched on its own. Result: one whole number.

**Solve it by hand first.** Members `['Ana', 'Ben', 'Cy']`, requests `['Ben', 'Zed', 'Ana']`. `Ben` is found on look 2. `Zed` is missing, so all 3 members are looked at. `Ana` is found on look 1. Total: 2 + 3 + 1 = 6.

**Plan in pseudocode.**

```text
total = 0
for each request:
    for each member from the front:
        total = total + 1
        if the member equals the request: stop this inner scan
return total
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function totalLooks(members, requests) {
  let total = 0;
  for (let requestIndex = 0; requestIndex < requests.length; requestIndex++) {
    for (let memberIndex = 0; memberIndex < members.length; memberIndex++) {
      total += 1;
      if (members[memberIndex] === requests[requestIndex]) {
        break;
      }
    }
  }
  return total;
}

const members = ['Ana', 'Ben', 'Cy'];
assert.equal(totalLooks(members, ['Ben', 'Zed', 'Ana']), 6);
assert.equal(totalLooks(members, []), 0);
assert.equal(totalLooks([], ['Ana']), 0);
console.log('totalLooks works');
```

```output
totalLooks works
```

**Trace of the first call.**

| Request | Members looked at | Looks | `total` afterwards |
|---|---|---|---|
| `'Ben'` | Ana, Ben | 2 | 2 |
| `'Zed'` | Ana, Ben, Cy | 3 | 5 |
| `'Ana'` | Ana | 1 | 6 |

**Why this shape?** Here `break` is right because it must leave only the inner loop: the outer loop still has more requests to serve. (In a grid search, where one hit ends everything, you would `return` instead.)

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C.5, D and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples, then work an example **by hand**: which items does the scan test, and where does it stop?
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check per example, including the "not found" case and the empty list.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table and its complexity lines.
4. **Tick the Practice status boxes** as you go.
5. **Counting convention.** Unless a problem says otherwise, "comparisons" or "looks" means the number of items (or cells, or characters) tested against the target or the rule.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Search Report | Beginner | the basic scan with a comparison counter and a result object |
| 2 | First Capital Letter | Beginner | scanning the characters of a string with a rule |
| 3 | Last Sighting | Beginner | backward scan for the last occurrence, counted |
| 4 | Occurrence Summary | Beginner | count, first and last in one pass without early exit |
| 5 | Which Comes First | Beginner | stopping at the first of two targets |
| 6 | Fixed Point Seat | Beginner | a rule that uses the index as well as the item |
| 7 | Time-Boxed Search | Beginner | a comparison budget with three outcomes |
| 8 | Neighbours of a Value | Beginner | reading around a found position, edge cases |
| 9 | Close Enough Reading | Beginner | matching within a tolerance instead of exact equality |
| 10 | Search a Ragged Table | Beginner | nested scan over rows of different lengths |
| 11 | Column by Column | Beginner | scan order decides which hit is "first" |
| 12 | First Empty Row | Beginner | an early exit at two levels |
| 13 | Fix the Grid Search | Beginner | a `break` that leaves only the inner loop |
| 14 | Fix the Early Give-Up | Beginner | "not found" returned from inside the loop |
| 15 | Find by Key Function | Beginner | searching by a key that a function extracts |
| 16 | Pluggable Equality | Beginner | passing your own idea of "equal" to a search |
| 17 | Record High Days | Beginner | a rule that depends on what was seen before, a running maximum |
| 18 | Both Ends of a Letter | Beginner | a forward and a backward scan on one string |
| 19 | First Difference | Beginner | scanning two arrays side by side |
| 20 | Contains Both | Beginner | stopping only when two flags are both set |
| 21 | Upsert by Name | Basic | search, then update or add |
| 22 | First Matching Rule | Basic | first-match-wins over a table of rules |
| 23 | Weighted Expected Comparisons | Basic | expected cost when targets are not equally likely |
| 24 | Hit Rate and Average Cost | Basic | average cost when some searches miss |
| 25 | Search a Stream | Basic | a scan over a source with no indexes |
| 26 | Closest Value to a Target | Basic | a best-so-far scan that cannot stop early |
| 27 | Sentinel for the Last Occurrence | Basic | a backward sentinel scan that restores the array |
| 28 | Floor and Ceiling by Scan | Basic | two best-so-far values in one pass on unsorted data |
| 29 | Parallel Arrays Lookup | Basic | using a found position in a second array |
| 30 | Search Inside a Range | Basic | a scan limited to a slice of the array |
| 31 | Fix the Sentinel | Intermediate | repairing a sentinel search that reports phantom hits |
| 32 | Guard Value for a Rule | Intermediate | a sentinel that satisfies a rule, not an equality |
| 33 | Stop at a Perfect Score | Intermediate | a full scan that stops early at a known best value |
| 34 | Search From Both Ends | Intermediate | alternating front and back, with a deterministic count |
| 35 | Counting Searcher | Intermediate | a class that records the cost of every search |
| 36 | Slot Average Versus Value Average | Intermediate | how duplicates change the average cost |
| 37 | Find Next Button | Intermediate | a class that remembers where the last search stopped |
| 38 | First Outside the Quotes | Intermediate | a string scan with a state flag |
| 39 | First Repeated Character | Intermediate | a search inside a search |
| 40 | Nearest Cell to a Start | Intermediate | a full grid scan for the smallest distance |
| 41 | Min and Max in Fewer Comparisons | Medium | counting comparisons for a pairwise scan |
| 42 | Word Search in a Letter Grid | Medium | a grid scan with a string match at each cell |
| 43 | Skip Ahead Using What You Know | Medium | skipping items when neighbours differ by a bounded step |
| 44 | Transpose on Hit | Medium | a self-organising list that learns from hits |
| 45 | Unsorted Set From Scratch | Medium | a set built on linear search, and what it costs |
| 46 | Find the Failing Case | Medium | testing a search function against a trusted one |
| 47 | Count-Ordered List | Medium | keeping popular items near the front |
| 48 | Many Targets, One Pass | Medium | answering several searches with a single scan |
| 49 | Shortest Gap Between Two Values | Medium | one pass that remembers the latest position of each |
| 50 | Parking Ledger | Medium | a small system built from several scans |

## Problems

### Problem 01: Search Report

- **Difficulty:** Beginner
- **Concepts:** linear scan, early exit, comparison counter, result object
- **Problem description:** Write `searchReport(items, target)`, which scans from the front and reports what happened in one object: whether the target was found, the index of its first occurrence, and how many items were compared with the target. Stop as soon as the target is found.
- **Input:** `items`, an array of numbers or strings (possibly empty); `target`, a value of the same kind.
- **Output:** An object `{ found, index, comparisons }`. When nothing matches, `found` is `false` and `index` is `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Compare with `===`.
- **Example:**

  ```text
  Input:  searchReport([7, 3, 9, 3], 9)
  Output: { found: true, index: 2, comparisons: 3 }
  Input:  searchReport([7, 3, 9, 3], 5)
  Output: { found: false, index: -1, comparisons: 4 }
  Input:  searchReport([], 5)
  Output: { found: false, index: -1, comparisons: 0 }
  ```

- **Explanation:** `9` sits at index 2, so three items (7, 3, 9) are compared and the scan stops. `5` is nowhere, so all four items are compared. An empty list has nothing to compare.
- **Hints:**
  - **Hint 1:** A comparison happens once for every item that is tested. Where in the loop does that moment fall?
  - **Hint 2:** Add one to a counter at the top of the loop body, before the `if`. Return the "found" report from inside the loop and the "missing" report after it.
  - **Hint 3:** `comparisons = 0`; for each index: add 1 to `comparisons`; if the item equals the target, return `found: true`, the index and `comparisons`; after the loop return `found: false`, `-1` and `comparisons`.
- **Starter code:**

  ```js
  function searchReport(items, target) {
    // TODO: scan from the front, count one comparison per item tested, stop at the first match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: First Capital Letter

- **Difficulty:** Beginner
- **Concepts:** scanning a string, character comparison, searching by a rule
- **Problem description:** A style checker wants to know where the first capital letter of a line is. Write `firstCapitalIndex(text)`, which returns the index of the first capital letter from `A` to `Z`, or `-1` if there is none. A string is a row of characters, so scan it like an array.
- **Input:** `text`, a string (possibly empty).
- **Output:** The index of the first capital letter, or `-1`.
- **Constraints:** Only the plain English capitals `A` to `Z` count. A character `c` is one of them when `c >= 'A' && c <= 'Z'`.
- **Example:**

  ```text
  Input:  firstCapitalIndex('hello World')
  Output: 6
  Input:  firstCapitalIndex('all lower 123')
  Output: -1
  Input:  firstCapitalIndex('')
  Output: -1
  ```

- **Explanation:** In `'hello World'` the characters at indexes 0 to 5 are small letters or a space, and index 6 is `W`. The second text has no capital, so every character is tested and the answer is `-1`.
- **Hints:**
  - **Hint 1:** `text[index]` reads one character, just like an array slot, and `text.length` is the number of characters.
  - **Hint 2:** Store `text[index]` in a variable and test the two bounds `'A'` and `'Z'` with `&&`.
  - **Hint 3:** for each index from 0 to length - 1: if the character is at least `'A'` and at most `'Z'`, return the index; after the loop return `-1`.
- **Starter code:**

  ```js
  function firstCapitalIndex(text) {
    // TODO: scan the characters from the front and return the index of the first capital letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Last Sighting

- **Difficulty:** Beginner
- **Concepts:** backward scan, last occurrence, early exit, counting comparisons
- **Problem description:** A birdwatcher logs one species per sighting, oldest first. To find the **last** sighting of a species, scan from the back: the first hit seen from the back is the last occurrence. Write `lastSighting(items, target)`, which returns the index of the last occurrence and how many items were compared on the way.
- **Input:** `items`, an array of numbers or strings (possibly empty); `target`.
- **Output:** `{ index, comparisons }`. `index` is `-1` when the target is missing.
- **Constraints:** `0 <= items.length <= 1000`. Start at the last index, stop at the first match, and count one comparison per item tested.
- **Example:**

  ```text
  Input:  lastSighting([5, 9, 5, 9, 5, 2], 9)
  Output: { index: 3, comparisons: 3 }
  Input:  lastSighting([1, 2, 3], 7)
  Output: { index: -1, comparisons: 3 }
  Input:  lastSighting([], 7)
  Output: { index: -1, comparisons: 0 }
  ```

- **Explanation:** Scanning from the back tests the `2` at index 5, the `5` at index 4 and then the `9` at index 3, so the answer is index 3 after 3 comparisons. A scan from the front that remembers the latest hit would have needed 6.
- **Hints:**
  - **Hint 1:** The last occurrence is the first match you meet when walking backward.
  - **Hint 2:** Start the index at `items.length - 1`, keep going while it is `>= 0`, and subtract one each time.
  - **Hint 3:** `comparisons = 0`; index runs from the last index down to 0: add 1 to `comparisons`, and return the index with the count on a match; after the loop return `-1` with the count.
- **Starter code:**

  ```js
  function lastSighting(items, target) {
    // TODO: scan from the back, count comparisons, stop at the first match you meet
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Occurrence Summary

- **Difficulty:** Beginner
- **Concepts:** count, first and last occurrence in one pass, a scan with no early exit
- **Problem description:** Write `occurrenceSummary(items, target)`, which reports in one pass how many times the target appears, the index of its first occurrence and the index of its last. Because it needs the count and the last position, the scan has to test every item.
- **Input:** `items`, an array of numbers or strings (possibly empty); `target`.
- **Output:** `{ count, first, last }`. When the target is missing, `count` is `0` and both `first` and `last` are `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Use a single loop.
- **Example:**

  ```text
  Input:  occurrenceSummary([4, 8, 4, 1, 4], 4)
  Output: { count: 3, first: 0, last: 4 }
  Input:  occurrenceSummary([4, 8], 5)
  Output: { count: 0, first: -1, last: -1 }
  Input:  occurrenceSummary([9, 4, 9], 4)
  Output: { count: 1, first: 1, last: 1 }
  ```

- **Explanation:** The `4`s are at indexes 0, 2 and 4: three of them, the first at 0 and the last at 4. With a single `4` at index 1, the first and the last position are the same.
- **Hints:**
  - **Hint 1:** Keep three variables that start as "nothing found yet" and update them whenever an item matches.
  - **Hint 2:** The first position should be stored only once, when it is still `-1`. The last position is overwritten on every match.
  - **Hint 3:** `count = 0`, `first = -1`, `last = -1`; for every index: if the item equals the target, add 1 to `count`, set `first` if it is still `-1`, and set `last` to the index; return the three values after the loop.
- **Starter code:**

  ```js
  function occurrenceSummary(items, target) {
    // TODO: one pass over every item, tracking count, first index and last index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Which Comes First

- **Difficulty:** Beginner
- **Concepts:** early exit on either of two targets, one pass instead of two scans
- **Problem description:** A race log lists finishers in order. Write `whichComesFirst(items, a, b)`, which says which of the two values shows up first in the list: `'a'` if `a` is met before `b`, `'b'` if `b` is met first, and `'neither'` if neither value is in the list. A value that is present always beats one that is absent. Do it in one scan that stops as soon as either value is seen.
- **Input:** `items`, an array of numbers or strings; `a` and `b`, two **different** values.
- **Output:** `'a'`, `'b'` or `'neither'`.
- **Constraints:** `a !== b`, so one item can never equal both. `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  whichComesFirst(['x', 'y', 'z'], 'z', 'y')
  Output: 'b'
  Input:  whichComesFirst([1, 2, 3], 3, 9)
  Output: 'a'
  Input:  whichComesFirst([1, 2], 8, 9)
  Output: 'neither'
  ```

- **Explanation:** In the first example `y` (which is `b`) appears at index 1, before `z` (which is `a`) at index 2. In the second only `a` is present. In the third neither value occurs, so the whole list is tested.
- **Hints:**
  - **Hint 1:** You do not need to find both positions. The first item that equals `a` or `b` decides the answer.
  - **Hint 2:** Inside one loop, test the item against `a` and then against `b`, and `return` the label as soon as one matches.
  - **Hint 3:** for each item from the front: if it equals `a`, return `'a'`; if it equals `b`, return `'b'`; after the loop return `'neither'`.
- **Starter code:**

  ```js
  function whichComesFirst(items, a, b) {
    // TODO: scan once and stop at the first item that equals a or b
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 06: Fixed Point Seat

- **Difficulty:** Beginner
- **Concepts:** a rule that uses the index, first match, early exit
- **Problem description:** A theatre prints each seat's label on the seat, and the labels are meant to match the positions. A **fixed point** is a slot whose value equals its own index. Write `firstFixedPoint(numbers)`, which returns the index of the first fixed point, or `-1` if there is none.
- **Input:** `numbers`, an array of whole numbers (possibly empty, possibly negative).
- **Output:** The first index `i` with `numbers[i] === i`, or `-1`.
- **Constraints:** `0 <= numbers.length <= 1000`. The array is not sorted.
- **Example:**

  ```text
  Input:  firstFixedPoint([4, 1, 7, 3])
  Output: 1
  Input:  firstFixedPoint([5, 6, 7])
  Output: -1
  Input:  firstFixedPoint([0, 9])
  Output: 0
  ```

- **Explanation:** In `[4, 1, 7, 3]` the value at index 0 is 4, not 0. At index 1 the value is 1, so the scan stops there even though index 3 also holds a 3.
- **Hints:**
  - **Hint 1:** This rule needs two facts about a slot: its value and its position.
  - **Hint 2:** In a loop over `index`, compare `numbers[index]` with `index` itself.
  - **Hint 3:** for each index from 0: if the value at that index equals the index, return it; after the loop return `-1`.
- **Starter code:**

  ```js
  function firstFixedPoint(numbers) {
    // TODO: return the first index whose value equals the index, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Time-Boxed Search

- **Difficulty:** Beginner
- **Concepts:** a comparison budget, three distinct outcomes, early exit
- **Problem description:** A search in a busy program may spend at most `budget` comparisons. Write `searchWithBudget(items, target, budget)`, which returns `{ status, index, comparisons }`. `status` is `'found'` when the target is met within the budget, `'missing'` when every item was tested within the budget and the target is not there, and `'gave up'` when the budget ran out while items were still untested and the target had not been met. `index` is `-1` unless `status` is `'found'`.
- **Input:** `items`, an array; `target`; `budget`, a whole number of allowed comparisons.
- **Output:** `{ status, index, comparisons }`, where `comparisons` is how many items were actually tested.
- **Constraints:** `0 <= budget <= 1000`, `0 <= items.length <= 1000`. Never test more than `budget` items.
- **Example:**

  ```text
  Input:  searchWithBudget([4, 8, 15, 16], 15, 3)
  Output: { status: 'found', index: 2, comparisons: 3 }
  Input:  searchWithBudget([4, 8, 15, 16], 16, 3)
  Output: { status: 'gave up', index: -1, comparisons: 3 }
  Input:  searchWithBudget([4, 8, 15, 16], 99, 4)
  Output: { status: 'missing', index: -1, comparisons: 4 }
  ```

- **Explanation:** In the first call the third comparison finds `15`. In the second, the budget of 3 is spent on `4`, `8` and `15`, and `16` is still untested, so the function cannot say "missing". In the third, 4 comparisons test everything, so `99` is truly missing.
- **Hints:**
  - **Hint 1:** Before each comparison, ask whether you are still allowed to make one.
  - **Hint 2:** The loop body only runs while an item is still untested, so "budget used up" at the top of the body means "gave up".
  - **Hint 3:** for each index: if `comparisons` already equals `budget`, return `'gave up'`; add 1 to `comparisons`; if the item matches, return `'found'`; after the loop return `'missing'`.
- **Starter code:**

  ```js
  function searchWithBudget(items, target, budget) {
    // TODO: scan with at most `budget` comparisons and return found, missing or gave up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Neighbours of a Value

- **Difficulty:** Beginner
- **Concepts:** using a found index, boundary checks, `null` for "nothing there"
- **Problem description:** A seating chart is an array of names. Write `seatNeighbours(items, target)`, which finds the first occurrence of `target` and returns the item just before it and the item just after it. Use `null` for a side that has no neighbour. If the target is missing, return `null` for the whole answer.
- **Input:** `items`, an array of strings that never contains `null`; `target`, a string.
- **Output:** `{ before, after }`, or `null` if `target` is not in `items`.
- **Constraints:** `0 <= items.length <= 1000`. Only the first occurrence matters.
- **Example:**

  ```text
  Input:  seatNeighbours(['a', 'b', 'c'], 'b')
  Output: { before: 'a', after: 'c' }
  Input:  seatNeighbours(['a', 'b', 'c'], 'a')
  Output: { before: null, after: 'b' }
  Input:  seatNeighbours(['a'], 'z')
  Output: null
  ```

- **Explanation:** `b` has `a` on its left and `c` on its right. `a` is at index 0, so there is nothing before it. `z` is not in the list.
- **Hints:**
  - **Hint 1:** First find the index, then look around it. Reading `items[-1]` would give `undefined`, not `null`.
  - **Hint 2:** The slot before exists only when `index > 0`, and the slot after exists only when `index < items.length - 1`.
  - **Hint 3:** scan for the first match; at the match set `before` to `null` and replace it with `items[index - 1]` if `index > 0`; do the same for `after`; return both. After the loop return `null`.
- **Starter code:**

  ```js
  function seatNeighbours(items, target) {
    // TODO: find the first occurrence, then return its left and right neighbours (null at the edges)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Close Enough Reading

- **Difficulty:** Beginner
- **Concepts:** matching by a tolerance instead of `===`, absolute difference
- **Problem description:** A sensor reports decimals with tiny errors, so asking for an exact match is a poor test (in JavaScript `0.1 + 0.2` is not `=== 0.3`). Write `firstWithinTolerance(readings, target, tolerance)`, which returns the index of the first reading whose distance from `target` is at most `tolerance`, or `-1`. The distance between two numbers is the absolute value of their difference.
- **Input:** `readings`, an array of numbers; `target`, a number; `tolerance`, a number that is `0` or more.
- **Output:** The index of the first close-enough reading, or `-1`.
- **Constraints:** `0 <= readings.length <= 1000`. A reading exactly `tolerance` away counts as close enough.
- **Example:**

  ```text
  Input:  firstWithinTolerance([10.5, 9.8, 10.04], 10, 0.1)
  Output: 2
  Input:  firstWithinTolerance([0.5, 0.1 + 0.2], 0.3, 0.000001)
  Output: 1
  Input:  firstWithinTolerance([1, 2], 5, 0.5)
  Output: -1
  ```

- **Explanation:** In the first call the readings are about 0.5, 0.2 and 0.04 away from 10, so only the third is within 0.1. In the second call `0.1 + 0.2` is `0.30000000000000004`, which is a tiny distance from `0.3`.
- **Hints:**
  - **Hint 1:** "Close" is about the size of the gap, whichever side the reading is on.
  - **Hint 2:** `Math.abs(reading - target)` is the gap. Compare it with `tolerance`.
  - **Hint 3:** for each index: if the gap between `readings[index]` and `target` is at most `tolerance`, return the index; after the loop return `-1`.
- **Starter code:**

  ```js
  function firstWithinTolerance(readings, target, tolerance) {
    // TODO: return the first index whose distance from target is at most tolerance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Search a Ragged Table

- **Difficulty:** Beginner
- **Concepts:** nested scan, rows of different lengths, returning an address from inside two loops
- **Problem description:** A timetable stores one array of lessons per day, and different days have different numbers of lessons (some have none). Write `findInRaggedRows(rows, target)`, which returns the address of the first occurrence of `target`, reading row by row and left to right inside each row. Stop as soon as it is found.
- **Input:** `rows`, an array of arrays (rows may have different lengths and may be empty); `target`.
- **Output:** `{ row, col }` for the first match, or `null` if the value is nowhere.
- **Constraints:** `0 <= rows.length <= 200`, each row has `0` to `200` cells. Use `rows[row].length` for the inner loop, not the length of row 0.
- **Example:**

  ```text
  Input:  findInRaggedRows([[4, 5], [], [7, 8, 9]], 8)
  Output: { row: 2, col: 1 }
  Input:  findInRaggedRows([[1], [2, 3]], 9)
  Output: null
  Input:  findInRaggedRows([], 1)
  Output: null
  ```

- **Explanation:** Row 0 holds 4 and 5, row 1 has no cells, and row 2 holds 7 and then 8, so the match is at row 2, column 1.
- **Hints:**
  - **Hint 1:** You need two loops: one over the rows and one over the cells of the current row.
  - **Hint 2:** The inner loop's bound must be the length of the row you are in right now. A `return` inside the inner loop leaves both loops.
  - **Hint 3:** for each row index: for each column index up to that row's own length: if the cell equals the target, return `{ row, col }`; after both loops return `null`.
- **Starter code:**

  ```js
  function findInRaggedRows(rows, target) {
    // TODO: scan row by row, left to right, and return { row, col } of the first match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 11: Column by Column

- **Difficulty:** Beginner
- **Concepts:** scan order decides which hit is "first", nested loops with the columns outside
- **Problem description:** In a seating grid, a booking system fills seats **column by column** (down the first column, then down the second, and so on). Write `firstHitByColumns(grid, target)`, which returns the address of the first cell holding `target` in that order. When the value appears in several cells, the answer can differ from the usual row-by-row order.
- **Input:** `grid`, a rectangular array of rows (every row has the same length; `grid` may have no rows); `target`.
- **Output:** `{ row, col }` of the first match, scanning each column from top to bottom and the columns from left to right, or `null`.
- **Constraints:** `0 <= rows <= 200`, `0 <= columns <= 200`. Check for an empty grid before reading `grid[0].length`.
- **Example:**

  ```text
  Input:  firstHitByColumns([[1, 7], [7, 2]], 7)
  Output: { row: 1, col: 0 }
  Input:  firstHitByColumns([[1, 2], [3, 4]], 9)
  Output: null
  Input:  firstHitByColumns([], 9)
  Output: null
  ```

- **Explanation:** Row by row, the first `7` would be at row 0, column 1. Column by column, column 0 is tested first (`1`, then `7`), so the match is row 1, column 0.
- **Hints:**
  - **Hint 1:** Swap the roles of the two loops: the outer loop walks the columns.
  - **Hint 2:** The number of columns is the length of any one row, such as `grid[0]`, but only if the grid has a row.
  - **Hint 3:** if there are no rows, return `null`; for each column from 0 to `columns - 1`: for each row from 0: if the cell equals the target, return `{ row, col }`; after both loops return `null`.
- **Starter code:**

  ```js
  function firstHitByColumns(grid, target) {
    // TODO: scan down each column in turn and return { row, col } of the first match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: First Empty Row

- **Difficulty:** Beginner
- **Concepts:** early exit at two levels, a flag, `break` for the inner loop only
- **Problem description:** A warehouse grid holds the number of boxes in each shelf slot. A row is **empty** when every one of its cells is `0`. Write `firstEmptyRow(grid)`, which returns the index of the first empty row, or `-1`. A row with no cells at all counts as empty. Stop testing a row at its first non-zero cell, and stop the whole search at the first empty row.
- **Input:** `grid`, an array of rows of whole numbers; rows may have different lengths.
- **Output:** The index of the first empty row, or `-1`.
- **Constraints:** `0 <= rows <= 200`, `0 <= cells per row <= 200`.
- **Example:**

  ```text
  Input:  firstEmptyRow([[0, 3], [0, 0], [5, 0]])
  Output: 1
  Input:  firstEmptyRow([[1], [2]])
  Output: -1
  Input:  firstEmptyRow([[]])
  Output: 0
  ```

- **Explanation:** Row 0 holds a 3 and is not empty. Row 1 is all zeros, so the answer is 1 and row 2 is never examined. `[[]]` has one row with no cells, which counts as empty.
- **Hints:**
  - **Hint 1:** Each row needs its own small search: is there a non-zero cell?
  - **Hint 2:** Start a flag `isEmpty` as `true` at the beginning of each row and turn it off when a non-zero cell is found. Here `break` is right for the inner loop.
  - **Hint 3:** for each row: `isEmpty = true`; for each cell: if it is not 0, set `isEmpty = false` and stop this row; after the cells, if `isEmpty`, return the row index; after all rows return `-1`.
- **Starter code:**

  ```js
  function firstEmptyRow(grid) {
    // TODO: return the index of the first row whose cells are all 0, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Grid Search

- **Difficulty:** Beginner
- **Concepts:** `break` leaves only the inner loop, returning from inside nested loops
- **Problem description:** `findFirstInGrid` should return the address of the **first** cell (row by row, left to right) that equals `target`. For `[[1, 7, 3], [4, 5, 7]]` and `7` it reports row 1, column 2, but the first `7` is at row 0, column 1. Fix it. It must return `{ row, col }`, or `null` when the value is nowhere.
- **Input:** `grid`, an array of rows (possibly empty); `target`.
- **Output:** `{ row, col }` of the first match in row-major order, or `null`.
- **Constraints:** `0 <= rows <= 200`, `0 <= cells per row <= 200`. Stop as soon as the first match is found.
- **Example:**

  ```text
  Input:  findFirstInGrid([[1, 7, 3], [4, 5, 7]], 7)
  Output: { row: 0, col: 1 }
  Input:  findFirstInGrid([[1, 2]], 9)
  Output: null
  Input:  findFirstInGrid([], 1)
  Output: null
  ```

- **Explanation:** The buggy version stores the first match and `break`s, but `break` only ends the inner loop. The outer loop then continues to the next row, finds the second `7` and overwrites the stored address.
- **Hints:**
  - **Hint 1:** After the `break`, which loop is still running?
  - **Hint 2:** A `return` inside a function ends the function, and with it every loop, at once.
  - **Hint 3:** Remove the `found` variable. Where the match is detected, return `{ row, col }` immediately; return `null` after both loops.
- **Starter code:**

  ```js
  function findFirstInGrid(grid, target) {
    // TODO: fix the bug. The break only leaves the inner loop.
    let found = null;
    for (let row = 0; row < grid.length; row++) {
      for (let col = 0; col < grid[row].length; col++) {
        if (grid[row][col] === target) {
          found = { row, col };
          break;
        }
      }
    }
    return found;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Early Give-Up

- **Difficulty:** Beginner
- **Concepts:** "not found" belongs after the loop, a function that forgets to return
- **Problem description:** `indexOfWord` should return the index of the first occurrence of `wanted` in a list of words, or `-1`. It returns `-1` for `['red', 'green', 'blue']` and `'blue'`, and `undefined` for an empty list. There are **two** bugs. Fix them.
- **Input:** `words`, an array of strings (possibly empty); `wanted`, a string.
- **Output:** The first index of `wanted`, or `-1`. It must never return `undefined`.
- **Constraints:** `0 <= words.length <= 1000`.
- **Example:**

  ```text
  Input:  indexOfWord(['red', 'green', 'blue'], 'blue')
  Output: 2
  Input:  indexOfWord(['red'], 'pink')
  Output: -1
  Input:  indexOfWord([], 'red')
  Output: -1
  ```

- **Explanation:** The `else` branch returns `-1` as soon as the first word is not `'blue'`, before `'blue'` is reached. For an empty list the loop body never runs and the function ends without any `return`, which gives `undefined`.
- **Hints:**
  - **Hint 1:** One word that does not match says nothing about the words after it.
  - **Hint 2:** Where does the function end if the loop never runs, or runs to the end without a hit?
  - **Hint 3:** Delete the `else` branch so that a mismatch simply lets the loop continue, and put `return -1` after the loop.
- **Starter code:**

  ```js
  function indexOfWord(words, wanted) {
    // TODO: fix the two bugs
    for (let index = 0; index < words.length; index++) {
      if (words[index] === wanted) {
        return index;
      } else {
        return -1;
      }
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Find by Key Function

- **Difficulty:** Beginner
- **Concepts:** searching by a key that a function extracts, returning the item itself
- **Problem description:** Records can be searched by different keys: an order by its `id`, a word by its length, a user by the lower-cased name. Instead of writing a new loop for each, write `findByKey(items, getKey, wanted)`. It calls `getKey(item)` on each item, in order, and returns the **first item** whose key is `=== wanted`, or `undefined`.
- **Input:** `items`, an array; `getKey`, a function that takes one item and returns its key; `wanted`, the key to find.
- **Output:** The first matching item (the very same object or value), or `undefined`.
- **Constraints:** `0 <= items.length <= 1000`. Call `getKey` at most once per item.
- **Example:**

  ```text
  Input:  findByKey([{ id: 'A1' }, { id: 'B7' }], (order) => order.id, 'B7')
  Output: { id: 'B7' }   (the second object itself)
  Input:  findByKey(['pear', 'fig', 'plum'], (word) => word.length, 3)
  Output: 'fig'
  Input:  findByKey(['pear'], (word) => word.length, 9)
  Output: undefined
  ```

- **Explanation:** For the orders the keys are `'A1'` and `'B7'`, so the second order matches. For the words the keys are 4, 3 and 4, so `'fig'` is the first with key 3. No word has length 9.
- **Hints:**
  - **Hint 1:** Where does the loop compare an item with the target today? Compare the item's key instead.
  - **Hint 2:** Call `getKey(items[index])` with parentheses, and compare the result with `wanted`.
  - **Hint 3:** for each index: if `getKey(items[index])` equals `wanted`, return `items[index]`; after the loop return `undefined`.
- **Starter code:**

  ```js
  function findByKey(items, getKey, wanted) {
    // TODO: return the first item whose key (from getKey) equals wanted, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 16: Pluggable Equality

- **Difficulty:** Beginner
- **Concepts:** a search that takes your own idea of "equal" as a function, a function parameter with two arguments
- **Problem description:** `===` is not always the right test: names may differ in capitals, measurements may differ by a tiny amount, and `NaN` never equals anything. Write `indexWithEquality(items, target, isSame)`, a linear search that decides a match by calling `isSame(item, target)`, where `isSame` is a function you are given that returns `true` or `false`. Return the index of the first item for which it returns `true`, or `-1`.
- **Input:** `items`, an array; `target`; `isSame`, a function of two arguments.
- **Output:** The first index where `isSame(items[index], target)` is `true`, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Call `isSame` with the item first and the target second.
- **Example:**

  ```text
  Input:  indexWithEquality(['Ana', 'BEN', 'cy'], 'ben', (a, b) => a.toLowerCase() === b.toLowerCase())
  Output: 1
  Input:  indexWithEquality([1, 2.04, 3], 2, (a, b) => Math.abs(a - b) < 0.1)
  Output: 1
  Input:  indexWithEquality([1, 2], 9, (a, b) => a === b)
  Output: -1
  ```

- **Explanation:** In the first call `'BEN'` equals `'ben'` once both are lower-cased. In the second, `2.04` is within 0.1 of `2`. In the third, strict equality finds no `9`.
- **Hints:**
  - **Hint 1:** Look at the one line of a normal search that decides "is this the target?". That line is the only thing that changes.
  - **Hint 2:** Replace the `===` test by a call to the function you were given.
  - **Hint 3:** for each index from the front: if `isSame(items[index], target)` is true, return the index; after the loop return `-1`.
- **Starter code:**

  ```js
  function indexWithEquality(items, target, isSame) {
    // TODO: return the first index where isSame(item, target) is true, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Record High Days

- **Difficulty:** Beginner
- **Concepts:** a rule that depends on what was seen earlier, a running maximum, collecting all matches
- **Problem description:** A price tracker calls a day a **record high** when its price is strictly higher than the price on every earlier day. Day 0 is always a record, because nothing came before it. Write `recordHighDays(prices)`, which returns the indexes of all record-high days, in order. Remember the highest price so far instead of looking back at all earlier days each time.
- **Input:** `prices`, an array of whole numbers (possibly empty, possibly negative).
- **Output:** An array of indexes, in increasing order.
- **Constraints:** `0 <= prices.length <= 1000`. A price equal to the highest so far is not a new record.
- **Example:**

  ```text
  Input:  recordHighDays([5, 3, 5, 8, 2, 9])
  Output: [0, 3, 5]
  Input:  recordHighDays([4, 4, 4])
  Output: [0]
  Input:  recordHighDays([])
  Output: []
  ```

- **Explanation:** Day 0 (5) is a record. Day 1 (3) is lower, and day 2 (5) only ties the best, so neither counts. Day 3 (8) beats 5, and day 5 (9) beats 8.
- **Hints:**
  - **Hint 1:** What is the one fact about all earlier days that this rule needs?
  - **Hint 2:** Keep `highest` as a variable. Start it from `prices[0]` (not from `0`, because prices can be negative) and update it whenever a record is set.
  - **Hint 3:** if the list is empty, return `[]`; put day 0 in the result and set `highest` to the first price; for each later day: if its price is above `highest`, add the day to the result and set `highest` to that price.
- **Starter code:**

  ```js
  function recordHighDays(prices) {
    // TODO: return the indexes of the days whose price beats every earlier price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Both Ends of a Letter

- **Difficulty:** Beginner
- **Concepts:** a forward scan and a backward scan on one string, counting looks, skipping the second scan when it cannot help
- **Problem description:** Write `firstAndLastPosition(text, letter)`, which returns the first and the last index of `letter` in `text`, and how many characters were looked at. Find `first` with a forward scan that stops at the first hit. Then find `last` with a backward scan that stops at the first hit. If the forward scan finds nothing, the answer is already known, so skip the backward scan.
- **Input:** `text`, a string (possibly empty); `letter`, a one-character string.
- **Output:** `{ first, last, looks }`. When `letter` is missing, `first` and `last` are `-1`.
- **Constraints:** `0 <= text.length <= 1000`. Count one look per character tested, over both scans together.
- **Example:**

  ```text
  Input:  firstAndLastPosition('banana', 'a')
  Output: { first: 1, last: 5, looks: 3 }
  Input:  firstAndLastPosition('banana', 'x')
  Output: { first: -1, last: -1, looks: 6 }
  Input:  firstAndLastPosition('b', 'b')
  Output: { first: 0, last: 0, looks: 2 }
  ```

- **Explanation:** For `'banana'` and `'a'` the forward scan tests `b` and `a` (2 looks, first is 1), and the backward scan tests the last `a` at once (1 look, last is 5). That is 3 looks, half of what one full pass would cost. A missing `x` costs the 6 looks of the forward scan only.
- **Hints:**
  - **Hint 1:** Two early-exit scans can cost less than one pass over everything.
  - **Hint 2:** Write the forward scan first. If it did not find the letter, return at once. Otherwise write the backward scan, using the same counter for both.
  - **Hint 3:** `looks = 0`; forward: add 1 to `looks` per character and stop at the first match, remembering its index; if none, return `-1`, `-1` and `looks`; backward from the end: add 1 per character and stop at the first match.
- **Starter code:**

  ```js
  function firstAndLastPosition(text, letter) {
    // TODO: forward scan for first, then (only if needed) backward scan for last, counting looks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: First Difference

- **Difficulty:** Beginner
- **Concepts:** scanning two arrays side by side, the shorter array, early exit
- **Problem description:** Two spreadsheets should hold the same column of numbers. Write `firstDifference(first, second)`, which returns the first index at which they disagree. If one array is a prefix of the other (it matches as far as it goes, but is shorter), the first difference is at the index where the shorter one ends. Return `-1` when the arrays are identical.
- **Input:** `first` and `second`, arrays of numbers (possibly empty, possibly of different lengths).
- **Output:** The first index where the arrays differ, or `-1`.
- **Constraints:** `0 <= length <= 1000` for each array. Compare numbers with `!==`.
- **Example:**

  ```text
  Input:  firstDifference([1, 2, 3], [1, 2, 4])
  Output: 2
  Input:  firstDifference([1, 2], [1, 2, 3])
  Output: 2
  Input:  firstDifference([5], [5])
  Output: -1
  ```

- **Explanation:** The first pair differs at index 2 (`3` against `4`). In the second example the shorter array ends at index 2, so that is where they differ. In the third example every pair matches and the lengths are equal.
- **Hints:**
  - **Hint 1:** You can only compare pairs of slots that exist in both arrays. How many slots is that?
  - **Hint 2:** Scan up to the length of the shorter array. If nothing differs there, the lengths decide.
  - **Hint 3:** `shared` = the smaller of the two lengths; for each index below `shared`: if the two items differ, return the index; after the loop return `shared` if the lengths differ, otherwise `-1`.
- **Starter code:**

  ```js
  function firstDifference(first, second) {
    // TODO: return the first index where the two arrays differ (or where one ends), else -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Contains Both

- **Difficulty:** Beginner
- **Concepts:** two flags, stopping only when both conditions hold, one pass instead of two
- **Problem description:** A shopping list must contain both `a` and `b`. Write `containsBoth(items, a, b)`, which returns `true` only if both values are in the list. Do it in a single scan with two flags, and stop as soon as both have been seen. Stopping at the first hit would be wrong, because the other value may still be missing.
- **Input:** `items`, an array of numbers or strings; `a` and `b`, two values (they may be equal).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= items.length <= 1000`. If `a` and `b` are equal, one occurrence is enough.
- **Example:**

  ```text
  Input:  containsBoth([3, 8, 1, 5], 8, 5)
  Output: true
  Input:  containsBoth([3, 8, 1], 8, 5)
  Output: false
  Input:  containsBoth([4], 4, 4)
  Output: true
  ```

- **Explanation:** In the first call `8` is seen at index 1 and `5` at index 3, and the scan stops there. In the second, `5` never appears. In the third, `a` and `b` are the same value, so one `4` sets both flags.
- **Hints:**
  - **Hint 1:** One variable cannot remember two separate facts. How many do you need?
  - **Hint 2:** Test the item against `a` and against `b` in two separate `if` statements (not `else if`), so that `a === b` sets both flags. After updating, check whether both are `true`.
  - **Hint 3:** `seenA = false`, `seenB = false`; for each item: if it equals `a`, set `seenA`; if it equals `b`, set `seenB`; if both flags are set, return `true`; after the loop return `false`.
- **Starter code:**

  ```js
  function containsBoth(items, a, b) {
    // TODO: one scan, two flags, return true as soon as both values have been seen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 21: Upsert by Name

- **Difficulty:** Basic
- **Concepts:** search then update or add, changing an object through the search result, a search inside a mutating function
- **Problem description:** A phone book is an array of `{ name, phone }` objects with no repeated names. Write `upsertContact(contacts, name, phone)`. If a contact with that exact `name` exists, change its `phone` and return `'updated'`. If not, add a new contact at the end and return `'added'`. The function changes `contacts` itself.
- **Input:** `contacts`, an array of `{ name, phone }` objects (possibly empty); `name` and `phone`, strings.
- **Output:** `'updated'` or `'added'`. The array is changed in place.
- **Constraints:** `0 <= contacts.length <= 1000`. Names are compared exactly. The array never ends up with two contacts of the same name.
- **Example:**

  ```text
  contacts = [{ name: 'Ana', phone: '111' }]
  Input:  upsertContact(contacts, 'Ana', '999')
  Output: 'updated'   (contacts is now [{ name: 'Ana', phone: '999' }])
  Input:  upsertContact(contacts, 'Ben', '222')
  Output: 'added'     (contacts now has Ana and Ben)
  ```

- **Explanation:** `Ana` is found at index 0, so only her phone changes and the list keeps its length. `Ben` is not found after every contact was tested, so a new object is pushed.
- **Hints:**
  - **Hint 1:** You must know whether the name exists before you decide what to do.
  - **Hint 2:** `contacts[index]` is the real object, not a copy, so assigning to its `phone` changes the array's contents.
  - **Hint 3:** for each index: if the name matches, set the phone, return `'updated'`; after the loop (no match anywhere) push a new `{ name, phone }` and return `'added'`.
- **Starter code:**

  ```js
  function upsertContact(contacts, name, phone) {
    // TODO: update the phone if the name exists, otherwise add a new contact
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: First Matching Rule

- **Difficulty:** Basic
- **Concepts:** first match wins, searching a table of rules, order of the table matters
- **Problem description:** A post office prices a parcel by the **first** rule in its list whose weight range contains the parcel's weight. Rules may overlap, which is why their order decides the answer. Write `firstMatchingRule(rules, weight)`, which returns the `label` of the first matching rule, or `null` when no rule matches. A rule matches when `minWeight <= weight <= maxWeight`.
- **Input:** `rules`, an array of `{ label, minWeight, maxWeight }` objects (possibly empty); `weight`, a number.
- **Output:** The label of the first matching rule, or `null`.
- **Constraints:** `0 <= rules.length <= 500`. Both ends of a range are included.
- **Example:**

  ```text
  rules = [
    { label: 'letter', minWeight: 0, maxWeight: 50 },
    { label: 'small', minWeight: 0, maxWeight: 500 },
    { label: 'large', minWeight: 400, maxWeight: 5000 },
  ]
  Input:  firstMatchingRule(rules, 450)
  Output: 'small'
  Input:  firstMatchingRule(rules, 6000)
  Output: null
  ```

- **Explanation:** A weight of 450 fits both `small` and `large`, but `small` comes first in the list, so it wins. No rule covers 6000.
- **Hints:**
  - **Hint 1:** The first rule that fits ends the search, even if later rules fit as well.
  - **Hint 2:** Each rule is an object: read `rule.minWeight` and `rule.maxWeight`, and combine the two tests with `&&`.
  - **Hint 3:** for each rule from the front: if `weight` is at least its `minWeight` and at most its `maxWeight`, return its label; after the loop return `null`.
- **Starter code:**

  ```js
  function firstMatchingRule(rules, weight) {
    // TODO: return the label of the first rule whose range contains weight, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Weighted Expected Comparisons

- **Difficulty:** Basic
- **Concepts:** expected cost, targets that are not equally likely, position `i` costs `i + 1` comparisons
- **Problem description:** Customers do not ask for every item equally often, so the average cost of a linear search depends on where the popular items sit. You are given, for each position of a list, the **percent chance** that the item searched for is at that position (the target is always in the list). Write `expectedComparisons(percentages)`, which returns the expected number of comparisons of a front-to-back search. The item at position `i` costs `i + 1` comparisons.
- **Input:** `percentages`, an array of whole numbers (each `0` or more) that add up to `100`.
- **Output:** The expected number of comparisons, as a number.
- **Constraints:** `1 <= percentages.length <= 1000`. Add up the weighted costs first and divide by `100` once at the end.
- **Example:**

  ```text
  Input:  expectedComparisons([50, 30, 20])
  Output: 1.7
  Input:  expectedComparisons([20, 30, 50])
  Output: 2.3
  Input:  expectedComparisons([100])
  Output: 1
  ```

- **Explanation:** For `[50, 30, 20]`: `(1 * 50 + 2 * 30 + 3 * 20) / 100 = 170 / 100 = 1.7`. Reversing the list, so that the popular item sits last, raises the expectation to 2.3.
- **Hints:**
  - **Hint 1:** An average weighted by chance is the sum of `cost * chance` over all positions.
  - **Hint 2:** The cost of position `index` is `index + 1`. Keep a running total of `cost * percent`.
  - **Hint 3:** `weightedTotal = 0`; for each index: add `(index + 1) * percentages[index]` to `weightedTotal`; return `weightedTotal / 100`.
- **Starter code:**

  ```js
  function expectedComparisons(percentages) {
    // TODO: return the sum of (position cost * percent chance) divided by 100
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Hit Rate and Average Cost

- **Difficulty:** Basic
- **Concepts:** average case with misses, hits cost `(n + 1) / 2` on average, misses cost `n`
- **Problem description:** A list has `n` items. Some searches find their target (each of the `n` positions equally likely) and the rest search for something that is not in the list. Write `averageCostWithMisses(n, hitPercent)`, which returns the average number of comparisons per search when `hitPercent` percent of the searches are hits and the rest are misses. A hit costs `(n + 1) / 2` on average and a miss always costs `n`. Use arithmetic, not a simulation.
- **Input:** `n`, a whole number of items; `hitPercent`, a whole number from `0` to `100`.
- **Output:** The average number of comparisons, as a number.
- **Constraints:** `1 <= n <= 1000000`. To keep the arithmetic exact, multiply first and divide only once, at the very end.
- **Example:**

  ```text
  Input:  averageCostWithMisses(9, 50)
  Output: 7
  Input:  averageCostWithMisses(10, 100)
  Output: 5.5
  Input:  averageCostWithMisses(10, 0)
  Output: 10
  ```

- **Explanation:** With 9 items, a hit costs `(9 + 1) / 2 = 5` and a miss costs 9. Half and half gives `(5 + 9) / 2 = 7`. With only hits, the average is the plain `(n + 1) / 2`. With only misses it is `n`.
- **Hints:**
  - **Hint 1:** A mixture of two kinds of search averages the two costs, weighted by how often each happens.
  - **Hint 2:** Hits happen `hitPercent` percent of the time, misses `100 - hitPercent` percent. Multiply each cost by its percent.
  - **Hint 3:** `hitPart = hitPercent * (n + 1)`; `missPart = (100 - hitPercent) * 2 * n`; return `(hitPart + missPart) / 200`. The 200 is `100 * 2`, which clears the halves.
- **Starter code:**

  ```js
  function averageCostWithMisses(n, hitPercent) {
    // TODO: return the average comparisons per search for a mix of hits and misses
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Search a Stream

- **Difficulty:** Basic
- **Concepts:** linear search when there are no indexes, reading one item at a time, stopping the reading early
- **Problem description:** Some data cannot be indexed: lines read from a file, readings arriving from a sensor. You can only ask for "the next item". You are given `readNext()`, which returns the next item on each call and `undefined` when the stream is finished (items are never `undefined`). Write `findInStream(readNext, isMatch)`, which returns the first item for which `isMatch(item)` is `true`, together with its position (how many items came before it). Stop reading as soon as you have a match.
- **Input:** `readNext`, a function with no parameters; `isMatch`, a function that takes an item and returns `true` or `false`.
- **Output:** `{ item, position }`, or `null` if no item matches.
- **Constraints:** Never call `readNext` again after a match. Call it at most once per item. The stream is finite.
- **Example:**

  ```text
  stream items: 4, 9, 12, 5
  Input:  findInStream(readNext, (n) => n > 10)
  Output: { item: 12, position: 2 }
  stream items: 1, 2
  Input:  findInStream(readNext, (n) => n > 10)
  Output: null
  ```

- **Explanation:** The stream gives 4, 9 and 12. `12` is the first item above 10, at position 2, and `5` is never read. In the second stream nothing matches, so the answer is `null`.
- **Hints:**
  - **Hint 1:** There is no `items[index]` here. Every item arrives by calling `readNext()`.
  - **Hint 2:** Read the first item before the loop, loop while the item is not `undefined`, and read the next one at the end of each pass. Keep your own position counter.
  - **Hint 3:** `position = 0`; `item = readNext()`; while `item` is not `undefined`: if it matches, return `{ item, position }`; otherwise `item = readNext()` and add 1 to `position`; after the loop return `null`.
- **Starter code:**

  ```js
  function findInStream(readNext, isMatch) {
    // TODO: read items one at a time and return { item, position } of the first match, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 26: Closest Value to a Target

- **Difficulty:** Basic
- **Concepts:** best-so-far scan by distance, tie rule, an early exit when the best possible answer is reached
- **Problem description:** A thermostat has a list of preset temperatures in no particular order. Write `closestPreset(values, target)`, which returns the preset closest to `target` (smallest absolute difference). If two presets are equally close, return the one that comes **first** in the list. For an empty list return `null`. A preset equal to the target cannot be beaten, so the scan may stop there.
- **Input:** `values`, an array of numbers (possibly empty); `target`, a number.
- **Output:** The closest value, or `null`.
- **Constraints:** `0 <= values.length <= 1000`. The answer must be an element of the array.
- **Example:**

  ```text
  Input:  closestPreset([10, 4, 7, 20], 8)
  Output: 7
  Input:  closestPreset([9, 5], 7)
  Output: 9
  Input:  closestPreset([], 3)
  Output: null
  ```

- **Explanation:** The gaps from 8 are 2, 4, 1 and 12, so `7` is the closest. In the second example `9` and `5` are both 2 away from 7, and `9` comes first. An empty list has no closest value.
- **Hints:**
  - **Hint 1:** A better value could still be anywhere ahead, so the scan must continue. Unless... what gap can never be improved?
  - **Hint 2:** Keep the best value and its gap. Replace them only when a new gap is **strictly** smaller, which keeps the first of equal gaps.
  - **Hint 3:** if the list is empty, return `null`; `best` = first item, `bestGap` = its gap; for each later item: if `bestGap` is 0, stop; compute the item's gap; if it is smaller than `bestGap`, update both; return `best`.
- **Starter code:**

  ```js
  function closestPreset(values, target) {
    // TODO: return the value with the smallest distance to target (first one on ties), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Sentinel for the Last Occurrence

- **Difficulty:** Basic
- **Concepts:** a sentinel at the front of a backward scan, restoring the array, the "only the guard matched" check
- **Problem description:** The sentinel idea works from the other side too. To find the **last** occurrence without testing `index >= 0` on every step, overwrite the **first** slot with the target, scan backward until a match, restore the first slot, and then decide whether the hit was real. Write `sentinelLastIndex(items, target)`, which returns the last index of the target or `-1` and leaves the array as it was.
- **Input:** `items`, an array (possibly empty); `target`.
- **Output:** The index of the last occurrence, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. The backward loop may test only `items[index] !== target`. The array must be unchanged afterwards.
- **Example:**

  ```text
  Input:  sentinelLastIndex([5, 9, 5, 9, 5], 9)
  Output: 3
  Input:  sentinelLastIndex([1, 2, 3], 7)
  Output: -1
  Input:  sentinelLastIndex([7, 1, 2], 7)
  Output: 0
  ```

- **Explanation:** In the first call the backward scan stops at index 3. In the second, the guard planted at index 0 is the only match, so the answer is `-1`. In the third, the scan stops at index 0, a real hit because the original first item was also `7`.
- **Hints:**
  - **Hint 1:** Which slot is the loop certain to reach last when scanning backward? That is where the guard goes.
  - **Hint 2:** Save the first item before overwriting it, and restore it right after the loop. Decide the answer after restoring.
  - **Hint 3:** if empty, return `-1`; save `items[0]` and put the target there; `index` starts at the last index and decreases while `items[index]` is not the target; restore `items[0]`; return `index` if it is above 0 or the saved item equals the target, else `-1`.
- **Starter code:**

  ```js
  function sentinelLastIndex(items, target) {
    // TODO: backward scan with the target planted in slot 0, restore it, then decide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Floor and Ceiling by Scan

- **Difficulty:** Basic
- **Concepts:** two best-so-far values in one pass, unsorted data, `null` for "none"
- **Problem description:** A shipping company has box sizes in no particular order. For a parcel of size `target`, the **floor** is the largest box size that is at most `target`, and the **ceiling** is the smallest box size that is at least `target`. Write `floorAndCeiling(values, target)`, which finds both in a single pass over the list. Use `null` for a side that does not exist.
- **Input:** `values`, an array of numbers (possibly empty, may contain repeats); `target`, a number.
- **Output:** `{ floor, ceiling }`.
- **Constraints:** `0 <= values.length <= 1000`. A value equal to `target` is both the floor and the ceiling.
- **Example:**

  ```text
  Input:  floorAndCeiling([8, 3, 12, 5], 6)
  Output: { floor: 5, ceiling: 8 }
  Input:  floorAndCeiling([8, 3, 12, 5], 12)
  Output: { floor: 12, ceiling: 12 }
  Input:  floorAndCeiling([8, 3], 1)
  Output: { floor: null, ceiling: 3 }
  ```

- **Explanation:** For 6, the sizes at most 6 are 3 and 5 (floor 5) and the sizes at least 6 are 8 and 12 (ceiling 8). For 1 nothing is at most 1, so the floor is `null`.
- **Hints:**
  - **Hint 1:** Two answers need two variables that start as "nothing yet".
  - **Hint 2:** A value can improve the floor (if it is at most `target` and larger than the floor so far), the ceiling, or both when it equals `target`. Use two separate `if` statements.
  - **Hint 3:** `floor = null`, `ceiling = null`; for each value: if it is at most `target` and (`floor` is `null` or the value is above `floor`), set `floor`; if it is at least `target` and (`ceiling` is `null` or the value is below `ceiling`), set `ceiling`; return both.
- **Starter code:**

  ```js
  function floorAndCeiling(values, target) {
    // TODO: one pass that tracks the largest value <= target and the smallest value >= target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Parallel Arrays Lookup

- **Difficulty:** Basic
- **Concepts:** using a found position to read a second array, arrays of different lengths
- **Problem description:** A small program keeps names in one array and phone numbers in another, where `phones[i]` belongs to `names[i]`. Write `phoneForName(names, phones, name)`, which finds the first position of `name` in `names` and returns the phone at the same position. Return `null` if the name is not listed, or if there is no phone recorded at that position (the `phones` array may be shorter than `names`).
- **Input:** `names`, an array of strings; `phones`, an array of strings; `name`, a string.
- **Output:** The phone string, or `null`.
- **Constraints:** `0 <= names.length <= 1000`, `0 <= phones.length <= 1000`.
- **Example:**

  ```text
  Input:  phoneForName(['Ana', 'Ben'], ['111', '222'], 'Ben')
  Output: '222'
  Input:  phoneForName(['Ana'], ['111'], 'Zed')
  Output: null
  Input:  phoneForName(['Ana', 'Ben'], ['111'], 'Ben')
  Output: null
  ```

- **Explanation:** `Ben` is at position 1, and `phones[1]` is `'222'`. `Zed` is not listed. In the third call `Ben` is found, but `phones` has no slot 1.
- **Hints:**
  - **Hint 1:** The search runs on one array, and the answer is read from the other.
  - **Hint 2:** After a match, check that the position exists in `phones` (is `index` below `phones.length`?) before reading it.
  - **Hint 3:** for each index in `names`: if it matches `name`, return `phones[index]` if `index < phones.length`, otherwise `null`; after the loop return `null`.
- **Starter code:**

  ```js
  function phoneForName(names, phones, name) {
    // TODO: find name in names, then return the phone at the same position, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Search Inside a Range

- **Difficulty:** Basic
- **Concepts:** a scan limited to part of the array, clamping out-of-range bounds, an index relative to the whole array
- **Problem description:** Sometimes only part of an array should be searched, such as one page of results. Write `indexInRange(items, target, start, end)`, which searches only the positions from `start` (included) up to `end` (not included) and returns the first matching index, as an index of the **whole** array. A `start` below 0 counts as 0, and an `end` above `items.length` counts as `items.length`. If nothing is left to search, return `-1`.
- **Input:** `items`, an array; `target`; `start` and `end`, whole numbers (possibly negative or too large).
- **Output:** The index in `items` of the first match inside the range, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Never read outside the array.
- **Example:**

  ```text
  Input:  indexInRange([4, 8, 15, 8, 16], 8, 2, 5)
  Output: 3
  Input:  indexInRange([4, 8, 15], 8, 2, 3)
  Output: -1
  Input:  indexInRange([4, 8, 15], 4, -5, 100)
  Output: 0
  ```

- **Explanation:** Positions 2, 3 and 4 hold 15, 8 and 16, so the first `8` in that range is at index 3 (the `8` at index 1 is outside it). In the second call only the `15` is searched. In the third call the range is clamped to the whole array.
- **Hints:**
  - **Hint 1:** First decide which positions are really allowed. What are the lowest and highest legal values of the loop variable?
  - **Hint 2:** Compute `low` as `start` or 0, whichever is larger, and `high` as `end` or `items.length`, whichever is smaller. The loop runs from `low` while `index < high`.
  - **Hint 3:** `low` = start, raised to 0 if negative; `high` = end, lowered to the length if larger; for index from `low` while below `high`: if the item equals the target, return the index; after the loop return `-1`.
- **Starter code:**

  ```js
  function indexInRange(items, target, start, end) {
    // TODO: search only positions start (included) to end (not included), clamped to the array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 31: Fix the Sentinel

- **Difficulty:** Intermediate
- **Concepts:** a push-based sentinel, removing the guard, phantom hits
- **Problem description:** `fixedSentinelSearch` pushes the target onto the end of the array as a guard, so that its loop needs no bounds test. It has two bugs: it leaves the guard in the array, so the caller's array grows on every call, and for a target that is not in the array it returns the position of the guard, which does not exist in the original array. Fix both. It must return the first index in the **original** array, or `-1`, and leave the array as it was.
- **Input:** `items`, an array (possibly empty); `target`.
- **Output:** The first index of `target`, or `-1`. `items` is unchanged afterwards.
- **Constraints:** `0 <= items.length <= 1000`. Keep the guard and the single-test loop.
- **Example:**

  ```text
  items = [4, 8, 15, 16]
  Input:  fixedSentinelSearch(items, 15)
  Output: 2
  Input:  fixedSentinelSearch(items, 99)
  Output: -1      (items is still [4, 8, 15, 16])
  Input:  fixedSentinelSearch([], 5)
  Output: -1
  ```

- **Explanation:** For `99` the loop runs until it reaches the guard at index 4, and the buggy function returns 4. The original array has only indexes 0 to 3, so 4 means "found nothing real". For an empty array the guard sits at index 0, also not a real position.
- **Hints:**
  - **Hint 1:** What was the length of the array before the guard was added? A real hit must be below it.
  - **Hint 2:** Remember the original length in a variable before pushing, and take the guard off again with `pop()` before you return.
  - **Hint 3:** `originalLength` = the length; push the target; scan with the single test; pop the guard; if the stopping index is below `originalLength` return it, otherwise return `-1`.
- **Starter code:**

  ```js
  function fixedSentinelSearch(items, target) {
    // TODO: fix the two bugs (the guard is never removed, and a guard hit is reported as a real hit)
    items.push(target);
    let index = 0;
    while (items[index] !== target) {
      index += 1;
    }
    return index;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Guard Value for a Rule

- **Difficulty:** Intermediate
- **Concepts:** a sentinel that satisfies a rule instead of equalling a target, removing the bounds test
- **Problem description:** A sentinel does not have to be a copy of the target. It only has to be a value that makes the loop stop. Write `firstOverWithGuard(numbers, limit)`, which returns the index of the first number **greater than** `limit`, or `-1`. Push a guard that is certain to be greater than `limit`, scan with the single test `numbers[index] <= limit` (no bounds test), remove the guard, and report a real hit only if it lies inside the original array.
- **Input:** `numbers`, an array of whole numbers (possibly empty); `limit`, a whole number.
- **Output:** The first index with `numbers[index] > limit`, or `-1`. `numbers` is unchanged afterwards.
- **Constraints:** `0 <= numbers.length <= 1000`. `limit + 1` is always greater than `limit` for whole numbers.
- **Example:**

  ```text
  Input:  firstOverWithGuard([3, 9, 4, 12], 8)
  Output: 1
  Input:  firstOverWithGuard([3, 4], 8)
  Output: -1
  Input:  firstOverWithGuard([], 8)
  Output: -1
  ```

- **Explanation:** In the first call, `9` is the first number above 8. In the second, the loop passes both numbers, stops on the guard `9` at index 2 (which is outside the original array), and the answer is `-1`.
- **Hints:**
  - **Hint 1:** Which value is guaranteed to make the test "is this over the limit?" succeed?
  - **Hint 2:** Push `limit + 1`. Then `while (numbers[index] <= limit)` cannot run off the end. Remember the original length before pushing.
  - **Hint 3:** `originalLength` = the length; push `limit + 1`; `index = 0`; while the number at `index` is at most `limit`, add 1; pop the guard; return `index` if it is below `originalLength`, else `-1`.
- **Starter code:**

  ```js
  function firstOverWithGuard(numbers, limit) {
    // TODO: push a guard that is over the limit, scan with one test, pop it, then decide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Stop at a Perfect Score

- **Difficulty:** Intermediate
- **Concepts:** a best-so-far scan, early exit when the best possible value is reached, counting looks
- **Problem description:** Finding the highest score normally means looking at every score. But if you already hold the **perfect** score, no later score can beat it, so the scan can stop. Write `bestScoreWithCeiling(scores, perfect)`, which returns the highest score and the number of scores looked at. Stop as soon as the best score so far equals `perfect`.
- **Input:** `scores`, an array of whole numbers none of which is above `perfect` (possibly empty); `perfect`, the highest possible score.
- **Output:** `{ best, looks }`. For an empty list, `best` is `null` and `looks` is `0`.
- **Constraints:** `0 <= scores.length <= 1000`. A look is one score examined.
- **Example:**

  ```text
  Input:  bestScoreWithCeiling([70, 100, 55, 90], 100)
  Output: { best: 100, looks: 2 }
  Input:  bestScoreWithCeiling([70, 85, 60], 100)
  Output: { best: 85, looks: 3 }
  Input:  bestScoreWithCeiling([], 100)
  Output: { best: null, looks: 0 }
  ```

- **Explanation:** In the first call the second score is the perfect 100, so `55` and `90` are never examined. In the second call nobody reaches 100, so all three scores are looked at.
- **Hints:**
  - **Hint 1:** Where in the loop should the question "can anything still beat this?" be asked?
  - **Hint 2:** Start `best` from the first score and count it as one look. At the top of each later pass, stop if `best` already equals `perfect`.
  - **Hint 3:** if empty, return `null` and 0; `best` = first score, `looks` = 1; for each later score: if `best` equals `perfect`, stop; add 1 to `looks`; if the score is above `best`, update `best`; return both.
- **Starter code:**

  ```js
  function bestScoreWithCeiling(scores, perfect) {
    // TODO: return the highest score and how many scores were examined, stopping at a perfect score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Search From Both Ends

- **Difficulty:** Intermediate
- **Concepts:** examining both ends alternately, a deterministic comparison count, the middle item tested once
- **Problem description:** If a target is usually near the front **or** the back, a search can work inwards from both ends. Write `searchFromBothEnds(items, target)`. In each round, test the item at the left pointer; if it matches, stop. Then, if the right pointer is at a different position, test the item at the right pointer; if it matches, stop. Then move both pointers one step inward. Return the index of the match and the number of comparisons. With several matches, the answer is the one this order meets first.
- **Input:** `items`, an array (possibly empty); `target`.
- **Output:** `{ index, comparisons }`, with `index` equal to `-1` when the target is missing.
- **Constraints:** `0 <= items.length <= 1000`. Each position is tested at most once, so the middle item of an odd-length list is tested once.
- **Example:**

  ```text
  Input:  searchFromBothEnds([1, 2, 3, 4, 5], 5)
  Output: { index: 4, comparisons: 2 }
  Input:  searchFromBothEnds([1, 2, 3, 4, 5], 3)
  Output: { index: 2, comparisons: 5 }
  Input:  searchFromBothEnds([1, 2, 3, 4], 9)
  Output: { index: -1, comparisons: 4 }
  ```

- **Explanation:** For `5`, round 1 tests the left item `1` and then the right item `5`: 2 comparisons. For `3`, the first two rounds test 1, 5, 2, 4, and round 3 reaches the single middle item `3` as the fifth comparison. A missing target tests all four items.
- **Hints:**
  - **Hint 1:** Use two index variables, `left` starting at 0 and `right` at the last index, and loop while `left <= right`.
  - **Hint 2:** Count a comparison before each test. Test the right item only when `right !== left`, so the middle item is never tested twice.
  - **Hint 3:** while `left <= right`: count and test `items[left]`; if `right !== left`, count and test `items[right]`; then `left` goes up by 1 and `right` down by 1; after the loop return `-1` and the count.
- **Starter code:**

  ```js
  function searchFromBothEnds(items, target) {
    // TODO: alternate between the left and right ends, counting comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Counting Searcher

- **Difficulty:** Intermediate
- **Concepts:** a class with state, exact comparison counting across many searches, hits and misses, average cost
- **Problem description:** A service answers many searches over one list and wants to report their cost. Build the class `CountingSearcher`. `new CountingSearcher(items)` keeps the list. `search(target)` scans front to back, counts one comparison per item tested, and returns the first index of `target` or `-1`; every call counts as a search, and a call that finds the target counts as a hit. `stats()` returns `{ searches, hits, misses, comparisons }`. `averageComparisons()` returns the total comparisons divided by the number of searches, or `0` before any search.
- **Input:** `items`, an array given to the constructor; `target` values given to `search`.
- **Output:** As described for each method.
- **Constraints:** `0 <= items.length <= 1000`. Do not copy or change the list. The counters only ever grow.
- **Example:**

  ```text
  const searcher = new CountingSearcher([4, 8, 15]);
  searcher.search(8)           returns 1    (2 comparisons)
  searcher.search(99)          returns -1   (3 comparisons)
  searcher.stats()             returns { searches: 2, hits: 1, misses: 1, comparisons: 5 }
  searcher.averageComparisons() returns 2.5
  ```

- **Explanation:** Finding `8` tests `4` and `8`: 2 comparisons. Searching for `99` tests all three items: 3 more. Two searches, one hit, one miss, 5 comparisons in total, and `5 / 2 = 2.5`.
- **Hints:**
  - **Hint 1:** The class must remember four numbers between calls. Where do an object's remembered values live?
  - **Hint 2:** Store them as `this.searches`, `this.hits` and `this.comparisons` in the constructor, and update them inside `search`. Misses are `searches - hits`.
  - **Hint 3:** constructor: keep the items, set the three counters to 0; `search`: add 1 to searches, scan with a comparison count, on a hit add 1 to hits and return the index, otherwise return `-1`; `averageComparisons`: 0 if no searches, else comparisons divided by searches.
- **Starter code:**

  ```js
  class CountingSearcher {
    constructor(items) {
      // TODO: keep the items and set up the counters
    }

    search(target) {
      // TODO: scan front to back, count comparisons, update searches and hits, return the index or -1
    }

    stats() {
      // TODO: return { searches, hits, misses, comparisons }
    }

    averageComparisons() {
      // TODO: return comparisons divided by searches, or 0 before any search
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 36: Slot Average Versus Value Average

- **Difficulty:** Intermediate
- **Concepts:** average case under two different assumptions, duplicates, a search inside a loop
- **Problem description:** "The average cost of a successful search" needs an assumption about which target is asked for, and duplicates make the choice matter. A front-to-back search for a value costs its **first index plus 1** comparisons. Write `hitAverages(items)`, which returns two averages. `bySlot` assumes every **slot** is equally likely to be the one asked about (so a value that fills many slots is asked for more often). `byValue` assumes every **distinct value** is equally likely. Write the first-index scan yourself.
- **Input:** `items`, a non-empty array of numbers or strings, possibly with repeats.
- **Output:** `{ bySlot, byValue }`, both numbers.
- **Constraints:** `1 <= items.length <= 500`. For each slot, the cost is the cost of searching for the value in that slot.
- **Example:**

  ```text
  Input:  hitAverages([5, 5, 5, 9])
  Output: { bySlot: 1.75, byValue: 2.5 }
  Input:  hitAverages([1, 2, 3, 4])
  Output: { bySlot: 2.5, byValue: 2.5 }
  Input:  hitAverages([7])
  Output: { bySlot: 1, byValue: 1 }
  ```

- **Explanation:** In `[5, 5, 5, 9]` three slots hold `5` (cost 1 each) and one holds `9` (cost 4): the slot average is `7 / 4 = 1.75`. There are only two distinct values, costing 1 and 4: the value average is `5 / 2 = 2.5`.
- **Hints:**
  - **Hint 1:** First write a small function that returns the first index of a value. Then use it once per slot.
  - **Hint 2:** The slot average adds the cost of every slot. The value average adds the cost only for the slot where a value appears for the first time, and counts those slots.
  - **Hint 3:** for each slot: `first` = first index of `items[slot]`; add `first + 1` to the slot total; if `first` equals `slot`, add the same cost to the value total and 1 to the distinct count; return the two totals divided by the length and by the distinct count.
- **Starter code:**

  ```js
  function hitAverages(items) {
    // TODO: return { bySlot, byValue }, the two average costs of a successful front-to-back search
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Find Next Button

- **Difficulty:** Intermediate
- **Concepts:** a class that remembers where a scan stopped, resuming a search, wrapping around
- **Problem description:** A text editor's "Find next" button jumps to the next match after the current one. Build the class `FindCursor`. `new FindCursor(items, target)` remembers the list and the target and starts before the first item. `next()` scans forward from where the previous scan stopped and returns the index of the next occurrence. When there are no more occurrences, it returns `-1` and starts over, so the following call begins at the front again. `reset()` starts over immediately.
- **Input:** `items`, an array; `target`.
- **Output:** `next()` returns an index or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. Each call to `next()` scans only the items after the previous match, never the whole list again.
- **Example:**

  ```text
  const cursor = new FindCursor(['a', 'b', 'a', 'c', 'a'], 'a');
  cursor.next()   returns 0
  cursor.next()   returns 2
  cursor.next()   returns 4
  cursor.next()   returns -1    (no more matches, the cursor starts over)
  cursor.next()   returns 0
  ```

- **Explanation:** After each match the cursor stores the position just after it. The fourth call has nothing left to scan, so it reports `-1` and resets the stored position to 0, and the fifth call finds the first `'a'` again.
- **Hints:**
  - **Hint 1:** The object needs one number that says where the next scan begins.
  - **Hint 2:** After a match at `index`, store `index + 1`. When the scan reaches the end without a match, store `0` and return `-1`.
  - **Hint 3:** constructor: keep the items and the target, `position = 0`; `next`: for each index from `position` up: on a match store `index + 1` and return `index`; after the loop store `0` and return `-1`; `reset`: store `0`.
- **Starter code:**

  ```js
  class FindCursor {
    constructor(items, target) {
      // TODO: keep the items and the target, and start scanning at position 0
    }

    next() {
      // TODO: scan from the stored position, remember where to resume, return the index or -1
    }

    reset() {
      // TODO: start over from the front
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: First Outside the Quotes

- **Difficulty:** Intermediate
- **Concepts:** a string scan with a state flag, a match rule that depends on what came before
- **Problem description:** A tiny spreadsheet reader splits a line at the first comma, but commas inside double quotes belong to the text and must be ignored. Write `firstOutsideQuotes(text, target)`, which returns the index of the first occurrence of the character `target` that is **not** inside a double-quoted section. Every `"` character switches between "outside" and "inside". An unterminated quote keeps everything after it inside.
- **Input:** `text`, a string; `target`, a one-character string that is not `"`.
- **Output:** The index of the first outside occurrence of `target`, or `-1`.
- **Constraints:** `0 <= text.length <= 1000`. Quote characters are never matches themselves.
- **Example:**

  ```text
  Input:  firstOutsideQuotes('say "a,b", c,d', ',')
  Output: 9
  Input:  firstOutsideQuotes('"x,y"', ',')
  Output: -1
  Input:  firstOutsideQuotes('a;b', ';')
  Output: 1
  ```

- **Explanation:** In the first text the comma at index 6 sits between the quotes at indexes 4 and 8, so it does not count. The comma at index 9 is outside, so the answer is 9.
- **Hints:**
  - **Hint 1:** The same character can be a match or not, depending on what the scan has seen before. What must the scan remember?
  - **Hint 2:** Keep a flag `insideQuotes`. Flip it on every `"`. Test for the target only while the flag is off.
  - **Hint 3:** `insideQuotes = false`; for each index: if the character is `"`, flip the flag; otherwise, if the flag is off and the character equals `target`, return the index; after the loop return `-1`.
- **Starter code:**

  ```js
  function firstOutsideQuotes(text, target) {
    // TODO: return the index of the first target character that is outside double quotes, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: First Repeated Character

- **Difficulty:** Intermediate
- **Concepts:** a search inside a search, counting comparisons, why the cost depends on the alphabet
- **Problem description:** Write `firstRepeatedCharacter(text)`, which finds the first position whose character already appeared earlier in the text. For each position `i`, run a linear search over the positions before it (`0` to `i - 1`) and stop at the first position that holds the same character. Use no `Set`, `Map` or built-in search. Return the character, its index and the total number of character comparisons made by the inner searches.
- **Input:** `text`, a string (possibly empty).
- **Output:** `{ character, index, comparisons }`. When no character repeats, `character` is `null` and `index` is `-1`, and `comparisons` is the total made.
- **Constraints:** `0 <= text.length <= 1000`. Count one comparison each time two characters are compared.
- **Example:**

  ```text
  Input:  firstRepeatedCharacter('abcba')
  Output: { character: 'b', index: 3, comparisons: 5 }
  Input:  firstRepeatedCharacter('abc')
  Output: { character: null, index: -1, comparisons: 3 }
  Input:  firstRepeatedCharacter('')
  Output: { character: null, index: -1, comparisons: 0 }
  ```

- **Explanation:** In `'abcba'`, position 1 compares with `a` (1), position 2 with `a`, `b` (2 more), and position 3 (`b`) compares with `a` and then `b`, which matches: 2 more, 5 in total. In `'abc'` nothing repeats: 0 + 1 + 2 = 3 comparisons.
- **Hints:**
  - **Hint 1:** For one position, "has this character appeared before?" is itself a linear search, over a shorter list.
  - **Hint 2:** Use an outer loop over positions and an inner loop over the positions before the current one. Count a comparison at the top of the inner loop body.
  - **Hint 3:** for each position `i`: for each `j` from 0 to `i - 1`: count a comparison; if `text[j]` equals `text[i]`, return the character, `i` and the count; after both loops return `null`, `-1` and the count.
- **Starter code:**

  ```js
  function firstRepeatedCharacter(text) {
    // TODO: return { character, index, comparisons } for the first character seen before, else nulls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Nearest Cell to a Start

- **Difficulty:** Intermediate
- **Concepts:** a full grid scan for the smallest distance, tie by scan order, early exit at distance 0
- **Problem description:** A robot stands on cell `(startRow, startCol)` of a warehouse grid and wants the closest cell that holds `target`. Distance is `|row - startRow| + |col - startCol|`. Write `nearestCell(grid, target, startRow, startCol)`, which returns the closest matching cell and its distance. Among equally close cells, return the first in reading order. A match on the start cell itself (distance 0) cannot be beaten, so the scan may stop there.
- **Input:** `grid`, an array of rows (possibly empty); `target`; `startRow` and `startCol`, whole numbers (the start cell is inside the grid).
- **Output:** `{ row, col, distance }`, or `null` if no cell holds `target`.
- **Constraints:** `0 <= rows <= 100`, `0 <= columns <= 100`. Use `Math.abs`.
- **Example:**

  ```text
  Input:  nearestCell([[1, 0, 1], [0, 0, 0], [1, 0, 1]], 1, 1, 1)
  Output: { row: 0, col: 0, distance: 2 }
  Input:  nearestCell([[0, 0], [0, 1]], 1, 0, 0)
  Output: { row: 1, col: 1, distance: 2 }
  Input:  nearestCell([[0, 0]], 9, 0, 0)
  Output: null
  ```

- **Explanation:** In the first grid the four corners are all at distance 2 from the centre, so the first one in reading order, `(0, 0)`, wins. In the second grid the only `1` is two steps from the start. The third grid has no `9`.
- **Hints:**
  - **Hint 1:** Matching cells further along could be closer, so a normal "first match" return is too early.
  - **Hint 2:** Keep the best match so far (or `null`) and replace it only when a new match is **strictly** closer. That keeps the first of equal distances.
  - **Hint 3:** `best = null`; for each cell in reading order: if it equals `target`, compute its distance; if `best` is `null` or the distance is smaller, store the cell and distance, and if the distance is 0 return it at once; return `best` after both loops.
- **Starter code:**

  ```js
  function nearestCell(grid, target, startRow, startCol) {
    // TODO: return { row, col, distance } of the matching cell closest to the start, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 41: Min and Max in Fewer Comparisons

- **Difficulty:** Medium
- **Concepts:** counting comparisons exactly, a scan in pairs, `3n / 2` instead of `2n`
- **Problem description:** Finding both the smallest and the largest number with two separate scans costs about `2(n - 1)` comparisons between numbers. Scanning in **pairs** needs fewer. Write `minMaxWithCount(numbers)`. For an odd length, start with `min` and `max` both equal to the first number and take the rest in pairs. For an even length, compare the first two numbers (1 comparison) to set `min` and `max`, then take the rest in pairs. For each pair: compare its two numbers (1), compare the larger with `max` (1) and the smaller with `min` (1). Count only comparisons between two numbers.
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** `{ min, max, comparisons }`.
- **Constraints:** `1 <= numbers.length <= 1000`. Use the pair method described, not two separate scans.
- **Example:**

  ```text
  Input:  minMaxWithCount([3, 9, 1, 7])
  Output: { min: 1, max: 9, comparisons: 4 }
  Input:  minMaxWithCount([4, 2, 8])
  Output: { min: 2, max: 8, comparisons: 3 }
  Input:  minMaxWithCount([5])
  Output: { min: 5, max: 5, comparisons: 0 }
  ```

- **Explanation:** For `[3, 9, 1, 7]`: comparing `3` with `9` sets `min = 3`, `max = 9` (1 comparison). The pair `1, 7` costs 3: `1` against `7`, the larger `7` against `max`, the smaller `1` against `min`. Total 4, where two separate scans would need 6.
- **Hints:**
  - **Hint 1:** The smaller of a pair can never be the overall maximum, and the larger can never be the overall minimum. How does that save work?
  - **Hint 2:** Decide by the parity of the length where the pairs start (index 1 for odd lengths, index 2 for even ones) and step the loop by 2.
  - **Hint 3:** initialise `min`, `max` and the start index by parity; for each pair: count 1 and order the two numbers into `small` and `large`; count 1 and compare `large` with `max`; count 1 and compare `small` with `min`.
- **Starter code:**

  ```js
  function minMaxWithCount(numbers) {
    // TODO: pairwise scan; return { min, max, comparisons } counting number-to-number comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Word Search in a Letter Grid

- **Difficulty:** Medium
- **Concepts:** a grid scan with a string match at each cell, a scan inside a scan, early exit on the first mismatch
- **Problem description:** A puzzle grid holds one letter per cell. A word is hidden either **to the right** (along a row) or **downwards** (along a column). Write `findWordInGrid(grid, word)`, which returns where the word starts and in which direction. Try the start cells in reading order and, at each cell, `'right'` before `'down'`. Compare letter by letter, and give up at the first mismatch or when the word would leave the grid.
- **Input:** `grid`, a rectangular array of rows of one-letter strings (possibly empty); `word`, a non-empty string.
- **Output:** `{ row, col, direction }` for the first match, or `null`.
- **Constraints:** `0 <= rows, columns <= 50`, `1 <= word.length <= 50`. Compare with `===`.
- **Example:**

  ```text
  grid = [['c', 'a', 't'],
          ['o', 'x', 'a'],
          ['w', 'x', 'p']]
  Input:  findWordInGrid(grid, 'cat')
  Output: { row: 0, col: 0, direction: 'right' }
  Input:  findWordInGrid(grid, 'tap')
  Output: { row: 0, col: 2, direction: 'down' }
  Input:  findWordInGrid(grid, 'dog')
  Output: null
  ```

- **Explanation:** `'cat'` reads along row 0 from the top-left cell. `'tap'` starts at the top-right `t` and goes down the last column: `t`, `a`, `p`. Going right from that `t` fails at once because the grid ends. No cell holds a `d`.
- **Hints:**
  - **Hint 1:** Split the job: one small function checks "does the word match starting here, going this way?", and the loops try every start cell.
  - **Hint 2:** For direction `right` the column grows by 1 per letter, for `down` the row does. Before reading a cell, check that it exists.
  - **Hint 3:** `matchesAt(row, col, rowStep, colStep)`: for each letter position `k`, compute the cell `k` steps along; if it is outside the grid or differs from `word[k]`, return `false`; after all letters return `true`. Then loop over start cells and try right, then down.
- **Starter code:**

  ```js
  function findWordInGrid(grid, word) {
    // TODO: return { row, col, direction } of the first start cell where word reads right or down, else null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Skip Ahead Using What You Know

- **Difficulty:** Medium
- **Concepts:** using extra knowledge to skip impossible positions, counting comparisons, why the worst case stays `n`
- **Problem description:** Usually a linear search cannot skip anything. But suppose **neighbouring items differ by at most `maxStep`** (a temperature log, say). If the item at index `i` is `gap` away from the target, the target needs at least `ceil(gap / maxStep)` steps to appear, so the positions in between are impossible. Write `stepSearch(items, target, maxStep)`, which tests the item at `i`, returns on a match, and otherwise jumps ahead by `Math.ceil(gap / maxStep)` positions, where `gap = Math.abs(items[i] - target)`. Return the index of the first occurrence and the number of items tested.
- **Input:** `items`, an array of whole numbers in which neighbouring items differ by at most `maxStep`; `target`, a whole number; `maxStep`, a whole number `1` or more.
- **Output:** `{ index, comparisons }`, with `index` equal to `-1` if the target is missing.
- **Constraints:** `0 <= items.length <= 1000`. The result must equal that of a plain linear search.
- **Example:**

  ```text
  Input:  stepSearch([4, 5, 6, 7, 8, 7, 6], 8, 1)
  Output: { index: 4, comparisons: 2 }
  Input:  stepSearch([4, 5, 6, 7, 8, 7, 6], 9, 1)
  Output: { index: -1, comparisons: 2 }
  Input:  stepSearch([10, 12, 11, 9, 7, 8], 7, 2)
  Output: { index: 4, comparisons: 3 }
  ```

- **Explanation:** In the first call `4` is 4 away from 8 and neighbours change by at most 1, so indexes 1, 2 and 3 cannot be 8: jump 4 places to index 4, which holds `8`. Two comparisons instead of five. For `9` the jumps are 5 places and then 2 places, which leaves the array.
- **Hints:**
  - **Hint 1:** If the current item is 4 away from the target and each step changes the value by at most 1, how many positions are impossible?
  - **Hint 2:** The next position that could hold the target is `gap / maxStep` places ahead, rounded up. Use `Math.ceil`. Since the gap is at least 1 when the item does not match, the jump is at least 1.
  - **Hint 3:** `index = 0`; while `index < length`: count a comparison; if the item equals the target, return; otherwise `index` grows by the rounded-up gap divided by `maxStep`; after the loop return `-1`.
- **Starter code:**

  ```js
  function stepSearch(items, target, maxStep) {
    // TODO: linear search that jumps ahead by ceil(gap / maxStep) after each failed comparison
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Transpose on Hit

- **Difficulty:** Medium
- **Concepts:** a self-organising list, moving popular items forward, counting total cost across searches
- **Problem description:** If the same items are searched for again and again, a list that **learns** gets cheaper to search. In the *transpose* rule, an item found at index `i` greater than 0 swaps places with the item before it, so popular items drift towards the front one step at a time (unlike "move to the front", which jumps). Build the class `TransposeList`. `new TransposeList(items)` stores a **copy** of the list. `search(target)` scans front to back counting one comparison per item tested, applies the rule on a hit, and returns `{ found, comparisons }`. `toArray()` returns a copy of the current order and `totalComparisons()` the sum over all searches so far.
- **Input:** `items`, an array; `target` values for `search`.
- **Output:** As described for each method.
- **Constraints:** `0 <= items.length <= 1000`. The array passed to the constructor must never be changed. A missing target changes nothing.
- **Example:**

  ```text
  const list = new TransposeList(['a', 'b', 'c', 'd']);
  list.search('d')      returns { found: true, comparisons: 4 }
  list.toArray()        returns ['a', 'b', 'd', 'c']
  list.search('d')      returns { found: true, comparisons: 3 }
  list.search('d')      returns { found: true, comparisons: 2 }
  list.toArray()        returns ['d', 'a', 'b', 'c']
  ```

- **Explanation:** Each search for `d` costs one comparison less than the one before, because `d` moves up one place after every hit. A plain list would have charged 4 each time.
- **Hints:**
  - **Hint 1:** Do the swap only after the scan has found the item, and only if it is not already at index 0.
  - **Hint 2:** Swap `items[index]` with `items[index - 1]` using a temporary variable. Add the comparisons of every search to a running total, hit or miss.
  - **Hint 3:** constructor: store `items.slice()` and a total of 0; `search`: scan counting comparisons; on a hit swap with the previous slot if `index > 0`, add the count to the total and return `found: true`; after the loop add the count and return `found: false`.
- **Starter code:**

  ```js
  class TransposeList {
    constructor(items) {
      // TODO: store a copy of the items and a running total of comparisons
    }

    search(target) {
      // TODO: scan, count comparisons, swap the found item one place forward, return { found, comparisons }
    }

    toArray() {
      // TODO: return a copy of the current order
    }

    totalComparisons() {
      // TODO: return the comparisons made by all searches so far
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Unsorted Set From Scratch

- **Difficulty:** Medium
- **Concepts:** a set built on linear search, the cost of keeping items unique, counting comparisons across operations
- **Problem description:** A **set** holds each value at most once. Build `UnsortedSet` on a plain array and linear search, with no `Set`, `Map` or built-in search. `add(value)` returns `true` if added and `false` if already present. `has(value)` says whether it is present. `remove(value)` returns `true` if removed and `false` if absent; to remove, move the **last** item into the freed slot and drop the last slot, so nothing shifts. `size()` returns the number of values, `toArray()` a copy of them, and `comparisons()` the total number of items tested by all `add`, `has` and `remove` calls so far.
- **Input:** Values of any kind that can be compared with `===`.
- **Output:** As described for each method.
- **Constraints:** At most 1000 values. Count one comparison per item tested; a scan that finds the value stops at it.
- **Example:**

  ```text
  const set = new UnsortedSet();
  set.add(5)       returns true     (0 comparisons: the set is empty)
  set.add(7)       returns true     (1 comparison)
  set.add(5)       returns false    (1 comparison: found at once)
  set.has(7)       returns true     (2 comparisons)
  set.remove(5)    returns true     (1 comparison; 7 moves into slot 0)
  set.toArray()    returns [7]
  set.comparisons() returns 5
  ```

- **Explanation:** Every operation begins with a scan, so each pays for the items it tests. Adding `n` distinct values costs `0 + 1 + ... + (n - 1)` comparisons, which is why this set is slow for large data.
- **Hints:**
  - **Hint 1:** All three of `add`, `has` and `remove` start by looking for the value. Write that scan once as a helper method.
  - **Hint 2:** The helper returns the index or `-1` and adds to the comparison counter. For `remove`, `pop()` gives the last item; if the removed slot is still inside the array, overwrite it with that item.
  - **Hint 3:** helper `locate(value)`: scan, count each item tested, return the index or `-1`; `add`: if `locate` is not `-1` return `false`, else push and return `true`; `remove`: find the index; if `-1` return `false`; pop the last item and, if the index is still inside the array, store the popped item there.
- **Starter code:**

  ```js
  class UnsortedSet {
    constructor() {
      // TODO: start with an empty array and a comparison counter of 0
    }

    locate(value) {
      // TODO: linear search that counts comparisons; return the index or -1
    }

    add(value) {
      // TODO: add only if absent; return true when added
    }

    has(value) {
      // TODO: return whether value is present
    }

    remove(value) {
      // TODO: remove by moving the last item into the gap; return true when removed
    }

    size() {
      // TODO: return how many values are stored
    }

    toArray() {
      // TODO: return a copy of the stored values
    }

    comparisons() {
      // TODO: return the total comparisons so far
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 46: Find the Failing Case

- **Difficulty:** Medium
- **Concepts:** testing a search function against a trusted one, edge-case design, a function that throws
- **Problem description:** A teammate wrote `candidate(items, target)`, which should return the index of the **first** occurrence of `target` in `items`, or `-1`. Write `firstFailingCase(candidate, cases)`. For each case in order, compute the correct answer with your own hand-written linear search, call `candidate(items.slice(), target)` (a copy, so a candidate that changes its input cannot spoil later cases), and compare. A candidate that throws fails that case. Return the index of the first failing case, or `-1` if it passes them all.
- **Input:** `candidate`, a function; `cases`, an array of `{ items, target }` objects.
- **Output:** The index of the first failing case, or `-1`.
- **Constraints:** `0 <= cases.length <= 100`; each `items` array has at most 100 numbers. Do not use a built-in search for the reference answer.
- **Example:**

  ```text
  cases = [{ items: [4, 8, 15], target: 15 }, { items: [], target: 1 }, { items: [7, 7], target: 7 }]
  Input:  firstFailingCase(a candidate that returns -1 unless the target is the first item, cases)
  Output: 0
  Input:  firstFailingCase(a correct candidate, cases)
  Output: -1
  Input:  firstFailingCase(a candidate that returns the LAST index, cases)
  Output: 2
  ```

- **Explanation:** The first candidate gives up after the first item, so it fails on case 0, where `15` is at index 2. The "last index" candidate answers correctly for cases 0 and 1 (a single occurrence, and an empty list), and wrongly for case 2, where `7` occurs twice and the right answer is the first index, 0.
- **Hints:**
  - **Hint 1:** Writing the checker needs two things: a trusted way to get the right answer, and a way to run the candidate safely.
  - **Hint 2:** Put the call to `candidate` inside `try ... catch`. If it throws, the case fails and you can return its index straight away.
  - **Hint 3:** for each case index: compute `expected` with your own scan; try to compute `actual` by calling the candidate with a copy of the items; if it throws or `actual` differs from `expected`, return the case index; after all cases return `-1`.
- **Starter code:**

  ```js
  function firstFailingCase(candidate, cases) {
    // TODO: return the index of the first case where candidate disagrees with a trusted search, else -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Count-Ordered List

- **Difficulty:** Medium
- **Concepts:** a self-organising list by hit counts, keeping popular items near the front, counting comparisons
- **Problem description:** The *count* rule keeps a list ordered by how often each item has been found, most popular first. Build the class `FrequencyList`. `new FrequencyList(items)` stores the items in the given order, each with a hit count of 0. `search(target)` scans front to back counting one comparison per item tested. On a hit the item's count goes up by 1 and the item moves **forward** past every item with a **strictly smaller** count. Return `{ found, comparisons }`. `toArray()` returns the values in their current order and `countsArray()` the counts in the same order.
- **Input:** `items`, an array of distinct values; `target` values for `search`.
- **Output:** As described for each method.
- **Constraints:** `0 <= items.length <= 1000`. A missing target changes nothing. The list always has non-increasing counts from front to back.
- **Example:**

  ```text
  const list = new FrequencyList(['a', 'b', 'c', 'd']);
  list.search('c')        returns { found: true, comparisons: 3 }
  list.toArray()          returns ['c', 'a', 'b', 'd']
  list.search('d')        returns { found: true, comparisons: 4 }
  list.toArray()          returns ['c', 'd', 'a', 'b']
  list.search('d')        returns { found: true, comparisons: 2 }
  list.toArray()          returns ['d', 'c', 'a', 'b']
  list.countsArray()      returns [2, 1, 0, 0]
  ```

- **Explanation:** `c` is found with count 1 and moves past `b` and `a` (both 0). Later `d` reaches count 1, moves past `b` and `a`, and stops behind `c` because `c` also has count 1. The next search for `d` brings its count to 2, so it passes `c`.
- **Hints:**
  - **Hint 1:** Each entry needs two facts: its value and its count. Store small objects, not bare values.
  - **Hint 2:** After incrementing the count at `index`, repeat a swap with the entry before it, while that entry has a strictly smaller count and the entry is not at index 0.
  - **Hint 3:** `search`: scan counting comparisons; on a hit add 1 to that entry's count; `position = index`; while `position > 0` and the entry before has a smaller count: swap the two and decrease `position`; return `found: true`. After the scan return `found: false`.
- **Starter code:**

  ```js
  class FrequencyList {
    constructor(items) {
      // TODO: store one { value, count } entry per item, in the given order
    }

    search(target) {
      // TODO: scan, count comparisons, on a hit raise the count and move the entry forward
    }

    toArray() {
      // TODO: return the values in the current order
    }

    countsArray() {
      // TODO: return the hit counts in the current order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Many Targets, One Pass

- **Difficulty:** Medium
- **Concepts:** answering several searches with one scan, an early exit when all targets are found, a cheap "is this one of the targets?" test
- **Problem description:** To look up `m` targets, `m` separate searches over one list are wasteful. Write `firstPositionsOfAll(items, targets)`, which scans `items` **once** and returns, for each target, the index of its first occurrence (or `-1`), in the order of `targets`. Stop as soon as every target has been found. A `Map` from each target to its answer slot lets you ask "is this item one of the targets?" in one step. Also return how many items were looked at.
- **Input:** `items`, an array; `targets`, an array of **distinct** values.
- **Output:** `{ positions, looks }`. `positions[k]` is the first index of `targets[k]` in `items`, or `-1`. `looks` is the number of items examined.
- **Constraints:** `0 <= items.length <= 1000`, `0 <= targets.length <= 1000`. With no targets there is nothing to find and no item is looked at.
- **Example:**

  ```text
  Input:  firstPositionsOfAll([5, 3, 8, 3, 9], [8, 3, 7])
  Output: { positions: [2, 1, -1], looks: 5 }
  Input:  firstPositionsOfAll([5, 3, 8, 3, 9], [3, 8])
  Output: { positions: [1, 2], looks: 3 }
  Input:  firstPositionsOfAll([1, 2], [])
  Output: { positions: [], looks: 0 }
  ```

- **Explanation:** In the first call `7` is never found, so the scan has to reach the end. In the second call both targets are found by the third item, so the last two items are never looked at. Separate searches would have cost 3 + 2 looks for the two targets, and the single pass costs 3.
- **Hints:**
  - **Hint 1:** Keep a count of how many targets are still unfound, and stop the loop when it reaches 0.
  - **Hint 2:** Build a `Map` from target to its slot, and an answer array filled with `-1`. When an item is a target whose slot is still `-1`, record the index. Slot `0` is a real slot, so test `slot !== undefined`.
  - **Hint 3:** fill the map and the answer; `remaining` = number of targets; for each item while `remaining > 0`: count a look; get its slot from the map; if there is a slot and the answer there is still `-1`, store the index and decrease `remaining`.
- **Starter code:**

  ```js
  function firstPositionsOfAll(items, targets) {
    // TODO: one scan over items; return { positions, looks } for all targets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Shortest Gap Between Two Values

- **Difficulty:** Medium
- **Concepts:** one pass that remembers the latest position of each value, a search whose answer combines two kinds of hit
- **Problem description:** A text editor wants to know how close two words come to each other. Write `shortestGap(items, a, b)`, which returns the smallest distance `|i - j|` over all positions `i` holding `a` and all positions `j` holding `b`, or `-1` if either value does not occur. Comparing every position of `a` with every position of `b` works but is slow. Do it in **one pass**, remembering the latest position seen of each value.
- **Input:** `items`, an array of strings or numbers; `a` and `b`, two different values.
- **Output:** The smallest distance, or `-1`.
- **Constraints:** `0 <= items.length <= 10000`, `a !== b`.
- **Example:**

  ```text
  Input:  shortestGap(['x', 'a', 'y', 'b', 'a', 'b'], 'a', 'b')
  Output: 1
  Input:  shortestGap(['b', 'y', 'y', 'a'], 'a', 'b')
  Output: 3
  Input:  shortestGap(['a', 'a'], 'a', 'b')
  Output: -1
  ```

- **Explanation:** In the first list the pairs are `(a at 1, b at 3)` at distance 2, `(a at 4, b at 3)` at distance 1 and `(a at 4, b at 5)` at distance 1, so the smallest is 1. In the third list `b` never appears.
- **Hints:**
  - **Hint 1:** For any new item that equals `a`, which earlier `b` is the best partner? Only the most recent one can be closest.
  - **Hint 2:** Keep `lastA` and `lastB`, both starting at `-1`. When you meet `a`, update `lastA` and, if `lastB` is known, check the distance to it. Do the same for `b`.
  - **Hint 3:** `lastA = -1`, `lastB = -1`, `shortest = -1`; for each index: if the item is `a`, set `lastA` and, if `lastB` is not `-1`, offer `index - lastB` as a candidate; if it is `b`, set `lastB` and offer `index - lastA` if `lastA` is not `-1`; a candidate replaces `shortest` when `shortest` is `-1` or the candidate is smaller.
- **Starter code:**

  ```js
  function shortestGap(items, a, b) {
    // TODO: one pass; return the smallest distance between an a and a b, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Parking Ledger

- **Difficulty:** Medium
- **Concepts:** a small system built from several scans, first, last and all matches, search then remove, counting comparisons
- **Problem description:** A garage keeps its cars in an array of `{ plate, level }` objects, in arrival order. Build `ParkingLedger`, with each method built on a hand-written linear search. `park(plate, level)` adds a car and returns `true`, or returns `false` if the plate is already parked. `levelOf(plate)` returns its level or `null`. `leave(plate)` removes the car and returns `true` (`false` if not parked), keeping the others in order. `carsOnLevel(level)` returns the plates on that level in arrival order. `latestOnLevel(level)` returns the plate that arrived last on that level (scan from the back), or `null`. `size()` returns the number of cars. `comparisons()` returns the number of cars tested by all scans so far, one per car tested, including the scans inside `park` and `leave`.
- **Input:** Plates are strings, levels are whole numbers.
- **Output:** As described for each method.
- **Constraints:** At most 1000 cars. Do not count the shifting done by `leave`.
- **Example:**

  ```text
  const garage = new ParkingLedger();
  garage.park('AB1', 1)       returns true    (0 comparisons)
  garage.park('CD2', 2)       returns true    (1)
  garage.park('EF3', 1)       returns true    (2)
  garage.park('AB1', 3)       returns false   (1)
  garage.levelOf('CD2')       returns 2       (2)
  garage.carsOnLevel(1)       returns ['AB1', 'EF3']   (3)
  garage.latestOnLevel(1)     returns 'EF3'   (1)
  garage.leave('CD2')         returns true    (2)
  garage.carsOnLevel(1)       returns ['AB1', 'EF3']   (2)
  garage.comparisons()        returns 14
  ```

- **Explanation:** Each call pays for the cars its scan tests: a first-match scan (`levelOf`, and the lookup inside `park` and `leave`) stops at the match, the all-matches scan (`carsOnLevel`) always tests every car, and `latestOnLevel` stops at the first hit from the back. The comparison counts add up to 0 + 1 + 2 + 1 + 2 + 3 + 1 + 2 + 2 = 14.
- **Hints:**
  - **Hint 1:** Three methods need to find a plate. Write that scan once as a helper that also counts.
  - **Hint 2:** To remove while keeping order, copy each later car one slot to the left, then drop the last slot with `pop()`.
  - **Hint 3:** helper `locate(plate)`: scan, count each car tested, return the index or `-1`; `park`: reject if located, else push; `leave`: locate, shift the later cars left, pop; `carsOnLevel`: scan all cars collecting plates; `latestOnLevel`: scan from the back and return at the first match.
- **Starter code:**

  ```js
  class ParkingLedger {
    constructor() {
      // TODO: start with no cars and a comparison counter of 0
    }

    locate(plate) {
      // TODO: linear search by plate that counts comparisons; return the index or -1
    }

    park(plate, level) {
      // TODO: add the car unless the plate is already parked
    }

    levelOf(plate) {
      // TODO: return the level of the plate, or null
    }

    leave(plate) {
      // TODO: remove the car, keeping the order of the others
    }

    carsOnLevel(level) {
      // TODO: return the plates on that level in arrival order
    }

    latestOnLevel(level) {
      // TODO: return the most recently arrived plate on that level, or null
    }

    size() {
      // TODO: return the number of parked cars
    }

    comparisons() {
      // TODO: return the total number of cars tested by all scans so far
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

- [ ] I can write a first-occurrence scan with a comparison counter without looking at notes.
- [ ] I can scan backward to find the last occurrence and say why it can stop early.
- [ ] I can explain why a missing target always costs n comparisons.
- [ ] I can compute the average cost of a search from the position of each possible target.
- [ ] I can search strings, arrays of objects and grids, and say what "first" means in each.
- [ ] I can write a sentinel search that restores the array and avoids phantom hits.
- [ ] I can fix a search that gives up early, runs past the end or leaves only one loop.
- [ ] I can use comparison counts to explain when a linear scan is enough and when a lookup structure is worth building.
- [ ] I solved at least 40 of the 50 problems without opening the hints.

## Solutions and Explanations

### Solution 01: Search Report

```js
const assert = require('node:assert/strict');

function searchReport(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    comparisons += 1;
    if (items[index] === target) {
      return { found: true, index, comparisons };
    }
  }
  return { found: false, index: -1, comparisons };
}

assert.deepEqual(searchReport([7, 3, 9, 3], 9), { found: true, index: 2, comparisons: 3 });
assert.deepEqual(searchReport([7, 3, 9, 3], 5), { found: false, index: -1, comparisons: 4 });
assert.deepEqual(searchReport([], 5), { found: false, index: -1, comparisons: 0 });
assert.deepEqual(searchReport([3, 3, 3], 3), { found: true, index: 0, comparisons: 1 }); // additional test: first of several
console.log('Solution 01: all tests passed');
```

**Approach:** One loop tests each item in order. The counter goes up at the top of the body so that the winning comparison is counted too. The hit report is returned from inside the loop (early exit) and the "missing" report only after the loop, when every item has been tested.

**Dry run:** `searchReport([7, 3, 9, 3], 9)`.

| Step | `index` | `items[index]` | Equal to 9? | `comparisons` after |
|---|---|---|---|---|
| 1 | 0 | 7 | no | 1 |
| 2 | 1 | 3 | no | 2 |
| 3 | 2 | 9 | yes, `return` | 3 |

**Time complexity:** O(n), where n is `items.length`: best case 1 comparison, worst case n (last or missing).

**Space complexity:** O(1) auxiliary: a loop variable and a counter.

**Edge cases:** An empty list never enters the loop, so the report has 0 comparisons. A target at index 0 still counts one comparison.

**Additional test:** `searchReport([3, 3, 3], 3)` stops at the first `3` (also asserted above).

### Solution 02: First Capital Letter

```js
const assert = require('node:assert/strict');

function firstCapitalIndex(text) {
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (character >= 'A' && character <= 'Z') {
      return index;
    }
  }
  return -1;
}

assert.equal(firstCapitalIndex('hello World'), 6);
assert.equal(firstCapitalIndex('all lower 123'), -1);
assert.equal(firstCapitalIndex(''), -1);
assert.equal(firstCapitalIndex('Zebra'), 0); // additional test: capital at index 0 is a real answer
assert.equal(firstCapitalIndex('élan Ö'), -1); // accented capitals are outside A to Z
console.log('Solution 02: all tests passed');
```

**Approach:** The loop is the same as for an array. `text[index]` reads one character, and comparing one-character strings with `>=` and `<=` uses alphabetical (code) order, so a capital letter is exactly a character between `'A'` and `'Z'`. The first hit returns its index.

**Dry run:** `firstCapitalIndex('hello World')`.

| Step | `index` | `character` | Between `'A'` and `'Z'`? |
|---|---|---|---|
| 1 to 5 | 0 to 4 | `h`, `e`, `l`, `l`, `o` | no |
| 6 | 5 | space | no |
| 7 | 6 | `W` | yes, `return 6` |

**Time complexity:** O(n), where n is the number of characters; best case 1.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty string returns `-1`. A capital at index 0 returns `0`. Accented capitals such as `Ö` are outside `A` to `Z`, as the constraint says.

**Additional test:** `firstCapitalIndex('Zebra')` returns `0` (also asserted above).

### Solution 03: Last Sighting

```js
const assert = require('node:assert/strict');

function lastSighting(items, target) {
  let comparisons = 0;
  for (let index = items.length - 1; index >= 0; index--) {
    comparisons += 1;
    if (items[index] === target) {
      return { index, comparisons };
    }
  }
  return { index: -1, comparisons };
}

assert.deepEqual(lastSighting([5, 9, 5, 9, 5, 2], 9), { index: 3, comparisons: 3 });
assert.deepEqual(lastSighting([1, 2, 3], 7), { index: -1, comparisons: 3 });
assert.deepEqual(lastSighting([], 7), { index: -1, comparisons: 0 });
assert.deepEqual(lastSighting([4, 4, 4], 4), { index: 2, comparisons: 1 }); // additional test: the back is already a hit
console.log('Solution 03: all tests passed');
```

**Approach:** Walking from the back, the first match is by definition the last occurrence, so the scan can return immediately. A forward scan would have to test every item to be sure no later match exists, so the backward direction is cheaper whenever the target is near the end.

**Dry run:** `lastSighting([5, 9, 5, 9, 5, 2], 9)`.

| Step | `index` | `items[index]` | Equal to 9? | `comparisons` after |
|---|---|---|---|---|
| 1 | 5 | 2 | no | 1 |
| 2 | 4 | 5 | no | 2 |
| 3 | 3 | 9 | yes, `return` | 3 |

**Time complexity:** O(n), where n is `items.length`: best case 1 (target last), worst case n (target first or missing).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing target costs n. An empty list returns `-1` with 0 comparisons. When every item matches, the answer is the last index after 1 comparison.

**Additional test:** `lastSighting([4, 4, 4], 4)` returns `{ index: 2, comparisons: 1 }` (also asserted above).

### Solution 04: Occurrence Summary

```js
const assert = require('node:assert/strict');

function occurrenceSummary(items, target) {
  let count = 0;
  let first = -1;
  let last = -1;
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      count += 1;
      if (first === -1) {
        first = index;
      }
      last = index;
    }
  }
  return { count, first, last };
}

assert.deepEqual(occurrenceSummary([4, 8, 4, 1, 4], 4), { count: 3, first: 0, last: 4 });
assert.deepEqual(occurrenceSummary([4, 8], 5), { count: 0, first: -1, last: -1 });
assert.deepEqual(occurrenceSummary([9, 4, 9], 4), { count: 1, first: 1, last: 1 });
assert.deepEqual(occurrenceSummary([], 4), { count: 0, first: -1, last: -1 }); // additional test: empty list
console.log('Solution 04: all tests passed');
```

**Approach:** Three variables track what has been seen so far. `first` is written only while it is still `-1`, so it keeps the earliest index. `last` is overwritten on every match, so it ends as the latest index. There is no early `return`, because the count and the last index are not known until the end.

**Dry run:** `occurrenceSummary([4, 8, 4, 1, 4], 4)`.

| `index` | `items[index]` | Match? | `count` | `first` | `last` |
|---|---|---|---|---|---|
| start | | | 0 | -1 | -1 |
| 0 | 4 | yes | 1 | 0 | 0 |
| 1 | 8 | no | 1 | 0 | 0 |
| 2 | 4 | yes | 2 | 0 | 2 |
| 3 | 1 | no | 2 | 0 | 2 |
| 4 | 4 | yes | 3 | 0 | 4 |

**Time complexity:** O(n), where n is `items.length`, in every case: all n items are tested.

**Space complexity:** O(1) auxiliary: three counters.

**Edge cases:** A missing target and an empty list both give `{ count: 0, first: -1, last: -1 }`. A single match has `first === last`.

**Additional test:** `occurrenceSummary([], 4)` returns zeros and `-1`s (also asserted above).

### Solution 05: Which Comes First

```js
const assert = require('node:assert/strict');

function whichComesFirst(items, a, b) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === a) {
      return 'a';
    }
    if (items[index] === b) {
      return 'b';
    }
  }
  return 'neither';
}

assert.equal(whichComesFirst(['x', 'y', 'z'], 'z', 'y'), 'b');
assert.equal(whichComesFirst([1, 2, 3], 3, 9), 'a');
assert.equal(whichComesFirst([1, 2], 8, 9), 'neither');
assert.equal(whichComesFirst([5], 5, 6), 'a'); // additional test: one item, equal to a
console.log('Solution 05: all tests passed');
```

**Approach:** Two separate searches followed by an index comparison would work, but it scans twice. One scan is enough: the first item that equals either value settles the question, because everything before it matched neither. If the loop ends, neither value is present.

**Dry run:** `whichComesFirst(['x', 'y', 'z'], 'z', 'y')`.

| Step | `index` | `items[index]` | Equals `a` (`'z'`)? | Equals `b` (`'y'`)? | Action |
|---|---|---|---|---|---|
| 1 | 0 | `'x'` | no | no | continue |
| 2 | 1 | `'y'` | no | yes | `return 'b'` |

**Time complexity:** O(n), where n is `items.length`. The scan stops at the earlier of the two first occurrences; two separate scans would cost up to 2n.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `'neither'`. If only one value occurs, that one is returned when it is met. Because `a !== b`, the two `if` tests can never both be true for one item.

**Additional test:** `whichComesFirst([5], 5, 6)` returns `'a'` (also asserted above).


### Solution 06: Fixed Point Seat

```js
const assert = require('node:assert/strict');

function firstFixedPoint(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    if (numbers[index] === index) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstFixedPoint([4, 1, 7, 3]), 1);
assert.equal(firstFixedPoint([5, 6, 7]), -1);
assert.equal(firstFixedPoint([0, 9]), 0);
assert.equal(firstFixedPoint([]), -1);
assert.equal(firstFixedPoint([-1, 0, 2]), 2); // additional test: negative values never match
console.log('Solution 06: all tests passed');
```

**Approach:** The rule looks at the value and at the position together, which is why the loop variable appears on both sides of the comparison. The first slot that satisfies it returns its index, so the scan stops early.

**Dry run:** `firstFixedPoint([4, 1, 7, 3])`.

| Step | `index` | `numbers[index]` | Equal to `index`? | Action |
|---|---|---|---|---|
| 1 | 0 | 4 | no | continue |
| 2 | 1 | 1 | yes | `return 1` |

**Time complexity:** O(n), where n is `numbers.length`: best case 1, worst case n.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `-1`. A fixed point at index 0 returns `0`, which is a real answer.

**Additional test:** `firstFixedPoint([-1, 0, 2])` returns `2` (also asserted above).

### Solution 07: Time-Boxed Search

```js
const assert = require('node:assert/strict');

function searchWithBudget(items, target, budget) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    if (comparisons === budget) {
      return { status: 'gave up', index: -1, comparisons };
    }
    comparisons += 1;
    if (items[index] === target) {
      return { status: 'found', index, comparisons };
    }
  }
  return { status: 'missing', index: -1, comparisons };
}

assert.deepEqual(searchWithBudget([4, 8, 15, 16], 15, 3), { status: 'found', index: 2, comparisons: 3 });
assert.deepEqual(searchWithBudget([4, 8, 15, 16], 16, 3), { status: 'gave up', index: -1, comparisons: 3 });
assert.deepEqual(searchWithBudget([4, 8, 15, 16], 99, 4), { status: 'missing', index: -1, comparisons: 4 });
assert.deepEqual(searchWithBudget([4, 8, 15, 16], 4, 0), { status: 'gave up', index: -1, comparisons: 0 }); // additional test: zero budget
assert.deepEqual(searchWithBudget([], 4, 0), { status: 'missing', index: -1, comparisons: 0 }); // nothing left to test
console.log('Solution 07: all tests passed');
```

**Approach:** The budget check sits at the top of the loop body. The body only runs when an item is still untested, so reaching it with `comparisons === budget` means "allowed no more, yet work remains": `'gave up'`. Falling out of the loop means every item was tested within the budget, which is the only way to prove `'missing'`.

**Dry run:** `searchWithBudget([4, 8, 15, 16], 16, 3)`.

| Step | `index` | `comparisons` before | Budget spent? | Item tested | `comparisons` after |
|---|---|---|---|---|---|
| 1 | 0 | 0 | no | 4 | 1 |
| 2 | 1 | 1 | no | 8 | 2 |
| 3 | 2 | 2 | no | 15 | 3 |
| 4 | 3 | 3 | yes, `return 'gave up'` | not tested | 3 |

**Time complexity:** O(min(n, budget)), where n is `items.length`: never more than `budget` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A budget of 0 gives up at once on a non-empty list, but an empty list is `'missing'` because nothing is left untested. A target found on the very last allowed comparison is still `'found'`, because the budget is checked before the comparison.

**Additional test:** `searchWithBudget([4, 8, 15, 16], 4, 0)` gives up with 0 comparisons (also asserted above).

### Solution 08: Neighbours of a Value

```js
const assert = require('node:assert/strict');

function seatNeighbours(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      let before = null;
      if (index > 0) {
        before = items[index - 1];
      }
      let after = null;
      if (index < items.length - 1) {
        after = items[index + 1];
      }
      return { before, after };
    }
  }
  return null;
}

assert.deepEqual(seatNeighbours(['a', 'b', 'c'], 'b'), { before: 'a', after: 'c' });
assert.deepEqual(seatNeighbours(['a', 'b', 'c'], 'a'), { before: null, after: 'b' });
assert.equal(seatNeighbours(['a'], 'z'), null);
assert.deepEqual(seatNeighbours(['solo'], 'solo'), { before: null, after: null }); // additional test: no neighbours at all
assert.deepEqual(seatNeighbours(['a', 'b', 'a'], 'a'), { before: null, after: 'b' }); // first occurrence wins
console.log('Solution 08: all tests passed');
```

**Approach:** First find the index of the first match. Both neighbours default to `null` and are replaced only when the neighbouring slot exists: the left one needs `index > 0`, the right one needs `index < items.length - 1`. This avoids reading outside the array.

**Dry run:** `seatNeighbours(['a', 'b', 'c'], 'a')`.

| Step | `index` | `items[index]` | Match? | `before` | `after` |
|---|---|---|---|---|---|
| 1 | 0 | `'a'` | yes | `null` (index is not above 0) | `items[1]`, which is `'b'` |

The function returns `{ before: null, after: 'b' }` without looking at `'c'`.

**Time complexity:** O(n), where n is `items.length`: one scan, then O(1) work after the hit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list that matches has two `null` neighbours. A missing target returns `null` for the whole answer, which is different from `{ before: null, after: null }`.

**Additional test:** `seatNeighbours(['solo'], 'solo')` returns two `null`s (also asserted above).

### Solution 09: Close Enough Reading

```js
const assert = require('node:assert/strict');

function firstWithinTolerance(readings, target, tolerance) {
  for (let index = 0; index < readings.length; index++) {
    if (Math.abs(readings[index] - target) <= tolerance) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstWithinTolerance([10.5, 9.8, 10.04], 10, 0.1), 2);
assert.equal(firstWithinTolerance([0.5, 0.1 + 0.2], 0.3, 0.000001), 1);
assert.equal(firstWithinTolerance([1, 2], 5, 0.5), -1);
assert.equal(firstWithinTolerance([1, 2, 3], 2, 0), 1); // additional test: tolerance 0 is an exact match
assert.notEqual(0.1 + 0.2, 0.3); // why exact equality is the wrong tool here
console.log('Solution 09: all tests passed');
```

**Approach:** The only change from an exact search is the test: `Math.abs(readings[index] - target) <= tolerance` asks "is the gap small enough?" on either side of the target. Because the rule is not an equality, a scan is the natural tool, and the first hit returns.

**Dry run:** `firstWithinTolerance([10.5, 9.8, 10.04], 10, 0.1)`. The gaps are shown rounded.

| Step | `index` | `readings[index]` | Gap from 10 | At most 0.1? |
|---|---|---|---|---|
| 1 | 0 | 10.5 | 0.5 | no |
| 2 | 1 | 9.8 | 0.2 | no |
| 3 | 2 | 10.04 | 0.04 | yes, `return 2` |

**Time complexity:** O(n), where n is `readings.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A tolerance of `0` behaves like `===` for numbers. An empty array returns `-1`. A gap exactly equal to the tolerance counts as close enough (`<=`), though decimal gaps are themselves slightly inexact, so avoid relying on that edge.

**Additional test:** `firstWithinTolerance([1, 2, 3], 2, 0)` returns `1` (also asserted above).

### Solution 10: Search a Ragged Table

```js
const assert = require('node:assert/strict');

function findInRaggedRows(rows, target) {
  for (let row = 0; row < rows.length; row++) {
    for (let col = 0; col < rows[row].length; col++) {
      if (rows[row][col] === target) {
        return { row, col };
      }
    }
  }
  return null;
}

assert.deepEqual(findInRaggedRows([[4, 5], [], [7, 8, 9]], 8), { row: 2, col: 1 });
assert.equal(findInRaggedRows([[1], [2, 3]], 9), null);
assert.equal(findInRaggedRows([], 1), null);
assert.equal(findInRaggedRows([[], []], 1), null); // additional test: rows with no cells at all
assert.deepEqual(findInRaggedRows([[8]], 8), { row: 0, col: 0 });
console.log('Solution 10: all tests passed');
```

**Approach:** The outer loop picks a row and the inner loop walks that row's own cells, so rows of different lengths (even empty ones) work. `return { row, col }` leaves both loops at once, which is exactly the early exit a first-match search needs. A `break` would only leave the inner loop.

**Dry run:** `findInRaggedRows([[4, 5], [], [7, 8, 9]], 8)`.

| Step | `row` | `col` | Cell | Equal to 8? |
|---|---|---|---|---|
| 1 | 0 | 0 | 4 | no |
| 2 | 0 | 1 | 5 | no |
| 3 | 1 | (none: the row is empty) | | |
| 4 | 2 | 0 | 7 | no |
| 5 | 2 | 1 | 8 | yes, `return { row: 2, col: 1 }` |

**Time complexity:** O(r + n), where r is the number of rows and n the total number of cells: every row's length is read, and every cell is tested in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No rows, or only empty rows, returns `null`. A hit in the very first cell returns `{ row: 0, col: 0 }`.

**Additional test:** `findInRaggedRows([[], []], 1)` returns `null` (also asserted above).


### Solution 11: Column by Column

```js
const assert = require('node:assert/strict');

function firstHitByColumns(grid, target) {
  if (grid.length === 0) {
    return null;
  }
  const columnCount = grid[0].length;
  for (let col = 0; col < columnCount; col++) {
    for (let row = 0; row < grid.length; row++) {
      if (grid[row][col] === target) {
        return { row, col };
      }
    }
  }
  return null;
}

assert.deepEqual(firstHitByColumns([[1, 7], [7, 2]], 7), { row: 1, col: 0 });
assert.equal(firstHitByColumns([[1, 2], [3, 4]], 9), null);
assert.equal(firstHitByColumns([], 9), null);
assert.deepEqual(firstHitByColumns([[5, 0], [5, 5]], 5), { row: 0, col: 0 }); // additional test: same answer in both orders
console.log('Solution 11: all tests passed');
```

**Approach:** The loops are the same two loops as a row-by-row search with their roles swapped: the outer loop picks a column and the inner loop walks down it. The first hit in that order is returned from inside both loops. The guard for an empty grid comes first because `grid[0]` does not exist when there are no rows.

**Dry run:** `firstHitByColumns([[1, 7], [7, 2]], 7)`.

| Step | `col` | `row` | Cell | Equal to 7? |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | no |
| 2 | 0 | 1 | 7 | yes, `return { row: 1, col: 0 }` |

**Time complexity:** O(r * c) in the worst case, where r is the number of rows and c the number of columns (n = r * c cells).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A grid with no rows returns `null` without reading `grid[0]`. A grid whose rows are empty has `columnCount` 0, so the outer loop never runs.

**Additional test:** `firstHitByColumns([[5, 0], [5, 5]], 5)` returns `{ row: 0, col: 0 }`, the same address a row-by-row scan gives (also asserted above).

### Solution 12: First Empty Row

```js
const assert = require('node:assert/strict');

function firstEmptyRow(grid) {
  for (let row = 0; row < grid.length; row++) {
    let isEmpty = true;
    for (let col = 0; col < grid[row].length; col++) {
      if (grid[row][col] !== 0) {
        isEmpty = false;
        break; // this row is not empty: stop testing its cells
      }
    }
    if (isEmpty) {
      return row; // the first empty row: stop testing rows
    }
  }
  return -1;
}

assert.equal(firstEmptyRow([[0, 3], [0, 0], [5, 0]]), 1);
assert.equal(firstEmptyRow([[1], [2]]), -1);
assert.equal(firstEmptyRow([[]]), 0);
assert.equal(firstEmptyRow([]), -1);
assert.equal(firstEmptyRow([[4, 4], [0, 0, 0]]), 1); // additional test: rows of different lengths
console.log('Solution 12: all tests passed');
```

**Approach:** There are two searches here. The inner one looks for a non-zero cell, and one hit settles the row, so `break` is correct (it leaves only the inner loop, which is exactly what we want). The outer one looks for the first row whose flag stayed `true`, and `return row` stops everything. A row with no cells never turns the flag off, so it counts as empty.

**Dry run:** `firstEmptyRow([[0, 3], [0, 0], [5, 0]])`.

| Step | `row` | `col` | Cell | `isEmpty` afterwards | Action |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | true | continue |
| 2 | 0 | 1 | 3 | false | `break` the inner loop; row 0 is not empty |
| 3 | 1 | 0 | 0 | true | continue |
| 4 | 1 | 1 | 0 | true | row 1 ends with the flag still true, `return 1` |

**Time complexity:** O(n) in the worst case, where n is the total number of cells; each cell is tested at most once.

**Space complexity:** O(1) auxiliary: one flag.

**Edge cases:** No rows returns `-1`. A row with no cells is empty. A row that starts with a non-zero cell costs one test.

**Additional test:** `firstEmptyRow([[4, 4], [0, 0, 0]])` returns `1` (also asserted above).

### Solution 13: Fix the Grid Search

```js
const assert = require('node:assert/strict');

function findFirstInGrid(grid, target) {
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (grid[row][col] === target) {
        return { row, col };
      }
    }
  }
  return null;
}

assert.deepEqual(findFirstInGrid([[1, 7, 3], [4, 5, 7]], 7), { row: 0, col: 1 });
assert.equal(findFirstInGrid([[1, 2]], 9), null);
assert.equal(findFirstInGrid([], 1), null);
assert.deepEqual(findFirstInGrid([[7], [7]], 7), { row: 0, col: 0 }); // additional test: the first of two matches
console.log('Solution 13: all tests passed');
```

**Approach:** In the buggy version `break` ended only the inner loop. The outer loop moved on to the next row, found the later `7` and overwrote `found`. Returning the address on the spot ends the whole function, so no later match can replace it, and the `found` variable is not needed any more.

**Dry run:** `findFirstInGrid([[1, 7, 3], [4, 5, 7]], 7)`.

| Step | `row` | `col` | Cell | Equal to 7? |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | no |
| 2 | 0 | 1 | 7 | yes, `return { row: 0, col: 1 }` |

The cells `3`, `4`, `5` and the second `7` are never looked at.

**Time complexity:** O(n) in the worst case, where n is the number of cells.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid returns `null`. A target in the very first cell returns after one test.

**Additional test:** `findFirstInGrid([[7], [7]], 7)` returns row 0 (also asserted above).

### Solution 14: Fix the Early Give-Up

```js
const assert = require('node:assert/strict');

function indexOfWord(words, wanted) {
  for (let index = 0; index < words.length; index++) {
    if (words[index] === wanted) {
      return index;
    }
  }
  return -1;
}

assert.equal(indexOfWord(['red', 'green', 'blue'], 'blue'), 2);
assert.equal(indexOfWord(['red'], 'pink'), -1);
assert.equal(indexOfWord([], 'red'), -1);
assert.equal(indexOfWord(['a', 'b', 'a'], 'a'), 0); // additional test: the first occurrence wins
console.log('Solution 14: all tests passed');
```

**Approach:** Bug 1: the `else { return -1; }` answered "not found" after looking at only the first word. A mismatch rules out one word, so the loop must simply continue. Bug 2: the function had no `return` after the loop, so a loop that never ran (empty list) fell off the end and gave `undefined`. The `return -1` after the loop fixes both: it is reached only when every word was tested, or when there were none.

**Dry run:** `indexOfWord(['red', 'green', 'blue'], 'blue')`.

| Step | `index` | `words[index]` | Equal to `'blue'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'red'` | no | continue |
| 2 | 1 | `'green'` | no | continue |
| 3 | 2 | `'blue'` | yes | `return 2` |

**Time complexity:** O(n), where n is `words.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1`. A word at index 0 returns `0`.

**Additional test:** `indexOfWord(['a', 'b', 'a'], 'a')` returns `0` (also asserted above).

### Solution 15: Find by Key Function

```js
const assert = require('node:assert/strict');

function findByKey(items, getKey, wanted) {
  for (let index = 0; index < items.length; index++) {
    if (getKey(items[index]) === wanted) {
      return items[index];
    }
  }
  return undefined;
}

const orders = [{ id: 'A1' }, { id: 'B7' }];
assert.equal(findByKey(orders, (order) => order.id, 'B7'), orders[1]); // the very same object
assert.equal(findByKey(['pear', 'fig', 'plum'], (word) => word.length, 3), 'fig');
assert.equal(findByKey(['pear'], (word) => word.length, 9), undefined);
assert.equal(findByKey([], (item) => item, 1), undefined); // additional test: empty list
console.log('Solution 15: all tests passed');
```

**Approach:** The scan is the usual first-match scan. The only difference is that the thing compared with `wanted` is `getKey(items[index])`, not the item itself. That one change lets the same loop search records by any field or by any computed property. The matching item is returned, not its key.

**Dry run:** `findByKey(['pear', 'fig', 'plum'], (word) => word.length, 3)`.

| Step | `index` | `items[index]` | `getKey(...)` | Equal to 3? |
|---|---|---|---|---|
| 1 | 0 | `'pear'` | 4 | no |
| 2 | 1 | `'fig'` | 3 | yes, `return 'fig'` |

**Time complexity:** O(n) calls of `getKey`, where n is `items.length` (assuming each call is O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing key returns `undefined`. If `getKey` is expensive, store its result in a variable so that it is called once per item, as here.

**Additional test:** `findByKey([], (item) => item, 1)` returns `undefined` (also asserted above).


### Solution 16: Pluggable Equality

```js
const assert = require('node:assert/strict');

function indexWithEquality(items, target, isSame) {
  for (let index = 0; index < items.length; index++) {
    if (isSame(items[index], target)) {
      return index;
    }
  }
  return -1;
}

const sameIgnoringCase = (a, b) => a.toLowerCase() === b.toLowerCase();
const nearlyEqual = (a, b) => Math.abs(a - b) < 0.1;
const sameOrBothNaN = (a, b) => a === b || (Number.isNaN(a) && Number.isNaN(b));

assert.equal(indexWithEquality(['Ana', 'BEN', 'cy'], 'ben', sameIgnoringCase), 1);
assert.equal(indexWithEquality([1, 2.04, 3], 2, nearlyEqual), 1);
assert.equal(indexWithEquality([1, 2], 9, (a, b) => a === b), -1);
assert.equal(indexWithEquality([1, NaN, 3], NaN, (a, b) => a === b), -1); // additional test: plain === never finds NaN
assert.equal(indexWithEquality([1, NaN, 3], NaN, sameOrBothNaN), 1);
console.log('Solution 16: all tests passed');
```

**Approach:** The scan is the standard one. The single line that decides a match now calls the function we were given, so the same loop supports case-insensitive, approximate and NaN-aware searches. The order of the arguments (item first, target second) is part of the contract, so callers can rely on it.

**Dry run:** `indexWithEquality(['Ana', 'BEN', 'cy'], 'ben', sameIgnoringCase)`.

| Step | `index` | `items[index]` | `isSame(item, 'ben')` | Action |
|---|---|---|---|---|
| 1 | 0 | `'Ana'` | `'ana' === 'ben'`: false | continue |
| 2 | 1 | `'BEN'` | `'ben' === 'ben'`: true | `return 1` |

**Time complexity:** O(n) calls of `isSame`, where n is `items.length` (assuming `isSame` is O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1`. `NaN` needs a function that tests it explicitly, because `NaN === NaN` is `false`.

**Additional test:** the plain `===` function never finds `NaN`, and `sameOrBothNaN` does (also asserted above).

### Solution 17: Record High Days

```js
const assert = require('node:assert/strict');

function recordHighDays(prices) {
  const days = [];
  if (prices.length === 0) {
    return days;
  }
  let highest = prices[0];
  days.push(0);
  for (let index = 1; index < prices.length; index++) {
    if (prices[index] > highest) {
      highest = prices[index];
      days.push(index);
    }
  }
  return days;
}

assert.deepEqual(recordHighDays([5, 3, 5, 8, 2, 9]), [0, 3, 5]);
assert.deepEqual(recordHighDays([4, 4, 4]), [0]);
assert.deepEqual(recordHighDays([]), []);
assert.deepEqual(recordHighDays([-5, -7, -2]), [0, 2]); // additional test: negative prices
console.log('Solution 17: all tests passed');
```

**Approach:** "Higher than every earlier price" is the same as "higher than the highest earlier price", so one variable carries all the history we need. It starts at the first price (never at `0`, which would break for negative prices) and changes only when a record is set. Every day must be examined, so there is no early exit. Looking back over all earlier days for each day would give the same answer in O(n squared) time.

**Dry run:** `recordHighDays([5, 3, 5, 8, 2, 9])`.

| `index` | `prices[index]` | Above `highest`? | `highest` after | `days` after |
|---|---|---|---|---|
| start | | | 5 | [0] |
| 1 | 3 | no | 5 | [0] |
| 2 | 5 | no (a tie) | 5 | [0] |
| 3 | 8 | yes | 8 | [0, 3] |
| 4 | 2 | no | 8 | [0, 3] |
| 5 | 9 | yes | 9 | [0, 3, 5] |

**Time complexity:** O(n), where n is `prices.length`.

**Space complexity:** O(1) auxiliary besides the result list (which holds up to n indexes).

**Edge cases:** An empty list returns `[]`. Equal prices never repeat a record. A strictly falling list returns just `[0]`.

**Additional test:** `recordHighDays([-5, -7, -2])` returns `[0, 2]` (also asserted above).

### Solution 18: Both Ends of a Letter

```js
const assert = require('node:assert/strict');

function firstAndLastPosition(text, letter) {
  let looks = 0;
  let first = -1;
  for (let index = 0; index < text.length; index++) {
    looks += 1;
    if (text[index] === letter) {
      first = index;
      break;
    }
  }
  if (first === -1) {
    return { first: -1, last: -1, looks };
  }
  let last = -1;
  for (let index = text.length - 1; index >= 0; index--) {
    looks += 1;
    if (text[index] === letter) {
      last = index;
      break;
    }
  }
  return { first, last, looks };
}

assert.deepEqual(firstAndLastPosition('banana', 'a'), { first: 1, last: 5, looks: 3 });
assert.deepEqual(firstAndLastPosition('banana', 'x'), { first: -1, last: -1, looks: 6 });
assert.deepEqual(firstAndLastPosition('b', 'b'), { first: 0, last: 0, looks: 2 });
assert.deepEqual(firstAndLastPosition('', 'a'), { first: -1, last: -1, looks: 0 }); // additional test: empty text
console.log('Solution 18: all tests passed');
```

**Approach:** The forward scan answers "where is the first one?" and stops at the first hit. If it finds nothing the letter is absent, so `last` is `-1` as well and the second scan is skipped. Otherwise the backward scan is certain to find a match (at the latest it reaches `first`), and it stops at the first hit from the back. Each loop leaves with `break` because each has its own result to finish.

**Dry run:** `firstAndLastPosition('banana', 'a')`.

| Step | Scan | `index` | Character | Match? | `looks` after |
|---|---|---|---|---|---|
| 1 | forward | 0 | `b` | no | 1 |
| 2 | forward | 1 | `a` | yes, `first = 1` | 2 |
| 3 | backward | 5 | `a` | yes, `last = 5` | 3 |

**Time complexity:** O(n), where n is `text.length`. The forward scan covers the characters up to the first occurrence and the backward scan covers the characters from the last occurrence on, so they overlap only when the letter occurs once. The total is at most n + 1 looks; a missing letter costs exactly n; the best case is 2.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single-letter text costs 2 looks. An empty text returns `-1` twice with 0 looks. A letter that occurs once has `first === last`.

**Additional test:** `firstAndLastPosition('', 'a')` returns `{ first: -1, last: -1, looks: 0 }` (also asserted above).

### Solution 19: First Difference

```js
const assert = require('node:assert/strict');

function firstDifference(first, second) {
  let shared = first.length;
  if (second.length < shared) {
    shared = second.length;
  }
  for (let index = 0; index < shared; index++) {
    if (first[index] !== second[index]) {
      return index;
    }
  }
  if (first.length !== second.length) {
    return shared;
  }
  return -1;
}

assert.equal(firstDifference([1, 2, 3], [1, 2, 4]), 2);
assert.equal(firstDifference([1, 2], [1, 2, 3]), 2);
assert.equal(firstDifference([5], [5]), -1);
assert.equal(firstDifference([], []), -1);
assert.equal(firstDifference([], [7]), 0); // additional test: an empty array against a non-empty one
console.log('Solution 19: all tests passed');
```

**Approach:** Slots can only be compared where both arrays have one, so the scan runs to the length of the shorter array and returns the first mismatch. If every shared slot matches, the arrays differ only if their lengths differ, and then the first difference is exactly where the shorter one ends (`shared`).

**Dry run:** `firstDifference([1, 2], [1, 2, 3])`.

| Step | `index` | `first[index]` | `second[index]` | Differ? |
|---|---|---|---|---|
| start | | | | `shared` is 2 |
| 1 | 0 | 1 | 1 | no |
| 2 | 1 | 2 | 2 | no |
| after | | | | lengths 2 and 3 differ, so `return 2` |

**Time complexity:** O(min(n, m)), where n and m are the two lengths.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty arrays give `-1`. An empty array against `[7]` gives `0`. Identical arrays cost the full shared length.

**Additional test:** `firstDifference([], [7])` returns `0` (also asserted above).

### Solution 20: Contains Both

```js
const assert = require('node:assert/strict');

function containsBoth(items, a, b) {
  let seenA = false;
  let seenB = false;
  for (let index = 0; index < items.length; index++) {
    if (items[index] === a) {
      seenA = true;
    }
    if (items[index] === b) {
      seenB = true;
    }
    if (seenA && seenB) {
      return true;
    }
  }
  return false;
}

assert.equal(containsBoth([3, 8, 1, 5], 8, 5), true);
assert.equal(containsBoth([3, 8, 1], 8, 5), false);
assert.equal(containsBoth([4], 4, 4), true);
assert.equal(containsBoth([], 4, 4), false);
assert.equal(containsBoth([5, 5, 5], 5, 9), false); // additional test: repeated a, missing b
console.log('Solution 20: all tests passed');
```

**Approach:** Two flags remember two separate facts. The `if` statements are independent (not `else if`), so an item equal to both `a` and `b` sets both flags. The early `return true` fires only when both are set, since one hit proves nothing about the other value. If the loop ends, at least one value was never seen.

**Dry run:** `containsBoth([3, 8, 1, 5], 8, 5)`.

| Step | `index` | `items[index]` | `seenA` (8) | `seenB` (5) | Action |
|---|---|---|---|---|---|
| 1 | 0 | 3 | false | false | continue |
| 2 | 1 | 8 | true | false | continue |
| 3 | 2 | 1 | true | false | continue |
| 4 | 3 | 5 | true | true | `return true` |

**Time complexity:** O(n), where n is `items.length`, in one pass (two separate searches would cost up to 2n).

**Space complexity:** O(1) auxiliary: two booleans.

**Edge cases:** An empty list is `false`. When `a === b`, one occurrence sets both flags. A repeated `a` with no `b` costs the whole list.

**Additional test:** `containsBoth([5, 5, 5], 5, 9)` returns `false` (also asserted above).


### Solution 21: Upsert by Name

```js
const assert = require('node:assert/strict');

function upsertContact(contacts, name, phone) {
  for (let index = 0; index < contacts.length; index++) {
    if (contacts[index].name === name) {
      contacts[index].phone = phone;
      return 'updated';
    }
  }
  contacts.push({ name, phone });
  return 'added';
}

const contacts = [{ name: 'Ana', phone: '111' }];
assert.equal(upsertContact(contacts, 'Ana', '999'), 'updated');
assert.deepEqual(contacts, [{ name: 'Ana', phone: '999' }]);
assert.equal(upsertContact(contacts, 'Ben', '222'), 'added');
assert.equal(contacts.length, 2);
assert.equal(upsertContact(contacts, 'Ben', '333'), 'updated'); // additional test: no duplicate names appear
assert.equal(contacts.length, 2);
assert.deepEqual(contacts[1], { name: 'Ben', phone: '333' });
const fresh = [];
assert.equal(upsertContact(fresh, 'Cy', '444'), 'added'); // empty book
console.log('Solution 21: all tests passed');
```

**Approach:** First search: the loop looks for a contact with the same name. `contacts[index]` is the real object stored in the array, so assigning to its `phone` changes the array's contents in place. Only when the loop has tested every contact and found no match does the function add a new contact, so a name can never appear twice.

**Dry run:** `upsertContact([{ name: 'Ana', phone: '111' }], 'Ben', '222')`.

| Step | `index` | `contacts[index].name` | Equal to `'Ben'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'Ana'` | no | continue |
| after | | | | loop ends, `push({ name: 'Ben', phone: '222' })`, `return 'added'` |

**Time complexity:** O(n) per call, where n is `contacts.length`. Adding n new contacts one by one therefore costs about n squared / 2 comparisons in total.

**Space complexity:** O(1) auxiliary (one new object when adding).

**Edge cases:** An empty phone book always adds. Names that differ only in capitals are different contacts.

**Additional test:** upserting `'Ben'` twice gives `'added'` then `'updated'`, and the length stays 2 (also asserted above).

### Solution 22: First Matching Rule

```js
const assert = require('node:assert/strict');

function firstMatchingRule(rules, weight) {
  for (let index = 0; index < rules.length; index++) {
    const rule = rules[index];
    if (weight >= rule.minWeight && weight <= rule.maxWeight) {
      return rule.label;
    }
  }
  return null;
}

const rules = [
  { label: 'letter', minWeight: 0, maxWeight: 50 },
  { label: 'small', minWeight: 0, maxWeight: 500 },
  { label: 'large', minWeight: 400, maxWeight: 5000 },
];
assert.equal(firstMatchingRule(rules, 30), 'letter');
assert.equal(firstMatchingRule(rules, 450), 'small');
assert.equal(firstMatchingRule(rules, 4000), 'large');
assert.equal(firstMatchingRule(rules, 6000), null);
assert.equal(firstMatchingRule([], 10), null); // additional test: no rules
assert.equal(firstMatchingRule(rules.slice().reverse(), 450), 'large'); // order decides overlaps
console.log('Solution 22: all tests passed');
```

**Approach:** The table is searched from the top, and the first rule whose range contains the weight ends the search. No sorting or merging of rules is needed: the author of the table controls priority by the order of the rows, which is why first-match-wins tables (firewall rules, discount rules) are common. The reversed-table assertion shows that the order changes the answer for overlapping rules.

**Dry run:** `firstMatchingRule(rules, 450)`.

| Step | `rule.label` | `weight >= minWeight` | `weight <= maxWeight` | Action |
|---|---|---|---|---|
| 1 | `'letter'` | 450 >= 0: yes | 450 <= 50: no | continue |
| 2 | `'small'` | 450 >= 0: yes | 450 <= 500: yes | `return 'small'` |

The `large` rule also fits, but it is never looked at.

**Time complexity:** O(r), where r is `rules.length`: best case 1, worst case r.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No rules returns `null`. A weight on a boundary (50, 500) matches, because both ends are included.

**Additional test:** the reversed table returns `'large'` for 450 (also asserted above).

### Solution 23: Weighted Expected Comparisons

```js
const assert = require('node:assert/strict');

function expectedComparisons(percentages) {
  let weightedTotal = 0;
  for (let index = 0; index < percentages.length; index++) {
    weightedTotal += (index + 1) * percentages[index];
  }
  return weightedTotal / 100;
}

assert.equal(expectedComparisons([50, 30, 20]), 1.7);
assert.equal(expectedComparisons([20, 30, 50]), 2.3);
assert.equal(expectedComparisons([100]), 1);
assert.equal(expectedComparisons([25, 25, 25, 25]), 2.5); // additional test: equal chances give (n + 1) / 2
assert.equal(expectedComparisons([0, 0, 100]), 3);
console.log('Solution 23: all tests passed');
```

**Approach:** The expected value of a quantity is the sum of each possible value times its chance. A target at position `index` costs `index + 1` comparisons and has `percentages[index]` percent chance, so each position adds `(index + 1) * percent` to a running total. Dividing by 100 once at the end keeps the arithmetic exact for whole-number percents. Putting the likely items first lowers the total, which is why a list sorted by popularity is cheaper to search.

**Dry run:** `expectedComparisons([50, 30, 20])`.

| `index` | Cost `index + 1` | Percent | Added | `weightedTotal` after |
|---|---|---|---|---|
| 0 | 1 | 50 | 50 | 50 |
| 1 | 2 | 30 | 60 | 110 |
| 2 | 3 | 20 | 60 | 170 |

The function returns `170 / 100`, which is `1.7`.

**Time complexity:** O(n), where n is `percentages.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item always costs 1. When all chances are equal, the result is the familiar `(n + 1) / 2`.

**Additional test:** `expectedComparisons([25, 25, 25, 25])` returns `2.5` (also asserted above).

### Solution 24: Hit Rate and Average Cost

```js
const assert = require('node:assert/strict');

function averageCostWithMisses(n, hitPercent) {
  const hitPart = hitPercent * (n + 1);
  const missPart = (100 - hitPercent) * 2 * n;
  return (hitPart + missPart) / 200;
}

assert.equal(averageCostWithMisses(9, 50), 7);
assert.equal(averageCostWithMisses(10, 100), 5.5);
assert.equal(averageCostWithMisses(10, 0), 10);
assert.equal(averageCostWithMisses(4, 75), 2.875); // additional test: 75% hits
assert.equal(averageCostWithMisses(6, 50), 4.75); // matches (3.5 + 6) / 2 by hand
console.log('Solution 24: all tests passed');
```

**Approach:** The average of a mixture is each kind's cost multiplied by its share. Hits cost `(n + 1) / 2` and make up `hitPercent` percent of the searches; misses cost `n` and make up the rest. Multiplying everything by 200 (100 for percents, 2 for the half) lets all arithmetic stay in whole numbers until a single division at the end.

**Dry run:** `averageCostWithMisses(9, 50)`.

| Step | Value |
|---|---|
| `hitPart = 50 * (9 + 1)` | 500 |
| `missPart = (100 - 50) * 2 * 9` | 900 |
| `(500 + 900) / 200` | 7 |

**Time complexity:** O(1): a few arithmetic operations, whatever `n` is.

**Space complexity:** O(1).

**Edge cases:** `hitPercent` 100 gives `(n + 1) / 2`, 0 gives `n`. A single item (`n = 1`) always costs 1.

**Additional test:** `averageCostWithMisses(4, 75)` returns `2.875` (also asserted above).

### Solution 25: Search a Stream

```js
const assert = require('node:assert/strict');

function findInStream(readNext, isMatch) {
  let position = 0;
  let item = readNext();
  while (item !== undefined) {
    if (isMatch(item)) {
      return { item, position };
    }
    item = readNext();
    position += 1;
  }
  return null;
}

function makeStream(items) {
  let next = 0;
  return function readNext() {
    const item = items[next];
    next += 1;
    return item;
  };
}

assert.deepEqual(findInStream(makeStream([4, 9, 12, 5]), (n) => n > 10), { item: 12, position: 2 });
assert.equal(findInStream(makeStream([1, 2]), (n) => n > 10), null);
assert.equal(findInStream(makeStream([]), (n) => n > 10), null);

let reads = 0;
const countingStream = makeStream([4, 9, 12, 5]);
const result = findInStream(() => {
  reads += 1;
  return countingStream();
}, (n) => n > 10);
assert.equal(result.item, 12);
assert.equal(reads, 3); // additional test: reading stopped at the match, 5 was never read
console.log('Solution 25: all tests passed');
```

**Approach:** Without indexes there is no `items[index]` and no `length`, so the loop pulls one item at a time. The first item is read before the loop, the loop continues while an item exists, and the next item is read at the end of each pass. `position` counts the items that came before the current one. A match returns at once, so `readNext` is never called again: that is the early exit of a linear search, on a source that cannot be jumped around in.

**Dry run:** the stream `4, 9, 12, 5` with the rule `n > 10`.

| Step | `item` | `position` | Matches? | Action |
|---|---|---|---|---|
| 1 | 4 | 0 | no | read next, position becomes 1 |
| 2 | 9 | 1 | no | read next, position becomes 2 |
| 3 | 12 | 2 | yes | `return { item: 12, position: 2 }` |

**Time complexity:** O(k), where k is the number of items read up to the match (all n items when nothing matches).

**Space complexity:** O(1) auxiliary: the stream is never stored.

**Edge cases:** An empty stream returns `null` at once. The first item may match, giving position 0. Items are never `undefined`, so `undefined` is a safe end marker.

**Additional test:** a wrapper that counts calls shows exactly 3 reads for the match at position 2 (also asserted above).


### Solution 26: Closest Value to a Target

```js
const assert = require('node:assert/strict');

function closestPreset(values, target) {
  if (values.length === 0) {
    return null;
  }
  let best = values[0];
  let bestGap = Math.abs(values[0] - target);
  for (let index = 1; index < values.length; index++) {
    if (bestGap === 0) {
      return best; // an exact match cannot be beaten
    }
    const gap = Math.abs(values[index] - target);
    if (gap < bestGap) {
      best = values[index];
      bestGap = gap;
    }
  }
  return best;
}

assert.equal(closestPreset([10, 4, 7, 20], 8), 7);
assert.equal(closestPreset([9, 5], 7), 9);
assert.equal(closestPreset([], 3), null);
assert.equal(closestPreset([3, 8, 100], 8), 8);
assert.equal(closestPreset([-4, -1], -2), -1); // additional test: negative numbers
console.log('Solution 26: all tests passed');
```

**Approach:** "Closest" is a best-so-far search, so every item may matter and the scan cannot stop early in general. The best value and its gap start from the first item (never from a made-up number). A later item replaces them only when its gap is **strictly** smaller, so on a tie the earlier item stays. The one exception is a gap of 0: nothing can be closer, so the scan stops.

**Dry run:** `closestPreset([10, 4, 7, 20], 8)`.

| `index` | `values[index]` | `gap` | Better than `bestGap`? | `best` after | `bestGap` after |
|---|---|---|---|---|---|
| start | | | | 10 | 2 |
| 1 | 4 | 4 | no | 10 | 2 |
| 2 | 7 | 1 | yes | 7 | 1 |
| 3 | 20 | 12 | no | 7 | 1 |

**Time complexity:** O(n), where n is `values.length`: every item is examined unless an exact match is found.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `null`. Equal gaps keep the earlier item. A one-item list returns that item.

**Additional test:** `closestPreset([-4, -1], -2)` returns `-1` (also asserted above).

### Solution 27: Sentinel for the Last Occurrence

```js
const assert = require('node:assert/strict');

function sentinelLastIndex(items, target) {
  if (items.length === 0) {
    return -1;
  }
  const savedFirst = items[0];
  items[0] = target; // the guard: the backward scan is certain to stop at index 0
  let index = items.length - 1;
  while (items[index] !== target) {
    index -= 1;
  }
  items[0] = savedFirst; // always put the array back
  if (index > 0 || savedFirst === target) {
    return index;
  }
  return -1;
}

const data = [5, 9, 5, 9, 5];
assert.equal(sentinelLastIndex(data, 9), 3);
assert.deepEqual(data, [5, 9, 5, 9, 5]); // restored
assert.equal(sentinelLastIndex([1, 2, 3], 7), -1);
assert.equal(sentinelLastIndex([7, 1, 2], 7), 0);
assert.equal(sentinelLastIndex([], 7), -1); // additional test: empty array
assert.equal(sentinelLastIndex([4], 9), -1); // one item, only the guard matches
console.log('Solution 27: all tests passed');
```

**Approach:** This is the front-to-back sentinel mirrored. The guard goes in slot 0, the last slot a backward scan reaches, so the `while` loop needs only one test and can never run below index 0. After restoring slot 0, a stop at an index above 0 is a real hit. A stop at index 0 is real only if the original first item equalled the target; otherwise only the guard matched and the answer is `-1`.

**Dry run:** `sentinelLastIndex([1, 2, 3], 7)`. The guard turns the array into `[7, 2, 3]` and `savedFirst` is 1.

| Step | `index` | `items[index]` | Equal to 7? | Action |
|---|---|---|---|---|
| 1 | 2 | 3 | no | `index` becomes 1 |
| 2 | 1 | 2 | no | `index` becomes 0 |
| 3 | 0 | 7 (the guard) | yes | the loop stops |
| restore | | | | `items[0]` is 1 again; `index > 0` is false and `1 === 7` is false, so `return -1` |

**Time complexity:** O(n), where n is `items.length`: best case 1 test, worst case n.

**Space complexity:** O(1) auxiliary. The array is changed for a moment and restored.

**Edge cases:** An empty array returns before any write. A one-item array that does not match gives `-1` through the guard check. The restore happens before the decision, so no `return` can skip it.

**Additional test:** `sentinelLastIndex([4], 9)` returns `-1` (also asserted above).

### Solution 28: Floor and Ceiling by Scan

```js
const assert = require('node:assert/strict');

function floorAndCeiling(values, target) {
  let floor = null;
  let ceiling = null;
  for (let index = 0; index < values.length; index++) {
    const value = values[index];
    if (value <= target && (floor === null || value > floor)) {
      floor = value;
    }
    if (value >= target && (ceiling === null || value < ceiling)) {
      ceiling = value;
    }
  }
  return { floor, ceiling };
}

assert.deepEqual(floorAndCeiling([8, 3, 12, 5], 6), { floor: 5, ceiling: 8 });
assert.deepEqual(floorAndCeiling([8, 3, 12, 5], 12), { floor: 12, ceiling: 12 });
assert.deepEqual(floorAndCeiling([8, 3], 1), { floor: null, ceiling: 3 });
assert.deepEqual(floorAndCeiling([], 5), { floor: null, ceiling: null }); // additional test: empty list
console.log('Solution 28: all tests passed');
```

**Approach:** Two best-so-far variables are updated in one pass. The floor wants the **largest** value that does not exceed the target, so a candidate must be at most `target` and larger than the current floor. The ceiling wants the smallest value that is at least `target`. The two `if` statements are separate, so a value equal to `target` improves both. `null` means "no candidate yet", which is why the test `floor === null` comes first.

**Dry run:** `floorAndCeiling([8, 3, 12, 5], 6)`.

| `index` | `value` | `floor` after | `ceiling` after |
|---|---|---|---|
| start | | null | null |
| 0 | 8 | null (8 is above 6) | 8 |
| 1 | 3 | 3 | 8 (3 is below 6) |
| 2 | 12 | 3 | 8 (12 is not below 8) |
| 3 | 5 | 5 (above 3) | 8 |

**Time complexity:** O(n), where n is `values.length`, in every case: unsorted data gives no reason to stop early.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives two `null`s. An exact match is both floor and ceiling. All values above the target leave the floor `null`.

**Additional test:** `floorAndCeiling([], 5)` returns two `null`s (also asserted above).

### Solution 29: Parallel Arrays Lookup

```js
const assert = require('node:assert/strict');

function phoneForName(names, phones, name) {
  for (let index = 0; index < names.length; index++) {
    if (names[index] === name) {
      if (index < phones.length) {
        return phones[index];
      }
      return null;
    }
  }
  return null;
}

assert.equal(phoneForName(['Ana', 'Ben'], ['111', '222'], 'Ben'), '222');
assert.equal(phoneForName(['Ana'], ['111'], 'Zed'), null);
assert.equal(phoneForName(['Ana', 'Ben'], ['111'], 'Ben'), null);
assert.equal(phoneForName([], [], 'Ana'), null);
assert.equal(phoneForName(['Ana', 'Ana'], ['111', '222'], 'Ana'), '111'); // additional test: first position wins
console.log('Solution 29: all tests passed');
```

**Approach:** The scan looks for the name in `names` only. The position it finds is then used as an address in `phones`. Because `phones` may be shorter, the position is checked against `phones.length` before it is read. Returning `null` in both failure cases (name missing, phone missing) keeps one clear "nothing to report" answer.

**Dry run:** `phoneForName(['Ana', 'Ben'], ['111'], 'Ben')`.

| Step | `index` | `names[index]` | Equal to `'Ben'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'Ana'` | no | continue |
| 2 | 1 | `'Ben'` | yes | `1 < phones.length` (1) is false, so `return null` |

**Time complexity:** O(n), where n is `names.length`; reading the phone is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty arrays return `null`. A repeated name uses the first position. Parallel arrays that drift out of step are a reason to prefer an array of objects.

**Additional test:** `phoneForName(['Ana', 'Ana'], ['111', '222'], 'Ana')` returns `'111'` (also asserted above).

### Solution 30: Search Inside a Range

```js
const assert = require('node:assert/strict');

function indexInRange(items, target, start, end) {
  let low = start;
  if (low < 0) {
    low = 0;
  }
  let high = end;
  if (high > items.length) {
    high = items.length;
  }
  for (let index = low; index < high; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

assert.equal(indexInRange([4, 8, 15, 8, 16], 8, 2, 5), 3);
assert.equal(indexInRange([4, 8, 15], 8, 2, 3), -1);
assert.equal(indexInRange([4, 8, 15], 4, -5, 100), 0);
assert.equal(indexInRange([1, 2, 3], 2, 2, 2), -1); // additional test: an empty range
assert.equal(indexInRange([1, 2, 3], 3, 2, 1), -1); // start after end
console.log('Solution 30: all tests passed');
```

**Approach:** The scan is the usual one, with its two bounds computed first. `low` is the larger of `start` and 0, and `high` is the smaller of `end` and the array length, so the loop can never read outside the array. If `low >= high` the loop does not run and `-1` is returned. The index returned belongs to the whole array, because the loop variable is an index of `items`.

**Dry run:** `indexInRange([4, 8, 15, 8, 16], 8, 2, 5)`. Here `low` is 2 and `high` is 5.

| Step | `index` | `items[index]` | Equal to 8? |
|---|---|---|---|
| 1 | 2 | 15 | no |
| 2 | 3 | 8 | yes, `return 3` |

The `8` at index 1 lies outside the range and is never examined.

**Time complexity:** O(k), where k is the size of the range after clamping (at most n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty range (`start === end`) and a reversed range (`start > end`) return `-1`. A range far beyond the array is clamped to its real size.

**Additional test:** `indexInRange([1, 2, 3], 3, 2, 1)` returns `-1` (also asserted above).


### Solution 31: Fix the Sentinel

```js
const assert = require('node:assert/strict');

function fixedSentinelSearch(items, target) {
  const originalLength = items.length;
  items.push(target); // the guard
  let index = 0;
  while (items[index] !== target) {
    index += 1;
  }
  items.pop(); // always take the guard off again
  if (index < originalLength) {
    return index;
  }
  return -1;
}

const data = [4, 8, 15, 16];
assert.equal(fixedSentinelSearch(data, 15), 2);
assert.equal(fixedSentinelSearch(data, 99), -1);
assert.deepEqual(data, [4, 8, 15, 16]); // unchanged after both calls
const empty = [];
assert.equal(fixedSentinelSearch(empty, 5), -1);
assert.deepEqual(empty, []);
assert.equal(fixedSentinelSearch([3, 3], 3), 0); // additional test: the first of two matches
console.log('Solution 31: all tests passed');
```

**Approach:** The two bugs and their fixes. (1) The guard was never removed: `items.pop()` takes it off before returning. (2) The loop stops on the guard when the target is absent, and the stopping index is then equal to the original length, which is not a real position. Remembering `originalLength` before the push lets us tell a real hit (`index < originalLength`) from a guard hit. The pop comes before the decision so that no `return` can skip it.

**Dry run:** `fixedSentinelSearch([4, 8, 15, 16], 99)`. The guard makes the array `[4, 8, 15, 16, 99]`.

| Step | `index` | `items[index]` | Equal to 99? |
|---|---|---|---|
| 1 | 0 | 4 | no |
| 2 | 1 | 8 | no |
| 3 | 2 | 15 | no |
| 4 | 3 | 16 | no |
| 5 | 4 | 99 (the guard) | yes, the loop stops |

After `pop()` the array is back to 4 items. `4 < 4` is false, so the function returns `-1`.

**Time complexity:** O(n), where n is `items.length`, with one test per step instead of two.

**Space complexity:** O(1) auxiliary: the guard takes one extra slot for the duration of the call.

**Edge cases:** For an empty array the guard sits at index 0, and `0 < 0` is false, so the answer is `-1`. The array is restored on every path.

**Additional test:** `fixedSentinelSearch([3, 3], 3)` returns `0` (also asserted above).

### Solution 32: Guard Value for a Rule

```js
const assert = require('node:assert/strict');

function firstOverWithGuard(numbers, limit) {
  const originalLength = numbers.length;
  numbers.push(limit + 1); // certainly over the limit, so the loop must stop
  let index = 0;
  while (numbers[index] <= limit) {
    index += 1;
  }
  numbers.pop();
  if (index < originalLength) {
    return index;
  }
  return -1;
}

const data = [3, 9, 4, 12];
assert.equal(firstOverWithGuard(data, 8), 1);
assert.deepEqual(data, [3, 9, 4, 12]); // restored
assert.equal(firstOverWithGuard([3, 4], 8), -1);
assert.equal(firstOverWithGuard([], 8), -1);
assert.equal(firstOverWithGuard([-5, -2], -3), 1); // additional test: negative limit
console.log('Solution 32: all tests passed');
```

**Approach:** A sentinel is any value that makes the stopping test true, so for the rule "greater than `limit`" the guard is `limit + 1`. The loop tests only whether the current number is still at most `limit`, and it is certain to stop at the guard. After removing the guard, an index below the original length is a real hit. Any index at or above it came from the guard alone.

**Dry run:** `firstOverWithGuard([3, 4], 8)`. The guard is 9 and the array becomes `[3, 4, 9]`.

| Step | `index` | `numbers[index]` | At most 8? | Action |
|---|---|---|---|---|
| 1 | 0 | 3 | yes | `index` becomes 1 |
| 2 | 1 | 4 | yes | `index` becomes 2 |
| 3 | 2 | 9 (the guard) | no | the loop stops |

After `pop()`, `2 < 2` is false, so the function returns `-1`.

**Time complexity:** O(n), where n is `numbers.length`.

**Space complexity:** O(1) auxiliary (one temporary slot).

**Edge cases:** An empty array stops on the guard at index 0 and returns `-1`. A negative limit works because `limit + 1` is still above `limit`. For decimal numbers, `limit + 1` would still work, but numbers near 2 to the power 53 could break it, which is why the problem says whole numbers.

**Additional test:** `firstOverWithGuard([-5, -2], -3)` returns `1` (also asserted above).

### Solution 33: Stop at a Perfect Score

```js
const assert = require('node:assert/strict');

function bestScoreWithCeiling(scores, perfect) {
  if (scores.length === 0) {
    return { best: null, looks: 0 };
  }
  let best = scores[0];
  let looks = 1;
  for (let index = 1; index < scores.length; index++) {
    if (best === perfect) {
      break; // nothing can beat a perfect score
    }
    looks += 1;
    if (scores[index] > best) {
      best = scores[index];
    }
  }
  return { best, looks };
}

assert.deepEqual(bestScoreWithCeiling([70, 100, 55, 90], 100), { best: 100, looks: 2 });
assert.deepEqual(bestScoreWithCeiling([70, 85, 60], 100), { best: 85, looks: 3 });
assert.deepEqual(bestScoreWithCeiling([], 100), { best: null, looks: 0 });
assert.deepEqual(bestScoreWithCeiling([100, 5, 6], 100), { best: 100, looks: 1 }); // additional test: perfect first
assert.deepEqual(bestScoreWithCeiling([40], 100), { best: 40, looks: 1 });
console.log('Solution 33: all tests passed');
```

**Approach:** This is the ordinary best-so-far scan with one extra question at the top of each pass: "is the best already the highest possible value?" If so, no later score can beat it, so the loop stops. Without that knowledge a best-value search must examine everything, so the early exit depends on a fact about the data (no score exceeds `perfect`) that the caller promises.

**Dry run:** `bestScoreWithCeiling([70, 100, 55, 90], 100)`.

| `index` | `best` before | Perfect already? | `looks` after | `best` after |
|---|---|---|---|---|
| start | | | 1 | 70 |
| 1 | 70 | no | 2 | 100 (100 > 70) |
| 2 | 100 | yes, `break` | 2 | 100 |

**Time complexity:** O(n), where n is `scores.length`, in the worst case (no perfect score); O(1) when the first score is perfect.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has no best score. A perfect first score costs 1 look. If the data breaks the promise (a score above `perfect`), the early exit would give a wrong answer, which is why the constraint states it.

**Additional test:** `bestScoreWithCeiling([100, 5, 6], 100)` returns `{ best: 100, looks: 1 }` (also asserted above).

### Solution 34: Search From Both Ends

```js
const assert = require('node:assert/strict');

function searchFromBothEnds(items, target) {
  let comparisons = 0;
  let left = 0;
  let right = items.length - 1;
  while (left <= right) {
    comparisons += 1;
    if (items[left] === target) {
      return { index: left, comparisons };
    }
    if (right !== left) {
      comparisons += 1;
      if (items[right] === target) {
        return { index: right, comparisons };
      }
    }
    left += 1;
    right -= 1;
  }
  return { index: -1, comparisons };
}

assert.deepEqual(searchFromBothEnds([1, 2, 3, 4, 5], 5), { index: 4, comparisons: 2 });
assert.deepEqual(searchFromBothEnds([1, 2, 3, 4, 5], 3), { index: 2, comparisons: 5 });
assert.deepEqual(searchFromBothEnds([1, 2, 3, 4], 9), { index: -1, comparisons: 4 });
assert.deepEqual(searchFromBothEnds([], 9), { index: -1, comparisons: 0 });
assert.deepEqual(searchFromBothEnds([7], 7), { index: 0, comparisons: 1 }); // one item: tested once
assert.deepEqual(searchFromBothEnds([5, 1, 2, 5], 5), { index: 0, comparisons: 1 }); // left is tested first
console.log('Solution 34: all tests passed');
```

**Approach:** Two pointers walk inward. In each round the left item is tested, then the right item (unless both pointers are on the same item, which happens once for odd lengths). The loop ends when the pointers cross, by which time every position has been tested exactly once, so a miss costs exactly `n` comparisons. Targets near either end are found quickly, but the middle is the worst place, so the worst case is still `n`.

**Dry run:** `searchFromBothEnds([1, 2, 3, 4, 5], 3)`.

| Round | `left` | `right` | Tested | `comparisons` after | Result |
|---|---|---|---|---|---|
| 1 | 0 | 4 | `items[0]` = 1, then `items[4]` = 5 | 2 | no match |
| 2 | 1 | 3 | `items[1]` = 2, then `items[3]` = 4 | 4 | no match |
| 3 | 2 | 2 | `items[2]` = 3 (right equals left: tested once) | 5 | match, `return { index: 2, comparisons: 5 }` |

**Time complexity:** O(n), where n is `items.length`: at most n comparisons, and best case 1.

**Space complexity:** O(1) auxiliary: two pointers and a counter.

**Edge cases:** An empty list has `right = -1`, so the loop never runs. One item is tested once, not twice. Duplicates: the match that the left-then-right order meets first is returned, which need not be the lowest index.

**Additional test:** `searchFromBothEnds([5, 1, 2, 5], 5)` returns index 0 after 1 comparison (also asserted above).

### Solution 35: Counting Searcher

```js
const assert = require('node:assert/strict');

class CountingSearcher {
  constructor(items) {
    this.items = items;
    this.searches = 0;
    this.hits = 0;
    this.comparisons = 0;
  }

  search(target) {
    this.searches += 1;
    for (let index = 0; index < this.items.length; index++) {
      this.comparisons += 1;
      if (this.items[index] === target) {
        this.hits += 1;
        return index;
      }
    }
    return -1;
  }

  stats() {
    return {
      searches: this.searches,
      hits: this.hits,
      misses: this.searches - this.hits,
      comparisons: this.comparisons,
    };
  }

  averageComparisons() {
    if (this.searches === 0) {
      return 0;
    }
    return this.comparisons / this.searches;
  }
}

const searcher = new CountingSearcher([4, 8, 15]);
assert.equal(searcher.search(8), 1);
assert.equal(searcher.search(99), -1);
assert.deepEqual(searcher.stats(), { searches: 2, hits: 1, misses: 1, comparisons: 5 });
assert.equal(searcher.averageComparisons(), 2.5);
const empty = new CountingSearcher([]);
assert.equal(empty.averageComparisons(), 0); // additional test: no searches yet
assert.equal(empty.search(1), -1);
assert.deepEqual(empty.stats(), { searches: 1, hits: 0, misses: 1, comparisons: 0 });
console.log('Solution 35: all tests passed');
```

**Approach:** The class keeps its counters as properties, so they survive between method calls. `search` is the standard counted scan with two extra updates: the search counter goes up on entry and the hit counter goes up on a hit. Misses are derived (`searches - hits`) rather than stored, so they can never disagree with the other two numbers. The average guards against division by zero.

**Dry run:** `search(8)` then `search(99)` on `[4, 8, 15]`.

| Call | Items tested | `searches` | `hits` | `comparisons` |
|---|---|---|---|---|
| start | | 0 | 0 | 0 |
| `search(8)` | 4, 8 | 1 | 1 | 2 |
| `search(99)` | 4, 8, 15 | 2 | 1 | 5 |

`averageComparisons()` returns `5 / 2`, which is `2.5`.

**Time complexity:** `search` is O(n), where n is the number of items; `stats` and `averageComparisons` are O(1).

**Space complexity:** O(1) auxiliary per call: the class stores four numbers and a reference to the list.

**Edge cases:** Before any search the average is `0`. Searching an empty list counts as a search and a miss with 0 comparisons. The list is shared, not copied, so changes made elsewhere are visible to later searches.

**Additional test:** the empty searcher reports an average of `0` and one miss after one search (also asserted above).


### Solution 36: Slot Average Versus Value Average

```js
const assert = require('node:assert/strict');

function firstPosition(items, value) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === value) {
      return index;
    }
  }
  return -1;
}

function hitAverages(items) {
  let slotTotal = 0;
  let valueTotal = 0;
  let distinctCount = 0;
  for (let slot = 0; slot < items.length; slot++) {
    const first = firstPosition(items, items[slot]);
    const cost = first + 1;
    slotTotal += cost;
    if (first === slot) {
      valueTotal += cost;
      distinctCount += 1;
    }
  }
  return { bySlot: slotTotal / items.length, byValue: valueTotal / distinctCount };
}

assert.deepEqual(hitAverages([5, 5, 5, 9]), { bySlot: 1.75, byValue: 2.5 });
assert.deepEqual(hitAverages([1, 2, 3, 4]), { bySlot: 2.5, byValue: 2.5 });
assert.deepEqual(hitAverages([7]), { bySlot: 1, byValue: 1 });
assert.deepEqual(hitAverages(['a', 'b', 'a', 'b']), { bySlot: 1.5, byValue: 1.5 }); // additional test: alternating repeats
console.log('Solution 36: all tests passed');
```

**Approach:** A front-to-back search for a value always stops at its first occurrence, so every slot holding that value costs the same: first index plus 1. The slot average adds that cost for every slot, which gives repeated values extra weight. The value average counts a value once, at the slot where it first appears (`first === slot`). With no duplicates the two averages agree, which is the `(n + 1) / 2` of the lesson. Duplicates pull the slot average down when the repeated value sits early.

**Dry run:** `hitAverages([5, 5, 5, 9])`.

| `slot` | `items[slot]` | `first` | Cost | `slotTotal` | First appearance? | `valueTotal` | `distinctCount` |
|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 | 1 | 1 | yes | 1 | 1 |
| 1 | 5 | 0 | 1 | 2 | no | 1 | 1 |
| 2 | 5 | 0 | 1 | 3 | no | 1 | 1 |
| 3 | 9 | 3 | 4 | 7 | yes | 5 | 2 |

The function returns `7 / 4 = 1.75` and `5 / 2 = 2.5`.

**Time complexity:** O(n squared), where n is `items.length`: each of the n slots runs a search that may scan up to n items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One item gives 1 for both. No duplicates makes the averages equal. All items equal gives 1 and 1.

**Additional test:** `hitAverages(['a', 'b', 'a', 'b'])` returns `{ bySlot: 1.5, byValue: 1.5 }` (also asserted above).

### Solution 37: Find Next Button

```js
const assert = require('node:assert/strict');

class FindCursor {
  constructor(items, target) {
    this.items = items;
    this.target = target;
    this.position = 0;
  }

  next() {
    for (let index = this.position; index < this.items.length; index++) {
      if (this.items[index] === this.target) {
        this.position = index + 1;
        return index;
      }
    }
    this.position = 0;
    return -1;
  }

  reset() {
    this.position = 0;
  }
}

const cursor = new FindCursor(['a', 'b', 'a', 'c', 'a'], 'a');
assert.equal(cursor.next(), 0);
assert.equal(cursor.next(), 2);
assert.equal(cursor.next(), 4);
assert.equal(cursor.next(), -1);
assert.equal(cursor.next(), 0);
cursor.next();
cursor.reset();
assert.equal(cursor.next(), 0); // additional test: reset starts over at once
const missing = new FindCursor(['x'], 'z');
assert.equal(missing.next(), -1);
assert.equal(missing.next(), -1); // a missing target keeps reporting -1
console.log('Solution 37: all tests passed');
```

**Approach:** The only state is `position`, the index where the next scan starts. A hit stores `index + 1`, so the following call resumes right after the match and never re-tests earlier items. Running off the end means "no more matches": the cursor answers `-1` and moves back to 0, so the call after that starts a new round. `reset` just stores 0.

**Dry run:** the first four calls of `next()` on `['a', 'b', 'a', 'c', 'a']` with target `'a'`.

| Call | `position` at start | Items tested | Result | `position` after |
|---|---|---|---|---|
| 1 | 0 | `a` | 0 | 1 |
| 2 | 1 | `b`, `a` | 2 | 3 |
| 3 | 3 | `c`, `a` | 4 | 5 |
| 4 | 5 | (none) | -1 | 0 |

**Time complexity:** O(k) per call, where k is the number of items scanned in that call. Going through all matches once costs O(n) in total, not O(n) per match.

**Space complexity:** O(1) auxiliary: one stored number.

**Edge cases:** A missing target gives `-1` on every call. An empty list gives `-1` immediately. After a `-1` the next call starts at the front, as the problem states.

**Additional test:** after `reset()` the next call returns `0` (also asserted above).

### Solution 38: First Outside the Quotes

```js
const assert = require('node:assert/strict');

function firstOutsideQuotes(text, target) {
  let insideQuotes = false;
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (character === '"') {
      insideQuotes = !insideQuotes;
    } else if (!insideQuotes && character === target) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstOutsideQuotes('say "a,b", c,d', ','), 9);
assert.equal(firstOutsideQuotes('"x,y"', ','), -1);
assert.equal(firstOutsideQuotes('a;b', ';'), 1);
assert.equal(firstOutsideQuotes('x "y,z', ','), -1); // additional test: an unterminated quote
assert.equal(firstOutsideQuotes('', ','), -1);
console.log('Solution 38: all tests passed');
```

**Approach:** Whether a comma counts depends on what the scan has already passed, so the scan carries a flag. Every `"` flips it (`!insideQuotes` is the opposite of the current value), and the target is only tested while the flag is off. Quote characters never reach the `else if`, so they are never matches. The first outside match returns.

**Dry run:** `firstOutsideQuotes('say "a,b", c,d', ',')`.

| `index` | `character` | `insideQuotes` afterwards | Action |
|---|---|---|---|
| 0 to 3 | `s`, `a`, `y`, space | false | not the target |
| 4 | `"` | true | flag flips |
| 5, 6, 7 | `a`, `,`, `b` | true | inside: the comma at 6 is ignored |
| 8 | `"` | false | flag flips |
| 9 | `,` | false | outside and equal to the target: `return 9` |

**Time complexity:** O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary: one boolean.

**Edge cases:** An empty text returns `-1`. An unterminated quote leaves the flag on to the end. A target that never occurs outside quotes returns `-1`.

**Additional test:** `firstOutsideQuotes('x "y,z', ',')` returns `-1` (also asserted above).

### Solution 39: First Repeated Character

```js
const assert = require('node:assert/strict');

function firstRepeatedCharacter(text) {
  let comparisons = 0;
  for (let position = 1; position < text.length; position++) {
    for (let earlier = 0; earlier < position; earlier++) {
      comparisons += 1;
      if (text[earlier] === text[position]) {
        return { character: text[position], index: position, comparisons };
      }
    }
  }
  return { character: null, index: -1, comparisons };
}

assert.deepEqual(firstRepeatedCharacter('abcba'), { character: 'b', index: 3, comparisons: 5 });
assert.deepEqual(firstRepeatedCharacter('abc'), { character: null, index: -1, comparisons: 3 });
assert.deepEqual(firstRepeatedCharacter(''), { character: null, index: -1, comparisons: 0 });
assert.deepEqual(firstRepeatedCharacter('aa'), { character: 'a', index: 1, comparisons: 1 }); // additional test: repeat at once
console.log('Solution 39: all tests passed');
```

**Approach:** For each position the inner loop is a linear search over the positions before it, with the character at that position as the target. A hit means "seen before", and since positions are visited in order the first hit overall is the first repeated character. The outer loop can start at 1, because position 0 has nothing before it. A repeated character must appear within the first `k + 1` characters if the text uses only `k` different characters, so for lower-case letters the work is bounded by about 26 squared, however long the text is. Over arbitrary characters the worst case grows with n squared.

**Dry run:** `firstRepeatedCharacter('abcba')`.

| `position` | Character | `earlier` tests | `comparisons` after | Result |
|---|---|---|---|---|
| 1 | `b` | `a` | 1 | no match |
| 2 | `c` | `a`, `b` | 3 | no match |
| 3 | `b` | `a`, then `b` | 5 | match, `return { character: 'b', index: 3, comparisons: 5 }` |

**Time complexity:** O(n squared) in the worst case, where n is `text.length` and all characters differ; at most about `n * (n - 1) / 2` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty or one-character text makes no comparisons. A repeat at positions 0 and 1 costs one comparison.

**Additional test:** `firstRepeatedCharacter('aa')` returns `{ character: 'a', index: 1, comparisons: 1 }` (also asserted above).

### Solution 40: Nearest Cell to a Start

```js
const assert = require('node:assert/strict');

function nearestCell(grid, target, startRow, startCol) {
  let best = null;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (grid[row][col] === target) {
        const distance = Math.abs(row - startRow) + Math.abs(col - startCol);
        if (best === null || distance < best.distance) {
          best = { row, col, distance };
          if (distance === 0) {
            return best;
          }
        }
      }
    }
  }
  return best;
}

assert.deepEqual(nearestCell([[1, 0, 1], [0, 0, 0], [1, 0, 1]], 1, 1, 1), { row: 0, col: 0, distance: 2 });
assert.deepEqual(nearestCell([[0, 0], [0, 1]], 1, 0, 0), { row: 1, col: 1, distance: 2 });
assert.equal(nearestCell([[0, 0]], 9, 0, 0), null);
assert.deepEqual(nearestCell([[1, 1], [1, 1]], 1, 1, 1), { row: 1, col: 1, distance: 0 }); // additional test: the start cell matches
assert.equal(nearestCell([], 1, 0, 0), null);
console.log('Solution 40: all tests passed');
```

**Approach:** Finding the closest match is a best-so-far search, so every match must be examined: a later cell may be closer. The distance of each match is compared with the best so far, and the strict `<` keeps the first cell of a tie, which is the first in reading order. A distance of 0 means the robot is standing on a match, which nothing can beat, so that is the one early return.

**Dry run:** `nearestCell([[0, 0], [0, 1]], 1, 0, 0)`.

| Step | `row` | `col` | Cell | Match? | Distance | `best` afterwards |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | no | | null |
| 2 | 0 | 1 | 0 | no | | null |
| 3 | 1 | 0 | 0 | no | | null |
| 4 | 1 | 1 | 1 | yes | 2 | `{ row: 1, col: 1, distance: 2 }` |

**Time complexity:** O(n), where n is the number of cells (rows times columns); all cells are tested unless the start cell matches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid returns `null`. Matches at equal distances keep the earliest. A match at the start returns at once with distance 0.

**Additional test:** `nearestCell([[1, 1], [1, 1]], 1, 1, 1)` returns the start cell itself (also asserted above).


### Solution 41: Min and Max in Fewer Comparisons

```js
const assert = require('node:assert/strict');

function minMaxWithCount(numbers) {
  let comparisons = 0;
  let min;
  let max;
  let start;
  if (numbers.length % 2 === 1) {
    min = numbers[0];
    max = numbers[0];
    start = 1;
  } else {
    comparisons += 1;
    if (numbers[0] < numbers[1]) {
      min = numbers[0];
      max = numbers[1];
    } else {
      min = numbers[1];
      max = numbers[0];
    }
    start = 2;
  }
  for (let index = start; index < numbers.length; index += 2) {
    let small = numbers[index];
    let large = numbers[index + 1];
    comparisons += 1;
    if (small > large) {
      small = numbers[index + 1];
      large = numbers[index];
    }
    comparisons += 1;
    if (large > max) {
      max = large;
    }
    comparisons += 1;
    if (small < min) {
      min = small;
    }
  }
  return { min, max, comparisons };
}

assert.deepEqual(minMaxWithCount([3, 9, 1, 7]), { min: 1, max: 9, comparisons: 4 });
assert.deepEqual(minMaxWithCount([4, 2, 8]), { min: 2, max: 8, comparisons: 3 });
assert.deepEqual(minMaxWithCount([5]), { min: 5, max: 5, comparisons: 0 });
const six = minMaxWithCount([6, 5, 4, 3, 2, 1]); // additional test: even length, pairs in descending order
assert.deepEqual(six, { min: 1, max: 6, comparisons: 7 });
assert.ok(six.comparisons < 2 * (6 - 1)); // fewer than two separate scans would need
console.log('Solution 41: all tests passed');
```

**Approach:** Within a pair, the smaller number can only improve the minimum and the larger can only improve the maximum, so each number is compared with just one running value instead of both. One comparison orders the pair, one tests the larger against `max`, one tests the smaller against `min`: 3 comparisons for 2 numbers, about `3n / 2` in total, against `2(n - 1)` for two separate scans. The parity check handles the leftover number when the length is odd.

**Dry run:** `minMaxWithCount([3, 9, 1, 7])` (even length).

| Step | Pair | Comparisons made | `min` | `max` | `comparisons` after |
|---|---|---|---|---|---|
| start | `3, 9` | `3 < 9` | 3 | 9 | 1 |
| 1 | `1, 7` | `1 > 7`? no, so small 1, large 7 | 3 | 9 | 2 |
| 2 | | `7 > 9`? no | 3 | 9 | 3 |
| 3 | | `1 < 3`? yes | 1 | 9 | 4 |

**Time complexity:** O(n), where n is `numbers.length`: exactly `3(n - 1) / 2` comparisons for odd n and `3n / 2 - 2` for even n.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One number costs 0 comparisons. Two numbers cost 1. Equal numbers need no special case: the ordering step puts one of them in each role, and the later strict tests leave `min` and `max` unchanged.

**Additional test:** the descending six-number input costs 7 comparisons, fewer than the 10 that two scans need (also asserted above).

### Solution 42: Word Search in a Letter Grid

```js
const assert = require('node:assert/strict');

function matchesAt(grid, word, row, col, rowStep, colStep) {
  for (let k = 0; k < word.length; k++) {
    const r = row + k * rowStep;
    const c = col + k * colStep;
    if (r >= grid.length || c >= grid[r].length) {
      return false; // the word would leave the grid
    }
    if (grid[r][c] !== word[k]) {
      return false; // first mismatch: stop comparing
    }
  }
  return true;
}

function findWordInGrid(grid, word) {
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (matchesAt(grid, word, row, col, 0, 1)) {
        return { row, col, direction: 'right' };
      }
      if (matchesAt(grid, word, row, col, 1, 0)) {
        return { row, col, direction: 'down' };
      }
    }
  }
  return null;
}

const grid = [
  ['c', 'a', 't'],
  ['o', 'x', 'a'],
  ['w', 'x', 'p'],
];
assert.deepEqual(findWordInGrid(grid, 'cat'), { row: 0, col: 0, direction: 'right' });
assert.deepEqual(findWordInGrid(grid, 'cow'), { row: 0, col: 0, direction: 'down' });
assert.deepEqual(findWordInGrid(grid, 'tap'), { row: 0, col: 2, direction: 'down' });
assert.equal(findWordInGrid(grid, 'dog'), null);
assert.deepEqual(findWordInGrid(grid, 'x'), { row: 1, col: 1, direction: 'right' }); // additional test: one letter, both directions fit
assert.equal(findWordInGrid(grid, 'catapult'), null); // longer than the grid
assert.equal(findWordInGrid([], 'a'), null);
console.log('Solution 42: all tests passed');
```

**Approach:** There are three nested searches. The outer two visit every start cell in reading order. The third, inside `matchesAt`, compares the word with the cells along one direction and stops at the first mismatch or at the grid edge. Splitting the third out into a helper keeps the loops readable, and the `rowStep` and `colStep` arguments (0 and 1 for right, 1 and 0 for down) let one helper serve both directions. Trying `'right'` before `'down'` fixes which answer wins when both fit.

**Dry run:** `findWordInGrid(grid, 'cow')`.

| Step | Start cell | Direction | Letters compared | Result |
|---|---|---|---|---|
| 1 | (0, 0) `c` | right | `c = c`, then `a` against `o` | mismatch, false |
| 2 | (0, 0) `c` | down | `c = c`, `o = o`, `w = w` | true, `return { row: 0, col: 0, direction: 'down' }` |

**Time complexity:** O(r * c * L) in the worst case, where r and c are the grid's rows and columns and L is `word.length`. Usually each try stops after one or two letters.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid returns `null`. A word longer than a row or column fails at the edge check. A one-letter word matches in both directions at its first cell, and `'right'` wins.

**Additional test:** `findWordInGrid(grid, 'x')` returns row 1, column 1 with direction `'right'` (also asserted above).

### Solution 43: Skip Ahead Using What You Know

```js
const assert = require('node:assert/strict');

function stepSearch(items, target, maxStep) {
  let comparisons = 0;
  let index = 0;
  while (index < items.length) {
    comparisons += 1;
    if (items[index] === target) {
      return { index, comparisons };
    }
    const gap = Math.abs(items[index] - target);
    index += Math.ceil(gap / maxStep);
  }
  return { index: -1, comparisons };
}

function plainIndex(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

assert.deepEqual(stepSearch([4, 5, 6, 7, 8, 7, 6], 8, 1), { index: 4, comparisons: 2 });
assert.deepEqual(stepSearch([4, 5, 6, 7, 8, 7, 6], 9, 1), { index: -1, comparisons: 2 });
assert.deepEqual(stepSearch([10, 12, 11, 9, 7, 8], 7, 2), { index: 4, comparisons: 3 });
assert.deepEqual(stepSearch([], 3, 1), { index: -1, comparisons: 0 });
// additional test: the first occurrence is never skipped, and the answer always agrees with a plain scan
const wave = [3, 4, 3, 2, 3, 4, 5, 4, 3];
for (let target = 0; target <= 7; target++) {
  assert.equal(stepSearch(wave, target, 1).index, plainIndex(wave, target));
}
assert.deepEqual(stepSearch([5, 5, 5], 6, 1), { index: -1, comparisons: 3 }); // worst case: nothing can be skipped
console.log('Solution 43: all tests passed');
```

**Approach:** When the item at `index` is `gap` away from the target and neighbours differ by at most `maxStep`, the item `j` positions later is at least `gap - j * maxStep` away, so it cannot equal the target while `j * maxStep < gap`. The earliest possible position is therefore `Math.ceil(gap / maxStep)` places ahead, and every position in between is safe to skip. Because only impossible positions are skipped, the first position that does match is the first occurrence. The test loop over many targets confirms this against a plain scan.

**Dry run:** `stepSearch([4, 5, 6, 7, 8, 7, 6], 8, 1)`.

| Step | `index` | `items[index]` | Equal to 8? | `gap` | Jump | Next `index` |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | no | 4 | `ceil(4 / 1)` = 4 | 4 |
| 2 | 4 | 8 | yes | | | `return { index: 4, comparisons: 2 }` |

**Time complexity:** O(n) in the worst case, where n is `items.length`. When the item is only 1 away from the target, the jump is 1, so nothing can be skipped (the last assertion shows this). With large gaps it can be far fewer than n.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `-1` with 0 comparisons. A jump is at least 1 because a non-matching whole-number item has `gap >= 1`, so the loop always makes progress. The method relies on the promise about neighbours: with data that breaks it, the skips could miss the target.

**Additional test:** `stepSearch` agrees with a plain scan for every target from 0 to 7 on the sample wave (also asserted above).

### Solution 44: Transpose on Hit

```js
const assert = require('node:assert/strict');

class TransposeList {
  constructor(items) {
    this.items = items.slice();
    this.total = 0;
  }

  search(target) {
    let comparisons = 0;
    for (let index = 0; index < this.items.length; index++) {
      comparisons += 1;
      if (this.items[index] === target) {
        if (index > 0) {
          const before = this.items[index - 1];
          this.items[index - 1] = this.items[index];
          this.items[index] = before;
        }
        this.total += comparisons;
        return { found: true, comparisons };
      }
    }
    this.total += comparisons;
    return { found: false, comparisons };
  }

  toArray() {
    return this.items.slice();
  }

  totalComparisons() {
    return this.total;
  }
}

const original = ['a', 'b', 'c', 'd'];
const list = new TransposeList(original);
assert.deepEqual(list.search('d'), { found: true, comparisons: 4 });
assert.deepEqual(list.toArray(), ['a', 'b', 'd', 'c']);
assert.deepEqual(list.search('d'), { found: true, comparisons: 3 });
assert.deepEqual(list.search('d'), { found: true, comparisons: 2 });
assert.deepEqual(list.toArray(), ['d', 'a', 'b', 'c']);
assert.equal(list.totalComparisons(), 9); // a plain list would have charged 12
assert.deepEqual(original, ['a', 'b', 'c', 'd']); // the caller's array is untouched
assert.deepEqual(list.search('z'), { found: false, comparisons: 4 }); // additional test: a miss changes no order
assert.deepEqual(list.toArray(), ['d', 'a', 'b', 'c']);
assert.deepEqual(list.search('d'), { found: true, comparisons: 1 }); // already first: no swap
assert.equal(list.totalComparisons(), 14);
console.log('Solution 44: all tests passed');
```

**Approach:** The scan is the usual counted scan. When it finds the target at `index > 0`, the found item and the item before it trade places, so a popular item moves up one slot per hit. Misses and hits at index 0 change nothing. The constructor stores `items.slice()`, a copy, so the caller's array is never reordered. Both the hit and the miss branches add their count to the running total.

**Dry run:** three searches for `'d'` in `['a', 'b', 'c', 'd']`.

| Search | Comparisons | List before | Swap | List after | `total` |
|---|---|---|---|---|---|
| 1 | 4 | a, b, c, d | `d` with `c` | a, b, d, c | 4 |
| 2 | 3 | a, b, d, c | `d` with `b` | a, d, b, c | 7 |
| 3 | 2 | a, d, b, c | `d` with `a` | d, a, b, c | 9 |

**Time complexity:** `search` is O(n) per call, where n is the list length; the swap is O(1). Over a run of repeated requests for popular items the average cost falls.

**Space complexity:** O(n) for the stored copy; O(1) auxiliary per call.

**Edge cases:** An item at index 0 is not swapped. A miss costs n and reorders nothing. An empty list always misses with 0 comparisons.

**Additional test:** after a miss and a hit at index 0 the total is 14 (also asserted above).

### Solution 45: Unsorted Set From Scratch

```js
const assert = require('node:assert/strict');

class UnsortedSet {
  constructor() {
    this.items = [];
    this.comparisonCount = 0;
  }

  locate(value) {
    for (let index = 0; index < this.items.length; index++) {
      this.comparisonCount += 1;
      if (this.items[index] === value) {
        return index;
      }
    }
    return -1;
  }

  add(value) {
    if (this.locate(value) !== -1) {
      return false;
    }
    this.items.push(value);
    return true;
  }

  has(value) {
    return this.locate(value) !== -1;
  }

  remove(value) {
    const index = this.locate(value);
    if (index === -1) {
      return false;
    }
    const last = this.items.pop();
    if (index < this.items.length) {
      this.items[index] = last; // fill the gap with the last item
    }
    return true;
  }

  size() {
    return this.items.length;
  }

  toArray() {
    return this.items.slice();
  }

  comparisons() {
    return this.comparisonCount;
  }
}

const set = new UnsortedSet();
assert.equal(set.add(5), true);
assert.equal(set.add(7), true);
assert.equal(set.add(5), false);
assert.equal(set.has(7), true);
assert.equal(set.remove(5), true);
assert.deepEqual(set.toArray(), [7]);
assert.equal(set.comparisons(), 5);
assert.equal(set.remove(99), false);
assert.equal(set.size(), 1);
const big = new UnsortedSet(); // additional test: adding n distinct values costs 0 + 1 + ... + (n - 1)
for (let value = 0; value < 100; value++) {
  big.add(value);
}
assert.equal(big.comparisons(), 4950);
console.log('Solution 45: all tests passed');
```

**Approach:** Every operation begins with the same search, so it is written once as `locate`, which also keeps the comparison counter. `add` refuses duplicates by searching first, `has` only reports, and `remove` finds the slot and then avoids shifting: the last item (`pop`) is moved into the freed slot, which is allowed because a set has no order to keep. When the removed item was itself the last one, there is nothing to move, which the `index < this.items.length` test handles.

**Dry run:** the operations of the example.

| Operation | Items tested | Result | Items afterwards | `comparisons()` |
|---|---|---|---|---|
| `add(5)` | none | true | [5] | 0 |
| `add(7)` | 5 | true | [5, 7] | 1 |
| `add(5)` | 5 (found) | false | [5, 7] | 2 |
| `has(7)` | 5, 7 | true | [5, 7] | 4 |
| `remove(5)` | 5 (found), then 7 moves to slot 0 | true | [7] | 5 |

**Time complexity:** `add`, `has` and `remove` are O(n) each, where n is the number of stored values. Building a set of n distinct values therefore costs O(n squared) comparisons in total (4,950 for n = 100). A hash-based set (Phase 5) makes each operation about O(1) on average.

**Space complexity:** O(n) for the stored values; O(1) auxiliary per operation.

**Edge cases:** Removing the only item, or the last one, leaves an empty or shorter array without a stray assignment. Removing an absent value returns `false` after a full scan.

**Additional test:** 100 distinct adds cost exactly 4,950 comparisons (also asserted above).


### Solution 46: Find the Failing Case

```js
const assert = require('node:assert/strict');

function referenceIndex(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

function firstFailingCase(candidate, cases) {
  for (let caseIndex = 0; caseIndex < cases.length; caseIndex++) {
    const items = cases[caseIndex].items;
    const target = cases[caseIndex].target;
    const expected = referenceIndex(items, target);
    let actual;
    try {
      actual = candidate(items.slice(), target);
    } catch (error) {
      return caseIndex; // a crash is a failure
    }
    if (actual !== expected) {
      return caseIndex;
    }
  }
  return -1;
}

function correct(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}
function givesUpEarly(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    } else {
      return -1;
    }
  }
  return -1;
}
function returnsLast(items, target) {
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

const cases = [
  { items: [4, 8, 15], target: 15 },
  { items: [], target: 1 },
  { items: [7, 7], target: 7 },
];
assert.equal(firstFailingCase(givesUpEarly, cases), 0);
assert.equal(firstFailingCase(correct, cases), -1);
assert.equal(firstFailingCase(returnsLast, cases), 2);
assert.equal(firstFailingCase(correct, []), -1); // additional test: no cases at all

// additional test: a well-chosen list of cases catches every classic bug
const standard = [
  { items: [4, 8, 15], target: 4 },
  { items: [4, 8, 15], target: 15 },
  { items: [4, 8, 15], target: 99 },
  { items: [], target: 1 },
  { items: [7, 7], target: 7 },
];
function skipsFirst(items, target) {
  for (let index = 1; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}
function stopsOneEarly(items, target) {
  for (let index = 0; index < items.length - 1; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}
function noFinalReturn(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
}
function throwsOnEmpty(items, target) {
  const firstItem = items[0].toString();
  return firstItem === String(target) ? 0 : correct(items, target);
}
assert.equal(firstFailingCase(correct, standard), -1);
assert.equal(firstFailingCase(givesUpEarly, standard), 1);
assert.equal(firstFailingCase(skipsFirst, standard), 0);
assert.equal(firstFailingCase(stopsOneEarly, standard), 1);
assert.equal(firstFailingCase(noFinalReturn, standard), 2);
assert.equal(firstFailingCase(throwsOnEmpty, standard), 3);
assert.equal(firstFailingCase(returnsLast, standard), 4);
console.log('Solution 46: all tests passed');
```

**Approach:** The trusted answer comes from a small hand-written scan. For each case the candidate gets a **copy** of the items, so a candidate that modifies its input cannot change what later cases see. `try ... catch` turns a thrown error into a failure instead of stopping the checker. The first disagreement returns the case index. The second half of the code shows why the list of cases matters: the five standard cases (target first, last, absent, empty list, duplicates) catch every one of seven classic bugs, and each bug is caught by a different case.

**Dry run:** `firstFailingCase(returnsLast, cases)`.

| `caseIndex` | `items`, `target` | Expected | Candidate gives | Same? |
|---|---|---|---|---|
| 0 | `[4, 8, 15]`, 15 | 2 | 2 | yes |
| 1 | `[]`, 1 | -1 | -1 | yes |
| 2 | `[7, 7]`, 7 | 0 | 1 | no, `return 2` |

**Time complexity:** O(c * n), where c is the number of cases and n the largest item list: each case runs the reference scan and the candidate once (assuming the candidate is a linear search).

**Space complexity:** O(n) auxiliary for the copy of one case's items at a time.

**Edge cases:** No cases returns `-1`. A candidate that returns `undefined` for a missing target differs from `-1` and fails. Compare with `!==`, so `0` and `-1` are never confused.

**Additional test:** the standard cases give the failing index of each classic bug (also asserted above).

### Solution 47: Count-Ordered List

```js
const assert = require('node:assert/strict');

class FrequencyList {
  constructor(items) {
    this.entries = [];
    for (let index = 0; index < items.length; index++) {
      this.entries.push({ value: items[index], count: 0 });
    }
  }

  search(target) {
    let comparisons = 0;
    for (let index = 0; index < this.entries.length; index++) {
      comparisons += 1;
      if (this.entries[index].value === target) {
        this.entries[index].count += 1;
        let position = index;
        while (position > 0 && this.entries[position - 1].count < this.entries[position].count) {
          const before = this.entries[position - 1];
          this.entries[position - 1] = this.entries[position];
          this.entries[position] = before;
          position -= 1;
        }
        return { found: true, comparisons };
      }
    }
    return { found: false, comparisons };
  }

  toArray() {
    const values = [];
    for (let index = 0; index < this.entries.length; index++) {
      values.push(this.entries[index].value);
    }
    return values;
  }

  countsArray() {
    const counts = [];
    for (let index = 0; index < this.entries.length; index++) {
      counts.push(this.entries[index].count);
    }
    return counts;
  }
}

const list = new FrequencyList(['a', 'b', 'c', 'd']);
assert.deepEqual(list.search('c'), { found: true, comparisons: 3 });
assert.deepEqual(list.toArray(), ['c', 'a', 'b', 'd']);
assert.deepEqual(list.search('d'), { found: true, comparisons: 4 });
assert.deepEqual(list.toArray(), ['c', 'd', 'a', 'b']);
assert.deepEqual(list.search('d'), { found: true, comparisons: 2 });
assert.deepEqual(list.toArray(), ['d', 'c', 'a', 'b']);
assert.deepEqual(list.countsArray(), [2, 1, 0, 0]);
assert.deepEqual(list.search('z'), { found: false, comparisons: 4 }); // additional test: a miss changes nothing
assert.deepEqual(list.toArray(), ['d', 'c', 'a', 'b']);
assert.deepEqual(new FrequencyList([]).search('a'), { found: false, comparisons: 0 });
console.log('Solution 47: all tests passed');
```

**Approach:** Each entry is a small object with a value and a count, so the count travels with the item when it moves. After a hit, the entry is bubbled forward with repeated swaps while the entry before it has a **strictly smaller** count. Using `<` (not `<=`) means an item never jumps over an equally popular one, which keeps earlier arrivals ahead. Compared with transposition (one step per hit), the count rule can move an item several places at once, and the counts stay in non-increasing order.

**Dry run:** the second search, `search('d')`, on entries `c1, a0, b0, d0`.

| Step | Action | Entries afterwards |
|---|---|---|
| scan | tests `c`, `a`, `b`, `d` (4 comparisons); `d` found at index 3 | c1, a0, b0, d0 |
| count | `d.count` becomes 1 | c1, a0, b0, d1 |
| swap 1 | `b` has 0, which is less than 1: swap | c1, a0, d1, b0 |
| swap 2 | `a` has 0: swap | c1, d1, a0, b0 |
| stop | `c` has 1, which is not less than 1 | c1, d1, a0, b0 |

**Time complexity:** O(n) per search, where n is the list length: the scan plus at most n swaps.

**Space complexity:** O(n) for the entries; O(1) auxiliary per search.

**Edge cases:** A miss changes no counts and no order. An item already in front of every smaller count does not move. An empty list always misses with 0 comparisons.

**Additional test:** a miss returns `comparisons: 4` and leaves the order alone (also asserted above).

### Solution 48: Many Targets, One Pass

```js
const assert = require('node:assert/strict');

function firstPositionsOfAll(items, targets) {
  const slotOf = new Map();
  const positions = [];
  for (let slot = 0; slot < targets.length; slot++) {
    slotOf.set(targets[slot], slot);
    positions.push(-1);
  }
  let remaining = targets.length;
  let looks = 0;
  for (let index = 0; index < items.length && remaining > 0; index++) {
    looks += 1;
    const slot = slotOf.get(items[index]);
    if (slot !== undefined && positions[slot] === -1) {
      positions[slot] = index;
      remaining -= 1;
    }
  }
  return { positions, looks };
}

assert.deepEqual(firstPositionsOfAll([5, 3, 8, 3, 9], [8, 3, 7]), { positions: [2, 1, -1], looks: 5 });
assert.deepEqual(firstPositionsOfAll([5, 3, 8, 3, 9], [3, 8]), { positions: [1, 2], looks: 3 });
assert.deepEqual(firstPositionsOfAll([1, 2], []), { positions: [], looks: 0 });
assert.deepEqual(firstPositionsOfAll([], [1]), { positions: [-1], looks: 0 });
assert.deepEqual(firstPositionsOfAll([4], [4]), { positions: [0], looks: 1 }); // additional test: slot 0 is a real slot
console.log('Solution 48: all tests passed');
```

**Approach:** The map answers "is this item one of the targets, and which slot of the answer does it fill?" in one step, so each item costs one look instead of one comparison per target. The scan stays a linear search: front to back, one item at a time, with an early exit when `remaining` reaches 0. A slot is filled only once (`positions[slot] === -1`), so repeated items keep the first index. The test `slot !== undefined` is deliberate: slot `0` is falsy but valid.

**Dry run:** `firstPositionsOfAll([5, 3, 8, 3, 9], [3, 8])`. The map is `3 -> 0`, `8 -> 1`, and `remaining` is 2.

| `index` | Item | Slot | `positions` after | `remaining` | Action |
|---|---|---|---|---|---|
| 0 | 5 | none | [-1, -1] | 2 | continue |
| 1 | 3 | 0 | [1, -1] | 1 | continue |
| 2 | 8 | 1 | [1, 2] | 0 | the loop ends |

**Time complexity:** O(n + m), where n is `items.length` and m is `targets.length`: m map insertions, at most n looks, and about one map lookup per look. `m` separate scans would cost up to `m * n`.

**Space complexity:** O(m) for the map and the answer.

**Edge cases:** No targets means no scan. An empty list leaves every position at `-1`. Targets must be distinct, otherwise the map keeps only the last slot for a repeated target.

**Additional test:** `firstPositionsOfAll([4], [4])` returns position 0 (also asserted above).

### Solution 49: Shortest Gap Between Two Values

```js
const assert = require('node:assert/strict');

function shortestGap(items, a, b) {
  let lastA = -1;
  let lastB = -1;
  let shortest = -1;
  for (let index = 0; index < items.length; index++) {
    if (items[index] === a) {
      lastA = index;
      if (lastB !== -1) {
        const gap = index - lastB;
        if (shortest === -1 || gap < shortest) {
          shortest = gap;
        }
      }
    } else if (items[index] === b) {
      lastB = index;
      if (lastA !== -1) {
        const gap = index - lastA;
        if (shortest === -1 || gap < shortest) {
          shortest = gap;
        }
      }
    }
  }
  return shortest;
}

function slowShortestGap(items, a, b) {
  let shortest = -1;
  for (let i = 0; i < items.length; i++) {
    for (let j = 0; j < items.length; j++) {
      if (items[i] === a && items[j] === b) {
        const gap = Math.abs(i - j);
        if (shortest === -1 || gap < shortest) {
          shortest = gap;
        }
      }
    }
  }
  return shortest;
}

assert.equal(shortestGap(['x', 'a', 'y', 'b', 'a', 'b'], 'a', 'b'), 1);
assert.equal(shortestGap(['b', 'y', 'y', 'a'], 'a', 'b'), 3);
assert.equal(shortestGap(['a', 'a'], 'a', 'b'), -1);
assert.equal(shortestGap([], 'a', 'b'), -1);
const samples = [['a', 'b'], ['b', 'a', 'a', 'b'], ['a', 'x', 'x', 'b', 'x', 'a'], ['x', 'a', 'x']];
for (let index = 0; index < samples.length; index++) { // additional test: agrees with the slow every-pair version
  assert.equal(shortestGap(samples[index], 'a', 'b'), slowShortestGap(samples[index], 'a', 'b'));
}
console.log('Solution 49: all tests passed');
```

**Approach:** The slow idea compares every `a` position with every `b` position. But for a newly met `a`, the only `b` worth pairing it with is the **latest** one before it, because every earlier `b` is further away. The same holds for a new `b`. So the scan remembers `lastA` and `lastB`, and each hit offers one candidate distance, giving the answer in a single pass. `shortest` starts at `-1`, meaning "no pair yet", which is also the required answer when a value is missing.

**Dry run:** `shortestGap(['x', 'a', 'y', 'b', 'a', 'b'], 'a', 'b')`.

| `index` | Item | `lastA` | `lastB` | Candidate gap | `shortest` after |
|---|---|---|---|---|---|
| 0 | `x` | -1 | -1 | | -1 |
| 1 | `a` | 1 | -1 | none (no `b` yet) | -1 |
| 2 | `y` | 1 | -1 | | -1 |
| 3 | `b` | 1 | 3 | 3 - 1 = 2 | 2 |
| 4 | `a` | 4 | 3 | 4 - 3 = 1 | 1 |
| 5 | `b` | 4 | 5 | 5 - 4 = 1 | 1 |

**Time complexity:** O(n), where n is `items.length`. The every-pair version is O(n squared).

**Space complexity:** O(1) auxiliary: three variables.

**Edge cases:** A missing value leaves `shortest` at `-1`. An empty list returns `-1`. Because `a !== b`, `else if` is safe: an item is never both.

**Additional test:** the one-pass answer agrees with the every-pair version on four sample lists (also asserted above).

### Solution 50: Parking Ledger

```js
const assert = require('node:assert/strict');

class ParkingLedger {
  constructor() {
    this.cars = [];
    this.comparisonCount = 0;
  }

  locate(plate) {
    for (let index = 0; index < this.cars.length; index++) {
      this.comparisonCount += 1;
      if (this.cars[index].plate === plate) {
        return index;
      }
    }
    return -1;
  }

  park(plate, level) {
    if (this.locate(plate) !== -1) {
      return false;
    }
    this.cars.push({ plate, level });
    return true;
  }

  levelOf(plate) {
    const index = this.locate(plate);
    if (index === -1) {
      return null;
    }
    return this.cars[index].level;
  }

  leave(plate) {
    const index = this.locate(plate);
    if (index === -1) {
      return false;
    }
    for (let next = index + 1; next < this.cars.length; next++) {
      this.cars[next - 1] = this.cars[next];
    }
    this.cars.pop();
    return true;
  }

  carsOnLevel(level) {
    const plates = [];
    for (let index = 0; index < this.cars.length; index++) {
      this.comparisonCount += 1;
      if (this.cars[index].level === level) {
        plates.push(this.cars[index].plate);
      }
    }
    return plates;
  }

  latestOnLevel(level) {
    for (let index = this.cars.length - 1; index >= 0; index--) {
      this.comparisonCount += 1;
      if (this.cars[index].level === level) {
        return this.cars[index].plate;
      }
    }
    return null;
  }

  size() {
    return this.cars.length;
  }

  comparisons() {
    return this.comparisonCount;
  }
}

const garage = new ParkingLedger();
assert.equal(garage.park('AB1', 1), true);
assert.equal(garage.park('CD2', 2), true);
assert.equal(garage.park('EF3', 1), true);
assert.equal(garage.park('AB1', 3), false);
assert.equal(garage.levelOf('CD2'), 2);
assert.deepEqual(garage.carsOnLevel(1), ['AB1', 'EF3']);
assert.equal(garage.latestOnLevel(1), 'EF3');
assert.equal(garage.leave('CD2'), true);
assert.deepEqual(garage.carsOnLevel(1), ['AB1', 'EF3']);
assert.equal(garage.comparisons(), 14);
assert.equal(garage.size(), 2);
assert.equal(garage.leave('ZZ9'), false); // additional test: unknown plate, level with no cars
assert.equal(garage.levelOf('ZZ9'), null);
assert.equal(garage.latestOnLevel(7), null);
assert.deepEqual(garage.carsOnLevel(7), []);
console.log('Solution 50: all tests passed');
```

**Approach:** The class is four kinds of linear search on one array, each with the stopping rule that suits its question. A plate lookup (`locate`) stops at the first match, and `park`, `levelOf` and `leave` all reuse it. `carsOnLevel` wants every match, so it never stops early. `latestOnLevel` wants the last match, so it scans from the back and stops at the first hit. `leave` keeps the arrival order by copying every later car one slot to the left and then dropping the last slot. A single counter, updated only where a car is tested, adds up the cost of everything.

**Dry run:** the comparison counts of the example operations.

| Operation | Cars tested | Result | `comparisons()` |
|---|---|---|---|
| `park('AB1', 1)` | none | true | 0 |
| `park('CD2', 2)` | AB1 | true | 1 |
| `park('EF3', 1)` | AB1, CD2 | true | 3 |
| `park('AB1', 3)` | AB1 (found) | false | 4 |
| `levelOf('CD2')` | AB1, CD2 | 2 | 6 |
| `carsOnLevel(1)` | AB1, CD2, EF3 | ['AB1', 'EF3'] | 9 |
| `latestOnLevel(1)` | EF3 (from the back) | 'EF3' | 10 |
| `leave('CD2')` | AB1, CD2, then EF3 shifts left | true | 12 |
| `carsOnLevel(1)` | AB1, EF3 | ['AB1', 'EF3'] | 14 |

**Time complexity:** every method is O(n), where n is the number of cars, except `size` and `comparisons`, which are O(1). `leave` adds an O(n) shift after its O(n) scan.

**Space complexity:** O(n) to store the cars; `carsOnLevel` builds a list of up to n plates.

**Edge cases:** An unknown plate gives `false` or `null` after a full scan. An empty level gives an empty list or `null`. Removing the last car shifts nothing.

**Additional test:** the unknown plate and the unused level are asserted at the end of the code above.

