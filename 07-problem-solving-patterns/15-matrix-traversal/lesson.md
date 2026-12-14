# Matrix Traversal

> **Phase 7 · Topic 15 of 16 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Intervals and Merging](../../07-problem-solving-patterns/14-intervals-and-merging/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A grid is everywhere. A spreadsheet is a grid of cells. A photo is a grid of pixels. A chessboard, a sudoku puzzle, a cinema seating plan, a map divided into squares and a tiled floor are all grids. Programs that handle them keep asking the same kinds of question:

- **Which cell do I visit next?** Reading a table row by row needs only two loops. Reading it in a spiral (a scanner), along diagonals (a heat map) or ring by ring (a blur that works from the edge inward) needs a plan.
- **What is next to this cell?** Minesweeper counts neighbouring mines, a paint program blurs a pixel using its neighbours, and a board game checks whether a move stays on the board.
- **How do I change the grid without a second copy?** Turning a photo 90 degrees on a phone with little memory is done by swapping pixels inside the same grid.
- **How do I answer many "total of this rectangle" questions quickly?** Image software and map tools precompute totals once.
- **Is this board legal?** Sudoku, tic-tac-toe and chess checkers all scan rows, columns and blocks.

In DSA interviews, "spiral order", "rotate image", "set matrix zeroes", "search a 2D matrix", "game of life" and "valid sudoku" are classics. None needs a new data structure. They need **careful control of row and column numbers**, and that is a skill you can practise.

This topic is about the **order of visiting and changing cells**. It does not teach searching through a grid for a path or a connected region (flood fill, islands, shortest route). Those use a queue or recursion and belong to [Breadth-First Search](../../07-problem-solving-patterns/10-breadth-first-search/lesson.md) and [Depth-First Search](../../07-problem-solving-patterns/11-depth-first-search/lesson.md).

## B. Prerequisites

- Building a grid as an array of row arrays, reading `grid[row][col]`, and the difference between rows and columns: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Nested loops, and `break`/`return` inside them: [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Arrays: `push`, `length`, swapping two items with a temporary variable: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Rows are shared references, so `new Array(3).fill([])` is a trap, and a copy of a grid must copy each row: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Reversing from both ends with two index variables: [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md).
- Running totals and the "subtract the part before" idea: [Prefix Sums](../../07-problem-solving-patterns/04-prefix-sums/lesson.md).
- Halving a sorted range: [Binary Search](../../06-searching-and-sorting/02-binary-search/lesson.md).

## C. Explanation from zero

### C.1 A grid is a table with two addresses

Picture a cinema. Every seat is named by its **row** (which line, counted from the front) and its **column** (how far along the line). A grid in JavaScript is the same: an array whose items are rows, and each row is an array of cells.

```text
          col 0  col 1  col 2
row 0  [    1      2      3  ]
row 1  [    4      5      6  ]
row 2  [    7      8      9  ]
```

`grid[1][2]` means "go to row 1, then column 2", which is `6`. Row comes first. Counting starts at 0, so a grid with `rows` rows has valid row numbers `0` to `rows - 1`. We call the pair `(row, col)` a **coordinate**.

Useful facts, with `rows` and `cols` as the size:

- The **last row** is `rows - 1`, the **last column** is `cols - 1`.
- A cell is on the **border** if `row` is `0` or `rows - 1`, or `col` is `0` or `cols - 1`.
- A grid is **square** when `rows` equals `cols`. Many transformations (such as rotating in place) need that.
- The number of cells is `rows * cols`. Any full walk therefore takes at least that many steps. We write the cost as **O(rows * cols)**, and say "m by n" when the numbers differ.

### C.2 Traversal orders

A **traversal** is a rule for visiting every cell exactly once, in a chosen order. Here are the ones this topic uses.

**Row-major** reads each row left to right, top to bottom. It is two nested loops, rows outside. **Column-major** swaps the loops: columns outside, rows inside.

**Snake (boustrophedon)** reads row 0 left to right, row 1 right to left, row 2 left to right, and so on, like a farmer ploughing a field. It is row-major with every second row reversed.

**Diagonals.** Two facts make diagonals easy. Every cell on one "down-right" diagonal has the same `row - col`. Every cell on one "up-right" (anti) diagonal has the same `row + col`. In the sample grid, `1, 5, 9` all have `row - col = 0`, and `3, 5, 7` all have `row + col = 2`. A **zig-zag** read goes up one anti-diagonal, then down the next.

**Layers (rings).** Peel an onion: layer 0 is the border, layer 1 is the border of what remains, and so on. A cell's layer number is its distance from the nearest edge: `min(row, col, rows - 1 - row, cols - 1 - col)`. A grid has `ceil(min(rows, cols) / 2)` layers.

**Spiral** reads layer 0 clockwise, then layer 1 clockwise, and so on. It is the layer idea plus a rule for the corners.

### C.3 Direction arrays and bounds checks

Moving to a neighbour means adding a small step to the row and column. Instead of writing four separate `if` blocks, store the steps in an array called a **direction array**:

```text
index   step (row, col)   meaning
  0       (-1,  0)        up
  1       ( 0, +1)        right
  2       (+1,  0)        down
  3       ( 0, -1)        left
```

A loop over the four steps visits all four neighbours with one block of code. Add four more steps for the diagonal neighbours (eight in total, "king moves"). The **order of the array matters** when you need to **turn**: up, right, down, left is clockwise, so "turn right" is `index = (index + 1) % 4`. The `%` (remainder) makes 3 wrap back to 0.

A **bounds check** asks "is this coordinate still on the grid?" before reading it. Reading `grid[-1]` gives `undefined`, and reading `grid[-1][0]` crashes with a TypeError. So the check comes **first**: `row >= 0 && row < rows && col >= 0 && col < cols`. We put it in a tiny function, `isInside`, so that no one forgets half of it.

### C.4 Changing a grid in place

"In place" means the answer is built inside the same grid, using O(1) extra memory (a few variables). Two ideas cover most problems.

**Reflect.** Reversing every row mirrors the grid left to right. Reversing the order of the rows mirrors it top to bottom. Each is the two-pointer reverse you already know.

**Transpose** swaps `grid[row][col]` with `grid[col][row]`, turning rows into columns. It needs a square grid when done in place, and you swap each pair only once (only the cells with `col > row`), otherwise you swap twice and undo your work.

**Rotate 90 degrees clockwise = transpose, then reverse each row.** Try it on the sample: the transpose gives rows `1 4 7 / 2 5 8 / 3 6 9`; reversing each row gives `7 4 1 / 8 5 2 / 9 6 3`, which is the sample turned clockwise. Counterclockwise is "reverse each row, then transpose" (or transpose, then reverse the order of the rows). A 180-degree turn is both reflections.

### C.5 Searching a sorted matrix

Two common promises about sorting:

1. **Every row is sorted, and each row starts above the last number of the row before.** Read in row-major order it is one long sorted list of `rows * cols` items. Do binary search on the flat position `p` from `0` to `rows * cols - 1`; the cell is `row = floor(p / cols)`, `col = p % cols`. Cost O(log(rows * cols)).
2. **Every row is sorted left to right and every column is sorted top to bottom, but rows do not chain.** Start at the **top-right** corner. If the cell equals the target, you are done. If it is **bigger** than the target, nothing below it in this column can help (those are bigger still), so move left. If it is **smaller**, nothing to its left in this row can help (those are smaller still), so move down. Each step throws away a whole row or column, so at most `rows + cols` steps: O(rows + cols). It is like walking down a staircase.

### C.6 Totals of rectangles: 2D prefix sums

In one dimension, `prefix[i]` stores the total of the first `i` items, and a range total is a subtraction. In two dimensions, `prefix[r][c]` stores the total of the rectangle from the top-left corner down to (but not including) row `r` and column `c`. We store one **extra zero row and zero column** so that rectangles touching the edge need no special case.

To build it, each cell adds its own value to the total above and the total to the left, then subtracts the overlap that was counted twice:

```text
prefix[r][c] = grid[r-1][c-1] + prefix[r-1][c] + prefix[r][c-1] - prefix[r-1][c-1]
```

To get the total of the rectangle with corners `(r1, c1)` and `(r2, c2)` (both inclusive), take the big rectangle, cut off the strip above and the strip to the left, and add back the corner that was cut twice:

```text
sum = prefix[r2+1][c2+1] - prefix[r1][c2+1] - prefix[r2+1][c1] + prefix[r1][c1]
```

Building costs O(rows * cols) once. Every question after that costs O(1).

### C.7 Updating everything at once

Some rules say "every cell changes **at the same time**, based on the old grid" (Conway's Game of Life is the famous one). If you update cell by cell in the same grid, later cells read already-changed neighbours and the result is wrong. There are two fixes:

- **Read from a copy.** Copy the grid, read from the copy, write into the original. Simple, O(rows * cols) extra space.
- **Encode both states in one cell.** If a cell holds `0` or `1`, store `2` for "was 1, becomes 0" and `3` for "was 0, becomes 1". Reading the old value is `value % 2`; the new value is `value >= 2` flipped by a rule. After one pass, a second pass replaces each code by its final state. O(1) extra space.

The same idea gives **in-place marking**: use a spare corner of the data (the first row and first column, or a special value such as `-1`) as notes. "Set matrix zeroes" is the standard example: if a cell is 0, its whole row and column become 0, but you must not let freshly written zeros trigger more zeroing.

### C.8 Checking boards

Sudoku asks that each row, each column and each 3 by 3 box has no repeated digit. A **Set** per row, per column and per box does the checking. The box of cell `(row, col)` is `floor(row / 3) * 3 + floor(col / 3)`, numbered 0 to 8 left to right, top to bottom. Tic-tac-toe, Connect Four and chess checkers use the same machinery: a direction array plus a bounds check, walking away from a piece until a rule stops you.

## D. Syntax and rules

There is no new syntax. The patterns below are templates you will adapt.

```js
// Template 1: visit the four neighbours
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left
for (let d = 0; d < DIRECTIONS.length; d++) {
  const nextRow = row + DIRECTIONS[d][0];
  const nextCol = col + DIRECTIONS[d][1];
  if (isInside(grid, nextRow, nextCol)) {
    // use grid[nextRow][nextCol]
  }
}
```

```text
Template 2: spiral with four shrinking borders
top = 0, bottom = rows-1, left = 0, right = cols-1
while top <= bottom and left <= right:
    read top row left->right;       top++
    read right column top->bottom;  right--
    if top <= bottom: read bottom row right->left;  bottom--
    if left <= right: read left column bottom->top; left++

Template 3: rotate a square one layer at a time (four-way swap)
for layer = 0 .. size/2 - 1:
    for i = layer .. size-layer-2:
        save top; top <- left; left <- bottom; bottom <- right; right <- saved

Template 4: staircase search
row = 0, col = cols-1
while row < rows and col >= 0:
    if grid[row][col] == target: found
    else if grid[row][col] > target: col--
    else: row++
```

Rules, with reasons:

1. **Row first, column second.** `grid[row][col]`. Mixing them gives the wrong cell on rectangles and silently works on squares, which hides the bug.
2. **Bounds check before reading.** The check protects against a crash (`grid[-1][0]`) or a silent `undefined`.
3. **Use `rows = grid.length` and `cols = grid[0].length`.** Check for an empty grid first if the problem allows one.
4. **Build rows separately.** `new Array(rows).fill(new Array(cols).fill(0))` makes every row the same array. Use a loop that creates a new row each time.
5. **Do not mutate the input unless the problem says "in place".** Otherwise return a new grid.
6. **After shrinking a border, re-check it before the second half of a loop.** Spirals on a single row or column otherwise repeat cells (Mistake 4).
7. **Complexity.** Name the sizes: `rows * cols` cells. A full walk is O(rows * cols) time. Extra space is O(1) if you only keep a few variables, O(rows * cols) if you build a new grid.

## E. Code examples

### Example 1: Neighbours with a direction array

**Problem.** Given a grid and a cell `(row, col)`, list the values of the neighbours above, to the right, below and to the left, skipping any that fall off the grid.

**Plan.**

```text
for each of the four steps (in the order up, right, down, left):
    compute the neighbour's coordinate
    if it is inside the grid, add its value to the list
```

```js
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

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
console.log(neighbourValues(sample, 1, 1).join(' '));
console.log(neighbourValues(sample, 0, 0).join(' '));
```

```output
2 6 8 4
2 4
```

**Line by line.**

1. `DIRECTIONS` holds four `[rowStep, colStep]` pairs. The order is up, right, down, left.
2. `isInside` is true only when both the row and the column are in range. It is the single place that knows the grid's shape.
3. `neighbourValues` makes an empty list, then loops over the four steps with the index `d`.
4. `nextRow` and `nextCol` add the step to the current coordinate.
5. The `if` skips off-grid neighbours. For the corner `(0, 0)`, "up" gives row `-1` and "left" gives column `-1`, so only `2` (right) and `4` (down) remain.
6. The centre cell has all four neighbours, in direction order `2, 6, 8, 4`.

### Example 2: Spiral order

**Problem.** Return all values of a rectangle grid in clockwise spiral order, starting at the top-left.

**Plan.** Keep four borders: `top`, `bottom`, `left`, `right`. Read the top row, then the right column, then the bottom row, then the left column, shrinking the matching border after each. Repeat while the borders have not crossed.

```js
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
console.log(spiralOrder(wide).join(' '));
console.log(spiralOrder([[7, 8, 9]]).join(' '));
```

```output
1 2 3 4 8 12 11 10 9 5 6 7
7 8 9
```

**Line by line.**

1. The four borders start at the outer edges.
2. The `while` condition says the remaining rectangle still has at least one row and one column.
3. The first loop reads the top row across and then `top += 1` removes it. The second reads the right column down (starting below the row just read) and `right -= 1` removes it.
4. Before reading the bottom row we ask `top <= bottom`. After the first two steps there might be no rows left, for example in a single-row grid. Without this check `[[7, 8, 9]]` would read `7 8 9` and then read the same row backwards.
5. Likewise `left <= right` guards the left column.
6. For the 3 by 4 grid, the first pass reads `1 2 3 4`, `8 12`, `11 10 9`, `5`. The remaining rectangle is `6 7`, read by the next pass.

### Example 3: Rotate a square in place

**Problem.** Turn a square grid 90 degrees clockwise without making a second grid.

**Plan.** Transpose (swap each pair across the main diagonal once), then reverse every row with two pointers.

```js
function swapCells(grid, rowA, colA, rowB, colB) {
  const held = grid[rowA][colA];
  grid[rowA][colA] = grid[rowB][colB];
  grid[rowB][colB] = held;
}

function rotateClockwise(grid) {
  const size = grid.length;
  for (let row = 0; row < size; row++) {
    for (let col = row + 1; col < size; col++) {
      swapCells(grid, row, col, col, row);
    }
  }
  for (let row = 0; row < size; row++) {
    let left = 0;
    let right = size - 1;
    while (left < right) {
      swapCells(grid, row, left, row, right);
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
console.log(picture.map((row) => row.join('')).join(' / '));
```

```output
741 / 852 / 963
```

**Line by line.**

1. `swapCells` swaps two cells through a temporary variable `held`.
2. The first double loop starts `col` at `row + 1`, so it only visits cells above the main diagonal. Each pair is swapped once.
3. The second loop reverses each row: `left` and `right` move toward each other and swap until they meet.
4. The result prints each row as digits. `7 4 1`, `8 5 2`, `9 6 3` is the original grid turned clockwise: the old left column (`1 4 7`, read bottom-up as `7 4 1`) is now the top row.
5. Extra space is O(1). Time is O(size * size).

### Example 4: Rectangle totals with 2D prefix sums

**Problem.** Answer many "total of the rectangle from `(row1, col1)` to `(row2, col2)`" questions quickly.

**Plan.** Build a prefix table with an extra zero row and column once, then answer each query with four lookups.

```js
function buildPrefix(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const prefix = [];
  for (let row = 0; row <= rows; row++) {
    prefix.push(new Array(cols + 1).fill(0));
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

const prefix = buildPrefix([
  [1, 2, 3, 4],
  [5, 6, 7, 8],
  [9, 10, 11, 12],
]);
console.log(rectangleSum(prefix, 0, 0, 2, 3));
console.log(rectangleSum(prefix, 1, 1, 2, 2));
```

```output
78
34
```

**Line by line.**

1. The loop builds `rows + 1` rows, each a **fresh** array of `cols + 1` zeros. Row 0 and column 0 stay zero.
2. The double loop fills the table. Each entry is the cell itself plus the total above plus the total to the left, minus the overlap.
3. `rectangleSum` takes the big rectangle ending at `(row2, col2)`, subtracts the strip above row `row1` and the strip left of column `col1`, and adds back the corner that was subtracted twice.
4. The whole grid sums to 78. The block `6 7 10 11` is `34`.
5. Building is O(rows * cols); each query is O(1); extra space is O(rows * cols).

## F. Manual dry runs

### Dry run 1: Spiral order of a 3 by 3 grid

Grid `1 2 3 / 4 5 6 / 7 8 9`. Borders start as `top 0, bottom 2, left 0, right 2`.

| Step | Action | top | bottom | left | right | output so far |
|---|---|---|---|---|---|---|
| 1 | read top row | 1 | 2 | 0 | 2 | 1 2 3 |
| 2 | read right column rows 1..2 | 1 | 2 | 0 | 1 | 1 2 3 6 9 |
| 3 | `top <= bottom`: read bottom row cols 1..0 | 1 | 1 | 0 | 1 | 1 2 3 6 9 8 7 |
| 4 | `left <= right`: read left column rows 1..1 | 1 | 1 | 1 | 1 | 1 2 3 6 9 8 7 4 |
| 5 | pass 2: read top row col 1..1 | 2 | 1 | 1 | 1 | 1 2 3 6 9 8 7 4 5 |
| 6 | right column has no rows left; `top > bottom` ends the loop | 2 | 1 | 1 | 0 | 1 2 3 6 9 8 7 4 5 |

### Dry run 2: Staircase search for 14 in a sorted grid

Grid `1 4 7 11 / 2 5 8 12 / 3 6 9 16 / 10 13 14 17`, target `14`. Start at `row 0, col 3`.

| Step | row | col | cell | compare with 14 | move |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 11 | smaller | down |
| 2 | 1 | 3 | 12 | smaller | down |
| 3 | 2 | 3 | 16 | bigger | left |
| 4 | 2 | 2 | 9 | smaller | down |
| 5 | 3 | 2 | 14 | equal | found |

Five steps for 16 cells. The most it could ever need is `rows + cols - 1 = 7` steps.

### Dry run 3: 2D prefix table for a 2 by 3 grid

Grid `1 2 3 / 4 5 6`. Table has 3 rows and 4 columns, edge zeros included.

| Cell filled | formula | value |
|---|---|---|
| prefix[1][1] | 1 + 0 + 0 - 0 | 1 |
| prefix[1][2] | 2 + 0 + 1 - 0 | 3 |
| prefix[1][3] | 3 + 0 + 3 - 0 | 6 |
| prefix[2][1] | 4 + 1 + 0 - 0 | 5 |
| prefix[2][2] | 5 + 3 + 5 - 1 | 12 |
| prefix[2][3] | 6 + 6 + 12 - 3 | 21 |

`prefix[2][3] = 21` is the total of the whole grid (1+2+3+4+5+6).

## G. Common mistakes

### Mistake 1: Swapping row and column

**What you see:** the right answer on square grids, wrong or `undefined` on tall or wide ones. **Why:** `grid[col][row]` and `grid[row][col]` are different cells, and a rectangle has no row `col` when `col` is large. **Fix:** write `rows` and `cols` loop bounds by name, read `grid[row][col]`, and test with a rectangle such as 2 by 3.

### Mistake 2: Bounds check after the read

**What you see:** `TypeError: Cannot read properties of undefined`. **Why:** `grid[row + 1][col]` is evaluated before you know that `row + 1` exists. **Fix:** compute the new coordinate, call `isInside`, and only then read.

### Mistake 3: Shared rows

**What you see:** changing one cell changes a whole column. **Why:** `new Array(3).fill([0, 0])` puts the same row array in every slot. **Fix:** create each row inside a loop. Also copy a grid row by row (`grid[row].slice()`), not with `grid.slice()`.

### Mistake 4: Spiral repeating cells on a single row or column

**What you see:** `[[7, 8, 9]]` gives `7 8 9 8 7`. **Why:** after the top row is read and `top` grows, there is no bottom row left, but the code reads it anyway. **Fix:** the `top <= bottom` and `left <= right` checks before the last two reads.

### Mistake 5: Updating a simultaneous rule in place

**What you see:** a result that depends on the reading order, or cells changing "too early". **Why:** a cell reads a neighbour that was already updated in this same pass. **Fix:** read from a copy, or encode old and new state together and finish with a clean-up pass.

### Mistake 6: Transposing every pair twice

**What you see:** the grid comes back unchanged. **Why:** an inner loop that starts at `col = 0` swaps `(1, 2)` and later `(2, 1)` again, undoing the first swap. **Fix:** start at `col = row + 1`.

### Mistake 7: Prefix table without the extra row and column

**What you see:** rectangles that touch the top or left edge give wrong totals or `NaN`. **Why:** `prefix[row1 - 1]` becomes `prefix[-1]`. **Fix:** make the table one bigger on each side and read `prefix[row1][col1]` as shown in C.6.

## H. Guided exercises

### Guided exercise 1: Predict the neighbours

With `DIRECTIONS` as in Example 1 and the sample grid `1 2 3 / 4 5 6 / 7 8 9`, what does `neighbourValues(sample, 2, 1)` return?

<details><summary>Check your answer</summary>

Cell `(2, 1)` is `8`. Up is `(1, 1) = 5`. Right is `(2, 2) = 9`. Down is `(3, 1)`: row 3 does not exist, skipped. Left is `(2, 0) = 7`. Result: `[5, 9, 7]`.

</details>

### Guided exercise 2: Which layer?

For a 5 by 7 grid, how many layers are there, and what layer is the cell `(2, 3)` in?

<details><summary>Check your answer</summary>

Layers: `ceil(min(5, 7) / 2) = ceil(2.5) = 3`. For `(2, 3)`: `min(2, 3, 5 - 1 - 2, 7 - 1 - 3) = min(2, 3, 2, 3) = 2`. It is in layer 2, the innermost one (a single row of three cells).

</details>

### Guided exercise 3: Fill the staircase

A grid has sorted rows and sorted columns. You are at `grid[r][c]` starting from the top-right, and the cell is larger than the target. Which move do you make, and why is the discarded part safe?

<details><summary>Check your answer</summary>

Move left (`c -= 1`). Every cell below the current one in this column is at least as large as the current cell, so it is also larger than the target. The whole rest of this column is useless, and moving left discards it.

</details>

### Guided exercise 4: Rotate by hand

Rotate `1 2 / 3 4` clockwise with the transpose-then-reverse recipe. Show both steps.

<details><summary>Check your answer</summary>

Transpose: swap `2` and `3` to get `1 3 / 2 4`. Reverse each row: `3 1 / 4 2`. Check: the old left column `1, 3` (top to bottom) is now the top row read right to left, `3 1`.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Suggested pacing: attempt problems 1 to 10 after reading sections C and D, then re-read section G. Do 11 to 20 after you have done Example 3 yourself from a blank file. Problems 21 to 30 combine traversals and edge cases (single rows, single columns, empty-looking grids). From 31 on, write the plain version first, then improve it, and state the rows-by-columns cost.

## J. Mastery checklist

- [ ] I can write `grid[row][col]` correctly on a rectangle and name `rows` and `cols`.
- [ ] I can write a direction array and a bounds-check helper and use them to visit neighbours.
- [ ] I can read a grid in row-major, column-major, snake and diagonal order.
- [ ] I can explain why `row - col` is constant on a diagonal and `row + col` on an anti-diagonal.
- [ ] I can write a spiral traversal that is correct on one row, one column and a 1 by 1 grid.
- [ ] I can rotate a square grid 90 degrees in place using transpose plus reversing rows.
- [ ] I can search a row-and-column sorted grid with the staircase walk and explain why each move is safe.
- [ ] I can build a 2D prefix table and answer a rectangle total with four lookups.
- [ ] I can apply a "all cells at once" rule without reading already-updated cells.
- [ ] I can check a sudoku board with one Set per row, column and box.

## K. Revision

### Recap

A matrix problem is a problem about **order**: the order of visiting cells and the order of changing them. A direction array and a bounds check handle neighbours. Borders and layers handle spirals and rings. Transpose plus reversing handles rotation and reflection. Sorted rows and columns allow a staircase walk or a flat binary search. A 2D prefix table answers rectangle totals in constant time. Rules that change all cells at once need a copy or a two-state encoding.

### Rules to remember

- Row first, column second: `grid[row][col]`.
- Check bounds before you read, and keep the check in one helper.
- Create every row separately; copy a grid row by row.
- `row - col` is constant on a diagonal; `row + col` is constant on an anti-diagonal.
- Re-check `top <= bottom` and `left <= right` inside a spiral.
- Rotate clockwise = transpose, then reverse each row. Swap each transpose pair once.
- Staircase search starts at a corner where one move shrinks the search and the other grows it.
- Prefix tables get an extra zero row and column; subtract two strips and add back the corner.
- Simultaneous updates read the old state, never a half-new grid.

### Self-test

1. What is the coordinate of the bottom-right cell of a grid with 4 rows and 6 columns?

   <details><summary>Answer</summary>

   Row `3`, column `5`, because counting starts at 0.

   </details>

2. Why does a direction array help compared with four separate `if` blocks?

   <details><summary>Answer</summary>

   The neighbour logic (compute coordinate, check bounds, use the cell) is written once and run for every step. Changing to eight directions means adding four pairs, not copying code.

   </details>

3. In a 4 by 4 grid, which cells share the anti-diagonal of `(0, 3)`?

   <details><summary>Answer</summary>

   Those with `row + col = 3`: `(0, 3)`, `(1, 2)`, `(2, 1)`, `(3, 0)`.

   </details>

4. Why can a staircase search start at the top-left corner?

   <details><summary>Answer</summary>

   It cannot. From the top-left, both right and down give bigger values, so a comparison never tells you which way to go. The top-right (or bottom-left) corner has one smaller and one bigger direction.

   </details>

5. A prefix table `prefix` is built with an extra zero row and column. What is the sum of the single cell `(r, c)` in terms of `prefix`?

   <details><summary>Answer</summary>

   `prefix[r+1][c+1] - prefix[r][c+1] - prefix[r+1][c] + prefix[r][c]`, the rectangle formula with `r1 = r2 = r` and `c1 = c2 = c`.

   </details>

---

**Previous:** [Intervals and Merging](../14-intervals-and-merging/lesson.md) · **Next:** [Monotonic Stacks and Queues (Introduction)](../16-monotonic-stacks-and-queues/lesson.md)
