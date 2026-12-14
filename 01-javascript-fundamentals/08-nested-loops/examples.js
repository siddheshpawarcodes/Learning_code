// Nested Loops: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert.equal(actual, expected)` line is a claim the lesson makes: it stays silent when the
// claim is true and stops the program with an error when it is false.

const assert = require('node:assert/strict');

console.log('=== 1. The inner loop runs completely for every outer pass ===');

let order = '';
for (let floor = 1; floor <= 2; floor++) {
  for (let room = 1; room <= 3; room++) {
    order = order + floor + '.' + room + ' ';
  }
}
console.log(order);
assert.equal(order, '1.1 1.2 1.3 2.1 2.2 2.3 '); // the inner counter changes fastest

console.log('');
console.log('=== 2. How many times does each body run? ===');

let outerRuns = 0;
let innerRuns = 0;
for (let floor = 1; floor <= 3; floor++) {
  outerRuns++;
  for (let room = 1; room <= 4; room++) {
    innerRuns++;
  }
}
console.log('outer body:', outerRuns, 'inner body:', innerRuns);
assert.equal(outerRuns, 3);
assert.equal(innerRuns, 12); // 3 passes times 4 passes

console.log('');
console.log('=== 3. A fresh line for every row (an addition table) ===');

let table = '';
for (let row = 1; row <= 3; row++) {
  let line = ''; // reset on every outer pass, because it is about one row
  for (let column = 1; column <= 4; column++) {
    if (column > 1) {
      line = line + ' ';
    }
    line = line + (row + column);
  }
  console.log(line);
  table = table + line + '\n';
}
assert.equal(table, '2 3 4 5\n3 4 5 6\n4 5 6 7\n');

console.log('');
console.log('=== 4. Dependent bounds: four shapes of inner loop ===');

const n = 4;
let everyPair = 0; // j from 1 to n
let upToI = 0; // j from 1 to i
let unorderedPairs = 0; // j from i + 1 to n
let orderedPairs = 0; // j from 1 to n, but skip i === j
for (let i = 1; i <= n; i++) {
  for (let j = 1; j <= n; j++) {
    everyPair++;
    if (i !== j) {
      orderedPairs++;
    }
  }
  for (let j = 1; j <= i; j++) {
    upToI++;
  }
  for (let j = i + 1; j <= n; j++) {
    unorderedPairs++;
  }
}
console.log(everyPair, upToI, unorderedPairs, orderedPairs);
assert.equal(everyPair, 16);
assert.equal(upToI, 10);
assert.equal(unorderedPairs, 6); // 3 + 2 + 1 + 0
assert.equal(orderedPairs, 12);

console.log('');
console.log('=== 5. Pairs of positions in a string ===');

const team = 'ABCD';
let pairs = '';
for (let first = 0; first < team.length; first++) {
  for (let second = first + 1; second < team.length; second++) {
    if (pairs !== '') {
      pairs = pairs + ' ';
    }
    pairs = pairs + team[first] + team[second];
  }
}
console.log(pairs);
assert.equal(pairs, 'AB AC AD BC BD CD');

console.log('');
console.log('=== 6. Leaving both loops: return, or a flag ===');

function firstWithDigitSum(target) {
  for (let tens = 1; tens <= 9; tens++) {
    for (let ones = 0; ones <= 9; ones++) {
      if (tens + ones === target) {
        return tens * 10 + ones; // return leaves every loop at once
      }
    }
  }
  return -1;
}

let flagAnswer = -1;
let found = false;
for (let tens = 1; tens <= 9; tens++) {
  for (let ones = 0; ones <= 9; ones++) {
    if (tens + ones === 15) {
      flagAnswer = tens * 10 + ones;
      found = true;
      break; // leaves the inner loop only
    }
  }
  if (found) {
    break; // leaves the outer loop
  }
}
console.log(firstWithDigitSum(15), flagAnswer, firstWithDigitSum(30));
assert.equal(firstWithDigitSum(15), 69);
assert.equal(flagAnswer, 69);
assert.equal(firstWithDigitSum(30), -1);

console.log('');
console.log('=== 7. A while loop inside a for loop ===');

let digitReport = '';
for (let number = 8; number <= 11; number++) {
  let remaining = number; // fresh for every number
  let digitCount = 0;
  while (remaining > 0) {
    digitCount++;
    remaining = Math.floor(remaining / 10);
  }
  digitReport = digitReport + number + ':' + digitCount + ' ';
}
console.log(digitReport);
assert.equal(digitReport, '8:1 9:1 10:2 11:2 ');

console.log('');
console.log('All examples passed.');
