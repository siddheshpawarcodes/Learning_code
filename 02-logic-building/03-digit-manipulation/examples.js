'use strict';

// Runnable demonstration for "Number and Digit Manipulation".
// Run it with:  node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------------------
// 1. The two moves: read the last digit, drop the last digit.
// ---------------------------------------------------------------------------
console.log('--- 1. The two moves ---');
const n = 4705;
console.log('last digit of', n, 'is', n % 10);
console.log('without its last digit:', Math.floor(n / 10));
assert.equal(n % 10, 5);
assert.equal(n / 10, 470.5); // plain division keeps the decimals
assert.equal(Math.floor(n / 10), 470); // floor throws them away

// ---------------------------------------------------------------------------
// 2. The digit-peeling loop: digits arrive from right to left.
// ---------------------------------------------------------------------------
function digitsRightToLeft(number) {
  const digits = [];
  while (number > 0) {
    const digit = number % 10; // 1. read
    digits.push(digit); // 2. use
    number = Math.floor(number / 10); // 3. drop
  }
  return digits;
}

console.log('--- 2. Peeling ---');
console.log('digits of 4705, right to left:', digitsRightToLeft(4705));
assert.deepEqual(digitsRightToLeft(4705), [5, 0, 7, 4]);
assert.deepEqual(digitsRightToLeft(0), []); // a while loop never runs for 0

// ---------------------------------------------------------------------------
// 3. Counting and summing; zero needs a do...while to count as one digit.
// ---------------------------------------------------------------------------
function countDigits(number) {
  let count = 0;
  do {
    count = count + 1;
    number = Math.floor(number / 10);
  } while (number > 0);
  return count;
}

function sumOfDigits(number) {
  let total = 0;
  while (number > 0) {
    total = total + (number % 10);
    number = Math.floor(number / 10);
  }
  return total;
}

console.log('--- 3. Count and sum ---');
console.log('4705 has', countDigits(4705), 'digits that add up to', sumOfDigits(4705));
assert.equal(countDigits(4705), 4);
assert.equal(sumOfDigits(4705), 16);
assert.equal(countDigits(0), 1);
assert.equal(sumOfDigits(0), 0);

// ---------------------------------------------------------------------------
// 4. Reversing: build with  reversed * 10 + digit  (the calculator display).
// ---------------------------------------------------------------------------
function reverseNumber(number) {
  let reversed = 0;
  while (number > 0) {
    reversed = reversed * 10 + (number % 10);
    number = Math.floor(number / 10);
  }
  return reversed;
}

console.log('--- 4. Reverse ---');
console.log('reverse of 4705 is', reverseNumber(4705));
console.log('reverse of 1200 is', reverseNumber(1200), '(the zeros vanish)');
assert.equal(reverseNumber(4705), 5074);
assert.equal(reverseNumber(1200), 21);
assert.equal(reverseNumber(0), 0);

// ---------------------------------------------------------------------------
// 5. Negative numbers: the remainder keeps the sign, floor rounds downwards.
// ---------------------------------------------------------------------------
console.log('--- 5. Negatives ---');
console.log('-123 % 10 =', -123 % 10, '| floor(-123 / 10) =', Math.floor(-123 / 10));
assert.equal(-123 % 10, -3);
assert.equal(Math.floor(-123 / 10), -13);
assert.equal(Math.trunc(-123 / 10), -12);

function sumOfDigitsOfInteger(number) {
  return sumOfDigits(Math.abs(number)); // remove the sign once, then reuse the loop
}

console.log('digit sum of -305 is', sumOfDigitsOfInteger(-305));
assert.equal(sumOfDigitsOfInteger(-305), 8);
assert.equal(sumOfDigitsOfInteger(305), 8);

// ---------------------------------------------------------------------------
// 6. Keeping the original: a Harshad number is divisible by its digit sum.
// ---------------------------------------------------------------------------
function isHarshadNumber(number) {
  if (number < 1) {
    return false; // avoids  0 % 0  (NaN)
  }
  // sumOfDigits works on its own copy of the value, so `number` is still intact here.
  return number % sumOfDigits(number) === 0;
}

console.log('--- 6. Keeping the original ---');
console.log('18 is Harshad:', isHarshadNumber(18), '| 19 is Harshad:', isHarshadNumber(19));
assert.equal(isHarshadNumber(18), true);
assert.equal(isHarshadNumber(19), false);
assert.equal(isHarshadNumber(0), false);

// ---------------------------------------------------------------------------
// 7. Position from the left: build a place value, then divide.
// ---------------------------------------------------------------------------
function leftmostDigit(number) {
  let place = 1;
  while (place * 10 <= number) {
    place = place * 10;
  }
  return Math.floor(number / place);
}

console.log('--- 7. Leftmost digit ---');
console.log('leftmost digit of 4705 is', leftmostDigit(4705));
assert.equal(leftmostDigit(4705), 4);
assert.equal(leftmostDigit(9), 9);
assert.equal(leftmostDigit(1000), 1);

// ---------------------------------------------------------------------------
// 8. The string shortcut gives the same count, but through text.
// ---------------------------------------------------------------------------
console.log('--- 8. Comparison with the string shortcut ---');
const byText = String(4705).length;
console.log('digit count by text:', byText, '| by arithmetic:', countDigits(4705));
assert.equal(byText, countDigits(4705));
assert.equal(String(-45).length, 3); // the minus sign is counted too
assert.equal('5' + 3, '53'); // a character is text, so + joins instead of adding

console.log('All examples passed.');
