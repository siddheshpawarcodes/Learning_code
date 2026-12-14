// Pattern Printing: runnable examples
//
// Run this file with:   node examples.js
//
// Read it from top to bottom. Every section matches an idea from lesson.md.
// Each function RETURNS its pattern as an array of line strings, so assert can check it.
// console.log(lines.join('\n')) is only used to look at the picture.

const assert = require('node:assert/strict');

console.log('=== 1. Rows, columns, rule: a staircase (count rule) ===');

// Rule: row r has r symbols.
function buildStaircase(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = ''; // about one row, so it starts empty on every outer pass
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    lines.push(line);
  }
  return lines;
}

const stairs = buildStaircase(4);
console.log(stairs.join('\n'));
assert.deepEqual(stairs, ['#', '##', '###', '####']);
assert.deepEqual(buildStaircase(0), []); // no rows, no lines

console.log('');
console.log('=== 2. A centred pyramid: spaces first, then symbols ===');

// Rule: row r has (rows - r) spaces, then (2 * r - 1) symbols. No trailing spaces.
function pyramidRow(rows, row) {
  let line = '';
  for (let space = 1; space <= rows - row; space++) {
    line = line + ' ';
  }
  for (let symbol = 1; symbol <= 2 * row - 1; symbol++) {
    line = line + '*';
  }
  return line;
}

function buildPyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    lines.push(pyramidRow(rows, row));
  }
  return lines;
}

const pyramid = buildPyramid(4);
console.log(pyramid.join('\n'));
assert.deepEqual(pyramid, ['   *', '  ***', ' *****', '*******']);

console.log('');
console.log('=== 3. A hollow frame (cell rule) ===');

// Rule: a cell is '*' when it lies on the border, otherwise a space.
function buildFrame(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      const onBorder = row === 1 || row === rows || column === 1 || column === columns;
      line = line + (onBorder ? '*' : ' ');
    }
    lines.push(line);
  }
  return lines;
}

const frame = buildFrame(4, 6);
console.log(frame.join('\n'));
assert.deepEqual(frame, ['******', '*    *', '*    *', '******']);
assert.deepEqual(buildFrame(1, 3), ['***']); // a single row is all border

console.log('');
console.log('=== 4. A diamond: reuse the row builder and mirror ===');

function buildDiamond(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(pyramidRow(size, row)); // growing half, including the widest row
  }
  for (let row = size - 1; row >= 1; row--) {
    lines.push(pyramidRow(size, row)); // shrinking half, starting below the widest row
  }
  return lines;
}

const diamond = buildDiamond(3);
console.log(diamond.join('\n'));
assert.deepEqual(diamond, ['  *', ' ***', '*****', ' ***', '  *']);
assert.equal(buildDiamond(4).length, 7); // 2 * size - 1 rows

console.log('');
console.log("=== 5. Pascal's triangle: each row grows from the row before ===");

function buildPascal(rows) {
  const triangle = [];
  let previous = [];
  for (let row = 1; row <= rows; row++) {
    const current = [];
    for (let index = 0; index < row; index++) {
      if (index === 0 || index === row - 1) {
        current.push(1); // every row starts and ends with 1
      } else {
        current.push(previous[index - 1] + previous[index]); // the two numbers above
      }
    }
    triangle.push(current);
    previous = current;
  }
  return triangle;
}

const pascal = buildPascal(5);
for (let row = 1; row <= pascal.length; row++) {
  console.log(' '.repeat(pascal.length - row) + pascal[row - 1].join(' '));
}
assert.deepEqual(pascal, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]);

console.log('');
console.log('=== 6. A cycle with %: where is the wave on each column? ===');

// With a height of 3 the wave goes 1, 2, 3, 2, 1, 2, 3, ... (a cycle of 4 steps).
function waveHeight(column, height) {
  const cycleLength = 2 * (height - 1);
  const step = (column - 1) % cycleLength;
  return step < height ? step + 1 : cycleLength - step + 1;
}

let positions = '';
for (let column = 1; column <= 9; column++) {
  positions = positions + waveHeight(column, 3) + ' ';
}
console.log(positions.trim());
assert.equal(positions.trim(), '1 2 3 2 1 2 3 2 1');

console.log('');
console.log('=== 7. Letters come from a string; % wraps past Z ===');

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
console.log(ALPHABET[0] + ALPHABET[1] + ALPHABET[2], ALPHABET[27 % 26]);
assert.equal(ALPHABET[25], 'Z');
assert.equal(ALPHABET[26 % 26], 'A'); // the 27th letter wraps back to A

console.log('');
console.log('All examples passed.');
