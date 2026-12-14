# Matrices and Two-Dimensional Arrays

> **Phase 3 · Topic 8 of 12 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [Frequency Counters](../07-frequency-counters/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A plain array is one line of items, like a single shelf. Many things are not a single line: a spreadsheet, a chessboard, a cinema seating plan, a photograph made of pixels. They have **rows and columns**. In JavaScript you store such a table as an array whose items are themselves arrays: a **two-dimensional array**, also called a **grid** or a **matrix**.

You will meet grids in real programs and in DSA:

- **Images and games.** A picture is a grid of pixels; blurring it means looking at each pixel's neighbours. Tic-tac-toe, chess, Minesweeper, Sudoku and the Game of Life are grids too.
- **Interview problems.** "Spiral order", "rotate the image", "word search" and "number of islands" all start from a grid. This topic builds the toolkit; the named patterns come in Phase 7 and the graph topics.
- **Tables of answers.** Dynamic programming tables, adjacency matrices and matrix multiplication are all 2D arrays.

There is also a famous bug, "I changed one row and every row changed". It comes from how grids are created, and understanding it prepares you for the next topic on references and copying.

## B. Prerequisites

- Arrays, indexes, `push`, `slice`, and the idea that an array variable holds a **reference** (a ticket saying where the array lives): [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- A loop inside a loop: [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Functions, parameters and `return`: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md). Arrow functions: [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md).
- Index loops and in-place changes, including `new Array(size).fill(value)`: [Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md).
- Empty and one-item inputs: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- A few problems at the end use a `Set`: [Map and Set](../06-map-and-set/lesson.md).

## C. Explanation from zero

### A block of flats

An ordinary array is a single shelf of numbered boxes. A grid is more like a **block of flats**: to reach a flat you first choose the **floor**, then the **door** on that floor. The building is an array, and each slot holds one corridor, which is itself an array. Here is a grid with 3 rows and 4 columns. Each cell's value spells its own address (tens digit = row, ones digit = column), so you can check any position by reading the number.

```text
              col 0   col 1   col 2   col 3
            +-------+-------+-------+-------+
   row 0    |   0   |   1   |   2   |   3   |
            +-------+-------+-------+-------+
   row 1    |  10   |  11   |  12   |  13   |
            +-------+-------+-------+-------+
   row 2    |  20   |  21   |  22   |  23   |
            +-------+-------+-------+-------+
```

In code this is `[[0, 1, 2, 3], [10, 11, 12, 13], [20, 21, 22, 23]]`.

Words to know:

- **Row:** one inner array, a horizontal line of cells. **Column:** the cells at the same position in every row, a vertical line. JavaScript has no "column" object; to get a column you collect `grid[0][c]`, `grid[1][c]`, `grid[2][c]` yourself.
- **Cell:** one value, with an address `(row, col)`. Rows always come first.
- **Dimensions:** the number of rows by the number of columns. The grid above is "3 by 4". `grid.length` is the number of rows and `grid[0].length` is the number of columns.
- **Square matrix:** rows equal columns. **Rectangular:** every row has the same length. **Jagged:** rows have different lengths (legal in JavaScript, but most grid problems promise rectangular input).
- **Matrix** is the mathematicians' word for a rectangle of numbers. Programmers use "matrix", "grid" and "2D array" almost interchangeably.

### Reading a cell takes two steps

`grid[1][2]` is two readings in a row. `grid[1]` reads the outer array and returns **row 1**, which is an array. The second `[2]` reads inside that row and returns the cell. Floor first, then door. The value is `12`.

### What the computer is doing

From the arrays lesson: an array variable holds a ticket (a reference) to where the array lives. A grid is the same idea one level deeper. The outer array has one slot per row, and **each slot holds a ticket to a separate row array**.

```text
grid
 |
 v
+---+---+---+
| * | * | * |      outer array: 3 slots, each holding a ticket
+-|-+-|-+-|-+
  |   |   |
  |   |   +--->  [20, 21, 22, 23]     row 2
  |   +------->  [10, 11, 12, 13]     row 1
  +----------->  [ 0,  1,  2,  3]     row 0
```

So a 3-row grid is **four** arrays: one outer array and three row arrays. This matters the moment you create or copy one.

### Creating a grid: the shared-row trap

Each slot of the outer array must hold a **different** row. Suppose you write `Array(3).fill([])`. JavaScript works out `[]` once (one empty array), and `fill` puts that same ticket into all three slots:

```text
trapped
 |
 v
+---+---+---+
| * | * | * |
+-|-+-|-+-|-+
   \  |  /
    v v v
     [ ]            one row array, three ways to reach it
```

Push `'X'` into "row 0" and rows 1 and 2 show it as well, because they are the same array. The cure is to create a **new** row for each slot, with a loop and `push` or with `Array.from` (both appear below). `fill` is safe only for values that are copied: numbers, strings, booleans and `null`.

### Visiting every cell: row by row or column by column

Two nested loops visit every cell. **Which loop is outside decides the order.**

```text
 outer loop = rows                 outer loop = columns
 (row-major order)                 (column-major order)

       c0  c1  c2  c3                    c0  c1  c2  c3
  r0    0   1   2   3               r0    0   3   6   9
  r1    4   5   6   7               r1    1   4   7  10
  r2    8   9  10  11               r2    2   5   8  11
```

The numbers show the visiting order. **Row-major** (rows outside) reads like a page of text and suits anything per row, such as row sums. For anything per column, put the columns outside. Either way every cell is visited once: `rows * cols` steps.

### Diagonals

On a square grid, the **main diagonal** runs from top-left to bottom-right and holds the cells where `row === col`. The **anti-diagonal** runs top-right to bottom-left and holds the cells where `row + col === n - 1` (with `n` rows and `n` columns).

```text
   main diagonal (row == col)     anti-diagonal (row + col == 3)

         c0 c1 c2 c3                    c0 c1 c2 c3
    r0   X  .  .  .                r0   .  .  .  X
    r1   .  X  .  .                r1   .  .  X  .
    r2   .  .  X  .                r2   .  X  .  .
    r3   .  .  .  X                r3   X  .  .  .
```

A diagonal needs only one loop: `i` from `0` to `n - 1` reads `grid[i][i]` and `grid[i][n - 1 - i]`, which is `n` cells instead of `n * n`.

### Transpose

To **transpose** a grid is to swap its rows and columns: the cell at `(row, col)` moves to `(col, row)`. A 2-by-3 grid becomes 3-by-2.

```text
    original (2 rows, 3 cols)         transposed (3 rows, 2 cols)

          c0 c1 c2                          c0 c1
     r0    1  2  3                     r0    1  4
     r1    4  5  6                     r1    2  5
                                       r2    3  6
```

### Neighbours and the edge of the world

The **neighbours** of a cell are the cells that touch it: up, down, left and right (4 neighbours), or those plus the four diagonal touches (8 neighbours). Edge cells have fewer, and corners the fewest. Stepping "up" from row 0 leaves the grid, so **always ask "is this address inside the grid?" before reading it**, as you would not walk through a wall on a floor plan.

### Flat lists and grids

Data sometimes arrives as one long list that describes a grid. With `cols` columns, the first `cols` values are row 0, the next `cols` values are row 1, and so on, like cinema seats numbered across one row and then the next. The cell `(row, col)` sits at flat index `row * cols + col`. Going back: `row = Math.floor(index / cols)` and `col = index % cols`.

### Copying a grid

Because a grid is arrays of arrays, `grid.slice()` copies only the **outer** array: a new outer array whose slots still hold tickets to the **old rows**. The two grids share their rows, so changing a cell through one shows in the other. A real copy copies each row as well: `grid.map((row) => row.slice())`.

### What it costs

Reading or writing one cell costs O(1). Visiting every cell costs O(R * C), where `R` is the number of rows and `C` the number of columns. Collecting one column costs O(R), and a diagonal costs O(n) on an `n`-by-`n` grid. Storing a grid takes `R * C` cells plus `R` row arrays. (Real running time also depends on the engine; Big O describes how work *grows*.)

## D. Syntax and rules

### Creating grids

A literal, written out by hand:

```js
const tiny = [
  [1, 2],
  [3, 4],
];
```

Loops and `push` (the clearest way, shown in Example 1): make an empty outer array, and for each row make a **new** empty row, fill it with `push`, and `push` it into the outer array.

`Array.from` is the compact way. Look at it piece by piece:

```js
const zeros = Array.from({ length: 4 }, () => 0);
const evens = Array.from({ length: 4 }, (unused, index) => index * 2);
console.log(zeros);
console.log(evens);

function makeGrid(rows, cols, fillValue) {
  return Array.from({ length: rows }, () => Array.from({ length: cols }, () => fillValue));
}

const board = makeGrid(2, 3, '.');
board[0][1] = 'X';
console.log(board);
```

```output
[ 0, 0, 0, 0 ]
[ 0, 2, 4, 6 ]
[ [ '.', 'X', '.' ], [ '.', '.', '.' ] ]
```

- `Array.from(source, recipe)` builds a new array. The **source** can be anything with a `length`.
- `{ length: 4 }` is an object with one property. It means "pretend you are a list of 4 slots".
- The **recipe** is a function. `Array.from` calls it once for every slot, and whatever it returns goes into that slot. It receives two arguments: the slot's current value (always `undefined` here, so we name it `unused`) and the slot's `index`.
- `() => []` or `() => Array.from(...)` makes a brand-new array on every call. That is exactly why this is safe for rows, where `fill` was not.

For one row of numbers, `new Array(cols).fill(0)` is fine because `0` is copied by value.

### Reading, writing, sizes

```text
grid[row][col]            read one cell
grid[row][col] = value    write one cell
grid[row]                 one whole row (an array)
grid.length               number of rows
grid[0].length            number of columns (every row, if rectangular)
```

An empty grid `[]` has no `grid[0]`, so `grid[0].length` throws. Guard it: `if (grid.length === 0) { return ...; }`.

### Loop shapes

```js
// Every cell, row by row (row-major)
for (let row = 0; row < rows; row += 1) {
  for (let col = 0; col < cols; col += 1) {
    // use grid[row][col]
  }
}

// Every cell, column by column: swap the two loops
for (let col = 0; col < cols; col += 1) {
  for (let row = 0; row < rows; row += 1) {
    // use grid[row][col]
  }
}

// Only the values, no addresses needed
for (const row of grid) {
  for (const value of row) {
    // use value
  }
}

// A diagonal: one loop (square grid with n rows and n columns)
for (let i = 0; i < n; i += 1) {
  // use grid[i][i] (main) and grid[i][n - 1 - i] (anti)
}
```

### The inside-the-grid check

```js
function isInside(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}
```

All four parts matter: `row >= 0` and `col >= 0` stop negative addresses, `row < grid.length` and `col < grid[0].length` stop addresses past the end. Without it, reading `grid[3][0]` in a 3-row grid throws `TypeError: Cannot read properties of undefined (reading '0')`, while `grid[0][-1]` or `grid[0][5]` quietly gives `undefined`, which later spreads through your arithmetic as `NaN`.

### Grids from text

Grid puzzles often arrive as a list of strings, one per row. `split('')` cuts a string into characters and `join('')` glues them back:

```js
const lines = ['#.#', '...'];
const maze = lines.map((line) => line.split(''));
console.log(maze);
maze[1][1] = 'S';
console.log(maze.map((row) => row.join('')));
console.log(lines[0][2]);
```

```output
[ [ '#', '.', '#' ], [ '.', '.', '.' ] ]
[ '#.#', '.S.' ]
#
```

A string can be read by index (`lines[0][2]` is `'#'`) but a character inside a string **cannot be assigned**, so parse into arrays of characters when you need to change cells, and `join` the rows back when you are done.

### Rules, each with its reason

1. **Row first, column second.** `grid[row][col]` matches how addresses are spoken ("floor, door").
2. **Name the sizes.** `const rows = grid.length;` and `const cols = grid[0].length;` (after checking for an empty grid). A bare `n` is easy to mix up when rows and columns differ.
3. **Every row must be its own array.** Never put one array into several slots.
4. **Check inside-ness before reading a neighbour.** A bad address returns `undefined` or throws; nothing warns you.
5. **The outer loop is the thing you collect results for.** One total per row means rows outside; one per column means columns outside.
6. **Change in place, or build a new grid?** When each new cell depends on the **old** values of other cells (blurring, transposing), write into a new grid so you never read a value you already changed.
7. **Copy rows, not just the grid.** Use `row.slice()` for every row.
8. **Test the small grids:** empty, one cell, one row, one column, and a non-square grid (it exposes swapped `rows` and `cols`).

## E. Code examples

### Example 1: Build a grid with loops, then read and print it

**Problem.** Build the 3-by-4 grid from section C, where each cell holds `row * 10 + col`. Print its size, one cell, one row, and then the whole grid with one line per row.

**Plan.** Make an empty `grid`. For each `row`, make a new `currentRow`, push four values into it, and push the finished row into `grid`. Then read with `grid.length`, `grid[0].length`, `grid[1][2]` and `grid[2]`.

**Code and verified output.**

```js
const rows = 3;
const cols = 4;
const grid = [];

for (let row = 0; row < rows; row += 1) {
  const currentRow = [];
  for (let col = 0; col < cols; col += 1) {
    currentRow.push(row * 10 + col);
  }
  grid.push(currentRow);
}

console.log(grid.length, grid[0].length);
console.log(grid[1][2]);
console.log(grid[2]);
for (const line of grid) {
  console.log(line.join(' '));
}
```

```output
3 4
12
[ 20, 21, 22, 23 ]
0 1 2 3
10 11 12 13
20 21 22 23
```

**Line-by-line explanation.**

1. `const grid = [];` starts with an empty outer array. `const` is fine because we only add to `grid`, never reassign it.
2. The outer `for` runs once per row. **Inside it**, `const currentRow = [];` creates a brand-new array on every pass. This line is exactly what the shared-row trap gets wrong.
3. The inner `for` pushes the four cells of the row, and `grid.push(currentRow);` hands the finished row to the outer array.
4. `grid.length` is the row count (`3`) and `grid[0].length` is the column count (`4`). `grid[1][2]` is row 1, then column 2: `12`. `grid[2]` is a whole row.
5. `line.join(' ')` turns one row into text, so the last loop prints the grid as a picture.

### Example 2: Row totals, column totals and the two diagonals

**Problem.** For the grid `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, find the total of every row, the total of every column, and the sum of each diagonal.

**Plan.** Row totals: rows outside, columns inside, a fresh `total` per row. Column totals: columns outside, rows inside. Diagonals: one loop over `i`, reading `square[i][i]` and `square[i][square.length - 1 - i]`.

**Code and verified output.**

```js
const grid = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
];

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

function mainDiagonalTotal(square) {
  let total = 0;
  for (let i = 0; i < square.length; i += 1) {
    total += square[i][i];
  }
  return total;
}

function antiDiagonalTotal(square) {
  let total = 0;
  for (let i = 0; i < square.length; i += 1) {
    total += square[i][square.length - 1 - i];
  }
  return total;
}

console.log(rowTotals(grid));
console.log(columnTotals(grid));
console.log(mainDiagonalTotal(grid), antiDiagonalTotal(grid));
```

```output
[ 6, 15, 24 ]
[ 12, 15, 18 ]
15 15
```

**Line-by-line explanation.**

1. In `rowTotals` the **row** loop is outside and `let total = 0;` sits inside it, so every row starts from zero. After the inner loop, `totals.push(total)` saves that row's answer.
2. `columnTotals` swaps the loops: columns outside, rows inside. The cell is still read as `matrix[row][col]`; only the loop order changed.
3. `mainDiagonalTotal` reads `1 + 5 + 9 = 15`: the address `[i][i]` has equal row and column.
4. `antiDiagonalTotal` reads `3 + 5 + 7 = 15`. For `i = 0, 1, 2` the column is `2, 1, 0`. The `- 1` is there because columns are counted from 0.
5. The diagonal functions visit `n` cells, not `n * n`.

### Example 3: The shared-row trap, and copying a grid properly

**Problem.** Show what goes wrong with `Array(3).fill([])`, show the safe version, and then show the difference between a copy of the outer array and a copy of every row.

**Plan.** Build both grids, push `'X'` into the first row of each, and compare rows with `===` (the very same array?). Then copy a small grid twice (`slice()` and `map` with `row.slice()`), change a cell through each copy, and look at the original.

**Code and verified output.**

```js
const trapped = Array(3).fill([]);
trapped[0].push('X');
console.log(trapped);
console.log(trapped[0] === trapped[1]);

const safe = Array.from({ length: 3 }, () => []);
safe[0].push('X');
console.log(safe);
console.log(safe[0] === safe[1]);

const original = [
  [1, 2],
  [3, 4],
];
const shallow = original.slice();
const deep = original.map((row) => row.slice());

shallow[0][0] = 99;
deep[1][1] = 77;
console.log(original);
console.log(shallow[0] === original[0], deep[0] === original[0]);
console.log(deep);
```

```output
[ [ 'X' ], [ 'X' ], [ 'X' ] ]
true
[ [ 'X' ], [], [] ]
false
[ [ 99, 2 ], [ 3, 4 ] ]
true false
[ [ 1, 2 ], [ 3, 77 ] ]
```

**Line-by-line explanation.**

1. `Array(3).fill([])` creates three slots and fills them with **one** empty array. Pushing `'X'` through `trapped[0]` changes that one array, so all three "rows" show it. `trapped[0] === trapped[1]` is `true`: `===` on arrays asks "the very same array?".
2. `Array.from({ length: 3 }, () => [])` runs `() => []` three times, which makes three arrays. Only row 0 holds `'X'`, and `safe[0] === safe[1]` is `false`.
3. `original.slice()` makes a new outer array but copies the **tickets**, so `shallow[0]` and `original[0]` are the same row. Writing `shallow[0][0] = 99` changed the original (`true` in the second-to-last line confirms the shared row).
4. `original.map((row) => row.slice())` copies every row into a new array. `deep[1][1] = 77` changed only the copy: `original[1]` is still `[3, 4]`, and `deep[0] === original[0]` is `false`.

### Example 4: Transpose, flatten and reshape

**Problem.** Take the 2-by-3 grid `[[1, 2, 3], [4, 5, 6]]`. Build its transpose (3 by 2), flatten it into one list, rebuild a 3-by-2 grid from a flat list, and find where flat index 4 lives.

**Plan.** Transpose: columns outside, rows inside, collecting each column as a new row. Flatten: nested loops that `push` every value into one list. Reshape: for each `(row, col)` read the flat list at `row * cols + col`. Index 4 in a grid with 3 columns is at row `floor(4 / 3)` and column `4 % 3`.

**Code and verified output.**

```js
function transpose(matrix) {
  const rows = matrix.length;
  const cols = matrix[0].length;
  const result = [];
  for (let col = 0; col < cols; col += 1) {
    const newRow = [];
    for (let row = 0; row < rows; row += 1) {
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

function reshape(flat, rows, cols) {
  const result = [];
  for (let row = 0; row < rows; row += 1) {
    const newRow = [];
    for (let col = 0; col < cols; col += 1) {
      newRow.push(flat[row * cols + col]);
    }
    result.push(newRow);
  }
  return result;
}

const grid = [
  [1, 2, 3],
  [4, 5, 6],
];

console.log(transpose(grid));
console.log(flatten(grid));
console.log(reshape([1, 2, 3, 4, 5, 6], 3, 2));
const index = 4;
console.log(Math.floor(index / 3), index % 3, grid[Math.floor(index / 3)][index % 3]);
```

```output
[ [ 1, 4 ], [ 2, 5 ], [ 3, 6 ] ]
[ 1, 2, 3, 4, 5, 6 ]
[ [ 1, 2 ], [ 3, 4 ], [ 5, 6 ] ]
1 1 5
```

**Line-by-line explanation.**

1. `transpose` runs its outer loop `cols` times because the answer has `cols` rows. Each new row is one column of the original, read as `matrix[row][col]` with `row` changing fastest. `newRow` is created inside the outer loop, so the transposed rows are separate arrays.
2. `flatten` uses `for...of` because it needs only values. Every value goes into one list in row-major order.
3. `reshape` is the opposite. In a grid with 2 columns, `(row 1, col 0)` sits at flat index `1 * 2 + 0 = 2`, which is the value `3`.
4. The last line reverses the formula: index 4 with 3 columns gives row `1` and column `1`, and `grid[1][1]` is `5`, the fifth value in reading order.

### Example 5: Neighbours with boundary checks

**Problem.** For a cell `(row, col)`, return the values of its up, down, left and right neighbours, skipping any that would be outside the grid. Test an interior cell, an edge cell and a corner cell.

**Plan.** Store the four steps as pairs `[rowStep, colStep]`. For each pair, compute the neighbour's address, keep it only if `isInside` says yes, and collect its value.

**Code and verified output.**

```js
const DIRECTIONS = [
  [-1, 0], // up
  [1, 0], // down
  [0, -1], // left
  [0, 1], // right
];

function isInside(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}

function neighbourValues(grid, row, col) {
  const values = [];
  for (const [rowStep, colStep] of DIRECTIONS) {
    const nextRow = row + rowStep;
    const nextCol = col + colStep;
    if (isInside(grid, nextRow, nextCol)) {
      values.push(grid[nextRow][nextCol]);
    }
  }
  return values;
}

const grid = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
];

console.log(neighbourValues(grid, 1, 1));
console.log(neighbourValues(grid, 0, 1));
console.log(neighbourValues(grid, 0, 0));
console.log(grid[0][-1], grid[3]);
```

```output
[ 2, 8, 4, 6 ]
[ 5, 1, 3 ]
[ 4, 2 ]
undefined undefined
```

**Line-by-line explanation.**

1. Each direction is a pair of steps: how much to add to the row and to the column. "Up" is row minus one, column unchanged. One loop over the list replaces four copy-pasted `if` blocks.
2. `for (const [rowStep, colStep] of DIRECTIONS)` unpacks each pair into two names (the same unpacking as `for (const [key, value] of ...)` in the objects lesson).
3. `nextRow` and `nextCol` are only **candidates**. We read the grid strictly after `isInside` said yes.
4. The centre `(1, 1)` has four neighbours: up `2`, down `8`, left `4`, right `6`. The edge cell `(0, 1)` has no "up", so three values come back, and the corner `(0, 0)` keeps only `[4, 2]`.
5. The last line shows why the check matters: `grid[0][-1]` and `grid[3]` do not throw, they quietly give `undefined`. Reading a cell *inside* the missing row (`grid[3][0]`) would throw.

## F. Manual dry runs

### Dry run 1: `columnTotals` on a 2-by-3 grid

Grid `[[1, 2, 3], [4, 5, 6]]`, using `columnTotals` from Example 2 (here `matrix.length` is 2 and `matrix[0].length` is 3).

| Step | `col` | `row` | `matrix[row][col]` | `total` | `totals` |
|---|---|---|---|---|---|
| start col 0 | 0 | | | 0 | `[]` |
| 1 | 0 | 0 | 1 | 1 | `[]` |
| 2 | 0 | 1 | 4 | 5 | `[]` |
| push | 0 | | | 5 | `[5]` |
| start col 1 | 1 | | | 0 | `[5]` |
| 3 | 1 | 0 | 2 | 2 | `[5]` |
| 4 | 1 | 1 | 5 | 7 | `[5]` |
| push | 1 | | | 7 | `[5, 7]` |

Column 2 repeats the pattern: `3`, then `3 + 6 = 9`, and `9` is pushed. The result is `[5, 7, 9]`. Notice that `total` is reset to `0` at the start of each column, and the **inner** loop is the one that changes `row`.

### Dry run 2: `transpose` of a 2-by-3 grid

Grid `[[1, 2, 3], [4, 5, 6]]`, so `rows = 2` and `cols = 3`.

| Step | `col` | `row` | Read | `newRow` | `result` |
|---|---|---|---|---|---|
| 1 | 0 | 0 | `matrix[0][0]` = 1 | `[1]` | `[]` |
| 2 | 0 | 1 | `matrix[1][0]` = 4 | `[1, 4]` | `[]` |
| push | 0 | | | | `[[1, 4]]` |
| 3 | 1 | 0 | `matrix[0][1]` = 2 | `[2]` | `[[1, 4]]` |
| 4 | 1 | 1 | `matrix[1][1]` = 5 | `[2, 5]` | `[[1, 4]]` |
| push | 1 | | | | `[[1, 4], [2, 5]]` |
| 5 to 6 | 2 | 0, 1 | 3, then 6 | `[3, 6]` | `[[1, 4], [2, 5], [3, 6]]` |

The old column 0 (`1`, `4`) became the new row 0. The result has `3` rows and `2` columns: the dimensions swapped.

### Dry run 3: `neighbourValues(grid, 0, 0)` on the 3-by-3 grid

The corner cell, with `row = 0` and `col = 0`.

| Direction | `[rowStep, colStep]` | `nextRow` | `nextCol` | `isInside` | `values` after |
|---|---|---|---|---|---|
| up | `[-1, 0]` | -1 | 0 | false (`row >= 0` fails) | `[]` |
| down | `[1, 0]` | 1 | 0 | true | `[4]` |
| left | `[0, -1]` | 0 | -1 | false (`col >= 0` fails) | `[4]` |
| right | `[0, 1]` | 0 | 1 | true | `[4, 2]` |

The function returns `[4, 2]`. The two rejected rows never read the grid at all.

## G. Common mistakes

### Mistake 1: Filling a grid with one shared row

**What you will see.** You change one cell and a whole column changes.

```js
const board = Array(2).fill(Array(2).fill(0));
board[0][1] = 5;
console.log(board);
```

```output
[ [ 0, 5 ], [ 0, 5 ] ]
```

**Why.** The inner `Array(2).fill(0)` runs once and produces one row. The outer `fill` puts that single row into both slots, so `board[0]` and `board[1]` are the same array.

**Fix.** Create each row separately: `Array.from({ length: 2 }, () => Array(2).fill(0))`, or a loop that builds a new `currentRow` on every pass.

### Mistake 2: Swapping `rows` and `cols` (the grid is not square)

**What you will see.** The code works on a square test grid and crashes on a rectangle.

```js
// WRONG: walks every row, but stops at the number of COLUMNS
function sumColumnWrong(grid, col) {
  let total = 0;
  for (let row = 0; row < grid[0].length; row += 1) {
    total += grid[row][col];
  }
  return total;
}
```

```text
TypeError: Cannot read properties of undefined (reading '1')
```

**Why.** On a 2-by-3 grid the loop runs for `row` equal to 0, 1 and 2, but there is no row 2. On a square grid the two sizes are equal, so the bug hides.

**Fix.** Ask "what am I counting?" The loop variable `row` runs up to the number of **rows**, `grid.length`. Test with a grid whose rows and columns differ.

### Mistake 3: Reading outside the grid

**What you will see.** Either a crash, or a mysterious `NaN` or `undefined`.

```js
// WRONG: no boundary check
function leftNeighbourWrong(grid, row, col) {
  return grid[row][col - 1] + grid[row][col];
}
```

**Why.** For `col` equal to 0, `grid[row][-1]` gives `undefined`, so the sum is `NaN`. The same mistake with `grid[row - 1][col]` at row 0 throws, because `grid[-1]` is `undefined`.

**Fix.** Check with `isInside` (or the four comparisons) **before** reading, and decide what the answer is for a cell without that neighbour.

### Mistake 4: Believing a copy of the grid is a copy of the rows

**What you will see.** You "copy" a grid, change the copy, and the original changes (Example 3).

**Why.** `const copy = grid;` is a second name for one grid, and `grid.slice()` reuses every row. Either way the rows are shared.

**Fix.** Copy each row: `const copy = grid.map((row) => row.slice());`. Check your copy with `copy[0] === grid[0]`, which must be `false`.

### Mistake 5: Asking an empty grid for its columns

**What you will see.**

```text
TypeError: Cannot read properties of undefined (reading 'length')
```

**Why.** `[]` has no row 0, so `grid[0]` is `undefined`, and `grid[0].length` fails.

**Fix.** Guard first: `if (grid.length === 0) { return ...; }`, and decide what the function should return for an empty grid (for example `0` columns, or an empty result).

### Mistake 6: Changing the grid while you are still reading it

**What you will see.** A value spreads across the row instead of changing once.

```js
// Goal: each cell becomes (its own old value + its left neighbour's old value)
const row = [1, 1, 1, 1];
const inPlace = row.slice();
for (let col = 1; col < inPlace.length; col += 1) {
  inPlace[col] = inPlace[col - 1] + inPlace[col];
}

const result = [row[0]];
for (let col = 1; col < row.length; col += 1) {
  result.push(row[col - 1] + row[col]);
}
console.log(inPlace);
console.log(result);
```

```output
[ 1, 2, 3, 4 ]
[ 1, 2, 2, 2 ]
```

**Why.** In the in-place version, `inPlace[col - 1]` was already changed by the previous pass, so old and new values get mixed. The goal needed the **old** left neighbour.

**Fix.** Read from the old grid and write into a new one (blurring and the Game of Life need this).

## H. Guided exercises

### Guided exercise 1: Predict the shared rows

Predict what this prints, drawing the arrays after every line. How many row arrays exist?

```js
const board = Array(2).fill(Array(3).fill(0));
board[1][2] = 7;
board[0][0] = 1;
console.log(board);
console.log(board[0] === board[1]);
```

<details><summary>Check your answer</summary>

`Array(3).fill(0)` runs once, creating one row `[0, 0, 0]`. The outer `fill` puts that one row into both slots, so there is only **one** row array (plus the outer array). Both assignments change that row: first its last cell, then its first cell. The output is:

```text
[ [ 1, 0, 7 ], [ 1, 0, 7 ] ]
true
```

To fix it, build each row separately: `Array.from({ length: 2 }, () => Array(3).fill(0))`.

</details>

### Guided exercise 2: Fix the loop bound

`columnTotal(grid, col)` should add up the cells of one column. It crashes on `[[1, 2, 3], [4, 5, 6]]` with `col` equal to `1`. Find the bug and repair it.

```js
function columnTotal(grid, col) {
  let total = 0;
  for (let row = 0; row < grid[0].length; row += 1) {
    total += grid[row][col];
  }
  return total;
}
```

<details><summary>Check your answer</summary>

`grid[0].length` is the number of **columns** (3), but `row` walks over rows, and there are only 2. On the third pass `grid[2]` is `undefined`, so `grid[2][col]` throws. The loop must stop at the number of rows:

```js
function columnTotal(grid, col) {
  let total = 0;
  for (let row = 0; row < grid.length; row += 1) {
    total += grid[row][col];
  }
  return total;
}
```

`columnTotal([[1, 2, 3], [4, 5, 6]], 1)` is `2 + 5 = 7`. A square test grid would have hidden the bug.

</details>

### Guided exercise 3: Name the cells

For a 4-by-4 grid, list the addresses `(row, col)` that each loop visits.

```js
// (a)
for (let row = 0; row < 4; row += 1) {
  for (let col = row + 1; col < 4; col += 1) {
    // visit (row, col)
  }
}

// (b)
for (let row = 0; row < 4; row += 1) {
  // visit (row, 3 - row)
}

// (c)
for (let col = 0; col < 4; col += 1) {
  // visit (2, col)
}
```

<details><summary>Check your answer</summary>

(a) The inner loop starts one column to the right of the diagonal, so the cells are `(0,1) (0,2) (0,3) (1,2) (1,3) (2,3)`: the six cells strictly above the main diagonal. (b) `(0,3) (1,2) (2,1) (3,0)`: the anti-diagonal, because row plus column is always `3`. (c) `(2,0) (2,1) (2,2) (2,3)`: all of row 2. Notice that (b) and (c) use one loop, while (a) uses two because it visits a triangle.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They cover reading and counting cells, creating grids, rows and columns, diagonals, transposing, copying, neighbours, text grids and a few small games.

Suggested pacing: **problems 1-10** after sections C to E (draw each grid on paper first and label the rows and columns); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly, always testing a non-square grid and a one-cell grid; then one of **41-50** per sitting, opening a solution only after your version passes the examples.

## J. Mastery checklist

- [ ] I can say which index of `grid[a][b]` is the row, and write `rows` and `cols` for any grid, including an empty one.
- [ ] I can create a `rows` by `cols` grid of separate row arrays in two different ways.
- [ ] I can explain why `Array(3).fill([])` makes three names for one row.
- [ ] I can write row-by-row and column-by-column loops and say which loop must be on the outside.
- [ ] I can visit the main diagonal and the anti-diagonal with a single loop and give the address formula for each.
- [ ] I can transpose a rectangular grid and state the dimensions of the result.
- [ ] I can write `isInside` and use a directions list to visit the neighbours of a cell without leaving the grid.
- [ ] I can convert between a flat index and `(row, col)`, and flatten and reshape a grid.
- [ ] I can copy a grid so that changing the copy never changes the original, and check it with `===` on a row.
- [ ] I can parse a list of strings into a grid of characters and turn it back.

## K. Revision

### Recap

A grid is an array of row arrays, read as `grid[row][col]`. Every row must be its own array, so build rows in a loop or with `Array.from`, never with `fill` on an array. The outer loop decides whether you visit rows or columns, a diagonal needs only one loop, and a transpose swaps the two addresses. Check that a neighbour is inside the grid before reading it, and copy every row when copying a grid. Most bugs are swapped `rows` and `cols`, an unchecked edge, a shared row, or reading a value you already changed.

### Rules to remember

- `grid[row][col]`: row first. Rows are `grid.length`, columns are `grid[0].length` (guard the empty grid).
- A 3-row grid is four arrays: one outer array and three rows. Create each row separately.
- `fill` is for numbers, strings, booleans and `null`, never for arrays or objects.
- Main diagonal: `row === col`. Anti-diagonal: `row + col === n - 1`.
- Check `row >= 0 && row < rows && col >= 0 && col < cols` before reading a neighbour.
- Flat index is `row * cols + col`; going back, `row = Math.floor(index / cols)` and `col = index % cols`.
- Copy a grid with `grid.map((row) => row.slice())`. Build a new grid when new values depend on old neighbours.
- Test empty, one cell, one row, one column and a non-square grid.

### Self-test

1. In `grid[2][5]`, which number is the row and which is the column? How do you find the number of rows and columns of a rectangular grid?

<details><summary>Answer</summary>

`2` is the row and `5` is the column. The number of rows is `grid.length` and the number of columns is `grid[0].length` (after making sure the grid is not empty).

</details>

2. Why is `Array(3).fill([])` a bad way to start a grid? Name two correct ways.

<details><summary>Answer</summary>

`[]` is evaluated once, and `fill` puts that one array into all three slots, so the three "rows" are the same array and a change to one shows in all. Correct ways: a loop that creates a new row with `[]` and `push`es it on every pass, or `Array.from({ length: 3 }, () => [])`.

</details>

3. Which cells lie on the anti-diagonal of a 5-by-5 grid?

<details><summary>Answer</summary>

The cells where `row + col === 4`: `(0,4) (1,3) (2,2) (3,1) (4,0)`. A single loop reads `grid[i][4 - i]`.

</details>

4. How do you copy a grid so that changing the copy leaves the original unchanged? How can you check?

<details><summary>Answer</summary>

`const copy = grid.map((row) => row.slice());` copies every row into a new array. Check with `copy[0] === grid[0]`, which must be `false`, and by changing a cell of the copy and reading the same cell of the original.

</details>

5. A flat list describes a grid with 4 columns. Where is the cell at flat index 9? And what are the dimensions of the transpose of a 2-by-5 grid?

<details><summary>Answer</summary>

Row `Math.floor(9 / 4) = 2` and column `9 % 4 = 1`, so `(2, 1)`. Transposing a 2-by-5 grid gives a 5-by-2 grid.

</details>

**Previous:** [Frequency Counters](../07-frequency-counters/lesson.md) · **Next:** [References, Copying and Mutability](../09-references-copying-and-mutability/lesson.md)
