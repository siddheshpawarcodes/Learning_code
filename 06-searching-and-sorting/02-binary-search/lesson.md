# Binary Search

> **Phase 6 · Topic 2 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Linear Search](../../06-searching-and-sorting/01-linear-search/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Open a paper phone book to find "Patel". You do not start on page 1. You open near the middle, see names starting with "L", know that "P" comes later, and discard the whole first half with one glance. A second glance discards half of what is left. A few glances later you are on the right page, even in a book of a thousand pages.

Programs use the same trick wherever data is kept in order:

- **Word lists.** A spell checker finds a word among 200,000 sorted words with about 18 looks.
- **Tables of records.** Finding a customer by account number in a table sorted by that number. Database indexes are a many-branched cousin of this idea.
- **Hunting a bug.** Version-control tools can find which of 1,000 saved versions broke a feature by testing about 10 of them, always testing the middle of what remains.
- **Keeping a list sorted.** Before inserting a price you must know where it belongs, even when it is not in the list yet.

In data structures and algorithms (DSA), binary search is the first algorithm that costs **O(log n)**: a million items need at most 20 looks, a billion at most 30. The "look in the middle, discard half" idea returns in binary search trees, merge sort, the next topic (boundary variations) and Phase 7's "binary search on the answer". It is also short and famous for being slightly wrong when written carelessly, so it is excellent practice in boundaries and off-by-one thinking.

## B. Prerequisites

- Scanning for a value and returning a position or `-1`: [Linear Search](../../06-searching-and-sorting/01-linear-search/lesson.md).
- Array indexes and `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- `while` loops and `return` inside a loop: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Functions with parameters and return values: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Records such as `{ id: 7, name: 'Asha' }`: [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Comparing strings with `<`: [Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).
- Recursion with a base case: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- `log2 n` as "how many times `n` can be halved": [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).
- Empty, one-item and not-found cases: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

## C. Explanation from zero

### C.1 The guessing game

A friend thinks of a whole number from 1 to 100 and answers "higher" or "lower" to each guess. A careless player guesses 1, 2, 3, ... and may need 100 guesses. A clever player guesses **50**: if the answer is "higher", the numbers 1 to 50 are gone in one question. Each answer removes about half of the remaining numbers, so seven guesses always suffice. Binary search is this game played on an array, where "higher or lower" is a comparison.

### C.2 The same game on an array

Take numbers written from smallest to largest and search for **42**.

```text
index:  0   1   2   3   4   5   6   7   8   9   10
value:  3   8  15  21  27  34  42  55  61  70   84
        ^                   ^                    ^
       low                 mid                  high
```

1. `low` and `high` mark the first and last positions that could still hold the target. Everything from `low` to `high`, both included, is the **search range**. At the start it is the whole array.
2. `mid` is a position about halfway between them. Here it is 5, and the value there is 34.
3. Compare the middle value with the target:
   - **Equal:** found, return `mid`.
   - **Smaller than the target** (34 < 42): the target is to the right. Positions `low` to `mid` are all too small, so move `low` to `mid + 1`.
   - **Bigger:** the target is to the left. Move `high` to `mid - 1`.
4. Repeat. When `low` passes `high`, the range is empty and the target is not there.

### C.3 Why the data must be sorted

"34 is smaller than 42, so everything left of 34 is smaller than 42 too" is only true when the numbers are in order. That sentence lets us discard half the array without looking at it. In unsorted data the discarded half could hide the target, and the search would answer "not found" with **no error message at all**. This silent wrong answer is the most important thing to remember.

- **Sorted ascending** means each item is smaller than or equal to the next. (Descending order works too with the comparison flipped; the problems practise it.)
- **The same rule must order the data and compare the target.** Numbers ordered *as text* (`'10'` before `'9'`) are not ordered as numbers.

Checking that an array is sorted needs a full scan, as costly as a linear search, so binary search relies on a **precondition**: the caller promises the data is already sorted.

### C.4 Words we will use

- **Search range:** positions `low` to `high`, both included.
- **Probe:** one look at `items[mid]`. We count steps in probes.
- **Invariant:** a sentence true before the loop and after every pass. If you can state it, you can explain why the algorithm is correct.
- **Termination:** the loop must end, because some quantity shrinks every pass.
- **Not-found result:** `-1`. Positions are never negative, so it cannot be mistaken for one.
- **Insertion position:** where a missing target would go to keep the array sorted.

### C.5 The invariant and why the loop ends

> **If the target is in the array, its position is between `low` and `high`.**

At the start this is true (the range is the whole array). Suppose it is true before a pass and `items[mid]` is smaller than the target. Sortedness says everything at or before `mid` is smaller too, so none of it is the target, and `low = mid + 1` keeps the statement true. The mirror argument works for `high`. When the loop ends with `low > high`, the range is empty, so a target "inside" it is impossible: the target is absent, and `-1` is correct.

The loop ends because both moves, `low = mid + 1` and `high = mid - 1`, skip `mid` itself, so every pass removes at least one candidate (in fact it keeps at most half), and a count that shrinks every pass must reach zero. Writing `low = mid` or `high = mid` keeps `mid` inside the range and can repeat forever: the famous infinite-loop bug (Mistake 3).

### C.6 When the target is missing: the insertion position

A second invariant also holds:

> **Everything left of `low` is smaller than the target. Everything right of `high` is bigger.**

When the loop stops, `low` is one step past `high`, so the two groups meet: all items before `low` are smaller, all items from `low` on are bigger. So `low` is the insertion position. Searching for 50 in the row above ends with `low = 7`: 42 (position 6) is smaller and 55 (position 7) is bigger. The same loop answers "is it there?" and "where would it go?". This lesson uses it for arrays without repeated values; "the first position where it fits" among repeated values is the next topic.

### C.7 Counting steps: why log2 n

Each probe leaves at most half of the candidates. The number of times `n` can be halved (rounding down) before nothing is left is `floor(log2 n) + 1`.

| Items `n` | 1 | 3 | 7 | 8 | 1,000 | 1,000,000 | 1,000,000,000 |
|---|---|---|---|---|---|---|---|
| Most probes | 1 | 2 | 3 | 4 | 10 | 20 | 30 |

Doubling the array adds **one** probe. A linear scan of a million items may need a million looks.

### C.8 Duplicates, and when to use binary search

With repeated values the plain loop returns **one** matching position, not necessarily the first or last. First, last and count belong to the next topic. Assume distinct values unless a problem says otherwise.

Binary search needs data that is **sorted**, a structure where you can **jump to any position in one step** (an array can, a linked list cannot), and either many searches or data that is sorted anyway. Sorting first costs about `n log n`, so for one search on unsorted data a linear scan (`n`) is cheaper. If the list also changes constantly, keeping an array sorted costs up to `n` shifts per insertion.

## D. Syntax and rules

There is no new JavaScript: a loop, a few variables and one formula.

### Template 1: iterative, inclusive range

```js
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
```

Piece by piece:

- `let high = sortedNumbers.length - 1;` is the **last** position, because indexes start at 0. An empty array gives `-1`.
- `while (low <= high)` means "at least one candidate remains". With `low === high` one candidate is left and still unexamined, so the test is `<=`, not `<`.
- `low + Math.floor((high - low) / 2)`: `high - low` is the distance between the ends, half of it is the offset to the middle, and `Math.floor` rounds a half down. The result is always a whole number between `low` and `high`.
- `low = mid + 1;` and `high = mid - 1;` skip `mid`, which was just examined. This guarantees progress.
- `return -1;` is reached only when the range is empty.

**Why not `(low + high) / 2`?** When `low + high` is odd the result has a fraction (`1.5`), and `items[1.5]` is `undefined`. Also, in languages with 32-bit integers the sum can wrap around to a negative number for huge arrays, and a well-known bug in widely used library code came from exactly that. JavaScript numbers are 64-bit, so array positions never overflow, but [Primitive Data Types](../../01-javascript-fundamentals/02-primitive-data-types/lesson.md) showed the same danger for huge numbers, so we use the form that never adds two big values.

### Template 2: recursive

```js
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
```

The **base case** is the empty range. Write `return` before each recursive call (Mistake 8), and pass `low` and `high` instead of cutting the array with `slice`: slicing copies items, turns `O(log n)` into `O(n)` work, and changes the positions you would report. The depth is at most `floor(log2 n) + 1`, so the call stack stays small even for a million items.

### Template 3: records and strings

Only the **comparison** changes. Take the key out first, then compare keys:

```text
const midKey = records[mid].code
midKey equals the target key       -> found
midKey smaller than the target key -> low = mid + 1
otherwise                          -> high = mid - 1
```

For strings, `<` compares letter by letter by stored code. `'apple' < 'banana'` is `true`, but every capital letter sorts before every lowercase one (`'Zebra' < 'apple'` is `true`), so a list is sorted for this comparison only if it was ordered by the same rule.

### Template 4: the insertion position

Return `low` instead of `-1`, and report separately whether the target was found. The lesson's `locate` function returns `{ found, position }`.

### Rules, with reasons

1. **Check the precondition first:** sorted ascending, by the rule you compare with.
2. **Keep the inclusive style as a set:** `high = length - 1`, `low <= high`, `mid + 1`, `mid - 1`. Changing one line alone is how off-by-one bugs appear.
3. **Test results with `!== -1`**, never `if (index)`: position 0 is falsy.
4. **A search only reads.** Never change the caller's array.
5. **Cost** with `n` items: at most `floor(log2 n) + 1` probes, so `O(log n)` time; `O(1)` auxiliary (extra) space iteratively, `O(log n)` stack space recursively.

## E. Code examples

### Example 1: Find a seat number, and watch every probe

**The problem in words.** Seat numbers are listed in increasing order. Return the position of a seat, or `-1`, and print what each pass looks at.

**The plan.**

```text
low = 0, high = last position
while low <= high:
    mid = middle of low..high
    equal -> return mid
    smaller -> low = mid + 1
    bigger -> high = mid - 1
return -1
```

**The code and its verified output.**

```js
function binarySearch(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;

  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = sortedNumbers[mid];
    console.log(`low=${low} high=${high} mid=${mid} value=${value}`);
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

const seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84];
console.log('result:', binarySearch(seats, 42));
console.log('result:', binarySearch(seats, 50));
console.log('result:', binarySearch([], 5));
```

```output
low=0 high=10 mid=5 value=34
low=6 high=10 mid=8 value=61
low=6 high=7 mid=6 value=42
result: 6
low=0 high=10 mid=5 value=34
low=6 high=10 mid=8 value=61
low=6 high=7 mid=6 value=42
low=7 high=7 mid=7 value=55
result: -1
result: -1
```

**Line by line.**

1. `let low = 0; let high = ... - 1;` starts the range as the whole array.
2. `while (low <= high)` continues while a candidate remains.
3. `const mid = ...` and `const value = sortedNumbers[mid];` pick the middle and read it once.
4. The `console.log` line shows each probe. It is only for learning.
5. `return mid;` on equality stops the function with the answer.
6. `low = mid + 1;` discards `low` to `mid`; `high = mid - 1;` discards `mid` to `high`.
7. `return -1;` runs when the range is empty.
8. Seat 42 took 3 probes among 11 items. Seat 50 took 4 and returned `-1`. The empty array never enters the loop.

### Example 2: The recursive version

**The problem in words.** The same search, written so that each call handles a smaller range. We compare it with a plain scan on many targets.

**The plan.** `searchBetween` returns `-1` for an empty range, returns `mid` on equality, and otherwise returns the answer of the call for the right or the left part.

**The code and its verified output.**

```js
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

function binarySearchRecursive(sortedNumbers, target) {
  return searchBetween(sortedNumbers, target, 0, sortedNumbers.length - 1);
}

const seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84];
let disagreements = 0;
for (let target = 0; target <= 90; target += 1) {
  let scanResult = -1;
  for (let index = 0; index < seats.length; index += 1) {
    if (seats[index] === target) {
      scanResult = index;
    }
  }
  if (binarySearchRecursive(seats, target) !== scanResult) {
    disagreements += 1;
  }
}
console.log('position of 42:', binarySearchRecursive(seats, 42));
console.log('position of 43:', binarySearchRecursive(seats, 43));
console.log('disagreements with a scan:', disagreements);
```

```output
position of 42: 6
position of 43: -1
disagreements with a scan: 0
```

**Line by line.**

1. `if (low > high) { return -1; }` is the base case.
2. `return searchBetween(..., mid + 1, high);` searches the right part and hands its answer back. The left call mirrors it.
3. `binarySearchRecursive` is a wrapper so callers need not supply `low` and `high`.
4. The `for` loops compare the recursive answer with a slow but clearly correct scan for every target from 0 to 90. Zero disagreements is good evidence.

### Example 3: Not found, and the insertion position

**The problem in words.** Report whether the target exists and a position: its own, or the one where it would be inserted. Then insert a value and keep the array sorted.

**The plan.** Same loop. Return `{ found: true, position: mid }` on a hit and `{ found: false, position: low }` when the range empties. To insert, copy the items into a new array and place the value when its position is reached.

**The code and its verified output.**

```js
function locate(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return { found: true, position: mid };
    }
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return { found: false, position: low };
}

function insertSorted(sortedNumbers, value) {
  const spot = locate(sortedNumbers, value).position;
  const result = [];
  for (let index = 0; index < sortedNumbers.length; index += 1) {
    if (index === spot) {
      result.push(value);
    }
    result.push(sortedNumbers[index]);
  }
  if (spot === sortedNumbers.length) {
    result.push(value);
  }
  return result;
}

const seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84];
console.log(locate(seats, 42));
console.log(locate(seats, 50));
console.log(locate(seats, 1));
console.log(locate(seats, 99));
console.log(insertSorted([10, 20, 40], 30).join(' '));
console.log(insertSorted([10, 20, 40], 50).join(' '));
```

```output
{ found: true, position: 6 }
{ found: false, position: 7 }
{ found: false, position: 0 }
{ found: false, position: 11 }
10 20 30 40
10 20 40 50
```

**Line by line.**

1. The loop is unchanged. Only the two return lines differ.
2. After the loop `low` is the insertion position: 7 for 50, 0 for 1 (smaller than everything), 11 for 99 (bigger than everything: `length`, one past the last item).
3. `insertSorted` copies the items and inserts `value` just before the item at `spot`. The final `if` covers `spot === length`, an index the loop never reaches.

### Example 4: Sorted records by a key

**The problem in words.** A catalog is sorted by item `code`. Find the record with a given code, or return `null`. Then the same loop on sorted words.

**The plan.** Read the key with `records[mid].code` and compare keys. For words, compare the strings directly.

**The code and its verified output.**

```js
function findRecordByCode(records, code) {
  let low = 0;
  let high = records.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const midCode = records[mid].code;
    if (midCode === code) {
      return records[mid];
    }
    if (midCode < code) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return null;
}

function findWord(sortedWords, word) {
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
  return -1;
}

const catalog = [
  { code: 101, name: 'pencil' },
  { code: 145, name: 'ruler' },
  { code: 230, name: 'stapler' },
  { code: 318, name: 'tape' },
  { code: 402, name: 'marker' },
];
console.log(findRecordByCode(catalog, 318));
console.log(findRecordByCode(catalog, 231));

const words = ['apple', 'banana', 'cherry', 'grape', 'mango', 'peach'];
console.log(findWord(words, 'grape'), findWord(words, 'kiwi'));
```

```output
{ code: 318, name: 'tape' }
null
3 -1
```

**Line by line.**

1. `const midCode = records[mid].code;` takes the key out. Comparing whole records would compare objects, not codes (Mistake 7).
2. A hit returns the whole record. A miss returns `null`, because `-1` would be confusing in a function that normally returns an object.
3. `findWord` is the same loop on strings: `'cherry' < 'grape'` is `true` because `c` comes before `g`.

### Example 5: Counting the work

**The problem in words.** Check the claim "a million items need at most 20 probes" by counting, and compute the worst case for several sizes by halving.

**The code and its verified output.**

```js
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

function maxProbesFor(size) {
  let probes = 0;
  let remaining = size;
  while (remaining > 0) {
    probes += 1;
    remaining = Math.floor(remaining / 2);
  }
  return probes;
}

const million = [];
for (let value = 0; value < 1000000; value += 1) {
  million.push(value * 3);
}
console.log('last item:', countProbes(million, 2999997));
console.log('missing item:', countProbes(million, 7));
console.log('middle item:', countProbes(million, 1500000));
for (const size of [1, 8, 1000, 1000000]) {
  console.log(`n = ${size}: at most ${maxProbesFor(size)} probes`);
}
```

```output
last item: 20
missing item: 20
middle item: 19
n = 1: at most 1 probes
n = 8: at most 4 probes
n = 1000: at most 10 probes
n = 1000000: at most 20 probes
```

**Line by line.**

1. `probes += 1;` counts one probe per pass. `countProbes` returns the count for hits and for misses.
2. `maxProbesFor` halves `remaining` (rounding down) and counts the halvings: `floor(log2 n) + 1`.
3. The `for` loop builds `0, 3, 6, ..., 2999997`: one million items. A linear scan could need a million looks.
4. All three results are near the limit of 20. A missing value uses the full count because the range must shrink to nothing; a hit can finish earlier (1,500,000 needed 19).

## F. Manual dry runs

### Dry run 1: A successful search

`binarySearch(seats, 42)` with `seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84]`.

| Pass | low | high | mid | seats[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 34 | 34 < 42, so `low = 6` |
| 2 | 6 | 10 | 8 | 61 | 61 > 42, so `high = 7` |
| 3 | 6 | 7 | 6 | 42 | equal, return 6 |

The range sizes are 11, 5, 2: each pass at least halves the candidates.

### Dry run 2: A search that fails

`binarySearch(seats, 50)`.

| Pass | low | high | mid | seats[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 34 | 34 < 50, so `low = 6` |
| 2 | 6 | 10 | 8 | 61 | 61 > 50, so `high = 7` |
| 3 | 6 | 7 | 6 | 42 | 42 < 50, so `low = 7` |
| 4 | 7 | 7 | 7 | 55 | 55 > 50, so `high = 6` |
| end | 7 | 6 | | | `low > high`: empty, return -1 |

At the end `low = 7`: position 6 holds 42 (smaller) and position 7 holds 55 (bigger), so 50 belongs at position 7.

### Dry run 3: Why `low = mid` never ends

Buggy code uses `low = mid`. Search for 20 in `[10, 20]`.

| Pass | low | high | mid | items[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 10 | 10 < 20, so `low = mid`, which is 0 again |
| 2 | 0 | 1 | 0 | 10 | exactly the same situation |
| 3 | 0 | 1 | 0 | 10 | and again, forever |

The middle of 0 and 1 rounds down to 0 and `low = mid` writes 0 back, so every pass repeats.

## G. Common mistakes

### Mistake 1: Searching data that is not sorted

**What you will see.** `-1` for a value that is in the array, with no error.

```js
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

console.log(binarySearch([40, 10, 30, 20, 50], 20));
```

```output
-1
```

**Why it happens.** The 20 is at position 3, but the first probe sees 30, "too big", and discards the right side, including the 20.

**How to fix it.** Sort by the right rule first, or use a linear search.

### Mistake 2: `low < high` instead of `low <= high`

**What you will see.** The last remaining candidate is never examined.

```js
function findOffByOne(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low < high) {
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

console.log(findOffByOne([10, 20, 30, 40, 50], 50));
console.log(findOffByOne([7], 7));
```

```output
-1
-1
```

**Why it happens.** `low === high` means one unexamined candidate is left, but the loop stops first. In the one-item array both indexes are 0 and the body never runs.

**How to fix it.** Use `while (low <= high)`.

### Mistake 3: `low = mid` or `high = mid`

**What you will see.** A program that never finishes. The version below has a pass counter so it fails loudly instead.

```js
function findStuck(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  let passes = 0;
  while (low <= high) {
    passes += 1;
    if (passes > 20) {
      return 'stuck after 20 passes (low=' + low + ', high=' + high + ')';
    }
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      return mid;
    }
    if (sortedNumbers[mid] < target) {
      low = mid; // BUG: should be mid + 1
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

console.log(findStuck([10, 20], 20));
console.log(findStuck([10, 20, 30], 20));
```

```output
stuck after 20 passes (low=0, high=1)
1
```

**Why it happens.** `mid` was rejected, so it must leave the range. With two items, `mid` rounds down to `low` and `low = mid` changes nothing (Dry run 3). The second call works only because `mid` lands directly on 20, so this bug survives small tests.

**How to fix it.** Always move past `mid`.

### Mistake 4: Forgetting `Math.floor`

**What you will see.** `undefined` values and a missed target.

```js
function findFractional(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = (low + high) / 2;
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

console.log([10, 20, 30, 40][1.5]);
console.log(findFractional([10, 20, 30, 40], 30));
console.log(findFractional([10, 20, 30, 40, 50], 30));
```

```output
undefined
-1
2
```

**Why it happens.** For four items the first middle is `(0 + 3) / 2 = 1.5`, and an array has no position 1.5. Both `undefined === 30` and `undefined < 30` are `false`, so the code takes the "too big" branch and walks off the left end. Five items work only because `(0 + 4) / 2` is whole.

**How to fix it.** Round down: `low + Math.floor((high - low) / 2)`.

### Mistake 5: Testing the result with `if (index)`

**What you will see.** "not found" for the first item of the array.

```js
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

const index = binarySearch([5, 10, 15], 5);
if (index) {
  console.log('found');
} else {
  console.log('not found');
}
```

```output
not found
```

**Why it happens.** The search returned `0`, which is falsy. (And the not-found value `-1` is truthy, so the test is wrong in both directions.)

**How to fix it.** Compare with the not-found value: `if (index !== -1)`.

### Mistake 6: Sorted by one rule, searched by another

**What you will see.** `-1` for a value that is there, in a list that looks sorted.

```js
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

// Ordered as TEXT: '1' < '10' < '100' < '2' < '20'. As numbers this is not ordered.
console.log(binarySearch([1, 10, 100, 2, 20], 20));
```

```output
-1
```

**Why it happens.** The list follows dictionary order of digits, but the search compares numbers: 100 is bigger than 20, so it goes left and misses the 20.

**How to fix it.** Compare with the same rule that ordered the data.

### Mistake 7: Comparing the whole record with the key

**What you will see.** `null` for a record that exists.

```js
function findRecordWrong(records, code) {
  let low = 0;
  let high = records.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (records[mid] === code) {
      return records[mid];
    }
    if (records[mid] < code) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return null;
}

const catalog = [{ code: 101 }, { code: 145 }, { code: 230 }, { code: 318 }, { code: 402 }];
console.log(findRecordWrong(catalog, 230));
```

```output
null
```

**Why it happens.** `records[mid]` is an object. An object is never `===` a number, and `object < number` is `false` (the object becomes `NaN`), so every pass goes left.

**How to fix it.** Read the key first: `const midCode = records[mid].code;`.

### Mistake 8: Forgetting `return` before a recursive call

**What you will see.** `undefined` instead of a position.

```js
function searchNoReturn(sortedNumbers, target, low, high) {
  if (low > high) {
    return -1;
  }
  const mid = low + Math.floor((high - low) / 2);
  if (sortedNumbers[mid] === target) {
    return mid;
  }
  if (sortedNumbers[mid] < target) {
    searchNoReturn(sortedNumbers, target, mid + 1, high);
  } else {
    searchNoReturn(sortedNumbers, target, low, mid - 1);
  }
}

console.log(searchNoReturn([1, 3, 5, 7, 9], 9, 0, 4));
console.log(searchNoReturn([1, 3, 5, 7, 9], 5, 0, 4));
```

```output
undefined
2
```

**Why it happens.** The inner call finds 9 and returns 4, but the outer call discards that answer. The second call works because the first middle is already the answer.

**How to fix it.** Write `return searchNoReturn(...)` in both branches.

## H. Guided exercises

### Guided exercise 1: Predict the probes

For `numbers = [5, 12, 19, 26, 33, 40, 47]`, write the `(low, high, mid)` of every probe when searching for 47, then for 20. What does each search return, and what is the insertion position for 20?

<details><summary>Check your answer</summary>

Target 47: `(0, 6, 3)` sees 26, too small, `low = 4`. `(4, 6, 5)` sees 40, too small, `low = 6`. `(6, 6, 6)` sees 47: found, return 6.

Target 20: `(0, 6, 3)` sees 26, too big, `high = 2`. `(0, 2, 1)` sees 12, too small, `low = 2`. `(2, 2, 2)` sees 19, too small, `low = 3`. Now `low = 3 > high = 2`, so the result is `-1`, and the insertion position is 3: 19 is smaller than 20 and 26 is bigger.

</details>

### Guided exercise 2: Fill in the decision

Fill in the three blanks so that the loop finds `target` in a list sorted ascending.

```text
while (low <= high) {
  const mid = low + Math.floor((high - low) / 2);
  if (___) {
    return mid;
  }
  if (numbers[mid] < target) {
    ___;
  } else {
    ___;
  }
}
return -1;
```

<details><summary>Check your answer</summary>

`numbers[mid] === target`; then `low = mid + 1` (the middle is too small, keep the right part); then `high = mid - 1` (keep the left part). Using `low = mid` or `high = mid` risks an infinite loop, because `mid` was already examined.

</details>

### Guided exercise 3: How many looks?

How many probes does binary search need at most for 1,000, for 1,000,000 and for 1,000,000,000 items? What happens when the list doubles?

<details><summary>Check your answer</summary>

`floor(log2 n) + 1`: 10, 20 and 30. Doubling the list adds one probe at most, because the first probe leaves the old size. A linear scan would need 1,000, 1,000,000 and 1,000,000,000 looks.

</details>

### Guided exercise 4: Can binary search be used here?

Yes or no, with a reason: (a) names in alphabetical order; (b) daily temperatures in the order recorded; (c) `[1, 3, 3, 7]`; (d) prices from dearest to cheapest; (e) a linked list of sorted numbers.

<details><summary>Check your answer</summary>

(a) Yes, if the comparison uses the same rule as the ordering. (b) No: the order is by date, not by temperature. (c) Yes, it is sorted, but the search may return either 3. (d) Yes, with the comparison flipped. (e) Not usefully: a linked list cannot jump to the middle in one step, so the speed advantage disappears.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems, from small decisions and trace drills through bug fixing, records and strings, step counting and invariants, to interview-style applications, with solutions, dry runs and complexity notes.

Suggested pacing:

1. Do problems 1 to 10 now, tracing each on paper with a `low / high / mid` table before running code.
2. Re-read section G, then do 11 to 20. Several ask you to fix the bugs described there.
3. Do 21 to 30, then 31 to 40 after a break, naming the invariant before you code.
4. Treat 41 to 50 as interview practice.
5. Always test the empty array, one item, the first item, the last item, a missing small value and a missing big value.

## J. Mastery checklist

- [ ] I can write iterative binary search from memory, with `low <= high`, a floored middle and `mid + 1` / `mid - 1`.
- [ ] I can write the recursive version with a base case and `return` before each recursive call.
- [ ] I can explain why the data must be sorted and show a wrong answer on unsorted data.
- [ ] I can state the invariant (the target, if present, is within `low..high`) and use it to explain why `-1` is correct.
- [ ] I can explain why `low = mid` can loop forever, using a two-item array.
- [ ] I can compute the insertion position from the final `low` and use it to insert into a sorted array.
- [ ] I can search sorted records by a key and sorted strings, comparing with the same rule that ordered them.
- [ ] I can state that the most probes are `floor(log2 n) + 1` and confirm it by counting.
- [ ] I can give the time and space complexity of the iterative and recursive versions.
- [ ] I can say when linear search is the better choice.

## K. Revision

### Recap

Binary search finds a value in a **sorted** array by repeatedly probing the middle of a search range and discarding the half that cannot hold the target. The invariant "if the target exists, it is inside `low..high`" makes the answer correct and the shrinking range makes the loop end. A miss ends with `low` at the insertion position. With `n` items it needs at most `floor(log2 n) + 1` probes: 20 for a million.

### Rules to remember

- The data must be sorted by the same rule the search compares with.
- Inclusive range: `high = length - 1`, `while (low <= high)`, `low = mid + 1`, `high = mid - 1`.
- Middle: `low + Math.floor((high - low) / 2)`.
- Test results with `!== -1`, never `if (index)`.
- After a miss, `low` is the insertion position (distinct values).
- Records and strings change only the comparison: compare the key.
- Recursive version: base case `low > high`, `return` each call, pass indexes, never slice.
- `O(log n)` time; `O(1)` auxiliary space iteratively, `O(log n)` stack recursively.

### Self-test

1. Why does binary search need sorted data?

<details><summary>Answer</summary>

"The middle is too small, so everything left of it is too small" is only true in sorted data. That sentence lets the search discard half the range unseen. In unsorted data the discarded half may hold the target and the answer is silently wrong.

</details>

2. In an array with 100 items, what are `low`, `high` and `mid` on the first pass?

<details><summary>Answer</summary>

`low = 0`, `high = 99`, `mid = 0 + Math.floor((99 - 0) / 2) = 49`.

</details>

3. What goes wrong with `low = mid` instead of `low = mid + 1`?

<details><summary>Answer</summary>

`mid` stays inside the range after being examined. With two items `mid` rounds down to `low`, so nothing changes and the loop repeats forever.

</details>

4. A search for 50 in `[10, 20, 30, 40, 60, 70]` fails. What is `low` at the end?

<details><summary>Answer</summary>

4. Items before position 4 (10 to 40) are smaller than 50 and items from position 4 on (60, 70) are bigger, so 50 would be inserted at position 4.

</details>

5. How many probes at most for 1,000,000 sorted items, and what is the time complexity?

<details><summary>Answer</summary>

At most 20 (`floor(log2 1,000,000) + 1`). The time is O(log n), where n is the number of items.

</details>

**Previous:** [Linear Search](../01-linear-search/lesson.md) · **Next:** [Binary Search Variations and Boundary Handling](../03-binary-search-variations/lesson.md)
