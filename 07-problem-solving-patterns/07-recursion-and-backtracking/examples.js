'use strict';

// Runnable examples for the Recursion and Backtracking lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If the final line
// "All recursion-and-backtracking examples passed." prints, those claims are true.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: all subsets (choose / explore / un-choose with a start index)

function listSubsets(items) {
  const results = [];
  const path = [];

  function explore(start) {
    results.push([...path]); // record a COPY: path keeps changing later
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]); // choose
      explore(index + 1); // explore
      path.pop(); // un-choose
    }
  }

  explore(0);
  return results;
}

printSection('Example 1: subsets');
const subsetsOfThree = listSubsets([1, 2, 3]);
console.log(subsetsOfThree.map((subset) => '[' + subset.join(',') + ']').join(' '));
assert.equal(subsetsOfThree.length, 8); // 2 * 2 * 2
assert.deepEqual(listSubsets([]), [[]]);
assert.equal(listSubsets([1, 2, 3, 4, 5]).length, 32);

// Example 2: all permutations (a used[] array decides who is still available)

function listPermutations(items) {
  const results = [];
  const path = [];
  const used = items.map(() => false);

  function explore() {
    if (path.length === items.length) {
      results.push([...path]);
      return;
    }
    for (let index = 0; index < items.length; index += 1) {
      if (used[index]) {
        continue;
      }
      used[index] = true; // choose
      path.push(items[index]);
      explore(); // explore
      path.pop(); // un-choose, both changes
      used[index] = false;
    }
  }

  explore();
  return results;
}

printSection('Example 2: permutations');
const orderings = listPermutations(['a', 'b', 'c']);
console.log(orderings.map((order) => order.join('')).join(' '));
assert.equal(orderings.length, 6);
assert.equal(listPermutations([1, 2, 3, 4]).length, 24);
assert.deepEqual(listPermutations([]), [[]]);

// Example 3: combination sum, with and without pruning

function combinationSum(candidates, target) {
  const sorted = [...candidates].sort((a, b) => a - b);
  const results = [];
  const path = [];
  let calls = 0;

  function explore(start, remaining) {
    calls += 1;
    if (remaining === 0) {
      results.push([...path]);
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      if (sorted[index] > remaining) {
        break; // pruning: sorted, so every later candidate is even bigger
      }
      path.push(sorted[index]);
      explore(index, remaining - sorted[index]); // same index: reuse is allowed
      path.pop();
    }
  }

  explore(0, target);
  return { results, calls };
}

printSection('Example 3: combination sum');
const found = combinationSum([2, 3, 6, 7], 7);
console.log(JSON.stringify(found.results));
assert.deepEqual(found.results, [[2, 2, 3], [7]]);
assert.deepEqual(combinationSum([2], 1).results, []);

function countCallsWithoutPruning(sorted, target) {
  let calls = 0;
  function explore(start, remaining) {
    calls += 1;
    if (remaining <= 0) {
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      explore(index, remaining - sorted[index]); // no check: walks into negative totals
    }
  }
  explore(0, target);
  return calls;
}

const calls = {
  none: countCallsWithoutPruning([2, 3, 6, 7], 7),
  pruned: found.calls,
};
console.log('calls with no pruning:', calls.none, ' calls with pruning:', calls.pruned);
assert.ok(calls.pruned < calls.none);

// Example 4: word search on a grid (mark the cell, explore, unmark it)

function wordExists(grid, word) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = grid.map((row) => row.map(() => false));

  function explore(row, col, matched) {
    if (matched === word.length) {
      return true;
    }
    if (row < 0 || col < 0 || row >= rows || col >= cols) {
      return false;
    }
    if (visited[row][col] || grid[row][col] !== word[matched]) {
      return false;
    }
    visited[row][col] = true; // choose
    const found =
      explore(row + 1, col, matched + 1) ||
      explore(row - 1, col, matched + 1) ||
      explore(row, col + 1, matched + 1) ||
      explore(row, col - 1, matched + 1);
    visited[row][col] = false; // un-choose
    return found;
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (explore(row, col, 0)) {
        return true;
      }
    }
  }
  return false;
}

printSection('Example 4: word search');
const letters = [
  ['A', 'B', 'C'],
  ['S', 'F', 'C'],
  ['A', 'D', 'E'],
];
console.log('ABCCED:', wordExists(letters, 'ABCCED'));
console.log('ABCB:', wordExists(letters, 'ABCB'));
assert.equal(wordExists(letters, 'ABCCED'), true);
assert.equal(wordExists(letters, 'ABCB'), false); // would reuse the B
assert.equal(wordExists(letters, 'ADEC'), true);

// Counting the tree

printSection('Counting the tree');
function factorial(n) {
  return n <= 1 ? 1 : n * factorial(n - 1);
}
assert.equal(factorial(5), listPermutations([1, 2, 3, 4, 5]).length);
console.log('subsets of 10 items:', 2 ** 10, ' orderings of 8 items:', factorial(8));

console.log('');
console.log('All recursion-and-backtracking examples passed.');
