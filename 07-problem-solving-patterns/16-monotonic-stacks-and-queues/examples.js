'use strict';

// Runnable examples for the Monotonic Stacks and Queues lesson.
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If this file prints the
// final "All monotonic stack and queue examples passed." line, those claims are true on the sample data.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: next greater element with a stack of indices (daily temperatures)

function daysUntilWarmer(temps) {
  const wait = new Array(temps.length).fill(0); // 0 means "no warmer day ahead"
  const stack = []; // indexes of days still waiting; their temperatures never rise along the stack
  for (let day = 0; day < temps.length; day += 1) {
    while (stack.length > 0 && temps[day] > temps[stack[stack.length - 1]]) {
      const waitingDay = stack.pop(); // today answers this day's question
      wait[waitingDay] = day - waitingDay;
    }
    stack.push(day);
  }
  return wait;
}

printSection('Daily temperatures');
const temps = [30, 32, 31, 28, 29, 35, 33];
console.log(daysUntilWarmer(temps).join(' '));
assert.deepEqual(daysUntilWarmer(temps), [1, 4, 3, 1, 1, 0, 0]);
assert.deepEqual(daysUntilWarmer([]), []);
assert.deepEqual(daysUntilWarmer([5, 5, 5]), [0, 0, 0]); // equal is not warmer

// Circular variant: walk the indexes twice, but only push during the first lap.
function nextBiggerOnRing(values) {
  const size = values.length;
  const answer = new Array(size).fill(-1);
  const stack = [];
  for (let step = 0; step < 2 * size; step += 1) {
    const position = step % size;
    while (stack.length > 0 && values[position] > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[position];
    }
    if (step < size) {
      stack.push(position);
    }
  }
  return answer;
}

assert.deepEqual(nextBiggerOnRing([4, 1, 3]), [-1, 3, 4]);

// Example 2: largest rectangle in a histogram (stack of increasing heights)

function largestRectangle(heights) {
  const stack = []; // indexes of bars whose heights never fall along the stack
  let best = 0;
  for (let index = 0; index <= heights.length; index += 1) {
    const current = index === heights.length ? 0 : heights[index]; // a height-0 sentinel flushes the stack
    while (stack.length > 0 && current < heights[stack[stack.length - 1]]) {
      const height = heights[stack.pop()];
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      best = Math.max(best, height * (index - leftEdge - 1)); // width between the two shorter bars
    }
    stack.push(index);
  }
  return best;
}

printSection('Largest rectangle');
console.log(largestRectangle([2, 1, 5, 6, 2, 3]));
assert.equal(largestRectangle([2, 1, 5, 6, 2, 3]), 10);
assert.equal(largestRectangle([4]), 4);
assert.equal(largestRectangle([3, 3, 3]), 9);
assert.equal(largestRectangle([]), 0);

// Contribution technique: every item is the minimum of (left span) x (right span) stretches.
function sumOfMinimums(values) {
  const stack = []; // strictly increasing values
  let total = 0;
  for (let index = 0; index <= values.length; index += 1) {
    const current = index === values.length ? -Infinity : values[index];
    while (stack.length > 0 && current <= values[stack[stack.length - 1]]) {
      const middle = stack.pop();
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      total += values[middle] * (middle - leftEdge) * (index - middle);
    }
    stack.push(index);
  }
  return total;
}

assert.equal(sumOfMinimums([3, 1, 2, 4]), 17);

// Water trapped, stack form: each pop fills one horizontal layer of a basin.
function trappedWater(heights) {
  const stack = [];
  let total = 0;
  for (let index = 0; index < heights.length; index += 1) {
    while (stack.length > 0 && heights[index] > heights[stack[stack.length - 1]]) {
      const floor = heights[stack.pop()];
      if (stack.length === 0) {
        break; // no left wall, so nothing is held
      }
      const leftWall = stack[stack.length - 1];
      const depth = Math.min(heights[leftWall], heights[index]) - floor;
      total += depth * (index - leftWall - 1);
    }
    stack.push(index);
  }
  return total;
}

assert.equal(trappedWater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6);

// Example 3: sliding window maximum with a deque of indices (head index instead of shift)

function windowMaximums(values, k) {
  const result = [];
  const deque = []; // indexes; their values fall from front to back
  let head = 0; // the front of the deque is deque[head]
  for (let right = 0; right < values.length; right += 1) {
    while (deque.length > head && values[deque[deque.length - 1]] <= values[right]) {
      deque.pop(); // the new item beats these and will outlive them
    }
    deque.push(right);
    if (deque[head] <= right - k) {
      head += 1; // the front index has slid out of the window
    }
    if (right >= k - 1) {
      result.push(values[deque[head]]);
    }
  }
  return result;
}

printSection('Sliding window maximum');
console.log(windowMaximums([5, 4, 2, 1, 3, 0], 3).join(' '));
assert.deepEqual(windowMaximums([5, 4, 2, 1, 3, 0], 3), [5, 4, 3, 3]);
assert.deepEqual(windowMaximums([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]);
assert.deepEqual(windowMaximums([4, 2], 1), [4, 2]);
assert.deepEqual(windowMaximums([9, 8, 7], 3), [9]);

// Example 4: remove k digits to leave the smallest number (greedy stack)

function smallestAfterRemoving(digits, k) {
  const kept = [];
  let removalsLeft = k;
  for (let index = 0; index < digits.length; index += 1) {
    const digit = digits[index];
    while (removalsLeft > 0 && kept.length > 0 && kept[kept.length - 1] > digit) {
      kept.pop(); // a bigger digit sitting in front of a smaller one is worth removing
      removalsLeft -= 1;
    }
    kept.push(digit);
  }
  while (removalsLeft > 0) {
    kept.pop(); // the stack never falls, so the end holds the biggest digits
    removalsLeft -= 1;
  }
  let start = 0;
  while (start < kept.length - 1 && kept[start] === '0') {
    start += 1; // leading zeros do not count
  }
  const result = kept.slice(start).join('');
  return result === '' ? '0' : result;
}

printSection('Remove k digits');
console.log(smallestAfterRemoving('1432219', 3));
assert.equal(smallestAfterRemoving('1432219', 3), '1219');
assert.equal(smallestAfterRemoving('10200', 1), '200');
assert.equal(smallestAfterRemoving('123', 3), '0');

console.log('');
console.log('All monotonic stack and queue examples passed.');
