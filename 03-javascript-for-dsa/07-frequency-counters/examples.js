// Runnable examples for the Frequency Counters lesson.
// Run with: node examples.js
const assert = require('node:assert/strict');

// ---------------------------------------------------------------- Example 1
// Build a frequency table with an object and with a Map.
function buildLetterTable(text) {
  const table = {};
  for (const letter of text) {
    if (Object.hasOwn(table, letter)) {
      table[letter] += 1;
    } else {
      table[letter] = 1;
    }
  }
  return table;
}

function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

console.log('Example 1: building tables');
console.log(buildLetterTable('banana'));
console.log(buildCountMap('banana'));
console.log(buildCountMap([4, 9, 4, 7, 4]));
assert.deepEqual(buildLetterTable('banana'), { b: 1, a: 3, n: 2 });
assert.deepEqual(buildCountMap([4, 9, 4, 7, 4]), new Map([[4, 3], [9, 1], [7, 1]]));
assert.equal(buildCountMap([]).size, 0);
assert.equal(buildCountMap('banana').get('z') ?? 0, 0); // a missing key counts as zero

// ---------------------------------------------------------------- Example 2
// Compare two tables by subtracting the second word from the first.
function isAnagram(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const available = buildCountMap(first);
  for (const letter of second) {
    const remaining = available.get(letter) ?? 0;
    if (remaining === 0) {
      return false;
    }
    available.set(letter, remaining - 1);
  }
  return true;
}

console.log('Example 2: anagrams');
console.log('listen / silent:', isAnagram('listen', 'silent'));
console.log('rat / car:', isAnagram('rat', 'car'));
assert.equal(isAnagram('listen', 'silent'), true);
assert.equal(isAnagram('rat', 'car'), false);
assert.equal(isAnagram('aab', 'abb'), false);
assert.equal(isAnagram('abc', 'ab'), false); // the length check matters
assert.equal(isAnagram('', ''), true);

// ---------------------------------------------------------------- Example 3
// A second pass over the input finds the first unique character.
function firstUniqueCharacter(text) {
  const counts = buildCountMap(text);
  for (let index = 0; index < text.length; index += 1) {
    if (counts.get(text[index]) === 1) {
      return index;
    }
  }
  return -1;
}

console.log('Example 3: first unique character');
console.log('swiss:', firstUniqueCharacter('swiss'));
assert.equal(firstUniqueCharacter('swiss'), 1);
assert.equal(firstUniqueCharacter('aabb'), -1);
assert.equal(firstUniqueCharacter('x'), 0);
assert.equal(firstUniqueCharacter(''), -1);

// ---------------------------------------------------------------- Example 4
// Sort the entries to get the top k words.
function topKWords(words, k) {
  const counts = buildCountMap(words);
  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (second[1] !== first[1]) {
      return second[1] - first[1];
    }
    if (first[0] < second[0]) {
      return -1;
    }
    if (first[0] > second[0]) {
      return 1;
    }
    return 0;
  });
  return entries.slice(0, k).map((entry) => entry[0]);
}

console.log('Example 4: top k words');
const words = ['red', 'blue', 'red', 'green', 'blue', 'red', 'pink'];
console.log('top 3:', topKWords(words, 3));
assert.deepEqual(topKWords(words, 2), ['red', 'blue']);
assert.deepEqual(topKWords(words, 3), ['red', 'blue', 'green']); // green beats pink alphabetically
assert.deepEqual(topKWords(words, 0), []);
assert.deepEqual(topKWords(words, 10), ['red', 'blue', 'green', 'pink']);
assert.deepEqual(words.length, 7); // the input is not changed

// ---------------------------------------------------------------- Example 5
// Count the counts: how many different letters appear once, twice, ...
function countOfCounts(text) {
  const letterCounts = buildCountMap(text);
  return buildCountMap(letterCounts.values());
}

console.log('Example 5: count of counts');
console.log(countOfCounts('mississippi'));
assert.deepEqual(countOfCounts('mississippi'), new Map([[1, 1], [4, 2], [2, 1]]));
assert.equal(countOfCounts('aabb').size, 1); // every letter is used equally often
assert.equal(countOfCounts('aabbbc').size, 3);
assert.equal(countOfCounts('').size, 0);

// ---------------------------------------------------------------- Mistakes
// Mistake 2: a plain object reads inherited names as if they were counts.
const risky = {};
risky.constructor = (risky.constructor || 0) + 1;
assert.equal(typeof risky.constructor, 'string'); // text, not a number
const safe = buildCountMap(['to', 'be', 'constructor']);
assert.equal(safe.get('constructor'), 1);

// Mistake 3: two Maps with the same entries are still different objects.
assert.equal(new Map([['a', 1]]) === new Map([['a', 1]]), false);

// Mistake 5: object keys come back as text, Map keys keep their type.
assert.deepEqual(Object.keys({ 3: 2 }), ['3']);
assert.deepEqual([...buildCountMap([3, 3]).keys()], [3]);

console.log('All frequency counter examples passed.');
