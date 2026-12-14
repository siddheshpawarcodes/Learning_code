# Phase 2 Checkpoint: Logic Building

> **Time:** about 90 minutes · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 9 topics of [Phase 2](../02-logic-building/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Where a question has a number as its answer, work it out by hand and show the steps.
2. Do **Part B** in your editor and terminal. For every task, follow the routine from [Phase 0](../00-getting-started/03-debugging-and-problem-solving-habits.md): restate the problem, solve an example by hand, write the steps in plain English, write test cases **before** the code, then code.
3. Only then open the [answer key](#answer-key) and mark yourself.
4. Be honest when marking. This checkpoint tells you whether your planning-and-testing habit is solid, which Phase 3 and everything after it depend on.

## Part A: Knowledge check (15 points, 1 point each)

1. Name four things you should work out about a problem before you write any code.
2. What is pseudocode, and what does a trace table show?
3. What is the difference between a counter and an accumulator? What goes wrong if you start a product accumulator at 0?
4. What is a flag? Give a use for one and a bug that a forgotten reset can cause.
5. How do you get the last digit of 4827 with arithmetic, and how do you remove it?
6. Why does reversing the number 1200 with arithmetic give 21? Why do negative numbers need special care when you take digits apart with `%` and `Math.floor`?
7. How many whole numbers from 1 to 100 are divisible by 3 or by 5? Explain why adding "multiples of 3" and "multiples of 5" is not enough.
8. A right-aligned triangle of stars has `n` rows. In row `i` (counting from 1), how many spaces and how many stars are there?
9. What is the formula for the sum 1 + 2 + ... + n, and what is the sum for n = 100?
10. Write the number 13 in binary, showing how you got it.
11. Why does a primality test only need to try divisors up to the square root of `n`? Is 1 prime?
12. Use Euclid's method to find the GCD of 48 and 18. Then find the LCM of 4 and 6 using the GCD.
13. What two parts must every recursive function have? What happens if the first one is missing?
14. Trace `factorial(3)`, where `factorial(n)` is `n * factorial(n - 1)` and `factorial(1)` is `1`. Show each call.
15. List five edge cases you would test for a function that returns the largest number in an array.

## Part B: Coding tasks (30 points, 5 points each)

For every task, write your test cases (as `assert` lines) **before** you write the function.

### Task 1: Running totals (trace table as data)

Write `traceSum(n)` that returns an array containing the running total after adding each of 1, 2, ..., n in turn. This is the trace table of a sum loop, as data.

```text
traceSum(4)   ->  [1, 3, 6, 10]
traceSum(1)   ->  [1]
traceSum(0)   ->  []
```

### Task 2: Longest run

Write `longestRun(numbers)` that returns the length of the longest run of equal values next to each other in an array. Keep your state in variables (a current run length and a best so far).

```text
longestRun([1, 1, 2, 2, 2, 3])   ->  3
longestRun([5, 5, 5, 5])         ->  4
longestRun([7])                  ->  1
longestRun([])                   ->  0
```

### Task 3: Reverse a number

Write `reverseNumber(n)` that reverses the digits of a whole number using `%` and `Math.floor` (not by converting to text). Keep the sign. Before coding, write at least five test cases, including the odd ones (zero, a trailing zero, a negative, a single digit).

```text
reverseNumber(1200)   ->  21
reverseNumber(-45)    ->  -54
reverseNumber(0)      ->  0
reverseNumber(7)      ->  7
```

### Task 4: Pyramid

Write `pyramid(rows)` that returns an array of text lines forming a centred pyramid of stars. Row `r` has `2r - 1` stars, padded on the left so the pyramid is centred. Do not add spaces on the right.

```text
pyramid(3)  ->  ['  *', ' ***', '*****']
pyramid(1)  ->  ['*']
pyramid(0)  ->  []
```

### Task 5: Prime factors

Write `primeFactors(n)` that returns the prime factors of `n` in ascending order, repeating a factor as many times as it divides `n`. For `n` below 1 or not a whole number, throw a `RangeError`. Stop trial division as soon as the divisor squared is larger than what is left.

```text
primeFactors(84)   ->  [2, 2, 3, 7]
primeFactors(13)   ->  [13]
primeFactors(1)    ->  []
primeFactors(0)    ->  throws RangeError
```

### Task 6: Palindrome by recursion

Write `isPalindrome(text)` that returns `true` if the text reads the same forwards and backwards. Solve it **recursively**: no loops. Think about the base cases first.

```text
isPalindrome('racecar')   ->  true
isPalindrome('abca')      ->  false
isPalindrome('')          ->  true
isPalindrome('a')         ->  true
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies, 1 for being able to explain it and trace it by hand on one example.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Questions 1, 2; Task 1 | [Problem Statements, Pseudocode and Dry Runs](../02-logic-building/01-pseudocode-and-dry-runs/lesson.md) |
| Questions 3, 4; Task 2 | [Counters, Accumulators, Flags and State Variables](../02-logic-building/02-counters-accumulators-flags/lesson.md) |
| Questions 5, 6; Task 3 | [Number and Digit Manipulation](../02-logic-building/03-digit-manipulation/lesson.md) |
| Question 7 | [Counting and Basic Frequency Problems](../02-logic-building/04-counting-problems/lesson.md) |
| Question 8; Task 4 | [Pattern Printing](../02-logic-building/05-pattern-printing/lesson.md) |
| Questions 9, 10 | [Arithmetic Patterns and Basic Mathematical Problem-Solving](../02-logic-building/06-arithmetic-patterns-and-math/lesson.md) |
| Questions 11, 12; Task 5 | [Divisibility, Factors, Primes, GCD and LCM](../02-logic-building/07-primes-factors-gcd-lcm/lesson.md) |
| Questions 13, 14; Task 6 | [Basic Recursion Intuition](../02-logic-building/08-recursion-intuition/lesson.md) |
| Question 15; test cases in Tasks 1-6 | [Test Cases, Edge Cases and Boundary Conditions](../02-logic-building/09-test-cases-and-edge-cases/lesson.md) |

Redo problems 21-40 of those topics without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. Any four of: what exactly the problem asks (in your own words); what is given (inputs); what output is expected; what rules or limits apply; how you would solve a small example by hand; what the steps are.
2. Pseudocode is the solution's steps written in plain English before the code. A trace table has one row per step and one column per variable, showing how the values change as you run the code by hand.
3. A counter counts occurrences (it starts at 0 and goes up by 1). An accumulator builds up a result from every item (a total, a product, a piece of text). Its starting value must be the neutral value for the operation: 0 for a sum, 1 for a product, `''` for text. A product that starts at 0 stays 0 forever.
4. A flag is a true/false variable that remembers whether something has happened (for example "have I seen a negative number yet?"). If you forget to reset it between rounds, a `true` left over from an earlier round makes later rounds give wrong answers.
5. The last digit is `4827 % 10`, which is `7`. Removing it is `Math.floor(4827 / 10)`, which is `482`.
6. Numbers do not keep leading zeros: the digits of 1200 reversed are `0021`, which is the number 21. With negative numbers, `%` and `Math.floor` round the wrong way (`-45 % 10` is `-5` and `Math.floor(-45 / 10)` is `-5`), so work with `Math.abs(n)` and put the sign back at the end.
7. 47. There are 33 multiples of 3, 20 multiples of 5, and 6 multiples of 15 (divisible by both). Adding 33 + 20 = 53 counts the multiples of 15 twice, so subtract them once: 33 + 20 - 6 = 47. A loop with the condition `i % 3 === 0 || i % 5 === 0` gives the same.
8. `n - i` spaces and `i` stars.
9. The sum is `n * (n + 1) / 2`. For n = 100 it is `100 * 101 / 2 = 5050`.
10. 13 = 8 + 4 + 1, so the binary digits for 8, 4, 2, 1 are 1, 1, 0, 1: `1101`. (Dividing by 2 and reading the remainders upwards gives the same.)
11. If `n = a * b` with `a <= b`, then `a` cannot be larger than the square root of `n`, so every composite number has a divisor no bigger than its square root. If none is found up to there, `n` is prime. 1 is not prime: a prime has exactly two divisors.
12. 48 % 18 = 12; 18 % 12 = 6; 12 % 6 = 0, so the GCD is 6. LCM(4, 6) = 4 * 6 / GCD(4, 6) = 24 / 2 = 12.
13. A base case (a smallest input answered directly, with no more calls) and a recursive case (a call to itself on a smaller problem). Without a base case the function calls itself until the stack runs out: `RangeError: Maximum call stack size exceeded`.
14. `factorial(3)` calls `factorial(2)`, which calls `factorial(1)`. `factorial(1)` returns 1 (base case). Then `factorial(2)` returns `2 * 1 = 2`, and `factorial(3)` returns `3 * 2 = 6`.
15. Any five of: an empty array; one element; all elements equal; all negative numbers; the largest value appearing more than once; the largest at the very start; the largest at the very end; very large or very small values.

A check of the numeric answers above (verified by running it):

```js
let count = 0;
for (let i = 1; i <= 100; i += 1) {
  if (i % 3 === 0 || i % 5 === 0) {
    count += 1;
  }
}
console.log(count, -45 % 10, Math.floor(-45 / 10), (100 * 101) / 2, (13).toString(2));
```

```output
47 -5 -5 5050 1101
```

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** A running total is an accumulator; saving it after every step records the trace table:

```js
const assert = require('node:assert/strict');

function traceSum(n) {
  const totals = [];
  let total = 0;
  for (let next = 1; next <= n; next += 1) {
    total += next;
    totals.push(total);
  }
  return totals;
}

assert.deepEqual(traceSum(4), [1, 3, 6, 10]);
assert.deepEqual(traceSum(1), [1]);
assert.deepEqual(traceSum(0), []);
assert.deepEqual(traceSum(5), [1, 3, 6, 10, 15]);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** Two state variables: the length of the current run and the best length seen. A new value either extends the run or restarts it at 1:

```js
const assert = require('node:assert/strict');

function longestRun(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let current = 1;
  let best = 1;
  for (let i = 1; i < numbers.length; i += 1) {
    if (numbers[i] === numbers[i - 1]) {
      current += 1;
    } else {
      current = 1;
    }
    if (current > best) {
      best = current;
    }
  }
  return best;
}

assert.equal(longestRun([1, 1, 2, 2, 2, 3]), 3);
assert.equal(longestRun([5, 5, 5, 5]), 4);
assert.equal(longestRun([7]), 1);
assert.equal(longestRun([]), 0);
assert.equal(longestRun([1, 2, 3]), 1);
assert.equal(longestRun([4, 4, 1, 4, 4]), 2);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Take the last digit with `% 10`, shift the reversed number one place left (`* 10`) and add the digit, then drop the digit with `Math.floor(... / 10)`. Work on the absolute value and restore the sign:

```js
const assert = require('node:assert/strict');

function reverseNumber(n) {
  const sign = n < 0 ? -1 : 1;
  let remaining = Math.abs(n);
  let reversed = 0;
  while (remaining > 0) {
    reversed = reversed * 10 + (remaining % 10);
    remaining = Math.floor(remaining / 10);
  }
  return sign * reversed;
}

assert.equal(reverseNumber(1200), 21);
assert.equal(reverseNumber(-45), -54);
assert.equal(reverseNumber(0), 0);
assert.equal(reverseNumber(7), 7);
assert.equal(reverseNumber(120034), 430021);
assert.equal(reverseNumber(-1000), -1);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** Row `r` has `rows - r` spaces in front and `2 * r - 1` stars:

```js
const assert = require('node:assert/strict');

function pyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row += 1) {
    const spaces = ' '.repeat(rows - row);
    const stars = '*'.repeat(2 * row - 1);
    lines.push(spaces + stars);
  }
  return lines;
}

assert.deepEqual(pyramid(3), ['  *', ' ***', '*****']);
assert.deepEqual(pyramid(1), ['*']);
assert.deepEqual(pyramid(0), []);
assert.deepEqual(pyramid(4), ['   *', '  ***', ' *****', '*******']);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** Divide out each divisor as many times as it fits. Because every smaller factor has been removed by then, each divisor that divides is itself prime. If something larger than 1 is left at the end, it is a prime factor too:

```js
const assert = require('node:assert/strict');

function primeFactors(n) {
  if (!Number.isInteger(n) || n < 1) {
    throw new RangeError(`n must be a whole number of at least 1, got ${n}`);
  }
  const factors = [];
  let remaining = n;
  for (let divisor = 2; divisor * divisor <= remaining; divisor += 1) {
    while (remaining % divisor === 0) {
      factors.push(divisor);
      remaining = remaining / divisor;
    }
  }
  if (remaining > 1) {
    factors.push(remaining);
  }
  return factors;
}

assert.deepEqual(primeFactors(84), [2, 2, 3, 7]);
assert.deepEqual(primeFactors(13), [13]);
assert.deepEqual(primeFactors(1), []);
assert.deepEqual(primeFactors(2), [2]);
assert.deepEqual(primeFactors(64), [2, 2, 2, 2, 2, 2]);
assert.deepEqual(primeFactors(49), [7, 7]);
assert.throws(() => primeFactors(0), RangeError);
assert.throws(() => primeFactors(2.5), RangeError);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** Two base cases: a text of length 0 or 1 is a palindrome; if the first and last characters differ, it is not. Otherwise the answer is the answer for the text with those two characters removed, which is a smaller problem:

```js
const assert = require('node:assert/strict');

function isPalindrome(text) {
  if (text.length <= 1) {
    return true;
  }
  if (text[0] !== text[text.length - 1]) {
    return false;
  }
  return isPalindrome(text.slice(1, -1));
}

assert.equal(isPalindrome('racecar'), true);
assert.equal(isPalindrome('abca'), false);
assert.equal(isPalindrome(''), true);
assert.equal(isPalindrome('a'), true);
assert.equal(isPalindrome('abba'), true);
assert.equal(isPalindrome('ab'), false);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

For each task, award 2 points if all the examples give the right result, 2 if your edge cases (empty input, zero, one item, invalid input) behave like the key's, and 1 if you can trace your code by hand on one example. Add up Parts A and B and compare with the pass mark.

**Next:** [Phase 3: JavaScript for DSA](../03-javascript-for-dsa/README.md)
