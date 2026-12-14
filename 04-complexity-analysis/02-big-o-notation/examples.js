'use strict';

// Runnable examples for the "Big O Notation: Time and Space" lesson.
// Run with:  node examples.js
// Nothing here is timed. We COUNT steps, so the output is the same on every computer.
// Every claim the lesson makes is checked with an assertion.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('\n=== ' + title + ' ===');
}

// Example 1: count the steps of four tiny functions as n doubles

function stepsReadFirst(n) {
  return 1; // one step, whatever n is
}
function stepsHalving(n) {
  let steps = 0;
  let remaining = n;
  while (remaining > 1) {
    remaining = Math.floor(remaining / 2);
    steps += 1;
  }
  return steps;
}

function stepsOnePass(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) steps += 1;
  return steps;
}

function stepsAllPairs(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) steps += 1;
  }
  return steps;
}

printSection('Steps as n doubles');
for (const n of [8, 16, 32, 64]) {
  console.log(`n=${n}: first=${stepsReadFirst(n)} halving=${stepsHalving(n)} pass=${stepsOnePass(n)} pairs=${stepsAllPairs(n)}`);
}
assert.equal(stepsAllPairs(64) / stepsAllPairs(32) > 4, true); // a little over x4, fading toward x4
assert.equal(stepsOnePass(64) / stepsOnePass(32), 2);
assert.equal(stepsHalving(64) - stepsHalving(32), 1);
console.log('pairs ratio when n doubles from 1000 to 2000:', (stepsAllPairs(2000) / stepsAllPairs(1000)).toFixed(3));

// Example 2: dropping constants and lower-order terms

function costWithExtras(n) {
  return n * n + 5 * n + 100;
}

printSection('How much of the cost is the n squared term?');
for (const n of [10, 100, 1000, 10000]) {
  const share = (100 * (n * n)) / costWithExtras(n);
  console.log(`n=${n}: cost=${costWithExtras(n)} share of n*n=${share.toFixed(1)}%`);
}

// 3n + 10 <= 4n once n >= 10, so 3n + 10 is O(n) with c = 4 and n0 = 10.
for (let n = 10; n <= 100000; n += 1) assert.equal(3 * n + 10 <= 4 * n, true);
assert.equal(3 * 9 + 10 <= 4 * 9, false); // below n0 the inequality may fail
console.log('3n + 10 <= 4n holds for every n from 10 to 100000');

// Example 3: read the code first, then check the reading by counting

function stepsSequentialLoops(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) steps += 1; // total
  for (let index = 0; index < n; index += 1) steps += 1; // largest
  return steps;
}

function stepsLoopWithHalvingInside(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) {
    for (let size = n; size > 1; size = Math.floor(size / 2)) steps += 1;
  }
  return steps;
}

printSection('Reading code, then counting (n=1024 and n=2048)');
const readings = [
  ['two loops one after the other', stepsSequentialLoops],
  ['loop with a halving loop inside', stepsLoopWithHalvingInside],
  ['every pair', stepsAllPairs],
];
for (const [label, countSteps] of readings) {
  const [small, big] = [countSteps(1024), countSteps(2048)];
  console.log(`${label}: ${small} -> ${big}, ratio ${(big / small).toFixed(2)}`);
}
assert.equal(stepsLoopWithHalvingInside(1024), 1024 * 10);

// Example 4: same time class, different auxiliary space (loop vs recursion)

function sumToByLoop(n) {
  let total = 0; // two variables, however large n is
  for (let value = 1; value <= n; value += 1) total += value;
  return total;
}

function sumToByRecursion(n, tracker) {
  tracker.depth += 1;
  tracker.deepest = Math.max(tracker.deepest, tracker.depth);
  const result = n === 0 ? 0 : n + sumToByRecursion(n - 1, tracker);
  tracker.depth -= 1;
  return result;
}

printSection('Auxiliary space: loop versus recursion');
const tracker = { depth: 0, deepest: 0 };
assert.equal(sumToByLoop(1000), sumToByRecursion(1000, tracker));
console.log('both give', sumToByLoop(1000), '| deepest recursion:', tracker.deepest, 'frames at once');
assert.equal(tracker.deepest, 1001);

// Example 5: amortized cost of push on a dynamic array that doubles

// Model: capacity starts at 1. When full, copy every item into a bigger array, then store.
// Cost of a push = 1 + items copied.
function pushCosts(pushCount, growByOne) {
  const costs = [];
  let length = 0;
  let capacity = 1;
  for (let push = 1; push <= pushCount; push += 1) {
    let copies = 0;
    if (length === capacity) {
      copies = length;
      capacity = growByOne ? capacity + 1 : capacity * 2;
    }
    costs.push(1 + copies);
    length += 1;
  }
  return costs;
}

function sumOf(numbers) {
  let total = 0;
  for (const value of numbers) total += value;
  return total;
}

printSection('Cost of each push, doubling');
console.log(pushCosts(16, false).join(' '));
const doubling = pushCosts(1000, false);
const plusOne = pushCosts(1000, true);
console.log('1000 pushes, doubling: total', sumOf(doubling), 'average', (sumOf(doubling) / 1000).toFixed(3));
console.log('1000 pushes, grow by one: total', sumOf(plusOne), 'average', (sumOf(plusOne) / 1000).toFixed(1));
assert.equal(Math.max(...doubling), 513); // one push in the run really is expensive
assert.equal(sumOf(doubling) < 3 * 1000, true);

console.log('\nAll Big O examples passed.');
