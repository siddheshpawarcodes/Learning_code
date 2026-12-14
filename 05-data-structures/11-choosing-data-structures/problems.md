# Choosing the Right Data Structure: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Graph Fundamentals](../10-graph-fundamentals/lesson.md) and everything before it. Read the [Choosing the Right Data Structure lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Turn a feature into a list of operations with rough frequencies, and name the structure that keeps the frequent operations cheap.
- Read a cost table, total the cost of an operation log, and say which of two structures is cheaper for a given mix.
- Add a counter to two implementations of one job and compare them by **counting** comparisons, slides and lookups instead of timing.
- Build small systems (inventory, tabs, playlist, leaderboard, autocomplete, schedulers, rate limiters, caches) around the structure that fits.
- Combine two structures, name the invariant that links them, and keep it true after every operation.
- Justify a choice in a short comment: what you chose, why, and what you gave up.

## The concept in brief

Every data structure is good at some operations and poor at others. **Choosing** means listing the operations a feature needs and how often each happens (the **operation mix**), then picking the structure whose cheap operations are the frequent ones. Hash tables (`Map`, `Set`) find by key; arrays read by position; stacks and queues serve the newest or the oldest item; sorted arrays keep neighbours and ranges together; heaps always know the smallest or largest; doubly linked lists change a spot you already hold.

When two needs conflict (find by key **and** evict the oldest), combine two structures and keep their **invariant** true: the statement that must hold between them, such as "the `Map` and the array contain the same ids". To compare two choices fairly, count operations with a counter. Counts are identical on every run, so they can be asserted in a test; a stopwatch cannot.

## Syntax and important rules

```text
new Map()  set / get / has / delete / size   O(1) average, remembers insertion order
new Set()  add / has / delete / size         O(1) average, membership and uniqueness
array[i], push, pop                          O(1)
includes, indexOf, a scanning loop           O(n)
shift, unshift, splice                       O(n) as an idea (items slide)
sort(compare)                                O(n log n)
stats.comparisons += 1                       the counter pattern: pass { comparisons: 0 } in, read it back
```

1. **Write the operations and their frequency first**, then choose.
2. **The most frequent operation drives the choice**; rare operations may be slow.
3. **Say what *n* is** in every cost claim.
4. **The simplest structure that is fast enough wins**, especially when *n* is small.
5. **A combined structure updates every part in one method**, so the invariant cannot break.
6. **A `Map` keeps insertion order; a plain object turns keys into strings** and lists integer-like keys first.
7. **A sorted array stays sorted only if every insert goes to the right place.**
8. **Count, do not time.** Add a counter where one item is examined.

## Worked examples

### Worked Example 1: A nickname book

**Restate the task.** A game checks "is this nickname taken?" thousands of times a day, adds a nickname when someone signs up, and prints an alphabetical list once a week. Build `NicknameBook` with `add(nickname)` (returns `false` if taken), `isTaken(nickname)` and `alphabetical()`.

**Inputs and outputs.** Strings in; booleans from `add` and `isTaken`; a new sorted array from `alphabetical()`.

**Solve it by hand first.** The operation mix is: `isTaken` very often, `add` often, the sorted list rarely. A sorted array would make every `add` shift items just to serve a weekly print. A `Set` answers "is it there?" in O(1) average, and sorting a copy once a week costs O(n log n), which is fine for a rare operation.

**Pseudocode.**

```text
add(name):   if the Set has name return false; otherwise add it and return true
isTaken(name): return whether the Set has name
alphabetical(): copy the Set into an array, sort the copy, return it
```

**Code, with its verified output.**

```js
// Choice: a Set of nicknames.
// Why: "is it taken?" and "add" happen constantly; the sorted list is needed once a week.
// Cost: O(1) average for add and isTaken; O(n log n) only when the list is printed.
// Gave up: a ready-made sorted order.
class NicknameBook {
  constructor() {
    this.nicknames = new Set();
  }

  add(nickname) {
    if (this.nicknames.has(nickname)) {
      return false;
    }
    this.nicknames.add(nickname);
    return true;
  }

  isTaken(nickname) {
    return this.nicknames.has(nickname);
  }

  alphabetical() {
    return [...this.nicknames].sort();
  }
}

const book = new NicknameBook();
console.log(book.add('zed'), book.add('amy'), book.add('zed'));
console.log(book.isTaken('amy'), book.isTaken('bob'));
console.log(book.alphabetical());
```

```output
true true false
true false
[ 'amy', 'zed' ]
```

**Test.** The first line shows a duplicate being refused, the second a hit and a miss, the third a sorted copy. **Cost.** O(1) average per `add` and `isTaken`; O(n log n) for `alphabetical`, where *n* is the number of nicknames.

### Worked Example 2: Largest value, scan or sorted end

**Restate the task.** Compare two ways to get the largest number: scan an unsorted array, or read the last slot of an already sorted array. Count the steps of each.

**Inputs and outputs.** An array of numbers and a `stats` object `{ steps: 0 }`; the function returns the largest and adds to `stats.steps`.

**Solve it by hand first.** For `[7, 3, 9, 1, 5]` a scan keeps a "largest so far" and compares it with the other 4 numbers: 4 steps. In `[1, 3, 5, 7, 9]` the largest is simply the last slot: 1 step. But the sorted array only exists if inserts keep it sorted, so it wins only when "largest" is asked far more often than numbers are added.

**Code, with its verified output.**

```js
function largestByScan(numbers, stats) {
  let largest = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    stats.steps += 1;
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  return largest;
}

function largestOfSorted(sortedNumbers, stats) {
  stats.steps += 1;
  return sortedNumbers[sortedNumbers.length - 1];
}

const scanStats = { steps: 0 };
const sortedStats = { steps: 0 };
console.log(largestByScan([7, 3, 9, 1, 5], scanStats), scanStats.steps);
console.log(largestOfSorted([1, 3, 5, 7, 9], sortedStats), sortedStats.steps);
```

```output
9 4
9 1
```

**Test.** Both functions find `9`; the counters show 4 steps against 1. **Cost.** The scan is O(n) for *n* numbers; the sorted read is O(1) but needs the order to be maintained.

## How to use this file

1. **Make a practice file** such as `practice.js` and start it with `const assert = require('node:assert/strict');`. Each problem's starter code includes every class it needs.
2. **Write the operations first.** For the system problems, list the operations and which one is most frequent. Then write your three-line comment (choice, why, gave up) above your code. The solutions show the comments; tests cannot check them, so be honest with yourself.
3. **Counters.** Where a problem says "count", it gives you a `stats` object or a `work` field. Add one for each item examined, each item slid, or each lookup, exactly as the problem says.
4. **Provided helper.** Problems 33, 34, 39, 44, 46, 47 and 49 give you a halving search for a sorted array (each under its own name, described in the problem). `lowerBound` below returns the first index whose value is at least the target, in about log₂ *n* comparisons. You will write it yourself in Phase 6 (binary search). Here you only use it.

   ```js
   function lowerBound(sortedValues, target, stats) {
     let low = 0;
     let high = sortedValues.length;
     while (low < high) {
       const middle = Math.floor((low + high) / 2);
       stats.comparisons += 1;
       if (sortedValues[middle] < target) {
         low = middle + 1;
       } else {
         high = middle;
       }
     }
     return low;
   }
   ```

5. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
6. **Test the edges yourself:** empty structure, one item, the first and last item, a missing key, a full cache.
7. **Compare with the solution** only after your version passes. Every solution is a complete program that runs on its own and shows a dry run and the cost.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic, 31-40 Intermediate, 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Name the Right Structure | Beginner | mapping a need to a structure with a lookup table |
| 2 | Read the Cost Table | Beginner | nested lookups with a safe "unsupported" answer |
| 3 | Count Scan Comparisons | Beginner | counting comparisons of a front-to-back scan |
| 4 | Array Scan Versus Map Lookup | Beginner | comparing two choices by counts |
| 5 | Score a Workload | Beginner | total cost of an operation log |
| 6 | Pick the Cheaper Structure | Beginner | comparing candidates over one workload |
| 7 | Object or Map for Keys | Beginner | key order and key collisions |
| 8 | Look Up Both Ways | Beginner | two maps for two lookup directions |
| 9 | Browser Tabs by Position | Beginner | an array-backed class with bounds |
| 10 | Unique Visitors: Count the Checks | Beginner | Set versus array membership, counted |
| 11 | Read-Heavy or Write-Heavy | Beginner | classifying an operation mix |
| 12 | Leaderboard Rank by Counting | Beginner | rank without sorting |
| 13 | Matrix or List by Cell Count | Beginner | choosing a graph representation by size |
| 14 | Stop Early in Sorted Data | Beginner | what sortedness saves on a failed search |
| 15 | Bag That Counts Duplicates | Beginner | a Map of counts and a derived total |
| 16 | Drop the Repeats and Report Where | Beginner | a Set plus an array doing two jobs |
| 17 | Where Does a Late Event Go | Beginner | scanning from the end of nearly sorted data |
| 18 | Fix the Drifting Counter | Beginner | one source of truth instead of two copies |
| 19 | Seats on a Sparse Grid | Beginner | a Map with composite keys for sparse data |
| 20 | Same Commands, Three Containers | Beginner | stack, queue and smallest-first compared |
| 21 | Needs Profile to Structure | Basic | a decision procedure with combinations |
| 22 | Collect the Prefix Block | Basic | autocomplete on a sorted array, counted |
| 23 | Recently Played Songs With Move to End | Basic | a small array used as a recency list |
| 24 | Tabs Without Duplicates | Basic | array and Set kept in sync |
| 25 | Per-User Cooldown Gate | Basic | one number per user in a Map |
| 26 | Insert Into a Leaderboard | Basic | a sorted array with stable ties |
| 27 | Priority Scheduler by Scanning | Basic | unsorted array, scan on take, counted |
| 28 | Fix the Quadratic Join | Basic | replacing nested scans with a Map index |
| 29 | Deduplicating Job Queue | Basic | a queue and a Set together |
| 30 | History With a Cursor and Jump | Basic | array plus cursor for undo, redo and jump |
| 31 | Scheduler With Sorted Insert | Intermediate | sorted insert, take from the end, counted |
| 32 | Scheduler Showdown | Intermediate | comparing two designs on one operation log |
| 33 | Autocomplete With a Halving Helper | Intermediate | prefix block found by halving, then read |
| 34 | Count Words With a Prefix in Two Lookups | Intermediate | the block end from the next prefix |
| 35 | Identify the Mystery Container | Intermediate | telling stack, queue and priority apart by probing |
| 36 | FIFO Versus LRU Hit Counts | Intermediate | two eviction policies on one trace |
| 37 | Cache With a Byte Budget | Intermediate | eviction loop with a running total |
| 38 | Token Bucket Rate Limiter | Intermediate | per-user state with integer refill |
| 39 | Count Prices in a Range | Intermediate | two bounds on a sorted array, a Map cannot do this |
| 40 | Reorder Buffer for Out-of-Order Events | Intermediate | a Map holding events until their turn |
| 41 | LFU Cache From Frequency Buckets | Medium | a Map of Sets and a tracked minimum |
| 42 | Set With Position Access | Medium | Map from value to index plus an array |
| 43 | Sliding-Window Rate Limiter Per User | Medium | a Map of queues with expiry |
| 44 | Autocomplete That Learns | Medium | counts in a Map, words in a sorted array |
| 45 | Tabs With Most-Recent Switching | Medium | position order and recency order together |
| 46 | Leaderboard With Updates and Rank Queries | Medium | a Map plus a sorted array |
| 47 | Moving Median With a Queue and a Sorted Window | Medium | arrival order and rank order together |
| 48 | Rank Structures for a Growing Workload | Medium | cost functions of the current size |
| 49 | Inventory With Prefix Search | Medium | key lookup and sorted names together |
| 50 | Kanban Board With Constant-Time Moves | Medium | a Map of Sets and a Map from task to column |

## Problems

### Problem 01: Name the Right Structure

- **Difficulty:** Beginner
- **Concepts:** a `Map` as a lookup table, matching an operation to a structure
- **Problem description:** Every feature has one operation that matters most. Given a keyword naming that operation, return the structure that serves it best: `'lookup-by-key'` gives `'hash table'`, `'newest-first'` gives `'stack'`, `'oldest-first'` gives `'queue'`, `'smallest-first'` gives `'heap'`, `'by-position'` gives `'array'`, `'sorted-range'` gives `'sorted array'` and `'relationships'` gives `'graph'`. Any other text gives `'unknown'`.
- **Input:** `need`: a string.
- **Output:** The structure name, or `'unknown'`.
- **Constraints:** `need` can be any string, including `''` and `'toString'`; those must give `'unknown'`.
- **Example:**

  ```text
  Input:  structureForNeed('oldest-first')
  Output: queue
  Input:  structureForNeed('teleport')
  Output: unknown
  ```

- **Explanation:** "Oldest first" is a waiting line, so a queue. `'teleport'` is not one of the seven needs.
- **Hints:**
  - **Hint 1:** The task is seven pairs of text. Which structure maps one piece of text to another?
  - **Hint 2:** A plain object also "knows" inherited names such as `toString`. A `Map` knows only what you put in, so ask it `has` before `get`.
  - **Hint 3:** Build the table from the seven pairs. If the table has the need, return its value; otherwise return `'unknown'`.
- **Starter code:**

  ```js
  function structureForNeed(need) {
    // TODO: look the need up in a table of seven pairs; return 'unknown' for anything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Read the Cost Table

- **Difficulty:** Beginner
- **Concepts:** nested objects, `Object.hasOwn`, a safe default
- **Problem description:** A comparison table is data: each structure has a row, and each row maps an operation name to a cost such as `'O(1)'`. Look up one cost. If the structure is missing, or the structure does not offer that operation, return `'unsupported'` instead of crashing.
- **Input:** `table`: an object of objects (structure name, then operation name, then cost text); `structureName` and `operationName`: strings.
- **Output:** The cost text, or `'unsupported'`.
- **Constraints:** Names can be any text, including `'constructor'`; inherited object properties must not count as entries.
- **Example:**

  ```text
  table = { 'dynamic array': { 'add at the front': 'O(n)' }, queue: { 'remove the first item': 'O(1)' } }
  Input:  costOf(table, 'dynamic array', 'add at the front')
  Output: O(n)
  Input:  costOf(table, 'queue', 'add at the front')
  Output: unsupported
  Input:  costOf(table, 'heap', 'peek')
  Output: unsupported
  ```

- **Explanation:** The first call finds both entries. The second finds the row but not the operation. The third has no `heap` row at all.
- **Hints:**
  - **Hint 1:** There are two lookups, one inside the other. Either can miss.
  - **Hint 2:** `Object.hasOwn(object, key)` is `true` only for entries the object itself holds.
  - **Hint 3:** If the table has no own entry for the structure, answer `'unsupported'`. Take that row; if the row has no own entry for the operation, answer `'unsupported'`; otherwise return the cost.
- **Starter code:**

  ```js
  function costOf(table, structureName, operationName) {
    // TODO: return the cost text, or 'unsupported' when either name is missing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count Scan Comparisons

- **Difficulty:** Beginner
- **Concepts:** counting operations, scanning, early exit
- **Problem description:** To compare data structures fairly we count steps instead of timing them. A front-to-back scan compares each item with the target using `===` until it finds the target or runs out of items. Return how many comparisons the scan makes.
- **Input:** `items`: an array; `target`: the value being searched for.
- **Output:** The number of `===` comparisons made.
- **Constraints:** `0 <= items.length <= 100000`. Stop at the first match.
- **Example:**

  ```text
  Input:  countScanComparisons([4, 8, 6, 9], 6)
  Output: 3
  Input:  countScanComparisons([4, 8, 6, 9], 5)
  Output: 4
  Input:  countScanComparisons([], 1)
  Output: 0
  ```

- **Explanation:** The `6` sits at index 2, so three items are compared. A missing target is compared with all four items. An empty array needs no comparisons.
- **Hints:**
  - **Hint 1:** A match at index `i` costs `i + 1` comparisons. A miss costs the array length.
  - **Hint 2:** Keep a counter. Add one each time you compare an item with the target, then stop if it matched.
  - **Hint 3:** `count = 0; for each item: count = count + 1; if item equals target return count; end; return count`.
- **Starter code:**

  ```js
  function countScanComparisons(items, target) {
    // TODO: return how many comparisons a front-to-back scan makes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Array Scan Versus Map Lookup

- **Difficulty:** Beginner
- **Concepts:** comparing two choices by counts, `Set` lookups
- **Problem description:** A shop answers many "is this id in stock?" queries. Compare two ways to answer them. **Array way:** scan `ids` from the front for every query, counting one comparison per item examined, stopping at a match. **Set way:** build a `Set` from `ids` once (building is not counted), then do one `has` per query, counting one lookup per query. Return both totals and how many queries were found.
- **Input:** `ids`: an array of distinct ids; `queries`: an array of ids to look up, one after another.
- **Output:** An object `{ arrayComparisons, mapLookups, found }`.
- **Constraints:** Ids are strings or numbers. Both arrays may be empty.
- **Example:**

  ```text
  Input:  compareLookupCosts(['a', 'b', 'c', 'd'], ['d', 'a', 'z'])
  Output: { arrayComparisons: 9, mapLookups: 3, found: 2 }
  Input:  compareLookupCosts([], ['x'])
  Output: { arrayComparisons: 0, mapLookups: 1, found: 0 }
  ```

- **Explanation:** `'d'` needs 4 comparisons, `'a'` needs 1, and the missing `'z'` needs 4, so 9 in total. The Set answers each of the 3 queries with one lookup. Two queries were found.
- **Hints:**
  - **Hint 1:** The Set side is easy to count: one lookup per query.
  - **Hint 2:** The array side repeats the scan of Problem 03 once per query, adding to one running total.
  - **Hint 3:** Build the Set; for each query add one to `mapLookups`, and if the Set has it add one to `found`; then scan `ids`, adding one to `arrayComparisons` per item examined and stopping at a match.
- **Starter code:**

  ```js
  function compareLookupCosts(ids, queries) {
    // TODO: count the array scan comparisons and the Set lookups for all queries
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Score a Workload

- **Difficulty:** Beginner
- **Concepts:** operation mix, accumulator, object lookup
- **Problem description:** A structure's cost depends on what the program does with it. Given the steps one call of each operation costs, and a log listing every call a program made, return the total steps. This is the arithmetic behind every "which structure?" decision.
- **Input:** `stepCosts`: an object mapping an operation name to its steps per call; `operationLog`: an array of operation names.
- **Output:** The total number of steps.
- **Constraints:** Every name in the log exists in `stepCosts`. The log may be empty.
- **Example:**

  ```text
  Input:  workloadTotal({ add: 1, find: 500 }, ['add', 'find', 'add'])
  Output: 502
  Input:  workloadTotal({ add: 1, find: 500 }, [])
  Output: 0
  ```

- **Explanation:** `1 + 500 + 1 = 502`. An empty log costs nothing.
- **Hints:**
  - **Hint 1:** Start a total at `0`.
  - **Hint 2:** For each name in the log, look up its cost and add it.
  - **Hint 3:** `total = 0; for each name in operationLog: total = total + stepCosts[name]; return total`.
- **Starter code:**

  ```js
  function workloadTotal(stepCosts, operationLog) {
    // TODO: add up the cost of every logged operation
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Pick the Cheaper Structure

- **Difficulty:** Beginner
- **Concepts:** comparing candidates, a running minimum, ties
- **Problem description:** Several structures could do the same job, each with its own step costs. Total the cost of one operation log for every candidate and return the name of the cheapest. If two candidates tie, return the one listed first. The helper from Problem 05 is provided in the starter code under the name `totalStepsFor`.
- **Input:** `candidates`: an object mapping a structure name to its `stepCosts` object; `operationLog`: an array of operation names.
- **Output:** The name of the cheapest candidate.
- **Constraints:** At least one candidate. Every operation in the log exists in every candidate's costs.
- **Example:**

  ```text
  candidates = { 'unsorted array': { add: 1, find: 500 }, 'hash table': { add: 3, find: 3 } }
  Input:  cheaperStructure(candidates, ['add', 'add', 'add', 'find'])
  Output: hash table
  Input:  cheaperStructure(candidates, ['add', 'add', 'add'])
  Output: unsorted array
  ```

- **Explanation:** With one `find` the array pays 3 + 500 = 503 against 9 + 3 = 12 for the hash table. With only adds the array pays 3 against 9. **The best structure changed because the log changed.**
- **Hints:**
  - **Hint 1:** Compute one total per candidate, then keep the smallest.
  - **Hint 2:** Start the best total at `Infinity` and replace it only when a total is strictly smaller, so the first of two equal totals stays.
  - **Hint 3:** `bestName = null; bestTotal = Infinity; for each name in the candidates: total = totalStepsFor(costs of name, log); if total < bestTotal then remember name and total; return bestName`.
- **Starter code:**

  ```js
  function totalStepsFor(stepCosts, operationLog) {
    let total = 0;
    for (const operationName of operationLog) {
      total += stepCosts[operationName];
    }
    return total;
  }

  function cheaperStructure(candidates, operationLog) {
    // TODO: return the name of the candidate with the smallest total (first one wins a tie)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Object or Map for Keys

- **Difficulty:** Beginner
- **Concepts:** key order, keys turned into strings, `Map` versus object
- **Problem description:** Both a plain object and a `Map` can store `key -> value`. They differ in two ways that decide which to use. A plain object turns every key into a **string**, so `2` and `'2'` become the same key, and it lists integer-like keys first in ascending order. A `Map` keeps keys exactly as given and lists them in insertion order. Put every key of `keys` into both (value `true`) and report what each one holds. **Predict the result on paper before you run your code.**
- **Input:** `keys`: an array of strings and numbers.
- **Output:** `{ objectOrder, mapOrder, objectCount, mapCount }`: the keys each structure lists (`Object.keys(...)` for the object, the Map's keys as stored) and how many distinct keys each holds.
- **Constraints:** `0 <= keys.length <= 1000`.
- **Example:**

  ```text
  Input:  objectVersusMap(['b', 10, 'a', 2, '2'])
  Output: { objectOrder: ['2', '10', 'b', 'a'], mapOrder: ['b', 10, 'a', 2, '2'], objectCount: 4, mapCount: 5 }
  Input:  objectVersusMap([])
  Output: { objectOrder: [], mapOrder: [], objectCount: 0, mapCount: 0 }
  ```

- **Explanation:** In the object, `2` and `'2'` collide, and `'2'` and `'10'` are listed first (ascending as numbers). The Map keeps all five keys in the order given.
- **Hints:**
  - **Hint 1:** Create `{}` and `new Map()` and set every key in both.
  - **Hint 2:** `Object.keys(object)` gives an array of strings; `[...map.keys()]` gives the Map's keys.
  - **Hint 3:** `for each key: plain[key] = true; map.set(key, true)`. Then return the two key lists and `Object.keys(plain).length` and `map.size`.
- **Starter code:**

  ```js
  function objectVersusMap(keys) {
    // TODO: fill a plain object and a Map with the keys and report what each one holds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Look Up Both Ways

- **Difficulty:** Beginner
- **Concepts:** two `Map`s for two lookup directions, keeping them in step
- **Problem description:** A shop finds products by SKU at the till (`'A1'`) and by name in the stock room (`'bolt'`). A `Map` finds a value only by its **key**, so each direction needs its own `Map`: one from SKU to name and one from name to SKU. Build `ProductIndex`, and write the three-line justification comment first (choice, why, what you gave up). `add(sku, name)` returns `false` and changes nothing if the SKU **or** the name is already used; otherwise it stores both directions and returns `true`. `nameOf(sku)` and `skuOf(name)` return the answer, or `undefined`. `remove(sku)` removes the product from **both** maps and returns `true`, or `false` for an unknown SKU. `count()` returns the number of products.
- **Input:** SKUs and names are strings.
- **Output:** As described for each method.
- **Constraints:** After every call the two maps hold the same number of entries.
- **Example:**

  ```text
  index.add('A1', 'bolt'); index.add('B2', 'nut');
  Input:  index.skuOf('nut')
  Output: B2
  Input:  index.add('C3', 'bolt')
  Output: false      (the name is taken)
  Input:  index.remove('A1'); index.skuOf('bolt')
  Output: undefined
  ```

- **Explanation:** Each product is stored twice, once per direction, so both questions are one lookup. Removing a product must delete **both** entries, or `skuOf('bolt')` would still answer.
- **Hints:**
  - **Hint 1:** Which question does each `Map` answer: "what is this SKU's name?" and "what is this name's SKU?"
  - **Hint 2:** `add` must check **both** maps before changing either.
  - **Hint 3:** `remove`: look up the name with the SKU, then delete the SKU from the first map and that name from the second.
- **Starter code:**

  ```js
  class ProductIndex {
    constructor() {
      this.nameBySku = new Map();
      this.skuByName = new Map();
    }

    add(sku, name) {
      // TODO
    }

    nameOf(sku) {
      // TODO
    }

    skuOf(name) {
      // TODO
    }

    remove(sku) {
      // TODO
    }

    count() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Browser Tabs by Position

- **Difficulty:** Beginner
- **Concepts:** an array-backed class, position access, bounds checking
- **Problem description:** A tab strip is used by position: "open a tab", "show tab 3", "close tab 2". Build `TabStrip` on an array, with a justification comment. `open(title)` adds a tab at the end and returns its index. `titleAt(index)` returns that tab's title, or `undefined` if there is no such tab. `close(index)` removes the tab and returns its title (later tabs move one place left), or returns `undefined` if there is no such tab. `count()` returns how many tabs are open.
- **Input:** `title`: a string; `index`: any number, possibly out of range or negative.
- **Output:** As described for each method.
- **Constraints:** Only whole-number indexes from `0` to `count() - 1` are valid.
- **Example:**

  ```text
  tabs.open('news'); tabs.open('mail'); tabs.open('maps');
  Input:  tabs.close(1)
  Output: mail
  Input:  tabs.titleAt(1)
  Output: maps
  Input:  tabs.titleAt(5)
  Output: undefined
  ```

- **Explanation:** Closing tab 1 removes `'mail'`, and `'maps'` slides into position 1.
- **Hints:**
  - **Hint 1:** Position access is what arrays are best at.
  - **Hint 2:** Write one small check for "is this a valid index?" and use it in both `titleAt` and `close`.
  - **Hint 3:** Valid means `Number.isInteger(index)` and `index >= 0` and `index < count`. `close` can use `splice(index, 1)`, which returns the removed items as an array.
- **Starter code:**

  ```js
  class TabStrip {
    constructor() {
      this.titles = [];
    }

    open(title) {
      // TODO: add at the end and return the new index
    }

    titleAt(index) {
      // TODO
    }

    close(index) {
      // TODO
    }

    count() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Unique Visitors: Count the Checks

- **Difficulty:** Beginner
- **Concepts:** `Set` versus array membership, counting checks
- **Problem description:** A site counts unique visitors. For every visitor id it must ask "have I seen this id before?". Count the work of two ways. **Array way:** keep a `seen` array and compare the id with its items one by one (one check per item compared, stopping at a match), adding the id if it was not found. **Set way:** one `has` check per visitor id, counted as one check. Return the unique count and both check totals.
- **Input:** `visitorIds`: an array of strings.
- **Output:** `{ unique, arrayChecks, setChecks }`.
- **Constraints:** `0 <= visitorIds.length <= 1000`.
- **Example:**

  ```text
  Input:  countUniqueVisitors(['a', 'b', 'a', 'c', 'b'])
  Output: { unique: 3, arrayChecks: 6, setChecks: 5 }
  Input:  countUniqueVisitors([])
  Output: { unique: 0, arrayChecks: 0, setChecks: 0 }
  ```

- **Explanation:** The array checks are 0 for `a` (nothing seen yet), 1 for `b`, 1 for the second `a`, 2 for `c` and 2 for the second `b`, so 6. The Set makes one check for each of the 5 ids.
- **Hints:**
  - **Hint 1:** Two structures, two counters, and both advance on every id.
  - **Hint 2:** For the array side, loop over `seen`, adding one per item compared, and stop at a match.
  - **Hint 3:** `for each id: setChecks += 1; add id to a Set; scan seen counting one check per item, remember if found; if not found push id onto seen`. The unique count is the length of `seen`.
- **Starter code:**

  ```js
  function countUniqueVisitors(visitorIds) {
    // TODO: return { unique, arrayChecks, setChecks }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Read-Heavy or Write-Heavy

- **Difficulty:** Beginner
- **Concepts:** operation mix, classifying a workload, integer arithmetic
- **Problem description:** The first question about any workload is "mostly reading or mostly writing?". Reads are the operations `'get'`, `'has'`, `'find'` and `'list'`; every other name (`'add'`, `'remove'`, `'update'`, and so on) is a write. Return `'read-heavy'` if at least 70% of the operations are reads, `'write-heavy'` if at least 70% are writes, and `'balanced'` otherwise. An empty log is `'balanced'`.
- **Input:** `operationLog`: an array of operation names (strings).
- **Output:** One of `'read-heavy'`, `'write-heavy'`, `'balanced'`.
- **Constraints:** Compare with whole-number arithmetic (reads * 10 against total * 7), not with decimals, so that exactly 70% counts.
- **Example:**

  ```text
  Input:  classifyWorkload(['get', 'get', 'get', 'find', 'add'])
  Output: read-heavy
  Input:  classifyWorkload(['add', 'remove', 'add', 'get'])
  Output: write-heavy
  Input:  classifyWorkload(['get', 'add'])
  Output: balanced
  ```

- **Explanation:** 4 of 5 operations are reads (80%). In the second log 3 of 4 are writes (75%). In the third, each kind is 50%.
- **Hints:**
  - **Hint 1:** Count the reads; the writes are everything else.
  - **Hint 2:** A `Set` of the four read names answers "is this a read?" quickly and clearly.
  - **Hint 3:** `reads = number of names in the read set; total = log length; if total is 0 return balanced; if reads * 10 >= total * 7 return read-heavy; if (total - reads) * 10 >= total * 7 return write-heavy; else balanced`.
- **Starter code:**

  ```js
  function classifyWorkload(operationLog) {
    // TODO: count the reads and decide read-heavy, write-heavy or balanced
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Leaderboard Rank by Counting

- **Difficulty:** Beginner
- **Concepts:** rank, one pass, no sorting needed
- **Problem description:** A player's **rank** is 1 plus the number of scores strictly higher than theirs, so tied players share the best rank. The scores arrive unsorted and you have no sorted copy. Count the higher scores in one pass. This "scan per question" approach is the baseline that later problems try to beat.
- **Input:** `scores`: an array of numbers (unsorted, may repeat); `playerScore`: a number (it may or may not appear in `scores`).
- **Output:** The rank, a whole number from `1` up.
- **Constraints:** `0 <= scores.length <= 100000`. Do not sort.
- **Example:**

  ```text
  Input:  rankOf([50, 80, 80, 20], 80)
  Output: 1
  Input:  rankOf([50, 80, 80, 20], 50)
  Output: 3
  Input:  rankOf([], 10)
  Output: 1
  ```

- **Explanation:** Nobody beats 80, so the two 80s share rank 1. Two scores beat 50, so its rank is 3. With no scores at all, nobody is ahead.
- **Hints:**
  - **Hint 1:** Ties do not push a player down: only strictly higher scores count.
  - **Hint 2:** Keep a counter of higher scores and compare each score with `playerScore`.
  - **Hint 3:** `higher = 0; for each score: if score > playerScore then higher = higher + 1; return higher + 1`.
- **Starter code:**

  ```js
  function rankOf(scores, playerScore) {
    // TODO: return 1 plus the number of scores strictly greater than playerScore
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Matrix or List by Cell Count

- **Difficulty:** Beginner
- **Concepts:** adjacency list versus adjacency matrix, comparing memory
- **Problem description:** A graph can be stored as an adjacency **matrix** (a `V` by `V` grid, so `V * V` cells) or an adjacency **list** (one list per vertex, so `V` lists plus one entry per edge direction). A directed edge adds 1 entry; an undirected edge adds 2 (one in each endpoint's list). Return whichever uses fewer cells, and `'list'` on a tie.
- **Input:** `vertexCount`, `edgeCount`: whole numbers; `isDirected`: a boolean.
- **Output:** `'matrix'` or `'list'`.
- **Constraints:** `1 <= vertexCount <= 1000`; `0 <= edgeCount` and the edges fit in a simple graph that may include self-loops.
- **Example:**

  ```text
  Input:  cheaperGraphStorage(5, 4, false)
  Output: list      (matrix 25 cells, list 5 + 8 = 13)
  Input:  cheaperGraphStorage(3, 9, true)
  Output: matrix    (matrix 9 cells, list 3 + 9 = 12)
  ```

- **Explanation:** A sparse graph (4 edges among 5 vertices) wastes most of the grid. A directed graph with every possible edge fills the grid, so the grid is smaller than the lists.
- **Hints:**
  - **Hint 1:** Compute the two cell counts separately.
  - **Hint 2:** Entries in the list side: `vertexCount` plus `edgeCount` if directed, or `2 * edgeCount` if not.
  - **Hint 3:** `matrixCells = V * V; listCells = V + (directed ? E : 2 * E); if matrixCells < listCells return matrix; else return list`.
- **Starter code:**

  ```js
  function cheaperGraphStorage(vertexCount, edgeCount, isDirected) {
    // TODO: compare the matrix cells with the list cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Stop Early in Sorted Data

- **Difficulty:** Beginner
- **Concepts:** what sortedness saves, early exit on a miss
- **Problem description:** In an unsorted array a failed search must look at every item. In a **sorted** (ascending) array a scan can stop as soon as it meets a number larger than the target, because everything after it is at least as large. Scan from the front, count each number you look at, and return whether the target was found and how many numbers you looked at.
- **Input:** `sortedNumbers`: an array in ascending order (may repeat); `target`: a number.
- **Output:** `{ found, looked }`.
- **Constraints:** The array is already sorted. Stop at the first equal number or the first larger number.
- **Example:**

  ```text
  Input:  scanSortedForValue([2, 4, 6, 8], 5)
  Output: { found: false, looked: 3 }
  Input:  scanSortedForValue([2, 4, 6, 8], 8)
  Output: { found: true, looked: 4 }
  Input:  scanSortedForValue([], 3)
  Output: { found: false, looked: 0 }
  ```

- **Explanation:** For `5` we look at `2`, `4` and `6`; `6` is larger than `5`, so `5` cannot appear later. An unsorted scan would have looked at all four.
- **Hints:**
  - **Hint 1:** There are three outcomes for each number: equal, smaller or larger.
  - **Hint 2:** Count the number you look at before deciding what to do with it.
  - **Hint 3:** `for each number: looked = looked + 1; if number equals target return found; if number is greater than target return not found; after the loop return not found`.
- **Starter code:**

  ```js
  function scanSortedForValue(sortedNumbers, target) {
    // TODO: scan from the front, stopping at a match or at the first larger number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Bag That Counts Duplicates

- **Difficulty:** Beginner
- **Concepts:** a `Map` of counts, deleting entries that reach zero, a derived total
- **Problem description:** A shopping bag can hold several copies of the same item. A `Set` cannot store copies, and an array would count one item by scanning every slot, so use a `Map` from item to **how many copies**. Build `Bag`. `add(item)` puts one more copy in. `remove(item)` takes one copy out and returns `true`, or returns `false` if the bag has none; when the last copy goes, the item must disappear from the `Map`. `count(item)` returns the number of copies (`0` for an unknown item). `size()` returns the total number of copies. `distinct()` returns the number of different items.
- **Input:** Items are strings.
- **Output:** As described for each method.
- **Constraints:** Never store an item with a count of `0`. Do not keep a separate total: `size()` can add up the counts when it is called.
- **Example:**

  ```text
  bag.add('apple'); bag.add('apple'); bag.add('pear');
  Input:  bag.count('apple'), bag.size(), bag.distinct()
  Output: 2, 3, 2
  Input:  bag.remove('pear'); bag.distinct()
  Output: true, then 1
  Input:  bag.remove('kiwi')
  Output: false
  ```

- **Explanation:** There are 3 copies of 2 different items. Removing the only pear deletes the pear entry, so `distinct()` drops to 1. `'kiwi'` was never added.
- **Hints:**
  - **Hint 1:** The key is the item. What is the value?
  - **Hint 2:** A missing item has `0` copies, so `count` can answer both cases.
  - **Hint 3:** `add`: set the item to `count(item) + 1`. `remove`: if `count` is 0 return false; if it is 1 delete the entry; otherwise set it to one less. `size`: add up the Map's values.
- **Starter code:**

  ```js
  class Bag {
    constructor() {
      this.counts = new Map();
    }

    add(item) {
      // TODO
    }

    remove(item) {
      // TODO
    }

    count(item) {
      // TODO
    }

    size() {
      // TODO
    }

    distinct() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Drop the Repeats and Report Where

- **Difficulty:** Beginner
- **Concepts:** a `Set` for membership plus arrays for order and positions
- **Problem description:** A data-cleaning step must keep only the **first** occurrence of each item, in the original order, and also report the positions of the items it dropped (so a person can inspect them). A `Set` alone would drop the repeats but could not tell you *where* they were. Use a `Set` to remember what has been seen and arrays to record the results.
- **Input:** `items`: an array of strings or numbers.
- **Output:** `{ kept, droppedIndexes }`: the first occurrences in their original order, and the indexes (in `items`) of every dropped repeat, ascending.
- **Constraints:** `0 <= items.length <= 10000`. Falsy values such as `0` and `''` are ordinary items.
- **Example:**

  ```text
  Input:  dropRepeats([3, 1, 3, 2, 1])
  Output: { kept: [3, 1, 2], droppedIndexes: [2, 4] }
  Input:  dropRepeats([])
  Output: { kept: [], droppedIndexes: [] }
  ```

- **Explanation:** The `3` at index 2 and the `1` at index 4 were seen earlier, so they are dropped and their indexes are reported. The kept items stay in arrival order.
- **Hints:**
  - **Hint 1:** You need to know the index of each item as you visit it.
  - **Hint 2:** For each item ask the Set "seen before?": a yes means record the index, a no means keep the item and remember it.
  - **Hint 3:** `for index from 0 to length - 1: item = items[index]; if seen has item then push index onto droppedIndexes; else add item to seen and push item onto kept`.
- **Starter code:**

  ```js
  function dropRepeats(items) {
    // TODO: return { kept, droppedIndexes }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Where Does a Late Event Go

- **Difficulty:** Beginner
- **Concepts:** event ordering, scanning from the right end of nearly sorted data, counting
- **Problem description:** Events arrive almost in time order: most are the newest, a few are a little late. A timeline array is kept sorted by time. To insert a new event, scan from the **end**: step left past every existing event that is **later** than the new one, and stop at the first event whose time is **less than or equal** to it (so an event with the same time goes after the existing ones). Return the index where the new event belongs and how many existing events you looked at. Looking from the end suits this data: a typical event looks at one or two entries, while scanning from the front would look at almost all of them.
- **Input:** `times`: an array of event times in ascending order (may repeat); `newTime`: a number.
- **Output:** `{ index, looked }`: the insertion index (`0` to `times.length`) and the number of existing events examined.
- **Constraints:** Do not change `times`. Count an event when you compare it with `newTime`.
- **Example:**

  ```text
  Input:  insertionSpot([1, 3, 5, 8], 9)
  Output: { index: 4, looked: 1 }
  Input:  insertionSpot([1, 3, 5, 8], 6)
  Output: { index: 3, looked: 2 }
  Input:  insertionSpot([1, 3, 5, 8], 0)
  Output: { index: 0, looked: 4 }
  ```

- **Explanation:** For `9` the last event (8) is not later, so one look is enough. For `6` we look at 8 (later, step left) and then at 5 (stop): index 3. For `0` every event is later, so all four are examined and the event goes first.
- **Hints:**
  - **Hint 1:** Start with the index just past the last event.
  - **Hint 2:** Look at the event just before the index; if it is `<= newTime` stop, otherwise move the index left.
  - **Hint 3:** `index = length; looked = 0; while index > 0: looked = looked + 1; if times[index - 1] <= newTime stop; else index = index - 1; return index and looked`.
- **Starter code:**

  ```js
  function insertionSpot(times, newTime) {
    // TODO: scan from the end and return { index, looked }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Fix the Drifting Counter

- **Difficulty:** Beginner
- **Concepts:** one source of truth, derived data, a `Set`'s own `size`
- **Problem description:** `TagSet` keeps its tags in a `Set` **and** a separate counter, `storedCount`. The counter drifts: adding a tag that already exists still increments it, and removing a tag that is not there still decrements it. The Set already knows how many tags it holds. Fix the class so that `count()` can never disagree with the Set.
- **Input:** Calls to `add(tag)`, `remove(tag)` and `count()`; tags are strings.
- **Output:** `count()` returns the number of distinct tags currently stored.
- **Constraints:** Do not add a second counter. Delete the stored one.
- **Example:**

  ```text
  Input:  tags.add('a'); tags.add('a'); tags.count()
  Output: 1      (the buggy version says 2)
  Input:  (a new empty TagSet) tags.remove('zzz'); tags.count()
  Output: 0      (the buggy version says -1)
  ```

- **Explanation:** A fact kept in two places can differ. A Set's `size` is always correct, so ask the Set instead of keeping a copy.
- **Hints:**
  - **Hint 1:** Where is the real answer to "how many tags?" stored?
  - **Hint 2:** Delete `storedCount` from the constructor, `add` and `remove`.
  - **Hint 3:** `count()` returns the size of the Set. `add` and `remove` only change the Set.
- **Starter code:**

  ```js
  class TagSet {
    constructor() {
      this.tags = new Set();
      this.storedCount = 0; // BUG: a second copy of what the Set already knows
    }

    add(tag) {
      this.tags.add(tag);
      this.storedCount += 1;
    }

    remove(tag) {
      this.tags.delete(tag);
      this.storedCount -= 1;
    }

    count() {
      // TODO: fix this class so count() always agrees with the Set
      return this.storedCount;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Seats on a Sparse Grid

- **Difficulty:** Beginner
- **Concepts:** a `Map` with composite keys for sparse data, bounds checks
- **Problem description:** A stadium has `rows` by `cols` seats, perhaps a million of them, and only a few are reserved at any time. A 2D array would allocate a million cells to hold a handful of names. Store **only the reserved seats** in a `Map` whose key joins the row and column into one string, such as `'3,7'`. Build `SeatChart(rows, cols)`. `reserve(row, col, name)` returns `true` if the seat was free and is now reserved, and `false` if the position is outside the hall or already taken. `nameAt(row, col)` returns the name or `undefined`. `release(row, col)` frees a seat and returns `true`, or `false` if it was not reserved. `reservedCount()` returns the number of reserved seats. Write the justification comment, including why the key needs a separator.
- **Input:** `row`, `col`: numbers (they may be out of range or fractions); `name`: a string.
- **Output:** As described for each method.
- **Constraints:** Valid positions are whole numbers with `0 <= row < rows` and `0 <= col < cols`.
- **Example:**

  ```text
  chart = new SeatChart(1000, 1000)
  Input:  chart.reserve(3, 7, 'ann'), chart.reserve(3, 7, 'bob'), chart.reserve(1000, 0, 'x')
  Output: true, false, false
  Input:  chart.nameAt(3, 7), chart.release(3, 7), chart.reservedCount()
  Output: ann, true, 0
  ```

- **Explanation:** The second reservation of seat `3,7` is refused, and row 1000 does not exist (rows run from 0 to 999). Only one `Map` entry ever existed, not a million cells.
- **Hints:**
  - **Hint 1:** Write one small method that turns `(row, col)` into a key, and use it everywhere.
  - **Hint 2:** Without a separator, row 1 column 23 and row 12 column 3 would both become `'123'`.
  - **Hint 3:** The key is `row + ',' + col`. Check the position is valid before touching the Map in every method.
- **Starter code:**

  ```js
  class SeatChart {
    constructor(rows, cols) {
      this.rows = rows;
      this.cols = cols;
      this.reserved = new Map();
    }

    isValid(row, col) {
      // TODO: whole numbers inside the hall
    }

    keyFor(row, col) {
      // TODO: one string for each seat
    }

    reserve(row, col, name) {
      // TODO
    }

    nameAt(row, col) {
      // TODO
    }

    release(row, col) {
      // TODO
    }

    reservedCount() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Same Commands, Three Containers

- **Difficulty:** Beginner
- **Concepts:** stack, queue and smallest-first compared on the same input
- **Problem description:** Run one list of commands against three containers and compare what each hands back. `'add N'` puts the number `N` in all three. `'remove'` takes one number out of each: the **stack** returns the newest, the **queue** the oldest, and the **smallest-first** container the smallest. Return the numbers each container removed, in the order removed.
- **Input:** `commands`: an array of strings, each `'add N'` (for a whole number `N`) or `'remove'`.
- **Output:** `{ stack, queue, minFirst }`: three arrays of removed numbers.
- **Constraints:** A `'remove'` never happens on an empty container. Use plain arrays.
- **Example:**

  ```text
  Input:  replayThreeWays(['add 5', 'remove', 'add 4', 'add 6', 'remove'])
  Output: { stack: [5, 6], queue: [5, 4], minFirst: [5, 4] }
  Input:  replayThreeWays(['add 3', 'add 1', 'add 2', 'remove', 'remove', 'remove'])
  Output: { stack: [2, 1, 3], queue: [3, 1, 2], minFirst: [1, 2, 3] }
  ```

- **Explanation:** In the second run all three containers hold `3, 1, 2` in arrival order. The stack gives back `2, 1, 3` (newest first), the queue `3, 1, 2` (oldest first) and the smallest-first container `1, 2, 3`.
- **Hints:**
  - **Hint 1:** Keep three separate arrays and apply every `'add'` to all three.
  - **Hint 2:** Stack: `pop`. Queue: take the item at a moving front index. Smallest-first: find the index of the smallest, then remove that index.
  - **Hint 3:** On `'remove'`: record `stackItems.pop()`, record `queueItems[frontIndex]` then add 1 to `frontIndex`, scan `bagItems` for the smallest and `splice` it out. On `'add N'`: convert the text after `'add '` with `Number` and push to all three.
- **Starter code:**

  ```js
  function replayThreeWays(commands) {
    // TODO: return { stack, queue, minFirst }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Needs Profile to Structure

- **Difficulty:** Basic
- **Concepts:** a decision procedure, combining structures, defaults
- **Problem description:** A feature is described by a **needs profile**: an object whose fields are `true` when the feature needs that access pattern (a missing field means `false`). Follow these rules in order. (1) If both `lookupByKey` and `oldestFirst` are needed, return `['hash table + usage order']` (the LRU pattern). (2) Else if both `lookupByKey` and `byPosition` are needed, return `['hash table + array']`. (3) Otherwise list every needed structure in this order: `lookupByKey` gives `'hash table'`, `sortedOrder` gives `'sorted array'`, `smallestFirst` gives `'heap'`, `newestFirst` gives `'stack'`, `oldestFirst` gives `'queue'`, `byPosition` gives `'array'`. (4) If the list is empty, return `['array']`, the simple default.
- **Input:** `needs`: an object that may contain any of the six boolean fields.
- **Output:** An array of structure names.
- **Constraints:** Fields not mentioned count as `false`. Rule 1 wins over rule 2 when all three fields are true.
- **Example:**

  ```text
  Input:  suggestStructures({ lookupByKey: true, oldestFirst: true })
  Output: ['hash table + usage order']
  Input:  suggestStructures({ smallestFirst: true, lookupByKey: true })
  Output: ['hash table', 'heap']
  Input:  suggestStructures({})
  Output: ['array']
  ```

- **Explanation:** Finding by key **and** evicting the oldest is the cache pattern, so rule 1 applies. The second profile is not a special pair, so rule 3 lists both needs in the fixed order (hash table before heap). An empty profile falls back to the default.
- **Hints:**
  - **Hint 1:** Test the two special pairs before anything else.
  - **Hint 2:** For rule 3, check each field in the stated order and push a name when it is `true`.
  - **Hint 3:** `if key and oldest: return the cache combo; if key and position: return the index combo; list = []; for each need in the order: if needs[field] is true push its structure; if list is empty return the default; return list`.
- **Starter code:**

  ```js
  function suggestStructures(needs) {
    // TODO: apply the four rules in order and return an array of structure names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Collect the Prefix Block

- **Difficulty:** Basic
- **Concepts:** autocomplete on a sorted array, early stops, counting items looked at
- **Problem description:** An autocomplete box keeps its words in a **sorted** array, so every word starting with a prefix sits in one unbroken block. Scan from the front: skip words that come before the block, collect words that start with `prefix`, and stop when you have `limit` matches or reach a word that comes **after** the block. Count every word you look at. Use `word.startsWith(prefix)` to test a match.
- **Input:** `sortedWords`: an array of strings in ascending order; `prefix`: a string; `limit`: a whole number `>= 0`.
- **Output:** `{ matches, looked }`: the matching words in order (at most `limit`), and how many words were looked at.
- **Constraints:** The words are distinct and sorted. When `limit` matches are found, stop **before** looking at another word.
- **Example:**

  ```text
  words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat']
  Input:  autocompleteScan(words, 'ban', 5)
  Output: { matches: ['banana', 'band', 'bandana'], looked: 6 }
  Input:  autocompleteScan(words, 'ban', 2)
  Output: { matches: ['banana', 'band'], looked: 4 }
  Input:  autocompleteScan(words, 'x', 5)
  Output: { matches: [], looked: 6 }
  ```

- **Explanation:** For limit 5 the scan skips `apple` and `apply`, collects three matches, and stops at `cat`, which is after the block. For limit 2 it stops as soon as the second match is found. Every word is before `'x'`, so the scan reaches the end.
- **Hints:**
  - **Hint 1:** Three kinds of word: before the block, inside it, after it.
  - **Hint 2:** A word that does not start with the prefix but is alphabetically greater than the prefix is after the block.
  - **Hint 3:** `for each word: if matches already has limit items stop; looked = looked + 1; if the word starts with prefix, push it; otherwise if word > prefix, stop`.
- **Starter code:**

  ```js
  function autocompleteScan(sortedWords, prefix, limit) {
    // TODO: return { matches, looked }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Recently Played Songs With Move to End

- **Difficulty:** Basic
- **Concepts:** a small array used as a recency list, justifying "the simple structure"
- **Problem description:** A music player remembers the songs it played most recently. Build `RecentSongs(capacity)` on a plain array. `play(song)` makes `song` the **newest**: if it is already in the list it is moved to the end, otherwise it is added at the end, and if the list now holds more than `capacity` songs the **oldest** (the first) is dropped. `list()` returns a copy of the songs from oldest to newest. In your comment, say why a plain array is a sensible choice here even though finding a song scans the list.
- **Input:** `capacity`: a whole number `>= 1`; songs are titles (strings).
- **Output:** `list()` returns an array.
- **Constraints:** `capacity` is small (at most about 20).
- **Example:**

  ```text
  recent = new RecentSongs(3); play a, b, c, a
  Input:  recent.list()
  Output: ['b', 'c', 'a']
  recent.play('d')
  Input:  recent.list()
  Output: ['c', 'a', 'd']
  ```

- **Explanation:** Playing `a` again moved it to the newest position. Adding `d` made the list four long, so the oldest song, `b`, was dropped.
- **Hints:**
  - **Hint 1:** "Already there?" can be answered by scanning a list this small.
  - **Hint 2:** `indexOf` finds the song (or `-1`); `splice` removes it; `push` adds at the end; `shift` drops the oldest.
  - **Hint 3:** `index = position of song; if index is not -1 remove it from there; push song; if length is more than capacity remove the first item`.
- **Starter code:**

  ```js
  class RecentSongs {
    constructor(capacity) {
      this.capacity = capacity;
      this.songs = [];
    }

    play(song) {
      // TODO: make song the newest, dropping the oldest if the list is too long
    }

    list() {
      // TODO: return a copy of the songs, oldest first
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Tabs Without Duplicates

- **Difficulty:** Basic
- **Concepts:** an array and a `Set` kept in sync, an invariant
- **Problem description:** A browser opens tabs by position but must refuse to open a URL that is already open. Combine two structures: an **array** of URLs (order and position) and a **Set** of the same URLs (fast "is it open?"). Build `UniqueTabs`. `open(url)` returns `false` and changes nothing if the URL is open, otherwise adds it at the end and returns `true`. `close(index)` removes the tab at that position and returns its URL, or `undefined` for an invalid index. `isOpen(url)`, `urls()` (a copy of the array) and `count()` complete the class. After every method the Set must hold exactly the URLs in the array.
- **Input:** URLs are strings; `index` may be out of range.
- **Output:** As described for each method.
- **Constraints:** Closing must update **both** structures.
- **Example:**

  ```text
  tabs.open('a'); tabs.open('b');
  Input:  tabs.open('a')
  Output: false
  Input:  tabs.close(0)
  Output: a
  Input:  tabs.isOpen('a')
  Output: false
  Input:  tabs.open('a')
  Output: true
  ```

- **Explanation:** The second `open('a')` is refused. Closing position 0 removes `'a'` from the array and the Set, so it can be opened again, and it then goes to the end.
- **Hints:**
  - **Hint 1:** Which structure is better at each question: "is it open?" and "what is at position 2?"
  - **Hint 2:** Write `close` so that it reads the URL first, then removes it from the array and the Set.
  - **Hint 3:** `open`: if the Set has the url return false; push to the array, add to the Set, return true. `close`: check the index; `url = splice(index, 1)`; delete the url from the Set; return url.
- **Starter code:**

  ```js
  class UniqueTabs {
    constructor() {
      this.order = [];
      this.openUrls = new Set();
    }

    open(url) {
      // TODO
    }

    close(index) {
      // TODO
    }

    isOpen(url) {
      // TODO
    }

    urls() {
      // TODO
    }

    count() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Per-User Cooldown Gate

- **Difficulty:** Basic
- **Concepts:** a `Map` of one number per user, refused requests that change nothing
- **Problem description:** A "send message" button must not be used more than once every `cooldown` time units **per user**. Build `CooldownGate(cooldown)` with `tryAction(user, time)`. It returns `true` if the user has never acted, or if **at least** `cooldown` time units have passed since their last **allowed** action, and then it records `time` as that user's last allowed action. Otherwise it returns `false` and records nothing (a refused attempt does not restart the cooldown). Each user needs only one number, so store them in a `Map`. Write the justification comment first.
- **Input:** `user`: a string; `time`: a whole number, never smaller than the previous call's time.
- **Output:** A boolean.
- **Constraints:** `cooldown >= 1`. Users are independent.
- **Example:**

  ```text
  gate = new CooldownGate(10)
  Input:  tryAction('a', 0), tryAction('a', 5), tryAction('a', 10)
  Output: true, false, true
  Input:  tryAction('b', 5)
  Output: true
  Input:  tryAction('a', 19), tryAction('a', 20)
  Output: false, true
  ```

- **Explanation:** User `a` acted at 0. The attempt at 5 is too soon and is not recorded. At 10 the gap is exactly 10, so it is allowed and recorded. At 19 only 9 units have passed since 10; at 20, 10 have.
- **Hints:**
  - **Hint 1:** What is the smallest thing you must remember about each user?
  - **Hint 2:** The gap is `time - lastAllowed`. Compare it with `cooldown`.
  - **Hint 3:** `if the user has a last time and time - last < cooldown return false; otherwise set the user's last time to time and return true`.
- **Starter code:**

  ```js
  class CooldownGate {
    constructor(cooldown) {
      this.cooldown = cooldown;
      this.lastAllowed = new Map();
    }

    tryAction(user, time) {
      // TODO: allow at most one action per cooldown for each user
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Insert Into a Leaderboard

- **Difficulty:** Basic
- **Concepts:** a sorted array, inserting at the right position, stable ties
- **Problem description:** Problem 12 answered each rank question by scanning every score. A leaderboard that is asked "who is in the top 10?" all day should keep its entries **sorted** instead, paying a little on each insert. Build `Leaderboard` on an array of `{ name, score }` kept in descending score order. `add(name, score)` inserts so the order stays correct; when two players have equal scores, the one added **earlier** stays ahead. `top(k)` returns the names of the best `k` players. `rankOf(name)` returns the 1-based position of that player, or `-1` if the name is unknown.
- **Input:** `name`: a string (every name is added once); `score`: a number; `k`: a whole number `>= 0`.
- **Output:** As described for each method.
- **Constraints:** `top(k)` returns fewer than `k` names if there are fewer players.
- **Example:**

  ```text
  board.add('ann', 50); board.add('bob', 80); board.add('cy', 50);
  Input:  board.top(2)
  Output: ['bob', 'ann']
  Input:  board.rankOf('cy')
  Output: 3
  Input:  board.rankOf('zed')
  Output: -1
  ```

- **Explanation:** The order is `bob` (80), `ann` (50), `cy` (50). `cy` ties with `ann` but was added later, so it stays behind her.
- **Hints:**
  - **Hint 1:** The new entry goes in front of the first entry that scores **strictly** lower.
  - **Hint 2:** Find that index by scanning from the front. If there is none, the new entry goes at the end. `splice(index, 0, entry)` inserts.
  - **Hint 3:** `index = 0; while index < length and entries[index].score >= score: index = index + 1; insert the new entry at index`. `top` takes the first `k` names; `rankOf` scans for the name.
- **Starter code:**

  ```js
  class Leaderboard {
    constructor() {
      this.entries = [];
    }

    add(name, score) {
      // TODO: insert so that scores stay in descending order, earlier players ahead on ties
    }

    top(k) {
      // TODO
    }

    rankOf(name) {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Priority Scheduler by Scanning

- **Difficulty:** Basic
- **Concepts:** an unsorted array, "cheap to add, scan to take", counting work
- **Problem description:** A scheduler adds tasks with a priority (a bigger number is more urgent) and hands out the most urgent one. Build `ScanScheduler` on an unsorted array: `add` just appends, and `takeNext` scans every waiting task. Among equal priorities the task **added first** is returned first. The public field `work` counts the cost: add 1 for each `add`, and add 1 for **each task examined** during a `takeNext` (removing the chosen task is not counted). `takeNext` returns the task's name, or `undefined` when nothing is waiting.
- **Input:** `name`: a string; `priority`: a number.
- **Output:** `takeNext()` returns a name or `undefined`.
- **Constraints:** Keep the arrival order of the remaining tasks (use `splice` to remove).
- **Example:**

  ```text
  scheduler.add('a', 1); scheduler.add('b', 3); scheduler.add('c', 3);
  Input:  scheduler.takeNext()
  Output: b        (work is now 3 + 3 = 6)
  Input:  scheduler.takeNext()
  Output: c        (work is now 8)
  ```

- **Explanation:** The first `takeNext` examines all three tasks; `b` and `c` tie at priority 3 and `b` came first. The second examines the two that remain.
- **Hints:**
  - **Hint 1:** Remember the index of the best task seen so far.
  - **Hint 2:** Replace the best only when a task has a **strictly** greater priority, so ties keep the earlier task.
  - **Hint 3:** `if empty return undefined; best = 0; for each index: work = work + 1; if priority at index > priority at best then best = index; remove the task at best with splice and return its name`.
- **Starter code:**

  ```js
  class ScanScheduler {
    constructor() {
      this.tasks = [];
      this.work = 0;
    }

    add(name, priority) {
      // TODO: append the task and count 1 unit of work
    }

    takeNext() {
      // TODO: scan, count each task examined, remove and return the best task's name
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Fix the Quadratic Join

- **Difficulty:** Basic
- **Concepts:** replacing nested scans with a `Map` index, counting steps
- **Problem description:** `attachNames` joins each order to its customer's name. The version below works, but for every order it scans the whole customer array, so 10,000 orders against 10,000 customers cost up to 100 million steps. Rewrite it to **index the customers once** and then look each order up. Count steps in `stats.steps`: add 1 for each customer indexed and 1 for each order looked up. An order whose customer does not exist gets the name `'unknown'`.
- **Input:** `orders`: an array of `{ id, customerId }`; `customers`: an array of `{ id, name }` with distinct ids; `stats`: an object `{ steps: 0 }` that you update.
- **Output:** An array of `{ orderId, name }`, in the order of `orders`.
- **Constraints:** After the call, `stats.steps` must equal `customers.length + orders.length`.
- **Example:**

  ```text
  orders = [{ id: 1, customerId: 7 }, { id: 2, customerId: 9 }], customers = [{ id: 7, name: 'Ann' }]
  Input:  attachNames(orders, customers, stats)
  Output: [{ orderId: 1, name: 'Ann' }, { orderId: 2, name: 'unknown' }]     (stats.steps is 3)
  ```

- **Explanation:** One customer is indexed (1 step) and two orders are looked up (2 steps). Customer 9 does not exist.
- **Hints:**
  - **Hint 1:** What do you search by? The customer's id. That is a key.
  - **Hint 2:** Build a `Map` from `customer.id` to `customer.name` before looking at any order.
  - **Hint 3:** `index = new Map; for each customer: steps = steps + 1; index.set(id, name); for each order: steps = steps + 1; name = index.get(customerId) or 'unknown'; push the row`.
- **Starter code:**

  ```js
  function attachNames(orders, customers, stats) {
    const rows = [];
    for (const order of orders) {
      let name = 'unknown';
      for (const customer of customers) {
        stats.steps += 1; // TODO: this scans all customers for every order; index them once instead
        if (customer.id === order.customerId) {
          name = customer.name;
          break;
        }
      }
      rows.push({ orderId: order.id, name });
    }
    return rows;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Deduplicating Job Queue

- **Difficulty:** Basic
- **Concepts:** a queue and a `Set` together, an invariant between them
- **Problem description:** A job queue serves jobs oldest first, but the same job id must never wait twice (a user clicking "export" five times should create one job). Build `UniqueJobQueue` from two structures: an array used as a queue (use a moving front index so removal does not slide items) and a `Set` of the ids currently waiting. `enqueue(jobId)` returns `false` if that id is already waiting, otherwise adds it and returns `true`. `dequeue()` removes and returns the oldest waiting id (or `undefined` if none); once dequeued, the id may be enqueued again. `size()` is the number of waiting jobs.
- **Input:** `jobId`: a string.
- **Output:** As described for each method.
- **Constraints:** The Set must contain exactly the ids that are waiting.
- **Example:**

  ```text
  q.enqueue('j1'); q.enqueue('j2');
  Input:  q.enqueue('j1')
  Output: false
  Input:  q.dequeue()
  Output: j1
  Input:  q.enqueue('j1')
  Output: true
  ```

- **Explanation:** The repeated `j1` is refused while it waits. After `j1` is served it is no longer waiting, so it can join the end of the line again.
- **Hints:**
  - **Hint 1:** The Set answers "is it waiting?"; the array answers "who is oldest?".
  - **Hint 2:** `dequeue` must remove the id from the Set as well as moving the front index.
  - **Hint 3:** `enqueue`: if the Set has the id return false; push, add to the Set, return true. `dequeue`: if the front index has reached the end return undefined; take `items[front]`, add 1 to the front, delete it from the Set, return it. `size` is the Set's size.
- **Starter code:**

  ```js
  class UniqueJobQueue {
    constructor() {
      this.items = [];
      this.front = 0;
      this.waiting = new Set();
    }

    enqueue(jobId) {
      // TODO
    }

    dequeue() {
      // TODO
    }

    size() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: History With a Cursor and Jump

- **Difficulty:** Basic
- **Concepts:** an array plus a cursor, undo, redo and jumping to any state
- **Problem description:** An editor keeps every state of a document. Two stacks (undo and redo) handle one step back or forward, but a "history panel" lets the user **jump** straight to any earlier state, which two stacks can only do by popping and pushing one at a time. Build `History` on an array of states and a `cursor` index. `new History(initial)` starts with one state. `record(state)` discards every state after the cursor (the undone future) and adds the new one. `current()` returns the state at the cursor. `undo()` and `redo()` move the cursor one step if possible and return `current()`. `jumpTo(index)` moves the cursor and returns `true`, or returns `false` for an index with no state. `length()` is the number of stored states.
- **Input:** States are strings; `index` is any number.
- **Output:** As described for each method.
- **Constraints:** After `record`, there is nothing to redo.
- **Example:**

  ```text
  h = new History('a'); h.record('b'); h.record('c'); h.undo();
  Input:  h.record('d'); h.length()
  Output: 3      (the stored states are a, b, d)
  Input:  h.redo()
  Output: d      (nothing to redo, so the cursor stays)
  Input:  h.jumpTo(0)
  Output: true   (current is now a)
  ```

- **Explanation:** After undoing `c`, recording `d` threw `c` away. Jumping to index 0 is one step with a cursor, however far back it is.
- **Hints:**
  - **Hint 1:** The cursor is the index of the current state. Moving it is the whole job of undo, redo and jump.
  - **Hint 2:** To discard the future, remove every state after the cursor before adding the new state. `splice(cursor + 1)` removes from that index to the end.
  - **Hint 3:** `record`: remove the states after the cursor, push the state, set the cursor to the last index. `undo`: if the cursor is above 0, subtract 1. `jumpTo`: if the index is a whole number from 0 to the last index, set the cursor and return true, else false.
- **Starter code:**

  ```js
  class History {
    constructor(initial) {
      this.states = [initial];
      this.cursor = 0;
    }

    record(state) {
      // TODO
    }

    current() {
      // TODO
    }

    undo() {
      // TODO
    }

    redo() {
      // TODO
    }

    jumpTo(index) {
      // TODO
    }

    length() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Scheduler With Sorted Insert

- **Difficulty:** Intermediate
- **Concepts:** the opposite trade-off: pay on insert, take in O(1), counting work
- **Problem description:** Problem 27 made adding cheap and taking expensive. Build the opposite: `SortedScheduler` keeps its tasks in an array **ascending by priority**, so the most urgent task is always at the **end**. `add(name, priority)` pushes the task at the end, then moves it left past every task whose priority is **greater than or equal to** its own, so that among equal priorities the earlier-added task sits closer to the end and is taken first. `takeNext()` pops the end and returns its name (or `undefined` if empty). Count in `work`: each task slid one place right adds 1, the final write of the new task adds 1, and each successful `takeNext` adds 1.
- **Input:** `name`: a string; `priority`: a number (bigger is more urgent).
- **Output:** `takeNext()` returns a name or `undefined`.
- **Constraints:** An empty `takeNext` adds no work.
- **Example:**

  ```text
  scheduler.add('a', 1); scheduler.add('b', 3); scheduler.add('c', 3);
  (work is 4: 1 + 1 + 2)
  Input:  scheduler.takeNext()
  Output: b        (work is now 5)
  ```

- **Explanation:** Adding `c:3` slides `b:3` one place right (1 unit) and then writes `c` (1 unit), so the order is `a, c, b` and `b`, added first, is taken first.
- **Hints:**
  - **Hint 1:** Think of insertion sort's inner step: move a larger neighbour right to open a gap.
  - **Hint 2:** Push the new task, then walk an `index` left from the end while the previous task's priority is `>=` the new priority, copying that previous task one place right.
  - **Hint 3:** `index = last position; while index > 0 and tasks[index - 1].priority >= priority: tasks[index] = tasks[index - 1]; work = work + 1; index = index - 1; end; tasks[index] = the new task; work = work + 1`.
- **Starter code:**

  ```js
  class SortedScheduler {
    constructor() {
      this.tasks = [];
      this.work = 0;
    }

    add(name, priority) {
      // TODO: insert so that priorities ascend, counting each slide and the final write
    }

    takeNext() {
      // TODO: remove and return the name at the end, counting 1 unit
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Scheduler Showdown

- **Difficulty:** Intermediate
- **Concepts:** comparing two designs on one operation log, same costs as Problems 27 and 31
- **Problem description:** Which scheduler is cheaper depends on the workload. Given a log of operations, compute the work each design would do **without building either class**. `['add', priority]` adds a task; `['take']` removes the most urgent waiting task (nothing happens on an empty scheduler). **Scan design:** each add costs 1; each take costs the number of waiting tasks (all of them are examined). **Sorted design:** each add costs the number of waiting tasks whose priority is `>=` the new one (they all slide) plus 1 for the final write; each take costs 1. Return `{ scanWork, sortedWork, cheaper }`, where `cheaper` is `'scan'`, `'sorted'` or `'tie'`.
- **Input:** `operations`: an array of `['add', priority]` and `['take']` entries.
- **Output:** `{ scanWork, sortedWork, cheaper }`.
- **Constraints:** Keep one array of the waiting priorities; the most urgent is the largest number.
- **Example:**

  ```text
  Input:  compareSchedulers([['add', 5], ['add', 9], ['add', 2], ['take'], ['take']])
  Output: { scanWork: 8, sortedWork: 7, cheaper: 'sorted' }
  Input:  compareSchedulers([['add', 6], ['add', 5], ['add', 4], ['add', 3], ['add', 2], ['add', 1], ['take']])
  Output: { scanWork: 12, sortedWork: 22, cheaper: 'scan' }
  ```

- **Explanation:** In the first log the takes dominate and the sorted design wins (7 against 8). In the second, priorities arrive from highest to lowest, so every add slides every earlier task and the scan design wins.
- **Hints:**
  - **Hint 1:** One array of waiting priorities is enough to drive both counts.
  - **Hint 2:** For an add, count how many waiting priorities are `>=` the new one (sorted design), then add the new one. For a take, remove one maximum.
  - **Hint 3:** `add p: scan + 1; sorted + (waiting values >= p) + 1; push p. take: if waiting is empty do nothing; else scan + waiting length; sorted + 1; find the index of a largest value and splice it out`.
- **Starter code:**

  ```js
  function compareSchedulers(operations) {
    // TODO: return { scanWork, sortedWork, cheaper }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Autocomplete With a Halving Helper

- **Difficulty:** Intermediate
- **Concepts:** finding the prefix block by halving, then reading it
- **Problem description:** Problem 22 reached the prefix block by scanning from the front. In a sorted array you can jump to it. The helper `startOfBlock(sortedWords, text, stats)` is provided: it returns the first index whose word is `>= text` (or the array length), counting each comparison it makes in `stats.comparisons`; it needs only about log2 *n* of them. (You will write it yourself in Phase 6; for now, only use it.) Call it with the prefix, then read words forward from that index while they start with the prefix and fewer than `limit` have been collected. Add 1 to `stats.comparisons` for every word you test.
- **Input:** `sortedWords`: ascending strings; `prefix`: a string; `limit`: a whole number `>= 0`; `stats`: `{ comparisons: 0 }`.
- **Output:** The array of matching words (at most `limit`).
- **Constraints:** Do not scan from index 0. For 1,000 words and a limit of 5 the total must stay under 20 comparisons.
- **Example:**

  ```text
  words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat']
  Input:  suggestWords(words, 'ban', 5, stats)
  Output: ['banana', 'band', 'bandana']     (stats.comparisons is 7)
  Input:  suggestWords(words, 'x', 2, stats)
  Output: []                                 (a fresh stats object ends at 2)
  ```

- **Explanation:** `startOfBlock` lands on `banana` after 3 comparisons. Then 3 matches and the non-matching `cat` are tested (4 more comparisons). For `'x'` the helper lands on the end after 2 comparisons and there is nothing to read.
- **Hints:**
  - **Hint 1:** The block starts at the first word that is `>= prefix`.
  - **Hint 2:** Walk forward from there; the first word that does not start with the prefix ends the block.
  - **Hint 3:** `index = startOfBlock(words, prefix, stats); while index < length and matches has fewer than limit: stats.comparisons + 1; if the word does not start with prefix, stop; push it; index + 1`.
- **Starter code:**

  ```js
  // Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
  function startOfBlock(sortedWords, text, stats) {
    let low = 0;
    let high = sortedWords.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      stats.comparisons += 1;
      if (sortedWords[middle] < text) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  function suggestWords(sortedWords, prefix, limit, stats) {
    // TODO: jump to the block with startOfBlock, then collect up to limit matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count Words With a Prefix in Two Lookups

- **Difficulty:** Intermediate
- **Concepts:** the end of a prefix block from the **next prefix**, two halving searches
- **Problem description:** Problem 33 read the matching words. Often you only need a **count** ("12 results"), and reading every match would be wasteful. In a sorted array the words starting with a prefix form a block, so the count is the position where the block ends minus the position where it starts. The start is the first word `>=` the prefix. The end is the first word `>=` the **next prefix**: the prefix with its last letter increased by one (`'ban'` becomes `'bao'`), because every word starting with `'ban'` is smaller than `'bao'` and every later word is not. The halving helper `firstWordAtLeast(sortedWords, text, stats)` is provided. For an empty prefix, every word matches. Build the next prefix with `prefix.slice(0, -1)`, `charCodeAt` and `String.fromCharCode`.
- **Input:** `sortedWords`: ascending lowercase strings; `prefix`: a lowercase string (possibly empty); `stats`: `{ comparisons: 0 }`.
- **Output:** The number of words that start with `prefix`.
- **Constraints:** Do not loop over the words. For 10,000 words the total must stay under 30 comparisons.
- **Example:**

  ```text
  words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat']
  Input:  countWithPrefix(words, 'ban', stats)
  Output: 3
  Input:  countWithPrefix(words, 'z', stats)
  Output: 0
  Input:  countWithPrefix(words, '', stats)
  Output: 6
  ```

- **Explanation:** For `'ban'` the block starts at index 2 (`banana`) and the first word `>= 'bao'` is `cat` at index 5, so `5 - 2 = 3`. For `'z'` both positions are 6 (the end).
- **Hints:**
  - **Hint 1:** Where does the block start, and where does the first word *after* the block sit?
  - **Hint 2:** The first word after the block is the first word that is `>=` the prefix with its last letter bumped.
  - **Hint 3:** `if prefix is empty return the word count; last = char code of the final letter; next = prefix without its last letter + the character with code last + 1; return firstWordAtLeast(next) - firstWordAtLeast(prefix)`.
- **Starter code:**

  ```js
  // Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
  function firstWordAtLeast(sortedWords, text, stats) {
    let low = 0;
    let high = sortedWords.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      stats.comparisons += 1;
      if (sortedWords[middle] < text) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  function countWithPrefix(sortedWords, prefix, stats) {
    // TODO: count the words with the prefix using two lookups
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Identify the Mystery Container

- **Difficulty:** Intermediate
- **Concepts:** telling stack, queue and priority behaviour apart by probing
- **Problem description:** A function receives `createContainer`, which returns a fresh object with `put(value)` and `take()`. You cannot see inside. Decide which structure it behaves like by feeding it known values and watching what comes out. Put `5, 9, 1, 7` (in that order), then call `take()` four times. A **stack** returns `7, 1, 9, 5`; a **queue** returns `5, 9, 1, 7`; a **min-first** priority queue returns `1, 5, 7, 9`; a **max-first** priority queue returns `9, 7, 5, 1`. Return `'stack'`, `'queue'`, `'min-first'`, `'max-first'`, or `'other'` if the four results match none of those.
- **Input:** `createContainer`: a function that returns a new container each time it is called.
- **Output:** One of the five labels.
- **Constraints:** Call `createContainer` once. `take()` on an empty container returns `undefined`.
- **Example:**

  ```text
  Input:  identifyContainer(() => new Stack())        // newest comes out first
  Output: stack
  Input:  identifyContainer(() => new SmallestFirst())
  Output: min-first
  ```

- **Explanation:** The four `take` results form a fingerprint. Each of the four structures has a different one, so one run is enough to tell them apart.
- **Hints:**
  - **Hint 1:** Write down the four fingerprints first.
  - **Hint 2:** Collect the four taken values in an array, then compare it with each fingerprint.
  - **Hint 3:** `container = createContainer(); put 5, 9, 1, 7; taken = four take() results; if taken matches [7,1,9,5] return stack; if [5,9,1,7] return queue; if [1,5,7,9] return min-first; if [9,7,5,1] return max-first; otherwise other`.
- **Starter code:**

  ```js
  function identifyContainer(createContainer) {
    // TODO: probe a fresh container and return 'stack', 'queue', 'min-first', 'max-first' or 'other'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: FIFO Versus LRU Hit Counts

- **Difficulty:** Intermediate
- **Concepts:** two eviction policies, comparing by counting, `Map` insertion order
- **Problem description:** A cache holds at most `capacity` keys. When a **miss** happens with a full cache, one key must go. **FIFO** evicts the key that was inserted **first**, whatever happened since. **LRU** evicts the key used **longest ago**, so a hit refreshes a key. Simulate both on the same request list and report how many hits each policy gets. Use a `Map` for each, so that its first key is the next one to evict: for FIFO a hit changes nothing; for LRU a hit deletes the key and sets it again.
- **Input:** `requests`: an array of keys (strings); `capacity`: a whole number `>= 1`.
- **Output:** `{ fifoHits, lruHits }`.
- **Constraints:** A miss always inserts the key (evicting first if the cache is full).
- **Example:**

  ```text
  Input:  compareEvictionPolicies(['a', 'b', 'a', 'c', 'a'], 2)
  Output: { fifoHits: 1, lruHits: 2 }
  Input:  compareEvictionPolicies(['a', 'b', 'a', 'c', 'b'], 2)
  Output: { fifoHits: 2, lruHits: 1 }
  ```

- **Explanation:** In the first run LRU keeps the popular `a` and gets a second hit, while FIFO evicts `a` when `c` arrives. In the second run FIFO happens to do better. **No policy wins on every request list.**
- **Hints:**
  - **Hint 1:** The two simulations differ in exactly one line: what a hit does.
  - **Hint 2:** On a miss with a full cache, delete `cache.keys().next().value`, the oldest key.
  - **Hint 3:** `run(refreshOnHit): cache = new Map; hits = 0; for each key: if cache has key then hits + 1, and if refreshOnHit delete the key and set it again; else if cache is full delete the first key; set the key; return hits`.
- **Starter code:**

  ```js
  function compareEvictionPolicies(requests, capacity) {
    // TODO: return { fifoHits, lruHits }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Cache With a Byte Budget

- **Difficulty:** Intermediate
- **Concepts:** LRU eviction with sizes, an eviction loop, a running total
- **Problem description:** Real caches are limited by memory, not by item count: items have different sizes. Build `ByteBudgetCache(maxBytes)` on a `Map` whose first key is the least recently used. `put(key, value, size)` returns `false` (and changes nothing) if `size > maxBytes`. Otherwise it first removes any old entry for the key, then evicts least recently used entries **until the new item fits**, stores it as the newest, and returns `true`. `get(key)` returns the value and marks the key newest, or returns `undefined`. `usedBytes()` returns the total size stored. `keys()` returns the keys from least to most recently used.
- **Input:** `key`: a string; `value`: any; `size`: a whole number `>= 1`.
- **Output:** As described for each method.
- **Constraints:** Keep a running total of the used bytes instead of re-adding all the sizes.
- **Example:**

  ```text
  cache = new ByteBudgetCache(10)
  put('a', 'A', 4), put('b', 'B', 4), put('c', 'C', 4)    (a is evicted: keys are b, c; used 8)
  Input:  cache.get('b'); cache.put('d', 'D', 6)
  Output: keys() is ['b', 'd'], usedBytes() is 10
  Input:  cache.put('huge', 'H', 11)
  Output: false
  ```

- **Explanation:** Adding `c` needs 12 bytes, so the oldest, `a`, goes. After `get('b')` the order is `c, b`; adding `d` (6 bytes) evicts `c` (leaving 4 + 6 = 10). The 11-byte item can never fit.
- **Hints:**
  - **Hint 1:** The eviction step repeats: one eviction may not make enough room.
  - **Hint 2:** Store `{ value, size }` in the Map so that you know how many bytes each eviction frees.
  - **Hint 3:** `put`: if too big return false; if the key exists subtract its size and delete it; while used + size > max: delete the first key and subtract its size; set the new entry, add its size, return true`.
- **Starter code:**

  ```js
  class ByteBudgetCache {
    constructor(maxBytes) {
      this.maxBytes = maxBytes;
      this.entries = new Map();
      this.used = 0;
    }

    put(key, value, size) {
      // TODO
    }

    get(key) {
      // TODO
    }

    usedBytes() {
      // TODO
    }

    keys() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Token Bucket Rate Limiter

- **Difficulty:** Intermediate
- **Concepts:** per-user state in a `Map`, integer refill arithmetic
- **Problem description:** A **token bucket** allows short bursts but limits the long-run rate. Each user has a bucket that holds up to `capacity` tokens and starts **full**. Every `refillEvery` time units one token is added (never above `capacity`). A request costs one token. Build `TokenBucketLimiter(capacity, refillEvery)` with `allow(user, time)`. A user's first request creates their bucket with `capacity` tokens and `last = time`. On every request, first compute `earned = Math.floor((time - last) / refillEvery)`; if `earned > 0`, set `tokens = Math.min(capacity, tokens + earned)` and `last = last + earned * refillEvery`. Then if `tokens > 0`, use one and return `true`; otherwise return `false`.
- **Input:** `user`: a string; `time`: a whole number, never smaller than the previous call's time.
- **Output:** A boolean.
- **Constraints:** `capacity >= 1`, `refillEvery >= 1`. A refused request uses no token.
- **Example:**

  ```text
  limiter = new TokenBucketLimiter(2, 5)
  Input:  allow('a', t) for t = 0, 1, 2, 5, 6
  Output: true, true, false, true, false
  Input:  allow('a', 15) three times
  Output: true, true, false
  ```

- **Explanation:** The bucket starts with 2 tokens: times 0 and 1 use them, time 2 is refused. At time 5 one token has been earned, so one request passes. At time 15 two tokens have been earned (capped at 2), so two requests pass and the third is refused.
- **Hints:**
  - **Hint 1:** Each user needs two numbers: `tokens` and `last`.
  - **Hint 2:** Refill **before** deciding, and move `last` forward only by the whole refills that were earned, so partial progress is not lost.
  - **Hint 3:** `bucket = the user's bucket or a new { tokens: capacity, last: time }; earned = floor((time - last) / refillEvery); if earned > 0 then update tokens (capped) and last; if tokens > 0 then tokens - 1 and return true, else false`.
- **Starter code:**

  ```js
  class TokenBucketLimiter {
    constructor(capacity, refillEvery) {
      this.capacity = capacity;
      this.refillEvery = refillEvery;
      this.buckets = new Map();
    }

    allow(user, time) {
      // TODO: refill, then use a token if one is available
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count Prices in a Range

- **Difficulty:** Intermediate
- **Concepts:** two bounds on a sorted array, what a hash table cannot answer
- **Problem description:** "How many products cost between `low` and `high`, inclusive?" A `Map` or `Set` cannot answer this without testing every item, because hashing scatters neighbouring values. A **sorted** array can: all prices in the range sit side by side, so the count is the difference of two positions. Two helpers are provided. `firstAtLeast(prices, target, stats)` is the first index whose price is `>= target`; `firstAbove(prices, target, stats)` is the first index whose price is `> target`. Each needs about log2 *n* comparisons and adds them to `stats.comparisons`. Return `firstAbove(high) - firstAtLeast(low)`, or `0` when `low > high`.
- **Input:** `sortedPrices`: numbers in ascending order (may repeat); `low`, `high`: numbers; `stats`: `{ comparisons: 0 }`.
- **Output:** The number of prices `p` with `low <= p <= high`.
- **Constraints:** Do not loop over the prices. For 10,000 prices the total must stay under 60 comparisons.
- **Example:**

  ```text
  Input:  countPricesInRange([1, 2, 2, 2, 3, 7], 2, 3, stats)
  Output: 4
  Input:  countPricesInRange([1, 2, 2, 2, 3, 7], 4, 6, stats)
  Output: 0
  Input:  countPricesInRange([1, 2, 2, 2, 3, 7], 5, 1, stats)
  Output: 0
  ```

- **Explanation:** `firstAtLeast` for 2 is index 1, and `firstAbove` for 3 is index 5, so `5 - 1 = 4` prices (2, 2, 2, 3). For 4 to 6 both bounds are 5. A reversed range matches nothing.
- **Hints:**
  - **Hint 1:** Positions, not values: where does the range start and where does it end?
  - **Hint 2:** The first index at or after `low`, and the first index after `high`, enclose the range.
  - **Hint 3:** `if low > high return 0; start = firstAtLeast(prices, low); end = firstAbove(prices, high); return end - start`.
- **Starter code:**

  ```js
  // Provided: first index whose value is >= target, or the length. About log2(n) comparisons.
  function firstAtLeast(sortedValues, target, stats) {
    let low = 0;
    let high = sortedValues.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      stats.comparisons += 1;
      if (sortedValues[middle] < target) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  // Provided: first index whose value is > target, or the length.
  function firstAbove(sortedValues, target, stats) {
    let low = 0;
    let high = sortedValues.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      stats.comparisons += 1;
      if (sortedValues[middle] <= target) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  function countPricesInRange(sortedPrices, low, high, stats) {
    // TODO: return how many prices lie between low and high, inclusive
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Reorder Buffer for Out-of-Order Events

- **Difficulty:** Intermediate
- **Concepts:** a `Map` holding items until their turn, event ordering by sequence number
- **Problem description:** Network events carry sequence numbers `1, 2, 3, ...` but can arrive in any order, and a consumer must receive them in sequence. Build `ReorderBuffer`. `receive(seq, payload)` stores an event that is not yet due and returns the payloads that can now be **released in order**: the buffer remembers the next sequence number it needs (`nextSeq`, starting at 1); when the event with that number is available, it is released, then the following ones that are already waiting, and so on. An event whose `seq` is older than `nextSeq`, or already waiting, is a duplicate and is ignored (return `[]`). `waitingCount()` returns how many events are held. Use a `Map` from `seq` to `payload`.
- **Input:** `seq`: a whole number `>= 1`; `payload`: any value.
- **Output:** `receive` returns an array of payloads (possibly empty).
- **Constraints:** Released events leave the buffer.
- **Example:**

  ```text
  Input:  receive(2, 'b'), receive(3, 'c')
  Output: [], []        (waitingCount() is 2)
  Input:  receive(1, 'a')
  Output: ['a', 'b', 'c']
  Input:  receive(5, 'e'), receive(4, 'd')
  Output: [], ['d', 'e']
  Input:  receive(2, 'again')
  Output: []            (old duplicate)
  ```

- **Explanation:** Events 2 and 3 wait for 1. When 1 arrives, all three are released at once and `nextSeq` becomes 4. Event 5 waits until 4 shows up.
- **Hints:**
  - **Hint 1:** What must the buffer remember between calls? The next number it needs, and the events that arrived early.
  - **Hint 2:** After storing a new event, keep releasing while the Map has `nextSeq`.
  - **Hint 3:** `if seq < nextSeq or the Map has seq: return []; set seq to payload; released = []; while the Map has nextSeq: push its payload, delete it, nextSeq + 1; return released`.
- **Starter code:**

  ```js
  class ReorderBuffer {
    constructor() {
      this.nextSeq = 1;
      this.waiting = new Map();
    }

    receive(seq, payload) {
      // TODO: store the event, then release every payload that is now in order
    }

    waitingCount() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: LFU Cache From Frequency Buckets

- **Difficulty:** Medium
- **Concepts:** a `Map` of `Set`s, finding the next victim in O(1), tracking a minimum
- **Problem description:** An **LFU** (least frequently used) cache evicts the entry used the **fewest times**; among entries with equal counts it evicts the one used **longest ago**. Scanning for it costs O(n) per eviction. Do it in O(1) with three structures: `entries`, a `Map` from key to `{ value, count }`; `buckets`, a `Map` from a use count to a `Set` of the keys with that count (a `Set` keeps insertion order, so its **first** key reached that count longest ago); and `lowest`, the smallest count with a non-empty bucket. `get(key)` returns the value (or `undefined`) and counts as a use. `put(key, value)` on an existing key updates it and counts as a use; on a new key, if the cache is full it first evicts the next victim, then stores the key with count 1. `size()` and `frequencyOf(key)` are provided.
- **Input:** `capacity`: a whole number `>= 1`; keys are strings.
- **Output:** As described.
- **Constraints:** `get` and `put` must not scan the entries. Empty buckets must be deleted so that `lowest` stays correct.
- **Example:**

  ```text
  cache = new LfuCache(2); put('a', 1); put('b', 2); get('a'); put('c', 3)
  Input:  get('b'), get('c')
  Output: undefined, 3      (b had the lowest count, so it was evicted)
  Input:  put('d', 4); get('a'), get('c'), get('d')
  Output: undefined, 3, 4   (a and c both have count 2; a was used longer ago)
  ```

- **Explanation:** After `get('a')` the counts are `a: 2`, `b: 1`, so `c` evicts `b`. Later `a` and `c` have used twice each, and `a` reached that count first, so `d` evicts `a`.
- **Hints:**
  - **Hint 1:** A "use" moves a key from the bucket of its old count to the bucket of the next count.
  - **Hint 2:** If the bucket you leave becomes empty and it was the `lowest` one, then `lowest` becomes the next count up. A brand-new key always makes `lowest` equal to 1.
  - **Hint 3:** `use(key)`: remove the key from its bucket (delete the bucket if empty, adjusting `lowest`), add 1 to its count, add it to the next bucket. `put` of a new key: if full, take the first key of `buckets.get(lowest)` and remove it everywhere; then insert with count 1 and set `lowest` to 1.
- **Starter code:**

  ```js
  class LfuCache {
    constructor(capacity) {
      this.capacity = capacity;
      this.entries = new Map();
      this.buckets = new Map();
      this.lowest = 0;
    }

    size() {
      return this.entries.size;
    }

    frequencyOf(key) {
      return this.entries.has(key) ? this.entries.get(key).count : 0;
    }

    get(key) {
      // TODO: return the value and count one more use, or undefined
    }

    put(key, value) {
      // TODO: update an existing key, or evict if full and insert with count 1
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Set With Position Access

- **Difficulty:** Medium
- **Concepts:** a `Map` from value to index plus an array, O(1) removal by swapping
- **Problem description:** A raffle needs a collection that supports **three** things quickly: "is this ticket in?" (a hash table's job), "give me the ticket at position `i`" (an array's job), and "remove this ticket" without sliding everything. Combine a `Map` (value to its index) and an array (the values). `add(value)` returns `true` if it was added and `false` if it was already present. `remove(value)` returns `true` if it was removed and `false` if absent; to avoid sliding items, move the **last** value into the removed value's slot, update that value's index in the `Map`, and `pop`. `has(value)`, `at(index)` (or `undefined` for an invalid index) and `size()` complete it.
- **Input:** Values are strings or numbers; `index` may be out of range.
- **Output:** As described.
- **Constraints:** Every method is O(1) on average. After each call, `map.get(values[i]) === i` for every `i`.
- **Example:**

  ```text
  set.add(10); set.add(20); set.add(30); set.add(40);
  Input:  set.remove(20); set.at(1)
  Output: 40            (the last value moved into the freed slot)
  Input:  set.at(3)
  Output: undefined
  ```

- **Explanation:** Removing `20` from slot 1 would normally slide `30` and `40` left. Instead `40` jumps into slot 1 and the array shrinks, so only one index in the `Map` changes. The cost is that the order is no longer insertion order.
- **Hints:**
  - **Hint 1:** The two structures describe the same values; each update must change both.
  - **Hint 2:** Removing the last value needs no move at all, and moving a value onto itself must not break anything.
  - **Hint 3:** `remove`: `index = map.get(value)`; `lastValue = last of the array`; put `lastValue` at `index`; set `map.set(lastValue, index)`; pop the array; `map.delete(value)`. Do the delete **after** the set so that removing the last value works.
- **Starter code:**

  ```js
  class IndexedSet {
    constructor() {
      this.values = [];
      this.indexOf = new Map();
    }

    add(value) {
      // TODO
    }

    remove(value) {
      // TODO
    }

    has(value) {
      // TODO
    }

    at(index) {
      // TODO
    }

    size() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Sliding-Window Rate Limiter Per User

- **Difficulty:** Medium
- **Concepts:** a `Map` of per-user queues, expiry from the front, memory control
- **Problem description:** A fixed window (count requests per block of time) can let through twice the limit around a block boundary: with a limit of 2 per 10 time units, requests at times 8, 9, 10 and 11 would all pass. A **sliding window** fixes that: a request at `time` is allowed only if fewer than `limit` **allowed** requests happened at times `t` with `t > time - windowSize`. Keep, for each user, the times of allowed requests, oldest first, in an array with a moving `start` index, so expired entries leave from the front without sliding. When `start > 0` and `start * 2 >= times.length`, rebuild the array from the live entries so memory stays small. `forgetIdle(time)` removes users with no live requests and returns how many were removed. `storedCount()` returns how many timestamps are stored over all users.
- **Input:** `limit`, `windowSize`: whole numbers `>= 1`; `user`: a string; `time`: a whole number, never smaller than the previous call's time.
- **Output:** `allow` returns a boolean; the other methods return numbers.
- **Constraints:** Refused requests are not logged. A timestamp `t` is expired when `t <= time - windowSize`.
- **Example:**

  ```text
  limiter = new SlidingLogLimiter(2, 10)
  Input:  allow('a', 8), allow('a', 9), allow('a', 10), allow('a', 11)
  Output: true, true, false, false
  Input:  allow('a', 18)
  Output: true
  ```

- **Explanation:** At times 10 and 11 the window still contains 8 and 9, so the user is at the limit. At time 18, `8` has expired (`8 <= 18 - 10`) and only `9` is live, so one more request fits.
- **Hints:**
  - **Hint 1:** What must be stored to answer "how many allowed requests in the window?": the times themselves.
  - **Hint 2:** Expire first, then count, then decide.
  - **Hint 3:** `entry = the user's log or a new { times: [], start: 0 }; while start < times.length and times[start] <= time - windowSize: start + 1; if live count (times.length - start) < limit: push time, result true, else false; if start > 0 and start * 2 >= times.length: rebuild times from start onwards and set start to 0`.
- **Starter code:**

  ```js
  class SlidingLogLimiter {
    constructor(limit, windowSize) {
      this.limit = limit;
      this.windowSize = windowSize;
      this.users = new Map();
    }

    allow(user, time) {
      // TODO: expire old timestamps, then allow or refuse
    }

    forgetIdle(time) {
      // TODO: drop users with no live request at this time; return how many were dropped
    }

    storedCount() {
      // TODO: total timestamps currently stored over all users
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Autocomplete That Learns

- **Difficulty:** Medium
- **Concepts:** counts in a `Map`, words in a sorted array, a halving helper, stable sorting
- **Problem description:** An autocomplete box should suggest the **most used** words first. Combine two structures: a `Map` from word to how many times it was typed, and a **sorted array** of the distinct words so that all words with a prefix are neighbours. `record(word)` increases the word's count and, the first time a word is seen, inserts it into the sorted array at the right index (use the provided `insertionIndex` helper, then `splice`). `suggest(prefix, limit)` collects the block of words that start with `prefix` (jump to it with the helper, then read forward), orders them by count, highest first (words with equal counts keep alphabetical order), and returns at most `limit` of them. `startsWith` may be used.
- **Input:** `word`, `prefix`: strings; `limit`: a whole number `>= 0`.
- **Output:** `suggest` returns an array of words.
- **Constraints:** Do not scan the whole word list in `suggest`. `Array.prototype.sort` is stable, so sorting only by count keeps alphabetical order among ties.
- **Example:**

  ```text
  record 'car' x3, 'cat' x5, 'cart' x1, 'dog' x2
  Input:  suggest('ca', 2)
  Output: ['cat', 'car']
  Input:  suggest('ca', 10)
  Output: ['cat', 'car', 'cart']
  Input:  suggest('x', 3)
  Output: []
  ```

- **Explanation:** The block for `'ca'` is `car, cart, cat` (alphabetical). Ordering by count gives `cat` (5), `car` (3), `cart` (1).
- **Hints:**
  - **Hint 1:** Which structure answers "how often?" and which answers "which words start with this?"
  - **Hint 2:** Only the first time a word appears does it need inserting; the count is bumped every time.
  - **Hint 3:** `record`: `count = counts.get(word) or 0`; if the count is 0 insert the word at `insertionIndex(words, word)`; set the count to count + 1. `suggest`: `index = insertionIndex(words, prefix)`; collect words from `index` while they start with the prefix; stable-sort the collected block by count descending; return the first `limit`.
- **Starter code:**

  ```js
  // Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
  function insertionIndex(sortedWords, text) {
    let low = 0;
    let high = sortedWords.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      if (sortedWords[middle] < text) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  class LearningAutocomplete {
    constructor() {
      this.words = [];
      this.counts = new Map();
    }

    record(word) {
      // TODO
    }

    suggest(prefix, limit) {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Tabs With Most-Recent Switching

- **Difficulty:** Medium
- **Concepts:** two orders over one set of items: opening order and recency order
- **Problem description:** A tab manager shows tabs in the order they were **opened**, but closing the active tab must switch to the **most recently used** remaining tab. Those are two orders over the same tabs, so keep two arrays: `tabs` of `{ id, title }` in opening order, and `recent` of tab ids with the most recently used **last** (no id twice). `open(title)` creates a tab with the next id (`1, 2, 3, ...`), makes it active and returns its id. `activate(id)` makes an open tab active and returns `true`, or `false` if there is no such tab. `close(id)` closes a tab and returns `true` (or `false` if unknown); if it was active, the most recently used remaining tab becomes active, or `null` if none remain. `activeId()` and `titlesInOrder()` complete the class. In your comment, say why scanning arrays is acceptable here.
- **Input:** `title`: a string; `id`: a number.
- **Output:** As described.
- **Constraints:** Tabs number in the dozens. Keep both arrays consistent after every call.
- **Example:**

  ```text
  open('a') -> 1, open('b') -> 2, open('c') -> 3, then activate(1)
  Input:  close(1); activeId()
  Output: 3           (recency order was 2, 3, 1; without 1, the most recently used is 3)
  Input:  close(3); activeId()
  Output: 2
  ```

- **Explanation:** After `activate(1)` the recency order is `2, 3, 1`. Closing tab 1 leaves `2, 3`, and the most recently used of those is `3`.
- **Hints:**
  - **Hint 1:** What changes the recency order? Opening and activating a tab. What shrinks both lists? Closing.
  - **Hint 2:** "Use" a tab by removing its id from `recent` (if present) and pushing it at the end.
  - **Hint 3:** `close`: find the tab by id (return false if missing); remove it from `tabs` and from `recent`; if it was active, set the active id to the last id in `recent`, or null if `recent` is empty.
- **Starter code:**

  ```js
  class TabManager {
    constructor() {
      this.tabs = [];
      this.recent = [];
      this.nextId = 1;
      this.active = null;
    }

    open(title) {
      // TODO
    }

    activate(id) {
      // TODO
    }

    close(id) {
      // TODO
    }

    activeId() {
      // TODO
    }

    titlesInOrder() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Leaderboard With Updates and Rank Queries

- **Difficulty:** Medium
- **Concepts:** a `Map` for "score by name", a sorted array for "rank by score", a halving helper
- **Problem description:** Problem 26 could not change a score and had to scan for names. A live leaderboard needs **updates** and fast **rank** answers, which are two different questions: "what is this player's score?" (a `Map` by name) and "what is this player's rank?" (a position in a sorted array of `{ name, score }`). The order is **higher score first, ties by name alphabetically**. The provided helper `insertionPoint(entries, score, name)` halves the array and returns where an entry with that score and name belongs (for an existing entry, its own index). `setScore(name, score)` adds or updates a player: remove the old entry (found with the helper), then insert the new one. `scoreOf(name)` returns the score or `undefined`. `rankOf(name)` returns the 1-based rank or `-1`. `top(k)` returns the names of the best `k`.
- **Input:** `name`: a string; `score`: a number; `k`: a whole number `>= 0`.
- **Output:** As described.
- **Constraints:** `rankOf` must not scan the whole array.
- **Example:**

  ```text
  setScore('ann', 50), setScore('bob', 80), setScore('cy', 50)
  Input:  top(3), rankOf('cy')
  Output: ['bob', 'ann', 'cy'], 3
  Input:  setScore('cy', 90); top(3); rankOf('ann')
  Output: ['cy', 'bob', 'ann'], 3
  ```

- **Explanation:** `ann` and `cy` tie at 50, so the alphabetical order puts `ann` first. When `cy` scores 90 her old entry is removed and she is inserted at the front.
- **Hints:**
  - **Hint 1:** Which structure answers which question? The Map knows each player's current score; the array knows the order.
  - **Hint 2:** To remove an old entry you need its index, and the helper finds it from the old score and the name.
  - **Hint 3:** `setScore`: if the name exists, `oldIndex = insertionPoint(entries, oldScore, name)` and splice it out; set the Map entry; insert the new entry at `insertionPoint(entries, score, name)`. `rankOf`: that same helper call plus 1.
- **Starter code:**

  ```js
  // Provided: the index where (score, name) belongs: higher scores first, ties by name.
  function insertionPoint(entries, score, name) {
    let low = 0;
    let high = entries.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      const entry = entries[middle];
      const entryComesBefore = entry.score > score || (entry.score === score && entry.name < name);
      if (entryComesBefore) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  class LiveLeaderboard {
    constructor() {
      this.scores = new Map();
      this.entries = [];
    }

    setScore(name, score) {
      // TODO
    }

    scoreOf(name) {
      // TODO
    }

    rankOf(name) {
      // TODO
    }

    top(k) {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Moving Median With a Queue and a Sorted Window

- **Difficulty:** Medium
- **Concepts:** a queue for expiry order, a sorted array for ranks, a halving helper
- **Problem description:** A monitoring screen shows the **median of the last `windowSize` readings**. Two questions are involved: "which reading expires next?" (arrival order: a **queue**) and "what is the middle value?" (rank order: a **sorted array**). Keep both. `add(value)` appends the value to the arrivals; if more than `windowSize` readings are held, the **oldest** is dropped from the window. `median()` returns the **lower median** of the window, the value at sorted position `floor((count - 1) / 2)`, or `undefined` if empty. `count()` returns how many values are in the window. The helper `firstIndexAtLeast(sortedValues, target)` finds positions by halving; insert and remove with `splice`. Use a moving `front` index for the arrivals queue.
- **Input:** `windowSize`: a whole number `>= 1`; `value`: a number.
- **Output:** As described.
- **Constraints:** Do not re-sort the window on every call. Equal values may repeat.
- **Example:**

  ```text
  window = new MovingMedian(3); add 5, 1, 3, 9, 7, 7 and read median() after each
  Output: 5, 1, 3, 3, 7, 7
  Input:  count()
  Output: 3
  ```

- **Explanation:** After `5, 1, 3` the sorted window is `[1, 3, 5]` and the median is 3. Adding 9 drops the oldest (5): `[1, 3, 9]`, median 3. Adding 7 drops 1: `[3, 7, 9]`, median 7. Adding 7 drops 3: `[7, 7, 9]`, median 7.
- **Hints:**
  - **Hint 1:** Each structure answers one question. Which?
  - **Hint 2:** The oldest value is `arrivals[front]`. To remove it from the sorted array, find its position with the helper and splice it out (any equal value is as good as another).
  - **Hint 3:** `add`: push to arrivals; insert the value into `sorted` at `firstIndexAtLeast(sorted, value)`; if `arrivals.length - front > windowSize`, take `oldest = arrivals[front]`, add 1 to `front`, and splice `oldest` out of `sorted`. `median`: the sorted value at `floor((length - 1) / 2)`.
- **Starter code:**

  ```js
  // Provided: first index whose value is >= target, or the length. About log2(n) comparisons.
  function firstIndexAtLeast(sortedValues, target) {
    let low = 0;
    let high = sortedValues.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      if (sortedValues[middle] < target) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  class MovingMedian {
    constructor(windowSize) {
      this.windowSize = windowSize;
      this.arrivals = [];
      this.front = 0;
      this.sorted = [];
    }

    add(value) {
      // TODO
    }

    median() {
      // TODO
    }

    count() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Rank Structures for a Growing Workload

- **Difficulty:** Medium
- **Concepts:** cost functions of the current size, simulating a workload, ordering candidates
- **Problem description:** Problem 6 used fixed costs. Real costs depend on how many items the structure currently holds. A **cost table** gives, for each structure, a **function of `n`** for each operation it supports (a missing operation means "not supported"). Simulate an operation log starting with `startSize` items: each operation pays `cost(n)` for the **current** `n`, and afterwards `'add'` increases `n` by 1, `'remove'` decreases it by 1 (never below 0), and `'find'` leaves it unchanged. Return the names of the structures that support **every** operation in the log, cheapest first; equal totals are ordered alphabetically by name.
- **Input:** `costTable`: an object mapping a structure name to an object of `{ operationName: function(n) }`; `startSize`: a whole number `>= 0`; `operationLog`: an array of `'add'`, `'find'` and `'remove'`.
- **Output:** An array of structure names.
- **Constraints:** A structure missing a cost function for any logged operation is left out entirely.
- **Example:**

  ```text
  table = {
    'unsorted array': { add: (n) => 1, find: (n) => n, remove: (n) => n },
    'hash table': { add: (n) => 3, find: (n) => 3, remove: (n) => 3 },
    stack: { add: (n) => 1, remove: (n) => 1 },
  }
  Input:  rankStructures(table, 100, ['add', 'add', 'find', 'remove'])
  Output: ['hash table', 'unsorted array']
  Input:  rankStructures(table, 100, ['add', 'remove'])
  Output: ['stack', 'hash table', 'unsorted array']
  ```

- **Explanation:** In the first log the stack cannot `find`, so it is left out. The unsorted array pays 1, 1, then `find` at `n = 102` and `remove` at `n = 102`, 206 in total, against 12 for the hash table. In the second log the stack pays 2, the hash table 6 and the array 1 + 101 = 102.
- **Hints:**
  - **Hint 1:** The size changes as the log runs, so every structure is simulated separately from the same start.
  - **Hint 2:** `Object.hasOwn(costs, operation)` tells whether a structure supports an operation.
  - **Hint 3:** `for each structure: if any logged operation is unsupported, skip it; n = startSize; total = 0; for each operation: total = total + cost(n); then update n for add or remove; collect { name, total }`. Sort the collected rows by total, then by name; return the names.
- **Starter code:**

  ```js
  function rankStructures(costTable, startSize, operationLog) {
    // TODO: return the supporting structures, cheapest first, ties alphabetical
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Inventory With Prefix Search

- **Difficulty:** Medium
- **Concepts:** key lookup and sorted names together, an invariant, removal from both
- **Problem description:** Staff look products up by SKU, and now also want to type the start of a product name and see matches. Two questions, two structures: **by SKU** needs a `Map` (SKU to `{ name, quantity }`), and **by name prefix** needs a **sorted array of names**. Names are unique, and the sorted array can check that itself: the provided `firstNameAtLeast(sortedNames, text)` returns the first index whose name is `>= text`, so a name exists exactly when the name at that index equals it. `add(sku, name, quantity)` returns `false` (changing nothing) if the SKU **or** the name is used, otherwise stores the product in both structures and returns `true`. `quantityOf(sku)` returns the stock or `0`. `remove(sku)` removes the product from **both** structures and returns `true`, or `false` for an unknown SKU. `searchByPrefix(prefix, limit)` returns up to `limit` names, alphabetically. `count()` is the number of products.
- **Input:** SKUs and names are strings; `quantity`: a whole number `>= 0`.
- **Output:** As described.
- **Constraints:** After every call the sorted array holds exactly the names of the products in the `Map`.
- **Example:**

  ```text
  add('A1', 'bolt', 10); add('B2', 'bolt-large', 5); add('C3', 'nut', 20)
  Input:  searchByPrefix('bol', 5)
  Output: ['bolt', 'bolt-large']
  Input:  remove('A1'); searchByPrefix('bol', 5)
  Output: ['bolt-large']
  Input:  add('D4', 'nut', 1)
  Output: false        (the name is taken)
  ```

- **Explanation:** The prefix block `bol...` is two neighbours in the sorted names. Removing `A1` removes `'bolt'` from both structures.
- **Hints:**
  - **Hint 1:** For each method, decide whether it needs the Map, the array, or both.
  - **Hint 2:** To remove a name from the array, find its index with the helper, then `splice` it out.
  - **Hint 3:** `add`: refuse if the Map has the sku; `index = firstNameAtLeast(names, name)`; refuse if `names[index] === name`; set the Map entry and splice the name in at `index`. `remove`: look up the product; find its name's index; splice; delete from the Map.
- **Starter code:**

  ```js
  // Provided: first index whose name is >= text, or the length. About log2(n) steps.
  function firstNameAtLeast(sortedNames, text) {
    let low = 0;
    let high = sortedNames.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      if (sortedNames[middle] < text) {
        low = middle + 1;
      } else {
        high = middle;
      }
    }
    return low;
  }

  class ProductCatalog {
    constructor() {
      this.products = new Map();
      this.sortedNames = [];
    }

    add(sku, name, quantity) {
      // TODO
    }

    quantityOf(sku) {
      // TODO
    }

    remove(sku) {
      // TODO
    }

    searchByPrefix(prefix, limit) {
      // TODO
    }

    count() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Kanban Board With Constant-Time Moves

- **Difficulty:** Medium
- **Concepts:** a `Map` of `Set`s as ordered collections, two lookups of the same data, moving between collections
- **Problem description:** A kanban board has named columns (`'todo'`, `'doing'`, `'done'`), and tasks move between them. Each column lists its tasks in the order they **arrived in that column**, and the board must answer "which column is this task in?" at once. Arrays make a move slow, because removing from the middle of a column slides the rest. Use two structures that describe the same tasks from two sides: `tasksByColumn`, a `Map` from column name to a `Set` of task ids (a `Set` keeps insertion order and removes any item in O(1)), and `columnById`, a `Map` from task id to column. Build `KanbanBoard(columnNames)`. `add(taskId, column)` returns `false` if the task exists or the column is unknown, otherwise appends the task to that column and returns `true`. `move(taskId, toColumn)` returns `false` for an unknown task or column, otherwise moves the task to the **end** of `toColumn` (even if it is already there) and returns `true`. `remove(taskId)` returns `true` or `false`. `columnOf(taskId)` returns the column or `undefined`. `tasksIn(column)` returns the ids in arrival order (`[]` for an unknown column). `taskCount()` returns the number of tasks.
- **Input:** `columnNames`: an array of strings; task ids are strings.
- **Output:** As described for each method.
- **Constraints:** After every call each task is in exactly one column's `Set`, and `columnById` names that same column. Moves must not scan.
- **Example:**

  ```text
  board = new KanbanBoard(['todo', 'doing', 'done'])
  add('t1', 'todo'); add('t2', 'todo'); add('t3', 'doing')
  Input:  move('t1', 'doing'); tasksIn('doing'); tasksIn('todo')
  Output: true; ['t3', 't1']; ['t2']
  Input:  move('t9', 'done'), move('t2', 'review')
  Output: false, false
  ```

- **Explanation:** Moving `t1` removes it from the `todo` set and adds it at the end of the `doing` set, so `doing` reads `t3, t1`. A missing task or a column that does not exist is refused without changing anything.
- **Hints:**
  - **Hint 1:** Which structure answers "where is task `t1`?" and which answers "what is in `doing`, in order?"
  - **Hint 2:** A move touches three things: the old column's `Set`, the new column's `Set`, and the task's entry in `columnById`.
  - **Hint 3:** `move`: refuse if the task or column is missing; `from = columnById.get(id)`; delete the id from `from`'s Set; add it to `toColumn`'s Set; set `columnById` to `toColumn`. Deleting and re-adding in the same column puts the task last.
- **Starter code:**

  ```js
  class KanbanBoard {
    constructor(columnNames) {
      this.tasksByColumn = new Map();
      for (const name of columnNames) {
        this.tasksByColumn.set(name, new Set());
      }
      this.columnById = new Map();
    }

    add(taskId, column) {
      // TODO
    }

    move(taskId, toColumn) {
      // TODO
    }

    remove(taskId) {
      // TODO
    }

    columnOf(taskId) {
      // TODO
    }

    tasksIn(column) {
      // TODO
    }

    taskCount() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can name the structure for "find by key", "newest first", "oldest first", "smallest first", "by position" and "sorted range". (Problems 1, 21)
- [ ] I can read a cost table and total the cost of an operation log. (Problems 2, 5, 6, 48)
- [ ] I can count comparisons, slides and lookups so that two choices can be compared deterministically. (Problems 3, 4, 10, 17, 32)
- [ ] I can build a small system on a `Map` or a `Set` and say what I gave up. (Problems 8, 15, 25, 38)
- [ ] I can use an array for position-based features and say when it stops being enough. (Problems 9, 17, 30)
- [ ] I can choose a `Map` instead of a 2D array when the data is sparse. (Problem 19)
- [ ] I can use a sorted array for prefix and range queries. (Problems 14, 22, 33, 34, 39)
- [ ] I can pick between scanning, sorted insertion and a heap for a scheduler. (Problems 27, 31, 32)
- [ ] I can keep two structures in sync with one method and test the invariant. (Problems 8, 16, 18, 24, 42, 46, 49, 50)
- [ ] I can compare eviction policies and build caches that evict by recency or by frequency. (Problems 36, 37, 41)
- [ ] I can pair a queue (expiry order) with a sorted array (rank order). (Problem 47)
- [ ] I can design a rate limiter with per-user state and explain its memory cost. (Problems 25, 38, 43)
- [ ] I can say when the simple array is the right answer because *n* is small. (Problem 23)

## Solutions and Explanations

### Solution 01: Name the Right Structure

```js
const assert = require('node:assert/strict');

// Choice: a Map from need to structure name.
// Why: the question is "which text belongs to this key?", a lookup by key.
// Gave up: nothing important. A Map has no inherited keys such as 'toString'.
const STRUCTURE_FOR_NEED = new Map([
  ['lookup-by-key', 'hash table'],
  ['newest-first', 'stack'],
  ['oldest-first', 'queue'],
  ['smallest-first', 'heap'],
  ['by-position', 'array'],
  ['sorted-range', 'sorted array'],
  ['relationships', 'graph'],
]);

function structureForNeed(need) {
  if (STRUCTURE_FOR_NEED.has(need)) {
    return STRUCTURE_FOR_NEED.get(need);
  }
  return 'unknown';
}

assert.equal(structureForNeed('oldest-first'), 'queue');
assert.equal(structureForNeed('teleport'), 'unknown');
assert.equal(structureForNeed('lookup-by-key'), 'hash table');
assert.equal(structureForNeed('sorted-range'), 'sorted array');
assert.equal(structureForNeed('toString'), 'unknown'); // additional test: an inherited name
assert.equal(structureForNeed(''), 'unknown');
console.log('Solution 01: all tests passed');
```

**Approach:** The task is a lookup by key, so a `Map` is the natural structure. Asking `has` before `get` separates "not in the table" from "in the table", and answering `'unknown'` for a miss keeps the function total. A plain object would also answer `'toString'` with an inherited function, which is why a `Map` is the safer table here.

**Dry run:**

| Call | `has(need)` | Returned |
|---|---|---|
| `structureForNeed('oldest-first')` | true | `'queue'` |
| `structureForNeed('toString')` | false | `'unknown'` |

**Time complexity:** O(1) average. One `has` and at most one `get`.

**Space complexity:** O(1) auxiliary. The seven-entry table has a fixed size.

**Edge cases:** The empty string and inherited names such as `'toString'` are misses.

**Additional test:** `structureForNeed('toString')` returns `'unknown'` (asserted above).

### Solution 02: Read the Cost Table

```js
const assert = require('node:assert/strict');

function costOf(table, structureName, operationName) {
  if (!Object.hasOwn(table, structureName)) {
    return 'unsupported'; // no row for this structure
  }
  const row = table[structureName];
  if (!Object.hasOwn(row, operationName)) {
    return 'unsupported'; // the structure does not offer this operation
  }
  return row[operationName];
}

const table = {
  'dynamic array': { 'add at the front': 'O(n)', 'read by position': 'O(1)' },
  queue: { 'remove the first item': 'O(1)' },
};

assert.equal(costOf(table, 'dynamic array', 'add at the front'), 'O(n)');
assert.equal(costOf(table, 'queue', 'add at the front'), 'unsupported');
assert.equal(costOf(table, 'heap', 'peek'), 'unsupported');
assert.equal(costOf(table, 'constructor', 'peek'), 'unsupported'); // additional test: inherited name
assert.equal(costOf(table, 'queue', 'toString'), 'unsupported');
assert.equal(costOf({}, 'queue', 'remove the first item'), 'unsupported'); // empty table
console.log('Solution 02: all tests passed');
```

**Approach:** There are two lookups, and either can miss, so each gets its own guard. `Object.hasOwn` is true only for entries the object holds itself, so inherited names such as `constructor` and `toString` count as misses. The function never reads a property of something that might be `undefined`, so it cannot crash.

**Dry run:** `costOf(table, 'queue', 'add at the front')`:

| Step | Check | Result |
|---|---|---|
| 1 | `hasOwn(table, 'queue')` | true, so `row` is the queue row |
| 2 | `hasOwn(row, 'add at the front')` | false |
| 3 | | return `'unsupported'` |

**Time complexity:** O(1) average: two property checks and one read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing row, a missing operation, inherited names and an empty table all give `'unsupported'`.

**Additional test:** `costOf(table, 'constructor', 'peek')` returns `'unsupported'` (asserted above).

### Solution 03: Count Scan Comparisons

```js
const assert = require('node:assert/strict');

function countScanComparisons(items, target) {
  let comparisons = 0;
  for (const item of items) {
    comparisons += 1; // one comparison for each item examined
    if (item === target) {
      return comparisons; // stop at the first match
    }
  }
  return comparisons; // a miss examined every item
}

assert.equal(countScanComparisons([4, 8, 6, 9], 6), 3);
assert.equal(countScanComparisons([4, 8, 6, 9], 5), 4);
assert.equal(countScanComparisons([], 1), 0);
assert.equal(countScanComparisons([7], 7), 1); // one item, found at once
assert.equal(countScanComparisons([2, 2, 2], 2), 1); // additional test: the first match stops the scan
console.log('Solution 03: all tests passed');
```

**Approach:** Each pass of the loop examines one item, so add one *before* testing it. If the item matches, the scan stops and the counter already includes this comparison. If the loop ends without a match, every item was examined and the counter equals the length. The counter is the "stopwatch" we use all through this topic: it reports the same value on every machine.

**Dry run:** `countScanComparisons([4, 8, 6, 9], 6)`:

| Item | `comparisons` after adding | Matches 6? |
|---|---|---|
| 4 | 1 | no |
| 8 | 2 | no |
| 6 | 3 | yes, return 3 |

**Time complexity:** O(n), where n is `items.length`. The count itself is at most n.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** An empty array returns 0; a first-item match returns 1; duplicates stop at the first.

**Additional test:** `countScanComparisons([2, 2, 2], 2)` returns `1` (asserted above).

### Solution 04: Array Scan Versus Map Lookup

```js
const assert = require('node:assert/strict');

function compareLookupCosts(ids, queries) {
  const idSet = new Set(ids); // built once; building is not counted
  let arrayComparisons = 0;
  let mapLookups = 0;
  let found = 0;

  for (const query of queries) {
    mapLookups += 1; // the Set answers with one lookup
    if (idSet.has(query)) {
      found += 1;
    }
    for (const id of ids) {
      arrayComparisons += 1; // the array scan examines items one by one
      if (id === query) {
        break;
      }
    }
  }
  return { arrayComparisons, mapLookups, found };
}

assert.deepEqual(compareLookupCosts(['a', 'b', 'c', 'd'], ['d', 'a', 'z']), {
  arrayComparisons: 9,
  mapLookups: 3,
  found: 2,
});
assert.deepEqual(compareLookupCosts([], ['x']), { arrayComparisons: 0, mapLookups: 1, found: 0 });
assert.deepEqual(compareLookupCosts(['a'], []), { arrayComparisons: 0, mapLookups: 0, found: 0 });
assert.deepEqual(compareLookupCosts([10, 20], [20, 20]), { arrayComparisons: 4, mapLookups: 2, found: 2 }); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The two sides are counted separately. The Set side is one lookup per query. The array side repeats the scan of Problem 03 for each query and adds every comparison to one running total. The `found` count comes from the Set, which is the structure that answers "is it there?" cheaply. The totals show the gap: the array's cost grows with `ids.length` for every query, the Set's does not.

**Dry run:** `ids = ['a','b','c','d']`, `queries = ['d','a','z']`:

| Query | In the Set? | Array comparisons for this query | `arrayComparisons` | `mapLookups` | `found` |
|---|---|---|---|---|---|
| `'d'` | yes | 4 | 4 | 1 | 1 |
| `'a'` | yes | 1 | 5 | 2 | 2 |
| `'z'` | no | 4 | 9 | 3 | 2 |

**Time complexity:** O(m * n) for the array side, where n is `ids.length` and m is `queries.length`, and O(n + m) for the Set side including building it.

**Space complexity:** O(n) auxiliary for the Set.

**Edge cases:** Empty `ids` means no comparisons; empty `queries` means all zeros; repeated queries are counted every time.

**Additional test:** `compareLookupCosts([10, 20], [20, 20])` returns 4 comparisons, 2 lookups and 2 found (asserted above).

### Solution 05: Score a Workload

```js
const assert = require('node:assert/strict');

function workloadTotal(stepCosts, operationLog) {
  let total = 0;
  for (const operationName of operationLog) {
    total += stepCosts[operationName]; // each call pays its operation's cost
  }
  return total;
}

assert.equal(workloadTotal({ add: 1, find: 500 }, ['add', 'find', 'add']), 502);
assert.equal(workloadTotal({ add: 1, find: 500 }, []), 0);
assert.equal(workloadTotal({ add: 3, find: 3 }, ['find', 'find', 'find', 'add']), 12);
assert.equal(workloadTotal({ read: 0 }, ['read', 'read']), 0); // additional test: a free operation
console.log('Solution 05: all tests passed');
```

**Approach:** The total is "sum of the cost of every call", so a running total (an accumulator) starts at 0 and grows by the cost of each logged operation. Looking the cost up by operation name uses the object as a lookup table. Calling the same operation twice pays twice, which is exactly why frequent operations dominate the total.

**Dry run:** `stepCosts = { add: 1, find: 500 }`, log `['add', 'find', 'add']`:

| Logged operation | Cost added | `total` |
|---|---|---|
| start | | 0 |
| `'add'` | 1 | 1 |
| `'find'` | 500 | 501 |
| `'add'` | 1 | 502 |

**Time complexity:** O(m), where m is the length of the log.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty log gives 0; an operation that costs 0 adds nothing.

**Additional test:** `workloadTotal({ read: 0 }, ['read', 'read'])` returns `0` (asserted above).

### Solution 06: Pick the Cheaper Structure

```js
const assert = require('node:assert/strict');

function totalStepsFor(stepCosts, operationLog) {
  let total = 0;
  for (const operationName of operationLog) {
    total += stepCosts[operationName];
  }
  return total;
}

function cheaperStructure(candidates, operationLog) {
  let bestName = null;
  let bestTotal = Infinity;
  for (const name of Object.keys(candidates)) {
    const total = totalStepsFor(candidates[name], operationLog);
    if (total < bestTotal) {
      // strictly smaller: on a tie the earlier candidate stays
      bestName = name;
      bestTotal = total;
    }
  }
  return bestName;
}

const candidates = {
  'unsorted array': { add: 1, find: 500 },
  'hash table': { add: 3, find: 3 },
};

assert.equal(cheaperStructure(candidates, ['add', 'add', 'add', 'find']), 'hash table');
assert.equal(cheaperStructure(candidates, ['add', 'add', 'add']), 'unsorted array');
assert.equal(cheaperStructure(candidates, []), 'unsorted array'); // all totals are 0: the first wins
const three = { ...candidates, 'sorted array': { add: 500, find: 10 } };
assert.equal(cheaperStructure(three, ['find', 'find', 'find']), 'hash table'); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** One total per candidate (reusing `totalStepsFor`), keeping the smallest. Starting from `Infinity` means the first real total always becomes the best. Using `<` instead of `<=` keeps the earlier candidate when totals tie, which is the rule the problem states. The point of the exercise is the result: the winner depends on the log, not on the structure alone.

**Dry run:** log `['add', 'add', 'add', 'find']`:

| Candidate | `total` | `bestTotal` after | `bestName` after |
|---|---|---|---|
| start | | `Infinity` | `null` |
| `'unsorted array'` | 3 + 500 = 503 | 503 | `'unsorted array'` |
| `'hash table'` | 9 + 3 = 12 | 12 | `'hash table'` |

**Time complexity:** O(c * m), where c is the number of candidates and m is the log length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty log makes all totals 0 and the first candidate wins; a single candidate is returned as is.

**Additional test:** With three candidates and three `find` calls, the hash table wins (asserted above).

### Solution 07: Object or Map for Keys

```js
const assert = require('node:assert/strict');

function objectVersusMap(keys) {
  const plain = {};
  const map = new Map();
  for (const key of keys) {
    plain[key] = true; // the key is turned into a string
    map.set(key, true); // the key is kept exactly as given
  }
  return {
    objectOrder: Object.keys(plain),
    mapOrder: [...map.keys()],
    objectCount: Object.keys(plain).length,
    mapCount: map.size,
  };
}

assert.deepEqual(objectVersusMap(['b', 10, 'a', 2, '2']), {
  objectOrder: ['2', '10', 'b', 'a'],
  mapOrder: ['b', 10, 'a', 2, '2'],
  objectCount: 4,
  mapCount: 5,
});
assert.deepEqual(objectVersusMap([]), { objectOrder: [], mapOrder: [], objectCount: 0, mapCount: 0 });
assert.deepEqual(objectVersusMap(['x', '1', 'x']), {
  objectOrder: ['1', 'x'],
  mapOrder: ['x', '1'],
  objectCount: 2,
  mapCount: 2,
}); // additional test: a repeated key counts once in both
console.log('Solution 07: all tests passed');
```

**Approach:** Run the same insertions into both structures and read them back. The object converts each key to a string (`2` becomes `'2'`), so `2` and `'2'` land in one slot, and when listing it puts integer-like keys first in ascending numeric order. The Map compares keys by identity of value, so `2` and `'2'` stay separate, and it lists keys in the order they were first inserted. Choose a `Map` when keys may be numbers or objects, or when insertion order matters.

**Dry run:** keys `['b', 10, 'a', 2, '2']`:

| Key | Object holds (before listing) | Map holds |
|---|---|---|
| `'b'` | `b` | `'b'` |
| `10` | `b, 10` | `'b', 10` |
| `'a'` | `b, 10, a` | `'b', 10, 'a'` |
| `2` | `b, 10, a, 2` | `'b', 10, 'a', 2` |
| `'2'` | same entry as `2`: still 4 keys | 5 keys |

Listing the object puts `'2'` and `'10'` first: `['2', '10', 'b', 'a']`.

**Time complexity:** O(n) for the loop, where n is `keys.length` (plus the engine's own work to list the object's keys in order).

**Space complexity:** O(n) auxiliary for the two structures.

**Edge cases:** An empty array gives empty lists; a repeated key is stored once in both.

**Additional test:** `['x', '1', 'x']` lists `['1', 'x']` for the object and `['x', '1']` for the Map (asserted above).

### Solution 08: Look Up Both Ways

```js
const assert = require('node:assert/strict');

// Choice: two Maps, sku -> name and name -> sku.
// Why: a Map finds a value only by its key, and the shop asks in both directions.
// Cost: O(1) average for every method. Gave up: memory (every product is stored twice) and
//       the burden of keeping the two maps in step.
class ProductIndex {
  constructor() {
    this.nameBySku = new Map();
    this.skuByName = new Map();
  }

  add(sku, name) {
    if (this.nameBySku.has(sku) || this.skuByName.has(name)) {
      return false; // check both maps before changing either
    }
    this.nameBySku.set(sku, name);
    this.skuByName.set(name, sku);
    return true;
  }

  nameOf(sku) {
    return this.nameBySku.get(sku);
  }

  skuOf(name) {
    return this.skuByName.get(name);
  }

  remove(sku) {
    if (!this.nameBySku.has(sku)) {
      return false;
    }
    const name = this.nameBySku.get(sku); // read it before the entry disappears
    this.nameBySku.delete(sku);
    this.skuByName.delete(name);
    return true;
  }

  count() {
    return this.nameBySku.size;
  }
}

const index = new ProductIndex();
assert.equal(index.add('A1', 'bolt'), true);
assert.equal(index.add('B2', 'nut'), true);
assert.equal(index.skuOf('nut'), 'B2');
assert.equal(index.nameOf('A1'), 'bolt');
assert.equal(index.add('C3', 'bolt'), false); // the name is taken
assert.equal(index.add('A1', 'screw'), false); // the sku is taken
assert.equal(index.remove('A1'), true);
assert.equal(index.skuOf('bolt'), undefined);
assert.equal(index.nameOf('A1'), undefined);
assert.equal(index.remove('A1'), false);
assert.equal(index.count(), 1);
assert.equal(index.add('C3', 'bolt'), true); // additional test: a freed name can be used again
assert.equal(index.nameBySku.size, index.skuByName.size); // the two maps agree
console.log('Solution 08: all tests passed');
```

**Approach:** One `Map` can only be searched by its keys, so two questions with different keys need two maps. The only danger is that they drift: `add` must refuse when **either** key is taken (otherwise one map would hold a product the other does not), and `remove` must delete from both, reading the name first because the entry disappears from the first map. The last assertion is the invariant check: both maps always have the same size.

**Dry run:**

| Call | `nameBySku` | `skuByName` | Returned |
|---|---|---|---|
| `add('A1', 'bolt')` | `A1 -> bolt` | `bolt -> A1` | `true` |
| `add('B2', 'nut')` | adds `B2 -> nut` | adds `nut -> B2` | `true` |
| `add('C3', 'bolt')` | unchanged | unchanged | `false` (name used) |
| `remove('A1')` | `B2 -> nut` | `nut -> B2` | `true` |

**Time complexity:** O(1) average per method.

**Space complexity:** O(p) total for p products (two entries each).

**Edge cases:** A taken SKU or name refuses the whole `add`; removing an unknown SKU returns `false`.

**Additional test:** After `A1` is removed, the name `'bolt'` can be added again under `C3` (asserted above).

### Solution 09: Browser Tabs by Position

```js
const assert = require('node:assert/strict');

// Choice: a plain array of titles.
// Why: every operation is "by position" (tab 3, close tab 2), which an array reads in O(1).
// Cost: O(1) to open, O(1) to read, O(n) to close (later tabs slide left); n is the tab count.
// Gave up: nothing important at this size; a person opens dozens of tabs, not millions.
class TabStrip {
  constructor() {
    this.titles = [];
  }

  open(title) {
    this.titles.push(title);
    return this.titles.length - 1;
  }

  isValidIndex(index) {
    return Number.isInteger(index) && index >= 0 && index < this.titles.length;
  }

  titleAt(index) {
    return this.isValidIndex(index) ? this.titles[index] : undefined;
  }

  close(index) {
    if (!this.isValidIndex(index)) {
      return undefined;
    }
    return this.titles.splice(index, 1)[0]; // splice returns the removed items in an array
  }

  count() {
    return this.titles.length;
  }
}

const tabs = new TabStrip();
assert.equal(tabs.open('news'), 0);
assert.equal(tabs.open('mail'), 1);
assert.equal(tabs.open('maps'), 2);
assert.equal(tabs.close(1), 'mail');
assert.equal(tabs.titleAt(1), 'maps');
assert.equal(tabs.titleAt(5), undefined);
assert.equal(tabs.close(-1), undefined); // additional test: invalid indexes change nothing
assert.equal(tabs.close(1.5), undefined);
assert.equal(tabs.close(2), undefined);
assert.equal(tabs.count(), 2);
console.log('Solution 09: all tests passed');
```

**Approach:** Because the operations address tabs by number, an array is the natural fit: `titles[index]` is one step. A small `isValidIndex` check is shared by `titleAt` and `close`, so there is only one place to get bounds wrong (it rejects negatives, fractions and indexes past the end). `splice(index, 1)` removes the tab and slides later tabs left, an O(n) step we accept because *n* is tiny.

**Dry run:** after three `open` calls the array is `['news', 'mail', 'maps']`:

| Call | Valid index? | `titles` afterwards | Returned |
|---|---|---|---|
| `close(1)` | yes | `['news', 'maps']` | `'mail'` |
| `titleAt(1)` | yes | unchanged | `'maps'` |
| `titleAt(5)` | no | unchanged | `undefined` |

**Time complexity:** O(1) for `open`, `titleAt` and `count`; O(n) for `close`, where n is the number of open tabs.

**Space complexity:** O(n) total; O(1) auxiliary per call.

**Edge cases:** Negative, fractional and too-large indexes return `undefined` and change nothing.

**Additional test:** `close(-1)`, `close(1.5)` and `close(2)` (past the end) all return `undefined` (asserted above).

### Solution 10: Unique Visitors: Count the Checks

```js
const assert = require('node:assert/strict');

function countUniqueVisitors(visitorIds) {
  const seen = []; // the array way
  const seenSet = new Set(); // the Set way
  let arrayChecks = 0;
  let setChecks = 0;

  for (const id of visitorIds) {
    setChecks += 1; // one has/add decision for the Set
    seenSet.add(id);

    let alreadySeen = false;
    for (const earlier of seen) {
      arrayChecks += 1; // one comparison per earlier id examined
      if (earlier === id) {
        alreadySeen = true;
        break;
      }
    }
    if (!alreadySeen) {
      seen.push(id);
    }
  }
  return { unique: seen.length, arrayChecks, setChecks };
}

assert.deepEqual(countUniqueVisitors(['a', 'b', 'a', 'c', 'b']), { unique: 3, arrayChecks: 6, setChecks: 5 });
assert.deepEqual(countUniqueVisitors([]), { unique: 0, arrayChecks: 0, setChecks: 0 });
assert.deepEqual(countUniqueVisitors(['x', 'x', 'x']), { unique: 1, arrayChecks: 2, setChecks: 3 }); // additional test
assert.equal(countUniqueVisitors(['p', 'q', 'p']).unique, new Set(['p', 'q', 'p']).size); // both ways agree
console.log('Solution 10: all tests passed');
```

**Approach:** Both ways run side by side for every id. The Set side is one decision per id. The array side compares the id with every earlier unique id until it finds a match, so its cost grows as the list of unique ids grows: for *n* ids with *u* unique, up to about n * u comparisons. Both ways give the same unique count, which the last assertion confirms; only the cost differs.

**Dry run:** `['a', 'b', 'a', 'c', 'b']`:

| Id | `seen` before | Array checks this id | `arrayChecks` | `setChecks` | `seen` after |
|---|---|---|---|---|---|
| `a` | `[]` | 0 | 0 | 1 | `[a]` |
| `b` | `[a]` | 1 | 1 | 2 | `[a, b]` |
| `a` | `[a, b]` | 1 (match) | 2 | 3 | `[a, b]` |
| `c` | `[a, b]` | 2 | 4 | 4 | `[a, b, c]` |
| `b` | `[a, b, c]` | 2 (match) | 6 | 5 | `[a, b, c]` |

**Time complexity:** O(n * u) for the array side, where n is the number of ids and u the number of unique ids; O(n) for the Set side.

**Space complexity:** O(u) auxiliary for each structure.

**Edge cases:** An empty list gives zeros; a first-ever id costs the array nothing to check.

**Additional test:** `['x', 'x', 'x']` gives 1 unique, 2 array checks and 3 Set checks (asserted above).

### Solution 11: Read-Heavy or Write-Heavy

```js
const assert = require('node:assert/strict');

const READ_OPERATIONS = new Set(['get', 'has', 'find', 'list']);

function classifyWorkload(operationLog) {
  const total = operationLog.length;
  if (total === 0) {
    return 'balanced';
  }
  let reads = 0;
  for (const name of operationLog) {
    if (READ_OPERATIONS.has(name)) {
      reads += 1;
    }
  }
  const writes = total - reads;
  // whole-number comparison: reads / total >= 7 / 10 is the same as reads * 10 >= total * 7
  if (reads * 10 >= total * 7) {
    return 'read-heavy';
  }
  if (writes * 10 >= total * 7) {
    return 'write-heavy';
  }
  return 'balanced';
}

assert.equal(classifyWorkload(['get', 'get', 'get', 'find', 'add']), 'read-heavy');
assert.equal(classifyWorkload(['add', 'remove', 'add', 'get']), 'write-heavy');
assert.equal(classifyWorkload(['get', 'add']), 'balanced');
assert.equal(classifyWorkload([]), 'balanced');
const exactlySeventy = ['get', 'get', 'has', 'list', 'find', 'get', 'get', 'add', 'add', 'update'];
assert.equal(classifyWorkload(exactlySeventy), 'read-heavy'); // additional test: exactly 70% counts
console.log('Solution 11: all tests passed');
```

**Approach:** Count the reads with a `Set` of read names; everything else is a write. Comparing `reads * 10` with `total * 7` avoids decimal arithmetic, so a log that is exactly 70% reads is classified without a rounding surprise. Both heavy labels cannot be true together (70% plus 70% is more than 100%), so checking reads first is safe. The label is the first thing to know when choosing: read-heavy workloads favour structures with cheap lookups, write-heavy ones favour cheap inserts.

**Dry run:** `['add', 'remove', 'add', 'get']`:

| Step | `reads` | `total` | `reads * 10 >= total * 7`? | `writes * 10 >= total * 7`? | Result |
|---|---|---|---|---|---|
| after counting | 1 | 4 | 10 >= 28: no | 30 >= 28: yes | `'write-heavy'` |

**Time complexity:** O(m), where m is the log length.

**Space complexity:** O(1) auxiliary (the read set has four fixed names).

**Edge cases:** An empty log is balanced; a one-item log is read-heavy or write-heavy (100%).

**Additional test:** 7 reads in 10 operations is read-heavy (asserted above).

### Solution 12: Leaderboard Rank by Counting

```js
const assert = require('node:assert/strict');

function rankOf(scores, playerScore) {
  let higher = 0;
  for (const score of scores) {
    if (score > playerScore) {
      higher += 1; // only strictly higher scores push the player down
    }
  }
  return higher + 1;
}

const scores = [50, 80, 80, 20];
assert.equal(rankOf(scores, 80), 1);
assert.equal(rankOf(scores, 50), 3);
assert.equal(rankOf(scores, 20), 4);
assert.equal(rankOf([], 10), 1);
assert.equal(rankOf(scores, 60), 3); // additional test: a score that is not in the list
assert.deepEqual(scores, [50, 80, 80, 20]); // the input was not changed or sorted
console.log('Solution 12: all tests passed');
```

**Approach:** The rank is defined by how many scores are strictly higher, so one pass with a counter is enough and nothing needs sorting. Ties are not counted, so equal scores share a rank. The price is that **every** rank question scans all *n* scores; with many questions and few changes, a sorted structure (Problem 26) answers faster.

**Dry run:** `rankOf([50, 80, 80, 20], 50)`:

| Score | `score > 50`? | `higher` |
|---|---|---|
| 50 | no | 0 |
| 80 | yes | 1 |
| 80 | yes | 2 |
| 20 | no | 2 |

The function returns `2 + 1 = 3`.

**Time complexity:** O(n) per question, where n is `scores.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No scores gives rank 1; a player tied with the best has rank 1; a score absent from the list still gets a rank.

**Additional test:** `rankOf(scores, 60)` is `3` because two scores (80 and 80) beat it (asserted above).

### Solution 13: Matrix or List by Cell Count

```js
const assert = require('node:assert/strict');

function cheaperGraphStorage(vertexCount, edgeCount, isDirected) {
  const matrixCells = vertexCount * vertexCount;
  // one list per vertex, plus one entry per edge direction stored
  const edgeEntries = isDirected ? edgeCount : 2 * edgeCount;
  const listCells = vertexCount + edgeEntries;
  return matrixCells < listCells ? 'matrix' : 'list'; // a tie goes to the list
}

assert.equal(cheaperGraphStorage(5, 4, false), 'list');
assert.equal(cheaperGraphStorage(3, 9, true), 'matrix');
assert.equal(cheaperGraphStorage(1, 0, false), 'list'); // tie: 1 cell against 1 cell
assert.equal(cheaperGraphStorage(4, 10, false), 'matrix'); // additional test: every possible undirected edge: 16 cells against 24
console.log('Solution 13: all tests passed');
```

**Approach:** Count the cells each representation needs and compare. The matrix always costs `V * V`, however few edges exist. The list costs one entry per vertex plus one per stored edge direction, so it grows with the number of edges. Sparse graphs (few edges) favour the list; very dense graphs close the gap, and a matrix then also answers "is there an edge from *u* to *v*?" in O(1). Memory is one factor; the query mix (the totals of Problems 5 and 6) is the other.

**Dry run:** `cheaperGraphStorage(5, 4, false)` and `cheaperGraphStorage(3, 9, true)`:

| Call | `matrixCells` | `edgeEntries` | `listCells` | Answer |
|---|---|---|---|---|
| `(5, 4, false)` | 25 | 8 | 13 | `'list'` |
| `(3, 9, true)` | 9 | 9 | 12 | `'matrix'` |

**Time complexity:** O(1). A few multiplications.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One vertex and no edges is a tie (1 against 1) and returns `'list'`.

**Additional test:** `(4, 10, false)`, a graph with every possible undirected edge (self-loops included), gives matrix 16 cells against list 4 + 20 = 24, so `'matrix'` (asserted above).

### Solution 14: Stop Early in Sorted Data

```js
const assert = require('node:assert/strict');

function scanSortedForValue(sortedNumbers, target) {
  let looked = 0;
  for (const number of sortedNumbers) {
    looked += 1; // count the number before deciding anything about it
    if (number === target) {
      return { found: true, looked };
    }
    if (number > target) {
      // the data is ascending, so every later number is at least as large: no match can follow
      return { found: false, looked };
    }
  }
  return { found: false, looked };
}

assert.deepEqual(scanSortedForValue([2, 4, 6, 8], 5), { found: false, looked: 3 });
assert.deepEqual(scanSortedForValue([2, 4, 6, 8], 8), { found: true, looked: 4 });
assert.deepEqual(scanSortedForValue([], 3), { found: false, looked: 0 });
assert.deepEqual(scanSortedForValue([2, 4, 6, 8], 1), { found: false, looked: 1 });
assert.deepEqual(scanSortedForValue([2, 4, 6, 8], 9), { found: false, looked: 4 }); // additional test: past the end
console.log('Solution 14: all tests passed');
```

**Approach:** Sortedness is information. When the scan meets a number larger than the target, every later number is at least that large, so the target cannot be further along and the scan can stop. Matches still end the scan at once. Only a target larger than everything forces a look at all items. For an **unsorted** array a miss always costs *n* looks, so the sorted layout makes failed searches cheaper on average (and the halving search of Phase 6 makes both outcomes cheaper still).

**Dry run:** `scanSortedForValue([2, 4, 6, 8], 5)`:

| `number` | `looked` | Equal to 5? | Greater than 5? | Action |
|---|---|---|---|---|
| 2 | 1 | no | no | continue |
| 4 | 2 | no | no | continue |
| 6 | 3 | no | yes | return `{ found: false, looked: 3 }` |

**Time complexity:** O(n) worst case, where n is the array length (a target larger than every item), but often much less on a miss.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array looks at nothing; a target smaller than the first item looks at exactly one number.

**Additional test:** Target `9` is larger than every number, so all 4 are looked at (asserted above).

### Solution 15: Bag That Counts Duplicates

```js
const assert = require('node:assert/strict');

// Choice: a Map from item to the number of copies.
// Why: items repeat and we ask "how many copies of X?", a lookup by key. A Set cannot hold copies,
//      and an array would scan every slot to count one item.
// Cost: O(1) average for add, remove and count; O(d) for size, where d is the number of distinct items.
// Gave up: an O(1) size(). We derive the total instead of storing a second copy that could drift.
class Bag {
  constructor() {
    this.counts = new Map();
  }

  add(item) {
    this.counts.set(item, this.count(item) + 1);
  }

  remove(item) {
    const copies = this.count(item);
    if (copies === 0) {
      return false;
    }
    if (copies === 1) {
      this.counts.delete(item); // never keep an entry with a count of 0
    } else {
      this.counts.set(item, copies - 1);
    }
    return true;
  }

  count(item) {
    return this.counts.has(item) ? this.counts.get(item) : 0;
  }

  size() {
    let total = 0;
    for (const copies of this.counts.values()) {
      total += copies;
    }
    return total;
  }

  distinct() {
    return this.counts.size;
  }
}

const bag = new Bag();
bag.add('apple');
bag.add('apple');
bag.add('pear');
assert.equal(bag.count('apple'), 2);
assert.equal(bag.size(), 3);
assert.equal(bag.distinct(), 2);
assert.equal(bag.remove('apple'), true);
assert.equal(bag.count('apple'), 1);
assert.equal(bag.remove('kiwi'), false);
assert.equal(bag.remove('pear'), true);
assert.equal(bag.distinct(), 1);
assert.equal(bag.count('pear'), 0);
assert.equal(bag.remove('pear'), false); // additional test: nothing left to remove
assert.equal(new Bag().size(), 0);
console.log('Solution 15: all tests passed');
```

**Approach:** The only fact worth remembering about each item is how many copies there are, so the `Map` holds a number per item. A missing item has zero copies, so `count` hides the "not present" case, and `add` can always write `count + 1`. Removing the last copy deletes the entry, so `distinct()` is simply the Map's size and no zero-count entries pile up. `size()` adds up the counts when asked. Keeping a running total in a second variable would be faster, but it is one more thing that can drift out of step (the lesson's invariant idea), so this version derives it.

**Dry run:**

| Call | `counts` afterwards | Returned |
|---|---|---|
| `add('apple')` twice, `add('pear')` | `apple: 2, pear: 1` | |
| `remove('apple')` | `apple: 1, pear: 1` | `true` |
| `remove('kiwi')` | unchanged | `false` |
| `remove('pear')` | `apple: 1` (the pear entry is deleted) | `true` |

**Time complexity:** O(1) average for `add`, `remove`, `count` and `distinct`; O(d) for `size`.

**Space complexity:** O(d) total.

**Edge cases:** Removing from an empty bag returns `false`; a removed-out item leaves no entry behind.

**Additional test:** Removing the already-removed `'pear'` returns `false`, and an empty bag has size 0 (asserted above).

### Solution 16: Drop the Repeats and Report Where

```js
const assert = require('node:assert/strict');

function dropRepeats(items) {
  const seen = new Set(); // answers "seen before?" in O(1) average
  const kept = []; // keeps the first occurrences in arrival order
  const droppedIndexes = []; // remembers where the repeats were
  for (let index = 0; index < items.length; index += 1) {
    const item = items[index];
    if (seen.has(item)) {
      droppedIndexes.push(index);
    } else {
      seen.add(item);
      kept.push(item);
    }
  }
  return { kept, droppedIndexes };
}

assert.deepEqual(dropRepeats([3, 1, 3, 2, 1]), { kept: [3, 1, 2], droppedIndexes: [2, 4] });
assert.deepEqual(dropRepeats([]), { kept: [], droppedIndexes: [] });
assert.deepEqual(dropRepeats([0, '', 0, '']), { kept: [0, ''], droppedIndexes: [2, 3] }); // additional test: falsy items
assert.deepEqual(dropRepeats(['x']), { kept: ['x'], droppedIndexes: [] });
console.log('Solution 16: all tests passed');
```

**Approach:** The task has two needs: a fast "seen before?" answer (a `Set`) and an ordered record of what was kept and where repeats occurred (arrays). Each structure does the one job it is good at. `[...new Set(items)]` would give `kept` in one line, but it cannot tell you the indexes of the dropped items, which is why this version loops with an index. The `Set` and the `kept` array always hold the same items, so they cannot drift.

**Dry run:** `[3, 1, 3, 2, 1]`:

| `index` | `item` | In `seen`? | `kept` | `droppedIndexes` |
|---|---|---|---|---|
| 0 | 3 | no | `[3]` | `[]` |
| 1 | 1 | no | `[3, 1]` | `[]` |
| 2 | 3 | yes | `[3, 1]` | `[2]` |
| 3 | 2 | no | `[3, 1, 2]` | `[2]` |
| 4 | 1 | yes | `[3, 1, 2]` | `[2, 4]` |

**Time complexity:** O(n) average, where n is `items.length`.

**Space complexity:** O(n) auxiliary for the Set and the two result arrays.

**Edge cases:** An empty array gives two empty arrays; `0` and `''` are real items and are handled like any other.

**Additional test:** `[0, '', 0, '']` keeps `[0, '']` and drops indexes 2 and 3 (asserted above).

### Solution 17: Where Does a Late Event Go

```js
const assert = require('node:assert/strict');

function insertionSpot(times, newTime) {
  let index = times.length; // the new event goes just past the last one unless something later is found
  let looked = 0;
  while (index > 0) {
    looked += 1; // one existing event compared with the new time
    if (times[index - 1] <= newTime) {
      break; // this event is not later: the new event goes right after it
    }
    index -= 1; // it is later: step left
  }
  return { index, looked };
}

const times = [1, 3, 5, 8];
assert.deepEqual(insertionSpot(times, 9), { index: 4, looked: 1 });
assert.deepEqual(insertionSpot(times, 6), { index: 3, looked: 2 });
assert.deepEqual(insertionSpot(times, 0), { index: 0, looked: 4 });
assert.deepEqual(insertionSpot(times, 5), { index: 3, looked: 2 }); // additional test: a tie goes after the equal event
assert.deepEqual(insertionSpot([], 4), { index: 0, looked: 0 });
assert.deepEqual(times, [1, 3, 5, 8]); // the input was not changed
console.log('Solution 17: all tests passed');
```

**Approach:** The timeline is sorted, and events are nearly in order, so the right spot is almost always near the end. Scanning from the end stops after a look or two for typical arrivals (cost close to O(1)), and only a very late event walks far (cost grows with how late it is). Scanning from the front would examine nearly every event for a typical arrival. Stopping at `<=` places a new event after existing events with the same time, which keeps arrival order among ties. This is "insert at the right place in a sorted array" with the scan direction chosen to match the data.

**Dry run:** `insertionSpot([1, 3, 5, 8], 6)`:

| `index` | `looked` | Event `times[index - 1]` | `<= 6`? | Action |
|---|---|---|---|---|
| 4 | 1 | 8 | no | `index` becomes 3 |
| 3 | 2 | 5 | yes | stop |

The function returns `{ index: 3, looked: 2 }`.

**Time complexity:** O(k), where k is the number of events later than the new one; O(n) in the worst case for n events, but about O(1) for nearly sorted arrivals.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty timeline gives index 0 with no looks; a time earlier than all events looks at every one; equal times go after the existing equal events.

**Additional test:** Inserting `5` into `[1, 3, 5, 8]` gives index 3, after the existing 5 (asserted above).

### Solution 18: Fix the Drifting Counter

```js
const assert = require('node:assert/strict');

// Choice: ask the Set for its size instead of keeping a second counter.
// Why: a fact stored in two places can disagree; a Set always knows its own size.
// Cost: O(1) per call. Gave up: nothing.
class TagSet {
  constructor() {
    this.tags = new Set();
  }

  add(tag) {
    this.tags.add(tag); // adding an existing tag changes nothing
  }

  remove(tag) {
    this.tags.delete(tag); // removing a missing tag changes nothing
  }

  count() {
    return this.tags.size;
  }
}

const tags = new TagSet();
tags.add('a');
tags.add('a');
assert.equal(tags.count(), 1);

const empty = new TagSet();
empty.remove('zzz');
assert.equal(empty.count(), 0);

tags.add('b');
tags.remove('a');
assert.equal(tags.count(), 1); // additional test: add, add, add, remove
tags.remove('a');
assert.equal(tags.count(), 1);
console.log('Solution 18: all tests passed');
```

**Approach:** The buggy class stored the number of tags twice: once implicitly in the Set and once in `storedCount`. Every method had to keep both correct, and two of them did not. The cure is a single source of truth: delete the stored counter and ask the Set. This is the simplest form of the invariant idea of the lesson: if a value can be *derived* from a structure you already have, derive it instead of storing a second copy.

**Dry run:** the buggy class against the fixed one:

| Call | Buggy `storedCount` | Set contents | Fixed `count()` |
|---|---|---|---|
| `add('a')` | 1 | `{a}` | 1 |
| `add('a')` | 2 (wrong) | `{a}` | 1 |
| fresh set, `remove('zzz')` | -1 (wrong) | `{}` | 0 |

**Time complexity:** O(1) average for each method.

**Space complexity:** O(t) total for t distinct tags; O(1) auxiliary per call.

**Edge cases:** Duplicate adds and removing a missing tag never change the count.

**Additional test:** Removing `'a'` twice only changes the count once (asserted above).

### Solution 19: Seats on a Sparse Grid

```js
const assert = require('node:assert/strict');

// Choice: a Map from a "row,col" string to the name of the person who reserved the seat.
// Why: a hall has a million seats and a handful of reservations, so we store only what exists
//      (a 2D array would allocate a million cells). The comma keeps keys unique: without it,
//      row 1 column 23 and row 12 column 3 would both be '123'.
// Cost: O(1) average per call; memory is proportional to the reserved seats.
// Gave up: nothing for sparse data. For a full hall, a 2D array would be simpler and faster.
class SeatChart {
  constructor(rows, cols) {
    this.rows = rows;
    this.cols = cols;
    this.reserved = new Map();
  }

  isValid(row, col) {
    return Number.isInteger(row) && Number.isInteger(col) && row >= 0 && row < this.rows && col >= 0 && col < this.cols;
  }

  keyFor(row, col) {
    return row + ',' + col;
  }

  reserve(row, col, name) {
    if (!this.isValid(row, col)) {
      return false;
    }
    const key = this.keyFor(row, col);
    if (this.reserved.has(key)) {
      return false;
    }
    this.reserved.set(key, name);
    return true;
  }

  nameAt(row, col) {
    return this.isValid(row, col) ? this.reserved.get(this.keyFor(row, col)) : undefined;
  }

  release(row, col) {
    return this.isValid(row, col) ? this.reserved.delete(this.keyFor(row, col)) : false;
  }

  reservedCount() {
    return this.reserved.size;
  }
}

const chart = new SeatChart(1000, 1000);
assert.equal(chart.reserve(3, 7, 'ann'), true);
assert.equal(chart.reserve(3, 7, 'bob'), false);
assert.equal(chart.nameAt(3, 7), 'ann');
assert.equal(chart.reserve(1000, 0, 'x'), false);
assert.equal(chart.reserve(-1, 0, 'x'), false);
assert.equal(chart.reserve(1.5, 0, 'x'), false);
assert.equal(chart.reserve(1, 23, 'p'), true); // additional test: these two must not collide
assert.equal(chart.reserve(12, 3, 'q'), true);
assert.equal(chart.nameAt(1, 23), 'p');
assert.equal(chart.nameAt(12, 3), 'q');
assert.equal(chart.release(3, 7), true);
assert.equal(chart.release(3, 7), false);
assert.equal(chart.reservedCount(), 2);
console.log('Solution 19: all tests passed');
```

**Approach:** The data is sparse, so only reserved seats are stored. A `Map` needs one key per seat, and a string built from the row, a separator and the column is unique for each pair. `isValid` is checked first in every method, so out-of-range or fractional positions can never create entries or crash. `Map.delete` already returns `true` or `false`, which is exactly what `release` reports. Compare with a 2D array of 1,000 by 1,000: a million cells for a few reservations, against one entry per reservation here.

**Dry run:** `reserve(3, 7, 'ann')` then a second reservation of the same seat:

| Call | `isValid` | Key | Seat already in the Map? | Returned |
|---|---|---|---|---|
| `reserve(3, 7, 'ann')` | yes | `'3,7'` | no: set it | `true` |
| `reserve(3, 7, 'bob')` | yes | `'3,7'` | yes | `false` |
| `reserve(1000, 0, 'x')` | no (row 1000 is not below 1000) | | | `false` |

**Time complexity:** O(1) average per call.

**Space complexity:** O(r) total for r reserved seats.

**Edge cases:** Negative, fractional and too-large positions are refused or ignored; releasing an unreserved seat returns `false`.

**Additional test:** Seats `(1, 23)` and `(12, 3)` get different keys (`'1,23'` and `'12,3'`) and both can be reserved (asserted above).

### Solution 20: Same Commands, Three Containers

```js
const assert = require('node:assert/strict');

function replayThreeWays(commands) {
  const stackItems = [];
  const queueItems = [];
  const bagItems = [];
  let frontIndex = 0; // the queue's front moves instead of sliding items
  const removed = { stack: [], queue: [], minFirst: [] };

  for (const command of commands) {
    if (command === 'remove') {
      removed.stack.push(stackItems.pop()); // newest

      removed.queue.push(queueItems[frontIndex]); // oldest
      frontIndex += 1;

      let smallestIndex = 0; // smallest: scan for it, then take it out
      for (let index = 1; index < bagItems.length; index += 1) {
        if (bagItems[index] < bagItems[smallestIndex]) {
          smallestIndex = index;
        }
      }
      removed.minFirst.push(bagItems.splice(smallestIndex, 1)[0]);
    } else {
      const number = Number(command.slice(4)); // the text after 'add '
      stackItems.push(number);
      queueItems.push(number);
      bagItems.push(number);
    }
  }
  return removed;
}

assert.deepEqual(replayThreeWays(['add 5', 'remove', 'add 4', 'add 6', 'remove']), {
  stack: [5, 6],
  queue: [5, 4],
  minFirst: [5, 4],
});
assert.deepEqual(replayThreeWays(['add 3', 'add 1', 'add 2', 'remove', 'remove', 'remove']), {
  stack: [2, 1, 3],
  queue: [3, 1, 2],
  minFirst: [1, 2, 3],
});
assert.deepEqual(replayThreeWays([]), { stack: [], queue: [], minFirst: [] });
assert.deepEqual(replayThreeWays(['add 7', 'remove']), { stack: [7], queue: [7], minFirst: [7] }); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** One list of commands drives three containers that differ only in *which item* `remove` picks. The stack takes the end (newest). The queue takes the item at a front index that moves forward (oldest). The smallest-first container scans for the smallest and removes it. Comparing the three outputs on the same input is the quickest way to feel what "newest first", "oldest first" and "smallest first" mean.

**Dry run:** `['add 3', 'add 1', 'add 2', 'remove', 'remove', 'remove']`:

| After | `stackItems` | `queueItems` (front index) | `bagItems` | Removed this step (stack, queue, min) |
|---|---|---|---|---|
| three adds | `[3, 1, 2]` | `[3, 1, 2]` (0) | `[3, 1, 2]` | |
| remove 1 | `[3, 1]` | (1) | `[3, 2]` | 2, 3, 1 |
| remove 2 | `[3]` | (2) | `[3]` | 1, 1, 2 |
| remove 3 | `[]` | (3) | `[]` | 3, 2, 3 |

**Time complexity:** O(c * n) in the worst case, where c is the number of commands and n the items held: the smallest-first scan is the slow part.

**Space complexity:** O(a) auxiliary, where a is the number of `add` commands.

**Edge cases:** No commands gives three empty arrays; a single add and remove returns the same number from all three.

**Additional test:** `['add 7', 'remove']` returns `7` from every container (asserted above).

### Solution 21: Needs Profile to Structure

```js
const assert = require('node:assert/strict');

function suggestStructures(needs) {
  // the two special pairs are checked first: they need a combination, not a single structure
  if (needs.lookupByKey && needs.oldestFirst) {
    return ['hash table + usage order'];
  }
  if (needs.lookupByKey && needs.byPosition) {
    return ['hash table + array'];
  }
  const rules = [
    ['lookupByKey', 'hash table'],
    ['sortedOrder', 'sorted array'],
    ['smallestFirst', 'heap'],
    ['newestFirst', 'stack'],
    ['oldestFirst', 'queue'],
    ['byPosition', 'array'],
  ];
  const suggestions = [];
  for (const [field, structure] of rules) {
    if (needs[field] === true) {
      suggestions.push(structure);
    }
  }
  return suggestions.length === 0 ? ['array'] : suggestions;
}

assert.deepEqual(suggestStructures({ lookupByKey: true, oldestFirst: true }), ['hash table + usage order']);
assert.deepEqual(suggestStructures({ smallestFirst: true, lookupByKey: true }), ['hash table', 'heap']);
assert.deepEqual(suggestStructures({}), ['array']);
assert.deepEqual(suggestStructures({ newestFirst: true }), ['stack']);
assert.deepEqual(suggestStructures({ lookupByKey: true, byPosition: true }), ['hash table + array']);
assert.deepEqual(
  suggestStructures({ lookupByKey: true, oldestFirst: true, byPosition: true }),
  ['hash table + usage order'],
); // additional test: rule 1 wins over rule 2
assert.deepEqual(suggestStructures({ sortedOrder: true, byPosition: true }), ['sorted array', 'array']);
console.log('Solution 21: all tests passed');
```

**Approach:** The function is the decision list from the lesson written as code. Special pairs come first because two needs together call for a *combination* of structures. Otherwise a table of `[field, structure]` pairs is checked in the fixed order, which keeps the order of the answer predictable and avoids a long `if` chain. An empty answer means no special access pattern, and the simple default (an array) is returned.

**Dry run:** `{ smallestFirst: true, lookupByKey: true }`:

| Step | Check | Result |
|---|---|---|
| 1 | `lookupByKey && oldestFirst` | false (`oldestFirst` is missing) |
| 2 | `lookupByKey && byPosition` | false |
| 3 | `lookupByKey` | push `'hash table'` |
| 4 | `sortedOrder` | no |
| 5 | `smallestFirst` | push `'heap'` |
| 6 | the other three fields | no |

The answer is `['hash table', 'heap']`.

**Time complexity:** O(1). A fixed number of fields is checked.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty profile gives the default; when all three of `lookupByKey`, `oldestFirst` and `byPosition` are set, rule 1 decides.

**Additional test:** All three fields set returns `['hash table + usage order']` (asserted above).

### Solution 22: Collect the Prefix Block

```js
const assert = require('node:assert/strict');

function autocompleteScan(sortedWords, prefix, limit) {
  const matches = [];
  let looked = 0;
  for (const word of sortedWords) {
    if (matches.length === limit) {
      break; // enough results: do not look at another word
    }
    looked += 1;
    if (word.startsWith(prefix)) {
      matches.push(word);
    } else if (word > prefix) {
      break; // past the block: sorted order means no later word can match
    }
    // otherwise the word is before the block: skip it
  }
  return { matches, looked };
}

const words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat'];
assert.deepEqual(autocompleteScan(words, 'ban', 5), { matches: ['banana', 'band', 'bandana'], looked: 6 });
assert.deepEqual(autocompleteScan(words, 'ban', 2), { matches: ['banana', 'band'], looked: 4 });
assert.deepEqual(autocompleteScan(words, 'x', 5), { matches: [], looked: 6 });
assert.deepEqual(autocompleteScan(words, 'az', 5), { matches: [], looked: 3 }); // additional test: a prefix with no matches in the middle
assert.deepEqual(autocompleteScan(words, 'ban', 0), { matches: [], looked: 0 });
assert.deepEqual(autocompleteScan([], 'a', 3), { matches: [], looked: 0 });
console.log('Solution 22: all tests passed');
```

**Approach:** In a sorted array the words that start with a prefix form one unbroken block, so a scan passes through three zones: words before the block (alphabetically smaller than the prefix and not matching), the block itself, and words after it. The scan skips the first zone, collects the second, and stops at the first word of the third zone. A word that is greater than the prefix but does not start with it is exactly the first word after the block. On unsorted words the scan could never stop early. Skipping the words before the block still costs a pass from the front; Problem 33 jumps straight to the block.

**Dry run:** `autocompleteScan(words, 'ban', 2)`:

| Word | `looked` | Starts with `'ban'`? | Action | `matches` |
|---|---|---|---|---|
| `apple` | 1 | no, and `'apple' < 'ban'` | skip | `[]` |
| `apply` | 2 | no, before the block | skip | `[]` |
| `banana` | 3 | yes | push | `[banana]` |
| `band` | 4 | yes | push | `[banana, band]` |
| next word | | | `matches.length === 2`: stop before looking | |

**Time complexity:** O(n) worst case, where n is the number of words; fewer when the block is near the front.

**Space complexity:** O(k) auxiliary for the matches, where k is `limit`.

**Edge cases:** `limit` 0 looks at nothing; an empty array looks at nothing; an empty prefix matches every word from the start.

**Additional test:** Prefix `'az'` is after `apple` and `apply` and before `banana`, so the scan stops at `banana` after 3 looks (asserted above).

### Solution 23: Recently Played Songs With Move to End

```js
const assert = require('node:assert/strict');

// Choice: a plain array, newest song at the end.
// Why: the capacity is small (about 20), so scanning it costs almost nothing, and the array
//      keeps the order we need to display. A Map would add code and nothing noticeable.
// Cost: O(c) per play, where c is the capacity. Gave up: O(1) lookup, which a big cache would need.
class RecentSongs {
  constructor(capacity) {
    this.capacity = capacity;
    this.songs = [];
  }

  play(song) {
    const index = this.songs.indexOf(song);
    if (index !== -1) {
      this.songs.splice(index, 1); // take the old position out
    }
    this.songs.push(song); // the song is now the newest
    if (this.songs.length > this.capacity) {
      this.songs.shift(); // drop the oldest
    }
  }

  list() {
    return [...this.songs];
  }
}

const recent = new RecentSongs(3);
for (const song of ['a', 'b', 'c', 'a']) {
  recent.play(song);
}
assert.deepEqual(recent.list(), ['b', 'c', 'a']);
recent.play('d');
assert.deepEqual(recent.list(), ['c', 'a', 'd']);

const tiny = new RecentSongs(1);
tiny.play('a');
tiny.play('b');
assert.deepEqual(tiny.list(), ['b']); // capacity 1
tiny.play('b');
assert.deepEqual(tiny.list(), ['b']); // additional test: the same song twice stays once
console.log('Solution 23: all tests passed');
```

**Approach:** Every play makes the song the newest: remove its old position if it had one, append it, and trim the front if the list got too long. `indexOf` scans the list, which is O(c) for capacity c; with c around 20 that is a handful of comparisons and keeps the code short and easy to check. The lesson's point is that Big O hides how small *n* is: a hash table here would be extra machinery for no visible gain. When the capacity is large, the same idea becomes the cache designs of Problems 36, 37 and 41.

**Dry run:** capacity 3, plays `a, b, c, a, d`:

| Play | `indexOf` | `songs` after removing the old position | After `push` and trim |
|---|---|---|---|
| `a` | -1 | `[]` | `[a]` |
| `b` | -1 | `[a]` | `[a, b]` |
| `c` | -1 | `[a, b]` | `[a, b, c]` |
| `a` | 0 | `[b, c]` | `[b, c, a]` |
| `d` | -1 | `[b, c, a]` | `[b, c, a, d]`, then `shift` gives `[c, a, d]` |

**Time complexity:** O(c) per `play`, where c is the capacity; O(c) for `list`.

**Space complexity:** O(c) total.

**Edge cases:** Capacity 1 keeps only the latest song; playing the same song repeatedly keeps one entry.

**Additional test:** Playing `'b'` twice with capacity 1 leaves `['b']` (asserted above).

### Solution 24: Tabs Without Duplicates

```js
const assert = require('node:assert/strict');

// Choice: an array (position and order) plus a Set (fast "is it open?").
// Why: position questions suit an array, membership questions suit a Set, and tabs need both.
// Cost: O(1) average for open and isOpen, O(n) for close (later tabs slide left).
// Gave up: simplicity. Both structures must change together, so one method does each update.
class UniqueTabs {
  constructor() {
    this.order = [];
    this.openUrls = new Set();
  }

  open(url) {
    if (this.openUrls.has(url)) {
      return false;
    }
    this.order.push(url);
    this.openUrls.add(url);
    return true;
  }

  close(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.order.length) {
      return undefined;
    }
    const url = this.order.splice(index, 1)[0];
    this.openUrls.delete(url); // the Set must forget it too
    return url;
  }

  isOpen(url) {
    return this.openUrls.has(url);
  }

  urls() {
    return [...this.order];
  }

  count() {
    return this.order.length;
  }
}

function assertInSync(tabs) {
  assert.equal(tabs.openUrls.size, tabs.order.length);
  for (const url of tabs.order) {
    assert.ok(tabs.openUrls.has(url));
  }
}

const tabs = new UniqueTabs();
assert.equal(tabs.open('a'), true);
assert.equal(tabs.open('b'), true);
assert.equal(tabs.open('a'), false);
assertInSync(tabs);
assert.equal(tabs.close(0), 'a');
assert.equal(tabs.isOpen('a'), false);
assertInSync(tabs);
assert.equal(tabs.open('a'), true);
assert.deepEqual(tabs.urls(), ['b', 'a']);
assert.equal(tabs.close(5), undefined); // additional test: an invalid index changes nothing
assert.equal(tabs.close(-1), undefined);
assertInSync(tabs);
assert.equal(tabs.count(), 2);
console.log('Solution 24: all tests passed');
```

**Approach:** Two questions, two structures. The array answers "which URL is at position 2?" and remembers order; the Set answers "is this URL open?" in O(1) average. The **invariant** is that both hold exactly the same URLs. Only `open` and `close` change either structure, and each changes both, so the invariant cannot break. `assertInSync` is the test of that invariant: it compares sizes and checks every array item against the Set, and it runs after every change.

**Dry run:**

| Call | `order` | `openUrls` | Returned |
|---|---|---|---|
| `open('a')` | `[a]` | `{a}` | `true` |
| `open('b')` | `[a, b]` | `{a, b}` | `true` |
| `open('a')` | unchanged | unchanged | `false` |
| `close(0)` | `[b]` | `{b}` | `'a'` |
| `open('a')` | `[b, a]` | `{b, a}` | `true` |

**Time complexity:** O(1) average for `open`, `isOpen` and `count`; O(n) for `close` and `urls`, where n is the number of tabs.

**Space complexity:** O(n) total.

**Edge cases:** Invalid indexes return `undefined` and change nothing; a URL closed and reopened goes to the end.

**Additional test:** `close(5)` and `close(-1)` return `undefined` and the structures stay in sync (asserted above).

### Solution 25: Per-User Cooldown Gate

```js
const assert = require('node:assert/strict');

// Choice: a Map from user to the time of their last allowed action.
// Why: each call asks about ONE user (a lookup by key), and a single number answers the question.
// Cost: O(1) average per call; memory is one number per user ever seen.
// Gave up: any history. We cannot say how often a user acted, only when they last did.
class CooldownGate {
  constructor(cooldown) {
    this.cooldown = cooldown;
    this.lastAllowed = new Map();
  }

  tryAction(user, time) {
    if (this.lastAllowed.has(user) && time - this.lastAllowed.get(user) < this.cooldown) {
      return false; // too soon: a refused attempt is not recorded
    }
    this.lastAllowed.set(user, time);
    return true;
  }
}

const gate = new CooldownGate(10);
assert.deepEqual([['a', 0], ['a', 5], ['a', 10]].map(([user, time]) => gate.tryAction(user, time)), [true, false, true]);
assert.equal(gate.tryAction('b', 5), true);
assert.deepEqual([['a', 19], ['a', 20]].map(([user, time]) => gate.tryAction(user, time)), [false, true]);

const spam = new CooldownGate(5); // additional test: refused attempts never push the cooldown forward
assert.equal(spam.tryAction('u', 0), true);
for (let time = 1; time < 5; time += 1) {
  assert.equal(spam.tryAction('u', time), false);
}
assert.equal(spam.tryAction('u', 5), true); // still allowed exactly 5 after the last ALLOWED action
console.log('Solution 25: all tests passed');
```

**Approach:** A cooldown only cares about the gap since the last **allowed** action, so one number per user is enough. If the user has an entry and the gap is shorter than the cooldown, the attempt is refused and nothing is written, which means that a user who keeps hammering the button cannot extend their own wait. Otherwise the new time replaces the old one. A `Map` is the natural home: the question is always about one named user. Problems 38 and 43 handle limits that allow several actions per period, which need more than one number per user.

**Dry run:** cooldown 10:

| Call | Stored for the user | Gap | Decision | Stored afterwards |
|---|---|---|---|---|
| `tryAction('a', 0)` | none | | `true` | `a: 0` |
| `tryAction('a', 5)` | `0` | 5 < 10 | `false` | `a: 0` |
| `tryAction('a', 10)` | `0` | 10 is not < 10 | `true` | `a: 10` |
| `tryAction('b', 5)` | none | | `true` | `b: 5` |
| `tryAction('a', 19)` | `10` | 9 < 10 | `false` | `a: 10` |
| `tryAction('a', 20)` | `10` | 10 | `true` | `a: 20` |

**Time complexity:** O(1) average per call.

**Space complexity:** O(u) total for u distinct users.

**Edge cases:** A user's first action is always allowed; a gap equal to the cooldown is allowed; refused attempts record nothing.

**Additional test:** Four refused attempts leave the cooldown measured from time 0, so time 5 is allowed (asserted above).

### Solution 26: Insert Into a Leaderboard

```js
const assert = require('node:assert/strict');

// Choice: an array kept sorted by score, highest first.
// Why: "top k" and "rank" questions are asked all day; the order is paid for once, on insert.
// Cost: O(n) per add (find the spot, slide items), O(k) for top, O(n) for rankOf by name.
// Gave up: cheap inserts. Problem 46 adds a Map so that rank lookups by name need no scan.
class Leaderboard {
  constructor() {
    this.entries = [];
  }

  add(name, score) {
    let index = 0;
    // pass every entry that scores the same or higher: earlier players stay ahead on ties
    while (index < this.entries.length && this.entries[index].score >= score) {
      index += 1;
    }
    this.entries.splice(index, 0, { name, score });
  }

  top(k) {
    return this.entries.slice(0, k).map((entry) => entry.name);
  }

  rankOf(name) {
    for (let index = 0; index < this.entries.length; index += 1) {
      if (this.entries[index].name === name) {
        return index + 1;
      }
    }
    return -1;
  }
}

const board = new Leaderboard();
board.add('ann', 50);
board.add('bob', 80);
board.add('cy', 50);
assert.deepEqual(board.top(2), ['bob', 'ann']);
assert.equal(board.rankOf('cy'), 3);
assert.equal(board.rankOf('zed'), -1);
assert.deepEqual(board.top(10), ['bob', 'ann', 'cy']); // fewer players than k
assert.deepEqual(board.top(0), []);
board.add('dee', 80); // additional test: ties with bob, added later
assert.deepEqual(board.top(4), ['bob', 'dee', 'ann', 'cy']);
console.log('Solution 26: all tests passed');
```

**Approach:** Keep the array in the order the questions need. Inserting means finding the first entry that scores **strictly lower** than the newcomer and splicing in front of it. Using `>=` while scanning passes over equal scores, so a later player lands behind earlier ones with the same score. Reading the top `k` is then a slice, which is much cheaper than Problem 12's full scan per question, at the cost of shifting entries on every insert.

**Dry run:** the three adds:

| Call | Scan | `entries` after |
|---|---|---|
| `add('ann', 50)` | empty: `index` stays 0 | `[ann 50]` |
| `add('bob', 80)` | `ann 50 >= 80`? no: insert at 0 | `[bob 80, ann 50]` |
| `add('cy', 50)` | `bob 80 >= 50` yes, `ann 50 >= 50` yes, end: `index` 2 | `[bob 80, ann 50, cy 50]` |

**Time complexity:** O(n) for `add` and `rankOf`, O(k) for `top`, where n is the number of players.

**Space complexity:** O(n) total.

**Edge cases:** Empty board; `top(0)`; `k` larger than the player count; unknown names give `-1`.

**Additional test:** A later 80 lands behind the earlier 80 (asserted above).

### Solution 27: Priority Scheduler by Scanning

```js
const assert = require('node:assert/strict');

// Choice: an unsorted array of tasks.
// Why: adding is the frequent step and must be cheap; taking scans, which is fine for few takes.
// Cost: O(1) per add, O(n) per takeNext. Gave up: a fast "most urgent" (a heap would give that).
class ScanScheduler {
  constructor() {
    this.tasks = [];
    this.work = 0;
  }

  add(name, priority) {
    this.tasks.push({ name, priority });
    this.work += 1;
  }

  takeNext() {
    if (this.tasks.length === 0) {
      return undefined;
    }
    let bestIndex = 0;
    for (let index = 0; index < this.tasks.length; index += 1) {
      this.work += 1; // one task examined
      if (this.tasks[index].priority > this.tasks[bestIndex].priority) {
        bestIndex = index; // strictly greater: on a tie the earlier task stays best
      }
    }
    return this.tasks.splice(bestIndex, 1)[0].name;
  }
}

const scheduler = new ScanScheduler();
scheduler.add('a', 1);
scheduler.add('b', 3);
scheduler.add('c', 3);
assert.equal(scheduler.takeNext(), 'b');
assert.equal(scheduler.work, 6);
assert.equal(scheduler.takeNext(), 'c');
assert.equal(scheduler.work, 8);
assert.equal(scheduler.takeNext(), 'a');
assert.equal(scheduler.takeNext(), undefined);
assert.equal(scheduler.work, 9); // an empty takeNext examines nothing

const equal = new ScanScheduler(); // additional test: equal priorities leave in arrival order
equal.add('x', 5);
equal.add('y', 5);
equal.add('z', 5);
assert.deepEqual([equal.takeNext(), equal.takeNext(), equal.takeNext()], ['x', 'y', 'z']);
console.log('Solution 27: all tests passed');
```

**Approach:** Adding is a single `push`; all the effort is deferred to `takeNext`, which examines every waiting task and remembers the best index. The comparison is `>`, not `>=`, so among equal priorities the first task seen (the earliest added) stays best. `splice` removes the winner while keeping the arrival order of the rest, which later ties depend on. This design wins when adds vastly outnumber takes; Problem 31 builds the opposite trade and Problem 32 compares the two.

**Dry run:** adds `a:1`, `b:3`, `c:3`, then `takeNext` twice:

| Call | Tasks examined | `bestIndex` at the end | `work` | Returned |
|---|---|---|---|---|
| three `add` calls | | | 3 | |
| `takeNext()` | a, b, c (3) | 1 (`b`; `c` ties but is not strictly greater) | 6 | `'b'` |
| `takeNext()` | a, c (2) | 1 (`c`) | 8 | `'c'` |

**Time complexity:** O(1) per `add`; O(n) per `takeNext`, where n is the number of waiting tasks.

**Space complexity:** O(n) total.

**Edge cases:** An empty scheduler returns `undefined` without adding work; equal priorities are served in arrival order.

**Additional test:** Three tasks at priority 5 come out as `x, y, z` (asserted above).

### Solution 28: Fix the Quadratic Join

```js
const assert = require('node:assert/strict');

function attachNames(orders, customers, stats) {
  const nameById = new Map(); // customer id -> name
  for (const customer of customers) {
    stats.steps += 1; // one customer indexed
    nameById.set(customer.id, customer.name);
  }
  const rows = [];
  for (const order of orders) {
    stats.steps += 1; // one lookup
    const name = nameById.has(order.customerId) ? nameById.get(order.customerId) : 'unknown';
    rows.push({ orderId: order.id, name });
  }
  return rows;
}

// The original version, kept only to compare against.
function attachNamesSlow(orders, customers, stats) {
  const rows = [];
  for (const order of orders) {
    let name = 'unknown';
    for (const customer of customers) {
      stats.steps += 1;
      if (customer.id === order.customerId) {
        name = customer.name;
        break;
      }
    }
    rows.push({ orderId: order.id, name });
  }
  return rows;
}

const stats = { steps: 0 };
const orders = [{ id: 1, customerId: 7 }, { id: 2, customerId: 9 }];
const customers = [{ id: 7, name: 'Ann' }];
assert.deepEqual(attachNames(orders, customers, stats), [
  { orderId: 1, name: 'Ann' },
  { orderId: 2, name: 'unknown' },
]);
assert.equal(stats.steps, 3);

const manyCustomers = [];
const manyOrders = [];
for (let number = 0; number < 100; number += 1) {
  manyCustomers.push({ id: number, name: 'c' + number });
  manyOrders.push({ id: number, customerId: number });
}
const fastStats = { steps: 0 };
const slowStats = { steps: 0 };
const fastRows = attachNames(manyOrders, manyCustomers, fastStats);
const slowRows = attachNamesSlow(manyOrders, manyCustomers, slowStats);
assert.deepEqual(fastRows, slowRows); // additional test: the same answers
assert.equal(fastStats.steps, 200);
assert.equal(slowStats.steps, 5050);
assert.deepEqual(attachNames([], [], { steps: 0 }), []);
console.log('Solution 28: all tests passed');
```

**Approach:** The question "which customer has this id?" is a lookup by key, so the customers go into a `Map` once. Every order then costs one lookup instead of a scan. The index costs *c* steps to build and the lookups cost *o*, so the total is c + o instead of up to c * o. On 100 customers and 100 orders the counts are 200 against 5,050, and the gap widens as the data grows. The rows come out in the order of `orders`, and a missing customer gets `'unknown'`.

**Dry run:** the small example:

| Phase | Item | `stats.steps` | Map / row |
|---|---|---|---|
| index | customer 7 (`Ann`) | 1 | `7 -> 'Ann'` |
| lookup | order 1, customer 7 | 2 | row `{ 1, 'Ann' }` |
| lookup | order 2, customer 9 | 3 | no entry: row `{ 2, 'unknown' }` |

**Time complexity:** O(c + o) average, where c is the number of customers and o the number of orders.

**Space complexity:** O(c) auxiliary for the index (plus O(o) for the output).

**Edge cases:** No orders or no customers; duplicate customer ids are excluded by the constraints.

**Additional test:** On 100 customers and 100 orders the fast version takes 200 steps and the slow one 5,050, with identical rows (asserted above).

### Solution 29: Deduplicating Job Queue

```js
const assert = require('node:assert/strict');

// Choice: an array queue (front index) plus a Set of waiting ids.
// Why: oldest-first service wants a queue; "is it already waiting?" wants a Set.
// Cost: O(1) average for every method. Gave up: memory, because dequeued slots stay in the array
//       (compacting them is the idea of the queues topic).
class UniqueJobQueue {
  constructor() {
    this.items = [];
    this.front = 0;
    this.waiting = new Set();
  }

  enqueue(jobId) {
    if (this.waiting.has(jobId)) {
      return false;
    }
    this.items.push(jobId);
    this.waiting.add(jobId);
    return true;
  }

  dequeue() {
    if (this.front === this.items.length) {
      return undefined;
    }
    const jobId = this.items[this.front];
    this.front += 1;
    this.waiting.delete(jobId); // the Set must forget it, so the id can be queued again
    return jobId;
  }

  size() {
    return this.waiting.size;
  }
}

const queue = new UniqueJobQueue();
assert.equal(queue.enqueue('j1'), true);
assert.equal(queue.enqueue('j2'), true);
assert.equal(queue.enqueue('j1'), false);
assert.equal(queue.dequeue(), 'j1');
assert.equal(queue.enqueue('j1'), true);
assert.equal(queue.size(), 2);
assert.equal(queue.size(), queue.items.length - queue.front); // the invariant
assert.equal(queue.dequeue(), 'j2');
assert.equal(queue.dequeue(), 'j1');
assert.equal(queue.dequeue(), undefined);
assert.equal(queue.size(), 0);
assert.equal(new UniqueJobQueue().dequeue(), undefined); // additional test: a new empty queue
console.log('Solution 29: all tests passed');
```

**Approach:** Two questions need two structures. "Who is oldest?" is answered by the array and its front index (no sliding on dequeue). "Is this id already waiting?" is answered by the Set. The invariant is that the Set contains exactly the ids from `items[front]` to the end, so `enqueue` and `dequeue` each update both. The test `size() === items.length - front` checks the invariant directly.

**Dry run:**

| Call | `items` / `front` | `waiting` | Returned |
|---|---|---|---|
| `enqueue('j1')`, `enqueue('j2')` | `[j1, j2]` / 0 | `{j1, j2}` | `true`, `true` |
| `enqueue('j1')` | unchanged | unchanged | `false` |
| `dequeue()` | `[j1, j2]` / 1 | `{j2}` | `'j1'` |
| `enqueue('j1')` | `[j1, j2, j1]` / 1 | `{j2, j1}` | `true` |

**Time complexity:** O(1) average per method.

**Space complexity:** O(n) total, where n is the number of ids ever enqueued (served slots stay in the array).

**Edge cases:** Dequeue on an empty or fully served queue returns `undefined`; an id can be re-enqueued after it is served.

**Additional test:** A brand-new queue returns `undefined` from `dequeue` (asserted above).

### Solution 30: History With a Cursor and Jump

```js
const assert = require('node:assert/strict');

// Choice: an array of states plus a cursor index.
// Why: undo, redo and jump are all "move the cursor", which is O(1) even for a long jump.
// Cost: O(1) for moves; record is O(n) at worst because splice discards the undone future.
// Gave up: nothing important. Two stacks would need k pops and pushes to jump k steps.
class History {
  constructor(initial) {
    this.states = [initial];
    this.cursor = 0;
  }

  record(state) {
    this.states.splice(this.cursor + 1); // the undone future is discarded
    this.states.push(state);
    this.cursor = this.states.length - 1;
  }

  current() {
    return this.states[this.cursor];
  }

  undo() {
    if (this.cursor > 0) {
      this.cursor -= 1;
    }
    return this.current();
  }

  redo() {
    if (this.cursor < this.states.length - 1) {
      this.cursor += 1;
    }
    return this.current();
  }

  jumpTo(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.states.length) {
      return false;
    }
    this.cursor = index;
    return true;
  }

  length() {
    return this.states.length;
  }
}

const history = new History('a');
history.record('b');
history.record('c');
assert.equal(history.undo(), 'b');
history.record('d'); // 'c' is thrown away
assert.equal(history.length(), 3);
assert.equal(history.redo(), 'd'); // nothing to redo
assert.equal(history.jumpTo(0), true);
assert.equal(history.current(), 'a');
assert.equal(history.jumpTo(7), false);
assert.equal(history.jumpTo(-1), false);
assert.equal(history.redo(), 'b'); // additional test: redo after a jump walks forward
assert.equal(new History('only').undo(), 'only'); // undo at the start stays put
console.log('Solution 30: all tests passed');
```

**Approach:** All states live in one array, and the cursor says which one is current. Undo and redo move the cursor by one (with a guard at each end). Jumping sets it directly, so jumping 50 steps costs the same as jumping 1. Recording a new state while the cursor is in the past must discard the states after the cursor, because the user has chosen a different future; `splice(cursor + 1)` removes from that index to the end.

**Dry run:** `a`, record `b`, record `c`, then `undo`, `record('d')`:

| Call | `states` | `cursor` | Returned |
|---|---|---|---|
| `new History('a')` | `[a]` | 0 | |
| `record('b')`, `record('c')` | `[a, b, c]` | 2 | |
| `undo()` | `[a, b, c]` | 1 | `'b'` |
| `record('d')` | splice removes `c`, then push: `[a, b, d]` | 2 | |
| `redo()` | unchanged | 2 (already last) | `'d'` |

**Time complexity:** O(1) for `current`, `undo`, `redo`, `jumpTo` and `length`; `record` is O(n) in the worst case because of the splice.

**Space complexity:** O(n) total for n states.

**Edge cases:** Undo at the first state and redo at the last stay put; invalid jump indexes return `false` without moving.

**Additional test:** After jumping to 0, `redo()` moves forward to `'b'` (asserted above).

### Solution 31: Scheduler With Sorted Insert

```js
const assert = require('node:assert/strict');

// Choice: an array kept ascending by priority, so the most urgent task is at the end.
// Why: taking the next task must be O(1); the cost moves to insertion, where we find the spot.
// Cost: O(n) per add (slides), O(1) per takeNext. Gave up: cheap adds (Problem 27 has those).
class SortedScheduler {
  constructor() {
    this.tasks = [];
    this.work = 0;
  }

  add(name, priority) {
    const task = { name, priority };
    this.tasks.push(task); // make room at the end
    let index = this.tasks.length - 1;
    // move left past tasks that are as urgent or more urgent: earlier equal tasks end up nearer the end
    while (index > 0 && this.tasks[index - 1].priority >= priority) {
      this.tasks[index] = this.tasks[index - 1];
      this.work += 1;
      index -= 1;
    }
    this.tasks[index] = task;
    this.work += 1;
  }

  takeNext() {
    if (this.tasks.length === 0) {
      return undefined;
    }
    this.work += 1;
    return this.tasks.pop().name;
  }
}

const scheduler = new SortedScheduler();
scheduler.add('a', 1);
scheduler.add('b', 3);
scheduler.add('c', 3);
assert.equal(scheduler.work, 4);
assert.equal(scheduler.takeNext(), 'b');
assert.equal(scheduler.work, 5);
assert.equal(scheduler.takeNext(), 'c');
assert.equal(scheduler.takeNext(), 'a');
assert.equal(scheduler.takeNext(), undefined);
assert.equal(scheduler.work, 7); // an empty takeNext adds no work

const equal = new SortedScheduler(); // additional test: equal priorities leave in arrival order
equal.add('x', 5);
equal.add('y', 5);
equal.add('z', 5);
assert.deepEqual([equal.takeNext(), equal.takeNext(), equal.takeNext()], ['x', 'y', 'z']);
console.log('Solution 31: all tests passed');
```

**Approach:** This is the inner step of insertion sort, run once per add. The new task is pushed at the end and walks left while its left neighbour is at least as urgent, so the array stays ascending. Using `>=` makes an earlier task with the same priority stay nearer the end, which is where `takeNext` pops from, so ties are served in arrival order. Counting each slide plus the final write gives the cost of the add; a take is one `pop`.

**Dry run:** adds `a:1`, `b:3`, `c:3`, then `takeNext`:

| Call | After `push` | Slides | Final array | `work` |
|---|---|---|---|---|
| `add('a', 1)` | `[a]` | none | `[a]` | 1 |
| `add('b', 3)` | `[a, b]` | none (`a:1 >= 3` is false) | `[a, b]` | 2 |
| `add('c', 3)` | `[a, b, c]` | `b:3 >= 3`: slide `b` right; then `a:1 >= 3` is false | `[a, c, b]` | 4 |
| `takeNext()` | | | `[a, c]`, returns `'b'` | 5 |

**Time complexity:** O(n) per `add` in the worst case, where n is the number of waiting tasks; O(1) per `takeNext`.

**Space complexity:** O(n) total.

**Edge cases:** An empty `takeNext` returns `undefined` with no work; a task more urgent than all others does not slide at all.

**Additional test:** Three equal priorities are taken in the order added (asserted above).

### Solution 32: Scheduler Showdown

```js
const assert = require('node:assert/strict');

function compareSchedulers(operations) {
  const waiting = []; // priorities of the tasks currently waiting (order does not matter here)
  let scanWork = 0;
  let sortedWork = 0;

  for (const operation of operations) {
    if (operation[0] === 'add') {
      const priority = operation[1];
      let slides = 0;
      for (const other of waiting) {
        if (other >= priority) {
          slides += 1; // the sorted design would slide this task one place right
        }
      }
      scanWork += 1;
      sortedWork += slides + 1;
      waiting.push(priority);
    } else if (waiting.length > 0) {
      scanWork += waiting.length; // the scan design examines every waiting task
      sortedWork += 1; // the sorted design pops the end
      let largestIndex = 0;
      for (let index = 1; index < waiting.length; index += 1) {
        if (waiting[index] > waiting[largestIndex]) {
          largestIndex = index;
        }
      }
      waiting.splice(largestIndex, 1); // both designs remove a most urgent task
    }
  }

  let cheaper = 'tie';
  if (scanWork < sortedWork) {
    cheaper = 'scan';
  } else if (sortedWork < scanWork) {
    cheaper = 'sorted';
  }
  return { scanWork, sortedWork, cheaper };
}

assert.deepEqual(
  compareSchedulers([['add', 5], ['add', 9], ['add', 2], ['take'], ['take']]),
  { scanWork: 8, sortedWork: 7, cheaper: 'sorted' },
);
assert.deepEqual(
  compareSchedulers([['add', 6], ['add', 5], ['add', 4], ['add', 3], ['add', 2], ['add', 1], ['take']]),
  { scanWork: 12, sortedWork: 22, cheaper: 'scan' },
);
assert.deepEqual(compareSchedulers([]), { scanWork: 0, sortedWork: 0, cheaper: 'tie' });
assert.deepEqual(compareSchedulers([['take']]), { scanWork: 0, sortedWork: 0, cheaper: 'tie' });
assert.deepEqual(compareSchedulers([['add', 1], ['take']]), { scanWork: 2, sortedWork: 2, cheaper: 'tie' }); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** Both designs do the same *logical* work (add tasks, remove a most urgent one), so a single array of waiting priorities can drive both cost counts. For each add, the number of waiting priorities that are `>=` the new one is exactly how many tasks the sorted design would slide. For each take, the scan design pays the number of waiting tasks and the sorted design pays 1. The answer depends on the log: decreasing priorities make every add slide everything, and many takes make the scan expensive. This is the lesson's central idea in code: the best structure is a property of the workload.

**Dry run:** `[['add', 5], ['add', 9], ['add', 2], ['take'], ['take']]`:

| Operation | `waiting` after | `scanWork` | `sortedWork` |
|---|---|---|---|
| `add 5` | `[5]` | 1 | 0 slides + 1 = 1 |
| `add 9` | `[5, 9]` | 2 | 0 slides + 1 = 2 |
| `add 2` | `[5, 9, 2]` | 3 | 2 slides (5 and 9) + 1 = 5 |
| `take` | `[5, 2]` (9 removed) | 3 + 3 = 6 | 5 + 1 = 6 |
| `take` | `[2]` (5 removed) | 6 + 2 = 8 | 6 + 1 = 7 |

**Time complexity:** O(m * w), where m is the number of operations and w the largest number of waiting tasks.

**Space complexity:** O(w) auxiliary.

**Edge cases:** An empty log or only takes on an empty scheduler gives a tie at 0; a take on an empty scheduler costs nothing in either design.

**Additional test:** `[['add', 1], ['take']]` costs 2 in both designs (asserted above).

### Solution 33: Autocomplete With a Halving Helper

```js
const assert = require('node:assert/strict');

// Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
function startOfBlock(sortedWords, text, stats) {
  let low = 0;
  let high = sortedWords.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    stats.comparisons += 1;
    if (sortedWords[middle] < text) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

function suggestWords(sortedWords, prefix, limit, stats) {
  const matches = [];
  let index = startOfBlock(sortedWords, prefix, stats); // jump to the start of the block
  while (index < sortedWords.length && matches.length < limit) {
    stats.comparisons += 1; // one word tested
    if (!sortedWords[index].startsWith(prefix)) {
      break; // the block ended
    }
    matches.push(sortedWords[index]);
    index += 1;
  }
  return matches;
}

const words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat'];
let stats = { comparisons: 0 };
assert.deepEqual(suggestWords(words, 'ban', 5, stats), ['banana', 'band', 'bandana']);
assert.equal(stats.comparisons, 7);

stats = { comparisons: 0 };
assert.deepEqual(suggestWords(words, 'x', 2, stats), []);
assert.equal(stats.comparisons, 2);

const manyWords = []; // additional test: 1,000 sorted words
for (let number = 0; number < 1000; number += 1) {
  manyWords.push('w' + String(number).padStart(4, '0'));
}
stats = { comparisons: 0 };
assert.deepEqual(suggestWords(manyWords, 'w05', 5, stats), ['w0500', 'w0501', 'w0502', 'w0503', 'w0504']);
assert.ok(stats.comparisons < 20, 'only ' + stats.comparisons + ' comparisons expected');
assert.deepEqual(suggestWords(manyWords, 'w05', 0, { comparisons: 0 }), []);
console.log('Solution 33: all tests passed');
```

**Approach:** The block of words that start with a prefix begins at the first word that is `>=` the prefix, and `startOfBlock` finds that position by halving the search range, so reaching it costs about log2 *n* comparisons instead of the scan's *n*. From there the matches are neighbours, so reading them is one comparison per word until the block ends or `limit` is reached. This is the sorted array's superpower from the lesson: neighbours sit together. The price is that the array must be kept sorted on every insert.

**Dry run:** `suggestWords(words, 'ban', 5, stats)`:

| Step | `stats.comparisons` | `index` | Action |
|---|---|---|---|
| `startOfBlock` halving | 3 | 2 | the first word `>= 'ban'` is `banana` |
| test `banana` | 4 | 2 | starts with `ban`: push |
| test `band` | 5 | 3 | push |
| test `bandana` | 6 | 4 | push |
| test `cat` | 7 | 5 | does not start with `ban`: stop |

**Time complexity:** O(log n + k), where n is the number of words and k the number of words read (at most `limit` + 1).

**Space complexity:** O(k) auxiliary for the matches.

**Edge cases:** A prefix after every word lands on the end and reads nothing; `limit` 0 returns `[]` after only the halving comparisons.

**Additional test:** For 1,000 words and limit 5 the total is 14 comparisons (asserted to be under 20).

### Solution 34: Count Words With a Prefix in Two Lookups

```js
const assert = require('node:assert/strict');

// Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
function firstWordAtLeast(sortedWords, text, stats) {
  let low = 0;
  let high = sortedWords.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    stats.comparisons += 1;
    if (sortedWords[middle] < text) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

function countWithPrefix(sortedWords, prefix, stats) {
  if (prefix === '') {
    return sortedWords.length; // every word starts with the empty prefix
  }
  const lastCode = prefix.charCodeAt(prefix.length - 1);
  // the smallest text that is greater than every word starting with the prefix: 'ban' -> 'bao'
  const nextPrefix = prefix.slice(0, -1) + String.fromCharCode(lastCode + 1);
  const blockStart = firstWordAtLeast(sortedWords, prefix, stats);
  const blockEnd = firstWordAtLeast(sortedWords, nextPrefix, stats);
  return blockEnd - blockStart;
}

const words = ['apple', 'apply', 'banana', 'band', 'bandana', 'cat'];
assert.equal(countWithPrefix(words, 'ban', { comparisons: 0 }), 3);
assert.equal(countWithPrefix(words, 'ap', { comparisons: 0 }), 2);
assert.equal(countWithPrefix(words, 'z', { comparisons: 0 }), 0);
assert.equal(countWithPrefix(words, '', { comparisons: 0 }), 6);
assert.equal(countWithPrefix(words, 'bandana', { comparisons: 0 }), 1);
assert.equal(countWithPrefix(words, 'bandanas', { comparisons: 0 }), 0);
assert.equal(countWithPrefix([], 'a', { comparisons: 0 }), 0);

const manyWords = []; // additional test: 10,000 sorted words
for (let number = 0; number < 10000; number += 1) {
  manyWords.push('w' + String(number).padStart(5, '0'));
}
const stats = { comparisons: 0 };
assert.equal(countWithPrefix(manyWords, 'w001', stats), 100); // w00100 ... w00199
assert.ok(stats.comparisons < 30, 'only ' + stats.comparisons + ' comparisons expected');
console.log('Solution 34: all tests passed');
```

**Approach:** The block of words that start with a prefix ends exactly where the first word `>=` the *next prefix* begins, because anything that starts with `'ban'` sorts before `'bao'`, and anything at or after `'bao'` cannot start with `'ban'`. So two halving searches give the two block boundaries, and their difference is the count: about 2 * log2 *n* comparisons, with no reading of the matches at all. The next prefix is built by raising the character code of the last letter by one. (This assumes ordinary lowercase letters, as the constraints promise.) A hash table could not do this: it can tell you whether one exact word exists, but not how many words share a start.

**Dry run:** `countWithPrefix(words, 'ban')`:

| Step | Value |
|---|---|
| `lastCode` | code of `'n'` (110) |
| `nextPrefix` | `'ba'` + the character with code 111, which is `'o'`: `'bao'` |
| `blockStart` = `firstWordAtLeast(words, 'ban')` | 2 (`banana` is the first word `>= 'ban'`) |
| `blockEnd` = `firstWordAtLeast(words, 'bao')` | 5 (`banana`, `band` and `bandana` are all below `'bao'`; `cat` is not) |
| result | `5 - 2 = 3` |

**Time complexity:** O(log n), where n is the number of words.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty prefix matches everything; a prefix after all the words gives two equal positions and `0`; an empty array gives `0`.

**Additional test:** For 10,000 words, the prefix `'w001'` counts 100 words with fewer than 30 comparisons (asserted above).

### Solution 35: Identify the Mystery Container

```js
const assert = require('node:assert/strict');

function identifyContainer(createContainer) {
  const container = createContainer();
  for (const value of [5, 9, 1, 7]) {
    container.put(value);
  }
  const taken = [container.take(), container.take(), container.take(), container.take()];

  const fingerprints = [
    ['stack', [7, 1, 9, 5]],
    ['queue', [5, 9, 1, 7]],
    ['min-first', [1, 5, 7, 9]],
    ['max-first', [9, 7, 5, 1]],
  ];
  for (const [label, expected] of fingerprints) {
    if (taken.join(',') === expected.join(',')) {
      return label;
    }
  }
  return 'other';
}

// Five mystery containers for the tests.
class Stack {
  constructor() {
    this.items = [];
  }
  put(value) {
    this.items.push(value);
  }
  take() {
    return this.items.pop();
  }
}

class Queue {
  constructor() {
    this.items = [];
  }
  put(value) {
    this.items.push(value);
  }
  take() {
    return this.items.shift();
  }
}

class SmallestFirst {
  constructor() {
    this.items = [];
  }
  put(value) {
    this.items.push(value);
  }
  take() {
    let best = 0;
    for (let index = 1; index < this.items.length; index += 1) {
      if (this.items[index] < this.items[best]) {
        best = index;
      }
    }
    return this.items.splice(best, 1)[0];
  }
}

class LargestFirst {
  constructor() {
    this.items = [];
  }
  put(value) {
    this.items.push(value);
  }
  take() {
    let best = 0;
    for (let index = 1; index < this.items.length; index += 1) {
      if (this.items[index] > this.items[best]) {
        best = index;
      }
    }
    return this.items.splice(best, 1)[0];
  }
}

class MiddleFirst {
  constructor() {
    this.items = [];
  }
  put(value) {
    this.items.push(value);
  }
  take() {
    return this.items.splice(Math.floor(this.items.length / 2), 1)[0];
  }
}

assert.equal(identifyContainer(() => new Stack()), 'stack');
assert.equal(identifyContainer(() => new Queue()), 'queue');
assert.equal(identifyContainer(() => new SmallestFirst()), 'min-first');
assert.equal(identifyContainer(() => new LargestFirst()), 'max-first');
assert.equal(identifyContainer(() => new MiddleFirst()), 'other'); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Each structure has a **fingerprint**: the order in which it hands back the same four values. Put `5, 9, 1, 7` and take four times: a stack gives the newest first, a queue the oldest first, a min-first container ascending order, and a max-first container descending order. The four sequences are all different, so one probe separates them, and anything that matches none of them is `'other'`. The idea behind it: a structure is defined by *which item comes out*, not by how it stores the items.

**Dry run:** a `Stack`:

| Step | Container holds | `take()` returns |
|---|---|---|
| after four `put` calls | `[5, 9, 1, 7]` | |
| 1st take | `[5, 9, 1]` | 7 |
| 2nd take | `[5, 9]` | 1 |
| 3rd take | `[5]` | 9 |
| 4th take | `[]` | 5 |

The taken values `7, 1, 9, 5` match the stack fingerprint.

**Time complexity:** O(1) for the probe itself (eight calls); the container's own cost per call does not matter here.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A container that returns the same four values in some other order is `'other'`.

**Additional test:** A container that always takes from the middle gives `1, 9, 7, 5`, which matches no fingerprint, so `'other'` (asserted above).

### Solution 36: FIFO Versus LRU Hit Counts

```js
const assert = require('node:assert/strict');

function countHits(requests, capacity, refreshOnHit) {
  const cache = new Map(); // the first key is always the next one to evict
  let hits = 0;
  for (const key of requests) {
    if (cache.has(key)) {
      hits += 1;
      if (refreshOnHit) {
        cache.delete(key); // LRU: a hit makes the key the newest
        cache.set(key, true);
      }
    } else {
      if (cache.size === capacity) {
        cache.delete(cache.keys().next().value); // evict the oldest key
      }
      cache.set(key, true);
    }
  }
  return hits;
}

function compareEvictionPolicies(requests, capacity) {
  return {
    fifoHits: countHits(requests, capacity, false),
    lruHits: countHits(requests, capacity, true),
  };
}

assert.deepEqual(compareEvictionPolicies(['a', 'b', 'a', 'c', 'a'], 2), { fifoHits: 1, lruHits: 2 });
assert.deepEqual(compareEvictionPolicies(['a', 'b', 'a', 'c', 'b'], 2), { fifoHits: 2, lruHits: 1 });
assert.deepEqual(compareEvictionPolicies([], 3), { fifoHits: 0, lruHits: 0 });
assert.deepEqual(compareEvictionPolicies(['a', 'b', 'c', 'a', 'b', 'c'], 2), { fifoHits: 0, lruHits: 0 });
assert.deepEqual(compareEvictionPolicies(['a', 'a', 'a'], 5), { fifoHits: 2, lruHits: 2 }); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** Both policies use the same structure, a `Map` whose first key is the next to evict. They differ in a single line: on a hit, LRU deletes the key and sets it again (making it the newest) and FIFO leaves it where it was. Running both over the same requests and **counting hits** is how you choose a policy for real data. The two runs show that neither always wins: the first list rewards LRU, the second rewards FIFO.

**Dry run:** `['a', 'b', 'a', 'c', 'a']`, capacity 2 (the Map is shown oldest to newest):

| Request | FIFO Map | FIFO hits | LRU Map | LRU hits |
|---|---|---|---|---|
| `a` (miss) | `a` | 0 | `a` | 0 |
| `b` (miss) | `a b` | 0 | `a b` | 0 |
| `a` (hit) | `a b` (unchanged) | 1 | `b a` | 1 |
| `c` (miss) | evict `a`: `b c` | 1 | evict `b`: `a c` | 1 |
| `a` | miss, evict `b`: `c a` | 1 | hit: `c a` | 2 |

**Time complexity:** O(n) average, where n is the number of requests.

**Space complexity:** O(c) auxiliary, where c is the capacity.

**Edge cases:** No requests gives zeros; a capacity larger than the number of distinct keys makes both policies identical.

**Additional test:** `['a', 'a', 'a']` with capacity 5 gives 2 hits for both (asserted above).

### Solution 37: Cache With a Byte Budget

```js
const assert = require('node:assert/strict');

// Choice: a Map from key to { value, size }, oldest-used key first, plus a running byte total.
// Why: lookup by key and "evict the least recently used" both come from one Map.
// Cost: O(1) average for get; put is O(e) for e evictions (each eviction is O(1)).
// Gave up: a fixed item count. Sizes vary, so the eviction step must loop.
class ByteBudgetCache {
  constructor(maxBytes) {
    this.maxBytes = maxBytes;
    this.entries = new Map();
    this.used = 0;
  }

  put(key, value, size) {
    if (size > this.maxBytes) {
      return false; // can never fit: change nothing
    }
    if (this.entries.has(key)) {
      this.used -= this.entries.get(key).size; // replace the old entry
      this.entries.delete(key);
    }
    while (this.used + size > this.maxBytes) {
      const oldestKey = this.entries.keys().next().value;
      this.used -= this.entries.get(oldestKey).size;
      this.entries.delete(oldestKey);
    }
    this.entries.set(key, { value, size });
    this.used += size;
    return true;
  }

  get(key) {
    if (!this.entries.has(key)) {
      return undefined;
    }
    const entry = this.entries.get(key);
    this.entries.delete(key); // delete and set again: the key becomes the newest
    this.entries.set(key, entry);
    return entry.value;
  }

  usedBytes() {
    return this.used;
  }

  keys() {
    return [...this.entries.keys()];
  }
}

const cache = new ByteBudgetCache(10);
assert.equal(cache.put('a', 'A', 4), true);
assert.equal(cache.put('b', 'B', 4), true);
assert.equal(cache.put('c', 'C', 4), true);
assert.deepEqual(cache.keys(), ['b', 'c']);
assert.equal(cache.usedBytes(), 8);
assert.equal(cache.get('b'), 'B');
assert.equal(cache.put('d', 'D', 6), true);
assert.deepEqual(cache.keys(), ['b', 'd']);
assert.equal(cache.usedBytes(), 10);
assert.equal(cache.put('huge', 'H', 11), false);
assert.deepEqual(cache.keys(), ['b', 'd']); // unchanged
assert.equal(cache.get('zzz'), undefined);
assert.equal(cache.put('b', 'B2', 2), true); // additional test: replace an entry with a smaller one
assert.deepEqual(cache.keys(), ['d', 'b']);
assert.equal(cache.usedBytes(), 8);
console.log('Solution 37: all tests passed');
```

**Approach:** Sizes change the eviction step from "remove one" to "remove until it fits". The `Map` keeps entries in least-to-most recently used order, so the first key is always the next victim. Each entry stores its size so an eviction knows how many bytes it frees, and a running `used` total avoids re-adding every size each time. Replacing an existing key removes its old entry first, so the key's own old size is not counted against the budget. An item larger than the whole budget is refused before anything is changed.

**Dry run:** budget 10:

| Call | Work done | `keys()` | `used` |
|---|---|---|---|
| `put('a', .., 4)`, `put('b', .., 4)` | fit: 8 of 10 | `[a, b]` | 8 |
| `put('c', .., 4)` | 8 + 4 > 10: evict `a` (used 4), then 4 + 4 fits | `[b, c]` | 8 |
| `get('b')` | `b` becomes newest | `[c, b]` | 8 |
| `put('d', .., 6)` | 8 + 6 > 10: evict `c` (used 4), 4 + 6 fits | `[b, d]` | 10 |

**Time complexity:** O(1) average for `get`; `put` is O(e) average, where e is the number of evictions (amortized O(1) per entry stored).

**Space complexity:** O(k) total for k stored entries.

**Edge cases:** An item bigger than `maxBytes` is refused and nothing changes; replacing a key frees its old size first.

**Additional test:** Replacing `b` with a 2-byte entry frees 4 bytes, evicts nothing, and leaves `used` at 8 (asserted above).

### Solution 38: Token Bucket Rate Limiter

```js
const assert = require('node:assert/strict');

// Choice: a Map from user to { tokens, last }.
// Why: each request asks about ONE user's bucket, a lookup by key, and two numbers describe it.
// Cost: O(1) average per request; memory is two numbers per user. Gave up: exact history
//       (the bucket does not remember when each request happened, so memory stays small).
class TokenBucketLimiter {
  constructor(capacity, refillEvery) {
    this.capacity = capacity;
    this.refillEvery = refillEvery;
    this.buckets = new Map();
  }

  allow(user, time) {
    let bucket = this.buckets.get(user);
    if (bucket === undefined) {
      bucket = { tokens: this.capacity, last: time }; // a new bucket starts full
      this.buckets.set(user, bucket);
    }
    const earned = Math.floor((time - bucket.last) / this.refillEvery);
    if (earned > 0) {
      bucket.tokens = Math.min(this.capacity, bucket.tokens + earned);
      bucket.last += earned * this.refillEvery; // keep the partial progress towards the next token
    }
    if (bucket.tokens > 0) {
      bucket.tokens -= 1;
      return true;
    }
    return false;
  }
}

const limiter = new TokenBucketLimiter(2, 5);
const answers = [0, 1, 2, 5, 6].map((time) => limiter.allow('a', time));
assert.deepEqual(answers, [true, true, false, true, false]);
assert.deepEqual([15, 15, 15].map((time) => limiter.allow('a', time)), [true, true, false]);

const separate = new TokenBucketLimiter(2, 5); // additional test: users are independent
assert.deepEqual([3, 3, 3].map((time) => separate.allow('b', time)), [true, true, false]);
assert.equal(separate.allow('c', 3), true);

const idle = new TokenBucketLimiter(2, 5);
assert.equal(idle.allow('d', 0), true);
assert.deepEqual([1000, 1000, 1000].map((time) => idle.allow('d', time)), [true, true, false]); // capped at 2
console.log('Solution 38: all tests passed');
```

**Approach:** A bucket is described by two numbers: the tokens it holds and the time up to which refills have been counted. On every request the limiter computes how many whole refills fit in the elapsed time, adds them (never above the capacity), moves `last` forward by exactly those refills so partial progress is kept, and then spends one token if there is one. Capacity is the allowed burst; the refill rate is the long-run rate. Compared with a fixed-window counter, a bucket has no boundary effect and uses the same two numbers per user.

**Dry run:** capacity 2, `refillEvery` 5, user `a`:

| Time | `earned` | Bucket before spending | Result | Bucket after |
|---|---|---|---|---|
| 0 | 0 (new bucket: 2 tokens, `last` 0) | `{2, 0}` | `true` | `{1, 0}` |
| 1 | 0 | `{1, 0}` | `true` | `{0, 0}` |
| 2 | 0 | `{0, 0}` | `false` | `{0, 0}` |
| 5 | 1 | `{1, 5}` | `true` | `{0, 5}` |
| 6 | 0 | `{0, 5}` | `false` | `{0, 5}` |
| 15 | 2 (capped at 2) | `{2, 15}` | `true`, `true`, then `false` | `{0, 15}` |

**Time complexity:** O(1) average per request.

**Space complexity:** O(u) total for u distinct users.

**Edge cases:** A long idle time never builds up more than `capacity` tokens; refused requests do not use a token.

**Additional test:** After a long idle period only `capacity` requests pass at once (asserted above).

### Solution 39: Count Prices in a Range

```js
const assert = require('node:assert/strict');

// Provided: first index whose value is >= target, or the length. About log2(n) comparisons.
function firstAtLeast(sortedValues, target, stats) {
  let low = 0;
  let high = sortedValues.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    stats.comparisons += 1;
    if (sortedValues[middle] < target) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

// Provided: first index whose value is > target, or the length.
function firstAbove(sortedValues, target, stats) {
  let low = 0;
  let high = sortedValues.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    stats.comparisons += 1;
    if (sortedValues[middle] <= target) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

function countPricesInRange(sortedPrices, low, high, stats) {
  if (low > high) {
    return 0; // an empty range matches nothing (and the bounds could cross)
  }
  const start = firstAtLeast(sortedPrices, low, stats); // first price >= low
  const end = firstAbove(sortedPrices, high, stats); // first price > high
  return end - start; // everything between the two positions is in the range
}

const prices = [1, 2, 2, 2, 3, 7];
assert.equal(countPricesInRange(prices, 2, 3, { comparisons: 0 }), 4);
assert.equal(countPricesInRange(prices, 4, 6, { comparisons: 0 }), 0);
assert.equal(countPricesInRange(prices, 5, 1, { comparisons: 0 }), 0);
assert.equal(countPricesInRange([], 1, 9, { comparisons: 0 }), 0);

const many = []; // additional test: 10,000 even prices
for (let number = 0; number < 10000; number += 1) {
  many.push(number * 2);
}
const stats = { comparisons: 0 };
assert.equal(countPricesInRange(many, 100, 200, stats), 51); // 100, 102, ..., 200
assert.ok(stats.comparisons < 60, 'only ' + stats.comparisons + ' comparisons expected');
console.log('Solution 39: all tests passed');
```

**Approach:** In a sorted array every price in `[low, high]` forms one unbroken block. `firstAtLeast(low)` is where the block starts and `firstAbove(high)` is the first position after it, so the block's length is the difference. Each helper halves its range, so the whole question costs about 2 * log2 *n* comparisons, around 28 for 10,000 prices, instead of 10,000. A hash table could answer "is 150 a price?" but not this: its keys are scattered by hash, so the only way to count a range is to test every key (O(n)). The guard for `low > high` is needed because the two bounds could otherwise cross and give a negative count.

**Dry run:** `countPricesInRange([1, 2, 2, 2, 3, 7], 2, 3)`:

| Step | Call | Result |
|---|---|---|
| 1 | `low > high`? 2 > 3 | no, continue |
| 2 | `firstAtLeast(prices, 2)` | 1 (first price `>= 2`) |
| 3 | `firstAbove(prices, 3)` | 5 (first price `> 3` is the `7` at index 5) |
| 4 | `5 - 1` | 4 prices: 2, 2, 2, 3 |

**Time complexity:** O(log n), where n is the number of prices.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives 0; a range with no prices gives equal bounds and 0; a reversed range gives 0.

**Additional test:** 10,000 even prices in `[100, 200]` give 51 using fewer than 60 comparisons (asserted above).

### Solution 40: Reorder Buffer for Out-of-Order Events

```js
const assert = require('node:assert/strict');

// Choice: a Map from sequence number to payload, plus the next number we need.
// Why: an early event must be found again by its number the moment its predecessor arrives.
// Cost: O(1) average per stored or released event. Gave up: nothing; a sorted array would pay
//       O(n) to insert each early event.
class ReorderBuffer {
  constructor() {
    this.nextSeq = 1;
    this.waiting = new Map();
  }

  receive(seq, payload) {
    if (seq < this.nextSeq || this.waiting.has(seq)) {
      return []; // already released or already waiting: a duplicate
    }
    this.waiting.set(seq, payload);
    const released = [];
    while (this.waiting.has(this.nextSeq)) {
      released.push(this.waiting.get(this.nextSeq));
      this.waiting.delete(this.nextSeq);
      this.nextSeq += 1;
    }
    return released;
  }

  waitingCount() {
    return this.waiting.size;
  }
}

const buffer = new ReorderBuffer();
assert.deepEqual(buffer.receive(2, 'b'), []);
assert.deepEqual(buffer.receive(3, 'c'), []);
assert.equal(buffer.waitingCount(), 2);
assert.deepEqual(buffer.receive(1, 'a'), ['a', 'b', 'c']);
assert.equal(buffer.waitingCount(), 0);
assert.deepEqual(buffer.receive(5, 'e'), []);
assert.deepEqual(buffer.receive(4, 'd'), ['d', 'e']);
assert.deepEqual(buffer.receive(2, 'again'), []); // old duplicate
assert.deepEqual(buffer.receive(7, 'g'), []); // additional test: a gap at 6
assert.deepEqual(buffer.receive(7, 'dup'), []); // a duplicate of a waiting event
assert.equal(buffer.waitingCount(), 1);
console.log('Solution 40: all tests passed');
```

**Approach:** The buffer must find an early event by its sequence number as soon as its predecessor is released, which is a lookup by key, so a `Map` fits. The only other state is `nextSeq`. After storing an arrival, the loop releases `nextSeq`, `nextSeq + 1`, ... for as long as the Map has them. Anything older than `nextSeq`, or already waiting, is a duplicate and is ignored. Each event is stored once and released once, so the work per event is constant.

**Dry run:** the calls from the example:

| Call | `waiting` after storing | Released | `nextSeq` after |
|---|---|---|---|
| `receive(2, 'b')` | `{2}` | none (1 is missing) | 1 |
| `receive(3, 'c')` | `{2, 3}` | none | 1 |
| `receive(1, 'a')` | `{1, 2, 3}` | 1, 2, 3 leave in order | 4 |
| `receive(5, 'e')` | `{5}` | none (4 is missing) | 4 |
| `receive(4, 'd')` | `{4, 5}` | 4, 5 leave in order | 6 |

**Time complexity:** O(1) average per stored event; one call can release many events, but each event is released once, so the total over all calls is O(n) for n events.

**Space complexity:** O(w) auxiliary, where w is the number of events waiting.

**Edge cases:** An old sequence number or one already waiting returns `[]`; a missing number holds everything after it.

**Additional test:** Event 7 waits while 6 is missing, and a second event 7 is ignored (asserted above).

### Solution 41: LFU Cache From Frequency Buckets

```js
const assert = require('node:assert/strict');

// Choice: a Map of entries, a Map from use count to a Set of keys, and the lowest count in use.
// Why: finding an entry is a lookup by key; the next victim is "the oldest key in the lowest
//      bucket", and a Set remembers insertion order, so its first key is that victim.
// Cost: O(1) average for get and put. Gave up: simplicity: three pieces of state to keep in step.
class LfuCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.entries = new Map(); // key -> { value, count }
    this.buckets = new Map(); // count -> Set of keys with that count (oldest first)
    this.lowest = 0;
  }

  size() {
    return this.entries.size;
  }

  frequencyOf(key) {
    return this.entries.has(key) ? this.entries.get(key).count : 0;
  }

  addToBucket(key, count) {
    if (!this.buckets.has(count)) {
      this.buckets.set(count, new Set());
    }
    this.buckets.get(count).add(key);
  }

  removeFromBucket(key, count) {
    const bucket = this.buckets.get(count);
    bucket.delete(key);
    if (bucket.size === 0) {
      this.buckets.delete(count);
      if (this.lowest === count) {
        this.lowest = count + 1; // the lowest bucket emptied: callers either move a key up or reset to 1
      }
    }
  }

  use(key) {
    const entry = this.entries.get(key);
    this.removeFromBucket(key, entry.count);
    entry.count += 1;
    this.addToBucket(key, entry.count);
  }

  get(key) {
    if (!this.entries.has(key)) {
      return undefined;
    }
    this.use(key);
    return this.entries.get(key).value;
  }

  put(key, value) {
    if (this.entries.has(key)) {
      this.entries.get(key).value = value;
      this.use(key);
      return;
    }
    if (this.entries.size === this.capacity) {
      const victim = this.buckets.get(this.lowest).values().next().value; // oldest key at the lowest count
      this.removeFromBucket(victim, this.lowest);
      this.entries.delete(victim);
    }
    this.entries.set(key, { value, count: 1 });
    this.addToBucket(key, 1);
    this.lowest = 1; // a new key always has the lowest possible count
  }
}

// A slow reference (scans for the victim) used only to cross-check.
class ScanLfu {
  constructor(capacity) {
    this.capacity = capacity;
    this.items = new Map();
    this.clock = 0;
  }
  get(key) {
    if (!this.items.has(key)) {
      return undefined;
    }
    const item = this.items.get(key);
    this.clock += 1;
    item.count += 1;
    item.last = this.clock;
    return item.value;
  }
  put(key, value) {
    this.clock += 1;
    if (this.items.has(key)) {
      const item = this.items.get(key);
      item.value = value;
      item.count += 1;
      item.last = this.clock;
      return;
    }
    if (this.items.size === this.capacity) {
      let victim = null;
      for (const [candidate, item] of this.items) {
        const best = victim === null ? null : this.items.get(victim);
        if (best === null || item.count < best.count || (item.count === best.count && item.last < best.last)) {
          victim = candidate;
        }
      }
      this.items.delete(victim);
    }
    this.items.set(key, { value, count: 1, last: this.clock });
  }
}

const cache = new LfuCache(2);
cache.put('a', 1);
cache.put('b', 2);
assert.equal(cache.get('a'), 1);
cache.put('c', 3); // b has the lowest count: evicted
assert.equal(cache.get('b'), undefined);
assert.equal(cache.get('c'), 3);
cache.put('d', 4); // a and c both have count 2; a was used longer ago: evicted
assert.equal(cache.get('a'), undefined);
assert.equal(cache.get('c'), 3);
assert.equal(cache.get('d'), 4);
assert.equal(cache.size(), 2);
assert.equal(cache.frequencyOf('c'), 3);
assert.equal(cache.frequencyOf('zzz'), 0);

// additional test: 5,000 pseudo-random operations agree with the slow reference
const fast = new LfuCache(5);
const slow = new ScanLfu(5);
let seed = 3;
for (let step = 0; step < 5000; step += 1) {
  seed = (seed * 75 + 74) % 65537;
  const key = 'k' + (seed % 12);
  if (seed % 3 === 0) {
    assert.equal(fast.get(key), slow.get(key));
  } else {
    fast.put(key, step);
    slow.put(key, step);
  }
}
for (let number = 0; number < 12; number += 1) {
  const key = 'k' + number;
  assert.equal(fast.frequencyOf(key), slow.items.has(key) ? slow.items.get(key).count : 0);
}
console.log('Solution 41: all tests passed');
```

**Approach:** The next victim is "among the entries with the fewest uses, the one used longest ago". The `buckets` map groups keys by use count, and because a `Set` keeps insertion order, the first key of the lowest bucket is exactly that victim, found without scanning. A use moves a key from its bucket to the next count's bucket (placing it last there, as the most recently used at that count). `lowest` tracks the smallest non-empty bucket: it moves up when the lowest bucket empties, and a new key resets it to 1. Empty buckets are deleted so `buckets.get(lowest)` always exists when the cache is full. The cross-check against a slow scanning version over 5,000 operations confirms the eviction choices agree.

**Dry run:** capacity 2 (`buckets` shown as `count: keys`):

| Call | `buckets` | `lowest` | Notes |
|---|---|---|---|
| `put('a')`, `put('b')` | `1: {a, b}` | 1 | both count 1 |
| `get('a')` | `1: {b}`, `2: {a}` | 1 | `a` moved up |
| `put('c')` | full: victim is the first key of bucket 1, `b`; then `1: {c}`, `2: {a}` | 1 | `b` evicted |
| `get('c')` | bucket 1 empties (it was `lowest`): `2: {a, c}` | 2 | `c` joined `a` |
| `put('d')` | full: victim is the first key of bucket 2, `a`; then `1: {d}`, `2: {c}` | 1 | `a` evicted |

**Time complexity:** O(1) average for `get` and `put`.

**Space complexity:** O(c) total, where c is the capacity.

**Edge cases:** Capacity 1; updating an existing key counts as a use and never evicts; the bucket for the lowest count may be created and deleted repeatedly.

**Additional test:** 5,000 pseudo-random operations match the scanning reference, including each key's final use count (asserted above).

### Solution 42: Set With Position Access

```js
const assert = require('node:assert/strict');

// Choice: an array of values plus a Map from value to its index.
// Why: "is it present / where is it?" wants a hash table, "what is at position i?" wants an array.
// Cost: O(1) average for every method. Gave up: insertion order (removal moves the last value).
class IndexedSet {
  constructor() {
    this.values = [];
    this.indexOf = new Map();
  }

  add(value) {
    if (this.indexOf.has(value)) {
      return false;
    }
    this.indexOf.set(value, this.values.length);
    this.values.push(value);
    return true;
  }

  remove(value) {
    if (!this.indexOf.has(value)) {
      return false;
    }
    const index = this.indexOf.get(value);
    const lastValue = this.values[this.values.length - 1];
    this.values[index] = lastValue; // fill the hole with the last value
    this.indexOf.set(lastValue, index); // its position changed
    this.values.pop();
    this.indexOf.delete(value); // after the set, so removing the last value works too
    return true;
  }

  has(value) {
    return this.indexOf.has(value);
  }

  at(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.values.length) {
      return undefined;
    }
    return this.values[index];
  }

  size() {
    return this.values.length;
  }
}

function assertInSync(set) {
  assert.equal(set.indexOf.size, set.values.length);
  for (let index = 0; index < set.values.length; index += 1) {
    assert.equal(set.indexOf.get(set.values[index]), index);
  }
}

const set = new IndexedSet();
for (const value of [10, 20, 30, 40]) {
  assert.equal(set.add(value), true);
}
assert.equal(set.add(20), false);
assert.equal(set.remove(20), true);
assert.equal(set.at(1), 40);
assert.equal(set.at(3), undefined);
assert.equal(set.has(20), false);
assert.equal(set.size(), 3);
assertInSync(set);

assert.equal(set.remove(30), true); // additional test: removing the last slot, and then the rest
assertInSync(set);
assert.equal(set.remove(10), true);
assert.equal(set.remove(40), true);
assert.equal(set.size(), 0);
assert.equal(set.remove(40), false);
assert.equal(set.add(20), true); // a removed value can come back
assert.equal(set.at(0), 20);
assertInSync(set);
console.log('Solution 42: all tests passed');
```

**Approach:** The array gives position access; the `Map` gives "where is this value?" in O(1). The only hard operation is `remove`: sliding later values left would be O(n) and would change many indexes in the Map. Moving the **last** value into the freed slot changes exactly one Map entry and keeps the array dense. If the removed value *is* the last one, the move copies it onto itself, and the final `delete` removes it from the Map, which is why the delete comes last. `assertInSync` checks the invariant after the changes: each value's recorded index points back at that value.

**Dry run:** values `[10, 20, 30, 40]`, then `remove(20)`:

| Step | `values` | `indexOf` |
|---|---|---|
| before | `[10, 20, 30, 40]` | `10:0, 20:1, 30:2, 40:3` |
| `index = 1`, `lastValue = 40`; `values[1] = 40` | `[10, 40, 30, 40]` | unchanged |
| `indexOf.set(40, 1)` | same | `40:1` |
| `values.pop()` | `[10, 40, 30]` | |
| `indexOf.delete(20)` | | `10:0, 40:1, 30:2` |

**Time complexity:** O(1) average per method.

**Space complexity:** O(n) total for n values.

**Edge cases:** Removing the last value; removing the only value; adding a duplicate; invalid indexes.

**Additional test:** Removing every value one by one leaves an empty set, and a removed value can be added again (asserted above).

### Solution 43: Sliding-Window Rate Limiter Per User

```js
const assert = require('node:assert/strict');

// Choice: a Map from user to a log of allowed request times (an array with a moving start).
// Why: each request asks about ONE user's recent requests (a lookup by key), and old times
//      expire from the front like a queue.
// Cost: O(1) amortized per request; memory is at most about 2 * limit timestamps per user.
// Gave up: the one- or two-number state of Problems 25 and 38, for exact window behaviour.
class SlidingLogLimiter {
  constructor(limit, windowSize) {
    this.limit = limit;
    this.windowSize = windowSize;
    this.users = new Map();
  }

  expire(entry, time) {
    while (entry.start < entry.times.length && entry.times[entry.start] <= time - this.windowSize) {
      entry.start += 1; // move the front instead of sliding the array
    }
  }

  allow(user, time) {
    let entry = this.users.get(user);
    if (entry === undefined) {
      entry = { times: [], start: 0 };
      this.users.set(user, entry);
    }
    this.expire(entry, time);
    let allowed = false;
    if (entry.times.length - entry.start < this.limit) {
      entry.times.push(time); // only allowed requests are logged
      allowed = true;
    }
    if (entry.start > 0 && entry.start * 2 >= entry.times.length) {
      entry.times = entry.times.slice(entry.start); // rebuild so dead slots do not pile up
      entry.start = 0;
    }
    return allowed;
  }

  forgetIdle(time) {
    let removed = 0;
    for (const [user, entry] of this.users) {
      this.expire(entry, time);
      if (entry.start === entry.times.length) {
        this.users.delete(user); // nothing live: forget the user entirely
        removed += 1;
      }
    }
    return removed;
  }

  storedCount() {
    let total = 0;
    for (const entry of this.users.values()) {
      total += entry.times.length - entry.start;
    }
    return total;
  }
}

const limiter = new SlidingLogLimiter(2, 10);
assert.deepEqual([8, 9, 10, 11].map((time) => limiter.allow('a', time)), [true, true, false, false]);
assert.equal(limiter.allow('a', 18), true); // 8 has expired, 9 is still live
assert.equal(limiter.allow('a', 18), false);

const steady = new SlidingLogLimiter(3, 10); // additional test: memory stays small over a long run
let allowedCount = 0;
for (let time = 0; time < 1000; time += 1) {
  if (steady.allow('u', time)) {
    allowedCount += 1;
  }
}
assert.equal(allowedCount, 300); // exactly 3 per 10 time units
assert.ok(steady.users.get('u').times.length <= 2 * 3 + 1);

const idle = new SlidingLogLimiter(2, 10);
idle.allow('a', 1);
idle.allow('a', 2);
idle.allow('b', 5);
assert.equal(idle.storedCount(), 3);
assert.equal(idle.forgetIdle(12), 1); // a's times 1 and 2 have expired; b's 5 is live
assert.equal(idle.storedCount(), 1);
assert.equal(idle.forgetIdle(30), 1);
assert.equal(idle.storedCount(), 0);
console.log('Solution 43: all tests passed');
```

**Approach:** Each user's log holds the times of their allowed requests, oldest first, so expiry only ever removes from the front. Moving a `start` index forward instead of calling `shift` avoids sliding the array. The decision is "expire, count, decide": drop times `<= time - windowSize`, count what is left, and allow the request only if the count is below the limit. When at least half of the array is dead slots, the live part is copied into a fresh array, so memory stays proportional to the limit instead of the number of requests ever made. `forgetIdle` is the cleanup that stops a Map of users from growing forever.

**Dry run:** limit 2, window 10:

| Call | Expire (`t <= time - 10`) | Live times | Decision | Log after |
|---|---|---|---|---|
| `allow('a', 8)` | none | 0 | `true` | `[8]` |
| `allow('a', 9)` | none | 1 | `true` | `[8, 9]` |
| `allow('a', 10)` | `8 <= 0`? no | 2 | `false` | `[8, 9]` |
| `allow('a', 11)` | `8 <= 1`? no | 2 | `false` | `[8, 9]` |
| `allow('a', 18)` | `8 <= 8`: expire 8 (`start` 1) | 1 (`9`) | `true` | `[8, 9, 18]`, then rebuilt as `[9, 18]` |

**Time complexity:** O(1) amortized per `allow` (each timestamp is added once and expired once); O(u) for `forgetIdle` and `storedCount`, where u is the number of users.

**Space complexity:** O(limit) per user, O(users * limit) in total.

**Edge cases:** A new user starts with an empty log; refused requests are not logged; a user whose log has fully expired can be forgotten.

**Additional test:** Over 1,000 time units a steady stream is allowed exactly 3 times per 10 units (300 in total) while the stored log stays at most 7 entries (asserted above).

### Solution 44: Autocomplete That Learns

```js
const assert = require('node:assert/strict');

// Provided: first index whose word is >= text, or the length. About log2(n) comparisons.
function insertionIndex(sortedWords, text) {
  let low = 0;
  let high = sortedWords.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    if (sortedWords[middle] < text) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

// Choice: a Map of counts (word -> times typed) plus a sorted array of the distinct words.
// Why: counting wants lookup by key; prefix search wants neighbours, which a sorted array keeps together.
// Cost: record is O(1) for a known word and O(n) for a new word (splice); suggest is
//       O(log n + b log b) for a prefix block of b words.
// Gave up: cheap insertion of brand-new words, which are rare compared with suggestions.
class LearningAutocomplete {
  constructor() {
    this.words = [];
    this.counts = new Map();
  }

  record(word) {
    const count = this.counts.get(word) || 0;
    if (count === 0) {
      this.words.splice(insertionIndex(this.words, word), 0, word); // first time: keep the array sorted
    }
    this.counts.set(word, count + 1);
  }

  suggest(prefix, limit) {
    const block = [];
    let index = insertionIndex(this.words, prefix); // jump to the start of the prefix block
    while (index < this.words.length && this.words[index].startsWith(prefix)) {
      block.push(this.words[index]);
      index += 1;
    }
    // sort is stable, so words with equal counts stay in alphabetical order
    block.sort((first, second) => this.counts.get(second) - this.counts.get(first));
    return block.slice(0, limit);
  }
}

const box = new LearningAutocomplete();
for (const [word, times] of [['car', 3], ['cat', 5], ['cart', 1], ['dog', 2]]) {
  for (let typed = 0; typed < times; typed += 1) {
    box.record(word);
  }
}
assert.deepEqual(box.words, ['car', 'cart', 'cat', 'dog']);
assert.deepEqual(box.suggest('ca', 2), ['cat', 'car']);
assert.deepEqual(box.suggest('ca', 10), ['cat', 'car', 'cart']);
assert.deepEqual(box.suggest('x', 3), []);
assert.deepEqual(box.suggest('ca', 0), []);
for (let typed = 0; typed < 5; typed += 1) {
  box.record('cart'); // additional test: counts change the order
}
assert.deepEqual(box.suggest('ca', 1), ['cart']);
assert.deepEqual(box.suggest('', 2), ['cart', 'cat']); // the empty prefix matches every word
console.log('Solution 44: all tests passed');
```

**Approach:** Two questions, two structures. "How often was this word typed?" is a lookup by key, so a `Map` holds the counts. "Which words start with this prefix?" needs neighbours, so a sorted array holds the distinct words and `insertionIndex` jumps to the start of the prefix block. A word enters the array only the first time it is seen (its count is still 0); later `record` calls only change the count. Inside `suggest`, the block is already alphabetical, and because `sort` is stable, sorting only by count (descending) leaves equal counts in alphabetical order.

**Dry run:** after the recordings (`car` 3, `cat` 5, `cart` 1, `dog` 2), `suggest('ca', 2)`:

| Step | Value |
|---|---|
| `words` | `['car', 'cart', 'cat', 'dog']` |
| `insertionIndex(words, 'ca')` | 0 (`car >= ca`) |
| collect while words start with `ca` | block `['car', 'cart', 'cat']`; `dog` stops it |
| sort by count descending | `cat` (5), `car` (3), `cart` (1) |
| `slice(0, 2)` | `['cat', 'car']` |

**Time complexity:** `record`: O(log n) to find the spot, plus O(n) for the splice on a new word; `suggest`: O(log n + b log b) for a block of b words.

**Space complexity:** O(n) total for n distinct words.

**Edge cases:** Unknown prefix gives `[]`; `limit` 0 gives `[]`; the empty prefix suggests from all words.

**Additional test:** After five more typings of `cart` it has the highest count and comes first (asserted above).

### Solution 45: Tabs With Most-Recent Switching

```js
const assert = require('node:assert/strict');

// Choice: two plain arrays: tabs in opening order, and tab ids in order of use (newest last).
// Why: the manager has two different orders over the same tabs, and a person has dozens of tabs
//      at most, so an O(n) scan per call is not noticeable.
// Cost: O(n) per call, n = number of open tabs. Gave up: O(1) lookups, which a Map by id would
//       give if tabs numbered in the thousands.
class TabManager {
  constructor() {
    this.tabs = [];
    this.recent = [];
    this.nextId = 1;
    this.active = null;
  }

  positionOfTab(id) {
    for (let position = 0; position < this.tabs.length; position += 1) {
      if (this.tabs[position].id === id) {
        return position;
      }
    }
    return -1;
  }

  markUsed(id) {
    const at = this.recent.indexOf(id);
    if (at !== -1) {
      this.recent.splice(at, 1);
    }
    this.recent.push(id); // the most recently used id is always last
  }

  open(title) {
    const id = this.nextId;
    this.nextId += 1;
    this.tabs.push({ id, title });
    this.markUsed(id);
    this.active = id;
    return id;
  }

  activate(id) {
    if (this.positionOfTab(id) === -1) {
      return false;
    }
    this.markUsed(id);
    this.active = id;
    return true;
  }

  close(id) {
    const position = this.positionOfTab(id);
    if (position === -1) {
      return false;
    }
    this.tabs.splice(position, 1);
    this.recent.splice(this.recent.indexOf(id), 1); // both lists must forget the tab
    if (this.active === id) {
      this.active = this.recent.length > 0 ? this.recent[this.recent.length - 1] : null;
    }
    return true;
  }

  activeId() {
    return this.active;
  }

  titlesInOrder() {
    return this.tabs.map((tab) => tab.title);
  }
}

const manager = new TabManager();
assert.equal(manager.open('a'), 1);
assert.equal(manager.open('b'), 2);
assert.equal(manager.open('c'), 3);
assert.equal(manager.activeId(), 3);
assert.equal(manager.activate(1), true);
assert.equal(manager.close(1), true);
assert.equal(manager.activeId(), 3);
assert.equal(manager.close(3), true);
assert.equal(manager.activeId(), 2);
assert.deepEqual(manager.titlesInOrder(), ['b']);
assert.equal(manager.close(2), true);
assert.equal(manager.activeId(), null);
assert.equal(manager.activate(99), false); // additional test: unknown ids
assert.equal(manager.close(99), false);

const other = new TabManager(); // closing a tab that is not active keeps the active tab
other.open('x');
other.open('y');
other.open('z');
other.close(1);
assert.equal(other.activeId(), 3);
assert.deepEqual(other.recent, [2, 3]);
assert.deepEqual(other.titlesInOrder(), ['y', 'z']);
console.log('Solution 45: all tests passed');
```

**Approach:** Tabs are displayed in the order they were opened, but "where do I go after closing this one?" is answered by recency, so the manager keeps two orders. `tabs` holds the opening order; `recent` holds ids in order of use, newest last, with no repeats. Using a tab removes its id from `recent` (if present) and appends it again. Closing removes the tab from **both** arrays; if it was active, the new active tab is the last id of `recent`. With only dozens of tabs the O(n) scans are not noticeable, so the simple arrays beat a more elaborate design (the lesson's small-*n* rule).

**Dry run:** `open a, b, c`, `activate(1)`, `close(1)`:

| Call | `tabs` (ids) | `recent` | `active` |
|---|---|---|---|
| `open` three times | `[1, 2, 3]` | `[1, 2, 3]` | 3 |
| `activate(1)` | `[1, 2, 3]` | `[2, 3, 1]` | 1 |
| `close(1)` | `[2, 3]` | `[2, 3]` | 3 (the last of `recent`) |
| `close(3)` | `[2]` | `[2]` | 2 |

**Time complexity:** O(n) per call, where n is the number of open tabs.

**Space complexity:** O(n) total.

**Edge cases:** Closing the last tab makes `active` null; unknown ids return `false`; closing an inactive tab leaves `active` unchanged.

**Additional test:** Closing the inactive tab 1 keeps tab 3 active and leaves `recent` as `[2, 3]` (asserted above).

### Solution 46: Leaderboard With Updates and Rank Queries

```js
const assert = require('node:assert/strict');

// Provided: the index where (score, name) belongs: higher scores first, ties by name.
function insertionPoint(entries, score, name) {
  let low = 0;
  let high = entries.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    const entry = entries[middle];
    const entryComesBefore = entry.score > score || (entry.score === score && entry.name < name);
    if (entryComesBefore) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

// Choice: a Map (name -> score) plus an array of { name, score } sorted by score, then name.
// Why: "score of this name" is a lookup by key; "rank" is a position in a sorted order. Each
//      question gets the structure that answers it cheaply.
// Cost: scoreOf O(1); rankOf O(log n); setScore O(n) because of the splices; top O(k).
// Gave up: cheap updates. Reads far outnumber updates on a leaderboard.
class LiveLeaderboard {
  constructor() {
    this.scores = new Map();
    this.entries = [];
  }

  setScore(name, score) {
    if (this.scores.has(name)) {
      const oldIndex = insertionPoint(this.entries, this.scores.get(name), name);
      this.entries.splice(oldIndex, 1); // remove the old entry first
    }
    this.scores.set(name, score);
    this.entries.splice(insertionPoint(this.entries, score, name), 0, { name, score });
  }

  scoreOf(name) {
    return this.scores.get(name);
  }

  rankOf(name) {
    if (!this.scores.has(name)) {
      return -1;
    }
    return insertionPoint(this.entries, this.scores.get(name), name) + 1;
  }

  top(k) {
    return this.entries.slice(0, k).map((entry) => entry.name);
  }
}

const board = new LiveLeaderboard();
board.setScore('ann', 50);
board.setScore('bob', 80);
board.setScore('cy', 50);
assert.deepEqual(board.top(3), ['bob', 'ann', 'cy']);
assert.equal(board.rankOf('cy'), 3);
board.setScore('cy', 90);
assert.deepEqual(board.top(3), ['cy', 'bob', 'ann']);
assert.equal(board.rankOf('ann'), 3);
assert.equal(board.scoreOf('cy'), 90);
assert.equal(board.scoreOf('zed'), undefined);
assert.equal(board.rankOf('zed'), -1);

// additional test: 400 pseudo-random updates checked against a brute-force sort
const many = new LiveLeaderboard();
let seed = 11;
for (let step = 0; step < 400; step += 1) {
  seed = (seed * 75 + 74) % 65537;
  many.setScore('p' + (seed % 20), (seed >> 3) % 50);
}
const expected = [...many.scores].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1));
assert.deepEqual(many.top(100), expected.map((pair) => pair[0]));
expected.forEach((pair, index) => {
  assert.equal(many.rankOf(pair[0]), index + 1);
});
assert.equal(many.entries.length, many.scores.size); // the two structures agree
console.log('Solution 46: all tests passed');
```

**Approach:** Two questions, two structures. The `Map` answers "what is this player's score?", which is also what we need to **find** the player's entry in the sorted array: the helper turns `(score, name)` into the entry's index in O(log n). An update removes the old entry (found that way), records the new score, and inserts a new entry at its new position. Rank is the same helper call plus one, so no scan is needed, unlike Problem 26. Ties are fully ordered by name, so the pair `(score, name)` identifies exactly one position, which is what makes the helper's answer for an existing player precise.

**Dry run:** `ann 50`, `bob 80`, `cy 50`, then `setScore('cy', 90)`:

| Call | `entries` after | `scores` |
|---|---|---|
| three `setScore` calls | `[bob 80, ann 50, cy 50]` | `ann 50, bob 80, cy 50` |
| `setScore('cy', 90)`: old index = `insertionPoint(entries, 50, 'cy')` = 2, splice it out | `[bob 80, ann 50]` | |
| set the Map entry; new index = `insertionPoint(entries, 90, 'cy')` = 0, insert | `[cy 90, bob 80, ann 50]` | `cy 90` |
| `rankOf('ann')`: `insertionPoint(entries, 50, 'ann')` is 2, plus 1 | | rank 3 |

**Time complexity:** `scoreOf` O(1); `rankOf` O(log n); `setScore` O(n) (the two splices); `top(k)` O(k), where n is the number of players.

**Space complexity:** O(n) total.

**Edge cases:** Unknown names give `undefined` and `-1`; a player set to the same score keeps their position; equal scores are ordered by name.

**Additional test:** After 400 random updates of 20 players, `top` and every `rankOf` match a brute-force sort (asserted above).

### Solution 47: Moving Median With a Queue and a Sorted Window

```js
const assert = require('node:assert/strict');

// Provided: first index whose value is >= target, or the length. About log2(n) comparisons.
function firstIndexAtLeast(sortedValues, target) {
  let low = 0;
  let high = sortedValues.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    if (sortedValues[middle] < target) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

// Choice: a queue of arrivals (which reading expires?) plus a sorted array of the window (what is the middle?).
// Why: expiry follows arrival order; the median is a rank, and a sorted array reads a rank in O(1).
// Cost: add is O(w) because of the splices (w = window size); median is O(1).
// Gave up: cheap inserts. Two heaps would update faster, but cost far more code for a small window.
class MovingMedian {
  constructor(windowSize) {
    this.windowSize = windowSize;
    this.arrivals = [];
    this.front = 0;
    this.sorted = [];
  }

  add(value) {
    this.arrivals.push(value);
    this.sorted.splice(firstIndexAtLeast(this.sorted, value), 0, value);
    if (this.arrivals.length - this.front > this.windowSize) {
      const oldest = this.arrivals[this.front];
      this.front += 1; // the queue advances without sliding items
      this.sorted.splice(firstIndexAtLeast(this.sorted, oldest), 1); // the sorted window forgets it
    }
  }

  median() {
    if (this.sorted.length === 0) {
      return undefined;
    }
    return this.sorted[Math.floor((this.sorted.length - 1) / 2)];
  }

  count() {
    return this.sorted.length;
  }
}

const window3 = new MovingMedian(3);
const medians = [];
for (const value of [5, 1, 3, 9, 7, 7]) {
  window3.add(value);
  medians.push(window3.median());
}
assert.deepEqual(medians, [5, 1, 3, 3, 7, 7]);
assert.equal(window3.count(), 3);
assert.equal(new MovingMedian(2).median(), undefined);

const single = new MovingMedian(1); // a window of one value: the median is the latest value
single.add(8);
single.add(2);
assert.equal(single.median(), 2);
assert.equal(single.count(), 1);

// additional test: 500 pseudo-random values checked against a brute-force sort of the last 4
const rolling = new MovingMedian(4);
const history = [];
let seed = 5;
for (let step = 0; step < 500; step += 1) {
  seed = (seed * 75 + 74) % 65537;
  const value = seed % 40;
  history.push(value);
  rolling.add(value);
  const lastFour = history.slice(-4).sort((a, b) => a - b);
  assert.equal(rolling.median(), lastFour[Math.floor((lastFour.length - 1) / 2)]);
  assert.equal(rolling.count(), lastFour.length);
}
console.log('Solution 47: all tests passed');
```

**Approach:** Two different questions need two different orders. The arrivals array, read through a moving `front` index, is a queue: the oldest reading is always at `front`. The sorted array holds exactly the values of the current window in ascending order, so the median is one array read. Adding a value inserts it into the sorted array at the position found by halving; when the window is over-full, the oldest arrival is found in the queue and removed from the sorted array the same way. The invariant is that `sorted` always holds exactly the arrivals from `front` onwards, which the brute-force cross-check confirms. Removing "an equal value" is safe because equal values are interchangeable in a sorted list.

**Dry run:** window 3, adding `5, 1, 3, 9`:

| Add | `arrivals` from `front` | `sorted` | Median (index `floor((length - 1) / 2)`) |
|---|---|---|---|
| 5 | `[5]` | `[5]` | 5 |
| 1 | `[5, 1]` | `[1, 5]` | index 0: 1 |
| 3 | `[5, 1, 3]` | `[1, 3, 5]` | index 1: 3 |
| 9 | `[1, 3, 9]` (5 dropped: `front` is 1) | `[1, 3, 9]` | index 1: 3 |

**Time complexity:** O(w) per `add` (the splices), where w is the window size; O(1) for `median` and `count`.

**Space complexity:** O(w) for the window plus the arrivals array (which keeps old readings; the queues topic shows how to compact it).

**Edge cases:** An empty window has no median; a window of 1 returns the latest value; equal values are inserted and removed correctly.

**Additional test:** 500 pseudo-random values match a brute-force median of the last 4 values after every add (asserted above).

### Solution 48: Rank Structures for a Growing Workload

```js
const assert = require('node:assert/strict');

function rankStructures(costTable, startSize, operationLog) {
  const rows = [];
  for (const name of Object.keys(costTable)) {
    const costs = costTable[name];
    let supportsAll = true;
    for (const operation of operationLog) {
      if (!Object.hasOwn(costs, operation)) {
        supportsAll = false;
        break;
      }
    }
    if (!supportsAll) {
      continue; // a structure that cannot do every logged operation is not a candidate
    }

    let size = startSize;
    let total = 0;
    for (const operation of operationLog) {
      total += costs[operation](size); // pay for the CURRENT size
      if (operation === 'add') {
        size += 1;
      } else if (operation === 'remove') {
        size = Math.max(0, size - 1);
      }
    }
    rows.push({ name, total });
  }

  rows.sort((first, second) => {
    if (first.total !== second.total) {
      return first.total - second.total;
    }
    return first.name < second.name ? -1 : 1; // equal totals: alphabetical
  });
  return rows.map((row) => row.name);
}

const table = {
  'unsorted array': { add: (n) => 1, find: (n) => n, remove: (n) => n },
  'hash table': { add: (n) => 3, find: (n) => 3, remove: (n) => 3 },
  stack: { add: (n) => 1, remove: (n) => 1 },
};
assert.deepEqual(rankStructures(table, 100, ['add', 'add', 'find', 'remove']), ['hash table', 'unsorted array']);
assert.deepEqual(rankStructures(table, 100, ['add', 'remove']), ['stack', 'hash table', 'unsorted array']);
assert.deepEqual(rankStructures(table, 0, []), ['hash table', 'stack', 'unsorted array']); // all totals 0: alphabetical

const sizeDependent = {
  halver: { add: (n) => Math.floor(n / 2), find: (n) => 1 },
  flat: { add: (n) => 5, find: (n) => 5 },
};
// additional test: the same two structures rank differently at different sizes
// size 100: halver pays 50 + 50 + 51 for the three adds and 1 for the find = 152; flat pays 20
assert.deepEqual(rankStructures(sizeDependent, 100, ['add', 'add', 'add', 'find']), ['flat', 'halver']);
// size 10: halver pays 5 + 1 = 6; flat pays 10
assert.deepEqual(rankStructures(sizeDependent, 10, ['add', 'find']), ['halver', 'flat']);
const shrinking = { counter: { remove: (n) => n } };
assert.deepEqual(rankStructures(shrinking, 1, ['remove', 'remove']), ['counter']); // the size never goes below 0
console.log('Solution 48: all tests passed');
```

**Approach:** Each candidate is simulated on its own, from the same starting size. Because a cost is a function of the **current** number of items, the simulation must update the size after every operation. Candidates that lack a cost function for any logged operation are skipped before simulating. The final sort orders rows by total, and equal totals by name, so the answer is deterministic. This generalises Problem 6: costs that grow with `n` are exactly why "the best structure" can change as a system grows.

**Dry run:** start size 100, log `['add', 'add', 'find', 'remove']`, structure `'unsorted array'`:

| Operation | `size` before | Cost added | `total` | `size` after |
|---|---|---|---|---|
| `add` | 100 | 1 | 1 | 101 |
| `add` | 101 | 1 | 2 | 102 |
| `find` | 102 | 102 | 104 | 102 |
| `remove` | 102 | 102 | 206 | 101 |

`'hash table'` totals 12, and `stack` is skipped because it has no `find`. The ranking is `['hash table', 'unsorted array']`.

**Time complexity:** O(s * m + s log s), where s is the number of structures and m the log length (assuming each cost function is O(1)).

**Space complexity:** O(s) auxiliary for the result rows.

**Edge cases:** An empty log gives all-zero totals and an alphabetical order; a `remove` at size 0 keeps the size at 0; a structure missing any logged operation is excluded.

**Additional test:** A size-dependent cost function ranks differently for two logs (asserted above).

### Solution 49: Inventory With Prefix Search

```js
const assert = require('node:assert/strict');

// Provided: first index whose name is >= text, or the length. About log2(n) steps.
function firstNameAtLeast(sortedNames, text) {
  let low = 0;
  let high = sortedNames.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    if (sortedNames[middle] < text) {
      low = middle + 1;
    } else {
      high = middle;
    }
  }
  return low;
}

// Choice: a Map from sku to { name, quantity }, plus a sorted array of the product names.
// Why: stock questions are lookups by sku (Map); "names starting with ..." needs neighbours,
//      which the sorted array keeps together. The sorted array also checks name uniqueness.
// Cost: quantityOf O(1) average; searchByPrefix O(log n + k); add and remove O(n) for the splice.
// Gave up: cheap add and remove, which are rare next to lookups and searches.
class ProductCatalog {
  constructor() {
    this.products = new Map();
    this.sortedNames = [];
  }

  add(sku, name, quantity) {
    if (this.products.has(sku)) {
      return false;
    }
    const index = firstNameAtLeast(this.sortedNames, name);
    if (this.sortedNames[index] === name) {
      return false; // the name is taken
    }
    this.products.set(sku, { name, quantity });
    this.sortedNames.splice(index, 0, name);
    return true;
  }

  quantityOf(sku) {
    const product = this.products.get(sku);
    return product === undefined ? 0 : product.quantity;
  }

  remove(sku) {
    const product = this.products.get(sku);
    if (product === undefined) {
      return false;
    }
    this.sortedNames.splice(firstNameAtLeast(this.sortedNames, product.name), 1);
    this.products.delete(sku); // both structures forget the product
    return true;
  }

  searchByPrefix(prefix, limit) {
    const matches = [];
    let index = firstNameAtLeast(this.sortedNames, prefix);
    while (index < this.sortedNames.length && matches.length < limit && this.sortedNames[index].startsWith(prefix)) {
      matches.push(this.sortedNames[index]);
      index += 1;
    }
    return matches;
  }

  count() {
    return this.products.size;
  }
}

const catalog = new ProductCatalog();
assert.equal(catalog.add('A1', 'bolt', 10), true);
assert.equal(catalog.add('B2', 'bolt-large', 5), true);
assert.equal(catalog.add('C3', 'nut', 20), true);
assert.equal(catalog.add('D4', 'nut', 1), false); // the name is taken
assert.equal(catalog.add('A1', 'washer', 1), false); // the sku is taken
assert.deepEqual(catalog.searchByPrefix('bol', 5), ['bolt', 'bolt-large']);
assert.deepEqual(catalog.searchByPrefix('bol', 1), ['bolt']);
assert.equal(catalog.quantityOf('B2'), 5);
assert.equal(catalog.remove('A1'), true);
assert.deepEqual(catalog.searchByPrefix('bol', 5), ['bolt-large']);
assert.equal(catalog.quantityOf('A1'), 0);
assert.equal(catalog.remove('A1'), false);
assert.equal(catalog.count(), 2);
assert.equal(catalog.sortedNames.length, catalog.products.size); // the invariant

assert.equal(catalog.add('E5', 'bolt', 2), true); // additional test: a removed name can return
assert.deepEqual(catalog.searchByPrefix('', 10), ['bolt', 'bolt-large', 'nut']);
assert.deepEqual(catalog.searchByPrefix('zzz', 10), []);
assert.equal(catalog.sortedNames.length, catalog.products.size);
console.log('Solution 49: all tests passed');
```

**Approach:** Staff ask two different kinds of questions, so each gets its own structure: stock by SKU is a lookup by key (`Map`), and name prefixes need neighbours (a sorted array with a halving search). The sorted array can even answer "is this name taken?" by looking at the element at the insertion index, so no third structure is needed. The invariant is that the sorted names are exactly the names of the products in the `Map`: `add` changes both, `remove` changes both, and the last assertions check their sizes. Notice what was given up: add and remove cost O(n) for the `splice`, which is fine because lookups and searches dominate.

**Dry run:** `add('A1', 'bolt')`, `add('B2', 'bolt-large')`, `add('C3', 'nut')`, then `searchByPrefix('bol', 5)`:

| Step | `sortedNames` | Notes |
|---|---|---|
| after the three adds | `['bolt', 'bolt-large', 'nut']` | each name inserted at `firstNameAtLeast` |
| `firstNameAtLeast(names, 'bol')` | | 0 (`'bolt' >= 'bol'`) |
| read forward | `bolt`, `bolt-large` start with `bol`; `nut` does not | stop |

The result is `['bolt', 'bolt-large']`.

**Time complexity:** `quantityOf` O(1) average; `searchByPrefix` O(log n + k); `add` and `remove` O(n) because of the splice, where n is the number of products and k the number of names read.

**Space complexity:** O(n) total.

**Edge cases:** A taken SKU or name is refused with no change; removing an unknown SKU returns `false`; an empty prefix lists names from the start.

**Additional test:** After `'bolt'` was removed, adding it again under a new SKU works, and the empty prefix lists all names (asserted above).

### Solution 50: Kanban Board With Constant-Time Moves

```js
const assert = require('node:assert/strict');

// Choice: a Map from column to a Set of task ids (ordered), plus a Map from task id to its column.
// Why: a column needs arrival order and cheap removal from anywhere (a Set gives both), and
//      "where is this task?" is a lookup by key (the second Map).
// Cost: O(1) average for add, move, remove and columnOf; tasksIn is O(k) for k tasks in the column.
// Gave up: simplicity. Two structures describe the same tasks, so every method updates both.
class KanbanBoard {
  constructor(columnNames) {
    this.tasksByColumn = new Map();
    for (const name of columnNames) {
      this.tasksByColumn.set(name, new Set());
    }
    this.columnById = new Map();
  }

  add(taskId, column) {
    if (this.columnById.has(taskId) || !this.tasksByColumn.has(column)) {
      return false;
    }
    this.tasksByColumn.get(column).add(taskId);
    this.columnById.set(taskId, column);
    return true;
  }

  move(taskId, toColumn) {
    if (!this.columnById.has(taskId) || !this.tasksByColumn.has(toColumn)) {
      return false;
    }
    const fromColumn = this.columnById.get(taskId);
    this.tasksByColumn.get(fromColumn).delete(taskId); // leave the old column first
    this.tasksByColumn.get(toColumn).add(taskId); // the task arrives last in the new column
    this.columnById.set(taskId, toColumn);
    return true;
  }

  remove(taskId) {
    if (!this.columnById.has(taskId)) {
      return false;
    }
    this.tasksByColumn.get(this.columnById.get(taskId)).delete(taskId);
    this.columnById.delete(taskId);
    return true;
  }

  columnOf(taskId) {
    return this.columnById.get(taskId);
  }

  tasksIn(column) {
    return this.tasksByColumn.has(column) ? [...this.tasksByColumn.get(column)] : [];
  }

  taskCount() {
    return this.columnById.size;
  }
}

function assertInSync(board) {
  let inColumns = 0;
  for (const [column, ids] of board.tasksByColumn) {
    for (const id of ids) {
      assert.equal(board.columnById.get(id), column); // every task's recorded column matches
      inColumns += 1;
    }
  }
  assert.equal(inColumns, board.columnById.size); // and no task is missing from either side
}

const board = new KanbanBoard(['todo', 'doing', 'done']);
assert.equal(board.add('t1', 'todo'), true);
assert.equal(board.add('t2', 'todo'), true);
assert.equal(board.add('t3', 'doing'), true);
assert.equal(board.move('t1', 'doing'), true);
assert.deepEqual(board.tasksIn('doing'), ['t3', 't1']);
assert.deepEqual(board.tasksIn('todo'), ['t2']);
assert.equal(board.columnOf('t1'), 'doing');
assert.equal(board.move('t9', 'done'), false);
assert.equal(board.move('t2', 'review'), false);
assert.equal(board.add('t1', 'done'), false); // the task already exists
assert.equal(board.add('t4', 'review'), false); // the column does not exist
assertInSync(board);

assert.equal(board.move('t3', 'doing'), true); // additional test: moving within a column sends the task last
assert.deepEqual(board.tasksIn('doing'), ['t1', 't3']);
assert.equal(board.remove('t1'), true);
assert.equal(board.remove('t1'), false);
assert.equal(board.taskCount(), 2);
assert.deepEqual(board.tasksIn('nope'), []);
assert.equal(board.columnOf('t1'), undefined);
assertInSync(board);
console.log('Solution 50: all tests passed');
```

**Approach:** The board is asked two kinds of questions, so it keeps two views of the same tasks. Each column is a `Set`: it remembers the order tasks arrived and can delete any task in O(1), which an array cannot (removing from the middle slides everything after it). The second `Map` answers "which column is this task in?" without searching all the columns. A move touches three things, the old column's `Set`, the new column's `Set` and the task's recorded column, and `move` changes all three in one method, so the **invariant** (each task is in exactly one column, and `columnById` names it) cannot be broken from outside. `assertInSync` tests that invariant after the changes. The price is the duplicated bookkeeping: that is what was given up for O(1) moves.

**Dry run:** `move('t1', 'doing')` with `todo = {t1, t2}`, `doing = {t3}`:

| Step | `todo` | `doing` | `columnById` for `t1` |
|---|---|---|---|
| before | `{t1, t2}` | `{t3}` | `todo` |
| `fromColumn` is `'todo'`; delete `t1` there | `{t2}` | `{t3}` | `todo` |
| add `t1` to `doing` | `{t2}` | `{t3, t1}` | `todo` |
| set the recorded column | `{t2}` | `{t3, t1}` | `doing` |

**Time complexity:** O(1) average for `add`, `move`, `remove`, `columnOf` and `taskCount`; O(k) for `tasksIn`, where k is the number of tasks in that column.

**Space complexity:** O(t) total for t tasks (each task appears once in a column `Set` and once in `columnById`).

**Edge cases:** Unknown tasks and columns are refused with no change; moving within the same column sends the task to the end; an unknown column lists no tasks.

**Additional test:** Moving `t3` to the column it is already in puts it after `t1`, and removing a task clears it from both structures (asserted above).

