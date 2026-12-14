'use strict';

// Strings as Data Structures: runnable examples for lesson.md. Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion; a false claim stops the program.
// Sections 1, 4, 5, 6 are lesson Examples 1, 3, 4, 5; sections 2 and 3 together are Example 2.

const assert = require('node:assert/strict');

// 1. A string is an immutable row of characters -------------------------------------------
console.log('=== 1. Indexing and immutability ===');
const word = 'cat';
assert.equal(word.length, 3);
assert.equal(word[0], 'c');
assert.equal(word[3], undefined); // one past the end
assert.throws(() => {
  word[0] = 'b'; // 'use strict' makes the refused edit loud; sloppy mode ignores it silently
}, TypeError);

const letters = [...word]; // an array is the editable twin of a string
letters[0] = 'r';
assert.equal('b' + word.slice(1), 'bat'); // a NEW string built from kept pieces
assert.equal(letters.join(''), 'rat');
assert.equal(word, 'cat'); // the original never changed
assert.equal('hi\u{1F600}'.length, 4); // an emoji takes two code units
assert.equal([...'hi\u{1F600}'].length, 3);
console.log('b' + word.slice(1), letters.join(''), word);

// 2. Counting copies: the copy model ------------------------------------------------------
console.log('=== 2. Copies made while building text ===');
function copiesByPlus(charCount) {
  let copies = 0;
  for (let length = 1; length <= charCount; length += 1) {
    copies += length; // result = result + 'x' writes out the whole new string
  }
  return copies;
}

assert.equal(copiesByPlus(100), 5050); // n(n + 1) / 2 copies, against 100 for one join
console.log(copiesByPlus(10), copiesByPlus(100), copiesByPlus(1000));

// 3. A StringBuilder: pieces in an array, one join at the end -------------------------------
console.log('=== 3. StringBuilder ===');
class StringBuilder {
  constructor() {
    this.pieces = [];
    this.cached = null; // the joined text, kept until the next append
  }

  append(text) {
    this.pieces.push(text);
    this.cached = null; // the old joined text is out of date
    return this; // returning the builder lets calls chain
  }

  toString() {
    if (this.cached === null) {
      this.cached = this.pieces.join('');
    }
    return this.cached;
  }
}

const builder = new StringBuilder().append('Hello').append(', ').append('world');
assert.equal(builder.toString(), 'Hello, world');
assert.equal(builder.pieces.length, 3);
builder.append('!');
assert.equal(builder.toString(), 'Hello, world!'); // the cache was reset by append
console.log(builder.toString(), builder.pieces.length);

// 4. Naive substring search, every comparison counted ---------------------------------------
console.log('=== 4. Naive search and rotations ===');
function searchWithCount(text, pattern) {
  let comparisons = 0;
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length) {
      comparisons += 1;
      if (text[start + offset] !== pattern[offset]) {
        break;
      }
      offset += 1;
    }
    if (offset === pattern.length) {
      return { index: start, comparisons };
    }
  }
  return { index: -1, comparisons };
}

function isRotationOf(first, second) {
  return first.length === second.length && searchWithCount(first + first, second).index !== -1;
}

assert.deepEqual(searchWithCount('hello world', 'world'), { index: 6, comparisons: 11 });
assert.deepEqual(searchWithCount('aaaaaaaaaa', 'aaab'), { index: -1, comparisons: 28 }); // 7 * 4
assert.equal(isRotationOf('abcde', 'cdeab'), true);
assert.equal(isRotationOf('abcde', 'cdeba'), false);
console.log(searchWithCount('hello world', 'world'), searchWithCount('aaaaaaaaaa', 'aaab'));

// 5. Tokenising with a position ---------------------------------------------------------------
console.log('=== 5. A tokenizer ===');
function isDigit(char) {
  return char >= '0' && char <= '9';
}

function tokenize(text) {
  const tokens = [];
  let position = 0;
  while (position < text.length) {
    if (text[position] === ' ') {
      position += 1;
    } else if (isDigit(text[position])) {
      let end = position;
      while (end < text.length && isDigit(text[end])) {
        end += 1;
      }
      tokens.push(text.slice(position, end)); // one slice per token, not per character
      position = end;
    } else {
      tokens.push(text[position]); // any other character is a one-character token
      position += 1;
    }
  }
  return tokens;
}

assert.deepEqual(tokenize('12 + 345*(6-7)'), ['12', '+', '345', '*', '(', '6', '-', '7', ')']);
assert.deepEqual(tokenize('   '), []);
console.log(tokenize('12 + 345*(6-7)').join('|'));

// 6. Four small tools: palindrome, anagram, subsequence, runs ---------------------------------
console.log('=== 6. Small tools ===');
function isPalindromeByMirror(text) {
  for (let left = 0, right = text.length - 1; left < right; left += 1, right -= 1) {
    if (text[left] !== text[right]) {
      return false;
    }
  }
  return true;
}

function areAnagrams(first, second) {
  const counts = new Array(26).fill(0); // slot 0 is 'a', slot 25 is 'z'
  for (const char of first) {
    counts[char.charCodeAt(0) - 97] += 1;
  }
  for (const char of second) {
    counts[char.charCodeAt(0) - 97] -= 1;
  }
  return counts.every((count) => count === 0);
}

function isSubsequenceOf(pattern, text) {
  let matched = 0;
  for (let i = 0; i < text.length && matched < pattern.length; i += 1) {
    if (text[i] === pattern[matched]) {
      matched += 1;
    }
  }
  return matched === pattern.length;
}

function toRuns(text) {
  const runs = [];
  for (let i = 0; i < text.length; i += 1) {
    if (i > 0 && text[i] === text[i - 1]) {
      runs[runs.length - 1][1] += 1; // the same letter again: grow the last run
    } else {
      runs.push([text[i], 1]);
    }
  }
  return runs;
}

assert.equal(isPalindromeByMirror('level'), true);
assert.equal(isPalindromeByMirror('abca'), false);
assert.equal(areAnagrams('listen', 'silent'), true);
assert.equal(areAnagrams('abc', 'abd'), false);
assert.equal(isSubsequenceOf('ace', 'abcde'), true);
assert.equal(isSubsequenceOf('aec', 'abcde'), false);
assert.deepEqual(toRuns('aaabcc'), [['a', 3], ['b', 1], ['c', 2]]);
console.log(isPalindromeByMirror('level'), areAnagrams('listen', 'silent'), isSubsequenceOf('ace', 'abcde'));
console.log(toRuns('aaabcc').map(([char, count]) => char + count).join(''));

console.log('All examples passed.');
