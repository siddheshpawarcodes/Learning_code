# Divisibility, Factors, Primes, GCD and LCM

> **Phase 2 · Topic 7 of 9 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [Arithmetic Patterns and Basic Mathematical Problem-Solving](../06-arithmetic-patterns-and-math/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Some numbers split into equal parts and some do not. 24 eggs fill four cartons of six with nothing left over. 25 eggs fill four cartons and leave one egg loose. The question "does it divide evenly?" sits under a surprising amount of software. Here is a small case:

```js
const n = 91;
console.log(n % 7);
console.log(n / 7);
```

```output
0
13
```

`91` looks like it could be prime (a number that cannot be split into smaller whole-number parts), but `91 % 7` is `0` and `91 / 7` is `13`. So `91 = 7 x 13`. This topic is about answering questions like that quickly and correctly.

- **Real programs.** Pagination ("how many pages of 20 items?"), packing and cutting problems, repeating schedules (two lights that flash every 12 and 18 seconds), simplifying 18/48 to 3/8, and the table sizes of hash tables (a later topic) all use divisibility. Encryption relies on very large primes; real systems use far cleverer tests than the ones here, but the vocabulary is the same.
- **In DSA and interviews.** "Count primes below n", "GCD of an array", "ugly number", "trailing zeros of a factorial", "add two fractions", "the water-jug puzzle", and cyclic indexes such as `(index + step) % size`.
- **In complexity.** This is the first topic where a better idea changes **how the work grows**. Testing whether `n` is prime by trying every smaller number takes about `n` steps. Stopping at the square root takes about `sqrt(n)`: for `n` near a billion, 31,621 steps instead of a billion. You will count steps with real numbers and feel the difference, a gentle preview of Phase 4.
- **In debugging habits.** `<` versus `<=` at a boundary, the number 1 (not prime), and the number 0 (never a divisor) cause bugs. This topic trains you to test them first.

## B. Prerequisites

- `%`, `/`, `Math.floor` and comparisons ([Operators](../../01-javascript-fundamentals/04-operators/lesson.md)).
- `for` and `while` loops, and `return` from inside a loop ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)).
- Functions with parameters and return values ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- Counters, accumulators and flags ([Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md)), and the digit-peeling loop ([Number and Digit Manipulation](../03-digit-manipulation/lesson.md)).
- Arrays: create, `push`, `array[index]`, `.length`, `.join` ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)). A few problems also use plain objects ([Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- Trace tables ([Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md)) and perfect squares ([Arithmetic Patterns and Basic Mathematical Problem-Solving](../06-arithmetic-patterns-and-math/lesson.md)).

## C. Explanation from zero

### C1. Divisibility, factors and multiples

Take 24 eggs and cartons of 6. Four cartons fill exactly. We say 24 is **divisible** by 6. With 25 eggs one egg is left over, so 25 is not divisible by 6. The remainder operator `%` gives what is left over, so it answers this question directly:

```text
24 % 6 === 0    nothing left over: 6 divides 24
25 % 6 === 1    one left over: 6 does not divide 25
```

**`n % d === 0` means "d divides n evenly".** If 6 divides 24, then 6 is a **factor** (also called a **divisor**) of 24, and 24 is a **multiple** of 6. The factors of 12 are 1, 2, 3, 4, 6 and 12. The multiples of 4 are 4, 8, 12, 16, and so on without end. Every number has 1 and itself as factors. A **proper divisor** of `n` is any factor except `n` itself. A divisor is never 0 (`7 % 0` is `NaN`); this topic uses positive whole numbers.

### C2. Divisibility rules: shortcuts for the eye

Code uses `%`, but these rules show up in puzzles, and two of them reuse the digit loop you know.

| Divisible by | Rule | Example |
|---|---|---|
| 2 | the last digit is 0, 2, 4, 6 or 8 | 3478 |
| 5 | the last digit is 0 or 5 | 4705 |
| 10 | the last digit is 0 | 4700 |
| 4 | the last two digits form a number divisible by 4 | 7316 (16) |
| 3 or 9 | the digit sum is divisible by 3 or 9 | 4707 (4+7+0+7 = 18) |
| 6 | divisible by both 2 and 3 | 4707 is odd, so no |

Why does the digit-sum rule work? Every place value is one more than a multiple of 9 (10 = 9 + 1, 100 = 99 + 1, ...), so `4 x 1000 + 7 x 100 + 0 x 10 + 7` leaves the same remainder as `4 + 7 + 0 + 7` when divided by 3 or 9. The rule for 4 works because 100 is itself divisible by 4, so everything above the last two digits is a whole number of fours.

### C3. Factors come in pairs

Picture 12 square tiles that you want to lay in a rectangle without gaps: 1 row of 12, 2 rows of 6, or 3 rows of 4. Each shape is a **factor pair**: `1 x 12`, `2 x 6`, `3 x 4`. (A rectangle turned on its side is the same pair backwards, so list it once.) The factors of 12 are exactly the numbers in these pairs.

The useful consequence: **one member of every pair is at most the square root of n.** If both were bigger than the square root, their product would be bigger than `n`. So you never search beyond `sqrt(n)`. Find each small factor `d`, and its partner `n / d` comes free. For 36 test 1 to 6 and get `1 x 36`, `2 x 18`, `3 x 12`, `4 x 9`, `6 x 6`. In the last pair both members are the same number, so it is **one** factor, not two; that happens only when `n` is a perfect square.

In code we write the condition as `small * small <= n`. It means the same as `small <= sqrt(n)`, uses only whole-number multiplication, and needs no `Math.sqrt` call.

### C4. Primes, and testing one

A **prime** is a whole number greater than 1 whose only factors are 1 and itself: 2, 3, 5, 7, 11, 13. A whole number greater than 1 that is not prime is **composite**, such as 12 = 3 x 4. **1 is neither** (it has only one factor), and 0 and negatives are not prime. **2 is the only even prime.** Some numbers look prime and are not: 51 = 3 x 17, 57 = 3 x 19, 91 = 7 x 13.

**Trial division** tests a number by trying to divide it: if some `d = 2, 3, 4, ...` divides `n`, then `n` is composite; if none does, `n` is prime. The question is where to stop:

```text
slow way:  try d = 2, 3, ..., n - 1            (about n steps)
fast way:  try d = 2, 3, ... while d * d <= n  (about sqrt(n) steps)
```

The fast way is correct because of C3: a composite `n` has a factor pair whose smaller member is at most `sqrt(n)`, so the search finds it in time. If nothing up to there divides `n`, no pair exists and `n` is prime.

Here is what the two versions do for four primes (the worst case, because a prime never exits early). Example 2 measures these numbers.

| n | checks, every number up to n - 1 | checks, up to the square root |
|---|---|---|
| 97 | 95 | 8 |
| 7,919 | 7,917 | 87 |
| 1,000,003 | 1,000,001 | 999 |
| 1,000,000,007 | about 1,000,000,005 (too slow to run here) | 31,621 |

Multiply `n` by 100 and the slow way does 100 times the work, while the fast way does only about 10 times the work. Phase 4 writes these as O(n) and O(sqrt(n)), where `n` is the value being tested.

### C5. Prime factorization

The **fundamental theorem of arithmetic** says every whole number greater than 1 is a product of primes in exactly one way (ignoring order), like a factor tree at school:

```text
360 = 2 x 2 x 2 x 3 x 3 x 5 = 2^3 x 3^2 x 5
```

The small raised numbers are **exponents**: `2^3` means `2 x 2 x 2`. To find the primes, divide out each small factor completely:

```text
d = 2
while d * d <= n:
    while d divides n:        // divide d out as many times as it fits
        record d
        n = n / d
    d = d + 1
if n > 1:                      // whatever is left is one last prime
    record n
```

Every recorded `d` is prime: when `d` reaches a composite such as 4, its prime parts (2 and 2) are already divided out, so 4 cannot divide `n` any more. The leftover is prime: when the loop ends, `d * d > n` and all smaller primes are gone, so `n` has no factor pair left and is 1 or prime. That is why the last `if n > 1` matters (Mistake 3). Because `n` shrinks as you divide, the loop often stops much sooner than `sqrt` of the original number.

### C6. Greatest common divisor and Euclid's algorithm

The **greatest common divisor** (GCD) of `a` and `b` is the largest number that divides both. The factors of 12 are 1, 2, 3, 4, 6, 12 and those of 18 are 1, 2, 3, 6, 9, 18, so the shared ones are 1, 2, 3, 6 and `gcd(12, 18) = 6`. Two numbers with GCD 1 are **coprime**: they share no factor except 1. 8 and 15 are coprime although neither is prime.

You could count down from the smaller number and stop at the first number that divides both. That works but is slow: `gcd(1000000, 999999)` takes 999,999 steps. About 2,300 years ago Euclid described a much faster way.

**Euclid's algorithm: `gcd(a, b)` equals `gcd(b, a % b)`, and `gcd(a, 0)` is `a`.** Replace the pair by (second number, remainder) until the second number is 0.

*Floor tiles.* A floor is 48 long and 18 wide. Cut off the biggest squares you can: two 18 x 18 squares fit, leaving a 12 x 18 strip. Cut 12 x 12 squares from it: one fits, leaving 6 x 12. Squares of 6 fit exactly. The last square's side, 6, is the biggest square that tiles the whole floor: `gcd(48, 18) = 6`. Each cut is one remainder: `48 % 18 = 12`, `18 % 12 = 6`, `12 % 6 = 0`.

*Why the rule is true.* Suppose `d` divides both `a` and `b`. The remainder `a % b` is `a` minus a whole number of copies of `b`, so `d` divides it too. Hence every common divisor of `a` and `b` divides `b` and `a % b`. The reverse also holds: if `d` divides `b` and `a % b`, it divides `a`, which is a whole number of `b`s plus `a % b`. So `(a, b)` and `(b, a % b)` have the same common divisors, hence the same greatest one. When the second number reaches 0, the answer is the first, because every number divides 0 and the largest divisor of `a` is `a`.

*Why it is fast.* When `a` is at least `b`, the remainder `a % b` is less than half of `a`. (If `b` is at most half of `a`, the remainder is less than `b`. Otherwise the remainder is `a - b`, which is less than half.) So the larger number at least halves every two steps, and numbers near a billion need at most about 60 steps. Like a digit loop, the work follows the number of digits, not the size of the value.

### C7. Least common multiple

The **least common multiple** (LCM) of `a` and `b` is the smallest positive number that both divide. Two buses leave every 12 and every 18 minutes. They leave together now and again after `lcm(12, 18) = 36` minutes.

No new algorithm is needed. Multiplying `a` and `b` counts their shared part twice, and the GCD is that shared part, so `a x b = gcd x lcm` (check: `12 x 18 = 216 = 6 x 36`). Rearranged:

```text
lcm(a, b) = a / gcd(a, b) * b
```

Divide **first**: `a / gcd(a, b)` is always a whole number, and small numbers stay exact (Mistake 6). For a list, combine two at a time: `lcm(lcm(a, b), c)`.

### C8. Perfect, abundant and deficient numbers

Add up the proper divisors of `n` and compare the total with `n`: equal is **perfect** (6 = 1 + 2 + 3), greater is **abundant** (12: 1 + 2 + 3 + 4 + 6 = 16), smaller is **deficient** (8: 1 + 2 + 4 = 7; every prime has the sum 1). Factor pairs get the total in `sqrt(n)` steps: for each small factor add `d` and its partner `n / d`, once if they are equal, and leave out `n` itself.

### C9. The Sieve of Eratosthenes

Suppose you want **every** prime up to 100. Testing each number separately repeats a lot of work. Eratosthenes (Greek, about 240 BC) had a better idea. Write the numbers 2 to 100 on paper. The first one not crossed out, 2, is prime: cross out all its multiples. The next one not crossed out, 3, is prime: cross out its multiples. Repeat. What is never crossed out is exactly the primes. Like a kitchen sieve, the composites fall through.

In code the paper is a plain array of booleans where the **index is the number**: `isPrime[i]` is `true` while `i` is still a candidate, `false` when it is crossed out (or is 0 or 1). Two details save work. For a prime `p`, start crossing out at `p * p`: the smaller multiples (`2p`, `3p`, ...) have a smaller prime factor and were crossed out in an earlier round. And stop the outer loop when `p * p > limit`. Dry run 4 shows 30.

For all numbers up to 1,000,000, trial division with the square-root rule performs about 67.7 million divisions in total; the sieve performs about 2.1 million crossings-out. The price is memory: one slot per number, so O(limit) space, where trial division needs almost none. The sieve's time is O(n log log n), only a little more than n.

## D. Syntax and rules

### D1. The divisibility test

```text
n % d === 0
```

`%` gives the remainder after dividing `n` by `d`, and `=== 0` asks whether nothing was left. Never use `/` for this (Mistake 4), and `d` must not be 0. For negatives, `-12 % 4` is `-0`, and `-0 === 0` is `true`, so the test still works; other remainders keep the sign of the left number (`-12 % 5` is `-2`).

### D2. Four loop shapes

```js
const n = 36;

// 1. try every candidate (simple, slow): all factors
for (let d = 1; d <= n; d++) {
  if (n % d === 0) { /* d is a factor */ }
}

// 2. try only the small side of each pair: about sqrt(n) trips
for (let small = 1; small * small <= n; small++) {
  if (n % small === 0) { /* small and n / small are factors */ }
}

// 3. divide out: the inner loop removes every copy of d
let remaining = n;
for (let d = 2; d * d <= remaining; d++) {
  while (remaining % d === 0) {
    remaining = remaining / d;
  }
}

// 4. Euclid: replace (a, b) by (b, a % b) until b is 0
let a = 48;
let b = 18;
while (b !== 0) {
  const rest = a % b;
  a = b;
  b = rest;
}
```

In shape 4, save `a % b` in `rest` **first**; overwriting `a` before using it breaks the remainder (Mistake 5). Shape 1 includes `n` itself because `n` is a factor of itself; a prime test starts at 2 and does not need to go that far.

### D3. Whole-number division, and the sieve's array

`n / d` is a whole number when `d` divides `n`, so it is safe for partners and for dividing out. For the quotient of an inexact division use `Math.floor(n / d)`. A sieve array is made with a loop and `push`, and slots change by index:

```js
const flags = [];
for (let number = 0; number <= 5; number++) {
  flags.push(true);
}
flags[0] = false;
flags[1] = false;
console.log(flags);
```

```output
[ false, false, true, true, true, true ]
```

### D4. Rules, with reasons

1. **Know the smallest legal input.** Primes start at 2; `isPrime(0)`, `isPrime(1)` and negatives are `false` (Mistake 1).
2. **Loop while `d * d <= n`.** With `<` the squares of primes slip through (Mistake 2).
3. **Keep the leftover.** After the factorization loop, `remaining > 1` is a prime factor (Mistake 3).
4. **Start the sieve's crossing-out at `p * p`**, never at `p` (Mistake 7).
5. **Divide before you multiply in the LCM**: `a / gcd * b`.
6. **Say what zero does.** `gcd(n, 0)` is `n`, `gcd(0, 0)` is 0 by convention, and any LCM with 0 is 0.
7. **Cost** (`n` is the value tested, `limit` the sieve limit): trial division O(sqrt(n)) time, O(1) auxiliary space; factorization O(sqrt(n)) worst case; Euclid O(log(min(a, b))) steps, O(1) space; sieve O(limit log log limit) time, O(limit) space. Real speed depends on the engine, but the shapes explain why one method beats another.

## E. Code examples

### Example 1: Factors and factor pairs

**Problem in words.** List every factor of 30 the slow way, then the factor pairs of 30 and 36 using only the small side.

**Plan.** The slow way tests every `d` from 1 to `n`. The pair way tests `small` while `small * small <= n`; the partner is `n / small`.

```js
function listFactors(n) {
  const factors = [];
  for (let d = 1; d <= n; d++) {
    if (n % d === 0) {
      factors.push(d);
    }
  }
  return factors;
}

function factorPairs(n) {
  const pairs = [];
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      pairs.push([small, n / small]);
    }
  }
  return pairs;
}

console.log(listFactors(30).join(' '));
console.log(factorPairs(30));
console.log(factorPairs(36));
```

```output
1 2 3 5 6 10 15 30
[ [ 1, 30 ], [ 2, 15 ], [ 3, 10 ], [ 5, 6 ] ]
[ [ 1, 36 ], [ 2, 18 ], [ 3, 12 ], [ 4, 9 ], [ 6, 6 ] ]
```

**Line by line.**

1. `factors` is the collecting box; `d <= n` includes `n`, a factor of itself.
2. `if (n % d === 0)` is the divisibility test, and `push` keeps the passing `d`.
3. `factorPairs` loops only while `small * small <= n`: for 30, `small` runs 1 to 5, because `6 * 6 = 36` is too big.
4. `pairs.push([small, n / small])` stores both members; `n / small` is whole because `small` divides `n`.
5. For 36 the loop reaches `small = 6` and stores `[6, 6]`: one factor, listed once.

### Example 2: Is it prime? Two ways, with step counts

**Problem in words.** Test primality by trial division, once trying every number below `n` and once stopping at the square root, and count the checks.

**Plan.** Both functions return an object with the answer and a `checks` counter that goes up before every remainder test. They exit early when a factor is found.

```js
function isPrimeEveryNumber(n) {
  if (n < 2) {
    return { prime: false, checks: 0 };
  }
  let checks = 0;
  for (let d = 2; d < n; d++) {
    checks = checks + 1;
    if (n % d === 0) {
      return { prime: false, checks: checks };
    }
  }
  return { prime: true, checks: checks };
}

function isPrimeToSquareRoot(n) {
  if (n < 2) {
    return { prime: false, checks: 0 };
  }
  let checks = 0;
  for (let d = 2; d * d <= n; d++) {
    checks = checks + 1;
    if (n % d === 0) {
      return { prime: false, checks: checks };
    }
  }
  return { prime: true, checks: checks };
}

for (const n of [97, 7919, 1000003]) {
  const slow = isPrimeEveryNumber(n);
  const fast = isPrimeToSquareRoot(n);
  console.log(n, 'prime?', fast.prime, '| every number:', slow.checks, '| square root:', fast.checks);
}
console.log(isPrimeToSquareRoot(1000000007));
console.log(isPrimeToSquareRoot(91));
```

```output
97 prime? true | every number: 95 | square root: 8
7919 prime? true | every number: 7917 | square root: 87
1000003 prime? true | every number: 1000001 | square root: 999
{ prime: true, checks: 31621 }
{ prime: false, checks: 6 }
```

**Line by line.**

1. `if (n < 2)` answers at once for 0, 1 and negatives: not prime, no checks.
2. `d` starts at 2, because 1 divides everything and tells us nothing.
3. The two functions differ only in the loop condition: `d < n` versus `d * d <= n`.
4. A hit (`n % d === 0`) returns `prime: false` at once. Falling out of the loop means `prime: true`.
5. 91 is caught at `d = 7`, the sixth check, as Dry run 1 shows.

### Example 3: Prime factorization

**Problem in words.** Write `primeFactors(n)`, returning the prime factors in order with repeats: 360 gives 2, 2, 2, 3, 3, 5.

**Plan.** The divide-out pseudocode of C5, with a variable `remaining` that shrinks.

```js
function primeFactors(n) {
  const factors = [];
  let remaining = n;
  let divisor = 2;
  while (divisor * divisor <= remaining) {
    while (remaining % divisor === 0) {
      factors.push(divisor);
      remaining = remaining / divisor;
    }
    divisor = divisor + 1;
  }
  if (remaining > 1) {
    factors.push(remaining);
  }
  return factors;
}

console.log(primeFactors(360).join(' x '));
console.log(primeFactors(84).join(' x '));
console.log(primeFactors(97).join(' x '));
console.log(primeFactors(600851475143).join(' x '));
```

```output
2 x 2 x 2 x 3 x 3 x 5
2 x 2 x 3 x 7
97
71 x 839 x 1471 x 6857
```

**Line by line.**

1. `remaining` is the part of `n` not yet explained by recorded primes.
2. The outer `while` tries one `divisor` after another while `divisor * divisor <= remaining`.
3. The inner `while` divides out **every** copy: 360 is divided by 2 three times before moving on.
4. `if (remaining > 1)` pushes the last prime: 7 for 84; for 97 the loop finds nothing and 97 itself is the answer.
5. The last line factors a twelve-digit number in about 1,470 trips of the outer loop, because `remaining` shrinks as primes come out. Counting every number up to it would take about 600 billion steps.

### Example 4: GCD, LCM and step counts

**Problem in words.** Write `gcd` with Euclid's algorithm and `lcm` from it, and compare the steps with the count-down method.

**Plan.** The Euclid loop of D2 shape 4, plus `lcm = a / gcd * b`, and two helpers that count steps.

```js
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

function euclidSteps(a, b) {
  let steps = 0;
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
    steps = steps + 1;
  }
  return steps;
}

function countdownSteps(a, b) {
  let steps = 0;
  for (let d = Math.min(a, b); d >= 1; d--) {
    steps = steps + 1;
    if (a % d === 0 && b % d === 0) {
      return steps;
    }
  }
  return steps;
}

console.log('gcd(12, 18) =', gcd(12, 18), ' lcm(12, 18) =', lcm(12, 18));
console.log('gcd(1071, 462) =', gcd(1071, 462));
console.log('Euclid steps:', euclidSteps(1071, 462), ' countdown steps:', countdownSteps(1071, 462));
console.log('Euclid steps:', euclidSteps(1000000, 999999), ' countdown steps:', countdownSteps(1000000, 999999));
console.log('gcd(7, 0) =', gcd(7, 0), ' gcd(0, 7) =', gcd(0, 7));
```

```output
gcd(12, 18) = 6  lcm(12, 18) = 36
gcd(1071, 462) = 21
Euclid steps: 3  countdown steps: 442
Euclid steps: 2  countdown steps: 999999
gcd(7, 0) = 7  gcd(0, 7) = 7
```

**Line by line.**

1. `while (b !== 0)` runs until the second number is 0; then `a` is the answer.
2. `const rest = a % b;` saves the remainder **before** `a` is overwritten; `a = b; b = rest;` shifts the pair.
3. `lcm` divides first (`a / gcd(a, b)`) and multiplies by `b` afterwards.
4. `euclidSteps` is the same loop with a counter. `countdownSteps` counts the numbers tried from the smaller input downwards: 442 against 3 for `1071` and `462`.
5. `gcd(0, 7)` works: the first step computes `0 % 7 = 0` and swaps, giving `gcd(7, 0)`.

### Example 5: The Sieve of Eratosthenes

**Problem in words.** Return every prime up to a limit using an array of booleans, and count the primes below one million.

**Plan.** Make `limit + 1` slots, all `true`; set 0 and 1 to `false`; for each still-`true` `p` with `p * p <= limit`, cross out `p * p`, `p * p + p`, ...; collect the indexes that stayed `true`.

```js
function sieveOfEratosthenes(limit) {
  const isPrime = [];
  for (let number = 0; number <= limit; number++) {
    isPrime.push(true);
  }
  isPrime[0] = false;
  isPrime[1] = false;
  for (let p = 2; p * p <= limit; p++) {
    if (isPrime[p]) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        isPrime[multiple] = false;
      }
    }
  }
  return isPrime;
}

function collectPrimes(isPrime) {
  const primes = [];
  for (let number = 0; number < isPrime.length; number++) {
    if (isPrime[number]) {
      primes.push(number);
    }
  }
  return primes;
}

console.log(collectPrimes(sieveOfEratosthenes(30)).join(' '));
console.log(collectPrimes(sieveOfEratosthenes(100)).length);
console.log(collectPrimes(sieveOfEratosthenes(1000000)).length);
```

```output
2 3 5 7 11 13 17 19 23 29
25
78498
```

**Line by line.**

1. The first loop fills the array: slot `number` starts `true` ("still a candidate"), for indexes 0 to `limit`.
2. `isPrime[0] = false; isPrime[1] = false;` remove the two numbers that are not prime.
3. The outer `for` visits `p` while `p * p <= limit`, and `if (isPrime[p])` skips numbers already crossed out.
4. The inner loop writes `false` into every multiple of `p`, from `p * p` in steps of `p`.
5. `collectPrimes` keeps the index of every `true`: 25 primes up to 100, and 78,498 up to a million.

## F. Manual dry runs

### Dry run 1: `isPrime(91)` by trial division

Loop: `for (d = 2; d * d <= n; d++)` with the test `n % d === 0`.

| Trip | `d` | `d * d <= 91`? | `91 % d` | Result |
|---|---|---|---|---|
| 1 | 2 | 4, yes | 1 | no hit |
| 2 | 3 | 9, yes | 1 | no hit |
| 3 | 4 | 16, yes | 3 | no hit |
| 4 | 5 | 25, yes | 1 | no hit |
| 5 | 6 | 36, yes | 1 | no hit |
| 6 | 7 | 49, yes | 0 | hit: return `false` |

Six checks. The loop was allowed to reach `d = 9` (`10 * 10 = 100` is the first value to fail), but the hit at 7 ended it sooner. 91 is composite: 7 x 13.

### Dry run 2: `primeFactors(84)`

| Step | `divisor` | `divisor * divisor <= remaining`? | `remaining % divisor` | Action | `remaining` after | `factors` |
|---|---|---|---|---|---|---|
| 1 | 2 | 4 <= 84, yes | 0 | push 2, divide | 42 | `[2]` |
| 2 | 2 | (inner loop) | 0 | push 2, divide | 21 | `[2, 2]` |
| 3 | 2 | (inner loop) | 1 | stop; `divisor` becomes 3 | 21 | `[2, 2]` |
| 4 | 3 | 9 <= 21, yes | 0 | push 3, divide | 7 | `[2, 2, 3]` |
| 5 | 3 | (inner loop) | 1 | stop; `divisor` becomes 4 | 7 | `[2, 2, 3]` |
| 6 | 4 | 16 <= 7, no | | outer loop ends | 7 | `[2, 2, 3]` |
| 7 | | `remaining > 1` | | push 7 | 7 | `[2, 2, 3, 7]` |

The result is `2 x 2 x 3 x 7 = 84`.

### Dry run 3: `gcd(48, 18)`

| Check | `a` | `b` | `b !== 0`? | `rest = a % b` | pair after |
|---|---|---|---|---|---|
| 1 | 48 | 18 | yes | 12 | (18, 12) |
| 2 | 18 | 12 | yes | 6 | (12, 6) |
| 3 | 12 | 6 | yes | 0 | (6, 0) |
| 4 | 6 | 0 | no | (skipped) | return 6 |

These are the three cuts of the floor in C6. Every pair in the table has the same common divisors: 1, 2, 3 and 6 (as far as they fit).

### Dry run 4: the sieve for limit 30

Start with `isPrime[2]` to `isPrime[30]` all `true`. The outer loop runs for `p = 2, 3, 4, 5` (`6 * 6 = 36 > 30` ends it):

| `p` | Still `true`? | Crossed out, starting at `p * p` | Writes |
|---|---|---|---|
| 2 | yes | 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30 | 14 |
| 3 | yes | 9, 12, 15, 18, 21, 24, 27, 30 | 8 |
| 4 | no (crossed out by 2) | skipped | 0 |
| 5 | yes | 25, 30 | 2 |

Numbers such as 12 and 30 are crossed out more than once, which is harmless. What stays `true`: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29. Total writes: 24.

## G. Common mistakes

### Mistake 1: Treating 1, 0 and negatives as prime

**What you will see.** A prime test that says yes for numbers that cannot be prime.

```js
function isPrimeForgetful(n) {
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}
console.log(isPrimeForgetful(1), isPrimeForgetful(0), isPrimeForgetful(-7));
```

```output
true true true
```

**Why.** For 1, 0 and negatives `d * d <= n` is false at once, so the loop never runs and the function falls through to `return true`.

**Fix.** Start with `if (n < 2) { return false; }`.

### Mistake 2: Stopping one step early with `<`

**What you will see.** Squares of primes such as 9, 25 and 49 are reported as prime.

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
console.log(isPrimeShortLoop(9), isPrimeShortLoop(25), isPrimeShortLoop(49), isPrimeShortLoop(11));
```

```output
true true true true
```

**Why.** For `n = 9` the only factor to find is 3, in the pair `3 x 3`. With `d * d < n`, the trip for `d = 3` has `9 < 9`, which is false, so 3 is never tested. The first three answers are wrong; only 11 is right.

**Fix.** Use `d * d <= n`.

### Mistake 3: Losing the last prime factor

**What you will see.** Factors that multiply to something smaller than `n`.

```js
function primeFactorsNoLeftover(n) {
  const factors = [];
  let remaining = n;
  for (let d = 2; d * d <= remaining; d++) {
    while (remaining % d === 0) {
      factors.push(d);
      remaining = remaining / d;
    }
  }
  return factors;
}
console.log(primeFactorsNoLeftover(14), primeFactorsNoLeftover(97));
```

```output
[ 2 ] []
```

**Why.** After dividing out 2, `remaining` is 7. The loop stops (`3 * 3 > 7`) and 7 is never recorded. A prime such as 97 gives an empty list.

**Fix.** After the loop: `if (remaining > 1) { factors.push(remaining); }`.

### Mistake 4: Using `/` instead of `%` to test divisibility

**What you will see.** A test that is never true.

```js
console.log(12 / 4 === 0, 12 / 5 === 0);
console.log(12 % 4 === 0, 12 % 5 === 0);
```

```output
false false
true false
```

**Why.** `12 / 4` is `3`, the quotient. Only the remainder is 0 when something divides evenly.

**Fix.** Always `n % d === 0`.

### Mistake 5: Overwriting `a` before using it in Euclid's loop

**What you will see.** `gcd(48, 18)` returns 18 instead of 6.

```js
function gcdWrongOrder(a, b) {
  while (b !== 0) {
    a = b;
    b = a % b;
  }
  return a;
}
console.log(gcdWrongOrder(48, 18));
```

```output
18
```

**Why.** After `a = b` both variables hold 18, so `b = a % b` is `18 % 18 = 0`. The original `a` was lost before the remainder was computed.

**Fix.** Save first: `const rest = a % b; a = b; b = rest;`.

### Mistake 6: Multiplying before dividing in the LCM

**What you will see.** An LCM that is off by a tiny fraction.

```js
function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}
const a = 189812534;
const b = 379625068;
const g = gcd(a, b);
console.log((a * b) / g);
console.log((a / g) * b);
```

```output
379625067.99999994
379625068
```

**Why.** JavaScript stores whole numbers exactly only up to `Number.MAX_SAFE_INTEGER`, 9,007,199,254,740,991 (about 9 x 10^15). Here `a * b` is about 7.2 x 10^16, beyond that limit, so digits are lost before the division. Dividing first keeps every number small.

**Fix.** Write `a / gcd(a, b) * b`.

### Mistake 7: Crossing out the prime itself in the sieve

**What you will see.** Small primes missing from the answer.

```js
function sieveBroken(limit) {
  const isPrime = [];
  for (let number = 0; number <= limit; number++) {
    isPrime.push(number >= 2);
  }
  for (let p = 2; p * p <= limit; p++) {
    if (isPrime[p]) {
      for (let multiple = p; multiple <= limit; multiple = multiple + p) {
        isPrime[multiple] = false;
      }
    }
  }
  const primes = [];
  for (let number = 0; number <= limit; number++) {
    if (isPrime[number]) {
      primes.push(number);
    }
  }
  return primes;
}
console.log(sieveBroken(30).join(' '));
```

```output
7 11 13 17 19 23 29
```

**Why.** The inner loop starts at `multiple = p`, so it writes `false` into `p` itself: 2, 3 and 5 vanish. Primes above the square root survive only because the outer loop never reaches them.

**Fix.** Start the inner loop at `p * p`. Also set `isPrime[0]` and `isPrime[1]` to `false`; left `true`, they appear in the list of primes.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Draw the table of `a`, `b` and `rest` first.

```js
let a = 84;
let b = 36;
let steps = 0;
while (b !== 0) {
  const rest = a % b;
  a = b;
  b = rest;
  steps = steps + 1;
}
console.log(a, steps);
```

<details>
<summary>Check your answer</summary>

It prints `12 2`.

| Check | `a` | `b` | `rest` | pair after | `steps` |
|---|---|---|---|---|---|
| 1 | 84 | 36 | 12 | (36, 12) | 1 |
| 2 | 36 | 12 | 0 | (12, 0) | 2 |
| 3 | 12 | 0 | (loop ends) | | 2 |

`gcd(84, 36) = 12`, found in 2 steps.

</details>

### Guided exercise 2: Find and fix the bug

`factorsByPairs(36)` should return `[1, 2, 3, 4, 6, 9, 12, 18, 36]`, but 6 appears twice and the order is wrong. Fix it.

```text
function factorsByPairs(n) {
  const factors = [];
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      factors.push(small);
      factors.push(n / small);
    }
  }
  return factors;
}
```

<details>
<summary>Check your answer</summary>

For `small = 6`, `small` and `n / small` are both 6, so it is pushed twice (C3). Pushing partners straight after their small factor also mixes the order. Keep the partners in a second list and add it backwards at the end:

```js
const assert = require('node:assert/strict');

function factorsByPairs(n) {
  const smallFactors = [];
  const largeFactors = [];
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      smallFactors.push(small);
      if (small !== n / small) {
        largeFactors.push(n / small);
      }
    }
  }
  for (let index = largeFactors.length - 1; index >= 0; index--) {
    smallFactors.push(largeFactors[index]);
  }
  return smallFactors;
}

assert.deepEqual(factorsByPairs(36), [1, 2, 3, 4, 6, 9, 12, 18, 36]);
assert.deepEqual(factorsByPairs(13), [1, 13]);
assert.deepEqual(factorsByPairs(1), [1]);
console.log('factorsByPairs works');
```

```output
factorsByPairs works
```

Small factors arrive in increasing order and their partners in decreasing order, so the partners are added backwards.

</details>

### Guided exercise 3: Fill in the template

Complete `lcmOfThree` so that `lcmOfThree(4, 6, 10)` returns `60`. The helpers are given.

```js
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

function lcmOfThree(a, b, c) {
  // TODO: combine the helpers, two numbers at a time
}
```

<details>
<summary>Check your answer</summary>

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

function lcmOfThree(a, b, c) {
  return lcm(lcm(a, b), c);
}

assert.equal(lcmOfThree(4, 6, 10), 60);
assert.equal(lcmOfThree(2, 3, 5), 30);
assert.equal(lcmOfThree(7, 7, 7), 7);
console.log('lcmOfThree works');
```

```output
lcmOfThree works
```

`lcm(4, 6)` is 12, and `lcm(12, 10)` is 60.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with the divisibility test, the divisibility rules and listing factors, move through simple prime tests, brute-force GCD and LCM and the square-root rule, then Euclid's algorithm, prime factorization and fractions. The middle problems count steps to compare methods and build the sieve. The last ones put it all to work: factorial trailing zeros, smallest-prime-factor tables, amicable pairs, perfect powers and a seating-circle puzzle.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a trace table before you code anything in **21 to 30**. For **31 to 50**, write the plan in plain steps first, and attempt each problem before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can test divisibility with `%` and say why `/` is the wrong operator.
- [ ] I can list the factors and the factor pairs of a number, and say why the loop can stop at the square root.
- [ ] I can write `isPrime` with `d * d <= n` and handle 0, 1, 2 and negatives.
- [ ] I can say how many checks the slow and the fast prime test make for a prime near a million, and why.
- [ ] I can write prime factorization with the divide-out loop and the leftover step, and trace it in a table.
- [ ] I can write Euclid's algorithm from memory and explain why `gcd(a, b) = gcd(b, a % b)`.
- [ ] I can compute the LCM from the GCD, dividing first, and explain why.
- [ ] I can classify a number as perfect, abundant or deficient using factor pairs.
- [ ] I can build the Sieve of Eratosthenes with an array of booleans, starting at `p * p`, and explain its two stopping rules.
- [ ] I can state the time and space cost of trial division, Euclid's algorithm and the sieve, and say what `n` means in each.

## K. Revision

### Recap

`n % d === 0` means `d` divides `n`, and factors come in pairs `(d, n / d)` with one member at most the square root. A prime has exactly two factors, and trial division needs only `d * d <= n`: about `sqrt(n)` steps instead of `n`. Prime factorization divides out each factor completely and keeps a leftover above 1. Euclid's algorithm replaces `(a, b)` by `(b, a % b)` because both pairs share the same common divisors, and finishes in a few dozen steps. The LCM is `a / gcd * b`. The sieve crosses out multiples in an array of booleans, starting at `p * p`, to list all primes up to a limit with far fewer steps than testing each number alone.

### Rules to remember

- `n % d === 0` tests divisibility. Never divide by 0, and never use `/` for this test.
- Factor pairs: `small * small <= n`, partner `n / small`.
- Primes start at 2. Prime test loop: `d * d <= n`, never `<`.
- Factorization: divide out completely, then push `remaining` if it is above 1.
- Euclid: `rest = a % b; a = b; b = rest;` until `b` is 0; the answer is `a`.
- LCM: `a / gcd(a, b) * b`.
- Sieve: `limit + 1` slots, 0 and 1 `false`, cross out from `p * p` while `p * p <= limit`.
- Cost: trial division O(sqrt(n)); Euclid O(log(min(a, b))); sieve O(limit log log limit) time and O(limit) space.

### Self-test

**1.** What does `91 % 7` tell you, and what are the factor pairs of 91?

<details>
<summary>Answer</summary>

`91 % 7` is `0`, so 7 divides 91 and 91 is not prime. The pairs are `1 x 91` and `7 x 13` (the loop stops at `small = 9`, because `10 * 10 = 100` is more than 91).

</details>

**2.** Why can a prime test stop at `d * d <= n`? What goes wrong with `d * d < n` for `n = 25`?

<details>
<summary>Answer</summary>

A composite `n` has a factor pair with one member at most `sqrt(n)`, so a divisor is found by then. With `<`, the trip for `d = 5` is skipped (`25 < 25` is false), so the only divisor is missed and 25 is reported prime.

</details>

**3.** Trace `gcd(30, 12)` and give the number of steps.

<details>
<summary>Answer</summary>

`30 % 12 = 6`, so the pair becomes (12, 6); `12 % 6 = 0`, so it becomes (6, 0). The answer is 6, in 2 steps.

</details>

**4.** What is `lcm(12, 18)`, and why is `a * b / gcd` risky for big inputs?

<details>
<summary>Answer</summary>

`gcd(12, 18) = 6`, so the LCM is `12 / 6 * 18 = 36`. The product `a * b` can pass `Number.MAX_SAFE_INTEGER` even when the LCM is small, and digits are lost. Dividing first keeps the numbers small.

</details>

**5.** In the sieve, why does the inner loop start at `p * p`, and why does the outer loop stop when `p * p > limit`?

<details>
<summary>Answer</summary>

Multiples of `p` below `p * p` (such as `2p` and `3p`) have a smaller prime factor and were crossed out in an earlier round. Once `p * p` is greater than `limit`, `p` has no uncrossed multiple left, and the same holds for every larger `p`.

</details>

**Previous:** [Arithmetic Patterns and Basic Mathematical Problem-Solving](../06-arithmetic-patterns-and-math/lesson.md) · **Next:** [Basic Recursion Intuition](../08-recursion-intuition/lesson.md)
