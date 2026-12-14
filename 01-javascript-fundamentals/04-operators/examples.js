// Operators: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches a section of lesson.md. Every `assert.equal(actual, expected)` line is
// a claim the lesson makes: it stays silent when the claim is true and stops the program with
// an error when it is false.

const assert = require('node:assert/strict');

console.log('=== 1. Arithmetic: quotient and remainder ===');
assert.equal(7 / 2, 3.5); // "/" never rounds
assert.equal(7 ** 2, 49); // power
assert.equal(Math.floor(17 / 5), 3); // how many whole times 5 fits into 17
assert.equal(17 % 5, 2); // what is left over
assert.equal(5 * 3 + 2, 17); // quotient and remainder rebuild the original
console.log('17 shared among 5:', Math.floor(17 / 5), 'each,', 17 % 5, 'left over');

console.log('');
console.log('=== 2. Four ways to round ===');
assert.equal(Math.floor(-3.7), -4); // toward negative infinity
assert.equal(Math.trunc(-3.7), -3); // chop off the decimals
assert.equal(Math.ceil(-3.7), -3); // up
assert.equal(Math.round(-3.7), -4); // nearest; a tie such as 2.5 goes up
assert.equal(Math.round(2.5), 3);
console.log('floor, trunc, ceil, round of -3.7:', Math.floor(-3.7), Math.trunc(-3.7), Math.ceil(-3.7), Math.round(-3.7));

console.log('');
console.log('=== 3. Remainder tricks and wrap-around ===');
assert.equal(14 % 2 === 0, true); // even
assert.equal(1234 % 10, 4); // last digit
assert.equal(Math.floor(1234 / 10), 123); // without the last digit
assert.equal((22 + 5) % 24, 3); // forward past the end of a 24-hour clock
assert.equal(-7 % 2, -1); // the remainder keeps the sign of the LEFT side
assert.equal((3 - 5) % 24, -2); // so going backwards breaks the simple trick...
assert.equal(((3 - 5) % 24 + 24) % 24, 22); // ...and this formula repairs it
console.log('3 o\'clock minus 5 hours is', ((3 - 5) % 24 + 24) % 24, 'o\'clock');

console.log('');
console.log('=== 4. Assignment operators ===');
let points = 10;
points += 5; // 15
points *= 2; // 30
points -= 4; // 26
points /= 2; // 13
points %= 4; // 1
assert.equal(points, 1);

let ticket = 7;
const mine = ticket++; // postfix: the expression is the OLD value, then the box grows
assert.equal(mine, 7);
assert.equal(ticket, 8);
const yours = ++ticket; // prefix: the box grows first, the expression is the NEW value
assert.equal(yours, 9);
assert.equal(ticket, 9);

let count = 5;
count = count++; // the old 5 is stored back over the incremented 6
assert.equal(count, 5);
console.log('points:', points, ' ticket:', ticket, ' count:', count);

console.log('');
console.log('=== 5. Comparison ===');
assert.equal(18 >= 18, true); // inclusive
assert.equal(18 > 18, false); // strict
assert.equal(1 <= 50 <= 10, true); // chained comparison: always passes here, never what you want
assert.equal(1 <= 50 && 50 <= 10, false); // the correct range check
assert.equal('10' < '9', true); // text compares character by character
assert.equal(Number('10') < Number('9'), false); // numbers compare as numbers
assert.equal(0.1 + 0.2 === 0.3, false); // tiny decimal error
assert.equal(Math.abs(0.1 + 0.2 - 0.3) < 0.000001, true); // "close enough"
console.log('0.1 + 0.2 is close to 0.3:', Math.abs(0.1 + 0.2 - 0.3) < 0.000001);

console.log('');
console.log('=== 6. Logical operators and short-circuit ===');
assert.equal(true && false, false);
assert.equal(true || false, true);
assert.equal(!true, false);
assert.equal('' || 'guest', 'guest'); // || hands back the first truthy operand
assert.equal('Maya' || 'guest', 'Maya');
assert.equal(0 && 'x', 0); // && hands back the first falsy operand
assert.equal(5 && 'x', 'x');

let checksRun = 0;
const skipped = false && ++checksRun > 0; // the right side never runs
assert.equal(skipped, false);
assert.equal(checksRun, 0);
const performed = true && ++checksRun > 0; // now it does
assert.equal(performed, true);
assert.equal(checksRun, 1);
console.log('checks that actually ran:', checksRun);

console.log('');
console.log('=== 7. Nullish coalescing ===');
const savedVolume = 0;
assert.equal(savedVolume || 50, 50); // || treats 0 as "missing"
assert.equal(savedVolume ?? 50, 0); // ?? keeps 0
assert.equal(null ?? 50, 50);
assert.equal(undefined ?? 50, 50);
let nickname = null;
nickname ??= 'guest'; // stores only because nickname was null
nickname ??= 'other'; // leaves it alone: nickname is no longer empty
assert.equal(nickname, 'guest');
console.log('volume shown:', savedVolume ?? 50, ' nickname:', nickname);

console.log('');
console.log('=== 8. Precedence and associativity ===');
assert.equal(2 + 3 * 4, 14);
assert.equal((2 + 3) * 4, 20);
assert.equal(2 + 3 * 4 ** 2 % 5 - 1, 4); // ** first, then * and % left to right, then + and -
assert.equal(10 - 4 - 3, 3); // left to right
assert.equal(2 ** 3 ** 2, 512); // ** goes right to left
assert.equal((2 ** 3) ** 2, 64);
assert.equal(true || false && false, true); // && outranks ||
assert.equal((true || false) && false, false);
assert.equal('Total: ' + 2 + 3, 'Total: 23'); // + joins text, left to right
assert.equal('Total: ' + (2 + 3), 'Total: 5');
console.log('2 ** 3 ** 2 is', 2 ** 3 ** 2, 'and (2 ** 3) ** 2 is', (2 ** 3) ** 2);

console.log('');
console.log('All claims in examples.js are true.');
