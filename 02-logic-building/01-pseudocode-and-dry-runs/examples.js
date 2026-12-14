'use strict';

// Problem Statements, Pseudocode and Dry Runs: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion; a false claim stops the program.

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

heading('1. Taxi fare: restate, solve by hand, pseudocode, code, test');
// Rules: 3 dollars base plus 2 per km, and every ride costs at least 8 dollars.
function taxiFare(km) {
  let fare = 3 + 2 * km;
  if (fare < 8) {
    fare = 8; // the minimum-fare rule
  }
  return fare;
}
// The by-hand answers from the lesson become the first tests.
assert.equal(taxiFare(1), 8); // 3 + 2 = 5, raised to the minimum
assert.equal(taxiFare(3), 9); // 3 + 6 = 9, already above the minimum
assert.equal(taxiFare(10), 23);
assert.equal(taxiFare(0), 8); // edge case: no distance still costs the minimum
console.log('1 km:', taxiFare(1), '| 3 km:', taxiFare(3), '| 10 km:', taxiFare(10));

heading('2. A loop whose trace table is returned as data');
// Week 1 saves 5 dollars, each later week saves 2 more. Stop when the total reaches the goal.
function savingsTrace(goal) {
  const rows = [];
  let week = 0;
  let saving = 5;
  let total = 0;
  while (total < goal) {
    week = week + 1;
    total = total + saving;
    rows.push([week, saving, total]); // RECORD one row per trip
    saving = saving + 2;
  }
  return rows;
}
const savingsRows = savingsTrace(40);
console.log('week | saving | total');
for (const row of savingsRows) {
  console.log(row.join(' | '));
}
// assert.deepEqual compares arrays element by element (assert.equal would compare identity).
assert.deepEqual(savingsRows, [[1, 5, 5], [2, 7, 12], [3, 9, 21], [4, 11, 32], [5, 13, 45]]);
assert.deepEqual(savingsTrace(0), []); // the first check already fails: zero trips, zero rows

heading('3. A flowchart with its exit in the middle of the loop');
// A hiker climbs by day and slides back at night, except that on the day the top is reached
// the hiker stops. Constraint: climbPerDay > slidePerNight, otherwise the top is never reached.
function daysToTop(hillHeight, climbPerDay, slidePerNight) {
  let height = 0;
  let days = 0;
  let atTop = false;
  while (atTop === false) {
    days = days + 1;
    height = height + climbPerDay;
    if (height >= hillHeight) {
      atTop = true; // leave before sliding back
    } else {
      height = height - slidePerNight;
    }
  }
  return days;
}
console.log('Days to climb a 10 m hill (4 up, 1 back):', daysToTop(10, 4, 1));
assert.equal(daysToTop(10, 4, 1), 3);
assert.equal(daysToTop(3, 4, 1), 1); // reached on the first day
assert.equal(daysToTop(4, 4, 1), 1); // exactly at the top counts

heading('4. Decomposition: three small functions and one that calls them');
function averageOf(scores) {
  let total = 0;
  for (const score of scores) {
    total = total + score;
  }
  return total / scores.length;
}
function letterFor(average) {
  if (average >= 90) {
    return 'A';
  }
  if (average >= 80) {
    return 'B';
  }
  if (average >= 70) {
    return 'C';
  }
  return 'D';
}
function reportLine(name, scores) {
  const average = averageOf(scores);
  const letter = letterFor(average);
  return name + ': ' + letter + ' (' + average.toFixed(1) + ')';
}
console.log(reportLine('Maya', [90, 78, 85, 85]));
console.log(reportLine('Leo', [60, 71]));
assert.equal(averageOf([2, 4]), 3);
assert.equal(letterFor(80), 'B'); // boundary: 80 itself is a B
assert.equal(reportLine('Maya', [90, 78, 85, 85]), 'Maya: B (84.5)');

heading('5. Finding the first wrong row by comparing two traces');
// A ticket price starts at 10, rises by 10 a day, and must never exceed 35.
function priceRowsCorrect(days) {
  const rows = [];
  let price = 10;
  for (let day = 1; day <= days; day++) {
    if (day > 1) {
      price = price + 10;
    }
    if (price > 35) {
      price = 35; // cap AFTER the rise
    }
    rows.push([day, price]);
  }
  return rows;
}
function priceRowsBuggy(days) {
  const rows = [];
  let price = 10;
  for (let day = 1; day <= days; day++) {
    if (price > 35) {
      price = 35; // cap BEFORE the rise: the bug
    }
    if (day > 1) {
      price = price + 10;
    }
    rows.push([day, price]);
  }
  return rows;
}
const expected = priceRowsCorrect(5);
const actual = priceRowsBuggy(5);
let firstWrong = 0;
for (let index = 0; index < expected.length && firstWrong === 0; index++) {
  if (expected[index][1] !== actual[index][1]) {
    firstWrong = index + 1;
  }
}
console.log('expected prices:', expected.map((row) => row[1]).join(', '));
console.log('actual prices:  ', actual.map((row) => row[1]).join(', '));
console.log('first wrong row:', firstWrong);
assert.equal(firstWrong, 4);

console.log('\nAll examples passed.');
