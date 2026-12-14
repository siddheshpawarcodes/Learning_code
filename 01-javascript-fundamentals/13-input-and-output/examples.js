// Runnable examples for the "Input and Output" lesson.
// Run with: node examples.js
//
// The real stdin wiring (fs.readFileSync(0, 'utf8') or readline) is shown in lesson.md.
// Everything here is a pure function from input text to output text, so it can be checked
// without a keyboard.

const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper: runs fn and returns the lines it passed to console.log.
// util.format builds each line the same way console.log does (spaces, %s, readable objects).
function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => {
    lines.push(format(...args));
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}

// ---------------------------------------------------------------- 1. printing
function printScore(name, score) {
  console.log('Score for', name, 'is', score);
  console.log('%s has %d points', name, score);
}

assert.deepEqual(captureLogs(() => printScore('Ada', 90)), ['Score for Ada is 90', 'Ada has 90 points']);
assert.deepEqual(captureLogs(() => console.log({ id: 1, tags: ['a', 'b'] })), ["{ id: 1, tags: [ 'a', 'b' ] }"]);

// ---------------------------------------------------------------- 2. data -> text
function buildReceipt(items) {
  const lines = [];
  let total = 0;
  for (const item of items) {
    lines.push(item.name.padEnd(12) + item.price.toFixed(2).padStart(7));
    total = total + item.price;
  }
  lines.push('-'.repeat(19));
  lines.push('Total'.padEnd(12) + total.toFixed(2).padStart(7));
  return lines.join('\n');
}

const receipt = buildReceipt([
  { name: 'Coffee', price: 3.5 },
  { name: 'Croissant', price: 2.75 },
]);
assert.equal(receipt, 'Coffee         3.50\nCroissant      2.75\n-------------------\nTotal          6.25');
assert.equal((3.5).toFixed(2), '3.50'); // toFixed gives a string
assert.equal(typeof (3.5).toFixed(2), 'string');

// ---------------------------------------------------------------- 3. text -> data -> text
function parseNumbers(text) {
  const numbers = [];
  const pieces = text.replaceAll('\n', ' ').split(' ');
  for (const piece of pieces) {
    if (piece.trim() !== '') {
      numbers.push(Number(piece));
    }
  }
  return numbers;
}

function formatSummary(numbers) {
  let sum = 0;
  for (const value of numbers) {
    sum = sum + value;
  }
  return `Count: ${numbers.length}\nSum: ${sum}`;
}

function solveSummary(inputText) {
  return formatSummary(parseNumbers(inputText));
}

assert.deepEqual(parseNumbers('  3 4\n5   6 \n'), [3, 4, 5, 6]);
assert.equal(solveSummary('  3 4\n5   6 \n'), 'Count: 4\nSum: 18');
assert.equal(solveSummary(''), 'Count: 0\nSum: 0');
assert.equal('2' + '3', '23'); // text joins; it does not add
assert.equal(Number('2') + Number('3'), 5);

// ---------------------------------------------------------------- 4. lines -> objects
function parseRecords(text) {
  const records = [];
  for (const line of text.split('\n')) {
    if (line.trim() === '') {
      continue;
    }
    const parts = line.trim().split(' ');
    records.push({ name: parts[0], score: Number(parts[1]) });
  }
  return records;
}

const records = parseRecords('Ada 90\nLinus 72\nGrace 85\n');
assert.deepEqual(records, [
  { name: 'Ada', score: 90 },
  { name: 'Linus', score: 72 },
  { name: 'Grace', score: 85 },
]);

// ---------------------------------------------------------------- 5. command-line arguments
function describeArguments(argv) {
  const args = argv.slice(2); // argv[0] is node, argv[1] is the script
  if (args.length === 0) {
    return 'No arguments given.';
  }
  const lines = [];
  for (let i = 0; i < args.length; i += 1) {
    lines.push(`argument ${i + 1}: ${args[i]} (${typeof args[i]})`);
  }
  return lines.join('\n');
}

const sampleArgv = ['/usr/local/bin/node', '/home/you/tool.js', 'add', '3'];
assert.equal(describeArguments(sampleArgv), 'argument 1: add (string)\nargument 2: 3 (string)');
assert.equal(describeArguments(sampleArgv.slice(0, 2)), 'No arguments given.');

// ---------------------------------------------------------------- 6. print once
function printAllAtOnce(lines) {
  console.log(lines.join('\n'));
}

assert.equal(captureLogs(() => printAllAtOnce(['a', 'b', 'c'])).length, 1);

console.log('Receipt:');
console.log(receipt);
console.log(solveSummary('  3 4\n5   6 \n'));
console.log(describeArguments(sampleArgv));
console.log('examples.js: all checks passed');
