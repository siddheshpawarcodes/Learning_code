'use strict';

// Runnable examples for the Brute Force vs Optimized Solutions lesson.
// Run with:  node examples.js
// Every claim in the lesson is asserted. The last line is printed only if all of them hold.

const assert = require('node:assert/strict');

let steps = 0; // basic operations counted since the last measure() call

function measure(run) {
  steps = 0;
  const answer = run();
  return { answer: answer, steps: steps };
}

function buildList(length, makeValue) {
  const list = [];
  for (let index = 0; index < length; index += 1) {
    list.push(makeValue(index));
  }
  return list;
}

// Example 1: duplicate check, pairs against a Set (early exit and hashing)
function hasRepeatBrute(names) {
  for (let first = 0; first < names.length; first += 1) {
    for (let second = first + 1; second < names.length; second += 1) {
      steps += 1; // one comparison
      if (names[first] === names[second]) {
        return true; // early exit
      }
    }
  }
  return false;
}

function hasRepeatSet(names) {
  const seen = new Set();
  for (const name of names) {
    steps += 1; // one look-up
    if (seen.has(name)) {
      return true;
    }
    seen.add(name);
  }
  return false;
}

const distinct = buildList(1000, (index) => index);
const repeatAtStart = distinct.slice();
repeatAtStart[1] = repeatAtStart[0];
const repeatAtEnd = distinct.slice();
repeatAtEnd[999] = repeatAtEnd[998];
assert.deepEqual(measure(() => hasRepeatBrute(repeatAtStart)), { answer: true, steps: 1 });
assert.deepEqual(measure(() => hasRepeatSet(repeatAtStart)), { answer: true, steps: 2 });
assert.deepEqual(measure(() => hasRepeatBrute(distinct)), { answer: false, steps: 499500 });
assert.deepEqual(measure(() => hasRepeatSet(distinct)), { answer: false, steps: 1000 });
assert.equal(measure(() => hasRepeatBrute(repeatAtEnd)).steps, 499500);
assert.equal(measure(() => hasRepeatSet(repeatAtEnd)).steps, 1000);
console.log('duplicates: no repeat -> brute 499500 steps, set 1000; repeat at the start -> brute 1, set 2');

// Example 2: many range totals, re-adding against prefix sums
function rangeTotalsBrute(numbers, ranges) {
  return ranges.map((range) => {
    let total = 0;
    for (let index = range[0]; index <= range[1]; index += 1) {
      steps += 1; // one addition
      total += numbers[index];
    }
    return total;
  });
}

function rangeTotalsPrefix(numbers, ranges) {
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    steps += 1; // one addition while building the table
    prefix.push(prefix[index] + numbers[index]);
  }
  return ranges.map((range) => {
    steps += 1; // one subtraction per question
    return prefix[range[1] + 1] - prefix[range[0]];
  });
}

const sales = buildList(1000, (day) => (day + 1) % 7);
const questions = buildList(500, (start) => [start, 999 - start]);
const slowTotals = measure(() => rangeTotalsBrute(sales, questions));
const fastTotals = measure(() => rangeTotalsPrefix(sales, questions));
assert.deepEqual(slowTotals.answer, fastTotals.answer);
assert.deepEqual([slowTotals.steps, fastTotals.steps], [250500, 1500]);
assert.deepEqual(rangeTotalsPrefix([3, 1, 4, 1, 5], [[1, 3], [0, 0], [0, 4]]), [6, 3, 14]);
console.log('range totals: brute 250500 steps, prefix sums 1500');

// Example 3: caching the stair-climbing recursion
function waysPlain(stairs) {
  steps += 1; // one call
  return stairs <= 1 ? 1 : waysPlain(stairs - 1) + waysPlain(stairs - 2);
}

function waysCached(stairs, cache) {
  steps += 1; // one call
  if (stairs <= 1) {
    return 1;
  }
  if (!cache.has(stairs)) {
    cache.set(stairs, waysCached(stairs - 1, cache) + waysCached(stairs - 2, cache));
  }
  return cache.get(stairs);
}

assert.deepEqual(measure(() => waysPlain(4)), { answer: 5, steps: 9 });
assert.deepEqual(measure(() => waysCached(4, new Map())), { answer: 5, steps: 7 });
assert.deepEqual(measure(() => waysPlain(20)), { answer: 10946, steps: 21891 });
assert.deepEqual(measure(() => waysCached(20, new Map())), { answer: 10946, steps: 39 });
console.log('stairs 20: plain 21891 calls, cached 39 calls');

// Example 4: one task (pair with a target sum), three levers
function pairBrute(prices, target) {
  for (let first = 0; first < prices.length; first += 1) {
    for (let second = first + 1; second < prices.length; second += 1) {
      steps += 1;
      if (prices[first] + prices[second] === target) {
        return true;
      }
    }
  }
  return false;
}

function pairSet(prices, target) {
  const seen = new Set();
  for (const price of prices) {
    steps += 1;
    if (seen.has(target - price)) {
      return true;
    }
    seen.add(price);
  }
  return false;
}

function pairTwoIndexes(sortedPrices, target) {
  let left = 0;
  let right = sortedPrices.length - 1;
  while (left < right) {
    steps += 1;
    const sum = sortedPrices[left] + sortedPrices[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

const prices = buildList(2000, (item) => (item + 1) * 3);
assert.deepEqual([3001, 9].map((target) => measure(() => pairBrute(prices, target)).steps), [1999000, 1]);
assert.deepEqual([3001, 9].map((target) => measure(() => pairSet(prices, target)).steps), [2000, 2]);
assert.deepEqual([3001, 9].map((target) => measure(() => pairTwoIndexes(prices, target)).steps), [1999, 1999]);
console.log('pair sums, no pair: brute 1999000, set 2000, two indexes 1999');

// Example 5: verify against the brute force on every small input
function allLists(maxLength, maxValue) {
  const lists = [[]];
  const base = maxValue + 1;
  for (let length = 1; length <= maxLength; length += 1) {
    for (let code = 0; code < base ** length; code += 1) {
      let rest = code;
      lists.push(buildList(length, () => {
        const digit = rest % base; // read the code like a number written in this base
        rest = Math.floor(rest / base);
        return digit;
      }));
    }
  }
  return lists;
}

const lists = allLists(4, 3);
assert.equal(lists.length, 341);
let setDisagreements = 0;
let indexDisagreements = 0;
let sortedCopyDisagreements = 0;
let firstFailure = null;
for (const list of lists) {
  const sortedCopy = list.slice().sort((a, b) => a - b);
  for (let target = 0; target <= 6; target += 1) {
    const expected = pairBrute(list, target);
    setDisagreements += pairSet(list, target) === expected ? 0 : 1;
    sortedCopyDisagreements += pairTwoIndexes(sortedCopy, target) === expected ? 0 : 1;
    if (pairTwoIndexes(list, target) !== expected) {
      indexDisagreements += 1;
      firstFailure = firstFailure || list.join(',') + ' with target ' + target;
    }
  }
}
assert.deepEqual([setDisagreements, indexDisagreements, sortedCopyDisagreements], [0, 334, 0]);
assert.equal(firstFailure, '1,0,0 with target 0');
console.log('verification: set 0 disagreements; two indexes on unsorted lists 334; on sorted copies 0');
console.log('smallest failing input: ' + firstFailure);

console.log('All brute-force-vs-optimized examples passed.');
