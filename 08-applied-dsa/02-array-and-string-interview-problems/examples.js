'use strict';

// Runnable examples for the Mixed Array and String Interview Problems lesson.
// Run with:  node examples.js

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// ---------------------------------------------------------------------------
// Example 1: majority element, three ways
// ---------------------------------------------------------------------------

// Brute force idea made smarter: count every value with a Map. O(n) time, O(n) space.
function majorityByCounting(values) {
  const counts = new Map();
  for (const value of values) {
    const seen = (counts.get(value) || 0) + 1;
    counts.set(value, seen);
    if (seen > values.length / 2) {
      return value;
    }
  }
  return null;
}

// Sorting idea: a value held by more than half the items must sit in the middle slot.
function majorityBySorting(values) {
  const sortedCopy = values.slice().sort((a, b) => a - b);
  const middle = sortedCopy[Math.floor(sortedCopy.length / 2)];
  let howMany = 0;
  for (const value of values) {
    if (value === middle) {
      howMany += 1;
    }
  }
  return howMany > values.length / 2 ? middle : null;
}

// Voting idea: different values cancel each other; the majority survives. O(n) time, O(1) space.
function majorityByVoting(values) {
  let candidate = null;
  let votes = 0;
  for (const value of values) {
    if (votes === 0) {
      candidate = value;
    }
    votes += value === candidate ? 1 : -1;
  }
  let howMany = 0;
  for (const value of values) {
    if (value === candidate) {
      howMany += 1;
    }
  }
  return howMany > values.length / 2 ? candidate : null;
}

printSection('Majority element, three ways');
const ballots = [4, 7, 4, 4, 9, 4, 7, 4];
for (const method of [majorityByCounting, majorityBySorting, majorityByVoting]) {
  console.log(method.name + ': ' + method(ballots));
  assert.equal(method(ballots), 4);
  assert.equal(method([1, 2, 3, 1]), null); // exactly half is not a majority
  assert.equal(method([]), null);
}

// ---------------------------------------------------------------------------
// Example 2: longest common prefix
// ---------------------------------------------------------------------------

function longestCommonPrefix(words) {
  if (words.length === 0) {
    return '';
  }
  const first = words[0];
  for (let column = 0; column < first.length; column += 1) {
    for (let row = 1; row < words.length; row += 1) {
      if (column === words[row].length || words[row][column] !== first[column]) {
        return first.slice(0, column);
      }
    }
  }
  return first;
}

printSection('Longest common prefix');
console.log(JSON.stringify(longestCommonPrefix(['flower', 'flow', 'flight'])));
assert.equal(longestCommonPrefix(['flower', 'flow', 'flight']), 'fl');
assert.equal(longestCommonPrefix(['dog', 'racecar']), '');
assert.equal(longestCommonPrefix(['solo']), 'solo');
assert.equal(longestCommonPrefix(['ab', 'ab', 'a']), 'a');

// ---------------------------------------------------------------------------
// Example 3: longest palindromic substring by expanding around a centre
// ---------------------------------------------------------------------------

function longestPalindrome(text) {
  let bestStart = 0;
  let bestLength = 0;
  for (let centre = 0; centre < text.length; centre += 1) {
    for (const extra of [0, 1]) {
      let left = centre;
      let right = centre + extra;
      while (left >= 0 && right < text.length && text[left] === text[right]) {
        left -= 1;
        right += 1;
      }
      const length = right - left - 1;
      if (length > bestLength) {
        bestLength = length;
        bestStart = left + 1;
      }
    }
  }
  return text.slice(bestStart, bestStart + bestLength);
}

printSection('Longest palindromic substring');
console.log(longestPalindrome('forgeeksskeegfor') + ' ' + longestPalindrome('abacdc'));
assert.equal(longestPalindrome('forgeeksskeegfor'), 'geeksskeeg');
assert.equal(longestPalindrome('abacdc'), 'aba');
assert.equal(longestPalindrome('cbbd'), 'bb');
assert.equal(longestPalindrome(''), '');

// ---------------------------------------------------------------------------
// Example 4: compress a character array in place (reader and writer)
// ---------------------------------------------------------------------------

function compressInPlace(chars) {
  let writeIndex = 0;
  let readIndex = 0;
  while (readIndex < chars.length) {
    const letter = chars[readIndex];
    let runEnd = readIndex;
    while (runEnd < chars.length && chars[runEnd] === letter) {
      runEnd += 1;
    }
    chars[writeIndex] = letter;
    writeIndex += 1;
    const runLength = runEnd - readIndex;
    if (runLength > 1) {
      for (const digit of String(runLength)) {
        chars[writeIndex] = digit;
        writeIndex += 1;
      }
    }
    readIndex = runEnd;
  }
  return writeIndex;
}

printSection('Compress in place');
const letters = 'aabbbbbbbbbbbbc'.split('');
const newLength = compressInPlace(letters);
console.log(letters.slice(0, newLength).join('') + ' (length ' + newLength + ')');
assert.equal(letters.slice(0, newLength).join(''), 'a2b12c');
const single = ['z'];
assert.equal(compressInPlace(single), 1);
assert.equal(compressInPlace([]), 0);

console.log('');
console.log('All interview-problem examples passed.');
