// JavaScript Pitfalls That Affect Coding Challenges: runnable examples for lesson.md
//
// Run this file with:   node examples.js
//
// Every claim the lesson makes is checked with an assertion. An assertion stays silent
// when the claim is true and stops the program with an error when it is false.
// Each section shows the trap first, then the safe habit.

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

heading('1. Default sort compares text');
const scores = [10, 9, 1];
assert.deepEqual([...scores].sort(), [1, 10, 9]); // the trap: "10" comes before "9" as text
assert.deepEqual([...scores].sort((a, b) => a - b), [1, 9, 10]); // the habit: a numeric comparator
assert.deepEqual(scores, [10, 9, 1]); // copying first kept the caller's order
console.log('default:', [...scores].sort().join(' '), '| numeric:', [...scores].sort((a, b) => a - b).join(' '));

heading('2. == converts, === does not');
assert.equal(0 == '', true); // loose equality converts both sides to numbers
assert.equal('0' == '', false); // ...and is not transitive: 0 == '' and 0 == '0', but '0' != ''
assert.equal(0 == '0', true);
assert.equal(0 === '', false);
assert.equal(null == undefined, true); // loose equality has a special rule for these two
assert.equal(null === undefined, false);
console.log('0 == "" is', 0 == '', '| 0 === "" is', 0 === '');

heading('3. Text compares as text, mixed compares as numbers');
assert.equal('10' < '9', true); // both text: character by character
assert.equal('10' < 9, false); // one number: the text becomes a number
assert.equal(1 + '2', '12'); // + glues as soon as one side is text
assert.equal(Number('10') < Number('9'), false);
console.log('"10" < "9":', '10' < '9', '| 10 < 9:', 10 < 9);

heading('4. Floating point: compare with a tolerance');
assert.notEqual(0.1 + 0.2, 0.3);
function closeEnough(a, b) {
  return Math.abs(a - b) < 1e-9;
}
assert.equal(closeEnough(0.1 + 0.2, 0.3), true);
assert.equal(Math.round(19.99 * 100), 1999); // money: round to whole cents
assert.notEqual(19.99 * 100, 1999);
console.log('0.1 + 0.2 =', 0.1 + 0.2, '| close enough to 0.3:', closeEnough(0.1 + 0.2, 0.3));

heading('5. NaN is never equal to anything, and -0 hides in plain sight');
assert.equal(NaN === NaN, false);
assert.equal(Number.isNaN(NaN), true);
assert.equal(Number.isNaN('hello'), false); // only a real NaN counts
assert.equal(isNaN('hello'), true); // the old global converts first: avoid it
assert.equal([NaN].indexOf(NaN), -1); // indexOf compares with ===
assert.equal([NaN].includes(NaN), true); // includes treats NaN as equal to itself
assert.equal(0 === -0, true);
assert.equal(Object.is(0, -0), false);
assert.equal(Object.is(Math.round(-0.4), -0), true);
console.log('Math.round(-0.4) prints as', Math.round(-0.4), '| 1 / -0 is', 1 / -0);

heading('6. Integers have a limit, BigInt has none');
assert.equal(Number.MAX_SAFE_INTEGER, 9007199254740991);
assert.equal(9007199254740992 + 1, 9007199254740992); // the +1 is lost
assert.equal(9007199254740992n + 1n, 9007199254740993n); // BigInt keeps every digit
assert.throws(() => 5n + 1, TypeError); // BigInt and number do not mix
assert.throws(() => Math.max(1n, 2n), TypeError);
console.log('as numbers:', 9007199254740992 + 1, '| as BigInt:', String(9007199254740992n + 1n));

heading('7. parseInt needs a radix, and map hands it the index');
assert.deepEqual(['1', '2', '3'].map(parseInt), [1, NaN, NaN]); // the index becomes the radix
assert.deepEqual(['1', '2', '3'].map((text) => parseInt(text, 10)), [1, 2, 3]);
assert.equal(parseInt(1e-7), 1); // parseInt reads the TEXT "1e-7"
assert.equal(Math.trunc(1e-7), 0);
console.log('map(parseInt):', ['1', '2', '3'].map(parseInt).join(' '));

heading('8. Math.round on negatives; the sign of %');
assert.equal(Math.round(2.5), 3);
assert.equal(Math.round(-2.5), -2); // ties go toward +Infinity, not away from zero
assert.equal(Math.floor(-2.5), -3);
assert.equal(Math.trunc(-2.5), -2);
assert.equal(-7 % 3, -1); // the remainder takes the sign of the left number
console.log('round(2.5):', Math.round(2.5), '| round(-2.5):', Math.round(-2.5));

heading('9. Holes: Array(n) is empty, not full of undefined');
const holes = new Array(3);
assert.equal(holes.length, 3);
assert.equal(0 in holes, false);
assert.equal(0 in holes.map(() => 0), false); // map skips holes
assert.deepEqual(holes.fill(0), [0, 0, 0]);
assert.deepEqual(Array.from({ length: 2 }, () => 7), [7, 7]);

heading('10. for...in gives text keys; fill shares one object');
let positions = 0;
for (const index in ['a', 'b']) {
  positions = positions + index;
}
assert.equal(positions, '001'); // 0 + '0' + '1' glued text, not 1
const sharedRows = new Array(2).fill([]);
sharedRows[0].push('x');
assert.deepEqual(sharedRows, [['x'], ['x']]);
const freshRows = Array.from({ length: 2 }, () => []);
freshRows[0].push('x');
assert.deepEqual(freshRows, [['x'], []]);
console.log('shared:', JSON.stringify(sharedRows), '| fresh:', JSON.stringify(freshRows));

heading('11. Changing an array while looping over it');
const forward = [1, 1, 2];
for (let i = 0; i < forward.length; i += 1) {
  if (forward[i] === 1) {
    forward.splice(i, 1); // later items slide left, and the loop steps past one
  }
}
assert.deepEqual(forward, [1, 2]); // one of the 1s survived
const growing = ['a'];
let visited = 0;
for (const item of growing) {
  growing.push(item); // for...of keeps going while items are added
  visited = visited + 1;
  if (visited === 4) {
    break; // without this line the loop would never end
  }
}
assert.equal(visited, 4);

heading('12. Falsy values, typeof null, and var in loops');
assert.equal(0 || 'default', 'default'); // || treats 0 as missing
assert.equal(0 ?? 'default', 0); // ?? only replaces null and undefined
assert.equal(typeof null, 'object');
assert.equal(typeof [], 'object');
assert.equal(typeof NaN, 'number');
const withVar = [];
for (var v = 0; v < 3; v += 1) {
  withVar.push(() => v);
}
const withLet = [];
for (let l = 0; l < 3; l += 1) {
  withLet.push(() => l);
}
assert.deepEqual(withVar.map((f) => f()), [3, 3, 3]);
assert.deepEqual(withLet.map((f) => f()), [0, 1, 2]);
console.log('var closures:', withVar.map((f) => f()).join(' '), '| let closures:', withLet.map((f) => f()).join(' '));

console.log('\nAll examples passed.');
