'use strict';

// Runnable examples for the Two Pointers lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If this file prints the
// final "All two-pointer examples passed." line, those claims are true on the sample data.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// ---------------------------------------------------------------------------
// Example 1 (opposite ends): a pair with a target sum in a SORTED array
// ---------------------------------------------------------------------------

// Returns the two positions of a pair that adds up to the target, or null.
function findPairWithSum(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return [left, right];
    }
    if (sum < target) {
      left += 1; // the left value is too small for every remaining partner
    } else {
      right -= 1; // the right value is too big for every remaining partner
    }
  }
  return null;
}

printSection('Pair with a target sum (opposite ends)');

const prices = [2, 5, 8, 11, 15, 20];
assert.deepEqual(findPairWithSum(prices, 19), [2, 3]);
assert.deepEqual(findPairWithSum(prices, 35), [4, 5]);
assert.equal(findPairWithSum(prices, 4), null);
assert.equal(findPairWithSum([], 5), null);
assert.equal(findPairWithSum([7], 14), null); // one element cannot form a pair
console.log('prices:', prices.join(' '));
console.log('pair for 19:', findPairWithSum(prices, 19));
console.log('pair for 35:', findPairWithSum(prices, 35));
console.log('pair for 4:', findPairWithSum(prices, 4));

// ---------------------------------------------------------------------------
// Example 2 (reader and writer): remove duplicates from a sorted array in place
// ---------------------------------------------------------------------------

function removeDuplicatesInPlace(sortedNumbers) {
  if (sortedNumbers.length === 0) {
    return 0;
  }

  let writeIndex = 1;
  for (let readIndex = 1; readIndex < sortedNumbers.length; readIndex += 1) {
    const lastKept = sortedNumbers[writeIndex - 1];
    if (sortedNumbers[readIndex] !== lastKept) {
      sortedNumbers[writeIndex] = sortedNumbers[readIndex];
      writeIndex += 1;
    }
  }
  return writeIndex;
}

printSection('Remove duplicates in place (reader and writer)');

const readings = [1, 1, 2, 2, 2, 3, 5, 5];
const distinctCount = removeDuplicatesInPlace(readings);
assert.equal(distinctCount, 4);
assert.deepEqual(readings.slice(0, distinctCount), [1, 2, 3, 5]);
// The array keeps its old length: the tail is leftover data, not part of the answer.
assert.equal(readings.length, 8);
assert.deepEqual(readings, [1, 2, 3, 5, 2, 3, 5, 5]);
assert.equal(removeDuplicatesInPlace([]), 0);
assert.equal(removeDuplicatesInPlace([4, 4, 4]), 1);
console.log('distinct values:', readings.slice(0, distinctCount).join(' '));
console.log('whole array (leftovers included):', readings.join(' '));

// ---------------------------------------------------------------------------
// Example 3 (one pointer per sequence): merge two sorted arrays
// ---------------------------------------------------------------------------

function mergeSorted(first, second) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length && secondIndex < second.length) {
    if (first[firstIndex] <= second[secondIndex]) {
      merged.push(first[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(second[secondIndex]);
      secondIndex += 1;
    }
  }

  // At most one of these two loops does any work.
  while (firstIndex < first.length) {
    merged.push(first[firstIndex]);
    firstIndex += 1;
  }
  while (secondIndex < second.length) {
    merged.push(second[secondIndex]);
    secondIndex += 1;
  }
  return merged;
}

printSection('Merge two sorted arrays (one pointer per array)');

assert.deepEqual(mergeSorted([1, 4, 9], [2, 3, 10, 11]), [1, 2, 3, 4, 9, 10, 11]);
assert.deepEqual(mergeSorted([], [7, 8]), [7, 8]);
assert.deepEqual(mergeSorted([5, 5], [5]), [5, 5, 5]);
assert.deepEqual(mergeSorted([], []), []);
console.log('merged:', mergeSorted([1, 4, 9], [2, 3, 10, 11]).join(' '));

// ---------------------------------------------------------------------------
// Example 4 (opposite ends with skipping): palindrome that ignores punctuation
// ---------------------------------------------------------------------------

function isLetterOrDigit(character) {
  const lower = character.toLowerCase();
  const isLetter = lower >= 'a' && lower <= 'z';
  const isDigit = character >= '0' && character <= '9';
  return isLetter || isDigit;
}

function isPalindromePhrase(text) {
  let left = 0;
  let right = text.length - 1;

  while (left < right) {
    if (!isLetterOrDigit(text[left])) {
      left += 1;
    } else if (!isLetterOrDigit(text[right])) {
      right -= 1;
    } else {
      if (text[left].toLowerCase() !== text[right].toLowerCase()) {
        return false;
      }
      left += 1;
      right -= 1;
    }
  }
  return true;
}

printSection('Palindrome phrase (opposite ends with skipping)');

assert.equal(isPalindromePhrase('A man, a plan, a canal: Panama'), true);
assert.equal(isPalindromePhrase('race a car'), false);
assert.equal(isPalindromePhrase('.,'), true);
assert.equal(isPalindromePhrase(''), true);
console.log('"A man, a plan, a canal: Panama":', isPalindromePhrase('A man, a plan, a canal: Panama'));
console.log('"race a car":', isPalindromePhrase('race a car'));

// ---------------------------------------------------------------------------
// Example 5: counting the work, brute force against pointers
// ---------------------------------------------------------------------------

function countChecksBruteForce(sortedNumbers, target) {
  let checks = 0;
  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      checks += 1;
      if (sortedNumbers[first] + sortedNumbers[second] === target) {
        return checks;
      }
    }
  }
  return checks;
}

function countChecksTwoPointers(sortedNumbers, target) {
  let checks = 0;
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left < right) {
    checks += 1;
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return checks;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return checks;
}

printSection('Counting the work');

const evens = [];
for (let value = 0; value < 2000; value += 2) {
  evens.push(value);
}
// Every sum of two even numbers is even, so the odd target 2001 can never be reached.
assert.equal(countChecksBruteForce(evens, 2001), (1000 * 999) / 2);
assert.equal(countChecksTwoPointers(evens, 2001), 999);
console.log('numbers in the list:', evens.length);
console.log('brute force checks:', countChecksBruteForce(evens, 2001));
console.log('two pointer checks:', countChecksTwoPointers(evens, 2001));

// ---------------------------------------------------------------------------
// The pointer search agrees with brute force (a deterministic self-check)
// ---------------------------------------------------------------------------

// A tiny pseudo-random generator, so the "random" inputs are the same on every run.
function makeGenerator(seed) {
  let state = seed;
  return function nextNumber(limit) {
    state = (state * 16807) % 2147483647;
    return state % limit;
  };
}

function hasPairBruteForce(numbers, target) {
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] + numbers[second] === target) {
        return true;
      }
    }
  }
  return false;
}

printSection('Pointers agree with brute force');

const nextNumber = makeGenerator(2024);
let comparisons = 0;
for (let round = 0; round < 300; round += 1) {
  const length = nextNumber(9);
  const numbers = [];
  for (let index = 0; index < length; index += 1) {
    numbers.push(nextNumber(20) - 5);
  }
  numbers.sort((a, b) => a - b);
  const target = nextNumber(30) - 8;
  const expected = hasPairBruteForce(numbers, target);
  const found = findPairWithSum(numbers, target);
  assert.equal(found !== null, expected);
  if (found !== null) {
    assert.ok(found[0] < found[1]);
    assert.equal(numbers[found[0]] + numbers[found[1]], target);
  }
  comparisons += 1;
}
console.log('random sorted inputs compared with brute force:', comparisons);

// ---------------------------------------------------------------------------
// Recognition: when the precondition (sorted order) is missing
// ---------------------------------------------------------------------------

printSection('When the data is not sorted');

const unsorted = [6, 1, 9, 2, 8];
// 1 + 9 = 10 and 2 + 8 = 10 exist, but pointers on unsorted data miss them.
assert.equal(findPairWithSum(unsorted, 10), null);
console.log('pointers on UNSORTED data find:', findPairWithSum(unsorted, 10));

// Fix: sort a copy (O(n log n) time, O(n) extra space) and leave the input alone.
const sortedCopy = unsorted.slice().sort((a, b) => a - b);
assert.deepEqual(unsorted, [6, 1, 9, 2, 8]);
assert.deepEqual(sortedCopy, [1, 2, 6, 8, 9]);
const found = findPairWithSum(sortedCopy, 10);
assert.deepEqual(found, [0, 4]); // values 1 and 9, positions in the SORTED copy
console.log('after sorting a copy:', sortedCopy.join(' '), '-> positions', found.join(' and '));
console.log('(positions refer to the sorted copy, not to the original array)');

console.log('');
console.log('All two-pointer examples passed.');
