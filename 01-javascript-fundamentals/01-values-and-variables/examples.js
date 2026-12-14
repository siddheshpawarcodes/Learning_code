// Values, Literals, Expressions and Variables: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom, one section at a time. Every section matches an idea
// from lesson.md. Each `assert.equal(actual, expected)` line is a claim that the lesson
// makes: it stays silent when the claim is true and stops the program with an error
// when the claim is false. Nothing in this file needs input from you.

const assert = require('node:assert/strict');

console.log('=== 1. Values and literals ===');

// A literal is a value written straight into the code.
console.log(42); // a number
console.log('Maya'); // a string (text), always inside quotes
console.log(true); // a boolean, one of exactly two answers: true or false

// Quotes change the meaning. 7 is a number you can calculate with; '7' is one character of text.
assert.equal(7 + 1, 8); // numbers are added
assert.equal('7' + '1', '71'); // text is joined, not added
console.log(7 + 1, '7' + '1');

console.log('');
console.log('=== 2. Expressions evaluate to values ===');

// An expression is anything the computer can work out to ONE value.
assert.equal(2 + 3, 5);
assert.equal(7 / 2, 3.5); // division can give a decimal
assert.equal('Hello, ' + 'Maya', 'Hello, Maya');
assert.equal(5 === 5, true);
assert.equal(5 === 6, false);

// Multiplication and division happen before addition and subtraction, as in school maths.
assert.equal(2 + 3 * 4, 14);
// Parentheses go first, so they let you choose the order yourself.
assert.equal((2 + 3) * 4, 20);
console.log('2 + 3 * 4 is', 2 + 3 * 4, 'and (2 + 3) * 4 is', (2 + 3) * 4);

console.log('');
console.log('=== 3. Variables are labelled boxes ===');

const muffinPrice = 4;
const muffinCount = 3;
const muffinCost = muffinPrice * muffinCount; // the name is replaced by the value inside the box
assert.equal(muffinCost, 12);
console.log('Muffins:', muffinCost);

let totalCost = muffinCost; // a copy of the number 12 goes into a new box
totalCost = totalCost + 2; // read the old value, add 2, store the result back
assert.equal(totalCost, 14);
assert.equal(muffinCost, 12); // the first box did not change
console.log('Total with coffee:', totalCost);

console.log('');
console.log('=== 4. Updating a box with its own old value ===');

let score = 0;
score = score + 10;
score = score * 2;
score = score - 5;
assert.equal(score, 15);
console.log('Final score:', score);

console.log('');
console.log('=== 5. Copies are independent ===');

let original = 5;
const backup = original; // the value 5 is copied into a second box
original = 99; // changing the first box...
assert.equal(backup, 5); // ...does not touch the copy
assert.equal(original, 99);
console.log('original:', original, ' backup:', backup);

console.log('');
console.log('=== 6. Swapping two boxes needs a third ===');

let leftCup = 'tea';
let rightCup = 'coffee';

// Wrong way: the second line copies the value that the first line just overwrote.
let wrongLeft = 'tea';
let wrongRight = 'coffee';
wrongLeft = wrongRight; // wrongLeft is now 'coffee', and 'tea' is gone
wrongRight = wrongLeft; // wrongRight gets 'coffee' again
assert.equal(wrongLeft, 'coffee');
assert.equal(wrongRight, 'coffee');

// Right way: park one value in a spare box first.
const spareCup = leftCup;
leftCup = rightCup;
rightCup = spareCup;
assert.equal(leftCup, 'coffee');
assert.equal(rightCup, 'tea');
console.log('Left cup:', leftCup, ' Right cup:', rightCup);

console.log('');
console.log('=== 7. const is a sealed box ===');

const taxRate = 5;
assert.equal(taxRate, 5);
// Try this: remove the two slashes at the start of the next line and run the file again.
// You will see: TypeError: Assignment to constant variable.
// taxRate = 8;
console.log('taxRate stays', taxRate);

console.log('');
console.log('=== 8. Assignment (=) is not the same as equality (===) ===');

const secretNumber = 7;
const firstGuess = 7;
const secondGuess = 9;
const firstIsRight = firstGuess === secretNumber; // === asks; = stores the answer
const secondIsRight = secondGuess === secretNumber;
assert.equal(firstIsRight, true);
assert.equal(secondIsRight, false);
assert.equal(firstGuess !== secondGuess, true); // !== asks "are they different?"
console.log('First guess right?', firstIsRight);
console.log('Second guess right?', secondIsRight);

console.log('');
console.log('=== 9. The practice template ===');

// This is the shape of every practice problem: a function with a body to fill in.
// The names in the parentheses are boxes that receive the inputs.
// `return` hands the answer back to whoever called the function.
function makeTotal(price, quantity) {
  const total = price * quantity;
  return total;
}

// A call such as makeTotal(3, 4) is an expression: it evaluates to the returned value.
assert.equal(makeTotal(3, 4), 12);
assert.equal(makeTotal(0, 9), 0);
assert.equal(makeTotal(2.5, 2), 5);
assert.equal(makeTotal(3, 4) + 1, 13);
console.log('makeTotal(3, 4) gives', makeTotal(3, 4));

// A function that prints but does not return hands back the special empty value undefined.
function onlyPrints(price, quantity) {
  const total = price * quantity;
  console.log('printed:', total);
}
const handedBack = onlyPrints(3, 4);
assert.equal(handedBack, undefined);
console.log('onlyPrints gave back:', handedBack);

console.log('');
console.log('All the claims in examples.js are true.');
