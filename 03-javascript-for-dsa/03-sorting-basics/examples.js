// Sorting Basics with sort() and Comparators: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert...` line is a claim the lesson makes: it stays silent when the claim is true and
// stops the program with an error when it is false. For arrays we use assert.deepEqual,
// which compares element by element.

const assert = require('node:assert/strict');

console.log('=== 1. The default order compares text ===');

const scores = [10, 9, 100, 1];
assert.deepEqual(scores.slice().sort(), [1, 10, 100, 9]); // '10' comes before '9' as text
assert.deepEqual(scores.slice().sort((a, b) => a - b), [1, 9, 10, 100]); // negative: a first
assert.deepEqual(scores.slice().sort((a, b) => b - a), [100, 10, 9, 1]); // swap a and b
assert.deepEqual(scores, [10, 9, 100, 1]); // sorting copies left the original alone
console.log('numbers need a comparator:', scores.slice().sort((a, b) => a - b));

const mixedCase = ['pear', 'Zoe', 'apple', 'Ben'];
assert.deepEqual(mixedCase.slice().sort(), ['Ben', 'Zoe', 'apple', 'pear']); // capitals first
assert.deepEqual(mixedCase.slice().sort((a, b) => a.localeCompare(b)), ['apple', 'Ben', 'pear', 'Zoe']);
console.log('words with localeCompare:', mixedCase.slice().sort((a, b) => a.localeCompare(b)));

console.log('');
console.log('=== 2. sort changes the array and returns that same array ===');

const prices = [30, 10, 20];
const result = prices.sort((a, b) => a - b);
assert.equal(result === prices, true); // two names, one array
assert.deepEqual(prices, [10, 20, 30]); // the old order is gone
console.log('prices after sort:', prices);

console.log('');
console.log('=== 3. A comparator must return a number ===');

const booleanComparator = [5, 1, 4];
booleanComparator.sort((a, b) => a > b); // true or false is not negative, zero or positive
assert.deepEqual(booleanComparator, [5, 1, 4]); // Node leaves the array unsorted
const noReturn = [5, 1, 4];
noReturn.sort((a, b) => { a - b; }); // braces without return give undefined
assert.deepEqual(noReturn, [5, 1, 4]);
assert.deepEqual(['b', 'a'].sort((a, b) => a - b), ['b', 'a']); // 'b' - 'a' is NaN: a tie
console.log('broken comparators leave the array as it was');

console.log('');
console.log('=== 4. Stability and sorting by an object field ===');

const names = ['maya', 'Omar', 'lena', 'Zed', 'Ana'];
const byLength = names.slice().sort((a, b) => a.length - b.length);
assert.deepEqual(byLength, ['Zed', 'Ana', 'maya', 'Omar', 'lena']); // ties keep their order
console.log('by length:', byLength);

const students = [
  { name: 'Maya', grade: 90 },
  { name: 'Omar', grade: 85 },
  { name: 'Lena', grade: 90 },
  { name: 'Ben', grade: 85 },
  { name: 'Ana', grade: 70 },
];

function compareStudents(first, second) {
  if (first.grade !== second.grade) {
    return second.grade - first.grade; // higher grade first
  }
  return first.name.localeCompare(second.name); // same grade: A to Z
}

const ranking = students.slice().sort(compareStudents).map((student) => student.name);
assert.deepEqual(ranking, ['Lena', 'Maya', 'Ben', 'Omar', 'Ana']);
assert.equal(students[0].name, 'Maya'); // the original list still starts with Maya
console.log('ranking:', ranking);

console.log('');
console.log('=== 5. Letters, sortedness, median, duplicates ===');

function sortLetters(word) {
  return word.split('').sort().join('');
}

function isSortedAscending(numbers) {
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index - 1] > numbers[index]) {
      return false;
    }
  }
  return true;
}

function median(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const middle = Math.floor(sorted.length / 2);
  if (sorted.length % 2 === 1) {
    return sorted[middle];
  }
  return (sorted[middle - 1] + sorted[middle]) / 2;
}

function hasDuplicate(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  for (let index = 1; index < sorted.length; index++) {
    if (sorted[index - 1] === sorted[index]) {
      return true;
    }
  }
  return false;
}

assert.equal(sortLetters('listen'), 'eilnst');
assert.equal(sortLetters('listen'), sortLetters('silent')); // anagrams share sorted letters
assert.equal(isSortedAscending([2, 5, 5, 9]), true); // equal neighbours are allowed
assert.equal(isSortedAscending([2, 5, 3, 9]), false);
assert.equal(isSortedAscending([]), true); // no pairs, nothing out of order
assert.equal(isSortedAscending([7]), true);
assert.equal(median([4, 8, 1]), 4);
assert.equal(median([7, 1, 9, 3]), 5); // average of 3 and 7
assert.equal(hasDuplicate([4, 8, 1, 8]), true);
assert.equal(hasDuplicate([4, 8, 1]), false);
console.log('median of [7, 1, 9, 3] is', median([7, 1, 9, 3]));

console.log('');
console.log('=== 6. Natural order for names with numbers, undefined goes last ===');

const files = ['item10', 'item2', 'item1'];
assert.deepEqual(files.slice().sort(), ['item1', 'item10', 'item2']); // text order
assert.deepEqual(
  files.slice().sort((a, b) => a.localeCompare(b, undefined, { numeric: true })),
  ['item1', 'item2', 'item10']
);
assert.deepEqual([3, undefined, 1, 2].sort((a, b) => b - a), [3, 2, 1, undefined]);
console.log('All sorting claims in examples.js are true.');
