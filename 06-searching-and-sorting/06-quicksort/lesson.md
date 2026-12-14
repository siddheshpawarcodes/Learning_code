# Quicksort and Partitioning

> **Phase 6 · Topic 6 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Merge Sort](../05-merge-sort/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Merge sort pays for its work when merging. Quicksort turns this around: it does the hard work while splitting, and nothing when the pieces come back together. The splitting step is called **partitioning**, and it is one of the most reused ideas in the subject.

- **Sorting in place.** Quicksort rearranges the array it is given, with no second array. It is among the fastest comparison sorts in practice, and many library sorts are built on it.
- **Finding without sorting.** For the median, a percentile or the `k` cheapest items you do not need a sorted list. **Quickselect** reuses one partition.
- **Rearranging by a rule.** "Negatives before positives" is a partition. Later patterns reuse the same walks.
- **A lesson in worst cases.** Quicksort is fast on average and slow on unlucky input, such as equal items. Seeing why, and counting it, is practice in reading Big O honestly.

Sorting with the built-in method is fine in real projects. Here you build the engine by hand, so **no solution in this topic may call the built-in sorting method.**

## B. Prerequisites

You should already be comfortable with:

- Divide and conquer, and sorting two halves separately: [Merge Sort](../05-merge-sort/lesson.md).
- Swapping two slots, counting comparisons and "in place": [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md).
- Recursion, base cases and the call stack: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Changing an array through a reference, and copying it first: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Reading O(n log n) and O(n²), and analysing a recursion: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).
- Tracing code with a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 The idea: one reference item, two sides

A teacher must line up nine students by height. She picks one student, Sam, as the **pivot** (a hinge that everyone else turns around). Everyone shorter stands to Sam's left, everyone taller to the right, and Sam stands between. Neither side is in order yet.

Sam is now in his **final place**: nobody on the left will ever need to stand on the right. The problem has shrunk into two smaller problems of the same kind. The teacher picks a pivot in each group and splits again. A group of one student or none needs nothing. When every group is finished, the line is sorted.

That is the whole algorithm. The step that creates the two sides is a **partition**, and the repeating is **recursion**. Unlike merge sort, quicksort splits by value, so when both sides are sorted the whole array is sorted with no merging: everything on the left is already at most everything on the right.

### C.2 What a partition promises

A **range** is the stretch of the array from index `low` to index `high`, both included, written `items[low..high]`. Partitioning a range rearranges **only that range** like this:

```text
items[low .. p-1]   items[p]    items[p+1 .. high]
 not bigger than    the pivot    not smaller than
   the pivot        (home)         the pivot
```

The pivot sits at index `p`, its final place in the sorted array. The sides are separated, not sorted. The partition returns `p` so the caller knows where to cut, and because the pivot is home, it is left out of later ranges, which is why the recursion always gets smaller.

### C.3 Lomuto partition

There are two classic partitions. The first, by Nico Lomuto, is the easier to understand. The last item of the range is the pivot.

```text
pivot = items[high]
boundary = low                       (the next slot for an item smaller than the pivot)
for scan from low to high - 1:
    if items[scan] < pivot:
        swap items[scan] with items[boundary]
        boundary = boundary + 1
swap items[boundary] with items[high]    (put the pivot home)
return boundary
```

Picture three zones. `items[low .. boundary-1]` holds items known to be smaller than the pivot, `items[boundary .. scan-1]` items known to be at least as big, and `items[scan .. high-1]` items not yet looked at. When `scan` meets a small item, swapping it with `items[boundary]` pushes the first big item one slot right and grows the small zone. These facts stay true after every step, so they are the **invariant** (true on every round of the loop). When the scan ends, swapping the pivot with `items[boundary]` puts it between the zones, and the item sent to the end is a big one, so the right side stays valid.

Cost: the pivot is compared with every other item once, so `m` items cost `m - 1` comparisons and at most `m` swaps, with O(1) auxiliary (extra) space.

### C.4 Recursive quicksort in place

```text
quickSort(items, low, high):
    if low >= high: return           (0 or 1 items: already sorted)
    p = partition(items, low, high)
    quickSort(items, low, p - 1)
    quickSort(items, p + 1, high)
```

The base case is `>=`, not `===`, because a range can be **empty**: when the pivot lands at `low`, the left call is `quickSort(items, low, low - 1)`. Both calls leave `p` out, which is how each one shrinks. The result is sorted by induction in plain words: ranges of 0 or 1 items are sorted, and a partition followed by two sorted sides is sorted. A wrapper starts with `low = 0` and `high = items.length - 1`.

### C.5 Hoare partition

The second classic partition, by Tony Hoare (the inventor of quicksort), walks two pointers towards each other from outside the range.

```text
pivot = the middle item's value
left = low - 1, right = high + 1
repeat:
    move left  right until items[left]  >= pivot     (an item that belongs on the right)
    move right left  until items[right] <= pivot     (an item that belongs on the left)
    if left >= right: return right
    swap items[left] with items[right]
```

Each swap fixes two wrongly placed items at once, so Hoare usually swaps less than Lomuto. Three differences matter:

1. The pivot is **not** put in a final place. The partition returns a **split index** `right`: `low..right` holds items at most the pivot, and `right+1..high` items at least the pivot.
2. So the recursion is `quickSort(low, right)` and `quickSort(right + 1, high)`. The split index stays in the left call.
3. The pivot must not be the last item (mistake 4). The middle item works, with `Math.floor`.

The loop is written `while (true)` and stops through its `return`; the pointers always move inward, so it does end. With many equal items both pointers stop on equal items and swap them. That looks wasteful but splits the range near its middle, which is what you want.

### C.6 Choosing the pivot

The pivot decides how even the split is. A **balanced** split halves the range. A **lopsided** one leaves a side empty or tiny.

| Pivot rule | Good when | Bad when |
|---|---|---|
| First or last item | The data is jumbled | The data is already sorted or reversed |
| Middle item | Sorted, reversed or jumbled data | An order crafted against it |
| **Median of three** (median of first, middle, last) | Almost always, for two or three extra comparisons | Rare crafted orders |
| **Pseudo-random** index | Any fixed input: none is always unlucky | You need identical timing every run |

A **pseudo-random** number comes from a formula: the same starting number (the **seed**) always gives the same sequence, so tests stay repeatable (Example 4). To use a pivot that is not the last item with the Lomuto code, swap it with `items[high]` first.

### C.7 Counting the cost

Count one **comparison** per test of an item against the pivot, and let `n` be the number of items.

- **Balanced splits.** Each level of the recursion tree costs about `n` comparisons in total, and halving gives about `log₂ n` levels: O(n log n).
- **Lopsided splits.** If every pivot is the smallest or biggest of its range, the ranges have sizes `n - 1, n - 2, ..., 1`, so the comparisons add up to `n(n - 1) / 2`: O(n²). The recursion is also `n - 1` calls deep. With a first or last pivot, sorted, reversed and all-equal arrays all do this (36 comparisons for `n = 9`, Example 2).
- **Average.** For random orders the average is about `1.4 n log₂ n` comparisons: still O(n log n).

The extra space is the call stack: about `log₂ n` nested calls when balanced and `n - 1` in the worst case (problem 42 keeps it small by recursing into the smaller side and looping on the bigger one). Quicksort is **not stable**: equal items may change order, because a partition swaps across long distances. So choose merge sort when equal keys must keep their order or when you need a guaranteed O(n log n) limit. Real engines differ, so these are shapes of growth, not stopwatch times.

### C.8 Duplicates and the three-way partition

With strict `<`, the Lomuto loop sends every item equal to the pivot to the right of the boundary. An array of equal items therefore splits as "nothing on the left, everything else on the right": the worst case, although the array is already sorted.

The cure is the **three-way partition**, called the Dutch national flag problem because it sorts into three bands like a flag's stripes. It keeps three markers:

```text
items[low .. lessEnd-1]           smaller than the pivot
items[lessEnd .. scan-1]          equal to the pivot
items[scan .. greaterStart]       not looked at yet
items[greaterStart+1 .. high]     bigger than the pivot
```

Look at `items[scan]`. If it is smaller, swap it with `items[lessEnd]` and move both `lessEnd` and `scan` forward. If it is equal, move `scan` forward. If it is bigger, swap it with `items[greaterStart]` and move `greaterStart` back, **but leave `scan` where it is**, because the item that arrived has not been looked at. The loop runs while `scan <= greaterStart`. Afterwards `items[lessEnd..greaterStart]` all equal the pivot and are home, so the recursion only handles the two outer bands. A block of equal items costs one pass: an array of equal items is sorted in O(n).

### C.9 Quickselect: the kth smallest without sorting

Suppose you want the third smallest of a million scores. Partition once. The pivot lands at `p`. Compare the wanted place with `p`: if equal, the pivot is the answer; if smaller, continue on the left side; if bigger, continue on the right. Unlike quicksort, **only one side** is visited. This is **quickselect**.

A **place** counts from zero: place 0 is the smallest and place `n - 1` the biggest. The `k`-th smallest in everyday counting is place `k - 1`; the `k`-th largest is place `n - k`. With balanced splits the visited ranges have sizes about `n, n/2, n/4, ...`, adding to about `2n`: **average O(n)**. With lopsided splits it is O(n²). Quickselect also **rearranges** the array it works on.

### C.10 Partition-only problems

Many tasks need one partition and no recursion: evens first, negatives before positives, passes before fails. They reuse the same two loops with another test instead of `items[scan] < pivot`, in O(n) time and O(1) extra space. They are not stable. Keeping the order needs a second array (problem 23).

## D. Syntax and rules

Nothing new in JavaScript: quicksort is loops, swaps and two recursive calls.

**Template 1: swap with a spare.**

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}
```

**Template 2: Lomuto partition of `items[low..high]`.**

```js
function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
  }
  swap(items, boundary, high);
  return boundary;
}
```

**Template 3: recursive quicksort.** `if (low >= high) return;`, then the partition, then calls on `low..p-1` and `p+1..high`. Default parameters, `quickSort(items, low = 0, high = items.length - 1)`, let a caller pass just the array.

**Template 4: Hoare partition.** Two `do ... while` loops (they move first and test afterwards, which "start outside the range" needs), `if (left >= right) return right;`, then a swap. Recurse on `low..right` and `right+1..high`.

**Template 5: three-way partition.** Markers `lessEnd`, `scan`, `greaterStart` and `while (scan <= greaterStart)` with three branches. Only the "bigger" branch leaves `scan` alone.

**Template 6: counters.** `comparisons += 1;` right before each item-against-pivot test.

Rules, with their reasons:

1. **Both ends are included.** `high` is the last index of the range, not one past it.
2. **Lomuto leaves the pivot out of the recursion** (`p - 1`, `p + 1`). **Hoare keeps the split index in** (`right`, `right + 1`). Mixing them loops forever or skips items.
3. **Base case `low >= high`**, to cover empty ranges too.
4. **Use strict `<` and `>`** against the pivot so equal items are not moved needlessly.
5. **Quicksort changes the caller's array.** Copy first with `[...items]` when the original is needed.
6. **Keep test arrays modest.** A worst-case run is as deep as the array is long, and the engine allows only about ten thousand nested calls.
7. **Test the edges:** empty, one item, two items, sorted, reversed, all equal.

## E. Code examples

### Example 1: One Lomuto partition, step by step

**The problem in words.** Partition `[7, 2, 9, 4, 3, 8, 5]` around its last item and watch the small zone grow.

**The plan.**

```text
pivot = last item; boundary = 0
for each scan before the last item: if it is smaller than the pivot, swap it to the boundary and move the boundary
finally swap the pivot to the boundary
```

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function partitionShown(items) {
  const high = items.length - 1;
  const pivot = items[high];
  let boundary = 0;
  console.log('pivot = ' + pivot);
  for (let scan = 0; scan < high; scan++) {
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
    console.log('scan ' + scan + ', boundary ' + boundary + ': ' + items.join(' '));
  }
  swap(items, boundary, high);
  console.log('pivot placed at ' + boundary + ': ' + items.join(' '));
  return boundary;
}

const numbers = [7, 2, 9, 4, 3, 8, 5];
const home = partitionShown(numbers);
console.log('smaller on the left: ' + numbers.slice(0, home).join(' '));
console.log('bigger on the right: ' + numbers.slice(home + 1).join(' '));
```

```output
pivot = 5
scan 0, boundary 0: 7 2 9 4 3 8 5
scan 1, boundary 1: 2 7 9 4 3 8 5
scan 2, boundary 1: 2 7 9 4 3 8 5
scan 3, boundary 2: 2 4 9 7 3 8 5
scan 4, boundary 3: 2 4 3 7 9 8 5
scan 5, boundary 3: 2 4 3 7 9 8 5
pivot placed at 3: 2 4 3 5 9 8 7
smaller on the left: 2 4 3
bigger on the right: 9 8 7
```

**Line by line.**

1. `const pivot = items[high];` copies the last value. `boundary` starts at `0`: no small item exists yet.
2. At `scan 0` the 7 is not smaller than 5, so nothing moves. At `scan 1` the 2 is smaller, so it swaps with `items[0]`, pushing the 7 one slot right, and `boundary` becomes 1. Scans 3 and 4 do the same for 4 and 3.
3. The last swap puts the pivot at index 3, between `2 4 3` and `9 8 7`. The sides are separated, not sorted. The function returns 3.

### Example 2: Recursive quicksort, and quickselect on the same partition

**The problem in words.** Sort in place by partitioning and recursing, reporting comparisons and the deepest nesting of calls. Then reuse the partition to find the third smallest by visiting one side only.

**The plan.**

```text
quickSort(low, high): stop if low >= high; p = partition; quickSort(low, p - 1); quickSort(p + 1, high)
quickSelect(place): p = partition; if place === p we are done, otherwise continue on the side that holds place
```

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function lomutoPartition(items, low, high, stats) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    stats.comparisons += 1;
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
  }
  swap(items, boundary, high);
  return boundary;
}

function quickSort(items, low, high, stats, depth) {
  if (low >= high) {
    return;
  }
  stats.depth = Math.max(stats.depth, depth);
  const pivotIndex = lomutoPartition(items, low, high, stats);
  quickSort(items, low, pivotIndex - 1, stats, depth + 1);
  quickSort(items, pivotIndex + 1, high, stats, depth + 1);
}

function sortAndReport(label, items) {
  const stats = { comparisons: 0, depth: 0 };
  quickSort(items, 0, items.length - 1, stats, 1);
  console.log(label + ': ' + JSON.stringify(items) + ', ' + stats.comparisons + ' comparisons, depth ' + stats.depth);
}

sortAndReport('jumbled', [9, 4, 7, 1, 8, 2, 6, 3, 5]);
sortAndReport('sorted', [1, 2, 3, 4, 5, 6, 7, 8, 9]);
sortAndReport('reversed', [9, 8, 7, 6, 5, 4, 3, 2, 1]);
sortAndReport('all equal', [4, 4, 4, 4, 4, 4, 4, 4, 4]);
sortAndReport('empty', []);

function quickSelect(items, place, low, high, stats) {
  if (low === high) {
    return items[low];
  }
  const pivotIndex = lomutoPartition(items, low, high, stats);
  if (place === pivotIndex) {
    return items[pivotIndex];
  }
  if (place < pivotIndex) {
    return quickSelect(items, place, low, pivotIndex - 1, stats);
  }
  return quickSelect(items, place, pivotIndex + 1, high, stats);
}

const scores = [9, 4, 7, 1, 8, 2, 6];
const stats = { comparisons: 0 };
console.log('place 2 of ' + scores.join(' ') + ' is ' + quickSelect(scores, 2, 0, 6, stats) + ' after ' + stats.comparisons + ' comparisons');
```

```output
jumbled: [1,2,3,4,5,6,7,8,9], 16 comparisons, depth 3
sorted: [1,2,3,4,5,6,7,8,9], 36 comparisons, depth 8
reversed: [1,2,3,4,5,6,7,8,9], 36 comparisons, depth 8
all equal: [4,4,4,4,4,4,4,4,4], 36 comparisons, depth 8
empty: [], 0 comparisons, depth 0
place 2 of 9 4 7 1 8 2 6 is 4 after 8 comparisons
```

**Line by line.**

1. `quickSort` returns at once for 0 or 1 items. `depth` rises by one with each nested call that does real work.
2. The jumbled array splits well: 16 comparisons, 3 levels. Sorted, reversed and all-equal arrays each cost 36, which is `9 * 8 / 2`, at depth 8: the last item is always the biggest, the smallest or tied with everything, so every split is lopsided.
3. `quickSelect` stops when the pivot lands on the wanted place. The sorted scores are `1 2 4 6 7 8 9`, so place 2 (counting from 0) holds 4.

### Example 3: The Hoare partition

**The problem in words.** Partition `[6, 2, 9, 5, 8, 1, 7]` with two pointers walking inward, then see how Hoare treats equal items.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function hoarePartition(items, low, high, stats) {
  const pivot = items[Math.floor((low + high) / 2)];
  let left = low - 1;
  let right = high + 1;
  while (true) {
    do {
      left += 1;
      stats.comparisons += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
      stats.comparisons += 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    swap(items, left, right);
    if (stats.show) {
      console.log('swap slots ' + left + ' and ' + right + ': ' + items.join(' '));
    }
  }
}

function quickSortHoare(items, low, high, stats) {
  if (low >= high) {
    return;
  }
  const splitIndex = hoarePartition(items, low, high, stats);
  quickSortHoare(items, low, splitIndex, stats);
  quickSortHoare(items, splitIndex + 1, high, stats);
}

const numbers = [6, 2, 9, 5, 8, 1, 7];
const splitIndex = hoarePartition(numbers, 0, 6, { comparisons: 0, show: true });
console.log('pivot was 5, split after index ' + splitIndex);
console.log('left part: ' + numbers.slice(0, splitIndex + 1).join(' '));
console.log('right part: ' + numbers.slice(splitIndex + 1).join(' '));

const equalItems = new Array(63).fill(4);
const equalStats = { comparisons: 0, show: false };
quickSortHoare(equalItems, 0, 62, equalStats);
console.log('63 equal items: Hoare used ' + equalStats.comparisons + ' comparisons; Lomuto needs ' + (63 * 62) / 2);
```

```output
swap slots 0 and 5: 1 2 9 5 8 6 7
swap slots 2 and 3: 1 2 5 9 8 6 7
pivot was 5, split after index 2
left part: 1 2 5
right part: 9 8 6 7
63 equal items: Hoare used 496 comparisons; Lomuto needs 1953
```

**Line by line.**

1. The pivot value is the middle item, `numbers[3]`, which is 5. `left` starts one slot before the range and `right` one slot after.
2. `left` stops at index 0 (6 is not smaller than 5) and `right` at index 5 (1 is not bigger than 5). They have not crossed, so slots 0 and 5 swap. Next they stop at indexes 2 and 3 and swap again.
3. Then `left` stops at 3 and `right` at 2: they crossed, so the function returns `right`, which is 2. Indexes 0 to 2 hold items at most 5, and indexes 3 to 6 items at least 5. The pivot value moved during the swaps, so it is not at a final place, and the split index stays in the left call.
4. On 63 equal items both pointers stop on every item and swap, which cuts each range at its middle. Lomuto makes the same input a worst case: `63 * 62 / 2 = 1953`.

### Example 4: Pivot rules on three input shapes

**The problem in words.** Count Lomuto comparisons for five pivot rules on a sorted, a reversed and a jumbled array of 15 items. Each chosen pivot is swapped to the end first.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function makeSeededNumbers(seed) {
  let state = seed;
  return function nextBelow(limit) {
    state = (state * 16807) % 2147483647;
    return state % limit;
  };
}

function indexOfMedian(items, low, high) {
  const middle = Math.floor((low + high) / 2);
  const a = items[low];
  const b = items[middle];
  const c = items[high];
  if ((a <= b && b <= c) || (c <= b && b <= a)) {
    return middle;
  }
  if ((b <= a && a <= c) || (c <= a && a <= b)) {
    return low;
  }
  return high;
}

function countComparisons(items, choosePivotIndex) {
  let comparisons = 0;
  function sortRange(low, high) {
    if (low >= high) {
      return;
    }
    swap(items, choosePivotIndex(items, low, high), high);
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan++) {
      comparisons += 1;
      if (items[scan] < pivot) {
        swap(items, scan, boundary);
        boundary += 1;
      }
    }
    swap(items, boundary, high);
    sortRange(low, boundary - 1);
    sortRange(boundary + 1, high);
  }
  sortRange(0, items.length - 1);
  return comparisons;
}

const nextBelow = makeSeededNumbers(42);
const rules = [
  ['first item', (items, low) => low],
  ['last item', (items, low, high) => high],
  ['middle item', (items, low, high) => Math.floor((low + high) / 2)],
  ['median of three', indexOfMedian],
  ['seeded random', (items, low, high) => low + nextBelow(high - low + 1)],
];
const shapes = [
  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
  [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
  [8, 3, 12, 1, 15, 6, 10, 4, 14, 2, 9, 13, 5, 11, 7],
];
console.log('rule              sorted reversed jumbled');
for (const [name, rule] of rules) {
  let line = name.padEnd(17);
  for (const data of shapes) {
    line += ' ' + String(countComparisons([...data], rule)).padStart(7);
  }
  console.log(line);
}
```

```output
rule              sorted reversed jumbled
first item            105     105      42
last item             105     105      41
middle item            34      36      40
median of three        34      38      39
seeded random          43      39      42
```

**Line by line.**

1. `makeSeededNumbers(42)` returns a function. Each call multiplies the stored `state` by 16807, keeps the remainder after dividing by 2,147,483,647, and takes that number's remainder to land in `0 .. limit - 1`. The same seed gives the same sequence. The product stays below JavaScript's safe integer limit, so no digits are lost.
2. `indexOfMedian` returns the index of the middle value among the three candidates. `countComparisons` swaps the chosen pivot to `high`, then runs the unchanged Lomuto loop.
3. First and last item cost `15 * 14 / 2 = 105` on both ordered shapes. The middle item and the median of three cost 34: each pivot is the true middle value, so the partitions cost 14, 6, 6, 2, 2, 2, 2 comparisons.
4. On the jumbled array all five rules land between 39 and 42. Pivot rules matter for the unlucky shapes, not the average one.

### Example 5: Duplicates and the three-way partition

**The problem in words.** Partition `[3, 1, 3, 2, 3, 5, 1, 3, 4]` into smaller, equal and bigger than 3 in one pass. Then sort arrays with many equal items using the three-way quicksort.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function threeWayPartition(items, low, high, pivot) {
  let lessEnd = low;
  let scan = low;
  let greaterStart = high;
  while (scan <= greaterStart) {
    if (items[scan] < pivot) {
      swap(items, lessEnd, scan);
      lessEnd += 1;
      scan += 1;
    } else if (items[scan] > pivot) {
      swap(items, scan, greaterStart);
      greaterStart -= 1;
    } else {
      scan += 1;
    }
  }
  return { lessEnd, greaterStart };
}

function quickSortThreeWay(items, low, high, stats) {
  if (low >= high) {
    return;
  }
  const pivot = items[high];
  stats.looks += high - low + 1;
  const { lessEnd, greaterStart } = threeWayPartition(items, low, high, pivot);
  quickSortThreeWay(items, low, lessEnd - 1, stats);
  quickSortThreeWay(items, greaterStart + 1, high, stats);
}

const flag = [3, 1, 3, 2, 3, 5, 1, 3, 4];
const bands = threeWayPartition(flag, 0, flag.length - 1, 3);
console.log(flag.join(' '));
console.log('smaller: ' + flag.slice(0, bands.lessEnd).join(' '));
console.log('equal:   ' + flag.slice(bands.lessEnd, bands.greaterStart + 1).join(' '));
console.log('bigger:  ' + flag.slice(bands.greaterStart + 1).join(' '));

const same = new Array(12).fill(7);
const sameStats = { looks: 0 };
quickSortThreeWay(same, 0, 11, sameStats);
console.log('12 equal items: ' + sameStats.looks + ' looks');
```

```output
1 2 1 3 3 3 3 4 5
smaller: 1 2 1
equal:   3 3 3 3
bigger:  4 5
12 equal items: 12 looks
```

**Line by line.**

1. A smaller item swaps with the first equal item (at `lessEnd`) and both markers advance. An equal item only advances `scan`. A bigger item swaps with `items[greaterStart]` and that marker moves back, while `scan` stays because the arriving item is untested.
2. After the loop `lessEnd` is 3 and `greaterStart` is 6, so the four 3s occupy indexes 3 to 6, home for good.
3. `stats.looks` counts each item examined against the pivot, the pivot's own slot included. Twelve equal items finish in one partition: 12 looks, against `12 * 11 / 2 = 66` comparisons for Lomuto.

## F. Manual dry runs

### Dry run 1: The recursion on [4, 2, 6, 1, 3, 5]

| Call | Range | Pivot | Pivot ends at | Array afterwards | Next calls |
|---|---|---|---|---|---|
| 1 | 0..5 | 5 | 4 | 4 2 1 3 5 6 | 0..3 and 5..5 |
| 2 | 0..3 | 3 | 2 | 2 1 3 4 5 6 | 0..1 and 3..3 |
| 3 | 0..1 | 1 | 0 | 1 2 3 4 5 6 | 0..-1 and 1..1 |
| 4 | 0..-1 | (empty) | | unchanged | none |
| 5 to 7 | 1..1, 3..3, 5..5 | (one item) | | unchanged | none |

Call 4 is an empty range, which is why the base case is `low >= high`. After call 3 the array is sorted; the remaining calls only confirm that single items need nothing.

### Dry run 2: Three-way partition of [3, 1, 3, 2, 5, 3, 4] around 3

`lessEnd` and `scan` start at 0, `greaterStart` at 6.

| Step | `items[scan]` | Action | `lessEnd` | `scan` | `greaterStart` | Array afterwards |
|---|---|---|---|---|---|---|
| 1 | 3 | equal: `scan` moves | 0 | 1 | 6 | 3 1 3 2 5 3 4 |
| 2 | 1 | smaller: swap with slot 0 | 1 | 2 | 6 | 1 3 3 2 5 3 4 |
| 3 | 3 | equal: `scan` moves | 1 | 3 | 6 | 1 3 3 2 5 3 4 |
| 4 | 2 | smaller: swap with slot 1 | 2 | 4 | 6 | 1 2 3 3 5 3 4 |
| 5 | 5 | bigger: swap with slot 6 | 2 | 4 | 5 | 1 2 3 3 4 3 5 |
| 6 | 4 | bigger: swap with slot 5 | 2 | 4 | 4 | 1 2 3 3 3 4 5 |
| 7 | 3 | equal: `scan` moves | 2 | 5 | 4 | 1 2 3 3 3 4 5 |

After step 7, `scan` (5) is past `greaterStart` (4) and the loop stops: slots 0 to 1 are smaller, slots 2 to 4 are the three 3s, slots 5 to 6 are bigger. In steps 5 and 6 `scan` stayed put, because the swapped-in item still had to be examined.

## G. Common mistakes

### Mistake 1: Forgetting to put the pivot home

**What you will see.** The result is not sorted, with no error message.

```js
function partitionNoFinalSwap(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  return boundary; // wrong: the pivot is still sitting at items[high]
}

function quickSortBroken(items, low, high) {
  if (low >= high) {
    return items;
  }
  const pivotIndex = partitionNoFinalSwap(items, low, high);
  quickSortBroken(items, low, pivotIndex - 1);
  quickSortBroken(items, pivotIndex + 1, high);
  return items;
}

console.log(quickSortBroken([3, 1, 2], 0, 2).join(' '));
```

```output
1 3 2
```

**Why it happens.** The pivot 2 stays at the end, yet the function claims index 1 is its home and treats the 3 there as finished.

**How to fix it.** After the loop, `swap(items, boundary, high);` and then `return boundary;`.

### Mistake 2: Keeping the pivot inside a recursive call (Lomuto)

**What you will see.** `RangeError: Maximum call stack size exceeded`.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
  }
  swap(items, boundary, high);
  return boundary;
}

function quickSortKeepsPivot(items, low, high) {
  if (low >= high) {
    return items;
  }
  const pivotIndex = lomutoPartition(items, low, high);
  quickSortKeepsPivot(items, low, pivotIndex); // wrong: should be pivotIndex - 1
  quickSortKeepsPivot(items, pivotIndex + 1, high);
  return items;
}

try {
  quickSortKeepsPivot([2, 1, 3], 0, 2);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}
```

```output
RangeError: Maximum call stack size exceeded
```

**Why it happens.** When the pivot is the biggest item it lands at `high`, and the left call gets the same range again. The range never shrinks, so calls pile up until the engine stops them.

**How to fix it.** Lomuto's pivot is home, so the left call is `low..pivotIndex - 1`.

### Mistake 3: A base case that misses empty ranges

**What you will see.** The same `RangeError`.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
  }
  swap(items, boundary, high);
  return boundary;
}

function quickSortEqualsBase(items, low, high) {
  if (low === high) { // wrong: an empty range has high < low
    return items;
  }
  const pivotIndex = lomutoPartition(items, low, high);
  quickSortEqualsBase(items, low, pivotIndex - 1);
  quickSortEqualsBase(items, pivotIndex + 1, high);
  return items;
}

try {
  quickSortEqualsBase([1, 2, 3], 0, 2);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}
```

```output
RangeError: Maximum call stack size exceeded
```

**Why it happens.** The pivot 3 lands at index 2, so the right call is `(items, 3, 2)`. Here `low === high` is false, so the function partitions a range that does not exist and keeps going.

**How to fix it.** Use `if (low >= high) return items;`.

### Mistake 4: Hoare partition with the last item as pivot

**What you will see.** The same `RangeError` on a tiny array.

```js
function hoareLastPivot(items, low, high) {
  const pivot = items[high]; // wrong for Hoare: use the middle (or first) item
  let left = low - 1;
  let right = high + 1;
  while (true) {
    do {
      left += 1;
    } while (items[left] < pivot);
    do {
      right -= 1;
    } while (items[right] > pivot);
    if (left >= right) {
      return right;
    }
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
  }
}

function quickSortHoareBroken(items, low, high) {
  if (low >= high) {
    return items;
  }
  const splitIndex = hoareLastPivot(items, low, high);
  quickSortHoareBroken(items, low, splitIndex);
  quickSortHoareBroken(items, splitIndex + 1, high);
  return items;
}

try {
  quickSortHoareBroken([1, 2], 0, 1);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}
```

```output
RangeError: Maximum call stack size exceeded
```

**Why it happens.** For `[1, 2]` the pivot is 2, both pointers stop at index 1, and the function returns 1. The left call is `0..1` again, so there is no progress.

**How to fix it.** Choose the middle item with `Math.floor((low + high) / 2)`, or the first item.

### Mistake 5: The Lomuto loop on many equal items

**What you will see.** Correct answers that are slow.

```js
let comparisons = 0;

function lomutoCounted(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    comparisons += 1;
    if (items[scan] < pivot) {
      const spare = items[scan];
      items[scan] = items[boundary];
      items[boundary] = spare;
      boundary += 1;
    }
  }
  const spare = items[boundary];
  items[boundary] = items[high];
  items[high] = spare;
  return boundary;
}

function quickSortCounted(items, low, high) {
  if (low >= high) {
    return;
  }
  const pivotIndex = lomutoCounted(items, low, high);
  quickSortCounted(items, low, pivotIndex - 1);
  quickSortCounted(items, pivotIndex + 1, high);
}

quickSortCounted(new Array(100).fill(7), 0, 99);
console.log(comparisons + ' comparisons for 100 equal items');
```

```output
4950 comparisons for 100 equal items
```

**Why it happens.** No item is smaller than the pivot, so `boundary` never moves and the pivot ends at `low`. The sizes 99, 98, 97, ... add up to `100 * 99 / 2 = 4950`, with 99 nested calls.

**How to fix it.** Use the three-way partition (section C.8) or Hoare's pointers.

### Mistake 6: Counting places from one

**What you will see.** The answer is one position off.

```js
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function lomutoPartition(items, low, high) {
  const pivot = items[high];
  let boundary = low;
  for (let scan = low; scan < high; scan++) {
    if (items[scan] < pivot) {
      swap(items, scan, boundary);
      boundary += 1;
    }
  }
  swap(items, boundary, high);
  return boundary;
}

function quickSelect(items, place, low, high) {
  if (low === high) {
    return items[low];
  }
  const pivotIndex = lomutoPartition(items, low, high);
  if (place === pivotIndex) {
    return items[pivotIndex];
  }
  if (place < pivotIndex) {
    return quickSelect(items, place, low, pivotIndex - 1);
  }
  return quickSelect(items, place, pivotIndex + 1, high);
}

const scores = [50, 20, 40, 10, 30];
console.log('asked for 3, meaning "third smallest": ' + quickSelect([...scores], 3, 0, 4));
console.log('asked for 2: ' + quickSelect([...scores], 2, 0, 4));

```

```output
asked for 3, meaning "third smallest": 40
asked for 2: 30
```

**Why it happens.** The sorted scores are `10 20 30 40 50`. Place 0 is 10, so the third smallest is at place 2. Place 3 is the fourth smallest, 40.

**How to fix it.** Convert at the edge of your function: `place = k - 1` for the `k`-th smallest and `items.length - k` for the `k`-th largest.

## H. Guided exercises

### Guided exercise 1: Predict a partition

Partition `[4, 9, 2, 7, 5, 1, 6]` with Lomuto (last item as pivot). What is the array afterwards, and which index is returned?

<details><summary>Check your answer</summary>

The pivot is 6, `boundary` starts at 0. 4 is smaller (swap with itself), boundary 1. 9 is not. 2 swaps with slot 1: `4 2 9 7 5 1 6`, boundary 2. 7 is not. 5 swaps with slot 2: `4 2 5 7 9 1 6`, boundary 3. 1 swaps with slot 3: `4 2 5 1 9 7 6`, boundary 4. The pivot swaps with slot 4: `4 2 5 1 6 7 9`. The returned index is 4, the count of items smaller than 6.

</details>

### Guided exercise 2: Count the worst case

How many comparisons does Lomuto quicksort (last item as pivot) make on `[1, 2, 3, 4, 5, 6, 7, 8]`, and how deep do the calls go?

<details><summary>Check your answer</summary>

The partitioned ranges have 8, 7, 6, ..., 2 items, and `m` items cost `m - 1` comparisons: `7 + 6 + 5 + 4 + 3 + 2 + 1 = 28`, which is `8 * 7 / 2`. Each pivot is the biggest of its range, so the depth is `n - 1 = 7`. With the middle item as pivot the same input needs only 13 comparisons.

</details>

### Guided exercise 3: Which tool?

Name the best fit among Lomuto quicksort, three-way quicksort, quickselect and merge sort. (a) Sort a list of ages (many equal values) in place. (b) Report the median salary of 2 million employees. (c) Sort records by department so that records of one department keep their earlier order.

<details><summary>Check your answer</summary>

(a) Three-way quicksort: equal ages form a middle band that finishes in one pass. (b) Quickselect for the middle place: average O(n), no full sort. (c) Merge sort: it is stable, and quicksort is not.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: pivot checks, Lomuto and Hoare partitions, the recursion, keyed sorts, counting comparisons and depth, worst cases, pivot rules, duplicates and the three-way partition, quickselect and its uses, partition-only tasks, and larger designs such as an iterative quicksort. Each has a full solution with a dry run and a complexity note. No solution uses the built-in sorting method.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, tracing each partition by hand first.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write down the expected comparison count before you run the code.
4. For 31 to 40, test an empty array, a one-item array and an array of equal items first.
5. Treat 41 to 50 as design practice: say aloud which scheme fits and why.

## J. Mastery checklist

- [ ] I can write the Lomuto partition from memory, return the pivot's final index and say what each zone holds after every step.
- [ ] I can write recursive in-place quicksort with the base case `low >= high` and the correct bounds for both recursive calls.
- [ ] I can write the Hoare partition, say what its return value means and why its recursion keeps that index.
- [ ] I can name the input shapes that trigger the worst case and compute `n(n - 1) / 2` comparisons for them.
- [ ] I can compare the pivot rules (first, last, middle, median of three, seeded random) by measuring comparison counts.
- [ ] I can write the three-way partition and explain why `scan` stays put after a swap with `greaterStart`.
- [ ] I can find the kth smallest or kth largest with quickselect, turning `k` into a zero-based place.
- [ ] I can solve a partition-only task such as evens first or negatives first in one pass with O(1) extra space.
- [ ] I can say why quicksort is not stable and when I would choose merge sort instead.

## K. Revision

### Recap

Quicksort picks a pivot, partitions the range so smaller items are on its left and bigger ones on its right, and sorts the two sides recursively. Lomuto's partition puts the pivot home, so the recursion skips it. Hoare's partition walks two pointers inward and returns a split index that stays in the left call. Balanced splits give O(n log n). Lopsided splits, from sorted data with a first or last pivot or from many equal items with Lomuto, give O(n²). Better pivots and the three-way partition fix both. Quickselect visits one side and finds the kth smallest in average O(n). Quicksort is in place and not stable.

### Rules to remember

- Ranges include both ends. Base case: `low >= high`.
- Lomuto recurses on `low..p-1` and `p+1..high`. Hoare recurses on `low..split` and `split+1..high`, and never uses the last item as pivot.
- One partition of `m` items costs about `m` comparisons. Worst case `n(n - 1) / 2`.
- To use another pivot, swap it to the end, then run the same Lomuto loop. A fixed seed keeps a pseudo-random pivot repeatable.
- In the three-way partition the "bigger" branch swaps with `greaterStart` and leaves `scan` alone.
- The kth smallest is place `k - 1`, the kth largest place `n - k`.
- Quicksort and quickselect change the array they are given. Copy first if the order matters.

### Self-test

1. How many comparisons does one Lomuto partition of 10 items make, and what do you know about the pivot afterwards?

<details><summary>Answer</summary>

Nine, because the pivot is compared with each of the other 9 items once. Afterwards the pivot is at its final sorted place: everything to its left is smaller and everything to its right is not smaller.

</details>

2. Why does Lomuto quicksort recurse on `p - 1` and `p + 1`, while Hoare quicksort recurses on `split` and `split + 1`?

<details><summary>Answer</summary>

Lomuto puts the pivot in its final place, so both calls exclude it, which guarantees the ranges shrink. Hoare does not place the pivot, and the split index belongs to the left part, so leaving it out would lose an item.

</details>

3. Name two input shapes for which Lomuto quicksort with the last item as pivot makes `n(n - 1) / 2` comparisons.

<details><summary>Answer</summary>

A sorted array and a reversed array: every pivot is the biggest or the smallest of its range. An array with all items equal also does, because strict `<` sends every other item to the right side.

</details>

4. After `threeWayPartition(items, 0, 8, 3)` returns `{ lessEnd: 3, greaterStart: 6 }`, which slots hold the items equal to 3, and on which ranges does quicksort recurse?

<details><summary>Answer</summary>

Slots 3 to 6 (four items), which are finished. The recursion continues on slots 0 to 2 (smaller than 3) and slots 7 to 8 (bigger than 3).

</details>

5. You want the 4th largest of 10 numbers with quickselect. Which place do you ask for, and about how much work does it do on average?

<details><summary>Answer</summary>

The `k`-th largest is place `n - k = 10 - 4 = 6`. Each partition discards one side, so the work adds up to about `2n` on average, against about `n log n` for a full sort.

</details>

**Previous:** [Merge Sort](../05-merge-sort/lesson.md) · **Next:** [Counting Sort and Other Non-Comparison Sorts](../07-counting-sort/lesson.md)
