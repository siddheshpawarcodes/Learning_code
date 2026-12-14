// Map and Set: runnable examples. Run this file with:   node examples.js
// Read it from top to bottom; each section matches an idea from lesson.md. Every assert
// line is a claim the lesson makes: silent when true, a loud error when false.

const assert = require('node:assert/strict');

console.log('=== 1. A Map is a dictionary of key -> value entries ===');

const phoneBook = new Map();
phoneBook.set('Asha', '555-0101');
phoneBook.set('Ben', '555-0102');
phoneBook.set('Chen', '555-0103');
assert.equal(phoneBook.get('Ben'), '555-0102');
assert.equal(phoneBook.get('Zed'), undefined); // a missing key is not an error
assert.equal(phoneBook.size, 3); // size is a property, not size()

phoneBook.set('Ben', '555-9999'); // same key: replaces the value, keeps the position
assert.equal(phoneBook.size, 3);
assert.equal(phoneBook.delete('Asha'), true); // true: it existed
assert.equal(phoneBook.delete('Asha'), false); // false: already gone
assert.deepEqual([...phoneBook.keys()], ['Ben', 'Chen']);
console.log(phoneBook);

const flags = new Map([['debug', undefined]]); // a key may store undefined...
assert.equal(flags.get('debug'), flags.get('missing')); // ...so get() cannot tell the cases apart
assert.equal(flags.has('debug'), true); // but has() can
assert.equal(flags.has('missing'), false);

const wrong = new Map();
wrong['Ana'] = 31; // brackets do NOT create an entry on a Map
assert.equal(wrong.size, 0);

console.log('\n=== 2. A Set holds each value once ===');

const arrivals = ['maya', 'li', 'maya', 'ana', 'li', 'maya'];
const alreadyWelcomed = new Set();
const greetings = [];
for (const name of arrivals) {
  if (alreadyWelcomed.has(name)) {
    greetings.push('back ' + name);
  } else {
    alreadyWelcomed.add(name); // the "visited" pattern: has() first, add() on the first visit
    greetings.push('new ' + name);
  }
}
console.log(greetings.join(', '));
assert.equal(greetings[2], 'back maya');
assert.deepEqual([...new Set(arrivals)], ['maya', 'li', 'ana']); // first-appearance order
assert.equal(new Set([1, '1', 1, NaN, NaN]).size, 3); // 1, '1' and NaN

console.log('\n=== 3. Keys can be anything; objects match by identity ===');

const appleA = { name: 'apple' };
const appleB = { name: 'apple' };
const notes = new Map([[appleA, 'bruised']]);
assert.equal(notes.get(appleA), 'bruised');
assert.equal(notes.get(appleB), undefined); // same contents, different object

const plainObject = { [appleA]: 'bruised', [appleB]: 'fresh' };
assert.deepEqual(Object.keys(plainObject), ['[object Object]']); // both became one text key

const mixedKeys = new Map([[1, 'number'], ['1', 'text'], [NaN, 'nan']]);
assert.equal(mixedKeys.size, 3);
assert.equal(mixedKeys.get(NaN), 'nan'); // NaN matches itself inside a Map or Set
assert.equal(new Set([[1, 2], [1, 2]]).size, 2); // two different arrays
assert.equal(new Set(['1,2', '1,2']).size, 1); // equal text is one value
console.log('mixed keys:', [...mixedKeys.keys()]);

console.log('\n=== 4. Set operations written by hand ===');

function unionOf(first, second) {
  const result = new Set(first);
  for (const item of second) {
    result.add(item);
  }
  return result;
}

function intersectionOf(first, second) {
  const result = new Set();
  for (const item of first) {
    if (second.has(item)) {
      result.add(item);
    }
  }
  return result;
}

function differenceOf(first, second) {
  const result = new Set();
  for (const item of first) {
    if (!second.has(item)) {
      result.add(item);
    }
  }
  return result;
}

function isSubsetOf(small, big) {
  for (const item of small) {
    if (!big.has(item)) {
      return false;
    }
  }
  return true;
}

const anasFriends = new Set(['Ben', 'Chen', 'Dee']);
const bensFriends = new Set(['Ana', 'Chen', 'Dee', 'Eli']);
assert.deepEqual([...unionOf(anasFriends, bensFriends)], ['Ben', 'Chen', 'Dee', 'Ana', 'Eli']);
assert.deepEqual([...intersectionOf(anasFriends, bensFriends)], ['Chen', 'Dee']);
assert.deepEqual([...differenceOf(anasFriends, bensFriends)], ['Ben']);
assert.deepEqual([...differenceOf(bensFriends, anasFriends)], ['Ana', 'Eli']); // argument order matters
assert.equal(isSubsetOf(new Set(), bensFriends), true); // the empty set is a subset of everything
console.log('shared friends:', [...intersectionOf(anasFriends, bensFriends)]);

console.log('\n=== 5. Insertion order, conversions and sorting ===');

const byInsertion = new Map();
byInsertion.set('pear', 4);
byInsertion.set(2, 'two');
byInsertion.set('apple', 7);
byInsertion.set(1, 'one');
const asObject = { pear: 4, 2: 'two', apple: 7, 1: 'one' };
assert.deepEqual([...byInsertion.keys()], ['pear', 2, 'apple', 1]);
assert.deepEqual(Object.keys(asObject), ['1', '2', 'pear', 'apple']); // whole numbers jump the queue

const scores = new Map([['Ana', 82], ['Ben', 95], ['Chen', 70]]);
const pairs = [...scores]; // array of [name, score] pairs
pairs.sort((first, second) => second[1] - first[1]);
assert.deepEqual([...new Map(pairs).keys()], ['Ben', 'Ana', 'Chen']);
assert.equal(JSON.stringify(scores), '{}'); // a Map must be converted before JSON
assert.equal(JSON.stringify(Object.fromEntries(scores)), '{"Ana":82,"Ben":95,"Chen":70}');
assert.equal(scores.keys()[0], undefined); // an iterator is not an array

console.log('\n=== 6. Why lookups in a Set stay fast ===');

// Count the comparisons a hand-written array search makes (worst case: the last item).
function countScanComparisons(items, target) {
  let comparisons = 0;
  for (const item of items) {
    comparisons += 1;
    if (item === target) {
      break;
    }
  }
  return comparisons;
}

for (const size of [10, 1000]) {
  const numbers = Array.from({ length: size }, (unused, index) => index);
  const scanSteps = countScanComparisons(numbers, size - 1);
  assert.equal(scanSteps, size);
  assert.equal(new Set(numbers).has(size - 1), true); // one has() call, however large the Set
  console.log('size', size, '-> array scan:', scanSteps, 'comparisons, Set: 1 has() call');
}
