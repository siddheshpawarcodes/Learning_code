'use strict';

// Binary Search Variations and Boundary Handling: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. The final line prints only if all hold.

const assert = require('node:assert/strict');

// 1. The two boundary searches. Both look for the border between "no" and "yes".

// First index whose value is >= target (the first "yes" for "is value >= target?").
function lowerBound(sortedNumbers, target) {
  let low = 0; // the border is at index low or later
  let high = sortedNumbers.length; // ...and at index high or earlier (high may equal the length)
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1; // mid says "no", so the border is after it
    } else {
      high = mid; // mid says "yes", so the border is at mid or before it: keep mid
    }
  }
  return low;
}

// First index whose value is > target. Only the comparison changes: < becomes <=.
function upperBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log('=== Lower bound and upper bound ===');
const readings = [2, 4, 4, 4, 7, 9];
for (const target of [4, 5, 1, 10]) {
  console.log(`target ${target}: lowerBound ${lowerBound(readings, target)}, upperBound ${upperBound(readings, target)}`);
}
assert.deepEqual([4, 5, 1, 10].map((t) => lowerBound(readings, t)), [1, 4, 0, 6]);
assert.deepEqual([4, 5, 1, 10].map((t) => upperBound(readings, t)), [4, 4, 0, 6]);
assert.equal(lowerBound([], 5), 0);
assert.equal(upperBound([], 5), 0);

// 2. Everything else is built from the two bounds.

function firstOccurrence(sortedNumbers, target) {
  const index = lowerBound(sortedNumbers, target);
  return index < sortedNumbers.length && sortedNumbers[index] === target ? index : -1;
}

function lastOccurrence(sortedNumbers, target) {
  const index = upperBound(sortedNumbers, target) - 1;
  return index >= 0 && sortedNumbers[index] === target ? index : -1;
}

function countOccurrences(sortedNumbers, target) {
  return upperBound(sortedNumbers, target) - lowerBound(sortedNumbers, target);
}

function ceilingValue(sortedNumbers, target) { // smallest value >= target, or null
  const index = lowerBound(sortedNumbers, target);
  return index < sortedNumbers.length ? sortedNumbers[index] : null;
}

function floorValue(sortedNumbers, target) { // largest value <= target, or null
  const index = upperBound(sortedNumbers, target) - 1;
  return index >= 0 ? sortedNumbers[index] : null;
}

console.log('\n=== Built from the bounds ===');
console.log('first and last 4:', firstOccurrence(readings, 4), lastOccurrence(readings, 4));
console.log('count of 4:', countOccurrences(readings, 4), ' count of 5:', countOccurrences(readings, 5));
console.log('floor of 5:', floorValue(readings, 5), ' ceiling of 5:', ceilingValue(readings, 5));
console.log('floor of 1:', floorValue(readings, 1), ' ceiling of 10:', ceilingValue(readings, 10));
assert.equal(firstOccurrence(readings, 5), -1);
assert.equal(lastOccurrence(readings, 5), -1);
assert.equal(lastOccurrence(readings, 9), 5);

// 3. A rotated sorted array: the minimum, then a search.

// Question for each item: "is this value <= the LAST value?" It is "no" in the big front part and
// "yes" from the minimum onward, so the first "yes" is the minimum. Distinct values assumed.
function rotatedMinimumIndex(rotated) {
  let low = 0;
  let high = rotated.length - 1; // the last item always says "yes", so the border is never past it
  const lastValue = rotated[high];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] > lastValue) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

// "Unrotate in your head": virtual position v lives at real index (v + pivot) % length.
function searchRotated(rotated, target) {
  const size = rotated.length;
  if (size === 0) {
    return -1;
  }
  const pivot = rotatedMinimumIndex(rotated);
  let low = 0;
  let high = size;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[(mid + pivot) % size] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const realIndex = (low + pivot) % size;
  return low < size && rotated[realIndex] === target ? realIndex : -1;
}

console.log('\n=== Rotated array ===');
const rotated = [6, 7, 9, 15, 19, 2, 3, 5];
console.log('minimum is at index', rotatedMinimumIndex(rotated), 'value', rotated[rotatedMinimumIndex(rotated)]);
console.log('index of 19:', searchRotated(rotated, 19), ' index of 3:', searchRotated(rotated, 3), ' index of 8:', searchRotated(rotated, 8));
assert.equal(rotatedMinimumIndex([1, 2, 3, 4, 5]), 0); // not rotated at all
assert.equal(rotatedMinimumIndex([5, 1]), 1);
assert.equal(searchRotated([1, 2, 3, 4, 5], 4), 3);
assert.equal(searchRotated([], 4), -1);

// 4. The same idea with other questions: a peak, a matrix, a square root.

// A mountain rises and then falls. Question: "is the next item smaller?" (no while climbing, yes after the top).
function mountainPeakIndex(mountain) {
  let low = 0;
  let high = mountain.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // mid < high, so mid + 1 exists
    if (mountain[mid] < mountain[mid + 1]) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

// Each row is sorted and starts above the end of the previous row, so the matrix is one sorted list.
function searchSortedMatrix(matrix, target) {
  const columns = matrix.length === 0 ? 0 : matrix[0].length;
  const cellCount = matrix.length * columns;
  let low = 0;
  let high = cellCount;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (matrix[Math.floor(mid / columns)][mid % columns] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const row = Math.floor(low / columns);
  const column = low % columns;
  return low < cellCount && matrix[row][column] === target ? [row, column] : null;
}

// The squares 0, 1, 4, 9, ... are sorted. Find the first n whose square is too big; the answer is n - 1.
function integerSquareRoot(number) {
  let low = 0;
  let high = number + 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * mid <= number) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low - 1;
}

console.log('\n=== Peak, matrix, square root ===');
const grid = [[1, 3, 5], [7, 9, 11], [13, 15, 17]];
console.log('peak index:', mountainPeakIndex([1, 3, 8, 12, 9, 4, 2]));
console.log('11 is at', searchSortedMatrix(grid, 11), ' 8 is at', searchSortedMatrix(grid, 8));
console.log('square roots:', [0, 1, 15, 16, 17, 99, 100].map(integerSquareRoot).join(' '));
assert.equal(mountainPeakIndex([1, 3, 8, 12, 9, 4, 2]), 3);
assert.equal(mountainPeakIndex([1, 2]), 1);
assert.equal(mountainPeakIndex([5]), 0);
assert.deepEqual(searchSortedMatrix(grid, 11), [1, 2]);
assert.equal(searchSortedMatrix(grid, 8), null);
assert.equal(searchSortedMatrix([], 8), null);
assert.deepEqual([0, 1, 15, 16, 17, 99, 100].map(integerSquareRoot), [0, 1, 3, 4, 4, 9, 10]);
assert.equal(integerSquareRoot(1000000000000), 1000000);

// 5. Trust, but check. For a sorted array, lowerBound is the number of items smaller than the target.
// A plain counting loop is slow but hard to get wrong, so it can judge the fast version.

function lowerBoundWrongHigh(sortedNumbers, target) { // a typical bug: high starts at length - 1
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

// Try one candidate on every sorted array of length 0 to 5 with items from 0 to 3, and every target -1 to 4.
// Returns a description of the first disagreement, or null when the candidate always agrees.
function findFirstFailure(candidate) {
  let sameLength = [[]]; // all sorted arrays of the current length
  const everything = [[]];
  for (let length = 1; length <= 5; length += 1) {
    const longer = [];
    for (const shorter of sameLength) {
      const smallestAllowed = shorter.length === 0 ? 0 : shorter[shorter.length - 1];
      for (let value = smallestAllowed; value <= 3; value += 1) {
        const copy = shorter.slice();
        copy.push(value);
        longer.push(copy);
      }
    }
    sameLength = longer;
    for (const numbers of longer) {
      everything.push(numbers);
    }
  }
  for (const numbers of everything) {
    for (let target = -1; target <= 4; target += 1) {
      let expected = 0; // the slow answer that is certainly right: how many items are smaller than the target?
      for (const value of numbers) {
        if (value < target) {
          expected += 1;
        }
      }
      const actual = candidate(numbers, target);
      if (actual !== expected) {
        return `array [${numbers.join(', ')}], target ${target}: expected ${expected}, got ${actual}`;
      }
    }
  }
  return null;
}

console.log('\n=== Exhaustive check against a slow version ===');
console.log('lowerBound:', findFirstFailure(lowerBound));
console.log('lowerBoundWrongHigh:', findFirstFailure(lowerBoundWrongHigh));
assert.equal(findFirstFailure(lowerBound), null);
assert.equal(findFirstFailure(lowerBoundWrongHigh), 'array [0], target 1: expected 1, got 0');

console.log('\nAll binary search variation examples passed.');
