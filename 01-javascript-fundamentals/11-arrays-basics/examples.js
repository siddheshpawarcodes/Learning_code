// Arrays and Array Operations: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert...` line is a claim the lesson makes: it stays silent when the claim is true and
// stops the program with an error when it is false. For arrays we use assert.deepEqual,
// which compares element by element (assert.equal would compare array identity).

const assert = require('node:assert/strict');

console.log('=== 1. Indexes start at 0, the last index is length - 1 ===');

const scores = [90, 75, 82, 64];
assert.equal(scores[0], 90);
assert.equal(scores.length, 4);
assert.equal(scores[scores.length - 1], 64);
assert.equal(scores[4], undefined); // a slot that does not exist is NOT an error
scores[1] = 99; // replace one element
assert.deepEqual(scores, [90, 99, 82, 64]);
console.log(scores);

console.log('');
console.log('=== 2. Two names for one array, and a real copy ===');

const original = [1, 2, 3];
const alias = original; // copies the reference (the ticket), not the array
const copy = original.slice(); // a separate array with the same contents
alias.push(4);
assert.deepEqual(original, [1, 2, 3, 4]); // changed through the other name
assert.deepEqual(copy, [1, 2, 3]); // unaffected
assert.equal(original === alias, true);
assert.equal(original === copy, false); // equal contents, different arrays
console.log('original:', original, 'copy:', copy);

console.log('');
console.log('=== 3. Methods that change the array, and what they return ===');

const line = ['Ana', 'Ben', 'Cy'];
assert.equal(line.push('Di'), 4); // push returns the new length
assert.equal(line.shift(), 'Ana'); // shift returns the removed first element
assert.equal(line.unshift('Eli'), 4); // unshift returns the new length
assert.equal(line.pop(), 'Di'); // pop returns the removed last element
assert.deepEqual(line.splice(1, 1, 'Zed'), ['Ben']); // splice returns what it removed
assert.deepEqual(line, ['Eli', 'Zed', 'Cy']);
console.log(line);

const flipped = line.reverse(); // reverse changes the array AND returns that same array
assert.equal(flipped === line, true);
assert.deepEqual(line, ['Cy', 'Zed', 'Eli']);

console.log('');
console.log('=== 4. Methods that leave the array alone ===');

const letters = ['a', 'b', 'c', 'd', 'e'];
assert.deepEqual(letters.slice(1, 3), ['b', 'c']); // end index is not included
assert.deepEqual(letters.slice(-2), ['d', 'e']); // negative counts from the end
assert.deepEqual(letters.concat(['f']), ['a', 'b', 'c', 'd', 'e', 'f']);
assert.deepEqual(letters.slice().reverse(), ['e', 'd', 'c', 'b', 'a']); // reversed COPY
assert.equal(letters.join('-'), 'a-b-c-d-e');
assert.equal(letters.indexOf('c'), 2);
assert.equal(letters.indexOf('z'), -1); // -1 means "not found"
assert.equal(letters.includes('e'), true);
assert.deepEqual(letters, ['a', 'b', 'c', 'd', 'e']); // none of the above changed it
console.log('letters are still', letters);

console.log('');
console.log('=== 5. Looping: index loop, for...of, and the loop patterns ===');

function sumOf(numbers) {
  let total = 0; // SUM starts at 0
  for (const number of numbers) {
    total = total + number;
  }
  return total;
}

function largestOf(numbers) {
  let largest = numbers[0]; // LARGEST starts from the first element, not from 0
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  return largest;
}

const classScores = [72, 95, 88, 61];
assert.equal(sumOf(classScores), 316);
assert.equal(sumOf(classScores) / classScores.length, 79);
assert.equal(largestOf(classScores), 95);
assert.equal(largestOf([-5, -2, -9]), -2); // starting from 0 would have given the wrong answer
assert.equal(sumOf([]), 0); // an empty array sums to 0
console.log('sum', sumOf(classScores), 'largest', largestOf(classScores));

console.log('');
console.log('=== 6. A function can change the array it receives ===');

function addBonusInPlace(values, bonus) {
  for (let index = 0; index < values.length; index++) {
    values[index] = values[index] + bonus;
  }
}

function withBonus(values, bonus) {
  const result = [];
  for (const value of values) {
    result.push(value + bonus);
  }
  return result;
}

const marks = [50, 60, 70];
assert.deepEqual(withBonus(marks, 5), [55, 65, 75]);
assert.deepEqual(marks, [50, 60, 70]); // the original is untouched
assert.equal(addBonusInPlace(marks, 10), undefined); // returns nothing...
assert.deepEqual(marks, [60, 70, 80]); // ...but the caller's array changed
console.log('marks after the in-place change:', marks);

console.log('');
console.log('=== 7. split, join, and the callback methods ===');

const words = 'the quick brown fox'.split(' ');
assert.deepEqual(words, ['the', 'quick', 'brown', 'fox']);
assert.deepEqual(words.map((word) => word.length), [3, 5, 5, 3]); // same length as the input
assert.deepEqual(words.filter((word) => word.length > 3), ['quick', 'brown']); // may be shorter
assert.equal(words.map((word) => word.toUpperCase()).join('-'), 'THE-QUICK-BROWN-FOX');
assert.equal(words.forEach((word) => word), undefined); // forEach hands back nothing
assert.deepEqual([1, 2, 3].map((number) => { number * 2; }), [undefined, undefined, undefined]); // no return
assert.deepEqual('cat'.split(''), ['c', 'a', 't']);

const numbered = [];
words.forEach((word, index) => {
  numbered.push(index + ': ' + word);
});
console.log(numbered);

console.log('');
console.log('=== 8. Comparing arrays ===');

assert.equal([1, 2, 3] === [1, 2, 3], false); // === compares identity, not contents
assert.deepEqual([1, 2, 3], [1, 2, 3]); // deepEqual compares contents
assert.equal(Array.isArray([1]), true);
assert.equal(typeof [1], 'object'); // typeof cannot tell arrays from other objects
console.log('All array claims in examples.js are true.');
