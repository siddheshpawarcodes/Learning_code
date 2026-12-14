// Type Conversion and Coercion: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom, one section at a time. Every section matches an idea from
// lesson.md. Each `assert.equal(actual, expected)` line is a claim that the lesson makes:
// it stays silent when the claim is true and stops the program with an error when it is false.
// NaN is never equal to anything, so we check it with assert.equal(Number.isNaN(x), true).

const assert = require('node:assert/strict');

console.log('=== 1. Explicit conversion with Number, String and Boolean ===');

assert.equal(Number('42'), 42);
assert.equal(Number('  42  '), 42); // spaces at the edges are ignored
assert.equal(Number('3.14'), 3.14);
assert.equal(Number(true), 1);
assert.equal(Number(false), 0);
assert.equal(Number(null), 0); // null becomes zero...
assert.equal(Number.isNaN(Number(undefined)), true); // ...but undefined becomes NaN
assert.equal(Number(''), 0); // the blank-text trap
assert.equal(String(42), '42');
assert.equal(String(true), 'true');
assert.equal(String(null), 'null');
assert.equal(typeof Number('42'), 'number');
assert.equal(typeof String(42), 'string');
console.log("Number('42') is", Number('42'), "and String(42) is the text '" + String(42) + "'");

console.log('');
console.log('=== 2. NaN: the "maths failed" value ===');

const broken = Number('12px'); // leftover letters spoil the conversion
assert.equal(broken === NaN, false); // NaN is not equal to anything, even itself
assert.equal(Number.isNaN(broken), true); // the correct detector
assert.equal(Number.isNaN(broken + 1 + 2), true); // NaN spreads through arithmetic
assert.equal(Number.isNaN('hello'), false); // the text 'hello' is not the value NaN
assert.equal(Number.isNaN(Number('hello')), true); // convert first if you mean "would it fail?"
assert.equal(Number.isFinite(5 / 0), false); // Infinity is not a finite number
assert.equal(Number.isInteger(4), true);
assert.equal(Number.isInteger(4.5), false);
console.log('Number("12px") is', broken, 'and 5 / 0 is', 5 / 0);

console.log('');
console.log('=== 3. parseInt and parseFloat read from the front ===');

assert.equal(parseInt('12px', 10), 12);
assert.equal(parseInt('3.9', 10), 3); // cut off, not rounded
assert.equal(parseInt('1e3', 10), 1); // reading stops at the e
assert.equal(parseFloat('2.5kg'), 2.5);
assert.equal(parseFloat('1e3'), 1000);
assert.equal(Number.isNaN(parseInt('abc', 10)), true); // nothing to read at the front
assert.equal(parseInt('1010', 2), 10); // the radix is the number system: base 2
assert.equal(parseInt('ff', 16), 255);
assert.equal((10).toString(2), '1010'); // and back: a number written in base 2
console.log("parseInt('12px', 10) is", parseInt('12px', 10), "but Number('12px') is", Number('12px'));

console.log('');
console.log('=== 4. Implicit coercion with +, - and * ===');

assert.equal(5 + 3, 8);
assert.equal('5' + 3, '53'); // text on one side: join
assert.equal('5' - 3, 2); // - always works with numbers
assert.equal('5' * '2', 10);
assert.equal(true + 1, 2);
assert.equal(null + 1, 1);
assert.equal(Number.isNaN(undefined + 1), true);
assert.equal(1 + 2 + '3', '33'); // left to right: 3, then '33'
assert.equal('1' + 2 + 3, '123'); // left to right: '12', then '123'
assert.equal('Total: ' + (1 + 2), 'Total: 3'); // parentheses add first
console.log("'5' + 3 is", '5' + 3, "and '5' - 3 is", '5' - 3);

console.log('');
console.log('=== 5. Truthy and falsy ===');

function truthiness(value) {
  if (value) {
    return 'truthy';
  }
  return 'falsy';
}

assert.equal(truthiness(0), 'falsy');
assert.equal(truthiness(''), 'falsy');
assert.equal(truthiness(null), 'falsy');
assert.equal(truthiness(undefined), 'falsy');
assert.equal(truthiness(NaN), 'falsy');
assert.equal(truthiness(false), 'falsy');
assert.equal(truthiness(-1), 'truthy');
assert.equal(truthiness('0'), 'truthy'); // one character: not empty
assert.equal(truthiness('false'), 'truthy'); // still non-empty text
assert.equal(truthiness(' '), 'truthy'); // a space is a character
assert.equal(Boolean('0'), true);
console.log("0 is", truthiness(0), "but '0' is", truthiness('0'));

console.log('');
console.log('=== 6. == versus === ===');

assert.equal(5 == '5', true); // == converts first
assert.equal(5 === '5', false); // === never converts
assert.equal(0 == '', true);
assert.equal(0 == '0', true);
assert.equal('' == '0', false); // so == is not even transitive
assert.equal(null == undefined, true);
assert.equal(null == 0, false);
assert.equal(NaN == NaN, false);
assert.equal(false == '0', true);
console.log("5 == '5' is", 5 == '5', "but 5 === '5' is", 5 === '5');

console.log('');
console.log('=== 7. Safe parsing of messy numeric text ===');

// Number() rejects leftovers but calls blank text 0; parseFloat() calls blank text NaN.
// Requiring both to find a number rejects junk and blanks.
function readNumber(text) {
  const wholeThing = Number(text);
  if (Number.isNaN(wholeThing)) {
    return NaN;
  }
  if (Number.isNaN(parseFloat(text))) {
    return NaN;
  }
  return wholeThing;
}

assert.equal(readNumber('42'), 42);
assert.equal(readNumber('  42  '), 42);
assert.equal(readNumber('3.5'), 3.5);
assert.equal(Number.isNaN(readNumber('')), true);
assert.equal(Number.isNaN(readNumber('   ')), true);
assert.equal(Number.isNaN(readNumber('12px')), true);
assert.equal(Number.isNaN(readNumber('abc')), true);
console.log("readNumber('  42  ') is", readNumber('  42  '), "and readNumber('') is", readNumber(''));

console.log('');
console.log('All examples passed.');
