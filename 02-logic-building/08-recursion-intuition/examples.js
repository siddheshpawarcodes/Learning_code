'use strict';

// Runnable demonstration for "Basic Recursion Intuition".
// Run it with:  node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------------------
// 1. The first recursive function: sumTo(n) = n + sumTo(n - 1), stopping at 0.
// ---------------------------------------------------------------------------
function sumTo(n) {
  if (n === 0) {
    return 0; // base case: nothing left to add
  }
  return n + sumTo(n - 1); // recursive case: n plus the answer for a smaller n
}

// The same function, with printing added so that we can watch every call.
// `depth` only controls how far each line is indented; it is not part of the idea.
function sumToTraced(n, depth = 0) {
  const indent = '  '.repeat(depth);
  console.log(indent + 'sumTo(' + n + ')');
  if (n === 0) {
    console.log(indent + 'returns 0');
    return 0;
  }
  const smallerSum = sumToTraced(n - 1, depth + 1);
  const answer = n + smallerSum;
  console.log(indent + 'returns ' + n + ' + ' + smallerSum + ' = ' + answer);
  return answer;
}

console.log('--- 1. sumTo ---');
console.log('result:', sumToTraced(3));
assert.equal(sumTo(3), 6);
assert.equal(sumTo(0), 0); // the base case alone
assert.equal(sumTo(100), 5050);

// ---------------------------------------------------------------------------
// 2. Factorial: recursion and a loop give the same answers.
// ---------------------------------------------------------------------------
function factorialLoop(n) {
  let result = 1;
  for (let factor = 2; factor <= n; factor++) {
    result = result * factor;
  }
  return result;
}

function factorialRecursive(n) {
  if (n === 0) {
    return 1; // 0! is 1, the "multiply by nothing" answer
  }
  return n * factorialRecursive(n - 1);
}

console.log('--- 2. Factorial: loop and recursion ---');
for (let n = 0; n <= 5; n++) {
  console.log(n + '! = ' + factorialRecursive(n) + ' (loop: ' + factorialLoop(n) + ')');
  assert.equal(factorialRecursive(n), factorialLoop(n));
}
assert.equal(factorialRecursive(10), 3628800);

// ---------------------------------------------------------------------------
// 3. Work before the call, or after it: the order of the output flips.
// ---------------------------------------------------------------------------
function printDown(n) {
  if (n === 0) {
    return;
  }
  console.log(n); // before the recursive call
  printDown(n - 1);
}

function printUp(n) {
  if (n === 0) {
    return;
  }
  printUp(n - 1);
  console.log(n); // after the recursive call
}

console.log('--- 3. Before or after ---');
console.log('printDown(3):');
printDown(3);
console.log('printUp(3):');
printUp(3);

// ---------------------------------------------------------------------------
// 4. Text: reverse a word by reversing everything after its first letter.
// ---------------------------------------------------------------------------
function reverseText(text) {
  if (text === '') {
    return ''; // base case: the empty text is its own reverse
  }
  const firstLetter = text[0];
  const rest = text.slice(1);
  return reverseText(rest) + firstLetter; // the first letter goes to the back
}

console.log('--- 4. Reverse text ---');
console.log(reverseText('stressed'));
assert.equal(reverseText('stressed'), 'desserts');
assert.equal(reverseText('abc'), 'cba');
assert.equal(reverseText(''), '');
assert.equal(reverseText('a'), 'a');

// ---------------------------------------------------------------------------
// 5. Euclid's GCD: the loop from the previous topic, written recursively.
// ---------------------------------------------------------------------------
function gcdLoop(a, b) {
  while (b !== 0) {
    const remainder = a % b;
    a = b;
    b = remainder;
  }
  return a;
}

function gcdRecursive(a, b) {
  if (b === 0) {
    return a; // base case: nothing left to divide by
  }
  return gcdRecursive(b, a % b); // the same pair of values the loop would move to
}

console.log('--- 5. GCD ---');
console.log('gcd(48, 18):', gcdRecursive(48, 18), '(loop:', gcdLoop(48, 18) + ')');
assert.equal(gcdRecursive(48, 18), 6);
assert.equal(gcdRecursive(48, 18), gcdLoop(48, 18));
assert.equal(gcdRecursive(7, 0), 7);
assert.equal(gcdRecursive(0, 5), 5);

// ---------------------------------------------------------------------------
// 6. A missing base case: the calls never stop, and JavaScript gives up.
// ---------------------------------------------------------------------------
function countForever(n) {
  return 1 + countForever(n + 1); // no base case at all
}

console.log('--- 6. No base case ---');
try {
  countForever(1);
} catch (error) {
  console.log(error.name + ': ' + error.message);
  assert.equal(error instanceof RangeError, true);
}

console.log('All examples passed.');
