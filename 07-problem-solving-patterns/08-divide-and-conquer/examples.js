// Runnable examples for "Divide and Conquer". Run with: node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------
// Example 1: highest value by halves (split, solve, combine)
// ---------------------------------------------------------------
let highestCalls = 0;

function highestOf(temperatures, low, high) {
  highestCalls += 1;
  if (low === high) {
    return temperatures[low]; // base case: one value is its own answer
  }
  const middle = Math.floor((low + high) / 2);
  const leftBest = highestOf(temperatures, low, middle);
  const rightBest = highestOf(temperatures, middle + 1, high);
  return leftBest > rightBest ? leftBest : rightBest; // combine
}

const week = [21, 24, 19, 30, 27, 22, 25];
console.log('Example 1: highest =', highestOf(week, 0, week.length - 1), 'calls =', highestCalls);
assert.equal(highestCalls, 2 * week.length - 1); // n values give 2n - 1 calls
assert.equal(highestOf([5], 0, 0), 5);

// ---------------------------------------------------------------
// Example 2: fast exponentiation
// ---------------------------------------------------------------
let powerCalls = 0;

function power(base, exponent) {
  powerCalls += 1;
  if (exponent === 0) {
    return 1;
  }
  const half = power(base, Math.floor(exponent / 2)); // one subproblem, solved once
  if (exponent % 2 === 0) {
    return half * half;
  }
  return half * half * base;
}

console.log('Example 2: 2^10 =', power(2, 10));
powerCalls = 0;
assert.equal(power(3, 13), 1594323);
console.log('Example 2: 3^13 =', 1594323, 'with', powerCalls, 'calls');
powerCalls = 0;
power(1.0000001, 1000000);
console.log('Example 2: exponent 1000000 needs', powerCalls, 'calls');
assert.equal(power(5, 0), 1);

// ---------------------------------------------------------------
// Example 3: maximum subarray by halves
// ---------------------------------------------------------------
function bestStretch(values, low, high) {
  if (low === high) {
    return values[low];
  }
  const middle = Math.floor((low + high) / 2);
  const leftBest = bestStretch(values, low, middle);
  const rightBest = bestStretch(values, middle + 1, high);

  let running = 0;
  let leftReach = -Infinity;
  for (let index = middle; index >= low; index -= 1) {
    running += values[index];
    if (running > leftReach) {
      leftReach = running;
    }
  }
  running = 0;
  let rightReach = -Infinity;
  for (let index = middle + 1; index <= high; index += 1) {
    running += values[index];
    if (running > rightReach) {
      rightReach = running;
    }
  }
  const crossing = leftReach + rightReach;
  return Math.max(leftBest, rightBest, crossing);
}

const changes = [-2, 1, -3, 4, -1, 2, 1, -5, 4];
console.log('Example 3: best stretch =', bestStretch(changes, 0, changes.length - 1));
assert.equal(bestStretch([-3, -1, -2], 0, 2), -1);

// ---------------------------------------------------------------
// Example 4: quickselect (a divide and conquer that keeps ONE side)
// ---------------------------------------------------------------
function kthSmallest(values, k) {
  const items = values.slice(); // work on a copy
  let low = 0;
  let high = items.length - 1;
  while (true) {
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan += 1) {
      if (items[scan] < pivot) {
        const held = items[scan];
        items[scan] = items[boundary];
        items[boundary] = held;
        boundary += 1;
      }
    }
    const pivotHeld = items[boundary];
    items[boundary] = items[high];
    items[high] = pivotHeld;
    if (boundary === k) {
      return items[boundary];
    }
    if (k < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
}

const scores = [9, 4, 7, 1, 8, 3, 6];
console.log('Example 4: 3rd smallest =', kthSmallest(scores, 2));
assert.equal(kthSmallest(scores, 0), 1);
assert.equal(kthSmallest(scores, 6), 9);
assert.deepEqual(scores, [9, 4, 7, 1, 8, 3, 6]);

console.log('examples.js: all assertions passed');
