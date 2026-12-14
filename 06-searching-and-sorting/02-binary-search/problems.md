# Binary Search: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Linear Search](../01-linear-search/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write binary search from memory in its iterative and recursive forms, with a safe middle, an inclusive range and moves that always step past the middle.
- State the invariant ("if the target exists, it is inside `low..high`") and use it to explain why the answer, the `-1` result and the termination are correct.
- Recognise and repair the classic bugs: `low < high`, `low = mid`, a fractional middle, `if (index)` and comparing the wrong thing.
- Report a miss as an insertion position, and use that position to keep an array sorted.
- Search sorted strings, descending lists, sorted records by a key and by several keys, and data ordered by a custom comparison.
- Count probes, relate them to `log2 n`, and measure the worst and the average case by running the code.
- Use binary search inside larger tasks: batches of queries, pair sums, common items, interval lookups, a sorted-list class.
- Decide when binary search does not apply because the data is unsorted, or the structure cannot jump to the middle.

## The concept in brief

Binary search finds a target in **sorted** data by keeping a **search range** `low..high` (both ends included) and probing its middle. If the middle item is the target, stop. If it is too small, everything up to the middle is too small, so the range becomes `mid + 1..high`. If it is too big, the range becomes `low..mid - 1`. When `low > high` the range is empty and the target is absent. At that moment `low` is the position where the target would be inserted. Each probe halves the range, so `n` items need at most `floor(log2 n) + 1` probes.

| Part | Iterative template |
|---|---|
| Start | `low = 0`, `high = length - 1` |
| Loop | `while (low <= high)` |
| Middle | `mid = low + Math.floor((high - low) / 2)` |
| Found | `items[mid] === target`, return `mid` |
| Too small | `low = mid + 1` |
| Too big | `high = mid - 1` |
| Missing | return `-1` (or `low` for the insertion position) |

## Syntax and important rules

There is no new syntax. Rules for every problem:

1. **Sorted input is a promise from the caller.** The problems say "sorted ascending" unless they say otherwise. Do not sort the input, and never call `sort`.
2. **Compare keys, not whole records.** For records, read the key first. For strings, `<` compares by letter code, so capitals come before lowercase letters.
3. **Always move past `mid`.** Use `mid + 1` and `mid - 1`, never `mid`.
4. **Use `!== -1`** to test a result, never `if (index)`.
5. **Do not use `indexOf`, `includes` or `find`** to do the searching, and do not slice the array in a recursive search: pass `low` and `high`.
6. **A search only reads.** Do not change the input unless the problem says so.
7. **State the cost:** `O(log n)` time for a search; say what `n` is and separate auxiliary space from the input.
8. **Test the edges:** empty list, one item, first item, last item, a missing small value and a missing big value.

## Worked examples

### Worked Example 1: Find a Locker Number

**Restate the task.** Lockers are numbered in increasing order along a corridor. Given the list of locker numbers and a wanted number, return its position in the list, or `-1` if the corridor has no such locker.

**Inputs and outputs.** Input: `sortedLockers` (numbers, ascending, all different) and `wanted` (a number). Output: a position or `-1`.

**Example by hand.** `sortedLockers = [12, 18, 25, 31, 47, 52, 66]`, `wanted = 47`. Probe the middle (position 3, number 31): too small, so only positions 4 to 6 remain. Probe position 5 (52): too big, so only position 4 remains. Probe position 4: 47, found.

**Thinking about the range.** Keep the promise "if the locker exists, its position is between `low` and `high`". It holds at the start. When the probed number is too small, the probed position and everything before it can be dropped, so `low = mid + 1`; when it is too big, `high = mid - 1`. When `low > high` nothing is left and the locker does not exist.

**Pseudocode.**

```text
low = 0, high = last position
while low <= high:
    mid = low + floor((high - low) / 2)
    if sortedLockers[mid] equals wanted: return mid
    if sortedLockers[mid] < wanted: low = mid + 1
    else: high = mid - 1
return -1
```

**Code, with a test and its verified output.**

```js
function findLocker(sortedLockers, wanted) {
  let low = 0;
  let high = sortedLockers.length - 1;

  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedLockers[mid] === wanted) {
      return mid;
    }
    if (sortedLockers[mid] < wanted) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const corridor = [12, 18, 25, 31, 47, 52, 66];
console.log(findLocker(corridor, 47));
console.log(findLocker(corridor, 20));
console.log(findLocker(corridor, 12));
console.log(findLocker([], 5));
```

```output
4
-1
0
-1
```

**Why it works, by trace.** For 47: `(low 0, high 6, mid 3)` sees 31, so `low = 4`. `(4, 6, 5)` sees 52, so `high = 4`. `(4, 4, 4)` sees 47: return 4. For 20: `(0, 6, 3)` sees 31, `high = 2`; `(0, 2, 1)` sees 18, `low = 2`; `(2, 2, 2)` sees 25, `high = 1`; now `low > high`, so return `-1`. Time O(log n), auxiliary space O(1).

### Worked Example 2: Search With a Probe Counter

**Restate the task.** Return both the position and the number of probes the search used, as `{ position, probes }`. A probe is one look at the middle item. Count the probes even when the target is missing.

**Inputs and outputs.** Input: `sortedNumbers`, `target`. Output: an object with `position` (or `-1`) and `probes` (0 for an empty list).

**Example by hand.** `[12, 18, 25, 31, 47, 52, 66]`, target 25: probe position 3 (31), probe position 1 (18), probe position 2 (25): found after 3 probes. Target 20 misses after the same 3 probes.

**Thinking.** Add `probes += 1` right after computing `mid`, so every pass counts exactly once, and return the counter on both exits.

**Pseudocode.**

```text
probes = 0
loop as usual:
    mid = ...
    probes = probes + 1
    found -> return { position: mid, probes }
return { position: -1, probes }
```

**Code, with a test and its verified output.**

```js
function searchWithProbeCount(sortedNumbers, target) {
  let probes = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;

  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    probes += 1;
    if (sortedNumbers[mid] === target) {
      return { position: mid, probes };
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return { position: -1, probes };
}

const corridor = [12, 18, 25, 31, 47, 52, 66];
console.log(searchWithProbeCount(corridor, 25));
console.log(searchWithProbeCount(corridor, 20));
console.log(searchWithProbeCount(corridor, 31));
console.log(searchWithProbeCount([], 5));
```

```output
{ position: 2, probes: 3 }
{ position: -1, probes: 3 }
{ position: 3, probes: 1 }
{ position: -1, probes: 0 }
```

**Why it works, by trace.** The middle (31) is found by the first probe. For target 25 the probes look at 31, 18 and 25. For target 20 they look at 31, 18 and 25 again and then the range is empty. A list of 7 items allows at most 3 probes. Time O(log n), auxiliary space O(1).

## How to use this file

1. **Pick the next problem in order.** Each adds a small idea to the ones before it.
2. **Read the statement twice,** then check the `Example` block.
3. **Try before you peek.** Open the hints one at a time. Hint 3 gives the idea, never the finished code.
4. **Dry run on paper** with a `low / high / mid` table. It catches most off-by-one mistakes before you run anything.
5. **Write your code in a separate file** (for example `problem-07.js`) and call your function on the examples.
6. **Only then read the solution,** compare approaches, and run the solution file to see the assertions pass.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 use one idea directly, 11 to 20 are variations and bug fixes), 21 to 30 are **Basic** (combining ideas and edge cases), 31 to 40 are **Intermediate** (less obvious approaches and a first optimisation), and 41 to 50 are **Medium** (interview-style applications). Unless a problem says otherwise, values in a list are all different.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Which Way From the Middle | Beginner | one probe and a three-way decision |
| 2 | Two Middles of an Even Range | Beginner | lower and upper middle without adding the ends |
| 3 | How Many Candidates Remain | Beginner | the size of an inclusive range, and an empty range |
| 4 | Shrink the Range | Beginner | `mid + 1` and `mid - 1` as range updates |
| 5 | Find a Number in a Sorted List | Beginner | the complete iterative search |
| 6 | Trace the Probes | Beginner | recording the middle positions a search looks at |
| 7 | Recursive Halving Search | Beginner | base case and two recursive calls on index ranges |
| 8 | Is It Listed | Beginner | turning a position into a yes or no, with position 0 |
| 9 | Which Copy Do You Get | Beginner | what the plain search returns among repeated values |
| 10 | Find a Name in an Alphabetical List | Beginner | comparing strings with `<` |
| 11 | Fix the Short-Sighted Loop | Beginner | repairing `low < high` |
| 12 | Fix the Stuck Loop | Beginner | repairing `low = mid` |
| 13 | Fix the Fractional Middle | Beginner | repairing a middle without `Math.floor` |
| 14 | Alphabetical Slot for a New Word | Beginner | insertion position in a list of strings |
| 15 | Open a Slot In Place | Beginner | shifting items right to insert at a found position |
| 16 | Biggest List for a Probe Budget | Beginner | each extra probe doubles the list size |
| 17 | Linear Versus Halving Count | Beginner | comparing the work of a scan and a halving search |
| 18 | Search a Descending List | Beginner | flipping the comparison |
| 19 | Find an Order by ID | Beginner | sorted records compared by one key |
| 20 | Which Values Does the Search Miss | Beginner | what an unsorted list does to the search |
| 21 | Verify an Insertion Claim | Basic | checking the "smaller left, bigger right" invariant |
| 22 | Case-Blind Word Lookup | Basic | comparing by the same normalised key that ordered the list |
| 23 | Worst Case in This Array | Basic | measuring the maximum probes by running every target |
| 24 | Recursive Insertion Position | Basic | returning `low` from the recursive base case |
| 25 | Find a Letter in a Sorted String | Basic | indexing a string as if it were an array |
| 26 | Search Within Given Positions | Basic | starting from bounds other than the array ends |
| 27 | Search Either Order | Basic | detecting the direction before searching |
| 28 | Remove by Search | Basic | search, then shift items left in place |
| 29 | Fix the Falsy Zero | Basic | testing results with `!== -1` |
| 30 | Batch Lookups | Basic | answering many targets with repeated searches |
| 31 | Find by Full Name | Intermediate | comparing two keys in order |
| 32 | Search With a Comparator | Intermediate | a search driven by a three-way compare function |
| 33 | Common Items by Binary Search | Intermediate | one search per item and its cost |
| 34 | Pair Sum by Binary Search | Intermediate | searching only the positions to the right |
| 35 | Same Search, Exclusive High End | Intermediate | the half-open style and its different invariant |
| 36 | Sorted Number List Class | Intermediate | a class that keeps itself sorted with binary search |
| 37 | Watch the Range Shrink | Intermediate | termination: the range size at every pass |
| 38 | Check the Promise on Every Pass | Intermediate | testing the invariant against a shrinking rule |
| 39 | Which Booking Covers This Time | Intermediate | a three-way decision on an interval, not an equality |
| 40 | Lower or Upper Middle | Intermediate | comparing two middle choices by probes |
| 41 | Search an Endless Sorted Feed | Medium | doubling to find a bound, then halving |
| 42 | Could This Be a Search Trace | Medium | reasoning backwards from the probes |
| 43 | Find the Magic Index | Medium | searching on a derived value, item minus position |
| 44 | Search Across Two Pages | Medium | a virtual index over two arrays |
| 45 | Search a Sorted List With Blank Slots | Medium | stepping to the nearest filled slot when the middle is empty |
| 46 | Average Probes for a Hit | Medium | measuring the average case, not only the worst |
| 47 | Find a Release by Version Number | Medium | a comparison that is not plain string order |
| 48 | Reuse the Range for Sorted Queries | Medium | carrying `low` from one search into the next |
| 49 | A Search You Can Step Through | Medium | a class holding the state of a paused search |
| 50 | Sorted Contact Book | Medium | add, update, look up and remove on a sorted list of records |

## Problems

### Problem 01: Which Way From the Middle

- **Difficulty:** Beginner
- **Concepts:** the middle position, a three-way comparison
- **Problem description:** One pass of binary search is a single decision. Write `directionFromMiddle(sortedNumbers, target)` so that it looks at **only the middle item** and says what the search would do next: `'found'` when the middle item equals the target, `'go left'` when the target is smaller than the middle item, `'go right'` when it is larger, and `'empty'` when the list has no items. For a list of `n` items the middle position is `Math.floor((n - 1) / 2)`, the lower middle.
- **Input:** `sortedNumbers`, numbers in ascending order (possibly empty); `target`, a number.
- **Output:** one of the four strings.
- **Constraints:** `0 <= sortedNumbers.length <= 1000`. Look at one item only; no loop is needed.
- **Example:**

  ```text
  Input:  directionFromMiddle([10, 20, 30, 40, 50], 30)
  Output: found
  Input:  directionFromMiddle([10, 20, 30, 40, 50], 20)
  Output: go left
  Input:  directionFromMiddle([10, 20, 30, 40], 40)
  Output: go right
  Input:  directionFromMiddle([], 5)
  Output: empty
  ```

- **Explanation:** Five items have their middle at position 2, which holds 30. For four items the middle position is `Math.floor(3 / 2)`, which is 1, holding 20; the target 40 is larger, so the search would go right.
- **Hints:**
  - **Hint 1:** Which position is the middle of 5 items? Of 4 items? Of 0 items?
  - **Hint 2:** Handle the empty list first, then read the middle item once into a `const`.
  - **Hint 3:** If the list is empty return `'empty'`. Otherwise compute `middle = Math.floor((length - 1) / 2)`. Equal gives `'found'`, a smaller target gives `'go left'`, anything else gives `'go right'`.
- **Starter code:**

  ```js
  function directionFromMiddle(sortedNumbers, target) {
    // TODO: look at the middle item only and return 'found', 'go left', 'go right' or 'empty'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Two Middles of an Even Range

- **Difficulty:** Beginner
- **Concepts:** lower middle, upper middle, formulas that never add `low + high`
- **Problem description:** A range of positions from `low` to `high` (both included) has one middle when it holds an odd number of positions and **two** middles when the number is even: for positions 0 to 3 the middles are 1 and 2. Write `middlePositions(low, high)` that returns `[lowerMiddle, upperMiddle]`. Work from the distance `high - low` and never compute `low + high`, so the answer stays correct for huge numbers.
- **Input:** `low` and `high`, whole numbers with `0 <= low <= high <= Number.MAX_SAFE_INTEGER`.
- **Output:** an array of two whole numbers.
- **Constraints:** do not add `low` and `high` together. Both results are whole numbers from `low` to `high`.
- **Example:**

  ```text
  Input:  middlePositions(0, 3)
  Output: [1, 2]
  Input:  middlePositions(0, 4)
  Output: [2, 2]
  Input:  middlePositions(7, 7)
  Output: [7, 7]
  Input:  middlePositions(9007199254740980, 9007199254740989)
  Output: [9007199254740984, 9007199254740985]
  ```

- **Explanation:** For 0 to 3 the distance is 3 and half of it, rounded down, is 1. The lower middle is 1 step above `low` (1) and the upper middle is 1 step below `high` (2). For 0 to 4 the distance is 4, half is 2, and both formulas give 2: an odd count has one middle.
- **Hints:**
  - **Hint 1:** Positions 0 to 3: which two positions are in the middle? What is `high - low`?
  - **Hint 2:** Let `half = Math.floor((high - low) / 2)`.
  - **Hint 3:** The lower middle is `half` steps above `low`. The upper middle is `half` steps below `high`.
- **Starter code:**

  ```js
  function middlePositions(low, high) {
    // TODO: return [lowerMiddle, upperMiddle] without computing low + high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: How Many Candidates Remain

- **Difficulty:** Beginner
- **Concepts:** inclusive range size, an empty range
- **Problem description:** The search range `low..high` includes both ends, so the number of positions still in play is `high - low + 1`. When `low` has passed `high` the range is empty and the answer is 0, however far apart they are. Write `candidatesLeft(low, high)`. Binary search stops exactly when this count reaches 0.
- **Input:** `low` and `high`, whole numbers (`high` may be `-1` for an empty array).
- **Output:** the count of positions from `low` to `high` inclusive, never negative.
- **Constraints:** `-1 <= low, high <= 1000000`.
- **Example:**

  ```text
  Input:  candidatesLeft(0, 9)
  Output: 10
  Input:  candidatesLeft(4, 4)
  Output: 1
  Input:  candidatesLeft(5, 4)
  Output: 0
  Input:  candidatesLeft(7, 2)
  Output: 0
  ```

- **Explanation:** Positions 0 to 9 are ten positions. A range with `low === high` has exactly one candidate. When `low` is greater than `high` nothing is left, and a negative count would make no sense.
- **Hints:**
  - **Hint 1:** Count the positions 4, 5, 6: how does `6 - 4` compare with the count?
  - **Hint 2:** The count is `high - low + 1` when `low <= high`.
  - **Hint 3:** A range whose `low` has passed `high` has no candidates. Otherwise count both ends, which is one more than the difference.
- **Starter code:**

  ```js
  function candidatesLeft(low, high) {
    // TODO: return how many positions lie between low and high, both included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Shrink the Range

- **Difficulty:** Beginner
- **Concepts:** `mid + 1`, `mid - 1`, never keeping `mid`
- **Problem description:** After probing `mid`, the search throws away the probed position and the side that cannot hold the target. Write `shrinkRange(low, high, mid, verdict)` that returns the new range as `{ low, high }`. The `verdict` is `'too small'` when the item at `mid` is smaller than the target (the target is to the right) or `'too big'` when it is bigger (the target is to the left). Do not change the input values; build a new object.
- **Input:** `low`, `high`, `mid`: whole numbers with `low <= mid <= high`; `verdict`: `'too small'` or `'too big'`.
- **Output:** an object `{ low, high }`. It describes an empty range when `low > high`.
- **Constraints:** `mid` must never stay inside the new range.
- **Example:**

  ```text
  Input:  shrinkRange(0, 10, 5, 'too small')
  Output: { low: 6, high: 10 }
  Input:  shrinkRange(0, 10, 5, 'too big')
  Output: { low: 0, high: 4 }
  Input:  shrinkRange(3, 3, 3, 'too big')
  Output: { low: 3, high: 2 }
  ```

- **Explanation:** A middle that is too small removes positions `low` to `mid`, so the new `low` is 6. A middle that is too big removes `mid` to `high`, so the new `high` is 4. In the last example one candidate was left and it was too big, so the range became empty (`low` 3 is greater than `high` 2).
- **Hints:**
  - **Hint 1:** Which positions can still hold the target after a "too small" verdict?
  - **Hint 2:** Only one of `low` and `high` changes each time.
  - **Hint 3:** After `'too small'` the new `low` is the position just after `mid`; after `'too big'` the new `high` is the position just before `mid`. The other end stays as it was.
- **Starter code:**

  ```js
  function shrinkRange(low, high, mid, verdict) {
    // TODO: return { low, high } for the range that is left after the verdict
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Find a Number in a Sorted List

- **Difficulty:** Beginner
- **Concepts:** the complete iterative search, not-found result
- **Problem description:** Write `binarySearch(sortedNumbers, target)` that returns the position of `target` in a list sorted ascending, or `-1` when the target is not there. Use an inclusive range, the middle `low + Math.floor((high - low) / 2)`, and move past `mid` on every pass. Do not use `indexOf`, `includes` or `find`.
- **Input:** `sortedNumbers`, numbers ascending, all different (possibly empty); `target`, a number.
- **Output:** a position from 0 to `length - 1`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. The loop must end on its own.
- **Example:**

  ```text
  Input:  binarySearch([2, 5, 9, 14, 20, 27, 35, 44, 54], 27)
  Output: 5
  Input:  binarySearch([2, 5, 9, 14, 20, 27, 35, 44, 54], 54)
  Output: 8
  Input:  binarySearch([2, 5, 9, 14, 20, 27, 35, 44, 54], 10)
  Output: -1
  Input:  binarySearch([], 3)
  Output: -1
  ```

- **Explanation:** For 27 the first middle is position 4 (20, too small), then the range 5 to 8 has its middle at position 6 (35, too big), then the range 5 to 5 holds 27. For 10 the range shrinks until `low` passes `high`, and the search returns `-1`.
- **Hints:**
  - **Hint 1:** Which two variables describe the part of the list that could still hold the target?
  - **Hint 2:** Compute `mid` inside the loop, and keep going while `low <= high`.
  - **Hint 3:** Equal to the target: return `mid`. Smaller: `low = mid + 1`. Bigger: `high = mid - 1`. After the loop return `-1`.
- **Starter code:**

  ```js
  function binarySearch(sortedNumbers, target) {
    // TODO: return the position of target, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Trace the Probes

- **Difficulty:** Beginner
- **Concepts:** the sequence of middle positions, stopping on a hit or an empty range
- **Problem description:** A dry run of binary search is a list of the positions it probes. Write `probedIndexes(sortedNumbers, target)` that returns those positions as an array, in the order they are probed. The search stops after the probe that finds the target, or when the range becomes empty. Predict the answer for one of the examples on paper first, then check it with your code.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** an array of positions. It is empty when the list is empty.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use the inclusive range and the middle `low + Math.floor((high - low) / 2)`.
- **Example:**

  ```text
  Input:  probedIndexes([2, 5, 9, 14, 20, 27, 35, 44, 54], 35)
  Output: [4, 6]
  Input:  probedIndexes([2, 5, 9, 14, 20, 27, 35, 44, 54], 10)
  Output: [4, 1, 2, 3]
  Input:  probedIndexes([2, 5, 9, 14, 20, 27, 35, 44, 54], 2)
  Output: [4, 1, 0]
  Input:  probedIndexes([], 3)
  Output: []
  ```

- **Explanation:** For 35 the first middle is position 4 (20, too small), then the range 5 to 8 has its middle at 6, which holds 35. For 10 the probes are 4 (20, too big), 1 (5, too small), 2 (9, too small) and 3 (14, too big), and then the range is empty, so the list of probes ends there.
- **Hints:**
  - **Hint 1:** Do a normal binary search, but write down each `mid` as you go.
  - **Hint 2:** Keep an array of probes and `push` every `mid` right after computing it.
  - **Hint 3:** Inside the loop: compute `mid`, push it, then return the array if the item is the target; otherwise move `low` or `high`. After the loop return the array.
- **Starter code:**

  ```js
  function probedIndexes(sortedNumbers, target) {
    // TODO: return the positions probed, in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Recursive Halving Search

- **Difficulty:** Beginner
- **Concepts:** base case, two recursive calls on index ranges, `return` before each call
- **Problem description:** Write the search recursively. `searchRecursive(sortedNumbers, target)` is a wrapper that starts the search on the whole list by calling `searchBetween(sortedNumbers, target, low, high)`, which does the real work on positions `low` to `high`. Return the position of `target`, or `-1`. Pass `low` and `high` on every call; do not cut the array with `slice`, and do not use a loop.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`; and for the helper, the range `low` and `high`.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. The recursion depth stays at most `floor(log2 n) + 1`.
- **Example:**

  ```text
  Input:  searchRecursive([2, 5, 9, 14, 20, 27, 35, 44, 54], 35)
  Output: 6
  Input:  searchRecursive([2, 5, 9, 14, 20, 27, 35, 44, 54], 2)
  Output: 0
  Input:  searchRecursive([2, 5, 9, 14, 20, 27, 35, 44, 54], 10)
  Output: -1
  Input:  searchRecursive([], 3)
  Output: -1
  ```

- **Explanation:** For 35 the first call probes position 4 (20, too small) and calls itself on positions 5 to 8; that call probes position 6 and finds 35. For 10 the ranges shrink until `low > high`, and the base case returns `-1`.
- **Hints:**
  - **Hint 1:** What is the smallest question the function can answer without calling itself?
  - **Hint 2:** An empty range (`low > high`) is the base case. A probe that hits is the other way out.
  - **Hint 3:** If `low > high` return `-1`. Compute `mid`. If the item equals the target return `mid`. If it is smaller return the answer of the same function for `mid + 1` to `high`; otherwise return the answer for `low` to `mid - 1`.
- **Starter code:**

  ```js
  function searchRecursive(sortedNumbers, target) {
    return searchBetween(sortedNumbers, target, 0, sortedNumbers.length - 1);
  }

  function searchBetween(sortedNumbers, target, low, high) {
    // TODO: base case, then probe the middle and recurse on one side
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Is It Listed

- **Difficulty:** Beginner
- **Concepts:** turning a position into a yes or no, position 0
- **Problem description:** A club keeps its member numbers sorted. Write `isMemberListed(sortedNumbers, target)` that answers `true` when the number is on the list and `false` otherwise. Search with binary search, then convert the position to a boolean by comparing with `-1`. Remember that the first item sits at position 0, so asking "is the position truthy?" would be wrong.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  isMemberListed([4, 9, 12], 4)
  Output: true
  Input:  isMemberListed([4, 9, 12], 5)
  Output: false
  Input:  isMemberListed([4, 9, 12], 12)
  Output: true
  Input:  isMemberListed([], 1)
  Output: false
  ```

- **Explanation:** The number 4 is at position 0. The search returns 0, which is a perfectly good position, so the answer is `true`. For 5 the search returns `-1`, so the answer is `false`.
- **Hints:**
  - **Hint 1:** What does the search return for a hit at the very first position?
  - **Hint 2:** Only one value means "not found". Which one?
  - **Hint 3:** Run the search, then compare its result with the one value that means "not found".
- **Starter code:**

  ```js
  function isMemberListed(sortedNumbers, target) {
    // TODO: return true when target is in the sorted list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Which Copy Do You Get

- **Difficulty:** Beginner
- **Concepts:** repeated values, the standard loop returns whichever copy it meets first
- **Problem description:** In this problem a sorted list may contain the same value several times. Write `findAnyCopy(sortedNumbers, target)` with the standard loop (inclusive range, floored middle, `return mid` as soon as the middle item equals the target). It returns **one** position that holds the target, not necessarily the first or the last; finding the first copy needs the boundary versions from the next topic. Return `-1` when the target is absent.
- **Input:** `sortedNumbers`, numbers in non-decreasing order (repeats allowed, possibly empty); `target`, a number.
- **Output:** the position the standard loop returns, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  findAnyCopy([1, 2, 2, 2, 3], 2)
  Output: 2
  Input:  findAnyCopy([5, 5, 5, 5], 5)
  Output: 1
  Input:  findAnyCopy([4, 7, 7, 7, 7, 9], 7)
  Output: 2
  Input:  findAnyCopy([1, 2, 2, 3], 5)
  Output: -1
  ```

- **Explanation:** In `[1, 2, 2, 2, 3]` the first middle is position 2, which holds a 2, so the search stops there even though copies exist at positions 1 and 3. In `[5, 5, 5, 5]` the first middle is `floor(3 / 2) = 1`.
- **Hints:**
  - **Hint 1:** Which position is probed first, and does it hold the target?
  - **Hint 2:** The search stops at the first probe that hits, so the first probe decides the answer for these examples.
  - **Hint 3:** Write the normal search; do not add any code to look for earlier or later copies.
- **Starter code:**

  ```js
  function findAnyCopy(sortedNumbers, target) {
    // TODO: standard binary search; return the position it meets first, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Find a Name in an Alphabetical List

- **Difficulty:** Beginner
- **Concepts:** comparing strings with `<` and `===`
- **Problem description:** A class list is kept in alphabetical order. Write `findName(sortedNames, name)` that returns the position of `name`, or `-1`. Strings compare with `<` and `>` letter by letter by their character codes, so `'Aaron' < 'Asha'` is `true` and, because capital letters have smaller codes than lowercase ones, `'Bob' < 'alice'` is `true` as well. Assume the list was ordered by exactly this rule.
- **Input:** `sortedNames`, an array of different strings ordered by the plain `<` comparison (possibly empty); `name`, a string.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedNames.length <= 100000`. Exact match, case included.
- **Example:**

  ```text
  Input:  findName(['Asha', 'Bilal', 'Chen', 'Dara', 'Elif'], 'Chen')
  Output: 2
  Input:  findName(['Asha', 'Bilal', 'Chen', 'Dara', 'Elif'], 'Aaron')
  Output: -1
  Input:  findName(['Bob', 'alice'], 'alice')
  Output: 1
  Input:  findName([], 'Zed')
  Output: -1
  ```

- **Explanation:** `'Aaron'` sorts before `'Asha'` (the second letters are `a` and `s`), so it would belong before position 0 and is not on the list. In `['Bob', 'alice']` the capital `B` (code 66) comes before the lowercase `a` (code 97), so the list is sorted for `<`, and `'alice'` is at position 1.
- **Hints:**
  - **Hint 1:** Does the loop change when the items are strings instead of numbers?
  - **Hint 2:** Use `===` for equal and `<` for "comes before".
  - **Hint 3:** Same loop as for numbers: equal returns `mid`; `sortedNames[mid] < name` means the name is to the right, so `low = mid + 1`; otherwise `high = mid - 1`.
- **Starter code:**

  ```js
  function findName(sortedNames, name) {
    // TODO: binary search on strings; return the position or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Short-Sighted Loop

- **Difficulty:** Beginner
- **Concepts:** the loop condition `low <= high`, the last remaining candidate
- **Problem description:** The function below is meant to search a sorted list, but it sometimes answers `-1` for a value that is in the list. Run it on the examples, find the bug by tracing a failing case, and fix it. Change as little as possible.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** the position of `target`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  findShortSighted([10, 20, 30, 40, 50], 50)
  Output: 4
  Input:  findShortSighted([10, 20, 30, 40, 50], 20)
  Output: 1
  Input:  findShortSighted([7], 7)
  Output: 0
  Input:  findShortSighted([10, 20, 30], 25)
  Output: -1
  ```

- **Explanation:** The buggy version answers `-1` for the first three examples. Searching for 20 narrows the range to the single position 1, but the loop stops as soon as `low` equals `high`, before that last candidate is ever examined.
- **Hints:**
  - **Hint 1:** Trace the search for 20 with a `low / high / mid` table and watch the moment `low` equals `high`.
  - **Hint 2:** When `low === high`, how many candidates are left, and have they been examined?
  - **Hint 3:** One candidate left must still be examined, so the loop must keep running while `low` is **less than or equal to** `high`.
- **Starter code:**

  ```js
  function findShortSighted(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1;
    while (low < high) { // TODO: this condition is the bug
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] === target) {
        return mid;
      }
      if (sortedNumbers[mid] < target) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Stuck Loop

- **Difficulty:** Beginner
- **Concepts:** progress on every pass, `low = mid + 1`
- **Problem description:** This search never finishes for some inputs, because one range update keeps the probed position inside the range. A safety net throws an error after 100 passes, so the bug fails loudly instead of freezing your computer. Find the line that makes no progress, fix it, and keep the rest.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** the position of `target`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. No input may reach the safety net.
- **Example:**

  ```text
  Input:  findStuck([10, 20], 20)
  Output: 1
  Input:  findStuck([10, 20, 30, 40], 40)
  Output: 3
  Input:  findStuck([5], 5)
  Output: 0
  Input:  findStuck([10, 20], 15)
  Output: -1
  ```

- **Explanation:** For `[10, 20]` and target 20, the first middle is position 0 (10, too small). The buggy line sets `low = mid`, which is 0 again, so every later pass is identical. The correct update is `low = 1`.
- **Hints:**
  - **Hint 1:** Run `findStuck([10, 20], 20)` and read the error. Which two variables stopped changing?
  - **Hint 2:** The middle item has just been checked and rejected. Should its position stay in the range?
  - **Hint 3:** Move `low` one step past `mid`.
- **Starter code:**

  ```js
  function findStuck(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1;
    let passes = 0;
    while (low <= high) {
      passes += 1;
      if (passes > 100) {
        throw new Error('stuck: low and high stopped changing');
      }
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] === target) {
        return mid;
      }
      if (sortedNumbers[mid] < target) {
        low = mid; // TODO: this line is the bug
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Fractional Middle

- **Difficulty:** Beginner
- **Concepts:** `Math.floor`, array positions are whole numbers
- **Problem description:** This search works on some lists and fails on others, with no error message. It computes the middle as `(low + high) / 2`. When `low + high` is odd the result has a fraction, and an array has no position such as `1.5`: reading it gives `undefined`. Fix the middle so it is always a whole position between `low` and `high`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** the position of `target`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  findFractional([10, 20, 30, 40], 30)
  Output: 2
  Input:  findFractional([10, 20, 30, 40], 10)
  Output: 0
  Input:  findFractional([10, 20, 30, 40, 50], 50)
  Output: 4
  Input:  findFractional([10, 20, 30, 40], 25)
  Output: -1
  Input:  findFractional([], 1)
  Output: -1
  ```

- **Explanation:** With four items the first middle is `(0 + 3) / 2 = 1.5`, and `[10, 20, 30, 40][1.5]` is `undefined`. The buggy code treats that as "too big" and walks off the left end, so it answers `-1` for 30 and for 10. The fixed middle is position 1.
- **Hints:**
  - **Hint 1:** Print `mid` inside the loop for the list of four items.
  - **Hint 2:** Which `Math` function removes the fraction by rounding down?
  - **Hint 3:** Use `low + Math.floor((high - low) / 2)`; it also avoids adding the two ends.
- **Starter code:**

  ```js
  function findFractional(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1;
    while (low <= high) {
      const mid = (low + high) / 2; // TODO: this middle can be fractional
      if (sortedNumbers[mid] === target) {
        return mid;
      }
      if (sortedNumbers[mid] < target) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Alphabetical Slot for a New Word

- **Difficulty:** Beginner
- **Concepts:** insertion position, strings, the final value of `low`
- **Problem description:** A spelling list is kept in alphabetical order. Write `slotForWord(sortedWords, word)` that returns the position where `word` belongs: its own position if it is already listed, or the position where it would be inserted to keep the list in order. When the loop ends without a hit, `low` is that position.
- **Input:** `sortedWords`, different lowercase words in ascending order (possibly empty); `word`, a lowercase word.
- **Output:** a whole number from 0 to `sortedWords.length` inclusive.
- **Constraints:** `0 <= sortedWords.length <= 100000`. Do not change the list.
- **Example:**

  ```text
  Input:  slotForWord(['apple', 'cherry', 'grape', 'mango'], 'banana')
  Output: 1
  Input:  slotForWord(['apple', 'cherry', 'grape', 'mango'], 'grape')
  Output: 2
  Input:  slotForWord(['apple', 'cherry', 'grape', 'mango'], 'zebra')
  Output: 4
  Input:  slotForWord(['apple', 'cherry', 'grape', 'mango'], 'aardvark')
  Output: 0
  Input:  slotForWord([], 'kiwi')
  Output: 0
  ```

- **Explanation:** `'banana'` comes after `'apple'` and before `'cherry'`, so it would be inserted at position 1. `'zebra'` comes after every word, so its slot is the length of the list, 4, one past the last position.
- **Hints:**
  - **Hint 1:** What do you know about the words left of `low` and right of `high` when the loop ends?
  - **Hint 2:** After the loop `low` is one step past `high`, and those two groups meet.
  - **Hint 3:** Run the normal search. Return `mid` on a hit, and return `low` instead of `-1` after the loop.
- **Starter code:**

  ```js
  function slotForWord(sortedWords, word) {
    // TODO: return the position of word, or the position where it would be inserted
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Open a Slot In Place

- **Difficulty:** Beginner
- **Concepts:** insertion position, shifting items right from the back, changing an array in place
- **Problem description:** Write `insertInPlace(sortedNumbers, value)` that inserts `value` into the sorted array it receives so that the array stays sorted, and returns the position where it went. First find the position with binary search. Then make room by moving every item from that position onward **one step to the right, starting with the last item** (starting from the front would overwrite items before they are moved). Do not use `splice`, `unshift` or `sort`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `value`, a number that is **not** in the array.
- **Output:** the position where `value` was placed. The array itself is changed.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  insertInPlace([10, 20, 40], 30)
  Output: 2   (the array is now [10, 20, 30, 40])
  Input:  insertInPlace([10, 20, 40], 5)
  Output: 0   (the array is now [5, 10, 20, 40])
  Input:  insertInPlace([10, 20, 40], 50)
  Output: 3   (the array is now [10, 20, 40, 50])
  Input:  insertInPlace([], 7)
  Output: 0   (the array is now [7])
  ```

- **Explanation:** For 30 the search ends with `low = 2`. Moving from the back, 40 goes one step right (position 2 to 3), and then 30 is written at position 2. For 50 the position equals the length, so nothing needs to move and the value is written one past the end.
- **Hints:**
  - **Hint 1:** The final `low` of a failed search is the slot. Where must the items at and after it go?
  - **Hint 2:** Walk an index from the last position down to the slot, copying each item to `index + 1`.
  - **Hint 3:** Find the slot first. Then walk an index from the last position down to the slot, moving each item one place to the right, and finally write the value into the freed slot and return the slot.
- **Starter code:**

  ```js
  function insertInPlace(sortedNumbers, value) {
    // TODO: find the slot, shift items right from the back, write value, return the slot
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Biggest List for a Probe Budget

- **Difficulty:** Beginner
- **Concepts:** each probe doubles what can be handled, a doubling loop
- **Problem description:** Instead of asking "how many probes does a list of `n` items need?", turn the question around. Write `largestListFor(probes)` that returns the largest number of items a list may have so that binary search needs **at most** `probes` probes for any target. With 0 probes you can handle 0 items. With 1 probe you can handle 1 item. Every extra probe lets you handle the old size twice (one half on each side of the middle) plus the middle item itself. Use a loop that doubles; do not use `**` or `Math.pow`.
- **Input:** `probes`, a whole number.
- **Output:** the largest list length for that budget.
- **Constraints:** `0 <= probes <= 40`.
- **Example:**

  ```text
  Input:  largestListFor(0)
  Output: 0
  Input:  largestListFor(1)
  Output: 1
  Input:  largestListFor(3)
  Output: 7
  Input:  largestListFor(10)
  Output: 1023
  Input:  largestListFor(20)
  Output: 1048575
  ```

- **Explanation:** With 2 probes you can search 3 items: the first probe takes the middle, and each side holds one item that the second probe examines. With 3 probes each side may hold 3 items, so `3 + 3 + 1 = 7`. Twenty probes handle just over a million items.
- **Hints:**
  - **Hint 1:** Start from 0 items for 0 probes and work upward one probe at a time.
  - **Hint 2:** If `size` items can be handled with one probe fewer, how many items can be handled with one more probe?
  - **Hint 3:** Start from 0 items. For each probe, the new size is the old size counted twice (both sides of the middle) plus the middle item. Repeat once per probe.
- **Starter code:**

  ```js
  function largestListFor(probes) {
    // TODO: return the largest list length that needs at most that many probes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Linear Versus Halving Count

- **Difficulty:** Beginner
- **Concepts:** comparing two algorithms by counting, binary search is not always fewer steps
- **Problem description:** Write `compareSearchCosts(sortedNumbers, target)` that searches the same sorted list twice and reports how much work each way did, as `{ linear, binary }`. `linear` is the number of items a plain left-to-right scan looks at: it stops at the first match, and for a missing target it looks at every item (it does not use the sorted order to quit early). `binary` is the number of probes of the binary search.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** an object with two whole numbers.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  compareSearchCosts([2, 5, 9, 14, 20, 27, 35, 44, 54], 54)
  Output: { linear: 9, binary: 4 }
  Input:  compareSearchCosts([2, 5, 9, 14, 20, 27, 35, 44, 54], 2)
  Output: { linear: 1, binary: 3 }
  Input:  compareSearchCosts([2, 5, 9, 14, 20, 27, 35, 44, 54], 20)
  Output: { linear: 5, binary: 1 }
  Input:  compareSearchCosts([2, 5, 9, 14, 20, 27, 35, 44, 54], 10)
  Output: { linear: 9, binary: 4 }
  Input:  compareSearchCosts([], 3)
  Output: { linear: 0, binary: 0 }
  ```

- **Explanation:** The last item costs a scan 9 looks and binary search 4. The **first** item costs the scan only 1 look but binary search 3: halving does not always win on one lucky target, it wins in the worst case and on average. A missing value costs the scan all 9 looks.
- **Hints:**
  - **Hint 1:** Write the two searches as two separate loops, each with its own counter.
  - **Hint 2:** In the scan, add 1 before testing each item, and stop when it matches.
  - **Hint 3:** Scan: `linear = 0`; for each index add 1 and break on a match. Binary: add 1 to `binary` right after computing `mid`. Return both counters.
- **Starter code:**

  ```js
  function compareSearchCosts(sortedNumbers, target) {
    // TODO: return { linear, binary }, the number of looks for each way
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Search a Descending List

- **Difficulty:** Beginner
- **Concepts:** flipping the comparison for the opposite order
- **Problem description:** A leaderboard lists scores from highest to lowest. Write `findInDescending(descendingNumbers, target)` that returns the position of `target`, or `-1`. The order is reversed, so a middle item that is **smaller** than the target means the target is on the **left**, where the larger values are.
- **Input:** `descendingNumbers`, numbers in descending order, all different (possibly empty); `target`, a number.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= descendingNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  findInDescending([90, 70, 55, 40, 25, 10], 40)
  Output: 3
  Input:  findInDescending([90, 70, 55, 40, 25, 10], 90)
  Output: 0
  Input:  findInDescending([90, 70, 55, 40, 25, 10], 60)
  Output: -1
  Input:  findInDescending([], 1)
  Output: -1
  ```

- **Explanation:** For 40 the first middle is position 2 (55). In a descending list 55 is bigger than 40, so everything left of it is bigger too, and the target must be on the right: `low = 3`. The next middle is position 4 (25), which is smaller, so the target is on the left: `high = 3`, and position 3 holds 40.
- **Hints:**
  - **Hint 1:** In a descending list, are the items to the left of the middle bigger or smaller than it?
  - **Hint 2:** Decide which side to keep by comparing the middle item with the target, and make sure both branches still skip `mid`.
  - **Hint 3:** If the middle is **greater** than the target, set `low = mid + 1`; if it is **smaller**, set `high = mid - 1`.
- **Starter code:**

  ```js
  function findInDescending(descendingNumbers, target) {
    // TODO: binary search for a list sorted from largest to smallest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Find an Order by ID

- **Difficulty:** Beginner
- **Concepts:** sorted records, comparing a key, returning the record or `null`
- **Problem description:** A shop stores its orders sorted by `id`, smallest first. Write `findOrderById(orders, id)` that returns the order object whose `id` equals the given id, or `null` when there is no such order. Compare `orders[mid].id` with the id; never compare the whole order object. Return the very same object that is in the array, not a copy.
- **Input:** `orders`, an array of objects `{ id, customer, total }` with different whole-number ids in ascending order (possibly empty); `id`, a whole number.
- **Output:** the matching order object, or `null`.
- **Constraints:** `0 <= orders.length <= 100000`.
- **Example:**

  ```text
  Input:  orders = [{ id: 1004, customer: 'Mia', total: 20 }, { id: 1011, customer: 'Noor', total: 75 },
                    { id: 1020, customer: 'Omar', total: 12 }, { id: 1033, customer: 'Pia', total: 48 },
                    { id: 1051, customer: 'Quinn', total: 99 }]
  Input:  findOrderById(orders, 1020)
  Output: { id: 1020, customer: 'Omar', total: 12 }
  Input:  findOrderById(orders, 1021)
  Output: null
  Input:  findOrderById([], 5)
  Output: null
  ```

- **Explanation:** The middle order is the one with id 1020, which matches at once. For 1021 the search moves right to the orders with ids 1033 and 1051, then finds them too big or too small until the range is empty, so the answer is `null`.
- **Hints:**
  - **Hint 1:** Which property decides the order of the list?
  - **Hint 2:** Read `orders[mid].id` into a `const` and compare that with `id`.
  - **Hint 3:** Same loop as for numbers. On a hit return `orders[mid]`. After the loop return `null`.
- **Starter code:**

  ```js
  function findOrderById(orders, id) {
    // TODO: binary search on orders[mid].id; return the order object or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Which Values Does the Search Miss

- **Difficulty:** Beginner
- **Concepts:** the sorted precondition, silent wrong answers
- **Problem description:** Binary search gives wrong answers on data that is not sorted, with no error message. Write `missedValues(numbers)` that runs the standard binary search (inclusive range, floored middle) on `numbers` for **every value that is in the array** and returns the values for which the search wrongly answered `-1`, in the order they appear in the array. For a sorted array the answer is always an empty array.
- **Input:** `numbers`, an array of different numbers in any order (possibly empty).
- **Output:** an array of the values the search misses.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  missedValues([40, 10, 30, 20, 50])
  Output: [40, 10, 20]
  Input:  missedValues([10, 20, 30, 40, 50])
  Output: []
  Input:  missedValues([3, 1, 2])
  Output: [3]
  Input:  missedValues([5, 4, 3, 2, 1])
  Output: [5, 4, 2, 1]
  Input:  missedValues([])
  Output: []
  ```

- **Explanation:** In `[3, 1, 2]` the first probe is position 1 (value 1). It is smaller than 3, so the search discards the left, then probes position 2 (value 2), also smaller, and ends empty: the 3 at position 0 is missed. The value at the first middle position is always found.
- **Hints:**
  - **Hint 1:** First write the normal search as a helper that returns a position or `-1`.
  - **Hint 2:** Loop over every item of the array and search for that item.
  - **Hint 3:** For each value, if the search returns `-1`, `push` the value into the result array. Return the array at the end.
- **Starter code:**

  ```js
  function missedValues(numbers) {
    // TODO: return the values of numbers that binary search fails to find
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Verify an Insertion Claim

- **Difficulty:** Basic
- **Concepts:** the "smaller on the left, bigger on the right" invariant, checking a claim without searching
- **Problem description:** When a search for `target` fails, the final `low` is the slot where the target would be inserted. Write `isCorrectSlot(sortedNumbers, target, slot)` that checks such a claim: `slot` must be a whole number from 0 to the list length, every item before it must be smaller than `target`, and every item from it onward must be bigger. In a sorted list only the two neighbours of the slot need checking. A target that is already in the list has no valid slot.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number; `slot`, any number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(1) comparisons, no loop.
- **Example:**

  ```text
  Input:  isCorrectSlot([10, 20, 40], 30, 2)
  Output: true
  Input:  isCorrectSlot([10, 20, 40], 30, 1)
  Output: false
  Input:  isCorrectSlot([10, 20, 40], 20, 1)
  Output: false
  Input:  isCorrectSlot([10, 20, 40], 30, 7)
  Output: false
  Input:  isCorrectSlot([], 8, 0)
  Output: true
  ```

- **Explanation:** Slot 2 sits between 20 (smaller than 30) and 40 (bigger), so it is correct. Slot 1 would put 30 before the 20. In the fourth example 20 is already present, and slot 7 does not exist in a list of three items.
- **Hints:**
  - **Hint 1:** Which items touch the slot: the one just before it and the one at it?
  - **Hint 2:** A slot at 0 has no left neighbour and a slot equal to the length has no right neighbour; those sides are automatically fine.
  - **Hint 3:** Reject a slot that is not a whole number in range. Then both must hold: (`slot === 0` or the item at `slot - 1` is smaller than `target`) and (`slot === length` or the item at `slot` is bigger).
- **Starter code:**

  ```js
  function isCorrectSlot(sortedNumbers, target, slot) {
    // TODO: return true when target belongs exactly at position slot
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Case-Blind Word Lookup

- **Difficulty:** Basic
- **Concepts:** comparing by the same normalised key that ordered the list
- **Problem description:** A glossary is sorted **ignoring capital letters**, so `'Banana'` comes after `'apple'`. Write `findIgnoringCase(sortedWords, word)` that returns the position of the word, matching without regard to capitals (`'BANANA'` finds `'Banana'`), or `-1`. Comparing the raw strings with `<` would be wrong here, because a capital `B` sorts before a lowercase `a` in plain string order, which is not the order the list uses. Compare lower-cased versions on every probe.
- **Input:** `sortedWords`, different words ordered by their lower-case forms (possibly empty); `word`, a string.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedWords.length <= 100000`. No two listed words are equal ignoring case.
- **Example:**

  ```text
  Input:  findIgnoringCase(['apple', 'Banana', 'cherry', 'Date', 'elder'], 'BANANA')
  Output: 1
  Input:  findIgnoringCase(['apple', 'Banana', 'cherry', 'Date', 'elder'], 'date')
  Output: 3
  Input:  findIgnoringCase(['apple', 'Banana', 'cherry', 'Date', 'elder'], 'fig')
  Output: -1
  Input:  findIgnoringCase([], 'x')
  Output: -1
  ```

- **Explanation:** The list is ordered `apple, banana, cherry, date, elder` once capitals are ignored. Searching for `'date'`, the first middle is `'cherry'` (smaller), then the middle of the right part is `'Date'`, which equals `'date'` ignoring case.
- **Hints:**
  - **Hint 1:** What rule was used to order the list? The search must use the same rule.
  - **Hint 2:** Lower-case the wanted word once, and lower-case the middle word on each pass with `.toLowerCase()`.
  - **Hint 3:** Compare `wanted` with `midWord`: equal returns `mid`; `midWord < wanted` sets `low = mid + 1`; otherwise `high = mid - 1`.
- **Starter code:**

  ```js
  function findIgnoringCase(sortedWords, word) {
    // TODO: binary search comparing lower-case forms
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Worst Case in This Array

- **Difficulty:** Basic
- **Concepts:** measuring instead of trusting a formula, the maximum probes over every target
- **Problem description:** The lesson says a list of `n` items needs at most `floor(log2 n) + 1` probes. Check it by running. Write `worstCaseProbes(sortedNumbers)` that searches for **every item** of the list one by one, counts the probes of each search (one probe per look at the middle item), and returns the largest count. An empty list needs 0.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty).
- **Output:** a whole number: the largest probe count over all items.
- **Constraints:** `0 <= sortedNumbers.length <= 5000`.
- **Example:**

  ```text
  Input:  worstCaseProbes([])
  Output: 0
  Input:  worstCaseProbes([5])
  Output: 1
  Input:  worstCaseProbes([1, 2, 3])
  Output: 2
  Input:  worstCaseProbes([1, 2, 3, 4, 5, 6, 7])
  Output: 3
  Input:  worstCaseProbes([1, 2, 3, 4, 5, 6, 7, 8])
  Output: 4
  ```

- **Explanation:** In `[1, 2, 3]` the middle (2) is found in one probe and each of 1 and 3 in two, so the worst case is 2. Seven items fill three levels of probes exactly; the eighth item needs a fourth.
- **Hints:**
  - **Hint 1:** First write a function that counts the probes for one target.
  - **Hint 2:** Keep a variable `worst` and update it whenever a count is bigger.
  - **Hint 3:** For each index, count the probes for `sortedNumbers[index]`; if the count is greater than `worst`, store it. Return `worst`.
- **Starter code:**

  ```js
  function worstCaseProbes(sortedNumbers) {
    // TODO: return the largest probe count over all items in the list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Recursive Insertion Position

- **Difficulty:** Basic
- **Concepts:** returning `low` from a recursive base case
- **Problem description:** Write the insertion-position search recursively. `insertionPositionRecursive(sortedNumbers, target)` returns the position of `target` if it is in the list, or the position where it would be inserted to keep the list sorted, by calling `slotBetween(sortedNumbers, target, low, high)` on the whole list. In the recursive version the base case, the empty range, returns `low`. Use no loop and no `slice`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** a whole number from 0 to `sortedNumbers.length` inclusive.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  insertionPositionRecursive([10, 20, 40, 50], 30)
  Output: 2
  Input:  insertionPositionRecursive([10, 20, 40, 50], 10)
  Output: 0
  Input:  insertionPositionRecursive([10, 20, 40, 50], 60)
  Output: 4
  Input:  insertionPositionRecursive([10, 20, 40, 50], 5)
  Output: 0
  Input:  insertionPositionRecursive([], 8)
  Output: 0
  ```

- **Explanation:** For 30 the first call probes position 1 (20, too small) and recurses on positions 2 to 3; the next call probes position 2 (40, too big) and recurses on positions 2 to 1, an empty range whose `low` is 2.
- **Hints:**
  - **Hint 1:** In the loop version, what does the code return after the loop ends?
  - **Hint 2:** The recursive call that receives an empty range is the end of the loop.
  - **Hint 3:** If `low > high` return `low`. Otherwise compute `mid`; return `mid` on a hit; otherwise return the recursive answer for the right part or the left part.
- **Starter code:**

  ```js
  function insertionPositionRecursive(sortedNumbers, target) {
    return slotBetween(sortedNumbers, target, 0, sortedNumbers.length - 1);
  }

  function slotBetween(sortedNumbers, target, low, high) {
    // TODO: base case returns low; otherwise probe the middle and recurse
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Find a Letter in a Sorted String

- **Difficulty:** Basic
- **Concepts:** indexing a string, comparing one-character strings
- **Problem description:** A string can be searched like an array, because `text[position]` reads one character. Write `findLetter(sortedLetters, letter)` where `sortedLetters` is a string of different lowercase letters in alphabetical order, such as `'acefhkmpt'`. Return the position of `letter`, or `-1`. Do not use `indexOf`, `includes` or `search`.
- **Input:** `sortedLetters`, a string of different lowercase letters in alphabetical order (possibly empty); `letter`, a one-character string.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedLetters.length <= 26`.
- **Example:**

  ```text
  Input:  findLetter('acefhkmpt', 'h')
  Output: 4
  Input:  findLetter('acefhkmpt', 'a')
  Output: 0
  Input:  findLetter('acefhkmpt', 'z')
  Output: -1
  Input:  findLetter('', 'a')
  Output: -1
  Input:  findLetter('a', 'a')
  Output: 0
  ```

- **Explanation:** The string has 9 letters, so the first middle is position 4, which holds `'h'`. For `'z'` every probe says "too small", so `low` moves right until the range is empty.
- **Hints:**
  - **Hint 1:** What does `'acefhkmpt'[4]` give?
  - **Hint 2:** One-character strings compare with `<` in alphabetical order.
  - **Hint 3:** The loop is the numeric one with `sortedLetters[mid]` in place of the array item.
- **Starter code:**

  ```js
  function findLetter(sortedLetters, letter) {
    // TODO: binary search over the characters of the string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Search Within Given Positions

- **Difficulty:** Basic
- **Concepts:** starting the range somewhere other than the array ends
- **Problem description:** Sometimes only a section of a sorted array is of interest, for example the part that is in use. Write `searchBetweenPositions(sortedNumbers, target, start, end)` that searches only the positions `start` to `end` (both included) and returns the position of `target` **in the whole array**, or `-1` if it is not inside that section. A value that exists but sits outside the section still gives `-1`. When `start` is greater than `end` the section is empty.
- **Input:** `sortedNumbers`, numbers ascending and all different; `target`; `start` and `end`, whole numbers with `0 <= start` and `end < sortedNumbers.length` (`start > end` means an empty section).
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Do not copy the section into a new array.
- **Example:**

  ```text
  Input:  searchBetweenPositions([2, 5, 9, 14, 20, 27, 35, 44, 54], 27, 0, 8)
  Output: 5
  Input:  searchBetweenPositions([2, 5, 9, 14, 20, 27, 35, 44, 54], 27, 6, 8)
  Output: -1
  Input:  searchBetweenPositions([2, 5, 9, 14, 20, 27, 35, 44, 54], 35, 4, 6)
  Output: 6
  Input:  searchBetweenPositions([2, 5, 9, 14, 20, 27, 35, 44, 54], 9, 3, 2)
  Output: -1
  Input:  searchBetweenPositions([], 1, 0, -1)
  Output: -1
  ```

- **Explanation:** In the second example the 27 is at position 5, outside the section 6 to 8, so the answer is `-1`. In the third, the section 4 to 6 holds 20, 27 and 35; the middle (27) is too small, so the search moves right and finds 35 at position 6. A section from 3 to 2 is empty.
- **Hints:**
  - **Hint 1:** Where do `low` and `high` start in the ordinary search?
  - **Hint 2:** Start them at the section's ends instead. The rest of the loop is unchanged, and the positions it reports are already positions in the whole array.
  - **Hint 3:** `let low = start; let high = end;` then the normal loop. An empty section makes `low <= high` false at once.
- **Starter code:**

  ```js
  function searchBetweenPositions(sortedNumbers, target, start, end) {
    // TODO: binary search restricted to positions start..end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Search Either Order

- **Difficulty:** Basic
- **Concepts:** detecting the direction of the order, then searching
- **Problem description:** A list of numbers is sorted, but you do not know whether it runs from smallest to largest or from largest to smallest. Write `findInEitherOrder(numbers, target)` that decides the direction first and then searches. With different values, the list is ascending when its first item is smaller than its last item and descending otherwise. A list of zero or one item has no direction to decide.
- **Input:** `numbers`, different numbers sorted in one direction (possibly empty); `target`, a number.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= numbers.length <= 100000`. Decide the direction with O(1) work, not with a loop.
- **Example:**

  ```text
  Input:  findInEitherOrder([2, 5, 9, 14], 9)
  Output: 2
  Input:  findInEitherOrder([14, 9, 5, 2], 9)
  Output: 1
  Input:  findInEitherOrder([9, 5, 2], 4)
  Output: -1
  Input:  findInEitherOrder([7], 7)
  Output: 0
  Input:  findInEitherOrder([], 3)
  Output: -1
  ```

- **Explanation:** In `[14, 9, 5, 2]` the first item (14) is bigger than the last (2), so the list is descending: a middle item that is bigger than the target means the target is on the right. The search for 9 finds it at position 1.
- **Hints:**
  - **Hint 1:** Compare the first and the last item once, before the loop.
  - **Hint 2:** Store the answer in a boolean such as `ascending`, and use it inside the loop to decide which side to keep.
  - **Hint 3:** If the middle item is smaller than the target, the target is on the right when ascending and on the left when descending. Write that as one condition using `ascending`.
- **Starter code:**

  ```js
  function findInEitherOrder(numbers, target) {
    // TODO: decide ascending or descending, then binary search
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Remove by Search

- **Difficulty:** Basic
- **Concepts:** search first, then close the gap by shifting left
- **Problem description:** Write `removeSorted(sortedNumbers, value)` that removes `value` from a sorted array **in place** and returns `true`, or returns `false` and leaves the array untouched when the value is not there. Find the position with binary search. Then move every later item one step to the left, starting with the item right after the gap, and finally drop the leftover last slot with `pop()`. Do not use `splice` or `filter`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `value`, a number.
- **Output:** `true` when an item was removed, otherwise `false`. The array itself is changed.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  removeSorted([10, 20, 30, 40], 20)
  Output: true   (the array is now [10, 30, 40])
  Input:  removeSorted([10, 20, 30, 40], 25)
  Output: false  (the array is still [10, 20, 30, 40])
  Input:  removeSorted([10, 20, 30, 40], 40)
  Output: true   (the array is now [10, 20, 30])
  Input:  removeSorted([], 5)
  Output: false
  ```

- **Explanation:** For 20 the search finds position 1. The items 30 and 40 move to positions 1 and 2, leaving `[10, 30, 40, 40]`, and `pop()` removes the duplicate last slot. For 40 (the last item) nothing needs to move; only `pop()` is needed.
- **Hints:**
  - **Hint 1:** What does the search return when the value is missing, and what should the function do then?
  - **Hint 2:** After finding position `p`, copy `numbers[index + 1]` into `numbers[index]` for `index` from `p` up to the second-to-last position.
  - **Hint 3:** Search; if `-1` return `false`. Loop `index` from `p` while `index < length - 1`, copying from the right neighbour. Then `pop()` and return `true`.
- **Starter code:**

  ```js
  function removeSorted(sortedNumbers, value) {
    // TODO: find value, shift later items left, pop the last slot, return true or false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Fix the Falsy Zero

- **Difficulty:** Basic
- **Concepts:** testing a search result with `!== -1`, truthy and falsy values
- **Problem description:** `describeFind` turns a search result into a sentence, but it is wrong in two ways: it says `'not found'` when the value is at position 0, and it says `'found at position -1'` when the value is missing. Both come from one faulty condition. The search helper `searchPosition` is correct; fix only the condition in `describeFind`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** `'found at position N'` (with the position) or `'not found'`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  describeFind([5, 10, 15], 5)
  Output: found at position 0
  Input:  describeFind([5, 10, 15], 15)
  Output: found at position 2
  Input:  describeFind([5, 10, 15], 7)
  Output: not found
  Input:  describeFind([], 1)
  Output: not found
  ```

- **Explanation:** For 5 the search returns 0. In a condition, `0` counts as "false", so the buggy code says "not found". For 7 the search returns `-1`, and `-1` counts as "true", so the buggy code says "found at position -1".
- **Hints:**
  - **Hint 1:** Which values count as false in a JavaScript condition? Is 0 one of them? Is -1?
  - **Hint 2:** Only one number means "not found". Compare with it explicitly.
  - **Hint 3:** Change the condition so that it asks whether `position` is different from `-1`.
- **Starter code:**

  ```js
  function searchPosition(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1;
    while (low <= high) {
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] === target) {
        return mid;
      }
      if (sortedNumbers[mid] < target) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }

  function describeFind(sortedNumbers, target) {
    const position = searchPosition(sortedNumbers, target);
    if (position) { // TODO: this condition is wrong
      return 'found at position ' + position;
    }
    return 'not found';
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Batch Lookups

- **Difficulty:** Basic
- **Concepts:** reusing a search for many queries, results in query order
- **Problem description:** A cashier scans several member numbers at once against a sorted membership list. Write `lookupMany(sortedNumbers, targets)` that returns an array with one result per target, in the same order as `targets`: the position of that target in the list, or `-1`. Targets may repeat and may come in any order. Search once per target, and do not change either array.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `targets`, an array of numbers (possibly empty).
- **Output:** an array of positions and `-1`s, the same length as `targets`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`; `0 <= targets.length <= 1000`.
- **Example:**

  ```text
  Input:  lookupMany([2, 5, 9, 14, 20], [9, 2, 7, 20, 9])
  Output: [2, 0, -1, 4, 2]
  Input:  lookupMany([], [1, 2])
  Output: [-1, -1]
  Input:  lookupMany([2, 5], [])
  Output: []
  ```

- **Explanation:** 9 is at position 2 (twice in the targets, both give 2), 2 is at position 0, 7 is missing, 20 is at position 4. The result keeps the order of the targets.
- **Hints:**
  - **Hint 1:** What would you do for a single target?
  - **Hint 2:** Put that search in a helper function and call it once per target.
  - **Hint 3:** Make an empty `results` array; for each target `push` the helper's answer; return `results`.
- **Starter code:**

  ```js
  function lookupMany(sortedNumbers, targets) {
    // TODO: return the position (or -1) of every target, in the order of targets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Find by Full Name

- **Difficulty:** Intermediate
- **Concepts:** two sort keys, comparing the second key only when the first is equal
- **Problem description:** A phone directory is sorted by `lastName`, and people with the same last name are sorted by `firstName`. Write `findByFullName(people, lastName, firstName)` that returns the person object with that exact name, or `null`. Each probe must compare the last names first, and compare the first names only when the last names are equal.
- **Input:** `people`, an array of objects `{ lastName, firstName, phone }` in directory order, with no two people sharing both names (possibly empty); `lastName` and `firstName`, strings.
- **Output:** the matching object, or `null`.
- **Constraints:** `0 <= people.length <= 100000`. Names are compared with `<` and `===`, case included.
- **Example:**

  ```text
  Input:  people = [{ lastName: 'Adams', firstName: 'Zoe', phone: '555-0101' },
                    { lastName: 'Brown', firstName: 'Ana', phone: '555-0102' },
                    { lastName: 'Brown', firstName: 'Raj', phone: '555-0103' },
                    { lastName: 'Cruz', firstName: 'Eli', phone: '555-0104' },
                    { lastName: 'Diaz', firstName: 'Kim', phone: '555-0105' }]
  Input:  findByFullName(people, 'Brown', 'Raj')
  Output: { lastName: 'Brown', firstName: 'Raj', phone: '555-0103' }
  Input:  findByFullName(people, 'Brown', 'Sam')
  Output: null
  Input:  findByFullName(people, 'Cruz', 'Eli')
  Output: { lastName: 'Cruz', firstName: 'Eli', phone: '555-0104' }
  Input:  findByFullName([], 'Brown', 'Raj')
  Output: null
  ```

- **Explanation:** Searching for Brown Raj, the middle person is Brown Raj, an exact match. Searching for Brown Sam, the middle person is Brown Raj: the last names are equal, so the first names decide, and `'Raj' < 'Sam'` sends the search right; the next middle, Cruz Eli, has a bigger last name, so the range ends empty.
- **Hints:**
  - **Hint 1:** Two people are ordered by last name; only a tie in last names is decided by first name.
  - **Hint 2:** Write a small helper that returns -1, 0 or 1 for "this person comes before, equals or comes after the wanted name".
  - **Hint 3:** The helper: if the last names differ, compare them; otherwise compare the first names. In the loop, 0 returns the person, -1 sets `low = mid + 1`, 1 sets `high = mid - 1`.
- **Starter code:**

  ```js
  function findByFullName(people, lastName, firstName) {
    // TODO: binary search on (lastName, firstName); return the person or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Search With a Comparator

- **Difficulty:** Intermediate
- **Concepts:** a three-way compare function passed as a parameter, one search for any order
- **Problem description:** Sorting uses a comparator `compare(a, b)`: negative when `a` sorts before `b`, zero when they are equal for ordering, positive when `a` sorts after `b`. The same function can drive a search. Write `searchWithComparator(items, target, compare)` that returns the position of the item the comparator calls equal to `target`, or `-1`. Call `compare(items[mid], target)` and use only its sign.
- **Input:** `items`, an array sorted according to `compare` (possibly empty); `target`, a value of the same kind as the items; `compare`, a function of two arguments.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= items.length <= 100000`.
- **Example:**

  ```text
  Input:  searchWithComparator([2, 5, 9, 14], 9, (a, b) => a - b)
  Output: 2
  Input:  searchWithComparator([90, 70, 55], 70, (a, b) => b - a)
  Output: 1
  Input:  searchWithComparator(['go', 'to', 'sea', 'tea', 'door'], 'tea', byLengthThenAlphabet)
  Output: 3
  Input:  searchWithComparator(['go', 'to', 'sea', 'tea', 'door'], 'zoo', byLengthThenAlphabet)
  Output: -1
  ```

  Here `byLengthThenAlphabet(a, b)` returns `a.length - b.length` when the lengths differ and otherwise compares the words alphabetically.
- **Explanation:** With `(a, b) => b - a` the list is ordered descending, and the search still works because it only asks whether the middle comes before the target in this ordering. In the third example the middle word `'sea'` has the same length as `'tea'` but comes before it alphabetically, so the search moves right.
- **Hints:**
  - **Hint 1:** What does a negative `compare(items[mid], target)` say about where the target is?
  - **Hint 2:** Store the result in a `const` and compare it with 0.
  - **Hint 3:** 0: return `mid`. Below 0 (the middle comes first): `low = mid + 1`. Otherwise `high = mid - 1`.
- **Starter code:**

  ```js
  function searchWithComparator(items, target, compare) {
    // TODO: binary search that decides with compare(items[mid], target)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Common Items by Binary Search

- **Difficulty:** Intermediate
- **Concepts:** one search per item, cost `m log n`, choosing which list to search in
- **Problem description:** Two shops each keep their product codes sorted. Write `countCommonItems(smallSorted, largeSorted)` that returns how many codes appear in both lists, by taking each code of the **smaller** list and binary-searching for it in the larger list. Each list has different values. State in a comment what this costs when the small list has `m` items and the large one `n`.
- **Input:** `smallSorted` and `largeSorted`, arrays of different numbers in ascending order (either may be empty).
- **Output:** the number of values present in both arrays.
- **Constraints:** `0 <= smallSorted.length <= largeSorted.length <= 100000`. Do not change the arrays.
- **Example:**

  ```text
  Input:  countCommonItems([3, 8, 20], [1, 3, 5, 8, 13, 20, 21, 34])
  Output: 3
  Input:  countCommonItems([4, 6], [1, 2, 3])
  Output: 0
  Input:  countCommonItems([], [1])
  Output: 0
  Input:  countCommonItems([2, 4, 6], [])
  Output: 0
  ```

- **Explanation:** In the first example 3, 8 and 20 are all in the larger list. In the second, neither 4 nor 6 is in `[1, 2, 3]`. With 100 items in the small list and 1,000 in the large one, the work is about `100 * 10` probes, far fewer than the `100 * 1000` comparisons of checking every pair.
- **Hints:**
  - **Hint 1:** Which list is looped over, and which one is searched?
  - **Hint 2:** Searching the larger list keeps the cost `m * log n` with `m` as small as possible.
  - **Hint 3:** Keep a counter. For each item of the small list, binary-search the large list, and add 1 when the position is not `-1`.
- **Starter code:**

  ```js
  function countCommonItems(smallSorted, largeSorted) {
    // TODO: count the values found in both lists, one binary search per small item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Pair Sum by Binary Search

- **Difficulty:** Intermediate
- **Concepts:** searching for a complement, searching only the positions to the right, `n log n` cost
- **Problem description:** Given prices sorted ascending, write `hasPairBySearch(sortedNumbers, target)` that returns `true` when two **different positions** hold values that add up to `target`. For each position `i`, binary-search for the value `target - sortedNumbers[i]`, but only among the positions after `i`, so an item is never paired with itself and each pair is looked at once.
- **Input:** `sortedNumbers`, different numbers in ascending order (possibly empty); `target`, a number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  hasPairBySearch([2, 5, 8, 11, 15, 20], 19)
  Output: true
  Input:  hasPairBySearch([2, 5, 8, 11, 15, 20], 4)
  Output: false
  Input:  hasPairBySearch([1, 4, 6], 8)
  Output: false
  Input:  hasPairBySearch([5], 10)
  Output: false
  ```

- **Explanation:** For 19, position 2 (value 8) needs a partner of 11, and 11 is at position 3, to the right, so the answer is `true`. In `[1, 4, 6]` with target 8 the pair 4 + 4 would need the same item twice, so it does not count; no other pair adds to 8.
- **Hints:**
  - **Hint 1:** If one number is `x`, which number must its partner be?
  - **Hint 2:** Search for the partner starting at position `i + 1`; this is the "search within given positions" idea.
  - **Hint 3:** For each `i`, run binary search with `low = i + 1` and `high = length - 1` for `target - sortedNumbers[i]`. If it is found, return `true`. After all positions return `false`.
- **Starter code:**

  ```js
  function hasPairBySearch(sortedNumbers, target) {
    // TODO: for each item, binary-search its partner among the later positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Same Search, Exclusive High End

- **Difficulty:** Intermediate
- **Concepts:** the half-open style (`high` is one past the last candidate), a different invariant, no early return
- **Problem description:** Many programs write binary search with an **exclusive** high end. Write `searchHalfOpen(sortedNumbers, target)` in that style, so that it agrees with the inclusive search on every input. `high` starts at `sortedNumbers.length` and means "one past the last possible position". Loop while `low < high`. If the middle item is smaller than the target, set `low = mid + 1`; otherwise set `high = mid` (the middle may be the answer, so it stays). Do not return inside the loop. When it ends, `low` is the only position left: check once whether it holds `target`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  searchHalfOpen([2, 5, 9, 14, 20, 27, 35, 44, 54], 27)
  Output: 5
  Input:  searchHalfOpen([2, 5, 9, 14, 20, 27, 35, 44, 54], 54)
  Output: 8
  Input:  searchHalfOpen([2, 5, 9, 14, 20, 27, 35, 44, 54], 10)
  Output: -1
  Input:  searchHalfOpen([8], 9)
  Output: -1
  Input:  searchHalfOpen([], 3)
  Output: -1
  ```

- **Explanation:** For 27 the middles are 4 (20, smaller, so `low = 5`), 7 (44, `high = 7`), 6 (35, `high = 6`) and 5 (27, `high = 5`). Now `low === high === 5` and position 5 holds 27. `high = mid` is safe here because while `low < high` the middle is always below `high`, so the range still shrinks. This loop shape is the starting point of the next topic.
- **Hints:**
  - **Hint 1:** What is true of the items before `low`, and of the items from `high` on?
  - **Hint 2:** Items before `low` are smaller than the target; items from `high` on are not. When `low === high`, one position is left.
  - **Hint 3:** `low = 0`, `high = length`. While `low < high`: if `items[mid] < target` then `low = mid + 1` else `high = mid`. Afterwards return `low` if it is below the length and holds the target, otherwise `-1`.
- **Starter code:**

  ```js
  function searchHalfOpen(sortedNumbers, target) {
    // TODO: half-open binary search: high starts at length, loop while low < high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Sorted Number List Class

- **Difficulty:** Intermediate
- **Concepts:** a class that keeps its own data sorted, binary search inside methods, insertion by shifting
- **Problem description:** Build `SortedNumberList`, which stores different numbers in ascending order without ever sorting, because each insertion goes to the right place. `add(value)` inserts in order and returns `true`, or returns `false` and changes nothing if the value is already present. `has(value)` says whether it is stored. `positionOf(value)` returns its position or `-1`. `size()` returns the count. `toArray()` returns a **copy**. Use binary search for every lookup (a helper method is fine), shift items by hand, and do not use `sort`, `splice`, `indexOf` or `includes`.
- **Input:** numbers passed to the methods.
- **Output:** as described for each method.
- **Constraints:** at most 100000 values stored; operations are called in any order.
- **Example:**

  ```text
  const list = new SortedNumberList();
  list.add(30)        -> true
  list.add(10)        -> true
  list.add(20)        -> true
  list.add(20)        -> false
  list.toArray()      -> [10, 20, 30]
  list.has(25)        -> false
  list.positionOf(30) -> 2
  list.positionOf(5)  -> -1
  list.size()         -> 3
  ```

- **Explanation:** Adding 10 to `[30]` finds the slot 0, shifts 30 right and writes 10 first. Adding 20 to `[10, 30]` finds the slot 1. Adding 20 again finds it present, so nothing changes and `false` is returned.
- **Hints:**
  - **Hint 1:** Write one helper that searches and reports both "found?" and a position (the position of the value, or its slot).
  - **Hint 2:** `has`, `positionOf` and `add` can all use that helper. `add` shifts items right from the back, as in Problem 15.
  - **Hint 3:** `locate(value)` returns `{ found, position }`. `add`: if found return `false`; otherwise shift `items[position..]` right by one, write the value at `position`, return `true`. `toArray` returns `this.items.slice()`.
- **Starter code:**

  ```js
  class SortedNumberList {
    constructor() {
      this.items = [];
    }

    add(value) {
      // TODO: insert in order; return true if added, false if already present
    }

    has(value) {
      // TODO: return true or false
    }

    positionOf(value) {
      // TODO: return the position or -1
    }

    size() {
      // TODO: return how many values are stored
    }

    toArray() {
      // TODO: return a copy of the stored values
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Watch the Range Shrink

- **Difficulty:** Intermediate
- **Concepts:** termination, the number of candidates at the start of every pass
- **Problem description:** Why does binary search always stop? Because the number of candidates, `high - low + 1`, gets smaller on every pass, and in fact at least halves. Write `rangeSizes(sortedNumbers, target)` that runs the search and returns an array with the number of candidates at the **start of each pass**, in order. The search stops on a hit or when the range is empty, so the array never contains a 0.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** an array of positive whole numbers, one per pass.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  rangeSizes([3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84], 42)
  Output: [11, 5, 2]
  Input:  rangeSizes([3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84], 50)
  Output: [11, 5, 2, 1]
  Input:  rangeSizes([9], 9)
  Output: [1]
  Input:  rangeSizes([], 5)
  Output: []
  ```

- **Explanation:** For 42 the first pass has 11 candidates; the middle (34) is too small, which leaves positions 6 to 10, five candidates; then 61 is too big, leaving positions 6 to 7, two candidates; the next probe finds 42. Each size is at most half of the one before (`5 <= floor(11 / 2)`, `2 <= floor(5 / 2)`).
- **Hints:**
  - **Hint 1:** The size of the range `low..high` is `high - low + 1`.
  - **Hint 2:** Record the size before probing, not after.
  - **Hint 3:** Inside the loop: `push(high - low + 1)`, then do the normal probe. Return the array after a hit or after the loop.
- **Starter code:**

  ```js
  function rangeSizes(sortedNumbers, target) {
    // TODO: return the number of candidates at the start of each pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Check the Promise on Every Pass

- **Difficulty:** Intermediate
- **Concepts:** the invariant "the target is inside `low..high` if it exists", testing it with a slow scan
- **Problem description:** The invariant behind binary search can be tested, and a test catches bugs that hand-picked examples miss. This search has a pluggable "too big" move: when the middle item is bigger than the target, the new `high` is `nextHigh(mid)` (the correct rule is `mid => mid - 1`). Write `promiseHolds(sortedNumbers, target, nextHigh)` that runs the search (a hit stops it; a smaller middle sets `low = mid + 1`) and checks the promise at the start and after every change of `low` or `high`: **no position outside `low..high` holds the target**, tested by scanning the outside positions. Return `false` as soon as the promise breaks, and `true` if the search ends with it intact.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number; `nextHigh`, a function that always returns a number smaller than its argument.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= sortedNumbers.length <= 1000`. `nextHigh(mid)` always returns a number below `mid`.
- **Example:**

  ```text
  Input:  promiseHolds([10, 20, 30, 40, 50, 60, 70], 30, mid => mid - 1)
  Output: true
  Input:  promiseHolds([10, 20, 30, 40, 50, 60, 70], 30, mid => mid - 2)
  Output: false
  Input:  promiseHolds([10, 20, 30, 40, 50, 60, 70], 10, mid => mid - 2)
  Output: true
  Input:  promiseHolds([10, 20, 30, 40, 50, 60, 70], 35, mid => mid - 2)
  Output: true
  Input:  promiseHolds([], 5, mid => mid - 1)
  Output: true
  ```

- **Explanation:** With `mid => mid - 2`, searching for 30 probes position 3 (40, too big) and sets `high = 1`; the 30 at position 2 is now outside `0..1`, so the promise breaks. Searching for 10 with the same faulty rule still succeeds, because the 10 stays inside the range: one lucky example would not expose the bug. A target that is not in the list can never break the promise.
- **Hints:**
  - **Hint 1:** Write a helper that scans every position outside `low..high` for the target.
  - **Hint 2:** Call it before the loop and after each update of the range.
  - **Hint 3:** Loop while `low <= high`; a hit returns `true`; otherwise update `low = mid + 1` or `high = nextHigh(mid)`, then return `false` if the helper finds the target outside. After the loop return `true`.
- **Starter code:**

  ```js
  function promiseHolds(sortedNumbers, target, nextHigh) {
    // TODO: run the search and return false as soon as the target lies outside low..high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Which Booking Covers This Time

- **Difficulty:** Intermediate
- **Concepts:** a three-way decision on an interval instead of an equality
- **Problem description:** A meeting room has bookings that never overlap, sorted by `start`. A booking covers a time when `start <= time < end` (the start counts, the end does not). Write `findCoveringBooking(bookings, time)` that returns the booking that covers the time, or `null` when the room is free. At each probe there are three outcomes: the time is **before** the middle booking (go left), **at or after its end** (go right), or **inside** it (found). There is no "equal" to test.
- **Input:** `bookings`, an array of objects `{ start, end, guest }` with `start < end`, sorted by `start`, with no overlaps (possibly empty); `time`, a number.
- **Output:** the covering booking object, or `null`.
- **Constraints:** `0 <= bookings.length <= 100000`.
- **Example:**

  ```text
  Input:  bookings = [{ start: 9, end: 10, guest: 'Ana' }, { start: 10, end: 12, guest: 'Ben' },
                      { start: 14, end: 15, guest: 'Cy' }, { start: 16, end: 18, guest: 'Dee' }]
  Input:  findCoveringBooking(bookings, 11)
  Output: { start: 10, end: 12, guest: 'Ben' }
  Input:  findCoveringBooking(bookings, 10)
  Output: { start: 10, end: 12, guest: 'Ben' }
  Input:  findCoveringBooking(bookings, 12)
  Output: null
  Input:  findCoveringBooking(bookings, 13)
  Output: null
  Input:  findCoveringBooking(bookings, 17)
  Output: { start: 16, end: 18, guest: 'Dee' }
  ```

- **Explanation:** Time 10 belongs to Ben, not Ana, because Ana's booking ends at 10 and the end does not count. Time 12 falls in the gap after Ben's booking. For 13 the first middle is Ben (13 is at or after its end, go right), then Cy (13 is before its start, go left), and the range is empty.
- **Hints:**
  - **Hint 1:** What does it mean for a time to be "before" a booking, or "after" it?
  - **Hint 2:** Compare the time with `start` first, then with `end`.
  - **Hint 3:** If `time < booking.start`, set `high = mid - 1`. Else if `time >= booking.end`, set `low = mid + 1`. Otherwise return the booking. After the loop return `null`.
- **Starter code:**

  ```js
  function findCoveringBooking(bookings, time) {
    // TODO: binary search over non-overlapping intervals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Lower or Upper Middle

- **Difficulty:** Intermediate
- **Concepts:** two valid choices of the middle, counting probes per target, symmetry
- **Problem description:** An even-sized range has two middles (Problem 02), and the search works with either. Write `middleChoiceReport(sortedNumbers)` that searches for **every item** twice: once with the lower middle `low + Math.floor((high - low) / 2)` and once with the upper middle `high - Math.floor((high - low) / 2)` (the updates `mid + 1` and `mid - 1` stay the same). Count probes, and return `{ lowerTotal, upperTotal, lowerFaster, upperFaster }`: the total probes for each choice, and the number of items for which that choice needs **strictly fewer** probes than the other.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty).
- **Output:** an object with four whole numbers.
- **Constraints:** `0 <= sortedNumbers.length <= 2000`.
- **Example:**

  ```text
  Input:  middleChoiceReport([10, 20, 30, 40])
  Output: { lowerTotal: 8, upperTotal: 8, lowerFaster: 2, upperFaster: 2 }
  Input:  middleChoiceReport([10, 20])
  Output: { lowerTotal: 3, upperTotal: 3, lowerFaster: 1, upperFaster: 1 }
  Input:  middleChoiceReport([10, 20, 30, 40, 50, 60, 70])
  Output: { lowerTotal: 17, upperTotal: 17, lowerFaster: 0, upperFaster: 0 }
  Input:  middleChoiceReport([])
  Output: { lowerTotal: 0, upperTotal: 0, lowerFaster: 0, upperFaster: 0 }
  ```

- **Explanation:** For `[10, 20, 30, 40]` the lower middle needs 2, 1, 2, 3 probes for the four items and the upper middle 3, 2, 1, 2: the same total, 8, and each choice is better for two items. The upper-middle search is the mirror image of the lower-middle search, so neither is faster overall. A list of 7 items has a single middle at every step, so both choices behave the same.
- **Hints:**
  - **Hint 1:** Write one function that counts the probes for a target and takes a flag for the upper middle.
  - **Hint 2:** For every item count with both flags, add to the totals, and compare the two counts.
  - **Hint 3:** If `lower < upper` add 1 to `lowerFaster`; if `upper < lower` add 1 to `upperFaster`.
- **Starter code:**

  ```js
  function middleChoiceReport(sortedNumbers) {
    // TODO: return { lowerTotal, upperTotal, lowerFaster, upperFaster }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Search an Endless Sorted Feed

- **Difficulty:** Medium
- **Concepts:** an unknown length, doubling to find a bound, then halving inside it
- **Problem description:** A server streams numbers in ascending order, and you cannot ask how many there are. You can only call `readAt(position)`, which returns the number at that position, or `Infinity` at and beyond the end. Write `findInFeed(readAt, target)` that returns the position of the finite number `target`, or `-1`. With no known length there is no `length - 1`, so first **find a bound by doubling**: while `readAt(high)` is smaller than the target, set `low = high` and double `high`. Then the target, if present, lies in `low..high`, and ordinary binary search (reading with `readAt`) finishes the job.
- **Input:** `readAt`, a function from a whole number position (0 or more) to a number or `Infinity`; `target`, a finite number. The feed is ascending and its values are different.
- **Output:** a position or `-1`.
- **Constraints:** the feed holds up to 1000000 numbers. Use about `2 * log2(position)` reads, not one read per position.
- **Example:**

  ```text
  Input:  readAt = (position) => (position < 7 ? [3, 8, 15, 21, 27, 34, 42][position] : Infinity)
  Input:  findInFeed(readAt, 27)
  Output: 4
  Input:  findInFeed(readAt, 3)
  Output: 0
  Input:  findInFeed(readAt, 20)
  Output: -1
  Input:  findInFeed(readAt, 100)
  Output: -1
  Input:  findInFeed(() => Infinity, 5)
  Output: -1
  ```

- **Explanation:** For 27: `readAt(1)` is 8 (smaller), so `low = 1`, `high = 2`; `readAt(2)` is 15, so `low = 2`, `high = 4`; `readAt(4)` is 27, not smaller, so doubling stops and binary search on 2..4 finds position 4. For 100 the doubling runs past the end, where `readAt` gives `Infinity`.
- **Hints:**
  - **Hint 1:** Why can ordinary binary search not start yet? What is missing?
  - **Hint 2:** Doubling reaches the end in about `log2(length)` steps, because positions past the end read as `Infinity`, bigger than any target.
  - **Hint 3:** Check position 0 first. `low = 0`, `high = 1`; while `readAt(high) < target`: `low = high`, `high = high * 2`. Then the usual loop on `low..high` with `readAt(mid)`.
- **Starter code:**

  ```js
  function findInFeed(readAt, target) {
    // TODO: double high until readAt(high) >= target, then binary search low..high
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Could This Be a Search Trace

- **Difficulty:** Medium
- **Concepts:** reasoning backwards from the probes, replaying the range updates
- **Problem description:** A debugging log lists the positions a binary search probed, in order. Write `isPossibleTrace(length, probes)` that decides whether some target could have produced exactly this log in a sorted list of `length` different items, using the standard search (inclusive range, lower middle, moves `mid + 1` and `mid - 1`). Assume the log is complete: the search ended right after the last probe, by a hit or by running out of candidates. Replay the log: each probe must equal the middle of the current range, and the **next** probe shows which way the search went (a smaller position means left).
- **Input:** `length`, a whole number; `probes`, an array of whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 100000`; `0 <= probes.length <= 100`. The probes need not be valid positions.
- **Example:**

  ```text
  Input:  isPossibleTrace(9, [4, 6])
  Output: true
  Input:  isPossibleTrace(9, [4, 1, 2, 3])
  Output: true
  Input:  isPossibleTrace(9, [4, 2])
  Output: false
  Input:  isPossibleTrace(4, [1, 3])
  Output: false
  Input:  isPossibleTrace(0, [])
  Output: true
  Input:  isPossibleTrace(3, [])
  Output: false
  ```

- **Explanation:** For 9 items the first middle is 4. Going left leaves positions 0 to 3 with middle 1, not 2, so `[4, 2]` is impossible. In `[4, 6]` the search went right, and 6 is the middle of 5 to 8. For 4 items, going right after probe 1 leaves 2 to 3 with middle 2, so `[1, 3]` is impossible. A list of 3 items needs at least one probe.
- **Hints:**
  - **Hint 1:** Replay the search: start with the whole range and compute the first middle.
  - **Hint 2:** Compare each probe with the computed middle, and use the next probe to decide which end moves.
  - **Hint 3:** Each step: if the range is empty or `probes[step]` differs from `mid`, return `false`. With a next probe: smaller than `mid` means `high = mid - 1`, larger means `low = mid + 1`, equal means `false`. End with `true`. Handle `length === 0` and an empty log first.
- **Starter code:**

  ```js
  function isPossibleTrace(length, probes) {
    // TODO: replay the range and check every probe
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Find the Magic Index

- **Difficulty:** Medium
- **Concepts:** searching on a derived value (item minus position), why it is monotonic
- **Problem description:** A list holds different whole numbers in ascending order (negatives allowed). A position is **magic** when its number equals the position: `numbers[i] === i`. Write `findMagicIndex(sortedNumbers)` that returns a magic position, or `-1`, without scanning. Each number is at least one bigger than the one before, so `numbers[i] - i` never decreases as `i` grows. Searching that difference for 0 is a binary search: a negative difference at the middle means the magic position (if any) is on the right, a positive one means it is on the left.
- **Input:** `sortedNumbers`, different whole numbers in ascending order (possibly empty). At most one position is magic.
- **Output:** the magic position, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`.
- **Example:**

  ```text
  Input:  findMagicIndex([-10, -3, 2, 5, 9])
  Output: 2
  Input:  findMagicIndex([-5, -1, 1, 3, 10])
  Output: 3
  Input:  findMagicIndex([0, 3, 8])
  Output: 0
  Input:  findMagicIndex([1, 2, 5, 8])
  Output: -1
  Input:  findMagicIndex([])
  Output: -1
  ```

- **Explanation:** In `[-5, -1, 1, 3, 10]` the differences `numbers[i] - i` are -5, -2, -1, 0 and 6, which never decrease, and the 0 is at position 3. The first middle is position 2 with difference -1 (negative), so the search moves right and finds position 3.
- **Hints:**
  - **Hint 1:** Write out `numbers[i] - i` for the first example. What pattern do you see?
  - **Hint 2:** A sequence that never decreases is exactly what binary search needs, with 0 as the target.
  - **Hint 3:** At `mid`, take the difference between the stored number and the position. Zero is a hit; a negative difference means go right; a positive one means go left.
- **Starter code:**

  ```js
  function findMagicIndex(sortedNumbers) {
    // TODO: binary search on sortedNumbers[mid] - mid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Search Across Two Pages

- **Difficulty:** Medium
- **Concepts:** a virtual index over two arrays, mapping a position to the right array
- **Problem description:** A long sorted list is stored on two pages: every number on `firstPage` is smaller than every number on `secondPage`, and each page is sorted. Together they form one sorted list, but you must not join them into a new array (no `concat`, no spread, no `slice`). Write `findAcrossPages(firstPage, secondPage, target)` that returns the position of `target` **in the combined list** (as if the pages were joined), or `-1`. Treat positions `0` to `firstPage.length - 1` as the first page and the rest as the second page, using a small helper `valueAt(position)`.
- **Input:** `firstPage` and `secondPage`, arrays of different numbers, each ascending, with all of `firstPage` below all of `secondPage` (either may be empty); `target`, a number.
- **Output:** a position in the combined list, or `-1`.
- **Constraints:** `0 <= firstPage.length + secondPage.length <= 100000`. Use O(1) extra space.
- **Example:**

  ```text
  Input:  findAcrossPages([2, 5, 9], [14, 20, 27, 35], 20)
  Output: 4
  Input:  findAcrossPages([2, 5, 9], [14, 20, 27, 35], 9)
  Output: 2
  Input:  findAcrossPages([2, 5, 9], [14, 20, 27, 35], 35)
  Output: 6
  Input:  findAcrossPages([2, 5, 9], [14, 20, 27, 35], 10)
  Output: -1
  Input:  findAcrossPages([], [4, 6], 6)
  Output: 1
  Input:  findAcrossPages([1, 2], [], 2)
  Output: 1
  ```

- **Explanation:** The combined list is `[2, 5, 9, 14, 20, 27, 35]`. Position 4 is on the second page at index `4 - 3 = 1`, which holds 20. The first middle is position 3: `valueAt(3)` reads `secondPage[0]`, which is 14.
- **Hints:**
  - **Hint 1:** If the pages were joined, how many positions would there be?
  - **Hint 2:** Position `p` lives on the first page when `p < firstPage.length`; otherwise it is `secondPage[p - firstPage.length]`.
  - **Hint 3:** Write `valueAt(position)` with that rule. Run the ordinary search with `low = 0`, `high = total - 1`, reading every probe through `valueAt`.
- **Starter code:**

  ```js
  function findAcrossPages(firstPage, secondPage, target) {
    // TODO: binary search over the combined positions without joining the pages
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Search a Sorted List With Blank Slots

- **Difficulty:** Medium
- **Concepts:** a middle that holds nothing, moving to the nearest filled slot, honest complexity
- **Problem description:** An archive stores words alphabetically, but some slots are blank (`''`) because records were deleted. Ignoring the blanks, the words are in order and different. Write `findInSparseList(sparseWords, word)` that returns the position of `word` (blank slots count as positions) or `-1`. When the probe lands on a blank, look outward from it (`mid + 1`, `mid - 1`, `mid + 2`, ...) but never outside `low..high`, until you reach a filled slot, and use that slot as the probe. If every slot in `low..high` is blank, the word is not there.
- **Input:** `sparseWords`, an array of strings where each non-empty string is a word and the non-empty words are in ascending order (possibly empty or all blank); `word`, a non-empty string.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= sparseWords.length <= 100000`.
- **Example:**

  ```text
  Input:  findInSparseList(['apple', '', '', 'dog', '', 'fig', '', 'ice'], 'fig')
  Output: 5
  Input:  findInSparseList(['apple', '', '', 'dog', '', 'fig', '', 'ice'], 'ice')
  Output: 7
  Input:  findInSparseList(['apple', '', '', 'dog', '', 'fig', '', 'ice'], 'cat')
  Output: -1
  Input:  findInSparseList(['', 'b', ''], 'b')
  Output: 1
  Input:  findInSparseList(['', '', ''], 'a')
  Output: -1
  Input:  findInSparseList([], 'a')
  Output: -1
  ```

- **Explanation:** For `'cat'` the middle `'dog'` is too big, so the range becomes positions 0 to 2. Its middle, position 1, is blank; looking outward finds `'apple'` at position 0 (position 2 is blank). `'apple'` is smaller, so `low = 1`. The range 1 to 2 holds only blanks, so the answer is `-1`.
- **Hints:**
  - **Hint 1:** What can you compare when the middle slot is blank? Which nearby slot can stand in?
  - **Hint 2:** Once `mid` is a filled slot inside `low..high`, the rest of the pass is the usual three-way decision.
  - **Hint 3:** If `words[mid]` is blank, step outward with `left = mid - 1` and `right = mid + 1`, taking a filled slot inside the range (right first). If both have left the range, return `-1`.
- **Starter code:**

  ```js
  function findInSparseList(sparseWords, word) {
    // TODO: binary search that steps to the nearest filled slot when the middle is blank
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Average Probes for a Hit

- **Difficulty:** Medium
- **Concepts:** the average case, measuring by simulation, comparing with the scan's average
- **Problem description:** The worst case of binary search is `floor(log2 n) + 1` probes, but what does a typical successful search cost? Write `averageProbesForHits(size)` that builds the sorted list `0, 1, ..., size - 1`, searches for **every** value with the standard search (inclusive range, lower middle), and returns `{ total, average }`: the total probes and the average per search, rounded to two decimals with `Math.round(total / size * 100) / 100`. For an empty list both are 0. A linear scan would average `(size + 1) / 2` looks for the same searches.
- **Input:** `size`, a whole number.
- **Output:** an object `{ total, average }`.
- **Constraints:** `0 <= size <= 5000`.
- **Example:**

  ```text
  Input:  averageProbesForHits(0)
  Output: { total: 0, average: 0 }
  Input:  averageProbesForHits(1)
  Output: { total: 1, average: 1 }
  Input:  averageProbesForHits(3)
  Output: { total: 5, average: 1.67 }
  Input:  averageProbesForHits(7)
  Output: { total: 17, average: 2.43 }
  Input:  averageProbesForHits(8)
  Output: { total: 21, average: 2.63 }
  ```

- **Explanation:** For 7 items one value is found with 1 probe (the middle), two with 2 probes and four with 3 probes: `1 + 4 + 12 = 17`, and `17 / 7` rounds to 2.43. Most values sit deep in the "tree" of probes, so the average is close to the worst case (3), not far below it as it would be for a lucky scan.
- **Hints:**
  - **Hint 1:** Build the list with a loop, then write a function that counts the probes for one target.
  - **Hint 2:** Add up the probe counts for targets `0` to `size - 1`.
  - **Hint 3:** After the loop, `average` is `total / size` rounded as described. Return it with the total. Handle `size === 0` before dividing.
- **Starter code:**

  ```js
  function averageProbesForHits(size) {
    // TODO: return { total, average } for searching every value of 0..size-1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Find a Release by Version Number

- **Difficulty:** Medium
- **Concepts:** a comparison that is not plain string order, comparing numbers inside strings
- **Problem description:** A software archive lists its releases in version order, such as `'1.9.3'` before `'1.10.0'`. As plain strings `'1.10.0' < '1.9.3'` is `true` (the character `'1'` comes before `'9'`), so ordinary string comparison would send the search the wrong way. Write `findRelease(releases, version)` that returns the position of `version`, or `-1`. Compare two versions part by part: split each on `'.'`, turn the parts into numbers with `Number`, and compare the first parts, then the second, then the third. Every version has exactly three parts.
- **Input:** `releases`, an array of different version strings `'major.minor.patch'` in version order (possibly empty); `version`, a string of the same shape.
- **Output:** a position or `-1`.
- **Constraints:** `0 <= releases.length <= 100000`.
- **Example:**

  ```text
  Input:  findRelease(['1.0.0', '1.2.0', '1.9.3', '1.10.0', '2.0.1'], '1.10.0')
  Output: 3
  Input:  findRelease(['1.0.0', '1.2.0', '1.9.3', '1.10.0', '2.0.1'], '1.9.3')
  Output: 2
  Input:  findRelease(['1.0.0', '1.2.0', '1.9.3', '1.10.0', '2.0.1'], '1.3.0')
  Output: -1
  Input:  findRelease(['1.0.0', '1.2.0', '1.9.3', '1.10.0', '2.0.1'], '2.0.1')
  Output: 4
  Input:  findRelease([], '1.0.0')
  Output: -1
  ```

- **Explanation:** For `'1.10.0'` the first middle is `'1.9.3'`. The first parts are equal (1 and 1); the second parts are 9 and 10, and 9 is smaller, so the middle version comes first and the search moves right. A plain `'1.9.3' < '1.10.0'` would say the opposite.
- **Hints:**
  - **Hint 1:** Which comparison orders `'1.9.3'` and `'1.10.0'` correctly?
  - **Hint 2:** Write a helper `compareVersions(first, second)` that returns a negative number, 0 or a positive number.
  - **Hint 3:** Split both versions on `'.'`. For each part index, if `Number(firstPart) - Number(secondPart)` is not 0, return it. If all three are equal return 0. Use the helper's sign in the usual loop.
- **Starter code:**

  ```js
  function findRelease(releases, version) {
    // TODO: binary search with a part-by-part numeric version comparison
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Reuse the Range for Sorted Queries

- **Difficulty:** Medium
- **Concepts:** carrying `low` from one search into the next, searching a shrinking suffix
- **Problem description:** Queries arrive in **ascending order** with no repeats. Everything before the previous answer is smaller than every later query, so searching it again is wasted work. Write `lookupSortedQueries(sortedNumbers, sortedQueries)` that answers the queries in order and returns `{ positions, probes }`: the position (or `-1`) for each query and the total number of probes. Each search runs on positions `start..length - 1`. After a hit at `p` the next `start` is `p + 1`; after a miss it is the final `low` of that search (the insertion slot).
- **Input:** `sortedNumbers`, different numbers ascending (possibly empty); `sortedQueries`, different numbers ascending (possibly empty).
- **Output:** an object with `positions` (an array as long as `sortedQueries`) and `probes` (a whole number).
- **Constraints:** `0 <= sortedNumbers.length <= 100000`; `0 <= sortedQueries.length <= 1000`.
- **Example:**

  ```text
  Input:  lookupSortedQueries([2, 5, 9, 14, 20, 27, 35, 44, 54], [5, 14, 30, 54])
  Output: { positions: [1, 3, -1, 8], probes: 9 }
  Input:  lookupSortedQueries([2, 5], [5, 9, 12])
  Output: { positions: [1, -1, -1], probes: 2 }
  Input:  lookupSortedQueries([], [1])
  Output: { positions: [-1], probes: 0 }
  ```

- **Explanation:** Query 5: 2 probes, found at 1, next start 2. Query 14: 2 probes, found at 3, next start 4. Query 30 starts at 4, takes 3 probes and ends with `low = 6`. Query 54 searches only 6 to 8: 2 probes. The total is 9, where four independent searches would take 13. In the second example the second search starts past the end and needs no probes.
- **Hints:**
  - **Hint 1:** What does a finished search tell you about where the next, larger query can be?
  - **Hint 2:** Keep a variable `start`; each search uses `low = start` and counts its own probes.
  - **Hint 3:** After a hit `start = mid + 1`; after a miss `start = low`. Add each probe count to the total.
- **Starter code:**

  ```js
  function lookupSortedQueries(sortedNumbers, sortedQueries) {
    // TODO: return { positions, probes }, each search starting where the last one ended
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: A Search You Can Step Through

- **Difficulty:** Medium
- **Concepts:** a class that holds the state of a paused search, one pass per call
- **Problem description:** A visualiser wants to run binary search one pass at a time. Build `SearchStepper`. `new SearchStepper(sortedNumbers, target)` stores the data and starts with `low = 0`, `high = length - 1`, `probes = 0`, `position = -1` and `status = 'searching'` (or `'missing'` at once for an empty list). `step()` performs **one pass** if the status is `'searching'`: probe the middle, count it, then set `status` to `'found'` (and `position`), or move `low` or `high`, or set `'missing'` when the range becomes empty. It returns the status; once finished it changes nothing. `runToEnd()` steps until finished and returns `position`.
- **Input:** `sortedNumbers`, numbers ascending and all different (possibly empty); `target`, a number.
- **Output:** as described for each method.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. The list is not changed.
- **Example:**

  ```text
  const stepper = new SearchStepper([2, 5, 9, 14, 20], 14);
  stepper.step()        -> 'searching'   (probed position 2, the value 9 is too small)
  stepper.low           -> 3
  stepper.high          -> 4
  stepper.step()        -> 'found'       (probed position 3)
  stepper.position      -> 3
  stepper.probes        -> 2
  stepper.step()        -> 'found'       (nothing changes; probes is still 2)

  const missing = new SearchStepper([2, 5, 9], 6);
  missing.runToEnd()    -> -1
  missing.status        -> 'missing'
  missing.probes        -> 2

  new SearchStepper([], 1).status -> 'missing'
  ```

- **Explanation:** The first step probes position 2 (9, too small), so `low` becomes 3 and the status stays `'searching'`. The second probes position 3, which holds 14. For `[2, 5, 9]` and 6 the probes are position 1 (5, so `low = 2`) and position 2 (9, so `high = 1`), then the range is empty.
- **Hints:**
  - **Hint 1:** Which values must survive between two calls of `step()`?
  - **Hint 2:** Keep them as properties. `step()` is one pass of the usual loop, with no loop of its own.
  - **Hint 3:** `step()`: if not searching, return the status; compute `mid`, count the probe; equal sets `position` and `'found'`; smaller sets `low = mid + 1`; bigger sets `high = mid - 1`; if still searching and `low > high`, set `'missing'`. Return the status.
- **Starter code:**

  ```js
  class SearchStepper {
    constructor(sortedNumbers, target) {
      // TODO: store the data and set low, high, probes, position and status
    }

    step() {
      // TODO: perform one pass if still searching; return the status
    }

    runToEnd() {
      // TODO: step until finished; return the position
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Sorted Contact Book

- **Difficulty:** Medium
- **Concepts:** records kept sorted by a key, add or update, lookup, removal, all with binary search
- **Problem description:** Build `ContactBook`, a phone book that keeps its entries sorted by name and finds names with binary search. `save(name, phone)` adds a contact in the right place and returns `'added'`, or replaces the phone of an existing name and returns `'updated'`. `lookup(name)` returns the phone or `null`. `remove(name)` deletes the contact and returns `true`, or `false` if the name is absent. `count()` returns the number of contacts. `names()` returns the names in alphabetical order as a new array. Keep entries as objects `{ name, phone }` in `this.entries`; shift items by hand, and do not use `sort`, `splice`, `find`, `indexOf` or `includes`.
- **Input:** strings passed to the methods. Names are compared with `<` and `===` (case matters).
- **Output:** as described for each method.
- **Constraints:** at most 100000 contacts.
- **Example:**

  ```text
  const book = new ContactBook();
  book.save('Mira', '555-0102')  -> 'added'
  book.save('Asha', '555-0101')  -> 'added'
  book.save('Zed', '555-0109')   -> 'added'
  book.save('Mira', '555-0199')  -> 'updated'
  book.lookup('Mira')            -> '555-0199'
  book.lookup('Bob')             -> null
  book.names()                   -> ['Asha', 'Mira', 'Zed']
  book.remove('Asha')            -> true
  book.remove('Asha')            -> false
  book.count()                   -> 2
  ```

- **Explanation:** `Asha` is saved after `Mira` but goes before it, because the search for its slot ends at position 0. Saving `Mira` again finds the existing entry, so only the phone number changes. Removing `Asha` shifts the later entries one step left.
- **Hints:**
  - **Hint 1:** Almost every method needs "where is this name, or where would it go?". Write it once as a helper.
  - **Hint 2:** The helper compares `this.entries[mid].name` with the wanted name and returns `{ found, position }`.
  - **Hint 3:** `save`: found means update; otherwise shift right from the back and write at `position`. `remove`: found means shift left over the gap and `pop()`.
- **Starter code:**

  ```js
  class ContactBook {
    constructor() {
      this.entries = [];
    }

    save(name, phone) {
      // TODO: add in sorted order or update the phone; return 'added' or 'updated'
    }

    lookup(name) {
      // TODO: return the phone number or null
    }

    remove(name) {
      // TODO: delete the contact; return true, or false if it was not there
    }

    count() {
      // TODO: return the number of contacts
    }

    names() {
      // TODO: return the names in alphabetical order as a new array
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I attempted every problem before reading its solution.
- [ ] I wrote a `low / high / mid` table for at least ten problems.
- [ ] I can write the iterative search without looking, and the recursive search with a helper.
- [ ] I can fix a search that stops early, loops forever or uses a fractional middle.
- [ ] I can return an insertion position and use it to keep an array sorted.
- [ ] I can search strings, records and custom orderings by changing only the comparison.
- [ ] I can count probes and explain `floor(log2 n) + 1`.
- [ ] I can say when binary search does not apply.

## Solutions and Explanations

### Solution 01: Which Way From the Middle

```js
const assert = require('node:assert/strict');

function directionFromMiddle(sortedNumbers, target) {
  if (sortedNumbers.length === 0) {
    return 'empty';
  }
  const middle = Math.floor((sortedNumbers.length - 1) / 2);
  const middleItem = sortedNumbers[middle];
  if (middleItem === target) {
    return 'found';
  }
  if (target < middleItem) {
    return 'go left';
  }
  return 'go right';
}

assert.equal(directionFromMiddle([10, 20, 30, 40, 50], 30), 'found');
assert.equal(directionFromMiddle([10, 20, 30, 40, 50], 20), 'go left');
assert.equal(directionFromMiddle([10, 20, 30, 40], 40), 'go right');
assert.equal(directionFromMiddle([], 5), 'empty');
assert.equal(directionFromMiddle([7], 7), 'found');
assert.equal(directionFromMiddle([10, 20], 20), 'go right'); // additional test: the middle of two items is position 0
console.log('Solution 01: all tests passed');
```

**Approach:** The empty list has no middle, so it is answered first. Otherwise the middle position `Math.floor((n - 1) / 2)` is the lower middle, which is exactly what `low + Math.floor((high - low) / 2)` gives for `low = 0` and `high = n - 1`. The three outcomes are the three branches of one pass of binary search.

**Dry run:** `directionFromMiddle([10, 20, 30, 40], 40)`.

| Step | length | middle | middleItem | decision |
|---|---|---|---|---|
| start | 4 | | | list is not empty |
| compute middle | 4 | `floor(3 / 2)` = 1 | 20 | |
| compare | 4 | 1 | 20 | 40 is not equal and not smaller, so `'go right'` |

**Time complexity:** O(1). One comparison chain, no loop.

**Space complexity:** O(1) auxiliary. Two constants.

**Edge cases:** An empty list returns `'empty'`. A one-item list has its middle at position 0. For two items the middle is position 0, the lower middle.

**Additional test:** `directionFromMiddle([10, 20], 20)` returns `'go right'`, because the middle item is the 10 at position 0 and 20 is larger (also asserted above).

### Solution 02: Two Middles of an Even Range

```js
const assert = require('node:assert/strict');

function middlePositions(low, high) {
  const half = Math.floor((high - low) / 2);
  const lowerMiddle = low + half;
  const upperMiddle = high - half;
  return [lowerMiddle, upperMiddle];
}

assert.deepEqual(middlePositions(0, 3), [1, 2]);
assert.deepEqual(middlePositions(0, 4), [2, 2]);
assert.deepEqual(middlePositions(7, 7), [7, 7]);
assert.deepEqual(middlePositions(9007199254740980, 9007199254740989), [9007199254740984, 9007199254740985]);
assert.deepEqual(middlePositions(10, 11), [10, 11]); // additional test: two positions, two middles
console.log('Solution 02: all tests passed');
```

**Approach:** `high - low` is the distance between the ends, and the middle of the range is about half that distance from either end. Rounding half down gives `half`. The lower middle is `half` steps above `low`; the upper middle is `half` steps below `high`. When the range holds an odd number of positions the distance is even, `low + half` and `high - half` meet, and both results are the same position. Because the sum `low + high` is never formed, nothing can exceed the safe integer limit.

**Dry run:** `middlePositions(0, 3)`.

| Step | low | high | half | lowerMiddle | upperMiddle |
|---|---|---|---|---|---|
| distance | 0 | 3 | `floor(3 / 2)` = 1 | | |
| lower | 0 | 3 | 1 | 0 + 1 = 1 | |
| upper | 0 | 3 | 1 | 1 | 3 - 1 = 2 |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary, plus the two-item result array.

**Edge cases:** `low === high` gives `[low, low]`. Two neighbouring positions give the two positions themselves. Huge values near `Number.MAX_SAFE_INTEGER` are safe because only differences are halved.

**Additional test:** `middlePositions(10, 11)` returns `[10, 11]` (also asserted above).

### Solution 03: How Many Candidates Remain

```js
const assert = require('node:assert/strict');

function candidatesLeft(low, high) {
  if (low > high) {
    return 0;
  }
  return high - low + 1;
}

assert.equal(candidatesLeft(0, 9), 10);
assert.equal(candidatesLeft(4, 4), 1);
assert.equal(candidatesLeft(5, 4), 0);
assert.equal(candidatesLeft(7, 2), 0);
assert.equal(candidatesLeft(0, -1), 0); // additional test: the range of an empty array
console.log('Solution 03: all tests passed');
```

**Approach:** Positions `low`, `low + 1`, ..., `high` are `high - low + 1` positions, because both ends count (the "fence post" rule: 4 to 6 is three positions, not two). When `low` is greater than `high` the formula would give zero or a negative number, so an `if` returns 0 for every empty range.

**Dry run:** `candidatesLeft(0, 9)` and `candidatesLeft(7, 2)`.

| Call | low | high | `low > high`? | result |
|---|---|---|---|---|
| first | 0 | 9 | no | 9 - 0 + 1 = 10 |
| second | 7 | 2 | yes | 0 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `low === high` is 1. `high = -1` with `low = 0` (an empty array) is 0, not -0, because the `if` returns the literal `0`.

**Additional test:** `candidatesLeft(0, -1)` returns 0 (also asserted above).

### Solution 04: Shrink the Range

```js
const assert = require('node:assert/strict');

function shrinkRange(low, high, mid, verdict) {
  if (verdict === 'too small') {
    return { low: mid + 1, high };
  }
  return { low, high: mid - 1 };
}

assert.deepEqual(shrinkRange(0, 10, 5, 'too small'), { low: 6, high: 10 });
assert.deepEqual(shrinkRange(0, 10, 5, 'too big'), { low: 0, high: 4 });
assert.deepEqual(shrinkRange(3, 3, 3, 'too big'), { low: 3, high: 2 });
assert.deepEqual(shrinkRange(3, 3, 3, 'too small'), { low: 4, high: 3 }); // additional test: also empty
assert.deepEqual(shrinkRange(0, 1, 0, 'too small'), { low: 1, high: 1 });
console.log('Solution 04: all tests passed');
```

**Approach:** When the item at `mid` is too small, sortedness says every item at or before `mid` is too small, so the new range starts at `mid + 1`. When it is too big, every item at or after `mid` is too big, so the new range ends at `mid - 1`. In both cases `mid` itself is dropped, which is what makes the search finish. The old `low` or `high` is kept for the side that did not change.

**Dry run:** `shrinkRange(0, 10, 5, 'too big')`.

| Step | low | high | mid | verdict | new range |
|---|---|---|---|---|---|
| input | 0 | 10 | 5 | too big | |
| apply | 0 | 10 | 5 | too big | `{ low: 0, high: 5 - 1 = 4 }` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (one small result object).

**Edge cases:** A single remaining candidate always produces an empty range (`low > high`). `shrinkRange(0, 1, 0, 'too small')` correctly leaves one candidate, position 1.

**Additional test:** `shrinkRange(3, 3, 3, 'too small')` returns `{ low: 4, high: 3 }` (also asserted above).

### Solution 05: Find a Number in a Sorted List

```js
const assert = require('node:assert/strict');

function binarySearch(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;

  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.equal(binarySearch(list, 27), 5);
assert.equal(binarySearch(list, 54), 8);
assert.equal(binarySearch(list, 10), -1);
assert.equal(binarySearch([], 3), -1);
assert.equal(binarySearch([8], 8), 0);
assert.equal(binarySearch(list, 2), 0); // additional test: the first item
assert.equal(binarySearch(list, 1), -1); // smaller than everything
assert.equal(binarySearch(list, 99), -1); // bigger than everything
console.log('Solution 05: all tests passed');
```

**Approach:** The range `low..high` always holds every position that could contain the target. Each pass probes the middle: equal means done; too small means everything up to `mid` is too small, so `low = mid + 1`; too big means `high = mid - 1`. When `low > high` the range is empty, so the target is absent and `-1` is returned. Moving past `mid` guarantees the range shrinks.

**Dry run:** `binarySearch(list, 27)`.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 20 | 20 < 27, so `low = 5` |
| 2 | 5 | 8 | 6 | 35 | 35 > 27, so `high = 5` |
| 3 | 5 | 5 | 5 | 27 | equal, return 5 |

**Time complexity:** O(log n), where n is the number of items. Each pass at least halves the range, so there are at most `floor(log2 n) + 1` passes.

**Space complexity:** O(1) auxiliary: `low`, `high`, `mid`. The input is only read.

**Edge cases:** An empty list gives `high = -1`, so the loop never runs. A one-item list is searched in one pass. A target below the first or above the last item narrows the range from one side until it is empty.

**Additional test:** `binarySearch(list, 2)` returns 0 and `binarySearch(list, 99)` returns `-1` (also asserted above).

### Solution 06: Trace the Probes

```js
const assert = require('node:assert/strict');

function probedIndexes(sortedNumbers, target) {
  const probes = [];
  let low = 0;
  let high = sortedNumbers.length - 1;

  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    probes.push(mid);
    if (sortedNumbers[mid] === target) {
      return probes;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return probes;
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.deepEqual(probedIndexes(list, 35), [4, 6]);
assert.deepEqual(probedIndexes(list, 10), [4, 1, 2, 3]);
assert.deepEqual(probedIndexes(list, 2), [4, 1, 0]);
assert.deepEqual(probedIndexes([], 3), []);
assert.deepEqual(probedIndexes(list, 60), [4, 6, 7, 8]); // additional test: bigger than everything
console.log('Solution 06: all tests passed');
```

**Approach:** The search is the normal one with a log book. Every pass computes `mid`, so recording `mid` right there writes down exactly the positions that are probed. A hit returns the log immediately (the hit is the last probe). When the range empties, the loop ends and the log, which already holds every probe, is returned.

**Dry run:** target 10 in `[2, 5, 9, 14, 20, 27, 35, 44, 54]`.

| Pass | low | high | mid | list[mid] | probes after the pass | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 20 | [4] | too big, `high = 3` |
| 2 | 0 | 3 | 1 | 5 | [4, 1] | too small, `low = 2` |
| 3 | 2 | 3 | 2 | 9 | [4, 1, 2] | too small, `low = 3` |
| 4 | 3 | 3 | 3 | 14 | [4, 1, 2, 3] | too big, `high = 2` |

Now `low > high`, so the loop ends and the four probes are returned.

**Time complexity:** O(log n), where n is the list length: at most `floor(log2 n) + 1` probes, each recorded in O(1).

**Space complexity:** O(log n) for the returned array of probes; O(1) auxiliary besides it.

**Edge cases:** An empty list never enters the loop and returns `[]`. A hit at the first probe returns a one-item array.

**Additional test:** Target 60 (bigger than everything) probes `[4, 6, 7, 8]` (also asserted above).

### Solution 07: Recursive Halving Search

```js
const assert = require('node:assert/strict');

function searchRecursive(sortedNumbers, target) {
  return searchBetween(sortedNumbers, target, 0, sortedNumbers.length - 1);
}

function searchBetween(sortedNumbers, target, low, high) {
  if (low > high) {
    return -1;
  }
  const mid = low + Math.floor((high - low) / 2);
  if (sortedNumbers[mid] === target) {
    return mid;
  }
  if (sortedNumbers[mid] < target) {
    return searchBetween(sortedNumbers, target, mid + 1, high);
  }
  return searchBetween(sortedNumbers, target, low, mid - 1);
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.equal(searchRecursive(list, 35), 6);
assert.equal(searchRecursive(list, 2), 0);
assert.equal(searchRecursive(list, 10), -1);
assert.equal(searchRecursive([], 3), -1);
assert.equal(searchRecursive([7], 7), 0);
assert.equal(searchRecursive(list, 54), 8); // additional test: the last item
console.log('Solution 07: all tests passed');
```

**Approach:** The loop version keeps `low` and `high` in variables; the recursive version keeps them in the arguments, and each call is a smaller copy of the same problem. The base case is the empty range. A hit returns `mid`. Otherwise the call for the right or left part does the rest, and its answer is **returned** unchanged, so it travels back up through every waiting call. Passing indexes instead of slices means no array is copied.

**Dry run:** `searchRecursive(list, 35)`.

| Call | low | high | mid | list[mid] | what happens |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 20 | 20 < 35, so return the call for 5 to 8 |
| 2 | 5 | 8 | 6 | 35 | equal, return 6 |

The 6 is handed back through call 1 to the caller.

**Time complexity:** O(log n): at most `floor(log2 n) + 1` calls, each doing constant work.

**Space complexity:** O(log n) auxiliary for the call stack (one frame per call); no copies of the array are made.

**Edge cases:** An empty list gives `low = 0`, `high = -1`, and the base case returns `-1` at once. A missing value shrinks the range until it is empty.

**Additional test:** `searchRecursive(list, 54)` returns 8 (also asserted above).

### Solution 08: Is It Listed

```js
const assert = require('node:assert/strict');

function positionOf(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function isMemberListed(sortedNumbers, target) {
  return positionOf(sortedNumbers, target) !== -1;
}

assert.equal(isMemberListed([4, 9, 12], 4), true);
assert.equal(isMemberListed([4, 9, 12], 5), false);
assert.equal(isMemberListed([4, 9, 12], 12), true);
assert.equal(isMemberListed([], 1), false);
assert.equal(isMemberListed([0, 1], 0), true); // additional test: the value 0 at position 0
console.log('Solution 08: all tests passed');
```

**Approach:** The search already says everything: any position from 0 up means "found" and `-1` means "not found". Comparing with `-1` turns that into a boolean. Writing `if (position)` or returning `Boolean(position)` would make position 0 look like "not found" and `-1` look like "found".

**Dry run:** `isMemberListed([4, 9, 12], 4)`.

| Step | low | high | mid | item | result so far |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | 9 | 9 > 4, so `high = 0` |
| 2 | 0 | 0 | 0 | 4 | equal, `positionOf` returns 0 |
| answer | | | | | `0 !== -1` is `true` |

**Time complexity:** O(log n) for the search, O(1) for the comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `false`. The first item (position 0) returns `true`.

**Additional test:** `isMemberListed([0, 1], 0)` returns `true`; the number 0 is both the value and the position (also asserted above).

### Solution 09: Which Copy Do You Get

```js
const assert = require('node:assert/strict');

function findAnyCopy(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findAnyCopy([1, 2, 2, 2, 3], 2), 2);
assert.equal(findAnyCopy([5, 5, 5, 5], 5), 1);
assert.equal(findAnyCopy([4, 7, 7, 7, 7, 9], 7), 2);
assert.equal(findAnyCopy([1, 2, 2, 3], 5), -1);
const copy = findAnyCopy([1, 2, 2, 3, 3, 3, 4], 3); // additional test: the position holds a 3, whichever it is
assert.equal([1, 2, 2, 3, 3, 3, 4][copy], 3);
console.log('Solution 09: all tests passed');
```

**Approach:** The code is the plain search. Its only guarantee is that the returned position holds the target. Which copy it is depends on where the probes happen to land: the loop stops at the first probe that hits. The invariant "if the target exists, some position of it is inside `low..high`" still holds, because equal values at the middle are never discarded before they are examined.

**Dry run:** `findAnyCopy([4, 7, 7, 7, 7, 9], 7)`.

| Pass | low | high | mid | item | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | equal, return 2 |

The copies at positions 1, 3 and 4 are never looked at.

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single copy behaves exactly as in the distinct case. With many copies the answer can change if the list gets longer or shorter by one, so never rely on "it returns the first one".

**Additional test:** For `[1, 2, 2, 3, 3, 3, 4]` and target 3, the returned position holds a 3 (asserted above); the value itself is the only promise.

### Solution 10: Find a Name in an Alphabetical List

```js
const assert = require('node:assert/strict');

function findName(sortedNames, name) {
  let low = 0;
  let high = sortedNames.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNames[mid] === name) {
      return mid;
    }
    if (sortedNames[mid] < name) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const names = ['Asha', 'Bilal', 'Chen', 'Dara', 'Elif'];
assert.equal(findName(names, 'Chen'), 2);
assert.equal(findName(names, 'Aaron'), -1);
assert.equal(findName(['Bob', 'alice'], 'alice'), 1);
assert.equal(findName([], 'Zed'), -1);
assert.equal(findName(names, 'Elif'), 4); // additional test: the last name
assert.equal(findName(names, 'asha'), -1); // case matters
console.log('Solution 10: all tests passed');
```

**Approach:** Binary search never needs numbers. It needs only "equal", "comes before" and "comes after", and JavaScript's `===` and `<` give those for strings too (letter by letter, by character code). So the loop is the numeric one with the names swapped in. The list must have been ordered by the same comparison, which is why `['Bob', 'alice']` counts as sorted but `['alice', 'Bob']` would not.

**Dry run:** `findName(names, 'Aaron')`.

| Pass | low | high | mid | names[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | Chen | `'Chen' < 'Aaron'` is false, so `high = 1` |
| 2 | 0 | 1 | 0 | Asha | `'Asha' < 'Aaron'` is false (`s` after `a`), so `high = -1` |
| end | 0 | -1 | | | empty range, return -1 |

**Time complexity:** O(m log n) in the worst case, where n is the number of names and m the length of a name, because each string comparison may read up to m letters. For short names this is O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1`. `'asha'` is not `'Asha'`: matching is case-sensitive.

**Additional test:** `findName(names, 'Elif')` returns 4 and `findName(names, 'asha')` returns `-1` (also asserted above).

### Solution 11: Fix the Short-Sighted Loop

```js
const assert = require('node:assert/strict');

function findShortSighted(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findShortSighted([10, 20, 30, 40, 50], 50), 4);
assert.equal(findShortSighted([10, 20, 30, 40, 50], 20), 1);
assert.equal(findShortSighted([7], 7), 0);
assert.equal(findShortSighted([10, 20, 30], 25), -1);
assert.equal(findShortSighted([], 4), -1);
assert.equal(findShortSighted([3, 6], 6), 1); // additional test: two items, the second one wanted
console.log('Solution 11: all tests passed');
```

**Approach:** In an inclusive range, `low === high` means one candidate remains, and it has not been examined yet. The buggy condition `low < high` stops the loop at exactly that moment, so a target that survives as the last candidate is never found. Changing `<` to `<=` lets the final candidate through the loop body. Every other line was already right.

**Dry run (the buggy loop, searching 20 in `[10, 20, 30, 40, 50]`):**

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 30 | too big, `high = 1` |
| 2 | 0 | 1 | 0 | 10 | too small, `low = 1` |
| 3 | 1 | 1 | | | `1 < 1` is false: stop, return `-1` (the fix `1 <= 1` examines position 1 and finds 20) |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list never entered the buggy loop at all. An empty list still returns `-1` because `0 <= -1` is false.

**Additional test:** `findShortSighted([3, 6], 6)` returns 1 (also asserted above).

### Solution 12: Fix the Stuck Loop

```js
const assert = require('node:assert/strict');

function findStuck(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  let passes = 0;
  while (low <= high) {
    passes += 1;
    if (passes > 100) {
      throw new Error('stuck: low and high stopped changing');
    }
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findStuck([10, 20], 20), 1);
assert.equal(findStuck([10, 20, 30, 40], 40), 3);
assert.equal(findStuck([5], 5), 0);
assert.equal(findStuck([10, 20], 15), -1);
assert.equal(findStuck([], 1), -1);
assert.equal(findStuck([1, 2, 3, 4, 5, 6, 7, 8], 8), 7); // additional test: a longer list, target at the end
console.log('Solution 12: all tests passed');
```

**Approach:** The probed position `mid` has been compared with the target and rejected, so it must leave the range. The buggy line `low = mid` kept it in. With a two-item range `mid` rounds down to `low`, so `low = mid` changed nothing and the next pass repeated the last one. `low = mid + 1` always removes at least `mid`, so `high - low` strictly shrinks. The counter is kept as a debugging safety net; correct code never reaches it.

**Dry run:** `findStuck([10, 20], 20)` after the fix.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 10 | too small, `low = 0 + 1 = 1` (the bug would have written 0) |
| 2 | 1 | 1 | 1 | 20 | equal, return 1 |

**Time complexity:** O(log n), where n is the list length; the counter never exceeds about `log2 n + 1`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Searching for 15 in `[10, 20]` ends with `low = 1`, `high = 0`: empty, return `-1`. An empty list returns `-1` without a pass.

**Additional test:** `findStuck([1, 2, 3, 4, 5, 6, 7, 8], 8)` returns 7 (also asserted above).

### Solution 13: Fix the Fractional Middle

```js
const assert = require('node:assert/strict');

function findFractional(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findFractional([10, 20, 30, 40], 30), 2);
assert.equal(findFractional([10, 20, 30, 40], 10), 0);
assert.equal(findFractional([10, 20, 30, 40, 50], 50), 4);
assert.equal(findFractional([10, 20, 30, 40], 25), -1);
assert.equal(findFractional([], 1), -1);
for (let wanted = 0; wanted < 6; wanted += 1) { // additional test: every position of a six-item list
  assert.equal(findFractional([0, 1, 2, 3, 4, 5], wanted), wanted);
}
console.log('Solution 13: all tests passed');
```

**Approach:** Positions are whole numbers, so the middle must be whole. `(low + high) / 2` is fractional whenever `low + high` is odd, and `array[1.5]` is `undefined`; both `undefined === target` and `undefined < target` are false, so the code falls into the "too big" branch and discards the wrong half. `low + Math.floor((high - low) / 2)` is always a whole number from `low` to `high`, and it never adds the two ends.

**Dry run:** `findFractional([10, 20, 30, 40], 30)` after the fix.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | `0 + floor(3 / 2)` = 1 | 20 | too small, `low = 2` |
| 2 | 2 | 3 | `2 + floor(1 / 2)` = 2 | 30 | equal, return 2 |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Lists of odd length "worked" in the buggy version only while `low + high` stayed even, which hides the bug. An empty list never enters the loop.

**Additional test:** All six positions of `[0, 1, 2, 3, 4, 5]` are found (asserted by the loop above).

### Solution 14: Alphabetical Slot for a New Word

```js
const assert = require('node:assert/strict');

function slotForWord(sortedWords, word) {
  let low = 0;
  let high = sortedWords.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedWords[mid] === word) {
      return mid;
    }
    if (sortedWords[mid] < word) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

const words = ['apple', 'cherry', 'grape', 'mango'];
assert.equal(slotForWord(words, 'banana'), 1);
assert.equal(slotForWord(words, 'grape'), 2);
assert.equal(slotForWord(words, 'zebra'), 4);
assert.equal(slotForWord(words, 'aardvark'), 0);
assert.equal(slotForWord([], 'kiwi'), 0);
assert.equal(slotForWord(words, 'lemon'), 3); // additional test: between 'grape' and 'mango'
console.log('Solution 14: all tests passed');
```

**Approach:** Two things hold when the loop ends: every word left of `low` is smaller than `word`, and every word from `high + 1` on is bigger. Since `low = high + 1` at the end, the two groups meet exactly at `low`, which is where the word belongs. A hit returns its own position, which is also where it "belongs".

**Dry run:** `slotForWord(words, 'banana')`.

| Pass | low | high | mid | words[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | cherry | `'cherry' < 'banana'` is false, so `high = 0` |
| 2 | 0 | 0 | 0 | apple | `'apple' < 'banana'` is true, so `low = 1` |
| end | 1 | 0 | | | empty range, return `low`, which is 1 |

**Time complexity:** O(m log n), where n is the number of words and m the longest word (each comparison reads up to m letters); O(log n) for short words.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A word after everything returns `length`. A word before everything returns 0. An empty list returns 0.

**Additional test:** `slotForWord(words, 'lemon')` returns 3 (also asserted above).

### Solution 15: Open a Slot In Place

```js
const assert = require('node:assert/strict');

function insertInPlace(sortedNumbers, value) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < value) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  const slot = low;
  for (let index = sortedNumbers.length - 1; index >= slot; index -= 1) {
    sortedNumbers[index + 1] = sortedNumbers[index];
  }
  sortedNumbers[slot] = value;
  return slot;
}

const middle = [10, 20, 40];
assert.equal(insertInPlace(middle, 30), 2);
assert.deepEqual(middle, [10, 20, 30, 40]);
const front = [10, 20, 40];
assert.equal(insertInPlace(front, 5), 0);
assert.deepEqual(front, [5, 10, 20, 40]);
const back = [10, 20, 40];
assert.equal(insertInPlace(back, 50), 3);
assert.deepEqual(back, [10, 20, 40, 50]);
const empty = [];
assert.equal(insertInPlace(empty, 7), 0);
assert.deepEqual(empty, [7]);
const single = [8]; // additional test
assert.equal(insertInPlace(single, 3), 0);
assert.deepEqual(single, [3, 8]);
console.log('Solution 15: all tests passed');
```

**Approach:** Because the value is promised to be absent, the search never needs an "equal" branch: a probe is either smaller than the value (go right) or bigger (go left), and the loop always ends with `low` at the slot. Room is made by copying items one step right **from the back**: copying the last item first never overwrites an item that still has to move. The slot is then free, and the value is written into it. Items before the slot are never touched.

**Dry run:** `insertInPlace([10, 20, 40], 30)`.

| Step | low | high | mid | action | array |
|---|---|---|---|---|---|
| search 1 | 0 | 2 | 1 | 20 < 30, so `low = 2` | 10, 20, 40 |
| search 2 | 2 | 2 | 2 | 40 < 30 is false, so `high = 1` | 10, 20, 40 |
| slot | 2 | 1 | | slot is `low`, 2 | 10, 20, 40 |
| shift index 2 | | | | `numbers[3] = numbers[2]` | 10, 20, 40, 40 |
| write | | | | `numbers[2] = 30` | 10, 20, 30, 40 |

**Time complexity:** O(n) in the worst case, where n is the array length: the search is O(log n) but shifting up to n items dominates. This is why a constantly changing sorted array is a poor fit.

**Space complexity:** O(1) auxiliary. The array grows by one item.

**Edge cases:** Inserting past the end (slot equals the length) shifts nothing. Inserting into an empty array writes the value at position 0.

**Additional test:** Inserting 3 into `[8]` returns 0 and leaves `[3, 8]` (also asserted above).

### Solution 16: Biggest List for a Probe Budget

```js
const assert = require('node:assert/strict');

function largestListFor(probes) {
  let size = 0;
  for (let probe = 1; probe <= probes; probe += 1) {
    size = size * 2 + 1; // two halves of the old size, plus the middle item
  }
  return size;
}

function maxProbesFor(size) {
  let probes = 0;
  let remaining = size;
  while (remaining > 0) {
    probes += 1;
    remaining = Math.floor(remaining / 2);
  }
  return probes;
}

assert.equal(largestListFor(0), 0);
assert.equal(largestListFor(1), 1);
assert.equal(largestListFor(3), 7);
assert.equal(largestListFor(10), 1023);
assert.equal(largestListFor(20), 1048575);
for (let budget = 1; budget <= 25; budget += 1) { // additional test: it agrees with the probe count of Example 5
  const biggest = largestListFor(budget);
  assert.equal(maxProbesFor(biggest), budget);
  assert.equal(maxProbesFor(biggest + 1), budget + 1);
}
console.log('Solution 16: all tests passed');
```

**Approach:** Suppose `size` items can be searched with `p` probes. With `p + 1` probes, the first probe looks at the middle item and leaves one side of at most `size` items, which the remaining `p` probes can handle. By symmetry both sides may have `size` items, plus the middle item itself: `2 * size + 1`. Starting from 0 items for 0 probes and applying this once per probe gives 1, 3, 7, 15, ..., which is `2^probes - 1`. This is the reverse of the idea "doubling the list adds one probe".

**Dry run:** `largestListFor(3)`.

| Step | probe | size before | size after |
|---|---|---|---|
| start | | | 0 |
| 1 | 1 | 0 | 0 * 2 + 1 = 1 |
| 2 | 2 | 1 | 1 * 2 + 1 = 3 |
| 3 | 3 | 3 | 3 * 2 + 1 = 7 |

**Time complexity:** O(p), where p is the probe budget: one loop pass per probe.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A budget of 0 never enters the loop and returns 0. Forty probes give 1,099,511,627,775, still far below the safe integer limit.

**Additional test:** For budgets 1 to 25 the answer needs exactly that many probes and the next bigger list needs one more (asserted by the loop above).

### Solution 17: Linear Versus Halving Count

```js
const assert = require('node:assert/strict');

function compareSearchCosts(sortedNumbers, target) {
  let linear = 0;
  for (let index = 0; index < sortedNumbers.length; index += 1) {
    linear += 1;
    if (sortedNumbers[index] === target) {
      break;
    }
  }

  let binary = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    binary += 1;
    if (sortedNumbers[mid] === target) {
      break;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return { linear, binary };
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.deepEqual(compareSearchCosts(list, 54), { linear: 9, binary: 4 });
assert.deepEqual(compareSearchCosts(list, 2), { linear: 1, binary: 3 });
assert.deepEqual(compareSearchCosts(list, 20), { linear: 5, binary: 1 });
assert.deepEqual(compareSearchCosts(list, 10), { linear: 9, binary: 4 });
assert.deepEqual(compareSearchCosts([], 3), { linear: 0, binary: 0 });
assert.deepEqual(compareSearchCosts([7], 7), { linear: 1, binary: 1 }); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** Two independent searches, each with its own counter. The scan adds 1 for every item it looks at and leaves the loop on a match, so a miss counts all items. The binary search adds 1 for every probe. Comparing the two numbers shows that halving is not magic: for a target at the front a scan is cheaper, but the scan's worst case is `n` while the halving search never exceeds `floor(log2 n) + 1`.

**Dry run:** target 2 in `[2, 5, 9, 14, 20, 27, 35, 44, 54]`.

| Way | Step | looks at | counter |
|---|---|---|---|
| scan | index 0 | 2, match, `break` | linear = 1 |
| halving | pass 1 | position 4 (20, too big) | binary = 1 |
| halving | pass 2 | position 1 (5, too big) | binary = 2 |
| halving | pass 3 | position 0 (2, match) | binary = 3 |

**Time complexity:** O(n) for the scan plus O(log n) for the halving search, so O(n) in total; the counts themselves are what the function reports.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list reports `{ linear: 0, binary: 0 }`. A one-item list reports 1 and 1.

**Additional test:** `compareSearchCosts([7], 7)` returns `{ linear: 1, binary: 1 }` (also asserted above).

### Solution 18: Search a Descending List

```js
const assert = require('node:assert/strict');

function findInDescending(descendingNumbers, target) {
  let low = 0;
  let high = descendingNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (descendingNumbers[mid] === target) {
      return mid;
    }
    if (descendingNumbers[mid] > target) {
      low = mid + 1; // the middle is bigger, so the target is among the smaller items on the right
    } else {
      high = mid - 1; // the middle is smaller, so the target is among the bigger items on the left
    }
  }
  return -1;
}

const scores = [90, 70, 55, 40, 25, 10];
assert.equal(findInDescending(scores, 40), 3);
assert.equal(findInDescending(scores, 90), 0);
assert.equal(findInDescending(scores, 60), -1);
assert.equal(findInDescending([], 1), -1);
assert.equal(findInDescending(scores, 10), 5); // additional test: the smallest value, at the end
console.log('Solution 18: all tests passed');
```

**Approach:** Nothing about binary search depends on the order being ascending; it depends on knowing which side the target is on. In a descending list the items to the right of the middle are smaller, so a middle that is **bigger** than the target means the target is on the right (`low = mid + 1`), and a middle that is **smaller** means it is on the left. Only the comparison in the second branch is flipped; both moves still step past `mid`.

**Dry run:** target 40 in `[90, 70, 55, 40, 25, 10]`.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 55 | 55 > 40, so `low = 3` |
| 2 | 3 | 5 | 4 | 25 | 25 < 40, so `high = 3` |
| 3 | 3 | 3 | 3 | 40 | equal, return 3 |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A value between two items (60) returns `-1`. An empty list returns `-1`.

**Additional test:** `findInDescending(scores, 10)` returns 5 (also asserted above).

### Solution 19: Find an Order by ID

```js
const assert = require('node:assert/strict');

function findOrderById(orders, id) {
  let low = 0;
  let high = orders.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const midId = orders[mid].id;
    if (midId === id) {
      return orders[mid];
    }
    if (midId < id) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return null;
}

const orders = [
  { id: 1004, customer: 'Mia', total: 20 },
  { id: 1011, customer: 'Noor', total: 75 },
  { id: 1020, customer: 'Omar', total: 12 },
  { id: 1033, customer: 'Pia', total: 48 },
  { id: 1051, customer: 'Quinn', total: 99 },
];
assert.deepEqual(findOrderById(orders, 1020), { id: 1020, customer: 'Omar', total: 12 });
assert.equal(findOrderById(orders, 1021), null);
assert.equal(findOrderById([], 5), null);
assert.equal(findOrderById(orders, 1004), orders[0]); // additional test: the very same object, first order
assert.equal(findOrderById(orders, 1051).customer, 'Quinn');
console.log('Solution 19: all tests passed');
```

**Approach:** The orders are sorted by `id`, so the key is `orders[mid].id`. The loop is the numeric one with one change: the comparison reads the key, never the object. A hit returns the whole record so the caller can read the other fields, and a miss returns `null` because `-1` is a position, not an order.

**Dry run:** `findOrderById(orders, 1021)`.

| Pass | low | high | mid | midId | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 1020 | 1020 < 1021, so `low = 3` |
| 2 | 3 | 4 | 3 | 1033 | 1033 > 1021, so `high = 2` |
| end | 3 | 2 | | | empty range, return `null` |

**Time complexity:** O(log n), where n is the number of orders.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `null`. The first and last orders are found.

**Additional test:** `findOrderById(orders, 1004)` returns the same object as `orders[0]` (also asserted above).

### Solution 20: Which Values Does the Search Miss

```js
const assert = require('node:assert/strict');

function positionOf(numbers, target) {
  let low = 0;
  let high = numbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (numbers[mid] === target) {
      return mid;
    }
    if (numbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function missedValues(numbers) {
  const missed = [];
  for (let index = 0; index < numbers.length; index += 1) {
    if (positionOf(numbers, numbers[index]) === -1) {
      missed.push(numbers[index]);
    }
  }
  return missed;
}

assert.deepEqual(missedValues([40, 10, 30, 20, 50]), [40, 10, 20]);
assert.deepEqual(missedValues([10, 20, 30, 40, 50]), []);
assert.deepEqual(missedValues([3, 1, 2]), [3]);
assert.deepEqual(missedValues([5, 4, 3, 2, 1]), [5, 4, 2, 1]);
assert.deepEqual(missedValues([]), []);
assert.deepEqual(missedValues([2, 9, 4, 7]), [4, 7]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Every value of the array is, by definition, present, so a correct search would find all of them. Running the search for each item and collecting the `-1` answers shows exactly which values the unsorted order hides. The count of misses is a measure of how badly the precondition is broken, and a sorted array always gives an empty result.

**Dry run:** `missedValues([3, 1, 2])`.

| Target | probes | result | missed so far |
|---|---|---|---|
| 3 | position 1 (1, too small), position 2 (2, too small), range empty | -1 | [3] |
| 1 | position 1 (1, equal) | 1 | [3] |
| 2 | position 1 (1, too small), position 2 (2, equal) | 2 | [3] |

**Time complexity:** O(n log n), where n is the array length: one O(log n) search per item.

**Space complexity:** O(k) for the returned array of k missed values; O(1) auxiliary besides it.

**Edge cases:** An empty array returns `[]`. One item is always found (it is the middle).

**Additional test:** `missedValues([2, 9, 4, 7])` returns `[4, 7]` (also asserted above).

### Solution 21: Verify an Insertion Claim

```js
const assert = require('node:assert/strict');

function isCorrectSlot(sortedNumbers, target, slot) {
  if (!Number.isInteger(slot) || slot < 0 || slot > sortedNumbers.length) {
    return false;
  }
  const leftIsSmaller = slot === 0 || sortedNumbers[slot - 1] < target;
  const rightIsBigger = slot === sortedNumbers.length || sortedNumbers[slot] > target;
  return leftIsSmaller && rightIsBigger;
}

function slotFromSearch(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(isCorrectSlot([10, 20, 40], 30, 2), true);
assert.equal(isCorrectSlot([10, 20, 40], 30, 1), false);
assert.equal(isCorrectSlot([10, 20, 40], 50, 3), true);
assert.equal(isCorrectSlot([10, 20, 40], 20, 1), false);
assert.equal(isCorrectSlot([10, 20, 40], 30, 7), false);
assert.equal(isCorrectSlot([], 8, 0), true);
const items = [10, 20, 40, 70];
for (let target = 0; target <= 80; target += 1) { // additional test: the search's final low is always a correct slot
  if (target !== 10 && target !== 20 && target !== 40 && target !== 70) {
    assert.equal(isCorrectSlot(items, target, slotFromSearch(items, target)), true);
  }
}
console.log('Solution 21: all tests passed');
```

**Approach:** A slot is correct when the item just before it is smaller than the target and the item at the slot is bigger. In a sorted list those two neighbours speak for all the others: everything further left is smaller still, and everything further right is bigger still. The edges are special: slot 0 has no left neighbour and slot `length` has no right neighbour, so those sides pass automatically. A slot that is not a whole number in range is rejected first, which also protects against reading outside the list. This is exactly the second invariant of a failed binary search, checked directly.

**Dry run:** `isCorrectSlot([10, 20, 40], 30, 1)`.

| Check | value | result |
|---|---|---|
| slot in range? | 1 is a whole number from 0 to 3 | yes |
| left neighbour | `slot === 0`? no; `items[0]` is 10, `10 < 30` | true |
| right neighbour | `slot === 3`? no; `items[1]` is 20, `20 > 30` | false |
| answer | `true && false` | `false` |

**Time complexity:** O(1): two comparisons and no loop.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target already present is rejected for every slot: at its own position the item is not bigger, and one position later the left neighbour is not smaller. A slot of 7 or `-1` or `1.5` is rejected. An empty list accepts only slot 0.

**Additional test:** For every absent target from 0 to 80, the `low` that a failed search ends with passes the check (asserted by the loop above).

### Solution 22: Case-Blind Word Lookup

```js
const assert = require('node:assert/strict');

function findIgnoringCase(sortedWords, word) {
  const wanted = word.toLowerCase();
  let low = 0;
  let high = sortedWords.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const midWord = sortedWords[mid].toLowerCase();
    if (midWord === wanted) {
      return mid;
    }
    if (midWord < wanted) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const glossary = ['apple', 'Banana', 'cherry', 'Date', 'elder'];
assert.equal(findIgnoringCase(glossary, 'BANANA'), 1);
assert.equal(findIgnoringCase(glossary, 'date'), 3);
assert.equal(findIgnoringCase(glossary, 'fig'), -1);
assert.equal(findIgnoringCase([], 'x'), -1);
assert.equal(findIgnoringCase(glossary, 'Apple'), 0); // additional test: a capital in the query only
assert.equal(findIgnoringCase(glossary, 'ELDER'), 4);
console.log('Solution 22: all tests passed');
```

**Approach:** Binary search is correct only when the search compares by the same rule that ordered the data. This list is ordered by lower-case form, so every comparison is made between lower-case forms: the wanted word is lowered once, and the middle word is lowered on each probe. Comparing the raw strings would put `'Banana'` before `'apple'` (a capital letter has a smaller code), which contradicts the list order and sends the search the wrong way.

**Dry run:** `findIgnoringCase(glossary, 'date')`.

| Pass | low | high | mid | midWord (lower) | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | cherry | `'cherry' < 'date'`, so `low = 3` |
| 2 | 3 | 4 | 3 | date | equal, return 3 |

**Time complexity:** O(m log n), where n is the number of words and m the word length: each probe lower-cases and compares one word.

**Space complexity:** O(m) auxiliary for the lower-cased strings; the input is not changed.

**Edge cases:** An empty list returns `-1`. The query's capitalisation never matters. Two words that differ only in case are excluded by the constraints.

**Additional test:** `findIgnoringCase(glossary, 'Apple')` returns 0 and `'ELDER'` returns 4 (also asserted above).

### Solution 23: Worst Case in This Array

```js
const assert = require('node:assert/strict');

function countProbes(sortedNumbers, target) {
  let probes = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    probes += 1;
    if (sortedNumbers[mid] === target) {
      return probes;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return probes;
}

function worstCaseProbes(sortedNumbers) {
  let worst = 0;
  for (let index = 0; index < sortedNumbers.length; index += 1) {
    const probes = countProbes(sortedNumbers, sortedNumbers[index]);
    if (probes > worst) {
      worst = probes;
    }
  }
  return worst;
}

assert.equal(worstCaseProbes([]), 0);
assert.equal(worstCaseProbes([5]), 1);
assert.equal(worstCaseProbes([1, 2, 3]), 2);
assert.equal(worstCaseProbes([1, 2, 3, 4, 5, 6, 7]), 3);
assert.equal(worstCaseProbes([1, 2, 3, 4, 5, 6, 7, 8]), 4);
for (let size = 0; size <= 200; size += 1) { // additional test: it matches floor(log2 n) + 1
  const numbers = [];
  for (let value = 0; value < size; value += 1) {
    numbers.push(value);
  }
  const expected = size === 0 ? 0 : Math.floor(Math.log2(size)) + 1;
  assert.equal(worstCaseProbes(numbers), expected);
}
console.log('Solution 23: all tests passed');
```

**Approach:** A helper counts the probes for one target. The outer loop asks it for every item and keeps the largest answer. Measuring like this turns the claim "at most `floor(log2 n) + 1`" into something you can check for any size, which is the habit to build before trusting any complexity formula.

**Dry run:** `worstCaseProbes([1, 2, 3])`.

| Target | probes | worst after |
|---|---|---|
| 1 | position 1 (2, too big), position 0 (1, equal): 2 | 2 |
| 2 | position 1 (2, equal): 1 | 2 |
| 3 | position 1 (2, too small), position 2 (3, equal): 2 | 2 |

**Time complexity:** O(n log n), where n is the list length: n searches of O(log n) each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list never runs the outer loop and returns 0. One item returns 1.

**Additional test:** For every size from 0 to 200 the measured worst case equals `floor(log2 size) + 1` (asserted by the loop above).

### Solution 24: Recursive Insertion Position

```js
const assert = require('node:assert/strict');

function insertionPositionRecursive(sortedNumbers, target) {
  return slotBetween(sortedNumbers, target, 0, sortedNumbers.length - 1);
}

function slotBetween(sortedNumbers, target, low, high) {
  if (low > high) {
    return low;
  }
  const mid = low + Math.floor((high - low) / 2);
  if (sortedNumbers[mid] === target) {
    return mid;
  }
  if (sortedNumbers[mid] < target) {
    return slotBetween(sortedNumbers, target, mid + 1, high);
  }
  return slotBetween(sortedNumbers, target, low, mid - 1);
}

const list = [10, 20, 40, 50];
assert.equal(insertionPositionRecursive(list, 30), 2);
assert.equal(insertionPositionRecursive(list, 10), 0);
assert.equal(insertionPositionRecursive(list, 60), 4);
assert.equal(insertionPositionRecursive(list, 5), 0);
assert.equal(insertionPositionRecursive([], 8), 0);
assert.equal(insertionPositionRecursive(list, 45), 3); // additional test: between 40 and 50
console.log('Solution 24: all tests passed');
```

**Approach:** The loop version ends by returning `low`; in the recursive version the call that receives an empty range plays that part, so its base case returns `low` instead of `-1`. The "smaller on the left, bigger on the right" statement holds for every call's `low` and `high`, so the `low` of the first empty range is the slot. The answer travels back up unchanged because every recursive call is returned.

**Dry run:** `insertionPositionRecursive([10, 20, 40, 50], 30)`.

| Call | low | high | mid | list[mid] | what happens |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 20 | 20 < 30, return the call for 2 to 3 |
| 2 | 2 | 3 | 2 | 40 | 40 > 30, return the call for 2 to 1 |
| 3 | 2 | 1 | | | `low > high`, return `low`, which is 2 |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(log n) auxiliary for the call stack.

**Edge cases:** An empty list returns 0 (`low = 0`, `high = -1`). A value bigger than everything ends with `low = length`.

**Additional test:** `insertionPositionRecursive(list, 45)` returns 3 (also asserted above).

### Solution 25: Find a Letter in a Sorted String

```js
const assert = require('node:assert/strict');

function findLetter(sortedLetters, letter) {
  let low = 0;
  let high = sortedLetters.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const middleLetter = sortedLetters[mid];
    if (middleLetter === letter) {
      return mid;
    }
    if (middleLetter < letter) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findLetter('acefhkmpt', 'h'), 4);
assert.equal(findLetter('acefhkmpt', 'a'), 0);
assert.equal(findLetter('acefhkmpt', 'z'), -1);
assert.equal(findLetter('', 'a'), -1);
assert.equal(findLetter('a', 'a'), 0);
assert.equal(findLetter('acefhkmpt', 't'), 8); // additional test: the last letter
assert.equal(findLetter('acefhkmpt', 'b'), -1); // between two letters
console.log('Solution 25: all tests passed');
```

**Approach:** A string offers `length` and indexing by position, which is all binary search needs, so the loop is unchanged. One-character strings compare in alphabetical order for lowercase letters, so `<` answers "does this letter come before the wanted one?". No array and no `indexOf` is involved, and strings are never changed.

**Dry run:** `findLetter('acefhkmpt', 'b')`.

| Pass | low | high | mid | letter | decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | h | `'h' < 'b'` is false, so `high = 3` |
| 2 | 0 | 3 | 1 | c | `'c' < 'b'` is false, so `high = 0` |
| 3 | 0 | 0 | 0 | a | `'a' < 'b'` is true, so `low = 1` |
| end | 1 | 0 | | | empty range, return -1 |

**Time complexity:** O(log n), where n is the string length (at most 26 here).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty string returns `-1`. The first and last letters are found. A letter between two present ones returns `-1`.

**Additional test:** `findLetter('acefhkmpt', 't')` returns 8 (also asserted above).

### Solution 26: Search Within Given Positions

```js
const assert = require('node:assert/strict');

function searchBetweenPositions(sortedNumbers, target, start, end) {
  let low = start;
  let high = end;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.equal(searchBetweenPositions(list, 27, 0, 8), 5);
assert.equal(searchBetweenPositions(list, 27, 6, 8), -1);
assert.equal(searchBetweenPositions(list, 35, 4, 6), 6);
assert.equal(searchBetweenPositions(list, 9, 3, 2), -1);
assert.equal(searchBetweenPositions([], 1, 0, -1), -1);
assert.equal(searchBetweenPositions(list, 54, 8, 8), 8); // additional test: a one-position section
assert.equal(searchBetweenPositions(list, 2, 0, 2), 0);
console.log('Solution 26: all tests passed');
```

**Approach:** The search never needed the range to be the whole array. All it relies on is the invariant "if the target is inside this section, it is between `low` and `high`". Starting `low` and `high` at the section's ends makes the invariant true at the start for the section, and every later step keeps it true. Because `mid` is a position in the same array, the returned position is already a position in the whole array. A section with `start > end` fails the loop test at once.

**Dry run:** `searchBetweenPositions(list, 35, 4, 6)`.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 4 | 6 | 5 | 27 | 27 < 35, so `low = 6` |
| 2 | 6 | 6 | 6 | 35 | equal, return 6 |

**Time complexity:** O(log m), where m is the number of positions in the section (`end - start + 1`).

**Space complexity:** O(1) auxiliary; the section is not copied.

**Edge cases:** A value outside the section is not found even if it is elsewhere in the array. The caller must keep `end` below the array length.

**Additional test:** `searchBetweenPositions(list, 54, 8, 8)` returns 8 (also asserted above).

### Solution 27: Search Either Order

```js
const assert = require('node:assert/strict');

function findInEitherOrder(numbers, target) {
  const ascending = numbers.length < 2 || numbers[0] < numbers[numbers.length - 1];
  let low = 0;
  let high = numbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (numbers[mid] === target) {
      return mid;
    }
    const middleIsBefore = ascending ? numbers[mid] < target : numbers[mid] > target;
    if (middleIsBefore) {
      low = mid + 1; // the target lies after the middle in the list's own order
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findInEitherOrder([2, 5, 9, 14], 9), 2);
assert.equal(findInEitherOrder([14, 9, 5, 2], 9), 1);
assert.equal(findInEitherOrder([9, 5, 2], 4), -1);
assert.equal(findInEitherOrder([7], 7), 0);
assert.equal(findInEitherOrder([], 3), -1);
assert.equal(findInEitherOrder([14, 9, 5, 2], 2), 3); // additional test: last item of a descending list
assert.equal(findInEitherOrder([2, 5, 9, 14], 1), -1);
console.log('Solution 27: all tests passed');
```

**Approach:** With different values, a sorted list's first item is smaller than its last item exactly when the list ascends. That one comparison fixes the direction before the loop. Inside the loop, the question "does the middle item come **before** the target in this list's own order?" is `numbers[mid] < target` when ascending and `numbers[mid] > target` when descending. If it does, the target is after it and the left side is discarded; otherwise the right side is discarded. Lists of zero or one item are treated as ascending, which is harmless.

**Dry run:** `findInEitherOrder([14, 9, 5, 2], 5)`.

| Pass | low | high | mid | numbers[mid] | ascending? | middleIsBefore | decision |
|---|---|---|---|---|---|---|---|
| setup | | | | | `14 < 2` is false, so no | | |
| 1 | 0 | 3 | 1 | 9 | no | `9 > 5` is true | `low = 2` |
| 2 | 2 | 3 | 2 | 5 | no | | equal, return 2 |

**Time complexity:** O(log n), where n is the list length; the direction test is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item lists never need a direction. A target absent from a descending list returns `-1`.

**Additional test:** `findInEitherOrder([14, 9, 5, 2], 2)` returns 3 (also asserted above).

### Solution 28: Remove by Search

```js
const assert = require('node:assert/strict');

function removeSorted(sortedNumbers, value) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  let position = -1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === value) {
      position = mid;
      break;
    }
    if (sortedNumbers[mid] < value) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  if (position === -1) {
    return false;
  }
  for (let index = position; index < sortedNumbers.length - 1; index += 1) {
    sortedNumbers[index] = sortedNumbers[index + 1];
  }
  sortedNumbers.pop();
  return true;
}

const middle = [10, 20, 30, 40];
assert.equal(removeSorted(middle, 20), true);
assert.deepEqual(middle, [10, 30, 40]);
const missing = [10, 20, 30, 40];
assert.equal(removeSorted(missing, 25), false);
assert.deepEqual(missing, [10, 20, 30, 40]);
const last = [10, 20, 30, 40];
assert.equal(removeSorted(last, 40), true);
assert.deepEqual(last, [10, 20, 30]);
assert.equal(removeSorted([], 5), false);
const only = [9]; // additional test: removing the only item
assert.equal(removeSorted(only, 9), true);
assert.deepEqual(only, []);
console.log('Solution 28: all tests passed');
```

**Approach:** Searching finds the gap's position, or proves there is none and the function can stop with `false`. Closing the gap means each later item moves one step left; going from the gap toward the end means every item is copied into a slot that has just been vacated (copying into `index` from `index + 1` never overwrites an item that is still needed). After the shift the last slot duplicates the one before it, so `pop()` removes it. The order of the remaining items is unchanged.

**Dry run:** `removeSorted([10, 20, 30, 40], 20)`.

| Step | action | array |
|---|---|---|
| search | finds 20 at position 1 | 10, 20, 30, 40 |
| shift, index 1 | `numbers[1] = numbers[2]` | 10, 30, 30, 40 |
| shift, index 2 | `numbers[2] = numbers[3]` | 10, 30, 40, 40 |
| index 3 | `3 < 3` is false, stop | 10, 30, 40, 40 |
| `pop()` | removes the last slot | 10, 30, 40 |

**Time complexity:** O(n) in the worst case, where n is the array length: the search is O(log n), the shifting up to n - 1 copies.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing value returns `false` and the array is untouched. Removing the last item shifts nothing. An empty array returns `false`.

**Additional test:** Removing the only item of `[9]` returns `true` and leaves `[]` (also asserted above).

### Solution 29: Fix the Falsy Zero

```js
const assert = require('node:assert/strict');

function searchPosition(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function describeFind(sortedNumbers, target) {
  const position = searchPosition(sortedNumbers, target);
  if (position !== -1) {
    return 'found at position ' + position;
  }
  return 'not found';
}

assert.equal(describeFind([5, 10, 15], 5), 'found at position 0');
assert.equal(describeFind([5, 10, 15], 15), 'found at position 2');
assert.equal(describeFind([5, 10, 15], 7), 'not found');
assert.equal(describeFind([], 1), 'not found');
assert.equal(describeFind([0], 0), 'found at position 0'); // additional test: value 0 at position 0
console.log('Solution 29: all tests passed');
```

**Approach:** In a condition JavaScript treats `0` as false and every other number, including `-1`, as true. A search result is a position, and position 0 is a valid answer, so truthiness is the wrong test in both directions. The only value that means "not found" is `-1`, so the condition says exactly that: `position !== -1`.

**Dry run (call `describeFind([5, 10, 15], 5)`):**

| Step | value | note |
|---|---|---|
| `searchPosition` | 0 | the first item matches after two passes |
| buggy test `if (position)` | `0` is falsy | wrongly goes to `'not found'` |
| fixed test `position !== -1` | `0 !== -1` is true | returns `'found at position 0'` |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Position 0 is found; the missing value 7 gives `'not found'` (the buggy version printed `'found at position -1'`); an empty list is `'not found'`.

**Additional test:** `describeFind([0], 0)` returns `'found at position 0'`, where both the value and the position are 0 (also asserted above).

### Solution 30: Batch Lookups

```js
const assert = require('node:assert/strict');

function positionOf(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function lookupMany(sortedNumbers, targets) {
  const results = [];
  for (let index = 0; index < targets.length; index += 1) {
    results.push(positionOf(sortedNumbers, targets[index]));
  }
  return results;
}

assert.deepEqual(lookupMany([2, 5, 9, 14, 20], [9, 2, 7, 20, 9]), [2, 0, -1, 4, 2]);
assert.deepEqual(lookupMany([], [1, 2]), [-1, -1]);
assert.deepEqual(lookupMany([2, 5], []), []);
const original = [2, 5, 9];
lookupMany(original, [5]);
assert.deepEqual(original, [2, 5, 9]); // the inputs are not changed
assert.deepEqual(lookupMany([2, 5, 9], [9, 9, 9]), [2, 2, 2]); // additional test: repeated targets
console.log('Solution 30: all tests passed');
```

**Approach:** One search is a small, reusable function, so many questions are many calls. The results are collected in the order of the targets, which keeps the answers lined up with the questions even when targets repeat. The list is searched, never changed, so every query sees the same data.

**Dry run:** `lookupMany([2, 5, 9, 14, 20], [9, 2, 7, 20, 9])`.

| Query | target | probes (positions) | result | results so far |
|---|---|---|---|---|
| 1 | 9 | 2 | 2 | [2] |
| 2 | 2 | 2, 0 | 0 | [2, 0] |
| 3 | 7 | 2, 0, 1 | -1 | [2, 0, -1] |
| 4 | 20 | 2, 3, 4 | 4 | [2, 0, -1, 4] |
| 5 | 9 | 2 | 2 | [2, 0, -1, 4, 2] |

**Time complexity:** O(q log n), where n is the list length and q the number of targets.

**Space complexity:** O(q) for the results; O(1) auxiliary besides them.

**Edge cases:** No targets give `[]`. An empty list gives `-1` for every target.

**Additional test:** `lookupMany([2, 5, 9], [9, 9, 9])` returns `[2, 2, 2]` (also asserted above).

### Solution 31: Find by Full Name

```js
const assert = require('node:assert/strict');

// Returns -1 if the person comes before the wanted name, 0 if equal, 1 if after.
function comparePersonToName(person, lastName, firstName) {
  if (person.lastName !== lastName) {
    return person.lastName < lastName ? -1 : 1;
  }
  if (person.firstName !== firstName) {
    return person.firstName < firstName ? -1 : 1;
  }
  return 0;
}

function findByFullName(people, lastName, firstName) {
  let low = 0;
  let high = people.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const order = comparePersonToName(people[mid], lastName, firstName);
    if (order === 0) {
      return people[mid];
    }
    if (order < 0) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return null;
}

const people = [
  { lastName: 'Adams', firstName: 'Zoe', phone: '555-0101' },
  { lastName: 'Brown', firstName: 'Ana', phone: '555-0102' },
  { lastName: 'Brown', firstName: 'Raj', phone: '555-0103' },
  { lastName: 'Cruz', firstName: 'Eli', phone: '555-0104' },
  { lastName: 'Diaz', firstName: 'Kim', phone: '555-0105' },
];
assert.deepEqual(findByFullName(people, 'Brown', 'Raj'), { lastName: 'Brown', firstName: 'Raj', phone: '555-0103' });
assert.equal(findByFullName(people, 'Brown', 'Sam'), null);
assert.equal(findByFullName(people, 'Cruz', 'Eli'), people[3]);
assert.equal(findByFullName([], 'Brown', 'Raj'), null);
assert.equal(findByFullName(people, 'Brown', 'Ana'), people[1]); // additional test: same last name, earlier first name
assert.equal(findByFullName(people, 'Zhou', 'Li'), null);
console.log('Solution 31: all tests passed');
```

**Approach:** The order of the list is "by last name, then by first name", so one probe must make the same decision: if the last names differ they decide everything, and only when they are equal does the first name decide. The helper turns that rule into a single number (-1, 0, 1) so the loop can stay as short as the numeric one. The rule used for the comparison is exactly the rule that ordered the directory, which is the condition for binary search to be correct.

**Dry run:** `findByFullName(people, 'Brown', 'Sam')`.

| Pass | low | high | mid | person at mid | order | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | Brown Raj | last names equal, `'Raj' < 'Sam'`: -1 | `low = 3` |
| 2 | 3 | 4 | 3 | Cruz Eli | `'Cruz' < 'Brown'` is false: 1 | `high = 2` |
| end | 3 | 2 | | | | empty range, return `null` |

**Time complexity:** O(m log n), where n is the number of people and m the name length (string comparisons); O(log n) for short names.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty directory returns `null`. A last name shared by several people is decided by the first name.

**Additional test:** `findByFullName(people, 'Brown', 'Ana')` returns `people[1]` (also asserted above).

### Solution 32: Search With a Comparator

```js
const assert = require('node:assert/strict');

function searchWithComparator(items, target, compare) {
  let low = 0;
  let high = items.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const order = compare(items[mid], target);
    if (order === 0) {
      return mid;
    }
    if (order < 0) {
      low = mid + 1; // the middle comes before the target in this ordering
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function byLengthThenAlphabet(first, second) {
  if (first.length !== second.length) {
    return first.length - second.length;
  }
  if (first < second) {
    return -1;
  }
  if (first > second) {
    return 1;
  }
  return 0;
}

const words = ['go', 'to', 'sea', 'tea', 'door'];
assert.equal(searchWithComparator([2, 5, 9, 14], 9, (a, b) => a - b), 2);
assert.equal(searchWithComparator([90, 70, 55], 70, (a, b) => b - a), 1);
assert.equal(searchWithComparator(words, 'tea', byLengthThenAlphabet), 3);
assert.equal(searchWithComparator(words, 'zoo', byLengthThenAlphabet), -1);
assert.equal(searchWithComparator([], 5, (a, b) => a - b), -1);
assert.equal(searchWithComparator(words, 'go', byLengthThenAlphabet), 0); // additional test: first item
console.log('Solution 32: all tests passed');
```

**Approach:** A comparator is the one place that knows the ordering. The search only needs its sign: below 0 means the middle comes before the target, so the target is on the right; above 0 means the middle comes after it, so the target is on the left; 0 means they are equal for ordering purposes. This makes one search function work for ascending, descending and multi-rule orders without any change to the loop, and it is the same idea as `sort`'s comparator.

**Dry run:** `searchWithComparator(words, 'tea', byLengthThenAlphabet)`.

| Pass | low | high | mid | words[mid] | compare(words[mid], 'tea') | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | sea | same length, `'sea' < 'tea'`: -1 | `low = 3` |
| 2 | 3 | 4 | 3 | tea | 0 | equal, return 3 |

**Time complexity:** O(c log n), where n is the number of items and c the cost of one comparison; O(log n) when a comparison is constant time.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1`. The comparator must be consistent with the order of the list; otherwise the answer is unreliable (the precondition again).

**Additional test:** `searchWithComparator(words, 'go', byLengthThenAlphabet)` returns 0 (also asserted above).

### Solution 33: Common Items by Binary Search

```js
const assert = require('node:assert/strict');

function positionOf(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

// m = smallSorted.length, n = largeSorted.length: about m * log2(n) probes.
function countCommonItems(smallSorted, largeSorted) {
  let common = 0;
  for (let index = 0; index < smallSorted.length; index += 1) {
    if (positionOf(largeSorted, smallSorted[index]) !== -1) {
      common += 1;
    }
  }
  return common;
}

assert.equal(countCommonItems([3, 8, 20], [1, 3, 5, 8, 13, 20, 21, 34]), 3);
assert.equal(countCommonItems([4, 6], [1, 2, 3]), 0);
assert.equal(countCommonItems([], [1]), 0);
assert.equal(countCommonItems([2, 4, 6], []), 0);
const sixes = [];
for (let value = 6; value <= 600; value += 6) {
  sixes.push(value);
}
const fours = [];
for (let value = 4; value <= 4000; value += 4) {
  fours.push(value);
}
assert.equal(countCommonItems(sixes, fours), 50); // additional test: the common values are the multiples of 12
console.log('Solution 33: all tests passed');
```

**Approach:** Looping over one list and searching the other asks "is this value in there?" once per value. Looping over the **smaller** list keeps the number of searches `m` as small as possible, and each search costs only `log2 n` probes in the large list. Checking every pair would cost `m * n`. (If both lists are about the same size, walking them together with two pointers costs only `m + n`; that technique belongs to a later topic.)

**Dry run:** `countCommonItems([3, 8, 20], [1, 3, 5, 8, 13, 20, 21, 34])`.

| Small item | found in the large list? | common after |
|---|---|---|
| 3 | yes (position 1) | 1 |
| 8 | yes (position 3) | 2 |
| 20 | yes (position 5) | 3 |

**Time complexity:** O(m log n), where m is the length of the small list and n of the large one.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty small list gives 0 without any search. An empty large list makes every search fail.

**Additional test:** The multiples of 6 up to 600 and the multiples of 4 up to 4000 share exactly 50 values, the multiples of 12 up to 600 (also asserted above).

### Solution 34: Pair Sum by Binary Search

```js
const assert = require('node:assert/strict');

function positionBetween(sortedNumbers, target, start, end) {
  let low = start;
  let high = end;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

function hasPairBySearch(sortedNumbers, target) {
  for (let index = 0; index < sortedNumbers.length - 1; index += 1) {
    const partner = target - sortedNumbers[index];
    if (positionBetween(sortedNumbers, partner, index + 1, sortedNumbers.length - 1) !== -1) {
      return true;
    }
  }
  return false;
}

assert.equal(hasPairBySearch([2, 5, 8, 11, 15, 20], 19), true);
assert.equal(hasPairBySearch([2, 5, 8, 11, 15, 20], 4), false);
assert.equal(hasPairBySearch([1, 4, 6], 8), false);
assert.equal(hasPairBySearch([5], 10), false);
assert.equal(hasPairBySearch([], 3), false);
assert.equal(hasPairBySearch([3, 5, 7, 9], 12), true); // additional test: 3 + 9 or 5 + 7
console.log('Solution 34: all tests passed');
```

**Approach:** If one number of the pair is `x`, the other must be exactly `target - x`. For each position the function searches for that partner, but only to the **right** of the current position: the partner cannot be the item itself (that is why 4 + 4 does not count in `[1, 4, 6]`), and a partner to the left would already have been found when that earlier item was processed. The search within given positions is the idea from Problem 26. Doing a binary search per item makes the whole thing `n log n`, an improvement on checking every pair (`n^2`), though the two-pointer walk is faster still (`n`).

**Dry run:** `hasPairBySearch([2, 5, 8, 11, 15, 20], 19)`.

| index | item | partner needed | searched positions | found? |
|---|---|---|---|---|
| 0 | 2 | 17 | 1 to 5 | no |
| 1 | 5 | 14 | 2 to 5 | no |
| 2 | 8 | 11 | 3 to 5 | yes, position 3: return `true` |

**Time complexity:** O(n log n), where n is the list length: up to n searches of O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Lists with fewer than two items return `false` (the loop does not run). A partner equal to the item itself is never accepted.

**Additional test:** `hasPairBySearch([3, 5, 7, 9], 12)` returns `true` (also asserted above).

### Solution 35: Same Search, Exclusive High End

```js
const assert = require('node:assert/strict');

function searchHalfOpen(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length; // one past the last position that is still possible
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid; // the middle may be the answer, so it stays in the range
    }
  }
  if (low < sortedNumbers.length && sortedNumbers[low] === target) {
    return low;
  }
  return -1;
}

function searchInclusive(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.equal(searchHalfOpen(list, 27), 5);
assert.equal(searchHalfOpen(list, 54), 8);
assert.equal(searchHalfOpen(list, 10), -1);
assert.equal(searchHalfOpen([8], 9), -1);
assert.equal(searchHalfOpen([], 3), -1);
for (let target = 0; target <= 60; target += 1) { // additional test: both styles agree on every target
  assert.equal(searchHalfOpen(list, target), searchInclusive(list, target));
}
console.log('Solution 35: all tests passed');
```

**Approach:** The half-open style keeps a different invariant: every item **before** `low` is smaller than the target, and every item **from** `high` on is not smaller. When the middle is smaller, `mid` joins the smaller group (`low = mid + 1`). When it is not smaller, `mid` joins the other group, and since `mid` might itself be the answer it stays inside the range as the new exclusive `high`. This is safe, unlike `high = mid` in the inclusive style, because the loop only runs while `low < high`, so `mid` is always strictly below `high` and the range shrinks. At the end the groups meet at `low`, the one position that could hold the target, so one comparison decides.

**Dry run:** `searchHalfOpen(list, 27)`.

| Pass | low | high | mid | list[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 20 | 20 < 27, so `low = 5` |
| 2 | 5 | 9 | 7 | 44 | not smaller, so `high = 7` |
| 3 | 5 | 7 | 6 | 35 | not smaller, so `high = 6` |
| 4 | 5 | 6 | 5 | 27 | not smaller, so `high = 5` |
| end | 5 | 5 | | | `low === high`; `list[5]` is 27, return 5 |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `low = 0 = high`, so the check `low < length` fails and the result is `-1`. A target bigger than everything ends with `low = length`, which the check rejects. Mixing the two styles (for example `high = length` with `high = mid - 1`) is a classic off-by-one bug.

**Additional test:** For every target from 0 to 60 the half-open and inclusive searches give the same answer (asserted by the loop above).

### Solution 36: Sorted Number List Class

```js
const assert = require('node:assert/strict');

class SortedNumberList {
  constructor() {
    this.items = [];
  }

  // Returns { found, position }: the value's position, or the slot where it would be inserted.
  locate(value) {
    let low = 0;
    let high = this.items.length - 1;
    while (low <= high) {
      const mid = low + Math.floor((high - low) / 2);
      if (this.items[mid] === value) {
        return { found: true, position: mid };
      }
      if (this.items[mid] < value) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return { found: false, position: low };
  }

  add(value) {
    const spot = this.locate(value);
    if (spot.found) {
      return false;
    }
    for (let index = this.items.length - 1; index >= spot.position; index -= 1) {
      this.items[index + 1] = this.items[index];
    }
    this.items[spot.position] = value;
    return true;
  }

  has(value) {
    return this.locate(value).found;
  }

  positionOf(value) {
    const spot = this.locate(value);
    return spot.found ? spot.position : -1;
  }

  size() {
    return this.items.length;
  }

  toArray() {
    return this.items.slice();
  }
}

const list = new SortedNumberList();
assert.equal(list.add(30), true);
assert.equal(list.add(10), true);
assert.equal(list.add(20), true);
assert.equal(list.add(20), false);
assert.deepEqual(list.toArray(), [10, 20, 30]);
assert.equal(list.has(25), false);
assert.equal(list.positionOf(30), 2);
assert.equal(list.positionOf(5), -1);
assert.equal(list.size(), 3);
const copy = list.toArray();
copy.push(99);
assert.equal(list.size(), 3); // toArray returns a copy
const big = new SortedNumberList(); // additional test: 200 scrambled adds, only 101 are different
for (let step = 0; step < 200; step += 1) {
  big.add((step * 37) % 101);
}
assert.equal(big.size(), 101);
const stored = big.toArray();
for (let index = 0; index < stored.length; index += 1) {
  assert.equal(stored[index], index);
}
console.log('Solution 36: all tests passed');
```

**Approach:** One helper, `locate`, does the binary search and reports both outcomes: found at a position, or not found with the slot where the value belongs. Everything else is a thin layer: `has` and `positionOf` read the helper's answer, and `add` uses the slot to insert. Because every insertion keeps the array sorted, the precondition of binary search holds forever, with no sorting step. Shifting runs from the back so nothing is overwritten. `toArray` hands out a copy so outside code cannot break the order.

**Dry run:** the calls `add(30)`, `add(10)`, `add(20)`, `add(20)`.

| Call | locate result | action | items after |
|---|---|---|---|
| `add(30)` | not found, slot 0 | nothing to shift, write at 0 | 30 |
| `add(10)` | probe 30 is too big, not found, slot 0 | shift 30 right, write at 0 | 10, 30 |
| `add(20)` | probe 10 (too small), probe 30 (too big), not found, slot 1 | shift 30 right, write at 1 | 10, 20, 30 |
| `add(20)` | found at position 1 | return `false` | 10, 20, 30 |

**Time complexity:** `has` and `positionOf` are O(log n); `add` is O(n) in the worst case because of shifting (the search itself is O(log n)); n is the number of stored values.

**Space complexity:** O(n) to store the values; O(1) auxiliary per operation (`toArray` allocates an O(n) copy).

**Edge cases:** Adding a duplicate does nothing and returns `false`. Adding to an empty list writes at position 0. Adding a value bigger than everything shifts nothing.

**Additional test:** 200 scrambled adds of values `(step * 37) % 101` store exactly the 101 different values 0 to 100 in order (asserted above).

### Solution 37: Watch the Range Shrink

```js
const assert = require('node:assert/strict');

function rangeSizes(sortedNumbers, target) {
  const sizes = [];
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    sizes.push(high - low + 1);
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return sizes;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return sizes;
}

const seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84];
assert.deepEqual(rangeSizes(seats, 42), [11, 5, 2]);
assert.deepEqual(rangeSizes(seats, 50), [11, 5, 2, 1]);
assert.deepEqual(rangeSizes([9], 9), [1]);
assert.deepEqual(rangeSizes([], 5), []);
for (let target = 0; target <= 90; target += 1) { // additional test: every size is at most half of the one before
  const sizes = rangeSizes(seats, target);
  for (let index = 1; index < sizes.length; index += 1) {
    assert.ok(sizes[index] <= Math.floor(sizes[index - 1] / 2));
  }
}
console.log('Solution 37: all tests passed');
```

**Approach:** The size of the range `low..high` is `high - low + 1`. The loop records it before the probe, so the array describes the state at the start of each pass. After a probe, the middle and one whole side are discarded: the side that is kept holds at most `floor(size / 2)` positions, because the middle is at (or just before) the centre. A whole number that strictly shrinks on every pass, and never goes below 1 while the loop runs, must run out: that is the proof that the loop terminates, and the halving gives the `log2 n` bound on the number of passes.

**Dry run:** target 50 in `seats`.

| Pass | low | high | size recorded | mid | seats[mid] | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 10 | 11 | 5 | 34 | too small, `low = 6` |
| 2 | 6 | 10 | 5 | 8 | 61 | too big, `high = 7` |
| 3 | 6 | 7 | 2 | 6 | 42 | too small, `low = 7` |
| 4 | 7 | 7 | 1 | 7 | 55 | too big, `high = 6` |
| end | 7 | 6 | | | | empty range, return `[11, 5, 2, 1]` |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(log n) for the returned array; O(1) auxiliary besides it.

**Edge cases:** An empty list returns `[]`. A hit on the first probe returns a one-item array holding the list length.

**Additional test:** For every target from 0 to 90, each recorded size is at most half of the previous one (asserted by the loop above).

### Solution 38: Check the Promise on Every Pass

```js
const assert = require('node:assert/strict');

// The slow check: no position outside low..high may hold the target.
function promiseKept(sortedNumbers, target, low, high) {
  for (let index = 0; index < sortedNumbers.length; index += 1) {
    const isOutside = index < low || index > high;
    if (isOutside && sortedNumbers[index] === target) {
      return false;
    }
  }
  return true;
}

function promiseHolds(sortedNumbers, target, nextHigh) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  if (!promiseKept(sortedNumbers, target, low, high)) {
    return false;
  }
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return true;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = nextHigh(mid);
    }
    if (!promiseKept(sortedNumbers, target, low, high)) {
      return false;
    }
  }
  return true;
}

const items = [10, 20, 30, 40, 50, 60, 70];
assert.equal(promiseHolds(items, 30, (mid) => mid - 1), true);
assert.equal(promiseHolds(items, 30, (mid) => mid - 2), false);
assert.equal(promiseHolds(items, 10, (mid) => mid - 2), true);
assert.equal(promiseHolds(items, 35, (mid) => mid - 2), true);
assert.equal(promiseHolds([], 5, (mid) => mid - 1), true);
for (let target = 0; target <= 80; target += 1) { // additional test: the correct rule never breaks the promise
  assert.equal(promiseHolds(items, target, (mid) => mid - 1), true);
}
console.log('Solution 38: all tests passed');
```

**Approach:** Correct binary search is correct because of one sentence: if the target is in the array, it is inside `low..high`. `promiseKept` tests that sentence directly, in the slowest and clearest way, by looking at every position outside the range. Running it at the start and after every change of `low` or `high` turns the invariant into an executable check. A faulty rule such as `mid - 2` throws away a candidate, and the check catches it at the moment it happens, even when later passes would have hidden the damage (like the target 10 above, which was luckily still inside the range).

**Dry run:** `promiseHolds(items, 30, (mid) => mid - 2)`.

| Step | low | high | mid | items[mid] | action | promise kept? |
|---|---|---|---|---|---|---|
| start | 0 | 6 | | | check | yes |
| pass 1 | 0 | 6 | 3 | 40 | too big, `high = nextHigh(3) = 1` | 30 is at position 2, outside 0..1: **no**, return `false` |

**Time complexity:** O(n log n), where n is the list length: each of the O(log n) passes does an O(n) scan.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target that is not in the list can never be outside the range, so the answer is `true`. An empty list is `true`. The rule `nextHigh(mid)` must return a value below `mid`, otherwise the loop might not end.

**Additional test:** For every target from 0 to 80 the correct rule `mid - 1` keeps the promise (asserted by the loop above).

### Solution 39: Which Booking Covers This Time

```js
const assert = require('node:assert/strict');

function findCoveringBooking(bookings, time) {
  let low = 0;
  let high = bookings.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const booking = bookings[mid];
    if (time < booking.start) {
      high = mid - 1;
    } else if (time >= booking.end) {
      low = mid + 1;
    } else {
      return booking;
    }
  }
  return null;
}

const bookings = [
  { start: 9, end: 10, guest: 'Ana' },
  { start: 10, end: 12, guest: 'Ben' },
  { start: 14, end: 15, guest: 'Cy' },
  { start: 16, end: 18, guest: 'Dee' },
];
assert.equal(findCoveringBooking(bookings, 11), bookings[1]);
assert.equal(findCoveringBooking(bookings, 10), bookings[1]);
assert.equal(findCoveringBooking(bookings, 12), null);
assert.equal(findCoveringBooking(bookings, 13), null);
assert.equal(findCoveringBooking(bookings, 17), bookings[3]);
assert.equal(findCoveringBooking([], 9), null);
assert.equal(findCoveringBooking(bookings, 8), null); // additional test: before the first booking
assert.equal(findCoveringBooking(bookings, 18), null); // the end of the last booking does not count
console.log('Solution 39: all tests passed');
```

**Approach:** The bookings are sorted and do not overlap, so the question "which booking covers this time?" splits the list cleanly: every booking before the middle one ends before the middle one starts, and every booking after it starts after it ends. So a time before the middle booking's start can only be covered by an earlier booking, and a time at or after its end can only be covered by a later one. Otherwise the time is inside the middle booking and the search is done. The two inequalities replace the single "equal" test, and `start <= time < end` is respected exactly: start counts, end does not.

**Dry run:** time 13.

| Pass | low | high | mid | booking | decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | Ben 10 to 12 | `13 >= 12`, so `low = 2` |
| 2 | 2 | 3 | 2 | Cy 14 to 15 | `13 < 14`, so `high = 1` |
| end | 2 | 1 | | | empty range, return `null` |

**Time complexity:** O(log n), where n is the number of bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A time equal to an end falls into the gap or the next booking. A time before the first start or at the last end returns `null`. An empty list returns `null`.

**Additional test:** Time 8 and time 18 both return `null` (also asserted above).

### Solution 40: Lower or Upper Middle

```js
const assert = require('node:assert/strict');

function countProbes(sortedNumbers, target, useUpperMiddle) {
  let probes = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const half = Math.floor((high - low) / 2);
    const mid = useUpperMiddle ? high - half : low + half;
    probes += 1;
    if (sortedNumbers[mid] === target) {
      return probes;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return probes;
}

function middleChoiceReport(sortedNumbers) {
  const report = { lowerTotal: 0, upperTotal: 0, lowerFaster: 0, upperFaster: 0 };
  for (let index = 0; index < sortedNumbers.length; index += 1) {
    const lower = countProbes(sortedNumbers, sortedNumbers[index], false);
    const upper = countProbes(sortedNumbers, sortedNumbers[index], true);
    report.lowerTotal += lower;
    report.upperTotal += upper;
    if (lower < upper) {
      report.lowerFaster += 1;
    }
    if (upper < lower) {
      report.upperFaster += 1;
    }
  }
  return report;
}

assert.deepEqual(middleChoiceReport([10, 20, 30, 40]), { lowerTotal: 8, upperTotal: 8, lowerFaster: 2, upperFaster: 2 });
assert.deepEqual(middleChoiceReport([10, 20]), { lowerTotal: 3, upperTotal: 3, lowerFaster: 1, upperFaster: 1 });
assert.deepEqual(
  middleChoiceReport([10, 20, 30, 40, 50, 60, 70]),
  { lowerTotal: 17, upperTotal: 17, lowerFaster: 0, upperFaster: 0 },
);
assert.deepEqual(middleChoiceReport([]), { lowerTotal: 0, upperTotal: 0, lowerFaster: 0, upperFaster: 0 });
for (let size = 0; size <= 60; size += 1) { // additional test: the totals are equal for every size
  const numbers = [];
  for (let value = 0; value < size; value += 1) {
    numbers.push(value);
  }
  const result = middleChoiceReport(numbers);
  assert.equal(result.lowerTotal, result.upperTotal);
  assert.equal(result.lowerFaster, result.upperFaster);
}
console.log('Solution 40: all tests passed');
```

**Approach:** One counting function takes a flag for which middle to use; the upper middle is `high - half`, the lower is `low + half` (Problem 02). Both choices obey the same invariant and still step past `mid`, so both are correct. Counting every item under both choices shows the surprising symmetry: reading the list backwards turns the upper-middle search into the lower-middle search, so the totals are always equal, and for every item that one choice favours there is a mirror item that the other choice favours. The choice of middle is therefore a matter of taste, as long as the updates match it.

**Dry run:** `middleChoiceReport([10, 20, 30, 40])`.

| Item | probes with the lower middle | probes with the upper middle | faster |
|---|---|---|---|
| 10 | 2 | 3 | lower |
| 20 | 1 | 2 | lower |
| 30 | 2 | 1 | upper |
| 40 | 3 | 2 | upper |
| totals | 8 | 8 | lowerFaster 2, upperFaster 2 |

**Time complexity:** O(n log n), where n is the list length: two searches per item.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives all zeros. Lists whose size is `2^k - 1` (3, 7, 15, ...) have a single middle at every step, so the two choices are identical.

**Additional test:** For every size from 0 to 60 the two totals are equal and the two "faster" counts are equal (asserted above).

### Solution 41: Search an Endless Sorted Feed

```js
const assert = require('node:assert/strict');

function findInFeed(readAt, target) {
  if (readAt(0) === target) {
    return 0;
  }
  let low = 0;
  let high = 1;
  while (readAt(high) < target) {
    low = high; // everything up to high is too small, so the target is further on
    high = high * 2;
  }
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = readAt(mid);
    if (value === target) {
      return mid;
    }
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const data = [3, 8, 15, 21, 27, 34, 42];
const feed = (position) => (position < data.length ? data[position] : Infinity);
assert.equal(findInFeed(feed, 27), 4);
assert.equal(findInFeed(feed, 3), 0);
assert.equal(findInFeed(feed, 20), -1);
assert.equal(findInFeed(feed, 100), -1);
assert.equal(findInFeed(() => Infinity, 5), -1);

const bigData = [];
for (let index = 0; index < 1000000; index += 1) {
  bigData.push(index * 2);
}
let reads = 0;
const countingFeed = (position) => {
  reads += 1;
  return position < bigData.length ? bigData[position] : Infinity;
};
assert.equal(findInFeed(countingFeed, 1400000), 700000); // additional test: a million items, few reads
assert.ok(reads <= 45);
console.log('Solution 41: all tests passed');
```

**Approach:** Binary search needs a range that is known to contain the target, and an endless feed has no `length - 1`. Doubling finds one: the positions 1, 2, 4, 8, ... are read until a value that is not smaller than the target appears (past the end `Infinity` always qualifies). At that moment `readAt(low)` was smaller and `readAt(high)` is not, so the target, if present, lies in `low..high`, and that range has at most `high / 2 + 1` positions. Binary search then takes about as many probes as the doubling took. Total reads: about `2 * log2(position)`, instead of `position` reads for a scan.

**Dry run:** `findInFeed(feed, 27)` with data `[3, 8, 15, 21, 27, 34, 42]`.

| Step | low | high | read | decision |
|---|---|---|---|---|
| check position 0 | | | 3 | not 27 |
| doubling 1 | 0 | 1 | `readAt(1)` = 8 | 8 < 27, so `low = 1`, `high = 2` |
| doubling 2 | 1 | 2 | `readAt(2)` = 15 | 15 < 27, so `low = 2`, `high = 4` |
| doubling 3 | 2 | 4 | `readAt(4)` = 27 | not smaller, stop doubling |
| search | 2 | 4 | `readAt(3)` = 21 | 21 < 27, so `low = 4` |
| search | 4 | 4 | `readAt(4)` = 27 | equal, return 4 |

**Time complexity:** O(log p) reads, where p is the position of the target (or of the end of the data when the target is missing).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target at position 0 is handled first. A target smaller than every value ends with an empty search range. An empty feed (`Infinity` everywhere) returns `-1`. The target must be finite, otherwise `Infinity` would look like a match.

**Additional test:** In a feed of one million items, finding the value at position 700,000 takes at most 45 reads (asserted above).

### Solution 42: Could This Be a Search Trace

```js
const assert = require('node:assert/strict');

function isPossibleTrace(length, probes) {
  if (length === 0) {
    return probes.length === 0;
  }
  if (probes.length === 0) {
    return false;
  }
  let low = 0;
  let high = length - 1;
  for (let step = 0; step < probes.length; step += 1) {
    if (low > high) {
      return false; // the search had already run out of candidates
    }
    const mid = low + Math.floor((high - low) / 2);
    if (probes[step] !== mid) {
      return false;
    }
    if (step + 1 < probes.length) {
      const next = probes[step + 1];
      if (next < mid) {
        high = mid - 1;
      } else if (next > mid) {
        low = mid + 1;
      } else {
        return false; // a probe cannot repeat
      }
    }
  }
  return true;
}

assert.equal(isPossibleTrace(9, [4, 6]), true);
assert.equal(isPossibleTrace(9, [4, 1, 2, 3]), true);
assert.equal(isPossibleTrace(9, [4, 2]), false);
assert.equal(isPossibleTrace(4, [1, 3]), false);
assert.equal(isPossibleTrace(4, [1, 2]), true);
assert.equal(isPossibleTrace(0, []), true);
assert.equal(isPossibleTrace(3, []), false);
assert.equal(isPossibleTrace(3, [1, 0, 2]), false); // additional test: probing after the range is empty
assert.equal(isPossibleTrace(5, [2, 3, 3]), false);
console.log('Solution 42: all tests passed');
```

**Approach:** The search is deterministic, so a log is possible exactly when replaying it never contradicts the algorithm. The first probe must be the middle of the whole range. The direction taken after a probe is not recorded, but the **next** probe reveals it: a smaller position means the search went left (`high = mid - 1`), a larger one means it went right (`low = mid + 1`), and the next probe must then be the middle of that new range. A probe that equals the previous one, or a probe after the range became empty, cannot occur. After the last probe nothing more is needed: the search can always end there, either by finding the target or by running out of candidates.

**Dry run:** `isPossibleTrace(9, [4, 1, 2, 3])`.

| Step | low | high | mid | probe | next probe | action |
|---|---|---|---|---|---|---|
| 0 | 0 | 8 | 4 | 4 | 1 | matches; 1 < 4, so `high = 3` |
| 1 | 0 | 3 | 1 | 1 | 2 | matches; 2 > 1, so `low = 2` |
| 2 | 2 | 3 | 2 | 2 | 3 | matches; 3 > 2, so `low = 3` |
| 3 | 3 | 3 | 3 | 3 | none | matches; log is finished, return `true` |

**Time complexity:** O(k), where k is the number of probes in the log (at most 100 here; a valid log has at most `log2 n + 1` entries).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A zero-length list is consistent only with an empty log. A non-empty list with an empty log is impossible. A single-item list accepts only `[0]`.

**Additional test:** `isPossibleTrace(3, [1, 0, 2])` is `false`: after probing 1 then 0 the range holds only position 0, so a probe at 2 cannot follow; and `[2, 3, 3]` for 5 items repeats a probe (also asserted above).

### Solution 43: Find the Magic Index

```js
const assert = require('node:assert/strict');

function findMagicIndex(sortedNumbers) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const difference = sortedNumbers[mid] - mid;
    if (difference === 0) {
      return mid;
    }
    if (difference < 0) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

assert.equal(findMagicIndex([-10, -3, 2, 5, 9]), 2);
assert.equal(findMagicIndex([-5, -1, 1, 3, 10]), 3);
assert.equal(findMagicIndex([0, 3, 8]), 0);
assert.equal(findMagicIndex([1, 2, 5, 8]), -1);
assert.equal(findMagicIndex([]), -1);
assert.equal(findMagicIndex([-3, -1, 1, 4]), -1); // additional test: differences -3, -2, -1, 1 skip over 0
console.log('Solution 43: all tests passed');
```

**Approach:** The question "is there a position where the value equals the position?" is the question "is there a position where `value - position` equals 0?". For different whole numbers in ascending order, each value is at least one bigger than the one before it, while the position grows by exactly one, so `value - position` never decreases as you move right. A sequence that never decreases can be searched for 0 with binary search. A negative difference at the middle means every difference to its left is negative or smaller, so the magic position can only be on the right. A positive difference means every difference to its right is positive or bigger, so it can only be on the left. The search compares the derived value, not the stored one.

**Dry run:** `findMagicIndex([-5, -1, 1, 3, 10])`.

| Pass | low | high | mid | value | difference | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 1 | 1 - 2 = -1 | negative, so `low = 3` |
| 2 | 3 | 4 | 3 | 3 | 3 - 3 = 0 | zero, return 3 |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Whole-number differences can jump over 0 (`[-3, -1, 1, 4]` has differences -3, -2, -1, 1), which gives `-1`. An empty list gives `-1`. The trick needs **different** whole numbers: with repeated values the differences could decrease and the search would be unreliable.

**Additional test:** `findMagicIndex([-3, -1, 1, 4])` returns `-1` (also asserted above).

### Solution 44: Search Across Two Pages

```js
const assert = require('node:assert/strict');

function findAcrossPages(firstPage, secondPage, target) {
  const total = firstPage.length + secondPage.length;
  function valueAt(position) {
    if (position < firstPage.length) {
      return firstPage[position];
    }
    return secondPage[position - firstPage.length];
  }

  let low = 0;
  let high = total - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = valueAt(mid);
    if (value === target) {
      return mid;
    }
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const first = [2, 5, 9];
const second = [14, 20, 27, 35];
assert.equal(findAcrossPages(first, second, 20), 4);
assert.equal(findAcrossPages(first, second, 9), 2);
assert.equal(findAcrossPages(first, second, 35), 6);
assert.equal(findAcrossPages(first, second, 10), -1);
assert.equal(findAcrossPages([], [4, 6], 6), 1);
assert.equal(findAcrossPages([1, 2], [], 2), 1);
assert.equal(findAcrossPages([], [], 1), -1);
assert.equal(findAcrossPages(first, second, 2), 0); // additional test: the very first number
assert.deepEqual(first, [2, 5, 9]); // the pages are not changed
console.log('Solution 44: all tests passed');
```

**Approach:** Binary search needs only two abilities: knowing how many positions there are, and reading the value at any position. Joining the pages would copy every number, which costs O(n) and defeats the purpose. Instead `valueAt(position)` maps a combined position to the right page: positions below `firstPage.length` are on the first page, and the rest are on the second page at `position - firstPage.length`. The loop is the usual one over `0..total - 1`, reading through `valueAt`.

**Dry run:** target 20 with `first = [2, 5, 9]` and `second = [14, 20, 27, 35]` (7 positions).

| Pass | low | high | mid | valueAt(mid) | decision |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | `second[0]` = 14 | 14 < 20, so `low = 4` |
| 2 | 4 | 6 | 5 | `second[2]` = 27 | 27 > 20, so `high = 4` |
| 3 | 4 | 4 | 4 | `second[1]` = 20 | equal, return 4 |

**Time complexity:** O(log n), where n is the combined length.

**Space complexity:** O(1) auxiliary: no combined array is built.

**Edge cases:** An empty first page makes every position map to the second page. An empty second page keeps every position on the first page. Both empty give `-1`.

**Additional test:** `findAcrossPages(first, second, 2)` returns 0, and the input pages are unchanged (also asserted above).

### Solution 45: Search a Sorted List With Blank Slots

```js
const assert = require('node:assert/strict');

function findInSparseList(sparseWords, word) {
  let low = 0;
  let high = sparseWords.length - 1;
  while (low <= high) {
    let mid = low + Math.floor((high - low) / 2);
    if (sparseWords[mid] === '') {
      let left = mid - 1;
      let right = mid + 1;
      let found = false;
      while (!found && (left >= low || right <= high)) {
        if (right <= high && sparseWords[right] !== '') {
          mid = right;
          found = true;
        } else if (left >= low && sparseWords[left] !== '') {
          mid = left;
          found = true;
        } else {
          left -= 1;
          right += 1;
        }
      }
      if (!found) {
        return -1; // every slot in low..high is blank
      }
    }
    if (sparseWords[mid] === word) {
      return mid;
    }
    if (sparseWords[mid] < word) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const archive = ['apple', '', '', 'dog', '', 'fig', '', 'ice'];
assert.equal(findInSparseList(archive, 'fig'), 5);
assert.equal(findInSparseList(archive, 'ice'), 7);
assert.equal(findInSparseList(archive, 'cat'), -1);
assert.equal(findInSparseList(['', 'b', ''], 'b'), 1);
assert.equal(findInSparseList(['', '', ''], 'a'), -1);
assert.equal(findInSparseList([], 'a'), -1);
assert.equal(findInSparseList(archive, 'apple'), 0); // additional test: the first word, behind no blanks
assert.equal(findInSparseList(archive, 'zebra'), -1);
console.log('Solution 45: all tests passed');
```

**Approach:** A blank slot carries no information, so the probe is moved to the nearest filled slot **inside** the current range (looking right first, then left, one step further each time). That filled slot is then treated exactly like a middle: equal returns it, smaller discards everything up to it, bigger discards everything from it. The range always shrinks because the substitute probe lies in `low..high` and is excluded by `mid + 1` or `mid - 1`. If the outward search leaves the range without finding a word, the whole range is blank and the word cannot be there.

**Dry run:** `findInSparseList(archive, 'cat')`.

| Pass | low | high | first mid | action | probe used | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | `'dog'` is filled | 3 | `'dog' > 'cat'`, so `high = 2` |
| 2 | 0 | 2 | 1 | blank; right (2) is blank, left (0) is `'apple'` | 0 | `'apple' < 'cat'`, so `low = 1` |
| 3 | 1 | 2 | 1 | blank; right (2) blank; left (0) is outside; both sides outside next | none | return `-1` |

**Time complexity:** O(log n) when blanks are rare. In the worst case, when long runs of blanks must be scanned, a pass costs O(n), so the whole search is O(n): the blanks weaken the guarantee, which is the honest cost of this variation. Here n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An all-blank list returns `-1`. An empty list returns `-1`. The outward search never leaves `low..high`, so earlier-discarded words are never revisited.

**Additional test:** `findInSparseList(archive, 'apple')` returns 0 and `'zebra'` returns `-1` (also asserted above).

### Solution 46: Average Probes for a Hit

```js
const assert = require('node:assert/strict');

function countProbes(sortedNumbers, target) {
  let probes = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    probes += 1;
    if (sortedNumbers[mid] === target) {
      return probes;
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return probes;
}

function averageProbesForHits(size) {
  const numbers = [];
  for (let value = 0; value < size; value += 1) {
    numbers.push(value);
  }
  let total = 0;
  for (let target = 0; target < size; target += 1) {
    total += countProbes(numbers, target);
  }
  const average = size === 0 ? 0 : Math.round((total / size) * 100) / 100;
  return { total, average };
}

assert.deepEqual(averageProbesForHits(0), { total: 0, average: 0 });
assert.deepEqual(averageProbesForHits(1), { total: 1, average: 1 });
assert.deepEqual(averageProbesForHits(3), { total: 5, average: 1.67 });
assert.deepEqual(averageProbesForHits(7), { total: 17, average: 2.43 });
assert.deepEqual(averageProbesForHits(8), { total: 21, average: 2.63 });
assert.equal(averageProbesForHits(1023).total, 9 * 1024 + 1); // additional test: a full tree of 10 levels
assert.equal(averageProbesForHits(1023).average, 9.01);
console.log('Solution 46: all tests passed');
```

**Approach:** Searching for every value of `0..size - 1` once visits every possible successful search, so the total is exactly the sum of the probes over all hits, and dividing by `size` gives the average over equally likely targets. For a full list of `2^k - 1` items, one item needs 1 probe, two need 2, four need 3, and so on, so the total is `1 * 1 + 2 * 2 + 4 * 3 + ... + 2^(k-1) * k = (k - 1) * 2^k + 1`. For 1,023 items that is 9,217 probes, an average of about 9.01, while a scan averages 512 looks for the same list. Half of all the items sit on the deepest level, which is why the average is so close to the worst case.

**Dry run:** `averageProbesForHits(3)` (the list `[0, 1, 2]`).

| Target | probes | total so far |
|---|---|---|
| 0 | position 1 (too big), position 0 (found): 2 | 2 |
| 1 | position 1 (found): 1 | 3 |
| 2 | position 1 (too small), position 2 (found): 2 | 5 |

The average is `5 / 3 = 1.666...`, rounded to 1.67.

**Time complexity:** O(n log n), where n is `size`: n searches of O(log n) each.

**Space complexity:** O(n) for the list that the function builds; O(1) auxiliary otherwise.

**Edge cases:** Size 0 returns `{ total: 0, average: 0 }` without dividing by zero. Size 1 needs 1 probe.

**Additional test:** For 1,023 items the total is 9,217 and the average 9.01 (also asserted above).

### Solution 47: Find a Release by Version Number

```js
const assert = require('node:assert/strict');

// Returns a negative number, 0 or a positive number, comparing the parts as numbers.
function compareVersions(first, second) {
  const firstParts = first.split('.');
  const secondParts = second.split('.');
  for (let index = 0; index < firstParts.length; index += 1) {
    const difference = Number(firstParts[index]) - Number(secondParts[index]);
    if (difference !== 0) {
      return difference;
    }
  }
  return 0;
}

function findRelease(releases, version) {
  let low = 0;
  let high = releases.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const order = compareVersions(releases[mid], version);
    if (order === 0) {
      return mid;
    }
    if (order < 0) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const releases = ['1.0.0', '1.2.0', '1.9.3', '1.10.0', '2.0.1'];
assert.equal(findRelease(releases, '1.10.0'), 3);
assert.equal(findRelease(releases, '1.9.3'), 2);
assert.equal(findRelease(releases, '1.3.0'), -1);
assert.equal(findRelease(releases, '2.0.1'), 4);
assert.equal(findRelease([], '1.0.0'), -1);
assert.equal(findRelease(releases, '1.0.0'), 0); // additional test: the first release
assert.equal('1.9.3' < '1.10.0', false); // plain string order would get this one wrong
console.log('Solution 47: all tests passed');
```

**Approach:** Binary search needs "before, equal or after" in the order the list actually uses, and that order is by numbers inside the string. `compareVersions` splits both strings on the dots, converts each part with `Number`, and returns the difference of the first parts that differ (or 0 if all are equal). Its sign says which version comes first, and the loop is the same as the comparator search of Problem 32. Using `'1.9.3' < '1.10.0'` instead would compare the characters `'9'` and `'1'` and answer wrongly.

**Dry run:** `findRelease(releases, '1.10.0')`.

| Pass | low | high | mid | release | compareVersions(release, '1.10.0') | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 1.9.3 | parts: 1-1 = 0, then 9-10 = -1: negative | `low = 3` |
| 2 | 3 | 4 | 3 | 1.10.0 | all parts equal: 0 | return 3 |

**Time complexity:** O(log n) probes, each comparison costing O(p) for p parts (three here), so O(log n) overall; n is the number of releases.

**Space complexity:** O(1) auxiliary: the small arrays from `split` have a fixed size of three.

**Edge cases:** An empty list returns `-1`. A missing version between two releases (`'1.3.0'`) returns `-1`. All versions are assumed to have exactly three parts.

**Additional test:** `findRelease(releases, '1.0.0')` returns 0, and the last line confirms that plain string comparison would order `'1.9.3'` and `'1.10.0'` wrongly (also asserted above).

### Solution 48: Reuse the Range for Sorted Queries

```js
const assert = require('node:assert/strict');

function lookupSortedQueries(sortedNumbers, sortedQueries) {
  const positions = [];
  let probes = 0;
  let start = 0;
  for (let queryIndex = 0; queryIndex < sortedQueries.length; queryIndex += 1) {
    const query = sortedQueries[queryIndex];
    let low = start;
    let high = sortedNumbers.length - 1;
    let foundAt = -1;
    while (low <= high && foundAt === -1) {
      const mid = low + Math.floor((high - low) / 2);
      probes += 1;
      if (sortedNumbers[mid] === query) {
        foundAt = mid;
      } else if (sortedNumbers[mid] < query) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    positions.push(foundAt);
    start = foundAt === -1 ? low : foundAt + 1;
  }
  return { positions, probes };
}

const list = [2, 5, 9, 14, 20, 27, 35, 44, 54];
assert.deepEqual(lookupSortedQueries(list, [5, 14, 30, 54]), { positions: [1, 3, -1, 8], probes: 9 });
assert.deepEqual(lookupSortedQueries([2, 5], [5, 9, 12]), { positions: [1, -1, -1], probes: 2 });
assert.deepEqual(lookupSortedQueries([], [1]), { positions: [-1], probes: 0 });
assert.deepEqual(lookupSortedQueries(list, []), { positions: [], probes: 0 });
assert.deepEqual(lookupSortedQueries(list, [1, 3]), { positions: [-1, -1], probes: 6 }); // additional test: misses before the start
console.log('Solution 48: all tests passed');
```

**Approach:** The queries are ascending, so after answering one, every later query is bigger. After a hit at position `p` all positions up to `p` are too small for the next query, so the next search starts at `p + 1`. After a miss, the final `low` is the insertion position: everything before it is smaller than the missed query and therefore smaller than all later queries, so the next search can start at `low`. Each search shrinks its starting range, so the searches get shorter and sometimes need no probes at all. Only `low` is carried from search to search, which is the same invariant as before, applied across searches.

**Dry run:** `lookupSortedQueries(list, [5, 14, 30, 54])`.

| Query | start | probes this search | result | next start |
|---|---|---|---|---|
| 5 | 0 | positions 4, 1: 2 | 1 | 2 |
| 14 | 2 | positions 5, 3: 2 | 3 | 4 |
| 30 | 4 | positions 6, 4, 5: 3 | -1 (final `low` is 6) | 6 |
| 54 | 6 | positions 7, 8: 2 | 8 | 9 |

The total is `2 + 2 + 3 + 2 = 9` probes (independent searches would take 13).

**Time complexity:** O(q log n) in the worst case, where q is the number of queries and n the list length; in practice less, because each search covers a shorter range.

**Space complexity:** O(q) for the positions; O(1) auxiliary otherwise.

**Edge cases:** No queries give an empty result and 0 probes. An empty list gives `-1` with no probes. Once `start` passes the end, the remaining queries cost nothing.

**Additional test:** Queries `[1, 3]` against the nine-item list both miss, with 3 probes each (6 in total; the second search still starts at position 0, the final `low` of the first), asserted above.

### Solution 49: A Search You Can Step Through

```js
const assert = require('node:assert/strict');

class SearchStepper {
  constructor(sortedNumbers, target) {
    this.sortedNumbers = sortedNumbers;
    this.target = target;
    this.low = 0;
    this.high = sortedNumbers.length - 1;
    this.probes = 0;
    this.position = -1;
    this.status = sortedNumbers.length === 0 ? 'missing' : 'searching';
  }

  step() {
    if (this.status !== 'searching') {
      return this.status;
    }
    const mid = this.low + Math.floor((this.high - this.low) / 2);
    this.probes += 1;
    if (this.sortedNumbers[mid] === this.target) {
      this.position = mid;
      this.status = 'found';
    } else if (this.sortedNumbers[mid] < this.target) {
      this.low = mid + 1;
    } else {
      this.high = mid - 1;
    }
    if (this.status === 'searching' && this.low > this.high) {
      this.status = 'missing';
    }
    return this.status;
  }

  runToEnd() {
    while (this.status === 'searching') {
      this.step();
    }
    return this.position;
  }
}

const stepper = new SearchStepper([2, 5, 9, 14, 20], 14);
assert.equal(stepper.step(), 'searching');
assert.equal(stepper.low, 3);
assert.equal(stepper.high, 4);
assert.equal(stepper.step(), 'found');
assert.equal(stepper.position, 3);
assert.equal(stepper.probes, 2);
assert.equal(stepper.step(), 'found');
assert.equal(stepper.probes, 2);

const missing = new SearchStepper([2, 5, 9], 6);
assert.equal(missing.runToEnd(), -1);
assert.equal(missing.status, 'missing');
assert.equal(missing.probes, 2);
assert.equal(new SearchStepper([], 1).status, 'missing');
assert.equal(new SearchStepper([], 1).step(), 'missing');
const found = new SearchStepper([1, 3, 5, 7, 9, 11], 11); // additional test
assert.equal(found.runToEnd(), 5);
assert.equal(found.probes, 3);
console.log('Solution 49: all tests passed');
```

**Approach:** A loop keeps its state in local variables, which vanish between calls. A paused search must keep the same state somewhere that survives, so the object stores `low`, `high`, `probes`, `position` and `status` as properties. `step()` is then one pass of the loop, with its decision written once, and it returns the status so a caller can see whether to continue. The status makes calling `step()` after the end harmless. `runToEnd()` is just the original loop, rebuilt from `step()`.

**Dry run:** the stepper for `[2, 5, 9, 14, 20]` and 14.

| Call | low | high | mid | value | probes | status afterwards |
|---|---|---|---|---|---|---|
| constructor | 0 | 4 | | | 0 | searching |
| `step()` 1 | 3 | 4 | 2 | 9 (too small) | 1 | searching |
| `step()` 2 | 3 | 4 | 3 | 14 (equal) | 2 | found, position 3 |
| `step()` 3 | 3 | 4 | | | 2 | found (no change) |

**Time complexity:** each `step()` is O(1); `runToEnd()` is O(log n), where n is the list length.

**Space complexity:** O(1) extra per stepper: a few numbers and a reference to the list, which is not copied.

**Edge cases:** An empty list is `'missing'` from the start. A search that ends exactly when the range empties sets `'missing'` in the same step. Stepping a finished search changes nothing.

**Additional test:** Searching for 11 in `[1, 3, 5, 7, 9, 11]` takes 3 probes and returns 5 (also asserted above).

### Solution 50: Sorted Contact Book

```js
const assert = require('node:assert/strict');

class ContactBook {
  constructor() {
    this.entries = [];
  }

  // Returns { found, position }: where the name is, or where it would be inserted.
  locate(name) {
    let low = 0;
    let high = this.entries.length - 1;
    while (low <= high) {
      const mid = low + Math.floor((high - low) / 2);
      const midName = this.entries[mid].name;
      if (midName === name) {
        return { found: true, position: mid };
      }
      if (midName < name) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return { found: false, position: low };
  }

  save(name, phone) {
    const spot = this.locate(name);
    if (spot.found) {
      this.entries[spot.position].phone = phone;
      return 'updated';
    }
    for (let index = this.entries.length - 1; index >= spot.position; index -= 1) {
      this.entries[index + 1] = this.entries[index];
    }
    this.entries[spot.position] = { name, phone };
    return 'added';
  }

  lookup(name) {
    const spot = this.locate(name);
    return spot.found ? this.entries[spot.position].phone : null;
  }

  remove(name) {
    const spot = this.locate(name);
    if (!spot.found) {
      return false;
    }
    for (let index = spot.position; index < this.entries.length - 1; index += 1) {
      this.entries[index] = this.entries[index + 1];
    }
    this.entries.pop();
    return true;
  }

  count() {
    return this.entries.length;
  }

  names() {
    const result = [];
    for (let index = 0; index < this.entries.length; index += 1) {
      result.push(this.entries[index].name);
    }
    return result;
  }
}

const book = new ContactBook();
assert.equal(book.save('Mira', '555-0102'), 'added');
assert.equal(book.save('Asha', '555-0101'), 'added');
assert.equal(book.save('Zed', '555-0109'), 'added');
assert.equal(book.save('Mira', '555-0199'), 'updated');
assert.equal(book.lookup('Mira'), '555-0199');
assert.equal(book.lookup('Bob'), null);
assert.deepEqual(book.names(), ['Asha', 'Mira', 'Zed']);
assert.equal(book.remove('Asha'), true);
assert.equal(book.remove('Asha'), false);
assert.equal(book.count(), 2);
assert.deepEqual(book.names(), ['Mira', 'Zed']);
assert.equal(book.save('Bea', '555-0150'), 'added'); // additional test: insert between two existing names
assert.deepEqual(book.names(), ['Bea', 'Mira', 'Zed']);
assert.equal(book.remove('Zed'), true); // removing the last contact shifts nothing
assert.deepEqual(book.names(), ['Bea', 'Mira']);
console.log('Solution 50: all tests passed');
```

**Approach:** Every operation starts with the same question, "where is this name, or where would it go?", so `locate` answers it once with binary search over the names. `save` uses the answer to update an existing entry or to insert a new one: items from the slot onward shift one step right, starting from the back, and the new entry is written into the slot. `remove` shifts the later entries one step left over the gap and drops the last slot with `pop()`. Because every change keeps the entries ordered by name, the precondition of binary search is true for the next call. `names()` builds a new array so callers cannot disturb the order.

**Dry run:** the first three saves and the update.

| Call | locate | action | names after |
|---|---|---|---|
| `save('Mira', ...)` | not found, slot 0 | write at 0 | Mira |
| `save('Asha', ...)` | probe Mira (too big), not found, slot 0 | shift Mira right, write at 0 | Asha, Mira |
| `save('Zed', ...)` | probes Asha (too small) then Mira (too small), slot 2 | nothing to shift, write at 2 | Asha, Mira, Zed |
| `save('Mira', ...)` | found at position 1 | replace the phone, return `'updated'` | Asha, Mira, Zed |

**Time complexity:** `lookup` is O(log n) name comparisons; `save` and `remove` are O(n) in the worst case because of shifting (the search part is O(log n)); `count` is O(1); `names` is O(n); n is the number of contacts.

**Space complexity:** O(n) to store the contacts; O(1) auxiliary per operation (`names` allocates an O(n) result).

**Edge cases:** Saving an existing name never grows the list. Removing the only contact leaves an empty book. A name before everyone goes to slot 0; a name after everyone is appended.

**Additional test:** After `'Asha'` was removed, saving `'Bea'` puts it before `'Mira'`, and removing the last contact, `'Zed'`, shifts nothing (asserted above).
