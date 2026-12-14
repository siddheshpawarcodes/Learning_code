// References, Copying and Mutability: runnable examples for lesson.md
//
// Run this file with:   node examples.js
//
// Every claim the lesson makes is checked with an assertion. An assertion stays silent
// when the claim is true and stops the program with an error when it is false.

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

heading('1. Primitives are copied by value');
let apples = 5;
const backupApples = apples;
apples = 99;
assert.equal(backupApples, 5); // the copy is independent
console.log('apples:', apples, 'backup:', backupApples);

heading('2. Arrays are reached through an arrow, so assignment shares them');
const scores = [70, 85];
const alias = scores; // copies the arrow, not the array
alias.push(100);
assert.equal(scores, alias); // assert.equal is ===, which asks "same array?" for arrays
assert.deepEqual(scores, [70, 85, 100]);
console.log('scores after pushing through the alias:', scores);

heading('3. A function can change the caller\'s array, or only its own box');
function addBonusInPlace(list, bonus) {
  for (let i = 0; i < list.length; i += 1) {
    list[i] = list[i] + bonus; // changes the shared array
  }
}
function replaceList(list) {
  list = [0, 0, 0]; // changes only the parameter box
  return list;
}
const exam = [70, 85, 92];
replaceList(exam);
assert.deepEqual(exam, [70, 85, 92]);
addBonusInPlace(exam, 5);
assert.deepEqual(exam, [75, 90, 97]);
console.log('exam after the in-place bonus:', exam);

heading('4. const locks the box, not the array');
const shelf = [];
shelf.push('book'); // allowed
assert.deepEqual(shelf, ['book']);
assert.throws(() => {
  shelf = []; // not allowed: replacing the arrow
}, TypeError);
console.log('const array after push:', shelf);

heading('5. Identity versus equality');
const first = [1];
const second = [1];
assert.notEqual(first, second); // two arrays, not the same one
assert.deepEqual(first, second); // but equal in content
assert.equal([[1, 2]].includes([1, 2]), false); // includes compares identity for arrays
console.log('first === second:', first === second);

heading('6. Shallow copy shares inner objects, deep copy does not');
const trip = { name: 'Rome', packing: ['passport'] };
const shallow = { ...trip };
const deep = structuredClone(trip);
shallow.name = 'Oslo';
assert.equal(trip.name, 'Rome'); // top-level lines are separate
shallow.packing.push('coat');
assert.deepEqual(trip.packing, ['passport', 'coat']); // the inner array is shared
deep.packing.push('hat');
assert.deepEqual(trip.packing, ['passport', 'coat']); // the deep copy has its own array
assert.equal(trip.packing, shallow.packing);
assert.notEqual(trip.packing, deep.packing);
console.log('trip:', trip, 'deep:', deep);

heading('7. Copying a grid: rows must be copied too');
const board = [['.', '.'], ['.', '.']];
const lazyCopy = [...board];
const realCopy = board.map((row) => [...row]);
lazyCopy[0][0] = 'X';
assert.equal(board[0][0], 'X'); // the lazy copy shared row 0
realCopy[1][1] = 'O';
assert.equal(board[1][1], '.'); // the real copy did not
console.log('board:', board);

heading('8. A deep copy written by hand');
function copyNested(list) {
  const copy = [];
  for (const item of list) {
    copy.push(Array.isArray(item) ? copyNested(item) : item);
  }
  return copy;
}
const nested = [1, [2, [3, 4]], 5];
const nestedCopy = copyNested(nested);
nestedCopy[1][1].push(99);
assert.deepEqual(nested, [1, [2, [3, 4]], 5]);
assert.notEqual(nested[1], nestedCopy[1]);
console.log('nested:', JSON.stringify(nested), 'copy:', JSON.stringify(nestedCopy));

heading('9. Mutating versus returning a new array');
function withBonus(list, bonus) {
  const result = [];
  for (const score of list) {
    result.push(score + bonus);
  }
  return result;
}
const original = [1, 2, 3];
const bigger = withBonus(original, 10);
assert.deepEqual(original, [1, 2, 3]); // a pure function leaves its input alone
assert.deepEqual(bigger, [11, 12, 13]);
console.log('original:', original, 'returned:', bigger);

heading('10. Snapshots must be copies');
const working = [];
const sameArrayThreeTimes = [];
const realSnapshots = [];
for (let i = 1; i <= 3; i += 1) {
  working.push(i);
  sameArrayThreeTimes.push(working);
  realSnapshots.push([...working]);
}
assert.deepEqual(sameArrayThreeTimes, [[1, 2, 3], [1, 2, 3], [1, 2, 3]]);
assert.deepEqual(realSnapshots, [[1], [1, 2], [1, 2, 3]]);
console.log('real snapshots:', JSON.stringify(realSnapshots));

heading('11. Object.freeze is shallow and silent outside strict mode');
const card = Object.freeze({ name: 'Maya', tags: ['a'] });
card.name = 'Zed'; // silently ignored in this (sloppy) file
assert.equal(card.name, 'Maya');
assert.throws(() => {
  (function () {
    'use strict';
    card.name = 'Zed';
  })();
}, TypeError);
card.tags.push('b'); // the inner array was never frozen
assert.deepEqual(card.tags, ['a', 'b']);
assert.equal(Object.isFrozen(card), true);
assert.equal(Object.isFrozen(card.tags), false);
console.log('frozen card:', card);

console.log('\nAll examples passed.');
