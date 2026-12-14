// Runnable examples for the "Error Handling and Debugging" lesson.
// Run with: node examples.js
//
// Node's own error MESSAGES change between versions, so built-in errors are checked by
// name or code, and exact messages only for errors that we throw ourselves.

const assert = require('node:assert/strict');
const fs = require('node:fs');

// Run an action and hand back whatever it threw (or null when nothing was thrown).
function caught(action) {
  try {
    action();
    return null;
  } catch (error) {
    return error;
  }
}

// ---------------------------------------------------------------- 1. built-in error kinds
assert.equal(caught(() => JSON.parse('{')).name, 'SyntaxError');
assert.equal(caught(() => notDeclaredAnywhere).name, 'ReferenceError');
assert.equal(caught(() => undefined.length).name, 'TypeError');
assert.equal(caught(() => 'ab'.repeat(-1)).name, 'RangeError');
assert.equal(caught(() => fs.readFileSync('no-such-file.txt')).code, 'ENOENT');

// ---------------------------------------------------------------- 2. silent failures do not throw
assert.equal(10 / 0, Infinity);
assert.equal(Number.isNaN(Number('abc')), true);
assert.equal(Number(''), 0); // empty text quietly becomes zero
assert.equal([5, 6][99], undefined);

// ---------------------------------------------------------------- 3. try / catch / finally order
function stepsWithFinally(shouldFail) {
  const steps = [];
  try {
    steps.push('try start');
    if (shouldFail) {
      throw new Error('boom');
    }
    steps.push('try end');
  } catch (error) {
    steps.push('catch ' + error.message);
  } finally {
    steps.push('finally');
  }
  steps.push('after');
  return steps;
}

assert.deepEqual(stepsWithFinally(false), ['try start', 'try end', 'finally', 'after']);
assert.deepEqual(stepsWithFinally(true), ['try start', 'catch boom', 'finally', 'after']);

// ---------------------------------------------------------------- 4. throw, validation, assert.throws
function parseAge(text) {
  if (typeof text !== 'string') {
    throw new TypeError(`age must be text, but got ${typeof text}`);
  }
  const cleaned = text.trim();
  if (cleaned === '') {
    throw new Error('age is empty');
  }
  const age = Number(cleaned);
  if (!Number.isInteger(age)) {
    throw new Error(`age must be a whole number, but got "${cleaned}"`);
  }
  if (age < 0 || age > 150) {
    throw new RangeError(`age must be between 0 and 150, but got ${age}`);
  }
  return age;
}

assert.equal(parseAge('42'), 42);
assert.equal(parseAge('  7 '), 7);
assert.throws(() => parseAge(''), { name: 'Error', message: 'age is empty' });
assert.throws(() => parseAge('abc'), { name: 'Error', message: 'age must be a whole number, but got "abc"' });
assert.throws(() => parseAge('200'), { name: 'RangeError', message: 'age must be between 0 and 150, but got 200' });
assert.throws(() => parseAge(41), { name: 'TypeError' });

// ---------------------------------------------------------------- 5. an error climbs the call stack
function openDrawer(drawerNumber) {
  if (drawerNumber > 3) {
    throw new RangeError(`there is no drawer ${drawerNumber}`);
  }
  return `drawer ${drawerNumber} contents`;
}

function managerRequests(drawerNumber, log) {
  try {
    return openDrawer(drawerNumber);
  } finally {
    log.push('manager tidied up'); // runs on the way out, even while an error is travelling
  }
}

const drawerLog = [];
assert.equal(managerRequests(2, drawerLog), 'drawer 2 contents');
assert.throws(() => managerRequests(9, drawerLog), { name: 'RangeError', message: 'there is no drawer 9' });
assert.deepEqual(drawerLog, ['manager tidied up', 'manager tidied up']);

// ---------------------------------------------------------------- 6. handle what you expect, rethrow the rest
function readNoteOrDefault(path) {
  try {
    return fs.readFileSync(path, 'utf8');
  } catch (error) {
    if (error.code === 'ENOENT') {
      return '(no note yet)';
    }
    throw error;
  }
}

assert.equal(readNoteOrDefault('no-such-note.txt'), '(no note yet)');
assert.throws(() => readNoteOrDefault(null), { name: 'TypeError' });

// ---------------------------------------------------------------- 7. wrapping an error with a cause
function loadSettings(text) {
  try {
    return JSON.parse(text);
  } catch (error) {
    throw new Error('settings are damaged', { cause: error });
  }
}

const wrapped = caught(() => loadSettings('{ broken'));
assert.equal(wrapped.message, 'settings are damaged');
assert.equal(wrapped.cause.name, 'SyntaxError');

// ---------------------------------------------------------------- 8. a logic error found by shrinking
function buggyLargestOf(numbers) {
  let largest = 0; // BUG: 0 is not an item of the array
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

function largestOf(numbers) {
  if (numbers.length === 0) {
    throw new RangeError('largestOf needs at least one number');
  }
  let largest = numbers[0];
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

assert.equal(buggyLargestOf([4, 9, 2]), 9); // looks fine
assert.equal(buggyLargestOf([-3]), 0); // the smallest input that shows the bug
assert.equal(largestOf([-8, -3, -5, -20]), -3);
assert.equal(largestOf([-3]), -3);
assert.throws(() => largestOf([]), { name: 'RangeError' });

console.log('examples.js: all error-handling claims passed');
