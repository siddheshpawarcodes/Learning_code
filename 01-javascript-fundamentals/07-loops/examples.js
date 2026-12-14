// Runnable examples for the Loops lesson. Run with: node examples.js
const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n== ' + title + ' ==');
}

// ---------------------------------------------------------------------------
heading('1. for: a times table');
for (let multiplier = 1; multiplier <= 5; multiplier++) {
  console.log('4 x ' + multiplier + ' = ' + 4 * multiplier);
}

// Counting the trips: i < b runs b - a times, i <= b runs b - a + 1 times.
let tripsWithLess = 0;
for (let i = 2; i < 7; i++) {
  tripsWithLess++;
}
let tripsWithLessOrEqual = 0;
for (let i = 2; i <= 7; i++) {
  tripsWithLessOrEqual++;
}
assert.equal(tripsWithLess, 5);
assert.equal(tripsWithLessOrEqual, 6);

// A loop whose first check is false runs its body zero times.
let zeroTrips = 0;
for (let i = 5; i < 5; i++) {
  zeroTrips++;
}
assert.equal(zeroTrips, 0);

// ---------------------------------------------------------------------------
heading('2. An accumulator that remembers across trips');
let total = 0;
for (let number = 1; number <= 5; number++) {
  total = total + number;
  console.log('number', number, 'total', total);
}
console.log('Sum of 1 to 5:', total);
assert.equal(total, 15);

let product = 1; // a product starts at 1, not 0
for (let factor = 1; factor <= 4; factor++) {
  product = product * factor;
}
assert.equal(product, 24);

// ---------------------------------------------------------------------------
heading('3. while: the number of trips is not known in advance');
let battery = 60;
let hours = 0;
while (battery >= 20) {
  battery = battery - 12;
  hours = hours + 1;
  console.log('hour', hours, 'battery', battery);
}
console.log('Hours until below 20:', hours);
assert.equal(hours, 4);
assert.equal(battery, 12); // the check happens BEFORE each trip, so it can end below 20

// ---------------------------------------------------------------------------
heading('4. Walking along a string, with continue and break');
const message = 'hi you!';
let printedPositions = 0;
for (let index = 0; index < message.length; index++) {
  const letter = message[index];
  if (letter === '!') {
    break; // leave the loop for good
  }
  if (letter === ' ') {
    continue; // skip this trip only; the update index++ still runs
  }
  console.log(index + ': ' + letter);
  printedPositions++;
}
assert.equal(printedPositions, 5);

// Visiting a string backwards: from length - 1 down to 0.
let backwards = '';
const word = 'abc';
for (let index = word.length - 1; index >= 0; index--) {
  backwards = backwards + word[index];
}
assert.equal(backwards, 'cba');

// ---------------------------------------------------------------------------
heading('5. do...while runs its body at least once');
let digitCount = 0;
let remaining = 0;
do {
  digitCount = digitCount + 1;
  remaining = Math.floor(remaining / 10);
} while (remaining > 0);
console.log('do...while says:', digitCount);

let wrongCount = 0;
let leftover = 0;
while (leftover > 0) {
  wrongCount = wrongCount + 1;
  leftover = Math.floor(leftover / 10);
}
console.log('while says:', wrongCount);
assert.equal(digitCount, 1);
assert.equal(wrongCount, 0);

// ---------------------------------------------------------------------------
heading('6. A safe look at the two classic bugs');
// Off by one: "<" leaves out the last number.
let tooSmall = 0;
for (let number = 1; number < 4; number++) {
  tooSmall = tooSmall + number;
}
assert.equal(tooSmall, 6); // the sum of 1 to 4 should be 10

// Reading past the end of a string joins 'undefined' into the text.
let copy = '';
for (let index = 0; index <= word.length; index++) {
  copy = copy + word[index];
}
assert.equal(copy, 'abcundefined');

// A guard counter makes an endless-loop bug stop itself, so we can look at it.
let count = 1;
let guard = 0;
while (count <= 3 && guard < 5) {
  guard++; // the real update (count++) is "forgotten" on purpose
}
assert.equal(guard, 5);
console.log('The loop was only stopped by the guard:', guard, 'trips and count is still', count);

console.log('\nAll loop examples passed.');
