// Runnable examples for the Matrix Traversal lesson. Run with: node examples.js
const assert = require('node:assert/strict');

// ---------- Example 1: direction array and bounds check ----------
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left

function isInside(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}

function neighbourValues(grid, row, col) {
  const values = [];
  for (let d = 0; d < DIRECTIONS.length; d++) {
    const nextRow = row + DIRECTIONS[d][0];
    const nextCol = col + DIRECTIONS[d][1];
    if (isInside(grid, nextRow, nextCol)) {
      values.push(grid[nextRow][nextCol]);
    }
  }
  return values;
}

const sample = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
];
console.log('Example 1 centre:', neighbourValues(sample, 1, 1).join(' '));
console.log('Example 1 corner:', neighbourValues(sample, 0, 0).join(' '));
assert.deepEqual(neighbourValues(sample, 1, 1), [2, 6, 8, 4]);
assert.deepEqual(neighbourValues(sample, 0, 0), [2, 4]);

// ---------- Example 2: spiral order by shrinking four borders ----------
function spiralOrder(grid) {
  const result = [];
  let top = 0;
  let bottom = grid.length - 1;
  let left = 0;
  let right = grid[0].length - 1;

  while (top <= bottom && left <= right) {
    for (let col = left; col <= right; col++) result.push(grid[top][col]);
    top += 1;
    for (let row = top; row <= bottom; row++) result.push(grid[row][right]);
    right -= 1;
    if (top <= bottom) {
      for (let col = right; col >= left; col--) result.push(grid[bottom][col]);
      bottom -= 1;
    }
    if (left <= right) {
      for (let row = bottom; row >= top; row--) result.push(grid[row][left]);
      left += 1;
    }
  }
  return result;
}

const wide = [
  [1, 2, 3, 4],
  [5, 6, 7, 8],
  [9, 10, 11, 12],
];
console.log('Example 2 wide:', spiralOrder(wide).join(' '));
console.log('Example 2 one row:', spiralOrder([[7, 8, 9]]).join(' '));
assert.deepEqual(spiralOrder(wide), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]);
assert.deepEqual(spiralOrder([[7], [8], [9]]), [7, 8, 9]);

// ---------- Example 3: rotate a square 90 degrees clockwise, in place ----------
function swapCells(grid, rowA, colA, rowB, colB) {
  const held = grid[rowA][colA];
  grid[rowA][colA] = grid[rowB][colB];
  grid[rowB][colB] = held;
}

function rotateClockwise(grid) {
  const size = grid.length;
  for (let row = 0; row < size; row++) {
    for (let col = row + 1; col < size; col++) {
      swapCells(grid, row, col, col, row); // transpose
    }
  }
  for (let row = 0; row < size; row++) {
    let left = 0;
    let right = size - 1;
    while (left < right) {
      swapCells(grid, row, left, row, right); // reverse each row
      left += 1;
      right -= 1;
    }
  }
}

const picture = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
];
rotateClockwise(picture);
console.log('Example 3 rotated:', picture.map((row) => row.join('')).join(' / '));
assert.deepEqual(picture, [[7, 4, 1], [8, 5, 2], [9, 6, 3]]);

// ---------- Example 4: 2D prefix sums, any rectangle in constant time ----------
function buildPrefix(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const prefix = [];
  for (let row = 0; row <= rows; row++) {
    prefix.push(new Array(cols + 1).fill(0)); // extra zero row and column
  }
  for (let row = 1; row <= rows; row++) {
    for (let col = 1; col <= cols; col++) {
      prefix[row][col] =
        grid[row - 1][col - 1] + prefix[row - 1][col] + prefix[row][col - 1] - prefix[row - 1][col - 1];
    }
  }
  return prefix;
}

function rectangleSum(prefix, row1, col1, row2, col2) {
  return prefix[row2 + 1][col2 + 1] - prefix[row1][col2 + 1] - prefix[row2 + 1][col1] + prefix[row1][col1];
}

const prefix = buildPrefix(wide);
console.log('Example 4 whole grid:', rectangleSum(prefix, 0, 0, 2, 3));
console.log('Example 4 middle block:', rectangleSum(prefix, 1, 1, 2, 2));
assert.equal(rectangleSum(prefix, 0, 0, 2, 3), 78);
assert.equal(rectangleSum(prefix, 1, 1, 2, 2), 34);
assert.equal(rectangleSum(prefix, 2, 3, 2, 3), 12);

console.log('All matrix traversal examples passed');
