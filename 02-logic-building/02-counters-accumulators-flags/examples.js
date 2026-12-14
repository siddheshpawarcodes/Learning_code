// Runnable examples for the Counters, Accumulators, Flags and State Variables lesson.
// Run with: node examples.js
const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n== ' + title + ' ==');
}

// ---------------------------------------------------------------------------
heading('1. The till: a counter, an accumulator and a running average');
const prices = [12, 8, 22, 6];
let count = 0; // how many items so far
let total = 0; // money so far
for (const price of prices) {
  count = count + 1;
  total = total + price;
  console.log('item', count, 'price', price, 'total', total, 'average', total / count);
}
assert.equal(count, 4);
assert.equal(total, 48);

// Start values mean "nothing yet": a product starts at 1, not 0.
let product = 1;
for (const price of prices) {
  product = product * price;
}
assert.equal(product, 12672);
// With no items, total / count would be 0 / 0, which is NaN: an average needs a guard.
assert.ok(Number.isNaN(0 / 0));

// ---------------------------------------------------------------------------
heading('2. Best so far, with its position');
const temperatures = [-5, -2, -9, -3];
let highest = temperatures[0]; // start from a real value, not from 0
let highestDay = 0;
for (let day = 1; day < temperatures.length; day++) {
  if (temperatures[day] > highest) {
    highest = temperatures[day];
    highestDay = day;
  }
}
console.log('Highest:', highest, 'on day', highestDay);

let wrongHighest = 0; // 0 is bigger than every temperature here
for (const temperature of temperatures) {
  if (temperature > wrongHighest) {
    wrongHighest = temperature;
  }
}
console.log('Wrong start gives:', wrongHighest);
assert.equal(highest, -2);
assert.equal(highestDay, 1);
assert.equal(wrongHighest, 0);

// ---------------------------------------------------------------------------
heading('3. Flags: any and all');
const ages = [21, 34, 17, 40];
let anyUnder18 = false; // "any": no evidence yet
let allAdults = true; // "all": no counterexample yet
for (const age of ages) {
  if (age < 18) {
    anyUnder18 = true;
    allAdults = false;
  }
}
console.log('Anyone under 18?', anyUnder18);
console.log('Everyone an adult?', allAdults);
assert.equal(anyUnder18, true);
assert.equal(allAdults, false);

const nobody = [];
let anyOfNobody = false;
let allOfNobody = true;
for (const age of nobody) {
  if (age < 18) {
    anyOfNobody = true;
    allOfNobody = false;
  }
}
console.log('Empty list:', anyOfNobody, allOfNobody);
assert.deepEqual([anyOfNobody, allOfNobody], [false, true]);

// A toggle flag flips on every trip.
let lampIsOn = false;
for (let press = 1; press <= 3; press++) {
  lampIsOn = !lampIsOn;
}
assert.equal(lampIsOn, true);

// ---------------------------------------------------------------------------
heading('4. Previous value and a streak that resets');
const closing = [10, 12, 13, 11, 12, 14, 15, 15];
let previous = closing[0];
let currentStreak = 0; // rising days in a row, ending today
let bestStreak = 0;
for (let day = 1; day < closing.length; day++) {
  const today = closing[day];
  if (today > previous) {
    currentStreak = currentStreak + 1;
  } else {
    currentStreak = 0;
  }
  if (currentStreak > bestStreak) {
    bestStreak = currentStreak;
  }
  previous = today; // last line: it is the "yesterday" of the next trip
}
console.log('Best rising streak:', bestStreak);
assert.equal(bestStreak, 3);
assert.equal(currentStreak, 0); // the last day was flat, so the streak was reset

// ---------------------------------------------------------------------------
heading('5. A state machine: the turnstile');
const events = ['push', 'coin', 'push', 'coin', 'coin', 'push', 'push'];
let state = 'locked';
let passed = 0;
for (const event of events) {
  if (state === 'locked') {
    if (event === 'coin') {
      state = 'unlocked';
    }
  } else if (state === 'unlocked') {
    if (event === 'push') {
      state = 'locked';
      passed = passed + 1;
    }
  }
  console.log(event, '->', state);
}
console.log('People who passed:', passed);
assert.equal(state, 'locked');
assert.equal(passed, 2);

// ---------------------------------------------------------------------------
heading('6. Resetting per group, and the last group');
const weights = [3, 4, 0, 5, 0, 2, 6]; // a 0 marks the end of one van's load
let vanTotal = 0;
let heaviestVan = 0;
for (const weight of weights) {
  if (weight === 0) {
    if (vanTotal > heaviestVan) {
      heaviestVan = vanTotal;
    }
    vanTotal = 0; // start the next van from nothing
  } else {
    vanTotal = vanTotal + weight;
  }
}
if (vanTotal > heaviestVan) {
  heaviestVan = vanTotal; // the input ended without a final 0
}
console.log('Heaviest van:', heaviestVan);
assert.equal(heaviestVan, 8);
