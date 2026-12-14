'use strict';

// Objects and Object Properties: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If a claim were false,
// the program would stop with an AssertionError instead of printing "all examples passed".

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

// ---------------------------------------------------------------------------
// 1. A contact card: read, change, add, delete, missing labels.
// ---------------------------------------------------------------------------

heading('1. A contact card');

const contact = { name: 'Maya Lopez', age: 30, phone: '555-0101' };
const label = 'phone';
assert.equal(contact.name, 'Maya Lopez'); // dot: the label is written in the code
assert.equal(contact[label], '555-0101'); // brackets: the label is inside a variable
assert.equal(contact.label, undefined); // a dot looks for a line literally called "label"

contact.age = 31; // existing label: replaced
contact.email = 'maya@example.com'; // new label: added
delete contact.phone; // the whole line disappears
assert.deepEqual(contact, { name: 'Maya Lopez', age: 31, email: 'maya@example.com' });
assert.equal(contact.nickname, undefined); // missing label: undefined, not an error
assert.equal('email' in contact, true);
assert.equal('phone' in contact, false);
console.log(contact);

// ---------------------------------------------------------------------------
// 2. Cards inside cards, and an array of cards. ?. keeps a missing step from crashing.
// ---------------------------------------------------------------------------

heading('2. Nested cards');

const contacts = [
  { name: 'Maya', address: { city: 'Lyon', zip: '69001' }, tags: ['friend', 'work'] },
  { name: 'Omar', address: { city: 'Cairo' }, tags: [] },
  { name: 'Lena', tags: ['family'] },
];
assert.equal(contacts[0].address.city, 'Lyon');
assert.equal(contacts[0].tags[1], 'work');
assert.throws(() => contacts[2].address.city, TypeError); // a dot after undefined throws
assert.equal(contacts[2].address?.city, undefined); // ?. stops quietly instead

for (const person of contacts) {
  const zip = person.address?.zip ?? 'no zip';
  console.log(person.name + ': ' + zip + ', tags: ' + person.tags.length);
}

// ---------------------------------------------------------------------------
// 3. Keys, values, entries, and the two ways to loop.
// ---------------------------------------------------------------------------

heading('3. Keys, values and entries');

const marks = { math: 90, art: 72, music: 85 };
assert.deepEqual(Object.keys(marks), ['math', 'art', 'music']);
assert.deepEqual(Object.values(marks), [90, 72, 85]);
assert.deepEqual(Object.entries(marks), [['math', 90], ['art', 72], ['music', 85]]);

let total = 0;
for (const subject in marks) {
  total += marks[subject]; // for...in gives only the label, so brackets read the value
}
assert.equal(total, 247);

const lines = [];
for (const [subject, mark] of Object.entries(marks)) {
  lines.push(subject + ' -> ' + mark);
}
assert.deepEqual(lines, ['math -> 90', 'art -> 72', 'music -> 85']);
assert.throws(() => {
  for (const x of marks) {
    console.log(x);
  }
}, TypeError); // a plain object is not a list
console.log(lines.join(', '));

// ---------------------------------------------------------------------------
// 4. Methods and this, two names for one card, and a shallow copy.
// ---------------------------------------------------------------------------

heading('4. Methods, aliases and copies');

const wallet = {
  owner: 'Sam',
  balance: 50,
  deposit(amount) {
    this.balance = this.balance + amount; // this is the object left of the dot
  },
  describe() {
    return this.owner + ' has ' + this.balance;
  },
};
wallet.deposit(25);
assert.equal(wallet.describe(), 'Sam has 75');
const sameWallet = wallet;
sameWallet.deposit(5);
assert.equal(wallet.balance, 80);
assert.equal(sameWallet === wallet, true);

const card = { name: 'Ana', age: 30 };
const alias = card;
const copy = { ...card };
alias.age = 31;
copy.name = 'Bea';
assert.deepEqual(card, { name: 'Ana', age: 31 });
assert.deepEqual(copy, { name: 'Bea', age: 30 });
assert.equal(card === copy, false);
assert.equal({ x: 1 } === { x: 1 }, false); // identical lines, still two cards

const original = { name: 'Ana', tags: ['a'] };
const shallow = { ...original };
shallow.tags.push('b'); // the inner array is shared by a shallow copy
assert.deepEqual(original.tags, ['a', 'b']);
console.log(wallet.describe(), '|', card, copy);

// ---------------------------------------------------------------------------
// 5. Shorthand, destructuring and JSON.
// ---------------------------------------------------------------------------

heading('5. Shorthand, destructuring and JSON');

const name = 'Maya';
const age = 30;
const person = { name, age }; // shorthand for { name: name, age: age }
assert.deepEqual(person, { name: 'Maya', age: 30 });

const { name: personName, city = 'unknown' } = person;
assert.equal(personName, 'Maya');
assert.equal(city, 'unknown'); // the default is used because person has no city

const text = JSON.stringify(person);
assert.equal(text, '{"name":"Maya","age":30}');
assert.equal(typeof text, 'string');
const back = JSON.parse(text);
assert.deepEqual(back, person); // same lines...
assert.equal(back === person, false); // ...but a brand-new object
assert.equal(JSON.stringify({ a: 1, b: undefined, c() {} }), '{"a":1}'); // dropped by JSON
console.log(text, back);

console.log('\nAll objects-basics examples passed.');
