// Primitive Data Types: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md. Every `assert.equal(actual, expected)` line
// is a claim the lesson makes: it stays silent when the claim is true and stops the program
// with an error when the claim is false. Nothing here needs input from you.

const assert = require('node:assert/strict');

console.log('=== 1. The seven primitive types and typeof ===');

let nothingYet; // a box with no value holds undefined
assert.equal(typeof 42, 'number');
assert.equal(typeof 3.5, 'number'); // whole and decimal numbers share one type
assert.equal(typeof 'Maya', 'string');
assert.equal(typeof true, 'boolean');
assert.equal(typeof nothingYet, 'undefined');
assert.equal(typeof null, 'object'); // a historic quirk: null is NOT an object
assert.equal(typeof 10n, 'bigint');
assert.equal(typeof Symbol('ticket'), 'symbol');
assert.equal(typeof NaN, 'number'); // quirk: NaN is a value of the number type
assert.equal(typeof neverDeclaredName, 'undefined'); // typeof never throws for an unknown name
assert.equal(typeof 5 + 'x', 'numberx'); // typeof is worked out before +
assert.equal(typeof (5 + 5), 'number');
console.log('typeof 42 is', typeof 42, '| typeof null is', typeof null);

console.log('');
console.log('=== 2. Infinity and NaN ===');

assert.equal(10 / 0, Infinity); // dividing by zero is not an error
assert.equal(-10 / 0, -Infinity);
assert.equal(Infinity + 1, Infinity);
const notANumber = 0 / 0;
assert.equal(notANumber === notANumber, false); // NaN is not even equal to itself
assert.equal(Number.isNaN(notANumber), true); // so ask with the tool instead
assert.equal(Number.isNaN(7), false);
assert.equal(Number.isFinite(25), true);
assert.equal(Number.isFinite(Infinity), false);
assert.equal(Number.isFinite(notANumber), false);
assert.equal(Number.isNaN(notANumber * 1.2 + 5), true); // NaN spreads through arithmetic
console.log('10 / 0 =', 10 / 0, ' 0 / 0 =', notANumber);

console.log('');
console.log('=== 3. Decimals are stored approximately ===');

assert.equal(0.1 + 0.2 === 0.3, false);
assert.equal(0.1 + 0.2, 0.30000000000000004);
assert.equal(0.5 + 0.25, 0.75); // halves and quarters are exact
assert.equal(1999 * 3, 5997); // whole numbers are exact (inside the safe range)
assert.equal(Math.round((0.1 + 0.2) * 100) / 100, 0.3); // round at the end
assert.equal(Math.round(19.99 * 100), 1999); // 19.99 * 100 is 1998.9999999999998
assert.equal(Math.trunc(19.99 * 100), 1998); // cutting instead of rounding loses a cent
assert.equal(Math.round(2.5), 3); // halves round up...
assert.equal(Math.round(-2.5), -2); // ...which means towards +Infinity
console.log('0.1 + 0.2 =', 0.1 + 0.2, ' rounded:', Math.round((0.1 + 0.2) * 100) / 100);

console.log('');
console.log('=== 4. Safe integers and BigInt ===');

const biggestSafe = Number.MAX_SAFE_INTEGER;
assert.equal(biggestSafe, 9007199254740991);
assert.equal(biggestSafe + 1, 9007199254740992); // still exact
assert.equal(biggestSafe + 1 === biggestSafe + 2, true); // the number type ran out of marks
assert.equal(Number.isSafeInteger(biggestSafe), true);
assert.equal(Number.isSafeInteger(biggestSafe + 1), false);
assert.equal(Number.isSafeInteger(2.5), false);

const exactBiggest = 9007199254740991n;
assert.equal(exactBiggest + 2n, 9007199254740993n); // BigInt keeps every digit
assert.equal(7n / 2n, 3n); // a BigInt has no decimals, so division drops the fraction
assert.equal(1n === 1, false); // different types are never strictly equal
assert.equal(typeof (1n + 2n), 'bigint');
// Try this: remove the slashes in front of the next line to see
// "TypeError: Cannot mix BigInt and other types, use explicit conversions".
// console.log(1n + 1);
console.log('MAX_SAFE_INTEGER + 2 as a number:', biggestSafe + 2, ' as a bigint:', exactBiggest + 2n);

console.log('');
console.log('=== 5. undefined, null and symbols ===');

let missing;
const deliberatelyEmpty = null;
assert.equal(missing, undefined);
assert.equal(deliberatelyEmpty === null, true);
assert.equal(missing === deliberatelyEmpty, false); // different values, always use ===

function echoSecondInput(first, second) {
  return second;
}
assert.equal(echoSecondInput('only one input'), undefined); // a missing input is undefined

assert.equal(Symbol('id') === Symbol('id'), false); // every symbol is one of a kind
assert.equal(Symbol('id').description, 'id');
console.log('missing:', missing, ' deliberatelyEmpty:', deliberatelyEmpty);

console.log('');
console.log('=== 6. Strings cannot be changed in place ===');

const word = 'cat';
const loudWord = word.toUpperCase(); // gives back a NEW string
assert.equal(word, 'cat'); // the original is untouched
assert.equal(loudWord, 'CAT');
assert.equal(word.length, 3);
assert.equal(''.length, 0); // the empty string has no characters...
assert.equal(' '.length, 1); // ...but a space is a character
assert.equal('cat' === 'Cat', false); // capital letters are different characters
assert.equal('cat' === 'ca' + 't', true); // strings are compared by their characters

let label = 'cat';
label = label.toUpperCase(); // replaces the whole value in the box
assert.equal(label, 'CAT');
console.log('word stays', word, '| loudWord is', loudWord);

console.log('');
console.log('All the claims in examples.js are true.');
