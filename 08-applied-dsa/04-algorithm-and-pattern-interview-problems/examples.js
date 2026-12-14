// Runnable examples for "Mixed Algorithm and Pattern Interview Problems".
// Run with: node examples.js
const assert = require('node:assert/strict');

// Example 1: the same question, a greedy rule and a DP table.
function greedyCoins(coins, amount) {
  let count = 0;
  let left = amount;
  for (let i = coins.length - 1; i >= 0; i -= 1) {
    while (coins[i] <= left) {
      left -= coins[i];
      count += 1;
    }
  }
  return left === 0 ? count : -1;
}

function tableCoins(coins, amount) {
  const best = new Array(amount + 1).fill(Infinity);
  best[0] = 0;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total && best[total - coin] + 1 < best[total]) {
        best[total] = best[total - coin] + 1;
      }
    }
  }
  return best[amount] === Infinity ? -1 : best[amount];
}

console.log('Example 1: coins [1, 3, 4], amount 6');
console.log('greedy:', greedyCoins([1, 3, 4], 6), 'table:', tableCoins([1, 3, 4], 6));
console.log('coins [1, 5, 10], amount 28');
console.log('greedy:', greedyCoins([1, 5, 10], 28), 'table:', tableCoins([1, 5, 10], 28));
assert.equal(greedyCoins([1, 3, 4], 6), 3);
assert.equal(tableCoins([1, 3, 4], 6), 2);
assert.equal(greedyCoins([1, 5, 10], 28), tableCoins([1, 5, 10], 28));

// Example 2: fewest steps through a maze is a breadth-first search.
function fewestSteps(maze) {
  const rows = maze.length;
  const cols = maze[0].length;
  const steps = maze.map((row) => row.split('').map(() => -1));
  const queue = [[0, 0]];
  steps[0][0] = 0;
  let head = 0;
  const moves = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  while (head < queue.length) {
    const [r, c] = queue[head];
    head += 1;
    for (const [dr, dc] of moves) {
      const nr = r + dr;
      const nc = c + dc;
      if (nr >= 0 && nr < rows && nc >= 0 && nc < cols &&
          maze[nr][nc] === '.' && steps[nr][nc] === -1) {
        steps[nr][nc] = steps[r][c] + 1;
        queue.push([nr, nc]);
      }
    }
  }
  return steps[rows - 1][cols - 1];
}

console.log('Example 2: maze steps =', fewestSteps(['..#', '#..', '##.']));
assert.equal(fewestSteps(['..#', '#..', '##.']), 4);
assert.equal(fewestSteps(['.#', '#.']), -1);

// Example 3: binary search on the answer, with a greedy check.
function canSplit(weights, groups, limit) {
  let used = 1;
  let load = 0;
  for (const weight of weights) {
    if (weight > limit) {
      return false;
    }
    if (load + weight > limit) {
      used += 1;
      load = 0;
    }
    load += weight;
  }
  return used <= groups;
}

function smallestLargestLoad(weights, groups) {
  let low = Math.max(...weights);
  let high = weights.reduce((sum, w) => sum + w, 0);
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (canSplit(weights, groups, mid)) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

console.log('Example 3: best split =', smallestLargestLoad([7, 2, 5, 10, 8], 2));
assert.equal(smallestLargestLoad([7, 2, 5, 10, 8], 2), 18);
assert.equal(smallestLargestLoad([4, 4, 4], 3), 4);

// Example 4: backtracking with a prune.
function combosToTarget(sortedItems, target) {
  const found = [];
  const chosen = [];
  function explore(start, remaining) {
    if (remaining === 0) {
      found.push([...chosen]);
      return;
    }
    for (let i = start; i < sortedItems.length; i += 1) {
      if (sortedItems[i] > remaining) {
        break; // sorted, so every later item is too big as well
      }
      chosen.push(sortedItems[i]);
      explore(i + 1, remaining - sortedItems[i]);
      chosen.pop();
    }
  }
  explore(0, target);
  return found;
}

const combos = combosToTarget([1, 2, 3, 4, 5], 6);
console.log('Example 4:', combos.map((combo) => combo.join('+')).join(' | '));
assert.deepEqual(combos, [[1, 2, 3], [1, 5], [2, 4]]);
assert.deepEqual(combosToTarget([5, 6], 3), []);
console.log('All examples passed');
