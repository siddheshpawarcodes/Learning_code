# Bubble, Selection and Insertion Sort

> **Phase 6 · Topic 4 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Binary Search Variations and Boundary Handling](../03-binary-search-variations/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Almost every list you look at has been put in order by someone: contacts from A to Z, files from newest to oldest, products from cheapest, a leaderboard from best to worst. Sorted data is also easier for programs to use:

- **Binary search needs it.** Halving a range only works on sorted data. In a sorted list duplicates also sit side by side and the median is in the middle.
- **Cost depends on the shape of the input.** These are your first algorithms whose work changes a lot between a sorted, a reversed and a nearly sorted list: a good place to learn best case and worst case.
- **They are really used.** Insertion sort keeps a small list in order as new items arrive, and some library sorting routines use it for short stretches of a bigger sort.
- **They prepare you for merge sort and quicksort**, the next topics.

[Sorting Basics with sort() and Comparators](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) taught you to *use* the built-in sort, and in real projects you usually will. Here you build the engine by hand to understand its cost, stability and loops. **No solution in this topic calls the built-in sorting method.**

## B. Prerequisites

You should already be comfortable with:

- Nested loops, `break` and counters: [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md) and [Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md).
- Arrays, changing them in place and swapping two slots with a spare variable: [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Reusable Helpers and Function Composition](../../03-javascript-for-dsa/10-helpers-and-function-composition/lesson.md).
- Comparators (`(a, b) => a - b`) and stable sorting: [Sorting Basics with sort() and Comparators](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).
- Copying an array before changing it: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Reading Big O and counting comparisons: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Linear Search](../01-linear-search/lesson.md).

## C. Explanation from zero

### C.1 What "sorted" means

Every item has a **key**: the part we compare (a number, a word, a price). An array is **sorted ascending** when every item is less than or equal to the one after it: `items[i] <= items[i + 1]` for every `i`. **Descending** is the mirror image. Equal items may sit next to each other, and an empty or one-item array is already sorted.

Two neighbours with `items[i] > items[i + 1]` are **out of order**. Each sort here finds out-of-order items and fixes them with one of two moves: a **swap** (exchange two slots, using a spare variable so no value is lost) or a **shift** (copy one item one slot to the right, used by insertion sort). All three sorts are **in place**: they rearrange the array they receive using only a few extra variables, which also means they change the caller's array (section G returns to this).

### C.2 Three ways to line up a class

A teacher must line up eight students by height, comparing only two students at a time.

- **Bubble sort, "check your neighbour".** Walk along the line. Whenever a student is taller than the next one, the two swap. At the end of the walk the tallest student has been carried to the end, like a bubble rising. Walk again, a little shorter each time.
- **Selection sort, "pick the shortest".** Find the shortest student in the whole line and swap that student into the first place, which is now finished. Then do the same for the second place, and so on.
- **Insertion sort, "cards in your hand".** Pick up cards one at a time. Each new card slides left past the bigger cards in your hand until it fits. The cards in hand are always in order, though later cards are not looked at yet.

In all three, the array splits into a **finished part** and a **waiting part**, and each round grows the finished part. Each look at two items to decide which comes first is one **comparison**.

### C.3 Bubble sort

```text
repeat for pass = 0, 1, ..., n - 2:
    for each neighbouring pair (index, index + 1) in the unfinished part:
        if items[index] is bigger than items[index + 1]: swap them
```

A **pass** is one walk along the unfinished part. **Why it works:** the biggest item of the unfinished part is bigger than whatever it meets, so every comparison moves it one slot right until it reaches the end of the range. So the **invariant** (a statement that stays true) is: *after pass `p`, the `p` biggest items are in their final places at the right end.* Each pass the unfinished part is one slot shorter, so the inner loop stops at `items.length - 1 - pass`.

**Early exit.** If a whole pass makes no swap, no neighbouring pair is out of order, so the whole array is sorted. A `swapped` flag lets the algorithm stop. Small items move left only one slot per pass, so a small item far to the right needs many passes (the "turtle" problem you will measure in the practice file).

### C.4 Selection sort

```text
for start = 0, 1, ..., n - 2:
    smallestIndex = start
    for each index after start:
        if items[index] is smaller than items[smallestIndex]: smallestIndex = index
    swap items[start] with items[smallestIndex]
```

**Invariant:** *after step `s`, the first `s` places hold the `s` smallest items, in their final places.* Two consequences:

- The inner scan looks at **every** remaining item (the smallest could be anywhere), so the comparison count never changes, even on an already sorted array.
- There is at most **one swap per step**, so at most `n - 1` swaps in total: the fewest writes of the three, which matters when writing is expensive.

Use strict `<` so the **first** of several equal smallest items wins, and skip the swap when `smallestIndex === start`.

### C.5 Insertion sort

```text
for next = 1, 2, ..., n - 1:
    value = items[next]                 (the card picked up)
    slot = next
    while slot > 0 and items[slot - 1] is bigger than value:
        items[slot] = items[slot - 1]   (shift the bigger item right)
        slot = slot - 1
    items[slot] = value                 (put the card down)
```

**Invariant:** *before step `next`, the items in places `0` to `next - 1` are the original first `next` items, in order.* They are not final yet, because a later small item may still slide in front of them. The picked-up `value` waits in a variable while the others shift, and is written into the gap at the end.

Insertion sort does no swaps: a shift is one write instead of three. An already sorted array needs only one comparison per item, because each card meets a smaller card straight away and stops.

### C.6 Counting the cost

**Counting convention.** One **comparison** is one test of "is this pair out of order?" between two items (a loop test such as `slot > 0` is not one). A **swap** is one exchange of two slots, and a **shift** is one copy in insertion sort. Let `n` be the number of items.

The sum `1 + 2 + ... + (n - 1)` equals `n * (n - 1) / 2` and appears all the time: 10 for `n = 5`, 45 for `n = 10`, 499,500 for `n = 1,000` and 1,999,000 for `n = 2,000`. Doubling `n` makes it about four times bigger. That is **quadratic** growth, O(n²).

| | Comparisons, best | Comparisons, worst | Swaps or shifts, worst | Stable? |
|---|---|---|---|---|
| Bubble (plain, no early exit) | n(n-1)/2 | n(n-1)/2 | n(n-1)/2 | yes |
| Bubble with early exit | n - 1 | n(n-1)/2 | n(n-1)/2 | yes |
| Selection | n(n-1)/2 | n(n-1)/2 | n - 1 | no |
| Insertion | n - 1 | n(n-1)/2 | n(n-1)/2 | yes |

All three use **O(1) auxiliary space** (extra memory beyond the input) when they sort in place. Their time is O(n²) in the worst case, and O(n) in the best case for early-exit bubble and insertion sort.

**Inversions.** An **inversion** is a pair of items where the bigger one is on the left. `[2, 1, 3]` has one (2 and 1). A sorted array has none, and a reversed array of `n` distinct items has `n(n-1)/2`. Swapping two out-of-order neighbours removes exactly one inversion, and so does one insertion-sort shift. So the number of **bubble swaps** and of **insertion shifts** both equal the number of inversions in the starting array. A nearly sorted array has few inversions, which is why insertion sort is quick on it.

### C.7 Stability

A sort is **stable** if items with equal keys keep the order they had before. Picture a spreadsheet ordered by name that you now sort by department: a stable sort leaves the people of each department in name order, and an unstable one may shuffle them.

Bubble sort and insertion sort are stable as long as they use a strict "bigger than" test, because equal items are never moved past each other. Selection sort is not stable: its swap carries an item a long way and can jump it over an equal item. With the grades `Ana 2, Ben 1, Cy 2, Dee 1`, selection sort ends with Cy in front of Ana, although Ana came first (Example 4 shows the swaps).

A stable sort also lets you sort by two keys: sort by the less important key first, then by the more important key.

### C.8 Descending, keys and strings

- **Descending.** Reverse the test: swap when the left item is *smaller*. With a comparator, swap the arguments: `(a, b) => b - a`.
- **A comparator** `compare(a, b)` returns a positive number when `a` belongs after `b`, a negative number when before and `0` for a tie. "Out of order" is `compare(left, right) > 0`. This is the contract from the Sorting Basics lesson, so one sort can handle every key: `(a, b) => a.price - b.price`.
- **Strings.** `<` and `>` compare by character code, so capitals come before small letters (`'Zebra' < 'apple'` is true) and digits before letters. Text that looks like a number sorts as text: `'10' < '9'` is true. To ignore case, compare `toLowerCase()` copies but keep the original words in the array. To sort numbers, hold numbers.
- Do not subtract strings in a comparator: `'a' - 'b'` is `NaN`, which breaks the ordering.

### C.9 Choosing between them

| Situation | Good choice | Why |
|---|---|---|
| Nearly sorted, or new items added to a sorted list | Insertion sort | Few inversions, few shifts, early stop. |
| Writing to the array is expensive | Selection sort | At most `n - 1` swaps. |
| Equal items must keep their order | Insertion or bubble | Both are stable. |
| Thousands of items or more | None of these | About 5 billion comparisons at `n = 100,000`: use the next topics. |

## D. Syntax and rules

These sorts use no new JavaScript. They are loops that read and write array slots in a fixed pattern.

**Template 1: swap with a spare.**

```js
const spare = items[i];
items[i] = items[j];
items[j] = spare;
```

Copying `items[j]` onto `items[i]` first destroys the old `items[i]`. The spare keeps it alive.

**Template 2: bubble sort loops.**

```js
for (let pass = 0; pass < items.length - 1; pass++) {
  for (let index = 0; index < items.length - 1 - pass; index++) {
    // compare items[index] with items[index + 1]
  }
}
```

- `items.length - 1` passes are enough, since the last unfinished item must already be in place.
- `items.length - 1 - pass` keeps `index + 1` inside the array and skips the finished tail.

**Template 3: selection sort loops.** `start` runs from `0` to `items.length - 2`. `smallestIndex` begins at `start` (not `0`). The inner loop begins at `start + 1`.

**Template 4: insertion sort loops.** `next` starts at `1`, because one item is already sorted. Keep `value` in a variable, shift while `slot > 0` and the left neighbour is bigger, then write `items[slot] = value`.

**Template 5: counters.** Add `comparisons += 1;` right before each out-of-order test, `swaps += 1;` right after a swap, `shifts += 1;` right after a shift.

Rules, with their reasons:

1. **Use a strict test** (`>` to swap or shift). With `>=` equal items trade places, which wastes work and breaks stability.
2. **Start each loop where the waiting part starts**, so you never compare an item with the finished part again.
3. **Sorting in place changes the caller's array.** If the caller needs the original, copy first: `const work = [...items];`.
4. **Return the same array** (or the counts) so a call can be tested, and say which in a comment.
5. **Test the edges:** empty, one item, two items, sorted, reversed, duplicates and all items equal.

## E. Code examples

### Example 1: Bubble sort with early exit and counters

**The problem in words.** Sort numbers by bubble sort and report passes, comparisons and swaps, to check section C.6.

**The plan.**

```text
for each pass: for each neighbouring pair in the unfinished part: count a comparison, swap if out of order
if a pass made no swap: stop
```

```js
function bubbleSort(items, showPasses) {
  let passes = 0;
  let comparisons = 0;
  let swaps = 0;
  for (let pass = 0; pass < items.length - 1; pass++) {
    passes += 1;
    let swappedInPass = false;
    for (let index = 0; index < items.length - 1 - pass; index++) {
      comparisons += 1;
      if (items[index] > items[index + 1]) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
        swaps += 1;
        swappedInPass = true;
      }
    }
    if (showPasses) {
      console.log('after pass ' + passes + ': ' + items.join(' '));
    }
    if (!swappedInPass) {
      break;
    }
  }
  return { passes, comparisons, swaps };
}

console.log(bubbleSort([5, 1, 4, 2, 8], true));
console.log('sorted input:', bubbleSort([1, 2, 3, 4, 5], false));
console.log('reversed input:', bubbleSort([5, 4, 3, 2, 1], false));
console.log('empty input:', bubbleSort([], false));
```

```output
after pass 1: 1 4 2 5 8
after pass 2: 1 2 4 5 8
after pass 3: 1 2 4 5 8
{ passes: 3, comparisons: 9, swaps: 4 }
sorted input: { passes: 1, comparisons: 4, swaps: 0 }
reversed input: { passes: 4, comparisons: 10, swaps: 10 }
empty input: { passes: 0, comparisons: 0, swaps: 0 }
```

**Line by line.**

1. `swappedInPass` is reset to `false` at the start of every pass, and `comparisons += 1;` runs once per neighbouring pair, before the test.
2. The three lines using `spare` are the swap, followed by its counter.
3. A pass with no swap ends the sort. The third pass above is that checking pass.
4. The sorted input costs one pass (`n - 1 = 4` comparisons). The reversed input costs `4 + 3 + 2 + 1 = 10` comparisons and 10 swaps, one per inversion (`5 * 4 / 2`).
5. The empty array never enters the loop, because `items.length - 1` is `-1`.

### Example 2: Selection sort with counters

**The problem in words.** Selection sort, counting comparisons and swaps.

```js
function selectionSort(items, showSteps) {
  let comparisons = 0;
  let swaps = 0;
  for (let start = 0; start < items.length - 1; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < items.length; index++) {
      comparisons += 1;
      if (items[index] < items[smallestIndex]) {
        smallestIndex = index;
      }
    }
    if (smallestIndex !== start) {
      const spare = items[start];
      items[start] = items[smallestIndex];
      items[smallestIndex] = spare;
      swaps += 1;
    }
    if (showSteps) {
      console.log('after step ' + (start + 1) + ': ' + items.join(' '));
    }
  }
  return { comparisons, swaps };
}

console.log(selectionSort([29, 10, 14, 37, 13], true));
console.log('sorted input:', selectionSort([1, 2, 3, 4, 5], false));
console.log('reversed input:', selectionSort([5, 4, 3, 2, 1], false));
```

```output
after step 1: 10 29 14 37 13
after step 2: 10 13 14 37 29
after step 3: 10 13 14 37 29
after step 4: 10 13 14 29 37
{ comparisons: 10, swaps: 3 }
sorted input: { comparisons: 10, swaps: 0 }
reversed input: { comparisons: 10, swaps: 2 }
```

**Line by line.**

1. `smallestIndex` starts at `start`. The inner loop only remembers a position and never changes the array.
2. The swap runs at most once per step, and only if the smallest is not already in place (step 3 above needed none).
3. All three inputs cost exactly 10 comparisons, which is `5 * 4 / 2`. Only the swap count changes.
4. The reversed input needs 2 swaps: the first sends the 1 to the front and, by luck, the 5 to its final place, and the second fixes the 2 and the 4.

### Example 3: Insertion sort with shifts

**The problem in words.** Insertion sort, counting comparisons and shifts.

```js
function insertionSort(items, showSteps) {
  let comparisons = 0;
  let shifts = 0;
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (items[slot - 1] > value) {
        items[slot] = items[slot - 1];
        shifts += 1;
        slot -= 1;
      } else {
        break;
      }
    }
    items[slot] = value;
    if (showSteps) {
      console.log('after inserting ' + value + ': ' + items.join(' '));
    }
  }
  return { comparisons, shifts };
}

console.log(insertionSort([12, 11, 13, 5, 6], true));
console.log('sorted input:', insertionSort([1, 2, 3, 4, 5], false));
console.log('reversed input:', insertionSort([5, 4, 3, 2, 1], false));
```

```output
after inserting 11: 11 12 13 5 6
after inserting 13: 11 12 13 5 6
after inserting 5: 5 11 12 13 6
after inserting 6: 5 6 11 12 13
{ comparisons: 9, shifts: 7 }
sorted input: { comparisons: 4, shifts: 0 }
reversed input: { comparisons: 10, shifts: 10 }
```

**Line by line.**

1. `const value = items[next];` picks the card up. The shifts overwrite its slot, so the value must be saved first.
2. `slot` is the gap that moves left. Each shift copies a bigger item into the gap.
3. When the left neighbour is not bigger, a failing comparison runs `break`. If the gap reaches `0`, nothing is left to compare and the loop ends without a failing comparison.
4. `items[slot] = value;` puts the card into the gap.
5. `[12, 11, 13, 5, 6]` has 7 inversions, and the sort made 7 shifts. It made 9 comparisons: 7 shifts plus 2 failing comparisons (for 13 and for 6).

### Example 4: Stability, comparators and strings

**The problem in words.** Sort students by grade with each sort and see which keeps equal grades in their original order. Then sort words in plain, case-blind and descending order.

```js
function bubbleSortBy(items, compare) {
  for (let pass = 0; pass < items.length - 1; pass++) {
    for (let index = 0; index < items.length - 1 - pass; index++) {
      if (compare(items[index], items[index + 1]) > 0) {
        const spare = items[index];
        items[index] = items[index + 1];
        items[index + 1] = spare;
      }
    }
  }
  return items;
}

function selectionSortBy(items, compare) {
  for (let start = 0; start < items.length - 1; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < items.length; index++) {
      if (compare(items[index], items[smallestIndex]) < 0) {
        smallestIndex = index;
      }
    }
    const spare = items[start];
    items[start] = items[smallestIndex];
    items[smallestIndex] = spare;
  }
  return items;
}

function insertionSortBy(items, compare) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && compare(items[slot - 1], value) > 0) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
  return items;
}

function roster() {
  return [
    { name: 'Ana', grade: 2 },
    { name: 'Ben', grade: 1 },
    { name: 'Cy', grade: 2 },
    { name: 'Dee', grade: 1 },
  ];
}

function names(students) {
  let text = '';
  for (let index = 0; index < students.length; index++) {
    text += students[index].name + ' ';
  }
  return text.trim();
}

function compareText(a, b) {
  if (a > b) {
    return 1;
  }
  if (a < b) {
    return -1;
  }
  return 0;
}

const byGrade = (a, b) => a.grade - b.grade;
console.log('bubble   :', names(bubbleSortBy(roster(), byGrade)));
console.log('insertion:', names(insertionSortBy(roster(), byGrade)));
console.log('selection:', names(selectionSortBy(roster(), byGrade)));

const words = ['pear', 'Zebra', 'apple', 'Fig'];
const ignoreCase = (a, b) => compareText(a.toLowerCase(), b.toLowerCase());
console.log('plain order  :', insertionSortBy([...words], compareText).join(' '));
console.log('ignoring case:', insertionSortBy([...words], ignoreCase).join(' '));
console.log('descending   :', insertionSortBy([3, 1, 2], (a, b) => b - a).join(' '));
```

```output
bubble   : Ben Dee Ana Cy
insertion: Ben Dee Ana Cy
selection: Ben Dee Cy Ana
plain order  : Fig Zebra apple pear
ignoring case: apple Fig pear Zebra
descending   : 3 2 1
```

**Line by line.**

1. All three functions ask the comparator instead of using `>`, so one sort works for numbers, words and objects.
2. Bubble and insertion keep Ben before Dee and Ana before Cy. Selection's second step swaps Dee (place 3) with Ana (place 1), which carries Ana behind Cy: not stable.
3. In plain order the capitals `Fig` and `Zebra` come first. `ignoreCase` compares lower-case copies, so the array keeps the original spellings.
4. `[...words]` copies the array, so each call starts from the same words.

### Example 5: Which sort wins on which input

**The problem in words.** Count the work of all three sorts on four arrangements of 8 items.

```js
function costOfBubble(items) {
  const work = [...items];
  let comparisons = 0;
  let swaps = 0;
  for (let pass = 0; pass < work.length - 1; pass++) {
    let swapped = false;
    for (let index = 0; index < work.length - 1 - pass; index++) {
      comparisons += 1;
      if (work[index] > work[index + 1]) {
        const spare = work[index];
        work[index] = work[index + 1];
        work[index + 1] = spare;
        swaps += 1;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return comparisons + ' compares, ' + swaps + ' swaps';
}

function costOfSelection(items) {
  const work = [...items];
  let comparisons = 0;
  let swaps = 0;
  for (let start = 0; start < work.length - 1; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < work.length; index++) {
      comparisons += 1;
      if (work[index] < work[smallestIndex]) {
        smallestIndex = index;
      }
    }
    if (smallestIndex !== start) {
      const spare = work[start];
      work[start] = work[smallestIndex];
      work[smallestIndex] = spare;
      swaps += 1;
    }
  }
  return comparisons + ' compares, ' + swaps + ' swaps';
}

function costOfInsertion(items) {
  const work = [...items];
  let comparisons = 0;
  let shifts = 0;
  for (let next = 1; next < work.length; next++) {
    const value = work[next];
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (work[slot - 1] <= value) {
        break;
      }
      work[slot] = work[slot - 1];
      shifts += 1;
      slot -= 1;
    }
    work[slot] = value;
  }
  return comparisons + ' compares, ' + shifts + ' shifts';
}

const shapes = [
  ['sorted', [1, 2, 3, 4, 5, 6, 7, 8]],
  ['reversed', [8, 7, 6, 5, 4, 3, 2, 1]],
  ['nearly sorted', [1, 2, 4, 3, 5, 6, 8, 7]],
  ['jumbled', [5, 2, 8, 1, 7, 3, 6, 4]],
];
for (const [label, data] of shapes) {
  console.log(label);
  console.log('  bubble    ' + costOfBubble(data));
  console.log('  selection ' + costOfSelection(data));
  console.log('  insertion ' + costOfInsertion(data));
}
```

```output
sorted
  bubble    7 compares, 0 swaps
  selection 28 compares, 0 swaps
  insertion 7 compares, 0 shifts
reversed
  bubble    28 compares, 28 swaps
  selection 28 compares, 4 swaps
  insertion 28 compares, 28 shifts
nearly sorted
  bubble    13 compares, 2 swaps
  selection 28 compares, 2 swaps
  insertion 9 compares, 2 shifts
jumbled
  bubble    25 compares, 14 swaps
  selection 28 compares, 6 swaps
  insertion 19 compares, 14 shifts
```

**Line by line.**

1. Each function sorts a copy (`[...items]`), so every sort starts from the same shape.
2. Selection makes 28 comparisons (`8 * 7 / 2`) on every shape, but the fewest moves on reversed and jumbled input.
3. On the sorted shape bubble and insertion need only `n - 1 = 7` comparisons.
4. The nearly sorted shape has 2 inversions, so bubble and insertion make 2 moves each, and insertion needs 9 comparisons against selection's 28.
5. On the jumbled shape the swaps and the shifts are both 14, the number of inversions.

## F. Manual dry runs

### Dry run 1: Bubble sort on [5, 1, 4, 2, 8]

| Pass | `index` | Compare | Action | Array afterwards |
|---|---|---|---|---|
| 1 | 0 | 5 > 1 | swap | 1 5 4 2 8 |
| 1 | 1 | 5 > 4 | swap | 1 4 5 2 8 |
| 1 | 2 | 5 > 2 | swap | 1 4 2 5 8 |
| 1 | 3 | 5 > 8 | no | 1 4 2 5 8 |
| 2 | 0 | 1 > 4 | no | 1 4 2 5 8 |
| 2 | 1 | 4 > 2 | swap | 1 2 4 5 8 |
| 2 | 2 | 4 > 5 | no | 1 2 4 5 8 |
| 3 | 0 | 1 > 2 | no | 1 2 4 5 8 |
| 3 | 1 | 2 > 4 | no, and the pass had no swap, so stop | 1 2 4 5 8 |

After pass 1 the biggest item, 8, is home at the end. After pass 2 the two biggest (5 and 8) are home. Totals: 9 comparisons and 4 swaps.

### Dry run 2: Selection sort on [29, 10, 14, 37, 13]

| `start` | Items scanned | `smallestIndex` at the end | Swap | Array afterwards |
|---|---|---|---|---|
| 0 | 10, 14, 37, 13 | 1 (value 10) | slots 0 and 1 | 10 29 14 37 13 |
| 1 | 14, 37, 13 | 4 (value 13) | slots 1 and 4 | 10 13 14 37 29 |
| 2 | 37, 29 | 2 (stays) | none | 10 13 14 37 29 |
| 3 | 29 | 4 (value 29) | slots 3 and 4 | 10 13 14 29 37 |

Comparisons: `4 + 3 + 2 + 1 = 10`. Swaps: 3. Inside step 1 the candidate starts as 29 (at place 1), becomes 14 (place 2) and then 13 (place 4), so `smallestIndex` changes twice before the swap.

### Dry run 3: Insertion sort on [12, 11, 13, 5, 6]

| `next` | `value` | Shifts (left neighbours bigger) | Place | Array afterwards | Comparisons |
|---|---|---|---|---|---|
| 1 | 11 | 12 | slot 0 | 11 12 13 5 6 | 1 |
| 2 | 13 | none (12 is not bigger) | slot 2 | 11 12 13 5 6 | 1 |
| 3 | 5 | 13, 12, 11 | slot 0 | 5 11 12 13 6 | 3 (the front stops the loop) |
| 4 | 6 | 13, 12, 11 (5 is not bigger) | slot 1 | 5 6 11 12 13 | 4 |

Total comparisons `1 + 1 + 3 + 4 = 9`, shifts `1 + 0 + 3 + 3 = 7`.

## G. Common mistakes

### Mistake 1: A swap without a spare

**What you will see.** The array gets a repeated value and loses another.

```js
function swapBroken(items, i, j) {
  items[i] = items[j];
  items[j] = items[i]; // wrong: items[i] already holds the new value
}

const letters = ['a', 'b', 'c'];
swapBroken(letters, 0, 2);
console.log(letters.join(' '));
```

```output
c b c
```

**Why it happens.** The first line overwrites `'a'`. The second line copies the new value back, so both slots hold `'c'`.

**How to fix it.** Park the first value: `const spare = items[i];`, then `items[i] = items[j];`, then `items[j] = spare;`.

### Mistake 2: Running one slot past the end

**What you will see.** A crash, but only when items have fields.

```js
function bubbleSortByPrice(products) {
  for (let pass = 0; pass < products.length - 1; pass++) {
    for (let index = 0; index < products.length; index++) { // wrong: the last slot has no right-hand neighbour
      if (products[index].price > products[index + 1].price) {
        const spare = products[index];
        products[index] = products[index + 1];
        products[index + 1] = spare;
      }
    }
  }
  return products;
}

try {
  bubbleSortByPrice([{ price: 5 }, { price: 3 }, { price: 9 }]);
} catch (error) {
  console.log('crash:', error.message);
}
```

```output
crash: Cannot read properties of undefined (reading 'price')
```

**Why it happens.** At the last index, `products[index + 1]` is `undefined`. With plain numbers the comparison `5 > undefined` is just `false`, so the bug hides. Reading a field of `undefined` crashes.

**How to fix it.** Stop the inner loop at `products.length - 1 - pass`.

### Mistake 3: Starting the smallest-so-far in the wrong place

**What you will see.** The array is not sorted, and sometimes goes back to where it started.

```js
function selectionSortWrongStart(items) {
  for (let start = 0; start < items.length - 1; start++) {
    let smallestIndex = 0; // wrong: should be start
    for (let index = start + 1; index < items.length; index++) {
      if (items[index] < items[smallestIndex]) {
        smallestIndex = index;
      }
    }
    const spare = items[start];
    items[start] = items[smallestIndex];
    items[smallestIndex] = spare;
  }
  return items;
}

console.log(selectionSortWrongStart([3, 1, 2]).join(' '));
```

```output
3 1 2
```

**Why it happens.** From the second step on, `smallestIndex` still points at place 0, the finished smallest item. Nothing in the waiting part beats it, so the code swaps place `start` with place 0 and undoes the first step.

**How to fix it.** Begin with `let smallestIndex = start;`: the first candidate is the first waiting item.

### Mistake 4: Forgetting to put the card down

**What you will see.** The result has repeated values.

```js
function insertionSortNoPlacement(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    // wrong: the line that puts value into items[slot] is missing
  }
  return items;
}

console.log(insertionSortNoPlacement([3, 1, 2]).join(' '));
```

```output
3 3 3
```

**Why it happens.** Every shift copies an item over the picked-up card's old slot, and nothing ever writes the card back. After the shifts the gap holds a stale copy.

**How to fix it.** After the `while` loop write `items[slot] = value;`, also when no shift happened.

### Mistake 5: Using `>=` and losing stability

**What you will see.** Equal items swap places.

```js
function insertionSortByGrade(people) {
  for (let next = 1; next < people.length; next++) {
    const person = people[next];
    let slot = next;
    while (slot > 0 && people[slot - 1].grade >= person.grade) { // wrong: ">=" moves equal grades past each other
      people[slot] = people[slot - 1];
      slot -= 1;
    }
    people[slot] = person;
  }
  return people;
}

const people = [{ name: 'Ana', grade: 2 }, { name: 'Cy', grade: 2 }, { name: 'Ben', grade: 1 }];
insertionSortByGrade(people);
console.log(people.map((person) => person.name).join(' '));
```

```output
Ben Cy Ana
```

**Why it happens.** With `>=` a card slides past an equal card, so Cy jumps over Ana. The grades are in order, but the tie order is reversed.

**How to fix it.** Use strict `>`, so a card stops in front of an equal one that was already in hand.

### Mistake 6: Forgetting that the sort changes your array

**What you will see.** The original list is sorted too.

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
  return items;
}

const original = [3, 1, 2];
const sortedCopy = insertionSort(original);
console.log('original after sorting:', original.join(' '));
console.log('same array object:', sortedCopy === original);
```

```output
original after sorting: 1 2 3
same array object: true
```

**Why it happens.** The function sorts in place and returns the very array it was given. The name `sortedCopy` is only a second name for it.

**How to fix it.** If the caller still needs the original order, sort a copy: `insertionSort([...original])`.

## H. Guided exercises

### Guided exercise 1: Predict two bubble passes

Take `[3, 9, 4, 1, 7]`. What is the array after pass 1, and how many swaps did that pass make? After pass 2, which places are certainly home?

<details><summary>Check your answer</summary>

Pass 1 compares 3 and 9 (no swap), 9 and 4 (swap), 9 and 1 (swap), 9 and 7 (swap), giving `3 4 1 7 9` with 3 swaps. Pass 2 gives `3 1 4 7 9`. After two passes the last two places, holding 7 and 9, are home. The 1 moves only one slot left per pass.

</details>

### Guided exercise 2: Count shifts without sorting

For `[4, 1, 3, 2]`, count the inversions, then say how many shifts and comparisons insertion sort makes.

<details><summary>Check your answer</summary>

The inversions are 4 and 1, 4 and 3, 4 and 2, and 3 and 2: four, so 4 shifts. The 1 meets 4 (shift) and reaches the front: 1 comparison. The 3 meets 4 (shift), then 1 (stop): 2. The 2 meets 4 (shift), 3 (shift), then 1 (stop): 3. Total 6 comparisons, which is the 4 shifts plus 2 stopping comparisons.

</details>

### Guided exercise 3: Choose a sort

Choose bubble with early exit, selection or insertion. (a) A 2,000-item log that is sorted except for its last 3 entries. (b) Moving an item costs far more than comparing two items. (c) Records with equal keys must keep their order.

<details><summary>Check your answer</summary>

(a) Insertion sort: the sorted part costs about one comparison per item, and the three newcomers slide a short way. (b) Selection sort: at most `n - 1` swaps. (c) Insertion sort (or bubble): both are stable with a strict comparison.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems about the three sorts: single passes and traces, full sorts in both directions, counting comparisons, swaps and shifts, early exit, stability, strings and records by key, partial passes, inserting into a sorted prefix, nearly sorted input and comparing the three. Each has a full solution with a dry run, and none uses the built-in sorting method.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, tracing each by hand on a small array first.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write down the expected comparison or swap count before you run the code.
4. For 31 to 40, test an empty array, a one-item array and an array of equal items first.
5. Treat 41 to 50 as design practice: say aloud which sort fits and why.

## J. Mastery checklist

- [ ] I can write bubble, selection and insertion sort from memory, in place, and test them on empty, one-item, sorted, reversed and duplicate-filled arrays.
- [ ] I can state the invariant of each sort: what is true about the finished part after each round.
- [ ] I can add early exit and a shrinking inner range to bubble sort and say what each saves.
- [ ] I can count comparisons, swaps and shifts by hand and explain why selection sort always makes `n(n-1)/2` comparisons.
- [ ] I can explain what an inversion is and why bubble swaps and insertion shifts equal the number of inversions.
- [ ] I can say which of the three sorts are stable, show where selection sort is not, and fix a `>=` bug.
- [ ] I can sort descending, by a key and by text, with and without ignoring case, and stop after `k` rounds.
- [ ] I can choose a sort for a situation and say what `n` means in its cost.

## K. Revision

### Recap

Bubble, selection and insertion sort rearrange an array in place with O(1) extra space and O(n²) worst-case time. Bubble sort swaps neighbours: after `p` passes the `p` biggest items are home at the right end, and a pass with no swap proves the array sorted. Selection sort swaps the smallest waiting item to the front: always `n(n-1)/2` comparisons, at most `n - 1` swaps, not stable. Insertion sort slides each new item into the sorted part: its shifts equal the number of inversions, so it is quick on nearly sorted data, and it is stable. A strict comparison keeps ties in order, and a comparator lets one sort handle numbers, words and records.

### Rules to remember

- Swap with a spare variable. Shift with the picked-up value saved first, and put it down at the end.
- Bubble: the inner loop stops at `items.length - 1 - pass`. Selection: `smallestIndex` starts at `start`. Insertion: `next` starts at `1`.
- Count a comparison once per tested pair, before the test.
- Bubble swaps and insertion shifts equal the number of inversions. Selection makes `n(n-1)/2` comparisons whatever the order.
- Use strict `>` to keep bubble and insertion stable. Plain selection sort is not stable.
- Text sorts by character code (capitals first) and `'10' < '9'` is true. Use `a - b` for numbers only.
- Sorting in place changes the caller's array: copy first when you need the original.

### Self-test

1. How many comparisons does plain bubble sort (shrinking range, no early exit) make on 6 items? How many does the early-exit version make on a sorted array of 6?

<details><summary>Answer</summary>

Plain: `5 + 4 + 3 + 2 + 1 = 15` whatever the order. Early exit on a sorted array: one pass of 5 comparisons with no swap, then it stops.

</details>

2. After 3 passes of bubble sort on 10 items, what do you know for certain?

<details><summary>Answer</summary>

The last 3 places hold the 3 biggest items in their final order. The first 7 places are not necessarily sorted.

</details>

3. Why is selection sort not stable? Give a tiny example.

<details><summary>Answer</summary>

Its swap can jump an item over an equal one. For `[2a, 2b, 1]` the first step swaps 1 with 2a, giving `[1, 2b, 2a]`: the equal items traded places.

</details>

4. An array has 7 inversions. How many swaps does bubble sort make, and how many shifts does insertion sort make?

<details><summary>Answer</summary>

Exactly 7 of each. Every swap or shift removes exactly one inversion, and a sorted array has none.

</details>

5. A list of 1,000 items is sorted except that its last item is the smallest of all. Which of the three sorts makes the fewest comparisons, and about how many?

<details><summary>Answer</summary>

Insertion sort: 998 comparisons for the sorted part, then 999 as the last item slides to the front, about 2,000 in total. Selection sort makes 499,500, and early-exit bubble sort needs about 1,000 passes because the small item moves one slot left per pass.

</details>

**Previous:** [Binary Search Variations and Boundary Handling](../03-binary-search-variations/lesson.md) · **Next:** [Merge Sort](../05-merge-sort/lesson.md)
