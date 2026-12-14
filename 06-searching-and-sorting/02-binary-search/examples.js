'use strict';

// Binary Search: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion: silent when true, a stop with an
// AssertionError when false.

const assert = require('node:assert/strict');

// 1. The basic search, printing every probe (every look at the middle item).
console.log('=== 1. Iterative binary search with a trace ===');

function binarySearch(sortedNumbers, target) {
  let low = 0; // first index that could still hold the target
  let high = sortedNumbers.length - 1; // last index that could still hold the target
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = sortedNumbers[mid];
    console.log(`low=${low} high=${high} mid=${mid} value=${value}`);
    if (value === target) {
      return mid;
    }
    if (value < target) {
      low = mid + 1; // mid and everything left of it is too small
    } else {
      high = mid - 1; // mid and everything right of it is too big
    }
  }
  return -1; // the range became empty
}

const seats = [3, 8, 15, 21, 27, 34, 42, 55, 61, 70, 84];
assert.equal(binarySearch(seats, 42), 6);
console.log('--- missing target 50 ---');
assert.equal(binarySearch(seats, 50), -1);
assert.equal(binarySearch([], 5), -1); // empty array: the loop never runs

// 2. The recursive version, checked against a slow but obviously correct linear scan.
console.log('\n=== 2. Recursive binary search ===');

function searchBetween(sortedNumbers, target, low, high) {
  if (low > high) {
    return -1; // base case: no candidates left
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
assert.equal(disagreements, 0);
console.log('targets 0..90 compared with a linear scan, disagreements:', disagreements);

// 3. Not found: the final `low` is the insertion position.
console.log('\n=== 3. Insertion position ===');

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
  return { found: false, position: low }; // everything left of low is smaller than the target
}

assert.deepEqual(locate(seats, 42), { found: true, position: 6 });
assert.deepEqual(locate(seats, 50), { found: false, position: 7 });
assert.deepEqual(locate(seats, 1), { found: false, position: 0 }); // before everything
assert.deepEqual(locate(seats, 99), { found: false, position: 11 }); // after everything
assert.deepEqual(locate([], 7), { found: false, position: 0 });
console.log('50 would go at position', locate(seats, 50).position);

// 4. Sorted records searched by a key.
console.log('\n=== 4. Records by key ===');

function findRecordByCode(records, code) {
  let low = 0;
  let high = records.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const midCode = records[mid].code; // compare the KEY, never the whole record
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

const catalog = [
  { code: 101, name: 'pencil' },
  { code: 145, name: 'ruler' },
  { code: 230, name: 'stapler' },
  { code: 318, name: 'tape' },
  { code: 402, name: 'marker' },
];
assert.equal(findRecordByCode(catalog, 230).name, 'stapler');
assert.equal(findRecordByCode(catalog, 231), null);
console.log(findRecordByCode(catalog, 318));

// 5. Counting steps: how much work, really?
console.log('\n=== 5. Counting the work ===');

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
    remaining = Math.floor(remaining / 2); // each probe leaves at most half
  }
  return probes;
}

const million = [];
for (let value = 0; value < 1000000; value += 1) {
  million.push(value * 3); // 0, 3, 6, ... sorted, 1,000,000 items
}
assert.equal(countProbes(million, 2999997), 20);
assert.equal(countProbes(million, 7), 20); // missing target: all 20 probes used
console.log('probes for the last item:', countProbes(million, 2999997), '| for a missing item:', countProbes(million, 7));

for (const size of [1, 2, 3, 4, 7, 8, 1000, 1000000, 1000000000]) {
  assert.equal(maxProbesFor(size), Math.floor(Math.log2(size)) + 1);
  console.log(`n = ${size}: at most ${maxProbesFor(size)} probes`);
}

console.log('\nAll examples passed.');
