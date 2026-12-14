// Runnable examples for the "Test Cases, Edge Cases and Boundary Conditions" lesson.
// Run with: node examples.js

const assert = require('node:assert/strict');

// ---------------------------------------------------------------- 1. requirement -> test table
function ticketPrice(age) {
  if (typeof age !== 'number') {
    throw new TypeError(`age must be a number, but got ${typeof age}`);
  }
  if (!Number.isInteger(age) || age < 0 || age > 120) {
    throw new RangeError(`age must be a whole number from 0 to 120, but got ${age}`);
  }
  if (age < 12) {
    return 5;
  }
  if (age < 65) {
    return 9;
  }
  return 6;
}

const validCases = [
  { name: 'typical child', args: [8], expected: 5 },
  { name: 'typical adult', args: [30], expected: 9 },
  { name: 'typical senior', args: [80], expected: 6 },
  { name: 'lowest age allowed', args: [0], expected: 5 },
  { name: 'just below 12', args: [11], expected: 5 },
  { name: 'exactly 12', args: [12], expected: 9 },
  { name: 'just below 65', args: [64], expected: 9 },
  { name: 'exactly 65', args: [65], expected: 6 },
  { name: 'highest age allowed', args: [120], expected: 6 },
];

for (const testCase of validCases) {
  assert.equal(ticketPrice(...testCase.args), testCase.expected, testCase.name);
}
assert.throws(() => ticketPrice(-1), { name: 'RangeError', message: 'age must be a whole number from 0 to 120, but got -1' });
assert.throws(() => ticketPrice(7.5), { name: 'RangeError' });
assert.throws(() => ticketPrice('30'), { name: 'TypeError', message: 'age must be a number, but got string' });

// ---------------------------------------------------------------- 2. a tiny test runner
function isSame(actual, expected) {
  try {
    assert.deepEqual(actual, expected);
    return true;
  } catch (error) {
    return false;
  }
}

function show(value) {
  return typeof value === 'number' || value === undefined ? String(value) : JSON.stringify(value);
}

function runTests(fn, cases) {
  const report = { passed: 0, failed: 0, failures: [] };
  for (const testCase of cases) {
    let actual;
    try {
      actual = fn(...testCase.args);
    } catch (error) {
      report.failed += 1;
      report.failures.push(`${testCase.name}: threw ${error.name}`);
      continue;
    }
    if (isSame(actual, testCase.expected)) {
      report.passed += 1;
    } else {
      report.failed += 1;
      report.failures.push(`${testCase.name}: expected ${show(testCase.expected)} but got ${show(actual)}`);
    }
  }
  return report;
}

assert.deepEqual(runTests(ticketPrice, validCases), { passed: 9, failed: 0, failures: [] });

function ticketPriceBuggy(age) {
  return age <= 12 ? 5 : ticketPrice(age);
}

const buggyReport = runTests(ticketPriceBuggy, validCases);
assert.equal(buggyReport.failed, 1);
assert.deepEqual(buggyReport.failures, ['exactly 12: expected 9 but got 5']);

const crashReport = runTests((text) => text[0].toUpperCase(), [{ name: 'empty text', args: [''], expected: '' }]);
assert.deepEqual(crashReport.failures, ['empty text: threw TypeError']);

// ---------------------------------------------------------------- 3. off-by-one: sizes 0, 1, 2
function joinWithCommas(items) {
  let text = '';
  for (let index = 0; index < items.length; index += 1) {
    if (index > 0) {
      text += ',';
    }
    text += items[index];
  }
  return text;
}

assert.equal(joinWithCommas([]), '');
assert.equal(joinWithCommas(['a']), 'a');
assert.equal(joinWithCommas(['a', 'b']), 'a,b');
assert.equal(joinWithCommas(['a', 'b', 'c']), 'a,b,c');

// ---------------------------------------------------------------- 4. fast formula against a slow trusted loop
function sumUpToSlow(limit) {
  let total = 0;
  for (let number = 1; number <= limit; number += 1) {
    total += number;
  }
  return total;
}

function firstDisagreement(fast, trusted, low, high) {
  for (let input = low; input <= high; input += 1) {
    if (fast(input) !== trusted(input)) {
      return { input: input, fast: fast(input), trusted: trusted(input) };
    }
  }
  return null;
}

assert.deepEqual(firstDisagreement((limit) => (limit * (limit - 1)) / 2, sumUpToSlow, 0, 100), { input: 1, fast: 0, trusted: 1 });
assert.equal(firstDisagreement((limit) => (limit * (limit + 1)) / 2, sumUpToSlow, 0, 100), null);

// ---------------------------------------------------------------- 5. JavaScript's own edge cases
assert.equal(0.1 + 0.2 === 0.3, false);
assert.ok(Math.abs(0.1 + 0.2 - 0.3) <= 0.000001);
assert.equal(Object.is(-5 % 5, -0), true);
assert.throws(() => assert.equal(-5 % 5, 0), { name: 'AssertionError' });
assert.equal(((-5 % 5) + 5) % 5, 0);
assert.throws(() => assert.equal([1, 2], [1, 2]), { name: 'AssertionError' });
assert.equal(Number.MAX_SAFE_INTEGER + 1, Number.MAX_SAFE_INTEGER + 2);

// ---------------------------------------------------------------- 6. repeatable "random" numbers from a seed
function makeSeededRandom(seed) {
  let state = seed;
  return function nextNumber() {
    state = (state * 1664525 + 1013904223) % 4294967296;
    return state / 4294967296;
  };
}

const first = makeSeededRandom(42);
const second = makeSeededRandom(42);
for (let step = 0; step < 5; step += 1) {
  const value = first();
  assert.equal(value, second());
  assert.ok(value >= 0 && value < 1);
}

console.log('All examples passed');
