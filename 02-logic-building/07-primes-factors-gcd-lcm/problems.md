# Divisibility, Factors, Primes, GCD and LCM: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 2**
> **Prerequisites:** [Arithmetic Patterns and Basic Mathematical Problem-Solving](../06-arithmetic-patterns-and-math/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Test divisibility with `%`, and use the digit-sum rule for 3 and the last-two-digits rule for 4.
- List factors and factor pairs, and stop the search at the square root.
- Test primes by trial division, list the primes in a range, and avoid the `<` versus `<=` boundary bug.
- Break a number into primes by dividing out each factor and keeping the leftover.
- Compute the GCD by counting down and with Euclid's algorithm, and the LCM from the GCD.
- Recognise coprime numbers, and perfect, abundant and deficient numbers.
- Build the Sieve of Eratosthenes with an array of booleans, and reuse its crossing-out pattern.
- Count steps to compare methods: every number versus the square root, counting down versus Euclid, trial division versus the sieve.
- Apply these tools to fractions, repeating schedules, tiling, factorials and cycles.

## The concept in brief

`n % d === 0` means `d` divides `n` evenly. Factors come in pairs `(d, n / d)`, and one member of each pair is at most `sqrt(n)`, so every search can stop when `d * d > n`. A prime has exactly two factors (1 and itself); trial division finds out in about `sqrt(n)` steps. Prime factorization divides out each small factor completely and keeps any leftover above 1. Euclid's algorithm replaces `(a, b)` by `(b, a % b)` until `b` is 0, and the LCM is `a / gcd(a, b) * b`. The Sieve of Eratosthenes finds every prime up to a limit by crossing out multiples in an array of booleans. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
n % d === 0                         d divides n evenly (never use /, never d = 0)
for (d = 1; d * d <= n; d++)        visit only the small side of each factor pair
while (rest % d === 0) { rest = rest / d; }     divide a factor out completely
if (rest > 1) { ... }               the leftover is one last prime

while (b !== 0) {                   Euclid's algorithm
  const rest = a % b;               save the remainder FIRST
  a = b;
  b = rest;
}                                   the answer is a
lcm = a / gcd(a, b) * b             divide first, then multiply

isPrime[multiple] = false           sieve: cross out from p * p, in steps of p
```

Primes start at 2 (`0`, `1` and negatives are not prime). Whole numbers are exact only up to `Number.MAX_SAFE_INTEGER` (9007199254740991), so keep products small. Complexity statements use the **value** `n` of the number being tested unless the problem says otherwise.

**The practice template.** Every problem gives a function to fill in. Check your work with `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example. Arrays and objects are compared with `assert.deepEqual`.

**Step counts.** Several problems ask you to count how many checks or writes a method makes. A counter is just an accumulator: `steps = steps + 1;` placed where the work happens. The numbers show you why one method is faster than another.

## Worked examples

### Worked Example 1: Sum of the Distinct Prime Factors

**Restate the task.** Write `sumOfDistinctPrimeFactors(n)`: add up each different prime that divides `n` once, ignoring repeats. For `360 = 2 x 2 x 2 x 3 x 3 x 5`, the distinct primes are 2, 3 and 5, so the answer is 10.

**Inputs and output.** Input: `n`, a whole number with `1 <= n <= 1000000000000`. Output: the sum (0 for `n = 1`, which has no prime factors).

**Solve it by hand first.** Divide out 2 completely (360 becomes 45) and write down 2 once. Divide out 3 completely (45 becomes 5) and write down 3 once. Nothing smaller than 5 is left to try, and the leftover 5 is itself prime, so write it down. Total: 2 + 3 + 5 = 10.

**Plan in pseudocode.**

```text
total = 0
remaining = n
for d = 2 while d * d <= remaining:
    if d divides remaining:
        total = total + d
        while d divides remaining: remaining = remaining / d
if remaining > 1: total = total + remaining
return total
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sumOfDistinctPrimeFactors(n) {
  let total = 0;
  let remaining = n;
  for (let d = 2; d * d <= remaining; d++) {
    if (remaining % d === 0) {
      total = total + d;
      while (remaining % d === 0) {
        remaining = remaining / d;
      }
    }
  }
  if (remaining > 1) {
    total = total + remaining;
  }
  return total;
}

assert.equal(sumOfDistinctPrimeFactors(360), 10);
assert.equal(sumOfDistinctPrimeFactors(97), 97);
assert.equal(sumOfDistinctPrimeFactors(1), 0);
console.log('sumOfDistinctPrimeFactors(360) is', sumOfDistinctPrimeFactors(360));
```

```output
sumOfDistinctPrimeFactors(360) is 10
```

**Trace of `sumOfDistinctPrimeFactors(360)`.**

| Step | `d` | `d * d <= remaining`? | `remaining % d` | Action | `remaining` after | `total` after |
|---|---|---|---|---|---|---|
| 1 | 2 | 4 <= 360, yes | 0 | add 2, divide out every 2 | 45 | 2 |
| 2 | 3 | 9 <= 45, yes | 0 | add 3, divide out every 3 | 5 | 5 |
| 3 | 4 | 16 <= 5, no | | loop ends | 5 | 5 |
| 4 | | `remaining > 1` | | add the leftover 5 | 5 | 10 |

**Why this shape?** The inner `while` makes sure each prime is added only once, however often it divides. The final `if` catches the one prime that the loop could not reach (Mistake 3 in the lesson). For 97 the loop does nothing and 97 itself is the answer.

### Worked Example 2: GCD and LCM Together

**Restate the task.** Write `gcdAndLcm(a, b)` that returns the two values in an array `[gcd, lcm]`. For `12` and `18` the answer is `[6, 36]`.

**Inputs and output.** Input: `a` and `b`, whole numbers with `1 <= a, b <= 1000000`. Output: an array of two numbers.

**Solve it by hand first.** Euclid on `(12, 18)`: `12 % 18` is 12, so the pair becomes `(18, 12)`; `18 % 12 = 6` gives `(12, 6)`; `12 % 6 = 0` gives `(6, 0)`. The GCD is 6. The LCM is `12 / 6 * 18 = 36`.

**Plan in pseudocode.**

```text
x = a, y = b
while y is not 0: rest = x % y; x = y; y = rest
gcd = x
lcm = a / gcd * b
return [gcd, lcm]
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function gcdAndLcm(a, b) {
  let x = a;
  let y = b;
  while (y !== 0) {
    const rest = x % y;
    x = y;
    y = rest;
  }
  const lcm = (a / x) * b;
  return [x, lcm];
}

assert.deepEqual(gcdAndLcm(12, 18), [6, 36]);
assert.deepEqual(gcdAndLcm(7, 13), [1, 91]);
assert.deepEqual(gcdAndLcm(9, 9), [9, 9]);
console.log('gcdAndLcm(12, 18) is', gcdAndLcm(12, 18));
```

```output
gcdAndLcm(12, 18) is [ 6, 36 ]
```

**Trace of `gcdAndLcm(12, 18)`.**

| Check | `x` | `y` | `y !== 0`? | `rest` | pair after |
|---|---|---|---|---|---|
| 1 | 12 | 18 | yes | 12 | (18, 12) |
| 2 | 18 | 12 | yes | 6 | (12, 6) |
| 3 | 12 | 6 | yes | 0 | (6, 0) |
| 4 | 6 | 0 | no | | stop, `x` is 6 |

**Testing habit to copy.** The loop works on copies `x` and `y`, so the originals `a` and `b` are still available for the LCM formula afterwards. Test one pair of coprime numbers (`7` and `13`, where the LCM is the product) and one pair of equal numbers.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse earlier ones (the GCD from Problem 17, the prime test from Problem 13, the sieve from Problem 33).
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand** (a trace table for loops) before you touch the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line for each example. Also test a boundary: 0, 1, 2, a prime, a perfect square.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution and follow its trace table.
4. **Broken code is shown in `text` blocks.** Problem 14 prints a faulty prime test inside its description. Read it, and do not paste it into your file; its starter code is safe to run.
5. **Arrays and objects.** Many problems return an array (04, 12, 14, 15, 21, 22, 27, 33, 37, 39, 42, 43, 45, 50), take one (23, 43), or return an object (30, 32, 35). Others build one inside the solution (34, 38, 49). Look at the Input and Output lines before you start.
6. **Counting steps.** Problems 19, 31, 32 and 34 return a count of operations. Compare your counts with the lesson's tables.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Divisible or Not | Beginner | `n % d === 0` as a yes or no answer |
| 2 | The Digit-Sum Rule for Three | Beginner | a digit loop feeding a divisibility test |
| 3 | The Last-Two-Digits Rule for Four | Beginner | why a rule works: `% 100` |
| 4 | List the Factors | Beginner | a loop with a divisibility test and an array |
| 5 | Sum of the Proper Divisors | Beginner | an accumulator over factors |
| 6 | Prime the Slow Way | Beginner | trial division with a flag or early return |
| 7 | Smallest Factor Above One | Beginner | first match and early return |
| 8 | GCD by Counting Down | Beginner | largest common divisor by brute force |
| 9 | LCM by Counting Up | Beginner | smallest common multiple by brute force |
| 10 | Round Up to a Multiple | Beginner | remainder arithmetic in a real situation |
| 11 | Coprime by Scanning | Beginner | "no shared factor above 1" |
| 12 | Factor Pairs | Beginner | the square-root loop and the partner `n / d` |
| 13 | Prime Test to the Square Root | Beginner | `d * d <= n` and the small cases |
| 14 | Spot the Boundary Bug | Beginner | comparing a broken and a correct test |
| 15 | Primes in a Range | Beginner | reusing a helper over a range |
| 16 | Next Prime | Beginner | search upward with a helper |
| 17 | Euclid's Algorithm | Beginner | the remainder loop |
| 18 | LCM from the GCD | Beginner | `a / gcd * b` |
| 19 | Count the Euclid Steps | Beginner | counting loop trips, predicting first |
| 20 | How Many Times Does It Divide | Beginner | the inner divide-out loop |
| 21 | Prime Factor List | Basic | full factorization with the leftover |
| 22 | Reduce a Fraction | Basic | dividing by the GCD |
| 23 | GCD of a List | Basic | folding a function over an array |
| 24 | Smallest Number Divisible by 1 to n | Basic | folding the LCM |
| 25 | Perfect, Abundant or Deficient | Basic | divisor sums with factor pairs |
| 26 | GCD with Zero and Negatives | Basic | edge cases of Euclid's rule |
| 27 | Add Two Fractions | Basic | common denominators with the LCM |
| 28 | Ugly Number Check | Basic | dividing out a fixed set of primes |
| 29 | Lights That Flash Together | Basic | LCM as a repeating schedule |
| 30 | Biggest Square Tiles | Basic | GCD as a tiling answer, returning an object |
| 31 | Total Trial-Division Checks | Intermediate | counting operations over a whole range |
| 32 | Odd Divisors Only | Intermediate | halving the work of the prime test |
| 33 | Sieve Flags | Intermediate | the sieve with an array of booleans |
| 34 | Count the Crossings-Out | Intermediate | counting the sieve's writes |
| 35 | Factorization as an Object | Intermediate | prime to exponent in an object |
| 36 | Divisor Count from the Exponents | Intermediate | product of exponent plus one |
| 37 | Goldbach Pair | Intermediate | combining a prime test with a search |
| 38 | GCD from Prime Factors | Intermediate | comparing two GCD methods |
| 39 | The Locker Puzzle | Intermediate | toggling flags; factor-pair parity |
| 40 | Count the Coprimes | Intermediate | GCD inside a counting loop |
| 41 | Trailing Zeros of a Factorial | Medium | counting prime factors without the product |
| 42 | Smallest Prime Factor Table | Medium | a sieve that stores a value |
| 43 | Factorize with the Table | Medium | fast factorization from a table |
| 44 | Multiples of Either | Medium | counting with the LCM, not a loop |
| 45 | Amicable Pairs | Medium | sieve-style divisor sums |
| 46 | Totient by Factorization | Medium | counting coprimes with the factors |
| 47 | First Triangular Number with Many Divisors | Medium | a fast divisor count in a search |
| 48 | Perfect Power Test | Medium | GCD of the exponents |
| 49 | Seats Around the Table | Medium | simulation versus the GCD formula |
| 50 | Perfect Numbers from Mersenne Primes | Medium | generating perfect numbers with a prime test |

## Problems

### Problem 01: Divisible or Not

- **Difficulty:** Beginner
- **Concepts:** `%`, `=== 0`, a boolean result
- **Problem description:** Write `isDivisibleBy` so that it returns `true` when `d` divides `n` evenly and `false` otherwise. Think of packing: can `n` items fill boxes of size `d` with nothing left over? The remainder operator `%` tells you exactly what is left over, so the whole function is one comparison. This is the building block of every other problem in this file.
- **Input:** `n`, a whole number of items; `d`, the box size.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= n <= 1000000000`, `1 <= d <= 1000000000` (the divisor is never 0).
- **Example:**

  ```text
  Input:  isDivisibleBy(24, 6)
  Output: true
  Input:  isDivisibleBy(25, 6)
  Output: false
  Input:  isDivisibleBy(0, 7)
  Output: true
  ```

- **Explanation:** 24 items fill four boxes of 6 exactly, so nothing is left over. 25 items leave 1 over. Zero items leave nothing over, so 0 counts as divisible by every `d`.
- **Hints:**
  - **Hint 1:** Which operator gives what is left over after a division?
  - **Hint 2:** For an exact fit, what must the leftover be?
  - **Hint 3:** Compare `n % d` with `0` using `===`, and return the result of the comparison.
- **Starter code:**

  ```js
  function isDivisibleBy(n, d) {
    // TODO: return true when d divides n evenly, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: The Digit-Sum Rule for Three

- **Difficulty:** Beginner
- **Concepts:** digit loop, divisibility rule for 3
- **Problem description:** A whole number is divisible by 3 exactly when the sum of its digits is divisible by 3. Write `divisibleByThreeRule` so that it peels the digits of `n` (read with `% 10`, drop with `Math.floor(n / 10)`), adds them up, and then tests only the **sum** with `% 3`. Do not test `n % 3` itself: the point is to see the rule work.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is divisible by 3, otherwise `false`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  divisibleByThreeRule(4707)
  Output: true
  Input:  divisibleByThreeRule(4705)
  Output: false
  Input:  divisibleByThreeRule(0)
  Output: true
  ```

- **Explanation:** The digits of 4707 add up to `4 + 7 + 0 + 7 = 18`, and 18 is divisible by 3. The digits of 4705 add up to 16, which leaves remainder 1. For 0 the loop never runs, the sum stays 0, and 0 is divisible by 3.
- **Hints:**
  - **Hint 1:** Which loop from the digit-manipulation topic gives you the digits of `n` one at a time?
  - **Hint 2:** Keep the digit total in an accumulator that starts at 0, and work on a copy of `n`.
  - **Hint 3:** Peel and add every digit. After the loop, return whether the total is divisible by 3.
- **Starter code:**

  ```js
  function divisibleByThreeRule(n) {
    // TODO: add up the digits of n, then test that sum for divisibility by 3
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: The Last-Two-Digits Rule for Four

- **Difficulty:** Beginner
- **Concepts:** `% 100`, why a divisibility rule works
- **Problem description:** Because 100 is divisible by 4, everything above the last two digits of a number is already a whole number of fours. So only the number made by the **last two digits** matters. Write `divisibleByFourRule` so that it takes `n % 100` (the last two digits as a number) and tests that for divisibility by 4.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is divisible by 4, otherwise `false`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  divisibleByFourRule(7316)
  Output: true
  Input:  divisibleByFourRule(7314)
  Output: false
  Input:  divisibleByFourRule(8)
  Output: true
  ```

- **Explanation:** The last two digits of 7316 are 16, and 16 is divisible by 4. The last two digits of 7314 are 14, which leaves remainder 2. For 8 there is only one digit, and `8 % 100` is 8, which is divisible by 4.
- **Hints:**
  - **Hint 1:** Which divisor leaves exactly the last two digits as the remainder?
  - **Hint 2:** Store `n % 100` in a variable, then test that variable.
  - **Hint 3:** Return whether `(n % 100) % 4` equals 0.
- **Starter code:**

  ```js
  function divisibleByFourRule(n) {
    // TODO: use the last two digits of n to decide divisibility by 4
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: List the Factors

- **Difficulty:** Beginner
- **Concepts:** loop with a divisibility test, building an array
- **Problem description:** Write `listFactors` so that it returns every factor of `n` in an array, smallest first. A factor is a number that divides `n` evenly; 1 and `n` itself always count. Try every candidate from 1 up to `n` and keep the ones that pass the test from Problem 01.
- **Input:** `n`, a positive whole number.
- **Output:** an array of the factors of `n`, in increasing order.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  listFactors(30)
  Output: [1, 2, 3, 5, 6, 10, 15, 30]
  Input:  listFactors(13)
  Output: [1, 13]
  Input:  listFactors(1)
  Output: [1]
  ```

- **Explanation:** 30 divides evenly by 1, 2, 3, 5, 6, 10, 15 and 30, and by nothing else. 13 has only the two factors every number has. The number 1 has just one factor, itself.
- **Hints:**
  - **Hint 1:** Which numbers could possibly be factors of `n`? Where does the list of candidates start and end?
  - **Hint 2:** Start with an empty array and use `push` for each candidate that divides `n`.
  - **Hint 3:** Loop `d` from 1 to `n` (including `n`). When `n % d === 0`, push `d`. Return the array.
- **Starter code:**

  ```js
  function listFactors(n) {
    // TODO: return an array with every factor of n, smallest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Sum of the Proper Divisors

- **Difficulty:** Beginner
- **Concepts:** accumulator, proper divisors
- **Problem description:** The **proper divisors** of `n` are all its factors except `n` itself. Write `sumOfProperDivisors` so that it returns their total. For 12 the proper divisors are 1, 2, 3, 4 and 6. This sum is the key quantity for perfect and abundant numbers later in the topic.
- **Input:** `n`, a positive whole number.
- **Output:** the sum of the proper divisors of `n`.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sumOfProperDivisors(12)
  Output: 16
  Input:  sumOfProperDivisors(13)
  Output: 1
  Input:  sumOfProperDivisors(1)
  Output: 0
  ```

- **Explanation:** `1 + 2 + 3 + 4 + 6 = 16`. A prime such as 13 has only the proper divisor 1. The number 1 has no proper divisors at all (its only factor is itself), so the sum is 0.
- **Hints:**
  - **Hint 1:** How is this different from listing the factors? Which candidate must you leave out?
  - **Hint 2:** Use a total that starts at 0, and let the loop stop one short of `n`.
  - **Hint 3:** Loop `d` from 1 while `d < n`; whenever `n % d === 0`, add `d` to the total.
- **Starter code:**

  ```js
  function sumOfProperDivisors(n) {
    // TODO: add up every factor of n except n itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Prime the Slow Way

- **Difficulty:** Beginner
- **Concepts:** trial division, early `return`, small cases
- **Problem description:** Write `isPrimeSlow` so that it returns `true` when `n` is prime. A prime is greater than 1 and has no factor other than 1 and itself. Use the plain method: try every `d` from 2 up to `n - 1`, and the moment one divides `n`, you know the answer. This is the "slow way" that Problem 13 will speed up.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is prime, otherwise `false`.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  isPrimeSlow(13)
  Output: true
  Input:  isPrimeSlow(15)
  Output: false
  Input:  isPrimeSlow(1)
  Output: false
  Input:  isPrimeSlow(2)
  Output: true
  ```

- **Explanation:** Nothing from 2 to 12 divides 13. 3 divides 15, so 15 is composite. The number 1 is not prime (it has only one factor), and 2 is prime: the loop from 2 to 1 has no candidates.
- **Hints:**
  - **Hint 1:** Which values of `n` can you answer before any loop? (Think of 0 and 1.)
  - **Hint 2:** One divisor is enough to prove a number is not prime. What should the function do as soon as it finds one?
  - **Hint 3:** If `n < 2` return `false`. Loop `d` from 2 while `d < n`; return `false` if `n % d === 0`. After the loop, return `true`.
- **Starter code:**

  ```js
  function isPrimeSlow(n) {
    // TODO: return true when n is prime, trying every d from 2 up to n - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Smallest Factor Above One

- **Difficulty:** Beginner
- **Concepts:** first match, early `return`
- **Problem description:** Write `smallestFactorAbove1` so that it returns the smallest factor of `n` that is greater than 1. For 15 that is 3. For a prime such as 13 the only factor above 1 is 13 itself. The answer is always a prime (a smaller divisor would have been found first), and this idea is the engine of prime factorization.
- **Input:** `n`, a whole number.
- **Output:** the smallest factor of `n` that is at least 2.
- **Constraints:** `2 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  smallestFactorAbove1(15)
  Output: 3
  Input:  smallestFactorAbove1(49)
  Output: 7
  Input:  smallestFactorAbove1(13)
  Output: 13
  ```

- **Explanation:** For 15, 2 does not divide it but 3 does. For 49, nothing from 2 to 6 divides it and 7 does. For the prime 13 no smaller candidate works, so the answer is 13 itself.
- **Hints:**
  - **Hint 1:** In which order should you try the candidates, and when can you stop?
  - **Hint 2:** Return from inside the loop as soon as a candidate divides `n`.
  - **Hint 3:** Loop `d` from 2 while `d < n`, returning `d` when `n % d === 0`. If the loop ends, `n` is prime, so return `n`.
- **Starter code:**

  ```js
  function smallestFactorAbove1(n) {
    // TODO: return the smallest factor of n that is at least 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: GCD by Counting Down

- **Difficulty:** Beginner
- **Concepts:** common divisor, brute force
- **Problem description:** The **greatest common divisor** of two numbers is the largest number that divides both. Write `gcdByCountdown` using the plain method: start at the smaller of the two numbers and count down; the first `d` that divides both is the answer. (Euclid's much faster method is Problem 17.)
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** the greatest common divisor of `a` and `b`.
- **Constraints:** `1 <= a, b <= 100000`.
- **Example:**

  ```text
  Input:  gcdByCountdown(12, 18)
  Output: 6
  Input:  gcdByCountdown(7, 13)
  Output: 1
  Input:  gcdByCountdown(20, 20)
  Output: 20
  ```

- **Explanation:** Counting down from 12: 12, 11, 10, 9, 8 and 7 each fail to divide both numbers, and 6 divides both 12 and 18. The numbers 7 and 13 share only the factor 1. When both numbers are equal, the number itself divides both.
- **Hints:**
  - **Hint 1:** The GCD can never be bigger than the smaller number. Why?
  - **Hint 2:** Use `Math.min` for the starting point, and test both `a % d` and `b % d`.
  - **Hint 3:** Loop `d` downwards from the smaller number while `d > 1`; return `d` when both remainders are 0. After the loop return 1.
- **Starter code:**

  ```js
  function gcdByCountdown(a, b) {
    // TODO: count down from the smaller number and return the first common divisor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: LCM by Counting Up

- **Difficulty:** Beginner
- **Concepts:** common multiple, brute force
- **Problem description:** The **least common multiple** of two numbers is the smallest positive number that both divide. Write `lcmByCountUp` using the plain method: list the multiples of the **larger** number (the larger, twice the larger, three times the larger, ...) and stop at the first one that the smaller number divides. (The formula from the GCD is Problem 18.)
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** the least common multiple of `a` and `b`.
- **Constraints:** `1 <= a, b <= 1000`.
- **Example:**

  ```text
  Input:  lcmByCountUp(4, 6)
  Output: 12
  Input:  lcmByCountUp(5, 7)
  Output: 35
  Input:  lcmByCountUp(6, 6)
  Output: 6
  ```

- **Explanation:** The multiples of 6 are 6, 12, ... and 4 divides 12 but not 6, so the answer is 12. The numbers 5 and 7 share no factor, so their first common multiple is `5 x 7 = 35`. For equal numbers the first multiple already works.
- **Hints:**
  - **Hint 1:** Why start from the larger number rather than the smaller one?
  - **Hint 2:** Keep a variable `multiple`. In each trip, test whether the smaller number divides it, and if not, add the larger number.
  - **Hint 3:** `multiple = larger`; while `multiple % smaller !== 0`, add `larger` to `multiple`. Return `multiple`.
- **Starter code:**

  ```js
  function lcmByCountUp(a, b) {
    // TODO: step through the multiples of the larger number until the smaller one divides it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Round Up to a Multiple

- **Difficulty:** Beginner
- **Concepts:** remainder arithmetic, a real-life use of `%`
- **Problem description:** A shop sells eggs only in full cartons of `d`. A customer wants `n` eggs. Write `roundUpToMultiple` so that it returns the smallest number of eggs that is at least `n` and fills whole cartons, that is, the smallest multiple of `d` that is greater than or equal to `n`. The remainder tells you how many eggs would be left loose, and the shortfall is `d` minus that.
- **Input:** `n`, the eggs wanted; `d`, the carton size.
- **Output:** the smallest multiple of `d` that is at least `n`.
- **Constraints:** `0 <= n <= 1000000000`, `1 <= d <= 1000000`.
- **Example:**

  ```text
  Input:  roundUpToMultiple(25, 6)
  Output: 30
  Input:  roundUpToMultiple(24, 6)
  Output: 24
  Input:  roundUpToMultiple(0, 5)
  Output: 0
  ```

- **Explanation:** 25 eggs leave 1 loose in the fourth carton, so 5 full cartons are needed: 30 eggs. 24 already fills four cartons exactly. Zero eggs need no cartons.
- **Hints:**
  - **Hint 1:** What does `n % d` tell you? What if it is 0?
  - **Hint 2:** When the leftover is not 0, how many more items complete the last box?
  - **Hint 3:** Let `leftover = n % d`. If it is 0 return `n`; otherwise return `n + (d - leftover)`.
- **Starter code:**

  ```js
  function roundUpToMultiple(n, d) {
    // TODO: return the smallest multiple of d that is at least n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Coprime by Scanning

- **Difficulty:** Beginner
- **Concepts:** coprime numbers, "no shared factor above 1"
- **Problem description:** Two numbers are **coprime** when the only factor they share is 1. Neither has to be prime: 8 and 15 are coprime. Write `areCoprimeSlow` so that it scans every `d` from 2 up to the smaller number and returns `false` the moment some `d` divides both. If no `d` does, they are coprime.
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** `true` if `a` and `b` are coprime, otherwise `false`.
- **Constraints:** `1 <= a, b <= 100000`.
- **Example:**

  ```text
  Input:  areCoprimeSlow(8, 15)
  Output: true
  Input:  areCoprimeSlow(12, 18)
  Output: false
  Input:  areCoprimeSlow(1, 9)
  Output: true
  Input:  areCoprimeSlow(7, 7)
  Output: false
  ```

- **Explanation:** The factors of 8 are 1, 2, 4, 8 and those of 15 are 1, 3, 5, 15, so only 1 is shared. 12 and 18 share 2, 3 and 6. The number 1 has no factor above 1, so it is coprime with everything. A number above 1 shares itself with an equal number, so 7 and 7 are not coprime.
- **Hints:**
  - **Hint 1:** What would a shared factor above 1 look like in code?
  - **Hint 2:** A shared factor can never exceed the smaller number, so that is where the scan ends.
  - **Hint 3:** Loop `d` from 2 up to `Math.min(a, b)`. If `a % d === 0 && b % d === 0`, return `false`. After the loop return `true`.
- **Starter code:**

  ```js
  function areCoprimeSlow(a, b) {
    // TODO: return true when a and b share no factor above 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Factor Pairs

- **Difficulty:** Beginner
- **Concepts:** the square-root loop, the partner `n / d`
- **Problem description:** Factors come in pairs: if `d` divides `n`, so does `n / d`, and one member of each pair is at most `sqrt(n)`. Write `factorPairs` so that it returns every pair `[small, large]` with `small * large === n` and `small <= large`, smallest `small` first. Test only `small` values with `small * small <= n`; the partner is free.
- **Input:** `n`, a positive whole number.
- **Output:** an array of two-number arrays.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  factorPairs(30)
  Output: [[1, 30], [2, 15], [3, 10], [5, 6]]
  Input:  factorPairs(36)
  Output: [[1, 36], [2, 18], [3, 12], [4, 9], [6, 6]]
  Input:  factorPairs(1)
  Output: [[1, 1]]
  ```

- **Explanation:** For 30 the loop tests `small` from 1 to 5 (`6 * 6` is already above 30) and 1, 2, 3 and 5 divide it. For the perfect square 36 the last pair is `[6, 6]`, which is listed once. The number 1 gives the single pair `[1, 1]`.
- **Hints:**
  - **Hint 1:** If `d` is a factor, what other number must also be a factor?
  - **Hint 2:** Stop the loop when `small * small` passes `n`. With `n` up to a billion, how many trips is that at most?
  - **Hint 3:** Loop `small` from 1 while `small * small <= n`. When `n % small === 0`, push the array `[small, n / small]`.
- **Starter code:**

  ```js
  function factorPairs(n) {
    // TODO: return every [small, large] pair with small * large === n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Prime Test to the Square Root

- **Difficulty:** Beginner
- **Concepts:** `d * d <= n`, small cases, early `return`
- **Problem description:** Write `isPrime` so that it returns `true` when `n` is prime, trying divisors only while `d * d <= n`. This is the fast prime test from the lesson. It must be right for 0, 1, 2 and for the squares of primes such as 49, where the boundary matters.
- **Input:** `n`, a whole number.
- **Output:** `true` if `n` is prime, otherwise `false`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isPrime(97)
  Output: true
  Input:  isPrime(91)
  Output: false
  Input:  isPrime(1)
  Output: false
  Input:  isPrime(49)
  Output: false
  ```

- **Explanation:** For 97 no `d` from 2 to 9 divides it, and `10 * 10` is already above 97. 91 is divisible by 7. The number 1 is not prime. For 49 the loop reaches `d = 7`, where `7 * 7 === 49`, and 7 divides it.
- **Hints:**
  - **Hint 1:** Which inputs should be answered before the loop?
  - **Hint 2:** The loop condition is `d * d <= n`. Should it be `<` or `<=`? Test it with 49.
  - **Hint 3:** If `n < 2` return `false`. Loop `d` from 2 while `d * d <= n`, returning `false` when `n % d === 0`. After the loop return `true`.
- **Starter code:**

  ```js
  function isPrime(n) {
    // TODO: return true when n is prime, stopping the search at the square root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Spot the Boundary Bug

- **Difficulty:** Beginner
- **Concepts:** `<` versus `<=`, comparing a broken and a correct version
- **Problem description:** A classmate wrote the prime test shown below, and it sometimes says `true` for numbers that are not prime. **Predict first** which numbers it gets wrong, then confirm with code. Write `boundaryBugVictims` so that it returns every number from 2 to `limit` for which the classmate's test and a correct prime test disagree, smallest first. The classmate's function is already in the starter code.

  ```text
  function isPrimeShortLoop(n) {
    if (n < 2) {
      return false;
    }
    for (let d = 2; d * d < n; d++) {
      if (n % d === 0) {
        return false;
      }
    }
    return true;
  }
  ```

- **Input:** `limit`, a whole number.
- **Output:** an array of the numbers from 2 to `limit` on which the two tests disagree.
- **Constraints:** `2 <= limit <= 10000`.
- **Example:**

  ```text
  Input:  boundaryBugVictims(30)
  Output: [4, 9, 25]
  Input:  boundaryBugVictims(3)
  Output: []
  Input:  boundaryBugVictims(60)
  Output: [4, 9, 25, 49]
  ```

- **Explanation:** The broken loop never tries a `d` with `d * d === n`. So it misses exactly the numbers whose only small factor is their own square root: 4 = 2 x 2, 9 = 3 x 3, 25 = 5 x 5, 49 = 7 x 7. Every other composite has a smaller factor that is found in time.
- **Hints:**
  - **Hint 1:** For which `n` is `d * d < n` false at the very `d` that would divide `n`?
  - **Hint 2:** Write a correct prime test next to the broken one, and compare their answers for each `n`.
  - **Hint 3:** Loop `n` from 2 to `limit`. If `isPrimeShortLoop(n) !== isPrimeCorrect(n)`, push `n`. Write `isPrimeCorrect` with `d * d <= n`.
- **Starter code:**

  ```js
  function isPrimeShortLoop(n) {
    if (n < 2) {
      return false;
    }
    for (let d = 2; d * d < n; d++) {
      if (n % d === 0) {
        return false;
      }
    }
    return true;
  }

  function boundaryBugVictims(limit) {
    // TODO: return the numbers from 2 to limit where isPrimeShortLoop is wrong
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Primes in a Range

- **Difficulty:** Beginner
- **Concepts:** reusing a helper function over a range, building an array
- **Problem description:** Write `primesInRange` so that it returns every prime from `low` to `high`, both ends included, smallest first. Put the prime test in a small helper function and call it for each number in the range, a pattern you will use again and again.
- **Input:** `low` and `high`, whole numbers with `low <= high`.
- **Output:** an array of the primes in the range (empty if there are none).
- **Constraints:** `0 <= low <= high <= 10000`.
- **Example:**

  ```text
  Input:  primesInRange(10, 30)
  Output: [11, 13, 17, 19, 23, 29]
  Input:  primesInRange(0, 10)
  Output: [2, 3, 5, 7]
  Input:  primesInRange(14, 16)
  Output: []
  ```

- **Explanation:** Between 10 and 30 the primes are 11, 13, 17, 19, 23 and 29. The range from 0 starts below the first prime, so 0 and 1 must be rejected by the helper. From 14 to 16 the numbers 14, 15 and 16 are all composite.
- **Hints:**
  - **Hint 1:** Which problem from this file already answers "is `n` prime?"
  - **Hint 2:** Write the helper first and test it alone. Then loop over the range.
  - **Hint 3:** `primes = []`; for `n` from `low` to `high`, push `n` when `isPrimeHelper(n)` is true.
- **Starter code:**

  ```js
  function primesInRange(low, high) {
    // TODO: return an array of every prime from low to high, inclusive
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Next Prime

- **Difficulty:** Beginner
- **Concepts:** searching upward, a helper function
- **Problem description:** Write `nextPrime` so that it returns the smallest prime that is **strictly greater** than `n`. Start at `n + 1` and move up one number at a time until a prime test says yes. Primes are never very far apart, so the search always ends quickly.
- **Input:** `n`, a whole number.
- **Output:** the smallest prime greater than `n`.
- **Constraints:** `0 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  nextPrime(7)
  Output: 11
  Input:  nextPrime(13)
  Output: 17
  Input:  nextPrime(0)
  Output: 2
  ```

- **Explanation:** After 7 come 8, 9 and 10 (all composite) and then 11. "Strictly greater" means 13 is not its own answer: 14, 15 and 16 fail and 17 is the next prime. After 0 the first prime is 2 (1 is not prime).
- **Hints:**
  - **Hint 1:** From which number does the search start, and in which direction does it go?
  - **Hint 2:** You do not know in advance how many numbers to try. Which loop fits?
  - **Hint 3:** `candidate = n + 1`; while `candidate` is not prime, add 1. Return `candidate`.
- **Starter code:**

  ```js
  function nextPrime(n) {
    // TODO: return the smallest prime that is greater than n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Euclid's Algorithm

- **Difficulty:** Beginner
- **Concepts:** the remainder loop, swapping safely
- **Problem description:** Write `gcdEuclid` using Euclid's algorithm: replace the pair `(a, b)` by `(b, a % b)` until the second number is 0, then the first number is the GCD. This works because `(a, b)` and `(b, a % b)` have exactly the same common divisors. Save the remainder in a variable **before** overwriting `a`.
- **Input:** `a` and `b`, positive whole numbers (either may be larger).
- **Output:** the greatest common divisor of `a` and `b`.
- **Constraints:** `1 <= a, b <= 1000000000`.
- **Example:**

  ```text
  Input:  gcdEuclid(48, 18)
  Output: 6
  Input:  gcdEuclid(17, 5)
  Output: 1
  Input:  gcdEuclid(100, 100)
  Output: 100
  Input:  gcdEuclid(18, 48)
  Output: 6
  ```

- **Explanation:** The pairs go `(48, 18)`, `(18, 12)`, `(12, 6)`, `(6, 0)`, so the answer is 6. For `(18, 48)` the first step computes `18 % 48 = 18` and swaps the pair into `(48, 18)`, so the order of the inputs does not matter.
- **Hints:**
  - **Hint 1:** When does the loop stop, and which variable holds the answer then?
  - **Hint 2:** What goes wrong if you write `a = b` before you compute `a % b`?
  - **Hint 3:** While `b !== 0`: `const rest = a % b;` then `a = b;` then `b = rest;`. Return `a`.
- **Starter code:**

  ```js
  function gcdEuclid(a, b) {
    // TODO: Euclid's algorithm with a remainder loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: LCM from the GCD

- **Difficulty:** Beginner
- **Concepts:** `lcm = a / gcd * b`, divide first
- **Problem description:** Write `lcmViaGcd` so that it returns the least common multiple using the GCD, in the form `a / gcd(a, b) * b`. The product of two numbers equals their GCD times their LCM, so dividing out the GCD first leaves the smallest number that both divide. Put Euclid's loop in a helper and call it.
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** the least common multiple of `a` and `b`.
- **Constraints:** `1 <= a, b <= 1000000`.
- **Example:**

  ```text
  Input:  lcmViaGcd(12, 18)
  Output: 36
  Input:  lcmViaGcd(4, 9)
  Output: 36
  Input:  lcmViaGcd(7, 7)
  Output: 7
  ```

- **Explanation:** `gcd(12, 18) = 6`, so the LCM is `12 / 6 * 18 = 36`. For coprime numbers such as 4 and 9 the GCD is 1, so the LCM is the product. For equal numbers the GCD is the number itself and the LCM is the same number.
- **Hints:**
  - **Hint 1:** What is the relation between `a * b`, the GCD and the LCM?
  - **Hint 2:** Divide before you multiply. Why does that keep the numbers smaller?
  - **Hint 3:** `return a / gcd(a, b) * b;` where `gcd` is your Euclid loop from Problem 17.
- **Starter code:**

  ```js
  function lcmViaGcd(a, b) {
    // TODO: return the least common multiple using the GCD
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count the Euclid Steps

- **Difficulty:** Beginner
- **Concepts:** counting loop trips, predicting before running
- **Problem description:** Write `euclidStepCount` so that it returns how many times Euclid's loop runs (how many remainders it computes) before the second number reaches 0. **Predict first** for `(18, 48)`: does the order of the inputs change the count? Then check with code. Compare the counts with the trips that counting down needs for the same inputs (Problem 08): 999,999 for the pair 1000000 and 999999.
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** the number of remainder steps Euclid's algorithm performs.
- **Constraints:** `1 <= a, b <= 1000000000`.
- **Example:**

  ```text
  Input:  euclidStepCount(48, 18)
  Output: 3
  Input:  euclidStepCount(18, 48)
  Output: 4
  Input:  euclidStepCount(1000000, 999999)
  Output: 2
  Input:  euclidStepCount(7, 7)
  Output: 1
  ```

- **Explanation:** `(48, 18)` goes through `(18, 12)`, `(12, 6)`, `(6, 0)`: three steps. With `(18, 48)` the first step only swaps the pair (`18 % 48 = 18`), so there is one extra step. `(1000000, 999999)` goes to `(999999, 1)` and then to `(1, 0)`. For `(7, 7)` the single remainder is 0.
- **Hints:**
  - **Hint 1:** What does one trip of the loop correspond to?
  - **Hint 2:** Add a counter, and add 1 to it once per trip.
  - **Hint 3:** Use the Euclid loop of Problem 17 and put `steps = steps + 1;` inside it. Return `steps`.
- **Starter code:**

  ```js
  function euclidStepCount(a, b) {
    // TODO: run Euclid's loop and return the number of trips
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: How Many Times Does It Divide

- **Difficulty:** Beginner
- **Concepts:** the inner divide-out loop, an exponent
- **Problem description:** Write `timesItDivides` so that it returns how many times `d` can be divided out of `n` before it stops dividing evenly. This count is the **exponent** of `d` in `n`: for `360 = 2 x 2 x 2 x 3 x 3 x 5`, the exponent of 2 is 3. It is the inner loop of prime factorization, in its simplest form.
- **Input:** `n`, a positive whole number; `d`, a whole number of at least 2.
- **Output:** the number of times `d` divides `n`, in succession.
- **Constraints:** `1 <= n <= 1000000000000`, `2 <= d <= 1000000000000`.
- **Example:**

  ```text
  Input:  timesItDivides(360, 2)
  Output: 3
  Input:  timesItDivides(360, 3)
  Output: 2
  Input:  timesItDivides(360, 7)
  Output: 0
  Input:  timesItDivides(1, 2)
  Output: 0
  ```

- **Explanation:** Dividing 360 by 2 gives 180, then 90, then 45, and 45 is odd, so 2 divides three times. Dividing by 3 gives 120, then 40, and 40 is not divisible by 3, so 3 divides twice. 7 does not divide 360 at all, and 2 does not divide 1, so both answers are 0.
- **Hints:**
  - **Hint 1:** Copy `n` into a working variable so that the original is not lost.
  - **Hint 2:** Each successful division adds 1 to a counter and shrinks the working value.
  - **Hint 3:** `count = 0`; while `rest % d === 0`: `rest = rest / d` and `count = count + 1`. Return `count`.
- **Starter code:**

  ```js
  function timesItDivides(n, d) {
    // TODO: return how many times d divides n in succession
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Prime Factor List

- **Difficulty:** Basic
- **Concepts:** prime factorization, divide-out loop, the leftover prime
- **Problem description:** Write `primeFactorList` so that it returns the prime factors of `n` in increasing order, with repeats: `360 = 2 x 2 x 2 x 3 x 3 x 5`. Divide out each divisor `d` completely before moving to `d + 1`, stop when `d * d` is greater than what remains, and add whatever is left if it is above 1. The number 1 has no prime factors.
- **Input:** `n`, a positive whole number.
- **Output:** an array of primes whose product is `n` (empty for `n = 1`).
- **Constraints:** `1 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  primeFactorList(360)
  Output: [2, 2, 2, 3, 3, 5]
  Input:  primeFactorList(97)
  Output: [97]
  Input:  primeFactorList(1)
  Output: []
  ```

- **Explanation:** 360 gives three 2s (360, 180, 90, 45), two 3s (45, 15, 5), and the leftover 5. The prime 97 survives the whole loop, so it is the leftover itself. The number 1 needs no factors.
- **Hints:**
  - **Hint 1:** Use a working copy of `n`, so you can shrink it as primes come out.
  - **Hint 2:** For each `d`, a `while` loop inside the main loop divides it out as many times as it fits. Why does that guarantee `d` is prime when it is recorded?
  - **Hint 3:** For `d` from 2 while `d * d <= rest`: while `rest % d === 0`, push `d` and divide. After the loop, if `rest > 1`, push `rest`.
- **Starter code:**

  ```js
  function primeFactorList(n) {
    // TODO: return the prime factors of n in increasing order, with repeats
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Reduce a Fraction

- **Difficulty:** Basic
- **Concepts:** dividing by the GCD, returning a pair
- **Problem description:** A fraction is in **lowest terms** when its numerator and denominator are coprime. Write `reduceFraction` so that it divides both by their GCD and returns the pair `[numerator, denominator]`. Use Euclid's loop for the GCD. A numerator of 0 is allowed: `0/5` reduces to `0/1`.
- **Input:** `numerator` and `denominator`, whole numbers.
- **Output:** an array `[numerator, denominator]` in lowest terms.
- **Constraints:** `0 <= numerator <= 1000000000`, `1 <= denominator <= 1000000000`.
- **Example:**

  ```text
  Input:  reduceFraction(18, 48)
  Output: [3, 8]
  Input:  reduceFraction(7, 13)
  Output: [7, 13]
  Input:  reduceFraction(0, 5)
  Output: [0, 1]
  Input:  reduceFraction(10, 5)
  Output: [2, 1]
  ```

- **Explanation:** `gcd(18, 48) = 6`, so 18/48 becomes 3/8. 7 and 13 are coprime, so nothing changes. For `0/5` the GCD of 0 and 5 is 5, which gives `0/1`. For 10/5 the GCD is 5, giving `2/1`.
- **Hints:**
  - **Hint 1:** Which number divides both parts, and is the largest such number?
  - **Hint 2:** Euclid's loop already handles a first number of 0: `gcd(0, 5)` ends with 5. Check this by hand.
  - **Hint 3:** `g = gcd(numerator, denominator)`; return `[numerator / g, denominator / g]`.
- **Starter code:**

  ```js
  function reduceFraction(numerator, denominator) {
    // TODO: return [numerator, denominator] divided by their greatest common divisor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: GCD of a List

- **Difficulty:** Basic
- **Concepts:** folding a function over an array, the GCD's identity value
- **Problem description:** Write `gcdOfList` so that it returns the GCD of every number in an array. The GCD of three numbers is `gcd(gcd(a, b), c)`, so keep a running result and combine it with each number in turn. Choose a starting value that does not disturb the first combination: since `gcd(0, x)` is `x`, starting at 0 works. An empty list gives 0.
- **Input:** `numbers`, an array of positive whole numbers.
- **Output:** the GCD of all the numbers, or 0 for an empty array.
- **Constraints:** `0 <= numbers.length <= 1000`, each number `1 <= x <= 1000000000`.
- **Example:**

  ```text
  Input:  gcdOfList([12, 18, 24])
  Output: 6
  Input:  gcdOfList([7])
  Output: 7
  Input:  gcdOfList([])
  Output: 0
  Input:  gcdOfList([5, 7, 9])
  Output: 1
  ```

- **Explanation:** `gcd(12, 18) = 6`, then `gcd(6, 24) = 6`. A one-number list has the number itself as its GCD. An empty list never changes the starting value 0. For 5, 7 and 9 the running GCD drops to 1 at once and stays there.
- **Hints:**
  - **Hint 1:** The running result is an accumulator. What should it start at so that combining it with the first number gives that number?
  - **Hint 2:** Write a small `gcd` helper first, and loop over the array with `for...of`.
  - **Hint 3:** `result = 0`; for each `x`: `result = gcd(result, x)`. Return `result`.
- **Starter code:**

  ```js
  function gcdOfList(numbers) {
    // TODO: return the GCD of all the numbers in the array (0 for an empty array)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Smallest Number Divisible by 1 to n

- **Difficulty:** Basic
- **Concepts:** folding the LCM, an identity value of 1
- **Problem description:** Write `smallestMultipleUpTo` so that it returns the smallest positive number that every whole number from 1 to `n` divides. The LCM of a whole list is built two numbers at a time: `lcm(lcm(1, 2), 3)`, and so on. The starting value is 1, because the LCM of 1 and anything is that thing. Multiplying all of 1 to `n` together would give a number that is far too large.
- **Input:** `n`, a positive whole number.
- **Output:** the smallest positive number divisible by each of 1, 2, ..., `n`.
- **Constraints:** `1 <= n <= 20`.
- **Example:**

  ```text
  Input:  smallestMultipleUpTo(10)
  Output: 2520
  Input:  smallestMultipleUpTo(3)
  Output: 6
  Input:  smallestMultipleUpTo(1)
  Output: 1
  ```

- **Explanation:** 2520 is divisible by every number from 1 to 10 and nothing smaller is. For `n = 3` the answer is `lcm(lcm(1, 2), 3) = 6`. For `n = 1` the loop does not run and the starting value 1 is the answer.
- **Hints:**
  - **Hint 1:** The answer for `n` is the answer for `n - 1`, combined with one more number. Which operation combines them?
  - **Hint 2:** Write helpers `gcd` and `lcm` (divide before multiplying).
  - **Hint 3:** `result = 1`; for `k` from 2 to `n`: `result = lcm(result, k)`. Return `result`.
- **Starter code:**

  ```js
  function smallestMultipleUpTo(n) {
    // TODO: return the least common multiple of 1, 2, ..., n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Perfect, Abundant or Deficient

- **Difficulty:** Basic
- **Concepts:** proper divisors, factor pairs, classification
- **Problem description:** Add up the proper divisors of `n` (all factors except `n` itself). If the sum equals `n` the number is `'perfect'`, if it is greater `'abundant'`, and if it is smaller `'deficient'`. Write `classifyDivisorSum` to return that word. Problem 05 summed divisors by testing every number below `n`; here use factor pairs so that the loop runs only about `sqrt(n)` times.
- **Input:** `n`, a positive whole number.
- **Output:** the string `'perfect'`, `'abundant'` or `'deficient'`.
- **Constraints:** `1 <= n <= 100000000`.
- **Example:**

  ```text
  Input:  classifyDivisorSum(6)
  Output: 'perfect'
  Input:  classifyDivisorSum(12)
  Output: 'abundant'
  Input:  classifyDivisorSum(8)
  Output: 'deficient'
  Input:  classifyDivisorSum(1)
  Output: 'deficient'
  ```

- **Explanation:** For 6, `1 + 2 + 3 = 6`. For 12, `1 + 2 + 3 + 4 + 6 = 16`, which is more than 12. For 8, `1 + 2 + 4 = 7`, which is less. The number 1 has no proper divisors, so its sum is 0, which is less than 1.
- **Hints:**
  - **Hint 1:** For each small factor `small` you also get the partner `n / small`. Which two numbers must never be added?
  - **Hint 2:** Do not add `n` itself, and do not add the same number twice when `small` equals its partner (a perfect square).
  - **Hint 3:** For `small` from 1 while `small * small <= n`, when it divides: add `small` unless it equals `n`; add the partner unless it equals `small` or `n`. Then compare the total with `n`.
- **Starter code:**

  ```js
  function classifyDivisorSum(n) {
    // TODO: return 'perfect', 'abundant' or 'deficient' using factor pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: GCD with Zero and Negatives

- **Difficulty:** Basic
- **Concepts:** edge cases of Euclid's rule, `Math.abs`
- **Problem description:** Extend the GCD to all whole numbers, including 0 and negatives. The GCD is never negative, so take `Math.abs` of both inputs first. By Euclid's rule `gcd(n, 0)` is `n`, and `gcd(0, 0)` is defined as 0. Write `gcdOfIntegers` to return a result that is always 0 or positive.
- **Input:** `a` and `b`, whole numbers (positive, zero or negative).
- **Output:** the GCD of `a` and `b`, never negative.
- **Constraints:** `-1000000000 <= a, b <= 1000000000`.
- **Example:**

  ```text
  Input:  gcdOfIntegers(-12, 18)
  Output: 6
  Input:  gcdOfIntegers(0, 7)
  Output: 7
  Input:  gcdOfIntegers(0, 0)
  Output: 0
  Input:  gcdOfIntegers(-4, -6)
  Output: 2
  ```

- **Explanation:** A number divides `-12` exactly when it divides `12`, so the sign does not change the answer. 7 divides 0 (0 is 0 sevens) and 7 divides itself, so `gcd(0, 7)` is 7. For `(0, 0)` every number divides both, so there is no greatest; 0 is the convention that keeps the formulas working.
- **Hints:**
  - **Hint 1:** What does the remainder operator do with negative numbers? Try `-12 % 18` in a scratch file.
  - **Hint 2:** Remove the signs once, before the loop.
  - **Hint 3:** `a = Math.abs(a)`; `b = Math.abs(b)`; then run the Euclid loop and return `a`.
- **Starter code:**

  ```js
  function gcdOfIntegers(a, b) {
    // TODO: return the GCD of a and b, which may be zero or negative
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Add Two Fractions

- **Difficulty:** Basic
- **Concepts:** common denominator with the LCM, reducing with the GCD
- **Problem description:** Write `addFractions` so that it adds `n1/d1` and `n2/d2` and returns the sum in lowest terms as `[numerator, denominator]`. Use the LCM of the two denominators as the common denominator (the smallest one that works), rewrite each numerator for it, add, and reduce with the GCD.
- **Input:** `n1`, `d1`, `n2`, `d2`: numerators and denominators of two fractions.
- **Output:** an array `[numerator, denominator]` in lowest terms.
- **Constraints:** `0 <= n1, n2 <= 1000`, `1 <= d1, d2 <= 1000`.
- **Example:**

  ```text
  Input:  addFractions(1, 6, 1, 4)
  Output: [5, 12]
  Input:  addFractions(1, 2, 1, 2)
  Output: [1, 1]
  Input:  addFractions(3, 4, 1, 4)
  Output: [1, 1]
  Input:  addFractions(0, 3, 2, 5)
  Output: [2, 5]
  ```

- **Explanation:** `lcm(6, 4) = 12`, and 1/6 is 2/12, 1/4 is 3/12, so the sum is 5/12, already in lowest terms. `1/2 + 1/2 = 2/2`, which reduces to `1/1`. In `3/4 + 1/4 = 4/4` the denominators already match. For `0/3 + 2/5` the common denominator is 15, the sum is `6/15`, and reducing gives `2/5`.
- **Hints:**
  - **Hint 1:** By what number must you multiply `d1` to reach the common denominator? And `d2`?
  - **Hint 2:** Multiply each numerator by the same number as its denominator, then add the two numerators.
  - **Hint 3:** `common = lcm(d1, d2)`; `top = n1 * (common / d1) + n2 * (common / d2)`; `g = gcd(top, common)`; return `[top / g, common / g]`.
- **Starter code:**

  ```js
  function addFractions(n1, d1, n2, d2) {
    // TODO: return n1/d1 + n2/d2 in lowest terms as [numerator, denominator]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Ugly Number Check

- **Difficulty:** Basic
- **Concepts:** dividing out a fixed set of primes
- **Problem description:** An **ugly number** is a positive whole number whose only prime factors are 2, 3 and 5 (by convention 1 is ugly too). Write `isUglyNumber` so that it divides out every 2, then every 3, then every 5, and checks what remains. If only 1 remains, there was no other prime factor.
- **Input:** `n`, a positive whole number.
- **Output:** `true` if `n` is ugly, otherwise `false`.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  isUglyNumber(6)
  Output: true
  Input:  isUglyNumber(14)
  Output: false
  Input:  isUglyNumber(1)
  Output: true
  Input:  isUglyNumber(90)
  Output: true
  ```

- **Explanation:** 6 = 2 x 3 is made of allowed primes. 14 = 2 x 7, and the 7 is left over after dividing out 2, 3 and 5. The number 1 has no prime factors at all, so nothing is wrong. 90 = 2 x 3 x 3 x 5 divides out completely.
- **Hints:**
  - **Hint 1:** Which part of the factorization loop do you need, and which part (finding new divisors) can you skip, because the divisors are known?
  - **Hint 2:** The three allowed primes can sit in an array that a `for...of` loop visits.
  - **Hint 3:** For each `p` in `[2, 3, 5]`, while `rest % p === 0` divide `rest` by `p`. Return `rest === 1`.
- **Starter code:**

  ```js
  function isUglyNumber(n) {
    // TODO: return true when 2, 3 and 5 are the only prime factors of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Lights That Flash Together

- **Difficulty:** Basic
- **Concepts:** LCM as a repeating schedule
- **Problem description:** Two lights flash on a repeating schedule: light A every `periodA` seconds, light B every `periodB` seconds. Both flash at second 0 (the start). Write `flashesTogether` so that it returns how many times both flash in the same second, counting only seconds `1` to `totalSeconds`. They coincide every `lcm(periodA, periodB)` seconds, so no simulation is needed: count how many multiples of that LCM fit.
- **Input:** `periodA`, `periodB`: seconds between flashes; `totalSeconds`: the length of the watch.
- **Output:** the number of seconds from 1 to `totalSeconds` in which both lights flash.
- **Constraints:** `1 <= periodA, periodB <= 1000`, `1 <= totalSeconds <= 1000000000`.
- **Example:**

  ```text
  Input:  flashesTogether(12, 18, 100)
  Output: 2
  Input:  flashesTogether(5, 7, 34)
  Output: 0
  Input:  flashesTogether(4, 6, 24)
  Output: 2
  Input:  flashesTogether(3, 3, 9)
  Output: 3
  ```

- **Explanation:** `lcm(12, 18) = 36`, and the multiples 36 and 72 are within 100, so 2. For 5 and 7 the LCM is 35, which is more than 34. For 4 and 6 the LCM is 12, giving 12 and 24. Equal periods flash together every 3 seconds: 3, 6 and 9.
- **Hints:**
  - **Hint 1:** At which seconds do both lights flash? What do those seconds have in common?
  - **Hint 2:** How many multiples of `L` are there from 1 up to `total`? Think of `Math.floor`.
  - **Hint 3:** `L = lcm(periodA, periodB)`; return `Math.floor(totalSeconds / L)`.
- **Starter code:**

  ```js
  function flashesTogether(periodA, periodB, totalSeconds) {
    // TODO: return how many seconds from 1 to totalSeconds have both lights flashing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Biggest Square Tiles

- **Difficulty:** Basic
- **Concepts:** the GCD as a tiling answer, returning an object
- **Problem description:** A rectangular floor is `width` by `height` units. You want to cover it **exactly** with identical square tiles, as large as possible, with no cutting. The side of the biggest square that fits both measurements is their GCD. Write `largestSquareTile` so that it returns an object `{ side, tiles }`: the side length and the number of tiles needed.
- **Input:** `width` and `height`, positive whole numbers.
- **Output:** an object with two properties: `side` (the tile side) and `tiles` (how many tiles cover the floor).
- **Constraints:** `1 <= width, height <= 1000000`.
- **Example:**

  ```text
  Input:  largestSquareTile(48, 18)
  Output: { side: 6, tiles: 24 }
  Input:  largestSquareTile(10, 10)
  Output: { side: 10, tiles: 1 }
  Input:  largestSquareTile(7, 13)
  Output: { side: 1, tiles: 91 }
  ```

- **Explanation:** `gcd(48, 18) = 6`, so the floor is 8 tiles by 3 tiles, which is 24 tiles. A square floor needs one tile as big as the floor. For 7 and 13, which are coprime, only 1 x 1 tiles fit, and there are `7 x 13 = 91` of them.
- **Hints:**
  - **Hint 1:** The tile side must divide both measurements. Which one is the largest such number?
  - **Hint 2:** How many tiles fit along the width? Along the height? How do you get the total?
  - **Hint 3:** `side = gcd(width, height)`; `tiles = (width / side) * (height / side)`; return `{ side: side, tiles: tiles }`.
- **Starter code:**

  ```js
  function largestSquareTile(width, height) {
    // TODO: return { side, tiles } for the largest square tile that covers the floor exactly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Total Trial-Division Checks

- **Difficulty:** Intermediate
- **Concepts:** counting operations over a whole range
- **Problem description:** To list all primes up to `limit` by trial division, you test every number from 2 to `limit` on its own. Write `totalTrialChecks` so that it returns the **total number of remainder tests** this takes. Test each `n` with the square-root method (`d = 2, 3, ...` while `d * d <= n`), stop at the first divisor, and count every `n % d` test as one check. Keep this number: Problem 34 counts the same job done with the sieve.
- **Input:** `limit`, the largest number to test.
- **Output:** the total number of remainder tests made for all `n` from 2 to `limit`.
- **Constraints:** `2 <= limit <= 1000000`.
- **Example:**

  ```text
  Input:  totalTrialChecks(10)
  Output: 8
  Input:  totalTrialChecks(30)
  Output: 45
  Input:  totalTrialChecks(2)
  Output: 0
  ```

- **Explanation:** For `limit = 10`: the numbers 2 and 3 need no test at all (`2 * 2` is already above them). 4, 6, 8 and 10 each need one test (by 2). 5 and 7 each need one test (by 2). 9 needs two (by 2 and by 3). That is `0 + 0 + 1 + 1 + 1 + 1 + 1 + 2 + 1 = 8`.
- **Hints:**
  - **Hint 1:** The job has two loops: one over the numbers `n`, and one over the divisors `d` for each `n`.
  - **Hint 2:** Add 1 to a total before each remainder test, and leave the inner loop as soon as `n % d === 0`.
  - **Hint 3:** For `n` from 2 to `limit`: for `d` from 2 while `d * d <= n`: `total = total + 1`; if `n % d === 0` stop this inner loop.
- **Starter code:**

  ```js
  function totalTrialChecks(limit) {
    // TODO: count the remainder tests needed to test every n from 2 to limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Odd Divisors Only

- **Difficulty:** Intermediate
- **Concepts:** halving the work of a prime test
- **Problem description:** After 2, no even number can divide an odd number, so the prime test can skip every even divisor. Write `primeCheckOddOnly` so that it tests 2 first, and then tries only the odd divisors `3, 5, 7, ...` while `d * d <= n`. Return an object `{ prime, checks }` where `checks` counts every remainder test, including the one by 2. The result shows how much work the shortcut saves.
- **Input:** `n`, a whole number.
- **Output:** an object `{ prime: true or false, checks: number of remainder tests }`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  primeCheckOddOnly(97)
  Output: { prime: true, checks: 5 }
  Input:  primeCheckOddOnly(91)
  Output: { prime: false, checks: 4 }
  Input:  primeCheckOddOnly(100)
  Output: { prime: false, checks: 1 }
  Input:  primeCheckOddOnly(2)
  Output: { prime: true, checks: 0 }
  ```

- **Explanation:** For 97 the tests are by 2, 3, 5, 7 and 9, so 5 checks (the all-numbers square-root test needs 8). 91 is caught by 7 on the fourth test. 100 is even and fails the first test. The number 2 is prime and needs no test, and 0 and 1 are answered with no tests.
- **Hints:**
  - **Hint 1:** Which values of `n` can you answer before any divisor loop? (0, 1, 2.)
  - **Hint 2:** Test `n % 2` once, count it, and return `false` if it is 0. Then start the loop at 3.
  - **Hint 3:** After the test by 2, loop `d` from 3 while `d * d <= n` with `d = d + 2`, adding 1 to `checks` before each test.
- **Starter code:**

  ```js
  function primeCheckOddOnly(n) {
    // TODO: return { prime, checks }, testing 2 once and then only odd divisors
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Sieve Flags

- **Difficulty:** Intermediate
- **Concepts:** the Sieve of Eratosthenes, an array of booleans
- **Problem description:** Write `sieveFlags` so that it returns an array `isPrime` of length `limit + 1`, where `isPrime[i]` is `true` exactly when `i` is prime. Build it as in the lesson: fill the array with `true`, set the slots for 0 and 1 to `false`, then for each `p` with `p * p <= limit` that is still `true`, cross out `p * p`, `p * p + p`, ... Take care with `limit = 0`: writing to slot 1 of a one-slot array would make the array longer.
- **Input:** `limit`, a whole number.
- **Output:** an array of `limit + 1` booleans.
- **Constraints:** `0 <= limit <= 1000000`.
- **Example:**

  ```text
  Input:  sieveFlags(10)
  Output: [false, false, true, true, false, true, false, true, false, false, false]
  Input:  sieveFlags(1)
  Output: [false, false]
  Input:  sieveFlags(0)
  Output: [false]
  ```

- **Explanation:** For 10 the true slots are 2, 3, 5 and 7. The outer loop visits `p = 2` (crossing out 4, 6, 8, 10) and `p = 3` (crossing out 9), then stops because `4 * 4 = 16` is above 10. For `limit = 0` there is only slot 0.
- **Hints:**
  - **Hint 1:** Which array index stands for the number 7?
  - **Hint 2:** Make the array with a loop and `push(true)`. Guard the write to slot 1 so it happens only when `limit >= 1`.
  - **Hint 3:** For `p` from 2 while `p * p <= limit`: if `isPrime[p]` is true, loop `multiple` from `p * p` to `limit` in steps of `p` and set `isPrime[multiple] = false`.
- **Starter code:**

  ```js
  function sieveFlags(limit) {
    // TODO: return an array of limit + 1 booleans, true where the index is prime
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count the Crossings-Out

- **Difficulty:** Intermediate
- **Concepts:** counting operations, sieve versus trial division
- **Problem description:** Write `countCrossOuts` so that it returns how many times the sieve writes `false` into the array (count every write, even to a slot that was already `false`). Use the same sieve as Problem 33, starting each inner loop at `p * p`. Then compare the result with Problem 31: for `limit = 1000` trial division needs 5,288 checks, and the sieve needs far fewer.
- **Input:** `limit`, a whole number.
- **Output:** the number of writes of `false` made by the inner loop of the sieve.
- **Constraints:** `0 <= limit <= 1000000`.
- **Example:**

  ```text
  Input:  countCrossOuts(10)
  Output: 5
  Input:  countCrossOuts(30)
  Output: 24
  Input:  countCrossOuts(1)
  Output: 0
  Input:  countCrossOuts(4)
  Output: 1
  ```

- **Explanation:** For 10, `p = 2` writes slots 4, 6, 8, 10 (four writes) and `p = 3` writes slot 9 (one write): 5 in total. For 30 the three rounds `p = 2, 3, 5` write 14, 8 and 2 times. For 4 only `p = 2` runs, and it writes slot 4 once. For 1 no round runs.
- **Hints:**
  - **Hint 1:** A counter is an accumulator. Where does the "work" of the sieve happen?
  - **Hint 2:** Count inside the innermost loop, once per write.
  - **Hint 3:** Reuse your sieve from Problem 33 and add `count = count + 1` right after `isPrime[multiple] = false`. Return `count`.
- **Starter code:**

  ```js
  function countCrossOuts(limit) {
    // TODO: run the sieve up to limit and return how many writes of false it makes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Factorization as an Object

- **Difficulty:** Intermediate
- **Concepts:** an object as a record of prime to exponent
- **Problem description:** Write `factorizationObject` so that it returns an object whose keys are the distinct primes of `n` and whose values are their exponents: `360 = 2^3 x 3^2 x 5` becomes `{ 2: 3, 3: 2, 5: 1 }`. Divide each `d` out completely while counting how many times it fits (Problem 20), and store the count under `d` only when it is above 0. Do not forget the leftover prime, which has exponent 1.
- **Input:** `n`, a positive whole number.
- **Output:** an object mapping each prime factor to its exponent (an empty object for `n = 1`).
- **Constraints:** `1 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  factorizationObject(360)
  Output: { 2: 3, 3: 2, 5: 1 }
  Input:  factorizationObject(97)
  Output: { 97: 1 }
  Input:  factorizationObject(1)
  Output: {}
  Input:  factorizationObject(1024)
  Output: { 2: 10 }
  ```

- **Explanation:** 360 holds three 2s, two 3s and one 5. 97 is its own leftover prime. The number 1 has no prime factors. 1024 is `2^10`, one key with the exponent 10. (Object keys are always text, so the key `2` is stored as `'2'`; `assert.deepEqual` accepts either spelling.)
- **Hints:**
  - **Hint 1:** What are the keys, and what are the values? Where does each one come from in the loop?
  - **Hint 2:** Inside the loop over `d`, keep a counter `exponent` for the inner `while`. If it ends above 0, write `factors[d] = exponent`.
  - **Hint 3:** After the main loop, if `rest > 1`, write `factors[rest] = 1`. Return the object.
- **Starter code:**

  ```js
  function factorizationObject(n) {
    // TODO: return an object that maps each prime factor of n to its exponent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Divisor Count from the Exponents

- **Difficulty:** Intermediate
- **Concepts:** the divisor-count formula, using a factorization
- **Problem description:** If `n = p1^e1 x p2^e2 x ...`, then each divisor chooses an exponent from `0` to `e1` for `p1`, from `0` to `e2` for `p2`, and so on, so the number of divisors is `(e1 + 1) x (e2 + 1) x ...`. Write `divisorCountFromFactors` so that it factorizes `n`, multiplies `exponent + 1` for each prime, and returns the product. Counting divisors by testing every number up to `n` would be hopeless for `n` near a trillion.
- **Input:** `n`, a positive whole number.
- **Output:** the number of positive divisors of `n`.
- **Constraints:** `1 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  divisorCountFromFactors(360)
  Output: 24
  Input:  divisorCountFromFactors(97)
  Output: 2
  Input:  divisorCountFromFactors(1)
  Output: 1
  Input:  divisorCountFromFactors(64)
  Output: 7
  ```

- **Explanation:** `360 = 2^3 x 3^2 x 5^1`, so `(3 + 1) x (2 + 1) x (1 + 1) = 24`. A prime has the one exponent 1, so `1 + 1 = 2`. The number 1 has no primes, so the empty product 1 is the answer. `64 = 2^6` has `6 + 1 = 7` divisors.
- **Hints:**
  - **Hint 1:** Why does each prime contribute `exponent + 1` choices, not `exponent`?
  - **Hint 2:** The product starts at 1. Update it each time a prime has been divided out completely.
  - **Hint 3:** In the factorization loop, after the inner `while` for `d` ends with `exponent`, set `count = count * (exponent + 1)`. A leftover prime above 1 multiplies the count by 2.
- **Starter code:**

  ```js
  function divisorCountFromFactors(n) {
    // TODO: factorize n and return the number of its divisors
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Goldbach Pair

- **Difficulty:** Intermediate
- **Concepts:** combining a prime test with a search
- **Problem description:** Goldbach's conjecture says that every even number above 2 is the sum of two primes. Nobody has proved it, but it has been checked far beyond this problem's range. Write `goldbachPair` so that it returns the pair `[p, q]` with `p + q === n`, both prime, `p <= q`, and `p` as small as possible. Try `p = 2, 3, 4, ...` and test both `p` and `n - p`.
- **Input:** `n`, an even whole number.
- **Output:** an array `[p, q]` of two primes that add up to `n`, with the smallest possible `p`.
- **Constraints:** `4 <= n <= 1000000`, `n` is even.
- **Example:**

  ```text
  Input:  goldbachPair(10)
  Output: [3, 7]
  Input:  goldbachPair(4)
  Output: [2, 2]
  Input:  goldbachPair(28)
  Output: [5, 23]
  Input:  goldbachPair(100)
  Output: [3, 97]
  ```

- **Explanation:** For 10, `p = 2` needs 8 to be prime (it is not), and `p = 3` gives 7, which is prime. For 4 the pair is 2 and 2. For 28, `p = 2, 3` fail (26 and 25 are composite), 4 is not prime, and `p = 5` gives 23. For 100, `p = 3` gives 97.
- **Hints:**
  - **Hint 1:** How far must `p` go before `p` and `n - p` just swap roles?
  - **Hint 2:** Write the prime test as a helper, and call it twice for each `p`.
  - **Hint 3:** Loop `p` from 2 while `p <= n / 2`. If `isPrime(p) && isPrime(n - p)`, return `[p, n - p]`.
- **Starter code:**

  ```js
  function goldbachPair(n) {
    // TODO: return [p, q], primes with p + q === n and p as small as possible
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: GCD from Prime Factors

- **Difficulty:** Intermediate
- **Concepts:** comparing two GCD methods, objects as records
- **Problem description:** The GCD can also be built from prime factorizations: take every prime that both numbers contain, raised to the **smaller** of its two exponents, and multiply. For `48 = 2^4 x 3` and `18 = 2 x 3^2`, the GCD is `2^1 x 3^1 = 6`. Write `gcdFromFactors` so that it factorizes both numbers into objects (as in Problem 35) and builds the GCD this way. Euclid's algorithm is faster, and your answer must agree with it.
- **Input:** `a` and `b`, positive whole numbers.
- **Output:** the greatest common divisor of `a` and `b`.
- **Constraints:** `1 <= a, b <= 1000000000`.
- **Example:**

  ```text
  Input:  gcdFromFactors(48, 18)
  Output: 6
  Input:  gcdFromFactors(100, 75)
  Output: 25
  Input:  gcdFromFactors(17, 5)
  Output: 1
  Input:  gcdFromFactors(36, 36)
  Output: 36
  ```

- **Explanation:** `100 = 2^2 x 5^2` and `75 = 3 x 5^2`, so only 5 is shared, with the smaller exponent 2: `5^2 = 25`. For 17 and 5 no prime is shared, so the product is the empty product 1. For equal numbers every prime is shared with the same exponent.
- **Hints:**
  - **Hint 1:** Which primes appear in both objects? How do you check whether an object has a key?
  - **Hint 2:** `for (const key in factorsA)` gives the key as **text**. Convert it with `Number(key)` before you use it as a base.
  - **Hint 3:** `result = 1`; for each prime key in `factorsA`, if `factorsB[key] !== undefined`, multiply `result` by `Number(key) ** Math.min(factorsA[key], factorsB[key])`.
- **Starter code:**

  ```js
  function gcdFromFactors(a, b) {
    // TODO: build the GCD from the prime factorizations of a and b
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: The Locker Puzzle

- **Difficulty:** Intermediate
- **Concepts:** toggling an array of booleans, factor-pair parity
- **Problem description:** A school has `count` lockers numbered 1 to `count`, all closed. Student 1 opens every locker. Student 2 toggles every 2nd locker (closes it if open, opens it if closed). Student 3 toggles every 3rd, and so on up to student `count`. Write `lockersLeftOpen` so that it simulates this with an array of booleans and returns the numbers of the lockers that end up open, smallest first. Look at your answer for a pattern, then explain it using factor pairs.
- **Input:** `count`, the number of lockers and students.
- **Output:** an array of the open locker numbers, in increasing order.
- **Constraints:** `0 <= count <= 1000`.
- **Example:**

  ```text
  Input:  lockersLeftOpen(10)
  Output: [1, 4, 9]
  Input:  lockersLeftOpen(1)
  Output: [1]
  Input:  lockersLeftOpen(30)
  Output: [1, 4, 9, 16, 25]
  Input:  lockersLeftOpen(0)
  Output: []
  ```

- **Explanation:** Locker `k` is toggled once for every factor of `k`. It ends open when it was toggled an odd number of times, so when `k` has an odd number of factors. Factors come in pairs `(d, k / d)`, so the count is odd only when one pair has equal members: when `k` is a perfect square.
- **Hints:**
  - **Hint 1:** Use an array where slot `k` is `true` when locker `k` is open. Slot 0 is unused.
  - **Hint 2:** Student `s` visits lockers `s, 2s, 3s, ...`. Toggling is `open[k] = !open[k]`.
  - **Hint 3:** For `student` from 1 to `count`, for `k` from `student` to `count` in steps of `student`, toggle `open[k]`. Finally collect every `k` with `open[k]` true.
- **Starter code:**

  ```js
  function lockersLeftOpen(count) {
    // TODO: simulate the toggling and return the numbers of the open lockers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count the Coprimes

- **Difficulty:** Intermediate
- **Concepts:** GCD inside a counting loop
- **Problem description:** Write `countCoprimesUpTo` so that it counts how many numbers `k` from 1 to `n` are coprime with `n` (that is, `gcd(k, n) = 1`). The number 1 always counts, because `gcd(1, n) = 1`. Use Euclid's algorithm for each test. This count has a name, Euler's totient `phi(n)`, and Problem 46 finds it without testing every `k`.
- **Input:** `n`, a positive whole number.
- **Output:** the number of integers from 1 to `n` that are coprime with `n`.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  countCoprimesUpTo(10)
  Output: 4
  Input:  countCoprimesUpTo(7)
  Output: 6
  Input:  countCoprimesUpTo(1)
  Output: 1
  Input:  countCoprimesUpTo(12)
  Output: 4
  ```

- **Explanation:** The numbers up to 10 that share no factor with 10 are 1, 3, 7 and 9. For a prime such as 7, every number from 1 to 6 works (7 itself does not). For `n = 1` the one number 1 has `gcd(1, 1) = 1`. For 12 the numbers are 1, 5, 7 and 11.
- **Hints:**
  - **Hint 1:** What is the question for each `k`? Which function from this topic answers it?
  - **Hint 2:** A counter goes up each time the GCD equals 1.
  - **Hint 3:** `count = 0`; for `k` from 1 to `n`: if `gcd(k, n) === 1`, add 1 to `count`. Return `count`.
- **Starter code:**

  ```js
  function countCoprimesUpTo(n) {
    // TODO: count the k from 1 to n with gcd(k, n) equal to 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Trailing Zeros of a Factorial

- **Difficulty:** Medium
- **Concepts:** counting prime factors without computing the product
- **Problem description:** The factorial `n!` is `1 x 2 x 3 x ... x n`, a number far too large to build for big `n`. Write `trailingZerosOfFactorial` so that it returns how many zeros `n!` ends with, **without computing `n!`**. Each trailing zero comes from one factor `10 = 2 x 5`, and `n!` has far more 2s than 5s, so the answer is the number of 5s in the prime factorization of `n!`. Multiples of 5 contribute one 5, multiples of 25 contribute one more, multiples of 125 one more, and so on.
- **Input:** `n`, a non-negative whole number.
- **Output:** the number of zeros at the end of `n!`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  trailingZerosOfFactorial(5)
  Output: 1
  Input:  trailingZerosOfFactorial(25)
  Output: 6
  Input:  trailingZerosOfFactorial(100)
  Output: 24
  Input:  trailingZerosOfFactorial(4)
  Output: 0
  ```

- **Explanation:** `5! = 120` has one zero. Up to 25 there are five multiples of 5 (5, 10, 15, 20, 25) and 25 holds a second 5, so `5 + 1 = 6`. Up to 100 there are `20` multiples of 5 and `4` multiples of 25, so `20 + 4 = 24`. `4! = 24` has no zeros.
- **Hints:**
  - **Hint 1:** Which prime factor is the scarce one in `n!`, the 2 or the 5?
  - **Hint 2:** How many numbers from 1 to `n` are multiples of 5? Of 25? What does `Math.floor(n / 5)` give?
  - **Hint 3:** `power = 5`; while `power <= n`: add `Math.floor(n / power)` to the count and multiply `power` by 5.
- **Starter code:**

  ```js
  function trailingZerosOfFactorial(n) {
    // TODO: return the number of zeros at the end of n!, without computing n!
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Smallest Prime Factor Table

- **Difficulty:** Medium
- **Concepts:** a sieve that stores a value instead of a flag
- **Problem description:** Write `smallestPrimeFactorTable` so that it returns an array `table` of length `limit + 1` where `table[i]` is the smallest prime factor of `i` (for `i >= 2`). Slots 0 and 1 hold 0 and 1. Start with `table[i] = i`, meaning "not crossed out yet". Then run the sieve: for each `p` with `p * p <= limit` and `table[p] === p` (so `p` is prime), visit `p * p`, `p * p + p`, ... and whenever `table[m] === m`, set `table[m] = p`. The first prime to reach a number is its smallest.
- **Input:** `limit`, a whole number.
- **Output:** an array of `limit + 1` whole numbers.
- **Constraints:** `0 <= limit <= 1000000`.
- **Example:**

  ```text
  Input:  smallestPrimeFactorTable(10)
  Output: [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2]
  Input:  smallestPrimeFactorTable(1)
  Output: [0, 1]
  Input:  smallestPrimeFactorTable(0)
  Output: [0]
  ```

- **Explanation:** In the table for 10, slot 4 holds 2 (written when `p = 2`), slot 9 holds 3 (written when `p = 3`), and the primes 2, 3, 5 and 7 hold themselves. In a bigger table, 12 is reached first by `p = 2` and again by `p = 3`; the check `table[m] === m` keeps the 2, because the smallest prime must win.
- **Hints:**
  - **Hint 1:** How do you tell, looking only at the table, that `p` is a prime and not yet crossed out?
  - **Hint 2:** Fill the table with a loop and `push(number)`. A slot is "unclaimed" while it still equals its own index.
  - **Hint 3:** For `p` from 2 while `p * p <= limit`: if `table[p] === p`, then for `m` from `p * p` in steps of `p`: if `table[m] === m`, set `table[m] = p`.
- **Starter code:**

  ```js
  function smallestPrimeFactorTable(limit) {
    // TODO: return an array where table[i] is the smallest prime factor of i
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Factorize with the Table

- **Difficulty:** Medium
- **Concepts:** fast factorization from a precomputed table
- **Problem description:** With the table of Problem 42 in hand, a number can be factorized without any trial division: read `table[n]` (its smallest prime factor), record it, replace `n` by `n / table[n]`, and repeat until `n` reaches 1. Write `factorizeWithTable` so that it returns the prime factors of `n` in increasing order, with repeats. The work is one table read per prime factor, not a search. This is how programs factorize many numbers quickly.
- **Input:** `n`, a positive whole number; `table`, the smallest-prime-factor table with `table.length > n`.
- **Output:** an array of the prime factors of `n` in increasing order (empty for `n = 1`).
- **Constraints:** `1 <= n <= 1000000`, `table[i]` is the smallest prime factor of `i` for `i >= 2`.
- **Example:**

  ```text
  Input:  factorizeWithTable(8, [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2])
  Output: [2, 2, 2]
  Input:  factorizeWithTable(9, [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2])
  Output: [3, 3]
  Input:  factorizeWithTable(7, [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2])
  Output: [7]
  Input:  factorizeWithTable(1, [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2])
  Output: []
  ```

- **Explanation:** For 8, `table[8]` is 2, then `n` becomes 4, `table[4]` is 2, `n` becomes 2, `table[2]` is 2, and `n` becomes 1: three 2s. For 9 the table gives 3 twice. For the prime 7 the table gives 7, and the number 1 stops the loop at once.
- **Hints:**
  - **Hint 1:** What does `table[n]` tell you, and why is it always prime?
  - **Hint 2:** After recording `table[n]`, what is left to factorize?
  - **Hint 3:** While `rest > 1`: `p = table[rest]`; push `p`; `rest = rest / p`. Return the array.
- **Starter code:**

  ```js
  function factorizeWithTable(n, table) {
    // TODO: use the smallest-prime-factor table to list the prime factors of n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Multiples of Either

- **Difficulty:** Medium
- **Concepts:** counting with the LCM instead of a loop
- **Problem description:** Write `countDivisibleByEither` so that it returns how many numbers from 1 to `limit` are divisible by `a` or by `b` (or both). A loop over a trillion numbers is out of the question, so count with formulas: there are `Math.floor(limit / a)` multiples of `a` and `Math.floor(limit / b)` multiples of `b`. Numbers divisible by **both** were counted twice, and they are exactly the multiples of `lcm(a, b)`, so subtract that count once.
- **Input:** `limit`, `a` and `b`, positive whole numbers.
- **Output:** the count of numbers from 1 to `limit` divisible by `a` or by `b`.
- **Constraints:** `1 <= limit <= 1000000000000`, `1 <= a, b <= 1000000`.
- **Example:**

  ```text
  Input:  countDivisibleByEither(10, 2, 3)
  Output: 7
  Input:  countDivisibleByEither(100, 3, 5)
  Output: 47
  Input:  countDivisibleByEither(20, 4, 6)
  Output: 7
  Input:  countDivisibleByEither(10, 4, 4)
  Output: 2
  ```

- **Explanation:** Up to 10, the multiples of 2 are 2, 4, 6, 8, 10 (5 of them), the multiples of 3 are 3, 6, 9 (3 of them), and 6 is in both lists: `5 + 3 - 1 = 7`. Up to 100: `33 + 20 - 6 = 47`, where 6 is the number of multiples of `lcm(3, 5) = 15`. If `a` equals `b` the three counts agree and the answer is just the count for `a`.
- **Hints:**
  - **Hint 1:** Add the two counts. Which numbers have you counted twice?
  - **Hint 2:** The numbers divisible by both `a` and `b` are the multiples of their LCM.
  - **Hint 3:** `Math.floor(limit / a) + Math.floor(limit / b) - Math.floor(limit / lcm(a, b))`.
- **Starter code:**

  ```js
  function countDivisibleByEither(limit, a, b) {
    // TODO: count the numbers from 1 to limit divisible by a or by b, without a loop over limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Amicable Pairs

- **Difficulty:** Medium
- **Concepts:** sieve-style divisor sums, comparing two methods
- **Problem description:** Two different numbers `a` and `b` are an **amicable pair** when the sum of the proper divisors of `a` is `b` and the sum of the proper divisors of `b` is `a`. The smallest pair is 220 and 284. Write `amicablePairsBelow` so that it returns every pair `[a, b]` with `a < b < limit`, ordered by `a`. Compute the divisor sums of **all** numbers at once with the sieve idea: for each `d`, add `d` to the slots `2d, 3d, 4d, ...` (the multiples of `d` that it properly divides).
- **Input:** `limit`, a whole number.
- **Output:** an array of pairs `[a, b]` with `a < b < limit`.
- **Constraints:** `2 <= limit <= 20000`.
- **Example:**

  ```text
  Input:  amicablePairsBelow(300)
  Output: [[220, 284]]
  Input:  amicablePairsBelow(200)
  Output: []
  Input:  amicablePairsBelow(1300)
  Output: [[220, 284], [1184, 1210]]
  ```

- **Explanation:** The proper divisors of 220 add up to 284 and those of 284 add up to 220, and both are below 300. Below 200 there is no such pair. By 1300 the second pair 1184 and 1210 has appeared. A perfect number is **not** listed, because it needs `a < b`.
- **Hints:**
  - **Hint 1:** Instead of finding the divisors of each number, let each `d` push itself into all its multiples. What does the slot `sums[m]` hold at the end?
  - **Hint 2:** The inner loop starts at `2 * d`, so that a number is never added to its own sum.
  - **Hint 3:** After the sums are built, for each `a` from 2: let `b = sums[a]`. If `b > a`, `b < limit` and `sums[b] === a`, push `[a, b]`.
- **Starter code:**

  ```js
  function amicablePairsBelow(limit) {
    // TODO: return every [a, b] with a < b < limit whose proper-divisor sums point at each other
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Totient by Factorization

- **Difficulty:** Medium
- **Concepts:** counting coprimes from the prime factors
- **Problem description:** Problem 40 counted the numbers from 1 to `n` that are coprime with `n` by testing each one. There is a faster way that needs only the **distinct** prime factors of `n`: start with `result = n`, and for each distinct prime `p` that divides `n`, replace `result` by `result / p * (p - 1)`. (Each prime `p` removes the fraction `1/p` of the numbers, those that are multiples of it.) Write `totientByFactors` to do this with the divide-out loop.
- **Input:** `n`, a positive whole number.
- **Output:** how many whole numbers from 1 to `n` are coprime with `n`.
- **Constraints:** `1 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  totientByFactors(10)
  Output: 4
  Input:  totientByFactors(36)
  Output: 12
  Input:  totientByFactors(97)
  Output: 96
  Input:  totientByFactors(1)
  Output: 1
  ```

- **Explanation:** `10 = 2 x 5`: start with 10, apply `p = 2` to get `10 / 2 * 1 = 5`, then `p = 5` to get `5 / 5 * 4 = 4`. `36 = 2^2 x 3^2` has the distinct primes 2 and 3: `36 / 2 * 1 = 18`, then `18 / 3 * 2 = 12`. A prime `p` gives `p - 1`. The number 1 has no primes, so the result stays 1.
- **Hints:**
  - **Hint 1:** Why should repeated copies of a prime (the 2s in 36) change the result only once?
  - **Hint 2:** Do the division `result / p` **before** the multiplication, so it is always exact.
  - **Hint 3:** Run the divide-out loop. When `d` divides `rest`, set `result = result / d * (d - 1)` and divide `d` out fully. If `rest > 1` at the end, apply the formula once more with `rest`.
- **Starter code:**

  ```js
  function totientByFactors(n) {
    // TODO: return how many numbers from 1 to n are coprime with n, using the prime factors
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: First Triangular Number with Many Divisors

- **Difficulty:** Medium
- **Concepts:** a fast divisor count inside a search loop
- **Problem description:** The triangular numbers are `1, 3, 6, 10, 15, 21, 28, ...`, where the `k`-th is `1 + 2 + ... + k = k * (k + 1) / 2`. Write `firstTriangularWithDivisors` so that it returns the first triangular number that has **more than** `minDivisors` divisors. Counting the divisors of each candidate with a loop up to the number itself would be far too slow; use the factorization method of Problem 36.
- **Input:** `minDivisors`, a positive whole number.
- **Output:** the smallest triangular number with more than `minDivisors` divisors.
- **Constraints:** `1 <= minDivisors <= 500`.
- **Example:**

  ```text
  Input:  firstTriangularWithDivisors(5)
  Output: 28
  Input:  firstTriangularWithDivisors(1)
  Output: 3
  Input:  firstTriangularWithDivisors(3)
  Output: 6
  Input:  firstTriangularWithDivisors(100)
  Output: 73920
  ```

- **Explanation:** The triangular numbers 1, 3, 6, 10, 15, 21 have 1, 2, 4, 4, 4 and 4 divisors, and 28 is the first with 6, which is more than 5. For `minDivisors = 1`, the number 1 has only one divisor, so the answer is 3 (two divisors). The answer for 100 is 73,920, which has 112 divisors.
- **Hints:**
  - **Hint 1:** You do not know how many candidates you will need. Which loop fits?
  - **Hint 2:** Compute each triangular number from `k`, and count its divisors with the exponent formula, not by trying every number.
  - **Hint 3:** `k = 1`; loop: `triangular = k * (k + 1) / 2`; if `divisorCount(triangular) > minDivisors` return it; `k = k + 1`.
- **Starter code:**

  ```js
  function firstTriangularWithDivisors(minDivisors) {
    // TODO: return the first triangular number with more than minDivisors divisors
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Perfect Power Test

- **Difficulty:** Medium
- **Concepts:** the GCD of the exponents, combining factorization and GCD
- **Problem description:** A number is a **perfect power** if `n = a^k` for whole numbers `a >= 2` and `k >= 2` (like `64 = 2^6 = 8^2 = 4^3`). In the prime factorization of `a^k` every exponent is a multiple of `k`, so `n` is a perfect power exactly when the **GCD of all its exponents is at least 2**. Write `isPerfectPower` that factorizes `n`, keeps a running GCD of the exponents, and tests it.
- **Input:** `n`, a whole number of at least 2.
- **Output:** `true` if `n` is a perfect power, otherwise `false`.
- **Constraints:** `2 <= n <= 1000000000000`.
- **Example:**

  ```text
  Input:  isPerfectPower(64)
  Output: true
  Input:  isPerfectPower(72)
  Output: false
  Input:  isPerfectPower(36)
  Output: true
  Input:  isPerfectPower(2)
  Output: false
  ```

- **Explanation:** `64 = 2^6`, one exponent 6, so the GCD is 6. `72 = 2^3 x 3^2`: `gcd(3, 2) = 1`, so no common power exists. `36 = 2^2 x 3^2` is `6^2`: the exponents' GCD is 2. A prime has the exponent 1, so it is never a perfect power.
- **Hints:**
  - **Hint 1:** If `n = a^k`, what do all the exponents in the factorization of `n` have in common?
  - **Hint 2:** Keep a running GCD that starts at 0 (`gcd(0, e) = e`) and absorbs each exponent. Do not forget the leftover prime, whose exponent is 1.
  - **Hint 3:** Run the divide-out loop with an `exponent` counter; when it is above 0 set `g = gcd(g, exponent)`. If `rest > 1` at the end, set `g = gcd(g, 1)`. Return `g >= 2`.
- **Starter code:**

  ```js
  function isPerfectPower(n) {
    // TODO: return true when n = a^k for whole numbers a >= 2 and k >= 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Seats Around the Table

- **Difficulty:** Medium
- **Concepts:** simulation versus the GCD formula, an array of booleans
- **Problem description:** `seatCount` seats stand in a circle, numbered `0` to `seatCount - 1`. A game starts at seat 0, and each move goes `step` seats forward, wrapping around: `seat = (seat + step) % seatCount`. The game ends when the walk comes back to seat 0. Write `seatsVisited` so that it returns how many **different** seats were visited, seat 0 included. First simulate the walk with an array of booleans that marks visited seats. Then look for the pattern: the answer is `seatCount / gcd(seatCount, step)`.
- **Input:** `seatCount`, the number of seats; `step`, how many seats each move goes forward.
- **Output:** the number of different seats visited before the walk returns to seat 0.
- **Constraints:** `1 <= seatCount <= 100000`, `1 <= step <= 100000`.
- **Example:**

  ```text
  Input:  seatsVisited(10, 4)
  Output: 5
  Input:  seatsVisited(7, 3)
  Output: 7
  Input:  seatsVisited(12, 8)
  Output: 3
  Input:  seatsVisited(5, 5)
  Output: 1
  ```

- **Explanation:** With 10 seats and step 4 the walk is 0, 4, 8, 2, 6, then back to 0: five seats. With 7 seats and step 3 every seat is reached (7 and 3 are coprime). With 12 seats and step 8 the walk is 0, 8, 4 and then 0 again. With step 5 on 5 seats the walk returns to seat 0 at once, so only seat 0 is visited.
- **Hints:**
  - **Hint 1:** How do you know the walk has come back to where it started? What does a visited seat look like in your array?
  - **Hint 2:** Mark a seat visited, count it, then move. Stop when you arrive at a seat that is already marked.
  - **Hint 3:** `visited` has `seatCount` slots, all `false`; while `!visited[seat]`: mark it, add 1 to the count, and set `seat = (seat + step) % seatCount`.
- **Starter code:**

  ```js
  function seatsVisited(seatCount, step) {
    // TODO: return how many different seats the walk from seat 0 visits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Perfect Numbers from Mersenne Primes

- **Difficulty:** Medium
- **Concepts:** generating perfect numbers, prime tests on large values
- **Problem description:** Euclid discovered that if `2^p - 1` is prime (a **Mersenne prime**), then `2^(p - 1) * (2^p - 1)` is a perfect number. For `p = 2`: `2^2 - 1 = 3` is prime, so `2 * 3 = 6` is perfect. Write `perfectNumbersFromMersenne` so that it tries `p = 2, 3, 4, ...`, tests `2^p - 1` for primality, and returns the first `count` perfect numbers this way, in increasing order. Check your answers with the divisor-sum idea from Problem 25.
- **Input:** `count`, how many perfect numbers to return.
- **Output:** an array of the first `count` perfect numbers.
- **Constraints:** `1 <= count <= 5`.
- **Example:**

  ```text
  Input:  perfectNumbersFromMersenne(1)
  Output: [6]
  Input:  perfectNumbersFromMersenne(3)
  Output: [6, 28, 496]
  Input:  perfectNumbersFromMersenne(5)
  Output: [6, 28, 496, 8128, 33550336]
  ```

- **Explanation:** `p = 2, 3, 5, 7, 13` give the Mersenne primes 3, 7, 31, 127 and 8191. For `p = 3`: `2^2 * 7 = 28`. The exponent `p = 4` fails because `2^4 - 1 = 15 = 3 x 5`, and `p = 11` fails because `2047 = 23 x 89`. Not every `p` works, even when `p` itself is prime.
- **Hints:**
  - **Hint 1:** What do you compute for each `p`, and what must be true before you build a perfect number from it?
  - **Hint 2:** `2 ** p` gives the power. Reuse your square-root prime test for `2 ** p - 1` (the biggest value you will test is 8191).
  - **Hint 3:** `p = 2`; while the result list is shorter than `count`: if `isPrime(2 ** p - 1)`, push `2 ** (p - 1) * (2 ** p - 1)`; then `p = p + 1`.
- **Starter code:**

  ```js
  function perfectNumbersFromMersenne(count) {
    // TODO: return the first count perfect numbers, built from Mersenne primes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can test divisibility with `%` and use the digit-sum rule for 3 and the last-two-digits rule for 4.
- [ ] I can list factors and factor pairs, and say why the search stops at the square root.
- [ ] I can write a prime test with `d * d <= n` that is right for 0, 1, 2 and squares of primes.
- [ ] I can factorize a number into primes and keep the leftover prime.
- [ ] I can write Euclid's algorithm, trace it, and explain why `gcd(a, b) = gcd(b, a % b)`.
- [ ] I can compute the LCM from the GCD, dividing first, and use it for schedules and fractions.
- [ ] I can classify a number as perfect, abundant or deficient.
- [ ] I can build the Sieve of Eratosthenes and say why it starts at `p * p`.
- [ ] I can count steps for two methods and say which one grows faster.
- [ ] I can state the time and space cost of trial division, Euclid's algorithm and the sieve.

## Solutions and Explanations

### Solution 01: Divisible or Not

```js
const assert = require('node:assert/strict');

function isDivisibleBy(n, d) {
  return n % d === 0;
}

assert.equal(isDivisibleBy(24, 6), true);
assert.equal(isDivisibleBy(25, 6), false);
assert.equal(isDivisibleBy(0, 7), true); // edge case: zero items leave nothing over
assert.equal(isDivisibleBy(1000000000, 8), true); // additional test: 10^9 = 8 x 125000000
console.log('Solution 01: all tests passed');
```

**Approach:** `n % d` is the number of items left over after filling boxes of size `d`. The fit is exact exactly when that leftover is 0, and a comparison already produces `true` or `false`, so the function returns the comparison directly. There is no need for an `if` that returns `true` or `false`.

**Dry run:** the call `isDivisibleBy(25, 6)`.

| Step | `n` | `d` | `n % d` | `n % d === 0` |
|---|---|---|---|---|
| start | 25 | 6 | (not yet worked out) | |
| after `%` | 25 | 6 | 1 | |
| after `===` | 25 | 6 | 1 | `false` |

**Time complexity:** O(1). One remainder and one comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `n = 0` gives `0 % d = 0`, so 0 is divisible by every `d`. `d = 1` always gives `true`. `d = 0` would give `NaN`, which is why the constraints rule it out.

**Additional test:** `isDivisibleBy(1000000000, 8)` returns `true` (also asserted in the code above).

### Solution 02: The Digit-Sum Rule for Three

```js
const assert = require('node:assert/strict');

function divisibleByThreeRule(n) {
  let digitSum = 0;
  let rest = n;
  while (rest > 0) {
    digitSum = digitSum + (rest % 10);
    rest = Math.floor(rest / 10);
  }
  return digitSum % 3 === 0;
}

assert.equal(divisibleByThreeRule(4707), true);
assert.equal(divisibleByThreeRule(4705), false);
assert.equal(divisibleByThreeRule(0), true); // edge case: the loop never runs, the sum is 0
assert.equal(divisibleByThreeRule(999999999), true); // additional test: digit sum 81
console.log('Solution 02: all tests passed');
```

**Approach:** This is the digit-sum loop from the digit-manipulation topic. A working copy `rest` is peeled digit by digit (read with `% 10`, then drop with `Math.floor`), and the digits go into `digitSum`. Because every place value is one more than a multiple of 3, the sum of the digits leaves the same remainder as the number itself, so testing the small sum is enough.

**Dry run:** the call `divisibleByThreeRule(4707)`.

| Check | `rest` | `rest > 0`? | digit | `digitSum` after | `rest` after |
|---|---|---|---|---|---|
| 1 | 4707 | true | 7 | 7 | 470 |
| 2 | 470 | true | 0 | 7 | 47 |
| 3 | 47 | true | 7 | 14 | 4 |
| 4 | 4 | true | 4 | 18 | 0 |
| 5 | 0 | false | (skipped) | 18 | 0 |

After the loop, `18 % 3 === 0` is `true`.

**Time complexity:** O(d), where d is the number of digits of `n` (about `log10(n)`).

**Space complexity:** O(1) auxiliary. Two boxes, `digitSum` and `rest`.

**Edge cases:** `0` skips the loop, and a sum of 0 is divisible by 3, which is correct. The same code with `% 9` gives the rule for 9.

**Additional test:** `divisibleByThreeRule(999999999)` returns `true` (also asserted in the code above).

### Solution 03: The Last-Two-Digits Rule for Four

```js
const assert = require('node:assert/strict');

function divisibleByFourRule(n) {
  const lastTwoDigits = n % 100;
  return lastTwoDigits % 4 === 0;
}

assert.equal(divisibleByFourRule(7316), true);
assert.equal(divisibleByFourRule(7314), false);
assert.equal(divisibleByFourRule(8), true); // edge case: only one digit
assert.equal(divisibleByFourRule(100), true); // the last two digits are 00
assert.equal(divisibleByFourRule(1000000002), false); // additional test: 02 leaves remainder 2
console.log('Solution 03: all tests passed');
```

**Approach:** Write `n = 100 * hundreds + lastTwoDigits`. Since `100 = 4 x 25`, the part `100 * hundreds` is always a whole number of fours, so `n` is divisible by 4 exactly when `lastTwoDigits` is. `n % 100` produces those two digits as a number, and a second `%` tests that small number.

**Dry run:** the call `divisibleByFourRule(7314)`.

| Step | `n` | `lastTwoDigits` | `lastTwoDigits % 4` |
|---|---|---|---|
| start | 7314 | (not yet set) | |
| after `n % 100` | 7314 | 14 | |
| after `% 4` | 7314 | 14 | 2 |

The remainder 2 is not 0, so the function returns `false`.

**Time complexity:** O(1). Two remainders, whatever the size of `n`.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A number below 100 is its own "last two digits" (`8 % 100` is 8). `100` gives `0`, which is divisible. A zero in the tens place, as in `1000000002`, leaves just the single digit 2.

**Additional test:** `divisibleByFourRule(1000000002)` returns `false` (also asserted in the code above).

### Solution 04: List the Factors

```js
const assert = require('node:assert/strict');

function listFactors(n) {
  const factors = [];
  for (let d = 1; d <= n; d++) {
    if (n % d === 0) {
      factors.push(d);
    }
  }
  return factors;
}

assert.deepEqual(listFactors(30), [1, 2, 3, 5, 6, 10, 15, 30]);
assert.deepEqual(listFactors(13), [1, 13]);
assert.deepEqual(listFactors(1), [1]); // edge case: 1 has a single factor
assert.equal(listFactors(10000).length, 25); // additional test: 10000 = 2^4 x 5^4 has 5 x 5 factors
console.log('Solution 04: all tests passed');
```

**Approach:** Every factor is between 1 and `n`, so the loop tries every candidate in that range and uses the divisibility test from Problem 01. Passing candidates are pushed in the order they are found, which is increasing order. The upper bound `d <= n` includes `n`, a factor of itself.

**Dry run:** the call `listFactors(6)`.

| Trip | `d` | `6 % d` | divides? | `factors` after |
|---|---|---|---|---|
| 1 | 1 | 0 | yes | `[1]` |
| 2 | 2 | 0 | yes | `[1, 2]` |
| 3 | 3 | 0 | yes | `[1, 2, 3]` |
| 4 | 4 | 2 | no | `[1, 2, 3]` |
| 5 | 5 | 1 | no | `[1, 2, 3]` |
| 6 | 6 | 0 | yes | `[1, 2, 3, 6]` |

**Time complexity:** O(n). One remainder per candidate. Problem 12 brings this down to about the square root.

**Space complexity:** O(k) for the result, where k is the number of factors; O(1) auxiliary beyond it.

**Edge cases:** `1` gives `[1]` (the loop runs once and 1 divides 1). A prime gives exactly two numbers.

**Additional test:** `listFactors(10000).length` is `25` (also asserted in the code above).

### Solution 05: Sum of the Proper Divisors

```js
const assert = require('node:assert/strict');

function sumOfProperDivisors(n) {
  let total = 0;
  for (let d = 1; d < n; d++) {
    if (n % d === 0) {
      total = total + d;
    }
  }
  return total;
}

assert.equal(sumOfProperDivisors(12), 16);
assert.equal(sumOfProperDivisors(13), 1);
assert.equal(sumOfProperDivisors(1), 0); // edge case: the loop never runs
assert.equal(sumOfProperDivisors(28), 28); // 28 is perfect
assert.equal(sumOfProperDivisors(10000), 14211); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The loop is the factor search of Problem 04 with two changes: it collects a total instead of an array, and it stops at `d < n` so that `n` itself is never added. `total` starts at 0, meaning "nothing added yet".

**Dry run:** the call `sumOfProperDivisors(8)`.

| Trip | `d` | `8 % d` | divides? | `total` after |
|---|---|---|---|---|
| 1 | 1 | 0 | yes | 1 |
| 2 | 2 | 0 | yes | 3 |
| 3 | 3 | 2 | no | 3 |
| 4 | 4 | 0 | yes | 7 |
| 5 | 5 | 3 | no | 7 |
| 6 | 6 | 2 | no | 7 |
| 7 | 7 | 1 | no | 7 |

The function returns 7, so 8 is a little short of its own value (a "deficient" number).

**Time complexity:** O(n). One remainder per candidate below `n`.

**Space complexity:** O(1) auxiliary. One total.

**Edge cases:** `1` returns 0 because the loop does not run. A prime returns 1. If the loop used `d <= n`, every answer would be too big by `n`.

**Additional test:** `sumOfProperDivisors(10000)` returns `14211` (also asserted in the code above).

### Solution 06: Prime the Slow Way

```js
const assert = require('node:assert/strict');

function isPrimeSlow(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d < n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

assert.equal(isPrimeSlow(13), true);
assert.equal(isPrimeSlow(15), false);
assert.equal(isPrimeSlow(1), false); // edge case: 1 is not prime
assert.equal(isPrimeSlow(0), false);
assert.equal(isPrimeSlow(2), true); // the smallest prime: the loop has no candidates
assert.equal(isPrimeSlow(9973), true); // additional test: the largest prime below 10000
console.log('Solution 06: all tests passed');
```

**Approach:** Numbers below 2 are answered first, because no loop can describe them. For `n >= 2`, one divisor between 2 and `n - 1` proves `n` is composite, so the function returns `false` at once. If the loop finishes without a hit, there is no such divisor and the number is prime.

**Dry run:** the call `isPrimeSlow(7)`.

| Trip | `d` | `d < 7`? | `7 % d` | hit? |
|---|---|---|---|---|
| 1 | 2 | yes | 1 | no |
| 2 | 3 | yes | 1 | no |
| 3 | 4 | yes | 3 | no |
| 4 | 5 | yes | 2 | no |
| 5 | 6 | yes | 1 | no |
| 6 | 7 | no | | loop ends, return `true` |

**Time complexity:** O(n) in the worst case (a prime), because every `d` below `n` is tried. A composite exits as soon as its smallest factor is reached.

**Space complexity:** O(1) auxiliary. One loop variable.

**Edge cases:** `0` and `1` return `false` before the loop. `2` skips the loop (no candidate below 2) and returns `true`.

**Additional test:** `isPrimeSlow(9973)` returns `true` (also asserted in the code above).

### Solution 07: Smallest Factor Above One

```js
const assert = require('node:assert/strict');

function smallestFactorAbove1(n) {
  for (let d = 2; d < n; d++) {
    if (n % d === 0) {
      return d;
    }
  }
  return n;
}

assert.equal(smallestFactorAbove1(15), 3);
assert.equal(smallestFactorAbove1(49), 7);
assert.equal(smallestFactorAbove1(13), 13);
assert.equal(smallestFactorAbove1(2), 2); // edge case: the smallest allowed input
assert.equal(smallestFactorAbove1(64), 2);
assert.equal(smallestFactorAbove1(999983), 999983); // additional test: a large prime
console.log('Solution 07: all tests passed');
```

**Approach:** Try the candidates in increasing order, and return the first one that divides `n`. Because candidates are tried from the smallest up, the first hit is the smallest, and it must be prime (if it had a smaller factor, that factor would divide `n` too and would have been found first). If the loop ends with no hit, `n` has no factor below itself and is prime, so `n` is returned.

**Dry run:** the call `smallestFactorAbove1(49)`.

| Trip | `d` | `49 % d` | hit? |
|---|---|---|---|
| 1 | 2 | 1 | no |
| 2 | 3 | 1 | no |
| 3 | 4 | 1 | no |
| 4 | 5 | 4 | no |
| 5 | 6 | 1 | no |
| 6 | 7 | 0 | yes, return 7 |

**Time complexity:** O(s) where s is the answer (the smallest factor): it returns after s - 1 trips. For a prime that is O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `2` skips the loop and returns 2. A prime returns itself. A power of two returns 2 on the first trip.

**Additional test:** `smallestFactorAbove1(999983)` returns `999983` (also asserted in the code above).

### Solution 08: GCD by Counting Down

```js
const assert = require('node:assert/strict');

function gcdByCountdown(a, b) {
  const smaller = Math.min(a, b);
  for (let d = smaller; d > 1; d--) {
    if (a % d === 0 && b % d === 0) {
      return d;
    }
  }
  return 1;
}

assert.equal(gcdByCountdown(12, 18), 6);
assert.equal(gcdByCountdown(7, 13), 1);
assert.equal(gcdByCountdown(20, 20), 20);
assert.equal(gcdByCountdown(1, 99), 1); // edge case: 1 divides everything
assert.equal(gcdByCountdown(100000, 99999), 1); // additional test: about 100000 trips
console.log('Solution 08: all tests passed');
```

**Approach:** A common divisor cannot be larger than the smaller number, so counting down from `Math.min(a, b)` meets the biggest candidate first, and the first number dividing both is the greatest. The loop stops above 1 because 1 divides everything, so reaching the end means the answer is 1.

**Dry run:** the call `gcdByCountdown(12, 18)`.

| Trip | `d` | `12 % d` | `18 % d` | both 0? |
|---|---|---|---|---|
| 1 | 12 | 0 | 6 | no |
| 2 | 11 | 1 | 7 | no |
| 3 | 10 | 2 | 8 | no |
| 4 | 9 | 3 | 0 | no |
| 5 | 8 | 4 | 2 | no |
| 6 | 7 | 5 | 4 | no |
| 7 | 6 | 0 | 0 | yes, return 6 |

**Time complexity:** O(min(a, b)) in the worst case (when the GCD is 1). Problem 19 compares this with Euclid's algorithm.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers return at the first trip. If either number is 1, the loop does not run and the answer is 1.

**Additional test:** `gcdByCountdown(100000, 99999)` returns `1` (also asserted in the code above), after about 100,000 trips.

### Solution 09: LCM by Counting Up

```js
const assert = require('node:assert/strict');

function lcmByCountUp(a, b) {
  const larger = Math.max(a, b);
  const smaller = Math.min(a, b);
  let multiple = larger;
  while (multiple % smaller !== 0) {
    multiple = multiple + larger;
  }
  return multiple;
}

assert.equal(lcmByCountUp(4, 6), 12);
assert.equal(lcmByCountUp(5, 7), 35);
assert.equal(lcmByCountUp(6, 6), 6);
assert.equal(lcmByCountUp(3, 12), 12); // edge case: one number divides the other
assert.equal(lcmByCountUp(997, 991), 988027); // additional test: two primes, so the LCM is the product
console.log('Solution 09: all tests passed');
```

**Approach:** A common multiple must itself be a multiple of the larger number, so only the larger number's multiples need testing: `larger`, `2 * larger`, `3 * larger`, ... The first one that the smaller number divides is the least common multiple. Stepping by adding `larger` visits those multiples in order.

**Dry run:** the call `lcmByCountUp(4, 6)`.

| Check | `multiple` | `multiple % 4` | `!== 0`? | action |
|---|---|---|---|---|
| 1 | 6 | 2 | yes | add 6 |
| 2 | 12 | 0 | no | stop, return 12 |

**Time complexity:** O(s) trips, where s is the smaller number: among the first `s` multiples of the larger number, the `s`-th is certainly divisible by `s`. In the worst case (coprime inputs) it takes exactly `s` trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers stop at the first check. If the smaller divides the larger, the answer is the larger. If the numbers share no factor, the answer is their product.

**Additional test:** `lcmByCountUp(997, 991)` returns `988027` (also asserted in the code above).

### Solution 10: Round Up to a Multiple

```js
const assert = require('node:assert/strict');

function roundUpToMultiple(n, d) {
  const leftover = n % d;
  if (leftover === 0) {
    return n;
  }
  return n + (d - leftover);
}

assert.equal(roundUpToMultiple(25, 6), 30);
assert.equal(roundUpToMultiple(24, 6), 24);
assert.equal(roundUpToMultiple(0, 5), 0); // edge case: nothing to round
assert.equal(roundUpToMultiple(1, 12), 12);
assert.equal(roundUpToMultiple(1000000000, 7), 1000000001); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** `leftover` is how many eggs sit loose in the last carton. If it is 0 the order already fills whole cartons. Otherwise the last carton needs `d - leftover` more eggs to be full, so that amount is added to `n`.

**Dry run:** the call `roundUpToMultiple(25, 6)`.

| Step | `n` | `d` | `leftover` | result |
|---|---|---|---|---|
| start | 25 | 6 | (not yet set) | |
| after `n % d` | 25 | 6 | 1 | |
| leftover is not 0 | 25 | 6 | 1 | `25 + (6 - 1) = 30` |

**Time complexity:** O(1). One remainder, one subtraction and one addition.

**Space complexity:** O(1) auxiliary. One box.

**Edge cases:** `n = 0` gives leftover 0 and returns 0. `d = 1` always returns `n`. A value just above a multiple (like 25 for cartons of 6) jumps to the next multiple.

**Additional test:** `roundUpToMultiple(1000000000, 7)` returns `1000000001` (also asserted in the code above).

### Solution 11: Coprime by Scanning

```js
const assert = require('node:assert/strict');

function areCoprimeSlow(a, b) {
  const smaller = Math.min(a, b);
  for (let d = 2; d <= smaller; d++) {
    if (a % d === 0 && b % d === 0) {
      return false;
    }
  }
  return true;
}

assert.equal(areCoprimeSlow(8, 15), true);
assert.equal(areCoprimeSlow(12, 18), false);
assert.equal(areCoprimeSlow(1, 9), true); // edge case: 1 shares nothing above 1
assert.equal(areCoprimeSlow(7, 7), false);
assert.equal(areCoprimeSlow(1, 1), true);
assert.equal(areCoprimeSlow(100000, 99999), true); // additional test: neighbours are always coprime
console.log('Solution 11: all tests passed');
```

**Approach:** A shared factor above 1 must divide both numbers and cannot exceed the smaller one, so scanning `d` from 2 to the smaller number covers every possibility. The first `d` that divides both proves the numbers are not coprime. Finishing the scan with no hit proves they are. The upper bound is `<=` because a number can itself be the shared factor (7 and 7).

**Dry run:** the call `areCoprimeSlow(8, 15)`.

| Trip | `d` | `8 % d` | `15 % d` | both 0? |
|---|---|---|---|---|
| 1 | 2 | 0 | 1 | no |
| 2 | 3 | 2 | 0 | no |
| 3 | 4 | 0 | 3 | no |
| 4 | 5 | 3 | 0 | no |
| 5 | 6 | 2 | 3 | no |
| 6 | 7 | 1 | 1 | no |
| 7 | 8 | 0 | 7 | no, so return `true` |

**Time complexity:** O(min(a, b)). One pair of remainders per candidate.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If either number is 1 the loop does not run (or finds nothing), so the answer is `true`. Equal numbers above 1 are never coprime.

**Additional test:** `areCoprimeSlow(100000, 99999)` returns `true` (also asserted in the code above). Neighbouring numbers are always coprime.

### Solution 12: Factor Pairs

```js
const assert = require('node:assert/strict');

function factorPairs(n) {
  const pairs = [];
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      pairs.push([small, n / small]);
    }
  }
  return pairs;
}

assert.deepEqual(factorPairs(30), [[1, 30], [2, 15], [3, 10], [5, 6]]);
assert.deepEqual(factorPairs(36), [[1, 36], [2, 18], [3, 12], [4, 9], [6, 6]]);
assert.deepEqual(factorPairs(1), [[1, 1]]); // edge case: one pair, both members equal
assert.deepEqual(factorPairs(13), [[1, 13]]);
assert.deepEqual(factorPairs(999999937), [[1, 999999937]]); // additional test: a large prime, about 31600 trips
console.log('Solution 12: all tests passed');
```

**Approach:** If `small` divides `n`, then `n / small` divides it too, and the two multiply to `n`. In every pair, the smaller member is at most `sqrt(n)`, because two members above the square root would multiply to more than `n`. So the loop tries only `small` values with `small * small <= n`, and each hit yields a whole pair. For a perfect square the last pair has equal members and is stored once.

**Dry run:** the call `factorPairs(30)`.

| Trip | `small` | `small * small <= 30`? | `30 % small` | `pairs` after |
|---|---|---|---|---|
| 1 | 1 | 1, yes | 0 | `[[1, 30]]` |
| 2 | 2 | 4, yes | 0 | `[[1, 30], [2, 15]]` |
| 3 | 3 | 9, yes | 0 | adds `[3, 10]` |
| 4 | 4 | 16, yes | 2 | unchanged |
| 5 | 5 | 25, yes | 0 | adds `[5, 6]` |
| 6 | 6 | 36, no | | loop ends |

**Time complexity:** O(sqrt(n)). The loop runs about `sqrt(n)` trips, against `n` trips for Problem 04.

**Space complexity:** O(k) for the result (k pairs); O(1) auxiliary.

**Edge cases:** `n = 1` gives `[[1, 1]]`. A prime gives only `[1, n]`. A perfect square ends with a pair whose members are equal.

**Additional test:** `factorPairs(999999937)` returns `[[1, 999999937]]` (also asserted in the code above), after only about 31,600 trips instead of a billion.

### Solution 13: Prime Test to the Square Root

```js
const assert = require('node:assert/strict');

function isPrime(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

assert.equal(isPrime(97), true);
assert.equal(isPrime(91), false);
assert.equal(isPrime(1), false); // edge case: 1 is not prime
assert.equal(isPrime(0), false);
assert.equal(isPrime(2), true);
assert.equal(isPrime(49), false); // the boundary: 7 * 7 === 49
assert.equal(isPrime(999999937), true); // additional test: the largest prime below 10^9
console.log('Solution 13: all tests passed');
```

**Approach:** Numbers below 2 are answered first. For the rest, a composite `n` has a factor pair whose smaller member is at most `sqrt(n)`, so trying `d` while `d * d <= n` finds it if it exists. The `<=` matters: for `n = 49` the only factor to find is 7, and `7 * 7 <= 49` must still be true. Reaching the end of the loop means no divisor exists.

**Dry run:** the call `isPrime(49)`.

| Trip | `d` | `d * d <= 49`? | `49 % d` | hit? |
|---|---|---|---|---|
| 1 | 2 | 4, yes | 1 | no |
| 2 | 3 | 9, yes | 1 | no |
| 3 | 4 | 16, yes | 1 | no |
| 4 | 5 | 25, yes | 4 | no |
| 5 | 6 | 36, yes | 1 | no |
| 6 | 7 | 49, yes | 0 | yes, return `false` |

**Time complexity:** O(sqrt(n)) in the worst case (a prime). For `n` near a billion that is about 31,600 trips, against a billion for the slow test of Problem 06.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` and `1` return `false` before the loop, `2` and `3` skip the loop and return `true`, and `4` is caught at `d = 2`.

**Additional test:** `isPrime(999999937)` returns `true` (also asserted in the code above).

### Solution 14: Spot the Boundary Bug

```js
const assert = require('node:assert/strict');

function isPrimeShortLoop(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d < n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function isPrimeCorrect(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function boundaryBugVictims(limit) {
  const victims = [];
  for (let n = 2; n <= limit; n++) {
    if (isPrimeShortLoop(n) !== isPrimeCorrect(n)) {
      victims.push(n);
    }
  }
  return victims;
}

assert.deepEqual(boundaryBugVictims(30), [4, 9, 25]);
assert.deepEqual(boundaryBugVictims(3), []); // edge case: no victims yet
assert.deepEqual(boundaryBugVictims(60), [4, 9, 25, 49]);
const upToTenThousand = boundaryBugVictims(10000);
assert.equal(upToTenThousand.length, 25); // additional test: one square for each of the 25 primes below 100
assert.equal(upToTenThousand[24], 9409); // the last one is 97 * 97
console.log('Solution 14: all tests passed');
```

**Approach:** Put the broken and the correct test side by side and compare them for every `n`. The comparison `!==` is `true` when exactly one test says "prime". The broken loop runs while `d * d < n`, so it skips the trip where `d * d` equals `n`. The only numbers harmed are those whose smallest factor is their own square root, the squares of primes. That is why the answer is `[4, 9, 25, 49, ...]`.

**Dry run:** the call `boundaryBugVictims(9)`.

| `n` | broken test | correct test | differ? | `victims` after |
|---|---|---|---|---|
| 2 | `true` | `true` | no | `[]` |
| 3 | `true` | `true` | no | `[]` |
| 4 | `true` (`2 * 2 < 4` is false) | `false` (2 divides 4) | yes | `[4]` |
| 5 | `true` | `true` | no | `[4]` |
| 6 | `false` | `false` | no | `[4]` |
| 7 | `true` | `true` | no | `[4]` |
| 8 | `false` | `false` | no | `[4]` |
| 9 | `true` (`3 * 3 < 9` is false) | `false` (3 divides 9) | yes | `[4, 9]` |

**Time complexity:** O(limit x sqrt(limit)). Each of the `limit` numbers is tested twice with a loop of at most `sqrt(n)` trips.

**Space complexity:** O(k) for the answer (k victims); O(1) auxiliary.

**Edge cases:** For `limit` below 4 nothing is wrong yet. The disagreement is never in the other direction: the broken test never says `false` for a prime.

**Additional test:** `boundaryBugVictims(10000)` has 25 entries, the last one `9409 = 97 x 97` (also asserted in the code above).

### Solution 15: Primes in a Range

```js
const assert = require('node:assert/strict');

function isPrimeHelper(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function primesInRange(low, high) {
  const primes = [];
  for (let n = low; n <= high; n++) {
    if (isPrimeHelper(n)) {
      primes.push(n);
    }
  }
  return primes;
}

assert.deepEqual(primesInRange(10, 30), [11, 13, 17, 19, 23, 29]);
assert.deepEqual(primesInRange(0, 10), [2, 3, 5, 7]);
assert.deepEqual(primesInRange(14, 16), []); // edge case: no primes in the range
assert.deepEqual(primesInRange(2, 2), [2]); // a one-number range
assert.deepEqual(primesInRange(9970, 10000), [9973]); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The prime test is a separate helper, tested on its own, and `primesInRange` only decides which numbers to ask about. It loops from `low` to `high` with `<=` so that both ends are included, and pushes each number the helper accepts. The helper rejects 0 and 1, so ranges that start low are safe.

**Dry run:** the call `primesInRange(10, 14)`.

| `n` | `isPrimeHelper(n)` | reason | `primes` after |
|---|---|---|---|
| 10 | `false` | 2 divides it | `[]` |
| 11 | `true` | no `d` up to 3 divides it | `[11]` |
| 12 | `false` | 2 divides it | `[11]` |
| 13 | `true` | no `d` up to 3 divides it | `[11, 13]` |
| 14 | `false` | 2 divides it | `[11, 13]` |

**Time complexity:** O(m x sqrt(high)), where m is the number of values in the range (`high - low + 1`). Each value costs at most `sqrt(n)` checks. The sieve (Problem 33) is faster for a whole range.

**Space complexity:** O(k) for the primes found; O(1) auxiliary.

**Edge cases:** A range with no primes returns `[]`. `low = high = 2` returns `[2]`. A range starting at 0 must not include 0 or 1.

**Additional test:** `primesInRange(9970, 10000)` returns `[9973]` (also asserted in the code above).

### Solution 16: Next Prime

```js
const assert = require('node:assert/strict');

function isPrime(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function nextPrime(n) {
  let candidate = n + 1;
  while (!isPrime(candidate)) {
    candidate = candidate + 1;
  }
  return candidate;
}

assert.equal(nextPrime(7), 11);
assert.equal(nextPrime(13), 17);
assert.equal(nextPrime(0), 2);
assert.equal(nextPrime(1), 2); // edge case: 1 is not prime, so the answer is 2
assert.equal(nextPrime(89), 97);
assert.equal(nextPrime(999983), 1000003); // additional test: a gap of 20
console.log('Solution 16: all tests passed');
```

**Approach:** Start at `n + 1`, which makes the answer strictly greater than `n`, and walk upward while the candidate is not prime. A `while` loop fits because we do not know in advance how many numbers must be tried. The loop is guaranteed to stop, because there is always another prime ahead.

**Dry run:** the call `nextPrime(13)`.

| Check | `candidate` | `isPrime(candidate)` | action |
|---|---|---|---|
| 1 | 14 | `false` (2 divides it) | add 1 |
| 2 | 15 | `false` (3 divides it) | add 1 |
| 3 | 16 | `false` (2 divides it) | add 1 |
| 4 | 17 | `true` | stop, return 17 |

**Time complexity:** O(g x sqrt(n)), where g is the gap to the next prime. Gaps are small (the gap after 999983 is 20), so this is fast in practice.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `nextPrime(0)` and `nextPrime(1)` both return 2. A prime input (13) does not return itself.

**Additional test:** `nextPrime(999983)` returns `1000003` (also asserted in the code above).

### Solution 17: Euclid's Algorithm

```js
const assert = require('node:assert/strict');

function gcdEuclid(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

assert.equal(gcdEuclid(48, 18), 6);
assert.equal(gcdEuclid(17, 5), 1);
assert.equal(gcdEuclid(100, 100), 100); // edge case: equal numbers
assert.equal(gcdEuclid(18, 48), 6); // the first step swaps the pair
assert.equal(gcdEuclid(123456789, 987654321), 9); // additional test: big numbers, only a few steps
console.log('Solution 17: all tests passed');
```

**Approach:** The pairs `(a, b)` and `(b, a % b)` have the same common divisors: anything dividing both `a` and `b` divides the remainder, and anything dividing `b` and the remainder divides `a`. So the GCD does not change when the pair is replaced, but the numbers get smaller. When `b` reaches 0 the answer is `a`, because every number divides 0. The remainder is stored first so that `a` is still available when it is computed.

**Dry run:** the call `gcdEuclid(18, 48)`.

| Check | `a` | `b` | `rest = a % b` | pair after |
|---|---|---|---|---|
| 1 | 18 | 48 | 18 | (48, 18) |
| 2 | 48 | 18 | 12 | (18, 12) |
| 3 | 18 | 12 | 6 | (12, 6) |
| 4 | 12 | 6 | 0 | (6, 0) |
| 5 | 6 | 0 | (loop ends) | return 6 |

**Time complexity:** O(log(min(a, b))). The larger number at least halves every two trips, so even numbers near a billion need at most about 60 trips.

**Space complexity:** O(1) auxiliary. One extra box, `rest`.

**Edge cases:** Equal numbers finish in one trip. When `a < b` the first trip swaps them. If `b` is 0 the loop does not run and `a` is returned, though the constraints keep both numbers positive here.

**Additional test:** `gcdEuclid(123456789, 987654321)` returns `9` (also asserted in the code above).

### Solution 18: LCM from the GCD

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function lcmViaGcd(a, b) {
  return (a / gcd(a, b)) * b;
}

assert.equal(lcmViaGcd(12, 18), 36);
assert.equal(lcmViaGcd(4, 9), 36);
assert.equal(lcmViaGcd(7, 7), 7);
assert.equal(lcmViaGcd(1, 1), 1); // edge case: the smallest inputs
assert.equal(lcmViaGcd(1000000, 999999), 999999000000); // additional test: coprime, so the product
console.log('Solution 18: all tests passed');
```

**Approach:** Multiplying `a` and `b` counts the part they share twice, and the GCD is that shared part, so `a * b = gcd * lcm`. Solving for the LCM gives `a * b / gcd`. Dividing `a` by the GCD **first** is the same value, but the division is exact (the GCD divides `a`) and the numbers stay smaller, which matters when `a * b` is large (Mistake 6 in the lesson).

**Dry run:** the call `lcmViaGcd(12, 18)`.

| Step | value |
|---|---|
| `gcd(12, 18)` | 6 (pairs `(12, 18)`, `(18, 12)`, `(12, 6)`, `(6, 0)`) |
| `a / gcd` | `12 / 6 = 2` |
| `2 * b` | `2 * 18 = 36` |

**Time complexity:** O(log(min(a, b))), the cost of the GCD. The division and multiplication are O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Coprime inputs return the product; equal inputs return the number itself; if one number divides the other, the LCM is the larger one.

**Additional test:** `lcmViaGcd(1000000, 999999)` returns `999999000000` (also asserted in the code above).

### Solution 19: Count the Euclid Steps

```js
const assert = require('node:assert/strict');

function euclidStepCount(a, b) {
  let steps = 0;
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
    steps = steps + 1;
  }
  return steps;
}

assert.equal(euclidStepCount(48, 18), 3);
assert.equal(euclidStepCount(18, 48), 4); // the first step only swaps the pair
assert.equal(euclidStepCount(1000000, 999999), 2);
assert.equal(euclidStepCount(7, 7), 1); // edge case: one remainder, and it is 0
assert.equal(euclidStepCount(832040, 514229), 28); // additional test: consecutive Fibonacci numbers, the slowest case
console.log('Solution 19: all tests passed');
```

**Approach:** This is the loop of Problem 17 with a counter added. One trip computes one remainder, so the counter equals the number of remainders computed. Predicting `(18, 48)` first shows why the order matters: since 18 is less than 48, the first remainder is 18 itself, and the trip only exchanges the two numbers.

**Dry run:** the call `euclidStepCount(18, 48)`.

| Trip | `a` | `b` | `rest` | pair after | `steps` |
|---|---|---|---|---|---|
| 1 | 18 | 48 | 18 | (48, 18) | 1 |
| 2 | 48 | 18 | 12 | (18, 12) | 2 |
| 3 | 18 | 12 | 6 | (12, 6) | 3 |
| 4 | 12 | 6 | 0 | (6, 0) | 4 |

The check `b !== 0` then fails and the function returns 4.

**Time complexity:** O(log(min(a, b))) trips. For comparison, `gcdByCountdown(1000000, 999999)` needs 999,999 trips, and Euclid needs 2.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal numbers take one step. Inputs where one divides the other, such as `(6, 12)`, take two steps (swap, then remainder 0). Consecutive Fibonacci numbers are the worst case for their size.

**Additional test:** `euclidStepCount(832040, 514229)` returns `28` (also asserted in the code above).

### Solution 20: How Many Times Does It Divide

```js
const assert = require('node:assert/strict');

function timesItDivides(n, d) {
  let rest = n;
  let count = 0;
  while (rest % d === 0) {
    rest = rest / d;
    count = count + 1;
  }
  return count;
}

assert.equal(timesItDivides(360, 2), 3);
assert.equal(timesItDivides(360, 3), 2);
assert.equal(timesItDivides(360, 7), 0);
assert.equal(timesItDivides(1, 2), 0); // edge case: 1 is not divisible by 2
assert.equal(timesItDivides(549755813888, 2), 39); // additional test: 2^39
console.log('Solution 20: all tests passed');
```

**Approach:** Work on a copy `rest`, divide it by `d` as long as `d` divides it evenly, and count the divisions. Because `d` is at least 2, `rest` strictly shrinks, so the loop must end. The count is the exponent of `d` in the factorization of `n`. This loop sits inside the factorization of Problem 21.

**Dry run:** the call `timesItDivides(360, 2)`.

| Check | `rest` | `rest % 2` | `count` after | `rest` after |
|---|---|---|---|---|
| 1 | 360 | 0 | 1 | 180 |
| 2 | 180 | 0 | 2 | 90 |
| 3 | 90 | 0 | 3 | 45 |
| 4 | 45 | 1 | (stop) | 45 |

**Time complexity:** O(log n) trips, at most the number of times `d` fits into `n`; for `d = 2` and `n` near 10^12 that is about 40.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `d` does not divide `n` the loop body never runs and the answer is 0. `n = 1` is not divisible by any `d` of at least 2. With `d = 1` the loop would never end, which is why the constraints require `d >= 2`.

**Additional test:** `timesItDivides(549755813888, 2)` returns `39` (also asserted in the code above).

### Solution 21: Prime Factor List

```js
const assert = require('node:assert/strict');

function primeFactorList(n) {
  const factors = [];
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    while (rest % d === 0) {
      factors.push(d);
      rest = rest / d;
    }
  }
  if (rest > 1) {
    factors.push(rest);
  }
  return factors;
}

assert.deepEqual(primeFactorList(360), [2, 2, 2, 3, 3, 5]);
assert.deepEqual(primeFactorList(97), [97]);
assert.deepEqual(primeFactorList(1), []); // edge case: no prime factors
assert.deepEqual(primeFactorList(2), [2]);
assert.deepEqual(primeFactorList(600851475143), [71, 839, 1471, 6857]); // additional test: a twelve-digit number
assert.equal(primeFactorList(549755813888).length, 39); // 2^39
console.log('Solution 21: all tests passed');
```

**Approach:** The loop tries `d = 2, 3, 4, ...`. The inner `while` divides each `d` out completely, so when `d` reaches a composite number its prime parts are already gone and it can no longer divide `rest`. Every `d` that gets recorded is therefore prime. The loop stops when `d * d` exceeds `rest`, because then `rest` has no factor pair left to find. What remains is 1 or a single prime, and the final `if` records it.

**Dry run:** the call `primeFactorList(60)`.

| Step | `d` | `d * d <= rest`? | `rest % d` | Action | `rest` after | `factors` |
|---|---|---|---|---|---|---|
| 1 | 2 | 4 <= 60, yes | 0 | push 2, divide | 30 | `[2]` |
| 2 | 2 | (inner loop) | 0 | push 2, divide | 15 | `[2, 2]` |
| 3 | 2 | (inner loop) | 1 | stop; `d` becomes 3 | 15 | `[2, 2]` |
| 4 | 3 | 9 <= 15, yes | 0 | push 3, divide | 5 | `[2, 2, 3]` |
| 5 | 3 | (inner loop) | 2 | stop; `d` becomes 4 | 5 | `[2, 2, 3]` |
| 6 | 4 | 16 <= 5, no | | outer loop ends | 5 | `[2, 2, 3]` |
| 7 | | `rest > 1` | | push 5 | 5 | `[2, 2, 3, 5]` |

**Time complexity:** O(sqrt(n)) in the worst case (when `n` is prime or has a large prime factor), because `d` never goes past the square root of what remains. If `n` has many small factors it finishes much sooner.

**Space complexity:** O(k) for the returned array, where k is at most about `log2(n)`; O(1) auxiliary.

**Edge cases:** `1` returns `[]`. A prime returns itself. A power of 2 produces only 2s: the inner loop divides `rest` down to 1, so no leftover is pushed.

**Additional test:** `primeFactorList(600851475143)` returns `[71, 839, 1471, 6857]` (also asserted in the code above), after about 1,470 trips.

### Solution 22: Reduce a Fraction

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function reduceFraction(numerator, denominator) {
  const g = gcd(numerator, denominator);
  return [numerator / g, denominator / g];
}

assert.deepEqual(reduceFraction(18, 48), [3, 8]);
assert.deepEqual(reduceFraction(7, 13), [7, 13]);
assert.deepEqual(reduceFraction(0, 5), [0, 1]); // edge case: gcd(0, 5) is 5
assert.deepEqual(reduceFraction(10, 5), [2, 1]);
assert.deepEqual(reduceFraction(1000000000, 1000000000), [1, 1]);
assert.deepEqual(reduceFraction(999999999, 1000000000), [999999999, 1000000000]); // additional test: already in lowest terms
console.log('Solution 22: all tests passed');
```

**Approach:** Dividing the top and the bottom of a fraction by the same number does not change its value. Dividing by their greatest common divisor removes every shared factor, and what is left is coprime, which is the definition of lowest terms. Both divisions are exact because the GCD divides both numbers.

**Dry run:** the call `reduceFraction(18, 48)`.

| Step | value |
|---|---|
| `gcd(18, 48)` | pairs `(18, 48)`, `(48, 18)`, `(18, 12)`, `(12, 6)`, `(6, 0)`: the result is 6 |
| `numerator / g` | `18 / 6 = 3` |
| `denominator / g` | `48 / 6 = 8` |

The function returns `[3, 8]`.

**Time complexity:** O(log(min(numerator, denominator))), the cost of Euclid's loop. The divisions are O(1).

**Space complexity:** O(1) auxiliary (the returned pair is the output).

**Edge cases:** A numerator of 0 makes the GCD equal to the denominator, so the result is `[0, 1]`. Equal parts give `[1, 1]`. A fraction already in lowest terms comes back unchanged.

**Additional test:** `reduceFraction(999999999, 1000000000)` returns the same pair, because consecutive numbers are coprime (also asserted in the code above).

### Solution 23: GCD of a List

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function gcdOfList(numbers) {
  let result = 0;
  for (const number of numbers) {
    result = gcd(result, number);
  }
  return result;
}

assert.equal(gcdOfList([12, 18, 24]), 6);
assert.equal(gcdOfList([7]), 7);
assert.equal(gcdOfList([]), 0); // edge case: nothing to combine
assert.equal(gcdOfList([5, 7, 9]), 1);
assert.equal(gcdOfList([1000000000, 500000000, 250000000]), 250000000); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** The GCD of a list is the GCD of its first two numbers, combined with the third, and so on, because a number divides all of them exactly when it divides the running GCD and the next number. The running result starts at 0: `gcd(0, x)` is `x`, so the first number passes through unchanged. For an empty list the starting 0 is returned, as the problem asks.

**Dry run:** the call `gcdOfList([12, 18, 24])`.

| Step | `number` | `gcd(result, number)` | `result` after |
|---|---|---|---|
| start | | | 0 |
| 1 | 12 | `gcd(0, 12) = 12` | 12 |
| 2 | 18 | `gcd(12, 18) = 6` | 6 |
| 3 | 24 | `gcd(6, 24) = 6` | 6 |

**Time complexity:** O(m log(max)), where m is the length of the array: one Euclid run per element, and each run is logarithmic in the numbers involved.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0 and a single number returns itself. Once the running result hits 1 it stays 1, so a longer loop could stop early.

**Additional test:** `gcdOfList([1000000000, 500000000, 250000000])` returns `250000000` (also asserted in the code above).

### Solution 24: Smallest Number Divisible by 1 to n

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b;
}

function smallestMultipleUpTo(n) {
  let result = 1;
  for (let k = 2; k <= n; k++) {
    result = lcm(result, k);
  }
  return result;
}

assert.equal(smallestMultipleUpTo(10), 2520);
assert.equal(smallestMultipleUpTo(3), 6);
assert.equal(smallestMultipleUpTo(1), 1); // edge case: the loop never runs
assert.equal(smallestMultipleUpTo(6), 60);
assert.equal(smallestMultipleUpTo(20), 232792560); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** A number is divisible by all of 1 to `k` exactly when it is divisible by the LCM of 1 to `k - 1` and by `k`, so the answer for `k` is `lcm(answer for k - 1, k)`. The running result starts at 1 (the answer for `n = 1`) and absorbs one number at a time. Taking the LCM at each step, instead of multiplying everything, keeps the numbers small: the product of 1 to 20 is more than two quintillion, while the answer is 232,792,560.

**Dry run:** the call `smallestMultipleUpTo(6)`.

| `k` | `lcm(result, k)` | `result` after |
|---|---|---|
| start | | 1 |
| 2 | `lcm(1, 2) = 2` | 2 |
| 3 | `lcm(2, 3) = 6` | 6 |
| 4 | `lcm(6, 4) = 12` | 12 |
| 5 | `lcm(12, 5) = 60` | 60 |
| 6 | `lcm(60, 6) = 60` | 60 |

**Time complexity:** O(n log n) at most: n LCM calls, each logarithmic in the numbers. For `n <= 20` this is a few dozen steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` returns 1. A number that is already covered by earlier ones (6 after 2 and 3) leaves the result unchanged.

**Additional test:** `smallestMultipleUpTo(20)` returns `232792560` (also asserted in the code above).

### Solution 25: Perfect, Abundant or Deficient

```js
const assert = require('node:assert/strict');

function sumOfProperDivisors(n) {
  let total = 0;
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      const partner = n / small;
      if (small !== n) {
        total = total + small;
      }
      if (partner !== small && partner !== n) {
        total = total + partner;
      }
    }
  }
  return total;
}

function classifyDivisorSum(n) {
  const total = sumOfProperDivisors(n);
  if (total === n) {
    return 'perfect';
  }
  if (total > n) {
    return 'abundant';
  }
  return 'deficient';
}

assert.equal(classifyDivisorSum(6), 'perfect');
assert.equal(classifyDivisorSum(12), 'abundant');
assert.equal(classifyDivisorSum(8), 'deficient');
assert.equal(classifyDivisorSum(1), 'deficient'); // edge case: the sum is 0
assert.equal(classifyDivisorSum(28), 'perfect');
assert.equal(classifyDivisorSum(36), 'abundant'); // 1+2+3+4+6+9+12+18 = 55, and 6 is not added twice
assert.equal(classifyDivisorSum(9), 'deficient');
assert.equal(classifyDivisorSum(33550336), 'perfect'); // additional test: about 5800 trips
console.log('Solution 25: all tests passed');
```

**Approach:** Each hit `small` brings its partner `n / small`, so both are added. Two numbers must be left out: `n` itself (it is a divisor, but not a proper one), and the partner when it equals `small` (a perfect square, where the pair is one number). The guards `small !== n` and `partner !== n` handle `n` in either position, which only matters for `small = 1` and for `n = 1`. The total is then compared with `n`.

**Dry run:** the call `classifyDivisorSum(12)`.

| `small` | `small * small <= 12`? | `partner` | added | `total` after |
|---|---|---|---|---|
| 1 | yes | 12 | 1 (the partner is `n`, skipped) | 1 |
| 2 | yes | 6 | 2 + 6 | 9 |
| 3 | yes | 4 | 3 + 4 | 16 |
| 4 | `16 <= 12`, no | | loop ends | 16 |

`16 > 12`, so the function returns `'abundant'`.

**Time complexity:** O(sqrt(n)). Problem 05 needed about `n` trips for the same sum.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `1` has the sum 0 and is deficient. Every prime has the sum 1 and is deficient. A perfect square such as 36 adds its root (6) only once.

**Additional test:** `classifyDivisorSum(33550336)` returns `'perfect'` (also asserted in the code above).

### Solution 26: GCD with Zero and Negatives

```js
const assert = require('node:assert/strict');

function gcdOfIntegers(a, b) {
  a = Math.abs(a);
  b = Math.abs(b);
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

assert.equal(gcdOfIntegers(-12, 18), 6);
assert.equal(gcdOfIntegers(0, 7), 7);
assert.equal(gcdOfIntegers(0, 0), 0); // edge case: the convention
assert.equal(gcdOfIntegers(-4, -6), 2);
assert.equal(gcdOfIntegers(12, -18), 6);
assert.equal(gcdOfIntegers(-1000000000, 0), 1000000000); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** A number divides `-12` exactly when it divides `12`, so the signs are removed once, before the loop, with `Math.abs`. After that the ordinary Euclid loop runs on non-negative numbers. Zero needs no special code: when `b` is 0 the loop is skipped and `a` is returned, which is `gcd(n, 0) = n`; when `a` is 0 the first remainder is 0 and the loop swaps in the other number. For `(0, 0)` the loop is skipped and 0 is returned.

**Dry run:** the call `gcdOfIntegers(-12, 18)`.

| Step | `a` | `b` | `rest = a % b` | pair after |
|---|---|---|---|---|
| after `Math.abs` | 12 | 18 | | |
| 1 | 12 | 18 | 12 | (18, 12) |
| 2 | 18 | 12 | 6 | (12, 6) |
| 3 | 12 | 6 | 0 | (6, 0) |
| 4 | 6 | 0 | (loop ends) | return 6 |

**Time complexity:** O(log(min(|a|, |b|))) trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `(0, 0)` returns 0 by convention. Mixed signs give the same answer as positive numbers. Without `Math.abs`, `-12 % 18` would be `-12`, and the loop would end with a negative answer.

**Additional test:** `gcdOfIntegers(-1000000000, 0)` returns `1000000000` (also asserted in the code above).

### Solution 27: Add Two Fractions

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b;
}

function addFractions(n1, d1, n2, d2) {
  const common = lcm(d1, d2);
  const top = n1 * (common / d1) + n2 * (common / d2);
  const g = gcd(top, common);
  return [top / g, common / g];
}

assert.deepEqual(addFractions(1, 6, 1, 4), [5, 12]);
assert.deepEqual(addFractions(1, 2, 1, 2), [1, 1]);
assert.deepEqual(addFractions(3, 4, 1, 4), [1, 1]);
assert.deepEqual(addFractions(0, 3, 2, 5), [2, 5]);
assert.deepEqual(addFractions(0, 3, 0, 5), [0, 1]); // edge case: a zero sum
assert.deepEqual(addFractions(999, 1000, 999, 999), [1999, 1000]); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Two fractions can be added when they share a denominator. The smallest shared denominator is the LCM of the two denominators. Each fraction is rewritten by multiplying its top and bottom by the same factor (`common / d1` and `common / d2`, both whole numbers), the tops are added, and the result is reduced with the GCD so it is in lowest terms. If the sum is 0, `gcd(0, common)` is `common`, so the answer is `[0, 1]`.

**Dry run:** the call `addFractions(1, 6, 1, 4)`.

| Step | value |
|---|---|
| `common = lcm(6, 4)` | 12 |
| `common / d1`, `common / d2` | 2 and 3 |
| `top = 1 * 2 + 1 * 3` | 5 |
| `g = gcd(5, 12)` | 1 |
| result | `[5 / 1, 12 / 1] = [5, 12]` |

**Time complexity:** O(log(max denominator)) for the two GCD runs; everything else is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal denominators give `common = d`. A sum of 0 returns `[0, 1]`. A sum of exactly 1 returns `[1, 1]`.

**Additional test:** `addFractions(999, 1000, 999, 999)` returns `[1999, 1000]` (also asserted in the code above), which is `0.999 + 1 = 1.999`.

### Solution 28: Ugly Number Check

```js
const assert = require('node:assert/strict');

function isUglyNumber(n) {
  let rest = n;
  for (const p of [2, 3, 5]) {
    while (rest % p === 0) {
      rest = rest / p;
    }
  }
  return rest === 1;
}

assert.equal(isUglyNumber(6), true);
assert.equal(isUglyNumber(14), false);
assert.equal(isUglyNumber(1), true); // edge case: no prime factors at all
assert.equal(isUglyNumber(90), true);
assert.equal(isUglyNumber(49), false);
assert.equal(isUglyNumber(1000000000), true); // additional test: 2^9 x 5^9
assert.equal(isUglyNumber(999999937), false); // a large prime
console.log('Solution 28: all tests passed');
```

**Approach:** This is the divide-out loop of factorization with the divisors fixed in advance: 2, then 3, then 5. After every copy of those primes has been divided out, `rest` holds the part of `n` made of all the other primes. It equals 1 exactly when there were none. No search for new divisors is needed, so the work does not depend on the size of `n`.

**Dry run:** the call `isUglyNumber(90)`.

| `p` | divisions | `rest` after |
|---|---|---|
| start | | 90 |
| 2 | 90 to 45 (1 division; 45 is odd) | 45 |
| 3 | 45 to 15 to 5 (2 divisions; 5 is not divisible by 3) | 5 |
| 5 | 5 to 1 (1 division) | 1 |

`rest === 1`, so the function returns `true`.

**Time complexity:** O(log n). Each division at least halves `rest`, so at most about 30 divisions happen for `n` up to a billion.

**Space complexity:** O(1) auxiliary (the three-element array is constant).

**Edge cases:** `1` returns `true`. A large prime such as 999999937 leaves `rest` unchanged and returns `false`. A power of 7 returns `false`.

**Additional test:** `isUglyNumber(1000000000)` returns `true` (also asserted in the code above).

### Solution 29: Lights That Flash Together

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b;
}

function flashesTogether(periodA, periodB, totalSeconds) {
  const together = lcm(periodA, periodB);
  return Math.floor(totalSeconds / together);
}

assert.equal(flashesTogether(12, 18, 100), 2);
assert.equal(flashesTogether(5, 7, 34), 0);
assert.equal(flashesTogether(4, 6, 24), 2);
assert.equal(flashesTogether(3, 3, 9), 3);
assert.equal(flashesTogether(1, 1, 1000000000), 1000000000); // edge case: both flash every second
assert.equal(flashesTogether(1000, 999, 1000000000), 1001); // additional test: the LCM is 999000
console.log('Solution 29: all tests passed');
```

**Approach:** A second `t` has both lights flashing when `t` is a multiple of `periodA` and of `periodB`, which means `t` is a multiple of their LCM. The multiples of `together` from 1 to `totalSeconds` are `together`, `2 * together`, ... and there are `Math.floor(totalSeconds / together)` of them. No loop over the seconds is needed, so the cost does not grow with `totalSeconds`.

**Dry run:** the call `flashesTogether(12, 18, 100)`.

| Step | value |
|---|---|
| `gcd(12, 18)` | 6 |
| `together = lcm(12, 18)` | `12 / 6 * 18 = 36` |
| `totalSeconds / together` | `100 / 36 = 2.77...` |
| `Math.floor` | 2 (the seconds 36 and 72) |

**Time complexity:** O(log(min(periodA, periodB))) for the GCD, and O(1) for the rest. A simulation would take `totalSeconds` trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If the LCM is larger than `totalSeconds`, the answer is 0. Equal periods give `Math.floor(total / period)`. Second 0 is not counted, as the problem says.

**Additional test:** `flashesTogether(1000, 999, 1000000000)` returns `1001` (also asserted in the code above), because `999000 * 1001 = 999999000` fits and `999000 * 1002` does not.

### Solution 30: Biggest Square Tiles

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function largestSquareTile(width, height) {
  const side = gcd(width, height);
  const tiles = (width / side) * (height / side);
  return { side: side, tiles: tiles };
}

assert.deepEqual(largestSquareTile(48, 18), { side: 6, tiles: 24 });
assert.deepEqual(largestSquareTile(10, 10), { side: 10, tiles: 1 });
assert.deepEqual(largestSquareTile(7, 13), { side: 1, tiles: 91 });
assert.deepEqual(largestSquareTile(100, 75), { side: 25, tiles: 12 });
assert.deepEqual(largestSquareTile(1, 1), { side: 1, tiles: 1 }); // edge case: the smallest floor
assert.deepEqual(largestSquareTile(1000000, 999999), { side: 1, tiles: 999999000000 }); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** A square tile of side `s` covers the floor exactly when `s` divides the width and `s` divides the height, so `s` must be a common divisor. The largest tile is the greatest one, the GCD (this is the picture behind Euclid's algorithm). Then `width / side` tiles fit along one edge and `height / side` along the other, and the total is their product. The result is returned as an object with two named properties.

**Dry run:** the call `largestSquareTile(48, 18)`.

| Step | value |
|---|---|
| `side = gcd(48, 18)` | 6 |
| `width / side` | `48 / 6 = 8` tiles along the width |
| `height / side` | `18 / 6 = 3` tiles along the height |
| `tiles` | `8 * 3 = 24` |

The function returns `{ side: 6, tiles: 24 }`.

**Time complexity:** O(log(min(width, height))) for the GCD; the rest is O(1).

**Space complexity:** O(1) auxiliary (the returned object has two properties).

**Edge cases:** A square floor needs one tile. Coprime sides force 1 x 1 tiles, and the tile count is the floor's area. The count can be as large as about 10^12, which is still exact in JavaScript.

**Additional test:** `largestSquareTile(1000000, 999999)` returns `{ side: 1, tiles: 999999000000 }` (also asserted in the code above).

### Solution 31: Total Trial-Division Checks

```js
const assert = require('node:assert/strict');

function totalTrialChecks(limit) {
  let total = 0;
  for (let n = 2; n <= limit; n++) {
    for (let d = 2; d * d <= n; d++) {
      total = total + 1;
      if (n % d === 0) {
        break;
      }
    }
  }
  return total;
}

assert.equal(totalTrialChecks(10), 8);
assert.equal(totalTrialChecks(30), 45);
assert.equal(totalTrialChecks(2), 0); // edge case: 2 needs no test
assert.equal(totalTrialChecks(100), 236);
assert.equal(totalTrialChecks(1000), 5288); // the figure quoted in Problem 34
assert.equal(totalTrialChecks(1000000), 67740404); // additional test: about 68 million checks
console.log('Solution 31: all tests passed');
```

**Approach:** The outer loop visits every `n`, and the inner loop is the square-root prime test. A counter is added **before** each remainder test, so every test is counted, including the one that finds a divisor. `break` leaves only the inner loop when a divisor is found, as the number is then known to be composite. Primes use the full inner loop, so they cost the most.

**Dry run:** the call `totalTrialChecks(9)`.

| `n` | divisors tried | checks for `n` | `total` after |
|---|---|---|---|
| 2 | none (`2 * 2 > 2`) | 0 | 0 |
| 3 | none | 0 | 0 |
| 4 | 2 (divides) | 1 | 1 |
| 5 | 2 (no) | 1 | 2 |
| 6 | 2 (divides) | 1 | 3 |
| 7 | 2 (no) | 1 | 4 |
| 8 | 2 (divides) | 1 | 5 |
| 9 | 2 (no), 3 (divides) | 2 | 7 |

**Time complexity:** at most O(limit x sqrt(limit)) (each `n` costs at most `sqrt(n)` checks); the measured total for `limit = 1000000` is 67,740,404.

**Space complexity:** O(1) auxiliary. Only the two loop variables and the total.

**Edge cases:** `limit = 2` and `limit = 3` give 0, because no number up to 3 needs a divisor test. Even numbers cost one check each.

**Additional test:** `totalTrialChecks(1000000)` returns `67740404` (also asserted in the code above). Compare it with the 2,122,048 writes the sieve needs (Problem 34).

### Solution 32: Odd Divisors Only

```js
const assert = require('node:assert/strict');

function primeCheckOddOnly(n) {
  if (n < 2) {
    return { prime: false, checks: 0 };
  }
  if (n === 2) {
    return { prime: true, checks: 0 };
  }
  let checks = 1; // the test by 2
  if (n % 2 === 0) {
    return { prime: false, checks: checks };
  }
  for (let d = 3; d * d <= n; d = d + 2) {
    checks = checks + 1;
    if (n % d === 0) {
      return { prime: false, checks: checks };
    }
  }
  return { prime: true, checks: checks };
}

assert.deepEqual(primeCheckOddOnly(97), { prime: true, checks: 5 });
assert.deepEqual(primeCheckOddOnly(91), { prime: false, checks: 4 });
assert.deepEqual(primeCheckOddOnly(100), { prime: false, checks: 1 });
assert.deepEqual(primeCheckOddOnly(2), { prime: true, checks: 0 });
assert.deepEqual(primeCheckOddOnly(1), { prime: false, checks: 0 }); // edge case
assert.deepEqual(primeCheckOddOnly(9), { prime: false, checks: 2 });
assert.deepEqual(primeCheckOddOnly(1000003), { prime: true, checks: 500 }); // additional test: 999 checks before
console.log('Solution 32: all tests passed');
```

**Approach:** If 2 does not divide an odd number, no other even number can (an even divisor would make 2 a divisor too). So after the test by 2, only the odd candidates 3, 5, 7, ... need trying, and the loop adds 2 each trip. The loop still stops at `d * d <= n`. Small numbers are answered first: 0 and 1 are not prime, and 2 is the only even prime.

**Dry run:** the call `primeCheckOddOnly(97)`.

| Step | `d` | `d * d <= 97`? | `97 % d` | `checks` after |
|---|---|---|---|---|
| test by 2 | 2 | | 1 | 1 |
| 1 | 3 | 9, yes | 1 | 2 |
| 2 | 5 | 25, yes | 2 | 3 |
| 3 | 7 | 49, yes | 6 | 4 |
| 4 | 9 | 81, yes | 7 | 5 |
| 5 | 11 | 121, no | | loop ends: `{ prime: true, checks: 5 }` |

**Time complexity:** O(sqrt(n)), with about half the checks of the plain square-root test (500 against 999 for 1,000,003). The shape of the growth is unchanged: the saving is a constant factor of 2.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 1 return no checks. 2 is prime with no checks. Any other even number fails the first test.

**Additional test:** `primeCheckOddOnly(1000003)` returns `{ prime: true, checks: 500 }` (also asserted in the code above).

### Solution 33: Sieve Flags

```js
const assert = require('node:assert/strict');

function sieveFlags(limit) {
  const isPrime = [];
  for (let number = 0; number <= limit; number++) {
    isPrime.push(true);
  }
  isPrime[0] = false;
  if (limit >= 1) {
    isPrime[1] = false; // guard: with limit 0 this write would make the array longer
  }
  for (let p = 2; p * p <= limit; p++) {
    if (isPrime[p]) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        isPrime[multiple] = false;
      }
    }
  }
  return isPrime;
}

function countTrue(flags) {
  let count = 0;
  for (const flag of flags) {
    if (flag) {
      count = count + 1;
    }
  }
  return count;
}

assert.deepEqual(sieveFlags(10), [false, false, true, true, false, true, false, true, false, false, false]);
assert.deepEqual(sieveFlags(1), [false, false]);
assert.deepEqual(sieveFlags(0), [false]); // edge case: only slot 0
assert.deepEqual(sieveFlags(2), [false, false, true]);
assert.equal(countTrue(sieveFlags(100)), 25);
assert.equal(countTrue(sieveFlags(1000000)), 78498); // additional test: primes below one million
console.log('Solution 33: all tests passed');
```

**Approach:** Slot `i` stands for the number `i`. All slots start `true` (still a candidate), and 0 and 1 are set to `false`. For each `p` that is still `true` and has `p * p <= limit`, every multiple of `p` from `p * p` onward is crossed out: smaller multiples such as `2p` have a smaller prime factor and were crossed out earlier. After the outer loop the slots that remain `true` are the primes.

**Dry run:** the call `sieveFlags(10)`.

| Step | `p` | numbers still `true` after the step |
|---|---|---|
| after filling and setting 0 and 1 | | 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| `p = 2` (`4 <= 10`, still true) | 2 | cross out 4, 6, 8, 10: leaves 2, 3, 5, 7, 9 |
| `p = 3` (`9 <= 10`, still true) | 3 | cross out 9: leaves 2, 3, 5, 7 |
| `p = 4` (`16 <= 10`? no) | 4 | the outer loop ends |

**Time complexity:** O(limit log log limit), a little more than `limit`: each composite is crossed out about as many times as it has distinct prime factors.

**Space complexity:** O(limit) for the array of `limit + 1` booleans. This is the sieve's price: trial division needs almost no memory.

**Edge cases:** `limit = 0` gives `[false]` only because the write to slot 1 is guarded. `limit = 1` gives `[false, false]`. `limit = 2` gives `[false, false, true]`.

**Additional test:** the number of `true` slots for `limit = 1000000` is `78498` (also asserted in the code above).

### Solution 34: Count the Crossings-Out

```js
const assert = require('node:assert/strict');

function countCrossOuts(limit) {
  const isPrime = [];
  for (let number = 0; number <= limit; number++) {
    isPrime.push(true);
  }
  let crossOuts = 0;
  for (let p = 2; p * p <= limit; p++) {
    if (isPrime[p]) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        isPrime[multiple] = false;
        crossOuts = crossOuts + 1;
      }
    }
  }
  return crossOuts;
}

assert.equal(countCrossOuts(10), 5);
assert.equal(countCrossOuts(30), 24);
assert.equal(countCrossOuts(1), 0); // edge case: no round runs
assert.equal(countCrossOuts(4), 1);
assert.equal(countCrossOuts(100), 104);
assert.equal(countCrossOuts(1000), 1411); // compare: 5288 trial-division checks (Problem 31)
assert.equal(countCrossOuts(1000000), 2122048); // additional test: against 67740404 checks
console.log('Solution 34: all tests passed');
```

**Approach:** This is the sieve of Problem 33 with one counter added inside the innermost loop, next to the write. Every write counts, including a repeat write to a slot that is already `false` (12 is crossed out by both 2 and 3). The numbers for 1000 and 1,000,000 show the point of the sieve: far fewer steps than testing each number separately.

**Dry run:** the call `countCrossOuts(10)`.

| `p` | `isPrime[p]` | slots written | `crossOuts` after |
|---|---|---|---|
| 2 | true | 4, 6, 8, 10 | 4 |
| 3 | true | 9 | 5 |
| 4 | (not reached: `16 > 10`) | | 5 |

**Time complexity:** O(limit log log limit). The measured counts: 104 writes up to 100, 1,411 up to 1,000, and 2,122,048 up to 1,000,000.

**Space complexity:** O(limit) for the array of booleans; the counter is O(1).

**Edge cases:** `limit` below 4 gives 0 (no `p` has `p * p <= limit`). `limit = 4` gives 1. The writes to repeated slots are counted on purpose.

**Additional test:** `countCrossOuts(1000000)` returns `2122048` (also asserted in the code above), against 67,740,404 checks for trial division.

### Solution 35: Factorization as an Object

```js
const assert = require('node:assert/strict');

function factorizationObject(n) {
  const factors = {};
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    let exponent = 0;
    while (rest % d === 0) {
      rest = rest / d;
      exponent = exponent + 1;
    }
    if (exponent > 0) {
      factors[d] = exponent;
    }
  }
  if (rest > 1) {
    factors[rest] = 1;
  }
  return factors;
}

assert.deepEqual(factorizationObject(360), { 2: 3, 3: 2, 5: 1 });
assert.deepEqual(factorizationObject(97), { 97: 1 });
assert.deepEqual(factorizationObject(1), {}); // edge case: no prime factors
assert.deepEqual(factorizationObject(1024), { 2: 10 });
assert.deepEqual(factorizationObject(600851475143), { 71: 1, 839: 1, 1471: 1, 6857: 1 }); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** The loop is the divide-out factorization with an `exponent` counter for each `d`. When the inner `while` finishes, `exponent` is the number of times `d` divides, and if it is above 0 the pair "prime to exponent" is stored with `factors[d] = exponent`. The leftover, if above 1, is a prime that appeared once, so it gets the exponent 1 (it cannot collide with an earlier key, since earlier primes were divided out completely). Object keys are text, so `factors[2]` is stored under `'2'`.

**Dry run:** the call `factorizationObject(360)`.

| Step | `d` | `d * d <= rest`? | `exponent` after the `while` | `rest` after | `factors` |
|---|---|---|---|---|---|
| 1 | 2 | 4 <= 360, yes | 3 | 45 | `{ 2: 3 }` |
| 2 | 3 | 9 <= 45, yes | 2 | 5 | `{ 2: 3, 3: 2 }` |
| 3 | 4 | 16 <= 5, no | | 5 | loop ends |
| 4 | | `rest > 1` | | 5 | `{ 2: 3, 3: 2, 5: 1 }` |

**Time complexity:** O(sqrt(n)) in the worst case, as for any trial-division factorization.

**Space complexity:** O(k) for the object, where k is the number of distinct primes (at most about 12 for `n` up to a trillion).

**Edge cases:** `1` returns `{}`. A prime returns one key with exponent 1. A power of one prime returns one key.

**Additional test:** `factorizationObject(600851475143)` returns four primes each with exponent 1 (also asserted in the code above).

### Solution 36: Divisor Count from the Exponents

```js
const assert = require('node:assert/strict');

function divisorCountFromFactors(n) {
  let count = 1;
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    let exponent = 0;
    while (rest % d === 0) {
      rest = rest / d;
      exponent = exponent + 1;
    }
    count = count * (exponent + 1);
  }
  if (rest > 1) {
    count = count * 2;
  }
  return count;
}

function divisorCountSlow(n) {
  let count = 0;
  for (let d = 1; d <= n; d++) {
    if (n % d === 0) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(divisorCountFromFactors(360), 24);
assert.equal(divisorCountFromFactors(97), 2);
assert.equal(divisorCountFromFactors(1), 1); // edge case: the empty product
assert.equal(divisorCountFromFactors(64), 7);
assert.equal(divisorCountFromFactors(720720), 240);
assert.equal(divisorCountFromFactors(963761198400), 6720); // additional test: a huge number, answered at once
for (let n = 1; n <= 200; n++) {
  assert.equal(divisorCountFromFactors(n), divisorCountSlow(n)); // both methods agree
}
console.log('Solution 36: all tests passed');
```

**Approach:** A divisor of `n` takes, for each prime `p` with exponent `e`, an exponent anywhere from 0 to `e`: that is `e + 1` choices, made independently for each prime. So the number of divisors is the product of `e + 1` over all primes. The loop multiplies `count` by `exponent + 1` after each divide-out (a `d` that does not divide has exponent 0 and multiplies by 1). A leftover prime has exponent 1 and doubles the count.

**Dry run:** the call `divisorCountFromFactors(360)`.

| Step | `d` | `exponent` | `count` after | `rest` after |
|---|---|---|---|---|
| start | | | 1 | 360 |
| 1 | 2 | 3 | `1 * 4 = 4` | 45 |
| 2 | 3 | 2 | `4 * 3 = 12` | 5 |
| 3 | 4 | (`16 <= 5` fails) | 12 | 5 |
| leftover | 5 | 1 | `12 * 2 = 24` | |

**Time complexity:** O(sqrt(n)) worst case, the cost of the factorization, against O(n) for `divisorCountSlow`. The answer for 963,761,198,400 comes back at once; the slow count would need nearly a trillion trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `1` returns 1. A prime returns 2. A perfect square returns an odd number (the exponents are all even).

**Additional test:** `divisorCountFromFactors(963761198400)` returns `6720` (also asserted in the code above). The final loop checks the fast method against the slow one for every `n` up to 200.

### Solution 37: Goldbach Pair

```js
const assert = require('node:assert/strict');

function isPrime(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function goldbachPair(n) {
  for (let p = 2; p <= n / 2; p++) {
    if (isPrime(p) && isPrime(n - p)) {
      return [p, n - p];
    }
  }
  return [];
}

assert.deepEqual(goldbachPair(10), [3, 7]);
assert.deepEqual(goldbachPair(4), [2, 2]); // edge case: the smallest input
assert.deepEqual(goldbachPair(28), [5, 23]);
assert.deepEqual(goldbachPair(100), [3, 97]);
assert.deepEqual(goldbachPair(6), [3, 3]);
assert.deepEqual(goldbachPair(1000000), [17, 999983]); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Try `p = 2, 3, 4, ...` in order. For each `p`, the partner is forced: `n - p`. A pair works when both are prime, and because `p` increases, the first success has the smallest `p`. The loop stops at `n / 2`, since beyond that the roles of `p` and `n - p` just swap. The final `return []` is never reached for even `n` in this range; it keeps the function from returning `undefined` if the conjecture ever failed.

**Dry run:** the call `goldbachPair(28)`.

| `p` | `isPrime(p)` | `n - p` | `isPrime(n - p)` | result |
|---|---|---|---|---|
| 2 | true | 26 | false | next |
| 3 | true | 25 | false | next |
| 4 | false | 24 | (not tested) | next |
| 5 | true | 23 | true | return `[5, 23]` |

**Time complexity:** O(p x sqrt(n)), where p is the smallest prime in the answer. Goldbach pairs with a small `p` are found very quickly in practice.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `4` gives `[2, 2]` (the loop includes `p = 2 = n / 2`). `6` gives `[3, 3]`. The answer for 1,000,000 has `p = 17`, after a handful of failed tries.

**Additional test:** `goldbachPair(1000000)` returns `[17, 999983]` (also asserted in the code above).

### Solution 38: GCD from Prime Factors

```js
const assert = require('node:assert/strict');

function factorizationObject(n) {
  const factors = {};
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    let exponent = 0;
    while (rest % d === 0) {
      rest = rest / d;
      exponent = exponent + 1;
    }
    if (exponent > 0) {
      factors[d] = exponent;
    }
  }
  if (rest > 1) {
    factors[rest] = 1;
  }
  return factors;
}

function gcdFromFactors(a, b) {
  const factorsA = factorizationObject(a);
  const factorsB = factorizationObject(b);
  let result = 1;
  for (const key in factorsA) {
    if (factorsB[key] !== undefined) {
      const exponent = Math.min(factorsA[key], factorsB[key]);
      result = result * (Number(key) ** exponent);
    }
  }
  return result;
}

function gcdEuclid(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

assert.equal(gcdFromFactors(48, 18), 6);
assert.equal(gcdFromFactors(100, 75), 25);
assert.equal(gcdFromFactors(17, 5), 1);
assert.equal(gcdFromFactors(36, 36), 36);
assert.equal(gcdFromFactors(1, 12), 1); // edge case: 1 has no primes
assert.equal(gcdFromFactors(254803968, 33592320), 248832); // additional test: 2^10 x 3^5
for (let a = 1; a <= 30; a++) {
  for (let b = 1; b <= 30; b++) {
    assert.equal(gcdFromFactors(a, b), gcdEuclid(a, b)); // both methods agree
  }
}
console.log('Solution 38: all tests passed');
```

**Approach:** A common divisor can use only primes that appear in both numbers, and no prime more often than the number that has it fewer times. The GCD takes every shared prime to the **smaller** exponent. The keys of an object are text, so `Number(key)` turns `'2'` back into 2 before it is used as a base. A key missing from `factorsB` gives `undefined`, which skips that prime.

**Dry run:** the call `gcdFromFactors(48, 18)`.

| Step | `key` | `factorsA[key]` | `factorsB[key]` | `Math.min` | `result` after |
|---|---|---|---|---|---|
| start | | | | | 1 |
| 1 | `'2'` | 4 | 1 | 1 | `1 * 2 = 2` |
| 2 | `'3'` | 1 | 2 | 1 | `2 * 3 = 6` |

(`factorizationObject(48)` is `{ 2: 4, 3: 1 }` and `factorizationObject(18)` is `{ 2: 1, 3: 2 }`.)

**Time complexity:** O(sqrt(a) + sqrt(b)) for the two factorizations, against O(log(min(a, b))) for Euclid. This method is a way to see why the GCD is what it is, not a faster way to compute it.

**Space complexity:** O(k) for the two objects, where k is the number of distinct primes.

**Edge cases:** When no prime is shared, the loop never multiplies and the result stays 1. Equal numbers share every prime with the same exponent, giving the number itself.

**Additional test:** `gcdFromFactors(254803968, 33592320)` returns `248832` (also asserted in the code above); the nested loop checks every pair up to 30 against Euclid's algorithm.

### Solution 39: The Locker Puzzle

```js
const assert = require('node:assert/strict');

function lockersLeftOpen(count) {
  const isOpen = [];
  for (let locker = 0; locker <= count; locker++) {
    isOpen.push(false);
  }
  for (let student = 1; student <= count; student++) {
    for (let locker = student; locker <= count; locker = locker + student) {
      isOpen[locker] = !isOpen[locker];
    }
  }
  const openLockers = [];
  for (let locker = 1; locker <= count; locker++) {
    if (isOpen[locker]) {
      openLockers.push(locker);
    }
  }
  return openLockers;
}

assert.deepEqual(lockersLeftOpen(10), [1, 4, 9]);
assert.deepEqual(lockersLeftOpen(1), [1]);
assert.deepEqual(lockersLeftOpen(30), [1, 4, 9, 16, 25]);
assert.deepEqual(lockersLeftOpen(0), []); // edge case: no lockers
const open1000 = lockersLeftOpen(1000);
assert.equal(open1000.length, 31); // additional test: the squares 1 x 1 up to 31 x 31
assert.equal(open1000[30], 961);
console.log('Solution 39: all tests passed');
```

**Approach:** Slot `locker` of `isOpen` is `true` when that locker is open (slot 0 is unused). Student `s` toggles lockers `s, 2s, 3s, ...`, which is the inner loop stepping by `student`; `!` flips a boolean. Locker `k` is toggled once for each of its factors (student `d` touches it exactly when `d` divides `k`). Factors come in pairs `(d, k / d)`, so the count is even unless some pair has equal members, which happens when `k` is a perfect square. That is why only squares remain open.

**Dry run:** the call `lockersLeftOpen(6)`. The table lists the open lockers after each student.

| After student | lockers toggled | open lockers |
|---|---|---|
| 1 | 1, 2, 3, 4, 5, 6 | 1, 2, 3, 4, 5, 6 |
| 2 | 2, 4, 6 | 1, 3, 5 |
| 3 | 3, 6 | 1, 5, 6 |
| 4 | 4 | 1, 4, 5, 6 |
| 5 | 5 | 1, 4, 6 |
| 6 | 6 | 1, 4 |

**Time complexity:** O(count log count). Student `s` makes about `count / s` toggles, and the total is `count` times the sum `1 + 1/2 + 1/3 + ...`, which grows like `count x ln(count)`.

**Space complexity:** O(count) for the array of booleans.

**Edge cases:** `count = 0` gives `[]`. Locker 1 is always open (one factor). A prime locker is toggled twice (by 1 and by itself), so it ends closed.

**Additional test:** `lockersLeftOpen(1000)` has 31 open lockers, the last one 961 (also asserted in the code above). Since `31 * 31 = 961` and `32 * 32 = 1024`, there are 31 squares up to 1000.

### Solution 40: Count the Coprimes

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function countCoprimesUpTo(n) {
  let count = 0;
  for (let k = 1; k <= n; k++) {
    if (gcd(k, n) === 1) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countCoprimesUpTo(10), 4);
assert.equal(countCoprimesUpTo(7), 6);
assert.equal(countCoprimesUpTo(1), 1); // edge case: gcd(1, 1) is 1
assert.equal(countCoprimesUpTo(12), 4);
assert.equal(countCoprimesUpTo(36), 12);
assert.equal(countCoprimesUpTo(10000), 4000); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** Two numbers are coprime when their GCD is 1, so the loop asks that question for each `k` from 1 to `n` and counts the yeses. The GCD is computed with Euclid's algorithm, so each question is quick even though there are `n` of them. The counter is an ordinary accumulator.

**Dry run:** the call `countCoprimesUpTo(8)`.

| `k` | `gcd(k, 8)` | coprime? | `count` after |
|---|---|---|---|
| 1 | 1 | yes | 1 |
| 2 | 2 | no | 1 |
| 3 | 1 | yes | 2 |
| 4 | 4 | no | 2 |
| 5 | 1 | yes | 3 |
| 6 | 2 | no | 3 |
| 7 | 1 | yes | 4 |
| 8 | 8 | no | 4 |

**Time complexity:** O(n log n): `n` GCD calls, each O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` returns 1. A prime `p` returns `p - 1`. Because `gcd(n, n) = n`, the number `n` itself is counted only when `n` is 1.

**Additional test:** `countCoprimesUpTo(10000)` returns `4000` (also asserted in the code above).

### Solution 41: Trailing Zeros of a Factorial

```js
const assert = require('node:assert/strict');

function trailingZerosOfFactorial(n) {
  let zeros = 0;
  let power = 5;
  while (power <= n) {
    zeros = zeros + Math.floor(n / power);
    power = power * 5;
  }
  return zeros;
}

// Slow check: add up the 5s in the prime factorization of every multiple of 5.
function countFivesSlow(n) {
  let fives = 0;
  for (let k = 5; k <= n; k = k + 5) {
    let rest = k;
    while (rest % 5 === 0) {
      rest = rest / 5;
      fives = fives + 1;
    }
  }
  return fives;
}

assert.equal(trailingZerosOfFactorial(5), 1);
assert.equal(trailingZerosOfFactorial(25), 6);
assert.equal(trailingZerosOfFactorial(100), 24);
assert.equal(trailingZerosOfFactorial(4), 0);
assert.equal(trailingZerosOfFactorial(0), 0); // edge case: 0! is 1
assert.equal(trailingZerosOfFactorial(1000), 249);
assert.equal(trailingZerosOfFactorial(1000000000), 249999998); // additional test: 12 trips
for (let n = 0; n <= 1000; n++) {
  assert.equal(trailingZerosOfFactorial(n), countFivesSlow(n)); // both methods agree
}
console.log('Solution 41: all tests passed');
```

**Approach:** A zero at the end comes from a factor 10, which is one 2 and one 5. Among the numbers 1 to `n` there are many more factors of 2 than of 5, so the 5s decide the count. A multiple of 5 contributes one 5, a multiple of 25 contributes a second, a multiple of 125 a third, and so on. The counts `floor(n / 5)`, `floor(n / 25)`, `floor(n / 125)`, ... add up to the total number of 5s, and the loop stops when `power` passes `n`.

**Dry run:** the call `trailingZerosOfFactorial(100)`.

| Check | `power` | `power <= 100`? | `Math.floor(100 / power)` | `zeros` after |
|---|---|---|---|---|
| 1 | 5 | yes | 20 | 20 |
| 2 | 25 | yes | 4 | 24 |
| 3 | 125 | no | | loop ends, return 24 |

**Time complexity:** O(log n), more exactly the number of powers of 5 up to `n`: 12 trips for `n = 10^9`. Building `n!` or looping over all numbers up to `n` would be far slower, and the factorial itself would not fit in a JavaScript number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n` below 5 the loop never runs and the answer is 0. The extra count at 25, 125, ... is easy to forget: it is why `25!` has 6 zeros, not 5.

**Additional test:** `trailingZerosOfFactorial(1000000000)` returns `249999998` (also asserted in the code above), and the final loop compares with the slow method for every `n` up to 1000.

### Solution 42: Smallest Prime Factor Table

```js
const assert = require('node:assert/strict');

function smallestPrimeFactorTable(limit) {
  const table = [];
  for (let number = 0; number <= limit; number++) {
    table.push(number); // every slot starts as its own index: "not claimed yet"
  }
  for (let p = 2; p * p <= limit; p++) {
    if (table[p] === p) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        if (table[multiple] === multiple) {
          table[multiple] = p;
        }
      }
    }
  }
  return table;
}

function smallestFactorSlow(n) {
  for (let d = 2; d < n; d++) {
    if (n % d === 0) {
      return d;
    }
  }
  return n;
}

assert.deepEqual(smallestPrimeFactorTable(10), [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2]);
assert.deepEqual(smallestPrimeFactorTable(1), [0, 1]);
assert.deepEqual(smallestPrimeFactorTable(0), [0]); // edge case
const table = smallestPrimeFactorTable(1000); // additional test: compare with the slow search
for (let n = 2; n <= 1000; n++) {
  assert.equal(table[n], smallestFactorSlow(n));
}
assert.equal(table[999], 3);
assert.equal(table[997], 997);
console.log('Solution 42: all tests passed');
```

**Approach:** The table is a sieve that stores a value instead of a yes or no. A slot that still equals its own index has not been claimed by any prime yet. When the outer loop reaches `p` and `table[p] === p`, `p` is prime. It then visits `p * p`, `p * p + p`, ... and claims each unclaimed slot by writing `p`. Primes are processed from small to large, so the first prime to reach a number is its smallest prime factor, and the check `table[multiple] === multiple` stops later primes from overwriting it. Numbers never claimed are primes and keep their own index.

**Dry run:** the call `smallestPrimeFactorTable(10)`.

| Step | `p` | `table[p] === p`? | slots claimed | table after |
|---|---|---|---|---|
| start | | | | `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` |
| 1 | 2 | yes | 4, 6, 8, 10 (each set to 2) | `[0, 1, 2, 3, 2, 5, 2, 7, 2, 9, 2]` |
| 2 | 3 | yes | 9 (set to 3) | `[0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2]` |
| 3 | 4 | `16 <= 10`? no | | the outer loop ends |

**Time complexity:** O(limit log log limit), the same as the sieve of Problem 33.

**Space complexity:** O(limit) for the table of `limit + 1` numbers.

**Edge cases:** `limit = 0` gives `[0]` and `limit = 1` gives `[0, 1]`. Every prime holds itself. A number such as 12, reached by both 2 and 3, keeps the 2.

**Additional test:** The table for 1000 is compared with a slow search for every `n` from 2 to 1000, and `table[999]` is 3 (`999 = 3 x 3 x 3 x 37`), as asserted above.

### Solution 43: Factorize with the Table

```js
const assert = require('node:assert/strict');

function smallestPrimeFactorTable(limit) {
  const table = [];
  for (let number = 0; number <= limit; number++) {
    table.push(number);
  }
  for (let p = 2; p * p <= limit; p++) {
    if (table[p] === p) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        if (table[multiple] === multiple) {
          table[multiple] = p;
        }
      }
    }
  }
  return table;
}

function factorizeWithTable(n, table) {
  const factors = [];
  let rest = n;
  while (rest > 1) {
    const p = table[rest];
    factors.push(p);
    rest = rest / p;
  }
  return factors;
}

const small = [0, 1, 2, 3, 2, 5, 2, 7, 2, 3, 2];
assert.deepEqual(factorizeWithTable(8, small), [2, 2, 2]);
assert.deepEqual(factorizeWithTable(9, small), [3, 3]);
assert.deepEqual(factorizeWithTable(7, small), [7]);
assert.deepEqual(factorizeWithTable(1, small), []); // edge case: nothing to factorize
const big = smallestPrimeFactorTable(1000000); // additional test
assert.deepEqual(factorizeWithTable(720720, big), [2, 2, 2, 2, 3, 3, 5, 7, 11, 13]);
assert.deepEqual(factorizeWithTable(999983, big), [999983]);
console.log('Solution 43: all tests passed');
```

**Approach:** `table[rest]` is the smallest prime factor of `rest`, so it is certainly prime and certainly divides `rest`. Record it, divide it out, and what remains is a smaller number whose smallest prime factor is again in the table. The smallest factors come out in increasing order, because dividing out the smallest prime can never make a smaller prime appear. The loop ends when `rest` reaches 1. No trial division happens at all.

**Dry run:** the call `factorizeWithTable(84, table)` with a table that covers at least 84.

| Check | `rest` | `rest > 1`? | `table[rest]` | `factors` after | `rest` after |
|---|---|---|---|---|---|
| 1 | 84 | yes | 2 | `[2]` | 42 |
| 2 | 42 | yes | 2 | `[2, 2]` | 21 |
| 3 | 21 | yes | 3 | `[2, 2, 3]` | 7 |
| 4 | 7 | yes | 7 | `[2, 2, 3, 7]` | 1 |
| 5 | 1 | no | | | stop |

**Time complexity:** O(k) table reads, where k is the number of prime factors counted with repeats (at most `log2(n)`, so 20 for `n` up to a million). Building the table once costs O(limit log log limit) and is shared by every later call.

**Space complexity:** O(k) for the returned array, plus the table itself (O(limit)) which exists anyway.

**Edge cases:** `1` returns `[]` because the loop never starts. A prime returns itself in one step. A power of 2 takes one trip per factor.

**Additional test:** `factorizeWithTable(720720, big)` returns the ten primes `2 x 2 x 2 x 2 x 3 x 3 x 5 x 7 x 11 x 13` (also asserted in the code above).

### Solution 44: Multiples of Either

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b;
}

function countDivisibleByEither(limit, a, b) {
  const multiplesOfA = Math.floor(limit / a);
  const multiplesOfB = Math.floor(limit / b);
  const multiplesOfBoth = Math.floor(limit / lcm(a, b));
  return multiplesOfA + multiplesOfB - multiplesOfBoth;
}

function countByLoop(limit, a, b) {
  let count = 0;
  for (let k = 1; k <= limit; k++) {
    if (k % a === 0 || k % b === 0) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countDivisibleByEither(10, 2, 3), 7);
assert.equal(countDivisibleByEither(100, 3, 5), 47);
assert.equal(countDivisibleByEither(20, 4, 6), 7);
assert.equal(countDivisibleByEither(10, 4, 4), 2); // edge case: a and b equal
assert.equal(countDivisibleByEither(1000000000000, 2, 3), 666666666667); // additional test: no loop could do this
for (let limit = 1; limit <= 60; limit++) {
  for (let a = 1; a <= 7; a++) {
    for (let b = 1; b <= 7; b++) {
      assert.equal(countDivisibleByEither(limit, a, b), countByLoop(limit, a, b)); // both agree
    }
  }
}
console.log('Solution 44: all tests passed');
```

**Approach:** There are `floor(limit / a)` multiples of `a` up to `limit`, and `floor(limit / b)` of `b`. A number divisible by both is in both lists, so adding the lists counts it twice, and subtracting the size of the overlap once corrects that. The numbers divisible by both are exactly the multiples of `lcm(a, b)`, whose count is `floor(limit / lcm)`. This is the inclusion-exclusion idea: add each set, subtract the overlap.

**Dry run:** the call `countDivisibleByEither(100, 3, 5)`.

| Step | value |
|---|---|
| multiples of 3 | `Math.floor(100 / 3) = 33` |
| multiples of 5 | `Math.floor(100 / 5) = 20` |
| `lcm(3, 5)` | 15 |
| multiples of 15 (counted twice) | `Math.floor(100 / 15) = 6` |
| answer | `33 + 20 - 6 = 47` |

**Time complexity:** O(log(min(a, b))) for the GCD; everything else is O(1). The loop version needs `limit` trips: a trillion for the last example.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `a` equals `b`, the three counts are equal and the answer is the count for `a`. If `a` is 1 every number counts. If the LCM is larger than `limit`, the overlap count is 0.

**Additional test:** `countDivisibleByEither(1000000000000, 2, 3)` returns `666666666667` (also asserted in the code above); the nested loops check the formula against the loop for 2,940 small cases.

### Solution 45: Amicable Pairs

```js
const assert = require('node:assert/strict');

function amicablePairsBelow(limit) {
  const sums = [];
  for (let number = 0; number < limit; number++) {
    sums.push(0);
  }
  for (let d = 1; d < limit; d++) {
    for (let multiple = 2 * d; multiple < limit; multiple = multiple + d) {
      sums[multiple] = sums[multiple] + d; // d is a proper divisor of multiple
    }
  }
  const pairs = [];
  for (let a = 2; a < limit; a++) {
    const b = sums[a];
    if (b > a && b < limit && sums[b] === a) {
      pairs.push([a, b]);
    }
  }
  return pairs;
}

assert.deepEqual(amicablePairsBelow(300), [[220, 284]]);
assert.deepEqual(amicablePairsBelow(200), []);
assert.deepEqual(amicablePairsBelow(1300), [[220, 284], [1184, 1210]]);
assert.deepEqual(amicablePairsBelow(2), []); // edge case: the smallest limit
assert.deepEqual(amicablePairsBelow(10000), [
  [220, 284],
  [1184, 1210],
  [2620, 2924],
  [5020, 5564],
  [6232, 6368],
]); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** The array `sums` holds, for every number below `limit`, the sum of its proper divisors. Instead of finding the divisors of each number, each `d` pushes itself into all its multiples `2d, 3d, 4d, ...`: that is the sieve idea, with addition in place of crossing out. Starting at `2d` keeps a number out of its own sum. When the sums are ready, `b = sums[a]` is the partner of `a`, and `a` is in a pair when `b > a` (which lists each pair once and excludes perfect numbers) and `sums[b]` points back to `a`.

**Dry run:** the sums for `limit = 13` (slots 2 to 12).

| `d` | multiples that receive `+ d` |
|---|---|
| 1 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| 2 | 4, 6, 8, 10, 12 |
| 3 | 6, 9, 12 |
| 4 | 8, 12 |
| 5 | 10 |
| 6 | 12 |
| 7 to 12 | none (`2d` is 13 or more) |

So `sums[6] = 1 + 2 + 3 = 6`, `sums[8] = 1 + 2 + 4 = 7` and `sums[12] = 1 + 2 + 3 + 4 + 6 = 16`. For a larger limit the same process gives `sums[220] = 284` and `sums[284] = 220`.

**Time complexity:** O(limit log limit). The inner loop for `d` runs about `limit / d` times, and these add up like `limit` times `1 + 1/2 + 1/3 + ...`. Finding each sum separately with factor pairs would cost O(limit sqrt(limit)).

**Space complexity:** O(limit) for the `sums` array.

**Edge cases:** A perfect number has `sums[a] === a`, which fails `b > a`. A pair whose partner is at or above `limit` is skipped by `b < limit`. Small limits return `[]`.

**Additional test:** `amicablePairsBelow(10000)` returns the five pairs `[220, 284]`, `[1184, 1210]`, `[2620, 2924]`, `[5020, 5564]` and `[6232, 6368]` (asserted in the code above).

### Solution 46: Totient by Factorization

```js
const assert = require('node:assert/strict');

function totientByFactors(n) {
  let result = n;
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    if (rest % d === 0) {
      result = (result / d) * (d - 1);
      while (rest % d === 0) {
        rest = rest / d;
      }
    }
  }
  if (rest > 1) {
    result = (result / rest) * (rest - 1);
  }
  return result;
}

function gcd(a, b) {
  while (b !== 0) {
    const remainder = a % b;
    a = b;
    b = remainder;
  }
  return a;
}

function totientSlow(n) {
  let count = 0;
  for (let k = 1; k <= n; k++) {
    if (gcd(k, n) === 1) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(totientByFactors(10), 4);
assert.equal(totientByFactors(36), 12);
assert.equal(totientByFactors(97), 96);
assert.equal(totientByFactors(1), 1); // edge case: no primes, the result stays n
assert.equal(totientByFactors(1000000000000), 400000000000); // additional test: 2^12 x 5^12
for (let n = 1; n <= 300; n++) {
  assert.equal(totientByFactors(n), totientSlow(n)); // matches Problem 40's method
}
console.log('Solution 46: all tests passed');
```

**Approach:** A prime `p` dividing `n` removes the fraction `1/p` of the numbers from 1 to `n` (the multiples of `p`), leaving the fraction `(p - 1) / p`. Applying this for each **distinct** prime gives `n * (p1 - 1)/p1 * (p2 - 1)/p2 * ...`. The code divides by `p` before multiplying by `p - 1`: at every step `p` divides `result` exactly (the earlier steps only removed other primes), so every intermediate value is a whole number. The inner `while` divides each prime out of `rest` so that it is applied only once.

**Dry run:** the call `totientByFactors(36)`.

| Step | `d` | `rest % d` | `result` after | `rest` after |
|---|---|---|---|---|
| start | | | 36 | 36 |
| 1 | 2 | 0 | `36 / 2 * 1 = 18` | 9 (after dividing out 2 twice) |
| 2 | 3 | 0 | `18 / 3 * 2 = 12` | 1 (after dividing out 3 twice) |
| 3 | 4 | (`16 <= 1` fails) | 12 | 1 |

`rest` is 1, so there is no leftover prime, and the function returns 12.

**Time complexity:** O(sqrt(n)) in the worst case, against O(n log n) for testing every `k` as in Problem 40.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` returns 1. A prime returns `p - 1`. A power of a prime `p^e` returns `p^(e-1) * (p - 1)`.

**Additional test:** `totientByFactors(1000000000000)` returns `400000000000` (also asserted in the code above); the loop compares the formula with the counting method for every `n` up to 300.

### Solution 47: First Triangular Number with Many Divisors

```js
const assert = require('node:assert/strict');

function divisorCount(n) {
  let count = 1;
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    let exponent = 0;
    while (rest % d === 0) {
      rest = rest / d;
      exponent = exponent + 1;
    }
    count = count * (exponent + 1);
  }
  if (rest > 1) {
    count = count * 2;
  }
  return count;
}

function firstTriangularWithDivisors(minDivisors) {
  let k = 1;
  let triangular = 1;
  while (divisorCount(triangular) <= minDivisors) {
    k = k + 1;
    triangular = triangular + k;
  }
  return triangular;
}

assert.equal(firstTriangularWithDivisors(5), 28);
assert.equal(firstTriangularWithDivisors(1), 3);
assert.equal(firstTriangularWithDivisors(3), 6);
assert.equal(firstTriangularWithDivisors(100), 73920);
assert.equal(divisorCount(73920), 112);
assert.equal(firstTriangularWithDivisors(500), 76576500); // additional test: about 12,000 triangular numbers tried
console.log('Solution 47: all tests passed');
```

**Approach:** The loop builds the triangular numbers one at a time (`T(k) = T(k - 1) + k`) and stops at the first whose divisor count is above `minDivisors`. `divisorCount` is the exponent formula of Problem 36: factorize and multiply `exponent + 1`. A `while` fits because the number of candidates is not known in advance. Counting the divisors of 76,576,500 with a loop up to the number would take 76 million trips for that one candidate alone; its factorization takes 12 trips.

**Dry run:** the call `firstTriangularWithDivisors(5)`.

| `k` | `triangular` | `divisorCount` | `<= 5`? | action |
|---|---|---|---|---|
| 1 | 1 | 1 | yes | next |
| 2 | 3 | 2 | yes | next |
| 3 | 6 | 4 | yes | next |
| 4 | 10 | 4 | yes | next |
| 5 | 15 | 4 | yes | next |
| 6 | 21 | 4 | yes | next |
| 7 | 28 | 6 | no | return 28 |

**Time complexity:** at most O(K sqrt(T)), where K is the number of triangular numbers tried and T the last one; in practice each factorization stops early because `rest` shrinks. The answer for 500 needs K = 12,375.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `minDivisors = 1` the first triangular number (1, with one divisor) is not enough, and the answer is 3. The comparison is "more than", not "at least".

**Additional test:** `firstTriangularWithDivisors(500)` returns `76576500` (also asserted in the code above).

### Solution 48: Perfect Power Test

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function isPerfectPower(n) {
  let commonDivisor = 0;
  let rest = n;
  for (let d = 2; d * d <= rest; d++) {
    let exponent = 0;
    while (rest % d === 0) {
      rest = rest / d;
      exponent = exponent + 1;
    }
    if (exponent > 0) {
      commonDivisor = gcd(commonDivisor, exponent);
    }
  }
  if (rest > 1) {
    commonDivisor = gcd(commonDivisor, 1); // the leftover prime has exponent 1
  }
  return commonDivisor >= 2;
}

assert.equal(isPerfectPower(64), true);
assert.equal(isPerfectPower(72), false);
assert.equal(isPerfectPower(36), true);
assert.equal(isPerfectPower(2), false); // edge case: the smallest input, a prime
assert.equal(isPerfectPower(1000000), true); // 2^6 x 5^6
assert.equal(isPerfectPower(729), true); // 3^6
assert.equal(isPerfectPower(999966000289), true); // additional test: 999983 squared
assert.equal(isPerfectPower(999999937), false); // a large prime
console.log('Solution 48: all tests passed');
```

**Approach:** If `n = a^k`, then raising the prime factorization of `a` to the power `k` multiplies every exponent by `k`, so every exponent of `n` is a multiple of `k`. Conversely, if the GCD of the exponents is `g >= 2`, then `n` is the `g`-th power of the number made from the primes with exponents divided by `g`. So the test is: factorize, take the GCD of the exponents, and compare with 2. The running GCD starts at 0 because `gcd(0, e)` is `e`. A leftover prime has the exponent 1, which forces the GCD to 1.

**Dry run:** the call `isPerfectPower(72)`, where `72 = 2^3 x 3^2`.

| Step | `d` | `exponent` | `commonDivisor` after | `rest` after |
|---|---|---|---|---|
| start | | | 0 | 72 |
| 1 | 2 | 3 | `gcd(0, 3) = 3` | 9 |
| 2 | 3 (`9 <= 9`, yes) | 2 | `gcd(3, 2) = 1` | 1 |
| 3 | 4 | (`16 <= 1` fails) | 1 | 1 |

`rest` is 1, so there is no leftover. `1 >= 2` is false, so 72 is not a perfect power.

**Time complexity:** O(sqrt(n)) for the factorization; each GCD is O(log) and happens only once per distinct prime.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Any prime has the single exponent 1 and is not a perfect power. A number with several primes of different exponents, such as `2^2 x 3^3`, has GCD 1. The inputs 2 and up are required, since 1 would need a convention.

**Additional test:** `isPerfectPower(999966000289)` returns `true` (also asserted in the code above): it is `999983^2`, and the loop needs about a million trips to reach the prime 999983 and find its exponent 2.

### Solution 49: Seats Around the Table

```js
const assert = require('node:assert/strict');

function seatsVisited(seatCount, step) {
  const visited = [];
  for (let index = 0; index < seatCount; index++) {
    visited.push(false);
  }
  let seat = 0;
  let count = 0;
  while (!visited[seat]) {
    visited[seat] = true;
    count = count + 1;
    seat = (seat + step) % seatCount;
  }
  return count;
}

assert.equal(seatsVisited(10, 4), 5);
assert.equal(seatsVisited(7, 3), 7);
assert.equal(seatsVisited(12, 8), 3);
assert.equal(seatsVisited(5, 5), 1);
assert.equal(seatsVisited(1, 1), 1); // edge case: one seat
assert.equal(seatsVisited(100000, 99999), 100000); // additional test: coprime, every seat is visited
console.log('Solution 49: all tests passed');
```

**Approach:** The array `visited` has one boolean per seat. Starting at seat 0, the loop marks a seat, counts it, and moves `step` seats forward with `% seatCount` for the wrap-around. The walk is a cycle, so the first seat that is already marked is seat 0 again, and then the loop stops. The count is the number of different seats.

**Dry run:** the call `seatsVisited(10, 4)`.

| Check | `seat` | `visited[seat]` before | `count` after | next `seat` |
|---|---|---|---|---|
| 1 | 0 | false | 1 | `(0 + 4) % 10 = 4` |
| 2 | 4 | false | 2 | 8 |
| 3 | 8 | false | 3 | `12 % 10 = 2` |
| 4 | 2 | false | 4 | 6 |
| 5 | 6 | false | 5 | `10 % 10 = 0` |
| 6 | 0 | true | | loop ends, return 5 |

**Time complexity:** O(seatCount / gcd(seatCount, step)), the number of seats visited.

**Space complexity:** O(seatCount) for the `visited` array.

**Edge cases:** `step` equal to `seatCount` (or any multiple) returns to seat 0 at once, giving 1. With one seat the answer is 1. When `step` and `seatCount` are coprime, every seat is visited.

**Additional test:** `seatsVisited(100000, 99999)` returns `100000` (also asserted in the code above).

#### Improved approach: the GCD formula

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function seatsVisitedFormula(seatCount, step) {
  return seatCount / gcd(seatCount, step);
}

function seatsVisitedSimulation(seatCount, step) {
  const visited = [];
  for (let index = 0; index < seatCount; index++) {
    visited.push(false);
  }
  let seat = 0;
  let count = 0;
  while (!visited[seat]) {
    visited[seat] = true;
    count = count + 1;
    seat = (seat + step) % seatCount;
  }
  return count;
}

assert.equal(seatsVisitedFormula(10, 4), 5);
assert.equal(seatsVisitedFormula(7, 3), 7);
assert.equal(seatsVisitedFormula(12, 8), 3);
assert.equal(seatsVisitedFormula(5, 5), 1);
assert.equal(seatsVisitedFormula(1000000000000, 999999999999), 1000000000000); // no array could hold this
for (let seatCount = 1; seatCount <= 30; seatCount++) {
  for (let step = 1; step <= 30; step++) {
    assert.equal(seatsVisitedFormula(seatCount, step), seatsVisitedSimulation(seatCount, step));
  }
}
console.log('Solution 49 (improved): all tests passed');
```

**Trade-offs:** The walk visits the seats `0, step, 2 * step, ...` modulo `seatCount`, and a seat is visited exactly when it is a multiple of `gcd(seatCount, step)`. There are `seatCount / gcd` such seats. The formula takes O(log(min(seatCount, step))) time and O(1) space, so it works for a trillion seats, where an array would not fit in memory. The simulation is slower and larger, but it shows what is happening, and it is how you can check the formula, as the 900 pairs in the nested loop do.

### Solution 50: Perfect Numbers from Mersenne Primes

```js
const assert = require('node:assert/strict');

function isPrime(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

function perfectNumbersFromMersenne(count) {
  const perfect = [];
  let p = 2;
  while (perfect.length < count) {
    const mersenne = 2 ** p - 1;
    if (isPrime(mersenne)) {
      perfect.push(2 ** (p - 1) * mersenne);
    }
    p = p + 1;
  }
  return perfect;
}

function sumOfProperDivisors(n) {
  let total = 0;
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      const partner = n / small;
      if (small !== n) {
        total = total + small;
      }
      if (partner !== small && partner !== n) {
        total = total + partner;
      }
    }
  }
  return total;
}

assert.deepEqual(perfectNumbersFromMersenne(1), [6]);
assert.deepEqual(perfectNumbersFromMersenne(3), [6, 28, 496]);
assert.deepEqual(perfectNumbersFromMersenne(5), [6, 28, 496, 8128, 33550336]); // additional test
for (const number of perfectNumbersFromMersenne(5)) {
  assert.equal(sumOfProperDivisors(number), number); // each really is perfect
}
console.log('Solution 50: all tests passed');
```

**Approach:** For each exponent `p`, `2 ** p - 1` is a candidate Mersenne number. If the square-root test says it is prime, then `2 ** (p - 1) * (2 ** p - 1)` is perfect (Euclid's rule). The `while` condition checks the length of the result list, because there is no way to know in advance how many exponents fail. Failing exponents such as 4 (`15 = 3 x 5`), 6 (`63`) and 11 (`2047 = 23 x 89`) are skipped. The helper at the bottom adds up the proper divisors with factor pairs and confirms that each number found really is perfect.

**Dry run:** the call `perfectNumbersFromMersenne(3)`.

| `p` | `2 ** p - 1` | prime? | action | `perfect` after |
|---|---|---|---|---|
| 2 | 3 | yes | push `2 * 3 = 6` | `[6]` |
| 3 | 7 | yes | push `4 * 7 = 28` | `[6, 28]` |
| 4 | 15 | no (`3 x 5`) | skip | `[6, 28]` |
| 5 | 31 | yes | push `16 * 31 = 496` | `[6, 28, 496]` |

The list has 3 entries, so the loop ends.

**Time complexity:** O(P x sqrt(2^P)) for the primality tests, where P is the last exponent tried (13 for `count = 5`, where the biggest test is on 8191, about 90 trips).

**Space complexity:** O(count) for the result.

**Edge cases:** `count = 1` returns `[6]`. A prime exponent does not guarantee a Mersenne prime (`p = 11` fails), and a non-prime exponent never works. The sixth perfect number (`p = 17`) is 8589869056 and fits, but this problem stops at five.

**Additional test:** `perfectNumbersFromMersenne(5)` ends with `33550336` (also asserted in the code above), and the loop confirms each result with the divisor-sum helper.
