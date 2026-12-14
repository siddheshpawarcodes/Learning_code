// Array Traversal and Mutation: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false. assert.deepEqual compares
// contents; assert.equal on two arrays asks "the very same array?", which is how we check
// "in place" (same array) against "new array" (a different one).

const assert = require('node:assert/strict');

console.log('=== 1. Walking: backwards, step by 2, and the for...of copy ===');

const seats = ['Ana', 'Ben', 'Cy', 'Di', 'Eli'];

const backward = [];
for (let index = seats.length - 1; index >= 0; index--) {
  backward.push(seats[index]);
}
assert.deepEqual(backward, ['Eli', 'Di', 'Cy', 'Ben', 'Ana']);

const everySecond = [];
for (let index = 0; index < seats.length; index += 2) {
  everySecond.push(seats[index]);
}
assert.deepEqual(everySecond, ['Ana', 'Cy', 'Eli']); // 5 elements: the last visited index is 4

const prices = [10, 20, 30];
for (let price of prices) {
  price = price * 2; // changes the loop's copy, never the slot
}
assert.deepEqual(prices, [10, 20, 30]);
console.log('backward:', backward.join(' '), '| step by 2:', everySecond.join(' '));

console.log('=== 2. In place versus a new array ===');

function doubleInPlace(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    numbers[index] = numbers[index] * 2;
  }
}

function doubled(numbers) {
  const result = [];
  for (const number of numbers) {
    result.push(number * 2);
  }
  return result;
}

const original = [1, 2, 3];
const alias = original; // a second name for the same array
const fresh = doubled(original);
assert.deepEqual(original, [1, 2, 3]); // the input is untouched
assert.deepEqual(fresh, [2, 4, 6]);
assert.notEqual(fresh, original); // a different array

assert.equal(doubleInPlace(original), undefined); // returns nothing...
assert.deepEqual(original, [2, 4, 6]); // ...but the array changed
assert.equal(alias, original); // the very same array, so the other name sees the change
console.log('doubled() kept the input; doubleInPlace() changed it:', alias);

console.log('=== 3. Swap, reverse a stretch, fill, and length ===');

function swapSlots(items, firstIndex, secondIndex) {
  const spare = items[firstIndex]; // save before overwriting
  items[firstIndex] = items[secondIndex];
  items[secondIndex] = spare;
}

function reverseRange(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    swapSlots(items, left, right);
    left = left + 1;
    right = right - 1;
  }
}

const row = ['a', 'b', 'c', 'd', 'e', 'f'];
swapSlots(row, 0, 5);
assert.deepEqual(row, ['f', 'b', 'c', 'd', 'e', 'a']);
reverseRange(row, 1, 4);
assert.deepEqual(row, ['f', 'e', 'd', 'c', 'b', 'a']);

const shelf = [5, 5, 5, 5, 5, 5];
assert.equal(shelf.fill(0, 2, 4), shelf); // fill returns the same array; end is excluded
assert.deepEqual(shelf, [5, 5, 0, 0, 5, 5]);
shelf.length = 3; // cuts the array; nothing slides
assert.deepEqual(shelf, [5, 5, 0]);
assert.deepEqual(new Array(3).fill('-'), ['-', '-', '-']);
console.log('row after the swap and the reversal:', row.join(' '));

console.log('=== 4. What shift does and what it costs ===');

function shiftByHand(items) {
  if (items.length === 0) {
    return { first: undefined, moves: 0 };
  }
  const first = items[0];
  let moves = 0;
  for (let index = 1; index < items.length; index++) {
    items[index - 1] = items[index]; // copy from the front when sliding left
    moves = moves + 1;
  }
  items.length = items.length - 1;
  return { first: first, moves: moves };
}

const queue = ['a', 'b', 'c', 'd'];
assert.deepEqual(shiftByHand(queue), { first: 'a', moves: 3 });
assert.deepEqual(queue, ['b', 'c', 'd']); // the same result as the built-in shift()

const line = ['a', 'b', 'c', 'd', 'e', 'f'];
let totalMoves = 0;
while (line.length > 0) {
  totalMoves = totalMoves + shiftByHand(line).moves;
}
assert.equal(totalMoves, 15); // 5 + 4 + 3 + 2 + 1 + 0 = n * (n - 1) / 2
console.log('draining 6 people from the front slid', totalMoves, 'elements');

console.log('=== 5. Removing zeros: new array, backwards, read and write index ===');

function withoutZerosNew(numbers) {
  const kept = [];
  for (const number of numbers) {
    if (number !== 0) {
      kept.push(number);
    }
  }
  return kept;
}

function removeZerosBackwards(numbers) {
  for (let index = numbers.length - 1; index >= 0; index--) {
    if (numbers[index] === 0) {
      numbers.splice(index, 1); // only slots we have already visited slide
    }
  }
}

function removeZerosCompact(numbers) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex++) {
    if (numbers[readIndex] !== 0) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex = writeIndex + 1;
    }
  }
  numbers.length = writeIndex;
}

const readings = [0, 4, 0, 0, 5, 6, 0];
assert.deepEqual(withoutZerosNew(readings), [4, 5, 6]);
assert.deepEqual(readings, [0, 4, 0, 0, 5, 6, 0]); // input untouched

const backwards = readings.slice();
removeZerosBackwards(backwards);
assert.deepEqual(backwards, [4, 5, 6]);

const compact = readings.slice();
removeZerosCompact(compact);
assert.deepEqual(compact, [4, 5, 6]);

const buggy = [1, 0, 0, 5];
for (let index = 0; index < buggy.length; index++) {
  if (buggy[index] === 0) {
    buggy.splice(index, 1); // the loop moves on and skips the zero that slid in
  }
}
assert.deepEqual(buggy, [1, 0, 5]); // one zero survived: forward removal is unsafe
console.log('all three safe strategies give', compact.join(' '));

console.log('=== 6. Rotating with reversals, and merging with one index each ===');

function rotateRight(items, steps) {
  if (items.length < 2) {
    return;
  }
  const shift = steps % items.length;
  reverseRange(items, 0, items.length - 1);
  reverseRange(items, 0, shift - 1);
  reverseRange(items, shift, items.length - 1);
}

const days = [1, 2, 3, 4, 5, 6, 7];
rotateRight(days, 3);
assert.deepEqual(days, [5, 6, 7, 1, 2, 3, 4]);
rotateRight(days, 7); // a full turn changes nothing
assert.deepEqual(days, [5, 6, 7, 1, 2, 3, 4]);

const sortedA = [1, 4, 7];
const sortedB = [2, 3, 9];
const merged = [];
let a = 0;
let b = 0;
while (a < sortedA.length && b < sortedB.length) {
  if (sortedA[a] <= sortedB[b]) {
    merged.push(sortedA[a]);
    a = a + 1;
  } else {
    merged.push(sortedB[b]);
    b = b + 1;
  }
}
while (a < sortedA.length) {
  merged.push(sortedA[a]);
  a = a + 1;
}
while (b < sortedB.length) {
  merged.push(sortedB[b]);
  b = b + 1;
}
assert.deepEqual(merged, [1, 2, 3, 4, 7, 9]);
console.log('rotated:', days.join(' '), '| merged:', merged.join(' '));
console.log('All claims in examples.js are true.');
