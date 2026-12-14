# Counting Sort and Other Non-Comparison Sorts

> **Phase 6 · Topic 7 of 8 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Quicksort and Partitioning](../06-quicksort/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every sort so far works by **comparing**: "does this item belong before that one?". Merge sort and quicksort do it very well, but a sort that only compares cannot, in the worst case, use fewer than about `n log n` comparisons. This topic shows the loophole: when the keys are whole numbers from a small range, or have a fixed length, you can sort **without comparing any two items**, in time that grows in step with `n`.

Where this shows up:

- **Small key ranges are everywhere.** Exam marks from 0 to 100, ages, star ratings, the hour of the day, the letters of a word. A million marks sort in about a million steps instead of about twenty million comparisons.
- **Radix sort** sorts big whole numbers, ID numbers, dates and fixed-length words digit by digit, as the punched-card sorting machines of the 1900s did.
- **Bucket sort** spreads decimals over ranges and finishes each small range by hand: the "split by range, then finish locally" thought that many later algorithms use.
- **The tally table comes back.** [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md) used a table to *answer questions* about counts. Here the table **produces a sorted array**, and then an order by how often things occur.

As everywhere in this phase, **no solution calls the built-in sorting method.**

## B. Prerequisites

You should already be comfortable with:

- Quicksort and merge sort, and why they cost `O(n log n)`: [Quicksort and Partitioning](../06-quicksort/lesson.md) and [Merge Sort](../05-merge-sort/lesson.md).
- Stability and insertion sort: [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md).
- Frequency tables: [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md).
- Arrays, nested loops and `new Array(size).fill(0)`: [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Character codes (`charCodeAt`, `String.fromCharCode`): [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Taking a digit with `Math.floor(n / 10) % 10`: [Number and Digit Manipulation](../../02-logic-building/03-digit-manipulation/lesson.md).
- Reading `O(n)` and `O(n log n)`: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).

## C. Explanation from zero

### C.1 The comparison barrier

Suppose a friend secretly picks one of the possible orders of your `n` items, and you may ask only yes/no questions. Every comparison is one such question. `n` different items have `n!` possible orders (read "n factorial": `n × (n-1) × ... × 1`); ten items have 3,628,800. One yes/no answer can at best halve the list of still-possible orders, so you need at least `log2(3,628,800)`, about 21.8, so **22 questions**; for 1,000 items at least 8,530. In general a sort that only compares needs about `n log2 n` comparisons in the worst case, and merge sort already reaches that.

The proof counts **comparisons**, so an algorithm that never compares two items is not bound by it. The price is knowledge about the data: it works on **keys** (the part we sort by) that can be turned into small whole numbers.

### C.2 Sorting by tally

A teacher collects quiz marks out of 10 on sticky notes. She sets out 11 trays labelled 0 to 10, drops each note in the tray with its mark, and collects the trays from 0 up to 10. Nobody compared two notes, yet the pile is sorted. If the notes carry nothing but the mark, a **counter** per tray is enough. That is **counting sort**:

```text
1. Make one counter for every possible key, all starting at 0.
2. Tally: for each item, add 1 to the counter of its key.
3. Rebuild: walk the counters from the smallest key to the largest and write
   each key as many times as its counter says.
```

From here on, `n` is the number of items; the **range** is every whole number from the smallest key `low` to the biggest key `high`; and `k = high - low + 1` is the number of counters (the **range size**, both ends counted).

### C.3 Negatives and ranges that do not start at zero

An array has no slot `-3`, and sorting years would waste a counter for every number below 1990. The cure is an **offset**: the counter for `value` lives in slot `value - low`, and the rebuild writes `slot + low`. Sorting the years 1990 to 2025 needs 36 counters, not 2,026. **Memory depends on the range size, not on how big the numbers are.**

### C.4 The cost, and when it wins

Finding `low` and `high` takes `n` steps, the tally `n` steps, and the rebuild visits `k` counters and writes `n` values. The time is **O(n + k)**. The counters are **O(k)** auxiliary memory (extra memory beyond the input), and the output array adds `O(n)`.

| Situation | n | k | n + k | about n log2 n |
|---|---|---|---|---|
| marks 0 to 100 | 1,000,000 | 101 | 1,000,101 | 19,931,569 |
| numbers 0 to 1,000 | 1,000 | 1,001 | 2,001 | 9,966 |
| numbers 0 to 1,000,000 | 1,000 | 1,000,001 | 1,001,001 | 9,966 |
| numbers up to 10,000,000,000 | 20 | 10,000,000,000 | about 10 billion | 86 |

Counting sort wins when `k` is small compared with `n log n`, and is excellent when `k` is about `n` or less. It loses when `k` is far bigger than `n`. It also needs **whole-number** keys: `2.5` has no slot. Letters (through character codes) and labels such as `'A'` to `'F'` (through a lookup) can be turned into whole numbers first. Real speed also depends on memory and caches, so treat these counts as a guide.

### C.5 Records, prefix sums and stability

The rebuild writes plain numbers. If the items are **records**, such as `{ name: 'Ana', grade: 3 }`, the counter has forgotten which student was which, so we must place each *item*. The tool is a **prefix sum** (a running total). After the tally, `counts[key]` is how many items have that key. Replace each counter by itself plus everything before it:

```text
counts[key] = counts[key] + counts[key - 1]      (for key = 1, 2, ..., last)
```

Now `counts[key]` is how many items have a key **less than or equal to** `key`: the slot just *after* the last place that key's items will occupy. Picture a cinema with seats reserved in blocks by ticket class: the prefix sums say where each block ends. Then walk the input from **right to left**, taking one from the item's counter and writing the item into that slot:

```text
for index = last down to 0:
    key = keyOf(items[index])
    counts[key] = counts[key] - 1
    output[counts[key]] = items[index]
```

The last item with key `k` takes the last seat of `k`'s block, the one before it the seat before, so equal keys keep their original order: the sort is **stable**. Records need this, and radix sort cannot work without it. The cost is still O(n + k).

### C.6 Radix sort

Nine-digit numbers have up to a billion values, far too many counters, but each *digit* has only 10. **Radix sort** sorts by one digit at a time with a stable counting pass (`k = 10`); the "radix" is the number base. Going from the **least significant** (rightmost) digit up to the most significant gives **LSD radix sort**.

Why that order works: card sorters sorted by the ones digit, then the tens, then the hundreds. Each pass is stable, so cards with the same hundreds digit are still in tens-and-ones order from the earlier passes. The **invariant** (a fact that stays true) is: *after the pass for place `p`, the list is sorted by the number formed by the digits at place `p` and below.* After the last pass that number is the whole number.

```text
digit = Math.floor(number / place) % 10       (place = 1, 10, 100, ...)
passes = the number of digits of the biggest number
```

With `d` digits and base `b`, the time is **O(d × (n + b))** and the auxiliary space `O(n + b)`. A bigger base means fewer passes: 32-bit numbers need up to 10 passes in base 10 but 4 in base 256. Radix sort also sorts **fixed-length strings**: each position is a "digit" with 26 values, starting from the **last** position. With many digits and a small `n`, `d × n` can exceed `n log n`, so a comparison sort wins. Negative numbers need an offset or a split into negatives and non-negatives.

### C.7 Bucket sort

Counting sort needs a counter per whole number. For decimals such as `0.78`, or a range too wide for counters but spread evenly, use **bucket sort**: divide the range into `m` equal slices, the **buckets**.

```text
1. Scatter: put each item in the bucket (a small list) of its slice.
2. Finish: sort each bucket (it is short, so insertion sort is fine), then join the buckets in order.
```

For values in `[0, 1)` the bucket of `value` is `Math.floor(value * m)`. Everything in bucket 3 is smaller than everything in bucket 4, so no comparisons are needed *between* buckets. Counting sort is the special case of buckets of width 1.

The cost depends on **how the data is spread**. Evenly spread items leave a few per bucket, for about `O(n + m)` in total. If all items land in one bucket, the inner insertion sort does everything: `O(n²)`. Counting and radix sort do not depend on the spread.

### C.8 Frequency-based sorting

Sometimes the task is to order items **by how often** they occur, such as letters, most common first. The tally gives each letter's count. Those counts are whole numbers from 1 to `n`, so we run counting sort again, **on the counts**: one bucket per count, holding the letters with that count. Walking the buckets from the highest count down gives the answer. If we fill the buckets while walking the alphabet from `a` to `z`, letters with equal counts come out alphabetical for free. The cost is `O(n + alphabet size)`.

### C.9 Choosing

| Situation | Choice |
|---|---|
| whole-number keys, range size `k` about `n` or less | counting sort |
| records with small keys, equal keys keep their order | stable counting sort |
| big non-negative numbers, equal-length words, multi-part keys such as dates | LSD radix sort |
| decimals spread evenly over a known range | bucket sort |
| "order by how often" | tally, then buckets indexed by count |
| any comparable items, floats in a wide range, small `n` | merge sort or quicksort |

## D. Syntax and rules

**Template 1: a table of counters.**

```js
const counts = new Array(rangeSize).fill(0);
```

`new Array(rangeSize)` makes `rangeSize` empty slots and `.fill(0)` writes `0` into each. Without the fill, `counts[3] += 1` computes `undefined + 1`, which is `NaN`.

**Template 2: tally with an offset.**

```js
for (const value of numbers) {
  counts[value - low] += 1;
}
```

**Template 3: rebuild.**

```js
for (let slot = 0; slot < rangeSize; slot++) {
  for (let copy = 0; copy < counts[slot]; copy++) {
    sorted.push(slot + low);
  }
}
```

**Template 4: stable placement.** Prefix sums, then the right-to-left walk (Example 3).

**Template 5: turning things into slots.** A digit: `Math.floor(number / place) % 10`. A lowercase letter: `text.charCodeAt(i) - 97`, and back with `String.fromCharCode(97 + slot)`. A bucket for a decimal in `[0, 1)`: `Math.floor(value * bucketCount)`.

Rules, with their reasons:

1. **`rangeSize = high - low + 1`.** Both ends are values. Without the `+ 1` the biggest value has no counter (Mistake 1).
2. **Check the range before allocating.** A huge `k` can cost more than any comparison sort.
3. **Keys must be whole numbers inside the range.** An outside slot does not crash: JavaScript quietly creates a stray property and the item is lost.
4. **Walk right to left** in the stable placement, so equal keys keep their order.
5. **Radix passes go from the least significant digit up, and every pass must be stable.**
6. **State `n` and `k`** in every cost, and say whether space is auxiliary or total.
7. **Counting sort builds a new output array**, so the input stays unchanged.
8. **Test with literals.** Write the expected array out instead of calling the built-in sort.

## E. Code examples

### Example 1: Counting sort for whole numbers from 0

**The problem in words.** Sort quiz marks between 0 and 10.

**The plan.**

```text
counts = 11 zeros
for each mark: counts[mark] += 1
for mark = 0 to 10: write mark as many times as counts[mark] says
```

```js
function countingSort(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const value of numbers) {
    counts[value] += 1;
  }
  const sorted = [];
  for (let value = 0; value <= maxValue; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return { counts, sorted };
}

const marks = [7, 3, 9, 3, 0, 7, 7, 10, 5, 3];
const result = countingSort(marks, 10);
console.log('counts:', result.counts.join(' '));
console.log('sorted:', result.sorted.join(' '));
console.log('empty :', countingSort([], 10).sorted.length);
```

```output
counts: 1 0 0 3 0 1 0 3 0 1 1
sorted: 0 3 3 3 5 7 7 7 9 10
empty : 0
```

**Line by line.**

1. `maxValue + 1` counters give the slots `0` to `maxValue`.
2. `counts[value] += 1` is the tally: one 0, three 3s, one 5, three 7s, one 9, one 10.
3. The outer loop walks the values in order, so the output is in order. The inner loop writes a value as many times as it was counted.
4. An empty input tallies and rebuilds nothing. Here `n = 10` and `k = 11`.

### Example 2: Negatives, the offset and a range guard

**The problem in words.** Sort whole numbers that may be negative. Before allocating, check that the range is small enough.

```js
function sortIntegers(numbers, maxRangeSize) {
  if (numbers.length === 0) {
    return { sorted: [], low: 0, rangeSize: 0 };
  }
  let low = numbers[0];
  let high = numbers[0];
  for (const value of numbers) {
    if (value < low) low = value;
    if (value > high) high = value;
  }
  const rangeSize = high - low + 1;
  if (rangeSize > maxRangeSize) {
    throw new Error('range of ' + rangeSize + ' is too wide for counting sort');
  }
  const counts = new Array(rangeSize).fill(0);
  for (const value of numbers) {
    counts[value - low] += 1;
  }
  const sorted = [];
  for (let slot = 0; slot < rangeSize; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot + low);
    }
  }
  return { sorted, low, rangeSize };
}

const answer = sortIntegers([-3, 4, -8, 0, 4, -3, 2], 100);
console.log('sorted:', answer.sorted.join(' '));
console.log('low:', answer.low, 'range size:', answer.rangeSize);
try {
  sortIntegers([5, 1000000000], 1000);
} catch (error) {
  console.log(error.message);
}
```

```output
sorted: -8 -3 -3 0 2 4 4
low: -8 range size: 13
range of 999999996 is too wide for counting sort
```

**Line by line.**

1. One pass finds `low` and `high`. An empty array returns early, because there is no first item to start from.
2. `rangeSize` is `4 - (-8) + 1 = 13` counters.
3. The guard runs **before** `new Array(rangeSize)`: for `[5, 1000000000]` the range size is 999,999,996, and the function refuses.
4. Slot `value - low` goes in and `slot + low` comes out, so the offset is removed again.

### Example 3: Stable counting sort with prefix sums

**The problem in words.** Sort students by grade (0 to 3). Students with equal grades must stay in their original order.

**The plan.**

```text
tally the grades; turn the counts into prefix sums
walk the students from right to left: counts[grade] -= 1, output[counts[grade]] = student
```

```js
function stableCountingSort(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  const tally = [...counts];
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const prefix = [...counts];
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return { tally, prefix, output };
}

const students = [
  { name: 'Ana', grade: 3 }, { name: 'Ben', grade: 1 }, { name: 'Cy', grade: 3 },
  { name: 'Dee', grade: 0 }, { name: 'Eli', grade: 1 }, { name: 'Fay', grade: 3 },
];
const result = stableCountingSort(students, (student) => student.grade, 3);
console.log('tally :', result.tally.join(' '));
console.log('prefix:', result.prefix.join(' '));
console.log('sorted:', result.output.map((student) => student.name).join(' '));
```

```output
tally : 1 2 0 3
prefix: 1 3 3 6
sorted: Dee Ben Eli Ana Cy Fay
```

**Line by line.**

1. `keyOf` is a function that gives the whole number each item is sorted by, so one sort works for any record.
2. The tally: one grade 0, two grade 1s, no grade 2, three grade 3s. `[...counts]` copies the array so we can print it before it changes.
3. The prefix sums are `1, 1+2, 3+0, 3+3`: grade 3's block ends before slot 6, grade 1's before slot 3, grade 0's before slot 1.
4. Walking right to left, Fay takes slot 5, Eli 2, Dee 0, Cy 4, Ben 1 and Ana 3. Ben stays before Eli, and Ana, Cy, Fay keep their order: the sort is stable.

### Example 4: LSD radix sort

**The problem in words.** Sort non-negative integers by sorting on each digit in turn, starting with the ones.

```js
function digitAt(number, place) {
  return Math.floor(number / place) % 10;
}

function stableSortByKey(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

function radixSort(numbers) {
  let current = [...numbers];
  let biggest = 0;
  for (const value of current) {
    if (value > biggest) biggest = value;
  }
  for (let place = 1; Math.floor(biggest / place) > 0; place *= 10) {
    current = stableSortByKey(current, (value) => digitAt(value, place), 9);
    console.log('after place ' + place + ': ' + current.join(' '));
  }
  return current;
}

console.log(radixSort([170, 45, 75, 90, 802, 24, 2, 66]).join(' '));
```

```output
after place 1: 170 90 802 2 24 45 75 66
after place 10: 802 2 24 45 66 170 75 90
after place 100: 2 24 45 66 75 90 170 802
2 24 45 66 75 90 170 802
```

**Line by line.**

1. `digitAt(170, 10)` is `Math.floor(170 / 10) % 10 = 17 % 10 = 7`: the tens digit.
2. `stableSortByKey` is Example 3's sort with `maxKey = 9`: ten counters per pass.
3. The loop runs while the biggest number still has a digit at this place: three passes for 802.
4. After place 1 the list is sorted by the last digit (`170` stays before `90`, as it came first). After place 10 it is sorted by the last two digits (`2` counts as `02`). After place 100 it is sorted completely.

For a list of equal-length words the same function works with `keyOf = (word) => word.charCodeAt(position) - 97` and `maxKey = 25`, and the position goes from the last letter down to the first. Practice problem 32 builds it.

### Example 5: Bucket sort for decimals

**The problem in words.** Sort ten decimals between 0 and 1 with ten buckets.

```js
function insertionSort(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
}

function bucketSort(values, bucketCount) {
  const buckets = [];
  for (let index = 0; index < bucketCount; index++) {
    buckets.push([]);
  }
  for (const value of values) {
    buckets[Math.floor(value * bucketCount)].push(value);
  }
  const result = [];
  for (let index = 0; index < bucketCount; index++) {
    if (buckets[index].length > 0) {
      console.log('bucket ' + index + ': ' + buckets[index].join(' '));
    }
    insertionSort(buckets[index]);
    for (const value of buckets[index]) {
      result.push(value);
    }
  }
  return result;
}

const data = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68];
console.log(bucketSort(data, 10).join(' '));
```

```output
bucket 1: 0.17 0.12
bucket 2: 0.26 0.21 0.23
bucket 3: 0.39
bucket 6: 0.68
bucket 7: 0.78 0.72
bucket 9: 0.94
0.12 0.17 0.21 0.23 0.26 0.39 0.68 0.72 0.78 0.94
```

**Line by line.**

1. `buckets` is an array of ten empty arrays, one per tenth of the range.
2. `Math.floor(0.78 * 10)` is 7, so 0.78 goes to bucket 7. The printed buckets are the **scattered** state: no bucket is sorted yet, but every bucket is already in the right place.
3. Each bucket holds at most three items, so the insertion sort is quick: the "evenly spread" case.
4. The value `1.0` would need bucket 10, which does not exist. That is why the range is `[0, 1)`.

### Example 6: Sorting letters by frequency

**The problem in words.** Rearrange the letters of a lowercase text so the most frequent letters come first, and letters with equal counts come in alphabetical order.

```js
function frequencySort(text) {
  const letterCounts = new Array(26).fill(0);
  for (const letter of text) {
    letterCounts[letter.charCodeAt(0) - 97] += 1;
  }
  const buckets = [];
  for (let count = 0; count <= text.length; count++) {
    buckets.push([]);
  }
  for (let slot = 0; slot < 26; slot++) {
    if (letterCounts[slot] > 0) {
      buckets[letterCounts[slot]].push(String.fromCharCode(97 + slot));
    }
  }
  let result = '';
  for (let count = text.length; count >= 1; count--) {
    if (buckets[count].length > 0) {
      console.log('count ' + count + ': ' + buckets[count].join(' '));
    }
    for (const letter of buckets[count]) {
      result += letter.repeat(count);
    }
  }
  return result;
}

console.log(frequencySort('mississippi'));
```

```output
count 4: i s
count 2: p
count 1: m
iiiissssppm
```

**Line by line.**

1. The first loop is the tally of Example 1 with 26 counters, `'a'` in slot 0.
2. `buckets[count]` collects the letters that occur exactly `count` times. No letter occurs more often than the text is long, so `text.length + 1` buckets are enough.
3. The second loop visits the alphabet in order, so `i` is added before `s`: ties come out alphabetical without any comparison.
4. The last loop walks from the highest count down and writes each letter `count` times.

## F. Manual dry runs

### Dry run 1: Stable placement for the keys 2, 0, 2, 1, 0

Items `a, b, c, d, e` have the keys `2, 0, 2, 1, 0`. The tally is `[2, 1, 2]` and the prefix sums are `[2, 3, 5]`.

| Step | Item (key) | `counts[key]` before | After `-= 1` | Written to | Counters after |
|---|---|---|---|---|---|
| 1 | e (0) | 2 | 1 | slot 1 | 1 3 5 |
| 2 | d (1) | 3 | 2 | slot 2 | 1 2 5 |
| 3 | c (2) | 5 | 4 | slot 4 | 1 2 4 |
| 4 | b (0) | 1 | 0 | slot 0 | 0 2 4 |
| 5 | a (2) | 4 | 3 | slot 3 | 0 2 3 |

The output is `b e d a c`. The items with key 0 (`b, e`) and with key 2 (`a, c`) kept their original order. At the end each counter points at the **start** of its block (0, 2, 3).

### Dry run 2: Radix sort on [329, 457, 657, 839, 436, 720, 355]

| Pass | Digit used | List afterwards | Sorted by |
|---|---|---|---|
| 1 | ones | 720 355 436 457 657 329 839 | last digit: 0, 5, 6, 7, 7, 9, 9 |
| 2 | tens | 720 329 436 839 355 457 657 | last two digits: 20, 29, 36, 39, 55, 57, 57 |
| 3 | hundreds | 329 355 436 457 657 720 839 | the whole number |

In pass 2, `457` and `657` both have tens digit 5, so the pass must not swap them. In pass 3, `329` and `355` both have hundreds digit 3, and `329` stays first because pass 2 had put it first (29 is smaller than 55). Stability carries the earlier work forward.

## G. Common mistakes

### Mistake 1: One counter too few

**What you will see.** The biggest values vanish from the result.

```js
function countingSortShort(numbers, maxValue) {
  const counts = new Array(maxValue).fill(0); // wrong: slots 0 to maxValue - 1, none for maxValue
  for (const value of numbers) {
    counts[value] += 1;
  }
  const sorted = [];
  for (let value = 0; value < counts.length; value++) {
    for (let copy = 0; copy < counts[value]; copy++) {
      sorted.push(value);
    }
  }
  return sorted;
}

console.log(countingSortShort([2, 5, 1, 5], 5).join(' '));
```

```output
1 2
```

**Why it happens.** The array has slots 0 to 4. `counts[5] += 1` computes `undefined + 1`, which is `NaN`, and the array quietly grows. The rebuild asks "is `copy < NaN`?", which is never true, so both 5s are dropped.

**How to fix it.** Create `maxValue + 1` counters. In general `rangeSize = high - low + 1`.

### Mistake 2: Forgetting the offset

**What you will see.** Negative numbers disappear.

```js
function sortNoOffset(numbers, rangeSize) {
  const counts = new Array(rangeSize).fill(0);
  for (const value of numbers) {
    counts[value] += 1; // wrong: should be counts[value - low]
  }
  const sorted = [];
  for (let slot = 0; slot < rangeSize; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) {
      sorted.push(slot);
    }
  }
  return sorted;
}

console.log(sortNoOffset([-2, 3, 0, 3], 6).join(' '));
```

```output
0 3 3
```

**Why it happens.** `counts[-2] += 1` does not touch a slot: it creates a stray property named `"-2"` that the rebuild never visits. The `-2` is lost without an error.

**How to fix it.** Find `low`, tally `counts[value - low]`, and write `slot + low` in the rebuild.

### Mistake 3: Placing from left to right

**What you will see.** The grades are sorted, but students with equal grades come out in reverse order.

```js
function stableLeftToRight(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = 0; index < items.length; index++) { // wrong: must walk from the last item down to the first
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

const students = [
  { name: 'Ana', grade: 3 }, { name: 'Ben', grade: 1 }, { name: 'Cy', grade: 3 },
  { name: 'Dee', grade: 0 }, { name: 'Eli', grade: 1 }, { name: 'Fay', grade: 3 },
];
console.log(stableLeftToRight(students, (student) => student.grade, 3).map((student) => student.name).join(' '));
```

```output
Dee Eli Ben Fay Cy Ana
```

**Why it happens.** The prefix sums point *after* each block, so the first item met with a key takes the **last** seat of the block. Ties end up reversed (Eli before Ben).

**How to fix it.** Loop `for (let index = items.length - 1; index >= 0; index--)`. The same bug makes radix sort give wrong answers, because it relies on stability.

### Mistake 4: Radix passes from the top digit down

**What you will see.** The list is sorted by its last digit and by little else.

```js
function stableSortByKey(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) {
    counts[keyOf(item)] += 1;
  }
  for (let key = 1; key <= maxKey; key++) {
    counts[key] += counts[key - 1];
  }
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}

function radixTopFirst(numbers) {
  let current = [...numbers];
  for (const place of [100, 10, 1]) { // wrong: the least significant digit must come FIRST
    current = stableSortByKey(current, (value) => Math.floor(value / place) % 10, 9);
  }
  return current;
}

console.log(radixTopFirst([170, 45, 75, 90, 802, 24, 2, 66]).join(' '));
```

```output
170 90 2 802 24 45 75 66
```

**Why it happens.** The **last** pass decides the main order and earlier passes only order the ties, so the last pass must use the most significant digit. Here the ones digit decided the order (0, 0, 2, 2, 4, 5, 5, 6).

**How to fix it.** Start with `place = 1` and multiply by 10 each pass.

### Mistake 5: Ignoring how wide the range is

**What you will see.** A tiny input that needs a gigantic table.

```js
const ids = [12, 4000000000, 7];
let low = ids[0];
let high = ids[0];
for (const id of ids) {
  if (id < low) low = id;
  if (id > high) high = id;
}
console.log('counters needed:', high - low + 1);
```

```output
counters needed: 3999999994
```

**Why it happens.** Counting sort pays for the **range**, not for the number of items: three ids need almost four billion counters. (A fractional key such as `2.5` fails differently: it has no slot.)

**How to fix it.** Compute the range size first and compare it with `n`. When `k` is far larger than `n`, use a comparison sort, or radix sort for non-negative whole numbers.

## H. Guided exercises

### Guided exercise 1: Predict the counters

For `[4, 2, 4, 0, 2, 4]` with `maxValue = 4`, write the counts array and the sorted result. What is `k`?

<details><summary>Check your answer</summary>

There are 5 counters, so `k = 5`. The counts are `[1, 0, 2, 0, 3]`: one 0, no 1, two 2s, no 3, three 4s. Rebuilding gives `[0, 2, 2, 4, 4, 4]`.

</details>

### Guided exercise 2: Stable placement by hand

The items `a, b, c, d, e, f` have the keys `1, 0, 1, 2, 0, 1`. Find the tally, the prefix sums and the final order.

<details><summary>Check your answer</summary>

The tally is `[2, 3, 1]`, so the prefix sums are `[2, 5, 6]`. Walking from the right: `f` (key 1) takes slot 4, `e` (key 0) slot 1, `d` (key 2) slot 5, `c` (key 1) slot 3, `b` (key 0) slot 0, `a` (key 1) slot 2. The order is `b e a c f d`.

</details>

### Guided exercise 3: Does counting sort fit?

Choose counting sort, radix sort or a comparison sort, and say why. (a) 50,000 exam marks from 0 to 100. (b) 20 numbers of up to 10 digits. (c) 2,000 non-negative numbers up to 999,999.

<details><summary>Check your answer</summary>

(a) Counting sort: `k = 101`, much smaller than `n`. (b) A comparison sort: about 86 comparisons, whereas counting sort would need billions of counters and radix sort 10 passes. (c) Radix sort with 6 passes, about `6 × (2,000 + 10)` = 12,000 steps against about 22,000 comparisons; counting sort would need a million counters.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems about sorting without comparing: tallies and rebuilds, offsets, letters and digits, prefix sums and stable placement, records by a small key, radix sort on numbers and words, bucket sort, frequency orders, range checks and a few classic applications. Each has a full solution with a dry run, and none uses the built-in sorting method.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, writing the counters on paper before you code.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30 (stable sorts), repeat Dry run 1 by hand for each input first.
4. For 31 to 40 (radix, buckets, frequency orders), print the list after every pass.
5. Treat 41 to 50 as design practice: say what `n` and `k` are and which sort fits before you code.

## J. Mastery checklist

- [ ] I can write counting sort for whole numbers from memory, with `maxValue + 1` counters, and test it on empty, one-item and all-equal inputs.
- [ ] I can sort negative numbers and ranges that do not start at zero with `value - low`, and compute the range size.
- [ ] I can write the stable version with prefix sums and a right-to-left walk, and explain why each part is needed.
- [ ] I can write LSD radix sort for non-negative integers and for equal-length words, and say why passes start at the least significant digit.
- [ ] I can write bucket sort for decimals in `[0, 1)` and say when it degrades to `O(n²)`.
- [ ] I can order items by how often they occur, with buckets indexed by count.
- [ ] I can state the time and space of counting sort and say what `n` and `k` mean.
- [ ] I can decide whether counting sort, radix sort, bucket sort or a comparison sort fits a set of constraints.

## K. Revision

### Recap

A comparison sort needs about `n log n` comparisons, but whole-number keys in a known range can be sorted without comparing. Counting sort tallies each key in a counter (slot `value - low`) and rebuilds the output in `O(n + k)` time, where `k` is the range size. For records, prefix sums give the end of each key's block and a right-to-left walk places every item stably. Radix sort applies that pass to one digit or letter at a time, least significant first. Bucket sort scatters decimals into range slices and finishes each bucket by hand. A tally plus buckets indexed by count orders by frequency.

### Rules to remember

- `rangeSize = high - low + 1`; the slot is `value - low`. Check `k` before allocating.
- Counting sort: `O(n + k)` time, `O(k)` counters plus an `O(n)` output.
- Prefix sums give the slot just after each key's block: subtract 1 first, then write, walking from the right.
- LSD radix sort goes from the least significant digit up, and every pass must be stable.
- Bucket sort is fast only when the data is spread out.
- Fill frequency buckets in alphabet order to break ties.
- Keys that are not whole numbers, a huge range or a small `n` call for a comparison sort.

### Self-test

1. Why can counting sort beat the `n log n` limit?

<details><summary>Answer</summary>

The limit counts comparisons between items. Counting sort never compares two items: each key is a position in a counter array. It needs whole-number keys in a known, not-too-large range.

</details>

2. Sort `[3, -1, 3, 0]` with counting sort. What are `low`, the range size and the counters?

<details><summary>Answer</summary>

`low = -1`, `high = 3`, range size `3 - (-1) + 1 = 5`. The counters for -1, 0, 1, 2, 3 are `[1, 1, 0, 0, 2]`, and the result is `[-1, 0, 3, 3]`.

</details>

3. After the tally of the keys `[1, 0, 1]` (`maxKey = 1`), what are the prefix sums, and where does the last item go?

<details><summary>Answer</summary>

The tally is `[1, 2]`, so the prefix sums are `[1, 3]`. The last item has key 1, so it takes slot `counts[1] - 1 = 2`: the last slot.

</details>

4. Why must each pass of LSD radix sort be stable?

<details><summary>Answer</summary>

Numbers with the same hundreds digit must stay in the order the earlier passes gave them (by their last two digits). A pass that reorders ties throws that work away.

</details>

5. Bucket sort puts 1,000 values into 10 buckets and 900 land in the same bucket. What happens to the cost?

<details><summary>Answer</summary>

Insertion sort inside the crowded bucket may make about `900 × 899 / 2` (over 400,000) comparisons: close to `O(n²)`. Bucket sort is fast only on spread-out values.

</details>

**Previous:** [Quicksort and Partitioning](../06-quicksort/lesson.md) · **Next:** [Sorting as a Problem-Solving Tool](../08-sorting-based-problem-solving/lesson.md)
