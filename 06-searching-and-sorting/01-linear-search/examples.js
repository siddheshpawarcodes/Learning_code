// Linear Search: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false.

const assert = require('node:assert/strict');

console.log('=== 1. The basic scan, with a comparison counter ===');

function linearSearch(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    comparisons += 1; // one test of one element against the target
    if (items[index] === target) {
      return { index, comparisons }; // early exit: the answer is known
    }
  }
  return { index: -1, comparisons }; // only reached after every element was tested
}

const shelf = [40, 15, 72, 15, 8, 99, 23, 61];
assert.deepEqual(linearSearch(shelf, 40), { index: 0, comparisons: 1 }); // best case
assert.deepEqual(linearSearch(shelf, 72), { index: 2, comparisons: 3 });
assert.deepEqual(linearSearch(shelf, 61), { index: 7, comparisons: 8 }); // worst case: last place
assert.deepEqual(linearSearch(shelf, 50), { index: -1, comparisons: 8 }); // worst case: missing
assert.deepEqual(linearSearch([], 50), { index: -1, comparisons: 0 }); // nothing to test
console.log('72  ->', linearSearch(shelf, 72));
console.log('50  ->', linearSearch(shelf, 50));

console.log('=== 2. First, last and all occurrences ===');

function lastIndexScan(items, target) {
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      return index; // scanning from the back, the first hit is the last occurrence
    }
  }
  return -1;
}

function allIndexes(items, target) {
  const positions = [];
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      positions.push(index); // no early exit: every element must be tested
    }
  }
  return positions;
}

assert.equal(linearSearch(shelf, 15).index, 1);
assert.equal(lastIndexScan(shelf, 15), 3);
assert.deepEqual(allIndexes(shelf, 15), [1, 3]);
assert.deepEqual(allIndexes(shelf, 50), []);
console.log('first 15:', linearSearch(shelf, 15).index, '| last 15:', lastIndexScan(shelf, 15), '| all 15:', allIndexes(shelf, 15).join(','));

console.log('=== 3. Searching by a rule, in objects and in a grid ===');

function findFirstWhere(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index])) {
      return items[index];
    }
  }
  return undefined;
}

function findInGrid(grid, rule) {
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[row].length; col++) {
      if (rule(grid[row][col])) {
        return { row, col }; // returning leaves BOTH loops at once
      }
    }
  }
  return null;
}

const orders = [
  { id: 'A1', total: 30 },
  { id: 'B7', total: 120 },
  { id: 'C3', total: 250 },
];
assert.equal(findFirstWhere(orders, (order) => order.total > 100), orders[1]);
assert.equal(findFirstWhere(orders, (order) => order.total > 900), undefined);
const seats = [
  ['free', 'taken', 'taken'],
  ['taken', 'free', 'free'],
];
assert.deepEqual(findInGrid(seats, (seat) => seat === 'free'), { row: 0, col: 0 });
assert.deepEqual(findInGrid(seats, (seat) => seat === 'broken'), null);
console.log('first big order:', findFirstWhere(orders, (order) => order.total > 100).id);
console.log('first free seat in a small grid ->', findInGrid([['taken'], ['free']], (seat) => seat === 'free'));

console.log('=== 4. The sentinel idea ===');

function sentinelSearch(items, target) {
  const lastIndex = items.length - 1;
  if (lastIndex < 0) {
    return -1;
  }
  const savedLast = items[lastIndex];
  items[lastIndex] = target; // the guard: the loop below is certain to stop
  let index = 0;
  while (items[index] !== target) {
    index += 1; // no "index < length" test needed
  }
  items[lastIndex] = savedLast; // always put the array back
  if (index < lastIndex || savedLast === target) {
    return index; // a real hit
  }
  return -1; // we only reached the guard
}

const copyBefore = shelf.slice();
assert.equal(sentinelSearch(shelf, 8), 4);
assert.equal(sentinelSearch(shelf, 61), 7); // the real last element
assert.equal(sentinelSearch(shelf, 50), -1); // only the guard matched
assert.equal(sentinelSearch([], 5), -1);
assert.deepEqual(shelf, copyBefore); // the array is back to normal
console.log('sentinel: 8 ->', sentinelSearch(shelf, 8), '| 61 ->', sentinelSearch(shelf, 61), '| 50 ->', sentinelSearch(shelf, 50));

console.log('=== 5. Best, worst and average cost ===');

function averageHitComparisons(size) {
  const items = [];
  for (let value = 0; value < size; value++) {
    items.push(value);
  }
  let total = 0;
  for (const target of items) {
    total += linearSearch(items, target).comparisons; // search for every item once
  }
  return total / size;
}

assert.equal(averageHitComparisons(8), 4.5); // (8 + 1) / 2
assert.equal(averageHitComparisons(100), 50.5);
assert.equal(averageHitComparisons(1000), 500.5);
for (const size of [8, 100, 1000]) {
  console.log('n =', size, '| best 1 | worst', size, '| average hit', averageHitComparisons(size));
}
