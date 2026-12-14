'use strict';

// Runnable examples for the Debugging and Reading Unfamiliar Code lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('\n=== ' + title + ' ===');
}

// Example 1: an off-by-one found with a trace

function countRisesBuggy(numbers) {
  let rises = 0;
  for (let index = 1; index < numbers.length - 1; index += 1) {
    if (numbers[index] > numbers[index - 1]) {
      rises += 1;
    }
  }
  return rises;
}

function countRises(numbers) {
  let rises = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    if (numbers[index] > numbers[index - 1]) {
      rises += 1;
    }
  }
  return rises;
}

printSection('Off-by-one: the loop stops one step early');
assert.equal(countRisesBuggy([1, 2, 3]), 1); // wrong: the answer is 2
assert.equal(countRises([1, 2, 3]), 2);
assert.equal(countRises([3, 1, 2, 5, 4]), 2);
assert.equal(countRises([7]), 0);
console.log('buggy:', countRisesBuggy([1, 2, 3]), ' fixed:', countRises([1, 2, 3]));

// Example 2: reading unfamiliar code, then renaming it

function f(a) {
  const m = new Map();
  for (const x of a) m.set(x, (m.get(x) || 0) + 1);
  for (const x of a) if (m.get(x) === 1) return x;
  return null;
}

function firstUniqueItem(items) {
  const countOf = new Map();
  for (const item of items) {
    countOf.set(item, (countOf.get(item) || 0) + 1);
  }
  for (const item of items) {
    if (countOf.get(item) === 1) {
      return item;
    }
  }
  return null;
}

printSection('Reading code: f becomes firstUniqueItem');
for (const sample of [[4, 5, 4, 6, 5], [1, 1], [], ['a', 'b', 'a']]) {
  assert.equal(f(sample), firstUniqueItem(sample));
}
console.log(firstUniqueItem([4, 5, 4, 6, 5]), firstUniqueItem([1, 1]), firstUniqueItem(['a', 'b', 'a']));

// Example 3: stale state and a changed input

const seenBefore = new Set();
function hasRepeatBuggy(items) {
  for (const item of items) {
    if (seenBefore.has(item)) {
      return true;
    }
    seenBefore.add(item);
  }
  return false;
}

function hasRepeat(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return true;
    }
    seen.add(item);
  }
  return false;
}

function sortedBuggy(numbers) {
  return numbers.sort((a, b) => a - b);
}

function sortedCopy(numbers) {
  return numbers.slice().sort((a, b) => a - b);
}

printSection('Stale state and mutated input');
assert.equal(hasRepeatBuggy([1, 2, 3]), false);
assert.equal(hasRepeatBuggy([1, 2, 3]), true); // wrong: the same call now disagrees with itself
assert.equal(hasRepeat([1, 2, 3]), false);
assert.equal(hasRepeat([1, 2, 3]), false);
const original = [3, 1, 2];
sortedBuggy(original);
assert.deepEqual(original, [1, 2, 3]); // the caller's list changed
const untouched = [3, 1, 2];
assert.deepEqual(sortedCopy(untouched), [1, 2, 3]);
assert.deepEqual(untouched, [3, 1, 2]);
console.log('same call twice:', hasRepeatBuggy([1, 2, 3]), 'then fixed:', hasRepeat([1, 2, 3]));
console.log('after sortedBuggy the caller sees', original.join(' '));

// Example 4: narrowing a bug down a pipeline

function keepEvens(numbers) {
  const evens = [];
  for (const value of numbers) {
    if (value % 2 === 0) {
      evens.push(value);
    }
  }
  return evens;
}

function totalOfBuggy(numbers) {
  let total = 1;
  for (const value of numbers) {
    total += value;
  }
  return total;
}

function totalOf(numbers) {
  let total = 0;
  for (const value of numbers) {
    total += value;
  }
  return total;
}

function averageOfEvens(numbers) {
  const evens = keepEvens(numbers);
  return evens.length === 0 ? 0 : totalOf(evens) / evens.length;
}

printSection('Checking each stage of a pipeline');
const stageInput = [1, 2, 3, 4, 5, 6];
assert.deepEqual(keepEvens(stageInput), [2, 4, 6]); // stage 1 is fine
assert.equal(totalOfBuggy([2, 4, 6]), 13); // stage 2 is where it goes wrong
assert.equal(averageOfEvens(stageInput), 4);
assert.equal(averageOfEvens([1, 3]), 0);
console.log('stage 1:', keepEvens(stageInput).join(' '), ' stage 2 buggy:', totalOfBuggy([2, 4, 6]), ' fixed average:', averageOfEvens(stageInput));

console.log('\nAll debugging examples passed.');
