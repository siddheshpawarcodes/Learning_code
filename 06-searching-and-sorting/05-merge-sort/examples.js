'use strict';

// Runnable examples for the Merge Sort lesson. Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion; the last line confirms they all held.
// Nothing here calls the built-in sort method: merge sort is written by hand.

const assert = require('node:assert/strict');

// compare(a, b) is negative when a belongs first, zero for a tie, positive when b belongs first.
function compareNumbers(a, b) {
  return a - b;
}

// Example 1: merging two sorted arrays
// On a tie the LEFT item goes first. That one choice makes the whole sort stable.
function merge(left, right, compare = compareNumbers) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

console.log('=== Merging two sorted arrays ===');
assert.deepEqual(merge([3, 6], [1, 8]), [1, 3, 6, 8]);
assert.deepEqual(merge([], [4, 9]), [4, 9]);
console.log('merge [3, 6] and [1, 8]:', merge([3, 6], [1, 8]).join(' '));
console.log('merge [] and [4, 9]:', merge([], [4, 9]).join(' '));

// Example 2: top-down merge sort, and counting its comparisons
function mergeSort(items, compare = compareNumbers) {
  if (items.length <= 1) {
    return items.slice(); // a pile of 0 or 1 items is already sorted
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSort(items.slice(0, middle), compare);
  const right = mergeSort(items.slice(middle), compare);
  return merge(left, right, compare);
}

function countComparisonsOfSort(items) {
  let comparisons = 0;
  function countedCompare(a, b) {
    comparisons += 1;
    return a - b;
  }
  const sorted = mergeSort(items, countedCompare);
  return { sorted, comparisons };
}

console.log('=== Top-down merge sort ===');
const original = [6, 3, 8, 1, 5, 2, 7, 4];
const result = countComparisonsOfSort(original);
assert.deepEqual(result.sorted, [1, 2, 3, 4, 5, 6, 7, 8]);
assert.equal(result.comparisons, 17); // 4 + 3 + 3 + 7 for this input
assert.deepEqual(original, [6, 3, 8, 1, 5, 2, 7, 4]); // the input is never changed
assert.equal(countComparisonsOfSort([1, 2, 3, 4, 5, 6, 7, 8]).comparisons, 12); // best case for 8 items
assert.deepEqual(mergeSort([]), []);
console.log('sorted:', result.sorted.join(' '));
console.log('comparisons for the scrambled list:', result.comparisons);
console.log('comparisons for an already sorted list:', countComparisonsOfSort([1, 2, 3, 4, 5, 6, 7, 8]).comparisons);

// Example 3: stability
console.log('=== Stability ===');
const students = [
  { name: 'Asha', grade: 90 },
  { name: 'Ben', grade: 85 },
  { name: 'Cleo', grade: 90 },
  { name: 'Dev', grade: 85 },
];
const byGrade = mergeSort(students, (a, b) => b.grade - a.grade); // highest grade first
assert.deepEqual(byGrade.map((student) => student.name), ['Asha', 'Cleo', 'Ben', 'Dev']);
console.log(byGrade.map((student) => student.name + ':' + student.grade).join(' '));

// Example 4: bottom-up merge sort (no recursion)
function mergeSortBottomUp(items, compare = compareNumbers) {
  let current = items.slice();
  for (let width = 1; width < current.length; width *= 2) {
    const next = [];
    for (let start = 0; start < current.length; start += 2 * width) {
      const left = current.slice(start, start + width);
      const right = current.slice(start + width, start + 2 * width);
      const merged = merge(left, right, compare);
      for (const item of merged) {
        next.push(item);
      }
    }
    current = next;
  }
  return current;
}

console.log('=== Bottom-up merge sort ===');
assert.deepEqual(mergeSortBottomUp([5, 2, 9, 1, 7]), [1, 2, 5, 7, 9]);
assert.deepEqual(mergeSortBottomUp([]), []);
console.log('bottom-up result:', mergeSortBottomUp([5, 2, 9, 1, 7]).join(' '));

// Example 5: counting inversions while merging
// An inversion is a pair of positions i < j with items[i] > items[j].
function sortAndCountInversions(items) {
  if (items.length <= 1) {
    return { sorted: items.slice(), inversions: 0 };
  }
  const middle = Math.floor(items.length / 2);
  const leftResult = sortAndCountInversions(items.slice(0, middle));
  const rightResult = sortAndCountInversions(items.slice(middle));
  const left = leftResult.sorted;
  const right = rightResult.sorted;

  const merged = [];
  let inversions = leftResult.inversions + rightResult.inversions;
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
      inversions += left.length - leftIndex; // every item still waiting in left is bigger
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return { sorted: merged, inversions };
}

console.log('=== Counting inversions ===');
assert.equal(sortAndCountInversions([2, 4, 1, 3, 5]).inversions, 3);
assert.equal(sortAndCountInversions([5, 4, 3, 2, 1]).inversions, 10);
assert.equal(sortAndCountInversions([1, 2, 3]).inversions, 0);
assert.equal(sortAndCountInversions([2, 2]).inversions, 0); // equal values are not out of order
console.log('inversions in [2, 4, 1, 3, 5]:', sortAndCountInversions([2, 4, 1, 3, 5]).inversions);
console.log('inversions in [5, 4, 3, 2, 1]:', sortAndCountInversions([5, 4, 3, 2, 1]).inversions);

console.log('All merge sort examples passed.');
