// first-program.js: several instructions, run from top to bottom.
//
// Run it from the project folder with:
//   node 00-getting-started/first-program.js
//
// Expected output:
//   Welcome to CommitAndCry!
//   2 + 3 = 5
//   Ten divided by four is 2.5
//   Text can be joined: JavaScript

const assert = require('node:assert/strict');

console.log('Welcome to CommitAndCry!');
console.log('2 + 3 =', 2 + 3);
console.log('Ten divided by four is', 10 / 4);
console.log('Text can be joined: ' + 'Java' + 'Script');

// These checks make sure the claims in the lesson stay true.
assert.equal(2 + 3, 5);
assert.equal(10 / 4, 2.5);
assert.equal('Java' + 'Script', 'JavaScript');
