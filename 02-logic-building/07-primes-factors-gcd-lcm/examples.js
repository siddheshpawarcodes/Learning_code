'use strict';

// Runnable demonstration for "Divisibility, Factors, Primes, GCD and LCM".
// Run it with:  node examples.js
const assert = require('node:assert/strict');

// 1. Divisibility and factor pairs: test only the small side, the partner is free.
function factorPairs(n) {
  const pairs = [];
  for (let small = 1; small * small <= n; small++) {
    if (n % small === 0) {
      pairs.push([small, n / small]);
    }
  }
  return pairs;
}

console.log('--- 1. Divisibility and factor pairs ---');
console.log('24 % 6 =', 24 % 6, ' 25 % 6 =', 25 % 6);
console.log('factor pairs of 36:', JSON.stringify(factorPairs(36)));
assert.equal(24 % 6 === 0, true);
assert.equal(25 % 6 === 0, false);
assert.deepEqual(factorPairs(30), [[1, 30], [2, 15], [3, 10], [5, 6]]);
assert.deepEqual(factorPairs(36)[4], [6, 6]); // a perfect square: the middle pair repeats

// 2. Prime test: every number versus the square root, with step counts.
function checksEveryNumber(n) {
  let checks = 0;
  for (let d = 2; d < n; d++) {
    checks = checks + 1;
    if (n % d === 0) {
      return { prime: false, checks: checks };
    }
  }
  return { prime: n >= 2, checks: checks };
}

function checksSquareRoot(n) {
  let checks = 0;
  for (let d = 2; d * d <= n; d++) {
    checks = checks + 1;
    if (n % d === 0) {
      return { prime: false, checks: checks };
    }
  }
  return { prime: n >= 2, checks: checks };
}

console.log('--- 2. Trial division step counts ---');
for (const n of [97, 7919, 1000003]) {
  console.log(n, 'checks:', checksEveryNumber(n).checks, 'versus', checksSquareRoot(n).checks);
}
assert.deepEqual(checksEveryNumber(97), { prime: true, checks: 95 });
assert.deepEqual(checksSquareRoot(97), { prime: true, checks: 8 });
assert.deepEqual(checksSquareRoot(1000000007), { prime: true, checks: 31621 });
assert.equal(checksSquareRoot(91).prime, false); // 91 = 7 x 13
assert.equal(checksSquareRoot(1).prime, false);

// 3. Prime factorization: divide out each factor completely, keep the leftover.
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
    factors.push(remaining); // one last prime
  }
  return factors;
}

console.log('--- 3. Prime factorization ---');
console.log('360 =', primeFactors(360).join(' x '));
console.log('600851475143 =', primeFactors(600851475143).join(' x '));
assert.deepEqual(primeFactors(360), [2, 2, 2, 3, 3, 5]);
assert.deepEqual(primeFactors(97), [97]);
assert.deepEqual(primeFactors(600851475143), [71, 839, 1471, 6857]);

// 4. Euclid's GCD, the LCM, and Euclid's step counts.
function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b; // save the remainder before a is overwritten
    a = b;
    b = rest;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b; // divide first, then multiply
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

console.log('--- 4. GCD and LCM ---');
console.log('gcd(48, 18) =', gcd(48, 18), ' lcm(12, 18) =', lcm(12, 18));
console.log('Euclid steps for gcd(1000000, 999999):', euclidSteps(1000000, 999999));
console.log('Euclid steps for two Fibonacci numbers:', euclidSteps(832040, 514229));
assert.equal(gcd(48, 18), 6);
assert.equal(gcd(1071, 462), 21);
assert.equal(gcd(7, 0), 7);
assert.equal(lcm(12, 18), 36);
assert.equal(euclidSteps(1071, 462), 3);
assert.equal(euclidSteps(832040, 514229), 28); // consecutive Fibonacci numbers: the slowest case
assert.equal(12 * 18, gcd(12, 18) * lcm(12, 18)); // a x b = gcd x lcm

// 5. The Sieve of Eratosthenes with an array of booleans, counting the work.
function sieve(limit) {
  const isPrime = [];
  for (let number = 0; number <= limit; number++) {
    isPrime.push(true);
  }
  isPrime[0] = false;
  isPrime[1] = false;
  let crossOuts = 0;
  for (let p = 2; p * p <= limit; p++) {
    if (isPrime[p]) {
      for (let multiple = p * p; multiple <= limit; multiple = multiple + p) {
        isPrime[multiple] = false;
        crossOuts = crossOuts + 1;
      }
    }
  }
  return { isPrime: isPrime, crossOuts: crossOuts };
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

console.log('--- 5. The sieve ---');
const small = sieve(30);
const big = sieve(1000000);
let divisionsNeeded = 0;
for (let n = 2; n <= 1000000; n++) {
  divisionsNeeded = divisionsNeeded + checksSquareRoot(n).checks;
}
console.log('crossings-out up to 30:', small.crossOuts, '| primes up to 30:', countTrue(small.isPrime));
console.log('primes below one million:', countTrue(big.isPrime));
console.log('sieve writes:', big.crossOuts, '| trial-division checks:', divisionsNeeded);
assert.equal(small.crossOuts, 24);
assert.equal(countTrue(small.isPrime), 10);
assert.equal(countTrue(big.isPrime), 78498);
assert.equal(big.crossOuts, 2122048);
assert.equal(divisionsNeeded, 67740404);
console.log('All claims in the lesson were checked.');
