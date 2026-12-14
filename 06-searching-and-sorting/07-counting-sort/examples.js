// Counting Sort and Other Non-Comparison Sorts: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false. Nothing here uses the built-in sorting method.

const assert = require('node:assert/strict');

// 1. Counting sort for whole numbers 0..maxValue: tally, then rebuild by walking the counters in order.
function countingSort(numbers, maxValue) {
  const counts = new Array(maxValue + 1).fill(0);
  for (const value of numbers) counts[value] += 1;
  const sorted = [];
  for (let value = 0; value <= maxValue; value++) {
    for (let copy = 0; copy < counts[value]; copy++) sorted.push(value);
  }
  return sorted;
}
assert.deepEqual(countingSort([7, 3, 9, 3, 0, 7, 7, 10, 5, 3], 10), [0, 3, 3, 3, 5, 7, 7, 7, 9, 10]);
assert.deepEqual(countingSort([], 5), []);

// 2. Negatives and big starting points: the slot of a value is value - low. The range decides the cost.
function sortIntegers(numbers, maxRangeSize) {
  if (numbers.length === 0) return [];
  let low = numbers[0];
  let high = numbers[0];
  for (const value of numbers) {
    if (value < low) low = value;
    if (value > high) high = value;
  }
  const rangeSize = high - low + 1;
  if (rangeSize > maxRangeSize) {
    throw new Error('range of ' + rangeSize + ' is too wide for counting sort');
  }
  const counts = new Array(rangeSize).fill(0);
  for (const value of numbers) counts[value - low] += 1;
  const sorted = [];
  for (let slot = 0; slot < rangeSize; slot++) {
    for (let copy = 0; copy < counts[slot]; copy++) sorted.push(slot + low);
  }
  return sorted;
}
assert.deepEqual(sortIntegers([-3, 4, -8, 0, 4, -3, 2], 100), [-8, -3, -3, 0, 2, 4, 4]);
assert.throws(() => sortIntegers([5, 1000000000], 1000), /too wide/);

// 3. Stable counting sort: prefix sums say where each key's block ENDS; walking right to left keeps ties in order.
function stableCountingSort(items, keyOf, maxKey) {
  const counts = new Array(maxKey + 1).fill(0);
  for (const item of items) counts[keyOf(item)] += 1;
  for (let key = 1; key <= maxKey; key++) counts[key] += counts[key - 1];
  const output = new Array(items.length);
  for (let index = items.length - 1; index >= 0; index--) {
    const key = keyOf(items[index]);
    counts[key] -= 1;
    output[counts[key]] = items[index];
  }
  return output;
}
const students = [
  { name: 'Ana', grade: 3 }, { name: 'Ben', grade: 1 }, { name: 'Cy', grade: 3 },
  { name: 'Dee', grade: 0 }, { name: 'Eli', grade: 1 }, { name: 'Fay', grade: 3 },
];
const byGrade = stableCountingSort(students, (student) => student.grade, 3);
assert.deepEqual(byGrade.map((student) => student.name), ['Dee', 'Ben', 'Eli', 'Ana', 'Cy', 'Fay']);

// 4. LSD radix sort: one stable counting pass per digit, least significant digit first.
function digitAt(number, place) {
  return Math.floor(number / place) % 10;
}

function radixSort(numbers) {
  let current = [...numbers];
  let biggest = 0;
  for (const value of current) {
    if (value > biggest) biggest = value;
  }
  for (let place = 1; Math.floor(biggest / place) > 0; place *= 10) {
    current = stableCountingSort(current, (value) => digitAt(value, place), 9);
  }
  return current;
}
assert.deepEqual(radixSort([170, 45, 75, 90, 802, 24, 2, 66]), [2, 24, 45, 66, 75, 90, 170, 802]);
assert.deepEqual(radixSort([]), []);
assert.deepEqual(radixSort([0, 0]), [0, 0]);

// Radix sort on words of the SAME length: the last letter first, 26 counters per pass.
function radixSortWords(words) {
  let current = [...words];
  const length = words.length === 0 ? 0 : words[0].length;
  for (let position = length - 1; position >= 0; position--) {
    current = stableCountingSort(current, (word) => word.charCodeAt(position) - 97, 25);
  }
  return current;
}
assert.deepEqual(radixSortWords(['dab', 'cab', 'fad', 'bad', 'dad', 'ebb', 'ace']), ['ace', 'bad', 'cab', 'dab', 'dad', 'ebb', 'fad']);

// 5. Bucket sort for decimals in [0, 1): spread into buckets by range, sort each small bucket, join.
function insertionSort(items) {
  for (let next = 1; next < items.length; next++) {
    const value = items[next];
    let slot = next;
    while (slot > 0 && items[slot - 1] > value) {
      items[slot] = items[slot - 1];
      slot -= 1;
    }
    items[slot] = value;
  }
}

function bucketSort(values, bucketCount) {
  const buckets = [];
  for (let index = 0; index < bucketCount; index++) buckets.push([]);
  for (const value of values) buckets[Math.floor(value * bucketCount)].push(value);
  const result = [];
  for (const bucket of buckets) {
    insertionSort(bucket);
    for (const value of bucket) result.push(value);
  }
  return result;
}
assert.deepEqual(
  bucketSort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68], 10),
  [0.12, 0.17, 0.21, 0.23, 0.26, 0.39, 0.68, 0.72, 0.78, 0.94],
);

// 6. Frequency sort: counters give each letter's count; buckets indexed BY COUNT give the order.
function frequencySort(text) {
  const letterCounts = new Array(26).fill(0);
  for (const letter of text) letterCounts[letter.charCodeAt(0) - 97] += 1;
  const buckets = [];
  for (let count = 0; count <= text.length; count++) buckets.push([]);
  for (let slot = 0; slot < 26; slot++) {
    if (letterCounts[slot] > 0) {
      buckets[letterCounts[slot]].push(String.fromCharCode(97 + slot));
    }
  }
  let result = '';
  for (let count = text.length; count >= 1; count--) {
    for (const letter of buckets[count]) result += letter.repeat(count);
  }
  return result;
}
assert.equal(frequencySort('mississippi'), 'iiiissssppm');
assert.equal(frequencySort(''), '');

console.log('counting sort :', countingSort([7, 3, 9, 3, 0, 7, 7, 10, 5, 3], 10).join(' '));
console.log('with negatives:', sortIntegers([-3, 4, -8, 0, 4, -3, 2], 100).join(' '));
console.log('stable by grade:', byGrade.map((student) => student.name).join(' '));
console.log('radix sort    :', radixSort([170, 45, 75, 90, 802, 24, 2, 66]).join(' '));
console.log('radix on words:', radixSortWords(['dab', 'cab', 'fad', 'bad', 'dad', 'ebb', 'ace']).join(' '));
console.log('bucket sort   :', bucketSort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68], 10).join(' '));
console.log('frequency sort:', frequencySort('mississippi'));
console.log('All counting-sort examples passed.');
