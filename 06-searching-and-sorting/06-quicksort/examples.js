// Quicksort and Partitioning: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false. Nothing here uses the built-in sorting method.

const assert = require('node:assert/strict');

function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

function isSorted(items) {
  for (let index = 1; index < items.length; index++) {
    if (items[index - 1] > items[index]) return false;
  }
  return true;
}

// 1. Lomuto partition of items[low..high] (both ends included). The pivot is items[high].
//    Afterwards: smaller items, then the pivot at its FINAL place, then the other items.
function lomutoPartition(items, low, high, stats) {
  const pivot = items[high];
  let boundary = low; // the next slot for an item smaller than the pivot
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

const partitioned = [7, 2, 9, 4, 3, 8, 5];
const home = lomutoPartition(partitioned, 0, 6, { comparisons: 0 });
assert.equal(home, 3);
assert.deepEqual(partitioned, [2, 4, 3, 5, 9, 8, 7]);

// 2. Recursive quicksort in place, with a counter and the deepest nesting of calls.
function quickSort(items, low, high, stats, depth) {
  if (low >= high) return; // 0 or 1 item: already in order
  stats.depth = Math.max(stats.depth, depth);
  const pivotIndex = lomutoPartition(items, low, high, stats);
  quickSort(items, low, pivotIndex - 1, stats, depth + 1);
  quickSort(items, pivotIndex + 1, high, stats, depth + 1);
}

function sortWithStats(items) {
  const stats = { comparisons: 0, depth: 0 };
  quickSort(items, 0, items.length - 1, stats, 1);
  return stats;
}

const jumbled = [9, 4, 7, 1, 8, 2, 6, 3, 5];
assert.deepEqual(sortWithStats(jumbled), { comparisons: 16, depth: 3 });
assert.deepEqual(jumbled, [1, 2, 3, 4, 5, 6, 7, 8, 9]);
const alreadySorted = [1, 2, 3, 4, 5, 6, 7, 8, 9];
assert.deepEqual(sortWithStats(alreadySorted), { comparisons: 36, depth: 8 }); // 9 * 8 / 2: the worst case
assert.deepEqual(sortWithStats([]), { comparisons: 0, depth: 0 });

// 3. Hoare partition: two pointers walk towards each other and swap pairs that are out of place.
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
    if (left >= right) return right; // the pointers met or crossed
    swap(items, left, right);
  }
}

function quickSortHoare(items, low, high, stats) {
  if (low >= high) return;
  const splitIndex = hoarePartition(items, low, high, stats);
  quickSortHoare(items, low, splitIndex, stats); // the split item stays inside the left part
  quickSortHoare(items, splitIndex + 1, high, stats);
}

const hoareData = [6, 2, 9, 5, 8, 1, 7];
assert.equal(hoarePartition(hoareData, 0, 6, { comparisons: 0 }), 2);
assert.deepEqual(hoareData, [1, 2, 5, 9, 8, 6, 7]);
const equalItems = new Array(63).fill(4);
const hoareStats = { comparisons: 0 };
quickSortHoare(equalItems, 0, 62, hoareStats);
assert.equal(hoareStats.comparisons, 496);
assert.equal(sortWithStats(new Array(63).fill(4)).comparisons, 1953); // Lomuto: 63 * 62 / 2

// 4. Pivot rules: the pivot is swapped to the end, then the Lomuto partition runs unchanged.
function indexOfMedian(items, low, high) {
  const middle = Math.floor((low + high) / 2);
  const [a, b, c] = [items[low], items[middle], items[high]];
  if ((a <= b && b <= c) || (c <= b && b <= a)) return middle;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return low;
  return high;
}

function countComparisons(items, choosePivotIndex) {
  const stats = { comparisons: 0 };
  function sortRange(low, high) {
    if (low >= high) return;
    swap(items, choosePivotIndex(items, low, high), high);
    const pivotIndex = lomutoPartition(items, low, high, stats);
    sortRange(low, pivotIndex - 1);
    sortRange(pivotIndex + 1, high);
  }
  sortRange(0, items.length - 1);
  assert.ok(isSorted(items));
  return stats.comparisons;
}

const fifteenSorted = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15];
assert.equal(countComparisons([...fifteenSorted], (items, low) => low), 105); // first item as pivot
assert.equal(countComparisons([...fifteenSorted], (items, low, high) => high), 105); // last item as pivot
assert.equal(countComparisons([...fifteenSorted], (items, low, high) => Math.floor((low + high) / 2)), 34);
assert.equal(countComparisons([...fifteenSorted], indexOfMedian), 34);

// A tiny seeded generator: the same seed always gives the same "random" numbers.
function makeSeededNumbers(seed) {
  let state = seed;
  return function nextBelow(limit) {
    state = (state * 16807) % 2147483647;
    return state % limit;
  };
}
const nextA = makeSeededNumbers(42);
const nextB = makeSeededNumbers(42);
assert.deepEqual([nextA(10), nextA(10), nextA(10)], [nextB(10), nextB(10), nextB(10)]);

// 5. Duplicates: the three-way (Dutch national flag) partition, then quickselect.
function threeWayPartition(items, low, high, pivot) {
  let lessEnd = low; // items[low..lessEnd-1] are smaller than the pivot
  let scan = low; // items[lessEnd..scan-1] equal the pivot
  let greaterStart = high; // items[greaterStart+1..high] are bigger than the pivot
  while (scan <= greaterStart) {
    if (items[scan] < pivot) {
      swap(items, lessEnd, scan);
      lessEnd += 1;
      scan += 1;
    } else if (items[scan] > pivot) {
      swap(items, scan, greaterStart);
      greaterStart -= 1; // the swapped-in item has not been looked at, so scan stays
    } else {
      scan += 1;
    }
  }
  return { lessEnd, greaterStart };
}

const flag = [3, 1, 3, 2, 3, 5, 1, 3, 4];
assert.deepEqual(threeWayPartition(flag, 0, 8, 3), { lessEnd: 3, greaterStart: 6 });
assert.deepEqual(flag, [1, 2, 1, 3, 3, 3, 3, 4, 5]);

function quickSelect(items, place, low, high) {
  if (low === high) return items[low];
  const pivotIndex = lomutoPartition(items, low, high, { comparisons: 0 });
  if (place === pivotIndex) return items[pivotIndex];
  if (place < pivotIndex) return quickSelect(items, place, low, pivotIndex - 1);
  return quickSelect(items, place, pivotIndex + 1, high);
}

assert.equal(quickSelect([9, 4, 7, 1, 8, 2, 6], 2, 0, 6), 4); // third smallest (place 2 counts from 0)
assert.equal(quickSelect([9, 4, 7, 1, 8, 2, 6], 6, 0, 6), 9); // the biggest

console.log('quicksort examples: all claims hold');
