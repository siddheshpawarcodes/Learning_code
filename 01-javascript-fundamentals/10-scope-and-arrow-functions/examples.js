// Scope and Arrow Functions: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md. Each
// `assert.equal(actual, expected)` line is a claim the lesson makes: it stays silent when
// the claim is true and stops the program with an error when it is false.

const assert = require('node:assert/strict');

console.log('=== 1. Scope: global, function and block ===');

const TAX_RATE = 0.25; // global: every function in this file can read it

function receiptTotal(price, quantity) {
  const subtotal = price * quantity; // local to receiptTotal
  let discount = 0; // declared OUTSIDE the if, because we need it after the block
  if (quantity >= 3) {
    const bulkDiscount = 5; // block scope: exists only inside these braces
    discount = bulkDiscount; // assigns to the function's box, found by looking outward
  }
  const taxable = subtotal - discount;
  return taxable + taxable * TAX_RATE;
}

assert.equal(receiptTotal(10, 2), 25);
assert.equal(receiptTotal(10, 4), 43.75);
// typeof is a safe visibility test: it says 'undefined' instead of crashing.
assert.equal(typeof subtotal, 'undefined'); // a function local is invisible out here
assert.equal(typeof bulkDiscount, 'undefined'); // so is a block local
assert.equal(typeof TAX_RATE, 'number');
console.log('receiptTotal(10, 4) =', receiptTotal(10, 4));

console.log('');
console.log('=== 2. Shadowing: the same name, a different box ===');

const label = 'outer';

function showLabel() {
  const label = 'inner'; // a new box that hides the global one inside this function
  return label;
}

assert.equal(showLabel(), 'inner');
assert.equal(label, 'outer'); // the global box was never touched
console.log('showLabel() gives', showLabel(), 'and the global label is still', label);

console.log('');
console.log('=== 3. var leaks out of blocks, let does not ===');

function countWithVar() {
  for (var step = 0; step < 3; step = step + 1) {
    var doubled = step * 2;
  }
  return step + doubled; // both boxes belong to the whole function: 3 + 4
}

function countWithLet() {
  for (let step = 0; step < 3; step = step + 1) {
    const doubled = step * 2;
  }
  return typeof step + ' ' + typeof doubled; // both are gone after the loop
}

assert.equal(countWithVar(), 7);
assert.equal(countWithLet(), 'undefined undefined');
console.log('var version:', countWithVar(), ' let version:', countWithLet());

console.log('');
console.log('=== 4. Hoisting and the temporal dead zone ===');

// A function declaration is ready before its line, so it can be called above its definition.
assert.equal(welcome('Maya'), 'Welcome, Maya!');
function welcome(name) {
  return 'Welcome, ' + name + '!';
}

// A var exists from the start but holds undefined until its line runs.
assert.equal(oldStyle, undefined);
var oldStyle = 'filled';
assert.equal(oldStyle, 'filled');

// A const name is locked until its line runs. This function only USES triple, and it is
// called after the const line has run, so it works. Calling it earlier would be an error.
function tripleFour() {
  return triple(4);
}
const triple = (n) => n * 3;
assert.equal(tripleFour(), 12);
console.log('welcome and tripleFour both worked');

console.log('');
console.log('=== 5. Closures: a function that remembers ===');

function makeCounter() {
  let count = 0; // private to this call of makeCounter
  function addOne() {
    count = count + 1;
    return count;
  }
  return addOne; // no parentheses: hand back the function itself
}

const firstCounter = makeCounter();
const secondCounter = makeCounter();
assert.equal(firstCounter(), 1);
assert.equal(firstCounter(), 2);
assert.equal(firstCounter(), 3);
assert.equal(secondCounter(), 1); // a separate box, so it starts from its own 0
assert.equal(firstCounter(), 4);
assert.equal(typeof count, 'undefined'); // nobody outside can reach the box
console.log('first is at 4, second is at 1');

// Each pass of a for-let loop gets its own i. A for-var loop shares one box.
let showLastVar;
for (var v = 0; v < 3; v = v + 1) {
  showLastVar = function () { return v; };
}
let showLastLet;
for (let i = 0; i < 3; i = i + 1) {
  showLastLet = function () { return i; };
}
assert.equal(showLastVar(), 3);
assert.equal(showLastLet(), 2);
console.log('loop closures:', showLastVar(), showLastLet());

console.log('');
console.log('=== 6. Arrow functions ===');

const addWithExpression = function (a, b) { return a + b; };
const addWithBlock = (a, b) => { return a + b; };
const addShort = (a, b) => a + b; // implicit return: one expression, no braces
const doubleIt = (n) => n * 2;
const doubleBare = n => n * 2; // parentheses are optional for exactly one parameter
const getTen = () => 10; // no parameters: empty parentheses are required

assert.equal(addWithExpression(2, 3), 5);
assert.equal(addWithBlock(2, 3), 5);
assert.equal(addShort(2, 3), 5);
assert.equal(doubleIt(4), 8);
assert.equal(doubleBare(4), 8);
assert.equal(getTen(), 10);

// Braces open a body. Without a return, the arrow hands back undefined.
const forgotReturn = (n) => { n * 2; };
assert.equal(forgotReturn(4), undefined);

// An arrow can return an arrow. The inner one remembers amount.
const makeAdder = (amount) => (number) => number + amount;
const addFive = makeAdder(5);
assert.equal(addFive(3), 8);
assert.equal(makeAdder(10)(1), 11);
console.log('addFive(3) =', addFive(3));

console.log('');
console.log('All the claims in examples.js are true.');
