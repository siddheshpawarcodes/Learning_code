'use strict';

// Runnable examples for the "What an Algorithm Is and How to Measure Efficiency" lesson.
// Run with:  node examples.js
// Nothing here uses a clock or random numbers. Every number printed is a COUNT of steps,
// so the output is identical on every computer and every run. Assertions check the lesson's claims.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

function row(...cells) {
  return cells.map((cell) => String(cell).padStart(9)).join('');
}

function buildRange(n, multiplier) {
  const items = [];
  for (let value = 1; value <= n; value += 1) {
    items.push(value * multiplier);
  }
  return items;
}

// Example 1: the same answer, two algorithms, counted.
// Rule: one step = one arithmetic operation that builds the answer.
function sumByLoop(n) {
  let total = 0;
  let steps = 0;
  for (let number = 1; number <= n; number += 1) {
    total += number;
    steps += 1; // one addition
  }
  return { total, steps };
}

function sumByFormula(n) {
  return { total: (n * (n + 1)) / 2, steps: 3 }; // multiply, add, divide
}

printSection('Sum of 1..n, two algorithms');
console.log(row('n', 'loop', 'formula'));
for (const n of [1, 10, 100, 1000]) {
  const byLoop = sumByLoop(n);
  const byFormula = sumByFormula(n);
  assert.equal(byLoop.total, byFormula.total); // correctness first
  console.log(row(n, byLoop.steps, byFormula.steps));
}

// Example 2: linear search, best, worst and average case.
function linearSearchSteps(items, target) {
  let steps = 0;
  for (let index = 0; index < items.length; index += 1) {
    steps += 1; // one look at one item
    if (items[index] === target) {
      return { index, steps };
    }
  }
  return { index: -1, steps };
}

function totalStepsForEveryHit(items) {
  let total = 0;
  for (const item of items) {
    total += linearSearchSteps(items, item).steps;
  }
  return total;
}

printSection('Linear search: best, worst, average');
const queue = [40, 15, 70, 25, 90, 35, 60, 10];
assert.equal(linearSearchSteps(queue, 40).steps, 1); // best: first item
assert.equal(linearSearchSteps(queue, 10).steps, 8); // worst: last item
assert.equal(linearSearchSteps(queue, 99).steps, 8); // worst: missing
assert.equal(totalStepsForEveryHit(queue), 36); // 1 + 2 + ... + 8
console.log(row('n', 'best', 'worst', 'average'));
for (const n of [10, 100, 1000]) {
  const items = buildRange(n, 1);
  const average = totalStepsForEveryHit(items) / n;
  assert.equal(average, (n + 1) / 2);
  console.log(row(n, linearSearchSteps(items, 1).steps, linearSearchSteps(items, n).steps, average));
}

// Example 3: a gallery of growth, counted.
function stepsToReadFirst(n) {
  return n >= 1 ? 1 : 0;
}
function stepsToHalve(n) {
  let steps = 0;
  for (let remaining = n; remaining > 1; remaining = Math.floor(remaining / 2)) {
    steps += 1;
  }
  return steps;
}

function stepsToScan(n) {
  let steps = 0;
  for (let index = 0; index < n; index += 1) {
    steps += 1;
  }
  return steps;
}

function stepsToComparePairs(n) {
  let steps = 0;
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      steps += 1;
    }
  }
  return steps;
}

function stepsToTrySwitches(n) {
  let steps = 0;
  for (let setting = 0; setting < 2 ** n; setting += 1) {
    steps += 1; // one on/off setting of n switches
  }
  return steps;
}

printSection('A gallery of growth');
console.log(row('n', 'first', 'halve', 'scan', 'pairs', 'switches'));
for (const n of [2, 4, 8, 16, 20]) {
  console.log(row(n, stepsToReadFirst(n), stepsToHalve(n), stepsToScan(n), stepsToComparePairs(n), stepsToTrySwitches(n)));
}
// The doubling test: what happens to the steps when n doubles from 8 to 16?
assert.equal(stepsToReadFirst(16), stepsToReadFirst(8));
assert.equal(stepsToHalve(16), stepsToHalve(8) + 1);
assert.equal(stepsToScan(16), 2 * stepsToScan(8));
assert.equal(stepsToComparePairs(16), 120); // 28 at n = 8: a little over four times
assert.equal(stepsToTrySwitches(16), 256 * stepsToTrySwitches(8));

// Example 4: comparing two algorithms. Worst case for both: no duplicates, no early stop.
function hasDuplicateByPairs(items) {
  let steps = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      steps += 1; // one comparison of two items
      if (items[first] === items[second]) {
        return { found: true, steps };
      }
    }
  }
  return { found: false, steps };
}

function hasDuplicateBySet(items) {
  const seen = new Set();
  let steps = 0;
  for (const item of items) {
    steps += 1; // one Set check per item (we treat a Set check as one step)
    if (seen.has(item)) {
      return { found: true, steps };
    }
    seen.add(item);
  }
  return { found: false, steps };
}

printSection('Duplicates: pairs versus a Set');
console.log(row('n', 'pairs', 'set'));
for (const n of [10, 100, 1000]) {
  const distinct = buildRange(n, 3);
  const byPairs = hasDuplicateByPairs(distinct);
  const bySet = hasDuplicateBySet(distinct);
  assert.equal(byPairs.found, bySet.found);
  assert.equal(byPairs.steps, (n * (n - 1)) / 2);
  assert.equal(bySet.steps, n);
  console.log(row(n, byPairs.steps, bySet.steps));
}

console.log('');
console.log('All measuring-algorithm-efficiency examples passed.');
