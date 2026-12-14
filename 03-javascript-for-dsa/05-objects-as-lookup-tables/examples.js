'use strict';

// Objects as Lookup Tables: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If a claim were false,
// the program would stop with an AssertionError instead of printing "all examples passed".

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

// 1. Translate codes, and the three ways of asking "is this key there?"
heading('1. Codes to messages');

const statusMessages = { 200: 'OK', 404: 'Not Found', 500: 'Server Error' };

function messageFor(code) {
  if (Object.hasOwn(statusMessages, code)) {
    return statusMessages[code];
  }
  return 'Unknown status';
}

assert.equal(messageFor(404), 'Not Found');
assert.equal(messageFor('404'), 'Not Found'); // keys are strings, so 404 and '404' are one key
assert.equal(messageFor(418), 'Unknown status');
assert.equal(messageFor('constructor'), 'Unknown status');
assert.equal(typeof statusMessages['constructor'], 'function'); // inherited, not ours
assert.equal('constructor' in statusMessages, true); // in cannot tell the difference
assert.equal(Object.hasOwn(statusMessages, 'constructor'), false);

const stock = { apples: 0, pears: 4 };
assert.equal(Boolean(stock.apples), false); // 0 is falsy, yet the key exists
assert.equal(Object.hasOwn(stock, 'apples'), true);
console.log(messageFor(404), '|', messageFor('constructor'));

// 2. Index an array by id, and count the work of scanning instead.
heading('2. Scan versus table');

const students = [
  { id: 'S17', name: 'Maya', grade: 91 },
  { id: 'S04', name: 'Omar', grade: 78 },
  { id: 'S23', name: 'Lena', grade: 85 },
  { id: 'S09', name: 'Ravi', grade: 64 },
];

function scanForStudent(list, id) {
  let looked = 0;
  for (const student of list) {
    looked += 1;
    if (student.id === id) {
      return { student, looked };
    }
  }
  return { student: undefined, looked };
}

const byId = {};
for (const student of students) {
  byId[student.id] = student;
}

assert.equal(scanForStudent(students, 'S23').looked, 3);
assert.equal(scanForStudent(students, 'S99').looked, 4); // a miss looks at every record
assert.equal(byId['S23'].name, 'Lena');
assert.equal(byId['S99'], undefined);
assert.equal(byId['S23'] === students[2], true); // the table holds the same card, not a copy
assert.deepEqual(Object.keys(byId), ['S17', 'S04', 'S23', 'S09']);
console.log('scan looked at', scanForStudent(students, 'S23').looked, 'records; table found', byId['S23'].name);

// 3. Group items by a key, then run an entries pipeline over the groups.
heading('3. Group by first letter');

const words = ['apple', 'avocado', 'banana', 'blueberry', 'cherry', 'apricot'];
const groups = {};
for (const word of words) {
  const letter = word[0];
  if (!Object.hasOwn(groups, letter)) {
    groups[letter] = []; // create the list the first time this key appears
  }
  groups[letter].push(word);
}

assert.deepEqual(groups, {
  a: ['apple', 'avocado', 'apricot'],
  b: ['banana', 'blueberry'],
  c: ['cherry'],
});

const biggestFirst = Object.entries(groups).sort((left, right) => right[1].length - left[1].length);
assert.deepEqual(biggestFirst.map((pair) => pair[0]), ['a', 'b', 'c']);
for (const [letter, members] of biggestFirst) {
  console.log(letter + ': ' + members.join(', '));
}

// 4. Invert a mapping, and what happens when two keys share a value.
heading('4. Inverting');

const codeToCountry = { FR: 'France', DE: 'Germany', ES: 'Spain' };
const countryToCode = {};
for (const [code, country] of Object.entries(codeToCountry)) {
  countryToCode[country] = code;
}
assert.equal(countryToCode['Spain'], 'ES');
assert.deepEqual(Object.fromEntries(Object.entries(countryToCode).map(([c, k]) => [k, c])), codeToCountry);

const teamOf = { Ana: 'red', Ben: 'blue', Cy: 'red' };
const lastWins = {};
const membersOf = {};
for (const [person, team] of Object.entries(teamOf)) {
  lastWins[team] = person; // the second 'red' replaces Ana
  if (!Object.hasOwn(membersOf, team)) {
    membersOf[team] = [];
  }
  membersOf[team].push(person);
}
assert.deepEqual(lastWins, { red: 'Cy', blue: 'Ben' });
assert.deepEqual(membersOf, { red: ['Ana', 'Cy'], blue: ['Ben'] });
console.log(lastWins, membersOf);

// 5. Pitfalls: keys are strings, key order, and a dictionary with no parent card.
heading('5. Pitfalls');

const mixed = {};
mixed[2] = 'number two';
mixed['2'] = 'text two';
mixed[{ id: 1 }] = 'first object';
mixed[{ id: 2 }] = 'second object';
assert.deepEqual(Object.keys(mixed), ['2', '[object Object]']);
assert.equal(mixed[2], 'text two');
assert.equal(mixed['[object Object]'], 'second object'); // every plain object is the same key
assert.equal(typeof Object.keys({ 7: 'x' })[0], 'string');

assert.deepEqual(Object.keys({ b: 1, 10: 'x', a: 2, 9: 'y' }), ['9', '10', 'b', 'a']);
assert.deepEqual(Object.keys({ '01': 1, '-1': 2, x: 3, 1: 4 }), ['1', '01', '-1', 'x']);

const safe = Object.create(null);
safe.apple = 3;
assert.equal('constructor' in {}, true);
assert.equal('constructor' in safe, false);
assert.equal(safe.constructor, undefined);
assert.equal(Object.hasOwn(safe, 'apple'), true); // Object.hasOwn works on any object
assert.deepEqual(Object.keys(safe), ['apple']);

const risky = {};
risky['__proto__'] = { sneaky: true };
assert.deepEqual(Object.keys(risky), []); // nothing was stored as an entry
assert.equal(risky.sneaky, true); // the parent card was replaced instead
console.log(Object.keys(mixed), Object.keys({ b: 1, 10: 'x', a: 2, 9: 'y' }), safe);

console.log('\nAll lookup-table examples passed.');
