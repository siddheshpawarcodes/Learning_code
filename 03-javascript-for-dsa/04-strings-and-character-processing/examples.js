// Strings and Character Processing: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert.equal(actual, expected)` line is a claim the lesson makes: it stays silent when the
// claim is true and stops the program with an error when it is false.

const assert = require('node:assert/strict');

console.log('=== 1. Characters are numbers underneath ===');

assert.equal('A'.charCodeAt(0), 65);
assert.equal('a'.charCodeAt(0), 97);
assert.equal('0'.charCodeAt(0), 48);
assert.equal(' '.charCodeAt(0), 32);
assert.equal(String.fromCharCode(72, 105), 'Hi'); // several codes at once
assert.equal('a'.charCodeAt(0) - 'A'.charCodeAt(0), 32); // small and capital differ by 32
assert.equal('a' + 1, 'a1'); // + on a character joins text, it does not add
assert.ok(Number.isNaN('a' - 1)); // subtracting from text gives NaN ("not a number")
assert.ok(Number.isNaN('abc'.charCodeAt(9))); // asking for a position that does not exist
assert.equal('😀'.length, 2); // some characters use two storage units
console.log('A is', 'A'.charCodeAt(0), 'and a is', 'a'.charCodeAt(0));

console.log('');
console.log('=== 2. Range tests and case conversion by code ===');

function isUpperLetter(character) {
  const code = character.charCodeAt(0);
  return code >= 65 && code <= 90; // both tests must hold, so && joins them
}

function whisperByCode(text) {
  let result = '';
  for (const character of text) {
    if (isUpperLetter(character)) {
      result += String.fromCharCode(character.charCodeAt(0) + 32);
    } else {
      result += character; // digits, spaces and small letters stay as they are
    }
  }
  return result;
}

assert.equal(isUpperLetter('G'), true);
assert.equal(isUpperLetter('g'), false);
assert.equal(whisperByCode('Hello, WORLD 42'), 'hello, world 42');
console.log(whisperByCode('Hello, WORLD 42'));

console.log('');
console.log('=== 3. Cleaning text and testing palindromes ===');

function keepLettersAndDigits(text) {
  let kept = '';
  for (const character of text.toLowerCase()) {
    const code = character.charCodeAt(0);
    const isLetter = code >= 97 && code <= 122;
    const isDigit = code >= 48 && code <= 57;
    if (isLetter || isDigit) {
      kept += character;
    }
  }
  return kept;
}

function isPalindromeText(text) {
  const cleaned = keepLettersAndDigits(text);
  const reversed = cleaned.split('').reverse().join('');
  return cleaned === reversed;
}

assert.equal(isPalindromeText('A man, a plan, a canal: Panama'), true);
assert.equal(isPalindromeText('Hello'), false);
assert.equal(isPalindromeText(''), true); // nothing to compare
console.log(isPalindromeText('A man, a plan, a canal: Panama'));

console.log('');
console.log('=== 4. Words, splitting and tidying ===');

assert.deepEqual('a  b'.split(' '), ['a', '', 'b']); // two spaces leave an empty piece
assert.deepEqual('a  b'.split(' ').filter((piece) => piece !== ''), ['a', 'b']);

function tidySentence(text) {
  const words = text.trim().toLowerCase().split(' ').filter((word) => word !== '');
  if (words.length === 0) {
    return '';
  }
  const sentence = words.join(' ');
  const capitalised = sentence[0].toUpperCase() + sentence.slice(1);
  return sentence.endsWith('.') ? capitalised : capitalised + '.';
}

assert.equal(tidySentence('  the   QUICK brown  fox '), 'The quick brown fox.');
assert.equal(tidySentence('Already fine.'), 'Already fine.');
assert.equal(tidySentence('   '), '');
console.log(tidySentence('  the   QUICK brown  fox '));

console.log('');
console.log('=== 5. Run-length encoding ===');

function runLengthEncode(text) {
  if (text === '') {
    return '';
  }
  let result = '';
  let runCharacter = text[0];
  let runLength = 1;
  for (let index = 1; index < text.length; index += 1) {
    if (text[index] === runCharacter) {
      runLength += 1;
    } else {
      result += runCharacter + runLength; // close the run that just ended
      runCharacter = text[index];
      runLength = 1;
    }
  }
  result += runCharacter + runLength; // the last run is never closed inside the loop
  return result;
}

assert.equal(runLengthEncode('aaabccdddd'), 'a3b1c2d4');
assert.equal(runLengthEncode(''), '');
console.log(runLengthEncode('aaabccdddd'));

console.log('');
console.log('=== 6. Shifting letters around the alphabet ===');

const indexOfY = 'y'.charCodeAt(0) - 97; // a is 0, b is 1, ... z is 25
assert.equal((indexOfY + 3) % 26, 1); // 27 wraps around to 1, which is b
assert.equal(String.fromCharCode(97 + ((indexOfY + 3) % 26)), 'b');
assert.equal(-1 % 26, -1); // % keeps the sign of the left number: the trap with negative shifts
assert.equal(((-1 % 26) + 26) % 26, 25); // the fix: add 26 and take % 26 again
console.log('y shifted by 3 is', String.fromCharCode(97 + ((indexOfY + 3) % 26)));

console.log('');
console.log('=== 7. Comparing strings ===');

assert.equal('apple' < 'apricot', true); // first difference: p (112) before r (114)
assert.equal('Zebra' < 'apple', true); // Z is 90 and a is 97
assert.equal('b' < 'B', false);
assert.equal('app' < 'apple', true); // a shorter start comes first
assert.deepEqual(['banana', 'Cherry', 'apple'].sort(), ['Cherry', 'apple', 'banana']);
assert.deepEqual(
  ['banana', 'Cherry', 'apple'].sort((a, b) => a.toLowerCase().localeCompare(b.toLowerCase())),
  ['apple', 'banana', 'Cherry']
);
console.log('sorted by code: ', ['banana', 'Cherry', 'apple'].sort().join(' '));

console.log('');
console.log('=== 8. Building a big string from pieces ===');

const pieces = [];
for (let number = 1; number <= 5; number += 1) {
  pieces.push(String(number));
}
assert.equal(pieces.join(','), '1,2,3,4,5'); // the glue goes BETWEEN pieces only
assert.equal([].join(','), ''); // no pieces, no glue
console.log(pieces.join(','));

console.log('');
console.log('All claims in examples.js are true.');
