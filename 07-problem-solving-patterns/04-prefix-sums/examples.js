'use strict';

// Runnable examples for the Prefix Sums lesson.  Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion; the last line confirms they all held.

const assert = require('node:assert/strict');

// Example 1: a prefix table and O(1) range totals -----------------------------------

function buildPrefix(numbers) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  return prefix;
}

// Total of numbers[left] to numbers[right], both included.
function rangeTotal(prefix, left, right) {
  return prefix[right + 1] - prefix[left];
}

console.log('--- range totals from a prefix table');
const dailySales = [4, 2, 7, 1, 8, 3];
const prefix = buildPrefix(dailySales);
assert.deepEqual(prefix, [0, 4, 6, 13, 14, 22, 25]);
assert.equal(rangeTotal(prefix, 0, 5), 25);
assert.equal(rangeTotal(prefix, 2, 4), 16);
assert.equal(rangeTotal(prefix, 3, 3), 1);
assert.deepEqual(buildPrefix([]), [0]);
console.log('prefix table:', prefix.join(' '));
console.log('days 2 to 4:', rangeTotal(prefix, 2, 4));

// Example 2: equilibrium (pivot) index ------------------------------------------------

function findEquilibriumIndex(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) total += numbers[index];
  let leftSum = 0; // total of everything strictly before `index`
  for (let index = 0; index < numbers.length; index += 1) {
    const rightSum = total - leftSum - numbers[index];
    if (leftSum === rightSum) {
      return index;
    }
    leftSum += numbers[index];
  }
  return -1;
}

console.log('--- equilibrium index');
assert.equal(findEquilibriumIndex([1, 7, 3, 6, 5, 6]), 3);
assert.equal(findEquilibriumIndex([1, 2, 3]), -1);
assert.equal(findEquilibriumIndex([5]), 0);
assert.equal(findEquilibriumIndex([]), -1);
console.log('pivot of [1, 7, 3, 6, 5, 6]:', findEquilibriumIndex([1, 7, 3, 6, 5, 6]));

// Example 3: subarray sum equals k, brute force against running sum + Map -------------

function countSubarraysBrute(numbers, k) {
  let count = 0;
  let steps = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      steps += 1;
      sum += numbers[end];
      if (sum === k) {
        count += 1;
      }
    }
  }
  return { count: count, steps: steps };
}

function countSubarraysWithMap(numbers, k) {
  const seen = new Map(); // prefix value -> how many times it has appeared
  seen.set(0, 1); // the empty prefix, so subarrays that start at index 0 are found
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const needed = runningSum - k; // an earlier prefix with this value starts a match
    if (seen.has(needed)) {
      count += seen.get(needed);
    }
    seen.set(runningSum, (seen.get(runningSum) || 0) + 1); // store AFTER the lookup
  }
  return { count: count, steps: numbers.length };
}

console.log('--- subarray sum equals k');
assert.equal(countSubarraysWithMap([3, 4, -7, 1, 3, 3, 1, -4], 7).count, 4);
assert.equal(countSubarraysWithMap([1, -1, 1, -1], 0).count, 4);
const longList = [];
for (let index = 0; index < 1000; index += 1) longList.push((index % 5) - 2);
const slow = countSubarraysBrute(longList, 3);
const fast = countSubarraysWithMap(longList, 3);
assert.equal(slow.count, fast.count);
assert.equal(slow.steps, 500500);
assert.equal(fast.steps, 1000);
console.log('same count:', slow.count === fast.count, '| brute steps:', slow.steps, '| map steps:', fast.steps);

// Example 4: difference array for range updates ---------------------------------------

function applyRangeUpdates(length, updates) {
  const difference = new Array(length + 1).fill(0); // one spare slot for right + 1
  for (const update of updates) {
    const left = update[0];
    const right = update[1];
    const amount = update[2];
    difference[left] += amount; // the change starts here ...
    difference[right + 1] -= amount; // ... and stops after `right`
  }
  const result = [];
  let running = 0;
  for (let index = 0; index < length; index += 1) {
    running += difference[index];
    result.push(running);
  }
  return result;
}

console.log('--- difference array');
assert.deepEqual(applyRangeUpdates(5, [[1, 3, 10], [2, 4, 5]]), [0, 10, 15, 15, 5]);
assert.deepEqual(applyRangeUpdates(3, []), [0, 0, 0]);
assert.deepEqual(applyRangeUpdates(1, [[0, 0, -4]]), [-4]);
console.log('after two updates:', applyRangeUpdates(5, [[1, 3, 10], [2, 4, 5]]).join(' '));

// Example 5: 2D prefix sums -------------------------------------------------------------

function buildGridPrefix(grid) {
  const columns = grid.length === 0 ? 0 : grid[0].length;
  const table = [];
  for (let row = 0; row <= grid.length; row += 1) {
    table.push(new Array(columns + 1).fill(0)); // row 0 and column 0 stay 0
  }
  for (let row = 0; row < grid.length; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      table[row + 1][column + 1] = grid[row][column] + table[row][column + 1] + table[row + 1][column] - table[row][column];
    }
  }
  return table;
}

function regionTotal(table, top, left, bottom, right) {
  return table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left];
}

console.log('--- 2D prefix sums');
const table = buildGridPrefix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]);
assert.equal(regionTotal(table, 0, 0, 2, 2), 45);
assert.equal(regionTotal(table, 1, 1, 2, 2), 28);
assert.equal(regionTotal(table, 0, 1, 1, 2), 16);
assert.equal(regionTotal(table, 1, 1, 1, 1), 5);
console.log('bottom-right 2x2 block:', regionTotal(table, 1, 1, 2, 2));
console.log('All prefix-sum examples passed.');
