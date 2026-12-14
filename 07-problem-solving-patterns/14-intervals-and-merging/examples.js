'use strict';

// Runnable examples for the Intervals and Merging lesson.
// Run with:  node examples.js
// An interval is [start, end]. Every claim in the lesson is checked with an assertion.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: sort by start, then merge overlapping intervals (closed: touching merges)

function mergeIntervals(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]); // copy, do not touch the caller's array
  const merged = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const start = sorted[i][0];
    const end = sorted[i][1];
    const last = merged[merged.length - 1];
    if (last !== undefined && start <= last[1]) {
      last[1] = Math.max(last[1], end); // overlap: stretch the open block, never shrink it
    } else {
      merged.push([start, end]); // gap: begin a new block
    }
  }
  return merged;
}

printSection('Merge overlapping intervals');
const meetings = [[8, 10], [1, 3], [2, 6], [15, 18], [6, 7]];
const blocks = mergeIntervals(meetings);
console.log(JSON.stringify(blocks));
assert.deepEqual(blocks, [[1, 7], [8, 10], [15, 18]]);
assert.deepEqual(meetings[0], [8, 10]); // the input order was not changed

// Gaps are the spaces between merged blocks, clipped to the working day.
function freeGaps(mergedBlocks, dayStart, dayEnd) {
  const gaps = [];
  let cursor = dayStart;
  for (let i = 0; i < mergedBlocks.length; i += 1) {
    if (mergedBlocks[i][0] > cursor) {
      gaps.push([cursor, Math.min(mergedBlocks[i][0], dayEnd)]);
    }
    cursor = Math.max(cursor, mergedBlocks[i][1]);
  }
  if (cursor < dayEnd) {
    gaps.push([cursor, dayEnd]);
  }
  return gaps;
}
assert.deepEqual(freeGaps(blocks, 0, 20), [[0, 1], [7, 8], [10, 15], [18, 20]]);
console.log('free: ' + JSON.stringify(freeGaps(blocks, 0, 20)));

// Insert an interval into a sorted, non-overlapping list

function insertInterval(sortedBlocks, newcomer) {
  const result = [];
  let start = newcomer[0];
  let end = newcomer[1];
  let i = 0;
  while (i < sortedBlocks.length && sortedBlocks[i][1] < start) {
    result.push(sortedBlocks[i]); // entirely before the newcomer
    i += 1;
  }
  while (i < sortedBlocks.length && sortedBlocks[i][0] <= end) {
    start = Math.min(start, sortedBlocks[i][0]); // absorb every overlapping block
    end = Math.max(end, sortedBlocks[i][1]);
    i += 1;
  }
  result.push([start, end]);
  while (i < sortedBlocks.length) {
    result.push(sortedBlocks[i]); // entirely after
    i += 1;
  }
  return result;
}
assert.deepEqual(insertInterval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]]);
assert.deepEqual(insertInterval([[1, 2], [3, 5], [6, 7], [8, 10]], [4, 8]), [[1, 2], [3, 10]]);

// Example 2: intersection of two sorted lists, one pointer per list

function intersectLists(first, second) {
  const common = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    const low = Math.max(first[i][0], second[j][0]);
    const high = Math.min(first[i][1], second[j][1]);
    if (low <= high) {
      common.push([low, high]);
    }
    if (first[i][1] < second[j][1]) {
      i += 1; // the one that ends first can overlap nothing further
    } else {
      j += 1;
    }
  }
  return common;
}

printSection('Intersection of two schedules');
const alice = [[0, 2], [5, 10], [13, 23], [24, 25]];
const bob = [[1, 5], [8, 12], [15, 24], [25, 26]];
const shared = intersectLists(alice, bob);
console.log(JSON.stringify(shared));
assert.deepEqual(shared, [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]);

// Example 3: sweep line over events (+1 at a start, -1 at an end)

function mostAtOnce(intervals) {
  const events = [];
  for (let i = 0; i < intervals.length; i += 1) {
    events.push([intervals[i][0], 1]);
    events.push([intervals[i][1], -1]);
  }
  // Same time: -1 sorts before +1, so a meeting ending at 10 frees the room for one starting at 10.
  events.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let running = 0;
  let peak = 0;
  for (let i = 0; i < events.length; i += 1) {
    running += events[i][1];
    peak = Math.max(peak, running);
  }
  return peak;
}

printSection('Rooms needed (sweep line)');
console.log(mostAtOnce([[0, 30], [5, 10], [15, 20]]));
assert.equal(mostAtOnce([[0, 30], [5, 10], [15, 20]]), 2);
assert.equal(mostAtOnce([[7, 10], [2, 4]]), 1);
assert.equal(mostAtOnce([[1, 5], [5, 9]]), 1); // touching is not overlapping here
assert.equal(mostAtOnce([]), 0);

// Example 4: fewest removals so nothing overlaps (greedy, sort by END)

function fewestRemovals(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[1] - b[1]);
  let lastEnd = -Infinity;
  let removed = 0;
  for (let i = 0; i < sorted.length; i += 1) {
    if (sorted[i][0] >= lastEnd) {
      lastEnd = sorted[i][1]; // keep it: it finishes as early as possible
    } else {
      removed += 1;
    }
  }
  return removed;
}

printSection('Fewest removals');
console.log(fewestRemovals([[1, 2], [2, 3], [3, 4], [1, 3]]));
assert.equal(fewestRemovals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1);
assert.equal(fewestRemovals([[1, 2], [1, 2], [1, 2]]), 2);
assert.equal(fewestRemovals([]), 0);

// The difference array: add +1 at the start day, -1 after the end day, then prefix-sum.
function bookingsPerDay(dayCount, ranges) {
  const diff = new Array(dayCount + 2).fill(0);
  for (let i = 0; i < ranges.length; i += 1) {
    diff[ranges[i][0]] += 1;
    diff[ranges[i][1] + 1] -= 1;
  }
  const perDay = [];
  let running = 0;
  for (let day = 1; day <= dayCount; day += 1) {
    running += diff[day];
    perDay.push(running);
  }
  return perDay;
}
printSection('Difference array');
console.log(bookingsPerDay(6, [[1, 3], [2, 5], [5, 6]]).join(' '));
assert.deepEqual(bookingsPerDay(6, [[1, 3], [2, 5], [5, 6]]), [1, 2, 2, 1, 2, 1]);

console.log('');
console.log('All interval examples passed.');
