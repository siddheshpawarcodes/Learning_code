// Run with: node examples.js
// Recursion, the call stack and base cases: every claim in lesson.md is checked here.
const assert = require('node:assert/strict');

// Example 1: the engine's real stack cannot be read, so this array mirrors it:
// push when a call starts, pop when it returns.
const stack = [];

function showStack(event) {
  const picture = stack.length === 0 ? '(empty)' : stack.join(' > ');
  console.log(event + ' | stack: ' + picture);
}

function factorial(n) {
  const label = 'factorial(' + n + ')';
  stack.push(label);
  showStack('call ' + label);
  let answer = 1; // the base case answer
  if (n > 0) {
    answer = n * factorial(n - 1);
  }
  stack.pop();
  showStack('return ' + answer + ' from ' + label);
  return answer;
}

console.log('--- Example 1: the call stack of factorial(3) ---');
assert.equal(factorial(3), 6);
assert.equal(stack.length, 0); // everything was popped again

// Example 2: a tally lives outside the function. It is reset before every measurement.
const tally = { calls: 0, deepest: 0 };

function fib(n, depth) {
  tally.calls = tally.calls + 1;
  if (depth > tally.deepest) {
    tally.deepest = depth;
  }
  if (n < 2) {
    return n; // two base cases: fib(0) = 0 and fib(1) = 1
  }
  return fib(n - 1, depth + 1) + fib(n - 2, depth + 1);
}

function measureFib(n) {
  tally.calls = 0;
  tally.deepest = 0;
  const value = fib(n, 1);
  return { value: value, calls: tally.calls, deepest: tally.deepest };
}

console.log('--- Example 2: calls and depth of fib ---');
for (const n of [4, 10, 20, 30]) {
  const result = measureFib(n);
  console.log('fib(' + n + ') = ' + result.value + ', calls: ' + result.calls + ', deepest stack: ' + result.deepest);
}
assert.deepEqual(measureFib(4), { value: 3, calls: 9, deepest: 4 });
assert.equal(measureFib(20).calls, 21891);

// Example 3: stack overflow and two ways out.
function sumToLinear(n) {
  if (n === 0) {
    return 0;
  }
  return n + sumToLinear(n - 1);
}

function sumToHalves(low, high) {
  if (low === high) {
    return low;
  }
  const middle = Math.floor((low + high) / 2);
  return sumToHalves(low, middle) + sumToHalves(middle + 1, high);
}

function sumToLoop(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + number;
  }
  return total;
}

console.log('--- Example 3: a deep recursion ---');
try {
  sumToLinear(100000);
  console.log('linear: finished');
} catch (error) {
  console.log('linear: ' + error.name + ': ' + error.message);
}
console.log('halves: ' + sumToHalves(1, 100000));
console.log('loop: ' + sumToLoop(100000));
assert.throws(() => sumToLinear(100000), RangeError);
assert.equal(sumToHalves(1, 100000), 5000050000);
assert.equal(sumToLoop(100000), 5000050000);

// Example 4: an index, an accumulator and the loop twin.
function sumFrom(numbers, index) {
  if (index === numbers.length) {
    return 0;
  }
  return numbers[index] + sumFrom(numbers, index + 1);
}

function sumCarry(numbers, index, total) {
  if (index === numbers.length) {
    return total; // the base case hands back the accumulator
  }
  return sumCarry(numbers, index + 1, total + numbers[index]);
}

function sumLoop(numbers) {
  let index = 0;
  let total = 0;
  while (index !== numbers.length) {
    total = total + numbers[index];
    index = index + 1;
  }
  return total;
}

const scores = [4, 8, 15, 16, 23, 42];
console.log('--- Example 4: three ways to add a list ---');
console.log('sumFrom:  ' + sumFrom(scores, 0));
console.log('sumCarry: ' + sumCarry(scores, 0, 0));
console.log('sumLoop:  ' + sumLoop(scores));
assert.deepEqual([sumFrom(scores, 0), sumCarry(scores, 0, 0), sumLoop(scores)], [108, 108, 108]);

// Example 5: your own stack instead of the call stack.
function fibWithStack(n) {
  const pending = [n]; // the calls that have not started yet
  let total = 0;
  let tallest = 1;
  while (pending.length > 0) {
    const next = pending.pop();
    if (next < 2) {
      total = total + next;
    } else {
      pending.push(next - 2); // pushed first, so it is popped last
      pending.push(next - 1);
      if (pending.length > tallest) {
        tallest = pending.length;
      }
    }
  }
  return { value: total, tallest: tallest };
}

console.log('--- Example 5: fib with an explicit stack ---');
console.log('fibWithStack(10): ' + JSON.stringify(fibWithStack(10)));
assert.deepEqual(fibWithStack(10), { value: 55, tallest: 10 });
assert.equal(fibWithStack(20).value, measureFib(20).value);

console.log('examples.js: all checks passed');
