// Analyzing Loops and Recursion: runnable examples.
// Run with: node examples.js
// Nothing here is timed. Every claim is checked by COUNTING operations.

const assert = require('node:assert/strict');

// ---------- Part 1: loop shapes, counted with a counter ----------

function countNested(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

function countTriangle(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 1) {
      passes += 1;
    }
  }
  return passes;
}

console.log('--- loop shapes ---');
for (const n of [1, 2, 4, 8, 16]) {
  assert.equal(countNested(n), n * n);
  assert.equal(countTriangle(n), (n * (n - 1)) / 2);
  console.log(`n=${n}: nested ${countNested(n)}, triangle ${countTriangle(n)}`);
}
// Doubling n multiplies a quadratic count by about 4.
assert.equal(Math.round(countNested(200) / countNested(100)), 4);

// ---------- Part 2: halving, doubling and two combinations ----------

function countHalving(n) {
  let passes = 0;
  for (let size = n; size > 1; size = Math.floor(size / 2)) {
    passes += 1;
  }
  return passes;
}

function countDoubling(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    passes += 1;
  }
  return passes;
}

function countLogInsideLinear(n) {
  let passes = 0;
  for (let i = 0; i < n; i += 1) {
    passes += countHalving(n); // the inner count does not depend on i, so we multiply
  }
  return passes;
}

function countLinearInsideDoubling(n) {
  let passes = 0;
  for (let size = 1; size < n; size *= 2) {
    for (let k = 0; k < size; k += 1) {
      passes += 1; // the inner count depends on size, so we add 1 + 2 + 4 + ...
    }
  }
  return passes;
}

console.log('--- halving and doubling ---');
assert.equal(countHalving(1000), 9);
assert.equal(countDoubling(1000), 10);
assert.equal(countHalving(1000000), 19);
assert.equal(countHalving(2048) - countHalving(1024), 1); // doubling n adds one pass
assert.equal(countLogInsideLinear(1024), 1024 * 10);
assert.equal(countLinearInsideDoubling(1024), 1023);
console.log('n=1,000,000: halving', countHalving(1000000), 'doubling', countDoubling(1000000));
console.log('n=1024: log inside linear', countLogInsideLinear(1024), 'linear inside doubling', countLinearInsideDoubling(1024));

// ---------- Part 3: recursion, counted with a tracker ----------

function makeTracker() {
  return { calls: 0, depth: 0, peakDepth: 0 };
}

function enter(tracker) {
  tracker.calls += 1;
  tracker.depth += 1;
  if (tracker.depth > tracker.peakDepth) {
    tracker.peakDepth = tracker.depth;
  }
}

function leave(tracker) {
  tracker.depth -= 1;
}

function fibonacci(n, tracker) {
  enter(tracker);
  let result = n;
  if (n >= 2) {
    result = fibonacci(n - 1, tracker) + fibonacci(n - 2, tracker);
  }
  leave(tracker);
  return result;
}

function branchTwice(n, tracker) {
  enter(tracker);
  if (n > 0) {
    branchTwice(n - 1, tracker);
    branchTwice(n - 1, tracker);
  }
  leave(tracker);
}

console.log('--- recursion ---');
const fibTracker = makeTracker();
assert.equal(fibonacci(20, fibTracker), 6765);
assert.equal(fibTracker.calls, 21891); // 2 * fib(21) - 1: exponential time
assert.equal(fibTracker.peakDepth, 20); // but the stack only ever holds one chain
assert.equal(fibTracker.depth, 0); // every enter was matched by a leave
console.log('fibonacci(20): calls', fibTracker.calls, 'peak depth', fibTracker.peakDepth);

const branchTracker = makeTracker();
branchTwice(10, branchTracker);
assert.equal(branchTracker.calls, 2047); // 2^11 - 1 calls
assert.equal(branchTracker.peakDepth, 11);
console.log('branchTwice(10): calls', branchTracker.calls, 'peak depth', branchTracker.peakDepth);

// ---------- Part 4: a tree table for T(n) = 2T(n/2) + n ----------

function recordWork(size, level, workPerLevel) {
  if (level === workPerLevel.length) {
    workPerLevel.push(0);
  }
  workPerLevel[level] += size > 1 ? size : 1;
  if (size > 1) {
    recordWork(size / 2, level + 1, workPerLevel);
    recordWork(size / 2, level + 1, workPerLevel);
  }
}

const workPerLevel = [];
recordWork(16, 0, workPerLevel);
assert.deepEqual(workPerLevel, [16, 16, 16, 16, 16]);
console.log('--- tree table ---');
console.log('work per level for n = 16:', workPerLevel.join(' '));
console.log('Math.log(1000) / Math.log(10) =', Math.log(1000) / Math.log(10));
