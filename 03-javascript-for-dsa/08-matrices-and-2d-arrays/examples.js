'use strict';

// Matrices and Two-Dimensional Arrays: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If a claim were false,
// the program would stop with an AssertionError instead of printing "All examples passed."

const assert = require('node:assert/strict');

// 1. Build a grid with loops, then read it. Every row is created inside the loop.
const rows = 3;
const cols = 4;
const grid = [];
for (let row = 0; row < rows; row += 1) {
  const currentRow = []; // a brand-new array for every row
  for (let col = 0; col < cols; col += 1) {
    currentRow.push(row * 10 + col); // tens digit = row, ones digit = column
  }
  grid.push(currentRow);
}
console.log(grid.map((line) => line.join(' ')).join('\n'));
assert.equal(grid.length, 3);
assert.equal(grid[0].length, 4);
assert.equal(grid[1][2], 12);
assert.deepEqual(grid[2], [20, 21, 22, 23]);

// 2. Totals by row, by column and along the diagonals.
function rowTotals(matrix) {
  const totals = [];
  for (let row = 0; row < matrix.length; row += 1) {
    let total = 0;
    for (let col = 0; col < matrix[row].length; col += 1) {
      total += matrix[row][col];
    }
    totals.push(total);
  }
  return totals;
}

function columnTotals(matrix) {
  const totals = [];
  for (let col = 0; col < matrix[0].length; col += 1) {
    let total = 0;
    for (let row = 0; row < matrix.length; row += 1) {
      total += matrix[row][col];
    }
    totals.push(total);
  }
  return totals;
}

function diagonalTotals(square) {
  let main = 0;
  let anti = 0;
  for (let i = 0; i < square.length; i += 1) {
    main += square[i][i]; // row === col
    anti += square[i][square.length - 1 - i]; // row + col === n - 1
  }
  return { main, anti };
}

const small = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
console.log(rowTotals(small), columnTotals(small), diagonalTotals(small));
assert.deepEqual(rowTotals(small), [6, 15, 24]);
assert.deepEqual(columnTotals(small), [12, 15, 18]);
assert.deepEqual(diagonalTotals(small), { main: 15, anti: 15 });
assert.deepEqual(columnTotals([[1, 2, 3], [4, 5, 6]]), [5, 7, 9]); // a rectangle, not a square

// 3. The shared-row trap, safe creation, and copying a grid.
const trapped = Array(3).fill([]);
trapped[0].push('X');
assert.deepEqual(trapped, [['X'], ['X'], ['X']]); // one row, three tickets
assert.equal(trapped[0], trapped[1]); // strict assert.equal uses ===: the very same array

const safe = Array.from({ length: 3 }, () => []);
safe[0].push('X');
assert.deepEqual(safe, [['X'], [], []]);
assert.notEqual(safe[0], safe[1]);

const original = [[1, 2], [3, 4]];
const shallow = original.slice(); // copies only the outer array
const deep = original.map((row) => row.slice()); // copies every row too
shallow[0][0] = 99;
deep[1][1] = 77;
assert.deepEqual(original, [[99, 2], [3, 4]]); // changed through the shallow copy only
assert.equal(shallow[0], original[0]);
assert.notEqual(deep[0], original[0]);
console.log(trapped, safe);

// 4. Transpose, flatten, reshape and the flat-index formula.
function transpose(matrix) {
  const result = [];
  for (let col = 0; col < matrix[0].length; col += 1) {
    const newRow = [];
    for (let row = 0; row < matrix.length; row += 1) {
      newRow.push(matrix[row][col]);
    }
    result.push(newRow);
  }
  return result;
}

function flatten(matrix) {
  const flat = [];
  for (const row of matrix) {
    for (const value of row) {
      flat.push(value);
    }
  }
  return flat;
}

function reshape(flat, newRows, newCols) {
  const result = [];
  for (let row = 0; row < newRows; row += 1) {
    const newRow = [];
    for (let col = 0; col < newCols; col += 1) {
      newRow.push(flat[row * newCols + col]);
    }
    result.push(newRow);
  }
  return result;
}

const twoByThree = [[1, 2, 3], [4, 5, 6]];
console.log(transpose(twoByThree), flatten(twoByThree), reshape([1, 2, 3, 4, 5, 6], 3, 2));
assert.deepEqual(transpose(twoByThree), [[1, 4], [2, 5], [3, 6]]);
assert.deepEqual(flatten(twoByThree), [1, 2, 3, 4, 5, 6]);
assert.deepEqual(reshape([1, 2, 3, 4, 5, 6], 3, 2), [[1, 2], [3, 4], [5, 6]]);
assert.equal(twoByThree[Math.floor(4 / 3)][4 % 3], 5); // flat index 4 with 3 columns: row 1, column 1

// 5. Neighbours with boundary checks, and a grid made from text.
const DIRECTIONS = [[-1, 0], [1, 0], [0, -1], [0, 1]]; // up, down, left, right

function isInside(matrix, row, col) {
  return row >= 0 && row < matrix.length && col >= 0 && col < matrix[0].length;
}

function neighbourValues(matrix, row, col) {
  const values = [];
  for (const [rowStep, colStep] of DIRECTIONS) {
    const nextRow = row + rowStep;
    const nextCol = col + colStep;
    if (isInside(matrix, nextRow, nextCol)) {
      values.push(matrix[nextRow][nextCol]);
    }
  }
  return values;
}

assert.deepEqual(neighbourValues(small, 1, 1), [2, 8, 4, 6]); // interior: four neighbours
assert.deepEqual(neighbourValues(small, 0, 1), [5, 1, 3]); // top edge: no "up"
assert.deepEqual(neighbourValues(small, 0, 0), [4, 2]); // corner: two neighbours
assert.equal(small[0][-1], undefined); // a bad column does not throw ...
assert.throws(() => small[3][0], TypeError); // ... a bad row followed by a column does

const maze = ['#.#', '...'].map((line) => line.split(''));
maze[1][1] = 'S';
assert.deepEqual(maze.map((row) => row.join('')), ['#.#', '.S.']);
console.log(neighbourValues(small, 0, 0), maze.map((row) => row.join('')));

console.log('All examples passed.');
