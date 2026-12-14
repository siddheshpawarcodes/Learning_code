// Run with: node examples.js
// Reusable helpers and function composition: every claim in lesson.md is checked here.
const assert = require('node:assert/strict');

// --- Example 1: a toolbox of small helpers ---------------------------------

// Changes the array it receives (the name says so) and hands nothing back.
function swap(items, i, j) {
  const spare = items[i];
  items[i] = items[j];
  items[j] = spare;
}

// Whole numbers from start up to, but not including, end. `step` defaults to 1.
function range(start, end, step = 1) {
  const numbers = [];
  for (let value = start; value < end; value += step) {
    numbers.push(value);
  }
  return numbers;
}

function sum(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function clamp(value, low, high) {
  if (value < low) return low;
  if (value > high) return high;
  return value;
}

function isPrime(n) {
  if (n < 2) return false;
  for (let divisor = 2; divisor * divisor <= n; divisor += 1) { // stop at the square root
    if (n % divisor === 0) return false;
  }
  return true;
}

// Cuts a list into pieces of `size`; the last piece may be shorter.
function chunk(items, size) {
  const pieces = [];
  for (let start = 0; start < items.length; start += size) {
    pieces.push(items.slice(start, start + size));
  }
  return pieces;
}

const letters = ['a', 'b', 'c'];
swap(letters, 0, 2);
assert.deepEqual(letters, ['c', 'b', 'a']);
assert.deepEqual(range(0, 10, 3), [0, 3, 6, 9]);
assert.equal(sum(range(1, 6)), 15);
assert.deepEqual([clamp(130, 0, 100), clamp(-5, 0, 100), clamp(42, 0, 100)], [100, 0, 42]);
assert.deepEqual([isPrime(1), isPrime(29), isPrime(91)], [false, true, false]);
assert.deepEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
console.log('Example 1: helpers ok');

// --- Example 2: functions are values, callbacks, higher-order functions ----

const double = (n) => n * 2;

// A higher-order function: it receives a function and calls it.
function applyTwice(operation, value) {
  return operation(operation(value));
}
assert.equal(applyTwice(double, 5), 20);
assert.equal(applyTwice((text) => text + '!', 'hi'), 'hi!!');

const operations = { add: (a, b) => a + b, multiply: (a, b) => a * b };
assert.equal(operations.multiply(3, 4), 12);
console.log('Example 2: functions as values ok');

// --- Example 3: map, filter and reduce written by hand ---------------------

function mapItems(items, transform) {
  const results = [];
  for (const item of items) results.push(transform(item));
  return results;
}

function filterItems(items, keepItem) {
  const kept = [];
  for (const item of items) {
    if (keepItem(item)) kept.push(item);
  }
  return kept;
}

function reduceItems(items, combine, start) {
  let accumulator = start;
  for (const item of items) {
    accumulator = combine(accumulator, item);
  }
  return accumulator;
}

function countBy(items, getKey) {
  return reduceItems(items, (counts, item) => {
    const key = getKey(item);
    counts[key] = (counts[key] || 0) + 1; // a missing key reads undefined, so start from 0
    return counts;
  }, {});
}

const numbers = [1, 2, 3, 4, 5, 6];
assert.deepEqual(mapItems(numbers, double), [2, 4, 6, 8, 10, 12]);
assert.deepEqual(filterItems(numbers, (n) => n % 2 === 0), [2, 4, 6]);
assert.equal(reduceItems(numbers, (total, n) => total + n, 0), 21);
assert.equal(reduceItems([], (total, n) => total + n, 0), 0); // the start value answers for []
const fruits = ['apple', 'banana', 'avocado', 'blueberry', 'cherry'];
const firstLetter = (word) => word[0];
assert.deepEqual(countBy(fruits, firstLetter), { a: 2, b: 2, c: 1 });
console.log('Example 3: map, filter, reduce ok');

// --- Example 4: composition and pipelines ----------------------------------

function composeTwo(outer, inner) {
  return (value) => outer(inner(value));
}

// `...steps` gathers every argument into one array (a rest parameter).
function pipe(...steps) {
  return (value) => reduceItems(steps, (current, step) => step(current), value);
}

const trim = (text) => text.trim();
const toLower = (text) => text.toLowerCase();
const joinWithDashes = (text) => text.split(' ').join('-');

assert.equal(composeTwo(double, (n) => n + 1)(5), 12); // double(5 + 1)
assert.equal(composeTwo((n) => n + 1, double)(5), 11); // double first: order matters
const makeSlug = pipe(trim, toLower, joinWithDashes);
assert.equal(makeSlug('  Hello Big World '), 'hello-big-world');
assert.equal(pipe()(7), 7); // no steps: the value passes through unchanged
console.log('Example 4: pipelines ok');

// --- Example 5: closures for factories and counters, spread arguments ------

function makeScoreKeeper(startingScore = 0) {
  let score = startingScore; // a private box, one per call of makeScoreKeeper
  return {
    add: (points) => { score += points; },
    total: () => score,
    reset: () => { score = startingScore; },
  };
}

const teamA = makeScoreKeeper();
const teamB = makeScoreKeeper(10);
teamA.add(3);
teamA.add(4);
teamB.add(1);
assert.deepEqual([teamA.total(), teamB.total()], [7, 11]); // separate boxes
teamA.reset();
assert.equal(teamA.total(), 0);

const scores = [3, 9, 4];
assert.equal(Math.max(...scores), 9); // spread scatters an array into separate arguments
assert.deepEqual([...scores, 10], [3, 9, 4, 10]); // spread inside an array literal
console.log('Example 5: closures and spread ok');
