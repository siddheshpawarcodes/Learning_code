'use strict';

// Runnable examples for the Dynamic Programming: Tabulation lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If the final
// "All tabulation examples passed." line prints, those claims are true on the sample data.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: a 1D table, filled left to right, plus reconstruction

function fewestCoins(coins, amount) {
  const best = new Array(amount + 1).fill(Infinity); // best[t] = fewest coins that make t
  const lastCoin = new Array(amount + 1).fill(0); // the coin that gave best[t]
  best[0] = 0; // base case: zero coins make 0
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total && best[total - coin] + 1 < best[total]) {
        best[total] = best[total - coin] + 1;
        lastCoin[total] = coin;
      }
    }
  }
  if (best[amount] === Infinity) {
    return null;
  }
  const used = [];
  let left = amount;
  while (left > 0) {
    used.push(lastCoin[left]);
    left -= lastCoin[left];
  }
  return { count: best[amount], used };
}

printSection('Fewest coins (1D table)');
assert.deepEqual(fewestCoins([1, 5, 6], 10), { count: 2, used: [5, 5] });
assert.equal(fewestCoins([2], 3), null);
assert.deepEqual(fewestCoins([4, 7], 0), { count: 0, used: [] });
console.log(fewestCoins([1, 5, 6], 11).used.join(' '));

// Example 2: 0/1 knapsack, 2D table and the rolling 1D version

function bestLootTable(weights, values, capacity) {
  const rows = weights.length + 1;
  const table = Array.from({ length: rows }, () => new Array(capacity + 1).fill(0));
  for (let item = 1; item < rows; item += 1) {
    for (let room = 0; room <= capacity; room += 1) {
      table[item][room] = table[item - 1][room]; // skip the item
      if (weights[item - 1] <= room) {
        const take = table[item - 1][room - weights[item - 1]] + values[item - 1];
        table[item][room] = Math.max(table[item][room], take);
      }
    }
  }
  return table[rows - 1][capacity];
}

function bestLootRolling(weights, values, capacity) {
  const best = new Array(capacity + 1).fill(0);
  for (let item = 0; item < weights.length; item += 1) {
    for (let room = capacity; room >= weights[item]; room -= 1) { // backwards: use each item once
      best[room] = Math.max(best[room], best[room - weights[item]] + values[item]);
    }
  }
  return best[capacity];
}

printSection('0/1 knapsack (2D table, then one row)');
assert.equal(bestLootTable([1, 3, 4, 5], [1, 4, 5, 7], 7), 9);
assert.equal(bestLootRolling([1, 3, 4, 5], [1, 4, 5, 7], 7), 9);
assert.equal(bestLootRolling([6], [10], 5), 0);
console.log(bestLootTable([1, 3, 4, 5], [1, 4, 5, 7], 7));

// Example 3: a 2D grid table

function cheapestRoute(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const cost = Array.from({ length: rows }, () => new Array(cols).fill(0));
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (row === 0 && col === 0) {
        cost[row][col] = grid[row][col];
      } else if (row === 0) {
        cost[row][col] = cost[row][col - 1] + grid[row][col];
      } else if (col === 0) {
        cost[row][col] = cost[row - 1][col] + grid[row][col];
      } else {
        cost[row][col] = Math.min(cost[row - 1][col], cost[row][col - 1]) + grid[row][col];
      }
    }
  }
  return cost;
}

printSection('Cheapest route down and right (2D table)');
const toll = [[1, 3, 1], [1, 5, 1], [4, 2, 1]];
assert.deepEqual(cheapestRoute(toll), [[1, 4, 5], [2, 7, 6], [6, 8, 7]]);
assert.equal(cheapestRoute([[5]])[0][0], 5);
cheapestRoute(toll).forEach((row) => console.log(row.join(' ')));

// Example 4: a table filled by substring length

function countPalindromicSubstrings(text) {
  const size = text.length;
  const isPalindrome = Array.from({ length: size }, () => new Array(size).fill(false));
  let count = 0;
  for (let length = 1; length <= size; length += 1) {
    for (let start = 0; start + length <= size; start += 1) {
      const end = start + length - 1;
      const innerOk = length <= 2 || isPalindrome[start + 1][end - 1];
      if (text[start] === text[end] && innerOk) {
        isPalindrome[start][end] = true;
        count += 1;
      }
    }
  }
  return count;
}

printSection('Palindromic substrings (fill order by length)');
assert.equal(countPalindromicSubstrings('abba'), 6);
assert.equal(countPalindromicSubstrings('abc'), 3);
assert.equal(countPalindromicSubstrings(''), 0);
console.log(countPalindromicSubstrings('abba'));

// Bonus: longest rising subsequence, O(n^2) table

function longestRisingLength(numbers) {
  const endingHere = numbers.map(() => 1); // every number alone is a subsequence of length 1
  let best = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index]) {
        endingHere[index] = Math.max(endingHere[index], endingHere[before] + 1);
      }
    }
    best = Math.max(best, endingHere[index]);
  }
  return best;
}

printSection('Longest rising subsequence');
assert.equal(longestRisingLength([10, 9, 2, 5, 3, 7, 101, 18]), 4);
assert.equal(longestRisingLength([]), 0);
console.log(longestRisingLength([10, 9, 2, 5, 3, 7, 101, 18]));

console.log('');
console.log('All tabulation examples passed.');
