'use strict';

// Runnable examples for the Greedy Algorithms lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If the final
// "All greedy examples passed." line prints, those claims are true on the sample data.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: activity selection. Greedy choice = the talk that finishes first.

function chooseTalks(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  const chosen = [];
  let lastEnd = -Infinity;
  for (let index = 0; index < byEnd.length; index += 1) {
    const talk = byEnd[index];
    if (talk[0] >= lastEnd) {
      chosen.push(talk);
      lastEnd = talk[1];
    }
  }
  return chosen;
}

// The "shortest talk first" rule, shown only to prove that it is wrong.
function chooseShortestFirst(talks) {
  const byLength = [...talks].sort((a, b) => a[1] - a[0] - (b[1] - b[0]));
  const chosen = [];
  for (let index = 0; index < byLength.length; index += 1) {
    const talk = byLength[index];
    let overlaps = false;
    for (let other = 0; other < chosen.length; other += 1) {
      if (talk[0] < chosen[other][1] && chosen[other][0] < talk[1]) {
        overlaps = true;
      }
    }
    if (!overlaps) {
      chosen.push(talk);
    }
  }
  return chosen;
}

printSection('Activity selection');
const talks = [[1, 4], [3, 5], [0, 6], [5, 7], [3, 9], [6, 10]];
assert.deepEqual(chooseTalks(talks), [[1, 4], [5, 7]]);
const trap = [[1, 5], [4, 7], [6, 10]]; // the short middle talk blocks both neighbours
assert.equal(chooseTalks(trap).length, 2);
assert.equal(chooseShortestFirst(trap).length, 1);
console.log('earliest finish picks', chooseTalks(talks).length, 'talks');
console.log('on the trap: earliest finish', chooseTalks(trap).length, 'shortest first', chooseShortestFirst(trap).length);

// Example 2: jump game. Keep only the furthest square reachable so far.

function canReachEnd(jumps) {
  let furthest = 0;
  for (let index = 0; index < jumps.length; index += 1) {
    if (index > furthest) {
      return false;
    }
    furthest = Math.max(furthest, index + jumps[index]);
  }
  return true;
}

printSection('Jump game');
assert.equal(canReachEnd([2, 3, 1, 1, 4]), true);
assert.equal(canReachEnd([3, 2, 1, 0, 4]), false);
assert.equal(canReachEnd([0]), true);
console.log(canReachEnd([2, 3, 1, 1, 4]), canReachEnd([3, 2, 1, 0, 4]));

// Example 3: gas station. A failed start rules out every station before the failure.

function circuitStart(gas, cost) {
  let total = 0;
  let tank = 0;
  let start = 0;
  for (let index = 0; index < gas.length; index += 1) {
    const change = gas[index] - cost[index];
    total += change;
    tank += change;
    if (tank < 0) {
      start = index + 1;
      tank = 0;
    }
  }
  return total >= 0 ? start : -1;
}

printSection('Gas station');
assert.equal(circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3);
assert.equal(circuitStart([2, 3, 4], [3, 4, 3]), -1);
console.log(circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), circuitStart([2, 3, 4], [3, 4, 3]));

// Example 4: when greedy fails. Fill a shelf as full as possible.

function greedyFill(items, capacity) {
  const largestFirst = [...items].sort((a, b) => b - a);
  let used = 0;
  for (let index = 0; index < largestFirst.length; index += 1) {
    if (used + largestFirst[index] <= capacity) {
      used += largestFirst[index];
    }
  }
  return used;
}

function bestFill(items, capacity, index = 0) {
  if (index === items.length) {
    return 0;
  }
  let best = bestFill(items, capacity, index + 1); // skip the item
  if (items[index] <= capacity) {
    best = Math.max(best, items[index] + bestFill(items, capacity - items[index], index + 1));
  }
  return best;
}

printSection('When greedy fails');
assert.equal(greedyFill([6, 5, 5], 10), 6);
assert.equal(bestFill([6, 5, 5], 10), 10);
assert.equal(greedyFill([4, 3, 2], 9), bestFill([4, 3, 2], 9)); // greedy can be right on some inputs
console.log('greedy', greedyFill([6, 5, 5], 10), 'best', bestFill([6, 5, 5], 10));

// Extras the lesson mentions: merging cheapest two (Huffman style) and partition labels.

function mergeCost(weights) {
  const pile = [...weights].sort((a, b) => a - b);
  let cost = 0;
  while (pile.length > 1) {
    const merged = pile.shift() + pile.shift();
    cost += merged;
    let spot = 0;
    while (spot < pile.length && pile[spot] < merged) {
      spot += 1;
    }
    pile.splice(spot, 0, merged);
  }
  return cost;
}

function partitionLabels(text) {
  const lastSeen = {};
  for (let index = 0; index < text.length; index += 1) {
    lastSeen[text[index]] = index;
  }
  const sizes = [];
  let pieceStart = 0;
  let pieceEnd = 0;
  for (let index = 0; index < text.length; index += 1) {
    pieceEnd = Math.max(pieceEnd, lastSeen[text[index]]);
    if (index === pieceEnd) {
      sizes.push(index - pieceStart + 1);
      pieceStart = index + 1;
    }
  }
  return sizes;
}

printSection('Merging and partitioning');
assert.equal(mergeCost([5, 1, 1, 5]), 21);
assert.deepEqual(partitionLabels('ababcbacadefegdehijhklij'), [9, 7, 8]);
console.log('merge cost', mergeCost([5, 1, 1, 5]));
console.log('piece sizes', partitionLabels('ababcbacadefegdehijhklij').join(' '));

console.log('');
console.log('All greedy examples passed.');
