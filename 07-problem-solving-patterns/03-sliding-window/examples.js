'use strict';

// Runnable examples for the Sliding Window lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If this file prints the
// final "All sliding-window examples passed." line, those claims are true on the sample data.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1 (fixed size): the largest total of any windowSize neighbours

function maxSumOfWindow(numbers, windowSize) {
  if (windowSize <= 0 || windowSize > numbers.length) {
    return null;
  }
  let windowSum = 0;
  for (let index = 0; index < windowSize; index += 1) {
    windowSum += numbers[index]; // build the first window from scratch, once
  }
  let best = windowSum;
  for (let right = windowSize; right < numbers.length; right += 1) {
    windowSum += numbers[right]; // the item entering on the right
    windowSum -= numbers[right - windowSize]; // the item leaving on the left
    if (windowSum > best) {
      best = windowSum;
    }
  }
  return best;
}

printSection('Fixed window: largest total of 3 neighbours');
assert.equal(maxSumOfWindow([2, 1, 5, 1, 3, 2], 3), 9);
assert.equal(maxSumOfWindow([4, -2, -3, 6], 2), 3); // fixed windows allow negatives
assert.equal(maxSumOfWindow([5], 1), 5);
assert.equal(maxSumOfWindow([1, 2], 3), null);
console.log('best of [2, 1, 5, 1, 3, 2], size 3:', maxSumOfWindow([2, 1, 5, 1, 3, 2], 3));

// Example 2 (variable size, longest): longest run whose total stays within a budget

function longestRunWithinBudget(dailyCosts, budget) {
  let left = 0;
  let runTotal = 0;
  let longest = 0;
  for (let right = 0; right < dailyCosts.length; right += 1) {
    runTotal += dailyCosts[right]; // expand
    while (runTotal > budget) {
      runTotal -= dailyCosts[left]; // shrink until the rule holds again
      left += 1;
    }
    const size = right - left + 1;
    if (size > longest) {
      longest = size;
    }
  }
  return longest;
}

printSection('Variable window, longest: total at most a budget');
assert.equal(longestRunWithinBudget([3, 1, 2, 7, 4, 2, 1, 1, 5], 8), 4);
assert.equal(longestRunWithinBudget([9, 9], 5), 0);
assert.equal(longestRunWithinBudget([], 5), 0);
assert.equal(longestRunWithinBudget([0, 0, 0], 0), 3);
console.log('longest run within budget 8:', longestRunWithinBudget([3, 1, 2, 7, 4, 2, 1, 1, 5], 8));

// Example 3 (variable size, shortest): fewest neighbours that reach a target

function shortestRunReaching(numbers, target) {
  let left = 0;
  let runTotal = 0;
  let shortest = Infinity;
  for (let right = 0; right < numbers.length; right += 1) {
    runTotal += numbers[right];
    while (runTotal >= target) {
      shortest = Math.min(shortest, right - left + 1); // record while the window is valid
      runTotal -= numbers[left];
      left += 1;
    }
  }
  return shortest === Infinity ? 0 : shortest;
}

printSection('Variable window, shortest: total at least a target');
assert.equal(shortestRunReaching([2, 3, 1, 2, 4, 3], 7), 2);
assert.equal(shortestRunReaching([1, 1, 1], 10), 0);
assert.equal(shortestRunReaching([8], 7), 1);
console.log('shortest run reaching 7:', shortestRunReaching([2, 3, 1, 2, 4, 3], 7));

// Example 4 (window with a frequency map): longest substring without repeats

function longestUniqueSubstring(text) {
  const counts = new Map();
  let left = 0;
  let longest = 0;
  for (let right = 0; right < text.length; right += 1) {
    const incoming = text[right];
    counts.set(incoming, (counts.get(incoming) || 0) + 1);
    while (counts.get(incoming) > 1) {
      const leaving = text[left];
      counts.set(leaving, counts.get(leaving) - 1);
      left += 1;
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

printSection('Frequency map: longest substring without repeats');
assert.equal(longestUniqueSubstring('abcabcbb'), 3);
assert.equal(longestUniqueSubstring('pwwkew'), 3);
assert.equal(longestUniqueSubstring('bbbbb'), 1);
assert.equal(longestUniqueSubstring(''), 0);
console.log('"pwwkew":', longestUniqueSubstring('pwwkew'));

// Example 5: counting the work, brute force against the window
printSection('Counting the work (1000 numbers, windows of 100)');
const length = 1000;
const windowSize = 100;
// Brute force adds up every window from scratch: (length - windowSize + 1) windows of windowSize items.
const bruteForceOperations = (length - windowSize + 1) * windowSize;
// The window builds the first window once, then does one addition and one subtraction per step.
const windowOperations = windowSize + 2 * (length - windowSize);
assert.equal(bruteForceOperations, 90100);
assert.equal(windowOperations, 1900);
console.log('brute force operations:', bruteForceOperations);
console.log('window operations:', windowOperations);

// The window agrees with brute force on non-negative data (deterministic self-check)

function longestRunBruteForce(numbers, budget) {
  let longest = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let total = 0;
    for (let end = start; end < numbers.length; end += 1) {
      total += numbers[end];
      if (total <= budget && end - start + 1 > longest) {
        longest = end - start + 1;
      }
    }
  }
  return longest;
}

function makeGenerator(seed) {
  let state = seed;
  return function nextNumber(limit) {
    state = (state * 16807) % 2147483647;
    return state % limit;
  };
}

printSection('The window agrees with brute force');
const nextNumber = makeGenerator(2024);
let rounds = 0;
for (; rounds < 300; rounds += 1) {
  const numbers = [];
  const length = nextNumber(10);
  for (let index = 0; index < length; index += 1) {
    numbers.push(nextNumber(6)); // non-negative only
  }
  const budget = nextNumber(15);
  assert.equal(longestRunWithinBudget(numbers, budget), longestRunBruteForce(numbers, budget));
}
console.log('non-negative inputs compared with brute force:', rounds);

// Recognition: a negative number breaks the shrink rule

printSection('When the data has negative numbers');
const withNegative = [5, -4, 1];
// The whole array adds up to 2, so a run of length 3 fits a budget of 2.
assert.equal(longestRunBruteForce(withNegative, 2), 3);
// The window threw the 5 away at once, and the later -4 could never bring it back.
assert.equal(longestRunWithinBudget(withNegative, 2), 2);
console.log('brute force:', longestRunBruteForce(withNegative, 2));
console.log('window (wrong here):', longestRunWithinBudget(withNegative, 2));

console.log('');
console.log('All sliding-window examples passed.');
