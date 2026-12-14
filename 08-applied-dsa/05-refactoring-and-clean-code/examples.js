'use strict';

// Runnable examples for the Refactoring and Clean Code lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If this file prints the
// final "All refactoring examples passed." line, the before and after versions agree.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Safety net: run the messy version and the clean version on the same inputs.
function assertSameBehaviour(before, after, inputLists) {
  for (const inputs of inputLists) {
    assert.deepEqual(after(...inputs), before(...inputs), `different result for ${JSON.stringify(inputs)}`);
  }
}

// ---------------------------------------------------------------------------
// Example 1: names, magic numbers, guard clauses
// ---------------------------------------------------------------------------

function pBefore(a, b, c) {
  let r;
  if (a > 0) {
    if (b >= 1) {
      if (c === true) {
        r = a * b * 0.9;
      } else {
        r = a * b;
      }
      if (r > 100) {
        r = r - 5;
      }
    } else {
      r = 0;
    }
  } else {
    r = 0;
  }
  return r;
}

const MEMBER_DISCOUNT_FACTOR = 0.9;
const BIG_ORDER_THRESHOLD = 100;
const BIG_ORDER_REBATE = 5;

function orderTotal(unitPrice, quantity, isMember) {
  if (unitPrice <= 0 || quantity < 1) {
    return 0;
  }
  const baseTotal = unitPrice * quantity;
  const total = isMember ? baseTotal * MEMBER_DISCOUNT_FACTOR : baseTotal;
  return total > BIG_ORDER_THRESHOLD ? total - BIG_ORDER_REBATE : total;
}

printSection('Example 1: names, constants and guard clauses');
const cases1 = [[10, 3, false], [10, 3, true], [50, 4, true], [0, 5, true], [5, 0, false], [-2, 2, false]];
assertSameBehaviour(pBefore, orderTotal, cases1);
console.log('orderTotal(50, 4, true) =', orderTotal(50, 4, true));
console.log('same as the messy version on', cases1.length, 'inputs');

// ---------------------------------------------------------------------------
// Example 2: nested loops replaced by a Set
// ---------------------------------------------------------------------------

function dupBefore(list) {
  for (let i = 0; i < list.length; i++) {
    for (let j = 0; j < list.length; j++) {
      if (i !== j && list[i] === list[j]) {
        return true;
      }
    }
  }
  return false;
}

function hasRepeatedItem(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return true;
    }
    seen.add(item);
  }
  return false;
}

printSection('Example 2: nested loops to a Set');
const cases2 = [[[1, 2, 3]], [[1, 2, 1]], [[]], [['a', 'b', 'a']], [[7]]];
assertSameBehaviour(dupBefore, hasRepeatedItem, cases2);
console.log('hasRepeatedItem([1, 2, 1]) =', hasRepeatedItem([1, 2, 1]));
console.log('hasRepeatedItem([1, 2, 3]) =', hasRepeatedItem([1, 2, 3]));

// ---------------------------------------------------------------------------
// Example 3: copy-pasted loops become one helper that takes a rule
// ---------------------------------------------------------------------------

function countBefore(words, kind) {
  let n = 0;
  if (kind === 'short') {
    for (let i = 0; i < words.length; i++) {
      if (words[i].length <= 3) {
        n++;
      }
    }
  } else {
    for (let i = 0; i < words.length; i++) {
      if (words[i].length > 3) {
        n++;
      }
    }
  }
  return n;
}

const MAX_SHORT_LENGTH = 3;

function countMatching(items, shouldCount) {
  let count = 0;
  for (const item of items) {
    if (shouldCount(item)) {
      count += 1;
    }
  }
  return count;
}

function countWordsOfKind(words, kind) {
  const isShort = (word) => word.length <= MAX_SHORT_LENGTH;
  return kind === 'short' ? countMatching(words, isShort) : countMatching(words, (word) => !isShort(word));
}

printSection('Example 3: one helper, two rules');
const words = ['a', 'tree', 'is', 'tall', 'oak'];
assertSameBehaviour(countBefore, countWordsOfKind, [[words, 'short'], [words, 'long'], [[], 'short']]);
console.log('short words:', countWordsOfKind(words, 'short'));
console.log('long words:', countWordsOfKind(words, 'long'));

// ---------------------------------------------------------------------------
// Example 4: do not change the caller's data
// ---------------------------------------------------------------------------

function topScoresBefore(scores, count) {
  scores.sort((a, b) => b - a);
  return scores.slice(0, count);
}

function topScores(scores, count) {
  return [...scores].sort((a, b) => b - a).slice(0, count);
}

printSection('Example 4: no surprise changes to the input');
const original = [3, 9, 4];
assert.deepEqual(topScores(original, 2), [9, 4]);
assert.deepEqual(original, [3, 9, 4]);
topScoresBefore(original, 2);
assert.deepEqual(original, [9, 4, 3]);
console.log('clean version left the input as [3, 9, 4]');
console.log('messy version reordered it to [9, 4, 3]');

console.log('');
console.log('All refactoring examples passed.');
