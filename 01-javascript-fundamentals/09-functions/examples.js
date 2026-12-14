// Functions: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert.equal(actual, expected)` line is a claim the lesson makes: it stays silent when
// the claim is true and stops the program with an error when the claim is false.
// This is the practice template from topic 1, opened up and explained.

const assert = require('node:assert/strict');

console.log('=== 1. Define a recipe once, call it many times ===');

function addTax(price, taxPercent) {
  const tax = price * taxPercent / 100;
  return price + tax;
}

// Defining the function ran nothing. Each call below runs the body once.
assert.equal(addTax(200, 25), 250);
assert.equal(addTax(80, 10), 88);
assert.equal(addTax(0, 25), 0);
console.log('addTax(200, 25) is', addTax(200, 25));

console.log('');
console.log('=== 2. Arguments fill the parameters by position ===');

function remainingBudget(budget, spent) {
  return budget - spent;
}

assert.equal(remainingBudget(100, 30), 70);
assert.equal(remainingBudget(30, 100), -70); // same numbers, other order, different answer
assert.equal(remainingBudget(50 + 50, 10 * 3), 70); // each argument is worked out BEFORE the call
console.log('remainingBudget(100, 30) is', remainingBudget(100, 30));

console.log('');
console.log('=== 3. return hands back; console.log only shows ===');

function showDouble(number) {
  console.log('showDouble says:', number * 2);
}

function getDouble(number) {
  return number * 2;
}

const fromShow = showDouble(5); // prints, but nothing comes back
const fromGet = getDouble(5);
assert.equal(fromShow, undefined);
assert.equal(fromGet, 10);
assert.equal(getDouble(5) + 1, 11); // a returned value can be used in more code
console.log('fromShow holds:', fromShow, ' fromGet holds:', fromGet);

function earlyExit(number) {
  return 'stopped here';
  return 'never reached'; // return ends the function, so this line never runs
}
assert.equal(earlyExit(1), 'stopped here');

console.log('');
console.log('=== 4. Default parameters ===');

function tripMinutes(distanceKm, speedKmPerHour = 50, restMinutes = 0) {
  return distanceKm / speedKmPerHour * 60 + restMinutes;
}

assert.equal(tripMinutes(100), 120); // both defaults used
assert.equal(tripMinutes(100, 100), 60); // only the rest default used
assert.equal(tripMinutes(100, undefined, 30), 150); // undefined asks for the default
assert.equal(tripMinutes(100, 50, 0), 120);

function greet(name = 'friend') {
  return 'Hello, ' + name + '!';
}
assert.equal(greet(), 'Hello, friend!');
assert.equal(greet(undefined), 'Hello, friend!');
assert.equal(greet(''), 'Hello, !'); // an empty string is a real value, so no default
console.log(greet(), greet('Maya'));

console.log('');
console.log('=== 5. Functions calling functions ===');

function applyDiscount(price, discountPercent) {
  return price - price * discountPercent / 100;
}

function finalPrice(price, discountPercent, taxPercent) {
  const discounted = applyDiscount(price, discountPercent); // finalPrice pauses here
  return addTax(discounted, taxPercent); // ...and here, until each helper returns
}

assert.equal(applyDiscount(200, 10), 180);
assert.equal(finalPrice(200, 10, 25), 225);
assert.equal(finalPrice(200, 0, 0), 200);
console.log('finalPrice(200, 10, 25) is', finalPrice(200, 10, 25));

console.log('');
console.log('=== 6. Arguments are copies ===');

function addBonus(points) {
  points = points + 10; // changes only this call's own box
  return points;
}

const score = 5;
assert.equal(addBonus(score), 15);
assert.equal(score, 5); // the caller's box was never touched
console.log('score is still', score);

console.log('');
console.log('=== 7. Return inside a loop leaves immediately ===');

function firstFactor(number) {
  for (let candidate = 2; candidate < number; candidate = candidate + 1) {
    if (number % candidate === 0) {
      return candidate; // leaves the loop AND the function
    }
  }
  return number; // no smaller factor found, so the number itself
}

assert.equal(firstFactor(15), 3);
assert.equal(firstFactor(7), 7);
assert.equal(firstFactor(2), 2);
console.log('firstFactor(15) is', firstFactor(15));

console.log('');
console.log('=== 8. Function expressions and functions as values ===');

// A declaration may be called above its own line...
assert.equal(areaOfSquare(5), 25);
function areaOfSquare(side) {
  return side * side;
}

// ...a function expression is stored in a box, and the box exists only once its line has run.
const cube = function (number) {
  return number * number * number;
};
assert.equal(cube(3), 27);

const sameCube = cube; // copying the box copies the function
assert.equal(sameCube(2), 8);
assert.equal(typeof cube, 'function');
console.log('cube(3) is', cube(3), 'and cube itself is', cube);

console.log('');
console.log('All the claims in examples.js are true.');
