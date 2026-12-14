// Strings and Template Literals: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom, one section at a time. Every section matches an idea from
// lesson.md. Each `assert.equal(actual, expected)` line is a claim the lesson makes: it
// stays silent when the claim is true and stops the program with an error when it is false.

const assert = require('node:assert/strict');

console.log('=== 1. Quotes and escapes ===');

const apostrophe = 'It\'s ready'; // \' is one apostrophe character
const quoted = 'She said "hi"'; // double quotes are plain text inside single quotes
const twoLines = 'first line\nsecond line'; // \n is a new line
const windowsPath = 'C:\\Users\\Maya'; // \\ is one backslash
assert.equal(apostrophe, "It's ready"); // single and double quotes make the same string
assert.equal('a\nb'.length, 3); // an escape is typed with two keys but is ONE character
assert.equal(windowsPath.length, 13);
console.log(apostrophe);
console.log(quoted);
console.log(twoLines);
console.log(windowsPath);

console.log('');
console.log('=== 2. Template literals ===');

const customer = 'maya';
const items = 3;
const price = 7.5;
const message = `Thanks, ${customer.toUpperCase()}! ${items} items cost ${price * items}.`;
assert.equal(message, 'Thanks, MAYA! 3 items cost 22.5.');
assert.equal('Total: ' + 1 + 2, 'Total: 12'); // + works left to right, joining text
assert.equal(`Total: ${1 + 2}`, 'Total: 3'); // the hole works out 1 + 2 first
assert.equal('Hello, ${customer}', 'Hello, ${customer}'); // quotes, not backticks: no hole
console.log(message);

const letter = `Dear ${customer},
see you soon.`; // the line break typed inside backticks becomes part of the text
assert.equal(letter, 'Dear maya,\nsee you soon.');

console.log('');
console.log('=== 3. Length, index and slice ===');

const word = 'planet';
assert.equal(word.length, 6);
assert.equal(word[0], 'p'); // positions start at 0
assert.equal(word[word.length - 1], 't'); // the last position is length - 1
assert.equal(word.at(-1), 't'); // at() accepts a negative position
assert.equal(word[6], undefined); // one past the end: nothing there
assert.equal(word.charAt(6), ''); // charAt gives empty text instead
assert.equal(word.slice(1, 4), 'lan'); // from mark 1 up to, but not including, mark 4
assert.equal(word.slice(2), 'anet'); // no end: run to the end of the text
assert.equal(word.slice(-3), 'net'); // negative: count from the right
assert.equal(word.slice(0, 0), ''); // two equal marks: nothing between them
assert.equal(word.slice(1, 4).length, 4 - 1); // the piece holds end - start characters
console.log('planet.slice(1, 4) is', word.slice(1, 4));

console.log('');
console.log('=== 4. Searching ===');

const email = 'maya.rao@school.org';
const atPosition = email.indexOf('@');
assert.equal(atPosition, 8);
assert.equal(email.slice(0, atPosition), 'maya.rao'); // everything before the @
assert.equal(email.slice(atPosition + 1), 'school.org'); // everything after the @
assert.equal(email.lastIndexOf('.'), 15); // the LAST dot, not the one in maya.rao
assert.equal(email.indexOf('z'), -1); // -1 means "not found"
assert.equal('banana'.indexOf('a', 2), 3); // start looking at position 2
assert.equal(email.includes('@'), true);
assert.equal(email.startsWith('maya'), true);
assert.equal(email.endsWith('.org'), true);
assert.equal(email.endsWith('.ORG'), false); // searching is case-sensitive
const hyphenAtStart = '-5 degrees';
assert.equal(hyphenAtStart.indexOf('-'), 0); // position 0 is a real answer...
assert.equal(hyphenAtStart.indexOf('-') > 0, false); // ...so "> 0" is the wrong test
assert.equal(hyphenAtStart.indexOf('-') >= 0, true);
console.log('user:', email.slice(0, atPosition), ' domain:', email.slice(atPosition + 1));

console.log('');
console.log('=== 5. Strings never change; methods return new strings ===');

const rawName = '  mAYA ';
const cleaned = rawName.trim().toLowerCase(); // a chain: trim first, then lower-case
const capitalized = cleaned[0].toUpperCase() + cleaned.slice(1);
assert.equal(cleaned, 'maya');
assert.equal(capitalized, 'Maya');
rawName.toUpperCase(); // the new string is thrown away
assert.equal(rawName, '  mAYA '); // the original is untouched
const cat = 'cat';
cat[0] = 'b'; // silently ignored in a normal file
assert.equal(cat, 'cat');
assert.equal('b' + cat.slice(1), 'bat'); // to "change" a letter, build a new string
console.log(`[${rawName}] became [${capitalized}]`);

console.log('');
console.log('=== 6. Padding, repeating and replacing ===');

assert.equal('7'.padStart(3, '0'), '007');
assert.equal('Tea'.padEnd(6, '.'), 'Tea...');
assert.equal('abcdef'.padStart(3), 'abcdef'); // padding never shortens: 3 is the FINAL length
assert.equal('ab'.repeat(3), 'ababab');
assert.equal('ab'.repeat(0), '');
assert.equal('a-b-c'.replace('-', '+'), 'a+b-c'); // first match only
assert.equal('a-b-c'.replaceAll('-', '+'), 'a+b+c'); // every match
assert.equal(String(12345).length, 5); // convert a number before using string tools
console.log('007 and', 'Tea'.padEnd(6, '.') + '|');

console.log('');
console.log('=== 7. Comparing strings ===');

assert.equal('Maya' === 'maya', false); // case matters
assert.equal('Maya'.toLowerCase() === 'maya'.toLowerCase(), true);
assert.equal('apple' < 'banana', true); // dictionary order
assert.equal('app' < 'apple', true); // a shorter start comes first
assert.equal('Zebra' < 'apple', true); // capitals sort before small letters
assert.equal('10' < '9', true); // text is compared character by character
assert.equal(Number('10') < Number('9'), false); // numbers are compared as numbers
console.log('"10" < "9" is', '10' < '9', 'but 10 < 9 is', 10 < 9);

console.log('');
console.log('All claims in examples.js are true.');
