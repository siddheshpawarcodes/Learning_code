'use strict';

// Runnable examples for the Dynamic Programming: Memoization lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If the final line
// "All dp-memoization examples passed." prints, those claims are true.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: Fibonacci, plain recursion against recursion with a cache

function fibPlain(n, counter) {
  counter.calls += 1;
  if (n < 2) {
    return n;
  }
  return fibPlain(n - 1, counter) + fibPlain(n - 2, counter);
}

function fibMemo(n, memo, counter) {
  counter.calls += 1;
  if (n < 2) {
    return n;
  }
  if (memo.has(n)) {
    return memo.get(n); // a cache hit: no further calls
  }
  const answer = fibMemo(n - 1, memo, counter) + fibMemo(n - 2, memo, counter);
  memo.set(n, answer); // store before returning
  return answer;
}

printSection('Example 1: Fibonacci with and without a cache');
const plainCounter = { calls: 0 };
const memoCounter = { calls: 0 };
const memoTable = new Map();
console.log('plain', fibPlain(20, plainCounter), plainCounter.calls);
console.log('memo ', fibMemo(20, memoTable, memoCounter), memoCounter.calls);
assert.equal(plainCounter.calls, 21891);
assert.equal(memoCounter.calls, 39); // 2n - 1 calls
assert.equal(memoTable.size, 19); // states 2..20
assert.equal(fibMemo(50, new Map(), { calls: 0 }), 12586269025);

// Example 2: grid paths, two numbers as the state (a string key)

function countGridPaths(rows, cols, walls) {
  const wallKeys = new Set(walls.map((wall) => wall[0] + ',' + wall[1]));
  const memo = new Map();

  // Number of routes from (row, col) to the bottom-right cell, moving right or down.
  function routesFrom(row, col) {
    const key = row + ',' + col;
    if (row >= rows || col >= cols || wallKeys.has(key)) {
      return 0;
    }
    if (row === rows - 1 && col === cols - 1) {
      return 1;
    }
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = routesFrom(row + 1, col) + routesFrom(row, col + 1);
    memo.set(key, answer);
    return answer;
  }

  const total = routesFrom(0, 0);
  return { total, statesStored: memo.size };
}

printSection('Example 2: grid paths');
console.log(JSON.stringify(countGridPaths(3, 3, [])));
console.log(JSON.stringify(countGridPaths(3, 3, [[1, 1]])));
console.log(JSON.stringify(countGridPaths(18, 18, [])));
assert.deepEqual(countGridPaths(3, 3, []), { total: 6, statesStored: 8 });
assert.equal(countGridPaths(3, 3, [[1, 1]]).total, 2);
assert.equal(countGridPaths(18, 18, []).total, 2333606220);
assert.equal(countGridPaths(1, 1, []).total, 1);

// Example 3: house robber, a take-or-skip choice with a one-number state

function mostLoot(houses) {
  const memo = new Map();

  // Best loot using only houses[index] and later ones.
  function bestFrom(index) {
    if (index >= houses.length) {
      return 0;
    }
    if (memo.has(index)) {
      return memo.get(index);
    }
    const skip = bestFrom(index + 1);
    const take = houses[index] + bestFrom(index + 2); // neighbour is off limits
    const answer = Math.max(skip, take);
    memo.set(index, answer);
    return answer;
  }

  return bestFrom(0);
}

printSection('Example 3: house robber');
console.log(mostLoot([2, 7, 9, 3, 1]), mostLoot([5]), mostLoot([]));
assert.equal(mostLoot([2, 7, 9, 3, 1]), 12);
assert.equal(mostLoot([5]), 5);
assert.equal(mostLoot([]), 0);
assert.equal(mostLoot(new Array(60).fill(1)), 30);

// Example 4: longest common subsequence, two indexes into an array of arrays

function longestCommonSubsequence(first, second) {
  const memo = [];
  for (let row = 0; row <= first.length; row += 1) {
    memo.push(new Array(second.length + 1).fill(-1)); // -1 means "not computed yet"
  }
  let calls = 0;

  // Length of the best match between first.slice(i) and second.slice(j).
  function best(i, j) {
    calls += 1;
    if (i === first.length || j === second.length) {
      return 0;
    }
    if (memo[i][j] !== -1) {
      return memo[i][j];
    }
    let answer;
    if (first[i] === second[j]) {
      answer = 1 + best(i + 1, j + 1);
    } else {
      answer = Math.max(best(i + 1, j), best(i, j + 1));
    }
    memo[i][j] = answer;
    return answer;
  }

  const length = best(0, 0);
  return { length, calls };
}

printSection('Example 4: longest common subsequence');
console.log(JSON.stringify(longestCommonSubsequence('ABCBDAB', 'BDCABA')));
console.log(JSON.stringify(longestCommonSubsequence('abc', 'xyz')));
assert.equal(longestCommonSubsequence('ABCBDAB', 'BDCABA').length, 4);
assert.equal(longestCommonSubsequence('abc', 'xyz').length, 0);
assert.equal(longestCommonSubsequence('', 'abc').length, 0);
assert.equal(longestCommonSubsequence('a'.repeat(200), 'a'.repeat(200)).length, 200);

console.log('');
console.log('All dp-memoization examples passed.');
