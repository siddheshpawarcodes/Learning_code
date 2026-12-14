// Bubble, Selection and Insertion Sort: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false. Nothing here uses the built-in sorting method.

const assert = require('node:assert/strict');

// compare(a, b) > 0 means "a belongs after b". This default works for numbers and for strings.
function compareValues(a, b) {
  if (a > b) return 1;
  if (a < b) return -1;
  return 0;
}

function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

// Each sort works IN PLACE and returns its counts. One comparison = one "is this pair out of order?" test.
function bubbleSort(items, compare = compareValues, passLimit = items.length - 1) {
  let comparisons = 0;
  let swaps = 0;
  let passes = 0;
  for (let pass = 0; pass < passLimit; pass++) {
    passes += 1;
    let swapped = false;
    for (let index = 0; index < items.length - 1 - pass; index++) {
      comparisons += 1;
      if (compare(items[index], items[index + 1]) > 0) {
        swap(items, index, index + 1);
        swaps += 1;
        swapped = true;
      }
    }
    if (!swapped) {
      break; // early exit: a pass with no swaps proves the array is sorted
    }
  }
  return { comparisons, swaps, passes };
}

function selectionSort(items, compare = compareValues, stepLimit = items.length - 1) {
  let comparisons = 0;
  let swaps = 0;
  for (let start = 0; start < stepLimit; start++) {
    let smallestIndex = start;
    for (let index = start + 1; index < items.length; index++) {
      comparisons += 1;
      if (compare(items[index], items[smallestIndex]) < 0) {
        smallestIndex = index;
      }
    }
    if (smallestIndex !== start) {
      swap(items, start, smallestIndex);
      swaps += 1;
    }
  }
  return { comparisons, swaps };
}

function insertionSort(items, compare = compareValues) {
  let comparisons = 0;
  let shifts = 0;
  for (let next = 1; next < items.length; next++) {
    const value = items[next]; // the "card in hand"
    let slot = next;
    while (slot > 0) {
      comparisons += 1;
      if (compare(items[slot - 1], value) <= 0) {
        break; // shift only on a strict "after", so equal items never jump over each other
      }
      items[slot] = items[slot - 1];
      shifts += 1;
      slot -= 1;
    }
    items[slot] = value;
  }
  return { comparisons, shifts };
}

// An inversion is a pair where the bigger item sits to the left of the smaller one.
function countInversions(items) {
  let inversions = 0;
  for (let left = 0; left < items.length; left++) {
    for (let right = left + 1; right < items.length; right++) {
      if (items[left] > items[right]) inversions += 1;
    }
  }
  return inversions;
}

console.log('=== 1. Bubble sort: counts, early exit, partial passes ===');
let data = [5, 1, 4, 2, 8];
assert.deepEqual(bubbleSort(data), { comparisons: 9, swaps: 4, passes: 3 });
assert.deepEqual(bubbleSort([1, 2, 3, 4, 5]), { comparisons: 4, swaps: 0, passes: 1 }); // one check pass
assert.deepEqual(bubbleSort([5, 4, 3, 2, 1]), { comparisons: 10, swaps: 10, passes: 4 }); // the worst case
data = [3, 9, 4, 1, 7, 2];
bubbleSort(data, compareValues, 2); // two passes only
assert.deepEqual(data.slice(-2), [7, 9]); // the 2 largest are home, at the end

console.log('=== 2. Selection sort: the cost never changes ===');
assert.deepEqual(selectionSort([29, 10, 14, 37, 13]), { comparisons: 10, swaps: 3 });
assert.deepEqual(selectionSort([1, 2, 3, 4, 5]), { comparisons: 10, swaps: 0 }); // already sorted: still 10
assert.deepEqual(selectionSort([5, 4, 3, 2, 1]), { comparisons: 10, swaps: 2 }); // at most n - 1 swaps
data = [29, 10, 14, 37, 13];
selectionSort(data, compareValues, 2); // two steps only
assert.deepEqual(data.slice(0, 2), [10, 13]); // the 2 smallest are home, at the front

console.log('=== 3. Insertion sort: shifts equal inversions ===');
for (const sample of [[12, 11, 13, 5, 6], [4, 1, 3, 2], [3, 3, 1], []]) {
  const { shifts } = insertionSort([...sample]);
  assert.equal(shifts, countInversions(sample));
}
assert.deepEqual(insertionSort([12, 11, 13, 5, 6]), { comparisons: 9, shifts: 7 });
assert.equal(insertionSort([1, 2, 3, 4, 5, 6, 7, 8]).comparisons, 7); // best case: n - 1

console.log('=== 4. Comparisons on four kinds of input (n = 8) ===');
const shapes = {
  sorted: [1, 2, 3, 4, 5, 6, 7, 8],
  reversed: [8, 7, 6, 5, 4, 3, 2, 1],
  nearly: [1, 2, 4, 3, 5, 6, 8, 7],
  jumbled: [5, 2, 8, 1, 7, 3, 6, 4],
};
for (const [name, shape] of Object.entries(shapes)) {
  const bubble = bubbleSort([...shape]).comparisons;
  const selection = selectionSort([...shape]).comparisons;
  const insertion = insertionSort([...shape]).comparisons;
  console.log(name.padEnd(9), 'bubble', bubble, '| selection', selection, '| insertion', insertion);
  assert.equal(selection, 28); // 8 * 7 / 2, whatever the order
  if (name === 'nearly') assert.deepEqual([bubble, insertion], [13, 9]); // few inversions: cheap for both
}

console.log('=== 5. Stability, descending order and strings ===');
const roster = () => [{ name: 'Ana', grade: 2 }, { name: 'Ben', grade: 1 }, { name: 'Cy', grade: 2 }, { name: 'Dee', grade: 1 }];
const names = (list) => list.map((person) => person.name).join(' ');
const byGrade = (a, b) => a.grade - b.grade;
function orderAfter(sorter) {
  const list = roster();
  sorter(list, byGrade);
  return names(list);
}
assert.equal(orderAfter(bubbleSort), 'Ben Dee Ana Cy'); // equal grades keep their order
assert.equal(orderAfter(insertionSort), 'Ben Dee Ana Cy');
assert.equal(orderAfter(selectionSort), 'Ben Dee Cy Ana'); // Cy and Ana swapped places: not stable

const words = ['pear', 'Zebra', 'apple', 'Fig'];
insertionSort(words);
assert.deepEqual(words, ['Fig', 'Zebra', 'apple', 'pear']); // capitals come first
const descending = [3, 1, 2];
insertionSort(descending, (a, b) => b - a); // swap the arguments for the opposite order
assert.deepEqual(descending, [3, 2, 1]);

console.log('All lesson claims hold.');
