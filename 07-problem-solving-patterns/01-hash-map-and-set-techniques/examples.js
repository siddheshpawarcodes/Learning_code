'use strict';

// Runnable examples for the Hash Map and Hash Set Techniques lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion on the sample data.

const assert = require('node:assert/strict');

// 1. Complement lookup: a Map from value to position. Look up first, store second.
function findPairPositions(numbers, target) {
  const positionOf = new Map();
  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    const needed = target - value;
    if (positionOf.has(needed)) {
      return [positionOf.get(needed), index];
    }
    positionOf.set(value, index);
  }
  return null;
}

assert.deepEqual(findPairPositions([2, 7, 11, 15], 9), [0, 1]);
assert.deepEqual(findPairPositions([3, 2, 4], 6), [1, 2]);
assert.deepEqual(findPairPositions([3, 3], 6), [0, 1]);
assert.equal(findPairPositions([3], 6), null); // a value must not pair with itself
console.log('two sum [2, 7, 11, 15] target 9:', findPairPositions([2, 7, 11, 15], 9));

// 2. Seen set: the first value that appears a second time.
function firstRepeat(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return item;
    }
    seen.add(item);
  }
  return null;
}

assert.equal(firstRepeat(['mon', 'tue', 'wed', 'tue', 'mon']), 'tue');
assert.equal(firstRepeat([4, 8, 15]), null);
console.log('first repeat:', firstRepeat(['mon', 'tue', 'wed', 'tue', 'mon']));

// 3. Grouping by a canonical key: anagrams share the same sorted letters.
function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.split('').sort().join('');
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const grouped = groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']);
assert.deepEqual(grouped, [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]);
console.log('groups:', grouped.map((group) => group.join('+')).join(' | '));

// 4. A Set, and counting only from the first number of each run.
function longestConsecutive(numbers) {
  const present = new Set(numbers);
  let best = 0;
  for (const start of present) {
    if (!present.has(start - 1)) {
      let length = 1;
      while (present.has(start + length)) {
        length += 1;
      }
      best = Math.max(best, length);
    }
  }
  return best;
}

assert.equal(longestConsecutive([100, 4, 200, 1, 3, 2]), 4);
assert.equal(longestConsecutive([5, 5, 5]), 1);
assert.equal(longestConsecutive([]), 0);
console.log('longest run:', longestConsecutive([100, 4, 200, 1, 3, 2]));

// 5. Pair counting: how many earlier values complete a pair with this one?
function countPairsWithSum(numbers, target) {
  const countOf = new Map();
  let pairs = 0;
  for (const value of numbers) {
    pairs += countOf.get(target - value) ?? 0;
    countOf.set(value, (countOf.get(value) ?? 0) + 1);
  }
  return pairs;
}

assert.equal(countPairsWithSum([1, 5, 5, 5, 9], 10), 4); // (1,9) and three (5,5) pairs
assert.equal(countPairsWithSum([2, 2, 2], 4), 3);
assert.equal(countPairsWithSum([], 4), 0);
console.log('pairs for 10:', countPairsWithSum([1, 5, 5, 5, 9], 10));

// 6. Mapping check: one map for each direction.
function haveSameShape(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  const forward = new Map();
  const backward = new Map();
  for (let index = 0; index < first.length; index += 1) {
    const a = first[index];
    const b = second[index];
    if (forward.has(a) && forward.get(a) !== b) {
      return false;
    }
    if (backward.has(b) && backward.get(b) !== a) {
      return false;
    }
    forward.set(a, b);
    backward.set(b, a);
  }
  return true;
}

assert.equal(haveSameShape('egg', 'add'), true);
assert.equal(haveSameShape('ab', 'cc'), false); // two letters may not share one image
assert.equal(haveSameShape('foo', 'bar'), false);
console.log('egg / add:', haveSameShape('egg', 'add'), ' ab / cc:', haveSameShape('ab', 'cc'));

// 7. Caching: remember each answer by its input.
function withCache(slowFunction) {
  const answers = new Map();
  return function cachedFunction(input) {
    if (!answers.has(input)) {
      answers.set(input, slowFunction(input));
    }
    return answers.get(input);
  };
}

let slowCalls = 0;
const fastSquare = withCache((number) => {
  slowCalls += 1;
  return number * number;
});
assert.equal(fastSquare(12), 144);
assert.equal(fastSquare(12), 144);
assert.equal(fastSquare(0), 0);
assert.equal(fastSquare(0), 0);
assert.equal(slowCalls, 2); // 12 and 0 were each computed once
console.log('real calls for 4 requests:', slowCalls);

// 8. Counting the work: every pair against one pass with a Set.
function countChecksBruteForce(numbers, target) {
  let checks = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      checks += 1;
      if (numbers[first] + numbers[second] === target) {
        return checks;
      }
    }
  }
  return checks;
}

function countLookupsWithSet(numbers, target) {
  const seen = new Set();
  let lookups = 0;
  for (const value of numbers) {
    lookups += 1;
    if (seen.has(target - value)) {
      return lookups;
    }
    seen.add(value);
  }
  return lookups;
}

const multiplesOfThree = [];
for (let value = 0; value < 3000; value += 3) {
  multiplesOfThree.push(value);
}
assert.equal(countChecksBruteForce(multiplesOfThree, 2000), 499500);
assert.equal(countLookupsWithSet(multiplesOfThree, 2000), 1000);
console.log('brute force checks:', countChecksBruteForce(multiplesOfThree, 2000));
console.log('set lookups:', countLookupsWithSet(multiplesOfThree, 2000));
console.log('All hash technique examples passed.');
