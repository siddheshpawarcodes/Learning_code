// Binary Search on the Answer Space: runnable examples.
// Run with: node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------
// Example 1: integer square root. The answer is the LARGEST number
// whose square is not above n. canDo(x) is "x * x <= n".
// ---------------------------------------------------------------
function integerSquareRoot(n) {
  let low = 0; // 0 * 0 <= n always, so 0 is a safe "yes"
  let high = n; // no square root can be bigger than n
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // upper middle, so low = mid always makes progress
    if (mid * mid <= n) {
      low = mid; // mid is a yes, and a larger one may be too
    } else {
      high = mid - 1; // mid is a no, so everything above it is a no
    }
  }
  return low;
}

console.log('Example 1: integer square root');
console.log(integerSquareRoot(0), integerSquareRoot(15), integerSquareRoot(16), integerSquareRoot(1000000));
assert.equal(integerSquareRoot(15), 3);
assert.equal(integerSquareRoot(16), 4);
assert.equal(integerSquareRoot(0), 0);
assert.equal(integerSquareRoot(1000000000000), 1000000);

// ---------------------------------------------------------------
// Example 2: smallest ship capacity that moves every package, in
// order, within a given number of days. Minimize the maximum.
// ---------------------------------------------------------------
function daysNeeded(weights, capacity) {
  let days = 1;
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      days += 1; // this package starts a new day
      load = 0;
    }
    load += weight;
  }
  return days;
}

function canShip(weights, maxDays, capacity) {
  return daysNeeded(weights, capacity) <= maxDays;
}

function leastCapacity(weights, maxDays) {
  let low = Math.max(...weights); // a ship must carry the heaviest package
  let high = weights.reduce((total, weight) => total + weight, 0); // one day carries all
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // lower middle, since high = mid
    if (canShip(weights, maxDays, mid)) {
      high = mid; // mid works, so look for something smaller
    } else {
      low = mid + 1; // mid fails, so everything below it fails
    }
  }
  return low;
}

const weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
console.log('Example 2: ship capacity');
console.log(leastCapacity(weights, 5), leastCapacity(weights, 1), leastCapacity(weights, 10));
assert.equal(leastCapacity(weights, 5), 15);
assert.equal(leastCapacity(weights, 1), 55);
assert.equal(leastCapacity(weights, 10), 10);
assert.equal(canShip(weights, 5, 14), false);

// ---------------------------------------------------------------
// Example 3: place k routers on sorted positions so the closest
// pair is as far apart as possible. Maximize the minimum.
// ---------------------------------------------------------------
function canKeepApart(positions, routerCount, gap) {
  let placed = 1; // greedy: first router at the first position
  let lastPosition = positions[0];
  for (let index = 1; index < positions.length; index += 1) {
    if (positions[index] - lastPosition >= gap) {
      placed += 1;
      lastPosition = positions[index];
    }
  }
  return placed >= routerCount;
}

function widestMinimumGap(positions, routerCount) {
  let low = 0; // a gap of 0 always works
  let high = positions[positions.length - 1] - positions[0];
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // upper middle, since low = mid
    if (canKeepApart(positions, routerCount, mid)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

console.log('Example 3: router spacing');
console.log(widestMinimumGap([1, 2, 4, 8, 9], 3), widestMinimumGap([1, 2, 4, 8, 9], 2), widestMinimumGap([1, 2, 4, 8, 9], 5));
assert.equal(widestMinimumGap([1, 2, 4, 8, 9], 3), 3);
assert.equal(widestMinimumGap([1, 2, 4, 8, 9], 2), 8);
assert.equal(widestMinimumGap([1, 2, 4, 8, 9], 5), 1);

// ---------------------------------------------------------------
// Example 4: square root of a decimal. The answers are not whole
// numbers, so we shrink the range until it is tiny, not to one.
// ---------------------------------------------------------------
function squareRootWithin(value, tolerance) {
  let low = 0;
  let high = Math.max(1, value); // for 0 < value < 1 the root is above the value, so start from 1
  while (high - low > tolerance) {
    const mid = (low + high) / 2; // no flooring: the answer may be a fraction
    if (mid * mid <= value) {
      low = mid;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log('Example 4: decimal square root');
console.log(squareRootWithin(2, 0.001).toFixed(3), squareRootWithin(0.25, 0.0001).toFixed(3));
assert.ok(Math.abs(squareRootWithin(2, 0.000001) - Math.SQRT2) < 0.000001);
assert.ok(Math.abs(squareRootWithin(0.25, 0.000001) - 0.5) < 0.000001);

console.log('All examples passed');
