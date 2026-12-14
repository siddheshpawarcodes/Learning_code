// Searching and Filtering Arrays: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md, and each `assert...` line is a claim the lesson
// makes: silent when true, a stop with an error when false.

const assert = require('node:assert/strict');

console.log('=== 1. Finding a position by hand, and what "not found" looks like ===');

function indexOfHand(items, target) {
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      return index; // early exit: the answer is known
    }
  }
  return -1; // only reached after every slot was checked
}

const guests = ['Ana', 'Ben', 'Cy', 'Di', 'Eli'];
assert.equal(indexOfHand(guests, 'Cy'), guests.indexOf('Cy'));
assert.equal(indexOfHand(guests, 'Zed'), -1);
console.log('Cy is at position', indexOfHand(guests, 'Cy'), '| Zed gives', indexOfHand(guests, 'Zed'));

console.log('=== 2. One loop, any rule: find, findIndex, some, every, filter ===');

function findHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return items[index];
    }
  }
  return undefined;
}

function findIndexHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return index;
    }
  }
  return -1;
}

function someHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      return true;
    }
  }
  return false;
}

function everyHand(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (!rule(items[index], index)) {
      return false;
    }
  }
  return true;
}

function filterHand(items, rule) {
  const kept = [];
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index], index)) {
      kept.push(items[index]);
    }
  }
  return kept;
}

const temperatures = [18, 25, 31, 22, 35, 12];
const isHot = (temperature) => temperature > 30;
assert.equal(findHand(temperatures, isHot), temperatures.find(isHot));
assert.equal(findIndexHand(temperatures, isHot), temperatures.findIndex(isHot));
assert.equal(someHand(temperatures, isHot), temperatures.some(isHot));
assert.equal(everyHand(temperatures, isHot), temperatures.every(isHot));
assert.deepEqual(filterHand(temperatures, isHot), temperatures.filter(isHot));
assert.equal(findHand(temperatures, (t) => t > 99), undefined);
assert.equal(findIndexHand(temperatures, (t) => t > 99), -1);
console.log('the hand-written versions agree with the built-ins');

console.log('=== 3. Empty arrays: some is false, every is true ===');
const isPositive = (n) => n > 0;
assert.equal([].some(isPositive), false);
assert.equal([].every(isPositive), true); // no counterexample exists
assert.equal([].find(isPositive), undefined);
assert.equal([].findIndex(isPositive), -1);
assert.deepEqual([].filter(isPositive), []);
console.log('empty array -> some false, every true, find undefined, findIndex -1, filter []');

console.log('=== 4. Early exit: find stops, filter does not ===');

let checks = 0;
const isBig = (n) => {
  checks = checks + 1;
  return n > 10;
};
const numbers = [3, 12, 5, 40, 7, 8];
assert.equal(numbers.filter(isBig)[0], 12);
assert.equal(checks, 6); // every element was tested
checks = 0;
assert.equal(numbers.find(isBig), 12);
assert.equal(checks, 2); // stopped at the 12
console.log('filter(...)[0] made 6 checks, find made 2');

console.log('=== 5. Traps: position 0, NaN and objects ===');

assert.equal(Boolean(guests.indexOf('Ana')), false); // position 0 is a real answer that an if treats as false
assert.equal(Boolean(guests.indexOf('Zed')), true); // -1 is "true" in an if
assert.equal([NaN].includes(NaN), true);
assert.equal([NaN].indexOf(NaN), -1);
const people = [{ name: 'Ana' }, { name: 'Ben' }];
assert.equal(people.includes({ name: 'Ana' }), false); // a different object
assert.equal(people.some((person) => person.name === 'Ana'), true);
console.log('indexOf("Ana") is 0, includes finds NaN, includes misses equal-looking objects');

console.log('=== 6. Highest, lowest and runner-up in one pass ===');

function summarizeScores(scores) {
  if (scores.length === 0) {
    return null;
  }
  let highest = scores[0];
  let lowest = scores[0];
  let secondHighest = null;
  for (let index = 1; index < scores.length; index++) {
    const score = scores[index];
    if (score > highest) {
      secondHighest = highest; // save before overwriting
      highest = score;
    } else if (score < highest && (secondHighest === null || score > secondHighest)) {
      secondHighest = score;
    }
    if (score < lowest) {
      lowest = score;
    }
  }
  return { highest: highest, lowest: lowest, secondHighest: secondHighest };
}

assert.deepEqual(summarizeScores([72, 95, 88, 95, 60]), { highest: 95, lowest: 60, secondHighest: 88 });
assert.deepEqual(summarizeScores([-5, -2, -9]), { highest: -2, lowest: -9, secondHighest: -5 });
assert.deepEqual(summarizeScores([4, 4]), { highest: 4, lowest: 4, secondHighest: null });
assert.equal(summarizeScores([]), null);
console.log('summary:', summarizeScores([72, 95, 88, 95, 60]));

console.log('=== 7. Objects: find returns the very same object ===');

const products = [
  { id: 'p1', name: 'Pen', price: 3, stock: 10 },
  { id: 'p2', name: 'Notebook', price: 8, stock: 0 },
  { id: 'p3', name: 'Ruler', price: 2, stock: 4 },
  { id: 'p4', name: 'Bag', price: 25, stock: 2 },
];
const ruler = products.find((product) => product.id === 'p3');
assert.equal(ruler, products[2]); // the same object, not a copy
ruler.stock = ruler.stock - 1;
assert.equal(products[2].stock, 3);
assert.equal(products.find((product) => product.id === 'p9'), undefined);
const affordable = products.filter((product) => product.stock > 0 && product.price <= 10);
assert.deepEqual(affordable.map((product) => product.name), ['Pen', 'Ruler']);
assert.equal(affordable[0], products[0]); // filter keeps the same objects
console.log('in stock and at most 10:', affordable.map((product) => product.name).join(', '));
