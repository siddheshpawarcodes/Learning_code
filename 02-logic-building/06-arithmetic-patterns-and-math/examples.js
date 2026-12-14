'use strict';

// Runnable demonstration for "Arithmetic Patterns and Basic Mathematical Problem-Solving".
// Run it with:  node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------------------
// 1. Term formulas, checked against the step rule (add d, multiply by r).
// ---------------------------------------------------------------------------
console.log('--- 1. Position formulas versus step rules ---');
const first = 3;
const difference = 4;
const ratio = 2;
let arithmeticByStep = first;
let geometricByStep = first;
let triangularByStep = 0;
const rows = [];
for (let k = 1; k <= 8; k++) {
  triangularByStep = triangularByStep + k; // add one more each time
  const arithmetic = first + (k - 1) * difference; // k - 1 steps from the first term
  const geometric = first * ratio ** (k - 1);
  assert.equal(arithmetic, arithmeticByStep);
  assert.equal(geometric, geometricByStep);
  assert.equal((k * (k + 1)) / 2, triangularByStep);
  rows.push([k, arithmetic, geometric, k * k, triangularByStep].join('\t'));
  arithmeticByStep = arithmeticByStep + difference;
  geometricByStep = geometricByStep * ratio;
}
console.log('k\tarith\tgeom\tsquare\ttriangular');
console.log(rows.join('\n'));

// ---------------------------------------------------------------------------
// 2. Loop versus formula: the loop is the answer key for the formula.
// ---------------------------------------------------------------------------
console.log('--- 2. Loop versus formula ---');
for (let n = 0; n <= 200; n++) {
  let sum = 0;
  let squares = 0;
  let cubes = 0;
  let odds = 0;
  for (let k = 1; k <= n; k++) {
    sum = sum + k;
    squares = squares + k * k;
    cubes = cubes + k ** 3;
    odds = odds + (2 * k - 1);
  }
  assert.equal(sum, (n * (n + 1)) / 2);
  assert.equal(squares, (n * (n + 1) * (2 * n + 1)) / 6);
  assert.equal(cubes, ((n * (n + 1)) / 2) ** 2); // squares of the triangular numbers
  assert.equal(odds, n * n); // the first n odd numbers add up to n squared
}
console.log('sum, squares, cubes and odd numbers: formulas match the loops for n = 0..200');
assert.equal(1 + 2 + 4 + 8 + 16, 2 ** 5 - 1); // geometric sum: one less than the next power

// ---------------------------------------------------------------------------
// 3. Fibonacci with two variables.
// ---------------------------------------------------------------------------
function fibonacciAt(position) {
  let before = 0;
  let now = 1;
  for (let step = 0; step < position; step++) {
    const next = before + now; // compute first, so nothing is overwritten too early
    before = now;
    now = next;
  }
  return before;
}

console.log('--- 3. Fibonacci ---');
const firstTen = [];
for (let position = 0; position < 10; position++) {
  firstTen.push(fibonacciAt(position));
}
console.log(firstTen.join(', '));
assert.deepEqual(firstTen, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]);
assert.equal(Number.isSafeInteger(fibonacciAt(78)), true);
assert.equal(Number.isSafeInteger(fibonacciAt(79)), false); // exactness is lost here

// ---------------------------------------------------------------------------
// 4. Number bases by hand, checked against the built-in tools.
// ---------------------------------------------------------------------------
const DIGITS = '0123456789ABCDEF';

function toBase(number, base) {
  if (number === 0) {
    return '0';
  }
  let text = '';
  while (number > 0) {
    text = DIGITS[number % base] + text; // new digit goes in front
    number = Math.floor(number / base);
  }
  return text;
}

function fromBase(text, base) {
  let value = 0;
  for (let index = 0; index < text.length; index++) {
    value = value * base + DIGITS.indexOf(text[index]);
  }
  return value;
}

console.log('--- 4. Number bases ---');
console.log('37 in binary is', toBase(37, 2), 'and 255 in hex is', toBase(255, 16));
for (let n = 0; n <= 300; n++) {
  assert.equal(toBase(n, 2), n.toString(2));
  assert.equal(toBase(n, 16), n.toString(16).toUpperCase());
  assert.equal(fromBase(toBase(n, 2), 2), n);
}
assert.equal(fromBase('FF', 16), 255);

// ---------------------------------------------------------------------------
// 5. Remainders: wrapping, negatives and perfect squares.
// ---------------------------------------------------------------------------
function wrap(x, m) {
  return ((x % m) + m) % m;
}

function isPerfectSquare(n) {
  const root = Math.round(Math.sqrt(n));
  return root * root === n;
}

console.log('--- 5. Remainders and roots ---');
assert.equal(-7 % 3, -1); // JavaScript keeps the sign of the left number
assert.equal(wrap(-7, 3), 2);
assert.equal((10 + 5) % 12, 3); // the clock
assert.equal(2 ^ 3, 1); // ^ is XOR, not a power
assert.equal(2 ** 3, 8);
assert.equal(isPerfectSquare(49), true);
assert.equal(isPerfectSquare(50), false);
console.log('wrap(-7, 3) is', wrap(-7, 3), 'and 49 is a perfect square:', isPerfectSquare(49));

// ---------------------------------------------------------------------------
// 6. Floating-point care: tolerance, whole cents, safe integers.
// ---------------------------------------------------------------------------
console.log('--- 6. Floating-point care ---');
assert.notEqual(0.1 + 0.2, 0.3);
assert.equal(Math.abs(0.1 + 0.2 - 0.3) < 0.000001, true);
assert.notEqual(19.99 * 100, 1999);
assert.equal(Math.round(19.99 * 100), 1999); // round to whole cents
assert.equal(Math.round(-2.5), -2); // ties go toward positive infinity
assert.equal(Math.trunc(-2.5), -2);
assert.equal(Math.floor(-2.5), -3);
assert.equal(2 ** 53 + 1, 2 ** 53); // past the safe range, +1 is lost
console.log('0.1 + 0.2 is', 0.1 + 0.2, 'and 19.99 * 100 is', 19.99 * 100);

console.log('All example checks passed.');
